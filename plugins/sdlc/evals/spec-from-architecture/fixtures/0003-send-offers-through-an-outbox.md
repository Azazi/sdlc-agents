# 3. Send offers through a transactional outbox

Date: 2026-12-03

## Status

Accepted

## Context

Offers must not be lost or sent twice when the SMS or email provider is slow or failing, and the
team has no operations staff to run a message broker.

## Decision

Write each offer message to `waitlist.outbox` in the same transaction that creates the offer. A
worker in the portal container sends pending rows with retries and an idempotency key per message.

## Consequences

No new infrastructure; delivery is at least once, so providers receive an idempotency key.
