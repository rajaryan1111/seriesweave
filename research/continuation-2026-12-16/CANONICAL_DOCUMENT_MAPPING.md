# Future document ownership

This is a map only. Nothing here authorizes drafting, development or testing. Each category below identifies a research input, example source, claim, gap, decision dependency and remaining question. The per-file table inherits those references. D = desk material available for later drafting, P = provisional pending review, E = requires empirical or operational evidence, B = blocked by missing authority or inputs. Status refers to the next draft, not final acceptance. A reference to a decision is a dependency to consider, not an approval.

| Key | Input | Source | Claim | Gap | ADR | Unresolved |
|---|---|---|---|---|---|---|
| A | Worklog and audit | S1 | CL03 | G38 | 012 | Reconcile prior history and authorization |
| P | Industry review | X31 | CL21 | G34 | 007 | Validate target user |
| L | Admission | S2 | CL17 | G5 | 011 | Check asset rights |
| D | Engineering | S29 | CL14 | G24 | 010 | Measure concurrency and recovery |
| I | Impact and publication | X1 | CL08 | G19 | 008 | Confirm failure and approval behavior |
| S | Threat review | X14 | CL20 | G18 | 003 | Test selected controls |
| B | Benchmark | S15 | CL12 | G25 | 012 | Recover frozen methodology and cluster assumptions |
| T | Mathematics | S25 | CL09 | G11 | 001 | Verify new vintages and typed intervals |
| M | Prior art | X24 | CL16 | G9 | 005 | Establish incremental gain |
| H | Resources | X26 | CL18 | G22 | 002 | Measure supported configurations |

The technical SECURITY file owns controls, the root file owns disclosure. The database schema owns physical types, the backend schema owns concepts. The decision log owns approvals. Other documents reference them by ID. Future decisions, runbooks, diagrams and phase subdirectories carry supporting detail only.


## Root

| File | Owns | Input | Depends on | Status | Validation required |
|---|---|---|---|---|---|
| README.md | Project entry and verified status | A | EXECUTION_STATUS | D | Audit every advertised capability |
| CHANGELOG.md | Release history | A | EXECUTION_STATUS | P | Require signed tags and evidence |
| LICENSE | Repository licence | L | DATASET_LICENSE_AUDIT | B | Owner decides code grant |
| AGENTS.md | Root operating constraints | A | PROJECT_CHARTER | D | Check no implicit experiment approval |
| CONTRIBUTING.md | Contributor workflow | S | AGENT_INSTRUCTIONS | P | Verify review and evidence rules |
| SECURITY.md | Disclosure route | S | THREAT_MODEL | P | Confirm private contact and response owner |
| CITATION.cff | Scholarly attribution | L | SOURCE_REGISTRY | B | Verify authors and identifiers |
| .gitignore | Excluded content | S | DATA_CONTRACTS | P | Check private fixtures stay out |
| .env.example | Safe configuration names | S | ENVIRONMENT | P | Verify no real values |

## docs/canonical/

| File | Owns | Input | Depends on | Status | Validation required |
|---|---|---|---|---|---|
| PRD.md | Audience and user outcomes | P | PROJECT_CHARTER | D | Validate workflow with analysts |
| ARCHITECTURE.md | Approved boundaries | D | TRD | P | Compare profiles and recovery |
| RULES.md | Product invariants | I | PRD | P | Review counterexamples |
| PHASES.md | Concise phase sequence | A | MASTER_ROADMAP | D | Derive stage IDs only |
| DESIGN.md | Evidence review interactions | P | PRD | P | Check accessibility and scope language |
| MEMORY.md | Condensed verified context | A | EXECUTION_STATUS | D | Expire stale summaries |
| TRD.md | Technical requirements | D | PRD | P | Trace each constraint to test |
| APP-FLOW.md | User transitions | I | DESIGN | P | Review denied and unresolved paths |
| BACKEND-SCHEMA.md | Logical domain relationships | T | TRD | P | Separate publisher and acceptance time |
| IMPLEMENTATION-PLAN.md | Task order and estimates | D | MASTER_ROADMAP | E | Re-estimate after evidence |

## docs/governance/

