# 02 — Protein Structure Prediction Methods

This section covers protein structure prediction methods from a drug-discovery perspective. Part 2 of 10.

## AlphaFold 2 — architecture

- Two-stage network: **Evoformer trunk** (48 blocks, no shared weights) then **structure module** (8 blocks, shared weights) (Jumper2021).
- Evoformer jointly processes an MSA representation (s × r × c) and a pair representation (r × r × c), exchanging information every block via outer-product-mean (Jumper2021).
- Evoformer key ops: row-wise MSA attention biased by pair rep, column-wise MSA attention, **triangle multiplicative update**, and **triangle self-attention** (starting/ending node) — enforce triangle-inequality consistency on pair distances (Jumper2021).
- Structure module: residue gas of free-floating backbone frames (rotation R_k + translation t_k) initialised at origin; updated by **Invariant Point Attention (IPA)** — queries/keys/values projected into each residue's local frame so attention is invariant to global rotation/translation (Jumper2021).
- Training signal: **FAPE loss** (frame-aligned point error, clamped L1 over N_frames × N_atoms under all frame alignments) is the main source of chirality; auxiliary heads give distogram (binned distance CE), masked-MSA (BERT-style, co-trained), lDDT-Cα, side-chain, and structure-violation losses (Jumper2021).
- **Recycling**: 3 iterations of the whole network at inference; large accuracy gain at modest training cost (Jumper2021).
- Geometry cleanup: chain-break tolerance during refinement, final Amber99sb relaxation in OpenMM (Jumper2021).

## AlphaFold 2 — inputs, training, compute

- **MSAs**: jackhmmer over UniRef90 (v.2020_01) and MGnify (v.2018_12); HHBlits over BFD (65,983,866 clusters / 2.2 B seqs, custom-built) and Uniclust30 (v.2018_08); templates via HHSearch on PDB70 (Jumper2021).
- **Training corpus**: PDB snapshot 2019-08-28, release cutoff 2018-04-30; chains clustered at 40% seq-id and sampled inverse to cluster size; 256-residue crops, batch 128 (Jumper2021).
- **Self-distillation**: ~350k Uniclust30 sequences, predictions used as targets in 75% of training batches — critical ablation, ≈ −2 GDT when removed (Jumper2021).
- Compute: 128 TPU v3 cores, ~1 week initial + ~4 days fine-tune; V100 inference 0.6 min / 256 res, 2.1 h / 2500 res; memory quadratic in residues, 16 GB V100 caps ~1,300 residues (Jumper2021).
- License: Apache 2.0, weights and code open (github.com/deepmind/alphafold) — production-viable (Jumper2021).

## AlphaFold 2 — accuracy and MSA dependence

- CASP14: median backbone Cα r.m.s.d.95 **0.96 Å** (95% CI 0.85–1.16) vs next-best 2.8 Å; all-atom 1.5 Å vs 3.5 Å. Reference: C-atom width ≈ 1.4 Å (Jumper2021).
- Accuracy falls sharply below ~30 MSA sequences; plateau above ~100 (Jumper2021).
- Database ablations (mean GDT loss): BFD removed −0.4; MGnify removed −0.7; both removed −6.1 (Jumper2021).
- Largest architectural ablation: no IPA + no recycling ≈ −15 GDT (Jumper2021).

## pLDDT and pTM — confidence interpretation

- **pLDDT** is per-residue and predicts lDDT-Cα; linear fit lDDT-Cα = 0.997·pLDDT − 1.17, Pearson r = 0.76 over n = 10,795 chains — treat as local-quality score, not global (Jumper2021).
- **pTM** is a global TM-score estimate: TM = 0.98·pTM + 0.07, r = 0.85 (Jumper2021).
- Drug-discovery rule of thumb: pLDDT > 90 on binding-site residues is the threshold at which models have been used prospectively for docking (DiazHolguin2024).
- pLDDT is a structural-confidence proxy, not a functional-state proxy — a high-pLDDT model can still sit in the wrong conformation (see apo-vs-holo below).

## Known limitations for drug discovery

- Native AF2 v2 has no RNA, DNA, or ligand support; heterotypic-contact-dominated chains in large complexes are a weak point (addressed by AF-Multimer and AF3) (Jumper2021).
- Prior docking literature found AF2 binding-site side-chains too imprecise for ligand screening (Karelina2023; Zhang2023; Scardino2023; DiazRovira2023).
- **Single-structure bias**: AF2 returns one predominant conformation. For TAAR1, the default prediction was inactive-like; it could not reproduce alternative pockets stabilised by larger agonists (Ralmitaront pocket between TM4/TM5; adamantane of A77636 reshaping EL2) — these ligands clashed and could not be docked (DiazHolguin2024).
- Apo-vs-holo: AF2 output is effectively a consensus fold, not an ensemble — pocket plasticity is under-represented.

