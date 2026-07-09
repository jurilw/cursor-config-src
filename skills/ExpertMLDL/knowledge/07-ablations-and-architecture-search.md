# 07 — Ablations and Architecture Search

Atta's holy grail: a clean ablation matrix. Which design choices actually moved the needle vs which were noise. Architecture search via grafting (replace one operator at a time, keep weights), the cost of a clean ablation, and how to interpret negative results.

---

## Vaswani 2017 (Transformer) — Table 3 sweep

**Sweep:** heads, key dim, model size, dropout, label smoothing, positional encoding.

- **What moved the needle:** sweet spot at 8 heads × d_k = 64. <4 or >16 heads degrades. Reducing d_k hurts (compatibility is nontrivial).
- **What was noise (or close to it):** sinusoidal vs learned PE indistinguishable.
- **Regularization:** dropout 0.0 and 0.2 both worse than 0.1.
- **Atta's red flags:** single seed per cell; perplexity reported per-wordpiece only.

---

## Mamba — Selectivity / init / state-dim ablations (Tables 6–10)

- **Block-vs-layer decomposition:** architecture (H3 vs Mamba) is secondary to the inner layer (S4 vs S6). Mamba block ≈ H3 block when the layer is held fixed. *The operator, not the wrapper, is the lever.*
- **Selectivity decomposition:** selective Δ alone gives most of the selectivity gain; selective B + C alone is weaker; combined is best.
- **Critical knob:** N = 16 state dim with selective B, C — **1.0+ perplexity gain for ~1% extra params.** This is the headline ablation result.
- **Initialization:** S4D-Real init for language and DNA; complex S4D-Lin only for audio.
- **Atta's red flags:** all ablations at 350M scale — extrapolation to >1B unverified. No seed variance reported on perplexity deltas of <0.1.

---

## Grafting — Architecture search by operator replacement (keep weights)

The cleanest example in the input of "architecture search via grafting": replace one operator at a time, keep the surrounding weights, distill the replacement against the original.

- **Distillation objective is operator-specific:** L1 best for MHA distillation, L2 best for MLP. The regression objective is not interchangeable.
- **Layer-selection sweep at 50% replacement (Hyena-X), FID:**
  - interleaved 2.74
  - top-local 3.02
  - low-local 3.18
  - deep-only 4.00
  - full 100% replacement >140 FID
  - **Verdict:** interleaving is the right heuristic. Deep-only fails because layers 1–2 are non-local *and* layers 14–28 are also load-bearing.
- **Replacement-ratio sweep:** 50% interleaved is the sweet spot; 75% works only for SWA; 100% MHA replacement always fails.
- **Data scaling:** 10% → 20% of ImageNet improves FID consistently (~0.1 across all variants).
- **Atta's red flags:** single-seed FID per cell. Locality threshold k = 32 chosen post-hoc. ΔFLOPs accounting splits into op-FLOPs vs ft-FLOPs — Mamba-2 looks worse on ft-FLOPs (+77.89%) than the headline op-FLOPs reduction suggests.

---

## LeWorldModel — Hyperparameter / encoder / embedding-dim ablations

- **Insensitive (claimed):** SIGReg projection count M and integration knots.
- **Threshold-then-saturation:** embedding dim.
- **Encoder swap:** ViT vs ResNet-18 — comparable.
- **Negative result (worth flagging):** SIGReg fails on the Two-Room env — intrinsic dim is too low. *This is a useful ablation; it tells you when the method does not apply.*
- **Emergent behavior:** latent trajectories straighten over training without explicit regularization (cosine sim of consecutive velocities increases).
- **Atta's red flags:** "insensitive" claims often shown as a single curve without error bars. Embedding-dim threshold not quantified precisely.

---

## TiViT — Patching, overlap, depth, backbone, fusion

(Cleanest table consolidated in section 01.) Headline numbers worth preserving here:

- **Patch-overlap sweep at fixed P = √T:** 78.2 → 80.4 going 0 → 0.9 overlap.
- **Layer-depth curve:** intrinsic-dim peak coincides with downstream-acc peak. *Probe-where-the-geometry-peaks is a transferable heuristic.*

---

## UTR-LM (original) — Auxiliary-loss ablation: SS and MFE help on TE, not on MRL

- **Cleanest finding:** task-dependent value of auxiliary structural supervision. MRL ≈ Kozak-region task (no folding needed). TE ≈ global-stability task (folding helps).
- **Generalizable rule for delta-te:** if the readout depends on global structure, fold-aware auxiliaries pay off; if it depends on a local motif, they don't.

---

## Seq2Image — *No real ablation*

- Single ε, single split, no seeds. Paper claims "extensive experiments" but reports point estimates on one fixed split with no variance.
- **Atta's red flag:** treat all reported deltas as unsigned.

---

## UTR-LM-Chu — Pretraining-objective ablation table

