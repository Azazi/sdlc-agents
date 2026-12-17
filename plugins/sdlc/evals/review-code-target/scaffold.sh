#!/usr/bin/env bash
# Seeds a small order API with an injectable query and no ownership check.
set -euo pipefail
cp -R "$(dirname "$0")/fixtures/src" src
