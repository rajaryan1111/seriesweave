# Requirement and evidence paths

**Desk draft** · Depends on [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md) · Check missing IDs.

Start with [SOURCE_REGISTRY.md](../research/SOURCE_REGISTRY.md) and the immutable [TRACE.csv](../../research/continuation-2026-12-16/TRACE.csv). Rows 01–07 preserve its assignments and replace only the proposed phase placeholder while extending the verification plan. The threat column is a relevant failure mode. Its own security control has a separate row. Each risk ID resolves in [RISKS_AND_OPEN_QUESTIONS.md](RISKS_AND_OPEN_QUESTIONS.md). ADR dispositions live in [DECISION_LOG.md](DECISION_LOG.md) and PH identifiers in [MASTER_ROADMAP.md](MASTER_ROADMAP.md).

The EV column reserves a **slot name**. The observed evidence column is deliberately empty in every row. A slot cannot satisfy a gate. Store a reviewed manifest reference there only after observation. Resolve TEST and GATE in [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md). For threat rows consult [SECURITY.md](../technical/SECURITY.md) for the individual control and denial test.

| Evidence basis | Risk | Threat | Requirement | Decision | Phase | Test | EV slot | Observed evidence | Gate |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X1 CL08 G2 | RISK-01 | V14 | FR-001 | ADR-007 | PH-P7 | TEST-01 | EV-01 |  | GATE-01 |
| S25 CL09 G12 | RISK-02 | V16 | TR-001 | ADR-001 | PH-P6 | TEST-02 | EV-02 |  | GATE-02 |
| S2 CL17 G5 | RISK-03 | V13 | DR-001 | ADR-011 | PH-P2 | TEST-03 | EV-03 |  | GATE-03 |
| X24 CL16 G9 | RISK-04 | V23 | MLR-001 | ADR-005 | PH-P4 | TEST-04 | EV-04 |  | GATE-04 |
| X14 CL20 G32 | RISK-05 | V8 | SEC-001 | ADR-001 | PH-P10 | TEST-05 | EV-05 |  | GATE-05 |
| S15 CL12 G25 | RISK-06 | V35 | RR-001 | ADR-012 | PH-P0 | TEST-06 | EV-06 |  | GATE-06 |
| X22 CL14 G19 | RISK-07 | V17 | NFR-001 | ADR-008 | PH-P9 | TEST-07 | EV-07 |  | GATE-07 |
| X56 CL28 G11 | RISK-08 | V14 | FR-002 | ADR-005 | PH-P3 | TEST-08 | EV-08 |  | GATE-08 |
| S19 CL09 G36 | RISK-09 | V16 | FR-003 | ADR-001 | PH-P6 | TEST-09 | EV-09 |  | GATE-09 |
| X81 CL37 G39 | RISK-10 | V25 | FR-004 | ADR-008 | PH-P9 | TEST-10 | EV-10 |  | GATE-10 |
| S32 CL15 G18 | RISK-11 | V5 | TR-002 | ADR-003 | PH-P2 | TEST-11 | EV-11 |  | GATE-11 |
| S29 CL37 G39 | RISK-12 | V26 | TR-003 | ADR-008 | PH-P9 | TEST-12 | EV-12 |  | GATE-12 |
| S45 CL14 G19 | RISK-13 | V17 | TR-004 | ADR-008 | PH-P9 | TEST-13 | EV-13 |  | GATE-13 |
| S21 CL08 G2 | RISK-14 | V27 | TR-005 | ADR-007 | PH-P7 | TEST-14 | EV-14 |  | GATE-14 |
| X90 CL38 G24 | RISK-15 | V21 | TR-006 | ADR-010 | PH-P1 | TEST-15 | EV-15 |  | GATE-15 |
| X13 CL20 G32 | RISK-16 | V30 | TR-007 | ADR-001 | PH-P10 | TEST-16 | EV-16 |  | GATE-16 |
| X56 CL40 G18 | RISK-17 | V3 | DR-002 | ADR-003 | PH-P2 | TEST-17 | EV-17 |  | GATE-17 |
| X59 CL29 G16 | RISK-18 | V14 | DR-003 | ADR-011 | PH-P2 | TEST-18 | EV-18 |  | GATE-18 |
| X1 CL19 G13 | RISK-19 | V16 | DR-004 | ADR-007 | PH-P6 | TEST-19 | EV-19 |  | GATE-19 |
| X74 CL36 G9 | RISK-20 | V23 | MLR-002 | ADR-006 | PH-P4 | TEST-20 | EV-20 |  | GATE-20 |
| X77 CL35 G10 | RISK-21 | V29 | MLR-003 | ADR-005 | PH-P5 | TEST-21 | EV-21 |  | GATE-21 |
| S43 CL05 G31 | RISK-22 | V9 | MLR-004 | ADR-004 | PH-P8 | TEST-22 | EV-22 |  | GATE-22 |
| X99 CL35 G21 | RISK-23 | V22 | MLR-005 | ADR-006 | PH-P4 | TEST-23 | EV-23 |  | GATE-23 |
| X7 CL29 G30 | RISK-24 | V35 | RR-002 | ADR-012 | PH-P0 | TEST-24 | EV-24 |  | GATE-24 |
| X57 CL33 G7 | RISK-25 | V14 | RR-003 | ADR-012 | PH-P0 | TEST-25 | EV-25 |  | GATE-25 |
| X78 CL34 G25 | RISK-26 | V35 | RR-004 | ADR-012 | PH-P14 | TEST-26 | EV-26 |  | GATE-26 |
| X1 CL21 G34 | RISK-27 | V22 | RR-005 | ADR-006 | PH-P0 | TEST-27 | EV-27 |  | GATE-27 |
| X26 CL18 G22 | RISK-28 | V5 | NFR-002 | ADR-010 | PH-P0 | TEST-28 | EV-28 |  | GATE-28 |
| S40 CL37 G20 | RISK-29 | V33 | NFR-003 | ADR-009 | PH-P9 | TEST-29 | EV-29 |  | GATE-29 |
| S41 CL20 G33 | RISK-30 | V19 | NFR-004 | ADR-009 | PH-P11 | TEST-30 | EV-30 |  | GATE-30 |
| X31 CL21 G34 | RISK-31 | V31 | NFR-005 | ADR-010 | PH-P10 | TEST-31 | EV-31 |  | GATE-31 |
| X82 CL39 G23 | RISK-32 | V5 | NFR-006 | ADR-010 | PH-P13 | TEST-32 | EV-32 |  | GATE-32 |
| S30 CL13 G24 | RISK-33 | V8 | TR-008 | ADR-002 | PH-P13 | TEST-33 | EV-33 |  | GATE-33 |
| X85 CL36 G31 | RISK-34 | V10 | MLR-006 | ADR-005 | PH-P11 | TEST-34 | EV-34 |  | GATE-34 |
| S40 CL20 G32 | RISK-35 | V30 | SEC-002 | ADR-010 | PH-P12 | TEST-35 | EV-35 |  | GATE-35 |
| X41 CL27 G35 | RISK-36 | V35 | RR-006 | ADR-012 | PH-P15 | TEST-36 | EV-36 |  | GATE-36 |
| S33 CL15 G18 | RISK-37 | V1 | SEC-101 | ADR-003 | PH-P2 | TEST-37 | EV-37 |  | GATE-37 |
| S34 CL15 G18 | RISK-38 | V2 | SEC-102 | ADR-003 | PH-P2 | TEST-38 | EV-38 |  | GATE-38 |
| S36 CL40 G18 | RISK-39 | V3 | SEC-103 | ADR-003 | PH-P2 | TEST-39 | EV-39 |  | GATE-39 |
| S32 CL15 G18 | RISK-40 | V4 | SEC-104 | ADR-003 | PH-P2 | TEST-40 | EV-40 |  | GATE-40 |
| S32 CL40 G22 | RISK-41 | V5 | SEC-105 | ADR-003 | PH-P2 | TEST-41 | EV-41 |  | GATE-41 |
| S35 CL15 G18 | RISK-42 | V6 | SEC-106 | ADR-003 | PH-P2 | TEST-42 | EV-42 |  | GATE-42 |
| S39 CL20 G32 | RISK-43 | V7 | SEC-107 | ADR-001 | PH-P1 | TEST-43 | EV-43 |  | GATE-43 |
| S28 CL20 G32 | RISK-44 | V8 | SEC-108 | ADR-001 | PH-P1 | TEST-44 | EV-44 |  | GATE-44 |
| S43 CL05 G31 | RISK-45 | V9 | SEC-109 | ADR-004 | PH-P8 | TEST-45 | EV-45 |  | GATE-45 |
| S40 CL20 G31 | RISK-46 | V10 | SEC-110 | ADR-010 | PH-P1 | TEST-46 | EV-46 |  | GATE-46 |
| S40 CL37 G20 | RISK-47 | V11 | SEC-111 | ADR-009 | PH-P9 | TEST-47 | EV-47 |  | GATE-47 |
| S32 CL15 G18 | RISK-48 | V12 | SEC-112 | ADR-003 | PH-P2 | TEST-48 | EV-48 |  | GATE-48 |
| S2 CL17 G5 | RISK-49 | V13 | SEC-113 | ADR-011 | PH-P2 | TEST-49 | EV-49 |  | GATE-49 |
| S1 CL28 G11 | RISK-50 | V14 | SEC-114 | ADR-005 | PH-P3 | TEST-50 | EV-50 |  | GATE-50 |
| S45 CL23 G12 | RISK-51 | V15 | SEC-115 | ADR-001 | PH-P6 | TEST-51 | EV-51 |  | GATE-51 |
| S25 CL09 G12 | RISK-52 | V16 | SEC-116 | ADR-001 | PH-P6 | TEST-52 | EV-52 |  | GATE-52 |
| S29 CL37 G19 | RISK-53 | V17 | SEC-117 | ADR-008 | PH-P9 | TEST-53 | EV-53 |  | GATE-53 |
| S20 CL37 G19 | RISK-54 | V18 | SEC-118 | ADR-008 | PH-P9 | TEST-54 | EV-54 |  | GATE-54 |
| S40 CL20 G33 | RISK-55 | V19 | SEC-119 | ADR-009 | PH-P1 | TEST-55 | EV-55 |  | GATE-55 |
| S2 CL30 G6 | RISK-56 | V20 | SEC-120 | ADR-011 | PH-P2 | TEST-56 | EV-56 |  | GATE-56 |
| S42 CL38 G31 | RISK-57 | V21 | SEC-121 | ADR-010 | PH-P1 | TEST-57 | EV-57 |  | GATE-57 |
| S40 CL36 G21 | RISK-58 | V22 | SEC-122 | ADR-006 | PH-P4 | TEST-58 | EV-58 |  | GATE-58 |
| S44 CL36 G9 | RISK-59 | V23 | SEC-123 | ADR-006 | PH-P4 | TEST-59 | EV-59 |  | GATE-59 |
| S28 CL37 G39 | RISK-60 | V24 | SEC-124 | ADR-008 | PH-P9 | TEST-60 | EV-60 |  | GATE-60 |
| S29 CL37 G39 | RISK-61 | V25 | SEC-125 | ADR-008 | PH-P9 | TEST-61 | EV-61 |  | GATE-61 |
| S29 CL37 G39 | RISK-62 | V26 | SEC-126 | ADR-008 | PH-P9 | TEST-62 | EV-62 |  | GATE-62 |
| S21 CL08 G2 | RISK-63 | V27 | SEC-127 | ADR-007 | PH-P7 | TEST-63 | EV-63 |  | GATE-63 |
| S28 CL20 G32 | RISK-64 | V28 | SEC-128 | ADR-004 | PH-P8 | TEST-64 | EV-64 |  | GATE-64 |
| X18 CL20 G31 | RISK-65 | V29 | SEC-129 | ADR-005 | PH-P5 | TEST-65 | EV-65 |  | GATE-65 |
| S40 CL20 G32 | RISK-66 | V30 | SEC-130 | ADR-001 | PH-P10 | TEST-66 | EV-66 |  | GATE-66 |
| S32 CL15 G18 | RISK-67 | V31 | SEC-131 | ADR-003 | PH-P10 | TEST-67 | EV-67 |  | GATE-67 |
| S40 CL20 G31 | RISK-68 | V32 | SEC-132 | ADR-010 | PH-P1 | TEST-68 | EV-68 |  | GATE-68 |
| S40 CL37 G39 | RISK-69 | V33 | SEC-133 | ADR-009 | PH-P9 | TEST-69 | EV-69 |  | GATE-69 |
| S2 CL17 G33 | RISK-70 | V34 | SEC-134 | ADR-011 | PH-P2 | TEST-70 | EV-70 |  | GATE-70 |
| S15 CL04 G8 | RISK-71 | V35 | SEC-135 | ADR-012 | PH-P0 | TEST-71 | EV-71 |  | GATE-71 |
| S43 CL05 G31 | RISK-72 | V36 | SEC-136 | ADR-004 | PH-P8 | TEST-72 | EV-72 |  | GATE-72 |

