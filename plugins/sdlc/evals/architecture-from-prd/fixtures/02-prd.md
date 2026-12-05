---
sdlc:
  artifact: prd
  initiative: clinic-waitlist
  version: 1
  status: approved
  mode: interactive
  inputs:
    - docs/sdlc/clinic-waitlist/01-discovery.md
  open_questions: 0
  assumptions: 1
  approved_by: Head of Product
  approved_at: 2026-12-01
---

# PRD: Cancellation waitlist for small clinics

## Summary

Front-desk staff at independent clinics refill short-notice cancellations by offering the slot to
waitlisted patients by SMS and email; the first patient to accept gets it.

## Goals and non-goals

| # | Goal | Measured by |
|---|---|---|
| G1 | Pilot clinics refill most same-day cancellations | M1 |

**Non-goals**: payment collection; integration with booking or patient record systems; a native
mobile app.

## Functional requirements

#### FR1: Join the waitlist

- **Requirement**: a patient must be able to join a clinic's waitlist with a phone number, email
  address, appointment reason, and the time windows they are available.

#### FR2: Offer a slot

- **Requirement**: staff must be able to enter an open slot and send an offer to every waitlisted
  patient whose availability matches, by SMS and email, within 1 minute.

#### FR3: First acceptance wins

- **Requirement**: the first patient to accept gets the slot; every later acceptance is told the
  slot is taken; an offer expires after 15 minutes.

## Non-functional requirements

| # | Category | Requirement with threshold | Verification method | Traces to |
|---|---|---|---|---|
| NFR1 | Privacy | Patient contact details and appointment reasons are health information: encrypted in transit and at rest, deleted 90 days after a patient leaves the waitlist | Audit | G1 |
| NFR2 | Availability | 99.5% monthly during clinic hours | Uptime monitoring | G1 |
| NFR3 | Performance | Acceptance confirmed to the patient within 2 s at p95 | Load test | G1 |
| NFR4 | Correctness | Exactly one patient is ever confirmed per slot | Concurrency test | G1 |

## Constraints

| Constraint | Type | Source |
|---|---|---|
| Launch to 5 pilot clinics within one quarter | timeline | Discovery brief |
| Two full-stack engineers, no dedicated operations staff | organizational | Head of Engineering |
| Run cost under 500 USD per month during the pilot | budget | Head of Product |

## Launch phases and milestones

| Phase | Scope | Audience and rollout | Exit criteria |
|---|---|---|---|
| Pilot | FR1 to FR3, NFR1 to NFR4 | 5 clinics, about 2,000 waitlisted patients in total | M1 measured for 4 weeks |

## Assumption log

| # | Assumption | Rationale | Impact if wrong | How to verify |
|---|---|---|---|---|
| A1 | Peak is under 50 offers per minute across all pilot clinics | 5 clinics, few cancellations per hour | Sizing too small | Pilot metrics |

## Open questions

None.

## Escalations

None.

## Review summary

Standard depth; panel principal-pm, principal-engineer, qa-lead; no open critical findings.

## Change history

| Version | Date | Summary |
|---|---|---|
| 1 | 2026-12-01 | Approved |
