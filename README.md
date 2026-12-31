# Capstone Report — Data Handling and Infrastructure for AI: A Healthcare Fraud Detection Pipeline

**Consolidated final project — Capstone for the SETU *Data Handling and Infrastructure for AI* module.**

This project builds an end-to-end data-engineering and machine-learning pipeline that detects
fraudulent healthcare insurance claims. It moves from raw claims data through a versioned storage
design and a quality-checked feature pipeline, to a trained fraud-detection model and a served,
load-tested inference service with continuous training - a lifecycle spanning every sprint of the
module: data storage and splits (S1), EDA and feature pipelines (S2), training and MLOps (S3), and
scalable inference with continuous training (S4). The training data is synthetic (Kaggle
healthcare-fraud scenario) and this is a module capstone - it is not intended for real decisions
about people.

This repository consolidates the work of all four sprints into a single, self-contained
capstone: data storage and splits (S1), EDA and feature pipelines (S2), training and MLOps
(S3), and scalable inference + continuous training (S4). It is organised so each sprint's
component code and evidence can be identified easily, and the top-level README is the
entry point to the repository structure.

> Full report (the authoritative narrative) is submitted separately to Moodle as a PDF.
> This repo holds the code, config, evidence and notebooks behind it.

---

## Repository structure

| Path | What it is |
|---|---|
| `notebooks/` | **The four Sprint-4 notebooks**, whole and live-verified: `Serving`, `LoadTesting`, `ContinuousTraining`, `FinalEvaluation`. Each is the reproduction path for its lab. |
| `serving/` | The inference service (FastAPI app, tests, Dockerfile, `requirements.txt`) **and** the packaged model bundle (`model_bundle/` — weights, preprocessing contract, metadata, and the production `MODEL_CARD.md`), the reviewer-runnable artifact. |
| `lab10_serving_evidence/` | Lab 10 serving evidence: the live-inference screenshot (`POST /predict` → 200, fraud_probability 0.997437) + the notebook cell-15 output (pytest 13 passed). |
| `sprint1_storage/` | Full Sprint 1 exhibits: the M1 notebook (foundational storage/split/leakage design) **and** the index pointing to the M2 gold pipeline that matured it (see `sprint2_pipeline/`). |
| `sprint2_pipeline/` | Full Sprint 2 exhibit: the M2 notebook + the `evidence_pass*.py` EDA scripts. |
| `sprint3_training/` | Full Sprint 3 exhibit: the M3 notebook (training + hyperparameter search + MLflow). |
| `retraining/` | Index: Sprint 4 continuous-training code + evidence (the CT notebook + `lab12_CT_evidence/`). |
| `lab11_loadtest_evidence/` | Load-test results pack (CSVs, capacity plan, Little's law check, figures, locustfile). |
| `lab12_CT_evidence/` | Continuous-training evidence pack (gate, v1_vs_v2, significance, rollback drill, model card, bundles). |
| `finaleval_evidence/` | Final-evaluation evidence (M3-winner vs retrained, confusion matrices, error analysis). |
| `lab12_CT_offline/` | **Reviewer data bundle**: the 10,000-row gold CSV + its manifest (sha256 `54564276...`), for running the notebooks with zero credentials. |
| `docs/` | Milestone reports as markdown records (`M1.md` / `M2.md` / `M3.md`), each with provenance links to the canonical graded repo. |

---

## The four sprint notebooks

All four are complete, live-verified notebooks (sanitised config — replace the
`<your google cloud project id>` / `<your gold bucket>` placeholders with your own GCS
values to run):

- **`Milestone_4_Serving.ipynb`** — Lab 10 equivalent: the FastAPI inference service,
  model-bundle loading with checksum audit, parity fixtures, `pytest` suite (13 passed),
  live POST verified.
- **`Milestone_4_LoadTesting.ipynb`** — Lab 11 equivalent: Locust SLO-timed sweep, worker
  scaling, batching trade-offs, Little's law check, capacity plan (3 stateless instances
  for 1,000 req/s at p95 < 100 ms). `RESTORE_MODE: gcs` (default) | `bundle`.
