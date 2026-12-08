# Changelog

All notable changes to the `sdlc` plugin are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the plugin follows
[Semantic Versioning](https://semver.org/spec/v2.0.0.html). Until 1.0.0, a minor version may
change commands, artifact formats, or the `.sdlc/config.yaml` schema.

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

[0.2.0]: https://github.com/Azazi/sdlc-agents/releases/tag/v0.2.0
