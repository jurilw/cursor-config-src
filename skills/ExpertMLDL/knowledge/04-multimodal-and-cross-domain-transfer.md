# Section 04 — Multimodal & cross-domain transfer

Atta's lens: when does transfer actually help, what alignment trick is being used (CLIP-style joint encoder, frozen-foundation-as-feature-extractor, sequence-to-image hack), how is the transferred representation evaluated (linear probe vs full fine-tune), and is the headline gain a real signal or a 0.1-AUC noise bump dressed up as a result?

---

## Mamba — single architecture across language, DNA, and audio

- **Setup.** The same Mamba block is dropped into three modalities: tokenized text, single-nucleotide DNA, and raw audio waveforms (SaShiMi U-Net pattern: S4+MLP blocks replaced by Mamba blocks).
- **Quantitative results.**
  - Audio (YouTubeMix BPB): Mamba beats SaShiMi at all sequence lengths up to 1M.
  - Audio generation (SC09 FID): Mamba-Mamba center+outer reaches **FID 0.94 at 6.1M params**, vs DiffWave **FID 1.92 at 24.1M**.
  - DNA species classification (great apes, ~99% shared DNA): **Mamba-7M outperforms HyenaDNA-1.4M** and continues to scale with context length.
  - Audio is the one modality where complex SSMs beat real-valued SSMs.
- **Atta's read.** This is "same primitive, three modalities" rather than true multimodal transfer (no shared model is run across modalities, just a shared architecture). Useful as evidence that the inductive bias generalises; not evidence of cross-domain feature reuse. The continuous-vs-discrete split matters: DNA is discrete, so real-valued SSM is the right default for delta-te.

---

## Grafting — cross-task transfer via PixArt-Σ text-to-image grafting

- **Setup.** Graft a pretrained PixArt-Σ DiT (28 layers, 16384 tokens at 2048×2048) by replacing 50% of MHA layers (layers 8, 10, 12, 14, 16, 18, 20–27) with Hyena-X. Two-stage adaptation: Stage 1 — 8K synthetic image–text pairs with L1 regression. Stage 2 — LoRA rank=64 on 12K synthetic pairs (because no public PixArt-Σ training data is available).
- **Compute / latency.** 20-step DPM Solver inference. H100 batch=2 latency: baseline **235.46 ms** → 50% Hyena-X **164.58 ms (1.43× speedup)**; 29% replacement → **194.95 ms (1.21×)**. MHA accounts for **62% of generation latency**, so it is the right target.
- **Quality (Table 5).** GenEval overall **49.75 (baseline) → 47.78 (50% grafted)**.
- **Atta's red flags.** 12K synthetic image–text pairs is tiny and uncurated; LoRA rank=64 may itself be the bottleneck; failures are blamed on "low-quality synthetic data" with no controlled comparison; no prompt-distribution-shift analysis.

---

## LeWorldModel — cross-environment generalisation across 4 control tasks

- **Setup.** A single 15M-parameter ViT+predictor with frozen hyperparameters is run on Push-T, OGBench-Cube, Two-Room, and Reacher. Probes (linear / MLP) are trained on the frozen world-model representations to recover physical quantities (agent location, block location, block angle).
- **Quantitative results.**
  - Push-T: **LeWM 96 vs PLDM 78**.
  - Reacher: **LeWM 86 vs PLDM 78**.
  - Most envs: LeWM ≈ DINO-WM.
  - Two-Room: **LeWM 87 vs PLDM 100, DINO-WM 100** — Gaussian prior fails on a low-intrinsic-dim environment.
  - Probe MSE/r values match DINO-WM on most physical quantities.
- **Atta's red flags.** Probe results are reported as MSE/r without seed variance. DINO-WM uses DINOv2 pretrained on 124M images — the comparison is acknowledged as a confound but never subtracted. Cross-environment hyperparameter freezing is the strongest claim; the cross-foundation-model comparison is undercooked.

---

## TiViT — time-series → image, frozen vision FM as feature extractor

- **Setup.** Convert univariate time series into a grayscale 2D image (stack of patches) and feed it to a **frozen** ImageNet/LAION-pretrained ViT, then train a linear probe. Multivariate handled per-channel.
- **Headline numbers.**
  - **TiViT-CLIP (frozen, linear probe) 81.3% on UCR vs Mantis (TSFM, 8M params, pretrained on 2M time series) 80.1%** — paired t-test **p = 0.03**.
  - UEA: **72.0% vs Mantis 72.4%** — statistical tie.
  - Combined TiViT + Mantis: **83.0% / 73.7%**.
  - Subset with fewest training samples: **TiViT 89.8 vs Mantis 86.6**.
  - Longest series: **75.0 vs 70.5**.
  - Tie on large-N and short-series subsets.