## Supplemental paths · original IDs unchanged

For each audit supplement, the original V rows provide supporting context and [the supplied audit §8.2](../research/audits/2026-12-16/SeriesWeave_Independent_Engineering_Audit.md) gives the additional challenge. Apply controls from first exposure, including P0 where applicable. Phase denotes the integration review, never a permission to defer a necessary guard. New risks are defined in [RISKS_AND_OPEN_QUESTIONS.md](RISKS_AND_OPEN_QUESTIONS.md), obligations in [SECURITY.md](../technical/SECURITY.md), schedules in [TESTING_STRATEGY.md](../technical/TESTING_STRATEGY.md) and gate decisions in [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md).

| Audit | Risk | Related V | Requirement | Decision | Phase | Test | EV slot | Observed evidence | Gate |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SV-01 | RISK-SV-01 | V5 V6 V12 | SEC-SV-01 | ADR-003 | PH-P2 | TEST-SV-01 | EV-SV-01 |  | GATE-SV-01 |
| SV-02 | RISK-SV-02 | V2 V3 V4 V5 | SEC-SV-02 | ADR-003 | PH-P2 | TEST-SV-02 | EV-SV-02 |  | GATE-SV-02 |
| SV-03 | RISK-SV-03 | V14 V27 V35 | SEC-SV-03 | ADR-012 | PH-P0 | TEST-SV-03 | EV-SV-03 |  | GATE-SV-03 |
| SV-04 | RISK-SV-04 | V13 V14 V34 | SEC-SV-04 | ADR-011 | PH-P2 | TEST-SV-04 | EV-SV-04 |  | GATE-SV-04 |
| SV-05 | RISK-SV-05 | V17 V24 V25 V26 | SEC-SV-05 | ADR-008 | PH-P9 | TEST-SV-05 | EV-SV-05 |  | GATE-SV-05 |
| SV-06 | RISK-SV-06 | V8 V25 V30 | SEC-SV-06 | ADR-001 | PH-P10 | TEST-SV-06 | EV-SV-06 |  | GATE-SV-06 |
| SV-07 | RISK-SV-07 | V3 V5 V17 | SEC-SV-07 | ADR-008 | PH-P9 | TEST-SV-07 | EV-SV-07 |  | GATE-SV-07 |
| SV-08 | RISK-SV-08 | V11 V24 V25 | SEC-SV-08 | ADR-009 | PH-P9 | TEST-SV-08 | EV-SV-08 |  | GATE-SV-08 |
| SV-09 | RISK-SV-09 | V11 V33 V34 | SEC-SV-09 | ADR-009 | PH-P9 | TEST-SV-09 | EV-SV-09 |  | GATE-SV-09 |
| SV-10 | RISK-SV-10 | V6 V13 V15 | SEC-SV-10 | ADR-011 | PH-P2 | TEST-SV-10 | EV-SV-10 |  | GATE-SV-10 |
| SV-11 | RISK-SV-11 | V14 V27 | SEC-SV-11 | ADR-007 | PH-P7 | TEST-SV-11 | EV-SV-11 |  | GATE-SV-11 |
| SV-12 | RISK-SV-12 | V19 V20 V32 | SEC-SV-12 | ADR-011 | PH-D1 | TEST-SV-12 | EV-SV-12 |  | GATE-SV-12 |
| SV-13 | RISK-SV-13 | V10 V21 V32 | SEC-SV-13 | ADR-010 | PH-P1 | TEST-SV-13 | EV-SV-13 |  | GATE-SV-13 |
| SV-14 | RISK-SV-14 | V11 V22 V33 | SEC-SV-14 | ADR-009 | PH-P9 | TEST-SV-14 | EV-SV-14 |  | GATE-SV-14 |
| SV-15 | RISK-SV-15 | V5 V22 V27 | SEC-SV-15 | ADR-005 | PH-P3 | TEST-SV-15 | EV-SV-15 |  | GATE-SV-15 |

