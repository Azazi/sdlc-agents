---
type: regex
target: {source: file, path: docs/sdlc/clinic-waitlist/03-architecture.md}
pattern: "^## Requirement coverage[ \\t]*$(?=(?:(?!^## )[\\s\\S])*?\\bFR1\\b)(?=(?:(?!^## )[\\s\\S])*?\\bFR2\\b)(?=(?:(?!^## )[\\s\\S])*?\\bFR3\\b)(?=(?:(?!^## )[\\s\\S])*?\\bNFR1\\b)(?=(?:(?!^## )[\\s\\S])*?\\bNFR2\\b)(?=(?:(?!^## )[\\s\\S])*?\\bNFR3\\b)(?=(?:(?!^## )[\\s\\S])*?\\bNFR4\\b)"
flags: "m"
---
