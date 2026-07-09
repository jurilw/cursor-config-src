# 06 — Cell embeddings and evaluation metrics

## Executive summary

Almost every "cell-embedding benchmark" in the single-cell literature — kBET, LISI, ASW, ARI, NMI, F1, and the scIB suite that aggregates them — rewards the same surface property: tight, well-separated, batch-mixed clusters in low-dimensional space. They reward UMAP-friendliness, not biological correctness. [Wang 2025] makes this concrete by training **Islander**, a deliberately destructive three-layer MLP (128 → 16 → softmax over cell types) that wipes out developmental continuity and inter-cell-type structure yet **dominates all 12 scIB metrics across 11 cell atlases** (e.g. scIB Total of **0.757 / 0.751 / 0.756** across three Islander runs on the Human Fetal Lung Cell Atlas versus 0.567 for PCA, 0.657 for scANVI, 0.515 for Geneformer). The trick: aligning embeddings to the most granular annotation level inflates bio-conservation sub-scores (L-NMI = 1.000, L-ARI = 1.000) at the cost of everything that matters downstream. Wang's antidote is **scGraph** (`pip install scgraph-eval`), a graph-similarity metric built on batch-wise PCA centroids of cell-type profiles that scores Islander **close to zero or negative** on the same atlases (e.g. Brain –0.071, Eye –0.335, Lung –0.061). For delta-te, any cell-state embedding fed into the conditioning module must be evaluated against **both** scIB *and* scGraph, plus generation-quality and perturbation-recovery metrics — the literature is unambiguous that one without the other is dangerous. The rest of the foundation-model evaluation stack (W2 / MMD² / FD for generation [Palla 2025], mean-centred cosine and phenocopy recall for perturbation prediction [Littman 2025], OpenProblems / DREAM leaderboards [Cui 2025]) is layered on top of this core requirement.

---

## 6.1 The metric landscape: kBET, LISI, ASW, ARI, NMI, F1, scIB

Single-cell embedding evaluation is balkanized but converges on a small canon of clustering/integration metrics. They split into **batch-correction** metrics (does the embedding mix donors / labs / chemistries?) and **bio-conservation** metrics (does it keep cell types apart?). scIB [Luecken et al. 2022, referenced through Wang 2025] aggregates ≈12 of these into a single normalized "scIB Total".

The headline metrics:

- **kBET (k-Nearest-neighbour Batch Effect Test).** For each cell, test whether the local-neighbourhood batch distribution matches the global batch distribution under a chi-squared null. Rejection rate is reported; **lower** = better-mixed.
- **LISI — Local Inverse Simpson's Index** [Korsunsky 2019 Harmony; quoted in Gim 2025]. Reciprocal of the Simpson concentration computed over the k nearest neighbours of a cell, interpreted as the *effective number* of categories present in the neighbourhood. Two variants must be reported:
  - **iLISI** over batch labels — higher is better-mixed; ceiling = number of batches (e.g. LISI = 2.714 indicates complete-mixing of 3 batches in the Gim meta-data).
  - **cLISI** over cell-type labels — *closer to 1* is more cell-type-pure. Verbatim Gim values: iLISI 2.004, cLISI 1.277.
- **ASW (Average Silhouette Width).** Mean silhouette over all cells given a label assignment. ASW(label = batch) should be near 0 (batches mixed); ASW(label = cell type) should be high (cell types separated). scIB computes both.
- **ARI (Adjusted Rand Index) and NMI (Normalized Mutual Information).** Compare embedding-derived Leiden clusters to ground-truth cell-type labels. Both bounded ≈[0, 1]; ARI corrects for chance.
- **Graph connectivity / Graph LISI / iLISI / cLISI on a kNN graph** — same intuitions on graph-space rather than Euclidean kNN.
- **F1, Recall, Precision** on classification tasks (e.g. cell-type prediction, infected-vs-naive). Used downstream of the embedding, not on it directly.
- **WB-ratio** [Li 2017, SCRL] — ratio of average within-cluster pairwise distance to average between-cluster pairwise distance. Smaller = better. An "unsupervised" cluster-tightness check that pre-dates scIB.
- **Held-out classification accuracy** [Li 2017] — projection to a fixed low-d space, then a one-vs-rest linear SVM trained on 1–10% of cells, tested on the rest, averaged over 20 random splits. A "few-shot" cell-type-prediction probe of how globally separable the embedding is.

