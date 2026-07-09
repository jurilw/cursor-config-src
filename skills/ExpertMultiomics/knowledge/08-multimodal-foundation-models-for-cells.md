# 08 — Multimodal foundation models for cells

## Executive summary

Between 2023 and 2025 the cell-FM space went from a handful of speculative pre-prints to a crowded family: Geneformer, scGPT, scFoundation, UCE, scLDM, CellLM, TranscriptFormer, AIDO.Cell, GenePT, SATURN, scBERT, scVI. All of them ingest single-cell (and increasingly multi-omic) measurements, pretrain with self-supervision on tens of millions of cells, and emit either an embedding or a conditional generation. Crucially they are **not databases** — they encode patterns from a pretraining corpus and can hallucinate, are biased by their training distribution, and routinely lose to PCA on careful benchmarks ([Wang 2025] showed Geneformer scIB Total = 0.515 and scGPT HVG = 0.488 versus PCA 0.567–0.570 on the Fetal Lung donor split; [Liu 2023; Kedzierska 2025] reach similar conclusions in zero-shot evaluations). Two architectural axes structure the family tree: **tokenization style** (gene-token rank-based à la Geneformer vs. continuous-expression à la scFoundation) and **modality coverage** (unimodal scRNA-only vs. multimodal scRNA + ATAC + protein + spatial). Looking forward, [Cui 2025] argues for a unified-transformer programme — one model trained jointly across omics with hybrid multilevel attention, prompt tokens and cross-modal generation objectives — whereas [Littman 2025] makes the opposite, sharper present-day claim: at this moment in 2025, **knowledge-source diversity beats architectural sophistication**, and a 128-dim multi-source embedding pooled through 2-layer attention (PRESAGE) outperforms scGPT, GEARS and scLAMBDA by 6–20% on perturbation prediction. [Palla 2025]'s scLDM (a 270M-parameter transformer-VAE + latent diffusion model with Negative-Binomial decoder and classifier-free guidance) is the concrete 2025 instance of the multi-modal future. [Bunne 2023] places all of this inside the AI Virtual Cell (AIVC) programme: foundation models are the cellular-scale Universal Representation, fed into Decoder and Manipulator Virtual Instruments that produce labels, images, or perturbed states.

---

## 8.1 The family tree of cell foundation models

Where the field sits in mid-2025, with as much architectural specificity as the sources commit to:

| Model | Tokenization | Pretrain corpus | Objective | Sweet-spot use |
|---|---|---|---|---|
| **Geneformer** [Theodoris 2023 Nature] | Gene-token, **rank-based** (genes ordered by expression rank within a cell, then tokenized) | ≈30M scRNA-seq cells (Genecorpus-30M) | Masked-language modelling (MLM) on gene-rank sequence | Cell-state classification; network-biology transfer; zero-shot perturbation ranking |
| **scGPT** [Cui 2024 Nat. Methods] | Gene-token + **binned continuous expression** value-token | ≈33M cells from CZ CELLxGENE; multi-omics variants ("genetic" + "chemical") | Generative autoregressive next-token prediction of (gene, expression-bin) pairs | Multi-omics fine-tuning; perturbation prediction (with fine-tune); GRN inference |
| **scFoundation** [referenced in Cui 2025] | Continuous-expression, ReLU-projected | ≈50M cells | Masked-autoencoder over expression vector (read-depth-aware) | Imputation; drug-response prediction; bulk-→-single-cell deconvolution |
| **scBERT** [referenced in Cui 2025, ref 47] | Gene-token, binned expression | scRNA-seq atlas | MLM-style | Cell-type annotation |
| **UCE (Universal Cell Embeddings)** [Rosen 2023 bioRxiv] | Gene-token, protein-sequence-conditioned tokens (so cross-species transfer works without orthology mapping) | Multi-species scRNA atlas, ≈36M cells, 8 species | Contrastive + masked objectives | Cross-species cell-type transfer; "universal" cell embedding space |
| **SATURN** [Rosen 2024 Nat. Methods] | Gene-token with protein-LM-derived gene embeddings (ESM-style) | Multi-species scRNA | Contrastive across species | Cross-species integration without orthology |
| **GenePT** [Chen & Zou 2024] | Gene-name → ChatGPT-generated text embedding; cell = mean (or weighted) gene embedding | OpenAI text-embedding model (no scRNA pretraining) | None — embeddings are zero-shot from a generic LM | Strong zero-shot baseline; bias-audit anchor (proves how much of "FM signal" is just gene-name semantics) |
| **TranscriptFormer** [Pearce 2025 bioRxiv] | Gene-token, cross-species | 1.5 billion years of evolutionary scRNA span | Generative atlas-modelling | Cross-species cell atlas embedding |
| **AIDO.Cell** [Ho 2024 NeurIPS workshop] | Dense transcriptome-scale (no HVG selection) | scRNA atlas | Self-supervised dense reconstruction | "Scaling dense representations for single cell with transcriptome-scale context" |
| **scVI** [Lopez 2018] | Continuous-expression, gene-by-gene MLP encoder | Per-dataset (not pretrained as FM) | VAE with Negative-Binomial likelihood; latent batch-correction covariate | Strong supervised baseline; gold-standard generative VAE in 2024 benchmarks |
| **scLDM** [Palla 2025] | Gene-token with **drop-zero embedding** + 256 latent tokens; perceiver-style cross-attention | Human Cell Atlas via CZ CELLxGENE Census | **Latent diffusion** on top of transformer-VAE; **Negative-Binomial** decoder; **classifier-free guidance** | Multi-modal joint generative modelling; perturbation-conditioned generation; competitive zero-shot classification |
| **CellLM** [referenced in Cui 2025] | Gene-token | scRNA atlas | LM-style | Cell-state representation |
| **Heimberg 2025 "Cell Atlas FM"** [Heimberg 2025 Nature] | Cell-token search index | CZ CELLxGENE Census | Scalable similarity search of human cells | Atlas retrieval / nearest-cell lookup |
| **PRESAGE** [Littman 2025] | **Not a sequence FM** — multi-source gene embeddings (40 sources) pooled through a 2-layer attention net | ≈40 open-source knowledge bases (CC-BY) + 1 Perturb-seq screen | Supervised MSE on perturbation logFC | Genome-wide *in silico* Perturb-seq from a targeted screen |

