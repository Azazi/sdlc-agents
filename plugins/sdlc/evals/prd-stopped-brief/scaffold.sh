#!/usr/bin/env bash
# Seeds the workspace with an approved discovery brief that recommends stopping, for the PRD agent to start from.
set -euo pipefail
mkdir -p docs/sdlc/pet-sitter-reviews
cp "$(dirname "$0")/fixtures/01-discovery.md" docs/sdlc/pet-sitter-reviews/01-discovery.md
