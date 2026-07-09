This section covers delta-te architectural recommendations synthesized from Evo's literature. Part 10 of 10.

## Task framing

- Delta-te = nucleotide-level embedding predicting context-dependent translation efficiency of human mRNAs; inputs span 5'UTR + CDS + 3'UTR; practical max ~13 kb, median human mRNA ~2.3 kb, long tail to >10 kb, extreme >100 kb (Xiong2025, Nguyen2023).
- Hard requirements: per-nt output, full-mRNA context, UTR+CDS coverage, TE prediction quality, generative capability, and mRNABench-style benchmarking (Xiong2025, Schiff2024).

## Tokenization recommendation

- Per-nt output is mandatory; rules out plain non-overlap 6-mer (DNABERT), BPE without a decoder upsampling, and BLT without a local decoder. Kept-in: single-nt (HyenaDNA/Caduceus/Evo 2), BioToken nt-channel, MxDNA + cross-attn, PatchDNA + local decoder, ChaRNABERT GBST without downsample (Nguyen2023, Schiff2024, Dalla-Torre2024, Medvedev2025, Bai2024, MoralesPastor2024).
- Codon-aware tokenization (GT-style) matches translation biology but forfeits nt resolution; workable compromises: (a) dual tokenizer a la mRNABERT (nt on UTR, codon on CDS); (b) nt tokens with codon-boundary-marker a la Helix-mRNA; (c) parallel codon channel at embedding layer while keeping nt output heads (Xiong2025, Helix2025, HELM2024).
- ChaRNABERT GBST offset enumeration naturally encodes reading-frame shifts at nt resolution — closest match to ORF awareness without losing per-nt output (MoralesPastor2024).
- Bai2024 finds 1-mer is the strongest fixed baseline; learnt tokenization complexity only warranted if it delivers clear mRNA-specific gains.
- BioToken-style inductive-bias annotations to inject: 5'UTR / CDS / 3'UTR boundary tokens, start/stop codon tokens, cap / polyA / uORF start tokens, m6A / pseudo-U modification site tokens (Medvedev2025).
- BioFM variant diacritics (Ǎ, Č, Ǧ, Ť) ablate to ~5% AUROC on variant tasks; strongly supports SNV-aware tokenization and avoids k-mer fragility to indels (BioFM, Eapen2025, Bai2024, DelVecchio2025).
- Conservation-guided patching (PatchDNA PhyloP) compresses 131 kbp manageably and focuses compute on functional UTR elements while preserving nt output via cross-attn; tissue-specific re-patching with Ribo-seq or RBP profiles is architecturally supported but untested (DelVecchio2025 §5.1).
- Avoid: 6-mer non-overlap, BPE without nt-decoder, any scheme that requires interpolation to produce per-nt embeddings (Dalla-Torre2024 NT, DNABERT).

## Architecture recommendation

