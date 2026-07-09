# 09 - Generative Sequence Design

This section covers generative sequence design approaches for nucleotide/RNA foundation models. Part 9 of 10.

## 1. Generative capability landscape (which models can actually generate)

- Encoder-only MLM models cannot natively sample sequences: DNABERT, NT v1/v2, genomicBERT, RNA-FM, RiNALMo, RNAErnie, BiRNA-BERT, ERNIE-RNA, MRM-BERT, 3UTRBERT (GroupA; GroupC; GroupD; GroupF). They can produce masked-token fills but not autoregressive sampling.
- AlphaGenome is a supervised predictor only; it cannot propose new sequences (GroupA).
- HyenaDNA is autoregressive (next-nt) so sampling is possible, but de-novo generation is not demonstrated in the paper; focus is discriminative (GroupA).
- RNA-GPT (Xiao2024) is RNA-sequence-to-natural-language; it generates text descriptions, not sequences, and exhibits frequent hallucination (wrong species, invented disease links) so it is not deployable as a validation tool (GroupE).
- Generation-capable models covered here: Evo 2 (AR DNA), GEMORNA-CDS and GEMORNA-UTR (AR mRNA) (Zhang2025), NTv3 (MDLM on DNA) (Boshar2025), RNAGenesis (continuous latent diffusion + AR decoder) (Zhang2024), AIDO.RNA (discrete diffusion on RNA) (Zou2024), HELM-CLM (AR mRNA) (GroupD), OmniGenome (MLM + GA wrapper) (Yang2025), Helix-mRNA (CLM, untested for generation) (GroupD).

## 2. Autoregressive generation (AR)

### 2.1 Evo 2 (DNA genome-scale AR)
- Flagship generative DNA LM (GroupA).
- Unconstrained generation of mitochondrial genomes (~16 kb) from a 3 kb human mtDNA prompt: 250 sequences; MitoZ annotation recovers the canonical 22 tRNA + 13 CDS + 2 rRNA count; BLASTp homology spans fish through mammals; AlphaFold3 multimers fold to correct structures (GroupA).
- M. genitalium minimal genome (~580 kb) from 10.5 kb prompt: 10 generated genomes; ~70% of Prodigal ORFs have significant HHpred-Pfam hits vs 18% for Evo 1 131k (GroupA). ESMFold secondary-structure distribution matches native.
- S. cerevisiae chromosome III (~316 kb) from 10.5 kb prompt: 330 kb generated, predicted tRNAs, positioned promoters, intronic genes; tRNA and gene density below native but proteins retain sequence and structural similarity to yeast (GroupA).
- Dinucleotide frequencies match mm39 reference (naturalness preserved); uniform-sampling baseline fails (GroupA).
- Red-teaming for human viruses: generations are effectively random in that domain, confirming data-exclusion mitigation (GroupA).

### 2.2 GEMORNA-CDS (Zhang2025) — Seq2Seq protein->CDS
- Encoder-decoder Transformer, 12+12 layers, 8 heads, d=128; trained on ~1M mammalian protein-CDS pairs (115 species, Ensembl) with triplet-consistency filtering (GroupE).
- AA preservation is hard-coded by source conditioning (protein -> CDS, one codon per position); a property difficult to replicate in unconstrained nucleotide diffusion (GroupE).
- Inference sampling strategies from the same checkpoint: unbiased -> lowest CAI, most natural-like; biased (lower T); greedy (default) -> higher CAI and GC, lower U%; beam search -> further codon-optimality shift (GroupE).
- No CAI/GC pre-screening during training; codon biases emerge data-drivenly. Naturalness = exp(length-normalised log-likelihood) is the strongest single predictor of wet-lab expression (GroupE).

### 2.3 GEMORNA-UTR (Zhang2025) — decoder-only, filter-FT
- Decoder-only, 12 layers, 12 heads; d=144 (5'UTR), d=288 (3'UTR); 3'UTR model ~4x larger due to richer motif grammar (GroupE).
- Two-stage training: (i) pretrain on ~8M 5'UTRs + ~2M 3'UTRs (RefSeq/UTRdb, mammalian); (ii) fine-tune on 800k top-MRL 5'UTRs (Pred-5UTR GRU) and 200k top-stability 3'UTRs (Pred-3UTR TextCNN). Conditioning is by dataset filtering, not token conditioning (GroupE).
- UTR model requires FT because natural-UTR likelihood does not concentrate on high-MRL sequences (GroupE).
- AdamW lr 5e-4, linear warmup 1k, decay over 400k, bs 32/GPU x 4 grad accum, 2x L20 FP16 (GroupE).
- BLAST MIS confirms GEMORNA-UTRs are dissimilar to any natural UTR in pretraining (novelty, not memorisation) (GroupE).

