# Foundation models for cells — Omi's brief tour

The "cell foundation model" space exploded 2023-2025. Omi's job is to keep them straight: what was pretrained on, what objective, what's the realistic use case, what's hype.

This is a **moving target**; verify versions against the literature before relying on a specific claim.

## Family tree (as of 2026 — Omi's mental model)

```
                            cell foundation models
                                     |
        ----------------------------+----------------------------
        |                            |                             |
   gene-token LMs              cell-token / sample-token       multimodal FMs
   (rank-based)                 (continuous expression)         (scRNA + ATAC + ...)
        |                            |                             |
  Geneformer (2023 Nature)     scFoundation (2024 NatMethods)   Cui/Theis 2025 NatPersp
  scGPT (2024 NatMethods)      UCE (2023 bioRxiv)                MultiVI (2023)
  scELMo (2024)                Geneformer-XL                     Lance/Multigrate 2022
                                                                  Cao MultiVI 2022
```

## Quick comparison

| Model | Tokenization | Pretrain corpus | Pretrain objective | Sweet-spot use |
|-------|--------------|-----------------|---------------------|----------------|
| **Geneformer** | rank-encoded genes (top-N by expression) | ~30M scRNA-seq cells | MLM on gene tokens | Fine-tune classifiers; perturbation prediction; lineage inference |
| **scGPT** | gene + expression value tokens | ~33M cells | Generative pretraining (cell-conditional next-token) | Zero-shot integration; cell-type annotation; perturbation |
| **scFoundation** | continuous expression (read-depth conditioned) | ~50M cells | Masked autoencoder w/ depth conditioning | Robust embeddings across sequencing depths |
| **UCE** (Universal Cell Embeddings) | gene embedding + cell-context | 30M cells across species | Contrastive | Cross-species mapping |
| **Cui 2025 (perspective)** | survey — not a model itself | n/a | n/a | **THE reading** for landscape framing |
| **MOFA / MOFA+ / MEFISTO** | not an FM — factor model | n/a | factor analysis | Integration without deep learning |
| **MultiVI / scVI** | VAE | n/a | ELBO | Probabilistic integration; uncertainty |

## What foundation models for cells are **not**

- **Not databases**: they don't retrieve specific cells from training; they encode patterns. Don't ask "show me Liu 2023 patient 4 cluster 12" — that's not what they do.
- **Not zero-shot oracles**: zero-shot performance gaps vs supervised baselines are still real for hard tasks (cross-modality, rare cell types).
- **Not better at every benchmark**: Wang 2025 (cell embedding metrics) and Geneformer authors themselves have shown task-specific limits.
- **Not free of pretraining bias**: trained on largely human PBMCs + reference atlases; performance drops on under-represented tissues / organisms.

## When to use a foundation model vs a simpler approach

| Situation | Use FM | Use simpler (Seurat / Scanpy / MOFA / DESeq2) |
|-----------|--------|------------------------------------------------|
| Small dataset, well-characterised tissue | | ✓ |
| Cross-study integration, novel tissue | ✓ | |
| Perturbation prediction | ✓ | |
| Differential expression between two conditions | | ✓ |
| Cell-type annotation on a covered tissue type | ✓ (fast) | |
| Cell-type annotation on a rare tissue / organism | (with caution) | ✓ + manual marker checking |
| Subtle phenotypic gradient | | ✓ — DE is more interpretable |

## Practical advice for delta-te

The delta-te embedding is **nucleotide-level**, not cell-level. The cell foundation models discussed here operate at expression vectors, not sequence. So the question is **conditioning**: can a cell-level FM give us a "cell-state" vector that conditions a sequence-level model?

Two viable paths:
1. **Pre-compute cell-state embeddings** (Geneformer or scFoundation on the cell line of interest) and concatenate as global conditioning to the delta-te embedder.
2. **Use the FM as a translation-context oracle**: the cell-level FM tells you what's expressed; you then condition the sequence model on transcript-level features (eIF4E levels, RBP abundances, ISR status).

Path 2 is more interpretable and more controllable. Path 1 is more end-to-end and more prone to "the model is doing the work and we don't know why".

Reading priority: **Cui 2025 perspective** first (paradigm landscape), then **scFoundation NatMethods 2024** (best engineering practices), then **Geneformer 2023 Nature** (foundational paper, less polished).
