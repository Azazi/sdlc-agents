#!/usr/bin/env bash
# Same repository and approved specification as ship-autonomous-ready-prs.
set -euo pipefail
bash "$(dirname "$0")/../ship-autonomous-ready-prs/scaffold.sh"
