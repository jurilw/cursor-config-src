# 07 — RBP-Mediated Regulation of Translation, Decay, Localization

*This section covers RBP-mediated regulation of translation, decay, localization. Part 7 of 10.*

## Translation regulation

### Translation enhancement
- **CNBP / ZNF9** (CCHC-type ZnF, 7 tandem CCHC ZnF + 1 RG/RGG); exclusively cytoplasmic in HEK293; co-sediments with 40S, 80S, polysomes (Benhalevy2017).
- PAR-CLIP on FH-CNBP iso3 HEK293: 8,420 sites on 4,178 mRNAs; 54% CDS, 27% 3'UTR; sharp peak in first 50 nt downstream of AUG start (Benhalevy2017).
- RRE: **UGGAGNW** (>40% of sites); other G-rich motifs with GGA/GGG cores; often multiple RREs per site (Benhalevy2017).
- In vitro K_D: ≈120 nM (2×GGAG), ≈330 nM (1×GGAG), >10 µM (UUUU); both CCHC ZnF and RG-rich domain required for high affinity (Benhalevy2017).
- CRISPR KO + siRNA in HEK293:
  - mRNA abundance: ~+2% on targets (not a decay factor) (Benhalevy2017).
  - RPFs: **−30%** on top 243 targets (>500 XL reads), p<2.2e-16; −9% on 1,761 single-site targets (Benhalevy2017).
  - **TE (log2 RPF/RNA): −33% on top targets at KO; +14% on top 509 targets at overexpression**; scales with crosslink count / site number (pSILAC) (Benhalevy2017).
  - Per-cell protein: ~−20% in KO (4,887 proteins, pSILAC) (Benhalevy2017).
- Mechanism: resolves/prevents **G-quadruplexes** and other G-rich roadblocks in CDS; CD spectra show CNBP blocks G4 formation concentration-dependently; SHAPE shows CNBP sites paired in vitro; 75% of sites overlap Guo&Bartel DMS-seq RT-stops (Benhalevy2017).
- Signature: ribosome density rises upstream, drops sharply >200 nt downstream of CNBP sites in KO (stalling at G-rich roadblocks) (Benhalevy2017).
- 3'UTR binding does **not** affect RPFs or abundance — regulatory effect is CDS-specific (Benhalevy2017).
- Distinct from ITAFs: CNBP enhances translation **globally** across thousands of mRNAs, cap-dependent, CDS-embedded (Benhalevy2017).
- Clinical: DM2 (CCTG intron-1 expansion) → reduced CNBP → reduced global translation — phenocopies KO (Benhalevy2017).
- Candidate ATP-independent G4-unfolder (cf. DHX36/eIF4A); LIN28 CCHC ZnFs also recognise GGAG (Benhalevy2017).

### Translation repression
- **DDX6**: strong 3'UTR eCLIP; KD → mRNA upregulation; classical decay/translation repressor (VanNostrand2020).
- **DDX3X, LARP4, RBM15**: same decay-factor class (eCLIP ↔ upregulation-on-KD) (VanNostrand2020).

## RNA stability / decay

- DE pipeline: Salmon v1.1.0 (--gcBias) → tximport v1.14.2 → CQN v1.32.0 (GC + length) → DESeq2 v1.26.0 (P<0.05, padj<0.05); bins strong |log2FC|≥2, mod 1–2, weak ≤1 (VanNostrand2020).
- **Decay factors (KD → up):** DDX6, DDX3X, LARP4, RBM15 (VanNostrand2020).
- **Stabilisers (KD → down):** IGF2BP3, FMR1 (known m6A-marked mRNA stabiliser), AKAP1, APOBEC3C, CPSF6, DDX55, TIAL1 (VanNostrand2020).
- **UPF1** (NMD) correlates only at higher enrichment cutoffs (VanNostrand2020).

## Splicing regulation

- RNA splicing map = meta-exon eCLIP enrichment vs KD-responsive events; 203 matched eCLIP/KD pairings on 139 RBPs (VanNostrand2020).
- Tools: rMATS v3.2.1.beta (SE, MXE, A3SS, A5SS, RI), |ΔΨ|>0.05, P<0.05, FDR<0.05; MISO v0.5.2 for tandem 3'UTR. Strength bins: strong ≥30%, mod 15–30%, weak 5–15% (VanNostrand2020).
- Classical dichotomy confirmed unbiasedly:
  - **SR proteins** (SRSF1/7/9, TRA2A) → exon repression-on-KD (activators).
  - **hnRNPs** (HNRNPC/K/L/M/U/UL1/A1, PTBP1=HNRNPI, FUS=HNRNPP2, PCBP1/2=HNRNPE1/2) → activation-on-KD (silencers) (VanNostrand2020).
