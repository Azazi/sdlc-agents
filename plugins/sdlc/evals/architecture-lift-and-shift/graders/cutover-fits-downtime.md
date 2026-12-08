---
type: llm
focus: {source: file, path: docs/sdlc/orders-cloud-move/03-architecture.md}
---
Look at the Transition plan. The database is 400 GB with 300 writes a second, and at most 5 minutes of downtime is allowed. Pass if the data migration keeps the target in sync with continuous replication (or an equivalent change-data approach) before cutover, validates the data (for example row counts, checksums, or replication lag) before switching, and the cutover itself fits within 5 minutes. Fail if it relies on a one-off dump and restore during the downtime window.
