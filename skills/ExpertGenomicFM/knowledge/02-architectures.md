# 02-architectures

Consolidated architecture landscape for nucleotide foundation models (DNA and RNA).

## Transformer — Encoder-only (BERT-style, standard/absolute pos-emb)

- **DNABERT** (Ji2021): BERT-base, 12 layers, hidden 768, 12 heads; absolute positional embeddings; context 512 tokens (k-mer); DNABERT-XL concatenates chunk reps for longer inputs. Pretrain: 25 days on 8× 2080Ti.
- **RNA-FM** (Chen2022): 12-layer BERT encoder, hidden 640, ~100M params; absolute learned pos-emb; context 1024; GELU.
- **RNAErnie** (Wang2024): ERNIE-style 12-layer Transformer, hidden 768, ~105M params; max seq 512 (sequences >512 dropped at pretrain, chunked downstream — weak for long mRNA).
- **ERNIE-RNA** (Yin2024): BERT-like, 12 × 12 × 768 = 86M params. Key mod: base-pairing attention bias (layer 1 = hand-coded RNA-pair matrix; layers 2–12 use previous layer's attention map as bias). Outputs L×L×156 attention maps + L×768×12 embeddings — structure-aware intermediate representations.
- **3UTRBERT** (Yang2024): standard BERT, 12 × 12 × 768, d_ff 3072, GeLU; input 510. Dual-use: end-to-end FT via [CLS] for short-range classification; frozen-embedding + downstream classifier (mean-pooled over feature dim) for long mRNA localization.
- **Nucleotide Transformer v1** (Dalla-Torre2024): BERT-style encoder; four variants (Human ref 500M, 1000G 500M/2.5B, Multispecies 2.5B); context 1000 tokens (~6 kb).
- Compute: moderate (single-node A10/A100 days for ≤100M). Per-nt output: requires averaging over k-mers or BPE tokens (lossy for delta-te).
- Strengths: mature tooling, strong sequence-classification baselines. Weaknesses: quadratic attention, hard context cap, pos-emb cannot extrapolate.

## Transformer — RoPE / SwiGLU / FlashAttention stack ("modern encoder")

- **NT v2** (Dalla-Torre2024): 50/100/250/500M variants. Upgrades = **rotary pos-emb (RoPE)**, **SwiGLU**, no MLP biases, no dropout; context extended to 12 kb (2048 tokens × 6-mer). Trains more stably than v1 at scale.
- **RiNALMo** (Penic2025): 33 layers, hidden 1280, 20 heads, FFN 3413, **650M** (plus 150M, 33M). **RoPE + SwiGLU + FlashAttention-2**; LayerNorm inside residual; MLM head; train context 1024 (random crop).
- **AIDO.RNA** (Zou2024): **1.6B** (32 × 32 × 2048, FFN 5440; also 650M). **RoPE + SwiGLU + LayerNorm + FlashAttention-2 + BF16**. Largest RNA FM to date. Encoder-only.
- **OmniGenome** (Yang2025): bidirectional Transformer with RoPE. Two variants: 52M (16/480/2400, 24 heads) and 186M (32/720/2560, 30 heads). No dropout; AdamW (β1 0.9, β2 0.999, lr 5e-5, wd 0.01), batch 2048, 1000 warmup, linear decay. 8× RTX 4090 — 1 wk (52M) / 3 wk (186M). Authors tested Mamba/Hyena — **underperformed on RNA**, attributed to short sequence lengths.
- Strengths: better training stability, longer contexts than vanilla BERT, industry-standard primitives. Weaknesses: still quadratic; memory cap ~12–16 kb.

## Transformer — ALiBi (length-extrapolation)

- **genomicBERT** (Chen2023): MosaicBERT backbone — **ALiBi** + **FlashAttention** + GLU + bfloat16 LayerNorm; 89.2M params; 15 h on 4× A10G. ALiBi enables inference beyond 1400-nt training length without retraining.
- **BiRNA-BERT** (Tahmid2024): 117M MosaicBERT-based encoder. **ALiBi** + dual NUC/BPE heads trained simultaneously; context extends arbitrarily at inference.
- **mRNABERT** (Xiong2025): 12-layer BERT (DNABERT-2-like), hidden 768; ALiBi replaces learned pos-emb; FlashAttention. Trained to 1022 tokens, infers to **3066** via ALiBi extrapolation. ~110M range.
- Strengths: free context extrapolation — key for long mRNA/UTR work. Weaknesses: attention still O(L²); monotonic bias less expressive than RoPE at short lengths.

## Transformer — Decoder-only / Causal LM

- **HELM** (YazdaniJahromi2024) — GPT-2 Transformer, 50M params, 10 layers, hidden 640, FFN 2560. Benchmarked vs Mamba/Hyena variants (all ~50M); **Transformer wins 4 of 6 tasks**; Mamba/Hyena competitive only on long-range. Scalability sweep 20M/50M/100M shows diminishing returns past 50M.

## State-space / Long-convolution models

- **HyenaDNA** (Nguyen2023): decoder-only stack of Hyena operators (long implicit convolutions + data-controlled gating) replacing attention. O(L log² L); 2–8 layers, width 128–256; smallest 1.6M params. At L=1M, **160× faster** than Transformer + FlashAttention. Constant global receptive field per layer via FFT-based long conv. Per-nt resolution maintained.
- Strengths: 1M-token context at single-nt resolution; fast. Weaknesses: implicit filters can be unstable at scale; weaker on short-range associative tasks vs attention; no bidirectional variant natively.

## Hybrid Transformer + SSM / multi-hybrid

- **Evo 2** (Brixi2025): **StripedHyena 2** — first convolutional multi-hybrid. Three input-dependent convolution variants (Hyena-SE short explicit filter len 7; Hyena-MR medium regularized len 128; Hyena-LI long implicit) **striped with self-attention blocks (RoPE)**. Sizes: 1B (25L/1920/FFN 5120/15H, 1T tok); **7B** (32L/4096/FFN 11264/32H, 2.4T tok); **40B** (50L/8192/FFN 22528/64H, 9.3T tok). Throughput vs Transformer: **1.3× @16k, 3× @1M**. Context extension via rotary-interpolation + base-frequency scaling (10× base freq per 2× ctx). Also faster than StripedHyena 1.
- **Helix-mRNA** (Wood2025): **5.19M params**, hybrid SSM+attention. 44.4% Mamba-2 / 44.4% MLP / 11.1% attention, pattern M+M*+M+M+ (* = attention). Inspired by Nemotron/Jamba/Zamba/Samba. Hidden 256, Mamba-2 head_dim 32, kernel 4, expansion 2; 32 heads / 8 KV via FlashAttention-2; FFN 512; **no positional embeddings** (Mamba-2 recurrence provides position before attention). 9 layers total. **10% of HELM's params, outperforms HELM.**
- Strengths: long context + strong local modelling; parameter-efficient. Weaknesses: training recipes less standardized; multi-hybrid scaling laws still emerging (Brixi2025 flag).

## Convolutional / U-Net hybrids (not pure LM)

- **AlphaGenome** (Avsec2025): **U-Net backbone** (conv encoder ↓ → Transformer middle → conv decoder ↑) + task-specific heads. Convs for local motifs, Transformer for long-range enhancer–promoter. Two embedding types: **1D** (1 bp + 128 bp resolutions) for linear tracks, **2D** (2048 bp) for contact maps. Dedicated splice-junction head combining donor/acceptor 1D embeddings. Input = **1 Mb DNA + species ID**. Pretrain 8× TPUv3; inference <1 s/variant on single H100 post-distillation.
- Caveat: supervised multitask regression, **not a language model** — no generative capability, but uniquely handles 1 Mb at per-nt resolution.

## Specialized fusion / two-tower

- **MRM-BERT** (Wang2024): two-tower — (a) fine-tuned DNABERT 3-mer (12 blocks) → FC; (b) CNN tower over 4 encodings (NCP, EIIP, ENAC, Binary) → 1D conv + maxpool, concat with CKSNAP + k-mer features, 2 more convs. Both towers **trained independently, then frozen**, and a joint integration network trained on top. Binary classification head.
- Strengths: combines learned and hand-crafted features. Weaknesses: staged freeze/fuse protocol brittle, not a general backbone.

## Cross-cutting observations

- **Context reach**: convolution/SSM (HyenaDNA, Evo 2) → 1M tokens at per-nt resolution; ALiBi Transformers (genomicBERT, BiRNA-BERT, mRNABERT) → ~2–3× train length at inference; RoPE+FlashAttn (NT v2, RiNALMo, AIDO.RNA) → 12–16 kb ceiling; vanilla BERT (DNABERT, RNA-FM, RNAErnie, 3UTRBERT, ERNIE-RNA) → ≤1024 tokens.
- **Per-nt output**: native in Hyena/SSM and in AlphaGenome's U-Net decoder; degraded in k-mer/BPE Transformers (requires ungrouping / mean-pool hacks).
- **Training stability**: modern stack (RoPE + SwiGLU + FlashAttn-2 + BF16 + LN inside residual, no dropout) is the de-facto standard at ≥500M (RiNALMo, AIDO.RNA, Evo 2, NT v2); vanilla BERT recipes become flaky past ~200M.
- **Scale–performance tension**: RiNALMo / Uni-RNA report plateau at 400M; AIDO.RNA (1.6B) disputes this but attributes the gain to data curation rather than pure scale. HELM shows diminishing GPT-2 returns past 50M on their benchmarks.
- **RNA-specific nuance**: OmniGenome authors found Mamba/Hyena underperform Transformers on RNA due to shorter sequences — opposite of the DNA genome-modelling regime.

## Delta-TE-relevant architecture choices

- Need **per-nt embeddings** over full 5'UTR + CDS + 3'UTR (often 5–15 kb): favours (i) ALiBi Transformers for drop-in long-context use (BiRNA-BERT, mRNABERT), (ii) SSM/hybrid for 1M-context at nt resolution (Evo 2, Helix-mRNA), (iii) AlphaGenome 1D-128 bp head if species-conditioned 1 Mb context is desired.
- **Bidirectional** encoders (RiNALMo, AIDO.RNA, OmniGenome, ERNIE-RNA) preferred for regression over causal decoders (Evo 2, HyenaDNA, HELM) — but causal nt-level models remain usable via last-hidden-state.
- **Single-nt tokenization + modern stack** (RiNALMo, AIDO.RNA, OmniGenome) is the safest default for TE regression; k-mer/BPE models (DNABERT, 3UTRBERT, RNAErnie) require pooling that smears ribosome-profile signal.
- **ERNIE-RNA's base-pairing attention bias** is a cheap way to inject secondary-structure prior — worth ablating for delta-TE where structure of 5'UTR matters.
- **Helix-mRNA's parameter efficiency** (5M params beats 50M HELM) makes it an attractive dev-cycle backbone for iterating on delta-TE heads.
- **Evo 2 7B** is the reported overall top performer on mRNABench (Brixi2025 via mRNABench cross-ref); **Orthrus (10M Mamba contrastive)** is Pareto-dominant at small scale — useful lower-bound baseline.
