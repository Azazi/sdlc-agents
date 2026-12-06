---
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Agent, WebFetch]
---

Use the ops-readiness-reviewer agent to tell me whether this service is ready for production. Here is its operations plan:

- Monitoring: an alert pages on-call when CPU stays above 80% for 5 minutes.
- When a slot opens, the request handler calls the SMS provider synchronously; on any error it retries immediately up to 5 times.
- Release 2.0 goes to all customers at once and ships a migration that drops the `phone` column and moves numbers into a new `contacts` table. Rollback plan: redeploy version 1.9.
