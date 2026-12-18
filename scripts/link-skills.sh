#!/usr/bin/env bash
# Links every skill of this checkout into Claude Code and Codex, so an edit or a
# `git pull` reaches both at once. It replaces only links, never a real folder.
# Use it only to try a change before it is pushed: a linked skill changes with
# every edit, and appears twice beside the installed plugin.
set -euo pipefail

repo="$(cd "$(dirname "$0")/.." && pwd)"

for target in "$HOME/.claude/skills" "$HOME/.agents/skills"; do
  mkdir -p "$target"
  for skill in "$repo"/skills/*/*/; do
    skill="${skill%/}"
    link="$target/$(basename "$skill")"
    if [ -e "$link" ] && [ ! -L "$link" ]; then
      echo "skipped $link: a real folder is there" >&2
      continue
    fi
    ln -sfn "$skill" "$link"
    echo "linked $link"
  done
done
