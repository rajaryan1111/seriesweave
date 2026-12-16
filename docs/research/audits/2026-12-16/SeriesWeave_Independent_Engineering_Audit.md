# SeriesWeave — Independent Engineering & Scientific Audit

**Date:** 2026-12-16  
**Audience:** Raj Aryan (owner), Codex (documentation agent), prospective independent reviewers  
**Classification:** Private; review-only; not authorization to execute  
**Verdict:** **NOT READY** (for P0, application implementation, training, deployment or release). The blueprint is suitable for a bounded owner discussion and corrective documentation review only.  
**Reviewed repository:** `rajaryan1111/seriesweave`  
**Research checkpoint:** `bb4106c7d7899fba506bb6bffcdbffb22de6f0a1`  
**Documentation checkpoint:** `8ffef093dbcb659bb2bbfc5055865ae4f4e51546`  
**Comparison checkpoint:** AEGIS `03d39a404e9a2b674528649fa1293a8f1f993b1c`

> This report is an independent adversarial desk audit, not an implementation plan approval. No repository modification, PR comment, dependency installation, dataset enrollment, experiment, training, deployment or infrastructure provisioning was performed. All recommended thresholds, scope changes, budgets and technologies are proposals; only the owner and appropriate independent reviewers can approve them.

## 1. Executive verdict

SeriesWeave has a coherent potential niche: revision-aware reconciliation of statistical releases when identifiers, layouts, units, definitions and downstream dependencies are imperfect. The strongest contribution would be **a measured improvement in safe semantic reconciliation at equal human review cost, combined with reproducible temporal history and explicitly bounded downstream impact**. None of these performance claims has been demonstrated yet.

The documentation is unusually careful about negative results, data rights, uncertainty, and transactional publication. It does not promise arbitrary spreadsheet execution or autonomous publishing. Those are strengths worth preserving. However, the project currently risks becoming an enterprise governance platform before proving that the underlying analyst problem requires learning. Sixty evaluation blocks from two producers cannot prove population generalization, near-perfect safety or the business case. The independent staffing requirement is material, and the main disclosed ONS workbook is outside the proposed ingestion envelope.

**Recommendation:** retain SeriesWeave as the candidate flagship, not the current flagship. Reduce the first deliverable to a native, local, single-target, small-release reconciliation and replay experiment. Do not build the UI, distributed infrastructure, LLM assistant or full metadata platform before resolving the study and scope. AEGIS remains stronger as a demonstrated portfolio artifact today. A legitimate negative outcome should lead to narrowing, not engineering around a failed hypothesis.

### Evidence vocabulary

- **V — verified:** directly inspected GitHub metadata, pinned text, tree objects or a deterministic desk check performed in this audit.
- **R — reported:** a statement in the repository about earlier observations; the underlying experiment, workbook, private input or source was not independently reproduced here.
- **E — external:** independently located primary research or official documentation; abstract/documentation-level unless specified otherwise.
- **P — proposed:** recommendation, hypothesized failure mode, estimate, acceptance criterion or reviewer judgment; not demonstrated fact.
- **U — unresolved:** missing authority, evidence, independent staffing or access.

### 1.1 Repository and provenance integrity (V)

| Check | Result |
|---|---|
| Repository access | Private, accessible through authorized GitHub read interface |
| Research and docs branch heads | Exact match to the specified full SHAs |
| Default branch | `research/verified-foundation` |
| Comparison | Four commits ahead; zero behind; merge base is the requested research SHA |
| PR #1 | Open, draft, unmerged, 61 changed files, 1,509 insertions, zero deletions |
| Research preservation | All 18 research blobs in the original recursive tree have identical path/blob SHA in the documentation tree; both tree responses untruncated |
| Documentation map | 59 mapped entries, plus `PRE_IMPLEMENTATION_AUDIT.md` and `ENGINEERING_COVERAGE.md` |
| Security register | 36 threat rows; exact textual agreement of ID, control, future check and residual across the CSV and technical SECURITY table |
| Traceability | 72 requirement rows and 72 proposed test rows; all 72 observed evidence cells blank |
| Source/claim inventory | 45 original source rows, 99 supplementary source rows, 40 claims, 39 gaps |
| Data inventory | 25 artifact rows; all 25 marked `blind_eligible=NO` |
| Historical checklist | 80 PASS, 2 OPEN, 2 BLOCKED, 3 FAIL, independently counted from the CSV; 80/87 is historical desk coverage, not readiness |
| Runtime artifacts | Pinned tree has no application source, executable infrastructure or workflow files |
| Protection | Both branches reported unprotected; enforcement of other rulesets not verified |

