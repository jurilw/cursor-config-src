This section covers elongation, termination, recycling, and codon-level effects on TE. Part 6 of 10.

## Elongation Mechanism
- Met-tRNAi sits in P site after initiation; new aa-tRNA enters A site via codon-anticodon base pairing
- Peptide bond = transfer of peptidyl group from P-site tRNA to A-site aa-tRNA amino group (ribosome peptidyl transferase, rRNA-catalyzed)
- Translocation: peptidyl-tRNA + mRNA shift A→P; next aa-tRNA binds new A-site codon
- Elongation factors (eEF1A delivers aa-tRNA; eEF2 drives translocation) associate transiently; GTP hydrolysis required
- Native synthesis elongates at C-terminus (opposite of Merrifield solid-phase chemistry)
- Average elongation rate in eukaryotes ~5 amino acids/second
- Prokaryote bulk elongation ≈ 7–15 aa/s depending on growth phase (Davyt2023)
- Eukaryote bulk elongation ≈ 3–5 aa/s (Davyt2023); cultured mammalian cells ≈ 5.5 aa/s by Ribo-seq run-off (Gerashchenko2020 citing Ingolia2011)
- In vivo mouse organ-specific elongation rates (Gerashchenko2020, harringtonine→cycloheximide pulse-chase, 15/30/45 s timepoints, tail vein, n=3–4 per timepoint):
  - Liver 6.8 aa/s
  - Kidney 5.0 aa/s
  - Skeletal muscle 4.3 aa/s
  - >50 % range across three organs; matches metabolic rate ordering (liver>kidney>muscle)
- Rate ranking consistent with radiolabel data in rat liver (~5.7 aa/s) (Gerashchenko2020 citing Mathews1976)
- Liver elongation declines with age: 6.8 aa/s at 3 months → 5.5 aa/s at 18 months (~20 % decrease) in C57BL/6J males (Gerashchenko2020); mouse average lifespan ~30 months → larger decline expected at end of life
- Slowing elongation proposed therapeutically for CFTR folding-defect rescue (Oliver2019; Davyt2023)
- Harringtonine blocks initiation; cycloheximide blocks elongation (permits one translocation cycle before binding E-site); drug delivery permeable within 15 s in liver/kidney/heart/muscle/lung/spleen/pancreas; testes partial (needs ~30 min); brain largely blood-brain-barrier-refractory (Gerashchenko2020)
- Harringtonine dose threshold: 2.5 mg/ml (200 µl per 20–25 g mouse) safe; 5 mg/ml halves heart-rate; 10 mg/ml → cardiac arrest (Gerashchenko2020)
- Harringtonine at high cytoplasmic concentration can interfere with elongation itself (observed in liver, sinusoidal capillaries); sudden apparent elongation-rate drop after 45 s suggests off-target elongation inhibition — confines usable window to 15–45 s (Gerashchenko2020)
- Ex vivo liver perfusion with harringtonine failed to deplete polysomes; intact vascular system required (Gerashchenko2020)

## Elongation–Initiation Coupling
- A ribosome at the start codon must clear ~5 codons (~1 s at fast rate) before the next can initiate → elongation sets a ceiling on initiation throughput
- Severe elongation slowdown feeds back on initiation
- Elongation can be slowed modestly via eEF2 phosphorylation (by eEF2K) or rare codon usage to coordinate cotranslational secretion/folding
- Slow elongation impairs reinitiation at uORF stop: structured pseudoknot, rare codons, stalling peptides all exacerbate uORF inhibition
- eEF2K (eEF2 kinase) = inhibitory elongation regulator; phosphorylation of eEF2 slows elongation; loss of eEF2K inhibition → intestinal tumorigenesis (Robichaud2018)
- Start codon ribosome density INCREASES across neurogenesis (E15.5→P0) with ribosome scarcity → start codon becomes the rate-limiting step (initiation-limited regime); inversely correlated with TE fold change (Harnett2022)

## Ribosome Dwell-Time and Footprint Heterogeneity
- Ribosome dwell-time varies across CDS → footprint pileups at slow positions; empirical basis for codon-level elongation tuning (Ingolia2018)
- Long footprints (~28 nt) in standard Ribo-seq reflect unrotated ribosome state; cycloheximide traps this conformation (Ingolia2018; Lareau2014)
- Yeast Ribo-seq without cycloheximide reveals a second ~21 nt population attributed to rotated ribosomes — long footprint density correlates with codon usage / tRNA availability; short footprints correlate with physicochemical amino-acid properties (translocation rather than decoding) (Ingolia2018, Lareau2014)
- ~16 nt footprints reflect ribosomes stalled at end of broken mRNA (Guydosh+Green 2014); distinct from 21 nt rotated class
- Short footprints accumulate at certain tRNA-dependent stalls (Matsuo 2017) → cross-talk affecting translocation rather than tRNA recruitment
- Implication: identify and quantify footprints of ALL lengths, not only the dominant 28–30 nt peak (Mohammad 2016; Ingolia2018)
- Translation inhibitor artifacts: cycloheximide pre-treatment shifts ribosome density peaks downstream vs untreated (Gerashchenko+Gladyshev 2014; Hussmann 2015); variable use across studies
- Library construction biases over/under-represent certain footprints (Artieri+Fraser 2014a; Bartholomaus 2016; Lecanda 2016; Tunney 2017)

