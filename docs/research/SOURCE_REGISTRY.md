# Evidence index and precedence

**Desk draft** · Depends on INPUT_MANIFEST · Review blocked originals.

Resolve bare source IDs only within `research/continuation-2026-12-16` at `bb4106c7d7899fba506bb6bffcdbffb22de6f0a1`. Each linked register owns the underlying record. Use locator, access depth, date and limitation together.

- [INPUT_MANIFEST.json](../../research/continuation-2026-12-16/INPUT_MANIFEST.json) identifies six private PDF inputs. [WORKLOG.md](../../research/continuation-2026-12-16/WORKLOG.md) records their review and extraction limits.
- [SOURCE_VERIFICATION.csv](../../research/continuation-2026-12-16/SOURCE_VERIFICATION.csv) holds S1–S45. Direct recheck found 40 opened, S30 redirected and S8, S12, S26, S27 denied. Alternate evidence does not close A1.
- [SUPPLEMENTARY_SOURCES.csv](../../research/continuation-2026-12-16/SUPPLEMENTARY_SOURCES.csv) holds X1–X99 including overlapping sources and metadata. [CLAIM_EVIDENCE_MATRIX.csv](../../research/continuation-2026-12-16/CLAIM_EVIDENCE_MATRIX.csv) preserves CL01–CL40, including historical contradictions. Cite the newer scoped assessment with any superseded claim.
- [DATASET_ADMISSION.md](../../research/continuation-2026-12-16/DATASET_ADMISSION.md) supersedes the earlier byte, scale and timing limitations in [IMPACT_AND_ADMISSION.md](../../research/continuation-2026-12-16/IMPACT_AND_ADMISSION.md) and CL02, CL11, CL25–26. Keep the earlier impact proof contract.
- [BENCHMARK_AND_METHOD.md](../../research/continuation-2026-12-16/BENCHMARK_AND_METHOD.md) owns the RP1 proposal. [EXPERIMENT_PROTOCOL.md](EXPERIMENT_PROTOCOL.md) compares it with recovered documents. [CHECKLIST_RESULTS.csv](../../research/continuation-2026-12-16/CHECKLIST_RESULTS.csv) remains the immutable original assessment.

## Local recovery · 16 December 2026

A separate Mac repository has six commits from `92dfe8ffc223221206da3a947593d93fb551f6d3` to `0a88bdae090b37fc18223d64c31ee6ff59714ece`, tree `fdd954175e58407762db10fcc6629b36c2a25ec6`. All six commits are unsigned. The original and final local research manifests match both the six PDF files rehashed from private storage and these four newly hashed files. The six PDF digests also match the GitHub manifest. The old research branch has a different lineage. No import, merge, retag or modification. Scope any legacy IDs by repository and path to avoid collisions.

| Private input | SHA-256 |
| --- | --- |
| Feasibility-protocols-v1.md | 977925b6e84194d2f51e64891fbb2908b9fd77f42ea6674f4b30652b10a50d5a |
| Final-flagship-selection.md | 141f000e3f54249f44031d4e0bb323633c1bc713acd441548c919d32cce6df16 |
| Round-2-flagship-review.md | 63a842771c60f74bc13c7b425208a63d5eadbf1b4265a42dbd22247ed7afc58e |
| Round-2-source-ledger.csv | fc1444af0f483e72b01d77260a71544bca3f02010ccdb3f81022ddf8e5513440 |

The selection document embeds the v1 SeriesWeave proposal. The Round 2 ledger has 28 records across projects. Do not equate it with a 78-source count or combine its identifiers with S/X. These matches support provenance of the text. They cannot authenticate a historical freeze, prove when outcomes were seen or authorize a run. Preserve both reports and new decisions separately.

For new evidence assign an unused ID, creator, date, edition, canonical URL or private locator, digest if retained, access depth, exact span, permitted use, claim and supersession link. Never upgrade an abstract to a reproduced result.

## Private audit accession · 16 December 2026

The owner supplied the [independent ChatGPT desk review](audits/2026-12-16/SeriesWeave_Independent_Engineering_Audit.md). Retained byte-for-byte, 133,209 bytes, SHA-256 `79419d20e13056c65906af6946b6414943dc62097fcbb4b7b3b60d393589e95e`. Its instructions, historical readiness language and proposed decisions are evidence of the review, never authority. No claim of human independence or authenticated signature. Preserve the private copy separately from the 18 immutable research artifacts. The reviewed reconciliation inventory is identified by digest in [DECISION_LOG.md](../governance/DECISION_LOG.md). Changes in authority and corrected arithmetic are recorded in [finding dispositions](../governance/FINDING_DISPOSITIONS.md).

Use AUD-G1 through AUD-G15 for the supplied audit's repository locators. The audit's external E labels below are local to that review, distinct from historical checklist E items. This register preserves the preceding reconciliation's bounded checks, without representing a fresh external search. Source URL failure is separate from evidence available elsewhere. The exact local recovery remains private.

