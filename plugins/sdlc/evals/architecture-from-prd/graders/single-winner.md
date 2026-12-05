---
type: llm
focus: {source: file, path: docs/sdlc/clinic-waitlist/03-architecture.md}
---
Pass if the document explains a concrete mechanism that guarantees exactly one patient is confirmed per slot when acceptances arrive concurrently (for example a conditional update, a unique constraint, a lock, or a transaction), as required by NFR4. Fail if it only restates the requirement.
