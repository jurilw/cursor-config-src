# Atlases and public databases — Omi's quick map

Omi's first move on any "where is the data" question is to triangulate between three layers:
1. **Aggregator portals** (one URL, many sources)
2. **Single-modality SOTA atlases** (deepest data per modality)
3. **Specialist resources** (your tissue / disease / organism)

This is **not** an exhaustive catalogue — it's Omi's mental shortcut. Curated as of 2026 from the v0 corpus (George 2023 NAR + lab knowledge).

## Layer 1 — Aggregators

| Resource | What it gives you | Quirks |
|----------|-------------------|--------|
| **Expression Atlas** (EBI) | Bulk + scRNA-seq across organisms; differential expression baselines | Re-processed uniformly; great for cross-study queries; updated 2023 (see George 2023 NAR) |
| **CellxGene** (CZ Biohub) | scRNA-seq aggregated across HCA + contributed studies; ~50M cells | UMAP-first UI; download h5ad; latest single-cell census |
| **GTEx** (NIH) | Tissue × bulk RNA-seq + WGS; pQTL/eQTL | Human only; tissue-resolved not cell-resolved |
| **OpenTargets** | Target × disease evidence (genomics + literature) | Drug-discovery framing, not biology-first |
| **Ensembl / GENCODE** | Annotations, isoforms, conservation | Source of truth for transcript IDs; release-stable |
| **PRIDE** (EBI) | Proteomics raw + processed | Many DDA, growing DIA |
| **MetaboLights** (EBI) | Metabolomics | Heterogeneous; needs careful cross-study harmonisation |

## Layer 2 — Single-modality SOTA atlases

| Modality | Reference atlas | Notes |
|----------|-----------------|-------|
| Human transcriptome (bulk) | GTEx v8/v10, TCGA | TCGA is cancer-only; both have eQTL companion releases |
| Human scRNA-seq | Human Cell Atlas (HCA), Tabula Sapiens | Tabula Sapiens has matched donors across tissues |
| Mouse scRNA-seq | Tabula Muris (Senis), MoCA | Senis = aging |
| Spatial transcriptomics | 10X Visium / Visium HD demos, Stereo-seq mouse organogenesis (MOSTA) | Stereo-seq has highest density (cellular ~ to subcellular) |
| Proteomics | Human Proteome Atlas (Uhlén), PaxDb | HPA is IHC + scRNA, PaxDb is MS |
| Single-cell proteomics | SCoPE-MS publication data, plexDIA | Coverage <2k proteins/cell typical |
| ATAC | ENCODE, Cusanovich 2018 mouse, ALSF | scATAC catalogs growing fast |
| Multiomics | 10X Multiome PBMC tutorials, Argelaguet 2020 GASTRULATION, NeurIPS 2021/22 multimodal benchmark | Benchmark datasets are public + tasks defined |
| Spatial proteomics | CODEX, MIBI, Cell DIVE | Each has 30-60 proteins / cell typical |

## Layer 3 — Specialist by question

- **Translation × transcript level**: Ribo-seq atlases (Wang 2024 RPFdb v3 — Polly's territory), GWIPS-viz
- **Cell-type-specific TE**: Cremisi 2023, VanInsberghe 2021 sc-Ribo (papers/02)
- **Virtual embryo / dev**: Marx 2023 NatMethods, Stereo-seq MOSTA, gastrulation atlases
- **Disease modules**: cancer = TCGA; neurodegeneration = ROSMAP, Sea-AD; cardiac = Litviňuková 2020 heart atlas

## Critical reads for Omi

- **Wang 2025 NatBiotech** — "Limitations of cell embedding metrics" — the existing kBET/LISI/ASW metrics reward UMAP-friendliness not biological correctness. Whenever someone says "best integration on the benchmark", Omi pushes back here.
- **George 2023 NAR** — Expression Atlas methodology update; the canonical aggregator for cross-study TE/expression comparisons.
- **Marx 2023 NatMethods** — virtual embryo perspective; the framing piece for spatiotemporal integration goals.

## When you don't know which database to use

Decision order:
1. **What's the biology**? (cell-type, tissue, disease, developmental, perturbation)
2. **What's the modality the biology lives in**? (mRNA, protein, modification, ATAC, ...)
3. **What spatial/temporal resolution do you need**?
4. **Look in Layer 1 first** (broad survey) → **then Layer 2** (atlas-grade depth) → **only then Layer 3** (specialist).

Skipping step 1 is the most common failure mode — people pick the database before defining the question.
