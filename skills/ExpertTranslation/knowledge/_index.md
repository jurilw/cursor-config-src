---
type: bmad-distillate
sources:
  original_batch_2026_04_08:
    - "Hershey, Sonenberg, Mathews 2019 — Principles of Translational Control (CSH Perspect Biol)"
    - "Menon, Rackham, Chothani 2026 — Translation signature / smORF detection chapter (Methods Mol Biol 2992)"
    - "Hinnebisch/Sonenberg — 5'UTR regulation review"
    - "Dever, Ivanov, Hinnebusch 2023 — uORFs and start codon selection (Genes & Dev)"
    - "Zheng, Persyn, Wang et al 2025 — RiboNN (Nat Biotechnol)"
    - "Chothani et al 2019 — deltaTE protocol (Curr Protoc Mol Biol)"
  topup_batch_2026_04_24:
    5utr_cis_elements:
      - "Leppek, Das, Barna 2018 — Functional 5'UTR structures (Nat Rev Mol Cell Biol)"
      - "Cao et al 2021 — High-throughput 5'UTR engineering (Nat Commun)"
      - "Kozak 1987 — Analysis of 5'-noncoding from 699 vertebrate mRNAs (NAR)"
      - "Dvir et al 2013 — Rules by which 5'UTR affects protein expression (PNAS)"
      - "Wu et al 2019 — High-throughput 5'UTR screen (Nat Commun, aka SPECS)"
      - "Petersen et al 2018 — Modular 5'UTR hexamers (NAR)"
      - "Wieder et al 2024 — 5'UTRs of dosage-sensitive genes (Genome Biol)"
      - "Lin et al 2022 — RNA structure in translation (BMC Bioinform)"
      - "Höllerer et al 2023 — Ultradeep translational sequence space, E. coli (NAR)"
    riboseq_methods:
      - "Ingolia 2018 — Ribosome profiling global views (CSH Perspect Biol)"
      - "Tjeldnes et al 2021 — ORFik R toolkit (BMC Bioinform)"
      - "Wang et al 2024 — RPFdb v3.0 (NAR)"
      - "VanInsberghe et al 2021 — Single-cell Ribo-seq cell cycle (Nature)"
    ml_models:
      - "Shao et al 2024 — Riboformer (Nat Commun)"
      - "He et al 2024 — Translatomer DL for ribosome profiling (Science)"
      - "Ellison 2025 MRes — nuORF dysregulation in TCGA (PDF misattributed as Mahmood 2021)"
    elongation_codon:
      - "Gorochowski et al 2015 — tRNA × mRNA structure trade-offs (NAR)"
      - "Pelechano et al 2015 — Co-translational RNA decay (Cell)"
      - "Wu et al 2019 — Codon-dependent mRNA stability in humans (eLife)"
      - "Verma et al 2019 — Short translational ramp at codons 3-5 (Nat Commun)"
      - "Gerashchenko et al 2020 — Elongation rate across organisms (NAR)"
      - "Davyt et al 2023 — Disease-linked codon velocity mutations (RNA)"
    cell_state_disease:
      - "Robichaud 2018 — Translational control in cancer (CSH Perspect Biol)"
      - "Tahmasebi et al 2019 — Translational control in stem cells (Front Genet)"
      - "Wiebe et al 2023 — Cell-type-specific translational control (Mol Brain)"
      - "Harnett et al 2022 — Critical period of translational control in neocortex (Nature)"
      - "Amiri et al 2025 — eIF4F dysregulation (RNA)"
      - "Amiri et al 2025 — Translational control of regeneration (Curr Opin Genet Dev)"
      - "Chothani et al 2019 — Translational control of fibrosis in human heart (Circulation)"
    smorf_detection:
      - "Chothani et al 2025 — Expanded ncORF catalog (Science)"
      - "Chothani et al 2023 — Discovering microproteins (RNA Biology)"
      - "Deutsch et al 2024 — Peptide evidence for ncORFs (Cell)"
      - "Chothani et al 2022 — High-resolution map of human translation (Mol Cell)"
      - "Gim et al 2025 — Cell-type temporal scRNA-seq matrisome (Nat Commun, adjacent methodology)"
    initiation_qc:
      - "Strunk et al 2012 — Translation-like QC cycle for 40S (Cell)"
      - "Shoemaker & Green 2012 — Translation drives mRNA QC: NMD/NGD/NSD (Nat Struct Mol Biol, file misnamed CytometryPart)"
      - "Ho et al 2020 — RBP network controls translation (Nat Commun)"
      - "Parker 2022 — Phase separation and translation (Front Genet)"
