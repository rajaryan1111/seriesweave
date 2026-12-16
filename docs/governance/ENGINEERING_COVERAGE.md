# Engineering coverage by product need

Core work tests the product's central claims. Supporting work enables dependable delivery. Conditional work requires a measured failure first. Optional work can improve portability. Unjustified capabilities stay excluded. All evidence below is prospective. See [phase dependencies](MASTER_ROADMAP.md) and [research motivation](../../research/continuation-2026-12-16/PRODUCT_AND_SKILLS.md).

| Need and phase | Classification | Proposed engineering | Evidence to retain | Resources |
| --- | --- | --- | --- | --- |
| Reproducible component boundaries P1 | Core | Python, OOP value types, adapter pattern for parsers, strategy pattern for matchers | Substitution tests and typed interface contracts | Native CPU, small fixtures |
| Match at bounded cost P3 | Core | Data structures and algorithms, inverted index, sets, candidate blocking and assignment | Recall versus exhaustive, worst-case time and memory profiles | One bounded CPU job |
| Responsive intake P2/P9 | Supporting | Asynchronous I/O, bounded queues, cancellation, concurrency and backpressure | No lost receipts, cancellation cleanup, retry and starvation records | One isolated worker, separate race host for shared scope |
| Quantify similarity P4 | Core | Linear algebra, sparse vectors, calculus, logistic gradients and optimization | Gradient check, convergence, learning curves, regularization ablation | CPU, sparse matrices |
| Estimate error P0/P14 | Core | Probability, uncertainty, statistical inference, calibration, experimental design | Signed paired comparisons, risk curves, power and shift analysis | Independent reviewers and new publishers |
| Preserve editions P2/P6 | Core | Data engineering pipelines, validation, SQL, temporal keys, PostgreSQL for shared writers | Point-in-time digest equality and role isolation | SQLite solo, separate shared qualification |
| Understand inputs P2/P4 | Supporting | Data science, Pandas and NumPy for bounded EDA, feature engineering and visualization | Missingness, drift and leakage plots by permitted split | Development chunks only |
| Resolve semantic ambiguity P4 | Core | NLP text features, classical ML and independently trained logistic or boosted models | Score-only lift versus strong controls, paired errors and ablations | Lawful development labels, CPU |
| Representation failures P5 | Conditional | Deep learning, neural networks, contrastive learning and limited fine-tuning | Frozen versus trained projection, encoder and reranker gains | Verified weights, serial cached batches |
| Missing structure P5 | Conditional | Computer vision, OCR and multimodal detection with class loss and box L1 | Native versus visual span F1 on lawful hard cases | Box labels, 1024² × 64 float32 map alone 256 MiB |
| Explain effects P7 | Core | Versioned knowledge graph, lineage, visited traversal and cycle condensation | Independent descendants, proof precision and cancellation tests | Indexed adjacency lists, CPU |
| Graph representation P5/P7 | Conditional | Two-layer graph encoder only after independent link supervision | Remove identity shortcuts, compare neighbor counts and assignment | Separate study after P7, O(Eh + Vh²) per layer |
| Find supporting notes P8 | Conditional | Local LLMs, RAG, hybrid retrieval and reranking | Authorized citation accuracy, retrieval misses and reviewer minutes | Scoped corpus, bounded local model |
| Ask for evidence P8/P9 | Core human review, conditional automation | Human-in-the-loop workflow with optional read-only agent tool calling and fixed state transitions | Zero write authority, repeatable cancellation, grounded replies | Reviewer time and bounded execution |
| Orchestration P8 | Optional | Compare LangChain adapters or LangGraph recovery with a deterministic ledger if workflow complexity warrants | Dependency risk, restart equivalence and maintenance cost | Isolated development environment |
| Serve reviewers P9/P10 | Core | Backend and frontend engineering, REST APIs, system design, keyboard UI and typed errors | Contract, accessibility, stale approval and replay tests | Local profile B |
| Coordinate stores P9 | Core | Distributed systems failure reasoning, outbox, ordered inbox and recovery fencing | Interruption matrix, no repeated local effect, verified restore | Private storage and independent witness |
| Monitor learned methods P11 | Supporting | MLOps, model governance, lineage, drift detection, rollback | Independent reproduction and withdrawal drill | Versioned registry and capped telemetry |
| Monitor generated suggestions P11 | Conditional | LLMOps prompt and corpus revisions, token budget and grounding evaluation | Replay and prompt-injection denial across revisions | Only if P8 enabled |
| Secure delivery P1–P13 | Supporting | CI/CD, observability, dependency and vulnerability management, signed builds | Redacted scans, SBOM, provenance, latency and reliability traces | Isolated ephemeral runner and retention budget |
| Package a service P13 | Optional | Docker for environment portability | Native parity, image inspection and upgrade rehearsal | Separate image storage and build allowance |
| Scale service P13 | Conditional | Cloud pools and Kubernetes only for measured demand | Costed load, failover and recovery comparison with a single host | Approved infrastructure budget only |
| Protect people and data P0–P15 | Core | Cybersecurity, threat modeling, responsible AI and contestable decisions | All enabled V controls, subgroup errors, override audit and harm review | Independent security and rights review |
| Validate research P0/P14 | Core | Research methodology, mathematical modeling, baseline comparisons and reproducible experiments | Time-stamped protocol, independent replication, nulls and failures | Steward, double review and adjudication |
| Unbounded automation | Unjustified | Exclude autonomous publication, multi-agent fleets, reinforcement learning and diffusion | Reconsider only on a distinct approved need without breaking authority boundaries | None allocated |
