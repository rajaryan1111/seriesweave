# Logical domain model

**Provisional** · Depends on [TRD.md](TRD.md) · Separate publisher and acceptance time.

The tenant owns targets and access policy. A publisher owns many families, each with multiple surfaces and native release keys. Each release may have many receipts. One byte version may support multiple releases. Identity conflicts are quarantined separately. A notice can refer to several releases or have no replacement.

Each immutable extraction belongs to one artifact and parser version. Regions contain cells, spans and ordered header paths. A fact assertion relates a versioned concept at a grain and valid interval to an edition, typed state, value and evidence. Several assertions can disagree. Authoritative acceptance selects a version under a system sequence. Preserve alternate assertions and the decision rationale.

A comparison fixes a pair, information cutoff, dictionary and candidate universe. A proposal contains source and target member sets, relation, compatibility axes and score provenance. Questions, independent votes and adjudications reference the proposal revision. An answer changes the derived proposal version while preserving the original. A documented empty target differs from missing truth.

A transformation version binds inputs, evidence, preconditions and output keys. Directed edges reference versioned nodes. An effect assessment joins event, output, precision and proof. Rights attach to inputs and propagate to every derivative.

A target has a linear authoritative manifest history. Each attempt references its expected parent and exact candidate. A committed successor consumes one approval and creates an audit record and ordered delivery event. Destinations acknowledge separately. A rollback adds another successor. A deletion tombstone may keep a minimal lawful record while the former content becomes unavailable. See [DATABASE_SCHEMA.md](../technical/DATABASE_SCHEMA.md) for physical keys.
