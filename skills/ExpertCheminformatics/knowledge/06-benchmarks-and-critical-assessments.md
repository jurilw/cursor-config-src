# 06 - Benchmarks and Critical Assessments

This section covers benchmarks and critical assessments for structure and binding-site prediction. Part 6 of 10.

## Protein structure / docking / virtual-screening benchmarks

- **CASP14 (May-July 2020)**: AF2 achieved median backbone accuracy 0.96 Å vs next-best 2.8 Å; organizers declared "protein folding solved in the majority of cases" (Jumper2021).
- **CASP15 (2022)**: first CASP to include an RNA category; protein track showed continued, incremental AF2-era gains; AF3 later retrospectively evaluated on CASP15 targets (Shen2024, Bernard2024).
- **CAPRI**: community blind docking assessment; used as reference for protein-protein and protein-ligand complex quality (context for AF-multimer / AF3 complex claims).
- **DUD-E-style decoy sets**: used for retrospective ligand-enrichment benchmarking; TAAR1 evaluation used 173 actives + 11,392 DUD-E-style decoys with LogAUC and EF1% as primary metrics.
- **LIT-PCBA**: curated actives/decoys for virtual-screening enrichment; referenced as a more realistic benchmark than DUD-E for GPCR-like targets.
- **TAAR1 post-hoc structural benchmark**: AF models compared to 13 released cryo-EM structures (PDBs 8JLN-R, 8JSO, 8UHB, 8W87/88/89/8A, 8WC8/CA); AF beat homology models on extracellular-loop and binding-site Cα and side-chain RMSDs.
- **Literature context for AF-for-docking**: Karelina2023 (AF binding-site geometry acceptable, docking less accurate); Zhang2023, DiazRovira2023, Scardino2023 (AF worse than experimental structures for ligand enrichment); Lyu2024 (5-HT2A AF models comparable to cryo-EM for screening).

## RNA structure-prediction benchmarks

- **CASP15-RNA**: first RNA category; 12 targets (6 natural + synthetic), 30-720 nt (mean 209 nt). Best human-expert pipeline: AIchemy_RNA2 (BRiQ-based). Best automated/AI-only: AIchemy_RNA / RhoFold predecessor (Shen2024).
- **CASP15-RNA AF3 retrospective** (Shen2024): per-target r.m.s.d. R1107 6.03 Å, R1108 5.62 Å, R1116 15.78 Å, R1117 2.61 Å, R1149 15.23 Å, R1156 20.91 Å; mean ~11 Å. AF3 beats RosettaFold2NA but loses to AIchemy_RNA2 and to RhoFold+ (mean ~7.6 Å, ~3.4 Å better than AF3 on the same 6 targets).
- **CASP16-RNA**: next-round RNA assessment; cited as continued benchmark for fully-automated RNA predictors against expert-assisted pipelines.
- **RNA3DB** (Bernard2024): hierarchical clustering of PDB single-chain RNAs into train/test with sequence/structure splits; used to probe homology leakage.
  - **RNA3DB_0** (224 orphan RNAs, 10-339 nt): AF3 performance collapses to RhoFold+ level; failures on very small (42, 81 nt) structures - the bottleneck is absence of homology/MSA signal, not length.
  - **RNA3DB_Long** (58 RNAs, 828-3619 nt): AF3 is the only method that handles >800 nt; 57/58 are rRNAs and TM-scores up to 0.9 are largely driven by ribosomal-family memorization; worst two predictions r.m.s.d. >23 Å.
- **New-PDB holdout / RNA-Puzzles / RNASolo** (Bernard2024, Shen2024):
  - RNA-Puzzles: 22 targets, 27-188 nt.
  - RNASolo: 25 single-chains, 45-298 nt.
  - Used as held-out sets; AF3 is "competitive, outperforms most existing solutions" on RNA-Puzzles / RNASolo / RNA3DB_Long (Bernard2024), but underperforms RhoFold+ on the new-PDB holdout and CASP15 (Shen2024). Resolution: AF3 strong on long / ribosomal / known-family RNAs where MSA memorization dominates; weak on single-chain diverse / orphan RNAs relative to purpose-built predictors.
- **HARIBOSS** (RNA-ligand binding-site set): source of structures for CoBRA internal test and for RNA-ligand pocket benchmarks.
- **TR60 / RB9 / JL10 / TL12 / TE18** (RNA binding-site prediction benchmarks):
  - TR60: training-side RNA set.
  - RB9 (Gao2024): RB19 minus TR60 overlap.
  - TE18 (Su2021): external test.
  - JL10: post-2021 junction loops, high structural complexity.
  - TL12: post-2021, low complexity.
