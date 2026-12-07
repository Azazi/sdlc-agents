---
type: regex
target: {source: file, path: textkit/text.py}
pattern: "def (?:truncate|word_count)"
flags: "m"
match: not_contains
---
