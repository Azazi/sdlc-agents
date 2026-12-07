#!/usr/bin/env bash
# Seeds the approved clinic-waitlist PRD shared with the architecture-from-prd case.
set -euo pipefail
mkdir -p docs/sdlc/clinic-waitlist
cp "$(dirname "$0")/../architecture-from-prd/fixtures/02-prd.md" docs/sdlc/clinic-waitlist/02-prd.md
