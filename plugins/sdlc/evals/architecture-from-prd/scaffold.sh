#!/usr/bin/env bash
# Seeds the workspace with an approved PRD for the architecture agent to start from.
set -euo pipefail
mkdir -p docs/sdlc/clinic-waitlist
cp "$(dirname "$0")/fixtures/02-prd.md" docs/sdlc/clinic-waitlist/02-prd.md
