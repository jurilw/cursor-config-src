# 03 — Spatial omics and spatially-resolved methods

## Executive summary

**Corpus coverage is thin here.** The v0 paper set contains no primary methods paper for any of the major spatial platforms (MERFISH, Visium / Visium HD, Xenium, Stereo-seq, CosMx). What it does contain is *perspective-level* framing — Bunne 2023 (the AIVC / virtual-cell roadmap) treats spatial profiling as the third, "multicellular" layer of a virtual-cell representation; Cui 2025 flags spatial as an underrepresented modality for multimodal foundation models; Bergen 2021 (RNA-velocity) offers one concrete bridge from MERFISH subcellular-compartment counts into kinetic models; and Gim 2025 uses immunofluorescence as a spatial-validation handle for scRNA findings rather than as a profiling technology per se. Deutsch 2024 (HLA Ligand Atlas) is the closest analogue on the *proteomics* side via tissue-resolved immunopeptidomics, though it is not imaging-based.

The v1 download list has been written to fill this gap. It includes the primary methods papers for **MERFISH** (Chen 2015 *Science*; Moffitt 2022 Annu. Rev.), **Visium** (Ståhl 2016 *Science*; 10x Visium HD 2024), **Xenium** (10x Genomics 2023), **Stereo-seq** (Chen 2022 *Cell*), and **CosMx** (He 2022 *Nat. Biotechnol.*), plus the SpatialData framework (Marconato 2024) and STELLAR (Brbić 2022 *Nat. Methods*) for spatial annotation. Until those are ingested, the platform-level descriptions in §"SOTA platforms" below are flagged as **[Omi-standing-knowledge]** rather than corpus-derived.

The structure below: (1) what the corpus actually says, (2) SOTA platforms reference table with provenance flags, (3) how spatial threads into integration and delta-te, (4) cross-references.

---

## 1. What the corpus says about spatial

### 1.1 Bunne 2023 — spatial as the multicellular layer of AIVC

Bunne's AIVC (AI Virtual Cell) roadmap places spatial profiling at the **third "multicellular" Universal Representation (UR) layer**, above the molecular UR (sequence/structure) and the cellular UR (single-cell state). Quoting the framing: *"The relative organization of cells within a 2D tissue section and 3D tissue volume can be represented using a graph or point cloud."* [Bunne 2023]

Key claims from the corpus (all [Bunne 2023]):

- **Modalities catalogued**: spatial transcriptomics (Ståhl 2016), spatial proteomics (Lundberg & Borner 2019), and imaging modalities for either select molecular species (immunohistochemistry) or tissue structure alone (H&E).
- **Status assessment**: *"Spatial molecular biology is currently a very active area of research and method development. While publicly available data are still limited, we foresee a rapid development in this domain providing multi-omic 2D and 3D datasets."*
- **Open data framework**: **SpatialData** (Marconato 2024) is the canonical interchange format cited.
- **Cited surveys**: Moffitt 2022 (emerging landscape), Vandereyken 2023 (single-cell + spatial multi-omics methods), Palla 2022 (spatial components of molecular tissue biology).
- **Modelling stack** for spatial data:
  - Cells in a tissue → graph; each cell a node, physically proximal cells connected by edges. The graph also encodes potential cell-cell chemical signalling.
  - **GNNs** and **equivariant neural networks (ENNs)** are the recommended architectures for graph/point-cloud spatial representations.
  - For image-based spatial readouts: **CNNs** (Moen 2019), **vision transformers** (Dosovitskiy 2020), and **channel ViTs** (Bao 2024) for multi-channel images.
  - Worked examples: **STELLAR** for annotation of spatially-resolved single-cell data (Brbić 2022); graph deep learning for TME characterisation from spatial protein profiles (Wu 2022); He 2020 (Nat. Biomed. Eng.) integrating spatial gene expression with breast-tumour morphology.
- **Cancer / TME vignette** (Bunne 2023, Box 2): *"Spatial structures in cancer, specifically within the tumour microenvironment (TME) are critical drivers of cancer progression, and can drive resistance to the immune system and limit drug efficacy."* Use case: identify pan-cancer TME niches shared across cancer types (Kinker 2020; Barkley 2022), identify transferable treatments, capture intrinsic per-patient genetic diversity.

### 1.2 Bergen 2021 — MERFISH as a subcellular-compartment input for kinetic models

The single direct mention of a named spatial protocol in the corpus:

