# Verification checklist for irAE-Map v1.0.1 (MedDRA licensing release)

*Plain-language version: v1.0.1 changes no mapping. It removes MedDRA content from the public release so that it matches what the MedDRA MSSO approved (ticket 208801, 12 December 2026). Check these items before anything is published. About 30 minutes. Publishing waits until your attorneys confirm.*

## Part 1: Does the public edition match what MSSO approved? (10 min)

- [ ] Open `data/processed/irae_map_v1.0.csv`. The `vocabulary` column has only `CTCAE v6.0` and `ICD-10-CM FY2027`; there are no FAERS rows and no `faers_*` columns. ___
- [ ] Filter `vocabulary` = CTCAE v6.0: the `code` column is blank on every row (no MedDRA LLT codes). ___
- [ ] `data/curation/candidates_ctcae.csv` and the CTCAE sheet of the review workbook have no `soc` column and no 8-digit codes. ___
- [ ] The review workbook has no FAERS sheet; `data/curation/candidates_faers.csv` is gone. ___
- [ ] `data/raw/` holds only the ICD-10-CM files and `PROVENANCE.txt` (the CTCAE spreadsheet and PDF and the openFDA files are not in the repository). ___
- [ ] The rationale document (public edition) has no FAERS tables and carries "MedDRA® trademark is registered by ICH." ___
- [ ] Claude's automated scan of every public file found no MedDRA codes, no MedDRA SOC names and no FAERS-specific reaction terms (the scan report sent with this draft). ___

## Part 2: Nothing changed except the removals (5 min)

- [ ] `data/processed/qa_report.txt` ends with `PROBLEMS` / `none`. ___
- [ ] Public rows: 521 (137 CTCAE + 384 ICD-10-CM); same `map_id` as in v1.0.0. The gaps in the numbering are the 397 FAERS rows. ___
- [ ] The subscriber edition table has 918 rows and is identical to v1.0.0 apart from `irae_map_version` and `status` (checked by Claude when the draft was built). ___

## Part 3: Subscriber package and access (10 min)

- [ ] The subscriber package opens with `README_SUBSCRIBERS.md` stating that it is for current MedDRA subscribers only, with the trademark line. ___
- [ ] You know how you will check subscriptions: MSSO Self-Service application, https://ssa.meddra.org, before granting access on Zenodo. ___
- [ ] You have chosen how often to re-check existing grantees (the MSSO did not set a period; the release plan suggests every 12 months and whenever MedDRA's subscription year renews). ___

## Part 4: Before anything goes public

- [ ] Your attorneys have confirmed you should publish v1.0.1 and correct the earlier release. ___
- [ ] Rebuild with `--final` (removes the draft stamps): `python code/03_build.py --final && node code/04_document.js --final`. ___
- [ ] Evidence log row written on release day. ___
