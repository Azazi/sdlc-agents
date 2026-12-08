---
name: retrospective
description: Run a blameless post-launch retrospective, checking every launch metric and guardrail against measured results, separating evidence from explanation, tracing misses to systemic causes, and turning them into a scored iteration plan and owned follow-up actions, ending in a scale, iterate, pivot, or sunset recommendation for a named decision owner.
argument-hint: "<initiative, launch plan, or results to review> [--autonomous] [--depth quick|standard|deep] [--initiative <slug>]"
disable-model-invocation: true
---

# sdlc retrospective

Learn what a launch actually did, honestly and without blame, and decide what to do next.

## Locate the plugin's references

All paths below are under `${CLAUDE_PLUGIN_ROOT}/references/`. If that variable did not resolve,
find the directory by searching for `references/process/phase-loop.md` under the installed plugin.

## Phase parameters

Run [the phase loop](${CLAUDE_PLUGIN_ROOT}/references/process/phase-loop.md) with:

- **ARTIFACT**: `retrospective`, number `07`
- **TEMPLATE**: `${CLAUDE_PLUGIN_ROOT}/references/templates/retrospective.md`
- **RUBRIC**: `${CLAUDE_PLUGIN_ROOT}/references/rubrics/retrospective.md`
- **CAPABILITIES**: required none. Optional: `product_analytics`, `experimentation_flags`,
  `observability`, `incident_management`, `customer_support`, `crm_sales`, `marketing`,
  `issue_tracker`, `vcs_host`, `ci`, `doc_store`, `chat`, `web_research`. Use them read-only to
  gather evidence; creating issues or posting anything follows the escalation rules.
- **REQUIRED_FACTS**:
  1. what launched, when, and to whom;
  2. the measurement window;
  3. the success metrics, their targets, and the guardrails;
  4. measured results for each metric, with sources;
  5. qualitative signal: user feedback, support, sales;
  6. incidents, guardrail breaches, and rollbacks during the window;
  7. who decides the next move.

## Phase guidance

- **Start from the earlier artifacts.** When the input names an initiative, or none is given,
  load whatever exists of `06-launch.md`, `05-delivery.md`, `02-prd.md`, and `01-discovery.md`,
  and any results the user points to. The launch plan's metrics, guardrails, readiness items, and
  risks are what this retrospective checks.
- **Every metric, even the bad ones.** Report each launch metric and guardrail by its id. When
  the data cannot decide a result (missing instrumentation, too small a sample, too short a
  window), mark it `inconclusive` and say what would decide it; never infer a hit.
- **Evidence before explanation.** Give the data, then the explanation, and label explanations
  without direct evidence as hypotheses. Name confounders such as partial rollout, seasonality,
  or a concurrent campaign, and qualify any result they could explain.
- **Blameless.** When the input blames a person, record the event and trace it to the conditions
  that allowed it (review gates, tests, tooling, information); never name an individual as a
  cause.
- **Keep personal data out.** Summarize feedback and tickets as themes with volumes; paraphrase
  or anonymize quotes, and never copy names, contact details, or health information into the
  document.
- **Size it to the launch.** For an internal feature, mark go-to-market rows and sections
  `Not applicable` and keep the document short.
- **First question batch** (interactive): the window, the results and where they came from, and
  incidents. **Second batch**, only for gaps: qualitative sources and who decides the next move.
- **The decision is not yours.** Recommend scale, iterate, pivot, or sunset, and name who
  decides. In autonomous mode the document stays a draft.
- **Actions stay proposals.** After approval, if an `issue_tracker` capability is recorded, offer
  to create the follow-up actions as issues; show the destination and the exact items first, and
  create them only on explicit approval.
- **Handoff**: for the next iteration point to `/sdlc:discover` or `/sdlc:prd`, and say when the
  next retrospective is due.
