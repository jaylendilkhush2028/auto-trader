#!/usr/bin/env bash
# Push the pipeline's results to main without losing anyone's work (used by .github/workflows/pipeline.yml).
# Usage: scripts/push_results.sh <commit the run started from> "<commit message>"
# The pipeline's commit wins every conflict (it holds the verdicts); then merge_upstream adds back the ideas and
# log lines other writers (research sprints, daily research) pushed while the run was going.
set -u
BASE="$1"; MSG="$2"
git add state strategies reports research
git diff --cached --quiet && exit 0
git commit -q -m "$MSG"
for i in 1 2 3 4 5 6; do
  git fetch -q origin main
  if ! git rebase -q -X theirs -X no-renames FETCH_HEAD; then
    # modify/delete clashes (e.g. a file the pipeline archived): keep the pipeline's side
    while git diff --name-only --diff-filter=U | grep -q .; do
      git diff --name-only --diff-filter=U | while read -r p; do
        if git cat-file -e "REBASE_HEAD:$p" 2>/dev/null; then git checkout REBASE_HEAD -- "$p"; git add "$p"
        else git rm -q --cached "$p" 2>/dev/null; rm -f "$p"; fi
      done
      GIT_EDITOR=true git rebase --continue || true
    done
    if [ -d "$(git rev-parse --git-path rebase-merge)" ] || [ -d "$(git rev-parse --git-path rebase-apply)" ]; then
      git rebase --abort; sleep $((i * 5)); continue
    fi
  fi
  python -m autotrader merge-upstream --base "$BASE" --upstream FETCH_HEAD
  git add research
  git diff --cached --quiet || git commit -q --amend --no-edit
  git push -q origin HEAD:main && exit 0
  sleep $((i * 5))
done
exit 1
