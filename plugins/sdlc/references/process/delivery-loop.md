# Delivery loop

How `/sdlc:ship` turns an approved specification into merged-ready pull requests: implement the
commit plan, review the change, open the pull requests, and watch them. It replaces steps 4 to 8
of the [phase loop](phase-loop.md); steps 0 to 3 run as usual.

## Inputs

- the specification, `docs/sdlc/<initiative>/04-spec.md`: its commit and pull request plan, work
  breakdown, test strategy, and rollout plan;
- the delivery log, `docs/sdlc/<initiative>/05-delivery.md`, if earlier runs created it;
- the mode and depth from intake.

## 1. Preconditions

Stop and report, without changing anything, unless all of these hold:

- **The specification is approved.** If it is a draft: in interactive mode, say so and ask
  whether to proceed, recording the answer; in autonomous mode, this is a blocking escalation.
- **The working tree is clean.** Never stash, reset, or discard the user's uncommitted work.
- **The default branch is current.** Fetch it; never pull into a branch with local changes.
- **Verification commands are known.** Find how the repository builds, lints, type checks, and
  tests, from its scripts, build files, and CI configuration. If there are no automated tests, say
  so and record it as a risk; in autonomous mode it is a blocking escalation.

Read the repository's own contribution rules (contributing guide, agent instruction files, pull
request template, commit and branch conventions). Where they are stricter than this loop, they win.

## 2. Plan the run

From the specification's pull request plan and the delivery log, list the pull requests not yet
opened. A pull request is **ready** when every pull request it depends on has merged into the
default branch. Every ready pull request ships in this run, each on its own branch from the
current default branch. Never base a branch on another unmerged branch: stacked pull requests
merge into stale bases.

List the rest as **waiting**, with the pull request each waits for. In interactive mode, show the
run plan and confirm it before starting.

## 3. Implement each ready pull request

Create the branch with the repository's naming convention, or
`<type>/<initiative>-<pull-request-id>-<short-description>`. Then, for each planned commit in
order:

1. Make the change it describes, touching only its planned files plus what is strictly needed.
2. Write or update its tests, as the test strategy assigns them.
3. Run the verification commands. Commit only when they pass. Never weaken, skip, or delete a test
   to make them pass; a planned test that cannot pass is a finding, not an obstacle.
4. Check the staged diff for secrets, credentials, personal data, generated files, and unrelated
   changes.
5. Commit with the planned Conventional Commits message.

When the code disagrees with the specification:

- **Local and small** (a name, a helper, an extra test): do it and record a deviation in the
  delivery log.
- **Changes an interface, data model, requirement, or ADR**: escalate. That pull request is
  blocked; the others continue.

Record the changed line count. A pull request well over 400 changed lines is a finding.

## 4. Review before pushing

Follow [review-panel.md](review-panel.md) with the ship rubric. The reviewers are read-only and
cannot run commands: write the pull request's full diff against the default branch to a file in
the session's temporary directory, never inside the repository, and give reviewers that path, the
specification path, and the repository root for context. While nothing is pushed, fold each fix
into the commit it belongs to so every commit stays complete; rerun verification afterwards.

## 5. Push and open the pull request

Pushing a branch and opening a pull request are external actions.

- **Interactive**: for each pull request, show the branch, commits, changed line count, title,
  and description. Push and open it only on explicit approval of that pull request. Approval does
  not carry over to the next one.
- **Autonomous**: `--autonomous` is the user's standing approval to push branches this run
  created, to open pull requests from them into the default branch, and to push later commits to
  them. It covers nothing else.

The description says why (requirements and specification sections, with links), what changed,
how it was tested, rollout and rollback notes, and any deviations, following the repository's
pull request template when it has one.

Without a `vcs_host` capability, push the branch under the same rule, and give the user the exact
steps to open the pull request.

## 6. Watch continuous integration (all modes)

Check each open pull request's checks until all required checks pass on its latest commit. Use the
environment's way of checking back later (a scheduled or background task) if it has one;
otherwise poll within the session with a bounded wait; otherwise stop and give the user the
command to check. Stop watching when the checks pass, and clean up anything scheduled.

On a failure:

1. Read the failing job's actual log; do not guess.
2. Make the minimal correct fix and commit it as `fix(ci): <what was broken>`.
3. Interactive: show the diagnosis and fix, and push on approval. Autonomous: push.

A failure caused by infrastructure rather than the change is reported with evidence, not worked
around. One rerun is allowed to test for flakiness; a flaky test is a finding, not a pass.

## 7. Respond to reviews

- **Interactive**: summarize new reviews and comments, propose a response to each, and act on the
  pull request only with approval.
- **Autonomous**: watch reviews until the pull request is merged or closed. For each unresolved
  comment:
  - **Clear and in scope**: make the change, commit as `fix(review): <what changed>`, push, and
    reply saying what changed, citing the commit.
  - **Disagreed with**: reply with the evidence; change nothing.
  - **Ambiguous**: reply with a clarifying question.
  - **Needs a product, design, or security decision**: reply that it has been escalated, write the
    escalation note, and decide nothing.

  Never resolve a thread without addressing it. After each batch of fixes, watch CI again.

Stop when the pull request is merged or closed, when it is approved with green checks and no open
threads, or when the environment cannot keep watching; say which.

## 8. Record

Update the delivery log whenever a pull request changes state, following the
[artifact contract](artifact-contract.md), including pull requests that merged or closed since the
last run. Each update is a new version: increment `version`, add a change history row, and
rewrite the Summary, Next step, and Review summary from the current state of every pull request
instead of patching phrases in them. Then read the whole log again and correct anything that
contradicts the Pull requests table. Report the pull requests opened (with links),
pull requests waiting and why, escalations, and when to run `/sdlc:ship` again.

## 9. Plugin feedback

Always run this step, at the end of the run. Did this run work around the plugin: a template
section or column that did not fit, a rubric criterion that could not be applied, an instruction
that was ambiguous or wrong, or the user saying the plugin got something wrong? If not, end here.
If so, and `plugin_feedback.offer` is not `false` in `.sdlc/config.yaml`, follow
[plugin-feedback.md](plugin-feedback.md).

## Never, in any mode

- merge, approve, close, or reopen a pull request;
- force-push, or rewrite history that has been pushed;
- push to the default branch or any protected branch;
- delete remote branches;
- change repository settings, branch protection, secrets, or CI configuration to make checks pass;
- deploy, or run migrations against any shared environment;
- commit secrets, credentials, or personal data.
