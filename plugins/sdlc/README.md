# sdlc plugin

Lifecycle specialists for Claude Code. Each phase agent runs the same disciplined loop:
read the input, close gaps by asking, research, draft from a template, review the draft
against a rubric, wait for approval, and save a durable artifact the next phase can consume.

The plugin is self-contained. It carries its own engineering standards and discovers the
tools available in your environment (issue tracker, document store, chat, CI, observability)
at runtime instead of assuming any particular vendor.

## Install

Replace `<owner>` with the GitHub account or organization that hosts your copy of this repository:

```
/plugin install sdlc --marketplace <owner>/sdlc-agents
```

Requires Claude Code 2.1.275 or later.

## Status

Components are added incrementally; see the repository's `docs/adr/` for the design record.
