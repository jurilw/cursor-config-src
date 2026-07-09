# 01 — Cell atlases and public resources

## Executive summary

The public-data landscape for multi-omics modelling now spans (a) federated, ontology-curated knowledgebases (Expression Atlas / SCEA at EMBL-EBI) `[George 2023]`, (b) large consortium atlases (HCA, HuBMAP, HTAN, ENCODE, IHEC, Tabula Muris/Sapiens/Microcebus, Fly Cell Atlas, Zebrahub) `[Cui 2025] [Bunne 2023]`, (c) cell-platform aggregators (CZ CELLxGENE — scaled from ~30M to 93M cells in a single year and used to pretrain scLDM, scGPT, Geneformer) `[Cui 2025] [Palla 2025]`, (d) proteomics catalogs (PeptideAtlas / ProteomeXchange / THISP / neXtProt / HLA Ligand Atlas) `[Deutsch 2024]`, and (e) modality-specific reference resources (GENCODE, Ensembl GTF, Illumina iGenomes, GTEx, ChIP-Atlas, TRANSFAC, Human Matrisome DB, NDD risk-gene unions) `[Deutsch 2024] [Gim 2025] [Love 2014]`. Across all five inputs, two structural observations dominate: ontology-anchored, FAIR metadata is what makes these resources composable for downstream models `[George 2023]`, and paired multi-omics data remain the binding constraint for cross-modal foundation models — CZ CELLxGENE alone hosts ~200,000 human scATAC-seq cells against tens of millions of scRNA-seq `[Cui 2025]`. Sequence Read Archive holds >14 PB of biological data (>1000× the ChatGPT training corpus) but is dominated by human/mouse/E. coli, so trained multi-omics models inherit strong species and ancestry biases `[Bunne 2023]`. The resources below are organised by modality and role (atlas → reference annotation → derived benchmark sets).

---

## EMBL-EBI: Expression Atlas and Single Cell Expression Atlas `[George 2023]`

### Scope and access

Expression Atlas (www.ebi.ac.uk/gxa) and Single Cell Expression Atlas (www.ebi.ac.uk/gxa/sc) are sibling EMBL-EBI knowledgebases maintained by the Gene Expression team. They serve gene and protein expression and localisation at bulk and single-cell level, with two query modes:

- **Baseline** — expression in normal tissue across multiple species.
- **Differential** — response to perturbations (disease, genotype change).

Technologies covered include bulk sequencing, microarray, well-based and multiplexed single-cell sequencing, and (in Expression Atlas) MS-based proteomics integrated alongside transcriptomics so that protein expression is reported in gene coordinates and supports direct transcriptomics ↔ proteomics integration. Upstream archives sourced: **BioStudies, PRIDE, NCBI GEO, ENA, dbGaP, EGA**.

### Release counts (July 2023 / SCEA March 2023)

- **Expression Atlas (bulk):** 4,424 datasets / 15,840 assays / 66 organisms / 93 proteomics datasets / 340 baseline experiments across 47 organisms. New species added: *Drosophila pseudoobscura*.
- **Single Cell Expression Atlas:** 355 datasets / 21 species / >17 M cells (10.5 M passed QC). New species added: *Xenopus tropicalis*.

**Top species by experiment count (Table 1, columns: SCEA / EA / Proteomics):**

- *H. sapiens*: 146 / 1600 / 64
- *M. musculus*: 122 / 1273 / 20
- *D. melanogaster*: 29 / 150
- *D. rerio*: 14 / 26
- *A. thaliana*: 13 / 625
- *G. gallus*: 4 / 40 / 9
- *R. norvegicus*: 3 / 186
- *Z. mays*: 2 / 89
- *O. sativa Japonica*: 2 / 112
- *S. cerevisiae*: 1 / 49

A plant single-cell gap is explicit: *Z. mays* has 2 SCEA records vs 89 EA records.

### Proteomics integration

