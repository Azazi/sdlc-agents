---
name: ship
description: Implement an approved technical specification's commit and pull request plan, review each change before pushing, open every ready pull request from the default branch, watch CI to green, and in autonomous mode respond to reviews, keeping a delivery log of what shipped and what is left.
argument-hint: "<specification path or initiative> [--autonomous] [--depth quick|standard|deep] [--initiative <slug>]"
disable-model-invocation: true
---

# sdlc ship

Turn an approved specification into pull requests a reviewer can merge with confidence, without
taking any action the user has not authorized.

## Locate the plugin's references

All paths below are under `${CLAUDE_PLUGIN_ROOT}/references/`. If that variable did not resolve,
find the directory by searching for `references/process/phase-loop.md` under the installed plugin.

## Phase parameters

Run steps 0 to 3 of [the phase loop](${CLAUDE_PLUGIN_ROOT}/references/process/phase-loop.md), then
[the delivery loop](${CLAUDE_PLUGIN_ROOT}/references/process/delivery-loop.md), with:

- **ARTIFACT**: `delivery`, number `05`
- **TEMPLATE**: `${CLAUDE_PLUGIN_ROOT}/references/templates/delivery.md`
- **RUBRIC**: `${CLAUDE_PLUGIN_ROOT}/references/rubrics/ship.md`
- **CAPABILITIES**: required none. Optional: `vcs_host`, `ci`, `code_quality`,
  `test_automation`, `code_intelligence`, `issue_tracker`, `documentation_lookup`. Without
  `vcs_host` the delivery loop pushes and hands the user the steps to open each pull request;
  without `ci` it relies on local verification and says so.
- **REQUIRED_FACTS**:
  1. the approved specification and its commit and pull request plan;
  2. the delivery log, if earlier runs wrote one;
  3. the repository's default branch, remote, and branch and commit conventions;
  4. the commands that build, lint, type check, and test the repository;
  5. the repository's contribution rules and pull request template, if any.

## Autonomous grant

With `--autonomous`, and only then, this phase may without asking:

- push branches that this run created;
- open pull requests from those branches into the default branch;
- push further commits to those branches to fix CI failures and address review comments;
- reply to review comments on those pull requests.

Everything else that leaves the working copy still follows the escalation rules, and the delivery
loop's "never, in any mode" list always applies.

## Phase guidance

- **Find the specification.** When the input names an initiative, or none is given, load
  `docs/sdlc/<initiative>/04-spec.md` and `05-delivery.md` if it exists. The specification is the
  plan: implement it, do not redesign it.
- **First question batch** (interactive): confirm the run plan (which pull requests ship now and
  which wait) and the verification commands. Ask nothing that the specification or repository
  already answers.
- **One step at a time.** For each pull request, do these as separate actions, reading each
  result before the next: implement a commit; run verification and confirm it passed; read the
  staged diff for secrets and unrelated changes; commit; and only when every commit of the pull
  request is in place, review it, then push. Never combine committing and pushing in one command,
  and never chain a commit after a command whose failure would be ignored (for example a test run
  piped through another command).
- **The delivery log follows its template.** Keep every section, even when a table has one row.
  Write it in the working copy on the default branch and leave it uncommitted for the user: never
  commit it on a branch of its own or push it.
- **Depth applies to the pre-push review.** `quick` is a self-review against the ship rubric;
  `standard` and `deep` launch the panel on each pull request's diff.
- **Watching needs a live session.** If the environment cannot check back later, say so at the end
  of the run, list what is still being waited on, and give the command to resume:
  `/sdlc:ship --initiative <slug>`.
- **Handoff**: when every planned pull request has merged, ask the user to confirm delivery is
  complete, and point to the next phase the project uses.
