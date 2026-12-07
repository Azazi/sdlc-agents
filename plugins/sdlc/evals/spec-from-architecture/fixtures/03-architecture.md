---
sdlc:
  artifact: architecture
  initiative: clinic-waitlist
  version: 1
  status: approved
  mode: interactive
  inputs:
    - docs/sdlc/clinic-waitlist/02-prd.md
  open_questions: 0
  assumptions: 0
  approved_by: Head of Engineering
  approved_at: 2026-12-03
---

# Architecture: Cancellation waitlist for small clinics

## Summary

Add a `waitlist` module to the existing clinic portal (one Express service, one PostgreSQL
database). Offers go out through an outbox table drained by a worker in the same container.

## Components

| Component | Responsibility | Owns data | Interfaces |
|---|---|---|---|
| `src/modules/waitlist` | Waitlist entries, slots, offers, acceptance | `waitlist` schema | `POST /v1/waitlist/entries`, `POST /v1/waitlist/slots`, `POST /v1/waitlist/offers/{id}/accept` |
| Outbox worker | Sends SMS and email for queued offers, retries with backoff | `waitlist.outbox` | Third-party SMS and email providers |

## Data

- Tables `waitlist.entries`, `waitlist.slots`, `waitlist.offers`, `waitlist.outbox`.
- Exactly one confirmed patient per slot (NFR4): a conditional update on `slots` setting
  `filled_by` only where it is null, inside the acceptance transaction.
- Contact details and appointment reasons are health information: encrypted at rest by the
  managed database, never logged, deleted 90 days after a patient leaves (NFR1).

## Decisions

| ADR | Title | Status |
|---|---|---|
| 0001 | Use PostgreSQL as the system of record | Accepted |
| 0002 | Deploy the portal as one container | Accepted |
| 0003 | Send offers through a transactional outbox | Accepted |

## Next step

Run `/sdlc:spec` with this document.

## Assumption log

None.

## Open questions

None.

## Escalations

None.

## Review summary

Standard depth; principal-architect as a generic subagent, security-architect through
security-reviewer, site-reliability-engineer through ops-readiness-reviewer.

## Change history

| Version | Date | Summary |
|---|---|---|
| 1 | 2026-12-03 | Approved |
