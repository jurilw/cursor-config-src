---
type: bmad-distillate
sources:
  dna_foundation_models:
    - "Ji et al 2021 — DNABERT (Bioinformatics)"
    - "Dalla-Torre et al 2024 — Nucleotide Transformer v1/v2 (Nat Methods, InstaDeep)"
    - "Nguyen et al 2023 — HyenaDNA (arXiv)"
    - "Chen et al 2023 — genomicBERT (Nature)"
    - "Brixi et al 2025 — Evo 2 (bioRxiv, Arc Institute, StripedHyena)"
    - "Avsec et al 2025 — AlphaGenome (bioRxiv, DeepMind)"
  dna_tokenization:
    - "Medvedev et al 2025 — BioToken / BioFM (bioRxiv)"
    - "Eapen et al 2025 — Genomic Tokenizer (RNA)"
    - "Bai et al 2024 — Adaptive DNA Tokenization / MxDNA (NeurIPS)"
    - "Vecchio et al 2025 — PatchDNA (bioRxiv)"
    - "Morales-Pastor / Shang et al 2024 — Character-level RNA Tokenization (arXiv)"
  rna_foundation_models:
    - "Chen et al 2022 — RNA-FM (interpretable RNA FM from unannotated data)"
    - "Zou et al 2024 — AIDO.RNA (GenBio AI, large-scale ncRNA FM, discrete diffusion)"
    - "Penić et al 2025 — RiNALMo (Nat Commun, 650M, general-purpose RNA LM)"
    - "Yin et al 2024 — ERNIE-RNA (base-pair attention prior)"
    - "Wang et al 2024 — Multi-purpose RNA LM / RNAErnie (Nat Mach Intell)"
    - "Tahmid et al 2024 — BiRNA-BERT (dual NUC + BPE tokenization, ALiBi)"
  mrna_rna_lms:
    - "Yazdani-Jahromi/Liu et al 2023 — HELM (codon-hierarchical cross-entropy)"
    - "Wood et al 2025 — Helix-mRNA (hybrid Mamba-2 + attention, 12,288 nt context)"
    - "Xiong et al 2025 — mRNABERT (Nat Commun, ALiBi, TE SOTA Spearman 0.814)"
    - "Shi et al 2025 — mRNABench (Science, curated benchmark for mature mRNA)"
  generative_design:
    - "Zhang et al 2025 — Deep generative models design mRNA sequences (Science, NTv3 MDLM + CFG)"
    - "Xiao et al 2024 — RNA-GPT (multimodal generative system for RNA chat)"
    - "Zhang et al 2024 — RNAGenesis (generalist FM, continuous latents + AR decoder)"
    - "Boshar et al 2025 — Genomic prediction and design require models that understand (Cell)"
  structure_modification:
    - "Yang/Chen/Li 2025 — Bridging Sequence-Structure Alignment / OmniGenome (Science)"
    - "Wang et al 2024 — MRM-BERT (RNA modification predictor, RNA Biol)"
    - "Yang et al 2024 — 3UTRBERT / 3'UTR regulation DL (Adv Sci)"
downstream_consumer: "ExpertGenomicFM — Evo — domain expert agent for nucleotide/genomic foundation models and the delta-te project"
created: "2026-04-24"
source_papers: 28
token_estimate: 28000
parts: 10
---

## Orientation
- Topic-sharded knowledge distillate for ExpertGenomicFM (Evo) supporting delta-te: nucleotide-level embedding predicting context-dependent TE of human transcripts with generative sequence design
- Built in a single pass (no v1/v2 versions) from 28 source papers across folders `05_ML_DNA_Genome_Foundation/` (10) and `06_ML_RNA_Sequence_Representation/` (18); 6 compressor groups → 10 section mergers
- Granularity: one distillate per topic within Evo (NOT per paper)
- All 10 sections synthesized from scratch — no pre-existing Evo knowledge to preserve

