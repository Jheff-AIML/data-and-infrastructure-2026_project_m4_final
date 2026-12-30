# Model card: healthcare-fraud-mlp (production champion, v1.0.0)

The model served by this capstone's inference service (`serving/model_bundle/`) and evaluated
for the final report. It is the winner of the Milestone 3 hyperparameter search (lr 3e-4,
dropout 0.4) and governs production in the serving (Sprint 4.1) and load-test (Sprint 4.2) sprints.
The continuous-training experiment (Sprint 4.3-4.5) trains and gates its own reference models and
does not alter this production champion (see `lab12_CT_evidence/MODEL_CARD_1.1.0.md` for that model).

| Field | Value |
|---|---|
| **Model** | ReLU multi-layer perceptron, 3 hidden layers x 256 units, 55 inputs, logit output (sigmoid applied once at serving) |
| **Task** | Binary healthcare-claims-fraud classification (triage) |
| **Training data** | M2 gold features; train 8,000 x 55 (42 one-hot + 13 scaled); fraud ~8.3% |
| **Preprocessing** | One-hot + StandardScaler, fit on train only (leak-free); claim amounts log1p-transformed (project decision D13) |
| **Hyperparameters** | hidden 256 - layers 3 - dropout 0.4 - lr 3e-4 - Adam - batch 64 - ReLU - seed 42 |
| **Regularisation** | Dropout 0.4 + early stopping (patience 10, best-checkpoint restore, stopped at epoch 22) |
| **Eval - dev (1000 rows)** | acc 0.983 - F1 0.8944 - recall 0.8675 - precision 0.9231 - AUC 0.9945 - majority baseline 0.917 |
| **Eval - frozen test (1000 rows)** | acc 0.984 - F1 0.897 - recall 0.843 - precision 0.959 - AUC 0.995 (first sanctioned evaluation, final report) |
| **Data version** | gold manifest sha256 `54564276...`, logged in MLflow (run `9821e609...`) |
| **Artifact** | `model.pt`, sha256 `22f25764...`; model_version 1.0.0; decision_threshold 0.5; positive class "fraud" |
| **Where it performs well** | High AUC; strongly separable engineered features dominate |
| **Limitations** | Modest recall (misses roughly 13-16% of fraud); synthetic training data; small evaluation set; post-imputation features |
| **Intended use** | Fraud-risk screening / first-pass flagging, human-in-the-loop review |
| **Inappropriate uses** | Sole basis for denying a claim; use on materially different populations without revalidation; any real decision about a person |

The inference service is the authoritative reader of this bundle (loads `model.pt`, verifies its
sha256 against this metadata, and refuses to start on mismatch). Full training provenance and the
hyperparameter-search trail are in the Milestone 3 report and its MLflow experiment.