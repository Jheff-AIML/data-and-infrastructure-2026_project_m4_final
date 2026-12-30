# Model card: healthcare-fraud-mlp 1.1.0 (continuous-training challenger)

Card for the **retrained challenger (v2, model version 1.1.0)** produced by the continuous-training
lab. This is the experiment model from Sprint 4.3-4.5; the **production champion is the M3 winner,
served by the inference service** - see `serving/model_bundle/MODEL_CARD.md`.

| Field | Value |
|---|---|
| **Registry** | healthcare-fraud-mlp, version 2; replaces version 1 (model 1.0.0) if promoted |
| **Baseline (v1)** | reference champion trained fresh in this notebook (fixed epochs, seed 42) - the M3 winner remains the production champion in Labs 10/11 |
| **Change** | same architecture, hyperparameters and training budget; retrained on extended data (8800 rows: base, batch_2026_12_a, batch_2026_12_b) |
| **Evaluation (same frozen test set, fingerprint `39c65184dadcbdf3`)** | acc 0.982 vs 0.986; difference -0.004, 95% CI [-0.009, +0.001], McNemar p = 0.219 |
| **Promotion gate** | passed (quality-only); decision: promoted (by Mr ML Eng) |
| **Serving check (HTTP, this machine)** | p95 21.7 ms vs 3.2 ms for v1; no change to the Lab 11 capacity plan needed |
| **Rollback** | move the champion alias back and redeploy; drill took 2.25 s |
| **Intended use / limitations** | Fraud scoring of healthcare insurance claims (SETU module project). Synthetic training data (Kaggle healthcare fraud); gold features are post-imputation and amounts are log1p-transformed (D13); not for real decisions about people. |