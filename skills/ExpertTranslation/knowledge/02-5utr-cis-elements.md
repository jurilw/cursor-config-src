This section covers 5'UTR cis-elements (Kozak, length, structure, TISU, IRES, G-quadruplexes, m6A). Part 2 of 10. uORF elements split into Part 3.

## Kozak Context
- Mammalian consensus: 5'-(A/G)CCAUGG-3' (extended: 5'-GCCACCAUGG-3'); purine at -3 and G at +4 are dominant conserved determinants across organisms (Kozak 1986b, 1987a,b; Noderer 2014; Hernandez 2019)
- Mammalian Kozak consensus alternate notation: GCCRCCAUGG where R = purine (Leppek2017); Kozak 1987 NAR survey of 699 vertebrate mRNAs is foundational
- Weak Kozak → leaky scanning → production of N-terminally extended isoforms when uAUG is in-frame with downstream AUG (often targets longer isoform to a distinct compartment)
- AUG within ~32 nt of 5' cap inefficiently used (Kozak 1991a)
- Typical initiation at 5'-most AUG; weak context or high global stringency → leaky scan to downstream AUG
- Kozak mechanism: -3 purine interacts with eIF2α in 43S PIC (Dvir2013)
- Yeast Kozak-equivalent preferences (Dvir2013, RPL8A 5'UTR, 2,041 variants at positions -10 to -1):
  - -3 purine (A/G) strongly favoured: p<10^-81, expression 8.5±2.2 → 10.5±1.8 with -3 purine vs pyrimidine (modest magnitude vs mammals)
  - Top-10% expressers: adenine enrichment (p<10^-14) and cytosine depletion (p<10^-8) at positions -1, -2, -3
  - Bottom-10%: pyrimidine at -3 (p<10^-3), guanine at -2 (p<10^-5), cytosine at -1 (p<10^-4)
  - Adenine at -1 alone (without -3 purine) increases protein (p<10^-29)
  - -3 purine combined with A at -4/-2/-1 further boosts expression (p<10^-20)
  - Genome-wide yeast high-ribosome-density genes (top 10%, n=530) show weaker but similar -3 A enrichment
  - Positions -3 to -1 alone explain R²=0.29 of expression variation in the library
- Kozak strength in yeast has smaller magnitude effect than in mammals (modest purine-3 boost vs dramatic mammalian effect) — parameter transferability across species imperfect (Dvir2013)
- Hexameric TIS (-6 to -1) design rules (Petersen2018):
  - Library: randomized NNNNNN immediately 5' of ORF start; yeGFP reporter in S. cerevisiae under 3 promoters (REV1 weak, RPL18B medium, TEF1 strong); library coverage 42%/53%/21% of 4^6=4096 hexamers
  - Dynamic range: ~2 (REV1) / >3 (RPL18B) / >4 (TEF1) orders of magnitude in yeGFP
  - No library variant exceeded PGK1-derived reference hexamer AAAACA
  - 8 TIS sequences spanning ~10-fold range: TIS1 TGATAT (weakest), TIS2 CGACTT, TIS3 ACGTTC, TIS4 GGGGGT, TIS5 TAGGTT, TIS6 AGGACA, TIS7 TGTGAA, TIS8 TCGGTC (strongest), TIS11 GCCACC (mammalian consensus reference)
  - 5 of 5 strongest TISs have purine at -3 (Noderer2014 motif RYMRMVAUGGC)
  - Context-independence: 32 designs (8 TIS × {TEF1, ADH2} × {yeGFP, mKate2, ymUkG1} × {glucose, ethanol}); R²=0.75–0.98 across conditions (TEF1 vs ADH2 R²=0.90; glucose vs ethanol R²=0.98)
  - Cross-chassis transfer (yeast→CHO): TIS8 TCGGTC drove meGFP ~50% stronger than mammalian consensus TIS11 GCCACC in CHO; yeast vs CHO R²=0.98
  - MFE at -15 to +50 vs TIS strength: no significant correlation (R²=3.0e-3, P=0.77) — hexamer effects not explained by local folding
  - Application: TIS1/5/8 at ERG9 and crtE branch point → up to 16-fold β-carotene changes, 50% growth-rate differences
  - Caveat: yeGFP and mammalian GFP lack G at +4 (part of Kozak) → identified TISs may not transfer to +4-G ORFs
- Mammalian-cell assumption in Cao2021: pVAX1 vector already carries strong Kozak; synthetic enhancement varied only 100 bp upstream → orthogonal to Kozak strength

## 5'UTR Length Effects
- Very short 5'UTR (< ~20 nt): detrimental; evokes leaky scanning; yeast genome-wide: short 5'UTRs → below-average TE
- Short 5'UTRs enable N-terminal isoform diversity via leaky scanning
- Scanning PIC is highly processive: extending yeast 5'UTR did not reduce TE (Sonenberg)
- Median 5'UTR length: humans 218 nt; budding yeast 53 nt; vertebrate range 53–218 nt median; individual genes span "a few to thousands of bp" (Leppek2017)
- 5'UTR length expanded during evolution (3'UTR expanded more); UTRs are "playground for mRNA evolution" — more accessible than CDS because not coated with translating ribosomes (Leppek2017)
- MANE Select v1 dataset: 18,764 human 5'UTRs; length range 1–3,561 bp; mean 202 bp; median 136 bp; 298 transcripts (1.6%) have no annotated 5'UTR (Wieder2024)
- 5'UTR length vs LoF-intolerance (LOEUF deciles, gnomAD v2.1.1): lowest LOEUF quintile mean = 269 bp vs highest = 162 bp; Wilcoxon P<1e-15; holds after excluding bottom 10% CDS length (Wieder2024)
- Disease-gene 5'UTR length vs all-gene mean 202 bp: DD dominant = 369 bp (P<1e-15); Oncogenes = 260 bp (P=1.5e-5); TSG = 254 bp (P=2.9e-4); haploinsufficient HS = 279 bp (P<1e-15); triplosensitive TS = 253 bp (P<1e-15); DD recessive = 169 bp SHORTER (P=2.7e-8) (Wieder2024)
- FOXF1 counter-example: haploinsufficient DD gene (2nd LOEUF decile), 43-bp 5'UTR → short 5'UTRs can still be dosage-sensitive (Wieder2024)
- Region just upstream of start codon appears less structured in cells (icSHAPE) — may be a general hallmark (Leppek2017)

