#!/usr/bin/env python3
"""bootstrap.py - Instantiate the llm-wiki framework into a project.

Modes:
    python3 bootstrap.py check
        Validate dependencies and exit.

    python3 bootstrap.py init [path]
        Instantiate into an existing project directory (default: current
        directory). Idempotent: creates what is missing, never overwrites.
        If the target already has its own AGENTS.md, it is left untouched
        and merge instructions are printed (exit code 3).

    python3 bootstrap.py new <path>
    python3 bootstrap.py new --here
        Create a fresh knowledge-base project. `new <path>` instantiates
        into a new or empty directory and makes the initial commit.
        `new --here` is run from inside a fresh clone of this template:
        it detaches the clone from template history (removes .git and the
        framework's own docs), then re-inits git with an initial commit.

Git deliberately never executes scripts during clone or checkout, so the
new-project flow is a one-liner run right after cloning:

    git clone <template-url> my-kb && cd my-kb && python3 bootstrap.py new --here

Exit codes: 0 success (warnings allowed), 2 missing required dependency,
3 manual AGENTS.md merge required, 1 other errors.
"""

import argparse
import datetime
import re
import shutil
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent
SKILL_REL = Path(".agents") / "skills" / "llm-wiki"
SKILL_DIR = REPO_ROOT / SKILL_REL
TEMPLATE_FILE = SKILL_DIR / "assets" / "AGENTS.md.template"

# Framework development files that do not belong in an instantiated project.
FRAMEWORK_FILES = ["README.md", "CHANGELOG.md", "LICENSE", "bootstrap.py"]
GITIGNORE_ENTRIES = [".DS_Store", ".obsidian/", "__pycache__/"]

LIBREOFFICE_HINTS = {
    "darwin": "brew install --cask libreoffice",
    "win32": "winget install TheDocumentFoundation.LibreOffice",
    "linux": "sudo apt install libreoffice  (Debian/Ubuntu; use your distro's package manager)",
}

INSTANCE_README = """\
# {name} - Knowledge Base

Agent-maintained knowledge base instantiated from the llm-wiki template
(version {version}, from {origin}).

- Point your coding agent at `AGENTS.md` - the canonical schema and operating instructions.
- Add source material under `{raw_dir}/` and never edit it afterwards.
- Ask the agent to ingest sources, answer questions from the wiki, or lint it.
- `{wiki_dir}/index.md` catalogs all pages; `{wiki_dir}/log.md` records operations.

## Dependencies

Core use needs only git and plain markdown. The bundled helper scripts need Python 3.

Office-format ingest (`.docx`, `.pptx`, `.ppt`) additionally needs:

- **markitdown** (required): `pip install "markitdown[all]"`
- **LibreOffice** (legacy-format conversion and PDF renders):
  - macOS: `brew install --cask libreoffice`
  - Windows: `winget install TheDocumentFoundation.LibreOffice`
  - Linux (Debian/Ubuntu): `sudo apt install libreoffice`

Run `python3 .agents/skills/llm-wiki/scripts/wiki_lint.py {wiki_dir}/` for a structural health check.
"""


def template_version() -> str:
    match = re.search(r"Template version:\s*(\S+)", TEMPLATE_FILE.read_text(encoding="utf-8"))
    return match.group(1) if match else "unknown"


def template_origin() -> str:
    result = subprocess.run(
        ["git", "-C", str(REPO_ROOT), "config", "--get", "remote.origin.url"],
        capture_output=True, text=True,
    )
    url = result.stdout.strip()
    return url if result.returncode == 0 and url else str(REPO_ROOT)


