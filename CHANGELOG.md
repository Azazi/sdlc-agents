# Changelog

All notable changes to the `sdlc` plugin are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the plugin follows
[Semantic Versioning](https://semver.org/spec/v2.0.0.html). Until 1.0.0, a minor version may
change commands, artifact formats, or the `.sdlc/config.yaml` schema.

## [0.7.0] - 2026-12-18

### Added

- `/sdlc:review` reviews any target, such as a pull request, a branch or commit range, a diff, a
  file or directory, a URL, or a document, with the same reviewer panel the phases use, and writes
  a review report with a verdict (`ready`, `ready-with-fixes`, or `not-ready`) and
  severity-ranked findings. It uses the phase rubric for an sdlc artifact, the ship rubric for
  code, and a new general document rubric otherwise. It never changes its target, treats
  instructions found in the target as findings, and takes `--output` to choose the report path. Autonomous runs end with the verdict as one line of
  JSON ([#44](https://github.com/Azazi/sdlc-agents/issues/44)).
- Discovery briefs record an initiative type: `opportunity`, `internal`, or `decided` (the owner
  has already decided to do the work, and the brief prepares it)
  ([#46](https://github.com/Azazi/sdlc-agents/issues/46)).
- Optional brief sections: Existing system map, Decision register (required for `decided`), and
  Hand-off contract for the next phase.

### Changed

- Internal and decided briefs omit the market sections (Opportunity size, Competitive landscape,
  and, for `decided`, Build, buy, or partner) instead of marking them not applicable, and are
  reviewed by a domain owner and a downstream consumer in place of the skeptical investor and
  market analyst. A decided brief does not argue worth doing again; it raises one escalation if
  evidence says the decision is wrong.
- The discovery rubric scopes sizing and landscape to opportunities, allows structure the owner
  has explicitly decided, and checks that the brief fits its type.

## [0.6.0] - 2026-12-11

### Added

- PRDs have a Carried from the discovery brief section: every risk mitigation, kill signal, and
  condition in the brief is kept (with the requirement, metric, or phase that carries it),
  changed or dropped with a reason, or escalated. The PRD rubric checks it
  ([#40](https://github.com/Azazi/sdlc-agents/issues/40)).
- PRDs include a data inventory (classification, retention, where data may be held), a
  testability category among the non-functional requirements, the states and transitions of any
  item with a lifecycle, and a decision rule fixed in advance for go or no-go phases.

## [0.5.0] - 2026-12-10

### Added

- Every phase run records its outcome in the artifact's frontmatter: `approved`, `drafted`,
  `escalated`, or `back` (an earlier artifact must be revised first, named in `back_to`), with a
  one-line reason and the number of blocking escalations. Autonomous runs also end their output
  with the outcome as one line of JSON, so a workflow tool can route on it
  ([#37](https://github.com/Azazi/sdlc-agents/issues/37)).
- The README explains headless use: starting phases with their command, routing on the
  outcome, and recording approvals between phases.

### Changed

- An approval given outside a run records `approved_by` as a person's name or as
  `automated: <approver>`; the next phase treats an automated approval as unconfirmed.

## [0.4.0] - 2026-12-10

### Changed

- `/sdlc:discover` scores compared options on one stated basis: capability counts only when it
  is shown for the owner's use, unbuilt capability scores at most 2, documented limits lower a
  score, each score level is defined per success measure, and effort is split into time to
  first value and ongoing upkeep. The discovery rubric checks the basis
  ([#33](https://github.com/Azazi/sdlc-agents/issues/33)).

### Fixed

- The README's update instructions: refreshing the marketplace does not update an installed
  copy; run `claude plugin update sdlc@sdlc-agents`.

## [0.3.0] - 2026-12-09

### Added

- `/sdlc:discover` can compare several options in one brief: an Options compared section scores
  each option and doing nothing against the owner's success measures, ranks them, and escalates
  the weighting when the owner has not chosen one
  ([#29](https://github.com/Azazi/sdlc-agents/issues/29)).
- The README explains how to update the plugin and how to stay on a release.

### Fixed

- `/sdlc:ship` rewrites the delivery log's Summary, Next step, and Review summary on every
  update, adds a version and change history row, and records pull requests that merged since
  the last run, so the log no longer contradicts itself.
- Review panels start a fresh reviewer when one from an earlier pass cannot be continued,
  instead of skipping the pass.
- Open questions, assumptions, and escalations keep their numbers when settled, so references
  to them stay correct, and every artifact edit ends with a full re-read.

## [0.2.0] - 2026-12-08

The first release. Version 0.1.0 was the development version and was never released.

### Added

- Phase skills, each of which interviews, researches, drafts, reviews its own work with a panel,
  and hands off a durable artifact:
  - `/sdlc:discover`: a discovery brief with a pursue, investigate, or stop recommendation;
  - `/sdlc:prd`: a PRD with testable, traceable requirements;
  - `/sdlc:architecture`: an architecture document and ADRs, with a phased transition plan for
    migrations;
  - `/sdlc:spec`: a technical specification with contracts, tests, accessibility for user
    interface changes, dependency upgrades with their breaking changes, and a commit and pull
    request plan;
  - `/sdlc:ship`: branches, reviewed commits, pull requests, and a delivery log;
  - `/sdlc:launch`: a launch plan with a readiness scorecard and rollback;
  - `/sdlc:retrospective`: a blameless review of results with an iteration plan;
  - `/sdlc:incident`: a live incident document that becomes the postmortem.
- `/sdlc:setup`, which discovers the tools your environment provides and records them in
  `.sdlc/config.yaml`, so no skill assumes a specific tracker, host, or cloud.
- Interactive and autonomous modes, with escalation rules for decisions that need a person.
- Reviewer panels with rubrics for every artifact, and dedicated reviewer agents:
  `prd-critic`, `security-reviewer`, and `ops-readiness-reviewer`.
- Plugin feedback: `/sdlc:feedback`, and a check at the end of every run that drafts a report
  about the plugin itself when a run had to work around it. Reports never carry project details
  and are never sent without approval; turn the offer off with `plugin_feedback.offer: false`.
- An eval suite for `claude plugin eval` covering every skill.

[0.7.0]: https://github.com/Azazi/sdlc-agents/releases/tag/v0.7.0
[0.6.0]: https://github.com/Azazi/sdlc-agents/releases/tag/v0.6.0
[0.5.0]: https://github.com/Azazi/sdlc-agents/releases/tag/v0.5.0
[0.4.0]: https://github.com/Azazi/sdlc-agents/releases/tag/v0.4.0
[0.3.0]: https://github.com/Azazi/sdlc-agents/releases/tag/v0.3.0
[0.2.0]: https://github.com/Azazi/sdlc-agents/releases/tag/v0.2.0
