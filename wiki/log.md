# Wiki Log

Append-only operation history for this wiki. Add new entries at the bottom; do not edit or delete old entries.
Use `## [YYYY-MM-DD] <operation> | <description>` for each entry so simple tools can parse the log.

Operations:
- `ingest` - a source was processed into the wiki.
- `query` - a question was answered against the wiki, usually when filed back as synthesis.
- `lint` - a health check was run.
- `schema` - the schema changed.
- `shard` - index layout changed.

---

## [2026-06-11] schema | Documented optional frontmatter fields (entities, concepts, question, sources_consulted)

Added the reference-list fields already used by the skill workflows and scripts to the optional frontmatter spec in AGENTS.md.

## [2026-06-11] schema | Defined gap-finding in the Lint operation

Added gap-finding checks (concepts lacking pages, data gaps fillable by new sources) to AGENTS.md so the monthly gap-finding cadence references a defined operation.

## [2026-06-11] schema | Added pre-write takeaway discussion step to Ingest

Interactive ingests now confirm emphasis with the user before wiki edits (AGENTS.md step 3, ingest-workflow step 3); batch/unattended ingests skip it. Resynced AGENTS.md.template with the live schema.

## [2026-06-11] schema | Quantified source chunking thresholds

Ingest now chunks sources over ~5,000 words and never loads a source exceeding ~25% of the context window in one read.

## [2026-06-11] schema | Added template versioning (1.0.0) and CHANGELOG.md

AGENTS.md now records the template version; CHANGELOG.md tracks template changes for projects that copied earlier versions.

## [2026-06-11] schema | Clarified raw/ as append-only; documented helper scripts

Constraints now state the agent may add new files to raw/ during ingest but never modify existing ones. Added an optional Helper Scripts section pointing at the bundled lint/search/stats scripts.