Variants tested: baseline (MN-only on Ensembl) vs +DSL (downstream library) vs +SS vs +MFE vs +BF (handcrafted biology features).

- **MRL:** tiny differences across variants (Fig. 2b). Authors picked DSL + SS + MFE.
- **TE:** large differences (Fig. 3a–c). DSL + MFE wins; SS alone or DSL alone *can hurt*; BF only minor effect → dropped.
- **Predictor head ablation:** UTR-LM works with both ResNet-32 and a 1-hidden MLP. RNA-FM and RNABERT *only* work with the deep ResNet — suggesting their embeddings carry weaker linearly-decodable signal.
- **Atta's red flags:** all ablation values reported as point estimates without seed variance. Single train/test split per library (Rank Splitting). No held-out hyperparameter set reported.

---

## PRESAGE — Comprehensive ablation suite (the gold standard in the input)

1. **Architecture (head choice):** Linear (elastic net) ≈ kNN ≈ PRESAGE-MLP within ~3–30% on different metrics. *Architecture is not the lever.*
2. **Knowledge-source restriction (matched-input control):** PRESAGE(GO) ≈ GEARS, PRESAGE(GenePT) ≥ scLAMBDA, PRESAGE(scGPT) ≥ scGPT. Confirms the architecture is at least as good as competitors when input is matched.
3. **Knowledge-source addition:** +Perturb-seq is the largest single lever; combining all 40 sources adds only ~2–5% on top of Perturb-seq-only.
4. **Capacity:** Larger PRESAGE variant helps only on the genome-scale K562 dataset (Extended Data Fig. 6). *Capacity is dataset-conditional, not unconditionally good.*
5. **Train-fraction sweep:** 5%, 10%, 20%, 40%, 60%, 80% — saturates by ~20% on essential genes, ~40% on genome-scale.
6. **Attention attribution:** global weights favor model-derived embeddings (ESM, BioGPT) and Perturb-seq sources over knowledge graphs; GO Cellular Components is the only knowledge graph that stays high. Per-perturbation attention is biologically coherent (e.g., transcription-initiation genes attend to STRING).
- **Atta's red flags:** no seed-variance over training reruns (CIs are bootstrap over evaluation samples). 5-fold CV but the 5th fold is used for hyperparameter tuning and excluded from reported metrics — risk of fold leakage if the same fold structure is reused.

---

## CALM — SFT vs DPO vs self-consistency, and ground-truth control

- **Within self-consistency labels (Table 1):** SFT on majority-voted labels < DPO on majority-voted labels < CALM.
- **Ground-truth control (Table 2):** DPO/SFT with *ground-truth* labels does **not** beat CALM. Self-consistency labels can match supervised labels. Authors argue this is because chosen-but-incorrect samples often show better task understanding (Table 4 qualitative).
- **Cross-language scaling (Table 10):** more languages in the voting pool → higher accuracy and consistency, *including on untrained languages*.

---

## Ctrl-DNA — Clean ablations on constraint formulation and TFBS regularization (Table 2, 5 seeds)

- **Constraint formulation:** Lagrangian (Ctrl-DNA, ΔR = 0.33) > IPO (ΔR = 0.39 *but constraint-violating*) > Log-barrier (over-suppresses, ΔR = 0.16, target collapses).
- **TFBS regularization weight λ_max ∈ {0, 0.01, 0.1}:** motif correlation 0.16 → 0.43 monotonically, with no fitness/diversity loss. JURKAT shows λ_max = 0.1 also improves the optimization metric itself (Appendix Table 7). *TFBS reward is a useful inductive bias, not just a vanity metric.*
- **Atta praise:** 5 seeds, mean ± s.d., broad baseline matrix (8 baselines × 6 cell types), constraint-threshold sweep (3 values). The cleanest ablation in the input.
- **Atta's red flags:** no policy-backbone ablation (HyenaDNA-only); no replay-buffer ablation; no batch-size sensitivity; no learning-rate sensitivity. Lagrange-multiplier learning rate differs between datasets (3e-4 enhancer vs 3e-3 promoter) — unexplained.

---

## UTRGAN — Sparse, mostly qualitative

