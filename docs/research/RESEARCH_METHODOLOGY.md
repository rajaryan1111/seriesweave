# Comparison and inference design

**Desk draft** · Depends on [RESEARCH_OBJECTIVES.md](RESEARCH_OBJECTIVES.md) · Inspect dependence assumptions.

## Information available at decision time

Fit on earlier development groups, select on disjoint later groups and calibrate on separate later groups. Keep publishers, release components and future labels sealed. Prior-only features stop at their cutoff. Incoming mapping may see both schemas, prior values, contemporaneous metadata and verifiably prior mappings. Hide incoming observations, future notices, future crosswalks and answer-bearing rows. Unmask admissible snapshots for T3 only after mapping lock. Report cold versus recurrent use and an ID-masked diagnostic separately.

For matching features only, normalize text with Unicode NFKC, case folding and whitespace normalization, retaining raw punctuation and scales. Never use this lossy feature projection as the semantic identity or digest encoding in [the data contract](../technical/DATA_CONTRACTS.md). Use all compatible targets plus unmatched, flag unknowns for review. For separate future costly reranking compare a common B2 top ten plus exact IDs, including all retrieval misses in the denominator. Audit full-set recall first. Never credit a scorer for a different pool.

## B0–B8 reference ladder

Historical D1-R alternatives remain identifiable here. R2 in [EXPERIMENT_PROTOCOL.md](EXPERIMENT_PROTOCOL.md) governs the actual proposed roster, seeds, cutoff budget and decisions. B5–B8 are outside R2. Direct SQL/feed, the authored template and the deterministic cascade join B0–B3 as required controls.

| Arm | Proposed configuration | Control or failure to expose |
| --- | --- | --- |
| B0 | Unique exact stable code with grain, compatible unit and definition | Abstain on reuse, report ID availability |
| B1 | Exact normalized full path, population, typed basis and documented conversions | No learned dictionary |
| B2 | Equal mean token Jaccard and character trigram cosine. Header only versus header plus definition, cutoffs .70, .85, .95 | Missing features flagged. No incoming values |
| B3 | Valentine 1.1.1 Coma schema only, use_instances false, use_schema true, max_n 0, delta .15 or .30, threshold 0, B2 acceptance grid | Verify exact implementation, offline resources and parity before eligibility |
| B4 | Train-only character TF-IDF 3–5 grams, absolute difference, product and compatibility indicators. L2 logistic C = 1 in R2, intercept, max 1000 iterations | Fit from scratch. Test ID and publisher shortcuts |
| B5 | Histogram gradient boosting on numeric similarities, basis, drift and missingness. Log loss, depth 2 or 3, 50 or 100 iterations, rate .05, minimum leaf 10, early stopping off | Compare B4 and inspect memorization |
| B6 | Verified frozen S44 revision, 128-token cap, normalized mean pooling, cosine with B4 non-text features and same regularization grid | Conditional on rights, transfer and peak memory |
| B7 | Conditional cross-encoder from same snapshot. Train final block and head only, BCE, two epochs, batch four, AdamW .00001 or .00002. One reviewed hard and one random verified negative per positive if available | Compare frozen head and B6 on identical lists. Log truncation |
| B8 | Optional local cited extraction diagnostic only. Future signed snapshot and prompt, one call per block, temperature zero if supported, no tools | Ineligible in RP1 and R2. No selection credit |

**Independent B4 fit.** Use only rights-cleared earlier development groups with human-supported pairs. Keep weak labels and inspected IDs out of the primary supervision mechanism. Use reviewed compatible positives and reviewed hard and ordinary negatives. Unknowns never serve as negatives. Fit vocabulary, IDF, missingness encodings and logistic coefficients from scratch. Record candidate universe, class priors, sampling weights, intercept, objective convention, software, convergence and group membership. Failure to converge or inadequate positive or negative support leaves the arm unqualified. Tune thresholds only on separate development groups. Keep group-disjoint out-of-fit predictions for set calibration. No new hyperparameter or replacement control after lock.

For deterministic routes validate feed completeness, pre-cutoff onboarding, typed ID reuse conflicts, template build time and D1-R matcher parity against an independently reviewed sample. Keep failed and unavailable routes visible. Predeclare absence of a genuinely unsupported source channel, with its abstention still charged. A missing required adapter cannot be relabeled unsupported. Apply the same decision-time information contract and human budget, split candidate recall from ranking. The matched B2 comparison uses the full R2 pool. Top-ten reranking and representation work are separate research.

Use the same vetoes, assignment and canonical question order in score attribution. Run the common rank diagnostic without calibrated probabilities or method-specific thresholds. Do not mix this result with the policy gain. Separate local versus global assignment, fixed versus adaptive questions, ID, definition, unit features, history, calibration and metadata ablations. Retain safety vetoes even when removing features. Compare stronger learners against the best eligible B0–B5. Rehearse active acquisition on development only against random, least confidence, margin and fixed disagreement controls. Rank estimated avoided loss per minute, keep a random audit and measure verified labels per hour. Never query evaluation labels for fitting. Counterbalance human order across independent readers without showing the same case twice. A fixed answer bank measures scripted decisions only.

## E2-R confirmation design

For one prespecified candidate and development-selected comparator define publisher effect as mean paired difference within publisher and primary estimate as the equal-weight mean across independent publishers. Freeze practical margin, error rates, desired power, attrition, components and variance assumptions before access. Estimate variance from lawful development or pilot evidence. Simulate coverage and power under nested dependence before confirming design. With adequate independent support resample publishers then sampled release components within each selected publisher, retaining pairs, 10,000 draws and percentile limits. Report leave-one-publisher-out sensitivity. Shared adaptive budgets require a full policy rerun or independent component budgets. Withhold intervals if unsupported. Apply Holm step-down at .05 across T1, T3, T4 and T5 prespecified contrasts, comparing ordered p-values to .05 divided by remaining hypotheses until first failure.

For independent differences in {−1,0,1} with mean δ and discordance q, variance = q−δ². Rough independent count ≈ (1.96√q + .842√(q−δ²))²/δ², about 351 at q=.20 and δ=4/60. Equal clusters of size m and correlation ρ inflate variance by 1+(m−1)ρ. At m=10 and ρ=.1, 60/1.9 ≈ 31.6 effective observations. Neither approximation sizes a nested publisher study. Two publishers yield descriptive effects only.

## Decision policy and saturation

Keep raw rule scores outside probability-based actions. For B0–B3 require exact uniqueness or the locked cutoffs, then refer unresolved cases to the common queue. For the fitted score comparison evaluate the final chosen set after assignment, using only development evidence to set any review policy. Stop the queue at either approved cap, log one answer per shared issue and charge every affected decision to its original block. Recovered v1 specifies fixed development error rates by rule class for its question control. Keep that historical variant separate from the R2 scoring rule. Do not use evaluation answers to retrain.

For a future benchmark edition audit rank ties, assignment changes, common candidate support and exclusions before pairing. Report results on the whole frame and the residual subset separately. Distinguish real operational identifiers from label-generating shortcuts. If either evidence view or reviewer assistance differs between arms, withhold score attribution.
