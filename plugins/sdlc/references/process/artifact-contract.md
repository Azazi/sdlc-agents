# Artifact contract

How phase artifacts are named, structured, versioned, saved, and published. The rationale is in
the repository's ADR 0003.

## Location

Read `.sdlc/config.yaml` in the project root if present (see
[capability-discovery.md](capability-discovery.md)); otherwise use the defaults:

| Artifact | Default path |
|---|---|
| Phase artifacts | `docs/sdlc/<initiative>/<NN>-<artifact>.md` |
| Architecture decision records | `docs/adr/<NNNN>-<kebab-title>.md` |
| Incidents | `docs/sdlc/incidents/<YYYY-MM-DD>-<kebab-title>.md` |

Phase numbers: `01` discovery, `02` prd, `03` architecture, `04` spec, `05` delivery, `06` launch,
`07` retrospective. ADR numbers continue the highest number already in the ADR directory; never
reuse a number.

Incidents are not numbered phases: the date is the incident's start date, and the `initiative`
field names the affected initiative, or is `null` when there is none.

When there is no project directory (for example a conversation outside any repository), ask where
to save, suggesting the current directory.

## Frontmatter

```yaml
---
sdlc:
  artifact: prd
  initiative: shared-expenses
  version: 1
  status: draft            # draft | in-review | approved | superseded
  mode: interactive        # interactive | autonomous
  inputs:
    - docs/sdlc/shared-expenses/01-discovery.md
  open_questions: 2
  assumptions: 3
  approved_by: null
  approved_at: null        # YYYY-MM-DD
---
```

`open_questions` and `assumptions` must equal the number of unresolved entries in the body
sections below.

## Required body sections

After the template's own sections, every artifact ends with:

1. **Assumption log**: the table from [intake.md](intake.md), or "None".
2. **Open questions**: numbered, each with who can answer it.
3. **Escalations**: notes from [escalation.md](escalation.md), or "None".
4. **Review summary**: depth used, panel, findings by severity, what changed, what was accepted.
5. **Change history**: `version`, date, summary of the change.

## Versioning and status

- `draft` -> `in-review` when shown for approval; -> `approved` only on explicit approval, recording
  who and when; -> `superseded` when a newer version or a replacing artifact is approved.
- Revising an approved artifact: increment `version`, set `status: draft`, add a change history
  entry. Never silently edit an approved artifact.
- Before overwriting any existing file, read it and confirm the overwrite is the intended revision.
- Numbers of open questions, assumptions, and escalations are never reused or renumbered, because
  other sections cite them. When one is settled, keep it in place and mark it
  `Resolved (<date>): <answer>`.
- After editing an artifact, read it again in full and correct any section that contradicts
  another.

## Publishing

The local file is the source of truth. After approval, if a `doc_store` or `issue_tracker`
capability is recorded, offer to publish a copy and show the destination first. Publish only on
explicit approval, then add the published location to the change history.
