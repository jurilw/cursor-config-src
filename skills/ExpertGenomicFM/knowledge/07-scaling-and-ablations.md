# 07 — Scaling and Ablations for Nucleotide Foundation Models

Consolidated findings on what actually moves the needle when pretraining nucleotide FMs — parameter/data/compute/context scaling, architecture-class comparisons, tokenization, objective mixing, and data-curation ablations. Part 7 of 10.

## Parameter scaling (model size)

- NT v1 scales monotonically 500M → 2.5B on the 18-task benchmark: MCC 0.729 (500M Human ref) → 0.732 (500M 1000G) → 0.748 (2.5B 1000G) → 0.755 (2.5B Multispecies) (Dalla-Torre2023).
- NT v2 architectural refresh (rotary + SwiGLU + no bias + no dropout + 1T tokens): 50M-NT-v2 matches 2.5B-NT-v1; 250M-NT-v2 (MCC 0.769) beats all NT-v1 models at 10× fewer params → **architecture > scale at this size regime** (Dalla-Torre2023).
- HyenaDNA 1.6M params beats NT-2.5B on 12/18 tasks: 1500× fewer params, 3200× less pretrain data — strong counter-evidence that parameter count is the primary axis (Nguyen2023).
- RiNALMo 33M → 150M → 650M: perplexity drops monotonically, downstream improves, **no plateau at 650M** (Penic2025).
- AIDO.RNA scales cleanly to 1.6B on curated ncRNA (Zou2024) — directly contradicts the Uni-RNA (Wang2023) "400M plateau" claim. Reconciliation: Uni-RNA plateau likely an artefact of MARS-style noisy data, not of size per se.
- Evo 2 40B > 7B consistently, with biggest gains on (i) miRNA/snoRNA deletion sensitivity, (ii) mRNA-decay correlation, (iii) BRCA1 supervised classifier (Brixi2025).
- OmniGenome 52M → 186M: +1–3 F1 on RGB, +2% EternaV2 puzzles (71→74), compute 3×; diminishing returns given that 186M already beats 1B Agro-NT (Yang2025).
- HELM scaling 20M/50M/100M GPT-2: diminishing returns beyond 50M across 6 tasks → authors land on 50M as sweet spot (HELM).
- Helix-mRNA: no explicit size ablation; claims ~10% of HELM params (Helix-mRNA).
- mRNABench survey (Shi2025, Fig 2): only a slight positive correlation between params and overall z-score; Pareto frontier is dominated by Orthrus-large-6 (~10M) and Evo2 — most mid-tier models are Pareto-dominated.

## Data scaling & data quality vs quantity

- **AIDO.RNA headline**: 42M curated ncRNA sequences (1.6B-param model) > 886M noisy MARS (1B-param model) → **data quality beats raw quantity at this scale** (Zou2024).
- Domain-adaptive continued pretraining on 9M CDS (AIDO.RNA-CDS) lifts transcript abundance 0.560 → 0.606 and protein abundance 0.667 → 0.735 — targeted data is high-leverage on-distribution (Zou2024).
- NT v1 species-diversity ablation on human tasks: Multispecies > 1000G > Human ref, even though target tasks are human (Dalla-Torre2023).
- Evo 2 data-augmentation (App. B.2): genic-window sampling dominates unaugmented raw-genome pretraining on downstream tasks; repeat-down-weighting (×0.1 CE) further improves VEP (Brixi2025).
- NT v2 extended training beyond ~900B tokens only helps the 250M model (not the 500M) → data beyond a point is only usable if the model is under-capacity-matched (Dalla-Torre2023).
- 3UTRBERT pretraining alone lifts AUROC 0.72 → 0.82 (≈ +12 pts absolute) before any fine-tuning; Spearman R=0.981 between pretrain-task and fine-tune-task performance (Yang2024).
- Cross-DNA-LM consensus: **data curation (genic windows, repeat weighting, multi-species) provides larger gains than parameter scale** (Dalla-Torre2023, Brixi2025).

## Compute-optimal ratios & compute-efficiency