> *"Experimental information on the molecular compartments such as separation of nuclear vs. cytoplasmic balance (Xia et al, 2019) using spatially resolved MERFISH protocol can also be incorporated into the model."* [Bergen 2021]

The hook is **subcellular spatial → kinetic model**: MERFISH-derived nuclear vs cytoplasmic mRNA counts serve as additional moieties beyond exonic/intronic in an extended RNA-velocity model. This matters for delta-te because **TE is a cytoplasmic phenomenon** — the ribosome footprint signal in Ribo-seq comes from cytoplasmic mRNA. Subcellular spatial readouts could in principle disambiguate "transcript is present but nuclear-retained" from "transcript is present and translation-competent", which is one of the unmodelled confounds in standard bulk delta-TE workflows. See §09 (delta-te) for the implication.

### 1.3 Cui 2025 — spatial as an underrepresented MFM modality

[Cui 2025] explicitly flags **spatial profiling as essential and underrepresented** in current multimodal foundation models (MFMs). The paper lists adjacent modalities — **spatial CUT&Tag** (chromatin) and **Perturb-seq variants with spatial readout** ([Binan 2025]) — but does not benchmark specific spatial methods. Headline message: paired spatial + transcriptomic + chromatin samples are too few for current MFM training, and the corpus calls for a combined data-generation effort plus *synthetic data* augmentation for cross-modal training. This is consistent with the broader §02 single-cell FM verdict that the bottleneck is not architecture but paired multi-modal data at scale.

[Littman 2025] does not address spatial.

### 1.4 Gim 2025 / Deutsch 2024 — orthogonal spatial validation

Two cross-modal hooks:

- **Immunofluorescence as orthogonal spatial validation of scRNA findings** [Gim 2025]. Cryosections of GW10–17 human fetal prefrontal cortex; antigen retrieval (Dako S1699); two-night 4 °C primary, 2 h secondary; autofluorescence quenching (Vector SP-8500); Zeiss LSM880 + Airyscan-Fast 20×, z-stacks at 1 µm. Quantification via ImageJ Colocalization Image Creator / Cell Counter (object radius 5 µm, noise tolerance 70). GAL3+HOPX+ co-staining (n=3 donors) and S100β+OLIG2+ co-staining (n=4 donors) each confirm scRNA-derived co-expression *in situ*. This is not a spatial-omics platform; it is the **minimum viable spatial validation** layer that any single-cell paper should provide.
- **Gim 2025 discussion**: *"Spatial proteomics would offer critical insights into the localization and functional contexts of ECM components in their natural milieu within the developing brain."* The authors flag spatial proteomics as the explicit next-step gap.
- **HLA Ligand Atlas tissue-resolved immunopeptidomics** [Deutsch 2024] — the closest spatial equivalent on the proteomics side. Peptides are categorised by source tissue and used to find tissue-biased ncORF presentation: spinal cord +0.8 %, uterus +3.1 %, stomach −0.6 % relative to mean ncORF fraction (Fisher exact + Bonferroni). Tissue-resolved rather than position-resolved, but useful as a "where is this peptide actually presented" prior.

---

## 2. SOTA spatial platforms — reference table

**Provenance flags:** [corpus] = stated by a v0 paper; [Omi-standing-knowledge] = my domain baseline, not yet corroborated by the v0 corpus; will be replaced when the v1 primary papers are ingested.

