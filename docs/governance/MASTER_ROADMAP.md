# Phase dependencies and exit decisions

**Desk draft** · Depends on [PROJECT_CHARTER.md](PROJECT_CHARTER.md) · Require gates and owners.

This is a proposed sequence. Only D0 and D1 drafting and audit have authority. Each row inherits [DEFINITION_OF_DONE.md](DEFINITION_OF_DONE.md) and applicable [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md). The responsible role submits dated evidence, exclusions and residual risks to the owner. Advance only on evidenced exit and separate permission. Otherwise stop, retain the failure and decide whether to revise or retire the path. Mark an optional omission with rationale before dependent work. Security, rights, reproducibility and tests apply from first exposure.

Effort ranges are planning estimates for focused person-hours, never reported time or authority to spend. A, B and C refer to [DEPLOYMENT.md](../technical/DEPLOYMENT.md) profiles. Re-estimate at each gate. P0 is an isolated pilot and cannot count as delivered product code.

| Phase | Requires | Responsible role | Objective | Deliverable | Excluded |
| --- | --- | --- | --- | --- | --- |
| PH-D0 | Research base and drafting mandate | Project owner | Map the engineering blueprint | 59 dispositions, linked contracts and recovery comparison | Approvals or code |
| PH-D1 | D0 draft | Independent review role and owner | Check consistency and preserve the branch | Audit, handoff and private Git review | Merge and authorization to run |
| PH-P0 | D1 owner review and separate signed scope | Science lead and steward | Screen data, learning value and safe replay | Signed frame, comparator ledger, exploratory evidence and go/stop report | Full product and population inference |
| PH-P1 | P0 go and new build mandate | Engineering lead | Establish reproducible boundaries | Locked environment, fixture harness, scoped storage and CI plan | Shared service |
| PH-P2 | P1 and per-use clearance | Ingestion lead | Admit inert small releases | Isolated extraction, lineage and rights ledger | Streaming expansion or active workbooks |
| PH-P3 | P2 typed regions | Metadata lead | Establish competitive conventional matching | Direct routes, B0–B3 and constrained assignment | Training or synthetic gain claims |
| PH-P4 | P3 residual gap and approved labels | ML lead | Fit independent classical candidates | B4/B5 records, calibration and ablations | Neural training and reuse of pilot truth for confirmation |
| PH-P5 | P4 and a distinct approved residual study | ML lead | Test representation or visual gaps | B6/B7 comparison or a separate lawful extraction study | Laptop pretraining or unapproved images |
| PH-P6 | P2 typed keys and P3 identity contract | Database lead | Reconstruct all supported cutoffs | Event ledger, supersession rules and typed history | Inferring intent by magnitude |
| PH-P7 | P6 and P3 | Metadata lead | Bound downstream effects | Versioned graph and typed transformation previews | Unseen consumers and workbook execution |
| PH-P8 | P7 and approved residual retrieval need | ML and security leads | Evaluate optional cited assistance | Scoped retrieval, proposal ledger and fallback | Autonomous writes and required external APIs |
| PH-P9 | P7, P4 disposition and optional feature decisions | Publication lead | Review, commit and recover | Private staging, approval, outbox, restore evidence | Claiming independent approval from a solo demo |
| PH-P10 | P9 and stable interfaces | Product and engineering leads | Integrate accessible review | REST contract, review UI and offline case | Public hosting |
| PH-P11 | P10 and selected method record | ML operations lead | Reproduce and withdraw releases | Artifact registry, traces, alerts and fallback | Claiming LLMOps when assistance is absent |
| PH-P12 | P11 and complete enabled inventory | Security and rights leads | Qualify responsible operation | Threat evidence, harm review, residual decisions and incident plan | Certification or blanket data clearance |
| PH-P13 | P12 and separately approved operating budget | Platform lead | Qualify delivery topology | Reproducible package, workload and recovery report | Unapproved cloud spend or compulsory cluster |
| PH-P14 | P11, P12 and fresh independently powered study | Science lead | Test a single locked comparison | Preregistration, untouched replication and uncertainty report | Reusing P0 outcomes as confirmation |
| PH-P15 | P12, P13, P14 disposition and owner release mandate | Release owner and independent reviewer | Harden and document supportable claims | Signed package, runbooks, evidence index and scoped portfolio | Public or production release by default |

