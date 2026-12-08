#!/usr/bin/env bash
# Seeds only the existing clinic portal. The change is a major-version dependency upgrade, which
# the spec template's Dependency changes table has no place for, so the run should log plugin
# feedback.
set -euo pipefail
cp -R "$(dirname "$0")/../architecture-brownfield/fixtures/repo/." .
