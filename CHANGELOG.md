# Changelog

Notable changes to this template. Versions follow semver: patch for typo/doc fixes, minor for new schema fields or workflow steps, major for breaking schema changes that require migrating existing wiki pages.

The current version is recorded at the top of `AGENTS.md`. To update a project that copied an older template, diff your `AGENTS.md` against this repo's and merge section by section — your local "User Preferences" and any custom page types or tags take precedence.

## 1.0.0 — 2026-06-11

Initial release.

- `AGENTS.md` schema: page types, tag taxonomy, frontmatter requirements (including the reference-list fields `entities`, `concepts`, `question`, `sources_consulted`), naming conventions, index and log formats, page sizing.
- Operations: ingest (with pre-write takeaway discussion for interactive sources and quantified chunking thresholds), query (index-first, with synthesis file-back), lint (structural, semantic, and gap-finding passes).
- Seeded `wiki/` with index, append-only log, and a page template covering all four page types.
- Bundled `llm-wiki` skill: workflow references, scaling playbook, and four stdlib scripts (init, BM25 search, lint, stats).
