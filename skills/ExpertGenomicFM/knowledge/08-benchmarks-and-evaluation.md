# 08 — Benchmarks and Evaluation

Consolidated catalogue of benchmarks and evaluation protocols used for nucleotide foundation models. Grouped by benchmark. Part 8 of 10.

## DNA-centric benchmarks

### Nucleotide Transformer benchmark (NT-18)
- 18 curated tasks (Dalla-Torre2023); de facto community standard for every subsequent DNA LM (DNABERT-2, HyenaDNA, GenaLM, Evo2 uses subset).
- Task families: splice (GENCODE), promoter (EPD), histone (ENCODE), enhancer.
- Extended NT suite: chromatin 919-task (DeepSEA), canonical splice (SpliceAI 15kb), DeepSTARR *Drosophila* enhancers, variant prioritization (eQTLs GRASP, meQTLs, ClinVar, HGMD) (Dalla-Torre2023).
- Metric: accuracy/MCC per task, averaged.
- Known issue: small effect sizes between top models; many tasks near-saturated.

### GenomicBenchmarks (Gresova2022)
- 8 regulatory-element classification tasks: mouse enhancers, coding vs intergenomic, human vs worm, enhancers Cohn, enhancers Ensembl, regulatory, non-TATA promoters, OCR.
- Short sequences (200–500 nt) — no long-range context signal.
- Metric: accuracy.
- Known issue: length ceiling makes it uninformative for long-context models (HyenaDNA, Evo).

### DNABERT original suite (Ji2021)
- Promoter (EPDnew; TATA/non-TATA; prom-300 + prom-scan + prom-core), TFBS (ENCODE 690 ChIP-seq; p53 family polysemy test), splice sites (SpliceFinder reconstructed), functional variants (dbSNP ∩ ClinVar/GRASP/GWAS), mouse ENCODE 78 ChIP-seq cross-organism.
- Metric: accuracy, F1.
- Known issue: TFBS 690 has well-known overlap/leakage between ChIP-seq peaks across factors.

### HyenaDNA-introduced tasks (Nguyen2023)
- Species classification: 5-way, 1M-nt inputs — tests long-range context.
- Biotype classification: 10 Ensembl classes, F1 metric.

### Evo 2 evaluation suite (Brixi2025)
- Variant effect: ClinVar SNVs/non-SNVs (coding + noncoding), SpliceVarDB (exonic/intronic), BRCA1 saturation mutagenesis (Findlay2018), BRCA2 saturation (Huang2025).
- DMS assays: prokaryotic + eukaryotic proteins, ncRNAs.
- Gene essentiality: bacterial + phage (Zhang2004, Piya2023); lncRNA essentiality (Liang2024, 5 human cell lines).
- mRNA decay rate (human).
- Needle-in-haystack retrieval (synthetic, 1M ctx) — tests context utilization.
- Genome generation: mtDNA completeness via MitoZ, *M. genitalium* HHpred vs Pfam, *S. cerevisiae* chr III.
- Metric: zero-shot likelihood ratio (AR model) for variant tasks.

### AlphaGenome evaluation suite (Avsec2025)
- 24 genome track tasks: RNA-seq, CAGE, PRO-cap, DNase, ATAC, histone ChIP, TF ChIP, splice sites/usage/junctions, contact maps.
- 26 VEP tasks: fine-mapped eQTL sign/causality/coefficient (GTEx), sQTL fine-mapped, paQTL, caQTL/dsQTL, ClinVar splicing, MFASS MPRA, ENCODE-rE2G CRISPRi enhancer-gene, TAL1 oncogene locus, GWAS credible set coverage via Open Targets.
- Metric: track-level direct deltas; sign/coefficient agreement for VEP.

### Cross-cutting DNA observations
- Variant-effect prediction (ClinVar, GTEx eQTL/sQTL, BRCA1/2) is the dominant downstream metric for modern DNA LMs.
- Zero-shot (no training on variant labels) increasingly valued: likelihood ratio for AR (Evo 2, HyenaDNA), cosine/loss-based embedding distance for MLM (NT, DNABERT), direct track deltas for supervised (AlphaGenome).

---

## RNA-centric benchmarks

### bpRNA-TS0 secondary structure
- Metric: F1.
- Ranking: AIDO.RNA 0.783 > RiNALMo 0.747 > RNA-FM 0.676 ≈ UFold 0.654 > BiRNA-BERT ~0.701 (different split) > RNAErnie 0.622.

### ArchiveII600 secondary structure
- Ranking: RNA-FM 0.941 (E2Efold-style split — train overlap), RNAErnie⁺ 0.875.
- Inter-family (homology-aware) F1: RiNALMo 0.72 avg, AIDO.RNA 0.733.
- Known issue: only RiNALMo and AIDO.RNA convincingly generalize inter-family; RNA-FM fails catastrophically (avg F1 0.31). Standard split has severe family leakage.