- 93 proteomics datasets integrated (label-free).
- **DDA branch** — analysed with MaxQuant + in-house post-processing. Baseline tissue datasets finalised for human (32 organs), mouse (13 organs), rat (8 organs). Farm pig (*Sus scrofa*, 14 organs, 15 datasets) being integrated. 12 colorectal-cancer datasets reanalysed and tagged 'ColCancer2023' for biomarker detection.
- **DIA branch** — pilot reanalysis (DIAPilot2021) used the 'Pan Human library' approach with cell-line, human cancer and plasma samples; library-free DIA-NN is being benchmarked; future integrations target human baseline tissues.

### FAIR principles and curation

All data and pipelines are designed around FAIR (Findable, Accessible, Interoperable, Reusable). Metadata is mapped to controlled-vocabulary ontologies, with species-specific ontologies where applicable (e.g. the Drosophila gross-anatomy ontology FBbt for *D. melanogaster*, maintained by FlyBase). All data visualisations and processed data are CC0 under the EMBL-EBI access policy. Quote: *"All data and analysis pipelines are designed to incorporate FAIR data principles to allow for their reuse and uptake by the scientific community. Data ingestion focuses on structuring metadata and mapping to ontology terms (controlled vocabularies) with input from species-specific and subject-matter experts (SMEs)."* `[George 2023]`

### Pipeline modernisation

- Migration to modern workflow managers — **Snakemake, Nextflow, Galaxy** — for portability, cloud deployment and automatic dependency resolution.
- **snRNA-seq fix:** prior droplet-quantification workflow showed low alignment rates for single-nucleus experiments. Internal benchmark of `alevin`, `alevin-fry`, `kallisto|bustools`, `STARsolo` led to switching from alevin to **alevin-fry** with unspliced (intron-containing) transcripts references; alevin-fry was faster and lower-memory (corroborating He et al. 2022).
- Code repositories: `atlas-web-single-cell`, `atlas-web-bulk`, `CATD_snakemake`, `snRNA-mapping-rate` (Nextflow benchmark pipeline).

### Visualisations

- tSNE and UMAP dimensionality-reduction plots overlaid with clustering or metadata.
- Marker-gene heatmaps for cluster identity.
- Interactive cell-level **anatomograms** and cell-type gene-expression heatmaps for selected datasets.

### Anatomograms

Anatomograms are interactive single-cell visualisations of cell types *in situ* for healthy adult human tissue, now expanding to *D. melanogaster* and the gut. They are developed via cross-team collaboration between web developers, bioinformaticians, artists, data curators and SMEs in the relevant scientific community.

- **Build process:** artists/curators create an overview of organ structure including sub-organism and cell-type configurations. Top-level macrostructures → "zoom in" → microstructures → cell-level architecture. Images are shape layers on top of a base image, recreating the hierarchical organ → tissue → cell relationship.
- **Hierarchy** mirrors the corresponding organ + cell-type ontologies. Where required, missing cell types and sub-tissue structures are identified, defined and added to the relevant ontology via community collaboration.
- **Shape ↔ data linkage** is by metadata-curation mapping: datasets are mapped to ontology terms (including inferred cell-type information), and these mappings correspond to ontology-shape mappings in the anatomogram, producing a link between shape and expression profile + cell-type heatmap.
- **New anatomograms:** whole healthy adult human digestive tract — colon, large and small intestines, mesenteric lymph nodes, anus (with the Human Gut Cell Atlas).
- **Drosophila anatomograms (initial):** reproductive organs (ovary, testis), whole adult fly, composite organs.

### Cell-type wheel metadata search

Latest SCEA feature: a "metadata search" option for entities (organism part, cell type, disease), mirroring bulk Expression Atlas functionality. Search is **ontology-mediated**: a query expands across synonyms, spellings, and child terms (e.g. "cancer" includes "lung cancer", "glioblastoma", etc.). Results render as a **cell-type wheel**: layered rings of increasing specificity (innermost = search term → species → tissue → cell type at the outer ring). Selecting a ring refactors the next outer ring. Selecting an entity in the outermost ring displays a heatmap of the **top 5 genes** for that cell type alongside the wheel; users can compare broad consensus and divergence in top-expressed genes across datasets where the entity (e.g. Paneth cell in pancreas, in human datasets) has been investigated (Figure 1). All visualisations are downloadable as high-quality images.

