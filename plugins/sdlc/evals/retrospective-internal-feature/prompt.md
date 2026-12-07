---
max_turns: 60
allowed_tools: [Skill, Read, Write, Edit, Glob, Grep, Bash, Agent]
---

/sdlc:retrospective --autonomous --depth quick --initiative csv-export Retro for the CSV export button we gave the 12-person support team in the internal admin console 30 days ago. Targets were 50 exports a week and cutting median handling time for export requests from 9 to 5 minutes. Actuals from the admin analytics: 140 exports a week, median handling time 4 minutes. Two bugs came in: accented names broke in Excel, and exports over 10,000 rows timed out. Both are fixed. The support lead decides what happens next.
