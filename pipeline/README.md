# Framework pipeline (cursor-config-src)

This `pipeline/` directory tracks **changes to the agentic framework itself** (bootstrap, skill migrations, rule additions) — not day-to-day scientific project work.

| Subdir | Purpose |
|--------|---------|
| `specs/` | Framework steps (e.g. `00_bootstrap_repo.md`) |
| `prompt-trail/` | Reasoning log for framework steps |
| `adrs/` | Architecture decisions about the framework |

## Project-specific pipeline

Scientific projects (e.g. `kitsune_labs/`, `deltaTE/`) get their **own** `pipeline/` tree inside the project repo. Use `skills/ProjectPipelineSetup/SKILL.md` to scaffold it.

Do not put project specs here unless the change is to `cursor-config-src` itself.
