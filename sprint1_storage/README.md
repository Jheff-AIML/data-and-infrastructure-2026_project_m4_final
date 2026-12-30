# Sprint 1 - Storage & Data (index)

Sprint 1 in the rubric covers data storage, file formats, versioning, split strategy and
leakage prevention. These are realised across **two milestones**, not one: the **Milestone 1**
notebook established the storage architecture, formats, versioning, and the 80/10/10
stratified split with its leakage rules, and the **Milestone 2** notebook built the
**gold pipeline** (bronze/silver/gold tiers, chained sha256 manifest) that hardened and
finalised them. So the Sprint 1 evidence lives across the M1 notebook and the M2 gold
pipeline - this folder is an INDEX pointing to both.

Both notebooks are shipped as full exhibits in this repo (`Milestone_One.ipynb` here,
`Milestone_Two.ipynb` in `sprint2_pipeline/`), so the capstone is self-contained for the
Sprint 1 rubric content.

## Where the Sprint 1 evidence lives
- **Milestone 1 notebook (foundational storage/split/leakage design):** `Milestone_One.ipynb`
  in this folder - full copy, sanitised (all GCS paths are `{bucket_name}` placeholders).

  **Exhibit copy** - the canonical module and full report live in the graded
  [Sprint 1 milestone repo](https://github.com/Jheff-AIML/data-and-infrastructure-2026_project_m1); this copy is a
  consolidated record so the capstone holds the complete Sprint 1 story.
- **Gold pipeline + split + provenance (sha256 manifest, versioning):** `Milestone_Two.ipynb`
  in `sprint2_pipeline/` (the bronze/silver/gold build, 80/10/10 stratified split with
  seed 42, drop-set and leakage reasoning).
- **Gold dataset + manifest (the reviewer data):** `lab12_CT_offline/` ships the 10,000-row
  gold CSV + its sha256 `54564276...` manifest.
- **Canonical graded repo:** the Sprint 2 milestone repo
  ([data-and-infrastructure-2026_project_m2](https://github.com/Jheff-AIML/data-and-infrastructure-2026_project_m2)).

## Note on M1
Sprint 1 in the final project trace is the rubric's Sprint-1 category, realised cumulatively
across Milestones 1 and 2 (see the opening note) rather than one dedicated notebook. The M1
milestone's founding leakage decision - dropping the raw `Days_Between...` trap - is carried
forward narratively in the report (see the Sprint 2 exhibit README). M1 is shipped here as a
full exhibit copy of its canonical repo (the graded milestone home).