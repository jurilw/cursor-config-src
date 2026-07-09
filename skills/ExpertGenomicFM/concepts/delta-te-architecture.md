# delta-te architecture options (Evo's analysis)

Working document. Updated as the user makes architectural decisions.

## Problem statement

Build a model `f(seq, context) → TE` where:
- `seq` is a full mature mRNA transcript (5′ UTR + CDS + 3′ UTR), single-nucleotide resolution.
- `context` is a cell-state vector (eIF4F status, ISR status, RBP abundances, ...).
- The output `TE` is calibrated, comes with uncertainty, and the model also supports inverse design: given a target `TE` and constraints, propose `seq*`.

## Design axes

### 1. Tokenization
- **Single nucleotide** (vocab size 4–6 incl. specials). Required for nucleotide-level resolution. Forces longer sequences and harder long-context training.
- **k-mer / BPE.** Cheaper context-wise but loses single-nt control during generation. **Rejected** for delta-te.

### 2. Architecture family
- **Vanilla Transformer.** Quadratic in length. Tops out around 8k tokens with FlashAttention. Too short for many human mRNAs.
- **Hyena / state-space models (Mamba, Caduceus).** Sub-quadratic, scale to 100k+ at single-nt. Good fit. Caduceus adds reverse-complement equivariance which is biologically correct for DNA but slightly redundant for RNA (RNA is single-stranded by default — worth checking whether the equivariance helps or hurts on RNA tasks).
- **Hybrid (StripedHyena, Jamba).** Mix attention layers with SSM layers — best of both, more complex.
- **Convolutional towers** (Enformer-style). Strong for genomic tracks but discrete-output design via gradients is harder.

**Recommendation:** SSM-based (Caduceus or HyenaDNA-style) backbone, possibly hybrid with sparse attention layers.

### 3. Pretraining objective
- **Causal LM (next-token).** Native generation, but only one-directional context unless you mirror the input.
- **MLM (masked).** Bidirectional but no native generation.
- **Span corruption / UL2 / mixture-of-denoisers.** Best of both. Can be fine-tuned for either embedding or generation.
- **Contrastive (transcript-vs-shuffled).** Useful as auxiliary objective; not great as primary.

**Recommendation:** Span corruption with mixed mask spans (1 nt, 5 nt, 50 nt, 500 nt) to force the model to learn at multiple length scales.

### 4. Conditioning on cell state (the trans variables)
- **Concatenation.** Append a context vector as an extra "token" or as a prefix. Simplest.
- **Cross-attention.** Cleaner separation, more parameters.
- **FiLM / adaptive layer norm.** Lightweight, very effective in image diffusion — worth trying.
- **Mixture of experts on cell type.** If you have many cell states with different translation regimes.

**Recommendation:** Start with concatenation, evaluate, upgrade if needed.

### 5. Output head
- **Scalar TE per transcript.** Simplest. Loses the per-nt richness.
- **Per-nt occupancy track.** Predict the actual ribosome footprint density; integrate to get TE. Richer signal, harder label, more data needed.
- **Hierarchical:** per-nt + per-region + per-transcript heads, jointly trained.

**Recommendation:** Per-nt occupancy is the right long-term target — it's what the data actually measure and it preserves the richest learning signal. Start with scalar TE for v0 to get a working pipeline, then move to per-nt for v1.

### 6. Uncertainty and OOD
For inverse design you absolutely need calibrated uncertainty. Options:
- **Deep ensembles.** Expensive but gold standard.
- **MC dropout.** Cheap proxy.
- **Conformal prediction** wrapped around the trained model. Distribution-free guarantees.
- **Gaussian process head** on top of frozen embeddings.

**Recommendation:** Conformal prediction on a held-out calibration set. Cheap and theoretically sound.

### 7. Inverse design strategy
- **Gradient ascent** on a one-hot relaxation of the input (Linder-style).
- **Genetic algorithms** with the model as fitness function.
- **Bayesian optimization** over a latent space (CbAS, FBVAE).
- **Diffusion / flow matching** in the discrete sequence space.
- **RL with PPO** treating the model as the reward.

**Recommendation:** Start with gradient ascent on a Gumbel-softmax relaxation. Add CbAS for robustness once the predictor is good enough.

## Evo's open questions for the user
1. Are you embedding mature mRNA only, or also pre-mRNA / introns?
2. Single organism (human) or cross-species pretraining?
3. Is the eventual TE label per-transcript, per-isoform, or per-nucleotide?
4. What compute do you actually have? (Determines whether from-scratch is realistic.)
5. What's the context-state side of "context-dependent" — cell line one-hot, single-cell-derived translation states, biomarker panel?
