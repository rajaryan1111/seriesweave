# What the publisher actually changed

16 December 2026 · Research proposal · G2, G5, G17, G30, G34

**Decision.** Evaluate the ability to identify affected published outputs at a declared precision. Keep cell-level causal replay separate and blocked. Three notices within one survey still describe one event. These are evidence leads disclosed during research and must stay out of any blind evaluation. Source IDs resolve in [original](SOURCE_VERIFICATION.csv) and [additional](SUPPLEMENTARY_SOURCES.csv) registers.

## Evidence strong enough for a future reviewer to check

| Event and evidence | Declared change | Explicit limit | What it tests |
|---|---|---|---|
| Australian Bureau of Statistics (ABS), National Accounts, 4 Dec 2024 release, 19 Dec statement, X1 Table 1 and X2 | Overstated population estimates affected quarterly, seasonally adjusted chain volume GDP per capita growth. March 2024 was −0.4% and should have been −0.3%. June was −0.5% and should have been −0.3%. | GDP growth unchanged to five decimal places. September per capita growth unchanged at the displayed precision. ABS planned to incorporate changes next release without reissuing this vintage. | Distinguish a counterfactual correction from an issued file, and preserve precision. The two quarters share one cause. |
| ABS, X2, updates and release history | Non-farm GDP and unit labour cost errors in tables 24 and 42, with warning and subsequent update | Total GDP and farm GDP unaffected by this correction | One publication can contain multiple events. Do not merge by release date alone. |
| Office for National Statistics (ONS), provisional ASHE 2022, X3 section 6 and Figure 2, X4 and X28 | Coding error. On 18 July 2023, the reported approximate count of jobs below the minimum or living wage changed from 509,000 to 335,000, share from 1.7% to 1.2%. The notice names the distribution by 10p bands and jobs below minimum wage by category datasets. | No effect reported on median or deciles, prior years unaffected. Small mean effects are not zero. | Trace a named survey to multiple outputs. No evidence here that one specific workbook caused the bulletin. |
| ONS QNA archive, X5, 13 Oct 2025 | Services exports split between EU and non-EU for 2024–25 | Total services exports and imports unaffected | A real test against flagging every ancestor total. No inference about individual cells without IDs. |
| ONS trade, S3–S5 | 16 Jul 2026 correction at 13:08 covers sheet 18 and MRET. v144 May observations on archived pages are BOQM 21552.37 and BPBN 0. | Notice limits scope and excludes bulletin values. v145 pages unavailable here. | No inferred oil scale, error mechanism, identical workbook values or presumed immediate pre/post pair. Reconcile earlier cached evidence before admitting. |
| US Bureau of Economic Analysis (BEA), X10–X11 | Q2 2026 annualized real GDP growth from 1.5% in second estimate to 2.2% in third. Annual update coincides. | Subsequent Oct 1 edit to source assumptions lines 105–106 on Third tab explicitly left NIPA data points unchanged. | Separate a scheduled revision (+0.7 percentage point) from a supplemental file edit. No claim that the latter caused the former. |

**Implication for Volume 7 §7.4.** A static formula, declared lineage or a logged read supports an edge. It cannot establish that an output changed. In the example f(x,y)=x+y, changes (+1,−1) leave the total unchanged. Rounding, filters and inactive branches give other counterexamples. An incomplete graph may miss true descendants as well as include spurious ones. A statement of no effect to five decimals is not equality at arbitrary precision.

## Evidence and scoring contract

1. Identify the event, old and new source versions, output identifier, measure, valid interval, unit and precision. Distinguish publisher announcement, prospective remedy and actually issued artifact. A later release with many changes cannot isolate one cause.
2. Record **edge** as explicit (formula reference or versioned transformation specification), observed (run with input/output versions), inferred (name or structural similarity), or unknown. X6 describes direct and indirect influence. S21 describes run events. Record scope, direction and confidence separately. A run can be observed without the output changing.
3. Record **outcome** as changed, unchanged at precision, or unknown. Attach evidence class publisher assertion, independently compared versions, or isolated recomputation. Require exactly matched transformation, other inputs and environment for causal replay. Reserve proven computational impact for isolated evidence. Never run embedded code or spreadsheet formulas. Use only an independently reviewed safe reconstruction in a later authorized phase.
4. Obtain dependency candidates from parsed inert reference tokens, declared lineage, signed run manifests, public transformation revisions and report source notes. For each, require immutable source and output identity, span, timestamp and scope. Missing manual copies stay unknown. No public executable chain has been admitted.
5. Build an independently enumerated output universe per event before prediction. For T5a, score publisher-declared effects. T5b requires isolated replay. Keep both denominators separate. On adjudicated outcomes count TP, FP, FN, TN and abstentions. Precision = TP/(TP+FP), recall = TP/all known positives including abstained positives. Report prediction coverage, unknown fraction and counts by event. Undefined ratios stay undefined. Flag predictions on unknowns as unsupported, never silently count them as errors or successes. Compare against all reachable and no-change rules. Report no population metric on these examples.

## Admission decisions

The [ledger](DATASET_AVAILABILITY_LEDGER.csv) records actual XLSX destinations resolved from official links. The web reader could not retrieve binary bytes. No workbook was hashed, opened or cleared in this continuation. Missing hashes are deliberate. The candidate frame has three agencies, **zero newly admitted pairs**. The ABS trade files are separate from the population case.

