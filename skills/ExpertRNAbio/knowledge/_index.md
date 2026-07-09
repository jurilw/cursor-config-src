---
type: bmad-distillate
sources:
  rna_structure_prediction:
    - "Nithin et al 2024 — Comparative analysis of RNA 3D structure prediction methods (NAR)"
    - "Wang 2025 — Deep learning for RNA structure prediction (Curr Opin Struct Biol)"
    - "Upadhyay 2026 — From sequence to structure: comprehensive review (Curr Opin Struct Biol)"
    - "Pearce et al 2022 — De novo RNA tertiary structure prediction (RNA)"
    - "Yu, Qi, Ding 2022 — Deep learning in RNA structure studies (Front Mol Biosci, mislabeled as 'AlphaFold Angermueller 2015')"
  structure_tools_and_fms:
    - "Sweeney et al 2021 — R2DT framework for predicting and visualizing RNA 2D (Nat Commun)"
    - "Van Nostrand et al 2016 — eCLIP (Nat Methods, mislabeled as 'Stanton 2016')"
    - "Celaj et al 2023 — BigRNA: RNA foundation model for discovery (RNA)"
  rbps_and_binding:
    - "Van Nostrand et al 2020 — Large-scale RBP binding and functional analysis (Nature, ENCODE 150 RBPs eCLIP)"
    - "Jolma et al 2020 — Binding specificities of human RBPs (Genome Res, HTR-SELEX)"
    - "Ray et al 2023 — RBPs that lack canonical RBDs (Sci Rep, PRIESSTESS re-analysis)"
    - "Sancho et al 2022 — DeepRBP: deep NN for inferring splicing regulation (Brief Bioinform, mislabeled as 'Dominguez')"
  translation_crossover:
    - "Benhalevy et al 2017 — CCHC-ZF CNBP resolves G4 in CDS (Cell Rep)"
    - "Furlanis et al 2019 — Landscape of ribosome-engaged transcript isoforms (Nat Neurosci, RiboTRAP)"
    - "Hong et al 2023 — 3'UTR diversity: expanding repertoire of RNA (Cell)"
downstream_consumer: "ExpertRNAbio — Riba — domain expert agent for RNA biology and structure in the delta-te project"
created: "2026-04-24"
source_papers: 15
token_estimate: 20429
parts: 9
notes:
  - "Section 04-rna-modifications is intentionally empty — no m6A/pseudouridine papers in source corpus. Add when Mulroney 2024 and m6A-specific papers from folder 04 are distilled."
  - "Two filename corrections: '03_AlphaFold_Angermueller_2015_Cell.pdf' is actually Yu/Qi/Ding 2022 Front Mol Biosci RNA structure DL review. '13_...Stanton_2016_Nature.pdf' is actually Van Nostrand 2016 Nat Methods eCLIP (Stanton is mid-author)."
  - "'09_Journal_Title_Here_..._Dominguez_2022.pdf' was renamed to DeepRBP_Sancho_2022 during audit."
---

## Orientation
- Topic-sharded knowledge distillate for ExpertRNAbio (Riba) supporting delta-te: nucleotide-level TE embedding, with RNA-biology inputs on structure, RBPs, and 3'UTR regulation
- Built from 15 source papers (folder `03_RNA_Structure_RBPs/`) via 4 compressor groups + 9 section mergers (section 04 empty; no modification papers in source set)
- Granularity: one distillate per topic within Riba (NOT per paper)

