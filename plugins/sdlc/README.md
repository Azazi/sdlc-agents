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

## Commands

| Command | What it does | Output |
|---|---|---|
| `/sdlc:setup` | Discovers the tools in your environment and records which capability each serves | `.sdlc/config.yaml` |
| `/sdlc:discover <idea>` | Stress-tests an opportunity and recommends pursue, investigate further, or stop | `docs/sdlc/<initiative>/01-discovery.md` |
| `/sdlc:prd [brief or idea]` | Turns a discovery brief or idea into testable, traceable requirements | `docs/sdlc/<initiative>/02-prd.md` |
| `/sdlc:architecture [PRD]` | Designs the solution's structure and records each significant decision | `docs/sdlc/<initiative>/03-architecture.md`, `docs/adr/NNNN-*.md` |

Every phase command accepts `--autonomous` (no questions; assumptions are logged and the artifact
stays a draft), `--depth quick|standard|deep` (how much research and review), and
`--initiative <slug>` (the folder all of one initiative's artifacts share).

## Status

Components are added incrementally; see the repository's `docs/adr/` for the design record.
