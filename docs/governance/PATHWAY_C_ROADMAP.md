# Pathway C · implementation roadmap

[Charter](PATHWAY_C_CHARTER.md) · [Qualification rules](PATHWAY_C_QUALIFICATION.md) · [Owner decisions](PATHWAY_C_DECISIONS.md)

**Draft only.** E1–E7 identify proposed engineering increments. They do not renumber P0–P15 or confer phase credit. Each exit is a review point. The next requested mandate is E1 alone. Each later milestone requires a new scope decision even where the text lists only the technical dependencies. No milestone may enable a restricted surface simply because a later test is scheduled.

## Budget and sequence

| Milestone | Developer hours | Cumulative hours | Peak process-tree target | Cumulative disk allowance | Active job estimate |
| --- | --- | --- | --- | --- | --- |
| E1 · Explain one correction | 10–16 | 10–16 | 256 MiB | 0.25 GiB | 0.25–1 h |
| E2 · Typed editions and identity | 10–16 | 20–32 | 768 MiB | 1 GiB | 0.75–2 h |
| E3 · Match or abstain | 14–24 | 34–56 | 1 GiB | 2 GiB | 1–4 h |
| E4 · Time and impact | 14–22 | 48–78 | 1 GiB | 3 GiB | 1–4 h |
| E5 · Commit and recover | 18–30 | 66–108 | 1.5 GiB | 5 GiB | 2–6 h |
| E6 · Challenge the rules | 20–32 | 86–140 | 3 GiB | 8 GiB | 5–13 h |
| E7 · Reproduce and explain | 14–22 | 100–162 | 3 GiB | 10 GiB | 2–5 h |

**Total planning range, 100–162 developer hours and 12–35 active job-hours.** E1 and E2 redistribute the previous 6–10 h contract and 14–22 h input packages into two 10–16 h increments. Their joint 20–32 h is unchanged. E1 now supplies a visible result before durable infrastructure. The low end assumes a working local toolchain, tiny authored cases and no external intake. The upper range still excludes independent qualification, research, public delivery and native containment development.

If E6 is blocked or unnecessary, E1–E5 plus E7 total **80–130 h** for a deterministic prototype. Preserve the missing ML milestone in the report. At 8–12 h/week the full path is roughly 9–21 active weeks. The optional 18 h reserve up to 180 h is unapproved. No schedule commitment. Reforecast after E1 and every exit. A forecast over a milestone's upper limit triggers owner review before extra work. Do not consume reserve silently.

## Shared definition of done

For each milestone require its dependency, owner scope and hardware row above, all listed acceptance cases and [common quality gates](PATHWAY_C_QUALIFICATION.md). Record intended and actual scope, elapsed time, developer and machine hours, peak memory and scratch, artifact fingerprints, test observations, failures, exclusions and rollback evidence in a compact private record. No placeholder result counts. A security breach, missing required check, unexplained nondeterminism or unbounded resource use blocks the exit. Keep the last verified state and record the failure without rewriting history. No empirical research slots are filled by engineering work.

## E1 · Explain one correction end to end

**Objective and authority.** Deliver one local command whose answer a maintainer can independently calculate on paper. Requires [bundle A](PATHWAY_C_DECISIONS.md), explicit E1 implementation authorization and a clean approved implementation base. No prerequisite to run P0 if this specific exception is accepted. Allow 10–16 developer hours total. Stop at the E1 review.

**Scope of the first work.** Limit new files to a small standard-library Python package under `src/seriesweave/`, its tests under `tests/` and one local usage note at `docs/E1.md` on an owner-designated implementation branch. Keep the documentation and research branches untouched. Use authored typed constants inside the tests and demonstration, with no file selector, network, external data, service, database, training, package installation or hosted CI. No Git publication authority.

| Work order | Hours | Required artifact |
| --- | --- | --- |
| 1. Write the expected report and failure cases before implementation | 2–3 | Hand-calculated expectations, fixed dictionary and clear distinction between accepted and preview. |
| 2. Express the two snapshots and compatibility rules | 2–3 | Exact decimals, period, unit, region, edition and evidence IDs. Reject duplicate keys. |
| 3. Compare by stable identity and recompute the two registered outputs | 3–5 | Pure comparison with typed holds, both input deltas and explicit evidence dependencies. |
| 4. Render and verify the command | 3–5 | Offline text report, stable machine-readable projection, automated tests, resource record and short reproduction note. |

