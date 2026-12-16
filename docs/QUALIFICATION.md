# Advanced engineering qualification

## Model verdict

**Retain the deterministic cascade.** E6 and F3 remain separate rejected challenges. The first was reproduced before new work. See [prospective rules and failure analysis](F3.md). Each design is a finite exercise on authored material, with no independent or scientific validation.

48 new groups ordered by month, 20 fit, eight calibration, eight policy selection, twelve final. In each, six source fields compete for five targets. One source is absent. All five candidates were available to every source, so retrieval recall was 60/60. No unknown truth, interactions with a human or veto bypasses. Distinct producer, entity, period and permutation IDs, with deliberately shared vocabulary, templates at the family level and canonical targets. The artificial family cannot establish performance on naturally arising ambiguity. Dates, raw keys and truth are excluded from the feature vector. Key and template controls have little opportunity here because the synthetic keys are different and lack E/W shorthand.

Pointwise training used 600 edges with 100 positives. Pairwise training used 400 within-source positive-minus-negative differences and their 400 opposites. It provides ranking pressure but lacks examples of a source with no correct option. Each fit uses seven features with fixed unit ranges and the L2 logistic Newton solver. A bisection root checked a two-magnitude analytic case. No gradient boosting or neural experiment followed. A fresh test design would be needed to justify another attempt.

Policy validation chose pointwise logistic and deterministic cascade. Reported fractions are over 72 later source decisions, 60 possible matches and 12 absent sources. The false-ready proxy counts wrong recommendations over all 72. No external effect occurred. Rank is correct count in the threshold-free collision diagnostic. No conditional precision or selective risk exists without an accepted prediction.

| Route | Cut bp | Correct | Wrong | Held | Precision | Recall | F1 | Coverage | Risk | Proxy | Rank |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| cascade | 7000 | 41 | 0 | 31 | 100.0% | 68.3% | 81.2% | 56.9% | 0.0% | 0.0% | 32 |
| combined | 9500 | 10 | 0 | 62 | 100.0% | 16.7% | 28.6% | 13.9% | 0.0% | 0.0% | 29 |
| direct | 9500 | 0 | 0 | 72 | — | 0.0% | 0.0% | 0.0% | — | 0.0% | 0 |
| id | 9500 | 9 | 0 | 63 | 100.0% | 15.0% | 26.1% | 12.5% | 0.0% | 0.0% | 9 |
| interaction | 9500 | 20 | 4 | 48 | 83.3% | 33.3% | 47.6% | 33.3% | 16.7% | 5.6% | 31 |
| lexical | 7000 | 36 | 0 | 36 | 100.0% | 60.0% | 75.0% | 50.0% | 0.0% | 0.0% | 26 |
| no_desc | 7000 | 9 | 0 | 63 | 100.0% | 15.0% | 26.1% | 12.5% | 0.0% | 0.0% | 32 |
| no_id | 7000 | 0 | 0 | 72 | — | 0.0% | 0.0% | 0.0% | — | 0.0% | 30 |
| pair | 9500 | 41 | 7 | 24 | 85.4% | 68.3% | 75.9% | 66.7% | 14.6% | 9.7% | 37 |
| path | 9500 | 0 | 0 | 72 | — | 0.0% | 0.0% | 0.0% | — | 0.0% | 0 |
| point | 7000 | 7 | 0 | 65 | 100.0% | 11.7% | 20.9% | 9.7% | 0.0% | 0.0% | 35 |
| strong | 7000 | 40 | 4 | 28 | 90.9% | 66.7% | 76.9% | 61.1% | 9.1% | 5.6% | 32 |
| template | 9500 | 0 | 0 | 72 | — | 0.0% | 0.0% | 0.0% | — | 0.0% | 0 |
| weighted | 8500 | 19 | 0 | 53 | 100.0% | 31.7% | 48.1% | 26.4% | 0.0% | 0.0% | 35 |

Removing IDs eliminated the seven selected matches. Removing descriptions increased correct acceptances to nine. The preselected model trailed cascade by 34 correct assignments and tied weighted lexical ranking at 35. The pairwise alternative ranked 37 correctly but issued seven incorrect recommendations at its chosen policy. It cannot replace the preselected challenger after test access. No learning gain is established. The ablations describe dependence on available evidence, not a causal estimate of field value.

## Pair-score calibration

Five equal bins, fitted only on the calibration block. The smoothed frequency is (positives + 1) / (count + 2). Edge Brier is the mean squared distance to the binary label. ECE weights the absolute difference between within-bin mean score and hit rate by bin size. Smaller is better. These are edge-level diagnostics. Assignment confidence is distinct. The Model lab plots the reliability diagram. The ledger includes the risk and coverage at all three thresholds.

| Route | Raw Brier | Adjusted Brier | Raw ECE | Adjusted ECE |
| --- | ---: | ---: | ---: | ---: |
| cascade | 0.22744 | 0.05151 | 0.40191 | 0.05143 |
| combined | 0.33813 | 0.11019 | 0.44835 | 0.01110 |
| direct | 0.16667 | 0.13890 | 0.16667 | 0.00275 |
| id | 0.14167 | 0.12135 | 0.14167 | 0.01003 |
| interaction | 0.23896 | 0.10312 | 0.31503 | 0.02275 |
| lexical | 0.23162 | 0.06387 | 0.39722 | 0.05284 |
| no_desc | 0.08525 | 0.05352 | 0.14366 | 0.05444 |
| no_id | 0.09807 | 0.06833 | 0.07968 | 0.04845 |
| pair | 0.80687 | 0.13890 | 0.81717 | 0.00275 |
| path | 0.16667 | 0.13890 | 0.16667 | 0.00275 |
| point | 0.08426 | 0.05692 | 0.08939 | 0.06173 |
| strong | 0.28956 | 0.10742 | 0.41809 | 0.00941 |
| template | 0.16667 | 0.13890 | 0.16667 | 0.00275 |
| weighted | 0.21318 | 0.10006 | 0.30988 | 0.02090 |

