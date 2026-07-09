# 04 — Compound/Ligand Binding Site Prediction

This section covers compound/ligand binding site prediction, with focus on RNA-ligand (CoBRA) and applications to delta-te. Part 4 of 10.

## CoBRA — Method Overview

- Task framed as residue-level binary classification: for each nucleotide in an RNA sequence, predict binding vs non-binding to a small-molecule or metal ion (Jang2026).
- Positive label rule: any heavy atom of a nucleotide within 4 Å of any ligand heavy atom — same threshold used by ZeSTa, RNABind, MVRBind for comparability (Jang2026).
- Input is RNA sequence only, no structural input; residue-level embeddings from a frozen pre-trained RNA LM fed to an MLP head (Jang2026).
- Pretrained LM is frozen — no fine-tuning; head-only training keeps compute modest (Jang2026).

## CoBRA Architecture

- 5-layer MLP head; hidden sizes 1024 → 256 → 128 → 64 → 2 logits (Jang2026).
- Per-layer stack: LayerNorm → ReLU → Dropout p=0.1; softmax over 2 logits yields binding/non-binding probability (Jang2026).
- Sequences padded/truncated to max length 161 nt; X padded with 0, y padded with -1 (masked from loss) (Jang2026).
- Training: PyTorch, AdamW, lr 5e-4, cosine annealing, batch size 4, 100 epochs, seed 42, dropout 0.1 (Jang2026).

## RNA Language Models Evaluated (10 total)

- ERNIE-RNA: 12 Transformer blocks, MLM on 20M RNAcentral ncRNAs with structural info, embed dim 768 (Jang2026).
- RiNALMo: 33 Transformer blocks, MLM on 36M ncRNAs, embed dim 1280 (Jang2026).
- RNABERT: BERT on 762K ncRNAs, embed dim 120 (Jang2026).
- RNA-FM: 12 bidirectional Transformer blocks, 23.7M ncRNAs, embed dim 640 (Jang2026).
- RNA-MSM: MSA-Transformer style, 10 blocks, 3932 Rfam families, embed dim 768 (Jang2026).
- SpliceBERT / -510 / -H510: 6 encoder layers, 2M RNA seqs from 72 vertebrates (pre-mRNA), embed dim 512 (Jang2026).
- UTRLM-MRL and UTRLM-TE_EL: 6-layer Transformer, 5'UTR MLM + secondary structure + MFE regression, embed dim 128 (Jang2026).

## Loss Functions (6 evaluated)

- BCE baseline (Jang2026).
- Class-balanced focal loss (Cui2019).
- Tversky loss with asymmetric FP/FN weighting (Salehi2017).
- Dice loss (Milletari2016).
- Lovász hinge loss, direct IoU surrogate (Berman2018).
- Composite Triplet-Center Loss + class-balanced focal, inspired by protein binding-site work (Wang2024); hyperparameters γ=3, β=0.999, λ=0.2, margin m=4 (Jang2026).

## Datasets

- Train/val/test built on 8:1:1 random split, seed-fixed, from HARIBOSS (862 RNA-small-mol complexes from PDB; Panei2022) + TR60 (78 representatives; split into TR60 train / TE18 test; Su2021) (Jang2026).
- Exclusions: crystallization additives (HOH, SO4, PO4, GOL, EDO, PEG) and RNA chains >161 nt → 432 unique RNA chains retained (Jang2026).
- External held-out benchmarks: TE18, RB9, JL10, TL12 (Su2021, Gao2024); RB9 = RB19 minus 10 that overlapped TR60; JL10 = junction-loop high-complexity; TL12 = no junction loop, low complexity (Jang2026).
- Structure-based split of HARIBOSS using TM-score <0.5 between train and test used for generalizability check (Zhu2025).

## CoBRA Ablation — 60 Models (10 LMs × 6 losses)

- CoBRA-M1 (ERNIE-RNA + TCL-focal) best MCC on internal test: MCC 0.657, AUROC 0.868, AUPRC 0.817, precision 0.787, recall 0.718 (Jang2026).
- RNA-FM + TCL-focal: MCC 0.641 (Jang2026).
- CoBRA-M3 (RiNALMo + BCE): MCC 0.629, ultimately chosen as representative for external benchmarking (Jang2026).
- One-hot baseline + Tversky: MCC 0.099, AUROC 0.568 → LM embeddings are the source of gain, not the head (Jang2026).

## LM-Family and Loss Trends

- ncRNA-trained LMs (ERNIE-RNA, RiNALMo, RNA-FM) populate the top-10 most often (Jang2026).
- mRNA/UTR LMs (UTRLM, SpliceBERT) mid-pack with MCC 0.292–0.346; only SpliceBERT-510 cracks top-10; authors attribute to limited exposure to structured RNA (Jang2026).
- Smaller ncRNA LMs (RNABERT best 0.331, RNA-MSM) underperform UTR models → pre-training corpus >20M seqs matters more than architecture family (Jang2026).
- Entropy-type losses (BCE, focal, TCL-focal) dominate top-10 (9/10); Dice and Lovász hinge unstable (Jang2026).
- Concatenating ERNIE-RNA + RNA-FM embeddings did not beat single best LM → embeddings carry analogous information (Jang2026).

## External Benchmarks vs Prior SOTA (CoBRA-M3 = RiNALMo + BCE)

