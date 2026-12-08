import argparse
from io import BytesIO
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from build_summary import PORTABLE_RULES


ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description="Build a portable Engineering Governance ZIP.")
    parser.add_argument("variant", choices=("light", "full"))
    parser.add_argument("output", type=Path, help="path to a new ZIP file")
    args = parser.parse_args()

    skill = Path("skills/engineering-governance")
    files = [Path("LICENSE"), Path("docs/install.md"), skill / "SKILL.md"]
    references = ROOT / skill / "references"
    files.extend(path.relative_to(ROOT) for path in sorted(references.glob("*.md")))
    if args.variant == "full":
        specifications = ROOT / "specifications"
        files.extend(path.relative_to(ROOT) for path in sorted(specifications.glob("*.md")))
        files.extend([
            Path("requirements.txt"),
            Path("schemas/knowledge.schema.json"),
            Path("scripts/validate_truth.py"),
        ])

    archive = BytesIO()
    try:
        rule_bytes = {source: (ROOT / source).read_bytes() for source in PORTABLE_RULES.values()}
        with ZipFile(archive, "w", ZIP_DEFLATED) as bundle:
            for path in sorted(set(files) | PORTABLE_RULES.keys()):
                source = PORTABLE_RULES.get(path, path)
                if source in rule_bytes:
                    bundle.writestr(path.as_posix(), rule_bytes[source])
                else:
                    bundle.write(ROOT / source, arcname=path.as_posix())

        output = args.output.open("xb")
        try:
            with output:
                output.write(archive.getbuffer())
        except OSError:
            args.output.unlink(missing_ok=True)
            raise
    except FileExistsError:
        parser.exit(1, f"Output already exists: {args.output}\n")
    except OSError as exc:
        parser.exit(1, f"Could not build distribution: {exc}\n")

    print(f"Built {args.variant} distribution at {args.output}")


if __name__ == "__main__":
    main()
