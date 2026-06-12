# Changelog

Notable changes to this template. Versions follow semver: patch for fixes and clarifications, minor for backward-compatible additions (new schema fields, workflow steps, or tooling), major for breaking schema changes that require migrating existing wiki pages.

Any commit that touches `AGENTS.md` or the bundled skill (`.agents/skills/llm-wiki/`, including `assets/AGENTS.md.template`) ships into instances and must bump at least the patch version — those files are what the `Template version:` marker identifies. Changes confined to this repo's own meta files (this changelog, `LICENSE`, the template repo's `README.md`) do not require a bump.

The current version is recorded at the top of `AGENTS.md`. To update a project that copied an older template, diff your `AGENTS.md` against this repo's and merge section by section — your local "User Preferences" and any custom page types or tags take precedence.

## 1.1.0 — 2026-06-12

Office-format ingest and instantiation tooling.

- Ingest: added an Office-Format Sources convention to `AGENTS.md`. Text is extracted with markitdown (`.docx`/`.pptx`); legacy formats (`.ppt`, `.doc`) are converted via LibreOffice before ingest; when a source's figures are load-bearing — especially annotated slides — the agent reads a PDF render visually instead of relying on zip-extracted media, which loses shape-overlay annotations.
- Ingest: derived artifacts (PDF renders, extracted figures) are stored under `raw/assets/<source-slug>/`; the `raw:` frontmatter field keeps pointing at the original file. Load-bearing figures must be described as prose on the wiki pages they support, and text-only ingests must flag uninspected figures on the source page.
- Added `bootstrap.py` with three modes. `check` validates dependencies (Python ≥ 3.9, git, markitdown, LibreOffice) with per-OS install hints; missing optional tools warn, `--strict` makes them fail. `init` instantiates the template into an existing project: idempotent, copies the bundled skill, merges `.gitignore`, stamps template provenance in `AGENTS.md`, and when the project already has its own `AGENTS.md` leaves it untouched and prints merge instructions (exit code 3) — the merge check ignores the `Template version:` line, so re-running `init` over an instantiated project does not report a false MERGE REQUIRED. `new <path>` / `new --here` create a fresh project: detach from template history, write a minimal instance README, record template version and origin in `AGENTS.md`, and make the initial commit.
- `init_wiki.py` drops a `.gitkeep` into scaffold directories that start empty (`raw/assets/` and the four wiki subdirectories), so instances commit the same transport-safe structure however they were created. Git does not track empty directories; without the markers, pushed-and-recloned instances lose their scaffold. Re-running `init` repairs instances missing the markers.
- Dependencies: `README.md` documents the Office-ingest tooling — markitdown (required) and LibreOffice (legacy conversion and PDF renders) — with one-line install commands for macOS, Windows, and Linux. `AGENTS.md` instructs the agent to give the user the install command for their platform when a tool is missing rather than improvising another extraction path.
- README: the Start and Integrate sections document the bootstrap one-liners; the manual copy path remains as fallback. Git never executes scripts during clone/checkout, so the new-project flow is a one-liner run right after cloning.

## 1.0.0 — 2026-06-11

Initial release.

- `AGENTS.md` schema: page types, tag taxonomy, frontmatter requirements (including the reference-list fields `entities`, `concepts`, `question`, `sources_consulted`), naming conventions, index and log formats, page sizing, and an optional Helper Scripts section pointing at the bundled scripts.
- Operations: ingest (with pre-write takeaway discussion for interactive sources and quantified chunking thresholds), query (index-first, with synthesis file-back), lint (structural, semantic, and gap-finding passes).
- Constraints: `raw/` is append-only for the agent — ingest may add source files, but existing files are never modified or deleted.
- Seeded `wiki/` with index, append-only log, and a page template covering all four page types.
- Bundled `llm-wiki` skill: workflow references, scaling playbook (including the relational off-ramps — a typed graph layer compiled from frontmatter, then a real database), and four stdlib scripts (init, BM25 search, lint, stats).
