# Section 10 — Open Questions for delta-te

*Atta (ExpertMLDL) — distilled from 16 papers. Each question is framed to be (a) falsifiable, (b) cheaper than the alternative, and (c) likely to change the design if answered. Format: **statement** → *how to test cheaply* → *what this changes*.*

---

## A. Architecture

### A1. Real-valued vs complex-valued SSM at scale on RNA
Mamba's DNA results (real-valued SSM) hold at 1.4M params over 1M bp, but the real-vs-complex tradeoff has not been measured at 100M+ params on RNA — where 5'UTR secondary structure is a more "continuous" folding signal that may benefit from complex state.
- *Test:* Train a 100M-param Mamba (real) and an S4-style complex variant on the same 5'UTR corpus, single seed pilot, compare TE-probe Spearman R.
- *Changes:* Whether the delta-te SSM backbone uses real or complex state — load-bearing for any structure-aware embedding.

### A2. Selective Δ as a biological boundary detector
Mamba's "boundary resetting" (Δ → ∞) was demonstrated only for packed-document training. Selective Δ may already be marking codon boundaries, splice junctions, or UTR/CDS transitions for free.
- *Test:* Train (or take pretrained) Mamba on transcripts; probe Δ values across a transcript and measure correlation with annotated boundaries (Spearman vs GENCODE annotations).
- *Changes:* If positive, we get free boundary supervision and may not need explicit codon-boundary tokens or auxiliary heads.

### A3. Single-nucleotide vs k-mer tokenization at delta-te scale
Mamba-DNA uses single-nucleotide and reaches 1M bp; delta-te targets 1–20 kb transcripts. Single-nucleotide may be overkill — or it may be load-bearing for codon-context translation.
- *Test:* Match-compute pretrain a 6-mer and a single-nucleotide tokenizer head on the same transcripts; evaluate on TE probe and codon-frame consistency.
- *Changes:* Tokenization choice cascades into context length, parameter count, and inference throughput.

### A4. Long-transcript inference cost (not training cost)
Mamba's 5× throughput vs Transformer is reported at training scale. For delta-te, we extract embeddings across ~200K transcripts × ~3 kb ≈ 600M bp — inference throughput dominates total cost.
- *Test:* Benchmark Mamba vs Transformer (FlashAttention-2) inference throughput at 3 kb and 20 kb context, fp16, single A100.
- *Changes:* If Transformer wins at inference at our context, the SSM scaling-law argument is moot.

### A5. Long-range context vs UTR-only
UTR-LM-Chu is 50 bp; full 5'UTRs go to thousands of bp. Whether we need long-context (Mamba, RetNet, FlashAttention-2 + scaled rotary) for full mRNA, or whether UTR-only is adequate, is unanswered.
- *Test:* Train UTR-only and full-mRNA variants of the same architecture, compare on TE probe across UTR-length deciles.
- *Changes:* Determines whether long-context infra (Mamba/RetNet) is required at all, or whether a vanilla 1024-token Transformer is sufficient.

### A6. Frozen-FM ensembling: Evo + UTR-LM concatenation
TiViT-CLIP + Mantis concat gave +3% over either alone. Open whether an Evo + UTR-LM concat (or cross-attention fusion) gives a free delta-te boost.
- *Test:* Compute mutual k-NN alignment score between Evo and UTR-LM embeddings on a transcript subset; if low alignment, concat the frozen embeddings and probe TE.
- *Changes:* If positive, we ship an ensemble baseline at near-zero training cost; if negative, single-backbone choice matters more.

---

## B. Pretraining Objective

