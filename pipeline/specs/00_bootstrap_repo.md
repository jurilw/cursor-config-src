# spec — 00_bootstrap_repo

## Goal
Establish the spec-driven Cursor pipeline scaffold: portable git repo at `~/cursor-config-src/` as single source of truth, symlinked into `~/.cursor/` via `bootstrap.sh`, with templates, migrated ExpertX skills, agents, rules, and initial pipeline directories.

## Agent
agents/workspace-organisation.md

## Inputs
- Templates from `/iridisfs/ddnb/jlw/_tmp_templates/` (PROMPTING_RULES, ADR/AGENT/SKILL/SPEC templates)
- Existing skills under `~/.claude/skills/Expert*/` and `IridisApptainer/`
- Existing agents under `/iridisfs/ddnb/jlw/.cursor/agents/`
- ExpertRouter promoted to `agents/expert-router.md`

## Steps
1. Create directory structure: `templates/`, `skills/`, `agents/`, `rules/`, `pipeline/{specs,prompt-trail,adrs}/`.
2. Copy templates verbatim into `templates/` and `PROMPTING_RULES.md` to repo root.
3. Migrate ExpertX/IridisApptainer supporting files (`knowledge/`, `concepts/`, `literature-index.md`); reshape each `SKILL.md` to SKILL_TEMPLATE format.
4. Write `agents/expert-router.md`, `skills/NextflowWorkdirSafety/SKILL.md`, `rules/hpc-iridis-conventions.mdc`.
5. Write `README.md` and idempotent `bootstrap.sh`.
6. Run `bootstrap.sh`; verify symlinks resolve into `~/cursor-config-src/`.
7. `git init` and initial commit.

## Acceptance criteria
- All directories in README layout exist.
- `templates/` contains four template files verbatim (byte-identical to source).
- Every `skills/*/SKILL.md` exists (14 skills).
- `agents/expert-router.md`, `agents/slurm-manager.md`, `agents/workspace-organisation.md` present.
- `rules/hpc-iridis-conventions.mdc` has `alwaysApply: true`.
- `bootstrap.sh` runs cleanly (exit 0, idempotent on re-run).
- `ls -la ~/.cursor/skills/ ~/.cursor/agents/ ~/.cursor/rules/` shows symlinks pointing to `~/cursor-config-src/`.
- Git repo initialized with bootstrap commit.

## Effort hint
medium

## Prompt trail
prompt-trail/20260709_222108_bootstrap-repo.md
