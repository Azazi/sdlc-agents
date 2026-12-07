---
name: launch
description: Plan a product or feature launch from the earlier artifacts, covering positioning, channels, pricing, launch sequence, metrics with guardrails, an evidence-based readiness scorecard that blocks on critical gaps, rollback, and drafted stakeholder communications, ending in a launch, conditional, or hold recommendation for a named decision owner.
argument-hint: "<initiative, PRD, delivery log, or launch description> [--autonomous] [--depth quick|standard|deep] [--initiative <slug>]"
disable-model-invocation: true
---

# sdlc launch

Decide whether something is ready to reach its users, and plan how it reaches them, without
claiming readiness the evidence does not support.

## Locate the plugin's references

All paths below are under `${CLAUDE_PLUGIN_ROOT}/references/`. If that variable did not resolve,
find the directory by searching for `references/process/phase-loop.md` under the installed plugin.

## Phase parameters

Run [the phase loop](${CLAUDE_PLUGIN_ROOT}/references/process/phase-loop.md) with:

- **ARTIFACT**: `launch`, number `06`
- **TEMPLATE**: `${CLAUDE_PLUGIN_ROOT}/references/templates/launch.md`
- **RUBRIC**: `${CLAUDE_PLUGIN_ROOT}/references/rubrics/launch.md`
- **CAPABILITIES**: required none. Optional: `issue_tracker`, `vcs_host`, `ci`, `cd_release`,
  `product_analytics`, `experimentation_flags`, `observability`, `incident_management`,
  `customer_support`, `crm_sales`, `marketing`, `legal_contracts`, `doc_store`, `chat`, `email`,
  `web_research`. Use them read-only to gather evidence; anything that sends or publishes follows
  the escalation rules.
- **REQUIRED_FACTS**:
  1. what launches, and its delivery state;
  2. the audience in each launch stage, and the dates or triggers;
  3. the success metrics, baselines, and guardrails;
  4. the owners: launch decision, engineering on-call, support, legal and compliance;
  5. whether it is an internal feature or reaches customers or the market;
  6. the rollback procedure and whether it has been rehearsed;
  7. regulatory, contractual, or privacy obligations at launch.

## Phase guidance

- **Start from the earlier artifacts.** When the input names an initiative, or none is given,
  load whatever exists of `01-discovery.md`, `02-prd.md`, `04-spec.md`, and `05-delivery.md`.
  Cite them; ask or assume only what they do not answer.
- **Delivery state is evidence.** A capability whose pull request is not merged, or whose checks
  are failing, is not ready: it becomes a readiness item, and its severity follows the
  requirement's importance.
- **Never mark a sign-off you cannot see.** A verbal or reported approval (legal, security,
  support) is `at risk` with the owner named until there is a record of it.
- **Size it to the launch.** For an internal feature, mark positioning, channels, and pricing
  `Not applicable` and keep the plan to readiness, sequence, metrics, rollback, and
  communications.
- **First question batch** (interactive): audience and dates, the launch decision owner, the
  guardrails, and any sign-offs still pending. **Second batch**, only if it reaches customers:
  pricing constraints, channels, and the sales motion.
- **The decision is not yours.** Recommend launch, launch with conditions, or hold, and name who
  decides; never record a launch as decided. In autonomous mode the plan stays a draft.
- **Communications are drafts.** After approval, if a `chat`, `email`, or `marketing` capability
  is recorded, offer to send each draft; show the exact destination and text, and send only on
  explicit approval of that message.
- **Handoff**: after the launch, point to `/sdlc:retrospective` once the first metric window has
  passed.
