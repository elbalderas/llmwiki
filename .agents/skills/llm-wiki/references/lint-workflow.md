# Lint Workflow

Lint protects the wiki from slow structural and semantic drift. Run it on request, after several ingests, before publishing, or whenever navigation starts to feel unreliable.

## 1. Read The Schema

`AGENTS.md` may define custom page types, required fields, tags, cadence, or approval rules. Use those rules before the defaults below.

## 2. Run Structural Lint

```bash
python <skill-dir>/scripts/wiki_lint.py wiki/
```

`<skill-dir>` is this skill's directory — `.agents/skills/llm-wiki/` when bundled with the project.

The script reports:

- Orphan pages with no incoming references.
- Broken `[[wikilinks]]` or frontmatter references.
- Pages missing from the index and index entries without pages.
- Missing or malformed frontmatter.
- Duplicate slugs.
- Oversized pages.
- Stale well-linked pages.

Use `--json` for machine-readable output and `--suggest-pages` to surface repeated capitalized phrases that may deserve pages.

## 3. Triage Findings

Propose fixes before changing user-visible wiki content.

- Orphans usually need a parent-page link or should be merged.
- Broken links need a rename, new page, or removal.
- Index gaps need an added/updated/removed index line.
- Oversized pages should split into smaller atomic pages.
- Frontmatter gaps may indicate either page drift or schema overreach.
- Duplicate slugs need one canonical page and migrated inbound links.

## 4. Run Semantic Review

The script cannot judge meaning. For semantic lint, read a small focused set:

- Recently updated pages.
- Highly linked hub pages from `wiki_search.py --top-linked 10`.
- Pages with hedged or contradicted claims.
- Pages touched by the most recent ingests.

Look for contradictions, outdated claims, duplicated concepts, missing cross-links, and topics that should be promoted from mentions to pages.

## 5. Update Index And Log

After approved fixes, update affected index lines and append:

```markdown
## [YYYY-MM-DD] lint | <summary>
```

Include counts or important pages when useful.

## Cadence

A good default is structural lint after about five ingests, semantic lint weekly or after about twenty ingests, and gap review monthly. Tighten the cadence for fast-growing wikis.

## Avoid

- Silent rewrites.
- Letting reports grow too large to review.
- Treating lint as only cleanup; semantic lint often reveals synthesis opportunities.
- Skipping lint because no one has noticed a problem yet.
