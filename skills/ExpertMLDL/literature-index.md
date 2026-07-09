---
name: Atta literature index
description: Searchable one-line summary of every paper in Atta's library
type: index
---

# Atta — Literature Index

16 papers distilled across `papers/08_ML_Multimodal_Integration/` and `papers/11_General_CS_AI_Methods/`.

## Foundational architectures (folder 11)

| ID | Citation | One-line | Sections |
|---|---|---|---|
| Vaswani2017 | Vaswani et al. 2017 *NeurIPS* | The Transformer: multi-head attention, encoder–decoder, learned PE → set new SOTA on WMT14 EN-DE/EN-FR | 01, 03, 06, 07, 08, 09 |
| Mamba | Gu & Dao 2023 *arXiv* | Selective SSM with hardware-aware parallel scan; matches/beats Transformer at <2.8B; up to 1M-token context | 01, 02, 03, 04, 06, 07, 08, 09 |
| LeWorldModel | Maes, Le Lidec, Scieur, LeCun, Balestriero 2026 *arXiv* | First end-to-end stable JEPA from raw pixels — 2 loss terms (next-embedding MSE + SIGReg Gaussian regulariser); 15M params, plans 48× faster than FM-based world models | 01, 03, 04, 05, 07, 08, 09 |
| Grafting | Chandrasegaran, Poli, Fu et al. 2025 *arXiv* (Stanford/Liquid AI) | Architecture-search via grafting: replace operators in pretrained DiTs at <2% pretraining cost; testbed on DiT-XL/2 | 01, 02, 03, 04, 05, 06, 07, 08 |
| TiViT | Roschmann, Bouniot, Feofanov, Redko, Akata 2025 *arXiv* (Helmholtz Munich) | Time-series-as-image fed into frozen OpenCLIP ViTs → SOTA TS classification; intermediate layers carry the signal | 01, 03, 04, 06, 07, 09 |
| Fei2022_AGI | (Filename mislabelled.) Actual paper: Cui et al. 2025 *Nature* perspective on multimodal FMs in molecular cell biology | Perspective on multimodal foundation models for cell biology | 01, 03, 04, 08, 09 |
| CALM | Wang et al. 2025 *Findings ACL* | Cross-lingual self-aligning via DPO with translated preference pairs; LoRA-only DPO; bridges translation noise as ceiling | 03, 04, 06, 09 |
| FedGround | Kang et al. 2023 *arXiv* | Survey of federated foundation-model fine-tuning: PEFT, taxonomy, open problems | 06, 07, 08, 09 |
| Coley/EmmaEmb | Rissom, Yanez Sarmiento, Safer, Coley, Renard, Heyne, Iqbal — bioRxiv 2024 (filename corrupted to "Advance Access...") | Decoding protein-LM embedding spaces; ESMC vs ProtT5 ρ≈0.75; embedding-space triage protocol | 01, 03, 04, 07, 08, 09 |
| Dupoux2026 | Dupoux, LeCun, Malik 2026 *arXiv* | Why current AI doesn't autonomously learn; proposes System A (passive) + System B (active) + System M (meta-control) architecture | 08, 09 |

## Multimodal / nucleotide applications (folder 08)

| ID | Citation | One-line | Sections |
|---|---|---|---|
| UTR-LM-Chu | Chu et al. 2024 *Nat Mach Intell* | 5' UTR LM, 6L/16H/dim 128, MLM + auxiliary SS / MFE heads; 211 luciferase wet-lab validation | 01, 03, 05, 06, 07, 09 |
| Ctrl-DNA | Chen et al. 2025 *arXiv* | RL fine-tune of HyenaDNA for cell-type-specific cis-regulatory control; A100 1–2 h; clean 5-seed mean ± s.d. | 02, 05, 06, 07, 09 |
| GeneEmbed-Littman | Littman et al. 2025 *Science* (PRESAGE) | Gene-embedding-based prediction; 5-fold CV; embeddings dominate over architecture for genome-wide perturbation prediction | 03, 04, 07, 09 |
| UTR-DynaPro (mislabel) | Filename says "Shen 2026 SciRep" but content is **duplicate of UTR-LM-Chu** | Same architecture/results as UTR-LM-Chu | redundant — see UTR-LM-Chu rows |
| UTRGAN | Barazandeh et al. 2023 *Science* | GAN for 5' UTR design; 32× mean TE gain; n=3 single-tail t-tests (statistically thin); single-seed | 03, 05, 07, 09 |
| Seq2Image | 2025 *Bioinformatics* | Sequence-to-image transformation for sequence classification; small imbalanced test set; mixed per-arch results | 04, 07 |

## How Atta uses the index

Search by:
- **Section number** to find every paper that contributes to a topic.
- **Paper ID** when a section bullet cites e.g. Mamba, LeWorldModel.
- **Citation** when reasoning about a specific authorship.

Source PDFs live under `/home/juri/Projects/Train_domain_experts/papers/{08,11}/` with the renamed convention.

## Suggested future additions (not yet in library)

- Hoffmann et al. 2022 — Chinchilla scaling laws
- Kaplan et al. 2020 — original scaling laws
- Loshchilov & Hutter 2019 — AdamW
- Su et al. 2021 — RoPE
- Press et al. 2022 — ALiBi
- Shazeer 2020 — GLU variants (SwiGLU)
- Touvron et al. — LLaMA series for design choices
- Dao et al. 2022 — FlashAttention
- Rajbhandari et al. 2020 — ZeRO
- Brown et al. 2020 — GPT-3 (for the scale playbook)
- Tay et al. 2022 — UL2 (mixture of denoisers)
- Rumelhart et al. 1986 — original backprop
