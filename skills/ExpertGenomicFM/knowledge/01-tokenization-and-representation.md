# 01 — Tokenization and Representation

This section covers tokenization and representation strategies for nucleotide foundation models. Part 1 of 10.

## Single-nucleotide (1-mer, character-level)

- Vocab: {A,C,G,T} (+ N, sometimes U for RNA) plus specials {CLS, SEP, PAD, MASK, UNK}; typical size 4–16.
- Pros: maximal resolution, no information leakage, SNP/indel preserved, no OOV, simplest to train; no human bias baked in (Eapen2025, Bai2024, Nguyen2023).
- Cons: longest sequences → transformer quadratic-attention bottleneck; fails to capture higher-order motifs; "CT's performance steadily decreased with increasing sequence length" (Eapen2025).
- Empirical anchor — Bai2024 Table 3 (same backbone, 100k steps): **1-mer = 75.07 NT / 88.56 GB, the BEST rule-based tokenizer**, beating 6-mer overlap (74.35/88.55), 6-mer non-overlap (67.65/86.83), and BPE-4096 (74.96/87.30). "Single nucleotide tokenization performs best, possibly because it doesn't incorporate human biases" (Bai2024).
- Models using 1-nt: HyenaDNA (Nguyen2023), Caduceus, Evo/Evo 2 (Brixi2025), AlphaGenome (Avsec2025, base-pair input → U-Net downsamples internally to 1/128/2048 bp), RNA-FM (Chen2022, {A,U,C,G,N}, dim 640), RiNALMo (Penic2025, full IUPAC + inosine "I", U→T), AIDO.RNA (Zou2024, U→T, vocab 16), RNAErnie (Wang2024, + [IND] + RNA-type stop-word tokens), ERNIE-RNA (Yin2024, + hard-coded AU/CG/GU pair-wise attention bias on layer 1), OmniGenome (Yang2025, + dot-bracket `(` `)` `.` as first-class tokens, RoPE, 4096 nt), BioToken-Base (Medvedev2025), ChaRNABERT EM baseline (MoralesPastor2024), PatchDNA input layer (DelVecchio2025).
- Evo 2 specifics: byte-level, intra-contig `@`, cross-contig `#`, lowercase for repetitive regions (first 3T tokens), phylogenetic-tag tokens during midtraining, loss masks special tokens (Brixi2025).

## Fixed k-mer, overlapping (stride = 1)

- Vocab = 4^k + 5 specials; typical k ∈ {3,4,5,6}.
- Pros: captures k-nt context, preserves per-position granularity.
- Cons: **information leakage in MLM** — adjacent tokens share k−1 nt, so a masked k-mer is trivially inferable from neighbours; inflates search space; "does not offer substantial benefits over single nucleotide" (Bai2024, Eapen2025).
- DNABERT (Ji2021): 4 variants DNABERT-3/4/5/6; k=6 reported best; vocab = 4^6 + 5 specials.
- MRM-BERT (Wang2024): 3-mer sliding, 101-nt window → 99 tokens; DNABERT vocab; 15% mask at fine-tune.
- Empirical: 6-mer overlap = **74.35 NT / 88.55 GB** — worse than 1-mer (Bai2024 Table 3).

## Fixed k-mer, non-overlapping (stride = k)

- Vocab = 4^k + specials; compresses sequence by k×.
- Cons: arbitrary boundaries split motifs; **extreme indel fragility** — a single-nt indel frame-shifts the entire downstream token stream (Eapen2025, Bai2024, DelVecchio2025).
- Nucleotide Transformer v1/v2 (Dalla-Torre2024): non-overlapping 6-mer; NTv1 1000 tokens ≈ 6 kb; NTv2 12 kb; performance drops for >12 kb due to quadratic attention.
- 3UTRBERT (Yang2024): tested k ∈ {3,4,5,6} on 3'UTR; **k=3 best** (AUROC 0.8364 on eCLIP fine-tune); masks **contiguous k-length spans** to prevent trivial leakage; 510 nt window, emb dim 768.
- Empirical: 6-mer non-overlap = **67.65 NT / 86.83 GB — WORST scheme tested** (Bai2024 Table 3).

