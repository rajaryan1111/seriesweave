# Owner decision ledger · 2026-12-16 · H1 amendment

The preliminary [member check](H1.md) remains valid for the original scope. After that finding the owner granted two explicit provisions. These supersede only the affected clauses of [H scope](H-SCOPE.md).

1. O03/O11 now allow the EU aggregate alone in place of an individual member. Keep the same Eurostat table, one measure, two successive genuine vintages, all other G2 limits, private development audience and no redistribution. No EA, member, additional publisher or other dataflow. This change alone grants no security exception.
2. O12/O14 one-time pilot exception granted separately. Review rights first, pin official URLs, record hashes before decoding, bound transfer, disk, parser and process memory. Keep untrusted bytes outside the repository in a private isolated directory, parse offline from read-only files and never execute downloaded content. Perform targeted checks before observation import. Stop the affected operation and report in this conversation for any integrity, licensing, security or resource failure. No automatic re-download, arbitrary file reader, independent security claim or broader intake. O14 otherwise remains in force.

## Pre-retrieval contract

Source Eurostat [ei_na_q_vtg](https://ec.europa.eu/eurostat/databrowser/view/EI_NA_Q_VTG/default/table), [DOI](https://doi.org/10.2908/ei_na_q_vtg), [reuse](https://ec.europa.eu/eurostat/help/copyright-notice). Reviewed the flow attribution, API conditions, exclusions and terms in [H1](H1.md) before authorizing either network request. Source statistics, metadata and attribution stay private. Record actual access date, transformations and disclaimer. Eurostat is not responsible for the derived comparisons or conclusions.

Pinned filtered endpoints, dictated by catalogue revision order. Q, CLV05_MEUR, SCA, EU. Calendar quarters from 2021-Q1 through 2026-Q2 inclusive, 22 positions per vintage. This common window avoids joining the first estimate of a new quarter to a nonexistent predecessor. Dates refer to the explicit revdate dimension. Verify actual contents and absence markers before recognizing a vintage.

- [Earlier slice](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/EI_NA_Q_VTG?format=JSON&lang=EN&freq=Q&revdate=2026-10-20&s_adj=SCA&unit=CLV05_MEUR&geo=EU&sinceTimePeriod=2021-Q1&untilTimePeriod=2026-Q2)
- [Later slice](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/EI_NA_Q_VTG?format=JSON&lang=EN&freq=Q&revdate=2026-10-30&s_adj=SCA&unit=CLV05_MEUR&geo=EU&sinceTimePeriod=2021-Q1&untilTimePeriod=2026-Q2)

Two serial GETs maximum. HTTPS with default certificate validation, exact reviewed host and path, no redirects, cookies, credentials, compression, retries, third-party resources or live downloads by the app. Limit 1 MiB per response including reads, 30 s transfer per response, 25 MiB for pilot files. Enforce owner-private regular files, single link, known sizes and digests. Only pinned JSON-stat, at most 22 observations per response and six known dimensions. Cap nesting at 24, integer/decimal token length at 48 and total JSON items at 20,000. Reject malformed or duplicate content and unexpected metadata. Parse with network and file writes denied in a dedicated macOS worker, 30 CPU seconds and existing process-group budget. Validate using offline authored contract tests before importing observations. Existing G historical replay remains separate. No H training while adequacy is unestablished. No public screenshots or production authority.

## Admission result · private receipts

Both URL pins returned HTTP 200 application/json on 2026-12-16 UTC with identity transfer. Each local receipt contains 3,902 bytes. The two SHA-256 digests, in URL order, are

- `d80d8e3a0d49a92a9067cafcf92f2a17dcc63450dfdb7e2e59484bb27c0c2323`
- `595a78babec8b6f49735c31c36cb2dee4ab7a42522938fae580f06f480e02152`

Recorded and made read-only before decoding. Reviewed structural pins passed. A restricted offline process verified ESTAT, the requested dataset, the separate release dates, the six dimensions, 22 positions per slice, no item-specific conflicting rights notice and the common dataset update timestamp. Admit these exact two receipts for the private H development pilot only. No authentication or full-endpoint assurance inferred from a digest. A changed snapshot or failed guard requires a stop. The one-time download grant has been used. Reopen only these local copies.

O14 controls were exercised before parsing. Four local Semgrep rules across five files reported no finding. Six malformed transfer envelopes were refused. The separate macOS worker denied scratch writes and loopback binding. The response filenames came from hardcoded dates. No server filename, embedded URL or metadata instruction was followed. Private incident route is this conversation. No incident observed at admission. Full numerical checks remain H2 work.
