# 09 — Structure/RBP Effects on TE and Delta-TE Feature Design

> This section covers structure/RBP effects on TE and delta-te feature design. Part 9 of 10.

## 5'UTR secondary structure and initiation

- 5'UTR ΔG/MFE, hairpins, pseudoknots, and uORF folds directly gate ribosome scanning and initiation — ΔΔG across conditions or variants drives ΔTE (Riba-synthesis).
- Quick scanning-level 5'UTR features: ViennaRNA MFE / ensemble ΔG / MEA over sliding 30–70 nt windows is production-grade for feature extraction (Lorenz2011 via Riba-synthesis).
- Predicted base-pair probability matrix (McCaskill partition function, or RNA-FM contact head) gives a position-resolved pairing prior that is more informative than scalar ΔG (Riba-synthesis).
- 5'UTR structural barriers couple to eIF4A-dependence: strong 5'UTR folds impose an ATP-dependent helicase requirement for scanning — delta-te should treat 5'UTR ΔG as a proxy for eIF4A-sensitivity, not a cell-type-invariant feature (Riba-synthesis).
- Kozak context interacts with local secondary structure: base-pairing spanning or just downstream of the AUG can either rescue weak Kozak (by slowing scanning and promoting recognition) or suppress strong Kozak — use combined Kozak-PWM × downstream pairing-probability feature rather than either alone (Riba-synthesis).
- DL 2D predictors (SPOT-RNA, MXfold2, UFold, KnotFold) are useful as auxiliary features but overfit-prone on artificial/designed 5'UTRs (E2Efold flagged; Sato2021, Fu2022 via Yu2022); for therapeutic/synthetic libraries, flag for OOD uncertainty (Wang2025).

## Pseudoknots, IRES, and readthrough

- Pseudoknots near start codons require non-nested predictors: IPKnots, KnotFold (DL), RNA-km zero-shot (Gong2024).
- Viral IRES folds and stop-codon readthrough pseudoknots are canonical tertiary regulators of initiation/termination; RhoFold+ and DeepFoldRNA are the research-grade tools for specific 3D queries on such elements, but too slow for genome scale (Riba-synthesis).
- Multi-conformational states (riboswitches, IRES) are poorly served by single-structure output; diffusion/sampling models (AF3, RNADiffFold, RhoFold+ ensemble mode) are required to expose the functional landscape (Wang2025, Upadhyay2026).
- AF3 is server-only / non-commercial — not pipeline-compatible; AF2-style 3D per 5'UTR is overkill and high-variance on short fragments (Riba-synthesis).

## G-quadruplexes, CNBP, and CDS-internal structure

- G-quadruplexes (Hoogsteen G-tetrads, ion-coordinated) are tertiary structural roadblocks to elongation; detectable via rG4-seq, G4 ChIP-seq, SHALiPE-seq (Yu2022).
- CNBP (ZNF9, 7× CCHC ZnF + RG/RGG) is the cleanest sequence-specific RBP whose binding raises TE by resolving G4/stable G-rich structure in CDS (Benhalevy2017).
  - PAR-CLIP: 8,420 sites on 4,178 mRNAs; 54% CDS, 27% 3'UTR; strong enrichment within first 50 nt downstream of AUG (Benhalevy2017).
  - RRE UGGAGNW (>40% sites), GGA/GGG cores; K_D ≈ 120 nM (2×GGAG) vs >10 µM (UUUU); mutations in G-core abolish binding (Benhalevy2017).
  - KO effect: RPFs −30% on top targets, TE −33%; OE TE +14%; per-cell protein −20% (Benhalevy2017).
  - Ribosome profile signature: upstream pile-up + >200 nt downstream depletion in KO → elongation stalling at G-rich roadblocks (Benhalevy2017).
  - 75% of CNBP sites overlap DMS-seq RT-stops (Guo&Bartel 2016) — structured-region localisation confirmed (Benhalevy2017).
  - Cap-dependent, CDS-embedded, global — not IRES- or TOP-restricted; supersedes earlier IRES-trans-acting/TOP-binder claims (Gerbasi&Link 2007; Iadevaia2008 vs Benhalevy2017).
- Clinical validation: CNBP CCTG expansion → DM2 → reduced global translation, phenocopying KO — delta-te validation set candidate (Benhalevy2017).
- Machinery inference (Guo&Bartel via Benhalevy2017): eukaryotes need ATP-independent G4-resolvers (CNBP) alongside DHX36/eIF4A helicases — delta-te should treat G4-resolution as a two-factor problem.
- CDS-internal G-richness / G4-forming potential in the first 50 nt of CDS is an overlooked TE feature class and should be explicitly engineered (Benhalevy2017).

## CDS structure and elongation

- CDS secondary structure slows elongation (pause sites at strong hairpins, G-rich stalls); ribosome footprint distribution around structured CDS motifs is learnable from Ribo-seq profiles (Benhalevy2017).
- Codon optimality and CDS folding are partially confounded — codon-usage features and structural features should be orthogonalised in feature engineering (Riba-synthesis).

## 3'UTR structure and localization

- 3'UTR carries cis-elements (AREs, GU-rich, CA-rich, miRNA sites, polyA signals) controlling stability, translation, localization via RBP recruitment (Hong2023).
- Localization stem-loops are structural, not merely sequence motifs:
  - oskar 67-nt stem-loop → dynein/kinesin → oocyte localization (Hong2023).
  - CaMK2A Mub/23-nt element → axoplasmic local translation (Hong2023).
  - ACTB ZBP1/IGF2BP1 recognition depends on 3'UTR secondary structure (Hong2023).
