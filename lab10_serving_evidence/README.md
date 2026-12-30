# Lab 10 - Serving evidence

Live-run proof for the Sprint 4.1 inference service (Lab 10), captured from the running
FastAPI service and the verified serving notebook.

## Contents
- **`serving_live_inference.png`** - a live inference round: `POST /predict` returns `200`
  with `fraud_probability 0.997437` (class 1, label "fraud", threshold 0.5, model_version
  1.0.0) at 4.76 ms process time, for a known-fraud gold-form request. This is the visual
  underlying report Figure 10. (Re-captured 30 Dec 2026 for a closer, more legible shot;
  4.76 ms is the representative process time across runs.)
- **`lab10_serving_cell15inference - Colab.png`** - the serving notebook cell-15 output:
  the pytest suite passing (13 passed) alongside the same live `200` prediction response.

## Provenance
Both screenshots are from the verified live run of `Milestone_4_Serving.ipynb` in Colab.
The canonical live-run notebook (with stored outputs) is the evidence-of-record in the
milestone folder; this folder carries the distilled visual evidence.