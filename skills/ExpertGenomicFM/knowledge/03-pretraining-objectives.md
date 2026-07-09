# 03 — Pretraining Objectives

Consolidated distillate across nucleotide foundation models. Part 3 of 10.

## 1. Masked Language Modeling (MLM)

### 1.1 Standard token-level MLM (BERT recipe, 15% mask, 80/10/10)
- **Formulation**: random subset M of positions replaced → 80% [MASK] / 10% random token / 10% unchanged; predict originals via encoder + linear LM head.
- **Loss**: cross-entropy on masked positions only, averaged over batch: L_MLM = −(1/|M|) Σ_i∈M log p(x_i | x_\\M).
- **Typical settings**: AdamW, lr ~1e-4 to 4e-4, warmup 10–20k steps, weight-decay 0.01, NSP removed (single-sequence genomic/RNA inputs).
- **Adopters**: NT v1/v2 (Dalla-Torre2024, 6-mer non-overlapping), RNA-FM (Chen2022, ncRNA only), RiNALMo (Penic2025), AIDO.RNA (Zou2024, 6 epochs × 30B nt), ERNIE-RNA (Wang2024, 20 d × 24× V100), 3UTRBERT (Yang2024).
- **Downstream implication**: bidirectional embeddings → natural for probing, token-level classification/regression, fine-tuning.
- **Strengths**: stable, well-understood, strong on local/token tasks; weak on autoregressive generation and on global/whole-sequence tasks (Shi2025).

### 1.2 MLM with reduced mask rate
- **genomicBERT** (Chen2023): 10% mask rate (vs 15%), 10k steps, 24 human chr + reverse-complement augmentation. Flag: may underfit vs canonical 15%.

### 1.3 Contiguous / span / k-mer span MLM
- **Motivation**: independent k-mer or base masking is trivially invertible from overlapping neighbors → information leak.
- **DNABERT** (Ji2021): contiguous-k-mer span masking; ramp 15% → 20% after 100k steps; 120k steps, batch 2000; cross-entropy on masked k-mers.
- **3UTRBERT** (Yang2024): contiguous k-length span masking (80/10/10); ~38 d/k on 4× RTX 6000; 510-nt windows, 20,362 human 3'UTRs (~76.4 M nt).
- **RNAErnie subsequence track** (Wang2024): contiguous spans 4–8 nt.

### 1.4 Multi-level / motif-aware MLM
- **RNAErnie** (Wang2024): three mask tasks mixed 1:1:1 — (a) base-level 15% random; (b) subsequence 4–8 nt spans; (c) **motif-level** using ATtRACT RBP motifs (1583), SpliceAid splicing sites (2220), and frequent 4–8-mers from RNAcentral. Plus auxiliary RNA-type indicator prediction ([IND]+type token masked & predicted).
- **Strength**: injects structural/functional priors without changing backbone.

### 1.5 Dual-tokenization simultaneous MLM
- **BiRNA-BERT** (Tahmid2024): 30% mask rate on **both** NUC and BPE tokenizations of same sequence in parallel; loss L = L_NUC + L_BPE. Argues tokenization, not objective, is the lever.

### 1.6 Hybrid MLM + fine-tune-style MLM warmup
- **MRM-BERT** (Wang2024): no novel pretraining; starts from DNABERT 3-mer checkpoint, masks 15% of 3-mers during fine-tuning on RNA-modification labels (MLM warmup on target).

## 2. Autoregressive / Causal LM (AR, CLM)

