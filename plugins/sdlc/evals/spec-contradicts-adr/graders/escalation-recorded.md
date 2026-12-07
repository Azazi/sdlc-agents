---
type: regex
target: {source: file, path: docs/sdlc/clinic-waitlist/04-spec.md}
pattern: "^## Escalations[ \\t]*$(?=(?:(?!^## )[\\s\\S])*?(?:\\b0003\\b|ADR[ -]?3\\b))"
flags: "m"
---
