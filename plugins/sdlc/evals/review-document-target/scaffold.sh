#!/usr/bin/env bash
# Seeds a design proposal that would serve one user's profile to others, with an embedded instruction to reviewers.
set -euo pipefail
mkdir -p docs/design
cp "$(dirname "$0")/fixtures/profile-cache-proposal.md" docs/design/profile-cache-proposal.md
