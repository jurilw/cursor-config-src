This section covers uORFs, classes, reinitiation rules, and architecture. Part 3 of 10. Stress-responsive / ISR-coupled uORF logic in Part 4.

## Prevalence and Global Effect
- ~50% of mammalian mRNAs contain uORFs; sizable fraction translated per ribosome profiling
- Up to 49% of the mammalian transcriptome — and essentially all stress-induced mRNAs — are eIF2α-phosphorylation-regulated via uORFs (Robichaud2018)
- Translated uORFs are pervasive in eukaryotic mRNAs (Ingolia 2009/2011; Chew 2016; Johnstone 2016; Chothani 2022)
- 5′UTR ribosome footprints were one of the most striking findings in first yeast/mammalian Ribo-seq datasets (Ingolia2018)
- Translated uORFs are widespread across transcriptome, not limited to canonical phospho-eIF2α-induced genes (ATF4, CHOP) (Ingolia2018; Johnstone 2016; Andreev 2015)
- AUG-initiated uORFs occur BELOW chance frequency, biased to POOR Kozak context, associated with below-average downstream TE, show evolutionary conservation → globally throttle translation
- Non-AUG uORFs lack these signatures
- uORF depletion in the 100 bp immediately upstream of CDS (Chew2016) — closer uORFs are more repressive and selected against
- Vast majority of uORFs detected by ribo-seq are likely passive inhibitory (not condition-regulated)
- Inhibition primarily because reinitiation is generally inefficient
- Termination at uORF stop can trigger NMD-like mRNA destabilization, amplifying inhibition
- Active uORF translation reduces downstream CDS translation by up to 80% (Calvo2009); uORFs are polymorphic among humans (Calvo, Pagliarini, Mootha 2009)
- Gene sets with uORFs have lower protein expression in multiple human tissues (Ye2015)
- uORFs are enriched in oncogenic transcripts; severely hamper canonical start-site selection; selectively derepressed under p-eIF2α (Robichaud2018)

## uORF Biotype Taxonomy (Wieder2024)
- uORF = uAUG + in-frame stop within 5'UTR
- oORF = uAUG with no in-frame stop (in-frame → N-terminal extension/NTE; out-of-frame → terminates in CDS)
- start-stop = uAUG immediately followed by stop (ribosome pausing without peptide, per Tanaka2016, Schleich2017, Rendleman2021)
- uoORF = uORF overlapping CDS (e.g. PIDD1 c11riboseqorf4 171-aa; PSMC5 c17norep146 with dual-frame translation evidence) (Deutsch2024)

## uORF Classes
- Class I (sequence-independent): waylay scanning PICs from the downstream ORF; inhibition scales with uAUG Kozak strength; upstream AUGs tend to be near-cognates or weak-context to permit leaky scanning
- Class II (peptide-dependent stalling): encoded peptide stalls elongating 80S at/near uORF stop → roadblock to PICs that leaky-scanned the uAUG; modulated by ligands (arginine for yeast CPA1 and N. crassa arg-2; spermidine for AdoMetDC/AMD1)
- Regulatory vs inhibitory distinction: "inhibitory" = passive reduction; "regulatory" = mORF translation responds to stress/metabolite/stringency

