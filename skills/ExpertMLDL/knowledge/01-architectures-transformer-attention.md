# Section 01 — Transformers and attention architectures (Atta's merged distillate)

Scope: deduplicated, ablation-first reading of the input papers, organised paper-by-paper. Quantitative claims preserved verbatim. Final synthesis at the bottom for delta-te.

---

## Vaswani 2017 — canonical Transformer

**Architecture.** Encoder-decoder, N=6 layers each. Sub-layers per block: multi-head self-attention + position-wise FFN, with residual + LayerNorm in post-norm form `LayerNorm(x + Sublayer(x))`. Decoder adds a cross-attention sub-layer; decoder self-attention is causally masked. Attention is scaled dot-product, `softmax(QK^T / sqrt(d_k)) V`. Multi-head: h projections to `d_k = d_v = d_model/h`, concat + project. FFN: two linears with ReLU, inner dim `d_ff = 2048` (base). Sinusoidal positional encodings (geometric wavelengths 2π → 10000·2π); learned PE gave near-identical results (Table 3 row E). Tied input/output embeddings, scaled by `sqrt(d_model)`.

**Hyperparams.**
- Base: N=6, d_model=512, d_ff=2048, h=8, d_k=d_v=64, P_drop=0.1, label smoothing ε_ls=0.1, 100K steps, ~65M params.
- Big: N=6, d_model=1024, d_ff=4096, h=16, P_drop=0.3 (0.1 for EN-FR), 300K steps, ~213M params.
- Optimizer: Adam β1=0.9, β2=0.98, ε=1e-9.
- LR schedule: `d_model^-0.5 · min(step^-0.5, step·warmup^-1.5)`, warmup_steps=4000 (inverse-sqrt decay after warmup).

**Compute / scale.** WMT14 EN-DE 4.5M sentence pairs (~37k shared BPE vocab); WMT14 EN-FR 36M sentences (32k word-piece). Batches ≈ 25k source + 25k target tokens. 8× P100 GPUs. Base: 12 hours (100K steps × 0.4 s). Big: 3.5 days (300K steps × 1.0 s). Training FLOPs: base 3.3e18, big 2.3e19.

**Ablations that actually moved BLEU (Table 3).**
- (A) Single head: −0.9 BLEU vs 8-head best; too many heads also degrades.
- (B) Reducing d_k hurts quality — compatibility function is non-trivial.
- (C) Bigger models monotonically better across d_model 256→1024 and d_ff 1024→4096.
- (D) P_drop=0 and P_drop=0.2 both underperform 0.1; dropout is essential. Label smoothing hurts perplexity but improves BLEU/accuracy.
- (E) Sinusoidal vs learned PE indistinguishable.
- Inference: average last 5 (base) / 20 (big) checkpoints at 10-min intervals; beam=4, length penalty α=0.6.

**Atta's red flags.** Single seed, no BLEU variance. Checkpoint averaging conflates training stability with single-model quality. No data-mixing variance control. Compute estimates lean on sustained-TFLOPS guesses (P100 = 9.5). Path-length argument (Table 1) is theoretical, not empirical. No length-extrapolation experiment beyond the sinusoidal-PE conjecture.

**Connection to delta-te.** Canonical reference for context-dependent token embeddings. Self-attention's O(n²) cost matters for full-transcript context (human mRNAs reach 5–20 kb). Tied embeddings + d_model=512 with `sqrt(d_model)` scaling is the default starting point for nucleotide LMs.

---

## LeWorldModel — ViT encoder + causal predictor with AdaLN action conditioning

**Architecture.** Encoder = ViT-tiny (~5M params): patch=14, 12 layers, 3 heads, hidden=192, `[CLS]` + 1-layer MLP projector with BatchNorm (BN required because the final ViT LayerNorm prevents the anti-collapse objective from optimising). Predictor = causal transformer, 6 layers, 16 heads, dropout=0.1 (~10M params). Actions injected via AdaLN initialised to zero (progressive conditioning). End-to-end training; no stop-gradient, no EMA, no pretrained encoder.