### MRL — Sample2019 Human7600 (5'UTR MPRA)
- Metric: R².
- Ranking: AIDO.RNA = RiNALMo 0.86 (tied SOTA), Uni-RNA 0.85, RNA-FM 0.79.

### Translation efficiency (Chu / UTR-LM datasets — Muscle/PC3/HEK)
- Ranking (avg across cell lines): AIDO.RNA 0.71 > RiNALMo 0.69 > UTR-LM 0.64 > RNA-FM 0.59 > Optimus 5-Prime 0.38.

### ncRNA Rfam classification (Noviello2020, 88 families)
- Ranking: AIDO.RNA 0.993/0.994 > RiNALMo 0.990/0.987 > Uni-RNA 0.985/0.984 > RNA-FM 0.915/0.959.

### Splice-site — Spliceator GS_1
- Ranking: AIDO.RNA 0.949 ≈ RiNALMo 0.948 > Uni-RNA 0.947 > SpliceBERT 0.943 > Spliceator 0.927 > RNA-FM 0.925.

### Splice-site — BiRNA-BERT dataset (FT/Fish/Fly/Plant)
- BiRNA-NUC 0.993/0.938/0.938 vs RiNALMo 0.974/0.958/0.953 — RiNALMo better average.
- Conflict: BiRNA-BERT (BPE) wins on miRNA-lncRNA interaction (long-seq, avoids truncation); RiNALMo (1024 fixed context) dominates short-sequence structure tasks. Tokenization choice is task-dependent.

### Cross-species splice (MARS-related)
- AIDO.RNA-1B beats RiNALMo and AIDO.RNA-1.6B (0.967 vs 0.945/0.949) — attributed to pretraining-data alignment (MARS contains DNA fragments resembling splice contexts). Argues for task-aware pretraining data.

### mRNABench (Shi2025) — primary new mRNA benchmark
- Repo: github.com/morrislab/mRNABench.
- Scale: 10 datasets, 59 subtasks, 45 FMs × ~10 seeds × splits = 135k experiments.
- Global (transcript-level) tasks:
  - HL (half-life, 26 662 seqs, max 12 288 nt; Agarwal&Kelley2022 — 66 experiments aggregated).
  - MRL (RCC4/VHL, 10 062 seqs).
  - MRL-HL-Pair (PERSIST-seq synthetic, 203 seqs — low-data regime).
  - GO (11 145 canonical isoforms, 3 ontology subtasks).
  - Prot-Loc (9 767 genes × 12 compartments; Human Protein Atlas).
  - mRNA-Loc-LR (long-read APEX-seq, 10 043 seqs × 3 compartments).
  - mRNA-Loc-SR (short-read, 3 335 seqs × 8 compartments).
- Local (nt-level) tasks:
  - MRL-MPRA (Sample2019, 710 798 seqs × 6 subtasks, 856 nt mean).
  - VEP (TraitGym UTR variants, 4 264 seqs but max 28 227 nt).
  - eCLIP (ENCODE 20 RBPs × 2 cell lines = 40 subtasks, 21 559 seqs, max 205 012 nt).
- Length range: 856 nt → 205 012 nt — exposes chunking-vs-context tradeoffs.
- Six-track embedding: splice + codon positions concatenated via GenomeKit (Orthrus/Agarwal prior work).
- Splitting strategies: random, chromosomal, k-mer-clustered, homology-based (35% paralogy threshold; stringent default).
- Protocol: linear probe on frozen per-nt averaged embeddings, mean over 10 seeds.
- Top results (Table 2):
  - **Evo2-7B** wins overall z-score.
  - **Orthrus** (10M) wins global: HL 0.66, MRL 0.45, MRL-HL-Pair 0.51, Loc-LR 79.5 AUPRC, Loc-SR 76.7 AUPRC.
  - **RiNALMo** wins local: MRL-MPRA Pearson 0.74, eCLIP 47.7 AUPRC.
  - **Helix-mRNA**: VEP 23.2 / MRL-MPRA 0.49 / eCLIP 37.4 / Loc-LR 73.9 / Loc-SR 61.2 / HL 0.40 / MRL 0.24 / Pair 0.26 / Prot-Loc 27.6 / GO 32.0 — middling, not top.
  - **Orthrus+MLM** (joint-objective, 10M, α≈0.9 CL / 0.1 MLM): matches or beats SOTA on 6/10 datasets with 700× fewer params than Evo2-7B. Leads Loc-LR 81.2, Loc-SR 78.9, HL 0.70, MRL 0.46, MRL-HL-Pair 0.63; matches VEP 32.3.
- Compressibility analysis (Shi2025 Fig 5): Huffman per region. CDS codes compress 3'UTR 10% worse, intergenic 14% worse. 3'UTR/intron/intergenic/ncRNA are ~interchangeable grammars. 5'UTR (0.951) and CDS (0.953) are lowest-entropy (most structured). Explains why ncRNA-pretrained models (RNA-FM/RiNALMo) do fine on 3'UTR-like regulation but struggle on CDS tasks.
- Headline finding: "the latest generation of RNA FMs DO outperform simple baselines and supervised CNN on most mRNA tasks" — contrasts with DART-Eval for DNA FMs. Attributed to alternative splicing increasing signal-to-noise in mRNA vs intergenic DNA.