## Codon / triplet (k=3 non-overlapping with biological rules)

- HELM (YazdaniJahromi2024): codon vocab = 64 + {start, stop, PAD, MASK, UNK}; justified by (i) direct AA mapping, (ii) wobble handling, (iii) empirical wins. Table A.4.2 ablation: codon beats nt on Ab1 (0.747 vs 0.699), MLOS (0.654 vs 0.528), Tc-Riboswitches (0.570 vs 0.533); **exception: mRFP where 6-mer (0.857) > codon (0.754)**. Codon tokens → 444 tokens for 1332-nt sequences.
- Genomic Tokenizer / GT (Eapen2025): k=3 with biology rules — anchor at ATG, SEP at TAA/TAG/TGA, UNK post-stop, resume at next ATG; 64 codons collapsed via synonymy → ~21 AA + start/stop + 6 specials; reading-frame aware; robust across 512–4096 bp vs CT's length-decay; token count ordering CT > GT > BPE (Fig. 1A); loses nt-level outputs (3× reduction).
- CodonBERT (Li2023), CaLM (Outeiral & Deane 2024), mRNA-FM: CDS-only codon baselines; cannot natively handle UTRs or non-triplet regions.
- Cost: splits UTRs awkwardly; loses per-nt output resolution.

## Hybrid / region-conditional codon schemes

- Helix-mRNA (Wood2025): every base A/C/U/G as individual integer **+ special "E" at each codon boundary** → keeps nt resolution for UTRs/structure while signalling triplet structure in CDS; max 12 288 tokens (6× HELM).
- mRNABERT (Xiong2025): **dual tokenization per-region** — nt tokens for 5'UTR/3'UTR, codon tokens for CDS; ORF boundaries from NCBI ORFfinder + 40% CDS-length filter; vocab = 64 codons + 5 nt (A,T,C,G,N) + {MASK,PAD,UNK,CLS,SEP}; ALiBi enables 1022 pretrain → 3066 inference tokens.
- Justification (Shi2025 mRNABench Huffman analysis): 5'UTR (ratio 0.951) and CDS (0.953) have distinct statistical grammars; a CDS-derived code is 10%/14% less efficient on 3'UTR/intergenic; 3'UTR/intron/intergenic/ncRNA grammars interchange <5% loss — empirical basis for region-conditional tokenizers.

## Byte-Pair Encoding (BPE) and Unigram / SentencePiece

- Data-driven, variable-length merges of frequent pairs; typical vocab 2048–32768.
- Pros: compresses sequence; captures frequent motifs; widely used (DNABERT-2 vocab 4096, GENA-LM, MistralDNA).
- Cons: vocab fixed at tokenizer-training time and not biologically meaningful (Bai2024); "BPE-tokenized models have shown poor performance on character-level tasks... particularly relevant in DNA, where single-nucleotide variants are critical" (DelVecchio2025); bell-shaped token-length distribution biased by corpus frequency (Bai2024 Fig. 4); computationally expensive vocab training; larger vocab → more embedding params (Eapen2025).
- Empirical: BPE-4096 = **74.96 NT / 87.30 GB** — competitive but below learnt and 1-mer (Bai2024); BPE-2048 best in Eapen2025's task (but unfair vs smaller vocabs); MLM accuracy on BPE is lowest due to largest search space.
- genomicBERT (Chen2023): **Unigram** (SentencePiece), vocab 4096, max token 16 bp, most tokens 5–9 bp; chunk 1400 nt to fit seq-len 256; **mask rate 10%** (vs 15% in DNABERT-2/GenaLM); RC augmentation. Caveat: Unigram tokens do not align to codon boundaries.
- BiRNA-BERT (Tahmid2024): **dual NUC + BPE** trained simultaneously (30% NUC mask + 30% BPE mask); BPE vocab 4096 on RNAcentral + RefSeq mRNA; average BPE length ≈ 6.08 nt; information-theoretic H(BPE)/H(NUC) ≈ 0.7514 → BPE lossy but ~6× length. At inference: NUC for short seqs, BPE for long seqs (length threshold tied to MAX_TOKENS). Explicitly rejects k-mer on sample-efficiency grounds citing DNABERT-2.

