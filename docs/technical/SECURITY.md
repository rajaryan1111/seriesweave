# Control register

**Provisional** · Depends on [THREAT_MODEL.md](THREAT_MODEL.md) · Require control evidence.

Each row is a proposed obligation derived from [THREAT_REVIEW.csv](../../research/continuation-2026-12-16/THREAT_REVIEW.csv). The corresponding TEST in [REQUIREMENTS_TRACEABILITY_MATRIX.md](../governance/REQUIREMENTS_TRACEABILITY_MATRIX.md) must demonstrate both the expected permitted path and denial or containment on a controlled negative fixture. Record the post-state and independent observation. Every control is untested. Security review must select isolated controls or disable the feature.

| Threat | Requirement | Control | Future verification and response | Residual exposure |
| --- | --- | --- | --- | --- |
| V1 | SEC-101 | Inert typed values, refuse unsafe CSV | Round-trip each supported consumer, revoke export | Unknown consumer behavior |
| V2 | SEC-102 | Disable DTD, entities, XInclude and network separately | Assert no outbound access, quarantine failures | Library drift |
| V3 | SEC-103 | Meter streamed bytes, entries and ratio. Count streamed elements despite declared dimension A1. MRET exceeds small-file envelope. | Boundary fixtures, kill and clear scratch | Metadata costs |
| V4 | SEC-104 | Extension plus content and package allowlist, no converters | Reject inconsistent package, isolate input | Parser differences |
| V5 | SEC-105 | Cap dimensions, strings, CPU and memory. Count streamed elements despite declared dimension A1. MRET exceeds small-file envelope. | Peak RSS and timeout evidence, recycle worker | Host pressure |
| V6 | SEC-106 | Deny egress, dedicated approved fetcher only. Strip inert hyperlinks. Deny linked data and unknown relationships. | Observe denied requests, suspend fetcher | Configuration drift |
| V7 | SEC-107 | Bind values, allowlist identifiers and sort operations | Review query templates, rollback and audit access | Dynamic reporting |
| V8 | SEC-108 | Non-owner RLS, transaction scope, check exports and caches | Cross-tenant negative tests including role change, revoke sessions | Privileged administrators |
| V9 | SEC-109 | No tool capabilities or secrets, typed output and independent review | Validate untrusted text handling, discard proposal | Misleading advice |
| V10 | SEC-110 | Signed digests, restricted formats, SBOM | Reject mismatched digest, revert trusted snapshot | Compromised publisher |
| V11 | SEC-111 | Separate append role, independently anchor checkpoints | Compare external root, halt and recover ledger | Colluding admins |
| V12 | SEC-112 | Generated keys, no links, private immutable staging | Containment assertions, clear staging | Filesystem semantics |
| V13 | SEC-113 | Per-action rights gate on descendants | Unknown terms deny test, retract descendants | Interpretation change |
| V14 | SEC-114 | Require provenance, conflict veto and abstain | Independent staged audit, supersede release | Correlated human errors |
| V15 | SEC-115 | Release identity plus digest plus receipt history | Compare replay manifests, reconcile duplicates | Aliases |
| V16 | SEC-116 | Explicit supersession with system intervals | Permutation audit, restore view by new event | Missing timestamps |
| V17 | SEC-117 | Verified manifest then one transactional pointer. Pin retained version and digest X80. Fail closed on object loss. | Interrupt each transition, fail closed and repair | Storage outage |
| V18 | SEC-118 | Compensating version, retention-aware snapshots | Restore lineage and compare digests, repoint | Expired objects |
| V19 | SEC-119 | Structured allowlist, scrub error paths | Inspect fixtures, expire logs and rotate secrets | Third-party sinks |
| V20 | SEC-120 | Bundle credit and modification records | Block incomplete manifest, reissue with credit | Mixed rights |
| V21 | SEC-121 | One allowed source per namespace, hashes | Verify origin on rebuild, quarantine artifact | Upstream compromise |
| V22 | SEC-122 | Quota, backpressure, priority and aging | Track starvation and oldest age, pause input | Staff shortage |
| V23 | SEC-123 | Separate calibration, out-of-scope review | Report risk by source, disable automatic suggestions | Sparse labels |
| V24 | SEC-124 | Independent scoped approvers, no model authority. Serialize epoch changes with head and nonce checks X81. | Denied-role tests, revoke and supersede | Approver collusion |
| V25 | SEC-125 | Bind parent, digest, policy, expiry, tenant and nonce. Serialize epoch changes with head and nonce checks X81. | Change each field and assert rejection, reapprove | Clock skew |
| V26 | SEC-126 | Compare expected parent and consume approval once. Serialize epoch changes with head and nonce checks X81. | Race simulation must leave one head, restage loser | Serializable retry storms |
| V27 | SEC-127 | Require source and version provenance per edge | Conflicting edge audit, rebuild from trusted inputs | Omitted manual dependencies |
| V28 | SEC-128 | Filter tenant and time before retrieval, recheck citations | Isolated cache tests, purge derived indexes | Shared embeddings |
| V29 | SEC-129 | Allowlist inert tensor formats, no remote code, isolate | Verify manifest and format, revoke cached model | Decoder flaws |
| V30 | SEC-130 | Server-side object checks, CSRF protections, short sessions | Role and origin matrix, invalidate sessions | Stolen authorized session |
| V31 | SEC-131 | Escape text, restrictive CSP and isolated downloads | Check rendered output, disable preview | Browser variation |
| V32 | SEC-132 | Ephemeral jobs, pinned actions, no untrusted secrets | Verify attestations, revoke keys and rebuild | Runner compromise |
| V33 | SEC-133 | Restore isolated, reconcile revocations before opening. Fence writers and resume verified checkpoints only. | Exercise restore plus policy drift, hold publication | Expired archives |
| V34 | SEC-134 | Retention schedule and descendant deletion ledger | Verify expiry including restored copies, purge caches | Lawful holds |
| V35 | SEC-135 | Versioned split lineage, quarantine overlaps | Check source families, invalidate affected evaluation | Opaque pretraining |
| V36 | SEC-136 | No write tools, token and execution quotas | Budget exhaustion must halt, cancel run | Review backlog |

