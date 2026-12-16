# Runtime coordination

**Provisional** · Depends on [ARCHITECTURE.md](../canonical/ARCHITECTURE.md) · Prove failure boundaries.

An authorized intake coordinator records a receipt before starting a bounded parser job. Use a bounded queue, per-tenant quotas, cancellation and backpressure. Retry only from verified durable inputs. Reject malformed worker output. The intake receipt is independent of the publication attempt. Create a RECEIVED attempt only after the analyst selects a proposal for private staging. Match on a pinned snapshot and record alternatives. Only approved typed transformations can reach private staging. Compare a local serial runner with a shared service after load and isolation evidence.

## Local and shared profiles

A local serial pilot proposes one guarded SQL transaction over small private objects. Validate an intake receipt and typed records independently. No delivery leaves the process. Use a durable operation ledger and simulated approval and failure schedules. The rules below specify required semantics if the shared service or external delivery is later authorized. SQLite serializes changes with a writer transaction rather than relying on server row locks.

## Authoritative state machine

~~~mermaid
stateDiagram-v2
  [*] --> RECEIVED
  RECEIVED --> STAGED
  STAGED --> VALIDATED
  VALIDATED --> APPROVED
  APPROVED --> COMMITTED
  RECEIVED --> HELD
  STAGED --> HELD
  VALIDATED --> HELD
  APPROVED --> HELD
~~~

A new attempt records operation and expected parent. Verify durable object versions before STAGED. Require manifest completeness, policy, rights and typed dependencies for VALIDATED. APPROVED requires independent signature. HELD and COMMITTED are terminal. A changed candidate or expired approval requires a linked new attempt. Recovery resumes only at verified boundaries.

1. Authorize and deduplicate the scoped operation using its canonical request hash. Resolve ambiguous responses against the authoritative operation record.
2. In one serializable transaction lock tenant policy and revocation epoch, target head and approval in that order. All policy writers and revocations use the same ordering and advance the epoch. Recheck live caller and approver, separation, trusted time, nonce, expiry, tenant, target, parent, manifest, audience and role and policy revisions. Any uncertain identity freshness blocks commit.
3. Consume the nonce, append the successor and acceptance selections, advance head, append audit and ordered outbox, and complete the operation together. No external effect in the transaction. Restart all checks after serialization failure within a fixed retry budget. Hold stale parents. At exhaustion reconcile operation before a new attempt.
4. Serving starts CLOSED. Enter VERIFIED only after reconciliation. Reauthorize each request, pin one version, verify all bytes privately and require whole-response digest confirmation. Missing or corrupt bytes move to DEGRADED and block reads. Repair only with verified identical bytes.
5. Delivery moves PENDING → LEASED → ACKED. Deduplicate by event and sequence with the local effect in one consumer transaction. Hold gaps. Lease expiry permits PENDING only for idempotent destinations. Uncertain irreversible effects enter UNKNOWN pending receipts and reconciliation to ACKED or authorized retry. Permanent denial enters HELD. Revocation after commit gates later reads and pending effects. Prior copies remain outside recall.

## Conditional assistance

Filter by tenant, rights and cutoff **before** lexical retrieval. Compare exact and lexical with a hybrid of lexical and vector ranks on the same admitted corpus, then rerank a bounded list. Measure citation support, omission, reviewer minutes and cost. A constrained workflow may request read-only typed evidence via an independently authorized broker. No model-chosen destinations, credentials, publication tools or arbitrary queries. Validate each span and proposal against the frozen manifest. Halt on conflict, cancellation or budget exhaustion. Fall back to deterministic evidence. Require a measured workflow recovery problem before introducing orchestration.

## Precise decision points

- **Commit and read.** Single authority, serialized guard → target → approval. Require current fence on each write. Define authorization at the final guarded compare-and-consume inside the committing transaction, with trusted time strictly before expiry. Deny clock rollback or uncertain identity. A revocation ordered first blocks commit. A later revocation prevents subsequent use. Expiry after the guarded decision does not revoke that decision. If actual physical commit-time validity is required, disable this policy until separately supported. Recheck every predicate on up to two whole-transaction retries. Persist scoped outcome and reconcile on exhaustion. Pin immutable bytes before reading, recheck rights before each chunk and final completion. Abort on expiry or revocation. Client must verify all bytes and digest before accepting. Previously transmitted bytes cannot be recalled.

Serialize policy changes with the same tenant guard. The linearization choice is prospective. A failed transaction has no successful authorization, even if its check passed. Once committed, a repeated key recovers its original operation only after current authorization. Do not create a replacement on an ambiguous outcome. For a separately stored object, durably sync verified content, rename on the same volume, sync parent directory where supported and verify actual crash semantics before making an authoritative reference. Use a fenced deletion transaction that excludes new pins while checking live references and retention. On conflicting GC or revoked access, cancel completion, close serving and reconcile.

Track local committed state independently from delivery success and bytes served. Guard recovery and GC with the same current fence. A non-cooperating destination cannot satisfy I5.