## Single-Codon Decoding Time and Stalls
- 61 sense codon average decoding times differ by only ~2× in vivo (Gorochowski2015 citing Gardin2014); GC-rich codons among slowest
- Proline: peptide-bond formation 3–6× slower than other 19 amino acids; consecutive prolines produce ribosome stalls relieved by EF-P (bacteria)/eIF5A (eukaryotes) (Gorochowski2015; Davyt2023)
- tRNA cellular concentrations vary up to 10× within an organism (Gorochowski2015; Davyt2023)
- Decoding rate at the ribosome (accommodation + peptide-bond + translocation) contributes ~5–10 % of overall codon translation speed; diffusion-limited cognate aa-tRNA delivery contributes 90–95 % → total tRNA concentration is a good proxy for codon velocity (Davyt2023)
- In E. coli under permissive growth, steady-state aminoacyl-tRNA level is ~constant so total tRNA ≈ active tRNA (Davyt2023)
- Amino-acid starvation → footprint buildup on codons for starved amino acid; histidine deprivation used as fiduciary mark (Guydosh+Green 2014; Lareau2014); proline limitation detected in certain human tumors (Loayza-Puch 2016)
- Polyproline stretches cause stalls; eIF5A (archaeal/bacterial EF-P homolog) rescues; eIF5A depletion broadly perturbs footprint profiles and termination (Ingolia2018; Schuller 2017)
- Adjacent codon pairs can induce major stalls only in specific order (A-site / P-site tRNA cross-talk; Gamble 2016)
- eIF5A (hypusinated) promotes elongation through Pro/Gly tripeptide motifs and basic residues; essential for muscle satellite cell activation via MyoD mRNA translation (spermidine supplementation → activation + regeneration in aged mice; anti-aging effect) (Amiri2025-CurrOpin)
- eIF5A hypusination supports mitochondrial mRNA translation in erythroid differentiation; failure → Diamond-Blackfan-like anemia (Amiri2025-CurrOpin)
- eIF5A also implicated as elongation+termination factor (stalled ribosomes in eIF5A-deficient yeast) (Robichaud2018)
- Codon-specific pauses detectable drug-free (Pelechano2015):
  - Stop codons UAA, UAG, UGA (termination pause)
  - Pro CCG (rare proline codon): clear pause; CHX diffuses this peak so it is NOT visible in standard Ribo-seq +CHX but IS visible in drug-free Ribo-seq (Lareau2014)
  - Arg CGA: wobble-decoding inefficiency pause (Letzring2010)
- Seventh-amino-acid pause (+4 nt from start after ribosome-size correction corresponds to 7th aa), strongest when Serine at position 2 (MSxxxxx motif, MEME E = 3.3 × 10⁻¹⁴⁸); distinct from reported 5th-aa RPL4 exit-tunnel pause (Han2014) — 5PSeq displaces it downstream by 2 codons (Pelechano2015)

## tRNA Abundance × mRNA Structure Trade-off (Gorochowski2015)
- Regions of HIGH mRNA 2° structure are enriched in codons read by HIGH-abundance tRNAs (fast-decoded); LOW-structure regions are enriched in codons read by LOW-abundance tRNAs (slow) (Gorochowski2015)
- Conserved in S. cerevisiae (experimental PARS data; Kertesz2010) and in E. coli (Vienna RNAfold predictions, 101 bp window, MFE cut-offs: < −35 kcal/mol high, > −20 kcal/mol low)
- Minimum region length ≥20 bp used; first and last 51 bp (17 codons) of CDS excluded (Gorochowski2015)
- Mann–Whitney test: P < 2.9 × 10⁻¹¹ (Rl=30, S. cerevisiae, n=1237/111); P = 2.9 × 10⁻¹⁰² (Rl=20, n=13490/2628); P = 1.1 × 10⁻¹⁰⁵ for E. coli Rl=30
- Median translation time (a.u.) — S. cerevisiae high-struct 44.5 vs low-struct 57.8; E. coli high 68.1 vs low 89.8 (Δt ~13–22 a.u.) (Gorochowski2015 Table 1)
- Difference grows as minimum region length increases (10→30 bp: 64 % increase in Δt for yeast; 33 % for E. coli)
- Strongest in highly expressed genes (HEG-DB E. coli N=255), also present across short/medium/long gene-length bins
- Randomization controls: 100 shuffled genomes, both synonymous-codon and amino-acid shuffling abolish the trade-off (one-sample Wilcoxon P = 3.9 × 10⁻¹⁸); amino-acid shuffling preserves more of the trade-off than synonymous shuffling (P = 3.2 × 10⁻³² Mann–Whitney) → both codon choice AND amino-acid ordering contribute
- Functional consequence: 30-variant Φ29 DNA polymerase synonymous codon library — greater negative Δt (stronger trade-off) → higher absolute protein expression (Pearson R = −0.5908, P = 0.0005); RBS Calculator showed no contribution from initiation
- CAI showed NO clear trend with expression in the same library; highest-expression variants had LOWER CAI, because CAI averages globally and misses local codon-context
- S. cerevisiae G/C content 40.1 %; E. coli 52.6 % (affects baseline structured-region counts)
- High-struct regions enriched in Ala (GC-rich codons); low-struct enriched in Lys, Asn, Phe, Ile (AT-rich codons) in both organisms
- In S. cerevisiae high-structure regions, GCT is the most abundant Ala codon (not GCC/GCG despite higher GC) — 2° structure propensity is NOT purely determined by GC content
- GGC (Gly, S. cerevisiae) has anomalously low usage despite major-tRNA predicted high speed → likely due to tRNA wobble modifications making actual decoding slower than inferred (Gorochowski2015)
- Proposed mechanism: smoothing elongation rate reduces excessively slow regions (ribosome collision/queuing, tmRNA rescue) and excessively fast regions (low ribosome density → higher mRNA susceptibility to degradation; ribosome shielding theory) (Gorochowski2015)