- Position grammar: **RBFOX2** downstream-proximal intron → KD-excluded exons (downstream activator); **PTBP1** upstream-proximal intron → KD-included exons (upstream silencer) — matches Witten&Ule 2011 (VanNostrand2020).
- **5'SS upstream of cassette exons has greater eCLIP enrichment than exon-flanking introns** — underappreciated regulation target (VanNostrand2020).
- Co-regulation: QKI + RBFOX2 correlate in HepG2 (R²=0.19, P=1.2e-5); TIA1/TIAL1 overlap binding but splicing poorly correlated (R²=0.03) (VanNostrand2020).
- **AQR** (helicase, spliceosome): >13,000 splicing changes on KD, 3× any other RBP; spliceosome RBPs dominate and excluded from constitutive-vs-AS analysis (VanNostrand2020).
- Cell-type specificity: **Rbm20 ↑ Pvalb; Ptbp1 ↑ Vip; Rbfox3 (NeuN) ↑ glutamatergic**; classical splicing factors (Hnrnpa2b1, Hnrnpl, Srrm1) pan-neuronally expressed (Furlanis2019).
- Functional swap in N2A: Ptbp1 co-expression shifts Gabrg2/Kcnq2 splicing to Vip pattern; Rbfox3 shifts Grin1 to Scnn1a pattern — endogenous RBP abundance drives cell-type splicing (Furlanis2019).
- Iconic cassettes: Gria1 flip/flop (ex16/17) DR between CA1/CA3; Nrxn3 exon 22 DR CA1 vs L4 Scnn1a (Furlanis2019).

## Cell-type-resolved translation (RiboTRAP)

- HA-Rpl22 conditional + anti-HA IP → ribosome-engaged mRNA from CaMKII+, Scnn1a+ L4, Sst+, Pvalb+, Vip+, Grik4+ CA3, CA1; paired-end 100bp isoform resolution on >12,000 genes/sample (Furlanis2019).
- Maps the **translating** transcriptome — asks whether RNA-seq-detected isoforms are actually ribosome-loaded (Furlanis2019).
- DR splicing events (|log2FC|≥1, p≤0.01): 261 CaMKII, 165 Scnn1a, 85 Sst, 316 Pvalb, 373 Vip (Furlanis2019).
- Segregates close populations: CA1 vs CA3 253 DR exons (177 genes); L4 vs CA1 276; neocortex Sst vs hippocampus Sst only 151 — subclass > anatomical position (Furlanis2019).
- Event types: cassette most frequent; ALEs ~20%; **microexons (3–27 nt) 3.8–5.3% of DR vs 2.8% baseline** (Furlanis2019).
- Alternative TSSs drive 30–60% of DR isoforms → 5'UTR and N-terminal variation (promoter/enhancer contribution, not only splicing) (Furlanis2019).
- GO of DR-by-splicing genes: 2–4× higher enrichment than DE genes; synaptic/intrinsic-neuronal almost exclusively — adhesion (Cntn4, Cntnap2, Ncam1, Nlgn1, Nrxn3, Nfasc, Ptprs, Robo2), Ca channels (Cacnb2, Cacnab4, Cacna1g/d), release (Rims, Synj1, Stxbp1, Syt17, Unc13b), receptors (Grm1/5, Gria1/2, Grin1, Gabrg2, Shisa9), scaffolds (Camk2, Dlgap1/2, Rapgef4, Shank3, Tiam1), K+ channels/motors (Kcnc2/3, Kcnip1/4, Kcnn2, Kcnq2) (Furlanis2019).
- Takeaway: RBP identities and splicing choices are **not uniform across cell types**; isoform-resolved translation is the biological reality for delta-TE modelling (Furlanis2019).

## Subcellular localization → RNA class

- **Nucleoli**: 45S pre-rRNA, snoRNA; 18 known rRNA processors (BOP1, UTP18, WDR3) + 15 new nucleolar RBPs; AATF, PHF6, UTP3 novel 45S binders (VanNostrand2020).
- **Nuclear speckles**: 14/18 RBPs with ≥5× snRNA eCLIP enrichment are speckle-localised (P=0.016 Fisher); speckle-localised RBPs regulate more splicing events (VanNostrand2020).
- **Mitochondria**: 42 RBPs; H-strand QKI, TBRG4; L-strand GRSF1, SUPV3L1; both strands FASTKD2, DHX30. **DHX30** has a novel H-strand stem-loop site downstream of all mito genes — candidate H-strand termination signal (VanNostrand2020).

## RBP × chromatin interplay

- ChIP-seq: 52% HepG2 / 64% K562 of surveyed nuclear RBPs yield reproducible peaks (SPP + IDR 0.05); **avg 6% eCLIP↔ChIP overlap** — largely distinct layers (VanNostrand2020).
- Gene-body co-occurrence: HNRNPK + PCBP1 + PCBP2 poly(rC) family (not U2AF2); HNRNPK ChIP shifted slightly upstream of eCLIP (VanNostrand2020).
- RBFOX2 ChIP validates Pol II-coupled splicing (matches Wei2016); POLR2G, GTF2F1 also ChIP-positive — TF-like RBPs (VanNostrand2020).

## Predicting RBP-gene regulation from expression alone — DeepRBP

