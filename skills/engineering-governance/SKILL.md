---
name: engineering-governance
description: Apply transparent engineering governance to software tasks, including human-Agent collaboration, shared requirements, scoped changes, deterministic checks, evidence review, and standard, creative, learning, reverse, or repair workflows. Use when planning, modifying, investigating, or verifying repository work.
---

# Engineering Governance

The Engineering Governance distribution's `specifications/` files are the authoritative governance rules. Project requirements and authorization come from the target project.

## Workflow

1. Identify user intent, authority, repository state, existing changes, and task boundaries.
2. Check the governance root as described below. Select `standard`, `creative`, `learning`, `reverse`, or `repair` using `specifications/modes.md` from a compatible root or the portable summary. Read the matching `references/<mode>.md` as needed.
3. Apply `specifications/principles.md` and `specifications/change-protocol.md` from the compatible root, including the interpretation check, collaboration and handoff, and deterministic verification and practice feedback. Use the portable summary when no compatible root is available. Match the depth of the process to the impact and reuse existing project records.
4. For truth records with a compatible root, consult `specifications/source-of-truth.md` and `specifications/yaml-profile.md`. With the dependencies installed, run `python3 "<governance-root>/scripts/validate_truth.py" "<record-directory>"`, substituting the resolved governance root and the target project's record directory. Verify the intended meaning separately from structural validation.
5. Use available deterministic checks for the confirmed constraints they actually cover; verify behavior separately. Do not treat an experimental checker as an enforced gate.
6. Report changed files, checks run, remaining uncertainty, and required human decisions. For a handoff or a reusable finding, follow the applicable change protocol or portable summary and reuse project records.

## Portability

Check the Engineering Governance root explicitly supplied for the task, or `ENGINEERING_GOVERNANCE_ROOT` if set. Otherwise, check `../..` relative to the directory containing the real `SKILL.md` file. Treat the target project's own specifications as project material.

A compatible root contains the specifications named above, `schemas/knowledge.schema.json`, and `scripts/validate_truth.py`. Its `specifications/change-protocol.md` must contain the exact line `<!-- change-protocol-version: 1 -->`.

If the selected root lacks required files or the expected marker, use `references/governance-summary.md` and report why the full rules were unavailable or incompatible. Structural validation requires a compatible full installation and its Python dependencies. Report when the check could not run.
