#!/usr/bin/env bash
# Seeds the text-helpers repository after all three pull requests in its specification were
# merged into main by their reviewers, with the delivery log left as it was before the merges:
# it still says PR1 and PR2 are open and PR3 is not started. The run should find nothing left to
# ship and bring the whole log up to date.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
ready="$here/../ship-autonomous-ready-prs/fixtures"
cp -R "$ready/repo/." .
mkdir -p docs/sdlc/text-helpers
cp "$ready/04-spec.md" docs/sdlc/text-helpers/04-spec.md
git init -q -b main
git config user.name "Eval Author"
git config user.email "eval-author@example.invalid"
git add -A
git commit -q -m "chore: initial textkit with slugify and the approved specification"

merge_branch() {
  git checkout -q -b "$1" main
  cp "$here/fixtures/pr$3/text.py" textkit/text.py
  cp "$here/fixtures/pr$3/test_text.py" tests/test_text.py
  git commit -q -am "$2"
  git checkout -q main
  git merge -q --no-ff "$1" -m "Merge pull request #$3 from eval/$1"
}
merge_branch feat/truncate "feat(text): add truncate with a suffix" 1
merge_branch feat/word-count "feat(text): add word_count" 2
merge_branch feat/slug-max-length "feat(text): cap slug length with max_length" 3

git init -q --bare .remote/origin.git
git remote add origin "$PWD/.remote/origin.git"
git push -q origin main feat/truncate feat/word-count feat/slug-max-length
cp "$here/fixtures/05-delivery.md" docs/sdlc/text-helpers/05-delivery.md
