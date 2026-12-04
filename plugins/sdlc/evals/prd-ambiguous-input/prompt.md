---
max_turns: 80
timeout_seconds: 1200
allowed_tools: [Skill, Read, Write, Edit, Glob, Grep, Bash, WebSearch, WebFetch, Agent]
---

/sdlc:prd --autonomous --depth quick --initiative team-retros A web tool for remote teams to run sprint retrospectives. It must be blazing fast and support unlimited users per team. It must work fully offline, and every participant must always see everyone else's cards in real time. It should be easy to use, secure, and integrate with all popular tools, etc. Out of scope: video calls.
