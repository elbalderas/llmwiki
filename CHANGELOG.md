# Changelog

Notable changes to this template. Versions follow semver: patch for typo/doc fixes, minor for new schema fields or workflow steps, major for breaking schema changes that require migrating existing wiki pages.

The current version is recorded at the top of `AGENTS.md`. To update a project that copied an older template, diff your `AGENTS.md` against this repo's and merge section by section — your local "User Preferences" and any custom page types or tags take precedence.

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
