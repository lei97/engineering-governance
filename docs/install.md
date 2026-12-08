# Using Engineering Governance in Another Project

| Bundle | Contents | Use when |
| --- | --- | --- |
| `light` | Skill, mode references, principles, and change protocol | Apply the governance workflow from a standalone Skill |
| `full` | Everything in `light`, plus the canonical specifications, Schema, validator, and dependency list | Inspect the full rules and check a project's truth records |

## Build and install

Build from the Engineering Governance source directory using a new output path. If you already have a ZIP, start with extraction.

```sh
python3 scripts/build_distribution.py light /tmp/engineering-governance-light.zip
python3 scripts/build_distribution.py full /tmp/engineering-governance-full.zip
```

Extract either bundle to its own directory.

```sh
python3 -m zipfile -e /tmp/engineering-governance-full.zip /tmp/engineering-governance-full
```

Install or link `skills/engineering-governance/` into your Agent host's Skill search path. For a copied Skill with a separate full installation, give the Agent the full bundle's root or set `ENGINEERING_GOVERNANCE_ROOT` in the Agent's environment. A link into the source tree or full bundle resolves the root through the real Skill path.

For a separate full installation, check that `specifications/change-protocol.md` contains the compatibility marker required by the Skill. v0.2 expects `<!-- change-protocol-version: 2 -->`. When the full installation is missing or incompatible, the Skill uses its bundled rules. Use bundles built from the same commit to get the same revision of the rules.

## Validating YAML in a target project

Use the same Python environment for installation and validation. Run from the target project and point the validator to its records.

```sh
export ENGINEERING_GOVERNANCE_ROOT=/tmp/engineering-governance-full
python3 -m venv /tmp/engineering-governance-venv
. /tmp/engineering-governance-venv/bin/activate
python3 -m pip install -r "$ENGINEERING_GOVERNANCE_ROOT/requirements.txt"
python3 "$ENGINEERING_GOVERNANCE_ROOT/scripts/validate_truth.py" "$PWD/truth"
```

The validator exits with `0` on pass, `1` when records fail validation, or `2` for invalid arguments or unavailable Python dependencies. Read the diagnostics for the cause.

Source maintainers can refresh the standalone Skill's portable rules with `python scripts/build_summary.py`. ZIP builds copy the authoritative rules directly.
