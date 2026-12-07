---
name: spec
description: Turn an approved architecture (or, for a small change, a PRD or a change request) into a technical specification an engineer can implement without further design decisions, with machine-readable contracts, safe data changes, tests mapped to requirements, a work breakdown, and an atomic commit and pull request plan.
argument-hint: "<architecture, PRD, change request, file, URL, or issue> [--autonomous] [--depth quick|standard|deep] [--initiative <slug>]"
disable-model-invocation: true
---

# sdlc spec

Turn the agreed design into an implementation plan precise enough that writing the code is the
only work left.

## Locate the plugin's references

All paths below are under `${CLAUDE_PLUGIN_ROOT}/references/`. If that variable did not resolve,
find the directory by searching for `references/process/phase-loop.md` under the installed plugin.

## Phase parameters

Run [the phase loop](${CLAUDE_PLUGIN_ROOT}/references/process/phase-loop.md) with:

- **ARTIFACT**: `spec`, number `04`
- **TEMPLATE**: `${CLAUDE_PLUGIN_ROOT}/references/templates/spec.md`
- **RUBRIC**: `${CLAUDE_PLUGIN_ROOT}/references/rubrics/spec.md`
- **CAPABILITIES**: required none. Optional: `vcs_host`, `code_intelligence`, `issue_tracker`,
  `ci`, `api_design`, `database`, `experimentation_flags`, `observability`, `test_automation`,
  `documentation_lookup`. Use them read-only; `database` and other sensitive capabilities follow
  the environment rules in capability discovery.
- **REQUIRED_FACTS**:
  1. the requirements in scope, with ids, and the architecture document and ADRs to follow;
  2. the codebase: repository layout, languages, frameworks, conventions, and test setup;
  3. the delivery scope: the whole PRD or a named launch phase;
  4. the team: size, skill mix, and iteration length;
  5. consumers of changed interfaces and their compatibility constraints;
  6. existing data: schemas, volumes, and allowed migration windows;
  7. rollout constraints: environments, feature flag support, deployment process;
  8. the team's definition of done: review, coverage, documentation.

## Phase guidance

- **Start from the architecture.** When no input is given, or the input names an initiative, load
  `docs/sdlc/<initiative>/03-architecture.md`, its ADRs, and the PRD it cites. Follow them; a
  necessary deviation is a finding: record it as a new ADR with status `Proposed` and escalate if
  it changes an accepted decision or a requirement. An instruction that contradicts an accepted
  ADR is always an escalation: record it in the Escalations section with the ADR number, the
  instruction, and what you did (kept the ADR, or proposed a superseding one).
- **Small changes may skip architecture.** For a change that adds no component, store, or external
  dependency, a PRD or a plain change request is enough: say so in the Scope section, record the
  design decisions here, and keep the plan proportionate (often one pull request). Keep the
  document short too: one line for each section that does not apply, no restating of upstream
  documents, and tables only where they carry information. Aim for under 1,500 words in total; a
  change this size needs one decision, one contract, its tests, and its commits, not a full
  specification.
- **Read the code before planning it.** Every file named is either an existing path you have read
  or explicitly marked new. Follow the patterns found for structure, naming, errors, tests, and
  configuration. Read-only commands (listing files, reading configuration, listing tests) are
  fine; do not run anything that changes state.
- **First question batch** (interactive): the delivery scope, team and iteration length, rollout
  constraints, and the definition of done. **Second batch**, only if still unknown: interface
  consumers, data volumes and migration windows, existing test setup.
- **Contracts in the project's format.** Use the schema format the codebase already uses; if it
  has none, prefer OpenAPI for HTTP and JSON Schema for events.
- **Plan commits like the engineering standards require.** Conventional Commits, one concern per
  commit, build and tests green after each, refactoring separate from behavior, tests with the
  code. Estimate changed lines per pull request and keep each under 400.
- **Sizes, not dates.** Size tasks and name the critical path; give a calendar estimate only when
  team capacity is known, and show the arithmetic.
- **Publishing the plan.** After approval, if an `issue_tracker` capability is recorded, offer to
  create the tasks there. Show exactly what would be created first; create nothing without
  explicit approval.
- **Handoff**: an approved specification points to `/sdlc:ship` with its path.