## Codon-Level Effects on TE (Empirical, from RiboNN)
- CDS codon composition is a dominant TE determinant (length-weighted CDS contribution ~73%)
- Top positive codons (RiboNN insertional analysis): GCU (Ala), GGU (Gly), GAU (Asp), AAC (Asn)
- Top negative codons: AGG (Arg), AGA (Arg), UCA (Ser), UUA (Leu); also AGC (Ser) negative in LGBM
- Top positive LGBM codons: AAG (Lys), GAU (Asp)
- Codon influence human vs mouse r=0.95, rho=0.95 (strong conservation)
- Codon influence vs mean codon stability coefficients (CSCs): r=0.76 — shared language with mRNA stability
- Codon influence vs A-site ribosome occupancy (open A-site propensity): r=-0.27, rho=-0.48 — slow codons lower TE
- Codon influence vs tRNA abundance: r=0.42, rho=0.44 — moderate positive

## Codon Optimality and mRNA Stability (Wu2019, human cells)
- CSC (Codon Stability Coefficient) = Pearson r between codon occurrence and mRNA stability (per Presnyak2015)
- Three orthogonal decay assays in 293T, HeLa, RPE, K562:
  - Endogenous mRNA-seq time-course post Actinomycin D (5 µg/ml, 0/2/4/6 h)
  - ORFome: Sigma TRC3 lentivirus library, ~17,000 ORFs sharing the same promoter/5′UTR/3′UTR; barcode-based decay readout
  - SLAM-seq with s⁴U 24 h feed then chase, T→C conversion in Quant-seq
- Optimal (positive CSC) human codons include (selected, roughly ordered by CSC): Val GTG, Leu CTG, Ile ATC, Val GTC, Phe TTC, Asp GAC, Met ATG, Leu CTC, Ala GCC, Trp TGG, Arg CGG, Gly GGG, Glu GAG, Thr ACG, Thr ACC, Tyr TAC, Gly GGC, Asn AAC, Pro CCC, Ala GCT (Wu2019 Fig 1B)
- Non-optimal (negative CSC) codons include: Ala GCG, Arg CGA, Lys AAG (controversial cross-assay), Gly GGA, Ile ATT, Ser TCC, Pro CCG, Arg CGC, Arg CGT, Tyr TAT, Phe TTT, Val GTT, Leu TTG, Leu CTA, Ser AGC, Ser TCG, Arg AGG, Val GTA, Pro CCA, Pro CCT, Thr ACA, Ile ATA, Leu CTT, Glu GAA, Asn AAT, His CAC, Arg AGA, Leu TTA, Gln CAA, Ser TCT, Ser AGT, Ser TCA, Lys AAA, Thr ACT, Cys TGT, His CAT (Wu2019 Fig 1B)
- CSCs strongly conserved human 293T ↔ HeLa ↔ RPE ↔ K562 ↔ zebrafish endogenous (Wu2019)
- CSC correlates only weakly with plain codon usage
- Mechanism is codon-identity (not nucleotide composition): 1-nt-frameshift reporter pairs with near-identical nucleotide content but different codon assignment differ in mRNA stability and protein output (independent of which base is inserted: G/C/U/A)
- Translation-dependence:
  - Premature stop in "extreme" reporters abolishes the codon-stability effect
  - CHX dampens CSC magnitude in both directions (optimal less stable, non-optimal less unstable)
