# Page Conventions

These defaults define page shape. A project's `AGENTS.md` can narrow or extend them.

## Frontmatter

Every page starts with YAML frontmatter. Base fields:

```yaml
---
title: "Human Readable Title"
type: concept
tags: []
created: 2026-04-15
updated: 2026-04-15
---
```

Non-source pages also include:

```yaml
sources: [source-summary-slug]
```

Source pages omit `sources` and include:

```yaml
authors: []
url:
raw: raw/source-file.md
ingested: 2026-04-15
```

Source pages may optionally list `entities: []` and `concepts: []` with the slugs of pages the source touches.

Use bare slugs in frontmatter lists. Use `[[wikilinks]]` in page bodies. The scripts treat `sources`, `entities`, `concepts`, and `sources_consulted` as reference lists for link checks.

## Page Types

- `source`: summary of one raw source.
- `entity`: a specific thing such as a person, organization, tool, product, paper, or dataset.
- `concept`: a durable idea, method, framework, process, or mechanism.
- `synthesis`: a cross-cutting answer, overview, comparison, or filed query result.

Add custom types only when they need their own folder, index section, or lint expectations.

## Names And Links

Filenames are lowercase, hyphenated slugs with no spaces. Wikilinks use the slug without folder or extension: `[[page-slug]]`. Aliases are allowed in prose: `[[page-slug|display text]]`.

Basenames must be unique across the wiki so simple wikilinks remain unambiguous.

## Size

Soft cap: about 400 lines or 2,000 words.

Hard cap: 800 lines.

Split pages by extracting a subtopic into its own atomic page, then linking both directions where appropriate.

## Body Guidance

Source pages should state what the source contributes, then cover important claims, methods, conclusions, caveats, and where the source fits.

Entity pages should define the entity and record source-backed attributes.

Concept pages should define the concept, explain variants or boundaries, and link heavily to related pages.

Synthesis pages should answer the filed question or framing and end with consulted pages when helpful.

## Claim Handling

Hedge claims that only one source supports. Preserve contradictions rather than resolving them silently. Prefer short quotes only when exact wording is load-bearing; otherwise paraphrase in a neutral, encyclopedic voice.