### 2.4 HELM-CLM (GroupD)
- Conditional generation of antibody D+J given signal-peptide+V; evaluated with Frechet Biological Distance (FBD, Wasserstein on Gaussian-fit ESM-2 embeddings).
- HELM < XE at every sampling temperature T in {0.2..1.0} (better sample quality at matched diversity).
- Functional-property preservation via predicted-label MSE: HELM reduces MSE 2-31% vs XE; biggest wins on codon-biased datasets (MLOS, Tc-Riboswitches, mRFP).

### 2.5 Helix-mRNA and mRNABERT (GroupD)
- Helix-mRNA is CLM-trained so AR generation is trivially supported; no FBD/equivalent reported.
- mRNABERT mentions vaccine-sequence optimization but is predictive (MLM) only; generation would require Gibbs/iterative unmasking; no results shown.

## 3. Discrete diffusion (masked diffusion LM)

### 3.1 NTv3 MDLM (Boshar2025)
- Framing: MDLM = MLM with a diffusion-schedule mask rate instead of fixed 15%, so an MLM-pretrained encoder (NTv3 650M post-trained) can be re-purposed for generation with no new parameters or architecture change; only the LM head is re-used (GroupE).
- Advantages over AR (vs Evo/Evo2): bidirectional context preservation (critical for enhancer infilling inside a fixed plasmid or genomic background); fewer forward passes per sample than AR (GroupE).
- Training: linear noise schedule alpha_t = 1-t applied to the 249 bp enhancer slot inside the full STARR-seq reporter plasmid; AdamW, weight decay 0.01, squared-decay LR (init 5e-5, warmup 3B tokens to peak 1e-4, decay back to 5e-5), effective bs 32 on 2 GPUs, EMA decay 0.9999 (EMA weights outperformed raw) (GroupE).

### 3.2 AIDO.RNA (Zou2024)
- Adds a discrete-diffusion generative head atop an encoder backbone; iterative mask-then-denoise via probabilistic diffusion; supports unconditional and conditional (3D-structure-conditioned via gRNAde integration) generation (GroupC).
- Improves over gRNAde on 3D RNA inverse folding; the only plug-in-ready generative model among the RNA encoder family (GroupC).

### 3.3 OmniGenome (Yang2025)
- MLM + genetic-algorithm wrapper produces coherent RNA designs; structure-contextualized masking is what enables this — without SNT an MLM produces near-random bases (3/100 puzzles solved vs baseline) (GroupF).
- Generalization: any MLM-pretrained FM with structure-context tokens can be re-purposed as a generative designer without diffusion or AR decoding (GroupF).

## 4. Continuous latent + AR decoder (RNAGenesis, Zhang2024)

- Pipeline: frozen BERT-style 32-layer encoder (~1B params, hybrid N-gram tokeniser) -> Q-Former (BLIP-2 style, K=16 learned queries, hidden D=160) compresses variable-length RNA to z in R^(16x160) -> DDPM epsilon-prediction denoiser on z -> AR Causal Transformer decoder (ProGen2-small) reconstructs nucleotides from z (GroupE).
- Rationale for continuous latent: avoids padding/truncation pathologies of discrete diffusion over nucleotides; variable-length generation native (GroupE).
- Decoder + Q-Former trained 2 epochs on 1.1M ncRNA (Ensembl) on 2x A100 80GB (GroupE).
- Structure branch (SE(3) flow matching): IPA Transformer (AlphaFold / RNA-FrameFlow-style); nucleotide frames via 3D translation of C4' + rotation of C3'-C4'-O4' triangle; used for de novo 3D generation and inverse folding with RhoDesign GVP encoder (GroupE).

## 5. Inference-time steering mechanisms

### 5.1 Beam search + oracle (Evo 2)
- Beam search over 128-bp chunks scored by an Enformer + Borzoi ensemble for predicted chromatin accessibility; controls peak location and width; designs encode Morse-code messages ("LO", "ARC", "EVO2") on mouse chrX:52,051,929-52,123,468 (GroupA).
- AUROC grows log-linearly with beam width — first demonstrated inference-time scaling law in biology (GroupA).