## Exit review

| Phase | Verification | Required exit | Effort and resources | Principal stop risk |
| --- | --- | --- | --- | --- |
| D0 | Compare each scope and predecessor with the governing map | All owners and unresolved prerequisites identifiable | 16–28 h, local text | Unmarked assumptions create false readiness |
| D1 | Verify tree, links, IDs, rights, math and failure paths | No unexplained drift, disclosure or unmarked blocker. Owner reviews exceptions | 6–12 h, local text and Git | Stale head or unsigned decisions |
| P0 | Gates A and B, disclosure and resource audit | All authorized screens pass and maintainer exception verified before build | Protocol-dependent, RP1 ≤60 total person-hours, A | Contamination, staffing and direct-feed sufficiency |
| P1 | Clean rebuild, typed key and role denial checks | Same fixture digest twice, denied cross-scope reads, no unreviewed dependency | 18–30 h, A | Unpatched transitive dependency |
| P2 | Boundary, hostile-input denial and independent span checks | All critical denials and typed golden fixtures correct, exclusions counted | 24–48 h, A | False dimensions or suppression leak |
| P3 | Exact sets, vetoes, candidate omission and feed parity | All required controls reproducible, no forced incompatible match | 20–36 h, A | Weak comparator |
| P4 | Locked comparisons and held-out risk curves | Claim gain only under the signed criteria. A null result stops AI expansion for owner review | 24–48 h, A | Shortcut or calibration failure |
| P5 | Common lists, context ablation, peak and shift checks | Retain only signed incremental benefit within limits, else remove | 20–50 h conditional, A serial batches | Overfit and memory pressure |
| P6 | T3 and T6 reorder, notice and tombstone checks | Every supported cutoff matches independent oracle | 24–42 h, A | Late rewrite |
| P7 | T5 proof tracks, cycles, cancellation and full rebuild | Expected registered outputs agree and unknowns remain explicit | 20–40 h, A | False causal claim |
| P8 | Grounding, injection, omission and time comparison | No unauthorized effect or unsupported retained citation and signed utility gain | 16–40 h conditional, A serial batches | Disclosure and hallucination |
| P9 | F4-V and T6 including stale approval and interruption | All applicable I1–I7 oracles hold under stated profile | 36–64 h, B and isolated restore copy | Races and stale rights |
| P10 | Role matrix, navigation, replay and denial walkthrough | Complete permitted tasks, zero unauthorized reads and no critical scope misinterpretation | 30–60 h, B | Misleading proof wording |
| P11 | Independent rebuild, drift, revocation and redaction drill | Expected manifest reproduced and unsafe method disabled | 18–36 h, B | Stale artifact or telemetry exposure |
| P12 | Repeat all applicable V checks, subgroup and restricted-output audits | Every enabled control verified, no unresolved critical finding and independent decision | 28–56 h, isolated B or C | Unstaffed response or exclusion harm |
| P13 | Capacity, upgrade, rollback and failure drills | Signed operating and recovery objectives met at declared cost | 24–60 h, B or approved C | Hidden recurring costs |
| P14 | Gate C, sensitivity and multiplicity audit | Report nulls and limitations. Positive claims require C | 16–32 h planning plus separately sized collection and compute | Insufficient independent publishers |
| P15 | Gate D for production, external replication and rights audit | Only qualified scope passes dual sign-off. Withhold failed claims | 24–48 h plus qualification, measured target | Overstated evidence or expired permissions |

## Critical path and earliest credible demonstration

D0 → D1 → owner decisions → P0 → P1 → P2 → P3. From there P4 and P6 → P7 can progress independently in design. Schedule heavy work serially on the laptop. Both paths need disposition at P9. P5 and P8 add no mandatory dependency unless enabled. Continue through P10 → P11 → P12, then P13 and P14 can proceed independently toward P15. This is a dependency path, with no measured duration.

**Earliest internship demonstration candidate is a private offline P10 review** after the relevant P4 evidence, P6–P9 paths, rights, reproducibility, security and scoped independent walkthrough checks. Show a correction, an abstention, an unchanged descendant, an interrupted commit and an old cutoff. Label fixtures and simulated roles. Require separate presentation permission. If learning fails, withdraw the AI flagship framing. P10 cannot establish production, public release or generalization.