- Goal: infer RBP–gene pairs from bulk RNA-seq without CLIP (Sancho2022).
- Inputs: 1,282 RBP expression (Sebestyén 2016, log2(TPM+1) z-scored, truncated (−2,+2), mapped [0,1]) + 1,040 gene TPM values; 11,462 transcripts; gene set = 89 cancer-splicing + 900 cancer-driver + 736 COSMIC, multi-transcript only (Sancho2022).
- Architecture: fully-connected MLP, 2 hidden layers (1024, 128), ReLU, batch-norm, sigmoid output enforcing per-gene transcript-fraction = 1; loss = MSE on log2(pred TPM+1), pred TPM = frac × gene TPM (Sancho2022).
- Training: TCGA 9,185 tumour + 727 normal, 80/20; 100 Optuna TPE trials; AdamW LR=1e-3 batch=128 1000 epochs; final layer kept small because "RBPs aggregate in small groups to regulate splicing" (Carazo 2019) (Sancho2022).
- Performance: transcript Spearman 0.854 TCGA / 0.831 GTEx; Pearson 0.979 / 0.951; isoform-usage sum≈1 for 98.5% TCGA / 96.7% GTEx genes (Sancho2022).
- Explainability: DeepLIFT (Shrikumar 2017) with all-zero "knockout" reference (median reference worse); per-sample RBP×transcript scores collapsed via t-stat; RBP-to-gene aggregation via max|abs| across transcripts (Sancho2022).
- Validation: POSTAR3 AUC 0.7031±0.05 (AML/KICH/HCC); real-KD separation significant at RBP-gene level for TARDBP, RBM47, TAF15, TARDBP (GSE77702), P<1e-2; MBNL1 non-significant; **gene-level difference not significant — only RBP-level is** (DeepLIFT modifies RBP inputs) (Sancho2022).
- Output: 303 novel HCC RBP-Gene candidates (e.g. SRSF1+SRSF7 on ENSG00000176105; SRSF1 on ENSG00000183579) (Sancho2022).
- Caveat: pure expression model — cannot separate **direct** from **indirect** regulation; output is "functional coupling" not binding (Sancho2022 vs VanNostrand2020).

## Cross-paper conflicts and methodological caveats

- VanNostrand (in vivo eCLIP+KD, 2 cell lines) and DeepRBP (predicted from TCGA, 33 cancer types) both use POSTAR3-style ground truth; DeepRBP trades direct binding evidence for tissue breadth.
- VanNostrand identifies **direct** DDX6 / IGF2BP3 / FMR1 stability roles (eCLIP + KD); DeepRBP cannot (VanNostrand2020; Sancho2022).
- Jolma's ZC3H12 splice-donor binders absent from VanNostrand eCLIP atlas — open TE question.
- **eCLIP artifact warning**: Ray/Kuret ucRBP analysis — G/GC-rich peaks are frequently shared across unrelated RBPs and often reflect non-sequence-specific binding; Ray's list excludes most non-canonical RBPs. DeepRBP's 1,282-RBP input (Sebestyén) likely includes ucRBPs/nsRBPs, which may be legitimate covariates but not sequence-specific regulators. Prefer canonical RBD-containing RBPs (RRM, KH, CCCH-zf, CCHC-zf) with RBNS/HTR-SELEX validation for feature encoding.

## Implications for delta-TE encoding

- **Feature encoding**: VanNostrand RBNS motifs + Jolma HTR-SELEX PWM/SLM = best-grounded per-RBP sequence features. 5mer Z-score vectors or full PWM/SLM scans on 5'UTR / CDS / 3'UTR both viable (VanNostrand2020; Jolma).
- **Conditioning vector**: DeepRBP shows 1,282-dim RBP-expression vector alone predicts transcript usage at Spearman 0.85 — supports RBP expression as cell-type conditioning input (Sancho2022).
- **Cross-cell-type invariance**: VanNostrand — peaks preserved when expression matched → model RBP sequence preference as cell-type-invariant and activity as expression-modulated.
- **Exclusion list**: drop nsRBP/ucRBP generic G-rich eCLIP features (Ray/Kuret).
- **Motif-confidence weighting**: RBNS+ peaks are ~25% stronger |ΔΨ| on KD — weight features by in-vitro motif confidence (VanNostrand2020).
- **Structure-aware**: 31% of RBPs bind stem-loops (Jolma); SLM adds ~4.2 bits vs PWM — use for RBFOX, HNRNPA1, MKRN1, LARP6, RC3H1/2, RBMY1E/F/J.
- **Multi-motif RBPs**: 41/86 HTR-SELEX + multi-motif RBNS RBPs need ensemble/mixture encoding.
- **Splice-site priors**: 5'SS upstream of cassette exons (VanNostrand2020) and splice-donor binders ZC3H12A/B/C, ZRANB2 (Jolma) = hotspots for feature windows.
- **Isoform resolution is mandatory**: Furlanis2019 shows cell-type splicing/TSS choices reroute which isoform reaches ribosomes — gene-level abstraction loses the actual translated mRNA.