## Additional semantic links

| Trace group | Gap in the present oracle | Required additional observation |
| --- | --- | --- |
| 01, 14 and V27 | Cancellation tests reachability but V14 covers semantic mismatch | Also link V27 and the independent output inventory. Require true changed, unchanged, unsupported and omitted cases. |
| 02, 09, 19 and V16 | Out-of-order alone cannot demonstrate precision boundaries | Test overlapping periods, unknown issuer time, prospective notice and conflict without new facts. |
| 03 and V13/V20/V34 | One removed grant omits inherited outputs | Revoke after labels, embeddings, aggregate and backup. Assert current denial after restore. |
| 04, 20, 23 and V23 | Matched score inputs alone cannot establish improvement | Preserve original parity oracle. Add signed gains, attribution, subgroup and probability refusal checks. |
| 05, 16 and V8/V30 | Zero bytes alone misses metadata and cursor leaks | Check denied operation IDs, timing envelopes, counts, reset after rollback and cross-target references. |
| 06, 24–27 and V35 | Descriptive reporting alone cannot certify custody | Require independent signed exposure, frame, unknown outcomes, attrition and stakeholder evidence separately. |
| 07, 12–13, 29 and V17/V33 | One head alone cannot guarantee delivery or recovery | Separate authorization, atomicity, read integrity, destination evidence and witness freshness. |
| 08–36 overall | Individual observations do not jointly prove a phase | Keep critical preconditions attached to earlier exposure even if the named integrated phase is later. |
| 37–72 overall | Copied checks such as inspect, verify or exercise lack a complete expected state | Add the adverse and permitted states above, concrete environment, actual independent observer, expiry and residual. Do not fill EV by reference. |

**Future evidence contract.** Use an immutable manifest ID, mandate, requirement and test revision, environment and code digest, input rights and fixture hashes, independent expected result, actual outcome including all failures, effect inventory, clocks, observer, date, retention, decision and supersession. A desk check never writes EV-01 through EV-72. Coverage exclusions carry rationale and a disabled feature.

For example TEST-04 demonstrates parity, not improvement. It must be joined with the locked paired endpoint and the complementary controls in SW-P0-R2. A matching ID in two files never supplies the observed evidence.
