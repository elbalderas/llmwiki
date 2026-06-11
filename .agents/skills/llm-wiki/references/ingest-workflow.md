# Ingest Workflow

Use this procedure when a source should become part of the wiki. Follow `AGENTS.md` first if the project has customized the workflow.

## 1. Confirm The Source Location

If the source isn't already in `raw/`, place it there. Keep the original content unchanged.

Use a slugified filename: lowercase, hyphens for spaces, no special characters, with the original extension. this will become the slug of the source-summary page in `wiki/sources/`.


## 2. Read The Source

Read short sources directly. For long PDFs, books, transcripts, or large notes, read in chunks: map the sections first, then summarize each chunk before moving on. Treat roughly 5,000 words as the threshold for chunked reading, and never load a source whole if it would consume more than about a quarter of the context window.

Only inspect images that appear load-bearing from the surrounding text, such as referenced figures, charts, or diagrams.

## 3. Discuss Takeaways Before Writing

For interactively ingested sources, summarize the key takeaways to the user before touching the wiki: what stands out, what connects to existing pages, what looks surprising or contradictory. Let the user steer emphasis — what to highlight, what to skip — and only then proceed.

Skip this step when batch-ingesting multiple sources or when the user asked for unattended processing; the final report-back step covers those cases.

## 4. Check Existing Coverage

Before writing pages, read `wiki/index.md` or the relevant shard. Identify existing pages that the source touches and possible new pages it may justify.

Confirm candidate pages by reading them. Do not create a duplicate just because the source uses slightly different wording.

## 5. Write The Source Summary

Use the page template (`assets/page.md.template`) as a starting point and create `wiki/sources/<source-slug>.md` with source frontmatter:

```yaml
---
title: "Original Source Title"
type: source
tags: []
created: 2026-04-15
updated: 2026-04-15
authors: []
url:
raw: raw/<source-slug>.md
ingested: 2026-04-15
entities: []
concepts: []
---
```

Summarize what future queries need: key claims, methods, conclusions, caveats, contradictions, and open questions. Do not paraphrase the entire source.

End source pages with a "Where this fits" section listing `[[wikilinks]]` to relevant entity and concept pages when those pages exist.

## 6. Update Existing Pages

For each touched page, make a small targeted edit in the appropriate section. Use `str_replace`, not full rewrites. Add the source slug to frontmatter where relevant and cite the source summary in the body with `[[source-slug]]`.

Common outcomes:

- Corroboration: add the new source as another citation `..., as established in [[paper-X]] and now corroborated by [[paper-Y]]`.
- Contradiction: keep both claims and mark the disagreement explicitly adding a "## Contradictions" section.
- New angle: add a short subsection rather than blending unrelated material into old prose.
- Page too large: split before adding more content.

## 7. Create New Pages Only When Durable

Create a new entity or concept page when the source treats it as a real topic or future sources are likely to build on it. If it is a passing mention, link or describe it inside an existing page instead.

New non-source pages need `title`, `type`, `tags`, `sources`, `created`, and `updated`. They also need at least one useful inbound link when possible.

## 8. Update Index And Log

Add or update one-line index entries for all new or materially changed pages. Keep summaries tight enough for index-first navigation.

Append to `wiki/log.md`:

```markdown
## [YYYY-MM-DD] ingest | <source title>
```

Add a short note with important touched pages or contradictions when useful.

## 9. Report Back

Tell the user what changed: source page created, pages updated, pages added, contradictions flagged, and follow-up questions worth pursuing.

## Avoid

- Loading huge sources into context at once.
- Rewriting full pages for small updates.
- Creating orphan pages.
- Treating prior wiki prose as source truth.
- Deferring a required page split to a future lint pass.
