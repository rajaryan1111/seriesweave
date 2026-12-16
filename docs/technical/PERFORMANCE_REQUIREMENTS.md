# Resource and workload qualification

**Evidence pending** · Depends on [PRD.md](../canonical/PRD.md) · Measure real workloads.

An 8 GB unified-memory M3 is the development constraint. Prefer serial native work and ₹0 recurring spend. Plan roughly 4 GiB for OS and other applications and target at most 3 GiB incremental peak, subject to actual available memory. Do not equate advertised GB and usable GiB. Observe stop rules in the selected [EXPERIMENT_PROTOCOL.md](../research/EXPERIMENT_PROTOCOL.md) and hard admission limits in [SECURITY.md](SECURITY.md). These are planning limits, with no measurements.

- Solo extraction estimate in GiB is .5 parser + .5 coordinator + 1 features = 2. Fit separately. Local review estimate is .5 database + .4 API + .5 worker + .5 UI + .5 buffers = 2.4. Stop heavy services before encoder trials.
- 100,000 × 384 float32 vectors alone need 153,600,000 bytes. A 100,000 × 32 float32 matrix needs 12.8 MB. Add indexes, allocator and activation peaks. Chunk and measure. No assumed accelerator.
- Define a workload matrix by format, actual cells, sparse extent, candidate density, history depth, concurrent users, queue length and cache temperature. Include legitimate rejects and timeouts. Report p50/p95/p99 latency with sample counts, completed releases per wall hour, rejection coverage, CPU, combined memory, pressure, swap growth, disk, retries and queue age. Avoid double-counting shared allocations.
- Record host baseline and repeated cold and warm runs separately. Compare equivalent output digests before accepting a faster implementation. Require signed workload, latency, backlog, availability, recovery and cost ceilings before service testing. Missing targets preclude capacity claims.
