# Pathway C engineering charter

SeriesWeave · 16 December 2026 · Private proposal for owner review

**Decision requested.** Approve a separate private engineering track and, if the [entry conditions](PATHWAY_C_DECISIONS.md) are met, authorize E1 alone. The owner has selected the direction and authorized drafting only. Implementation, training, data admission and P0 remain closed. O03–O18 and all ADRs remain undecided.

**Plan at a glance.** The first 10–16 hours would show why a changed region and an unchanged total can both be correct. E1 is a local preview on original typed constants. Seven milestones target 100–162 developer hours on an 8 GB M3 with ₹0 recurring services. If training is unjustified or unavailable, retain the 80–130 hour deterministic prototype and mark the learning milestone excluded. These are estimates. The engineering path cannot satisfy P0, an independent validation claim or the release gate.

[Milestones and acceptance](PATHWAY_C_ROADMAP.md) · [Quality, hardware and research boundaries](PATHWAY_C_QUALIFICATION.md) · [Owner checklist](PATHWAY_C_DECISIONS.md)

## The decision a maintainer needs to make

A publisher replaces a statistical release after a monthly report was circulated. Some columns moved. A unit changed. A regional value changed but offsetting changes left a published total unchanged. Should the maintainer revise every downstream report, just one, or wait for evidence? A cell diff cannot establish the answer by itself.

SeriesWeave should produce an auditable **review list**. A reporting analyst needs the affected outputs and their causes. A reviewer needs the prior accepted view, proposed replacements and grounds for each hold. The initial user is one maintainer. A single operator can simulate role transitions privately. Real independent approval requires distinct people. Demand, analyst time savings and willingness to adopt remain unknown.

1. Compare two bounded editions of one recurring report against one versioned target dictionary and a registered output list. Bind permissions, content identity and the information cutoff first.
2. Detect added, removed, moved, renamed and retyped fields. Separate format changes from changes in definition, coverage, unit or denominator. An unexplained change can require review without proving publisher error.
3. Try stable identities and documented mappings. Rank only compatible alternatives. Display the source span, relevant contract, competing choices and reasons to abstain. Never silently convert an unknown into zero or an unmatched counterpart.
4. Recompute registered dependants. Distinguish reachable, demonstrably changed, unchanged at declared precision and unresolved outcomes. Show outside-scope consumers as unknown.
5. Preview the proposed state against the prior accepted cutoff. Simulate a guarded local commit only after the reliability milestone. Replay, retry or append a compensating correction. No live delivery.

## Product boundary

| Capability | Private engineering MVP · E1–E7 | Complete local research flagship | Optional and separately gated |
| --- | --- | --- | --- |
| Inputs | Two original bounded UTF-8 CSV fixtures, one dictionary, one report and an explicit inventory. E1 starts with typed records. | Permissioned recurring exception, approved versions and evidence from multiple lawful producers. | Workbooks, archive adapters, fetchers, additional domains. |
| Semantics | Typed periods and units, schema differences, deterministic routes, assignment, holds and documented conversions. | Independently reviewed crosswalks, split and merge evidence, contested revisions and wider challenge strata. | New transformation languages only for a demonstrated gap. |
| Learning | From-scratch advisory B4 challenger only with separate fit permission and residual need. Deterministic prototype remains useful if blocked. | Fair comparison, calibration where supported, ablations, signed evaluation, monitored withdrawal and negative results. | B5, neural transfer, retrieval or agents only on demonstrated residuals. |
| Time and effects | Full-key history, exact cutoff replay, registered graph and explicit unknowns. | Independent rebuild and effect audit over real revisions, correction notices, withdrawal and policy change. | Shared multi-target operation. |
| Safety and recovery | Local transaction, interruption, retry, simulated roles and rights, local snapshot restore. | Qualified input isolation, independent evidence, recovery and revocation custody for every claimed surface. | External delivery, service SLOs, replicated storage and disaster recovery. |
| Evidence | Offline CLI and readable report, repeatable by the author, with costs, failures and excluded claims. | Independent rerun of the authorized package and measured comparison with the current workflow. | Powered confirmation, recruiter access, public release and production each need approval. |

Exclude generic dashboarding, arbitrary formulas, discovery of unknown copies, unconstrained file selection, public endpoints, automated publication and publisher-intent inference from magnitude. A sophisticated model cannot repair missing rights or unsupported evidence.

## Architecture and technology decisions

One native offline program with clear internal boundaries. The CLI requests a case. The intake boundary returns a bounded typed snapshot. The comparison core returns candidate decisions. The history and graph components compute a preview. Only a separate guarded writer may change simulated accepted state. A read-only renderer consumes a pinned verified manifest. Keep the scorer, parser and renderer outside the write authority.

