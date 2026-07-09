This section covers the deltaTE method for detecting translationally regulated genes. Part 11 of 11.

## deltaTE — Core Method
- deltaTE (ΔTE): detects differentially translated genes (DTEGs) via interaction term in DESeq2 GLM; interaction coefficient = log2 fold-change in TE between conditions
- TE = RPF counts / mRNA counts per gene; DTEG = gene whose TE change is statistically significant (FDR < 0.05)
- Published: Chothani, Adami, Ouyang, Viswanathan, Hubner, Cook, Schafer, Rackham (2019) Curr Protoc Mol Biol 129:e108; doi:10.1002/cpmb.108
- GitHub: https://github.com/SGDDNB/translational_regulation.git
- Implementation: R scripts (DTEG.R) wrapping DESeq2; not a standalone package
- Integrative Ribo-seq + RNA-seq method for detecting translationally regulated genes; referenced by both Tjeldnes2021 (implemented in ORFik) and RPFdb v3.0 workflow concepts (Chothani2019)
- ORFik implementation: Wald test for statistical significance between conditions (Tjeldnes2021)
- Input requirement: paired Ribo-seq + RNA-seq count tables per condition (ORFik `countTable` function can output raw counts + optional FPKM normalization + replicate collapsing) (Tjeldnes2021)

## Statistical Model — Interaction Term GLM
- DESeq2 design: ~ Condition + SeqType + Condition:SeqType
- SeqType: RIBO vs RNA (reference level MUST be RNA); Condition: treatment vs control
- GLM: log(count) = β0 + β1·c + β2·s + β3·c·s
- β1 = transcriptional change (ΔRNA); β1 + β3 = RPF change; β3 = ΔTE = log2(TE_cond2/TE_cond1)
- Proof: β3 = ΔRPF − ΔRNA = log2(RPF_c2/RPF_c1) − log2(RNA_c2/RNA_c1) = log2(TE_c2/TE_c1)
- Batch covariates: ~ Batch + Condition + SeqType + Condition:SeqType
- Wald test for pairwise; likelihood ratio test for time-series
- Extensible to edgeR or other GLM-based DE frameworks
- ΔTE = log-fold change in TE between conditions, computed via DESeq2 interaction term (~ Batch + Condition + SeqType + Condition:SeqType); Wald test per time point + LRT across time; reports ΔTE, ΔRPF, ΔRNA with adjusted p-values (Chothani2019 canonical implementation, cited later as `ΔTE`)

## Normalization Approach
- Raw (unnormalized, non-batch-corrected) count matrices required as input
- Combined matrix: cbind(ribo_counts, rna_counts) fed to single DESeq2 object
- DESeq2 estimates size factors and dispersions internally on the combined matrix
- Pre-normalized counts must NOT be used (would break variance modeling)
- lfcShrink applied only to separate RNA-only and Ribo-only DESeq2 runs for classification step

## Regulatory Classification Taxonomy
- Forwarded: ΔRPF sig, ΔRNA sig, ΔTE n.s.; transcription drives RPF change; DTG only
- Exclusive: ΔRPF sig, ΔRNA n.s., ΔTE sig; purely translational regulation; DTEG only
- Intensified: ΔRPF sig, ΔRNA sig, ΔTE sig; TE change same direction as RNA change; DTG+DTEG
- Buffered: ΔRPF sig, ΔRNA sig, ΔTE sig; TE change opposes RNA change; DTG+DTEG
- Buffered (special case): ΔRPF n.s., ΔRNA sig, ΔTE sig; TE completely cancels RNA → no net RPF change
- Direction test: sign(ΔTE_LFC) × sign(ΔRNA_LFC) > 0 → intensified; < 0 → buffered
- Undetermined: (1) RPF n.s. + RNA sig + TE n.s.; (2) RPF sig + RNA n.s. + TE n.s.; (3) RPF n.s. + RNA n.s. + TE sig — cannot be grouped
- Regulatory-class classification from ΔRNA/ΔRPF/ΔTE combinations with adjusted-p < 0.05: Forwarded / Exclusive / Buffered-up / Buffered-down / Intensified-up / Intensified-down / Translated-only / mRNA-only (Chothani2019 Table IV)
- ORFik 4-outcome-class simplification (Tjeldnes2021 Fig 3b):
  1. Translational regulation: mRNA static, translation (Ribo-seq) changes
  2. Buffering: mRNA + Ribo-seq in opposite directions
  3. mRNA abundance regulation: concordant significant mRNA + Ribo-seq change
  4. Non-significant
- Significance threshold p<0.05 (Tjeldnes2021)

## Classification Requires Three DESeq2 Runs
- (1) Combined interaction model → ΔTE (β3) and FDR
- (2) RNA-only model (~ Condition) → ΔRNA and FDR for DTGs
- (3) Ribo-only model (~ Condition) → ΔRPF and FDR
- Classification logic combines padj from all three; FDR < 0.05 recommended (0.01 also valid)
- Optional absolute LFC threshold for high effect sizes

