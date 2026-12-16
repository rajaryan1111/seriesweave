# SeriesWeave

**Private deterministic engineering MVP** · One fictional monthly orders report. A correction moves two orders from West to East. Which outputs changed, what could a reviewer have known on February 4, and can a failed write leave half a correction behind?

Run on the qualified native macOS environment with Python 3.15.2 and its SQLite 3.54.1 module. No installation, network, environment file or service is required. Start from the trusted checkout or extracted source folder.

```sh
python3 -I -B -S tests/check.py
cd src
python3 -E -B -S -m seriesweave walkthrough
python3 -E -B -S -m seriesweave walkthrough --json
python3 -E -B -S -m seriesweave evaluate
cd ..
python3 -I -B -S tests/benchmark.py > benchmark.json
```

The CLI reads fixed commands only. Append `--json` to each. Errors return code 2 with a bounded JSON diagnostic on stderr. A hold is a valid report. `evaluate` explicitly reruns the rejected synthetic candidate. Normal operation never trains or loads a model.

| Command | What to inspect |
| --- | --- |
| `ingest` and `provenance` | Pinned source bytes, version drift, SHA-256 and zero-based half-open row spans excluding LF |
| `history` | Receipt order A, C, B versus publisher order A, B, C |
| `match` | Candidate scores and all optimal alternatives. The separate tie is held |
| `compare` and `impact` | East +2, West −2. Total is reachable and unchanged at 100 |
| `recovery` | Forced rollback, retry, duplicate suppression, verified restore and stale writer denial |
| `walkthrough` | All the above in one process with disposable SQLite state |
| `demo`, `unit-conflict`, `missing-west`, `duplicate` | Original E1 comparison and denial cases |
| `evaluate` | Engineering holdout results only. The logistic candidate made no accepted matches |

Read the [operator and reviewer guide](docs/MVP.md), [engineering gates](docs/ENGINEERING.md) and [comparison contract](docs/E6-CONTRACT.md). The research and planning documents below retain their checkpoint status. The bulk mandate applies only to private engineering. No outside inputs, scientific activation, real publication, deployment or distribution.

## Historical governance references

- [EXECUTION_STATUS.md](docs/governance/EXECUTION_STATUS.md) and [DECISION_LOG.md](docs/governance/DECISION_LOG.md) distinguish the current authority from pending decisions.
- [REMEDIATION_AUDIT.md](docs/governance/REMEDIATION_AUDIT.md) · [CORRECTION_MATRIX.md](docs/governance/CORRECTION_MATRIX.md) · [FINDING_DISPOSITIONS.md](docs/governance/FINDING_DISPOSITIONS.md)
- [PRD.md](docs/canonical/PRD.md), [TRD.md](docs/canonical/TRD.md), [ARCHITECTURE.md](docs/canonical/ARCHITECTURE.md) and [RULES.md](docs/canonical/RULES.md) govern the proposed system.
- [EXPERIMENT_PROTOCOL.md](docs/research/EXPERIMENT_PROTOCOL.md) contains the unsigned SW-P0-R2 design and earlier alternatives. [MASTER_ROADMAP.md](docs/governance/MASTER_ROADMAP.md) separates the local demonstration from later research and services.
- [REQUIREMENTS_TRACEABILITY_MATRIX.md](docs/governance/REQUIREMENTS_TRACEABILITY_MATRIX.md) connects controls and tests to future evidence. [DATASET_LICENSE_AUDIT.md](docs/research/DATASET_LICENSE_AUDIT.md) records rights limits.

Keep the repository private. There is no license grant, phase transition, publication permission or deployment authority.
