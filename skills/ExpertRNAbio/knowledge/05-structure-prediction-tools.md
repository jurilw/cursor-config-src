# 05 — RNA Structure Prediction Tools

This section catalogues RNA structure prediction tools. Part 5 of 10.

---

## A. Classical thermodynamic 2D folders (production-ready)

- ViennaRNA / RNAfold: MFE + partition function Turner nearest-neighbour; battle-tested; ~70% base-pair accuracy on standard benchmarks; fast; commercial use OK. Recommended for delta-te 5'UTR ΔG features (Nithin2024 takeaways).
- RNAstructure: MFE + ProbKnot + partition function; SHAPE-restrained folding supported; similar accuracy tier to ViennaRNA; academic licence.
- Mfold / UNAFold: legacy MFE folder; still referenced for dot-plots; superseded by ViennaRNA/RNAstructure for throughput.
- Accuracy floor: all classical folders ~70% BP accuracy; fail on long pseudoknotted RNAs and on RNAs where structure depends on tertiary contacts.

## B. Probing-informed folders

- SHAPE-restrained RNAstructure / ViennaRNA: pseudo-free-energy term from SHAPE reactivity feeds Turner model; improves accuracy on in-cell folds where MFE alone is wrong.
- Supports MOHCA-Seq, chemical shift, crosslink restraints in downstream 3D assembly (used by FARFAR2; Watkins2020).

## C. Pseudoknot-specialist 2D folders

- IPknots: integer-programming pseudoknot prediction; "production-ready" alongside ViennaRNA/RNAstructure for delta-te pseudoknot features (Nithin2024 takeaway).
- pKiss: heuristic pseudoknot folder; complements IPknots for H-type PKs.

## D. Template-based 2D visualisation/prediction — R2DT (Sweeney2021)

- Purpose: predict + render ncRNA 2D in standardised community layouts; NOT de novo — template-constrained only (Sweeney2021).
- Input: ncRNA FASTA. Output: dot-bracket + SVG (Sweeney2021).
- Pipeline (Sweeney2021):
  1. Template selection via Ribovore v0.40 → Infernal `cmsearch` (2-round: accelerated HMM filter stages 1–3, then full HMMER3 `--hmmonly`); tRNAscan-SE 2.0 fallback for tRNAs.
  2. Target folded by Infernal `cmalign` against selected covariance model.
  3. Traveler renders SVG using template layout + Infernal tree mapping.
- Template priority: 3D-based > covariation-based when both available (Sweeney2021).
- Template library v1.1 — 3,647 total (Sweeney2021):
  - SSU rRNA CRW covariation: 654; SSU RiboVision 3D: 8 (curated).
  - LSU RiboVision 3D: 21 (curated).
  - 5S rRNA CRW: 200.
  - tRNA GtRNAdb: 74 (68 isotype-specific bacterial/archaeal/eukaryotic, 20 aa + iMet/fMet + Ile-AUA + SeC; 6 domain-specific type I / II).
  - RNase P: 17.
  - Rfam small RNAs: 2,671 (miRNAs, snoRNAs, riboswitches, thermometers, IRES, sRNAs, leaders).
  - Manually curated for project: 103.
- Algorithm stack: Infernal 1.1 + Ribovore + tRNAscan-SE 2.0 + Traveler (Elias & Hoksza 2017) + R-scape + R2R + XRNA-GT (Sweeney2021).
- Scale validation: RNAcentral release 15 → 13,384,186 diagrams from 16,107,505 seqs (83.1% coverage, 87% of expected structured) (Sweeney2021).
- Fidelity: 94.7% nt as in template; 2.7% insertions; 2.5% repositioned; model-organism benchmark 86.3% produce diagrams, 2.3% suboptimal (Sweeney2021).
- Taxonomy benchmark (23,843 RefSeq): kingdom 55.5% / phylum 20.0% / class 16.1% template match; ≥94% nt match across ranks (Sweeney2021).
- SVG colouring: identical=black, insertion=magenta, modified/substituted=green, repositioned=blue (Sweeney2021).
- Supports Sprinzl tRNA numbering transfer; SARS-CoV-2 5'/3' UTRs + -1 PRF via Rfam RF03120/RF03125/RF00507 (Sweeney2021).
- Classes covered: rRNA SSU/LSU/5S (incl. eukaryotic expansion segments), cytosolic tRNA (all canonical + SeC), RNase P, snoRNA/snRNA/SRP, riboswitches/thermometers/IRES/sRNAs/leaders, miRNA precursors, viral structured RNAs. NOT supported: lncRNAs, piRNAs, arbitrary mRNA UTRs unless Rfam family exists (Sweeney2021).
- Limitations: no match ⇒ no diagram; large insertions render poorly; does not fold unstructured regions; pseudogene tRNAs skipped; no non-canonical pairs in templates (wobble GU sometimes allowed) (Sweeney2021).
- Deployment: Python + Docker/Singularity; GitHub rnacentral/R2DT (Apache 2.0); web at rnacentral.org/r2dt (EMBL-EBI Job Dispatcher); react component r2dt-web; XRNA-GT v1.1 editor for template authoring (Sweeney2021).
- Reference DBs leveraged: RNAcentral, Rfam, CRW, GtRNAdb + tRNAscan-SE 2.0, RNase P database (Brown), PDB + RNA 3D Hub + FR3D + DSSR, SEREB, RiboVision (Sweeney2021).

