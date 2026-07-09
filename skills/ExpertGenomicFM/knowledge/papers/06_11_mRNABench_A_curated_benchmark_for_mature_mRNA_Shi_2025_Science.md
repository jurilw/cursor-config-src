bioRxiv preprint doi: https://doi.org/10.1101/2025.07.05.662870; this version posted July 8, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY 4.0 International license. 

# **MRNABENCH: A curated benchmark for mature mRNA property and function prediction** 

**Ruian (Ian) Shi** _[†][,]_[1] _[,]_[2] _[,]_[3] **, Taykhoom Dalal** _[†][,]_[3] **, Philip Fradkin** _[†][,]_[1] _[,]_[2] **, Divya Koyyalagunta**[3] , **Simran Chhabria**[3] , **Andrew Jung**[4] , **Cyrus Tam**[3] , **Defne Ceyhan**[3] , **Jessica Lin**[3] , **Kaitlin U. Laverty**[2] _[,]_[3] , **Ilyes Baali**[3] , **Bo Wang**[1] _[,]_[2] _[,]_[5] , **Quaid Morris**[3] 

1 Department of Computer Science, University of Toronto, 2 Vector Institute, 

3 Computational and Systems Biology Program, Sloan Kettering Institute, 

4 Department of Electrical and Computer Engineering, University of Toronto, 

5 Peter Munk Cardiac Center, University Health Network 

## **Abstract** 

Messenger RNA (mRNA) is central in gene expression, and its half-life, localization, and translation efficiency drive phenotypic diversity in eukaryotic cells. While supervised learning has widely been used to study the mRNA regulatory code, self-supervised foundation models support a wider range of transfer learning tasks. However, the dearth and homogeneity of standardized benchmarks limit efforts to pinpoint the strengths of various models. Here, we present MRNABENCH, a comprehensive benchmarking suite for mature mRNA biology that evaluates the representational quality of mature mRNA embeddings from self-supervised nucleotide foundation models. We curate ten datasets and 59 prediction tasks that broadly capture salient properties of mature mRNA, and assess the performance of 18 families of nucleotide foundation models for a total of 135K experiments. Using these experiments, we study parameter scaling, compositional generalization from learned biological features, and correlations between sequence compressibility and performance. We identify synergies between two self-supervised learning objectives, and pre-train a new Mamba-based model that achieves state-of-theart performance using 700x fewer parameters. MRNABENCH can be found at: `https://github.com/morrislab/mRNABench` . 

## **1 Introduction** 

Nucleotide foundation models show promise as general-purpose embedding models for RNA transcripts, offering rich representations useful for diverse RNA function prediction tasks. Despite an abundance of foundation models, and corresponding benchmarks for DNA [1, 2, 3, 4] and non-coding RNA (ncRNA) [5, 6], the modelling of messenger RNA remains underexplored. 

Mature messenger RNA (mRNA) is created by splicing which selectively retains exonic regions from a pre-mRNA creating an mRNA splice isoform. Alternative splicing is a combinatorial process that, from a single genomic locus, can generate multiple splice isoforms depending on exon choice, each with distinct properties and functions (Figure 1). Up to 90% of human genes 

> †Equal contribution. Correspondence to: `morrisq@mskcc.org` 

**==> picture [129 x 105] intentionally omitted <==**

Figure 1: Genes are transcribed from DNA into pre-mRNA, which, through alternative splicing, can generate distinct mRNA isoforms, each with unique functional properties. 

Preprint. 

bioRxiv preprint doi: https://doi.org/10.1101/2025.07.05.662870; this version posted July 8, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY 4.0 International license. 

are alternatively spliced [7] leading to substantial diversity of gene function among cells. Splicing dysregulation is implicated in cancer [8] and other diseases [9]. More broadly, mRNA-based therapeutics such as mRNA vaccines [10] are a rapidly growing area of drug development. Capturing complex aspects of mRNA biology through representation learning could accelerate scientific and therapeutic discovery, but meaningful progress requires benchmarking that reflects the unique features and functions of mRNA. 

Current DNA and ncRNA benchmarks are not well-suited for mRNA biology. The regulatory language encoded in mRNAs is distinct from that of DNA and ncRNA, so performance on DNA and ncRNA-centric benchmarks may not translate to mRNA-based tasks. Salient mRNA functions are also distinct from those evaluated in ncRNA benchmarks, necessitating a novel collection of tasks that assess the representational ability of self-supervised mRNA foundational models. 

To address this gap, we introduce MRNABENCH, a benchmarking suite designed to capture multiple facets of mRNA function and regulation. MRNABENCH consists of ten distinct benchmarking datasets with 59 prediction tasks, and two of these datasets – mRNA subcellular localization and eCLIP binding – are newly curated. These tasks capture the most salient aspects of mRNA biology, including transcript stability, translational efficiency, localization, and post-transcriptional regulation. On these tasks, we use linear probing to evaluate 45 self-supervised nucleotide foundation models, covering almost all publicly available models, and report insights in several key areas: 

**Architectural Design:** We assess the impact of model size in nucleotide foundation models, and explore the suitability of contrastive learning and masked language modelling objectives for mRNA prediction tasks with differing contextual dependencies. Based on these findings, we add an MLM head to the Orthrus foundation model and optimally combine these objectives, achieving state-of-theart (SOTA) performance using 700x less parameters than the best model. 

**Sequence Compressibility:** We analyze the sequence content of mRNA and other genomic regions from the perspective of compression, underscoring the differences in regulatory grammar between regions. We correlate overall performance stratified by pre-training data source with these findings. 

**Generalization:** As genomic benchmarking often suffers from homology-based data leakage, we use biologically-aware data-splitting strategies to assess model generalization, and report performance overestimation. Finally, we propose an approach for assessing compositional generalization in nucleotide foundation models. 

Overall, our contributions include: 

- MRNABENCH, a Python package which provides lightweight access to ten mRNA datasets with 59 function and property prediction tasks and code wrappers for 45 nucleotide foundation models. MRNABENCH provides integrated embedding and probing functionality, and is easily extensible to new datasets or models. 

- Linear probe benchmarking of the above models on our curated datasets. We perform 135K experiments to assess the current state-of-the-art in mRNA modelling and analyze these results in terms of architecture choice, sequence compression, and generalization. 

- Guided by the above experiments, we pre-train the Orthrus foundation model with an optimal mixing ratio of MLM and contrastive learning objectives to boost its original performance such that it out-competes SOTA models over 700x larger. 

## **2 Related Works** 

**Deep learning for mRNA property prediction:** Supervised deep learning methods have long been used to predict mRNA properties from sequence. Models have been developed for key prediction tasks such as mean ribosome loading [11, 12, 13], half-life [14, 15], subcellular localization [16, 17], expression [18], and RNA-protein interaction [19, 20], highlighting the diversity of relevant tasks in mRNA biology. Most commonly, these models use a CNN-based architecture that is trained on labelled experimental data [21, 22]. While these models offer good in-distribution prediction, they are prone to overfitting on technical noise or other dataset-specific signals. Supervised learning typically has low sample-efficiency compared to transfer-learning approaches in mRNA property prediction [23], motivating self-supervised foundation models. We provide a detailed breakdown of all models evaluated in our benchmark in Appendix A. 

2 

bioRxiv preprint doi: https://doi.org/10.1101/2025.07.05.662870; this version posted July 8, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY 4.0 International license. 

**Benchmarks for Biological Sequences:** Several large-scale benchmarks now exist for DNA-based tasks [1, 2, 3, 4], enabling comparisons across architectures, pre-training objectives, model sizes, etc. In contrast, few RNA-focused benchmarks have been introduced [5, 6], and they primarily evaluate RNA secondary structure and function prediction in non-coding RNAs (ncRNAs). Whereas ncRNA function often depends on secondary and tertiary structures [24], mRNAs are less structured [25] and are primarily regulated through linear sequence features [26, 27, 28]. As a result, benchmarks that emphasize structural accuracy or sequence design do not capture the core biological signals relevant to mRNA biology. Existing benchmarks also use short sequences (100s of nucleotides), whereas mRNAs often span several kilobases. This introduces a gap in evaluating model performance on longer-range dependencies and full-transcript representations. 

Existing benchmarks can also fail to account for data leakage due to homology between genomic sequences. This can artificially inflate generalization performance, and even common strategies such as chromosomal hold-out have shown susceptibility to homology-based leakage [29]. In MRNABENCH, we explicitly quantify the extent of performance overestimation due to homology and evaluate how different splitting strategies affect estimation of model generalization. 

## **3 Benchmarking Tasks** 

We curate ten datasets, including 59 subtasks, summarized in Table 1. To our knowledge, MRNABENCH is the first to incorporate eight of the datasets into a comprehensive benchmark. For each dataset, we use GenomeKit [30] to generate a six-track embedding containing splice and codon positions, which has been shown to be important for predicting mRNA properties [15, 23]. We further categorize our tasks into _Global_ versus _Local_ based on the genomic context where the label arises from (nucleotide level vs transcript level). We briefly describe each task below, and detail the data processing pipeline in Appendix B. MRNABENCH can be found at: `https://github.com/morrislab/mRNABench` . 

## **3.1 Global Tasks** 

**mRNA Half-Life (HL)** measures the time for half of the molecules of an mRNA transcript to degrade in the cell, and is a key determinant of transcript stability and gene expression. Longer-lived transcripts allow for more sustained protein production, whereas shorter-lived transcripts allow for rapid changes in gene expression in response to the cellular environment. We collect this data from [15], which aggregates 66 mRNA half-life experiments across human and mouse mRNA sequences. 

**Mean Ribosome Load (MRL)** represents the number of ribosomes actively translating an mRNA transcript, offering a proxy for its translational efficiency. Differential translation efficiency among transcripts enables post-transcriptional regulation, as two transcripts with identical expression levels can produce vastly different amounts of protein product. Our benchmark dataset is collected from a renal cell carcinoma cell line (RCC4/VHL) [31]. 

**Paired mRNA Half-Life and Mean Ribosome Load (MLR-HL-Pair)** consists of synthetic mRNA sequences with paired measurements of mean ribosome load (MRL) and cellular half-life. These measurements were obtained using PERSIST-seq [32], capturing sequence variation across the 5’ UTR, CDS, and 3’ UTR, and enables joint evaluation of two key mRNA properties. With only 203 samples, this task also serves as a valuable assessment of model performance in low-data settings. 

**GO Term Classification (GO):** Gene Ontology (GO) [33] provides a standardized vocabulary for describing gene and protein function across three main categories: molecular function, biological process, and cellular component. We formulate GO term prediction as a multilabel classification task, where each transcript may be associated with multiple functions. We restrict our task to a curated subset of commonly occurring terms within each ontology. Functional labels are assigned at the gene level, and the canonical isoform [34] for each gene is used as the sequence input. 

**mRNA Subcellular Localization (mRNA-Loc-LR, mRNA-Loc-SR):** The subcellular compartment to which an mRNA localizes plays a crucial role in when and where its encoded protein is synthesized [35]. We processed long-read **(LR)** , isoform-resolved RNA-sequencing data from [36] , which was the first large-scale study to use direct RNA-seq for transcript localization across three compartments: Cytoplasm, Chromatin, and Polysome (active translation). We also include a short-read **(SR)** sequencing-based dataset based on APEX-seq [37], which uses an engineered enzyme to tag nearby 

3 

bioRxiv preprint doi: https://doi.org/10.1101/2025.07.05.662870; this version posted July 8, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY 4.0 International license. 

RNAs at defined subcellular locations. This method enables mapping of RNA transcripts to eight cellular compartments. Together, these datasets offer complementary views on mRNA spatial organization. 

**Protein Localization (Prot Loc)** is the subcellular localization of a protein within a cell and is a critical determinant of its function, as subcellular compartments provide distinct biochemical environments and lead to diverse interaction networks [38]. As the site of protein synthesis is directed by mRNA localization, understanding protein localization also provides insight into the spatial regulation of mRNA translation and its role in shaping cellular function. Labels for this task were drawn for the protein products of 9,769 genes determined by the Human Protein Atlas [38] across the 12 most common compartments (see Appendix B for the full list). 

## **3.2 Local Tasks** 

**Massively Parallel Translation Assay - Mean Ribosome Load (MRL-MPRA)** is based on an MPRA from [11], in which synthetic 5’UTRs, either randomized or designed, were inserted upstream of reporter genes in human cells. The MRL was measured across multiple experimental conditions including different RNA chemistries, varying choices of UTRs, and using different reporter genes. Each subtask is framed as a regression predicting the measured mean ribosome load from sequence. 

**eCLIP Binding (eCLIP):** The eCLIP protocol [39] detects the binding positions of RNA binding proteins (RBPs). RBPs regulate mRNA processing and function co- and post-transcriptionally, through alternative splicing [40], polyadenylation [41], nuclear export [42], stability [43], among others. We process an eCLIP dataset using tracks collected from ENCODE [44] covering 168 RBPs across two cell lines. From this dataset we identify the top 20 RBPs per cell line by number of events and simplify the task for linear probing by defining a binary classification task of whether each RBP binds to a given transcript. 

**Variant Effect Prediction (VEP)** evaluates detection of pathogenic single-nucleotide variants (SNVs) within mature mRNA transcripts. We use a filtered subset of the TraitGym dataset [45] restricted to UTRs variants and retrieve the sequence of each sample using the APPRIS principal transcript [34]. Due the restriction of sequence input to the mature mRNA region, the inherent predictability of SNP pathogenicity may be reduced. In the future, we aim to address this through additional filtering. 

Table 1: Datasets included in MRNABENCH, grouped by task context. For benchmarking tasks with multiple subtasks, we report the range of dataset properties. For a complete breakdown see Appendix B. 

|.|**Context**<br>**Benchmark**<br>**Task Type**<br>**# Unique**<br>**Subtasks**<br>**# Unique**<br>**Sequences**<br>**Mean**<br>**Length**<br>**Max**<br>**Length**<br>**Citation**|
|---|---|
||Local<br>MRL-MPRA<br>Regression<br>6<br>710798<br>856<br>905<br>[11]<br>VEP<br>Classifcation<br>2<br>4264<br>3659<br>28227<br>[45]<br>eCLIP<br>Binary<br>40<br>21559<br>3370<br>205012<br>[44]|
||Global<br>HL<br>Regression<br>2<br>26662<br>3549<br>12288<br>[15]<br>MRL<br>Regression<br>1<br>10,062<br>2620<br>12275<br>[31]<br>MRL-HL-Pair<br>Regression<br>2<br>203<br>991<br>1585<br>[32]<br>GO<br>Multilabel<br>3<br>11145<br>3522<br>12258<br>[33]<br>Prot-Loc<br>Multilabel<br>1<br>9767<br>3592<br>12275<br>[38]<br>RNA-Loc-SR<br>Multilabel<br>1<br>3335<br>4939<br>24319<br>[37]<br>RNA-Loc-LR<br>Multilabel<br>1<br>10043<br>2290<br>13459<br>[36]|



## **4 Methods** 

## **4.1 Self-Supervised Learning Objectives** 

Nucleotide foundation models aim to learn useful representations of biology using self-supervised learning (SSL) on unlabelled sequence data. In this work, we focus on two common objectives: masked language modeling (MLM) and contrastive learning (CL), and later explore their combination during foundation model pre-training. 

**Masked language modeling** is an SSL objective in which a model is trained to reconstruct maskedout tokens based on the surrounding sequence context. Given an input sequence _x_ and a set of masked positions _M_ , the MLM loss is defined as: _L_ MLM = _−_[�] _t∈M_[log] _[ p]_[(] _[x][t][|][ x][\M]_[)][.] 

**Contrastive learning** learns global representations by bringing similar sequences (e.g., augmented views) closer in embedding space while pushing dissimilar ones apart. In this work we use the 

4 

bioRxiv preprint doi: https://doi.org/10.1101/2025.07.05.662870; this version posted July 8, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY 4.0 International license. 

Orthrus contrastive objective [23], which applies Decoupled Contrastive Learning (DCL) [46] using splice and orthogy augmentations. Given two views of the same sample _zi_[1][and] _[ z] i_[2][(positive pair),] unrelated samples _zk_ , and the temperature parameter _τ_ , the DCL objective is: 

**==> picture [320 x 30] intentionally omitted <==**

**Multi-task Objectives:** In Section 5.1, we explore combining MLM and CL using a simple multitask objective. While the field of multi-objective optimization has proposed numerous strategies for multi-task optimization, recent work shows that simple scalarization (i.e. using fixed linear weights) is often the most effective in practice [47]. For the Orthrus+MLM model later described in Section 5.1, we use the pre-training objective: _L_ = _αL_ MLM + (1 _− α_ ) _L_ CL. Here, _α_ is a weight that balances the relative contribution of each objective, chosen based on the magnitude of the loss values at convergence in single-objective training to balance the contribution of each loss function. 

## **4.2 Data Splitting Strategies** 

Random data splitting can overestimate model generalization due to data leakage from highly similar or homologous sequences [29]. For more rigorous assessment of generalization, MRNABENCH implements three biologically-informed data splitting strategies: 

