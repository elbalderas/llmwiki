---
name: llm-wiki
description: |
  Build and maintain an agent-curated markdown knowledge base. Use this skill when a user is accumulating sources over time and wants durable notes rather than one-off chat answers: ingest papers, articles, transcripts, PDFs, meeting notes, or pasted text; answer questions from accumulated wiki pages; lint the knowledge base; or initialize the template. Trigger on requests such as "add this to my wiki", "ingest this paper", "compile this into the knowledge base", "what does my wiki say about X", "lint the wiki", "audit the knowledge base", "research notes", "second brain", or "personal knowledge base". The implementation stays scalable by combining atomic pages, index-first navigation, sparse frontmatter, optional sharded indexes, and small helper scripts.
reference: |
 Andrej Karpathy's April 2026 gist https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
---

# LLM Wiki

This skill implements an "LLM Wiki" pattern. It maintains a project markdown wiki on behalf of the user. The user supplies source material and asks questions. The agent reads sources, writes concise wiki pages, links related pages, tracks unresolved contradictions, updates the index, and records material operations in the log.

## Core Model

The system has three layers:

- `raw/`: immutable user-provided source material.
- `wiki/`: generated markdown pages maintained by the agent.
- `AGENTS.md`: the project-specific schema, conventions, and operating rules.

The system has three operations:

- `ingest`: read a source, summarize it, update touched pages, add links, update the index, append the log.
- `query`: use the index to find relevant pages, answer with wiki citations, and offer to file durable synthesis.
- `lint`: check for structural drift, stale or contradictory claims, missing links, and schema gaps.

Use `references/architecture.md` for rationale. 
Use `references/ingest-workflow.md`, `references/query-workflow.md`, and `references/lint-workflow.md` for step-by-step procedures.

## Operating Rules

- Read `AGENTS.md` before changing an existing wiki page. Its schema overrides this skill's defaults.
- Use `wiki/index.md` first when answering questions. Do not brute-force read the whole wiki unless it is tiny.
- Keep raw sources unchanged. If a source needs annotation, write a wiki page that cites it.
- Prefer surgical edits to existing pages over rewrites.
- Create new pages only for durable entities, concepts, sources, or synthesis.
- Make new pages discoverable through both `wiki/index.md` and at least one meaningful link when possible.
- Append to `wiki/log.md` after ingests, filed queries, lint passes, sharding, or schema changes.

## Default layout

```text
<project-root>/
  AGENTS.md
  raw/
    assets/
  wiki/
    index.md
    log.md
    .page-template.md
    sources/
    entities/
    concepts/
    synthesis/
```

Use other names only when the project schema declares them. If the user already has a `kb/`, `notes/`, or `vault/` convention, follow it and update the schema.

## Scale Discipline

**Atomic pages.** Pages stay atomic. Soft cap: about 400 lines or 2,000 words. Hard cap: 800 lines. When these limits are reached, split the page by extracting sub-concepts into their own pages and link them to the parent page.
**Index-first navigation.** Always read `index.md` (or the relevant sharded index under `indexes/`) first to identify candidate pages, then go deep only on those. Index summaries should be short and useful enough to route queries.
**Sharded indexes.** Shard `wiki/index.md` when it grows past about 300 lines or the wiki passes about 150 pages. Do it by moving category-specific entries into `indexes/<category>.md` files (e.g. `indexes/entities.md`, `indexes/concepts.md`, `indexes/sources.md`, or finer domain shards).
**YAML frontmatter on every page.** Every page carries `title`, `type`, `tags`, `created`, and `updated`; non-source pages add `sources`, while source pages add `authors`, `url`, `raw`, and `ingested` instead. The `wiki_search.py` script can filter on these without reading page bodies. See `references/page-conventions.md`.
**Surgical edits, not rewrites.** Use `str_replace` when updating a page to touch only the relevant section. Avoid rewriting whole pages.
**Backlink discovery via grep.** Use `grep -rl "\[\[entity-name\]\]" wiki/` to find a page that references a given entity.
**Search script for large wikis.** Use `scripts/wiki_search.py` (BM25) as a fallback when index language does not match the query, or when the wiki passes about 300 pages. It does not replace index-first navigation.
**Chunked source ingestion.** Large raw sources (roughly 5,000+ words: long PDFs, book chapters, lengthy transcripts) should be read in chunks during ingest, not loaded whole. See the ingest workflow `references/ingest-workflow.md`.
- Use `scripts/wiki_lint.py` regularly enough that findings remain reviewable.

The scaling details and migration thresholds are in `references/scaling-playbook.md`.

## Initialize a wiki

If the project has no wiki yet, run the bootstrap script from this skill directory:

```bash
python scripts/init_wiki.py <project-root> [--wiki-dir wiki] [--raw-dir raw]
```

The script creates missing directories and seed files without overwriting existing files. After initialization, review `AGENTS.md` with the user before the first ingest.

## Failure Controls

- **Silent corruption**: Cite raw-backed source summary pages and hedge uncorroborated claims.
- **Self-reference drift**: When reconciling a claim, check the relevant source summary or raw source instead of trusting prior prose blindly.
- **Maintenance overload**: If lint output becomes too large to review, revise the schema or shard/split pages.
- **Bad fit**: If the data is primarily relational or transactional, recommend a database instead of forcing markdown to act like one.

## Reference Files

- `references/architecture.md` - design model and rationale.
- `references/ingest-workflow.md` - source integration procedure.
- `references/query-workflow.md` - answering questions and filing synthesis.
- `references/lint-workflow.md` - structural and semantic health checks.
- `references/page-conventions.md` - frontmatter, naming, links, page shape.
- `references/scaling-playbook.md` - sharding and growth thresholds.
- `references/agents-schema-integration.md` - how `AGENTS.md` anchors the schema.

## Scripts

Script paths in this skill are relative to the skill's own directory — `.agents/skills/llm-wiki/` when bundled with the project. When running from the project root, or when the skill is installed elsewhere (`.claude/skills/`, `.opencode/skills/`, a global skills directory), prefix the path accordingly.

- `scripts/init_wiki.py` - create the default wiki structure.
- `scripts/wiki_search.py` - BM25 search and backlink/top-linked helpers.
- `scripts/wiki_lint.py` - structural lint checks.
- `scripts/wiki_stats.py` - size, type, link, and scaling summary.

## Templates

- `assets/AGENTS.md.template` - starter project schema.
- `assets/index.md.template` - starter wiki catalog.
- `assets/log.md.template` - starter operation log.
- `assets/page.md.template` - generic page scaffold.
