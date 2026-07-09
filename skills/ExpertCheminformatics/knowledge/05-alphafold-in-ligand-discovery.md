# 05 — AlphaFold in Ligand Discovery

> This section covers using AlphaFold models for structure-based ligand discovery. Part 5 of 10.

## 5.1 Framing: why AF for SBVS is contested

- AF2 side-chain placement is often sufficient for docking in enzyme-like sites (Jumper2021 T1056 zinc-binding); pLDDT > ~70 is the common minimum threshold for docking-grade input.
- pLDDT remains the most actionable per-residue filter for "is this site trustable?" when choosing which AF model to dock into.
- Retrospective VS benchmarks (Karelina2023; Zhang2023; DiazRovira2023; Scardino2023) converged on: **AF models do not beat experimental crystal/cryo-EM structures on enrichment of known ligands** (LogAUC, EF1%) in most cases.
- Consensus from those benchmarks: AF is **not reliably suited for retrospective SBVS** when a holo experimental structure already exists.
- Prospective screens (DiazHolguin2024; Lyu2024) tell a different story — AF-based screens can yield hit rates comparable to, or exceeding, those from cryo-EM-based screens on the same target.
- Retrospective vs prospective divergence explanation: retrospective metrics reward re-finding known chemotypes (which experimental structures were solved bound to); prospective hit rate rewards finding *any* active, including new chemotypes that AF's slightly different pocket shape happens to favour.

## 5.2 AF2 vs AF3 for drug discovery

- AF2 = apo-like protein only; ligand/ion context must be added via docking.
- AF3 extends to ligand / ion / DNA / RNA co-prediction → theoretically one-shot holo-structure for SBVS.
- AF3 caveat for RNA–ligand: Bernard2024 finds AF3 fails to reproduce most non-Watson–Crick interactions (INF-NWC often = 0); because RNA ligand pockets depend on nWC geometry, AF3 is not yet a drop-in for RNA-small-molecule docking.
- For single-chain RNA ligand-site work, RhoFold+ with secondary-structure byproduct and IHA metrics is a better current path than AF3 (Shen2024).
- Practical AF2→AF3 migration rule: use AF3 only when the ligand/cofactor geometry has been explicitly validated on your target class; otherwise dock into AF2.

## 5.3 Bound vs apo conformation issue

- AF predicts **a single static structure**, typically closer to an apo or dominant-state conformation — not an induced-fit holo pocket.
- Consequence: ligands that require induced-fit pocket expansion (e.g. Ralmitaront, A77636, RO5256390 on TAAR1) clash sterically with AF models and fail to dock (DiazHolguin2024).
- A screen built only on AF models is therefore biased toward chemotypes compatible with that one static pocket — "you find what the pocket shape will let you find".
- On TAAR1 specifically, AF predicted an **inactive** state, yet models still enriched **agonists** — because the subpocket geometry near the orthosteric site was close to the agonist-bound cryo-EM (8W89) (DiazHolguin2024).
- Mitigation: AF model **ensembles** (multiple recycles / seeds / dropout) provide conformational diversity; selecting ensemble members by ligand enrichment biases toward ligand-competent models — but this biases to whatever class of ligand is in the training/selection set (all 25 TAAR1 hits were agonists because selection used agonists).
- For antagonist discovery: need an **inactive-state** model and a scoring scheme that penalises active-state features — not trivially available from vanilla AF.

## 5.4 TAAR1 case study (DiazHolguin2024)

### Target & context
- TAAR1 (trace amine-associated receptor 1), class A GPCR, activated by trace amines (tyramine, β-PEA, 3-methoxytyramine); CNS/psychiatric target.
- At time of study: **no experimental TAAR1 structure existed**; cryo-EM 8W89 (β-PEA bound) was released post-submission and used for post-hoc comparison.

### Retrospective enrichment (173 agonists + 11,392 DUD-E–style decoys, Mysinger2012)
- Homology top-percentile model: median LogAUC = 25, EF1% = 11.
- AlphaFold top-percentile model: median **LogAUC = 28, EF1% = 18**.
- Cryo-EM 8W89: LogAUC = 24, EF1% = 13 — AF top models **beat the experimental structure** on retrospective enrichment here.
- Median across all AF models (19) was below cryo-EM (24); only top-5% AF models (LogAUC 27–32) beat cryo-EM → ensemble selection matters.

### Prospective screen
- Library: 16M fragment-like ZINC compounds (MW < 250, LogP < 3.5); 218 trillion protein–ligand complexes scored.
- Successful docks: AF = 6.8M (smaller pocket); homology = 11.3M (larger, more subpockets).
- Overlap of top-10K between AF and homology = **16%** (vs 30–59% within-method between different models) → pocket shape drives compound selection more than scoring function.
- Filters: PAINS removed; Tc > 0.5 to any known TAAR1 agonist excluded; ECFP4 Morgan clustering (1024 bits, r = 2, Tc 0.5); top 2000 clusters visually inspected.
- Purchased: **30 from AF, 32 from homology**.

### Experimental hit rates (Gαs luminescence complementation, Expi293F, 20 µM, β-PEA-normalized)
- AF: **18/30 agonists = 60% hit rate**; pEC50 range 5.1–7.5; 3 compounds with pEC50 6.6–7.5.
- Homology: **7/32 agonists = 22% hit rate**; pEC50 range 4.9–6.5.
- Adjusted for overlap (5 compounds appeared in both top-2000 sets): AF 54%, homology 22%.
- None antagonised β-PEA; none active on A2AR counter-screen → on-target.

