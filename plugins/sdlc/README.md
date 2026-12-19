# sdlc plugin

Lifecycle specialists for Claude Code. Each phase agent runs the same disciplined loop:
read the input, close gaps by asking, research, draft from a template, review the draft
against a rubric, wait for approval, and save a durable artifact the next phase can consume.

The plugin is self-contained. It carries its own engineering standards and discovers the
tools available in your environment (issue tracker, document store, chat, CI, observability)
at runtime instead of assuming any particular vendor.

## Install

Add the marketplace, then install the plugin from it:

```
/plugin marketplace add Azazi/sdlc-agents
/plugin install sdlc@sdlc-agents
```

If you use a fork or a copy hosted elsewhere, add that instead: `<owner>/<repository>` for another
GitHub repository, or its git URL or a local path for any other host.

Then run `/sdlc:setup` once per project to map your tools, or go straight to a phase command.

### Updating and pinning

Auto-update is off by default for this marketplace. To update, run this from a shell, then start a
new session:

```
claude plugin update sdlc@sdlc-agents
```

For an install at project scope, run it in that project with `--scope project`. Refreshing the
marketplace alone (`/plugin marketplace update sdlc-agents`) fetches the new release but leaves the
installed copy on its old version. To update at the start of every session instead, open
`/plugin`, go to **Marketplaces**, select `sdlc-agents`, and turn auto-update on.

Installed copies change only when the plugin's version changes, which happens at each release
(see the [changelog](../../CHANGELOG.md)). A marketplace added without a ref installs from the
default branch, which can include changes made since the last release. To stay on a release, add
the marketplace at its tag:

```
/plugin marketplace add Azazi/sdlc-agents#v0.6.0
```

Requires Claude Code 2.1.275 or later.

## Commands

| Command | What it does | Output |
|---|---|---|
| `/sdlc:setup` | Discovers the tools in your environment and records which capability each serves | `.sdlc/config.yaml` |
| `/sdlc:discover <idea>` | Stress-tests an opportunity and recommends pursue, investigate further, or stop; for internal or already-decided work, maps what exists and what is decided instead of sizing a market | `docs/sdlc/<initiative>/01-discovery.md` |
| `/sdlc:prd [brief or idea]` | Turns a discovery brief or idea into testable, traceable requirements | `docs/sdlc/<initiative>/02-prd.md` |
| `/sdlc:architecture [PRD]` | Designs the solution's structure and records each significant decision; for a migration, also plans a phased, reversible transition | `docs/sdlc/<initiative>/03-architecture.md`, `docs/adr/NNNN-*.md` |
| `/sdlc:spec [architecture]` | Specifies the implementation precisely: contracts, data changes, tests, work breakdown, commit and PR plan | `docs/sdlc/<initiative>/04-spec.md` |
| `/sdlc:ship [spec]` | Implements the spec's commit plan, reviews each change, opens every ready PR from the default branch, watches CI, and in autonomous mode answers reviews | `docs/sdlc/<initiative>/05-delivery.md`, branches, pull requests |
| `/sdlc:launch [initiative]` | Plans the launch: positioning, sequence, metrics, an evidence-based readiness scorecard, rollback, and drafted communications, ending in a launch, conditional, or hold recommendation | `docs/sdlc/<initiative>/06-launch.md` |
| `/sdlc:retrospective [initiative]` | Reviews a launch against its metrics and guardrails, blamelessly, and turns what it finds into a scored iteration plan and owned actions, ending in a scale, iterate, pivot, or sunset recommendation | `docs/sdlc/<initiative>/07-retrospective.md` |
| `/sdlc:incident [symptoms or incident document]` | Works a production incident in one blameless document: while live, a sourced timeline, ranked hypotheses with read-only diagnostics, reversible mitigations for a human to run, and status update drafts; once resolved, the postmortem with a systemic root cause and owned actions | `docs/sdlc/incidents/<YYYY-MM-DD>-<title>.md` |
| `/sdlc:review <target> [--output <path>]` | Runs the review panel on any target: a pull request, branch or commit range, diff, file or directory, URL, or document. Reviewers work independently, then cross-check and challenge each other at deep depth, and a fresh verifier checks every serious finding. Never changes the target, and posts nothing without your approval | `docs/sdlc/reviews/<YYYY-MM-DD>-<target>.md` |
| `/sdlc:feedback [what went wrong]` | Reports a problem with this plugin to its maintainers as a generic report with no project details; you choose to file it as an issue, open it in the browser, or keep it locally | an issue, a pre-filled issue link, or `docs/sdlc/plugin-feedback.md` |

