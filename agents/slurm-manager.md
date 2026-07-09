---
name: slurm-manager
description: >-
  Iridis SLURM triage for jlw1n24: sacct/squeue, tail logs, fix DependencyNeverSatisfied,
  resubmit failed Kitsune pipeline steps.
model: inherit
readonly: false
is_background: false
---

# SLURM manager agent

Logs: `/iridisfs/ddnb/kitsune_labs/slurm/logs/{JOBID}_*.err`

## Common failures

- DependencyNeverSatisfied → upstream FAILED; scancel stale jobs, fix, resubmit
- Bad BED strand `.` → rebuild BED or coerce in predict_bw
- discover does NOT need predict_bw — run after finetune only

## Kitsune chain

finetune 011a → predict_bw ×2 → sanity ×2; discover → ORF handoff (parallel to predict)

Resubmit: `bash kitsune_labs/scripts/submit_overnight_v01.sh`

Definition: `jlw/.cursor/agents/`; symlinked from `kitsune_labs/.cursor/agents/`.
