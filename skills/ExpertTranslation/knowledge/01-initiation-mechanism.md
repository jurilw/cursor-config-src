This section covers eukaryotic translation initiation mechanism. Part 1 of 10.

## Pathway Overview
- Four stages: initiation, elongation, termination, ribosome recycling; initiation is rate-limiting in eukaryotes (~1 init per 5 s on strongly translated mRNAs; Palmiter 1975)
- Initiation = noncovalent assembly (no bonds made/broken except Met-tRNAi charging and GTP/ATP hydrolysis); abundance of tunable noncovalent interactions is why initiation is the dominant regulatory node
- Prokaryotic contrast: scanning replaced by Shine-Dalgarno rRNA:mRNA base-pairing
- Eukaryotic noncanonical modes exist (IRES, reinitiation, cap-independent) — often regulatory
- Canonical cap-dependent initiation: 43S PIC loads at m7GpppN cap, scans 5'UTR 5'→3' to first AUG in good context, then 60S joins (Leppek2017)
- 40S SSU + initiation factors bind adjacent to mRNA 5′ cap, scans downstream until favorable start-codon context; 60S joins to form 80S elongating complex (Tjeldnes2021)
- Three ribosomal tRNA sites: A (aminoacyl, incoming), P (peptidyl, holds growing chain), E (exit, deacylated tRNAs) (Tjeldnes2021)

## 43S Pre-Initiation Complex (PIC) Composition
- 43S PIC = 40S + ternary complex (TC = eIF2-GTP-Met-tRNAi) + eIF1 + eIF1A + eIF3 + eIF5
- Recruited near 5' cap by eIF4F (eIF4E cap-binding + eIF4G scaffold + eIF4A helicase) in cooperation with PABP bound to poly(A) tail (closed-loop mRNP)
- Scanning is highly processive: lengthening yeast 5'UTR dramatically did not reduce TE

## Scanning and Start-Codon Commitment
- PIC scans 5'→3' (energy-driven) for AUG; Met-tRNAi oscillates Pout (scanning) ↔ Pin (codon-paired) states
- eIF1 clashes with Pin tRNAi at non-AUG codons and poor-context AUGs → enforces stringency
- AUG in good context → eIF1 released; eIF5-NTD (GAP for eIF2) binds vacated site, stabilizes Pin tRNAi; eIF2-GTP hydrolysis + Pi release commits start site
- Post-commit: mRNA channel constricts, eIFs released, eIF2-GDP recycled by eIF2B (GEF); eIF5B (GTPase) joins 60S via eIF1A-mediated reorientation of Met-tRNAi acceptor arm → 80S initiation complex
- First AUG encountered is usually selected unless in weak context (leaky scanning)
- Scanning requires only local melting of 5'UTR structure, not full linearization — global ΔG is a weak predictor; strong local hairpins matter more than overall fold (Leppek2017)
- eIF4A (DEAD-box helicase, part of eIF4F at cap) unwinds 5'UTR duplexes in ATP-dependent manner; eIF4B and eIF4G couple ATPase to duplex unwinding; mRNAs with long/structured 5'UTR depend more on eIF4A (Leppek2017)
- Helicase redundancy: yeast Ded1 scans through long structured 5'UTRs; DHX29 (DExH) partially rescues eIF4A loss; eIF4B stimulates long structured 5'UTRs in yeast independently of eIF4A; Dhh1 promotes mRNAs with long/structured CDS (Leppek2017)
- The −3 purine (AUG context) in mammals works via specific interaction with eIF2α of the 43S PIC — proposed mechanistic link to selection efficiency (Dvir2013)

## Leaderless and Special-Context Initiation
- Leaderless initiation: mammalian mitochondrial mRNAs have no 5'UTR; TISU mRNAs have 12-nt average 5'UTR length in humans, scanning-free initiation (Leppek2017)
- Non-canonical cap-dependent initiation: eIF3-direct binding to 5'UTR stem–loops regulates ~3% of mRNAs (PAR-CLIP); Jun 5'UTR hairpin activates, BTG1 5'UTR represses; eIF3d subunit can bind 5'cap directly (previously thought eIF4E-exclusive) (Leppek2017)
- Cap-independent initiation via m6A in 5'UTR: single m6A recruits eIF3, which then recruits 43S — scanning and free 5' end still required but cap/eIF4E not; HSPA family HSP70 mRNAs use this under heat shock (Leppek2017)

