# Technical specification template

Fill every section or mark it `Not applicable: <reason>`. The specification drives implementation
directly: an engineer who was not in the conversation must be able to build it without making a
design decision. Architectural decisions come from the architecture document and its ADRs; this
document refines them to the level of files, schemas, and commits, and never contradicts them
silently.

Identifier scheme, continuing the PRD's: tasks `T1`, `T2`; commits `C1`, `C2`; pull requests
`PR1`, `PR2`. Requirement ids (`FR`, `NFR`) and ADR numbers are cited, never renumbered.

````markdown
---
sdlc:
  artifact: spec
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

# Technical specification: <initiative title>

## Summary

<Two or three sentences: what will be built in this delivery, and the overall shape of the
change.>

**Decision requested**: <what approving this document commits the team to>.

## Scope

- **Requirements delivered**: <PRD ids in this delivery>
- **Requirements deferred**: <PRD ids not in this delivery, with the reason>
- **Architecture followed**: <architecture document path and the ADRs this implements>
- **Out of scope**: <explicit exclusions>

## Design decisions

Implementation-level decisions only; anything architectural cites its ADR or becomes a new one.

### <Decision>

- **Choice**: <what, and why>
- **Alternatives rejected**: <alternative: reason>
- **Trade-off accepted**: <what is given up>

## Components and changes

| Component or module | Change | Files (existing or new) | Responsibility after the change |
|---|---|---|---|

## Interface contracts

<For each interface added or changed: the machine-readable contract (OpenAPI, Protobuf, GraphQL
SDL, JSON Schema, or a typed signature), either inline or as a file path. Field-level types,
required fields, validation rules, error responses, idempotency, pagination, and versioning.>

<For each screen added or changed: its states (empty, loading, error, success), the label of
every control, keyboard access and focus order, and how errors and state changes are announced
to assistive technology. Follow the project's design system and accessibility standard if it has
one; otherwise target WCAG 2.2 AA.>

## Data model changes

<Schema changes with types, constraints, and indexes; each index justified by a named access
pattern. Migrations written as expand, migrate, contract, with backfill and the point at which
rollback stops being possible.>

## Dependency changes

| Dependency | Change (add, upgrade, remove) | From version | To version | Breaking changes and code affected | Purpose | License, maintenance, and security status |
|---|---|---|---|---|---|---|

<For an upgrade, read the release notes or changelog for every version between the two; list each
breaking change that affects this codebase with the files it touches, and give each one a task.
Write `none` for the from version of an addition and the to version of a removal.>

## Error handling and failure modes

| Failure | Detection | Behavior | User-visible result | Retry and idempotency |
|---|---|---|---|---|

## Security

| Threat or abuse case | Control in this change | Where enforced | Test |
|---|---|---|---|

- **Authorization rules**: <who may perform each operation, and how ownership is checked>
- **Input validation**: <per entry point>
- **Secrets**: <what is needed, where it comes from>
- **Personal data**: <fields, classification, protection, retention>

## Observability

- **Logs**: <events, with the structured fields each carries; never personal data>
- **Metrics**: <names, types, labels; rate, errors, and duration per boundary>
- **Traces**: <spans added and context propagation>
- **Alerts**: <SLO burn-rate alerts with runbook links>

## Test strategy

| Requirement | Level (unit, integration, contract, end to end) | Cases, including failure cases | Task |
|---|---|---|---|

Every PRD acceptance scenario in scope maps to at least one automated test.
When a user interface changes, include automated accessibility checks for each new or changed
screen and the manual keyboard and screen reader cases that automation cannot cover.

## Rollout and migration

| Step | Action | Feature flag or switch | Verification | Rollback |
|---|---|---|---|---|

## Operational readiness

- **Deployment sequence**: <order across services, migrations, and flags>
- **Runbooks**: <added or updated>
- **Ownership**: <on-call owner after release>

## Work breakdown

| Task | Description | Definition of done | Depends on | Size and why | Skill level |
|---|---|---|---|---|---|

Sizes: S (under a day), M (one to three days), L (three to five days). Split anything larger.

- **Critical path**: <task ids>
- **Milestones**: <milestone: tasks, and the value delivered>

## Commit and pull request plan

Ordered atomic commits in Conventional Commits form. The build and tests pass after every commit;
refactoring commits are separate from behavior changes; tests ship with or immediately after the
code they cover.

| Commit | Message | Files | Complete and testable at this point | Task |
|---|---|---|---|---|
| C1 | `<type>(<scope>): <description>` | <files> | <what works> | T1 |

| Pull request | Commits | Estimated lines changed | Rationale | Rollback if it fails in production |
|---|---|---|---|---|

Each pull request stays under 400 changed lines unless its rationale says why not.

## Traceability

| Requirement | Components | Tests | Tasks |
|---|---|---|---|

## Risks

| Risk | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|

## Pre-implementation checklist

- [ ] Every open question that blocks a task is resolved or accepted as a documented risk.
- [ ] Owners of changed interfaces have been told.
- [ ] Schema migrations have been reviewed.
- [ ] Feature flags exist where the rollout plan needs them.

## Next step

<Run `/sdlc:ship` with this specification once approved, or what must be resolved first.>
````

After these sections, add the closing sections required by the artifact contract: Assumption log,
Open questions, Escalations, Review summary, Change history.
