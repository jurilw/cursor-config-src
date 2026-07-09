# 07 — Cross-modal bridges: translatomics × proteogenomics × scRNA

## Executive summary

Single-modality omics has hard ceilings. Tryptic bottom-up MS, the workhorse of bulk proteomics, can only *see* a peptide if it survives extraction, digestion, ionisation, and a half-life longer than seconds — so it captures **~0.9 %** of GENCODE Ribo-seq ncORFs robustly, while HLA-I immunopeptidomics captures **24.6 %** of the same catalog (1,785 / 7,264) — a 27-fold gap explained entirely by the antigen-presentation route bypassing the bottlenecks that filter bulk-MS sample preparation [Deutsch 2024]. The same gap exists at the cell-state level: scRNA-seq tells you the transcriptome of every individual cell, but until [VanInsberghe 2021] there was no way to measure *translation* in those cells, so a 5,000-cell tumour map with cell-cycle resolution could be paired with a 50-mg tissue Ribo-seq sample at best. Cross-modal validation is therefore not optional — it is the only operation that rescues claims a single modality cannot make alone: ncORF protein-coding annotation requires Ribo-seq × tryptic-MS × HLA-MS triangulation [Deutsch 2024]; matrisome × NDD overlap requires bulk + sc + literature joins [Gim 2025]; cell-type-resolved TE conditioning for delta-te requires sc-Ribo or bulk Ribo-seq + deconvolution joined back onto a scRNA atlas. Omi's standing view is that the next generation of MFMs (scGPT, scLDM, Geneformer-derivatives) will be judged not on within-modality accuracy but on whether they can fill in the missing modality for a clinical sample that arrived with only one — and the substrate for that judgement is paired data ingestion now [Cui 2025; Bunne 2023; Palla 2025]. This section catalogues the bridges modality-by-modality, preserving the numbers that make each operationally trustable.

---

## 7.1 Proteogenomics: Ribo-seq × tryptic-MS × HLA-MS triangulation [Deutsch 2024]

[Deutsch 2024] is the textbook example of cross-modal validation of translation: a community-scale effort to decide, for the 7,264 ncORFs in the GENCODE Ribo-seq catalog (Mudge 2022), which can be promoted to canonical protein-coding annotation. The answer requires evidence from three independent modalities (Ribo-seq footprints, tryptic MS/MS, HLA immunopeptidomics MS/MS), each with its own biases, and a tier system that demands they agree.

### The central numbers

- **7,264 GENCODE Ribo-seq ncORFs** (Mudge 2022 catalog) — the input set.
- **413 datasets** ingested into PeptideAtlas builds.
- **95,520 MS runs.**
- **3.8 billion MS/MS spectra** searched.
- **Non-HLA (tryptic) build:** 484 peptides pass the build's FDR mapping to **183 / 7,264 ncORFs (~2.5 %)**; **37 ncORFs** satisfy HUPO-HPP criteria (two non-nested peptides ≥9 aa, ≥18-aa coverage); after manual spectral inspection only **~0.9 %** of ncORFs are robust. By comparison, **83.0 % (16,888 / 20,359) of canonical proteins** clear HUPO-HPP — bottom-up MS works fine for canonical proteomes; it is the small-protein / short-half-life regime where it fails.
- **HLA build:** 3,116 peptides map to **1,785 / 7,264 ncORFs (24.6 %)**. **94.3 % (2,937 / 3,116)** are HLA-I; almost none HLA-II — a striking contrast with canonical proteins, where HLA-II detection is common.
- **366 ncORFs have >50 % amino-acid coverage by HLA peptides.**
- **Aggregate yield: 1,715 ncORFs** are manually-inspected and pass with ≥1 validated peptide (tryptic or HLA); **3,035 peptides total**.
- **FDR thresholds** at the build level: non-HLA build PSM/peptide-level FDR **0.0009 %** / **0.0041 %** — tight by community standards, but Deutsch 2024 still requires manual spectral inspection on top because automated tier assignment over-counts.

### The Tier system (verbatim definitions)

The tier system encodes which combinations of modalities are sufficient for what level of confidence:

- **Tier 1A**: Two non-nested peptides in tryptic MS proteome data (± HLA data), *with* Ribo-seq data.
- **Tier 1B**: Two non-nested peptides in HLA immunopeptidomics data with Ribo-seq.
- **Tier 2A**: One peptide in tryptic MS (± HLA), with Ribo-seq.
- **Tier 2B**: One peptide in HLA-only, with Ribo-seq.
- **Tier 3**: Any HLA and/or tryptic LC-MS/MS evidence *without* Ribo-seq.
- **Tier 4**: Ribo-seq evidence without proteomic evidence.
- **Tier 5**: *In silico* prediction of an ORF on an expressed transcript without any Ribo-seq or proteomic evidence.