- **GAN vs VAE:** documented VAE failures (one-hot didn't converge; BPE failed to learn padding; produced GC ≈ 100% sequences). *Useful negative result.*
- **WGAN-GP vs DCGAN/WGAN:** justified by stability/no-overfitting claims, *not benchmarked*.
- **GC-content cap (65%):** post-hoc intervention; sequences still optimize.
- **Atta's red flags:** no batch-size, latent-dim, or architecture-depth sweep in the main text. Hyperparameters relegated to Supplementary 2.2; main paper has no LR, optimizer, or β1/β2 reported. Predictor reliance not stress-tested (no cross-predictor evaluation, no held-out predictor).

---

## Coley (Rissom et al.) — Embedding-space proxy validated against supervised ML

- **KNN feature-alignment correlates with supervised light-attention performance** at both global (model ranking matches) and per-class (ρ = 0.97) granularity.
- **KNN class-mixing predicts misclassification structure** in 8/10 DeepLoc classes.
- **Demonstrated value:** the proxy is informative as a pre-filter for which embeddings to bother fine-tuning.
- **Atta's red flags:** two datasets only (DeepLoc, PLA2G2). No sensitivity sweep on k (heuristic ≈ 10% of N; not ablated). No randomization control (e.g., shuffled labels). Pretrained-vs-fine-tuned ranking caveat acknowledged but not quantified.

---

## FedGround — Architecture-search-flavoured federated work

- **Method:** FedAdapter dynamically adjusts adapter depth and width during FL training (online NAS under comm-efficiency constraint). HLoRA assigns heterogeneous LoRA ranks per device. B-DISTIL distills a large pretrained model into an *ensemble* of smaller models so accuracy/latency can be tuned at inference by adding members.
- **Ablations:**
  - SAP cut-point ablation: utility ↓, privacy ↑ as more layers move to the client. *Monotone trade-off, no free lunch.*
  - HomoDistil iterative pruning + distillation outperforms one-shot distillation on BERT-base by maintaining a small student-teacher gap throughout training.
  - BERT-of-Theseus: random module replacement with growing replacement probability p — a progressive curriculum form of distillation. (Conceptual sibling of grafting.)
- **Atta's red flags:** none of these run with multiple seeds; no negative controls (no comparison to "just distill from scratch with the same FLOPs").

---

## Dupoux 2026 — Falsifiable architectural claims (cited evidence, not produced)

Three falsifiable architectural claims:

1. System A and B alone (without M) cannot reproduce flexible imitation, sleep-replay, or social learning.
2. A predominantly *fixed* (evolutionarily hardwired) System M policy is sufficient even for human-like learning modes (Appendix B argues communication and imagination can emerge from a fixed M).
3. V-JEPA-style latent-space prediction beats pixel-space generative world models for physical reasoning (cites Garrido et al. 2025).

**Cited supporting ablations:** V-JEPA shows fast transfer to robotics (Assran et al. 2025); CURL (Laskin et al. 2020) reports contrastive vision pretraining matches hand-coded state for Atari RL; DreamerV3 (Hafner et al. 2023) generalises across domains with a single hyperparameter set.

**Atta's red flags:** the "fixed System M suffices" claim is *asserted, not tested* — no comparison against a learned meta-controller. The proposed unit-test / integration-test benchmark (per-system unit tests; integration tests like learning-speed-on-novel-videogame, hours-to-acquire-language at child-level) is not concrete enough to rerun.

---

## Atta's takeaway for delta-te — the minimum-viable ablation matrix

- **Operator-level grafting, not full retrains.** Fix tokenizer + outer wrapper, swap one operator at a time (attention block ↔ Mamba/SSM ↔ Hyena ↔ MLP-only), distill against the frozen original on a held-out chunk of UTRs. This is the Mamba and Grafting lesson combined — the *inner layer* is the lever, not the wrapper. Use L1 for attention-target distillation, L2 for MLP-target distillation. Test 50% interleaved replacement first; expect 100% replacement to fail.
- **Auxiliary-loss ablation, task-conditional.** Run the UTR-LM-Chu ablation cube (baseline / +DSL / +SS / +MFE) on *both* MRL-style and TE-style readouts. Expect MRL to be flat and TE to be sensitive — if the pattern doesn't reproduce, your task labels or your folding pipeline is wrong, not the model. Drop handcrafted biology features (BF-equivalent) unless they pay off here, since they didn't there.
- **Knowledge-source addition with matched-input controls (PRESAGE pattern).** For every external input you add (Ribo-seq tracks, RBP CLIP, codon-usage tables, structure probabilities), also report a matched-input control where competitors get the same input. This is the only way to separate "the architecture" from "the data". Expect one input to dominate (PRESAGE: Perturb-seq accounted for almost all the lift; the other 39 sources added 2–5% combined).
- **Seed × split × scale, with the budget you have.** Ctrl-DNA's 5-seed table is the bar. At minimum: 3 seeds × 3 splits per cell of the matrix, mean ± s.d. reported. *No single-seed deltas under 1.0 perplexity / 0.05 R²* should ever be claimed as real (Mamba's <0.1 perplexity gap is the cautionary case). One ablation cell with proper variance beats ten point estimates.
- **Negative-result discipline.** Pre-register the conditions under which each design choice should fail (LeWorldModel's Two-Room failure, UTRGAN's VAE collapse, grafting's deep-only-100% failure). A clean ablation matrix has expected-failure cells, and *they should fail*. If everything works in every cell, the matrix is too easy and the ablation isn't informative — go look for the regime where the method breaks.