### Lead compounds & SAR
- Best AF hit = **compound 30** (AF rank 963, homology rank 22,595): pEC50 = 7.5, Emax = 112% (vs β-PEA Emax = 100%, pEC50 = 6.6); 3-piperideine + furan scaffold; Tc 0.13–0.20 to known agonists; **not in ChEMBL bioactivity** despite being commercial → genuinely novel chemotype.
- 16 analogs synthesised/tested; 4-methyl variant = **compound 65**: Gαs pEC50 = 7.6; cAMP accumulation pEC50 = 9.4; **>25-fold more potent than Ulotaront** (pEC50 6.1, Sunovion TAAR1 clinical candidate).
- Key interactions preserved: salt bridge to D103^3.32; aromatic contacts with V184^EL2, F186^EL2, F195^5.43, F199^5.47, W264^6.48, Y294^7.43.

### Selectivity (PRESTO-TANGO, 36 aminergic GPCRs, 10 µM; 27 with valid controls)
- Compound 65 profile similar to Ulotaront: weak D2 agonism (<pEC50 6, Emax 59%), 5-HT1D (Emax 75%, pEC50 < 6), α2A full agonism (Emax 110%, pEC50 6.0); no 5-HT2A antagonism.
- Compound 65 lacked H1 agonism (compound 30 had H1 Emax 70%) → small structural changes shift off-target profile.

### ADME / PK (compound 65)
- Solubility = 50 mM (excellent).
- Fraction unbound: 61% human, 81% mouse plasma.
- Caco-2: Papp AB = 7.7e-5, BA = 16.8e-5 cm/s; efflux ratio = 2.2.
- Microsomal CLint: 16 µL/min/mg (human), 7 µL/min/mg (mouse) → stable.
- Mouse PK (1 mg/kg i.p.): plasma Cmax = 850 ± 172 nM at 5 min; t½ = 17 min; CL = 225 mL/min/kg; Vd = 6.3 L/kg; brain Cmax = 4707 ± 766 pmol/g; **Kp,brain = 7.9** (high CNS penetration).

### In vivo efficacy (compound 65, TAAR1-KO controls throughout)
- Core body temperature drop ~1 °C at 0.5 and 1 mg/kg in WT, **absent in TAAR1-KO** → on-target.
- PPI elevated at 3 and 6 dB pre-pulse in WT at 1 mg/kg i.p.; no effect in TAAR1-KO; risperidone (0.2 mg/kg) worked in both (D2-mediated control).
- MK-801–induced hyperlocomotion: reduced in WT, not in TAAR1-KO.
- Rotarod: no sedation (unlike xylazine).
- Effective dose 1 mg/kg is **>10× lower than Ulotaront's 3–30 mg/kg** in comparable paradigms.

### What AF did that homology couldn't, on this target
- Higher hit rate (60% vs 22%) and the most potent hits (3 of pEC50 6.6–7.5 all from AF).
- More structurally accurate extracellular TM and binding site (verified against post-hoc cryo-EM 8W89).
- Predicted a tighter, more enclosed pocket that selected smaller, more ligand-efficient scaffolds.
- Generalisation to other GPCRs is **not proven** — Lyu2024 on 5-HT2A got only 26% AF vs 23% cryo-EM; success is clearly target-dependent.

## 5.5 When to use AF for SBVS — workflow recommendations

- **Use AF when**: no experimental structure exists for the target; you are screening prospectively for *new* chemotypes; you can afford to generate and filter a model ensemble; actives (or a related receptor's actives) are available for ensemble selection.
- **Do not rely on AF when**: you already have a good holo crystal/cryo-EM on the same target and ligand class (retrospective benchmarks favour experimental); the target requires induced-fit expansion and you cannot generate or validate an expanded-pocket model; you need antagonists but only active-state templates/actives are available.
- Always filter models by pLDDT at the binding site (residues within ~5 Å of the expected pocket), not just global pLDDT.
- Generate ensembles (AF multiple recycles / seeds / MSA subsampling / dropout); select members by retrospective ligand enrichment on known actives *before* committing to a prospective screen.
- Validate on-target activity with a selectivity / counter-screen panel; AF-discovered hits are not automatically clean.
- For GPCRs: be explicit about which activation state your AF model represents; do not assume "active" just because agonists dock.
- Acknowledge that AF ensemble-based screens bias toward whatever ligand class was used for ensemble selection (DiazHolguin2024 biased entirely to agonists by construction).
- Expect pocket-shape-driven chemotype divergence: AF and homology/experimental screens on the same target overlap only ~15–20% in top-K, so they are complementary, not redundant.
- For RNA targets: default to RNA-specific structure tools (RhoFold+, Shen2024) over AF3 until non-Watson–Crick geometry is validated on your class.

## 5.6 Open questions

- Generality across target classes: TAAR1 is one GPCR; kinase, ion channel, transporter, and allosteric-pocket performance is under-characterised prospectively.
- Can AF ensembles substitute for MD-generated ensembles at lower cost? Not yet benchmarked prospectively at scale.
- How to score binding on AF structures with explicit awareness of prediction uncertainty (pLDDT/PAE-weighted docking) — active research area.
- Orphan-receptor SBVS with AF when no known actives exist for ensemble selection: unproven (Karelina2023 retrospective benchmarks pessimistic; DiazHolguin2024 argues possible but not directly shown).