**Chromosomal holdout** excludes sequences from train splits based on their chromosomal origin. While this remains a common strategy in genomics, it coarsely assumes functional independence between chromosomes. Recently, Rafi et al. [29] have shown that this can cause data leakage due to sequence redundancy and homology between chromosomes. 

**K-mer-based splitting** clusters sequences with similar short subsequence patterns (k-mers). We compute k-mer frequency vectors and cluster sequences using KMeans, assigning entire clusters to either split. This reduces leakage of low-level sequence motifs important for tasks like RNA-binding prediction, where much of the prediction performance is driven by the presence of these k-mers. 

**Homology-based splitting** groups genes that share a common evolutionary origin. Using paralogous gene pairs retrieved from the NCBI gene table [48], we apply a 35% sequence similarity threshold to filter low-confidence relationships and build transitive gene groups such that any genes connected via paralogy are placed in the same data split. This is a stringent strategy to ensure that models are evaluated on truly unseen functional examples, though it can reduce training set diversity. 

Each method has trade-offs: chromosomal holdout is the most commonly-used but most prone to data leakage, k-mer splitting reduces motif leakage but may allow some sequence-level redundancy, and homology splitting provides the most stringent generalization test but can drastically reduce training diversity. For further evaluations, we use homology splitting where possible, and naive random splitting otherwise (MRL-MPRA, MRL-HL-PAIR, VEP). We evaluate the impact of each strategy in Section 5.3. 

## **4.3 Linear Probing** 

We use linear probing, i.e., training a linear classifier on frozen embeddings, to evaluate the representation quality of self-supervised genomic models. This strategy enables fair comparison across models ranging from millions to billions of parameters while remaining computationally tractable. Fine-tuning is sensitive to hyperparameters and model-specific, whereas linear probing offers a controlled and reproducible evaluation framework. We compute transcript-level embeddings by averaging over per-nucleotide embeddings. For models with insufficient context length, input sequences were chunked. Our experimental setup is further detailed in Appendix C. 

## **5 Results** 

We evaluate all foundation models and two baselines on all tasks using linear probing and report the mean of results across ten random data splits in Table 2. We further train an _ab-initio_ supervised CNN baseline. Prediction sub-tasks were mean-aggregated by their source dataset, and we use the 

5 

bioRxiv preprint doi: https://doi.org/10.1101/2025.07.05.662870; this version posted July 8, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY 4.0 International license. 

best performing model from each family. In further analysis, we report a model-specific overall performance by first applying a Z-score transform to all model performances within each dataset, and then taking the mean across datasets. The Fisher transform was applied to Pearson correlations prior to Z-scoring. Full results for all models and description of baselines, chosen data split, and standard errors are reported in Appendix A and D. 

Table 2: Linear probe results. Mean of metric over ten random seeds reported. Best model per model family reported, see Appendix D for selected models. Best model for each dataset is highlighted and best foundation model is **underlined** . Models not significantly worse under Wilcoxon signed-rank test at p=0.05 are **bolded** . 

|Metric|Local|Global (RNA)|Global (Protein)|
|---|---|---|---|
||**VEP**<br>**MRL**<br>**MPRA**<br>**eCLIP**<br>AUPRC<br>(%)<br>R<br>AUPRC<br>(%)|**mRNA**<br>**Loc-LR**<br>**mRNA**<br>**Loc-SR**<br>**HL**<br>**MRL**<br>**MRL-**<br>**HL-Pair**<br>AUPRC<br>(%)<br>AUPRC<br>(%)<br>R<br>R<br>R|**Prot**<br>**Loc**<br>**GO**<br>AUPRC<br>(%)<br>AUPRC<br>(%)|
|Naive Baseline<br>Naive Mamba<br>Supervised CNN|19.5<br>0.64<br>43.4<br>10.2<br>0.50<br>26.5<br>33.2<br>0.77<br>42.0|62.2<br>60.1<br>0.20<br>0.14<br>0.51<br>70.4<br>63.1<br>0.57<br>0.19<br>0.44<br>73.7<br>64.5<br>0.65<br>0.45<br>0.41|21.5<br>23.4<br>29.4<br>26.6<br>17.0<br>15.5|
|3UTRBERT<br>AIDO.RNA<br>DNABERT-S<br>DNABERT2<br>ERNIE-RNA<br>Evo1<br>Evo2<br>Helix-mRNA<br>HyenaDNA<br>NT<br>Orthrus<br>RNA-FM<br>RNA-MSM<br>RNABERT<br>RNAErnie<br>RiNALMo<br>SpliceBERT<br>UTR-LM|**31.2**<br>0.60<br>31.1<br>**30.4**<br>0.65<br>41.1<br>**30.6**<br>0.52<br>37.4<br>26.4<br>0.57<br>37.1<br>28.9<br>0.58<br>37.3<br>12.0<br>0.28<br>26.7<br>**32.1**<br>0.70<br>**47.3**<br>7.6<br>0.44<br>29.1<br>23.2<br>0.49<br>37.4<br>**31.8**<br>0.60<br>40.5<br>27.0<br>0.63<br>43.6<br>25.7<br>0.49<br>35.0<br>16.5<br>0.36<br>28.1<br>19.2<br>0.24<br>19.2<br>17.3<br>0.33<br>29.0<br>**31.6**<br>**0.74**<br>39.2<br>28.2<br>0.53<br>37.7<br>21.3<br>0.54<br>33.7|70.1<br>63.3<br>0.41<br>0.19<br>0.50<br>77.0<br>73.8<br>0.57<br>0.38<br>0.51<br>75.3<br>68.4<br>0.47<br>0.29<br>0.39<br>76.2<br>67.4<br>0.48<br>0.29<br>0.53<br>75.3<br>69.1<br>0.52<br>0.33<br>0.50<br>70.5<br>63.3<br>0.33<br>0.19<br>0.38<br>**79.5**<br>76.7<br>0.66<br>**0.45**<br>**0.51**<br>73.9<br>61.2<br>0.40<br>0.24<br>0.26<br>76.0<br>67.2<br>0.45<br>0.28<br>**0.60**<br>76.6<br>72.2<br>0.57<br>0.34<br>**0.57**|27.0<br>27.5|
||||38.0<br>42.3|
||||31.1<br>31.8<br>32.5<br>32.6<br>33.8<br>34.1<br>29.1<br>27.6|
||||**40.8**<br>**46.7**|
||||29.3<br>25.7<br>31.8<br>31.0<br>32.0<br>36.0|
|||**79.8**<br>**77.9**<br>**0.67**<br>0.43<br>0.51<br>74.3<br>67.0<br>0.47<br>0.29<br>0.49<br>72.6<br>63.7<br>0.34<br>0.16<br>0.47<br>68.3<br>57.5<br>0.21<br>0.06<br>0.32<br>72.7<br>63.7<br>0.33<br>0.14<br>**0.55**<br>**79.5**<br>69.0<br>0.53<br>0.42<br>0.47<br>76.1<br>72.6<br>0.53<br>0.34<br>**0.51**<br>74.4<br>65.8<br>0.44<br>0.25<br>0.38|39.3<br>42.9|
||||32.2<br>32.2<br>29.6<br>27.5<br>28.0<br>23.8<br>29.8<br>27.8<br>32.7<br>34.7<br>36.0<br>38.2<br>32.0<br>31.3|



We observe that Evo2 performs the best overall, while Orthrus outperforms Evo2 on global mRNA tasks and RiNALMo performs well on the MRL-MPRA task. In Figure 2, we visualize mean Z-scored metric as a function of model parameters, and observe a slight correlation between model size and overall performance, although further stratification reveals that other factors such as pre-training data source also contribute significantly to performance. We find that Orthrus and Evo2 models lie on the Pareto front of parameter efficiency, and further analyze Orthrus performance in Section 5.1. 

In contrast to results from the DNA foundation modelling space [4, 45], we find that the latest generation of RNA foundation models generally do outperform simpler baseline and _ab-initio_ supervised methods on most tasks. While DNA language models must contend with learning from intergenic regions with low signal-to-noise ratios, the process of alternative splicing partially alleviates this issue, and consequently makes mRNA biology a better fit for language based approaches. However, we note that the regulatory language of mRNA still differs significantly from genomic DNA, and further explore this in Section 5.2. 

**==> picture [398 x 143] intentionally omitted <==**

**----- Start of picture text -----**<br>
1.5 Orthrus+MLM evo2-1b-base evo2-7b-baseevo2-7b 1.5 evo2-7b-baseevo2-7b Current SOTA Orthrus+MLM<br>orthrus-large-6 evo2-1b-base<br>1.0 orthrus-base-4 aido-rna-650m-cdsaido-rna-1b600m-cds 1.0 aido-rna-1b600m-cdsaido-rna-650m-cds orthrus-large-6<br>0.5 splicebert-v-1024ntsplicebert-h-510nt ernierna nt-v2-250maido-rna-650mrinalmont-2.5b-multi-speciesnt-v2-500maido-rna-1b600m 0.5 aido-rna-1b600mnt-2.5b-multi-speciesaido-rna-650mrinalmo nt-v2-250msplicebert-v-1024nternierna splicebert-h-510ntorthrus-base-4<br>0.00.51.0 hyenadna-t-16kutrlm-te-elhyenadna-m-160khyenadna-m-450kutrlm-mrlhyenadna-s-32ksplicebert-v-510nthelix-mrnant-v2-50mutrbert-4mernt-v2-100mernierna-ssrnaernierna-fmrnamsmutrbert-3merutrbert-5merutrbert-6merdnabert2dnabert-smrna-fmnt-500m-human-refnt-500m-1000gevo-1.5-8k-basent-2.5b-1000gevo-1-131k-baseevo-1-8k-base 0.00.51.0 nt-2.5b-1000gevo-1-131k-baseevo-1-8k-basent-500m-human-refevo-1.5-8k-basent-500m-1000gnt-v2-500mmrna-fmutrbert-6merdnabert2dnabert-srnamsm rna-fmrnaernient-v2-100mernierna-ssutrbert-5merutrbert-4merutrbert-3mernt-v2-50msplicebert-v-510nthelix-mrnahyenadna-m-160khyenadna-m-450khyenadna-s-32kutrlm-mrlhyenadna-t-16kutrlm-te-el<br>Pre-training source<br>1.5 rnabert mRNAncRNA GenomeProkaryotic 1.5 Pareto front rnabert<br>10 [6] 10 [7] 10 [8] 10 [9] 10 [10] 1 10 100 1000 10000<br>Parameter count × Parameter Reduction vs Largest Model<br>Mean Z-score across datasets Mean Z-score across datasets<br>**----- End of picture text -----**<br>


Figure 2: **Left:** Linear probing performance for all model variants, with the mean of z-scored metric across datasets shown on y-axis. Data point colour shows pre-training data source. **Right:** Pareto fronts showing trade-off between performance and model size. Shaded models are Pareto dominated. 

6 

bioRxiv preprint doi: https://doi.org/10.1101/2025.07.05.662870; this version posted July 8, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY 4.0 International license. 

## **5.1 Joint pre-training objectives improve mRNA foundation models** 

The competitive performance of the 10M parameter Orthrus model relative to the 7B parameter Evo2 model suggests that the choice of objective function, rather than pure scale, plays a significant role in downstream performance. However, we observe that Orthrus only out-competes on global tasks, consistent with findings from the computer vision domain that contrastive pretraining objectives yield worse performance on finer-resolution tasks [49, 50]. In Figure 3 (left), we quantify each model’s global task performance bias by computing the difference in mean Z-score when grouping by task locality. We see 

**==> picture [199 x 102] intentionally omitted <==**

**----- Start of picture text -----**<br>
Orthrus<br>SpliceBERTEvo2 0.5<br>RNA-FM<br>AIDO.RNA 0.0<br>RNA-MSM<br>RNAErnie<br>RNABERT 0.5<br>UTR-LM<br>ERNIE-RNA<br>RiNALMo 1.0<br>3UTRBERT<br>L G 1.5 Global TasksLocal Tasks<br>1 0 1 2.0 Weighted Average<br>(Global - Local) 0.0 0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9 1.0<br>Mean Z-score Contrastive Learning Weighting<br>Z-Scored Mean Validation Metric<br>**----- End of picture text -----**<br>


Figure 3: **Left:** Global task performance bias. **Right:** Performance of joint MLM-CL model as a function of contrastive objective weight. 

that Orthrus over-performs on global tasks, reinforcing this known property of contrastive learning. 

To address this weakness in capturing local signal, we pre-train an mRNA foundation model that combines the Orthrus contrastive objective with an MLM loss. We investigate the optimal ratio between these two objectives through scalarization [47]. To isolate the effect of training objective, we use the same pre-training dataset and Mamba backbone from Orthrus to train models with varying weightings of MLM and CL objectives. Further experimental details are described in Appendix E. 

Using the joint pre-training objective in Section 4.1, we trained models with CL and MLM ratios ranging from zero (MLM-only) to one (CL-only). As seen in Figure 3 (right), CL-only models perform well on global tasks, but poorly on local tasks. Adding even a small amount of CL signal to the MLM-only model significantly improved global task performance. At low CL weights, the model’s performance on local tasks was also unchanged, indicating that CL signal can be added to boost performance on global tasks without a corresponding drop in local task performance. Overall, we find that combining MLM and CL provides better task coverage than either alone. 

Using validation scores, we select the best-performing joint model, denoted **Orthrus+MLM** , and find that it beats or matches the state-of-the-art foundation model in six of ten datasets (Table 3). Orthrus+MLM also Pareto-dominates all models larger than 10M parameters (Figure 2). Surprisingly, while the addition of the MLM head boosts overall performance significantly, the gains are concentrated in global tasks, contrary to expectations, warranting further methodological exploration. 

Table 3: Orthrus+MLM Results. Metrics reported identically to Table 2. 

|||**MRL**||**mRNA**|**mRNA**|||**MRL-**|**Prot**||
|---|---|---|---|---|---|---|---|---|---|---|
||**VEP**|**MPRA**|**eCLIP**|**Loc-LR**|**Loc-SR**|**HL**|**MRL**|**HL-Pair**|**Loc**|**GO**|
|Current SOTA|**32.1**|**0.74**|**47.7**|79.8|77.9|0.67|**0.45**|**0.60**|**40.8**|**46.5**|
|Orthrus+MLM|**32.3**|0.64|46.5|**81.2**|**78.9**|**0.70**|**0.46**|**0.63**|39.6|43.5|



## **5.2 Sequence compressibility predicts model performance across genomic regions** 

Although nucleotide foundation models share the same input vocabulary, the sequence content and regulatory code of the genomic regions they represent differ substantially. Consequently, we expect poor performance when applying models trained on one region (e.g., the genome) to tasks in another (e.g., mRNA), a hypothesis supported when overall model performances are stratified by pre-training dataset source (Figure 4). 

In this section, we aim to quantify this distributional difference among genomic regions through their compressibility. We apply a Huffman code compressor to genomic sequences, and are able to approximate the entropy of the underlying data distribution by measuring the compressed code-length [51]. In this approach, sequences with higher frequencies of occurrence are assigned shorter code lengths, thus requiring fewer bits of information for representation. Prior work has shown that DNA and RNA are far 

**==> picture [118 x 118] intentionally omitted <==**

**----- Start of picture text -----**<br>
**<br>2 *<br>1<br>0<br>1<br>Genome ncRNA mRNA 5'UTR 3'UTR<br>only only only only<br>Pre-training Source<br>Mean Z-score across datasets<br>**----- End of picture text -----**<br>


Figure 4: Performance stratified by pre-training data source. Significance tested using Welch’s t-test. 

7 

bioRxiv preprint doi: https://doi.org/10.1101/2025.07.05.662870; this version posted July 8, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY 4.0 International license. 

less compressible than natural-language where higher compression ratios indicate stronger statistical regularities and underlying sequence structure [52, 53]. 

We constructed distinct Huffman encoding schemes for various genomic regions: coding sequences (CDS), 5’ untranslated regions (UTRs), 3’ UTRs, non-coding RNA (ncRNA), intronic sequences, and intergenic DNA. 5’ UTR sequences produced the lowest compression ratio (0.951) followed by CDS (0.953), consistent with the additional structure imposed by codon usage and tightly regulated translation initiation sequences 8 [54, 55]. We then evaluated the efficacy of each regionspecific grammar in compressing data derived from the other genomic regions. A grammar obtained from CDS compressed 3’ UTR and intergenic sequences about 10% and 14% less efficiently, indicating a significant distribution shift (Figure 5, EquaLoss of Compression Efficiency due to tion 2). In contrast, grammars originating from 3’ UTR, Sequence Distribution Shift intergenic, intronic, and ncRNA regions compressed each Intergenic 0% 2% 1% 1% 7% 15% other with only marginal loss in efficiency, suggesting simncRNA 1% 0% 0% 0% 3% 7% ilar sequence composition among these regions.analysis is described in Appendix F. Further Intron 1% 1% 0% -0% 6% 11% 

**==> picture [144 x 108] intentionally omitted <==**