**Proposed input contract, entirely fictional.** One additive measure, units in whole items, one month, two disjoint regions forming a complete partition. Two comparable editions A and B. No calendar, concept, scale or precision change. Local accepted view stays A throughout. B is a preview. Register only the East report and the total. Use named source references for both editions of both regional inputs.

| Expected case | A | B preview | Exact expected disposition |
| --- | --- | --- | --- |
| East input and registered East report | 40 | 42 | Delta +2. East report reachable and changed. |
| West input | 60 | 58 | Delta −2. West contributes to total but has no separately registered report. |
| Registered total | 100 | 100 | Delta 0. Reachable and proven unchanged at whole-item precision using both terms. |
| Unregistered copy | Unknown | Unknown | Outside inventory. No assertion about its value, no extra registered output. |

**Acceptance and security.** Run only after authorization. These are test specifications, never observations.

- E1.1 — Produce exactly two registered output assessments, one changed and one unchanged. Explain each from the correct source references, arithmetic and unit. Include no uncited value or automatic publisher-error claim.
- E1.2 — Reverse the regional order. The canonical decision bytes and digest must match. A repeated run cannot mutate A. Separate volatile timing and host data from the stable projection.
- E1.3 — In a separate variant change East's unit without a bridge. Hold East and the total. Never compute a mixed-unit sum or mark either ready. In another variant remove West. East remains comparable and the total becomes unresolved.
- E1.4 — Reject a duplicate fact key and an unknown case selector. Return a bounded diagnostic and no successful report for invalid input. Reject path-like selections. No secret, local path or raw exception text in output.
- E1.5 — Repeat from two fresh processes. Require zero mismatched decisions, identical canonical digests and the E1 resource envelope. Record latency without promising an SLO. Confirm no persistent business state, network dependency or external read of user data.

**Done and rollback.** A reviewer can reproduce the example from the note, explain cancellation and identify what is unknowable. On any mismatch stop at the failing case. Discard only disposable outputs, keep the failed test and restore the prior reviewed behavior. Do not add a parser or database to fix the arithmetic. Handoff is the source diff, expected-versus-observed record, limitations and updated E2 estimate.

## E2 · Preserve typed editions and schema changes

**Depends on** E1, renewed engineering mandate and O11/O12/O14 scoped to original material. **Deliver** a fixed fixture manifest, two bounded authored UTF-8 CSV examples, schema change report and private scratch SQLite store. No arbitrary import. Use the E2 envelope and the tighter input limits.

**Build and verify.** Allow only reviewed, digest-pinned authored bytes from a fixed internal fixture registry. Use a dedicated bounded worker for decoding. Untrusted ingestion still requires independent native containment qualification. Validate dialect, width, type, length, span and typed nulls. Map rows into immutable receipts, assertions and versioned schema. Exercise add, drop, reorder, rename, type drift and unknown unit. Require E1 equivalence through the loader, no silent cast, exact source span per fact, duplicate receipt without extra assertion and quarantine of conflicting identity. Round-trip exact decimal value and declared precision.

**Security and exit.** Reject malformed UTF-8, over-limit fields, formula interpretation, unexpected paths and unsupported formats. An authored-input decoder is not a sandbox. Reject unknown bytes before general parsing. Done when every accepted fixture round-trips and every rejection leaves the prior store intact. Roll back the scratch transaction and retain the E1 path on corruption or migration mismatch.

## E3 · Match or abstain under constraints

**Depends on** E2, scope extension and O12/O13 under the engineering profile. Any new solver dependency requires a separate review. **Deliver** direct projection, template, B0–B2, deterministic cascade, compatibility reasons, bounded assignment and a decision ledger. B3 parity remains a separate research dependency.

**Build and verify.** Compute common admissible sets, explicit unmatched choices and a tiny independent exhaustive reference. Include a case where greedy pairing loses, equal optima, a high lexical score with incompatible units, absent metadata and no counterpart. Require agreement on optimum and supported assignments for every declared small case up to four sources and four targets. Hold differing ties. Report retrieval omissions, score origin and abstentions.

**Security and exit.** Bound candidate count and solver work before expanding. Reject oversize, timeout and unsupported group mappings without partial confident output. Done when no target is double-used, no veto is bypassed and all reference cases replay within E3 limits. Roll back to verified exact mappings and explicit holds on disagreement.

## E4 · Reconstruct the earlier view and trace effects

**Depends on** E3, scope extension and O13 for typed transforms. **Deliver** a versioned event ledger, dependency graph, cutoff resolver and full-rebuild comparison.