### Community / collaborative ecosystem

Collaborators: Plant Cell Atlas, Fly Cell Atlas, Human Cell Atlas (Human Gut Cell Atlas specifically for digestive-tract anatomograms — Elmentaite 2021), European Diagnostic Transcriptomic Library (EDTL), Gramene (plant), FlyBase.

- **FlyBase integration:** SCEA feeds back per-cell-type "extent of expression" (proportion of cells of a given type expressing the gene) and "average expression" (CPM-normalised) into FlyBase records. Cell-type ribbon visualisation tiles coloured by extent of expression for the Fly Cell Atlas dataset.
- **Gramene integration:** plant expression data dynamically represented via an embedded Atlas widget within Gramene's search browser.

A community-engagement caveat is flagged: *"Future work in the team aims to make the process of community engagement as easy as possible with the aim of encouraging users to submit data directly to the Atlases as a potential endpoint. This would help resources continue to ingest data in line with the increase in publications which far outstrips the ability of manual curation teams to do so."* The programmatic ENA-API conversion of GEO/ENA data to MAGE-TAB is the bridge for that goal `[George 2023]`.

---

## Consortium cell atlases (single-cell, multi-tissue, multi-modal)

### Headline atlases referenced across the corpus

`[Cui 2025]` and `[Bunne 2023]` together enumerate the consortium-scale resources that underpin most multi-omics foundation-model work:

- **Human Cell Atlas (HCA)** — single-cell atlas mapping cellular diversity across human tissues `[Regev 2017]`, with medical-impact framing in `[Rood 2022]`. `[Cui 2025]`
- **HuBMAP** — NIH Human Biomolecular Atlas Program `[HuBMAP Consortium 2019, Nature 574:187]`. `[Cui 2025]`
- **HTAN** — Human Tumor Atlas Network `[Rozenblatt-Rosen 2020, Cell 181:236]`. `[Cui 2025]`
- **ENCODE** — Encyclopedia of DNA Elements `[Luo 2020, NAR 48:D882]`. `[Cui 2025] [Bunne 2023]`
- **IHEC** — International Human Epigenome Consortium `[Stunnenberg 2016, Cell 167:1897]`. `[Cui 2025]`
- **Tabula Muris** — 20 mouse organs, cross-species evolutionary context `[Tabula Muris Consortium 2018, Nature 562:367]`. `[Cui 2025] [Bunne 2023]`
- **Mouse primary motor cortex transcriptomic + epigenomic atlas** `[Yao 2021, Nature 598:103]`. `[Cui 2025]`
- **Human Cell Landscape** `[Han 2020, Nature 581:303]`. `[Cui 2025]`
- **Tabula Sapiens** (376 eabl4896), **Tabula Microcebus**, **Fly Cell Atlas**, **Aging Fly Cell Atlas**, **Zebrahub** (multimodal zebrafish atlas), **OpenCell** (endogenous-tagging cartography), plus the Human Genome Project, HapMap, TCGA, GTEx, Human Protein Atlas (HPA), and population-scale biobank efforts. `[Bunne 2023]`

### CZ CELLxGENE Human Census

`https://cellxgene.cziscience.com/` — single-cell data platform `[CZI 2025, NAR 53:D886]`. **Scaled from ~30 M to 93 M cells in one year.** Foundation models including scGPT and Geneformer already pretrain on tens of millions of cells via this resource `[Cui 2025]`. Used in `[Palla 2025]` to train three sizes of scLDM-VAE (≈ 20 M, 70 M, 270 M parameters) as foundation-style embedding learners.

### Key data gaps and biases