## Fidelity and Stringency Factors
- eIF1 promotes scanning, blocks non-AUG and poor-context AUG recognition (stringency UP)
- eIF5 antagonizes eIF1 (stringency DOWN)
- Additional fidelity contributors: eIF1A, eIF2 subunits, eIF3c, tRNAi structural elements, 40S rRNA/protein components
- eIF1:eIF5 ratio is the homeostatic stringency set-point (see uORF and ISR sections for autoregulation)
- BZW / eIF5-mimic modulates stringency by counteracting eIF5 (Tang 2017; Loughran 2018)
- eIF3, eIF4G2 (DAP5) also modulate stringency (mechanism direct vs indirect unclear; She 2023)

## Near-Cognate Start Codons (Human)
- CUG decoded by Leu-tRNA via non-canonical eIF2A (not eIF2); used for MHC class I antigenic precursor synthesis
- Efficiency vs AUG (Loughran 2012): CUG 9.9% > ACG 4.1% > GUG 2.5% > AUU 1.3% ≈ AUA 1.1% > AUC 0.5% ≈ UUG 0.4%
- Purine at +2 most strongly inhibits non-AUG initiation
- CUG in perfect context (9.9%) exceeds AUG in poorest context (3.17%; U at -6 to -1 and C at +4)
- Near-cognate initiation more context-sensitive than AUG; poor-context near-cognates essentially unused (Diaz de Arce 2018)
- Conservation in S. cerevisiae and N. crassa (Kolitz 2009, Wei 2013)
- Most common non-AUG sites are codons similar to AUG (e.g. CUG); partly mispairing of initiator-tRNA (Ingolia2018)
- eIF2A-dependent (not canonical eIF2) alternative-start-codon translation induced upon eIF2α phosphorylation; SOX2-driven mouse SCC shifts toward eIF2A-dependent non-AUG initiation, tumor progression depends on EIF2A (Ingolia2018)

## Termination and Recycling
- Stop codons UAA, UGA, UAG; no cognate aa-tRNA
- Release factor enters A site, hydrolyzes peptidyl-tRNA ester in P site → peptide released
- ABCE1/Rli1 dissociates 60S from the post-termination complex
- eIF2D (ligatin; yeast Tma64) OR DENR+MCT-1 heterodimer (yeast Tma20+Tma22) release deacylated tRNA from 40S-tRNA-mRNA complex — enables reinitiation pathway downstream of uORFs
- Mammalian MCT-1/DENR promote reinitiation esp. Met-stop minimal uORFs (Schleich 2014/2017; Ahmed 2018; Castelo-Szekely 2019; Vasudevan 2020)
- Yeast: DENR/MCT-1/eIF2D deletion does NOT affect GCN4 reinitiation (Gaikwad 2021)