## Making AF2 work prospectively — practical recipe (GPCR case)

- Generate many models: AF2 v2.1 default settings, full UniProt sequence, 1000 models per target (DiazHolguin2024).
- Compare to a restrained homology baseline (MODELLER v10.2, 4 aminergic-GPCR templates at 33–37% seq-id, β1-adrenergic PDB 7BU6 chosen, 1000 refined models with a χ1 dihedral restraint on F186^45.54: 5 kcal/mol, phase 315°, period 3) (DiazHolguin2024).
- Select among models by **docking-enrichment** against a known actives/decoys set rather than by pLDDT alone (DiazHolguin2024).
- Post-hoc vs cryo-EM (PDBs 8JLN/O/P/Q/R, 8JSO, 8UHB, 8W87–8A, 8WC8/CA), AF vs homology average Cα RMSD: TM 0.7 vs 1.1 Å; loops 2.8 vs 4.1 Å; binding site 0.7 vs 0.9 Å; binding-site side chains 1.4 vs 1.6 Å — AF wins extracellular/binding site; homology slightly better intracellular because template was G-protein-bound active state (DiazHolguin2024).
- Takeaway: AF2 + ensemble + enrichment-guided selection beats the prior "AF side-chains too soft for docking" conclusion.

## AlphaFold 3 — scope and constraints

- Unified diffusion-based model: predicts protein–protein multimers, protein–ligand complexes, protein–nucleic-acid complexes, covalent modifications, and ions in a single pass (supersedes AF-Multimer and fills the AF2 ligand/NA gap noted above).
- Replaces the AF2 structure-module / FAPE design with a **diffusion decoder** over all-atom coordinates, conditioned on an Evoformer-style trunk.
- Implications for drug discovery: direct ligand pose prediction, nucleic-acid–protein interfaces, and multi-chain assemblies without separate tools — addresses the heterotypic-contact weakness flagged in AF2 (Jumper2021).
- **License/availability constraint**: no open weights; server-only access with rate limits and (initially) no-commercial-use terms — blocks integration into in-house screening pipelines and large-scale ensemble generation of the kind that rescued AF2 for TAAR1 (DiazHolguin2024). Plan around this limit when designing drug-discovery workflows.

## RoseTTAFold family — multimodal alternative

- **RoseTTAFold**: three-track architecture (1D sequence, 2D pair, 3D coords) developed in parallel with AF2; open-source, generally lower accuracy than AF2 on CASP14-like monomers but competitive for many practical targets.
- **RoseTTAFoldNA**: extends the three-track design to protein–nucleic-acid complexes (DNA and RNA), filling a gap AF2 left open.
- **RoseTTAFold All-Atom (RFAA)**: unified atomic representation handling proteins, nucleic acids, small-molecule ligands, covalent modifications, and metals — an open-weight counterpart to AF3's scope, usable for in-house docking/screening where AF3 licensing blocks deployment.
- Transferable lessons from AF2 relevant to the whole family and to RNA work (Jumper2021):
  - MSA-conditioned pair-representation + triangle constraints function as a general biopolymer structural prior.
  - Self-distillation is critical when labelled data is scarce (PDB has ~5k RNA chains).
  - pLDDT-style per-residue confidence is essential for downstream filtering.
  - End-to-end differentiable pipelines beat contact-map → heuristic reconstruction.

## Drug-discovery decision checklist

- Use **pLDDT > 90 over binding-site residues** as the minimum gate for docking-grade models (DiazHolguin2024).
- Do not trust a single AF2 structure for pocket conformation — generate an ensemble (e.g., 1000 models) and rank by docking enrichment against known actives, not by pLDDT (DiazHolguin2024).
- Expect AF2 to bias toward one functional state (often inactive for GPCRs); cross-check with restrained homology models built from templates in the target state (DiazHolguin2024).
- For protein–ligand or protein–NA complexes: AF3 (server, licence-limited) or RFAA (open, deployable) rather than AF2.
- For pocket plasticity, apo↔holo transitions, or cryptic pockets: static predictors (AF2/AF3/RF) are a starting point, not an answer — pair with MD, enhanced sampling, or ensemble-selection workflows.
