# Retraining / Continuous Training (index)

Sprint 4 continuous-training pipeline. The full CT implementation lives in its own
notebook (kept whole, as the current sprint's work); this folder is an INDEX pointing to
it and to the CT evidence pack.

## Where the CT code + evidence live
- **Full CT notebook:** the capstone ships `Milestone_4_ContinuousTraining.ipynb` whole in
  the M4-notebooks area (RESTORE_MODE `gcs` = provenance run | `bundle` = reviewer path
  with zero creds).
- **CT evidence pack:** `lab12_CT_evidence/` carries the live-run results - promotion gate,
  v1_vs_v2 comparison, significance, seed variability, serving check, rollback drill,
  MODEL_CARD, and the bundled models.
- **Reviewer data:** `lab12_CT_offline/` (gold.csv + gold_manifest.json) is what the CT
  notebook's `bundle` mode reads - no credentials needed.

## The CT result (for the README / report)
Gate passed (quality-only, latency row removed by instrument-validity reasoning); v2
promoted per the module's decision instrument. The frozen test set shows **no reliable
improvement** (McNemar p>0.05) - the honest, well-argued conclusion. Full story in the CT
notebook and the report section.