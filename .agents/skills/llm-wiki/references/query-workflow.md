# Query Workflow

Use this procedure when answering from the wiki. The goal is a direct answer with traceable wiki citations and bounded context use.

## 1. Check The Schema

Read `AGENTS.md` if you have not already done so in the session. It may define answer style, synthesis filing rules, or custom folders.

## 2. Navigate From The Index

Start with `wiki/index.md`. If the index points to shard files under `wiki/indexes/`, read only the shards relevant to the question.

Select a short candidate list from index summaries. If you need dozens of pages, the index is not doing its job or the question needs narrowing.

## 3. Use Search Only As Fallback

When index language does not match the user's question, use the bundled search helper:

```bash
python <skill-dir>/scripts/wiki_search.py "query terms" --top 10
```

`<skill-dir>` is this skill's directory — `.agents/skills/llm-wiki/` when bundled with the project.

Useful filters include `--type`, `--tag`, `--since`, `--backlinks`, and `--top-linked`.

## 4. Read Candidate Pages

Read selected pages fully. Follow only links or backlinks that materially affect the answer. If a hard claim depends on a source summary, read that summary too. Return to `raw/` only when the wiki summary is insufficient or contested.

## 5. Answer With Citations

Write the answer in your own words. Cite wiki pages with `[[page-slug]]`, and include raw-source paths when the user needs direct verification.

If the wiki has no coverage, say so and suggest source material to ingest. If pages disagree, surface the disagreement instead of choosing silently.

## 6. File Durable Synthesis When Useful

Offer to file the answer when it creates reusable synthesis: comparisons, recurring answers, timelines, or analysis spanning multiple pages.

Filed synthesis pages use frontmatter like:

```yaml
---
title: "Short Synthesis Title"
type: synthesis
tags: []
sources: [page-1, page-2]
created: 2026-04-15
updated: 2026-04-15
question: "Original question"
sources_consulted: [page-1, page-2]
---
```

Add the synthesis page to the index and append a query entry to the log.

## Special Cases

- Missing-topic questions: identify coverage gaps and candidate sources.
- Comparisons: check whether a synthesis page already exists before writing a new one.
- Timelines: combine relevant page dates, source dates, and log entries.
- Source-specific questions: read the source summary first, then raw material only if needed.

## Avoid

- Reading every page to be safe.
- Filing trivial lookups as permanent synthesis.
- Citing generated prose when the user needs a raw-source citation.
- Inventing an answer when the wiki is silent.