**Compact formulae worth remembering.**

- LISI = 1 / Σᵢ pᵢ² where pᵢ is the empirical fraction of category i in the k-NN of a cell.
- Silhouette s(i) = (b(i) − a(i)) / max(a(i), b(i)) where a is mean intra-cluster distance, b is mean nearest-cluster distance.
- kBET test statistic per cell ≈ Σⱼ (Oⱼ − Eⱼ)² / Eⱼ for batch j observed vs expected in the k-NN.

scIB's aggregation step is the load-bearing one: each metric is min–max normalized across methods within a dataset, batch-correction sub-scores are averaged, bio-conservation sub-scores are averaged, then the two are combined (default weights 0.4 / 0.6) into the scIB Total. Wang 2025 keeps this aggregation exactly as published and shows that the aggregation *itself* is what Islander exploits.

**Practical lessons from older work, before scIB existed [Li 2017]:**
- Use **multiple metrics** (visualization + WB-ratio/silhouette + classification accuracy + dimension sensitivity).
- For **rare populations** (e.g. ICM = ~11 cells out of 330 in the Guo dataset), only methods that exploit prior structure cleanly separate them — pure-variance methods (PCA) and local-proximity methods (t-SNE) merge rare populations with common neighbours.
- For **continuous trajectories**, classification accuracy can be misleading because the ground truth is not discrete; trust visualization plus temporal labels (developmental stage).
- **Dimension sensitivity matters**: SCRL accuracy stabilizes between L = 100 and L = 200 (Li 2017 Fig. 5) — practical recommendation: L = 200 as default for transcriptome-scale embeddings.

**rlog vs log + pseudocount** [Love 2014]. When the goal is unsupervised QC on bulk counts and size factors are unequal across samples, rlog (regularized log) outperforms log+pseudocount, VST, and Poisson-distance methods on Rand-index-against-simulated-truth. For single-cell, the analogue is the normalized + log1p step that everyone runs by reflex — and Wang's Extended Data Fig. 2 shows it matters even for the *metric* (scGraph scores collapse if you feed log1p counts directly without batch-wise PCA centroids).

---

## 6.2 The Wang 2025 critique — Islander, scGraph, and why scIB lies

This is the centrepiece of the section. [Wang 2025] does not just argue that scIB is incomplete; they engineer a deliberately broken model that wins it.

### Islander: the null model [Wang 2025]

