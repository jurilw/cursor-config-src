# Section 02 — State-space models, Mamba, and hybrids

## Mamba — Selective SSM (S6) with input-dependent (Δ, B, C)

First attention-free architecture to match Transformer++ scaling on language; the paper that turns "SSMs are nice for audio" into "SSMs are a real contender for sequence modelling".

**Architecture / selectivity mechanism.** Baseline S4 is the discrete recurrence h_t = Ā h_{t-1} + B̄ x_t, y_t = C h_t with (Δ, A, B, C) as fixed (LTI) parameters. Mamba's S6 makes B = s_B(x) = Linear_N(x), C = s_C(x) = Linear_N(x), and Δ = softplus(Param + Broadcast_D(Linear_1(x))) — input-dependent and time-varying. The price: the model is no longer LTI, so the convolution form is gone and you cannot use FFT.

**Parallel scan / kernel implementation.** Mamba recovers efficiency with a hardware-aware parallel scan: kernel fusion plus recompute, materialising the latent state h (shape B, L, D, N) only in SRAM. Memory footprint matches FlashAttention. Throughput numbers:
- scan kernel is 20–40× faster than naive PyTorch scan;
- faster than FlashAttention-2 beyond seq_len 2K on A100;
- up to 3× faster than convolution-based SSMs on A100;
- 5× higher inference tokens/sec than a same-size Transformer (no KV cache, larger batches).

**Init schemes.** A is structured diagonal, real-valued, S4D-Real init A_n = -(n+1) by default; the complex variant is only used for audio. Δ projection rank = 64. Δ bias initialised as τ_Δ^-1(Uniform(0.001, 0.1)). Default expand E = 2; SSM state N = 16 (key for performance). SiLU/Swish activation.

**Mamba block.** Fuses H3 + GatedMLP into one homogeneous block: input → linear projection (expand factor E = 2) → conv1d → SiLU → SSM → multiplicative gate → linear out, with optional LayerNorm. Two stacked Mamba blocks ≈ a transformer's MHA + MLP at 12D² params.

**Compute / scale.**
- *Language:* Pile, Chinchilla protocol; 125M → 1.3B params at context 2048 and 8192. LM checkpoints (Mamba-130M / 370M / 790M / 1.4B / 2.8B) trained for 300B tokens. GPT-NeoX-20B tokenizer (matches Pythia for fair comparison).
- *DNA:* HG38 (~4.5B bp). Model-size scaling: batch 1024 sequences, 1M tokens/batch, 10K steps = 10B tokens. Context-length scaling: 6L × 128W (~1.4M params), 20K steps, ~330B tokens with sequence-length warmup.
- *Audio:* YouTubeMix piano (4 hr at 16 kHz); SC09 1-sec speech clips.

**Ablations — selectivity matters more than architecture.** Swapping S4(real) → S6 inside either H3 or Mamba arch cuts Pile perplexity from ~10.3 to 8.69–8.95. Swapping complex S4 ↔ real S4 changes perplexity by <0.05. Selective-Δ is the dominant selective parameter (Table 7): all-static 10.93; selective C only 9.98; selective B only 10.15; **selective Δ only 9.81**; selective Δ+B+C together 8.71 — clear synergy.

**Ablations — init and shape (Tables 8–10).**
- A-init when SSM is selective: S4D-Lin (complex) 9.16 perplexity > S4D-Real 8.71 ≈ random N(0,1) 8.71. Complex helps less for discrete data.
- State dim N: with constant B,C, N=1→16 only 9.88→9.81 (negligible). With selective B,C, N=1→16 gives 9.73→8.71 (>1.0 perplexity gain) for ~1% extra params.
- Δ projection rank: 1→64 gives 8.97→8.71; rank 1 already captures most of the benefit.

**Synthetics.** Selective Copying: S4 18.3% acc, S6 in any arch ≥97%. Induction heads at train length 256: Mamba/S6 generalises perfectly to 2^20 = 1M tokens (4000× train length); MHA variants degrade beyond 2× train length.

**DNA scaling.** Mamba matches Transformer++ and HyenaDNA quality with 3–4× fewer params at 40M scale. Mamba perplexity *improves* with context up to 1M; HyenaDNA *degrades* with longer context.

**Audio (SC09).** A 6.1M-param Mamba beats a 23M-param SaShiMi (FID 0.94 vs 1.42). Mamba outer + Mamba center > S4 + MLP center > MHA + MLP center. Audio is the only setting where complex parameterisation beats real — a continuous-vs-discrete tradeoff.

**Atta's red flags.** Largest LM evaluated is 2.8B (vs Llama 7B+). No multi-seed perplexity error bars. Real vs complex tradeoff is hand-waved as "continuous-discrete spectrum" rather than mechanistically tested. State expansion N = 16 is the sweet spot but isn't exhaustively swept beyond. Throughput numbers compare to bespoke implementations only on A100. Audio "complex helps" is reported in passing without seed variance. DNA species classification was redesigned to be harder (great apes) but lacks calibrated baselines beyond HyenaDNA.

**Relevance to delta-te.** Strong candidate backbone for nucleotide-level context. Linear-time scaling lets us train on full transcripts (5–20 kb) without truncation. Selective B/C/Δ gives content-dependent compression — useful for filtering UTR noise vs CDS signal. Real-valued init (S4D-Real) is the right default for DNA per Table 8. The DNA experiment's 1.4M-param 6L × 128W setup is a direct precedent for cheap pretraining smoke tests.