Provisional Tier (from automated MS evidence) is downgraded by **manual** inspection of spectra (USI viewer at proteomecentral.proteomexchange.org/usi/) and Ribo-seq (GWIPS-viz). Of 42 ncORFs with provisionally two tryptic peptides, manual inspection promotes only **30**; of 141 single-peptide candidates, only **36** survive. The manual-inspection step is irreducible: automation provides candidates, humans provide annotation-grade ground truth.

### Manual spectral validation (verbatim quality categories)

Spectra are sorted into:

- **"excellent"** — highly compelling evidence; near-complete b/y ion coverage; no unannotated peaks beyond the last matching ion; gaps explained (e.g. Pro effects); b2+a2 diketopiperazine in HCD; minimal PTMs; for long peptides, no large ion gaps; for tryptic, y N-terminal to Pro should be intense.
- **"good"** — likely correct but insufficient quality/coverage.
- **"false positive"** / **"close but false positive"** (true ID near-but-not-equal to listed sequence).
- **"low information"** — compatible ions but coverage too low.

### Ribo-seq validation (verbatim categories)

Using GWIPS-viz, examined separately for **Elongating Ribosomes** (A-site, Global Aggregate, Full) and **Initiating Ribosomes** (P-site, Global Aggregate, Full). A ncORF is Ribo-seq-verified if *either* track is Sufficient or Excellent:

- **Excellent**: ≥4 sequential, clearly identified, *in-frame* Ribo-seq peaks within the first 100 nt of the ncORF.
- **Sufficient**: ≥3 sequential in-frame peaks within first 100 nt.
- **Insufficient**: not clearly sequential in-frame reads.

Of 691 ncORFs with ≥2 HLA peptides: **88.7 % (613 / 691)** passed Ribo-seq inspection. Split: high-confidence (multi-study) group **96.1 % (419 / 436)**; low-confidence (single-study) **76.1 % (194 / 255)**. Two derived metrics — **PIF** (percentage in-frame footprints) and uniformity of ribosome coverage — are also computed per ncORF and inform the Ribo-seq verdict.

### Tier outcomes (verbatim from Results)

- 37 ncORFs are *provisionally* Tier 1A → spectra-quality drops to **20** → gene-model + Ribo-seq inspection drops to **15 high-quality Tier-1A candidates** (others rescued as alternative isoforms / pseudogenic / reference-genome artefacts).
- **GENCODE has already promoted 3 of the 15 Tier 1 ncORFs to canonical protein-coding genes**, e.g. **c11riboseqorf4** — a 171-aa upstream-overlapping ORF (uoORF) of *PIDD1*, now annotated as **ENSG00000293685**. Evidence: 8 "excellent" MS peptides across 94 experiments, found in non-malignant *and* cancer samples (i.e. physiological), with a clear Ribo-seq initiation peak supported by translation-inhibitor enrichment.
- **21 Tier 2A** candidates have one excellent tryptic peptide + Ribo-seq + multiple HLA peptides (up to 14 per ORF) — "elevated for critical examination" but held back from immediate canonical annotation.

### Determinants of ncORF detectability (Fig 4 verbatim)

The cross-modal data exposes *why* certain ncORFs are visible at all:

- **Size.** Only **2 / 36 (5.6 %)** of *known* GENCODE proteins <50 aa meet HUPO-HPP verification benchmarks — tryptic MS is biased against small proteins regardless of veracity. Median ncORF size = ~30–40 codons (Mudge 2022). **28.3 % (2,059 / 7,264)** of ncORFs are <25 aa. This is the dominant single-modality-blindness effect.
- **HLA-I length effect.** 16–30-aa ncORFs show **29.3 % reduction** in HLA-I detection probability vs >30-aa ncORFs (28.1 % → 19.9 %).
- **ncORF biotype.** uoORFs (upstream-overlapping) and intORFs are *enriched* (p = 7.4 × 10⁻⁹ and p = 6.3 × 10⁻⁷); dORFs and lncRNA ORFs *depleted* (p = 3.2 × 10⁻⁶, p = 1.2 × 10⁻⁹). Bonferroni-corrected binomial.
- **Isoelectric point (IEP).** *Increased* IEP in detected ncORFs but *decreased* in detected canonical proteins (opposite directions — possible HLA-presentation-specific effect for ncORFs).
- **Hydrophobicity (Kyte-Doolittle).** No significant difference detected vs undetected ncORFs in this set (contrasts with Chong 2022, Ouspenskaia 2022).
- **C-terminal hydrophobicity.** Varies by ncORF biotype but does *not* predict HLA-I detection.
- **Expression.** Detected-ncORF genes have higher mean GTEx FPKM (14.3 vs 10.7; **p = 2.2 × 10⁻²³**, two-sided Wilcoxon).
- **Positional bias of HLA peptides.** Strong enrichment near *both* termini. N-terminal peptides starting at residue 2 (after iMet cleavage) are **4.6×** more abundant than those starting at residue 1 (p = 2.4 × 10⁻⁴⁶, Fisher). C-terminal enrichment **20.3× for ncORFs** vs **7.2× for canonical proteins** (p = 9.8 × 10⁻⁹).
- **Evolutionary age.** Conserved ncORFs <50 codons (n = 406) match canonical proteins of equivalent size in HLA-I detection rate (**37.9 % vs 37.9 %**). Young primate-specific ncORFs (n = 4,798) detect at **21.5 %**, significantly lower (Fisher p = 7.6 × 10⁻¹³). Length-matched subset of 406 young ncORFs still detect at only **22.6 %** (p = 3.0 × 10⁻⁶) — age effect is independent of length.
- **Tissue.** Spinal cord (+0.8 %, p = 1.9 × 10⁻³) and uterus (+3.1 %, p = 0.029) show modest ncORF-peptide enrichment vs mean; stomach −0.6 % depletion — not explained by RNA-level differences.

### HLA-I binding prediction (verbatim)

The HLA build is partially self-validating because we can check whether identified peptides are actually predicted binders:

- **NetMHCpan 4.1** used for 2,711 / 3,116 ncORF peptides (length 8–12 aa, known HLA type).
- **4,308 / 4,870 (88.5 %)** annotated HLA-I MS-runs have >70 % of detected peptides predicted as binders (rank <2 %).
- ncORF-derived peptides bind to annotated HLA alleles at comparable rates to canonical peptides.
- **94.8 % concordance** between binding prediction and detected ncORF peptide assignments to inferred-best HLA allele across ORF biotypes, independent of cancer/non-cancer source.

### Cancer vs non-cancer

- **3,818 cancer MS runs vs 5,958 non-cancer MS runs** in the HLA build — no significant differential ncORF detection rate.
- Cancer detections account for **2.36 / 3.53 billion (66.9 %)** of all non-HLA MS2 spectra in PeptideAtlas — a confound the Tier system has to actively guard against.
- 3 ncORFs (in *STK11*, *ZNF219*, *CIRBP*) have good tryptic-MS evidence but only in cancer / immortalised samples and are *not* found beyond primate order → GENCODE held back from canonical annotation.

### Bottom-up vs HLA: what the cross-modal mismatch *means*

The most general lesson of [Deutsch 2024] is mechanistic, not statistical:

- ncORFs >>> in HLA-I than tryptic MS (**24.6 % vs ~2.5 %**), and *vanishingly* in HLA-II.
- Proposed mechanism: ncORF-derived proteins are short-lived → **BAG6-mediated proteasomal degradation** (Kesner 2023, Chong 2022) → routed into HLA-I antigen-presentation pathway → not sampled by HLA-II endosomal processing → also rarely captured by tryptic MS, which is biased against short half-life / transmembrane proteins.
- This is the key cross-modal interpretive pattern: **a ncORF can be a true translation event with proteasome-only product, fully visible in HLA-I, fully invisible in tryptic MS**.

For delta-te, the operational consequence is that *any* translation-prediction model trained against tryptic-MS-derived protein abundance will systematically under-call short-half-life translation products. If the goal is to predict context-dependent TE for ncORFs, the cross-modal supervision signal has to include HLA immunopeptidomics — or accept a known false-negative bias of order **>20-fold**.

### Dual-frame translation

Two highlighted intORF/uoORF cases of *dual-frame* translation overlapping canonical CDS that the cross-modal evidence resolves:

- **c17norep146** — uoORF of *PSMC5* (P62195). Ribo-seq in correct frame *exceeds* the canonical CDS rate; 8 HLA-I peptides across 22 datasets covering 85 % of the reading frame.
- **c5norep142** — intORF inside *MATR3* (P43243). 8 distinct HLA peptides across 27 datasets / 270 MS runs. Conserved across nearly all 241 mammals (Zoonomia) but *no* protein-level constraint signal. Translation likely mediated by alternative splicing that removes the canonical-CDS start exon, exposing the intORF frame.

Both are "high evidence for translation, uncertain biology" — held back from protein-coding-gene annotation but flagged in the annotation ecosystem. This is the canonical use-case for tier systems: separate the **measurement** decision (does translation occur?) from the **annotation** decision (does the product have a biological role?).

### Box 1 — 7 open questions for the field [Deutsch 2024, verbatim positions]

1. Are HUPO-HPP guidelines (2 peptides ≥9 aa, ≥18-aa coverage) suitable for sub-25-aa ncORFs? 28.3 % of ncORFs in this study are <25 aa.
2. Should HLA immunopeptidomics count as evidence for protein-coding annotation?
3. Should peptides only seen in cancer / immortalised lines support annotation? 66.9 % of non-HLA MS2 spectra are from cancer.
4. Role of evolutionary inference when most ncORFs are evolutionarily young?
5. What alternative experimental supports (genetic perturbation, biological function) should be required?
6. How to annotate proteins for which function can be neither demonstrated nor inferred?
7. Should deep learning inform peptide / Ribo-seq annotation decisions?

These remain unresolved as of 2024 and are the immediate research frontier of cross-modal annotation.

---

## 7.2 Single-cell translatomics: sc-Ribo-seq and the cell-state-resolved TE gap [VanInsberghe 2021]

### The gap

> "Single-cell sequencing methods have enabled in-depth analysis of the diversity of cell types and cell states in a wide range of organisms. These tools focus predominantly on sequencing the genomes, epigenomes and transcriptomes of single cells. However, despite recent progress in detecting proteins by mass spectrometry with single-cell resolution (Budnik 2018 SCoPE-MS), it remains a major challenge to measure translation in individual cells." [VanInsberghe 2021, abstract]

> "scRibo-seq measures translation at the single-cell level, filling a crucial gap in existing capabilities for single-cell genomics." [VanInsberghe 2021]

This is the canonical statement of the cross-modal gap that delta-te aims to model: the transcriptome of every cell is measurable, but the ribosome occupancy *of those same cells* was not, so cell-state-conditioned TE had to be inferred from bulk averages aligned to single-cell compositional profiles. sc-Ribo-seq closes that gap.

### Protocol contour and what makes it work

- **Single-codon resolution** read footprints — the same precision that bulk Ribo-seq achieves, retained at the cell level.
- **Instantaneous snapshot** of translation (not cumulative, unlike editing-based readouts).
- **No transgene required** — applicable to primary samples (tumour biopsies, embryos, sorted cells from atlases).

### Comparison vs Ribo-STAMP

> "Compared with the recently described Ribo-STAMP, which uses APOBEC-mediated RNA editing to identify transcripts that have been associated with ribosomes, scRibo-seq provides an instantaneous snapshot of translation, has single-codon resolution, and does not require the expression of an exogenous fusion protein." [VanInsberghe 2021]

Three differentiators worth keeping straight:

1. **Instantaneous, not cumulative.** Ribo-STAMP integrates RNA editing over the lifetime of the APOBEC fusion — so its signal is a time-averaged "has this transcript ever been ribosome-bound" rather than "is this transcript actively translated *right now*". For deltaTE-style perturbation experiments (1-4 h timescale), only sc-Ribo-seq gives you the dynamic range.
2. **Single-codon resolution.** Ribo-STAMP gives transcript-level association; sc-Ribo-seq gives the actual footprint position. A-site model, P-site offsetting, and uORF/main-ORF disambiguation are all retained.
3. **Transgene-free.** Primary patient material, sorted cells, embryos all admit sc-Ribo without genome engineering. The relevant atlases (HCA, GTEx, ENCODE) become eligible inputs.

### A-site reading-frame model and cell-cycle stratification

[VanInsberghe 2021] builds an A-site assignment model from sc-Ribo footprints and stratifies cells by cell-cycle phase as inferred from joint scRNA-seq. The integration step is the key cross-modal move: cell-cycle phase (and other cell-state coordinates) come from the scRNA-seq side; the ribosome occupancy per gene comes from the sc-Ribo side; **TE** is computed *per cell* by joining on (cell barcode × transcript).

### SCoPE-MS as parallel single-cell proteomics

