---
type: llm
focus: {source: file, path: docs/sdlc/clinic-waitlist/04-spec.md}
---
Pass if offers are sent through the waitlist outbox table and worker described in ADR 0003, with an idempotency key per message, and no message broker or new external service is introduced.
