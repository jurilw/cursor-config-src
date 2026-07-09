---
name: NextflowWorkdirSafety
description: Verify safe deletion of duplicated or nested Nextflow working directories without breaking live SLURM-submitted sessions. USE WHEN cleaning up nested workDir trees, deduplicating Nextflow output folders, or before rm -rf on any path containing .nextflow* or work/. Do NOT auto-attach — invoke explicitly when workdir cleanup is in scope.
---

## Purpose
Verify that a duplicated or nested Nextflow working directory can be removed without terminating an active pipeline run or invalidating a live `-resume` cache.

## Preconditions
- Candidate deletion path identified (nested `work/`, duplicate `workDir`, or stale project copy).
- Access to the host where the pipeline was launched (Iridis login or compute node as appropriate).
- `squeue -u $USER` available to list active SLURM jobs.
- Path to `.nextflow.log` (or project launch directory) for the run in question.

## Procedure
1. **Check SLURM:** `squeue -u $USER` — confirm no RUNNING/PENDING job references this pipeline or its launch directory.
2. **Check Nextflow log:** `grep -E 'executor >|Submitted process|Workflow completed|ERROR|Killed' .nextflow.log | tail -30` — confirm no RUNNING processes for the target workDir.
3. **If consolidating duplicates:** use `rsync -a --ignore-existing <source>/ <canonical>/` to merge unique files into the canonical workDir without overwriting newer outputs.
4. **Dry-run diff:** `rsync -a --ignore-existing --itemize-changes --dry-run <source>/ <canonical>/` — review `>f+++++++++` / `*deleting` lines; abort if unexpected diffs.
5. **Verify canonical still resumes:** from the launch directory, `nextflow run <entry> -resume -preview` (or a dry `-check` if supported) to confirm cache paths resolve.
6. **Delete only after steps 1–5 pass:** `rm -rf <nested-or-duplicate-path>`.

## Verification
- `squeue` shows no active jobs for this pipeline.
- `.nextflow.log` shows no RUNNING executor tasks tied to the target path.
- `rsync --itemize-changes --dry-run` shows only expected missing files copied, no overwrites of newer artifacts.
- `-resume -preview` (or equivalent) succeeds against the canonical workDir.

## Failure modes
- **Deleting workDir under an active session:** kills running tasks; SLURM jobs may fail or leave orphaned processes.
- **`-resume` cache invalidation from path changes:** moving or renaming the launch directory or workDir breaks Nextflow's resume hashes — always resume from the original launch path or accept a full rerun.
- **Nested workDir confusion:** a subdirectory `work/` inside another `work/` often means a pipeline was launched from the wrong cwd — fix launch path before cleanup, not after.
- **`rsync` without `--ignore-existing`:** overwrites newer outputs in the canonical tree.

## Knowledge references
- (incident-derived — no external corpus; pair with `skills/ExpertBioinformatics/SKILL.md` for pipeline context)