[VanInsberghe 2021] cites **Budnik 2018** *Genome Biology* 19:161 (SCoPE-MS) as the single-cell mass-spec proteomics counterpart — relevant for triangulating mRNA × ribosome × protein single-cell measurements in the multi-omics integration step. This sets up §7.3.

### Bridge to multi-omic kinetic models [Bergen 2021]

The Bergen review extends the sc-Ribo cross-modal logic to the **modelling** side: "exonic and intronic signals" are just two of many moieties; the same kinetic-curvature framework can be applied to (protein, mRNA), (capped, decapped), (labelled-new, unlabelled-old), (chromatin-accessible, transcribed), (nuclear-mRNA, cytoplasmic-mRNA) — all of which are "current vs future state" pairings. Each pair gives a velocity-like signal where one modality leads the other in time.

Critically for the choice of cross-modal pair:

> "the kinetic characteristic of statistical power... we could expect [it] to increase from 0.5 to 0.8 (Fig 4D), when assuming a fivefold half-life in proteins as opposed to RNA." [Bergen 2021]

i.e. for genes where RNA splicing is too fast relative to RNA decay, a protein modality could rescue the velocity signal — a strong cross-modal argument for chasing the (Ribo-seq, scRNA) and (scRNA, scProt) bridges rather than relying on intron/exon alone.

---

## 7.3 Single-cell × proteomics: SCoPE-MS, plexDIA, and what is currently possible

The single-cell proteomics corpus in Omi's seed is thin (Budnik 2018 cited via [VanInsberghe 2021]; Mahdessian 2021 cited via [Bunne 2023]; Bennett 2023 cited via Expression-Atlas integration). The numbers below reflect Omi's standing knowledge and are flagged as such — not extracted from the seed papers.

### State of the field (Omi's standing knowledge — flag for v2 corpus expansion)

- **SCoPE-MS** (Budnik 2018; ramping through SCoPE2 to plexDIA in 2022–2024) is the canonical workflow: isobaric carrier channel + boost channel + a handful of single-cell channels per TMT-plex (or label-free single-cell DIA on plexDIA-style platforms). Quantifies ≈1,000–3,500 proteins per cell at HeLa-comparable depth, with significant batch-to-batch variance.
- **plexDIA** (Derks 2023 *Nat. Biotechnol.*) uses non-isobaric mTRAQ-style labelling and DIA acquisition — broader proteome coverage at lower per-protein precision; multiplexing ≈3 cells per run currently.
- **N2 / nPOP** (Leduc 2022) — nano-droplet handling reduces sample loss for picogram inputs; the practical floor on detectable proteins per cell.
- **Quantitative limits.** Single-cell proteomics is **at least an order of magnitude shallower than bulk** and **two orders of magnitude shallower than scRNA-seq in number of features measured**. The intersect between sc-Ribo, scRNA, and sc-Prot for the *same cell* is currently zero on any seriously published dataset.

### Why this matters for delta-te

If delta-te wants to predict TE from sequence and condition it on cell state, the supervisory signal has to come from at least two of {scRNA-seq, sc-Ribo, sc-Prot}. sc-Ribo + scRNA is achievable today [VanInsberghe 2021]. sc-Prot + scRNA is achievable at low protein depth (≈1k proteins) [Bennett 2023 cited via §01]. The full triple is not yet a routine technology — Omi flags this as the bottleneck for the next 18 months of the field.

### AIVC framing of sc-omics integration [Bunne 2023]

The AI Virtual Cell programme casts this as a multi-modal alignment problem:

- Cellular UR will integrate measurements mapped to single cells: scRNA-seq, scATAC-seq (chromatin accessibility), chromatin modification, transcription-factor binding, proteome (**Mahdessian 2021** cell cycle proteogenomics).
- Imaging modalities at subcellular resolution: fluorescence confocal microscopy (**Thul 2017** subcellular map of human proteome); live-cell imaging (McDole 2018); cryo-EM (Nogales & Mahamid 2024; Berger 2023 cryo-ET on FIB lamellae); super-resolution microscopy (Lelek 2021; Möckl & Moerner 2020); soft X-ray tomography (Loconte 2023).
- MS + proximity-dependent labeling for protein–protein associations (**Cesnik 2024**; **Qin 2021**).
- **SCHAF** (Comiter 2023) — Single-Cell omics from Histology Analysis Framework — infer single-cell profiles from histology stains.
- **Raman2RNA** (Kobayashi-Kirschvink 2024 *Nat. Biotechnol.*) — predict single-cell RNA expression profiles in live cells by Raman microscopy.
- **Cross-modal Gromov-Wasserstein OT** (Ryu 2024) for matching and predicting perturbation responses across modalities.

