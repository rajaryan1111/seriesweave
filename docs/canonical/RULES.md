# Invariants for every proposed implementation

**Provisional** · Depends on [PRD.md](PRD.md) · Review counterexamples.

These seven obligations govern publication. Approval of a design cannot substitute for F4-V. The publication and security leads must challenge each against [RECOVERY_AND_BACKUP.md](../technical/RECOVERY_AND_BACKUP.md). An alternative storage design must meet the same oracles.

| ID | Required invariant | Counterexample to reject |
| --- | --- | --- |
| I1 | Private until commit | A staged path is retrievable by a consumer |
| I2 | Fresh, single-use, correctly bound approval | A valid signature for yesterday’s head authorizes a new body |
| I3 | Atomic authoritative history | Head advanced without audit or ordered event |
| I4 | Whole, integrity-checked reads | A reader silently mixes replacement and previous objects |
| I5 | Ordered and deduplicated consumer effects | A lost acknowledgement duplicates a local effect |
| I6 | Historical integrity | Late arrival or rollback rewrites an old accepted view |
| I7 | Recoverable recovery | Restarting a restore reopens revoked access |

Content stays inert throughout extraction, retrieval and preview. Preserve units, provenance, ambiguity and missingness through every transition. Unknown rights deny the action. Incomplete evidence permits an explicit hold. Automatic acceptance means a mapping decision within an authorized policy. It never means release. A model score cannot override a contradiction or sign an approval. A live read requires current authority even for an old version. Retention limits the historical availability claim.

Version changes add lineage. Duplicate receipts preserve evidence without adding facts. Test monotonic history under retries, concurrent writers and interruption. No weighted score can compensate for a safety violation.

## Boundaries of the seven obligations

I1–I3 require authorization at a guarded decision instant in the transaction that commits. If the signer, clock, policy, grant, parent or fence cannot be validated there, hold. A later revocation is effective for later operations and incomplete reads. I4 requires a pinned complete response verified by the recipient. Revoke pending delivery where possible. No promise of recalling transmitted bytes or substituting an older edition. I5 requires cooperating receivers. Uncertain irreversible effects remain held. I6 and I7 require current lawful access, retained evidence, trusted key history and a separately controlled witness for a rewrite-detection claim. Simulated checks confer no independent assurance. See [SYSTEM_DESIGN.md](../technical/SYSTEM_DESIGN.md) and [RECOVERY_AND_BACKUP.md](../technical/RECOVERY_AND_BACKUP.md).
