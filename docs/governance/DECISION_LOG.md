# Decision and approval register

**Provisional** · Depends on [TRD.md](../canonical/TRD.md) · Record trade-offs and reversal.

## Authority record · revision 2 · 16 December 2026

Source is the owner's explicit controlled remediation instruction, covering the reviewed package and narrowed initial scope. O01 and O02 only. Effective upon receipt for this private review cycle. O01 ends at handoff and O02 remains the working boundary until revised. No cryptographic signature or exact message timestamp is asserted. The reviewed package checksum inventory has SHA-256 `7e9649a8230cabbb8a6fcee96669a6b9cd90ee011aecf42225a30c1f9d55aeb8`. The initial D0/D1 request remains historical. No ADR, threshold, budget, appointment, data action or release was approved. A general instruction to continue cannot expand this authority.

## Owner checklist

| Decision | First gate | Choice or recommendation | Alternative | Consequence |
| --- | --- | --- | --- | --- |
| O01 · approved | Documentation only | Prepare a local private remediation diff and audit. Stop for review. | Further edits require scoped authority | No push, settings change, study or merge. |
| O02 · approved | Initial product scope | One maintainer, two bounded UTF-8 CSV editions, one target, registered outputs and typed transformations. | Workbook work needs new scope | No admission of a specific source, feature implementation or raw MRET. |
| ☐ O03 | Full build | One permissioned recurring exception and a timed simpler workflow comparison before build. | 3–5 workflows for broader discovery, or stop | A credible need motivates a prototype. No market or time-saving claim from one case. |
| ☐ O04 | P0 | Preserve v1 and RP1. Review the new prospective SW-P0-R2 draft separately. | Revise and version before access, or hold | No authenticated earlier freeze. This proposal cannot approve itself. |
| ☐ O05 | P0 | Two untouched agencies, separately governed development, six disjoint components, 12 layouts minimum. | Disjoint families in a new narrower protocol | Fresh agencies test transfer. Family-only data changes the claim and cannot rescue the main gate. |
| ☐ O06 | P0 | Require direct, ID, template, cascade and B0–B3. Lock a development winner and matched comparator. | Conventional-only feasibility with no AI gate | Protects against a weak comparison. Missing required arm blocks gain. |
| ☐ O07 | P0 | Adopt the proposed all-block ledger, conservative intersection, three required control comparisons plus attribution and safety floors in R2. | Change margins prospectively with harm rationale | Avoids rewarding omissions or guessing. Confirmation and operations need new decisions. |
| ☐ O08 | P0 | Three questions and 20 active minutes per arm per producer, whichever comes first. Equal charged bank, fixed order, no automatic release. | Six with same time in a separately costed protocol, or no questions | Preserves v1 count, adds a time limit. Simulated costs cannot demonstrate real savings. |
| ☐ O09 | P0 | Use a 60 total person-hour stop, one job, 12 machine-hours, 10 GiB and existing hard limits. | Rebudget prospectively or commission descriptive work only | Preserves a cheap failure path. No hidden overtime or automatic extensions. |
| ☐ O10 | P0 | Secure a real steward, two blind readers, adjudicator, independent science and rights review with conflicts recorded. | Separate solo diagnostic only | Understaffing blocks independent evidence. No agent or second account can replace people. |
| ☐ O11 | Per use and release | Permit only documented item, purpose, audience and retention combinations. Keep unknown uses denied. | Exclude the asset or obtain specialist clearance | Code licence and author consent remain separate release decisions. |
| ☐ O12 | P0 design then build | Allow review of local CLI, verified isolation and single SQLite authority. Decide individual ADRs only when relevant evidence exists. | Fixture-only scope if isolation unavailable. Later shared database study | Avoids asking for a stack commitment. Raw input stays closed until qualified. |
| ☐ O13 | Processing and publication | Single registered output inventory, allowlisted transformations, suppression hold, no external delivery. Require independent custody for real publication. | Preview-only with simulated roles | Limits exposure. No independent approval, witness or shared assurance by simulation. |
| ☐ O14 | Exposure then production | Name a security reviewer and private incident route, require enabled checks first. Set service risk and recovery limits separately. | Keep affected paths disabled | Avoids making service objectives a prerequisite for a private paper review. |
| ☐ O15 | Repository and release | Private history, explicit safe paths, two-person review where possible, retain evidence under policy. Review available protections separately. | Manual ref, diff and approval log if enforcement unavailable | Do not change settings implicitly. Export a new redacted tree only with permission. |
| ☐ O16 | Optional extensions | Default off. Require a documented residual and matched ablation per extension. | One separately funded and approved study at a time | No tool quota, paid API or infrastructure prerequisite. |
| ☐ O17 | Build and scheduling | Plan 8–12 developer hours per week, cap local MVP at 180 developer hours after P0 and reforecast. | Lower scope or pause for staffing | Do not promise dates or free reviewer labor. No recurring service spending. |
| ☐ O18 | Demonstration or release | Keep AEGIS as demonstrated flagship. Require independent replication, failure disclosure, rights and exact audience before new claims. | Private design description only | An offline demonstration may precede deployment. No cross-task superiority score. |