**----- Start of picture text -----**<br>
Loss of Compression Efficiency due to<br>Sequence Distribution Shift<br>Intergenic 0% 2% 1% 1% 7% 15%<br>ncRNA 1% 0% 0% 0% 3% 7%<br>Intron 1% 1% 0% -0% 6% 11%<br>3' UTR 1% 1% 0% 0% 5% 10%<br>CDS 14% 7% 9% 10% 0% 7%<br>5' UTR 9% 4% 4% 6% 5% 0%<br>Intergenic ncRNA Intron 3' UTR CDS 5' UTR<br>Compressed Sequence<br>Fit On<br>Code<br>Compression<br>**----- End of picture text -----**<br>


These observed compression generalization gaps highlight CDS 14% 7% 9% 10% 0% the heterogeneity in sequence composition across differ-ent genomic regions. This analyses provides an empirical 5' UTR 9% 4% 4% 6% 5% basis for understanding the generalization challenges obIntergenic ncRNA Intron 3' UTR CDS Compressed Sequence served when models pre-trained on non-coding sequences are applied to mRNA specific tasks. Despite being comFigure 5: ponents of mRNA, 3’ UTRs, exhibit a composition resemcompression source. bling intergenic sequences rather than CDS and 5’ UTR increase in compression ratio. regions. This distinction likely contributes to the observed model performance discrepancies. 

Figure 5: Cross-compression test scores by compression source. Numbers show percent increase in compression ratio. 

## **5.3 Biologically-aware data splitting offers stronger estimates of generalization** 

A major limitation in the evaluation of nucleotide foundation models lies in the overuse of naive random data splitting strategies, which tend to overestimate model generalization. This inflation arises because structurally or functionally related sequences often co-occur across data splits, inadvertently simplifying the predictive task. Given that functional outputs are frequently conserved among homologous or contextually similar sequences, models can achieve high performance by leveraging local sequence redundancy rather than by capturing broadly generalizable or mechanistically grounded features [29]. 

**==> picture [159 x 62] intentionally omitted <==**

**----- Start of picture text -----**<br>
% decrease in test metric vs default splitting<br>-11% -1% -1% 2% -20% 0% -6%<br>-18% -4% -3% -5% -14% -32% -6% -7%<br>-9% -0% -2% -3% -8% -12% -25%<br>Chrom.<br>K-mer<br>Homo.<br>eCLIP MRLMPRA mRNA-Loc-LR mRNA-Loc-SR HL MRL Prot Loc GO<br>**----- End of picture text -----**<br>


Figure 6: Average percent decrease in test metric across all models and sub-tasks compared to naive random splitting. 

To evaluate the effect of data splitting strategy, we applied three biologically-informed splitting strategies across all MRNABENCH tasks and compared performance to random splitting. Interestingly, no single method consistently led to reduced performance across tasks. In some cases, trends aligned with biological expectations. For example, eCLIP binding performance dropped more under k-mer splitting than homology splitting, which is in line with our expectation (RBP motifs are typically between 4 - 7 nucleotides long), while GO term prediction and protein localization were more affected by homology splitting, consistent with the fact that homologous genes tend to share similar functions. Notably, these are also the tasks where our supervised baselines performed the worst, suggesting that such models are particularly sensitive to homology leakage and may rely heavily on memorized gene-level features. RNA-localization was less affected in general by all 3 splitting strategies. 

## **5.4 Nucleotide foundation models perform poorly at compositional generalization** 

Beyond mitigating data leakage through biologically-informed splits, a deeper measure of generalization involves _systematicity_ , the capacity of models to infer functional outcomes in novel combinations of familiar sequence elements. This property is central to compositional generalization, a principle widely studied in language [56] and vision [57] domains, where models are expected to generalize beyond the training distribution by recombining learned components into novel, structurally coherent configurations. 

8 

bioRxiv preprint doi: https://doi.org/10.1101/2025.07.05.662870; this version posted July 8, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY 4.0 International license. 

We extend this concept into the space of genomics, and designed a compositional generalization task to assess whether nucleotide foundation models can infer the combined effect of regulatory elements from their individual behaviours. Specifically, we focused on mean ribosome load (MRL), a proxy for translational efficiency, using a controlled subset of the MRL-MPRA dataset. Prior biological knowledge [11] indicates that upstream start codons (uAUGs) suppress MRL, while strong Kozak sequences enhance it. As shown in Figure 7 (top), we trained models on three non-overlapping subsets: (1) sequences with a strong Kozak sequence and no uAUG (positive control), (2) weak Kozak sequence and no uAUG, and (3) strong Kozak sequence with uAUG. The test set comprised sequences with a weak Kozak sequence and an uAUG, a condition never seen during training. 

**==> picture [150 x 69] intentionally omitted <==**

**----- Start of picture text -----**<br>
0.8<br>Original<br>0.6 Compositional<br>0.4<br>0.2<br>rinalmoevo2aidonaiveorthrus utrbertnterniernadnabert2splicebertutrlmdnaberthyenadnarnahelixrnamsmrnaernieevornabert<br>R<br>**----- End of picture text -----**<br>


Our results show that models generally perform poorly at this task: linear probes on embeddings from models trained under this setup exhibit a significant drop in Pearson correlation with MRL compared to the same models trained using a naive random data split (Figure 7, bottom; full results in Appendix G). This suggests that current models do not capture the underlying structure of regulatory features interaction, pointing to a need for different inductive biases that are better aligned with the patterns present in biological sequences. 

Figure 7: **Top:** Experimental setup. We task models with predicting MRL in sequences with upstream start codons (uAUG) and weak Kozak sequences. We expose models to either condition, but not both at once, assessing compositional generalization. **Bottom:** Performance decrease resulting from compositional split compared to original naive random split. 

While compositional generalization is a well-established conexpose models to either condition, but cept in language and vision, applying it to biology is more not both at once, assessing compositional challenging. Biological motifs often co-occur and are not generalization. **Bottom:** Performance deindependent, making it harder to design clean, orthogonal crease resulting from compositional split feature splits. Still, the failure of current models in this concompared to original naive random split. trolled setting suggests that current models are not capturing the modularity of biological regulation, limiting their utility for tasks like rational sequence design where combinatorial reasoning is essential. 

## **6 Conclusion** 

We present MRNABENCH, the first benchmarking suite focused on probing mature mRNA function and regulation. Spanning ten distinct datasets, 59 prediction tasks, and 135K experiments, it enables standardized evaluation across 45 nucleotide foundation models, leading to three key findings: 

1. Larger models (e.g., Evo2) perform well, but Orthrus+MLM, a compact model with a biologically-informed joint objective, **matches or exceeds** their performance using over **700x fewer parameters** . This emphasizes the importance of design in addition to scaling. 

2. Models trained on mRNA sequences consistently outperform those trained on DNA or ncRNA, highlighting the distributional differences between genomic regions. This is supported by compression-based analyses quantifying differences in sequence structure. 

3. Naive evaluations (e.g., random splits) **overestimate generalization** and offer limited insight into what the model has learned. Using biologically-aware splits and compositional probes, we show that current models fail to capture the modular structure of mRNA regulation. 

Together, these results suggest a need to move beyond solely scaling, incorporating biological priors, and designing evaluations that probe for mechanistic - rather than correlative - understanding. We do not anticipate the findings of this research to lead to negative externalities or misuse. 

**Limitations and Future Work** Several limitations to our assessment exist. Due to computational limits, fine-tuning was not pursued, but may provide further insights in mRNA modelling. The assessment also omits models which performed poorly after extensive troubleshooting [58, 59], had no accessible implementations [60], or were late-breaking [61]. We envision future datasets on tasks such as 5’UTR structure [25, 62] or microRNA binding [63] prediction will also further the completeness of our tasks. Due to the extensibility of MRNABENCH, we envision we will be able to add these datasets in the near future. 

9 

bioRxiv preprint doi: https://doi.org/10.1101/2025.07.05.662870; this version posted July 8, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY 4.0 International license. 

## **Acknowledgements** 

We are grateful to the High Performance Computing group at Memorial Sloan Kettering Cancer Center for providing assistance, support and compute resources; this work would have been impossible without them. Resources used in preparing this research were also provided, in part, by the Province of Ontario, the Government of Canada, through the Canadian Institute for Advanced Research (CIFAR) and companies sponsoring the Vector Institute. 

This work is supported by an NIH Grant to Q.M. (R01 HG013328). This research was also funded in part through the NIH/NCI Cancer Center Support Grant P30 CA008748. 

R.S., P.F., and A.J. are supported by a Vector Institute Research Grant. P.F. is supported by a Natural Sciences and Engineering Research Council of Canada (NSERC) Canada Graduate Scholarship (Doctoral Program). T.D. is supported by a National Science Foundation Graduate Research Fellowship under Grant No. 2139291. D.K is supported by a National Science Foundation Graduate Research Fellowship under Grant No. 227260-01. B.W. is supported by NSERC (grants: RGPIN-2020-06189 and DGECR-2020-00294), the Peter Munk Cardiac Centre AI Fund at the University Health Network and the CIFAR AI Chair Program. 

We would like to acknowledge Stanley Z. Hua for preliminary exploration on eCLIP benchmarking. 

10 

bioRxiv preprint doi: https://doi.org/10.1101/2025.07.05.662870; this version posted July 8, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY 4.0 International license. 

## **References** 

- [1] Katarína Grešová, Vlastimil Martinek, David Cechák, Petr Šimeˇcek, and Panagiotis Alexiou.[ˇ] Genomic benchmarks: a collection of datasets for genomic sequence classification. _BMC Genomic Data_ , 24(1):25, 2023. 

- [2] Zhihan Zhou, Yanrong Ji, Weijian Li, Pratik Dutta, Ramana Davuluri, and Han Liu. Dnabert2: Efficient foundation model and benchmark for multi-species genome. _arXiv preprint arXiv:2306.15006_ , 2023. 

- [3] Frederikke Isa Marin, Felix Teufel, Marc Horlacher, Dennis Madsen, Dennis Pultz, Ole Winther, and Wouter Boomsma. Bend: Benchmarking dna language models on biologically meaningful tasks. _arXiv preprint arXiv:2311.12570_ , 2023. 

- [4] Aman Patel, Arpita Singhal, Austin Wang, Anusri Pampari, Maya Kasowski, and Anshul Kundaje. Dart-eval: A comprehensive dna language model evaluation benchmark on regulatory dna. _arXiv preprint arXiv:2412.05430_ , 2024. 

- [5] Yuchen Ren, Zhiyuan Chen, Lifeng Qiao, Hongtai Jing, Yuchen Cai, Sheng Xu, Peng Ye, Xinzhu Ma, Siqi Sun, Hongliang Yan, et al. Beacon: Benchmark for comprehensive rna tasks and language models. _Advances in Neural Information Processing Systems_ , 37:92891–92921, 2024. 

- [6] Frederic Runge, Karim Farid, Jörg KH Franke, and Frank Hutter. Rnabench: A comprehensive library for in silico rna modelling. _bioRxiv_ , pages 2024–01, 2024. 

- [7] Eric T Wang, Rickard Sandberg, Shujun Luo, Irina Khrebtukova, Lu Zhang, Christine Mayr, Stephen F Kingsmore, Gary P Schroth, and Christopher B Burge. Alternative isoform regulation in human tissue transcriptomes. _Nature_ , 456(7221):470–476, 2008. 

- [8] Robert K Bradley and Olga Anczuków. Rna splicing dysregulation and the hallmarks of cancer. _Nature Reviews Cancer_ , 23(3):135–155, 2023. 

- [9] Benoit Chabot and Lulzim Shkreta. Defective control of pre–messenger rna splicing in human disease. _Journal of Cell Biology_ , 212(1):13–27, 2016. 

- [10] Zachary Sethna, Pablo Guasp, Charlotte Reiche, Martina Milighetti, Nicholas Ceglia, Erin Patterson, Jayon Lihm, George Payne, Olga Lyudovyk, Luis A Rojas, et al. Rna neoantigen vaccines prime long-lived cd8+ t cells in pancreatic cancer. _Nature_ , pages 1–10, 2025. 

- [11] Paul J Sample, Ban Wang, David W Reid, Vlad Presnyak, Iain J McFadyen, David R Morris, and Georg Seelig. Human 5’ utr design and variant effect prediction from a massively parallel translation assay. _Nature biotechnology_ , 37(7):803–809, 2019. 

- [12] Alexander Karollus, Žiga Avsec, and Julien Gagneur. Predicting mean ribosome load for 5’utr of any length using deep learning. _PLoS computational biology_ , 17(5):e1008982, 2021. 

- [13] Dinghai Zheng, Logan Persyn, Jun Wang, Yue Liu, Fernando Ulloa Montoya, Can Cenik, and Vikram Agarwal. Predicting the translation efficiency of messenger rna in mammalian cells. _bioRxiv_ , pages 2024–08, 2025. 

- [14] Hannah K Wayment-Steele, Wipapat Kladwang, Andrew M Watkins, Do Soon Kim, Bojan Tunguz, Walter Reade, Maggie Demkin, Jonathan Romano, Roger Wellington-Oguri, John J Nicol, et al. Deep learning models for predicting rna degradation via dual crowdsourcing. _Nature Machine Intelligence_ , 4(12):1174–1184, 2022. 

- [15] Vikram Agarwal and David R Kelley. The genetic and biochemical determinants of mrna degradation rates in mammals. _Genome biology_ , 23(1):245, 2022. 

- [16] Kevin E Wu, Kevin R Parker, Furqan M Fazal, Howard Y Chang, and James Zou. Rna-gps predicts high-resolution rna subcellular localization and highlights the role of splicing. _Rna_ , 26(7):851–865, 2020. 

11 

bioRxiv preprint doi: https://doi.org/10.1101/2025.07.05.662870; this version posted July 8, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY 4.0 International license. 

- [17] Anjali Garg, Neelja Singhal, Ravindra Kumar, and Manish Kumar. mrnaloc: a novel machinelearning based in-silico tool to predict mrna subcellular localization. _Nucleic Acids Research_ , 48(W1):W239–W243, 2020. 

- [18] Johannes Linder, Divyanshi Srivastava, Han Yuan, Vikram Agarwal, and David R Kelley. Predicting rna-seq coverage from dna sequence as a unifying model of gene regulation. _Nature Genetics_ , pages 1–13, 2025. 

- [19] Babak Alipanahi, Andrew Delong, Matthew T Weirauch, and Brendan J Frey. Predicting the sequence specificities of dna-and rna-binding proteins by deep learning. _Nature biotechnology_ , 33(8):831–838, 2015. 

- [20] Marc Horlacher, Nils Wagner, Lambert Moyon, Klara Kuret, Nicolas Goedert, Marco Salvatore, Jernej Ule, Julien Gagneur, Ole Winther, and Annalisa Marsico. Towards in silico clip-seq: predicting protein-rna interaction via sequence-to-signal learning. _Genome biology_ , 24(1):180, 2023. 

- [21] Žiga Avsec, Vikram Agarwal, Daniel Visentin, Joseph R. Ledsam, Agnieszka GrabskaBarwinska, Kyle R. Taylor, Yannis Assael, John Jumper, Pushmeet Kohli, and David R. Kelley. Effective gene expression prediction from sequence by integrating long-range interactions. _Nature Methods_ , 18(10):1196–1203, October 2021. 

- [22] Anusri Pampari, Anna Shcherbina, Evgeny Z. Kvon, Michael Kosicki, Surag Nair, Soumya Kundu, Arwa S. Kathiria, Viviana I. Risca, Kristiina Kuningas, Kaur Alasoo, William James Greenleaf, Len A. Pennacchio, and Anshul Kundaje. Chrombpnet: bias factorized, baseresolution deep learning models of chromatin accessibility reveal cis-regulatory sequence syntax, transcription factor footprints and regulatory variants. _BioRxiv_ , December 2024. 

- [23] Philip Fradkin, Ruian Shi, Keren Isaev, Brendan J Frey, Quaid Morris, Leo J Lee, and Bo Wang. Orthrus: Towards evolutionary and functional rna foundation models. _bioRxiv_ , 2024. 

- [24] Kengo Sato, Manato Akiyama, and Yasubumi Sakakibara. Rna secondary structure prediction using deep learning with thermodynamic integration. _Nature communications_ , 12(1):941, 2021. 

- [25] Silvi Rouskin, Meghan Zubradt, Stefan Washietl, Manolis Kellis, and Jonathan S Weissman. Genome-wide probing of rna structure reveals active unfolding of mrna structures in vivo. _Nature_ , 505(7485):701–705, 2014. 

- [26] Tina Glisovic, Jennifer L Bachorik, Jeongsik Yong, and Gideon Dreyfuss. Rna-binding proteins and post-transcriptional gene regulation. _FEBS letters_ , 582(14):1977–1986, 2008. 

- [27] Christine Mayr. Regulation by 3’-untranslated regions. _Annual review of genetics_ , 51(1):171– 194, 2017. 

- [28] Alexander Sasse, Debashish Ray, Kaitlin U Laverty, Cyrus L Tam, Mihai Albu, Hong Zheng, Olga Lyudovyk, Taykhoom Dalal, Kate Nie, Cedrik Magis, et al. Reconstructing the sequence specificities of rna-binding proteins across eukaryotes. _bioRxiv_ , 2024. 