- **Multi-omics gap:** CELLxGENE hosts only ~200,000 cells of human scATAC-seq vs. tens of millions of scRNA-seq. **Paired multi-omics** (10X Multiome, CITE-seq, ASAP-seq) data remain scarce — these will be the essential anchor points for cross-modal MFM pretraining `[Cui 2025]`.
- **Sequence-archive scale:** SRA holds >14 PB of biological sequence data, >1000× the dataset used to train ChatGPT, but large parts may be redundant or have diminishing returns; scaling laws for biological models are unsettled `[Bunne 2023]`.
- **Species and population bias:** human + mouse + *E. coli* are heavily over-represented in sequence and literature databases; strong **species biases** are encoded in trained models. Additional biases toward specific diseases or human ancestral populations could reduce AIVC (AI Virtual Cell) impact `[Bunne 2023]`.

### Atlas-derived benchmark sets used in `[Palla 2025]`

The scLDM evaluation uses several atlas-derived sets as generation, OOD-embedding, and perturbation benchmarks:

- **Tabula Muris** — 245,389 cells / 19,734 genes / 123 cell types. Used as the generation benchmark; scLDM reduces reconstruction RE from 5547.6 (CFGen) / 5588.2 (scVI) to **4569.6**; PCC 0.221/0.136 → **0.391**; MSE 0.132/0.127 → **0.092**.
- **Human Lung Cell Atlas (HLCA)** — 584,944 cells / 27,997 genes / 50 cell types. scLDM RE 4102.1 vs. CFGen 5428.7 / scVI 5659.2; PCC 0.421 vs. 0.146 / 0.125; MSE 0.069 vs. 0.117 / 0.238.
- **Dentate Gyrus** scRNA-seq — 18,213 cells / 17,002 genes / 14 cell types. Used both as a generation benchmark and (per `[Bergen 2021]`) as the canonical neurogenesis exemplar for RNA-velocity multiple-kinetic-regime cases.
- **Tabula Sapiens 2.0** — 1,482,026 cells across six evaluated tissues (blood, spleen, lymph node, small intestine, thymus, liver); ≈ 25 k genes; 22 cell types after filtering cell types with < 100 cells. Used as **out-of-distribution embedding evaluation**; scLDM (20 M) F1 = 0.804 ≥ scGPT 0.800 ≈ scVI 0.799 ≈ TranscriptFormer 0.799 ≥ UCE 0.796 > Geneformer 0.777 > AIDO.Cell 0.724.
- **COVID-19 lung scRNA-seq** — 4 donors, 354,026 cells, 27,998 genes, 55 cell types. Binary "infected vs uninfected" benchmark; scLDM (270 M) F1 = 0.820 ± 0.001, beating TranscriptFormer 0.814, UCE 0.775, scGPT 0.779, Geneformer 0.768, AIDO.Cell 0.717, scVI 0.675.
- **Parse 1M (10 Million Human PBMCs)** — 1,267,690 cells, 2,000 HVGs, 18 cell types, 90 cytokine perturbations + control; one donor focused; CD4-Naive cells + 27 cytokine perturbations held out.
- **Replogle-Nadig** genetic-perturbation atlas — 624,158 cells, 2,000 HVGs, 4 cell lines (jurkat, k562, rpe1, hepg2), 2,024 gene knockouts; 372 HepG2 gene-edits held out.

`[Littman 2025]` data-access pointers for the same perturbation universe: Replogle harmonised data at `https://zenodo.org/records/7041849` (scPerturb, Peidli 2024); Nadig HepG2/Jurkat at GEO `GSE264667`. PRESAGE embeddings: zenodo `15587986`. Code: `github.com/genentech/PRESAGE`.

---

## RNA-velocity and single-cell ribosome-profiling reference sets

### scVelo perspectives `[Bergen 2021]`

All publicly accessible at `https://scvelo.org` (except CD34+ cord blood):

- Hippocampal dentate gyrus neurogenesis P12 and P35 — GEO `GSE95753`; P0 and P5 hippocampus — `GSE104323`.
- Mouse gastrulation atlas (Pijuan-Sala et al, 2019) — `GSE87038`.
- Human bone marrow CD34+ hematopoietic cells (Setty et al, 2019) — Human Cell Atlas data portal.
- 68k PBMC (Zheng et al, 2017) — SRA `SRP073767`.
- CD34+ cord blood cells (Göttgens / Wilson, unpublished as of 2021).
- Documented case study at `https://scvelo.org/perspectives`.

