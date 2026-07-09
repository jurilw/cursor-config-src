# 05 — RNA Foundation Models

This section catalogues RNA foundation models Evo tracks, with specs and delta-te-relevant properties. Part 5 of 10.

## Taxonomy

- **RNA-type coverage**
  - ncRNA-only pretraining: RNA-FM (Chen2022), RiNALMo (Penić2025), RNAErnie (Wang2024), ERNIE-RNA (Yin2024), AIDO.RNA (Zou2024, base).
  - mRNA-focused pretraining: HELM (YazdaniJahromi2024, antibody mRNA), Helix-mRNA (Wood2025, full-length multi-phyla mRNA), mRNABERT (Xiong2025, mature mRNA), 3UTRBERT (Yang2024, human 3'UTRs only).
  - Mixed ncRNA + mRNA: BiRNA-BERT (Tahmid2024), AIDO.RNA-CDS (Zou2024, domain-adapted to CaLM CDS).
  - Structure-context-augmented: OmniGenome / OmniGenome+ (Yang2025, ViennaRNA at input), ERNIE-RNA (Yin2024, pair-prior as attention bias).
- **Architecture family**
  - Encoder-only MLM: RNA-FM, RiNALMo, RNAErnie, ERNIE-RNA, BiRNA-BERT, mRNABERT, AIDO.RNA, 3UTRBERT.
  - Causal / autoregressive: HELM-CLM, Helix-mRNA (Mamba-2).
  - Discrete-diffusion generative (encoder-as-denoiser): AIDO.RNA (Zou2024).
- **Structure awareness**
  - Sequence-only: RNA-FM, RiNALMo, BiRNA-BERT, HELM, Helix-mRNA, mRNABERT, 3UTRBERT, RNAErnie.
  - Structural prior baked in: ERNIE-RNA (pair matrix → attention bias), OmniGenome+ (ViennaRNA as explicit input).
- **Tokenization axis**
  - Single-nt: RNA-FM, RiNALMo, RNAErnie, ERNIE-RNA, AIDO.RNA, Helix-mRNA.
  - Codon: HELM, mRNA-FM; dual nt+codon (region-aware): mRNABERT.
  - BPE / dual nt+BPE: BiRNA-BERT.

## RNA-FM (Chen2022)

- Params: ~100M; 12-layer BERT, hidden 640.
- Pretraining: 23M ncRNA from RNAcentral; ncRNA only (no mRNA/UTR/pre-mRNA); broad species.
- Context: 1024; single-nt tokenization; standard MLM.
- Per-nt embedding: yes (L × 640); generative: no (encoder-only).
- Downstream: secondary structure SOTA at release (bpRNA/RNAStralign/ArchiveII), 3D contact/distance, SARS-CoV-2 structure, RBP (HeLa, 17 RBPs), 5'UTR MRL (Sample2019 R² 0.875 random / 0.816 human — generalizes despite ncRNA-only pretraining).
- bpRNA-TS0 F1 0.676; ArchiveII inter-family F1 0.31.
- Availability: public.
- Delta-te relevance: moderate; context 1024 blocks full mRNA; no TE benchmark reported; domain shift from ncRNA-only pretraining.

## RiNALMo (Penić2025)

- Params: 650M (33 layers, hidden 1280, 20 heads); 150M and 33M variants released.
- Pretraining: 36M unique ncRNA from RNAcentral + Rfam + nt + Ensembl; length filter 16–8192; seqkit dedup; mmseqs clustering (min-seq-id 0.7, cov 0.8) → 17M clusters, one seq per cluster per epoch. ncRNA only (no mRNA/UTR).
- Context: 1024 (random crop). Tokenization: single-nt IUPAC + inosine, U→T.
- Arch: RoPE, SwiGLU, FlashAttention-2; modern BERT. MLM 15% with 80/10/10.
- Train: 7× A100-80GB, 2 weeks, batch 192/GPU.
- Per-nt embedding: yes (L × 1280); generative: no.
- Benchmarks:
  - bpRNA-TS0 F1 0.747 (> RNA-FM 0.676, SPOT-RNA 0.619, UFold 0.654).
  - ArchiveII 9-fold family-holdout avg F1 0.72 vs RNA-FM 0.31, MXfold2 0.51, RNAstructure 0.59 — first LM to generalize across unseen RNA families (fails only on telomerase, F1 0.12).
  - Splice-site (Spliceator GS_1, 4 species): beats SpliceBERT, Uni-RNA, RNA-FM, Spliceator.
  - Rfam 88-family classification: 0.990 @ 0% boundary noise, 0.987 @ 200% noise.
  - MRL (Sample2019): R² 0.92 random / 0.86 human — SOTA.
  - TE (Cao2021 Muscle/PC3/HEK): Spearman avg 0.69 — beats UTR-LM (0.64) despite UTR-LM being UTR-specialized.
  - Expression level: avg 0.69 SOTA.
- Availability: public weights.
- Delta-te relevance: high; 650M, per-nt embedding, SOTA on TE/EL/MRL despite ncRNA-only pretraining. Hard limit: context 1024 blocks full mRNA.

## AIDO.RNA (Zou2024)

- Params: 1.6B (32 layers, hidden 2048, FFN 5440, 32 heads); also 650M and 1B; largest RNA FM to date.
- Pretraining: 42M ncRNA RNAcentral v24 (41.5M post-split), 30B nt, avg 728 nt. No clustering (preserves evolutionary signal; avg cluster size 2.2 at 0.7 id). Variant AIDO.RNA-CDS: domain-adapted on 9M CaLM CDS.
- Context: not explicitly stated; standard encoder (~1024, Megatron-LM framework). Tokenization: single-nt vocab 16, U→T.
- Arch: RoPE, SwiGLU, LayerNorm, FlashAttention-2, BF16, Megatron-LM. MLM 15% (80/10/10).
- Per-nt embedding: yes (L × 2048); generative: yes — discrete-diffusion adaptation (iterative mask-and-predict), supports unconditional and structure-conditioned generation. AIDO.RNA + gRNAde beats gRNAde on 3D inverse folding (54.41 vs 52.78 seq recovery, Das2024 split).
- Benchmarks (26 tasks / 9 categories, SOTA on 24/26):
  - bpRNA-TS0 F1 0.783 (beats RiNALMo 0.747, RNAErnie 0.622, RNA-FM 0.676).
  - ArchiveII inter-family avg F1 0.733 vs RiNALMo 0.72.
  - MRL R² 0.86 (ties RiNALMo).
  - TE (Muscle/PC3/HEK) Spearman avg **0.71 SOTA** (+10.9% over UTR-LM 0.48; > RiNALMo 0.69).
  - mRNA expression level avg 0.71 SOTA.
  - Transcript abundance (CaLM 7 organisms): base 0.560, AIDO.RNA-CDS 0.606 vs CaLM 0.324, ESM2-650M 0.482.
  - Protein abundance (CaLM 5 organisms): AIDO.RNA-CDS 0.735 SOTA.
  - Splice site (4 species): F1 avg 0.949 (ties RiNALMo 0.945).
  - ncRNA family classification: 0.993 / 0.994 at 0% / 200% noise — SOTA.
  - RNA modification (MultiRM 12 types): AUROC avg 0.971 SOTA.
- Data finding: 1B model on 886M noisy MARS (mostly WGS DNA fragments) < RiNALMo on 36M curated ncRNA → quality > quantity.
- Delta-te relevance: very high — SOTA on TE; L × 2048 per-nt; generative via diffusion supports conditional design; CDS adaptation works. Caveats: 1.6B heavy for fine-tune; context not explicit.

## RNAErnie (Wang2024)

- Params: ~105M (12-layer ERNIE Transformer, hidden 768).
- Pretraining: ~23M ncRNA RNAcentral; ncRNA only; sequences >512 nt dropped.
- Context: 512 hard — severe limit for long RNA/mRNA; chunked at fine-tune.
- Tokenization: single-nt + [CLS] + [IND]+type tail tokens.
- Objective: motif-aware multilevel masking (base + 4–8 nt subseq + motif-level) 1:1:1; motifs from ATtRACT (RBP), SpliceAid (splicing), frequent 4–8 nt; RNA-type prediction via [IND].
- Fine-tune modes: FBTH (frozen + head), TBTH (end-to-end), STACK (predict top-K RNA types → feed each back → ensemble).
- Train: 4× V100-32GB, ~250h.
- Per-nt embedding: yes; generative: no.
- Benchmarks: nRC ncRNA classification 0.9688 (RNAErnie⁺) > RNA-FM 0.9656; DeepMirTar miRNA-mRNA AUC 0.9876 > RNA-FM 0.9741; ArchiveII600 F1 0.875, bpRNA-TS0 F1 0.622 (beats RNA-FM, loses to RiNALMo/AIDO.RNA).
- Not evaluated on TE or MRL.
- Delta-te relevance: low — 512 context is hard block for mRNAs; no TE eval.

## ERNIE-RNA (Yin2024)

- Params: 86M (12 blocks × 12 heads × 768).
- Pretraining: 20.4M ncRNA from RNAcentral (34M → CD-HIT-EST 100% dedup → 25M → len<1024 → 20.4M).
- Context: 1024. Tokenization: single-nt + 11 IUPAC degenerate codes.
- Objective: MLM 15% (BERT recipe) + hand-coded pair-wise position matrix {AU=2, CG=3, GU≈0.8, else 0} injected as layer-1 attention bias; carried through stack → propagates RNA-pair structural prior.
- Train: ~20 days on 24× V100-32GB; LR 1e-4, warmup 20k, wd 0.01.
- Per-nt embedding: yes; generative: no.
- Benchmarks:
  - bpRNA-1m TS0 F1 0.748; macro-F1 0.873 (beats UNI-RNA).
  - RNA contact map TS80: attention-derived features beat Cov+SS baselines.
  - 5'UTR MRL (Optimus): R² 0.92 random / 0.86 human (conv head); 0.91/0.84 (MLP head).
  - RBP (PrismNet 17 RBPs, HeLa): CLS-MLP beats prior; full-token PrismNet beats tested baselines.
  - Splice sites: best among tested per mRNABERT table — edges out RiNALMo.
- Delta-te relevance: attention-bias trick lets Evo inject pair-structure prior cheaply; zero-shot SS F1 0.55 from attention maps.

## HELM (YazdaniJahromi2024)

- Purpose: codon-aware pretraining for antibody and general mRNA tasks.
- Params: 50M GPT-2 (10L × 640h × 2560i) — chosen from 20/50/100M scaling; Mamba 50M (40L × 256h) and Hyena 50M (7L × 768h) variants.
- Pretraining: OAS antibody mRNA; ~2B unpaired + 1.5M paired → after ANARCI filter, human-only, V/J identity>0.7, similarity<0.5 → 15.3M human antibody mRNAs (7.7M H + 7.6M L).
- Tokenization: codon (vocab 70 = 64 codons + specials).
- Context: max 444 codons pretrain (= 1332 nt); arch scales to 2048.
- Objective: MLM or CLM with HXE loss (α=0.2) modulating by codon-hierarchy depth.
- Train: 40 epochs, 8× A100-80GB, batch 1024.
- Probing: 1M-param TextCNN, frozen backbone, grid over lr {3e-4, 1e-4, 1e-5} × batch {8,16,32,64}, 3-seed avg.
- Downstream Spearman ρ:
  - Ab1: HELM-MLM 0.767 (> XE-MLM 0.748).
  - Ab2: HELM-CLM 0.614 (> CodonBERT 0.557, RNA-FM 0.515).
  - MLOS: HELM-MLM 0.701 (> CodonBERT 0.543).
  - iCodon: HELM-CLM 0.529 (> CodonBERT 0.350; RNA-FM/SpliceBERT can't process).
  - Tc-Riboswitches: HELM-MLM 0.626.
  - mRFP: HELM-CLM 0.849 (> CodonBERT 0.770).
- Generative: FBD (ESM-2 latent) HELM-CLM < XE-CLM at temperatures 0.2–1.0; conditional D/J generation from signal peptide + V; functional-property MSE reduced 2–31%; antibody region annotation 83.39% vs XE 78.68%.
- Authors flag Euclidean hierarchy as suboptimal (hyperbolic = future work).

## Helix-mRNA (Wood2025)

- Purpose: full-length mRNA FM over UTRs+CDS+viruses at minimal params.
- Params: 5.19M (~10% of 50M Transformer HELM); 9 layers, hidden 256, 16 heads, Mamba-2 state dim 128, 1 group, no pos-emb.
- Pretraining: RefSeq mRNA, 56M raw → 27M sampled; 37.6% other vertebrates / 24.4% mammals / 22.8% invertebrates / 13.7% fungi / 1.4% viruses (238 clinically-relevant incl SARS-CoV-2, HIV, HBV, HCV, HSV, EBV, Zika, Dengue).
- Context: 12,288 tokens (6× HELM's 2048) at single-nt resolution.
- Tokenization: single-nt A/C/U/G + "E" codon-separator special.
- Objective: two-stage autoregressive (CLM) with WSD. Stage 1 multi-phyla mixed quality; Stage 2 human-only decay.
- Train: 332B tokens, 2.3 days on 32× A100-40GB.
- Fine-tune: unfreeze last 2 layers.
- Downstream Spearman ρ (vs CodonBERT / HELM / XE Transformer 50M):
  - MLOS Flu Vaccines: 0.79±0.12 (HELM 0.70, XE 0.65, CodonBERT 0.54).
  - mRFP Expression: 0.86±0.008 (HELM 0.85).
  - iCodon Stability: 0.52±0.004 (HELM wins 0.53).
  - Tc-Riboswitch: 0.64±0.033 (HELM 0.63).
  - Vaccine Degradation: 0.84±0.032 (HELM 0.83).
  - 5'UTR MRL: beats Optimus 5-Prime on HEK293T, T cells, HepG2 (biggest gains where Optimus is weakest); 5-epoch fine-tune.
- Unique claim: viruses cluster distinctly in pretrain UMAP despite 1.4% share; generalizes to E. coli mRFP with no prokaryote training.

## mRNABERT (Xiong2025)

- Purpose: all-in-one mRNA model across UTR, CDS, full-length via dual tokenization + protein alignment.
- Params: 12 transformer layers, hidden 768. ALiBi + FlashAttention (DNABERT-2 style). Vocab = 64 codons + 5 nt + 5 specials.
- Pretraining: 18M non-redundant mature mRNAs (from ~36M); sources NCBI nt (>70%, RefSeq/GenBank CDS annotations), MG-RAST, GWH, MGnify; multi-species; ORFfinder with 40% CDS-len filter for unannotated entries.
- Context: 1022 tokens pretrain, 3066 inference via ALiBi. Note 94.9% of human mRNAs exceed 1022 nt in their ribo-seq benchmark.
- Tokenization: dual — nt in UTRs, codon in CDS, boundaries from ORF.
- Objectives: (1) MLM 15% (80/10/10), 660k steps × 10 epochs; (2) CLIP-style contrastive on 500k CDS+translated-AA pairs with frozen ProtT5-XL-UniRef50; 256-d trainable linear projections.
- Hardware: A6000s.
- Downstream:
  - 5'UTR MRL (8 MPRA libs): SOTA on largest U1/U2 (Spearman 0.962 / 0.924); leads Ψ2, m1Ψ1, mC-U1; matches UTR-LM (4/8 each).
  - CDS Spearman: mRFP 0.89, Fungal 0.89, E. coli 0.58, mRNA stability 0.56, Tc-Riboswitch 0.58, SARS-CoV-2 Vaccine Degradation 0.89.
  - 3'UTR RBP (22 RBPs): mean ACC 0.786, F1 0.751, MCC 0.501 — matches 3UTRBERT; wins 13/22.
  - m6A (9 cell lines): second-best after 3UTRBERT; beats SRAMP/WHISTLE/iMRM/DeepM6ASeq.
  - Splice sites: second only to ERNIE-RNA; beats RiNALMo/UNI-RNA.
  - Alternative polyadenylation (BEACON): beats all baselines.
  - Protein melting point R² 0.77 (post-contrastive, from 0.60); beats all pLMs except CaLM (0.78).
  - Protein solubility R² 0.63 (> CaLM 0.61).
  - Transcript abundance across 7 species: wins 5/7; H. sapiens R² 0.38 vs CaLM 0.35.
  - Full-length mRNA (233 reporter constructs, 112 UTRs × 121 CDSs): beats all baselines on all 6 tasks (in-cell half-life, in-solution half-life, mono/40S-60S, poly/40S-60S, poly/mono, ribosome load).
  - Ultra-long mRNA TE (ribosome profiling; human mean 4040 nt / mouse 3645 nt): at max_len 3066 Spearman 0.814 human / 0.812 mouse; R² 0.669 / 0.649 — 1.6–10.4× over best competitor (R² 0.42).
- Delta-te relevance: highest published TE on long mRNA; Table 2 is the directly relevant benchmark.

## BiRNA-BERT (Tahmid2024)

- Params: 117M Transformer encoder (MosaicBERT base).
- Pretraining: 36M ncRNA (RNAcentral) + 532,852 mRNA (RefSeq) = 28B nt (26.42B ncRNA + 2.22B mRNA). First in this cohort to add mRNA.
- Context: ALiBi → effectively unlimited at inference (esp. with BPE-tokenized long seqs).
- Tokenization: dual NUC + BPE; 4096 BPE vocab learned on RNAcentral + RefSeq; adaptive at inference.
- Arch: ALiBi, MosaicBERT, 117M.
- Objective: dual MLM — 30% mask on NUC and 30% on BPE, losses summed.
- Train: 8× RTX 3090, 48.42h, 32.254B tokens — 27× less compute than RiNALMo.
- Per-nt embedding: yes in NUC mode; BPE mode = per-subsequence only.
- Benchmarks:
  - miRNA-lncRNA interaction (CORAIN): BiRNA-BPE beats RiNALMo by 3–5.5% on ATH-GMA / ATH-MTR / GMA-MTR; BiRNA-NUC > RNA-FM on 5/6.
  - 3D torsion: matches RiNALMo on 1/3, 2nd-best on others (27× smaller).
  - 3D distance map R² 0.82 (> RiNALMo 0.81).
  - bpRNA-TS0 F1 0.701 (RiNALMo 0.712, tie-ish).
  - Splice sites (FT/Fish/Fly/Plant): BiRNA-NUC F1 0.993/0.938/0.938 > RNA-FM, Spliceator; within 1.3–1.6% of RiNALMo.
  - RBP (AARS/AATF/ABCF1 etc): BiRNA-NUC > BERTRBP SOTA, > BiRNA-BPE.
  - m6A: BiRNA-NUC > Deepm6A-MT on Human/Mouse tissues.
- Finding: NUC > BPE when sequence fits; BPE > NUC when truncated (empirical + info-theoretic).
- TE: not evaluated.
- Delta-te relevance: high in principle (arbitrary length via ALiBi, mixed pretraining, per-nt in NUC mode); weak in practice (no TE benchmark, 117M < RiNALMo 650M / AIDO.RNA 1.6B).

## OmniGenome / OmniGenome+ (Yang2025)

- Params: 52M and 186M.
- Pretraining: plant-focused (OneKP project) RNA + computed ViennaRNA secondary structures.
- "+" variants assume ViennaRNA structure is provided as input context at downstream time — structure-contextualized inference mode.
- Delta-te relevance: explicit structure-in-context baseline if Evo wants to ablate vs fold-aware inputs.

## 3UTRBERT (Yang2024)

- First transformer trained exclusively on human 3'UTRs.
- Explicitly excludes 5'UTR / CDS — authors argue mechanisms are distinct and specialization wins downstream.
- Beats RNABERT, RNA-FM, RNA-MSM on 3'UTR tasks; beats Rm-LR on 3'UTR-specific RBP; loses to Rm-LR on CDS — specialization trade-off is explicit.

## Peripheral / non-RNA-FM references

- DNABERT (Ji2021): speculates T↔U swap allows RNA MLM; does not implement.
- genomicBERT (Chen2023): pre-miRNA vs other ncRNA classification (~450k pos + ~450k neg from RNAcentral); token importance overlaps mature miRNA regions.
- Evo 2: ncRNA + mRNA transcripts in training (mmseqs 90% id, mRNA/ncRNA split via GTF gbkey, max 100 kb); U→T before tokenization → model uses DNA alphabet even for RNA inputs.
- AlphaGenome: predicts RNA-seq / splice junctions / PRO-cap from DNA; captures RNA consequences but is not an RNA LM.
- MRM-BERT (Wang2024): reuses DNABERT + CNN; fine-tuning recipe, not a foundation model.

## Cross-model comparison (delta-te axes)

- **Context length vs 13 kb mRNA**
  - Fits at inference: Helix-mRNA (12,288 single-nt), BiRNA-BERT (ALiBi, unlimited — but per-nt only in NUC mode; BPE loses per-nt), mRNABERT (3066 tokens via ALiBi — covers long but not 13 kb at nt-res; codon mode extends effective reach in CDS).
  - Hard-capped below 13 kb: RNA-FM 1024, RiNALMo 1024, ERNIE-RNA 1024, AIDO.RNA ~1024, RNAErnie 512, HELM 1332–2048, 3UTRBERT (3'UTR only).
- **Per-nt output capability**
  - Native per-nt at all lengths: RNA-FM, RiNALMo, ERNIE-RNA, AIDO.RNA, Helix-mRNA, BiRNA-BERT (NUC mode), mRNABERT (nt regions).
  - Codon-resolution only: HELM, mRNABERT in CDS regions.
  - Sub-sequence only: BiRNA-BERT (BPE mode).
- **TE prediction performance** (Cao2021 Muscle/PC3/HEK Spearman unless noted)
  - mRNABERT: Spearman 0.814 / 0.812 on ultra-long ribo-seq TE (human / mouse) — best published long-mRNA TE.
  - AIDO.RNA: avg 0.71 SOTA on Cao2021 (+10.9% over UTR-LM).
  - RiNALMo: avg 0.69 (beats UTR-LM 0.64).
  - UTR-LM (baseline): 0.64 / 0.48 depending on setting.
  - No TE reported: RNA-FM, RNAErnie, ERNIE-RNA, BiRNA-BERT.
  - HELM / Helix-mRNA: report MLOS, iCodon stability, mRFP, Tc-Riboswitch, vaccine degradation — related but not Cao2021 TE.
- **Generative capability**
  - Yes, native autoregressive: HELM-CLM, Helix-mRNA.
  - Yes, via discrete diffusion on encoder: AIDO.RNA (unconditional + structure-conditioned; 3D inverse-folding SOTA).
  - No: RNA-FM, RiNALMo, ERNIE-RNA, RNAErnie, BiRNA-BERT, mRNABERT, 3UTRBERT, OmniGenome.

## Notable cross-cutting findings

- Data quality > quantity: AIDO.RNA 1B on 886M noisy MARS < RiNALMo on 36M curated ncRNA (SS 0.69 vs 0.75, TE also worse) (Zou2024).
- ncRNA-only pretraining transfers to mRNA TE/MRL/EL SOTA (RiNALMo, AIDO.RNA) — pretraining domain is not destiny for translational-control readouts.
- Structural prior via attention bias (ERNIE-RNA) gives zero-shot SS F1 0.55 and is a cheap way to inject fold awareness — candidate for Evo's delta-te if explicit folding is too costly.
