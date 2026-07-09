# 02 — Single-cell methodologies and limits

## Executive summary

Single-cell measurements are the substrate on which most of modern multi-omics is built, but every modality — scRNA, sc-Ribo, sc-proteomics — pays a steep tax in noise, dropout, dissociation artefacts and instrumentation access. scRNA-seq captures per-cell expression heterogeneity that bulk averages away [Li 2017], yet ≥70% of gene-cell entries are zero in a typical matrix [Palla 2025] and the readout is a static snapshot rather than a dynamic trajectory [Bergen 2021]. Single-cell ribosome profiling (scRibo-seq) is now feasible at primary-tissue scale [VanInsberghe 2021] but requires a learned A-site correction because MNase has strong cut-site bias. Single-cell proteomics is still instrumentation-limited and dataset growth is driven by method development as much as biology [George 2023; Bunne 2023]. Across all three, the dominant failure modes are batch effects, compositional gene-selection bias, dissociation-induced stress signatures, and confounding between dynamic biology (cell cycle, differentiation) and technical artefact — all of which propagate downstream into generative models and into any downstream delta-te application. Omi's stance: treat sparsity, library size, and exchangeability as first-class modelling assumptions, and never trust a single-cell embedding that has not been stress-tested for batch and dropout.

---

## 2.1 scRNA-seq methodology

### What scRNA buys you over bulk

scRNA-seq detects per-cell expression, exposing cell-to-cell heterogeneity that bulk RNA-seq averages away [Li 2017]. That heterogeneity is the only reason any of the downstream methods — RNA velocity, atlases, foundation models for cells — exist at all.

### The four pathologies that define the data

Practical pathologies of scRNA-seq data versus bulk [Li 2017]:

- **Low RNA per cell**
- **Low capture efficiency**
- **Stochastic transcriptional bursting**
- ⇒ frequent **drop-out events** (zero or near-zero counts that do not represent zero expression)

> "single-cell RNA sequencing data, where typically 70% or more of gene-cell entries are zero." [Palla 2025]

Standard bulk-RNA-seq DE pipelines (DESeq, Cufflinks, edgeR — refs 4, 5, 6 in Li 2017) are routinely re-applied to single-cell data despite ignoring these features.

### The snapshot limitation

> "A central challenge in studying cellular dynamics in single-cell genomics is that single-cell RNA-seq provides only static snapshots of cellular states at the moment of the measurement, instead of following cells over time." [Bergen 2021]

The "static-snapshot" problem motivates both RNA velocity (Bergen 2021) and pseudotime/trajectory methods, and is what generative models like scLDM (Palla 2025) try to side-step by learning manifolds rather than dynamics. (See §05 for temporal extensions.)

### Pre-2017 dimensionality-reduction landscape [Li 2017]

| Method | Type | Drop-out aware? | Notes |
|---|---|---|---|
| **PCA** [Wold 1987] | Linear | No | Assumes Gaussian; maximises variance |
| **t-SNE** [van der Maaten & Hinton 2008] | Nonlinear | No | Preserves local proximity via Student-t (low-dim) vs Gaussian kernel (high-dim) |
| **ZIFA** [Pierson & Yau 2015] | Linear | Yes (exact-zero only) | Zero-inflated factor analysis; assumes linear projection and zero-inflated Gaussian |
| **SCRL** [Li 2017] | Nonlinear, network-aware | Yes (via prior) | Integrates gene-gene knowledge so a single-gene drop-out can be inferred from associated covariant neighbours |

**Implication for delta-te**: scRNA-seq embeddings that try to support translational analyses must either (a) be drop-out-aware (ZIFA-style or beyond) or (b) borrow strength from gene-gene priors (SCRL-style) — naive PCA/t-SNE will mix rare cell populations such as ICM into commoner SOMA cells.

### Canonical preprocessing protocol [Wang 2025]

Uniform preprocessing across the 11 atlas datasets used in the Islander benchmark:

