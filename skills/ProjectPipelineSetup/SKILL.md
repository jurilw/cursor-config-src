---
name: ProjectPipelineSetup
description: Scaffold a project-local spec-driven pipeline (pipeline/specs, prompt-trail, adrs) in a scientific project repo, wired to cursor-config-src templates and PROMPTING_RULES. USE WHEN starting a new project, onboarding an existing repo to the framework, or the user asks where project specs/ADRs/prompt-trails should live.
---

## Purpose
Create `pipeline/{specs,prompt-trail,adrs}/` inside a **project git repo** so that project's work follows the spec-driven framework, separate from the framework repo (`~/cursor-config-src`).

## Preconditions
- `~/cursor-config-src` cloned and `./bootstrap.sh` run (skills/agents/rules symlinked).
- Target project path identified (e.g. `/iridisfs/ddnb/kitsune_labs`, `/iridisfs/ddnb/jlw/Projects/foo`).
- Project is or will be a git repo.
- `cursor-config-src` templates available at `~/cursor-config-src/templates/`.

## Procedure
1. **Confirm scope:** framework changes → `~/cursor-config-src/pipeline/`. Project work → `<project>/pipeline/`.
2. **Create directories** in the project repo:
   ```bash
   PROJECT=/path/to/your/project
   mkdir -p "$PROJECT/pipeline"/{specs,prompt-trail,adrs}
   ```
3. **Add a pointer file** at `$PROJECT/pipeline/README.md`:
   - State project name and that specs follow `PROMPTING_RULES.md` from `~/cursor-config-src`.
   - Link framework templates: `~/cursor-config-src/templates/{SPEC,AGENT,SKILL,ADR}_TEMPLATE.md`.
4. **Write the first spec** `$PROJECT/pipeline/specs/01_<first-step>.md` from `templates/SPEC_TEMPLATE.md`:
   - Goal, Agent (`~/cursor-config-src/agents/...` or a project-local agent if needed), Inputs, Steps, Acceptance criteria, Effort hint.
   - Prompt trail path: `pipeline/prompt-trail/<YYYYMMDD_HHMMSS>_<step>.md`.
5. **Write the matching prompt-trail entry** when executing step 01 (per prompting rule 2).
6. **Optional:** add `$PROJECT/.cursor/rules/` only for rules that apply to this project alone — prefer shared rules in `cursor-config-src/rules/` when the convention is universal.
7. **Do not** confuse with `~/.cursor/plans/` — that is Cursor Plan-mode scratch space (ephemeral, hash-suffixed filenames). Project specs live in `<project>/pipeline/specs/`.

## Verification
- `test -d "$PROJECT/pipeline/specs" && test -d "$PROJECT/pipeline/prompt-trail" && test -d "$PROJECT/pipeline/adrs"` exits 0.
- At least one spec exists with Agent, Acceptance criteria, and Prompt trail fields filled.
- `pipeline/README.md` distinguishes project pipeline from `~/cursor-config-src/pipeline/`.

## Failure modes
- Putting project specs in `cursor-config-src/pipeline/` — pollutes the shared framework repo.
- Using `~/.cursor/plans/*.plan.md` as the spec source of truth — plans are Cursor-internal, not versioned project contracts.
- Skipping prompt-trail entries — breaks rule 2 and ADR promotion path.
- Creating project-local copies of templates instead of referencing `cursor-config-src/templates/` — causes drift.

## Knowledge references
- `~/cursor-config-src/README.md`
- `~/cursor-config-src/PROMPTING_RULES.md`
- `~/cursor-config-src/templates/SPEC_TEMPLATE.md`
- `~/cursor-config-src/pipeline/specs/00_bootstrap_repo.md` (framework example)
