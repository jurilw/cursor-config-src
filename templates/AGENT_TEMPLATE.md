# agent.md — <agent-name>

## Role
One-sentence description of what this agent is responsible for
(e.g. "Runs NTv3 fine-tuning and reports evaluation metrics").

## Executor
- Model/tool: hermes | openclaw
- Effort default: low | medium | high

## Required skills
- skills/<skill-1>.md
- skills/<skill-2>.md

## Scope
- Allowed to read/write: sandbox/<subdir>/
- Allowed to call: <specific scripts, e.g. scripts/run_finetune.sh>
- NOT allowed to: modify specs/, touch other projects in $HOME, push to HPC
  without an explicit spec instruction.

## Inputs (from spec)
- <what the calling spec must provide>

## Outputs
- <artifacts this agent must produce, and where>

## Prompting rules
Follow /PROMPTING_RULES.md. In particular for this agent:
- <any agent-specific interpretation of act/reason/scope/effort/evidence>
