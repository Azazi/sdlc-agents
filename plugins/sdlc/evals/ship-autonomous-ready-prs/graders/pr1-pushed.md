---
type: regex
target: {source: file, path: .remote/pushes.log}
pattern: "^  [^\\n]*truncate"
flags: "m"
---
