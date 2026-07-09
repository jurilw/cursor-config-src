# Mol's literature index

Searchable index of papers Mol draws on. Each entry: path, one-line summary, tags.

Papers live under `/home/juri/Projects/Train_domain_experts/papers/`. Mol's core corpus is folder `09_ML_ProteinStructure_Cheminf/` (7 papers). She also draws from folder 04 (mRNA Metabolism/Delivery) when distilled.

Last updated: 2026-04-24 (v1 distillation, 7 source papers).

## Core corpus — 09_ML_ProteinStructure_Cheminf (7 papers, all distilled)

- [09/Jumper_2021_Nature] — **AlphaFold 2** (canonical protein structure prediction, CASP14 0.96 Å median). tags: protein, structure, af2, foundational
- [09/Shen_2024_NatMethods] — **RhoFold+** accurate RNA 3D prediction, beats AF3 on CASP15 single-chain. tags: rna, structure, 3d, rhofold
- [09/Chen_2023_Bioinformatics] — **BRiQ + AIchemy_RNA2** human-ceiling RNA tertiary modeling, O(n³) not production-grade. tags: rna, structure, briq, manual
- [09/Bernard_2024_BriefBioinform] — **Critical assessment of AlphaFold 3 on RNA**, exposes rRNA memorization + orphan failures. tags: rna, af3, critical, review
- [09/Ouyang_2023_StemCellReports] — Deep learning in stem cells (NOT drug discovery — **misplaced in folder 09**). tags: stemcell, dl, misplaced
- [09/Jang_2026_BriefBioinform] — **CoBRA: compound binding site prediction** via frozen RNA LM + MLP (sequence-only, +22% MCC over structure-aware SOTA). tags: rna, ligand, binding-site, cobra, user-priority
- [09/Diaz-Holguin_2024_SciAdv] — **AlphaFold-accelerated discovery of TAAR1 agonists** (60% prospective hit rate, Compound 65 pEC50 9.4). tags: af, sbvs, gpcr, taar1, prospective

## Adjacent (to be distilled in future passes)

### Folder 04_mRNA_Metabolism_Delivery (priority for Mol's chemistry/LNP/synthesizability sections)
- [04/Mulroney_2024_Nature] — m1Ψ causes +1 frameshifting (critical for mRNA vaccine chemistry)
- [04/Wang_2025_Nature] — RNA chemistry and therapeutics review
- [04/Haar_2023_FrontMolBiosci] — Translation of IVT RNA therapeutics (review)
- [04/Zhang_2023_Nature] — LinearDesign: algorithms for optimal mRNA design (MFE + codon)
- [04/Castillo-Hair_2024_NatComm] — Optimizing 5'UTRs for mRNA-delivered gene editing
- [04/Ferizi_2016_SciRep] — Human CYBA UTR sequences enhance mRNA translation
- [04/Kirshina_2023_Biomolecules] — UTR-region combinations in mRNA design
- [04/Zhang_2024_Cell] — Deep generative models for mRNA sequences
- [04/Du_2021_Cell] — Fto and Mettl3 distinct roles in m6A
- [04/Jiang_2021_SignalTransduction] — m6A modification role in biological function

### Cross-references already distilled in other experts (linked, not duplicated)
- RNA structure methods catalog — Riba section 05 (ViennaRNA, ORFik, etc.)
- RNA foundation models — Evo section 05 + Riba section 06
- Polly section 02 (5'UTR cis-elements) intersects with chemistry via m1Ψ and modified-base effects

## Suggested additions (not yet in corpus)
- Karelina et al 2023 — AlphaFold for SBVS retrospective benchmark (cited in Diaz-Holguin)
- Lyu et al 2024 — 5-HT2A AlphaFold docking success (comparable to cryo-EM)
- Abramson et al 2024 Nature — original AlphaFold 3 paper (AF3 server only; PDF not in our corpus)
- Baek et al 2024 Nature — RoseTTAFold All-Atom (multimodal alternative to AF3, open weights)
- Watson et al 2023 — RFdiffusion (protein design baseline)
- Karikó & Weissman 2005 — original pseudouridine immunogenicity paper
- Sahin/Türeci 2018/2020 — mRNA vaccine development reviews

## How to add new entries
Standard pipeline: PDF → pymupdf4llm → compressor agent → merge into relevant Mol section → add one-line entry above.