---

## Grafting — Mamba-2 and gated convolutions as drop-ins for MHA in DiT-XL/2

Empirical "can SSMs replace attention?" study, run on diffusion transformers rather than language, but useful as an interleaving / hybrid signal.

**Setup.** Mamba-2 with d_s = 64, E = 2, replacing MHA. Hyena-X / Hyena-Y are new local-gated-convolution operators (causal depth-wise 1D conv, K = 4) introduced specifically for grafting.

**Ablations (Table 4, ImageNet 256, baseline FID = 2.27).**
- 50% interleaved MHA replacement: SWA (w=4) 2.67, Hyena-X 2.74, Hyena-Y 2.72, Hyena-SE 2.73, **Mamba-2 2.65**. With 20% data, all improve by ~0.1 (Mamba-2 → 2.55).
- 75% interleaved still works for SWA (3.09) but degrades others.
- **100% replacement of MHA collapses every variant** (FID > 75) — the locality analysis predicts only ~half of layers are local, so wholesale replacement is misguided.
- Mamba-2 carries +77.89% ΔFLOPs in fine-tuning operators and +28% params (extra projections); efficiency gains require careful accounting.

**Atta's red flags.** All experiments use FID alone (single metric). No seed variance on FID across grafting runs. Locality metric L_k is averaged across timesteps — DDIM step-dependent attention not reported. The "10% data, <2% pretraining compute" claim is comparing to original DiT pretraining only.

**Relevance to delta-te.** Direct evidence that Mamba-2 can replace MHA at moderate interleaving without quality loss; supports hybrid Mamba/Transformer designs for nucleotide LMs. Don't go 100% — keep some attention layers.

---

## Ctrl-DNA — HyenaDNA (long-conv SSM) as an autoregressive policy

Not an architecture paper — uses an existing SSM-family backbone (HyenaDNA, [Nguyen et al. 2023]) and fine-tunes it with constrained RL.

**Setup.** Pre-trained HyenaDNA is the policy π_θ; treated as token-by-token autoregressive over V = {A, C, G, T}. RL fine-tuning via Lagrangian-regularized policy gradients on batch-normalised rewards (no value model). KL-to-reference (initial policy) regularisation with coefficient β = 0.2; PPO-style importance-sampling clip ε.

**Hyperparams.** Adam; policy LR η_θ = 1e-4; multiplier LR η_λ = 3e-4 (3e-3 for K562/THP1 promoters); batch 256; replay-buffer batch 24; 100 epochs; KL coeff β = 0.2; TFBS multiplier upper bound λ_max = 0.1; constraint thresholds δ ∈ {0.3, 0.4, 0.5, 0.6}.

**Compute.** Single A100 40 GB; 1–2 h wall-clock per experiment. 5 seeds reported (mean ± s.d.).

**Atta's red flags.** HyenaDNA is the *only* policy backbone tested — no comparison to a transformer policy (e.g. GPT-style on nucleotides) at matched compute, so conclusions about "constrained RL on genomic LMs" don't isolate the SSM contribution. λ_i clipped to [0, 1] is hand-tuned. PID-Lagrangian deferred to future work.

**Relevance to delta-te.** HyenaDNA is already used here as a fine-tunable nucleotide-level autoregressive backbone; if delta-te needs context-dependent nucleotide embeddings, this is one credible policy / encoder. Note Mamba's own DNA result already says HyenaDNA *degrades* with longer context — that's the live tension.

---

## Atta's takeaway for delta-te

- **Selectivity > architecture choice.** Mamba's own ablations show the gain is in input-dependent (Δ, B, C), not in the block layout. For delta-te, that means the right question isn't "Mamba or Transformer" but "do we have content-dependent compression of nucleotide context".
- **Real-valued S4D-Real is the right SSM init for nucleotide data.** Complex parameterisation only paid off on continuous audio; on discrete tokens, S4D-Real matches random N(0,1) and beats S4D-Lin (8.71 vs 9.16 perplexity on Pile, similar story on DNA). Don't import the audio recipe.
- **SSMs win on long context for DNA, but only Mamba-style.** Mamba's perplexity *improves* up to 1M-token context on HG38 while HyenaDNA *degrades* — so "long-conv SSM" alone isn't enough; the selective scan is what extrapolates. For 5–20 kb transcripts this is exactly the regime we need, and the 1.4M-param 6L × 128W setup is a cheap smoke-test backbone.
- **Hybrid, not pure SSM.** Grafting shows 100% MHA replacement collapses (FID > 75) while 50% interleaving with Mamba-2 matches baseline. For delta-te, plan on a hybrid stack — Mamba layers for long-range context plus a minority of attention layers for the parts of the input that are genuinely "lookup-y" (e.g. matching uORF context to start-codon position).
- **State dim N = 16 with selective B,C is the cheap-and-good default.** Without selectivity, scaling N is wasted (9.88 → 9.81); with selectivity, N = 1 → 16 buys >1.0 perplexity for ~1% extra params, and Δ rank 1 already captures most of the projection benefit. Translates to: small N, small Δ rank, full selectivity on (Δ, B, C) — that's the configuration to start delta-te ablations from.
