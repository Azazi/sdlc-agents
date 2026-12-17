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
| Review reports | `docs/sdlc/reviews/<YYYY-MM-DD>-<kebab-target>.md` |

Phase numbers: `01` discovery, `02` prd, `03` architecture, `04` spec, `05` delivery, `06` launch,
`07` retrospective. ADR numbers continue the highest number already in the ADR directory; never
reuse a number.

Review reports from `/sdlc:review` follow their own template, not the frontmatter and closing
sections below; a second review of the same target on the same day adds `-2`, `-3`.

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
  outcome:
    result: drafted        # approved | drafted | escalated | back
    back_to: null          # path of the earlier artifact that must change, when result is back
    reason: Ready for approval; 2 open questions need the product owner.
    blocking_escalations: 0
---
```

`open_questions` and `assumptions` must equal the number of unresolved entries in the body
sections below.

`outcome` records how the latest run ended, so a person or an orchestrator can decide the next
step without reading the body. Write it at hand-off in every mode, replacing the previous run's:

- `approved`: the artifact was approved in this run (interactive mode only).
- `drafted`: the draft is complete and waits for approval; any escalations are not blocking.
- `escalated`: the run stopped on a blocking escalation; the artifact is a partial draft.
- `back`: an input artifact from an earlier phase is wrong or contradicts the evidence in a way
  that changes this artifact's outcome, and must be revised first. `back_to` gives its path, and
  an escalation in the body says what must change.

`reason` is one line naming what decides the next step. `blocking_escalations` counts the
unresolved escalations that block progress.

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
- An approval given outside a run, for example by a workflow tool, sets `status: approved`,
  `approved_at`, and `approved_by`: the person's name, or `automated: <approver name>` when no
  person approved it. A phase reading an input approved by `automated:` treats it as unconfirmed.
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
