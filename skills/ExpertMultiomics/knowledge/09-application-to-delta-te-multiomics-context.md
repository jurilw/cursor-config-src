# 09 — Application to delta-te: multi-omics conditioning for context-dependent TE

## Executive summary

Delta-te is a nucleotide-level model that predicts translation efficiency (TE) from mRNA sequence. As specified, the model takes a transcript sequence and emits a TE score; it does not receive any cell-context input. That architectural choice is the load-bearing problem this section addresses. The cis-trans split that Polly formalises in §02 (sequence-encoded cis features × cell-state-encoded trans factors → observed TE) implies that a pure-sequence model can only ever predict the *cell-population-averaged* TE for whichever Ribo-seq compendium it was trained on. Empirical evidence from single-cell Ribo-seq makes this concrete: VanInsberghe 2021 shows that the *same codon* (GAA) is paused 1.5× more in mitosis than in interphase, and that codon-occupancy shifts of 1.23 ± 0.01-fold affect 41.5% of detected GAA-containing genes across cell-cycle clusters — these are differences that *no* sequence-only model can recover, because the sequence is identical across the snapshot [VanInsberghe 2021]. Omi's contribution to delta-te is therefore to specify a *cell-context vector* `c` that conditions the sequence-to-TE mapping: what to put in it, where to source it, how to evaluate it, and what *not* to claim it can do. This section organises that contribution around three conditioning strategies (curated trans-factor vector, pretrained cell-state embedding, joint multimodal training), with data sources, evaluation playbook, and a phased recommendation that defers the most ambitious strategy to thesis Stage 2.

The section reads cumulatively. §9.1 frames the why. §9.2 enumerates the three strategies. §9.3 lists the data sources for each. §9.4 specifies the evaluation playbook. §9.5 gives a concrete phased recommendation. §9.6 declares what Omi explicitly cannot tell the delta-te builder. §9.7 closes with three open hooks for the delta-te paper.

---

## 9.1 Why context-conditioning matters for TE

Translation efficiency at a given transcript = (sequence-encoded propensity) × (cell-state-encoded factor availability). Polly's §02 gives the cis/trans decomposition; Omi gives the *trans* side. Without `c`, delta-te is architecturally incapable of representing:

