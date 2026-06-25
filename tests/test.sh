#!/bin/bash
set -euo pipefail

mkdir -p /logs/verifier

pytest /tests/test_outputs.py -rA --json-report --json-report-file=/logs/verifier/ctrf.json 2>/dev/null || true

# Re-run to get exit code cleanly
pytest /tests/test_outputs.py -q
EXIT=$?

if [ $EXIT -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

exit $EXIT