| Existing ADR | Proposed choice for C | Reconsider when |
| --- | --- | --- |
| ADR-010 | One supported native arm64 CPython environment, standard library for E1, terminal output and local tests. Record exact versions before use. | An approved workload demonstrably misses resource or accessibility needs. |
| ADR-001, ADR-008 | SQLite single writer from E2. Bind small immutable bytes and metadata in one database. E1 uses no database. | Crash, size or permission qualification fails. Reopen storage design before expanding scope. |
| ADR-002, ADR-007 | Indexed SQL for durable relationships, deterministic traversal in the same process and full recomputation as a reference. | Measured scans or graph size breach the workload budget. No graph server by default. |
| ADR-003 | Authored examples only. No unrestricted import. Qualify a separately confined native helper before untrusted input. | If isolation or resource enforcement fails, keep that path disabled. |
| ADR-005, ADR-006 | Strong deterministic controls, constrained selection and manual review. Consider sparse SciPy assignment and scikit-learn for B4 only after dependency review. | A small exact reference suffices, dependencies fail qualification or the model adds no attributable value. |
| ADR-004 | Exact local spans and deterministic explanations. | A measured evidence-location failure survives lexical retrieval. |
| ADR-009, ADR-011 | Simulate grants, independent witness responses and revocation for authored cases. No actual signer or trust claim. | Real processing requires current purpose-specific grants. Real recovery requires independently controlled authority. |
| ADR-012 | Group by provenance, template ancestry and chronology. Distinguish authored checks from external evaluation. | A proposed split overlaps. Stop and redesign before claiming transfer. |

