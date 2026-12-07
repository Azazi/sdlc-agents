# Launch plan template

Fill every section or mark it `Not applicable: <reason>`. An internal feature may need only the
readiness, rollout, and communication sections; a new product needs all of them. Build on the
earlier artifacts instead of repeating them: cite discovery for the market, the PRD for personas,
goals, and metrics, the specification for rollout and rollback, and the delivery log for what
shipped.

Identifier scheme: readiness items `R1`, `R2`; launch metrics reuse the PRD's `M` ids and add new
ones only for go-to-market measures. Readiness severity uses the review panel scale; any open
`CRITICAL` or `HIGH` item blocks launch.

````markdown
---
sdlc:
  artifact: launch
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

# Launch plan: <initiative title>

## Summary

<Two or three sentences: what launches, to whom, when, and the readiness verdict.>

**Recommendation**: <launch, launch with conditions, or hold>, because <reason>. The decision
belongs to <role>.

## Scope of the launch

- **What launches**: <capabilities, with PRD ids, and the delivery state of each>
- **Audience**: <who gets it in each stage, from the PRD's launch phases>
- **Not launching**: <deferred requirements, and why>

## Customer and positioning

- **Ideal customer profile**: <segment, size, role, pain, with sources>
- **Positioning statement**: For <customer> who <need>, <product> is a <category> that <key
  benefit>. Unlike <primary alternative>, it <differentiator>.
- **Messaging hierarchy**: <one headline message, three supporting messages, each with proof>

## Channels and sales motion

| Channel | Bet | Why this channel for this customer | Cost | Leading indicator |
|---|---|---|---|---|

- **Sales motion**: <self-serve, sales-assisted, enterprise, partner>, because <reason>

## Pricing and packaging

| Option | Packaging | Price or range, with method | Trade-off |
|---|---|---|---|

Never state a price as fact without a source; give a range and the method behind it.

## Launch sequence

| Stage | Date or trigger | Audience and exposure | Entry criteria | Exit criteria |
|---|---|---|---|---|

## Metrics

| Metric | Stage (acquisition, activation, retention, revenue) | Baseline | Target at 30, 60, 90 days | Source and dashboard |
|---|---|---|---|---|

- **Guardrails**: <metrics that trigger a pause or rollback, with thresholds>

## Readiness scorecard

| Item | Dimension | Status (ready, at risk, not ready) | Severity if not ready | Owner | Due | Evidence |
|---|---|---|---|---|---|---|

Dimensions: product (acceptance criteria met, known issues triaged); engineering (operational
readiness, on-call); go-to-market (messaging approved, sales and support enabled, documentation
published); legal and compliance (terms, privacy, regulatory sign-off); data (instrumentation
validated, dashboards live); rollback (criteria and procedure documented and rehearsed).

An item is `ready` only with evidence. Sign-offs the agent cannot verify are `at risk` with the
owner named, never assumed.

## Rollback

- **Criteria**: <guardrail breaches or incidents that trigger rollback>
- **Procedure**: <from the specification's rollout plan, with who decides>
- **Last rehearsed**: <date, or "not rehearsed", which is a readiness item>

## Communications

| Audience | Purpose | Channel | Owner | Send when | Draft |
|---|---|---|---|---|---|

Each draft follows: headline, context, what happened, results with data, what is next, the ask.
Drafts are never sent by the agent.

## Risks

| Risk | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|

## Next step

<What must happen before launch, and the retrospective to run after it.>
````

After these sections, add the closing sections required by the artifact contract: Assumption log,
Open questions, Escalations, Review summary, Change history.
