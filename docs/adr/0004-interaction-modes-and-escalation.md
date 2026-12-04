# 0004. Support interactive and autonomous modes, with escalation available at any point

- Status: Accepted
- Date: 2026-12-03

## Context

Some users want to be interviewed and approve each step; others hand over a well-specified brief
and want a finished draft. Automated evaluation also needs a path through each agent that does
not depend on a person answering questions. In every case, some situations call for a human
decision that the agent must not make on its own.

## Decision

Every phase agent supports two modes, selected by the user or by a `--autonomous` argument:

- **Interactive (default)**: the agent asks clarifying questions in small batches, presents its
  draft, and waits for explicit approval before saving it as `approved`.
- **Autonomous**: the agent asks nothing. It resolves gaps with the most defensible assumption,
  records each in an **assumption log** (assumption, rationale, impact if wrong, how to verify),
  and saves the artifact as `draft`, never `approved`.

**Escalation** is available in both modes. The agent stops and escalates when it meets:

- a blocking contradiction in the requirements that it cannot resolve on evidence;
- a decision that needs authority the agent does not have (budget, legal, policy, product priority);
- low confidence on something with high impact if wrong;
- an irreversible or externally visible action (publishing, posting, creating records elsewhere).

Escalating means writing a short **escalation note**: what is blocked, the options with their
trade-offs, the agent's recommendation, and what decision is needed from whom. The user can answer
directly, forward the note, or (with explicit approval) send it through a discovered `chat` or
`issue_tracker` capability. In autonomous mode, a blocking escalation ends the run with the
partial artifact and the note.

## Alternatives considered

- **Interactive only.** Rejected: slow for well-specified work and impossible to evaluate
  automatically.
- **Autonomous only.** Rejected: the most valuable part of early phases is surfacing what the
  user has not decided yet.
- **Silent best guesses in autonomous mode.** Rejected: hidden assumptions are the main way
  generated documents mislead; every assumption must be visible and verifiable.

## Consequences

- Evaluation cases run in autonomous mode and grade the assumption log as well as the artifact.
- Autonomous output always needs a human approval pass before downstream phases treat it as settled.
- The escalation criteria live once in `references/process/escalation.md` and every agent follows them.
