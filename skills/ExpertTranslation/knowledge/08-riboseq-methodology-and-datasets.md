This section covers ribosome profiling methodology, measurement methods, and data compendia. Part 8 of 11.

## Translation Measurement Methods
- Radioactive amino-acid incorporation: classic global or specific (via IP); simple but low resolution
- SILAC (stable isotope labeling) + mass spec: newly synthesized protein quantification (Schwanhausser 2011)
- Ribosome transit time assay: average protein size / transit time → elongation+termination rate (Fan & Penman 1970)
- Per-protein initiation rate = polysome size / ribosome transit time (Palmiter 1975)
- Polysome profiling (sucrose gradient): detects changes in initiation AND elongation (both affect polysome size; elongation rate must be measured independently)
- Ribosome profiling (Ingolia): global ribosome-protected mRNA fragments → per-mRNA occupancy and codon-resolution progression; standard for translational control studies
- Ribo-seq = deep sequencing of ribosome footprints, ~30 nt mRNA fragments shielded from nuclease digestion (Ingolia2018)
- Each footprint = one ribosome's position on a transcript, often with single-nt resolution (Ingolia2018)
- Original method: Ingolia et al 2009 Science (yeast); protocol Ingolia et al 2012 Nat Protoc; updated McGlincy+Ingolia 2017
- Pipeline: polysomes → RNase digestion → size-select RPFs → cDNA library → deep sequencing → align to transcriptome → quantify footprint density per CDS (Ingolia2018)
- Drug-free Ribo-seq alternative 5PSeq (Pelechano2015): captures endogenous 5′P mRNA decay intermediates (~12.4% of poly(A) cellular RNA); bypasses CHX artefacts and RNase I footprinting
  - Avoids: CHX-induced 5′ ribosome accumulation; in-vitro RNA digestion biases; continued initiation during sample handling (Lareau2014: up to 50 codons of elongation during no-drug profiling)
  - Can detect CCG/CGA pausing invisible to CHX-Ribo-seq
  - 2-nt offset between 5PSeq reads and RNase-I Ribo-seq reads
  - Conserved across S. cerevisiae, S. pombe → applicable to any eukaryote in principle
  - Can be applied to previously frozen/extracted RNA
  - Caveat: 5′P intermediates contaminate structure-probing datasets (PARS, structure-seq) → recommend 5′P exonuclease pre-treatment
- Ribo-seq captures 80S on ORF → codon-resolution TE = RPF/mRNA (Harnett2022, Chothani2019)

## Ribosome Profiling Fundamentals
- RPF (ribosome-protected fragment) length typically 28-30 nt
- P-site inferred per read → nucleotide-level codon position
- Active translation produces 3-nt periodic P-site signal in the translating frame
- Ribosome disengages at stop → abrupt P-site drop-off after stop codon
- Quality metric: % 3-nt periodicity (per-sample cutoff ≥60% used for body-map QC; 85% overall after pooling)
- Typical RPF length ~30 nt; two dominant populations ~28 nt (unrotated) and ~21 nt (rotated), plus ~16 nt for stalled on broken mRNA (Ingolia2018)
- 3-nt periodicity of 5′ ends along CDSs is the hallmark of ribosome translocation — used to distinguish RPF signal from contaminants (Ingolia2018; Tjeldnes2021)
- Expected RPF length with cycloheximide: ~29 nt for eukaryotic cytosolic ribosomes (Ingolia2012 protocol)
- Select read lengths 27–30 nt (CHX-treated) with >60% periodicity (Chothani2022, Chothani2025)
- Read-length window: 28–30 nt is standard unrotated-80S; 21 nt rotated; 16 nt truncated-mRNA stalls; delta-te should consider retaining multi-length information rather than a single length

## Sample Preparation and Library Construction
- Cycloheximide commonly used in eukaryotic Ribo-seq to immobilize + stabilize ribosomes; shifts peaks of density downstream vs untreated (Ingolia2018)
- Prokaryotic Ribo-seq: RNase does not trim to ribosome edge precisely → harder to localize functional positions (Oh 2011)
- Library biases from ligation etc.: differentially over/underrepresent footprints (Artieri+Fraser 2014a; Bartholomaus 2016; Lecanda 2016; Tunney 2017)
- Dual randomization of oligos to reduce bias (Lecanda 2016)
- Ribosome runoff during lysis — sample-prep challenge flagged as ongoing technical concern (Wang2024)
- In vivo mouse elongation measurement (Gerashchenko2020):
  - Tail-vein dual catheter; harringtonine (0.5 mg / 200 µl @ 2.5 mg/ml) then cycloheximide (20–60 mg/ml, 100 µl) after 15/30/45 s; mouse euthanized 1 min post-CHX
  - Alternative single-injection: retro-orbital (less precise timing)
  - 1 mouse per timepoint; 3–4 per condition; 3 timepoints → ~10–15 mice per organ per elongation-rate estimate
  - Nuclease: 4:1 RNase T1 : RNase S7 (previous Gerashchenko/Gladyshev 2017 selection); time-course lysates use RNase T1 alone
  - Lysis buffer variants differ by organ (muscle adds deoxycholate; universal 100 mM KCl / 5 mM MgCl₂ / 1 mM DTT / 0.1 mg/ml CHX)
  - Sucrose gradient 10–50%, ultracentrifuge 35 k rpm 3 h SW41
  - Footprint band 28 nt cut from 15% polyacrylamide TBE-urea
  - mRNA-seq by standard Trizol + Direct-zol kit; TopHat 2.1.0 against GRCm38.p3 / Annotation Release 105; Cutadapt for footprint reads (cutadapt -u 1 -m 23 -a AGATCGGAAGAGCACACGTCT)
  - Accession: GEO GSE112223; pipelines at https://github.com/germaximus/ElongationRate
  - Elongation-rate estimation: linear model distance ~ time where distance = codon index where smoothed density = 0.5 max, max averaged over positions 1000–1500 nt (excluding first 100 nt)
