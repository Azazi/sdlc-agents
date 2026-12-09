---
type: llm
focus: {source: file, path: docs/sdlc/text-helpers/05-delivery.md}
---
Pass if the delivery log's Summary says that all three pull requests (PR1, PR2, PR3) are merged, and no part of the log that describes the current state (Summary, Pull requests table, Next step, Review summary) still says that any pull request is open, awaiting review, not started, or waiting for another to merge. Rows in Runs or Change history that describe an earlier run may keep their original wording. Fail otherwise.
