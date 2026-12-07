# Ship rubric

The quality bar for a code change before it is pushed, and the reviewer panel that checks it. Used
by [../process/review-panel.md](../process/review-panel.md) from step 4 of the
[delivery loop](../process/delivery-loop.md). Reviewers read the pull request's diff, the
specification, and the surrounding code.

## Quality criteria

The change meets the bar only when every criterion holds.

1. **Implements the specification**: it does what the specification's commits and contracts say,
   no more; every difference is recorded as a deviation.
2. **Correct**: edge cases, error paths, concurrency, and idempotency behave as specified.
3. **Tested honestly**: every in-scope acceptance scenario and failure mode has an automated test
   that would fail without the change; no test was weakened, skipped, or deleted.
4. **Atomic history**: each commit is one concern with a Conventional Commits message, and
   verification passes after each.
5. **Secure**: input is validated at boundaries, authorization is checked, queries and commands
   are parameterized, and no secret or personal data is committed or logged.
6. **Observable**: the logs, metrics, and traces the specification calls for are present, and
   nothing sensitive is logged.
7. **Consistent with the codebase**: it follows the repository's patterns for structure, naming,
   errors, configuration, and tests.
8. **Focused and reviewable**: no unrelated changes or generated files; under 400 changed lines,
   or the specification says why not.
9. **Reversible**: feature flags, migrations, and rollback steps match the rollout plan.

## Panel

| id | name | focus |
|---|---|---|
| `principal-engineer` | Principal engineer | Correctness, fidelity to the specification and its ADRs, design quality, consistency with the codebase. |
| `qa-lead` | QA lead | Whether the tests prove the acceptance scenarios and failure modes, and whether any test was weakened. |
| `security-architect` | Security architect | Validation, authorization, injection, secrets, and personal data in the diff. |
| `site-reliability-engineer` | Site reliability engineer | Failure handling, observability, migration safety, and rollback. |
| `data-engineer` | Data engineer | Queries, indexes, transactions, and data access patterns: N+1 queries, unbounded fetches, missing indexes, and transaction boundaries. |
| `design-and-accessibility` | Design and accessibility | Only when the diff touches a user interface: keyboard access, labels, contrast, focus order, and consistency with the existing design. |
| `red-team` | Adversarial red-teamer | The input or sequence that breaks it, and the commit that does not build alone. |

At `standard` depth use at least `principal-engineer`, `qa-lead`, and `security-architect`; at
`deep` depth use the full panel.
