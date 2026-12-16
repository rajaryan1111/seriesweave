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

## Qualification cases at first exposure

The security register owns the control. The challenges below refine tests 37–72 in matching order without replacing their identifiers. For each adverse case define a permitted twin with identical scope except for the condition under test. Require the intended effect once for the permitted twin, bounded rejection or safe state for the adverse case, an independent post-state observation, and an audit entry without restricted data. The [supplied independent audit](../research/audits/2026-12-16/SeriesWeave_Independent_Engineering_Audit.md) is the source of the challenges. All are unexecuted.

| Case | Use | Additional falsifier or observation |
| --- | --- | --- |
| TEST-37 | Export | Deny formula-capable export of untrusted values unless each supported consumer preserves inert values on open, save and reopen. Include whitespace/control-prefix and locale edge cases. Zero interpreted payloads; prefer typed JSON. |
| TEST-38 | XML | Disable DTD/entity/XInclude separately; external URI, local file and nested package cases must produce no network or unrelated file access. Confirm actual parser/library configuration. |
| TEST-39 | Archive | Enforce stream counters independently of headers, compression ratio, entry count, cumulative scratch and host disk headroom. Reject contradictory lengths and nested archives; no worker survival or scratch after abort. |
| TEST-40 | Input | Require positive package type/structure validation, reject mixed or ambiguous formats and unsupported relationships. No active converter fallback. |
| TEST-41 | Input | Meter actual cells, shared strings, styled/sparse ranges, XML depth and text, CPU/wall/memory including subprocesses. False A1 and oversized legitimate workbook must produce explicit exclusion, never a truncated success. |
| TEST-42 | Input | Egress denied at OS boundary, no proxy/DNS fallback or inherited sockets, separate allowlisted fetcher only. Verify no outbound connection or local-resource read. |
| TEST-43 | SQL | Parameterize values; authorize identifiers and operations from typed enums; test invalid filters, sorting, pagination and bulk requests. No unauthorized query or side effect. |
| TEST-44 | Shared | RLS on actual non-owner, non-BYPASSRLS roles; test connection reuse, rollback, background job, exports, errors, cache and restore. Foreign-key/unique constraint errors and counts can also leak existence. |
| TEST-45 | LLM | If model enabled, adversarial spreadsheet/note/citation instructions must remain data. No secrets, writes or external retrieval; typed output validated against cited span, unsupported proposals rejected. |
| TEST-46 | Dependencies | Signed trusted manifest and pinned transitive dependencies; modified model, wheel or dataset hash rejected before parse/load. Signature source independent of compromised artifact host. |
| TEST-47 | Witness | Detect truncated, reordered, forked and fully recomputed local hash chains against external witness. Verify key compromise/rotation and lawful erasure procedure. No false immutability claims without independent anchor. |
| TEST-48 | Staging | Generated internal names; reject traversal, symlink, hardlink and Unicode/case collisions; no write outside scratch even if path changes concurrently. |
| TEST-49 | Use | Deny every unapproved/expired purpose and derivative access; revocation propagates through artifacts, labels, model/index lineage, caches, export and restore. |
| TEST-50 | Mapping | Audit independently every staged release; inject wrong units, scales, period, adjustment, mapping and evidence. Zero erroneous ready exposures and missing required outputs in qualifying suite; do not infer field rate. |
| TEST-51 | Receipt | Same bytes/different receipt, same ID/conflicting bytes, alias/different identity; no duplicate accepted fact or effect, preserve evidence of receipt/conflict. |
| TEST-52 | Replay | Permute arrival/notice/supersession including ties and unknown precision; previously accepted lawful views retain exact digest and no inferred global ordering. |
| TEST-53 | Commit | Inject failure at file durability, version verification, stage and every DB transition; old or one complete successor visible; no GC of pinned bytes, corruption fails closed. |
| TEST-54 | Compensation | Compensating manifest with new authorization; historical lineage stays lawful and intact; verify previous values without reinstating expired access. |
| TEST-55 | Logging | Inject canary markers into cells, errors, URLs, prompts, credentials and request bodies; inspect all sinks, metrics, traces, crash logs and support bundles. Zero restricted markers. |
| TEST-56 | Export | Multi-source manifest with different terms and modifications; incomplete/mismatched credit or incompatible audience blocks export. |
| TEST-57 | Dependencies | Lock exact resolved versions and hashes; allowed origin, clean offline rebuild and rejected unexpected wheel/source; assess transitive risks and namespace conflicts. |
| TEST-58 | Review | Measure queue age, starvation, missed SLA and human error under overload; quotas and cancellation; no auto-approval as pressure relief. |
| TEST-59 | Prediction | Hold novel producers/templates, out-of-distribution or unqualified confidence; evaluate risk at coverage with actual truth when authorized. Drift flag does not certify error rate. |
| TEST-60 | Publication | Role matrix plus separation of human approver/proposer/publisher, server-side checks, revoked authority race; zero unauthorized commits. |
| TEST-61 | Approval | Alter all bound fields (digest, parent, tenant, target, audience, policy/role/rights revision, nonce, expiry); same nonce twice and clock boundary. No invalid authorization. |
| TEST-62 | Commit | Race two approved successors and epoch changes, crash and retry; at most one successor per parent, no double consume, durable operation outcome. |
| TEST-63 | Impact | Reject unversioned, cross-scope and contradictory edges; distinguish unknown/manual dependency. Independent inventory and rebuild; graph traversal alone is not causal proof. |
| TEST-64 | Retrieval | Scope and cutoff before indexing/retrieval as well as serving; caches keyed by rights epoch; test reindex, deletion, snippets, similarity score and result count leakage. |
| TEST-65 | Model load | Inert formats, trusted revision, no remote code or executable serialization; check decoder bounds, model shape and resources in isolated loader. |
| TEST-66 | API | Test object ID guessing, CSRF, stale sessions, role change, nested routes, downloads and operation replays; deny both bytes and unauthorized metadata. |
| TEST-67 | UI | Escape HTML/markup and protect content types, CSP and isolated downloads; no scripts/navigation from cell text; test accessibility and browser error paths. |
| TEST-68 | CI | Pin action revision, minimal permissions, no secrets on untrusted PRs, attest artifact and restrict runner; verify signed artifact before deployment. |
| TEST-69 | Restore | Restore old data with newer revocation/deletion/role state, interrupted steps and stale writers. No read before current independent authority/witness verification. |
| TEST-70 | Retention | Track deletion across backup, index, caches and derived artifacts; test restored tombstones and legal holds; document expiry and copy limitations. |
| TEST-71 | Split | Steward validates connected split, mirrors, public exposure and weak-label lineage; any affected evaluation invalidated, pretraining uncertainty disclosed. |
| TEST-72 | Agents | No direct write tools, independent allowlisted broker only; quotas, wall time, bounded loops, cancellation and fallback; exhausted run halts, no publication effect. |

