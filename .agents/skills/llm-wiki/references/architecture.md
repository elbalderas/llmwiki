# Architecture

This reference describes the architecture of the knowledge base. The details here are defaults; `AGENTS.md` is the project-specific source of truth.

## Three layers

### Raw sources

`raw/` holds the user's source material: PDFs, article captures, transcripts, code repos, notes, screenshots, datasets, or any other input the user wants incorporated. They are **immutable**. The user owns this layer. The agent may add new source files there during ingest, but must never revise, normalize, or add commentary to existing files inside `raw/`.

Immutability gives the wiki an audit trail. If generated pages drift, the user can still compare them against the original source.

### Wiki pages

`wiki/` contains agent-written markdown. The agent owns this layer. The user reads them. Pages are organized by type:

- `wiki/sources/`: one summary page per ingested source.
- `wiki/entities/`: pages about products, papers, tools, datasets, places, people or other specific things.
- `wiki/concepts/`: pages about methods, abstractions, mechanisms, frameworks, ideas, and processes.
- `wiki/synthesis/`: cross-source analyses, comparisons, overviews, and filed-back query results.

The user owns the choice of sources and questions. 
The agent owns the generated wiki layer so conventions remain consistent across sessions.

### The schema

`AGENTS.md` describes to the agent how to maintain this specific knowledge base. It documents page types, naming conventions, frontmatter, tag taxonomy, index format, log format, user preferences, custom workflows and any domain-specific folders.

Treat the schema as living documentation. When the user repeatedly corrects a style or structural choice, propose encoding that preference in `AGENTS.md`.

## Three operations

### Ingest

Ingest turns a source into durable wiki knowledge. The agent reads the source (chunked if large), writes a source-summary page, updates surgically touched entity/concept/synthesis pages, creates only justified new pages, updates the index, and appends the log.

See `ingest-workflow.md`.

### Query

Query answers come from the wiki, not from scanning every raw file. The agent reads the index, selects a small set of candidate pages, follows only useful links/backlinks, answers with citations, and offers to file `wiki/synthesis/` if it enriches the knowledge (compounding knowledge through good answers).
The agent offers to file, but the user can decline to file trivial answers.

See `query-workflow.md`.

### Lint

Periodic health checks to find drift before it compounds. Scripts can catch structural issues such as broken links, index gaps, duplicate slugs, missing frontmatter, oversized pages, and stale hubs. The agent handles semantic review: contradictions, outdated claims, missing concepts, and weak cross-references.
Lint findings are presented as proposed edits, not silent rewrites. The user approves changes.

See `lint-workflow.md`.

## Design rationale

Markdown is portable, versionable, easy for humans to edit, and easy for agents to read. It is not a database. If the user's problem needs joins, transactions, or strict referential integrity, use an actual database and treat the wiki as commentary or documentation.

The index is the routing layer. It keeps query cost bounded as the wiki grows by letting the agent choose candidate pages before reading bodies.

Filing synthesis matters because a good answer is new knowledge. If the answer connects multiple pages in a reusable way, storing it prevents future sessions from rediscovering the same relationship.
