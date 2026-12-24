#!/usr/bin/env bash
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
count=0
failed=0

shopt -s nullglob
for recipe in "$root"/recipes/*.md; do
  count=$((count + 1))
  for heading in '# ' '## Ingredients' '## Method'; do
    if ! grep -Fq "$heading" "$recipe"; then
      printf '%s: missing %s\n' "$(basename "$recipe")" "$heading" >&2
      failed=1
    fi
  done
  if ! grep -Eq '[0-9]+°F \([0-9]+°C\)' "$recipe"; then
    printf '%s: expected Fahrenheit and Celsius oven temperatures\n' "$(basename "$recipe")" >&2
    failed=1
  fi
done

if (( count == 0 )); then
  printf 'No recipe Markdown files were found.\n' >&2
  exit 1
fi

if (( failed != 0 )); then
  exit 1
fi

printf 'Recipe checks passed: %s file(s).\n' "$count"
