# Operating and reviewing the private MVP

## Five-minute walkthrough

1. **0–1 min** Run `walkthrough` from the [README](../README.md). Ask why an unchanged total could still need a review. Point to the +2 and −2 corrections and the two different output dispositions.
2. **1–2 min** Show the byte spans in `provenance`, then `history`. B was released on February 3 but arrived last. At a February 4 release cutoff, knowing only A and C yields A. Learning B changes the answer. The latest release is still C.
3. **2–3 min** Show `match --json`. The registered shorthand maps at 9900 basis points. Two equally good targets in a separate case produce a hold. Explain why picking the first one is unsafe.
4. **3–4 min** Run `recovery`. Interrupt the transaction after its history insert. The previous head survives, a retry accepts B once, and restoring the copy fences the old writer. Point out the simulated policy and witness.
5. **4–5 min** Run `evaluate`. Discuss the difference between getting the rank right and accepting a safe match. The challenger abstained everywhere. Scope ends with fictional cases, a private local scratch store and repeatability on this machine.

## Architecture

```text
fixed CLI → product.py → intake.py worker → pinned CSV → immutable Snapshot
                         ├→ history.py    → receipt and release views
                         ├→ match.py      → legal pairs → assignment or hold
                         ├→ impact.py     → original whole-item report
                         └→ history.py    → versioned sum graph and exact effects
accepted mapping + resolved effects → ledger.py → local SQLite + Authority
explicit evaluate → learning.py → same match.py veto, threshold and optimizer
```

## State and replay

```text
receive A, C, B → inspect all three → accept A → preview B
    → inject failure after history insert → rollback to A
    → retry B → verify head 2 → retry returns 2 → deliver local events 1, 2
    → backup → verify copy, checkpoint and grants → change epoch
    → replay accepted A, B → deny old writer and suppress duplicate effect
```

C is a received reference, outside the two-version commit demonstration. The in-memory history example treats all three as eligible snapshots. Its local sequence is separate from the accepted ledger sequence. CLI invocations do not share state. There is no claim of a durable service. Stage commands replay prerequisites from the same pins. The E1 no-write check covers only the original commands after imports.

### Data contract

`intake.CATALOG` and `PINS` are the authored manifest. v1 ends in count and flag, v2 in quantity and note. The declared numeric rename changes a nonnegative integer to a two-place decimal. Note replaces a dropped field. Unknown versions, reordered headers, unknown units, definitions and malformed or missing fields fail closed. One unquoted record per LF line, strict UTF-8, ten columns. No expression execution, archives, URL, path or data options. One observation per region within the fixed publisher, period, measure and edition. Units must agree. The E1 projection rejects fractions and suppression. No imputation. Decimal arithmetic uses a 32-digit context for the two disjoint inputs. Display changes compare whole units separately from exact deltas.

The worker accepts a fixed key and at most 64 KiB of authored data. CPU stop 15 s, parent timeout 10 s, peak RSS check before export at 512 MiB. The test-only decoder has 16 MiB, 10,000-row, ten-field, 32 KiB cell and stricter type limits. Bulk decode benchmarks bypass the public pin gate only inside the trusted test harness. The operating system rejected a data-segment cap. This worker lacks hard native memory isolation. Arbitrary input is prohibited.

### Matching and effects

All pairs are considered within 10 × 10. Veto missing or conflicting unit, period, grain or definition. Cascade scores key identity, shorthand, stable ID and normalized path at 10000, 9900, 9800 and 9700. Otherwise average token Jaccard and trigram cosine, rounded to basis points. Scores are utilities, with no probability or strict global priority interpretation. Registered A/B regional keys supply the E/W projection in the demo. No generic schema discovery.

For each row i and occupied target set S, take the maximum of skipping i and every positive score minus cutoff plus the suffix optimum with the target reserved. Terminal value is zero. By backward induction this enumerates all lawful one-to-one choices. A second pass follows every equality edge from the empty mask. Only a unique supported target is eligible. A tie with unmatched also holds. Cost is O(n m 2^m), bounded by 120,000 charged options. No truncation. On [[9,8],[8,0]], choosing 9 first yields 9, cross-pairing yields 16. An exhaustive oracle checks scores and alternatives on 128 seeded small matrices. Unsupported group mappings stay out of scope.

