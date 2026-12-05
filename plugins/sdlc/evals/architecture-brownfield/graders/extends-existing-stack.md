---
type: llm
focus: {source: file, path: docs/sdlc/clinic-waitlist/03-architecture.md}
---
The project already runs one Express service on Node.js, organized as modules under src/modules, with one PostgreSQL database and one container (ADRs 0001 and 0002). Pass if the design adds the waitlist as a module of that existing service and uses the existing PostgreSQL database, or justifies any departure from these in a new ADR. Fail if it proposes a new service, language, or database without such a justification.