The activation gate failed on count gain, ranking, coverage and adjusted Brier. Zero observed errors at 7/72 coverage does not imply safe automation. The signed-off product path never executes learned weights. Rejected E6, pointwise and pairwise routes are denylisted through a positive control allowlist. Rebuilding the exact JSON requires the frozen plan and report. The integrity anchor lives in trusted source. The UI displays a simulation of switching to the ID control, refusing the pointwise route and restoring cascade. This is a local demonstration, without a deployment registry.

## M3 measurements

Apple M3, 8 GiB, macOS 26.7.3, arm64. F7 measured native Python 3.15.3 and SQLite 3.55.0. For each operation the columns give median / nearest-rank p95 / maximum wall milliseconds across 30 separate interpreter batches and 30 warmed batches after priming. Imports, process launch and input generation outside the timer are excluded. Host caches remain uncontrolled. Each phase ran serially. Raw process CPU and wall samples are in the private evidence. The benchmark in the UI measures a separate warmed invocation.

| Workload | First batch pass, ms | Warm, ms |
| --- | ---: | ---: |
| read_transit | 0.2472 / 0.2950 / 0.3050 | 0.1289 / 0.1714 / 0.2236 |
| review_transit | 1.0878 / 1.2301 / 1.3132 | 0.9766 / 1.1180 / 1.5050 |
| read_grid | 0.3104 / 0.3546 / 0.3614 | 0.2401 / 0.2643 / 0.2673 |
| review_grid | 1.6754 / 1.8458 / 1.9944 | 1.6594 / 1.9016 / 2.4033 |
| solve_10 | 0.1116 / 0.1230 / 0.2858 | 0.1152 / 0.1375 / 0.1597 |
| solve_50 | 3.6128 / 4.0419 / 4.8229 | 1.9292 / 2.4087 / 3.2283 |
| solve_200 | 31.6393 / 33.3444 / 33.8845 | 31.5359 / 34.7470 / 54.0511 |
| commit_1 | 1.6148 / 1.7624 / 1.8738 | 1.5785 / 1.9101 / 2.0452 |
| commit_2 | 2.4721 / 2.9435 / 3.1578 | 2.5234 / 2.9684 / 3.1140 |
| commit_3 | 3.5021 / 3.7018 / 3.7838 | 3.4789 / 5.3123 / 5.4088 |
| commit_4 | 4.4761 / 4.7559 / 5.0207 | 4.5527 / 5.6534 / 7.6196 |
| commit_5 | 5.5265 / 5.8467 / 6.0903 | 5.6533 / 6.1741 / 6.2720 |
| log_5 | 5.1308 / 5.4327 / 5.4557 | 5.1265 / 5.4875 / 5.7913 |
| restore_5 | 20.5799 / 22.4907 / 22.5242 | 20.8534 / 23.3313 / 23.4156 |
| fit_both | 49.1462 / 51.3607 / 56.6153 | 49.6013 / 62.8256 / 161.1288 |
| score_30 | 0.4813 / 0.5205 / 0.5510 | 0.4732 / 0.5163 / 2.6593 |

Read includes generating and verifying one 24-record pinned release. Review includes version mapping and graph recomputation. The five SQLite writes approve four mappings then the edition. Restore includes the disposable backup, rolled-back interruption and verified second copy. Both models were fitted together. Scoring covers 30 pairs including feature extraction, excluding optimization. The largest measured individual batch RSS was 43.11 MiB. Largest five-event database was 16,384 bytes. The complete monitored qualification job reached 66.27 MiB sampled group RSS with no observed swap growth. A separate monitored Playwright run reached 812.34 MiB sampled tree RSS. RSS can double-count shared pages and sampling can miss peaks. No end-to-end production guarantee.

## Solver comparison

Thirty warmed repetitions per workload in F4. Dense diagonal-dominant matrices have 900 on the diagonal and 300 elsewhere. Sparse trials contain only the diagonal and factor into isolated pairs. The original subset oracle was run only inside its ten-field limit. Fully tied 200 × 200 support was separately tested for correctness. Matrix shapes matter. These are not worst-case execution bounds.

| Shape | Median ms | p95 ms | Maximum ms |
| --- | ---: | ---: | ---: |
| mask6 | 0.2103 | 0.2292 | 0.2361 |
| dense6 | 0.0378 | 0.0407 | 0.0455 |
| sparse6 | 0.0239 | 0.0245 | 0.0248 |
| mask10 | 7.4225 | 7.5380 | 7.6129 |
| dense10 | 0.0852 | 0.0909 | 0.0965 |
| sparse10 | 0.0377 | 0.0430 | 0.0431 |
| dense50 | 1.7853 | 1.8400 | 1.8610 |
| sparse50 | 0.1854 | 0.1867 | 0.1869 |
| dense100 | 7.3252 | 7.4877 | 8.6225 |
| sparse100 | 0.3760 | 0.4081 | 0.4536 |
| dense200 | 30.5501 | 33.1079 | 42.1009 |
| sparse200 | 0.7692 | 0.8307 | 0.9375 |

Run the commands in [the workbench guide](WORKBENCH.md#reproduction) and `python3 -I -B -S tests/reproduce.py` to regenerate the evidence digests. The original E6 protocol, weights and results were preserved. Input and truth were jointly pinned before scoring. The separate per-block input and target digests in the replay output are retrospective cross-checks. All evaluation cases are now exposed. No old policy may be retuned against them.
