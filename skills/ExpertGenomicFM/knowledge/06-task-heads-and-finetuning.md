# 06 — Task Heads and Fine-Tuning

Consolidated distillate of fine-tuning strategies, task-head architectures, and transferability results for nucleotide foundation models. Part 6 of 10.

## 1. Linear / Logistic Probe (frozen backbone)

- **Recipe** (Shi2025 / mRNABench, NT-v2, Evo 2): freeze backbone, extract per-token embeddings, mean-pool per-nt → linear classifier / regressor on top. Chunking used for sequences exceeding context window.
- **Rationale**: reproducibility and compute budget; avoids catastrophic forgetting; fair cross-model comparison.
- **NT-v1/v2 (Dalla-Torre2023)**: logistic regression or small MLP on frozen embeddings at the *best intermediate layer* (never final). Intermediate-layer choice is critical.
- **Evo 2 (Brixi2025)**: probed all 50 layers of the 40B model to find the best layer for BRCA1 classifier; concatenated embeddings fed to downstream DNN.
- **Cross-cutting rule**: intermediate-layer embeddings beat final-layer (confirmed NT, Evo 2).

## 2. Frozen Backbone + Small Head (CNN / MLP / FC)

- **HELM (HELM2024)**: 1M-param TextCNN (Kim2014) probe on frozen embeddings.
  - Grid-search per task: LR {3e-4, 1e-4, 1e-5} × batch {8, 16, 32, 64}. Embedding dim 640 (matches GPT-2 hidden); conv size 100. 3-seed average.
- **ERNIE-RNA (Yin2024)** sequence-level: [CLS] + 2-layer MLP (MRL, RBP). 2D tasks (SS, contact map): full token embeddings → CNN.
- **RiNALMo (Penic2025)** MRL/TE/EL: 6-block 1D ResNet on per-nt embeddings; MSE / Huber loss.
- **Secondary structure (generic pattern)**: outer-concatenation of nt embeddings → 2D ResNet → base-pair probability → greedy / Zuker decoder. RiNALMo uses bottleneck ResNet; AIDO.RNA same pattern; RNAErnie adds four folding scores + Zuker DP (Sato2021-inspired).
- **ncRNA classification / splice site (generic)**: 2-layer MLP on [CLS], cross-entropy.
- **mRNABERT (mRNABERT2024)**: region-dependent — [CLS] pool → task head for sequence-level; per-token logits for nt-level (RBP / m6A). 5-fold CV on protein tasks.
- **3UTRBERT localization (Yang2024)**: frozen-embedding + DM3Loc-style downstream multi-label classifier (see §6 Head-level).

## 3. Full Fine-Tune (End-to-End)

- **DNABERT (Ji2021)**: standard BERT FT with AdamW + weight decay + linear warmup/decay + output-layer dropout.
  - Classification head on [CLS] for sequence tasks; per-token head for position tasks.
  - DNABERT-XL splits long sequences into ≤512 chunks and concatenates representations. Peak LR tuned per k-value.
- **genomicBERT**: binary classification FT on 5 datasets; grid-search HPs; 9:1 train:test split.
- **BiRNA-BERT**: full FT with grid-search HPs; concatenates embeddings of two RNAs for interaction tasks.
- **AIDO.RNA (AIDO2024)**: full FT for TE / MRL / EL; LoRA for most other tasks; also domain-adaptive continued pretraining (AIDO.RNA-CDS). 10-fold CV on MRL.
- **3UTRBERT (Yang2024)**: FT end-to-end — [CLS] → single FC + softmax binary classifier for RBP / m6A.

## 4. Parameter-Efficient Fine-Tuning (LoRA / IA³ / soft prompt / partial unfreeze)

- **NT v1 / v2 (Dalla-Torre2023)**: **IA³** — 0.1% of params trainable; <15 min on single GPU even for 2.5B; storage 1000× smaller.
  - Result: PEFT **matches full FT** on chromatin / splicing; only ~3% gap on enhancer activity → full FT rarely necessary.
- **HyenaDNA (Nguyen2023)**: (a) standard FT with linear decoder; (b) **soft-prompt tuning** — learnable 2–32k tokens injected into input, backbone frozen; (c) few-shot in-context with k demonstrations + instruction tuning.
- **Helix-mRNA**: unfreeze last 2 layers only; 5-epoch FT for Optimus-5-Prime MRL.
- **RiNALMo (Penic2025)**: gradual unfreezing — 3 layers / 3 epochs.
- **AIDO.RNA**: LoRA as default PEFT across most tasks.
- **Cross-cutting rule**: IA³ / LoRA-style PEFT preferred for billion-param DNA LMs to avoid catastrophic forgetting and cost.