- RB9: MCC CoBRA 0.557 vs ZeSTa 0.398, RNAsite 0.426, RBind 0.278, Rsite 0.159, Rsite2 0.072; AUROC CoBRA 0.844 vs RNABind 0.865, ZeSTa 0.786; Recall CoBRA 0.650 vs ZeSTa 0.408 (Jang2026).
- JL10 (high-complexity junction loops): MCC CoBRA 0.293 vs ZeSTa 0.211, RBind 0.083, Rsite 0.046; AUROC CoBRA 0.739 vs ZeSTa 0.592, RNABind 0.592 (Jang2026).
- TL12: MCC CoBRA 0.546 vs ZeSTa 0.440; AUROC CoBRA 0.816 vs RNABind 0.754, ZeSTa 0.704 (Jang2026).
- TE18: MCC CoBRA 0.190 vs MVRBind 0.351, ZeSTa 0.327, RLBind 0.324, RNAsite 0.253 — CoBRA underperforms on this set (Jang2026).
- TE18 AUROC CoBRA 0.647 vs MVRBind 0.745, RNABind 0.737, RNAsite 0.776, RLBind 0.720 (Jang2026).

## Headline Improvements

- Average across 4 external sets vs ZeSTa (structure-based SOTA): +15.4% MCC, +9.2% AUROC, +33.8% recall (Jang2026).
- Abstract-level claim: +22.1% MCC, +45.6% sensitivity relative to SOTA structure-based methods (Jang2026).
- Wins on RB9, JL10, TL12 including high-complexity junction loops (Jang2026).
- On RNABind structure-split: CoBRA AUROC 0.605–0.657 vs RNABind/RLBind/MVRBind 0.671–0.776 → sequence-only trails structure-aware under strict structural non-redundancy; AUPRC remains comparable (Jang2026).

## Interpretability — Structure Recovered from Sequence

- Laplacian norm (LN) curvature descriptor from C3' coordinates via Gaussian kernel on all-pair distance matrix; low LN = concave, high LN = convex (Gao2024).
- Observed binding sites have LN 1.5–20.7 (mean 10.9) vs non-binding 2.3–23.0 (mean 12.7) → binding sites sit in concave regions (Su2021).
- CoBRA predictions correlate with LN (r = −0.171, p=2.8e-5) despite no structural input → LM embeddings implicitly encode structural context (Jang2026).
- Per-DSSR secondary structure accuracy: binding prediction ≥51% across all types; best at junctions 92%; non-binding accuracy stem 68%, junction 67%, internal loop 47% (Jang2026).

## Failure Modes and Limitations

- Inter-chain interface ligands missed when only a single chain is given: PDB 4F8U homodimer, sisomicin at dimer interface → 0% accuracy; analogous limitation seen in protein LM binding-site prediction (Chelur2022, Jang2026).
- Metal-ion binding weaker than organic-ligand binding: RB9 0.647, JL10 0.531, TL12 0.497, TE18 0.202 vs non-metal 0.733 / 0.739 / 0.690 / 0.468 (Jang2026).
- Mechanistic reason for metal weakness: Mg²⁺/Na⁺ bind diffusely along phosphate backbone without a specific pocket (Draper2005); see MetalionRNA (Philips2012).
- Missed concave low-LN binding nucleotides in 1FMN flavin aptamer case study (Jang2026).
- Sequence-only input cannot match structure-aware AUROC on tightly non-redundant splits (Jang2026).
- TE18 weakness indicates dataset-specific regression vs MVRBind/ZeSTa (Jang2026).

## Computational Cost

- RiNALMo embedding: 111 ms per sequence on NVIDIA RTX A6000 (Jang2026).
- MLP head: 109.97 s training, 0.222 s inference across full dataset (Jang2026).
- Logistic regression on same embeddings: 44.34 s train / 0.008 s test (Jang2026).
- Random forest: 74.79 s train / 0.101 s test (Jang2026).
- MLP overhead vs classical ML is small; dominant cost is the LM embedding pass (Jang2026).

## Availability

- Code and datasets: https://github.com/kucm-lsbi/CoBRA (Jang2026).
- License: Open Access CC-BY-NC 4.0 on the paper; GitHub license not stated in the main text (Jang2026).
- Authors: Jang and Shin, Korea University / Arontier Co. (Jang2026).

## Protein Binding-Site Context (out-of-scope baselines)

- Group A papers do not directly benchmark ligand-interface prediction (Bernard2024).
- AF3 can include ligands/ions as inputs but ligand-interface prediction accuracy was not assessed in the Bernard2024 RNA benchmark (Bernard2024).
- AF2 does not predict ligands explicitly but captures ion pockets implicitly — e.g., zinc-binding site T1056 had accurate side chains without explicit Zn (Jumper2021).

## Relevance to Delta-TE

- CoBRA operates purely on sequence, making it plug-compatible with UTR-only pipelines where 3D structure is absent (Jang2026).
- Strong performance on ncRNA LMs trained on >20M seqs suggests UTR-LM-style embeddings may be insufficient for RNA-ligand sites; ERNIE-RNA / RiNALMo embeddings preferred (Jang2026).
- Head-only training (~110 s) and cheap inference (0.222 s) make residue-level binding-site scoring trivially embeddable in a delta-TE scoring pipeline once embeddings are cached (Jang2026).
- Sequence-only model implicitly recovers concavity (LN correlation) → usable as a soft structural proxy when folding is unavailable (Jang2026).
- Metal-ion weakness limits use for Mg²⁺-dependent riboswitch-style regulatory elements in UTRs (Draper2005, Jang2026).
- Inter-chain interface limitation is less relevant for single-chain UTR elements but matters for any dimer-mediated regulatory element (Chelur2022, Jang2026).
