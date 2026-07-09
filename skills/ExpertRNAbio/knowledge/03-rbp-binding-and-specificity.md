# 03 - RBP Binding and Specificity

*This section covers RBP binding methodology and specificity catalogs. Part 3 of 10.*

## Methodology catalog

### eCLIP (VanNostrand2020)
- 254 nm UV crosslink, 400 mJ/cm², 20M cells/aliquot; antibody + Dynabeads overnight 4 °C; 2% lysate saved as size-matched paired input (SMInput); FastAP + T4 PNK dephos; 3' RNA adapter (T4 RNA ligase); AffinityScript RT; ExoSAP-IT; alkaline hydrolysis; 3' DNA adapter; Q5 PCR; HiSeq 2000/2500/4000.
- Peak thresholds: fold-enrichment >=8 vs paired input AND P <= 0.001 AND IDR <= 0.01.
- 57 "blacklist" regions subtracted (adaptor/tRNA fragment artefacts); 844,854 peaks covering 18.5% of mRNA transcriptome, 2.6% of pre-mRNA.
- Annotation priority: tRNA -> miRNA -> CDS -> 3'UTR -> 5'UTR -> 5'SS (+/-100 nt) -> 3'SS -> proximal intron (<=500 nt) -> distal intron -> ncRNA exonic.
- Family-aware mapping for retrotransposons/pseudogenes: bowtie2 -q --sensitive -a -p 3 --no-mixed --reorder; reveals antisense Alu and L1/LINE clusters as dominant landscape.
- Alignment tools: TopHat 2.0.8 + Bowtie2 2.1.0 and STAR 2.4.0; GRCh37/GENCODE v19 primary, GRCh38/GENCODE v24 secondary; RSEM 1.2.23 + Cufflinks 2.0.2; sample Pearson r >= 0.9 required.
- QC failure rates: 488 experiments attempted; 400 (82%) successful IP; 51/270 K562 and 37/218 HepG2 failed (~19%/17%); 15 adaptor-only libs dropped; 36 dropped by a-eCT (accurate extrapolated cycles, 1.84-fold/cycle) cutoff; 349 datasets retained.
- Downsampling: peaks robust at standard depth even for TPM < 1.
- Saturation: only 5,214 genes are both bound (eCLIP peak) AND responsive to KD of same RBP -> most KD-responsive changes are indirect.

### iCLIP (Hauer2015 cited by VanNostrand2020)
- Flagged for crosslink bias producing G/GC/GU-rich kmer artefacts.

### PAR-CLIP / HITS-CLIP (Hafner; Licatalosi/Weyn-Vanhentenryck cited)
- Part of the G/U-enrichment bias consensus across in vivo crosslinking methods.

### HTR-SELEX (Jolma2020)
- RBD or full-length RBPs expressed in E. coli as TRX-His6-SBP fusions (Rosetta P3 DE LysS, autoinduction); 40-nt random library ~10^12 molecules; upper info bound ~40 bits.
- Binding buffer: 50 mM NaCl, 1 mM MgCl2, 0.5 mM EDTA, 4% glycerol, 50 mM Tris pH 7.5; 200 ng protein : 1 ug RNA (1:5 molar); 15 min 37 °C + 15 min RT; HIS-tag paramagnetic capture; 3-4 cycles.
- Illumina HiSeq 2000 55-bp SR; motif derivation via Autoseed (Nitta 2015) modified for transcribed strand.
- Collection: 819 full-length from ORFeome 3.1/8.1 + 293 RBD constructs covering 156 RBPs; 942 unique proteins; yielded 145 binding models for 86 RBPs (66 replicated).
- Success: 22% for canonical RBDs, 1.3% for non-canonical -> strong bias against ucRBPs.
- Median motif width 10 nt; median information 10 bits. New motifs for 38 RBPs not in cisBP-RNA or RBNS.
- Data: ENA PRJEB25907; code github.com/zhjilin/rmap.

