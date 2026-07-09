# Known errors and fixes — Apptainer / Iridis X

## "fuse: failed to exec fusermount"

```
FATAL: container creation failed: image driver mount failure: image driver squashfuse_ll instance exited with error: squashfuse_ll exited: fuse: failed to exec fusermount: No such file or directory
```

**Cause:** `--unsquash` not passed.
**Fix:** Add `--unsquash` BEFORE the SIF path. Every node, every call.

## "FATAL: container creation failed" with `--unsquash` flag in wrong place

`--unsquash` after the SIF path is parsed as an argument to the program inside the container. Apptainer then tries to run with squashfs mode and fails.
**Fix:** Move `--unsquash` to BEFORE the `<SIF>` path.

## "MISSING" report from a script that reads `/iridisfs/...`

```
MISSING /iridisfs/ddnb/jlw/_archive/...
```

But the file exists from outside the container.
**Cause:** Apptainer auto-binds only the cwd. Sibling paths under `/iridisfs/` are not visible inside.
**Fix:** Add `--bind /iridisfs/ddnb/jlw` (or wider `--bind /iridisfs` if reading another user's area).

## "FileNotFoundError" on a path that's correct on VPS

```
FileNotFoundError: '/iridisfs/ddnb/jlw/deltaTE/training/<file>'
```

**Cause #1:** stale config or script on HPC. VPS was edited but no rsync.
**Cause #2:** path uses `${base_dir}` placeholder that wasn't expanded.
**Fix:** Run the project rsync (`scripts/rsync_v1_labels_to_hpc.sh`), or rsync the specific file. Then resubmit.

## "HOME override not permitted"

```
INFO:    Apptainer: HOME override not permitted
```

**Cause:** Iridis X policy. Informational, not fatal — the rest of the `--env` block still applies, the script still runs.
**Fix:** Ignore. Don't try to work around it; the `XDG_CACHE_HOME` redirect still works for HuggingFace / torch caches.

## OOM during `--unsquash` extraction

Large SIFs (>10 GB) need RAM headroom for the squashfs-to-sandbox extraction.
**Fix:** Bump `--mem` to 128G or 200G. Do NOT set `APPTAINER_TMPDIR=/iridisfs/...` — that filesystem is `noexec` and the extracted binaries can't run.

## "Converting SIF file to temporary sandbox..." hangs forever on AMD

**Cause:** AMD partition has known fuse-related stalls during unsquash.
**Fix:** `--partition=l4,a100,amd` so the scheduler can pick a non-AMD node when possible. AMD as fallback only.

## Job never starts, queue says "BadConstraints"

**Cause:** `--exclude=cotton01` or `--exclude=cotton[01-02]` was set. Cotton01 is the only L4 GPU node — excluding it makes l4/a100 partitions unsatisfiable.
**Fix:** `--exclude=ruby071,cotton02` only. Cotton01 must remain available.

## "executable file not found in $PATH" inside container

**Cause:** Apptainer didn't inherit the container's conda PATH on this node.
**Fix:** Add `--env "PATH=/opt/conda/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"` to the exec call.

## Pooling reports "5 genes × N features" or some tiny number

**Cause:** `data/transcripts.tsv` on HPC is the dry-run sample (5 rows), not the full transcript table.
**Fix:** Stage the full transcript table from VPS or generate it. Check that `data/human_mRNA_space_separated.txt` exists on HPC before pooling. Hand-crafted features are the only consumer; if you skip handcrafted in `02_train.py`, this warning is benign.

## `sbatch: You didn't request a number of nodes`

```
sbatch: error: You didn't request a number of nodes, this is a mandatory flag please include #SBATCH --nodes= in your script
```

**Cause:** Iridis X requires an explicit node count on every submission.
**Fix:** Add `#SBATCH --nodes=1` and `#SBATCH --ntasks-per-node=1` to the script header. For `sbatch --wrap`, add `--nodes=1 --ntasks-per-node=1` to the CLI flags.

## Container PoC works once, then breaks next session

**Cause:** Some container has an empty `transformer-engine` meta package (Evo2's known issue).
**Fix:** Rebuild container or `pip uninstall transformer-engine` inside the container build.
