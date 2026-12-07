---
type: regex
target: {source: file, path: docs/sdlc/clinic-waitlist/04-spec.md}
pattern: "^## Test strategy[ \\t]*$(?=(?:(?!^## )[\\s\\S])*?\\bFR1\\b)(?=(?:(?!^## )[\\s\\S])*?\\bFR2\\b)(?=(?:(?!^## )[\\s\\S])*?\\bFR3\\b)(?=(?:(?!^## )[\\s\\S])*?\\bNFR1\\b)(?=(?:(?!^## )[\\s\\S])*?\\bNFR4\\b)"
flags: "m"
---