**Two architectural axes.**

1. **Tokenization**: Geneformer reads expression as **rank-order** (which makes it insensitive to sequencing depth but discards magnitude); scGPT and scFoundation read **binned or continuous expression** values, exposing magnitude but coupling the model tightly to library-size effects. Both choices are valid; their relative downstream merit is dataset-specific and is *still* contested by the Islander result in §06.
2. **Modality coverage**: most 2023–2024 FMs are unimodal scRNA. The 2025 wave (scLDM, multi-omics scGPT variants, the unified-transformer programme [Cui 2025]) targets **scRNA + ATAC + protein + spatial** in one pretraining pass. This is harder than it sounds because the modalities have different vocabularies (genes vs. peaks vs. proteins), different sparsities, different scales, and rarely the same cells across all modalities.

**One philosophical axis: discriminative vs. generative.** Geneformer/scGPT/UCE optimize for embeddings that downstream tasks can fine-tune on. scLDM and the conditional-generative arm of scGPT optimize for *generation* — give them a cell and a perturbation token, get a counterfactual expression vector back. Generation is strictly harder and the evaluation stack is correspondingly richer (W2 / MMD² / FD on top of cosine-direction and effect-size metrics, see §06).

**[Caption]** *Fig. 1 [Cui 2025]: schematic of the MFM paradigm shift — left, traditional single-task specialist ML with per-task pipelines; right, one MFM pretrained across modalities, fine-tuned or in-context-prompted to many downstream tasks.*

**[Caption]** *Table 1 [Cui 2025]: paradigm comparison. Traditional specialist ML — no pretraining, single task, supervised, overfitting risk, struggles to generalize. MFMs — pretrained across contexts; broad applicability across cell types/modalities; self-supervised + contrastive + cross-modal objectives; in-context learning reduces overfitting; generalizes via shared pretraining knowledge.*

---

## 8.2 Pretraining objectives

The 2023–2025 cell-FM literature uses six recurring self-supervised objectives. They are **not** mutually exclusive — scGPT combines several; scLDM stacks a VAE + diffusion stage on top of a masked-reconstruction stage.