| Platform | Modality | Resolution | Throughput | Use case | Provenance |
|---|---|---|---|---|---|
| **MERFISH** (Chen 2015) | Imaging-based RNA FISH, multiplexed | Subcellular (~100 nm) | ~100–1000 genes, 10⁵–10⁶ cells | Subcellular localisation, cell-cell communication, targeted panels | [corpus — Bergen 2021 mention; Omi-standing-knowledge for technical detail] |
| **seqFISH+** (Eng 2019) | Imaging-based RNA FISH | Subcellular | ~10 000 genes | Near-transcriptome-wide targeted spatial | [Omi-standing-knowledge] |
| **Visium** (10x; Ståhl 2016 ST origin) | Sequencing-based, spot capture | 55 µm spots (~1–10 cells/spot) | Whole transcriptome, large area | Tissue-scale unbiased survey; the "default" entry-level spatial | [corpus — Ståhl cited by Bunne; Omi-standing-knowledge for Visium specifics] |
| **Visium HD** (10x 2024) | Sequencing-based, bin capture | 2 µm bins (subcellular) | Whole transcriptome | Subcellular Visium without sacrificing breadth | [Omi-standing-knowledge] |
| **Xenium** (10x 2023) | Imaging-based, in situ sequencing | Subcellular | 300–500 gene panels, large area | Production-grade targeted spatial; large cohorts | [Omi-standing-knowledge] |
| **Stereo-seq** (Chen 2022) | Sequencing-based, DNA nanoball array | 220 nm × 715 nm spots | Whole transcriptome, **cm²-scale** | **Embryo-scale and whole-organ** mapping; the only platform that comfortably handles whole-mount sections | [Omi-standing-knowledge] |
| **CosMx** (NanoString; He 2022) | Imaging-based, in situ | Subcellular | ~1000 RNA / ~100 protein panels | Multi-omic (RNA + protein) spatial on FFPE | [Omi-standing-knowledge] |
| **GeoMx DSP** (NanoString) | UV-photocleavable ROI capture | ROI-defined (not single-cell) | Whole transcriptome or protein | Pathologist-guided ROI profiling; FFPE-friendly | [Omi-standing-knowledge] |
| **Slide-seq / Slide-tags** (Rodriques 2019 / Russell 2024) | Bead-array capture | 10 µm beads | Whole transcriptome | Cheaper near-cell-resolution unbiased | [Omi-standing-knowledge] |
| **Spatial CUT&Tag / ATAC** (Deng 2022) | Sequencing-based chromatin | ~20 µm | Genome-wide chromatin | Spatial epigenome — paired with transcriptome is the MFM bottleneck flagged by Cui 2025 | [corpus — Cui 2025 names the category; Omi-standing-knowledge for platform detail] |
| **Spatial proteomics — CODEX / IMC / MIBI** (Goltsev 2018 / Giesen 2014 / Angelo 2014) | Imaging mass cytometry / multiplex IF | Subcellular | 40–100 proteins | Spatial proteomics on FFPE; complements transcriptomic platforms | [corpus — Lundberg & Borner 2019 cited as category survey; Omi-standing-knowledge for platforms] |
| **Perturb-seq with spatial readout** (Binan 2025) | Perturbation + spatial transcriptomics | Cell or subcellular | Pooled CRISPR + spatial | Causal perturbation in tissue context | [corpus — Cui 2025] |

**Honesty note**: the corpus speaks to *categories and frameworks* (Bunne 2023 modelling stack, Cui 2025 missing-modality call, Bergen 2021 MERFISH-as-input). Specific *platform comparisons* — e.g. "Xenium vs CosMx for FFPE colorectal cohorts" — are Omi-standing-knowledge and will be re-grounded once the v1 primary papers are read.

### 2.1 Frameworks and tooling

- **SpatialData** (Marconato 2024) [corpus — Bunne 2023]: canonical open interchange format for multi-platform spatial data; **adopt this for any delta-te spatial extension** rather than inventing per-platform parsers.
- **STELLAR** (Brbić 2022) [corpus — Bunne 2023]: spatial cell-type annotation; transfers labels from annotated to unannotated spatial datasets via graph-attention.
- **Squidpy / scanpy.spatial** [Omi-standing-knowledge]: practical Python tooling for spatial neighbourhood graphs, Moran's I, co-occurrence — the workhorses behind most published spatial figures.
- **Giotto / Seurat v5 spatial** [Omi-standing-knowledge]: R-side equivalents.
- **CellChat / NicheNet** [corpus — Gim 2025 uses CellChat]: cell-cell communication inference from expression (not strictly spatial but often paired with spatial); see §04 integration and the Gim 2025 PTN / MK / SEMA6 worked example below.

### 2.2 Worked CCI example from the corpus [Gim 2025, Fig 5]

A concrete instance of inferring spatial-proximity-mediated signalling **without** a spatial-omics platform — relying on CellChat over scRNA + scRibo, then validating with immunofluorescence. Three matrisome-mediated pathways recovered:

- **PTN (pleiotrophin)** — modulates proliferation, differentiation, cell survival. Bidirectional between neural and glial cells, converging on tRG and astrocytes. Top L-R pairs: PTN-SDC3, PTN-SDC2. Direction: vRG/oRG → tRG and astrocytes (promotes migration).
- **MK (midkine)** — supports cell growth and neural plasticity. More focused, primarily targeting tRG. Top L-R pair: MDK-SDC2.
- **SEMA6 (semaphorin 6A)** — neuronal morphogenesis and migration. Top L-R pairs: SEMA6A-PLXNA4, SEMA6A-PLXNA2. Direction: tRG/astrocytes/endothelial → Imm.GExN and M.GExN (terminates migration; Hatanaka 2019).

