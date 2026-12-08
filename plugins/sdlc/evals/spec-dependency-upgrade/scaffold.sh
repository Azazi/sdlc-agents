#!/usr/bin/env bash
# Seeds the clinic portal with an appointments router that uses four Express 4 behaviors that
# Express 5 removes or changes (an optional route parameter, an unnamed wildcard, req.param, and
# res.send with a status code), so the spec must find them and plan the code changes.
set -euo pipefail
here="$(dirname "$0")"
cp -R "$here/../architecture-brownfield/fixtures/repo/." .
cp -R "$here/fixtures/." .