| Source | What the evidence allows us to consider | Restriction pending review |
|---|---|---|
| ABS X7–X9 | Same numbered trade workbook at two distinct release paths. Website default CC BY 4.0 with attribution. | Exclude third-party material, unit records and protected branding. Check file terms, changes, credit and scale. |
| BEA X10–X12 | Two dated Vintage History links. Public-domain default with exceptions. Credit BEA. | Check embedded third-party rights, exclude logo, compare contents for rolling overwrites. Vintage history may expose the answer directly. |
| ONS S2–S5 and X5 | Generally OGL with exemptions. Check exact source and credit. | Check exclusions in each workbook and accompanying notices. No blanket grant for third-party images. |
| Eurostat S6–S7 | Statistical reuse generally requires acknowledgment. Disclose modifications and disclaimer. | Commercial exclusions include external sources and countries outside the listed groups. Check country cells and notices individually. Policy alone establishes no vintage pair. |
| StatSheets S8, SpreadsheetBench S9–S10 | Potential T1 structure supervision. Separate code, annotations, original files and derived products. | S8 snippet insufficient for grants. S9 card CC BY-SA 4.0 does not clear original workbooks. No admission. |
| GitTables S11–S12, WDC S13–S14 | Comparison literature only. | Exclude GitTables pending reconciliation and per-table terms. No express usable grant located for WDC in inspected text. Exclude both WDC sets. |
| MiniLM S44 | Model card declares Apache 2.0. | Pin snapshot, files, licence and notices, verify origin. Model terms cannot clear training content. |

For each asset record original URL, retrieved UTC, observed headers, byte count, digest, version and supersession, attribution text, exceptions, jurisdiction, reviewer, expiry and terms snapshot. Decide download, internal processing, annotation, training, redistribution of raw and derived data, commercial use, model release and public repository **independently**. Unknown blocks the affected action. Rights revocation freezes publication and triggers descendant review. Keep worksheet content and potentially reconstructable annotations private. This is a research control, not legal clearance.

**Next admission check.** Verify lawful access first. Retrieve only two small source files per family, hash before parsing, compare IDs, sheets, dates, shared periods and publisher correction logs. Verify no alias, silent replacement or duplicate content. Require a feasible unseen family per held-out agency. Preserve failures. No new publisher qualifies merely because a release page exists.

## ONS correction sequence reconstructed from the archive

Read the archive table from the perspective of the column **Date superseded**. The linked file is the one replaced at that time. Numbers are local to the series, dataset or workbook. A join on version number alone would combine different releases.

| Surface | Superseded at July correction | Next archived version, superseded at August update | Source |
|---|---|---|---|
| BOQM and BPBN per-series CSV links | v144 on 16 July | v145 on 13 August | X38, X39 |
| MRET dataset workbook | v147 on 16 July at 12:51 | v148 on 13 August | X40 |
| UK trade publication workbook | v108 on 16 July at 13:08 | v109 on 13 August | S3 |

The two series archive pages also link v143 at the scheduled July update. The catalogue supports adjacent archived versions around the correction. File bytes and exact per-series effective instants remain unverified. The 17-minute difference is between dataset catalogue timestamps, with neither a receipt nor an approval time implied. Do not assume every reader saw the same state during that interval.

For May 2026 the series pages released 11 December display BOQM 3.9 and BPBN 665 (X36–37), versus 21552.37 and 0 on v144 (S4–5). This is a comparison across months of releases. December is not a substitute for v145. Further unknowns include the actual July workbook cell addresses, scale, API parity and intervening changes. Check original archived bytes from the earlier checkout first. Use the four workbook links in the ledger if authorized and retrievable. An outlier rule could flag the jump for review but cannot certify its cause or reconstruct the corrected value.

## Superseding audit · after ca015563

Retain the preceding limitations as checkpoint history. [The admission report](DATASET_ADMISSION.md) and [hashed ledger](DATASET_AVAILABILITY_LEDGER.csv) replace the earlier link-only assessment, scale uncertainty and timing approximation. The exact inter-update interval was 980.534 seconds. The same evidence does not establish which downstream users saw each state.

### Citation and quotation findings

The six original PDFs were searched for quotation delimiters and the two appendix renditions compared. There were 62 distinct whitespace-normalized curly-quoted strings across the extracted text, including two table-order artifacts. The strings are principally internal examples, UI labels, terminology and paraphrases of prior proposals. No long verbatim research quotation was needed. The ONS series title contains “Tons” and the workbook's FD8 reads “Million tonnes [note 7]”. The lower-case shorthand in the earlier contradiction register is not a verbatim cell quotation. Preserve the case-sensitive cell label in evidence. The two ONS definitions are paraphrases verified against S1's revisions and correction policy sections. The public-sector attribution in the new report was checked against X47. No earlier budget, scoring, or holdout phrase is authenticated as a verbatim protocol excerpt. A2 applies to retained external quotations. E12 controls the missing earlier material.

The source register retains the prior access column and adds a direct recheck. S16, S17 and S25 now resolve. S8, S26 and S27 still failed directly. S12, previously partially read, returned 403 on retry. The component licence, DOI metadata and alternate full texts preserve the usable evidence. They cannot make the original URLs resolve. For supplementary papers X23 is Fan et al., PVLDB 16(7), 1726–1739, 2023. X24 is Mei et al., Representing Temporal Attributes for Schema Matching, KDD, 20 Aug 2020 (X67). X25 is Wang et al., LLMATCH: A Unified Schema Matching Framework with Large Language Models, arXiv v1 15 Jul 2025 and APWeb-WAIM (4) 2025, 343–356 (X71).
