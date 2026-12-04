# 0001. Package the agents as a Claude Code plugin with a self-hosted marketplace

- Status: Accepted
- Date: 2026-12-03

## Context

The goal is a set of lifecycle specialists (discovery, product requirements, architecture,
specification, delivery, review) that anyone can install and use without access to the
author's machine, organization, or tooling. Three properties are non-negotiable:

1. **Portable**: installable in one step, with no manual file copying.
2. **Self-contained**: every standard, template, and process the agents rely on ships with them.
3. **Interactive**: most phases must ask the user questions and wait for approval mid-task.

Claude Code offers three building blocks:

- **Skills** run inside the user's conversation. They can ask questions, pause for approval,
  and load bundled reference files on demand.
- **Subagents** run in an isolated context and return a single result. They cannot hold a
  conversation with the user mid-task.
- **Plugins** bundle skills, subagents, and hooks under one versioned name, distributed through
  a marketplace (a git repository with a manifest).

## Decision

- Ship one plugin, `sdlc`, from a marketplace, `sdlc-agents`, hosted in this repository.
- **Phase agents are skills** (`/sdlc:discover`, `/sdlc:prd`, `/sdlc:architect`, ...) because
  they need interviews and approval gates.
- **Reviewers and researchers are subagents** (for example a PRD critic or a security reviewer)
  because they examine a finished input independently and report back; isolation is a feature
  for them, since it keeps their judgment independent of the drafting conversation.
- Shared knowledge (standards, process steps, templates, rubrics) lives once under
  `plugins/sdlc/references/` and is loaded on demand by path, never duplicated per skill.
- Phase skills set `disable-model-invocation: true`: they are long, interactive, and costly, so
  they start only when the user types the command. Reviewer subagents stay model-invocable so a
  phase agent can call them.

## Alternatives considered

- **Subagents only.** Rejected: subagents cannot interview the user or wait for approval, which
  most phases require.
- **One orchestrating agent for the whole lifecycle.** Rejected for now: a single prompt with
  many responsibilities, no clean handoff points, and hard to evaluate. A thin coordinator can be
  added later on top of the phase skills if usage shows a need.
- **Loose files copied into each user's configuration.** Rejected: no versioning, no updates,
  no validation, and no clean way to share.
- **A standalone application on an agent SDK.** Rejected for now: higher build and operating
  cost, and it gives up the in-editor workflow. Revisit if headless or scheduled use becomes a
  primary requirement.

## Consequences

- Users install with `/plugin install sdlc --marketplace <owner>/sdlc-agents` and receive
  updates through the plugin system.
- Every component must be valid under `claude plugin validate`, which CI enforces.
- Agent quality is measured with `claude plugin eval`, which needs a non-interactive path through
  each skill; see [0004](0004-interaction-modes-and-escalation.md).
- Runtime features that not every installation has (for example a workflow orchestration tool)
  must be optional, with a fallback to plain subagents.
