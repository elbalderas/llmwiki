# Scaling Playbook

The wiki should not become more expensive to navigate just because it has more pages. Use these thresholds to keep query cost bounded.

## Below 50 Pages

A single `wiki/index.md` is enough. Keep the default page-type folders because they cost little and make future growth easier.

## Around 150 Pages Or 300 Index Lines

Shard the index.

1. Create `wiki/indexes/`.
2. Move entries into shards such as `sources.md`, `entities.md`, `concepts.md`, and `synthesis.md`.
3. Turn top-level `wiki/index.md` into a short directory of shard links and counts.
4. Update `AGENTS.md` so future sessions know where index entries live.

If one shard later exceeds the same threshold, split that shard by domain-specific subcategory.

## Around 300 Pages

Use search as a normal fallback for fuzzy questions:

```bash
python <skill-dir>/scripts/wiki_search.py "query terms" --top 10
```

`<skill-dir>` is this skill's directory — `.agents/skills/llm-wiki/` when bundled with the project.

Useful options:

- `--type concept`
- `--tag research`
- `--since 2026-01-01`
- `--backlinks page-slug`
- `--top-linked 10`

Search complements the index. It should not replace index-first navigation.

## Around 500 Pages

Run structural lint frequently enough that reports stay reviewable. Hub pages and frequently updated pages need extra attention because they accumulate drift fastest.

At this size, the search helper may eventually need a persistent index. The current `--cache` flag is reserved for that future extension.

## When Questions Turn Relational

Page count is not the only trigger. If queries routinely take relational shapes — who did what, what connects to what, paths between entities — grep-based backlinks stop being enough at any size. Two off-ramps, milder first:

1. **A typed graph layer.** Declare typed relationships in page frontmatter (predicate, object, source, evidence quote), compile them into a queryable index such as SQLite, and keep markdown canonical so the graph can be deleted and rebuilt at any time. The [praneybehl/llm-wiki-plugin](https://github.com/praneybehl/llm-wiki-plugin) implements this approach if you want a reference.
2. **A real database**, when the data itself is relational or transactional rather than the questions occasionally being so. At that point the wiki becomes commentary on the system of record, not the record itself.

Do not build either preemptively. The trigger is recurring relational questions the index and backlinks answer poorly, not the anticipation of them.

## Around 1,000 Pages

Re-evaluate whether markdown is still the right storage model. Consider a database when the user's questions are mostly relational (see "When Questions Turn Relational"), when lint reports are consistently too large, or when the schema has grown into a database schema expressed in markdown.

## Do Not Shard Early

Sharding adds navigation overhead. Wait until the threshold is real.

## Custom Page Types

Add a page type only when a category is common, durable, and benefits from its own folder or rules. For one-off distinctions, use tags or prose.

## Signs The Schema Needs Revision

- The same lint issue keeps recurring.
- New pages repeatedly fail to fit current types.
- Tags become too numerous to be useful.
- The user keeps correcting the same decision.
- Index summaries no longer route queries reliably.
