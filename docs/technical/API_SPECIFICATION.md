# Private REST contract proposal

**Provisional** · Depends on [TRD.md](../canonical/TRD.md) · Test retry and conflict semantics.

This surface is deferred. No HTTP listener, session or remote consumption in P0 or the first local MVP. Prefer explicit versioned resources when shared review is approved. A solo CLI can use the same operations without a network listener. Base path `/v1/tenants/{tenant}/targets/{target}`. Resolve authenticated identity server-side and check tenant, object, action, cutoff and current rights on every request and retry. Separate analyst, reviewer, publisher, consumer and operator scopes. No direct storage URLs.

Use UTF-8 JSON, opaque UUIDs, UTC timestamps with precision, decimal strings, lowercase hex SHA-256 and explicit typed states. Reject unknown write fields. Require Idempotency-Key for mutations, scoped to tenant, actor, concrete route and canonical payload including preconditions. Same key and body returns the recorded operation after reauthorization. Changed content conflicts. Return operation_id, status and resource_id when available. Every admitted mutation records its operation before dispatch. Return the operation identifier with the resource or terminal conflict where authorized. A 202 includes a status location and confers no visibility. Pin pagination to the same snapshot and scope.

| Relative route and role | Required request | Success and conflict |
| --- | --- | --- |
| POST /receipts · steward | Private artifact_id, authority, family, surface, native_id and digest | 201 receipt with edition_id or held conflict. Repeated delivery preserves receipt |
| POST /comparisons · analyst | prior_id, incoming_id, cutoff_seq, dictionary_rev | 202 comparison. Unsupported input remains held |
| GET /comparisons/{id} · analyst | Optional scoped cursor | 200 regions, proposals, alternatives, vetoes and evidence refs |
| POST /proposals/{id}/answers · reviewer | rev, question_id, decision, evidence span, active_ms | 201 vote and revised proposal or held status. Reject stale revision |
| GET /views · reader | mode publisher, accepted or current, valid_on, edition_id for publisher or cutoff_seq for accepted | 200 pinned edition or manifest and typed observations. No implicit substitution |
| GET /comparisons/{id}/effects · analyst | event_id and scope_hash | 200 edge, outcome, precision, proof and exclusions |
| POST /attempts · analyst | proposal_id and rev, transform revision, audience_id, expected_parent, optional compensation reference | 202 attempt and operation. Server constructs and validates private manifest |
| GET /attempts/{id} · authorized reviewer | Attempt ID | 200 state and scoped diff with digest, policy, parent and expiry terms |
| POST /attempts/{id}/approvals · independent reviewer | manifest digest, target, parent, audience, epoch, role and policy revisions, expiry, bound nonce and signature | 201 approval_id. Self-review or expired binding denied |
| POST /attempts/{id}/commit · publisher | approval_id, manifest digest and If-Match against target head ETag | 200 committed manifest_id, seq and operation_id only after durable commit |
| GET /operations/{id} · authorized caller | Original operation ID | 200 durable state. Resolve a lost initial response by repeating the identical authorized request |
| GET /manifests/{id} · consumer | Committed manifest ID | 200 verified whole manifest with content digest or unavailable |

Use a distinct genesis ETag for the empty head. A repeated successful commit resolves its original operation before evaluating the old precondition anew. A different operation with stale If-Match receives 412 and a held attempt. Use 400 for malformed input, 401 for missing identity, 403 for denied action, uniform 404 for inaccessible object lookups, 409 for key or state conflict, 413 for size, 422 for semantic violations, 429 for quota and 503 for unavailable authority or bytes. Errors contain code, opaque request_id, retryable and authorized resolution only. Never include raw text or signed URLs.

If a response is lost after commit, query the operation, confirm the same digest and sequence, then fetch the authorized manifest. If still uncertain, keep delivery on hold. A new key cannot certify the first operation failed. A short transfer must fail digest verification. Validate replay, schema compatibility and cache isolation before enabling clients.

## One illustrative retry

A publisher submits a commit against sequence 12 with an unused key and bound approval. If the commit response is lost but sequence 13 exists, an identical retry after authorization returns the original sequence 13 and manifest, even if the head has since moved to 14. The same key with another digest yields 409. A fresh operation still expecting 12 yields 412. A revoked caller cannot recover the earlier response. These are proposed contract examples.

Treat uploads as a separate approved intake channel. A receipt may identify only an already quarantined artifact in scope. A read of a historical edition still applies current grant and retention checks. Pin the manifest or edition before the first page and deny downstream delivery until the complete expected digest verifies.

## Wire checks before a shared client

Require an independently reviewed schema for every route and actor pair, including encoding, required versus nullable fields and cross-target negative examples. Apply byte caps before decoding, canonical payload rules, grant-dependent response minimization and identical inaccessible-object errors. Test timing, counts, operation identifiers, object ancestry and cursors for metadata leaks. An opaque operation identifier never grants authority.

Sign cursors over principal, tenant, target, policy epoch, immutable snapshot, complete filters, order and expiry. Reject stale or tampered tokens. Never advance a cursor to the current head implicitly. Scope request uniqueness to tenant, actor, target, concrete route and key, with the canonical digest kept for conflict checks. Preserve the terminal outcome through an approved retry horizon and a minimal lawful tombstone afterward. After expiry require manual reconciliation before reissuing an operation. If outcome retention is impossible, disable remote retries. Deny delivery on any incomplete transfer or revoked authorization and check the client's entire digest before acknowledging.