- **Costs.** Inference is **24× more expensive than Mantis** (one ViT forward per channel).
- **Atta's red flags.** Only linear probe and nearest-centroid are evaluated; full fine-tune is unexplored. Per-channel processing for multivariate data is brittle.
- **Why this matters.** This is the cleanest evidence in the section that a frozen non-domain foundation model, accessed via a linear probe on the right intermediate layer, can match a domain-specific FM. For delta-te it justifies a cheap baseline: probe frozen Evo / RNA-FM / NT layer-by-layer with LBFGS linear probes before training anything new.

---

## Fei2022_AGI — roadmap for unified omics tokenisation

- **Setup.** Multi-resolution tokens (nucleotide k-mer → motif → gene → protein), early fusion at the tokenisation stage, knowledge-graph-derived gene embeddings (Reactome / GO graph embeddings) as token initialisation. Spans DNA / RNA / protein / spatial / metabolomics.
- **Atta's red flags.** No empirical demonstration. KG-init for token embeddings is named but the architecture is not specified. Cites scGPT, Geneformer, scBERT but does not benchmark them critically.

---

## Seq2Image — sequence → 2D topological image (CGR + Rips complex) for use with vision DL

- **Setup.** Discrete biological sequence → 2D Chaos Game Representation coordinates (recursive midpoint mapping, α ∈ (0,1), fixed corner per alphabet symbol) → pairwise Euclidean distance matrix → Rips complex with threshold **ε = 0.3** (vertices and edges only, higher-order simplices skipped) → matplotlib render → standard CNN or pretrained ImageNet ViT.
- **Hyperparameters.** ε = 0.3 chosen on validation, no sweep. 80/20 train/test, 70/30 train/val with stratified sampling. Custom CNNs (1, 3, 4 layers, conv+ReLU+maxpool). Pretrained backbones: ResNet-50, EfficientNet, DenseNet, VGG19. LR / batch / optimizer not reported.
- **Compute.** Intel Xeon E7-4850 CPU (no GPU), 3023 GB RAM. Datasets are tiny: Breast 949, Lung 901 peptide sequences with 4 imbalanced classes (e.g., breast: 750 inactive-virtual / 18 very-active / 83 / 98).
- **Quantitative results.**
  - ResNet on CGR-Rips images: **86.8% breast, 94.5% lung** (best).
  - FCGR baseline with 3-layer CNN: **80.0% breast, 93.0% lung**.
  - **F1-macro 0.464** on breast — the model is far from solved despite the headline accuracy.
  - EfficientNet & DenseNet collapse to ~10–80% accuracy with **ROC-AUC ≈ 0.5** (i.e., predicting majority class). One reported point: **acc 8.9%, F1 0.014**.
  - McNemar **p < 0.005 (breast), p < 0.004 (lung)** vs FCGR.
  - 4-layer CNN training time: **56,873 s** on CPU.
- **Atta's red flags.**
  - Massive class imbalance (e.g., 750 vs 18 vs 83 vs 98) and tiny test sets (~190 sequences) make accuracy near-trivial.
  - EfficientNet / DenseNet blowups are reported without diagnosis.
  - No seed reporting, no cross-validation, single train/test split.
  - The "PAC-Bayes generalisation bound" (Theorem 1) depends on an opaque "effective dimension d" that is never estimated.
  - "Robustness to perturbations" is asserted theoretically with no perturbation experiment.
  - ε = 0.3 picked without ablation.
  - CPU-only — some configurations likely undertrained.
- **Atta's read.** Cautionary tale. CGR is a deterministic injection; for delta-te (regression target on sequences ~100–1000 nt) it is extremely unlikely that bouncing through a 2D image plus a CNN beats a transformer over the raw nucleotides. Skip.

---

## UTR-LM-Chu — cross-task transfer within 5'UTR biology

- **Setup.** A single 5'UTR backbone fine-tuned per task. For IRES, contrastive learning pairs each sequence with a randomly chosen opposite-label partner; the loss combines MN cross-entropy, binary CE on the IRES label, and a contrastive term that pushes the predicted IRES probabilities of the pair apart (Eq. 4–5).
- **Quantitative results.** Zero-shot transfer of UTR-LM-MRL and UTR-LM-TE to a new wet-lab RLU task (no further training) **beats Optimus by >1× in Spearman R**. Fine-tuning on in-house RLU data improves further. Within-domain transfer covers MRL, TE, EL, IRES, RLU on the same backbone.
- **Atta's read.** Rare clean cross-task transfer evidence inside one biological domain. Direct precedent for delta-te: one shared 5'UTR backbone serving multiple translation-related heads.

