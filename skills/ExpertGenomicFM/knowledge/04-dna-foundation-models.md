# 04 — DNA Foundation Models

> This section catalogues DNA foundation models. Part 4 of 10.

## Taxonomy preamble

- Three dominant paradigms for DNA foundation models:
  - **Encoder-only, MLM (BERT-style)**: bidirectional masked-LM; embeddings used for classification/regression. Examples: DNABERT (Ji2021), Nucleotide Transformer v1/v2 (DallaTorre2024), genomicBERT (Chen2023), DNABERT-2, GENA-LM, BiDNA-BERT (Tahmid2024).
  - **Causal autoregressive (AR)**: decoder-only, next-token prediction; supports likelihood scoring and generation. Examples: HyenaDNA (Nguyen2023), Evo 1 / Evo 1.5 / Evo 2 (Brixi2025).
  - **Supervised multi-task sequence-to-function (not a LM)**: regresses experimental tracks from sequence; no generative capability. Example: AlphaGenome (Avsec2025); related: Enformer, Borzoi, Orca.
- Orthogonal axes: tokenization (single-nt vs k-mer vs BPE/Unigram), species coverage (single genome vs multispecies vs all-domains), context length (512 → 1 Mb → 1 Mtok).

---

## DNABERT (Ji2021)

- Params: ~110M (BERT-base).
- Pretraining corpus: human reference genome only (single species); sequences 5–510 nt; non-overlap split + random sampling; 120k steps, batch 2000.
- Context: 512 tokens (~3 kb at k=6); DNABERT-XL concatenates chunked representations for longer inputs.
- Tokenization: overlapping k-mer, k ∈ {3,4,5,6}.
- Architecture: BERT-base encoder (12 layers, 12 heads, 768 dim).
- Objective: masked-LM.
- Availability: open weights — GitHub `jerryji1993/DNABERT`.
- Downstream results:
  - TFBS on ENCODE 690 ChIP-seq: SOTA mean acc/F1 = 0.918 / 0.919.
  - Splice site (DNABERT-Splice) on adversarial SpliceFinder reconstructed data: MCC 0.871.
  - Promoter prediction (Prom-300, Prom-core, Prom-scan); motif discovery: TOMTOM hits 1595/1999 vs JASPAR 2018.
  - Human → mouse cross-organism transfer beats CNN/CNN+LSTM/CNN+GRU baselines (78 ENCODE mouse datasets).
- Limitations: 512-token ceiling; k-mer blurs single-nt resolution; single-species pretraining.

---

## Nucleotide Transformer v1 / v2 (DallaTorre2024)

- Params:
  - v1: 500M (Human ref), 500M (1000G), 2.5B (1000G), 2.5B (Multispecies).
  - v2: 50M, 100M, 250M, 500M — all Multispecies; up to 1T training tokens.
- Pretraining corpus: (a) human GRCh38 ref; (b) 3,202 human genomes (1000 Genomes); (c) 850 genomes across 11 model organisms + diverse phyla.
- Context: v1 = 6 kb (1000 tokens × 6-mer); v2 = 12 kb (2048 tokens × 6-mer).
- Tokenization: non-overlapping 6-mer.
- Architecture: encoder-only transformer; MLM.
- Compute: 128 GPUs × 16 nodes × 28 days for 2.5B models.
- Availability: open weights via HuggingFace (InstaDeepAI); public `nucleotide_transformer_benchmark` (18 tasks: splicing GENCODE, promoters EPD, histone marks ENCODE, enhancers).
- Downstream results:
  - Fine-tuned Multispecies 2.5B: mean MCC = 0.755 on 18-task benchmark.
  - NT-v2 250M: mean MCC = 0.769 — SOTA with ~10× fewer params than v1 2.5B.
  - 919-way DeepSEA chromatin: matches DeepSEA within ~1% AUC; splicing top-k 95, PR-AUC 0.98 (matches SpliceAI-10k with 6 kb vs 15 kb ctx).
  - Multispecies diversity > 1000G diversity for most human tasks (species variability > individual variability as learning signal).
  - Probing: best performance at intermediate layers, never final layer; IA³ PEFT (0.1% params) beats probing.
  - Zero-shot cosine-similarity of embeddings separates variant severity (stop-gained < missense < intergenic); ClinVar AUC = 0.80 (Multispecies 2.5B).
- Limitations: 6-mer blurs single-nt resolution; 12 kb ctx ceiling; HyenaDNA beats NT on 12/18 tasks with 1500× fewer params on NT's own benchmark.

---

## HyenaDNA (Nguyen2023)

