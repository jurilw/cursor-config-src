# 02 — RNA Tertiary Structure

This section covers RNA tertiary structure biology and benchmarks. Part 2 of 10.

## Conformational landscape
- RNA backbone has 8 torsion angles vs 3 for protein, yielding a vastly larger conformational landscape (Upadhyay2026).
- Functional RNAs populate multiple conformational states: riboswitches switch on ligand binding; viral RNAs refold across the life cycle; regulatory RNAs toggle active/inactive states (Upadhyay2026).
- Divalent ions (Mg2+) stabilize tertiary contacts; ion coordination is essential for folds like G-quadruplexes and ribozyme cores (Nithin2024, Upadhyay2026).

## Tertiary structural motifs
- Coaxial stacking: end-to-end helical stacking across multi-way junctions; major driver of global fold compaction; challenging for predictors (Nithin2024, Wang2025, Upadhyay2026).
- A-minor motifs: adenosines from one strand dock into the minor groove of a distant helix; stabilize ribosome core and group I/II introns (Upadhyay2026).
- Tetraloop–receptor: GNRA/UNCG tetraloops contact distal 11-nt receptor helices; recurring long-range contact in ribozymes and group I introns (Upadhyay2026).
- Kissing loops: Watson–Crick pairing between apical loops of two hairpins; used in HIV dimerization, riboswitch aptamers, and engineered RNA nanostructures (Upadhyay2026).
- Kink-turn (K-turn): sharp ~60° backbone bend stabilized by tandem sheared G·A pairs; found in rRNA, snoRNPs, riboswitches (Nithin2024, Upadhyay2026).
- Multi-way junctions (3WJ/4WJ/5WJ): branch points organizing coaxial stacks; hard cases for deep-learning predictors (Nithin2024, Wang2025).
- G-quadruplexes: four-stranded Hoogsteen-paired G-tetrads with K+/Na+ coordination; non-canonical and poorly modeled by canonical-pair predictors (Nithin2024, Upadhyay2026).

## Pseudoknots
- Non-nested base pairing between loop residues and outside sequence — breaks strict nesting required by classical secondary-structure grammars (Nithin2024, Upadhyay2026).
- Functional roles: −1 programmed ribosomal frameshifting (SARS-CoV-2, retroviral), telomerase core, IRES activity, riboswitch aptamers (Upadhyay2026).
- Remain a stress case for structure prediction benchmarks (CASP15, RNA-Puzzles) (Bu2025, Wang2025).

## Ribozymes and large functional RNAs
- Classical catalytic folds: hammerhead, hairpin, HDV, twister, group I & II self-splicing introns, RNase P, ribosome peptidyl transferase center (Upadhyay2026).
- Ribosomal RNA (rRNA) remains the largest and most structurally characterized RNA class; cryo-EM has driven most recent large-RNP structures (Upadhyay2026).

## Riboswitches
- Ligand-binding aptamer + expression-platform architecture; ligand binding reshapes tertiary fold and gates transcription/translation (Upadhyay2026).
- Representative classes: purine, TPP, SAM, glycine, FMN, cyclic-di-GMP, glmS (also a ribozyme) (Upadhyay2026).
- Functional switching exemplifies the requirement to model conformational ensembles, not a single state (Upadhyay2026).

## IRES structural classes
- Internal Ribosome Entry Sites recruit ribosomes cap-independently; grouped by structural complexity and factor requirements (Upadhyay2026).
- Type I (e.g. poliovirus): complex, requires most eIFs + IRES trans-acting factors (ITAFs).
- Type II (e.g. EMCV, FMDV): requires eIF4G/4A but not eIF4E.
- Type III (e.g. HCV, pestivirus): binds 40S directly via structured domain; needs eIF3 + eIF2.
- Type IV (e.g. CrPV, dicistrovirus intergenic): factor-free; pseudoknot-rich fold mimics tRNA in the P-site (Upadhyay2026).
- Cellular IRES elements are typically less structured and more debated than viral (Upadhyay2026).

## PDB coverage of RNA
- <1% of ~230,000 PDB entries are RNA-only (Sep 2025) (Upadhyay2026).
- Nithin2024: 6,526 RNA entries as of May 2024, incl. 4,688 RNA–protein complexes, vs ~212,000 protein entries.
- Pearce2022: <500 non-redundant RNA structures at ~2 Å; <30 with >70 nt; only 99 of 4,192 Rfam families have a solved structure.
- PDB RNA 3D counts (Wang2025): 23,021 chain entries (2024).
- Curated sets: BGSU representative 18,580 → 4,593 IFE-optimized classes; RNAsolo 16,208 (3,622 classes); RNAsolo2 31,928 chains / 4,491 classes (Sep 2025); RNA3DB 1,720–23,185 (seq+structure filtered, 118–135 dissimilar components); NucleoSeeker dynamic multi-filter curation (Upadhyay2026).
- Cryo-EM increasingly dominates new deposits for large RNPs (ribosomes, spliceosome, viral RNPs) (Upadhyay2026).

## Benchmark competitions
- CASP15 (2022): first inclusion of RNA, 13 RNA targets; best deep-learning model RhoFold+ reached 7.74 Å mean RMSD — still well above protein-CASP accuracy (Wang2025).
- CASP16 (2024): expanded to 72 RNA targets including RNA complexes (Upadhyay2026, Wang2025).
- RNA-Puzzles: 41–42 targets cumulatively; Round V featured 23 blind structures (Bu2025).

## Geometry conventions & metrics
- Distance maps use three atom types (DeepFoldRNA, Pearce2022): N1 (pyrimidine) / N9 (purine), C4' backbone, P backbone.
- Inter-residue orientations: Ω (C4'i–N1/9i–N1/9j–C4'j), λi, λj; backbone pseudo-torsions η, θ.
- Binning: distances in 40 bins (first <2 Å, last >40 Å, 38×1 Å middle); orientations 25×15° bins + 1 "non-interacting" (>40 Å) (Pearce2022).
- TM-score_RNA (RNA-align, Gong2019): length-independent; >0.45 = same global fold; unreliable <60 nt (Nithin2024).
- INF (Interaction Network Fidelity, Parisien2009): MCC over native vs predicted interactions; sub-types INF_all, INF_stack, INF_wc (Watson–Crick), INF_nwc (non-WC) (Nithin2024).
- FAPE (frame-aligned point error, AlphaFold2): 3D loss used by RhoFold, RFNA, RFAA, AF3 (Wang2025).
- Confidence metrics: pLDDT, PAE, PDE (AlphaFold family) (Wang2025).
