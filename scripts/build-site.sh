#!/usr/bin/env bash
set -euo pipefail

project_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$project_root"

python_cmd="${PYTHON:-python3}"

if [[ ! -x .venv-docs/bin/python ]]; then
  "$python_cmd" -m venv .venv-docs
fi

.venv-docs/bin/python -m pip install --disable-pip-version-check --requirement requirements-docs.txt
.venv-docs/bin/python scripts/verify-process-packages.py
.venv-docs/bin/python scripts/check-human-facing-prose.py docs/handbook/[0-9][0-9]-*.md docs/appendices/*.md
.venv-docs/bin/zensical build --clean --strict
.venv-docs/bin/python scripts/verify-site.py

printf 'Verified site: %s\n' "$project_root/site/index.html"
