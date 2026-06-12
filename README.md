# Agentic Knowledge Base Template

A minimal markdown template for building a project knowledge base that an AI coding agent can maintain over time.

Instead of re-deriving knowledge from raw sources on every question (RAG-style loop), the agent compiles sources into a persistent, cross-referenced wiki. You curate the sources and ask questions; the agent summarizes, links, reconciles, and keeps the knowledge base consistent.

## Concept

Three layers:

```text
raw/       Immutable source materials. Read-only and never edited by the agent.
wiki/      Generated knowledge base pages maintained by the agent.
AGENTS.md  Canonical schema and workflow instructions for this wiki instance.
```

Two files anchor the wiki:

- `wiki/index.md` - catalog of all wiki pages with one-line summaries.
- `wiki/log.md` - append-only record of ingests, filed queries, lints, schema changes, and sharding.

## Operations

The wiki is maintained through natural-language operations handled by the coding agent.

| Operation | Trigger examples | What it does |
|-----------|------------------|--------------|
| Ingest | `ingest raw/file.md`, `add this paper to the wiki` | Reads a source, writes a source summary, creates or updates relevant pages, updates links and index entries. |
| Query | Any question about accumulated knowledge | Reads the index first, drills into relevant pages, answers with wiki citations, and may offer to file the answer back as synthesis. |
| Lint | `lint the wiki`, `audit the knowledge base` | Reports contradictions, stale claims, orphan pages, broken links, missing metadata, and index gaps. |

Every substantial operation updates `wiki/log.md`. `wiki/index.md` is updated when pages are added, renamed, removed, or materially changed.

## Start

### New project

```sh
git clone https://github.com/elbalderas/llmwiki.git my-kb && cd my-kb && python3 bootstrap.py new --here
```

This validates dependencies, detaches the clone from template history (fresh `git init` plus an initial commit), replaces the framework docs with a short instance README, and records the template version and origin in `AGENTS.md`. Git deliberately never executes scripts during clone or checkout, so the bootstrap is a one-liner you run right after cloning rather than a checkout hook.

### Existing project

```sh
git clone https://github.com/elbalderas/llmwiki.git llm-wiki-template
python3 llm-wiki-template/bootstrap.py init ~/path/to/your-project
```

Idempotent: creates what is missing, never overwrites. If your project already has an `AGENTS.md`, the script leaves it untouched and prints merge instructions instead.

### Dependency check only

```sh
python3 bootstrap.py check
```

### Then

1. Ensure your coding agent reads `AGENTS.md` as project context.
2. Add source files to `raw/`.
3. Keep source files unchanged once added.
4. Ask the agent to ingest sources, answer questions, or lint the wiki.
5. Treat `AGENTS.md` as the source of truth for naming, frontmatter, page types, link syntax, index format, and log format.

## Integrate

`bootstrap.py init` performs the integration for you. To do it manually instead, copy these pieces into the project root:

- `AGENTS.md` for the wiki schema and operating rules.
- `wiki/` for the generated knowledge base.
- `raw/` for immutable source material.
- `.agents/skills/llm-wiki/` if your agent supports local skills and you want the helper scripts bundled with the project.

If the target project already has an `AGENTS.md`, merge the wiki sections instead of overwriting the file.

`AGENTS.md` records the template version it was copied from. When this template gains new versions, check `CHANGELOG.md` for what changed and merge the relevant sections into your copy — local preferences and custom conventions always take precedence.

## Maintain

- Keep `raw/` append-only. If a source needs annotation, create a wiki page that references it instead of editing the raw file.
- Keep pages atomic. Split pages when they exceed the limits in `AGENTS.md`.
- Run lint periodically, especially after several ingests or schema changes.

## Optional tooling

The wiki is plain markdown, so tools from the wider ecosystem plug in without changes:

- **[Obsidian](https://obsidian.md)** — open the project as a vault to browse the wiki while the agent edits it; graph view shows hubs and orphans at a glance.
- **Obsidian Web Clipper** — converts web articles to markdown for quick capture into `raw/`. Set the attachment folder to `raw/assets/` so images are stored locally instead of as fragile URLs.
- **Dataview** (Obsidian plugin) — page frontmatter is already query-ready for dynamic tables over types, tags, and dates.
- **[Marp](https://marp.app)** — markdown slide decks; ask the agent to file a query answer as a deck when prose is the wrong format.
- **[qmd](https://github.com/tobi/qmd)** — local hybrid BM25/vector search over markdown, with a CLI and MCP server; an upgrade path when the bundled BM25 script stops being enough.

None of these are required; adopt one when its workflow shows up, and record any conventions it introduces in `AGENTS.md`.

## Agent context file

- **`AGENTS.md`** — wiki schema, project context and operation definitions for your coding agent.

## Dependencies

Core use has no runtime dependencies. The wiki is plain markdown plus a git repository — no build step, no runtime, no packages. Works with any agentic coding tool that reads a context file.

The bundled skill scripts (lint, stats, search) need only Python 3 with the standard library.

Ingesting Office-format sources (`.docx`, `.pptx`, `.ppt`) adds two tools:

- **[markitdown](https://github.com/microsoft/markitdown)** — extracts the text layer of docx/pptx files as markdown. Required for any Office-format ingest.
  - All platforms: `pip install "markitdown[all]"`
- **[LibreOffice](https://www.libreoffice.org)** — provides headless `soffice` for converting legacy formats (`.ppt`, `.doc`) and for rendering documents to PDF so the agent can visually read slides whose annotated graphics carry meaning. Only needed for legacy formats or image-heavy sources.
  - macOS: `brew install --cask libreoffice`
  - Windows: `winget install TheDocumentFoundation.LibreOffice`
  - Linux (Debian/Ubuntu): `sudo apt install libreoffice`

See the Office-Format Sources section in `AGENTS.md` for how the agent uses these during ingest.
