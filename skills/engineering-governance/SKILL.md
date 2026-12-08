---
name: engineering-governance
description: Apply engineering governance when using project requirements, changing acceptance criteria, or planning evidence for a consequential repair or delivery.
---

# Engineering Governance

Use the governance root given for the task, then `ENGINEERING_GOVERNANCE_ROOT`. Otherwise, check two directories above this Skill's real directory for `specifications/principles.md` and `scripts/validate_truth.py`. The target project supplies its requirements and authorization. A compatible root contains the referenced specifications, schema, and validator. Check for the exact line `<!-- change-protocol-version: 2 -->` in its change protocol.

Read `specifications/principles.md` at that root. Open `specifications/change-protocol.md` for a requirement or scope change, a defect or repeated failure, costly verification, evidence whose applicability has changed, or a handoff.

If the full root is unavailable or incompatible, use [the portable principles](references/governance-summary.md) and [change protocol](references/change-protocol.md) at the same triggers. Report any checks the installation could not run.

Read the relevant `references/<mode>.md` when it adds guidance. For project truth records, use `specifications/source-of-truth.md` and `specifications/yaml-profile.md`. Run `python3 "<governance-root>/scripts/validate_truth.py" "<record-directory>"` with the dependencies in that Python environment. See the full bundle's `docs/install.md` for setup.