downstream_consumer: "ExpertTranslation — Polly — domain expert agent for translational regulation and the delta-te project"
created: "2026-04-08"
last_updated: "2026-04-24"
token_estimate: 53650
parts: 11
---

## Orientation
- Topic-sharded knowledge distillate for ExpertTranslation (Polly) supporting delta-te: nucleotide-level embedding predicting context-dependent TE of human transcripts with generative sequence design
- **v1 (2026-04-08)** — built from 6 foundational reviews/methods; ~17K tokens
- **v2 (2026-04-24, this index)** — top-up merged 37 additional source papers from the reorganized corpus (folders `01_Translation_Ribosome_Biology/` and `02_RibosomeProfiling_Methods_Applied/`); final ~54K tokens
- Granularity: one distillate per topic within ExpertTranslation (NOT per paper); all 11 sections updated with preserved-existing + new-content merge

## Section Manifest (11 parts)
- **01-initiation-mechanism.md** — scanning, PIC/43S/48S/80S, eIFs, start-codon commitment, recycling, **40S biogenesis QC cycle, hypoxic initiation (eIF4F^H), DAP5/eIF3d non-canonical**, TCP-seq/RCP-seq methods
- **02-5utr-cis-elements.md** — Kozak, TISU, 5'TOP, structure/ΔG, IRES, G-quadruplexes, m6A, length, **pseudoknots, Dvir/Cao/Petersen MPRA quantitative rules, Wieder dosage-sensitive statistics, Höllerer E. coli variance decomposition**
- **03-uorfs-and-reinitiation.md** — prevalence, class I/II, length/distance rules, RPEs, recycling factors, **Wieder biotype taxonomy, Chothani homodirectional uORF–mORF TE, Deutsch peptide-level validation**
- **04-isr-and-eif2alpha-axis.md** — eIF2α-Ser51, HRI/PKR/PERK/GCN2, ATF4/ATF5 delayed REI, GADD34/CHOP, metabolite-sensing, **ISRIB vs Sephin1/Raphin1 bidirectional pharmacology, stem-cell p-eIF2α heterogeneity**
- **05-mtor-4ebp-5top.md** — mTORC1, 4E-BPs, LARP1, 5'TOPs, cap-dep selectivity, **cancer 4E-BP paradox, developmental 4E-BP1 decline, axolotl mTOR regeneration divergence**
- **06-elongation-termination-recycling.md** — eEFs, codon decoding, eRFs, ABCE1, **organ-specific in-vivo elongation rates, tRNA × structure trade-off, Wu codon-stability framework, codon 3-5 abortive ramp, NMD/NGD/NSD surveillance, disease codon-velocity mutations**
- **07-translation-signature-smorf-detection.md** — PIF/Uniformity/Drop-off, body-map, ORF callers, thresholds, **Chothani2025 v45 TransCODE expansion, Deutsch tier framework + HLA-I evidence, cross-catalog reproducibility**
- **08-riboseq-methodology-and-datasets.md** — Ribo-seq, P-site, RPF, QC, **Ingolia protocol, ORFik full pipeline, RPFdb v3.0 (5018 Ribo-seq), scRibo-seq, body-map assembly, downsampling requirements**
- **09-ml-modeling-te-ribonn.md** — RiboNN architecture, data, features, metrics, ablations, **Riboformer, Translatomer, Optimus 5'UTR, FramePool, Cao NeoUTR, Dvir baseline, Lin structure model, Höllerer prokaryote rTR; cross-study feature-design and training-stratification for delta-te**
- **10-open-questions-delta-te-implications.md** — gaps, conflicts, delta-te design implications, **trans-factor / condition conditioning, RBP / condensate context, Translatomer PCC 0.78 ceiling benchmark, same-sequence-different-TE empirical contrasts**
- **11-deltate-methodology.md** — deltaTE protocol, DESeq2 interaction, Riborex/Xtail/anota2seq, **ORFik 4-class simplification, RPFdb ratio vs ΔTE, Riboformer/Translatomer supervision-signal mismatch for delta-te**