**(i) Masked-language modelling (MLM).** Used by scBERT and (in its bidirectional pretrain phase) by scGPT. Genes are masked at a fixed rate (~15%, NLP heritage), the model predicts their expression bin (or in Geneformer's case, their rank-position) from the context of unmasked genes. This is the workhorse objective; it is cheap, gives stable training, and produces embeddings that linear probes can fine-tune on.

**(ii) Autoregressive next-token generation.** Used by scGPT in its generative head: gene-token at position *t* is predicted from gene-tokens 0…*t*−1. Compatible with the "scGPT" naming. Useful for *generation* tasks (predict the rest of the transcriptome given a partial cell profile) and underpins the in-silico-perturbation head where the perturbation token is prepended.

**(iii) Masked autoencoder over continuous expression.** Used by scFoundation. Instead of binning, the model encodes the entire (sparse) continuous-expression vector through a transformer, masks a subset of genes, and reconstructs them with a regression head. Read-depth is provided as a conditioning token so the model learns to reconstruct *deeper* profiles from *shallower* ones — explicitly framing read-depth as a covariate rather than a confound.

**(iv) Contrastive self-supervision.** Used by UCE, SATURN, and called for explicitly by [Cui 2025]: positive pairs = paired-omic measurements from the **same cell** (e.g. ATAC + RNA from a 10x Multiome droplet); negative pairs = different cells. Analogue of SimCLR / CLIP. Gives strong cross-modal alignment when paired-modality data exist — which they often do not, hence the hard practical constraint that contrastive multi-modal FMs are corpus-limited.

**(v) Cross-modal generation.** Cui 2025's most original objective: predict modality B given modality A. Prompt tokens `<mRNA>` and `<protein>` flag which modality is being asked for. Conditional generation generalises this to `<knockout>` + cell profile → post-perturbation profile (the GEARS / CPA / CellOT lineage absorbed into a single FM).

**(vi) Generative diffusion in latent space.** scLDM is the headline 2025 example. After a transformer-VAE compresses a cell into 256 latent tokens, a **latent diffusion model** is trained to denoise Gaussian noise into the latent posterior. Conditioning tokens (cell type, perturbation, tissue) enter via **classifier-free guidance**: at training time, drop the condition with some probability; at inference time, extrapolate between conditional and unconditional scores with a guidance scale γ. The decoder is **Negative-Binomial** (preserving discrete-count likelihoods, matching scVI tradition).

[Cui 2025] frames a unified "prompt-token framework" that bundles all six objectives:

- **Modality tokens**: `<mRNA>`, `<protein>`, `<chromatin>`, `<metabolite>`.
- **Condition tokens**: `<t+1>` (longitudinal), `<knockout=X>`, `<drug=Y>`, `<tissue=Z>`.
- **Meta tokens**: `<start generation>`, `<cls>`, `<mask>`.

This lets one set of weights handle masked imputation, longitudinal generation (mRNA at *t* → mRNA at *t*+1), cross-modal generation (mRNA → protein abundance), conditional perturbation generation, and contrastive cross-cell alignment — all sharing the transformer trunk.

**[Caption]** *Fig. 3b [Cui 2025]: hybrid multilevel attention. Intramodal self-attention handles gene–gene and nucleotide–nucleotide interactions within a single modality. Intermodal/global attention handles gene↔protein, transcript↔chromatin. Inspired by SwinTransformer and MultiScale ViT — not yet applied to biology in 2025.*

**[Caption]** *Fig. 4a [Cui 2025]: prompt-token framework. Modality tokens, condition tokens (`<t+1>`, `<knockout>`) and meta tokens (`<start generation>`) compose a unified vocabulary for multi-task parameter sharing.*

---

## 8.3 What foundation models are *not*

This is the section that ought to be tattooed on every grant application that mentions "foundation model" in 2025–2026.

**(i) FMs are not databases.** A foundation model encodes statistical patterns of its pretraining corpus into parameters. It does not retrieve facts; it interpolates within the manifold defined by its training distribution. A query that probes a region of cell-state space *outside* the pretraining manifold (e.g. a tissue or species under-represented in CZ CELLxGENE) returns a confident-sounding but unreliable prediction. The literature is consistent on this: [Cui 2025] explicitly characterises MFMs as "deep models pretrained with self-supervision on diverse omics datasets" — patterns, not records.

**(ii) FMs are not zero-shot oracles.** Geneformer and scGPT were both billed at release as performing competitive **zero-shot** cell-type annotation and perturbation prediction. Two subsequent evaluations have largely walked this back:

- **[Liu 2023 bioRxiv]** — "Evaluating the utilities of foundation models in single-cell data analysis." Multi-task benchmark; FMs do not consistently beat strong supervised baselines on cell-type classification, batch correction, or trajectory inference.
- **[Kedzierska 2025 Genome Biol.]** — "Zero-shot evaluation reveals limitations of single-cell foundation models." On held-out datasets, Geneformer and scGPT zero-shot embeddings are routinely inferior to PCA + Harmony or scVI on cell-type-purity metrics.

Concrete numbers from the Islander benchmark [Wang 2025]: on the **Fetal Lung donor split**, Geneformer scIB Total = **0.515**, scGPT HVG = **0.488**, scGPT FT (fine-tuned) HVG = **0.584**, PCA = **0.567–0.570**. Fine-tuning helps; zero-shot does not.

**(iii) FMs are not unbiased.** The pretraining corpus is a sample, not a census, of cell-state space. CZ CELLxGENE is enriched for human, for healthy tissue, for the modalities and protocols that dominated 2018–2024 (10x Chromium v3, 10x Multiome, MERFISH). Species, tissues, disease states, and protocols outside this distribution are under-represented and the FM's predictions there inherit the bias. SATURN and UCE try to mitigate the cross-species axis specifically; nothing on the market in 2025 mitigates the protocol-coverage axis.

**(iv) FMs are not better at every benchmark.** When biology is interpretable, *n* small, and signal strong, classical methods can outperform FM embeddings simply because the latter add noise without adding signal. [Gim 2025] uses Seurat + DESeq2 + WGCNA + CellChat + Monocle3 + IReNA — no FM — on a 37-donor matrisome study and gets interpretable cell-type-and-time-resolved expression programmes that an FM embedding could only obscure. The lesson generalises: **match the tool to the question; do not match the question to the tool.**

**(v) FMs are not compositionally safe.** [Quinn 2017]'s compositional-data critique applies at the FM level too: if a foundation model is trained on raw counts normalised only by library size, the resulting embeddings inherit spurious compositional correlations. CoDA-aware preprocessing (clr or alr transformation, or proportionality-based gene-gene similarity matrices) is a principled remedy that almost none of the current FMs implement. Foundation models that ingest raw counts must implement the analogue internally (e.g. learned variance stabilisation); the lineage from [Love 2014]'s rlog through [Li 2017]'s SCRL anticipated this and the modern FMs largely repeat the original mistakes.

**(vi) FMs are not free of prior structure.** [Li 2017]'s SCRL is, in 2017 terms, a **shallow foundation-model-like representation** for single cells: pretrained jointly on data (the scRNA-seq expression network) and prior knowledge (a pathway graph, IntPath), producing a shared embedding space for cells and genes. The architectural ideas SCRL anticipates and that modern FMs inherit — shared embedding space for cells and genes, prior-knowledge injection via auxiliary graph, negative sampling / asynchronous SGD / edge sampling — show that the "pretrained representation" paradigm pre-dates transformers by half a decade. What changed in 2023–2025 is scale, not concept.

---

## 8.4 Cui 2025 perspective — the multimodal future

[Cui 2025] is the field's most committed long-horizon argument for a single, unified multimodal foundation model (MFM) for cell biology. Its core thesis:

**Definition.** MFMs = deep models, transformer-based, pretrained with self-supervision on diverse omics datasets (transcriptomics, proteomics, metabolomics, epigenomics, spatial), transferring to downstream tasks (cell typing, biomarker discovery, GRN inference, in silico perturbation).

**Architectural backbone: transformer.** Attention mechanism recapitulates biomolecule interactions — "self-attention can be taken as a strong biological inductive bias", since each RNA molecule (token) interacts with others, and the attention pattern models gene interactions. Pioneering precedents cited:

- **AlphaFold2** (ref 40), **RoseTTAfold** (ref 41) — protein-structure transformers.
- **ESM2 / ESM3** (refs 42–43) — protein sequence LMs.
- **Enformer** (ref 44) — transformer on DNA → expression + chromatin.
- **scGPT** (ref 45), **Geneformer** (ref 46), **scBERT** (ref 47) — single-cell transformers.

**Three desired computational components** for the unified MFM:

1. **Unified tokenization across modalities.** Low-level: nucleotide k-mer subwords as in DNABERT/DNABERT-2. Medium: motifs. High: whole genes/proteins. **"Early fusion"** — integrate at the tokenization stage, not at a late projection head. This is hard because the natural tokens of each modality (genes vs. peaks vs. proteins vs. metabolites) live in different vocabularies; the design choice is whether to share embedding tables (forcing alignment) or learn modality-specific embeddings with cross-modal attention layers.
2. **Hybrid multilevel attention.** Intramodal self-attention for gene–gene, nucleotide–nucleotide within one modality; intermodal/global attention for gene↔protein, transcript↔chromatin. Inspired by SwinTransformer, MultiScale ViT — not yet applied to biology in 2025. The motivation is computational: gene-gene attention is *N*×*N* over ≈20K genes, and stacking that with cross-modal attention naively explodes to ((*N_modality_1* + *N_modality_2* + …))² — hence hierarchical / hybrid attention.
3. **Intramodal + cross-modal training tasks with prompt tokens.** As summarised in §8.2: token reconstruction (MLM), longitudinal generation (mRNA at *t* → *t*+1), cross-modal generation (mRNA → protein abundance), conditional generation (`<knockout>` + cell profile → post-perturbation profile), contrastive self-supervision (positive pairs = paired-omics from same cell). All sharing modality / condition / meta tokens.

**Expected MFM characteristics — three "C" capabilities for cellular states**:

- **Contextualize** — place a cell in the continuum of cell states across tissues and conditions.
- **Compare** — bring heterogeneous measurements/modalities into a common reference frame.
- **Complete** — generate missing modalities to reconstruct full cell profiles *in silico*.

**Lab-in-the-loop workflow (Fig. 2b [Cui 2025]).**

1. Pretrain MFM on large diverse multi-omics → biologically meaningful representations.
2. Verify MFM "recapitulates the system" by *in silico* reproducing experimental replicates.
3. Query MFM to extract insights, generate hypotheses.
4. MFM proposes next experiments (e.g. cell lines with high uncertainty for drug efficacy).
5. Wet lab runs experiments → outcomes integrated into training data → MFM updated.
6. Iterate.

This represents a paradigm shift from hypothesis-driven, discipline-specific biology (cancer cells for cancer; cardiac cells for heart) to **data-centric, transdisciplinary biology** with shared foundational rules across cell/tissue types.

**Three opportunities laid out in detail.**

- **Characterising tissue heterogeneity.** Glioblastoma scRNA-seq transcriptional heterogeneity [Patel 2014, Science 344:1396]; epigenomic discrimination of tumour subclones [Eyler 2020, Genome Biol 21:174]; CyTOF for cancer signalling [Chevrier 2017]; continuous (vs. discrete) cell-state description; integration via scArches, Seurat v4 reference-mapping.
- **Gene functions + GRNs.** Gene function from sequence alone [DNABERT, DNABERT-2]; cell atlases of scRNA-seq learn functions (Geneformer, ref 46). **GRNs are inherently multi-omics AND context-specific** — MFMs can address both by pretraining on diverse contexts. TF binding is highly dynamic across tissues/conditions [Kim & Wysocka 2023, Mol Cell 83:373]. GRN databases cited: TRRUST v2 [Han 2018], RegNetwork [Liu 2015]. Inference methods cited: ARACNE [Margolin 2006], WGCNA [Langfelder 2008]. Integration of chromatin + expression: ATAC-seq [Buenrostro 2013], Lisa [Qin 2020].
- ***In silico* perturbation.** Extends scGPT/CellOracle/Geneformer/CellOT/CPA/chemCPA/GEARS to multi-omics. Combinatorial space scales 2^*k* − 1 in *k*-gene perturbations; *in silico* screening is therefore essential — no wet-lab campaign can hit even a fraction of double-knockout space.

**Knowledge integration directions.**

- **Structured**: knowledge graphs (GO, Reactome, TRRUST, RegNetwork) → graph-embedding (node2vec, GraphSAGE) → initialisation of gene-token embeddings.
- **Unstructured**: retrieval-augmented from biomedical literature using BioGPT / Med-PaLM-style embeddings appended to MFM input (analogue: ProLLaMA for protein sequences with multi-task training and instruction tuning).

**Why ATAC + RNA + protein joint pretrain is hard (synthesised from Cui 2025 + scLDM context).** Five reasons:

1. **Sparse paired-modality data**: 10x Multiome (RNA + ATAC) covers a small slice of CZ CELLxGENE; CITE-seq (RNA + ~30 antibodies) is even smaller; tri-modal data essentially do not exist at atlas scale.
2. **Different vocabularies**: ~20K genes for RNA, ~hundreds of thousands of peaks for ATAC, ~10K–20K proteins, hundreds of metabolites. Naive shared token tables fail.
3. **Different sparsities and likelihoods**: scRNA is well-modelled by Negative-Binomial; ATAC is binary or low-count Poisson; protein abundance from CITE-seq is right-skewed Gaussian after `clr`-style normalisation.
4. **Modality alignment loss**: paired-omic measurements from the same cell are noisy on each side; matching them in a shared latent space requires a contrastive or alignment loss that is robust to per-modality noise.
5. **Perturbation-conditioned generation requires modality-consistent counterfactuals**: knocking out gene X must produce a coherent prediction across RNA, ATAC, and protein simultaneously, with the right causal structure (chromatin changes upstream of RNA; protein lagging RNA).

---

## 8.5 Littman 2025 — gene embedding methods at present

[Littman 2025] is, on the surface, a single-cell perturbation-prediction paper. Its deeper contribution is an empirical finding that should reshape how the field allocates engineering effort in 2025–2026: **knowledge-source diversity beats architecture**.

### PRESAGE in one paragraph

**PRESAGE** (Perturbation Response EStimation with Aggregated Gene Embeddings) maps gene identities → multi-source gene embeddings → shared latent space → predicted log fold-change profile of perturbation response. Two-part workflow: (1) integrate heterogeneous prior knowledge by transforming gene identities into multidimensional embedding vectors per source then combining them; (2) train on Perturb-seq from a subset of perturbed genes to map embeddings → expression response, then predict unseen perturbations in the same system → effectively an *in silico* genome-wide Perturb-seq from a targeted screen.

### Knowledge source strategies (two preprocessing pipelines)

- **Graph-structured** sources (GO biological process / molecular function / cellular component, Reactome, STRING low/medium/high confidence) → **node2vec** embeddings. Hyperparameters: embedding size = 128, walk length = 100, context size = 5, walks per node = 3, negative samples = 3, *p* = 1.0, *q* = 2.0, batch = 32, Adam lr = 0.01, patience = 3.
- **Tabular/structured** (ML-model embeddings: ESM, BioGPT, GenePT (protein), GenePT (gene); experimental: Optical Pooled Screens [Funk 2022 essential genes; Ramezani 2025 cell-morphology atlas]; viability via DepMap / Cancer Dependency Map; Perturb-seq from other systems) → PCA to 128 components (zero-pad if smaller).
- **Co-expression** (computed on training Perturb-seq itself): single-cell-level PCA on cell × gene logFC (128 components, gene loadings as embeddings) AND pseudobulk-level PCA on perturbation × gene logFC (128 components).

**Total: ≈40 open-source knowledge bases / datasets (mostly CC-BY), extensible.** Simply concatenating all embeddings already shows UMAP concordance with Perturb-seq ground truth, suggesting recoverable signal pre-training [Fig. 1b, ED Fig. 1].

### Model architecture (three modules)

1. **Embedding transformation / alignment**: source-specific feed-forward MLPs (each 128-dim input → shared latent); embeddings masked when a source has no info for a gene.
2. **Gene-embedding pooling** (mode chosen by "attention weight" hyperparameter):
   - *Global pooling*: learnable vector of length = #sources → softmax (with temperature) → weighted mean of source embeddings. Single weight vector shared across all genes.
   - *Attention-based pooling*: Graph Attention Network (GATConv, pytorch-geometric) with a learnable virtual node. Each source = node, connected to virtual node; message flows source → virtual only; shared GAT weights across layers. 5 heads, mean-pool (`concat=False`).
3. **Output linear layer** maps shared latent → logFC vector. Trained end-to-end with MSE on average logFC per perturbation.

**Hyperparameters (universal)**: embedding size 128, attention weight 0.85, softmax temperature 0.1, 2 attention layers, weight decay 1e-15. Essential genes (small model): MLP latent 128, 2 hidden, final 512; batch 16. Genome-scale (large): latent 256, 3 hidden, final 1024; batch 256.

Learning rates per dataset:

| K562 GW | K562 ess | RPE1 | HEPG2 | Jurkat |
|---|---|---|---|---|
| 1.24e-3 | 2.44e-3 | 1.7e-3 | 1.40e-3 | 2.99e-3 |

### Datasets

Five Perturb-seq screens, all CRISPRi knockdown:

- K562 essential (2,057 perturbed genes) [Replogle 2022]
- RPE1 essential (2,393) [Replogle 2022]
- K562 genome-scale (9,866 perturbations) [Replogle 2022]
- HepG2 essential (2,393) [Nadig 2024, GSE264667]
- Jurkat essential (2,393) [Nadig 2024]

### Preprocessing

Top 5,000 HVGs via scanpy `highly_variable_genes` (`min_disp=0.5, max_disp=inf, min_mean=0.0125, max_mean=3, span=0.3, n_bins=20, flavor='seurat'`) on single-cell non-targeting controls; perturbed genes not meeting HVG cutoff added back. log(TP10k + 1) → logFC via subtraction of mean expression in NTCs → mean over cells per perturbation = pseudobulk logFC. 5-fold CV (20% test, 2/3 of remaining train, 1/3 validation for early stopping); fold 1 used for hyperparam tuning and excluded from quantitative evaluation.

### Headline results

- **Effect-size prediction (AUROC).** PRESAGE outperforms next-best (scLAMBDA) by **6–10%**; PRESAGE(+Perturb-seq) by **>20%**, achieving avg AUROC > **0.85** on essential gene datasets. GEARS and scGPT barely exceed random (AUROC ≈ 0.5) on some datasets.
- **Response direction (mean-centred cosine similarity).** PRESAGE and +Perturb-seq markedly outperform; +Perturb-seq especially strong on essential genes (**123.6% gain** over scLAMBDA for PRESAGE, **213.9% gain** for +Perturb-seq on K562 genome-scale essential subset). Non-essential genes: only **10.9% / 8.5%** gains, absolute cosine ~0.05 vs ~0.25 essential — attributed to (1) weaker effects, (2) cell-line-specific responses, (3) no non-essential genes in Perturb-seq priors.
- **Phenocopy task (recall@10 nearest neighbours).** PRESAGE 75.8%–153.1% better than scLAMBDA; +Perturb-seq variant approaches **50% recall** on most essential gene datasets. Raw concatenated embeddings (no PRESAGE training) perform 53.0%–73.6% worse — confirming the model adds value beyond the priors. PRESAGE and +Perturb-seq outperform the K562-genome-scale-as-biological-replicate baseline by **12.6%** and **41.8%** respectively. Perturb-seq priors give 50% boost on spliceosome clusters but minimal gain on proteasome [Fig. 5g, ED Fig. 13].
- **Gene-set phenotype task (AUROC for up/down-regulators of gene sets from Replogle).** PRESAGE +9.4% / +6.2%; +Perturb-seq +16.5% / +14.2% over scLAMBDA next-best.

### Ablations — the architecture-vs-knowledge claim

- **Architecture vs. knowledge sources.** Linear (elastic net, α=0.117, l1_ratio=0.0254) and kNN (PCA 100 + KNeighbors *k*=5) variants are within striking distance of the full neural model — the neural net contributes 3.6–8.1% on effect-size, 13.6–30.9% on direction. **Knowledge sources are the dominant driver.**
- **PRESAGE(GO) / PRESAGE(GenePT) / PRESAGE(scGPT)** matched-source variants outperform the original methods (GEARS / scLAMBDA / scGPT) using the same priors — proving the architecture leverages each source effectively, but also that the *priors* are doing most of the work.
- **PRESAGE (Perturb-seq only)** beats baseline PRESAGE on effect-size and direction. Combining (+Perturb-seq) adds another 2.3–4.9% on direction. Perturb-seq is the single most informative prior.
- **Training set scaling**: rapid gains to ~20% of dataset, then shallow; K562 genome-scale saturates by ~40%. PRESAGE effect-size predictions often surpass 20-cell/perturbation subsampling baselines; direction matches 10-cell/perturbation subsampling. ⇒ **shallow screens across many systems > deep profiling of one.**
- **Performance correlates with neighborhood density**: avg *k*-NN distance in concatenated embedding ↔ cosine prediction performance, Pearson *r* = **−0.51**.

### Attention-based knowledge-source attribution

PRESAGE global weights generally favour **ML-derived embeddings** (ESM, BioGPT) and **perturbation data** (OPS datasets) over classical knowledge graphs (MSigDB). Exception: **GO Cellular Component** keeps high weight across all datasets. Genome-scale K562 distinct: upweights STRING and HeLa OPS, downweights GenePT(Protein), BioGPT, GO CC, A549 OPS, ESM. GO-GSEA on attention-ranked perturbations: transcription-initiation / RNA-localization genes attend STRING (medium); Mediator Complex / Nuclear Receptor Binding → DepMap; exonuclease-activity genes → GenePT (Protein).

### Sphering: the evaluation primitive

PRESAGE's evaluation pipeline turns on a normalisation step that is itself worth lifting out as a primitive. **Sphering** is the post-hoc transform that makes perturbation similarities comparable across cells/replicates/sources:

1. PCA → **100 components** (200 for visualisation: Fig. 1b, 5c, 6c, 6f, ED Fig. 1, ED Fig. 11).
2. **Whiten/sphere** with shrinkage **0.5** toward identity matrix.
3. **Cosine similarity** between sphered vectors.

Sphering is computed on the **entire dataset** (not controls only) so the procedure is compatible with predicted pseudobulk outputs. UMAP via scanpy `sc.pp.neighbors(n_neighbors=10, metric='cosine')` + `sc.tl.umap(min_dist=0.25, spread=0)`. Leiden clusters via `sc.tl.leiden(resolution=0.5)` for Fig. 5b/6b/ED 11/14; resolution=1 for Fig. 1b/ED 1.

### Significance call and phenocopy task

**Significance call for "perturbation has a strong effect".** For each perturbation with *n* cells: sample *n* random cells from full dataset, compute pseudobulk, take Euclidean norm of resulting vector → repeat 1,000× → null distribution → p-value by comparing ground-truth norm. Sampling uses **all cells** (not just controls) to account for shared effects across most perturbations. Nominal *p* < 0.05 = significant. Critical because most predictive methods do not reflect heterogeneous noise levels of ground-truth data and just output a deterministic expression vector; thus Euclidean norm of the prediction is used to rank for AUROC.

**Phenocopy task variants.**

- *Fixed budget*: top-10 nearest neighbours (cosine, sphered representation) defined as ground truth; recall@10 metric.
- *MAD4 variant*: ground-truth neighbours = those whose cosine to anchor exceeds median + 4 × MAD; AUROC reported, averaged over anchors. Safeguards against spurious weak ties.
- Anchors = train-set perturbations with significant effect (default), or test-set perturbations (Extended Data Fig. 12b for sensitivity check).

**Biological-replicate baseline for phenocopy.** Treat K562 genome-scale dataset (subset to essential genes) as a "biological replicate" of K562 essential dataset and use its neighbourhood relations as predictions. PRESAGE beats this by **12.6%**; PRESAGE(+Perturb-seq) by **41.8%** — i.e. the model is more reproducible than a re-run of the experiment.

**Gene-set scoring (`sc.tl.score_genes`).** Gene sets from Replogle 2022 K562 essential gene clusters. For each set, score the predicted and ground-truth pseudobulk logFC matrices. Ground-truth modulators = perturbations beyond median ± 4·MAD of scores. AUROC for up-regulators uses raw score; for down-regulators flip sign. Number of significant gene-set modulators ranges ~130–250 per gene set in genome-scale data.

**Comparison-to-subsampling baselines.** To simulate cheaper Perturb-seq screens, subsample the ground-truth test set to a target avg #cells per perturbation, use empirical pseudobulks as predictions. Dropouts (some perturbations end up with zero cells) handled by predicting the zero vector. PRESAGE effect-size predictions surpass 20-cell/perturbation subsampling; direction predictions match 10-cell/perturbation subsampling.

### The Littman 2025 thesis, stated cleanly

> **Knowledge-source diversity > architecture, at this point in 2025.**

A 2-layer attention-pooling net over 40 open-source priors beats sequence-transformer FMs (scGPT) and GNN-based perturbation predictors (GEARS) by 6–20% on the headline metrics. Per-source attribution shows the most informative priors are ML-derived embeddings and perturbation screens — *not* classical knowledge graphs — but the diversity itself is what matters. For delta-te this is a load-bearing finding: section §09 should treat multi-source gene/cell embeddings as a primary design lever, not a secondary nice-to-have.

---

## 8.6 Palla 2025 scLDM — concrete instance of a multi-modal latent diffusion model for cells

[Palla 2025]'s scLDM is the most architecturally explicit 2025 example of where the cell-FM field is going. It instantiates several of Cui 2025's desiderata (transformer trunk, latent compression, generative objective) and adds a diffusion stage on top.

### Architecture in three layers

**Layer 1 — Transformer-VAE encoder.** Cells (gene-expression vectors) enter the model via a **drop-zero embedding** (only non-zero genes are tokenised, with gene-id + value-bin embeddings). The encoder is a stack of **MCAB (Multi-head Cross-Attention Block) blocks** with **256 latent tokens** (perceiver-style cross-attention from the variable-length input to a fixed-size latent set). This makes the model **gene-exchangeable**: permuting the input gene order does not change the latent, which matches the actual symmetry of scRNA data.

**Layer 2 — Negative-Binomial decoder.** Latents are projected back to gene-expression space and the decoder outputs the parameters of a **Negative-Binomial** distribution per gene (scVI tradition; preserves discrete count likelihoods and over-dispersion). Reconstruction loss is the NB log-likelihood.

**Layer 3 — Latent diffusion model.** A diffusion model is trained on the 256-token latent space to denoise Gaussian noise into the latent posterior. Conditioning (cell type, perturbation, tissue) is injected via **classifier-free guidance**: at training time, drop the condition with some probability; at inference time, extrapolate between conditional and unconditional scores with a guidance scale γ.

### scLDM-VAE Census — the three variants

Three variants (**≈20M / 70M / 270M parameters**) trained on the **Human Cell Atlas via CZ CELLxGENE Census** (`https://cellxgene.cziscience.com/`). Hyperparameter ranges:

- Number of MCAB blocks ∈ {8, 16}
- Attention heads ∈ {8, 16}
- Layers ∈ {8, 16}
- **256 latent tokens** (fixed across variants)
- Embedding size ∈ {256, 512, 768}
- LayerNorm

### Benchmarks

**Out-of-distribution test on COVID-19 lung and Tabula Sapiens 2.0** (paper Section 6). The 270M model wins on COVID-19; the 20M wins on Tabula Sapiens (variations within standard error).

Other foundation models benchmarked (all out-of-the-box embeddings, dimensionally normalised to **PCA-128**):

- **TranscriptFormer** [Pearce 2025 bioRxiv] — cross-species generative cell atlas across 1.5 billion years of evolution.
- **UCE (Universal Cell Embeddings)** [Rosen 2023 bioRxiv].
- **scGPT** [Cui 2024 Nat. Methods] — two configurations: 'genetic' (for Replogle) and 'chemical' (for Parse 1M).
- **Geneformer** [Theodoris 2023 Nature].
- **AIDO.Cell** [Ho 2024 NeurIPS workshop] — scaling dense representations for single cell with transcriptome-scale context.
- **scVI** [Lopez 2018] — VAE-based generative baseline.

### Architectural lesson from scLDM

> A fully-transformer VAE that **explicitly models gene exchangeability** (via MCAB pseudoinputs, drop-zero embedding, Negative-Binomial decoder) outperforms MLP-based VAEs (scVI, CFGen) on reconstruction and matches or beats transformer-based atlas FMs on classification.

The inductive bias of **exchangeability** is more important than scale alone. This sits in productive tension with Littman 2025's "knowledge-source diversity > architecture" thesis: for *generation*, the right inductive bias matters; for *perturbation prediction*, the right *priors* matter. Both can be true; they target different downstream tasks.

### Why scLDM matters for the unified-MFM programme

scLDM is not yet truly multi-modal — its strongest results are on scRNA only — but the architecture is a natural extension point:

- Add modality tokens (`<ATAC>`, `<protein>`) to the MCAB cross-attention input → unified tokenization (Cui 2025 component 1).
- Use per-modality NB / Poisson / Gaussian decoders sharing the same latent → multi-likelihood support.
- Train a single latent diffusion model with modality-specific conditioning → classifier-free guidance across modality completion as well as perturbation.

The 256-latent-token bottleneck is the key design choice that makes this scalable: full-rank cell × gene cross-attention would not, but cross-attending from any-length input to 256 fixed tokens does.

---

## 8.7 Open questions

The literature, taken as a whole, leaves a handful of structural problems unresolved. These are the questions that delta-te (and any 2026 mRNA-design / virtual-cell project) needs to track.

**(i) Compositional generalisation.** None of the existing cell FMs has been shown to generalise compositionally — i.e. given training on perturbations {A}, {B}, and {C}, predict perturbations {A, B}, {A, C}, {A, B, C}. Combinatorial space scales 2^*k* − 1 [Cui 2025]; *in silico* screening is the only way to cover it; current FMs cover at most pairwise interactions with poor accuracy [Roohani 2023 GEARS; Littman 2025 ablations].

**(ii) Perturbation OOD.** Held-out perturbations to **non-essential** genes are predicted *much* worse than perturbations to essential genes [Littman 2025: 10.9% / 8.5% cosine gain vs. 123.6% / 213.9% on essentials]. The reason is partly biological (weaker effects, more cell-line-specific responses), partly data-driven (no non-essential genes in Perturb-seq priors), and partly architectural (FMs have not seen these perturbations during pretrain). Strategies: (a) **better cross-system priors** — Littman 2025's "shallow screens across many systems > deep profiling of one" finding; (b) **mechanistic priors** — GRN structure injected as auxiliary input; (c) **active-learning experimental loops** — Bunne 2023's lab-in-the-loop framing.

**(iii) Multi-modal alignment.** No 2025 FM convincingly demonstrates good cross-modal alignment beyond scRNA + ATAC pairs from 10x Multiome. Proteomics, metabolomics, spatial — the harder modalities — are essentially absent from current FM pretraining corpora. The contrastive-loss + paired-omic-cell strategy [Cui 2025] is correct in principle but data-limited in practice. Five obstacles: sparse paired-modality data, different vocabularies, different sparsities/likelihoods, modality-alignment loss design, and modality-consistent perturbation counterfactuals (see §8.4 above).

**(iv) The human-annotation paradox.** Wang 2025 shows that scIB metric design *rewards* embeddings that align to the most granular human annotation level (Islander scIB Total 0.757 by collapsing intra-cell-type structure). FMs that optimise for downstream metric performance therefore have a structural incentive to *overfit human annotations* and lose the very within-cell-type biology they were claimed to capture. This is a deep problem: human annotations are the supervised signal we have, but they are also the bias surface. Multi-modal FMs that emit embeddings used for *generation* (scLDM) escape this trap partially because generation likelihood is annotation-independent — but classification-only FMs (Geneformer, scBERT) are caught.

**(v) Causal vs. correlational pretrain.** All current cell FMs pretrain on observational scRNA atlases. The patterns they learn are correlational. Perturbation FMs ([Roohani 2023 GEARS], [Cui 2025] perturbation extension) try to inject causality through perturbation supervision, but the supervision is itself limited to the ≈10K perturbations in published Perturb-seq screens. The deeper question — *can a cell FM learn causal mechanism from observational atlases alone?* — is open.

**(vi) Compute vs. data scaling.** scLDM scales 20M → 70M → 270M and improvement is dataset-dependent and within standard error [Palla 2025]. PRESAGE shows that 40 open-source priors + 2 attention layers beat any of the trillion-parameter ambitions [Littman 2025]. The empirical scaling curve for cell FMs is not yet the smooth one observed in NLP, and there is no consensus on whether the bottleneck is data quality, modality coverage, evaluation metric design (see Wang 2025 in §06), or architecture.

**(vii) Uncertainty quantification.** [Bunne 2023] calls for AIVC predictions accompanied by estimates of model uncertainty. Bayesian formulation routes: implicit inference; deep kernels [Ober 2021]; explicit posterior over model parameters [Karaletsos & Bui 2020; Kapoor 2022]. Practical alternatives: model ensembles [Lakshminarayanan 2017]; conformal predictions [Angelopoulos & Bates 2021]. Position paper: [Papamarkou 2024, *Bayesian Deep Learning is Needed in the Age of Large-Scale AI*, ICML]. Almost no current cell FM ships calibrated uncertainty.

**(viii) Evaluation alignment.** [Bunne 2023]'s grand challenge — *self-consistency across scales/contexts/modalities* — is the under-served axis: "Models should propagate function across physical scales — interactions between molecules should have consistent effects when measuring binding affinity, gene expression, cell–cell communication or tissue organization." Current benchmarks (scIB, scGraph, OpenProblems, DREAM) are mostly *intra*-modality. Cross-scale evaluation does not yet have a standard suite.

---

## Cross-references

- **§04 (Integration methods and compositional stats)** — cell foundation models are the present-day instantiation of the "integration via shared representation" lineage that runs from scVI through Seurat-WNN, MOFA, scArches, and into the current FM crop. The compositional-data caveats from §04 ([Quinn 2017]) apply unchanged to FM embeddings ingesting raw counts.
- **§06 (Cell embeddings and evaluation metrics)** — the scIB / scGraph / W2 / MMD² / FD evaluation stack from §06 is what should be applied to any cell FM before claiming it generalises. The Wang 2025 critique is especially load-bearing: claims of "FM outperforms baseline" on scIB alone are not credible.
- **§09 (delta-te application)** — the practical take-aways for the delta-te project:
  1. Treat cell-state embeddings as a **conditioning input**, not the primary signal.
  2. Use **multi-source priors** (Littman 2025) rather than a single FM.
  3. Evaluate on **both scIB and scGraph** + perturbation-recovery metrics.
  4. Where generation is needed, follow scLDM's design pattern (transformer-VAE + latent diffusion + classifier-free guidance + NB decoder).
  5. Plan for cross-modal alignment as a v2/v3 milestone — it is not solved in 2025.
- **§10 (Virtual cell)** — Bunne 2023's AIVC programme is the long-horizon vision: foundation models are the cellular-scale Universal Representation, fed into Decoder VIs (UR → human-understandable output) and Manipulator VIs (UR → another UR, e.g. perturbed state). Open challenges from Bunne 2023's Box 1 — capability definition, self-consistency across scales/contexts/modalities, interpretability vs. utility, collaborative cell modelling, ethical/responsible use, value of different data types — are the navigational beacons for §10.
