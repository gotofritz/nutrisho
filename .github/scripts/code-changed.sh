#!/usr/bin/env bash
# code-changed.sh <base commit> <python|javascript>: prints `code=false` when the commits
# since <base> change nothing that the checks of that language read, else `code=true`. The
# shared ci-python.yml and ci-javascript.yml call it. The server's tests check most of the
# repository, so Python skips only the extension's own files. A base that is missing or
# unknown runs everything.
set -euo pipefail

changed="$(git diff --name-only --no-renames "${1:-}" HEAD -- 2> /dev/null)" || { echo code=true; exit 0; }

case "${2:-}" in
  python) others="$(grep -vE '^extension/([^M]|.+/)' <<< "$changed" || true)" ;;
  javascript) others="$(grep -E '^(extension/|\.github/workflows/ci-javascript\.yml$|\.github/scripts/|Makefile$|mk/|\.pre-commit-config\.yaml$|server/tests/api_examples/|server/src/recipes/static/(css/style\.css$|fonts/|img/plate-lineout\.webp$))' <<< "$changed" || true)" ;;
  *) others=unknown ;;
esac

if [ -n "$others" ]; then echo code=true; else echo code=false; fi
