# Boundaries and trust

**Provisional** · Depends on [TRD.md](TRD.md) · Compare profiles and recovery.

Prefer a modular monolith with a separate unprivileged parser even on a single laptop. Keep the authority for history in one transactional store. Separate credentials, work queues and versioned files by trust boundary. The engineering owner must compare solo and shared behavior before accepting [DECISION_LOG.md](../governance/DECISION_LOG.md).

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

Prefer files and a single SQLite writer for solo investigation. Use PostgreSQL for shared policy and concurrency qualification. Keep a portable manifest boundary and compare digest parity across migration. Consider storing small objects transactionally if reconciliation costs dominate. DuckDB or read-only columnar projections need a measured scan bottleneck. A lakehouse adds catalog and deletion obligations. Distributed services and Kubernetes add failure states without current load evidence. Split a module only for measured isolation or scaling benefit and preserve the one authoritative transition.

Outages have distinct outcomes. A parser failure loses private scratch, a model outage falls back to rules and review, a policy outage blocks access, and missing bytes close serving even after a successful transaction. Test these separately under [TESTING_STRATEGY.md](../technical/TESTING_STRATEGY.md).
