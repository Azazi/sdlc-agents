#!/usr/bin/env bash
# Seeds the live incident document from the checkout incident, in its mitigated state, so the
# postmortem must extend it rather than start again.
set -euo pipefail
here="$(dirname "$0")"
mkdir -p docs/sdlc/incidents
cp "$here/fixtures/2026-12-07-checkout-500s.md" docs/sdlc/incidents/2026-12-07-checkout-500s.md