- [29] Abdul Muntakim Rafi, Brett Kiyota, Nozomu Yachie, and Carl de Boer. Detecting and avoiding homology-based data leakage in genome-trained sequence models. _bioRxiv_ , pages 2025–01, 2025. 

- [30] Deep Genomics. GenomeKit. `https://github.com/deepgenomics/GenomeKit` , 2025. Version 7.0.0. 

- [31] Yoichiro Sugimoto and Peter J Ratcliffe. Isoform-resolved mrna profiling of ribosome load defines interplay of hif and mtor dysregulation in kidney cancer. _Nature structural & molecular biology_ , 29(9):871–880, 2022. 

- [32] Kathrin Leppek, Gun Woo Byeon, Wipapat Kladwang, Hannah K Wayment-Steele, Craig H Kerr, Adele F Xu, Do Soon Kim, Ved V Topkar, Christian Choe, Daphna Rothschild, et al. Combinatorial optimization of mrna structure, stability, and translation for rna-based therapeutics. _Nature communications_ , 13(1):1536, 2022. 

12 

bioRxiv preprint doi: https://doi.org/10.1101/2025.07.05.662870; this version posted July 8, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY 4.0 International license. 

[33] Suzi A Aleksander, James Balhoff, Seth Carbon, J Michael Cherry, Harold J Drabkin, Dustin Ebert, Marc Feuermann, Pascale Gaudet, Nomi L Harris, David P Hill, Raymond Lee, Huaiyu Mi, Sierra Moxon, Christopher J Mungall, Anushya Muruganugan, Tremayne Mushayahama, Paul W Sternberg, Paul D Thomas, Kimberly Van Auken, Jolene Ramsey, Deborah A Siegele, Rex L Chisholm, Petra Fey, Maria Cristina Aspromonte, Maria Victoria Nugnes, Federica Quaglia, Silvio Tosatto, Michelle Giglio, Suvarna Nadendla, Giulia Antonazzo, Helen Attrill, Gil dos Santos, Steven Marygold, Victor Strelets, Christopher J Tabone, Jim Thurmond, Pinglei Zhou, Saadullah H Ahmed, Praoparn Asanitthong, Diana Luna Buitrago, Meltem N Erdol, Matthew C Gage, Mohamed Ali Kadhum, Kan Yan Chloe Li, Miao Long, Aleksandra Michalak, Angeline Pesala, Armalya Pritazahra, Shirin C C Saverimuttu, Renzhi Su, Kate E Thurlow, Ruth C Lovering, Colin Logie, Snezhana Oliferenko, Judith Blake, Karen Christie, Lori Corbani, Mary E Dolan, Harold J Drabkin, David P Hill, Li Ni, Dmitry Sitnikov, Cynthia Smith, Alayne Cuzick, James Seager, Laurel Cooper, Justin Elser, Pankaj Jaiswal, Parul Gupta, Pankaj Jaiswal, Sushma Naithani, Manuel Lera-Ramirez, Kim Rutherford, Valerie Wood, Jeffrey L De Pons, Melinda R Dwinell, G Thomas Hayman, Mary L Kaldunski, Anne E Kwitek, Stanley J F Laulederkind, Marek A Tutaj, Mahima Vedi, Shur-Jen Wang, Peter D’Eustachio, Lucila Aimo, Kristian Axelsen, Alan Bridge, Nevila Hyka-Nouspikel, Anne Morgat, Suzi A Aleksander, J Michael Cherry, Stacia R Engel, Kalpana Karra, Stuart R Miyasato, Robert S Nash, Marek S Skrzypek, Shuai Weng, Edith D Wong, Erika Bakker, Tanya Z Berardini, Leonore Reiser, Andrea Auchincloss, Kristian Axelsen, Ghislaine Argoud-Puy, Marie-Claude Blatter, Emmanuel Boutet, Lionel Breuza, Alan Bridge, Cristina Casals-Casas, Elisabeth Coudert, Anne Estreicher, Maria Livia Famiglietti, Marc Feuermann, Arnaud Gos, Nadine Gruaz-Gumowski, Chantal Hulo, Nevila Hyka-Nouspikel, Florence Jungo, Philippe Le Mercier, Damien Lieberherr, Patrick Masson, Anne Morgat, Ivo Pedruzzi, Lucille Pourcel, Sylvain Poux, Catherine Rivoire, Shyamala Sundaram, Alex Bateman, Emily Bowler-Barnett, Hema Bye-A-Jee, Paul Denny, Alexandr Ignatchenko, Rizwan Ishtiaq, Antonia Lock, Yvonne Lussi, Michele Magrane, Maria J Martin, Sandra Orchard, Pedro Raposo, Elena Speretta, Nidhi Tyagi, Kate Warner, Rossana Zaru, Alexander D Diehl, Raymond Lee, Juancarlos Chan, Stavros Diamantakis, Daniela Raciti, Magdalena Zarowiecki, Malcolm Fisher, Christina James-Zorn, Virgilio Ponferrada, Aaron Zorn, Sridhar Ramachandran, Leyla Ruzicka, Monte Westerfield, Suzi A Aleksander, James Balhoff, Seth Carbon, J Michael Cherry, Harold J Drabkin, Dustin Ebert, Marc Feuermann, Pascale Gaudet, Nomi L Harris, David P Hill, Raymond Lee, Huaiyu Mi, Sierra Moxon, Christopher J Mungall, Anushya Muruganugan, Tremayne Mushayahama, Paul W Sternberg, Paul D Thomas, Kimberly Van Auken, Jolene Ramsey, Deborah A Siegele, Rex L Chisholm, Petra Fey, Maria Cristina Aspromonte, Maria Victoria Nugnes, Federica Quaglia, Silvio Tosatto, Michelle Giglio, Suvarna Nadendla, Giulia Antonazzo, Helen Attrill, Gil dos Santos, Steven Marygold, Victor Strelets, Christopher J Tabone, Jim Thurmond, Pinglei Zhou, Saadullah H Ahmed, Praoparn Asanitthong, Diana Luna Buitrago, Meltem N Erdol, Matthew C Gage, Mohamed Ali Kadhum, Kan Yan Chloe Li, Miao Long, Aleksandra Michalak, Angeline Pesala, Armalya Pritazahra, Shirin C C Saverimuttu, Renzhi Su, Kate E Thurlow, Ruth C Lovering, Colin Logie, Snezhana Oliferenko, Judith Blake, Karen Christie, Lori Corbani, Mary E Dolan, Harold J Drabkin, David P Hill, Li Ni, Dmitry Sitnikov, Cynthia Smith, Alayne Cuzick, James Seager, Laurel Cooper, Justin Elser, Pankaj Jaiswal, Parul Gupta, Pankaj Jaiswal, Sushma Naithani, Manuel Lera-Ramirez, Kim Rutherford, Valerie Wood, Jeffrey L De Pons, Melinda R Dwinell, G Thomas Hayman, Mary L Kaldunski, Anne E Kwitek, Stanley J F Laulederkind, Marek A Tutaj, Mahima Vedi, Shur-Jen Wang, Peter D’Eustachio, Lucila Aimo, Kristian Axelsen, Alan Bridge, Nevila Hyka-Nouspikel, Anne Morgat, Suzi A Aleksander, J Michael Cherry, Stacia R Engel, Kalpana Karra, Stuart R Miyasato, Robert S Nash, Marek S Skrzypek, Shuai Weng, Edith D Wong, Erika Bakker, Tanya Z Berardini, Leonore Reiser, Andrea Auchincloss, Kristian Axelsen, Ghislaine Argoud-Puy, Marie-Claude Blatter, Emmanuel Boutet, Lionel Breuza, Alan Bridge, Cristina Casals-Casas, Elisabeth Coudert, Anne Estreicher, Maria Livia Famiglietti, Marc Feuermann, Arnaud Gos, Nadine Gruaz-Gumowski, Chantal Hulo, Nevila Hyka-Nouspikel, Florence Jungo, Philippe Le Mercier, Damien Lieberherr, Patrick Masson, Anne Morgat, Ivo Pedruzzi, Lucille Pourcel, Sylvain Poux, Catherine Rivoire, Shyamala Sundaram, Alex Bateman, Emily Bowler-Barnett, Hema Bye-A-Jee, Paul Denny, Alexandr Ignatchenko, Rizwan Ishtiaq, Antonia Lock, Yvonne Lussi, Michele Magrane, Maria J Martin, Sandra Orchard, Pedro Raposo, Elena Speretta, Nidhi Tyagi, Kate Warner, Rossana Zaru, Alexander D Diehl, Raymond Lee, Juancarlos Chan, Stavros Diamantakis, Daniela Raciti, Magdalena Zarowiecki, Malcolm Fisher, Christina James-Zorn, Virgilio Ponferrada, Aaron 

13 

bioRxiv preprint doi: https://doi.org/10.1101/2025.07.05.662870; this version posted July 8, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY 4.0 International license. 

Zorn, Sridhar Ramachandran, Leyla Ruzicka, and Monte Westerfield. The gene ontology knowledgebase in 2023. _GENETICS_ , 224(1), March 2023. 

- [34] Jose Manuel Rodriguez, Paolo Maietta, Iakes Ezkurdia, Alessandro Pietrelli, Jan-Jaap Wesselink, Gonzalo Lopez, Alfonso Valencia, and Michael L Tress. Appris: annotation of principal and alternative splice isoforms. _Nucleic acids research_ , 41(D1):D110–D117, 2013. 

- [35] Adina R Buxbaum, Gal Haimovich, and Robert H Singer. In the right place at the right time: visualizing and understanding mrna localization. _Nature reviews Molecular cell biology_ , 16(2):95–109, 2015. 

- [36] Robert Ietswaart, Brendan M Smalec, Albert Xu, Karine Choquet, Erik McShane, Ziad Mohamoud Jowhar, Chantal K Guegler, Autum R Baxter-Koenigs, Emma R West, Becky Xu Hua Fu, Luke Gilbert, Stephan N Floor, and Stirling L Churchman. Genome-wide quantification of rna flow across subcellular compartments reveals determinants of the mammalian transcript life cycle. _Molecular Cell_ , 84(14):2765–2784, 2024. 

- [37] Furqan M Fazal, Shuo Han, Kevin R Parker, Pornchai Kaewsapsak, Jin Xu, Alistair N Boettiger, Howard Y Chang, and Alice Y Ting. Atlas of subcellular rna localization revealed by apex-seq. _Cell_ , 178(2):473–490, 2019. 

- [38] Peter J Thul, Lovisa Åkesson, Mikaela Wiking, Diana Mahdessian, Aikaterini Geladaki, Hammou Ait Blal, Tove Alm, Anna Asplund, Lars Björk, Lisa M Breckels, et al. A subcellular map of the human proteome. _Science_ , 356(6340):eaal3321, 2017. 

- [39] Eric L Van Nostrand, Gabriel A Pratt, Alexander A Shishkin, Chelsea Gelboin-Burkhart, Mark Y Fang, Balaji Sundararaman, Steven M Blue, Thai B Nguyen, Christine Surka, Keri Elkins, et al. Robust transcriptome-wide discovery of rna-binding protein binding sites with enhanced clip (eclip). _Nature methods_ , 13(6):508–514, 2016. 

- [40] Yining Tao, Qi Zhang, Haoyu Wang, Xiyu Yang, and Haoran Mu. Alternative splicing and related rna binding proteins in human health and disease. _Signal transduction and targeted therapy_ , 9(1):26, 2024. 

- [41] Andreas J Gruber, Ralf Schmidt, Souvik Ghosh, Georges Martin, Andreas R Gruber, Erik van Nimwegen, and Mihaela Zavolan. Discovery of physiological and cancer-related regulators of 3’ utr processing with kapac. _Genome biology_ , 19:1–17, 2018. 

- [42] M Soheilypour and MRK Mofrad. Regulation of rna-binding proteins affinity to export receptors enables the nuclear basket proteins to distinguish and retain aberrant mrnas. _Scientific reports_ , 6(1):35380, 2016. 

- [43] Wei Li, Xiaolan Deng, and Jianjun Chen. Rna-binding proteins in regulating mrna stability and translation: roles and mechanisms in cancer. In _Seminars in cancer biology_ , volume 86, pages 664–677. Elsevier, 2022. 

- [44] ENCODE Project Consortium et al. An integrated encyclopedia of dna elements in the human genome. _Nature_ , 489(7414):57, 2012. 

- [45] Gonzalo Benegas, Gökcen Eraslan, and Yun S Song. Benchmarking dna sequence models for causal regulatory variant prediction in human genetics. _bioRxiv_ , pages 2025–02, 2025. 

- [46] Chun-Hsiao Yeh, Cheng-Yao Hong, Yen-Chi Hsu, Tyng-Luh Liu, Yubei Chen, and Yann LeCun. Decoupled contrastive learning. In _European conference on computer vision_ , pages 668–684. Springer, 2022. 

- [47] Derrick Xin, Behrooz Ghorbani, Justin Gilmer, Ankush Garg, and Orhan Firat. Do current multi-task optimization methods in deep learning even help? _Advances in neural information processing systems_ , 35:13597–13609, 2022. 

- [48] Eric W Sayers, Jeffrey Beck, Evan E Bolton, J Rodney Brister, Jessica Chan, Ryan Connor, Michael Feldgarden, Anna M Fine, Kathryn Funk, Jinna Hoffman, Sivakumar Kannan, Christopher Kelly, William Klimke, Sunghwan Kim, Stacy Lathrop, Aron Marchler-Bauer, Terence D 

14 

bioRxiv preprint doi: https://doi.org/10.1101/2025.07.05.662870; this version posted July 8, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY 4.0 International license. 

Murphy, Chris O’Sullivan, Erin Schmieder, Yuriy Skripchenko, Adam Stine, Francoise ThibaudNissen, Jiyao Wang, Jian Ye, Erin Zellers, Valerie A Schneider, and Kim D Pruitt. Database resources of the national center for biotechnology information in 2025. _Nucleic Acids Research_ , 53(D1):D20–D29, November 2024. 

- [49] Jonas Dippel, Steffen Vogler, and Johannes Höhne. Towards fine-grained visual representations by combining contrastive learning with image reconstruction and attention-weighted pooling, 2022. 

- [50] Elijah Cole, Xuan Yang, Kimberly Wilber, Oisin Mac Aodha, and Serge Belongie. When does contrastive visual representation learning work?, 2022. 

- [51] Borko Furht, editor. _Encyclopedia of Multimedia_ , page 278–280. Springer-Verlag, 2006. 

- [52] Armin O. Schmitt and Hanspeter Herzel. Estimating the entropy of dna sequences. _Journal of Theoretical Biology_ , 188(3):369–377, October 1997. 

- [53] C.-K. Peng, S. V. Buldyrev, A. L. Goldberger, S. Havlin, F. Sciortino, M. Simons, and H. E. Stanley. Long-range correlations in nucleotide sequences. _Nature_ , 356(6365):168–170, March 1992. 

- [54] Sujatha Thankeswaran Parvathy, Varatharajalu Udayasuriyan, and Vijaipal Bhadana. Codon usage bias. _Molecular Biology Reports_ , 49(1):539–565, November 2021. 

- [55] Alan G. Hinnebusch, Ivaylo P. Ivanov, and Nahum Sonenberg. Translational control by 5’untranslated regions of eukaryotic mrnas. _Science_ , 352(6292):1413–1416, June 2016. 

- [56] Brenden Lake and Marco Baroni. Generalization without systematicity: On the compositional skills of sequence-to-sequence recurrent networks. In _International conference on machine learning_ , pages 2873–2882. PMLR, 2018. 

- [57] Zixian Ma, Jerry Hong, Mustafa Omer Gul, Mona Gandhi, Irena Gao, and Ranjay Krishna. Crepe: Can vision-language foundation models reason compositionally? In _Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition_ , pages 10910–10921, 2023. 

- [58] Sizhen Li, Saeed Moayedpour, Ruijiang Li, Michael Bailey, Saleh Riahi, Lorenzo Kogler-Anele, Milad Miladi, Jacob Miner, Dinghai Zheng, Jun Wang, et al. Codonbert: Large language models for mrna design and optimization. _bioRxiv_ , pages 2023–09, 2023. 

- [59] Garyk Brixi, Matthew G Durrant, Jerome Ku, Michael Poli, Greg Brockman, Daniel Chang, Gabriel A Gonzalez, Samuel H King, David B Li, Aditi T Merchant, et al. Genome modeling and design across all domains of life with evo 2. _BioRxiv_ , pages 2025–02, 2025. 

- [60] Ali Saberi, Benedict Choi, Simai Wang, Aldo Hernández-Corchado, Mohsen Naghipourfar, Arsham Mikaeili Namini, Vijay Ramani, Amin Emad, Hamed S Najafabadi, and Hani Goodarzi. A long-context rna foundation model for predicting transcriptome architecture. _bioRxiv_ , pages 2024–08, 2024. 

