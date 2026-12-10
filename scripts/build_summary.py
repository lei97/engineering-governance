"""Copy the canonical rules into the standalone Skill."""
import argparse
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = Path("skills/zhong")
REFERENCES = SKILL / "references"
PORTABLE_RULES = {
    REFERENCES / "governance-summary.md": Path("specifications/principles.md"),
    REFERENCES / "change-protocol.md": Path("specifications/change-protocol.md"),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="check the portable copies without writing them")
    args = parser.parse_args()

    for target, source in PORTABLE_RULES.items():
        content = (ROOT / source).read_bytes()
        path = ROOT / target
        if args.check:
            if not path.is_file() or path.read_bytes() != content:
                parser.exit(1, f"{target} is stale. Run python scripts/build_summary.py.\n")
        else:
            path.write_bytes(content)


if __name__ == "__main__":
    main()
