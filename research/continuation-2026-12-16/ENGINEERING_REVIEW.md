# Provisional architecture and defensive review

Scope is research only. The [threat review](THREAT_REVIEW.csv) reassesses V1–V24 and adds V25–V36. H/M/L represent qualitative likelihood and severity before controls assuming the named feature is enabled. Public uploads and shared tenants increase exposure. No control has been run. Context references justify the premise, not a standards mapping for every proposed measure.

## Publication safety

Protect raw workbooks, restricted annotations, tenant evidence, approvals, manifests and signing keys separately. An authorized fetcher writes quarantine only. A short-lived unprivileged worker has read-only input, no network, no keys, a scratch quota and a single validated output channel. Permit explicitly supported XLSX and UTF-8 CSV only. Reject encrypted, active, ambiguous, linked, embedded or unsupported packages. Parse formula tokens as inert evidence only. Reject unknown dependencies. Never execute a macro, formula or supplied program. X20 warns about default XML protections. X21 rules out universal CSV escaping. Prefer typed inert exports with explicit reader compatibility and refuse unsafe cases.

Proposed initial caps for a small-file trial only, subject to measuring admissible files later. 16 MiB incoming, 128 MiB actually expanded, 100:1 expansion ratio, 2,000 entries, no nested archives, 500,000 populated cells, 32 KiB per text value, 512 MiB worker memory, 30 s CPU and 60 s wall time. Count sparse dimensions, shared strings and metadata independently. Stop on first limit, record reason without content and remove scratch. Cap requests before multipart parsing. Flag rejected legitimate files in coverage.

* **Prepare.** Version an immutable object, verify its digest and retention, then assemble a manifest over exact versions and policy, rights, transformations and intended audience. No direct public object paths. Deduplicate exact deliveries within scope only. Same release ID with another digest is a conflict. Same digest with a distinct release retains the event.
* **Review.** Require independent authorized approval for corrections, binding tenant, parent head, manifest hash, target, policy and role revision, expiry and a single-use nonce. Any change invalidates it. A solo demonstration cannot satisfy independent production approval.
* **Commit.** In one serializable SQL transaction recheck authority, policy and expected parent, consume approval, create immutable history, advance a single root pointer, append audit and insert ordered outbox event. Reject a stale parent. On serialization failure restart all checks, with bounded retries and no side effects inside. S29. A crash before commit leaves at most private staged material. Resolve ambiguous commit responses by request ID.
* **Read.** Pin a manifest per read. Check current entitlement and object availability. Missing or corrupt object means unavailable, alert and reconcile. Do not return a mixture or silently substitute old content. Strong single-store consistency (X22) cannot make SQL and file writes atomic. Retention pins and a delayed, reference-checked garbage collector are required. Clients may already hold prior copies.
* **Deliver and recover.** Outbox delivery may repeat (S45). Require consumer deduplication by event ID, per-target sequencing, gap detection, retry budget and manual reconciliation of unknown external outcomes. Track external visibility independently. Rollback is a new authorized pointer event. Keep original audit subject to lawful expiry. Signed audit checkpoints require an independently controlled witness to detect rewriting.

Future evidence must include two concurrent publishers sharing a parent, stale approval, rights change, delayed arrival, duplicate delivery, corrupt or missing object, crash at every transition, repeat after acknowledgment loss, point-in-time restore and rollback. Require exactly one committed successor per parent on the active branch, no unauthorized delivery, historical lookup equality and deduplicated consumer effects within stated scope. Report rejected and unavailable requests, latency p50/p95/p99, completed releases per wall hour, peak resident memory, worker queues, retries, backlog and recovery time. Agree RPO/RTO with users before testing. Test expand/backfill/contract migrations and old reader compatibility. Require authenticated scoped access, idempotency keys, versioned schemas, keyboard-operable review, restore runbook, redacted tracing and incident ownership before shared use.

## Candidate security advisories

Official or reviewed advisory sections are indexed as X13–X20 and S31. Each fix below applies only to the cited issue. Do not select a version from this list alone.

