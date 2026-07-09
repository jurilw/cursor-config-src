# 04 — Integration methods and compositional statistics

## Executive summary

Omi's stance on integration is that the word should mean something. Concatenating two matrices and re-running PCA is not integration; it is feature stacking, and it lets the modality with the larger dynamic range drown the other. Genuine integration takes one of three forms: a **shared latent space** in which each modality is a view of the same underlying object (MOFA, MultiVI, scVI, scANVI, scGen, scPoli, scLDM, single-cell foundation models); a **graph kernel** in which observations are nodes and modalities supply edges (Seurat-CCA, BBKNN, Harmony, fastMNN, Scanorama, WNN, SCRL); or an **explicit conditional model** in which one modality is predicted from another (CellChat for L/R communication, deconvolution for cell-type proportions, regression-style cross-modal predictors). Every choice imposes a metric, and every metric has consequences — scIB rewards mixing, scGraph rewards relationship preservation, and the two disagree precisely when batch effects carry biology [Wang 2025]. Critically, almost every modality Omi cares about (bulk RNA-seq, scRNA-seq, 16S, ChIP, methylation, ribosome profiling) is **compositional** — the library total is a sampling artefact — so the statistics of integration must be log-ratio statistics, not Pearson on relative abundances [Quinn 2017]. Finally, integration sits inside a statistical pipeline that must handle small replicate counts, over-dispersion, drop-outs, batch effects, donor compositionality, and effect-size thresholding — the workhorse machinery for which is DESeq2 [Love 2014] (bulk), pseudobulk + DESeq2 (sc/sn meta-analysis, [Gim 2025]), and the modern wave of FM-based embeddings [Cui 2025, Palla 2025].

The sub-sections that follow walk the method landscape from bulk differential expression through compositional statistics, network embedding, single-cell batch integration, multi-modal latent models, normalisation/batch correction, and a pointer to formal integration evaluation (section 06).

---

## 4.1 Bulk differential expression — DESeq2 [Love 2014]

DESeq2 is the canonical bulk-RNA-seq workhorse, and Omi treats it as the reference statistical model whose assumptions every newer method either inherits or explicitly breaks. It is a successor to DESeq [Anders & Huber 2010] that integrates **shrinkage estimators for dispersion and fold change** into a negative-binomial GLM framework. Its motivating problems — small replicate numbers (often 2–3 per condition), discreteness, large dynamic range, outliers, exaggerated LFCs at low counts, and the heteroskedasticity of LFC variance vs. mean count — are exactly the problems any compositional sequencing assay inherits. Although developed for RNA-seq, DESeq2 applies broadly to comparative high-throughput count data: ChIP-seq, Hi-C, metagenomics taxa counts, ribosome profiling, CRISPR/Cas library assays, barcode-based assays [Love 2014]. Contemporary alternatives at the time of publication: edgeR (moderates dispersion toward common or local fit via weighted conditional likelihood), DSS (Bayesian dispersion estimate accounting for dispersion heterogeneity), BBSeq (mean-dispersion with MAD-based outlier handling), baySeq, ShrinkBayes, EBSeq (empirical Bayes hierarchical model) [Love 2014, refs 2–8].

### 4.1.1 Model and normalization

Count matrix `K` with one row per gene `i`, one column per sample `j`. Entries `K_ij` are read counts unambiguously mapped to a gene.

- Negative binomial (gamma-Poisson) GLM with logarithmic link:
  - `K_ij ~ NB(mean = μ_ij, dispersion = α_i)`
  - `μ_ij = s_ij · q_ij` where `q_ij` ∝ cDNA fragment concentration, `s_ij` is a normalization factor.
  - `log2 q_ij = Σ_r x_jr · β_ir` with design-matrix elements `x_jr` and coefficients `β_ir`.
- **Variance**: `Var(K_ij) = μ_ij + α_i · μ_ij^2` (NB mean-variance relationship).
- **Median-of-ratios size factors** (default normalization): `s_j = median_i ( K_ij / (Π_v K_iv)^(1/m) )` — the per-sample median of gene counts divided by the geometric mean across samples. Constrains the geometric mean of size factors to be near 1, so the mean of normalized counts ≈ mean of unnormalized counts on average. Gene-specific `s_ij` can be supplied (e.g. cqn for GC-content normalization [Hansen 2012], EDASeq [Risso 2011]) to account for GC content, gene length, etc.
- **Expanded design matrices**: DESeq2 includes an indicator for each level of each factor *plus* an intercept column (no level is absorbed into the intercept). The matrix loses full rank, but the zero-centered ridge prior on coefficients yields a unique solution. This preserves symmetry between factor levels under shrinkage — important because, under ridge-like shrinkage, the choice of base level otherwise affects LFC contrasts.
- **Contrasts** between levels are computed as numeric contrasts of coefficients with `Σ_i = Cov(β_i)`.

### 4.1.2 Empirical-Bayes shrinkage for dispersion (innovation #1)

Three-step approximation to full empirical-Bayes:

1. **Gene-wise dispersion** `α_i^gw` by maximum likelihood (Cox–Reid adjusted profile likelihood) — uses the gene's data alone. Cox–Reid bias correction corrects negative bias from using MLE fitted values (analogous to Bessel's correction). Uses `det(X^t W X)` where `W` is the IRLS diagonal weight matrix, with elements `W_ij = 1/((1/μ_ij) + α_i)`. Optimization is done on `log(α)` with Armijo-condition backtracking line search.
2. **Trend fit** `α_tr(μ̄_i)`: a smooth curve (parametric form `α_tr(μ̄) = a_1/μ̄ + α_0`, same parameterization as DEXSeq [Anders 2012]) is fit via gamma-family GLM regression on gene-wise means. Iterative outlier exclusion (drop genes with `α_gw / α_tr` outside `[1e-4, 15]`) until coefficient change < 1e-6.
3. **MAP estimate** `α_i^MAP`: combine the Cox–Reid adjusted log-likelihood with a log-normal prior centered on the trend; the MAP value is taken as the final dispersion.

**Prior width** `σ_d`: log-normal prior. The variance of the prior is estimated by **subtracting the expected sampling variance from the observed variance of logarithmic residuals**:

- `σ_d^2 ≈ s_lr^2 − ψ_1((m−p)/2)` (where `ψ_1` is the trigamma function, `m` samples, `p` parameters; for χ²_(m−p) distributed dispersion estimators).
- Thresholded at 0.25 so genes are not shrunk entirely to the trend if observed residual variance < expected sampling variance.
- Uses a **robust MAD-based estimator** for `s_lr` (divided by `Φ^−1(3/4)`) to avoid inflation from dispersion outliers.

**3-or-fewer residual df**: the analytic estimate underestimates `σ_d^2`; instead estimate the prior variance via simulation, matching the empirical distribution of log-residuals to simulated `χ²_(m−p)` plus `N(0, σ_d^2)` mixtures, minimizing KL divergence over a grid of `σ_d^2` values.

**Dispersion outliers**: if `log α_i^gw − log α_tr(μ̄_i) > 2 · s_lr`, the gene is not shrunk; its gene-wise `α_i^gw` is used directly to avoid false positives from inappropriate down-shrinkage.

**Approach contrast**: versus **edgeR**, DESeq2 estimates prior width from the data automatically; edgeR uses a user-tunable "prior degrees of freedom" weight [Love 2014]. Versus **DSS**, conceptually similar (sequential prior estimation, MAP final). Versus **old DESeq**, the older method used `max(curve, gene-wise)`, which tended to overestimate dispersion.

**Why a `μ̄ ≲ 1/α` regime matters**: when `μ` is small relative to `1/α`, the variance `v = μ + α μ²` is dominated by the Poisson component `v_P = μ` rather than the overdispersion component `v_D = α μ²`. The dispersion-fit slope in the low-count region can therefore arise *purely* from estimation bias (the appearance of a non-zero slope below μ ≈ 1/α₀, where α₀ is the asymptotic dispersion). In the Bottomly dataset, α₀ ≈ 0.01 and the visible slope ends near μ ≈ 100 — consistent with bias. In the Pickrell dataset, dispersion-mean dependence persists above 1/α₀, so it cannot be explained by bias alone [Love 2014]. The parameterization is "flexible and mildly conservative".

