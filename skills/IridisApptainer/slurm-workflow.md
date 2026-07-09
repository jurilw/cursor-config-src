# SLURM workflow — Iridis X

## Mandatory `#SBATCH` lines (Iridis X policy)

Every `sbatch` script **must** include these, or submission fails immediately:

```
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
```

Typical error if omitted:

```
sbatch: error: You didn't request a number of nodes, this is a mandatory flag please include #SBATCH --nodes= in your script
```

This applies to:
- `.sbatch` files
- `sbatch --wrap="..."` one-liners (pass `--nodes=1 --ntasks-per-node=1` on the CLI)

## Minimal GPU finetune template

```
#!/bin/bash
#SBATCH --job-name=<NAME>
#SBATCH --partition=l40,a100,quad_h200,l4
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=96G
#SBATCH --time=12:00:00
#SBATCH --output=<LOGDIR>/%j_<NAME>.out
#SBATCH --error=<LOGDIR>/%j_<NAME>.err

set -euo pipefail
module load apptainer 2>/dev/null || true

apptainer exec --unsquash --nv --no-home \
    --bind /iridisfs:/iridisfs \
    --cleanenv \
    <SIF> \
    <COMMAND>
```

## Pre-submit checklist

1. `#SBATCH --nodes=1` and `#SBATCH --ntasks-per-node=1` present
2. Log paths under `/iridisfs/...` (not `$HOME`)
3. `module load apptainer` before `apptainer exec`
4. `--unsquash` before SIF path
5. `--bind /iridisfs:/iridisfs` (or narrower project bind) for data outside cwd
6. Login-node smoke: `apptainer exec --unsquash ... python -m <module> --help`

## Dependency chains

```
JOB_A=$(sbatch --parsable script_a.sbatch)
JOB_B=$(sbatch --parsable --dependency=afterok:$JOB_A script_b.sbatch)
```

## Anti-patterns

- Omitting `--nodes=1` (submission rejected on Iridis X)
- `sbatch --wrap` without `--nodes=1`
- `--partition=amd` only when using `--unsquash` (hang risk; list GPU partitions first)
