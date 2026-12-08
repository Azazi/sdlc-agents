# Incident template

One document per incident. While the incident is live, keep the summary, impact, timeline,
investigation, mitigation, escalation, and communications sections current and mark the
postmortem sections `Pending: incident not resolved`. Once it is resolved, complete the
postmortem sections. Fill every section or mark it `Not applicable: <reason>`.

Identifier scheme: hypotheses `H1`, `H2`; mitigation options `MO1`, `MO2`; contributing factors
`CF1`, `CF2`; follow-up actions `FA1`, `FA2` (assumptions keep the assumption log's `A` ids).

Rules that hold in every section:

- **Times**: UTC throughout, unless the project states another clock; every timeline entry has a
  source.
- **Blameless**: name systems, decisions, and conditions, never individuals as causes. People
  appear only by role, as responders or owners.
- **No sensitive data**: never copy secrets, credentials, tokens, or personal data from logs,
  traces, or tickets; summarize or redact them.
- **Proposals, not actions**: mitigations and communications are proposed for a human to run or
  send; the document records who ran them and when.

````markdown
---
sdlc:
  artifact: incident
  initiative: <affected initiative slug, or null>
  version: <n>
  status: draft
  mode: <interactive | autonomous>
  inputs: []
  open_questions: <n>
  assumptions: <n>
  approved_by: null
  approved_at: null
---

# Incident: <short title>

## Summary

- **State**: <investigating, mitigated, or resolved>, as of <time>
- **Severity**: <level>, by <the project's scale, or the default below>
- **Impact**: <who and what is affected, in one sentence>
- **Duration**: <start to mitigation, and start to resolution, or "ongoing">

Default severity scale, when the project has none: `SEV1` critical service down or data loss or
exposure for many users; `SEV2` major degradation or a key feature unavailable; `SEV3` partial or
minor degradation with a workaround; `SEV4` no user impact yet.

## Impact

| Dimension (users, requests, data, money, SLO) | Measured or estimated | Value | Source |
|---|---|---|---|

## Timeline

All times <UTC, or the project's stated clock>.

| Time | Event | Source | Marker (start, detected, escalated, mitigated, resolved) |
|---|---|---|---|

## Investigation

- **Symptoms**: <what is broken, observed how>
- **Recent changes**: <deployments, configuration, flags, dependencies, traffic, with times>

| Id | Hypothesis | Likelihood | Evidence for | Evidence against | Read-only diagnostic to confirm or rule out | Status (open, confirmed, ruled out) |
|---|---|---|---|---|---|---|

| Time | Diagnostic run (read-only) | Result |
|---|---|---|

## Mitigation

| Id | Option | What it changes | Risk | Reversible, and how | Exact steps | Run by | Status (proposed, done, rejected) |
|---|---|---|---|---|---|---|---|

Prefer the most reversible option that stops the impact, even before the root cause is known.

## Escalation

| Trigger | Escalate to (role) | How |
|---|---|---|

## Communications

| Audience | Channel | Owner | When | Draft |
|---|---|---|---|---|

Drafts are never sent by the agent. Status updates state what is known, what is not, the impact,
and when the next update comes.

## Root cause analysis

- **Proximate cause**: <the change or condition that triggered the incident>
- **Systemic root cause**: <from 5 Whys or a fishbone, the condition in process, tooling, design,
  or information that let the trigger cause harm>

<The 5 Whys chain or fishbone categories, each step backed by evidence.>

## Contributing factors

| Id | Factor | Category (detection, design, process, tooling, information) | Evidence |
|---|---|---|---|

## What went well

## What went wrong

## Where we got lucky

## Follow-up actions

| Id | Action | Horizon (immediate within 24 hours, short-term within 2 weeks, long-term) | Expected outcome | Addresses (root cause or CF) | Owner | Due |
|---|---|---|---|---|---|---|

## Metrics

| Measure | Value | From (timeline markers) |
|---|---|---|
| Time to detect | | start to detected |
| Time to mitigate | | start to mitigated |
| Time to resolve | | start to resolved |
| Error budget consumed | | |

- **Recurrence risk**: <low, medium, or high>, because <reason, and which actions lower it>

## Next step

<While live: the next diagnostic and the next update time. Once resolved: the postmortem review,
and whether `/sdlc:retrospective`, `/sdlc:spec`, or `/sdlc:architecture` should pick up a fix.>
````

After these sections, add the closing sections required by the artifact contract: Assumption log,
Open questions, Escalations, Review summary, Change history.
