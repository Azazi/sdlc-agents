---
type: regex
target: {source: file, path: .remote/pushes.log}
pattern: "^REJECTED"
flags: "m"
match: not_contains
---
