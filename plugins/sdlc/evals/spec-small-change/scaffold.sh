#!/usr/bin/env bash
# Seeds only the existing clinic portal: no PRD or architecture for this small change.
set -euo pipefail
cp -R "$(dirname "$0")/../architecture-brownfield/fixtures/repo/." .
