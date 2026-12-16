# Reviewing SeriesWeave

## Architecture

```text
                   trusted local browser
                 HTML / SVG / CSS / JS
                            │
                 127.0.0.1 ephemeral port
                            │
                   web.py   │   flagship.py ← CLI
                            ▼         │
                   desk.review ◄─────┘
             ┌───────────┬──────────────┐
             ▼           ▼              ▼
       series.py     match.py      lifecycle.py
      pinned CSV       vetoes       pinned JSON
      pinned JSON     solver.py     disabled fits
             │           │              │
             └───→ effects and mapping review
                             │
                       Desk.record
                             ▼
              SQLite decisions + cursor_state
                             │
            backup → interruption → verify copy
```

One synchronous HTTP server and one writer suffice for a local reviewer. Native modules share the implementation with the CLI. Static assets avoid a package build, network fonts and third-party scripts. The original edition engine, temporal dual-cutoff queries, ledger and E6 comparison remain separate reproducible paths. The newer session table stores **review decisions**. It cannot publish statistics, disburse benefits or deliver external messages.

## Inputs and outputs

Only known pins are clickable. Each fixture has six monthly periods in Jan–Jun 2026, four districts, two regions and one network total. Three dated revisions exist for each publisher. These are generated from authored rules, checked against versioned SHA-256 pins and parsed afresh. The strict single-line CSV and canonical JSON array grammars accept a limited ASCII subset of UTF-8. Reject over 64 KiB, more than 1,024 bytes per line, duplicate keys or coordinates, unsupported order, unknown versions, mixed scopes and unexpected fields. Numeric precision is fixed per source. Missing and suppressed states require an explicit marker. Byte spans are zero-based, half-open and exclude LF and JSON separators.

For each release, validate 24 (period, district) coordinates. Resolve the authorized Harbor → Bank classification alias and count → amount, flag → state schema changes. Rebuild 42 dispositions for a pair. Parents always sum leaves once, using a 32-digit Decimal context. Withhold affected comparisons on missing or suppressed values. A nonzero leaf delta makes the total reachable even if the sum is unchanged. Grid's deliberately ambiguous **mapping exercise** projects the two southern labels to a common parent. Typed observations still drive the preview. The mapping hold prevents acceptance. This is a simulated ambiguous presentation and does not establish natural ambiguity or general confidentiality protection.

`History` stores exact immutable releases and distinguishes a duplicate from a conflicting identity. The web timeline shows publisher release order. The original `history` CLI demonstrates the difference between local receipt and publisher time. Combining these into a general bitemporal warehouse remains future work.

## Exact matching

Use an integer utility per eligible edge, score minus 7,000 basis points. Disallow missing or incompatible metadata. The product gives a stable-ID agreement 9,800, or only a common southern parent 9,000 for two competing labels. Strictly positive utility is required. Each vertex can be used at most once. Unmatched has zero utility. There is no probabilistic interpretation of these scores.

1. Split the positive bipartite graph into connected components. No component can consume another's targets, so optima add. Isolated rows are unmatched.
2. Within each component pad to a square with zero-value missing edges and negate gains. Any positive partial matching extends with zero or other unused pairs, and any square assignment projects onto a legal partial matching by dropping zeros. Thus the maximum partial objective equals the square optimum.
3. Use an integer Hungarian augmenting-path algorithm. Nonnegative reduced costs and equality of primal and dual objective certify optimality. All other optima consist entirely of tight edges.
4. Contract each matched pair to its chosen column. For any row, a tight move from its current column to another occurs in some optimum exactly when that other column can return along tight moves. This follows from decomposing two permutations into cycles. Integer bitsets compute transitive closure. Map zero completions back to unmatched and hold every non-singleton support.
5. A row margin can disagree with the global optimum. Deleting its selected edge and resolving gives the objective gap to the best plan excluding that edge. Lowering only that gain by less than the gap preserves its necessity. At equality a competing plan reaches parity, including the option of dropping an edge at zero. This is single-edge sensitivity only.

Time is cubic in the largest dense component per solve, with quadratic storage and an additional solve for a requested deletion gap. Maximum 200 sources, 200 targets and 40,000 entries. The UI requests four gaps. The timed large matrices measure a single solve. Sparse components can be much cheaper. There is no greedy fallback. The prior solver remains the small-instance oracle.