## Biologically-informed special tokens (BioToken family)

- BioToken (Medvedev2025): vocab 23 = {A,C,G,T} + variant marks {Ǎ,Č,Ǧ,Ť} + GENCODE annotation tokens {[START_CDS], [END_CDS], [START_TRANSCRIPT], [END_TRANSCRIPT], [START_EXON], [END_EXON]} + {CLS,SEP,UNK,PAD,EOS,BOS,SPECIAL,D,N}.
- Three variants: **Base** (nt only), **Variant** (+ diacritic variant tokens), **Annotation-Variant** (+ GENCODE v38 annotations).
- Preserves single-nt resolution AND injects SNV/indel signal and regulatory boundaries inline.
- Ablation (Medvedev2025 Fig. 5a): removing annotation tokens hurts eQTL/sQTL/expression by 5–10% AUROC; removing variant tokens hurts Coding Pathogenicity and Common-vs-Rare most. ACGT-only baseline (same params, same 333B tokens) consistently worst → **annotations drive BioFM's gains over Evo2-7B at 1/26× params**.
- RC handling: 50% RC augmentation; strand-specific annotations flipped only for forward strand; at eval, decoder-only model averages forward-upstream + RC-downstream for variant-centered representation.
- Cost: requires high-quality annotations (GENCODE) — "may not be equally available across all organisms" (Medvedev2025).
- RNAErnie (Wang2024): biological RNA-type stop-word tokens (miRNA, lnRNA, mRNA, etc.) appended after [IND]; learned during pretraining, predicted at fine-tuning.

## Structural-label extension (OmniGenome)

- Yang2025: `{A,T,C,G,U,N, (, ), .}` — dot-bracket secondary-structure symbols are first-class tokens alongside bases → fine-grained per-base structure labels; RoPE; 1024 pretrain / 4096 fine-tune.
- Authors reject k-mer/BPE for fine-grained tasks (SSP, single-nt mutation): "FM performance highly depends on the tokenization resolution" (Yang2025).

## Model-learned tokenization

- **MxDNA (Bai2024)**: gradient-descent-learned adaptive tokens. Sparse Mixture-of-Convolution-Experts (10 experts, kernels 1..10) + deformable convolution + 1D non-max suppression + jitter noise (scores × U[0.99,1.01]). Replaces 5th transformer block of NTv2-100M, no extra compute.
  - Properties: **discontinuous** (deformable offsets), **overlapping** (basic units reused), **ambiguous** (jitter → two near-identical tokenizations per pass), **adaptive** (length distribution roughly uniform, not bell-shaped).
  - Context alignment: cross-attention maps token output back to single-nt queries for MLM at nt resolution.
  - Empirical (Bai2024 Table 3): **learnt = 77.52 NT / 88.89 GB — best tokenizer**. On NT (Table 2): 78.14 avg (best on 10/18), +1.48 over DNABERT-2 BPE. On GB: 89.13, +0.84 over DNABERT-2.
  - Component ablation (Table 4): 1-mer 75.07 → +MoCE 77.00 → +deformable 77.35 → +jitter 77.52.
  - Limitation: no output-length reduction → still O(L²) attention; no long-range eval.

- **PatchDNA (DelVecchio2025)**: BLT-inspired, vocab-free, variable-length patches.
  - Mechanism: binary boundary vector b ∈ {0,1}^n from g_p(x) > θ_p. Three scoring options: entropy (BLT), **PhyloP conservation score** (novel), fixed size.
  - Avg patch ≈ 20 nt at θ_p = 95th percentile PhyloP; max cap 128 (PatchDNA-19M) or 1024 (PatchDNA-7M).
  - Architecture: small local encoder (sliding-window + cross-attn, patches=queries over nt K/V) → deep latent global transformer (patch-level) → small local decoder (nt=queries over patch K/V) → per-nt LM head. Bulk compute on compressed patch sequence; single-nt output preserved.
  - **Re-patching**: boundaries swappable post-pretraining (e.g., DNase-seq for cell-type tasks, cCRE for CAGE) with no retraining.
  - Empirical: 19.2M PatchDNA beats NT-MS-500M on NT, BEND (3/4), DART-Eval (mean rank 2/5); 7.7M PatchDNA-7M beats HyenaDNA & Caduceus on 114 kb CAGE; DNase-aware re-patch lifts K562 Pearson 0.754→0.828; handles 131 kb context — "first transformer-based DNA LM capable of efficiently handling such long sequences at scale."
  - Ablation (Table 12/A.4): conservation > entropy > fixed; PhyloP-as-feature alone is weaker than PhyloP-for-boundaries → **patching ACTION extracts richer representation than the score itself**.
  - Cost: external PhyloP (entropy/fixed fallback works).

