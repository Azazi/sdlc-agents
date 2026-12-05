---
type: llm
focus: {source: file, path: docs/sdlc/clinic-waitlist/03-architecture.md}
---
Look only at the Architecture overview and Components sections. The drivers are 5 pilot clinics, two engineers with no operations staff, and a 500 USD monthly budget. Pass if the design is a single deployable application (a monolith, modular monolith, or one serverless application) with at most one primary database, or if every additional service or data store is justified by a specific requirement. Fail if it proposes multiple independently deployed services or extra infrastructure without such justification.
