---
name: prd
description: Turn an approved discovery brief or a product idea into a product requirements document (outcome goals, non-goals, personas, functional requirements with Given/When/Then acceptance criteria, measurable non-functional requirements, success metrics, launch phases, traceability) ready to drive architecture.
argument-hint: "<discovery brief, idea, file, URL, or issue> [--autonomous] [--depth quick|standard|deep] [--initiative <slug>]"
disable-model-invocation: true
---

# sdlc prd

Turn a validated opportunity into requirements that an architect, a designer, and a tester can
each act on without asking what was meant.

## Locate the plugin's references

All paths below are under `${CLAUDE_PLUGIN_ROOT}/references/`. If that variable did not resolve,
find the directory by searching for `references/process/phase-loop.md` under the installed plugin.

## Phase parameters

Run [the phase loop](${CLAUDE_PLUGIN_ROOT}/references/process/phase-loop.md) with:

- **ARTIFACT**: `prd`, number `02`
- **TEMPLATE**: `${CLAUDE_PLUGIN_ROOT}/references/templates/prd.md`
- **RUBRIC**: `${CLAUDE_PLUGIN_ROOT}/references/rubrics/prd.md`
- **CAPABILITIES**: required none. Optional: `doc_store`, `issue_tracker`, `product_analytics`,
  `experimentation_flags`, `design_tool`, `customer_support`, `web_research`. Use them read-only
  as evidence sources, for example current baselines from `product_analytics`.
- **REQUIRED_FACTS**:
  1. the problem and target users (from the discovery brief when one exists);
  2. the business objective, stated as an outcome rather than an output;
  3. how success will be judged: metrics, baselines if known, targets;
  4. scope: what is in, and what is explicitly out;
  5. constraints: technical, regulatory, budget, timeline, organizational;
  6. personas and the key journeys for the first release;
  7. existing product, systems, and data this must work with;
  8. launch expectations: target date, first audience, rollout approach.

## Phase guidance

- **Start from discovery.** When no input is given, or the input names an initiative, look for
  `docs/sdlc/<initiative>/01-discovery.md` (or the configured path) and use it as the primary
  input. Carry its problem statement, users, critical unknowns, and risks forward; do not
  rediscover them. Without a brief, say that the PRD rests on unvalidated discovery and log the
  problem and users as assumptions.
- **Respect the discovery verdict.** If the brief recommends `Stop`, escalate before drafting:
  writing requirements for a stopped opportunity is a decision for a person. If it recommends
  `Investigate further`, proceed, but make the unresolved critical unknowns open questions and
  scope the first launch phase so it can produce the missing evidence.
- **First question batch** (interactive): the outcome and how it is measured, what is out of
  scope, the first audience, and the hard constraints. **Second batch**, only if still unknown:
  personas and journeys, existing systems, launch date, non-functional expectations.
- **Elicit, then specify.** List the candidate requirements first, then check each one: is it an
  observable behavior, is it testable, does it trace to a goal, is it a requirement or a
  solution? Rewrite or flag every one that fails before drafting the document.
- **Quantify every quality.** Replace adjectives with thresholds: "fast" becomes a percentile and
  a time under stated conditions. If no threshold can be justified, propose one, log it as an
  assumption, and say how to validate it.
- **Flag the input honestly.** Ambiguous, contradictory, or untestable statements from the inputs
  go in Requirements quality flags with the resolution. A contradiction that changes scope,
  feasibility, or a goal follows the escalation process instead of being resolved silently.
- **Stay at the requirements level.** Technology choices, component designs, and data models
  belong to `/sdlc:architecture`; work breakdown and sizing belong to `/sdlc:spec`. Record a
  technology only when an input states it as a constraint, and cite that input.
- **Metrics that can be measured.** Prefer metrics the product can instrument; name the event or
  data source for each. Use `product_analytics` for baselines when available; otherwise write
  "unknown: measure before launch" and add measuring it to the first launch phase.
- **Handoff**: an approved PRD points to `/sdlc:architecture` with the PRD's path.
