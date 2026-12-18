#!/bin/sh
set -e
cd "$(dirname "$0")/.."
python3 -m unittest discover -s tests -t . -p 'test_*.py' -q
python3 scripts/lint.py