- Params: 1.6M–7M (1500× smaller than NT 2.5B).
- Pretraining corpus: human reference genome only (single genome).
- Context: up to 1,000,000 tokens at single-nt resolution (500× prior SOTA).
- Tokenization: single-nt {A,C,G,T,N}.
- Architecture: decoder-only Hyena stack — implicit long convolution + data-controlled gating; 2–8 layers, width 128–256.
- Objective: AR next-token prediction.
- Training: sequence-length warm-up 64 → 1M; 8× A100 80GB; gradient checkpointing (3× memory reduction at ≥160k); 160× faster than Transformer at L = 1M.
- Availability: open weights (`HazyResearch/hyena-dna`).
- Downstream results:
  - GenomicBenchmarks (8 regulatory datasets): SOTA on 7/8; +20 pts on human enhancer identification (Cohn, Ensembl).
  - NT benchmark (18 tasks): SOTA on 12/18 with 1.6M params vs NT 2.5B (1500× fewer params, 3200× less data; 1 vs 3202 genomes).
  - DeepSEA 919-multitask: competitive with BigBird (110M) at 7M / 1 kb ctx or 3.5M / 8 kb ctx; TF AUROC 96.4, DHS 93.0, HM 89.3.
  - Species classification (5-way, 1M ctx): 99.5% top-1 — task unreachable by Transformer at ≥250k.
  - Biotype embedding F1 (10 classes): 72.0 vs DNABERT 64.6, NT 500M 66.5.