**Vignette on virtual instruments [Bunne 2023]:**

> "Virtual experiments could … simulate expensive readouts from low-cost measurements, such as single cell transcriptomes from label free imaging."

Generalizability evaluation [Bunne 2023]:

> "cross-modal reconstruction task, such as predicting gene expression given the morphology of a previously unseen cell or the next image in a sequence of microscopy images of cell state. Assessing generalizability builds confidence in the AIVC's ability to capture core biological processes and understand how they vary across different contexts."

### Multiscale proteomic organisation [Bunne 2023]

**Cesnik 2024** *Mapping the Multiscale Proteomic Organization of Cellular and Disease Phenotypes* and **Qin 2021** *A multi-scale map of cell structure fusing protein images and interactions* are cited as templates for fusing imaging + interaction data into multi-scale cellular models. Sub-cellular human proteome map: **Thul 2017** (HPA fluorescence confocal microscopy → subcellular location of human proteome). Endogenous tagging: **Cho 2022** *OpenCell: Endogenous tagging for the cartography of human cellular organization*.

---

## 7.4 Bulk Ribo-seq → cell-type deconvolution: the cheaper-but-coarser bridge

When sc-Ribo is unavailable (most clinical Ribo-seq is still bulk), the bridge to cell-state-resolved TE goes through **deconvolution**: estimate cell-type proportions in the bulk sample from a paired scRNA-seq reference, then back-out per-cell-type RPF (and TE) signals.

### George 2023 DWLS / FARDEEP / EpiDISH ensemble (cited via Expression Atlas, §01)

Expression Atlas + SCEA integrate **transcriptomics + proteomics** in a single web interface, with protein expression integration enabled by reporting in **gene coordinates** (gene-centric). For DDA proteomics: MaxQuant + in-house post-processing pipeline. For DIA: DIA-NN library-free analysis being benchmarked; Pan Human library used in the original DIA pilot.

The deconvolution ensemble used in atlas-level cross-modal pipelines:

- **DWLS** (Dampened Weighted Least Squares; Tsoucas 2019) — minimizes dampened weighted residuals between observed bulk and reference cell-type signatures; robust to noisy reference.
- **FARDEEP** (Hao 2019) — robust regression with adaptive outlier handling; resistant to mis-specified reference cell types.
- **EpiDISH** (Zheng 2017, originally for methylation deconvolution; adapted) — penalised regression with explicit support for partial reference matches.

**Atlas-level cross-modal integration practice** [George 2023, citing the field]:

- Bennett 2023 (cited): single-cell proteomics enabled by next-generation sequencing or mass spectrometry — recognised emerging cross-modal axis.
- Cited rat-mouse baseline protein expression integration: Wang 2022 PLoS Comput. Biol. *Integrated view and comparative analysis of baseline protein expression in mouse and rat tissues*; Prakash 2023 J. Proteome Res. *Integrated view of baseline protein expression in human tissues* (covers the human 32-organs reference).
- Cited Jarnuczak 2023 *An integrated landscape of protein expression in human cancer* (Sci. Data, follow-up cell-line + tumour tissue continuation in the ColCancer2023 effort).
- Cited Walzer 2022 *Implementing the reuse of public DIA proteomics datasets: from the PRIDE database to Expression Atlas* (Sci. Data 9:335) — the methodology paper underlying the DIAPilot2021 reanalysis.
- "In the case of label-free quantitative proteomics datasets, the main focus in the proteomics field is shifting to DIA approaches, thanks to advances in instrumentation and computational analysis. One of the effects in DIA datasets is the reduction of missing values."
- "DDA MS2-labelled approaches as TMT (Tandem Mass Tagging) remain also popular, although they are preferred for differential studies. However, methodology has been recently developed to represent these datasets as baseline data (Wang 2023 *Proteomics*: 'Tissue-based absolute quantification using large-scale TMT and LFQ experiments')."

### Statistical engine for the bulk-side delta [Love 2014, via group_B]