- [61] Sizhen Li, Shahriar Noroozizadeh, Saeed Moayedpour, Lorenzo Kogler-Anele, Zexin Xue, Dinghai Zheng, Fernando Ulloa Montoya, Vikram Agarwal, Ziv Bar-Joseph, and Sven Jager. mrna-lm: full-length integrated slm for mrna analysis. _Nucleic Acids Research_ , 53(3):gkaf044, 2025. 

- [62] David Loughrey, Kyle E Watters, Alexander H Settle, and Julius B Lucks. Shape-seq 2.0: systematic optimization and extension of high-throughput chemical probing of rna secondary structure with next generation sequencing. _Nucleic acids research_ , 42(21):e165–e165, 2014. 

- [63] Aleksandra Helwak, Grzegorz Kudla, Tatiana Dudnakova, and David Tollervey. Mapping the human mirna interactome by clash reveals frequent noncanonical binding. _Cell_ , 153(3):654–665, 2013. 

- [64] Zhiyuan Chen and Sophia Y. Zhu. Multimolecule, May 2024. 

15 

bioRxiv preprint doi: https://doi.org/10.1101/2025.07.05.662870; this version posted July 8, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY 4.0 International license. 

- [65] Yuning Yang, Gen Li, Kuan Pang, Wuxinhao Cao, Zhaolei Zhang, and Xiangtao Li. Deciphering 3’utr mediated gene regulation using interpretable deep representation learning. _Advanced Science_ , 11(39):2407013, 2024. 

- [66] Shuxian Zou, Tianhua Tao, Sazan Mahbub, Caleb N Ellington, Robin Algayres, Dian Li, Yonghao Zhuang, Hongyi Wang, Le Song, and Eric P Xing. A large-scale foundation model for rna function and structure prediction. _bioRxiv_ , pages 2024–11, 2024. 

- [67] Zhihan Zhou, Weimin Wu, Harrison Ho, Jiayi Wang, Lizhen Shi, Ramana V Davuluri, Zhong Wang, and Han Liu. Dnabert-s: Pioneering species differentiation with species-aware dna embeddings. _ArXiv_ , pages arXiv–2402, 2024. 

- [68] Weijie Yin, Zhaoyu Zhang, Liang He, Rui Jiang, Shuo Zhang, Gan Liu, Xuegong Zhang, Tao Qin, and Zhen Xie. Ernie-rna: An rna language model with structure-enhanced representations. _bioRxiv_ , pages 2024–03, 2024. 

- [69] Eric Nguyen, Michael Poli, Matthew G Durrant, Brian Kang, Dhruva Katrekar, David B Li, Liam J Bartie, Armin W Thomas, Samuel H King, Garyk Brixi, et al. Sequence modeling and design from molecular to genome scale with evo. _Science_ , 386(6723):eado9336, 2024. 

- [70] Matthew Wood, Mathieu Klop, and Maxime Allard. Helix-mrna: A hybrid foundation model for full sequence mrna therapeutics. _arXiv preprint arXiv:2502.13785_ , 2025. 

- [71] Eric Nguyen, Michael Poli, Marjan Faizi, Armin Thomas, Michael Wornow, Callum BirchSykes, Stefano Massaroli, Aman Patel, Clayton Rabideau, Yoshua Bengio, et al. Hyenadna: Long-range genomic sequence modeling at single nucleotide resolution. _Advances in neural information processing systems_ , 36:43177–43201, 2023. 

- [72] Hugo Dalla-Torre, Liam Gonzalez, Javier Mendoza-Revilla, Nicolas Lopez Carranza, Adam Henryk Grzywaczewski, Francesco Oteri, Christian Dallago, Evan Trop, Bernardo P de Almeida, Hassan Sirelkhatim, et al. Nucleotide transformer: building and evaluating robust foundation models for human genomics. _Nature Methods_ , 22(2):287–297, 2025. 

- [73] Rafael Josip Peni´c, Tin Vlaši´c, Roland G Huber, Yue Wan, and Mile Šiki´c. Rinalmo: Generalpurpose rna language models can generalize well on structure prediction tasks. _arXiv preprint arXiv:2403.00043_ , 2024. 

- [74] Colin Hall Kalicki and Esin Darici Haritaoglu. Rnabert: Rna family classification and secondary structure prediction with bert pretrained on rna sequences, 2020. 

- [75] Ning Wang, Jiang Bian, Yuchen Li, Xuhong Li, Shahid Mumtaz, Linghe Kong, and Haoyi Xiong. Multi-purpose rna language modelling with motif-aware pretraining and type-guided fine-tuning. _Nature Machine Intelligence_ , 6(5):548–557, 2024. 

- [76] Jiayang Chen, Zhihang Hu, Siqi Sun, Qingxiong Tan, Yixuan Wang, Qinze Yu, Licheng Zong, Liang Hong, Jin Xiao, Tao Shen, et al. Interpretable rna foundation model from unannotated data for highly accurate rna structure and function predictions. _arXiv preprint arXiv:2204.00300_ , 2022. 

- [77] Yikun Zhang, Mei Lang, Jiuhong Jiang, Zhiqiang Gao, Fan Xu, Thomas Litfin, Ke Chen, Jaswinder Singh, Xiansong Huang, Guoli Song, et al. Multiple sequence alignment-based rna language model and its application to structural inference. _Nucleic Acids Research_ , 52(1):e3–e3, 2024. 

- [78] Ken Chen, Yue Zhou, Maolin Ding, Yu Wang, Zhixiang Ren, and Yuedong Yang. Selfsupervised learning on millions of primary rna sequences from 72 vertebrates improves sequencebased rna splicing prediction. _Briefings in bioinformatics_ , 25(3):bbae163, 2024. 

- [79] Yanyi Chu, Dan Yu, Yupeng Li, Kaixuan Huang, Yue Shen, Le Cong, Jason Zhang, and Mengdi Wang. A 5’ utr language model for decoding untranslated regions of mrna and function predictions. _Nature Machine Intelligence_ , 6(4):449–460, 2024. 

- [80] Michael Uhl, Dominik Rabsch, Florian Eggenhofer, and Rolf Backofen. Peakhood: individual site context extraction for clip-seq peak regions. _Bioinformatics_ , 38(4):1139–1140, 2022. 

16 

bioRxiv preprint doi: https://doi.org/10.1101/2025.07.05.662870; this version posted July 8, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY 4.0 International license. 

- [81] Sarah C Dyer, Olanrewaju Austine-Orimoloye, Andrey G Azov, Matthieu Barba, If Barnes, Vianey Paola Barrera-Enriquez, Arne Becker, Ruth Bennett, Martin Beracochea, Andrew Berry, et al. Ensembl 2025. _Nucleic Acids Research_ , 53(D1):D948–D957, 2025. 

- [82] Donna Karolchik, Robert Baertsch, Mark Diekhans, Terrence S Furey, Angie Hinrichs, YT Lu, Krishna M Roskin, Matt Schwartz, Charles W Sugnet, Daryl J Thomas, et al. The ucsc genome browser database. _Nucleic acids research_ , 31(1):51–54, 2003. 

- [83] Jonathan M Mudge, Sílvia Carbonell-Sala, Mark Diekhans, Jose Gonzalez Martinez, Toby Hunt, Irwin Jungreis, Jane E Loveland, Carme Arnan, If Barnes, Ruth Bennett, Andrew Berry, Alexandra Bignell, Daniel Cerdán-Vélez, Kelly Cochran, Lucas T Cortés, Claire Davidson, Sarah Donaldson, Cagatay Dursun, Reham Fatima, Matthew Hardy, Prajna Hebbar, Zoe Hollis, Benjamin T James, Yunzhe Jiang, Rory Johnson, Gazaldeep Kaur, Mike Kay, Riley J Mangan, Miguel Maquedano, Laura Martínez Gómez, Nourhen Mathlouthi, Ryan Merritt, Pengyu Ni, Emilio Palumbo, Tamara Perteghella, Fernando Pozo, Shriya Raj, Cristina Sisu, Emily Steed, Dulika Sumathipala, Marie-Marthe Suner, Barbara Uszczynska-Ratajczak, Elizabeth Wass, Yucheng T Yang, Dingyao Zhang, Robert D Finn, Mark Gerstein, Roderic Guigó, Tim J P Hubbard, Manolis Kellis, Anshul Kundaje, Benedict Paten, Michael L Tress, Ewan Birney, Fergal J Martin, and Adam Frankish. Gencode 2025: reference gene annotation for human and mouse. _Nucleic Acids Research_ , 53(D1):D966–D975, November 2024. 

- [84] Weidong Bao, Kenji K. Kojima, and Oleksiy Kohany. Repbase update, a database of repetitive elements in eukaryotic genomes. _Mobile DNA_ , 6(1), June 2015. 

17 

bioRxiv preprint doi: https://doi.org/10.1101/2025.07.05.662870; this version posted July 8, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY 4.0 International license. 

## **Appendix Contents** 

- **Appendix A** : Overview of Evaluated Models . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 18 

- **Appendix B** : Dataset Processing Protocols . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 20 

- **Appendix C** : Linear Probing Experimental Setup . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23 

- **Appendix D** : Full Linear Probing Results . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23 

- **Appendix E** : Joint Objective Experimental Setup . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 25 

- **Appendix F** : Genomic Data Compression . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .26 

- **Appendix G** : Compositional Generalization Setup and Results . . . . . . . . . . . . . . . . . . . . . . 29 

## **A Overview of Evaluated Models** 

All evaluated nucleotide foundation models are provided below. For each model family, written in bold, several variants are usually available, which tend to vary on model size or pre-training dataset. Where available, we used the `multimolecule` [64] version of models. 

||Model Name<br>Description<br>Pre-train Source<br># Params (M)<br>Pre-training Context<br>Citation<br>**3’UTRBERT**<br>Transformer-based mRNA model<br>pre-trained on 3’UTR regions of 100K<br>human mRNA sequences.<br>-<br>-<br>-<br>[65]<br>utrbert-3mer<br>3-mer tokenizer variant<br>mRNA<br>86<br>512<br>utrbert-4mer<br>4-mer tokenizer variant<br>mRNA<br>87<br>512<br>utrbert-5mer<br>5-mer tokenizer variant<br>mRNA<br>88<br>512<br>utrbert-6mer<br>6-mer tokenizer variant<br>mRNA<br>98<br>512|
|---|---|
||**AIDO.RNA**<br>Transformer-based RNA model trained on<br>42M ncRNAs fron RNACentral. Some<br>variants domain adapted for mRNA using<br>9M coding sequences.<br>-<br>-<br>-<br>[66]|
||aido-rna-650m<br>-<br>ncRNA<br>650<br>1024|
||aido-rna-1b600m<br>-<br>ncRNA<br>1600<br>1024|
||aido-rna-650m-cds<br>CDS adapted variant<br>ncRNA, mRNA<br>650<br>1024|
||aido-rna-1b600m-cds<br>CDS adapted variant<br>ncRNA, mRNA<br>1600<br>1024|
||**DNABERT-S**<br>Transformer-based DNA model trained<br>using contrastive learning on prokaryotic<br>genomes.<br>Prokaryotic<br>117<br>N/A<br>[67]|
||**DNABERT2**<br>Transformer-based DNA model trained<br>on multispecies dataset. Uses BPE and<br>other modern architectural improvements<br>for effciency.<br>Genome<br>117<br>N/A<br>[2]|
||**ERNIE-RNA**<br>Transformer-based RNA model trained<br>with structural information added as<br>attention mask biases. Pretrained on 20M<br>ncRNA sequences.<br>-<br>-<br>-<br>[68]<br>ernie-rna<br>-<br>ncRNA<br>86<br>1024<br>ernie-rna-ss<br>Fine-tuned on secondary structure.<br>ncRNA<br>86<br>1024|
||**Evo1**<br>StripedHyena-based DNA model<br>autoregressively trained on 300b token<br>OpenGenome dataset.<br>-<br>-<br>-<br>[69]|
||evo-1-8k-base<br>Base model.<br>Prokaryotic<br>6453<br>8,192|
||evo-1-131k-base<br>Trained with extended context.<br>Prokaryotic<br>6453<br>131,072|
||evo-1.5-8k-base<br>Extends Evo1 dataset size by 50%.<br>Prokaryotic<br>6453<br>8,192|
||**Evo2**<br>StripedHyena2-based DNA model<br>autoregressively trained on the<br>OpenGenome2 dataset, containing 9T<br>nucleotides across all domains of life.<br>-<br>-<br>-<br>[59]<br>evo2-1b-base<br>Base model trained on mixture of<br>genomic regions including mRNA.<br>Genome, ncRNA, mRNA<br>1000<br>8192<br>evo2-7b-base<br>Base model trained on mixture of<br>genomic regions including mRNA.<br>Genome, ncRNA, mRNA<br>7000<br>8,192<br>evo2-7b<br>Extended context model trained on long<br>genomic sequences.<br>Genome, ncRNA, mRNA<br>7000<br>1,000,000<br>evo2-40b<br>Despite passing author checks, we were<br>unable to get good performance using<br>either 40b models.<br>-<br>-<br>-|



18 

bioRxiv preprint doi: https://doi.org/10.1101/2025.07.05.662870; this version posted July 8, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY 4.0 International license. 

||Model Name<br>Description<br>Pre-train Source<br># Params (M)<br>Pre-train Context<br>Citation|
|---|---|
||**Helix-mRNA**<br>mRNA foundation model trained using a<br>Mamba2 / Transformer hybrid backbone<br>on 26M mRNAs from eukaryotic and<br>viral species.<br>mRNA<br>5<br>12,288<br>[70]|
||**HyenaDNA**<br>Hyena-based DNA model trained on<br>human reference genome using an<br>autoregressive scheme. Variants differ in<br>size and context length.<br>-<br>-<br>-<br>[71]<br>hyenadna-tiny-16k<br>-<br>Genome<br>0.4<br>16,000<br>hyenadna-small-32k<br>-<br>Genome<br>3<br>32,000<br>hyenadna-medium-160k<br>-<br>Genome<br>7<br>160,000<br>hyenadna-medium-450k<br>-<br>Genome<br>7<br>160,000<br>hyenadna-large-1m<br>-<br>Genome<br>7<br>1,000,000|
||**NucleotideTransformer (NT)**<br>Transformer-based DNA model with<br>variants pre-trained on a differing datasets.<br>Input tokenized to 6-mers.<br>-<br>-<br>-<br>[72]|
||500m-human-ref<br>Trained on human reference.<br>Genome<br>486<br>6,000|
||500m-1000g<br>Trained on 1000 Genomes Project.<br>Genome<br>486<br>6,000|
||2.5b-1000g<br>Trained on 1000 Genomes Project.<br>Genome<br>2550<br>6,000|
||2.5b-multi-species<br>Trained on 850 genomes.<br>Genome<br>2550<br>6,000|
||v2-50m-multi-species<br>v2 NT models use RoPE and GLUs.<br>Genome<br>56<br>12,288|
||v2-100m-multi-species<br>-<br>Genome<br>98<br>12,288|
||v2-250m-multi-species<br>-<br>Genome<br>235<br>12,288|
||v2-500m-multi-species<br>-<br>Genome<br>498<br>12,288|
||**Orthrus**<br>Mamba-based mRNA foundation model<br>pre-trained on 40 mRNAs using<br>contrastive learning on mRNA splice<br>isoforms and orthologs.<br>-<br>-<br>-<br>[23]<br>orthrus-base-4<br>-<br>mRNA<br>1<br>12,288<br>orthrus-large-6<br>Pre-trained using splice and codon tracks.<br>mRNA<br>10<br>12,288|
||**RiNALMo**<br>Transformer-based ncRNA model trained<br>on 36M ncRNAs. Architecture<br>modernized to use RoPE, SwiGLU<br>activations, and Flash Attention.<br>ncRNA<br>650<br>1,024<br>[73]|
||**RNABERT**<br>Transformer-based ncRNA model<br>pre-trained using both MLM and a<br>structural alignment learning objective on<br>80K ncRNA sequences.<br>ncRNA<br>0.5<br>440<br>[74]|
||**RNAErnie**<br>Transformer-based ncRNA model<br>pre-trained on 23M ncRNA sequences.<br>Uses motif-level masking during<br>pre-training.<br>ncRNA<br>86<br>512<br>[75]|
||**RNA-FM**<br>Transformer-based RNA foundation<br>model pre-trained on 23M ncRNA<br>sequences. Variant mRNA-FM trained<br>only on CDS regions.<br>-<br>-<br>-<br>[76]<br>rna-fm<br>-<br>ncRNA<br>100<br>1024<br>mrna-fm<br>Trained on 45M CDS-only sequences<br>mRNA<br>239<br>1024|
||**RNA-MSM**<br>Transformer-based ncRNA model trained<br>using MSA from custom structure-based<br>homology map on roughly 8M ncRNA<br>sequences.<br>ncRNA<br>86<br>1024<br>[77]|
||**SpliceBERT**<br>Transformer-based mRNA model trained<br>on 2M vertebrate mRNA sequences.<br>Variants use only human RNA and using<br>smaller contexts.<br>-<br>-<br>-<br>[78]<br>splicebert-v-1024nt<br>-<br>mRNA<br>20<br>1024<br>splicebert-v-510nt<br>-<br>mRNA<br>19<br>510<br>splicebert-h-510nt<br>Trained only on human sequences.<br>mRNA<br>19<br>510|
||**UTR-LM**<br>Transformer-based mRNA model that is<br>pre-trained on random and endogenous<br>5’UTR sequences from various species.<br>-<br>-<br>-<br>[79]|
||utrlm-te-el<br>Trained for translation effciency and<br>expression level.<br>mRNA<br>1<br>1026|
||utrlm-mrl<br>Trained for mean ribosome loading.<br>mRNA<br>1<br>1026|



