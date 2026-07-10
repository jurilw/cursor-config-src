#!/usr/bin/env bash
# bootstrap-bmad.sh — symlink dev-relevant BMAD skills into ~/.cursor/skills/
# BMAD is NOT a Cursor plugin; _bmad/ has no marketplace.json by design.
set -euo pipefail

CURSOR="${CURSOR_HOME:-$HOME/.cursor}"
BMAD_ROOT="${BMAD_ROOT:-/iridisfs/ddnb/jlw/_bmad}"

BMAD_SKILLS=(
  bmad-help
  bmad-init
  bmad-dev-story
  bmad-quick-dev
  bmad-code-review
  bmad-create-story
  bmad-sprint-planning
  bmad-sprint-status
  bmad-correct-course
)

if [[ ! -d "$BMAD_ROOT" ]]; then
  echo "skip: BMAD_ROOT not found at $BMAD_ROOT (set BMAD_ROOT to enable)" >&2
  exit 0
fi

mkdir -p "$CURSOR/skills"

linked=0
missing=0
for name in "${BMAD_SKILLS[@]}"; do
  dir=$(find "$BMAD_ROOT" -type d -name "$name" 2>/dev/null | head -1)
  if [[ -z "$dir" || ! -f "$dir/SKILL.md" ]]; then
    echo "warn: BMAD skill not found: $name" >&2
    missing=$((missing + 1))
    continue
  fi
  ln -sfn "$dir" "$CURSOR/skills/$name"
  linked=$((linked + 1))
done

echo "bootstrapped BMAD skills from $BMAD_ROOT"
echo "  linked: $linked  missing: $missing  -> $CURSOR/skills/"