### B1. JEPA-style latent prediction vs generative MLM for nucleotides
LeWorldModel and Dupoux2026 both argue latent-space prediction beats pixel/token generation for downstream understanding. Open whether a nucleotide-JEPA (predict held-out region's latent from flanking context) beats masked-token prediction for TE regression.
- *Test:* Match-compute pretrain MLM and JEPA variants of the same encoder on the same transcripts; compare frozen-feature TE Spearman R.
- *Changes:* Pretraining objective is the single largest design lever; this picks it.

### B2. SIGReg in nucleotide latent space
SIGReg's high-dimensional Gaussian prior may collapse if intrinsic dim of nucleotide sequence space is too low (as observed in Two-Room).
- *Test:* Estimate intrinsic dim of a baseline nucleotide LM's latents (TwoNN); if < ~30, SIGReg likely won't help and we should skip it.
- *Changes:* Whether the JEPA loss includes a SIGReg regulariser at all.

### B3. Right set of auxiliary heads
UTR-LM-Chu shows MFE auxiliary helps TE but SS auxiliary can hurt under truncation. Open which auxiliaries (MFE, SS, RBP tracks, codon usage, modifications) net-help delta-te.
- *Test:* One-at-a-time auxiliary ablation at fixed compute; rank by ΔSpearman on held-out TE.
- *Changes:* Auxiliary set in final pretraining recipe.

### B4. Auxiliaries when targets are context-conditional TE
UTR-LM's MFE/SS gains were measured against unconditional TE. delta-te targets ΔTE (Ribo-seq normalised by RNA-seq), so RNA stability is already partly controlled for — auxiliary gains may shrink.
- *Test:* Re-run UTR-LM auxiliary ablation with both TE definitions (unconditional and ΔTE) on the same data.
- *Changes:* Whether MFE auxiliary is worth its cost on the delta-te-specific target.

### B5. Architecture vs data prioritisation
PRESAGE found knowledge-source selection >> architecture for perturbation prediction, with feature-stack saturation at 20% of training data. Whether this generalises to delta-te is open.
- *Test:* Hold architecture fixed; sweep training-data composition (ribo-seq from 1, 3, 10 cell types) and measure TE-probe gains.
- *Changes:* If saturation reproduces, redirect compute from scaling to feature-stack expansion (RBP, modifications, cross-tissue Ribo-seq).

---

## C. Training & Reproducibility

### C1. Seed variance as a baseline requirement
None of the 16 papers reports seed variance on headline numbers. Mamba's 0.05–0.1 perplexity deltas in Tables 6–10 are likely within seed noise.
- *Test:* Budget ≥3 seeds per architecture cell from day one; report mean ± SD on every comparison.
- *Changes:* Eliminates the largest class of false positives in the delta-te ablation table.

### C2. Pretraining/eval transcript leakage
UTR-LM-Chu added the downstream library to pretraining. delta-te must enforce clean separation.
- *Test:* Build a leakage-checking script that hashes transcript IDs across pretrain/finetune/eval splits and fails CI on overlap.
- *Changes:* Trust in every reported delta-te number.

### C3. Pre-registered TE definition
Different normalisation pipelines (DESeq2 vs RPKM vs xtail) produce different "true" TE labels; choosing post-hoc invites cherry-picking.
- *Test:* Atta and Polly pre-register the TE definition (likely DESeq2-based ΔTE following Chothani et al.) before any model selection.
- *Changes:* All downstream comparisons become apples-to-apples.

### C4. Compute reporting standard
Ctrl-DNA reports 1–2h/A100, UTRGAN omits, Coley does no training. Scaling law for constrained-RL fine-tuning of genomic LMs is unmeasured.
- *Test:* Mandate GPU-hours-per-run reporting in the delta-te ablation table from day one.
- *Changes:* Makes the cost/benefit of every architectural choice visible — and lets us decide when a +1% gain is not worth a 4× compute hit.

---

## D. Evaluation

### D1. Frozen-feature ranking validity for backbone selection
Schmirler 2024 found that k-NN-alignment-vs-finetuning rank can disagree for protein LMs. Open whether this holds for nucleotide LMs.
- *Test:* Rank N candidate backbones by frozen TE-probe Spearman, fine-tune top 2 + bottom 1, check whether rank order is preserved.
- *Changes:* Whether we can use cheap frozen probes as the triage step or must always fine-tune.

### D2. Intrinsic-dim as a downstream-performance predictor
TiViT shows intrinsic dim of intermediate layers tracks downstream Spearman R for ViTs. Whether this transfers to nucleotide LMs is cheap to test.
- *Test:* Compute intrinsic dim per layer for Evo / UTR-LM / NT on a transcript subset; correlate with frozen TE-probe Spearman across layers.
- *Changes:* If positive, we get a free layer-selection rule and avoid grid-searching across all intermediate layers.

### D3. Cross-PLM neighbourhood complementarity as ensemble signal
Coley/Rissom 2024 shows different PLMs encode complementary biological signals (bird-protein global shift, squamate local shift). Whether this generalises to nucleotide-LM pairs is open.
- *Test:* Compute cross-space neighbourhood divergence between Evo and UTR-LM on a curated transcript set; high divergence flags a candidate ensemble pair (test with concat probe).
- *Changes:* Principled selection of which two backbones to ensemble, rather than concat-everything.

### D4. Beware tiny imbalanced test sets
Seq2Image's "p<0.005 on imbalanced test" is the warning. Apply same skepticism to small-RNA delta-te benchmarks if/when they appear.
- *Test:* Pre-register minimum test-set size, class balance bounds, and seed-variance reporting before publishing any benchmark result.
- *Changes:* Prevents the delta-te benchmark from becoming the next over-fit toy.

---

## E. Generation & Design

### E1. HyenaDNA vs Transformer policy at matched compute for constrained generation
Ctrl-DNA does not report this comparison.
- *Test:* Train HyenaDNA-policy and Transformer-policy at matched compute on the same constrained-design task (TE up, structure constraint); compare reward and constraint satisfaction.
- *Changes:* Whether the generative arm of delta-te can reuse the embedding backbone or needs a separate policy net.

### E2. PID-Lagrangian vs naive primal–dual
Ctrl-DNA flags PID-Lagrangian (Stooke 2020) as untested for nucleotide-constrained generation; Lagrange-multiplier tuning is the operational pain point.
- *Test:* Drop PID-Lagrangian into the existing Ctrl-DNA loop; compare wall-clock to convergence and oscillation amplitude on multipliers.
- *Changes:* Reduces tuning labour for every delta-te-aware design run.

### E3. Diffusion vs GAN/VAE for UTR generation
UTRGAN's VAE attempt failed; structure-aware diffusion has not been tried.
- *Test:* Train a small RNA-secondary-structure-conditioned diffusion model on UTRs; compare predictor-vs-real gap to UTRGAN baseline.
- *Changes:* If diffusion closes the gap, the generation arm pivots away from GAN entirely.

### E4. Predictor-stack reliability is the upstream bottleneck
Xpresso, FramePool, MTtrans are "good enough to optimize against, not to trust." A more reliable delta-te embedding-driven TE predictor would directly improve every downstream generative method.
- *Test:* Replace the reward predictor in Ctrl-DNA / UTRGAN with a delta-te-derived TE head; measure wet-lab TE delta on the top-50 designs.
- *Changes:* Justifies (or kills) the entire delta-te-as-design-substrate thesis.

### E5. Wet-lab validation cadence
UTR-LM-Chu's 211-design / 32.5% improvement story is compelling but underspecified (no replicate counts, no full distribution).
- *Test:* From day one, plan replicate counts (≥3 biological), full distribution reporting, and pre-registered success thresholds for any delta-te wet-lab readout.
- *Changes:* The credibility of the eventual delta-te paper.

---

## F. Transfer & Conditioning

### F1. Single-modality LM with cell-type prompt tokens vs full multimodal model
Fei2022's MFM ideal requires paired data at scale that does not exist for human transcripts. Pragmatic MVP: prompt-token conditioning.
- *Test:* Train identical encoder with (a) cell-type prompt tokens, (b) cell-type-specific adapters, (c) no conditioning; compare on cell-type-resolved TE.
- *Changes:* Settles the modality scope of the delta-te v1 release.

### F2. Grafting from a pretrained nucleotide LM
The Grafting paper validates only on DiTs (image gen). Open whether activation distillation works for an autoregressive nucleotide LM.
- *Test:* Graft a Mamba layer into a HyenaDNA / Nucleotide-Transformer at <2% pretraining compute; recover TE-probe Spearman vs from-scratch Mamba.
- *Changes:* If positive, delta-te skips pretraining entirely and grafts on top of an existing FM — order-of-magnitude cost reduction.

### F3. Federated LoRA on nucleotide LMs across centres
FedPETuning shows LoRA wins on RoBERTa under FL; whether it transports to genomic LMs with non-IID transcript expression distributions is unknown.
- *Test:* Simulate federated LoRA fine-tuning across 3 synthetic centres with skewed cell-type distributions; compare to pooled fine-tuning.
- *Changes:* Whether delta-te can support multi-centre wet-lab consortia without raw-data sharing.

### F4. Optimal split point for federated split-learning
SAP's privacy/utility curve gives the methodology for finding it on nucleotide LMs.
- *Test:* Sweep split point across encoder layers; measure TE-probe accuracy and gradient-leakage attack success rate.
- *Changes:* Concrete deployment recipe for keeping raw sequence and Ribo-seq on-prem.

### F5. Offsite-Tuning emulator compression for nucleotide LMs
Open whether emulator compression preserves enough of a trained nucleotide LM for local adapter fine-tuning without leaking base weights.
- *Test:* Compress a pretrained backbone into an emulator at 10× and 100× compression; measure TE-probe accuracy of adapter fine-tuned on emulator vs full base.
- *Changes:* Determines whether delta-te can be released as a privacy-preserving service.

### F6. DP-SGD noise on TE log-fold-change predictions
DP-utility curves are well-studied for binary classification but not for continuous log-fold-change targets.
- *Test:* Pretrain at ε ∈ {1, 4, 8, ∞} on a fixed transcript subset; measure ΔTE regression MSE.
- *Changes:* Whether DP guarantees are compatible with delta-te's quantitative output.

### F7. CreamFL-style multi-modal federation
Open whether a federation where centre A contributes Ribo-seq, centre B mass-spec, centre C polysome profiling can produce useful joint representations.
- *Test:* Three-centre simulation with held-out modality at one centre; measure cross-modality reconstruction loss.
- *Changes:* Unlocks (or rules out) a path to scale beyond any single lab's data.

---

## G. Meta / Roadmap

### G1. Autonomous delta-te (active acquisition)
If learning is currently outsourced to human experts, an autonomous delta-te decides which transcripts to profile next.
- *Test:* In simulation, compare random transcript selection vs intrinsic-reward-driven selection (held-out TE prediction error, novelty in representation space) for a fixed acquisition budget.
- *Changes:* Whether delta-te has a closed-loop wet-lab arm at all.

### G2. Data-wall critique
Quality Ribo-seq is finite. At what dataset size does scaling stop paying off for TE prediction?
- *Test:* Power-law fit on TE-probe Spearman vs Ribo-seq sample count across existing public datasets; extrapolate.
- *Changes:* Decides whether delta-te invests in more pretraining or pivots to active acquisition / better features.

### G3. System-M meta-controller
A meta-controller deciding when to do more SSL on raw RNA-seq vs more supervised fine-tuning on TE labels vs more active Ribo-seq acquisition.
- *Test:* Define a single scalar utility (TE-probe gain per GPU-hour or per wet-lab dollar) and run a bandit-style controller over the three actions in simulation.
- *Changes:* Replaces calendar-driven training schedules with a principled allocation rule.

---

## Out-of-scope flags (recorded but not actioned)

- FedGround is a survey — actual recipes live in cited primaries (FedPETuning, SAP, FedCoLLM, Offsite-Tuning).
- Dupoux2026 is a position paper — no empirical results to ablate against.
- Several Mamba and UTR-LM table deltas are within plausible seed noise and should not be cited as ablation evidence without re-running.
