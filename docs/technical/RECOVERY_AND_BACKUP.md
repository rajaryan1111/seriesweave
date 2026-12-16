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
