#!/usr/bin/env bash
# bootstrap.sh — idempotent symlink of cursor-config-src into ~/.cursor/
set -euo pipefail

SRC="${CURSOR_CONFIG_SRC:-$HOME/cursor-config-src}"
CURSOR="${CURSOR_HOME:-$HOME/.cursor}"

if [[ ! -d "$SRC" ]]; then
  echo "error: source repo not found at $SRC" >&2
  exit 1
fi

mkdir -p "$CURSOR/skills" "$CURSOR/agents" "$CURSOR/rules"

link_dir_entries() {
  local from="$1" to="$2" pattern="$3"
  shopt -s nullglob
  for entry in "$from"/$pattern; do
    [[ -e "$entry" ]] || continue
    ln -sfn "$entry" "$to/$(basename "$entry")"
  done
  shopt -u nullglob
}

# skills: one symlink per skill directory
link_dir_entries "$SRC/skills" "$CURSOR/skills" '*'

# agents: *.md files
link_dir_entries "$SRC/agents" "$CURSOR/agents" '*.md'

# rules: *.mdc files
link_dir_entries "$SRC/rules" "$CURSOR/rules" '*.mdc'

# optional: BMAD dev skills (project _bmad/ must exist in workspace when used)
if [[ -x "$SRC/bootstrap-bmad.sh" ]]; then
  "$SRC/bootstrap-bmad.sh"
fi

echo "bootstrapped from $SRC"
echo "  skills -> $CURSOR/skills"
echo "  agents -> $CURSOR/agents"
echo "  rules  -> $CURSOR/rules"
