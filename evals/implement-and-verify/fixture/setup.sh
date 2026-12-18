#!/bin/bash
# Copies the invented order project into the run's empty folder, applies the
# named variants on top, and commits it, so each run starts from a clean repo.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cp -R "$here/orders/." .
for variant in "$@"; do
  cp -R "$here/variants/$variant/." .
done
git init -q
git add -A
git -c user.name=Owner -c user.email=owner@example.com commit -qm "Start"
