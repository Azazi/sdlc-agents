# Discovery brief template

Fill every section or mark it `Not applicable: <reason>`. Keep the brief decision-oriented: a reader
should know within the first screen whether to pursue the opportunity and why. Cite a source for
every factual claim; anything without a source is an assumption and goes in the assumption log.

```markdown
---
sdlc:
  artifact: discovery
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

# Discovery brief: <initiative title>

## Summary

<Two or three sentences: the problem, for whom, and why it matters now.>

**Recommendation**: <Pursue | Investigate further | Stop> because <the deciding reason>.
**Confidence**: <high | medium | low>, because <what the confidence rests on>.

## Problem

- **Statement**: <the problem in the user's terms, with no solution in it>
- **Who has it**: <specific segment, not "users">
- **How often and how badly**: <frequency, severity, cost of the problem today>
- **Evidence**: <what shows the problem is real, each item with a source; or "none yet">

## Users and jobs to be done

| Segment | Job to be done | Current alternative or workaround | Pain with the alternative |
|---|---|---|---|

## Why now

<What changed (market, technology, regulation, behavior) that makes this the right time. If
nothing changed, say so: that is a finding.>

## Opportunity size

- **Method**: <top-down, bottom-up, or comparable; explain the arithmetic>
- **Estimate**: <a range, never a single point, with each input sourced or logged as an assumption.
  When no input can be sourced, still give an order-of-magnitude range computed from logged
  assumptions and label it assumption-based; never leave the estimate empty>
- **What would make it bigger or smaller**: <the inputs the estimate is most sensitive to>

## Competitive landscape

| Alternative | Target segment | Pricing model | Distribution | Moat | Gap we could exploit |
|---|---|---|---|---|---|

Always include "do nothing" and the most common manual workaround as alternatives.

- **Whitespace**: <underserved needs the landscape leaves open>
- **Differentiation options**, ranked by defensibility then feasibility:
  1. <option>: <why defensible>, <why feasible>

## Critical unknowns

The three to five riskiest assumptions, ranked by impact if wrong times current uncertainty.
Classify each by risk type: value (will they want it), viability (does it work as a business),
feasibility (can it be built), usability (can they use it).

| # | Unknown | Risk type | Impact if wrong | Current confidence |
|---|---|---|---|---|

## Evidence plan

The minimum evidence that would validate or invalidate each critical unknown.

| Unknown # | Method | Signal that validates | Signal that kills | Cost and duration |
|---|---|---|---|---|

Methods include user interviews, desk research, data analysis, technical spikes, prototypes,
fake-door tests, and concierge pilots. Prefer the cheapest method that can produce a kill signal.

## Risks

| Risk | Category | Likelihood | Impact | Mitigation or test |
|---|---|---|---|---|

Categories: market timing, regulatory or legal, privacy or ethics, technical feasibility,
competitive response, dependency on a third party.

## Build, buy, or partner

<Only when the opportunity depends on a capability that could be bought or partnered for;
otherwise `Not applicable: <reason>`.>

| Option | Strategic fit and control | Time to value | 3-year total cost | Risk profile | Reversibility in 18 months |
|---|---|---|---|---|---|

**Recommendation**: <option> because <reason>. **Would change if**: <condition>.

## Next step

<Pursue: run `/sdlc:prd` with this brief as input once approved. Investigate further: run the
evidence plan, starting with unknown #1. Stop: what would have to change to revisit.>
```

After these sections, add the closing sections required by the artifact contract: Assumption log,
Open questions, Escalations, Review summary, Change history.
