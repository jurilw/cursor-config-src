# Riba's literature index

Searchable index of papers Riba draws on. Each entry: relative path to PDF, one-line summary, tags.

Papers live under `/home/juri/Projects/Train_domain_experts/papers/`. Riba's core corpus is folder `03_RNA_Structure_RBPs/` (15 papers). She also draws from 04 (mRNA metabolism, 3'UTR, modifications) and 06 (RNA LMs) when relevant.

Last updated: 2026-04-24 (v1 distillation, 15 source papers).

## Core corpus — 03_RNA_Structure_RBPs (15 papers, all distilled)

**RNA structure prediction (5 papers → sections 01, 02, 05)**
- [03/Nithin_2024_NAR] — Comparative analysis of RNA 3D structure prediction methods: blind-test benchmark shows all DL methods drop to ~10 Å on unseen families. tags: structure, 3d, benchmark, blind-test
- [03/Wang_2025_CurrOpinStructBiol] — Deep learning for RNA structure prediction (review). tags: structure, review, dl
- [03/Upadhyay_2026_CurrOpinStructBiol] — From sequence to structure: comprehensive review. tags: structure, review, seq-to-struct
- [03/Pearce_2022_RNA] — DeepFoldRNA — de novo RNA tertiary (2.68 Å on Rfam, 9.25 Å on CASP15 — watch leakage). tags: structure, 3d, deepfoldrna
- [03/AlphaFold_Angermueller_2015_Cell.pdf] — **Actually Yu/Qi/Ding 2022**: DL in RNA structure studies. tags: structure, dl, review, filename-correction

**Tools and frameworks (3 papers → sections 05, 06)**
- [03/Sweeney_2021_NatComm] — R2DT: template-based 2D structure prediction + visualization (Rfam + Infernal + Traveler). tags: structure, 2d, template, r2dt
- [03/Stanton_2016_Nature.pdf] — **Actually Van Nostrand 2016 Nat Methods**: original eCLIP protocol. tags: rbp, eclip, method, filename-correction
- [03/Celaj_2023_RNA] — BigRNA: RNA foundation model for function discovery (RNA-seq + RBP/miRNA heads). tags: rna, foundation, functional

**RBPs and binding (4 papers → sections 03, 07)**
- [03/Van_Nostrand_2020_Nature] — Large-scale binding + functional analysis, ENCODE 150 RBPs eCLIP in K562/HepG2 with KD RNA-seq. tags: rbp, eclip, encode, atlas
- [03/Jolma_2020_GenomeRes] — Binding specificities of human RBPs via HTR-SELEX; 31% bind stem-loops, 47% bind multiple motifs. tags: rbp, htr-selex, motif
- [03/Ray_2023_SciRep] — RBPs that lack canonical RBDs; PRIESSTESS re-analysis revealing eCLIP G-rich artifact. tags: rbp, non-canonical, eclip-artifact
- [03/Sancho_2022_BriefBioinform] — DeepRBP: predicts RBP-gene regulation at Spearman 0.854 from expression alone. tags: rbp, dl, splicing

**RBP/translation crossover (3 papers → sections 07, 08)**
- [03/Benhalevy_2017_CellRep] — CNBP (CCHC-ZF) binds G-rich CDS, resolves G4, KO drops TE −33% on top targets. tags: rbp, cnbp, g4, translation, cds
- [03/Furlanis_2019_NatNeurosci] — RiboTRAP: ribosome-engaged transcript isoforms in neurons (cell-type TE). tags: rbp, translation, neuro, isoform
- [03/Hong_2023_Cell] — 3'UTR diversity: APA, AS, AREs, miRNAs, RBPs, cancer relevance (review). tags: 3utr, apa, review, ribp

## Adjacent (cross-folder references)
- [04/Mulroney_2024_Nature] — m1Ψ mRNA frameshifting (modification, relevant for section 04 when added). tags: modification, m1psi
- [04/Du_2021_Cell] — Fto and Mettl3 distinct roles in m6A (queued for section 04). tags: m6a, modification
- [04/Jiang_2021_SignalTransduction] — m6A modification role in biological function review. tags: m6a, review
- [06/Penić_2025_NatComm] — RiNALMo (RNA FM used as structure encoder in section 06). tags: rna, foundation
- [06/Chen_2022_Science] — RNA-FM original (referenced throughout sections 06, 09). tags: rna, foundation

## Suggested additions (not yet in corpus)
- Dominguez et al 2018 Mol Cell — sequence, structure, and context of RNA binding
- Sun et al 2021 — PrismNet: structure-aware RBP binding model (in vivo SHAPE + eCLIP)
- Spitale et al 2015 Nature — icSHAPE pioneering in vivo probing
- Kudla et al 2009 Nature — 5'UTR structure and translation trade-offs
- Leppek/Das/Barna 2018 — already in Polly's corpus, Riba can reference via cross-link
- Vicens & Kieft 2022 — IRES classification review (for section 02)
- Seemann et al 2019 — PETfold probabilistic prediction
- Sato et al 2021 — MXfold2 paper
- Fu et al 2022 — UFold paper
- Wang et al 2024 RNADiffFold — diffusion model for 2D structure

## How to add new entries
Standard pipeline: PDF → pymupdf4llm → compressor agent → merge into relevant section → add one-line entry above.