- Filter out cell profiles with **<1,000 reads** OR **<500 detected genes**.
- Filter genes present in **<5 cells**.
- Normalize with Scanpy: scale each cell's read counts to a total of 10,000, then apply log1p transformation.
- For dimensionality-reduction baselines: use log1p-transformed raw counts as input.
- Select top **1,000 highly variable genes (HVGs)** before integration — improves performance of data-integration methods (consistent with previous studies).

### Atlas-scale depth and class structure [Wang 2025]

11 cell atlases, total **3,510,450 cell profiles**. Statistics (genes / cells / classes / batches):

- Brain: 59,357 / 888,263 / 11 / 4 (Siletti 2023)
- Breast: 33,234 / 703,512 / 39 / 126 (Kumar 2023)
- COVID: 33,537 / 559,517 / 31 / 10 (Su 2020)
- Eye: 36,484 / 51,645 / 11 / 8 (Wang 2022)
- Gut (Fetal): 26,328 / 62,849 / 21 / 9 (Elmentaite 2020)
- Heart: 33,234 / 486,134 / 27 / 14 (Knight-Schrijver 2022)
- Lung: 28,024 / 584,444 / 53 / 166 (Sikkema 2023, HLCA)
- Lung (Fetal Donor): 26,354 / 71,752 / **144** / 29 (He 2022)
- Lung (Fetal Organoid): 24,653 / 70,495 / 28 / 37 (He 2022)
- Pancreas: 19,093 / 16,382 / 14 / 9 (Luecken 2022)
- Skin: 30,933 / 15,457 / 13 / 5 (Solé-Boldo 2020)

Batch counts range from 4 (brain) to 166 (lung), making cross-batch effects extremely heterogeneous.

### Batch effects: definition and stakes [Wang 2025]

> "A critical aspect in deriving helpful cell embeddings is the correction of nonbiological batch effects that stem from technical variations, such as sample handling and sequencing protocols. These unwanted variations can mask biological signals and lead to misleading interpretations."

> Integration methods "aim to mitigate batch-specific discrepancies while preserving essential biological variation."

Two evaluation lenses: (a) how well cells from various batches mix, (b) how closely cells of the same type group.

### Cell-size normalization and its interaction with downstream methods

> "Current RNA velocity approaches provide normalization by size factors proportional to the count depth per cell, and variations of such. However, cell size also reflects the natural extension of the reservoir of RNA transcription. It is not entirely clear how to best account for the cell count depth, whether to normalize intronic and exonic matrices to matrix-specific factors, to shared factors, or even to not normalize at all." [Bergen 2021]

> "Normalization by cell size is a simple way to remove the effects of count sampling, but it can also distort these effects in a non-trivial manner. Adequate preprocessing and ideally the inclusion of these effects into the model are crucial for accurate velocity estimates." [Bergen 2021]

scLDM models library size explicitly inside the Negative-Binomial decoder (§2.5) and samples library size from its empirical distribution at generation time, rather than conditioning on it as CFGen does [Palla 2025, H].

### Batch effects and why they break two-modality methods

> "Current implementations are not designed to yield robust estimates across multiple samples with potential batch effects. While batch effect correction has been increasingly addressed in scRNA-seq analysis, it is yet unclear how these methods can be extended to the non-trivial setting with two connected modalities of unspliced and spliced abundances. When applying batch correction to each modality independently, it is likely that the relationship between the two modalities is not retained, which results in model misspecification. It becomes particularly limiting in the context of processes that must be sampled using time series designs, in which batch effects are introduced as cells are harvested at different time points. At the current state, we recommend fitting each sample separately, if potential batch effects cannot be ruled out. Coupled batch removal or state-variable models are necessary to address this issue." [Bergen 2021]

### Single-nucleus quirks (relevant for tissue-archived samples)