## Database and recovery

```text
decisions(seq INTEGER PRIMARY KEY 1..64, op UNIQUE TEXT,
          body BLOB ≤2048, seal TEXT)
                    ↑ same transaction
cursor_state(id INTEGER PRIMARY KEY = 1, seq INTEGER, seal TEXT)
```

The body includes operation, expected revision, source, edition, scope, choice and canonical review digest. Each seal hashes the previous seal and canonical body. Immutable row triggers reject changes. A single BEGIN IMMEDIATE serializes verification, comparison to the submitted revision, insert and cursor update. A retry with identical operation content returns the original sequence. Changed reuse or stale, repeated and contradictory decisions fail. A rejected field blocks edition approval. A qualified mapping and explicit approval are different states. Session choices are final. A fresh process starts a fresh fictional review.

Before serving subsequent API calls the server compares the original file identity and the in-memory chain checkpoint. Inconsistent state blocks access. Restore rehearsal uses SQLite backup, an actual interrupted cursor deletion on a copy, rollback and replay into another private copy. Sixteen recent rehearsal summaries survive within this process. No real user data or persistent external effects exist. The original ledger separately exercises stale writer fencing, inbox deduplication and missing witness. A coherent rollback of both code and local truth, a malicious local administrator, power loss and independent custody remain outside this guarantee.

## Local API

GET permits only `/`, `/desk.js`, `/desk.css` and `/icon.svg`. No file or query selector. The page receives a per-process review key. POST requires the exact local Host and Origin, JSON type, one decimal Content-Length up to 2,048 bytes and the page's X-Review header. Transfer encoding and cross-site fetches are denied. No CORS opt-in. JSON keys must be unique. The socket timeout is three seconds per blocking operation. Close after one request. Error replies have bounded error codes. The benchmark action is rate-limited.

| POST | Body | Result |
| --- | --- | --- |
| `/api/review` | `{"source":"transit","edition":2}`. Source may also be grid, edition may be 3 | Adjacent releases, monthly effects, schema, candidate support, hashes, history, decisions and recent recovery |
| `/api/decision` | `{"source":"transit","edition":2,"scope":"Elm","choice":"approve","revision":0,"op":"example-1"}` | Sequence number. Also supports edition scope and reject. Supply the event count and a fresh operation ID for a new decision |
| `/api/models` | `{}` | Pinned comparisons, refusal, simulated switch and rollback |
| `/api/recover` | `{}` | Verified copy and rollback counts |
| `/api/benchmark` | `{}` | 30 warmed samples per route, median, nearest-rank p95 and max |

400 covers invalid content, 403 origin or session, 404 unknown route, 409 decision conflict, 413 length, 415 media, 429 repeated profiling and 503 storage or checkpoint unavailability. The local application assumes a trusted single-user machine. Any local process able to impersonate a browser can read the page key. A slow client can delay the serialized server. The key, CSP and origin restrictions do not provide multi-user authentication. No public listening mode, uploader or model selector.

## Reproduction

From a trusted checkout, use native arm64 Python on macOS as described in [README](../README.md). Do not execute with optimization enabled. No dependency installation for normal use. The advanced model ledger is replayed only on explicit test or reproduction. The comparison JSON is generated deterministically and checked against fixed digests.

```sh
python3 -I -B -S tests/check.py
(cd src && python3 -E -B -S -m seriesweave.diagnosis)
python3 -I -B -S tests/monitor.py python3 -I -B -S tests/qualify.py > qualification.json
python3 -I -B -S tests/monitor.py python3 -I -B -S tests/scale.py > scale.json
bash tests/local-ci.sh
bash tests/local-ci.sh --browser
```

The full gate needs Ruff, Pyright, Node, Semgrep and Gitleaks. The browser option additionally needs Chrome and the installed Playwright Node package resolvable via NODE_PATH or normal module lookup. No installation takes place. The browser harness starts and closes its own localhost session. An optional existing private directory after `--browser` receives screenshots. Use the gated commands serially. The monitor samples macOS swap and pressure, available disk, elapsed time and process RSS by group and descendants. It cannot catch every peak or account perfectly for shared memory. Stop on resource violations. Do not run while other jobs place pressure on the machine. Exact tool versions and evidence are in the private handoff.

No study, deployment or distribution authority follows from these instructions.
