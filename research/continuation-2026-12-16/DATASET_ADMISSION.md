# Data admission decision · 16 December 2026

This audit supersedes the binary-access limitations in the earlier impact review. The [ledger](DATASET_AVAILABILITY_LEDGER.csv) gives each file's URL, UTC retrieval, bytes, SHA-256, release and supersession evidence, identity, location and bounded permission. No original workbook, model or paper is committed. Data sources are credited below. The terms assessment applies to the specified extracts only.

**Four independent agencies have usable public examples for designing the benchmark. Zero blind publishers are admitted.** All examples inspected here belong to the disclosed research set. There is no evidence yet of 60 independent sampling opportunities meeting the planned allocation. Reusing these examples for selection or final scoring would contaminate the comparison.

## Bracketing the ONS correction

Source: Office for National Statistics, UK trade, release 16 July 2026, observation May 2026. Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Values transcribed and compared for research. No endorsement implied.

| Surface | Initial July release | July correction | August release, same May observation |
|---|---|---|---|
| Series CSV and JSON, separately for BOQM and BPBN | v144, CSV row 507, 21552.37 and 0 | v145, row 507, 2.15 and 877 | v146, row 508, 2.98 and 667 |
| MRET sheet data | v147 AG1174 / BT1174 | v148 AG1174 / BT1174 | v149 AG1175 / BT1175 |
| Publication sheet 18 - UK Trade in Oil | v108 SV8 / SV9 | v109 SV8 / SV9 | v110 SW8 / SW9 |

**B3.** All four surfaces agree numerically at all three vintages for both measures. JSON uses months with date 2026 MAY. In both July MRET files, AG2 and BT2 identify the CDIDs and A1174 supplies the month. In Table 18C, FC8:FG9 specify commodity, measure, direction, area and CDID, SV4 identifies May. August shifts the row and column. Match keys, never fixed positions. December X36–37 is a later revision only. The CSV pairs each differ only in the May row. Comparison of decoded nonempty cell values by coordinate across 24 publication sheets found only SV8 and SV9 changed. The July MRET worksheet contains 1,918,316 cell elements and only the two stated cell payloads differed. This concerns data values, not styles, binary identity or a causal dependency.

**G11.** Monthly seasonally adjusted world crude oil exports, balance of payments basis, SITC 33O. BOQM is in **million tonnes** in these releases, from FD8 and Notes B10. BPBN is average GBP per tonne, FD9 and Notes B11. The broad £ million heading and cover do not override the row-level measurement. The series unit and pre-unit fields are empty. MRET titles alone are insufficient. BQNI at SV7 remains £1,886 million. As a consistency check, 2.15 × 877 ≈ £1,885.55 million. Rounding is compatible. This does not identify the cause of the original error or prove that one series was computed from the other.

**Archive semantics.** X56 and X57 are direct ONS dataset JSON. The updateDate on each previous version identifies its replacement. In both histories the preceding version was superseded at 06:00 UTC on 16 July. MRET v147 was superseded at 11:51:42.613 UTC, also the v144 updateDate in the series histories. The publication workbook v108 was superseded at 12:08:03.147 UTC. Both carry the correction notice. Their successors remained until 13 August 06:00 UTC. Thus the identified pairs bracket this correction in each archive. The exact difference is **980.534 seconds**. Truncation to minute precision in British Summer Time gives 12:51 and 13:08. The publisher documents a processing mistake but does not explain the separate update schedule. Neither website visibility at every instant nor platform receipt is inferable. The equal midnight-local JSON release dates do not time the correction. Repeated identical version entries count once. QNA v54 is unrelated and was superseded by a correction on 3 February 2026 (X58).

**Notice and timestamp scope.** The X56 v147, X57 v108 and both v144 notices name Worksheet 18, MRET, BOQM and BPBN. ONS reports no other values or bulletin affected. This is a publisher statement beyond the inspected files. The ledger uses the preceding supersession as an archive start proxy. The series rows use MRET boundary times, corroborated at v143–145 in both archived series histories. The v146 end is the MRET v149 replacement boundary, not an independently observed series availability event. For QNA the X58 v54 notice concerns Consumer trends, 1985–1997. No QNA correction pair was claimed. For non-ONS files different releases coexist, so no end-of-availability time was inferred.

**Method.** Bounded HTTPS requests to official file, generator and /data endpoints. SHA-256 before admission. Inspected ZIP entries and inert XML or shared strings without executing workbook content or dereferencing links. Cross-checked version identifiers against archived notices. MRET reports dimension A1 despite populated cells far beyond A1. A reader trusting the dimension may silently truncate the sheet. The proposed 500,000-cell limit would exclude the MRET files. Preserve this rejection in coverage. Qualify an isolated streaming path before accepting that class, without silently raising caps.

## Independent examples and natural negatives

