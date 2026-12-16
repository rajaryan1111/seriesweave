# Threat model and exposure boundaries

**Desk draft** · Depends on [TRD.md](../canonical/TRD.md) · Link every risk to verification.

Protect private source versions, typed observations, restricted truth, weights, decision history, grants, keys and published outputs. Assume malformed inputs, misleading text, compromised packages, hostile tenants, overprivileged operators, concurrent changes and interrupted external systems. A legitimate user may also approve the wrong version by mistake.

| Boundary | Threat IDs | Denial boundary |
| --- | --- | --- |
| Upload, staging, parser and preview | V1 V2 V3 V4 V5 V6 V12 V31 | No execution, network, path control or active output |
| Tenant, query and session | V7 V8 V19 V28 V30 | No cross-scope reads, shared caches or payload logs |
| Data rights and labels | V13 V14 V20 V34 V35 | No unauthorized derivative, unresolved automatic mapping or contaminated label |
| Build, model and review | V9 V10 V21 V22 V23 V29 V32 V36 | No unsigned substitution, uncontrolled action or silent overload |
| Lineage and temporal history | V11 V15 V16 V18 V27 | No hidden rewrite, duplicate effect or invented dependency |
| Publication and restore | V17 V24 V25 V26 V33 | No partial visibility, stale authority or resurrected access |

The [original assessment](../../research/continuation-2026-12-16/THREAT_REVIEW.csv) owns qualitative likelihood, impact, preconditions and residuals. They describe exposure before qualification. Admin collusion, unseen copies, ambiguous acknowledgements, opaque pretraining and future decoder defects remain material. Revisit on new parser, provider, tenant, permission, model, destination and restore changes. [SECURITY.md](SECURITY.md) specifies the required defensive checks.