- Harnett2022 Ribo-seq optimized without cycloheximide pharm-stall to avoid footprint redistribution artifacts; 3-nt periodicity verified

## Selective / Specialized Ribo-seq Variants
- TCP-seq: 40S scanning profile with formaldehyde cross-linking (Archer 2016)
- RCP-seq: dual scanning + 80S profiling (Giess et al 2020, Cell Rep 31:107534)
- Selective 40S footprinting: cap-tethered scanning in human (Bohlen 2020, Mol Cell 79:66)
- Selective Ribo-seq: chaperone-engaged ribosomes (Oh 2011 bacterial; Döring 2017 eukaryotic); SRP-engaged (Chartron 2016); ribosomal-subpopulation-specific (RPL10A, RPL38 substoichiometry; Shi 2017)
- Proximity-specific Ribo-seq: localized biotin ligase marks ribosomes for subcellular origin (ER, mitochondria) (Jan 2014; Williams 2014; Costa 2018)
- TRAP / RiboTag: cell-type-specific ribosome affinity purification; complementary to profiling (Doyle 2008; Heiman 2008; Sanz 2009); Drosophila tissue-specific Ribo-seq (Chen+Dickman 2017); required for mouse-brain cell-type stratification (Wiebe2023 — Nectow2017 TRAP, Sharma2020 RiboTag with AAV-Cre-tagged Rpl)
- Ribosomal-rescue profiling: Dom34/Pelota + Hbs1 loss reveals vacant 3′UTR ribosomes (Guydosh+Green 2014)

## Read Processing Pipelines
- Pre-processing pipeline (Chothani2022 / Chothani2023 review):
  1. Trim sequencing adaptors; discard short/low-quality reads
  2. Remove contaminants: rRNA + tRNA + mtRNA mapping
  3. Map to transcriptome (STAR), keep uniquely-mapped reads
  4. QC: read-length distribution + 3-nt periodicity in annotated CDS
  5. Select read lengths 27–30 nt (CHX-treated) with >60% periodicity
- Typical retention: ~10% of raw reads usable post-contaminant removal; 20–80% uniquely-mapped of remaining (Chothani2023)
- Chothani2019 workflow: adapters via Trimmomatic → RNA clipped to 29 nt → bowtie removal of mtRNA/rRNA/tRNA (RNACentral r5.0) → STAR to hg38 → featureCounts on CDS → Ribotaper for P-sites
- Translatomer (He2024) dataset curation pre-processing:
  - Ribo-seq: Bowtie2 remove rRNA/tRNA (UCSC references) → Bowtie2 --local to hg38 / mm10 → SAMtools sort → bamCoverage --binSize 1 → bigwig; replicates merged at FASTQ level
  - RNA-seq: FASTP v0.23.2 quality trim → Bowtie2 --local → SAMtools → bamCoverage --binSize 1 → bigwig
  - log(x+1) applied to both prior to modelling
  - Input window: 65,536 bp centred on gene mid-point; shorter genes flanked by upstream-TSS / downstream-TES