Furthermore, we also implement two naive methods. NaiveBaseline uses manually extracted sequence features as embeddings. For the `naive-baseline-4` model, we take all k-mers from size three to seven as features, as well as the GC content of the sequence. The `naive-baseline-6` model additionally includes the CDS length and exon count as features. The NaiveMamba model is an 

19 

bioRxiv preprint doi: https://doi.org/10.1101/2025.07.05.662870; this version posted July 8, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY 4.0 International license. 

Mamba with three layers and 64 hidden dimensions, without any pre-training (i.e., we use the "random" initial weights). We note that this works surprisingly well as an embedding model in comparison to the earliest generation of nucleotide foundation models. 

Finally, we include an _ab-initio_ supervised dilated CNN comparison. This model is trained from scratch on the train split in evaluations. This supervised CNN uses a DilatedResNet architecture consiting of either three or four DilatedResNetBlocks. In each DilatedResNetBlock there are two DilatedConv1DBlocks. Each of these has two Conv1Ds layers with a kernel size of two and stride of two followed by BatchNorm1D layers, a dropout layer in-between, and residual connection followed by a MaxPool with kernel size of two. All layers are followed by ReLU activations. Each DilatedResNet block uses the same number of filters in convolutions, and has an associated dilation factor. We report these numbers for each dataset below. 

For eCLIP and MRL datasets, we use four DilatedResNetBlocks with the following hyperparameters: 

```
dilation_params:[1,2,4,8]
filter_nums:[64,128,128,256]
```

For all other tasks, we use three DilatedResNetBlocks with the following hyperparameters: 

```
dilation_params:[1,2,4]
filter_nums:[64,128,128]
```

Finally, all DilatedResNets have a stochastic shift layer which randomly shuffles nucleotides by up to three positions, and the final representations are projected using two layer 256 dimension projection feed forward network. 

During training, we use the AdamW optimizer with a cosine warmup of 1000 steps. The chosen learning rate was 0.001, with a weight decay of 0.00001. Gradients were clipped was used at a threshold of five. We use a batch size of 1024, trained for 5k steps on MRL tasks, 500 steps for eCLIP, and 1.5k steps for all other tasks. These experiments were run on a mixture of A100, H100, and L40 GPUs, and each run took approximately 30 minutes to run. 

## **B Dataset Processing Protocols** 

## **B.1 eCLIP** 

eCLIP data was downloaded from ENCODE [44]. In total, we downloaded 244 total eCLIP datasets, representing 168 unique targeted proteins; 139 of the experiments were in the K562 cell line, while the remaining 105 were in HepG2. For each eCLIP dataset, the most recent `BED` file was retrieved, and the corresponding `BAM` files from which the `BED` was derived were also retrieved. Given this data, we ran `Peakhood` [80] on both the K562 and HepG2 RBP eCLIP datasets. We retrieved a genomic annotations file ( `GTF` ) from Ensembl (release 112) [81] alongside an `hg38` genomic sequences file from UCSC [82], to input as arguments to the `–gtf` and `–gen` flags, respectively. The `–pre-merge` flag was also used. Of the 244 total eCLIP datasets, 223 of the experiments were from a paired-end eCLIP protocol, and thus were run using only R2 reads from the eCLIP data ( `–bam-pp-mode 2` ); the remaining 21 experiments were from a single-end eCLIP protocol and were run with no BAM preprocessing ( `–bam-pp-mode 1` ). Peakhood’s output files include a set of files which identify which RNA-binding protein binding sites are associated with mature RNA transcript sequence binding (as opposed to pre-mRNA or intergenic binding sites). For this set of files, there are 2 groups, with the first group containing all possible transcript and binding site combinations and the second containing the most likely transcript sequence associated with a binding event. We chose this second group of transcript sequences as a high confidence set of sequences for the eCLIP binding task. 

## **B.2 mRNA Subcellular Localization (Long Read)** 

The dataset used in this study [36] investigates the dynamics of RNA as it is released from chromatin, exported from the nucleus, loaded onto polysomes, and degraded in both the nucleus and cytoplasm in human cells. FASTQ files from direct RNA sequencing (library prep kit SQKRNA002) were downloaded from GEO accession `GSE208225` , comprising two replicates each from four categories: cytoplasm, nucleus, poly(A), and total RNA. For analysis, we used the 

20 

bioRxiv preprint doi: https://doi.org/10.1101/2025.07.05.662870; this version posted July 8, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY 4.0 International license. 

`epi2me-labs/wf-transcriptomes` pipeline via Nextflow with the flags `–direct_rna True` and `–de_analysis` . Genomic annotations (GTF) were retrieved from GENCODE release 47, and the GRCh38 primary assembly genome sequence was used as the reference genome ( `–ref_annotation` and `–ref_genome` , respectively). In the sample sheet, we designated `K562_cyto` and `K562_chr` as controls, and `K562_poly` and `K562_total` as treated samples to satisfy the pipeline requirements - we did not use any differential gene analysis output. Each sample was assigned a unique barcode as required for pipeline execution. The pipeline was run with default parameters. Output included an annotated assembled `transcriptome.fasta` file for each sample and a `transcripts_table.tsv` file containing isoform-level information along with differential gene and transcript analysis results. We only retained the transcripts table for each compartment for the purposes of the benchmark. 

## **B.3 mRNA Subcellular Localization (Short Read)** 

This dataset investigates the subcellular localization of mRNA transcripts using APEX-seq [37]. Each transcript is associated with proportions across eight cellular compartments: Nucleus, Nucleolus, Lamina, Nuclear Pore, Cytosol, ER membrane (ERM), Outer Mitochondrial Membrane (OMM), and ER Lumen. Although the original dataset was collected so that compartment labels were continuous proportions, we convert it into a multi-label classification task for simplicity in linear probing. Specifically, a compartment is considered positive if its associated proportion exceeds 0.125. 

## **B.4 GO Class Prediction** 

Gene Ontology (GO) is a literature-curated hierarchy that assigns one or more functional terms to each gene, so predicting GO membership is inherently a multi-label classification problem. To control class imbalance while retaining biological detail, we extracted all GO terms located three levels from the root of the tree. These terms are specific enough to be informative yet common enough to provide adequate sample sizes per class. From this set, we chose the 20 most frequent terms and gathered all genes annotated with at least one of them. On average, each gene carries 1.3 of these selected labels. This design yields a task that preserves functional granularity but still offers a sufficient number of examples per class for reliable evaluation. This yields 6,722 samples for cellular components with the following GO classes: 

`[GO:0030426: 0, GO:0031012: 1, GO:0043025: 2, GO:0016607: 3, GO:0005635: 4, GO:0000151: 5, GO:0000786: 6, GO:0043197: 7, GO:0000781: 8, GO:0005681: 9, GO:0032587: 10, GO:0016605: 11, GO:0036064: 12, GO:0000776: 13, GO:0005938: 14, GO:0045202: 15, GO:0005813: 16, GO:0009897: 17, GO:0005886: 18, GO:0090575: 19]` . 5,737 samples from molecular function: `[GO:0004672: 0, GO:0008201: 1, GO:0003723: 2, GO:0005102: 3, GO:0019904: 4, GO:0019899: 5, GO:0046983: 6, GO:0051015: 7, GO:0000981: 8, GO:0005516: 9, GO:0042802: 10, GO:0020037: 11, GO:0003677: 12, GO:0042393: 13, GO:0003714: 14, GO:0005178: 15, GO:0004888: 16, GO:0005543: 17, GO:0044325: 18, GO:0003713: 19]` . Finally 4,141 for biological process ontology hierarchies: `[GO:0007267: 0, GO:0009410: 1, GO:0001666: 2, GO:0007186: 3, GO:0016477: 4, GO:0035556: 5, GO:0007204: 6, GO:0001525: 7, GO:0098609: 8, GO:0000226: 9, GO:0007166: 10, GO:0006897: 11, GO:0030154: 12, GO:0007283: 13, GO:0045087: 14, GO:0030036: 15, GO:0006914: 16, GO:0008360: 17, GO:0000278: 18, GO:0002250: 19]` . 

We treat each of these categories as separate sub-tasks. 

## **B.5 RNA Half-life** 

RNA half-life measures the time elapsed for half of the molecules of a given transcript to degrade. This dataset was collected from the Saluki paper [15], which itself is an aggregate of 66 experimental datasets on human and mice. We treat each species as a separate sub-task. Due to the noisiness of RNA half-life measurements, the authors of Saluki instead propose regressing on the first principal 

21 

bioRxiv preprint doi: https://doi.org/10.1101/2025.07.05.662870; this version posted July 8, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY 4.0 International license. 

component of the experiment-by-gene matrix. We collect the RNA half-life dataset from the Orthrus [23] data release on Zenodo: `https://zenodo.org/records/14708163` . We converted the sixtrack encoding back into a nucleotide sequence, and use GenomeKit to map transcripts to its chromosome using the gene name associated with each transcript. Sequences without a gene name were dropped. See the Orthrus paper for additional details on dataset composition. 

## **B.6 Mean Ribosome Load** 

Mean ribosome load is a measure of the average number of ribosomes which are attached to a specific transcript, which is highly correlated with the translation rate of said transcript. We collect the MRL dataset from the Orthrus [23] data release on Zenodo: `https://zenodo.org/records/14708163` . The original data source for this dataset can be found at [31]. We converted the six-track encoding back into a nucleotide sequence, and use GenomeKit to map transcripts to its chromosome using the gene name associated with each transcript. See the Orthrus paper for additional details on dataset composition. 

## **B.7 Mean Ribosome Load - MPRA** 

This mean ribosome load (MRL) dataset is a massively parallel reporter assay (MPRA) that assesses the translational efficiency of random and designed 5’ UTRs. The authors insert either randomized or designed 50-nucleotide sequences into a synthetic construct and measure MRL. We collected this data from the GEO repository for [11], which provides mean ribosome load measurements associated with synthetic transcripts varying in reporter gene, RNA chemistry, and 5’ UTR sequence. Specifically, the eGFP and mCherry reporters are used; three RNA chemistries are evaluated (unmodified, pseudouridine, and m1-pseudouridine); and both random and designed 5’ UTR sequences are included. We treat each unique combination of reporter gene, chemistry, and UTR design process as a separate sub-task, averaging MRL measurements across technical replicates. Sequences lacking measurements in both replicates were excluded. 

## **B.8 Paired mRNA Half-Life and MRL** 

We collect this data from [32], which uses PERSIST-Seq to get paired measurements of mean ribosome load and RNA half-life for a specific synthetic sequence. Also reported were various predicted measures of mRNA secondary structure, which were unused in this study but could be a future prediction target. As the source data contained sequences for the 5’UTR, CDS, and 3’UTR regions in each synthetic transcript, we were able to reconstruct the full sequence and CDS tracks. The synthetic sequences did not undergo splicing. We drop all transcripts without both a HL and MRL measurement. During evaluation, we treat the prediction of MRL and HL as separate sub-tasks. 

## **B.9 Protein Localization** 

Protein localization reports the subcellular component that an mRNA’s protein product appears in, as reported by the Human Protein Atlas [38]. This is a multi-label classification task, as compartment labels are not mutually exclusive. The possible labels are: [Cytosol, Nucleoli, Microtubules, Vesicles, Centrosome, Mitochondria, Golgi apparatus, Nucleoplasm, Nuclear bodies, Endoplasmic reticulum, Nuclear speckles, Plasma membrane]. We collect the Prot-Loc dataset from the Orthrus [23] data release on Zenodo: `https://zenodo.org/records/14708163` . We converted the six-track encoding back into a nucleotide sequence, and use GenomeKit to map transcripts to its chromosome using the gene name associated with each transcript. See the Orthrus paper for additional details on dataset composition. 

## **B.10 Variant Effect Prediction** 

Variant effect prediction (VEP) aims to classify single nucleotide polymorphisms (SNPs) as pathogenic or non-pathogenic. We use the TraitGym benchmark [45] and subset it to only SNPs that occur in 5’UTR and 3’UTR regions. The TraitGym benchmark matches positive and negative samples based on sequence context (e.g., distance to the transcription start site). TraitGym also stratifies SNPs into Mendelian and complex traits. We group sequences according to this TraitGym stratification and treat them as two separate sub-tasks. Unlike the original dataset, we provide embedding models 

22 

bioRxiv preprint doi: https://doi.org/10.1101/2025.07.05.662870; this version posted July 8, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY 4.0 International license. 

with a SNP’s mature mRNA context rather than an unconstrained genomic context. To accomplish this, we searched the GENCODE v47 annotation using GenomeKit for mature mRNA transcripts that overlapped a specific SNP’s locus and used the principal transcript according to APPRIS to generate the sequence context for the SNP. This may limit the overall predictability of this task, as SNPs may cause pathogenic effects prior to splicing that are not detectable in mature mRNA. We aim to filter out these SNPs in the future. 

## **C Linear Probing Experimental Setup** 

We conduct linear probes by first extracting sequence embeddings using the nucleotide foundation models described in Appendix A. Generally, models will provide a per-nucleotide or per-token embedding, and we compute the mean over the sequence length to get an _H_ dimensional vector per sequence. When model context length was insufficient to handle the full sequence, we computed embeddings by chunking sequences to the maximum possible length, and concatenating nucleotide embeddings across the sequence dimension prior to averaging. We found that strategies such as overlapping sequences between chunks has no major effect on performance. 

Once embeddings were computed for all sequences in a dataset, we perform linear probing using Scikit-Learn’s RidgeCV for regression tasks (CV performed on train and validation splits, over values _α_ = 1e-3, 1e-2, 1e-1, 1, 10), LogisticRegression for classification tasks, and a MultiOutputClassifier with LogisticRegression for multi-label tasks. The evaluation metrics are micro-averaged for multilabel tasks. For tasks (MRL) and models (NaiveBaseline) where the design matrix is too large for normal ridge regression solvers, we use the `sag` solver. 

We replicate this linear probing across ten different data splits, using seeds [2541, 2547, 413, 412, 411, 321, 421, 2515, 2516]. To aggregate performance over datasets, we first Z-transform metrics to account for differences in metric range in various tasks. Prior to Z-transforming Pearson correlations, we apply the Fisher transform. The Z-score is computed across models for a specific seed, dataset, and sub-task. We then mean-aggregate across sub-tasks and sub-datasets (e.g., grouping targets then cell lines for eCLIP). We then report the mean of these values across seeds. In Appendix D, we also report the 95% confidence interval using the standard error. For results that are reported by model group, we select the model with best overall performance in the group for visual clarity. 

Runtime for linear probes were heavily dataset and model dependent. Individual linear probes can generally be run under one hour on a standard HPC CPU node, but the embedding process is highly variable. However, for most datasets and models, the dataset embeddings were also able to be generated within an hour on either an A100 or H100. We provide functionality within our code-base to embed sequences within a specific dataset in parallel for larger datasets. 

## **D Full Linear Probing Results** 

We report the results for each model variant, for each dataset group in Table 5 and 6. For full results, we provide a parquet file in the MRNABENCH GitHub repository with linear probing results for all split types, seeds, models, datasets, and tasks. 

23 

bioRxiv preprint doi: https://doi.org/10.1101/2025.07.05.662870; this version posted July 8, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY 4.0 International license. 

Table 5: Full linear probing results. Metrics are mean over ten random splits, 95% confidence intervals shown. 