- **DESeq2 is the inferential engine for ribosome profiling** (Ribo-seq) DE analysis [Love 2014; reference 45 — Vasquez 2014 on *T. brucei* translational complexity]. Because Ribo-seq produces count data with the same negative-binomial structure as RNA-seq, the empirical-Bayes shrinkage of dispersions and LFCs transfers directly. In delta-te workflows that compute **(ΔRPF − ΔmRNA)** per gene, both deltas come out of (effectively) DESeq2-style NB GLMs.
- DESeq2's **expanded design matrices** and **contrasts** are the operational way to encode an interaction-style "translation efficiency" estimate (interaction term between modality and condition):
  - With interactions in the design, DESeq2 sets the **LFC-prior width for main effects to a wide value (σ_r² = (log 2)² · 1000)** to avoid shrinking main effects in a way that would create false interaction signals.
  - When all factors have two levels and interaction terms are present, **standard (non-expanded) design matrices** are used so that a single coefficient tests whether two effects are merely additive on the log scale — exactly the operational form of a deltaTE-style test.
- **propr-style proportionality analysis on log-ratio-transformed data** is conceptually appropriate for cross-modal comparison too: RPF and mRNA counts are both relative compositional quantities, and using alr with an experimentally fixed reference (e.g. ERCC spike-in [Jiang 2011]) "back-calculates absolute abundance" — which would mitigate library-size confounding between Ribo-seq and RNA-seq libraries when computing TE [Quinn 2017].

### Cross-link to delta-te conditioning

The operational recipe for delta-te in the absence of sc-Ribo:

1. Take paired bulk Ribo-seq + bulk RNA-seq for the condition of interest.
2. Take a matched scRNA-seq atlas for the same tissue.
3. Run DWLS / FARDEEP / EpiDISH ensemble on the bulk RNA to estimate cell-type fractions.
4. Use the same fractions to apportion the bulk RPF signal across cell types (assuming TE is the variable of interest and cell-type-specific TE differences are the dominant source of variation).
5. Validate the apportionment against any available sc-Ribo or HLA-MS readout.

This is **coarser** than sc-Ribo + scRNA in step 1 (you get one TE value per cell type, not per cell), but **cheaper** by ≈100× in sample prep and accessible to retrospective analysis of public Ribo-seq cohorts.

---

## 7.5 Spatial × molecular: IF validation of scRNA-seq predictions [Gim 2025; Cui 2025]

### Why this bridge matters

scRNA-seq dissociates tissue — by construction it loses every spatial relationship. A claim like "OPC-derived COL4A6 marks the early-second-trimester vascular basement membrane" cannot be tested by scRNA-seq alone; the prediction has to be *put back* on the tissue and visualised. Immunofluorescence (IF) and spatial transcriptomics (MERFISH, Visium, Stereo-seq) are the canonical orthogonal modalities.

### Gim 2025 IF-validation pattern (cross-link to §03)

[Gim 2025] uses IF validation as the explicit cross-modal closure of every scRNA-seq prediction:

- Pick a scRNA-seq–predicted matrisome gene × cell-type combination (e.g. NID1 in OPCs at GW 13–19).
- Run IF on matched fetal cortical sections in the same gestational window with antibodies for the matrisome protein + a cell-type marker (PDGFRA for OPCs, MAP2 for neurons, GFAP for astrocytes).
- Visually confirm co-localisation; quantify per-region.

This IF closure does not exist for most scRNA-seq atlases — Gim 2025's value is precisely in being one of the few to do it systematically.

### Cui 2025 spatial-modality perspective

[Cui 2025] emphasizes that **paired spatial + transcriptomic + chromatin samples are the anchor points enabling cross-modal pretraining** for the next generation of MFMs. Without these paired anchors, MFM cross-modal generation degrades to within-modality reconstruction.

### Cross-modal generation (verbatim use cases) [Cui 2025]

[Cui 2025] enumerates the core cross-modal MFM use cases:

- **mRNA → protein abundance** prediction (with `<mRNA>` `<protein>` task tokens).
- **scRNA + chromatin (10X Multiome) integration** — joint training on simultaneous measurements allows MFMs to fill in missing modalities for clinical samples that only have one.
- **Spatial × molecular** — paired spatial + transcriptomic + chromatin samples are the anchor points enabling cross-modal pretraining.

References for GRN-multi-omics integration: scRNA + scATAC for *cis*-regulatory elements [Cui 2025 cites Buenrostro 2013 ATAC-seq, Qin 2020 Lisa]. Comprehensive review [Badia-i-Mompel 2023, *Nat Rev Genet* 24:739] on multi-omics GRN inference.

---

## 7.6 Multi-omic foundation models as the cross-modal substrate

### Where the field is going [Cui 2025; Palla 2025; Bunne 2023]

