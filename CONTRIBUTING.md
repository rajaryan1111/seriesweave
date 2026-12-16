# Contributing privately

For the engineering release candidate use the [local verification pipeline](docs/L3.md) and [preserved PR plan](docs/L1.md). All release and data admission holds remain in effect.

**Provisional** · Depends on [AGENT_INSTRUCTIONS.md](docs/governance/AGENT_INSTRUCTIONS.md) · Verify review and evidence rules.

The owner must first approve contributors and their access. For this review, prefer a focused documentation diff with source IDs, the changed contract, a denial example and the gate affected. Keep exploratory notes outside the repository. A review request alone confers no permission to process data.

Follow [CHANGE_CONTROL.md](docs/governance/CHANGE_CONTROL.md). Use a dedicated branch from the reviewed base and preserve unrelated edits. Review rendered tables and links, trace IDs, source scope and redacted secret checks before proposing a commit. Verify remote content and leave merging to the owner. Route any disclosure through [SECURITY.md](SECURITY.md).

For future software changes propose a failing fixture first, deterministic reproduction and regression coverage. Require the configured pre-commit and CI checks, appropriate type and static analysis and a second review for sensitive boundaries. If no reviewer or approved private channel exists, hold the change. The owner must choose review roles and required checks before onboarding.

## Before onboarding

The owner must designate a maintainer, an independent security reviewer and an access approver. Access is limited to the minimum approved paths and expires with scope. No onboarding authority exists today. Keep per-person and conflict records outside Git.

Require a staged-file inventory, redacted secret and privacy scans, review of origin and hashes and an independent check for reconstructable data. Only specifically approved synthetic fixtures and non-secret manifests may receive ignore exceptions. Never put the steward's frame, answer bank, raw source or truth in CI. Deny secrets to untrusted jobs. Recheck staged bytes even for allowlisted names.
