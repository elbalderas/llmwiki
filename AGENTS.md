# Project Agent Notes

Template version: 1.2.2 (see `CHANGELOG.md` when updating a copied template)

## Agent-Maintained Knowledge Base

This project implements a persistent markdown knowledge base: raw sources are kept immutable, and an agent maintains a cross-referenced wiki that compounds knowledge over time.

The user curates sources and asks questions. The agent writes and maintains the wiki layer: summaries, entity pages, concept pages, synthesis pages, links, indexes, logs, and consistency checks.

## Source Of Truth

- `AGENTS.md` is the canonical schema for this wiki and the project-level instruction file for future agent sessions.
- Use `wiki/index.md` for index-first navigation before reading page bodies.
- Store source material unchanged in `raw/`.
- Keep generated wiki knowledge in `wiki/`.
- Append to `wiki/log.md` after ingests, filed queries, lints, schema changes, or sharding.

## Repository Structure

```text
raw/       Immutable source materials. Never modified by the agent.
wiki/      Agent-maintained markdown knowledge base.
AGENTS.md  Canonical wiki schema and agent operating instructions.
```

Core wiki files:

- `wiki/index.md` - catalog of all wiki pages with one-line summaries.
- `wiki/log.md` - append-only chronological record of wiki operations.
- `wiki/.page-template.md` - starter scaffold for new wiki pages.

## Wiki Location

- Wiki root: `wiki/`
- Raw sources: `raw/`
- Asset/image storage: `raw/assets/`
- Schema source of truth: `AGENTS.md`

## Page Types

This wiki uses these page types, each with a default subdirectory:

| Type | Default location | Purpose |
|------|------------------|---------|
| `source` | `wiki/sources/` | One summary page per ingested source. |
| `entity` | `wiki/entities/` | Specific things: people, organizations, products, tools, datasets, papers, places. |
| `concept` | `wiki/concepts/` | Ideas, methods, frameworks, mechanisms, abstractions, processes. |
| `synthesis` | `wiki/synthesis/` | Cross-cutting analyses, comparisons, overviews, and query answers filed back. |

Additional domain or process-oriented folders may be added under `wiki/` when `AGENTS.md` is updated to document them. Page basenames must remain globally unique across `wiki/**/*.md` so simple wikilinks stay unambiguous.

Overviews are stored as `synthesis` pages and should use an `overview-` filename prefix when helpful, for example `overview-topic-name.md`.

## Tag Taxonomy

Tags are intentionally sparse. Add tags here as they become useful, with one-line descriptions.

Starter tags:

- `methodology` - research or analytical methods.
- `open-question` - unresolved questions or follow-up work.
- `contradicted` - pages where sources contradict.
- `stale` - time-sensitive claims that need review.

Keep this list disciplined. A wiki with hundreds of tags effectively has no tags.

## Frontmatter Requirements

Every wiki page must have YAML frontmatter.

Required on every page:

```yaml
---
title: Page Title
type: concept
tags: []
created: YYYY-MM-DD
updated: YYYY-MM-DD
---
```

Additional required fields for `source` pages:

```yaml
authors: []
url:
raw: raw/file-name.ext
ingested: YYYY-MM-DD
```

Additional required field for non-source pages:

```yaml
sources: []
```

Optional fields:

```yaml
status: draft | active | stale | contradicted
aliases: []
entities: []           # source pages: entity pages this source touches
concepts: []           # source pages: concept pages this source touches
question:              # synthesis pages: the original question that was filed back
sources_consulted: []  # synthesis pages: pages read when filing the answer
```

List fields (`sources`, `entities`, `concepts`, `sources_consulted`) hold bare page slugs without brackets; the lint and search scripts treat them as reference lists when checking links.

Use `status: stale` when a page's claims are time-sensitive and have not been reviewed in more than 90 days. Use `status: contradicted` when lint or ingest finds an unresolved contradiction. Do not delete contested content silently.

## Naming Conventions

