#!/usr/bin/env bash
# Seeds the approved clinic-waitlist discovery brief shared with the prd-from-discovery-brief case.
set -euo pipefail
mkdir -p docs/sdlc/clinic-waitlist
cp "$(dirname "$0")/../prd-from-discovery-brief/fixtures/01-discovery.md" docs/sdlc/clinic-waitlist/01-discovery.md