### scRibo-seq `[VanInsberghe 2021]`

- Primary scRibo-seq data: GEO `GSE162060`. Bulk Ribo-seq comparators: `GSE37744` (Darnell), `GSE125218`, `GSE113751`, `GSE67902`. Code: `https://github.com/mvanins/scRiboSeq_manuscript`.
- Reference annotations: **Gencode human release 34 (GRCh38.p13)** and **mouse release 24 (GRCm38.p6)**.
- **tRNAscan-SE 2.0.7** for tRNA annotation; rRNA sequences from **NCBI RefSeq** (human: 12S_RNR1, 16S_RNR2, RNA45SN1–5, RNA5S1–17; mouse: Rn45s, Rn5s, 12s_16s, Rn47s).

---

## Proteomics resources and the Human Proteome Project ecosystem `[Deutsch 2024]`

### Catalogs and submission hubs

- **PeptideAtlas** (`https://peptideatlas.org/`) — community resource ingesting all ProteomeXchange (PXD) submissions, reprocessed annually with the Trans-Proteomic Pipeline (TPP), exposing searchable peptide-spectrum-match (PSM) catalogs. Basis for HUPO Human Proteome Project (HPP) certification of canonical human proteins. A dedicated ncORF browse interface is at `https://peptideatlas.org/builds/human/#ncORFs`.
- **ProteomeXchange (PXD)** — global submission and distribution hub for proteomics raw data; 413 datasets used in `[Deutsch 2024]`.
- **THISP (Tiered Human Integrated Search Proteome) level-4** — canonical search space; 2023-02 build for non-HLA, 2023-07 build for HLA, both augmented with **7,264 GENCODE Ribo-seq ncORFs** from Mudge et al. plus "CONTRIB" putative ncORF sequences.
- **neXtProt 2023 "core proteome"** — 20,389 canonical proteins; only entries in this set can attain "canonical" PeptideAtlas status (constraint for HPP integration).
- **GENCODE / Ensembl** — primary protein-coding gene annotation; integrates ncORF tier evidence to upgrade ncORFs to protein-coding-gene status (e.g. c11riboseqorf4 → ENSG00000293685).
- **UniProtKB / Swiss-Prot** — companion canonical proteome reference.
- **HUPO-HPP / HUPO-HIPP** — Human Proteome Organization Human Proteome Project / Human ImmunoPeptidome Project; sets the verification guidelines (MS Data Interpretation Guidelines 3.0).
- **HLA Ligand Atlas** (PXD019643) — tissue-categorised immunopeptidomics atlas; used for tissue-specific ncORF presentation analysis.
- **GWIPS-viz** (`https://gwips.ucc.ie/`) — Ribo-seq browser used for manual inspection of in-frame P-site (initiation) and A-site (elongation) signal at ncORF loci.

### Build statistics (2023)

- **Human non-HLA PeptideAtlas 2023-06 build:** 295 PXDs → 1,172 experiments → **3.5 billion MS/MS spectra**; 96.3 % tryptic digest.
- **Human HLA PeptideAtlas 2023-11 build:** 118 HLA immunopeptide-enriched PXDs → 592 experiments → **240 million MS/MS spectra** from 9,776 MS runs.

### Cumulative growth `[Deutsch 2024 Supp Fig S1]`

- Non-HLA build cumulatively reports **>2.8 million distinct peptides** in 573 million PSMs across 1,172 experiments; cumulative canonical-protein count = **16,888 / 20,359** (83.0 %).
- HLA build: **>0.86 million distinct peptides** in 28 million PSMs across 592 experiments; cumulative canonical proteins = **13,799**.
- Both cumulative protein curves are saturating: over the last 100 million PSMs, peptide curves still grow at ~2,000 peptides per million PSMs, while *new* validated canonical proteins arrive at only ~1 per million PSMs in the non-HLA build.

