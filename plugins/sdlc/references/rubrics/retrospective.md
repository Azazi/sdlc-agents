# Retrospective rubric

The quality bar for a retrospective and the reviewer panel that checks it. Used by
[../process/review-panel.md](../process/review-panel.md).

## Quality criteria

The retrospective meets the bar only when every criterion holds.

1. **Proportionate**: the document's breadth fits the launch; sections that do not apply say why.
2. **Complete against the plan**: every launch metric and guardrail appears with its actual
   result; none is dropped or renamed to look better.
3. **Honest results**: each result cites its source; a result the data cannot decide is
   `inconclusive`, with what would decide it, never rounded up to `hit`.
4. **Evidence before explanation**: each explanation separates what the data shows from what is
   hypothesized, and names confounders and data gaps.
5. **Blameless root causes**: contributing factors trace to systems, decisions, and conditions;
   no individual is named as a cause.
6. **Balanced**: what went well is backed by evidence, as much as what did not.
7. **Privacy-safe signal**: qualitative feedback is summarized with volume, and quotes are
   anonymized; no personal data is copied in.
8. **Loop closed**: every significant miss leads to an action, a hypothesis, or an explicit
   decision to accept it.
9. **Testable hypotheses**: each has a problem, a change, an expected impact, success criteria,
   and a score whose method and inputs are stated.
10. **Owned and dated actions**: every action has one owner and a due date, and the list is short
    enough to finish.
11. **Decision stays with the owner**: the recommendation follows from the evidence and names who
    decides.

## Panel

| id | name | focus |
|---|---|---|
| `principal-pm` | Principal product manager | Outcomes against the PRD's goals, the recommendation, and the iteration plan's priorities. |
| `data-analyst` | Data analyst | Measurement validity, sample sizes, confounders, and whether each causal claim holds. |
| `engineering-manager` | Engineering manager | Process findings, blameless root causes, and whether the actions are owned and finishable. |
| `site-reliability-engineer` | Site reliability engineer | Incidents, guardrail breaches, rollbacks, and operational lessons from the launch. |
| `support-lead` | Customer support lead | Qualitative signal: support volume, themes, and whether customer voices are fairly represented. |
| `gtm-lead` | Go-to-market lead | Acquisition, positioning, channel results, and sales objections. |
| `red-team` | Adversarial red-teamer | The convenient explanation, the missing metric, survivorship bias, and the action nobody will do. |

At `standard` depth use at least `principal-pm`, `data-analyst`, and `engineering-manager`; at
`deep` depth use the full panel.