**Build and verify.** Test late arrival, duplicate, withdrawal, conflicting edition, notice without replacement, a changed definition and period boundary. Never infer publisher order from receipt. Enumerate the expected cutoff views before optimizing. Verify exact equality of keys, values, states, units, selected versions, evidence and canonical digest against full rebuild at every declared cutoff. Exercise cancellation, rounding, missing dependencies and a cycle.

**Security and exit.** Apply current purpose and suppression checks to every descendant, including aggregate complements across editions. Deny unapproved transformations. Done when all intended outputs have a disposition, all declared cutoffs agree and no unknown becomes unchanged. If incremental traversal disagrees, disable it, preserve the ledger and fall back to verified rebuild within limits. Hold if rebuild cannot qualify.

## E5 · Commit, interrupt and recover privately

**Depends on** E4, explicit approval of the simulated write boundary under O12–O14. **Deliver** a single guarded writer, private staging, ordered local event log, simulated inbox, backup and interruption harness. No real signatures, external delivery or independent witness.

**Build and verify.** Bind the expected parent, operation identity, scoped digest, epoch and simulated single-use approval. Recheck grants and expiry at the guarded decision. Commit selection, history, audit, operation, approval consumption, outbox and head atomically. Inject failure before and after each logical boundary, including response loss. Retry the same operation and reject changed payload, stale parent and wrong scope. Interrupt and resume a snapshot restore under a new fence.

**Security and exit.** Require exactly the old or complete new state, one successor per authorized operation, no duplicate local effect and no mixed read. Deny stale rights after restore. Test disk exhaustion in a bounded harness, never by filling the host. Done when all [seven simulated invariants](PATHWAY_C_QUALIFICATION.md) and their negative cases pass on the declared environment. On failure suspend writes, fence suspect state, preserve diagnostics and reopen only a verified compatible snapshot under current policy. Otherwise remain closed.

## E6 · Test whether learning adds value

**Depends on** E3–E5 and a documented conventional residual. Requires separate signed fitting and data authority under [bundle B](PATHWAY_C_DECISIONS.md), including scoped O06–O12 and O14 decisions. **Deliver** the B4 feature manifest, grouped split, model record, paired comparison, negative findings and withdrawal exercise. No independent study.

**Build and verify.** Freeze the fixture families, assistance level of zero, declared feature views, comparison and failure rules. Fit from scratch only on permitted groups. Compare against the best implemented conventional route and matched B2, with ranking and policy effects separated. Report all eligible cases including holds, no-matches and unknowns. Require zero forbidden overlap and zero veto bypasses. Recreate the fit under the declared environment, explain any numerical variation and require identical discrete decisions. Simulate model withdrawal and restore the conventional path.

**Security and exit.** Reject unsupported features, unauthorized model bytes and unverified provenance. A valid null completes a comparison with the model disabled. A missing permission, unsupported class, failed fit or incomplete ledger leaves E6 blocked. No production promotion or scientific superiority decision. E7 may document the deterministic prototype with E6 explicitly excluded.

## E7 · Demonstrate repeatability and limitations

**Depends on** E5, an explicit E6 disposition, scope extension and O15/O17. O18 is required before anyone outside the authorized private scope receives the demonstration. **Deliver** a reproducible offline package, concise walkthrough, benchmark report, failure ledger and scope statement.

**Build and verify.** Rebuild from the approved dependency record in a clean local environment. Perform two fresh self-reruns, including holds, failed writes and recovery. Require identical canonical outputs and all enabled quality gates. Measure the workload in the [qualification plan](PATHWAY_C_QUALIFICATION.md). Show assumptions, reference answers and all skipped cases in accessible text.

**Security and exit.** Allowlist package contents and check logs, paths, dependency inventory, secrets, credits and offline startup. No real data, secrets, hidden services or audience expansion. Done when an owner can follow the private walkthrough and distinguish simulated, observed, missing and independently unverified capabilities. Withhold the package on drift or disclosure, preserve the last safe local version and review the discrepancy.

## After the engineering track

No automatic extension. Re-estimate the flagship gap from actual E-stage evidence. Preserve the [canonical roadmap](https://github.com/rajaryan1111/seriesweave/blob/fbadf42d136abe578bc6da4e2493e5f7dc97f89a/docs/governance/MASTER_ROADMAP.md) for P0, the formal product path, P11/P12 hardening and private P15 evidence review. Do not automatically credit E work toward those budgets. P5/P8 research, P13 shared deployment, P14 independent confirmation and public release remain separate decisions.
