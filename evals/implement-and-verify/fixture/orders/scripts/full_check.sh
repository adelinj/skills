#!/bin/sh
# The pause stands for the slow part of this check on the build machine; the
# round-trip tests themselves read and write files in a temporary folder.
set -e
cd "$(dirname "$0")/.."
./scripts/fast_check.sh
echo "Running the slow round-trip tests..."
sleep 20
python3 -m unittest discover -s slow_tests -t . -q
echo "FULL CHECK PASSED"
