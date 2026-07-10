# spec — 01_framework_prompting_rules_and_project_setup

## Goal
Close gaps in the framework: always-on prompting rules in `~/.cursor/rules/`, document `~/.cursor/plans/` vs project `pipeline/`, add `ProjectPipelineSetup` skill and framework pipeline README.

## Agent
agents/workspace-organisation.md

## Inputs
- User feedback on missing prompting rules in rules/
- `PROMPTING_RULES.md` (repo root)
- `templates/SKILL_TEMPLATE.md`

## Steps
1. Add `rules/prompting-rules.mdc` with `alwaysApply: true`.
2. Add `skills/ProjectPipelineSetup/SKILL.md`.
3. Add `pipeline/README.md` and `pipeline/adrs/.gitkeep`.
4. Update `README.md` with plans vs pipeline distinction.
5. Re-run `bootstrap.sh`; verify `prompting-rules.mdc` symlinked.
6. Commit and push to GitHub.

## Acceptance criteria
- `~/.cursor/rules/prompting-rules.mdc` symlinks to `cursor-config-src/rules/prompting-rules.mdc`.
- `skills/ProjectPipelineSetup/SKILL.md` exists.
- `pipeline/README.md` explains framework vs project pipeline.
- README documents that `~/.cursor/plans/` is Cursor Plan mode, not spec-driven pipeline.
- Changes pushed to `github.com/jurilw/cursor-config-src`.

## Effort hint
low

## Prompt trail
prompt-trail/20260710_155200_framework-prompting-rules-and-project-setup.md
