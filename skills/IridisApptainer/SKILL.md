---
name: IridisApptainer
description: Canonical command forms and reproducible workflows for Apptainer containers on Iridis X HPC. USE WHEN the user mentions apptainer, singularity, SIF, container exec, --unsquash, --bind, SLURM submission, sbatch on Iridis, fusermount errors, or staging data for containerized jobs. Auto-loads guard rails so we don't repeat the squashfuse / missing-bind / stale-config mistakes. HPC is now the primary development environment (not VPS).
---

## Purpose
Canonical Apptainer/Singularity command forms and reproducible container workflows on Iridis X HPC (not DGX — use Docker/venv there).
## Preconditions
- Apptainer module loaded: `module load apptainer`.
- SIF path and bind mounts identified for all paths outside cwd.
- SLURM script includes `#SBATCH --nodes=1` and `--ntasks-per-node=1`.
- Dependencies and data staged before sbatch (compute nodes have no internet).

## Procedure
- 1. Default exec form: `apptainer exec --unsquash --bind /iridisfs/ddnb/jlw <SIF> ...` (`--unsquash` BEFORE SIF path).
- 2. For SLURM: see `slurm-workflow.md` and `canonical-commands.md`.
- 3. Test on login node before burning compute slots.
- 4. On errors: consult `troubleshooting.md`.
- 5. For DGX/OpenShell: switch to Docker/venv — Apptainer is Iridis-specific.

## Verification
- Container command exits 0 and output files appear at expected bind-mounted paths.
- No `squashfuse_ll` / `fusermount` errors.

## Failure modes
- Missing `--unsquash` → fusermount failure.
- Missing `--bind` for paths outside cwd → file not found inside container.
- Missing `#SBATCH --nodes=1` → instant submission failure.
- Reference to `dgx-workflow.md` in old SKILL — file is `vps-hpc-workflow.md` here.

## Knowledge references
- `canonical-commands.md`
- `slurm-workflow.md`
- `troubleshooting.md`
- `vps-hpc-workflow.md`
