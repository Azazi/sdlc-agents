# 0003. Phases hand off through versioned artifacts with a shared frontmatter contract

- Status: Accepted
- Date: 2026-12-03

## Context

Each phase consumes the previous phase's output: a discovery brief feeds the PRD, the PRD feeds
the architecture, the architecture feeds the technical specification. If those handoffs happen
through conversation memory, they are lost between sessions, cannot be reviewed, and cannot be
picked up by another person. Handoffs need to be durable, inspectable, and machine-readable.

## Decision

Every phase agent writes a Markdown artifact whose YAML frontmatter follows one contract:

```yaml
sdlc:
  artifact: prd                # discovery | prd | architecture | adr | spec | ...
  initiative: shared-expenses  # kebab-case slug, stable across all phases of one initiative
  version: 1                   # incremented on every approved revision
  status: draft                # draft | in-review | approved | superseded
  mode: interactive            # interactive | autonomous
  inputs:                      # artifacts this one was derived from, by path
    - docs/sdlc/shared-expenses/01-discovery.md
  open_questions: 2            # count; the questions themselves live in the body
  assumptions: 3               # count; the assumption log lives in the body
  approved_by: null            # who approved, when status is approved
  approved_at: null            # ISO 8601 date
```

- **Default location**: `docs/sdlc/<initiative>/NN-<artifact>.md` in the user's project, with
  ADRs in `docs/adr/NNNN-<title>.md`. The location is configurable in `.sdlc/config.yaml`.
- A phase agent refuses to treat an input as settled unless its `status` is `approved`; it may
  proceed from a draft only if the user says so, and then records that in its own assumption log.
- Publishing to an external document store is an optional extra step after approval; the local
  file stays the source of truth.

## Alternatives considered

- **Conversation-only handoff.** Rejected: not durable, not reviewable, not shareable.
- **A database or structured store.** Rejected: an extra dependency for no benefit at this scale;
  Markdown in the repository is reviewable in pull requests and readable by people.
- **Free-form documents without frontmatter.** Rejected: the next phase could not reliably tell
  what an artifact is, what it was derived from, or whether it was approved.

## Consequences

- Any phase can start from any approved artifact, in a new session, by a different person.
- Artifacts are reviewed like code, in pull requests.
- The contract is versioned with the plugin; a breaking change to it needs a new ADR.
