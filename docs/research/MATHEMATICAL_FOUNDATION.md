# Compatibility, selection and time

**Desk draft** · Depends on [RESEARCH_OBJECTIVES.md](RESEARCH_OBJECTIVES.md) · Verify timing and units.

## Typed equivalence

Let each versioned fact carry its concept and interval from [DATA_DICTIONARY.md](DATA_DICTIONARY.md). Compare at a common grain. A documented conversion is x′ = ax + b on its stated domain with source, dimension, precision and rounding mode. Thousands to base units uses a = 1000, b = 0. A rate moving from 2% to 3% changes by one percentage point and 50% relatively. Relative change at zero is undefined. Never infer a multiplier from a close product. Changed definition, adjustment, population, base or denominator requires explicit bridge evidence.

## Representation and loss

Represent each cell by coordinates, typed raw state, span, style cues and inert formula tokens. Build a containment tree for headers and link notes to the smallest supported region. Preserve merged extent and ambiguous parents. Compare visible IDs, path tokens, character grams, definitions, compatibility, missingness and only permissible prior history. Empty evidence has a missing flag. Jaccard is intersection size over union size. Cosine is the dot product divided by both norms. Empty union or zero norm supplies no similarity evidence.

For reviewed pair i let pᵢ = sigmoid(wᵀxᵢ + b) and yᵢ indicate a supported edge. Minimize the sum of aᵢ[−yᵢ log pᵢ − (1−yᵢ) log(1−pᵢ)] plus λ‖w‖². For fixed nonnegative weights the gradient in w is Σ aᵢ(pᵢ−yᵢ)xᵢ + 2λw. The intercept has no penalty. Record solver scaling and convergence, verify gradients numerically on development fixtures and recalibrate after sampling negatives. Edge probability cannot stand in for set correctness.

A separate conditional Siamese experiment can map frozen 384-vectors through a shared 384×64 projection, normalize and minimize −log(exp(s⁺/τ)/Σⱼ exp(sⱼ/τ)) with cosine similarity, one verified positive in the denominator and verified negatives. Proposed τ = .1. Remove aliases and audit drift. Batch cost scales as O(b·384·64 + b²·64). Compare frozen cosine and a projection without hard negatives. This variant has no primary R2 credit.

## Assignment and action

For admissible edges maximize Σ uᵢⱼ zᵢⱼ over binary choices with row and column sums ≤1 in truly one-to-one components. Use explicit unmatched dummies with baseline utility zero. One proposed relative utility is expected missed loss avoided minus expected wrong loss. Rules use a separately fixed monotone score above their cutoff. Compare score types with the same solver and no post-test tuning. Forbid conflicts, send unknowns and substantive ties to review. Do not force uniqueness for legitimate duplicates.

For n sources, m targets and d features, dense scoring costs O(nmd). A padded assignment can require O((n+m)³) time and O((n+m)²) space. Generate evidence-backed split and merge hyperedges only. Maximize group utilities subject to nonoverlapping member use within exclusive components. Require an exhaustive crosswalk, overlap policy and conservation at declared precision only for disjoint additive partitions. Cap enumeration prospectively and defer on exhaustion. Nonadditive aggregates cannot be summed by default.

For calibrated post-assignment set correctness p compare accept loss (1−p)C_wrong, rejection opportunity loss pC_miss and query loss time cost plus expected residual loss. These binary losses assume rejecting the proposed set, with competing sets handled explicitly at review. A proposal at .95 with costs 100 and 10 and a two-minute question at one unit per minute plus one residual unit gives 5, 9.5 and 3. Clarify only if affordable and permitted. Ratify losses and account for human mistakes. Unknown harms and unqualified scores preclude automatic acceptance.

## Two histories and a graph

At valid instant v and accepted sequence s require v₀ ≤ v < v₁ and s₀ ≤ s < s₁, with open ends allowed. Derive end sequence from the next authorized selection for the same canonical key. A July announcement about May, received in August and accepted in September, cannot enter an August accepted view. Publisher history uses separately evidenced supersession. Present best uses the latest authorized selection, never raw arrival order.

For event seeds traverse directed versioned edges with a visited set in O(vertices + edges). Condense strongly connected components for scheduling, defer cycles without verified semantics and flag unresolved dynamic references. Edges may be explicit, observed, inferred or unknown. Outcomes may be changed, unchanged at stated precision or unknown. Publisher assertion, independent comparison and isolated replay are different proof classes. In x+y, changes +1 and −1 cancel. Reachability alone cannot prove numeric change.

Only isolate a computational effect by changing the designated source versions with transform, environment and all other inputs fixed under a reviewed reconstruction. Never execute workbook formulas. Unknown consumers remain outside the claim. See [IMPACT_AND_ADMISSION.md](../../research/continuation-2026-12-16/IMPACT_AND_ADMISSION.md).

## R2 decision unit and frozen arithmetic

Use the full fact key from [BACKEND-SCHEMA.md](../canonical/BACKEND-SCHEMA.md). Unknown publication instants and overlapping precision intervals form a partial order. Do not break issuer ties using receipt order. Canonical decimal equality, displayed precision and byte equality answer different questions. Compare exactly at the signed comparator precision, retaining original measurement metadata.

For a proposed set S after assignment define Y(S) = 1 only for the exact compatible set and required provenance. Fit a separate regularized set logit from grouped out-of-fit examples, then a sigmoid of affine logit on an untouched calibration partition. Candidate features include minimum edge score, best-to-runner-up gap, set size and conflict or missing flags. Never multiply edge probabilities. Empty and unmatched require their own labels. Suppress a probability if class support or transport is unqualified.

For the matched R2 policy assign each legal set utility equal to its minimum member score minus the locked arm cutoff, with unmatched utility zero. Use only positive proposals. For the separate score-only diagnostic keep just each block’s unique admissible highest-scoring set at weight one with unmatched utility zero. A tie for first, absent admissible set or disagreement between equally good feasible solutions holds the affected block. Apply the same exclusivity and veto constraints in both arms. Never substitute a second choice in that diagnostic. A full-rank utility analysis would be secondary and cannot replace this gate. For evidenced group alternatives use the minimum member score and enforce the whole crosswalk. Raw score, calibrated correctness and review loss remain separate. Require the finite limits in [DATA_CONTRACTS.md](../technical/DATA_CONTRACTS.md). No greedy substitute for a timed-out solver.