These choices are hypotheses under the [ADR register](https://github.com/rajaryan1111/seriesweave/blob/fbadf42d136abe578bc6da4e2493e5f7dc97f89a/docs/governance/DECISION_LOG.md). No framework, hosted database, browser UI, container, paid API or service mesh is required. Keep the first distribution local to the owner. Later packaging must rebuild offline from an approved lock and verified artifacts, open only a private working directory and refuse an incompatible schema. A failed upgrade returns to the last verified compatible snapshot after checking current rights.

## Data architecture and invariants

| Logical records | Identity and rule |
| --- | --- |
| Source, edition, receipt, artifact, span | Keep publisher, family, surface and native release identity distinct from receipt time and raw digest. Preserve byte identity and parser revision. Repeated bytes can have many receipts. Conflicting bytes for a claimed identical edition require quarantine. |
| Dictionary, schema, assertion | Version the header tree, logical type, dimension positions and concept. Preserve native scale, exact decimal text, declared precision, raw span and typed absent, unknown, suppressed or withdrawn states. Quarantine unresolved key collisions. |
| Comparison, candidate, decision | Bind both editions, dictionary, observable cutoff, allowed attributes, source and target members, constraint reasons, scorer version and evidence. An amendment creates a successor. A hold cannot overwrite an accepted fact. |
| Transform, edge, effect | Version input and output keys, permitted operation, precision, scope and evidence. Reject cycles in the supported dependency graph. Keep the complete registered output inventory separate from the set actually returned. |
| Grant, operation, approval, manifest, head, selection, audit, outbox | Scope every reference to the same tenant and target. Unique target sequence and scoped operation key. One current head, append-only committed history, single-use approval and ordered local events. No outbound transport. |

Use the [full fact key](https://github.com/rajaryan1111/seriesweave/blob/fbadf42d136abe578bc6da4e2493e5f7dc97f89a/docs/canonical/BACKEND-SCHEMA.md) including tenant, target, dictionary and concept revision, typed dimensions, grain, frequency, adjustment, basis, denominator, canonical unit and half-open observation period. For each key select the highest accepted sequence at or below the cutoff, including tombstones. Then check validity. Never use receipt order to resolve uncertain publisher times. Current policy still controls any historical read. Missing, denied and withdrawn are different outcomes.

Keep raw-byte and semantic digests distinct. Preserve precision and unit evidence even when two normalized decimals compare equal. Sort unordered sets by canonical encoded keys. Keep meaningful list order. Define an independent expected projection before relying on replay hashes. See [data contracts](https://github.com/rajaryan1111/seriesweave/blob/fbadf42d136abe578bc6da4e2493e5f7dc97f89a/docs/technical/DATA_CONTRACTS.md) and [database constraints](https://github.com/rajaryan1111/seriesweave/blob/fbadf42d136abe578bc6da4e2493e5f7dc97f89a/docs/technical/DATABASE_SCHEMA.md).

## Mathematical and ML contract

**Candidate selection.** For each source group i, eligible target j and route r, propose utility `uᵣᵢⱼ = scoreᵣᵢⱼ − cutoffᵣ`. For one-to-one components maximize `Σ uᵣᵢⱼ xᵢⱼ` with binary choices and each source and target used at most once. Unmatched has utility zero. Veto unsupported concepts, periods, units, bases and dimensions before optimization. Admit only positive choices. Hold decisions that differ across equal optimal assignments. A zero-utility unmatched choice does not prove a true absence. Never substitute a greedy answer on timeout.

For a supported group use the minimum member score and enforce the whole documented bridge, exclusive membership and conservation only where the parts are exhaustive, disjoint and additive. Defer ambiguous many-to-many relationships. Use exact decimal arithmetic for statistical outputs. The score is a ranking signal, never an assertion of truth.

**Effects.** Traverse descendants to obtain candidates for impact. For every registered output compare old and new recomputations using the same pinned transformation and precision when comparable. Preserve both the underlying difference and displayed result. No proof of equivalence is possible across an unsupported definition change. A missing, suppressed or unregistered input withholds the affected conclusion.

**Baseline ladder.** Start with a direct projection plus a checklist and an authored template. Add B0 stable ID with contract checks, B1 complete normalized path, B2 token and character similarity, then a fixed cascade. An authored direct projection is a stand-in for an actual feed. B3 schema-only matching requires separate offline parity and license review. A partial ladder supports only named engineering comparisons. Pathway A still mandates every R2 comparator.

**B4, only after a residual and signed fitting scope.** Fit sparse character 3–5 gram TF-IDF on fitting groups alone. Use absolute pair differences, products and compatible metadata features. Fit penalized logistic regression from scratch by minimizing weighted binary log loss plus L2 regularization. Freeze objective, weights, vocabulary, cutoff selection, seed and convergence rule. Separate families and time before preprocessing. Keep unknown labels out of negatives. Compare B4 with B2 using the same allowed candidates, vetoes, solver, abstention and assistance. Isolate ranking from threshold policy. Record ID masking and feature removal. Hold on insufficient support. A pair score is not calibrated set correctness. No automatic action follows.

Record model, feature schema, approved training lineage, environment, comparison ledger and fallback together. On withdrawn rights, shift or unsupported input, disable the candidate and invalidate derivatives pending review. Restore the verified deterministic route. No live monitoring service is needed for an offline artifact.

| Optional idea | Minimum evidence before a separate proposal |
| --- | --- |
| Shallow trees or neural networks, including deep encoders | Repeated residual under B4 on meaning-preserving paraphrases or nonlinear interactions. First test the cheaper challenger. Require matched gains, stable holds, lawful weights, leakage review and M3 fit. |
| RAG or an LLM | Measured missed notice evidence after exact spans and lexical retrieval. Compare citation correctness, unsupported claims, review time and resource use. Any unauthorized retrieval or unsupported consequential answer blocks use. |
| Agentic orchestration | A documented multi-step review failure that a deterministic queue cannot solve. Require fewer errors or lower cost under equal oversight. No autonomous tools with write, network or publication authority. Absent that evidence, omit it. |

## Hiring and flagship standard

| AEGIS evidence at its [pinned revision](https://github.com/rajaryan1111/aegis-ai-reliability/tree/03d39a404e9a2b674528649fa1293a8f1f993b1c) | What SeriesWeave must demonstrate |
| --- | --- |
| [Controlled cases and historical reconstruction](https://github.com/rajaryan1111/aegis-ai-reliability/blob/03d39a404e9a2b674528649fa1293a8f1f993b1c/research/experiments/controlled/RESULTS.md) | A working local correction, exact old-view rebuild, approved denial and recovery after an interrupted write. |
| [Ranking versus issued leads](https://github.com/rajaryan1111/aegis-ai-reliability/blob/03d39a404e9a2b674528649fa1293a8f1f993b1c/research/experiments/replication/RESULTS.md) | Expose every gap from retrieval to assignment, human decision and final output. Report coverage, errors, holds and cost together. |
| [Advanced studies retained defaults](https://github.com/rajaryan1111/aegis-ai-reliability/blob/03d39a404e9a2b674528649fa1293a8f1f993b1c/docs/P7_ADVANCED.md) | Show an attributable gain or a defensible negative finding. Require independent reproduction and a lawful real task before changing the flagship ranking. |

**Private rehearsal.** Ask which report should be corrected. Show the two changes that cancel in a total. Reject a high-scoring unit conflict. Replay the original view, interrupt the successor, retry once and deny an expired grant. Finish with the weakest model result and measured M3 cost. Keep the walkthrough offline, keyboard usable and readable without color. Actual recruiter access requires O18. AEGIS remains the demonstrated flagship. No software, benchmark or scientific result is claimed for SeriesWeave.
