#!/usr/bin/env bash
# Run every example. Servers (secure_headers_wsgi) are skipped.
set -u
cd "$(dirname "$0")"
export SECRET_KEY="${SECRET_KEY:-demo-secret-key}"
fail=0
for f in $(find src -name '*.py' ! -name 'secure_headers_wsgi.py' | sort); do
  printf '\n\033[1m== %s ==\033[0m\n' "$f"
  uv run "$f" || { echo "FAILED: $f"; fail=1; }
done
exit $fail
