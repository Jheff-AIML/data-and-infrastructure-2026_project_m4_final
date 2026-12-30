"""Healthcare-fraud MLP inference API - Sprint 4 (module Lab 10 pattern, our model).
Run locally: uvicorn app.main:app --port 8000  (from serving/)
Docs: http://127.0.0.1:8000/docs
Loads + audits the bundle ONCE at startup; refuses to start on any problem (fail fast)."""
import hashlib, json, logging, os, time
from contextlib import asynccontextmanager
from pathlib import Path

import torch
from fastapi import FastAPI, HTTPException, Request

from .model import FraudMLP, audit_state_dict
from .preprocessing import FraudPreprocessor
from .schemas import BatchPrediction, BatchRequest, FraudPrediction, FraudRecord

MODEL_DIR = Path(os.getenv("MODEL_DIR", Path(__file__).resolve().parent.parent / "model_bundle"))
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s %(message)s")
log = logging.getLogger("fraud-api")
STATE: dict = {}


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_bundle(model_dir: Path):
    metadata = json.loads((model_dir / "metadata.json").read_text())
    if _sha256(model_dir / "model.pt") != metadata["artifact"]["model_sha256"]:
        raise RuntimeError("model.pt does not match the checksum in metadata.json")
    state = torch.load(model_dir / "model.pt", map_location="cpu", weights_only=True)
    arch = metadata["model"]
    report = audit_state_dict(state, arch)
    if not report["ok"]:
        raise RuntimeError(f"model failed the artifact audit: {report['problems']}")
    model = FraudMLP(arch["input_size"], arch["hidden_size"], arch["n_layers"],
                     arch["dropout"], arch["activation"])
    model.load_state_dict(state, strict=True)
    model.eval()                                   # inference behaviour (dropout OFF)
    pre = FraudPreprocessor.load(model_dir / "preprocessing.json")
    if list(pre.cat_features) + list(pre.num_features) != arch["feature_order"]:
        raise RuntimeError("feature order in preprocessing.json does not match metadata.json")
    return model, pre, metadata


@asynccontextmanager
async def lifespan(app: FastAPI):
    torch.set_num_threads(int(os.getenv("TORCH_NUM_THREADS", "1")))
    model, pre, metadata = load_bundle(MODEL_DIR)   # ONCE, not per request
    STATE.update(model=model, pre=pre, metadata=metadata)
    log.info("loaded %s v%s from %s", metadata["model_name"], metadata["model_version"], MODEL_DIR)
    yield
    STATE.clear()


app = FastAPI(title="Healthcare Fraud Inference API", version="1.0.0", lifespan=lifespan,
              description="Serves the M3 winner MLP (FraudMLP, lr 3e-4, dropout 0.4).")


@app.middleware("http")
async def add_timing(request: Request, call_next):
    start = time.perf_counter()
    response = await call_next(request)
    ms = (time.perf_counter() - start) * 1000
    response.headers["X-Process-Time-ms"] = f"{ms:.2f}"
    if "metadata" in STATE:
        response.headers["X-Model-Version"] = STATE["metadata"]["model_version"]
    log.info("%s %s -> %s in %.2f ms", request.method, request.url.path, response.status_code, ms)
    return response


def _predict(records: list[dict]) -> list[FraudPrediction]:
    meta = STATE["metadata"]
    threshold = meta["model"]["decision_threshold"]
    try:
        x = torch.from_numpy(STATE["pre"].transform(records)).float()   # model is float32
    except (KeyError, ValueError) as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    with torch.inference_mode():
        probs = torch.sigmoid(STATE["model"](x)).squeeze(1).tolist()   # sigmoid exactly once
    return [FraudPrediction(fraud_probability=round(p, 6), predicted_class=int(p >= threshold),
                            predicted_label="fraud" if p >= threshold else "not_fraud",
                            threshold=threshold, model_version=meta["model_version"]) for p in probs]


@app.get("/health")
def health():
    return {"status": "ok" if "model" in STATE else "loading", "model_loaded": "model" in STATE}


@app.get("/model")
def model_info():
    m = STATE["metadata"]
    return {k: m[k] for k in ("model_name", "model_version", "created_at", "model", "training",
                             "evaluation", "intended_use", "limitations")}


@app.post("/predict", response_model=FraudPrediction)
def predict(record: FraudRecord):
    return _predict([record.model_dump()])[0]


@app.post("/predict/batch", response_model=BatchPrediction)
def predict_batch(batch: BatchRequest):
    preds = _predict([r.model_dump() for r in batch.records])
    return BatchPrediction(model_version=STATE["metadata"]["model_version"], count=len(preds),
                           predictions=preds)