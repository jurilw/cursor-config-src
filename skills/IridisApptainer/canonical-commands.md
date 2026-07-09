# Canonical Apptainer command forms — Iridis X

## Minimal exec (login or compute)

```
module load apptainer
apptainer exec --unsquash --bind /iridisfs/ddnb/jlw <PATH_TO_SIF> python <SCRIPT> <ARGS>
```

Rules:
- `module load apptainer` first — not in default PATH on Iridis X.
- `--unsquash` BEFORE the SIF. Always.
- `--bind /iridisfs/ddnb/jlw` so the user's project area + `_archive/` is visible. Widen to `/iridisfs` only if a script reads another user's files.
- The SIF path comes immediately before the program to run.

## Full exec used inside SLURM scripts on this project

```
apptainer exec --unsquash --no-home --bind /iridisfs/ddnb/jlw --env "PATH=/opt/conda/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" --env "HOME=${TRAINING_DIR}/.cache" --env "XDG_CACHE_HOME=${TRAINING_DIR}/.cache" "${CONTAINER}" /opt/conda/bin/python3 <SCRIPT> <ARGS>
```

Why each flag:
- `--no-home`: don't auto-mount the host `$HOME` (avoids leaking host pip/conda installs into the container).
- `--env PATH=...`: explicit conda PATH; some nodes don't inherit container PATH otherwise.
- `--env HOME=` and `--env XDG_CACHE_HOME=`: redirect HuggingFace/torch caches into the project tree so they persist across runs and are reproducible. NOTE: Iridis sometimes prints "HOME override not permitted" — that's an informational warning; the script still runs because subsequent --env values apply within the container's shell.
- `/opt/conda/bin/python3`: explicit interpreter path inside the container; bypasses any host-side python that might leak in.

## SLURM header that works on Iridis X

```
#!/bin/bash
#SBATCH --job-name=<NAME>
#SBATCH --output=/iridisfs/ddnb/jlw/deltaTE/training/results/logs/<NAME>_%j.out
#SBATCH --error=/iridisfs/ddnb/jlw/deltaTE/training/results/logs/<NAME>_%j.err
#SBATCH --partition=l4,a100,amd
#SBATCH --exclude=ruby071,cotton02
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=<N>
#SBATCH --mem=<N>G
#SBATCH --time=<HH:MM:SS>
```

Hard rules:
- **`--nodes=1` and `--ntasks-per-node=1` are mandatory on Iridis X.** Without `#SBATCH --nodes=1`, `sbatch` rejects the job before it enters the queue. Same for `sbatch --wrap`: pass `--nodes=1 --ntasks-per-node=1` on the CLI.
- `--partition=l4,a100,amd` (NOT `amd` alone). AMD nodes can hang on `--unsquash`. Listing l4/a100 first lets the scheduler pick a non-hanging node.
- `--exclude=ruby071,cotton02` — both have broken LDAP sync. NEVER exclude `cotton01` (the L4 GPU partition becomes unsatisfiable).
- For pooling-style jobs (read big H5s, lots of pandas): `--mem=220G --cpus-per-task=64`.
- For training-style jobs (shallow learners, in-memory NumPy): `--mem=128G --cpus-per-task=32` is plenty.
- For long-context FM inference (Evo2): `--mem=200G --cpus-per-task=32` minimum, GPU partition required.

## Dependency chain (pool → train)

```
POOL_JOB=$(sbatch --parsable training/run_v1_pool.sh)
echo "Pool: $POOL_JOB"
TRAIN_JOB=$(sbatch --parsable --dependency=afterok:$POOL_JOB training/run_v1_train.sh)
echo "Train (waits on pool): $TRAIN_JOB"
squeue -u $USER
```

`afterok` only runs train if pool exits 0. Use `afterany` if you want train to run regardless (rare — usually you want the gate).

## Login-node sanity check (always do this before sbatch)

```
module load apptainer
apptainer exec --unsquash --bind /iridisfs/ddnb/jlw <SIF> python <SCRIPT> --help
```

If `--help` fails on login, sbatch will fail on compute. Catches missing imports, broken paths, missing files. ~30s cost saves hours of queue waste.

## Anti-patterns (do NOT do)

- `apptainer exec <SIF> --unsquash python ...` — `--unsquash` is being passed to python.
- `apptainer exec <SIF> python ...` (no `--unsquash`) — fusermount error, instant failure.
- `--partition=amd` only — risk of `--unsquash` hang.
- `APPTAINER_TMPDIR=/iridisfs/...` — that filesystem is `noexec`; binaries extracted there can't run.
- Editing config/script directly on HPC — VPS source-of-truth rule, drift will happen.
