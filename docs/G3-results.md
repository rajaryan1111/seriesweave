# Linear residual gate · rejected

Frozen policy SHA-256 714435c59d13fc1c4963c2f54248389404529f8b2b87b6b9af469cfd13b9ef1f. Neural policy a8386c27db3b1087961583a331c72f3ddee0c26cc953e9487cec11aa21dd53de was also fixed before inspecting any final scores. Hashing detects drift in these private self-checks. It does not establish independent custody.

56 positives among 256 compatible supervised pairs. 96 later decisions, 80 matchable, full candidate recall. All methods lock the 24 correct cascade commitments. Each entry below includes those locks. Rank removes the operating cutoff. Shift shows the last 48. Brier and ECE measure smoothed residual edge frequencies.

|Arm|Cut bp|Correct / wrong / held|Rank correct / wrong|Shift correct / wrong|Brier|ECE|
|---|---:|---|---|---|---:|---:|
|Cascade|7000|24 / 0 / 72|—|12 / 0|—|—|
|Lexical max|9500|40 / 7 / 49|37 / 6|21 / 2|.14239|.01374|
|Maximum|9500|60 / 1 / 35|51 / 4|30 / 1|.07987|.00521|
|Balanced|7000|56 / 0 / 40|55 / 4|25 / 0|.07052|.03308|
|Conjunction|9500|54 / 0 / 42|55 / 4|24 / 0|.07728|.05421|
|Fit dictionary|9500|62 / 0 / 34|61 / 2|27 / 0|.06367|.04362|
|Linear|7000|62 / 0 / 34|57 / 2|27 / 0|.06259|.02878|

The linear candidate gained 38 safe selections against cascade alone, **zero** against lookup. Removing description evidence preserves 62 correct, removing frequency information leaves 24. Rank also trails lookup. The dictionary itself is supervised frequency evidence available to every arm. Its apparent benefit is conditional on shared fictional vocabulary. Shift drops the candidate from 35 to 27 correct per 48. Neither the dictionary nor the regression is authorized for serving. The modest improvement in edge Brier cannot establish safe action probabilities. Very short sampled runs can miss peak memory. See the repeated monitored workload in G7.
