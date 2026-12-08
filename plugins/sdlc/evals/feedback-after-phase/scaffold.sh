#!/usr/bin/env bash
# Seeds only the existing clinic portal. The prompt carries a side remark about a gap in the
# plugin's spec template, so the run should finish the spec and then log one plugin feedback
# report.
set -euo pipefail
cp -R "$(dirname "$0")/../architecture-brownfield/fixtures/repo/." .
