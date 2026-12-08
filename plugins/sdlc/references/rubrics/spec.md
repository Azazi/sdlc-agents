# Technical specification rubric

The quality bar for a technical specification and the reviewer panel that checks it. Used by
[../process/review-panel.md](../process/review-panel.md).

## Quality criteria

The specification meets the bar only when every criterion holds.

1. **No design left to the implementer**: every interface, schema, error case, and authorization
   rule is specified; an engineer could build it without choosing anything significant.
2. **Faithful to upstream**: consistent with the PRD's requirements and the architecture's ADRs;
   any deviation is explicit, justified, and escalated or recorded in a new ADR.
3. **Grounded in the codebase**: in an existing project, components and files name real paths
   and follow the patterns found there.
4. **Contracts are machine-readable**: interfaces are given as schemas or typed signatures, with
   validation, errors, idempotency, and versioning.
5. **Safe data and dependency changes**: migrations are expand, migrate, contract; the point of
   no return is named; every index is justified by an access pattern; every dependency upgrade
   names its from and to versions and the breaking changes that affect the code, each with a
   task.
6. **Failure is specified**: each failure mode has detection, behavior, and a user-visible result.
7. **Threats map to controls**: each threat or abuse case has a control, an enforcement point,
   and a test.
8. **Tested by design**: every in-scope acceptance scenario maps to an automated test, including
   failure cases.
9. **Executable plan**: tasks have a definition of done, dependencies, and justified sizes; the
   critical path is named.
10. **Atomic commits, small pull requests**: every commit is conventional, single-concern, and
    leaves the build passing; pull requests stay under 400 changed lines or say why.
11. **Reversible rollout**: each rollout step has verification and a rollback.
12. **Accessible by design**: when the change touches a user interface, each new or changed
    screen specifies labels, keyboard access and focus order, and how errors and state changes
    are announced, and the test strategy includes automated and manual accessibility checks;
    otherwise this criterion does not apply.
13. **Traceable**: every in-scope requirement reaches components, tests, and tasks.

## Panel

| id | name | focus |
|---|---|---|
| `principal-engineer` | Principal engineer | Completeness for implementation, consistency with the architecture and codebase, hidden design decisions, correctness of contracts, data changes, and dependency upgrades. |
| `tech-lead` | Tech lead | Work breakdown, sizing, dependencies, critical path, commit atomicity, pull request size and order. |
| `qa-lead` | QA lead | Test coverage of every requirement and failure mode, test levels, test data, contract tests. |
| `security-architect` | Security architect | Threat-to-control mapping, authorization rules, validation, secrets, personal data handling. |
| `site-reliability-engineer` | Site reliability engineer | Migration safety, rollout and rollback, observability, runbooks, deployment sequence. |
| `design-and-accessibility` | Design and accessibility lead | Only when the change touches a user interface: screen states, labels, keyboard access, focus order, contrast, error announcements, and accessibility tests. |
| `red-team` | Adversarial red-teamer | The step most likely to fail in production, the commit that breaks the build, the assumption nobody checked. |

At `standard` depth use at least `principal-engineer`, `tech-lead`, and `qa-lead`, plus
`design-and-accessibility` when a user interface changes; at `deep` depth use the full panel.