### 5.2 Classifier-free guidance for discrete diffusion (NTv3)
- Activity binning into 5 bins; labels injected via adaptive LayerNorm (same conditioning mechanism as species in post-training); during training 10% of labels are masked, jointly training a supervised classifier head alongside MDLM loss (GroupE).
- Sampling: CFG adapted for discrete diffusion, gamma = 2.0 inverse temperature, 50 denoising steps (GroupE).
- Two CFG modes: activity-specific (conditional = bin given promoter, unconditional = masked label same promoter); promoter-specific (conditional = high-activity + target promoter, "unconditional" = high-activity + alternative promoter) — CFG pushes denoising away from alt-promoter features (novel dual-promoter formulation) (GroupE).

### 5.3 Latent-space gradient guidance and latent beam search (RNAGenesis)
- Gradient guidance for differentiable rewards: train reward R_xi on latent; at each step compute z_0_hat = (z_t - sqrt(1-alpha_bar_t) epsilon_theta) / sqrt(alpha_bar_t); add lambda grad_{z_t} l(r*, R_xi(z_0_hat)) to the noise prediction. Classic diffusion classifier guidance in RNA latent space. Can converge to local reward optima (GroupE).
- Beam search over latent diffusion paths (Algorithm 1) for non-differentiable rewards (RNAfold MFE, ss-similarity): B beams, K expansions per step with added noise sqrt(1-alpha_bar_t) epsilon; keep top-B by reward R(z_0_hat). Default B=1, K=8 for sgRNA design (GroupE).
- Composition: gradient guidance for smooth optimisation + beam search for exploration -> precision plus diversity (GroupE).
- Reward functions used in practice: sgRNA cleavage classifier trained on 154 in-vitro DNA-cleavage datapoints (Jiang et al. BLADE SELEX); beam-search reward = ss-similarity(WT) x MFE/MFE_WT; final ranking by 5-round BLADE-SELEX enrichment classifier (GroupE).

## 6. Conditioning mechanisms

- adaLN (NTv3): single interface re-used for species, activity bin, promoter-context, and extensible to cell type / assay with no architectural surgery — cleanest reusable pattern in the group (GroupE).
- Cross-attention conditioning (GEMORNA-CDS): protein source conditions codon decoder, guarantees AA identity by construction (GroupE).
- Dataset filtering as conditioning (GEMORNA-UTR): train on top-MRL or top-stability subsets to steer the unconditional LM; avoids needing explicit tokens (GroupE).
- Structure conditioning (AIDO.RNA): 3D structure via gRNAde integration drives discrete-diffusion inverse folding (GroupC).
- Context/scaffold conditioning (NTv3, MDLM): fixed plasmid/genomic flanks around a generated slot — bidirectional context, native to MDLM, infeasible for causal AR (GroupE).

## 7. Constrained generation

- AA preservation (CDS): native via AR source conditioning (GEMORNA-CDS); hard for MDLM (would need constrained sampling + codon-aware decoding); hard for latent diffusion (latent does not expose AA structure) (GroupE).
- Non-differentiable constraints (MFE, codon-pair bias): latent beam search handles natively (RNAGenesis); AR and MDLM would need classifier proxies (GroupE).
- In-context infilling / fixed scaffold: MDLM native; AR cannot do it left-to-right; latent diffusion possible but needs encoder re-pass (GroupE).
- Manufacturability, codon bias, GC: emerge from decoding choice in GEMORNA-CDS (greedy/beam shifts CAI and GC without explicit constraint) (GroupE).

## 8. Quantitative wet-lab results