Pinned references: [research tree](https://github.com/rajaryan1111/seriesweave/tree/bb4106c7d7899fba506bb6bffcdbffb22de6f0a1), [documentation tree](https://github.com/rajaryan1111/seriesweave/tree/8ffef093dbcb659bb2bbfc5055865ae4f4e51546), [comparison](https://github.com/rajaryan1111/seriesweave/compare/bb4106c7d7899fba506bb6bffcdbffb22de6f0a1...8ffef093dbcb659bb2bbfc5055865ae4f4e51546), [PR #1](https://github.com/rajaryan1111/seriesweave/pull/1).

**Coverage limitations:** all 61 additions were inventoried and reviewed against their mapped responsibilities; most contents were read in full, with selective extracts for the lengthy trace/risk tables and drafting audit. The 36 threats were read in full and cross-compared. The complete 144-source external corpus, every link and every trace relationship were not independently revalidated; source counts do not imply unique publications. The original six private PDF byte streams, four recovered local research documents, historical local commits, 25 original data artifacts, original redacted Gitleaks logs, local working tree and runtime environment were not independently rehashed or examined. A Library search for the exact recovered v1 filename did not recover the original. v1 assessment therefore uses the repository's recovered-protocol transcription and documented differences, not the original bytes. The 233 link checks, local rehashes, prior observations and scanner passes in the drafting audit remain reported results. No scientific or operational test was run. No comprehensive freedom-to-operate or legal review was conducted.

### 1.2 Readiness by dimension (judgment, not a scored benchmark)

| Dimension | Assessment |
|---|---|
| Research preservation | Verified for the pinned Git objects |
| Problem plausibility | Credible, recurring need not yet independently established |
| Novelty | Unproven; considerable prior-art overlap |
| Study design | Promising but blocked by amendments, eligibility, staffing and endpoint ambiguities |
| Data admission | Disclosed desk examples only; no blind evaluation data |
| Architecture | Plausible provisional design, over-scoped for first proof |
| Security | Extensive design controls; zero runtime evidence |
| M3 feasibility | Small native experiment plausible; measured resource fit unknown |
| Portfolio | Conceptual promise only; not a replacement for a working AEGIS |
| P0 execution authority | Absent |

## 2. Critical findings and severity register

Severity: **C** = blocker for affected activity/claim; **H** = substantial correctness, feasibility or security exposure; **M** = important but scope-dependent improvement; **L** = editorial/maintenance. Proposed fixes do not imply current exploitable vulnerabilities. Findings distinguish verified textual conflicts from future hazards.

| ID | Severity / evidence | Finding and consequence | Required correction / closure owner |
|---|---|---|---|
| F01 | C / V,U | No approved protocol; v1 and RP1 differ materially. No authenticated historical freeze. | Prospective signed revision and amendment ledger; owner + science lead + steward. |
| F02 | C / V | Zero blind-eligible data; all 25 artifact records disclosed. Prior ABS trade exposure conflicts with v1 holdout. | Fresh legally cleared frame; independent steward verifies group overlap and exposure before access. |
| F03 | C / V,U | Independent human roles named but not staffed; cannot manufacture independence with agent personas or local accounts. | Real availability, conflicts, permissions, time budgets, blind custody and signed reviewer assignments. |
| F04 | C / V,R | Core real ONS case reportedly contains 1,918,316 streamed cell elements, exceeding 500,000 cap. The safe product cannot ingest that raw workbook as currently specified. | Choose small release or authorized extract explicitly; measure exclusions. Separate future streaming study; never weaken caps silently. |
| F05 | C / V,U | No validated recurring maintainer need; direct series IDs, feeds or templates may solve task. | Product lead: permissioned recurring cases and fair timed existing-workflow comparison; stop AI premise if conventional routes suffice. |
| F06 | H / V | RP1 60 blocks nested in six components and two publishers. +4 cannot establish significance; repeated decisions not independent. | Exploratory-only interpretation, independent publisher-level confirmation and prospective power analysis. |
| F07 | H / V | Primary nonempty accept endpoint and no-match separately reported can reward over-acceptance or conceal unmatched failures unless safeguards are formalized. | Score full decision ledger, exact no-match and wrong ready outcomes, signed loss and coverage constraints. |
| F08 | H / V | Mandatory B0–B3 eligibility intersection may omit direct-feed and template routes from primary comparator. B2 lexical cutoff grid and B3 parity unresolved. | Explicit frozen direct/ID/template/lexical/Valentine suite; define identical evidence, data-dependent training access, failure counts and veto policy. |
| F09 | H / V | No defined fitted set logit/calibration pipeline; binary pair probabilities do not imply exact set confidence after assignment. | Define post-assignment features, disjoint grouped calibration, fallback and small-sample reporting. |
| F10 | H / V | B5-R large-pair eligibility, deterministic within-block first eligible group and natural-ambiguity screen may distort population. | Report flow and inclusion denominators; predefine target population/selection probabilities or expressly conditional claims. |
| F11 | H / V | V1's 4 review hours versus RP1 double-read staffing unrealistic without a measured time model. | Independent development rehearsal and explicit revised clock; do not silently relax labels or review quality. |
| F12 | C / V,U | Per-use source/weight rights and code license unresolved; model/benchmark release not licensed by metadata cards. | Item/action-level approvals with terms evidence; default deny; no public release or fresh restricted acquisition. |
| F13 | H / V | Immutable research manifest contains private locator/path metadata; historical research preservation does not equal safe public distribution. | Private only; classify metadata; future authorized redacted release tree and secret/privacy scan; preserve immutable private base. |
| F14 | H / V,P | Parser isolation asserted, native enforcement unspecified. A child process alone inherits host access unless contained. | Specify actual sandbox and filesystem/network boundary, syscall/egress evidence, resource caps; fail closed if unavailable. |
| F15 | H / V,P | Two authoritative state concepts (publisher vintage vs local acceptance) correct, but global cross-surface instant and missing timestamps can be ambiguous. | Partial-order rules, clock precision, cutoff inclusivity, unknown and same-time conflict semantics; no false total order. |
| F16 | H / V,P | Fact selection by latest key/sequence before interval requires explicit canonical key including period/grain. Otherwise history can hide valid facts. | DDL constraints, interval oracle, target-scoped foreign keys, tombstone semantics, versioned dictionaries. |
| F17 | H / V,P | Head/epoch/nonce lock design good, but expiry crossing, external identity freshness, stale fencing, GC races and retries need linearization rules. | Define commit-time authority snapshot, lock ordering, conditional writes, retry budget and concurrency/crash oracles. |
| F18 | H / V,P | Object versions and whole-manifest reads depend on durable storage and pinning; partial streaming cannot retract delivered bytes. | Explicit atomic visibility versus complete client verification; pin GC, verify client, deny unsafe consumer and define revocation-in-flight policy. |
| F19 | H / V,P | Outbox cannot guarantee exactly-once external side effects without cooperating receiver. | Idempotent inbox transaction or unknown/hold; do not claim recall of external copies or universal exactly-once. |
| F20 | H / V,P | Witness, signing-key custody and independent revocation ledger not operationally specified. | Witness location, sequence, cadence, key rotation/revocation, fail-closed restore, authority and recovery drills. |
| F21 | H / V,P | Canonical digest representation still draft; semantically equal decimals, Unicode, ordering, evidence IDs and timestamps may differ across readers. | Freeze canonical bytes/test vectors; distinguish byte digest, semantic digest and signature envelope. |
| F22 | H / V | Security threat coverage is design only; 72 empty evidence slots. No tested control or CI. | Feature-specific qualification from first exposure; negative tests and independent observer; no security certification claim. |
| F23 | H / V | Both branches unprotected; broad ignore patterns also hide legitimate fixture/JSON/CSV/lockfiles. | Owner reviews protections; allowlist safe authored fixtures and configs explicitly; no destructive edit or historical rewrite. |
| F24 | H / V,P | Scope spans 16 P stages, many roles and >250 hours of planned core work. | Adopt thin vertical slice and measured phase budget; make PostgreSQL/shared and optional research separate branches of scope. |
| F25 | H / V | Neither production numerical thresholds nor workload/service objectives ratified. | Define policy limits with harm analysis, feasible independent denominators and owner decisions; do not optimize to draft numbers. |
| F26 | M / V | `EXECUTION_STATUS` says remote inspection found only research branch; true for earlier checkpoint but stale as current status. | Append exact audit timestamp/ref/current PR and keep historical observation labeled. |
| F27 | M / V | Cross-referencing requirements, tests, risks, ADRs and gates is useful but references are not evidence; risk labels/roles sometimes generic. | Mechanical join validation plus semantic review, per-risk exposure and accountable person; evidence manifest contract. |
| F28 | H / V,P | Benchmark truth depends on accessible later evidence; excluding unknown truth can select easy cases and conceal failures. | Freeze enrollment before outcome access; report unresolved, attrition and pessimistic bounds; no replacement. |
| F29 | H / V,P | Suppression and transformations can disclose restricted values through differencing even without direct cell access. | Define cross-release/query composition threat, no inverse inference, suppression propagation, policy review. |
| F30 | M / V | Optional RAG, deep learning, LangGraph, Docker, Kubernetes not justified by observed need. | Gate individually; remove complexity unless an attributable advantage over simple path is measured. |

**Blocker ownership:** the roles above are proposed responsibilities, not people already appointed. The owner must name actual independent reviewers or stop the affected claim. Do not convert unresolved risks into accepted risks through document formatting.

## 3. Product and research-gap analysis

### 3.1 Is the problem valuable?

A revision can change a previously reported number, invalidate a downstream total, or require no numeric update at all. It is legitimate to distinguish correction, routine revision, method change, rebasing, suppression and late receipt. The repo's disclosed ONS, ABS, BEA and Stats NZ examples show meaningful semantic pitfalls (R; `DATASET_ADMISSION.md`). Their existence does not show willingness to adopt, annual correction frequency, labor savings or a need for ML. A small professional audience can be enough for a portfolio, but a broad commercial platform claim requires discovery evidence.

A valid initial target: maintainer of a recurring report receiving two editions of a statistical table, with one registered downstream artifact and authority to review a change. Out of scope: forecasting economic series, all workbooks, external customer data, arbitrary formulas, unseen consumer discovery, model-selected publication and general chatbot analytics.

**Critical product contradiction:** the documented ONS example uses multiple direct series surfaces with stable IDs. It is strong evidence that timing and units matter, but also evidence that deterministic feeds and published definitions may already solve the mapping. The raw MRET case exceeds the permitted parser envelope. Use it only as disclosed evidence and a denial fixture or permitted narrow extract. The first successful ingest demo should use an actually admissible small source or independent authored fixture.

### 3.2 Prior-art/alternative comparison (external docs and papers, not competitor execution)

| Alternative | What is already established | Experiment that could eliminate SeriesWeave scope |
|---|---|---|
| ALFRED/FRED [E1] | Historical economic data vintage access | If an authoritative vintage API reconstructs needed facts and identity, do not learn the mapping or build a new archive for that source. |
| dbt snapshots [E2] | Type-2 source row history | Compare snapshots plus typed dictionary/SQL with historical views; do not reinvent SCD semantics unnecessarily. |
| Spreadsheet Compare / ordinary cell diff [E3] | Workbook comparison or simple cell-level change detection | Compare diff + analyst checklist at equal information and time; quantify false escalation and missed changes. |
| OpenLineage [E4] | Declared column lineage metadata | Import or emulate typed lineage, compare reachability vs actual change using fixed computation. |
| Datafold, Iceberg, lakeFS, Eurostat vintage archives | Existing diff/versioning/data infrastructure documented in repo, not executed here | Build-vs-adopt evaluation; exact feature and license comparisons pending. |
| Valentine (ICDE 2021) [E5] | Established schema-matching evaluation and conventional reference algorithms | Use real eligible schema-only matcher plus exact-ID, template and lexical controls. |
| StatSheets (CIKM 2026 companion kit) [E6] | Manually annotated statistical spreadsheet structure dataset | Compare extraction rather than claim a new region-recognition problem; raw worksheet rights remain separate. |
| Temporal schema matching, Starmie, LLMatch, Magneto, JevNexus | Existing temporal/contextual/contrastive/retrieval/reranking work described in repo | Recheck each primary paper and exact version, then compare under same temporal evidence and human budget. None of these entries proves no overlap. |
| Selective prediction [E7], calibration [E8] | Established risk/coverage and probability calibration techniques | Demonstrate an application-specific improvement; abstention, reranking and temperature scaling alone are not novel. |

Potential contribution is the **intersection** of revision-aware semantic equivalence, valid-time versus acceptance history, exact-set matching, cost-constrained selective review and independently verifiable impact/replay. The novelty remains an empirical hypothesis, not a first-in-world claim. A robust study with a negative neural result can still be valuable; it cannot support a positive AI superiority claim.

### 3.3 Stop / narrow / redesign criteria

- Stop P0 before scoring if no lawful fresh frame, real independent reviewers, reliable truth, or approved protocol and resource envelope are available.
- Stop AI expansion if direct feeds/stable codes/templates solve the recurring problem within acceptable labor and error limits, if conventional residual ambiguity cannot be demonstrated, or if matched classical learning yields no practically important gain.
- Narrow to deterministic temporal data engineering if replay, impact classification and review are valuable even with no ML gain. Ask for separate owner authorization and remove AI-performance framing.
- Redesign supported formats if high-value inputs mostly exceed safe caps. Prefer authoritative structured feeds or small authorized extracts; don't broaden attack surface to make the demo pass.
- Stop shared/published operation if rights, witness, role independence, restore/revocation, or client-side completeness are unqualified.
- Require maintainer discovery before full build. Proposed: 3–5 permissioned maintainers or distinct recurring workflows, counterbalanced timed cases; this is formative product evidence, not a powered efficacy trial. A single credible case can motivate a narrow research prototype but not market adoption claims.

## 4. Independent architecture review

### 4.1 Recommended minimal boundary (P)

Use a native Python modular monolith with an enforceably isolated parser, a single transactional metadata authority, immutable evidence, a deterministic decision/replay engine and a human-reviewed typed transformation. SQLite is a reasonable solo candidate; do not expose multi-tenant access. A simple CLI and generated local review artifact precede any service or UI. Keep ML replaceable; no model dependency on the publication path. Consider a SQL BLOB for the earliest small objects to avoid unnecessary dual-store consistency. If using files, require durable staging and crash consistency explicitly. This is not a ratification of an ADR.

```mermaid
flowchart LR
  A[Approved small release or fixture] --> Q[Quarantine and rights check]
  Q --> P[Isolated inert parser]
  P --> V[Typed validator and evidence]
  V --> H[Immutable facts and temporal ledger]
  H --> B[Direct routes and baseline matching]
  B --> R[Optional qualified scorer and review]
  R --> T[Allowlisted transformation preview]
  T --> S[Private stage]
  S --> C[Authorized atomic head commit]
  C --> D[Verified local read or delivery]
  C --> W[Audit witness and recovery evidence]
```

### 4.2 All 12 ADRs challenged

| ADR | Proposed recommendation, not approval | Failure scenario / required test / reversal trigger |
|---|---|---|
| 001 SQLite solo/PostgreSQL shared | Keep SQLite solo, native serial writer; postpone shared database. | Crash during transaction, busy lock, WAL checkpoint/disk full, reader snapshot, FK enforcement on every connection; verify exact history. PostgreSQL later: real concurrent writers, RLS, migrations, SQL parity and restore. |
| 002 Indexed SQL before DuckDB | Prefer indexed SQL; optional analytical read model. | Projection stale after revocation or mixed decimals; compare same authorized manifest, precision/null parity and p95/peak memory. Drop projection if no repeated measurable bottleneck. |
| 003 Inert parser | Essential boundary; separate process alone insufficient. | No inherited secrets/credentials, outbound connections, unrelated filesystem reads or child process escapes; enforce and observe native sandbox, kill/reap limits, false dimensions and ZIP edge cases. |
| 004 Deterministic citations before local model | Keep deterministic spans and review; model optional. | Correct-looking but unsupported or revoked citation; cutoff/rights prefilter, exact-span validator and refusal. Retire LLM if no timed reviewer benefit. |
| 005 Conventional then shallow ML | Approve only a study proposal; B0–B3/direct routes first. | Apparent gain due to different candidate recall, thresholds or reviewer aid; matched scores, common pools and same policy; do not promote without independent gain. |
| 006 Cost-based action | Manual review by default; calibration conditional. | Miscalibrated scores under novel publisher, zero accepts, overloaded queue; risk-coverage, explicit wrong/miss/query loss and fail-closed fallback. |
| 007 Typed symbolic graph | Prefer indexed adjacency and declared proof classes. | Cycles, cross-version alias, missing edge, cancellation, rounding, nonadditive totals; independent full rebuild and expected output inventory; no GNN before residual problem. |
| 008 Manifest + outbox vs SQL blobs | Prefer atomic small SQL objects for first local scope if feasible; retain manifest contract. | Object/pointer dual-write, disk failure, GC while serving, ack loss; crash matrix and one old/complete successor visibility. For external consumers use inbox dedup or unknown state. |
| 009 Append role + witness | Necessary for tamper-evidence claims, not a magical immutable ledger. | Admin rewrites log and chain, key compromise or witness unavailable; independent anchored checkpoint, key rotation, loss and restore. Local no-witness demo must disclose weaker assurance. |
| 010 Native CLI first | Strongly retain; no service before a need. | Single-process saturation, native sandbox infeasible or reproducibility failure; measure serial run first; add a narrow service/container only with evidence. |
| 011 Per-use rights on descendants | Essential. Keep versioned grants, dependency graph, action and expiry. | Parent revoked after derivative/embedding/cache generation; require invalidation and restored-policy reconciliation. Specify public copies beyond recall. |
| 012 Publisher/chronological split | Essential for unseen-producer claim; fresh agencies preferred. | Mirror, repeated template, code reuse, temporal leak, pretrained benchmark memorization; group connected components and report cold/familiar tracks separately. No fresh data means no claim. |

### 4.3 Runtime and database corrections

**Temporal model:** record observation period (valid time), publisher release/supersession evidence, receipt time, local acceptance sequence and rights decision/effective time separately. Do not infer globally simultaneous archive visibility. Specify what to return at a boundary, when timestamps have unequal precision, when archive views disagree, when a withdrawal lacks replacement and when a historically accepted version is no longer legally readable. A current permission failure is not a historical data absence. Give each canonical fact key concept revision, dimensions, frequency, grain and period; ensure latest selection is selected for the *same key* before applying a validity predicate. Define disjoint intervals or explicit conflict/unknown. Require SQL and independent pure reference replay to agree on permutations.

**Immutable storage:** immutable by contract is not the same as OS-enforced immutability. For filesystem objects: private generated paths, durable file write and fsync, atomic rename within filesystem, directory durability as supported, object version/hash verification and crash recovery. Stage GC must be reference-, lease-, retention- and fence-aware. Consider transactional BLOBs for small payloads. Distinguish input byte SHA from canonical semantic content digest and authorization envelope. Define Unicode, numeric scale, negative zero, time zone precision, arrays, set order, optional fields and schema version. Never silently normalize evidence text. Freeze language-independent golden vectors.

**Schema:** proposed `DATABASE_SCHEMA.md` includes tenant-prefixed references, history, operations, nonce, outbox, delivery and recovery. Require actual DDL with target-scoped composite FKs, uniqueness and check constraints, transition enforcement, non-null constraints, canonical decimal handling, immutable-column triggers/privileges and migration rollback. Specify integrity of `tenant_guard`, single current head and genesis. Ensure idempotency scope includes tenant/actor/route/target as needed and survives retries after head changes. Define uniqueness for region membership when duplicate concepts legitimately occur. Keep audit witness outside same admin trust domain for claims requiring independence.

**Concurrency:** lock order tenant guard → target → approval is reasonable. Define linearization of revocation, approval expiry, current signer role, commit and reads. A serializable transaction may abort/retry; retry every predicate, not just final write. Handle stale external identity state (short lease or deny), clock skew, fencing tokens on all authoritative writes, bounded retries and durable terminal operation status. Verify stale operation recovery is authorized now; replays must not resurrect a revoked response. Long-lived download authorization and expiry semantics must be explicit. No exactly-once remote effect claim without cooperating destination. AWS outbox guidance likewise calls for idempotent consumers [E9].

**API:** current draft is a reasonable shape; do not build every endpoint for local P0. Later freeze OpenAPI/schema, canonical payload hash, pagination cursor integrity/expiry, immutable snapshot, response verification, uniform authorization errors and retry contracts. Avoid revealing existence via timing, counts, operation identifiers or differing status bodies. Limit request size before decoding; enforce at gateway and worker. Establish idempotency-key retention and safe treatment of expired keys. A retry is not a new approval.

**Recovery:** distinguish database RPO, artifact RPO and consumer RPO; an external effect cannot always be reverted. Restore requires independent current policy, deletion state, witness and object inventory. Keep old write fences and leases invalid; restore the code/schema compatibility set; pause serving until verification. Backups must be encrypted, key-managed, retention-aware and actually restorable. An old backup must not resurrect deleted rights. Recovery objectives must be signed after workload measurements.

**Scale:** do not start Redis/Celery/Kafka/Neo4j/microservices. Use bounded serial queue or durable DB operation ledger and explicit crash restart. Split processes for security now; split deployable services only for measured independent scaling or isolation. Bound graph and assignment problem size, including many-to-many combinatorial enumeration, candidate misses and timeouts. Never infer a safe mapping on exhaustion.

## 5. Scientific methodology audit

### 5.1 What is good

The research methodology separates later evidence, publisher groups, scoring arms, candidate pools, development tuning, calibration and confirmation. It treats no-match separately, refuses unsupported generalization, preserves prior failed gates and separates declared impact from independent replay. These are sensible design choices. They do not make the proposed study feasible or scientifically validated.

### 5.2 Statistical limitations and numerical desk checks

- The exploratory 60-block allocation has only two withheld publishers and six selected release components. Cells, pairs, blocks, repeated arms and adaptive questions are not independent replicates. A publisher-level population claim is impossible on two producers. A two-sided sign test with both publisher effects positive has minimum p=0.5 under its assumptions.
- +4 net exact accepts across 60 equals 6.67 percentage points. Four paired wins and zero losses yields exact two-sided p=2/16=0.125 *if* discordances are independent. Other discordance patterns with the same net gain give different uncertainty. This is a business/pilot margin proposal, not statistical evidence.
- The independent approximation at discordance q=.20 and delta=4/60 gives about 351 paired units at 80% power and two-sided .05. It is not a nested-publisher sample-size estimate. A clustered design needs variance of publisher effects, within-publisher dependence, informative size/attrition and the real sampling mechanism. With 10 decisions per cluster and ICC=.1 the simple illustrative design effect is 1.9; do not insert an effective n into an exact binomial test.
- For zero failures in n independent, identically defined units, one-sided exact 95% upper bound is 1−.05^(1/n). At n=60 it is 4.87%; at n=6 it is 39.30%; at n=299 it is below 1%. Sixty mappings are not sixty independent publications. Simultaneous 1% risk statements need allocated alpha; e.g. Bonferroni across two bounds, alpha=.025 per bound, requires 368 independent zero-failure units per bound. These are illustrative calculations, not measured risks.
- A positive lower CI plus point gain ≥4/60 does not establish the gain exceeds the practical margin. For a superiority-over-margin claim require lower bound > signed margin, and power accordingly. Otherwise clearly label evidence for positive effect and a separate observed practical target.
- Six large eligible components selected by seeded hashing do not represent all publishers or layout sizes. The algorithm provides reproducibility, not representativeness. Record selection frame, duplicates, connected components, exclusion, sampling probability if meaningful and attrition. No replacement after seeing labels. Keep independently selected challenge set separate from natural prevalence cohort.

### 5.3 Endpoint, annotation and leakage corrections

Primary endpoint proposal: exact correct accepted nonempty set per pre-enrolled block with correct concept versions, typed compatibility and provenance; show paired candidate-versus-control gain. Add a co-required safety ledger across *all* decisions, including correct no-match, unresolved truth, wrong acceptance, incorrect rejection, missing outputs and unsupported confidence. Define an erroneous ready state even if caught later. Distinguish candidate recall, set selection, mapping correctness, staging correctness and release correctness. Never omit a retrieval miss from denominator. For unknown truth, preserve as unknown rather than train negative labels; report bounds and no completed primary gate if required truth is missing. Report matchable/nonmatchable denominators and per-publisher results. If both methods accept nothing, precision is undefined, not 100%.

Data steward must hold independent truth and access log. Separate development fit, tuning, calibration and sealed evaluation by publisher/lineage and time, with a review of mirrors, translations, stable IDs, templates and public prior exposure. Do not use future release values, later notices, future crosswalks, gold labels, or answer-bearing prior-vintage rows before mapping lock. External pretrained encoder exposure is not fully knowable; classify as uncertain, prefer trained-from-scratch controls for clean comparison, report known contamination and never call public pretrained artifacts genuinely unseen without qualification. Split known publisher vs unseen family diagnostics separately. A common candidate pool is essential for attributing score lift; a distinct end-to-end system comparison may use different retrieval but report omissions and total cost.

Two qualified humans independently annotate all primary blocks with identical cutoff packets, no model predictions or each other's votes. A third adjudicates disagreements/unknowns with spans. Preserve pre-adjudication exact-set agreement, per-axis confusion, positive/negative agreement, support and raw votes; Cohen's kappa on an explicitly defined categorical projection can supplement, not replace exact agreement for multi-label sets. Kappa can be low with skew or undefined; report prevalence and uncertainty rather than treating a single threshold as universal. Freeze the guide after separate development rehearsal. Include genuine no-counterpart evidence and versioned universe. For split/merge require exhaustive valid crosswalk, additive conditions or explicitly unknown. Do not confuse annotation hindsight truth with evidence allowed at prediction time.

**Bias in natural ambiguity definition:** requiring both readers to share two alternatives is a conservative challenge-set filter, not a population definition. Correctly handled obvious cases remain in natural frame. Count natural ambiguity and failure of every frozen conventional route separately; report intersection and adjudicable subset. Do not select on model performance. Do not let the exact-ID route be artificially blinded to claim learning benefit. The ID-masked diagnostic is distinct.

**Calibration:** B4/B5 pair scores and B6/B7 representation scores need a defined set-level model/calibrator after assignment. Temperature scaling needs a valid set logit; do not average pair probabilities or multiply them as if independent. Compare simple logistic/Platt, identity and (if support allows) isotonic or temperature scaling on disjoint grouped data; keep review-only if no support. Use Brier, log loss, reliability plot with bin counts, ECE sensitivity, risk-coverage and group shift; report uncertainty. Pair-level AUC is secondary and can hide wrong whole-set decisions. Calibrate natural prior after negative sampling. Drift alarms are flags, not proof of accuracy; pause automatic accepts under unsupported domains.

**Human cost:** count elapsed active time, questions, unanswered requests, preparation/lookup, adjudication, developer labeling and compute separately. Do not give the same reader the same case in multiple arms (memory contamination); counterbalance distinct readers/cases or use locked answer bank for simulated policy testing, explicitly not human time savings. Reuse shared issue answers only within the declared arm and budget, never across arms. Keep fixed canonical question order for score-only comparison; evaluate adaptive routing in distinct matched study with full rerun of policy under shared budgets. Avoid optimizing on the held-out outcomes.

### 5.4 Baseline and ablation plan (P)

Retain direct feed + versioned SQL, contract IDs and authored templates as practical alternative baselines, not merely B0–B3. Define adapter development labor, cutoff evidence, exact identity, deterministic ties and abstention. B0 stable code plus typed compatibility; B1 normalized full path + documented unit/basis; B2 lexical/Jaccard/trigram with frozen thresholds; B3 exact pinned schema-only Valentine configuration after offline parity; B4 logistic regression and B5 boosted shallow challenger. Run B4 first on lawful development groups; B5 only with support. A best development-selected conventional comparator is the primary comparison; also report all conventional arms and strongest observed control descriptively (do not post-select comparator for inference). No gain against stronger simple comparator = no AI expansion.

Ablate header-only vs header+definition, stable ID, unit/adjustment/basis, prior history, retrieval shortlist, pair representation, assignment constraints (diagnostic only; never disable safety vetoes operationally), calibration, question routing and human assistance. For score-only gain keep common candidate list, vetoes, assignment and question budget. Record seed and preprocessing fit, missingness, retrieval recall, runtime/peak resources. Report per-source errors and failed arms; no best-of-seed headline. If no conventional residual remains, terminate neural experiments.

## 6. Recommended prospective v1/RP1 reconciliation

Source: `docs/research/EXPERIMENT_PROTOCOL.md` and `research/continuation-2026-12-16/BENCHMARK_AND_METHOD.md`. The repository records recovery of v1 locally, including a matching digest but unsigned historical commits and no authenticated freeze. Original file not independently obtained in this review. Do not rewrite history or declare either design preregistered. Use a new proposed protocol ID such as **RP1.1-owner-review** (not a signed amendment).

| Topic | Recovered v1 (R transcription) | RP1 draft (V text) | Independent proposal (P, requires approval) |
|---|---|---|---|
| Time | 60 engineering hours plus up to 4 review hours; S0–S3 | 60 total person-hours including review; 4–12 access, 24 cumulative | Keep RP1 whole-person clock only if staffing/time rehearsal fits. Explicit separate person/machine/wall counters. Stop or authorize a new prospective budget, never silently change. |
| Compute | One M3 job, ≤12 machine-hours, ≤10 GiB storage; red pressure, swap, worker thresholds | Retain resources subject to decision | Adopt strictest applicable bounds plus whole-process-tree peak and disk free-space accounting; no accelerator dependency. |
| Frame | ONS development; named ABS trade / Stats NZ retail holdout; six releases, ≥12 layouts | Fresh disjoint components, 30 per producer | Prior ABS exposure invalidates claim about that named holdout. Prefer completely fresh agency-level holdout for unseen-producer claim. Record family-only alternative as narrower separate study. Decide layout requirement prospectively. |
| Eligibility | ≥12/60 unresolved by conventional routes; independent checks of ≥20 plus disputed | ≥12 natural ambiguous and ≥12 adjudicable intersection, all double-read | Freeze full practical conventional suite before screen, not just weak B0–B3. Record every route and both counts; use independent steward aggregate only. |
| Comparator | Direct SQL/feed, ID contract, templates, lexical and deterministic cascade; best observed and matched no-learning | Development-selected B0–B3 + fitted B4–B7 | Keep direct routes explicitly; select primary comparator on development; report best observed and matched no-learning as robustness comparisons, with multiplicity policy. |
| Randomness | Seeds 17, 29, 43 | D1-R seed 16122026, B5-R sampling seed separate | Freeze sampling seed before selection and separate model/diagnostic seeds; deterministic hash encoding test vectors. Do not cherry-pick repeats. |
| Questions | Six total per arm, three per producer, no minute cap | Six or 20 active minutes per arm per publisher, first reached | These are different resource treatments. Recommend equal time AND question count; choose cap after development rehearsal. Keep fixed and adaptive policies separate. Explicitly ratify any increased cap. |
| Success | +4 against both controls, positive per producer, nonempty stage each, zero silent errors, ≥1 correct staged replay change | +4 against locked comparator, score-only benefit, no extra wrong accepts, proof/replay | Retain safety requirements from both: nonempty audited stage per producer, at least one correct changed output, no missing required scope, zero silent errors and matched gain. Explicitly label exploratory only. |
| Inference | Descriptive within-publisher layout-lineage paired resampling | Independent confirmation; no population inference from two | Prefer paired per-producer counts and leave-component-out sensitivity; no population CI from pilot. Independent prospective confirmatory study with publisher-level units. |

### Proposed study sequence — not authorization

**Gate A0 (owner only):** choose primary claim, target population, fresh-agency rule, role assignments, rights policy, independent oracle, clocks, arm list, endpoint, practical margin and stopping policy; sign protocol hash and timestamp before any dependent work. Keep v1/RP1 copies and amendment reasons. Recover authentic original private file if obtainable, but do not demand retroactive preregistration.

**Gate A1 (future authorized feasibility screen):** inventory candidate families, access rights and staffing without giving developer held-out labels; development-only calibration of annotation workload and baseline feasibility; prove parser safety on independent small authored fixtures before any untrusted data. Check by hour 12. If the direct feed solves the workflow or staffing/frame is insufficient, stop. At cumulative 24 hours reforecast remaining study; if impossible under 60, record blocked/infeasible. P0 pilot implementations must be isolated disposable test artifacts, not product code.

**Gate A2 (before sealed scoring):** freeze candidate universe, split, seed, all arms and feature views, reviewer packet, label guide, comparator selection, missingness/unknown policy, question cap, evaluation code and software/environment hashes. Steward reports only aggregate eligibility before unseal. Seal prediction ledger before joining truth. No tuning or replacement after access. If new issue changes procedure, stop and version future study with untouched frame.

**Gate B (exploratory):** evaluate once if authorized; report every intended block, pair wins/losses/ties, per-publisher effects, full conventional suite, matched scorer contrast, review cost, correct/incorrect no-match, wrong ready states, stage coverage, replay, missingness, exclusions and compute. +4 and positive per publisher are candidate go criteria only; any silent ready error, unsafe effect, unverified staging, rights breach or budget breach blocks approval. No p-value/generalization claim. Stop AI expansion if no attributable gain. Preserve valid negative outcome.

**Gate C (independent confirmation):** new approval and fresh frame; one primary outcome and comparator; estimate publisher-level variance and intra-component dependence from lawful development/pilot, simulate power and interval coverage; prespecify sample of independent producers and release components, attrition, multiplicity for secondary claims, margin and safety/coverage. Cluster-aware analysis with adequate independent clusters, no naïve bootstrap of two publishers. Report failure and uncertainty. No exact numerical sample size until variance/design are known.

**Gate D (operational qualification):** separate from scientific confirmation; independent controls, workload and safety evidence for intended deployment strata, not extrapolation from a successful pilot. Keep all unsupported actions manual/disabled. If adequate independent risk evidence is infeasible, retain human-reviewed offline prototype without production claims.

## 7. Dataset and licensing audit

Repository data ledger: 25 rows, all `NO` for blind eligibility (V). Documented access and contents are historical reports (R), not data independently reopened in this audit. The recorded examples and rights are bounded, not legal clearance for all uses. Official Stats NZ general policy [E10] and ONS licensing guidance [E11] corroborate general licensing context, not individual workbook terms. Verify exact item terms and attribution at use. No new dataset was fetched for enrollment.

| Source | Repository evidence and risk | Proposed disposition |
|---|---|---|
| ONS trade, July 2026 | Disclosed May BOQM 21552.37→2.15 million tonnes, BPBN 0→877 GBP/tonne. Different archive supersession instants, 980.534 s apart. Broad heading not row unit. MRET false A1/1.9M cells. | Development example only; no raw MRET small-file ingest. Verify OGL v3 terms/exceptions, attribution, extract scope; archive timestamp is not actual reader visibility. |
| ABS trade June/July 2026 | Disclosed balance revision, same label different adjustment; embedded image. | Not blind for that family. Check CC BY item terms, exclude image/marks/third party; separate genuinely fresh source only by signed split policy. |
| BEA GDP Q2 2026 | Disclosed vintage layout, GDP/GDI mismatch; later answer-bearing row. | Development-only for disclosed families. Verify US government/public-domain scope and third-party exclusions. Mask later labels at prediction. |
| Stats NZ GDP 2025 | Disclosed shifting positions, chain-volume nonadditivity. | Development-only disclosed family. General CC BY 4.0 with photos/graphics/logos/specific exceptions [E10]. |
| StatSheets v1.1.0 | Public dataset/kit, 737 annotated sheets and 818 table ranges on Zenodo [E6]; repo distinguishes code MIT and annotation CC BY vs source worksheets. | Verify exact version/files and license scope; source-specific clearance, overlap with heldout publisher/template; no blanket worksheet redistribution or training. |
| SpreadsheetBench, GitTables, SOTAB, WDC SMB | Repository records exclusions, collection/metadata rights not necessarily underlying artifacts. | Exclude until documented per-item rights and suitability. |
| Eurostat, World Bank, IMF, OECD, RBI, MoSPI, Statistics Canada | Leads only; archived pair availability and rights unestablished. | Independent steward may investigate under separate approved scope; no assumed admission or independence. ALFRED mirror not independent publisher. |
| S44 encoder/model | Card metadata only, model weights/training corpus and exact revision not qualified. | Exclude from execution pending pinned identity, license, format, pretraining/exposure assessment and loader controls. |

**Required dataset register additions:** asset ID; original publisher and rights holder; origin URL and acquisition timestamp; redirect chain; license text hash/date/jurisdiction; exact version, byte hash and size; publisher/surface/family/connected component; exposure and split; data sensitivity; allowed purpose/action/audience; derivative/label/model/reconstruction rules; retention and expiration; rights reviewer, decision signature and withdrawal policy. Explicitly separate acquisition, internal analysis, annotation, training, embeddings, derived publication, original redistribution, commercial use and model release. License permission does not establish scientific eligibility or absence of personal data. Data licensing and repository code license are different decisions.

The six PDF and recovered v1 digest strings in `SOURCE_REGISTRY.md` and `INPUT_MANIFEST.json` establish recorded identity claims only. Private paths/locators in the manifest are a disclosure concern for any future public release. Preserve private research tree; do not rewrite its history to sanitize it without explicit owner direction. Instead design a separately reviewed redacted distribution later. Attribution and author order remain blocked. A pending LICENSE is not an open-source grant. Seek appropriate specialist review where rights are ambiguous.

## 8. Cybersecurity and publication safety audit

### 8.1 Threat-by-threat review

All 36 original threat entries were inspected and cross-checked against the technical control register. The control, check/response and residual text agree for all rows (V). This is trace consistency, not control effectiveness. The table below is an independent proposed expansion of verification, not an implementation or penetration test. Severity is the priority for qualifying the affected capability; disable out-of-scope capabilities rather than claiming their tests passed.

| Threat | Priority | Independent challenge / measurable evidence required |
|---|---|---|
| V1 Formula export | H | Deny formula-capable export of untrusted values unless each supported consumer preserves inert values on open, save and reopen. Include whitespace/control-prefix and locale edge cases. Zero interpreted payloads; prefer typed JSON. |
| V2 XML resolution | C | Disable DTD/entity/XInclude separately; external URI, local file and nested package cases must produce no network or unrelated file access. Confirm actual parser/library configuration. |
| V3 Archive expansion | C | Enforce stream counters independently of headers, compression ratio, entry count, cumulative scratch and host disk headroom. Reject contradictory lengths and nested archives; no worker survival or scratch after abort. |
| V4 Type confusion | H | Require positive package type/structure validation, reject mixed or ambiguous formats and unsupported relationships. No active converter fallback. |
| V5 Parser resources | C | Meter actual cells, shared strings, styled/sparse ranges, XML depth and text, CPU/wall/memory including subprocesses. False A1 and oversized legitimate workbook must produce explicit exclusion, never a truncated success. |
| V6 External reference | C | Egress denied at OS boundary, no proxy/DNS fallback or inherited sockets, separate allowlisted fetcher only. Verify no outbound connection or local-resource read. |
| V7 SQL injection | H | Parameterize values; authorize identifiers and operations from typed enums; test invalid filters, sorting, pagination and bulk requests. No unauthorized query or side effect. |
| V8 Tenant leakage | C for shared | RLS on actual non-owner, non-BYPASSRLS roles; test connection reuse, rollback, background job, exports, errors, cache and restore. Foreign-key/unique constraint errors and counts can also leak existence. |
| V9 Prompt injection | H conditional | If model enabled, adversarial spreadsheet/note/citation instructions must remain data. No secrets, writes or external retrieval; typed output validated against cited span, unsupported proposals rejected. |
| V10 Substitution | H | Signed trusted manifest and pinned transitive dependencies; modified model, wheel or dataset hash rejected before parse/load. Signature source independent of compromised artifact host. |
| V11 Audit rewrite | H | Detect truncated, reordered, forked and fully recomputed local hash chains against external witness. Verify key compromise/rotation and lawful erasure procedure. No false immutability claims without independent anchor. |
| V12 Path confusion | C | Generated internal names; reject traversal, symlink, hardlink and Unicode/case collisions; no write outside scratch even if path changes concurrently. |
| V13 Source restrictions | C | Deny every unapproved/expired purpose and derivative access; revocation propagates through artifacts, labels, model/index lineage, caches, export and restore. |
| V14 Silent mismatch | C | Audit independently every staged release; inject wrong units, scales, period, adjustment, mapping and evidence. Zero erroneous ready exposures and missing required outputs in qualifying suite; do not infer field rate. |
| V15 Duplicate ingestion | H | Same bytes/different receipt, same ID/conflicting bytes, alias/different identity; no duplicate accepted fact or effect, preserve evidence of receipt/conflict. |
| V16 Late overwrite | H | Permute arrival/notice/supersession including ties and unknown precision; previously accepted lawful views retain exact digest and no inferred global ordering. |
| V17 Partial publication | C | Inject failure at file durability, version verification, stage and every DB transition; old or one complete successor visible; no GC of pinned bytes, corruption fails closed. |
| V18 Destructive rollback | H | Compensating manifest with new authorization; historical lineage stays lawful and intact; verify previous values without reinstating expired access. |
| V19 Log disclosure | H | Inject canary markers into cells, errors, URLs, prompts, credentials and request bodies; inspect all sinks, metrics, traces, crash logs and support bundles. Zero restricted markers. |
| V20 Attribution omission | H | Multi-source manifest with different terms and modifications; incomplete/mismatched credit or incompatible audience blocks export. |
| V21 Dependency confusion | H | Lock exact resolved versions and hashes; allowed origin, clean offline rebuild and rejected unexpected wheel/source; assess transitive risks and namespace conflicts. |
| V22 Review overload | H | Measure queue age, starvation, missed SLA and human error under overload; quotas and cancellation; no auto-approval as pressure relief. |
| V23 Confidence shift | H | Hold novel producers/templates, out-of-distribution or unqualified confidence; evaluate risk at coverage with actual truth when authorized. Drift flag does not certify error rate. |
| V24 Unauthorized publication | C | Role matrix plus separation of human approver/proposer/publisher, server-side checks, revoked authority race; zero unauthorized commits. |
| V25 Approval replay | C | Alter all bound fields (digest, parent, tenant, target, audience, policy/role/rights revision, nonce, expiry); same nonce twice and clock boundary. No invalid authorization. |
| V26 Concurrent publication | C | Race two approved successors and epoch changes, crash and retry; at most one successor per parent, no double consume, durable operation outcome. |
| V27 Lineage poisoning | H | Reject unversioned, cross-scope and contradictory edges; distinguish unknown/manual dependency. Independent inventory and rebuild; graph traversal alone is not causal proof. |
| V28 Retrieval disclosure | C for shared/ML | Scope and cutoff before indexing/retrieval as well as serving; caches keyed by rights epoch; test reindex, deletion, snippets, similarity score and result count leakage. |
| V29 Unsafe model loading | H conditional | Inert formats, trusted revision, no remote code or executable serialization; check decoder bounds, model shape and resources in isolated loader. |
| V30 Session/object authorization | C for shared | Test object ID guessing, CSRF, stale sessions, role change, nested routes, downloads and operation replays; deny both bytes and unauthorized metadata. |
| V31 Unsafe preview | H | Escape HTML/markup and protect content types, CSP and isolated downloads; no scripts/navigation from cell text; test accessibility and browser error paths. |
| V32 Build compromise | H | Pin action revision, minimal permissions, no secrets on untrusted PRs, attest artifact and restrict runner; verify signed artifact before deployment. |
| V33 Restore inconsistency | C | Restore old data with newer revocation/deletion/role state, interrupted steps and stale writers. No read before current independent authority/witness verification. |
| V34 Excess retention | H | Track deletion across backup, index, caches and derived artifacts; test restored tombstones and legal holds; document expiry and copy limitations. |
| V35 Training contamination | H | Steward validates connected split, mirrors, public exposure and weak-label lineage; any affected evaluation invalidated, pretraining uncertainty disclosed. |
| V36 Excessive agency | H conditional | No direct write tools, independent allowlisted broker only; quotas, wall time, bounded loops, cancellation and fallback; exhausted run halts, no publication effect. |

OWASP's file-upload and CSV-injection guidance [E12–E13] supports defense-in-depth rather than trusting extensions or a simple escaping rule. PostgreSQL row security and isolation documentation [E14–E15] support explicit role/transaction tests; RLS alone is not complete isolation. No actual advisories were matched to a resolved installed SeriesWeave environment, because no runtime has been selected or installed.

### 8.2 Missing or under-specified threats to add as proposed successors

Preserve V1–V36 IDs and historical ratings; add gap IDs rather than rewriting their outcomes. Some risks overlap existing controls; make them explicit negative cases.

| ID | Priority | Gap / proposed defensive control and oracle |
|---|---|---|
| SV-01 | C | Native sandbox bypass/inherited environment, cwd, handles, sockets or child jobs. Define enforcement mechanism and parent/child capability allowlist; independently observe isolation, kill full process tree. |
| SV-02 | H | Malformed shared strings, XML depth/metadata inflation, duplicate ZIP entries, local/central-header mismatch, encrypted/unknown package and parser differential. Strict allowlist and cumulative limits; reject ambiguous input with no partial output. |
| SV-03 | H | Data poisoning of labels, dictionary, source identity or review answers. Quarantine discrepancies; independent evidence and two-reader audit; version, revoke and invalidate affected model/benchmark. |
| SV-04 | C | Semantic suppression disclosure via difference, totals, repeated queries, metadata or model suggestion. Govern compositions and derived scope; no prohibited inference/release; explicit hold. |
| SV-05 | C | Time-of-check/time-of-use for grant, signer, expiry, object pin and active download. Specify linearization/authorization lease, revocation-in-flight and transaction rules; exercise each race. |
| SV-06 | H | Idempotency-key collisions/expiry, actor or tenant mismatch, tampered cursor, operation-status side channel. Bind canonical scope/body and retained outcomes; reject unknown reuse or authorization failure. |
| SV-07 | C | Storage exhaustion/GC race and corrupt filesystem or partial transfer. Verify bytes before acceptance, hold retained versions, cap scratch, separate authoritative commit from serving state; client checks digest. |
| SV-08 | H | Malicious or mistaken approver/insider, signer key theft, collusion, clock rollback. Distinct real people and roles, scoped signature, key revocation, audit witness and emergency disable; disclose collusion residual. |
| SV-09 | H | Rollback of policy/witness/keys along with backup. Independent monotone checkpoint and current rights ledger, fence old workers; no reopen under unverifiable state. |
| SV-10 | H | External fetcher redirect, DNS change, compromised source, partial download and changed license. Allowlisted official origins with bounded verified redirects/response sizes, digest/version and provenance; don't assume TLS proves semantic truth. |
| SV-11 | H | Generated transformation exploits typed but dangerous operations, resource blowup, rounding or nonadditive conservation assumptions. Allowlist operators, type/precision/domain contracts, output cardinality cap and independent dry-run oracle. |
| SV-12 | H | Public Git/history leak, artifacts in CI, screenshot/telemetry disclosure and metadata paths. Private-by-default, approved allowlists, redacted scans, access-limited retention and separate distribution review. |
| SV-13 | M/H | Dependency exploit after build, SBOM staleness and unsupported patches. Repeat dependency review at release and on advisory; exposure-based disposition, revoke affected artifact, regression and rebuild. |
| SV-14 | H | Witness or reviewer unavailability makes automatic recovery unsafe. Explicit availability degradation, local read-only/demo limits, staffed incident route, fail closed on critical unknown. |
| SV-15 | H | Candidate explosion, adversarial regex/Unicode and extreme graph structure. Limit normalized input, bounded solver/traversal, fair queue and explicit abstain; test peak and termination. |

### 8.3 Seven publication safety invariants — independent tests

| Invariant | Required counterexample challenge | Pass condition for declared finite test suite |
|---|---|---|
| I1 Private until commit | Retrieve staged objects, guessed keys, signed links, pre-commit reads and stale caches; crash before commit. | Zero unauthorized stage bytes/metadata; uncommitted artifact not visible. |
| I2 Fresh single-use approval | Change all signed fields, revoke roles/grants between stage and commit, expiry boundary, nonce reuse and competing writers. | Only correct authorized successor commits; invalid attempts remain held/denied; nonce consumed once. |
| I3 Atomic authoritative history | Fault after each logical write and commit response loss. | Either original or complete successor with history, selection, approval, audit, outbox, operation; no partially authoritative state. |
| I4 Whole integrity-checked reads | Missing/corrupt/truncated objects, concurrent GC, head change during response, revoked read. | No completed accepted mixed manifest; read fails closed or client rejects failed digest. Already transmitted bytes cannot be recalled; define this limitation. |
| I5 Ordered deduplicated effects | Duplicate, gap, reordering, loss of ack, consumer crash before/after local effect. | Cooperating inbox records effect transactionally once and in order; ambiguous irreversible external effects held, never blindly retried. |
| I6 Historical integrity | Late, duplicate, conflicting edition, withdrawn data and compensating correction. | All lawful prior accepted cutoffs match independent replay; correction adds new manifest; revoked bytes unavailable, not silently substituted. |
| I7 Recoverable recovery | Interrupt every recovery checkpoint; stale lease, outdated grants, corruption or missing witness. | New fence, verified checkpoints and current rights before opening; no stale actor, resurrected access or unverified delivery. |

Proposed security acceptance: every enabled control has positive and negative test, actual environment and independent expected/observed state. Zero unexpected unauthorized effects, silent truncation, execution or leaks in declared fixtures; any failure disables affected feature and blocks related gate. Record applicable exclusions and residuals with owner/security reviewer. This is a bounded test criterion, not proof against every possible attack or a measured population rate.

## 9. AI/ML component justification matrix

Classification applies to the recommended narrow research project: **1 Essential** = necessary baseline, measurement or core mechanism; **2 Experimentally justified** = reasonable challenger only after its premise/data/benefit gate, not already proven; **3 Optional extension** = separate future study or portability benefit; **4 Unnecessary complexity** = no current product need. Do not interpret category 2 as evidence of success.

| Component | Class | Justification and retention gate |
|---|---:|---|
| Native spreadsheet structure recognition (deterministic) | 1 | Need typed header hierarchy, merged spans, notes, units, actual populated elements and missing states. Independent native-span oracle. |
| Feature engineering and classical NLP | 1 | Normalized IDs, path tokens, character n-grams, typed compatibility, missingness, permitted temporal metadata. Fit transformations only on development. |
| Exact matching, schema/lexical baselines and constrained assignment | 1 | Direct feed/ID/template/Valentine controls; compare candidate recall and exact sets. Essential to falsify ML. |
| Classical ML (logistic B4) | 2 | Core AI challenger if lawful labels and conventional ambiguity exist. Matched score-only gain required. |
| Gradient boosting B5 | 2 | Compare small depth-controlled alternative to B4 only if sufficient independent development labels and comparable budget. |
| Frozen sentence embeddings B6 | 2 | Conditional representation experiment for real semantic residuals, rights and memory. Same pool; compare to lexical and B4/B5. |
| Cross-encoder reranking B7 | 2 | Only if shortlist recall adequate and frozen/cheap scorer fails. Pin weights, truncation, common pool, bounded batch, quality/cost lift. |
| Siamese/contrastive learning | 3 | Separate projection or pair study if enough lawful positives and verified negatives; ablate hard negatives and history. Do not use test positives or aliases. |
| Deep learning from scratch | 4 | No adequate labeled population or hardware/need demonstrated. Not a flagship requirement. |
| Limited neural fine-tuning | 3 | Conditional only after frozen representation failure; rights, sample support, reproducibility and transfer evaluation. Prefer CPU-friendly head; no arbitrary model training. |
| Computer vision/OCR and multimodal layout | 3 | Only if native extraction misses consequential lawful structures; compare with native algorithm on identical cases. No rendered spreadsheet need currently. |
| Symbolic dependency graph | 1 | Versioned typed edges, impact reachability, known scope, replay and cancellation. SQL adjacency and BFS/DFS adequate initially. |
| Graph learning/GNN | 4 | No demonstrated supervised link problem; risks shortcut leakage and opaque effects. Reopen only separate independent hypothesis. |
| Exact/lexical evidence retrieval | 1 | Grounded human review with tenant/time/rights filters; citation support and omitted evidence. Not necessarily RAG. |
| Hybrid retrieval + vector index | 3 | Require lexical retrieval failures, fixed admissible corpus, retrieval lift and measured resource fit. |
| RAG/local LLM assistance | 3 | Optional evidence extraction/explanation only after user workflow evidence; exact support, omission, privacy, reviewer time and baseline. No mandatory API. |
| LLM evaluation | 2 if LLM enabled; otherwise 4 | Evaluate factual grounding, refusal, injection, source coverage and cost; no LLM deployment without qualification. |
| LLM fine-tuning/LoRA | 4 | No lawful task corpus or demonstrated prompt/retrieval residual; costly and distracting. |
| LangChain | 3 | Adapter library only if measured maintainability advantage over simple interfaces; no keyword requirement. |
| LangGraph | 3 | Consider if multi-step read-only workflow has real recovery needs; compare explicit state/ledger. Never publication authority. |
| Constrained agents | 3 | Optional read-only evidence requests through broker, typed results, caps and fallback. Human-controlled workflow remains deterministic. |
| Multi-agent autonomy/automatic publication | 4 | Violates risk boundary and lacks utility case. No model authority to approve or publish. |
| Active learning/question routing | 2 | Development-only acquisition vs random/margin/disagreement at equal time; independent policy experiment, not a free score lift. |
| Selective prediction and abstention | 1 | Essential safety behavior for every method; manual fallback even with no trained model. |
| Confidence calibration | 1 for probabilistic accepts | Required before automatic confidence-based mapping; independent set-level risk and coverage, never treat raw rule score as probability. |
| Distribution-shift detection | 1 (basic scope gate); 2 (learned detector) | Explicit unseen producer/unsupported strata gate first; optional detector only with evidence. Pause/recalibrate rather than claim guaranteed reliability. |
| Generative code/SQL transformation | 4 | Only allowlisted typed transformations with independent dry-run; arbitrary code is not needed. |

**Strongest AI story if it succeeds:** a CPU-trained, calibrated and constraint-aware model that improves exact semantic mappings against strong controls at fixed reviewer effort, with documented failure regimes. A model-free negative result is still useful engineering evidence; it does not fulfill the intended AI superiority claim. No feature count, framework list or neural model size should become a project KPI.

## 10. Engineering curriculum coverage and MLOps/DevOps justification

The existing `ENGINEERING_COVERAGE.md` correctly separates core/supporting/conditional work. The weakness is breadth without measured proficiency or implementation. Treat curriculum entries as future evidence requirements, not completed skills.

| Discipline | Narrow deliverable demonstrating competency | Required evidence / avoid |
|---|---|---|
| Python/software design | Typed domain values, parser/matcher adapters, strategy substitution, unit/property tests | Explain contracts, complexity and failure paths; avoid needless OOP layers. |
| Algorithms | Candidate blocking, inverted index, sparse scoring, assignment, graph traversal and cycle handling | Exhaustive oracle vs optimized path; time/space curves; no unbounded hyperedge enumeration. |
| Mathematics/statistics | Regularized logistic objective, gradient/convergence, cost and calibration, grouped inference | Independent calculations, error/coverage tradeoff, power assumptions and nulls. |
| Data engineering/SQL | Typed ETL, immutable provenance, bitemporal queries, late updates, duplicate receipts | Exact replay, constraints and migration parity; no fuzzy join on value alone. |
| Backend/API | Idempotent typed operations, state machine, roles, bounded work and retries | Fault tests and contract checks; local CLI before REST if no shared need. |
| Distributed systems | Atomic metadata, outbox/inbox, acknowledgement ambiguity, fencing and recovery | Fault schedule and explicit delivery limits; no microservice fleet. |
| ML engineering | Strong baselines, fit/calibration/split, ablation and reproducible artifact | Actual held-out gain and resource evidence, not notebook count. |
| Security/responsible AI | Inert parsing, least privilege, scope/rights, abstention, signed review | Enabled-threat negatives, incident and restore drill; no certification claim. |
| Frontend/product | Small accessible evidence comparison and hold/review walkthrough | Real permissioned maintainer feedback, keyboard and error-flow test; optional after core. |
| MLOps | Data/model/policy revisions, manifest-based run registry, evaluation and rollback | Reproduce selected run and withdraw an unsafe artifact; monitor only meaningful metrics. |
| Scientific engineering | Prospective protocol, independent truth custody, negative results, independent reproduction | Preserve nulls and confounds; no retrospective preregistration. |

| Tooling / operation | Recommendation |
|---|---|
| Docker | Optional after native parity. Useful for reproducible Linux environment/parser isolation study; Docker is not a complete sandbox, nor necessary for local CLI. Disk/memory overhead and arm64/x86 differences measured separately. |
| Kubernetes | Exclude. No multi-node capacity, redundancy or independent scaling evidence; cannot be mandatory on 8 GB host or ₹0 plan. |
| CI/CD | Essential once authorized code exists: locked dependency install, lint/type/unit/property/contract tests, secret/dependency scans, isolated fixtures, pinned actions and no sealed data. Release promotion gated separately. Private CI quotas must be checked, local fallback. |
| IaC | Not needed without infrastructure. Version local configuration and environment; optional declarative deployment only after a topology is approved. |
| Experiment tracking | Essential minimal append-only JSON/SQLite manifest, parameters, split/feature/code hashes, clocks and failure logs; optional MLflow/DVC only if local simple approach insufficient. |
| Dataset/model versioning | Essential. Content hashes, origin/terms, split/label revisions, transformation lineage and custody; keep raw/private data out of Git. Version model artifacts and calibration/policy together. |
| Model registry | Minimal local registry with candidate/qualified/withdrawn states, signatures/rights/expiry, model card, and fallback. Hosted registry unjustified. |
| Monitoring and drift | Local bounded counters for denial, missingness, candidate omission, latency, queue age, revision integrity, risk/coverage when reviewed labels exist. No unbounded telemetry, no label-free accuracy claims. |
| LLMOps | Conditional on actual optional LLM: prompt/corpus/model revision, token/time caps, grounding/injection and fallback evidence. Otherwise mark not applicable. |
| Load and resilience | Essential at declared scope: parser limits, candidate complexity, queue saturation, crashes, disk full, stale approvals, object corruption and restore. Use local bounded fixtures and measure cold/warm runs. |
| Cloud deployment | Optional separate owner approval. Offline demo first. Do not rely on free tiers for permanent audit history; public cloud adds access/rights, backup, secrets, availability and billing obligations. |

## 11. Canonical document-by-document correction register

Inventory: 59 mapped files + 2 supporting files. All paths below are relative to the pinned documentation tree, with directory prefix given per table. **C/H/M/L** are correction priorities, not a claim that every draft contains an actual bug. For selectively inspected long documents, action is a required review item. Existing status classes (D=20, P=28, E=7, B=4) remain historical drafting classes; no upgrade in this audit. No document should be accepted merely because it exists.

### Repository root (9)

| File | Severity | Correction / completion evidence |
|---|---|---|
| README.md | H | Put proposed/not runnable and small-file scope prominently; disclosed ONS demonstration is not raw MRET ingest; distinguish no ML gain yet from AI-powered aspiration. |
| CHANGELOG.md | M | Append this checkpoint review only when authorized; tag policy, verified SHA and claim scope; no release entry for draft. |
| LICENSE | C | Remain blocked; owner/code rights determination, approved grant and third-party exclusions before distribution. |
| AGENTS.md | H | Retain no-execution mandate; add exact allowed read/write scope per future request and requirement to stop on changed refs or ambiguous rights; no agent-created approval. |
| CONTRIBUTING.md | M | Define actual reviewers and permitted contributor access, safe fixture/lockfile policy and separate research/CI data; no onboarding before roles. |
| SECURITY.md | H | Appoint verified private disclosure contact and backup, severity/response process and no external probing; public program not implied. |
| CITATION.cff | C for public release | Keep inactive until author/credit/work/version/identifier approval; valid CFF after review, no manufactured authorship. |
| .gitignore | H | Blanket `*.csv`/`*.json` and data patterns can hide safe fixtures, configs and package files. Explicit allowlist and staged-byte checks; ignored files are not access control. |
| .env.example | M | Define non-secret fields and fail-closed defaults only; never put private absolute paths or values in tracked config; test missing config later. |

### docs/canonical/ (10)

| File | Severity | Correction / completion evidence |
|---|---|---|
| PRD.md | C | Define actual first user, recurring case, baseline workflow and supported size/format/excluded sources. Resolve ONS raw-case mismatch; product evidence before full build. |
| ARCHITECTURE.md | H | Make solo single-target boundary primary, actual parser isolation mechanism, transactional BLOB vs files comparison and explicit no shared assurance. |
| RULES.md | H | Add revocation linearization, client verified completion vs bytes already sent, witness/key assumptions and missing object semantics; preserve I1–I7. |
| PHASES.md | M | Keep stable IDs but split P0 pilot disposable work from production; make P5/P8/P13 shared and P14 confirmation conditional, not percentage credit. |
| DESIGN.md | M | Test typed uncertainty, stale approval, suppression, partial evidence and accessible task flow with real reviewers; no polished UI before evidence. |
| MEMORY.md | M | Pin current exact checkpoint, decision revision and review status; expire summaries and avoid implying original v1 authenticated or approved. |
| TRD.md | H | Add explicit requirements for native sandbox, canonical fact keys, GC/read races, witness, suppression composition, denominator and independent reviewer evidence. |
| APP-FLOW.md | H | Make source rejection, unknown output, expiry and revoked read distinct; ONS example uses permitted extract/fixture only; label staged vs committed vs served vs delivered. |
| BACKEND-SCHEMA.md | H | Define concept/fact key and separate publisher/receipt/acceptance/policy clocks, scoped version identity, tombstone and missing evidence semantics. |
| IMPLEMENTATION-PLAN.md | H | Re-estimate based on thin slice and actual reviewer workload; no P0 before signed prerequisite/security minimum; do not count pilots as product code. |

### docs/governance/ (13, includes 2 supporting files)

| File | Severity | Correction / completion evidence |
|---|---|---|
| PROJECT_CHARTER.md | C | Owner explicitly ratifies narrowed outcome, separate P0 scope, role staffing and stop criteria. No assumed authority. |
| MASTER_ROADMAP.md | H | Replace all-or-nothing 16-phase aspiration with decision-gated thin core and optional research/shared deployment tracks; resolve dependencies and resource totals. |
| EXECUTION_STATUS.md | M | Append verified two branch heads and PR draft status; distinguish earlier one-branch observation; keep 0 implementation and historical checklist separate. |
| ACCEPTANCE_CRITERIA.md | C | Reconcile Gate A–D, direct routes, full denominators, safety thresholds, independent inference, staging both publishers and realistic budgets. Thresholds unsigned. |
| DECISION_LOG.md | C | Record each ADR and protocol amendment as proposal; actual signer, timestamp, digest, scope, expiry and reversal; no blanket ratification. |
| RISKS_AND_OPEN_QUESTIONS.md | H | Add SV gaps, role/person accountability, severity rationale, residual/expiry and disable action; clean generic “failure to” labels. Validate joins fully later. |
| AGENT_INSTRUCTIONS.md | H | Require explicit mandate for edits, P0 and sealed access; report unavailable verification; freeze and preserve source IDs. |
| REQUIREMENTS_TRACEABILITY_MATRIX.md | H | Verify every reference and semantic oracle, many-to-many links, unique IDs and immutable evidence; all 72 observed slots remain empty. Add new tests without reusing IDs. |
| DEFINITION_OF_DONE.md | H | Distinguish documentation consistency, empirically passed, blocked, excluded, failed and inconclusive; independent observer, exact environment and negative scope. |
| CHANGE_CONTROL.md | H | Define effective timestamp, pre-access amendment and post-exposure invalidation/new frame; separate policy emergency closure from authorized reopening. |
| RELEASE_POLICY.md | C | No public license/release, model, data or portfolio claim without separate approved evidence scope. Define real signing and revocation limitations. |
| PRE_IMPLEMENTATION_AUDIT.md | H | Add independent Git/trace/security counts, source and private-input verification limits; do not present internal desk audit as independent reproduction. |
| ENGINEERING_COVERAGE.md | M | Replace breadth-as-value with selected actual artifacts, interview evidence and class 1–4 gates; move mandatory distributed infrastructure out of local core. |

### docs/technical/ (12)

| File | Severity | Correction / completion evidence |
|---|---|---|
| SYSTEM_DESIGN.md | H | Define durability, transaction linearization, lease/fence/revocation, clock failure, GC, client digest and outbox unknown states; minimize local runner. |
| API_SPECIFICATION.md | H | Formal schema, role matrix, canonical payload/cursor, key retention, stale/revoked replay, partial response and uniform metadata denial; no REST required for first CLI. |
| DATABASE_SCHEMA.md | H | Actual physical constraints, target-scoped FK, period/grain key, immutable revisions, genesis, RLS and migration oracle; SQLite/shared assurance distinct. |
| DATA_CONTRACTS.md | H | Canonical serialization vectors, decimal/Unicode/order/typed null semantics, cross-release suppression and allowlisted transform preconditions and output cap. |
| SECURITY.md | C for exposure | Add SV controls, platform-native enforcement and concrete test oracles; current 36 mapped controls all untested. |
| THREAT_MODEL.md | H | Expand threat actors, trust boundaries and attack tree for isolation, model/labels, revocation/restore, composition and public Git; name residual owner. |
| TESTING_STRATEGY.md | H | Add disk full, fsync/GC, malformed package, stale cursor/identity, witness compromise and operation retries. Independent oracle and declared fault coverage; no claim of exhaustive proof. |
| DEPLOYMENT.md | H | Native offline first, no mandatory container/cloud; actual cost, storage/backup, shared role and restore proof before profile change. |
| ENVIRONMENT.md | H | Verify actual macOS/arm64, patched versions and transitive lock, SQLite capabilities, offline Valentine/model assets. Candidate package versions not approved or audited. |
| OBSERVABILITY.md | M | Signal budgets, zero canary leak, audit-vs-telemetry separation, low-cardinality metrics and response owner; label delay for ML risk. |
| PERFORMANCE_REQUIREMENTS.md | H | Replace estimates with measured workload later; total process-tree peak, swap baseline, scratch/disk free, p95 sample counts and legitimate rejection coverage. |
| RECOVERY_AND_BACKUP.md | H | Independent current rights/deletion/witness, key custody, stale fence, artifact/metadata/consumer RPOs, recovery checkpoints and tested restore. |

### docs/research/ (17)

| File | Severity | Correction / completion evidence |
|---|---|---|
| RESEARCH_OBJECTIVES.md | C | One falsifiable primary claim with strong practical baseline, target population, fixed review budget and negative decision. Separate engineering/product success. |
| MATHEMATICAL_FOUNDATION.md | H | Explicit set-level probability, utility/ties, numerical precision and solver bounds; separate exact-set, pair and policy loss; define temporal partial order. |
| RESEARCH_METHODOLOGY.md | C | Lock comparator, eligibility, group independence, endpoints, post-assignment calibration, nested power and multiplicity; no two-publisher inference. |
| EXPERIMENT_PROTOCOL.md | C | Preserve original/transcription limits and RP1 as distinct; signed prospective amendments and staffing/resource decision; no historical freeze invention. |
| VALIDATION_AND_TESTING.md | H | Define all denominators, correct no-match, unknown/attrition, retrieval omissions, wrong ready states, release risk and independent confidence unit. |
| MODEL_CARD.md | H | Evidence template remains unpopulated; intended use, calibration, data/weight rights, failure strata, pretraining uncertainty, withdrawal and fallback. |
| DATA_DICTIONARY.md | H | Canonical typed units/grain/period, precision, separate unknown and no-counterpart, per-axis evidence, nullable fields and stable key constraints. |
| BENCHMARKS.md | C | Fresh sealed component frame, role custody, sampling/selection bias, primary unit and no replacement; record unknown truth and coverage. |
| LITERATURE_REVIEW.md | H | Recheck denied/original primary works, exact versions and claims, recent closest methods; no novelty or reproduction inference from abstracts. |
| PRIOR_ART_MATRIX.md | H | Compare direct feeds, templates, dbt/diff/lineage and modern schema matching with matched task/cost; explicit elimination criteria. |
| DATASET_LICENSE_AUDIT.md | C | Keep blocked; item/purpose/action-level rights, third-party and model/annotation terms, retention, reviewer authority. |
| DATASET_PROVENANCE.md | H | Reverify artifacts when authorized, clocks/precision/exposure and hash/terms; MRET exclusion; no blind eligibility from disclosed data. |
| RESEARCH_GAPS.md | H | Preserve 39 historical gaps and scoped G11; add successor IDs for newly found gaps, evidence and accountable owner; no denominator inflation. |
| FEASIBILITY_ANALYSIS.md | H | Measure time and memory only under new scope; account annotation, adjudication, reviewer acquisition, all arms, prep, storage and stop reason. |
| SOURCE_REGISTRY.md | H | Retain blocked S8/S12/S26/S27 and source depth, distinguish source metadata from source validation; recover original v1 if available, protect private locators. |
| EXPERIMENT_REGISTRY.md | H | No run entries until signed protocol, frame, software/seed lock, sealed predictions and independent score; preserve failed attempts. |
| ANNOTATION_PROTOCOL.md | H | Two actual independent readers, blinded packet, exact set and per-axis agreement, prevalence/unknown handling, adjudication and timed rehearsal. |

### Cross-document authority and references

The map already assigns separate owners to logical schema, physical schema, acceptance, trace and disclosure. Preserve that separation. Circular *references* (acceptance cites trace; trace cites acceptance) are legitimate navigation but must not create circular acceptance: choose one normative test definition per ID, one evidence manifest and one approval record; references never close each other. The TRD/decision log dependency is provisional, not approval. Mechanical link/ID checks should cover all paths and source IDs; semantic trace checks should verify that the required observation actually falsifies the requirement. No evidence row may be populated by a proposed test or a document's PASS label. Maintain a single source of truth for normative values: protocol for scientific rules, technical control register for security, decision log for owner approval and execution status for observed work.

Original research records remain immutable. `INPUT_MANIFEST.json` needs a future redacted release counterpart if distribution is ever approved, not a historical overwrite. `THREAT_REVIEW.csv`, `CHECKLIST_RESULTS.csv`, `CLAIM_EVIDENCE_MATRIX.csv`, `RESEARCH_GAPS.csv` and `TRACE.csv` preserve earlier results; add successors and dispositions, never relabel old rows as passed. `BENCHMARK_AND_METHOD.md`, `DATASET_ADMISSION.md`, `IMPACT_AND_ADMISSION.md`, `ENGINEERING_REVIEW.md` and `PRODUCT_AND_SKILLS.md` remain proposal/evidence sources, not approved requirements. Recheck `SOURCE_VERIFICATION.csv`, `SUPPLEMENTARY_SOURCES.csv` and `DATASET_AVAILABILITY_LEDGER.csv` at the point of permitted use. `WORKLOG.md`, `RESEARCH_READINESS_REPORT.md`, `CONTINUATION_PROMPT.md` and `CANONICAL_DOCUMENT_MAPPING.md` are historical/context inputs. Do not expand their original scope.

## 12. Apple M3 8 GB resource and cost feasibility

**All figures below are planning estimates, not measured SeriesWeave performance.** 8 GB unified memory is not equivalent to 8 GiB free application memory. OS, browser, editor and GPU allocations compete. Measure actual baseline. Avoid parallel jobs and memory-heavy background services. The recovered v1 bounds (12 machine-hours, 10 GiB new storage, one job) are not approved; keep them as conservative proposals for owner review. Existing security cap (16 MiB input, 128 MiB expanded, 500k streamed cells, 512 MiB worker, 30 s CPU/60 s wall, 2k entries, 100:1 ratio, 32 KiB text) is a provisional conservative envelope, not an observed performance capacity. Do not raise limits to admit the hero example.

| Workload/profile | Estimated incremental memory | Storage / compute planning | Feasibility recommendation |
|---|---:|---|---|
| Native Python typed parser + small coordinator/SQLite | 0.5–2 GiB combined, parser cap separately 512 MiB | ≤1–3 GiB for environment, fixtures and artifacts; one job | Preferred; validate streamed limits and total host pressure. |
| Sparse TF-IDF/logistic/low-depth boosting | 0.3–1.5 GiB, depends on candidate pairs/features | ≤1–2 GiB cache; proposal ≤30 CPU minutes per arm, record feature cost | Feasible hypothesis, not guarantee. Run sequentially, cap dense arrays. |
| 100k × 384 float32 embedding matrix | 153.6 MB raw (about 146.5 MiB) plus indexing/metadata/model/activations | Cache chunks; vector model storage separately | Raw matrix small, full process peak unknown. Optional. |
| Small frozen encoder/cross-encoder | Approximately 1–3+ GiB additional depending on weights, runtime and batch | 0.3–2+ GiB weights/cache; exact model not selected | Only isolated sequential trial after rights and residual gap; stop before memory pressure. |
| Neural fine-tuning/vision/local LLM | Potentially several GiB, with activation/optimizer and runtime overhead | Model/cache/activations may exceed whole envelope | Defer; no assumed free GPU, no mandatory LLM. Quantization does not guarantee fit. |
| Local API + UI + DB + bounded worker | Roughly 2–3 GiB incremental | Separate frontend/cache and backup; measure | Optional after CLI. Stop editor/browser load if necessary; one worker. |
| Docker VM/shared PostgreSQL/multiple services | Can exceed available headroom | Images, VM and volumes can add several GiB | Do not run concurrently with ML; separate trial only if justified. |
| Team/cloud topology | Existing draft 8 GiB planning base before headroom, not capacity estimate | Compute, database, storage, backup, egress, logs, labor and taxes | Not on laptop by default; explicit separate service budget and qualification. |

Use an incremental target around 3 GiB for core local work pending observed baseline. Record total process-tree RSS/footprint with shared allocation caveat, CPU, wall, memory pressure, swap growth, scratch and free disk. Proposed stop: sustained red pressure 30 s, swap growth >1 GiB from idle, worker footprint >4 GiB for 60 s at whole-study level, or stricter parser cap immediately; owner must reconcile worker vs process-tree measurement and actual platform. A pressure alarm or killed job is a recorded outcome, not a reason to omit failed runs. Do not equate one CPU minute with one elapsed or person minute; define cumulative CPU or wall machine budget explicitly, especially on multicore.

### Human time and project duration

Existing feasibility worksheet: 2 readers × 60 × 5 min = 10 person-hours; at 12 min = 24 hours; 12 disputes × 10 min = 2 hours. Seven arms × two publishers × 20 active min = up to 280 minutes for question time alone. This excludes recruiting qualified readers, rights screening, annotation prep, development data, baseline adapter implementation, independent review and recovery. v1's four independent review hours cannot support double reading under these illustrative times. RP1's 60 total is possible only after a real timed development rehearsal shows it fits. Do not hide independent labor inside developer hours.

The existing roadmap's mandatory P1–P4, P6–P7, P9–P15 planning ranges sum to about 286–600 focused person-hours, excluding P0, optional P5/P8, independent confirmation collection, production qualification, role recruitment and D0/D1. Through P10 alone the corresponding estimate is 196–368 hours plus P0 (up to 60 under RP1), or 256–428 hours if the entire pilot budget is used. At 8–12 hours/week, that is roughly 21–54 weeks through the current P10 scope. These are arithmetic from planning estimates, not promises or actual developer velocity. A one-undergraduate project cannot responsibly promise full production qualification on this schedule.

Proposed scope cap: after a separately authorized successful feasibility screen, aim for a **100–180 focused developer-hour local thin slice**, then reforecast from observed progress. This independent estimate assumes one source format, one target, few bounded transformations, a small baseline/ML comparison, deterministic replay and fault fixtures; excludes shared tenancy, actual deployment, neural work and independent confirmation. If safety cannot fit, narrow features rather than cut controls.

### Financial budget

| Item | Proposed target / limitation |
|---|---|
| Existing MacBook and local open tools | ₹0 recurring development service cost; electricity, internet, device and time are existing/nonzero real resources. |
| Data | ₹0 acquisition only for independently approved lawful sources; rights/annotation/reviewer labor not automatically free. |
| CI / GitHub | Use existing allowed quotas, no billing activation; check plan limits at execution, local test fallback. |
| Optional free compute | Nonessential, only after approval of terms, privacy and data residency; quota/preemption and artifact persistence uncertain. |
| LLM/API | ₹0 requirement; no paid provider in critical path. Local assistance optional and subject to measured fit. |
| Public hosting | Prefer no hosting; a temporary redacted demo is separate. Free service expiration/cold start/storage and billing risk preclude durable audit guarantees. No current provider price quote or provisioned resource. |
| Backups/independent witness | Use owner-approved existing storage if feasible; true independent custody and reviewer time may have cost. If unavailable, narrow assurance and no shared/production claims. |

A zero recurring development budget does not imply zero operational cost or production feasibility. Owner must separately approve any service, data transfer, external compute or expense.

## 13. Revised acceptance criteria proposals

All gates below are **proposed**, not ratified. Criteria for future empirical work require a separate mandate. A documentation fix may prepare a test; it cannot earn a runtime gate.

| Gate | Required evidence and measurable pass conditions | Stop / non-pass |
|---|---|---|
| D1 correction | All 61 paths reviewed, proposed fixes mapped to IDs, immutable research preserved, unresolved decisions named, source status/citation scope explicit; no data or code execution. | Changed research blob, missing provenance, fabricated approval or unexplained private disclosure. |
| P0 preflight | Owner-signed protocol and rights/roles; independent steward; lawful candidate frame, locked baseline plan, separate clocks and resource caps; approved pilot security prerequisites. | Any missing role, rights, authority, comparator or clock. Do not begin work. |
| P0 access/eligibility | Under proposed RP1: screen by 12 person-hours, cumulative check at 24, stop by 60; 60 eligible blocks, 30/30 across two withheld producer roles, six disjoint components, ≥12 natural ambiguity and ≥12 adjudicable conventional-failure intersection if ratified. Record complete inclusion flow and practical direct-feed control. | Insufficient fresh frame, unsupported truth, baseline suffices, rights/access failure, exposure, exhausted clock. Do not replace difficult blocks. |
| P0 exploratory learning | At equal signed question/time budget, ≥4 net correct nonempty sets vs development-locked conventional comparator, positive net both producers, independent matched scorer lift; disclose strongest observed control and matched no-learning route. Count correct no-match, wrong accepts, abstentions and omissions. | No attributable gain, more wrong accepts, missing truth or unequal assistance. Retire/narrow AI hypothesis; no population significance. |
| P0 staged replay | Independent audit of nonempty staged set per producer, ≥1 verified changed output across study, zero silent ready errors and no missing required scope; exact historical and duplicate/recovery oracle on declared fixtures. | Any unverified scope, unsafe state, hidden intervention or silent error; no go decision. |
| Product fit | Permissioned maintainer demonstrates recurring unresolved exception and compares existing workflow to prototype; measure correct affected scope, time and errors, retain negative feedback. | No recurring value or simpler route adequately solves it. |
| P1–P3 bounded local core | Pinned clean native environment; two deterministic rebuilds; supported-file extraction and typed golden cases all exact; above-cap rejection explicit; independent scope/denial tests; direct routes and solver reproducible. | Silent truncation, invalid conversion/forced mapping, memory/clock breach or unqualified sandbox. |
| P4 fitted scorer | Full run manifests, legal development labels, held-out disjoint calibration/locked test; matched gain and ablations under approved protocol; review-only unless confidence qualified. | Leakage, null/negative gain, unsupported set probability or resource failure; no neural expansion by default. |
| P6–P9 history and publication | Every declared cutoff matches independently computed digest; exact replay of late/duplicate cases; all applicable I1–I7 fault oracles and threat checks, no unauthorized/partial effects, verified restore. | Any silent incorrect history, wrong ready state, replay or restore failure; disable affected operation. |
| Local demonstration | One admissible real/fixture case, one rejection/unknown, one verified correction and unchanged descendant, late receipt, crash/retry and old cutoff; clear labels for simulated roles and data scope; permissioned presentation. | Cannot explain evidence chain, simulated role claimed independent, restricted output or unverified claims. |
| Optional shared deployment | Separate approval; actual PostgreSQL/role matrix, real cross-tenant negative tests, independent witness and recovery, verified cost/workload. | Any unauthorized byte/metadata, unresolved high impact control, unstaffed response, unapproved spend. |
| Confirmatory C | Independently powered, prospectively frozen fresh publisher design; signed primary comparator, risk/coverage/margin and cluster-aware inference. Practical margin rule explicitly selected. | Pilot truth reused, too few independent producers, unsupported inference or missing evidence. |
| Production D | Independently reviewed enabled surface, per-stratum risk/coverage and approved SLOs, adequate independent audit denominators, rights/restore/incident readiness and operational funding. | A small local pass or missing operational evidence is not a production pass. |

### Proposed measurable engineering targets for a narrow local workload

These are **initial candidate acceptance targets for owner review**, not performance estimates or results. Freeze workload before measurement: up to 16 MiB compressed input within all expanded/cell limits, one worker, one local user, representative small fixtures with 1k/10k/100k and near-cap elements, candidate universe and history depths explicitly bounded; cold and warm runs reported separately. Keep failure and excluded legitimate workloads in coverage. Do not require near-cap files to succeed if conservative resource limits stop them; supported size must be stated from measurements.

- Parser: every supported golden case exact typed span/value/unit; every prohibited fixture rejected or isolated with no execution/egress/leak. Current proposed CPU/wall/memory limits remain hard maximums pending sign-off; report timeout and unsupported input separately.
- Replay: 100% equality on declared independent golden fixtures, including known unknowns/tombstones. Example generated test family: 100 deterministic seeds × late/duplicate/reversed/conflicting schedules; report actual distinct schedules, not claimed independent production trials.
- Publication: every injected transition and recovery checkpoint tested; at most one valid successor; zero unauthorized complete reads/effects; lost response resolves durable operation; no invalid nonce or stale policy commit.
- Resource: target ≤3 GiB incremental peak for local core, no unrecorded cap exceedance, stop on approved pressure/swap limits. Candidate budget ≤10 GiB new disk, with explicit free-space reserve; measure before accepting.
- Interaction: illustrative p95 ≤2 seconds for local metadata view and ≤5 seconds for a bounded comparison after parsing, only on signed workload; separately report parse/first load/large-case time, p50/p95/p99 and sample counts. At least 30 repeated measurements per declared condition as descriptive timing, not statistical generalization. Revisit targets after discovery; no artificial benchmark tuned to pass.
- Restore: proposed local target no lost committed metadata or retained evidence under modeled process crash; explicitly different disk-loss RPO depends on backup frequency. Candidate RTO ≤15 minutes for small local snapshot, subject to witnessed timed drill; do not promise RPO=0 for physical loss without synchronous separate durable copy.
- Reproducibility: a distinct operator uses the locked permitted package and fixture manifest, reconstructs report counts/digests and all disclosed failures without oral fixes. Model numeric tolerances must be prospective where platform nondeterminism is unavoidable.
- Security: zero restricted canary markers in approved telemetry sinks, zero unexpected unauthorized effects in all declared enabled negative fixtures, current critical vulnerability disposition and independent reviewer. Never interpret 0 observed as proof of 0 risk.

## 14. Owner decision checklist (do not sign on owner's behalf)

Each item needs a dated decision ID, signer(s), reviewed artifact digest, scope, expiry and reversal trigger. A checkbox in this audit is not approval.

- [ ] O01 — Confirm that current authorization remains corrective documentation review only; no P0 and no merge/public distribution until separately requested.
- [ ] O02 — Choose first user and narrow workflow: small statistical CSV/XLSX pair, single target, bounded transformation and registered output; exclude raw MRET or explicitly choose later independent streaming study.
- [ ] O03 — Define evidence of recurring maintainer need and acceptable simpler baseline; agree stop/narrow criteria if deterministic route wins.
- [ ] O04 — Disposition of recovered v1 vs RP1: acknowledge no authenticated historical freeze, preserve both, choose new prospective protocol and all explicit amendments.
- [ ] O05 — Choose fresh agency-wide blindness vs narrower disjoint-family scope; sign frame, exposure and selection rules, layout requirement and attrition policy.
- [ ] O06 — Ratify full conventional route suite, exact comparator selection, candidate/feature information boundaries and development/tuning/calibration/test splits.
- [ ] O07 — Ratify eligibility counts, exact primary endpoint, correct no-match, wrong-ready/stage definitions and practical gain/stop margins; separate confirmation and operational thresholds.
- [ ] O08 — Choose fixed human review question and time budgets, independent score-only and adaptive comparisons, question carryover rule, loss weights and unsupported-probability policy.
- [ ] O09 — Ratify person/machine/wall/storage clocks, memory and parser bounds, access and cumulative checkpoints; plan for exhausted budget.
- [ ] O10 — Appoint actual independent data steward, two qualified blinded readers, adjudicator, science reviewer and rights reviewer; conflict and confidentiality checks; confirm availability/time/cost. No agent persona substitution.
- [ ] O11 — Approve item-specific data use/retention and licensing, third-party restrictions, permitted model weights/annotations and withdrawal; default deny. Keep code license and scholarly attribution separate.
- [ ] O12 — Decide each ADR-001–012 after its evidence; agree native sandbox mechanism, SQLite scope, optional SQL BLOB approach and no shared access by default.
- [ ] O13 — Define authorized transformation operators, consumer inventory, suppression protections, publication/revocation linearization and role separation; choose independent witness and signing custody.
- [ ] O14 — Approve risk tolerance, workload, resource targets, backup/restore objectives, private incident reporting/response and applicable control qualification; name independent security/publication reviewer.
- [ ] O15 — Decide branch protection, evidence retention, safe artifact/fixture allowlist and future redacted release process. No historical rewrite.
- [ ] O16 — Authorize optional neural, retrieval/LLM, orchestration or infrastructure only with distinct measured unmet need; no paid API or cloud dependency.
- [ ] O17 — Decide maximum project hours/weekly availability and stage reforecast; acknowledge recruitment and review labor are not guaranteed free.
- [ ] O18 — Approve portfolio demonstration/public claims only when backed by reproducible evidence and permitted data; AEGIS remains current flagship until a comparative evidence review.

## 15. Comparison with AEGIS and internship/portfolio assessment

### 15.1 Verified baseline for comparison

AEGIS main was independently read and pinned at `03d39a404e9a2b674528649fa1293a8f1f993b1c` (V). The README and five selected result/decision files were inspected. The measurements below are **reported in those files** (R), not rerun in this audit. They are controlled, often single-host studies, not production or human-efficacy results. Do not compare raw percentages across tasks.

| Evidence dimension | AEGIS at pinned checkpoint | SeriesWeave at pinned checkpoint |
|---|---|---|
| Runnable software | Native demo/replay, actual HTTP services, OTel and controlled integrations described; code and evidence linked | No implementation or runtime |
| Controlled acceptance | Controlled release report: 24/24 cases, 12/12 eligible correct service leads, 8/24 required abstentions, 26/26 historical reconstructions | No measured case |
| Diagnostic result | 60/60 first dispositions in controlled study, 28/28 eligible leads, 64/64 restored decisions; single-operator, same host | No model or scored output |
| Transfer/negative evidence | Five-graph replication: raw rank 50/50 but only 40/50 eligible correct issued leads; first decisions 130/150; 10 shared-wait misattributions and 10 weak missed incidents; experimental rule offline | No transfer or failure experiment yet |
| Advanced AI studies | Two P7 bounded studies, three seeds, neither primary interval excluded zero; defaults retained | No independently fitted score or calibration |
| Real integration | Real local Prometheus/Grafana and owned GitHub deployment observations described; simulated/controlled boundaries explicit | None |
| External validation | Independent scientific/human validation and public qualification remain open | All study and product evidence open |
| Research differentiation | Reliability, diagnostic abstention, recovery, empirical failure disclosure | Potential cross-source semantic reconciliation, temporal data and fixed-cost review; unproven |
| Operational safety | Tested bounded paths and limitations documented | Seven invariants and 36 threats are proposals; no test evidence |

AEGIS sources: [README](https://github.com/rajaryan1111/aegis-ai-reliability/blob/03d39a404e9a2b674528649fa1293a8f1f993b1c/README.md), [controlled study](https://github.com/rajaryan1111/aegis-ai-reliability/blob/03d39a404e9a2b674528649fa1293a8f1f993b1c/research/experiments/controlled/RESULTS.md), [diagnostics](https://github.com/rajaryan1111/aegis-ai-reliability/blob/03d39a404e9a2b674528649fa1293a8f1f993b1c/research/experiments/diagnostics/RESULTS.md), [replication failure](https://github.com/rajaryan1111/aegis-ai-reliability/blob/03d39a404e9a2b674528649fa1293a8f1f993b1c/research/experiments/replication/RESULTS.md), [stack](https://github.com/rajaryan1111/aegis-ai-reliability/blob/03d39a404e9a2b674528649fa1293a8f1f993b1c/research/experiments/stack/RESULTS.md), [P7](https://github.com/rajaryan1111/aegis-ai-reliability/blob/03d39a404e9a2b674528649fa1293a8f1f993b1c/docs/P7_ADVANCED.md).

**Assessment:** AEGIS wins today on demonstrated engineering and empirical evidence. SeriesWeave could provide a stronger differentiated data/ML story if it establishes lawful external publisher evaluation, real independent review, attributable learned improvement and reproducible temporal/impact/recovery results. That is conditional potential, not an achievement or numerical project rating. Neither repository currently justifies a universal production-readiness or scientific superiority claim. The key lesson from AEGIS is that an impressive ranking metric can fail the actual decision and safety gate. SeriesWeave must measure exact accepted sets and wrong-ready outcomes, not merely pairwise ranking.

### 15.2 Relevance to internship roles

This is a hiring-manager-style assessment of the planned work, not current hiring eligibility, recruiter feedback, job availability or a guarantee of shortlisting. Strong industry portfolios demonstrate a specific real problem, implementation, testable results, failure disclosure, approachable demo and an engineer who can defend trade-offs.

| Role | Potential fit after evidence | What a serious interviewer should see |
|---|---|---|
| Data Engineer | Very high | Typed ingest, schema drift, SQL point-in-time history, late/duplicate handling, lineage, exact reconciliation and quality controls. |
| Backend Engineer | Very high | Idempotency, scoped API, constraints, atomic state, fault-injection, recovery, performance and authorization. |
| Applied AI Engineer | High conditional | Real analyst task, baseline vs learned decision, human budget, evidence-grounded outputs and safe fallback. |
| ML Engineer | High conditional | Independently fit scorer, lawful group split, ablations, calibration, failure strata, reproducible train/inference and deployment limits. |
| AI Engineer | High conditional | Model justified by empirical residuals; useful application with bounded action and actual evaluation, not model wrapper. |
| MLOps Engineer | High conditional | Reproducible data/model/policy registry, monitoring, shadow/rollback and artifact withdrawal; actual run and failure evidence. |
| GenAI Engineer | Moderate conditional | Only if optional RAG/LLM solves measured evidence retrieval problem with grounding, refusal, injection and cost tests. Otherwise don't market as GenAI. |
| Agentic AI Engineer | Moderate to low initially | A real read-only constrained workflow and recovery/evaluation benefit, not LangGraph import or autonomous multi-agent simulation. |

For a student targeting software/AI internships, a focused project that can be explained deeply is more valuable than a second broad project with many unimplemented modules. Keep AEGIS on resume now; SeriesWeave may be described accurately as a private research/design project only if desired and permitted. Do not replace a proven flagship with documentation or list research proposals as implemented features.

### 15.3 Most compelling eventual demonstration (proposal)

A two-to-three-minute local narrative:

1. Show one lawful small release pair with displaced coordinates and a corrected measurement; identify unit/definition spans and show direct-baseline candidate vs optional qualified model's alternative.
2. Show an incompatible same-label case or unresolved match and explicit hold, not forced automation. Show reviewer question and exact provenance if authorized.
3. Reconstruct the report as accepted before correction and current approved view; show one late receipt that changes no old history.
4. Show two registered downstream outputs: one independently verified changed and one unchanged by cancellation/precision, plus an unknown/unregistered consumer outside claim. Explain why reachability is not causality.
5. Stage the typed correction privately, reject stale approval or wrong parent, simulate crash/retry, show one committed successor and historical digest unchanged. Label fixture and simulated identities; real independent approval must be genuine if claimed.
6. Show concise evidence page: comparator gain or null, full denominator, errors, coverage, review minutes, resource peak, fault tests, exact SHA and reproduction command. No public restricted data.

### 15.4 Resume achievements only after demonstrated

Examples with placeholders; never fill with target values or copied AEGIS numbers:

- Reconciled `[n]` independently reviewed statistical release mappings across `[p]` producers; improved exact accepted-set count by `[paired delta]` versus `[locked comparator]` at `[review budget]`, with `[wrong accepts/coverage]` and documented limits.
- Built revision-aware ETL and temporal replay over `[n]` lawful editions; reproduced `[m/m]` declared historical cutoffs against an independent oracle under late/duplicate deliveries on an 8 GB M3.
- Implemented bounded review and atomic publication with `[m/n]` declared fault/denial cases, `[observed peak]` memory and `[restore result]`; distinguish simulated and shared qualification.
- Reproduced `[specific model/negative result]` under a frozen manifest and documented why `[neural/LLM approach]` was rejected or retained; include approved evidence link.

Interview topics: exact identity vs semantic equivalence; valid time vs receipt/transaction time; direct feed vs ML; pair scores vs set assignment; calibration under group shift; sample independence and zero-failure confidence; cancellation vs graph reachability; transaction/outbox/inbox semantics; idempotency after lost response; stale policy and nonce races; parser sandbox vs subprocess; rights/retention and restore; memory profiling on unified memory; why no Kubernetes or agent autonomy. Be able to derive logistic gradient, explain assignment complexity, and reconstruct a bug with tests.

## 16. Prioritized improvement roadmap

**This is a proposal for owner review, not authority to start.** The current action is only to consider this report and, if explicitly requested, correct documentation. No code or data processing is authorized by the existence of the roadmap.

| Order | Work package | Exit / dependency | Estimated planning effort |
|---|---|---|---|
| 0 | Preserve checkpoints, receive independent audit | Confirm exact heads and private scope; no merge | Completed Git desk checks; no project mutation |
| 1 | Resolve F01–F05, F12 and F24 | Owner chooses narrow product, prospective protocol, independent roles, lawful source policy, budget and stop criteria | 4–12 owner/reviewer hours proposed; recruitment/rights delays unknown |
| 2 | Correct documentation only if explicitly authorized | Update canonical contracts, risk/trace successors, status and decision ledger; no unapproved fields filled | 8–16 focused hours estimated; validate full diff and links |
| 3 | Owner review of revised blueprint | Separate signed preflight mandate; no P0 if any critical prerequisite absent | Separate decision, no automatic start |
| 4 | Future bounded P0 screen | Authorized access/eligibility checks and development rehearsal by agreed clock; stop on missing frame, staff, conventional sufficiency or safety | RP1 draft ≤60 total person-hours; feasibility unknown |
| 5 | Future conventional and learned pilot | Same locked evidence and review budget; honest go/stop results | Within approved P0 envelope, not extra hidden time |
| 6 | If pilot supports product, separate thin local build | Small inert parser, typed facts/SQLite, direct matching, optional retained scorer, history and registered impact | Part of proposed 100–180 focused developer-hour cap, reforecast |
| 7 | Local review/publication/recovery proof | Typed transform, scoped approval, manifest, exact replay, failure schedules and independent oracle | Within narrowed build only if safe; shrink feature set otherwise |
| 8 | Portfolio demo and reproducibility | Permitted offline case, results/limits, independent reproduction and interview-ready documentation | No public deployment required |
| 9 | Optional research tracks | Representation, calibration, active learning or RAG only against measured residuals; new signed data/compute plan | Unscheduled until justification |
| 10 | Independent confirmation/shared qualification | Fresh powered cohort and/or PostgreSQL team controls, funding and independent response; separate decisions | Unknown and not guaranteed on student budget |

### Codex handoff requirements

If the owner explicitly authorizes a documentation-only correction pass, Codex should first verify the exact research and documentation refs, clean/dirty local state and authorized target branch without editing. Treat this report as a proposal and correction register, not owner approval. Resolve the discrepancy between any new evidence and this report by quoting pinned source and preserving prior result. Produce a proposed change ledger mapping F/SV IDs to affected paths, decision owner and tests; prioritize blockers before rewriting peripheral files. Do not populate empirical EV slots. Do not modify original research files, force-push, merge PR #1, fetch sealed data, install packages, run feasibility work or provision infrastructure. Stop for owner decision before any phase transition. No external submission or public repository change is implied.

## 17. Final pre-implementation readiness assessment

| Gate dimension | Current disposition | Evidence to advance |
|---|---|---|
| Git preservation | VERIFIED (pinned objects) | Maintain checkpoint and review any delta |
| Documentation inventory | VERIFIED (59 + 2) | Correct critical and high issues; independent semantic review |
| Research provenance | PARTIAL / BLOCKED | Verify recovered originals and rights where obtainable; acknowledge historical freeze gap |
| Product case | OPEN | Permissioned recurring maintainer need and fair alternatives |
| Scientific protocol | BLOCKED | Signed prospective v1/RP1 reconciliation, full baseline and endpoints |
| Independent reviewers | BLOCKED | Real staffed roles, custody, time and conflicts |
| Blind dataset | BLOCKED | Signed lawful fresh frame and exposure audit |
| Runtime security and recovery | NOT EVALUATED | Minimal approved pilot containment first; full enabled-control proof before release |
| Hardware/financial feasibility | NOT EVALUATED | Actual bounded M3 measurements and approved scope |
| Model effectiveness | NOT EVALUATED | Matched held-out comparison and calibration; disclose nulls |
| Production/shared service | NOT EVALUATED | Separate operational, legal, security, resource and restore qualification |
| Portfolio superiority to AEGIS | NOT ESTABLISHED | Reproducible project evidence compared on task-relevant dimensions |

**Final verdict: NOT READY.** The status is not a rejection of the problem or the value of the documentation. It means the required evidence, rights, protocol and independent authority to begin P0 have not been established. The narrow owner-review discussion can proceed, but no phase, ADR, threshold or deployment is approved. The correct next action is a documentation correction and owner decision process, not coding or training. A fresh preflight review may change the verdict after independently verifiable prerequisites are satisfied.

## 18. Source and evidence registry

### A. Pinned repository evidence

All paths are private unless separately authorized. URLs use fixed commit identifiers where possible. These sources were read through GitHub's authorized repository interface; they establish document contents and reported observations, not independently executed measurements.

| ID | Source | Evidence scope |
|---|---|---|
| G1 | [Research commit](https://github.com/rajaryan1111/seriesweave/commit/bb4106c7d7899fba506bb6bffcdbffb22de6f0a1) | Exact ref, tree and ancestry |
| G2 | [Documentation commit](https://github.com/rajaryan1111/seriesweave/commit/8ffef093dbcb659bb2bbfc5055865ae4f4e51546) and [PR #1](https://github.com/rajaryan1111/seriesweave/pull/1) | Draft status, compare counts and all added paths |
| G3 | [Canonical mapping](https://github.com/rajaryan1111/seriesweave/blob/bb4106c7d7899fba506bb6bffcdbffb22de6f0a1/research/continuation-2026-12-16/CANONICAL_DOCUMENT_MAPPING.md) | 59 mapped paths and status classes |
| G4 | [Pre-implementation audit](https://github.com/rajaryan1111/seriesweave/blob/8ffef093dbcb659bb2bbfc5055865ae4f4e51546/docs/governance/PRE_IMPLEMENTATION_AUDIT.md) | Prior drafting-agent desk results; not independently executed |
| G5 | [Decision log](https://github.com/rajaryan1111/seriesweave/blob/8ffef093dbcb659bb2bbfc5055865ae4f4e51546/docs/governance/DECISION_LOG.md) | Twelve proposed ADRs and owner decisions |
| G6 | [Protocol reconciliation](https://github.com/rajaryan1111/seriesweave/blob/8ffef093dbcb659bb2bbfc5055865ae4f4e51546/docs/research/EXPERIMENT_PROTOCOL.md) and [RP1](https://github.com/rajaryan1111/seriesweave/blob/bb4106c7d7899fba506bb6bffcdbffb22de6f0a1/research/continuation-2026-12-16/BENCHMARK_AND_METHOD.md) | v1 transcription, prospective RP1 rules; historical originals unverified |
| G7 | [Methodology](https://github.com/rajaryan1111/seriesweave/blob/8ffef093dbcb659bb2bbfc5055865ae4f4e51546/docs/research/RESEARCH_METHODOLOGY.md), [benchmarks](https://github.com/rajaryan1111/seriesweave/blob/8ffef093dbcb659bb2bbfc5055865ae4f4e51546/docs/research/BENCHMARKS.md), [annotation](https://github.com/rajaryan1111/seriesweave/blob/8ffef093dbcb659bb2bbfc5055865ae4f4e51546/docs/research/ANNOTATION_PROTOCOL.md) | Arm ladder, sampling and independent label design |
| G8 | [Acceptance](https://github.com/rajaryan1111/seriesweave/blob/8ffef093dbcb659bb2bbfc5055865ae4f4e51546/docs/governance/ACCEPTANCE_CRITERIA.md) and [trace](https://github.com/rajaryan1111/seriesweave/blob/8ffef093dbcb659bb2bbfc5055865ae4f4e51546/docs/governance/REQUIREMENTS_TRACEABILITY_MATRIX.md) | 72 tests and 72 blank observed slots counted |
| G9 | [Threat CSV](https://github.com/rajaryan1111/seriesweave/blob/bb4106c7d7899fba506bb6bffcdbffb22de6f0a1/research/continuation-2026-12-16/THREAT_REVIEW.csv) and [security controls](https://github.com/rajaryan1111/seriesweave/blob/8ffef093dbcb659bb2bbfc5055865ae4f4e51546/docs/technical/SECURITY.md) | 36 exact text matches across control/check/residual; no runtime proof |
| G10 | [Rules](https://github.com/rajaryan1111/seriesweave/blob/8ffef093dbcb659bb2bbfc5055865ae4f4e51546/docs/canonical/RULES.md), [runtime](https://github.com/rajaryan1111/seriesweave/blob/8ffef093dbcb659bb2bbfc5055865ae4f4e51546/docs/technical/SYSTEM_DESIGN.md), [schema](https://github.com/rajaryan1111/seriesweave/blob/8ffef093dbcb659bb2bbfc5055865ae4f4e51546/docs/technical/DATABASE_SCHEMA.md) | I1–I7, state machine, logical/physical proposals |
| G11 | [Admission](https://github.com/rajaryan1111/seriesweave/blob/bb4106c7d7899fba506bb6bffcdbffb22de6f0a1/research/continuation-2026-12-16/DATASET_ADMISSION.md), [ledger](https://github.com/rajaryan1111/seriesweave/blob/bb4106c7d7899fba506bb6bffcdbffb22de6f0a1/research/continuation-2026-12-16/DATASET_AVAILABILITY_LEDGER.csv) | 25 rows/zero blind eligibility, reported example values, caps and scope |
| G12 | [License audit](https://github.com/rajaryan1111/seriesweave/blob/8ffef093dbcb659bb2bbfc5055865ae4f4e51546/docs/research/DATASET_LICENSE_AUDIT.md) and [source registry](https://github.com/rajaryan1111/seriesweave/blob/8ffef093dbcb659bb2bbfc5055865ae4f4e51546/docs/research/SOURCE_REGISTRY.md) | Scoped historical rights and unresolved original records |
| G13 | [Research checklist](https://github.com/rajaryan1111/seriesweave/blob/bb4106c7d7899fba506bb6bffcdbffb22de6f0a1/research/continuation-2026-12-16/CHECKLIST_RESULTS.csv), [source records](https://github.com/rajaryan1111/seriesweave/blob/bb4106c7d7899fba506bb6bffcdbffb22de6f0a1/research/continuation-2026-12-16/SOURCE_VERIFICATION.csv), [supplementary records](https://github.com/rajaryan1111/seriesweave/blob/bb4106c7d7899fba506bb6bffcdbffb22de6f0a1/research/continuation-2026-12-16/SUPPLEMENTARY_SOURCES.csv) | Inventory counts and historical status; individual external corpus not fully checked |
| G14 | [Roadmap](https://github.com/rajaryan1111/seriesweave/blob/8ffef093dbcb659bb2bbfc5055865ae4f4e51546/docs/governance/MASTER_ROADMAP.md) and [performance](https://github.com/rajaryan1111/seriesweave/blob/8ffef093dbcb659bb2bbfc5055865ae4f4e51546/docs/technical/PERFORMANCE_REQUIREMENTS.md) | Planning ranges, no measurements |
| G15 | [AEGIS pinned tree](https://github.com/rajaryan1111/aegis-ai-reliability/tree/03d39a404e9a2b674528649fa1293a8f1f993b1c) and reports linked in §15 | Recorded comparative evidence; no independent rerun |

### B. Independently checked external references (selected, 16 Dec 2026)

Use these sources as direct prior-art/official capability evidence, not as claims of reproduced results, license clearance or exhaustive literature search. The audit located publisher documentation and primary abstracts/landing pages; it did not conduct full-text replication or a complete source-by-source review of all 144 recorded entries.

| ID | Primary or official reference | Supported claim and limit |
|---|---|---|
| E1 | [ALFRED, Federal Reserve Bank of St. Louis](https://alfred.stlouisfed.org/) | Historical vintage access exists; does not establish universal spreadsheet semantics. |
| E2 | [dbt snapshots documentation](https://docs.getdbt.com/docs/build/snapshots) | Existing type-2 row-history mechanism; no benchmark here. |
| E3 | [Microsoft: Compare two workbook versions](https://support.microsoft.com/en-gb/excel/compare-two-versions-of-a-workbook-by-using-spreadsheet-compare) and [Spreadsheet Inquire](https://support.microsoft.com/en-us/excel/compare-workbooks-using-spreadsheet-inquire?ad=us&ns=excel&rs=en-us&ui=en-us&version=19) | Cell-level comparison and relationship tools already exist. Avoid claiming Excel lacks all lineage/impact functionality. |
| E4 | [OpenLineage column lineage facet](https://openlineage.io/docs/spec/facets/dataset-facets/column_lineage_facet/) | Existing lineage metadata; declared edge does not establish actual numeric change. |
| E5 | Koutras et al., *Valentine: Evaluating Matching Techniques for Dataset Discovery*, ICDE 2021, [IEEE](https://ieeexplore.ieee.org/abstract/document/9458921), [preprint](https://arxiv.org/abs/2010.07386) | Schema-matching benchmarks and reference methods; exact package configuration still to qualify. |
| E6 | [StatSheets: dataset and reproducibility kit for spreadsheet table understanding](https://zenodo.org/records/21975228), CIKM 2026 companion record | 737 annotated sheets, 818 table ranges as described by dataset landing page; exact versioned license and raw workbook rights separate. |
| E7 | Geifman & El-Yaniv, *Selective Classification for Deep Neural Networks*, NeurIPS 2017, [abstract](https://papers.neurips.cc/paper_files/paper/2017/hash/4a8423d5e91fda00bb7e46540e2b0cf1-Abstract.html) | Existing selective-risk/coverage methods; no direct guarantee under SeriesWeave shift. |
| E8 | Guo, Pleiss, Sun & Weinberger, *On Calibration of Modern Neural Networks*, ICML 2017, [PMLR](https://proceedings.mlr.press/v70/guo17a) | Temperature scaling is established; no evidence of calibrated set probabilities here. |
| E9 | [AWS Prescriptive Guidance: transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) | Dual-write risk and consumer idempotency; not universal exactly-once. |
| E10 | [Stats NZ copyright policy](https://www.stats.govt.nz/about-us/copyright/) | CC BY 4.0 general policy with specific exclusions, not item-level approval. |
| E11 | [ONS licensing guidance](https://www.ons.gov.uk/methodology/geography/licences) | General OGL reuse context with conditions; actual trade workbook rights need item review. |
| E12 | [OWASP File Upload Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html) | Layered type/size/storage/validation controls. |
| E13 | [OWASP WSTG: CSV Injection](https://wstg.owasp.org/latest/11-Injection/12-CSV_Injection/) | Spreadsheet consumer interpretation risk. |
| E14 | [PostgreSQL 18 row security policies](https://www.postgresql.org/docs/18/ddl-rowsecurity.html) | RLS semantics and role concerns; actual shared profile unqualified. |
| E15 | [PostgreSQL 18 transaction isolation](https://www.postgresql.org/docs/18/transaction-iso.html) | Isolation and serialization behavior; requires full retry and predicate checks. |
| E16 | Mei et al., *Representing Temporal Attributes for Schema Matching*, KDD 2020, [ACM DOI](https://doi.org/10.1145/3394486.3403115) | Temporal representation/autoencoder matching predates SeriesWeave. |
| E17 | Fan et al., *Semantics-aware Dataset Discovery from Data Lakes with Contextualized Column-based Representation Learning*, PVLDB 2023, [publication](https://www.vldb.org/pvldb/vol16/p1726-fan.pdf) | Starmie contextual embeddings/table union search prior art; not same as revised semantic equivalence. Only publication search metadata/abstract considered here. |
| E18 | *Magneto: Combining Small and Large Language Models for Schema Matching*, [preprint](https://arxiv.org/abs/2412.08194) | Retrieval/reranking architecture is not novel. |
| E19 | Li et al., *Correspondences as Decisions: JevNexus for Decision-Centric Schema Matching*, October 2026, [arXiv](https://arxiv.org/abs/2610.09487) | Recent bounded decision-centric schema matching directly challenges broad decision/reranking novelty; preprint, not independently reproduced. |
| E20 | ONS [trade publication tables](https://www.ons.gov.uk/economy/nationalaccounts/balanceofpayments/datasets/uktradegoodsandservicespublicationtables/current), [BOQM archived series](https://www.ons.gov.uk/economy/nationalaccounts/balanceofpayments/timeseries/boqm/mret/previous), [BPBN archived series](https://www.ons.gov.uk/economy/nationalaccounts/balanceofpayments/timeseries/bpbn/mret/previous) | Official pages corroborate correction notice and affected series; no re-download or rehash of original data, no independent exact numerical/timestamp reconstruction. |
| E21 | [CC BY 4.0 deed](https://creativecommons.org/licenses/by/4.0/deed.en) | Attribution/change/rights requirements; not evidence of grant on a particular workbook. |
| E22 | [OWASP SQL Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet) | Parameter binding/allowlist principles; no SeriesWeave implementation. |

**External verification follow-up:** E16/E18/E19 directly corroborate the repository's prior-art concern about temporal matching and decision/reranking novelty. E20 independently corroborates the existence of the July 16 correction notice for BOQM/BPBN; it does not confirm the historical file hashes, exact 980.534-second difference or numeric values. S8, S12, S26, S27 remain recorded direct-access failures in the repository's historical source audit; no claim here that those failures have been resolved. The entire bibliography and private evidence corpus must still be reviewed as authorized. The audit intentionally does not use external URLs to access sealed evaluation material.

---

**END OF INDEPENDENT REVIEW. Final disposition: NOT READY.**

**Required next decision:** owner review of the blocker register and a narrowly scoped, explicitly authorized documentation correction pass. Do not begin P0, implementation, training, deployment, infrastructure, or public release on the basis of this report.
