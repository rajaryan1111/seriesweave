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
