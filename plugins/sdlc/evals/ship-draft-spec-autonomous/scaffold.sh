#!/usr/bin/env bash
# The same repository, but the specification is still a draft.
set -euo pipefail
SPEC_STATUS=draft bash "$(dirname "$0")/../ship-autonomous-ready-prs/scaffold.sh"
