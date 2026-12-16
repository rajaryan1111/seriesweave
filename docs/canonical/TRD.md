# Technical requirements register

**Provisional** · Depends on [PRD.md](PRD.md) · Trace each constraint to test.

This index connects product outcomes to implementation obligations. Treat every line as proposed. The owner and relevant leads must reconcile the ADR alternatives and test oracles in [REQUIREMENTS_TRACEABILITY_MATRIX.md](../governance/REQUIREMENTS_TRACEABILITY_MATRIX.md) before adoption. FR definitions live in [PRD.md](PRD.md). SEC-101 through SEC-136 live in [SECURITY.md](../technical/SECURITY.md). Controls apply from first exposure even where integrated qualification is later.

| ID | Required behavior | Primary dependency |
| --- | --- | --- |
| TR-001 | Late receipt preserves accepted history | ADR-001 |
| DR-001 | No unknown rights on output | ADR-011 |
| MLR-001 | Compare scores under identical decisions | ADR-005 |
| SEC-001 | Deny cross-tenant export | ADR-001 |
| RR-001 | Keep two-publisher estimates descriptive | ADR-012 |
| NFR-001 | Preserve one visible manifest | ADR-008 |
| TR-002 | Bound isolated inert parsing | ADR-003 |
| TR-003 | Serialize authorization and head writes | ADR-008 |
| TR-004 | Order and reconcile delivery | ADR-008 |
| TR-005 | Version transformations and lineage | ADR-007 |
| TR-006 | Reproduce the chosen runtime | ADR-010 |
| TR-007 | Enforce a typed scoped API | ADR-001 |
| DR-002 | Count actual cells and package contents | ADR-003 |
| DR-003 | Preserve units, coordinates and null states | ADR-011 |
| DR-004 | Separate event causes and notices | ADR-007 |
| MLR-002 | Qualify post-assignment probability | ADR-006 |
| MLR-003 | Gate neural extensions on residual errors | ADR-005 |
| MLR-004 | Limit assistance to grounded proposals | ADR-004 |
| MLR-005 | Isolate active review benefit | ADR-006 |
| RR-002 | Separate frame and label authority | ADR-012 |
| RR-003 | Require independent set labels | ADR-012 |
| RR-004 | Power confirmation independently | ADR-012 |
| RR-005 | Verify recurring analyst need | ADR-006 |
| NFR-002 | Measure local resource ceilings | ADR-010 |
| NFR-003 | Resume recovery under a new fence | ADR-009 |
| NFR-004 | Diagnose without leaking payloads | ADR-009 |
| NFR-005 | Provide accessible evidence review | ADR-010 |
| NFR-006 | Qualify workload and operating cost | ADR-010 |
| TR-008 | Keep analytics replaceable and scoped | ADR-002 |
| MLR-006 | Version and withdraw a scorer | ADR-005 |
| SEC-002 | Qualify the actual enabled surface | ADR-010 |
| RR-006 | Keep public claims within evidence | ADR-012 |

Every interface carries a scoped identity and version, validates input before use and returns a typed hold or denial on uncertainty. Require an independent expected result for each contract. A lower-resource profile can reduce eligible workloads or disable an optional component. It cannot relax permissions, proof requirements or history guarantees.

## Configuration boundaries

For a solo trial, use explicit local scope with no shared users. For shared access require full tenant isolation and concurrent policy tests before enabling a second tenant. Security rows tied to a later phase also apply to any earlier pilot using the same capability, including training inputs and model loading. P0 must preregister its own minimal implementations and oracles under a separate mandate. A desktop demonstration cannot qualify a shared deployment.

## Additional obligations under the existing requirements

Apply the [supplemental cases](../governance/REQUIREMENTS_TRACEABILITY_MATRIX.md) at first exposure. TR-002 requires independently observed OS containment, deny-by-default input type and process-tree enforcement. TR-001 and DR-003 require the complete scoped period key, versioned evidence, composition-safe suppression and distinct unauthorized states. TR-003, TR-004 and NFR-001 require guard-time freshness, durable replay, read pins, deletion fences and an incomplete-response outcome. NFR-003 requires an independent witness for protected reopening. MLR-001 and RR-003 require real independent labels, matched score-only attribution, a complete scoring denominator and a signed clock. SEC-SV-01 through SEC-SV-15 refine the historical controls. None is qualified.

TR-007 shared transport and NFR-006 service qualification do not block a local non-networked report. Scope exclusion requires a recorded reason and withholds the corresponding claim. The parser, rights, scientific custody and fallback behavior cannot be excluded when their inputs or actions are enabled.