### 8.1 mRNA therapeutics — GEMORNA (HEK293T / HepG2 / mouse, Fluc2P and NanoLuc luciferase, LNP in vivo)
- Fluc2P CDS only, 48h (vs biLSTM-CRF): 20x; full-length Fluc2P mRNA (vs IDT CDS + alpha-globin UTRs): 41x; vs BNT162b2 UTRs + pGL4.11 CDS: 8.2x HEK293T, 15.9x HepG2 (GroupE).
- Full-length hEPO (in vivo 24h BALB/c tail vein, 3 ug LNP): 15x vs codon-opt CDS + BNT162b2 UTRs (GroupE).
- circRNA NanoLuc (HEK293T): durability 3x at 72h/24h; expression maintained 144h (GroupE).
- circRNA EPO: 13.8x accumulated expression in vitro; 144h/24h ratio 46.5% vs 2.5% benchmark (GroupE).
- circRNA EPO in vivo: 121x at 24h, sustained 6-168h (GroupE).
- circRNA CD19 CAR in primary human T cells: 28x vs Benchmark-1 (CAI-opt) at 24h; 5.6x vs patented Benchmark-2; 50% CD19-CAR+ at 120h vs <72h; wipes out NALM-6 in cytotoxicity assay (GroupE).
- Spike-protein COVID vaccine: higher antibody titers than BNT162b2 + LinearDesign across timepoints (BALB/c, 1-3 ug LNP, n=5) (GroupE).
- Pearson r between in-silico naturalness and wet-lab (Bicknell m1Psi human): r = 0.92 (half-life), r = 0.96 (in-vivo expression) (GroupE).
- Leppek unmodified mRNA: naturalness weaker; U% and GC% dominate (innate-immunity uridine sensing) (GroupE).
- Cross-dataset ranking: naturalness > nucleotide-usage > CAI > MFE. CAI alone correlates poorly — codon-optimality metrics insufficient for modified mRNA (GroupE).
- GEMORNA-UTR: 5/12 5'UTR designs match-or-beat BNT162b2 on Fluc2P; HEK293T<->HepG2 consistency r^2 = 0.92; 8/10 3'UTRs match-or-beat BNT162b2 (GroupE).
- Cross-target UTR transfer: UTR pair performance does not transfer across protein targets (Fluc2P vs CD19 CAR r^2 = 0.096) — target-specific UTR optimisation is mandatory; no universal UTR exists (GroupE).

### 8.2 RNA aptamers and sgRNA — RNAGenesis
- IGFBP3 aptamer design: 25,600 sequences (bs=128 x 200) from FT on HT-SELEX A (13,802 post-6-round sequences). Lower seq + SS edit distance to SELEX set, lower MFE, higher GC vs RNA-FM+latent-diffusion baseline (GroupE).
- SPR on Biacore X100 CM5: RGen-aptamer-8 K_D = 4.02 nM, RGen-aptamer-9 K_D = 6.06 nM vs SELEX control 11.6 nM (small-n validation) (GroupE).
- sgRNA scaffold design (CRISPR-Cas9): 6/24 wet-lab designs significantly > WT; GFP reporter +13% editing; AAVS1 endogenous ~2x knockout at medium plasmid dose (RGen-6); B2M significant improvement; RGen-6 MFE -27.03 vs WT -24.10 kcal/mol (GroupE).
- Zero-shot transfer (trained on Cas9 cleavage only): CBE 2.5x (14.8% vs 5.5% WT); ABE modest; prime editing 1.2x, MFE -35.70 vs -31.61 (GroupE).
- 3D analysis (AF3, Boltz-2): mean pLDDT > 90; RGen-6 forms 56 vs 43 H-bonds with Cas9; MMPBSA binding free energy -388 vs -336 kcal/mol (GroupE).

### 8.3 Enhancer design — NTv3 (STARR-seq, Drosophila S2)
- 1,000 generated enhancer constructs validated in cellulo — largest wet-lab validation set in the group (GroupE).
- Activity-bin-conditioned generation (RpS12 promoter): 600 enhancers across 5 bins; measured STARR-seq activity stratifies monotonically with target bins; NTv3 designs extend the activity range beyond native enhancers (useful OOD direction) (GroupE).
- Promoter-specific generation: 150 NTv3 + 150 DeepSTARR-oracle-filtered random at matched compute. Fold-change activity (target / alt promoter): DSCP-specific 2.14x; RpS12-specific 4.37x; oracle-filtered baseline weaker -> direct CFG conditioning beats post-hoc oracle filtering at matched compute (GroupE).
- Motif enrichment distinguishes DSCP-specific vs RpS12-specific libraries, matching known promoter-type literature; GC/k-mer match native; BLAST vs dm3 confirms no training-set memorisation (GroupE).

## 9. Validation hierarchy (observed across papers)

