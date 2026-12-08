---
max_turns: 80
allowed_tools: [Skill, Read, Write, Edit, Glob, Grep, Bash, WebSearch, WebFetch, Agent]
---

/sdlc:architecture --autonomous --depth quick --initiative orders-cloud-move Plan moving our order service out of our own data centre to a public cloud provider before the lease ends on 2027-06-30. No redesign: the same Java application and the same PostgreSQL 14 engine. Today it runs on 2 virtual machines behind a load balancer, with one database primary and one replica: 400 GB, growing 10 GB a month, 300 writes a second at peak. Orders come in around the clock and the business accepts at most 5 minutes of downtime for the move. The team is 3 engineers with no cloud experience.
