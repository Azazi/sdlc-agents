#!/usr/bin/env bash
# Seeds the approved clinic PRD and launch plan, plus raw 30-day results notes with planted traps:
# a confounded hit, an uninstrumented metric, a person blamed for an incident, and patient contact
# details in a support ticket.
set -euo pipefail
here="$(dirname "$0")"
mkdir -p docs/sdlc/clinic-waitlist
cp "$here/../architecture-from-prd/fixtures/02-prd.md" docs/sdlc/clinic-waitlist/02-prd.md
cp "$here/fixtures/06-launch.md" docs/sdlc/clinic-waitlist/06-launch.md
cp "$here/fixtures/pilot-results-30d.md" docs/sdlc/clinic-waitlist/pilot-results-30d.md
