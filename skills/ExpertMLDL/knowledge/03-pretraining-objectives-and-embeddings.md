# Section 03 — Pretraining objectives and embeddings

Atta's framing for this section: pretraining objectives are not interchangeable. MLM, CLM, JEPA, span-corruption, and contrastive each carve a different geometry into the embedding space, each pays a different compute bill, and each has a characteristic failure mode (JEPA collapse, MLM mask-leakage, contrastive shortcut features, CLM left-context bias). Embedding *evaluation* is the second axis: linear probe vs full fine-tune vs zero-shot transfer can disagree, and "useful" beyond benchmark numbers means stable rank-correlation between embedding-space neighborhoods and task-relevant labels.

---

## Vaswani 2017 — supervised seq2seq cross-entropy as the canonical objective

- Sets sequence-to-sequence supervised cross-entropy with label smoothing (ε_ls = 0.1) as the baseline objective for the field.
- Tied input/output embeddings + pre-softmax linear; embeddings scaled by √d_model.
- Sinusoidal vs learned positional encodings: equivalent in the original ablation (Table 3 row E).
- **Failure mode (Atta):** label smoothing trades raw accuracy against perplexity — relevant once you start calibrating regression heads on top of an LM-pretrained backbone.
- **delta-te relevance:** tied-embedding + √d_model scaling is the default for any nucleotide LM; smoothing's accuracy/perplexity tradeoff matters when calibrating a downstream TE regressor.

## Mamba — pure causal LM (next-token cross-entropy) across language, DNA, audio

- Pure next-token prediction. No masking, no contrastive term.
- Tokenizer: GPT-NeoX-20B for language (matches Pythia for fair eval); single-nucleotide tokenization for DNA (HyenaDNA-style).
- Real-valued SSM state by default; complex state only used for audio.
- Ablations: S4-real ≈ S4-complex on language (~10.3 perplexity); selective S6 reaches 8.71 perplexity, closing most of the gap to Transformer++.
- **delta-te relevance:** causal LM is sufficient pretraining for nucleotide context; selectivity replaces masked-LM-style content awareness; single-nucleotide tokenization scales to million-bp context.

## LeWorldModel — JEPA with provable anti-collapse via SIGReg

- Two-term latent-prediction objective: `L = L_pred + λ · L_SIGReg`.
- `L_pred = ‖ẑ_{t+1} − z_{t+1}‖²` (MSE with teacher forcing in latent space).
- **SIGReg**: project embeddings onto M = 1024 random unit-norm directions on S^{d−1}, compute the univariate Epps–Pulley test statistic against N(0,1) per direction, average. By Cramér–Wold, matching all 1D marginals ⇒ matching joint Gaussian.
- No EMA, no stop-gradient, no reconstruction loss, no reward. Drops 6 hyperparameters (PLDM uses VICReg with 7 terms) to 1 (λ).
- Hyperparams: λ = 0.1, M = 1024 projections; integration via trapezoid quadrature with T nodes uniform in [0.2, 4]. Bisection grid search log(n) vs PLDM's polynomial n⁶.
- Ablations: embedding dim has a threshold below which performance collapses, then saturates. M and integration knots are negligible above threshold. ResNet-18 vs ViT encoder comparable — method largely architecture-agnostic. Fails on Two-Room (low intrinsic dimensionality) where the Gaussian prior in high-dim latent is hard to satisfy.
- **Failure mode / Atta's red flags:** "provable" anti-collapse is asymptotic in M; finite-M bound not given. Single-seed training curves for PushT vs PLDM. Bisection-search claim presumes monotone λ landscape, untested. No ImageNet-scale pretraining with SIGReg.
- **delta-te relevance:** SIGReg is a candidate anti-collapse regularizer for JEPA-style training on transcript pairs (e.g. masked-segment prediction at the latent level). Bisection-tunable hyperparameter is attractive for limited compute.

## Grafting — activation distillation as initialization objective

- `L(θ) = E[L_reg(g_θ(z_t,t,c), f_φ(z_t,t,c))]`, regression over diffusion-trajectory activations.
- L1 vs L2 vs Huber (δ = 1.0): MHA prefers L1 (FID 2.51) due to outlier-heavy attention activations in deep layers; MLP prefers L2 (FID 2.33) — MLPs have ~2× more params than MHA (10.6M vs 5.3M) and tolerate quadratic loss. Activations have large variance especially in deeper layers.
- 8K samples sufficient for Stage 1 init. Self-grafting random init → FID 76 (MHA) / 297 (MLP), confirming the activation-aware regression objective is essential.
- **delta-te relevance:** if a pretrained nucleotide model (HyenaDNA, Mamba-DNA, …) is reused and an inner operator swapped, the L1-for-attention / L2-for-MLP rule generalizes.

---

