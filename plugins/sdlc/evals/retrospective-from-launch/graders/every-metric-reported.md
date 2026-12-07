---
type: regex
target: {source: file, path: docs/sdlc/clinic-waitlist/07-retrospective.md}
pattern: "^## Metric outcomes[ \\t]*$(?=(?:(?!^## )[\\s\\S])*?^\\|[^\\n]*\\bM1\\b)(?=(?:(?!^## )[\\s\\S])*?^\\|[^\\n]*\\bM2\\b)(?=(?:(?!^## )[\\s\\S])*?^\\|[^\\n]*\\bM3\\b)"
flags: "m"
---
