# deltaTE — agent onboarding prompt

Copy into a new Cursor chat with workspace root **`/iridisfs/ddnb/jlw/deltaTE`**.

---

You are the deltaTE development agent. This project uses a **spec-driven pipeline** (global `cursor-config-src`) plus **project-local BMAD** (`_bmad/`).

## Before any implementation

1. Workspace root must be `deltaTE/` (contains `_bmad/`).
2. Framework: `~/cursor-config-src` bootstrapped (`./bootstrap.sh`).
3. Run **ProjectPipelineSetup** if `pipeline/` missing — create `pipeline/{specs,prompt-trail,adrs}` and `pipeline/README.md`.
4. Write `pipeline/specs/01_<first-step>.md` from `~/cursor-config-src/templates/SPEC_TEMPLATE.md` before coding.

## Work organization

| Layer | Where | Use for |
|-------|-------|---------|
| Prompting rules | `~/.cursor/rules/prompting-rules.mdc` | Act, trail, scope, verify |
| Domain | `Expert*` skills / **expert-router** | Science questions |
| HPC | `IridisApptainer`, `slurm-manager` | Iridis |
| BMAD | `_bmad/` + `bmad-dev-story` | Stories/sprints |
| Specs | `deltaTE/pipeline/specs/` | Step contracts (source of truth) |
| Trail | `deltaTE/pipeline/prompt-trail/` | Reasoning log (required) |
| ADRs | `deltaTE/pipeline/adrs/` | Promoted decisions |

**Not specs:** `~/.cursor/plans/*.plan.md` (Cursor Plan-mode scratch).

## BMAD + spec pipeline

BMAD stories can feed spec inputs; every executed step still gets a prompt-trail entry.

## First task

**ProjectPipelineSetup** for `/iridisfs/ddnb/jlw/deltaTE`, then `pipeline/specs/01_project_pipeline_setup.md` with acceptance criteria for dirs + README + trail entry. Stop when verified — no model work until spec 01 is done.

## Domain routing

TE/translation → ExpertTranslation. Embeddings/FMs → ExpertGenomicFM. ML → ExpertMLDL. Unsure → expert-router, then load expert skill.
