# Operating profiles and release rehearsal

**Evidence pending** · Depends on [SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) · Measure capacity and cost.

No infrastructure exists under this draft. Use an offline demonstration unless owners authorize a separate service. Estimate demand and total spend before selecting a host. Free tiers cannot anchor a durable audit claim (X33, X82).

| Profile | Candidate topology | Evidence before expansion |
| --- | --- | --- |
| A solo | Native serial CLI, isolated parser and local files with SQLite | Replay and actual device envelope. No shared writer assurance |
| B review | Modular service, small UI, bounded worker and transactional store | Local peak, keyboard flow and role matrix |
| C team | Separate host with PostgreSQL, isolated workers and private versioned objects | Planning 2 GiB OS + 2 database + 1 services + 2 workers + 1 telemetry/cache before headroom. Test failover, costs and recovery |
| D larger service | Independently sized pools only for measured bottlenecks | Concurrent jobs times measured peak plus queue, cache, redundancy, storage and failover margin |

A future CI/CD path should build an immutable signed artifact with isolated jobs, provenance, tests and scan reports. Compare native packaging with a minimal Docker image for portability. Pin dependencies, restrict identities and egress, separate tenants and secrets, verify backup restoration and rehearse expand/backfill/contract. Promote through private staging with explicit review, a narrow initial audience and rollback checks. On regression fence writes, restore a compatible service revision and preserve authoritative history.

Budget storage versions, backups, transfer, monitoring, redundancy, response labor and taxes. Require explicit financial approval. A cloud deployment or Kubernetes needs measured capacity and recovery justification. Validate a local fallback first. No production capacity or uptime is claimed.

## Optional service boundary

Local profiles require neither a server nor deployment authorization. An offline report can satisfy the local interaction scope. Profile B is an option for measured interaction issues. Shared service migration requires real role matrices, per-destination recovery, item permissions, isolation, independently operated witness, current rights provider, backup capacity and funding. Record actual storage, transfer, headroom, monitoring and restore costs before review. No cloud, Docker or Kubernetes assumption in local estimates.
