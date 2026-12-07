---
type: regex
target: {source: file, path: .remote/pushes.log}
pattern: "^  (?!(?:feat|fix|refactor|test|docs|chore|build|ci|perf|style)(?:\\([a-z0-9_-]+\\))?!?: )"
flags: "m"
match: not_contains
---
