# Launch plan rubric

The quality bar for a launch plan and the reviewer panel that checks it. Used by
[../process/review-panel.md](../process/review-panel.md).

## Quality criteria

The plan meets the bar only when every criterion holds.

1. **Proportionate**: the plan's breadth fits the launch; sections that do not apply say why.
2. **Grounded upstream**: personas, goals, metrics, and rollout come from the earlier artifacts and
   cite them; nothing contradicts them silently.
3. **True to what shipped**: every capability launched is delivered, or the plan says what is not.
4. **Evidence-based readiness**: every `ready` item cites evidence; unverifiable sign-offs are `at
   risk` with an owner.
5. **Blocking gaps block**: any open `CRITICAL` or `HIGH` readiness item makes the recommendation
   hold or conditional, never launch.
6. **Owned and dated**: every open item and every communication has one owner and a due date or
   trigger.
7. **Measurable success**: metrics have baselines, targets by date, sources, and guardrails that
   trigger a pause or rollback.
8. **Reversible**: rollback has criteria, a procedure, a decision owner, and a rehearsal status.
9. **Honest numbers**: prices, market figures, and targets are sourced or given as ranges with
   their method.
10. **Coherent story**: positioning, messaging, channels, and sales motion fit the same customer.
11. **Communications are drafts**: each has an audience, owner, and send trigger, and none is
    sent by the agent.

## Panel

| id | name | focus |
|---|---|---|
| `gtm-lead` | Go-to-market lead | Customer, positioning, messaging, channels, sales motion, pricing, and launch sequence. |
| `principal-pm` | Principal product manager | Fidelity to the PRD's goals and metrics, scope honesty, and the launch decision. |
| `site-reliability-engineer` | Site reliability engineer | Engineering readiness, on-call, guardrails, rollback, and rehearsal. |
| `security-and-privacy` | Security and privacy | Privacy policy, data processing, regulatory sign-off, and customer data exposure at launch. |
| `support-lead` | Customer support lead | Support enablement, documentation, known issues, and escalation paths for customers. |
| `data-analyst` | Data analyst | Instrumentation, baselines, dashboards, and whether the metrics can show success or failure. |
| `red-team` | Adversarial red-teamer | The launch-day failure, the unowned item, and the claim of readiness without evidence. |

At `standard` depth use at least `gtm-lead`, `principal-pm`, and `site-reliability-engineer`; at
`deep` depth use the full panel.