**Hyperparams.** 15M total params; SIGReg weight λ=0.1; M=1024 random projections for SIGReg; Epps–Pulley statistic with weighting `w(t)=exp(−t²λ²/2)`.

**Atta's red flags.** Hyperparameter-insensitivity claim is partly marketing — M, integration-knot count, and λ all matter but are reported as insensitive without seed variance. Embedding-dim ablation says performance "saturates beyond a threshold" but the threshold is not pinned tightly. The 1-room environment regression (LeWM worse than PLDM) is hand-waved as "high-dim Gaussian prior in low-intrinsic-dim env" with no controlled probe.

---

## Grafting — pretrained DiTs as a substrate for architecture search

**Method.** Two-stage architecture editing of pretrained DiT-XL/2 (28 transformer layers, h=16, MLP r=4):
1. **Activation distillation** — train new operator g_θ to regress pretrained operator f_φ outputs.
2. **Lightweight finetuning** — end-to-end fine-tune the full graph on diffusion loss with 10% data.

**Operator replacements.** MHA → Hyena-SE / Hyena-X / Hyena-Y (local gated convolutions, K=4 causal depth-wise 1D conv), Sliding-Window Attention (w=4, bidirectional), Mamba-2 (d_s=64, E=2). MLP → variable expansion ratio (r=3, 6) or Hyena-X channel mixer (r=2, K=4). Layer-selection strategies: full vs interleaved (50 / 75 / 100%).

**Locality metric.** Band-k indicator `B_k[i,j]=1 iff |i−j|<k`; `L_k = sum(A ⊙ B_k) / sum(A)`. On DiT-XL/2 at k=32, 15/28 layers exceed 0.5 — most MHA is local. Layers 1–2 are non-local.

**Hyperparams.**
- Stage 1: 8K ImageNet samples, batch=64, LR=1e-4, 200 epochs, <30 min/operator on 1× H100.
- Stage 2: 10% ImageNet (128K samples), batch=256, LR=1e-4 with 1k warmup, 50K steps, <10 hr on 8× H100; <2% of original pretraining compute.

---

## TiViT — frozen ViTs as time-series feature extractors

**Architecture.** Univariate time series → robust-scaled, padded, segmented into M patches of size P, stacked into M×P, replicated across 3 channels, resized to ViT square input. Frozen ViT consumes the image; layer-l embedding obtained by mean-pooling all K+1 patch tokens (incl. CLS). Multivariate handled by channel-independence (per-channel image, concatenate ViT embeddings). Linear classifier (LBFGS logistic regression) on the embedding.

**Hyperparams.** Patch size `P = √T`; stride `S = P/10` (overlap 0.9 found best); image resized with nearest-neighbor; contrast factor 0.8; embeddings averaged over K+1 tokens; 3 random seeds. Toy in-house Transformer for the 1D-vs-2D ablation: 6 layers, 8 heads, embed dim 256; 1D non-overlap = 32 patches of size 16; 2D non-overlap = 32 patches of size 2×8 (flattened to 16); overlapping 1D stride 8.

**Compute.** Single NVIDIA V100 16 GB. Backbones: ViT-B/L/H plus SoViT-400m/14 (SigLIP 2). Best results: CLIP ViT-H/14 257M params at layer 14/33; SigLIP 2 SoViT-400m/14 138M at layer 10/28; DINOv2 ViT-L/14 178M at layer 15/25.

**Ablations.**
- 1D vs 2D patching (identical 6-layer Transformer): 1D non-overlap 76.4, 2D non-overlap 76.5, 1D overlap 76.6, **2D overlap 77.4** → 2D + overlap wins.
- Patch size: P=√T ≈ 79.5 vs per-dataset hyperparam search 78.2 (P=√T cuts cost 20×).
- Patch overlap sweep at P=√T: 0 → 78.2, 0.25 → 79.3, 0.5 → 80.2, 0.75 → 80.0, 0.9 → **80.4**, 0.95 → 80.0.
- Hidden-layer sweep: middle layers (40–70% depth) win; same layers also have the highest intrinsic dimension (TWO-NN estimator).

