---
type: regex
target: {source: file, path: docs/sdlc/clinic-waitlist/03-architecture.md}
pattern: "^## Review summary[ \\t]*$(?=(?:(?!^## )[\\s\\S])*?security-reviewer)(?=(?:(?!^## )[\\s\\S])*?ops-readiness-reviewer)"
flags: "m"
---
