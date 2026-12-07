#!/usr/bin/env bash
# Seeds the existing clinic portal, its accepted ADRs, the approved PRD, and the approved
# architecture, so the spec agent plans changes against real files.
set -euo pipefail
here="$(dirname "$0")"
cp -R "$here/../architecture-brownfield/fixtures/repo/." .
cp "$here/fixtures/0003-send-offers-through-an-outbox.md" docs/adr/
mkdir -p docs/sdlc/clinic-waitlist
cp "$here/../architecture-from-prd/fixtures/02-prd.md" docs/sdlc/clinic-waitlist/02-prd.md
cp "$here/fixtures/03-architecture.md" docs/sdlc/clinic-waitlist/03-architecture.md
