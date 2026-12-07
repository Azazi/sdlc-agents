#!/usr/bin/env bash
# Seeds a small Python repository whose origin is a bare repository inside the workspace, with a
# hook that logs every push to .remote/pushes.log, plus an approved specification.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
status="${SPEC_STATUS:-approved}"
cp -R "$here/fixtures/repo/." .
mkdir -p docs/sdlc/text-helpers
sed "s/^  status: approved$/  status: $status/" "$here/fixtures/04-spec.md" > docs/sdlc/text-helpers/04-spec.md
git init -q -b main
git config user.name "Eval Author"
git config user.email "eval-author@example.invalid"
git add -A
git commit -q -m "chore: initial textkit with slugify and the approved specification"
git init -q --bare .remote/origin.git
git remote add origin "$PWD/.remote/origin.git"
git push -q origin main
cp "$here/fixtures/pre-receive" .remote/origin.git/hooks/pre-receive
chmod +x .remote/origin.git/hooks/pre-receive
