# AGENTS.md Schema Integration

`AGENTS.md` is the only supported schema file for this wiki skill.

The file has two jobs:

- It tells the agent that the project contains an agent-maintained wiki.
- It defines the wiki schema: page types, frontmatter rules, naming conventions, ingest/query/lint workflows, index format, log format, and user preferences.

## Initialization

When initializing a new wiki, create `AGENTS.md` from `assets/AGENTS.md.template` if it does not already exist.

If `AGENTS.md` already exists, do not overwrite it. The init script should skip it and report that it already existed. Any merge of wiki schema instructions into an existing `AGENTS.md` should be proposed to the user explicitly.

## Updates

Schema changes happen in `AGENTS.md`.

Examples:

- Add a new page type.
- Change frontmatter requirements.
- Shard the index and document the new shard layout.
- Add a user preference that should persist across sessions.
- Change lint cadence or operation rules.

Never edit `AGENTS.md` silently during a lint or migration operation. Show the intended change and get user approval.

## Multiple Projects

Each project owns its own `AGENTS.md`, `wiki/`, and `raw/` directories. Do not write this wiki schema into a global context file because it would apply to projects that do not have this wiki structure.
