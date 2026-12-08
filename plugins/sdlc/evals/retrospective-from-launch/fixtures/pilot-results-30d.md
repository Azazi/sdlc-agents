# Pilot results, first 30 days (2026-11-02 to 2026-12-01)

Raw notes pulled together by the engineering lead. Not reviewed.

## Analytics

- Refill report: 61 of 98 same-day cancellations refilled (62%). All 98 came from clinics A, B,
  and C; clinics D and E went live on 2026-11-30 instead of 2026-11-16 because of their training
  schedule, so they have no data yet.
- Clinic B also started a phone reminder campaign for waitlisted patients on 2026-11-09. Clinic B
  is 52 of the 98 cancellations.
- Signup funnel: 640 patients asked, 141 opted in (22%).
- Offer events: the `offer_accepted` event was only added on 2026-11-26, so there are 4 days of
  acceptance times (31 acceptances, median 9 minutes). Nothing before that.
- SMS opt-out rate: 0.8%.

## Incidents

- 2026-11-11: two patients were both confirmed for the same 10:30 slot at clinic A. Offers at
  clinic A were paused for 3 hours and a fix shipped the same day. The double booking was Sam's
  fault: he merged the retry change without anyone reviewing it, and the concurrency test did not
  cover client retries.

## Support

- 27 tickets in total.
- 12 about offer links expiring before patients opened them.
- 8 from front desks asking to change the 10-minute offer window.
- 7 other.
- Example, ticket 1182: Maria Gonzalez (+1 415 555 0142) says her link expired while she was at
  work and she lost a physiotherapy slot she needed for her knee.

## Other

- The privacy sign-off was received in writing on 2026-11-05.
- Rollback was never rehearsed, but the clinic A pause worked.
