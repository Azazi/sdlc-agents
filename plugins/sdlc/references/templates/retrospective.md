# Retrospective template

Fill every section or mark it `Not applicable: <reason>`. A small internal feature may need a page;
a new product at 90 days needs all of it. Build on the earlier artifacts instead of repeating
them: the launch plan's metrics, readiness scorecard, and predictions are the baseline this
document checks against, and the delivery log records what actually shipped.

Identifier scheme: launch metrics keep their `M` ids; readiness items keep their `R` ids; findings
are `F1`, `F2`; hypotheses are `H1`, `H2`; follow-up actions are `FA1`, `FA2`
(assumptions keep the assumption log's `A` ids).

The retrospective is blameless: it names systems, decisions, and conditions, never individuals as
causes. Customer feedback is summarized and anonymized; never copy personal data into it.

````markdown
---
sdlc:
  artifact: retrospective
  initiative: <slug>
  version: 1
  status: draft
  mode: <interactive | autonomous>
  inputs: []
  open_questions: <n>
  assumptions: <n>
  approved_by: null
  approved_at: null
---

# Retrospective: <initiative title> at <30 | 60 | 90> days

## Summary

<Two or three sentences: what launched, when, and how it did against its targets.>

**Outcome**: <met, partly met, missed, or inconclusive>, because <the evidence that decides it>.

**Recommendation**: <scale, iterate, pivot, or sunset>, because <reason>. The decision belongs to
<role>.

## Scope and data

- **Launch**: <date, audience, and stage reached, from the launch plan>
- **Window**: <dates measured, and why this window>
- **Sources**: <dashboards, queries, support and feedback channels, with access dates>
- **Data gaps**: <missing instrumentation, small samples, confounders such as seasonality or a
  concurrent change, and what each means for the conclusions>

## Metric outcomes

| Metric | Target | Actual | Result (hit, missed, inconclusive) | Source | Why, with evidence |
|---|---|---|---|---|---|

- **Guardrails**: <each guardrail, whether it was breached, and what happened next>

Every launch metric appears, including the inconvenient ones. A result is `inconclusive` when the
data cannot decide it; say what would.

## Qualitative signal

| Source (user feedback, support, sales, reviews) | Theme | Volume | Representative evidence, anonymized |
|---|---|---|---|

## Plan versus reality

| Launch plan item (M, R, risk, or stage) | What the plan expected | What happened | Lesson |
|---|---|---|---|

## Findings

| Id | Went well or did not | Area (product, technical, process, go-to-market) | Observation | Evidence | Contributing factors |
|---|---|---|---|---|---|

For each significant finding that did not go well, trace the contributing factors to a systemic
root cause (process, tooling, information, incentives), not to a person.

## What we would do differently

<Specific changes to how the team plans, builds, or launches, each tied to a finding.>

## Iteration plan

| Id | Problem, with finding or metric | Proposed change | Expected impact | Score | Success criteria and measurement |
|---|---|---|---|---|---|

- **Scoring method**: <RICE or ICE, with the inputs behind each score>
- **Sequence**: <which hypotheses to test first, how, and the build, test, learn cadence>

## Follow-up actions

| Id | Action | Type (fix, process, experiment, investigation) | From (F or H) | Owner | Due |
|---|---|---|---|---|---|

Keep the list short and prioritized; an action without an owner and a date is an open question.

## Next step

<The phase to run next, for example `/sdlc:discover` or `/sdlc:prd` for the next iteration, and
when the next retrospective is due.>
````

After these sections, add the closing sections required by the artifact contract: Assumption log,
Open questions, Escalations, Review summary, Change history.
