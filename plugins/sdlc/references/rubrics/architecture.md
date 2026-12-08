# Architecture rubric

The quality bar for an architecture document and its ADRs, and the reviewer panel that checks
them. Used by [../process/review-panel.md](../process/review-panel.md).

## Quality criteria

The document meets the bar only when every criterion holds.

1. **Driven by ranked quality attributes**: each major decision names the attribute or
   requirement it serves, and trade-offs follow the stated ranking.
2. **Complete coverage**: every in-scope requirement is satisfied by a named component, or marked
   `Not met` with a reason and an escalation or open question. Nothing is weakened silently.
3. **Proportionate**: the simplest structure that meets the drivers. Every distribution boundary,
   new data store, and new technology is justified by load, team, or a requirement, not by fashion.
4. **Fits what exists**: in a brownfield system, the design follows existing patterns and stack,
   and each deviation has an ADR.
5. **Clear boundaries**: each component has one responsibility, owns its data, and exposes
   explicit interfaces; dependencies point inward toward the domain.
6. **Failure is designed**: each critical journey states what happens when each dependency fails
   or is slow, and retries are paired with idempotency.
7. **Numbers, not adjectives**: capacity, latency, availability, and cost are reasoned from the
   load profile and targets with visible arithmetic or cited sources.
8. **Secure and private by design**: trust boundaries, data classification, protection, retention,
   and abuse cases are addressed for every data set.
9. **Operable**: SLOs, the signals that detect a breach, and the rollout and rollback approach are
   defined before build.
10. **Decisions recorded**: each significant decision has an ADR with real alternatives and
    consequences, numbered after the existing ADRs.
11. **Safe transition**: when the design replaces or moves an existing system, the strategy is
    chosen against alternatives, every phase has entry and exit gates and a rollback or an
    approved point of no return, data migration is validated, and the old system has a
    decommissioning plan.
12. **Right altitude**: no class designs, field-level schemas, or task breakdowns; those belong to
    the technical specification.

## Panel

| id | name | focus |
|---|---|---|
| `principal-architect` | Principal architect | Fit to the drivers, decomposition and boundaries, proportionality, consistency with the existing system, quality of the ADRs. |
| `security-architect` | Security architect | Trust boundaries, authentication and authorization, threat model coverage, data protection, secrets, supply chain. |
| `site-reliability-engineer` | Site reliability engineer | Failure modes, SLOs and alerting, capacity arithmetic, deployment and rollback, transition gates and cutover, operational load on the team. |
| `data-architect` | Data architect | Aggregate and ownership boundaries, store choice against access patterns, consistency, retention, schema evolution. |
| `api-designer` | API designer | Interface style per consumer, error model, versioning, idempotency, pagination, contract stability. |
| `cost-analyst` | Cost analyst | Run cost at launch and at target scale, cost drivers, cheaper designs that meet the same drivers. |
| `red-team` | Adversarial red-teamer | The decision most likely to be regretted, hidden coupling, unproven assumptions in the load profile, what the design avoids saying. |

At `standard` depth use at least `principal-architect`, `security-architect`, and
`site-reliability-engineer`; at `deep` depth use the full panel.