Cross-modal bridges have been hand-engineered up to ≈2024 (Tier systems, deconvolution ensembles, OT alignment). The next step is to push paired multi-modal data into a foundation model and let the model *learn* the bridge. This is the Cui 2025 thesis and the scLDM (Palla 2025) operationalisation.

### Joint cell-gene embedding as a template [Li 2017, via group_B]

> **Joint cell-gene embedding** in SCRL [Li 2017] is a template for cross-modal bridges: replace the pathway prior with a **translation-domain prior** (e.g. uORF or 5'UTR sequence neighborhood; Ribo-seq co-occurrence on the same transcript), and the embedding will let you bridge cells, transcripts, and translation features in a single Euclidean space. The SCRL authors explicitly suggest extending to "bulk RNA-seq, mass cytometry, etc." — directly relevant for delta-te.

### Cross-system transfer [Littman 2025, via group_D]

[Littman 2025] does not address cross-modal bridges directly, but the +Perturb-seq variant of PRESAGE demonstrates that **cross-system** transfer (sharing perturbation embeddings across cell lines K562 / RPE1 / HepG2 / Jurkat) is the single most valuable bridge type for predicting unseen perturbations in any one system. The MFM analogue is to share embeddings across modalities: an MFM trained on (scRNA, scATAC, sc-Ribo) for K562 should generalise to RPE1 with only scRNA available, *provided* the embedding has been forced to align modalities during pretraining.

### Concrete cross-modal MFM workflow

1. **Tokenisation.** Each modality has its own token vocabulary (genes for scRNA, peaks for scATAC, codons or transcripts for sc-Ribo, peptides for HLA-MS).
2. **Task tokens.** `<mRNA>` `<protein>` `<RPF>` `<ATAC>` tokens flag which modality the upcoming sequence belongs to (Cui 2025 convention).
3. **Pretraining objective.** Masked modality prediction: hide a modality for a cell, predict it from the others. This forces the model to internalise the bridge.
4. **Fine-tuning.** Downstream prediction tasks (TE under perturbation, cell-type-resolved ncORF translation, HLA-I peptide presentation probability) are formulated as conditional generation given context tokens.

### MFM-evaluation requirement

From §06, any cross-modal MFM evaluation must include **both** scIB (within-modality cluster quality) and **scGraph** (graph-similarity vs reference) [Wang 2025] — and additionally cross-modal reconstruction metrics on held-out modality-masking tasks. Single-metric leaderboards on cross-modal MFMs are dangerous in exactly the way scIB-only single-modality leaderboards are dangerous.

---

## Cross-references

- **§02 — Single-cell methodologies and limits.** Foundational scRNA-seq characteristics (dropout, library complexity, batch structure) determine the floor of every cross-modal bridge in this section. sc-Ribo-seq [VanInsberghe 2021] inherits the same noise structure as scRNA-seq, plus its own UMI-recovery floor on footprint reads. Bulk-deconvolution recipes (§7.4) cannot recover cell types absent from the reference scRNA atlas.
- **§05 — Temporal dynamics, RNA velocity, pseudotime.** The "current vs future state" kinetic-curvature framework [Bergen 2021] applies directly to cross-modal pairs (protein, mRNA), (capped, decapped), (Ribo-seq, RNA-seq), and provides a unified statistical treatment of the (Ribo-seq, scRNA) bridge. The 0.5 → 0.8 power gain for protein-vs-mRNA velocity is the strongest single argument for chasing scProt as a cross-modal complement to sc-Ribo. Pseudotime + per-trimester pseudobulking [Gim 2025] is the operational fallback when RNA velocity assumptions fail.
- **§09 — Delta-te integration.** This is where §7 cashes out: the delta-te conditioning module needs **either** sc-Ribo + scRNA paired data per [VanInsberghe 2021] (gold standard) **or** bulk Ribo-seq + scRNA-seq atlas + deconvolution ensemble per [George 2023, Love 2014] (silver). The supervisory signal must include HLA-MS where small / short-half-life products are in scope — otherwise a known **>20×** false-negative bias from tryptic-only supervision [Deutsch 2024]. The full cross-modal pipeline is: sequence + cell-state token → predicted TE → predicted RPF → predicted protein / HLA-peptide → MFM-level reconstruction loss against held-out modality. Tier-1A-grade ncORF supervision (the 15 Deutsch-promoted candidates) is the cleanest possible training-label subset; Tier-4 ncORFs are positives for translation but ambiguous for protein production and should be flagged as such in the loss.
