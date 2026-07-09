# 10 — Delta-TE Implications (Riba)

This section covers Riba's RNA-biology-informed recommendations for delta-te. Part 10 of 10.

## Structural features to include (sequence vs explicit structure)

- Evidence is mixed on whether delta-te needs explicit structural features or can learn fold from sequence at scale:
  - Toehold-switch benchmark: sequence-only MLP doubled performance vs a 30-feature thermodynamic model; adding thermo features on top of sequence did NOT significantly improve (Angenent-Mari2020 via Yu2022).
  - PrismNet shows explicit in vivo structure data improves RNA–protein interaction prediction over seq-only (PrismNet).
  - Self-attention nets "learn structural patterns embedded in single RNA sequences"; MSA-Neff and TM-score essentially uncorrelated on RNA-Puzzles (ρ = −0.001) — single-sequence signal is rich (Pearce2022).
  - Implication: large nucleotide-LM embeddings (RNA-FM, RiNALMo) likely encode fold priors; explicit ΔG / pseudoknot features may be redundant but still add interpretability and OOD robustness.
- Useful delta-te structural inputs, ordered by effort:
  - MFE / ensemble ΔG over sliding 30–70 nt windows (ViennaRNA).
  - Predicted base-pair probability matrix (McCaskill / RNA-FM contact head).
  - RNA-FM or RiNALMo embeddings as sequence-conditioned structural priors.
  - For special cases (known pseudoknot / uORF / IRES): 3D from RhoFold+ or DeepFoldRNA with pLDDT filter.
- Production-readiness triage:
  - ViennaRNA ΔG / MFE / MEA — production; fast 5'UTR feature extraction.
  - RNA-FM / RiNALMo embeddings — production as sequence encoders; extract batch-wise.
  - RhoFold+ / DeepFoldRNA — research-grade, use only for specific 3D queries (IRES, riboswitch, aptamer); too slow for genome-scale.
  - AlphaFold3 — server-only, non-commercial; not suitable for pipeline integration.
  - AF2-style 3D for every 5'UTR is overkill; 3D features are high-variance on short UTR fragments.

## RBP-motif and CDS-internal features

- Include G-richness / G4-forming potential in the first 50 nt of CDS (CNBP axis) (Benhalevy2017).
- CDS-internal G-rich motifs are an overlooked TE feature class — most 3'UTR-focused models ignore CDS regulatory structure (Benhalevy2017).
- ARE motif counts alone are unreliable: TTP destabilizes and HuR stabilizes the same AREs — sign is not motif-determined. Use combinatorial features or RBP-occupancy inputs (Hong2023).
- RBP availability is cell-type-specific (Ptbp1 ↑ Vip, Rbfox3 ↑ glutamatergic, Rbm20 ↑ Pvalb); a TE predictor trained on HEK293 will not transfer cleanly to neurons without RBP-expression context (Furlanis2019).
- Ribosome footprint distribution around CNBP sites (local upstream pile-up, downstream depletion in KO) suggests elongation-rate features — not only initiation features — are learnable from Ribo-seq profiles (Benhalevy2017).

## Isoform-resolved labels (APA / 3'UTR AS / alt-TSS)

- Delta-TE modelling must be isoform-resolved: APA, 3'UTR alternative splicing, and alternative TSSs generate distinct 5'UTR/CDS/3'UTR triples per gene per cell type, each with different TE (Furlanis2019; Hong2023).
- Models conditioning only on gene ID will systematically mispredict TE in tissues with divergent APA patterns (Hong2023).
- Ribosome-engaged isoforms are cell-type-divergent — supports the isoform-resolution requirement against the counter-claim that alt-splicing does not expand the proteome (Furlanis2019 vs Tress/Abascal/Valencia 2017).

## 3'UTR biology considerations

- 3'UTR length is a primary regulatory dimension: short vs long 3'UTRs differ in miRNA sites, RBP sites, localization signals, and often TE sign (Hong2023).
- ARE sign ambiguity (TTP vs HuR) means 3'UTR ARE count is not a sign-consistent feature (Hong2023).
- Condition on cell-type-specific RBP expression when scoring 3'UTR motifs; motif presence without RBP context is weak signal (Furlanis2019; Hong2023).

## Effect sizes, validation, and benchmarks

- Target effect-size resolution for HEK293-trained models: CNBP KO-like perturbations cause ~−30% TE on G-rich CDS targets and ~−20% bulk protein — a predictor should resolve this order of magnitude (Benhalevy2017).
- Disease-linked validation set: DM2 (CNBP loss) phenocopies the KO translation defect; mis-predicted TE at G-rich CDS sites in DM2 patient samples is a useful validation probe (Benhalevy2017).
- Use CASP15+ blind sets as reference performance for any 3D component; Rfam-based numbers are likely inflated by homology leakage.

## Conflicts and caveats to carry into modelling

- Training/test leakage in RNA 3D benchmarks is documented; published numbers likely overstate capability (NucleoSeeker; Upadhyay2026; Nithin2024).
- AF3 is not uniformly best on RNA: Wang2025 reports AF3 CASP15-RNA RMSD 11.03 Å vs Nithin2024 blind B1 median 8.79 Å — different test sets, not directly comparable; RhoFold+ (7.74 Å on CASP15) remains stronger on community benchmarks (Wang2025; Nithin2024).
- DeepFoldRNA: Pearce2022 reports avg 2.68 Å on 105 Rfam structures; Wang2025 CASP15-RNA re-benchmark reports 9.25 Å — overfitting / training leakage likely for Rfam numbers (Pearce2022; Wang2025).
- Nithin2024 warns ML-based methods may show "artificially inflated results" due to homologous structures in training sets (e.g., DeepFoldRNA's 2.96 Å median on a 139-RNA dataset); blind B1 drops median to ~10 Å for all DL methods (Nithin2024).
- Non-canonical interactions (INF_nwc) are a universal weakness across predictors — affects tertiary-structure-dependent regulatory motifs (RNA-Puzzles-era benchmarks).
- Conformational flexibility: riboswitches and IRES have multiple functional states; single-structure output misleads TE models (general).
- Artificial/designed 5'UTRs (therapeutics) are out-of-distribution for most predictors — flag for uncertainty quantification.
- CNBP was previously labelled a transcription factor / DNA binder (Rajavashisth1989; Michelotti1995) and later an IRES trans-acting factor (Gerbasi & Link 2007) or TOP-mRNA binder (Iadevaia2008); Benhalevy2017 resolves in favour of a cytoplasmic RBP with cap-dependent, G-rich CDS targets across thousands of mRNAs, not IRES- or TOP-restricted (Benhalevy2017).

## What NOT to do

- Do NOT run AF3 / RhoFold+ / DeepFoldRNA genome-wide for 5'UTRs — cost not justified, high variance on short fragments.
- Do NOT rely on AlphaFold3 server for pipeline integration (non-commercial, server-only).
- Do NOT trust Rfam-trained 3D benchmark numbers without checking homology leakage; anchor on CASP15+ blind sets.
- Do NOT use raw ARE motif counts as a sign-consistent feature (TTP vs HuR ambiguity) (Hong2023).
- Do NOT condition only on gene ID; ignoring APA/3'UTR AS will mispredict TE in tissues with divergent isoform usage (Furlanis2019; Hong2023).
- Do NOT transfer a HEK293-trained TE predictor to neurons without RBP-expression context (Furlanis2019).
- Do NOT ignore CDS-internal G-rich / G4 structure by focusing only on UTRs (Benhalevy2017).
