---
name: incident
description: Work a production incident, live or after the fact, in one blameless document. While it is live, track impact and a sourced timeline, rank hypotheses with read-only diagnostics, propose reversible mitigations for a human to run, and draft status updates. Once it is resolved, complete the postmortem with a systemic root cause, contributing factors, owned follow-up actions, and response metrics.
argument-hint: "<symptoms, alert, incident ticket, timeline, or existing incident document> [--autonomous] [--depth quick|standard|deep] [--initiative <slug>]"
disable-model-invocation: true
---

# sdlc incident

Help stop the harm first and understand it second, without touching running systems and without
blame.

## Locate the plugin's references

All paths below are under `${CLAUDE_PLUGIN_ROOT}/references/`. If that variable did not resolve,
find the directory by searching for `references/process/phase-loop.md` under the installed plugin.

## Phase parameters

Run [the phase loop](${CLAUDE_PLUGIN_ROOT}/references/process/phase-loop.md) with:

- **ARTIFACT**: `incident`, not numbered; saved at the incidents path in the artifact contract
- **TEMPLATE**: `${CLAUDE_PLUGIN_ROOT}/references/templates/incident.md`
- **RUBRIC**: `${CLAUDE_PLUGIN_ROOT}/references/rubrics/incident.md`
- **CAPABILITIES**: required none. Optional: `observability`, `error_tracking`,
  `incident_management`, `cd_release`, `cloud_provider`, `container_orchestration`,
  `networking_cdn`, `database`, `security_operations`, `customer_support`, `issue_tracker`,
  `chat`, `email`, `doc_store`, `web_research`. Read-only, always: see below.
- **REQUIRED_FACTS**:
  1. what is broken, and how it was observed;
  2. when it started, and whether it is still happening;
  3. the impact: users, requests, data, and money affected;
  4. recent changes: deployments, configuration, flags, dependencies, traffic;
  5. who is responding, and who decides on mitigation and escalation;
  6. once resolved: the timeline through resolution, and what fixed it.

## Phase guidance

- **Read-only against running systems, in every mode.** Run only diagnostics that read: logs,
  metrics, traces, status, configuration, history. Never restart, roll back, scale, flip a flag,
  change configuration, or write to a database or a production system; `--autonomous` does not
  change this. Propose each mitigation with its exact steps, risk, and how to reverse it, for a
  human to run, and record who ran it and when once they report it.
- **Live first.** If the incident is still happening, skip research beyond the diagnostics,
  review at `quick` depth unless asked for more, and save the document early: summary, impact,
  timeline, ranked hypotheses, mitigation options, escalation triggers, and a status update
  draft. Mark the postmortem sections `Pending: incident not resolved`. Ask at most one batch of
  questions, about current impact and recent changes.
- **Mitigate before you diagnose.** Recommend the most reversible option that stops the impact,
  even while the cause is unknown; never wait for the root cause to propose it.
- **Facts versus inferences.** Every timeline entry has a time and a source. Mark impact as
  measured or estimated. A hypothesis is confirmed only by a diagnostic result.
- **Resume, do not restart.** If an incident document already exists for this incident, read it,
  append to the timeline, and complete the postmortem sections once the incident is resolved;
  never rewrite earlier entries.
- **Blameless.** When the input blames a person, record what happened and trace it to the
  conditions that allowed it; people appear only by role.
- **No sensitive data.** Never copy secrets, credentials, tokens, or personal data from logs,
  traces, or tickets into the document; redact them and say that you did.
- **Escalate early.** A suspected data exposure or security breach, a `SEV1`, or impact still
  growing without a mitigation are escalation triggers: tell the user at once, and draft the
  notification for the responsible role.
- **Communications are drafts.** Offer to send a status update through a recorded `chat`,
  `email`, or `incident_management` capability only after the user approves that exact message
  and destination.
- **Handoff**: once resolved and reviewed, point long-term fixes to `/sdlc:spec` or
  `/sdlc:architecture`, and to `/sdlc:retrospective` if the incident happened during a launch
  window.