## E. Classical / fragment-assembly 3D folders

- SimRNA (Boniecki2016): coarse-grained MC (isothermal / simulated annealing / REMC); SS + pairwise atom restraints; used as refinement inside DeepFoldRNA; Nithin2024 protocol = 8 REMC × 10 replicas × 16M iters.
- FARFAR2 (Watkins2020; Rosetta): fragment-assembly de novo; 10^6 MC cycles in Nithin2024; accepts SHAPE, MOHCA-Seq, chemical-shift restraints; extremely slow (~4547 min avg on Rfam test, Pearce2022).
- BRiQ (Xiong2021): nucleobase-centric sampling + knowledge-based potential; SS restraints mandatory.
- Vfold2 pipeline (Li2022): Vfold2D-MC → Vfold3D + VfoldLA helix+loop fragment assembly; without SS 90/139 cases fail to model; with SS 123/139 succeed (Nithin2024).
- Vfold2_ss: best non-ML method in Nithin2024 — median RMSD 4.56 Å; median TM 0.43 (>60 nt); highest non-ML INF_all 0.71, INF_wc 0.90; correctly reconstructs HP+G4 (e.g., iMango-III).
- Others: MC-Fold / MC-Sym (Parisien2008); ModeRNA (comparative); RNAComposer; 3dRNA v2.0; FebRNA; iFoldRNA; IsRNA1; RNAJP; HiRE-RNA; SimFold; RNA-align (Gong2019, TM-score tool).
- MSA / feature auxiliaries: rMSA (Zhang2023) iterative MSA across Rfam + RNAcentral + nt via blastn/nhmmer/cmsearch — used by DeepFoldRNA, RhoFold, trRosettaRNA; PETfold (Seemann2011) MSA-based 2D + pairing reliability; QRNAS (Stasiewicz2019) geometry refinement ~5000 steps; Spot-RNA-1D (Singh2021) backbone torsion via dilated CNNs.

## F. Deep-learning 3D predictors

### DeepFoldRNA (Pearce2022)

- Input: rMSA + PETfold 2D reliability; 32-dim MSA + 32-dim pair embeddings.
- Architecture: 48 MSA-Transformer blocks (row + column self-attn, 8 heads × 16 hidden) + outer-product-mean pair update + triangular self-attention; 4 Sequence-Transformer blocks; 4 outer recycles.
- Output: distance bins (C4'-C4', N1/N9-N1/N9, P-P; 40 bins), Ω/λ inter-residue angles (25 bins), η/θ pseudo-torsions (24 bins); log-softmax heads.
- Folding: L-BFGS minimisation on η/θ of neg-log-likelihood potential; 7 weight terms; Armijo line search; 10 iters × 2000 steps; 3 noisy restarts (±10°); cubic-spline interpolation.
- Training: 2,986 PDB RNA chains (<80% seq-id to test) + 16,842 bpRNA-1m distillation (25/75 sampling); Adam lr=0.001; 159,000 epochs on V100; BERT-style MSA-recovery loss.
- Performance (Rfam 105-set): avg RMSD 2.68 Å, median 2.11 Å; avg TM 0.757, median 0.779; 46/105 (43.8%) <2 Å; 99% correct global fold; controls SimRNA/FARFAR2 avg RMSD 19.37 / 21.07 Å, TM 0.228/0.228 (p ~1E-44 to 1E-66).
- RNA-Puzzles (17): avg RMSD 2.72 Å, TM 0.654; 15/17 best; 10 Z-score >5; beats best human models by 77.7% avg TM (Pearce2022).
- Speed: avg 1.1 min on Rfam (345× SimRNA, 4134× FARFAR2); 237-nt in 7 min.
- MSA robustness: ρ=-0.001 between Neff and TM on RNA-Puzzles; folds Neff=0.07 (Puzzle 7) to TM 0.875.
- CASP15 re-benchmark: avg RMSD 9.25 ± 4.96 Å (Wang2025 Table 3) — note discrepancy vs Pearce's own Rfam test due to harder CASP targets.
- Nithin2024 blind: highest TM / lowest RMSD of DL methods, but weak INF_wc / INF_nwc (local interactions).

