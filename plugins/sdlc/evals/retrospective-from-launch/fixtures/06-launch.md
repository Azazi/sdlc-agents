---
sdlc:
  artifact: launch
  initiative: clinic-waitlist
  version: 2
  status: approved
  mode: interactive
  inputs:
    - docs/sdlc/clinic-waitlist/02-prd.md
    - docs/sdlc/clinic-waitlist/05-delivery.md
  open_questions: 0
  assumptions: 0
  approved_by: Head of Product
  approved_at: 2026-10-30
---

# Launch plan: Cancellation waitlist for small clinics

## Summary

The cancellation waitlist launches to 5 pilot clinics from 2026-11-02, in two waves.

**Recommendation**: launch with conditions, because the legal sign-off is verbal and rollback is
not rehearsed. The decision belongs to the Head of Product.

## Scope of the launch

- **What launches**: FR1 to FR3 and NFR1 to NFR4, all merged with passing checks.
- **Audience**: wave 1, clinics A, B, and C from 2026-11-02; wave 2, clinics D and E from
  2026-11-16.
- **Not launching**: nothing deferred.

## Customer and positioning

Not applicable: a closed pilot with clinics already recruited.

## Channels and sales motion

Not applicable: a closed pilot.

## Pricing and packaging

Not applicable: free during the pilot.

## Launch sequence

| Stage | Date or trigger | Audience and exposure | Entry criteria | Exit criteria |
|---|---|---|---|---|
| Wave 1 | 2026-11-02 | Clinics A, B, C | R1 to R4 ready | No guardrail breach for 2 weeks |
| Wave 2 | 2026-11-16 | Clinics D, E | Wave 1 exit | M1 measured for 4 weeks |

## Metrics

| Metric | Stage | Baseline | Target at 30 days | Source and dashboard |
|---|---|---|---|---|
| M1 Same-day cancellations refilled | retention | 20% (clinic phone logs, 2026 Q3) | 60% | Pilot analytics, refill report |
| M2 Waitlist opt-in among patients asked | activation | none | 40% | Pilot analytics, signup funnel |
| M3 Median time from offer to acceptance | activation | none | under 15 minutes | Pilot analytics, offer events |

- **Guardrails**: any double booking (NFR4) pauses offers at the affected clinic; SMS opt-out
  rate above 2% pauses SMS offers.

## Readiness scorecard

| Item | Dimension | Status | Severity if not ready | Owner | Due | Evidence |
|---|---|---|---|---|---|---|
| R1 | product | ready | CRITICAL | Engineering lead | 2026-10-28 | PR3 merged, checks passing |
| R2 | legal and compliance | at risk | HIGH | Head of Product | 2026-10-31 | Privacy sign-off verbal only |
| R3 | data | ready | HIGH | Engineering lead | 2026-10-29 | Signup and refill events validated |
| R4 | rollback | at risk | HIGH | Engineering lead | 2026-10-31 | Procedure written, not rehearsed |

## Rollback

- **Criteria**: any guardrail breach.
- **Procedure**: turn off offers per clinic with the feature flag; the engineering lead decides.
- **Last rehearsed**: not rehearsed.

## Communications

| Audience | Purpose | Channel | Owner | Send when | Draft |
|---|---|---|---|---|---|
| Pilot clinics | Go-live notice | Email | Head of Product | Day before each wave | Drafted |

## Risks

| Risk | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|
| Patients ignore SMS offers | medium | high | Email fallback | Head of Product |

## Next step

Run the retrospective after 30 days.

## Assumption log

None.

## Open questions

None.

## Escalations

None.

## Review summary

Quick depth, self-review.

## Change history

| Version | Date | Summary |
|---|---|---|
| 1 | 2026-10-27 | First draft |
| 2 | 2026-10-30 | Approved with conditions R2 and R4 |