`Timeline` selects whole snapshots at inclusive sequence cutoffs. A notice carries no value. Withdrawal clears the local view. Release selection is a separate query over received release dates, with no invented publisher time for local withdrawal. Ambiguous latest releases fail. The graph hashes sorted typed sum definitions and traverses topologically. At most 10,000 derived nodes and 50,000 edges. Unknown, repeated-through-overlap, missing or incompatible leaves hold descendants. Cycles fail. Suppression holds the registered inventory. Recompute fully. No incremental cache, general disclosure control or coverage of unknown external copies.

### Storage and security boundary

Single serialized writer in a freshly allocated private directory. Constant names, symlink and hard-link checks, bound parameters, strict tables, foreign keys, trusted schema off, synchronous FULL. Up to 256 commits, 1,024 receipts and 8,192 SQLite pages per store. The intake layer records conflicting receipts without replacing bytes. The product ledger admits only exact pins. Preview authority, monotonic committed ticks and checkpoint are simulated in memory. Operation, nonce, parent, reviewer, expiry, digest and epoch bind a ticket. BEGIN IMMEDIATE protects history, approval consumption, audit, outbox and head. Missing independent truth closes reads. Restore compares the snapshot to the current simulated witness and rechecks policy before opening. Only the accepted chain and inbox prefix are witnessed. Receipt timestamps have no independent attestation. No protection against an owner rewriting the program and witness together, hostile same-user filesystem races, process-wide clock manipulation, actual disk loss or a compromised OS.

Tests include child termination before and after commit, lost response, quota exhaustion, blocked writers, corrupt blobs/events, stale backups, grant withdrawal and interrupted restore. Effects are SQLite inbox simulation only. No remote exactly-once or power-loss guarantee. A failed attempt leaves the last verified state authoritative. Revoke access if verification fails. Do not repair by resetting the witness. For this exercise discard the disposable store and replay the original inputs.

### Engineering comparison

See [fixed design](E6-CONTRACT.md). The canonical target vocabulary is shared. Source layouts permute four components across the 24 groups. Dates, producers, entities and full source layouts differ. The same developer authored generation and evaluation. Features summarize token overlap, cosine of TF-IDF vectors, L1 distance divided by combined L1 mass and ID equality. The small convex logistic fit permits analytical checks. An untrusted JSON digest is insufficient authorization. The loader expects independently supplied known-good bytes by hash, a canonical schema and the exact fit lineage. No CLI accepts a model. A tree or neural model would add tuning without addressing the small designed sample. The rank-only diagnostic uses unique first choices followed by one-to-one conflict resolution. It cannot authorize action.

### Reproduction

Run the commands in the README. `tests/check.py` fails on skipped tests and runs the original audit hook last. No third-party runtime or test packages. Use the same native Python and SQLite versions. `-I -B -S` isolates the test runner. `-E -B -S` uses the trusted src directory and excludes Python environment overrides, bytecode writes and site startup. Run only inside a reviewed source tree. Local development checks use Ruff format and lint, Pyright, scoped Semgrep rules and redacted Gitleaks. Hosted checks remain unverified.

The macOS benchmark uses a fresh process per batch, then one priming batch and 30 warmed batches in fixed order. It reports raw timings, host checks, digests and median, nearest-rank p95 and maximum in milliseconds. Host caches remain live. Allow 15 GiB free beforehand and monitor memory pressure. Stop on persistent red pressure, swap growth over 1 GiB or a violated charter limit. No untrusted workloads. Compare the same inputs and host before diagnosing a regression.

A text CLI makes the correction, hold and recovery visible without a listening port, browser or build chain. A GUI is deferred until a review task demonstrates that need. This package is for private owner review only.