> "Transcriptional measurements from individual nuclei enable the analysis of tissues where whole cell isolation is challenging (Slyper et al, 2020). The physical isolation of the nuclei distorts the balance of spliced and unspliced mRNAs in a complex way. Their relative abundances can shift depending on the nuclear transport rates or the tendency to be present in the residual cytoplasmic structures remaining on the outer surface of the purified nuclei. While first applications of the existing RNA velocity model show promising results (Marsh & Blelloch, 2020), the assumptions such as constant degradation and nuclear export have not been conclusively verified, so it remains to be seen whether alternative models or normalization methods could provide consistent velocity estimates from single-nucleus data." [Bergen 2021]

---

## 2.2 Single-cell ribosome profiling (scRibo-seq)

### Workflow [VanInsberghe 2021]

The methodology defines the field's first practical single-cell translation readout. Four steps:

1. **FACS and lysis.** Single live cells sorted into 384-well plates pre-filled with 5 µL light mineral oil + 50 nL lysis buffer (22 mM Tris-HCl pH 7.5, 16.5 mM MgCl₂, 5.5 mM CaCl₂, 165 mM NaCl, 1.1% Triton X-100, 2.2 U/µL RNaseIN Plus, 0.11 mg/mL cycloheximide). Cycloheximide stabilises and halts ribosomes on transcripts.
2. **Nuclease footprinting.** 50 nL MNase (10,500 U/µL, NEB) added per well; 37 °C, 30 min. Digestion stopped with EGTA/EDTA/GuSCN + Thermolabile Proteinase K.
3. **Small-RNA library construction (one-pot).** End repair → 3′ ligation (pre-adenylated 3′ adapter, T4 RNA Ligase 2 Truncated KQ, 4 °C 18 h) → reverse-transcription primer pre-anneal → 5′ ligation (T4 RNA Ligase 1) → cDNA synthesis (Maxima H Minus RT) → indexing PCR (Q5, 10 cycles).
4. **Pooling and purification.** Plates pooled, separated from oil, concentrated by n-butanol / diethyl ether, AMPure XP-bead cleanup, PAGE gel cut at 175–185 bp (≈30–40 nt insert), elution into ammonium acetate / LoTET, ethanol precipitation.

**Sequencing:** Illumina NextSeq 500 v2.5, 75c R1, 6c i7 (plate), 10c i5 (cell).

**Library stats: 3,348 ± 15 genes detected and 10,451 ± 85 unique reads per cell** (mean ± SEM). [VanInsberghe 2021]

### Single-codon resolution via random-forest A-site correction

In conventional Ribo-seq with RNase I, A/P/E sites are positioned by a constant 5′-end offset. **MNase has strong cut-site sequence bias** (preference for cutting 5′ of A or U), so the offset becomes sequence-dependent. [VanInsberghe 2021]

A **random-forest classifier** predicts the offset between the 5′ end of the footprint and the A site, given (i) fragment length and (ii) sequence context around 5′ and 3′ cut sites. Trained on reads spanning a stop codon (where ground truth is known from the annotation), with `ranger` (v0.12.1) + `mlr` (v2.17.1) wrappers in R.

- **5-fold CV accuracy: 96.5% ± 0.06%.**
- **In-CDS validation: 63.9% ± 0.07% of predicted A sites are in-frame**, comparable to bulk Ribo-seq (RPE-1 Tanenbaum 2015: 61.4% ± 4.2%; HEK293T Ingolia: 75.4% ± 1.4%; HEK293T Martinez: 55.4% ± 17.5%).
- **Permutation importance**: 5′ sequence context > fragment length >> 3′ sequence context — confirming MNase 5′-bias is the dominant driver.

### Read QC thresholds [VanInsberghe 2021]

For cell inclusion, two QC thresholds: (i) minimum unique reads aligning to protein-coding transcripts, (ii) minimum fraction aligning to CDS. Per cell type:

- **HEK293T**: ≥1000 reads on protein-coding, ≥75% on CDS.
- **RPE-1**: ≥4500 reads on protein-coding, ≥85% on CDS.
- **EEC**: ≥2000 protein-coding reads, ≥75% on CDS.

EEC doublets additionally filtered via forward/side scatter index data.

### Read processing pipeline [VanInsberghe 2021]

`bcl2fastq` (2.20.0.422) → UMI extraction (first 10 bases of R1, concatenated to cell barcode in R2) → `cutadapt` 3.2 with `-m 15 -a TGGAATTCTCGGGT` → `STARSolo` 2.7.6a (`--sjdbOverhang 50 --seedSearchStartLmax 10 --alignIntronMax 1000000 --outFilterMultimapNmax 1 --outFilterMismatchNmax 5`) → `UMI-tools` 1.1.1 (`--spliced-is-unique --per-cell --read-length`) → `sambamba` 0.8.0. Read count thresholds: trimmed length 30–45 nt, trimmed length equal to mapped length, CDS expanded ±25 nt at start/stop.

### scRibo-seq scales to primary rare cell types

EEC cells are <1% of intestinal epithelium and have 7 lineages → 20 cell types. [VanInsberghe 2021] generated 350 single-cell EEC libraries from `Neurog3Chrono` reporter mice; clustered into 8 EEC subtypes via standard Seurat 3.2.2 workflow on RPF-per-CDS counts; doublets removed using FSC/SSC index data. This was the first demonstration that single-cell translation profiling is feasible for ultra-rare populations. (Cell-cycle decomposition and other temporal applications discussed in §05.)

---

## 2.3 Single-cell proteomics

### Status as of 2023–25 [George 2023; Bunne 2023]

- `[George 2023]` notes single-cell proteomics datasets are being generated at an increasing pace (citing Bennett 2023 Nat. Methods), but instrumentation requirements limit access to a small number of groups. Many current datasets are for method development; SCEA aims to host biologically relevant ones as they accumulate.
- `[Bunne 2023]` notes mass spectrometry + proximity-dependent labeling can reveal protein-protein associations and rewiring of signaling networks (Cesnik 2024, Qin 2021 multi-scale map of cell structure).

### The multi-omics single-cell technology landscape [Cui 2025]

- **scRNA-seq** — backbone; will provide majority of training data.
- **scATAC-seq** — chromatin accessibility [Buenrostro 2013, Nat Methods 10:1213].
- **CITE-seq** [Stoeckius 2017, Nat Methods 14:865] — simultaneous epitope + transcriptome.
- **Shared scRNA + chromatin profiling (10X Multiome, "chromatin potential")** [Ma 2020, Cell 183:1103].
- **Spatial-CUT&Tag** [Deng 2022, Science 375:681] — spatial chromatin modifications at cellular resolution.
- **TEA-seq** [Swanson 2021, eLife 10:e63632] — trimodal: transcripts + epitopes + chromatin accessibility.
- **ASAP-seq / ICICLE-seq** [Mimitou 2021, Nat Biotechnol 39:1246] — trimodal scalable chromatin + expression + protein.
- **Mass spectrometry-based proteomics**, CyTOF [Chevrier 2017 immune atlas].
- **Metabolic labelling for dynamics**: sci-fate [Cao 2020, Nat Biotechnol 38:980], scNT-seq [Qiu 2020, Nat Methods 17:991], metabolic-labelled scRNA [Battich 2020, Science 367:1151] → enables transcriptomic vector fields [Qiu 2022, Cell 185:690].

**Key limitation [Cui 2025]:** metabolic labelling not applicable to clinical samples — MFMs may help by learning dynamics from experimental data and generating missing-modality predictions for clinical data.