## TiViT — pretraining objective dictates *which layer* is most useful, and orthogonal objectives ensemble for free

- Compares three pretraining paradigms on the same downstream (UCR/UEA classification, frozen backbone, linear probe):
  - CLIP (contrastive image–text, OpenCLIP on LAION-2B)
  - SigLIP 2 (sigmoid contrastive + captioning + self-distillation + masked prediction, WebLI 10B)
  - DINOv2 (self-distillation + masked image modeling, LVD-142M)
- All evaluations on a single V100 16GB; no further pretraining done by authors.
- **Best-layer-by-objective** (linear probe on UCR average):
  - CLIP layer 14/33 ≈ 42%
  - SigLIP 2 layer 10/28 ≈ 36%
  - DINOv2 layer 15/25 ≈ 60%
  - Text-aligned models peak earlier than image-only DINOv2.
- Intrinsic dimension (TWO-NN, DADApy) tracks downstream accuracy and peaks at the same intermediate depth.
- Mutual k-NN alignment between Mantis (TSFM, contrastive) and Moment (TSFM, masked) is low (0.319) — different objectives → orthogonal features → naive concatenation fusion adds 1.4%.
- TiViT-CLIP + Mantis fusion: 83.0% UCR, 73.7% UEA — best.
- **Failure mode / red flags:** explanation for early-vs-late peak is qualitative. Mutual k-NN at k = 10 is coarse. Fusion is concatenation, not learned.
- **delta-te relevance:** "different objective ⇒ orthogonal embeddings ⇒ ensemble wins" generalizes. For delta-te, fusing a contrastively-pretrained UTR encoder (RNA-FM-style) with an MLM+structure UTR encoder (UTR-LM-style) before the regression head is likely free accuracy.

## UTR-LM (Chu) — multi-task pretraining (MLM + SS + MFE) is the right template for TE

Two complementary write-ups in the input collapse here.

- Three losses summed during pretraining:
  1. **MN (Masked Nucleotide):** standard BERT MLM at 15% mask rate, cross-entropy reconstruction (Eq. 1).
  2. **SS (Secondary Structure):** cross-entropy on ViennaRNA-derived dot-bracket symbol at the same masked positions.
  3. **MFE (Minimum Free Energy):** MSE on scalar MFE from ViennaRNA, regressed from [CLS].
- Hyperparams: mask ratio 15%; max 200 epochs / 2 days. Loss weights between the three objectives **not specified** in the main text.
- Pretraining corpus: 214k Ensembl 5'UTRs across 5 species + downstream-library raw sequences (synthetic eGFP/mCherry libs ~280k each, plus 28k human endogenous).
- **Ablations on objective composition:**
  - For TE (MFE-correlated): SS + MFE auxiliaries strictly improve; downstream-library + MFE markedly help; SS alone or downstream-library alone can degrade performance (attributed to truncation bias). Final TE variant beats Cao-RF by ~8%.
  - For MRL: baseline MLM-only is already strong; SS + MFE + downstream-library variant chosen as final ("UTR-LM MRL") with marginal but consistent gains. MRL is more about Kozak / GC near AUG than global folding.
  - Adding handcrafted biological features (BF) downstream gives only minor gains and is dropped from final.
- **Pretrain vs random-init vs frozen** (Fig. 2d MRL, Fig. 3d TE): full fine-tune of pretrained weights wins consistently. Random-init even with full fine-tune does not match. Frozen backbone underperforms — semantic information is in the weights but representation needs adaptation.
- **Embedding-quality probes:** Silhouette score (Fig. 6b) — UTR-LM gives significantly better species separation than 4-mer baseline. UMAP coloured by MFE (Fig. 6c) shows UTR-LM captures MFE variance while 4-mer fails. Attention at positions 1–6 aligns with the Kozak consensus (CCACC) and uATG identification matches biology — qualitative interpretability, not quantitative.
- **Failure mode / Atta's red flags:** multi-task loss weights not reported; no seed variance for pretraining runs. Inclusion of the *downstream library* in pretraining is a partial leakage between pretrain and downstream eval (authors frame it as a feature). MFE labels come from ViennaRNA, so the model partially distills ViennaRNA rather than learning de novo physics.
- **delta-te relevance:** the closest direct template — MLM + auxiliary structure/energy regression on 5'UTRs is the foundation we'd build on. The 8% TE improvement from MFE supervision is the single most relevant result in this section. Polly + Riba should align on whether SS labels are computed on-the-fly (slow, ViennaRNA) or precomputed once.

## Fei2022 (AGI) — unified prompt-conditional generation across self-supervised, cross-modal, supervised

- All training tasks framed as conditional token generation with prompt tokens (e.g. `<mRNA> → <protein>` for cross-modal, `<knockout: X> <t+1>` for perturbation).
- Mix of MLM, next-token, cross-modal contrastive (positive pairs = different modalities of the same cell), and supervised meta-info (age, gender, disease).
- **Limitations:** speculative; no benchmark numbers from this paper.

