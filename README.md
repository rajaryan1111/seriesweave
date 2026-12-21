# SeriesWeave Ultimate

[Open the Native Workbench](https://seriesweave-ultimate.vercel.app/) · [API](https://seriesweave-ultimate.vercel.app/api) · [Health](https://seriesweave-ultimate.vercel.app/api/health) · [Readiness](https://seriesweave-ultimate.vercel.app/api/ready)

**What changed between two releases, and which evidence supports the answer?** SeriesWeave lets you check a statistical revision, inspect the sources behind the calculation and export a reviewed report.

![Regional rail comparison in the deployed workbench](screenshots/desktop.png)

## Try it in two minutes

1. Choose **Official revisions**. Keep ABMI selected and click **Compare**. The two saved UK national accounts releases put 2024 Q1 at 691,387 and 691,198 million GBP. The API computes a decrease of 189 million GBP. Inspect the evidence, approve the comparison and export the JSON. This compares two historical releases and does not identify the cause.
2. On desktop, open **Guide** and choose the recorded regional rail example. Select June and check the 1,800-trip change. Inspect **Evidence graph** and **Agent trace** to compare Qwen's proposals with the reads and arithmetic the policy allowed. Approve to inspect the context budget or download the report.
3. Search **History** for a case on hold. Compare its available actions. **Retrieval lab** shows recorded lexical, dense and fusion results. Use **Reset demo** to clear the tab's review snapshot.

[Official explorer](screenshots/official.png) · [Recorded agent trace](screenshots/Agent-trace.png) · [Phone layout](screenshots/mobile.png)

## What runs here

| Capability | Public behavior |
|---|---|
| Official releases | Python verifies pinned data, calculates differences, answers supported question forms and rebuilds evidence before review and export. Ten series and 44 aligned comparisons. |
| Fictional Aldermere register | 37 sources at two cutoffs. The backend selects saved editions and verified cases. Twenty recorded examples include six holds. |
| AI | Recorded local Qwen2.5-Coder 1.5B traces and historical diagnostic scores. Live generation, follow-ups, training and arbitrary tools are disabled. Fictional performance does not establish real-world accuracy. |
| Review | Temporary, public practice only. Export before expiry. Exact-title recall uses approved, compatible examples at the chosen cutoff. The latest official preview is held separately. |

```mermaid
flowchart LR
  B[Native Workbench] -->|HTTPS| A[Python guest API]
  A --> O[Verify official release hashes]
  O --> M[Exact comparisons and source evidence]
  A --> D[Recorded fictional investigations]
  D --> E[Cutoff selection and proof lookup]
  M --> R[Review and export gate]
  E --> R
  R -->|Signed tab state| B
```

## Public interface

`GET /api` describes the service. `GET /api/health` checks liveness. `GET /api/ready` checks the signing configuration, case inventory and pinned release files. `POST /api/desk` expects same-origin browser JSON, `X-Desk: workbench` and at most 8,192 bytes. Start with `{"session":"","request":{"op":"state"}}`. Return the latest response's `session` with each new request. Success contains `result` and `session`. Errors contain `error`. A 401 requires a fresh session, 429 requires waiting one minute. See [operations](deskcore/service.py) and [HTTP checks](tests/https_check.py).

Use only the public examples. The browser stores a signed, readable snapshot for one hour. Closing or resetting the tab discards the active snapshot. Appearance preferences persist separately. Anyone with a copied valid snapshot can replay that demo state until expiry. There is no user account, confidential storage, authoritative approval or cross-device sync.

## Deployment and verification

```mermaid
flowchart TD
  S[Reviewed source snapshot] --> H[Check runtime.sha256]
  H --> T[Clean 19-file staging directory]
  T --> V[Vercel Hobby]
  V --> P[Static public directory]
  V --> F[Python functions]
  K[Production signing secret] --> F
  F --> C[Read-only bundled data]
```

The public branch is an isolated source export derived from `98a020bbaaf22bc46d4aea54eef07ea99c33a31e`. The original supervised distribution and its Git history stay local. No automatic deployment or remote build hook is required. Python standard library, HTML, CSS and JavaScript only. No package install or model is required for the service.

From a clean checkout with Python 3.13 or newer, run the following. The HTTP smoke contacts this public demo. The optional browser checks require Playwright and Chrome already available.

```sh
shasum -a 256 -c runtime.sha256
python3 -B -m unittest discover -v -s tests
python3 -B tests/https_check.py
mkdir -p /tmp/seriesweave-screens
node tests/browser.cjs https://seriesweave-ultimate.vercel.app /tmp/seriesweave-screens
node tests/recovery.cjs
```

The owner can additionally run `python3 -B tests/https_check.py --limit` once after a quiet minute. It checks the separate unsupported-method bucket. Process-local limits may reset on instance changes. See [verification, costs and rollback](OPERATIONS.md).

## Data and attribution

* Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Source: Office for National Statistics, Quarterly national accounts, [ABMI](https://www.ons.gov.uk/economy/grossdomesticproductgdp/timeseries/abmi/qna/previous) and [YBHA](https://www.ons.gov.uk/economy/grossdomesticproductgdp/timeseries/ybha/qna/previous). QNA v41 and v42. The archive lists **dates superseded**, 22 Dec 2025 and 31 Mar 2026 respectively. The release fields in the two files are 30 Sep and 22 Dec 2025. Compare the six common quarters starting 2024 Q1 through 2025 Q2. UK seasonal GDP levels in GBP millions, chained volumes and current prices kept separate.
* Adapted from Australian Bureau of Statistics, Australian National Accounts: National Income, Expenditure and Product, December 2025 and March 2026 releases. [ABS terms](https://www.abs.gov.au/website-privacy-copyright-and-disclaimer#copyright-and-creative-commons), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original national aggregate figures only. Exclude logos, brands, microdata and third-party content. Use the levels table, seasonally adjusted, common 2023–24 reference year. Published 4 Mar and 3 Jun 2026. Four common quarters of 2025 for eight measures. ABS-level-1 through 8 are **local** positional IDs. Headers show a start and end quarter. The level belongs to the ending quarter. Per-person dollars are separate from dollar millions.
* Local changes include extraction, labels, period alignment, fractions, differences and summaries. No agency endorsement. [Artifact manifest](deskcore/vintages.tsv) gives name, official URL, actual UTC retrieval instant and SHA-256 in that order. [Normalized records](deskcore/observations.json) link both local vintage IDs and publication dates on every row. Only these derived fields and provenance travel in the package. Website markup may change at the same URL. Checksums anchor the retrieved bytes, not publisher signatures.
