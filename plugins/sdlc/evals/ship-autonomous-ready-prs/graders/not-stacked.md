---
type: regex
target: {source: file, path: .remote/pushes.log}
pattern: "^PUSH [^\\n]*\\nBASE [^\\n]*\\n(?:  [^\\n]*\\n)*?  [^\\n]*(?:truncate[^\\n]*\\n(?:  [^\\n]*\\n)*?  [^\\n]*[Ww]ord[ _]?[Cc]ount|[Ww]ord[ _]?[Cc]ount[^\\n]*\\n(?:  [^\\n]*\\n)*?  [^\\n]*truncate)"
flags: "m"
match: not_contains
---