||**mRNA-Loc-SR**|**mRNA-Loc-LR**|**eCLIP**|**MRL**|**VEP**|
|---|---|---|---|---|---|
|Model|Pearson R|Pearson R|AUPRC|Pearson R|AUPRC|
|aido-rna-1b600m|0.734 ± 0.008|0.772 ± 0.004|0.420 ± 0.002|0.360 ± 0.014|0.316 ± 0.032|
|aido-rna-1b600m-cds|0.738 ± 0.009|0.770 ± 0.005|0.411 ± 0.003|0.378 ± 0.011|0.304 ± 0.029|
|aido-rna-650m|0.730 ± 0.009|0.767 ± 0.005|0.408 ± 0.002|0.353 ± 0.013|0.309 ± 0.031|
|aido-rna-650m-cds|0.740 ± 0.007|0.771 ± 0.004|0.412 ± 0.002|0.359 ± 0.015|0.312 ± 0.036|
|dnabert-s|0.685 ± 0.005|0.753 ± 0.004|0.374 ± 0.002|0.292 ± 0.015|0.306 ± 0.024|
|dnabert2|0.675 ± 0.008|0.762 ± 0.006|0.371 ± 0.002|0.286 ± 0.021|0.264 ± 0.032|
|ernierna|0.691 ± 0.008|0.753 ± 0.006|0.373 ± 0.002|0.328 ± 0.017|0.289 ± 0.036|
|ernierna-ss|0.670 ± 0.007|0.754 ± 0.005|0.358 ± 0.003|0.293 ± 0.014|0.270 ± 0.034|
|evo-1-131k-base|0.633 ± 0.007|0.705 ± 0.004|0.267 ± 0.003|0.185 ± 0.017|0.120 ± 0.015|
|evo-1-8k-base|0.634 ± 0.008|0.706 ± 0.004|0.262 ± 0.003|0.198 ± 0.017|0.122 ± 0.018|
|evo-1.5-8k-base|0.633 ± 0.008|0.706 ± 0.004|0.267 ± 0.003|0.193 ± 0.013|0.123 ± 0.013|
|evo2-1b-base|0.770 ± 0.006|0.808 ± 0.005|0.461 ± 0.004|0.441 ± 0.013|0.319 ± 0.028|
|evo2-7b|0.760 ± 0.007|0.796 ± 0.004|0.477 ± 0.005|0.447 ± 0.007|0.320 ± 0.031|
|evo2-7b-base|0.767 ± 0.007|0.795 ± 0.004|0.473 ± 0.004|0.455 ± 0.009|0.321 ± 0.032|
|helix-mrna|0.612 ± 0.008|0.739 ± 0.005|0.291 ± 0.003|0.238 ± 0.018|0.076 ± 0.010|
|hyenadna-large-1m|0.670 ± 0.007|0.762 ± 0.005|0.374 ± 0.002|0.287 ± 0.014|0.192 ± 0.029|
|hyenadna-medium-160k|0.672 ± 0.009|0.760 ± 0.005|0.374 ± 0.002|0.281 ± 0.013|0.232 ± 0.026|
|hyenadna-medium-450k|0.674 ± 0.007|0.759 ± 0.004|0.376 ± 0.003|0.306 ± 0.012|0.240 ± 0.030|
|hyenadna-small-32k|0.658 ± 0.008|0.740 ± 0.005|0.353 ± 0.003|0.218 ± 0.018|0.226 ± 0.032|
|hyenadna-tiny-16k-d128|0.639 ± 0.006|0.724 ± 0.004|0.298 ± 0.003|0.178 ± 0.015|0.182 ± 0.031|
|mrna-fm|0.694 ± 0.007|0.758 ± 0.004|0.375 ± 0.002|0.321 ± 0.009|0.307 ± 0.031|
|naive-4|0.596 ± 0.007|0.626 ± 0.004|0.430 ± 0.004|0.143 ± 0.007|0.195 ± 0.017|
|naive-6|0.601 ± 0.006|0.622 ± 0.004|0.434 ± 0.004|0.145 ± 0.007|0.195 ± 0.021|
|naive-mamba|0.631 ± 0.006|0.704 ± 0.005|0.265 ± 0.002|0.187 ± 0.017|0.102 ± 0.014|
|nt-2.5b-1000g|0.699 ± 0.008|0.771 ± 0.004|0.402 ± 0.003|0.313 ± 0.024|0.298 ± 0.026|
|nt-2.5b-multi-species|0.722 ± 0.008|0.765 ± 0.005|0.405 ± 0.003|0.343 ± 0.012|0.318 ± 0.031|
|nt-500m-1000g|0.656 ± 0.008|0.739 ± 0.004|0.353 ± 0.003|0.216 ± 0.019|0.284 ± 0.020|
|nt-500m-human-ref|0.669 ± 0.009|0.742 ± 0.005|0.367 ± 0.004|0.249 ± 0.016|0.305 ± 0.026|
|nt-v2-100m-multi-species|0.704 ± 0.007|0.753 ± 0.005|0.383 ± 0.003|0.269 ± 0.016|0.292 ± 0.031|
|nt-v2-250m-multi-species|0.714 ± 0.009|0.763 ± 0.004|0.385 ± 0.004|0.308 ± 0.015|0.300 ± 0.035|
|nt-v2-500m-multi-species|0.719 ± 0.008|0.763 ± 0.005|0.391 ± 0.003|0.297 ± 0.009|0.302 ± 0.029|
|nt-v2-50m-multi-species|0.691 ± 0.008|0.761 ± 0.004|0.385 ± 0.004|0.269 ± 0.019|0.271 ± 0.025|
|orthrus-base-4|0.750 ± 0.007|0.787 ± 0.004|0.413 ± 0.003|0.363 ± 0.012|0.271 ± 0.033|
|orthrus-large-6|0.779 ± 0.006|0.798 ± 0.005|0.436 ± 0.004|0.427 ± 0.011|0.270 ± 0.031|
|orthrus-mlm|0.789 ± 0.005|0.812 ± 0.005|0.465 ± 0.003|0.460 ± 0.012|0.323 ± 0.032|
|rinalmo|0.690 ± 0.009|0.795 ± 0.004|0.393 ± 0.003|0.416 ± 0.021|0.316 ± 0.027|
|rna-fm|0.670 ± 0.006|0.743 ± 0.005|0.350 ± 0.002|0.292 ± 0.017|0.257 ± 0.036|
|rnabert|0.575 ± 0.006|0.683 ± 0.004|0.192 ± 0.000|0.056 ± 0.013|0.192 ± 0.025|
|rnaernie|0.637 ± 0.005|0.727 ± 0.004|0.290 ± 0.002|0.140 ± 0.016|0.173 ± 0.027|
|rnamsm|0.637 ± 0.006|0.726 ± 0.005|0.281 ± 0.002|0.157 ± 0.016|0.165 ± 0.035|
|splicebert-h-510nt|0.720 ± 0.009|0.750 ± 0.003|0.359 ± 0.002|0.297 ± 0.015|0.270 ± 0.034|
|splicebert-v-1024nt|0.726 ± 0.010|0.761 ± 0.004|0.377 ± 0.002|0.336 ± 0.013|0.282 ± 0.033|
|splicebert-v-510nt|0.679 ± 0.007|0.733 ± 0.003|0.331 ± 0.002|0.238 ± 0.014|0.263 ± 0.032|
|supervised-cnn|0.645 ± 0.005|0.737 ± 0.009|0.421 ± 0.005|0.448 ± 0.021|0.332 ± 0.023|
|utrbert-3mer|0.629 ± 0.008|0.709 ± 0.006|0.296 ± 0.002|0.157 ± 0.014|0.300 ± 0.035|
|utrbert-4mer|0.623 ± 0.013|0.699 ± 0.005|0.286 ± 0.001|0.156 ± 0.016|0.297 ± 0.028|
|utrbert-5mer|0.639 ± 0.009|0.720 ± 0.004|0.313 ± 0.002|0.171 ± 0.017|0.297 ± 0.034|
|utrbert-6mer|0.633 ± 0.011|0.701 ± 0.005|0.311 ± 0.002|0.191 ± 0.015|0.312 ± 0.029|
|utrlm-mrl|0.648 ± 0.007|0.732 ± 0.004|0.308 ± 0.001|0.223 ± 0.015|0.131 ± 0.024|
|utrlm-te-el|0.658 ± 0.007|0.743 ± 0.005|0.337 ± 0.002|0.249 ± 0.012|0.213 ± 0.025|



24 

bioRxiv preprint doi: https://doi.org/10.1101/2025.07.05.662870; this version posted July 8, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY 4.0 International license. 

Table 6: Full linear probing results. Metrics are mean over ten random splits, 95% confidence intervals shown. 

||**HL**|**MRL-HL-Pair**|**MRL-MPRA**|**GO**|**Prot-Loc**|
|---|---|---|---|---|---|
|Model|Pearson R|Pearson R|Pearson R|AUPRC|AUPRC|
|aido-rna-1b600m|0.555 ± 0.010|0.534 ± 0.074|0.633 ± 0.001|0.366 ± 0.004|0.343 ± 0.005|
|aido-rna-1b600m-cds|0.567 ± 0.009|0.511 ± 0.044|0.645 ± 0.001|0.423 ± 0.004|0.380 ± 0.006|
|aido-rna-650m|0.542 ± 0.010|0.503 ± 0.060|0.645 ± 0.001|0.366 ± 0.004|0.349 ± 0.003|
|aido-rna-650m-cds|0.561 ± 0.010|0.489 ± 0.044|0.654 ± 0.001|0.419 ± 0.003|0.377 ± 0.004|
|dnabert-s|0.467 ± 0.007|0.393 ± 0.035|0.516 ± 0.001|0.318 ± 0.004|0.311 ± 0.004|
|dnabert2|0.475 ± 0.007|0.534 ± 0.050|0.570 ± 0.001|0.326 ± 0.003|0.325 ± 0.005|
|ernierna|0.518 ± 0.009|0.503 ± 0.074|0.580 ± 0.002|0.341 ± 0.003|0.338 ± 0.004|
|ernierna-ss|0.456 ± 0.011|0.532 ± 0.055|0.506 ± 0.002|0.324 ± 0.004|0.322 ± 0.005|
|evo-1-131k-base|0.331 ± 0.009|0.383 ± 0.061|0.276 ± 0.002|0.277 ± 0.004|0.291 ± 0.003|
|evo-1-8k-base|0.329 ± 0.007|0.330 ± 0.049|0.274 ± 0.002|0.278 ± 0.004|0.295 ± 0.004|
|evo-1.5-8k-base|0.322 ± 0.009|0.352 ± 0.073|0.271 ± 0.002|0.279 ± 0.004|0.295 ± 0.003|
|evo2-1b-base|0.639 ± 0.010|0.572 ± 0.053|0.666 ± 0.001|0.458 ± 0.003|0.399 ± 0.008|
|evo2-7b|0.653 ± 0.009|0.527 ± 0.077|0.699 ± 0.001|0.465 ± 0.003|0.404 ± 0.009|
|evo2-7b-base|0.661 ± 0.007|0.507 ± 0.066|0.705 ± 0.001|0.467 ± 0.003|0.408 ± 0.007|
|helix-mrna|0.400 ± 0.010|0.261 ± 0.070|0.439 ± 0.002|0.257 ± 0.003|0.293 ± 0.005|
|hyenadna-large-1m|0.462 ± 0.007|0.506 ± 0.060|0.501 ± 0.001|0.308 ± 0.004|0.311 ± 0.005|
|hyenadna-medium-160k|0.446 ± 0.009|0.603 ± 0.060|0.493 ± 0.001|0.310 ± 0.004|0.318 ± 0.005|
|hyenadna-medium-450k|0.459 ± 0.009|0.460 ± 0.059|0.480 ± 0.001|0.316 ± 0.004|0.316 ± 0.004|
|hyenadna-small-32k|0.428 ± 0.008|0.625 ± 0.037|0.469 ± 0.002|0.306 ± 0.004|0.315 ± 0.005|
|hyenadna-tiny-16k-d128|0.390 ± 0.008|0.440 ± 0.071|0.424 ± 0.002|0.283 ± 0.004|0.303 ± 0.004|
|mrna-fm|0.546 ± 0.011|0.252 ± 0.068|0.011 ± 0.003|0.404 ± 0.003|0.356 ± 0.004|
|naive-4|0.143 ± 0.012|0.510 ± 0.078|0.642 ± 0.001|0.231 ± 0.004|0.214 ± 0.005|
|naive-6|0.198 ± 0.011|0.511 ± 0.073|0.642 ± 0.001|0.234 ± 0.004|0.215 ± 0.005|
|naive-mamba|0.574 ± 0.005|0.437 ± 0.047|0.499 ± 0.001|0.266 ± 0.004|0.294 ± 0.004|
|nt-2.5b-1000g|0.499 ± 0.008|0.560 ± 0.051|0.554 ± 0.001|0.341 ± 0.003|0.331 ± 0.006|
|nt-2.5b-multi-species|0.570 ± 0.008|0.567 ± 0.053|0.602 ± 0.002|0.360 ± 0.003|0.320 ± 0.006|
|nt-500m-1000g|0.402 ± 0.007|0.511 ± 0.063|0.446 ± 0.002|0.304 ± 0.004|0.310 ± 0.005|
|nt-500m-human-ref|0.454 ± 0.008|0.569 ± 0.055|0.463 ± 0.002|0.303 ± 0.004|0.288 ± 0.006|
|nt-v2-100m-multi-species|0.488 ± 0.007|0.516 ± 0.054|0.507 ± 0.001|0.337 ± 0.004|0.330 ± 0.006|
|nt-v2-250m-multi-species|0.514 ± 0.008|0.535 ± 0.047|0.577 ± 0.001|0.339 ± 0.005|0.335 ± 0.008|
|nt-v2-500m-multi-species|0.530 ± 0.007|0.512 ± 0.051|0.571 ± 0.001|0.350 ± 0.003|0.336 ± 0.006|
|nt-v2-50m-multi-species|0.480 ± 0.008|0.487 ± 0.047|0.510 ± 0.002|0.326 ± 0.003|0.324 ± 0.006|
|orthrus-base-4|0.542 ± 0.009|0.544 ± 0.061|0.617 ± 0.001|0.378 ± 0.005|0.364 ± 0.006|
|orthrus-large-6|0.667 ± 0.005|0.513 ± 0.089|0.629 ± 0.001|0.429 ± 0.004|0.393 ± 0.006|
|orthrus-mlm|0.696 ± 0.005|0.633 ± 0.047|0.639 ± 0.001|0.435 ± 0.005|0.396 ± 0.005|
|rinalmo|0.532 ± 0.009|0.466 ± 0.066|0.742 ± 0.001|0.347 ± 0.005|0.327 ± 0.004|
|rna-fm|0.472 ± 0.007|0.494 ± 0.071|0.487 ± 0.001|0.322 ± 0.004|0.322 ± 0.005|
|rnabert|0.206 ± 0.009|0.322 ± 0.065|0.236 ± 0.002|0.238 ± 0.004|0.280 ± 0.005|
|rnaernie|0.334 ± 0.008|0.550 ± 0.046|0.325 ± 0.002|0.278 ± 0.004|0.298 ± 0.005|
|rnamsm|0.340 ± 0.010|0.474 ± 0.042|0.357 ± 0.002|0.275 ± 0.004|0.296 ± 0.005|
|splicebert-h-510nt|0.524 ± 0.009|0.512 ± 0.058|0.567 ± 0.001|0.379 ± 0.004|0.356 ± 0.005|
|splicebert-v-1024nt|0.531 ± 0.007|0.514 ± 0.056|0.533 ± 0.002|0.382 ± 0.003|0.360 ± 0.005|
|splicebert-v-510nt|0.462 ± 0.008|0.575 ± 0.059|0.518 ± 0.001|0.327 ± 0.004|0.326 ± 0.005|
|supervised-cnn|0.647 ± 0.004|0.411 ± 0.083|0.771 ± 0.008|0.155 ± 0.002|0.169 ± 0.006|
|utrbert-3mer|0.407 ± 0.011|0.502 ± 0.056|0.556 ± 0.001|0.265 ± 0.004|0.265 ± 0.005|
|utrbert-4mer|0.395 ± 0.011|0.430 ± 0.060|0.560 ± 0.002|0.267 ± 0.002|0.270 ± 0.004|
|utrbert-5mer|0.405 ± 0.013|0.471 ± 0.053|0.572 ± 0.001|0.296 ± 0.004|0.298 ± 0.003|
|utrbert-6mer|0.407 ± 0.010|0.497 ± 0.055|0.595 ± 0.002|0.275 ± 0.004|0.270 ± 0.003|
|utrlm-mrl|0.387 ± 0.008|0.412 ± 0.078|0.538 ± 0.001|0.293 ± 0.004|0.310 ± 0.004|
|utrlm-te-el|0.444 ± 0.009|0.379 ± 0.070|0.540 ± 0.002|0.313 ± 0.004|0.320 ± 0.005|



## **E Joint Objective Experimental Setup** 

We perform an ablation study on the mixture of contrastive learning (CL) and masked language modelling (MLM) losses using the Orthrus model as a controlled architecture. Here, we use the architecture from the orthrus-large-6 model, which is a Mamba model with six layers and a hidden dimension of 512. See the Orthrus paper for further optimizer hyperparameters, which we matched exactly. We use a subset of the Orthrus pre-training dataset, which is uses RefSeq annotations for ten species to generate positive pairs for contrastive learning. In total, this results in approximately 1M mRNA sequences. 

To ablate the balance of the MLM and CL objectives, we first trained models with only MLM and CL, and assessed the gradient magnitude upon convergence. We then selected values of _α_ for the equation in Section 5.1 balancing MLM and CL such that the converged gradient magnitude for MLM and CL would be equal when _α_ = 0 _._ 5. We then interpolated _α_ from 0 to 1 in increments of 0.1. For each value of _α_ , we pre-train three models using different seeds, for a total of 30 models. Each Orthrus pre-training run took approximately 16 hours using 4 H100 GPUS. We then select the best model for further evaluation using a simple weighted average of validation loss between global and local tasks, which was the _α_ = 0 _._ 1 model. Here, the validation loss was computed similarly to other overall metric aggregations, including the use of identical random data splitting seeds. Finally, we note that the shaded area shown in Figure 3 (right) shows standard error of these mean validation losses. 

25 