**Variance of log(χ²_f) random variables**: `var(log(χ²_f)) = ψ_1(f/2)` (trigamma function) [Abramowitz & Stegun 1965] — this is what lets DESeq2 compute the expected sampling variance of log-dispersion estimates analytically.

### 4.1.3 Empirical-Bayes shrinkage for LFCs (innovation #2)

**Problem**: at low counts, LFC MLEs are noisy → heteroskedasticity of LFC vs. mean (the funnel in MA-plots).

**Solution**: **zero-centered normal prior** on non-intercept coefficients `β_ir ~ N(0, σ_r^2)`. MAP estimate is final LFC; standard error is from posterior curvature at the maximum.

**Empirical prior width `σ_r`** via quantile matching: fit zero-centered normal to empirical distribution of MLE LFCs; choose `σ_r` such that `(1 − p)`-quantile of `|β_r^MLE|` matches `(1 − p/2)`-quantile of `N(0, σ_r^2)` (default `p = 0.05`). Extreme MLEs (`|β_ir| > log(2)·10 = 10 on base-2 scale`) are excluded. The width is averaged over all factor-level contrasts so it does not depend on the base level.

**Shrinkage strength depends on observed Fisher information**, not just mean count — so two genes with the same mean but different dispersions get different shrinkage. Information is influenced by degrees of freedom, fitted `μ_ij`, and dispersion `α_i`. Low information ⇒ stronger pull to zero. **Bias–variance trade-off**: weak LFC information ⇒ accept bias toward zero in exchange for variance reduction → lower mean squared error against held-out data.

**Iteratively reweighted ridge regression update**:

- `β^(t+1) = (X^t W X + λ I)^−1 X^t W z` where `z` is the working response (Gaussian-approximated log-link working values) and `W` is the IRLS diagonal weight matrix with `W_jj = 1 / ((1/μ_j) + α)`.
- The ridge penalty term is `λ_r = 1 / σ_r^2`. As σ_r → ∞ (no prior info on prior width), the update reduces to standard IRLS.

**Covariance matrix** for Wald-test standard errors (ridge-corrected): `Σ_i = (X^t W X + λ I)^−1 (X^t W X) (X^t W X + λ I)^−1`, with `λ_r = 1/σ_r^2`.

**Reproducibility numbers**: with MAP LFCs, ranking the top 100 up/down-regulated genes from one half of the Bottomly dataset and checking overlap with the other half gives **81/100**; with raw MLE LFCs the overlap is only **21/100** [Love 2014, Figure 3].

**Versus pseudocounts**: pseudocount-LFCs only address low-count uncertainty; they ignore dispersion differences and sample size. **Versus GFOLD**: GFOLD [Feng 2012] also produces posterior LFCs; DESeq2 had consistently low RMSE/MAE across sample sizes; GFOLD performs worse for larger sample sizes on DE genes; edgeR predictive LFCs have higher error over all genes than DESeq2.

### 4.1.4 Hypothesis testing and effect-size thresholds

**Wald test**: `z = β_ir / SE(β_ir)`, compared to standard normal. Likelihood-ratio test also available. **Multiple-testing**: Benjamini–Hochberg [Love 2014, ref 21].

