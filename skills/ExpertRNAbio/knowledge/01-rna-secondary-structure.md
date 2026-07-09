# 01 — RNA Secondary Structure

> This section covers RNA secondary structure fundamentals. Part 1 of 10.

## Base-pairing rules

- Canonical Watson–Crick pairs (A–U, G–C) form the backbone of helical stems; most thermodynamic models are parameterised around WC stacking.
- Wobble G–U is the standard non-WC canonical pair; stable enough to be treated as a first-class base pair in MFE folders (ViennaRNA, RNAstructure).
- Non-canonical base pairs account for ≈33% of all base pairs in structured RNAs — ignoring them loses a third of the contact map (Upadhyay2026).
- Leontis–Westhof classification: 12 base-pair families / 192 geometric+sequence-context classes, including Hoogsteen and sugar-edge interactions (Upadhyay2026).
- Implication for ML: pure WC+wobble targets undercount real contacts; UFold explicitly encodes a 16-channel all-pair "image" to let the model see non-canonical pairings (Fu2022).

## Stems, loops, and hairpin biology

- Secondary structure = nested set of base pairs forming stems (helices) punctuated by loops: hairpin loops, internal loops, bulges, multi-loops.
- Hairpins / stem-loops are the dominant local motif and the unit on which nearest-neighbour thermodynamics is parameterised.
- Functional roles: hairpins act as RBP docking sites, nucleation points for folding, and regulatory switches in UTRs (cross-refs Parts 3, 7, 9).

## Thermodynamics: ΔG / MFE and nearest-neighbour parameters

- MFE paradigm: assign ΔG to each nearest-neighbour (NN) stacking / loop motif, then find the structure minimising total ΔG via Zuker-style dynamic programming.
- Production MFE predictors in routine use: ViennaRNA (RNAfold), RNAstructure, IPKnots; reported accuracy ~70% base-pair F1 on benchmark sets (Nithin2024).
- MFE is a single point estimate — the true physical object is a Boltzmann ensemble of suboptimal structures weighted by exp(−ΔG/kT); partition-function approaches (McCaskill) give base-pair probabilities rather than a single fold.
- Hybrid ML+thermodynamics: MXfold2 integrates NN folding scores (helix stacking / opening / closing / unpaired) with a structured-SVM loss, regularising the learned model toward thermodynamics (Sato2021).

## Co-transcriptional folding and suboptimal ensembles

- RNA folds as it is transcribed; native fold is often a kinetically-trapped intermediate rather than the global MFE.
- Consequence: MFE predictors systematically miss structures that only make sense in a co-transcriptional, 5'→3' kinetic regime.
- Suboptimal ensemble ≠ MFE: functional states (e.g. riboswitch ON/OFF) often coexist as populated alternatives within a few kcal/mol of MFE.

## Pseudoknots

- Pseudoknots = non-nested base pairings (a pair crosses another pair in linear order); violate the nesting assumption behind classical O(N^3) DP folders (Upadhyay2026, Wang2025).
- Full pseudoknot prediction is NP-hard under general thermodynamic models; heuristics and restricted classes are used in practice.
- ML approaches to pseudoknots:
  - DMfold: Bi-LSTM+FCN, 7 dot-bracket symbols, improved base-pair maximisation (IBPMP) (Wang2019).
  - KnotFold: Transformer+FCN with min-cost flow post-processing (Gong2024).
  - RNA-km: Transformer+FCN, ~10^8 params, zero-shot pseudoknot prediction (Gong2024).
  - IPknot: classical ILP-based pseudoknot folder (used as baseline).

## G-quadruplexes (rG4)

- G-quadruplex (GQS/rG4) = tertiary motif formed by G-rich sequences, folded via Hoogsteen-H-bonded guanine tetrads stacked into a quadruplex (Yu2022).
- Detected experimentally by rG4-seq, G4 ChIP-seq, SHALiPE-seq (Yu2022).
- Functional relevance: rG4s in 5'UTRs repress translation; in 3'UTRs modulate stability / localisation — directly relevant to ΔTE modelling (cross-ref Part 10).

## Riboswitches

