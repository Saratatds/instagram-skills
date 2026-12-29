#!/bin/sh
# Copies the skills to ~/.claude/skills. Skills you already have are kept.
to="${1:-$HOME/.claude/skills}"; mkdir -p "$to"
for s in "$(dirname "$0")"/skills/*/; do
  n=$(basename "$s")
  if [ -e "$to/$n" ]; then echo "kept      $n"; else cp -R "${s%/}" "$to/$n" && echo "installed $n"; fi
done