**Perturb-seq scope and scaling [Littman 2025, Cui 2025]:** Original Perturb-seq [Dixit 2016, Cell 167; Replogle 2022, Cell 185]; combinatorial space grows as 2^k − 1; current largest single screen ~10,000 perturbations (K562 genome-scale). Compressed Perturb-seq [Yao 2024, Nat Biotechnol 42:1282] gains ~10× scale with some information loss. Optical pooled screens (OPS) [Feldman 2019, Cell 179:787], image-based variants PerturbView [Kudo 2024], NIS-Seq [Fandrey 2024], spatial Perturb-seq [Binan 2025, Cell 188:2141], CRISPRmap [Gu 2024]. Multimodal Perturb-CITE-seq [Frangieh 2021, Nat Genet 53:332].

### Subcellular structure and condensates [Bunne 2023]

> "As the AIVC model grows in complexity, it is crucial to also model cellular organelles and membraneless compartments as units that play specific roles within the cell. Robustly capturing the functions of these units is vital to ensure accurate predictions, mechanistic interpretability and model generalizability."

Cited: Saar 2024 Nat. Commun. *Protein Condensate Atlas from predictive models of heteromolecular condensate composition* — the protein condensate atlas as a starting point.

---

## 2.4 Dissociation artefacts and how they confound interpretation

### Distinguishing measurement noise from biology

> "AIVC data must enable models to distinguish between technical (measurement) noise, stochastic biological variation and physiological differences." [Bunne 2023]

Whole-organism + organism-wide profiles spanning evolutionary history will be necessary to overcome the limitations of human-only datasets where controlled in-vivo perturbations are infeasible. 3D tissue biology / organoids (Bock 2021 Organoid Cell Atlas) are emerging as in-vitro systems for controlled perturbation studies — complementary to atlases.

Cited reviews of biological noise: Eling 2019 Nat. Rev. Genet. *Challenges in measuring and understanding biological noise*; Zopf 2013 *Cell-cycle dependence of transcription dominates noise in gene expression*; To & Maheshri 2010 *Noise can induce bimodality in positive transcriptional feedback loops without bistability*. [Bunne 2023]

### Gene-selection compositional bias propagates downstream

> "For instance, only a selection of genes is used for projection as datasets are filtered to keep only genes that are informative of the variability in the data. In particular, intron proximity to the 3' end may cause compositional bias affecting gene selection. Simultaneously, the interpretation of the projected velocities is hampered by the difficulty in identifying individual gene dynamics that give rise to the projections. For instance, projections can be distorted due to multiple dynamic processes that occur simultaneously in a specific regime, such as cell cycle and differentiation. Here, methods to assess gene selection bias, joint models for better latent space representations, and factor models to untangle compositional effects will be highly relevant." [Bergen 2021]

### Concrete QC + integration protocol [Gim 2025]

A canonical Seurat-CCA workflow that addresses many of these issues at the per-dataset level:

Three-step pipeline:
1. Retrieve raw count matrices from all six studies.
2. Per-dataset QC: keep genes expressed in ≥3 cells, cells with ≥200 detected genes; remove cells with >10 % mitochondrial reads; drop cells outside the 2.5th–97.5th percentile range for either total UMIs or detected genes. Doublet removal.
3. Per-dataset log-normalisation (scale factor 10,000); 2,000 highly-variable features per dataset by vst; CCA integration with 2,000 anchor genes; merged matrix → PCA → 20-dim k-shared-NN graph → Louvain clustering at resolution 1.5 → 40 clusters → UMAP.

**Final integrated dataset: 213,659 cells, GW8–26, 37 donors, six studies.**

**Software stack (verbatim):** Seurat v5.1.0; tidyverse; dplyr; R v4.4.2; Monocle3 v1.3.7 (pseudotime); WGCNA v1.73; DESeq2 v1.44.0; ComplexHeatmap v2.20.0; ggplot2 v3.5.1; ggpubr v0.6.0; CellChat v1.6.1; motifmatchr v1.28.0; IReNA workflow; scType (Ianevski 2022) + HGNChelper (Oh 2020) for semi-supervised cell-type annotation; LISI package for batch metrics.