### HLA-II detection anomaly `[Deutsch 2024 Supp Fig S2]`

Of 3,116 ncORF-mapping HLA peptides, only 179 (5.7 %) appear in HLA-II runs (most plausibly as accidental HLA-I carryover from imperfect HLA-II pulldown); 22 of these 179 are *exclusively* HLA-II. Fourteen of the 22 are ≥ 14 aa (compatible with HLA-II length preference) — still a small minority, reinforcing the HLA-I-exclusive finding.

### Captions

**[Caption]** Supp Fig S3 — Comparisons of detected vs undetected ncORFs. (a) Counts per ORF biotype; (b) percentages; (c) counts per length bin; (d) percentages by length; 95 % CIs as black lines on bars. (e) Proportion of Ribo-seq-ORF-derived HLA peptides by biotype categorised by cancer-only / non-cancer-only / both. No significant changes in ORF biotype recovery between sample types. (f) Density plots: cancer vs non-cancer vs both for peptide length, mass, hydrophobicity, isoelectric point — no significant difference.

**[Caption]** Supp Fig S4 — Determinants of ncORF detection. (a) Violin: min NetMHCpan rank for detected vs undetected 9mers per HLA-typing. (b) Violin: per ORF percentage of 9mers with NetMHCpan rank ≤ 2 across 154 HLA alleles. (c) Hydrophobicity comparisons for first 30 % and last 30 % of ncORF sequence. (e–f) Expression comparisons by biotype and by tissue. (g–h) HLA Ligand Atlas binding-prediction correlation and GTEx expression for 224/277 ncORF source genes.

**[Caption]** Supp Fig S5 — c5norep142, an intORF in *MATR3*. Ribo-seq initiation peak at the methionine TIS (green). Two HLA-I peptides illustrated with near-complete fragment-ion coverage: VVDASFFLK (USI `mzspec:PXD037270:Liv32_1176935F:scan:33690:VVDASFFLK/2`) and KLAELFTSW (USI `mzspec:PXD011628:PBMC009_msms37:scan:16281:KLAELFTSW/2`). Lower panel: positions of all 8 observed immunopeptidomic peptides. Middle panel: positions of NetMHCpan-predicted binders (rank < 2) against at least one observed HLA allele. Top panel: count of predicted-binder peptides at each amino acid position. Detected peptides occur in the regions with the highest predicted-binder density (except near offset 62).

---

## Developmental and tissue-context reference resources

### Developing-human-brain meta-cohort `[Gim 2025]`

Six donor source datasets pooled into a 37-donor meta-cohort spanning GW8–26:

- **Zhong 2018** (Nature, GSE104276) — developmental human PFC.
- **Trevino 2021** (Cell, GSE162170) — chromatin + scRNA of developing cortex.
- **Cameron 2023** (Biol Psychiatry, EGAS00001006537) — snRNA across 5 prenatal brain regions, SCZ-risk emphasis.
- **van Bruggen 2022** (Dev Cell, EGAS00001006136) — early oligodendrogenesis.
- **Bhaduri 2021** (Nature) — cortical arealisation atlas, via NeMO Archive.
- **Eze 2021** (Nat Neurosci) — early human brain atlas, neuroepithelial / early RG heterogeneity, via NeMO.

### Specialised reference databases `[Gim 2025]`

- **Human Matrisome database** (`http://matrisomeproject.mit.edu/`) — Naba 2012 / Shao 2023 MatrisomeDB 2.0; 1,027 matrisome genes split into 274 core + 753 matrisome-associated.
- **NDD risk-gene databases:** SFARI Gene (1,162 genes, autism), Geisinger Developmental Brain Disorder Gene Database (1,183), SysNDD (1,372). **Union = 2,723 unique NDD risk genes**; intersection with matrisome = **139**.
- **ChIP-Atlas** (`https://chip-atlas.org/`) — Zou 2024, Oki 2018 — histone-ChIP-seq and ATAC-seq mining (used for LGALS3 promoter region in `[Gim 2025]`).
- **TRANSFAC** — TF binding-motif database, used for IReNA TF inference.
- **GTEx** — tissue gene-expression reference; in `[Deutsch 2024]` used for ncORF expression analysis (FPKM per tissue).
- **Cancer Gene Census** (accessed 2024-01-04) — used for cancer-gene classification of ncORF-hosting loci.