### RNAcompete (Ray2023)
- Custom Agilent 244K array, 241,399 probes 30-41 nt; de Bruijn order-11, split Set A/Set B each with >=155 copies of each 7mer (GCTCTTC, CGAGAAG removed = SapI site).
- Pulldown: 20 pmol GST-RBP + 1.5 nmol RNA in binding buffer (20 mM HEPES 7.8, 80 mM KCl, 20 mM NaCl, 10% glycerol, 2 mM DTT, 0.1 ug/uL BSA); 20 uL glutathione Sepharose 4B, 30 min 4 °C; Cy3/Cy5 Kreatech ULS label; Tecan HS4800 Pro hybridisation 20 h 42 °C.
- Automated classifier: logistic regression L1 on 471 manually-labelled prior runs; AUROC 0.99 on held-out; pass threshold LR >= 0.65, fail <= 0.35.
- Output (ucRBP panel): only 34/558 (6.1%) ucRBP experiments "successful" automatically vs 57% for conventional RBPs in parallel.

### RNA Bind-n-Seq / RBNS (VanNostrand2020; Dominguez2018)
- SBP-tagged recombinant RBP + flanking-adaptor RNA; random 20/40-nt pool; typical concentrations 5-1,300 nM; 10-20M reads per pulldown concentration.
- R value = kmer freq in pulldown / kmer freq in input; highest-R pulldown used; Z-score from mean +/- SD across kmers.
- Motif logos: iterative 5mer masking until Z < 3; pseudo 25%/base padding; top 5mer weighted by (R-1); logos validated on independent halves.
- 78 RBPs profiled; 37 fit a single 5mer cluster, 32 need two motifs, 9 need >=3.

## RBP motif catalogs

### Van Nostrand 150-RBP ENCODE eCLIP (VanNostrand2020)
- Total ENCODE resource: 1,223 replicated datasets across 356 RBPs in K562 + HepG2; integration of 5 assays.
- eCLIP: 223 high-quality profiles covering 150 RBPs (120 K562, 103 HepG2; 73 in both).
- KD-RNA-seq: 472 profiles, 263 RBPs (235 K562 + 237 HepG2; 209 in both); shRNA (TRC collection) + CRISPR.
- ChIP-seq: 37 RBPs (30 HepG2, 33 K562); 792,007 peaks covering 3.8% of genome.
- Immunofluorescence: 274 RBPs in HepG2 + 268 in HeLa with 12 organelle markers; 217,412 images (RBP Image Database).
- 5,606 multi-copy transcripts tracked (rRNA pseudogenes, 606 tRNAs from GtRNAdb, 705 RepBase elements, 501 60mer simple repeats).
- 57% of surveyed RBPs have canonical RBDs; 83 (23%) have no verified human RNA function; 98 (28%) annotated as splicing regulators.
- Binding-landscape clustering: 6 RNA-type clusters by peak region distribution; 17 t-SNE clusters (MATLAB, correlation distance, perplexity=10, DBSCAN eps=3).

### Jolma PWMs / HTR-SELEX (Jolma2020)
- 145 binding models for 86 RBPs.
- 69% (59/86) recognise linear motifs; 31% (27/86) at least one structured stem-loop motif; 15 exclusively structured, 12 both.
- Stem-loop model (SLM): median stem 5 bp, loop 3-15 nt (median 11); adds avg 4.2 bits of information beyond PWM.
- 41/86 RBPs bind multiple distinct motifs (47%) - much higher than dsDNA TFs; LARP6 binds linear, dimer, internal-loop, and stem-loop motifs.
- 31% bind as direct repeats (27/86; median gap 5 nt); 15/27 have multiple RBDs, 12/27 single RBD (suggests homodimerisation).
- Dinucleotide bias: GG, GU, UG, UU enriched (2.75x, P < 0.00225); consistent with RBNS (Dominguez2018).
- Splice-site enrichment: ZRANB2 (known) + ZC3H12A/B/C (novel) motifs at 5'SS (ZC3H12 motif resembles canonical donor ag|GU[g/a]agu); QKI, ELAVL1, DAZL, CELF1, BOLL enriched at 3'SS region.
- ZC3H12B crystal (3.3 A, PDB 6SJD): RNA bound by PIN RNase domain, NOT the annotated C3H1 ZnF; horseshoe backbone, one Mg2+; G13/G14 via Asp244 H-bonds; G17 via Arg301/Asp302.
- MEX3B motifs enriched in type-I interferon signalling genes.
- TARDBP HTR-SELEX motif outperforms shorter RNAcompete motif (Supplemental Fig S20).
- KH and HEXIM bind linear only. RRM, CSD, ZnF, La-domain bind both modalities.

