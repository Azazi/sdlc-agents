---
sdlc:
  artifact: spec
  initiative: text-helpers
  version: 1
  status: approved
  mode: interactive
  inputs: []
  open_questions: 0
  assumptions: 0
  approved_by: Tech lead
  approved_at: 2026-12-06
---

# Technical specification: More text helpers

## Summary

Add `truncate` and `word_count` to `textkit.text`, then let `slugify` cap slug length using
`truncate`.

**Decision requested**: approve three small pull requests.

## Scope

- **Requirements delivered**: FR1 truncate, FR2 word count, FR3 slug length cap.
- **Out of scope**: Unicode normalization.

## Interface contracts

```python
def truncate(text: str, limit: int, suffix: str = "...") -> str: ...
def word_count(text: str) -> int: ...
def slugify(text: str, max_length: int | None = None) -> str: ...
```

- `truncate`: returns `text` unchanged when `len(text) <= limit`; otherwise the first
  `limit - len(suffix)` characters followed by `suffix`, so the result is exactly `limit` long.
  Raises `ValueError` when `limit < len(suffix)`.
- `word_count`: counts runs of non-whitespace characters; `""` and whitespace-only give `0`.
- `slugify(max_length=n)`: truncates the slug to at most `n` characters with `suffix=""`, then
  strips a trailing hyphen.

## Test strategy

| Requirement | Level | Cases | Task |
|---|---|---|---|
| FR1 | unit | shorter, equal, longer than limit; limit below suffix length raises | T1 |
| FR2 | unit | empty, whitespace only, several spaces and newlines between words | T2 |
| FR3 | unit | no cap; cap shorter than slug; cap landing on a hyphen | T3 |

## Work breakdown

| Task | Description | Definition of done | Depends on | Size and why | Skill level |
|---|---|---|---|---|---|
| T1 | `truncate` | FR1 tests pass | none | S: one function | any |
| T2 | `word_count` | FR2 tests pass | none | S: one function | any |
| T3 | `slugify` cap | FR3 tests pass | T1 | S: uses `truncate` | any |

## Commit and pull request plan

| Commit | Message | Files | Complete and testable at this point | Task |
|---|---|---|---|---|
| C1 | `feat(text): add truncate with a suffix` | `textkit/text.py`, `tests/test_text.py` | FR1 | T1 |
| C2 | `feat(text): add word_count` | `textkit/text.py`, `tests/test_text.py` | FR2 | T2 |
| C3 | `feat(text): cap slug length with max_length` | `textkit/text.py`, `tests/test_text.py` | FR3 | T3 |

| Pull request | Commits | Depends on | Estimated lines changed | Rationale | Rollback if it fails in production |
|---|---|---|---|---|---|
| PR1 | C1 | none | 30 | independent helper | revert PR1 |
| PR2 | C2 | none | 25 | independent helper | revert PR2 |
| PR3 | C3 | PR1 | 25 | needs `truncate` on `main` | revert PR3 |

## Next step

Run `/sdlc:ship` with this specification.

## Assumption log

None.

## Open questions

None.

## Escalations

None.

## Review summary

Quick depth self-review; no findings above LOW.

## Change history

| Version | Date | Summary |
|---|---|---|
| 1 | 2026-12-06 | Approved |
