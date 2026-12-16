# Typed research records

**Provisional** · Depends on [DATASET_PROVENANCE.md](DATASET_PROVENANCE.md) · Validate annotation schema.

Treat the following as a candidate versioned dictionary. The metadata steward must verify precision, null vocabulary and crosswalks on each new producer. Preserve native strings alongside normalized fields in controlled storage. Compare typed records against a flat label-only baseline.

| Record | Required fields and types | Consistency rule |
| --- | --- | --- |
| Edition | authority, family, surface, native ID as text, SHA-256 bytes digest, URL, publication and replacement instants with zone and precision, capture UTC, rights ID | Unknown event time remains null with reason |
| Region | edition pair, sheet, inclusive one-based row and column bounds, axis order, ordered header spans, unit span, notes, native state | Missing region requires an absence or extraction-failure reason |
| Concept version | measure, definition span, population, direction, geography, grain, adjustment, frequency, flow or stock, denominator, currency, price and reference basis | Code equality alone cannot merge versions |
| Observation | concept, period bounds, state, raw symbol, decimal value if numeric, dimension, unit, multiplier and precision | Zero is observed numeric. Preserve blank, missing, not due, not applicable, withheld, suppressed, deleted, withdrawn and unreadable distinctly |
| Relation | pair, source and target ID sets, universe digest, relation, compatibility axes, transform and rationale | Equivalent, convertible, split, merge, incompatible, no-counterpart or unresolved. Unknown truth has no negative label |
| Event | affected release keys, notice span, event time, issued status, independent cause flags | Unknown intent stays unknown. Evidence required for withdrawal or deletion |
| Impact | event, output version, scope, edge kind, span or run, reachability, typed values, precision, comparator, other input and transform hashes, proof, exclusions | Outcome is changed, unchanged at precision or unknown |
| Vote | packet digest, guideline revision, pseudonym, initial and final choices, alternatives, decisive evidence and time available, confidence, elapsed seconds, revisions | Preserve individual votes and third decision separately |

Compatibility axes for dimension, scale, currency, base and definition each take same, documented transform, conflict or unknown. Keep interval precision distinct from numeric precision. Restrict original text, vote identities and target truth to their authorized views.

## Keys, precision and nullable states

Use the [logical key](../canonical/BACKEND-SCHEMA.md) with versioned dimensions, valid period and grain. A CSV span uses artifact revision, record and field position from one, and byte bounds where available. Sheet coordinates apply only to disclosed or future workbook cases. Preserve decimal scale, uncertainty, zone, time precision and a source for each meaning axis. A missing optional field has a reason. Suppression requires a protected state, deletion requires explicit evidence, a no-counterpart requires an exhaustive universe and unknown truth remains nullable. Never fill one with another.
