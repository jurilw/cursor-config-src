# RNA 3D Structure Prediction Methods

This section catalogues RNA 3D structure prediction methods relevant to drug discovery and delta-te. Part 3 of 10.

## Landscape overview

- RNA 3D prediction lags protein prediction by ~5 years due to (i) smaller PDB coverage, (ii) no community-standard training split, (iii) sparse MSAs for orphan RNAs, (iv) higher conformational flexibility (Bernard2024; Shen2024).
- Three method classes: (a) physics-based / coarse-grained sampling (SimRNA, IsRNA, FARFAR2); (b) template / fragment assembly (RNAComposer, 3dRNA, Vfold3D, MC-Sym, ModeRNA); (c) deep learning (trRosettaRNA, DeepFoldRNA, DRfold, RhoFold+, RoseTTAFoldNA/RFAA, AlphaFold3, NuFold) (Shen2024; Bernard2024).
- Recommended training/benchmark datasets: **RNA3DB** (sequence- and structure-independent splits; Bernard2024) and **RNANet** (SQL-based curated corpus, Bernard lab).
- No community-standard training set → comparability across methods remains poor (Bernard2024).

## Deep-learning end-to-end methods

### RhoFold+ (Shen2024, Nat Methods 21:2287–2298)
- **Architecture**: AF2-style end-to-end, single-chain RNA. Components:
  - **RNA-FM** language model: 12-layer transformer pretrained on 23.7M unannotated RNA sequences from Rfam/RNAcentral (>800k species); per-nucleotide embeddings.
  - **Rhoformer**: 12-layer Evoformer-analog over MSA + pair + RNA-FM features.
  - **Structure module**: 8-layer IPA + geometry-aware attention; predicts frames + torsions; full-atom reconstruction.
  - **Recycling**: 10 cycles (vs AF2's 3).
- **Training data**: BGSU representative set 2022-04-13, CD-HIT at 80% seq-id → **782 clusters / 5,583 chains**, single-chain, <4 Å resolution, 16 ≤ length ≤ 256. Very small by ML standards.
- **CASP15 natural RNAs (6 targets)**: RhoFold+ beats AIchemy_RNA2 top human team by 0.06 Å avg r.m.s.d. *without human input*; beats DRfold, DeepFoldRNA, trRosettaRNA, RoseTTAFold2NA, and **AF3**. Per-target r.m.s.d.: R1107 5.01, R1108 4.54, R1116 8.92, R1117 2.87, R1149 7.66, R1156 17.43 Å.
- **New-PDB set (76 post-training structures)**: RhoFold+ avg r.m.s.d. **7.74 Å**, beats DeepFoldRNA 8.58, trRosettaRNA 9.24, DRfold 9.47, RoseTTAFold2NA 9.57, **AF3 10.02**, FARFAR2 18.21. RhoFold+ beats AF3 by ~2.2 Å on single-strand RNA.
- **RNA-Puzzles (24 single-chain)**: avg r.m.s.d. 4.02 Å vs FARFAR2 top-1% 6.32 Å; avg TM-score 0.57 vs 0.41–0.44; r.m.s.d. <5 Å on 17/24; only one target >10 Å.
- **Generalization**: TM-score vs max-train-similarity R² = 0.23; LDDT R² = 0.11 → no overfit. Cross-family masking: avg r.m.s.d. 6.69 Å; weakest on group I introns, CRISPR RNAs, riboswitches. Strong on tRNA/miRNA (TM up to 0.73).
- **Confidence**: pLDDT vs C1′ r.m.s.d. Pearson −0.72 (R² = 0.607) → usable.
- **Speed**: ~0.14 s/prediction without MSA search; orders of magnitude faster than FARFAR2/SimRNA/RNAComposer.
- **Ablations**: MSA module > RNA-FM > self-distillation + recycling. Removing RNA-FM hurts most on low-MSA targets.
- **Byproducts**: 2° structure head beats UFold on ArchiveII; F1 = 1.0 on CASP15 R1117; interhelical-angle prediction aids construct engineering; corrects crystallographic domain-swap artefacts (e.g., 3SUH THF riboswitch).
- **Ligand-interface**: not explicitly benchmarked; single-chain focus limits ligand-complex applicability.
- **License/availability**: code + weights public.

### AlphaFold3 (Abramson2024 Nature 630:493–500; analyses in Bernard2024, Shen2024)
- **Architecture vs AF2**:
  - Accepts proteins + RNA + DNA + ligands + ions; token vocab = 32 (20 AA + 4 RNA + 4 DNA + gap + 3 unknowns).
  - **Pairformer** replaces Evoformer; MSA module smaller/earlier; pair representation dominant.
  - **Diffusion module** replaces structure module: denoises coords directly; 48 noised/rotated/translated copies per training example; weighted-aligned-MSE + smooth-LDDT losses.
  - Raw atom coords output (no torsions, no frames).
  - SwiGLU; sequence-local atom attention (32 atoms × 128 nearby); relative token encoding.
  - Confidences: pLDDT, PAE, PDE, pTM, experimentally-resolved, diffusion loss.
- **Training**: PDB + transcription factors + distilled sets. RNA training from Rfam + RNAcentral + Nucleotide Collection; cutoff Sept 2021; ~65k distilled RNA structures (Rfam clustered 90% seq-id / 80% coverage). 4 crop stages (384→640→768 tokens), 10+3+5+2 days on 256 A100s. Spatial/contiguous/interface cropping.
- **Inference**: 347 s on 16 A100s for ≤5120 tokens.
- **CASP15 single-chain RNA**: AF3 underperforms RhoFold+ and AIchemy_RNA2 (Shen2024); per-target r.m.s.d. 6.03 / 5.62 / 15.78 / 2.61 / 15.23 / 20.91 Å.
- **New-PDB single-chain**: AF3 avg r.m.s.d. 10.02 Å (worse than all DL methods tested) (Shen2024).
- **RNA3DB_Long (ribosomal-heavy)**: AF3 dominates, outperforming RhoFold+ on long, MSA-rich, ribosomal-RNA-like targets (Shen2024; Bernard2024).
- **Ligand-interface**: handles RNA+ligand+ion natively, but Bernard2024 finds quality drops on RNA–ligand interfaces vs protein–ligand; AF3 lacks released training recipe, so targeted fine-tuning for RNA pockets is not possible.
- **Licensing (critical for delta-te)**:
  - Server-only at alphafoldserver.com at Bernard2024/Shen2024 press time; 20 predictions/day rate limit.
  - Weights released mid-2024 under non-commercial research license → blocks commercial deployment / fine-tuning.

### trRosettaRNA (Wang2023, Nat Commun 14:7266)
- **Architecture**: RNAformer transformer over MSA → predicts 1D/2D distances, orientations, torsions → energy minimization for 3D.
- **Benchmarks**: New-PDB avg r.m.s.d. 9.24 Å (Shen2024).
- **Availability**: production web server.

### DeepFoldRNA (Pearce2022)
- **Architecture**: transformer on MSA → geometric potentials → energy minimization; coarse-grained outputs.
- **Benchmarks**: New-PDB avg r.m.s.d. 8.58 Å; second-best DL method after RhoFold+ on Shen2024 new-PDB set.

### DRfold (Li2023, Nat Commun 14:5745)
- **Architecture**: single-sequence (no MSA) + predicted 2° structure → 3D; faster than MSA-based methods, less accurate.
- **Benchmarks**: New-PDB avg r.m.s.d. 9.47 Å (Shen2024).

### RoseTTAFoldNA / RoseTTAFold2NA / RFAA (Baek2022/2024)
- **Architecture**: three-track RoseTTAFold extended to protein + DNA + RNA + ligand (RFAA adds ligand modality).
- **Scope**: protein–nucleic-acid complex prediction.
- **Benchmarks**: On single-RNA underperforms RhoFold+; New-PDB avg r.m.s.d. 9.57 Å (Shen2024).
- **Ligand-interface**: RFAA can predict RNA+ligand complexes but quantitative ligand-pocket benchmarks on RNA remain sparse.

### NuFold (Kagaya2023)
- **Architecture**: flexible nucleobase-center coarse-graining + DL; less widely benchmarked in Shen2024/Bernard2024 head-to-heads.

## Physics / sampling / template methods

### BRiQ + AIchemy_RNA2 (Chen2023, Proteins 91:1771–1778)
- **Approach**: full-atom statistical potential + MC sampling + hand-assembled modules (NOT deep learning). Best human team at CASP15 by combined Z-score.
- **BRiQ potential** (Xiong2021, Nat Commun 12:2777): full-atom, non-pairwise, discrete numerical. Base = rigid body (8–11 heavy atoms); ribose clustered into 1,500 rotamers; phosphate linked to O3′ (only ε, ζ dihedrals control placement → easier loop closure). Terms: bonded, 6D base-pair with QM-scaled wells, 6D stacking, H-bond, polar, steric clash.
- **NuTree sampling**: nucleobase-centric tree; nodes = residues, edges = SE(3) transforms between base frames. Edge types: WC pair, non-WC pair, sequential stacking, sequential free, 1–3 non-seq stacking, other. MC + simulated annealing; linear-extension smoothing of steric barriers at high T.
- **Pipeline (NOT automated)**: (1) Needleman–Wunsch PDB homology search; (2) 2° structure from template/literature/manual probing; (3) manual module decomposition (4-way junctions, UUCG tetraloops, G-quads, kissing loops); (4) 2000 decoys/module, k-means, top-20% by energy; (5) assemble at helix boundaries; (6) BRiQ refinement with templated constraints.
- **CASP15 results**: 1st on R1107, R1108, R1126, R1128, R1136, R1138; slightly off on R1117 (2.27 Å; one cytosine 12C orientation error), R1156; correct topology / high r.m.s.d. on R1149; bad on R1116 (wrong NuTree topology); failed on R1189/R1190 protein–RNA complexes. R1107/R1108 hairpin inferred from monomeric template 4PR6 on homo-dimer target.
- **Complexity**: O(n³); 50 nt ~20 min, 100 nt ~3 h. Does not scale to long RNA.
- **Verdict**: research-grade, expert-only, not production.

### FARFAR2 (Rosetta fragment assembly)
- **Approach**: fragment assembly + Rosetta all-atom refinement; hours-to-days; top-1% of decoys reported.
- **Benchmarks**: RNA-Puzzles top-1% avg r.m.s.d. 6.32 Å (Shen2024); New-PDB avg r.m.s.d. 18.21 Å → effectively unusable on novel targets.

### SimRNA / IsRNA / IsRNA1 / RNAJP
- **Approach**: coarse-grained ab initio + knowledge-based force fields; simulated annealing / replica exchange.
- **Scale**: hours-to-days runtime; fail above ~200 nt (Bernard2024; Shen2024).

### RNAComposer
- **Approach**: template-based fragment assembly; fastest in its class (1–3 min).
- **Coverage limit**: limited by template library; degrades on novel topologies (Bernard2024).

### Other template/fragment methods
- **3dRNA, Vfold3D, Vfold-Pipeline, MC-Sym, ModeRNA, RNAbuilder** — all template-library-limited; useful when good templates exist, fail on orphan folds (Bernard2024).

## Critical assessments and head-to-heads

### Shen2024 finding: RhoFold+ > AF3 on single-chain RNA
- On **CASP15 natural RNA** (6 targets) RhoFold+ beats AF3 and every other DL method; marginally beats AIchemy_RNA2 top human team without expert input.
- On **New-PDB (76 post-training single-chain RNAs)** RhoFold+ 7.74 Å < DeepFoldRNA 8.58 < trRosettaRNA 9.24 < DRfold 9.47 < RoseTTAFold2NA 9.57 < **AF3 10.02** < FARFAR2 18.21 Å.
- Interpretation: for single-chain, MSA-poor, non-ribosomal RNA, AF3's generalist diffusion is currently worse than a specialised AF2-style + RNA-LM pipeline.

### Shen2024 / Bernard2024 finding: AF3 dominates on long ribosomal-heavy RNA
- **RNA3DB_Long** (long, MSA-rich, ribosomal-like) — AF3 outperforms RhoFold+ and other DL methods.
- Interpretation: AF3's capacity + richer multimodal training wins when MSAs are deep and fold is close to training distribution; diffusion handles long-range contacts better.

### Bernard2024 AF3-on-RNA critical assessment
- AF3 RNA performance is **bimodal**: strong on ribosomal/tRNA-like MSA-rich targets, weak on orphan / riboswitch / pseudoknot / ligand-bound RNA.
- AF3 confidence metrics (pLDDT, PAE) are **less calibrated on RNA** than on protein; pLDDT ≠ accuracy for RNA.
- **Ligand-interface quality drops** on RNA–ligand vs protein–ligand complexes; AF3 has not been systematically benchmarked on RNA drug-binding pockets.
- **No open training recipe** + non-commercial license + rate-limited server (20 predictions/day at press time) = not a viable commercial structure provider; targeted fine-tuning for RNA pockets is impossible.
- Recommendations: use RNA3DB / RNANet splits; report on both RNA-Puzzles-style and new-PDB-style sets; always report confidence-accuracy calibration separately for RNA.

## Delta-te / SBDD implications

- For **delta-te single-chain UTR structure priors**, RhoFold+ is currently the best fully-automated, open, fast option (~0.14 s/prediction, open weights).
- For **long ribosomal / MSA-rich RNAs**, AF3 wins accuracy but is commercially unusable.
- For **RNA–small-molecule pocket prediction**, no open method is yet competitive with protein-ligand SOTA; RFAA and AF3 are the only native protein+RNA+ligand models, and both show degraded RNA-ligand pocket quality (Bernard2024).
- For **expert-in-the-loop riboswitch / aptamer modelling**, BRiQ + AIchemy_RNA2 remains the accuracy ceiling but is not automatable.
- Open datasets (**RNA3DB**, **RNANet**) are the right substrates for any fine-tuning effort.
