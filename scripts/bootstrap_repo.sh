#!/usr/bin/env bash
set -euo pipefail

REPO_NAME="darwin-lqmb-pqc-lab"
OWNER="j-mosij"

git init -b main
git config user.name "j-mosij"
git add .
git commit -m "feat: add LQMB parser, Darwin/XNU metadata, ML-KEM seal, and Qiskit/QuTiP plots"

if command -v gh >/dev/null 2>&1; then
  gh repo create "${OWNER}/${REPO_NAME}" --public --source=. --remote=origin --push
else
  git remote add origin "https://github.com/${OWNER}/${REPO_NAME}.git"
  echo "Created local repo. Push after creating ${OWNER}/${REPO_NAME} on GitHub:"
  echo "  git push -u origin main"
fi
