---
name: discover
description: Explore and stress-test a product opportunity, then produce a discovery brief (problem, users, why now, sizing, competitive landscape, ranked unknowns, evidence plan, risks, build-buy-partner) with an explicit pursue, investigate, or stop recommendation.
argument-hint: "<idea, file, URL, or issue> [--autonomous] [--depth quick|standard|deep] [--initiative <slug>]"
disable-model-invocation: true
---

# sdlc discover

Turn an idea into a decision-ready discovery brief: is this opportunity worth pursuing, what must
be true for it to succeed, and what is the cheapest way to find out?

## Locate the plugin's references

All paths below are under `${CLAUDE_PLUGIN_ROOT}/references/`. If that variable did not resolve,
find the directory by searching for `references/process/phase-loop.md` under the installed plugin.

## Phase parameters

Run [the phase loop](${CLAUDE_PLUGIN_ROOT}/references/process/phase-loop.md) with:

- **ARTIFACT**: `discovery`, number `01`
- **TEMPLATE**: `${CLAUDE_PLUGIN_ROOT}/references/templates/discovery-brief.md`
- **RUBRIC**: `${CLAUDE_PLUGIN_ROOT}/references/rubrics/discovery.md`
- **CAPABILITIES**: required none. Optional: `web_research`, `doc_store`, `issue_tracker`,
  `product_analytics`, `customer_support`, `crm_sales`, `data_warehouse_bi`,
  `finance_accounting`, `chat`, `calendar_meetings`. Use them read-only as evidence sources.
- **REQUIRED_FACTS**:
  1. the target users, specific enough to find and interview;
  2. the problem or pain, in the users' terms;
  3. how users cope today (alternatives and workarounds);
  4. why now: what changed;
  5. context: new product or part of an existing one, and for whom the decision is being made;
  6. constraints: budget, timeline, team, regulatory boundaries;
  7. known competitors or adjacent products, if any;
  8. what decision this brief must support (for example invest in a prototype, staff a team,
     choose among several options, or stop);
  9. when choosing among options: the options, the success measures, and how the owner weighs
     them.

## Phase guidance

- **Challenge the framing.** Restate the problem without any solution in it. If the input is a
  solution ("build an app that..."), work back to the problem it solves and say so.
- **First question batch** (interactive): target users, the problem, current workaround, and the
  decision this brief supports. **Second batch**, only if still unknown: why now, constraints,
  known competitors, existing product context.
- **Research priorities**: current alternatives and their pricing and positioning; evidence that
  the problem exists and how often; market size inputs; regulatory constraints for the domain.
  Use `web_research` when available; without it, mark every market claim as an assumption.
- **Never invent numbers.** A market figure, user count, or price without a source is an
  assumption with a verification method, never a fact. Still size the opportunity: when nothing can be sourced, compute
  an order-of-magnitude range from logged assumptions, label it assumption-based, and name the
  input that would move it most. An empty estimate is not acceptable.
- **Several options.** When the decision is to choose among options, compare them in the Options
  compared section and keep the rest of the brief about the shared problem, unknowns, and
  evidence plan; do not write one brief per option. Never pre-select an option the scores do not
  support.
- **Contradictions in the input** (for example "free for users" and "must be profitable from
  launch with no other revenue") are surfaced explicitly. If they change the recommendation,
  follow the escalation process.
- **Stop is a valid answer.** Recommend stopping when the evidence says so, and state what would
  have to change to revisit.
- **Handoff**: a `Pursue` brief points to `/sdlc:prd` with the brief's path once approved.