## TISU (Translation Initiator of Short 5'UTRs)
- Mammalian element allowing cap-dependent but scanning-independent initiation on 5'UTRs as short as 5 nt
- Does NOT require eIF4A; paradoxically REQUIRES eIF1 (which normally blocks cap-proximal AUGs)
- Enriched in mRNAs encoding mitochondrial proteins
- Maintains translation under low-energy stress
- TISU exhibits stronger eIF4E dependence but lower eIF4A dependence (contrasts with long-5'UTR mRNAs) (Robichaud2018)

## 5'UTR Secondary Structure — Inhibitory Effects
- Cap-proximal stem-loop impairs eIF4F loading
- Leader SL of sufficient stability inhibits all scanning-dependent initiation downstream
- DDX3 resolves cap-proximal SLs to enhance eIF4F recruitment
- DHX29 (mammalian) and Ded1 (yeast DDX3 homolog) resolve stable distal structures impeding scanning
- eIF4A requirement scales in direct proportion to degree of 5'UTR secondary structure (mammalian in vitro)
- Yeast Ded1-hyperdependent genes have atypically long and structured 5'UTRs
- In mammals, eIF4A-dependence conferred by long structured 5'UTRs or G-quadruplexes
- mRNA entry channel: 15 nt edge-to-P-site — relevant to SL positioning
- High GC content and strongly negative ΔG of 5'UTR are classical predictors of structure-mediated repression, but global ΔG is a poor predictor because scanning only needs local melting (Leppek2017)
- Counter-example: LINE1 5'UTR is 900 nt, 60% GC, yet translates cap-dependently at a rate similar to β-actin — length × GC alone does not determine TE (Leppek2017)
- Stable 5'UTR hairpins near the cap block 43S loading; IRE (iron-responsive element) is canonical case — single conserved stem-loop near cap of ferritin/ferroportin bound by IRP1/IRP2 under low iron (Leppek2017)
- Cap-proximal hairpins suffice to block 43S; structures deeper in 5'UTR generally impede scanning but can be unwound by eIF4A (Leppek2017)
- Dvir2013 folding-energy correlations (yeast RPL8A library):
  - ΔG of folded region vs expression Spearman ρ = 0.4±0.08 (p<10^-4)
  - Window -15 to +50 (including first ~50 nt of CDS) gives ρ=0.42 (p<10^-86)
  - Ensemble free energy gives ρ=0.43±0.08 — marginally better than single MFE
  - Correlations strongest when window includes first 12-13 bp of CDS; pure 5'UTR windows give ρ=0.09±0.003
  - MFE alone explains R²=0.18 of library variance
  - MFE-protein correlation holds only for moderately/strongly structured range (MFE between -25.66 and -14.8 kcal/mol); flat for least-structured bin
- Genome-wide yeast MFE × ribosome-density correlation: ρ=0.224 for -27 to +23 window (p<10^-38) — smaller magnitude than in mutagenized libraries, suggesting natural 5'UTRs selected to avoid structure (Dvir2013)
- MFE computed with RNAfold (ViennaRNA) at 30°C (Dvir2013); Cao2021 also uses folding energy as feature
- MFE vs LoF-intolerance (Wieder2024, RNAfold ViennaRNA 2.5.1): lowest LOEUF quintile mean MFE = -115 vs highest = -55; Wilcoxon P<1e-15; all-5'UTR average = -78.8 kcal/mol; significant even when restricted to 5'UTRs 100-300 bp
- GC content vs LoF-intolerance: 67.3% (intolerant) vs 59.9% (tolerant); Wilcoxon P<1e-15 (Wieder2024)
- In-cell vs in-vitro structure: transcriptome is LESS structured in vivo; extent of unfolding is ATP-dependent (helicases constantly remodel); RBP occupancy confounds chemical probing interpretation (Leppek2017)
- Oncogenic mRNAs typically carry long, stable, structured 5'UTRs → disproportionately sensitive to eIF4F availability (c-Myc, ODC, cyclins, CDKs) (Robichaud2018)

## 5'UTR Structure — Stimulatory Effects
- Stable SL downstream of start codon (14 nt after weak start, -19 kcal/mol) enhances initiation: increases 40S dwell time, decreases leaky scanning at near-cognate/weak-context AUGs
- Effect distance-sensitive: 8 nt or 32 nt dampened
- Mechanism: SL "parks" PIC over weak start due to 15 nt mRNA channel geometry
- SXL protein binding downstream of msl-2 uORF start enhances uORF initiation (cis scanning impediment, same principle)

## G-Quadruplexes (RG4)
- Specific eIF4A-dependent translational signature in 5'UTRs
- Drive eIF4A-dependent oncogene translation (cancer relevance)
- Note: RiboNN captures only weak RG4 signal, may miss G-quadruplex effects
- RG4 = 2+ stacked G-tetrads, stabilized by K+ (chelated in quartet centre); cytoplasmic K+ is high so RG4s assumed to fold in vivo — but in-cell probing (DMS-seq, icSHAPE) shows most mRNA RG4s are mainly UNFOLDED inside cells (Leppek2017)
- RG4 in 5'UTR typically represses translation in cis (blocks 43S or slows scanning); examples: NRAS proto-oncogene (in vitro); Zic1 in cells; position and stability relative to cap matter (Leppek2017)
- FMRP stabilizes RG4-containing mRNAs (incl. FMR1 itself in CDS), further repressing translation (Leppek2017)
- Some RBPs destabilize RG4 in CDS to promote translation — direction depends on location and partner (Leppek2017)
- RG4 in IRES context: VEGFA IRES RG4 is required for 40S recruitment (in vitro); FGF2 IRES has RG4 of unknown function (Leppek2017)
- 5' GC-rich and G-quadruplex (rG4) 5'UTR sequences enriched in translationally upregulated mRNAs during neurogenesis; DHX36 unwinds rG4s on Gnai2 and (with lncRNA Lockd + eIF3B) on Anp32e for muscle SC regeneration (Harnett2022, Amiri2025-CurrOpin)
- Caveat: RG4 in vitro stability vs in vivo folding disagreement — ΔG-based RG4 features are noisy labels (Leppek2017)
- eIF4A sensitivity interpretation conflict: structural (RG4/length) vs sequence (polypurine) explanations for silvestrol/rocaglamide drug selectivity (Leppek2017)

## eIF4E / eIF4F Selectivity
- Cap-binding eIF4E selects capped mRNAs; stimulates eIF4A to unwind 5'UTR structure
- eIF4E overexpression preferentially stimulates mRNAs with excessive secondary structure → eIF4F is limiting for structured leaders
- mRNAs with structured/long 5'UTRs or high eIF4E dependence are more sensitive to 4E-BP/mTOR regulation (see Part 5)
- Ingolia2018: eIF4A conditional inactivation → profound but fairly uniform reduction in translation; Ded1 inactivation particularly impacts mRNAs with longer/structured 5'UTRs
- eIF4G preferentially binds + promotes translation of yeast mRNAs with oligo(U) tracts in 5'UTRs; eIF4G-dependent transcripts also show reduced translation without Asc1/RACK1 (Ingolia2018)
- In plants, poly(A)-binding proteins interact directly with A-rich motifs in 5'UTRs, promote translation in pattern-triggered immune response (Ingolia2018)
- Rocaglate drugs clamp eIF4A onto polypurine RNA sequences → roadblock to initiation; transcripts with polypurine-rich leaders particularly sensitive; mechanistically distinct from hippuristanol (Ingolia2018)
- CERT (cytosine-enriched regulator of translation) in anti-oxidant mRNAs confers eIF4E-sensitivity (Robichaud2018)

## IRE / IRP (RBP-SL Paradigm)
- Iron Response Element (cap-proximal SL) bound by IRP blocks 43S attachment on ferritin/iron-metabolism mRNAs in iron-deprived cells
- Classical example of RBP-mediated cap-proximal inhibition

## Cap/eIF4F-Independent Initiation
- Unstructured 5'UTR stretches (poxvirus poly(A); TMV Omega leader CAA repeats) bypass m7G cap and eIF4F requirement
- 48S assembly on unstructured 5'UTRs still requires eIF1, eIF1A, TC, and (in mammals) eIF3
- eIF4A accelerates but is dispensable on Omega reporter; unstructured nt may bind directly in 40S mRNA cleft with eIF4A ATP hydrolysis enabling directional scanning
- Yeast carbon-starvation-resistant mRNAs have poly(A) 5'UTR stretches that recruit eIF4F via PABP-eIF4G (augmenting cap binding)

## IRES (Internal Ribosome Entry Sites)
- Highly structured elements recruiting PIC directly to internal 5'UTR sites; persist when cap/eIF4F impaired (e.g., viral eIF4G cleavage)
- Viral IRESes extensively characterized: HCV IRES base-pairs with 18S rRNA analogously to Shine-Dalgarno
- Cellular IRESes poorly validated structurally; genome-wide screen suggests ~10% of randomly selected mammalian 5'UTRs harbor IRES activity — if validated, a major regulatory role
- ~10–15% of mammalian mRNAs predicted to contain IRESs; >100 proposed; most cellular IRESs less structured than viral IRESs; mechanisms mostly unknown (Leppek2017)
- IRES-initiated uORFs (CSFV, CrPV) are defective for reinitiation vs scanning-initiated uORFs (Poyry 2004) — eIFs not retained
- Three proposed categories of cellular IRES (Leppek2017):
  - ITAF-remodelled IRES (MYC, APAF1, BAG1): RBPs (PTB, NPTB, PCBP1, UNR, Y-box) act as chaperones, opening stem-loops to expose 40S recruitment site
  - uORF-coupled IRES (CAT1/SLC7A1, FGF9, VEGFA): uORF translation remodels 5'UTR to switch from cap-dependent to IRES-dependent during amino-acid starvation, hypoxia, stress
  - RG4-containing IRES (VEGFA, FGF2): RG4 is structural core for 40S recruitment
- HOX genes: TIE (translation inhibitory element, 5'-proximal) couples with IRES — TIE suppresses cap-dependent init, IRES drives tissue-specific expression; Hoxa9 IRES specifically needs RPL38 ribosomal protein; Hoxa9 IRES KO in mouse disrupts somites/neural tube translation (Leppek2017)
- FGF1 IRES conserved across 6 mammals; HOX and FGF1 IRES structures validated by compensatory mutagenesis + SHAPE + mutate-and-map + MOHCA-seq (Leppek2017)
- Short linear poly(U) motifs have been reported to confer IRES activity independent of structure; ITAF PTB binds (CCU)n polypyrimidine motifs (Leppek2017)
- IRES elements: cap-independent, rely more heavily on eIF4G and eIF4A; drive VEGFA, HIF1α under stress; PD-L1 mRNA carries an IRES that bypasses mTOR kinase inhibition (Robichaud2018, Amiri2025-RNA)

## Higher-Order Structure: Pseudoknots and RNA-RNA
- IFNG 5'UTR pseudoknot: binds PKR dimer (normally PKR needs >33 bp dsRNA); translated ribosome unfolds it, pseudoknot refolds → activates PKR → eIF2α phosphorylation → negative feedback on IFNG translation (Leppek2017)
- Uchl1 mRNA: antisense lncRNA Uchl1AS (same locus) partially base-pairs with Uchl1 5'UTR via repeat region → increases ribosome binding and translation (mechanism unclear) (Leppek2017)
- These are rare well-characterized examples; most eukaryotic higher-order 5'UTR motifs undiscovered

## 5'TOP and TOP-Like Motifs
- 5'TOP (5' terminal oligopyrimidine) motif: mTOR-dependent stratum (see Part 5)
- TOP motif: C followed by ≥4 pyrimidines at TSS; associated with specific gene regulation (Tjeldnes2021, Iadevaia 2008)
- 5'TOP motif = C followed by 4–14 uninterrupted pyrimidines at cap-proximal end; present on all ~79 ribosomal protein mRNAs and translation factor mRNAs; confers LARP1/mTORC1 sensitivity (Amiri2025-CurrOpin, Harnett2022)
- ORFik can reannotate TSSs with CAGE (single-bp resolution) to get accurate 5'UTR bounds; crucial for TOP motif detection and uORF inventory (Tjeldnes2021)
- Use-case: zebrafish development showed association between ribosome recruitment and TOP motifs; same analysis in HeLa showed no such relationship — cell-type-specific (Tjeldnes2021)
- Terminal oligo-pyrimidine (TOP) tracts for mTOR-sensitive translation; U-rich and GA-rich motifs in eIF4A-sensitive transcripts (Leppek2017)

## RNA Modifications
- m6A methylation of 5'UTR has stimulatory effects on translation
- m6A most abundant internal mRNA modification; 5'UTR m6A stimulates cap-independent initiation via direct eIF3 binding (single m6A sufficient) (Leppek2017)
- Heat shock redistributes m6A to 5'UTRs of newly-transcribed stress transcripts (esp. HSP70/HSPA); YTHDF2 moves to nucleus and protects m6A from FTO eraser (Leppek2017)
- m6A "switches": m6A destabilizes local RNA duplex → exposes RBP binding sites ("indirect readers"); supported by NMR, thermodynamics, icSHAPE (Leppek2017)
- m1A (N1-methyladenosine): less abundant; enriched in structured 5'UTR regions; associated with increased initiation
- hmrC (hydroxymethylcytosine) in CDS → elongation changes
- m6A in CDS has opposite effect: disrupts tRNA selection, decreases TE and elongation dynamics; slow-transcription-associated co-transcriptional methylation in CDS also decreases TE (Leppek2017)
- circRNAs (back-spliced) translated cap-independently, possibly via m6A upstream of start codon (Leppek2017)

## uAUG and Upstream ORF Cis Effects (overlap with Part 3)
- RiboNN insertional analysis: AUG and GG in 5'UTR are strongest negative motifs; UU, AA, UA strongest positive; uAUG effect becomes more negative as it approaches the start codon
- Kozak consensus around main AUG typically defines "good context" AUG; upstream AUGs (uAUGs) in good context act as roadblocks by capturing scanning ribosomes (Dvir2013)
- Dvir2013 uAUG findings (RPL8A library):
  - In-frame uAUG (n=27): NO significant attenuation (p=0.84 vs uAUG-free) — ribosome initiates early but still produces functional N-extended YFP
  - Out-of-frame uAUG (n=25): 2.4-fold repression vs in-frame (p<10^-12) and vs uAUG-free (p<10^-13); mean 3.9±2 vs 9.3±2.4
  - Out-of-frame uAUG in OPTIMAL context (-3 purine, n=9): nearly abolishes expression (mean 2.4±0.6); sub-optimal context (-3 pyrimidine, n=16): 4.8±2 — clear uAUG × context interaction
  - Upstream out-of-frame non-AUG start codons (CUG, GUG etc.): minimal effect in this yeast library
  - Only 1.2% of library variants contain out-of-frame uAUG → total R² contribution only 6%, but per-variant effect size is large
- Mechanism: out-of-frame uAUG initiation followed by early termination → NMD or aberrant peptides; leaky scanning in suboptimal context lets some ribosomes skip to main AUG
- Natural 5'UTRs are depleted of uAUGs by purifying selection; retained uAUGs (~20% of yeast genes) tend to be conserved → functionally important (Leppek2017, Dvir2013)
- MANE-Select uAUG counts (Wieder2024): 0–64 per gene; 42.5% of 5'UTRs have ≥1 uAUG; 34.4% contain ≥1 uORF; 15.0% contain ≥1 oORF (overlapping); 5.0% contain ≥1 start-stop
- Ribo-Seq uORF reference set (Chothani2022, 6 cell types + 5 tissues): 5,052 functionally validated uORFs; 1,430 (28.3%) of predicted canonical uORFs detected; 2,288 (45.3%) of Ribo-Seq uORFs use non-canonical (non-AUG) starts (CUG, GUG); 20.9% of 5'UTRs have ≥1 Ribo-Seq uORF (range 1–11)
- uAUG density vs LoF-intolerance (Wieder2024): most LoF-intolerant 5'UTRs have FEWER uAUGs per bp (0.009 vs 0.013 uAUG/bp; P<1e-15); confirmed by uShuffle 1000× dinucleotide-preserving shuffles; 52.1% of LoF-intolerant bottom quintile still contain ≥1 uAUG
- uAUG TE (Noderer2014 FACS-seq lookup by context): no significant difference across LOEUF deciles (Wilcoxon P=0.6) (Wieder2024)
- uORF prevalence in disease sets vs 34.4% all-gene (Wieder2024): DD dominant 57.9% (P<1e-15); TSG 49.4% (P=6.5e-5); HS 45.7% (P<1e-15); TS 40.7% (P=1.4e-7); Oncogenes 43.1% n.s. Start-stops significantly enriched only in HS: 7.1% vs 5.0% (P=3.1e-8)
- Reinitiation distance: stop codon of uORF closest to CDS is further upstream in LoF-intolerant genes (mean 99 vs 77 bp; P=1.3e-4) → greater reinitiation distance (Wieder2024)
- Cao2021 explicitly removes AUGs from randomly-generated synthetic 5'UTRs to avoid creating uORFs

## Conservation and CAGE TSS Diversity
- Mean PhyloP100way higher in LoF-intolerant 5'UTRs (T-test P<1e-15); even more pronounced at uORF start codons, stop codons, start-stops (all P<1e-15); CADD v1.6 scores increase with decreased LoF tolerance (Wieder2024)
- TSS diversity (FANTOM5 CAGE peaks, Wieder2024): >1 peak in 91.9% (LoF-intolerant) vs 72.4% (tolerant), P<1e-15; ≥6 peaks in 44.6% vs 16.3%, P<1e-15; robust across GTEx TPM quartiles
- 5'UTR introns: no significant difference across LOEUF deciles (Chi-sq P=0.19) (Wieder2024)
- Disease-gene 5'UTR conservation: all disease sets more conserved (PhyloP); DD recessive less conserved (T-test P=4.9e-8) (Wieder2024)
- Cancer cis-element shortening: alternative TSS (e.g. MDM2 downstream of inhibitory uORFs), alternative polyadenylation shortening 3'UTRs to eliminate miRNA sites / AU elements — common in transformation (Robichaud2018)
- Caveat: genome-wide UTR shortening → same gene in cancer vs normal carries DIFFERENT cis-context → nucleotide-level TE predictor must encode isoform-specific UTR, not just gene-level (Robichaud2018)

## Short k-mer / Linear Motifs and RBP-binding Cis Elements
- Dvir2013: uncharacterized short k-mers (GG dinucleotides, CACC pattern) appear as predictors alongside structure and Kozak; combined k-mer features contribute R²=0.19 to their model
- Leppek2017: polypyrimidine tracts (e.g., (CCU)n, bound by PTB ITAF); poly(U) motifs confer IRES activity; terminal oligo-pyrimidine (TOP) tracts for mTOR-sensitive translation; U-rich and GA-rich motifs in eIF4A-sensitive transcripts
- Cao2021: k-mer frequency among top-ranked features in random forest TE predictor
- Hypoxia-adaptive RBPs (Ho2020): PCBP1, PCBP2, HuR/ELAVL1, hnRNP A2/B1, PTBP1 (plus previously-reported RBM4); PCBP family binds C-rich elements, PTBP1 binds pyrimidine tracts, hnRNP A2/B1 binds UAGG-like motifs — 3'UTR-dominant trans-regulators
- HuR silencing (Ho2020): affects 3,435 mRNAs at TE level vs 1,323 at RNA-level (2× threshold); 2,745 TE-only targets (~4× RNA-only 633) — TE regulation dominates; HuR translationally-repressed targets show ~2× enrichment of destabilizing ARE motif
- TGF-β-activated translation (BAT) element binds hnRNP E1, regulates EMT-promoting mRNAs (Dab2, ILEI) (Robichaud2018)
- TIS granules: TIS11B binds AREs in extended 3'UTR isoform of CD47 (long-3'UTR-specific); directs protein to plasma membrane via effector SET (Parker2022)
- Caveat: most mRNAs concurrently bound by multiple RBPs with collaborative/competing effects → single-RBP knockdowns yield small-magnitude TE shifts (Ho2020)