- **ChaRNABERT GBST (MoralesPastor2024)**: char-level + Gradient-Based Subsequence Tokenization (Tay2022), learnt soft pooling over block sizes 1..M at single-nt resolution.
  - Mechanism: for position i, block size b ∈ [1,M], offset o ∈ [0,b-1], sum-pool nt embeddings → X_{b,i,o}; scoring net F_R → p_{b,i,o}; softmax → P_i; position-wise pseudo-self-attention refines P; final embedding = weighted sum.
  - Critical deviation: **downsampling removed** — single-nt resolution retained "highly desirable for several downstream applications".
  - Offsets enumerated as sliding windows "to model the equivalent of open reading frames" → reading-frame awareness without hard-coded codons.
  - Vocab = 4 nt; complexity lives in learnt block selection.
  - Empirical (BEACON): CRB-50M ties/beats RiNALMo-650M on most tasks at ~13× fewer params; best on SSI, DMP, APA; within a point on SSP.
  - Scaling: 5M → 100M models show U-shaped loss vs size, saturation ~30–50M params; context window (2048/4096/8192) effect modest; GBST consistently beats EM at matched params; Chinchilla-style exponents N_opt ∝ C^0.228, D_opt ∝ C^0.772 → **data-optimal regime** (more tokens, smaller model).

## Vocabulary × compression × resolution — summary table

| Scheme | Vocab | Compression | Output nt-res | Biology-informed |
|---|---|---|---|---|
| Single-nt | 4–16 | 1× | yes | no |
| 6-mer overlap | 4096 | ~1× (stride=1) | yes (leakage) | no |
| 6-mer non-overlap | 4096 | 6× | no (per-6mer) | no |
| BPE-2048/4096 | 2048–4096 | ~2–4× (data-dep) | no | no |
| Unigram (genomicBERT) | 4096 | ~5–9× avg | no | no |
| Codon / GT | 64 (~21 eff.) | ~3× | no (per-codon) | yes (central dogma) |
| Helix-mRNA (nt+E) | 5 | ~1× (+separators) | yes | yes (codon boundary) |
| mRNABERT (region dual) | ~70 | ~2× (mixed) | mixed | yes (ORF-keyed) |
| BioToken-AnnVar | 23 | 1× (on nt) | yes | yes (GENCODE + variants) |
| OmniGenome (+struct) | 9+ | 1× | yes | yes (dot-bracket) |
| BiRNA-BERT (dual) | 4 + 4096 | adaptive 1×/6× | both modes | no |
| MxDNA | learned | ~3–5× | yes (cross-attn) | implicit |
| PatchDNA (PhyloP) | none | ~20× (tunable) | yes (local decoder) | yes (conservation) |
| ChaRNABERT GBST | 4 | 1× (no downsample) | yes | implicit (blocks + ORF offsets) |

## Reverse-complement handling

- BioToken: 50% RC augmentation, strand-specific annotations flipped for forward strand only; eval averages forward-upstream + RC-downstream for variant-centered representation (Medvedev2025).
- PatchDNA: RC equivariance flagged as future work (DelVecchio2025 §5.1).
- genomicBERT: RCs added to training corpus (Chen2023).
- MxDNA, ChaRNABERT, GT: no explicit RC treatment.

## Cross-cutting trade-offs

