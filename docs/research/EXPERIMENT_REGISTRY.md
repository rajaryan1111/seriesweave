# Study event ledger

**Provisional** · Depends on [EXPERIMENT_PROTOCOL.md](EXPERIMENT_PROTOCOL.md) · Require run manifests.

**No registered execution.** No protocol, run, prediction, adjudication, trained model or result is issued by this draft. Keep evidence cells empty until observed. The steward must approve access and choose signed append-only local records or a controlled registry before use.

| Future event | Required private record | Stop condition |
| --- | --- | --- |
| Preregistration | Stable study ID, timestamp, signatures, scope, protocol hash, analysis plan, primary comparator, budget and amendments | Missing authority or unratified thresholds |
| Data seal | Rights snapshot, frame, sources, splits, exposure audit, truth custodian and opaque manifest references | Overlap, leakage or unknown permissions |
| Arm lock | Revision, environment and dependencies, features, software, model, prompt, policy, seeds, thresholds and resource limits | Unversioned setting or unmatched inputs |
| Attempt | Run ID, parent, clocks, host, arm, logs, exclusions, outputs, resource peak, failure and retry decision | Keep every failed attempt and stop at ceiling |
| Unseal and score | Independent actor, time, label version, evaluator digest, paired counts, costs, uncertainty, strata and safety events | Missing audit, exposure or uncontrolled changes |
| Review | Replication record, contrary evidence, scoped verdict, reviewer, expiry and disposition | Retire exposed data before amended confirmation |

Append corrections as new events pointing to the original hash. Preserve both label versions and score both when lawful. Log all accesses and keep identifiers or sealed truth out of the repository.

## Separation of attempts

No study or run entry exists. A future preflight refusal goes to the authorization log. Once authorized, append an attempt even on startup failure. Before scoring require the signed frame and code hashes, primary and sensitivity seeds, independent lock of the predictions, all adverse events and the time of authorized truth join. Keep the custodian's private locations outside Git. Corrections append a linked version and cannot overwrite the observed failure or restore blindness.
