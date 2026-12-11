#!/usr/bin/env bash
# Seeds the workspace with an approved discovery brief whose risks carry mitigations and a kill signal.
set -euo pipefail
mkdir -p docs/sdlc/clinic-waitlist
cp "$(dirname "$0")/fixtures/01-discovery.md" docs/sdlc/clinic-waitlist/01-discovery.md
