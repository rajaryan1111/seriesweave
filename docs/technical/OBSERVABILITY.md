# Signals, privacy and intervention

**Provisional** · Depends on [SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) · Check redaction and signal quality.

Prefer a local structured event log and bounded counters. Consider OpenTelemetry (S41) only after a redaction and overhead comparison. Operations and rights leads must approve sinks, retention, access and alert thresholds.

| Signal and unit | Trigger to define or enforce | Response |
| --- | --- | --- |
| Admission counts by reason, actual bytes, cell count and worker peak | First cap breach or unexplained coverage drop | Terminate unsafe job, inspect bounded counters |
| Queue depth, oldest age in seconds, unanswered fraction and active minutes | Signed age or workload limit | Backpressure, age-prioritize, suspend new work |
| Candidate omission, calibration gap, coverage and wrong accepts by permitted stratum | Unsupported domain, signed drift alarm or silent error | Disable automatic decisions, send to review |
| Authorization denial, epoch mismatch and commit retry count | Unexpected success or retry budget exhausted | Fence affected action and reconcile operation |
| Digest failures, sequence gaps, oldest pending event and uncertain receipts | Any integrity failure or unknown effect | Close serving or delivery, verify inventory |
| Restore age, recovery seconds, witness lag and lost versions | Missing witness or agreed objectives exceeded | Remain closed, escalate to incident owner |

Use opaque request and operation IDs in restricted traces, bounded labels in metrics and accountable identity only in protected audit. Exclude cells, prompts, identities, paths, tokens, payloads, truth and tenant-specific metric labels. Exercise errors and sink outages with fixture markers. Restricted marker count must be zero. A failed telemetry export cannot bypass the durable audit requirement.

Budget the number of metric series, events per job, retention and bytes per sink before enabling instrumentation. Allow only bounded dimensions, never raw object or user labels. Assign operations to queue alarms, security to privacy canaries and the model reviewer to delayed truth. Zero restricted markers in all sinks is required. If ground truth is delayed, report its age and coverage. Missing labels cannot certify accuracy. Audit append failure blocks commitment. Optional telemetry failure must never remove audit obligations.