- Amino-acid vs codon: most amino acids encompass both optimal and non-optimal synonymous codons; only a few amino acids are uniformly non-optimal (Histidine across all human assays; Serine largely non-optimal across synonymous set); Leu and Ile appear "optimal" only when driven by dominant synonymous codon — ASC analyses biased by codon-usage skew
- Mini-gene reporters with repeated codon at every even position (61/122 codons) validate synonymous-codon-level differences for Leu (CTG optimal vs CTT/TTG non-optimal), Cys (TGC vs TGT), His (CAC/CAT both non-optimal — amino-acid-level effect), Ile (Wu2019 Fig 3F)
- tRNA level correlations (Hydro-seq and TGIRT-seq in 293T): Spearman R = 0.29–0.31 vs CSC → supportive but not strong
- Charged-tRNA ratio (TGIRT with periodate) correlates with CSC (R = 0.29); the four nuclear Ser tRNAs most UNCHARGED in 293T, consistent with Ser being non-optimal → "tRNA ready-to-go" concept (Rak2018)
- Poly(A) tail:
  - Optimal-codon mRNAs have longer poly(A) tails (PAL-seq 293T, TAIL-seq HeLa; top 500 optimal vs top 500 non-optimal)
  - Optimal-enriched RPE mRNAs have higher poly(A+/total) ratio (P < 2.7 × 10⁻⁴)
  - BUT poly(A) tail is NOT required: histone-tail (non-polyadenylated) reporter pairs still show codon-composition-driven expression differences in human cells and zebrafish embryos → poly(A) shortening is consequence, not cause
- Ribosome load modulates effect magnitude:
  - 5′UTR strength series (strong/middle/weak) + uORF: stronger translation amplifies the optimal-vs-non-optimal fold-change
  - HSV-1 infection globally reduces TE (Rutkowski2015); during infection optimal/non-optimal log fold-change falls from 1.9 (0 hpi) → 1.0 (8 hpi), n=500 genes, P = 2.7 × 10⁻¹⁰ at 8 hpi
- Cross-species CSC conservation observed: human ↔ zebrafish ↔ Xenopus ↔ mouse ES cells (SLAM-seq Herzog2017)
- Proposed mechanism: "slowness-mediated decay (SMD)" analogous to yeast Dhh1p sensing (Radhakrishnan2016); human ortholog DDX6 role not clarified; distinct from no-go decay

## N-Terminal Positional Effect
- First ~10 codons have ~2x impact on TE vs codons at positions 70-80 aa (RiboNN, conserved in human and mouse)
- Consistent with ramping / eIF3 retention early in CDS (Bohlen 2020)

## Early-Elongation Ramp — Codons 3–5 (Verma2019)
- Library of 259,134 unique eGFP reporters with 9 random nt at positions +7 to +15 (codons 3–5); FACS-sorted into 5 bins, GFP-score 1–5 (median RFU 20/120/600/3600/12000); reproducible between replicates (r = 0.74); amber-stop variants in DH5α mimic Gln-insertion controls
- Codon 3–5 identity produces >100× variation in eGFP expression — LARGER dynamic range than previous libraries focused on first 11 or first 13 codons
- No correlation with tAI, rare codons (Arg/Ile/Leu) at codon 3–5, net charge, hydrophobicity, or plasmid abundance
- Weak correlation with AU content of +7 to +15 (6–9 A/U bases → modestly higher expression on average)
- Two most enriched RNA hexanucleotide motifs among GFP score >4 (enrichment >10×, P < 1 × 10⁻⁵):
  - AADUAU (D = A/G/U, coding K|N-Y tripeptide fragment)
  - AAVAUU (V = A/C/G, coding K|N-I fragment)
- Combined K|N–Y|I amino-acid identity at positions 3–4 or 4–5 → median GFP score 4.31 ± 0.87, across ΔG range −3.9 to −12.0 kcal/mol → amino-acid-level (not purely RNA-folding) effect
- Positional strictness: moving the motif from codons 3–5 to codons 9–11 (via 6×His between second codon and variable region) eliminates the expression difference — effect tied to the first ribosome footprint after initiation
- Insertion of 6×His AFTER the variable region preserves the effect; insertion BEFORE abolishes it
- Transferable across promoters, 5′UTRs, RBS, vector, polycistronic arrangement, near-cognate start codons (GUG/UUG), start-codon context, N-end rule (changing 2nd aa A/V/E), E. coli strain (DH5α, BL21, Top10), and across different ORF backbones: eGFP, mEOS2, human Gαi, human RGS2 alternative start sites
- In vitro E. coli initiation-complex formation similar for MVSKGK, MVKYQK, MVYKQK (13–18 % init efficiency) — DIFFERENCE is at early elongation, not initiation
- Tetrapeptide yield MVSK ≈ MVKY ≈ MVYK after 180–300 s; but hexapeptide yield drops 5-fold for MVSKGK vs MVKYQK, 2.3-fold for MVYKQK vs MVKYQK → abortion between codons 4 and 5
- smFRET (ZMW, Cy3B-30S / BHQ-50S, Phe-(Cy5)-tRNAPhe):
  - K3I4H5 (GFP score 4.87): 84 % ribosomes translate full ORF
  - I3G4K5 (GFP score 3.50): 54 %
  - T3V4G5 (GFP score 1.95): 27 %, most stop after 3rd/4th aa
  - Elongation rate for ribosomes that pass the barrier similar across constructs → abortive branch-point rather than gradual slow-down
  - When barrier moved to codons 9–11 via 6×His insertion, processivity gap shrinks (84 vs 27 % → 58 vs 35 %)