### Ray non-canonical / ucRBP RNAcompete (Ray2023)
- Panel: 492 full-length ucRBPs (Baltz2012 + Castello2012 interactome capture minus RRM/KH/CCCH-zf/Pumilio; <=600 aa); GST-tagged; E. coli C41.
- Only 23 sequence-specific ucRBPs recovered across 3 classes:
  1. Ribosomal proteins (8): NHP2L1 + 7 others.
  2. Known RNA-binders w/ limited prior motif info (10): NUDT21 (UGUA), SERBP1, CNBP (G-rich/G-quadruplex), ZRANB2, SLBP (stem-loop), IFIT2 (A/U-rich), LSM6, NUDT16L1, RPL22.
  3. Novel (5): PEG10, PURA (GA-rich), SSBP1 (AUG-core), ILF2 (GC-rich), and others.
- Mapped 7 RBD types: HABP4 (SERBP1), Nudix hydrolase (NUDT21), L7Ae (NHP2L1), RanBP2-zf (ZRANB2), CCHC-zf (PEG10, CNBP), TPR (IFIT2), plus CCCH-zf controls.
- CCHC-zf proposed as 4th canonical sequence-specific RBD class (7/25 human CCHC-zf proteins yield distinct primary motifs); CPSF4 + RBBP6 both bind U-rich pre-mRNA CPA sites.
- HABP4: only close mouse (Serbp1, 98%) and zebrafish (serbp1a 63%, serbp1b 72%) orthologs yield motifs; <50% identity homologs fail.
- RanBP2-zf: only EWSR1 (59% identity to ZRANB2 ZnF1) matches.
- L7Ae and Nudix: derived RNA-binding has emerged multiple times in lineage (12% identity still can bind).
- TPR: only IFIT2 among 11 tested.

## Structural preferences (sequence-only vs stem-loop)

- Linear-only RBPs: 69% (59/86) in HTR-SELEX; KH and HEXIM domain families only bind linear (Jolma2020).
- Stem-loop preferring RBPs: 31% (27/86) bind at least one structured motif; 15/86 exclusively structured (Jolma2020). Examples include SLBP (histone stem-loop, confirmed in Ray2023) and Vts1p (SAM-domain hairpin, partially recovered by RNAcompete despite structure-agnostic pool).
- Both modalities (linear + stem-loop): RRM, CSD, ZnF, La-domain families (Jolma2020).
- RBNS+eCLIP peaks flank RBP-repressed exons with ~25% stronger |dPSI| on KD than RBNS- peaks (upstream intron, exon, downstream intron regions); effect smaller for RBP-activated exons (VanNostrand2020).
- Cross-RBP concordance checks used: KHDRBS2/KHDRBS1, PABPN1/PABPN1L, PTBP1/PTBP3, PUM2/PUM1, RBM15/RBM15B (VanNostrand2020).

## RBNS vs eCLIP concordance (VanNostrand2020)

- Significant 5mer overlap RBNS <-> eCLIP in 15/23 RBPs (hypergeometric P < 0.05).
- For 18/21 RBPs, RBNS motifs explain more of matched-RBP eCLIP peaks than of same-class off-target peaks.
- Top RBNS 5mer explains >= 30% of peaks for: SRSF9, TRA2A, RBFOX2, PTBP3, TIA1, HNRNPC.
- For 10/23 RBPs, top-5 RBNS 5mers cover < 50% of peaks -> implicates structure, extended elements, or protein cofactors.

## Cell-type conservation (K562 vs HepG2) (VanNostrand2020)

