# delta-te ML notes (Atta's lens)

## Two-stage training plan

### Stage 1: Self-supervised pretraining on the transcriptome
- **Data**: GENCODE basic mature transcripts. ~100k–200k transcripts × ~2 kb median = ~3–5 × 10⁸ nucleotides per genome. Cross-species pretraining brings this to ~10¹⁰.
- **Objective**: span corruption with mixed mask spans. Curriculum from short to long spans.
- **Architecture**: SSM-based backbone (see Evo's notes). 50–500M params is plenty for v0; the data isn't enormous.
- **Compute**: a single 8×A100 node for a couple of weeks should be enough for a 100M-param v0 model. Anything bigger needs HPC time.

### Stage 2: Supervised fine-tuning on TE labels
- **Data**: the per-transcript TE matrix from Genny's pipeline, plus context vectors.
- **Architecture**: frozen or lightly-fine-tuned backbone + small TE head + context conditioning.
- **Loss**: MSE on log2 TE plus an auxiliary distributional loss (NLL of a Gaussian or quantile loss for uncertainty). Optionally a per-nt occupancy auxiliary loss if you have the data.
- **Validation**: held-out *transcripts* (not random examples) — otherwise the model leaks via paralogs. Held-out cell types if you want to claim cross-context generalization.

## What Atta will nag you about
- **No leakage** between pretraining and fine-tuning splits. Held-out transcripts must be *fully held out* including their paralogs and any sequence-similar relatives.
- **Calibration**: never quote a predicted TE without an uncertainty.
- **Baselines**: a simple linear model on hand-crafted features (Kozak score, uORF count, codon adaptation index, ΔG of 5′ UTR) **must** be in the comparison. If your fancy model doesn't beat it, you have a bug or a ceiling.
- **Ablation matrix**: backbone × objective × context conditioning method × output head. Pick the smallest 2×2×2×2 that answers the question.
- **Seeds**: minimum three. Report mean ± std on every number.
- **Compute reporting**: every model in the paper gets a row in a "compute used" table.

## Compute reality check
The user is at Southampton (Iridis HPC). Realistic budget for a PhD project:
- A few thousand A100/V100 hours total over the project lifetime.
- Single 8×GPU node bookable for ~1 week stretches.
- Fits a 100M-param v0 model trained for 2–3 weeks. Stretch goal: 500M–1B params with longer training.
- Anything beyond 1B needs justification or a collaboration.

## Reproducibility
- Every run logged to W&B (or equivalent).
- Code in git; configs in git; data manifest in git; **model checkpoint hash** recorded against the config commit.
- One `train.py` driven entirely by a YAML config — no hidden flags.
