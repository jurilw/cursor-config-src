# Omi knowledge index

Topic-sharded distillates synthesized from 13 v0 papers (folders `papers/07_Quant_Stats_Omics_Pipelines/`, `papers/02_RibosomeProfiling_Methods_Applied/`, `papers/08_ML_Multimodal_Integration/`).

**v0 distillation: 2026-05-17.** Five compressor agents (groups A-E) produced intermediate compressions; ten section mergers fused them into the canonical files below. ~310 KB of distilled markdown.

## Section files

| File | Topic | Key papers contributing |
|------|-------|-------------------------|
| `01-cell-atlases-and-public-resources.md` | EBI Expression Atlas, HCA, CellxGene, Tabula Sapiens, GTEx, PeptideAtlas, ChIP-Atlas; aggregator vs atlas vs specialist layering | George 2023, Bunne 2023, Wang 2025, Deutsch 2024, Cui 2025, Palla 2025 |
| `02-single-cell-methodologies-and-limits.md` | scRNA, sc-Ribo, sc-proteomics; dropout, batch effects, dissociation artefacts; scLDM as generative-model exemplar | VanInsberghe 2021, Palla 2025, Bergen 2021, Wang 2025, Gim 2025, Cui 2025 |
| `03-spatial-omics-and-spatially-resolved-methods.md` | Visium / Visium HD, MERFISH, Xenium, Stereo-seq, CosMx; corpus-thin so heavily flagged as Omi standing knowledge | Bunne 2023, Bergen 2021, Cui 2025, Gim 2025, Deutsch 2024 |
| `04-integration-methods-and-compositional-stats.md` | DESeq2, propr/compositional methods, SCRL network embedding, MOFA/WNN/MultiVI/scLDM; ~60K — the heaviest section | Love 2014, Quinn 2017, Li 2017, Palla 2025, Cui 2025, Gim 2025, Wang 2025 |
| `05-temporal-dynamics-rna-velocity-pseudotime.md` | Bergen velocity ODE, scVelo flavours, pseudotime methods, multi-modal velocity, sc-Ribo extension for *translation* dynamics | Bergen 2021, VanInsberghe 2021, Gim 2025, Cui 2025, Palla 2025, Wang 2025 |
| `06-cell-embeddings-and-evaluation-metrics.md` | Wang 2025 critique (Islander/scGraph), scIB suite caveats, FM evaluation paradigms, mean-centred cosine, delta-te evaluation playbook | Wang 2025, Palla 2025, Cui 2025, Littman 2025, Gim 2025 |
| `07-cross-modal-bridges-translatomics-proteogenomics.md` | Deutsch ncORF Tier system, HLA-I proteogenomics, sc-Ribo bridge, bulk → cell-type deconvolution (George 2023), spatial × molecular | Deutsch 2024, VanInsberghe 2021, George 2023, Cui 2025, Bunne 2023, Gim 2025 |
| `08-multimodal-foundation-models-for-cells.md` | Geneformer / scGPT / scFoundation / UCE / scLDM family tree, objectives, what FMs are NOT, Cui-vs-Littman thesis tension | Cui 2025, Littman 2025, Palla 2025, Bunne 2023 |
| `09-application-to-delta-te-multiomics-context.md` | Three conditioning strategies, data sources, evaluation playbook, practical recommendations; **the single most important file for the delta-te builder** | All contributing |
| `10-virtual-cell-and-open-questions.md` | Five camps of "virtual cell", AIVC roadmap (Bunne 2023), Cui multimodal-FM vision, mechanistic heritage, demonstrated-vs-aspirational table | Bunne 2023, Cui 2025, Palla 2025, Wang 2025, Karr 2012 (reference) |

## How to use

- **Topic question** ("compare integration methods", "what's the SOTA spatial platform") → start with the relevant `NN-section.md` file. Cross-references in the trailer point you to adjacent sections.
- **Specific-paper question** ("what does Wang 2025 actually claim", "show me the scLDM architecture") → `knowledge/papers/<NN_*>.md` for the raw pymupdf4llm extraction.
- **Delta-te-specific** ("how should I condition the embedding on cell state?") → `09-application-to-delta-te-multiomics-context.md` is the synthesis; `concepts/delta-te-multiomics.md` is Omi's standing framing.

## Filename misattributions (flagged during v0 distillation)

Three PDFs in the seed corpus had wrong filenames. Distillation used the actual content; manifest and lit-index reflect the correction. The actual papers named in the filenames are still needed and on the v1 download list:

| PDF filename | Actually contains |
|--------------|-------------------|
| `papers/07/03_How_to_build_a_virtual_embryo_Marx_2023_NatMethods.pdf` | Bunne et al. 2023 CZI perspective "How to Build the Virtual Cell with Artificial Intelligence: Priorities and Opportunities" |
| `papers/07/11_UCell_robust_and_scalable_single-cell_gene_si_Andreatta_2021_Nature.pdf` | Palla et al. 2025 — scLDM (single-cell Latent Diffusion Model) |
| `papers/08/05_Towards_artificial_general_intelligence_via_a_Fei_2022_NatComm.pdf` | Cui et al. 2025 Nature perspective on multimodal FMs in molecular cell biology |

The actual Marx 2023 NatMethods, Andreatta 2021 UCell, and (if it exists at all) the original Fei 2022 paper are on `papers/auto/omi_v1_seed.txt` for re-download.

## v1 expansion (pending HPC cookies sync)

~30-35 additional DOIs queued in `papers/auto/omi_v1_seed.txt`. Spans foundation models (Geneformer, scGPT, scFoundation, UCE, GEARS, CPA), integration methods (MOFA+, Seurat-WNN, MultiVI, Multigrate, Mowgli, BBKNN), spatial primary methods (MERFISH, Visium, Stereo-seq, CosMx), single-cell proteomics (SCoPE-MS, plexDIA), atlas papers (HCA, Tabula Sapiens, CellxGene census, heart atlas), perturbation prediction (Perturb-seq, CPA), and virtual-cell aspirational (Bunne 2024 Cell canonical, Karr 2012 mechanistic heritage). Once `soton_cookies.txt` is in place, run `scripts/download_papers.py --proxy soton.idm.oclc.org --cookies soton_cookies.txt papers/auto/omi_v1_seed.txt` and re-distill.
