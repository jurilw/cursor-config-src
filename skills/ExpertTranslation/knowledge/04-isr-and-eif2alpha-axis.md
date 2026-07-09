This section covers integrated stress response, eIF2α phosphorylation, delayed reinitiation, and metabolite-sensing uORFs. Part 4 of 10.

## eIF2α Phosphorylation Core
- eIF2α Ser51 phosphorylation by four mammalian kinases (GCN2, PERK, PKR, HRI) = Integrated Stress Response (ISR); yeast has Gcn2 only
- Kinase triggers: GCN2 = amino acid deprivation (GAAC in yeast) / ribosome stalling; PERK = ER stress / unfolded protein response; PKR = dsRNA / viral infection; HRI = heme deprivation / iron / oxidative stress (Tahmasebi2019; Robichaud2018)
- eIF2α-P converts eIF2-GDP from substrate to competitive inhibitor of GEF eIF2B → eIF2B sequestered → TC (eIF2-GTP-Met-tRNAi) assembly drops → global initiation decreased
- Low-TE mRNAs most strongly repressed (compete poorly for 43S PICs)
- Phospho-eIF2α shuts off global translation but induces specific mRNAs (ATF4, CHOP) via regulatory uORFs — classic ISR (Ingolia2018; Wek 2018)
- Translated uORF catalog extends well beyond phospho-eIF2α-regulated genes (Ingolia2018)

## Genetic Essentiality of eIF2α-P Axis
- eIF2α^S51A/S51A mouse = neonatal lethal (18h) (Tahmasebi2019 Table 1)
- Ppp1r15b KO preweaning lethal; Ppp1r15a+b DKO embryonic lethal before pre-implantation (Tahmasebi2019)
- Non-phosphorylatable eIF2α^S51A mice → enhanced L-LTP, enhanced long-term memory → eIF2α phosphorylation is a gatekeeper for LTM (Wiebe2023)
- PERK KO (brain-specific) → reduced ATF4, impaired behavioral flexibility / working memory (Wiebe2023)

## Phosphatases and ISR Pharmacology
- GADD34/PP1 (PPP1R15A, stress-induced) and CReP/PP1 (PPP1R15B, constitutive) dephosphorylate p-eIF2α (Amiri2025-CurrOpin)
- Selective inhibitors: Sephin1 (PPP1R15A), Raphin1 (PPP1R15B)
- ISRIB reverses phospho-eIF2α effects on translation by bypassing p-eIF2α inhibition of eIF2B (Sidrauski 2015; Amiri2025-CurrOpin)

## Delayed Reinitiation Model (Paradoxical Induction)
- Under eIF2α-P: low TC → post-termination 40S from proximal uORF scans FURTHER before rebinding TC → bypasses distal inhibitory uORFs → reinitiates at mORF of stress-response transcription factors
- Canonical examples: yeast GCN4, mammalian ATF4, ATF5, N. crassa cpc-1

## GCN4 (Yeast) Architecture
- 5' leader ~600 nt, 4 short uORFs (uORF1-4), each 2-3 codons, all in optimal yeast Kozak
- uORF1: 3 codons, ~350 nt upstream of mORF; high reinitiation permissiveness
- uORF2: fail-safe for PICs leaky-scanning uORF1; similarly permissive
- uORF3/uORF4: 3 codons but inhibitory; closer to mORF; third codon is Pro (CCG) conserved — slows decoding/release
- uORF4 TAA-C stop → >30% stop readthrough (vs uORF3 TAG-A) → functionally lengthens uORF4
- Reinitiation hierarchy: uORF1 > uORF2 > uORF3 > uORF4
- Derepression in starvation: ~20-40% of post-uORF1 40S bypass distal uORFs (Mueller Hinnebusch 1986)
- Optimal Kozak on inhibitory uORFs → small decrease in recognition → large main-ORF induction
- Stem-loop insertion between uORF1 and distal uORFs blocks induction (Abastado 1991) — rules out bypass by hopping/IRES
- RPEs upstream of uORF1 and AU-rich element 3' of uORF1 stop required (see Part 3)

## ATF4 / ATF5 (Mammalian)
- Mouse ATF4: uORF1 = 3 codons favorable Kozak; uORF2 longer, OVERLAPS mORF, favorable Kozak
- ATF5: same topology
- Delayed REI fraction bypassing uORF2: ATF4 ~18% (Lu 2004; Vattem Wek 2004); ATF5 ~8% (Zhou 2008)
- Ribosome profiling (Andreev 2015): modest RFP density reductions in ATF4/ATF5 uORF2 under arsenite consistent with delayed REI
- QTI-seq with lactimidomycin (Zhou 2018): reduced 80S IC at ATF4 uORF2 AUG under starvation — supports delayed REI
- Alternative m6A model (Zhou 2018): A225 methylation in ATF4 uORF2 proposed as fail-safe (ALKBH5/FTO demethylases, METTL3 methylase); authors argue this likely dampens rather than prevents induction
- Distance sensitivity: lengthening uORF1-uORF4 spacing in GCN4 progressively abolished derepression; shortening uORF1-uORF2 spacing in ATF4 increases bypass under nonstress (Lu 2004)
- N. crassa cpc-1: uORF1 3-6 codons, uORF2 35-70 codons (does not overlap mORF)