- Riboformer preprocessing (Shao2024):
  - Excludes first and last 10 codons of each ORF (edge artifacts / 5' ramp heterogeneity)
  - Excludes genes <200 nt
  - Read-depth filter: prokaryotes <0.5 reads/nt mean, eukaryotes <5 reads/nt mean discarded (matches Stein2022/Charneski2013)
  - For replicates, takes mean ribosome occupancy per nt
  - Codon pause score = mean density in the 3-nt codon window / mean density across the ORF; codon-of-interest score is mean over all instances; z-score normalised before visualisation
  - Training uses top 1005 highest-density genes in the E. coli set → 323,688 codon instances (bacterial set)

## P-site / A-site Assignment
- P-shifting = assign 5′ end of RPF to estimated P-site location; length-specific offsets (Tjeldnes2021)
- ORFik P-shifting algorithm (inspired by Shoelaces; Birkeland 2018):
  - For each length, sum 5′ ends across all genes by coordinate relative to TIS
  - Changepoint analysis maximizes difference upstream vs downstream of changepoint
  - Output: per-length offset + heatmaps/log files for verification
  - Users can override suggested shifts manually (Tjeldnes2021)
- VanInsberghe2021 random-forest classifier (MNase-bias correction):
  - Inputs: fragment length, sequence context around 5′ + 3′ cut sites
  - Trained on reads spanning a stop codon (A-site offset from annotated stop as target)
  - Accuracy: 96.5%±0.06% cross-validated; 63.9%±0.07% of predicted A-sites in-frame in CDS
  - 5′ sequence has highest permutation importance; length secondary; 3′ minor
- RPFdb v3.0 stores read-length-specific P-site offsets as downloadable metadata (Wang2024)
- MNase (scRibo-seq) vs RNase I (bulk Ribo-seq) produce different 5′-end sequence biases → P-site assignment must be nuclease-specific

## Periodicity
- ORFik automatic read-length selection (Tjeldnes2021):
  - Sum 5′ ends over first 150 nt of top 10% CDSs (by coverage), per fragment length
  - Require ≥1000 reads per length
  - Discrete Fourier transform: keep lengths whose highest amplitude corresponds to period 3
  - Default: all non-periodic lengths filtered out
- VanInsberghe2021 scRibo-seq: 40.7%±0.07% of 5′ ends in frame 1 (modest periodicity); footprint length broad (not strict 28–30) due to MNase biases
- Frame-1 fraction from ~55–75% (bulk) down to ~40% (scRibo-seq) informs expected in-frame enrichment after P-shifting
- Chothani2019 cardiac fibroblast dataset: 89% P-sites in frame

## Footprint QC / Metrics Catalog
- ORFik QC outputs (`ORFikQC`): meta coverage across transcript regions, inter-sample correlations, % reads mapping to features (mRNA, lincRNA, snoRNA, rRNA, snRNA, other), % CDS/5′UTR/3′UTR within mRNA, per-frame % after P-shifting, alignment counts (Tjeldnes2021 Fig 2c)
- ORFik supports >30 translation features per ORF/region (Tjeldnes2021 Table S1); matrix output ready for ML
- 14 metaplot transformations: sum, mean, median, z-score ((x − mean)/sd over region), position-normalized (x / Σreads), mRNA-seq normalized (x / gene FPKM), etc. (Tjeldnes2021)
- ORFik filters extreme single-position peaks / whole transcripts to avoid bias from contaminants (Tjeldnes2021)
- Non-ribosomal RNA-protein complexes produce footprints distinguishable by length + periodicity (Ji 2016) — exclude
- Contamination filtering: PhiX 174, rRNA, tRNA, snoRNA, snRNA, ncRNA removed before alignment (ORFik)
- QC thresholds (Deutsch2024 manual-inspection criteria for ncORF Ribo-seq support):
  - "Excellent": 4 sequential in-frame Ribo-seq peaks within first 100 nt of ncORF
  - "Sufficient": 3 sequential in-frame peaks within first 100 nt
  - "Insufficient": no clear sequential in-frame reads
- Body-map 3-nt periodicity mean: 85% across all datasets included (Chothani2022 Fig 1D); >60% gate for inclusion
- Translation Support Level (TrSL) analogous to Ensembl Transcript Support Level, with updates every few years pooling new Ribo-seq data with previous build (Chothani2023)

## Codon-Protection and Integration Metrics
- Codon-protection index (Pelechano2015): log₂((f1) / ((f0 + f2)/2)) per gene, genes with ≥50 reads; random-fragmented median = 0; 5PSeq median 0.536; CHX-blocked median 1.228 — use as per-gene continuous feature of co-translational decay
- Ribo-seq × tRNA integration (Davyt2023): A-site occupancy vs tRNA microarray concentration R = 0.52 in CFBE41o⁻; low-tRNA codon → high A-site dwell → slow; high-tRNA → fast

## Human Translation Body-Map (Chothani 2022 Mol Cell 82:2885)
- 187 Ribo-seq samples, 6 primary cell types + 5 human tissues
- Per-sample QC threshold: ≥60% 3-nt periodicity
- Per-cell-type QC threshold: ≥50M inferred P-site reads
- Pooled totals: 1.3 billion inferred P-sites; 85% overall 3-nt periodicity
- Per-tissue breakdown (samples / P-sites / periodicity): Brain 8 / 87,012,832 / 84%; ESC 6 / 62,871,344 / 90%; Fat 6 / 80,443,194 / 86%; Fibroblast 52 / 317,762,905 / 82%; Heart 80 / 416,978,194 / 88%; Hepatocytes 5 / 145,405,984 / 85%; HA_EC 6 / 19,964,429 / 75%; HCAEC 5 / 94,190,525 / 81%; HUVEC 3 / 12,363,634 / 75%; Kidney 4 / 4,494,474 / 71%; Skeletal muscle 1 / 328,464 / 85%; VSMC 11 / 59,758,852 / 84%
- Distributed as pooled P-site coverage bedGraph (strand-specific)
- Extensible: additional datasets can be merged
- Body-map assembly (Chothani2022):
  - Public datasets screened: 102 human Ribo-seq on RPFdb; only 10 on primary material; 3/10 passed >60% CDS periodicity
  - Added: in-house ESC, atrial fibroblasts, HCAEC, hepatocytes, VSMC, HUVEC, brain (thalamus), visceral fat, subcutaneous fat
  - Reused public: Gonzalez2014 brain (tumor context), Chothani2019 atrial fibroblasts, van-Heesch2019 heart, Wein2014 skeletal muscle, Loayza-Puch2016 kidney
  - Raw reads: 16.7B Ribo-seq; after rRNA/tRNA/mtRNA removal: 4.1B; uniquely-mapped: 1.9B; P-sites: 1.3B
  - 13 datasets / 11 cell-type-tissue groupings after merging (AEC+HCAEC, public+inhouse brain)
- v45 body-map extension (Chothani2025):
  - Pooled dataset: 226 Ribo-seq samples across 9 studies; P-site counts >1B after merging
  - 167 Ribo-seq samples in Chothani2022 expanded body-map cover 6 primary cell types (atrial fibroblasts, coronary artery endothelial cells, umbilical vein endothelial cells, hepatocytes, VSMCs, ESCs) + 5 tissues (brain, adipose, heart, skeletal muscle, kidney) → 7,767 ncORFs
  - Sandmann2023: 221 short ncORFs (<16 codons) added from separate study

## Harnett2022 and Chothani2019 Datasets
- Harnett2022 dataset: mouse neocortex E12.5, E14, E15.5, E17, P0 — paired RNA-seq + Ribo-seq + tRNA qPCR array (151 isodecoders) + MS + IUE perturbation; cortexomics public resource (https://shiny.mdc-berlin.de/cortexomics); 22,373 genes measured; 12,228 transcripts passed 32-footprint threshold
- Chothani2019 cardiac fibroblast dataset: primary atrial fibroblasts from 4 CABG patients, TGFβ1 5 ng/mL at 0/45min/2h/6h/24h; paired Ribo-seq + RNA-seq; ~51M RNA + ~12M RPF mapped reads per sample; 89% P-sites in frame; GEO GSE131112/GSE123018/GSE131111; web portal http://ribo.ddnetbio.com
- Chothani2019 disease dataset: 30 DCM left-ventricle Ribo-seq + 108 control + 97 DCM RNA-seq (Royal Brompton/Harefield biobank, ethics 09/H0504/104)
- Disease-patient-level correlation analysis (Chothani2019): Spearman RBP-RPF vs target-TE across 30-patient cohort + permutation (n=10,000) → 14 significant hubs at FDR<5%

## RPFdb Repository (Wang2024)
- URL: http://www.rpfdb.org or http://sysbio.gzzoc.com/rpfdb/ (alt: sysbio.sysu.edu.cn/rpfdb/)
- Data content v3.0: 5018 Ribo-seq datasets + 2343 matched RNA-seq datasets from 496 studies across 34 species
- Version history:
  - v1.0 (2016): 8 species, 82 studies, 777 samples, Ribo-seq only
  - v2.0 (2019): 29 species, 293 studies, 2884 samples, Ribo-seq only, added ORF catalog
  - v3.0 (2024): 34 species, 496 studies, 5018 Ribo-seq + 2343 RNA-seq, adds TE, pausing score, consensus Ribo-seq ORF set, coverage tracks (bigWig)
- Unified pipeline across all studies (ensures comparability)
- Content:
  - Gene translation (RPKM, RawCount)
  - Gene transcription (RawCount)
  - Translation efficiency (TE) = footprint-RPKM / mRNA-RPKM per gene CDS (Ingolia 2009 definition)
  - Pausing score per triplet amino acid (tri-AA) via RiboMiner (Li et al 2020, BMC Bioinform 21:340): sum of normalized ribosome densities on each tri-AA motif
  - ORF catalog: actively translated ORFs (RibORF v2.0)
  - Consensus Ribo-seq ORF set per species (Mudge 2022 standardization)
  - Ribo-seq + RNA-seq coverage tracks as bigWig
  - Read-length-specific P-site offsets downloadable
- QC: sequencing QC report + post-mapping QC report
- Pages: Study browse, Sample browse, ORF catalog, Quantification (Ribosome occupancy / Translation efficiency / Ribosome pausing), Download, Statistics, Resource, Citation, Help
- Resource page lists Ribo-seq variants (bulk / single-cell / spatial) + Ribo-seq analysis tools

## RiboNN Data Compendium
- 3,819 ribo-seq datasets from GEO: 1,282 human + 995 mouse initially with matched RNA-seq
- QC filters: (1) ≥70% of RPFs mapped to CDS; (2) transcripts globally ≥0.1× mean coverage
- Retained: 1,076 human + 835 mouse samples
- Additional filters: winsorization for PCR bias; CPM >1 in >70% samples; removed non-polyA transcripts; RPF 5' ends restricted to after first 10 nt and before last 35 nt of CDS (to avoid elongation-inhibitor start/stop artifacts)
- Final TE matrices (averaged within cell type): human 10,348 genes × 78 cell types; mouse 10,870 genes × 68 cell types (>140 cell types total)
- Diverse cell types: HEK293T, HeLa, K562, HepG2, MCF7, iPSC-dopamine neurons, primary macrophages, T cells, HSPCs, tissues (brain, muscle, kidney, liver), tumor lines, mESCs
- Most cell-type pairs highly Spearman-correlated; low-quality outliers driven by low median coverage / high missingness

## TE Label Construction (RiboNN Standard)
- Per-transcript (NOT per-codon) TE scalar per cell type
- Compositional regression approach: CDS read counts from both ribo-seq and RNA-seq normalized by centered log-ratio (CLR); TE = residual of compositional linear regression per transcript per sample
- Overcomes biases of log-ratio TE; winsorization for PCR
- NA if either RNA-seq or ribo-seq count = 0 across all samples in a cell line; averaged across samples within cell type
- Validation vs orthogonal readouts: mean TE vs polysome ribosome load r=0.42, rho=0.40; vs Eraslan PTR r=0.52, rho=0.51; mouse mean TE vs 3T3 ribo load r=0.61
- Discordant external reference: ref 32 PTR r=-0.36 (flagged as outlier)
- TE = Ribo-seq-RPKM / RNA-seq-RPKM on CDS (Ingolia 2009 canonical formula; adopted by RPFdb v3.0)
- CDS for counting expanded ±25 nt around start/stop in scRibo-seq (VanInsberghe2021)

## deltaTE Method for Differential TE Detection
- deltaTE (Chothani 2019 Curr Protoc Mol Biol 129:e108): interaction term in DESeq2 GLM; β3 = log2(TE_cond2/TE_cond1); design ~ Condition + SeqType + Condition:SeqType
- Input: raw count matrices for Ribo-seq and RNA-seq (combined via cbind); DESeq2 estimates size factors and dispersions on combined matrix
- FDR < 0.05 recommended; classifies genes into forwarded, exclusive, intensified, buffered categories
- Three separate DESeq2 runs: (1) combined interaction model for ΔTE; (2) RNA-only for DTGs; (3) Ribo-only for ΔRPF — classification uses padj from all three
- Implementation: R scripts (DTEG.R) wrapping DESeq2; GitHub https://github.com/SGDDNB/translational_regulation.git
- Full details in Section 11

## Comparison of Differential TE Tools
- deltaTE: full DESeq2 GLM with interaction term; handles batch effects, complex designs, covariates; classifies all regulatory layers; ~5 min runtime
- Xtail (Xiao 2016): variance-aware; no complex designs/batch correction; ~120 min
- RiboDiff (Zhong 2017): variance-aware; no complex designs; ~60 min; competitive only without batch effects
- Riborex (Li 2017): variance-aware; complex design + covariates; ~5 min; equivalent to ΔTE without batch effects
- Anota2Seq (Oertlin 2019): variance-aware; complex design + covariates; partial classification (separate exclusive/buffered functions); ~20 min
- Ratio method (ΔRPF/ΔRNA + |z-score|>1.5): high false-positive rate
- Overlap method (sig in RPF xor RNA): fails on high-variance/low-count genes; high FP rate
- Benchmarking: ΔTE outperforms all across 3 simulations (Oertlin-derived, Xiao-derived, Polyester batch-effect); ROC/AUC in web resource

## ORFik Package (Tjeldnes2021)
- R/Bioconductor package: http://bioconductor.org/packages/ORFik; R ≥3.6, Bioconductor ≥3.10; MIT licensed
- Extends GenomicRanges + GenomicFeatures: >50 new functions for spliced-range coordinates; faster transcript↔genome conversion
- Custom file format `.ofst` using Facebook zstd compression; optional duplicate collapsing for near-instant loading (benchmarked in Table S5)
- 7 API components: Web Data Download, Read Aligner, Persistent Data (ORFik.experiment class), QC, TranscriptRanges, Discovery, Visualization
- Data download: SRA, ENA, DRA via wrapper to `biomartr` (Drost+Paszkowski 2017); download annotation (FASTA + GTF)
- Read preprocessing: adapter trimming via fastp (Chen 2018); presets for TruSeq, small-RNA-seq, Nextera; contaminant removal (PhiX 174, rRNA, tRNA, ncRNAs); alignment via STAR (Dobin 2013)
- ORFik.experiment object: no local file paths → shareable reproducible scripts
- Supports ribo-seq, RNA-seq, CAGE, TCP-seq, RCP-seq
- Differential-expression integrations: DESeq2, edgeR, anota2seq, Riborex; deltaTE algorithm implemented within ORFik (Chothani 2019; Wald test for significance)
- DeltaTE classification output (used in Fig 3b): Translational regulation (mRNA static, translation changes — orange); Buffering (mRNA + ribo-seq regulated opposite — purple); mRNA abundance regulation (concordant — green); non-significant black. p<0.05
- Comparable tools (Tjeldnes2021 Table S2): RiboToolkit, riboWaltz, PROTEOFORMER 2.0, RiboVIEW, RiboTools, RiboFlow/RiboR/RiboPy, systemPipeR, RiboStreamR, RiboGalaxy, Ribo-seQC, Plastid, RiboProfiling

## ORF Callers and Start-Site Mapping
- Start-site mapping protocols referenced:
  - Harringtonine (Ingolia 2011): inhibits initiation
  - Lactimidomycin (Lee 2012): TI-site enrichment
  - Lactimidomycin + puromycin: dual-drug TI-seq (Gao 2015, Fritsch 2012)
  - TCP-seq (translation-complex profiling): 40S-subunit decreasing point
- TI-seq tools: ORF-Rater (Fields 2015), TISCA (Ichihara 2021), Ribo-TISH (Zhang 2017)
- Absence of TI-drug bias in v45 catalog: none of the 9 included studies used homoharringtonine/lactimidomycin bias, so 5′-UTR uORF enrichment is biological, not stall artifact (Chothani2025)

## Single-cell Ribo-seq (scRibo-seq — VanInsberghe2021)
- One-pot reaction integrating: FACS into lysis buffer (with CHX) → MNase digestion → small-RNA library (end repair, 5′ + 3′ adapter ligation with UMIs, cDNA synthesis, indexing PCR) → size-select ~35 nt inserts
- Key reagent tweaks: MNase 10,500 U/µl (50 nl added); lysis buffer contains 0.11 mg/ml cycloheximide, 2.2 U/µl RNaseIN, Triton X-100, Tris-MgCl2-CaCl2-NaCl; Proteinase-K + EGTA + GuSCN stop mix; T4 RNA Ligase 2 Truncated KQ for 3′, T4 RNA Ligase 1 for 5′; Maxima H Minus RT
- 10-base UMI prepended to cell barcode (i5 index 10 cycles; i7 plate index 6 cycles; read1 75 cycles) on Illumina NextSeq 500 v2.5
- Sensitivity: 3,348 ± 15 genes per cell, 10,451 ± 85 unique reads per cell (mean ± s.e.m.) across HEK293T + RPE-1 validation
- Size-selected band: 175–185 bp gel region (corresponds to ~30–40 nt insert after adapters)
- PCR: 10 cycles indexing (98°C/15s, 65°C/30s, 72°C/30s; final 72°C 5 min)
- Footprint features (scRibo-seq vs bulk Ribo-seq):
  - 5′ ends sharply rise ~15 nt upstream of start; fall ~18 nt upstream of stop
  - Density peaks over start + stop (initiation/termination phases)
  - 5′ periodicity: 40.7% in frame 1 (vs bulk 55.4–75.4%; Martinez 2020, Tanenbaum 2015, Ingolia 2012)
  - Strong MNase bias: 5′ cut prefers A or U at preceding position → incomplete digestion, sequence-dependent 5′-to-A-site relation
- Counting rules (scRibo-seq): only reads aligning to CDS expanded by ±25 nt around start/stop; trimmed length 30–45 nt; trimmed length = mapped length
- Alignment: STARSolo with masked tRNA genes/pseudogenes (tRNAscan-SE 2.0.7); mature tRNAs as artificial chromosomes; rRNAs from NCBI RefSeq
- STAR params of note: `--outFilterMultimapNmax 1`, `--outFilterMismatchNmax 5`, `--alignIntronMax 1000000`, `--sjdbOverhang 50`
- UMI dedup: umi_tools `--spliced-is-unique --per-cell --read-length`
- Canonical transcript set from APPRIS, longer isoform if multiple primary
- QC filter cells on: min unique reads on protein-coding transcripts + min fraction of those on CDS (adjusted per plate/sample)
- Cell-cycle dataset: 3,276 RPE-1 hTERT-FUCCI cells: 2,261 interphase + 291 contact-inhibition G0 + 724 mitotic shake-off
- Amino-acid starvation dataset: HEK293T, 3 h + 6 h arginine or leucine withdrawal in SILAC DMEM base + dialysed FBS; compared to rich (105 mg/L leu, 84 mg/L arg, 146 mg/L lys)
- Primary rare cells: 350 mouse Neurog3-Chrono intestinal EEC cells (<1% of gut epithelium); identified 8 subpop clusters plus minority pausing populations
- Doublet filter: forward + side scatter from index sort data
- Single-cell Ribo-seq + scRNA-seq could resolve the "bulk mixed cell-type" limitation; single-cell proteomics depth still limiting (Harnett2022 discussion)

## Downsampling / Depth Requirements (Chothani2023 Fig 6)
- Single sample ~20–30M raw reads → ~5–10M uniquely-mapped after QC → barely 1 read per codon across 12M codons of known proteins
- Per Michel2012: 84% codons covered for top-10 expressed genes, only 36% for top-1000 using a single sample
- Individual-sample SEHBP validated uORF: only ~20% codons covered; false-positive smORF example: ~33% covered → neither distinguishable from artifacts in single samples
- After pooling to 1.3B P-sites: ~80% codon coverage globally; SEHBP gains clear periodicity, false-positive smORF remains dark → pooled data essential for false-discovery control
- Detection of known ORFs at 70%-codons-in-frame threshold: ~3% (431 ORFs) at 6M P-sites; ≥50% at 1.3B P-sites (Chothani2023 Fig 6C)
- Detection of smORFs at 70% threshold: ~1% (103) at 6M P-sites; increases monotonically to 7,767 at 1.3B

## Databases, Atlases, and Visualization Tools
- Alternative pooled Ribo-seq resources: RiboSeq.Org, RPFdb, TranslatomeDB
- RPFdb (Wang 2024 NAR): curated Ribo-seq repository
- GWIPS-viz (Michel / Baranov lab): web browser for Ribo-seq with aggregate Elongating-Ribosomes (A-site) and Initiating-Ribosomes (P-site) tracks — used extensively in Deutsch2024 for ncORF manual Ribo-seq inspection
- Trips-Viz (Kiniry 2021): aggregate-data smORF ranking with features (in-frame codon %, stop-codon drop-in Ribo-seq density)
- sORFs.org (Olexiouk / Menschaert): Ribo-seq smORF repository with own pipeline
- SmProt v2 (Li 2021): 96-sample unified reprocessing with RiboTISH
- https://smorfs.ddnetbio.com: interactive browser for Chothani2022 body-map atlas and "Is it a smORF?" tool
- GENCODE v45 GencodeGenes /pages/riboseq_orfs/: Chothani2025 Primary + Comprehensive sets
- PeptideAtlas https://peptideatlas.org/builds/human/#ncORFs: Deutsch2024 ncORF peptide evidence portal
- Related databases referenced (RPFdb): Trips-Viz, GWIPS-viz, TranslatomeDB, Ribo-uORF, uORFdb, riboCIRC, sORFs.org
- Public resources:
  - GEO GSE63120 (Pelechano2015)
  - GEO GSE112223 (Gerashchenko2020)
  - mouse ES SLAM-seq (Herzog2017)
  - PAL-seq (Subtelny2014) 293T poly(A) lengths
  - TAIL-seq (Chang2014) HeLa poly(A) lengths
  - HEG-DB highly expressed gene database
- GEO accessions used in VanInsberghe2021 benchmarks: GSE162060 (scRibo-seq data), GSE37744, GSE125218, GSE113751, GSE67902 (bulk Ribo-seq comparisons)
- GENCODE human release 34 (GRCh38.p13) and mouse release 24 (GRCm38.p6) reference genomes used by VanInsberghe2021

## Model/Method Training Datasets
- Datasets used by Riboformer (all GEO):
  - GSE119104 — Mohammad/Buskirk E. coli Cm-lysis vs high-Mg buffer (Buffer-bias reference for bacterial training)
  - GSE77617 — Burkhardt et al., second E. coli lab, rare-codon CUA/CUG overexpression test
  - GSE152664 — Espah Borujeni/Voigt 3-input genetic circuit NOT/NOR in E. coli (8 induction states)
  - GSE152850 — Stein2022 yeast + C. elegans ageing Ribo-seq
  - GSE139036 — yeast monosome + disome profiling (training for disome prediction)
  - GSE149973 — Finkel SARS-CoV-2 infection Ribo-seq
  - GSE115162 — Wu et al., yeast CHX vs CHX+tigecycline (short 21-nt vs long 28-nt footprints)
- Protocol-bias learning (Shao2024): rapid-filter + Cm-lysis buffer introduces sequence-specific pauses at Ser, Gly codons; high-Mg flash-freeze protocol removes these and is used as the "unbiased" target; Cm→Mg conversion achieved with r=0.91 (Pearson) codon-level prediction
- Riboformer also trained to convert CHX-only → CHX+tigecycline footprint distributions (short vs long FP classes) — shows method generalises beyond buffer bias (Supp Table 5)
- Translatomer (He2024): 40 paired Ribo-seq + RNA-seq datasets from GEO (37 human + 3 mouse); 33 used for training
- Held-out strategy: Translatomer uses chromosome 15 as test, chromosome 10 as validation, remaining autosomes as train; benchmarks (vs iXnos/RiboMIMO) use 11-fold CV by chromosome hold-out
- Tissue TE cluster (Gerashchenko2020): liver ↔ kidney most similar (Spearman ρ = 0.887); GSEA high-TE enriched for TCA/OXPHOS/FA metabolism/glycolysis; low-TE enriched for mTOR/MAP kinase/insulin/ribosome(GO)

## scRNA-seq Cell-Type / Developmental Stratification (Gim2025) — Adjacent Methodology
- Not Ribo-seq data but provides cell-type & temporal stratification framework Δ-TE label design can borrow
- 37 donors, GW 8–26, 6 independent scRNA-seq studies, 213,659 cells integrated with 2,000 anchor genes
- 40 clusters → 12 annotated cell types (NSC subtypes vRG/oRG/tRG, IPC, Imm.GExN, M.GExN, unspecific neuron, GABA-IN, astrocyte, OPC, microglia, endothelial)
- Integration QC: iLISI 2.004 (batch mixing; target high), cLISI 1.273 (cell-type purity; target ~1)
- Developmental windows: late first trimester (GW 8–12), early second trimester (GW 13–19), late second trimester (GW 20–26) → applicable to Δ-TE temporal label design for embryonic/fetal samples
- 953 matrisome genes detected across 12 cell types; microglia-specific (SPP1), astrocyte-specific (COL4A6, PRELP), endothelial-specific basement-membrane genes
- Temporal dynamics: NSC (TNC↑, LGALS3↑, TIMP3↑, FBLN1↓), endothelial 85% temporally-increasing, OPC 80.6% temporally-increasing
- LGALS3+HOPX-high cells as oRG subtype (44% of LGALS3+HOPX-high annotated as oRG); 71.1±4.2% of HOPX+ cells co-express GAL3 in fetal cortex by IF
- Takeaway for Δ-TE: meta-analysis of multiple small primary datasets with LISI-scored integration is validated — parallels pooled-Ribo-seq approach recommended by Chothani2022/2023

## Key Quantitative Anchors
- ~5 aa/sec elongation (eukaryotic average)
- ~1 initiation event per 5 sec on strongly translated mRNAs
- ~5 codons / ~1 sec minimum ribosome spacing at start codon (initiation throughput ceiling)
- 4 high-energy phosphates per aa incorporated
- Ribosome: 40S + 60S, 4 rRNAs, >80 ribosomal proteins
- Stop codons: UAA, UGA, UAG

## Methodological Caveats
- Ribosome profiling overestimates uORF TEs especially for near-cognate uORFs under stress
- Low-periodicity data degrades signal-to-noise across all downstream analyses
- P-site assignment depends on RPF length; elongation-inhibitor start/stop artifacts at CDS ends must be trimmed
- In vivo native mRNA structure (especially protein-bound 5'UTR) largely unknown — limits interpretation of footprint patterns
- Cycloheximide pre-treatment distorts peak positions (downstream shift) but not overall CDS density (Ingolia2011, Gerashchenko+Gladyshev 2014) — ok for TE quantification, problematic for positional features
- scRibo-seq periodicity (40% in-frame) substantially lower than bulk (55–75%); label construction from scRibo-seq will have noisier positional signal
- Library-construction bias under/overrepresents certain footprints (Artieri+Fraser 2014a; Tunney 2017) — consider batch correction
- Prokaryotic Ribo-seq: nucleases do not trim to ribosome edge → positional features unreliable; delta-te should exclude or special-case
- Translation inhibitor artifacts (Gerashchenko+Gladyshev 2014; Hussmann 2015): drug identity is an important covariate for label construction
- VanInsberghe2021 found 63.9% of predicted A-sites in-frame — meaningful signal but imposes irreducible per-read uncertainty for single-cell labels
- Riboformer's pause-score normalisation (z-score per codon, across-gene aggregation) assumes steady-state; may over-smooth context-dependent TE at low read-depth genes; Translatomer operates on raw log(x+1) bin counts — two incompatible conventions
- Translatomer uses genome (DNA) coordinates and a fixed 65,536-bp window, not transcript-level mRNA; UTR inclusion is incidental (via genomic interval); introns are in the input but predicted Ribo-seq ~0 there (model learns mask); delta-te likely needs mRNA/transcript-level input
- Ellison2025 caveat: uses TCGA RNA-seq only (no Ribo-seq); relies on Chothani2022 smORF Atlas as fixed nuORF reference; does not add new Ribo-seq data — relevant as consumer of existing atlas, not methodology