### RhoFold / E2Efold-3D (Shen2022 arXiv)

- Seq + MSA; IPA structure module; AlphaFold2-inspired two-track; uses RNA-FM LM (not jointly fine-tuned); ~10^8 params; reconstruction + relaxation post-proc; losses = MSA recovery + distance/BP 2D + FAPE/clash 3D + pLDDT.
- Best DL entry at CASP15; CASP15-RNA single-chain avg RMSD 8.62 ± 5.53 Å (Wang2025 Table 3).
- Nithin2024: median RMSD 3.32 Å, IQR 3.17 Å, TM 0.64, INF_all 0.70 — 2nd on RMSD/TM, strongest overall on INF.

### RhoFold+ (Shen2024 NatMethods)

- Adds MSA clustering + sampling → multi-conformational predictions of same query.
- CASP15-RNA single-chain avg RMSD 7.74 ± 5.23 Å — best DL entry on CASP15-RNA.
- Used to augment training sets for RNA-aptamer design (Wong2024).

### RoseTTAFoldNA / RFNA (Baek2024 NatMethods)

- Three-track (1D + 2D + 3D simultaneous) with SE(3)-Transformer; extends RoseTTAFold to RNA + RNA-protein/NA complexes; ~10^7 params; backbone-frame + torsion output.
- CASP15-RNA avg RMSD 15.41 ± 7.82 Å; supports RNA complex modelling; used in protein-binding RNA design.

### RoseTTAFold All-Atom / RFAA (Krishna2024 Science)

- Three-track + small molecules + ions; RFNA-like arch with broader biomolecule scope; underpins RFdiffusion All-Atom for binder design.

### AlphaFold 3 (Abramson2024 Nature)

- Diffusion module outputs full-atom coords directly (no backbone-frame + side-chain reconstruction).
- Seq-only input (MSA reduced role but still used); handles protein + NA + ligand + ion complexes; ~10^8 params; losses = structure alignment + bond length + pLDDT + PAE + PDE + resolved.
- CASP15-RNA avg RMSD 11.03 ± 7.25 Å — below RhoFold+ (Wang2025 Table 3).
- Nithin2024 B1 blind set (Nov2022+): median RMSD 8.79 Å (best DL on B1); B2 much worse (11.22 Å median); 0/N RNA-ligand interfaces modelled at I-RMSD ≤2.5 Å on either blind set — cautionary for drug-design use.
- Licensing: no commercial use (server-only, restricted terms).

### trRosettaRNA (Wang2023 NatComm)

- Seq + MSA + SS; transformer predicts distance + geometry + BP; pyRosetta energy minimisation post-proc; ~10^7 params.
- CASP15-RNA avg RMSD 11.85 ± 5.58 Å; physics-based refinement delivers superior stereochemistry (Upadhyay2026).

### DRFold (Li2023 NatComm)

- Seq + SS; two DL nets predict geometry + local frames; IPA backbone coords; Arena + relaxation.
- CASP15-RNA avg RMSD 13.70 ± 6.90 Å.

### 2D-only DL folders

- SPOT-RNA (Singh2019): deep ResNet + LSTM; predicts canonical + non-canonical BPs from seq alone.
- E2Efold (Chen2020 ICLR): end-to-end differentiable 2D folder; fast but brittle on out-of-distribution families.

### Scoring / model selection

- ARES (Townshend2021 Science): atomic rotationally equivariant MLP trained on only 18 tertiary structures (1994–2006); used for model selection, not prediction.
- Euclidean-NN predictor (Sha2023 Biophys J): 3D from seq via Euclidean neural nets.

## G. RNA language models as feature providers

- RNA-FM (Chen2022): BERT-99.5M ncRNA LM; embeddings into 2D ResNet/CNN heads; plugged into RhoFold/RhoFold+ (not jointly fine-tuned).
- RiNALMo (Penić2025): BERT-650M — largest ncRNA LM; 2D ResNet head.
- NucleicBERT (Upadhyay2025): BERT-404M + xAI via attention/saliency.
- RNAErnie (Wang2024): BERT-86.7M; motif-aware pretraining (base 15%, subseq 4–8bp, motif-level priors); folding scores + DP post-proc.
- RNA-MSM (Zhang2024): transformer LM over MSAs; ~10^7 params.
- UNI-RNA (Wang2023): ~10^8 params.
- BiRNA-BERT (Tahmid2024): adaptive dual tokenisation (nucleotide + BPE).
- lncRNA-BERT (Romeijn2025): convolutional encoding for long sequences.
- SpliceBERT (Chen2024): 2M+ pre-mRNA seqs across 72 vertebrates.
- BARNACLE (Taubert2023): transformer + XGBoost on MSAs for contact probability.
- CoCoNet (Zerihun2021): CNN with feature-engineered MSA inputs.
- RNAContact (Sun2021): deep residual NN for inter-nucleotide 3D closeness.
- RNA-TorsionBERT (Bernard2025): LM-based torsion-angle prediction.

