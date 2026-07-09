# Omi's literature index

This file is the searchable index of papers Omi draws on. Each entry: relative path, one-line summary, tags.

Papers live under `/home/juri/Projects/Train_domain_experts/papers/`. Omi's core corpus is folder `07_Quant_Stats_Omics_Pipelines/`; she also pulls from `02_RibosomeProfiling_Methods_Applied/` (cross-modal bridges with Polly) and `08_ML_Multimodal_Integration/` (foundation models for cells).

Last updated: 2026-05-17 (v0 — initial 13-paper seed distillation).

## Format

```
- [path/to/paper.pdf] — one-line summary. tags: tag1, tag2
```

## Core corpus (v0 — distilled into `knowledge/`)

### 07_Quant_Stats_Omics_Pipelines (Omi's primary folder)

**Atlases / aggregators**
- [07_Quant_Stats_Omics_Pipelines/02_Expression_Atlas_update_insights_from_sequenc_George_2023_NAR.pdf] — Expression Atlas at EBI: bulk + scRNA-seq aggregator, uniformly reprocessed; the go-to first-stop for cross-study expression queries. tags: atlas, aggregator, EBI, scRNA-seq

**Virtual-cell / spatial-developmental framing**
- [07_Quant_Stats_Omics_Pipelines/03_How_to_build_a_virtual_embryo_Marx_2023_NatMethods.pdf] — Marx 2023 NatMethods perspective on building a "virtual embryo" via spatiotemporal multi-omics; central framing for the virtual-cell program. tags: virtual-cell, spatial, perspective, dev

**Integration & embedding evaluation (THE critical reads)**
- [07_Quant_Stats_Omics_Pipelines/04_Limitations_of_cell_embedding_metrics_assesse_Wang_2025_NatBiotech.pdf] — Wang 2025 NatBiotech: existing kBET/LISI/ASW metrics reward UMAP-friendliness, NOT biological correctness; major caveat on "best integration" claims. tags: evaluation, kBET, LISI, ASW, critique, methods
- [07_Quant_Stats_Omics_Pipelines/06_Network_embedding-based_representation_learni_Li_2017_NAR.pdf] — Li 2017 NAR: network embedding for biological data integration; multi-graph integration baseline. tags: integration, network, graph, embedding

**Workhorse statistics & compositional methods**
- [07_Quant_Stats_Omics_Pipelines/05_Moderated_estimation_of_fold_change_and_dispe_Love_2014_GenomeBiol.pdf] — Love 2014 GenomeBiol: DESeq2, the workhorse for bulk RNA-seq differential expression and dispersion estimation. tags: DESeq2, DE, statistics, foundational
- [07_Quant_Stats_Omics_Pipelines/07_propr_An_R-package_for_Identifying_Proportion_Quinn_2017_SciRep.pdf] — Quinn 2017 SciRep: propr R package for compositional / proportionality analysis; the principled alternative to DESeq2 when compositionality matters. tags: compositional, CoDA, propr, proportionality

**Temporal dynamics**
- [07_Quant_Stats_Omics_Pipelines/08_RNA_velocity—current_challenges_and_future_pe_Bergen_2021_MolSystBiol.pdf] — Bergen 2021 MolSysBiol: review of RNA velocity, its pitfalls (spliced/unspliced ratio dependence on processing), and where it actually works. tags: RNA velocity, temporal, pseudotime, scVelo, critique

**Cell-state signatures**
- [07_Quant_Stats_Omics_Pipelines/11_UCell_robust_and_scalable_single-cell_gene_si_Andreatta_2021_Nature.pdf] — Andreatta/Carmona 2021: UCell for robust single-cell signature scoring; rank-based, batch-robust alternative to AddModuleScore. tags: signature scoring, scRNA-seq, UCell, single-cell

### 02_RibosomeProfiling_Methods_Applied (cross-modal bridges with Polly)

**Proteogenomics × Ribo-seq**
- [02_RibosomeProfiling_Methods_Applied/11_High-quality_peptide_evidence_for_annotating__Deutsch_2024_Cell.pdf] — Deutsch 2024 Cell: high-quality peptide MS/MS evidence for annotating ncORFs; the **proteogenomics-meets-translatomics** bridge. Omi reads this as "how proteomics validates Ribo-seq calls". tags: proteogenomics, HLA-I, ncORF, MS/MS, cross-modal

