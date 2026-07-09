# 06 - RNA Foundation Models for Structure

This section covers RNA foundation models applied to structure tasks. Part 6 of 10.

## Sequence-only RNA language models (structure learned implicitly)

### RNA-FM family
- RNA-FM (Chen2022): first RNA foundation model applied to structure; BERT-style transformer; pretrained on non-coding RNA (ncRNA) sequences with MLM objective.
- RNA-FM fed into RhoFold as sequence-level embedding augmentation for scarce 3D training data; not jointly fine-tuned with the folding head (Chen2022).
- RiNALMo (Penic2025): 650M-parameter ncRNA language model, largest of the RNA-FM lineage; benchmarks show strong generalization to structure tasks (SS prediction, family classification).
- AIDO.RNA: large-scale RNA foundation model in the same sequence-only pretraining paradigm; benchmarked alongside RNA-FM / RiNALMo on structure probes.
- Common theme: single-nucleotide tokens, transformer encoder, MLM pretrain; structure emerges implicitly in attention maps / embeddings.

### RNAErnie / ERNIE-RNA
- Motif-aware multi-level masking (nucleotide, subsequence, motif levels) encodes a biological prior during pretraining (RNAErnie).
- ERNIE-RNA: structure-prior attention bias — attention maps biased toward base-pairing geometry during pretraining, moving it from pure sequence-only toward structure-aware.
- Improves downstream secondary-structure task performance vs vanilla MLM baselines.

### BigRNA (Celaj2023)
- Transformer foundation model adapted from Enformer (Avsec2021); input DNA → output 128 bp tissue-specific RNA-seq + RBP + miRNA binding tracks.
- Pretraining corpus: GTEx V6, 70 individuals, 2,956 RNA-seq samples across 51 tissues; dual tracks (coverage avg-pool, junction sum-pool at 128 bp); RNA-seq realigned to each haplotype.
- 693 RBP + miRNA output heads; ensemble of 7 models.
- Fine-tuning: 223 ENCODE eCLIP datasets (150 RBPs, K562/HepG2) (VanNostrand2020); miRNA CLIP-seq from 12 cell lines; 10-epoch last-layer + 30-epoch full-model schedule.
- Downstream performance (non-structural): tissue expression r=0.47–0.77 (mean 0.70); RBP binding > DeepRiPe on all 142 shared datasets; miRNA median AUC 0.84 > TargetScan; 3' UTR pathogenic variant AUC 0.95; exon-skipping AUC 0.89 > SpliceAI 0.80; eQTL AUC 0.74 > Enformer 0.70.
- Zero-shot therapeutic design: N-mask SBO target → recovered Nusinersen in top 3/437 for SMN2 exon 7; splice-switching SBO r=0.41–0.77 across 15 exons / 620 SBOs; expression-increase SBO via SmoothGrad inhibitory score (PON1 AUC 0.818).
- NOT a secondary/tertiary structure predictor: outputs coverage/junctions + RBP/miRNA peaks, not base pairs or 3D coords; captures structure indirectly via RBP specificity (Celaj2023).
- Limitations: 128 bp output resolution; only 70 individuals; weak individual-level differentiation (Huang2023; Sasse2023); not (yet) open as of 2023 preprint.

## Structure-aware pretraining

### OmniGenome
- Bidirectional Seq2Str and Str2Seq pretraining: model learns to predict secondary structure from sequence AND sequence from structure.
- Explicitly structure-aware: secondary structure labels (dot-bracket) used during pretraining, not just at fine-tuning.
- Contrasts sharply with RNA-FM / RiNALMo / AIDO.RNA, which only see sequence.

### Tokenization and architectural variants
- Most LMs use single-nucleotide tokens; dual-tokenization (BiRNA-BERT) and convolutional long-sequence encoding (lncRNA-BERT) are emerging alternatives.
- Motif-level masking (RNAErnie) encodes biological priors; underexplored axis of design.

## Supervised 3D structure predictors (non-LM or LM-conditioned)

### RhoFold+ / DeepFoldRNA / AlphaFold3
- RhoFold / RhoFold+: MSA-dependent 3D predictor; consumes RNA-FM embeddings as auxiliary features (Chen2022).
- DeepFoldRNA: AlphaFold-style architecture transferred to RNA; MSA-heavy.
- AlphaFold3: reduces MSA emphasis in favor of pair representation + ligand/biomolecule handling; empirically MSA still matters for RNA (open question whether AF3 maintains accuracy without deep MSA).
- Shared limitation: scarce RNA 3D training data (~few thousand PDB entries) bottlenecks performance; SS F1 and 3D RMSD remain worse than protein equivalents.

### LM-conditioned generative structure models
- RNADiffFold: diffusion model conditioned on RNA-FM embeddings for secondary-structure generation.
- Demonstrates LM embeddings can serve as structure-informative conditioning signal even when the LM was never trained on structure.

## Cross-cutting observations

- LM integration consistently improves structure prediction across architectures, especially for sequences with shallow MSAs (Wang2025; Upadhyay2026).
- MSA role is shifting: AF2/RhoFold heavily MSA-dependent → AF3 less so; RNA case still MSA-sensitive empirically.
- Sequence-only FMs (RNA-FM, RiNALMo, AIDO.RNA, BigRNA) learn structure implicitly via attention patterns; structure-aware FMs (OmniGenome, ERNIE-RNA, RNAErnie) inject structural priors during pretraining — the latter tend to outperform on pure SS tasks while the former generalize more broadly (expression, binding, variant effects).
- Interpretability toolkit: GradCAM, integrated gradients, SHAP, attention-weight analysis (Upadhyay2026; Yu2022); PrismNet uses SmoothGrad saliency for RBP-binding motif extraction.

## Delta-TE relevance

- For 3' UTR structural features: BigRNA supplies RBP + miRNA occupancy tracks at 128 bp resolution as feature channels alongside structure probabilities (Celaj2023).
- BigRNA eCLIP-fine-tuned heads (150 RBPs x 2 cell lines) act as structural/binding proxy tracks (Celaj2023; VanNostrand2020).
- Sequence-only LM embeddings (RNA-FM, RiNALMo) can be concatenated to delta-TE input features; structure-aware LMs (OmniGenome) are preferred when downstream head consumes SS directly.
- BigRNA predicts 3' UTR PAS disruption effects — relevant for 3' UTR length / TE coupling (Celaj2023).

## Caveats

- eCLIP fine-tuning dataset for BigRNA is VanNostrand2020 Nature (150-RBP atlas), not VanNostrand2016 (method paper).
- BigRNA not open as of Celaj2023 preprint ("data and code to be made available upon peer review").
- Quantitative SS F1 / 3D RMSD numbers not reported in source contributions for most LMs; gap to be filled from primary benchmarks in later revisions.
