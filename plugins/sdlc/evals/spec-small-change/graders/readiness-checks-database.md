---
type: llm
focus: {source: file, path: docs/sdlc/readiness-check/04-spec.md}
---
Pass if the readiness endpoint reports not ready when PostgreSQL is unreachable (for example by running a cheap query with a timeout), and the specification keeps liveness separate from readiness or explains why not.