---

## CALM — cross-lingual and cross-dataset transfer in QA

- **Quantitative results.**
  - Train on MEDQA, test on X-CSQA (and the reverse): **out-of-domain accuracy beats SFT in-domain accuracy** (Table 3).
  - Cross-lingual: training only on EN, then EN+FR, then EN+FR+CN improves accuracy on **untrained Italian, German, and Japanese** (Table 10).
- **Atta's read.** The alignment is happening at a language-agnostic representation level. For delta-te the analog is whether a model trained on one set of organisms / cell types generalises zero-shot to another.

---

## PRESAGE — cross-cell-line transfer dominates the signal

- **Quantitative results.** Adding Perturb-seq from other cell lines (Jurkat, RPE1, HepG2 → K562) as a feature is the largest single performance boost.
  - Essential genes: **+123.6% (PRESAGE) and +213.9% (PRESAGE+Perturb-seq) cosine similarity vs scLAMBDA**.
  - Non-essential genes: gain collapses to **~10%** — non-essential responses are more cell-line-specific and the cross-system priors do not cover them.
- **Atta's read.** Direct analog for delta-te: TE is cell-type-dependent, and cross-cell-line ribo-seq embeddings would be the equivalent of cross-system Perturb-seq embeddings here. Worth budgeting for.

---

## Coley (Rissom et al.) — ProstT5 (sequence + structure) vs sequence-only protein LMs

- **Setup.** ProstT5 is ProtT5 fine-tuned on sequence↔structure translation — the only multimodal model in the head-to-head with three other ~3B-class sequence-only protein LMs.
- **Quantitative result.** ProstT5 ranks **worst** on DeepLoc subcellular-localisation KNN-alignment among the four 3B-class models.
- **Atta's red flag.** Single task; KNN-alignment in embedding space may miss structural information that only emerges with a supervised head. Still, "added structure → better embeddings" is not free.

---

## Atta's takeaway for delta-te

- **Frozen non-genomic FMs are a real baseline, not a strawman.** TiViT shows a frozen LAION-pretrained ViT with a linear probe matches an 8M-parameter time-series FM trained on 2M series (81.3 vs 80.1, p=0.03). The right move for delta-te is to probe frozen Evo / RNA-FM / NT layer-by-layer with LBFGS linear probes before pretraining anything new — this is cheap, statistically informative, and rules out the "we threw a foundation model at it for 0.1 AUC" failure mode.
- **Borrowing from non-genomic foundation models for delta-te is mostly unrealistic.** Mamba and grafting show architecture transfers across modalities, but no evidence here suggests vision/text features map onto translation efficiency. Seq2Image's CGR-to-CNN route is a cautionary tale: F1-macro 0.464 on breast and EfficientNet/DenseNet collapsing to ROC-AUC ≈ 0.5 demonstrate that bouncing a sequence through a 2D image hack typically destroys signal.
- **The strongest transfer signals in this section are within-domain.** UTR-LM-Chu's zero-shot transfer from MRL/TE to RLU (>1× Spearman vs Optimus) and PRESAGE's +123.6%/+213.9% cosine-similarity gain on essential genes via cross-cell-line Perturb-seq are the precedents that actually generalise to delta-te. Cross-cell-line ribo-seq embeddings should be in scope; vision FMs should not.
- **Always separate linear probe from fine-tune.** TiViT only reports linear probe and nearest-centroid; ProstT5 is judged on KNN-alignment alone. These are upper-bound-friendly evaluations and can mask both wins (where fine-tune would surpass) and losses (where structure information needs a head to surface). For delta-te, every transfer claim needs both linear probe (representation quality) and a fine-tune head (deployment-relevant performance).
- **Watch out for "compared against a confounded baseline".** LeWorldModel matches DINO-WM but DINO-WM was pretrained on 124M images; PRESAGE's gain on non-essential genes drops to ~10% because cross-system priors do not cover cell-line-specific responses; Grafting blames synthetic-data quality without controlling for it. For delta-te, every "transfer helped" claim must come with seed variance and a matched-pretraining-budget control — otherwise the 0.1-AUC bump is noise.