## Section Manifest (9 parts; section 04 empty)
- **01-rna-secondary-structure.md** — base-pairing rules (canonical + non-canonical ~33%), thermodynamics/MFE plateau at ~70% BP accuracy, co-transcriptional folding, pseudoknots (KnotFold, RNA-km, DMfold), G-quadruplexes, riboswitches, probing (SHAPE/DMS/icSHAPE), DL 2D predictors (MXfold2, UFold, SPOT-RNA2, RNADiffFold).
- **02-rna-tertiary-structure.md** — motifs (coaxial stacking, A-minor, kissing loops, kink-turn, GQ), IRES class I-IV with decreasing eIF requirements, PDB <1% RNA coverage, CASP15 RhoFold+ 7.74 Å best DL, TM-score_RNA conventions.
- **03-rbp-binding-and-specificity.md** — methodology catalog (eCLIP, iCLIP, PAR-CLIP, HTR-SELEX, RNAcompete, RBNS), RBP motif catalogs (Van Nostrand 150-RBP, Jolma PWMs, Ray non-canonical), Ray eCLIP G/GC-rich artifact warning, 31% of RBPs bind stem-loops.
- **04-rna-modifications.md** — EMPTY. To be filled when m6A/Psi papers are added.
- **05-structure-prediction-tools.md** — ~50 tools catalogued: classical (ViennaRNA, RNAstructure, Mfold), pseudoknot specialists (IPknots, pKiss), template-based (R2DT w/ Rfam+Infernal+Traveler), DL 3D (RhoFold+, DeepFoldRNA, AlphaFold 3, SPOT-RNA, E2Efold), Nithin 2024 blind-test warnings. **AF3 fails RNA-ligand interfaces.**
- **06-rna-foundation-models-for-structure.md** — RNA-FM family (Chen 2022, RiNALMo, AIDO.RNA), BigRNA (RNA-seq + RBP/miRNA prediction, NOT structure predictor), ERNIE-RNA (structure-prior attention), OmniGenome (Seq2Str/Str2Seq), RhoFold+ uses RNA-FM embeddings.
- **07-rbp-regulation-translation-decay.md** — CNBP (−33% TE KO), direct decay factors (DDX6, DDX3X, LARP4, RBM15) vs stabilizers (IGF2BP3, FMR1, AKAP1), splicing SR vs hnRNP dichotomy, RiboTRAP cell-type isoform TE, DeepRBP predicts RBP-gene regulation at Spearman 0.854 from expression alone.
- **08-3utr-biology.md** — APA drives >50% of genes to multiple 3'UTR isoforms, CD47 location-determining 3'UTR, TTP/HuR ARE sign-ambiguity, pan-cancer 3'UTR shortening, ~20% of neuronal DR events are ALEs.
- **09-structure-function-delta-te.md** — 5'UTR ΔG + RNA-FM embeddings as production structural features, pseudoknot non-nested predictors for IRES, CNBP effect-size floor (−33% TE), ARE sign-ambiguity caveat, isoform resolution mandatory.
- **10-delta-te-implications.md** — Riba's RNA-biology-informed recommendations for delta-te (structural feature design, isoform resolution, RBP conditioning, validation).

## Cross-Cutting Items
- **Non-canonical base-pairs are ~33% of contacts in structured RNAs.** Any 2D predictor limited to WC+wobble leaves a third on the table.
- **MFE folders plateau at ~70% BP accuracy.** DL predictors on held-out-family tests struggle to clearly beat this ceiling; beware homology-split leakage.
- **eCLIP has a G/GC-rich k-mer artifact.** Peaks shared across unrelated RBPs are cross-link bias, not specificity. RBNS/HTR-SELEX concordance required.
- **31% of RBPs bind structured stem-loops.** PWM-only motif models miss ~4.2 bits of info; structure-aware motif models (PrismNet) recommended.
- **CNBP defines the effect-size bar for delta-te:** −33% TE on top G-rich CDS targets, CDS-specific (not 3'UTR), maps to G4 resolution. Delta-te should resolve effect sizes of this magnitude.
- **Isoform-resolved TE is mandatory.** APA + 3'UTR AS + alt-TSS generate distinct UTR/CDS triples with different TE per cell type. Gene-level TE is an averaging artifact.
- **3'UTR shortening activates oncogenes** in pan-cancer via miRNA escape (e.g., CCND1). 3'UTR biology is a first-class TE determinant.
- **AF3 is server-only, non-commercial, and fails RNA-ligand interfaces.** Not production-viable for delta-te. For research-grade 3D use RhoFold+ or DeepFoldRNA.

## Notices
- Section 04 deliberately empty — add when RNA modification papers arrive (Mulroney 2024 m1Ψ, Du 2021 m6A, Jiang 2021 m6A, Zhang 2025 modification systems all live in folder 04_mRNA_Metabolism_Delivery).
- Two mislabeled PDFs flagged during distillation: Yu/Qi/Ding 2022 (filename `AlphaFold_Angermueller_2015_Cell`) and Van Nostrand 2016 (filename `Stanton_2016_Nature`). Corpus-manifest correction pending.


## Per-paper drill-down

The `papers/` subdirectory contains the full raw markdown of every source PDF (extracted via `pymupdf4llm` with `pymupdf` fallback). Filename convention: `NN_Title_FirstAuthor_Year_Venue.md`. Use these when you need the original wording, exact methods, full ablation tables, or specific figure captions — the topic-sharded sections above synthesize ACROSS papers and lose per-paper fidelity. Read by name when a user asks about a single paper.

**Note on figures:** Figure CAPTIONS are preserved verbatim, but figure IMAGES (raster content) are NOT — pymupdf extracts text only. You can answer "what does the caption of Figure 2C say" but not "what colors are in panel D".

