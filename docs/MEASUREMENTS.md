# Engineering measurements · private M3 run

Apple M3 arm64, 8 GiB, macOS 26.7.3, Python 3.15.2, SQLite 3.54.1. No additional packages. See [method and reproduction](MVP.md). All 30 fresh and 30 warmed observations per workload completed. The expected rejection workload is listed separately. Values in each column are median / nearest-rank p95 / maximum wall milliseconds. Fresh means first pass in a new batch process, with imports and interpreter launch outside each timer. Caches are uncontrolled. Process CPU timings in the local evidence exclude child CPU. Results cover these shapes only.

| Workload | Fresh ms | Warm ms |
| --- | --- | --- |
| `asof_100` | 0.00375 / 0.00458 / 0.00462 | 0.00250 / 0.00267 / 0.00271 |
| `asof_1000` | 0.01296 / 0.01771 / 0.01783 | 0.01271 / 0.01604 / 0.01650 |
| `asof_2` | 0.00342 / 0.00471 / 0.00492 | 0.00256 / 0.00300 / 0.00304 |
| `assign_10` | 7.16504 / 7.32542 / 7.42608 | 7.10096 / 7.48979 / 8.75600 |
| `assign_2` | 0.03844 / 0.04888 / 0.05063 | 0.03719 / 0.04263 / 0.04362 |
| `assign_6` | 0.21908 / 0.23400 / 0.25329 | 0.22921 / 0.23850 / 0.25033 |
| `commit_1` | 0.43856 / 0.65271 / 0.68700 | 0.43810 / 0.49142 / 0.57858 |
| `decode_10` | 0.05727 / 0.06171 / 0.06217 | 0.05235 / 0.06121 / 0.06871 |
| `decode_1000` | 4.30969 / 4.48062 / 4.59067 | 4.18560 / 4.40025 / 4.41196 |
| `decode_10000` | 42.26654 / 43.29817 / 44.46808 | 42.29377 / 43.07367 / 45.04933 |
| `deny_10001` | 0.17956 / 0.21192 / 0.22671 | 0.17708 / 0.18438 / 0.19700 |
| `impact_100` | 0.34531 / 0.36917 / 0.44558 | 0.34504 / 0.37917 / 0.37925 |
| `impact_1000` | 2.99406 / 3.19617 / 3.26442 | 3.11329 / 3.21342 / 4.76504 |
| `impact_2` | 0.09513 / 0.10692 / 0.11500 | 0.07708 / 0.09408 / 0.10217 |
| `infer_30` | 2.04021 / 2.19396 / 2.23883 | 1.96875 / 2.08746 / 2.15037 |
| `restore_1` | 0.77731 / 0.99258 / 1.09712 | 0.78340 / 0.92388 / 1.04542 |
| `train_360` | 31.14733 / 32.21808 / 32.74775 | 31.30600 / 31.64646 / 32.13946 |
| `walkthrough` | 142.85381 / 150.52858 / 166.69800 | 144.00123 / 149.71238 / 168.39617 |

Decoding uses 10, 1,000 and 10,000 rows of ten columns. The five-column planning probe is incompatible with the registered schema. A further line above 10,000 data rows must be denied before parsing. Assignment uses dense square integer weights with a unique optimum. The history timing selects the one edition among notices at the stated sequence length. Impact rebuilds a sum chain of the given size. The storage cases time one approved commit and restoring one committed edition, excluding the backup. Fit covers 360 edges, inference one 6 × 5 group. The integrated scenario includes three worker launches, a held tie, an interrupted write and restoration.

A separate 30-launch CLI sample includes interpreter startup, JSON rendering and process monitoring overhead. Median 222.00 ms, p95 247.27 ms, max 251.35 ms. One output hash. Largest sampled sum of resident bytes across the CLI and children 52,477,952 (50.05 MiB). Sampled scratch maximum 213,800 bytes. Sampling may miss brief peaks and double-count shared pages. The batch maximum individual self RSS was 38,535,168 bytes. One live SQLite store occupied 53,248 bytes. Three stores after restore occupied 159,744 bytes. Free volume started at 59.99 GiB. Host free memory reading 38% at start and end. Swap used went from 4858.25 to 4842.25 MiB. No observed stop. These are bounded observations, with no OS containment or sustained-load assurance.

## Synthetic comparison

48 source decisions across eight engineering groups, 40 matchable, eight absent, zero unknown truth and zero questions. All 240 target pairs available, no candidate pruning. Each route uses the same eligibility and optimizer. The validation winner was strong. Fixed active demo policy stays cascade at 7000. The evaluation cascade below uses its validation cutoff. Rank diagnostics are threshold-free. ID and description removal are inference-only ablations of the learned route. Undefined fractions appear as an em dash.

| Route | Cutoff bp | Correct | Wrong | Holds | Precision | Recall | Coverage | Risk | Absent errors |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| cascade | 8500 | 6 | 0 | 42 | 100.0% | 15.0% | 12.5% | 0.0% | 0 |
| combined | 7000 | 11 | 2 | 35 | 84.6% | 27.5% | 27.1% | 15.4% | 2 |
| direct | 9500 | 0 | 0 | 48 | — | 0.0% | 0.0% | — | 0 |
| id | 9500 | 2 | 0 | 46 | 100.0% | 5.0% | 4.2% | 0.0% | 0 |
| learned | 7000 | 0 | 0 | 48 | — | 0.0% | 0.0% | — | 0 |
| lexical | 8500 | 4 | 0 | 44 | 100.0% | 10.0% | 8.3% | 0.0% | 0 |
| no_desc | 7000 | 0 | 0 | 48 | — | 0.0% | 0.0% | — | 0 |
| no_id | 7000 | 0 | 0 | 48 | — | 0.0% | 0.0% | — | 0 |
| path | 9500 | 0 | 0 | 48 | — | 0.0% | 0.0% | — | 0 |
| rank_combined | — | 21 | 2 | 25 | 91.3% | 52.5% | 47.9% | 8.7% | 1 |
| rank_learned | — | 20 | 2 | 26 | 90.9% | 50.0% | 45.8% | 9.1% | 1 |
| rank_lexical | — | 14 | 2 | 32 | 87.5% | 35.0% | 33.3% | 12.5% | 1 |
| strong | 7000 | 19 | 2 | 27 | 90.5% | 47.5% | 43.8% | 9.5% | 2 |
| template | 9500 | 0 | 0 | 48 | — | 0.0% | 0.0% | — | 0 |

The learned route made four correct validation assignments without an error at 7000 bp. Its largest later edge score was 6928. No assignment crossed the frozen cutoff. Removing evidence at inference cannot explain a gain when neither ablation acts. Rank-only performance trails the combined lexical control by one correct assignment at equal error count. The validation winner's two false assignments were both absent counterparts. No rating of calibration, independence, publication safety or real-world precision follows. The rejection stands. The default demo uses a known template and does not promote a challenger.
