# Delivery log template

The delivery log records what `/sdlc:ship` did with a specification: each pull request, its
commits, verification, CI, review responses, and every deviation from the plan. Each run reads it
to find what is left. It is a record, not a decision: append, never rewrite past entries.

Pull request ids (`PR1`, `PR2`) and commit ids (`C1`, `C2`) are the specification's.

````markdown
---
sdlc:
  artifact: delivery
  initiative: <slug>
  version: <n>
  status: draft
  mode: <interactive | autonomous>
  inputs:
    - docs/sdlc/<initiative>/04-spec.md
  open_questions: <n>
  assumptions: <n>
  approved_by: null
  approved_at: null
---

# Delivery log: <initiative title>

## Summary

<Where delivery stands: pull requests merged, open, and waiting, and what blocks the rest.>

## Pull requests

| Pull request | Title | Branch | Link | State | Depends on | Changed lines |
|---|---|---|---|---|---|---|

States: `waiting`, `implementing`, `blocked`, `open`, `ci-failing`, `ci-passing`,
`changes-requested`, `approved`, `merged`, `closed`.

## Commits

| Pull request | Commit | Message | Hash | Verification run |
|---|---|---|---|---|

## Deviations from the specification

| Pull request | What differs | Why | Impact | Escalated |
|---|---|---|---|---|

## Pre-push review

| Pull request | Depth and panel | Findings by severity | Fixed | Accepted, with reason |
|---|---|---|---|---|

## Continuous integration

| Pull request | Commit | Failure | Cause, from the log | Fix commit | Flaky |
|---|---|---|---|---|---|

## Review responses

| Pull request | Comment (author, location) | Action: changed, disagreed, asked, or escalated | Reply and commit |
|---|---|---|---|

## Runs

| Date | Mode | Pull requests opened | Waiting | Ended because |
|---|---|---|---|---|

## Next step

<When to run `/sdlc:ship` again and what it will ship, or that delivery is complete.>
````

After these sections, add the closing sections required by the artifact contract: Assumption log,
Open questions, Escalations, Review summary (summarize the pre-push reviews), Change history (one
entry per run).

The log stays `draft` while work remains. When every planned pull request has merged, ask the user
to confirm delivery is complete; only that confirmation sets `status: approved`.