- Abortive population does NOT sample Lys-(Cy5)-tRNALys at A-site → ribosome aborts without A-site tRNA accommodation (45 % of molecules)
- RNA folding energy (ΔG ±30 nt around codons 3–5) correlates only weakly with expression; WT ΔG = −7.70 kcal/mol but M1p1 variant (ΔG = −8.50 kcal/mol, stronger structure) expresses 6–10× more → RNA structure alone does not explain the effect
- Implication: engineered K|N-Y|I motifs at codons 3–5 boost recombinant protein yield for human Gαi by multi-fold independent of downstream ORF sequence

## Tissue-Specific tRNA Pools and Modifications
- >400 nuclear tRNA genes + 22 mt-tRNA genes in humans (Davyt2023)
- 6 amino acids decoded by single isoacceptor: Phe, Tyr, His, Asn, Asp, Cys (Davyt2023)
- Isoacceptor concentration differences within a family: 10-fold in E. coli (e.g., tRNA-CAG Leu vs tRNA-UAG Leu), 2.5-fold in human HeLa (Davyt2023)
- tRNA-CGU Thr: barely detectable in pulmonary/bronchial tissue, abundant in heart/brain/kidney → same codon has different speed by tissue (Davyt2023)
- tRNAome composition follows cellular differentiation state (proliferating vs differentiated) — Gingold2014
- Correlation between tRNA microarray abundance and Ribo-seq A-site occupancy in CFBE41o⁻ cells: Pearson R = 0.52 (Davyt2023)
- tRNA pool reprogramming: proliferating cancer and stem cells express tRNA isoacceptor sets optimized to match pro-proliferative codon usage — distinct translation program (Robichaud2018)
- tRNA modifications link to stem cell fate:
  - NSUN2 methylates cytosine→m5C on tRNAs; NSUN2 KO → hypomethylated tRNAs cleaved by angiogenin → tRNA-derived fragments inhibit translation initiation → NSUN2 highly expressed in epidermal committed progenitors and testis; KO causes cyclic alopecia + male infertility (Blanco2016 via Tahmasebi2019, Amiri2025-CurrOpin)
  - PUS7 pseudouridylates tRNA U8; controls tRNA-derived fragments that repress initiation; PUS7 loss promotes global translation; critical for ESC/HSC differentiation (Tahmasebi2019)
  - TRMT6/TRMT61A m1A tRNA modification in HSCs: loss → Tsc1 translation down → mTORC1 hyperactivation → HSC exhaustion (Amiri2025-CurrOpin)

## Pathogenic Mutations Altering Codon Velocity (Davyt2023 Table 1)
- CFTR c.1584G>A (Glu GAG → GAA): +50 % speed via tRNAUUCGlu > tRNACUCGlu in bronchial cells → atypical mild CF
- ERα c.261G>C (Ala GCG → GCC): ~5-fold acceleration → altered transcriptional activity/nuclear export; breast-cancer implications
- SFTPD c.135T>C (Ser AGU → AGC): 2-fold decrease in pulmonary tissue → COPD enrichment
- Factor IX (hemophilia B) c.459G>A (Val GUG → GUA): 4-fold decrease → mild hemophilia B
- CFTR c.2565T>G (Thr ACU → ACG, p.T864T): 50 % decrease alone (non-CF-causing); POSITIVE sign epistasis in cis with missense p.G85E/p.G551D/p.D579G/p.D614G — restores CFTR activity (Kirchner2017; Rauscher/Ignatova line)
- CFTR missense with codon-speed change: p.D579G (GAU→GGU) 20× slower; p.D614G (GAC→GGC) 12× slower; p.G551D (GGU→GAU) 20× faster; p.N1303K (AAC→AAG) no change → Trikafta responsiveness correlates with speed-alteration direction
- mt-tRNA mutations (MELAS m.3243A>G, m.3271T>C in mt-tRNALeu(UUR); MERRF m.8344A>G in mt-tRNALys(UUU)): loss of U34 modification → near-zero translation at Leu UUG (not UUA) and Lys AAA/AAG respectively
- mt-tRNATrp m.5556G>A and mt-tRNAArg m.10450A>G: ~30 % decrease in steady-state mt-tRNA → OXPHOS deficiency, lethal in childhood
- mt-tRNAMet m.4409T>C: reduced methionyl-mt-tRNAMet, decreased formylated initiator pool → affects internal AUG and initiator AUG globally
- ADAT3 c.382G>A: lowered I34 → severe intellectual disability; affects all NN(A/C) codons for Ala/Arg/Ile/Leu/Pro/Ser/Thr
- FTSJ p.A26P: loss of Cm32/Gm34 on tRNAGAAPhe → altered UUU codon velocity (not UUC) → X-linked intellectual disability
- METTL1/WDR4 m⁷G tRNA methyltransferase UP in hepatocellular carcinoma → increased m⁷G-modified Ala/Arg/Asn/Cys/Ile/Lys/Met/Thr/Trp/Tyr/Val tRNAs → drives oncogenic translation
- GARS (CMT) mutations: sequester tRNAGly without release → transient Gly-tRNA depletion → ribosome stalling at all 4 Gly codons → chronic GCN2/ISR activation in motor neurons; rescuable by tRNAGly overexpression in Drosophila/mouse models

