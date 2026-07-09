# 07 — Nucleic Acid Chemistry

This section covers nucleic acid chemistry (currently thin — pending folder 04 additions). Part 7 of 10.

## RNA backbone and base-pairing chemistry

- RNA has 4 nt (A/C/G/U) vs 20 AAs; 6 backbone torsions (α, β, γ, δ, ε, ζ) plus sugar-pucker χ per nt vs only Φ/Ψ for proteins (peptide bond planar) (Bernard2024).
- Three base edges: **Watson–Crick edge, Hoogsteen edge, sugar edge**. Cis/trans glycosidic orientations → 12 edge-orientation combos × base identity = >200 possible base pairs. Only cis WC/WC (AU, CG, GU wobble) appear in 2D structure notation.
- Stacking interactions: 4 types (upward / downward / outward / inward, Leontis–Westhof framework).
- Long-range (tertiary) base pairs dominate RNA global topology; loops, junctions, kissing-loops, G-quadruplexes are recurrent modules (Chen2023).
- RNA length distribution spans ~10 nt to >5000 nt (ribosomes); protein median ~few hundred AA.

## Folding thermodynamics

- RNA folds into **multiple native states** (not a single minimum like most proteins); thermodynamic ensemble view required (Bernard2024). Current predictors output one state — a chemistry-relevant limitation.

## Ion and small-molecule chemistry

- Metal ion binding: Mg²⁺ / Na⁺ bind diffusely along the phosphate backbone without specific pockets; electrostatic + steric driven (Jang2026 citing Draper2005, Philips2012 MetalionRNA).
- Small-molecule RNA binding sites are **geometrically concave** (Jang2026, Su2021 — confirmed by LN-curvature analysis).
- PDB 6WTR: pir-miRNA-300 apical loop fused to ydaO riboswitch, complexed with c-di-AMP. c-di-AMP acts as an off-switch, binds between two pseudoknots via intermolecular stacking; stabilises RNA structure (Shoffner2020, Gao2014). CoBRA MCC 0.923 vs ZeSTa 0.121 on this case — sequence-based wins on unique junction binding.
- PDB 1FMN: RNA aptamer + flavin mononucleotide (FMN); binding site strongly correlates with LN curvature (r = −0.541, p = 8e-4).

## Placeholder note — under-populated section

- This section is **thin** because the current mol_v1 corpus is dominated by structure-prediction papers, not chemistry primaries.
- Suggested additions from **folder 04** (to be ingested in a later pass):
  - m6A (N6-methyladenosine): biogenesis, writers/erasers/readers, effect on structure/stability/translation.
  - m1Ψ (N1-methylpseudouridine): base-pairing behaviour, immunogenicity reduction, use in mRNA vaccines.
  - Mulroney 2024 (frameshift on m1Ψ-modified mRNA): chemistry → ribosome fidelity consequences.
  - LNP chemistry: ionisable lipids, PEG-lipid, helper lipids, encapsulation efficiency, manufacturability constraints.
- Until ingested, this section should be treated as a **stub** — chemistry-specific guidance (modified bases, 2′-OMe, phosphorothioates, LNP formulation) is not yet represented here.