- **Morales-Pastor RNA scaling law**: compute-optimal data size D_opt ∝ C^0.77 for RNA LMs — nucleotide FMs are **more data-hungry per FLOP than text LLMs** (Chinchilla ~0.5) (Morales-Pastor).
- BiRNA-BERT at 117M with dual tokenization + ALiBi uses **27× less compute than RiNALMo** and matches it on structure tasks (Tahmid2024).
- OmniGenome 52M → 186M: 3× compute cost for +1–3 F1 (1 week → 3 weeks on 8× 4090) (Yang2025).
- Evo 2 inference-time scaling: chromatin-design AUROC increases **log-linearly with beam-search width** — compute at inference buys quality (Brixi2025).

## Context-length scaling

- HyenaDNA: longer context improves perplexity but requires more tokens; shallow (2-layer) models can *degrade* with context. Sequence-length warm-up adds +7.5 accuracy pts at 450k ctx and 40% faster training. Soft-prompt tokens saturate around 32k across tasks (Nguyen2023).
- Evo 2 context extension: combined RoPE interpolation + base-frequency scaling beats either alone; needle-in-haystack retrieval succeeds at 1M ctx (Brixi2025).
- AlphaGenome sequence-length ablation (100k / 500k / 1M): U-Net downsampling is **necessary** for 1 Mb context at TPU memory budget (Alphagenome).
- MRM-BERT AUC plateaus at 101 nt window; 121–141 nt adds nothing → **modification-prediction tasks are local**, large context wasted (Wang2024).
- HELM architecture ablation (~1k-token regime): transformer > Mamba/Hyena on 4/6 tasks — SSM long-range advantage does not materialise at short lengths (HELM).

## Architecture-class scaling

- NT v1 vs v2: rotary + SwiGLU + no-bias + no-dropout contributes **as much as a 10× size increase** (Dalla-Torre2023).
- RiNALMo RoPE-vs-absolute-PE and SwiGLU-vs-GELU ablations both favour modern choices (Penic2025).
- HyenaDNA depth 2→8, width 128→256: long-convolution SSMs scale favourably on long contexts, poorly at shallow depth (Nguyen2023).
- AlphaGenome target-resolution ablation (1 bp / 128 bp / 2048 bp) and distillation-vs-single-model ablation: multitask distillation gives robustness + single-model inference; ablating modalities during training hurts VEP of the *unablated* modalities → shared backbone transfers (Alphagenome).
- genomicBERT: smaller model + fewer steps + 4k Unigram vocab matches DNABERT-2/GenaLM-32k-BPE on most tasks (genomicBERT).
- mRNABERT contrastive: adding CL to MLM lifts amino-acid-cluster ARI 0.166 → 0.498 on codon vocab and melting-point R² 0.60 → 0.77 (mRNABERT).

## Tokenization ablations

- **Bai single-nt wins**: on short-sequence tasks single-nucleotide tokenisation beats BPE (Bai).
- BiRNA-BERT info-theoretic analysis: BPE H(X)≈9.10 bits vs NUC 1.99 bits/char; BPE per-char entropy is 0.75× NUC — empirically NUC > BPE on short-seq tasks (Tahmid2024).
- DNABERT k ∈ {3,4,5,6}: all similar, k=6 marginally best (Ji2021).
- 3UTRBERT k-mer sweep: k=3 best (AUROC 0.8364); k=4/5/6 progressively worse (0.82/0.82/0.81) (Yang2024).
- **3UTRBERT critical caveat**: overlapping k-mer + independent masking is trivially solvable from adjacent unmasked k-mers → MLM must use **contiguous k-length span masking** (Yang2024).
- HELM tokenization (Table 6): **codon > nt > 6-mer on 4/5 tasks**; 6-mer wins only on mRFP (0.857 vs 0.754 codon) (HELM).
- genomicBERT: Unigram-4k > BPE-32k on tested tasks — vocab size and algorithm both matter (genomicBERT).
- DNABERT-style overlapping k-mer vs BPE: at short lengths NUC/codon beats BPE; BPE only amortises on long-context tasks (Tahmid2024, HELM).

## Objective ablations

