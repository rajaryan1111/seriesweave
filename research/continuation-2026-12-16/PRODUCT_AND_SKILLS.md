# Who would use this and what would count as evidence?

A statistics or reporting analyst must explain what a number meant at the time a report was issued, whether a publisher later corrected it and which claims now require review. X1 and X3 document the workflow problem. They do not establish willingness to adopt or pay.

## Comparison by task

| Existing capability | Where it already helps | Remaining question |
|---|---|---|
| ALFRED S19 and Eurostat X34 | Vintage queries. Eurostat records changes, so unchanged releases can be absent. | Can users distinguish unchanged delivery, missed release and unpublished correction? Check official calendars. |
| dbt S20, Iceberg S22, lakeFS S23 | Row history, table snapshots and version workflows respectively | Can a user reconstruct meaning across changed definitions and scales? Evaluate alongside these tools. |
| OpenLineage S21 and X6 | Jobs, runs and field relationships | Can known dependencies be separated from actual numeric effects? |
| Datafold S24 | Vendor documents cell-level comparison | Test against ordinary diff plus a human checklist. Does extra evidence reduce false escalations? |
| Microsoft S18, TableSense S16 and SheetBrain S17 | Region detection, structure and spreadsheet reasoning | Measure the added value of release context after a correct extraction. |

These are comparisons of documented functions, not assertions about missing features. In a future discovery session, ask analysts to bring a redacted example and walk through a prior correction, decision maker, timing and false alarms. Compare the existing workflow with a proposed evidence view showing original value, intended correction, actual reissue, source span, unit, remaining uncertainty and named affected outputs. Ask the analyst to identify what should not be republished. Record time, correct scope, missed consumers and willingness to repeat. Stop expansion if simple diff and review suffice.

**India lead.** The 5 June 2026 MoSPI GDP note X35 distinguishes the February transition to base year 2022–23 from later Q4 information incorporated into annual estimates. This is a promising definition-versus-update case. No paired workbook, reuse clearance or independent evaluation label follows from a PDF. Eurostat X34 is a structured vintage alternative for temporal tests, not proof of historical spreadsheets. See DATASET_ADMISSION.md for the follow-up on these routes, World Bank, IMF, OECD, RBI and Statistics Canada.

## Portfolio and curriculum

The employer pages are snapshots of job descriptions. They make no promise of availability, compensation or shortlisting. Only X30 explicitly supports a stipend among the examples cited here. Confirm eligibility and compensation separately.

| Role signal | What to demonstrate later | Priority and limit |
|---|---|---|
| Amazon SDE I, X29, India including Bengaluru, 2028 graduation condition | Python, data structures, graph traversal, assignment, object boundaries and deterministic tests. Explain worst-case growth and memory. | Core CPU engineering. No claim about personal eligibility. |
| Enterpret ML intern, X30, onsite Bengaluru, stipend mentioned | Testable Python, regression monitoring and one deep retrieval or evaluation result. Compare lexical and semantic retrieval on valid citations. | Evaluation core. Generative retrieval conditional. No degree inference. |
| Karya AI evaluations, X31, Bengaluru, current or recent bachelor's or master's | Data pipelines, disagreement analysis, experiment reporting, reproducibility and human quality control. | Core applied ML and research. Independent staffing essential. Pay unverified. |
| Google customer and partner engineering, X32, Bengaluru, penultimate-year BS/MS | Explain schema drift to a user. SQL, a small typed accessible review interface and error recovery. | Supporting backend and forward-deployed evidence. No requirement to add a frontend framework. |

Core mathematics includes probability, clustered statistics, sparse linear algebra, optimization and derivatives of regularized loss. Demonstrate with an auditable model comparison, not a notebook count. Core systems evidence includes SQL history, ingestion, lineage, role checks, recovery, performance profiles and adversarial fixtures. Supporting MLOps, observability, versioning and CI should reproduce one result from a manifest and reveal drift. NLP embeddings, fine-tuning, OCR, multimodal models, graph retrieval, prompt evaluation and container deployment each need a documented error class or portability gap. Defer distributed queues, Kubernetes, orchestration frameworks and paid cloud until measured demand. A structured human review loop needs no autonomous publication agent.

**Cost reality.** X33 documents 750 free instance hours per workspace per month, web service idle spin-down after 15 minutes, and free PostgreSQL expiry after 30 days. This rules out relying on that free database for durable audit history. Prefer a local offline demonstration. Budget storage, restore, egress, independent review and engineering time separately for production. No service activated.

**Against AEGIS.** The local checkout was absent. A pinned GitHub review follows. Compare future commits side by side on independently trained model gain against strong controls, unseen-source transfer, exact version reconstruction, human review cost, failure recovery, security regressions and reproducibility by a second operator. Require artifact IDs, denominators and failed runs on both sides. No blended score or superiority claim. The present gap is empirical evidence of an incremental learning benefit.

### Pinned AEGIS evidence recovered via GitHub

At commit 03d39a404e9a2b674528649fa1293a8f1f993b1c, X41 reports 83/110 versus 108/110 correct first decisions. Incorrect leads among those issued fell from 20/63 to 0/48, while disturbance coverage fell from 63/90 to 48/90. Two queue cases were incorrectly held. The reported interval for 0/48 reaches 7.4%. The controlled run shared a host and application. These are reported outcomes, never independently rerun here.

X42 gives a locked replication workflow and development/validation separation. X43 checks persistence, missing observations, hold decisions and invalid input. X44 specifies scoped, expiring read access and segregation. X45 separates the simulated-provider lab from the instrumented demonstration. A protocol or test file cannot certify live deployment. The earlier local checkout is still absent.

The benchmark to surpass is credible failure disclosure and reproducibility. Require paired coverage and error results, blind external release families, audited human time, reproducible negative cases and exact replay. SeriesWeave must additionally demonstrate a learned gain and temporal reconstruction on lawful material. Cross-task percentages provide no ranking.