## GADD34 (PPP1R15A) Negative Feedback
- GADD34 = phosphatase cofactor targeting PP1c to dephosphorylate eIF2α-P → negative-feedback autoregulation of ISR
- Leader has 2 uORFs; the second is sufficient for regulation
- Regulatory uORF encodes peptide under purifying selection ending in PPG; PPG motif impedes termination → ribosomes stall at stop codon
- Imperfect Kozak facilitates leaky scanning under eIF2α-P (but not essential); mutating uORF AUG or peptide derepresses mORF even at high TC (Young 2015b)

## CHOP (DDIT3)
- bZIP TF; single uORF with conserved C-terminal peptide (different sequence from GADD34) pauses ribosome during ELONGATION (not termination)
- Two in-frame AUGs both in suboptimal context; forcing optimal context dampens but does not eliminate regulation (Young 2016)
- Common GADD34/CHOP model: peptide-dependent elongation/termination stalling blocks reinitiation; eIF2α-P enhances leaky scanning past weak uORF AUG → derepression (exact mechanism unclear)

## Other Single-uORF ISR-Responsive Genes
- C. albicans GCN4 homolog: single uORF3 sufficient (Sundaram Grant 2014)
- S. pombe fil1 (no GCN4 homolog; Duncan 2018): multiple uORFs, regulation mechanism unresolved

## Metabolite-Sensing uORFs
- AMD1 (AdoMetDC, vertebrate): uORF starts 13-14 nt from cap; encodes MAGDIS peptide; polyamine-induced ribosome stalling at stop codon (depends on Asp4 and Ile penultimate); high polyamines repress AdoMetDC synthesis (Hill Morris 1993; Ivanov 2010a; Mize 1998; Raney 2000; Law 2001)
- N. crassa arg-2 and yeast CPA1: arginine-triggered ribosome stalling on conserved uORF represses mORF
- PTP4A2 (PRL-2): magnesium-induced stalling on conserved uORF
- AZIN1 (antizyme inhibitor): 3 short conserved AUG-initiated non-regulatory uORFs + upstream conserved coding region (uCC) with conserved AUU near-cognate start and C-terminal PPW motif
- AZIN1 queue model: high polyamines stall elongation on PPW (eIF5A-dependent; eIF5A inhibited by polyamines) → ribosome queue backs up over uCC start → trailing 40S dwells at AUU → enhanced uCC initiation → represses AZIN1; low polyamines → no queue → leaky scan uCC → mORF translated
- AZIN1 local stringency model: queue expands/contracts AUU initiation frequency; reducing PIC loading (eIF2α-P or eIF4G-eIF4E disruption) diminishes queue and derepresses AZIN1 even at high polyamines (Ivanov 2018)
- uCC PPW substitutable with arg-2 stalling peptide → arginine-dependent initiation at AUU

## Global Stringency via eIF1:eIF5 Homeostasis
- Stringency controlled by eIF1:eIF5 ratio; eIF1 binding favors scanning/stringency; eIF5 binding favors initiation/relaxation
- Elevated eIF1 or reduced eIF5 → high stringency → more leaky scanning past poor-context starts
- Reduced eIF1 or elevated eIF5 → low stringency → use of poor-context starts
- Autoregulation: eIF1 CDS initiated by AUG in conserved POOR context (Miyasaka 2010; Martin-Marcos 2011) → high eIF1 raises stringency, represses own translation
- eIF5 mRNA has inhibitory uORFs initiated by AUGs in conserved POOR context (Loughran 2012) → high eIF5 lowers stringency, activates inhibitory uORFs, represses eIF5 synthesis
- Cross-regulation maintains constant eIF1:eIF5 ratio
- Ribosomal protein / eIF3 / eIF4G2 knockdowns lower stringency, correlating with cell-growth effect (She 2023)
- Translation inhibition can alter eIF1/eIF5 relative levels due to different half-lives (Ivanov 2022)

## Stringency-Sensing Regulatory uORFs (Hox Example)
- Signature: inhibitory (long or overlapping mORF) AND initiated by inefficient codon (poor-context AUG or near-cognate)
- Mouse Hoxa1, Hoxa9, Hoxa11: conserved uORFs conferring differential mORF expression in response to global stringency changes (Ivanov 2022)
- Number of mammalian genes following eIF5 paradigm unknown (open question)

