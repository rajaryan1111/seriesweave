# Scientific scoring contract

**Provisional** · Depends on [EXPERIMENT_PROTOCOL.md](EXPERIMENT_PROTOCOL.md) · Reconcile denominators.

Freeze denominators, positive labels, ties, unknown policy and interventions before access. Compare a complete scoring ledger with an independent calculation. The science lead must approve these definitions or record amendments against [EXPERIMENT_PROTOCOL.md](EXPERIMENT_PROTOCOL.md). Undefined ratios remain undefined.

- **T1 and T3** use exact spans and per-axis event labels respectively. Report TP, FP, FN, precision, recall, F1 = 2TP/(2TP+FP+FN), support, confusion and unsupported classes. Show the averaging set. Separate assisted notice reading from prediction.
- **T2** let Y = 1 only for an accepted, exactly correct nonempty set with correct tuple and provenance. Count one per block. Report correct no-match separately. For each publisher sum Y_candidate − Y_control. Report wins, losses, ties, all eligible, unknown, retrieval hit and all-required-link recall, precision among accepts, recall among true matchable sets and coverage among eligible. Show pessimistic unknown-accept sensitivity. Give PR and ROC areas with prevalence and interpolation rule where both classes exist.
- **T4** log charged questions including unanswered, active seconds, pauses, answers, revisions, stage coverage, wrong accepts and silent errors. Count an incorrect ready mapping, unit, version, output or scope even if caught later. Check missing required outputs. Report erroneous releases over distinct independently audited staged releases and affected facts and cells separately.
- **T5** fix the signed output universe before prediction. For each proof track report TP, FP, TN, FN and abstentions on known truth. Precision uses predicted positives with known truth. Recall divides TP by all known positives including abstained positives. Report unknown fraction, unsupported predictions and coverage. Compare all-reachable and no-change rules. Unknown edges cannot certify absence.
- **T6** compare each cutoff with an independent sorted full rebuild. Require version IDs, typed values, units, evidence references, transformation version and canonical digest equality. Exclude volatile run fields. Enumerate late, duplicate, conflicting, reversed, interrupted and compensating schedules.

## D9-R

For R2 use B4 only as the learned challenger. After assignment, fit the whole-set logit on grouped out-of-fit predictions and its affine sigmoid calibration on a separate grouped development partition. Compare identity and calibration on held-out groups with no overlap in fitting. A later temperature sensitivity using T > 0 and sigmoid(z/T) requires a defined set logit and a separate analysis lock. Identity fallback remains unqualified and review-only. Freeze probabilities before questions. On resolved proposals including subsequent abstentions report Brier mean (p−y)², ten equal-width left-closed bins with 1 included in the last, support, mean probability, empirical accuracy and count-weighted absolute gap. No Brier for raw rule scores.

At thresholds 0, .50, .70, .80, .90, .95, .99 and 1 retain vetoes and report automatic coverage and wrong automatic accepts divided by automatic accepts. Separate assisted results, unsupported predictions and unknowns. Compare publisher, time, adjustment, template and missingness strata. A domain classifier may flag shift. Require recalibration evidence or revert to review.

## Uncertainty checks

For d independent discordances with w wins under symmetry use min(1, 2 Pr[Binomial(d,.5) ≤ min(w,d−w)]). Four wins and zero losses yield .125. Two publisher signs yield a minimum two-sided .5. Shared releases, templates, reviewers and adaptive budgets defeat independent mapping tests. Do not substitute an effective sample size. At zero failures in n independent releases the one-sided 95% upper risk bound is 1−.05^(1/n). Sixty independent releases would give about 4.87%. Blocks cannot substitute for releases. Use exact binomial bounds for nonzero independent events and allocate error across simultaneous claims.

## Complete accounting for SW-P0-R2

For each producer retain the original 30 positions in the private scoring ledger even when blocked. Release no case-level information without separate clearance. Cross-tabulate truth (matchable, true no-counterpart, unresolved) and action (accepted nonempty, explicit no-match, hold, unavailable), then classify correctness and required scope. Count retrieval misses in their original rows. Retain failures in staging, including outputs omitted from the signed inventory. A true no-match is an explicit correct rejection and earns no positive mapping point. Report assisted and unassisted ledgers independently.

For complete truth paired wins + losses + ties equal enrollment. For incomplete truth add unresolved to that equality, report conservative bounds under [EXPERIMENT_PROTOCOL.md](EXPERIMENT_PROTOCOL.md) and withhold a complete verdict. Never report perfect precision for zero accepts. Confidence is a separate forecast after assignment. Add log loss, bin support, sensitivity to prevalence and uncertainty where identifiable. In P0 all accepts are simulated, not deployed automatic decisions. Do not infer actual time saved from the answer bank.
