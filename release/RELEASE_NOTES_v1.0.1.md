irAE-Map v1.0.1 (public edition): an open, clinician-curated crosswalk of immune-related adverse events (irAEs) of immune checkpoint inhibitor therapy to CTCAE v6.0 terms and grades and ICD-10-CM FY2027 codes.

What changed from v1.0.0 (MedDRA licensing; no mapping decision changed)
- Following written guidance from the MedDRA MSSO (ticket 208801, 2026-12-12), the public release now contains CTCAE v6.0 term names without MedDRA codes or hierarchy, plus ICD-10-CM.
- Removed from the public release: CTCAE MedDRA LLT codes, the MedDRA SOC column, the 397 FAERS reaction-term mappings and their openFDA counts, the FAERS search rules and candidate list, the bundled CTCAE and openFDA source files, and FAERS term names in the documentation.
- The complete mapping (918 mappings, identical in content to v1.0.0) is available to current MedDRA subscribers through a restricted Zenodo record; access is granted after the subscription is confirmed in the MSSO Self-Service application.
- map_id values are unchanged; data/curation/map_id_registry.csv keeps them stable across versions and editions.
- The pipeline runs on the public files alone; with the subscriber-only files added it rebuilds the full table.

Public edition contents
- 521 mappings across 36 irAE categories: 137 CTCAE v6.0, 384 ICD-10-CM code families (1,939 billable codes)
- Each mapping: role (primary, supporting, look-alike, companion), specificity, author confidence, clinical rationale
- Drug-cause companion codes T45.AX5- (from 2024-10-01) and T45.1X5-
- Codebook and mapping rationale document (public edition); limitations; provenance and reproducible pipeline

v1.0.0 is superseded by this version.

MedDRA® trademark is registered by ICH.

Dataset DOI: https://doi.org/10.5281/zenodo.25131584
Codebook and rationale DOI: https://doi.org/10.5281/zenodo.25131540
Subscriber edition (restricted, MedDRA subscribers only): https://doi.org/10.5281/zenodo.25131835

Read docs/LIMITATIONS.md before use. Built with AI assistance (Claude, Anthropic); mapping decisions by the author (data/curation/DECISION_LOG.md).