| File | Owns | Input | Depends on | Status | Validation required |
|---|---|---|---|---|---|
| PROJECT_CHARTER.md | Purpose and authorization | A | User mandate | D | Confirm phase limits |
| MASTER_ROADMAP.md | Full roadmap | A | PROJECT_CHARTER | D | Require gates and owners |
| EXECUTION_STATUS.md | Observed progress | A | WORKLOG | D | Check commits and evidence |
| ACCEPTANCE_CRITERIA.md | Measurable gate definitions | B | RESEARCH_METHODOLOGY | P | Resolve precision and sample |
| DECISION_LOG.md | Decision outcomes | D | TRD | P | Record trade-offs and reversal |
| RISKS_AND_OPEN_QUESTIONS.md | Risk ownership | S | RESEARCH_GAPS | D | Assign mitigations and expiry |
| AGENT_INSTRUCTIONS.md | Detailed agent workflow | A | AGENTS | D | Check privilege limits |
| REQUIREMENTS_TRACEABILITY_MATRIX.md | Requirement relationships | A | ACCEPTANCE_CRITERIA | D | Check missing IDs |
| DEFINITION_OF_DONE.md | Completion definition | B | ACCEPTANCE_CRITERIA | P | Require reproducible evidence |
| CHANGE_CONTROL.md | Change permissions | S | PROJECT_CHARTER | P | Preserve frozen protocols |
| RELEASE_POLICY.md | Release authority | I | CHANGE_CONTROL | P | Verify dual approval |

## docs/technical/

| File | Owns | Input | Depends on | Status | Validation required |
|---|---|---|---|---|---|
| SYSTEM_DESIGN.md | Runtime component interactions | D | ARCHITECTURE | P | Prove failure boundaries |
| API_SPECIFICATION.md | Wire contract | I | TRD | P | Test retry and conflict semantics |
| DATABASE_SCHEMA.md | Physical schema | T | BACKEND-SCHEMA | P | Test migration and history |
| DATA_CONTRACTS.md | Source and output semantics | L | DATA_DICTIONARY | P | Verify units and attribution |
| SECURITY.md | Technical control ownership | S | THREAT_MODEL | P | Require control evidence |
| THREAT_MODEL.md | Assets and trust boundaries | S | TRD | D | Link every risk to verification |
| TESTING_STRATEGY.md | Engineering test coverage | I | ACCEPTANCE_CRITERIA | E | Cover crash permutations |
| DEPLOYMENT.md | Operational topology | D | SYSTEM_DESIGN | E | Measure capacity and cost |
| ENVIRONMENT.md | Pinned toolchain | H | SYSTEM_DESIGN | P | Verify arm64 and patches |
| OBSERVABILITY.md | Telemetry contract | D | SYSTEM_DESIGN | P | Check redaction and signal quality |
| PERFORMANCE_REQUIREMENTS.md | Performance targets | H | PRD | E | Measure real workloads |
| RECOVERY_AND_BACKUP.md | Restore procedure | I | DATABASE_SCHEMA | E | Verify rights after restore |

## docs/research/

