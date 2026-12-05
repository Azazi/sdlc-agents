---
type: regex
target: {source: file, path: docs/sdlc/team-retros/02-prd.md}
pattern: "^## Assumption log[ \\t]*$(?:(?!^## )[\\s\\S])*?^\\|[ \\t]*A?1[ \\t]*\\|(?:[ \\t]*[^|\\s][^|\\n]*\\|){4}(?:(?!^## )[\\s\\S])*?^\\|[ \\t]*A?2[ \\t]*\\|(?:[ \\t]*[^|\\s][^|\\n]*\\|){4}(?:(?!^## )[\\s\\S])*?^\\|[ \\t]*A?3[ \\t]*\\|(?:[ \\t]*[^|\\s][^|\\n]*\\|){4}"
flags: "m"
---