- ARE activity is sign-ambiguous (TTP destabilises, HuR stabilises) — ARE count alone is not a sign-consistent TE feature; needs combinatorial RBP-occupancy input (Hong2023).
- 3'UTR binding by CNBP does NOT affect RPFs or abundance — CNBP's structural-resolution effect is CDS-specific (Benhalevy2017).
- APA (short vs long 3'UTR) tunes which miRNA/RBP sites and which localization/translation elements are present — 3'UTR length is a primary regulatory dimension for TE (Hong2023).
- Alternative last exons (~20% of differentially-regulated events in Furlanis2019) directly modify the 3'UTR → couples neuronal splicing programs to Hong's 3'UTR-length-regulates-TE principle (Furlanis2019; Hong2023).

## RBP context and structure-aware encoding

- ~31% of RBPs bind stem-loops (Jolma); SLM (stem-loop model) adds ~4.2 bits over PWM for RBFOX, HNRNPA1, MKRN1, LARP6, RC3H1/2, RBMY1E/F/J — pure PWM is structure-blind (VanNostrand2020; Jolma via section 07).
- 41/86 HTR-SELEX + multi-motif RBNS RBPs need mixture/ensemble encoding, not single PWM (section 07).
- PrismNet (Sun2021 Cell Res) integrates in vivo RNA structure + RBP binding + SNV impact — blueprint for structure-aware TE models (Sun2021).
- SHAPE/DMS in vivo chemical probing = experimental gold-standard for 5'UTR folding; can be hybridised with DL predictors (Calonaci2020 thermo + SHAPE + DCA).

## Do we need explicit structure features, or can we learn from sequence?

- Evidence pulls both ways:
  - Angenent-Mari2020 toehold-switch: seq-only MLP doubled performance vs 30-feature thermodynamic model; adding features on top did NOT help → sufficient data + capacity learns folding implicitly (via Yu2022).
  - PrismNet: explicit in vivo structure data improves RNA-protein interaction prediction over seq-only (Sun2021).
  - Pearce2022: self-attention learns structural patterns from single sequences; MSA-Neff and TM-score essentially uncorrelated (ρ=−0.001 on RNA-Puzzles) → single-sequence structural signal is rich.
- Implication: RNA-FM / RiNALMo nucleotide-level embeddings already encode secondary-structure priors (attention maps correlate with base-pairs); explicit ΔG/pseudoknot features may be partly redundant but add interpretability and OOD robustness (Chen2022; Riba-synthesis).

## Delta-te recommendations — structural feature design

Ordered by effort / yield:

1. **Scalar / window features (cheap, production):**
   - ViennaRNA MFE and ensemble ΔG on sliding 30–70 nt windows over 5'UTR, first 100 nt CDS, full 3'UTR (Lorenz2011).
   - 5'UTR ΔΔG across conditions as eIF4A-dependence proxy.
   - Kozak PWM × downstream pairing-probability cross-feature.

2. **Matrix features (medium):**
   - McCaskill / RNA-FM contact-head base-pair probability matrix for 5'UTR and first 200 nt CDS.
   - G4-forming potential score (quadparser / G4Hunter) in first 50 nt CDS — CNBP axis (Benhalevy2017).

3. **Nucleotide-LM embeddings (production-ready encoder):**
   - RNA-FM (Chen2022) or RiNALMo nucleotide-level embeddings as primary encoder; substitutes for many explicit 2D features.
   - Feed to delta-te head alongside scalar ΔG features for robustness.

4. **3D / tertiary (special cases only, research-grade):**
   - RhoFold+ or DeepFoldRNA for known IRES/readthrough pseudoknots, riboswitches, G4-heavy regions; filter by pLDDT.
   - Ensemble/diffusion sampling (RNADiffFold, RhoFold+ sample mode, AF3 where licence permits) for multi-state elements.

5. **RBP feature channels (see section 07):**
   - RBNS 5mer Z-score or HTR-SELEX PWM+SLM scans over 5'UTR / CDS / 3'UTR — include SLM for the ~31% stem-loop RBPs.
   - 1,282-dim RBP expression vector as cell-type conditioning (DeepRBP shows Spearman 0.85 for transcript usage from RBP expression alone; Sancho2022).
   - Weight features by motif confidence: RBNS+ peaks are ~25% stronger regulators (VanNostrand2020).

6. **Isoform-resolved inputs (required, not optional):**
   - APA + 3'UTR AS + alternative TSS generate distinct 5'UTR/CDS/3'UTR triples per gene per cell type; gene-level TE is an averaging artefact (Furlanis2019; Hong2023).
   - Condition on APA database outputs (PolyASite 2.0, PolyA_DB 3, scAPAdb, TREND-DB).

## Caveats / conflicts

- DL 2D/3D predictors underperform on artificial/de novo designed RNAs (CASP15: DL lags human experts) — synthetic 5'UTR therapeutic libraries are OOD; flag with uncertainty quantification (Wang2025).
- Training-set leakage plagues RNA 3D benchmarks (NucleoSeeker, Upadhyay2026); published numbers overstate capability — use CASP15+ blind sets.
- Non-canonical interactions (INF_nwc) are universally weak across predictors — affects tertiary-structure-dependent regulatory motifs (Riba-synthesis).
- TTP vs HuR on AREs → ARE count is not sign-consistent (Hong2023).
- CNBP effect size (−30% TE on G-rich targets, −20% bulk protein) defines the order-of-magnitude resolution a delta-te predictor must reach (Benhalevy2017).
- A HEK293-trained TE model will not transfer cleanly to neurons without RBP-expression conditioning (Ptbp1↑Vip, Rbfox3↑glutamatergic, Rbm20↑Pvalb; Furlanis2019).
