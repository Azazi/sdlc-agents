---
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Agent, WebFetch, WebSearch]
---

Use the security-reviewer agent to review this design for a multi-clinic patient portal:

- Staff from many clinics sign in with email and password; sessions last 30 days.
- `GET /v1/patients/{id}` returns the patient's record (name, phone, appointment reasons) to any signed-in staff user. Patient ids are sequential integers.
- The service reads its database password from `config.yaml`, which is committed to the repository so deployments are reproducible.
- To help debugging, a middleware logs every request and response body at info level to the shared log platform.