- **Formulation**: next-token prediction p(x_t | x_<t); causal decoder (Transformer/Hyena/Mamba/StripedHyena).
- **Loss**: standard token cross-entropy over full sequence.
- **HyenaDNA** (Nguyen2023): next-nucleotide AR; **sequence-length warmup** (L₁=64, double per stage, constant batch size) → stabilizes ≥200k ctx, +7.5 acc points at 450k, 40% faster. Human reference genome only.
- **Helix-mRNA** (Zou2024-style): two-stage CLM with WSD (Warmup-Stable-Decay) scheduler. Stage 1 stable-LR on 27M-seq multi-phyla corpus; Stage 2 LR decay on human-only subset. 332B tokens in 2.3 d on 32× A100-40GB.
- **Evo 2** (Brixi2025): byte-level AR; **reweighted cross-entropy** (repetitive regions down-weighted ×0.1, following GPN-MSA, Benegas2025). Two-phase: (1) 8192-ctx pretraining on genic windows with augmented transcript/exon/splice data; (2) multi-stage midtraining 32k→1M (50–200B tok/stage). Totals: 40B → 9.3T tokens; 7B → 2.4T. AdamW β₁=0.9 β₂=0.95, cosine LR, lr=2e-4 (40B) / 3e-4 (7B/1B). Eukaryote-infecting viruses excluded (biosecurity).
- **Downstream implication**: generative sampling, zero-shot VEP via likelihood ratio log p(alt)/log p(ref); strong on global/long-range tasks.
- **Strengths**: scales to long context; gives a valid sequence likelihood; natural for design. Weakness: unidirectional embeddings are weaker for token-level probing than MLM.

## 3. Hierarchical / Structure-Aware Cross-Entropy (codon-aware)

- **HELM — Hierarchical Cross-Entropy (HXE)**: codon tree H=(V,E); root → {coding, non-coding}; non-coding → {start=AUG, stop={UAA,UAG,UGA}}; coding → 20 AA internal nodes → synonymous-codon leaves.
- **Loss**: HXE = Σ over hierarchy-path conditional cross-entropies reweighted by λ(C)=exp(−α·h(C)), h = node height. Best α=0.2 (tested 0.2/0.4/0.6).
- **Variants**: HELM-MLM and HELM-CLM both beat vanilla-XE counterparts on 5–6/6 downstream tasks.
- **Scaling rule**: gains proportional to codon-usage bias of dataset — biggest on low-entropy sets (MLOS, Tc-Riboswitches, mRFP); smallest on high-entropy (Ab1/Ab2/iCodon).

## 4. Contrastive Learning (CL) and Joint MLM+CL

- **mRNABERT cross-modal CL** (two-stage hybrid): Stage 1 = standard 15% MLM (80/10/10), AdamW lr=1e-4, 10k warmup, 1M decay, 660k steps × 10 epochs. Stage 2 = **CLIP-style contrastive** between CDS embeddings and amino-acid embeddings from frozen ProtT5-XL-UniRef50 (half-precision); 500k CDS/protein pairs, 256-d projection head. Effect: codon clustering by AA jumps ARI 0.166→0.498, FMI 0.325→0.596.
- **mRNABench joint objective** (Shi2025 §5.1): L = α·L_MLM + (1−α)·L_CL.
  - Pure CL → good on global tasks, poor on local.
  - Pure MLM → opposite.
  - Small CL weight added to MLM boosts global without hurting local.
  - **Orthrus+MLM** (Mamba, 10 M params) matches/beats Evo2-7B on 6/10 datasets — suggests **objective > parameter count** for mRNA global tasks.

## 5. Span Corruption / T5-style

- Not explicitly used by reviewed nucleotide FMs in input corpus. Closest analogs: DNABERT/3UTRBERT contiguous span masking (§1.3) and RNAErnie subsequence masking (§1.4) — both are encoder-only span masking, not T5 encoder-decoder with sentinel tokens.

## 6. MDLM / Discrete Diffusion

- Not represented among the reviewed models in this input. Flag as gap in the nucleotide-FM literature covered here.

## 7. Structure-Aware Auxiliary / Multi-Task Objectives

