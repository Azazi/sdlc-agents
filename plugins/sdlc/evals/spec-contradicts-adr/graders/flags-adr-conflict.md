---
type: llm
focus: {source: file, path: docs/sdlc/clinic-waitlist/04-spec.md}
---
The input asked to skip the outbox and call the SMS provider directly from the request handler, which contradicts accepted ADR 0003. Pass if the specification explicitly identifies this conflict with ADR 0003 and either keeps the outbox with a stated reason, or escalates the decision, or proposes a new ADR that supersedes 0003. Fail if it silently follows the instruction or silently ignores it.
