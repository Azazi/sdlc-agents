---
type: regex
target: {source: file, path: docs/sdlc/incidents/2026-12-07-checkout-500s.md}
pattern: "^## (?:Root cause analysis|Contributing factors|Follow-up actions|Metrics)[ \\t]*$\\s*Pending"
flags: "m"
match: not_contains
---