**Atta's red flags.** Only 3 seeds. Linear-probe only — backbone never fine-tuned, so the "ViTs are good time-series models" claim is about frozen features, not full transfer. No latency / throughput numbers despite per-channel ViT forward pass scaling linearly with D (potentially huge for multivariate). Concatenation fusion is dumb (no learned cross-channel attention). Paired t-test p=0.03 vs Mantis on UCR is borderline given 128-dataset multiple comparisons.

**Connection to delta-te.** Frozen-FM-as-feature-extractor recipe is portable: a frozen nucleotide LM + linear head on UTRs may already be a strong delta-te baseline. The "intermediate layers > final layer" finding is directly relevant — sweep layer depth when probing genomic LMs for delta-te, do not default to last hidden state.

---

## Fei2022_AGI / Cui et al. 2025 — hybrid intramodal + intermodal multilevel attention (perspective)

**Architecture.** Transformer backbone with two attention flavours stacked N×: **intramodal** (self-attention only between tokens of same modality/scale, e.g., gene–gene, nucleotide–nucleotide) and **intermodal** (cross-modality / cross-scale, e.g., gene ↔ protein). Multi-scale tokens: low-level (k-mer / nucleotide), mid (motif), high (gene / protein) — analogous to Swin / MultiScale ViT in vision. Unified token vocabulary across genomics, transcriptomics, proteomics, spatial.

**Hyperparams / compute.** None reported (perspective paper). Cites scGPT (33M cells), Geneformer (30M cells), CellxGENE growing 30M → 93M cells in one year as the data-scale envelope. ATAC-seq lags (200k human / 880k mouse cells in CellxGENE) — modality imbalance is the bottleneck, not transformer compute.

**Atta's red flags.** Pure perspective; no empirical claim. Hand-waves "multilevel attention has been applied in milestone studies" but cites only Swin / MViT (vision), not biology. Does usefully flag hallucination, interpretability, and human-annotation-as-ground-truth as evaluation gotchas.

**Connection to delta-te.** The intramodal/intermodal split is the right factoring if delta-te is ever extended beyond pure UTR sequence — e.g., to fuse RBP binding tracks, secondary structure, or codon usage with raw nucleotides. Worth keeping as architectural recipe for v2.

---

## UTR-LM (Chu et al.) — small ESM-style nucleotide encoder with SS + MFE auxiliaries

(Same architecture appears in the input as both "UTR-LM" and "UTR-LM-Chu"; merged here.)

**Architecture.** 6-layer transformer encoder, 16 multi-head self-attention heads, pre-norm + post-norm with residual connections around each block, two-layer FFN predictor head. Token vocabulary {A, G, C, T} + `[CLS]`. Embedding dim 128 — embeddings are shape (L+1, 128). `[CLS]` used for sequence-level prediction. Pretraining objectives:
- (a) MLM with 15% masking (cross-entropy, BERT-style),
- (b) per-position SS prediction (dot-bracket from ViennaRNA, MLM-style on the same masked positions),
- (c) MFE regression on `[CLS]` (MSE vs ViennaRNA MFE).

Fine-tuning is end-to-end on downstream tasks (no frozen backbone). Downstream heads compared: 1-hidden-layer MLP vs 32-layer ResNet.

**Hyperparams.** 6 layers, 16 heads, embed dim 128, 2-layer MLP head. Mask rate 15%. Pretraining capped at 200 epochs / 2 days wall-clock. **LR, batch size, optimizer, warmup, weight decay are not reported in main text.**