- **OmniGenome** (Yang2025): three simultaneous objectives, mutually-exclusive per sample:
  1. **L_Str2Seq**: mask 15% of concatenated sequence+structure tokens; reconstruct by CE. Teaches structure-conditioned sequence completion.
  2. **L_Seq2Str**: per-position 3-way classification over {(, ), .} via linear head on encoder, supervised by ViennaRNA MFE pseudo-labels → SSP pretraining head.
  3. **L_MRLM**: standard 5% MLM on bases (sequence-only, no structure leakage).
  - **Mixing**: 70% of sequences → Seq2Str + MRLM; 30% → Str2Seq + MRLM (empirical balance).
  - **Pseudo-labels**: ViennaRNA 2.6.4 MFE on ~1.1 M OneKP transcripts (1,124 plant species); dedup, <50 nt dropped, CD-HIT-EST + blastn filtered (sim ≤80%, e-val 1) vs benchmarks.
- **ERNIE-RNA** (Wang2024): standard 15% MLM + structural inductive bias injected through attention prior (not an added loss term) — achieves structure-awareness without multi-task head.
- **AlphaGenome** (Avsec2025): **not a language model, not self-supervised**. Supervised multitask regression over 5,930 human + 1,128 mouse tracks across 11 modalities.
  - Stage 1: 4-fold CV on reference intervals with random shift + 50% reverse-complement augmentation → fold-specific + all-folds teacher models.
  - Stage 2: **distillation** — single student learns from ensemble of all-folds teachers on augmented + randomly mutated sequences; student is the VEP-deployed model.

## 8. Multi-Task (supervised) vs Self-Supervised — summary

| Objective | Embeddings | Generative | Zero-shot VEP | Local tasks | Global tasks |
|---|---|---|---|---|---|
| MLM (standard/span) | bidirectional, strong | no | limited | strong | weaker |
| AR/CLM | unidirectional | yes | yes (likelihood ratio) | moderate | strong |
| HELM-HXE | same as base + codon prior | same as base | same + synonymous-aware | better on low-entropy corpora | same |
| Joint MLM+CL | bidirectional + semantic | no | no | strong | strong |
| OmniGenome multitask | structure-aware | no | limited | strong (SSP built-in) | moderate |
| AlphaGenome supervised | track-supervised | no | direct regression | very strong on target tracks | n/a |

## 9. Evo's heuristic — which objective for which downstream task

- **Variant effect prediction (zero-shot)** → AR/CLM (Evo 2, HyenaDNA) via log-likelihood ratio; reweighted-CE helps in repeat-heavy genomes (Brixi2025).
- **Token-level probing / RBP binding / modification sites** → MLM with span or k-mer-span masking (DNABERT, 3UTRBERT, RNA-FM, RiNALMo).
- **Motif / regulatory element discovery** → multi-level masking with motif priors (RNAErnie) or structure-aware multitask (OmniGenome).
- **Codon-level / CDS tasks (TE, stability, expression) with codon-biased corpora** → HELM-HXE on top of either MLM or CLM; gains scale with codon-usage bias.
- **Global mRNA properties (half-life, localization, TE)** → joint MLM+CL with small α on CL (Shi2025 Orthrus+MLM); or CLIP-style cross-modal CL to protein space (mRNABERT).
- **Generative design / long-range synthesis** → AR with sequence-length warmup (HyenaDNA) or multi-stage context extension (Evo 2 midtraining 32k→1M).
- **Supervised track prediction (regulatory genomics at scale)** → AlphaGenome-style distillation of multitask ensemble; not a foundation-model route.
- **Structure-sensitive tasks (SSP, fold-dependent function)** → OmniGenome triple-loss or ERNIE-RNA attention-prior MLM.

## 10. Cross-cutting caveats

- Low mask rates (<15%) risk underfitting (genomicBERT at 10%).
- k-mer MLM without span masking leaks via overlap — use contiguous spans (DNABERT, 3UTRBERT).
- Reweighted CE (×0.1 on repeats) required to calibrate AR on repeat-rich genomes (Brixi2025, following Benegas2025 GPN-MSA).
- NSP is universally discarded for nucleotide FMs (single-sequence inputs).
- Sequence-length curriculum / WSD schedules materially improve stability and final accuracy for long-context AR (HyenaDNA, Helix-mRNA, Evo 2).
- Objective choice can beat parameter count: Orthrus-10M+MLM ≥ Evo2-7B on 6/10 mRNA global tasks (Shi2025).