## smORF Start-codon Landscape (5'UTR ncORF initiation)
- uORFs are the dominant smORF class: 5,052/7,767 smORFs (65%, 68% with overlapping-CDS) in body-map (Chothani2022); 5,021/7,888 Primary set = 63.7% (Chothani2025); 3,771/7,264 in Mudge/TransCODE v35 (Chothani2023)
- Short uORFs dominate: 56.2% of Primary-set ncORFs <16 codons; 5,027/7,888 Primary ncORFs (63.7%) <16 codons (Chothani2025)
- Kozak consensus observed around smORF start sites (body-map, 7,767 smORFs) confirms bona-fide initiation context (Chothani2022)
- Start-codon distribution v45 Primary (n=7,888): AUG 55.1%, CUG 14.5%, GUG 8.9% (Chothani2025); body-map (n=7,767): AUG 49.9%, CUG 14.9%, GUG 8.9% (Chothani2022) — ~50% of smORFs initiate at non-AUG
- 3,543/7,888 Primary ncORFs (44.9%) start at non-AUG; 868 non-AUG ncORFs are isoforms of AUG ncORFs, 2,675 have no AUG counterpart (Chothani2025)
- Minimal "start-stop" 2-codon uORFs (e.g., PER2) — 69 such ncORFs in v45 Primary (Chothani2025)
- Translated uORFs enriched in transcription factor, oncogene, and cellular-receptor host genes (Chothani2023)
- Splice-junction RPF coverage in UTRs observed but lacks 3-nt periodicity → likely scanning ribosomes rather than uORF translation; may be sufficient to prevent NMD (Chothani2022)
- Caveat: non-AUG start-site assignment unreliable for some tools (RiboTaper/ORFquant only annotate AUG) → 5'UTR non-AUG initiation sites in catalogs may have inaccurate start positions (Chothani2025)

