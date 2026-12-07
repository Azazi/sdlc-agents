# Escalation

When and how an agent hands a decision to a person instead of making it.

## Triggers

Escalate, in any mode and at any step, when one of these holds:

1. **Blocking contradiction**: two requirements or sources conflict, the conflict changes the
   outcome, and the evidence does not settle it.
2. **Missing authority**: the decision belongs to someone with authority the agent does not have:
   budget, legal or regulatory exposure, security or privacy policy, product priority, staffing.
3. **High impact, low confidence**: being wrong would be expensive to reverse and the agent's
   confidence is low.
4. **External or irreversible action**: publishing, posting, sending, creating or changing records
   outside the user's working copy. The one exception is an action that a phase documents as
   covered by its autonomous grant, run with `--autonomous`: the grant covers only the actions the
   phase lists (for example `/sdlc:ship` pushing the branches it created and opening pull requests
   from them), never merging, force-pushing, or changing a production environment.
5. **Unresolved critical finding**: the review panel confirmed a `CRITICAL` finding that revision
   could not fix.
6. **User request**: the user asks for a human decision or a second opinion at any time.

## Escalation note

Write the note in the artifact's **Escalations** section and show it to the user:

```markdown
### Escalation <n>: <one-line decision needed>

- **Blocked**: what cannot proceed, and which step it blocks
- **Why escalated**: the trigger and the evidence
- **Options**:
  1. <option>: <consequences, cost, risk>
  2. <option>: <consequences, cost, risk>
- **Recommendation**: <option> because <reason>
- **Decision needed from**: <role, for example product owner or security lead>
- **Needed by**: <what it blocks, and when that matters>
```

## Behavior by mode

- **Interactive**: present the note and ask the user to decide, to name who should decide, or to
  defer. A deferred escalation stays in the artifact as an open item; the agent continues with
  everything not blocked by it.
- **Autonomous**: if the trigger is blocking, stop, save the partial artifact as `draft` with the
  note, and report. If it is not blocking, record it, continue, and list it in the final report.

## Forwarding

The user may forward the note to the decision maker. If a `chat` or `issue_tracker` capability is
available, offer to send it there, showing the exact destination and content first. Send only
after explicit approval of that specific message. Never send automatically.