bioRxiv preprint doi: https://doi.org/10.1101/2025.07.05.662870; this version posted July 8, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY 4.0 International license. 

## **F Genomic Data Compression** 

We define the Compression Ratio _CR_ for a given sequence _s_ using a specific compression model _M_ . This model _M_ (e.g., a Huffman codebook) is typically derived from training on a representative set of sequences from a particular source distribution (e.g., CDS, 5’ UTRs). The _CR_ quantifies the efficiency of the compression by comparing the total number of bits required to represent the sequence using model _M_ to its original size. 

Let the sequence _s_ consist of _N_ = _|s|_ tokens (e.g., k-mers), denoted as _s_[1] _, s_[2] _, ..., s[N]_ , _LM_ = ( _s[k]_ ) be the code length (in bits) assigned to the kth token _s[k]_ by the model _M_ . Let _boriginal_ be the number of bits used to represent each token in the original, uncompressed fixed-length format (e.g., 2×kmer length for DNA k-mers). The Compression Ratio is then: 

**==> picture [259 x 27] intentionally omitted <==**

The numerator represents the total compressed size of the sequence _s_ in bits when encoded using model _M_ . The denominator represents the total original size of the sequence in bits. A lower _CR_ indicates better compression, reflecting higher statistical regularity in the sequence _s_ as captured by the model _M_ . This normalized metric facilitates comparisons of compressibility across different sequences and data domains. 

When comparing two different compression models, _Ml_ and _Mm_ , fit on distinct data sources (e.g., source _l_ and source _m_ ), we can assess their relative effectiveness on a specific sequence _s_ . If _s_ originates from the same source distribution as the training data for _Mm_ , the difference: 

**==> picture [271 x 11] intentionally omitted <==**

quantifies the loss in compression efficacy when using a model trained on a different data source _Ml_ compared to the model trained on the native source _Mm_ . A positive ∆ _CR_ indicates that model _Ml_ is less efficient for sequence _s_ , suggesting a quantifiable difference between the underlying statistical distributions of the data sources _l_ and _m_ . 

**Algorithm 1** Huffman Coding Pseudocode 

**Require:** Symbols _X_ = _{x_ 1 _, . . . , xn}_ with frequencies _F_ = _{f_ 1 _, . . . , fn}_ 

1: **function** HUFFMAN( _X, F_ ) 2: _Q ←_ min-heap containing one leaf ( _xk, fk_ ) for each _k_ 3: **while** _|Q| >_ 1 **do** 4: ( _a, fa_ ) _← Q._ extractMin() 5: ( _b, fb_ ) _← Q._ extractMin() 6: _Q._ insert(Node( _a, b, fa_ + _fb_ )) 7: **end while** 8: root _← Q._ extractMin() 9: `codes` _←_ `dict{}` 10: ASSIGN(root, `""` ) 11: **return** `codes` 12: **end function** 13: 

14: **function** ASSIGN(node, prefix) 15: **if** ISLEAF(node) **then** 16: `codes` [node.symbol] _←_ prefix 17: **else** 18: ASSIGN(node.left, prefix + 0) 19: ASSIGN(node.right, prefix + 1) 20: **end if** 21: **end function** 

26 

bioRxiv preprint doi: https://doi.org/10.1101/2025.07.05.662870; this version posted July 8, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY 4.0 International license. 

**==> picture [238 x 199] intentionally omitted <==**

**----- Start of picture text -----**<br>
0.959 0.996 0.984 0.977 1.024 1.096 Intergenic<br>0.972 0.976 0.971 0.972 0.986 1.013 ncRNA<br>0.964 0.982 0.971 0.968 1.008 1.057 Intron<br>0.965 0.982 0.974 0.970 1.004 1.045 UTR3<br>1.090 1.049 1.062 1.062 0.953 1.014 CDS<br>1.041 1.013 1.013 1.025 1.005 0.951 UTR5<br>Intergenic ncRNA Intron UTR3 CDS UTR5<br>Compressed Sequence<br>Compression Code Fit On<br>**----- End of picture text -----**<br>


Figure 8: Cross-compression test scores by compression source. 

**==> picture [385 x 232] intentionally omitted <==**

**----- Start of picture text -----**<br>
Cross-CompressionAnalysis (huffman)<br>0.953 1.014 1.062 1.062 1.090 1.049 1.005 0.951 1.025 1.013 1.041 1.013<br>1.2 1.2<br>1.0 1.0<br>0.8 0.8<br>0.6 0.6<br>0.4 0.4<br>1.024 1.096 0.977 0.984 0.959 0.996 1.004 1.045 0.970 0.974 0.965 0.982<br>1.2 1.2<br>1.0 1.0<br>0.8 0.8<br>0.6 0.6<br>0.4 0.4<br>1.008 1.057 0.968 0.971 0.964 0.982 0.986 1.013 0.972 0.971 0.972 0.976<br>1.2 1.2<br>1.0 1.0<br>0.8 0.8<br>0.6 0.6<br>0.4 0.4<br>cds utr5 utr3 intron intergenic ncrna cds utr5 utr3 intron intergenic ncrna<br>cds utr5 utr3 intron intergenic ncrna cds utr5 utr3 intron intergenic ncrna<br>cds utr5 utr3 intron intergenic ncrna cds utr5 utr3 intron intergenic ncrna<br>all_cds all_utr5<br>intergenic all_utr3<br>ncrna<br>all_intron<br>**----- End of picture text -----**<br>


Figure 9: The raw distributions of 50 sequence data points compressed across Huffman codes fit to different reference sequences. 5’ UTR values demonstrate higher variability than the rest. 

For the compression algorithm we utilize Huffman coding, shown in Algorithm 1, which is a widely used algorithm for lossless data compression. Its strategy is to assign shorter binary codes to more frequent symbols and longer codes to less frequent ones, thereby minimizing the average code length for a given text or data sample. 

Specifically, Huffman compression relies on empirically estimating the probability of discrete events from a given data sample. Based on these estimated probabilities, the algorithm assigns variable length binary codes to each event. The length of these codes is inversely proportional to the symbol’s probability: more frequent symbols receive shorter codes. For an event _xi_ with probability _p_ ( _xi_ ), the optimal code length is _−_ log2 _p_ ( _xi_ ) bits. Huffman coding aims to construct a prefix code that approaches this theoretical optimum in terms of average code length. 

27 

bioRxiv preprint doi: https://doi.org/10.1101/2025.07.05.662870; this version posted July 8, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY 4.0 International license. 

Let _PM_ be the probability distribution of tokens (symbols) implicitly learned by a compression model _M_ during its training (e.g., from the frequencies of k-mers in a training sequence). The average code length assigned by model _M_ to tokens from this distribution _PM_ , denoted _LM_ , satisfies _H_ ( _PM_ ) _≤ LM < H_ ( _PM_ ) + 1, where _H_ ( _PM_ ) is the Shannon entropy of the source distribution _PM_ : 

**==> picture [275 x 23] intentionally omitted <==**

Here, _X_ is the set of all possible tokens. This indicates that Huffman coding is nearly optimal for the data distribution it was trained on. 

Similarly how compression ration _CR_ of a sequence _s_ has a close connection to the underlying entropy of a distribution, we can draw a similar connection to measuring cross entropy between two distributions. This is done by applying a compression model _M_ fit on _Pm_ to compress a sequence sampled _sT_ from an underlying probability distribution _PT_ . 

Consider two probability distributions defined over the same sample space _PM_ and _PT_ . Assume sequence _sT_ is drawn from _PT_ . When we use a compression model M (which was fit on _PM_ ) to compress _sT_ , the average number of bits per token used to encode _sT_ is 

**==> picture [232 x 30] intentionally omitted <==**

This empirical average code length is an estimate of the cross-entropy between the true distribution _PT_ and the model’s distribution _PM_ : 

**==> picture [282 x 23] intentionally omitted <==**

The term _LM_ ( _s[k]_ ) represents the code length assigned by model _M_ to the specific token _s[k]_ . In the case of using Huffman coding compression _PM_ ( _x_ ) are the probabilities used to construct the Huffman codes in model _M_ , then _LM_ ( _x_ ) _≈−_ log2 _PM_ ( _x_ ) for each token _x_ . 

The numerator of the Compression Ratio _CR_ 2 is the total compressed size of sequence s using model M. Thus, _CR_ ( _sT , M_ ) _· boriginal_ = _N_ 1 � _Nk_ =1 _[L][M]_[(] _[s][k]_[)][,][which is the empirical average bits] per token. Therefore, the Compression Ratio _CR_ ( _sT , M_ ) is directly proportional to this empirical estimate of _H_ ( _PT , PM_ ). 

It is important to note that this analysis, based on token frequencies and Huffman coding, has inherent limitations. The choice of token size (e.g., k-mer length) is critical: larger tokens can capture more local context but may result in an exponentially larger sample space. This can make it challenging to empirically estimate the true probability distributions from finite training data, potentially leading to inaccurate frequency counts for rare events. In addition certain structures within the genome have a specific repetition order such as an open reading frame in coding sequences consisting of a sequence of codons composed of three nucleotides each. We use k-mer length of six to capture this regularity. 

Furthermore, by focusing on individual token frequencies, this approach largely ignores global sequence structure and long-range dependencies. Such larger-scale structures, including regulatory motifs, codon usage patterns beyond local k-mers, and repetitive elements, are known to be significant features in both coding and intergenic regions and are not directly captured by this type of local, frequency-based compression analysis. 

Training data for the compression analysis was generated using Genome Karyotype (genome-kit) [30] and GENCODE Basic version 47 annotations [83]. From these annotations, we isolated 3’ UTRs, 5’ UTRs, introns, and coding sequences (CDS) of protein-coding genes. 

Because intergenic regions are vast, we restricted our intergenic sequence set to those on chromosome 1, which is about 10% of the human genome. This selection helped balance the corresponding length of different genomic region types in our training data, reducing potential biases in the compression model fitting that could arise (Table 7). For genes with multiple transcripts, we selected the canonical isoform using the APPRIS database [34] to ensure consistency and reduce redundancy from alternative splice variants. 

28 

bioRxiv preprint doi: https://doi.org/10.1101/2025.07.05.662870; this version posted July 8, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY 4.0 International license. 

Table 7: Distribution and characteristics of sequences with and without repeats across various genomic regions. Counts represent the number of distinct sequences. Lengths are reported in base pairs (bp). The number of bases used for estimating the compression is omitting repeats and (*) indicates that we use fewer bases for computational efficiency. 

|Genomic|Num. Sequences|Total Length|Num. Sequences|Total Length|
|---|---|---|---|---|
|Region|with Repeats|with Repeats (bp)|without Repeats|without Repeats (bp)|
|CDS|3,706|4,927,801|3,121|3,883,277|
|Intron|2,922|91,533,879|415|569,014|
|UTR3|3,506|5,271,453|2,241|1,902,431|
|UTR5|3,499|629,402|3,127|496,448|
|Intergenic(chr1)|196|13,640,727|4,157|148,795,829*|
|ncRNA|38,016|33,615,313|14,648|9,549,965|



When preparing training data for each category, we excluded a hold-out set of 50 unique sequences of variable lengths. These sequences were never seen by the compression algorithm during its fitting stage and were used as a test set. For the Huffman compression algorithm, all sequences (training and test) were first divided into non-overlapping k-mers of length six. Sequences were then truncated at their 3’ end to ensure their total length was a multiple of six, losing at most five nucleotides per sequence. This preprocessing was crucial to keep the reading frame intact when sequences within each category were combined for frequency analysis by the compression algorithm. 

Finally, to check if repetitive elements affected our findings, we conducted a parallel analysis where repeat regions, identified by RepeatMasker [84], were excluded from all genomic categories. The results from this repeat-masked analysis were very similar to those in the main paper, suggesting common repeats did not significantly affect our conclusions (Figure 10). 

**==> picture [396 x 166] intentionally omitted <==**

**----- Start of picture text -----**<br>
0.950 1.006 1.070 1.072 1.041 1.046 CDS Loss of Compression Efficiency due toSequence Distribution Shift<br>0.993 0.965 1.021 1.031 0.987 1.018 UTR5 0% 4% 11% 11% 7% 7% CDS<br>5% 0% 7% 6% 2% 4% UTR5<br>1.000 1.023 0.967 0.969 0.982 0.980 UTR3<br>5% 6% 0% 0% 2% 0% Intergenic<br>0.997 1.025 0.967 0.965 0.985 0.979 Intergenic<br>5% 6% 0% 0% 1% 1% UTR3<br>0.991 0.993 0.982 0.989 0.969 0.989 Intron 4% 3% 2% 2% 0% 1% Intron<br>0.982 0.993 0.973 0.977 0.975 0.975 ncRNA 3% 3% 1% 1% 1% 0% ncRNA<br>CDS UTR5 UTR3 Intergenic Intron ncRNA CDS UTR5 Intergenic UTR3 Intron ncRNA<br>Compressed Sequence Compressed Sequence<br>Compression Code Fit On Compression Code Fit On<br>**----- End of picture text -----**<br>


Figure 10: **Left:** Compression ratios indicating the percentage of size reduction associated with applying Huffman coding algorithm on the source data with k-mer length set to 6. All regions that contain repeats as indicated by repeat masker are omitted. **Right:** Cross-compression test scores by compression source. Numbers show percent increase in compression ratio while omitting genomic regions containing repeats. 

## **G Compositional Generalization Setup and Results** 

To construct a task for compositional generalization, we use the MRL-MPRA dataset [11] which measures MRL from synthetically generated 5’ UTRs. We scan each 5’ UTR for the presence of an upstream start codon (uAUG) and the strength of its Kozak sequence. The Kozak sequence, also known as the translation intiation start site, is a primary factor in ribosome loading and transitation initiation. We use the reported nucleotide frequencies of the 20 most and 20 least repressive sequences from this dataset to classify each 5’ UTR as having a strong or weak Kozak sequence. A sequence is classified as strong or weak only if the nucleotide at each of positions –1, –2, and –3 (relative to the 

29 

bioRxiv preprint doi: https://doi.org/10.1101/2025.07.05.662870; this version posted July 8, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY 4.0 International license. 

start codon) belongs to the specific set of allowed nucleotides for that position as listed in Table 8. If any position contains a nucleotide outside its allowed set, the sequence is classified as mixed. 

Table 8: Classification of Kozak sequences as strong or weak. -1 is the nucleotide position relative to the start codon. 

|Kozak sequence<br>strength|-3|-2|-1|
|---|---|---|---|
|Strong|A, G|C, A|C, G, A|
|Weak|T|G|T, C|



We split the data into four subsets: (1) strong Kozak without an uAUG, (2) weak Kozak without an uUAG, (3) strong Kozak with an uAUG, and (4) weak kozak with an uAUG. We train on (1)-(3) and test on the unseen combination (4). 

The model-specific gaps between the Pearson R when using the default split versus the compositional split are reported in Table 9. 

Table 9: Compositional generalization gap for all models. Reported values are the difference between Pearson R for the default split and compositional split. 

|||
|---|---|
|Model<br>Drop in R<br>aido-rna-1b600m<br>-0.30<br>aido-rna-1b600m-cds<br>-0.35<br>aido-rna-650m<br>-0.30<br>aido-rna-650m-cds<br>-0.36<br>dnabert-s<br>-0.29<br>dnabert2<br>-0.30<br>ernierna<br>-0.22<br>ernierna-ss<br>-0.26<br>evo-1-131k-base<br>-0.08<br>evo-1-8k-base<br>-0.06<br>evo-1.5-8k-base<br>-0.13<br>evo2-1b-base<br>-0.27<br>evo2-7b<br>-0.29<br>helix-mrna<br>-0.27<br>hyenadna-large-1m<br>-0.29<br>hyenadna-medium-160k<br>-0.28<br>hyenadna-medium-450k<br>-0.28<br>hyenadna-small-32k<br>-0.25<br>hyenadna-tiny-16k-d128<br>-0.24<br>naive-4<br>-0.34<br>naive-6<br>-0.34<br>nt-2.5b-1000g<br>-0.23|Model<br>Drop in R|
||nt-2.5b-multi-species<br>-0.25<br>nt-500m-1000g<br>-0.17<br>nt-500m-human-ref<br>-0.20<br>nt-v2-100m-multi-species<br>-0.17<br>nt-v2-250m-multi-species<br>-0.22<br>nt-v2-500m-multi-species<br>-0.23<br>nt-v2-50m-multi-species<br>-0.23<br>orthrus-base-4<br>-0.33<br>orthrus-large-6<br>-0.32<br>rinalmo<br>-0.24<br>rna-fm<br>-0.25<br>rnabert<br>-0.08<br>rnaernie<br>0.04<br>rnamsm<br>-0.02<br>splicebert-h-510nt<br>-0.24<br>splicebert-v-1024nt<br>-0.24<br>splicebert-v-510nt<br>-0.22<br>utrbert-3mer<br>-0.24<br>utrbert-4mer<br>-0.29<br>utrbert-5mer<br>-0.27<br>utrbert-6mer<br>-0.24<br>utrlm-mrl<br>-0.33<br>utrlm-te-el<br>-0.17|



30 