## Cross-Cutting Items (apply across sections)
- TE is cell-type- and context-dependent; same mRNA responds differently to global perturbation based on 5'UTR features and factor dependence
- Initiation is rate-limiting in eukaryotes (~1 init / 5 s on strong mRNAs); ~5 aa/s elongation; ~5-codon minimum spacing limits start-site throughput
- Most translational control acts at initiation via tunable noncovalent interactions; phosphorylation is the dominant PTM mode
- Two global axes dominate bulk initiation: (1) eIF2α-P / TC availability (ISR) and (2) mTOR/4E-BP / eIF4F availability; both have mRNA-selective readouts
- Ribosome profiling (Ingolia 2009) + matched RNA-seq is the standard empirical readout; TE = ribo-seq / RNA-seq normalized (compositional or log-ratio)
- mRNA-intrinsic determinants span full transcript: 5' cap, 5'UTR length/structure/motifs, uORFs, Kozak, start codon, CDS codon composition and N-terminal region, 3'UTR elements, poly(A), internal modifications (m6A), secondary structure
- CDS dominates TE variance (RiboNN length-weighted contribution: 5'UTR 22%, CDS 73%, 3'UTR 5%); per-nucleotide info density inverts this (5'UTR 67%, CDS 31%, 3'UTR 2%) — 5'UTR is information-dense, CDS is large
- Conservation between human and mouse is high: RiboNN codon-influence r=0.95; cross-species transfer nearly as good as within-species
- Stop codons UAA, UGA, UAG; ribosome = 40S + 60S, 4 rRNAs, >80 ribosomal proteins

## Notices and Mislabeled Files (flag for manifest correction)
- `01/Translation_affects_mRNA_stability_codon-dep_Wu_2019_eLife.pdf` — was filename `Abstract_Herzog_Unknown_Cell.pdf`; this is Wu/Bazzini 2019 eLife (codon stability). Rename resolved during audit.
- `01/Analysis_of_5-noncoding_seqs_699_vertebrate_mRNAs_Kozak_1987_NAR.pdf` — OCR-embedded scan; `pymupdf4llm` returns empty markdown; plain `pymupdf` text extraction works (72K chars). Any re-distillation needs custom extractor.
- `02/23_..._CytometryPart_2012.pdf` — filename is wrong journal; actual paper is Shoemaker & Green 2012 NSMB "Translation drives mRNA quality control"
- `02/01_..._Mahmood_2021_Algorithms.pdf` — content is Ellison 2025 MRes dissertation (Rackham lab) on nuORF dysregulation in TCGA, NOT the Mahmood paper
- `02/Gim_2025_NatComm.pdf` — matrisome scRNA-seq meta-analysis with NO Ribo-seq content; misplaced in 02, consider moving to a general scRNA-seq / CompBio folder
- `11/Rissom_2024_BriefBioinform.pdf` (formerly `01/07_Advance_Access_Day_Coley_Unknown_Science.pdf`) — "Decoding Protein Language Models"; moved to 11 during audit


## Per-paper drill-down

The `papers/` subdirectory contains the full raw markdown of every source PDF (extracted via `pymupdf4llm` with `pymupdf` fallback). Filename convention: `NN_Title_FirstAuthor_Year_Venue.md`. Use these when you need the original wording, exact methods, full ablation tables, or specific figure captions — the topic-sharded sections above synthesize ACROSS papers and lose per-paper fidelity. Read by name when a user asks about a single paper.

**Note on figures:** Figure CAPTIONS are preserved verbatim, but figure IMAGES (raster content) are NOT — pymupdf extracts text only. You can answer "what does the caption of Figure 2C say" but not "what colors are in panel D".