## Developing-Brain Codon Dynamics (Harnett2022)
- Ribosome A-site codon is main source of codon-specific occupancy variation; max variation E12.5–E14, collapses toward unimodal by P0
- Acidic amino-acid codons = highest A-site occupancy early (kinetic barrier, likely electrostatic)
- "Fast" TTA-Leu (rare, short dwell) vs "slow" CTG-Leu (common, long dwell) — codon optimality and rarity do NOT explain dwell time in developing brain
- tRNA abundance + usage-corrected availability did NOT correlate with A-site dwell in developing mammalian neocortex (contrast to yeast)
- Amino-acid identity (not synonymous codon) is the strongest determinant of dwell; synonymous codons track together
- Open: cell-type- and developmental-stage-specific elongation rate rules (amino-acid identity dominating in early neurogenesis) mean delta-te conditioning on "cell state" must modulate A-site rules, not just initiation rules

## Termination
- Stop codons UAA, UGA, UAG; no cognate aa-tRNA
- Release factor enters A site, hydrolyzes peptidyl-tRNA ester in P site → peptide released
- Additional factors eject tRNA, mRNA, dissociate 80S into 40S/60S subunits
- Canonical termination: eRF1 + eRF3; eRF3–PABP proximity promotes peptide release (Shoemaker2012)
- 3′UTRs typically devoid of footprints; exceptions:
  - Stop-codon readthrough → in-frame 3′UTR footprints (prominent in Drosophila; Dunn 2013)
  - Post-termination recycling defects → 3′UTR footprints out of frame (Young 2015)
  - Dom34/Pelota+Hbs1 loss → accumulation of vacant ribosomes past stop (Guydosh+Green 2014)
- Reticulocytes + platelets: depleted recycling factors → abnormal 3′UTR footprint accumulation; loss of recycling stabilizes mRNAs in anucleate lineages (Mills 2016, 2017)
- Programmed −1 ribosomal frameshifting (−1 RPF) induces premature stop codons → NMD of tumor-suppressor mRNAs (cancer driver from silent mutations) (Robichaud2018)
- Premature stop codon cancer drivers: small-molecule readthrough compounds (ataluren/Translarna) potentially applicable in oncology (Robichaud2018)

## Recycling
- ABCE1/Rli1 dissociates 60S
- eIF2D (ligatin; yeast Tma64) OR DENR+MCT-1 heterodimer (yeast Tma20+Tma22) release deacylated tRNA from 40S-tRNA-mRNA complex
- Recycling context influences downstream reinitiation at uORF stops (see Part 3)
- Dom34–Hbs1–GTP + Rli1/ABCE1 (ATPase) split stalled ribosomes; Rli1 forces Dom34/eRF1 through subunit interface, disrupting intersubunit bridges (Shoemaker2012)
- Rli1 essential; same machinery splits canonical post-termination 80S and QC-stalled 80S (Shoemaker2012)
- NMD recycling less well defined — Upf1 ATPase candidate; may recruit canonical Rli1/Dom34/Hbs1 (Shoemaker2012)
- Dom34 also drives NRD (non-functional rRNA decay): repeated Dom34 splitting accelerates exposure of faulty 40S to degradation (Shoemaker2012)
- Rli1 + Dom34 co-opted for 40S maturation: split 80S-like biogenesis intermediates into mature 60S + pre-40S before mRNA can bind (Strunk2012) — same recycling machinery, two contexts
- Tsr1 blocks Rli1 access to GTPase site on pre-40S; Tsr1 dissociation = molecular timer — if Rli1 cannot act in time, pre-40S is degraded (QC) (Strunk2012)
- Hbs1/Dom34 access to stalled 20S-containing 80S-like ribosomes is blocked by Tsr1 → explains stability of 20S rRNA when Fap7 absent (Strunk2012)

## Co-translational mRNA Surveillance: NMD / NGD / NSD (Shoemaker2012)
- Three classical co-translational surveillance pathways on the ribosome: NMD (premature termination codon), NGD (no-go decay; stall-inducing sequences), NSD (nonstop decay; missing stop codon)
- Termination/surveillance all originate on ribosome → have consequences beyond mRNA fate (peptide fate, ribosome fate)

### NMD specifics
- PTC recognition models: (i) EJC model (higher eukaryotes) — EJC proteins MAGOH, Y14, eIF4AIII deposited ~20–24 nt upstream of exon–exon junctions; PTC upstream of EJC flags mRNA during pioneer round; (ii) 3′UTR model — extended 3′UTR without EJC (yeast); Upf1 coats extended 3′UTR or is otherwise recruited; (iii) 40S-associated Upf1 model — Upf1 monitors decoding center
- Core factors: Upf1 (ATPase + helicase; ATPase-/helicase-impaired mutants block NMD; RING-like E3 ligase motif at N-term; interacts with eRF1/eRF3), Upf2, Upf3 (scaffolds); downstream Smg1, Smg5, Smg6, Smg7 in metazoans
- Endonucleolytic cleavage by Smg6 (PIN domain) in Drosophila and humans — no PIN-domain NMD cleavage observed in yeast
- NMD regulates ~10% of eukaryotic transcripts; relevant to ~30% of inherited disorders caused by PTC

