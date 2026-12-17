#!/usr/bin/env python3
"""Copy the selected built-in templates into a new project directory."""
import argparse
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--mode", choices=("lite", "full"), default="full")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    assets = Path(__file__).resolve().parents[1] / "assets"
    files = {}
    for folder in [assets / "common", assets / args.mode]:
        for source in sorted(folder.rglob("*")):
            if source.is_file():
                files[source.relative_to(folder)] = source.read_text(encoding="utf-8")
    tasks = Path("docs/TASKS.md")
    if args.mode == "lite":
        files[tasks] = files[tasks].replace(
            "In full mode link each phase from [phase index](phases/README.md); in lite mode keep phases here and omit that link.",
            "Keep implementation phases in this file.",
        )
    if args.destination.exists() or args.destination.is_symlink():
        parser.error("destination already exists; merge into existing projects by hand")
    if not args.destination.parent.is_dir():
        parser.error("destination parent must already exist")
    if args.dry_run:
        for relative in sorted(files):
            print(relative.as_posix())
        return
    args.destination.mkdir()  # no overwrite and no cleanup of existing files
    for relative, content in files.items():
        path = args.destination / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("x", encoding="utf-8") as stream:
            stream.write(content)
    print(f"Created {len(files)} {args.mode} templates. Status: draft, not approved.")

if __name__ == "__main__":
    main()