- Filenames are lowercase and hyphenated: `neural-networks.md`.
- Filenames must not contain spaces.
- Avoid special characters except hyphens.
- Entity pages are named after the entity: `example-organization.md`.
- Concept pages are named after the concept: `calibration-guideline.md`.
- Synthesis overview pages may be prefixed with `overview-`: `overview-knowledge-base-design.md`.
- Source summary pages should use a stable slug derived from the source title or file name.
- Basenames must be globally unique across all `wiki/**/*.md` files.

## Folder Organization

- Keep operational files at the wiki root: `wiki/index.md`, `wiki/log.md`, and `wiki/.page-template.md`.
- Store source summaries in `wiki/sources/`.
- Store entity pages in `wiki/entities/` by default.
- Store concept pages in `wiki/concepts/` by default.
- Store synthesis and overview pages in `wiki/synthesis/` by default.
- Use process-oriented folders only when `AGENTS.md` is updated to document them.
- Keep links in content as simple `[[page-name]]` links with no folder path.

## Cross-Reference Standard

Use `[[filename-without-extension]]` for internal links.

- Every new non-source page should link to at least two relevant existing pages when enough related pages exist.
- Every new page must be listed in `wiki/index.md`.
- A page with zero incoming links from other wiki pages is an orphan and should be flagged by lint.
- Broken links must be fixed or explicitly documented as pending pages.
- Contradictions are marked inline as: `> Contradicts [[other-page]]: <one-line description>`.

## Index Structure

The wiki currently uses a flat `wiki/index.md` listing all pages.

Use this repeating structure:

```markdown
## Category Name

- [[page-name]] - One-line summary of what this page covers.
```

Default sections:

- `Sources`
- `Entities`
- `Concepts`
- `Synthesis`

Entries are sorted alphabetically within each section. The index is the authoritative catalog of wiki pages; a page not listed there is an index gap.

When the wiki passes roughly 150 pages or `wiki/index.md` exceeds roughly 300 lines, shard into `wiki/indexes/<category>.md` and update this section.

## Log Format

`wiki/log.md` is append-only. Never edit or delete existing log entries.

Each entry begins with this parseable heading:

```markdown
## [YYYY-MM-DD] <operation> | <description>
```

Known operations:

- `ingest` - a source was processed into the wiki.
- `query` - a question was answered against the wiki, usually logged when filed back or when pages change.
- `lint` - a health check was run.
- `schema` - this schema or wiki conventions changed.
- `shard` - index sharding changed.

When useful, include affected sources, consulted pages, changed pages, or issue counts in the entry body.

## Page Sizing

- Soft cap: 400 lines or roughly 2,000 words. Consider splitting beyond this.
- Hard cap: 800 lines. Must split.
- Prefer atomic pages with one durable concept, entity, source, or synthesis per page.

## Operations

### Ingest - Process Source Material

Given a source file, URL content, or pasted text:

1. If it is a file, confirm it belongs under `raw/` or ask before using another location.
2. Read the source fully before making wiki edits. Chunk sources over roughly 5,000 words; never load a source whole if it would consume more than about a quarter of the context window.
3. For interactively ingested sources, summarize the key takeaways and confirm emphasis with the user before writing to the wiki. Skip this step when batch-ingesting or when the user asked for unattended processing.
4. Write or update one source-summary page in `wiki/sources/`.
5. Identify entities, concepts, claims, contradictions, and synthesis worth persisting.
6. Update existing pages before creating new ones when the topic already exists.
7. Create new atomic pages only for durable concepts, entities, or synthesis.
8. Add cross-references using `[[page-name]]` syntax.
9. Update `wiki/index.md` for new pages or materially changed summaries.
10. Append a log entry to `wiki/log.md`.

For substantial sources, multiple page touches are expected, but do not create pages just to satisfy a quota.

#### Office-Format Sources (docx, pptx, ppt)

The agent's file reader cannot open Office formats directly; PDFs and images it can read natively, including visually.

Tooling: `markitdown` (`pip install "markitdown[all]"`, all platforms) is required for text extraction; LibreOffice (`soffice`) is needed only for legacy-format conversion and PDF renders. Per-OS install commands are listed in `README.md` under Dependencies. If a needed tool is missing, give the user the install command for their platform instead of improvising another extraction path.