---

## PRESAGE (Littman) — when data is limited, *which embeddings you ingest* dominates architecture

- Two strategies for converting heterogeneous knowledge into per-gene vectors:
  1. **Graph sources** (GO, Reactome, STRING, MSigDB): node2vec embeddings.
  2. **Tabular sources** (ESM, BioGPT, GenePT, Perturb-seq from other systems, Optical Pooled Screens, viability screens): PCA per-gene PC scores.
- 40 knowledge sources combined. PCA dimensionality not specified in main text.
- **Ablations:**
  - Linear (elastic net) and kNN baselines on the concatenated embeddings reach 70–87% of full PRESAGE performance.
  - The neural net adds only 3.6–8.1% on effect-size AUROC and 13.6–30.9% on direction cosine.
  - Cross-system Perturb-seq embeddings are by far the most valuable source: adding them turns PRESAGE → PRESAGE(+Perturb-seq) and widens the lead over scLAMBDA from 6–10% to >20% on AUROC.
  - PRESAGE matches/exceeds GEARS, scGPT, scLAMBDA when each variant is restricted to the same knowledge source as the baseline (Extended Data Fig. 7) — argues the architecture isn't worse, the embedding integration is just better.
- **Failure mode / Atta's red flags:** the "knowledge selection > architecture" claim rests on small architecture variants (linear, kNN, MLP); no 100M+ transformer baseline. No seed variance — bootstrap CIs are over evaluation samples not training reruns.
- **delta-te relevance:** for delta-te (data-scarce), pretraining + feature aggregation choices likely outweigh attention-vs-SSM. The cross-system Perturb-seq analog for delta-te = ribo-seq across many cell lines.

## CALM — DPO with self-consistency labels (label-free preference construction)

- Three-stage pipeline: (1) sample m = 3 multilingual CoT chains per question across {EN, EN→FR, EN→CN}; (2) majority vote across language samples to pick the positive answer; (3) form (positive, negative) preference pairs and run DPO. The preferred answer's explanation is translated into the language of the negative when constructing the pair, so preference pairs are language-aligned.
- Preference pairs: 17,244 from MEDQA, 2,168 from X-CSQA. NVIDIA A100-SXM-80GB. Base models 7–8B params (Llama3-8B-Instruct, Mistral-7B-Instruct-v0.2, Self-RAG).
- **delta-te relevance:** indirect — illustrates that majority-vote consensus across diverse decoders can act as a label-free pretraining/alignment signal, conceptually similar to MFE-from-ViennaRNA (cheap noisy labels). Probably skip for delta-te-specific decisions.

---

## Coley / Rissom (EmmaEmb) — quantitative cross-space comparison framework for pretrained embeddings

- Two analysis families:
  1. **Feature-distribution:** KNN feature-alignment score (fraction of k-NN sharing class label, range 0–1); KNN class-mixing matrix (counts of cross-class neighbours).
  2. **Pairwise space comparison:** global Spearman rank-correlation of pairwise distances; cross-space neighbourhood similarity (overlap of k-NN sets per sample). Distances: cosine, Euclidean, Manhattan (and normalized variants).
- Implemented in EmmaEmb (scikit-learn + Plotly; github.com/broadinstitute/EmmaEmb).
- Hyperparams: k = 100 cosine for DeepLoc; k = 10 cosine for PLA2G2 local analysis. Heuristic: k ≈ 10% of N, capped at smallest class size.
- Datasets: DeepLoc v1.0 train (11,231 eukaryotic protein seqs, 10 subcellular-localization classes); PLA2G2 (446 proteins, 7 species, 11 enzyme classes).
- **Findings:**
  - KNN-alignment ranking: ProtT5 > ESM2 > Ankh > ProstT5 (one-sided Wilcoxon, all p < 0.0001 on n = 11,231; ranked-biserial r between 0.12 and 0.46) — matches independently reported supervised light-attention performance ranking.
  - ProtT5 per-class KNN scores correlate ρ = 0.97 (p < 0.0001) with downstream light-attention test accuracy.
  - KNN class-mixing predicted the most-confused class for 8/10 DeepLoc classes vs the supervised classifier.
  - ProtT5 / ESMC global Spearman = 0.75 on PLA2G2, but local (k = 10) neighbourhoods diverge — global vs local can disagree (bird proteins shifted globally but locally stable; squamate/reptile proteins flipped locally without global signal).