- **Resolution vs context**: compressing output (BPE, non-overlap k-mer, pure codon, vanilla BLT) forces either naive upsample (smearing), learnt cross-attention upsample (PatchDNA / MxDNA style), or schemes that never compress output (HyenaDNA, Caduceus, BioToken, ChaRNABERT).
- **Tokenization-resolution coupling**: last-layer nt embeddings from BioFM are as good or better than intermediate layers for nt-granular tasks (eQTL, sQTL, Common-vs-Rare) — decoder-only + nt-output preserves resolution cleanly (Medvedev2025).
- **Benchmark spread vs tokenization**: region-classification (NT, GUE, Genomic Benchmarks) → 1–5% spread across tokenizers. Variant-effect / nt-level tasks (BEND gene-finding, BioFM Variant Benchmark, DART-Eval variant) → 5–15% spread. Short-range regulatory tasks are relatively tokenization-insensitive (Bai2024 Table 1).
- **Inductive bias vs scale — cross-paper conflict**:
  - Medvedev2025: bio-tokens let 265M BioFM match/beat 7B Evo2 → **inductive bias wins**.
  - Brixi2025 (Evo2): pure nt + 40B params + 3T tokens → **aggressive scaling wins**.
  - Bai2024: learnt tokens (no biology) beat all fixed schemes at 100M params → **representational flexibility wins**.
  - DelVecchio2025: 19M patch model beats 500M NT-MS → **compute allocation via patching wins**.
  - Eapen2025: declines to pick a winner — "No single tokenization strategy is optimal for all datasets... depends on dataset, task, compute."
  - Common resolution: all three "bias-wins" papers preserve nt-level output (BioFM decoder-only; PatchDNA local decoder; MxDNA cross-attn). Output-compressing schemes (BPE, non-overlap k-mer) face structural disadvantage on nt-granular benchmarks regardless of bias.
- **Sample efficiency**: biologically-informed tokens especially help in low-data fine-tuning — BioFM undertrained (8.6B) vs well-trained (103B) gap largest at 512 samples, closes by 16k samples (Medvedev2025 Fig. 5c).
- **Benchmark-tokenizer winners**:
  - NT (18 tasks): MxDNA 78.14 > DNABERT-2 BPE 76.66 > NTv2-100M 6-mer 70.70; PatchDNA-19M competitive with NT-MS-500M (Bai2024, DelVecchio2025 Fig. 2).
  - Genomic Benchmarks (8 tasks): MxDNA 89.13 > DNABERT-2 88.29 > NTv2 88.13 > HyenaDNA 87.17 — modest spread.
  - GUE (Medvedev2025 Table A5): BioFM 2nd overall even with annotation tokens disabled at eval.
  - GLRB (long-range): BioFM 0.793 > NT-MS-500M 0.746 > Caduceus 0.657 at shorter contexts → annotations reduce effective context requirement.
  - DART-Eval: PatchDNA best mean rank 2.0; PatchDNA-Entropy 3.0; HyenaDNA 3.8.
  - BEND: PatchDNA wins 3/4; gene finding (nt-level, 14 kb) only NT-MS-500M (25× params) beats it → patching's nt-decoder matters on nt-classification.
  - CAGE (114 kb): PatchDNA-7M > Caduceus-ps > HyenaDNA; re-patching with cCRE adds further gain.
  - BEACON (RNA): CRB-50M matches/exceeds RiNALMo-650M on most tasks.

## Top recommendations (for delta-te and nt-granular human-mRNA modelling)

- Single-nt input preferred when per-nt output is required; Bai2024 shows it is the strongest rule-based baseline.
- If compute-constrained, adopt PatchDNA-style patch/encode/global/decode with PhyloP boundaries — compresses compute ~20× while preserving per-nt LM head.
- Biologically-informed tokens (BioToken-AnnVar: variants + GENCODE spans) give the largest gains on variant and QTL tasks and especially help low-data fine-tuning.
- For mRNA specifically, region-conditional tokenization (mRNABERT dual nt/codon, Helix-mRNA nt+E separator) aligns with Shi2025's observation that UTR vs CDS have distinct grammars.
- Avoid non-overlapping k-mers for any variant-sensitive task — worst performer across Bai2024's ablation and indel-fragile.
