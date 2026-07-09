# VPS ↔ HPC reproducible workflow

## Setup

- **VPS** = `juri@51.77.146.49`, repo at `/home/juri/Projects/delta-te/`. Has internet. Light Python + a `.venv-labels/` with numpy/pandas/pydeseq2 for label derivation. NO apptainer runtime, NO heavy ML stack.
- **HPC (Iridis X)** = `/iridisfs/ddnb/jlw/deltaTE/`. Login node has internet, compute nodes do NOT. All heavy work runs in `containers/deltate-ml_2.2.sif`.

**VPS is source of truth.** Edits live on VPS, get pushed to HPC. NEVER edit on HPC. The drift between VPS and HPC config is what caused the v1 train to fail with a stale `labels_tsv` path.

## Direction

rsync runs FROM HPC login node, pulling FROM VPS. Reason: the user's ssh key chain works in that direction by default.

## Standard sync recipe (pull from VPS to HPC)

```
rsync -avz juri@51.77.146.49:/home/juri/Projects/delta-te/training/config.yaml /iridisfs/ddnb/jlw/deltaTE/training/
rsync -avz juri@51.77.146.49:/home/juri/Projects/delta-te/training/run_v1_pool.sh juri@51.77.146.49:/home/juri/Projects/delta-te/training/run_v1_train.sh /iridisfs/ddnb/jlw/deltaTE/training/
```

For the project's full v1 sync, use `scripts/rsync_v1_labels_to_hpc.sh` — it pulls labels + derivation scripts + config + launch scripts + verify_embedding_index.py in one go. Run from HPC login node:

```
bash /iridisfs/ddnb/jlw/rsync_v1_labels_to_hpc.sh
```

## Pre-sbatch checklist

1. ☐ Did I edit any file on VPS that this job reads? → rsync first.
2. ☐ Did I edit `training/config.yaml` on VPS? → rsync first.
3. ☐ Did I add a new launch script on VPS? → rsync first.
4. ☐ Are all input files (labels, embeddings, weights) staged on HPC under `/iridisfs/ddnb/jlw/`?
5. ☐ Does the canonical apptainer command (`--unsquash --bind /iridisfs/ddnb/jlw`) appear in the SLURM script?
6. ☐ Does the SLURM partition include at least one of `l4,a100` (not `amd` alone)?
7. ☐ Have I done a 30-second login-node `--help` smoke test of the script first?

If any answer is "no" or "not sure", do not sbatch yet.

## Backporting HPC fixes to VPS

When a sub-agent on HPC fixes something (debug session, edits a script in place), the canonical recovery is to rsync HPC → VPS so VPS becomes truth again:

```
# Run from HPC login node:
rsync -avz scripts/verify_embedding_index.py juri@51.77.146.49:/home/juri/Projects/delta-te/scripts/
rsync -avz tests/ juri@51.77.146.49:/home/juri/Projects/delta-te/tests/
```

This is the only acceptable HPC→VPS rsync direction case. Any other "fix it on HPC and stay there" pattern violates the source-of-truth rule.

## Cache hits in pooling

`01_pool_embeddings.py` skips models whose pooled `.npy` already exists in the output dir — even if the H5 has changed. If you regenerate an embedding H5 and need to re-pool: delete the corresponding `.npy` first, OR use a different `output_dir`.

## Output paths

- Pooled `.npy`: `${BASE_DIR}/training/results/pooled/<strategy>/{model}.npy` and `{model}_gene_ids.npy`
- Experiment results: `${BASE_DIR}/training/results/experiments/<experiment_name>/`
  - `summary.csv`, `full_results.json`, `predictions/`, `models/`
- Logs: `${BASE_DIR}/training/results/logs/<jobname>_<jobid>.{out,err}`

Never write outputs to `$HOME` on Iridis (small quota). Always under `/iridisfs/ddnb/jlw/`.
