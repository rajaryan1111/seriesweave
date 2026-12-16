# SeriesWeave

**A private workbench for reviewing revised statistics.** A monthly network total still reads 5,986. Two of its districts changed by 120 trips in opposite directions. See which reports were affected, inspect the source rows and decide whether an edition is safe to accept.

The default session uses original fictional releases. An optional [private Eurostat pilot](docs/H8.md) replays two specific, previously admitted EU GDP vintages. No other external inputs, public use, deployment or scientific evaluation are authorized. Deterministic reconciliation is active. All five learned challengers across E6, F3 and G3–G4 remain rejected. In the latest 96 synthetic decisions, a frequency lookup matched both replacements with 62 correct and zero wrong. See the [qualification verdict and five-minute tour](docs/G8.md).

## Classification review

Choose **Classification** to compare two fictional editions of the Lumen craft register. Inspect the 01 split, 30 merge and two equally ranked polishing links. Resolve them using reviewer-only notes and replay the graph before the correction. [Walkthrough](docs/J7.md) · [Exact solver](docs/J3.md) · [Controls](docs/J4.md) · [Evidence and limits](docs/J9.md) · [Conditional admission](docs/J10.md) · [Independent review dossier](docs/K1.md).

Run **Benchmarks** for a live comparison of exact component solving and whole-component abstention. Compare the seven fictional controls, then open **Inspect links**. See [scale qualification](docs/K4.md), [local readiness](docs/K9.md) and the [K decision tracker](docs/K10.md).

## Run the workbench

Use a trusted checkout or the extracted source directory on macOS. Final qualification used arm64 CPython 3.15.3 with SQLite 3.55.0. No package installation, environment file, cloud account, GPU or build step is required for the product.

```sh
python3 -I -B -S -c 'import sys,sqlite3; print(sys.version,sqlite3.sqlite_version)'
python3 -I -B -S tests/check.py
(cd src && python3 -E -B -S -m seriesweave.web)
```

Open the printed `http://127.0.0.1:<port>` in a local browser. Keep Terminal open while reviewing. Close the server with Control-C. This discards the private SQLite session. Run only on a trusted, single-user computer. Keep the entire source tree and its pinned artifact together.

| Try this | What to verify |
| --- | --- |
| Halcyon Transit · E1 → E2 · Jun | Elm +120, Bank −120, network unchanged. Change month or chart series. Inspect a source hash and row offsets. |
| Schema changes and Field mappings | Inspect versioned area aliases, compatibility, score and global gap. Open Elm, select identity verified and approve. Review the edition with the source-checked reason. |
| Impact graph and History & replay | Follow the network to districts. Replay E3 and inspect the new total. |
| Arden Grid · E1 → E2 | Open either South mapping. Two optimal alternatives and incomplete evidence block approval. Record a rejection. |
| Activity log | Rehearse an interrupted write and verify the restored decision count. |
| Model lab and Benchmarks | Inspect the failed qualification and reliability bins. Run an actual 30-sample local measurement. |

## Private vintage pilot

Use the [owner decision record](docs/H1-DECISIONS.md) and [run guide](docs/H8.md). The private files are deliberately separate from Git. The Eurostat view explains an unchanged overlap of 22 quarters, exact source coordinates and why training stopped. The fictional views demonstrate dependencies and ambiguous identities. Only the current H receipt pair can start the private mode.

## Terminal demonstration

```sh
(cd src && python3 -E -B -S -m seriesweave flagship)
(cd src && python3 -E -B -S -m seriesweave flagship --json)
(cd src && python3 -E -B -S -m seriesweave walkthrough)
```

`flagship` scripts two reviews against a new disposable database. The original `demo`, `walkthrough`, `ingest`, `history`, `match`, `compare`, `impact`, `provenance`, `recovery` and denial commands remain available. `evaluate` explicitly reruns the **old rejected E6** comparison. The web application reads a pinned report and never fits a model.

## Verification and design

- [Authorization and limits](docs/GATES.md), [failure analysis](docs/G1.md), [public documentation review and pending admission request](docs/G2.md)
- [Residual protocol](docs/G3.md), [linear results](docs/G3-results.md), [neural checks](docs/G4.md), [optimizer comparison](docs/G5.md)
- [Feedback and API changes](docs/G6.md), [local CI and M3 measurements](docs/G7.md)
- [Architecture, storage, mathematical details and API](docs/WORKBENCH.md)
- [F1–F8 decisions, checks and restrictions](docs/ADVANCED.md)
- [Earlier engineering comparison protocol](docs/F3.md) and [measured outcomes](docs/QUALIFICATION.md)
- [Original CLI contract](docs/MVP.md), [original comparison](docs/E6-CONTRACT.md) and [prior measurements](docs/MEASUREMENTS.md)

`tests/check.py` uses only the standard library. For the complete local gate with existing developer tools run `bash tests/local-ci.sh`. Add `--browser` with a resolvable Playwright Node package and local Chrome. [Verification instructions](docs/WORKBENCH.md#reproduction) explain the environment and limits. There is no hosted CI claim.

Branch `engineering/real-world-intelligence` continues the verified `engineering/ai-qualification` workbench. The engineering mandate is narrower than the future research and production roadmap. All historical evidence and the previous MVP remain at their original checkpoints. The project [license](LICENSE) grants no distribution rights.
