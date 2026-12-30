# Model card: healthcare-fraud-mlp 1.1.0

* **Registry:** healthcare-fraud-mlp, version 2; replaces version 1 (model 1.0.0) if promoted.
* **Baseline (v1):** reference champion trained FRESH in this notebook (fixed epochs, seed 42) -
  the M3 winner remains the production champion in Labs 10/11 (D-M4-20).
* **Change:** same architecture, hyperparameters AND training budget; retrained on extended data
  (8800 rows, data versions base, batch_2026_12_a, batch_2026_12_b).
* **Evaluation (same test set, fingerprint 39c65184dadcbdf3):** accuracy
  0.982 vs 0.986 (difference -0.004,
  95% CI [-0.009, +0.001], McNemar p = 0.219).
* **Promotion gate:** passed; decision:
  promoted (by Mr ML Eng).
* **Serving check (HTTP, this machine):** p95 21.7 ms vs
  3.2 ms for v1; no change to the Lab 11 capacity plan needed.
* **Rollback:** move the champion alias back and redeploy; drill took 2.25 s.
* **Intended use / limitations:** Fraud scoring of healthcare insurance claims (SETU module project). Synthetic training data (Kaggle healthcare fraud); gold features are post-imputation and amounts are log1p-transformed (D13); not for real decisions about people.