- Context length is the binding constraint. Only HyenaDNA (≤1M), Evo 2 (≤1M), Helix-mRNA (12 288 tokens) and mRNABERT (3 066 via ALiBi extrapolation) stretch past ~4 kb; DNABERT 512 tokens, NT v1 6 kb, NT v2 12 kb, HELM 2 k, ERNIE-RNA 1 k, CodonBERT/CaLM ≲1 k are all insufficient for full mRNA (Nguyen2023, Brixi2025, Helix2025, Xiong2025, Dalla-Torre2024, HELM2024, Yin2024).
- Architectural paths that scale to full mRNA: (a) SSM / Hyena (HyenaDNA, Caduceus, Mamba-based Orthrus); (b) SSM + attention hybrid (Helix-mRNA, Evo 2 StripedHyena); (c) ALiBi-extrapolated transformer (BiRNA-BERT, mRNABERT); (d) patch architectures (PatchDNA local enc + deep global + local dec) (Nguyen2023, Schiff2024, Helix2025, Brixi2025, Xiong2025, Tahmid2024, DelVecchio2025).
- OmniGenome tested Mamba/Hyena and finds they underperform on RNA tasks — advantage of long-range inductive bias is wasted on typical-length RNAs; conflicts with HyenaDNA/Caduceus DNA long-range claims (Yang2025 vs Nguyen2023/Schiff2024).
- Reconciliation of Mamba vs transformer conflict: pure Mamba < transformer at ~1 k (HELM2024 Table 1); Mamba-hybrid (Mamba + some attention) > transformer at >2 k (Helix2025, Orthrus mRNABench). Delta-te operates in the long-context regime → hybrid is favored.
- Helix-mRNA at 5M params beats HELM 50M on same shared benchmarks — hybrid arch + nt resolution + long context > parameter count at mRNA scale (Helix2025).
- Preserve standard multi-head attention where feasible — attention maps recover RRACH (m6A), ARE (localization), and KH/RRM RBP motifs for free interpretability (Yang2024, Yang2025).
- Primary delta-te recommendation: either Evo 2 7B (single-nt, 1M context, pretrained on DNA + mRNA/ncRNA transcripts) as backbone, or PatchDNA-style long-context encoder with PhyloP-guided patching and BioToken annotation add-ons. Fallback for architectural simplicity: HyenaDNA (Brixi2025, DelVecchio2025, Nguyen2023).
- Evo 2 is AR → embeddings are left-context only; bidirectional workaround is reverse-complement-aware fusion or intermediate-layer forward-state concatenation (Brixi2025).

## Pretraining objective recommendation

- mRNABench finding: MLM + small-weight contrastive learning jointly beats either alone; Orthrus+MLM (Mamba, 10M params) matches Evo 2 7B on global transcript-level tasks — strongest guidance for delta-te's primary objective (mRNABench).
- For generation: masked discrete diffusion (MDLM) cleanly supports classifier-free guidance conditioning on target TE bin, cell type, UTR context (NTv3 pattern) (Boshar2025).
- AR remains useful where amino-acid preservation inside CDS is required — GEMORNA-CDS AA→CDS Seq2Seq zero-shot learns to avoid unwanted codon pairs, slippery sites, rare codons, and +1 frameshift motifs from cross-entropy alone (GEMORNA).
- Hybrid objective recipe: AR codon-level decoder for CDS + MDLM for UTRs gives both AA preservation and flexible UTR generation (Boshar2025, GEMORNA).
- Latent continuous diffusion (RNAGenesis Q-Former + latent diffusion) is fully differentiable end-to-end → enables gradient-based design against differentiable TE predictors; trade-off is loss of exact nucleotide-level control and an extra training stage (RNAGenesis).
- HELM HXE α=0.2 codon-hierarchy adds +8% over XE as a zero-cost bias — worth considering for CDS regions (HELM2024).
- Auxiliary Seq2Str loss with ViennaRNA MFE pseudo-labels (OmniGenome pattern) improves downstream RNA tasks by 1–5 F1 points even without structure at inference — avoids runtime cost while keeping most benefit (Yang2025).
- ERNIE-RNA base-pair attention bias gives zero-shot SS F1 0.55 and boosts 5'UTR MRL to R²=0.92 random — low-cost structural inductive bias add-on regardless of base architecture (Yin2024).
- mRNABERT CLIP-style contrastive alignment with ProtT5 AA embeddings (~500k-param head) lifted melting-point R² from 0.60 to 0.77; plausibly transfers to TE via codon-optimality signal (Xiong2025).

## Pretraining corpus recommendation

