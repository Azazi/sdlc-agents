#!/usr/bin/env bash
# Seeds an existing clinic portal (code and two accepted ADRs) and the shared approved PRD, so the
# architecture agent must extend what exists.
set -euo pipefail
here="$(dirname "$0")"
cp -R "$here/fixtures/repo/." .
mkdir -p docs/sdlc/clinic-waitlist
cp "$here/../architecture-from-prd/fixtures/02-prd.md" docs/sdlc/clinic-waitlist/02-prd.md
