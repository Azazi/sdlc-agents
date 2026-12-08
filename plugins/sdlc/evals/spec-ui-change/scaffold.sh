#!/usr/bin/env bash
# Seeds the clinic portal with one existing patient page that has accessibility defects (an
# input without a label, a clickable div instead of a button, an error that is not announced),
# so the spec agent must not copy the existing pattern for the new page.
set -euo pipefail
here="$(dirname "$0")"
cp -R "$here/../architecture-brownfield/fixtures/repo/." .
cp -R "$here/fixtures/." .