## Alternative Initiation Bypassing Regulatory uORFs
- N. crassa cpc-1 and >100 Pezizomycotina orthologs: >500 nt in-frame with mORF without stop codons upstream of uORF2 → initiation at conserved upstream near-cognate codons produces N-terminally extended CPC1 that bypasses inhibitory uORF2
- Basidiomycota cpc-1 homologs independently evolved analogous architecture
- C/EBPα (near-cognate CUG) and C/EBPβ (poor-context AUG): upstream in-frame suboptimal starts generate LAP* (long isoform) bypassing short inhibitory uORF; uORF also controls LAP vs LIP isoform ratio in response to eIF2α-P (Calkhoven 2000)

## Stem-Cell p-eIF2α Heterogeneity (Delta-TE Context Conditioning)
- Muscle satellite cells (quiescent): high p-eIF2α (from PERK); drops on myogenic activation; sal003-induced p-eIF2α increase promotes self-renewal + transplantation (Zismanov2016 via Tahmasebi2019)
- Undifferentiated ESCs: high p-eIF2α → selective translation of Nanog, Myc (uORF mRNAs); decreases on differentiation (Tahmasebi2019)
- HSCs (CD34+CD38−): enriched for PERK + ATF4/CHOP/GADD34 program; higher ER-stress apoptosis sensitivity than progenitors; ERDJ4 overexpression rescues engraftment (Tahmasebi2019)
- Skin epidermal stem cells / hair follicle stem cells: ISR upregulated, maintains low protein synthesis + stemness (Amiri2025-CurrOpin)
- GCN2-eIF2α axis in HSCs: required for quiescence under myeloablation; nicotinamide-riboside activates GCN2 → HSC resilience (Amiri2025-CurrOpin)

## Disease Relevance
- Neurodegeneration, cancer, learning/memory deficits linked to eIF2α-P dysregulation
- Gcn2 knockout improves mouse memory via reduced ATF4
- Human mutations creating/destroying uAUG/uORF alter main-ORF translation
- RiboNN uAUG-creating variant predictions correctly call direction for: MORC2 (CMT disease), RDH12 -123 C>T, CDKN2A -34 G>T (melanoma), ENG -127 C>T / -9 G>A (HHT), FGF13 -32 C>G, 4/5 prostate-cancer mutations (ADAM32, NUMA1, QARS, AKT3); fails on BCL2L13 -94 G>A
- HRI KO → iron-deficiency erythroid collapse (Tahmasebi2019)
- PERK mutation → Wolcott-Rallison syndrome (early-onset diabetes + pancreatic beta-cell failure) (Tahmasebi2019)
- Cancer: long-term p-eIF2α → apoptosis; short-term p-eIF2α + ATF4 uORF translation = adaptive advantage; outcomes site- and driver-specific (Robichaud2018)
- Skin wound healing: GCN2 upregulates in macrophages during normal wound healing; reduced in diabetic wound → halofuginone (GCN2 agonist) accelerates diabetic wound closure via M1→M2a/2c polarization through eIF2α-HIF1α-glycolysis (Amiri2025-CurrOpin)
- Neurodegeneration/regeneration: ISRIB aids brain regeneration; Sephin1/Raphin1 ameliorate Huntington's, MS, Charcot-Marie-Tooth 1B, ALS (Amiri2025-CurrOpin)
- PERK-p-eIF2α axis drives Khsrp mRNA translation following peripheral nerve injury → KHSRP destabilizes axon-growth mRNAs (Gap43, Snap25, Fubp1); lncRNA ALAE decoys KHSRP off Gap43 → axon elongation (Amiri2025-CurrOpin)
- Pulmonary fibrosis: ISRIB resets proteostasis, promotes epithelial differentiation (Amiri2025-CurrOpin ref [12])
- Post-infarct atrial fibrillation: ISR inhibitor reduces susceptibility (Amiri2025-CurrOpin)

## Bidirectional Signal / Direction Conflict
- Same ISR activation is pro- or anti-regenerative depending on intensity, duration, tissue; no universal direction
- ISRIB (p-eIF2α-effect bypass) helps: brain regeneration, pulmonary fibrosis proteostasis reset
- Sephin1/Raphin1 (prolong p-eIF2α via phosphatase inhibition) rescue: Huntington's, MS, CMT1B, ALS
- Opposing pharmacologies both therapeutic in distinct contexts → a pure "ISR state scalar" does not suffice for delta-te, needs time-resolved state encoding

## Open Questions
- Exact mechanism by which eIF2α-P increases leaky scanning of uORFs (TC-less scanning bypass vs altered start-codon fidelity) unresolved
- GADD34/CHOP leaky-scanning enhancement mechanism under eIF2α-P unclear
- Number of mammalian stringency-sensing genes following eIF5 paradigm unknown
- How to encode ISR as time-resolved, tissue-conditional state (rather than scalar) for delta-te models
