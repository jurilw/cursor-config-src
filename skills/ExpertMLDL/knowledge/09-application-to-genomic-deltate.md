# Section 09 — Application to genomic delta-te embedding

Delta-te is a nucleotide-level embedding model that predicts context-dependent translation efficiency of human transcripts. Downstream tasks: supervised TE regression and generative sequence design. This section maps each paper's lessons onto delta-te concretely, then distils the cross-paper consensus into an actionable playbook.

## Paper-by-paper relevance

### Vaswani 2017 — baseline transformer recipe
- Inherited defaults: `d_model=512`, `h=8`, FFN inner = 4×, post-norm + residual, sinusoidal PE, Adam β2=0.98, warmup 4000, inverse-sqrt LR. Use these unless there is a reason to change.
- For nucleotide-level delta-te: replace BPE/word-piece with single-nucleotide or k-mer tokenization, and address quadratic attention for long transcripts.

### Mamba — direct precedent for nucleotide foundation models at >1M context
- Section 4.3 of Mamba is the strongest model precedent: HG38 pretraining, single-nucleotide tokenization, scaling laws across both model size (200K → 40M params) and context length (1K → 1M bp).
- TE depends on UTR + CDS context typically 1–10 kb; selective SSM keeps the entire transcript in context cheaply.
- Real-valued S4D-Real init is the right default for nucleotide data per Mamba's ablations.
- Mamba-1.4M (6 L × 128 W) is a known-good small-scale config — viable smoke-test before committing compute.
- **5× inference throughput** matters when delta-te embeddings need to be extracted across the full transcriptome.

### LeWorldModel — SIGReg as candidate JEPA regularizer
- If delta-te is trained as a JEPA (predict latent of one transcript region from another, or predict masked region's latent), SIGReg gives a single-hyperparameter anti-collapse regularizer; bisection-tunable λ is attractive when compute is limited.
- Caveat: SIGReg fails when intrinsic data dimensionality is much lower than embedding dim — relevant if delta-te embeddings end up dominated by a coarse axis like CDS-vs-UTR.

### Grafting — cheap operator search on a pretrained nucleotide LM
- Pretrain a delta-te-suitable backbone with a vanilla recipe, then graft Mamba-2, sliding-window attention, or Hyena variants at <2% pretraining cost.
- Transfer rules: L1-for-attention, L2-for-MLP, 50% interleaved replacement as the sweet spot.
- Apply locality metric L_k to identify which layers handle long-range vs local UTR/codon dependencies.

### UTR-LM — direct architectural template for delta-te
- 5' UTR-only transformer, 6 layers / 16 heads / 128 dim, MLM + secondary-structure prediction + MFE-regression auxiliaries, fine-tuned end-to-end for TE / MRL / EL / IRES. Reports SOTA on Sample-2019, Cao-2021, IRESpy benchmarks.
- Best published nucleotide-level model purpose-built for TE on human transcripts → strongest single baseline and closest precedent for architecture choices.
- Failure modes to avoid:
  - 1024-token cap is too tight (median human 5' UTR fits, but full mRNA — UTR + CDS + 3' UTR — does not).
  - No 3' UTR modeling.
  - No context-conditioning (cell type / tissue) — UTR-LM is one-size-fits-all per task. Delta-te's whole point is context-dependent TE, so this is where to extend.

### UTR-LM-Chu — direct precedent for delta-te (pretraining-side)
- 5' UTR transformer pretrained with masked-nucleotide + secondary-structure + MFE prediction is the closest published analog to delta-te.
- **Outperforms Cao-RF (handcrafted 3000+ features + RF) by 5% on TE Spearman R, by 8% on EL.**
- TE training data: **41,446 endogenous human 5' UTRs across HEK / PC3 / Muscle**, with both Ribo-seq RPKM and RNA-seq RPKM measurements per sequence. This is the kind of dataset delta-te needs but at nucleotide-level resolution, ideally context-dependent (cell-type tagged).
- Auxiliary MFE pretraining helped TE downstream → for delta-te, consider similar auxiliary heads (MFE, SS, possibly RBP-binding probability).
- Embedding dim 128 / 6 layers / 16 heads worked for 50-bp UTRs; for full-transcript context delta-te needs both a bigger context window (sparse attention or SSM) and probably a larger hidden dim.

### Fei 2022 (AGI) — conceptual scaffolding for context-conditioned delta-te
- Intermodal attention + prompt-token-controlled task framing suggests delta-te v2 could express cell-type / tissue / condition as a prompt token rather than a separate head — analogous to T5 / FLAN. Bookmark for after v1 lands.

### TiViT — frozen-LM-as-feature-extractor recipe
- Layer-by-layer linear probe on Evo / Evo2 / RNA-FM / NT / UTR-LM hidden states, with intrinsic-dim screening to pick the right layer, gives a strong baseline before training anything new — and a sanity check that any new architecture actually beats frozen-FM features.

### Seq2Image — not relevant
- CGR + Rips for nucleotide-scale delta-te is unlikely to compete with sequence transformers; data scale (10⁴–10⁵ transcripts) is large enough that learned embeddings dominate hand-crafted topological features. Skip.

### PRESAGE — design lessons for delta-te
- Multi-source feature aggregation with per-source learned attention is a strong baseline. For delta-te, sources could include 5' UTR LM embedding, 3' UTR LM embedding, codon-optimality score, RBP binding score, MFE, ribosome occupancy from other cell lines.
- Their finding that a simple aggregator beats a complex generative model on a relatively small dataset is a strong prior for delta-te (which will also be relatively small).
- Saturation at ~20% of training data suggests an upper bound on data efficiency — consistent with cross-context (cross-cell-type) data being more valuable than within-context depth.

### CALM — limited direct relevance
- Methodological takeaway only: self-consistency across diverse "languages" can substitute for ground-truth labels — analogous to self-consistency across cell types or replicates if delta-te ever needs that.

### Ctrl-DNA — direct precedent for nucleotide-level constrained generation
- HyenaDNA as policy + Enformer-style cell-type reward + Lagrangian constraints is a complete recipe for "design a UTR with target TE in tissue X while suppressing TE in tissue Y." Replace MPRA enhancer/promoter rewards with delta-te-derived TE estimates.
- Constraint-feasibility caveat (THP1 case) generalizes: distribution-skewed data limits achievable δ.

### UTRGAN — direct precedent for 5' UTR generation with explicit TE optimization
- 5' UTR (delta-te's region of interest), human, 64–128 bp range. MTtrans-3R TE optimization is the closest published cousin to "design for delta-te."
- Concrete numbers to beat: **32-fold mean TE increase post-optimization; 53% reduction in negative-MRL motifs.**
- Delta-te should aspire to drive a more mechanistically faithful gradient than MTtrans-3R provides — e.g. context-dependent on the downstream CDS, which UTRGAN explicitly does not capture.

