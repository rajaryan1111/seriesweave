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
