---
type: bmad-distillate
sources:
  structure_prediction:
    - "Jumper et al 2021 — AlphaFold 2 (Nature, canonical protein structure prediction)"
    - "Shen et al 2024 — Accurate RNA 3D structure prediction (Nat Methods, RhoFold+)"
    - "Chen et al 2023 — RNA tertiary structure modeling (Bioinformatics, BRiQ+AIchemy_RNA2)"
    - "Bernard et al 2024 — Has AlphaFold3 reached success for RNAs? (Brief Bioinform, critical assessment)"
    - "Ouyang et al 2023 — Deep learning models shape future of [stem cells, NOT drug discovery] (Stem Cell Reports, misplaced in folder 09)"
  binding_and_drug_discovery:
    - "Jang & Shin 2026 — CoBRA: compound binding site prediction using RNA LMs (Brief Bioinform) [USER-PRIORITY PAPER]"
    - "Diaz-Holguin et al 2024 — AlphaFold-accelerated discovery of psychotropic agonists targeting TAAR1 (Sci Adv, prospective SBVS success)"
downstream_consumer: "ExpertCheminformatics — Mol — domain expert agent for structure-based drug discovery, RNA-ligand binding, and nucleic acid chemistry in the delta-te project"
created: "2026-04-24"
source_papers: 7
token_estimate: 18171
parts: 10
priority_paper: "Jang 2026 CoBRA — distilled per user request for delta-te off-target-pocket screening"
notes:
  - "Mol's knowledge/ was empty before this pass. All 10 sections are first-edition."
  - "Current corpus (folder 09) is structure-prediction-heavy; sections 07 (NA chemistry), 08 (LNP), 09 (synthesizability) are deliberately thin placeholders awaiting folder 04 additions (Mulroney m1Ψ, Wang 2025 RNA chemistry, Haar 2023 IVT, Zhang 2023 LinearDesign, Castillo-Hair 2024)."
  - "Filename correction flagged: `03_Deep_learning_models_will_shape_the_future_of_Ouyang_2023_Cell.pdf` is actually Stem Cell Reports about stem cells, NOT Cell about drug discovery. Should be relocated to folder 08 (ML Multimodal Integration) or 10 (Neuro) in a future audit."
---

## Orientation
- Topic-sharded knowledge distillate for ExpertCheminformatics (Mol) supporting delta-te: nucleotide-level TE embedding + generative sequence design
- Built from 7 source papers (folder `09_ML_ProteinStructure_Cheminf/`) via 2 compressor groups + 10 section mergers
- Heavy coverage of structure prediction + binding-site prediction; thin on pure nucleic acid chemistry (needs folder 04 additions)
- Priority paper: **CoBRA (Jang 2026)** — distilled in detail per user request

## Section Manifest (10 parts)
- **01-structure-based-drug-discovery-paradigm.md** — classical vs AI-augmented SBDD, ~10-14% druggable genome, GPCRs 34% of FDA drugs, TAAR1 case recipe.
- **02-protein-structure-prediction-methods.md** — AlphaFold 2 (CASP14 0.96 Å median), pLDDT/pTM interpretation, AF3 server-only limitation, RoseTTAFoldNA/RFAA open alternative, practical DD pLDDT>90 gate.
- **03-rna-structure-prediction-methods.md** — RhoFold+ beats AF3 on CASP15 single-chain (7.74 Å vs 10.02 Å avg); AF3 wins on ribosomal-heavy via training memorization; BRiQ+AIchemy_RNA2 is human-ceiling but not production; RNA3DB + RNANet as training/eval standards.
- **04-compound-binding-site-prediction.md** — **CoBRA** priority section: sequence-only, frozen RNA LM + 5-layer MLP (1024-256-128-64-2), MCC 0.657 internal, +22% MCC / +45% sensitivity vs ZeSTa/RNABind/MVRBind on RB9/JL10/TL12, 111 ms/seq. github.com/kucm-lsbi/CoBRA.
- **05-alphafold-in-ligand-discovery.md** — TAAR1 prospective 60% hit rate (AF) vs 22% (homology), Compound 65 pEC50 9.4, retrospective AF-for-SBVS debate (Karelina/Zhang/DiazRovira/Scardino), ensemble + enrichment-guided selection recipe.
- **06-benchmarks-and-critical-assessments.md** — CASP14/15/16, DUD-E, LIT-PCBA, RNA3DB (0, Long), HARIBOSS, TR60, RB9/JL10/TL12/TE18, RNABind; AF3 long-RNA success is 57/58 rRNA (memorization), INF-NWC often 0.
- **07-nucleic-acid-chemistry.md** — THIN PLACEHOLDER. Leontis-Westhof 200+ base pairs, ensemble thermodynamics, Mg²⁺ diffuse binding. Queued additions: m6A, m1Ψ, Mulroney frameshift, LNP.
- **08-mrna-lnp-delivery.md** — THIN PLACEHOLDER. No LNP/delivery content in current corpus. Queued: Wang 2025, Haar 2023, Zhang 2023 LinearDesign, Castillo-Hair 2024.
- **09-synthesizability-constraints.md** — THIN PLACEHOLDER. Modified bases OOD for all current predictors. Queued: SPS limits, GC windows, repeat avoidance, IVT structure, CAI vs naturalness.
- **10-delta-te-implications.md** — Mol's recommendations: RhoFold+ as default open RNA predictor; CoBRA as off-target-pocket screener on generated UTRs; TAAR1-style AF2→DOCK3.7 workflow for protein-target modules; AF3 blocked for commercial use; conformal calibration for synthetic-RNA uncertainty.

