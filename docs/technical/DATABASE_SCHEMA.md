# Physical storage proposal

**Provisional** · Depends on [BACKEND-SCHEMA.md](../canonical/BACKEND-SCHEMA.md) · Test migration and history.

## Minimum local design

Propose SQLite with a single writer, foreign keys verified on every connection, exact decimal text, integer sequence and constrained state fields. Store small bytes in the same SQL transaction as their verified references where measured fit permits. Keep receipts, claims, spans, proposals, version history, local decisions, operation outcomes and recovery records distinct. No shared-tenant or RLS claim. Test disk full, interrupted flush, busy lock, checkpoint, old-reader visibility and recovery under the actual journal and sync settings.

## Conditional shared PostgreSQL profile

Shared PostgreSQL profile. Each relation has a tenant_id UUID and a primary key prefixed by tenant_id. Every reference below uses the same tenant prefix, including composite references. IDs are UUID, seq and epoch are bigint, timestamps are timestamptz in UTC with source precision stored separately, hashes are checked 32-byte SHA-256 values, counts are nonnegative bigint, decimals are numeric and state fields use constrained text. Require non-null fields unless explicitly optional. Use immutable revisions for accepted records. Review with database and security leads before DDL.

| Relation and key after tenant | Selected columns | Constraint or access path |
| --- | --- | --- |
| policy (epoch) | role_rev, policy_hash, rights_rev, effective_at | Lock a unique tenant_guard row holding current_epoch and fence before all writers |
| grant_revision (grant_id, rev) | asset_id, action, audience_id, decision, expiry, terms_hash | Current epoch references applicable grants. Index asset and action |
| artifact (artifact_id) | object_key, object_version, digest, bytes, retention_until, state | Unique scoped key and version. No public path |
| edition (edition_id) | authority, family, surface, native_id, artifact_id, published_at and superseded_at optional, precision | Unique authority/family/surface/native_id. Conflicting digest goes to quarantine |
| receipt (receipt_id) | target_id, artifact_id, claimed_native_id, edition_id optional, received_at, reason | Many receipts per edition. Preserve conflicts |
| notice (notice_id) | scope, span_id, issued_at optional, precision, cause_flags, replacement_id optional | Link editions through notice_edition. No implicit replacement |
| span (span_id) | artifact_id, parser_rev, sheet, bounds, header_path, raw_state, note_refs | Constrain ordered bounds and use edition-specific interpretation |
| concept (concept_id, rev) | definition_span, grain, typed dimensions, basis, adjustment, frequency | Immutable dictionary revision |
| fact (fact_id) | edition_id, concept_id and rev, valid_from, valid_to, value optional, state, unit, scale, span_id | Half-open date bounds. Numeric only for numeric state. Index concept and period |
| selection (target_id, fact_key, seq) | fact_id optional, reason, manifest_id | Sequence references committed target history. Tombstone needs evidence |
| comparison (comparison_id) | target_id, prior_id, incoming_id, cutoff_seq, dictionary_rev, universe_hash | Both editions required. Pin authorized target context |
| proposal (proposal_id, rev) | comparison_id, relation, compatibility, score optional, method_hash, state | proposal_member keyed by proposal, rev, side and concept version |
| question (question_id) | proposal_id and rev, arm, elapsed_ms, status, answer_span optional | Append vote records keyed by vote_id with packet hash and reviewer |
| transform (transform_id, rev) | typed_spec, input_hash, preconditions, recovery_ref | Validate against allowlist before use |
| edge (edge_id) | from_version, to_version, kind, transform revision optional, proof_ref | Index both directions. Versioned node registry |
| effect (event_id, output_id, proof_class) | old_ref, new_ref, precision, comparator, scope_hash, result | Preserve unknown evidence and immutable exclusions |
| target (target_id) | head_id optional, seq, serving_state | Lock even empty root at seq 0 |
| manifest (manifest_id) | target_id, parent_id optional, digest, epoch, audience_id, policy_hash, proposal revision, transform revision | Immutable. manifest_item keyed by manifest and output, references retained artifact version and digest |
| attempt (attempt_id) | target_id, parent_id optional, manifest_id optional until staged, state, prior_attempt_id optional, proposer_id | Require manifest from STAGED through COMMITTED. Check target and parent, preserve transition log |
| operation (operation_id) | target_id, actor_id, route, idempotency_key, request_hash, attempt_id optional, status, result_ref optional | Unique tenant, actor, target, concrete route and idempotency key. Index request identity |
| approval (approval_id) | attempt_id, nonce, signer_id, binding_hash, epoch, expires_at, signature, consumed_seq optional | Unique tenant nonce. Binding covers all I2 fields. Consume conditionally once |
| history (target_id, seq) | manifest_id, parent_seq, approval_id, operation_id, accepted_at | Unique target and parent_seq including root 0, seq = parent_seq + 1, unique approval and operation |
| outbox (event_id) | target_id, seq, manifest_id | Unique target and seq. Same transaction as history |
| delivery (destination_id, event_id) | state, lease_until optional, receipt_ref optional | Index state and lease. Consumer inbox unique on event and destination and on destination/target/seq |
| audit (audit_seq) | actor_id, event_hash, prev_hash, checkpoint_ref optional | Append-only service role. Independent signed witness |
| deletion (asset_id, epoch) | scope_hash, reason, disposition | Reapply before reopening any restore |
| tenant_guard (singleton per tenant) | current_epoch, fence | Sole policy lock. Compare fence on every authoritative write |
| asset (asset_id) | kind, version_ref, purpose, scope_hash | Immutable bridge to artifact, model, prompt or derived version. Parent links form a governed derivation graph |
| notice_edition (notice_id, edition_id) | event_id, scope_hash | Many notices and editions per event, prospective notice may have no new edition |
| change_event (event_id) | comparison_id, notice_id optional, cause_flags, evidence_ref | Scope and version bound. Outbox event IDs have separate namespace |
| node (version_id) | asset_id, output_key, content_hash | Unique scoped version. Edge endpoints and effect outputs reference registered versions |
| proposal_member (proposal_id, rev, side, concept_id, concept_rev, region_id) | evidence_ref | Side constrained to source or target. Empty target requires explicit reason |
| region (region_id) | edition_id, bounds, axis_order, unit_span, definition_span, extraction_rev | Join ordered spans with region_id and ordinal. Validate ownership of every span |
| vote (vote_id) | proposal_id and rev, question_id optional, reviewer_id, decision, evidence_span, active_ms, recorded_at | Immutable product answer. Sealed independent annotation remains external |
| manifest_item (manifest_id, output_id) | artifact_id, object_version, digest, evidence_ref, grant_rev | Verify exact pinned bytes and complete output membership |
| transition (attempt_id, ordinal) | operation_id, prior_state, new_state, audit_seq | No update or delete. Same transaction as state change |
| recovery (fence, step) | snapshot_hash, verification_hash, status | Reject writes under obsolete fence |

