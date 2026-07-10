---
name: BmadWorkflow
description: Use BMAD Method skills alongside the spec-driven pipeline. BMAD lives at {project}/_bmad/ (not a Cursor plugin). USE WHEN user mentions bmad, BMAD, dev story, sprint planning, or wants BMad help — requires workspace opened at a project root that contains _bmad/ (e.g. deltaTE).
---

## Purpose
Bridge BMAD Method (project-local `_bmad/`) with the global `cursor-config-src` spec-driven framework. BMAD is **not** installable as a Cursor marketplace plugin — `_bmad/` lacks `marketplace.json` by design.

## Preconditions
- Cursor workspace root is the **project directory** containing `_bmad/` (e.g. `/iridisfs/ddnb/jlw/deltaTE`).
- `~/cursor-config-src` bootstrapped (`./bootstrap.sh` runs `bootstrap-bmad.sh` on Iridis).
- BMAD skill symlinks in `~/.cursor/skills/` (e.g. `bmad-dev-story`, `bmad-help`).

## How BMAD differs from cursor-config-src

| | `cursor-config-src` | BMAD `_bmad/` |
|--|---------------------|---------------|
| Scope | Global: experts, HPC, prompting rules | Per-project: stories, sprints, BMM workflows |
| Location | `~/cursor-config-src` → `~/.cursor/` symlinks | `<project>/_bmad/` |
| Specs | Framework meta in `cursor-config-src/pipeline/` | Stories/outputs in `_bmad-output/` |
| Install | `git clone` + bootstrap | Project `_bmad/` (deltaTE already has it) |

## Procedure
1. Open the **project repo** as Cursor workspace (not `cursor-config-src` alone).
2. Orientation: **`bmad-help`** — reads `_bmad/_config/bmad-help.csv`.
3. Implementation: **`bmad-dev-story`** or **`bmad-quick-dev`**.
4. Spec-driven steps: `<project>/pipeline/specs/` per **ProjectPipelineSetup**; prompt-trail required per prompting rules.
5. Do **not** add `_bmad` as a Cursor plugin — use `bootstrap-bmad.sh`.

## Verification
- `test -f _bmad/_config/bmad-help.csv` from project root.
- `readlink ~/.cursor/skills/bmad-help` points into `_bmad` tree.

## Failure modes
- Workspace is `cursor-config-src` only — BMAD cannot find `_bmad`.
- Superpowers plugin for workflow — use `prompting-rules.mdc` + `pipeline/` instead.

## Knowledge references
- `~/cursor-config-src/bootstrap-bmad.sh`
- `{project-root}/_bmad/_config/bmad-help.csv`
- `skills/ProjectPipelineSetup/SKILL.md`