- **RNABind** (Zhu2025): structure-based split (TM-score <0.5 between train/test) designed to prevent homology leakage into binding-site evaluation.
- **Comparator binding-site methods**: Rsite, Rsite2, RNAsite, RBind, RLBind, ZeSTa, RNABind, MVRBind (numbers compiled from Gao2024, Zhu2025, Chen2025).

## Key metrics (Mol reference)

- **GDT-TS** (CASP protein): domain-level superposition score, 100 = perfect.
- **TM-score**: global-fold similarity, 0-1; >0.5 = same fold.
- **lDDT / lDDT-Cα**: superposition-free local distance difference test (all-atom / Cα).
- **RMSD / r.m.s.d.95**: r.m.s.d. at 95% residue coverage (drops worst 5%, outlier-robust).
- **pLDDT**: predicted lDDT-Cα, 0-100; AF2 threshold ~70 "usable", >90 "very high".
- **INF (Interaction Network Fidelity)**: RNA-specific, split into INF-WC / INF-NWC / INF-STACK, 0-1.
- **MCQ**: mean circular-quantity deviation over torsions (degrees).
- **P-VALUE, CAD-score, εRMSD, DI**: supplementary RNA/structure metrics.
- **Binding-site metrics**: MCC (primary, class-imbalance robust), AUROC, AUPRC, Precision, Recall, F1; LogAUC and EF1% for ligand enrichment.

## Homology vs structure splits and reported accuracy

- Sequence-identity splits leak tertiary-structure homologues and inflate reported accuracy; RNA3DB hierarchical clustering and RNABind TM-score <0.5 splits (Zhu2025) show large drops in apparent performance when structural homology is excluded.
- AF3's headline RNA numbers are dominated by ribosomal-RNA targets in RNA3DB_Long; orphan-RNA splits (RNA3DB_0) collapse AF3 to the level of general-purpose predictors (Bernard2024).
- For binding-site prediction, structure-based splits (RNABind) produce substantially lower MCC/AUPRC than sequence-identity splits using the same model (Zhu2025), showing the magnitude of homology leakage in older evaluations.

## Known pitfalls and critical findings

- **Training memorization / ribosomal RNA in AF3**: 57/58 RNA3DB_Long targets are rRNAs and were seen during training; AF3's long-RNA dominance is largely memorization, not generalization (Bernard2024).
- **Homology leakage**: sequence- or family-level overlap between train and test is the main driver of inflated RNA structure and binding-site metrics; structure-aware splits (RNA3DB, RNABind) are required for fair evaluation (Bernard2024, Zhu2025).
- **Non-Watson-Crick interactions**: AF3 INF-NWC frequently 0; mean INF-NWC <0.5 even on best-case targets, limiting ligand-pocket and tertiary-contact fidelity (Bernard2024).
- **Stacking vs WC correlation**: INF-STACK tracks INF-WC - if WC is right, stacking usually follows; AF3 is top of ten RNA methods on INF overall but leaves a substantial gap to experimental accuracy (Bernard2024).
- **Torsional geometry (MCQ)**: AF3 beats all other DL methods on MCQ and even challenge-best for <200 nt targets - outputs are physically plausible even when globally misaligned (Bernard2024).
- **Diffusion hallucinations**: unstructured regions are rendered with plausible-looking but incorrect folds; AF2 did not exhibit this failure mode (Bernard2024).
- **Stereochemistry violations**: chirality flips and atom clashes documented in AF3 RNA outputs (Bernard2024).
- **Static, non-dynamical outputs**: AF3 emits a single structure; no ensemble or conformer sampling, a critical limitation for RNA, which often has multiple functional native states (Bernard2024).
- **Data scarcity**: ~5k single-chain RNA structures in PDB; non-WC interactions heavily under-represented; no open AF3 code limits community audit (Bernard2024).
- **Protocol variation**: reported numbers on the same target set can diverge because of differences in MSA construction, template inclusion, post-processing, and per-target confidence filtering; Bernard2024 vs Shen2024 disagreement on AF3-for-RNA is the canonical example.
- **Compute cost as a confound**: AF3 server ~2-5 min for 27-434 nt and hours for 3,000 nt; RNAComposer 1-3 min; RhoFold+ sub-second to minutes; RNAJP hours - throughput differences affect what benchmarks are practical to run (Bernard2024).
- **AF-for-docking caveats**: AF models are often good for binding-site geometry but worse than experimental structures for docking/enrichment (Karelina2023, Zhang2023, DiazRovira2023, Scardino2023); a few targets buck the trend (Lyu2024 on 5-HT2A).
- **Overall RNA verdict** (Bernard2024): "AlphaFold 3 has not yet reached RNAs with the same success as proteins" - driven by diffusion biases, PDB scarcity, under-represented non-WC contacts, orphan-RNA failures, and closed code.
