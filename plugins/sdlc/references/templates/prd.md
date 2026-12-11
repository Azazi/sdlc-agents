# PRD template

Fill every section or mark it `Not applicable: <reason>`. The PRD is the primary input to the
architecture and specification phases, so every requirement must be unambiguous, testable, and
traceable to a goal. Describe what the product must do and how well, never how it is built,
unless a technology is a genuine constraint.

Identifier scheme, used for traceability across phases: goals `G1`, `G2`; functional requirements
`FR1`, `FR2`; non-functional requirements `NFR1`, `NFR2`; metrics `M1`, `M2`. Identifiers are
never reused or renumbered across versions; a removed requirement is marked `Removed in v<n>`.

````markdown
---
sdlc:
  artifact: prd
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

# PRD: <initiative title>

## Summary

<Two or three sentences: what is being built, for whom, and the outcome it must produce.>

**Decision requested**: <what approving this PRD commits the reader to, for example "staff the
first release described in Launch phases">.

## Problem and opportunity

<The problem in the users' terms and why solving it matters to the business. Cite the discovery
brief when one exists; otherwise cite sources or reference assumption-log entries.>

## Goals and non-goals

| # | Goal (an outcome, not an output) | Measured by |
|---|---|---|
| G1 | <outcome> | M1 |

**Non-goals**: <what this initiative deliberately will not do, each with a one-line reason. Carry
over every out-of-scope item from the inputs.>

## Personas and jobs to be done

| Persona | Job to be done | Key journey in this release |
|---|---|---|

## Functional requirements

Group by capability area. Each requirement is an observable behavior, starts with an actor, uses
"must" for mandatory behavior, and has acceptance criteria a tester could run without asking a
question.

When items move through a lifecycle (for example an order, a request, or a job), first list the
states and the allowed transitions between them, and say which record users and other systems
treat as the truth for an item's state. State this as a requirement, not as a storage design.

### <Capability area>

#### FR1: <short name>

- **Requirement**: <actor> must <observable behavior>.
- **Priority**: <Must | Should | Could>
- **Traces to**: <G1>
- **Acceptance criteria**:

  ```gherkin
  Scenario: <happy path>
    Given <precondition>
    When <action>
    Then <observable outcome>

  Scenario: <edge or failure case>
    Given <precondition>
    When <action>
    Then <observable outcome>
  ```

## Non-functional requirements

Every requirement has a measurable threshold and a verification method. Cover each category or
mark it `Not applicable: <reason>`: performance, scalability, availability and recovery, security,
privacy and data protection, compliance, accessibility, usability, localization, supportability,
testability (how scenarios that depend on time, faults, or nondeterministic behavior such as model
output are made repeatable).

| # | Category | Requirement with threshold | Verification method | Traces to |
|---|---|---|---|---|
| NFR1 | <category> | <for example "p95 page load under 2 s on a mid-range phone over 4G"> | <load test, audit, ...> | G1 |

### Data inventory

<When the product stores or processes data; otherwise `Not applicable: <reason>`.>

| Data | Classification (for example public, internal, personal, sensitive) | Retention and deletion | Where it may be stored or processed |
|---|---|---|---|

## Constraints

| Constraint | Type | Source |
|---|---|---|

Types: technical, regulatory, budget, timeline, organizational. Assumptions are not constraints;
they belong in the assumption log.

## Success metrics and instrumentation

| # | Metric | Baseline | Target and timeframe | Data source or event to instrument | Owner |
|---|---|---|---|---|---|
| M1 | <metric> | <current value or "unknown: measure before launch"> | <target by when> | <event or source> | <role> |

**Guardrail metrics**: <metrics that must not get worse, with thresholds>.

## Launch phases and milestones

| Phase | Scope (requirement ids) | Audience and rollout | Exit criteria |
|---|---|---|---|

The first phase is the smallest release that can produce a signal on G1. When a phase ends in a go
or no-go decision, its exit criteria state the decision rule, fixed before the phase starts.

## Dependencies

| Dependency | Type | Owner | Needed by | Status |
|---|---|---|---|---|

Types: team, system, data, vendor, legal or policy.

## Traceability

| Goal | Requirements | Metrics |
|---|---|---|

Every functional requirement appears under at least one goal; every goal has at least one metric.

## Carried from the discovery brief

<When a discovery brief is an input; otherwise `Not applicable: <reason>`.> Every risk mitigation,
kill signal or stop rule, and condition or constraint in the brief, and what this PRD does with
it. Non-goals are carried in Goals and non-goals and need not be repeated here.

| Brief item | Kind (mitigation, kill signal, condition) | Disposition (kept, changed, dropped) | Where in this PRD or why |
|---|---|---|---|

A kept item names the requirement, metric, or phase that carries it. A changed or dropped item
gives the reason; a drop that changes the outcome the brief approved is also an escalation.

## Requirements quality flags

Requirements from the inputs that were ambiguous, contradictory, or untestable, and what was done.

| Input statement | Problem | Resolution |
|---|---|---|

## Decision log

| Date | Decision | Alternatives considered | Rationale | Decided by |
|---|---|---|---|---|

## Next step

<Run `/sdlc:architecture` with this PRD as input once approved, or what must be resolved first.>
````

After these sections, add the closing sections required by the artifact contract: Assumption log,
Open questions, Escalations, Review summary, Change history.
