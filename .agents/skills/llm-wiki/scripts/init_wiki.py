#!/usr/bin/env python3
"""
init_wiki.py - Bootstrap an agent-maintained knowledge base in a project.

Creates a markdown knowledge-base layout that matches this skill's schema:
AGENTS.md is the canonical schema, raw/ stores immutable sources, and wiki/
stores agent-maintained markdown pages.

The script is idempotent: it creates missing directories and files, but never
overwrites existing files.

Usage:
    python init_wiki.py <project-root> [--wiki-dir wiki] [--raw-dir raw]

Examples:
    python init_wiki.py .
    python init_wiki.py ~/research --wiki-dir wiki --raw-dir raw
"""

import argparse
import sys
from pathlib import Path


SKILL_ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = SKILL_ROOT / "assets"

WIKI_SUBDIRS = ["sources", "entities", "concepts", "synthesis"]
TEMPLATE_FILES = [
    ("AGENTS.md.template", "AGENTS.md"),
    ("index.md.template", "{wiki_dir}/index.md"),
    ("log.md.template", "{wiki_dir}/log.md"),
    ("page.md.template", "{wiki_dir}/.page-template.md"),
]


def create_directory(path: Path, label: str, created: list[str], skipped: list[str], keep: bool = False) -> None:
    if path.exists():
        skipped.append(label)
    else:
        path.mkdir(parents=True)
        created.append(label)
    # Git does not track empty directories; .gitkeep makes the scaffold survive transport.
    if keep and not any(path.iterdir()):
        (path / ".gitkeep").touch()
        created.append(f"{label}.gitkeep")


def copy_template(
    src: Path,
    dst: Path,
    created: list[str],
    skipped: list[str],
    root: Path,
    replacements: dict[str, str] | None = None,
) -> None:
    if dst.exists():
        skipped.append(str(dst.relative_to(root)))
        return
    if not src.exists():
        raise FileNotFoundError(f"Required template missing: {src}")
    text = src.read_text(encoding="utf-8")
    for old, new in (replacements or {}).items():
        text = text.replace(old, new)
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(text, encoding="utf-8")
    created.append(str(dst.relative_to(root)))


def init_wiki(project_root: Path, wiki_dir: str, raw_dir: str) -> None:
    project_root = project_root.resolve()
    if not project_root.exists():
        print(f"Error: project root does not exist: {project_root}", file=sys.stderr)
        sys.exit(1)

    wiki = project_root / wiki_dir
    raw = project_root / raw_dir

    created: list[str] = []
    skipped: list[str] = []

    print(f"Initializing knowledge base in: {project_root}")
    print(f"  Schema file:   {project_root / 'AGENTS.md'}")
    print(f"  Wiki directory: {wiki}")
    print(f"  Raw directory:  {raw}")
    print()

    create_directory(wiki, f"{wiki_dir}/", created, skipped)
    for subdir in WIKI_SUBDIRS:
        create_directory(wiki / subdir, f"{wiki_dir}/{subdir}/", created, skipped, keep=True)

    create_directory(raw, f"{raw_dir}/", created, skipped)
    create_directory(raw / "assets", f"{raw_dir}/assets/", created, skipped, keep=True)

    for template_name, target_pattern in TEMPLATE_FILES:
        src = TEMPLATES / template_name
        target = target_pattern.format(wiki_dir=wiki_dir, raw_dir=raw_dir)
        replacements = None
        if template_name == "AGENTS.md.template":
            replacements = {
                "wiki/": f"{wiki_dir}/",
                "raw/": f"{raw_dir}/",
            }
        copy_template(src, project_root / target, created, skipped, project_root, replacements)

    if created:
        print("Created:")
        for path in created:
            print(f"  + {path}")
    if skipped:
        print("Already existed (skipped):")
        for path in skipped:
            print(f"  = {path}")

    print()
    print("Next steps:")
    print("  1. Review AGENTS.md and customize the schema for your project.")
    print(f"  2. Add source material to {raw_dir}/ without modifying it later.")
    print("  3. Ask your agent to ingest a source into the wiki.")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("project_root", type=Path, help="Existing project root directory.")
    parser.add_argument("--wiki-dir", default="wiki", help="Wiki directory name relative to the project root.")
    parser.add_argument("--raw-dir", default="raw", help="Raw sources directory name relative to the project root.")
    args = parser.parse_args()
    init_wiki(args.project_root, args.wiki_dir, args.raw_dir)


if __name__ == "__main__":
    main()