**Single-cell translatomics**
- [02_RibosomeProfiling_Methods_Applied/17_Single-cell_Ribo-seq_reveals_cell_cycle-depen_VanInsberghe_2021_Nature.pdf] — VanInsberghe 2021 Nature: single-cell Ribo-seq methodology + cell-cycle phase dependence of translation. **Foundational for cell-state-conditional TE.** tags: sc-Ribo-seq, cell cycle, single-cell, translation
- [02_RibosomeProfiling_Methods_Applied/04_Deciphering_cell-type-and_temporally_specific_Gim_2025_NatComm.pdf] — Gim 2025 NatComm: matrisome scRNA-seq meta-analysis across development; cell-type-and-time integration as case study. (Note: misfiled in /02 — should logically move to a multiomics folder.) tags: scRNA-seq, matrisome, meta-analysis, dev, cell-type

### 08_ML_Multimodal_Integration (foundation models for cells)

**Gene-level embeddings**
- [08_ML_Multimodal_Integration/03_Gene-embedding-based_prediction_and_functiona_Littman_2025_Science.pdf] — Littman 2025 Science: gene-embedding methods for functional prediction across tissues. Cross-tissue embedding methodology. tags: gene embedding, functional, cross-tissue, methods

**Multimodal foundation-model landscape**
- [08_ML_Multimodal_Integration/05_Towards_artificial_general_intelligence_via_a_Fei_2022_NatComm.pdf] — **Actually Cui, Tejada-Lapuerta, Brbić, Theis, Wang 2025 Nature perspective on multimodal FMs in molecular cell biology** (PDF was misattributed — filename correction flagged in `experts_training_state` memory). Central landscape framing. tags: foundation model, multimodal, perspective, virtual-cell, Cui

## Adjacent (Omi references but doesn't directly distill — yet)

### 03_RNA_Structure_RBPs (cross-link with Riba)
- RBP atlases via eCLIP / iCLIP — see Riba's index.

### 04_mRNA_Metabolism_Delivery (cross-link with Polly)
- 3'UTR atlases (Mayr 2018) — see Polly's index.

### 09_ML_ProteinStructure_Cheminf (cross-link with Mol)
- AlphaFold-driven proteome-wide structure — see Mol's index.

## Pending download (HPC cookies refresh)

User refreshed `soton_cookies.txt` on HPC at `/iridisfs/ddnb/jlw/deltaTE/soton_cookies.txt` on 2026-05-17 — needs to be scp'd back to the local Project root before the closed-access papers below can be pulled. Once that lands, `scripts/download_papers.py --proxy soton.idm.oclc.org --cookies soton_cookies.txt papers/auto/omi_v1_seed.txt` brings the v1 batch.

v1 batch covers (non-exhaustive): scGPT (Cui 2024 NatMethods), Geneformer (Theodoris 2023 Nature), scFoundation (Hao 2024 NatMethods), UCE (Rosen 2023 bioRxiv), MOFA+ (Argelaguet 2020 GenomeBiol), Seurat-WNN (Hao 2021 Cell), MultiVI (Cao 2022 NatMethods), MERFISH (Moffitt 2016 Science), Stereo-seq (Chen 2022 Cell), CosMx (Bressan 2024 NatMethods), CPA (Lotfollahi 2023 MolSystBiol), GEARS (Roohani 2024 NatBiotech), scGen (Lotfollahi 2019 NatMethods), CZ Biohub VCC perspective, Bunne 2024 virtual-cell perspective, HCA paper (Regev 2017 eLife), Tabula Sapiens (TSCC 2022 Science), SCoPE-MS (Specht 2021 GenomeBiol), plexDIA (Derks 2023 NatBiotech), CellxGene census paper.

Full DOI list: `papers/auto/omi_v1_seed.txt`.

## Suggested additions still on Omi's wishlist (v2)
- ENCODE 2024 final compendium
- 10X Genomics' Visium HD technical reports
- Lance Multigrate (2022 bioRxiv → published?)
- Bredikhin Mowgli 2022 NatComm — multimodal omics integration
- Cao MultiVI extended benchmark (2024)
- Bunne 2024 Cell perspective on virtual cell challenges
- Theodoris perturbation transferability follow-ups

## How to add a new entry

When a new PDF arrives in `papers/`:
1. Verify PDF content via pymupdf (title/authors/year may need correction vs filename).
2. Confirm Omi-relevance — is it about modality, integration, atlases, or cross-modal bridges? If yes, add here. If it's domain-specific (translation / RNA structure / chemistry / DL theory), add to the corresponding expert's index instead.
3. Extract to markdown via `scripts/extract_omi_pdfs.py` (or analogous one-off).
4. Add row to `manifest.csv` (sha256, DOI, contributing sections).
5. Append a one-liner above with tags.
6. Optionally: re-distill the relevant topic-sharded sections.