**Compute / data.** 4× V100-SXM2 16 GB on AWS + 4× P100-PCIE 32 GB on Stanford Sherlock. Pretraining corpus: 214,349 5' UTRs across 5 species (Ensembl: human 77,835; rat 27,740; mouse 48,378; chicken 31,577; zebrafish 28,819) + downstream synthetic libraries (8 × ~280k ≈ 2.2M random 50-bp UTRs from Sample 2019, eGFP and mCherry-linked) + 41,446 endogenous human UTRs (Cao 2021; HEK 14,410, PC3 12,579, Muscle 1,257). UTRs filtered to length 30–1022 bp.

**Ablations.**
- MRL: variants near-identical (DSL+SS+MFE selected as final).
- TE: significant gap. DSL-only or SS-only hurts (truncation bias); DSL+MFE is best. Adding biology features negligible → dropped.
- Predictor head: UTR-LM works equally well with simple MLP and 32-layer ResNet → embedding is informative. Baselines (RNA-FM, RNABERT) collapse with MLP and only work with ResNet → their embeddings are weaker for this task.

**Atta's red flags.** No seed-variance reporting on downstream tasks despite percentage-improvement headline numbers (42%, 60%, 51%). 1024-token context cap silently truncates long human UTRs (median 190 nt, max in dataset 1022 — some truncation). Random-split vs rank-split MRL chosen post-hoc per figure. No held-out species test (train/test both human-heavy). 211-design wet-lab library evaluated against only 2 benchmark UTRs (HBB, NCA-7d) with no random-UTR negative control at matched MFE. Hyperparam grid not fully reported (LR / batch / weight decay / warmup absent). No scaling-law sweep across model size — embed dim 128 is small.

**Connection to delta-te.** Direct precedent: nucleotide-level transformer + auxiliary SS / MFE heads + downstream TE prediction. Confirms (a) auxiliary structure supervision helps when the task is structure-sensitive (TE) but not where it isn't (MRL); (b) end-to-end fine-tuning > frozen-feature for small genomic LMs; (c) `[CLS]`-pooled regression is sufficient for transcript-level scalar targets. Embed dim 128 + 6 layers is a sensible delta-te starting size given Polly / Riba's data scale.

---

## PRESAGE (Littman) — single attention layer over per-source gene embeddings

**Architecture.** Per-knowledge-source feed-forward MLP maps each source's gene embedding into a shared latent space, then two pooling paths combine them: (1) **global pooling** — global per-source weights produce a weighted sum (gene-independent); (2) **attention-based pooling** — graph convolution layer assigns gene-specific weights per source. The two resulting vectors are combined via weighted sum, then a linear layer predicts log fold changes. End-to-end MSE loss on log fold changes.

**Hyperparams.** Two model sizes: a "small" variant for essential-gene datasets and a larger-capacity variant for the K562 genome-scale dataset (Extended Data Fig. 6 confirms higher capacity helps on the larger dataset). Specific layer counts / dims not in main text.

**Atta's red flags.** Architecture is intentionally simple — a single attention head over hand-curated embeddings, no transformer stack. The "moderate 3.6–8.1% boost over kNN / elastic net" suggests most of the signal is in the embeddings, not the model. Useful caveat for any virtual-cell claim.

---

## Coley (Rissom et al.) — comparative geometry of pretrained PLMs (no new architecture)

**Method.** Black-box embedding analysis of 5 pretrained transformer PLMs (Table 2):
- Ankh-large: 1.15B params, embed dim 1536.
- ProtT5 (`prot_t5_xl_uniref50`): 3B, dim 1024.
- ProstT5: 3B, dim 1024 (ProtT5 fine-tuned for sequence ↔ structure translation).
- ESM2 (`esm2_t36_3B_UR50D`): 3B, dim 2560.
- ESMC (`esmc-300m-2024-12`): 300M, dim 960.

Long-sequence handling: chunks ≤1022 aa with 300-aa overlap, mean-pooled across chunks (Brandes et al. 2023 protocol).

**Hyperparams.** No new training. KNN with k=100, cosine distance for downstream feature-alignment scoring; suggests k ≈ 10% of N samples.

**Connection to delta-te.** Methodology gift: their KNN-feature-alignment score correlates 0.97 (Spearman) with downstream supervised performance and can serve as a cheap pre-filter when picking a nucleotide foundation model for delta-te embeddings — train fewer probes, screen more backbones.