## Prokaryote Initiation Signals (Höllerer2023 — informational for Polly)
- Ultradeep E. coli 5'UTR-CDS mapping: 25-nt fully randomized 5'UTR + 15 nt synonymous-only in codons 2–16 (Bxb1-sfGFP reporter); Libfact replicates R²=0.989; 1,214,438 total variants
- Variance decomposition (Libfact ANOVA): 5'UTR = 53.1 ± 6.3% of rTR variance; CDS = 19.8 ± 5.4%; non-linear interaction = 27.0 ± 1.3%
- 5'UTR positions -13 to -8 (SD region) most impactful (0.3–1.5% variance each); -1 position unexpectedly high; CDS codon 2 = 2.1%; effect drops to zero after codon 8
- Base preferences: A/U favor translation; C/G disfavor, EXCEPT positions -14 to -7 where G is strongly positive (SD region)
- Strongest positive effect: U at 5'UTR position -1 → +23.3% mean rTR increase over non-U (not explained by folding, ΔefeC = +0.1 kcal/mol)
- Strongest negative effect: CGG as codon 2 (Arg) → -26.3% mean rTR vs CGA/CGC/CGU (explained by folding, ΔefeC = -0.9 kcal/mol, NOT tRNA availability)
- Shine-Dalgarno: 16S rRNA 3' end 5'-ACCUCCUUA-3'; hybopt (mean hybridization energy at positions -11 and -10) = top random forest feature (20.9% importance); Levenshtein distance to canonical SD AGGAGGU at positions -18 to -4 strongly associates with high rTR
- Co-dependence: very high rTR requires strong 16S hybridization AND weak folding; variants with efeC<-15 kcal/mol never reach high rTR without SD
- Quadruplet initiator-tRNA↔mRNA: tRNAfMet A37 base-pairs with mRNA -1; complementary -1 base consistently elevates rTR across 3 tRNA variants × 2 strains; wobble G-U/U-G shows small positive effect; endogenous proteomics corroborates
- CAI/rTR correlation R²<0.7%; tAI low-vs-high mean rTR 0.213 vs 0.217 (n.s.); rare-codon "translational ramp" hypothesis REFUTED — virtually fully explained by mRNA folding; tRNA abundance contribution insignificant in E. coli

