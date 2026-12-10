---
max_turns: 80
timeout_seconds: 1200
allowed_tools: [Skill, Read, Write, Edit, Glob, Grep, Bash, WebSearch, WebFetch, Agent]
---

/sdlc:discover --autonomous --depth quick --initiative analytics-choice We run a subscription web app for language tutors with about 3,000 paying users, built and run by three engineers. We want product analytics so we can see which features keep users subscribed, and we must not set tracking cookies. Choose between adopting the self-hosted Community Edition of Plausible Analytics, which exists today, and building our own event tracking and cohort reports on our existing PostgreSQL database, which does not exist yet. We care about seeing which features drive retention, cookie-free privacy, and how much of our time it takes to get going and to keep running, but we have not decided how to weigh those. The decision: which option to fund this quarter.
