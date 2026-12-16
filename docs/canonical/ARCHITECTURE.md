# Boundaries and trust

**Provisional** · Depends on [TRD.md](TRD.md) · Compare profiles and recovery.

The first authorized scope is the CSV workflow. These engineering choices remain provisional. Evaluate one local native CLI, one writer and one target. Keep an independently confined parser even on a laptop. Prefer a single transactional authority for small objects and metadata, subject to crash, permission and memory qualification. The existing shared-service boundary is preserved as a later option.

| Scope | Keep | Exclude until justified | Exit evidence |
| --- | --- | --- | --- |
| 1 · Minimum feasibility | Disposable native CLI, one user and target, bounded CSV, immutable records, direct routes, B4 if eligible, tiny symbolic graph, local stage/replay simulation | Raw MRET, workbook support, HTTP, hosted models, remote effects and production claims | R2 gates, signed independent reconstruction and cost ledger. No automatic code promotion |
| 2 · Internship MVP | Reusable typed parser, SQLite, versioned keys, review report, approved transforms, local rollback, simple accessible comparison | Mandatory REST, shared tenancy, distributed queues and continuous public hosting | One admitted pair, one hold, verified changed and unchanged outputs, late arrival, interruption, repeatable result and disclosure approval |
| 3 · Advanced AI/ML | B5 on lawful support, then separate B6/B7, contrastive projection or active policy study | No new model without an attributable residual, overlap audit and resource fit | Common pools, fixed budgets, ablations, calibration, failure strata and retirement on null |
| 4 · Production qualification | Current grants, real roles, workload-specific controls, restore, incident response, model withdrawal and service targets | Deployment by assumption, automatic serving or unsupported tenant claims | F4-V on actual configuration, cost approval and independent risk evidence. Scientific confirmation is a separate gate |
| 5 · Enterprise options | Shared PostgreSQL, independent worker pools, external destinations and derived analytics if justified | Fleet orchestration, graph service, separate warehouse or Kubernetes without measured need | Compare failure cost, throughput, tenant isolation, upgrade and recovery against simpler approved topology |

**First useful path.** Quarantine → independently enforced parser → typed validator → pinned source spans and versioned facts → deterministic comparison → conditional score → human hold or typed diff → private local stage → single transactional successor → verified replay against an independently specified rebuild. A score cannot sign or publish. Use two registered output cells within one target so a cancellation case can stay unchanged. Never infer a change in unregistered copies.

## Shared-service design if subsequently authorized

~~~mermaid
flowchart LR
  A[Approved fetcher] --> Q[Private quarantine]
  Q --> W[Isolated inert parser]
  W --> V[Typed validation]
  V --> H[Versioned assertions]
  H --> M[Matching and constraints]
  M --> G[Impact and proposal]
  G --> R[Human review]
  R --> P[Publication coordinator]
  P --> O[Private immutable objects]
  P --> S[SQL history and outbox]
  S --> D[Authorized delivery]
  O --> D
  S --> T[Audit witness]
~~~

The parser cannot reach SQL, credentials or the network. Validation rejects over-budget or malformed output. Matching and graph queries read authorized snapshots. A model can suggest a bounded value with provenance. Only the coordinator can change the authoritative head. The independent witness must verify a checkpoint before trust can be restored.

Evaluate a single SQLite writer with transactional BLOBs for the first local investigation. Use PostgreSQL for shared policy and concurrency qualification. Keep a portable manifest boundary and compare digest parity across migration. Consider storing small objects transactionally if reconciliation costs dominate. DuckDB or read-only columnar projections need a measured scan bottleneck. A lakehouse adds catalog and deletion obligations. Distributed services and Kubernetes add failure states without current load evidence. Split a module only for measured isolation or scaling benefit and preserve the one authoritative transition.

Outages have distinct outcomes. A parser failure loses private scratch, a model outage falls back to rules and review, a policy outage blocks access, and missing bytes close serving even after a successful transaction. Test these separately under [TESTING_STRATEGY.md](../technical/TESTING_STRATEGY.md).

For a local demo, simulate policy, approval, delivery denial and the witness with labeled fixtures. No object server, network API, external outbox transport or live publication is needed. The SQL authority would store small BLOBs transactionally and still require logical manifests, retention and independent full rebuilds. A separate filesystem store adds a deletion fence, sync and reconciliation burden. See [DATABASE_SCHEMA.md](../technical/DATABASE_SCHEMA.md), [SYSTEM_DESIGN.md](../technical/SYSTEM_DESIGN.md) and [DECISION_LOG.md](../governance/DECISION_LOG.md). Never infer hardware fit or independent security from this topology.