For each target and canonical fact key select the highest authorized selection seq ≤ cutoff, including tombstones, then check valid interval. Derive the system end with the next selection. Canonicalize overlapping periods into governed grains or hold conflicts before acceptance. A publisher query instead follows evidenced edition supersession and precision. A late edition can be recorded without a new selection. Verify parent links and consumed approval against history at commit. A compensating manifest has a fresh ID and parent.

Use a non-owner application role with no row-security bypass and deny unscoped reads. Keep sealed truth out of the application store. A solo profile may use SQLite with serialized writes, explicit scope checks, integer ordering and canonical decimal text. It cannot qualify shared isolation. Expand schema first, backfill from pinned versions, compare counts, keys and digests with both readers, switch after a restore drill and contract only after the rollback window and retention review.

## Cross-record checks

Include tenant and target on references to history. Pin selection.seq and outbox.seq to the same target history entry, and check its manifest_id. Reject any head lacking a complete chain to genesis. An approval's binding_hash covers the canonical envelope in the [runtime design](SYSTEM_DESIGN.md), with the signed bytes retained under the same policy. Keep one operation per scoped idempotency key under a uniqueness constraint. Record the request durably before asynchronous work. A status read cannot infer an outcome from a missing replica row.

Validate one typed region and definition per member before accepting a mapping. Preserve separate source membership for legitimate duplicates by including region_id in the member key. Store consumer inbox keys and effect atomically at the destination. An external system lacking this capability cannot claim deduplicated effects.

## Mandatory integrity checks before migration

- **Relational integrity.** Require tenant and target in all target references, genesis sequence zero, unique successor of each parent, consistent approval, history and operation, immutable accepted facts, checked date bounds, per-connection FK enforcement and no cross-target ancestry. Keep region in duplicate membership. Require an independent pure replay oracle and migration reversibility. No DDL is supplied here.

Materialize the complete [BACKEND-SCHEMA.md](../canonical/BACKEND-SCHEMA.md) key as a versioned tuple with an injective canonical encoding. Enforce nonempty half-open periods and no unresolved overlapping selections within a canonical grain. Partition by the complete period key before taking the last selection. A subsequent June selection cannot hide May. A tombstone at the cutoff wins over an earlier numeric value. Regression cases must include reversed arrival, same-grain duplicate members in different regions and unresolvable issuer ties.

Require exactly one tenant guard and one target head. Genesis has sequence zero and no committed parent. Each committed successor references the same tenant and target on parent, manifest, attempt, history, selection and event. Enforce one authorizing approval, one consumed nonce and one operation per successor. Reference the full membership key including region ID. Reject mutation of accepted content under writer privileges. Policy change and rollback append new records. Define actual checks, restricted privileges, migration DDL and independent rollback validation only under a build mandate.
