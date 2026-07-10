# Pipeline Overview

Portable source of truth for Cursor skills, agents, rules, and the spec-driven development pipeline. Symlink into `~/.cursor/` via `bootstrap.sh` — never edit `~/.cursor/` directly.

## Two different "pipeline" locations

| Location | What it is |
|----------|------------|
| `~/cursor-config-src/pipeline/` | **Framework meta-pipeline** — changes to this repo (bootstrap, skill migrations, rule updates). See `pipeline/README.md`. |
| `<project>/pipeline/` | **Project pipeline** — specs, prompt-trails, ADRs for a scientific project. Scaffold with `skills/ProjectPipelineSetup/SKILL.md`. |
| `~/.cursor/plans/*.plan.md` | **Not our pipeline** — Cursor Plan mode scratch files (ephemeral, hash-suffixed names). Do not use as spec source of truth. Archive or delete stale plans freely. |

## Rules (always-on via bootstrap)

`bootstrap.sh` symlinks `rules/*.mdc` into `~/.cursor/rules/`:

- `prompting-rules.mdc` — the five PROMPTING_RULES (canonical text also at `PROMPTING_RULES.md`)
- `hpc-iridis-conventions.mdc` — Iridis X HPC conventions

## Structure
- `/pipeline/specs/`        — step-by-step specs; each references required agent.md
- `/agents/`                — agent.md files; each references required skill.md files
- `/skills/`                — skill.md files; reusable capability definitions
- `/pipeline/prompt-trail/` — chronological log of prompts + reasoning per step
- `/pipeline/adrs/`         — Architecture Decision Records (promoted from prompt-trail)
- `/rules/`                 — always-on or agent-requested Cursor rules (kept minimal by design)
- `/templates/`             — canonical templates for specs, agents, skills, ADRs

## Flow
1. Spec defines a step and points to the agent(s)/skill(s) needed.
2. Agent executes per the 5 prompting rules (see PROMPTING_RULES.md).
3. Reasoning + evidence are logged in the prompt trail.
4. Significant decisions get promoted to an ADR.
5. README stays the map — not the territory.

## Iteration model
This repo is a living system, not a one-time scaffold. Periodically (per project
milestone, or when a recurring pattern emerges across 2+ specs), do a review pass:
- New reusable capability discovered → add skills/<name>/SKILL.md from templates/SKILL_TEMPLATE.md
- New recurring worker role needed → add agents/<name>.md from templates/AGENT_TEMPLATE.md
- New always-relevant convention (not a one-off) → add/edit a .mdc in rules/
- One-off incident worth remembering but not always-on → add as a dormant skill, NOT a rule
- Completed step with a decision worth preserving → promote prompt-trail entry to pipeline/adrs/
See PROMPTING_RULES.md rule 3 for scope discipline when doing this — review-pass edits
to skills/agents/rules are themselves a step and should get their own spec + prompt-trail entry.

## Bootstrap

```bash
cd ~/cursor-config-src
./bootstrap.sh
ls -la ~/.cursor/skills/ ~/.cursor/agents/ ~/.cursor/rules/
```

Set `CURSOR_CONFIG_SRC` or `CURSOR_HOME` to override default paths.
Set `BMAD_ROOT` to override BMAD skill source (default `/iridisfs/ddnb/jlw/_bmad`).

`./bootstrap.sh` also runs `./bootstrap-bmad.sh` when present (symlinks 9 dev BMAD skills).
BMAD is **not** a Cursor plugin — do not point Customize at `_bmad/`; it has no `marketplace.json`.

## Skills: are they automatically callable?

Skills under `~/.cursor/skills/` (after bootstrap) appear in the agent's **available skills** list.
The agent loads a skill when your message matches its `description` frontmatter, or when you name it
(e.g. "use ProjectPipelineSetup", "bmad dev this story").

They are **not** slash commands. Mention the skill or its trigger words explicitly for reliable invocation.

`~/.cursor/skills-cursor/` is Cursor-managed built-ins (separate from this repo).

## Layout

```
~/cursor-config-src/
├── README.md
├── PROMPTING_RULES.md
├── bootstrap.sh
├── templates/
│   ├── ADR_TEMPLATE.md
│   ├── AGENT_TEMPLATE.md
│   ├── SKILL_TEMPLATE.md
│   └── SPEC_TEMPLATE.md
├── skills/
│   ├── ExpertAIEng/SKILL.md
│   ├── ExpertBioinformatics/SKILL.md
│   ├── ExpertCheminformatics/SKILL.md
│   ├── ExpertCompBio/SKILL.md
│   ├── ExpertGenomicFM/SKILL.md
│   ├── ExpertImmunology/SKILL.md
│   ├── ExpertMLDL/SKILL.md
│   ├── ExpertMultiomics/SKILL.md
│   ├── ExpertNeuroscience/SKILL.md
│   ├── ExpertRNAbio/SKILL.md
│   ├── ExpertStats/SKILL.md
│   ├── ExpertTranslation/SKILL.md
│   ├── IridisApptainer/SKILL.md
│   ├── NextflowWorkdirSafety/SKILL.md
│   ├── ProjectPipelineSetup/SKILL.md
│   └── BmadWorkflow/SKILL.md
├── prompts/
│   └── deltate-project-onboarding.md
├── agents/
│   ├── expert-router.md
│   ├── slurm-manager.md
│   └── workspace-organisation.md
├── rules/
│   ├── prompting-rules.mdc
│   └── hpc-iridis-conventions.mdc
└── pipeline/
    ├── README.md
    ├── specs/
    ├── prompt-trail/
    └── adrs/
```