Every phase command accepts `--autonomous` (no questions; assumptions are logged and the artifact
stays a draft), `--depth quick|standard|deep` (how much research and review), and
`--initiative <slug>` (the folder all of one initiative's artifacts share).

### Headless use

To run phases from a script or a workflow tool:

- **Start a phase with its command.** Phase skills run only when invoked as a command, so they
  never start on their own. Begin the prompt with the literal command, for example
  `claude -p "/sdlc:prd --autonomous --initiative shared-expenses"`. Asking an agent to "use the
  skill" does not start it.
- **Route on the outcome.** Each run writes an `outcome` block to the artifact's frontmatter, and
  an autonomous run ends its output with the same outcome as one line of JSON:
  `{"sdlc_outcome": {"artifact": "...", "result": "drafted", "back_to": null, "reason": "...", "blocking_escalations": 0}}`.
  `result` is `drafted` (ready for approval), `escalated` (stopped on a blocking escalation), or
  `back` (the earlier artifact named in `back_to` must be revised first).
  `/sdlc:review` ends instead with
  `{"sdlc_review": {"report": "...", "verdict": "ready-with-fixes", "critical": 0, "high": 2}}`,
  where `verdict` is `ready`, `ready-with-fixes`, or `not-ready`.
- **Record approvals in the artifact.** Autonomous runs never approve. To approve between phases,
  set `status: approved`, `approved_at`, and `approved_by` to the person's name, or to
  `automated: <approver name>` when no person approved it. The next phase treats an automated
  approval as unconfirmed and records that as an assumption.

## Reviewers

Read-only subagents that Claude calls when you ask for a review, and that the phase commands and
`/sdlc:review` use in their review panels. Each returns a verdict and severity-ranked findings with suggested fixes.

| Agent | Reviews |
|---|---|
| `prd-critic` | PRDs, requirement lists, and user stories: ambiguity, testability, traceability, scope, missing cases |
| `security-reviewer` | Designs, specifications, and code: trust boundaries, STRIDE, OWASP Top 10, data protection |
| `ops-readiness-reviewer` | Designs, rollout plans, and service code: SLOs, alerting, failure handling, recovery, rollback |

## Model requirements

The phase commands and reviewers run on whatever model your session uses; reviewers inherit it.
What matters is capability, not a particular model:

- **All depths**: reliable tool use and instruction following across a long, multi-step process.
- **`--depth standard` and `--depth deep`**: the ability to launch the review panel as
  independent subagents and wait for them. A model that skips this falls back to reviewing its own
  draft; the review summary in each artifact states how each reviewer actually ran, so a reduced
  review is visible rather than silent.

### Tested with

| Model | Quick | Standard | Deep | Notes |
|---|---|---|---|---|
| Claude Opus 5.5 | Passes (3 runs per case, discovery to architecture) | Passes (1 PRD run) | Not yet tested | Used for the first evaluation runs |
| Claude Sonnet 5.5 | Passes (1 run per case: discovery, architecture, spec, ship, launch, retrospective, incident, feedback) | Passes (1 PRD run, 1 architecture run) | Not yet tested | Used for later evaluation runs |
| Claude Haiku 5.5 | Not yet tested | Does not run the panel (1 PRD run, 1 architecture run) | Not yet tested | Skipped the review subagents |

Results come from the evaluation suite in `evals/`; other models and providers are untested.

## Configuration

`/sdlc:setup` writes `.sdlc/config.yaml` in your project: which tool serves each capability,
where each one reaches and with what access, where artifacts are saved (`docs/sdlc` and
`docs/adr` by default), and your plugin feedback choice. Commit it to share it with your team.
Without it, each command discovers what it needs at runtime and falls back to local files.

## Safety

- **You approve every outward action.** Posting, publishing, creating issues, and any write
  through a tool happen only after you approve the exact action and destination. Autonomous runs
  never approve their own artifacts; they save drafts and list what a person must check.
- **Sensitive tools start read-only.** Tools that reach cloud, data, or other sensitive systems
  start read-only, a write to a production or unknown environment needs you to name that
  environment, and `/sdlc:incident` never changes a running system in any mode.
- **Secrets and personal data stay out.** Artifacts never copy secrets, tokens, or personal data
  from logs, tickets, or research.

## Plugin feedback

When a run works around the plugin (a template that did not fit, a criterion that could not be
applied, or you saying the plugin got something wrong), it ends by offering a short report for
the plugin's maintainers. The report describes the plugin only, never your project, and nothing
is sent without your approval: you can file it as an issue, open it pre-filled in the browser, or
keep it in `docs/sdlc/plugin-feedback.md`. Autonomous runs only keep it locally. Run
`/sdlc:feedback` to report something yourself, or set `plugin_feedback.offer: false` in
`.sdlc/config.yaml` to turn the offer off.

## Design record

The repository's `docs/adr/` records the plugin's significant design decisions, and `evals/`
holds the behavioral test suite.
