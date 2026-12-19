# Discovery brief template

Fill every section that applies to the initiative type, or mark it `Not applicable: <reason>`.
Keep the brief decision-oriented: a reader should know within the first screen whether to pursue
the initiative and why. Cite a source for every factual claim; anything without a source is an
assumption and goes in the assumption log.

## Initiative type

Record one type in the frontmatter and fit the sections to it.

- `opportunity`: a new product, feature, or bet whose worth is still to be judged. Every section
  applies; this is the default when the type is unclear.
- `internal`: an improvement for the owner's own organization, such as tooling, process, or a
  platform, whose worth is still to be judged. Omit Opportunity size and Competitive landscape; the
  Problem section carries the cost of the problem today.
- `decided`: the owner has already decided to do the work, and the brief prepares it rather than
  judging it, for example setting up a requirements effort or documenting an existing system.
  Omit Opportunity size, Competitive landscape, and Build, buy, or partner. Include the Decision
  register. Do not argue worth doing again; if evidence suggests the decision is wrong, raise one
  escalation that says so.

For `internal` and `decided`, include Options compared only when the owner must choose among
options, and Build, buy, or partner (for `internal`) only when a capability could be bought.
Leave an omitted section out entirely, and list the omitted sections in one line under the
Summary instead of marking each one not applicable.

```markdown
---
sdlc:
  artifact: discovery
  initiative: <slug>
  initiative_type: <opportunity | internal | decided>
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

**Recommendation**: <Pursue | Investigate further | Stop> because <the deciding reason>. When the
brief compares options, name the recommended option, or say that none is pre-selected and which
evidence would separate them.
**Confidence**: <high | medium | low>, because <what the confidence rests on>.
**Sections omitted for this initiative type**: <list, or "none">.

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

<`opportunity` only.>

- **Method**: <top-down, bottom-up, or comparable; explain the arithmetic>
- **Estimate**: <a range, never a single point, with each input sourced or logged as an assumption.
  When no input can be sourced, still give an order-of-magnitude range computed from logged
  assumptions and label it assumption-based; never leave the estimate empty>
- **What would make it bigger or smaller**: <the inputs the estimate is most sensitive to>

## Competitive landscape

<`opportunity` only.>

| Alternative | Target segment | Pricing model | Distribution | Moat | Gap we could exploit |
|---|---|---|---|---|---|

Always include "do nothing" and the most common manual workaround as alternatives.

- **Whitespace**: <underserved needs the landscape leaves open>
- **Differentiation options**, ranked by defensibility then feasibility:
  1. <option>: <why defensible>, <why feasible>

## Options compared

<Only when the decision is to choose among several options (directions, products, or bets) rather
than to judge one opportunity; otherwise `Not applicable: <reason>`. Include "do nothing" as an
option.>

Scores run from 0 (none) to 3 (high) against each success measure the decision owner named.
Score every option on the same basis before drawing any ranking.

- **Scoring basis**: a score reflects capability that is demonstrated for the owner's use, in
  documentation, source, public use, or a test. Capability that is planned, unbuilt, or not shown
  for this use scores at most 2. A documented limit that blocks part of a measure lowers the score
  by 1. <any further basis, stated once and applied to every option>
- **Score levels**: <for each success measure, one line saying what 0, 1, 2, and 3 mean>
- **Effort scale**: <how time maps to a score for effort to first value and for ongoing upkeep,
  for example hours or weeks per level, and which point of an estimated range is used>
- **Rule**: <how scores combine, for example a weighted sum>

| Option | <success measure 1> | <success measure 2> | Effort to first value | Ongoing upkeep | Main dependency |
|---|---|---|---|---|---|

- **Ranking**: <the order under the owner's weighting, with the arithmetic. When the owner has not
  confirmed a weighting, give the order under at least two plausible weightings and escalate the
  choice. Say when a tie or a gap comes from the score cap rather than from evidence>
- **What would change the order**: <the critical unknowns that would move an option up or down>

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
otherwise `Not applicable: <reason>`. Omitted for `decided`.>

| Option | Strategic fit and control | Time to value | 3-year total cost | Risk profile | Reversibility in 18 months |
|---|---|---|---|---|---|

**Recommendation**: <option> because <reason>. **Would change if**: <condition>.

## Existing system map

<Optional, for any type: include when the initiative changes, replaces, or documents an existing
system. Map what exists so the next phase knows what is covered and where the facts live.>

| Area | What it does today | Source of truth | Coverage (documented, partly, undocumented) | Owner |
|---|---|---|---|---|

## Decision register

<Required for `decided`; optional otherwise. Record decisions the owner has already made, so later
phases treat them as given rather than as premature solutions, and the decisions still pending.>

| # | Decision | Status (made, pending) | Made or owned by | Date made or needed by | Rationale or what it unblocks |
|---|---|---|---|---|---|

Order pending decisions by the date they are needed. A pending decision without an owner or a date
is an open question.

## Hand-off contract for the next phase

<Optional, for any type: include when the next phase needs agreed ground rules, for example the
format of its outputs, what each status means, and which sources win when they disagree.>

- **Output format**: <what the next phase produces and where>
- **Status definitions**: <each status and what it means>
- **Source authority**: <sources ranked from most to least authoritative, and how conflicts are
  settled>

## Next step

<Pursue: run `/sdlc:prd` with this brief as input once approved; for `decided`, this is the usual
recommendation. Investigate further: run the
evidence plan, starting with unknown #1. Stop: what would have to change to revisit.>
```

After these sections, add the closing sections required by the artifact contract: Assumption log,
Open questions, Escalations, Review summary, Change history.