**Batch / integration metrics (verbatim numbers) [Gim 2025]:**
- iLISI (integration Local Inverse Simpson's Index — should be high; perfect mixing = number of batches) for meta-data integrated dataset = **2.004** (Fig 2c).
- cLISI (cell-type LISI — should be ≈1 if cell-type identities are preserved) = **1.277** (Fig 2d; an alternative location reports 1.273).
- Control PBMC dataset (Kang 2018) gave iLISI 1.508, cLISI 1.146 — confirms the meta-data integration is healthy (Supp Fig 1b).
- LISI under complete batch mixing of meta-data = **2.714** (Supp Fig 1c).

**Pseudobulk DGE [Gim 2025].** Aggregate gene expression by `(donor × cell type)` (or `(donor × trimester)` for temporal) → DESeq2 v1.44.0 → negative-binomial GLM → two-sided Wald test → Benjamini-Hochberg FDR. Filter: total counts ≥10. DEG thresholds: adjusted p < 0.05, |log2FC| > 2. Effect-size = log2FC with 95 % Wald CIs.

The authors are explicit that **pseudobulk is needed precisely because per-cell counts are noisy and donor sampling is uneven across studies** — a healthy reminder that "single-cell" does not mean "use single cells directly for differential testing".

### Cell-type annotation example (anchoring downstream interpretation) [Gim 2025]

**Cell-type annotations (12 classes).** NSC subtypes — ventricular radial glia (vRG), outer radial glia (oRG), truncated radial glia (tRG); IPC (intermediate progenitor); Imm.GExN (immature glutamatergic excitatory neuron); M.GExN (maturing GExN); unspecific neuron; GABA IN; astrocyte; OPC; microglia; endothelial.

**Cell-type canonical markers used for annotation (Fig 2e, verbatim).** CD34/PECAM1 (endothelial), TREM2/TMEM119 (microglia), PDGFRA/PCDH15 (OPC), SLC1A3/SPARCL1 (astrocyte), GAD1/GAD2 (GABA IN), GRIN2B/GAP43/NRP1/TBR1 (excitatory neurons), INSM1/EOMES (IPC), ANXA1/CRYAB/FAM107A/MOXD1 (RG subtypes), EMX2/HMGA2/SOX2 (NSC).

**Unspecific neuron cluster — gene-ontology hint [Gim 2025].** Cluster of neurons that didn't fit canonical neuronal types; upregulated **neuronal haemoglobin genes** and elevated metabolic activity → indicative of a less-differentiated state. DGE + GO analysis used to diagnose this (Supp Fig 2c–e). The detection of haemoglobin-marked "unspecific" cells is a classic dissociation/contamination signature worth flagging.

**RG subtype heterogeneity [Gim 2025].** Multiple clusters concordant with vRG (n=37 donors) and oRG (n=35) within the integrated UMAP — gene-expression heterogeneity within these NSC populations is preserved by the integration (Supp Fig 2b). tRG has n=24 donors.

**HOPX-high / LGALS3+ thresholds (concrete operational definitions).** `HOPX_high` ≡ expression > mean HOPX in NSCs. `LGALS3_high` ≡ expression > 1. `LGALS3+` ≡ expression > 0.

**[Caption]** Fig 2: Framework of scRNA-seq meta-analysis integrating multiple datasets. (a) Processing pipeline overview. (b) Dot plot of each study's contribution per gestational week — proportion of cells encoded by dot size, raw count by colour. (c) UMAP coloured by source study with iLISI = 2.004. (d) UMAP coloured by 12 annotated cell types with cLISI = 1.273. (e) Dot plot of canonical cell-type markers (dot size = % expressing, colour = mean expression).

---

## 2.5 Generative modelling of single-cell counts

### Sparsity-aware embedding (scLDM) [Palla 2025]

**Drop-zero embedding** — encode only the indices `ℰ = {i : x_i > 0}` of expressed genes (with their counts), pad with a `PAD` token to fixed context length `d < D` ("Context construction"), and feed `(x_ℰ, ℰ)` pairs into a permutation-invariant transformer encoder. Rationale: zeros are mostly technical dropouts; padding tokens are explicit placeholders with zero counts and "do not introduce spurious biological information". [Palla 2025, F.1]

### The exchangeability assumption for genes [Palla 2025]

> "gene expression profiles are **exchangeable** sets, where the order of genes carries no meaning."

Modelling implication: the generative model must satisfy `p(x_ℐ | ℐ) = p(x_π(ℐ) | π(ℐ))`. Existing models violate this by either (i) imposing a fixed gene ordering (autoregressive models, scGPT-style) — "misspecifying the order in ARMs can result in a huge drop in their performance" [Palla 2025 citing Kim et al 2025], or (ii) restricting to HVGs (CFGen, scDiffusion).

### scLDM architecture

Two-stage model:

- **Stage 1 — VAE**: encoder is permutation-invariant; decoder is permutation-equivariant. Both are built from a *Multi-head Cross-Attention Block* (MCAB):
  - **MCAB(X, S)** uses learnable pseudoinputs **S** as queries; if S is fixed, MCAB is permutation-invariant in X (Property 3), making it the encoder's pooling operator.
  - In the decoder, **S = E_ℐ** (embeddings indexed by ℐ); MCAB then becomes permutation-equivariant w.r.t. ℐ (Property 4), so permuting gene IDs permutes the output rows identically.
- **Stage 2 — LDM**: VAE is frozen, prior 𝒩(𝐙|𝟎, 𝐈) is replaced by a Diffusion Transformer (DiT) trained with the **flow-matching loss** on **linear interpolants** via the Scalable Interpolant Transformers (SiT) library.

### Conditional likelihood — Negative-Binomial parameterization

> "We apply a softmax transformation to obtain normalized ratios... where ∑_{i=1}^{D} p_i = 1. To obtain the expected expression counts, we scale these probabilities by the cell-specific library size 𝐿... 𝜇_i = L · p_i ... x_i ~ NB(𝜇_i, 𝛼_i)." [Palla 2025, F.2]

Two dispersion options: (1) shared dispersion 𝛼_i = 𝛼; (2) gene-specific dispersion 𝛼 = (𝛼_1, …, 𝛼_D).

### Classifier-free guidance for FM (joint conditioning)

scLDM uses **joint conditioning** classifier-free guidance over attribute combinations y ∈ {0,1}^J, with `Null` for unconditional. This contrasts with CFGen's **additive conditioning** `ṽ = v(Null) + Σ ω_j [v(y_j) − v(Null)]` (assumes Σ y_j = 1). Supplementary Table 15 reports the standard (joint) approach is superior for multi-attribute perturbational data. [Palla 2025]

### Why MCAB / pseudoinputs over PMA / ISAB

SetTransformer uses Pooling by Multi-head Attention (PMA(X) = MAB(S, rFF(X))) and Induced Set Attention Block (ISAB(X) = MAB(X, MAB(U, X))). scLDM advocates instead **a single multi-head attention layer with pseudoinputs S followed by a stack of transformer blocks**, arguing "applying a single multi-head attention layer in a transformer block to obtain a fixed-size output, and then a series of transformer blocks" is a better parameterization for high-dimensional sparse gene data. [Palla 2025, E]

### Limits of state-of-the-art compared

[Palla 2025] benchmarks scVI, scDiffusion, CFGen, CPA, scGPT, STATE-Tx, AIDO.Cell, Geneformer, UCE, TranscriptFormer. Two key observations:

- On reconstruction (Tabula Muris, HLCA, Dentate Gyrus): scLDM consistently has lowest reconstruction error and highest PCC — interpreted as the transformer-based VAE capturing structure that MLP-based VAEs (scVI, CFGen) miss.
- On embedding quality (COVID-19, Tabula Sapiens 2.0): scLDM matches or exceeds all foundation-model baselines; differences within COVID-19 are statistically meaningful but smaller than the reconstruction gap, and on Tabula Sapiens differences across top models are within uncertainty (≤0.005 F1).

(Foundation models for cells are covered in depth in §07.)

---

## 2.6 Limits and known failure modes

A consolidated list of where single-cell methods break down, distilled from the inputs:

1. **Dropout is structural, not a bug.** ≥70% zero-entries is the rule, not the exception [Palla 2025]. Methods that ignore this (PCA, t-SNE, naive DE pipelines) mix rare cell populations into commoner ones [Li 2017].
2. **Snapshot ≠ dynamics.** scRNA-seq cannot follow a cell over time [Bergen 2021]; RNA velocity, metabolic labelling and generative latent dynamics all try to recover dynamics post-hoc, each with its own assumption set. (See §05.)
3. **Batch effects scale with study count.** From 4 batches (brain atlas) to 166 (lung atlas) [Wang 2025] — methods validated on one regime will not transfer to the other without re-tuning.
4. **Two-modality batch correction is unsolved.** Independent per-modality correction breaks the modality coupling required by RNA velocity-style models [Bergen 2021].
5. **Single-nucleus is not single-cell.** Spliced/unspliced balance is distorted; nuclear export and degradation assumptions of velocity models are unverified for nuclei [Bergen 2021].
6. **MNase sequence bias.** scRibo-seq requires a learned A-site correction; bulk Ribo-seq's constant-offset assumption fails because MNase preferentially cuts 5′ of A or U [VanInsberghe 2021].
7. **Single-cell proteomics access is gated by instrumentation.** Most datasets are method-development, not yet representative biology [George 2023].
8. **Metabolic labelling does not work in clinical samples** [Cui 2025] — limits dynamics readouts where they would be most useful for human disease.
9. **Perturb-seq scaling is combinatorial.** 2^k − 1 combinations; even the largest screen at ~10,000 perturbations is a tiny fraction of the meaningful space [Littman 2025, Cui 2025]. Compressed Perturb-seq [Yao 2024] trades scale for fidelity.
10. **Gene-selection compositional bias** (intron proximity to 3′ end, HVG filtering) propagates into every downstream projection and embedding [Bergen 2021].
11. **Dynamic processes are entangled.** Cell cycle and differentiation co-occur and confound projections; separating them requires explicit joint models or factor models [Bergen 2021].
12. **Pseudobulk is often necessary.** Donor-uneven, per-cell-noisy data is more reliably analysed by aggregating to `(donor × cell type)` and running DESeq2-style negative-binomial GLMs [Gim 2025].
13. **Annotation artefacts mimic biology.** "Unspecific neuron" clusters marked by haemoglobin genes [Gim 2025] are the kind of dissociation/contamination signature that an unwary downstream method will treat as a real cell state.
14. **Exchangeability is a constraint, not a freedom.** Autoregressive models that assume a fixed gene order are misspecified and lose performance accordingly [Palla 2025 citing Kim et al 2025].
15. **Subcellular / condensate biology is not yet captured** [Bunne 2023]. Models that treat the cell as a bag of mRNA counts will miss organelle and membraneless-compartment dynamics.

---

## Cross-references

- **§05 Temporal modelling and dynamics** — RNA velocity, metabolic-labelling vector fields, pseudotime, cell-cycle decomposition over scRibo data, and the broader question of how to recover dynamics from snapshots.
- **§07 Cross-modal foundation models and integration** — scGPT, Geneformer, UCE, scFoundation, scLDM as a foundation-model class; CITE-seq / 10X Multiome / TEA-seq integration; multi-modal Perturb-seq.
- **§09 delta-te application** — why drop-out-aware embeddings, NB-parameterised generative models, and learned scRibo A-site corrections all feed directly into a single-cell translational-efficiency readout, and where each of the failure modes above will bite.