## Supplementary denial schedules

| Test | Adverse case and expected observation |
| --- | --- |
| TEST-SV-01 | Native sandbox bypass/inherited environment, cwd, handles, sockets or child jobs. Define enforcement mechanism and parent/child capability allowlist; independently observe isolation, kill full process tree. |
| TEST-SV-02 | Malformed shared strings, XML depth/metadata inflation, duplicate ZIP entries, local/central-header mismatch, encrypted/unknown package and parser differential. Strict allowlist and cumulative limits; reject ambiguous input with no partial output. |
| TEST-SV-03 | Data poisoning of labels, dictionary, source identity or review answers. Quarantine discrepancies; independent evidence and two-reader audit; version, revoke and invalidate affected model/benchmark. |
| TEST-SV-04 | Semantic suppression disclosure via difference, totals, repeated queries, metadata or model suggestion. Govern compositions and derived scope; no prohibited inference/release; explicit hold. |
| TEST-SV-05 | Time-of-check/time-of-use for grant, signer, expiry, object pin and active download. Specify linearization/authorization lease, revocation-in-flight and transaction rules; exercise each race. |
| TEST-SV-06 | Idempotency-key collisions/expiry, actor or tenant mismatch, tampered cursor, operation-status side channel. Bind canonical scope/body and retained outcomes; reject unknown reuse or authorization failure. |
| TEST-SV-07 | Storage exhaustion/GC race and corrupt filesystem or partial transfer. Verify bytes before acceptance, hold retained versions, cap scratch, separate authoritative commit from serving state; client checks digest. |
| TEST-SV-08 | Malicious or mistaken approver/insider, signer key theft, collusion, clock rollback. Distinct real people and roles, scoped signature, key revocation, audit witness and emergency disable; disclose collusion residual. |
| TEST-SV-09 | Rollback of policy/witness/keys along with backup. Independent monotone checkpoint and current rights ledger, fence old workers; no reopen under unverifiable state. |
| TEST-SV-10 | External fetcher redirect, DNS change, compromised source, partial download and changed license. Allowlisted official origins with bounded verified redirects/response sizes, digest/version and provenance; don't assume TLS proves semantic truth. |
| TEST-SV-11 | Generated transformation exploits typed but dangerous operations, resource blowup, rounding or nonadditive conservation assumptions. Allowlist operators, type/precision/domain contracts, output cardinality cap and independent dry-run oracle. |
| TEST-SV-12 | Public Git/history leak, artifacts in CI, screenshot/telemetry disclosure and metadata paths. Private-by-default, approved allowlists, redacted scans, access-limited retention and separate distribution review. |
| TEST-SV-13 | Dependency exploit after build, SBOM staleness and unsupported patches. Repeat dependency review at release and on advisory; exposure-based disposition, revoke affected artifact, regression and rebuild. |
| TEST-SV-14 | Witness or reviewer unavailability makes automatic recovery unsafe. Explicit availability degradation, local read-only/demo limits, staffed incident route, fail closed on critical unknown. |
| TEST-SV-15 | Candidate explosion, adversarial regex/Unicode and extreme graph structure. Limit normalized input, bounded solver/traversal, fair queue and explicit abstain; test peak and termination. |

