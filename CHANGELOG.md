# Changelog

Notable changes to this template. Versions follow semver: patch for fixes and clarifications, minor for backward-compatible additions (new schema fields, workflow steps, or tooling), major for breaking schema changes that require migrating existing wiki pages.

Any commit that touches `AGENTS.md` or the bundled skill (`.agents/skills/llm-wiki/`, including `assets/AGENTS.md.template`) ships into instances and must bump at least the patch version — those files are what the `Template version:` marker identifies. Changes confined to this repo's own meta files (this changelog, `LICENSE`, the template repo's `README.md`) do not require a bump.

The current version is recorded at the top of `AGENTS.md`. To update a project that copied an older template, diff your `AGENTS.md` against this repo's and merge section by section — your local "User Preferences" and any custom page types or tags take precedence.

## 1.2.2 — 2026-06-12

- `init_wiki.py` drops a `.gitkeep` into scaffold directories that start empty (`raw/assets/` and the four wiki subdirectories), so projects created with `bootstrap.py new <path>` or `init` commit the same transport-safe structure as `new --here` clones. Git does not track empty directories, so these instances previously lost their scaffold when pushed and re-cloned. Re-running `init` repairs instances missing the markers.

## 1.2.1 — 2026-06-12

- `bootstrap.py init` now stamps the same provenance line as `new` when it creates `AGENTS.md`; the unstamped copy referenced a `CHANGELOG.md` that is not copied into instances.
- The AGENTS.md merge check ignores the `Template version:` line, so re-running `init` over an instantiated project no longer reports a false MERGE REQUIRED (exit 3). Genuinely customized schemas still do.

## 1.2.0 — 2026-06-12

- Added `bootstrap.py` with three modes. `check` validates dependencies (Python ≥ 3.9, git, markitdown, LibreOffice) with per-OS install hints; missing optional tools warn, `--strict` makes them fail. `init` instantiates the template into an existing project: idempotent, copies the bundled skill, merges `.gitignore`, and when the project already has its own `AGENTS.md` leaves it untouched and prints merge instructions (exit code 3). `new <path>` / `new --here` create a fresh project: detach from template history, write a minimal instance README, record template version and origin in `AGENTS.md`, and make the initial commit.
- README: the Start and Integrate sections now document the bootstrap one-liners; the manual copy path remains as fallback. Git never executes scripts during clone/checkout, so the new-project flow is a one-liner run right after cloning.
- Fixed: resynced `assets/AGENTS.md.template` with the live schema — it was missing the 1.1.0 Office-Format Sources section, so newly instantiated projects would have received the 1.0.0 schema.

## 1.1.0 — 2026-06-11

- Ingest: added an Office-Format Sources convention to `AGENTS.md`. Text is extracted with markitdown (`.docx`/`.pptx`); legacy formats (`.ppt`, `.doc`) are converted via LibreOffice before ingest; when a source's figures are load-bearing — especially annotated slides — the agent reads a PDF render visually instead of relying on zip-extracted media, which loses shape-overlay annotations.
- Ingest: derived artifacts (PDF renders, extracted figures) are stored under `raw/assets/<source-slug>/`; the `raw:` frontmatter field keeps pointing at the original file. Load-bearing figures must be described as prose on the wiki pages they support, and text-only ingests must flag uninspected figures on the source page.
- Dependencies: `README.md` now documents the Office-ingest tooling — markitdown (required) and LibreOffice (legacy conversion and PDF renders) — with one-line install commands for macOS, Windows, and Linux. `AGENTS.md` instructs the agent to give the user the install command for their platform when a tool is missing rather than improvising another extraction path.

## 1.0.0 — 2026-06-11

Initial release.

- `AGENTS.md` schema: page types, tag taxonomy, frontmatter requirements (including the reference-list fields `entities`, `concepts`, `question`, `sources_consulted`), naming conventions, index and log formats, page sizing.
- Operations: ingest (with pre-write takeaway discussion for interactive sources and quantified chunking thresholds), query (index-first, with synthesis file-back), lint (structural, semantic, and gap-finding passes).
- Seeded `wiki/` with index, append-only log, and a page template covering all four page types.
- Bundled `llm-wiki` skill: workflow references, scaling playbook, and four stdlib scripts (init, BM25 search, lint, stats).