- **Architecture.** Three-layer perceptron with two hidden layers of sizes **128 and 16**, output layer matching number of cell types. First hidden layer: ReLU + batch normalization. Final layer: linear (no activation/BN) → softmax.
- **The embedding.** Taken from the **last hidden layer (16-d)**, trained under one-hot supervision in the final softmax layer but the embedding itself does not rely on one-hot encoding.
- **Training.** Cross-entropy loss with **mixup augmentations** [Zhang 2018] by default. Adam, initial LR = 0.001, 10 epochs, cosine-annealed LR decay. Mini-batches of **256 randomly sampled cells from all batches** alongside their cell-type annotations (aligned with scvi-tools' conventions). **All cells used for training — no held-out validation** — to maximize overfitting.
- **Semi-supervised variants.** Triplet loss (Tri) [Hoffer & Ailon 2015] and Supervised Contrastive Loss (SCL) [Khosla 2020]. Both achieve high scIB scores but produce **distinctly different geometries** — SCL produces embeddings whose distortion is *detectable* by scGraph; Tri fosters a more biologically valid space. This already tells us that "high scIB" is not a single thing.

### Islander headline result [Wang 2025]

Across all **11 atlases**, Islander **consistently outperformed all baseline strategies across all 12 scIB metrics** (Fig. 1b,c; Extended Data Tables 2 and Supplementary Tables 3–12). Mechanism: when Islander explicitly aligns cell embeddings with cell-type annotations, it forms well-separated cell "islands", each comprising cells of the same type → boosts bio-conservation metrics → top-tier overall scIB.

**Example scores — Human Fetal Lung Cell Atlas, donor split, 144 cell types:**

| Method | scIB Total |
|---|---|
| PCA | 0.567 |
| scVI (HVG) | 0.608 |
| Author's integration | 0.607 |
| scANVI (HVG) | 0.657 |
| scGen (HVG) | 0.636 |
| scPoli (HVG) | 0.657 |
| Geneformer | 0.515 |
| scGPT FT (HVG) | 0.584 |
| **Islander (Tri)** | **0.665** |
| **Islander (SCL)** | **0.620** |
| **Islander run 1** | **0.757** |
| **Islander run 2** | **0.751** |
| **Islander run 3** | **0.756** |

Islander dominates bio-conservation (**L-NMI = 1.000, L-ARI = 1.000**) at the cost of a lower batch-correction sub-score — but the aggregation weights are kind enough that the overall ranking still puts Islander first.

### Drifting cell islands [Wang 2025]

The Islander structure is driven by — and complies well with — the most granular annotation level but **ignores any higher-level relationships between cells**, distorting biological structures. Wang's own words: *"Aside from cluster identity, the embedding may be largely arbitrary in all other relationships and this arbitrariness would carry into downstream analysis or the biologist's interpretation."*

The cell islands **drift across runs**, especially for smaller cell subsets. For the **airway fibroblast** centroid across three Islander runs with similar overall scores, the composition of its 5-nearest-neighbour cluster set varied substantially, involving as many as **14 distinct cell types** within those five nearest neighbours (Fig. 1e; Extended Data Fig. 1; Extended Data Table 2).

**Re-evaluation with coarser annotations (14 cell types, Extended Data Table 3):** Islander now achieves overall score **0.523 — *inferior* to PCA (0.557) and top-performing scVI (0.701)**. Implication: scIB's dependence on annotation granularity inflates Islander's apparent quality. The metric isn't measuring biology; it's measuring how well your embedding matches whichever discretization of biology you fed in.

### scGraph: design and intuition [Wang 2025]

The proposed antidote. scGraph quantifies the similarity between two graphs that each represent the closeness between cell types — i.e. align the neighbourhood graph derived from the candidate embedding with a reference graph derived from data.

**Reference construction:**
- Compute proximity graphs **per batch**, using normalized Euclidean distances between centroids of cell-type profiles from **batch-wise PCA loadings**.
- **Trim outlying 5% on each side (10% total)** before centroid computation. Extended Data Fig. 2 ablation: smaller trim rates → larger changes in centroid coordinates but only minor changes in scGraph scores; 5%/side was chosen as the operating point.
- Aggregate batch-specific graphs into a single consensus graph by averaging.

**Scoring:** assess similarity of neighbourhoods for each cell type using **weighted Pearson correlation**, weights inversely proportional to distances (closer neighbours weighted more). Final score = mean across cell types, range **[–1, 1]** with higher = greater similarity.

**Robustness features:**
- Does **not** require every cell type to be present in each batch.
- Does **not** require graphs to be fully connected.
- Suitable for real datasets with diverse constraints.

**Code:** standalone `scgraph-eval` toolkit on PyPI:
```bash
pip install scgraph-eval
```
Reference Islander / Genentech repository on GitHub. (Use this; do not re-implement.)

### scGraph results [Wang 2025]

On the fetal-lung benchmark:
- **BBKNN scored highest** (the authors' chosen integration method).
- The original authors' annotations showed mid-level overall performance but accurately captured fine details (e.g. fibroblast family).
- **Islander scored close to 0 or negative**: Brain –0.071, Breast –0.032, Eye –0.335, Skin –0.093, Heart 0.013, Lung –0.061. Distortion confirmed.

Wang's verdicts, worth quoting:

> *"scIB promotes interbatch mixing and distinct cell type separation, favoring models such as Islander, scGen and scANVI but overlooking developmental dynamics."* [Wang 2025]

> *"scGraph provided more biologically meaningful rankings, where PCA and the authors' annotations excelled in capturing developmental trajectories."* [Wang 2025]

### Complementary use [Wang 2025]

> *"scGraph and scIB complement each other and using both is crucial for a comprehensive assessment of embeddings."*

> *"Both scIB and scGraph rely on the assumption of a Euclidean distance within the embedding space, which typically favors higher-dimensional representations."*

> *"scGraph is useful for benchmarking large-scale atlas integration, [but] it is especially informative for smaller, focused datasets with finer annotations, where interbatch variance reflects meaningful biological differences rather than technical noise (for example, subtypes of fibroblasts in the human fetal lung atlas)."*

> *"Unlike traditional batch-mixing metrics that emphasize the uniformity of cell type distributions across batches, scGraph enables the identification of biologically meaningful structure, such as lineage-specific divergence patterns or subtle state transitions that remain distinct across conditions."*

### Wang 2025 — preserved figure captions

**[Caption]** Fig. 1 [Wang 2025]: *"Drifting cell islands highlight limitations of current evaluation metrics. **a**, Islander overview. **b**, **c**, Evaluation of cell embeddings. Normalized overall score (y axis; Methods) over 12 metrics for each integration method (x axis) assessed using the Fetal Lung Cell Atlas (**b**) or ten other cell atlases (**c**). Baseline refers to the best baseline results (Methods). **d**, Fetal Lung Cell Atlas embedding space. Single-cell profiles (dots; color-coded by cell type annotation) from the Fetal Lung Cell Atlas embedded by the authors' integration method (left; with zoomed-in view in inset) or Islander (right). Annotations denote the fibroblast subsets. Adv fibro, adventitial fibroblasts. **e**, 'Airway fibroblast' cell neighborhood changes across Islander runs. Normalized Euclidean distance (y axis) between the centroids of airway fibroblast profiles and those of its five nearest neighbor clusters (x axis) in the 50-dimensional (authors' integration) and 16-dimensional (Islander's integration) embedding space. Non-cla. mono., non-classical monocytes; SMC, smooth muscle cells; NK, natural killer cells; Pro. Schwann, progenitor Schwann cells. **f**, **g**, Cell islands distort developmental stage structure and cell-cell relationships. Cell embeddings as in **d**, colored by developmental week (**f**; color bar) or coarse cell type annotations (**g**). PNS, peripheral nervous system cells; T & ILC, T lymphocytes and innate lymphoid cells. **h**, **i**, scGraph, an evaluation metric for cell embedding using learned cell similarity graphs: method overview (**h**) and scGraph score (y axis, where higher is better) for each method (x axis) assessed using the Fetal Lung Cell Atlas (**i**)."*

**[Caption]** Extended Data Fig. 2 [Wang 2025]: *"Design optimization for scGraph using human fetal lung atlas. **a, b**, Distribution of raw (**a**) and log1p-transformed (**b**) scRNA-seq counts. **c**, scGraph scores using log-1p counts do not effectively flag distortions caused by drifting cell islands. scGraph scores (y axis) for embeddings generated with each method (x axis) using log-1p counts. **d,e** Effect of trim rate on PCA centroid locations and scGraph scores. **d**, Normalized mean square error between centroids (MSE, y-axis) at different trimming rates (x-axis), with centroids at 49% trimming as reference. **e**, Percentage difference (y-axis) between scGraph scores at various trimming rates (x-axis) compared to the score at 49% trimming. While small trim rates lead to larger changes in centroid coordinates, the corresponding changes in scGraph scores are relatively minor. Based on these observations, we selected a trim rate of 5% per side (10% total)."*

---

## 6.3 Foundation-model evaluation — generation, classification, and perturbation recovery

Cell foundation models (FMs) need richer evaluation than scIB or scGraph alone. The community has converged on three orthogonal axes: **generation fidelity** (does the FM produce realistic expression vectors?), **classification utility** (do the embeddings support cell-type or phenotype prediction?), and **perturbation recovery** (does the FM predict the response to a held-out perturbation?). [Palla 2025], [Littman 2025], and [Cui 2025] occupy these three corners.

### Generation-quality metrics — Palla 2025 (scLDM)

[Palla 2025] uses three distributional distances, all computed on HVGs by default with an "all-genes" appendix variant:

- **W2** — Wasserstein-2 distance between predicted and true cell distributions.
- **MMD² RBF** — squared Maximum Mean Discrepancy with RBF kernel.
- **FD** — Fréchet Distance (the cell-data analogue of FID for images).

For reconstruction tasks they also report **RE** (reconstruction error), **PCC** (Pearson correlation), **MSE**.

**Generation benchmark numbers (Palla 2025, Table 2 — unconditional, HVGs):**

| Dataset | Metric | scLDM | CFGen | scDiffusion |
|---|---|---|---|---|
| Dentate Gyrus | W2 | 10.817 | 12.617 | 17.443 |
| Dentate Gyrus | MMD² RBF | 0.023 | 0.022 | — |
| Dentate Gyrus | FD | 28.4 | 28.1 | — |
| Tabula Muris | W2 | 10.295 | 11.658 | — |
| Tabula Muris | MMD² RBF | 0.004 | 0.008 | — |
| Tabula Muris | FD | 13.13 | 36.37 | — |
| HLCA | W2 | 10.419 | 12.433 | — |
| HLCA | MMD² RBF | 0.007 | 0.007 | — |
| HLCA | FD | 18.024 | 24.639 | — |

**Conditional (Palla 2025, HVGs):**

| Dataset | W2 (scLDM) | W2 (CFGen) | FD (scLDM) | FD (CFGen) |
|---|---|---|---|---|
| Dentate Gyrus | 10.615 | 11.608 | 34.388 | 41.425 |
| Tabula Muris | 7.717 | 8.921 | 11.008 | 21.517 |
| HLCA | 8.445 | 9.757 | 20.974 | 33.900 |

**Perturbational (Palla 2025, Table 3):**
- **Parse 1M** (cytokine, 2000 HVGs, hold out CD4 Naive × 27 cytokines): scLDM (ω = 1) W2 12.46, MMD² RBF 0.027, FD 18.14. Best baseline CPA W2 13.53, MMD² RBF 1.117, FD 181.32 → **≈90% improvement on MMD² RBF and FD**.
- **Replogle-Nadig** (genetic, 2000 HVGs, hold out 372 hepg2 edits): scLDM (ω = 1) W2 11.29, MMD² RBF 0.200, FD 53.75. Best baseline CPA W2 11.51, MMD² RBF 0.532, FD 126.80 → **≈60% improvement**.

scGPT performs poorly on Replogle perturbation generation (W2 34.17, FD 1247.68) because not all genes are in its vocabulary — a vocabulary-coverage failure mode that any FM with a closed gene set will share. scLDM's guidance weight sweep ω ∈ {1, 5, 10}: **ω = 1 wins almost universally**; higher ω trades reconstruction error against perturbation-specific signal.

### Classification benchmarks — Palla 2025 (Tables 4–5)

**COVID-19 binary infection classification** (averaged across 4 donors):

| Model | F1 | Recall | Precision |
|---|---|---|---|
| TranscriptFormer | 0.814 | 0.829 | 0.801 |
| UCE | 0.775 | 0.781 | 0.771 |
| scGPT | 0.779 | 0.793 | 0.766 |
| Geneformer | 0.768 | 0.781 | 0.757 |
| AIDO.Cell | 0.717 | 0.729 | 0.708 |
| scVI | 0.675 | 0.680 | 0.680 |
| scLDM (20M) | 0.811 | 0.827 | 0.797 |
| scLDM (70M) | 0.815 | 0.830 | 0.801 |
| **scLDM (270M)** | **0.820** | **0.836** | **0.806** |

**Tabula Sapiens 2.0 cell-type classification** (6 tissues, multinomial logistic regression):

| Model | F1 | Recall | Precision |
|---|---|---|---|
| scGPT | 0.800 | 0.802 | 0.806 |
| scVI | 0.799 | 0.794 | 0.814 |
| TranscriptFormer | 0.799 | 0.800 | 0.802 |
| UCE | 0.796 | 0.797 | 0.801 |
| Geneformer | 0.777 | 0.776 | 0.786 |
| AIDO.Cell | 0.724 | 0.715 | 0.748 |
| **scLDM (20M)** | **0.804** | **0.805** | 0.812 |
| scLDM (70M) | 0.802 | 0.802 | 0.810 |
| scLDM (270M) | 0.802 | 0.803 | 0.811 |

Top-tier models all fall within ≤ 0.005 F1 of each other on Tabula Sapiens — a saturated benchmark. COVID-19 is the more discriminative classification task and the only one where scLDM is unambiguously SOTA. **Saturation is itself a diagnostic**: when many architecturally distinct models converge to the same F1, the benchmark is no longer separating them and you need a different metric.

### Interpretability — Palla 2025

> *"in Appendix L.2 we provide an interpretability analysis on the cross-attention scores of the encoder-decoder model of scLDM, showing how the latent tokens map to specific marker gene set patterns."* [Palla 2025]

This is the closest the corpus comes to "signature scoring" on an FM embedding — latent-token-to-gene-set attribution as a built-in alternative to UCell-style signature scoring on raw expression. Palla et al. do **not** actually implement UCell or its derivatives.

### Mean-centred cosine and perturbation-recovery — Littman 2025

[Littman 2025] proposes a six-axis benchmark for gene-perturbation prediction beyond plain MSE, motivated by the observation that **MSE on top-20 DEGs upweights large-effect perturbations** and "using energy distance has the same bias." Their replacement metrics:

1. **MSE on top-20 DEGs per perturbation** — relative MSE = method MSE / no-change MSE. Kept for legacy comparison; criticized for high correlation with effect-size magnitude.
2. **MSE / cosine on union of top-20 DEGs** — more balanced; captures multi-program responses.
3. **Mean-centred cosine similarity.** *The key contribution.* Subtract the average training-set perturbation response from both prediction and ground truth before cosine; this increases dynamic range. Essential because basic cellular processes (cell cycle, ribosome biogenesis) dominate without centring and inflate cosine even for null predictions.
4. **Effect-size prediction (AUROC)** — a non-parametric per-perturbation significance test. For each perturbation with n cells, sample n random cells (1000×), compute pseudobulk Euclidean norm → null distribution; nominal p < 0.05 = "significant effect". Use predicted norm as score.
5. **Response direction (mean cosine on significant perturbations only)** — avoids cosine instability at the origin (where small denominators inflate the score).
6. **Phenocopy recall@10 and AUROC at 4×MAD** — define ground-truth neighbours either by a fixed budget of 10 or by cosine > median + 4·MAD; **PCA(100) + sphering (α = 0.5)** prior to neighbour search.
7. **Gene-set upregulation / downregulation AUROC** — gene-set scores via `sc.tl.score_genes`; ground-truth modulators = perturbations with score > median ± 4·MAD; predict from logFC predictions.

**Knowledge sources used as gene embeddings in Littman 2025:**
- Knowledge graphs: GO Biological Process / Cellular Component / Molecular Function, Reactome, STRING (low / med / high confidence), MSigDB — all node2vec-embedded to 128-dim.
- ML model embeddings: GenePT (gene-name and protein) [Chen & Zou 2023], BioGPT [Luo 2022], ESM2 [Lin 2023], scGPT [Cui 2024, *Nat Methods* 21:1470].
- Experimental tabular: OPS (A549, HeLa) [Funk 2022; Ramezani 2025 cell-morphology atlas], DepMap viability [Tsherniak 2017, *Cell* 170:564].
- Co-expression from training Perturb-seq: cell-level PCA + pseudobulk-level PCA.

**Methodological consequence [Littman 2025]:** mean-centred cosine corrects the legacy MSE bias; phenocopy and gene-set tasks reflect *real* biological discovery use cases (find an alternative target for an undruggable gene; find regulators of a pathway). For an FM evaluation you cannot stop at MSE.

### Open leaderboards [Cui 2025]

[Cui 2025] does not propose new metrics but explicitly notes: open leaderboards — **OpenProblems.bio**, **DREAM challenges** [Meyer 2021; Saez-Rodriguez 2016; Lance 2022 multimodal integration challenge] — are critical and need expansion for multi-modal foundation-model (MFM) evaluation. Their warning: *current evaluation metrics may be against the capability of MFMs to discover new biology*. The metrics reward what we already know how to label.

---

## 6.4 What the metrics *don't* catch

The cumulative reading of Wang, Littman, and Cui is uncomfortable: no published metric reliably catches the failure modes that matter most for downstream use. Specifically:

- **Causality.** Every metric above is correlational. Whether an embedding captures *causal* gene-regulatory relationships (e.g. KO of TF X really would shift the cell toward state Y) is invisible to silhouette, ARI, LISI, even mean-centred cosine. Only held-out perturbation prediction with mean-centred cosine begins to approach this, and even then it tests prediction-of-effect rather than mechanism.
- **Out-of-distribution (OOD) perturbations.** All scIB-style metrics are evaluated in-distribution. scLDM is the only model in the corpus that explicitly holds out perturbations (372 hepg2 edits in Replogle-Nadig; CD4 Naive × 27 cytokines in Parse 1M). Generalization to a new cell line × new perturbation regime is essentially untested elsewhere.
- **Biological-vs-technical distinction.** Batch-correction metrics assume batch = technical. Real batches are confounded with patient, lab, chemistry, year. iLISI rewards mixing all of these — including the genuine biological variation across donors. This is the structural reason scIB rewards Islander: any embedding that erases inter-donor structure while preserving cell-type labels scores well.
- **Annotation granularity dependence.** Wang 2025 Extended Data Table 3 is the cleanest demonstration: Islander scores 0.757 with 144 cell-type labels but only 0.523 with 14. The metric depends on the discretization, not just the embedding.
- **Developmental continuity.** scIB has no term that rewards smooth trajectories between related cell types. scGraph addresses this by design (it compares neighbourhood graphs across cell types) but is itself one paper old at time of writing.
- **Embedding-space geometry assumptions.** Wang's own caveat applies: *"Both scIB and scGraph rely on the assumption of a Euclidean distance within the embedding space, which typically favors higher-dimensional representations."* If the true cell-state manifold is non-Euclidean (a hyperbolic tree, a low-dim curve embedded in high-dim) both metrics will mis-rank.
- **Rare-population fidelity.** Li 2017's ICM example (~11 cells out of 330) is the canonical case: top-line scIB or LISI numbers say nothing about whether rare populations are recoverable. Visualization plus targeted few-shot classification is still the only honest check.

These are the gaps that delta-te must work around — not by inventing metrics but by *layering* the existing ones plus a translation-relevant downstream task.

---

## 6.5 Practical evaluation playbook for delta-te

The delta-te project will feed cell-state embeddings into the conditioning module of a translation-efficiency model. The embedding must:
1. Distinguish biologically meaningful cell states (HEK vs HeLa vs neuron vs hepatocyte).
2. Not collapse states that differ in *translation* even if their transcriptome is similar.
3. Generalize to held-out cell lines.
4. Improve downstream TE prediction (vs no conditioning, vs random conditioning, vs one-hot cell-line labels).

Concrete recommended pipeline:

**Step 1 — scIB suite.** Run the full 12-metric scIB battery on the cell-line panel. Report the four sub-scores (batch mixing, bio-conservation, overall, plus ASW(label = cell line)). **This alone is not sufficient.**

**Step 2 — scGraph.** `pip install scgraph-eval`. Run on the same cell-line panel, with cell line as the "cell type" label and donor / replicate / batch as the batch label. Verify that the embedding does **not** collapse into Islander-style cell islands. Report scGraph score side-by-side with scIB Total in every plot.

**Step 3 — Mean-centred cosine on perturbation response (if perturbation data available).** If perturbation data is available for any of the cell lines (cytokine, drug, CRISPRi), evaluate predicted ΔTE-vs-truth using mean-centred cosine [Littman 2025] — subtract the mean perturbation response across training perturbations before cosine. This is the single most discriminating metric for FM-style cell embeddings.

**Step 4 — Generation-fidelity sanity check (if generative).** If the cell embedding pipeline includes a decoder (scLDM-style), report **W2, MMD² RBF, FD** on held-out HVGs [Palla 2025]. Even if delta-te doesn't decode, these numbers are useful baselines against published FMs.

**Step 5 — Cross-cell-line generalization.** Hold out one cell line entirely (e.g. HEK293T). Train delta-te conditioning on the remainder. Test: does the held-out embedding place HEK293T sensibly in the embedding space (k-NN by tissue), and does it improve delta-te TE prediction vs a random conditioning vector?

**Step 6 — Translation-relevant downstream task.** **This is the metric that ultimately matters for delta-te.** Two suggested concrete probes:
- **TE-prediction R² with vs without cell-state conditioning.** Report ΔR² and 95% bootstrap CI per cell line. If conditioning doesn't move the needle, the embedding is not pulling its weight regardless of how good it looks in scIB.
- **Cross-cell-line TE generalization gap.** Train on N–1 cell lines, evaluate on the held-out line. Report R² (held-out) / R² (in-domain) as a generalization ratio. A good cell-state embedding should narrow this gap relative to one-hot cell-line labels.

**Step 7 — Rare-population audit (Li 2017's lesson).** For any cell-line panel that includes rare or transitional states (iPSC-derived progenitors, stressed/dying cells flagged by QC), manually plot UMAP and confirm those subpopulations are recoverable. scIB will not flag their disappearance.

**Step 8 — Saturation check (Palla 2025's lesson).** If scLDM and TranscriptFormer agree to ≤ 0.005 F1 on Tabula Sapiens, your benchmark is saturated. If multiple cell-state embeddings produce identical delta-te R², your downstream task is saturated and you need a harder hold-out split (e.g. cross-tissue, not cross-donor-same-tissue).

**Step 9 — Annotation-granularity sensitivity (Wang 2025's lesson).** Re-run scIB at two annotation depths: coarse (tissue or major lineage) and fine (cell-type subtype). If the ranking of methods flips between coarse and fine — as it did for Islander (0.757 fine → 0.523 coarse) — your embedding is gaming the granularity rather than capturing biology.

**Step 10 — Pre-register everything.** Before training the final delta-te conditioning module, write down which metrics will be used, with what splits, against what baselines. Otherwise the same metric-overfitting failure mode that produced Islander will re-emerge at the project scale.

**Minimum reporting set for any cell-state embedding in delta-te:**

| Axis | Metric | Source |
|---|---|---|
| Batch / cell-type structure | scIB Total + 4 sub-scores | [Wang 2025] |
| Biological-graph fidelity | scGraph score | [Wang 2025] |
| Perturbation recovery (if applicable) | Mean-centred cosine + phenocopy recall@10 | [Littman 2025] |
| Generation fidelity (if applicable) | W2, MMD² RBF, FD on HVGs | [Palla 2025] |
| Downstream utility | ΔR² for TE prediction with vs without conditioning | delta-te |
| Generalization | Cross-cell-line TE R² ratio | delta-te |
| Granularity robustness | scIB at two annotation depths | [Wang 2025] |

If a candidate cell-state embedding cannot demonstrate gains on at least **scGraph + downstream TE R²**, it should not be promoted to the conditioning module regardless of how high its scIB Total is.

---

## Cross-references

- **§04 Integration methods (BBKNN, scVI, scANVI, scGen, scPoli, Harmony).** Methods evaluated in this section are introduced in §04; their failure modes under scGraph are explained here. BBKNN's strong scGraph performance on the fetal-lung benchmark is one of the few unambiguous "your old, simple method actually works" results in the corpus.
- **§08 Foundation models for cells (scGPT, Geneformer, UCE, TranscriptFormer, scLDM, AIDO.Cell).** All FM-level numbers reported here (Palla 2025 Tables 2–5) belong to §08's model-by-model write-up; this section gives only the evaluation framework around them.
- **§09 delta-te application — cell-state conditioning.** The playbook in §6.5 is the immediate input to the delta-te conditioning-module design. Choices made there (which cell lines to include, which split to use, which metric to optimize) propagate directly from this section.

---

*Section last reconciled against [Wang 2025], [Palla 2025], [Littman 2025], [Cui 2025], [Gim 2025], [Bunne 2023], [Li 2017], [Love 2014], [George 2023], [Deutsch 2024] (auxiliary), [Korsunsky 2019].*
