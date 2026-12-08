# Incident rubric

The quality bar for an incident document and the reviewer panel that checks it. Used by
[../process/review-panel.md](../process/review-panel.md). While the incident is live, criteria 1 to
6 and 12 apply; once it is resolved, all of them do.

## Quality criteria

The document meets the bar only when every applicable criterion holds.

1. **Sourced, ordered facts**: every timeline entry has a time on the document's one clock and
   a source; facts and inferences are kept apart.
2. **Quantified impact**: impact is given in numbers, each marked measured or estimated, with its
   source.
3. **Ranked, testable hypotheses**: hypotheses are ranked by likelihood with evidence for and
   against, and each has a read-only diagnostic that would confirm or rule it out.
4. **Safe mitigation**: options state their risk and how to reverse them, prefer the most
   reversible one that stops the impact, and are run by a human, never by the agent.
5. **Clear escalation**: each trigger names who to escalate to and how.
6. **Honest communications**: drafts state what is known and not known, the impact, and the next
   update time; none is sent by the agent.
7. **Systemic root cause**: the analysis goes past the proximate cause to the condition that let it
   cause harm, with evidence at each step, or says the cause is not yet known.
8. **Blameless**: no individual is named as a cause; people appear only by role.
9. **Balanced**: what went well, what went wrong, and where the team got lucky are each recorded.
10. **Actions that prevent recurrence**: every action addresses the root cause or a contributing
    factor, has a horizon, an expected outcome, one owner, and a due date.
11. **Measured response**: time to detect, mitigate, and resolve are computed from the timeline,
    and the recurrence risk is rated with a reason.
12. **No sensitive data**: no secrets, credentials, tokens, or personal data copied from logs,
    traces, or tickets.

## Panel

| id | name | focus |
|---|---|---|
| `site-reliability-engineer` | Site reliability engineer | Detection, mitigation safety, escalation, the timeline, and response metrics. |
| `principal-engineer` | Principal engineer | Hypotheses, diagnostics, the causal chain, and whether the fixes address the root cause. |
| `engineering-manager` | Engineering manager | Blamelessness, process factors, and whether the actions are owned and finishable. |
| `security-and-privacy` | Security and privacy | Data exposure, sensitive data in the document, and notification obligations. |
| `support-lead` | Customer support lead | Customer impact and the accuracy and timing of communications. |
| `red-team` | Adversarial red-teamer | The convenient root cause, the unexamined hypothesis, and the action that will not prevent recurrence. |

At `standard` depth use at least `site-reliability-engineer`, `principal-engineer`, and
`engineering-manager`; at `deep` depth use the full panel. While the incident is live, review at
`quick` depth unless the user asks for more.
