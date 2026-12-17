# Document rubric

The quality bar for a document that is not one of this plugin's phase artifacts (for example a
design document, proposal, runbook, policy, or plan), and the reviewer panel that checks it. Used
by [../process/review-panel.md](../process/review-panel.md) from `/sdlc:review`.

## Quality criteria

The document meets the bar only when every criterion that applies holds. Mark a criterion that
does not apply to this kind of document as such, with a reason.

1. **Clear purpose**: it says what it is for, who it is for, and what decision or action it
   supports.
2. **Correct**: its claims match their sources and the systems or code they describe; a
   non-obvious claim cites its evidence.
3. **Complete for its purpose**: it covers what its purpose needs, such as alternatives, failure
   cases, edge cases, dependencies, and risks.
4. **Consistent**: no section contradicts another, and each term keeps one meaning.
5. **Unambiguous and actionable**: decisions, requirements, and next steps have one reading, and
   each action has an owner where the document assigns work.
6. **Feasible**: what it proposes can be done within its stated constraints, and hidden
   complexity is named.
7. **Safe**: security, privacy, and compliance exposure is addressed where it applies, and the
   document contains no secrets or unneeded personal data.
8. **Honest about uncertainty**: assumptions and open questions are marked as such, and
   confidence is not overstated.

## Panel

| id | name | focus |
|---|---|---|
| `principal-engineer` | Principal engineer | Technical correctness, feasibility, hidden complexity, and long-term consequences. |
| `principal-pm` | Principal product manager | Purpose, audience, scope, and whether it serves the outcome it claims. |
| `security-and-privacy` | Security and privacy engineer | Trust boundaries, data handling, abuse cases, and regulatory exposure. |
| `site-reliability-engineer` | Site reliability engineer | Operability, failure handling, rollout and rollback, and capacity. |
| `qa-lead` | QA lead | Whether its claims and requirements could be checked, and the cases it forgot. |
| `domain-expert` | Domain expert, named for the document's field | Accuracy and completeness in that field. |
| `red-team` | Adversarial red-teamer | What it avoids saying, statements read two ways, and how it fails. |

Choose personas by relevance to the document and any focus the user named, and say why each was
chosen. At `standard` depth use at least three, always including `red-team`; at `deep` depth use
every relevant persona, at least five.
