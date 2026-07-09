# 08 — mRNA, LNP, and Delivery

This section covers mRNA LNP and delivery (currently thin — pending folder 04 additions). Part 8 of 10.

## Status

- **Section is pending** — current corpus contributes essentially no direct coverage of mRNA therapeutics, chemical modifications, LNP formulation, or delivery chemistry.
- Retained here only to hold the slot in the Mol v1 outline until folder 04 papers are ingested.

## What the current corpus says (preserved)

- None of the 5 Group-A papers cover mRNA therapeutics, modifications (m1ψ, m5C), LNP formulation, or delivery.
- Group B papers do not address the topic either.
- Tangential signal from CoBRA (Group B): mRNA-UTR–pretrained LMs (UTRLM-MRL, UTRLM-TE_EL, SpliceBERT variants) underperformed ncRNA-LMs on structured-RNA binding-site tasks.
  - Implication: UTR LMs appear to encode **regulatory-sequence statistics** (TE, MRL, splice context) rather than **structural pocket statistics** — relevant when deciding whether a UTR LM embedding is an appropriate prior for LNP/payload design vs. an expression/stability prior.

## Downstream / structural-prediction implication (from Group A)

- For mRNA therapeutic structure, **no current predictor handles full-length 5′UTR + CDS + 3′UTR (>1 kb) accurately**.
  - RhoFold+ training is capped at 256 nt.
  - AF3 handles long RNA but reliably only for ribosomal-family homologs.
- Practical consequence: structure-aware mRNA design (e.g. minimum-free-energy CDS, avoiding dsRNA motifs that trigger innate sensing) cannot currently be driven end-to-end by a single tertiary-structure predictor — it remains a secondary-structure / thermodynamics problem.

## Pending additions (flagged for ingestion from folder 04)

- **Wang 2025, Nature** — RNA chemistry / modified-nucleotide landscape for therapeutic mRNA (m1ψ, m5C, cap analogs); expected to anchor the modification-chemistry subsection.
- **Haar 2023** — IVT-based mRNA therapeutics; expected to cover IVT process chemistry, dsRNA byproducts, purification, and manufacturability constraints.
- **Zhang 2023, LinearDesign** — joint codon-usage + mRNA-structure optimisation (MFE + CAI); expected to anchor the "sequence design under structural + translational constraints" subsection.
- **Castillo-Hair 2024** — mRNA design / expression modelling from folder 04; expected to link sequence-level design choices to measured expression.

## Open questions to resolve once folder 04 is merged

- Which modification set (m1ψ vs. m1ψ+m5C vs. unmodified + optimised sequence) is the right default for a design-time objective?
- How should LinearDesign-style MFE optimisation interact with UTR-LM scores for TE / stability — complementary objectives or in tension?
- What is the minimum viable delivery-chemistry layer needed so a sequence-level design pipeline returns a **makeable** LNP-formulated candidate rather than a sequence in isolation?