1. **Cell-type-dependent TE.** A neuron and a hepatocyte translate the same mRNA at different efficiencies — different eIF abundance, different tRNA pool, different RBP repertoire, different ISR tone. The mRNA sequence is invariant; the TE is not.
2. **Cell-state-dependent TE (within one cell type).** VanInsberghe 2021 supplies the canonical evidence: in unperturbed RPE-1 FUCCI cells, 10 codons change their A-site/P-site occupancy frequencies significantly across the cell cycle (P_adj < 10⁻¹⁵, Wilcoxon rank-sum) [VanInsberghe 2021]. GAA is the headline: 5.6% ± 0.07% of RPFs in mitotic cells vs 3.8% ± 0.01% in other stages (P < 2×10⁻¹⁶), global mean fold-change 1.23 ± 0.01, affecting 41.5% (165/398) of GAA-containing genes detected across ≥3 clusters. Other A-site-only changes: GAG, AUA increase in mitosis; CGA decreases. AUA pausing peaks specifically in *late* mitosis, revealing sub-mitotic-phase resolution that no bulk Ribo-seq can detect.
3. **Stress-state-dependent TE.** The HEK293T Arg/Leu starvation experiment in the same paper makes a sharper point [VanInsberghe 2021]:
   - Pseudo-bulk: Arg-starvation increases CGC + CGU codon occupancy (CGC, CGU = Arg codons most affected); Leu-starvation increases UUA occupancy only.
   - Single-cell: only **41/155** cells show Arg pausing and **24/202** show Leu pausing — the response is *heterogeneous within a clonal population*.
   - Pausing cells cluster by cell-cycle state: **89.7% of Arg-pausing cells are in S phase** (clusters 1 + 2, late-S + early-S); CGC p = 0.0096, CGU p = 0.014 (Fisher's exact). Leu-pausing is not cell-cycle-associated (UUA p = 0.33).
   - Mechanistic reading: S-phase cells devote **6.8% ± 0.1%** of RPFs per cell to histone production; histones are highly CGC/CGU-enriched (Extended Data Fig 6a, HGNC group 864), so S-phase cells have higher Arg-tRNA(CGC/CGU) demand → are uniquely susceptible to Arg-limitation pausing [VanInsberghe 2021].

> "While these observations again suggest that these site-agnostic increases reflect a change in codon usage, the increased demand for arginine may indicate why HEK 293T cells in S phase are more susceptible to arginine limitation." [VanInsberghe 2021]

The implication for delta-te is unavoidable: a useful TE predictor must condition on cell-state at the *cell-level*, not the gene-level, because the pausing is global (genome-wide) within a state rather than gene-specific within a population.

A secondary point from the same paper: **codon-context** (adjacent identical codons) creates strong local pausing hot-spots that may dominate gene-level TE [VanInsberghe 2021]. The H3C2 case study makes it concrete:

> "The most prominent of these regions includes two successive CGC codons (Fig. 2e), potentially explaining the increased density at this location compared with other identical codons on this transcript. Additionally, these repetitive codons may cause the increase in CGC and CGU occupancy downstream of the A and P sites." [VanInsberghe 2021]

Implication: codon adjacency matters more than codon count. Delta-te's sequence module needs at least local-window resolution around the codon of interest — a sequence-level effect orthogonal to but *interacting with* the cell-state conditioning.

**[Caption — VanInsberghe 2021 Fig 2/Extended Fig 6/7]** Cell-cycle-resolved codon occupancy in unperturbed RPE-1 FUCCI cells (10 codons significant at P_adj < 10⁻¹⁵). Two classes: (i) site-agnostic (e.g. UGC ~1.4× more common in all RPF sites in G0/late-G1 [1.06% ± 0.003%] than mitosis [0.78% ± 0.002%, P < 2×10⁻¹⁶]) — reflects codon usage of which genes are translated; (ii) site-specific A-site changes (GAA, GAG, AUA increase in mitosis; CGA decreases) — reflects elongation dynamics. Histone CGC/CGU peak in late-S synchronously with histone translation.

> "These global stage-specific changes to A-site pausing may reflect global alterations in translation elongation dynamics during mitosis." [VanInsberghe 2021]

The cis-trans split is therefore not a stylistic choice. It is empirically forced.

---

## 9.2 Three conditioning strategies

Omi proposes three strategies for the cell-context vector `c`, in order of increasing ambition and decreasing immediate tractability.

### Strategy (a) — Curated trans-factor vector

A hand-curated, low-dimensional `c ∈ ℝ^k` (where k is ~50–500) whose entries are the abundances (TPM, or rlog-transformed counts) of a chosen set of trans factors known to modulate translation: eIFs (1A/2/3/4A/4E/4G/5A/5B…), 4E-BPs, mTOR pathway components, ISR components (GCN2, PERK, eIF2α-P proxy), eEFs, RBPs with known TE-modulating roles (PUM1/2, ELAVL1, IGF2BP1/2/3, LARP1, FMR1, …), the canonical tRNA-synthetase set, key methyltransferases for m⁶A, ψ, m⁵C, and a handful of cell-cycle / stress markers.

- **Pro.** Interpretable per-dimension. Tractable to obtain from a single bulk RNA-seq library, so easy to source for every Ribo-seq dataset. Embeddable as a small MLP-projection into the delta-te sequence backbone.
- **Con.** *Curation is the bottleneck.* Omi cannot guarantee the trans-factor list is complete; novel TE-modulating factors will be missed. The vector is *as informative as the curator is biased*.
- **Recommended provenance.** The list should be assembled jointly by Polly (translation factors), Riba (RBPs and modifications) and Mol (modified-nucleotide effects), with Omi providing the bulk-RNA-seq expression matrices via Expression Atlas / GTEx [George 2023].

### Strategy (b) — Pretrained cell-state embedding (Geneformer / scFoundation / scLDM)

A pretrained cellular foundation model (FM) emits an embedding `e_cell ∈ ℝ^d` (d ~ 256–512) for any input cell, given its full gene-expression vector. Delta-te uses `e_cell` as `c`.

- **Pro.** No curation. Captures whatever the FM has learned to encode. Already standardised across many groups. Compatible with retrieving `e_cell` for *new* cells/donors at inference time.
- **Con.** Opaque per-dimension. Quality of `e_cell` for the TE-conditioning task is *not* what the FM was optimised for. Wang 2025's Islander result is a direct warning: scIB metrics alone can be trivially maxed out without preserving biology [Wang 2025]. Use scIB *and* scGraph (§9.4) before trusting any embedding as `c`.
- **Implementation.** Bunne 2023's UR + VI framing is the precise architectural blueprint [Bunne 2023]:
  - "Cellular UR" = `e_cell` from a pretrained FM.
  - "Molecular UR" = transcript-sequence embedding from delta-te's sequence backbone (RNA-FM / UTR-LM / Saluki-style).
  - "Manipulator VI" = the conditional head that maps (`e_cell`, `e_seq`) → TE.
  - **Bunne et al. explicitly endorse building Manipulator VIs over conditioning embeddings** for context-aware perturbation response — structurally identical to delta-te's task [Bunne 2023].
- **Candidate FMs.** scGPT [Cui 2024], Geneformer [Theodoris 2023], UCE, GenePT, SATURN, scBERT [Yang 2022], scFoundation. Each makes different design choices (tokenisation, masking, training objective); Omi makes no a-priori recommendation between them — they should be benchmarked against the §9.4 scIB + scGraph + perturbation-recovery rubric.

### Strategy (c) — Joint end-to-end multimodal training

Train a single transformer that consumes nucleotide tokens *and* gene-expression tokens (or chromatin / proteome tokens) jointly, with hybrid intra/inter-modal attention. This is the Cui 2025 paradigm [Cui 2025]:

- **Hybrid attention.** Intramodal attention over nucleotide tokens (sequence FM, like RNA-FM / UTR-LM); intermodal/global attention bridging sequence tokens to cell-state tokens (scRNA / chromatin / proteome) [Cui 2025].
- **Prompt-token conditional generation.** Condition delta-te on `<celltype:hepatocyte>` `<t=stress>` prompt tokens; the same model handles all contexts [Cui 2025].
- **Cross-modal bridge mRNA → protein.** The long-arc target the entire delta-te programme attacks; Cui 2025 explicitly endorses task-token-controlled generation as the way to learn this [Cui 2025].
- **Knowledge-graph initialisation.** node2vec on Reactome / GO can warm-start gene-token embeddings — directly applicable if gene-level conditioning tokens are used alongside nucleotide tokens [Cui 2025].
- **Pro.** Maximum representational power. Can learn cross-modal interactions Omi cannot enumerate.
- **Con.** Compute-heavy. Data-hungry. Requires paired (Ribo-seq, scRNA-seq, perturbation) data at scale that is currently scarce. Hard to ablate against simpler baselines.
- **Recommendation.** Reserve for thesis Stage 2 or a follow-up paper (§9.5).

### Strategy choice as ablation tree

The three strategies are not exclusive. They form an *ablation tree*: (a) is the minimal-viable conditioning; (b) is the obvious upgrade; (c) is the moon-shot. Delta-te should be evaluated against the sequence-only baseline *and* against (a) and (b), with (c) added if compute permits.

**Mean-centred cosine as the right contrastive metric.** Littman 2025's lesson generalises: subtract the average context-response to focus on the *differential* effect of the specific cell state — directly parallels the delta-TE concept [Littman 2025]. Use mean-centred cosine for context-dependent prediction evaluation rather than raw cosine.

---

## 9.3 Data sources for each strategy

### 9.3.1 Bulk RNA-seq atlases — for Strategy (a) and as supplement to (b)

- **Expression Atlas + SCEA [George 2023].** Baseline expression matrices (proteomics + transcriptomics) for >60 organisms, gene-centric. Directly usable as cell-state context vectors for TE conditioning. SCEA's `authors cell type → ontology labels` provide consistent labels across studies → enables reusable cell-state conditioning tokens for the delta-te model [George 2023].
- **GTEx.** Provides tissue-level bulk RNA-seq across ~50 human tissues. Use as the human bulk reference for cell-type-mixed contexts. (Per Littman 2025: "sparse Ribo-seq screens across many cell lines/tissues are more valuable than exhaustive profiling of one cell line" — argues for assembling Ribo-seq across as many GTEx-equivalent contexts as possible rather than going deep on K562 [Littman 2025].)
- **Cell-type deconvolution from bulk RNA-seq → enables retrofitting translation-efficiency training data (which is often bulk Ribo-seq) with implied single-cell composition vectors** [George 2023]. This is the key trick for inheriting the large body of bulk Ribo-seq compendia: deconvolve the matched bulk RNA-seq, attach a composition vector to each Ribo-seq sample, and treat the composition vector as a low-resolution `c`.
- **alevin-fry / unspliced-transcript snRNA-seq pipeline** is the recommended choice when introducing pre-mRNA-aware references — relevant when TE must distinguish nuclear pre-mRNA from cytoplasmic mature mRNA [George 2023].
- **Plant single-cell scarcity caveat [George 2023].** SCEA shows plant scRNA-seq is sparse (e.g. *A. thaliana* 13 datasets vs 625 bulk) → delta-te cross-species training/validation in plants will rely heavily on bulk-with-deconvolution rather than native scRNA conditioning.

### 9.3.2 Single-cell RNA atlases — for Strategy (b)

- **Human Cell Atlas (HCA), CellxGene, Tabula Sapiens.** Source the pretrained cell-state embedding from FMs trained on these.
- **Cross-species support.** Tabula Muris, Tabula Microcebus, Fly Cell Atlas, Aging Fly Cell Atlas, Zebrahub all relevant for cross-species generalisation of delta-te [Bunne 2023]: "diverse, organism-wide profiles of species spanning evolutionary history, across perturbations and under various conditions".

### 9.3.3 Single-cell Ribo-seq — for direct training signal where available

- **VanInsberghe 2021** is the foundational scRibo-seq paper. Cell counts: 155 + 202 in the Arg/Leu starvation experiment; ~350 cells in primary tissue applications [VanInsberghe 2021]. Per-cell ceiling: ~10k unique reads/cell. Practical implication for delta-te:
  - Very sparse RPF distributions per gene per cell.
  - Random-forest MNase-bias correction must be applied (or the relevant offset distribution learned), otherwise A-site positioning is sequence-confounded [VanInsberghe 2021].
  - Cell-cycle phase is best provided as a covariate inferred jointly from RPF-per-CDS counts + FUCCI / surrogate markers.
  - For primary tissue applications (~350 cells), low-N regime benefits from foundation-model pretraining (scLDM-style cell embedding).
- **Follow-up scRibo-seq protocols** (post-VanInsberghe) — Omi flags these as the natural data sources for direct cell-state-conditioned TE training but cannot guarantee specific protocol lists; Polly's §06 covers the methodology.

### 9.3.4 Proteomics — for output-side validation

- **HPA, PaxDb.** Steady-state protein abundance per cell type / tissue. Use as a sanity check on predicted TE × mRNA-abundance → protein-abundance (with rate caveats; protein turnover decouples this in long timescales — see §9.6).
- **ncORF translation evidence [Deutsch 2024]** — see §9.3.5.

### 9.3.5 ncORF translation evidence — the Tier system

Deutsch 2024 supplies the *validation template for any TE model that predicts non-canonical translation* [Deutsch 2024]. If delta-te predicts that a 5′UTR uORF is translated, or that a specific 3′UTR has dORF translation, the proteomics gold standard is the Tier system: Ribo-seq + tryptic MS + HLA-I MS, with manual spectral inspection.

Critical numbers:
- **ncORFs are detectable in HLA-I (24.6%) but rare in tryptic MS (~0.9%)** [Deutsch 2024]. The asymmetry means that any delta-te prediction of microprotein-producing ncORF translation should be benchmarked against **HLA-I immunopeptidomics**, not only against shotgun proteomics. PeptideAtlas HLA build is the natural test set.
- **Determinants of HLA-I detectability** (sequence length, IEP, expression level, evolutionary age) are also determinants for *which* of delta-te's predicted translation events will be experimentally verifiable. A young, very short, lowly-expressed predicted ORF will likely fail external validation regardless of correctness [Deutsch 2024].
- **HLA-class-I-only signal also implies a quality-control link**: ncORF translation that is captured by HLA-I but invisible to HLA-II/tryptic likely reflects ribosome-quality-control / BAG6-degradation products. A TE model that conflates "translated" with "stable protein produced" will mis-calibrate against this regime. **Delta-te should be designed to distinguish translation initiation events from stable-protein output** [Deutsch 2024].

**The Tier system as output schema for delta-te uncertainty.** Predicted translation events can be ranked: Tier 5 (only sequence) → Tier 4 (model agrees with Ribo-seq) → Tier 2B (HLA evidence) → Tier 1A (full proteomics) [Deutsch 2024]. This maps the model's prediction confidence onto an experimentally meaningful external standard.

**Concrete linkable outputs.** For any predicted delta-te ncORF translation:
1. Cross-check against the PeptideAtlas ncORF browser (peptideatlas.org/builds/human/#ncORFs).
2. Parse the Mudge 2022 ncORF catalog (7,264 ORFs) to confirm Ribo-seq overlap.
3. Flag the Tier assigned by [Deutsch 2024].
4. Use NetMHCpan 4.1 for HLA-I binder prediction if HLA evidence is available.

### 9.3.6 Cell-cell-signalling-mediated TE programmes — Gim 2025 template

Gim 2025 is *the methodological template for cell-state-conditional TE* [Gim 2025]:

- The three-trimester pseudobulk DGE design is the canonical recipe for asking "is gene X regulated differently in cell-type A at developmental window T?" — directly applicable to "is the TE of mRNA X different in cell-type A at window T?"
- **iLISI/cLISI batch metrics** are the right way to validate that a multi-donor / multi-study TE training set has been integrated properly before model fitting [Gim 2025].
- **Pseudobulk-by-donor strategy** fixes the same compositional bias that plagues sc-Ribo-seq quantification: donor-of-origin is the experimental unit; per-cell pseudo-replicates are not [Gim 2025].
- **CellChat-style CCI analysis on translation regulators** (eIFs, RBPs known to bind 5′UTR/3′UTR elements) could be a layered analysis on top of delta-te to identify cell-cell-signalling-mediated TE programmes. Analogues for translation: cytokine → RBP → TE axes (parallel to the matrisome-mediated PTN-SDC3, MK-SDC2, SEMA6A-PLXNA4 triads in Gim 2025) [Gim 2025].
- **LGALS3+HOPX_high pseudotime + ChIP-Atlas + IReNA combination** is a clean template for tracing a single regulator across pseudotime with multi-omic evidence — equally applicable for tracing a single 5′UTR feature's TE across cell states [Gim 2025].

---

## 9.4 Evaluation playbook for cell-state conditioning

The evaluation problem is *not* "does the conditioning improve TE prediction?" alone. It is also "is the cell-state embedding itself a faithful representation of cell state?". Failing the second test invalidates positive results on the first.

### 9.4.1 Cross-cell-line generalisation

Hold out entire cell lines (not random transcripts) from the training set. Test delta-te's TE prediction on the held-out cell line, with `c` provided from a *new* RNA-seq library of that cell line. This is the only honest test of context-conditioning: if the model can generalise to a cell line it has never seen, the conditioning is doing useful work.

### 9.4.2 scIB + scGraph for embedding quality

For any cell-state embedding used to condition delta-te:

- **scIB metrics alone are insufficient** — Islander shows they can be trivially maxed out without preserving biology [Wang 2025].
- **Use scIB + scGraph together** to evaluate the quality of cell-state representations before plugging them into the translation model [Wang 2025].
- scGraph is "especially informative for smaller, focused datasets with finer annotations" — matches the delta-te scenario where the relevant cell-state distinctions are subtle (e.g. proliferating vs quiescent within the same nominal cell type) [Wang 2025].
- **Watch for "drifting" cell-state representations across runs.** When training conditioning embeddings from scratch, expect run-to-run instability in neighbourhood structure for rare cell types unless seeds are fixed and continuity (developmental/lineage) is explicitly preserved [Wang 2025].
- **For delta-te's specific need to preserve continuous gradients** (e.g. proximal-distal differentiation gradient in fetal lung), prefer embedding methods that score well on scGraph and that preserve developmental-stage continua (PCA, BBKNN, authors' integrations) rather than those that maximise scIB by collapsing cells into well-separated islands (scANVI, scGen, scPoli, Islander) [Wang 2025].

### 9.4.3 Perturbation-recovery

Train delta-te on unperturbed contexts. Test whether the conditioned model, given `c` from a perturbed cell-state, recovers the *direction* of the TE shift observed in held-out Ribo-seq of the same perturbation. This is the Cui 2025 in-silico perturbation paradigm transferred to TE [Cui 2025].

- **Pseudobulk logFC** as the prediction target denoises Perturb-seq → analogous strategy for Ribo-seq: pseudobulk TE = log(Ribo/RNA) averaged across replicates per condition [Littman 2025].
- **Two evaluation tasks parallel delta-te use cases** [Littman 2025]:
  - *Phenocopy*: "find transcripts whose TE response to condition X mimics transcript A's response" — directly maps to mode-of-action discovery for translation regulators.
  - *Gene-set perturbator*: "find conditions/transcripts that up/down-regulate the translation gene set" — relevant for ribosome-pathway prediction.

### 9.4.4 Ablation against sequence-only baselines

Mandatory ablation: train (i) sequence-only delta-te, (ii) sequence + strategy-(a) curated trans-factor vector, (iii) sequence + strategy-(b) pretrained embedding. Compare on held-out cell lines / contexts. If (ii) and (iii) do not improve over (i), the conditioning is decorative, not load-bearing.

### 9.4.5 Calibration and uncertainty

- **Hallucination requirement: model should admit uncertainty.** For delta-te, calibrated uncertainty (conformal? deep ensembles?) is *mandatory* before any therapeutic use [Cui 2025].
- **Uncertainty estimation** (deep kernels, ensembles, conformal prediction — Angelopoulos & Bates 2021) is essential for active-learning loops choosing which Ribo-seq experiments to run next [Bunne 2023].
- **Performance correlates with k-NN density in embedding space** (Pearson r = −0.51) — for delta-te, genes in dense regions of sequence + context embeddings will predict best. Use this as a confidence diagnostic [Littman 2025].
- **Training-set scaling saturates at ~20%** [Littman 2025]. Implies modest training-data quantities suffice once high-quality priors are present; argues against pretraining-scale-at-all-costs for delta-te. The lesson: invest curation effort on priors before raising the data budget.

### 9.4.6 Statistics — the compositional and NB-GLM backbone

Before any embedding is even computed, the upstream DE pipeline matters [Love 2014, Quinn 2017]. The §04 integration section covers this in detail; here is the delta-te-specific summary:

- **DESeq2 is the workhorse for both the RNA-seq and Ribo-seq legs of the delta-te-style TE computation** [Love 2014]:
  - NB GLM with logarithmic link is appropriate for both modalities.
  - Median-of-ratios normalization, or gene-specific `s_ij` to account for GC content [Hansen 2012] or length, applies directly.
  - rlog or VST are the recommended inputs for embedding-based downstream models — *not* raw counts.
  - Empirical-Bayes LFC shrinkage gives **reproducible, low-RMSE deltas** — critical when computing differences of differences (ΔRPF − ΔmRNA), where noise compounds.
- **Interaction-term TE encoding is built-in** [Love 2014]:
  - Wide LFC prior for main effects (σ_r² = (log 2)² × 1000) when interactions are included.
  - Standard non-expanded design matrices when all factors are two-level with interactions — the operational form of a deltaTE test.
- **Threshold testing** is directly usable: `H_0: |β_TE| ≤ θ` lets you ask "is the TE effect biologically meaningful, not just statistically nonzero?", with a curved decision boundary in the MA-plot that respects information [Love 2014].
- **Outlier handling**: in small delta-te experiments (few replicates), DESeq2's flag-and-drop policy avoids cherry-picking; in larger experiments, the imputed-value approach preserves statistical power [Love 2014].
- **Independent filtering by mean of normalized counts is mandatory**: in delta-te most genes have low Ribo-seq coverage and filtering increases power substantially [Love 2014].

- **TE ratios are compositional by construction**: RPF/mRNA is a ratio of two relative quantities. Any pairwise gene-gene association computed on raw normalized counts of RPF and mRNA is at risk of the Pearson-1896 spurious correlation [Quinn 2017].
- **Practical compositional recommendations** [Quinn 2017]:
  - Use **alr with a known stable reference** (ERCC spike-in [Jiang 2011] or a curated set of house-keeping translationally unchanged genes) instead of clr — this back-calculates absolute abundance and is robust to missing-feature problems.
  - Use proportionality (`ρ_p` or `φ_s`) instead of Pearson when building gene-gene association graphs from RPF or mRNA counts.
  - Always check sensitivity to zero-replacement strategy; zero rates are higher in scRibo-seq than in bulk Ribo-seq.
  - Use clr/alr-transformed values as inputs to PCA — log-ratio PCA is statistically valid for compositional data [Gloor & Reid 2016].

### 9.4.7 Joint cell-gene embedding sanity check (SCRL)

The **joint cell-and-gene embedding** principle [Li 2017] is the operational way to build an embedding that respects (a) the cell-by-gene expression matrix and (b) a translation-relevant gene-gene knowledge graph (e.g. uORF co-occurrence, 3'UTR motif sharing, codon-usage similarity, Ribo-seq footprint co-density).

- For delta-te applied to **single-cell Ribo-seq** [VanInsberghe 2021], the SCRL framework is directly applicable: build a Cell-ContextGene network from sc-RPF counts and a Gene-ContextGene network from a translation prior. Cells with low RPF coverage can borrow strength from their context-gene neighbours [Li 2017].
- Dimension recommendation: **L = 200 by default**; classification accuracy is stable across L = 100–200 [Li 2017].

### 9.4.8 Integrated workflow sketch (the §9.4 evaluation pipeline end-to-end)

1. Per-modality DE: DESeq2 NB GLM with rlog for QC, shrunken LFCs for ranking, interaction-term encoding for TE [Love 2014].
2. Per-modality variance-stabilized inputs (rlog) feed downstream embedding models [Love 2014].
3. Gene-gene association graphs computed via proportionality (`ρ_p` or `φ_s`) on alr-transformed counts using ERCC spike-in as the reference [Quinn 2017].
4. Joint cell-gene embedding (SCRL-style) integrating modality-specific networks + proportionality-derived prior network into a shared low-dim space [Li 2017].
5. Downstream classification / clustering with WB-ratio + few-shot accuracy for evaluation [Li 2017]; rlog-based hierarchical clustering as a QC baseline [Love 2014].
6. Cell-state-embedding quality check: scIB + scGraph rubric [Wang 2025].
7. End-to-end delta-te evaluation: cross-cell-line hold-out, perturbation-recovery, mean-centred cosine [Littman 2025], with calibrated uncertainty [Cui 2025, Bunne 2023].

---

## 9.5 Practical recommendations — a phased plan

Omi's recommendation to the delta-te builder, in priority order:

### Phase 0 — Sequence-only baseline (mandatory floor)

Train delta-te on pooled bulk Ribo-seq → TE without any `c`. This is the floor. Any conditioning strategy that does not beat this on held-out cell lines is not earning its complexity.

### Phase 1 — Strategy (a), curated trans-factor vector

- Assemble the trans-factor list jointly with Polly (translation factors), Riba (RBPs and modifications) and Mol (modifications).
- Source per-context abundances from Expression Atlas / GTEx [George 2023].
- Project `c` (50–500-dim) → small MLP → concatenate / cross-attend with sequence backbone.
- Ablate against Phase 0. If improvement is significant on held-out cell lines and on the §9.4.3 perturbation-recovery test, conditioning is load-bearing.
- *Why first*: tractable, interpretable, lets delta-te ship with a defensible conditioning story for thesis Stage 1.

### Phase 2 — Strategy (b), pretrained cell-state embedding

- Pick 2–3 candidate FMs (scGPT, Geneformer, scFoundation).
- Run the §9.4.2 scIB + scGraph rubric *before* plugging them into delta-te [Wang 2025]; drop any FM that fails on continuous-gradient preservation.
- Plug surviving embeddings as `c`; ablate against Phase 1.
- *Why second*: if Phase 1 is already good enough, Phase 2 is an optional refinement. If Phase 1 is *not* good enough — which is likely for subtle cell-state distinctions — Phase 2 is the natural upgrade.

### Phase 3 — Strategy (c), joint end-to-end multimodal

- Reserve for thesis Stage 2 or a follow-up paper [Cui 2025].
- Requires paired (Ribo-seq, scRNA-seq, perturbation) data at scale that is currently scarce.
- Use only if Phase 2 plateaus and there is a clear scientific reason to pursue full end-to-end training.

### Side-of-the-road: delta-te as a Manipulator VI

Bunne 2023's Manipulator-VI framing is the natural way to *publish* the conditioning architecture even at Phase 1 [Bunne 2023]. Delta-te = Manipulator VI that predicts: given (sequence, cell-state UR), what is the TE change under perturbation P (chemical/genetic)? Conditional generative models (Rombach 2022) and conditional Monge maps (Bunne 2022) are candidate architectures. High-throughput perturbation screens (Perturb-Seq Dixit 2016; sci-Plex Srivatsan 2020; optical pooled screens Feldman 2022, Kudo 2024 PerturbView; Norman 2019 genetic-interaction manifolds) provide training data for the perturbation arm.

### Cross-modal benchmark to publish alongside delta-te

Bunne 2023 endorses cross-modal benchmarks as "imminent priority" [Bunne 2023]. The analogue for delta-te: **predict ribosome-occupancy profiles from cell-state embeddings + transcript sequence**. This is the natural validation task to publish alongside the model.

### One Bergen-style theoretical scaffold to flag (not implement now)

Bergen's multi-modal extension argument [Bergen 2021] applies directly to delta-te. The general kinetic framework

```
d M_1 / dt = synthesis − conversion × M_1
d M_2 / dt = conversion × M_1 − decay × M_2
```

generalises from (unspliced, spliced) to **(mRNA, ribosome footprint)** if we model translation initiation rate as the "conversion" and codon-elongation/footprint half-life as the "decay". This is a useable theoretical scaffold for a *translatomic velocity* model. **It is not implemented in either paper but is the natural fusion** [Bergen 2021] — flag it in the discussion of the delta-te paper as a future direction, not in the Stage-1 methods.

### One Littman-style architectural restraint

> "Knowledge-source diversity > architectural complexity." For a TE model that conditions on cell state, the lesson is to include diverse priors (genome annotation, RBP binding from CLIP, codon usage, Ribo-seq from other systems, structure scores) and let an attention mechanism weight them per-gene rather than building a baroque architecture [Littman 2025].

Cross-system data is the strongest prior: sparse Ribo-seq screens across many cell lines/tissues are more valuable than exhaustive profiling of one cell line [Littman 2025]. For delta-te, this argues for assembling Ribo-seq across as many GTEx-equivalent contexts as possible rather than going deep on K562.

---

## 9.6 What Omi will NOT tell you

Omi is explicit about the limits of multi-omics advice on delta-te. The following questions *cannot* be settled from the corpus and *require concrete delta-te-roadmap inputs* before answering.

### 9.6.1 Completeness of the trans-factor list

Omi can list the canonical trans factors (eIFs, eEFs, 4E-BPs, ISR components, major RBPs). Omi *cannot* guarantee the list is exhaustive. Novel TE-modulating factors — uncharacterised RBPs, recently discovered modifications, lncRNA-encoded regulators — will be missed. The Strategy-(a) vector is *as informative as the curator is biased*. A concrete delta-te-roadmap input is needed: "what is the supervisor-approved trans-factor list, and is the team willing to accept its incompleteness?".

### 9.6.2 Proteomics-required-or-not

Omi can describe the Deutsch 2024 Tier system [Deutsch 2024] and the HLA-I asymmetry (24.6% vs 0.9%). Omi *cannot* decide whether delta-te must ship with proteomics validation at v1, or whether Ribo-seq-only validation is acceptable for the thesis. This is a scope question, not a methodology question. Concrete input needed: "what is the validation scope agreed with the supervisor — Ribo-seq only, or Ribo-seq + proteomics?".

### 9.6.3 Bulk-vs-sc decision

Omi can characterise the trade-off:
- Bulk Ribo-seq compendia are vast and well-curated, but cell-state-averaged. Deconvolution gives an implied composition vector but not true cell-state resolution [George 2023].
- scRibo-seq is sparse (~10k reads/cell, ~155–350 cells per study), but gives true cell-state-resolved TE [VanInsberghe 2021]. Foundation-model pretraining is essential to make the low-N regime tractable.

Omi *cannot* decide which the delta-te training set should be built around. This depends on:
1. The thesis timeline — bulk is faster to assemble.
2. The model architecture — sc requires the FM-pretraining path (§9.2 Strategy b or c).
3. The biological question — population-level TE vs cell-state-resolved TE.

Concrete input needed: "what is the primary biological question — population-averaged TE prediction across many contexts, or cell-state-resolved TE within a tissue?".

### 9.6.4 Hard limit on the cross-modal bridge

Omi flags the Deutsch 2024 quality-control point as a *hard limit*, not a recommendation [Deutsch 2024]. A TE model that conflates "translated" (= ribosome occupies the ORF) with "stable protein produced" will mis-calibrate against the regime where HLA-I sees a peptide but tryptic MS does not — i.e. where ribosome-quality-control / BAG6-degradation products dominate. Delta-te must be *designed from the outset* to predict translation initiation events, not steady-state protein abundance. Conflating the two is a methodological error, not a configuration choice.

---

## 9.7 Open hooks for the delta-te paper

Three concrete validation/extension hooks that Omi flags for explicit inclusion in the delta-te paper:

### 9.7.1 Deconvolution from Ribo-seq bulk — George 2023 hook

The single largest pool of training data for delta-te is *bulk Ribo-seq matched with bulk RNA-seq* across many cell lines and tissues. The George 2023 deconvolution pathway lets the modeller [George 2023]:

1. Take a bulk Ribo-seq sample with matched bulk RNA-seq.
2. Deconvolve the matched bulk RNA-seq → cell-type composition vector.
3. Use that composition vector as `c` for the delta-te conditioning head.

This retrofits the entire bulk Ribo-seq compendium with implied cell-state context. Even at low resolution, this is an order of magnitude more data than scRibo-seq alone provides. The delta-te paper should include this as an explicit data-source pillar.

### 9.7.2 Cell-cycle stratification — VanInsberghe 2021 hook

VanInsberghe 2021's RPE-1 FUCCI experiment is the only published unperturbed cell-cycle-resolved scRibo-seq dataset [VanInsberghe 2021]. The delta-te paper should:

1. Use VanInsberghe's data as a held-out cell-cycle benchmark: can delta-te, conditioned on cell-cycle markers as `c`, recover the GAA 1.23-fold A-site occupancy shift between mitosis and interphase?
2. Use the 10 cell-cycle-variable codons (P_adj < 10⁻¹⁵) as a fine-grained codon-level evaluation set.
3. Use the 41/155 vs 24/202 Arg/Leu pausing-cell fractions as a *fraction-of-cells-responding* prediction task — a sharper test than population-averaged TE.

### 9.7.3 Proteomics validation — Deutsch 2024 hook

For every published delta-te prediction of ncORF translation, the paper should report [Deutsch 2024]:

1. PeptideAtlas ncORF-browser cross-check (HLA-I evidence).
2. Mudge 2022 catalog overlap (7,264 ORFs).
3. Tier assignment (1A → 5).
4. NetMHCpan 4.1 binder prediction if HLA evidence is available.

This is the gold-standard validation pathway that distinguishes a credible ncORF-translation predictor from a sequence-motif spotter.

### 9.7.4 Lab-in-the-loop active learning — Cui 2025 + Littman 2025 hook

Delta-te can be embedded in a Ribo-seq experimental-design loop that proposes high-uncertainty conditions for next round [Cui 2025; Littman 2025 IterPert ref 14]. Combined with §9.4.5 calibration, this is the natural Stage-2 extension: delta-te + uncertainty quantification + active-learning pipeline → adaptive Ribo-seq experiment selection.

### 9.7.5 Translation as a canonical cellular process — Bunne 2023 hook

The Bunne 2023 AIVC roadmap [Fig. 2 caption] explicitly distinguishes **transcription** and **translation** as canonical processes that the molecular UR needs to model [Bunne 2023]. Translation is one of the named cellular dynamics that an AIVC must capture. Thiele 2009 (genome-scale reconstruction of *E. coli* transcriptional + translational machinery) is cited by Bunne 2023 as one of the earliest cellular-process models — i.e. translation has the deepest modelling history of any cellular subsystem. The delta-te paper should position itself explicitly as the *translation arm* of the AIVC programme, not as an isolated TE predictor.

---

## Cross-references

- **§04 — Integration methods and compositional stats.** The DESeq2 / propr / SCRL / log-ratio backbone underpinning §9.4.6 and §9.4.7 lives there in full.
- **§06 — Cell embeddings and evaluation metrics.** The full scIB + scGraph rubric, the Islander critique, Wang 2025's continuous-gradient analysis, and the cell-state-embedding benchmark methodology lives there.
- **§08 — Foundation models for cells.** Full coverage of scGPT, Geneformer, scFoundation, scLDM, scBERT, UCE, SATURN, and Cui 2025's hybrid-attention architecture; the candidates for Strategy (b).
- **§02 (Polly) — Cis/trans split for TE.** The biological foundation for *why* delta-te needs `c`.
- **§05 — Temporal dynamics, RNA velocity, pseudotime.** Bergen 2021's kinetic framework that §9.5 flags as the future translatomic-velocity extension.
- **§03 — Spatial omics.** Spatially resolved cell-state vectors as a potential refinement of `c` for tissue-resolved TE prediction (not yet in scope for delta-te Stage 1).

Citation tags used in this section: [Bergen 2021], [VanInsberghe 2021], [Wang 2025], [George 2023], [Deutsch 2024], [Cui 2025], [Bunne 2023], [Gim 2025], [Littman 2025], [Palla 2025] (cross-ref §03), and the upstream-statistics references [Love 2014], [Quinn 2017], [Li 2017], [Hansen 2012], [Jiang 2011], [Gloor & Reid 2016].
