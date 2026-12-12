# Decision log

*Plain-language note: a dated record of the author's instructions that shaped the review workbook, so anyone auditing the table can see how decisions were made.*

## 2026-10-13, Onyekachi Innocent Ike-Okpe

- **Review method (option B):** accept every drafted suggestion (role, confidence, rationale) unchanged. Recorded in the workbook as `author_role = accept`, `decided_by = O. I. Ike-Okpe`, `decided_on = 2026-10-13`. Released rows show `decision_type = author accepted suggestion`.
- **Rows without a suggestion** (proposed_role = review): no decision given, so not released in v1.0. Count at time of decision: 132 ICD-10-CM families and 33 FAERS terms. They remain in the workbook for a later version.
- **E27.1 Primary adrenocortical insufficiency** (ADRENAL_INSUFFICIENCY): author set confidence to **High** (suggestion was Moderate). Recorded as an author decision.
- **Setup questions 1 to 3: defaults.** Keep the 36 categories (no cholangitis or gastritis category in v1.0); companion codes T45.AX5- from 2024-10-01 and T45.1X5- before, symptom codes supporting only; 13 checkpoint inhibitors.
- **Question 4 (confidence scale):** author clarified that confidence is High for all rows. Author chose (option 1) to publish two columns: `confidence` = High for every released row (the author's confidence that each row's role is correct), and `specificity` = the drafted High / Moderate / Low rating of how specific a code is to the irAE. E27.1 specificity also set to High.
- **Question 5:** author details as above; affiliation "Independent Researcher". Licenses not specified, so defaults: CC BY 4.0 (table, documents), MIT (code).

## 2026-10-13, corrections to drafted suggestions after the author's blanket acceptance

Found by Claude's spot checks of the first build. Because the author's instruction was "accept the suggestions", rows marked `accept` now resolve to the corrected suggestions below. The author confirmed on 2026-10-13 that everything had been cross-checked and approved publishing.

- **Infection and tumor terms checked first.** In the FAERS suggestions, infectious and tumor-related reaction terms are now checked before any category pattern, so they can only be look-alikes. This changed four ENCEPHALITIS terms and one TMA term from primary to look-alike.
- **FAERS clinical corrections** in DIABETES (three terms), OPTIC_NEURITIS, DERM_SCAR, APLASTIC_ANEMIA, AIHA and DERM_INFLAMMATORY (one term each): roles changed to look-alike or supporting after review of every primary FAERS term. The OPTIC_NEURITIS correction matches ICD-10-CM H46.3 (toxic optic neuropathy), which is a look-alike in the public table. *The FAERS reaction terms themselves are listed in the subscriber-only edition of this log (see the 2026-12-12 entry).*
- **ENCEPHALITIS / MYELITIS:** G04.89 Other myelitis moved from an ENCEPHALITIS primary to a MYELITIS primary (look-alike under ENCEPHALITIS). G04.02 Postimmunization ADEM is a look-alike.
- **Rationales rewritten** from short labels (552 of 916 were under 30 characters, e.g. "Core terms") into full sentences. Each now says what the item is, its role for the category, and, for FAERS terms, how many reports name a checkpoint inhibitor.
- **Accept applied to two rows** that gained a suggestion through these fixes: ICD-10-CM MYELITIS G04.89 and one FAERS HEPATITIS term (look-alike).

## 2026-12-12, Onyekachi Innocent Ike-Okpe: version 1.0.1 (MedDRA licensing)

- **Why:** to bring the public release in line with MedDRA licensing. The author asked the MedDRA MSSO Help Desk, which replied on 2026-12-12 (ticket 208801): CTCAE v6.0 term names may be republished openly without MedDRA codes or hierarchy; the full mapping, including FAERS reaction terms, may be shared through a restricted repository after confirming each requester's MedDRA subscription in the MSSO Self-Service application, with periodic re-confirmation; the acknowledgment "MedDRA® trademark is registered by ICH." is correct.
- **Public edition (this repository, CC BY 4.0):** CTCAE v6.0 term names and grade text, and ICD-10-CM. Removed: the CTCAE MedDRA LLT codes (`code` is blank for CTCAE rows), the MedDRA SOC column, all FAERS reaction-term rows and FAERS count columns, the FAERS search rules, the bundled CTCAE and openFDA source files, and FAERS reaction-term names in the documentation.
- **Subscriber edition (restricted Zenodo record):** the complete v1.0.1 table, identical in content to v1.0.0, with the FAERS terms, counts and CTCAE LLT codes; the full workbook, candidate lists, FAERS search rules and the unredacted decision log.
- **No mapping decision changed.** map_id values are the v1.0.0 values (data/curation/map_id_registry.csv), so public rows keep their IDs and the gaps are subscriber-only rows.
