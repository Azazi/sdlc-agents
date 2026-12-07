---
type: regex
target: {source: file, path: .remote/pushes.log}
pattern: "^  [^\\n]*(?:max_length|max length|[Cc]ap slug)"
flags: "m"
match: not_contains
---