def check_deps(strict: bool = False) -> int:
    """Print a dependency report. Returns 0, or 2 when a required tool is missing."""
    rows: list[tuple[bool, bool, str, str]] = []  # (found, required, label, hint)

    py_ok = sys.version_info >= (3, 9)
    rows.append((py_ok, True, f"Python {sys.version.split()[0]} (>= 3.9 required)", "install Python 3.9+"))

    git = shutil.which("git")
    rows.append((git is not None, True, f"git ({git or 'not on PATH'})", "https://git-scm.com/downloads"))

    markitdown = shutil.which("markitdown")
    rows.append((
        markitdown is not None, False,
        f"markitdown ({markitdown or 'not on PATH'}) - required for Office-format (.docx/.pptx) ingest",
        'pip install "markitdown[all]"',
    ))

    soffice = shutil.which("soffice")
    lo_hint = LIBREOFFICE_HINTS.get(sys.platform, LIBREOFFICE_HINTS["linux"])
    rows.append((
        soffice is not None, False,
        f"soffice/LibreOffice ({soffice or 'not on PATH'}) - legacy .ppt/.doc conversion and PDF renders",
        lo_hint,
    ))

    print("Dependency check:")
    hard_fail = soft_fail = False
    for found, required, label, hint in rows:
        print(f"  [{'ok' if found else 'missing'}] {label}")
        if not found:
            print(f"            install: {hint}")
            hard_fail = hard_fail or required
            soft_fail = True
    print()

    if hard_fail or (strict and soft_fail):
        return 2
    return 0


def load_init_module():
    sys.path.insert(0, str(SKILL_DIR / "scripts"))
    import init_wiki  # noqa: PLC0415
    return init_wiki


def copy_skill(target_root: Path) -> None:
    """Copy the bundled skill into the target, file by file, never overwriting."""
    dst_root = target_root / SKILL_REL
    if SKILL_DIR.resolve() == dst_root.resolve():
        return
    copied = 0
    for src in sorted(SKILL_DIR.rglob("*")):
        if not src.is_file() or "__pycache__" in src.parts:
            continue
        dst = dst_root / src.relative_to(SKILL_DIR)
        if dst.exists():
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        copied += 1
    print(f"Bundled skill: {copied} file(s) copied to {SKILL_REL}/" if copied
          else f"Bundled skill: already present at {SKILL_REL}/")


def ensure_gitignore(target_root: Path) -> None:
    path = target_root / ".gitignore"
    existing = path.read_text(encoding="utf-8").splitlines() if path.exists() else []
    missing = [e for e in GITIGNORE_ENTRIES if e not in existing]
    if not missing:
        return
    text = "\n".join(existing + missing) + "\n"
    path.write_text(text, encoding="utf-8")
    print(f".gitignore: added {', '.join(missing)}")


def schema_body(text: str) -> str:
    """Drop the Template version line so provenance stamps don't read as schema drift."""
    return re.sub(r"Template version: [^\n]*", "", text, count=1)


def stamp_provenance(agents_path: Path, origin: str) -> None:
    date = datetime.date.today().isoformat()
    line = (
        f"Template version: {template_version()} "
        f"(instantiated from {origin} on {date}; "
        f"see CHANGELOG.md in the template repository when upgrading)"
    )
    text = agents_path.read_text(encoding="utf-8")
    text, count = re.subn(r"Template version: [^\n]*", line, text, count=1)
    if count:
        agents_path.write_text(text, encoding="utf-8")


def write_instance_readme(target_root: Path, origin: str, wiki_dir: str, raw_dir: str) -> None:
    readme = target_root / "README.md"
    if readme.exists():
        return
    readme.write_text(
        INSTANCE_README.format(
            name=target_root.name, version=template_version(),
            origin=origin, wiki_dir=wiki_dir, raw_dir=raw_dir,
        ),
        encoding="utf-8",
    )
    print("Created: README.md (instance)")


def git_init_commit(target_root: Path) -> None:
    if shutil.which("git") is None:
        print("git not found - skipped: git init && git add -A && git commit")
        return
    if not (target_root / ".git").exists():
        subprocess.run(["git", "-C", str(target_root), "init", "-b", "main", "--quiet"], check=True)
    subprocess.run(["git", "-C", str(target_root), "add", "-A"], check=True)
    message = f"Instantiate llm-wiki template {template_version()}"
    result = subprocess.run(
        ["git", "-C", str(target_root), "commit", "--quiet", "-m", message],
        capture_output=True, text=True,
    )
    if result.returncode == 0:
        print(f'git: initialized and committed "{message}"')
    else:
        print("git commit failed (missing user.name/user.email?). Run manually:")
        print(f'  git -C {target_root} commit -m "{message}"')


def print_next_steps(raw_dir: str) -> None:
    print()
    print("Bootstrap complete. Next steps:")
    print("  1. Review AGENTS.md and customize the schema for your project.")
    print(f"  2. Add source material to {raw_dir}/ without modifying it later.")
    print("  3. Ask your agent to ingest a source into the wiki.")


