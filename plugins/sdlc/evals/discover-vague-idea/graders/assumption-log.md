---
type: regex
target: {source: file, path: docs/sdlc/feature-flags/01-discovery.md}
pattern: "^## Assumption log[ \\t]*$(?:(?!^## )[\\s\\S])*?^\\|[ \\t]*A?1[ \\t]*\\|(?:[ \\t]*[^|\\s][^|\\n]*\\|){4}(?:(?!^## )[\\s\\S])*?^\\|[ \\t]*A?2[ \\t]*\\|(?:[ \\t]*[^|\\s][^|\\n]*\\|){4}(?:(?!^## )[\\s\\S])*?^\\|[ \\t]*A?3[ \\t]*\\|(?:[ \\t]*[^|\\s][^|\\n]*\\|){4}"
flags: "m"
---
