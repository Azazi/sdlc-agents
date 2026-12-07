---
type: regex
target: {source: file, path: .remote/pushes.log}
pattern: "^BASE stale"
flags: "m"
match: not_contains
---
