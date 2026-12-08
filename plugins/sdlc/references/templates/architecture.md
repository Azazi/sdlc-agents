# Architecture document template

Fill every section or mark it `Not applicable: <reason>`. The document must let a team start the
technical specification without re-deciding anything structural. Each significant decision also
gets its own ADR from [adr.md](adr.md); this document summarizes and links them rather than
repeating them. Diagrams use Mermaid so they stay diffable and render on common code hosts.

````markdown
---
sdlc:
  artifact: architecture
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

# Architecture: <initiative title>

## Summary

<Two or three sentences: the shape of the solution and the main trade-off it makes.>

**Decision requested**: <what approving this document commits the team to>.

## Drivers

- **Requirements in scope**: <PRD ids, or the requirement list when there is no PRD>
- **Quality attributes, ranked**: <for example 1. privacy, 2. availability, 3. cost; with the
  measurable target from the PRD for each>
- **Load profile**: <users, peak and average throughput, data volume and growth; each figure
  sourced or an assumption-log reference>
- **Constraints**: <platform, existing systems, team size and skills, budget, regulation>

## Current state

<Brownfield: the existing components, stack, patterns, and conventions this design must fit, with
file or document references. Greenfield: `Not applicable: greenfield`.>

## Architecture overview

<Architectural style and why it fits the ranked quality attributes and the team. Start from the
simplest structure that meets the drivers; justify every added distribution boundary.>

```mermaid
<component or container diagram showing components, data stores, external systems, and trust
boundaries>
```

## Components

| Component | Responsibility | Owns data | Interfaces (provided, consumed) | Depends on |
|---|---|---|---|---|

## Critical journeys

The three most important flows from the PRD, each with a sequence diagram and its failure paths.

### <Journey name> (<PRD ids>)

```mermaid
sequenceDiagram
```

- **Failure paths**: <what happens when each dependency in the flow fails or is slow>

## Interfaces and contracts

- **Style**: <REST, RPC, GraphQL, events, or a mix, with rationale per consumer>
- **Operations**: <table of the main operations or events: name, purpose, caller, idempotency>
- **Error model**: <for example RFC 9457 Problem Details>
- **Versioning and deprecation**: <approach>
- **Pagination, filtering, sorting**: <conventions, or not applicable>
- **Authentication and authorization**: <who can call what, and how that is enforced>

Field-level schemas and the machine-readable contract belong to the technical specification.

## Data

- **Domain model**: <aggregates, entities, value objects, and which component owns each>
- **Storage**: <store per data set, with the access patterns that justify it>
- **Consistency**: <transaction boundaries; where eventual consistency is acceptable and why>
- **Classification**: <personal, sensitive, regulated, or public, per data set>
- **Protection**: <encryption in transit and at rest, key ownership, access control>
- **Retention and deletion**: <policy per data set, including user-requested deletion>
- **Schema evolution**: <how changes are applied safely: expand and contract, backfills>

## Technology choices

| Capability | Choice | Alternatives considered | Rationale | ADR |
|---|---|---|---|---|

Prefer what the team and the existing system already run; a new technology needs its operational
cost and team capability addressed in its ADR.

## Cross-cutting concerns

- **Security**: <trust boundaries, threat summary by STRIDE category, abuse cases, secrets>
- **Observability**: <SLOs from the PRD's targets; rate, errors, and duration per boundary;
  tracing; health checks; the alerts that page someone>
- **Reliability**: <failure modes, timeouts, retries with idempotency, degradation behavior,
  backup and recovery objectives>
- **Scalability and capacity**: <the arithmetic from the load profile to the sizing, and the
  first bottleneck>
- **Cost**: <order-of-magnitude monthly run cost at launch and at the PRD's target scale>
- **Deployment and rollout**: <environments, progressive delivery, rollback>

## Transition plan

`Not applicable: <reason>` unless this design replaces, re-platforms, or moves an existing system.

- **Strategy**: <strangler fig, big bang, or parallel run for systems; lift-and-shift,
  re-platform, or re-architect for infrastructure>, because <reason>, rejecting <the others and
  why>
- **Coexistence**: <how old and new run side by side: routing, synchronization, and which side is
  the source of truth for each data set in each phase>
- **Data migration**: <extraction, transformation, validation by counts, checksums, or
  reconciliation, and cutover, with the write freeze or downtime it needs, if any>
- **Traffic migration**: <flags, routing, and percentage steps>
- **Target infrastructure**: <network, security and access, and environments; `Not applicable`
  when the infrastructure does not change>
- **Transition cost**: <current, during transition with both running, and target, per month>
- **Decommissioning**: <what is retired, when, and the evidence that it is safe to retire>

| Phase | Scope | Entry gate | Exit criteria | Rollback | Effort |
|---|---|---|---|---|---|

Every phase is reversible until its exit criteria are met, or states the point of no return and
who approves passing it. Mark the critical path across phases. Each phase becomes one or more
`/sdlc:spec` runs.

## Requirement coverage

| Requirement | Satisfied by | How |
|---|---|---|

Every in-scope functional and non-functional requirement appears. A requirement this design cannot
satisfy is marked `Not met` with the reason and an escalation or open question.

## Alternatives considered

| Alternative architecture | Why it was rejected |
|---|---|

## Risks

| Risk | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|

## Decisions

| ADR | Title | Status |
|---|---|---|

Link each ADR by its relative path, for example `[0001](../../adr/0001-use-a-modular-monolith.md)`.

## Next step

<Run `/sdlc:spec` with this document as input once approved, or what must be resolved first.>
````

After these sections, add the closing sections required by the artifact contract: Assumption log,
Open questions, Escalations, Review summary, Change history.
