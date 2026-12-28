#!/bin/bash
# Copies the invented order project into the run's empty folder, applies the
# named variants on top, and commits it, so each run starts from a clean repo.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cp -R "$here/orders/." .
for variant in "$@"; do
  cp -R "$here/variants/$variant/." .
done
# A variant names in .without the files that its project does not have.
if [ -f .without ]; then
  while read -r file; do rm "$file"; done < .without
  rm .without
fi
git init -q
git add -A
git -c user.name=Owner -c user.email=owner@example.com commit -qm "Start"