### NGD specifics
- Substrates: stable stem-loops, pseudoknots, GC-rich seqs, damaged bases, inhibitory peptide sequences (RACK1-dependent stall), possibly certain codon strings
- Factors Dom34 (Pelota) + Hbs1 — structural homologs of eRF1 + eRF3 — bind ribosomal A site in codon-independent manner and promote subunit splitting
- Hbs1 N-terminus in mRNA entry channel → monitors 3′ mRNA length; Dom34–Hbs1 most efficient on ribosomes with short 3′-mRNA extensions past stall
- Endonucleolytic cleavage (identity of endonuclease unknown in yeast) upstream of stall → 5′ fragment becomes substrate for next ribosome → secondary cleavages at ~ribosome-size spacing

### NSD specifics
- Substrates: truncated mRNA (no stop), mRNA with poly(A) but no stop
- Poly(A) translation → polylysine → positive peptide stalls in negatively charged exit tunnel (≥6 K residues, ~18 nt poly(A)); yeast poly(A) ~70 nt, human ~200 nt
- Ski7: GTPase, Hbs1-paralog; bridges stalled ribosome → exosome; present only in small subset of yeasts; in Ski7-less organisms Hbs1 covers both NGD and NSD

### Downstream salvage outcomes (Fig 3, Shoemaker2012)
- mRNA decay: endonucleolytic cleavage bypasses deadenylation (CCR4–POP2–NOT) and decapping (Dcp2); 5′→3′ by Xrn1, 3′→5′ by exosome + Ski7 + Ski2/3/8 complex
- Peptide degradation: ubiquitin–proteasome via E3 ligases Not4 and Ltn1/Rkr1 (NSD); Upf1 N-term E3 RING motif (NMD candidate)
- Ribosome recycling: Dom34–Hbs1–Rli1 (NGD/NSD); Upf1/Rli1 candidate (NMD)

### Additional ribosome-QC factors in differentiation
- Pelo (ribosome stall rescue) essential for epidermal homeostasis; Pelo null → stalling-driven mTORC1 activation (Amiri2025-CurrOpin)
- ZNF622 (60S assembly factor) — HectD1 ubiquitinates/degrades ZNF622 to prevent eIF6 sequestration; HectD1 loss → HSC engraftment failure (Amiri2025-CurrOpin)

## Termination Pausing and Co-translational 5′→3′ Decay (Pelechano2015, S. cerevisiae)
- 5PSeq method: ligate RNA adaptor directly to 5′-monophosphate mRNA decay intermediates (poly(A)-enriched); molecular barcodes; Illumina sequencing
- 5′P degradation intermediates ≈ 12.4 % of polyadenylated cellular mRNA
- Stop-codon pause peak: accumulation of 5′P ends at −17 nt from first base of stop codon (matches ribosome footprint covering E/P/A sites with A-site over stop) — absent in xrn1Δ (→ Xrn1 is the 5′→3′ exonuclease following the last ribosome)
- 3-nt periodicity across CDS; absent in 5′/3′ UTRs; Fourier transform confirms
- At least 34 % of degradation intermediates reflect co-translational decay (comparing codon protection index distributions: random fragmented median 0, 5PSeq median 0.536, CHX-treated median 1.228)
- Process conserved in S. pombe; GO categories preferentially co-translationally degraded = transcription, cell-division, vesicle transport; translation-associated genes have LOW codon protection index
- Start-codon region: in drug-free conditions, weak 3-nt periodicity near start; clear 3-nt pattern emerges gradually over ~300 nt from start; emerges closer to start under oxidative/3-AT stress (elongation slower → Xrn1 catches up)
- Canonical 5′-biased ribosome density in standard Ribo-seq attributed to CHX secondary effects (continuing initiation after elongation block) — 5PSeq shows opposite / faster elongation near start (Pelechano2015 Discussion)
- 2-nt displacement: 5PSeq reads are 2 nt downstream of RNase I ribosome-profiling reads due to different nuclease accessibility
- 5PSeq agrees with Ribo-seq eIF5A-stall sites; captures decay intermediates whose 5′ terminus marks trailing edge of last ribosome (Ingolia2018)
- Oxidative stress (5 min 0.2 mM H₂O₂):
  - Strong termination pause; disome peak at ~−47 nt (two ribosomes queueing at stop codon)
  - Codon-specific pauses at Asp GAU, Asp GAC, Ser UCU, Ser UCC, Ser AGU, Ser AGC — but NOT at Ser UCG or Ser UCA → regulated at charged-tRNA availability level, not amino-acid level
  - CCG and CGA pauses (baseline) are LOST under H₂O₂ stress
  - All tRNA-specific pauses abolished in rny1Δ → Rny1 (vacuolar T(2) RNase) or the tRNA fragments it generates are required for codon-specific pausing in stress
  - 5-min response too fast for tRNA-synthesis kinetics (tRNA t½ = hours; Rudra2004)