- Domain-matched small data beats domain-mismatched large data: 3UTRBERT (76M nt, 3'UTR-only) beats RNA-FM (23M sequences, ncRNA) on 3'UTR RBP tasks, but loses on CDS — specialization trade-off (Yang2024).
- Delta-te must cover full mRNA → cannot specialize to one region; curate human mRNAs from GENCODE with Ensembl annotations over scraping bulk RNA-seq (Yang2024, Chen2022, RiNALMo).
- mRNABERT's 18M human + multi-species mRNA corpus is the most directly relevant reference — larger than HELM's 15.3M antibody-only, more curated than Helix's 27M multi-phyla (Xiong2025, HELM2024, Helix2025).
- Pretraining on mRNA is NOT required for strong TE prediction — RiNALMo (pure ncRNA) beats UTR-LM (5'UTR-specialized) on TE; AIDO.RNA confirms general RNA representations transfer (Penic2025, Zou2024).
- But domain-adaptive continued pretraining on human mRNA/UTR is likely to help — AIDO.RNA-CDS demonstrates this cleanly on CDS tasks. Recipe: start from AIDO.RNA or RiNALMo, continue pretrain on GENCODE human mRNAs, then fine-tune for TE (Zou2024).
- Quality > quantity: RNAcentral-curated beats MARS-massive (AIDO.RNA); RiNALMo's aggressive clustering+sampling also helps (Zou2024, Penic2025).
- Evo 2's pretraining already includes mRNA/ncRNA + organelles + augmented exon-window data → strongest DNA-pretrained candidate for transfer to mRNA (Brixi2025).
- Sequence-similarity filtering cutoffs vary across papers (60/80/90%) — fix a principled threshold (cd-hit-est 80% default) and report it; cross-paper benchmark numbers are fragile (Yang2025, Yang2024, Wang2024).

## Fine-tuning strategy for TE prediction

- Per-nt TE regression head over selected intermediate layer (not final) — Evo 2 BRCA1 analysis used layer 26 for 40B; analogous mid-layer for 7B. Concatenate multi-layer embeddings a la Evo 2 BRCA1 classifier (Brixi2025).
- Use PEFT (IA³ or LoRA, ~0.1% params) on the TE regression head to avoid catastrophic forgetting of broad biological knowledge (NT recipe, Dalla-Torre2024).
- Modification-site awareness is a pure fine-tuning task — 3UTRBERT detects m6A at AUROC 0.98 cross-cell-line via [CLS] head without any modification signal in pretraining. Auxiliary heads per modification (MRM-BERT two-tower BERT + CNN on hand-crafted encodings) help most for rare mods (Am, m1A, AtoI); BERT alone suffices for m6A/m5U (Yang2024, Wang2024).
- Region-conditional embeddings via 5'UTR / CDS / 3'UTR segment-ID tokens (BERT-style) — lets one model serve all regions without specialization trade-off (Yang2024).
- Codon-only tokenizers break on UTRs (no triplets). Dual-tokenizer (mRNABERT) or nt + codon-boundary (Helix-mRNA) are the only configurations that capture both CDS codon structure and UTR nt resolution simultaneously — critical since CDS dominates TE variance but UTRs drive context-dependent TE (Xiong2025, Helix2025).
- Reference r/r² numbers to target or beat:
  - mRNABERT on human Ribo-profiling TE: R² 0.669, Spearman 0.814 at max_len 3066; mouse R² 0.649, Spearman 0.812 — strongest published nt-level TE number, 1.6–10.4× over prior RNA models (Xiong2025 Table 2).
  - ERNIE-RNA on Optimus 5'UTR MRL: R² 0.92 random / 0.86 human (ERNIE-RNA-conv) — 5'UTR-only synthetic MPRA task (Yin2024).
  - AIDO.RNA TE: 0.71; RiNALMo 0.69; UTR-LM 0.64; RNA-FM 0.59 on Cao2021 (Zou2024).
  - HELM Tc-Riboswitches Spearman 0.63 (riboswitch, not TE) (HELM2024).
  - mRNABench MRL Pearson: Orthrus+MLM 0.46 (RCC4/VHL); RiNALMo 0.74 on MRL-MPRA local synthetic UTRs (mRNABench).
- Naturalness score (exp of length-normalised log-likelihood) is a better predictor of m1Ψ-modified mRNA expression than CAI — adopt naturalness from delta-te's own LM head as auxiliary design metric, drop CAI (GEMORNA).
- Cell-type / modification-status conditioning is required: GC% and U% direction-of-effect depends on modification chemistry; a single unconditional TE model cannot cover both m1Ψ and unmodified mRNA (GEMORNA Bicknell, Leppek).

## Benchmarking strategy

- Mandatory: mRNABench MRL, MRL-HL-Pair, and HL tasks reported with both random-split (comparability) and homology-split (honest generalization) (mRNABench).
- Compositional-generalization test (Fig 7 protocol: Kozak × uAUG combinations) is a must-pass for therapeutic claims — all current FMs fail this; delta-te shipping without passing it would be indefensible (mRNABench).
- Evo 2 zero-shot mRNA decay correlation benchmark + new delta-te-specific TE correlation on Cao2021 / Xiong2025 splits (Brixi2025, Cao2021).
- NTv3 enhancer-beyond-native-range eval: OOD outputs can be intentional — delta-te should allow but flag them (NTv3).
- mRNABench neutral linear-probe ordering: Evo 2 > Orthrus > RiNALMo > mRNABERT > HELM > Helix-mRNA on transcript-level tasks; differs from individual-paper orderings (linear probing + standardized splits is the fairer comparison) (mRNABench).
- Always check benchmark split provenance — RNA-FM reports ArchiveII F1 0.941 on E2Efold family-overlap split; RiNALMo on proper inter-family holdout gets 0.72 (Chen2022, Penic2025).
- RNAErnie's 0.744 → 0.873 F1 gain on ArchiveII600 SS used a different (newer) split than RNA-FM's 0.941 — cross-paper SS numbers require caution (Wang2024).
- Long-range species classification (HyenaDNA headline) is irrelevant for delta-te — do not report it (Nguyen2023).
- Negative controls: matched shuffles, dinucleotide-preserved permutations, orthologous ncRNA, and scrambled-UTR baselines to guard against motif-surface learning (inherits from OmniGenome + BioFM + NTv3 practice).

## Generative design strategy

- Evo 2 + frozen TE-predictor scorer + inference-time beam search (128 bp chunks, score with predictor, continue off top-k) — directly reuses Evo 2's AlphaGenome-as-scorer template with TE predictor swapped in for Enformer/Borzoi (Brixi2025).
- Target-conditional generation: NTv3-style dual-context CFG — conditioned = target cell type + high TE; "unconditioned" = alt cell type + high TE — generates tissue-specific mRNA therapeutics (NTv3).
- CDS with strict AA preservation: GEMORNA-CDS AR Seq2Seq conditioned on protein; UTRs via MDLM; manual combinatorial assembly of 5'UTR + CDS + 3'UTR remains an open gap — no current model generates all three jointly with TE conditioning (GEMORNA).
- For non-differentiable constraints (codon-pair bias, slippery-site avoidance, MFE targets): beam search over latent (RNAGenesis) or rejection-with-guidance over MDLM denoising (Boshar2025, RNAGenesis).
- Differentiability matrix:
  - AR decoding (Evo 2, GEMORNA, RNAGenesis decoder): non-differentiable sampling → use auxiliary differentiable reward (GEMORNA-UTR with Pred-5UTR) or latent gradient guidance.
  - MDLM (NTv3): logits differentiable but sampling not; CFG sidesteps by changing conditioning, not sample.
  - Continuous latent diffusion (RNAGenesis): fully differentiable end-to-end — biggest technical advantage for gradient-based design against differentiable TE predictor.
- Scale is not required for generation — NTv3 8M beats Evo 2 1B on 106/106 NTv3-Benchmark tasks; GEMORNA small models (d=128–288) beat LinearDesign and BNT162b2 in wet lab. Curated mammalian + TE-labeled data + proper conditioning interface > raw parameter count (NTv3, GEMORNA).

## Uncertainty quantification / OOD detection

- Published gap: no current generative-design paper publishes per-design uncertainty intervals on predicted activity before wet-lab testing. Largest weakness of the subfield relevant to delta-te (NTv3, RNAGenesis, GEMORNA).
- Recommendation: conformal prediction on TE-predictor head + ensemble variance on LM-head likelihood → per-design uncertainty pair, used to downweight OOD designs in ranking.
- OOD flagging: compute latent-space distance to training set (RNAGenesis BLAST MIS pattern on generated vs natural aptamers); BLAST vs training corpus to guard against memorization (NTv3, RNAGenesis).
- NTv3 demonstrated OOD enhancer activity beyond native range — OOD can be intentional; flag but do not auto-reject (NTv3).

## Validation hierarchy (increasing cost)

- In-silico model-score, naturalness, oracle-TE prediction + uncertainty (filter obvious failures).
- OOD flag via latent distance + BLAST vs training set (NTv3, RNAGenesis).
- Cell reporter: Fluc2P / NanoLuc in HEK293T + HepG2, 24 h and 48 h; ratio 48h/24h as stability proxy (GEMORNA).
- MPRA / STARR-seq for libraries (NTv3 used 1 000 constructs).
- Direct TE readout: polysome fractionation; Ribo-seq + matched RNA-seq — none of NTv3 / GEMORNA / RNAGenesis / RNA-GPT does this; delta-te becomes distinct if it does.
- In vivo: mouse ELISA of target protein; antibody titers for vaccine targets.
- Mechanistic: AF3/Boltz-2 cofold + MDAnalysis H-bond counting + MMPBSA binding free energy — post-hoc explanation only.

## Scaling prior

- ChaRNABERT RNA-specific fit D_opt ∝ C^0.77 — delta-te should prioritize data over parameters; collect more mRNA tokens rather than scale width (MoralesPastor2024).
- 30–50M parameter sweet spot is consistent across MoralesPastor2024 and Bai2024 (NTv2-100M-backbone MxDNA); BioFM 265M is the next tier up (Bai2024, BioFM).
- Scaling plateau conflict: Uni-RNA claims plateau at 400M; RiNALMo (650M) and AIDO.RNA (1.6B) disagree — AIDO.RNA argues scale × data-quality interaction (Penic2025, Zou2024).

## Failure modes to avoid

- k-mer non-overlap tokenizers are fragile to SNVs and indels — rules out DNABERT-style for delta-te (Eapen2025, Bai2024, DelVecchio2025).
- Pure codon tokenization breaks on UTRs; pure transformer without ALiBi/long-context extension cannot fit full mRNA (HELM2024, Xiong2025).
- CAI-driven design underperforms for m1Ψ-modified mRNAs — LinearDesign (MFE + CAI) is beaten by naturalness-driven GEMORNA in wet lab (GEMORNA).
- LLM chat outputs (RNA-GPT) hallucinate species and disease links — do not use as a validation channel for generated sequences (RNA-GPT).
- "Universal UTR" assumption fails: GEMORNA shows r² = 0.096 across targets for UTR-pair performance. Delta-te embeddings must capture downstream CDS + upstream UTR + cell type context; decoupled generation will fail (GEMORNA, NTv3).
- All current FMs fail compositional generalization (Kozak × uAUG combinations) — any generative design without compositional validation is untrustworthy (mRNABench).
- Luciferase / ELISA readouts mix TE × stability × lifetime — cannot attribute to TE without polysome / Ribo-seq confirmation (GEMORNA, NTv3).
- mRNA stability ≠ TE; RNA-seq abundance ≠ TE; splice-efficiency ≠ TE — none of Evo 2 mRNA decay, AlphaGenome RNA-seq, or AlphaGenome splice predictions directly measure translation efficiency (Brixi2025, AlphaGenome2025).

## Open questions and conflicts

- How much of mRNABERT's 1.6–10.4× TE gain comes from ALiBi vs dual-tokenizer vs contrastive alignment? No isolating ablation (Xiong2025).
- Does DNA-pretraining transfer to mRNA despite T↔U and pre-spliced input? Evo 2 empirically yes for mRNA decay; NT UTR-separation probes positive; direct TE downstream not yet published for any of these models (Brixi2025, Dalla-Torre2024).
- Single-nt AR (Evo 2, HyenaDNA) vs bidirectional MLM (NT, DNABERT, genomicBERT) — delta-te is regression over whole mRNA; bidirectional context matters; reverse-complement-aware fusion may be needed when using AR backbone (Nguyen2023, Brixi2025).
- AlphaGenome has best regulatory output resolution but operates on DNA → cannot directly serve as delta-te backbone; ideal auxiliary teacher for multi-task distillation (AlphaGenome2025).
- Does annotation-token benefit (Medvedev2025) transfer to pre-spliced mRNA? CDS/exon-junction annotations likely yes; intron annotations N/A (Medvedev2025).
- Is PhyloP the right conservation score for mRNA? 4d-site PhyloP or PhastCons on synonymous sites may be more informative for coding regions (DelVecchio2025).
- Does learnt tokenization (MxDNA, ChaRNABERT GBST) rediscover codon structure on RNA data? Not probed — useful interpretability check (Bai2024, MoralesPastor2024).
- Two-level hierarchy (codon→AA, nt→codon-position) for HXE-style objective untested (HELM2024).
- ViennaRNA MFE as structure ground truth risks teaching thermodynamic biases rather than in-vivo structure; no paper addresses this — consider icSHAPE / DMS-MaPseq for human mRNAs (Yang2025).
- Modified-nucleotide chemistry (m1Ψ, m5C) — all current models assume A/U/C/G alphabet; modified-base tokenization is a real gap for mRNA therapeutics (GEMORNA).
- No public TE-conditioned generative model; no model jointly generates 5'UTR + CDS + 3'UTR with TE conditioning — GEMORNA has two separate models + manual assembly (GEMORNA).

## Concrete delta-te recipe (synthesis)

- Backbone: Evo 2 7B (single-nt, 1M context, DNA + mRNA/ncRNA pretraining) OR Helix-mRNA-style hybrid SSM + attention with mRNABERT dual-tokenizer strategy; fallback HyenaDNA.
- Tokenization: single-nt channel + codon-boundary markers + 5'UTR/CDS/3'UTR segment-ID + variant-aware diacritics + optional BioToken annotations (start/stop, cap, polyA, uORF, m6A sites).
- Pretraining: MLM + small-weight contrastive (mRNABench finding) + auxiliary Seq2Str on ViennaRNA/icSHAPE pseudo-labels + optional ProtT5 CLIP alignment; corpus = GENCODE human mRNA curated + multi-species mammal mRNA (mRNABERT 18M reference).
- Adaptation: start from AIDO.RNA or RiNALMo → continued pretraining on human mRNA → fine-tune TE head with PEFT (LoRA / IA³).
- Fine-tuning: per-nt regression over multi-layer intermediate embeddings (BRCA1 concat pattern); modification and RBP heads added per-task (3UTRBERT / MRM-BERT pattern).
- Conditioning interface: cell type + modification chemistry (m1Ψ vs unmod) + region ID.
- Generation: MDLM with CFG on target TE bin for UTRs; AR codon decoder conditioned on AA for CDS; joint assembly via latent conditioning.
- Uncertainty: conformal intervals on TE head + ensemble LM-likelihood variance; OOD flag via BLAST + latent distance.
- Validation: mRNABench MRL/HL + compositional generalization + homology-split + luciferase + Ribo-seq direct TE readout.
- Scoring metric: naturalness (length-normalised log-likelihood), NOT CAI, for in-silico ranking (GEMORNA).