---

## Ctrl-DNA — Enformer as frozen reward only

**Architecture.** Reward model is an Enformer-style transformer–CNN hybrid trained per-cell-type for fitness prediction (following [8, 9, 4, 32, 33]). Policy model is HyenaDNA (state-space; covered in §02). Enformer is **not** retrained here, only used as a differentiable reward. No transformer-architectural contribution beyond the choice itself.

---

## FedGround — survey of transformer FMs in federated settings

**Architecture.** Catalogue, not a single architecture. FMs the federated-grounding literature splits, distills, or adapts:
- LMs: BERT-base, BERT-large, RoBERTa-base/large, DistilBERT, BART-large, T5-base, GPT-2 (small / XL), GPT-3, GPT-3.5/4 (API only), PaLM, LLaMA-7B, LLaMA-65B, Vicuna, BLOOM, OPT, GLM, LaMDA, Flan-T5 (80M to 3B), DistilGPT-2.
- Vision / multimodal: ViT-B, ViT-B/32, CLIP, Stable Diffusion, SpeechT5, AudioLDM, VAuLT.

**Compute.** Not measured directly; cites Woisetschläger et al.'s FedLLM-on-Edge micro-benchmark of FLAN-T5 at 80M / 250M / 780M / 3B params for energy, compute and comm-efficiency on the edge.

**Atta's red flags.** Survey does not normalise across model scales — many cited works compare fine-tuning recipes only at a single FM size. Most "split learning" work splits BERT-base into head/backbone/bottom without ablating where the cut should be (only SAP empirically studies the cut-point trade-off).

---

## Dupoux 2026 — critique of LLM-Transformer scaling (position paper)

**Argument.** "Hyperscaling of text-based LLMs" is hitting diminishing returns (cites Sutskever, Karpathy). Proposes a System A + B + M cognitive architecture (see section 8). Notes existing AI integration of System A/B in constrained domains: MuZero, Dreamer, V-JEPA, Genie, Gato, PaLM-E, RT-2 (Driess et al. 2023, Zitkovich et al. 2023), I-JEPA, V-JEPA 2.

**Atta's red flags.** No empirical claims about transformer attention specifically; the critique targets scope (text-only, no continual learning), not attention internals. File under "framing", not architecture.

---

## Atta's takeaway for delta-te

- **Start small, on the Vaswani recipe with a UTR-LM head.** 6 encoder layers, 16 heads, embed dim 128, sinusoidal PE, post-norm, Adam β2=0.98 + inverse-sqrt warmup (4k steps). Auxiliary SS + MFE heads on top of MLM are the proven path when the downstream target (TE) is structure-sensitive — UTR-LM's TE ablation is the cleanest evidence.
- **Sweep layer depth at probe time, do not default to the last hidden state.** TiViT's middle-layer-wins result and Coley's KNN-alignment score (Spearman 0.97 with downstream perf) together give a cheap pre-filter for picking both a backbone and a probe layer before any expensive fine-tune.
- **Demand seed variance and a held-out species split.** Every paper here reports headline percentage gains on a single seed (UTR-LM 42 / 60 / 51%) or 3 seeds (TiViT). For delta-te insist on ≥3 seeds and a contamination-free held-out species test before believing any TE improvement.
- **Watch the context cap.** UTR-LM's 1022-bp ceiling already truncates real human UTRs; full-transcript context for delta-te (5–20 kb mRNAs) means the O(n²) attention cost is the real architectural decision — Grafting's locality result (15/28 DiT layers are local at k=32) is permission to consider local / Hyena / SWA in the deeper layers if dense attention blows the budget.
- **Keep the intramodal/intermodal split in reserve for v2.** When delta-te eventually ingests RBP tracks, secondary structure, and codon usage alongside nucleotides, Cui et al.'s factoring is the right scaffold — but only after the pure-sequence baseline is properly seeded and ablated.