- RBFOX2 eCLIP peaks HepG2 -> K562 average 6.2x enriched in second cell type when target-gene expression fold-diff <= 5.
- Across 73 RBPs in both lines: peaks at unchanging/moderate-expression genes mostly >=4-fold preserved.
- 46.3% of "not-enriched" peaks fall in cell-type-specific genes.
- Conclusion: peak discrepancies are driven by cell-type expression, NOT differential binding -> supports treating RBP motifs as invariant features with cell-type as conditioning (delta-te encoding).

## Artifact / noise warnings (FLAG PROMINENTLY)

- **eCLIP G/GC-rich kmer artefact (Ray2023, citing Kuret2022; VanNostrand2020 citing Hauer2015)**: "eCLIP-only" G/GC/GU-rich kmers likely reflect co-purified interactors or crosslink bias, NOT true sequence specificity.
- 5mer correlation clustering (Ray2023 PRIESSTESS re-analysis of 31 ucRBP eCLIP experiments, 26 RBPs): one giant cluster contains most ucRBPs + many conventional RBPs, dominated by GAAGA/GAGGA/GGAGG or G-rich kmers - matches Kuret2022 artefact signature.
- Only 17/31 eCLIP re-analyses yielded any motif at all; long-motif (7-12 nt) setting did not outperform short (4-6 nt), paired t-test P = 0.73 (Ray2023).
- Exception validating approach: SUB1 clusters with CSTF2 (top 5mer GUGUG, peaks at CPA sites, median 0-3 nt to CPA) because SUB1 co-purifies with CSTF2 - artefact explanation supported by orthogonal data (Ray2023).
- SLBP and NIP7 only recovered long structured motifs in eCLIP re-analysis - SLBP stem-loop, NIP7 mirrors partner NHP2L1 internal loop (Ray2023).
- 57 "blacklist" regions subtracted in ENCODE eCLIP (adaptor/tRNA fragment artefacts) (VanNostrand2020).
- Method consensus on G/U enrichment bias across RBNS, HTR-SELEX, RNAcompete, eCLIP, PAR-CLIP, HITS-CLIP, iCLIP (Dominguez2018; Jolma2020; Ray2023; VanNostrand2020; Hafner; Licatalosi; Hauer2015).

## ucRBP / terminology proposal (Ray2023)

- Most ucRBPs are NOT sequence-specific. Conjecture: they behave like "chromatin factors" - high abundance + IDR-mediated non-specific association.
- Protein-abundance profile: ucRBPs skew to top decile of HeLa proteome; 84% of top-10% abundant proteins appear in interactome captures.
- IDRs (MobiDB-lite) enriched in captured proteins: P = 3.0e-8 (9.3% increase); mean IDR length +63.8% (P = 2.6e-27).
- Proposed terminology:
  - "RBP" reserved for sequence/structure-specific binders.
  - "nsRBP" = non-specific RNA-binding protein.
  - "RNA-associated protein" = no intrinsic binding, only in-cell association.

## Cross-paper conflicts

- **Mono- vs multi-motif RBPs**: VanNostrand RBNS reports 37/78 RBPs (47%) fit single motif; Jolma HTR-SELEX reports 41/86 (47%) bind multiple motifs. Likely due to HTR-SELEX's longer info-content capture vs RBNS 5mer ceiling (VanNostrand2020; Jolma2020).
- **Structure coverage**: Jolma finds 31% of RBPs bind structured stem-loops; RNAcompete pool is not designed for structure but still detects Vts1p hairpin and SLBP stem-loop -> partial agreement but coverage differs (Jolma2020; Ray2023).
- **ucRBP status**: ENCODE treats many ucRBPs as RBPs; Ray argues most ucRBPs lack sequence specificity and recommends renaming. VanNostrand's ChIP+eCLIP integration partially vindicates some (e.g., POLR2G, GTF2F1 interact with chromatin) (VanNostrand2020; Ray2023).
- **Agreement**: Cross-cell-type peaks preserved when expression is matched (VanNostrand2020) -> cell-type acts as modifier of where binding occurs, not what an RBP binds.