## Section Manifest (10 parts)
- **01-tokenization-and-representation.md** — single-nt, k-mer (overlap/non-overlap), codon, BPE, character-level with GBST/PatchDNA, biologically-informed (BioToken), model-learned (MxDNA). Key finding: single-nt is the strongest rule-based scheme for per-nt tasks (Bai2024).
- **02-architectures.md** — Transformer (RoPE/ALiBi/FlashAttn-2), Mamba/Hyena SSMs, StripedHyena multi-hybrid (Evo 2), U-Net hybrids (AlphaGenome), ERNIE-RNA base-pair attention prior.
- **03-pretraining-objectives.md** — MLM (standard/span/contiguous), AR with reweighted CE, MDLM/discrete diffusion (gap in current corpus), HELM HXE codon hierarchy, joint MLM+CL, auxiliary Seq2Str/Str2Seq (OmniGenome). Orthrus-10M MLM+CL matches Evo 2 7B on 6/10 mRNA tasks (Shi2025).
- **04-dna-foundation-models.md** — DNABERT, Nucleotide Transformer, HyenaDNA, genomicBERT, Evo 2, AlphaGenome. HyenaDNA 1.6M beats NT 2.5B on 12/18 tasks.
- **05-rna-foundation-models.md** — RNA-FM, RiNALMo, AIDO.RNA, RNAErnie, ERNIE-RNA, HELM, Helix-mRNA, mRNABERT, BiRNA-BERT, OmniGenome, 3UTRBERT. Top TE rankers: AIDO.RNA (r²=0.71) > RiNALMo (0.69) > UTR-LM (0.64) > RNA-FM (0.59). mRNABERT Spearman 0.814 on human ribo-seq.
- **06-task-heads-and-finetuning.md** — linear probe, frozen+CNN head, full FT, PEFT (LoRA/IA3), zero-shot likelihood. IA3 matches full FT on chromatin/splicing (Dalla-Torre). Intermediate layers beat final.
- **07-scaling-and-ablations.md** — Morales-Pastor D_opt ∝ C^0.77, 400M plateau refuted by RiNALMo/AIDO.RNA, data-quality > quantity (42M curated beats 886M noisy), NT-v2 50M matches NT-v1 2.5B via modern stack.
- **08-benchmarks-and-evaluation.md** — NT-18, Genomic Benchmarks, GUE, mRNABench, RGB, PGB, EternaV2, MRL Sample2019. All 18 FMs fail mRNABench compositional-generalization test (Kozak×uAUG holdout).
- **09-generative-sequence-design.md** — AR (Evo 2), MDLM/discrete diffusion (NTv3, AIDO.RNA, OmniGenome), continuous latent + AR decoder (RNAGenesis), beam+oracle, CFG, latent gradient guidance. GEMORNA AA-preservation via Seq2Seq.
- **10-delta-te-implications.md** — concrete recommendations for delta-te's tokenization, architecture, objective, corpus, fine-tuning, benchmarking, generation, uncertainty, validation hierarchy.

## Cross-Cutting Items
- **Tokenization constrains output resolution.** Delta-te needs per-nt output → single-nt or character-level + model-learned patching. k-mer and BPE models degrade per-nt signal via pooling.
- **Context-length hierarchy (max native ctx):** SSM/Hyena (1M) > ALiBi Transformers (2-3× train length) > RoPE+FlashAttn (12-16 kb) > vanilla BERT (≤1024). For a full human mRNA (~13 kb), only Evo 2, HyenaDNA, Helix-mRNA (12,288), and mRNABERT (ALiBi-extrapolated 3,066) fit natively.
- **Data quality beats quantity.** RiNALMo 36M curated > AIDO.RNA 886M noisy on SS and TE. Curate > scale for domain corpora.
- **Intermediate layers outperform final.** Standard across NT, Evo 2 — probe all layers, don't just take the last.
- **Frozen linear probe and full fine-tuning can invert rankings.** mRNABench frozen-probe ranks disagree with individual-paper fine-tune ranks (Helix-mRNA mid-pack probed, SOTA fine-tuned). Always report both.
- **Compositional generalization is an open failure mode.** All 18 mRNABench-tested FMs fail the Kozak×uAUG holdout. This is a red flag for generative design reliability — current FMs don't mechanistically generalize.
- **Naturalness beats CAI for m1Ψ mRNA expression** (GEMORNA); codon-optimization literature predates modified-base-aware design.
- **ncRNA-only pretraining transfers to mRNA TE prediction** (RiNALMo, AIDO.RNA). Pretraining domain is not destiny.
- **Validation hierarchy for generated sequences:** in-silico → luciferase/MPRA → polysome profiling → Ribo-seq → quantitative MS. None of the reviewed generative papers run Ribo-seq — delta-te gap to fill.

## Notices
- Paper `06/01_A_Large-Scale_Foundation_Model_for_RNA_Functi_Zou_2024_Nature.pdf` is actually **AIDO.RNA (Zou 2024, GenBio AI)**, not the original RNA-FM. The original RNA-FM is Chen 2022 (file 06/09). Corrected in section 05.
- `05_03_Deciphering_3'UTR_Yang_2024_AdvSci.md` is 3UTRBERT, a regression/regulation model — treated as an RNA FM in section 05 for consistency.
- No existing Evo knowledge was preserved (knowledge/ was empty before this distillation). All 10 files are first-edition.


## Per-paper drill-down

The `papers/` subdirectory contains the full raw markdown of every source PDF (extracted via `pymupdf4llm` with `pymupdf` fallback). Filename convention: `NN_Title_FirstAuthor_Year_Venue.md`. Use these when you need the original wording, exact methods, full ablation tables, or specific figure captions — the topic-sharded sections above synthesize ACROSS papers and lose per-paper fidelity. Read by name when a user asks about a single paper.

**Note on figures:** Figure CAPTIONS are preserved verbatim, but figure IMAGES (raster content) are NOT — pymupdf extracts text only. You can answer "what does the caption of Figure 2C say" but not "what colors are in panel D".

