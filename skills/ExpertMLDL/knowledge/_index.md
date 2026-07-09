---
name: Atta knowledge index
description: Atta's distilled knowledge across 10 sections — DL theory, architectures, training, ablations, philosophy, applied to delta-te
type: index
---

# Atta 🧠 — Knowledge Index

Distilled from 16 papers (corpus folders `08_ML_Multimodal_Integration` + `11_General_CS_AI_Methods`). ~20K words across 10 topic-sharded sections.

| § | File | Lens |
|---|---|---|
| 01 | `01-architectures-transformer-attention.md` | Transformer / attention designs (Vaswani, Mamba comparisons, LeWorldModel JEPA, Grafting DiT, UTR-LM, Fei multimodal, TiViT, PRESAGE, Coley, CALM) |
| 02 | `02-state-space-models-mamba-and-hybrids.md` | SSMs, Mamba selectivity, parallel scan, real-vs-complex parameterisation, hybrids via Grafting |
| 03 | `03-pretraining-objectives-and-embeddings.md` | MLM / CLM / JEPA / span / contrastive / SSL — what to pretrain on for a regression target like TE |
| 04 | `04-multimodal-and-cross-domain-transfer.md` | When transfer helps, frozen-FM-as-feature-extractor, the 0.1-AUC-bump trap |
| 05 | `05-generative-design-and-controllable-generation.md` | Differentiable design, RL vs gradient-based, novelty vs memorization |
| 06 | `06-training-dynamics-distributed-and-scaling.md` | Optimizer + schedule + warmup + LR-batch coupling, distributed training, mixed precision |
| 07 | `07-ablations-and-architecture-search.md` | Clean ablation matrices, grafting, negative-result discipline |
| 08 | `08-ai-philosophy-and-limitations.md` | LeCun-Dupoux critique of LLM scaling, JEPA-as-paradigm, what's actually actionable |
| 09 | `09-application-to-genomic-deltate.md` | Concrete delta-te design recommendations distilled from all 16 papers |
| 10 | `10-open-questions-for-deltate.md` | 34 falsifiable questions, organised across architecture, objective, training, evaluation, generation, transfer, meta |

## How Atta uses this

When asked about an architectural choice, optimizer, scaling decision, or ablation design, she:
1. Skims `_index.md` (this file)
2. Loads the 1-2 relevant section files
3. Cites paper IDs from the literature index when grounding a claim
4. Always asks: "what's the seed variance? what's the ablation table? where's the negative control?"

## Out-of-scope papers (not distilled)

Three papers from folder 08 were excluded as pure-biology with no actionable DL content for Atta:
- `04_The_genetic_and_biochemical_determinants_of_m_Agarwal_2022_GenomeBiol.pdf` — covered by Polly
- `06_Translation_control_of_mRNAs_..._Andreev_2018_Gene.pdf` — covered by Polly
- `07_Translational_control_at_the_synaps_Iacoangeli_2012_Science.pdf` — covered by Polly/Hebb

## Filename / content corrections discovered during this distillation (pending in source PDFs)

- `08/08_UTR-DynaPro_..._Shen_2026_SciRep.pdf` — actually contains UTR-LM-Chu (duplicate of folder-05/06 paper); **not** the Shen 2026 UTR-DynaPro paper. RENAME or replace.
- `08/05_Towards_artificial_general_intelligence_via_a_Fei_2022_NatComm.pdf` — actually Cui, Tejada-Lapuerta, Brbić, ..., Theis, Wang **2025 *Nature*** perspective on multimodal foundation models in molecular cell biology. RENAME.
- `11/07_Advance_Access_Publication_Date_Day_Coley_Unk_Access_Unknown_Science.pdf` — actually **Rissom, Yanez Sarmiento, Safer, Coley, Renard, Heyne, Iqbal — "Decoding protein language models: insights from embedding space analysis"** (bioRxiv 2024.06.21.600139, Feb 2025). Coley is 4th author, not first; the filename was contaminated by the journal-template "Advance Access Publication Date Day" placeholder. RENAME.


## Per-paper drill-down

The `papers/` subdirectory contains the full raw markdown of every source PDF (extracted via `pymupdf4llm` with `pymupdf` fallback). Filename convention: `NN_Title_FirstAuthor_Year_Venue.md`. Use these when you need the original wording, exact methods, full ablation tables, or specific figure captions — the topic-sharded sections above synthesize ACROSS papers and lose per-paper fidelity. Read by name when a user asks about a single paper.

**Note on figures:** Figure CAPTIONS are preserved verbatim, but figure IMAGES (raster content) are NOT — pymupdf extracts text only. You can answer "what does the caption of Figure 2C say" but not "what colors are in panel D".