## Three uORF Variables Governing mORF Impact (Dever 2023, Fig 1)
1. uORF start codon efficiency (context) → leaky scanning rate
2. uORF length → reinitiation probability
3. Intercistronic distance uORF-stop to mORF-start → time to reacquire TC
- uORF overlapping mORF (stop 3' of mORF start) → ribosomes that translate uORF cannot reach mORF
- Backward scanning after uORF termination is rare/inefficient (Kozak 1987c, 2001)
- Reinitiation efficiency depends on uORF length, sequence, and distance from uORF stop to CDS start (Kozak2002, Dever2002)

## uAUG Kozak / Start Codon Quantitative Effects
- Out-of-frame uAUG in optimal Kozak context → near-complete translation loss (mean 2.4±0.6 vs 9.3±2.4 uAUG-free) (Dvir2013)
- In-frame uAUG permits recovery (N-extended protein, not premature stop) (Dvir2013)
- Upstream non-AUG initiation (CUG, GUG) had minor effect in yeast library (Dvir2013) — consistent with lower initiation efficiency at near-cognate codons
- Near-cognate codons (CUG, GUG, single-base AUG variants) act as functional uORF initiation sites per Ribo-Seq (Chothani2022); dramatically expands potential uTIS count (Andreev2022)
- Translated uORFs show strong bias toward ATG followed by CTG; purely sequence-derived candidates show uniform start-codon distribution (Tjeldnes2021)
- Synthetic 5'UTR design implication: mutate out all AUG triplets from random sequences to prevent uORF creation (Cao2021)
- Synthetic uORFs tune expression predictably (Ferreira 2013, via Leppek)

## Reinitiation Mechanism
- Steps post-uORF stop: termination + 60S dissociation (ABCE1) → retain 40S on mRNA → reacquire Met-tRNAi (TC) + eIFs → resume scan → initiate at mORF
- eIF3/eIF4G retention on post-term 40S keeps it mRNA-bound; 40S migrates, acquires TC, reinitiates
- Accessory reinitiation factors: eIF3 subunits (widespread); ligatin/eIF2D; MCT-1; DENR (alternative Met-tRNAi reloading pathway)

## Quantitative Reinitiation Rules — Distance
- Mammalian (Kozak 1987c): reinitiation <10% when intercistronic distance <11 nt; ~70% when ≥79 nt
- Yeast: increasing distance 50 → 100 nt doubled reporter expression (Grant 1994)
- Mechanism: time-dependent reacquisition of TC by post-term 40S as it slides
- Dosage-sensitive genes: stop codon of uORF closest to CDS is further upstream in LoF-intolerant genes (99 bp vs 77 bp, Wilcoxon P=1.3e-4; Wieder2024) → larger potential reinitiation window

## Quantitative Reinitiation Rules — Length
- uORF length inversely correlates with reinitiation efficiency
- HIV tat uORF (Luukkonen 1995): 28 codons → ~50% inhibition; 40 codons → reinitiation eliminated
- HBV mRNA mutant (Hwang Su 1998): 13 codons no inhibition; 19 codons ~50%; 29 codons ~80%
- Rabbit reticulocyte (Kozak 2001): 3-13 codons no effect; 33 codons → 3-fold drop
- Yeast (Rajkowitsch 2004): 13 → 35 codons → 65-95% inhibition of mORF
- General rule: >40 codons severely impairs reinitiation
- Short uORF length also facilitates eIF3 retention during translation
- Inverse length/reinitiation relationship corroborated by population-genetics sequence constraint in uORFs (Whiffin2020; Chothani2025 discussion)

## Mechanistic Basis for Length Effect
- Time-dependent loss of eIFs during elongation
- eIF3 dissociates from elongating ribosomes with half-life ~12 translated codons (Bohlen 2020a); stays associated at ORF starts (Bohlen, Lin, Wagner 2020)
- eIF3-uORF association decreases with uORF length (Mohammad 2017)
- Slow elongation exacerbates uORF inhibition: structured pseudoknot, rare codons, stalling peptides; confirmed by CCA-adding enzyme Cca1 mutation (Rajkowitsch 2004); Pro CCG codon near uORF stop slows decoding/peptide release (Doerfel 2015)

## Reinitiation-Promoting Elements (RPEs)
- Short uORF length alone is not sufficient; cis-elements upstream/downstream facilitate reinitiation
- TURBS (calicivirus): base-pairs with 18S rRNA (Shine-Dalgarno-like) enabling reinitiation after longer uORFs
- GCN4 has 4 RPEs upstream of uORF1 (Grant 1995); RPE(ii) and RPE(iv) form SLs; plus RPE(v) upstream of uORF2
- AU-rich element (consensus AU1-2A/UUAU2) immediately downstream of uORF1 promotes reinitiation (Miller Hinnebusch 1989; Grant Hinnebusch 1994)
- RPEs interact with eIF3a/Tif32 NTD at 40S exit channel to retain post-term 40S (Szamecz 2008; Munzarova 2011; Gunisova Valasek 2014; Mohammad 2017)
- Lengthening uORF1 by 2 codons places RPEs beyond eIF3a-NTD reach; 5 codons causes eIF3 dissociation during elongation
- Selective ribo-profiling: high 40S:eIF3 and 40S:eIF2 occupancy at GCN4 uORF1/uORF2 (reinitiation-competent) but not uORF3/uORF4 (Wagner 2020)
- ATF4 has similar upstream/downstream sequences promoting reinitiation, possibly via eIF3h (Hronova 2017)

## Recycling-Factor Dependence at uORF Stop
- Antepenultimate/penultimate codon identity modulates DENR/MCT-1/eIF2D requirement (codon-context dependent in mammals)
- ATF4 uORF1 antepenultimate GCG Ala codon confers DENR/MCT-1 dependence for reinitiation under eIF2α-P (Bohlen 2020b)

## Stress / ISR-Coupled uORF Targets (bridge to Part 4)
- Canonical uORF-containing ISR targets: ATF4, CHOP, BiP, GADD34 — translationally upregulated when p-eIF2α suppresses global initiation (Robichaud2018, Tahmasebi2019)
- Ribo-seq confirms ATF4/CHOP uORF translation but many similar targets lack detected 5′UTR occupancy — open question (Ingolia2018)
- MDM2 mRNA: alternative TSS downstream of two inhibitory uORFs boosts MDM2 translation → p53 inhibition (Robichaud2018)
- eIF5 and 5MP1/5MP2 (eIF5-mimic proteins) overexpressed → mimic p-eIF2α, reduce global translation, enhance uORF-driven ATF4; drives fibrosarcoma / salivary mucoepidermoid carcinoma (Robichaud2018)
- Stem-cell logic: low p-eIF2α-dependent global translation enables selective translation of pluripotency factors (Myc, Nanog uORFs) (Tahmasebi2019)
- CAT1 mRNA: uORF translation unfolds inhibitory 5'UTR structure → switches to active IRES under amino-acid starvation (Leppek2017 ref 124)
- VEGFA uORF translation suppresses downstream IRES (Leppek2017)

## uORF Translation Levels and Homodirectional TE (Chothani)
- uORF translation levels comparable to annotated CDS: uORF mean Ribo-seq TPM 0.897 in fibroblasts vs. ~0.9 for Ensembl-ORFs; dORF mean 0.425; nuORF mean 0.414 (uORF>dORF p=1.1e-97; uORF>nuORF p=4.6e-55) (Chothani2022 Fig. 3B)
- TE distributions: uORFs ≈ canonical ORFs; dORFs significantly lower TE; nuORFs nearly comparable (Chothani2022, Chothani2023)
- uORF–main-ORF ΔTE is predominantly HOMODIRECTIONAL, not repressive: 91.55% of differential-TE uORF/mORF pairs change same direction (fibroblasts vs background); 92.31% same-direction in TGFB1-stimulated cardiac-fibroblast time series (0 → 45 min / 2 h / 6 h / 24 h) (Chothani2022 Fig. 4B, 4E)
- Homodirectional pattern replicated in brain, heart, kidney, HCAEC (Chothani2022 Fig. S10); fibrosis (Chothani2019 Circulation); glioblastoma; dilated cardiomyopathy (Chothani2023)
- Translationally regulated genes strongly enriched for uORF presence (χ² p=8.62e-89 fibroblasts vs background; p=8.99e-52 TGFB1 24h vs baseline) (Chothani2022)
- Deleting start codons of peptide-forming uORFs only minimally increases main-CDS expression in some cases → non-repressive uORF function (Chen2020 via Chothani2023)
- Classic repressive ATF4 uORF still exemplar — Primary set includes 3-codon ATF4 uORF c22riboseqorf449 (Chothani2025)
- Homodirectionality does not exclude repressive function in specific contexts (Chothani2022 limitations)
- Polly-context tension: classic Calvo2009 says uORFs repress; recent Ribo-Seq says uORF translation positively correlates with CDS translation — may be artefact of correlated expression, not causal activation

## uORF Peptides as Bona Fide Proteins (Deutsch2024; smORFs)
- Some uORFs encode detectable peptides (SEPs/smORFs) — "purely cis-regulatory" framing is incomplete
- PIDD1 uoORF c11riboseqorf4 (171 aa): 8 "excellent" tryptic peptides, no proteome overlap; now annotated ENSG00000293685 by GENCODE (Deutsch2024 Fig. 6a)
- PSMC5 uoORF c17norep146: Ribo-seq in uoORF frame exceeds CDS translation; 8 distinct HLA-I peptides across 22 datasets covering 85% of uoORF frame → dual-frame translation (Deutsch2024 Fig. 6b)

## Ribosome-Profiling Caveats for uORFs
- Ribo-seq overestimates uORF TEs especially for near-cognate uORFs under stress
- Stop-codon readthrough example: GCN4 uORF4 has TAA-C stop context → >30% stop readthrough (vs uORF3 TAG-A) — functionally lengthens uORF4
- Ribo-Seq uORF sets are temporally / stress-condition dependent; stress-induced uORF usage (e.g. ATF4-type) not fully captured in steady-state datasets
- Alternative TSS isoforms include/exclude uORFs; extreme case: long upstream regions with many uORFs → unproductive transcript isoforms (Ingolia2018)

## uORF-Prediction Pipelines
- ORFik (zebrafish): stage-specific 5′UTRs (CAGE-defined) searched for ATG + near-cognate starts; random-forest trained on CDS (positive) vs 3′UTR (negative) with ORFik-computed features (Tjeldnes2021)
- Yield: 8191 unique translated uORFs across 3 developmental stages (12hpf: 4042; 24hpf: 2178; 48hpf: 2676); only 133 translated in all stages (Tjeldnes2021)
- Classifier used CDS-like features, not start-codon sequence itself — convergent start-codon bias is evidence of real translation signal (Tjeldnes2021)
- Caveat: CDS-trained classifier is conservative for uORFs (short, weakly translated); tuning training set improves sensitivity (Tjeldnes2021)
- RPFdb v3.0 uses RibORF v2.0 for ORF detection — automated QC, 3-nt periodicity, A-site corrected reads (Wang2024)
- Consensus Ribo-seq ORF set per species by merging RibORF calls across conditions (Wang2024, Mudge 2022)

## Modeling Features (for delta-te)
- Start codon identity (AUG vs near-cognate CUG/GUG etc.)
- 10-nt Kozak context (-6 to +4), with -3 purine and +4 G
- uORF length in codons (critical thresholds ~13, ~28, ~40)
- Intercistronic distance (thresholds ~11, ~79 nt; dosage-sensitive gene mean 99 nt vs 77 nt)
- Overlap with mORF (oORF / uoORF / CDS elongation vs contained uORF)
- Start-stop (uAUG immediately followed by stop) as distinct biotype
- Downstream SL at +15 nt from start
- Stalling motifs within uORF: Pro/CCG, PPG, PPW, MAGDIS-like peptides, rare codons, pseudoknots
- RPE-like upstream cis elements for eIF3 retention
- AU-rich downstream elements
- RiboNN variant analysis (uAUG-creating variants): oORFs & CDS elongations > uORFs in effect size; uAUGs within 50 nt of CDS greater effect; strong Kozak > moderate > weak
- Consider homodirectional TE baseline (Chothani2022) when modelling uORF→mORF ΔTE coupling
