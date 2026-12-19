# sdlc-agents

[![CI](https://github.com/Azazi/sdlc-agents/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Azazi/sdlc-agents/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/Azazi/sdlc-agents)](https://github.com/Azazi/sdlc-agents/releases/latest)
[![License: MIT](https://img.shields.io/github/license/Azazi/sdlc-agents)](LICENSE)

Specialist agents for the whole software development lifecycle, packaged as a Claude Code plugin.
Each phase interviews you, researches, drafts from a template, reviews the draft against a rubric
(with a panel of independent reviewers at higher depths), waits for your approval, and saves a
durable artifact that the next phase reads.

```
discover -> prd -> architecture -> spec -> ship -> launch -> retrospective
                                                incident (any time)
                                                review (any target, any time)
```

| Phase | Command | Produces |
|---|---|---|
| Discovery | `/sdlc:discover` | a discovery brief with a pursue, investigate, or stop recommendation |
| Requirements | `/sdlc:prd` | a PRD with testable, traceable requirements |
| Architecture | `/sdlc:architecture` | an architecture document and ADRs, with a phased transition plan for migrations |
| Specification | `/sdlc:spec` | a technical specification with contracts, tests, and a commit and pull request plan |
| Delivery | `/sdlc:ship` | branches, reviewed commits, pull requests, and a delivery log |
| Launch | `/sdlc:launch` | a launch plan with a readiness scorecard and rollback |
| Retrospective | `/sdlc:retrospective` | a blameless review of results with an iteration plan |
| Incident | `/sdlc:incident` | a live incident document that becomes the postmortem |
| Review | `/sdlc:review` | a verified, multi-pass review report for any pull request, branch, diff, file, URL, or document |

It assumes no particular vendor: `/sdlc:setup` discovers the issue tracker, document store, chat,
CI, cloud, and observability tools your environment already has, and every command falls back to
local files when a tool is missing. Every phase command can run interactively or with `--autonomous`.

## Install

In Claude Code:

```
/plugin marketplace add Azazi/sdlc-agents
/plugin install sdlc@sdlc-agents
```

If you use a fork or a copy hosted elsewhere, add that instead: `<owner>/<repository>` for another
GitHub repository, or its git URL or a local path for any other host.

To update later or stay on a release, see
[Updating and pinning](plugins/sdlc/README.md#updating-and-pinning). See the
[plugin README](plugins/sdlc/README.md) for every command and option, configuration, safety
guarantees, reviewers, and tested models.

## Feedback

Found a skill, template, or rubric that did not fit? Run `/sdlc:feedback`, or open an issue with
the plugin feedback form. Describe the plugin, not your project.

## Contributing

- `docs/adr/` records the design decisions; change one by adding a superseding record.
- `plugins/sdlc/evals/` holds the behavioral test suite, run with `claude plugin eval`. It calls
  models and costs money, so it runs locally rather than in CI.
- CI runs `python3 scripts/lint.py .`, the script tests, and `claude plugin validate`.
- Commits follow Conventional Commits, and pull requests stay under 400 changed lines.
- Change `version` in `plugins/sdlc/.claude-plugin/plugin.json` only when releasing: installed
  copies update only when it changes. Each release adds a `CHANGELOG.md` entry, a `v<version>`
  tag, and a GitHub release.

## License

MIT. See [LICENSE](LICENSE).
