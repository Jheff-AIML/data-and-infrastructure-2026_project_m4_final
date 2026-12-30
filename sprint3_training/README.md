# Sprint 3 - Training & HPO (exhibit)

Full-capability exhibit for the Sprint 3 (model training, hyperparameter search, MLOps)
milestone.

**Exhibit copy** - the canonical module and full report live in the graded
[Sprint 3 milestone repo](https://github.com/Jheff-AIML/data-and-infrastructure-2026_project_m3); this folder is a
consolidated copy so the capstone repo is self-contained.

## Contents
- **`Milestone3.ipynb`** - the complete Sprint 3 notebook: MLP training on the M2 gold,
  the 9-run dropout x learning-rate grid, MLflow tracking, early stopping, and model-card
  export. Full copy, sanitised (GCS/artifact paths are `{BUCKET_NAME}` / `{ARTIFACT_BUCKET}`
  placeholders).

## Where to look
- Model selection & the fair 3-way read (NN vs LR vs xgboost): see the training + grid
  cells.
- Hyperparameter search: the 9-run grid (best lr 3e-4, dropout 0.4, dev F1 0.8944).
- MLflow tracking / reproducibility: the experiment-tracking cells.

## Notes
The **trained winner weights** do not live in this folder - they are packaged in the
`serving/model_bundle/` directory of this repo (the inference-service bundle, sha256
verified). This folder holds the *training code and provenance*, not the artifact copy.