- **`Milestone_4_ContinuousTraining.ipynb`** — Lab 12 equivalent: dev-as-extended-data,
  reference champion vs retrained challenger, quality-only promotion gate, registry,
  blue-green deploy and rollback drill. `RESTORE_MODE: gcs` (default) | `bundle`.
- **`Milestone_4_FinalEvaluation.ipynb`** — the first sanctioned frozen-test evaluation:
  M3 production champion vs the CT retrained model on the same 1,000-row frozen test set,
  with fingerprint assert, significance (McNemar) and error analysis.

**Reproduction**: set `RESTORE_MODE = "gcs"` and add your GCS credentials (provenance),
or `RESTORE_MODE = "bundle"` to run with the shipped `lab12_CT_offline/` data and
`serving/model_bundle/` weights — no credentials needed.

---

## The inference service (`serving/`)

A stateless FastAPI service serving the trained fraud-detection MLP:

- `app/` — the service (main, schemas, preprocessing, model) with contract + parity tests.
- `Dockerfile` — `WEB_CONCURRENCY` exposes the worker-count scaling knob.
- `requirements.txt` — pinned (fastapi, uvicorn, pydantic, numpy, torch).
- `model_bundle/` — the trained weights + preprocessing contract + metadata, with an
  integrity gate: the service refuses to start unless `model.pt` matches the recorded
  sha256. This is the reviewer-runnable artifact.

Live verification (Lab 10): a live `POST /predict` returned `200` with `fraud_probability
0.997437` for a known-fraud gold-form request at 4.76 ms — the screenshot and the notebook
cell-15 output are in `lab10_serving_evidence/` (report Figure 10). The service is
load-tested in Lab 11 (below).

Load-tested (Lab 11): the service itself is fast (~p95 a few ms); the 1-vs-2-worker and
batching comparisons, Little's-law check, and the horizontal-capacity plan are in
`lab11_loadtest_evidence/`. **The SLO story:** a single box does not reach p95 < 100 ms at
1,000 req/s; scaling out the stateless service does — the capacity plan is the answer.

---

## Prior milestones (canonical graded repos)

Each earlier milestone was graded in its own public repository, which remains the canonical
home of that module's full code, report and history. This capstone exhibits the
representative component code (full notebook copies in `sprint2_pipeline/` /
`sprint3_training/`) for a self-contained read, and links here for provenance:

| Milestone | Canonical repo |
|---|---|
| M1 — Storage & initial pipeline | [data-and-infrastructure-2026_project_m1](https://github.com/Jheff-AIML/data-and-infrastructure-2026_project_m1) |
| M2 — Gold pipeline, EDA & splits | [data-and-infrastructure-2026_project_m2](https://github.com/Jheff-AIML/data-and-infrastructure-2026_project_m2) |
| M3 — Training, HPO & MLOps | [data-and-infrastructure-2026_project_m3](https://github.com/Jheff-AIML/data-and-infrastructure-2026_project_m3) |

---

## Reproducibility (three levels)

Dependencies are pinned in `requirements.txt` (whole repo) and `serving/requirements.txt` (the service).

1. **Artifact-level** — the `serving/model_bundle/` weights + `lab12_CT_offline/` gold pair
   (sha256-reconciled to the report's `54564276...` fingerprint) are the immutable core.
2. **Notebook-level** — the four Sprint-4 notebooks run end-to-end from these artifacts
   and the gold data.
3. **Evidence-level** — every number in the report is traceable to a results pack in the
   `*_evidence/` folders (CSVs, figures, manifests).

**Limitation (stated honestly)**: the training data is synthetic (Kaggle healthcare-fraud
scenario) and all gold features are post-imputation; results are not for real decisions
about people.

---

## License

GPL v2 — see [LICENSE](LICENSE). Deliberate copyleft.

## AI-use log

See the AI Usage Disclosure in the report and `docs/` for the companion tool-use log.