### Coley (Rissom et al.) — methodology for choosing between candidate nucleotide foundation models
- Compute KNN feature-alignment scores on a panel of pretrained nucleotide LMs (Nucleotide Transformer variants, HyenaDNA, RNA-FM, UTR-LM, Helix-mRNA) against TE-bin labels (or similar discrete proxies). Pick top-2 by alignment score for full delta-te fine-tuning.
- Spearman of pairwise distances between candidate-model embedding spaces reveals which pairs are complementary (low correlation) vs redundant (**ρ ≈ 0.75 like ESMC vs ProtT5**).

### FedGround — federated grounding as a route to multi-cohort delta-te training
- Relevant if delta-te needs Ribo-seq from multiple labs / hospitals / pharma (privacy-sensitive especially for patient-derived translatomes). FTL-FM is the playbook:
  - **Setting 1 (FM → DM):** pretrain a generic nucleotide LM centrally, distil to local domain models trained on each centre's Ribo-seq / mass-spec proteomic readouts. Wang et al.-style distribution-matched distillation could pre-select public transcripts close to a centre's expression profile.
  - **Setting 3 (co-optimise):** FedCoLLM-style mutual KD between a central nucleotide LM and locally fine-tuned delta-te heads, then aggregate via secure aggregation.
  - **PEFT-in-FL:** LoRA / adapter-only updates — the trunk is huge and nobody wants to ship full weights.
  - **Offsite-Tuning:** ship a compressed emulator of the nucleotide LM + adapters to each centre, collect adapters back, plug into the full model centrally. Protects model ownership.
  - **Privacy concrete:** DP-SGD / DP-FTRL on TE-head gradients; secure aggregation across centres for adapter updates; HE only for inference-time TE queries.
