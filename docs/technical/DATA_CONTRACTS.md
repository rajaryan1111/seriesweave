# Data exchange and transformation rules

**Provisional** · Depends on [DATA_DICTIONARY.md](../research/DATA_DICTIONARY.md) · Verify units and attribution.

Adopt a versioned typed record envelope or an equivalent lossless representation after metadata review. Each carries schema revision, tenant, producer, edition and surface, content digest, observed time and precision, access scope, rights revision, parser or transform revision and evidence IDs. Unknown mandatory fields, invalid encodings, ambiguous decimals or unsupported schema versions stop admission. Preserve original bytes privately within rights. Apply [SECURITY.md](SECURITY.md) before decoding.

## Extraction contract

Bind each span to object version, sheet, inclusive coordinates, row and column header paths and evidence type. Record raw symbol, typed state, unit span, scale, definition, frequency, adjustment, period and any uncertainty. Traverse actual streamed content. Never create a dense matrix from claimed dimensions. Identify contiguous regions by occupied runs, boundaries and header evidence. Retain merged ranges and conflicting parent candidates. Preserve date system and ambiguous locales. Separate literal, formula token and cached value. A cache cannot establish correctness.

Reconcile extracted spans with independent expected coordinates and exclusions. Unsupported, unreadable and absent are different outcomes. A parser emits typed observations only. An approved receiver independently checks counts, ranges, hashes and schema.

## Proposed transformation language

Allow select, rename, documented unit conversion, evidenced crosswalk and disjoint additive aggregate only. Require typed input and output keys, domain, precision, preconditions, provenance, suppression policy and a verified inverse or snapshot recovery. Reject executable strings, arbitrary URLs, uncontrolled joins, incompatible dimensions and disclosure through differencing. Dry-run the entire registered output scope. A lossy operation requires protected recovery material or a hold.

## Manifest and replay

Bind each object version and SHA-256, output key, typed value, unit, evidence links, transform version, intended audience, rights, policy and parent. Define a canonical content projection using sorted stable keys, unambiguous length-prefixing, UTF-8, fixed decimal strings with declared scale and explicit null reasons. Order arrays by semantic position or declared set key. Keep run timestamps and request IDs out of the replay digest. Sign the complete authorization envelope separately. Freeze byte-level vectors and cross-reader tests before use.

Maintain raw, derived, labelled, weak, synthetic and withheld stores separately. Check every ancestor's permitted use, expiry and attribution on export. Keep private data, reconstructable spans and secrets outside Git even if the ignore rules miss a file. Prefer inert typed exports over reader-dependent CSV.

## Proposed representation and workload bounds

For the first CSV path require valid UTF-8, a signed delimiter, quote and decimal convention, a unique header interpretation and consistent field counts. Preserve raw field and record positions rather than treating a displayed newline as a new record. Reject ambiguous dialects and control characters outside the contract. Raw formulas remain untrusted text. Workbook rules describe future adapters only.

- **Canonical equality.** Hash raw bytes separately. For semantic v1 propose ordered UTF-8 length-prefixed fields, schema version first, presence tag distinct from each null reason, preserve raw evidence bytes and normalize only designated semantic labels to NFC. Sort set keys by encoded bytes, reject duplicate normalized keys, preserve list order. Exact decimals drop redundant zeros and normalize negative zero while declared measurement precision remains a separate field. Encode known instants in UTC with precision and original zone retained as evidence. Reference stable pinned spans. Sign a distinct authorization envelope with audience, grants, parent, epoch, expiry and nonce. Before use lock expected bytes and digest vectors for 1.0 versus 1.00, signed zero, combining characters, ordered versus unordered lists, null versus absent, changed precision and zone-equivalent timestamps.
- **Bounded computation.** Pilot candidate proposal per region ≤200 source groups and ≤200 targets, ≤40,000 pairs and ≤2,000 evidence-backed group candidates. Graph ≤10,000 nodes and ≤50,000 edges. Output ≤10,000 facts per stage. Reject rather than trim on overflow. Bound normalization and assignment time inside job caps. No arbitrary regex, formulas, unreviewed joins or forced many-to-many resolution. Only select, rename, typed conversion or evidenced additive grouping. Deny cross-release disclosure through differences, aggregate complements, repeated queries or model context. Keep a cumulative audience release ledger. Disable the path if composition cannot be assessed.

Before use freeze a versioned byte table with independently computed digests. Expected equal semantic values include 1.0 and 1.00 with the same declared precision and +0 and −0, while raw bytes differ. A changed declared precision, absent versus suppressed, changed list order or altered decision binding must change the applicable digest. Set permutations must agree, duplicate canonical members must fail. Keep raw span text separate from normalized search labels.

For every transformation require an input and output cardinality bound, preservation of units, explicit conversion domain, right to all derivatives and an independent dry run. Refuse composition that would reveal protected contributions through overlapping audiences, releases, subtraction, metadata, repeated queries or derived model output. Recheck descendants on expiry. An unknown exposure history cannot support a safe export.
