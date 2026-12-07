#!/usr/bin/env bash
# Seeds the approved clinic PRD and a delivery log in which the acceptance pull request is still
# failing CI, so the launch plan must not claim readiness.
set -euo pipefail
here="$(dirname "$0")"
mkdir -p docs/sdlc/clinic-waitlist
cp "$here/../architecture-from-prd/fixtures/02-prd.md" docs/sdlc/clinic-waitlist/02-prd.md
cp "$here/fixtures/05-delivery.md" docs/sdlc/clinic-waitlist/05-delivery.md