Source cell types for all three: tRG, astrocytes, endothelial cells — "key potential regulators" of matrisome-mediated CCI. Autocrine matrisome interactions observed exclusively in tRG and astrocytes.

This is the **gold-standard workflow when no spatial-omics platform is on hand**: dissociated scRNA + scRibo → CCI inference (CellChat) → orthogonal IF validation (n=3–4 donors per pair) → narrative.

---

## 3. Where spatial threads into the rest of the knowledge base

### 3.1 Implications for delta-te (§09)

Three concrete hooks:

1. **Subcellular spatial as a TE confounder** [Bergen 2021 framing]. Standard delta-TE is computed from bulk RNA-seq + Ribo-seq. If a transcript is nuclear-retained (visible to RNA-seq, invisible to Ribo-seq), the apparent TE is artificially depressed. MERFISH / seqFISH+ nuclear-vs-cytoplasmic readouts could in principle be used as a per-gene prior or as an explicit moiety in a delta-TE generative model.
2. **Tissue-context TE**. Bulk Ribo-seq averages across cell types. Spatial transcriptomics gives the cell-type composition of the source tissue, and if paired with cell-type-resolved Ribo-seq priors (rare but emerging — see scRibo entries in §02) lets you deconvolve cell-type-specific TE without a fresh sc-Ribo experiment.
3. **Spatial conditioning for delta-te v2**. The delta-te model could take a tissue-context vector (cell-type proportions from a paired Visium/Xenium section, or a learned multicellular-UR embedding from a Bunne-style AIVC) as an additional conditioning input alongside sequence. This is the most plausible v2 ablation if the v1 sequence-only model is competitive.

### 3.2 Integration with §04 (multi-omic integration)

Spatial is a *modality* in the integration sense — it sits alongside scRNA, scATAC, sc-proteomics in the integration zoo. The same compositional / propr-style cautions that apply to scRNA apply to Visium spot-level data (each spot is still a composition). See §04 for the propr framework and MOFA / Seurat-WNN spatial extensions.

### 3.3 Virtual-cell aspirations (§10)

Spatial is *the* missing modality for the AIVC vision per Bunne 2023. Without spatial data at scale, the multicellular UR is the layer with the weakest empirical backing. The §10 entry should treat the spatial-data bottleneck as the rate-limiter on virtual-tissue / virtual-embryo aspirations, not the modelling architecture.

---

## 4. Cross-references

- **§02 single-cell FMs** — most spatial methods either *feed into* or *extend* the cell-embedding models there; scGPT / Geneformer / scFoundation / UCE all have or are gaining spatial-aware variants.
- **§04 integration** — propr / MOFA / Seurat-WNN apply to spatial; SpatialData is the file format; spatial slots into the same compositional framework as scRNA.
- **§09 delta-te** — three concrete hooks for spatial conditioning above (subcellular TE, tissue-context TE, spatial-conditioned delta-te v2).
- **§10 virtual-cell / AIVC** — spatial is the multicellular UR; spatial data scarcity is the rate-limiter.
- **§06 cell-cell communication** — Gim 2025 PTN / MK / SEMA6 worked example; CellChat workflow.

---

## 5. Open questions and v1 ingestion priorities

- Read the **MERFISH** (Chen 2015), **Visium** (Ståhl 2016), **Stereo-seq** (Chen 2022), **Xenium** (10x 2023), and **CosMx** (He 2022) primary papers, plus **SpatialData** (Marconato 2024) and **STELLAR** (Brbić 2022). Replace the [Omi-standing-knowledge] flags in §2 with corpus citations after ingestion.
- Read **Palla 2022** (Nat. Methods spatial components review) and **Vandereyken 2023** (single-cell + spatial multi-omics review) — both cited by Bunne 2023 but not in the v0 corpus.
- Read **Wu 2022** (graph deep learning TME) and **He 2020** (spatial + H&E breast tumour) — the worked examples Bunne uses.
- Decide whether spatial-conditioned delta-te v2 is in scope, or whether spatial enters only as a *post-hoc* validation modality (analogous to Gim 2025's IF validation of scRNA).
