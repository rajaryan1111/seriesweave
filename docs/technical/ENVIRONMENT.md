# Candidate development profiles

**Provisional** · Depends on [SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) · Verify arm64 and patches.

No approved lockfile or installed project. The dated metadata review X90–X96 in [ENGINEERING_REVIEW.md](../../research/continuation-2026-12-16/ENGINEERING_REVIEW.md) suggests native macOS 14 arm64 with CPython 3.12 as a CPU-first qualification target. Select a currently supported patched runtime only after verifying the actual device. Preserve a portable CPU fallback. Compare an isolated portable environment if native reproduction fails. No installation is authorized.

Candidate metadata set for future verification includes NumPy 2.2.6, SciPy 1.15.3, scikit-learn 1.7.2, openpyxl 3.1.5 and Valentine 1.1.1. Verify pandas and solver compatibility, transitive libraries, native wheels, NLTK assets, offline operation and parser restrictions independently. Keep Torch and encoder tooling in a separate conditional profile. Check actual linked SQLite, database branch, pooled role behavior and decoder advisories. Published metadata supplies no resolved environment.

Require the build reviewer to record OS, architecture, interpreter, linked libraries, origin, hashes, licences, notices, lock revision, SBOM and independent clean rebuild. Compare fixed output digests and measure memory before qualification. For accelerator trials verify operator support and CPU parity separately.

The root example lists empty profile, private storage root, policy revision and telemetry mode names. Default to no serving, no external telemetry and denied access on missing policy. Never derive a public path or put credentials in tracked configuration.