## 5. Zero-Shot and Likelihood-Based Scoring

- **Evo 2 (Brixi2025)**: log-likelihood ratio between alt and ref sequences for VEP, DMS, essentiality — no training.
- **AlphaGenome (AlphaGenome2025)**: direct track prediction, no embeddings / FT. Scores combined with downstream random forest (eQTL causality: auROC 0.68 zero-shot → 0.75 RF-supervised); added as features to ENCODE-rE2G-extended E-P linker.
- **OmniGenome (Yang2025)** SSP zero-shot: 74.72 / 66.37 / 75.80 macro-F1 on Archive2 / bpRNA / RNAStralign — *matches or beats ViennaRNA without any FT*.

## 6. Task-Specific Heads and Objectives

### RNA Secondary Structure (SSP / Seq2Str)

- **Pair representation**: outer-concat nt embeddings → 2D ResNet → base-pair probability → greedy / Zuker decoder (RNA-FM, RiNALMo, AIDO.RNA, RNAErnie).
- **OmniGenome (Yang2025)** per-token 3-class `{(, ), .}` linear classifier; CE loss. Fine-tuned on RGB: 91.89 / 98.21 / 83.18 F1 — beats RNA-FM, RNA-MSM, UFold, MXFold2.

### RNA Design / Inverse Folding (Str2Seq)

- **OmniGenome (Yang2025)**: no task-specific head — **MLM head + genetic-algorithm wrapper**.
  - GA: pop 1000, 100 iters, per-base mutation rate 0.5; fitness = MLM probability at masked positions.
  - EternaV2 (100 puzzles): OmniGenome186M+ = 74 solved vs RNAInverse 30, RNA-FM / RNA-MSM / SpliceBERT 2–3, 3UTRBERT / DNABERT2 = 0 (no SN-level inference). <1 h vs 24 h+ for classical methods.

### TE / MRL / Expression-Level Regression

- **RiNALMo (Penic2025)** and **AIDO.RNA (AIDO2024)** both directly evaluate on UTR-LM's Cao2021 Muscle/PC3/HEK benchmarks and beat UTR-LM by large margins — the key delta-te result.
- **Head**: 6-block 1D ResNet on per-nt embeddings, MSE / Huber loss (RiNALMo).
- **Full FT** for TE/MRL/EL in AIDO.RNA (10-fold CV).
- **Helix-mRNA**: partial-unfreeze FT for Optimus-5-Prime MRL.

### Variant Effect Prediction (VEP / DMS / Essentiality)

- **Evo 2 (Brixi2025)**: zero-shot alt/ref log-likelihood ratio; also embedding-based supervised classifiers via layer probing (BRCA1 — all 50 layers scanned).
- **AlphaGenome (AlphaGenome2025)**: track-prediction scores → downstream RF (e.g. eQTL causality).

### RNA Modification Prediction

- **MRM-BERT (Wang2024)**: **12 independent binary classifier heads** — m6A, m5C, m1A, m5U, m6Am, m7G, Ψ, A-to-I, Am, Cm, Gm, Um.
  - Input: 101-nt window centred on candidate site (sweeping 21–141 showed AUC plateaus at 101).
  - Output: binary (modified / not) per site.
  - **Fusion head**: concat last-FC of fine-tuned DNABERT branch + last-FC of CNN-on-handcrafted-features branch → integration FC → sigmoid. CNN uses 6 encodings (NCP, EIIP, ENAC, Binary, CKSNAP, KMER) XGBoost-ranked from 10 candidates.
  - Data: MultiRM (>300K sites, 20 base-resolution techniques); neg = random non-mod bases same transcript; CD-HIT-EST 0.9; cross-species mouse test.
  - Hyperparams: CNN branch Adam lr=1e-5, wd=1e-3. BERT branch lr=3e-5, warmup 0.1, dropout 0.1, wd=1e-2. Half-precision.
  - AUC gains (vs MultiRM 0.8558 on m6A → MRM-BERT 0.8912). Biggest wins on rare mods: Am (+0.23), m1A (+0.17), AtoI (+0.20).
