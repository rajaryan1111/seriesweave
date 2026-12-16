# Verification by failure boundary

**Evidence pending** · Depends on [ACCEPTANCE_CRITERIA.md](../governance/ACCEPTANCE_CRITERIA.md) · Cover crash permutations.

All cases are future test definitions. Use independently authored, rights-cleared fixtures, an independent oracle and recorded environment. Start at each boundary's introduction. Repeat the enabled suite on release configuration. Store expected and actual state, seed, actor, revision, logs, resource peak, negative outcomes and digest in the EV slot. A proposed case cannot count as a pass.

## F4-V schedule

| Obligation | Inject or vary | Observe independently |
| --- | --- | --- |
| I1 | Interrupt before and after each upload part, object verification and approval | No public head or readable object. Reclaim only after fence and retention checks |
| I2 | Alter each signed field, expire, revoke, submit same nonce twice, race two writers and restart serialization | One valid successor at most. Stale authority cannot act |
| I3 | Interrupt each SQL mutation and lose commit response | Old state or one complete history, approval, audit and outbox. Same operation resolves once |
| I4 | Deny, truncate or corrupt pinned bytes before, during and after read | No completed mixed response. Alert and reconcile before reopening |
| I5 | Lose acknowledgement, duplicate, reorder or skip events | Unique local effects in order. Quarantine gaps and reconcile uncertain external outcomes |
| I6 | Reverse arrivals, repeat, insert older and conflicting editions, then compensate | All old lawful cutoffs match independent rebuild and rollback has a new approval |
| I7 | Terminate recovery after every checkpoint and change policy during downtime | New fence blocks stale actors. Verify every step, current rights and outside witness before reopening |

## Other test families

- Compare actual parser spans with native coordinates and independent transcription. For every limit test below, at and over the bound, malformed package and false A1. Check no egress, execution, orphan scratch or unsafe export.
- Use property tests for conversion domains, nonadditive splits, assignment exclusivity, canonical ordering, sequence intervals, cycle termination and cancellation. A full rebuild must detect omitted required outputs.
- Contract-test [API_SPECIFICATION.md](API_SPECIFICATION.md) against [DATABASE_SCHEMA.md](DATABASE_SCHEMA.md) across roles, malformed bodies, duplicate keys, pagination, retention and old readers. Compare solo and shared results without transferring shared assurances. Exercise expand, backfill, switch, rollback and restore.
- Require negative checks for every [SECURITY.md](SECURITY.md) row, accessibility walkthroughs, dependency and build review, redacted secret and static scans, workload and fault drills. Use Ruff and Pyright for future Python, frontend type and browser checks when applicable. Stop on regressions.
- Keep sealed evaluation distinct from CI. [VALIDATION_AND_TESTING.md](../research/VALIDATION_AND_TESTING.md) owns scientific metrics. Require explicit authority for any live exercise.