| Component | Scope in consulted record | Decision |
|---|---|---|
| PostgreSQL X13 CVE-2026-14666 | Versions before 18.6, 17.11, 16.15, 15.19 or 14.24 in those branches | Role changes can invalidate assumptions about cached access. Test revocation under pooled connections. |
| PostgreSQL X14 CVE-2026-116311 | Before 18.7, 17.12, 16.16, 15.20 or 14.25 respectively | Check restrictive policy lifecycle and privileges. X15 lists 14 as unsupported. Use current supported patched branches only. |
| SQLite S31 §11 | WAL-reset issue likely 3.7.0–3.51.2, corrected in 3.51.3 and backports 3.44.6 and 3.50.7 | Relevant to overlapping write/checkpoint connections. Check linked runtime, prefer a single writer for a pilot. |
| python-multipart X16 CVE-2026-42561 | <0.0.27, fixed 0.0.27 | Applies before a worker sandbox if parsing uploads. Avoid multipart in a local pilot. |
| Starlette X17 CVE-2025-54121 | <0.47.2, fixed 0.47.2 | Large upload processing. Verify the framework's actual allowed transitive versions. |
| PyTorch X19 CVE-2025-32434 and X18 CVE-2026-24747 | First <2.6.0 fixed 2.6.0. Second ≤2.9.1 patched ≥2.10.0 per advisory. | A weights-only switch is insufficient assurance. Avoid untrusted checkpoints, remote code and arbitrary serialization. |

No lockfile or installed project exists here. Prior to any authorized build require current advisory checks, licence compatibility, reproducible ARM64 resolution, build provenance, a software bill of materials, secret and static scans and signed releases. For shared operation add isolated dynamic testing on owned fixtures, container and dependency patch review, short-lived credentials and regression evidence for each row. S40, S42. No deployed security assurance follows.

## Decisions reconsidered against Volume 15

| ADR | Question and proposed disposition | Trade-off, reversal and evidence needed |
|---|---|---|
| 001 | Record store. Files plus SQLite for a solo screen, PostgreSQL if shared review. | S31 low overhead versus S28–29 role and concurrency needs. Migrate via version manifests when coordination exceeds one writer. No owner or BYPASSRLS app role. |
| 002 | Analytics. Omit DuckDB until a repeatable scan bottleneck. | Compare SQL with read-only Parquet on identical snapshots including memory. S30 native access mode matters. Derived files require the same tenant controls. |
| 003 | Parsing. Isolated inert extraction only. | S32–37 and X20. Unsupported files reduce coverage. Switch parser only after differential fixtures, resource and denial tests. |
| 004 | LLM. No required model client. | S17, S43. Compare local evidence extraction against deterministic retrieval on citation accuracy and reviewer time. Remove if leakage or no gain. |
| 005 | Matching. Keep conventional and shallow learners separate. | S15 and X23–25. Only add an encoder after an attributable residual gap, lawful labels and measured memory. |
| 006 | Decisions. Accept, clarify or reject plus unresolved record state. | Cost uncertainty can dominate scores. Default to review. Revisit after elicitation and calibration by source. |
| 007 | Impact. Separate edge, effect and proof level. | X1, X3, X6. Extra annotation burden protects against overstating reachability. Expand scope only with replay evidence. |
| 008 | Publication. Manifest pointer plus outbox for external delivery. | S29, S45, X22. If everything fits a single transaction, compare storing small objects in SQL. Restore and concurrency tests decide. |
| 009 | Audit. Append-only service role plus external digest witness. | Local hash chains alone can be rewritten. Balance independent retention against deletion requirements. Require restore comparison. |
| 010 | Deployment. CLI first, modular service with separate isolated worker only when shared. | Separation of parser privileges is necessary even on one machine. Split services only for measured load or isolation. Compare operating and failure costs. |
| 011 | Rights. Gate each use and every derived artifact. | S2, S6, X9, X12. Exclusion reduces coverage. Reopen only with item-specific evidence or specialist review. |
| 012 | Evaluation. Group by publisher, release family and chronology. | Source-only split risks shared templates. G30 controls eligibility. If insufficient, narrow claim explicitly and seek protocol approval. |

## Profiles, retrieval and resources

All figures are planning envelopes in GiB, not measurements. On an 8 GB unified-memory Mac reserve roughly 4 GiB for OS, IDE, browser and other use, target ≤3 GiB incremental peak and keep remaining headroom. Recalculate from actual available memory before running. Avoid concurrent heavy phases.

