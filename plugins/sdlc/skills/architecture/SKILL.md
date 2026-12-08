---
name: architecture
description: Turn an approved PRD or a set of requirements into an architecture document (drivers, components, critical journeys with failure paths, interfaces, data, technology choices, security, observability, capacity, cost, requirement coverage, and a phased transition plan when it replaces or moves an existing system) plus one ADR per significant decision. Use it for migrations and modernization too.
argument-hint: "<PRD, requirements, file, URL, or issue> [--autonomous] [--depth quick|standard|deep] [--initiative <slug>]"
disable-model-invocation: true
---

# sdlc architecture

Decide the structure of the solution: the fewest, simplest parts that meet the ranked quality
attributes, with every significant decision recorded so it can be revisited deliberately.

## Locate the plugin's references

All paths below are under `${CLAUDE_PLUGIN_ROOT}/references/`. If that variable did not resolve,
find the directory by searching for `references/process/phase-loop.md` under the installed plugin.

## Phase parameters

Run [the phase loop](${CLAUDE_PLUGIN_ROOT}/references/process/phase-loop.md) with:

- **ARTIFACT**: `architecture`, number `03`
- **TEMPLATE**: `${CLAUDE_PLUGIN_ROOT}/references/templates/architecture.md`, plus
  `${CLAUDE_PLUGIN_ROOT}/references/templates/adr.md` for each decision record
- **RUBRIC**: `${CLAUDE_PLUGIN_ROOT}/references/rubrics/architecture.md`
- **CAPABILITIES**: required none. Optional: `vcs_host`, `code_intelligence`, `api_design`,
  `cloud_provider`, `container_orchestration`, `infrastructure_as_code`, `database`,
  `observability`, `documentation_lookup`, `web_research`, `doc_store`, `whiteboard`. Use them
  read-only to learn what exists; sensitive capabilities follow the environment rules in
  capability discovery.
- **REQUIRED_FACTS**:
  1. the requirements in scope, with ids (from the PRD when one exists);
  2. the quality attributes, ranked, with measurable targets;
  3. the load profile: users, peak and average throughput, data volume and growth;
  4. integration points: systems this must connect to, and their contracts;
  5. constraints: platform or provider, existing infrastructure, regulation, data residency;
  6. the team: size, skills, and operational maturity;
  7. the budget envelope for running the system;
  8. greenfield or brownfield, and where the existing code and decisions live.
  9. whether this replaces, re-platforms, or moves an existing system, and the constraints on the
     move: downtime, data integrity, regulation, deadlines.

## Phase guidance

- **Start from the PRD.** When no input is given, or the input names an initiative, look for
  `docs/sdlc/<initiative>/02-prd.md` (or the configured path) and use it as the primary input.
  Reference its requirement ids throughout; do not restate or reinterpret requirements. Without a
  PRD, say that the design rests on unreviewed requirements and log them as assumptions.
- **Read what exists first.** In a brownfield project, the working copy is the strongest evidence:
  read the code layout, dependency manifests, configuration, deployment files, and existing ADRs
  before proposing anything. Follow the patterns found; a deviation needs its own ADR.
- **First question batch** (interactive): the ranked quality attributes, the load profile, the
  team, and hard platform constraints. **Second batch**, only if still unknown: integration
  contracts, budget, data residency, existing decisions.
- **Proportionate by default.** Start from a single deployable with clear internal module
  boundaries. Add a service boundary, message broker, cache, or new data store only when a driver
  requires it, and say which one. Name the patterns used and why.
- **Show the arithmetic.** Size from the load profile: requests per second at peak, storage after
  the PRD's horizon, the first bottleneck. Estimate run cost to an order of magnitude.
- **Unmeetable requirements are a finding.** If the drivers conflict (for example the availability
  target exceeds what the budget and team can operate), mark the affected requirements `Not met`
  in Requirement coverage, lay out the trade-off options, and follow the escalation process. Never
  claim a target the design cannot reach.
- **Plan the transition.** When the design replaces or moves an existing system, fill the
  Transition plan: choose the strategy against its alternatives (with an ADR), keep every phase
  reversible until its exit criteria are met, validate data before each cutover, and plan the old
  system's retirement. For a move without redesign, such as a lift-and-shift, keep the design
  sections short by pointing to Current state, and put the substance in the target
  infrastructure, cost, and the transition plan. Drivers such as a contract end date stand in for
  missing product requirements.
- **Write the ADRs.** One per significant decision, numbered after the highest existing ADR in the
  project's ADR directory (default `docs/adr/`), status `Proposed`. Match the project's existing
  ADR format if it has one. Never edit an accepted ADR except to mark it superseded.
- **Stay at the architecture altitude.** Field-level schemas, the machine-readable API contract,
  class design, and the work breakdown belong to `/sdlc:spec`.
- **Handoff**: an approved document points to `/sdlc:spec` with its path; approval accepts its
  `Proposed` ADRs unless the approver excludes one.