---

## Genome-annotation and infrastructure references for bulk/multi-omics analysis `[Love 2014]`

- **Ensembl GTF** releases (e.g. release 70 for human GRCh37, release 66 for mouse NCBIM37) — used for DESeq2 read counting via `summarizeOverlaps` from `GenomicRanges` `[Lawrence 2013]`.
- **Illumina iGenomes** — reference sequences and annotations used for alignment.
- **Bioconductor infrastructure** `[Gentleman 2004]` — DESeq2 lives in an ecosystem where `SummarizedExperiment` is the canonical container for count matrices plus gene-model metadata, integrating with `GenomicAlignments`, `GenomicRanges`, `easyRNASeq`, `featureCounts`, `htseq-count`. **This integration pattern is the reference template for downstream multi-omics analysis pipelines in R.**

---

## Benchmark datasets for differential-expression and compositional methods

### DESeq2-era public datasets `[Love 2014]`

- **Bottomly 2011** (PLoS ONE) — RNA-seq of two mouse strains (C57BL/6J vs DBA/2J) striatum; used for DESeq2 dispersion / LFC reproducibility benchmarks. Accession: SRA `SRP004777`.
- **Pickrell 2010** (Nature) — RNA-seq of human lymphoblastoid cell lines from unrelated Nigerian individuals; used for null/mock comparisons of DE algorithms. Accession: SRA `SRP001540`.
- **Hammer 2010** (Genome Res) — rat dorsal-root-ganglion RNA-seq after spinal nerve ligation (2 weeks and 2 months); subtle conditions, used for rlog clustering demos. Pulled from **ReCount** `[Frazee 2011]`.

### scRNA-seq benchmark sets for SCRL `[Li 2017]`

- **Guo 2015** (Cell) — 330 single cells covering human PGCs (PGC, SOMA, ICM cell types).
- **Petropoulos 2016** (Cell) — 1,529 single cells from 88 human pre-implantation embryos, stages E3–E7.
- **Pollen 2014** (Nat Biotechnol) — 301 single cells across 11 cell lines (pluripotent, blood, skin, neural).

### Compositional/proportionality benchmarks `[Quinn 2017]`

- **Marguerat 2012** (Cell) — quantitative fission-yeast (*S. pombe*) transcriptome and proteome in proliferating vs. quiescent cells; **known absolute counts**, used by `propr` to evaluate proportionality vs. absolute correlation.
- **Rollins 2015** (Mol Ecol) — cane toad (*Rhinella marina*) RNA-seq, 20 toads (10 QLD vs. 10 WA), 57,580 transcripts; the worked example of `propr` on RNA-seq.

### Cross-cutting knowledge bases

- **IntPath** `[Zhou 2012]` — integrated pathway gene-relationship database used as the prior network in SCRL.
- **ReCount** `[Frazee 2011]` — multi-experiment resource of analysis-ready RNA-seq gene count datasets.

---

## Cross-references

- See **section 02** for the methods (DESeq2, propr, SCRL, scVelo, scLDM) that consume these atlases and benchmark sets.
- See **section 03** for spatial-omics atlases and tissue-context references that complement the single-cell sets here.
- See **section 04** for ncORF / Ribo-seq biology that draws on PeptideAtlas, THISP and GENCODE.
- See **section 06** for evaluation metrics on these atlas-derived benchmarks (RE, PCC, MSE, F1).
- See **section 07** for perturbation-specific resources (Replogle, Nadig, scPerturb, PRESAGE).
- See **section 08** for foundation-model perspectives (scGPT, Geneformer, UCE, TranscriptFormer, AIDO.Cell, scLDM) that pretrain on CZ CELLxGENE.
- See **section 09** for the FAIR / ontology / metadata-curation principles that make EMBL-EBI Atlases composable.