| Profile | Candidate envelope and decision |
|---|---|
| A, feasibility | Native CPU Python, SQLite and files. Allow 0.5 parser + 0.5 coordinator + 1.0 features. Fit models in a separate phase. No VM. |
| B, local review | 0.5 database + 0.4 API + 0.5 worker + 0.5 UI increment + 0.5 buffers. Reserve additional headroom. Stop services for encoder work. Prefer plain accessible UI to a second development server. |
| C, small team | Separate host. Start capacity planning at 2 OS + 2 database + 1 services + 2 workers + 1 telemetry and cache. Add safety margin, backups and storage separately. Benchmark before provisioning. |
| D, enterprise | Size independent pools as concurrent jobs × measured high-water memory plus queue, cache and failover headroom. At four 0.5 worker limits, workers alone need 2 plus overhead. No credible total without workload and availability targets. |

100,000 cached 384-dimensional float32 vectors need 153,600,000 bytes before index overhead (S44). A 22-million-parameter example at four bytes per parameter takes 88 MB for weights alone, roughly 352 MB with gradients and two equal-sized optimizer moments, excluding activations. No promise about batch fit. Compare native CPU first, Apple Metal prerequisites (X26) and CoreML provider coverage (X27) only if justified. Defer MLX, low-rank adaptation, quantization and remote GPUs pending measured bottlenecks and equivalence checks.

Start retrieval with authorized, as-of filtered exact identifiers and lexical search. If descriptions are missed, compare hybrid retrieval and reranking against the same admissible corpus. Verify every cited span and abstain on conflict. Use typed transformations from an allowlist with units, preconditions, review and inverse or snapshot recovery. Keep a deterministic workflow ledger. No vector service, LangGraph, autonomous tool authority or external model required. A durable orchestrator needs measured recovery complexity. Keep costs local and optional, avoid promises about free hosting or production. A recorded offline demonstration is the fallback.

## F4 · proposed state machine and verification obligations

This refines ADR-001, 008 and 009. The authoritative publication is one SQL manifest transition per tenant and target. Strong consistency of a separate object service cannot guarantee simultaneous object availability. X80 retention protects a particular version and permits other versions and delete markers. Pin version and digest, never resolve by latest object name. X81 row locks justify serialization only if **all** writers and revocations use the same protocol.

**Time.** Preserve observation validity, publisher event and supersession, UTC receipt, system acceptance transaction sequence, internal publication sequence and delivery acknowledgements separately. Missing timestamp precision stays unknown. Corrections can share a valid interval. A late revision can extend history without moving the current head. Determine order from publisher evidence, quarantine conflicting predecessors, and require explicit review before replacing a newer effective vintage.

**States.** Use immutable attempt ID, tenant, target, operation ID and request hash. RECEIVED → STAGED after private durable version verification → VALIDATED after complete manifest, rights, typed dependency and policy checks → APPROVED on independent signed review → COMMITTED only through the transaction above. No precommit state is externally visible. Rejection, expiry, stale digest, revoked authority or parent mismatch terminate the attempt as HELD. Re-evaluation creates a linked new attempt. A transient crash resumes only from the last verified boundary. Same operation and body returns the recorded outcome after authorization. Changed body conflicts. Committed events are terminal. A later commit can supersede one without editing it.

At commit lock the tenant policy and revocation epoch, target head and approval in fixed order. Recheck approver and caller scope, separation, epoch, trusted clock and expiry at the authorization decision. Consume a unique bound nonce. Make policy updates use the same locks and advance the epoch. Fail closed when an external identity provider cannot prove freshness. A revocation ordered after commit blocks subsequent access and undelivered work as applicable. A pre-existing external copy cannot be recalled by this design.

Track serving independently as CLOSED, VERIFIED or DEGRADED, initially CLOSED until reconciliation. Check entitlement and pin the whole manifest for every request. Verify all required version bytes in private storage before offering a completed response. Consumers accept a transfer only after verifying the manifest and whole-response digest. Interrupted transfers are incomplete. Delivery separately follows PENDING → LEASED → ACKED with lease expiry back to PENDING for idempotent destinations, or UNKNOWN → reconciled ACKED or authorized retry. Permanent denial goes to HELD. No automatic retry of an ambiguous irreversible action.