- HELM HXE α sweep (Table 8): α=0.2 best overall (Ab1-MLM 0.767, mRFP-CLM 0.849); α=0.4 wins only on Tc-Riboswitches-MLM (0.653) and mRFP-MLM (0.831); α=0.6 degrades — **hierarchical weighting is narrow-optimal** (HELM).
- RNAErnie masking ladder: Base → base+subseq → +motif → +STACK; each step helps; motif-level adds ~+0.3% on nRC; STACK adds ~+0.5% (Wang2024).
- mRNABench MLM↔CL sweep (Fig 3 right): pure CL helps global, hurts local; **even small CL weight (~0.1) on top of MLM gives large global boost with no local loss** (Shi2025).
- OmniGenome structure losses:
  - L_Str2Seq removal → near-zero RNA design capability (3 vs 74 EternaV2 puzzles) — **the load-bearing innovation** (Yang2025).
  - L_Seq2Str removal → zero-shot SSP capability collapses (Yang2025).
  - "+" variant (ViennaRNA context at inference) adds +1–5 F1 across tasks — structure-at-inference consistently helps (Yang2025).
- DNABERT pretrain-vs-random: random-init plateaus at higher loss and **fails core-promoter entirely** → pretraining is non-negotiable (Ji2021).
- MRM-BERT fusion ablation: CNN-only beats BERT-only on m5C/Cm/Um/m7G (encoding-dominated); BERT-only beats CNN on m6A/Am/Gm/m1A/AtoI/Ψ (context-dominated); **FM-embedding value is modification-type-dependent** (Wang2024).

## Generalisation & evaluation ablations (what "scaling" actually buys you)

- mRNABench data-splitting ablation (Fig 6): naive random splits overestimate generalisation. k-mer split drops eCLIP by −32% (RBP-motif leakage); homology split drops Prot-Loc by −25% and GO by −20% (function-via-homology leakage) — **most individual-paper numbers are optimistic** (Shi2025).
- mRNABench compositional generalisation (Fig 7): 18 tested FMs all show large Pearson drops when tested on {Kozak-weak / uAUG} after training on the other three corners → **current nucleotide FMs lack mechanistic generalisation** across regulatory-element combinations (Shi2025).

## What moves the needle vs what doesn't

- **Moves the needle**:
  - Data curation (genic windows, repeat weighting, multi-species, ncRNA quality) (Dalla-Torre2023, Brixi2025, Zou2024)
  - Modern architecture primitives (RoPE, SwiGLU, no-bias, no-dropout, ALiBi) — worth roughly a 10× size increase (Dalla-Torre2023, Penic2025, Tahmid2024)
  - Pretraining itself — vs random init, DNABERT and 3UTRBERT show +10–12 pts or categorical failure without it (Ji2021, Yang2024)
  - Structure-aware auxiliary losses for RNA design (OmniGenome L_Str2Seq) (Yang2025)
  - Even a small contrastive weight on top of MLM for global tasks (Shi2025)
  - Long context *when paired with* seq-length warm-up and appropriate depth (Nguyen2023, Brixi2025)
  - Inference-time compute (beam search) for generative design (Brixi2025)
- **Doesn't move the needle (given something else is already in place)**:
  - Parameter scale beyond ~50–250M at ~1k-token regime (HELM, NT v2, OmniGenome 186M vs 1B Agro-NT)
  - k-mer choice for DNABERT-style tokenizers (k=3–6 all similar) (Ji2021)
  - Context beyond ~100 nt for local modification tasks (Wang2024)
  - Extended training tokens beyond ~900B for already-saturated capacity (Dalla-Torre2023)
  - Mamba/Hyena over transformer at short contexts (HELM)

## Open contradictions and caveats

- **Plateau claims conflict**: Uni-RNA (Wang2023) 400M plateau is refuted by RiNALMo clean gains to 650M (Penic2025) and AIDO.RNA to 1.6B (Zou2024). Resolution is almost certainly data cleanliness, not size.
- HELM diminishing returns beyond 50M vs AIDO.RNA gains to 1.6B — same domain (RNA), opposite conclusions. Driver: HELM uses small Ab/mRFP/Tc benchmarks where capacity saturates; AIDO uses broad ncRNA tasks.
- HyenaDNA parameter-efficiency challenges the "scale is primary" narrative — but HyenaDNA gains are largely from context length + architecture, not from scale-of-params per se.
- NT v2 / genomicBERT / BiRNA-BERT converge on: **at matched compute, better architecture + tokenisation + data beats more parameters**.