| Publisher and observation | What changed | Negative or ambiguity evidenced | Use boundary |
|---|---|---|---|
| ABS, International Trade in Goods Table 1 June and July 2026 editions, X7–9 | June seasonally adjusted monthly balance A2718594C at B670 changed 1929 to 2341 million Australian dollars. A670 = 46174, 1 June. | Same balance label at M1, same units, trend A2718674C at M670 changed 340 to 969. Different adjustment despite matching label. | Pair suitable for building revision and matching instructions. No specific error notice established. |
| US BEA Q2 2026 GDP, X10–12 and X50 | Real growth in E10 changed from 1.5% second estimate to 2.2% third, annualized. The old second estimate moves to E11. | 2.2 in August F10 is GDI. Same number as September E10 GDP, different concept. C10 is a nominal level. | Strong test of vintage identity and units. Historical worksheet exposes answers. Mask later rows for prediction. |
| Stats NZ, March and June 2025 releases, X59–60 | Table 3 March agriculture, forestry and fishing, SNEQ.SG01RSC02B01A01, O10 3779 to M10 3725, NZD millions in 2009/10 prices, seasonally adjusted. N10 is R, explained by A39. | June O10 is 3715 for a different quarter. Table 1 D6 and F6 distinguish growth from its percentage-point contribution. Table 3 B34 warns against addition. | Useful for displacement, revision flag and non-additivity. |
| ONS July, X56–57 | See the three-vintage comparison. | Table 18 rows 7–9 share commodity and direction but have value, volume and unit-value dimensions. August SV8 refers to April. | Development demonstration. Do not use a disclosed event as a test label. |

B10 examples are observed incompatibilities for the annotation guide. They establish neither double-reviewed labels nor the prevalence of naturally ambiguous cases. The agencies are distinct statistical producers. Shared concepts, redistributions and common templates must still be checked. No sealed material was opened.

## Rights and promotion rules

Discovered = an authoritative lead. Accessible = bytes retrieved. Inspected = content, identity and rights indicators examined. Legally admitted here means the research review found a basis for the stated use only, subject to attribution and exclusions. Benchmark construction additionally requires comparable keyed observations. Sealed evaluation additionally requires an independent steward, unseen connected families, preregistration, lawful handling, human labels and sufficient frame depth. Unknown stops the affected use. Excluded from one use does not imply a universal prohibition.

* **ONS A6**. S2 and X47. Checked all seven listed ONS workbooks including QNA and the separate series files. No contrary rights notice found in inspected data or package text, no ONS workbook media, no identified third-party component in the two selected aggregate series. Cover A3 names ONS. External hyperlinks in the publication sheets were not followed. Restrict use to aggregate observations and metadata under OGL with source and licence. QNA cleared for metadata inspection only. No permission inferred for logos, imagery, personal data, linked works, third-party rights or whole-file republication.
* **ABS**. Source: Australian Bureau of Statistics, International Trade in Goods June/July 2026, Table 1, © Commonwealth of Australia 2026. Index A35 and X9. Derived comparisons, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Both files contain an image. Exclude it, branding and any third-party content.
* **BEA**. Source: U.S. Bureau of Economic Analysis. ReadMe and Vintage History reviewed. No superseding restriction found on selected figures. X12 and X50 indicate public-domain default for BEA material. Exclude logos and third-party works.
* **Stats NZ**. This comparison uses Stats NZ data under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), X49. Table 3 A41 credits Stats NZ. No contrary notice found for these cells. Exclude photos, graphics, logos and external content. The shown differences are our comparisons.
* **A10**. StatSheets v1.1.0 X46 and X61 distinguish MIT code, CC BY 4.0 cell and range annotations and publisher-specific spreadsheets. DataCite's top-level MIT entry is insufficient. Before releasing annotations preserve Gauquier, Manolescu and Senellart, title, DOI, licence and modifications. Raw files require per-origin checks. X62 confirms CC0 metadata for GitTables, conflicting with S11 collection and inherited rights. Keep excluded.
* Keep original assets private. Record each use independently, including internal processing, training, public annotations and model distribution. For public release prefer IDs, spans and independently authored labels where authorized, omit reconstructable source text unless cleared, retain credit and change records. Separate original data, reviewed human labels, weak labels, explicitly artificial fixtures and withheld truth. No blanket training or redistribution decision.

## Additional routes

| Agency | Evidence | Disposition |
|---|---|---|
| Eurostat | X34 PEEI changed vintages only, S6 exceptions | Structured temporal candidate. Check geography and provenance. No historical spreadsheet pair admitted. |
| World Bank | X51 GEP forecasts and archive | Discovered. Distinguish forecast horizons and revisions, require edition-level rights and matched files. |
| OECD | X53 historical coverage and forecasting methods | Discovered. Freeze edition and country coverage. A later estimate cannot stand for an earlier release. |
| IMF | X52 WEO transitions and download modes | Discovered. Check vintage versus updated dissemination form, terms and bulk format. |
| RBI | X54 Bulletin current statistics | Discovered. Verify actual prior tables, original producer and reuse before use. |
| MoSPI | X35 GDP base change and Q4 update | Inspected release narrative. No admitted pair or transferable item grant. |
| Statistics Canada | X55 account revision analysis | Inspected explanation. Need matched original table vintages, licence and source keys. |
| ALFRED | S19 | Vintage reference only. A mirror of BEA cannot supply another independent agency. |

**Decision.** Four actual pairs qualify for scoped desk construction with the restrictions above. Three suitable independent blind-study roles remain unestablished. Assign ONS to development only. An independent steward could propose new, disjoint ABS and Stats NZ families with BEA as reserve. If publisher-wide blindness is required after this review, use genuinely untouched agencies or a separate blinded team. Stop rather than weaken the split.