## Cross-Cutting Items
- **Structural coverage is protein-skewed.** ~216k protein vs ~7.7k RNA PDB entries. This drives both the need for DL RNA structure prediction and the caution about training-set leakage.
- **AF3 is not commercially deployable.** Server-only, non-commercial weights, rate-limited, no training recipe. For any production pipeline use RhoFold+ (RNA) or AF2 + RFAA (protein/multimodal).
- **AF-for-SBVS works prospectively on orphan targets** (60% hit rate on TAAR1) even when retrospective benchmarks say it shouldn't — ensemble + enrichment-guided model selection + docking with DOCK3.7 is the recipe that works.
- **CoBRA's key insight: sequence-only beats structure-aware RNA-binding-site predictors** because RNA LM embeddings implicitly encode 3D structural context (correlate with Laplacian-norm concavity r=-0.171 p=2.8e-5). Production-grade fast screener for delta-te.
- **Structure-based homology splits matter.** Older benchmarks inflate accuracy via homology leakage (RNA3DB vs RNA-Puzzles comparisons); trust blind-family splits.

## Notices
- **CoBRA summary for immediate use:** Jang & Shin 2026 Brief Bioinform. Lightweight sequence-only RNA-ligand binding-site predictor. Frozen pre-trained RNA LM (best: ERNIE-RNA or RiNALMo) + 5-layer MLP on residue embeddings → per-nucleotide binary ligand-contact classification (<4 Å cutoff). Trained on HARIBOSS+TR60, evaluated against ZeSTa / RNABind / MVRBind on RB9/JL10/TL12/TE18. Code at github.com/kucm-lsbi/CoBRA. Fast enough (~111 ms/seq embedding) to plug into delta-te as an off-target-pocket screen on every generated sequence. Caveat: not trained on synthetic/designed RNAs and provides no calibrated uncertainty — delta-te must layer its own OOD detection.
- **Ouyang 2023** is mislabeled in folder 09 (it's Stem Cell Reports on stem cells + DL, not drug discovery). Flag for relocation to 10_Neuro_Reviews_CrossDomain or a stem-cell folder.


## Per-paper drill-down

The `papers/` subdirectory contains the full raw markdown of every source PDF (extracted via `pymupdf4llm` with `pymupdf` fallback). Filename convention: `NN_Title_FirstAuthor_Year_Venue.md`. Use these when you need the original wording, exact methods, full ablation tables, or specific figure captions — the topic-sharded sections above synthesize ACROSS papers and lose per-paper fidelity. Read by name when a user asks about a single paper.

**Note on figures:** Figure CAPTIONS are preserved verbatim, but figure IMAGES (raster content) are NOT — pymupdf extracts text only. You can answer "what does the caption of Figure 2C say" but not "what colors are in panel D".