- Riboswitches = cis-regulatory RNA elements (typically 5'UTR of bacterial mRNAs, also eukaryotic examples) that adopt alternative folds upon ligand binding to control transcription termination, translation initiation, or splicing.
- Canonical example of functional two-state conformational ensembles — MFE-only prediction is fundamentally inadequate.
- Heavily represented in Rfam families and used as benchmarks for ensemble-aware predictors.

## Structure probing (SHAPE / DMS / icSHAPE) — brief

- SHAPE (selective 2'-hydroxyl acylation) reports flexibility per nucleotide; high reactivity = unpaired / flexible.
- DMS probes Watson–Crick faces of A and C (N1/N3 methylation); complements SHAPE.
- icSHAPE extends SHAPE to in-cell, transcriptome-wide measurement — the standard source of experimental reactivity priors.
- Typical use: reactivities are folded in as soft pseudo-energy constraints to MFE folders, or as auxiliary training signal / targets for ML folders.

## Benchmark datasets

- bpRNA-1m: 102,318 2D structures aggregated from 7 databases (Upadhyay2026).
- bpRNA-new: 5,401 structures derived from Rfam with sequence-similarity filtering (Wang2025).
- RNAStrAlign: 30,451 structures; ArchiveII: 3,975 structures (Wang2025).
- Rfam 14/15: 4,178 families and 20,322,187 2D entries produced via covariance models (Wang2025, Upadhyay2026).

## Deep-learning 2D predictors (all output L×L contact/probability maps)

- SPOT-RNA (Singh2019): CNN+LSTM, sequence-only, ~10^6 params; bpRNA pre-train then transfer-learned on 217 high-res structures; 13% improvement over next-best baseline (Yu2022).
- SPOT-RNA2 (Singh2021): adds MSA features — PSSM + DCA — on top of SPOT-RNA CNN.
- E2Efold (Chen2020): Transformer+CNN with geometry-constraint loss; flagged by Sato2021 and Fu2022 as overfitting-prone — caution for production (Yu2022).
- MXfold2 (Sato2021): LSTM+CNN, 4 folding-score types, thermodynamic-integration SSVM loss, DP post-processing.
- UFold (Fu2022): U-Net / FCN on a 16-channel all-pair image encoding canonical+non-canonical pairings; constrained-optimisation post-processing.
- DMfold (Wang2019): Bi-LSTM+FCN, 7-symbol dot-bracket, pseudoknots via IBPMP.
- CDPfold (Zhang2019): CNN + DP on 3-label pairing matrix ("(", ")", ".").
- GCNfold (Yang2023): GCN+CNN with cutoff post-processing.
- sincFold (Bugnon2024): CNN capturing short- and long-range contacts.
- KnotFold (Gong2024): Transformer+FCN + min-cost-flow for pseudoknots.
- RNA-km (Gong2024): Transformer+FCN, ~10^8 params, zero-shot pseudoknots.
- RNADiffFold (Wang2024): discrete diffusion conditioned on sequence + RNA-FM embedding — first diffusion model applied to 2D (Wang2025, Upadhyay2026).

## 2D post-processing families

- Probability cutoff (thresholding of contact map).
- Dynamic programming (Zuker-style) to enforce nesting.
- Constrained optimisation (UFold-style) to enforce pairing constraints.
- Min-cost flow (KnotFold) to accommodate pseudoknots (Wang2025, Table 2).

## Language-model-driven 2D

- RNA-FM (Chen2022): ~10^7 params, non-coding pre-training; embeddings condition downstream folders (e.g. RNADiffFold).
- RNA-MSM (Zhang2024): transformer on MSAs.
- UNI-RNA: ~10^8 params.
- RNAErnie: motif-aware 3-level masking — base 15%, 4–8 bp subsequence, motif-level.

## Notable conflicts / caveats

- E2Efold reported as overfitting-prone by multiple follow-ups (Sato2021, Fu2022, via Yu2022) — benchmark numbers should be read with suspicion; prefer MXfold2 / UFold / SPOT-RNA2 as production baselines.
- 70% base-pair accuracy ceiling (Nithin2024) for MFE folders is the number to beat; DL folders report improvements but generalisation to Rfam-held-out families is the honest test.
