#!/usr/bin/env bash
# Commit what the engine changed (state + data) and push, retrying if another
# run or a Claude session pushed in between. Generated files from this run win
# any rebase conflict, since they are the freshest.
set -euo pipefail
msg="${1:-motor: atualiza estado}"
branch="${GITHUB_REF_NAME:-main}"
git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
for path in engine/state engine/data; do
  if [ -e "$path" ]; then git add -A "$path"; fi
done
if git diff --cached --quiet; then
  echo "Nada mudou; nada para salvar."
  exit 0
fi
git commit -q -m "$msg"
for attempt in 1 2 3 4 5; do
  if git pull -q --rebase -X theirs origin "$branch" && git push -q origin "HEAD:$branch"; then
    echo "Estado salvo."
    exit 0
  fi
  git rebase --abort 2>/dev/null || true
  sleep $((attempt * 7))
done
echo "::error::Não consegui salvar o estado depois de 5 tentativas."
exit 1