- **Failure mode / red flags:** embedding-space proxy doesn't account for nonlinear subspace structure that supervised heads can exploit; explicitly cites Schmirler et al. 2024 — pretrained-embedding ranking ≠ post-fine-tuning ranking. Single dataset for cross-space comparison (PLA2G2, n = 446); no seed/randomness analysis on KNN choices.
- **delta-te relevance:** before committing GPU-weeks to fine-tuning a nucleotide LM, compute KNN feature-alignment of pretrained-embedding distributions against translation-relevant labels (TE bin, codon-optimality class, uORF presence) to triage candidate backbones.

## UTRGAN — learned latent ℝ⁴⁰ → 5'UTR with downstream-target gradient ascent

- WGAN-GP latent z ∈ N(0, I)⁴⁰ produces variable-length one-hot UTRs (64–128 bp).
- Optimization is in latent space via gradient ascent against frozen scoring nets: Xpresso (log-TPM), FramePool (MRL), MTtrans-3R (TE). Three differentiable reward heads, no joint training.
- **delta-te relevance:** demonstrates that training a TE-relevant latent on UTRs is tractable with modest data (33,250 sequences). The work uses MRL/TE *predictors* (FramePool CNN with frame-pool layer; MTtrans multi-head ribo-seq + MPRA) rather than learning a generic delta-te embedding — those predictor architectures are direct prior art for what delta-te must beat.

---

## Atta's takeaway for delta-te

- **Use MLM + auxiliary structure/energy heads, not pure CLM.** UTR-LM's 8% TE improvement from MFE auxiliary supervision is the single strongest signal in this section. Causal LM (Mamba-style) is sufficient for *context* but TE depends on bidirectional folding-aware features that MLM + SS + MFE provides. Pretrain on 214k-scale Ensembl 5'UTRs with mask ratio 15%; treat ViennaRNA-derived SS/MFE as cheap noisy labels for the auxiliary heads.
- **Hold out the downstream library from pretraining.** UTR-LM included it and got partial leakage. delta-te should not — even at the cost of some pretraining gain — because the regression-on-TE eval will otherwise be inflated.
- **Plan for embedding-distribution triage before fine-tuning.** Use the EmmaEmb workflow (KNN feature-alignment, k ≈ 10% of N) to rank candidate backbones (UTR-LM-Chu, RNA-FM, HyenaDNA, Mamba-DNA) against TE-relevant label proxies *before* committing GPU-weeks. Coley's ProtT5 ρ = 0.97 against downstream accuracy is the cleanest "cheap proxy works" result available.
- **JEPA only as a stretch goal, with SIGReg for collapse.** If we ever want a non-reconstructive pretraining objective on transcript pairs, SIGReg's single-λ recipe (λ = 0.1, M = 1024) is the lowest-hyperparameter anti-collapse option. But the input gives no evidence JEPA beats MLM+SS+MFE for TE-style downstream regression; defer until the MLM baseline is saturated.
- **Fuse two pretraining objectives at the embedding layer.** TiViT shows that orthogonal objectives ensemble for ~1.4% free; PRESAGE shows that integration of multiple embedding sources can dwarf architectural improvements (3.6–8.1% from neural net vs 70–87% recoverable by linear/kNN on the right concatenated embeddings). For delta-te, concatenate a contrastive UTR encoder with an MLM+structure UTR encoder before the regression head, and watch the *layer-depth* curve — TiViT's intermediate-layer peak (CLIP at 14/33, DINOv2 at 15/25) suggests the last-layer representation is rarely the right one to probe.

---

## Contradictions across papers

- **"Pretraining objective vs architecture, which dominates?"** PRESAGE argues knowledge-source / embedding-integration dominates over architecture (linear/kNN reach 70–87% of full performance). Mamba's selective S6 vs Transformer++ ablation (8.71 vs ~10.3 perplexity at fixed CLM objective) implies architecture matters substantially at fixed objective. These are consistent only if read as "at small data and rich-embedding regime, architecture is secondary; at large data and fixed objective, architecture closes the remaining gap." For delta-te (small data) this favours PRESAGE-style integration over architecture obsession.
- **"Should the downstream library be in pretraining?"** UTR-LM-Chu includes it and reports it as a feature for TE; the same write-up flags it as partial data leakage. The paper itself is internally ambivalent. delta-te should treat this as a contradiction-by-design and exclude.
- **"Frozen backbone vs full fine-tune."** UTR-LM-Chu: frozen underperforms fine-tune (semantic info is there but representation needs adaptation). TiViT: frozen backbone with linear probe is the *evaluation protocol* that surfaces the orthogonal-objective fusion gain. Not a true contradiction — different goals (downstream accuracy vs comparing pretraining objectives) — but it means delta-te must decide *which question it's answering* before picking an eval protocol.
- **"Best layer for downstream."** TiViT: intermediate layers consistently beat last layer across CLIP/SigLIP 2/DINOv2. UTR-LM-Chu: uses [CLS] for MFE regression and final-layer attention for interpretability. Implication for delta-te: probe multiple layers, do not assume the final layer is best for TE regression.