| Safety invariant | Failure boundary and future oracle |
|---|---|
| I1 Private until commit | Interrupt before upload, after each part, after staging and before approval. No head or public object appears. Reconcile durable requests, retire only unreferenced objects after lease and retention checks under a deletion fence. |
| I2 Fresh single approval | Change every binding, race expiry, revocation, two publishers and two submissions with the same parent. At most one successor, no reused nonce, stale attempt held. Retry from a fresh transaction with live policy. |
| I3 Atomic history | Interrupt each SQL step and lose the response after commit. Requery operation on the authoritative store. Exactly the old state or one complete successor with audit and event. Never recreate a successful commit on timeout. |
| I4 Whole reads | Remove, corrupt or deny a pinned object before and after commit and during restore. Stop serving that manifest, alert, repair from a verified identical copy and recheck before reopening. No implicit fallback or mixed reads. |
| I5 Ordered effects | Lose an acknowledgement, inject duplicate, gap and reordered deliveries. Require unique event and sequence in consumer inbox with local effect in one transaction. Hold gaps and reconcile unknown effects against receipts. |
| I6 Historical integrity | Replay late, conflicting and duplicate source events, then request rollback. Require stable old as-of digests and a newly approved compensating manifest. Old rights are checked again. No history truncation. |
| I7 Recoverable recovery | Fence writers and delivery, restore private snapshot and log, reconcile epoch, deletion ledger, retention, versions, head ancestry, outbox and independent signed audit anchor. Kill recovery after each durable checkpoint. Restart under a new fence, verify completed steps again, replay pending steps idempotently. Divergence or uncertain revocation keeps access closed pending independent sign-off. |

**Threat review.** V1–V36 retain individual future checks. For ADR-003 count actual streamed cell elements including sparse and styled entries, independent of claimed dimensions. MRET's A1 declaration disproves dimension-only validation. Retain small-file rejection until isolated streaming qualifies. Distinguish inert external hyperlink text from external data relationships. Strip links from previews and never resolve them. Hold unknown relationships and active content. Treat all extracted text as untrusted data even inside a model prompt. No tool authority, model-selected URLs, unscoped cache or executable model format. Require snapshot signatures, file hashes, pinned decoder versions, restricted token and tensor shapes, and separate tenant and time filtering before retrieval. Retention applies to prompts, vectors, backups and logs. Never promise both perpetual immutability and unconditional deletion.

## Environment and operating cost check

Review target only, native CPython 3.12 on macOS 14 arm64, CPU first. Metadata checks X90–96 found the following potential intersection. No packages installed or resolved.

* NumPy 2.2.6, SciPy 1.15.3 and scikit-learn 1.7.2 list native wheels. SciPy permits NumPy ≥1.23.5 and <2.5. Scikit-learn requires NumPy ≥1.22 and SciPy ≥1.8 plus joblib and threadpoolctl. BSD-family terms require preserving relevant notices, including bundled libraries.
* openpyxl 3.1.5 is MIT, universal wheel with et-xmlfile. X20 still applies. Valentine 1.1.1 is Apache-2.0, universal, Python ≥3.12 and <3.16, NumPy 2.x, SciPy ≥1.12 and <2, pandas ≥2 and <4. Qualify POT, PuLP/CBC, NLTK resources and native subdependencies offline before approval.
* Torch 2.10.0 BSD-3-Clause lists CPython 3.12 arm64 builds. Sentence-transformers 5.2.0 Apache-2.0 requires Torch ≥1.11 and Transformers ≥4.41 and <6. Check exact model snapshot independently of S44. Recheck advisories, wheel hashes, installed licences, backend operator support and peak unified memory before use. X26–27 do not establish runtime parity.
* X33 free service constraints include 15-minute idle spin-down, a 750 instance-hour monthly allowance and 30-day free database expiry. No durable operating plan. X82 general purpose public IPv4 Linux examples are USD 24/month for 4 GB and 44 for 8 GB. Two 8 GB instances alone cost USD 88/month. Profile C already consumes 8 GiB before headroom. Price extra storage, backups, database, redundancy, excess transfer, taxes, monitoring and operator time from measured demand. No capacity guarantee or purchase recommendation.

The remaining provisional decisions keep their earlier trade-offs. ADR-005/006 inherit the ranked comparison and calibration requirements, ADR-011/012 the scoped admissions and blind split controls. Architecture approval and runtime tests remain outside this review.