## H. Auxiliary / cryo-EM / force fields

- DeepTracer-2.0 (Nakamura2023), CryoREAD (Wang2023), DeepCryoRNA (Li2025): cryo-EM map → RNA 3D reconstruction (Upadhyay2026).
- MLFFs: espaloma-0.3 (Takaba2024), Grappa (Seute2025) — graph-NN force fields from quantum-chemistry data; mostly protein-generalist; an RNA-specific MLFF remains an open direction.

## I. Structure-adjacent data source (not a predictor)

- eCLIP (VanNostrand2016): RBP binding-site mapping; supplies training labels for RBP-branch fine-tuning in downstream models like BigRNA (Celaj2023).
  - 102 experiments, 73 RBPs across K562 + HepG2, ENCODE portal.
  - Single-nucleotide resolution via iCLIP-style RT termination at crosslink; dual adapter ligation preserves it.
  - Size-matched input (SMInput) normalisation = paired 2% pre-IP sample; removes artifact false positives (snoRNA, snRNA, rRNA, mito RNAs, MALAT1).
  - Peaks: CLIPper + IDR reproducibility.
  - Usable read fraction: 84.1% eCLIP vs 13.9% iCLIP vs 19.7% other CLIP (median).

## J. Nithin2024 blind-test comparison — critical take

- Design: B1 = targets deposited post-Nov2022 (leakage-minimised); B2 = further filtered blind set including G4 / ligand-bound / HP+G4 exotics.
- Headline: DL methods dominate global-fold RMSD/TM on B1 (DeepFoldRNA > RhoFold/RhoFold+ > AF3); classical + fragment-assembly methods (Vfold2_ss, SimRNA_ss, FARFAR2_ss, BRiQ) lead local interaction metrics (INF_wc up to 0.90 for Vfold2_ss) but lag on global RMSD.
- Local-interaction gap: INF_nwc (non-Watson-Crick) is uniformly weak across every method evaluated — a universal failure mode, not a method-specific one.
- Pure G4s: no method recovers G4 topology from sequence alone; HP+G4 chimeras (iMango-III) handled only by Vfold2 and RhoFold.
- AF3 specifics: matches other DL methods on blind RMSD but 0 RNA-ligand interfaces reach I-RMSD ≤2.5 Å on either blind set — so AF3 should NOT be used as-is for RNA–small-molecule drug-design prediction.
- MSA depth: DeepFoldRNA essentially Neff-agnostic (ρ=-0.001 on RNA-Puzzles); confidence in low-MSA regimes.
- Prescription: hybrid pipeline — DL for global topology, non-ML (Vfold2_ss / SimRNA_ss / BRiQ) for local + binding-site refinement; add SS restraints where available.
- Speed: DeepFoldRNA ≈1 min; SimRNA hundreds of minutes; FARFAR2 thousands of minutes → DL shifts the compute envelope by 2–3 orders of magnitude.

## K. Recommendation tiers for delta-te

- Production-ready (5'UTR ΔG + pseudoknot features, commercial OK): ViennaRNA / RNAfold, RNAstructure, IPknots — ~70% BP accuracy, fast, battle-tested.
- Research-grade usable for 3D structural features (no commercial use): RhoFold+, DeepFoldRNA, AlphaFold 3.
- Research-only specialist / complex prediction: RFNA, RFAA, trRosettaRNA.
- Template-based ncRNA 2D visualisation (production): R2DT — only where an Rfam/CRW/GtRNAdb/RNase P template exists for the class; useless for arbitrary 5'/3' UTR mRNA absent an Rfam family (Sweeney2021).

## L. Known failure modes (cross-cutting)

- No method predicts pure G4 from sequence (Nithin2024).
- All methods weak on non-canonical base pairs (INF_nwc uniformly low; Nithin2024).
- AF3 cannot model RNA–small-molecule interfaces to drug-design fidelity (Nithin2024).
- Classical folders fail on pseudoknots and tertiary-contact-dependent folds (Nithin2024 background).
- Template-based R2DT fails silently when no matching template exists; large insertions render poorly; does not fold unstructured regions (Sweeney2021).
- Fragment-assembly (Vfold2) fails to generate a model in ~65% of cases without SS input (Li2022; Nithin2024).
- FARFAR2 compute cost (~4500 min/target) makes it impractical at scale (Pearce2022).
