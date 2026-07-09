This section covers translation signature scores and smORF/microprotein detection (Menon, Rackham, Chothani 2026). Part 7 of 10.

## Source Mismatch Note
- Intermediate file is labeled "Chothani deltaTE" but actual source is Menon, Rackham, Chothani (2026) "Translation Signature Scores: Data-Driven Approach to Assess Evidence for Active Translation", Chapter 8, Microproteins: Methods and Protocols, Methods Mol Biol 2992, doi:10.1007/978-1-0716-5013-4_8
- Source does NOT cover: deltaTE statistical model, TE change inference, batch correction, buffering/forwarded/intensified/exclusive categories, Babel/Xtail/riborex/anota2seq comparison
- Source DOES cover: smORF detection from pooled Ribo-seq using PIF/Uniformity/Drop-off metrics
- Shared lineage: same senior author (Chothani); same pooled body-map Ribo-seq resource underlies any human-scale TE model

## Core Concept
- Translation signature scores = data-driven framework quantifying evidence of active translation for candidate ORFs (especially smORFs <100 aa) using pooled large-scale Ribo-seq
- Three metrics: P-sites In Frame (PIF), Uniformity, Drop-off; computed per ORF against a pooled P-site coverage reference
- Rationale: individual Ribo-seq samples are sparse/noisy; pooling across curated samples makes periodicity visible in low-coverage ORFs (example: IL-11 signature invisible per-sample, visible pooled)
- Ribo-seq revealed footprints on presumptive ncRNAs (lncRNAs) with hallmark signatures: AUG-initiated near 5' end, 3-nt periodicity (Ingolia2018; Ingolia 2011, 2014; Chew 2013; Ji 2015)
- lncRNA footprints copurify with affinity-tagged ribosomes, respond to ribosome-targeting drugs → bona fide ribosome-protected (Ingolia2018)
- Nonribosomal fragments (from tRNAs, snRNAs, snoRNAs) distinguishable from RPFs by length and lack of triplet periodicity (Ingolia2018; Ji 2016)
- smORF/microprotein catalog supported by conservation analysis (Menschaert 2013; Aspden 2014; Bazzini 2014; Fields 2015; Calviello 2016; Anderson 2015; D'Lima 2017)

## Biological Basis
- RPF length 28-30 bp; P-site inferred per read gives nucleotide-level codon position
- Active translation leaves 3-nt periodic P-site signal in translating frame across full ORF length
- Ribosome disengages at stop codon → abrupt P-site drop-off after stop
- These three phenomena (in-frame concentration, coverage uniformity, stop drop-off) map 1:1 to the three metrics

## Metric 1 — PIF (P-sites In Frame)
- PIF = P-sites in Frame 1 / (Frame 1 + Frame 2 + Frame 3) (Chothani2022, Chothani2025)
- Frame 1 = ORF's translating frame (positions n, n+3, n+6 ... from ORF start)
- Computation: build continuous nt-position vector from ORF start→stop (concatenate exons sorted by start); query pooled body-map bedGraph per position → coverage vector; sum every 3rd position starting at pos 1 = Frame 1; PIF = Frame1 / total
- Negative-strand: reverse coverage vector first

## Metric 2 — Uniformity
- Uniformity = (# codons with >33.33% in-frame P-sites) / (total # codons in ORF) (Chothani2022, Chothani2025)
- 33.33% rationale: 3 possible frames; equal random → ≤33.33% per frame; >33.33% indicates above-chance in-frame at that codon
- Purpose: distinguishes ORFs with periodicity distributed across length vs signal concentrated in a few positions
- Computation: per codon, (P-sites at codon pos 1) / (sum over all 3 positions); count codons >0.3333; divide by total codons

## Metric 3 — Drop-off
- Drop-off = (Frame1 P-sites in left flank, before stop) / (Frame1 P-sites across entire flank spanning stop)
- Value → 1: all flank P-sites upstream of stop (clean termination); ~0.5: equal before/after (noise / stop not used)
- Flank window: 5 codons upstream + 5 codons downstream of stop; operationally start = stop_pos − 18, end = stop_pos + 15 on the processed transcript vector
- Only Frame 1 positions within flank used
- Must operate on processed transcript coordinates (concatenated exons); never use raw genomic coordinates with intronic gaps
- Negative-strand: reverse processed transcript vector first
- Exclusions: stop <15 bp from transcript 3' end; all-zero flank coverage
- Chothani2022 describes the 30-nt window centered at stop; Chothani2025 Methods text says "15bp transcript flanking window on either side of the stop-codon"; same threshold (Chothani2022, Chothani2025)

## Thresholds (vs Annotated Protein-Coding CDSs)
- Compute PIF/Uniformity/Drop-off on all annotated protein-coding ORFs using same pooled body-map
- PIF: fit Normal, threshold = mean − 2 SD (captures 95% of CDSs)
- Uniformity: fit Normal, threshold = mean − 2 SD
- Drop-off: non-normal → threshold = mean of annotated CDSs
- Published concrete thresholds: PIF ≥ 75.89% (≈75.9%); Uniformity ≥ 71.3%; Drop-off ≥ 92.0% (Chothani2022, Chothani2025)
- Thresholds same across v35/body-map and v45 Primary catalogs (Chothani2025 Methods)
- Thresholds are dataset-dependent: changing annotation (Ensembl vs GENCODE vs RefSeq) or body-map composition requires recomputing

## Read-Length & Periodicity QC
- Read-length selection for P-site inference: 27–30 nt reads with >60% overall 3-nt periodicity in annotated CDS; Chothani2022 used predominantly ~29 nt; STAR aligner with uniquely mapped reads only (Chothani2022, Chothani2025 Methods)
- Periodicity QC gate for dataset inclusion: >60% 3-nt periodicity in Ensembl-ORFs CDS at each read length; only 3/10 public primary-material datasets in RPFdb passed this filter (Chothani2022)
- Body-map dataset mean 3-nt periodicity across included samples: 85% (Chothani2022 Fig. 1D)

## ORF Callers Used to Build Candidate Set
- PRICE (Erhard 2018, Nat Methods 15:363): EM-based, models experimental noise, binomial over active codons; rescues multi-mappers
- Ribo-TISH (Zhang 2017, Nat Commun 8:1749): frame test across 3 frames; start-site caller
- RiboTaper (Calviello 2016, Nat Methods 13:165): 3-nt periodicity based; multitaper + Fourier on sparse data; AUG-only
- sorfs.org database (Olexiouk 2018) as fourth source
- Alternative compatible tools: RibORFv1.0, RiboCode, ORFquant, RiboTIE, iRibo
- Alternative smORF DBs: SmProt, MetaMORF, uORFdb, OpenProt
- Alternative pooled Ribo-seq resources: RiboSeq.Org, RPFdb, TranslatomeDB
- RiboHMM (Raj 2016): HMM with modified emission probabilities at low-coverage bases
- Rb-Bp (Malone 2017): LOWESS smoothing per-frame
- Spectre (Chun 2016): spectral-coherence classifier via sliding window
- RiboWave (Xu 2018): chi-square test on wavelet-denoised footprints vs flanking regions
- RiboNT (Song 2021): t-test comparing translating-frame vs other frames; noise-tolerant
- ORFscore (Bazzini 2014): chi-square vs uniform on per-frame RPFs + % in-frame positions with reads
- RibORF (Ji 2015): bins ORF by read coverage
- ORFquant: AUG-only; multitaper + Fourier
- Martinez 2020: stop-to-stop definition allows non-AUG
- Coarse-grained metrics that bypass nt-resolution sparseness: FLOSS (fragment-length organization similarity score, Ingolia 2014), RRS (ribosome release score, Guttman 2013), TOC classifier (random-forest on FLOSS/RRS/inside-out/TE)
- Start-site callers: Ribo-TISH (Zhang 2017), ORF-Rater (Fields 2015; TI-seq regression), TISCA (combines TCP-seq 40S + TI-seq), SmProt v2 uses RiboTISH --framebest to select isoform
- ORFik smORF detection: >30 quantitative features per candidate ORF (listed in paper's Additional file 1 Table S1); `computeFeatures` wrapper produces matrix (row per ORF) for ML classification (Tjeldnes2021)
- Four-level ORF-evidence hierarchy (Tjeldnes2021): (1) sequence composition + presence in transcript, (2) active translation (Ribo-seq), (3) peptide product detection (MS), (4) functional validation; ORFik addresses levels 1–2
- ORF search algorithm (Tjeldnes2021): Knuth-Morris-Pratt with binary search for in-frame starts per stop codon; supports circular prokaryotic genomes; output as BED with color codes
- RPFdb v3.0 uses RibORF v2.0 for ORF discovery — improved over prior versions by not pooling replicates (enables duplicate-consistency assessment) (Wang2024)
- Consensus Ribo-seq ORF set per species available via RPFdb v3.0 (merged across conditions) (Wang2024)
- v45 Comprehensive set ingested from 9 Ribo-seq ORF-calling studies: van Heesch 2019 Cell, Ji 2015 eLife, Calviello 2016 (RiboTaper), Martinez 2020, Chen 2020 Science, Gaertner 2020, Raj 2016 (RiboHMM), Sandmann 2023 (ORFquant), Chothani 2022 (Chothani2025)

## Per-Tool Filtering Rules
- RiboTaper: use translated_ORFs_filtered_sorted.bed + ORFs_max_filt; join on ORF id; drop rows in "ORFs_ccds" category
- PRICE: filter *.orfs.tsv dropping rows containing "CDS"|"Trunc"|"iORF"; BH correction; keep novel ORFs with p-adj < 0.05
- Ribo-TISH: keep rows annotated "Novel|5'UTR|3'UTR"; drop rows containing "CDSFrameOverlap" or "Novel: Known"
- Collapse redundancy: ORFs from multiple tools or with slightly different start/stop merged as isoforms of one ORF

## ORF Coordinate Standardization
- Drop ORFs that completely overlap annotated CDS in the same reading frame
- Drop ORFs missing chromosome/genomic coordinates or spliced coordinates across splice junctions
- Output: BED with chr, per-exon start/stop, unique ORF id (Chr, Feature, Start, Stop, strand, Gene_id, ORF_id)
- Reference annotation: Ensembl v86 hg38 GTF in published catalog; GENCODE/RefSeq/UniProtKB acceptable
- Host transcript identification determines ORF biotype: uORF (5'UTR), dORF (3'UTR), nuORF (in previously non-coding transcript)

## NcORF Biotype Taxonomy (Chothani2022 / Chothani2025)
- lncRNA-ORF: on long non-coding RNA gene
- PT-ORF: on processed-transcript of protein-coding gene
- uORF: within 5' UTR
- uoORF: within 5' UTR, partially overlapping downstream CDS in alternative frame
- intORF: entirely inside CDS in alternative frame
- dORF: within 3' UTR
- doORF: within 3' UTR, overlapping upstream CDS in alternative frame

## Published Catalog — Body-map (Chothani2022)
- 7,767 ORFs passing all three thresholds (body-map + PRICE + RiboTaper + Ribo-TISH + sorfs.org)
- Composition: 5,052 uORFs (65%), 1,652 nuORFs (lncRNA-encoded, 21%), 773 dORFs (10%), plus "uORFs with overlapping CDS"+256 and "dORFs with overlapping CDS"+34 (Fig. 2C); Chothani2023 Table 1 reports 5,280 uORF / 1,652 nuORF / 802 dORF for Chothani 2022
- 68% of smORFs (5,308) located in 5' UTRs; 807 dORFs; 1,652 nuORFs
- Input scale: 162 samples, combined set = 2,621,576 candidate smORFs from RiboTaper + RiboTISH + PRICE + sORFs.org, filtered down to 7,767 passing all three signature thresholds
- P-site coverage: 1.3 billion inferred P-sites; 79%+ of codons within Ensembl-ORFs covered; ~80% codon coverage genome-wide
- Start-codon distribution: AUG 49.9%, CUG 14.9%, GUG 8.9% (others: AAG, ATC, ATT, ATA, ACG, AGG, TTG totaling ~26.3%)
- 5,347 of 7,767 smORFs translated in all assayed conditions (ubiquitous); 240 nuORFs highly specific (JSD-based specificity analysis across 162 + FANTOM 436 samples, 48 clusters)
- Web resource: http://smorfs.ddnetbio.com
- Three tabs: (1) Annotation — coordinates, host gene, ORF type, sequence, conservation, signal peptide; (2) Expression — Ribo-seq + RNA-seq per tissue/cell type; (3) "Is it a smORF?" gene query
- Validated microprotein examples: CYREN (NHEJ regulator), MYMX/Myomixer (muscle fusion), MTLN/Mitoregulin (lncRNA-encoded, mito supercomplexes), MOCCI (C15ORF48, mito ETC, inflammation), ELABELA (apelin receptor ligand, cardiac dev), Sarcolipin 31aa, Myoregulin 46aa, PKIA 76aa, Neurogranin 78aa, BRAWNIN, APPLE, ASAP, MP31 (PTEN uORF)

## Published Catalog — TransCODE / GENCODE v45 Expansion (Chothani2025)
- Comprehensive set: 28,359 ncORFs mapped to GENCODE v45; ~4× the v35 Mudge 7,264 set
- Primary set: 7,888 ncORFs passing PIF 75.9% / Uniformity 71.3% / Drop-off 92.0% on pooled human body-map data
- Input: 9 studies (vs 7 in v35), 226 Ribo-seq samples (vs 139 in v35), 2 new datasets added: Chothani2022 MolCell and Sandmann2023 Mol Cell
- Filters lifted vs v35: no 16-aa minimum length; no AUG-only restriction; all isoforms included (v35 had clustered >90% shared sequence)
- Composition of Primary set (n=7,888): 5,021 uORFs (63.7%); 1,549 lncRNA-ORFs (19.6%); 69 minimal (start-stop) ORFs; 5,027 <16 codons (63.7%); 3,543 non-AUG (44.9%)
- Isoform counts: 2,247 Primary ncORFs (28.4%) share codon sequence with another Primary ncORF; 438 share start position; 428 share stop position; only 258 ≥90% overlap
- 7,091 of 7,264 v35 ncORFs retained in v45 (173 removed: 66 no longer GENCODE-v45-mapped, 25 reclassified CDS, 80 CDS-extensions, 2 pseudogenes); only 1,024 of v35's 7,264 made it into the Primary set
- 3,124 Primary ncORFs are new isoforms of v35 entries; 18,144 are wholly novel additions
- Coverage test: 78.2% of Comprehensive ncORFs (22,179/28,359) have PPM > 1 on body-map; 6,180 had PPM<1 but ~16% of those still passed signature thresholds
- Length-dependency of signature scores: 48.4% (9,384/19,382) of <100-nt ncORFs pass PIF vs 24.6% (2,205/8,977) of >100-nt (χ² p = 1.95e-143) → Uniformity/PIF favor shorter ORFs, underscoring threshold-length interaction
- Rule-of-thumb for body-map design: pooled merged data gives ~80% codon coverage on human translatome with ~1.3 B P-sites; downsampling shows ~6 M P-sites detects only ~3% of known ORFs (431) and ~1% of smORFs (103) at 70%-codons-in-frame threshold (Chothani2023 Fig. 6A-D)

## Cross-Catalog Comparison (Chothani2023)
- Across 7 published human smORF catalogs: <50% of smORFs found in ≥2 catalogs using host-gene ID; drops to ~27% for 2-catalog overlap and <10% for 3-catalog overlap when matched by exact stop-site position (Chothani2023 Fig. 3)
- Catalog sizes (Chothani2023 Table 1):
  - sORFs.org: 555,927 smORFs, 34 datasets, AUG + near-cognate, length threshold 10 aa, uniform re-processing
  - SmProt v2: 327,995 smORFs, 96 samples, AUG + near-cognate, length ≥ 5 aa, RiboTISH-framebest isoform
  - OpenProt: 461,462 (3-frame translation, no Ribo-seq filter), AUG only, ≥30 aa
  - MetamORF: 664,771 (union, various methods)
  - uORFdb: >2.4 million uORFs (literature-curated)
  - Mudge 2021 (TransCODE v35): 7,264 (139 samples, AUG, ≥16 aa, longest-isoform selection; uORF:nuORF:dORF = 3,771 : 2,208 : 565) → referenced throughout Deutsch2024 and Chothani2025
  - Chothani 2022 body-map: 7,767 (187 samples, AUG+near-cognate, no length threshold, best-uniformity isoform; uORF:nuORF:dORF = 5,280 : 1,652 : 802)
- Consensus recommendation (Chothani2023): pool data, reprocess uniformly, apply translation-signature QC

## Peptide-Level Evidence — Deutsch2024 (primary orthogonal ground truth)
- Target: 7,264 Mudge/TransCODE v35 ncORFs
- Scale: 413 datasets, 95,520 MS runs, 3.8 billion MS/MS spectra (ProteomeXchange)
- Human non-HLA PeptideAtlas 2023-06: 295 datasets, 1,172 experiments, 3.5 B MS/MS, protease-digested (96.3% trypsin)
- Human HLA PeptideAtlas 2023-11: 118 HLA-enriched datasets, 592 experiments, 240 M MS/MS, 9,776 MS runs
- FDR targets: <0.1% protein-level; peptide-level FDR achieved = 0.0009% (non-HLA) and 0.0041% (HLA) — far more stringent than typical
- HUPO-HPP guideline: 2 non-nested uniquely-mapped peptides, length ≥9 aa, covering ≥18 aa of protein

### Non-HLA (tryptic) outcome
- 484 peptides → 183 of 7,264 ncORFs (~2.5%); 37 ncORFs meet 2-peptide HUPO-HPP guideline; after manual inspection: 30 with ≥2 peptides pass, 36 more with 1 good peptide → final ~0.9% of ncORFs have compelling tryptic evidence
- Size bias confirmed: only 2/36 (5.6%) of known human proteins <50 aa meet HUPO-HPP 2-peptide criterion → caution interpreting lack of tryptic MS evidence for short ORFs
- Median smORF length ~30–40 codons (Mudge set)

### HLA (immunopeptidomics) outcome
- 3,116 peptides → 1,785 of 7,264 ncORFs (24.6%) detected in HLA-I datasets
- 2,937/3,116 (94.3%) peptides HLA-I-only; HLA-II almost empty → supports intracellular / unstable / ribosome-QC-derived ncORF products
- 366 ncORFs have >50% aa coverage by HLA peptides
- Multiple-peptide ncORFs are longer (50.0 aa vs 44.7 aa for 1-peptide; p=2.3e-4, Wilcoxon)
- Short-length penalty: 16–30 aa ncORFs detected at 19.9% vs 28.1% for >30 aa (29.3% reduction)
- Biotype enrichment/depletion vs 24.6% baseline (all two-sided Binomial + Bonferroni): uoORFs enriched (p=7.4e-9), intORFs enriched (p=6.3e-7), dORFs depleted (p=3.2e-6), lncRNA-ORFs depleted (p=1.2e-9)
- Manual Ribo-seq verification of 691 ncORFs with ≥2 HLA peptides: 88.7% (613/691) have sufficient Ribo-seq; high-confidence ncORFs (in multiple studies) verify at 96.1% (419/436); low-confidence at 76.1% (194/255)
- Cancer vs non-cancer: 3,818 MS runs cancer, 5,958 non-cancer; no significant detection bias between them

### HLA binding concordance (Deutsch2024)
- NetMHCpan 4.1 predictions: 2,711/3,116 ncORF peptides 8–12 aa long with known HLA typing
- 4,308/4,870 MS-runs (88.5%): >70% of HLA-I peptides predicted as binders (rank <2%)
- 94.8% concordance between peptide detection and predicted HLA-typing binding, across biotypes and sample types
- ncORF peptides' predicted-binder rate per dataset comparable to canonical peptides → high-quality detections

### Determinants of ncORF HLA presentation (Deutsch2024)
- Statistical learning model AUC = 0.68 (predicted binder count per aa, biotype, and ORF length are best features) — modest predictability
- Detected vs undetected: higher length and higher isoelectric point (IEP) in detected ncORFs; no significant hydrophobicity difference (Kyte-Doolittle) → contrasts with prior reports; IEP direction opposite to canonical proteins
- Higher host-gene GTEx expression → higher detection (14.3 vs 10.7 mean FPKM; p=2.2e-23, Wilcoxon)
- Positional origin preference: N-terminal and C-terminal enriched for both CDS and ncORFs; 2nd residue start preference (4.6-fold vs 1.0 between positions 2 and 1; p=2.4e-46 Fisher) → methionine-cleavage effect; C-terminal enrichment 20.3-fold for ncORFs vs 7.2-fold canonical (p=9.8e-9)
- Conservation effect (for <50-codon ncORFs): 154/406 (37.9%) conserved ncORFs detected vs 1,033/4,798 (21.5%) young ncORFs (p=7.6e-13 Fisher); length-controlled subset of 406 young matched to conserved: 92/406 (22.6%) detected (p=3.0e-6) → conservation correlates with detectability independently of length
- Tissue effects (HLA-ligand-atlas): stomach subtle decrease (-0.6%, p=1.7e-4); spinal cord +0.8% (p=1.9e-3); uterus +3.1% (p=0.029) vs mean ncORF proportion; not explained by RNA expression

## Tier Classification Framework (Deutsch2024)
- Tier 1A: ≥2 non-nested tryptic peptides + Ribo-seq → 37 provisional; 20 after spectra QC; 15 high-quality (2 pseudogenes, 1 GRCh38 bisection artifact, 1 novel isoform of existing CDS, 2 insufficient Ribo-seq removed); GENCODE has already annotated 3 (e.g., c11riboseqorf4 / PIDD1 uoORF → ENSG00000293685)
- Tier 1B: ≥2 HLA peptides + Ribo-seq
- Tier 2A: 1 tryptic peptide ± HLA + Ribo-seq (146 provisional; 32 pass; 21 elevated to "on deck" candidates, some with up to 14 HLA peptides)
- Tier 2B: 1 HLA peptide + Ribo-seq
- Tier 3: Any MS/HLA without Ribo-seq
- Tier 4: Ribo-seq only
- Tier 5: in-silico only
- Summary: 1,715 ncORFs individually manually-inspected with peptide evidence (3,035 peptides total) — new orthogonal dataset for smORF caller calibration

## Body-map MS Validation (Chothani2022)
- 26 MS datasets matched to body-map cell/tissue types (heart 16 regions from Doll2017; ESC from Shekari2017; fibroblasts & ECs cytoplasm/nucleus/extracellular from Slany2016)
- Two-step target-decoy with FDR<1% each step (Uniprot subtract, then SEP database)
- 614 SEPs (603 reported in abstract) with ≥1 peptide match: 281 uORFs, 47 dORFs, 286 nuORFs → nuORFs over-represented relative to their smaller count in atlas, despite lower expression (Chothani2022 Fig. 6B)
- Subcellular distribution: cytoplasm 138, nucleus 131 (enriched for uORF-derived SEPs, hosted by TF genes such as HDAC5, ATF2), secreted 27
- 111 SEPs with ≥10 hits; 62 in ≥5 cell-types; 56 with multiple unique peptide sequences in one sample
- PhyloCSF+ smORFs are enriched among MS-validated ones (hypergeometric p<6.18e-5)

## Cross-Catalog SEP Detection Rates
- Slavoff 2013, Ma 2016 tryptic only: <100 SEPs
- Martinez 2020 HLA-I: 320 SEPs
- Chothani 2022 integrated: 603 SEPs
- Deutsch 2024: 1,715 ncORFs with peptide evidence across 3.8B spectra
- (Ellison2025) key detection result: immunopeptidomics (OrbiTrap MS on oesophageal cancer) recovers 9-aa N-acetylated SEP encoded by SNHG11 nuORF, matched by PEAKS Studio at 1% FDR, −10lgP 33.79 → MHC-I presentation of SEPs is a viable route to validate actively translated small ORFs independent of Ribo-seq

## Cell-Type & Tissue Specificity (Chothani2022)
- Per-sample translated-smORF counts (Ribo-seq TPM>1): mean 4,037 uORFs, 878 nuORFs, 432 dORFs across cell type/tissue
- 11 cell/tissue types covered: ESC, atrial fibroblasts (AF), HCAEC, HUVEC, hepatocytes, VSMC, brain (thalamus), heart (LV), skeletal muscle, kidney, adipose tissue (visceral + subcutaneous)
- 7 primary cell types + 4 tissue types used in v45 Primary scoring extends coverage to "11 additional primary human tissues and cell types" (Chothani2025 Intro refers to coverage added by Chothani2022)
- Specificity detection via Jensen-Shannon divergence (JSD) across body-map + FANTOM5 436-sample clustering (48 clusters): 240 highly-specific nuORFs identified; example: CATG00000072615 endothelial-specific (JSD=0.47), confirmed by Ribo-seq only in HUVEC/HCAEC/AEC

## Temporal / Tissue-Specific Start-Site Utilization
- Harringtonine in vivo (Gerashchenko2020) captures translation initiation sites in an organ-specific manner including uORFs; ATF4 transcript: two uORFs, both peaks visible in skeletal muscle but only single peak in liver/kidney → tissue-specific uORF utilization inferable from single-injection retroorbital harringtonine experiments
- Tissue-specific uORF start-site activity = direct substrate for smORF/ORF-catalog refinement
- Neurogenesis signature (Harnett2022): 1,129 TE-up + 1,131 TE-down + 2,253 mRNA-only genes in neocortex E12.5→P0 (~18% of transcriptome dynamically translated); TE-up enriched for chromatin-binding (Satb2); TE-down enriched for structural constituents of ribosome (nearly all 79 RPs)
- Satb2 example: 7.4× Ribo-seq increase + 8.2× MS increase / 5.4× RNA = 1.4× TE increase E14→E15.5 → translation amplifies a broadly transcribed mRNA into a layer-restricted protein (Harnett2022)

## Translationally Regulated Disease Signatures (from Group F)
- MNK/p-eIF4E invasive-melanoma targets: c-Myc, MMP3, MMP9, SNAIL, MCL-1, Cyclin D1, CCL2, CCL7, BIRC2, VEGFC, NGFR, ANGPTL4, ZEB1, SLUG (Amiri2025-RNA, Robichaud2018)
- Metastasis-translation signature (eIF4E^S209A mouse PyMT): Mmp3, Snail suppression blocks spontaneous lung metastasis (Amiri2025-RNA)
- eIF4E-sensitive anti-apoptotic / cell-cycle signature: BCL-xL (synthetic lethal with eIF4E, CRISPRi screen), BCL-2, MCL-1, Cyclin D1, NOXA, c-Myc, survivin (Amiri2025-RNA)
- Breast-cancer hypoxia-selective stem-cell factor signature: NANOG, SNAIL, NODAL (Jewer2020 via Amiri2025-RNA)
- Cancer stem cell glycolysis signature (BCSCs via MNK1): ALDOA, LDHA, ENO1 (Preston2024 via Amiri2025-RNA)
- PDAC eIF4G1 signature: integrin β1 + immune-modulatory mRNAs; SBI-756 depletes TAMs/MDSCs/Tregs, restores CD8+ infiltration (Amiri2025-RNA)
- Angiogenesis: VEGFA, HIF1α — cap-dep + IRES + uORF composite regulation (Robichaud2018)
- DNA repair under eIF4G1 reprogramming: BRCA1, ATR (DNA-damage eIF4G1 translation-survival program) (Robichaud2018)
- Cardiac fibrosis translatome: of TGFβ1-responsive fibroblast genes 1,691 DTEGs (ΔTE), 4,216 DTGs; ~33% show translational regulation independent of mRNA; 419 completely buffered, 180 intensified (Chothani2019)
- Ferritin (FTL ΔTE=3.24, FTH1 ΔTE=3.12) upregulated purely translationally upon TGFβ1; ITGA3 ΔTE=-1.9 similarly RNA-independent (Chothani2019)
- Fibrosis RBP network: 14 regulatory hubs correlated RBP-RPF vs target-TE across 30 DCM hearts; QKI + PUM2 act as translational repressors, >21% target overlap; siQKI/siPUM2 blocks TGFβ1-driven ACTA2+ myofibroblast transition and MMP2 secretion (Chothani2019)
- Other fibrosis RBPs: CELF2, KHSRP, MBNL2, LARP4, DDX24 — all show unidirectional ΔTE bias (repressor vs activator) (Chothani2019)
- Open: most translationally regulated genes in cardiac fibrosis cannot be discovered by RNA-seq alone — delta-te predictions must be validated on translatome (Ribo-seq), not on bulk RNA

## Ribosome-Density / Polysome TE Measurement (Ho2020)
- Definition: TE = polysome mRNA abundance / (free + monosome mRNA abundance); steady-state mRNA = sum across all fractions
- MATRIX platform: mass-spec analysis of active translation factors via ribosome density fractionation + isotopic labeling; pSILAC with R10/K8 heavy labels preferentially tags de novo peptides so existing machinery can be quantified cleanly
- Monosome fractions contaminated by NMD factors + NMD targets → polysome/monosome used as secondary readout to control for initiation-specialist vs NMD artifact
- TMT-pSILAC: multiplexed protein-output measurement; regulatory threshold 0.15× difference validated against immunoblot
- ~30% of cellular mRNAs exhibit hypoxia-enhanced TE (Class III); ~72% of Class III proteins depend on top-5 hypoxia-adaptive RBPs
- Only ~10% of Class III proteins (51/492) correspond to documented HIF transcriptional targets → 90% of hypoxia-protein induction is post-transcriptional/translational
- Caveat: monosome pool mixes initiation-specialist factors + NMD surveillance; any TE model using monosome-level ribo-density must beware NMD contamination
- Caveat: TMT range-compression; 0.15× threshold needs orthogonal validation

## Visualization Tools
- RiboPlotR (R package): plots P-sites + GTF for a given gene
- Trips-Viz: transcriptome browser showing triplet periodicity + start/stop codons in all 3 frames

## Downstream Use (Ellison2025)
- (Ellison2025) downstream uses Chothani2022 smORF Atlas: 1,798 nuORFs on lncRNAs (subset of 1,652 in Chothani2022 +gap), 5,308 uORFs, 807 nuORFs, 1,652 dORFs — numbers quoted from the thesis are slightly inconsistent with Chothani2022 and should be verified via the source atlas rather than the MRes
- (Ellison2025) relevant technical note: short ORF / SEP predictions routinely fail AlphaFold (≥16 aa requirement) and IUPred2A (≥30 aa); structure-based validation of smORFs is not yet tractable; delta-te should not rely on structural filters when designing sub-30-aa peptides
- Caveat: Ellison2025 is an MRes dissertation (Rackham, Big Data Biology 2025), not peer-reviewed; filename "Mahmood_2021_Algorithms" appears to be a manifest mismatch — flag for paper-sync

## Assumptions and Failure Modes
- Requires high-quality Ribo-seq input; low periodicity degrades all three metrics simultaneously
- Per-sample cutoff 60% periodicity is the noise floor
- Approach assumes pooling is acceptable; not designed for condition-specific or differential TE
- PIF/Uniformity blind to ribosome drop-off quality; Drop-off compensates but unavailable for short 3'UTR
- Alternative start codons (non-AUG) and alternative stops supported in principle (illustrative figures use AUG/UGA only)
- Weak Ribo-seq signal alone is not conclusive — short regions undersampled; non-ribosomal background (Tjeldnes2021; Xu et al 2018)
- Overlapping ORFs (uoORFs, doORFs, intORFs) are systematically under-represented in Primary sets because frame-mixing confounds PIF/Uniformity (Chothani2025 Fig. 2c, Supplementary Fig. 3d,e)
- Longer ncORFs under-represented in Primary set (length-dependent reduction in both PIF and Uniformity) (Chothani2025)
- ncORFs listed in ≥1 study but not Comprehensive filter — may still be translated (low expression, non-body-map cell types); 1,744 ncORFs were excluded during v45 build for overlapping annotated CDS in-frame or pseudogene; 49 v35 ncORFs reclassified as incomplete-CDS (now full CDS in GENCODE v45)
- Pseudogene exclusion in v45 was pragmatic — many pseudogenes are translated; some original studies allowed multi-mappers (Chothani2025 Methods caveat)
- Tryptic MS under-detects short, transmembrane, and unstable ncORF products; HLA-I over-represents ncORFs likely due to BAG6-mediated proteasomal degradation and ribosome-QC pathway sampling (Deutsch2024 Discussion)
- Non-AUG start sites may be assigned incorrectly; non-AUG-permissive tools differ from AUG-only tools → start-codon calls non-portable (Chothani2025 Methods)
- Catalog disagreement (<10% 3-way overlap by stop-site) → consensus recommendation: pool data, reprocess uniformly, apply translation-signature QC (Chothani2023)

## Relevance to delta-te
- NOT a deltaTE (differential TE) paper; this is smORF translation-evidence scoring
- Useful ingredients for TE label construction: per-sample periodicity QC (≥60%), per-cell-type minimum P-site depth (≥50M), CDS-in-frame filtering, codon-level in-frame quantification logic
- Orthogonal to delta-te: certifies whether an ORF is translated at all, not how much translation changes with condition
- Delta-te generative smORF designs can be validated independently of Ribo-seq via HLA-I immunopeptidomics (Ellison2025, Deutsch2024)
- Delta-te should not rely on structural filters (AlphaFold ≥16 aa, IUPred2A ≥30 aa) when designing sub-30-aa peptides (Ellison2025)