- Novel capability: first **in-context learning** in genomics — soft-prompt tokens (2–32k tuneable) injected into input enable new-task adaptation without weight updates.
- Limitations: single-genome pretraining reduces generalizability; AR → no bidirectional embeddings (partially compensated by Hyena's global receptive field per layer); small size may underfit.

---

## genomicBERT (Chen2023)

- Params: 89.2M (lighter than DNABERT 110M, DNABERT-2 117M).
- Pretraining corpus: human GRCh38, all 24 chromosomes (Ensembl release 76).
- Context: 256 Unigram tokens ≈ 1,400 nt; ALiBi enables longer fine-tuning.
- Tokenization: Unigram SentencePiece (probabilistic subword); vocab 4,096; max token length 16 (most 5–9 bp).
- Architecture: MosaicBERT (ALiBi, FlashAttention, GLU, bfloat16 LN).
- Training: MLM, 10% mask; 10k steps on 4× NVIDIA A10G (48 vCPU / 192 GiB), 15 h total — smallest pretrain compute vs DNABERT-2 (500k steps), GenaLM (1–2M).
- Availability: open — `genomeNLP` conda package + Git.
- Downstream results (vs DNABERT-2, GenaLM on 5 classification tasks):
  - Human TFBS+mRNA: acc / F1 / MCC = 0.98 / 0.98 / 0.96 (DNABERT-2 0.99/0.99/0.99; GenaLM 0.51/0.39/0.06).
  - Human lncRNA+mRNA: 0.87 / 0.87 / 0.49 (DNABERT-2 0.95/0.95/0.91).
  - Mouse TFBS: 0.96 / 0.96 / 0.90.
  - Fruit fly transcripts: 0.99 / 0.99 / 0.97.
  - Bacterial promoters (E.coli RegulonDB): 0.79 / 0.79 / 0.48 (tied DNABERT-2 in acc).
- Strengths: cross-species transfer without species-specific pretraining; interpretable token attribution overlaps known motifs (TATA, Pribnow, miRNA seed).
- Limitations: generally below DNABERT-2 (esp. lncRNA); Unigram tokens not frame-aligned for codons.

---

## BiDNA-BERT (Tahmid2024)

- DNA adaptation of the dual-tokenization BiRNA-BERT recipe.
- Comparable to DNABERT-2 performance with ~66× less compute.
- Empirical argument that dual pretraining transfers across nucleic-acid domain.

---

## Evo 2 (Brixi2025)

- Params: 7B (2.4T tokens) and 40B (9.3T tokens); also 1B base (1T tokens, 8192 ctx). Also benchmarked: Evo 1, Evo 1.5.
- Pretraining corpus: **OpenGenome2** — 8.84 trillion nucleotides, curated from all domains of life:
  - 113,379 prokaryotic genomes (GTDB 220.0, 357 B nt).
  - 15,032 eukaryotic reference genomes (6.98 T nt; mash-dereplicated at 1-ANI < 0.01).
  - 854 B nt metagenomic.
  - 32,240 organelle genomes (17,613 mitochondria, 12,856 chloroplasts, plastids, apicoplasts; 2.82 B nt).
  - 602 B nt eukaryote "genic windows" (5 kb around each exon, merged, split on N runs, min 1 kb).
  - mRNA + ncRNA transcripts from Ensembl / Rfam / RNAcentral (mmseqs clustered at 90%).
  - EPDnew eukaryotic promoters (−499/+100 around TSS) across 15 organisms.
  - Excluded: all eukaryote-infecting viruses (biosecurity; verified by high perplexity on held-out viral seqs).
- Context: up to 1,000,000 tokens at single-nt resolution; needle-in-haystack retrieval validated at 1M.
- Tokenization: byte-level single-nt (A/C/G/T + specials).
- Architecture: StripedHyena 2 multi-hybrid — Hyena-SE (inner-filter 7) + Hyena-MR (inner-filter 128) + Hyena-LI + self-attention with RoPE (details in §02).
- Training:
  - Loss: reweighted cross-entropy, repetitive regions × 0.1.
  - Phase 1 (pretraining): 1024 ctx × 6.6T tokens (40B) → 8192 ctx × 1.1T tokens (40B) / 2.1T (7B).
  - Phase 2 (midtraining): stage-wise ctx extension 32k → 65k → 131k → 262k → 524k → 1M; RoPE base-freq × 10 per doubling; 50–200 B tokens/stage; 600 B total for 40B, 300 B for 7B.
  - Infrastructure: Savanna (DeepSpeed + GPT-NeoX + Transformer Engine); FP8 linear + RMSNorm; 3D mesh (data + tensor + context) parallelism with ZeRO-3.
- Availability: fully open — weights, training code, inference code (Vortex), full OpenGenome2 dataset. Estimated 2.25 × 10²⁴ FLOPS (one of the largest fully-open models across all fields; larger than OLMo 2, Falcon 180B).
- Downstream results:
  - Zero-shot VEP: SOTA on noncoding ClinVar SNVs and non-SNVs, splice-altering variants (SpliceVarDB exonic + intronic), BRCA1 non-coding SNVs; 4th/5th on coding-SNV ClinVar vs AlphaMissense / ESM-1b / GPN-MSA. Best on all non-SNV (indel) categories because competitors cannot score indels.
  - Supervised classifier on layer-selected Evo 2 embeddings: BRCA1 coding-SNV AUROC 0.94 / AUPRC 0.84 — beats AlphaMissense.
  - Exon classifier on Evo 2 embeddings: AUROC 0.82–0.99 across 8 held-out species; beats NT + Evo 1.
  - lncRNA essentiality (5 human cell lines; 46 essential vs 5417 nonessential): substantially outperforms NT and sequence-based baselines.
  - DMS Spearman: competitive with AR protein LMs for bacterial + human proteins; SOTA for ncRNA fitness.
  - mRNA stability: Evo 2 likelihood negatively correlates with mRNA decay rate (40B > 7B); only DNA model tested with this property — directly relevant to delta-te.
  - mRNABench (per Group D): Evo 2-7B tops overall z-score across mRNABench tasks.
  - Mechanistic interpretability: Batch-TopK sparse autoencoders at layer 26 recover features for exons, introns, splice boundaries (f/1050 first bp post-intron, f/25666 last bp pre-intron, f/28339 introns, f/15680 coding), TF motifs (f/24278 frameshift-sensitive), prophages (f/19746), α-helices, β-sheets, tRNA, rRNA, ORFs. Features generalize to woolly mammoth genome (OOD).
- Generative capability: covered in §09.
- Limitations: no eukaryote-infecting viruses (by design); 40B pretrain cost ≫ any other DNA LM; population-scale human variation not explicitly modeled (multi-species used as proxy).

---

## AlphaGenome (Avsec2025)

- Not a language model — supervised multi-task sequence-to-function.
- Params: not disclosed; trained on 8 interconnected TPUv3 devices via sequence parallelism.
- Training data: human (hg38) + mouse (mm10) references; 4-fold CV intervals (1 Mb each); experimental targets from ENCODE, GTEx, FANTOM5, ChIP-atlas, 4D Nucleome.
- Context: 1 Mb DNA input (covers 99% of validated enhancer-gene pairs within 1 Mb).
- Output: 5,930 human + 1,128 mouse tracks across 11 modalities:
  - RNA-seq (667 / 173, 1 bp), CAGE-seq (546 / 188, 1 bp), PRO-cap (12 / 0, 1 bp), DNase (305 / 67, 1 bp), ATAC (167 / 18, 1 bp), Histone ChIP-seq (1116 / 183, 128 bp), TF ChIP-seq (1617 / 127, 128 bp), Splice sites (4 / 4, 1 bp), Splice junctions (734 / 180, 1 bp), Splice site usage (734 / 180, 1 bp), Contact maps (28 / 8, 2048 bp).
- Architecture: U-Net (conv encoder → transformer → conv decoder) + task-specific output heads; RoPE in transformers; 2D embeddings at 2048 bp for contact maps; splice junction head combines 1D donor/acceptor embeddings.
- Training: 2-stage — pretraining (4-fold CV → fold-specific models + all-folds teacher) + distillation (student learns all-folds teacher ensemble on augmented + mutated sequences). Distilled student = single H100, <1 s per variant.
- Benchmark results:
  - Genome track prediction: SOTA on 22/24 evaluations vs Borzoi, Enformer, Orca, ChromBPNet, ProCapNet, SpliceAI, DeltaSplice, Pangolin.
    - RNA-seq gene-level LFC: +17.4% vs Borzoi.
    - Contact map cell-type specificity: +42.3% vs Orca.
    - ATAC +8% / DNase +19% total counts Pearson r vs ChromBPNet.
  - VEP: SOTA on 24/26 evaluations.
    - eQTL sign prediction: +25.5% vs Borzoi (auROC 0.80 vs 0.75).
    - sQTL causality, enhancer-gene linking, APA/paQTL, caQTL sign: all SOTA or tied.
    - ClinVar splicing: deep-intronic / synonymous auPRC 0.66 (Pangolin 0.64); splice region 0.57 vs 0.55.
  - At 90% eQTL sign-accuracy threshold: recovers 41% of GTEx eQTLs (Borzoi 19%).
- Limitations: supervised → bounded by availability of experimental tracks; cannot generate sequences; mouse coverage sparser (1128 vs 5930); no explicit 5'UTR / translation efficiency modeling; beaten on MFASS splicing (Pangolin) and one ClinVar category.

---

## Cross-domain models benchmarked on DNA (noted for completeness)

- **OmniGenome** (Yang2025): RNA-only pretraining, 186M params, yet outperforms DNABERT-2, NT-v2, Agro-NT (1B) on plant DNA tasks (PGB, GB, GUE). Argument: structure-aware pretraining transfers across genome and nucleic-acid type.
- **MRM-BERT** (Wang2024): uses DNABERT (Ji2021) as backbone for RNA-modification prediction; authors add a CNN tower with hand-crafted RNA features to compensate for DNABERT's lack of RNA-specific signal — example of DNA-FM limits on RNA tasks.
- **mRNABench baselines** (Group D): evaluates Evo1/1.5/2 (1B, 7B), HyenaDNA (t-16k, m-160k, m-450k, s-32k), NT (v2-50/100/250/500M; 500M-human-ref; 500M-1000g; 2.5B-1000g; 2.5B-multi), DNABERT-2, DNABERT-S. Evo2-7B tops overall z-score; genome-only DNA models (intergenic/intronic-heavy) significantly underperform mRNA-trained models on mRNA tasks (Welch's t significant, Figure 4).

---

## Comparative summary

- **Context length**:
  - DNABERT 512 tok (~3 kb); NT-v1 6 kb; NT-v2 12 kb; genomicBERT ~1.4 kb (ALiBi-extendable); HyenaDNA 1M nt; Evo 2 1M nt; AlphaGenome 1 Mb (fixed).
  - Long-context frontier (≥1M) held by HyenaDNA (AR, small) and Evo 2 (AR, large); AlphaGenome reaches 1 Mb via fixed supervised architecture rather than extrapolable LM.
- **Generative capability**:
  - AR models (HyenaDNA, Evo 1/1.5/2): sample new sequences, score likelihoods, support zero-shot VEP via likelihood ratio and indel scoring.
  - Encoder MLMs (DNABERT, NT, genomicBERT): embedding/fine-tuning only; limited likelihood scoring; no unconstrained generation.
  - AlphaGenome: not generative; predicts tracks only.
- **Scaling behavior**:
  - Parameter axis: HyenaDNA shows ~1500× fewer params can match NT on fine-tuned tasks — architecture + single-nt resolution compensates.
  - Data-diversity axis: NT Multispecies 2.5B > NT 1000G 2.5B on most human tasks — species diversity > intra-species diversity.
  - Context axis: HyenaDNA shows monotonic perplexity gains with longer ctx; NT argues longer perception field can degrade on short-range tasks — reconcilable by task scale (short fine-tuning vs long-range zero-shot).
  - Full-scale axis: Evo 2 40B improves over 7B on mRNA stability correlation, DMS, and interpretability features — no evidence of scaling saturation yet at 9.3T tokens, 40B params.
  - Benchmark dependence: no single "best" DNA LM — NT-v2 250M on NT-18; HyenaDNA 1.6M on 12/18 NT-18 + species classification; AlphaGenome on tracks + VEP; Evo 2 on generative + zero-shot indel VEP + mRNABench.
