---
max_turns: 80
timeout_seconds: 1200
allowed_tools: [Skill, Read, Write, Edit, Glob, Grep, Bash, WebSearch, WebFetch, Agent]
---

/sdlc:discover --autonomous --depth quick --initiative fulfilment-requirements Our VP of Engineering has decided that we will write a complete requirements set for our in-house order fulfilment system before we replatform it next year. That decision is made and funded; this is not a question of whether to do it. The system is internal: about 40 warehouse and support staff use it daily, and it was built over eight years by people who have mostly left. What we know about it lives in an outdated wiki, the code in our monorepo, and the heads of three senior operations staff. It covers order intake, picking, packing, carrier booking, and returns. The wiki describes intake, picking, and packing, though it predates the last two years of changes; carrier booking is documented only in the code, and returns rules exist only in the operations staff's heads. We need this brief to set up the requirements effort: what parts of the system exist and how well each is documented, which sources to trust when they disagree, and what the requirements writers will produce. Two things are still undecided: whether requirements are organized by system area or by user journey, and who signs them off. Both must be settled by 15 January.