- **3UTRBERT m6A (Yang2024)**: binary FT on m6A-Atlas (131,703 sites, 9 cell lines); 41-nt window; 1:10 pos:neg × 10 subsamples; 10-fold CV.
  - 9-fold cross-cell-line AUROC 0.983 ± 0.004 (vs DeepM6ASeq 0.913). Attention enriched near stop codons (Pearson -77%, p<0.009).

### RBP Binding Site Classification

- **3UTRBERT (Yang2024)**: [CLS] → single FC + softmax binary; end-to-end FT.
  - 100/101-nt window; positive = CLIP peak; negatives from non-bound genes.
  - Two strategies: **RBP-specific** (1 model/RBP, 22 eCLIP + 19 HITS-CLIP/PAR-CLIP) vs **RBP-generic** (pooled, CD-HIT 0.6).
  - Split: 80/20 on 4000 pos + 1000 val + 1000 test (2:1 neg:pos); 5-fold CV.
  - eCLIP-specific AUROC 0.836 / AUPRC 0.695 / F1 0.750 — beats BERT-RBP, Rm-LR, RNA-FM, RNA-MSM, GraphProt2, iDeepE, DeepCLIP.
- **Interaction heads**: BiRNA-BERT concatenates embeddings of both RNAs; RNAErnie uses CNN + BiLSTM + MLP hybrid (miTAR-inspired).

### Subcellular Localization (multi-label)

- **3UTRBERT (Yang2024)**: frozen-embedding + DM3Loc-style downstream head.
  - Input: first 4000 nt (5') + last 4000 nt (3') → 8000 nt, right-pad if shorter.
  - Output: 6-compartment sigmoid multi-label (nucleus, exosome, cytosol, ribosome, membrane, ER).
  - Data: RNALocate 17,023 mRNAs (DM3Loc, CD-HIT 0.8); test: RNALocate v2.0 2,551 mRNAs.
  - AUROC 0.737, AUPRC 0.66; biggest gain on ER (+5.4% AUROC). ACTB zipcode attention correctly localizes to ZBP1/HuD (5'-CGGAC-3' KH4 + Poly-U).

### RNAErnie Multi-Task Head Patterns

- **FBTH / TBTH / STACK**: selected per task; STACK = ensemble of K type-guided parallel inputs (novel contribution).

## 7. Transferability and Region-Specialization Results

- **NT (Dalla-Torre2023)**: PEFT matches full FT on chromatin / splicing; 3% gap on enhancer — full-param FT unnecessary for most tasks.
- **3UTRBERT vs pan-RNA FMs (Yang2024)**: beats RNABERT, RNA-FM, RNA-MSM on **3'UTR RBPs** — pan-RNA models trained on ncRNA lack mRNA regulatory grammar.
- **3UTRBERT vs Rm-LR (Yang2024)**: wins on 3'UTR RBPs, **loses on CDS RBPs** — explicit evidence of **region-specialization benefit**.
- **RiNALMo / AIDO.RNA vs UTR-LM on TE**: both beat UTR-LM on Cao2021 benchmarks — larger / later RNA FMs transfer well to the core delta-te task.

## 8. Delta-TE-Transferable Recipes (Flagged)

- **Single-nt-tokenized backbones** (HyenaDNA, Evo 2) produce per-position embeddings directly; k-mer models (DNABERT, NT) require interpolation for per-nucleotide downstreams.
- **Intermediate-layer probing** before choosing FT depth (NT, Evo 2).
- **Token-level 3-way SSP head** (OmniGenome Yang2025) as auxiliary pretraining loss — avoid running ViennaRNA per forward pass; use MFE structures on human mRNAs, especially 5'/3' UTR.
- **Dual-tower BERT + CNN-on-handcrafted fusion** (MRM-BERT Wang2024) for sparse-label tasks (e.g. 2'-O-me): freeze-then-fuse rescues rare-modification performance.
- **Frozen-embedding + pooled-feature head** (3UTRBERT localization, Yang2024) when full mRNA > context window — concat 5' head + 3' tail, pad middle.
- **IA³ / LoRA PEFT** default for billion-param backbones; reserve full FT for TE/MRL regression (AIDO.RNA pattern).
- **Partial unfreeze** (Helix-mRNA last-2, RiNALMo 3 layers / 3 epochs) as a cheap middle ground.