## Comparison to Other Methods
- Xtail (Xiao 2016 Nat Commun 7:11194): variance-aware; no complex designs/batch correction; ~120 min runtime
- RiboDiff (Zhong 2017 Bioinformatics 33:139): variance-aware; partially established frameworks; no complex designs; ~60 min; comparable to ΔTE only without batch effects
- Riborex (Li 2017 Bioinformatics 33:1735): variance-aware; allows complex design + covariates; classifies layers; ~5 min; equivalent to ΔTE without batch effects
- Anota2Seq (Oertlin 2019 NAR 47:e70): variance-aware; complex design + covariates; partial classification; ~20 min; separate functions for exclusive/buffered
- Ratio method (Xu 2017): ΔRPF/ΔRNA ratio with |z-score| > 1.5; high false-positive rate
- Overlap method (Schafer 2015): calls genes significant in RPF xor RNA; fails on high-variance/low-count genes
- ΔTE advantages: full DESeq2 integration, batch-effect handling, complete regulatory taxonomy, ~5 min runtime
- Compatible alternatives to deltaTE within ORFik: DESeq2, anota2seq, Riborex (Li 2017), edgeR (Tjeldnes2021)
- Harnett2022 uses empirical-Bayes moderated t-test on TE at ≥1.25 FC, p<0.05 threshold; deconvolves MS variance into RNA-seq vs Ribo-seq explained fraction → Ribo-seq explains more protein variance especially for changing-TE genes
- RiboDiPA (linear positional model) used on P-site counts around start/stop codon for 4-codon-bin level ribosome-occupancy position changes — not whole-gene TE (Harnett2022)
- Riboformer TE definition (Shao2024 Methods): TE = mean ribosome density / RNA-seq FPKM per gene, both averaged over gene length — classic simple ratio; compatible with ΔTE framing but not identical (ΔTE uses interaction term in DESeq2 with condition × assay)
- Translatomer does not define TE explicitly — predicts raw Ribo-seq coverage bin values conditioned on RNA-seq bin values; functionally equivalent to implicit "TE track" up to log-space normalisation
- Riboformer per-codon pause-score z-scoring is per-codon identity across all instances, not per-gene — codon-level (not gene-level) normalisation; not DeltaTE-compatible; potential source of confusion when combining models

## Alternative TE Definitions (Ratio vs Interaction-Term)
- RPFdb v3.0 TE definition (for database reporting) is the simpler ratio: footprint-RPKM / mRNA-RPKM per gene CDS — not the deltaTE condition-contrast framework (Wang2024)
- Delta-te project must explicitly choose which TE definition to supervise against (ratio vs interaction-term log-fold-change) and document this choice
- Ground-truth labels from deltaTE are condition-contrast-based (ΔTE), whereas nucleotide-level embedding targets absolute TE — related but not identical supervision signals

## Patient-Level / Cohort-Level ΔTE Extension
- Patient-level ΔTE extension: Spearman(RBP-RPF, target-TE) across n=30 Ribo-seq cohort + permutation (10,000) + BH correction → identifies in-disease translational regulatory hubs (Chothani2019)

## Benchmarking
- Three simulations: (1) Oertlin-derived; (2) Xiao-derived; (3) Polyester-generated with batch effects
- ΔTE outperforms all methods across all simulations at typical FDR thresholds
- RiboDiff competitive only on batch-free Oertlin data; inferior with batch effects
- Riborex equivalent to ΔTE without batch (omitted from those panels)
- ROC/AUC in associated web resource
- Real data: cardiac fibroblasts (Chothani 2019 Circulation 140:937), 4 patients × 2 conditions (TGFB1); patient batch effect ~25% variance; results consistent with benchmark findings

## Data Processing Pipeline
- Adaptor trimming: Trimmomatic (MINLEN=20)
- Contaminant removal: Bowtie2 vs rRNA/tRNA/mtRNA
- Alignment: STAR EndToEnd (no soft clipping for ~29 bp RPFs); max 2 mismatches
- Counting: featureCounts over CDS (-t CDS -g gene_id -s 1)
- QC: FastQC, MultiQC, Ribo-TISH (periodicity + read-length)
- Sequencing: ≥20M reads/sample; SE 50 bp sufficient; RPF ~29 bp expected

## Experimental Design
- ≥3 biological replicates per condition; matched Ribo-seq + RNA-seq
- Avoid confounded batches; randomize across lanes
- PCA for batch detection; include batch covariates in model
- Confounded batch → non-full-rank design → correction impossible

## Limitations and Caveats for Using ΔTE as Ground Truth
- Cannot correct fully confounded batch effects
- Three undetermined significance combinations unclassifiable
- Raw counts mandatory; pre-normalization breaks the model
- SeqType reference must be RNA (user error risk)
- RPF alignment needs parameter adjustment (no soft clipping, ≤2 mismatches)
- rRNA contamination reduces effective depth
- deltaTE classification depends on p-value threshold + fold-change cutoffs; marginal genes can flip categories across normalization schemes
- Batch effects between Ribo-seq + RNA-seq libraries not explicitly modeled in basic deltaTE — consider anota2seq for buffered-class detection with proper variance modeling
- TE ratio normalization assumes comparable RNA-seq quantification method across samples — RPFdb uses unified pipeline, but external dataset integration needs harmonization
- Ribo-seq measures density not rate → high density may = stalling (as in synaptic-activity-poised polysomes) rather than active translation (Harnett2022 discussion)
- Protein half-lives differ → MS-ΔTE divergence (MSdev category, 13% in modeling) reflects post-translational regulation confounding pure TE prediction (Harnett2022)
- tRNA charging not measured in most qPCR protocols → tRNA-availability features incomplete
- Bulk tissue mixes cell types → ΔTE across bulk DCM vs bulk control may be confounded by shifts in fibroblast/cardiomyocyte cell-fraction (Chothani2019 limitation shared with tissue-level studies)

## Downstream Recommendations
- GSEA/GO enrichment per regulatory class
- Hierarchical clustering of LFCs for regulatory subgroups
- Scatter plot ΔRNA vs ΔRPF with class coloring; per-gene line plots