- Red flags: FedNLP-style benchmarks are NLP-only; nothing in the survey validates federated PEFT on regression tasks like predicting TE log-fold-changes, and no seed-variance numbers exist.

### Dupoux 2026 — indirect relevance
- "Active SSL + goal-directed SSL" maps loosely onto active learning over Ribo-seq experiments (which transcripts to profile next given current model uncertainty), but the paper is silent on biology.
- Strongest take-away: pretrain → fine-tune is "a first step but not enough" — argues for continual-learning hooks (new translatomes arriving over time) rather than a frozen post-training model.

---

## Atta's consolidated playbook for delta-te

1. **Architecture: SSM-backbone over long-context attention.** Selective SSM (Mamba) is the default trunk — full transcript (1–10 kb, up to 1 M bp scaling demonstrated) in context, 5× inference throughput for transcriptome-scale embedding extraction, real-valued S4D-Real init. Vanilla transformer recipe (`d_model=512`, h=8, FFN 4×, post-norm, Adam β2=0.98, warmup 4000) is the fallback for any attention-only ablation. Smoke-test at Mamba-1.4M (6 L × 128 W) before scaling.

2. **Pretraining objectives: MLM + structure auxiliaries, optionally JEPA.** Inherit UTR-LM-Chu's stack (masked-nucleotide + secondary-structure + MFE regression) — it bought 5% TE Spearman and 8% EL over Cao-RF, so the structure auxiliaries are load-bearing, not decorative. If going JEPA-style for region-to-region prediction, use SIGReg as the anti-collapse regularizer (single λ via bisection), but watch for collapse-onto-CDS-vs-UTR axis if intrinsic dim is low.

3. **Tokenization and context.** Single-nucleotide tokenization (per Mamba HG38 precedent and UTR-LM-Chu). Avoid the 1024-token cap that limits UTR-LM — must fit 5' UTR + CDS + 3' UTR jointly, since context-dependent TE is the whole point. Hidden dim ≥ 128 (UTR-LM-Chu's working point for short UTRs); plan to grow with context length.

4. **Context-conditioning is the differentiator vs UTR-LM.** Cell type / tissue / condition should enter as a prompt token (Fei-2022 AGI scaffolding) rather than a per-task head. This is delta-te's reason to exist; UTR-LM and UTR-LM-Chu explicitly do not do it.

5. **Baselines you must beat before claiming a new architecture wins.** (a) Frozen-FM linear probes per TiViT — layer-by-layer over Evo/Evo2, RNA-FM, NT, UTR-LM with intrinsic-dim screening. (b) UTR-LM / UTR-LM-Chu fine-tuned on 5' UTR portion. (c) PRESAGE-style multi-source aggregator (5' UTR LM + 3' UTR LM + codon optimality + RBP + MFE + cross-cell-line Ribo-seq). The PRESAGE prior — simple aggregator beats complex generative on small data, saturating ~20% — applies directly.

6. **Foundation-model selection before fine-tuning.** Run Coley/Rissom-style KNN feature-alignment scoring of candidate trunks (NT variants, HyenaDNA, RNA-FM, UTR-LM, Helix-mRNA) against TE-bin labels. Take top-2 by alignment for full fine-tuning; use Spearman of pairwise distances to pick *complementary* (not redundant, ρ ≈ 0.75 = redundant) pairs for ensembling.

7. **Operator search comes after, not before, the first working backbone.** Pretrain the vanilla recipe; then graft Mamba-2 / sliding-window / Hyena at <2% pretraining cost, using L1 alignment for attention layers, L2 for MLP, 50% interleaved replacement as the sweet spot. Use the locality metric L_k to identify long-range vs local-codon layers.

8. **Generation and federation are downstream, but plan the seams now.** For controllable design, Ctrl-DNA's HyenaDNA-policy + cell-type-reward + Lagrangian-constraint recipe transfers directly with delta-te as the reward — beat UTRGAN's 32-fold TE / 53% negative-MRL-motif reductions. For multi-cohort Ribo-seq (privacy-sensitive translatomes), use FTL-FM Setting 1/3 with LoRA-only updates and Offsite-Tuning to protect trunk weights; expect to validate federated PEFT on TE regression yourself, since the literature does not. Build continual-learning hooks (Dupoux 2026) so new translatomes can be ingested without retraining from scratch.