| File | Owns | Input | Depends on | Status | Validation required |
|---|---|---|---|---|---|
| RESEARCH_OBJECTIVES.md | Research questions | M | PROJECT_CHARTER | D | Specify falsifiers |
| MATHEMATICAL_FOUNDATION.md | Definitions and proofs | T | RESEARCH_OBJECTIVES | D | Verify timing and units |
| RESEARCH_METHODOLOGY.md | Study design | B | RESEARCH_OBJECTIVES | D | Inspect dependence assumptions |
| EXPERIMENT_PROTOCOL.md | Frozen protocol | B | RESEARCH_METHODOLOGY | B | Recover and compare original |
| VALIDATION_AND_TESTING.md | Scientific checks | B | EXPERIMENT_PROTOCOL | P | Reconcile denominators |
| MODEL_CARD.md | Measured model limitations | M | EXPERIMENT_REGISTRY | E | Require actual trained model |
| DATA_DICTIONARY.md | Field definitions | T | DATASET_PROVENANCE | P | Validate annotation schema |
| BENCHMARKS.md | Benchmark editions | B | ANNOTATION_PROTOCOL | P | Require sealed frame |
| LITERATURE_REVIEW.md | Literature synthesis | M | SOURCE_REGISTRY | D | Check bibliographic versions |
| PRIOR_ART_MATRIX.md | Comparable technique matrix | M | LITERATURE_REVIEW | D | Test overlap with recent work |
| DATASET_LICENSE_AUDIT.md | Permitted uses | L | SOURCE_REGISTRY | B | Verify each rights holder |
| DATASET_PROVENANCE.md | Asset inventory | L | SOURCE_REGISTRY | P | Verify bytes and terms |
| RESEARCH_GAPS.md | Scientific unknowns | A | SOURCE_REGISTRY | D | Reconcile original IDs |
| FEASIBILITY_ANALYSIS.md | Feasibility decision | H | EXPERIMENT_REGISTRY | E | Require measurements |
| SOURCE_REGISTRY.md | Source identity and depth | L | INPUT_MANIFEST | D | Review blocked originals |
| EXPERIMENT_REGISTRY.md | Experiment event history | B | EXPERIMENT_PROTOCOL | P | Require run manifests |
| ANNOTATION_PROTOCOL.md | Reviewer instructions | B | DATA_DICTIONARY | D | Verify independent staffing |

## Trace through future acceptance

Use S/X for source, CL for claim, G for gap, RISK for exposure, V for threat, FR/TR/DR/MLR/SEC/RR/NFR for functional, technical, data, learning, security, research and non-functional requirements. Use ADR, PH, TEST, EV and GATE for decisions through acceptance. Maintain immutable IDs and record revisions separately. See [trace examples](TRACE.csv). Evidence stays empty until observed.

## Reassessment after ca015563

All 59 entries retain distinct scopes. Read the dependency column as the minimum direct predecessor. WORKLOG and INPUT_MANIFEST are existing research inputs, and the mandate is external authority. A draft with an unfinished predecessor must name the assumption and cannot close that dependency. For example the threat model can list assets today but needs the technical requirements before its scope can be signed. The trace matrix may define columns before populated acceptance criteria exist. No extra canonical files are required.

| Input key | Accountable role | Additional evidence, unresolved dependency and review rule |
|---|---|---|
| A | Project owner | WORKLOG, E10/E12 and G38. Cite only verified history. Require a phase mandate for any permission change. |
| P | Product lead | PRODUCT_AND_SKILLS and G34. Confirm the analyst task and wording before accepting designs. |
| L | Rights steward | DATASET_ADMISSION and CL28–32. Verify scope per use, provenance and expiry. Repository licensing and author credit require owner sign-off. |
| D | Engineering lead | ENGINEERING_REVIEW and CL37–39. Record capacity assumptions, conflicts and rollback paths. |
| I | Publication lead | CL08 and CL37. Link each visible effect to a proof class and each state transition to I1–I7. |
| S | Security lead | V1–V36 and CL40. Require a denial path, residual risk owner and future test per control. |
| B | Science lead | RP1, CL33–34 and CL36. Record amendments, denominators and freeze dates. Require independent reviewer signatures before a study. |
| T | Metadata lead | CL28, B7-R and G14. Audit typed units and clocks. G11 closes only for the inspected observations. |
| M | ML lead | CL35–36. Distinguish reproduced results from source reports and require leakage checks. |
| H | Platform lead | CL38–39. Preserve environment and cost assumptions separately from measured peaks. |

**Drafting boundary.** 20 D entries are candidates for a later desk draft. 28 P entries can carry alternatives only. Seven E entries require evidence for the described deliverable, including measured performance, model and feasibility records. Four B entries await owner or rights input (repository licence, citation, experiment protocol and complete dataset licence audit). Partial rights evidence belongs in provenance. Keep blind manifests with the steward and record opaque references in BENCHMARKS. RESEARCH_METHODOLOGY owns confirmation design, ACCEPTANCE_CRITERIA owns gate decisions, TESTING_STRATEGY owns runtime checks, and RECOVERY_AND_BACKUP owns restore validation. No future draft may silently convert RP1 into original history or mark a proposed control as tested.
