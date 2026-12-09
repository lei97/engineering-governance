---
name: engineering-governance
description: Govern project requirements, acceptance changes, and consequential repairs or delivery.
---

# Engineering Governance

Protect existing work and respect authorized scope, safety, and resource limits. Retry only when new evidence or a materially different approach warrants it. Stop with recoverable work when further progress is unjustified. Claim acceptance only on applicable evidence and required project checks.

The Skill provides guidance. Use existing project and host controls for enforced limits.

Use the supplied governance root, `ENGINEERING_GOVERNANCE_ROOT`, or `../..` from the resolved Skill directory, in that order. Require the referenced specifications, schema, and validator, plus the exact line `<!-- change-protocol-version: 3 -->` in `specifications/change-protocol.md`. Requirements and authorization come from the target project.

Read `specifications/principles.md`. Open `specifications/change-protocol.md` for contract or scope changes, repairs, costly verification, or handoff. For an incompatible or missing root, use the bundled [principles](references/governance-summary.md) and [protocol](references/change-protocol.md) at the same triggers. Read the relevant `references/<mode>.md` as needed.

For truth records, use `specifications/source-of-truth.md` and `specifications/yaml-profile.md` from a compatible root. Run its `scripts/validate_truth.py` on the project records. See `docs/install.md` for setup. Report unavailable checks.