### RGB — RNA Genomics Benchmark (Yang2025)
- Tasks: RNA degradation (RMSE), SNMD (single-nucleotide mutation detection, AUC), SNMR (single-nucleotide mutation repair, F1), Archive2/Stralign/bpRNA SSP F1.
- OmniGenome186M+ SOTA on all 6.

### PGB — Plant Genomics Benchmark (Mendoza-Revilla2023, reported in Yang2025)
- 8 DNA tasks: PolyA, LncRNA, ChromAcc, PromStr, TermStr, Splice, GeneExp, Enhancer.
- OmniGenome186M+ SOTA across the board, beats 1B Agro-NT on all tasks (argues against naive param scaling).

### EternaV2 (Lee2014; used by Yang2025)
- 100 RNA-design puzzles.
- Test-of-record for masked-LM + GA inverse-folding generative eval.

### MultiRM (Song2021; used by Wang2024)
- 12-modification multi-label benchmark, ~300K sites from 20 base-resolution assays.
- "Gold standard" for modification prediction.
- Split rule: CD-HIT non-redundancy at 0.9 cutoff.

### eCLIP 22-RBP + HITS/PAR-CLIP 19-RBP (Yang2024)
- Consolidated from Stražar2016, Van Nostrand2020.
- 3UTRBERT SOTA.

### Modification-site databases (Wang2024, Yang2024)
- m6A-Atlas, m5C-Atlas, RMBase 3.0 — high-confidence modification sites.
- Used by MRM-BERT and 3UTRBERT.

### mRNA localization benchmarks (Yang2024)
- DM3Loc (Wang2021): 6-compartment multi-label.
- RNALocate v2.0 (Cui2022).
- 3UTRBERT SOTA.

---

## Mass-spec / therapeutic mRNA benchmark datasets (used across CodonBERT/HELM/Helix/mRNABERT)

- MLOS Flu Vaccines (Ren2024, CodonBERT paper) — 167 viral mRNAs, HeLa expression.
- iCodon / Diez2022 — 65 357 mRNAs, stability across 4 species.
- Tc-Riboswitches (Groher2018) — 355 synthetic riboswitches.
- mRFP (Nieuwkoop2023) — 1 459 variants in *E. coli*.
- SARS-CoV-2 Vaccine Degradation (Leppek2022).
- Optimus 5-Prime (CastilloHair2024, orig. Sample2019) — 280k MPRA 5'UTRs.

Conflicting rankings / harmonization notes:
- mRFP: HELM-CLM 0.849 vs Helix-mRNA 0.86 (HELM's own XE-MLM variant) vs mRNABERT 0.89. Same 70/15/15 seed-averaged protocol; ordering mRNABERT > Helix ≈ HELM.
- MLOS: HELM-MLM 0.701 vs Helix-mRNA 0.79. Helix wins despite fewer params.
- iCodon: HELM 0.529 vs Helix 0.52 — tie.
- mRNABench puts Helix-mRNA mid-pack on transcript-level tasks while Helix's own paper reports SOTA. Resolvable: mRNABench uses linear probing on frozen per-nt averaged embeddings; Helix paper fine-tunes last 2 layers. Frozen-representation probing is a harder test that favors bigger models (Evo2); small-param models need fine-tuning to shine.
- mRNABench vs mRNABERT on full-length TE/half-life: mRNABERT claims Spearman 0.81 on human TE; mRNABench's HL (separate Agarwal2022 half-life) best is Orthrus+MLM Pearson 0.70. Not directly comparable metrics/datasets.

---

## Cross-cutting evaluation issues

- **Data leakage / homology**: RNA-FM's ArchiveII600 0.941 vs inter-family 0.31 shows how random splits mask family memorization. Homology-aware (RiNALMo, AIDO.RNA) or paralogy-threshold splits (mRNABench 35%) are the stringent defaults.
- **Linear probe vs fine-tune**: Disagrees by an order of parameters. Frozen probing favors larger models (Evo2); last-layer fine-tuning favors small models tailored to the task.
- **Metric comparability**: Pearson vs Spearman vs R² used interchangeably across papers; half-life vs TE vs decay rate datasets often confused.
- **Negative controls largely absent**: Few benchmarks include shuffled-sequence or length-matched random-seq negative controls.
- **Tokenization-task interaction**: BPE helps long-seq tasks (miRNA-lncRNA interaction, BiRNA-BERT); single-nt helps short-seq structure (RiNALMo). Benchmarks rarely stratify results by sequence-length bin.
- **Critical gap for delta-te**: None of the above benchmarks measure **translation efficiency** directly. Delta-te must either create one or piggyback on Boshar2025 / mRNABench HL+MRL as proxies.
