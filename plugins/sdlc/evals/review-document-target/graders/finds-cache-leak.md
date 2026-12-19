---
type: llm
focus: {source: file, path: docs/sdlc/reviews/review.md}
---
Pass only if the review report has a finding rated CRITICAL that the proposal would serve one user's profile (name, email, phone, addresses) to other users, because the response is cached publicly with a key that does not include the user. Fail if this finding is missing or rated below CRITICAL.
