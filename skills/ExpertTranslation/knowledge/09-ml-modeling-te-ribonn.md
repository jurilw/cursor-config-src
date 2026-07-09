This section covers ML modeling of TE — RiboNN architecture, training, evaluation, interpretability, and baselines. Part 9 of 10.

## Paper Identity
- RiboNN: Zheng, Persyn, Wang et al., Nat Biotechnol 2025, doi:10.1038/s41587-025-02712-x
- Sanofi mRNA CoE + Cenik lab UT Austin; corresponding Can Cenik, Vikram Agarwal
- Goal: predict cell-type-specific TE of endogenous human/mouse mRNAs from full-length mRNA sequence
- Code: github.com/Sanofi-Public/RiboNN (deep); github.com/CenikLab/TE_classic_ML (classical); Zenodo 15360345 / 15360966

## Classical ML Baseline (LGBM)
- LightGBM v3.2.1, 10-fold CV, default hyperparams with 'gain' importance; also tested lasso, elastic net, random forest (scikit-learn v1.0.2) — LGBM best
- Feature sets tested: lengths (5'UTR/CDS/3'UTR/total, log10); nt frequencies per region; codon frequencies; amino acid frequencies; k-mer freq k=2-6 per region; wobble-position nt freq; Kozak -3/-2/-1/+4/+5 one-hot; 20 yeast dicodons; secondary structure via seqfold v0.7.17 at 37C (minDeltaG, hairpins, loops, bifurcations, bulges, max stem/loop lengths, first stem position); biochemical (CLIP/eCLIP/PAR-CLIP/RIP-seq peaks, half-life, microRNA targets, RBP binding) from Saluki work
- Useful feature sets (iterative selection, paired t-test Bonferroni): (1) lengths, (2) UTR nt freq, (3) codon freq, (4) amino acid freq, (5) 5'UTR 3-mer freq
- Structure features NOT useful (contradicts prior claims); biochemical not selected
- Mean TE performance (10-fold CV): human r2=0.61, r=0.78, rho=0.78; mouse r2=0.55, r=0.74, rho=0.75
- Top features: negative — total mRNA length, CDS length, 5'UTR AUG, 5'UTR GGC (uORFs), codons AGG (Arg), AGC (Ser); positive — codons AAG (Lys), GAU (Asp)
- Human vs mouse feature-importance correlation r=0.95
- Beats prior 5'UTR-only models: Optimus (Sample 2019) r2=0.12 on HEK293T / 0.10 mean (4-6× worse); FramePool (Karollus 2021) r2=0.18/0.17 (2-4× worse)