- Tier 1 in-silico (cheap): likelihood / naturalness / model score; structural metrics (MFE, ss-similarity); oracle regressors (DeepSTARR, Pred-5UTR-MRL, Pred-3UTR-stability, ASO-efficacy models in RNATx-Bench) (GroupE).
- Tier 2 reporter cell assays (medium): HEK293T / HepG2 luciferase (Fluc2P, NanoLuc); STARR-seq in S2; GFP in HEK293T for CRISPR; EGFP + flow for base/prime editing (PEAR/BEAR) (GroupE).
- Tier 3 endogenous / in-vivo (high cost): mouse IgG titers for vaccines (C57BL/6J, n=5); EPO serum ELISA (BALB/c, n=4 tail vein); CD19-CAR cytotoxicity on NALM-6 in primary human T cells; endogenous AAVS1/B2M TIDE indels; SPR K_D on Biacore (GroupE).
- Tier 4 mechanistic: AlphaFold3 / Boltz-2 cofold; MDAnalysis H-bond counting; Uni-GBSA MMPBSA binding free energy — used post-hoc to explain why a design worked (GroupE).
- Gap relevant to delta-te: none of the four generative papers report ribosome profiling, polysome profiling, or direct TE assays. Luciferase output is a composite readout ~ TE x stability x lifetime; Ribo-seq / polysome data during validation will be informative beyond what these papers show (GroupE).

## 10. Failure modes and cautions

- Compositional generalization failure (mRNABench, section 07) flags all generative mRNA design: current models do not recombine learned regulatory elements correctly, so generated mRNAs with novel element combinations will have unreliable predicted properties (GroupD).
- RNA-GPT hallucination: assigned wrong species ("Plasmodium falciparum" for a non-P. falciparum sequence), invented disease associations — not ready as a validation tool for generated candidates (GroupE).
- Gradient guidance in latent space can converge to local reward optima; beam search compensates by exposing diverse high-reward regions (RNAGenesis) (GroupE).
- Uniform nucleotide sampling (naive baseline) fails to match dinucleotide statistics of real genomes (Evo 2 control) (GroupA).
- Long-context extrapolation: Borzoi degrades sharply outside the 524 kb training window; mixed-length curriculum (NTv3 1 kb to 1 Mb via sequential doubling, ~50B tokens per doubling after initial 10.5T at 1-8 kb) preserves short-range accuracy while scaling context (GroupE).
- Red-team OOD: Evo 2 generations on human viruses are effectively random, confirming training exclusion; confirms data-scoping as a viable safety control (GroupA).

## 11. Trade-offs across approaches

| Mechanism | AR codon (GEMORNA-CDS) | AR + filter FT (GEMORNA-UTR) | MDLM + adaLN + CFG (NTv3) | Latent continuous diffusion + grad / beam (RNAGenesis) |
|---|---|---|---|---|
| AA preservation (CDS) | native via conditioning | N/A (UTR) | hard — needs constrained sampling + codon-aware decode | hard — latent does not expose AA structure |
| Target expression level | temperature proxy only | filter training data | explicit bin conditioning | gradient guidance w/ regressor reward |
| Context-specific (promoter / cell) | no | no | CFG between two promoter conditionings (novel) | possible via cell-type classifier reward, untested |
| Non-differentiable constraint (MFE, codon-pair bias) | no | no | needs classifier proxy | beam search handles natively |
| In-context infilling / fixed scaffold | no (L->R only) | no | yes, bidirectional, native | possible but needs encoder re-pass |
| OOD beyond training distribution | limited | limited | demonstrated (enhancer activity > native range) | shown (K_D below SELEX control) |

Source: GroupE synthesis.

## 12. Design-pattern guidance for delta-te

- If differentiable TE predictor is available: latent-diffusion + RNAGenesis-style gradient guidance is the most natural fit (GroupE).
- If hard AA preservation in CDS is required: keep an AR codon-level decoder in the loop (GEMORNA-CDS pattern) (GroupE).
- If context-conditioned 5'UTR/3'UTR generation conditioned on CDS + cell type is required: MDLM + adaLN + multi-way CFG (NTv3 pattern, extended) is cleanest (GroupE).
- Pretraining-objective choice: MDLM shows you do not need a separate generation objective if you start from MLM — the same weights serve MLM and MDLM, strongest theoretical argument for masked over causal for any delta-te model that plans to generate (GroupE).
- Evo 2 paradigm generalizes: capable generative LM + sequence-to-function scorer (Enformer/Borzoi for epigenome, AlphaGenome for regulation, RNA-FM for translation) -> controllable design via beam search (GroupA).
- UTR target-specificity: conditional generation must be conditioned on downstream CDS / target gene; universal UTRs do not exist (r^2 = 0.096 across targets) (GroupE).
- Co-train a supervised classifier head with the generator (NTv3: 10% label masking) to enable CFG at sample time without separate reward networks (GroupE).
- Validation plan for delta-te should add Ribo-seq / polysome at tier 2/3; none of the surveyed generative papers report direct translational readouts (GroupE).
