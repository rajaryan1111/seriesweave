# Restoring an authorized history

**Evidence pending** · Depends on [DATABASE_SCHEMA.md](DATABASE_SCHEMA.md) · Verify rights after restore.

No recovery objective or restore has been verified. Compare encrypted logical snapshots for solo work with coordinated base backups and log replay for shared work. Agree recovery point, time, retention, key custody, incident commander and independent verifier before a drill.

Back up the database, ordered log position, immutable version inventory, grant revisions, deletion and revocation records, signed witness roots, code and schema versions. Keep keys separate and test retrieval under least privilege. Expire backups and derived copies according to policy. Protect required object versions during backup and delayed, reference-checked garbage collection.

1. Close serving, fence writers, leases and delivery, issue a new recovery epoch and verify no obsolete writer can resume. Preserve sanitized incident evidence.
2. Restore the chosen private snapshot and logs in isolation. Validate schema, sequence continuity, parent ancestry, consumed approvals and the independently held signed audit checkpoint.
3. Obtain current revocation, rights, retention and deletion state from independently trusted records. Reapply tombstones and purge expired artifacts, prompts, caches and indexes. A stale backup cannot restore a grant. Uncertainty keeps access closed.
4. Verify each retained pinned object and replay historical cutoffs. Reconcile outbox against destination receipts, consumer sequences, gaps, duplicates and unknown effects. Never resend an irreversible ambiguous delivery blindly.
5. Store a digest and outcome after each durable step. On interruption acquire another fence, revalidate completed work, then resume pending steps idempotently. Compare every result with uninterrupted recovery.
6. Require independent sign-off, current entitlement and integrity before reopening, then monitor backlog and denials. If a correction is necessary, commit a newly authorized compensating manifest. Retain the lawful prior history.

Record injected step, snapshot age, lost accepted versions, restored hashes, unresolved destinations, elapsed time to verified service, conflicts and unauthorized read attempts. Fail on any resurrected access, mixed read, missing proof or breached objective. A historical copy may be unavailable after lawful expiry.

## Independent recovery authority

- **Recovery.** For real publication require separately controlled signer and witness, a signed monotone checkpoint per successor before serving, key history, rotation and revocation. Compare with current independent deletion, rights and policy state even after backup rollback. Fence all actors, reverify each interrupted step and keep access closed on divergence. Distinguish metadata, object and consumer recovery points. A missing witness precludes protected reopen. Model an explicitly simulated witness only for local tests.

Require the signer, witness and recovery verifier under separate custody with a current trust roster. A replacement signer cannot erase a revoked predecessor. Compare the highest independently observed sequence and epoch against the restored head. A lost checkpoint, key ambiguity or unavailable reviewer keeps protected service closed. Restore the compatible code and schema too.

Record distinct objectives for committed metadata, retained object versions and destination receipts. For a modeled local process crash propose no lost committed state. A physical disk loss depends on approved backup cadence and verified media. A 15-minute small-snapshot restore is a candidate timed drill only. Consumer effects require reconciliation rather than rollback assumptions. No objective or incident coverage has been demonstrated.