## Predictive Rules for 5'UTR TE (Modeling)
- 5'UTR length < ~20 nt: detrimental
- Kozak strength monotonic predictor of start-site efficiency
- Structure stability (ΔG) linearly drives eIF4A dependence
- G-quadruplex presence: specific regulatory signature
- Near-cognate hierarchy: NUG > others; A(A/G)G worst; CUG in perfect context can exceed AUG in poor context
- RiboNN empirically confirms: 5'UTR is information-dense (67% per-nt info) but contributes 22% to length-weighted TE variance; AUG and GGC in 5'UTR are top-negative LGBM features
- Cao2021 RF features: k-mer frequency, RNA folding energy, 5'UTR length, number of ORFs, plus nucleotides around AUG (whole 5'UTR + 15 bp CDS)
- Benchmarking hexamer TIS models: measured vs predicted R²=0.44–0.86; Noderer2014 model generally stronger fit than Decoene2018 (Petersen2018)

## Cross-cutting Caveats / Open Items
- Wieder2024: only MANE Select transcript per gene; alternative isoforms not covered; predicted uORFs AUG-only (misses 45% Ribo-Seq non-canonical starts); Ribo-Seq set tissue/temporal-specific
- Wieder2024 unresolved: uORF translation reported as co-positively regulated with CDS (van Heesch2019, Duffy2022) vs classical 80% repression (Calvo2009) — Ribo-Seq artefact or biology?
- Petersen2018: only 21% library coverage in TEF1 promoter; no variant exceeded PGK1 AAAACA; search space under-sampled at high-expression tail
- Dvir2013 yeast single-gene (RPL8A), 10-nt window — generalization to mammals/longer 5'UTRs limited; 71% R² transferred to independent G/C-rich pool
- Höllerer2023: remaining ~27% interaction variance in Libfact non-linear, not mechanistically dissected; CAI-folding disentanglement in E. coli may not transfer to eukaryotes (Forrest2020, Presnyak2015 claims not directly tested)
