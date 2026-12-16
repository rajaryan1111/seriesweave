# Resource and workload qualification

**Evidence pending** · Depends on [PRD.md](../canonical/PRD.md) · Measure real workloads.

An 8 GB unified-memory M3 is the development constraint. Prefer serial native work and ₹0 recurring spend. Plan roughly 4 GiB for OS and other applications and target at most 3 GiB incremental peak, subject to actual available memory. Do not equate advertised GB and usable GiB. Observe stop rules in the selected [EXPERIMENT_PROTOCOL.md](../research/EXPERIMENT_PROTOCOL.md) and hard admission limits in [SECURITY.md](SECURITY.md). These are planning limits, with no measurements.

- Solo extraction estimate in GiB is .5 parser + .5 coordinator + 1 features = 2. Fit separately. Local review estimate is .5 database + .4 API + .5 worker + .5 UI + .5 buffers = 2.4. Stop heavy services before encoder trials.
- 100,000 × 384 float32 vectors alone need 153,600,000 bytes. A 100,000 × 32 float32 matrix needs 12.8 MB. Add indexes, allocator and activation peaks. Chunk and measure. No assumed accelerator.
- Define a workload matrix by format, actual cells, sparse extent, candidate density, history depth, concurrent users, queue length and cache temperature. Include legitimate rejects and timeouts. Report p50/p95/p99 latency with sample counts, completed releases per wall hour, rejection coverage, CPU, combined memory, pressure, swap growth, disk, retries and queue age. Avoid double-counting shared allocations.
- Record host baseline and repeated cold and warm runs separately. Compare equivalent output digests before accepting a faster implementation. Require signed workload, latency, backlog, availability, recovery and cost ceilings before service testing. Missing targets preclude capacity claims.

## Metering proposal

Record active job wall time separately from cumulative CPU per process, elapsed time and all human work. Capture idle swap baseline, combined footprint with shared pages accounted once, pressure duration, scratch high-water mark and free space before and after every phase. The R2 clock in [EXPERIMENT_PROTOCOL.md](../research/EXPERIMENT_PROTOCOL.md) applies to all jobs and failures. Require ≥5 GiB free beyond the proposed allocation, a target ≤3 GiB incremental peak and a single active heavy job. Stop on red pressure sustained 30 seconds, swap growth above 1 GiB or study process-tree footprint above 4 GiB for 60 seconds. The tighter parser limit in [SECURITY.md](SECURITY.md) stops immediately. Do not assume the OS can surrender advertised RAM.

For a later local UI study, predeclare small, medium and near-limit cases plus over-limit exclusions. Separate cold and warm samples, at least 30 measurements per condition for descriptive p95. Candidate targets are two seconds for metadata and five seconds after parsing for a bounded comparison. Report p50, p95, p99, failures and support, including any legitimate rejected inputs. These targets are unapproved, do not gate R2 and imply no SLO.