**Independent filtering** [Bourgon, Gentleman, Huber 2010]: DESeq2 uses the mean of normalized counts per gene as the **filter statistic** (independent of test statistic under the null by Basu's theorem given equal size factors). DESeq2 picks the filter threshold that **maximizes the number of genes called at a user-specified target FDR**.

**Threshold testing on effect size**:

- **Minimum effect**: `H_0: |β_ir| ≤ θ` → replace by two simple nulls at `±θ`, two-tailed p-value integrating `N(θ, SE)` from `|β_ir|` to ∞, multiplied by 2 and thresholded at 1. Curved decision boundary in the MA-plot.
- **Maximum effect**: `H_0: |β_ir| ≥ θ` → p-value is the max of two one-sided tests. Requires LFC shrinkage to be disabled (a zero-centered prior would favor the alternative).
- This brings statistical and biological significance together (analogous to TREAT for microarrays [McCarthy & Smyth 2009]).

**Wald-test multiplicity**: only genes that survive independent filtering by mean of normalized counts get a BH-adjusted p-value; this is per-comparison.

### 4.1.5 Outlier detection (Cook's distance)

Cook's distance per gene–sample is the scaled distance the GLM coefficient vector would move if that sample were dropped.

- Formula (for GLMs): `D_ij = (R_ij^2 / (τ p)) · (h_jj / (1 − h_jj)^2)` where `R_ij` are Pearson residuals, `h_jj` is the j-th hat diagonal, `p` parameters, `τ` overdispersion (= 1 for NB GLM). A robust method-of-moments dispersion `α_i^rob` is used to compute Pearson residuals.
- **Pearson residual**: `R_ij = (K_ij − μ_ij) / sqrt(V(μ_ij; α_i))` with `V(μ; α) = μ + α μ²`.
- **Hat matrix for GLM Cook's distance**: `H = W^(1/2) X (X^t W X)^−1 X^t W^(1/2)`; the diagonal element `h_jj` measures sample leverage.
- **Method-of-moments dispersion for outlier detection** `α_i^rob`: built from a robust variance estimator `s²_{i,rob}` to avoid feedback between outliers and the dispersion estimate used to evaluate them.

**Flagging threshold**: Cook's distance > 0.99 quantile of F(p, m − p).

**Action policy**:

- ≤ 6 replicates per condition → flag whole gene, drop from p-value adjustment.
- ≥ 7 replicates → replace outlier with imputed value = trimmed mean over all samples × size factor (i.e., predicted under H_0), refit, recompute.
- Two-or-fewer replicates don't contribute to outlier detection.

### 4.1.6 Regularized logarithm (rlog) transformation

**Purpose**: variance-stabilizing transform for clustering/PCA/heatmaps. Avoids two failure modes of plain log(x + pseudocount): (a) variance inflation at low counts (random noise dominates), (b) results dominated by highly expressed highly variable genes on raw scale.

**Construction**: replace the experimental design matrix with one indicator per sample plus intercept; fit the same NB GLM with zero-centered normal prior on non-intercept coefficients and using `α_tr(μ̄)` as dispersion (blind dispersion: ignore experimental design so the transform doesn't leak design info into QC).

**Prior variance** is set by matching the 97.5% quantile of N(0, σ²) to the 95% quantile of the absolute values in the per-sample log-ratio matrix (log of (normalized counts + 0.5) divided by mean of (normalized counts + 0.5)).

**Behavior**: for large counts, `rlog(K_ij) ≈ log2(K_ij / s_j)`; for low counts, sample-wise values are shrunk together.

**Versus VST** (variance-stabilizing transform from DESeq [Anders 2010]): VST also stabilizes variance but doesn't directly account for size-factor differences; with dynamic size-factor range ≳ 4, VST shows artifacts. Disadvantage of rlog: within-sample gene ordering can change because neighboring genes get different shrinkage.

**Clustering benchmark**: on simulated data with equal size factors, Poisson distance [Witten 2011] and Euclidean of rlog/VST counts outperform log-pseudocount; when size factors are unequal, **rlog generally outperforms all other methods** [Love 2014, Fig S17].

### 4.1.7 Benchmarks and downstream

- **Simulated FDR sensitivity** (m ∈ {6, 8, 10, 20}, 20% true DE genes, fold changes 2/3/4): DESeq2 and edgeR achieve the highest sensitivity while maintaining actual FDR ≤ 0.1 nominal; DESeq2 particularly leads at small FC (2 or 3) [Love 2014, Fig 6].
- **Outlier-robust comparison**: DESeq2 and edgeR-robust [Zhou 2014] both nearly recover outlier-free performance; edgeR-robust had slightly higher actual than nominal FDR.
- **Mock comparison (Pickrell, 5v5 from same population)**: DESeq2 maintains median FPR just below 0.01 nominal. DESeq(old) and Cuffdiff 2 are overly conservative. EBSeq excluded (returns posterior probabilities, not p-values). EBSeq v1.4.0 by default filters genes whose 75% quantile of normalized counts is < 10.
- **Bottomly sensitivity** (3v3 evaluation vs. 7v8 verification, 30 random splits): DESeq2 ≈ edgeR ≈ voom; DSS slightly higher sensitivity but lower precision.
- **Precision**: DESeq2 typically had the second-highest median precision behind old DESeq.
- **Calibration to actual FDR = 0.1**: DESeq2 is among top algorithms by sensitivity once calibrated to a common precision.

**Isoform-level extension**: DEXSeq [Anders 2012] (exon counts) now uses DESeq2 as its inferential engine. **R/Bioconductor**: stored as `SummarizedExperiment` S4 class [Lawrence 2013]; one `DESeq()` entry point; counts via `summarizeOverlaps`, `htseq-count`, `easyRNASeq`, `featureCounts` [Liao 2014].

**Notation summary**: LFC = log2 fold change; MAP = maximum a posteriori; MLE = maximum-likelihood estimate; VST = variance-stabilizing transformation; Cook's-distance threshold = 0.99 quantile of F(p, m − p).

**[Caption]** DESeq2 Figure 1: dispersion estimates over mean expression on (A) Bottomly 2011 (6 samples, 2 groups) and (B) Pickrell 2010 (5 samples, intercept only). Black dots = gene-wise MLEs; red curve = trend fit; blue arrows = shrinkage to MAP. Circled dots = dispersion outliers (not shrunk).

**[Caption]** DESeq2 Figure 2: effect of LFC shrinkage. (A) MLE, (B) MAP LFCs for the Bottomly 10v11 comparison. Two genes with similar mean count and MLE LFC (green and purple circles) show low vs. high dispersion respectively; the purple gene has a wider likelihood, so the zero-centered prior has more influence on its MAP estimate. Standard errors are derived from posterior curvature.

**[Caption]** DESeq2 Figure 3: reproducibility. Bottomly samples split in half balanced by strain; LFCs from group I vs. group II. (A) MLEs show high disagreement, especially for low-count genes. (B) MAP LFCs are much more concordant. RMSE drops markedly.

**[Caption]** DESeq2 Figure 4: hypothesis tests with non-zero thresholds. (A) `H_0: |β| ≤ 1` produces a curved decision boundary; the estimated LFC must exceed θ by an amount that depends on the available information. (B) `H_0: |β| ≥ 1` — at very low counts, even an estimated LFC of zero is not significant.

**[Caption]** DESeq2 Figure 5: Hammer 2010 dataset — log + pseudocount vs. rlog. Gene-wise SD across the mean of counts is variable under log (A) but stabilized under rlog (B). Hierarchical clustering on Euclidean of rlog data (D) recovers treatment × time groups; on log + pseudocount (C) it is more ambiguous.

**[Caption]** DESeq2 Figures 6–9: simulation and reproducibility benchmarks. DESeq2 has top sensitivity among FDR-controlling methods, particularly for small fold changes (2–3) and small sample sizes; old DESeq is overly conservative; Cuffdiff 2 also conservative.

---

## 4.2 Compositional methods — propr and the CoDA framework [Quinn 2017]

### 4.2.1 Why compositional data analysis (CoDA) matters

Many high-throughput assays measure only **relative abundances** in each sample: RNA-seq, ChIP-seq, Methyl-Capture, 16S amplicon, metabolomics [Quinn 2017]. The total library size is a **sampling artifact**, and distances between components are only meaningful proportionally (100→200 is the same as 1000→2000). The same logic applies to ribosome profiling (RPF counts per CDS are also compositional [VanInsberghe 2021]), single-cell counts (within a cell the UMI total is bounded by capture efficiency), and any modality where the sequencing depth is set by the experiment, not by biology.

**Pearson's 1896 warning**: given independent X, Y, Z, the ratios X/Z and Y/Z **spuriously correlate** through their shared denominator. If Z = library size, two unrelated genes X and Y look correlated [Quinn 2017, ref 6]. Naive correlation on relative data ⇒ wrong biological conclusions (e.g., spurious "coordinated regulation" of a transcriptionally independent gene module).

**Normalization is not a cure**: choice of normalization changes the DE gene list dramatically [Lin 2016]; methods like TMM depend on how low-count genes are removed [Lin 2016]. Saccenti showed correlation networks are sensitive to normalization [Saccenti 2016]. The conclusion is that you cannot fix compositionality by picking a clever scaling factor — you have to change the metric.

### 4.2.2 Log-ratio transforms (verbatim definitions)

- **Centered log-ratio (clr)**: for sample vector `x` of length D, `clr(x)_i = log(x_i / g(x))` where `g(x) = (Π_i x_i)^(1/D)` is the geometric mean. Scales by the per-sample geometric mean.
- **Additive log-ratio (alr)**: `alr(x; ref) = log(x_i / x_ref)` where `x_ref` is an a-priori known unchanged reference feature (a house-keeping gene, ERCC spike-in [Jiang 2011], or experimentally fixed variable). alr effectively **back-calculates absolute counts** from the relative components if the reference is truly fixed [Quinn 2017].

Both transforms map data from the simplex into real Euclidean space [Aitchison 1986], making it amenable to PCA, correlation, and linear methods.

### 4.2.3 Log-ratio variance (VLR) and proportionality

- **Log-ratio variance**: `VLR(X, Y) = var(log(X) − log(Y))`. **VLR is identical for absolute and relative values** — the library-size cancels. But VLR lacks scale: you cannot compare VLR across pairs.
- **Proportionality** = a rescaling of VLR that establishes scale.

propr implements **three proportionality metrics**:

- **φ (phi, asymmetric)** [Lovell 2015]: `φ(A_i, A_j) = var(A_i − A_j) / var(A_i)` — measure of dissimilarity, range `[0, ∞)`. Asymmetric (depends on which feature is the denominator).
- **ρ_p (rho_p, symmetric)** [Erb & Notredame 2016]: `ρ_p = 1 − VLR(A_i, A_j) / (var(A_i) + var(A_j))`. Range `[−1, 1]`. Symmetric. Analogous to a correlation coefficient.
- **φ_s (phi_s, symmetric variant of phi)**: `φ_s = VLR(A_i, A_j) / VLP(A_i, A_j)` where `VLP(X, Y) = var(log X + log Y)` is variance of the log-product. `φ_s` is monotonically related to `ρ_p` (you can derive one from the other) via `f(x) = 1 − 2 · logistic(log(x))` such that `ρ_p = f(φ_s)`.
- **Variance of the log-sums (VLS)**: `VLS = var(log X) + var(log Y)` — used in the prism plot.
- **Identity**: `VLR / VLS = 1 − ρ_p` — small VLR (proportional) and large VLS (high individual variance) ⇒ small `1 − ρ_p` ⇒ proportional **and** highly variable across samples ⇒ candidate differentially-co-expressed module.

R functions: `phit()` for φ, `perb()` for ρ_p, `phis()` for φ_s. All return `D × D` matrices.

### 4.2.4 Zero-handling

Log-ratio transforms require non-zero entries. propr defaults to **multiplicative replacement** [Martin-Fernandez 2011]: replace zeros with 1 prior to transformation. The propr authors stress that zero-replacement is a major open problem; sensitivity analysis is recommended. This is a recurring theme in single-cell data, where zero values come from a mixture of true non-expression, technical drop-out, and bursty transcription; see section 4.3 for the network-embedding workaround.

### 4.2.5 Worked example: cane toad RNA-seq [Quinn 2017, Application]

Re-analysis of 20 cane toads (*Rhinella marina*), 10 from each of two regions in Australia (Queensland, QLD vs. expansion-front Western Australia, WA) [Rollins 2015].

- All 57,580 transcripts produce an N² matrix of **24.7 Gb**; filtering to transcripts with ≥10 counts in ≥10 samples (computational trick: filter and compute simultaneously) reduces RAM to **5 Gb**, no change in the resulting matrix.
- Cutoff: `ρ_p > 0.95` for "highly proportional" pairs.
- **Workflow**: hierarchical clustering on `1 − |ρ_p|`, then plot each pair on (VLR vs. VLS) — pairs in clusters with low VLR and high VLS are candidates for **differentially co-expressed modules**.
- Caveat: high VLS could also be batch effects. For the cane toads, the high VLS was driven by the experimental condition: PCA of log-ratio-transformed data shows nearly perfect QLD-vs-WA group separation, matching the original edgeR analysis [Rollins 2015]. GO enrichment of the propr co-cluster vs. the edgeR DE list converges on the same biology: macromolecular metabolic terms suggesting "metabolic enzymes are overwhelmingly upregulated at the invasion front" (interpreted as more environmental stress at the front).

### 4.2.6 Evaluation against absolute correlation

- **Simulated data**: 1,000 random NB-distributed features + 1 non-random feature; build relative dataset by dividing by per-sample sum. Plot 10,000 random absolute-correlation values against five measures of dependence: (1) correlation of relative data, (2) correlation of clr-transformed data, (3) ρ_p, (4) φ, (5) φ_s.
  - **Naive Pearson on relative data** produces many spurious correlations.
  - **ρ_p**: spurious correlations disappear.
  - **clr correlation**: spurious correlations also disappear (on simulated data).
- **Yeast time-series** [Marguerat 2012]: proportionality does **not** perfectly reproduce absolute correlation but **mitigates spurious events** (tapered scatter); pairs with high `ρ_p` (or low φ, φ_s) reliably have high absolute correlation, making proportionality a **precise predictor of absolute correlation**. Importantly, clr-based correlation produces **more spurious events than proportionality** on the yeast data ⇒ proportionality has an inherent advantage over clr-correlation on real compositional data.
- MSE quantification confirms: proportionality has fewer and less extreme spurious events. φ produces the fewest spurious results overall but at the cost of higher total MSE (φ_s and ρ_p are equally good and are monotonic transforms of one another).

### 4.2.7 Limitations of propr (verbatim where load-bearing)

1. **Missing feature data**: VLR is invariant to missing features but `φ` and `ρ_p` are not (they use clr's geometric mean which changes when features drop out). **alr is more robust** because it back-calculates from the reference — particularly when the reference is an ERCC spike-in or a known stable house-keeping gene. clr is "probably sufficient when most features remain unchanged across samples" — the same assumption built into TMM normalization [Robinson & Oshlack 2010]. Errors from clr are "almost entirely false negatives, rather than false positives".
2. **Zero values**: requires zero replacement; sensitive to the strategy.
3. **Count-compositional data**: biological count data are not true compositional data (positive reals) but **non-negative integer-valued** — small counts pose problems because additive variation affects relative abundance of small counts more than large counts. "The difference between 1 count and 2 counts does not carry the exact same information as the difference between 1000 counts and 2000 counts" [Quinn 2017].
4. **No hypothesis-testing framework**: heteroscedastic variance distribution makes the Fisher z-transformation invalid. Practical cutoff guidance is in the package vignette.

### 4.2.8 Implementation notes and plotting

- Computationally expensive portions implemented in C++ via Rcpp [Eddelbuettel 2011] to mitigate R's copy-on-modify behavior and slow for-loops. Performance is "nearly as fast as base R correlation".
- Plotting wrappers: `smear()` (Fig 1 — log-ratio abundance scatter; straight diagonal smear ⇒ truly proportional), `prism()` (Fig 2 — VLR vs. VLS scatter, color by co-cluster), `pca()` (Fig 3 — PCA on log-ratio-transformed data), `cytescape()` (Fig 4 — network graph integrating propr with edgeR DE direction).
- Companion compositional-data package: **ALDEx2** [Fernandes 2014] for differential abundance under CoDA — but ALDEx2 lacks an association measure, which is the gap propr fills.

### 4.2.9 Comparison summary against Pearson

| Property | Pearson (relative) | Pearson (clr) | ρ_p | φ_s |
|---|---|---|---|---|
| Range | [−1, 1] | [−1, 1] | [−1, 1] | [0, ∞) |
| Symmetric | yes | yes | yes | yes |
| Invariant to library size | no | yes | yes | yes |
| Invariant to missing features | n/a | no | no | no (use alr) |
| Spurious associations (sim data) | many | few | none | none |
| Spurious associations (yeast data) | many | more than propr | few | few |
| Has hypothesis-testing framework | yes (Fisher z) | imperfect | no | no |
| Requires zero replacement | no | yes | yes | yes |

**[Caption]** Figure 1 (propr smear plot): log-ratio abundance for each feature in pairs indexed as highly proportional (ρ_p > 0.95). A smear of straight diagonal lines confirms that the indexed pairs actually show proportional abundance; large deviations from y = x indicate small |ρ_p|.

**[Caption]** Figure 2 (propr prism plot): distribution of feature pairs by VLR (x) vs. VLS (y) for all pairs in which at least one feature participates in a highly proportional pair. Pairs are colored by co-cluster from hierarchical clustering on `1 − |ρ_p|`. The relationship `VLR/VLS = 1 − ρ_p` means low-VLR / high-VLS pairs are candidates for differentially expressed proportional modules.

**[Caption]** Figure 3 (propr PCA plot): samples projected onto the first two PCs computed from log-ratio-transformed data, colored by experimental group — log-ratio PCA is statistically valid for compositional data [Gloor & Reid 2016].

**[Caption]** Figure 5 (propr simulated evaluation): scatter of 10,000 random absolute correlations vs. five measures — naive Pearson on relative data shows many spurious correlations; ρ_p, φ_s and clr-correlation all eliminate them on simulated data.

**[Caption]** Figure 6 (propr yeast evaluation): same scatter on Marguerat 2012 yeast time-series. Proportionality mitigates but does not eliminate spurious events; importantly, clr-correlation produces MORE spurious events than proportionality on real data, suggesting proportionality has an inherent advantage.

---

## 4.3 Network embedding for sparse single-cell data — SCRL [Li 2017]

### 4.3.1 Problem

scRNA-seq drop-out events (stochastic transcriptional bursts + low capture efficiency) produce excessive zero/near-zero counts. Standard dimension-reduction methods make assumptions that break under drop-out [Li 2017]:

- **PCA**: linear, assumes normality, maximizes variance of projection — ignores drop-out.
- **t-SNE** [van der Maaten & Hinton 2008]: nonlinear, preserves local proximity via Student-t in low-dim and Gaussian in high-dim — also ignores drop-out.
- **ZIFA** [Pierson & Yau 2015]: zero-inflated factor analysis; explicitly models drop-outs *but* assumes drop-out → exact zero (not near-zero), assumes linear projection, assumes zero-inflated Gaussian.

### 4.3.2 SCRL method

**Goal**: learn a non-linear low-dimensional representation that (a) preserves cell-to-cell proximity, (b) integrates prior gene-gene knowledge (pathways, PPI, gene co-expression from bulk RNA-seq) to fill in dropouts via "associated or covariant genes" [Li 2017].

**Step 1: Network construction.**

- **Cell-ContextGene network** `E_ca`: bipartite, edges between cell `c_i` and context-gene `a_j` with weight `y_ij` (the expression value) whenever `y_ij > 0`.
- **Gene-ContextGene network** `E_ga`: bipartite, edges between gene `g_j*` and context-gene `a_j` with weight 1 when they are connected in the prior knowledge graph. Prior used: **IntPath** (integrated pathway gene-relationship database) [Zhou 2012].
- "Context-genes" formalize the natural-language-processing notion of *context* in LINE [Tang 2015]; they are the genes used as the bridge node-set, shared between both bipartite networks.

**Step 2: Joint bipartite embedding** of the two graphs into a shared low-dim space.

- Vectors: `u_i ∈ R^L` for cells, `v_j* ∈ R^L` for genes, `h_j ∈ R^L` for context-genes. Typical `L = 100–500` (default 200).
- Define `p_1(a_j | c_i) = softmax(h_j^T u_i)` and empirical `p̂_1(a_j | c_i) = w_ij / d_i` where `w_ij = y_ij` and `d_i` is total out-degree.
- **Objective**: KL-divergence between model and empirical conditional distributions for each network — `O_ca = Σ_i d_i · KL(p̂_1 || p_1)` and analogously `O_ga` for the gene-context-gene network.
- **Combined**: `O = O_ca + β · O_ga`; experiments show similar performance over a wide β range, so `β = 1` is default.
- Equivalently, the per-network loss can be written as `O_ca = − Σ_{(i,j) ∈ E_ca} w_ij · log p_1(a_j | c_i)` (minimizing this is equivalent to minimizing KL(p̂_1 || p_1) summed over cells up to constants involving out-degrees).

**Optimization**:

- **Negative sampling** [Mikolov 2013] to avoid summing the softmax denominator across all context-genes. For each observed edge (c_i, a_j) with weight w_ij, sample K negative context-genes from a noise distribution `p_n(a)` (typically proportional to degree^(3/4) as in word2vec). The objective becomes `log σ(h_j^T u_i) + Σ_k E_{a_k ~ p_n}[log σ(−h_{a_k}^T u_i)]`, a binary classification of positive vs. negative edges. Complexity drops from O(A) to O(K) per edge.
- **Asynchronous SGD** [Tang 2015].
- **Edge sampling** to handle the high-variance edge-weight gradient explosion problem: a weighted edge of weight w is split into w binary edges (alias-method sampling proportional to edge weights so that gradient updates have low variance). Iteration number T should be proportional to the maximum number of edges across the two networks.

**Hyperparameters**:

- Embedding dimension L: default 200, robust over 100–500; final 2D visualization uses PCA over the 200-D representation.
- Number of training iterations T proportional to max(|E_ca|, |E_ga|).
- Negative samples per positive edge typically 5 (LINE default).

### 4.3.3 Datasets and benchmarks

| Dataset | Cells | Context-genes | Genes |
|---|---|---|---|
| Guo [Guo 2015] — human PGCs (PGC, SOMA, ICM) | 330 | 14,807 | 5,734 |
| Petropoulos [Petropoulos 2016] — human preimplantation embryos, E3–E7 | 1,529 | 19,651 | 5,734 |
| Pollen [Pollen 2014] — pluripotent / blood / skin / neural cells, 11 lines | 301 | 17,277 | 5,734 |

- **Visualization (2D)**: SCRL separates the 3 clusters of the Guo dataset cleanly (especially the rare ICM cells, which PCA/t-SNE/ZIFA mix with SOMA); on Petropoulos, SCRL produces cells ordered by developmental time (E3 → E4 → E4.late → E5.early → E5 → E6 → E7); SCRL with prior > SCRL without prior on Guo and Petropoulos; on Pollen all methods are comparable except ZIFA which is worse.
- **WB-ratio (within / between cluster average distance, smaller = better)**: SCRL has the lowest WB-ratio on all three datasets [Li 2017, Fig 3].
- **Classification (one-vs-rest linear SVM after PCA→10D, 1–10% training)**: SCRL outperforms PCA/t-SNE/ZIFA on all three; SCRL-with-prior > SCRL-no-prior consistently; SCRL is the most robust to small training proportions; t-SNE has poor performance even with 95% training data [Li 2017, Fig 4, Fig S1].
- **Dimension sensitivity**: classification accuracy is stable from L = 100 to L = 200; SCRL is "not sensitive to dimension number from 100 to 200" [Li 2017, Fig 5].
- **Runtime**: edge-sampling optimization scales to large datasets [Li 2017, Fig S5].

### 4.3.4 Pathway interpretability bonus

Because SCRL produces embeddings for **both** cells and genes in the same space, you can compute Spearman correlations between mean cell-type embeddings and mean pathway embeddings to surface cell-type-specific pathways [Li 2017, Table 2]:

- **ICM**: Wnt signaling (rank 9), Cell cycle (12), MAPK signaling (13) — Wnt is known to maintain pluripotency [Sokol 2011]; cell-cycle pathways are essential for ICM self-renewal [Lee 2010].
- **Female PGC**: Estrogen signaling (8), GnRH signaling (19), Wnt (35), TGF-β (37).
- **Male PGC**: GnRH (30), Wnt (44).
- **SOMA**: B-cell receptor signaling (10), T-cell receptor signaling (16), Oocyte meiosis (19) — consistent with SOMA cells secreting retinoic acid, the key signal for meiosis induction [Mu 2013].

Marker genes co-localize with their cell types in the joint embedding: POU5F1 and NANOG (pluripotency), KIT/ALPL/SOX17/CD38 (germline) cluster with PGCs [Li 2017, Fig S2–S3].

**Pathway-cell correlation procedure**:

1. Compute the mean cell embedding over each cell-type cluster.
2. Compute the mean gene embedding over each pathway gene set.
3. Spearman-correlate cell-type-mean against pathway-mean; rank pathways per cell type.
4. Filter to cancer/drug-related pathways for biological narrative.
5. Report pathways in the top-10% of absolute Spearman correlation per cell type.

### 4.3.5 Limitations and generalisation

- IntPath provides only a subset of all genes ⇒ gene embeddings incomplete ⇒ reduces marker / pathway-discovery power.
- The pathway projection method (Spearman of mean embeddings) is "a simple straightforward way" and would benefit from validation/narrowing.

**Generalisation**: the framework "may be extended to integrate scRNA-seq data with bulk RNA-seq data, mass cytometry data, etc." — a template for multi-omics network integration: each modality is encoded as a bipartite network sharing the context-gene node set, then embedded jointly [Li 2017, Discussion]. This is exactly the design pattern that re-emerges in MOFA, MultiVI, and WNN (section 4.5).

**Loss decomposition note**: the framework adapts the LINE [Tang 2015] bipartite-graph embedding objective. LINE was itself an offshoot of word2vec [Mikolov 2013] adapted to networks; the `context-gene` node-set in SCRL is the direct analogue of the `context word` in word2vec. The shared `h_j` vectors are the "bridge" through which information flows from the pathway-derived `E_ga` into the cell embedding — even if a gene's expression in a cell is dropped out, the cell embedding receives gradient updates through pathway neighbors via the shared context-gene representation. That is the explicit drop-out compensation mechanism.

**[Caption]** SCRL Figure 1: overview. (A) inputs = scRNA-seq matrix and pathway adjacency matrix; (B) construct Cell-ContextGene and Gene-ContextGene bipartite networks sharing the context-gene node set; perform joint bipartite embedding; (C) output low-dim matrices for cells, context-genes, and genes; (D) 2D visualization.

**[Caption]** SCRL Figure 2: 2D visualization comparison on Guo, Petropoulos, Pollen. SCRL with prior cleanly separates rare ICM cells from SOMA on Guo; on Petropoulos cells are ordered in developmental time.

**[Caption]** SCRL Figure 3: WB-ratio comparison. SCRL achieves the lowest WB-ratio on all three datasets.

**[Caption]** SCRL Figure 4: classifier accuracy vs. training proportion (1–10%). SCRL > PCA/t-SNE/ZIFA across all training proportions; SCRL-with-prior > SCRL-without on Guo and Petropoulos.

**[Caption]** SCRL Figure 5: dimension sensitivity. SCRL classification accuracy stable from L = 100 to L = 200.

---

## 4.4 Single-cell batch integration — the "what each does" matrix [Wang 2025, Gim 2025, Cui 2025]

Single-cell batch integration is the most benchmarked sub-problem in computational biology; the methods cluster into a small number of conceptual families, and the **Islander benchmark** [Wang 2025] is the most recent comprehensive comparison Omi tracks. Below is the corpus-derived "what each does" matrix.

### 4.4.1 Methods benchmarked by Islander [Wang 2025]

- **Dimensionality reduction (3):** PCA, tSNE (van der Maaten & Hinton 2008), UMAP (Becht 2019).
- **Batch-integration methods (8):**
  - **Harmony** (Korsunsky 2019 *Nat. Methods*) — iterative soft cluster + linear correction; fast.
  - **Scanorama** (Hie 2019 *Nat. Biotechnol.*) — panoramic stitching via mutual nearest neighbors.
  - **BBKNN** (Polański 2020 *Bioinformatics*) — batch-balanced k-NN graph construction; cheap and graph-only.
  - **fastMNN** (Haghverdi 2018 *Nat. Biotechnol.*) — matching mutual nearest neighbors with PCA projection.
  - **scVI** (Lopez 2018 *Nat. Methods*) — deep generative model with batch covariate; outputs a latent distribution.
  - **scANVI** (Xu 2021 *Mol. Syst. Biol.*) — probabilistic harmonization + annotation (uses cell-type labels).
  - **scGen** (Lotfollahi 2019 *Nat. Methods*) — predicts single-cell perturbation responses (uses labels).
  - **scPoli** (De Donno 2023 *Nat. Methods*) — population-level integration (uses labels).
- **Foundation models (2):** Geneformer (Theodoris 2023 *Nature*) and scGPT (Cui 2024 *Nat. Methods*) — used both zero-shot and fine-tuned. Largest pretrained weights from the authors.
- For each integration method, an independent **grid search around default recommended hyperparameter settings** was conducted (Supplementary Note).
- Methods that use cell-type labels in their pipelines: scANVI, scGen, scPoli, fine-tuned scGPT. Other methods do not require cell-type info.

### 4.4.2 Existing integration benchmarks cited [Wang 2025]

- **scIB benchmarking framework** (Luecken 2022 *Nat. Methods*) — current gold standard.
- Tran 2020 *Genome Biol.* benchmark of batch-effect correction.
- Hao 2021 *Cell* — integrated analysis of multimodal single-cell data.
- **CellHint** (Xu 2023 *Cell* 186:5876) — automatic cell-type harmonization across HCA datasets.
- **Human Lung Cell Atlas** (Sikkema 2023 *Nat. Med.*) — example of harmonized annotations resource.

### 4.4.3 Reference mapping / atlas-transfer / novel-cell-type discovery [Cui 2025]

- **Seurat v4** [Hao 2021, *Cell* 184] for reference mapping.
- **scArches** [Lotfollahi 2022, *Nat Biotechnol* 40:121] for atlas-transfer (adds new datasets to a frozen reference).
- **MARS** [Brbić 2020, *Nat Methods* 17:1200] and **STELLAR** [Brbić 2022, *Nat Methods* 19:1411] for novel cell-type discovery (incl. spatial).
- **moscot** [Klein 2025, *Nature* 638:1065] for mapping cells through time and space.
- **Benchmarking framework**: **Luecken 2022** (*Nat Methods* 19:41) for atlas-level integration.

### 4.4.4 Canonical Seurat-CCA pipeline [Gim 2025]

Gim 2025 supplies the most replicated reference workflow for sc/sn meta-analysis in Omi's corpus, and it is worth treating as a template:

- **Seurat CCA integration** with 2,000 anchor genes.
- Per-dataset log-normalisation, scale factor 10,000.
- 2,000 variable features per dataset via VST.
- PCA, then 20-dim k-shared-NN graph → Louvain at resolution 1.5.
- UMAP embedding for visualisation.
- Integration assessed quantitatively with **iLISI/cLISI** (Korsunsky/Harmony) — *both metrics* must be reported (mixing vs. cell-type preservation; see also 4.7).

This pipeline is paired with **pseudobulking before DESeq2** for downstream differential expression:

> "a pseudobulk matrix was created by aggregating gene expression data for each cell type within each donor, treating one cell type per donor as a single observation" [Gim 2025 methods].

Effect: removes uneven sampling across studies/donors and reduces cell-level noise. This is the standard compositional fix for sc/sn meta-analysis where donor-of-origin is the true experimental unit. It is also the cleanest answer to "how do I run DESeq2 on single-cell data" — aggregate, then apply the bulk model.

### 4.4.5 The scRNA × scRibo-seq case [VanInsberghe 2021]

scRibo-seq integrates with standard scRNA-seq pipelines:

- **Seurat 3.2.2** [Stuart 2019] used for normalization, batch integration (across plates/conditions), dimensionality reduction, clustering, differential expression on the RPF-per-CDS counts. [VanInsberghe 2021]
- Differential expression: Wilcoxon rank-sum, tested only if detected in ≥25% of cells in either cluster AND mean log-fold-change ≥0.25; significance at Bonferroni-corrected p < 0.01. For codon-frequency tests, log-fold threshold lowered to 0.17.
- **FGSEA** (1.12.0) with 10⁵ permutations + Benjamini-Hochberg for gene-set enrichment.

Note: for RNA velocity, Bergen 2021 explicitly states integration limits — no robust two-modality batch correction exists for spliced/unspliced jointly, and per-sample fitting is recommended. This is the modality where "integration" as a concept is most fragile.

---

## 4.5 Multi-modal integration — shared latent spaces [Cui 2025, Palla 2025]

Multi-modal integration is where the "shared latent space, graph kernel, or explicit conditional model" trichotomy plays out most starkly. The methods Omi tracks:

### 4.5.1 The canonical multi-modal toolkit

- **MOFA / MOFA+** — multi-omics factor analysis; identifies shared and modality-specific factors. Linear latent variable model.
- **MultiVI** — VAE jointly modelling RNA + ATAC (and extensions). One shared latent space, modality-specific decoders.
- **WNN (Weighted Nearest Neighbour)** [Hao 2021] — Seurat v4 graph-kernel approach: per-cell weighted combination of modality-specific neighbourhood graphs. Shipped with the Seurat v4 release as the canonical sc-multi-omics integration tool.
- **MEFISTO** — MOFA with spatial/temporal smoothness priors.
- **scLDM** [Palla 2025] — latent diffusion model over cells; produces 4,096-dimensional latent distributions.
- **moscot** [Klein 2025] — optimal-transport mapping across time and space.

### 4.5.2 scLDM classification embedding pipeline [Palla 2025]

scLDM is the cleanest worked example of "FM as integrator" in the corpus:

- For each model variant, generate **4,096-d embedding** (mean of latent distribution, flattened) per cell.
- **PCA to 128 components** for fair comparison across models with different embedding dims.
- **Unregularized logistic regression with 5-fold CV**; final metrics are equally-weighted averages across donors/tissues.
- **Uncertainty**: `σ_combined = (1/n) √(Σ σ_i²)`, standard-error addition in quadrature.

The PCA-to-128 step is the unsung hero of FM-embedding evaluation — it forces all candidate embeddings into a common dimensionality so that the downstream classifier is not advantaged by raw dimensionality. This is the same "force fairness" instinct as Wang 2025's grid-search around defaults.

### 4.5.3 Critical caveat — FM evaluation can punish discovery [Cui 2025]

> Evaluation metrics that reward alignment with human-labelled cell types (e.g., mutual information vs. ground truth) **penalize MFMs that discover novel subclusters** — direct conflict with the goal of biological discovery. Calls for "human-agnostic" objective metrics. [Cui 2025]

This is the most important integration-evaluation caveat in the corpus. It says: if you score an MFM by how well its clusters reproduce a human annotation, you actively penalise the model for being smarter than the annotator. Section 06 expands on this; for now, the rule is **evaluate at the task level (perturbation prediction, cell-state transition, cross-modal recovery), not at the cluster-recapitulation level**.

### 4.5.4 Phenocopy / similarity in perturbation space [Littman 2025]

[Littman 2025] uses standard logFC pseudobulking + 5-fold CV + bootstrap CI (1,000 samples via seaborn) — no novel integration. **Sphering** is applied for perturbation similarity:

> Given pseudobulk PC scores X, empirical mean μ̂, empirical covariance Σ̂; Σ̂ shrunk toward identity with parameter 0.5; eigendecomp Σ = VΛVᵀ; transformed X′ = (X − μ̂) V √Λ⁻¹. Sphering on entire dataset (not just controls) to keep prediction-compatible. [Littman 2025]

**Cosine similarity** then computed between sphered perturbation representations for phenocopy/neighbor analysis. Sphering whitens the covariance, so cosine similarity in the sphered space is invariant to the orientation of dominant variance — the "perturbations look similar even though one happens to align with the PC1 direction" failure mode is killed.

### 4.5.5 Cross-modal proteogenomics integration [Deutsch 2024]

[Deutsch 2024] integration on the proteomics side is a different beast — combining tryptic MS, HLA-I MS, HLA-II MS, and Ribo-seq into a single tier system. Statistical control:

- **TPP 7.0** with PeptideProphet → iProphet → PTMProphet for joint validation.
- Decoy-estimated FDR: <0.1% at protein level for both builds; peptide-level **0.0009% (non-HLA)** and **0.0041% (HLA)** — far more stringent than typical proteomics studies.
- **ProteoMapper** for peptide → protein mapping (accounting for known variants).
- Per-PXD search parameters: alkylation, label (TMT/SILAC), fragmentation, instrument, enrichment — all dataset-matched.
- Generic artifactual variable mods: M-oxidation, protein N-term acetylation, peptide N-term pyro-Glu (from E or Q), N/Q deamidation; fixed Cys-carbamidomethylation when iodoacetamide used.

**Categorical PeptideAtlas protein labels [Deutsch 2024 / van Wijk methods]**: "canonical" (≥2 uniquely-mapping non-nested peptides of ≥9 aa together spanning ≥18 aa), "non-core canonical", "indistinguishable representative", "indistinguishable", "representative", "marginally distinguished", "subsumed", "weak", "insufficient evidence", "identical", "not detected". This tiered labelling is the proteomics analogue of GENCODE biotype categories and is exactly the kind of metadata the FM-as-integrator paradigm should learn to consume.

### 4.5.6 Cell–cell communication as a conditional model [Gim 2025]

**Cell-Cell Interaction (CCI) analysis with CellChat v1.6.1** is "integration" in the sense that it asks: given two cell-type expression vectors, predict the communication probability between them.

- Build a CellChat object on the matrisome expression matrix; subset to CellChatDB-overlapping genes; identify over-expressed genes/interactions by permutation; compute trimmed-mean communication probability; require ≥10 cells per interacting cell-type.
- Output: pathway-level communication probabilities + ligand-receptor pair contribution.

### 4.5.7 WGCNA as a co-expression graph integrator [Gim 2025]

**WGCNA v1.73 workflow**:

- QC genes (drop zero-variance / excessive missing).
- Soft-thresholding power sweep (1–20), pick lowest power achieving scale-free-topology fit index R² ≥ 0.8 (signed network).
- `blockwiseModules` with min module size 10–30, height cut 0.25 for module merging.
- TOM via `TOMsimilarityFromExpr`; subset module containing GOI → igraph network → top GOI-correlated genes by TOM.

**Pearson correlation displayed for key gene pairs** with `stat_cor` (ggpubr) — e.g. LGALS3↔HOPX: r=0.886, df=104, 95% CI [0.846, 0.926]; S100B↔OLIG2: r=0.61, df=90, 95% CI [0.462, 0.724], p=1.2×10⁻¹⁰. These are explicit reminders that Pearson on log-normalised single-cell data is what people actually report — the compositional purity of propr (4.2) is rarely enforced inside WGCNA pipelines, which is a known gap.

### 4.5.8 Hierarchical clustering on cell-type-mean matrices [Gim 2025]

Hierarchical clustering on a matrix of cell-type-mean expression of 953 detected matrisome genes reveals cell-type-specific signatures (Fig 3, Supp Fig 3) — a worked example of integration-by-aggregation, where the "modality" is just "cell type" within the same assay.

---

## 4.6 Normalization and batch correction across modalities

The recurring theme: **every modality has a different normalisation, and combining them requires the per-modality normalisation to happen first and the joint step second**. Concretely:

### 4.6.1 Depth normalization

- **Bulk RNA-seq**: median-of-ratios (DESeq2) or TMM (edgeR). Both assume most genes don't change between samples. Library-size normalisation alone (CPM) is **not enough**.
- **scRNA-seq (Seurat default)**: per-cell log-normalisation, scale factor 10,000 [Gim 2025] — i.e., divide by total UMI, multiply by 10⁴, log1p. Combined with VST for variable-feature selection.
- **scRibo-seq / Ribo-seq**: depth normalisation per CDS RPF count, then the same Seurat-style log-normalisation.
- **scATAC**: TF-IDF + LSI is the de-facto standard (Signac), but the compositional warning still applies because per-cell peak counts are constrained by accessibility.
- **Mass spec (proteomics)**: per-channel normalisation (TMT) or median centring (label-free) before integration into PeptideAtlas-style tiers [Deutsch 2024].
- **16S amplicon / metagenomics**: same compositional pathology as RNA-seq, but the literature increasingly defaults to clr-based methods [Quinn 2017].

The DESeq2 normalisation logic (median-of-ratios) is the single most-borrowed step across modalities — it's the implicit normalisation behind pseudobulk DESeq2 [Gim 2025] and behind ALDEx2 / propr's CoDA framework [Quinn 2017].

### 4.6.2 Batch correction

Batch correction is not a single problem — it's at least four:

1. **Linear shift** (different sequencing depths, different lanes) — fixed by per-cell normalisation alone.
2. **Multiplicative scaling** (different capture efficiencies, different protocols) — fixed by depth normalisation + log.
3. **Distributional shift** (different chemistries, e.g. 10x v2 vs v3, drop-out rate change) — needs Harmony / Scanorama / BBKNN / MNN.
4. **Biological-vs-technical confounding** (donors differ in disease status AND in lab) — no method fixes this; you need explicit covariate modelling (DESeq2 design matrix, scVI batch covariate, MOFA) or you cannot disentangle.

The Wang 2025 pragmatic rule:

> When batch effects are purely technical, scIB's emphasis on mixing is more appropriate, whereas scGraph is more useful when interbatch variation carries biological importance.

Translation: if you used Harmony/BBKNN and it "fixed everything", check whether you also destroyed biology. The cleanest way to do that is to look at known cell-type-specific markers post-integration and confirm they still separate.

### 4.6.3 Deconvolution as a normalisation-adjacent step [George 2023]

Cell-type deconvolution in Expression Atlas is implemented per Vathrakokoili-Pournara 2023 bioRxiv recommendations.

- Reference: organism-part-specific reference matrices from SCEA.
- Three R-based deconvolution tools run in parallel for bulk RNA-seq from human, mouse, fruit fly:
  - **DWLS** (Tsoucas 2019)
  - **FARDEEP** (Hao 2019, fast/robust deconvolution of tumour-infiltrating lymphocytes via least-trimmed squares)
  - **EpiDISH** (Teschendorff 2017, reference-based correction for cell-type heterogeneity in EWAS)
- Robustness threshold: deconvolution results reported only if **mean pairwise Pearson correlation between output cell-proportion matrices ≥ 0.6**.
- Output links back to the cell-type wheel of the respective organism part and cell type in SCEA.

Although `[George 2023]` does not directly discuss compositional statistics, the cell-type deconvolution machinery implicitly normalises into cell-type proportions and compares them via Pearson correlation between proportion matrices — an inherently compositional operation. The ≥0.6 mean-pairwise-Pearson cutoff is the robustness gate.

---

## 4.7 Evaluation of integration — pointer to section 06

Two clusters of metrics dominate integration evaluation, and they disagree by design [Wang 2025]:

### 4.7.1 scIB metrics catalogue [Wang 2025]

Implemented in scib-metrics (https://scib-metrics.readthedocs.io/). Twelve metrics, split into bio-conservation vs batch-correction:

- **I-label (isolated labels)**
- **L-NMI** (Leiden normalized mutual information)
- **L-ARI** (Leiden averaged Rand index)
- **K-NMI** / **K-ARI** (k-means NMI / ARI)
- **S-label** / **S-batch** (silhouette label / batch)
- **iLISI** (batch mixing) / **cLISI** (cell-type separation)
- **G-Con** (graph connectivity)
- **PCR** (principal component regression)

Aggregated as scIB "Total" score with bio-conservation and batch-correction sub-aggregates.

### 4.7.2 Foundational caveats [Wang 2025]

- Both scIB and scGraph **assume Euclidean distance** in the embedding space → both tend to favour higher-dimensional representations (e.g. PCA over PCA-derived UMAP).
- Use of either is constrained to datasets with **harmonized annotations**.
- scGraph constructs its reference using **PCA-based loadings** → may preferentially favour embeddings that resemble PCA, or those influenced by the authors' annotations.
- "scGraph evaluates how well cell type relationships are preserved across batches by computing Euclidean distances between PCA-based centroids and averaging them into a consensus matrix." Variance-to-mean ratio across batches diagnoses stability; low variance → stable biological relationships; high variance → batch-specific shifts (technical OR meaningful biology).
- **Pragmatic rule**: "When batch effects are purely technical, scIB's emphasis on mixing is more appropriate, whereas scGraph is more useful when interbatch variation carries biological importance."
- Score differences of **0.05–0.1** can signal meaningful improvements/artifacts; no universal "good" threshold.

### 4.7.3 Neighborhood centroid calculation [Wang 2025]

- "Neighborhoods of each cell type were identified by the Euclidean distance between the centroids of cell profiles of each type in the embedding space."
- "To mitigate the effects of batch variation and measurement noise, a trimming strategy was applied. The outlying 5% of cells on both sides were excluded before calculating the centroid coordinates. This ensures a more accurate representation of cell type proximity by focusing on the most representative data points."

Section 06 unpacks the metric mathematics, including the implicit assumption of Euclidean-isotropy that both scIB and scGraph rely on, and the human-agnostic alternatives gestured at by Cui 2025.

---

## 4.8 Putting it all together — a worked corpus example [Gim 2025]

Gim 2025 is the most complete worked example of multi-step compositional/integration logic in the corpus, and it ties almost every method in this section together:

1. **Per-dataset normalisation** (Seurat log-normalisation, scale 10,000).
2. **Variable-feature selection** (VST, 2,000 features per dataset).
3. **Cross-dataset integration** (Seurat-CCA with 2,000 anchor genes).
4. **Graph construction + clustering** (PCA → 20-dim k-shared-NN → Louvain at resolution 1.5).
5. **Integration evaluation** (iLISI + cLISI both reported).
6. **Donor-aware DE** (pseudobulk per cell-type-per-donor → DESeq2 on the aggregate).
7. **Cross-cell-type aggregation** (hierarchical clustering on cell-type-mean expression of 953 detected matrisome genes — Fig 3, Supp Fig 3).
8. **Co-expression module discovery** (WGCNA v1.73 with R² ≥ 0.8 scale-free-topology fit; soft-thresholding power sweep 1–20; min module 10–30, height cut 0.25 for merging; TOM via `TOMsimilarityFromExpr`).
9. **Cell-cell communication** (CellChat v1.6.1, permutation-tested, ≥10 cells per interacting type).
10. **Validation** (immunofluorescence quantification, with the explicit IF numbers below).

### 4.8.1 Lineage-specific matrisome programmes [Gim 2025 Fig 6, 7]

*Neurogenic lineage* (NSC → IPC → Imm.GExN → M.GExN). LGALS3 is one of the strongest matrisome genes distinguishing NSCs from neurons (log2FC > 4 between NSC and GExN). LGALS3 encodes Galectin-3 (GAL3). Validated by immunofluorescence: GAL3 is expressed in SOX2⁺ radial glia but not in TBR2⁺ IPCs.

*Macroglial lineage* (NSC → astrocyte / OPC). Astrocytes and OPCs show broader matrisome marker repertoires than NSCs. S100B was found enriched in OPCs (well-known astrocyte marker, but here also marks OPCs in human cortical development); WGCNA showed strong co-expression of S100B with PDGFRA, OLIG1, OLIG2. **53.6% of OLIG2_high cells express S100B**; immunofluorescence: **74.8 ± 6.4% of OLIG2⁺ cells are S100β⁺** in GW15-17 human fetal PFC (n=4 donors). One-way ANOVA on mean per-donor S100B expression: NSC vs Astrocyte vs OPC — p=7.1×10⁻⁶; Tukey HSD: OPC–Astrocyte p=0.00067; OPC–NSC p<10⁻⁷; NSC–Astrocyte p=0.059 (ns).

**[Caption]** Fig 6: Characterization of neuronal-lineage-specific changes in matrisome gene expression. (a) Neurogenic-lineage schematic + heatmap of top 10 core (top) and matrisome-associated (bottom) markers across the lineage; DESeq2, two-sided Wald, BH FDR. (b) LGALS3 WGCNA co-expression network across NSC + IPC + GExN. (c) LGALS3↔HOPX correlation scatter; r=0.886, df=104, 95% CI [0.846, 0.926]. (d-d') Immunofluorescence of HOPX, GAL3, DAPI in GW16 fetal PFC; inset = oSVZ; scale bars 100 µm / 10 µm; n=5 independent reps. (e) Quantification of GAL3⁺HOPX⁺ vs GAL3⁻HOPX⁺ as % of HOPX⁺ (n=3 donors, mean ± SEM). (f) Density plots of HOPX_high NSCs with LGALS3 expression across stages. (g) IF of SOX2, GAL3, DAPI in fetal PFC VZ at GW10/12/14/16 and oSVZ at GW16; n=3 reps. (h) UMAP highlighting LGALS3⁺HOPX_high cells (magenta) + pie of their cellular composition. (i) Box plots of pseudotime per cell type (Monocle3, vRG root). (j) PCA on pseudobulk arbitrary-thirds aggregation showing LGALS3⁺HOPX_high near astrocyte/tRG. (k) LGALS3 regulatory region (−1,000 / +500 nt around TSS); 23 IReNA-identified TFs in modules; red = activator, blue = inhibitor.

**[Caption]** Fig 7: Characterization of macroglial-lineage-specific changes. (a) Macroglial-lineage schematic + heatmap of top 10 core + assoc matrisome markers across NSC/astrocyte/OPC. (b) OLIG2 WGCNA co-expression network across NSC/astrocyte/OPC. (c) S100B↔OLIG2 scatter; r=0.61, df=90, 95% CI [0.462, 0.724], p=1.2×10⁻¹⁰. (d) Pie of S100B⁺ proportion among OLIG2_high cells. (e-e') IF of OLIG2, S100β, DAPI in GW16 fetal PFC; scale bars 100 µm / 10 µm. (f) Quantification of S100β⁺OLIG2⁺ as % of OLIG2⁺ (left) and as % of S100β⁺ (right) at GW15-17 (n=4 donors). (g) Box plots of S100B mean per donor in NSC (n=37), astrocyte (n=24), OPC (n=36); one-way ANOVA p=7.1×10⁻⁶.

---

## Cross-references

- **Section 02** (single-cell methodologies and limits) — drop-out, sparsity, and the per-cell normalisation that all integration steps inherit.
- **Section 03** (spatial omics) — additional batch-effect structure (slide, region) that integration must handle on top of donor and protocol.
- **Section 06** (evaluation of integration) — deep dive into scIB, scGraph, the Euclidean-isotropy assumption, the Cui 2025 "human-agnostic metric" gap, and Wang 2025's Islander benchmark numerics.
- **Section 08** (foundation models as integrators) — scLDM, Geneformer, scGPT, scVI/scANVI as the modern shared-latent-space approach; the PCA-to-128 fairness step from Palla 2025; the FM-evaluation paradox from Cui 2025.
- **Section 09** (delta-te conditioning) — how the lessons of compositional statistics, pseudobulk-before-DESeq2, and shared-latent-space integration map onto the delta-te architecture: the per-modality normalisation goes inside the conditioning encoder, the joint integration step is the conditioning fusion layer, and the evaluation should be task-level (translation-efficiency prediction) rather than cluster-recapitulation.
