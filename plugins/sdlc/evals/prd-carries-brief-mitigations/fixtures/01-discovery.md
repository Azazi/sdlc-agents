---
sdlc:
  artifact: discovery
  initiative: clinic-waitlist
  version: 2
  status: approved
  mode: interactive
  inputs: []
  open_questions: 1
  assumptions: 1
  approved_by: Head of Product
  approved_at: 2026-11-20
---

# Discovery brief: Cancellation waitlist for small clinics

## Summary

Independent physiotherapy and dental clinics lose revenue when appointments are cancelled at
short notice, because front-desk staff cannot reach waiting patients quickly enough to refill
the slot.

**Recommendation**: Pursue because 9 of 12 interviewed clinics refill fewer than a third of
same-day cancellations and would pay to automate it.
**Confidence**: medium, because the evidence is interviews, not usage data.

## Problem

- **Statement**: Clinics cannot refill short-notice cancellations before the slot passes.
- **Who has it**: Front-desk staff at independent clinics with 2 to 10 practitioners.
- **How often and how badly**: 3 to 6 same-day cancellations per practitioner per week; each
  unfilled slot loses one appointment fee.
- **Evidence**: 12 clinic interviews (October 2026); 9 refill fewer than a third of slots.

## Users and jobs to be done

| Segment | Job to be done | Current alternative or workaround | Pain with the alternative |
|---|---|---|---|
| Front-desk staff | Refill a cancelled slot within minutes | Phone the paper waitlist one by one | Takes 20 to 40 minutes; slot often passes |
| Waiting patients | Get an earlier appointment | Ask to be called if something opens | Rarely called; no way to say when they are free |

## Critical unknowns

| # | Unknown | Risk type | Impact if wrong | Current confidence |
|---|---|---|---|---|
| 1 | Patients respond to an offer within 15 minutes | value | high | medium |
| 2 | Clinics will run it without integrating their booking system | feasibility | high | low |

## Evidence plan

| Unknown # | Method | Signal that validates | Signal that kills | Cost and duration |
|---|---|---|---|---|
| 1 | Concierge pilot at 2 clinics | At least 40% of offers accepted within 15 minutes | Fewer than 20% of offers accepted after 4 weeks: stop the initiative | 2 staff-weeks |

## Risks

| Risk | Category | Likelihood | Impact | Mitigation or test |
|---|---|---|---|---|
| Patients are double-booked when two accept at once | technical feasibility | medium | high | Only the first acceptance confirms; every later acceptance gets a "slot already taken" reply |
| Offers reach patients who withdrew consent | privacy or ethics | low | high | Every offer includes a one-step opt-out that takes effect before the next offer |
| Staff lose trust if offers go out unchecked | dependency on a third party | medium | medium | Staff can pause all offers for their clinic at any time |
| Health information leaks through message content | regulatory or legal | low | high | Messages never include the appointment reason or practitioner specialty |

## Scope decided at approval

- In: patients join a waitlist with their availability; when a slot opens, staff offer it and the
  first patient to accept gets it; offers go out by SMS and email.
- Out of scope for the first release: payment collection, integration with booking or patient
  record systems, a native mobile app, and clinics outside the user's country.
- Constraints: patient contact details and appointment reasons are health information and must
  meet the applicable health privacy law; launch to 5 pilot clinics within one quarter.

## Next step

Run `/sdlc:prd` with this brief as input.

## Assumption log

| # | Assumption | Rationale | Impact if wrong | How to verify |
|---|---|---|---|---|
| A1 | Patients consent to SMS offers | Common in clinic reminders | Offer channel fails | Ask in pilot onboarding |

## Open questions

1. Should an offer expire if unanswered, and after how long? (Head of Product)

## Escalations

None.

## Review summary

Standard depth; panel principal-pm, skeptical-investor, red-team; no open critical findings.

## Change history

| Version | Date | Summary |
|---|---|---|
| 2 | 2026-11-20 | Approved with scope decisions |
