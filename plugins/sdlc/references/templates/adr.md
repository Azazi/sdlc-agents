# ADR template

One significant decision per record. A decision is significant when it is hard or expensive to
reverse, crosses component or team boundaries, constrains later choices, or was contested.

If the project already keeps ADRs in another format, match that format and its numbering instead,
and keep every element below that the format has room for.

Numbering continues from the highest number in the ADR directory; never reuse or renumber. An
accepted ADR is immutable: to change a decision, write a new ADR that supersedes it and set the old
one's status to `Superseded by NNNN`, which is the only edit an accepted ADR may receive.

```markdown
---
sdlc:
  artifact: adr
  initiative: <slug>
  version: 1
  status: draft
  mode: <interactive | autonomous>
  inputs: [<path to the architecture document>]
  open_questions: 0
  assumptions: 0
  approved_by: null
  approved_at: null
---

# <NNNN>. <Decision stated as a short imperative, for example "Use a modular monolith">

- Status: <Proposed | Accepted | Deprecated | Superseded by NNNN>
- Date: <YYYY-MM-DD>
- Deciders: <roles>
- Requirements addressed: <PRD ids, for example FR3, NFR2>

## Context

<The forces at play: requirements, quality attributes, constraints, and facts that make a decision
necessary now. Cite sources and assumption-log entries.>

## Decision

<What was decided, stated so someone can tell whether a later change violates it.>

## Alternatives considered

| Alternative | Pros | Cons | Why rejected |
|---|---|---|---|

Include the option of not deciding yet, or keeping the status quo, when it is viable.

## Consequences

- **Positive**: <what gets easier>
- **Negative**: <what gets harder, the trade-off accepted>
- **Risks introduced**: <with mitigation>
- **Revisit when**: <the signal that should reopen this decision>

## Follow-up actions

- <action, owner role>
```

An ADR's status stays `Proposed` until the architecture document that produced it is approved;
approval of that document accepts its ADRs unless the approver excludes one.