## Factor Inventory (Initiation)
- Core eIFs: eIF1, eIF1A, eIF2 (α/β/γ), eIF2A (non-canonical CUG), eIF2B (GEF), eIF2D/ligatin, eIF3 (subunit a implicated in GCN4; subunit h in ATF4), eIF4A, eIF4E, eIF4F, eIF4G, eIF4G2/DAP5, eIF5, eIF5B, PABP, MCT-1, DENR, DHX29 (mammalian structure helicase), DDX3, Ded1 (yeast DDX3 homolog)
- Met-tRNAi charged by methionyl-tRNA synthetase; delivered by eIF2-GTP (TC)
- eIF4F = eIF4E (cap) + eIF4G (scaffold) + eIF4A (DEAD-box helicase, unwinds 5'UTR structure); eIF4A unwinding activity vastly enhanced by eIF4E/eIF4G interaction (Robichaud2018, Amiri2025-RNA)
- eIF4E is rate-limiting (41×10^4 molecules/HeLa cell vs 1064×10^4 cytosolic ribosomes) — most cells carry a surplus of non-translating ribosomes engaged via eIF activity (Tahmasebi2019)
- eIF4G paralogs: eIF4G1 (most abundant, canonical), eIF4G2/DAP5/p97/NAT1 (cap/eIF4E-independent, promotes IRES translation and drives differentiation), eIF4G3 (Amiri2025-RNA, Tahmasebi2019)
- DAP5 interacts with eIF3d for widespread non-canonical cap-dependent initiation mode; DAP5/eIF3d axis drives EMT-related mRNA translation in TNBC under stress (Amiri2025-RNA)
- eIF4E2/4EHP is a weak cap-binder that represses translation (except under hypoxia where it takes over); acts via miRISC + 4E-T; negative regulator analogous to 4E-BP but cap-competing (Wiebe2023)
- eIF6 = 60S anti-association factor — must dissociate for 80S assembly; aberrantly accumulates in colorectal/head-neck cancers; reduced eIF6 delays lymphomagenesis (Robichaud2018)
- eIF5A (hypusinated on single Lys via spermidine+deoxyhypusine synthase+deoxyhypusine hydroxylase) — elongation/termination factor through Pro/Gly-rich and basic tripeptide motifs; overexpressed in pancreatic/hepatic/colon/lung/ovarian cancer (Robichaud2018)

## eIF4F Regulation and Repressors
- 4E-BP1/2/3 sequester eIF4E via the same face used by eIF4G → compete out eIF4F assembly; PDCD4 sequesters eIF4A analogously (Robichaud2018)
- Two kinase axes feed eIF4E/eIF4F: (1) PI3K→AKT→mTORC1→4E-BP phosphorylation; (2) MAPK/ERK→MNK1/2→eIF4E Ser209 (Amiri2025-RNA)
- eIF4A hyperactivation occurs in cancer; silvestrol/rocaglamide clamp eIF4A on RNA; silvestrol in KOPT-K1 leukaemia cells drops TE of mRNAs with long 5'UTRs (oncogenes, chromatin modifiers) — many contain 12-nt (CGG)4 RG4-forming motifs, but only ~25% of eIF4A-sensitive 5'UTRs have (CGG)4 (Leppek2017)
- Rocaglamide (RocA) clamps eIF4A onto polypurine motifs in 5'UTR regardless of structure — eIF4A sensitivity may be sequence-motif driven, not purely structure-driven (Leppek2017)
- PABP–PAIP2a competes with PABP–eIF4G binding → PAIP2a KO causes excess PABPc1 in elongating spermatids, translationally represses Prms/Tps during late spermatogenesis, causes infertility (Tahmasebi2019)
- Nat1/DAP5/eIF4G2 KO mice = embryonic lethal (gastrulation defect); eIF4E KO = embryonic lethal pre-E6.5; eIF4E2 perinatal lethal; eIF3m/e KO = pre-implantation lethal — high developmental sensitivity to initiation-factor dose (Tahmasebi2019 Table 1)

## Cell-State-Specific Initiation (Hypoxia)
- Hypoxic cap-binding complex eIF4F^H = eIF4E2 + eIF4G3 (replaces canonical eIF4E); also eIF4E3, eIF3d, DAP5, eIF5B implicated (Ho2020)
- eIF5B functions as hypoxic surrogate of eIF2, delivering Met-tRNAi^Met under oxygen deficiency; eIF5B-deficient cells fail hypoxic glycolytic activation (Ho2020)
- HIF-2α (not HIF-1α) cytoplasmically associates with translating ribosomes and acts as O2-sensing activator of hypoxic initiation apparatus; effect is transcription-independent (Ho2020)

## 40S Biogenesis and QC Licensing Cycle (Strunk2012)
- Cytoplasmic pre-40S intermediate (intermediate I) stably bound by 7 assembly factors (AFs): nuclease Nob1, regulator Pno1, methylase Dim1, kinase Rio2, export adaptor Ltv1, binding partner Enp1, GTPase-like Tsr1 (Strunk2012)
- Pre-40S contains all Rps except Rps10 and Rps26; Rps10 site overlaps Ltv1/Enp1, Rps26 site overlaps Pno1 (Strunk2012)
- AFs sterically block translation factor binding + mRNA recruitment; Tsr1 blocks subunit-interface/GTPase site; Rio2 overlaps eIF2·Met-tRNAi binding site; decoding site deformed (Strunk2012)
- 40S maturation proceeds via a "translation-like cycle" terminating in 80S-like licensing ribosomes — these are NOT translation initiation intermediates (no mRNA, no Met-tRNAi, no eIF2) (Strunk2012)
- Ordered pathway (intermediates I→VIII):
  - I: cytoplasmic pre-40S w/ 7 AFs
  - II: Ltv1 dissociates (Enp1 still bound)
  - III: eIF5B-GTP joins 60S → 80S-like; Rps10 + Asc1 (RACK1) now incorporated
  - IV: Rio2 dissociates (80S-like still has Tsr1, Dim1, Enp1, Nob1, Pno1); substrate for Fap7 ATPase
  - V: Fap7 ATP hydrolysis displaces Tsr1 (indirectly via Rps14 contact)
  - VIa / VIb: Nob1-cleavage of 20S→18S and Rli1/Dom34 dissociation can occur in either order
  - VII–VIII: Enp1/Dim1/Nob1 release; Pno1 last to leave; Rps26 finally incorporated (Strunk2012)
- Key enzymatic players: eIF5B (GTPase, 60S joining), Rli1/ABCE1 (ATPase, 80S splitting), Dom34 (A-site tRNA mimic, partner of Rli1), Fap7 (ATPase, Walker B D82AH84A mutant blocks cycle), Nob1 (PIN-domain endonuclease cleaving 20S→18S) (Strunk2012)
- Rate-limiting step: I→II (k ~ 0.3 min⁻¹ in vivo); eIF5B-mediated 60S joining itself is ≥10× faster (Strunk2012)
- Licensing function: cycle functionally tests ability of pre-40S to bind 60S, activate eIF5B GTPase + Rli1 ATPase, and bind Dom34 (A-site tRNA mimic) before release to translating pool (Strunk2012)
- 60S subunit acts as transient chaperone of pre-40S, replacing AFs and preventing premature initiation while AFs dissociate (Strunk2012)
- Conservation: eIF5B, Rli1, Fap7 conserved archaea→humans; Tsr1 not in archaea (Strunk2012)

## Profiling Methods for Initiation
- TCP-seq (Translation Complex Profile Sequencing): formaldehyde cross-linking stabilizes pre-initiation complexes, profiles 40S subunits scanning 5′UTRs (Ingolia2018, Tjeldnes2021)
- RCP-seq (Ribosome Complex Profiling): profiles both scanning SSU and 80S elongating complexes and their relationship (Tjeldnes2021)
- Initiation-site-mapping drugs: harringtonine, lactimidomycin, pateamine A immobilize initiating ribosomes; high-dose puromycin drives rapid premature termination producing similar init-specific profile (Ingolia2018)
- Joint analysis of lactimidomycin + harringtonine improves start-site identification by excluding drug-specific artifacts; regression-based combination reveals novel CDSs + short ORFs in mammalian cells (Ingolia2018, Fields 2015)
- Initiation Rate (IR) metric: number of 80S elongating ribosomes relative to SSU scanning (requires SSU profiling); links sequence context (Kozak) to productive elongation (Tjeldnes2021, Archer 2016)
- Scanning Efficiency (SE): number of scanning ribosomes on 5′UTR relative to RNA abundance (Tjeldnes2021)

## Open Questions
- Precise kinetics of scanning (order of binding, on/off rates) — single-molecule methods needed
- Structures of initiation complexes remain incompletely resolved (as of 2019 review)
- How a specific mRNA is selected from the cytoplasmic pool — central open question
- In vivo native mRNA structure (especially protein-bound 5'UTR) largely unknown
- m6A contribution to cellular IRES activity unknown; cell-type-specific structural ensembles not mapped (Leppek2017)
- Whether 4EHP-mediated repression signature on specific mRNAs generalizes across tissues beyond MEFs (Dusp6 upregulation observed in MEFs not brain) (Wiebe2023)
- Strunk2012 cannot formally exclude that 80S-like pre-40S associates with a rare class of size-excluded mRNAs (judged unlikely)
- Mechanism of Rio2 dissociation from 80S-like intermediate IV unknown (Strunk2012)
- How Nob1 + Enp1 + Dim1 dissociate after Rli1-splitting unknown (Strunk2012)
- TE prediction must account for the fact that not all 40S-sized particles are translation-competent — a fraction are QC intermediates
