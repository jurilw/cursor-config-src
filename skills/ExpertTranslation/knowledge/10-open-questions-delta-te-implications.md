This section covers open questions, source conflicts, and delta-te design implications. Part 10 of 11.

## Open Questions — Mechanism
- In vivo structure of native mRNA, especially protein-bound 5'UTR, largely unknown (Hershey)
- Kinetics of noncovalent interactions in initiation: order of binding, on/off rates, modulation by factor levels/PTMs/ordering — unresolved
- Structures of initiation complexes remain incompletely resolved (as of 2019)
- How a specific mRNA is selected from the cytoplasmic pool — central open question
- Cellular IRESes biochemically/structurally uncharacterized relative to viral IRESes; genome-wide screen suggests ~10% of 5'UTRs have IRES activity — validation needed
- Exact mechanism by which eIF2α-P increases leaky scanning of uORFs (TC-less scanning bypass vs altered start-codon fidelity) unresolved
- GADD34/CHOP leaky-scanning enhancement mechanism under eIF2α-P unclear
- Number of mammalian genes following eIF5/eIF1 stringency-sensing paradigm unknown
- ATF4 m6A-fail-safe model (Zhou 2018) vs delayed REI — competing explanations; Dever review argues m6A dampens rather than prevents induction
- S. pombe fil1 regulation mechanism unresolved (Duncan 2018)
- In-cell RNA structure is ATP-dependent, actively remodelled by helicases (eIF4A, Ded1, DHX29, Dhh1, eIF4B); most predicted RG4s are unfolded in cells — hard labels based on ViennaRNA may not match cellular truth (Leppek2017)
- Functional significance of pervasive non-canonical translation (smORFs, uORFs, lncRNA ORFs) remains open — antigen potential + cancer immunotherapy implications (Ingolia2018)
- Causal link between Ribo-seq elongation rate and mRNA decay: direct surveillance by decay machinery (Radhakrishnan 2016) vs indirect via ribosome collisions (Ferrin+Subramaniam 2017; Simms 2017) — unresolved (Ingolia2018)
- Are ribosomes on a single transcript stochastically spaced or metered to avoid collisions? Open (Ingolia2018)
- Biological role of synonymous codon use beyond decoding/tRNA availability — oldest open question in the field; Ribo-seq provides per-position density but no consensus on mechanism (Ingolia2018)
- Many phospho-eIF2α-induced targets lack detectable 5'UTR ribosome occupancy — mechanism of their induction unclear (Ingolia2018)
- Ribosome heterogeneity (composition-specific subpools, RPL10A/RPL38) shapes translational output — extent and rules unknown (Shi 2017; Ingolia2018)
- Whether DDX6 (human DHH1 ortholog) acts as the codon-optimality sensor is unresolved — no cis-regulator to condition on yet in humans
- What triggers age-dependent elongation decrease (Gerashchenko2020) is unknown — ribosomal protein levels? eEF2 phospho? — limits causal modeling
- Whether "slow-mediated decay" is mechanistically distinct from "no-go decay" in humans is still debated (Wu2019 Discussion)
- Whether ribosome modifications (pseudouridylation via dyskerin, rRNA 2'O-Me, RP stoichiometry shifts, Shi2017 ribosome subpopulations) actually cause mRNA selectivity or only reflect concentration effects — unresolved (Robichaud2018, Tahmasebi2019)
- Functional role of condensation itself vs function of its components is hard to disentangle — depleting nucleator proteins causes pleiotropy (Parker2022)

## Open Questions — Measurement
- Ribosome profiling overestimates uORF TEs especially for near-cognate uORFs under stress
- Single-molecule methods needed for precise scanning kinetics
- P-site assignment depends on RPF length and must trim elongation-inhibitor artifacts at CDS ends
- Single-cell Ribo-seq reveals cell-cycle-dependent A-site pausing (GAA pausing in mitosis; 22.7% RPFs on MYL6 have GAA in A-site during mitosis vs 15.4% in other stages; 1.23±0.01-fold avg increase, 41.5% of GAA-containing genes significantly up in mitosis) (VanInsberghe2021) — population-level TE models miss this heterogeneity
- Drug artifacts remaining: cycloheximide peak shifts — need drug-free / rapid-harvest protocols for faithful positional measurements (Ingolia2018)
- How to build a corpus robust across nucleases (MNase vs RNase I), inhibitors (CHX vs none), tissue/cell types, species — direct consequence for delta-te dataset selection
- Spatial and single-cell Ribo-seq data currently outside RPFdb but flagged as important future extension (Wang2024)
- scRibo-seq has lower periodicity + higher length dispersion than bulk — care when mixing corpora
- How to properly score overlapping ORFs (uoORF/intORF/doORF) whose frame mixing degrades PIF and Uniformity → Δ-TE models on mRNAs with dual-frame translation need per-frame-aware labels, not single-ORF labels (Chothani2025 limitation; Deutsch2024 c17norep146 / PSMC5 example)
- How to define "ground truth" translated ORFs for Δ-TE when tryptic-MS coverage is only 0.9% of ncORFs and HLA-MS 24.6% — tiering (Deutsch2024) suggests Δ-TE training can use tiered confidence labels rather than binary translated/non-translated
- Evolutionary-young ncORFs (species-specific, no constraint) are less MS-detected but demonstrably translated by Ribo-seq; should Δ-TE upweight conserved smORFs or model species-young separately? Deutsch2024 shows 37.9% detection for conserved vs 21.5% young <50-codon ncORFs
- Short ncORFs: 28.3% (2,059/7,264) of Mudge set are <25 aa and thus cannot meet HUPO-HPP 2-peptide+18-aa guideline → Δ-TE nucleotide-level models should calibrate accuracy on ORFs <75 nt separately
- Cancer-only peptides (e.g., STK11, ZNF219, CIRBP ncORFs in Deutsch2024): supported only in cancer/immortalized samples → Δ-TE training on healthy body-map may systematically miss disease-state-specific ORFs
- 2.36B of 3.53B (66.9%) non-HLA PeptideAtlas spectra are from cancer/cell-line samples → downstream label-bias risk (Deutsch2024 Box 1)
- HLA immunopeptidomics evidence: should it count as "translated" for Δ-TE supervision? Deutsch2024 proposes yes ("on deck") but GENCODE is reserving protein-coding-gene designation
- Start-codon uncertainty for non-AUG ncORFs → Δ-TE nucleotide model predictions at 5' end of non-AUG ORFs should be treated as lower-confidence labels
- Non-canonical (non-AUG) uORF starts: 45.3% of Ribo-Seq uORFs use CUG/GUG/etc. — most predictive models are AUG-only; blind spot for delta-te

## Open Questions — Modeling
- Whether RNA secondary structure can be usefully added to sequence models — RiboNN ablation shows no gain, but may reflect poor priors rather than absent signal
- Whether G-quadruplex/RG4 features warrant explicit encoding (RiboNN captures only weak RG4 signal)
- Whether protein/amino-acid embeddings or signal peptide features can close the ER/secreted residual gap
- Whether condition-specific covariates (mTOR state, ISR state) can be encoded when they are not sequence-derivable
- Measurement noise caps achievable r2 — unknown ceiling
- Is TE predictable from sequence + RNA-seq at better than PCC 0.78 on coverage / PCC ~0.7 on gene-level? Translatomer's result sets a current ceiling for human Ribo-seq-based supervised models trained on ~33 paired datasets — delta-te should benchmark against this
- Context-comparison training (Riboformer's paired-Ribo-seq framing) is more directly aligned with the "Δ TE" goal than single-condition prediction — is there a training corpus of paired stress/control or cell-type pairs large enough to train a delta-model? Riboformer used ~16 paired datasets
- In silico mutagenesis is the shared interpretation tool (Shao2024, He2024); for delta-te's generative head, the inverse (sequence-design) problem requires a differentiable model over a large receptive field — Translatomer's 65 kb context too wide for efficient gradient-based design; Riboformer's 40-codon window too narrow; transcript-scale (4–16 kb) is design sweet spot
- Are translation-dependent disease variants (He2024: 3,041 ClinVar loci affecting TE but not eQTL) a usable benchmark? Yes — adopt as delta-te's variant-effect benchmark alongside MPRA-style 5' UTR libraries
- Cross-species transfer (human→mouse Ribo-seq) sets a 0.53–0.65 floor for generalisation — delta-te may need joint-species training or sequence-only branch (Translatomer without RNA-seq) that captures species-invariant rules
- Riboformer vs Translatomer resolution conflict: single-codon output needed for elongation pause landscape (Shao2024) but 64-bp bin output suffices for gene-level TE (He2024); delta-te target closer to He2024 regime — single-codon resolution is overkill
- Neither model captures protein output directly — Ribo-seq density is a proxy with known biases (CHX, 5' ramp, 3' drop-off, polyA proximal reads); delta-te labels will inherit these; bias-aware loss or Riboformer-style bias-removal advisable
- Initiation and termination are explicitly excluded by Riboformer (first/last 10 codons dropped); for delta-te these are the most functionally interesting regions (Kozak, uORFs, stop-codon context, 3'UTR) — do not inherit that exclusion
- Ribo-seq protocol variability (CHX-only vs CHX+tigecycline, flash-freeze vs filter + Cm) creates sequence-specific artefacts transferring into predictions; Shao2024 shows protocol-conversion model works; delta-te should either (a) train on harmonised datasets only or (b) encode protocol as conditioning variable
- MPRA variance ceilings: Höllerer prokaryotic RF on 1.2M seqs R²=58% test → ~40% variance is non-additive interaction (27% ANOVA) or noise; Dvir2013/Decoene2018 yeast MPRA model R²≈0.36–0.73 on new contexts → ~30% noise + unmodeled biology; Lin RF AUC 0.908–0.912 for binary top25/bottom25 TE (easier task; ceiling for probing-driven approaches)
- Context-dependent TE prediction at nucleotide resolution will face these MPRA ceilings; MPRA-measured TE has calibration-limited ground truth
- Höllerer: synthetic reporter finding of tRNAfMet-A37↔mRNA-(-1) quadruplet pairing corroborated in endogenous E. coli proteomics → MPRA signals CAN generalize to endogenous genes, at least for additive effects

## Source Conflicts and Notices
- Intermediate file 02 mislabeled: named "Chothani deltaTE" but content is Menon/Rackham/Chothani 2026 smORF signature chapter (Methods Mol Biol 2992, Ch 8); deltaTE methodology now covered in Section 11
- RiboNN and Sonenberg differ on 5'UTR structure importance: Sonenberg posits strong ΔG-proportional eIF4A requirement; RiboNN finds structure features non-useful (may indicate RiboNN captures structure implicitly or priors are inaccurate)
- Yeast vs mammalian divergence on recycling factors: DENR/MCT-1/eIF2D required for mammalian ATF4 reinitiation but NOT yeast GCN4 reinitiation (Gaikwad 2021 vs Bohlen 2020b)
- External PTR reference ref 32 discordant with RiboNN mean TE (r=-0.36, flagged as outlier)
- Polysome data within-lab reproducibility bound r=0.73 — caps any model's observed correlation
- Cycloheximide: early Ingolia reports said "does not affect overall occupancy across CDS"; later (Gerashchenko+Gladyshev 2014; Hussmann 2015) showed peaks shift downstream — both views retained; resolution: CDS-level densities ok for TE, positional features affected
- Periodicity threshold: ORFik Fourier/period-3 cutoff requires ≥1000 reads per length; RibORF (used in RPFdb) has different criteria (3-nt periodic reads, A-site corrected) — results may diverge at low depth
- ORF-classifier negative set: ORFik uses 3'UTR regions; RibORF/RPFdb uses differently — cross-dataset ORF calls are not identical; consensus set (Wang2024, Mudge 2022) is one reconciliation
- uORF translation vs CDS translation correlation direction (Wieder flag): positive (van Heesch, Duffy) vs negative/repressive (Calvo, Ye) — unresolved; relevant for weighting uORF features
- Lin conflict: previous consensus emphasized 5'UTR / CDS-head structure as main TE determinant; Lin2022 shifts emphasis to 3'UTR — delta-te focused solely on 5'UTR may miss dominant signal
- Höllerer conflict: rare-codon "translational ramp" causally linked to tRNA abundance (Tuller2010, Verma2019) REFUTED by 1.2M-variant data; folding explains all. For eukaryotic delta-te, codon-optimality via mRNA stability (Presnyak2015) remains valid but initiation-ramp interpretation must not be assumed
- Species divergence: Lin2022 mESC vs zebrafish structural regulation differs substantially → mammalian delta-te should avoid zebrafish-pretrained structure priors
- Species-level CSC conservation is assay-dependent: SLAM-seq ↔ ORFome ↔ endogenous agree well; TimeLapse-seq agrees; but absolute magnitudes differ → relative (rank) features more transferable than absolute
- HUPO-HPP-qualifying ncORF count: 37 provisional Tier 1A in Deutsch2024 → only 15 after full curation → only 3 annotated by GENCODE as protein-coding so far — tiering deliberately more permissive than GENCODE gene annotation
- Biotype enrichment in HLA-I (uoORF/intORF enriched; dORF/lncRNA-ORF depleted) contradicts uORF>>nuORF>>dORF Ribo-seq abundance order — reflects HLA proteasomal sampling, not translation rate per se
- Window definition for Drop-off varies between Chothani2022 (30-nt centered at stop) and Chothani2025 Methods text (15-bp flank on each side of stop-codon) — numerically equivalent (15+15=30); 92% threshold consistent
- Chothani2022 body-map reports 1,652 nuORFs + 773 dORFs; Chothani2023 Table 1 reports 1,652 nuORFs + 802 dORFs — minor discrepancy likely due to isoform collapsing
- Exact start position of non-AUG ncORFs differs between ORF-caller studies → catalogs harmonize by clustering, but Δ-TE at nucleotide resolution will see start-codon label noise
- ISR direction-conflict: ISRIB promotes brain regeneration and epithelial pulmonary-fibrosis resolution, BUT Sephin1/Raphin1 (ISR activators) rescue Huntington's, MS, CMT1B, ALS, post-infarct AF — same pathway axis, opposite therapeutic sign depending on tissue + injury duration + proteostasis state (Amiri2025-CurrOpin)
- mTOR direction-conflict in skin: both mTORC1 activation (K17) and inhibition (rapamycin rescues Pelo-null) are beneficial in different subcontexts (Amiri2025-CurrOpin)
- 4E-BP direction-conflict in cancer: tumor-suppressor (lost in pancreatic) vs metastasis-suppressor (hyperphosphorylated/high in stage-III esophageal/breast/prostate — opposes metastasis but enables large local tumors) (Robichaud2018)
- eIF2α direction-conflict in cancer: short-term phosphorylation = pro-survival via ATF4; long-term = apoptotic — site-, driver-, time-specific (Robichaud2018)
- eIF3 subunit-level conflict: some subunits (eIF3a/b/c/h/i) oncogenic; others (eIF3e/f) tumor-suppressor; confounded by non-translational functions (cytoskeleton, signaling) (Robichaud2018)
- CSC translation-state paradox: CSCs exhibit LOW protein synthesis (like quiescent adult stem cells) via hypophospho-4E-BPs and/or hyperphospho-eIF2α — meaning within a single tumor, translation-targeting therapy differentially hits bulk tumor vs CSC (Robichaud2018, Amiri2025-RNA)
- Ribosome-scarcity regime flip (Harnett2022): early neurogenesis = elongation-limited (amino-acid identity controls dwell time, A-site variation high); late neurogenesis = initiation-limited (start-codon occupancy high, A-site variation collapses) — same ribosomes, DIFFERENT kinetic regime; TE predictions must be regime-conditioned
- Cell-cycle-independence of stem-cell translation: HSCs cell-cycle-matched still show lower protein synthesis than progenitors (Signer2014) → cell-cycle stage NOT sufficient as state feature; stem-state identity is independent axis (Tahmasebi2019)
- Isoform-level cis context: cancer cells systematically shorten 5'UTR (alt. TSS) and 3'UTR (alt. polyadenylation) → same Ensembl-gene-ID has different TE in tumor vs normal because expressed isoform changes — delta-te inputs must be isoform-resolved, not gene-level
- Strunk2012 vs Shoemaker2012: Rli1/Dom34 implicated in 40S biogenesis (licensing) vs mRNA surveillance + post-termination recycling → dual-function factors; ribosome-density signature alone cannot distinguish which role dominates at a locus
- Some SG-canonical RNAs (ATF4) defy the "low-TE in SG" rule → simple indicator variables for SG-localization can't be treated as TE-repressed (Parker2022)
- G-body / translation-factor granule formation observed in yeast; conservation to mammalian systems partial (CoFe in HeLa) — caution extrapolating (Parker2022)
- Known foundational reference missing from pilot: Kozak 1987 NAR 699-vertebrate-mRNA analysis — empirical basis for GCCRCCAUGG consensus; file empty, needs re-extraction before final distillate

## delta-te Design Implications — deltaTE Method Integration
- deltaTE regulatory taxonomy (forwarded/exclusive/intensified/buffered) provides ground-truth label categories for ML classification of translational regulation mode
- ΔTE interaction coefficient (β3) from DESeq2 GLM is a continuous per-gene score — can serve as regression target or be discretized via FDR threshold into categorical labels
- Three undetermined significance patterns in deltaTE classification are edge cases the ML model should handle: (1) RPF n.s. + RNA sig + TE n.s.; (2) RPF sig + RNA n.s. + TE n.s.; (3) RPF n.s. + RNA n.s. + TE sig
- deltaTE requires matched RNA-seq + Ribo-seq per condition; when using deltaTE labels for training, label quality depends on replicate count (≥3 recommended), sequencing depth (≥20M reads), and batch-effect handling
- deltaTE normalization uses DESeq2 size factors on combined matrix — different from RiboNN's CLR compositional regression; label sets from the two methods may not be directly comparable without harmonization
- Buffered special case (ΔRPF n.s., ΔRNA sig, ΔTE sig) is biologically important: complete translational compensation of transcriptional change; invisible to RNA-seq-only analyses
- Direction logic (sign(ΔTE) × sign(ΔRNA)) for intensified vs buffered is simple but critical classifier; ML model predictions should be validated against this logic
- deltaTE validated on cardiac fibroblast TGFB1 data (Chothani 2019 Circulation 140:937) — 4 patients, pronounced batch effect (~25% variance) — relevant test case for delta-te project

## delta-te Design Implications — Inputs
- Full-mRNA sequence required (5'UTR + CDS + 3'UTR); 5'UTR-only models systematically fail on ORF-dependent effects (RiboNN vs Optimus/FramePool on ORF-swap data)
- Start-codon anchoring of input beats 5'UTR anchoring (ablation-significant, p<2.2e-16)
- Explicit first-nt-of-codon binary channel is important (ablation-significant)
- CDS dominates TE variance (73% length-weighted contribution) — CDS codon identity and N-terminal region are key features
- 5'UTR is information-dense (67% per-nt info) — small number of features with high impact
- Window that includes the first ~12–50 nt of CDS is the most informative for structure-based TE prediction (Dvir2013 ρ=0.42 best at −15..+50) — 5'UTR-only inputs truncate signal; delta-te should include cap-proximal CDS
- Kozak strength is necessary but not sufficient: Cao2021 holds Kozak fixed and still gets up to +452% in therapeutic proteins from upstream 100 bp — non-Kozak 5'UTR carries large orthogonal signal
- Out-of-frame uAUG × context is the single most destructive cis-element (Dvir2013) — delta-te needs explicit uAUG annotation with context-weighted features
- 3'UTR in-vivo accessibility (mESC) is a stronger TE predictor than any 5'UTR structural feature in Lin2022 → delta-te should include 3'UTR embedding (not only 5'UTR)
- UTR contribution dominates over CDS for the Kozak and TOP signals in Translatomer's contribution scores — confirms delta-te premise that UTRs are not optional input
- Length sensitivity: Cao2021 fixed 100 bp (synthetic oligo limit); natural human 5'UTRs median 218 nt, extremes up to thousands — delta-te should handle variable length natively (avoid padding bias that Cao2021 implicitly introduces with CAA-motif padding)
- Inputs must be isoform-resolved, not gene-level (cancer 5'UTR/3'UTR shortening changes TE of same Ensembl-gene-ID) (Amiri2025-RNA)

## delta-te Design Implications — Architecture
- Deep conv tower (~10 ConvBlocks, kernel 5, stride-2 maxpool) sufficient for 13kb receptive field without attention/RNN — 250K params (parameter-efficient)
- MSE multitask across cell types with ensemble of 50 models (nested CV) for robust predictions
- Multitask-then-fine-tune beats training per cell type from scratch (transfer-learning winning strategy)
- Human + mouse training corpus viable (cross-species transfer near within-species); codon-influence conservation r=0.95
- Transcript-scale receptive field (4–16 kb, encompassing full mRNA) is design sweet spot — Translatomer's 65 kb too wide for gradient-based sequence design; Riboformer's 40-codon too narrow
- Model should allow multiplicative/gated interaction between initiation-proxy (5'UTR structure, uORF, IRES) and CDS-codon contribution — ribosome loading modulates magnitude of codon-optimality effect on gene expression (Wu2019 Fig 5); stress state (e.g., HSV-1 infection) flattens optimal/non-optimal gap; strong 5'UTR amplifies optimal-vs-non-optimal fold-change, weak 5'UTR compresses it
- Consider multi-task heads or auxiliary losses (mod-seq, SHAPE-MaP, RBP occupancy) when available; most human transcripts sparsely annotated — embedding-based generalization is right strategy
- Consider global features that are lossy (whole-5'UTR MFE) vs local (sliding-window and tRNA-local ΔG); "scanning only needs local melting" → use window-local features (Leppek2017)
- Explicit positional features for elongation ramp: codons 3–5 (7–15 nt) and codons 6–11 (16–33 nt), motif masks for K|N-Y|I and MSxxxxx
- Abortive translation at codons 3–5 implies branch-point-like discrete events — modeling needs flexibility to learn step functions in position
- Feature engineering lessons (Cao2021 + Wu2019): interaction features (between-bin ratios, sums) matter; GLMNET with interactions rivals tree models on MPRA regression — useful simple baseline
- TE regression directly is entangled with stability — Wu2019 suggests co-modelling half-life and TE; poly(A) is downstream readout, not input; 3'UTR m6A/other features complementary to CDS codon features
- Age-as-covariate warranted if dataset spans ages (elongation drops ~20% by mid-life in liver)

## delta-te Design Implications — Labels
- Compositional-regression TE labels (CLR-normalized residual) preferred over naive log-ratio
- Winsorization for PCR bias
- Per-sample QC: ≥70% RPFs in CDS (RiboNN) or ≥60% 3-nt periodicity (body-map)
- Per-cell-type depth: ≥50M P-site reads (body-map standard)
- Average replicates within cell type; NA if either count is 0 across all samples
- Use v45 Primary (n=7,888) as high-confidence positive set; v45 Comprehensive minus Primary (n=20,471) as weak-positive / silver-standard label
- Use Deutsch2024 Tier 1–2 ncORFs as orthogonal positives (peptide-validated → high priority)
- Body-map 7,767 smORFs (Chothani2022) define the translated-ORF space where pooled Ribo-seq has >80% codon coverage — training/validation ceiling
- Homodirectional uORF-mORF ΔTE → don't train Δ-TE to expect repressive uORF signature by default (Chothani2022)
- Thresholds to expose as configurable: PIF 75.9% / Uniformity 71.3% / Drop-off 92.0% (95th-percentile on annotated CDS)
- Length-dependent: PIF χ² p=1.95e-143 for <100 nt vs >100 nt → stratified evaluation by ORF-length bin mandatory (Chothani2025)
- Rank/relative features more transferable than absolute magnitudes across species (CSC conservation)

## delta-te Design Implications — Feature Coverage
- Must encode sequence features that a translation model should capture:
  - Start codon (AUG + near-cognates with hierarchy CUG > ACG > GUG > AUU/AUA > AUC/UUG)
  - 10-nt Kozak context (-6 to +4), especially -3 purine and +4 G
  - 5'UTR length (detrimental < ~20 nt; cap-proximal AUG penalty < ~32 nt)
  - 5'UTR secondary structure / ΔG (proxy for eIF4A dependence); prefer sliding-window / tRNA-local ΔG over global MFE
  - G-quadruplex presence (may require explicit encoding)
  - TISU, 5'TOP motifs (cell-state-sensitive strata)
  - uORF attributes: uAUG Kozak strength, uORF length (thresholds 13/28/40 codons), intercistronic distance (thresholds 11/79 nt), overlap with mORF, stalling peptides (PPG/PPW/MAGDIS/Pro-CCG), RPE-like upstream elements, AU-rich downstream elements
  - Non-AUG uORF starts (CUG/GUG/etc; 45.3% of Ribo-Seq uORFs)
  - m6A modification (RiboNN cannot encode natively)
  - Strong-TE variant signature: purine at -3 Kozak, no upstream uAUGs unless REI-optimized, weak local folding (efeC > -10 kcal/mol window -15 to +50), 16S-rRNA/scanning-machinery cue match (Petersen2018, Höllerer2023)
  - Dosage-sensitivity-correlated features: 5'UTR length, GC content, MFE, uORF/start-stop presence (Wieder2024)
- Must encode CDS features:
  - Per-codon composition (top positive GCU/GGU/GAU/AAC; top negative AGG/AGA/UCA/UUA)
  - N-terminal region (first ~10 codons ~2× impact)
  - Total CDS length (negatively correlated with TE)
  - In-frame codon register (explicit frame channel needed)
- Must encode 3'UTR features:
  - Length (longer RNAs preferentially partition to SG/P-body/P-granule)
  - ARE density (HuR binding)
  - C-rich elements (PCBP binding)
  - UAGG motifs (hnRNP A2/B1)
  - Poly-pyrimidine tracts (PTBP1)
  - Pumilio sites (Pum1/2)
  - miRNA sites (4EHP/miRISC)
  - BAT element (hnRNP-E1 / EMT)
  - CERT (NRF2 targets)
  - In-vivo accessibility where available (stronger TE predictor than 5'UTR structure in Lin2022)

## delta-te Design Implications — Trans-Factor / Condition Conditioning
- Context-dependent TE requires context labels (cell type, cell cycle stage, stress, drug treatment, nuclease) — not just (sequence → TE) mapping; condition on these covariates
- Global phospho/state features: p-eIF4E, p-4E-BP1/2, p-eIF2α (aggregated over 4 kinases), p-S6, p-eEF2, LARP1 phospho-state, eIF4E:4E-BP ratio
- Cell-state signatures: Myc, Nanog, Pax7, Myf5, MyoD, Sox2, Nestin, Gata1, Bcl11b, Satb2 translation states
- Tissue ribosome heterogeneity features: RPL5/11, 5S rRNA stoichiometry, dyskerin/snoRNA-driven pseudouridylation, rRNA methylation (Robichaud2018)
- tRNA pool + modifications: NSUN2 m5C, PUS7 ψ, TRMT6 m1A (Tahmasebi2019, Amiri2025-CurrOpin)
- RBPs as cell-state readouts: QKI, PUM2, LARP1, LARP4, CELF2, MBNL2, KHSRP, G3BP1, Staufen1, DHX36, HTT, Lin28, PTBP1, HECT-D1, Bmi1, PCBP1, PCBP2, HuR, hnRNP A2/B1 (Chothani2019, Amiri2025-CurrOpin, Ho2020)
- RBP availability must be quantified by polysome engagement (not total abundance) — same cis-sequence (3'UTR ARE) → different TE depending on HuR polysome occupancy → HIF-2α state (Ho2020)
- mRNA-class cis priorities (selectively sensitive strata):
  - Long structured 5'UTR with GC-rich stem-loops → eIF4A/eIF4F-dependent (oncogenic mRNAs)
  - 5'TOP → LARP1/mTORC1 sensitivity
  - IRES-containing → DAP5/eIF4G-dependent (VEGFA, HIF1α, BCL-2, p53, Apaf-1, PD-L1)
  - uORF-bearing → eIF2α-sensitive (ATF4, CHOP, BiP, GADD34, MDM2, Nanog, Myc, Usp9x, Tacc3)
  - G-quadruplex 5'UTR → DHX36-dependent (Gnai2, Anp32e)
  - TISU → eIF4E-high, eIF4A-low
  - BAT → hnRNP-E1 (Dab2, ILEI)
  - CERT → NRF2 targets
  - Pumilio 3'UTR, miRNA-site 3'UTR — regulated accordingly
- Cell-type stratifications needed for training corpus:
  - Brain: excitatory CaMKIIα+ vs inhibitory GAD2+ (GAD67+) neurons; PV+ vs SST+ interneurons; astrocytes vs neurons (Wiebe2023); developmental apical progenitor, intermediate progenitor, early-born Bcl11b+, late-born Satb2+ neurons (Harnett2022)
  - Heart: atrial vs ventricular fibroblast, myofibroblast vs fibroblast, cardiomyocyte, endothelial (Chothani2019)
  - Liver: zone-1/2/3 hepatocytes, biliary epithelial, Kupffer (zone 2 = regenerative)
  - Muscle: quiescent SC, activated SC, myoblast, myotube, regenerating fiber
  - Hematopoietic: HSC (CD34+CD38−) vs HSPC vs lineage progenitor (CD34+CD38+) vs differentiated (Tahmasebi2019)
  - Skin: Lrig1+ epidermal stem cell, committed progenitor, suprabasal keratinocyte, HFSC (telogen vs anagen), M1/M2a/M2c macrophage
  - Testis: spermatogonia, spermatocyte, elongating spermatid (PAIP2a-dependent derepression of Prm/Tp)
  - Tumor: bulk tumor vs CSC (~0.01–1% fraction, MNK1-high, NANOG/SNAIL/NODAL) vs TAM vs MDSC vs T cell
  - ESC/iPSC: naive vs primed; paused (mTOR-inhibitor-induced diapause) vs proliferating
  - Cancer driver substates: BRAF-V600E, NRAS-Q61L, KRAS-G12C, NF1-null, PTEN-null, PI3K-mut, TSC-mut — each tunes eIF4F/MNK/mTOR differently
- Body-map 6 primary cells + 5 tissues from Chothani2022 → directly reusable per-cell-type Ribo-seq TPM values for 7,767 smORFs (Table S6-10; smorfs.ddnetbio.com)
- Fetal / developmental-window stratification template: Gim2025 framework (scRNA-seq integration with LISI QC, 3 trimester bins) for future Ribo-seq fetal data
- Same-sequence-different-TE empirical contrasts (must be reproducible by model):
  - ESC low-TE → EB differentiating high-TE: +60% polysome density, +2× [35S]Met within 5 days LIF withdrawal (Tahmasebi2019)
  - HSC ~30% lower protein synthesis vs progenitor (cell-cycle-matched); 30% change breaks self-renewal (Signer2014)
  - Normal breast tissue vs PyMT tumor: eIF4E^S209A → same mRNAs, blocked translation of Mmp3/Snail only in tumor (Amiri2025-RNA)
  - HFSC telogen vs anagen: IRS progenitors highest translation rate
  - Muscle SC G0 vs GAlert: mTORC1 + p-eIF2α decoupling; HGF-cMet trigger
  - Axolotl vs mouse post-injury: axolotl mTOR hypersensitive → translation ramps; mouse minimally responsive → same ribosomal/antioxidant mRNAs translated only in axolotl
  - DCM vs control heart: same POSTN/LTBP2/ACTA2, elevated TE via PUM2/QKI (Chothani2019)
  - E12.5 vs E15.5 neocortex: same Satb2 mRNA, 1.4× higher TE at E15.5 (Harnett2022)
- Cell-type-specific TE (Cao2021): NeoUTRs show different relative strength across HEK293T, RD, MCF-7, C2C12 → same sequence, different TE; single-cell-type training misses these shifts
- Hypoxia-responsive glycolytic TE regulon as benchmark: GLUT1, HK2, GPI, PFKP, ALDOA, ALDOC, GAPDH, PGK, PGAM1, ENO1/2, PKM, LDHA (Ho2020)

## delta-te Design Implications — RBP / Condensate Context
- O2-sensitive RBPs (PCBP1, PCBP2, HuR, hnRNP A2/B1, PTBP1) redistribute from free to polysome fractions under hypoxia → translational engagement shift, not just expression change (Ho2020)
- Each RBP governs unique but overlapping portfolios of hypoxia-inducible proteins; PCBP1 regulates 8 glycolytic proteins, hnRNP A2/B1 regulates 6; synergy confirmed (hnRNP A2/B1 + PTBP1 double-KD > single-KD for NDRG1) (Ho2020)
- RBP network cooperates with hypoxic translation machinery: HuR + PCBP1 co-IP with eIF5B + eIF4E2 + HIF-2α; HIF-2α (not HIF-1α) co-IPs with PCBP1/hnRNP A2/B1/HuR/PTBP1 (Ho2020)
- HIF-2α depletion reduces hypoxic-RBP association with translating ribosomes and with eIF5B (Ho2020)
- Conservation: hnRNP A2/B1 ↔ C. elegans H28G03.1; HuR ↔ exc-7; deletion mutants show reduced hypoxic lactate/ATP; PhyloGene HuR↔hnRNP A2/B1 Pearson 0.93, Z=8.4 (Ho2020)
- Actinomycin-D experiments: RBP-mediated protein induction independent of mRNA induction → RBPs function as pure TE checkpoint (Ho2020)
- Cytoplasmic repression condensates (low-TE): stress granules, P-bodies, germ granules; share DEAD-box helicases + init factors + Argonautes (Parker2022)
- SG constituents: stalled 48S PIC + RNAs, RBPs, small ribo subunits, metabolic enzymes; nucleators TIA-1, TIAR-1, G3BP1
- P-body constituents: Xrn1, Dcp1/2, Lsm1-7, CCR4-NOT, miRISC, GW182
- P granule constituents (C. elegans): PGL+GLH (liquid core), MEG (gel shell → Pickering emulsion); Vasa, Argonautes (PRG-1), Nanos, piRNAs
- P granule transcriptome: 492 MEG-3-associated mRNAs (Lee 2020 iCLIP); 3'UTR-driven localization; low-ribosome bias
- Rule: transcripts maintain SG association only if translational state already low — repression precedes condensate recruitment (SG/P-body/P-granule)
- Active-translation condensates (ribosome-rich): G-bodies / CoFe granules (glycolytic enzymes+mRNAs; yeast+HeLa); translation-factor granules (yeast, She2p/She3p-polarized); TIS granules (TIS11B + AU-rich 3'UTR like CD47); PCNT mRNA-dynein co-translational localization; DynAPs; β-catenin destruction complex
- Biophysics: phase separation via multivalent weak interactions; RNA itself drives phase separation; long, low-complexity / repetitive sequences and homotypic RNA-RNA interactions are drivers
- Slight bias: longer RNAs preferentially partition to SG/P-body/P-granule; no sharp sequence motif identified
- SG assembly promoted by eIF2α phosphorylation (ISR); TIA-1/TIAR-1 depletion reduces SGs and post-stress viability
- Delta-te features for SG-prone mRNAs: 3'UTR length, ARE density, known SG-proteome-binding motifs
- Surveillance-generated ribo-density artifacts: multiply-spaced upstream cleavages from NGD create "staircase" in ribo-seq; NSD poly-A translation produces terminal/near-terminal reads that should not count as productive TE (Shoemaker2012)

## delta-te Design Implications — Known Gaps to Address
- Signal-peptide / protein-sequence side information likely unlocks remaining variance (ER/secreted residual)
- Chemical modifications (m1Psi, m6A) only addressable via fine-tuning — need modified-base-aware tokenization or supplementary features for therapeutic mRNA
- Condition covariates (mTOR state, ISR state, metabolite levels) are not in the sequence and require either explicit cell-state conditioning or stratified training
- Ribosome profiling noise caps r2; reproducibility bound r~0.73 from orthogonal polysome readouts
- Stringency-sensing uORFs require eIF1:eIF5 ratio or equivalent condition variable to predict condition-dependent shifts
- Cellular IRES contribution currently unmodelable (uncharacterized ground truth)
- Very long transcripts (>13,318 nt) are truncated in current RiboNN input window
- Tissue-specific tRNA charging state and modification enzyme levels (METTL1/WDR4, FTSJ, ADAT3) alter effective codon velocities — unobserved confounders
- Generative design caveat: Cao2021 GA explicitly removes AUGs from candidates; any delta-te generator must enforce this (or equivalent constraint on start-site context) as hard rule — otherwise uORF repression dominates
- Sparsely-observed high-signal elements (TIE, IRES, m6A switches, pseudoknots, RG4, TOP, TISU, polypurine, polypyrimidine motifs): most human transcripts have sparse annotation → auxiliary losses + embedding-based generalization needed
- Ribosome-pool state features likely needed; delta-te nucleotide-only model may be under-specified (Robichaud2018, Tahmasebi2019)

## delta-te Design Implications — Evaluation
- Validate against: polysome ribosome load (r ceiling ~0.73), Eraslan PTR (r~0.52), isoform-specific ribosome load (r=0.41 target), MPRA data (fine-tuning needed), uAUG variant MAPS scores, known 5'UTR disease SNPs
- Test ORF-dependent effects explicitly (ORF-swap Delta-TE) — separates true TE models from 5'UTR-only models
- Nested CV and ensemble predictions for robust metrics
- Report per-cell-type r2 distribution (RiboNN best cells > 0.70, median ~0.62)
- Compensatory mutagenesis is gold standard for structural validation — evaluation should include held-out mutant-pair sets (e.g., Dvir2013 independent G/C-rich pool) and ideally prospective compensatory pairs, not just random hold-outs
- Use LOEUF deciles / HS / TS / DD-dominant gene sets (Wieder2024) as positive controls for "high regulatory demand" — expect higher |delta-te| variance across contexts
- VuTR web tool https://vutr.rarediseasegenomics.org/ — per-gene 5'UTR architecture, Kozak strength, predicted TE (Noderer lookup), gnomAD/ClinVar, UTRannotator effects
- uAUG-creating / uORF-disrupting variants cause haploinsufficient disease (Whiffin2020, Wright2021) — directly relevant variant-effect benchmark
- Adopt He2024 3,041 ClinVar translation-dependent loci (TE-affecting but not eQTL) as delta-te variant-effect benchmark
- Benchmark against Translatomer PCC 0.78 (coverage) / ~0.7 (gene-level) ceiling and aim for clear separation
- Validate cross-species transfer floor: human→mouse 0.53–0.65
- Stratified evaluation by ORF-length bin (PIF χ² p=1.95e-143 for <100 nt vs >100 nt; Chothani2025)
- Validate against dosage-sensitivity endogenous features (LOEUF, HS/TS/DD-dominant) as orthogonal to MPRA signals (Wieder2024)
