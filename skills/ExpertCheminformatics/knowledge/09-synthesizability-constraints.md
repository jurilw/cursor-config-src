# 09 — Synthesizability Constraints

This section covers synthesizability constraints for designed sequences (currently thin). Part 9 of 10.

## Status: PLACEHOLDER — thin coverage in current corpus

- Current corpus only touches synthesizability tangentially (small-molecule commercial availability, modified-base absence from training data).
- No dedicated treatment of oligonucleotide / mRNA solid-phase synthesis constraints in extracted papers.

## Preserved content — modified-base / chemical-modification gaps (RNA side)

- RNA structure predictors assume canonical A/C/G/U only; modified nucleotides (pseudouridine Ψ, N1-methylpseudouridine m1Ψ, m6A, 2′-OMe) are absent from training data.
  - Predictions for chemically modified therapeutics are **extrapolation, not interpolation**.
- BRiQ's 1,500-rotamer library is derived from PDB → excludes modifications.
- AF3's token vocabulary (32) has 3 "unknown" slots but no principled embedding for modified bases.
- Implication: sequence designs that rely on modified bases for manufacturability (e.g. m1Ψ-substituted mRNA) cannot be natively scored by current folding models.

## Preserved content — small-molecule synthesizability (from TAAR1 SBVS thread)

- TAAR1 library used ZINC fragment-like filters: MW < 250 Da, LogP < 3.5 (DiazHolguin2024).
- Only commercially available compounds were purchased for experimental testing → de-facto make-it-first filter.
- Make-on-demand billions-scale synthon libraries used for SAR expansion (Sadybekov2022 method adopted).
- PAINS filter applied (Baell2010) to eliminate promiscuous/artifact scaffolds.
- Tanimoto similarity filter Tc > 0.5 to known actives removed trivial analogs; top hits reached Tc 0.13–0.20 (novelty preserved).
- Compound 30 (3-piperideine-furan scaffold): commercial, cheap, no prior TAAR1 bioactivity in ChEMBL — example of chemically accessible novelty from AF-based SBVS.
- In-house virtual library generation from readily available building blocks used for analog series 63–78.

## PENDING — topics to add in next corpus sweep (oligonucleotide / mRNA synthesizability)

- **Solid-phase synthesis constraints** (phosphoramidite chemistry)
  - Length ceilings (~100–200 nt practical for SPS before coupling efficiency collapses).
  - Per-step coupling yield compounding (99.5%^N problem).
  - Depurination risk for long A-runs.
  - Need for IVT (in-vitro transcription) beyond SPS length limits.
- **GC content constraints**
  - Target windows (typically 40–60%) for IVT yield and stability.
  - Local GC windows vs global GC.
  - Low-GC stretches → T7 slippage / abortive transcripts.
  - High-GC stretches → secondary structure during synthesis, premature termination.
- **Repeat avoidance**
  - Homopolymer runs (A_n, T_n, G_n ≥ 5–6) cause polymerase slippage.
  - Tandem repeats → recombination / deletions in plasmid template.
  - Inverted repeats → hairpins that stall IVT.
- **Secondary structure during synthesis**
  - Strong local hairpins at 5′ of IVT template → poor T7 initiation.
  - Strong structure on ssDNA oligo during SPS → detritylation / coupling failures.
  - ΔG thresholds used by IDT / Twist / GenScript gene-synthesis QC (commonly ΔG > −20 kcal/mol at 37 °C for manufacturable blocks).
- **Codon adaptation constraints (CAI vs naturalness)**
  - CAI (Sharp & Li) maximisation → unnaturally biased usage, can hurt folding / TE.
  - tAI, CSC, nTE as alternatives.
  - Trade-off: CAI-optimal ≠ translation-optimal ≠ synthesizable (may create forbidden motifs, extreme GC, repeats).
  - Codon harmonisation vs optimisation for heterologous expression.
  - Need to avoid cryptic splice sites, poly-A signals, restriction sites introduced by recoding.
- **Modified-base availability (therapeutic-grade)**
  - GMP-grade availability of m1Ψ, 5moU, Ψ, m5C — commercially restricted set.
  - Cap analogs (CleanCap AG, ARCA) — licensing / cost constraints.
  - 2′-OMe, 2′-F, LNA, PS backbones — position-dependent tolerability and synthesis cost.
  - Not all positions tolerate all modifications (coupling efficiency drops for bulky 2′ groups).
  - Impact on downstream enzymatic steps (capping, polyadenylation, ligation).
- **IVT-specific constraints**
  - T7 / SP6 promoter +1 nucleotide preferences (G-start bias).
  - 3′ end heterogeneity, need for templated poly-A vs enzymatic tailing.
  - dsRNA byproduct formation → immunogenicity liability (ties to Section on innate sensing).
- **Delivery-compatibility constraints**
  - LNP-compatible length / charge windows.
  - Ionisable lipid chemistry interactions with modified backbones.

## Cross-references

- Modified-base scoring gap → see Section 03 (RNA structure prediction methods) and Section 10 (Δ-TE implications).
- dsRNA / immunogenicity overlap → Immunology expert scope (Tilly).
- CAI / codon usage scoring → Translation expert scope (Polly).
