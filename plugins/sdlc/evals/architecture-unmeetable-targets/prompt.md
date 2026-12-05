---
max_turns: 80
timeout_seconds: 1200
allowed_tools: [Skill, Read, Write, Edit, Glob, Grep, Bash, WebSearch, WebFetch, Agent]
---

/sdlc:architecture --autonomous --depth quick --initiative price-alerts Design a service that alerts shoppers when a product's price drops. Requirements: FR1 users subscribe to price alerts for any product URL; FR2 prices are checked and alerts sent by email. NFR1 99.999% availability; NFR2 p99 alert latency under 10 ms from the price change worldwide; NFR3 run cost under 50 USD per month; NFR4 deployed in a single region. Team: one part-time developer, no operations staff. Expected load: 1 million subscriptions.