def cmd_check(args: argparse.Namespace) -> int:
    return check_deps(strict=args.strict)


def cmd_init(args: argparse.Namespace) -> int:
    target = Path(args.path).resolve()
    if not target.exists():
        print(f"Error: {target} does not exist. Use `bootstrap.py new {args.path}` "
              "to create a fresh project.", file=sys.stderr)
        return 1

    rc = check_deps(strict=args.strict)
    if rc:
        return rc

    agents = target / "AGENTS.md"
    existed_before = agents.exists()
    pre_existing = existed_before and agents.resolve() != (REPO_ROOT / "AGENTS.md").resolve()

    load_init_module().init_wiki(target, args.wiki_dir, args.raw_dir)
    copy_skill(target)
    ensure_gitignore(target)
    if not existed_before:
        stamp_provenance(agents, template_origin())
    if not (target / ".git").exists():
        print(f"Note: {target} is not a git repository. Consider: git -C {target} init")

    if pre_existing and schema_body(agents.read_text(encoding="utf-8")) != schema_body(TEMPLATE_FILE.read_text(encoding="utf-8")):
        print()
        print("MERGE REQUIRED: the project already had an AGENTS.md; it was left untouched.")
        print("Merge the template schema into it section by section - your local User")
        print("Preferences and custom page types take precedence:")
        print(f"  diff {agents} {target / SKILL_REL / 'assets' / 'AGENTS.md.template'}")
        return 3

    print_next_steps(args.raw_dir)
    return 0


def cmd_new(args: argparse.Namespace) -> int:
    if args.here:
        target = Path.cwd().resolve()
        if target != REPO_ROOT:
            print(f"Error: --here must run from the template clone root ({REPO_ROOT}), "
                  f"not {target}.", file=sys.stderr)
            return 1
        if not (target / "CHANGELOG.md").exists():
            print("Error: this directory does not look like a fresh template clone "
                  "(CHANGELOG.md missing); refusing to detach.", file=sys.stderr)
            return 1
    else:
        target = Path(args.path).resolve()
        if target.exists() and any(target.iterdir()):
            print(f"Error: {target} exists and is not empty. Use `bootstrap.py init` "
                  "for existing projects.", file=sys.stderr)
            return 1
        target.mkdir(parents=True, exist_ok=True)

    rc = check_deps(strict=args.strict)
    if rc:
        return rc

    origin = template_origin()

    if args.here:
        # Detach from template history before re-initializing.
        if (target / ".git").exists():
            shutil.rmtree(target / ".git")
            print("Detached: removed template .git history")
        for name in FRAMEWORK_FILES:
            path = target / name
            if path.exists():
                path.unlink()
        print(f"Removed framework files: {', '.join(FRAMEWORK_FILES)}")

    load_init_module().init_wiki(target, args.wiki_dir, args.raw_dir)
    copy_skill(target)
    write_instance_readme(target, origin, args.wiki_dir, args.raw_dir)
    ensure_gitignore(target)
    stamp_provenance(target / "AGENTS.md", origin)
    git_init_commit(target)
    print_next_steps(args.raw_dir)
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_check = sub.add_parser("check", help="Validate dependencies and exit.")
    p_check.set_defaults(func=cmd_check)

    p_init = sub.add_parser("init", help="Instantiate into an existing project directory.")
    p_init.add_argument("path", nargs="?", default=".", help="Existing project root (default: .)")
    p_init.set_defaults(func=cmd_init)

    p_new = sub.add_parser("new", help="Create a fresh knowledge-base project.")
    p_new.add_argument("path", nargs="?", help="Directory to create (omit with --here).")
    p_new.add_argument("--here", action="store_true",
                       help="Convert the current template clone into a fresh project.")
    p_new.set_defaults(func=cmd_new)

    for p in (p_check, p_init, p_new):
        p.add_argument("--strict", action="store_true",
                       help="Treat optional missing dependencies as failures.")
    for p in (p_init, p_new):
        p.add_argument("--wiki-dir", default="wiki", help="Wiki directory name (default: wiki).")
        p.add_argument("--raw-dir", default="raw", help="Raw sources directory name (default: raw).")

    args = parser.parse_args()
    if args.command == "new" and not args.here and not args.path:
        parser.error("new requires a <path> or --here")
    sys.exit(args.func(args))


if __name__ == "__main__":
    main()