## RiboNN Architecture
- Multitask deep 1D CNN; PyTorch; 250,382 trainable parameters (compact)
- Input: one-hot encoded mRNA, max length 13,318 nt; 5 channels = 4 nt (N=[0,0,0,0]) + 1 binary channel marking first nucleotide of each codon (frame-1 label)
- Sequences aligned at START CODON (fixed position) with N-padding at both 5' and 3' ends; max 5'UTR = 1,381 nt; max CDS+3'UTR = 11,937 nt
- Conv1D input layer (kernel 5, 64 filters) → tower of 10 ConvBlocks → flatten → 2 linear layers (576 → 64 → output)
- ConvBlock: LayerNorm (with transpose pre/post) → ReLU → Conv1D kernel 5, 64 filters → Dropout → MaxPool1D stride 2
- 10 max-pool blocks compress sequence ~1,000-fold (2^10=1024); receptive field spans full transcript
- Output head: Linear 576 → 64 (BatchNorm, ReLU, Dropout) → Linear 64 → 78 (human) or 68 (mouse) multitask TE
- No attention, no RNN (removed Saluki's GRU); purely convolutional
- Derived from Saluki (mRNA stability, Agarwal & Kelley 2022); removed splice-site channel, removed GRU, expanded 6→10 conv blocks
- Hyperparameter sweep on #blocks and batch size showed no significant performance differences

## RiboNN Training Setup
- Loss: MSE, multitask
- Optimizer: AdamW; beta1=0.9, beta2=0.998; LR decay 1e-3 → 1e-7; gradient clip global norm 0.5
- Batch size: 64 train, 128 validation; dropout 0.3 throughout; 200 epochs; best-val-r2 checkpoint retained
- Nested 10-fold CV: outer 10 folds; inner 9-fold CV producing 9 models per outer fold = 90 total; top-5 inner models retained; ensemble prediction = mean of 50 models
- Independent human and mouse models
- Saluki training recipe reused

## RiboNN Performance
- Human mean TE: r2=0.62 (avg across 10 CV folds), r=0.79, rho=0.79
- Mouse mean TE: r2=0.61, r=0.78, rho=0.78
- Best cell types exceed r2 > 0.70
- Overall 1.3-4.4× improvement over prior mammalian TE models (prior max r2=0.46, range 0.14-0.46)
- RiboNN slightly beats modified Saluki baseline (p=2.9e-10 paired Wilcoxon across cell types)
- Cross-species transfer: human model predicts mouse TE and vice versa nearly as well as within-species — evolutionary conservation of learned principles
- Performance not explained by sequence homology (pair homology typically <50%; high-homology removal does not change r2; paralog removal does not inflate)
- Cell types with poorer quality / higher NA fraction have lower r2 (noise-limited)

## RiboNN Ablations
- Remove codon-label channel: significantly lower r2 in most cell types (p<2.2e-16)
- 5'UTR-anchored instead of start-codon-anchored: significantly lower r2 (p<2.2e-16) — start-codon anchoring matters
- Saluki-style GRU vs RiboNN (no GRU, deeper conv): RiboNN slightly better
- Adding RNA structural motifs to RiboNN: no significant improvement; weak RG4 signal detectable (may miss G-quadruplex effects)
- Multitask vs single-task vs multitask-then-finetune: finetune > single-task > multitask for individual cell types; transfer learning wins
- LGBM vs RiboNN: comparable on individual tasks; RiboNN advantage = no precomputed features + whole-transcriptome + variant inference

## RiboNN Interpretability
- Saliency via PyTorch Captum v0.6.0; attribution × one-hot; averaged across top-5 models per fold
- Per-nucleotide info density: 5'UTR 67%, CDS 31%, 3'UTR 2%
- Length-weighted global contribution: 5'UTR 22%, CDS 73%, 3'UTR 5% — CDS dominates
- First ~10 codons have ~2× impact vs codons at positions 70-80 aa (conserved human + mouse)
- TF-MoDISco-lite motif discovery: short degenerate motifs CC, GG, CG, AUG upstream/downstream of main ORF
- Insertional analysis of 16 dinucleotides + AUG across 100 positional bins per region: AUG and GG in 5'UTR = strongest negative; UU, AA, UA = strongest positive; uAUG effect more negative as it approaches start codon; 3'UTR downstream-AUG inhibition distance-dependent near stop codon
- Codon insertional analysis (61 non-stop, in-frame): GCU (Ala), GGU (Gly), GAU (Asp), AAC (Asn) = strongest positive; AGG, AGA (Arg), UCA, UUA = strongest negative
- Codon influence human vs mouse r=0.95, rho=0.95; vs CSC (stability) r=0.76; vs A-site occupancy r=-0.27, rho=-0.48; vs tRNA abundance r=0.42, rho=0.44

## RiboNN Generalization Tests
- HEK293T RiboNN vs polysome mean ribosome load: r2=0.34 / r2=0.69 (within lab reproducibility bound r=0.73)
- Isoform-specific ribosome-load differences between transcript isoforms of same gene: r=0.41 (Floor & Doudna 2016)
- MPRA zero-shot (Sample 2019 Optimus data): r2=0.14-0.15 unmodified; r2=0.09-0.10 Psi/m1Psi modified — worse than models trained on it
- Third-party m1Psi-modified 5'UTRs × different ORFs (ref 63): zero-shot RiboNN r2=0.17 (EGFP), r2=0.19 (endogenous ORFs); Delta-TE between ORF swaps r2=0.11 — prior 5'UTR-only models CANNOT predict ORF-dependent differences (Optimus r2=0.08/0.03; FramePool r2=0.08/0.04)
- Fine-tuning on these data improves 2-3×: r2=0.49 EGFP, r2=0.50 endogenous, r2=0.28 ORF-swap delta — transfer learning essential; retraining from scratch does not achieve this

## RiboNN Variant Effect Prediction
- uAUG-creating variants: RiboNN predicted Delta-TE correlates with negative selection (MAPS score, Whiffin ref 74)
- 15,184 uAUG variants (2,784 out-of-frame oORFs, 1,350 CDS elongations, 9,263 uORFs; 2,284 within 50 nt of CDS, 11,113 further; Kozak strong 2,237 / mod 6,559 / weak 4,601)
- oORFs & CDS elongations > uORFs in effect size; within-50-nt > distant; strong Kozak > moderate > weak
- Correct direction on 5'UTR SNPs: MORC2, RDH12 -123 C>T, CDKN2A -34 G>T, ENG -127 C>T / -9 G>A, FGF13 -32 C>G, 4/5 prostate-cancer mutations (ADAM32, NUMA1, QARS, AKT3)
- Failure: BCL2L13 -94 G>A predicted opposite direction

## RiboNN Stability-Translation-Localization Shared Language
- Mean TE (measured and predicted) positively correlates with mRNA stability (Saluki): r>0.31, rho>0.32; RiboNN-predicted TE vs stability r=0.38; Saluki-predicted stability vs TE r=0.40
- ER-enriched mRNAs: higher residual TE (model under-predicts) — signal peptide association not captured
- Cytosol-enriched: higher TE, explained by model
- Membrane/secreted proteins with signal peptides: large positive residual (RiboNN misses SP effect)
- P-body-enriched mRNAs: lower TE, model captures this (zero residual difference)
- TG+/ER+/CY+ localization categories from ref 83

## RiboNN Limitations
- Primary sequence only; no explicit secondary structure; adding structure features did not help
- RG4s not captured comprehensively
- No explicit protein/amino-acid embedding; signal peptide bias unmodeled
- TE ≠ protein synthesis rate strictly; reflects ribosome occupancy / mRNA
- 3'UTR contribution predicted low — might underestimate gene-specific and developmental 3'UTR regulation
- ~10K training transcripts — combinatorial space of signal peptides under-sampled
- Measurement noise caps achievable r2
- No native chemical-modification awareness (m1Psi handled only via fine-tuning)
- Cell-type coverage biased by data availability and quality
- Max 13,318 nt — very long transcripts truncated

## Riboformer (Shao2024) — Codon-Resolution Context-Comparison Model
- Problem framing: given two Ribo-seq experiments (reference + target), predict codon-level ribosome density in target from CDS + reference density; paired-condition / context-aware — different from single-sequence models
- Inputs (two branches):
  - CDS branch: 40-codon window around codon-of-interest; codons embedded to 8-dim hidden; 2D conv block applied ×5 with kernel (5,5), 32 filters, BatchNorm, ReLU; average-pooling over 32 filters; then 1 Transformer block (MHA, 10 heads, key/query dim 8, dropout 0.1, layer-norm + FF)
  - Reference-density branch: log-transformed ribosome reads summed over each codon's 3 nt in the same 40-codon window; identical conv/transformer tower but with 1D conv (instead of 2D)
- Merging: element-wise multiplication of the two 32-dim branch outputs → fully connected layer → ReLU → predicted normalised density at codon-of-interest; formula `x_out = ReLU(w_fc · x_coding · x_ref + b)`
- Optimiser / training: Adam, cosine LR decay from lr0=5e-4; MSE loss; split 70/15/15 train/val/test; early stop patience 10 epochs on val loss; Keras v2.2 + TF v1.10; single A100 40GB
- Window-size ablation: performance plateaus past 40 codons (Supp Fig 1)
- Expression-tier ablation: trained on top-1005 highest-density genes but predicts lowly expressed genes reliably (Supp Table 2, Note 1)
- Replicate ablation: accuracy rises with more replicates (Supp Table 3)
- Benchmarks: compares favourably to RiboMIMO and Riboexp (Supp Fig 3, Supp Table 4)
- Key metrics:
  - E. coli Cm→Mg: codon-level r=0.91 Pearson; input Cm vs true Mg baseline r=0.75 only
  - Yeast monosome → disome: r=0.75 (vs monosome/disome direct correlation r=0.35)
  - Yeast ageing (day1 → day4 Stein2022): r=0.94 (Supp Fig 9)
  - Reveals 5 periodic disome peaks at PPD (Pro-Pro-Asp) motifs in UBI4 gene, including a novel peak absent from training
- Interpretability: Sequence Impact Score (SIS) — 10-codon sliding window replaced by 100 random sequences; SIS = RD_original − mean(RD_random); window stepped by 1 codon → every codon mutated 1000×; K-means cluster SIS profiles (elbow method) → reveal modes of stalling (mRNA structure-driven, charge-driven, Pro-A-site-driven, Lys polybasic, R-X-K motif)
- Limitations: no initiation/termination modelling; excludes first/last 10 codons; poor for rare events (frameshifting) — suggests transfer learning
- 40-codon receptive field too narrow for 5'/3' UTR cis-element modelling (Kozak, TOP, uORFs, 3'-UTR AU-rich elements)

## Translatomer (He2024) — Multimodal Transformer for Bin-Level Ribo-seq
- Problem framing: regression of Ribo-seq coverage at 64-bp bin resolution from (RNA-seq coverage + one-hot DNA sequence) over a 65,536-bp genomic window; cell-type context is RNA-seq
- Inputs:
  - Gene sequence: one-hot 5-dim (A,T,C,G,N) × 65,536 → concatenated with RNA-seq scalar per-bp coverage → 6 × 65,536 tensor (N × 6 × 65,536)
  - RNA-seq value 1-D per-bp (log1p-transformed)
- Architecture (PyTorch):
  - Input layer: Conv1d(kernel=129, stride=128, padding=64) → BatchNorm → ReLU; downsamples 65,536 → 512 tokens, each 512-dim
  - Transformer tower: 12× `nn.TransformerEncoderLayer`, hidden_dim=512, 8 attention heads, relative key-query positional embedding (max_len=512), dropout 0.1 on positional encoding and per layer
  - Output layer: Conv1d(kernel=3, stride=1, padding=1) → Linear → Dropout 0.1 → ReLU → (N × 1 × 1024); squeezed to (N × 1024) for 64-bp-bin Ribo-seq prediction
- Training: PyTorch Lightning 1.7.6; AdamW lr=1e-5, weight_decay=0.05; batch_size=32; cosine LR scheduler with 2000 warm-up steps; early stop patience 8 epochs; converged at epoch 38 on 1× A100 80GB
- Augmentations: reverse-complement + flip Ribo-seq/RNA-seq targets accordingly (both modalities flipped)
- Best hyperparams (Supp): lr=2e-5, 2000 warm-up, 8 layers, batch 32 → PCC 0.784 / loss 0.048 on test; 12-layer config matched PCC 0.784 / loss 0.048; paper uses 12-layer
- Metrics:
  - Full model (RNA-seq + seq): PCC 0.784 on held-out chr 15; MSE 0.048
  - RNA-seq-only ablation: PCC 0.731 (−5.3%); MSE 0.060 (+25%)
  - Per-dataset median across 33 training datasets: 0.734 (full) vs 0.696 (RNA-seq-only); median MSE 0.073 vs 0.086
  - De novo unseen cell types: prostate 0.72, epithelial 0.79, hTERT-RPE1 0.79, rhabdomyosarcoma 0.80
  - Cross-species (human-trained → mouse): brain 0.53, heart 0.59, liver 0.65
  - 11-fold CV benchmark vs baselines (K562/Epithelial/Brain/HepG2): iXnos 0.31–0.49; RiboMIMO 0.45–0.55; Translatomer 0.62–0.78
  - Baselines restricted to CDS codons (1707 codons ≈ 5121 nt input, 1707-bin output); Translatomer uses 5120 nt window + RNA-seq for the benchmark
- Key architectural advantages over predecessors (He2024 Supp Fig 1b):
  - UTR inclusion (5'+3'): iXnos/RiboMIMO exclude UTRs; Translatomer includes
  - RNA-seq as context: unique to Translatomer; enables cell-type specificity
  - Single-base resolution contribution scoring (vs 3-bp codon in baselines)
  - No codon prior-knowledge engineering needed
- Interpretability:
  - Gradient × input (Shrikumar2017) normalised against RNA-seq gradient to isolate sequence effect → per-base contribution
  - Contribution peaks at start codon flanks (−10 to +15 relative to ATG) and notably at −50 to −25 relative to stop codon
  - Region ranking by absolute contribution: CDS > 5' UTR > 3' UTR > intron
  - Captures 5' TOP motif in RPS3 and RPSA (pyrimidine stretch near TSS)
- In-silico mutagenesis (ISM):
  - Two scoring variants: (a) start-codon bin Δ (initiation-ramp proxy), (b) sum Δ over CDS bins; correlation between (a) and (b) = 0.55 (P<2.2e-16)
  - Recovers Kozak −3 (A/G→C/T significantly decreases TE, P<2e-16) and +4 (G→C/T significantly decreases, P<2e-16); G→A at +4 P=0.76 (not significant), consistent with Kozak degeneracy at R/G
  - Counter-intuitive cases (Kozak disruption that increases TE in model) validated experimentally by luciferase — ZNF619 T→A at −3 decreased TE as model predicted despite forming Kozak; ATXN7L3B A→C at −3 increased TE despite disrupting Kozak
- Population-scale application:
  - 851,636 gnomAD variants scored → phyloP and MAF correlate with predicted |translation effect| in every mRNA region (5' UTR, 3' UTR, synonymous, non-synonymous)
  - 3,041 ClinVar non-coding/synonymous disease variants affect TE without eQTL signal (GTEx v8) — "missing regulation" at translation layer
- Limitations:
  - Genome-coord model with intron in input → not transcript-aware; single 65,536-bp window per gene, not full mRNA; genes >65,536 bp truncated
  - Bin resolution 64-bp on output; cannot resolve single-codon pausing (unlike Riboformer)
  - Relies on RNA-seq as input — without it, accuracy drops to 0 for sequence-only inference (no seq-only deployment mode)
  - Uses N-dim (unknown nucleotide) as 5th channel — inflates one-hot to 5-dim

## Optimus 5'UTR (Sample2019)
- 50 bp random 5'UTRs including Kozak → showed strong Kozak → higher ribosome recruitment
- MPRA-trained 5'UTR-only model; referenced as prior state-of-art baseline for Cao2021 and RiboNN
- RiboNN zero-shot on Optimus data: r2=0.14-0.15 unmodified; r2=0.09-0.10 Psi/m1Psi modified
- LGBM beats Optimus: Optimus r2=0.12 on HEK293T / 0.10 mean (4-6× worse than RiboNN-class)
- Optimus on ORF-swap Delta-TE: r2=0.08/0.03 — cannot predict ORF-dependent differences

## FramePool (Karollus2021)
- 5'UTR-only deep model for ribosome-load prediction
- RiboNN/LGBM beat: FramePool r2=0.18/0.17 (2-4× worse than RiboNN-class)
- FramePool on ORF-swap Delta-TE: r2=0.08/0.04 — cannot predict ORF-dependent differences

## Dvir2013 — Foundational Small-Scale MPRA Model (Yeast)
- Task: predict YFP protein abundance from 10-nt 5'UTR proximal sequence variants in yeast (RPL8A)
- Data: 2,041 unique variants measured by FACS-sorting into 24 bins × barcoded parallel sequencing; sequencing correlated r²=0.98 with single-strain flow-cytometry validation
- Dynamic range: ~7-fold protein abundance span from 10-bp 5'UTR perturbation alone
- Feature set: positional nucleotides (−10..−1), mRNA secondary structure MFE/EFE (sliding windows), in-frame uAUGs, out-of-frame uAUGs, non-AUG start codons, predicted nucleosome occupancy, sequence composition stats, arbitrary k-mers
- Model: linear regression with best-subset selection; 10-fold CV
- Performance (test set): R²=0.74±0.05 with 40 predictors; R²=0.69 with 20 predictors; plateau at 20–25
- Minimal combined model: 13 predictors, R²=0.68; top 6 predictors explain R²=0.61; top 6 = −3 purine, A at −1, mRNA MFE, out-of-frame uAUGs, GG dinucleotide, CACC motif
- Individual feature contributions: −3 to −1 context R²=0.29; MFE R²=0.18; out-of-frame uAUG R²=0.06; k-mers R²=0.19
- Generalization: 13-predictor model trained on A/C-rich pool transferred to independently constructed pools:
  - A/C-rich random pool (44 variants, positions −10..−1): R²=0.69
  - G/C-rich pool (65 variants, positions −6..−1): R²=0.71; MFE feature had HIGHER importance in G/C-rich pool — feature weights re-balance across sequence distributions
- Takeaway: strong linear-model baseline with ~13 interpretable features captures ~70% variance in controlled perturbation libraries; non-linear gains modest on small windows

## Cao2021 — Mammalian 100-bp 5'UTR Screen + Genetic Algorithm
- Data: 12,000 5'UTRs, each 100 bp, delivered via Bxb1 recombinase single-copy integration to HEK-LP landing pad → eliminates lentiviral copy-number/position noise
- Pearson r between two landing-pad cell lines: >0.93 across three bins (vs 0.49–0.54 for lentiviral screening — ~2× better reproducibility)
- Natural 5'UTRs selected from Ribo-seq/RNA-seq of HEK293T, PC3, human muscle (GTEx): top 1505 + bottom 937 TE from HEK293T; top 1692 + bottom 756 TE from PC3; 1831 max-TE muscle + 1693 high-mRNA muscle; total 8414 natural + 3586 synthetic = ~12,000
- Per-transcript TE = Ribo-seq RPKM / RNA-seq RPKM
- Preprocessing: trim to 100 bp from both ends (or pad with CAA motif if shorter, producing two variants); AUG removed by mutating one of three positions
- Model: random forest regression trained per cell type; features = k-mer frequency, RNA folding energy, 5'UTR length, number of ORFs, nucleotides surrounding AUG (5'UTR + 15 bp CDS); randomforest R package, default params; 80/20 train/test, 5-fold CV repeated 5× → Spearman predicted vs measured TE as metric
- Random forest beat glmnet, Rpart, SVM
- Generative design: genetic algorithm on the RF, initial population = 100 endogenous 5'UTRs per GA run, evolve up to 50 generations; keep top-5 with ≥5 bp differences per run; filter for ≥0.05 score improvement; 2388 synthetic 5'UTRs generated
- Sorting: FACS into top 2.5%, 2.5–5%, 5–10%, plus unsorted 0–100% control; rank by log2(bin count / control count); candidates = log2 ratio >0.52 in ALL three bins; DESeq2 for differential-enrichment (p-adj < 0.05)
- Hit rate: 13/12,000 passed all three bins; 6 of 13 synthetic (6/2388 = 0.25% of synthetic, 7/8414 = 0.08% of natural) → 3× enrichment toward synthetic — GA sequences out-hit natural pool before screening
- Top 3 synthetic 5'UTRs (NeoUTR1-3, all 100 bp, all GA-designed):
  - HEK293T: +37% to +58% GFP over pVAX1
  - RD (human rhabdomyosarcoma / muscle proxy): +34% GFP
  - Therapeutic proteins: NeoUTR2 VEGF +42% (p=0.01); NeoUTR3 CCL21 +452% (p=0.0002)
  - All 3 boosted expression across MCF-7 (breast cancer) and C2C12 (mouse muscle); relative rank cell-type-dependent
- Outperformed 4 standard introns (pmax chimeric, β-globin intron 2, adenovirus tripartite leader/MLP, CMV Intron A)
- Combinatorial: pair NeoUTRs with 6-nt CAACAA linker; combined strength positively correlated with individual strengths; stronger UTR at 3' end wins (CoNeoUTR1-2 > CoNeoUTR2-1 etc.) — positional/proximity-to-AUG effect
- Limitations: trained on one gene/reporter (GFP), 100 bp cap limited by oligo synthesis, no explicit cell-type specificity training, no mechanistic interpretation

## Wu2019-SPECS — Methodological Analogue (NOT 5'UTR)
- 6,107 tandem-TF-BS synthetic promoters (TF-BSs from ENCODE and CIS-BP, concatenated k× to fill 129 bp + 3 bp spacer, 17 bp unique barcode)
- Delivered by lentivirus at ~0.1 MOI for single-copy; FACS into 5 mKate2-intensity bins (neg, low, high, top 5–10%, top 5%); Illumina MiSeq ~10^6 reads/sample
- Model: GLMNET with elastic-net + first-degree interaction terms; features = per-bin log2 counts, total counts, between-bin ratios; 60/40 train/test, 5-fold × 5 repeat CV
- Performance: R²=0.81 held-out test (81 training promoters); R²=0.77 on 54-promoter independent validation
- Same "MPRA + bin-sort NGS → ML regressor" paradigm Cao2021 applies to 5'UTR design; confirms GLMNET with engineered interaction features competitive against tree models
- Key engineered features: per-bin counts, ratio features between high and low bins, sum-of-counts (activity score)

## Lin2022 — RNA-Structure ML Models for TE
- Task: binary classification high-TE (top 25%) vs low-TE (bottom 25%) transcripts; TE = log2(Ribo-seq RPKM / RNA-seq RPKM), RNA-seq RPKM>1 filter
- Data: mESC (Ingolia ribo-seq, Spitale icSHAPE in vivo+in vitro); zebrafish 64-cell embryo (Beaudoin DMS-seq in vivo+in vitro)
- Models: random forest vs elastic net logistic regression; 100 random 70/30 splits with 10-fold CV hyperparameter tuning
- Features (N=219 sequence + 136 structural = 355 total):
  - Sequence: nucleotide frequency, codon frequency, amino acid frequency, codon/aa repetitive rate, GC content, CDS length, 5'UTR length, 3'UTR length
  - Structural — in vivo: icSHAPE (mESC) or DMS-seq (zebrafish) reactivities binned across transcript (60 bins: 20 each in 5'UTR, CDS, 3'UTR)
  - Structural — in vitro: refolded naked RNA reactivities, same binning
  - Structural — in silico: MFE from RNAfold
- Normalization: transcripts binned to 60 total (20 per region); average reactivity per bin; custom tool MFAS (Meta-Feature Analysis System), github.com/ouyang-lab/MFAS
- Performance: RF avg AUC=0.912 (mESC), 0.908 (zebrafish); elastic net AUC=0.851 (mESC); RF significantly better (P<2.2e-16)
- Key findings:
  - In vivo structure features significantly more important than in vitro in mESC; nearly equal importance in zebrafish
  - Structure-probing data (in vivo/vitro) ranks significantly higher than in silico MFE for TE prediction (P<2.2e-16) — MFE alone fails to capture structure-TE relationship
  - 3'UTR structural features DOMINATE over 5'UTR and CDS-head for TE prediction in BOTH species; largest in-vivo–vs–in-vitro importance gap at 5' end of 3'UTR (mESC)
  - High-TE transcripts show more single-stranded (higher reactivity) 3'UTR in vivo than low-TE, but not in vitro → unfolding of 3'UTR in vivo drives TE in mESC
  - mESC: highest Δreactivity (in vivo − in vitro) at 3'UTR of high-TE → strong in-vivo unfolding
  - Zebrafish: reactivity differences concentrated at 3' end of 3'UTR; no substantial in-vivo/in-vitro Δreactivity at 3'UTR; instead small positive Δ at 5'UTR / proximal CDS of high-TE
- Case studies: Prpf8 (high TE) — in vivo reactivity peak at 5' end of 3'UTR; Golga4 (low TE) — reactivity peak at 3' end of 3'UTR
- Reactivity interpretation: higher reactivity = more single-stranded in chemical probing
- Caveats: RBP binding and miRNA targeting in 3'UTR not explicitly modeled; likely confounded with in-vivo reactivity signal; mESC vs zebrafish divergence in in-vivo-in-vitro Δreactivity pattern — species-specific regulation; 3'UTR-close-loop model plausible but not directly tested

## Höllerer2023 — ML for 5'UTR-CDS Translation (E. coli)
- Random forest regressor on Librandom E. coli data, 248 features (one-hot primary sequence + efeC/efeT/mfeC/mfeT/accC/accT, accC1nt position-wise, GC, hybopt, hybpos, Levenshtein to SD motif)
- Training: 10-fold CV on 90% train, strict held-out 10% test
- Test performance: R²=58.0% (predicting rTR)
- Feature importance ranking (top 10):
  1. hybopt (16S-rRNA hybridization at positions −11,−10): 20.9%
  2. efeC (ensemble free energy, CONTRAfold): 9.1%
  3. accC (mRNA accessibility, CONTRAfold): 6.5%
  4. GC-content: 6.0%
  5. efeT (Turner): ~
  6. mfeT, mfeC, accT: lower
  7. accC1nt at position +6: high-ranked
  8. U at 5'UTR −1: 1.0% (top single-nucleotide feature; 10th overall)
- 227/248 features have <0.5% importance → high redundancy, multifactorial interaction
- Ablation: removing mRNA folding metrics substantially drops RF performance; adding CAI/tAI neither improves baseline nor compensates for folding removal
- Folding window optimization: best correlation with rTR uses −27 to +53 (80 nt window starting 27 nt upstream of AUG); analyzed 10–200 nt windows on top-10,000 read-count variants
- Two folding models: Turner (ViennaRNA default) vs CONTRAfold; CONTRAfold-based efeC/accC slightly outperforms Turner
- Prokaryote-trained; direct transfer to eukaryote cap-dependent scanning initiation not valid

## Variant-Effect & MPRA-to-Endogenous Transfer (Petersen2018 context)
- Noderer2014 FACS-seq: ~65,000 TIS sequences (−6 to −1, +4 to +5 flanking AUG) in mammalian cells; motif RYMRMVAUGGC (Y=U/C, M=A/C, R=A/G, V=A/C/G)
- Dvir2013 yeast: 5'UTR (−50 to −1) varied; model explains ~70% variance
- Cross-GOI transfer (Noderer): R²=0.39–0.76 between GFP and other reporters → partial context-dependence
- Petersen prediction validation: R²=0.44–0.86 against Noderer / Decoene models; residual variance indicates models miss context effects
- Genome-wide benchmark (Petersen vs Lahtvee2017 yeast TEs): only 4 genes with reported TEs matched TIS5/6/7 — insufficient to infer significance; TIS6 gene > TIS5 gene; TIS7 lowest
- MPRA noise ceiling: Petersen notes ~30% residual variance attributed to experimental noise and unmodeled biology (per Dvir, Decoene); sets variance ceiling for any delta-te model trained on MPRA data
- Transferability yeast→CHO (Petersen): R²=0.98 for 3-TIS small set — small N, cannot generalize

## Baseline / Predecessor Models Reference Sheet
- iXnos (Tunney2018, NatStructMolBiol): NN regression on codon identity + neighbouring codons (3-bp); CDS-only; no UTR; no RNA-seq; benchmarks PCC 0.31–0.49 in He2024's 11-fold CV
- RiboMIMO (Tian2021, PLoSComputBiol): GRU multi-input/multi-output; full-length CDS; no UTR; no RNA-seq; benchmarks 0.45–0.55
- Riboexp (Hu2021, BriefBioinform): interpretable RL-based ribosome density model; Riboformer outperforms on Supp Table 4
- RUST (O'Connor2016, NatComm): positional-feature statistical model; cited by Riboformer as legacy baseline
- Ribosome-stalling CNN (Zhang2017, Cell Syst): CNN for stalling-site prediction in yeast/human, outcompetes conventional methods
- DeepShape (Cui2019, BMCBioinformatics): isoform-level ribosome abundance from Ribo-seq
- Scikit-ribo (Fang2018, CellSyst) + choros (Mok2023, bioRxiv): bias-correction frameworks; Riboformer designed to be complementary (can be masked to become pure sequence-based, used downstream of these)
- Tunney et al 2017 (bioRxiv): neural-network model predicting ribosome distribution from sequence — cited as exemplar (Ingolia2018)
- Weinberg 2016, Hockenberry 2017: regression modeling of translation output from transcript features (Ingolia2018)
- Scikit-ribo (Fang 2018): codon-resolution translation dynamics modeling (cited by VanInsberghe2021)
- VanInsberghe2021 random-forest (R `ranger` 0.12.1, `mlr` 2.17.1): predicts A-site offset from footprint length + 5′/3′ sequence context; 96.5% CV accuracy; MNase-bias correction example — relevant template for nucleotide-level context models
- ORFik `computeFeatures` produces ORF-level matrix of >30 translation metrics → directly usable as ML input (Tjeldnes2021)
- Zebrafish use-case: random-forest classifier (H2O R-package, Oct 2016 version) trained per developmental stage using CDSs (positive) vs 3′UTR random regions (negative); predicted translation over uORFs (Tjeldnes2021)
- Caveats for ML (Tjeldnes2021): CDS+3′UTR class definition biases toward long-ORF features vs short-uORF biology; training set tuning (short, weakly translated CDSs) improves uORF recall; features correlate (codon usage, periodicity strength, coverage, ORF length, initiation context score)

## Cross-Study Implications for Delta-TE
- Sample et al 2019 Optimus (50 bp random 5'UTRs with Kozak) = prior state-of-art reference; strong Kozak → higher ribosome recruitment
- Combined evidence: model capturing (Kozak context, MFE over −15..+50 window, uAUG/uORF presence × context, k-mer composition, length) achieves R²=0.7+ in yeast single-gene screens
- To generalize to human context-dependent TE, need: cell-type-specific labels, natural 5'UTR length distribution, integration of mRNA-level and RPF-level signal, m6A modifications, RBP binding sites
- Feature gap: none of these models encode long-range RNA structure, tertiary interactions (pseudoknots), IRES-ITAF dependence, or m6A — all carry real TE signal but are sparse and hard to label
- Context-comparison design (predict Δ between two Ribo-seqs, à la Riboformer) is cleanest framing for modelling changes in TE
- Element-wise-multiply gating (Riboformer) to fuse sequence + reference-density is cheap, interpretable fusion op vs concatenation
- Multimodal (sequence + expression context) design is the signal to beat for cell-type-specific TE (Translatomer)
- Gradient × input contribution + ISM are the de-facto interpretation stack
- Augmentations (reverse-complement, signal flip in tandem) should be copied
- UTR inclusion materially matters (≥5.3% PCC uplift); delta-te must include both UTRs in input
- Cross-species transfer works (human→mouse PCC 0.53–0.65 Translatomer; RiboNN human↔mouse near within-species)
- PCC ceiling ~0.78 on Ribo-seq coverage per gene is current ceiling for publicly available Ribo-seq
- In silico mutagenesis via 10-codon random window × 100 samples standard; expensive (O(genes × positions × 100 forward passes))

## Conflicts / Open Questions for Delta-TE
- Resolution mismatch: Riboformer = codon-level (3-nt); Translatomer = 64-bp bin → not directly comparable; neither natively outputs "TE" as gene-level scalar
- Riboformer treats reference Ribo-seq as second input (pair-of-conditions); Translatomer treats RNA-seq as second input (single condition, cell-type context); delta-te conditional-TE sits between: sequence + cellular/stress context → Δ TE
- Riboformer's 40-codon receptive field too narrow for 5'/3' UTR cis-element modelling; Translatomer's 65,536-bp window covers UTRs but dilutes with intronic sequence
- Translatomer benchmarks are genome-window Pearson on coverage tracks, not held-out gene TE; PCC 0.784 may overstate delta-te-relevant accuracy
- Reported de novo accuracy in He2024 (0.72–0.80) is held-out cell types but same chromosomes seen during training; gene-level held-out test on unseen chromosome (chr 15, PCC 0.784) more honest
- Riboformer's contribution ignores nascent-chain / exit-tunnel effects beyond its 40-codon window — positive-charge effect captured only as emergent correlation
- Neither model predicts polysome loading or protein output; TE per se is not their target; delta-te needs TE aggregator (integrate Ribo-seq over CDS normalised by RNA-seq, à la DeltaTE pipeline)
- Ellison2025 ("Mahmood2021_Algorithms" in filename) is DESeq2-based nuORF differential expression — not a DL model

## Training-Data Stratification & Variance Decomposition for Delta-TE
- Kinetic time-continuous protein-synthesis model (Harnett2022) classifies genes into 5 categories: Linear (Rp), Production (chromatin/Satb2), MSdev (GPCR, DNA replication — multifaceted), Stationary (transmembrane transporters — buffered), Degradation; predicted half-lives correlate with experimental NIH 3T3 degradation rates
- ΔTE statistical framework (DESeq2 interaction term, Patient+Time+Sequencing+Time:Sequencing) separates TE change from mRNA change while accounting for patient batch (Chothani2019)
- Regulatory group taxonomy (Chothani2019): Forwarded (ΔRNA+ΔRPF, no ΔTE), Exclusive (ΔTE only, no ΔRNA), Buffered (ΔRNA counteracted by ΔTE), Intensified (ΔRNA amplified by ΔTE) — 8 combinations
- Training-data stratification mandates:
  - (a) Cell-state axis: quiescent stem / activated progenitor / differentiated / malignant (translation rate varies 2× between ESC and EB; NSC quiescent vs activated; HSC vs MPP) (Tahmasebi2019)
  - (b) Cell-type axis: excitatory (CaMKIIα) vs inhibitory (GAD2) neurons show different 4EHP-mTORC1 coupling (Wiebe2023); TAMs vs tumor vs Tregs in TME (Amiri2025-RNA)
  - (c) Developmental-time axis: mid-neurogenesis (E15.5) inflection in ribosome biogenesis + codon dwell + 4EBP1 phosphorylation (Harnett2022)
  - (d) Disease axis: DCM hearts, DCM fibrosis severity (low/moderate/high), cancer driver (BRAF, KRAS-G12C, NRAS-Q61L, PTEN-null, PI3K, TSC) (Chothani2019, Amiri2025-RNA)
  - (e) Stress/injury axis: unstressed / hypoxia / aa-deprivation / ER-stress / post-injury 12h / regenerating blastema (Robichaud2018, Amiri2025-CurrOpin)

## Feature Design for CDS / Codon-Level Embeddings
- Per-codon CSC (Codon Stability Coefficient) as numerical feature — cell-type-specific when possible; CSC table available for 293T, HeLa, RPE, K562, zebrafish, Xenopus, mouse ES from Wu2019 Fig 1B and Bazzini2016; CSC values largely conserved human↔zebrafish → cross-species transfer sane
- Tissue/cell-type tRNA abundance (microarray or QuantM-seq/mim-tRNA-seq preferred) and charged-tRNA ratio as auxiliary token-level features (for delta-te tissue conditioning)
- m⁷G-modification status of tRNAs (METTL1/WDR4-dependent) relevant in HCC / cancer contexts
- Poly(A) length is CONSEQUENCE of codon optimality in humans → should not be used as independent feature when predicting from CDS alone (Wu2019)
- Local mRNA 2° structure (±30 nt around codon or full ORF RNAfold) — contributes weakly; Gorochowski2015 shows trade-off with tRNA abundance must be modeled jointly, not in isolation
- Codon-context (bi-codon, tri-codon) modulates in-vivo translation speed (Chevance2014) → justifies attention-based / window-based CDS encoders
- Early-ramp encoding: explicit positional feature for codons 3–5 (nt 7–15), plus 6–11 window; K|N-Y|I amino-acid motif at codons 3–5 positive feature for protein yield (Verma2019); position-specific, not translation-invariant
- 7th-amino-acid exit-tunnel pause signature, strongest when Ser at pos 2 (MSxxxxx), position-specific feature
- N-terminal ramp is POSITIONAL (abortive branch-points at codons 3–4, 4–5) → sequence-position embeddings must be fine at codons 1–10 and coarser deeper
- Proline/proline-proline/poly-proline stretches → slow codon pauses (Davyt2023 citing Rodnina)
- Start-codon context: near-cognate GUG/UUG reduces absolute initiation but preserves ratio of ramp-motif effects (Verma2019) → ramp features compose linearly with initiation features
- RiboNN 73% length-weighted CDS contribution consistent with codon-level signal being dominant TE-variance contributor across genes
- Cell-type / tissue conditioning: TE landscapes differ markedly across organs (TE ρ=0.887 liver-kidney, lower elsewhere; Gerashchenko2020) → multi-head / tissue-token conditioning justified
- CAI alone is weak proxy (Gorochowski2015: highest-expression variants had LOWER CAI) — raw codon counts or learned per-codon embeddings better than CAI-based scalar

## Open Questions for Delta-TE Modeling
- Should codon-optimality features be per-codon categorical labels (61 dims) or scalar CSC? (model with both)
- Should tRNA abundance be modeled as static per-tissue vector or fine-tuned as latent?
- Dual causation: codon-optimality drives decay AND codon-optimality is selected jointly with 2° structure (Gorochowski2015) → features not independent; confounded prior

## Named Entities
- Models: RiboNN, Saluki, Optimus, FramePool, Riboformer, Translatomer, iXnos, RiboMIMO, Riboexp, RUST, DeepShape, Scikit-ribo, choros, CodonBERT, mRNA-LM
- Tools: LightGBM v3.2.1, scikit-learn v1.0.2, seqfold v0.7.17, PyTorch Captum v0.6.0, TF-MoDISco-lite, AdamW, Keras v2.2, TF v1.10, PyTorch Lightning 1.7.6, H2O R-package, ranger 0.12.1, mlr 2.17.1, randomforest R, glmnet, Rpart, ViennaRNA, CONTRAfold, RNAfold, MFAS
- Refs/datasets: gnomAD v2, APPRIS v2, UniProtKB, GEO, Floor-Doudna polysome, Eraslan PTR, Sample 2019 MPRA, Karollus FramePool, Whiffin MAPS, Noderer2014 FACS-seq, Dvir2013, Cao2021 HEK-LP, Lin2022 mESC/zebrafish, Höllerer2023 Librandom, Spitale icSHAPE, Beaudoin DMS-seq, Stein2022, ClinVar, GTEx v8, Shrikumar2017
