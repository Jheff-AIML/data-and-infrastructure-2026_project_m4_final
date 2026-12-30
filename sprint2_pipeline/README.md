# Sprint 2 - EDA & Pipeline (exhibit)

Full-capability exhibit for the Sprint 2 (EDA + ETL/ELT pipeline) milestone.

**Exhibit copy** - the canonical module and full report live in the graded
[Sprint 2 milestone repo](https://github.com/Jheff-AIML/data-and-infrastructure-2026_project_m2); this folder is a
consolidated copy so the capstone repo is self-contained.

## Contents
- **`Milestone_Two.ipynb`** - the complete Sprint 2 notebook (EDA, cleaning, feature
  engineering, gold pipeline). Full copy, sanitised (all GCS paths are `{BUCKET_NAME}`
  placeholders).
- **`evidence_pass1.py` ... `evidence_pass6_queue.py`** - the standalone EDA evidence
  scripts behind the notebook's data-integrity claims.

## Where to look
- Storage / split / provenance story (Sprint 1 & 2): see the gold pipeline cells + the
  data split, sha256 manifest, and versioning in this notebook.
- EDA evidence: each `evidence_pass*.py` corresponds to a numbered evidence claim
  (EV1-EV9) in the report; `evidence_pass5_gold.py` builds the gold tier.

## Reproducibility
The gold output (the 10,000-row labelled dataset with sha256 `54564276...`) is shipped
under `lab12_CT_offline/` in this repo for the reviewer path. The canonical raw source and
full notebook history remain in the Sprint 2 milestone repo.