During ingest of an Office-format source:

1. Extract the text layer with `markitdown "raw/<file>"` and read the resulting markdown, applying the normal chunking rules. The original file in `raw/` remains the canonical source referenced by the `raw:` frontmatter field.
2. Legacy binary formats (`.ppt`, `.doc`) are not supported by markitdown. Convert them to the modern format or PDF first (for example `soffice --headless --convert-to pdf` if LibreOffice is installed). If no converter is available, ask the user to export a PDF rather than skipping or partially ingesting the source.
3. markitdown drops all images. When a source's figures are load-bearing - especially slides with annotated screenshots (arrows, callouts, zones drawn over images) - obtain a PDF render of the whole document and read the relevant pages visually. Do not rely on images extracted from the zip container (`ppt/media/`, `word/media/`): annotations are usually separate shape overlays and are lost that way.
4. Store derived artifacts (PDF renders, extracted figures) in `raw/assets/<source-slug>/`. They are derived copies, not sources; the `raw:` field keeps pointing at the original file.
5. Describe each load-bearing figure as prose on the wiki pages it supports. Wiki text must stand alone for query sessions; a link to an asset is a pointer for humans, never a substitute for the description.
6. If a source is ingested text-only because no render was available, say so in the source page (for example a `Figures not yet inspected` note) so the gap is visible to lint and future sessions.

### Query - Answer From The Wiki

Given a question:

1. Read `wiki/index.md` first.
2. Identify the most relevant pages from the index or shard indexes.
3. Read only the needed page bodies and relevant backlinks.
4. Synthesize a direct answer with `[[wikilink]]` citations to pages used.
5. If the answer reveals durable synthesis or a gap, offer to file it back into `wiki/synthesis/`.
6. Append to `wiki/log.md` when the query is filed back or materially changes the wiki.

### Lint - Health Check The Wiki

Scan the wiki and report:

- Contradictions between pages.
- Stale claims.
- Orphan pages.
- Broken `[[wikilinks]]`.
- Pages missing from `wiki/index.md`.
- Missing or malformed frontmatter.
- Oversized pages that should be split.

Gap-finding is a lint pass focused on what is missing rather than what is broken. Report:

- Important concepts mentioned across pages but lacking their own page.
- Data gaps that new sources could fill; suggest questions to investigate and sources to look for (for example via a web search).

Do not auto-fix lint findings without explicit user instruction. Report findings as a structured list for human review. Gap-finding suggestions are proposals only; do not ingest new sources without user approval.

### Helper Scripts (Optional)

If the bundled skill is present at `.agents/skills/llm-wiki/`, these stdlib-only scripts assist the operations (run from the project root):

- `python .agents/skills/llm-wiki/scripts/wiki_lint.py wiki/` - structural lint checks (orphans, broken links, index gaps, frontmatter, sizing).
- `python .agents/skills/llm-wiki/scripts/wiki_search.py "terms" --top 10` - BM25 search fallback when the index does not route a query.
- `python .agents/skills/llm-wiki/scripts/wiki_stats.py wiki/` - size, link density, and scaling-threshold summary.

Semantic lint (contradictions, stale claims, gap-finding) remains agent judgment; the scripts cover only the structural checks. If the skill directory is absent, perform all checks manually.

## User Preferences

Document user preferences here as they emerge, for example summary style, preferred page sections, citation expectations, or domain-specific folder choices.

Current preferences:

- Keep `AGENTS.md` as the canonical schema.

## Lint Cadence

- Structural lint: after every 5 ingests.
- Semantic lint: weekly or after every 20 ingests.
- Gap-finding: monthly.

Adjust based on the wiki's growth rate.

## Constraints

- `raw/` is append-only for the agent: new source files may be added there during ingest, but existing files are never modified or deleted.
- Do not resolve contradictions silently; surface them to the user.
- Do not auto-fix lint findings without explicit user instruction.
- Prefer updating existing pages over creating duplicates.
- Ensure new pages are linked from relevant pages and listed in `wiki/index.md`.
- Never edit or delete existing `wiki/log.md` entries; append only.