Resolve O03–O14 only where the affected activity requires them. O15 does not authorize changing settings. O16–O18 govern later extensions, scheduling and claims. The immediate decision is acceptance or revision of this diff. A commit, push, phase transition, paid expense and unseal each require explicit authority.

## Architecture review · all provisional

The disposition refers to the audit challenge. A confirmed argument is still a proposal. Preserve the [original ADR register](../../research/continuation-2026-12-16/ENGINEERING_REVIEW.md). No change to decision identities.

| Decision | Review disposition | Proposed local choice | Falsifier or reversal | Reviewer |
| --- | --- | --- | --- | --- |
| ADR-001 | Requires an experiment | One SQLite writer. Shared PostgreSQL deferred | Busy, disk-full, crash, FK and snapshot tests. Reject any lost committed record. Require independent RLS tests before sharing | Database lead |
| ADR-002 | Deferred with justification | Indexed SQL adequate as starting hypothesis | Only trial DuckDB after repeated scan bottleneck. Drop on stale projection, precision drift or no p95 benefit | Platform lead |
| ADR-003 | Requires an experiment | Dedicated OS-confined helper. Ordinary subprocess insufficient | Prove deny rules outside helper, no unrelated files or inherited connections. If unqualified, fixture-only | Security lead |
| ADR-004 | Deferred with justification | Deterministic evidence and exact spans | Unsupported or revoked citation must fail. Add an LLM only after measured reviewer benefit | ML lead |
| ADR-005 | Confirmed | Strong practical routes must precede B4 | Same candidate IDs, budget and solver. Retire on no isolated gain | Science lead |
| ADR-006 | Partially confirmed | Manual review default. Costs retained as sensitivity | Test empty support, overload and novel agency. No automatic action from unqualified scores | Review lead |
| ADR-007 | Confirmed | SQL adjacency and cycle-aware traversal before learning | Cancellation, alias, rounding and missing edges checked against full rebuild. Unknown never becomes zero | Metadata lead |
| ADR-008 | Requires an experiment | Prefer small immutable SQL BLOBs inside the local transaction over files plus pointer | Measure write amplification, rollback, disk exhaustion and full restore. Use versioned files only after separate durability proof | Publication lead |
| ADR-009 | Requires owner approval | Independent witness necessary for rewrite-detection claims | Compare signed monotone roots outside admin domain. No witness means a local demo only | Security lead |
| ADR-010 | Confirmed | Native CLI and bounded serial work first | Escalate to service or container only for measured isolation, portability or load needs | Platform lead |
| ADR-011 | Requires owner approval | Grant by purpose and descendant, expiry and audience | Revoke parent after deriving label, cache, model and export. All later unauthorized access must fail | Rights steward |
| ADR-012 | Confirmed | Group by agency, lineage and chronology | Mirror and template overlap invalidate affected sample. Family-only track requires distinct claim | Science lead |

For a future decision append stable ID, revision, dated signer and authority, artifact digest, UTC effect, alternatives, dependencies, expiry and reversal. Require prospective scientific signatures before study activity. This ledger contains no such signatures.
