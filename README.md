# SeriesWeave

**Trace a statistical correction from its source row to every affected report.**

June ridership still reads **5,986**. Elm gained 120 trips and Bank lost 120. The published total looks unchanged, yet both districts and their regional reports need a review. SeriesWeave reconstructs each edition, shows where the revisions cancel and records the evidence behind a human decision.

Private **1.0.0-rc.1** · Python and SQLite · Local, single-user demonstration · Deterministic matching

[Three-minute tour](docs/L6.md) · [Architecture and algorithms](docs/L6.md#architecture) · [Benchmarks](docs/L7.md) · [Release status](docs/L8.md)

![Two district corrections cancel in the Halcyon Transit network](docs/screens/overview.png)

## Run locally

Use the repository root or the extracted `source` directory on a trusted Mac. The tested stack is arm64 CPython 3.15.3 and SQLite 3.55.0, with Chrome for the interactive demo. No runtime package install, environment file, account, GPU or build step.

```sh
unset SERIESWEAVE_PILOT
python3 -I -B -S -c 'import sys, sqlite3; print(sys.version, sqlite3.sqlite_version)'
python3 -I -B -S tests/check.py
(cd src && python3 -E -B -S -m seriesweave.web)
```

Open the printed loopback address. Keep Terminal open. Control-C ends the disposable session. The service is intended for a trusted local owner. Do not share the port, session key or private pilot material.

For a terminal-only review run these commands separately from the same directory.

```sh
(cd src && python3 -E -B -S -m seriesweave demo)
(cd src && python3 -E -B -S -m seriesweave flagship)
(cd src && python3 -E -B -S -m seriesweave flagship --json)
```

`demo` compares East and West with exact integers. `flagship` exercises two fictional publishers, historical comparison, a blocked review, model rejection and transaction recovery. See the [CLI guide](docs/MVP.md) for individual stages.

## What can a reviewer check?

|Question|Workbench action|
|---|---|
|Was the total unaffected or did changes cancel?|Follow a district through **Impact graph**, then inspect source byte offsets and SHA-256 fingerprints.|
|Which version was available at a given time?|Use **History & replay** and compare the receipt and release clocks in the CLI walkthrough.|
|Does a renamed field still mean the same thing?|Compare **Schema changes** with **Field mappings**. Inspect the two unresolved South fields in Arden Grid.|
|Did one category split, or are there equally good alternatives?|Choose **Classification**. Source 01 splits, destination 30 merges two sources, and source 05 needs reviewer-only tool notes.|
|Can a decision survive a failed write?|Record a choice, replay earlier revisions and run **Activity log → Test recovery** on a disposable copy.|

![Lumen classification graph with a split, a merge and a held polishing decision](docs/screens/alignment.png)

## Engineering evidence

The release uses a capacitated flow solver with exact per-edge sensitivity. On an 8 GiB Apple M3, two controlled runs measured **41.55× and 41.62×** speedups in median runtime over the reference solver on the same 80-edge fixture. The larger synthetic workload solved 2,460 candidate edges across 31 independent components. Joining them with 30 bridges forced a complete hold. These results exclude retrieval and parsing. [Method, raw workload definitions and limits](docs/L7.md).

Five learned candidates failed their respective gates. On the latest 96 synthetic decisions, linear, shallow neural and lookup methods each returned 62 correct. No learned scorer is active. [Residual protocol](docs/G3.md) · [Linear results](docs/G3-results.md) · [Neural findings](docs/G4.md) · [Prior qualification](docs/QUALIFICATION.md).

The default demonstration uses authored fixtures. The optional [historical Eurostat pilot](docs/H8.md) requires the owner's two separately protected receipts. The 22 shared quarters had unique coordinate matches. No NACE classification exports were acquired. [Independent review remains open](docs/K1.md). No scientific or public deployment claim.

## Further reading

- [Local CI and inactive workflow](docs/L3.md) · [Security and deployment decision](docs/L5.md) · [Private reporting](SECURITY.md)
- [Journal protection](docs/L2.md) · [Exact sensitivity proof](docs/K4.md) · [API and storage](docs/WORKBENCH.md) · [Classification endpoint](docs/J6.md)
- [Recruiter tour, interview questions and résumé examples](docs/L6.md) · [Integration plan](docs/L1.md) · [Final tracker](docs/L8.md)

The private project notice in [LICENSE](LICENSE) applies. No public release or redistribution authorized.