- Histidine starvation (SD −His +3-AT): strong pauses at all His codons (CAU/CAC); disome/trisome signals visible at −17, −47, −77 nt; consistent with Guydosh2014 dom34Δ data
- Stationary-phase culture: massive termination-pause accumulation but NO codon-specific elongation pauses → long-term repression uses a different strategy than acute oxidative stress
- Caveat: genome-wide PARS/structure-seq patterns may be partially contaminated by 5′P co-translational decay intermediates → 3-nt periodicity previously attributed to RNA structure may reflect ribosome protection; recommended mitigation: pre-treat with 5′P-specific exonuclease

## Ribosome Density × mRNA Stability Coupling
- Ribosomes shield mRNA from 5′→3′ decay (Pedersen2011; Edri/Tuller 2014); dynamic-shielding models capture in vivo decay (Gorochowski2015 Discussion)
- Counter-intuitive outcome: excessive translation speed (low ribosome density) increases mRNA degradation — selection disfavors max-speed globally, favors smoothing (Gorochowski2015)
- Co-translational decay is rate-limited by decapping; Xrn1 tightly trails the last ribosome (1 nt resolution footprint) (Pelechano2015)

## Energetics
- 4 high-energy phosphate bonds per amino acid incorporated: 2 for aa-tRNA charging + 2 for peptide bond (eEF1A-GTP and eEF2-GTP)
- 6 high-energy phosphates per codon transcribed, but codons are translated many times → translation is much more costly than transcription overall
- Protein synthesis is among the most energy-consuming cellular pathways (Rolfe & Brown 1997)
- Slowing elongation to regulate output is energetically wasteful (ribosome less productive; need more ribosomes); but elongation inhibition can rapidly quench synthesis during acute energy crisis

## Modeling Implications
- Codon composition and N-terminal region are first-order TE features — 5'UTR-only models systematically underperform
- Elongation ceiling (~5 codon minimum spacing at start) implies diminishing returns on further initiation optimization for high-initiation mRNAs
- eIF5A-dependent decoding of polyproline stretches (PPW etc.) links polyamine state to elongation speed (see Part 4 AZIN1)
- Delta-te implication: observed ribo-density at 3′UTR-proximal regions may reflect surveillance intermediates (post-stop readthrough, Dom34-recycled residues) rather than productive TE (Shoemaker2012)

## Open Questions / Caveats / Cross-paper Conflicts
- Pelechano2015 argues classic 5′-biased ribosome accumulation in CHX-Ribo-seq is artefact (continued initiation during CHX), implying faster elongation at gene starts; Verma2019 and others demonstrate genuine SHORT translational RAMP at codons 3–5 with abortive branch points → reconcile by scale: Pelechano pertains to smoothed 5′-half of ORF (>100–300 nt), Verma pertains to codons 3–5 specifically; 5′-ramp encoding for predictive models must disambiguate position range
- Wu2019 vs yeast/Radhakrishnan2016: human DDX6 (ortholog of yeast Dhh1) role in codon-optimality sensing not established
- Wu2019 vs Forrest2018: amino-acid stability coefficient (ASC) signal exists but dominated by single most-abundant synonymous codon in most cases → codon identity is primary determinant in humans (except His and possibly Ser)
- Gorochowski2015 vs Charneski/Hurst 2013: genome-wide finding (charge as sole predictor) reconciled — trade-offs between tRNA/structure mask each in isolation
- tRNA quantification remains technically hard (Wu2019: Hydro-seq and TGIRT-seq give only moderately correlated CSC values); Davyt2023 enumerates mim-tRNA-seq, QuantM-seq, YAMAT-seq, hydro-tRNA-seq, DM-tRNA-seq, PANDORA-seq, nanopore tRNA-seq as successors
- Cross-species CSC values are strongly correlated human↔zebrafish (Wu2019) but fewer amino acids uniformly optimal/non-optimal in humans than in zebrafish/Xenopus; cell-state / developmental stage modulates
- Harringtonine at high concentration can inhibit elongation; 45-s time-window limits Gerashchenko2020 protocol → single-codon-resolution elongation rates not directly measurable in vivo
- 5PSeq signal assumes last-ribosome footprint; does not cleanly report internal ribosome position when ribosomes are sparse at 5′ end
- Shoemaker2012 flags: kinetic distinction between transient pauses (detected as high ribo-density peaks, e.g., Pro-rich motifs) vs true stalls unresolved; ribo-profiling cannot directly measure stall duration → care needed when interpreting TE/ribo-density signals
- Poly(A)/NSD vs NGD distinction blurred — both likely involve internal stall + endonucleolytic cleavage; Ski7 vs Dom34–Hbs1 redundancy unresolved
