# prompt-trail — 20260710_155200_framework-prompting-rules-and-project-setup

**Spec:** pipeline/specs/01_framework_prompting_rules_and_project_setup.md

## Reasoning

**Why prompting rules were not in `~/.cursor/rules/`:** `bootstrap.sh` only symlinks `rules/*.mdc`. `PROMPTING_RULES.md` lived at repo root — agents were told to follow it, but Cursor never auto-loaded it. Fix: `rules/prompting-rules.mdc` with `alwaysApply: true`, canonical copy still at `PROMPTING_RULES.md`.

**Why `~/.cursor/plans/` is cluttered:** That directory is **Cursor Plan mode** internal storage, not part of `cursor-config-src`. Filenames like `embedding_extraction_pipeline_97dcecb6.plan.md` are human slug + 8-char hash (Cursor dedup ID). Safe to archive/delete stale plans; they are not the spec-driven pipeline. Project contracts belong in `<project>/pipeline/specs/`.

**Project pipeline placeholders:** Framework repo has `pipeline/{specs,prompt-trail,adrs}` for meta-work (bootstrap, framework changes). Scientific projects need the same structure **inside the project repo** — added `ProjectPipelineSetup` skill to scaffold it.

## Evidence
- `bootstrap.sh` line 31-32: only `*.mdc` linked to rules.
- `ls ~/.cursor/plans/` — `.plan.md` suffix, hash suffixes, not in git.