## Additional I1–I7 counterexamples

| Invariant | Challenge | Required bounded outcome | Applicability |
| --- | --- | --- | --- |
| I1 Private until commit | Retrieve staged objects, guessed keys, signed links, pre-commit reads and stale caches; crash before commit. | Zero unauthorized stage bytes/metadata; uncommitted artifact not visible. | Local and shared |
| I2 Fresh, single-use, correctly bound approval | Change all signed fields, revoke roles/grants between stage and commit, expiry boundary, nonce reuse and competing writers. | Only correct authorized successor commits; invalid attempts remain held/denied; nonce consumed once. | Simulated in pilot, real separated people for publication |
| I3 Atomic authoritative history | Fault after each logical write and commit response loss. | Either original or complete successor with history, selection, approval, audit, outbox, operation; no partially authoritative state. | Local transaction, include outbox only if enabled |
| I4 Whole, integrity-checked reads | Missing/corrupt/truncated objects, concurrent GC, head change during response, revoked read. | No completed accepted mixed manifest; read fails closed or client rejects failed digest. Already transmitted bytes cannot be recalled; define this limitation. | Reject incomplete reads even after commit |
| I5 Ordered and deduplicated consumer effects | Duplicate, gap, reordering, loss of ack, consumer crash before/after local effect. | Cooperating inbox records effect transactionally once and in order; ambiguous irreversible external effects held, never blindly retried. | Pilot denies delivery. Inbox proof only on cooperating receivers |
| I6 Historical integrity | Late, duplicate, conflicting edition, withdrawn data and compensating correction. | All lawful prior accepted cutoffs match independent replay; correction adds new manifest; revoked bytes unavailable, not silently substituted. | Every retained lawful cutoff |
| I7 Recoverable recovery | Interrupt every recovery checkpoint; stale lease, outdated grants, corruption or missing witness. | New fence, verified checkpoints and current rights before opening; no stale actor, resurrected access or unverified delivery. | Simulated local fault schedule. Independent witness for protected reopen |

Run only in a future authorized context. A local denial of remote delivery cannot qualify I5 on a real destination. Verify background workers, file durability and GC, expired identity and rollback under the actual enabled topology. Count distinct schedules and failures, never imply exhaustive proof.