## Ingestion envelope

Before request decoding, cap incoming data at 16 MiB. In a short-lived unprivileged worker meter actual expanded bytes up to 128 MiB, ratio up to 100:1, 2,000 entries, no nesting, 500,000 populated cells, 32 KiB per text value, 512 MiB worker memory, 30 seconds CPU and 60 seconds wall. Count actual streamed elements, including styled and sparse entries, dimensions, shared strings and metadata independently. Use a conservative 500,000 streamed-cell ceiling too, pending explicit qualification. Reject the MRET class even when declared A1. No automatic cap increase. Stop at the first breach, clear scratch and report excluded legitimate inputs.

Permit only positively identified UTF-8 CSV and supported XLSX. Reject encryption, active content, macros, ambiguous packages, embedded objects, linked data, unknown relationships and unsupported dependencies. Disable DTD, entity and XInclude resolution independently. Keep formulas as inert tokens. Strip inert hyperlinks without visiting them. Use generated private keys, read-only input, no credentials or egress, bounded scratch and one validated return channel. Refuse unsafe spreadsheet exports. Require compatibility evidence per reader.

## Defense and response

Use server-authorized object scope, transaction-local tenant context and non-owner, non-bypass roles for shared access. Reset pooled connections. Scope sessions, protect mutations against cross-site requests, validate origin and bind query values. Deny model-selected URLs, executable serialization and tools with writes. Verify signed manifests, file hashes, decoder revisions and dimensions before any load. Quarantine suspicious labels and overlaps. Protect prompts, indexes, traces and restores under the same rights and deletion rules.

Review applicable advisories at selection and release. Track affected versions, reachable boundary, exposure, owner, mitigation, deadline, regression and independent closure. Suspend unresolved critical paths. The dated advisory inventory in [ENGINEERING_REVIEW.md](../../research/continuation-2026-12-16/ENGINEERING_REVIEW.md) supplies leads only. No installed-version finding or safety guarantee follows.

## Qualification boundary

Each SEC-101 through SEC-136 check inherits its accountable role from the threat register. For shared access exercise cross-tenant row, cache, trace, preview, download and restore denials before onboarding. For the first pilot apply the relevant controls immediately, including label separation, package integrity and isolated decoding. If model tools are ever enabled, the model has no direct capabilities. An independent broker must verify purpose, scope, result type, token, time and call limits on every request. Log and terminate an exhausted workflow. Revoke stale indexes on rights changes. Keep an operator-controlled disable path.