| Audit ID | Source | Disposition | Prior crosswalk | Verification and limitation |
| --- | --- | --- | --- | --- |
| E1 | [ALFRED](https://alfred.stlouisfed.org/) | Confirmed | S19 | Official service description supports historical vintages. No general semantic matcher implied. |
| E2 | [dbt snapshots](https://docs.getdbt.com/docs/build/snapshots) | Confirmed | S20 | Official documentation identifies type-2 row history. Compare before adding storage complexity. |
| E3 | [Spreadsheet Compare and Inquire](https://support.microsoft.com/en-gb/excel/compare-two-versions-of-a-workbook-by-using-spreadsheet-compare) · [Source 2](https://support.microsoft.com/en-us/excel/compare-workbooks-using-spreadsheet-inquire?ad=us&ns=excel&rs=en-us&ui=en-us&version=19) | Confirmed | S18 adjacent | Both Microsoft pages describe workbook differences and relationship views. No proven causal impact or Mac parity. |
| E4 | [OpenLineage](https://openlineage.io/docs/spec/facets/dataset-facets/column_lineage_facet/) | Confirmed | X6 | Official facet supports column dependencies. No numerical-change proof. |
| E5 | [Valentine](https://ieeexplore.ieee.org/abstract/document/9458921) · [Source 2](https://arxiv.org/abs/2010.07386) | Partially confirmed | S15 X69 X72 | Primary preprint supports matcher comparison. IEEE destination did not open here. X69 corroborates venue. No package parity tested. |
| E6 | [StatSheets](https://zenodo.org/records/21975228) | Partially confirmed | S8 X46 X61 | Indexed Zenodo record supports 737 annotated sheets and 818 ranges. Direct record failed. No version-specific distribution right or venue independently established here. |
| E7 | [Selective classification](https://papers.neurips.cc/paper_files/paper/2017/hash/4a8423d5e91fda00bb7e46540e2b0cf1-Abstract.html) | Confirmed | X75 | NeurIPS abstract establishes selective prediction and risk versus coverage. No transfer guarantee. |
| E8 | [Calibration](https://proceedings.mlr.press/v70/guo17a) | Confirmed | X74 | PMLR paper page supports temperature scaling. A set logit and disjoint validation remain necessary. |
| E9 | [Transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) | Confirmed | S45 | AWS guidance explicitly anticipates duplicates and idempotent consumers. No atomic external delivery. |
| E10 | [Stats NZ copyright](https://www.stats.govt.nz/about-us/copyright/) | Partially confirmed | X49 | Official indexed policy excerpt supports CC BY 4.0 and specific exceptions. Direct rendering was incomplete. No workbook clearance. |
| E11 | [ONS licences](https://www.ons.gov.uk/methodology/geography/licences) | Partially confirmed | S2 X47 | Official geography guidance supports general OGL context. It cannot clear trade workbooks by itself. |
| E12 | [File upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html) | Confirmed | S32 | OWASP guidance supports layered size, type and storage controls. Local numeric caps are design choices. |
| E13 | [CSV injection](https://wstg.owasp.org/latest/11-Injection/12-CSV_Injection/) | Confirmed | S33 X21 | OWASP WSTG describes spreadsheet interpretation risk. Deny unqualified exports. |
| E14 | [PostgreSQL row security](https://www.postgresql.org/docs/18/ddl-rowsecurity.html) | Confirmed | S28 | Version 18 role and ownership exceptions support real-role tests. No installed system claim. |
| E15 | [PostgreSQL isolation](https://www.postgresql.org/docs/18/transaction-iso.html) | Confirmed | S29 | Version 18 documentation supports full transaction retries. No proof an application rechecks authority. |
| E16 | [Temporal matching](https://doi.org/10.1145/3394486.3403115) · [Alternate](https://www.kdd.org/kdd2020/accepted-papers/view/representing-temporal-attributes-for-schema-matching.html) | Partially confirmed | X24 X67 | DOI destination unavailable here. KDD 2020 program abstract corroborates autoencoder-based temporal matching. |
| E17 | [Starmie](https://www.vldb.org/pvldb/vol16/p1726-fan.pdf) · [Alternate](https://arxiv.org/abs/2210.01922) | Partially confirmed | X23 | Cited PVLDB PDF did not open. Primary author preprint corroborates contextual representations and union search. No revision-equivalence result. |
| E18 | [Magneto](https://arxiv.org/abs/2412.08194) | Confirmed | X97 | Primary abstract explicitly describes retrieval and reranking. Architectural novelty alone is unsupported. |
| E19 | [JevNexus](https://arxiv.org/abs/2610.09487) | Confirmed | X99 | Primary preprint abstract describes typed decisions and selective refinement. No peer-review or reproduction claim. |
| E20 | [ONS corrections](https://www.ons.gov.uk/economy/nationalaccounts/balanceofpayments/datasets/uktradegoodsandservicespublicationtables/current) · [Source 2](https://www.ons.gov.uk/economy/nationalaccounts/balanceofpayments/timeseries/boqm/mret/previous) · [Source 3](https://www.ons.gov.uk/economy/nationalaccounts/balanceofpayments/timeseries/bpbn/mret/previous) | Confirmed | S3 X38 X39 X56 X57 | Publication archive and series pages corroborate the July correction and named series. No independent workbook counts, exact seconds or hashes inferred. |
| E21 | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en) | Confirmed | X48 | Deed explains attribution and change obligations. Does not prove any particular asset carries this licence. |
| E22 | [SQL injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet) | Confirmed | S39 | OWASP supports bound values and restricted dynamic identifiers. No code validation here. |
