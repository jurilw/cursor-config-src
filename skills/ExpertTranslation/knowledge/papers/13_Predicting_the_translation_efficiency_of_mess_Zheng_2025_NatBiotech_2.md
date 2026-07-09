https://doi.org/10.1038/s41587-025-02712-x 

## **nature biotechnology** 

**Article** 

## **Predicting the translation efficiency of messenger RNA in mammalian cells** 

Received: 13 November 2024 **Dinghai Zheng[1,3] , Logan Persyn[2,3] , Jun Wang[1,3] , Yue Liu[2] , Fernando Ulloa-Montoya[1] , Can Cenik[2] & Vikram Agarwal[1]** Accepted: 21 May 2025 Published online: xx xx xxxx The mechanisms by which mRNA sequences specify translational control Check for updates remain poorly understood in mammalian cells. Here we generate a transcriptome-wide atlas of translation efficiency (TE) measurements encompassing more than 140 human and mouse cell types from 3,819 ribosomal profiling datasets. We develop RiboNN, a state-of-the-art multitask deep convolutional neural network, and classic machine learning models to predict TEs in hundreds of cell types from sequence-encoded mRNA features. While most earlier models solely considered the 5′ untranslated region (UTR) sequence, RiboNN integrates how the spatial positioning of low-level dinucleotide and trinucleotide features (that is, including codons) influences TE, capturing mechanistic principles such as how ribosomal processivity and tRNA abundance control translational output. RiboNN predicts the translational behavior of base-modified therapeutic RNA and explains evolutionary selection pressures in human 5′ UTRs. Finally, it detects a common language governing mRNA regulatory control and highlights the interconnectedness of mRNA translation, stability and localization in mammalian organisms. 

Protein abundances are determined by the complex interplay of steady-state mRNA levels, mRNA translation rates and protein turnover rates. Numerous machine learning (ML) models have been developed to model the sequence-encoded features that influence steady-state levels of mammalian mRNAs from both the perspectives of transcriptional regulation[1][–][6] and mRNA turnover[7] . However, most attempts to model translational regulation from mRNA sequence have focused on bacteria and yeast[8][–][13] . Although such models do exist for mammals, most focus on the functional roles of specific regions such as the 5′ untranslated region (UTR)[14][–][16] or coding region sequence (CDS)[17][–][19] , despite the recognition that the full mRNA sequence (that is, including 3′ UTRs) jointly influences translation[20][–][23] . Several models consider full-length mRNA but have either only implicitly modeled translational regulation[24][,][25] or have evaluated only a limited set of cell types while achieving modest performance ( _r_[2] ≈ 0.40)[26][,][27] . Modeling translational regulation more precisely among diverse cell types would elucidate the functional consequences of synonymous, missense and noncoding mutations in mRNA. Consequently, this would advance the goals of 

identifying the mechanistic underpinnings of ribosome occupancy and protein abundance quantitative trait loci (rQTL and pQTL, respectively)[28][,][29] , diagnosing pathogenic genetic variants and designing more translationally competent mRNA therapeutics and gene therapies. 

Global translation rates can be estimated through several strategies, including fitting translation rate parameters from differential equations, using measurements of mRNA and protein abundances as well as mRNA half-life[30][,][31] ; computing protein-to-mRNA ratios (PTRs)[24][,][25][,][32] ; polysome profiling, in which ribosomal fractions are run on a sucrose gradient and mRNAs within each fraction are sequenced to estimate their approximate ribosomal loading[14][,][15][,][21][,][33] ; and ribosome profiling (that is, Ribo-seq), normalizing ribosome density to RNA abundance as a metric for translation efficiency (TE)[34] . Of these techniques, the first two strategies are both indirect estimates of translation rate. Notably, inferred translation rates from the differential equation modeling strategy were shown to be poorly related to experimentally measured rates[35] , limiting the accuracy of this approach. Moreover, PTRs are partially confounded by protein degradation rates 

> 1mRNA Center of Excellence, Sanofi, Waltham, MA, USA. 2Department of Molecular Biosciences, University of Texas at Austin, Austin, TX, USA. 3These authors contributed equally: Dinghai Zheng, Logan Persyn, Jun Wang. e-mail: ccenik@austin.utexas.edu; vikram.agarwal@sanofi.com 

Nature Biotechnology 

**Article** 

https://doi.org/10.1038/s41587-025-02712-x 

and protein secretion[24][,][25][,][32] . Therefore, of these four methods, polysome and ribosome profiling are considered more direct methods of assessing translation rates[35] . 

In eukaryotes, translation is regulated at the initiation and elongation steps[36][,][37] , which can be modulated by _cis_ -acting sequences. In particular, _cis_ -regulation of translation initiation has historically been the focus due to its recognition as the rate-limiting step of translation[38] . The propensity for secondary structure near the 5′ mRNA cap, the sequence context of the translation initiation codon, the presence of upstream short open reading frames (ORFs) and binding sites for various RNA-binding proteins (RBPs) provide concrete mechanisms of translational regulation via _cis_ -acting elements predominantly in 5′ UTRs[39] . Notably, the protein-coding sequence is also a key determinant of TE. Relatively more is known in unicellular organisms; in particular, codon usage differs substantially across genes, with more abundant proteins using a biased set of codons[40][,][41] . The most widely recognized mechanism for codon-specific influence on translation relates to differences in the active pool of corresponding tRNAs[42][–][44] . Coding sequence differences are also suggested to impact protein expression through secondary structure-mediated mechanisms that do not correlate with tRNA abundance[45] . Moreover, nonsynonymous coding variants can alter translation independently from tRNA abundance, translation initiation efficiency or overall mRNA structure via the interaction of the encoded peptide with the ribosome exit tunnel[46] . Parallel work in vertebrate organisms established a link between translation and RNA stability; for instance, certain codons that slow down translation are associated with unstable mRNA[17][,][47][–][52] . Taken together, these studies reveal that the entire mRNA sequence can potentially modulate translation through a variety of mechanisms. However, the contribution of specific functional regions in determining translation of endogenous mRNAs has yet to be described quantitatively. A precise measurement of translation rate would enable a clear-eyed examination of how different sequence properties and functional regions modulate translation rates relative to one another. 

Despite the widespread abundance of ribosomal profiling datasets, attempts to examine the relative contribution of sequence and structural features to the specification of translation rate have been hampered by their inaccessibility in a unified resource. In this study, we systematically assembled a compendium of 1,282 human and 995 mouse ribosome profiling datasets, matched to corresponding RNA-sequencing (RNA-seq) data, to derive more precise TE measurements in mammalian cells. Using enhanced measurements of TE, we derived improved sequence-based models to improve the predictability of TE from RNA sequence. Our model RiboNN, a deep convolutional neural network, can predict the effects of RNA sequences, including base-modified, therapeutically delivered mRNA, on translational regulation, in agreement with functional measurements derived from massively parallel reporter assays and population genetic data demarcating regions of evolutionary constraint. RiboNN reconciles several limitations of existing models, possessing the following properties: it models the impact of the full-length mRNA sequence on TE in numerous cell types; it exhibits superior performance in predicting TE from mRNA sequence; it identifies the location-dependent effects of short, dinucleotide and trinucleotide features (that is, including codons) as the key sequence features explaining model performance; and it helps to quantify the relative contributions of different functional regions on TE, a feat that has largely been evaluated qualitatively in the past. Finally, it postulates the existence of a common language underpinning mRNA translation, stability and localization in mammalian organisms. 

## **Results Preparation of a compendium of human and mouse TE datasets** 

To construct a comprehensive, high-quality dataset of TE measurements, we systematically compiled 3,819 human and mouse ribosome 

profiling datasets from the Gene Expression Omnibus database. We filtered these into 1,282 human and 995 mouse samples representing matched ribosome profiling and RNA-seq data from numerous tissues and cell types. We then uniformly processed the datasets using an open-source bioinformatics pipeline[53] . We required each sample to pass the following quality control filters: (1) ≥70% of ribosome-protected fragments (RPFs) mapped to the CDS and (2) transcripts globally had a minimum average read coverage of 0.1× (detailed in companion study[54] ). This yielded 1,076 human and 835 mouse ribosome profiling datasets. We then calculated TE using a compositional regression approach that overcomes the mathematical biases associated with the commonly used log-ratio approach[55][,][56] (Fig. 1a and Methods). We summarized the datasets by averaging TEs across samples belonging to the same cell types, yielding matrices of 10,348 genes × 78 cell types for the human and 10,870 genes × 68 cell types for the mouse (Fig. 1a and Supplementary Tables 1 and 2). Each cell type varied in quality with respect to the number of missing genes (Supplementary Fig. 1), in part due to factors such as variable sequencing depth and number of samples averaged. This resource enabled us to assess the degree to which TEs are similar among different mRNAs across cell types. We calculated the Spearman correlation coefficient ( _ρ_ ) between the TEs of transcripts across all possible pairs of human cell types (Fig. 1b). We observed that most of the cell types were highly correlated to each other, with a small subset possessing low correlation to most other cell types (Fig. 1b). This subset appeared to have lower data quality, as measured by a low median read coverage, leading to a large proportion of missing values (Fig. 1b). The high correlation between most cell types is suggestive of common translational regulation mechanisms across most cell types. Parallel results were observed for the inter-cell-type comparisons in the mouse (Extended Data Fig. 1a). 

To validate the biological relevance of TEs relative to other methods to measure translational regulation, we compared the TE across cell types with previously reported PTR ratios[25][,][32][,][57] and ribosome load (number of ribosomes per transcript), as measured by polysome sequencing in HEK293T cells[21] . We normalized the ribosome load to CDS length because longer CDSs can accommodate more translating ribosomes. Given the strong correlation based on the dataset of origin (Supplementary Fig. 2), we evaluated the relationship between the means of each dataset. The ribosome load and mean PTR across tissues[25] were positively correlated with our mean TE ( _r_ = 0.42, _ρ_ = 0.4 and _r_ = 0.52, _ρ_ = 0.51, respectively; Fig. 1c). However, the mean PTR reported from a recent study[32] was weakly negatively correlated with our mean TE ( _r_ = −0.36, _ρ_ = −0.41; Fig. 1c). These PTR measurements were highly discordant with other datasets as well, suggesting that the most parsimonious explanation is the relatively lower reliability of this PTR dataset[32] . Even stronger correlations were observed between mouse mean TE and ribosome load in mouse 3T3 cells[33] ( _r_ = 0.61, _ρ_ = 0.64; Extended Data Fig. 1b). Together, these results suggest that our TE scores are informative of protein synthesis rates in both organisms. 

## **Classical ML models to predict TE** 

To evaluate the predictability of our TE measurements, we trained regression models on precomputed sets of sequence-encoded features derived from the mRNA. The feature sets considered include the following: (1) the lengths of the 5′ UTR, CDS, 3′ UTR and entire transcript; (2) nucleotide frequencies of all regions; (3) codon frequencies; (4) amino acid frequencies; (5) _k_ -mer frequencies of length 2–6 in the 5′ UTR, CDS and 3′ UTR regions; (6) the frequency of each nucleotide found in the wobble position; (7) the nucleotide identity at the −3, −2, −1, +4 and +5 Kozak positions; (8) dicodon counts found to affect TE in yeast[44] and (9) multiple secondary structure features. For benchmarking purposes, we also considered biochemical features, defined as those derived from experimental measurements such as crosslinking with immunoprecipitation followed by sequencing (CLIP-seq) and RNA immunoprecipitation followed by sequencing (RIP-seq)[7] (Methods). 

Nature Biotechnology 

**Article** 

https://doi.org/10.1038/s41587-025-02712-x 

## **a** 

|**a**||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
||||||||||||Matched Ribo-seq and<br>RNA-seq pairs|||||||||||||||||||||||Quality control-filtered<br>samples||||||||||||||||||||||||Signal||||||||||extraction||||||||||||||||from mRNA||||||||||||||||||TE<br>(compositional modeling)|||||||||||||||||||||||||||||||||Summarized matrix of<br>genes × cell types|
||||||||||||||||||995<br>1,282|||||||||||||||||||||||||845<br>1,076|||||||||||||||5′||UTR|||||||||ORF|||||||||||3′ UTR<br>Ribo-seq<br>RNA-seq|||||||||||||||||||||||||Ribo-seq||||||||||||||TE||||for mRNA<br>10,870 × 68<br>10,348 × 78||||||||||||||
||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||RNA-seq|||||||||||||||||||||||||||||
|**b**|Primary macrophages||C643|THP-1||PATU-8902||Human brain tumor|Normal brain tissue|HSB2|Vero E6|Calu-3|MCF10A-ER-Src||12T|ZR75-1|HCC tumor|Normal prostate||Huh7||Huh-7.5||WTC-11||MDA-MB-231|WI38||WM902B|HCC adjacent normal|PC3|A549|HeLa|HEK293||HEK293T|H1-hESC|H9-hESC|MOLM-13||OSCC||PC9|HeLa S3|MM1.S|LuCaP-PDX|Megakaryocytes||Cybrid cells||CRL-1634|Molt-3|H1933|LCL||MCF10A|Cardiac fibroblasts|BJ||U-251||U-343||K562||HAP-1||RPE-1||SH-SY5Y||HSPCs<br>Primary CD4<br>+T cells||||||U2OS|||CcRCC||HCT116||MCF7||PANC1||Kidney normal tissue|Primary bronchial epithelial||iPSC-derived dopamine neurons||hESC|A2780|Early neurons||Neuronal precursor cells||Neurons|RD-CCL-136|SW480TetOnAPC|Fibroblast|SUM159PT|HMECs|T47D|Muscle tissue|108T|MD55A3|Mutu|U2392||HepG2|Skeletal muscle<br>0|||||50 Number of samples|||0|||40 % missing values|||0|||4<br>8<br>Median coverage|||||
||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||BRx-142|
||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||Primary macrophages|
||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||C643|
||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||THP-1|
||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||PATU-8902|
||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||Human brain tumor|
||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||Normal brain tissue|
||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||HSB2|
||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||Vero E6|
||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||Calu-3|
||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||MCF10A-ER-Src|
||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||12T|
||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||ZR75-1|
||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||HCC tumor|
||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||Normal prostate|
||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||Huh7|
||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||Huh-7.5|
||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||WTC-11|
||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||MDA-MB-231|
||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||WI38|
|**c**|||Mean TE (this study)|||||0<br>0.2<br>0.4<br>0.6<br>0.8<br>1.0|||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||WM902B<br>HCC adjacent normal<br>PC3<br>A549<br>HeLa<br>HEK293<br>HEK293T<br>H1-hESC<br>H9-hESC<br>MOLM-13<br>OSCC<br>PC9<br>HeLa S3<br>MM1.S<br>LuCaP-PDX<br>Megakaryocytes|
||||Polysome sequencing<br>Mean protein-to-RNA||(ref. 21)<br>(ref. 25)|||–10<br>0<br>10<br>5<br>–5<br>–15<br>2<br>4<br>6<br>8||||||||||||||_r_= 0.42<br>_ρ_= 0.40<br>_r_= 0.52<br>_ρ_= 0.51|||||||||||||||||_r_ <br>_ρ_|<br>|=<br>=|0.17<br>0.15|||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||Cybrid cells<br>CRL-1634<br>Molt-3<br>H1933<br>LCL<br>MCF10A<br>Cardiac fibroblasts<br>BJ<br>U-251<br>U-343<br>K562<br>HAP-1<br>RPE-1<br>SH-SY5Y<br>HSPCs<br>Primary CD4<br>+T cells<br>U2OS<br>CcRCC<br>HCT116<br>MCF7<br>PANC1<br>Kidney normal tissue<br>Primary bronchial epithelial<br>iPSC-derived dopamine neurons<br>hESC<br>A2780<br>Early neurons<br>Neuronal precursor cells<br>Neurons|
||||Mean protein-to-||RNA (ref. 32)|||–4<br>–2<br>0<br>–1<br>–3<br>1||||||||||||_r_ <br>_ρ_|= –0.36<br>= –0.41|||||||||||||||||_r_= –0.03<br>_ρ_= –0.04||||||||||||||||||||||_r_=<br>_ρ_=|||–0.16<br>–0.15||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||RD-CCL-136<br>SW480TetOnAPC<br>Fibroblast<br>SUM159PT<br>HMECs<br>T47D<br>Muscle tissue<br>108T<br>MD55A3<br>Mutu<br>U2392<br>HepG2<br>Skeletal muscle|
|||||||||||||–2|||||0||||||2|||||||||–10||||||0|||||10|||||||||2.5||||5.0||||7.5||||||||||||||–4|||||||||||–2|||||||0|||||||||||||||||||||||||||Spearman_ρ_|||||||||||||||||
|||||||||||Mean||||TE (this study)||||||||||||||||Polysome sequencing<br>(ref. 21)|||||||||||||||||||Mean protein-<br>to-RNA (ref. 25)|||||||||||||||||||||||Mean protein-to-RNA<br>(ref. 32)||||||||||||||||||||||||||||||||||||||||||||||||≤0||||||0.5||||||1.0||||



**Fig. 1 | Integrative analysis of thousands of human and mouse ribosomal profiling datasets measuring TE. a** , Schematic representation showing the workflow of transcriptome-wide TE calculations for the human and mouse, using paired RNA-seq and ribosome profiling datasets. **b** , Heatmap of Spearman correlation coefficients comparing TEs derived from each pair of 78 human cell types. Cell types are clustered using hierarchical clustering. Right: barplots show quality control data for the human cell type shown in each row. iPSC, induced 

pluripotent stem cells; HCC, hepatocellular carcinoma; OSCC, oral squamous cell carcinoma; HSPC, hematopoietic stem and progenitor cells; hESC, human embryonic stem cells; HMECs, human mammary epithelial cells. **c** , Comparison of mean TEs (that is, averaged across human cell types) for mRNAs derived from this study relative to alternative measurements of translational output measured in prior studies[21][,][25][,][32] . The Pearson ( _r_ ) and Spearman ( _ρ_ ) correlation coefficients between each pair of measurements are also shown. 

Nature Biotechnology 

**Article** 

https://doi.org/10.1038/s41587-025-02712-x 

**==> picture [521 x 368] intentionally omitted <==**

**----- Start of picture text -----**<br>
a 0.8 2.4 × 10–4 NS 7.6 × 10–10 d log10 of CDS size<br>0.7 3.1 × 105.5 × 10–7 1.9 × 10–3 –2 NS NS NS CCC (P)AUGS<br>NS Nucleotide % of U in 3′ UTR<br>0.60.5 1.2 × 10–9 NS 2.9 × 10–10 log10 of 3′ UTR sizeAAA (K)H 0.1<br>0.4 9.9 × 10–6 log10 of 5′ UTR sizeAAG (K) 0<br>0.3 log10 of transcript sizeC −0.1<br>Feature set included K −0.2<br>0.2 GGC<br>Length R −0.3<br>UTR nt frequency GAU (D)<br>Codon frequency GGU (G)P −0.4<br>Amino acid frequency AGC (S)<br>5′ UTR 3-mer frequency AGG (R)<br>Structure 0 1 2 3 4<br>BiochemicalOther log10(Mean importance)<br>Length UTR nt frequency Codon frequency<br>Amino acid frequency 5′ UTR 3-mer frequency<br>b c e<br>log10 of CDS size<br>AUG<br>r [2]  = 0.61 r [2]  = 0.55 S<br>3 r  = 0.78 3 r  = 0.74 log10 of transcript size<br>2 ρ  = 0.78 2 ρ  = 0.75 log10 of 3′ UTR sizeRK 0.1<br>1 1 H<br>0 0 lognt% of U in 3′ UTR10 of 5′ UTR sizeAAG (K) 0<br>−1 −1 GAU (D)AUU (I) −0.1<br>−2 −2 AGG (R)I −0.2<br>L<br>−1 −0.5 0 0.5 1 1.5 2 −0.5 0 0.5 1 1.5 2 AGC (S)<br>GGC<br>CV fitted prediction (human) CV fitted prediction (mouse) P<br>C<br>0 1 2 3<br>log10(Mean importance)<br>ρ<br>2 on held-out fold r<br>Mean Spearman<br>ρ<br>Mean TE (human) Mean TE (mouse)<br>Mean Spearman<br>**----- End of picture text -----**<br>


**Fig. 2 | A classical ML approach to predict mammalian TEs from mRNA sequence. a** , UpSet plot showing the _r_[2] measured on ten held-out CV folds of LGBM models that predict the mean TE across human cell types using various feature sets ( _n_ = 10,242 total genes among the tenfold). Colored feature sets are indicative of those that contributed to the optimal sequence-only model. Median _r_[2] and statistically significant differences in performance between pairs of models are indicated. _P_ values were calculated using one-sided, paired _t_ tests adjusted with a Bonferroni correction. NS, nonsignificant _p_ values. All additional feature sets considered, but that did not have a significant improvement on performance, are labeled as ‘other’. **b** , **c** , Scatter plots comparing the predicted 

and observed mean TEs, averaged across cell types, for both the human ( **b** ) and mouse ( **c** ). The _r_[2] , Pearson ( _r_ ) and Spearman ( _ρ_ ) correlation coefficients, integrating the results across ten CV folds, are also shown. **d** , **e** , Importance of the features used by the optimal sequence-only model (shown as a red bar in **a** for both the human ( **d** ) and mouse ( **e** )). For a given feature, importance was measured as the sum total information gain across all splits using the feature, averaged across all folds. The colors of the bars correspond to the mean Spearman _ρ_ , averaging _ρ_ values between the features and TE values from each cell type. Feature names are colored according to the feature set to which they belong. 

To identify which feature sets usefully contributed to the prediction of mean TE across all human cell types, we used an iterative method that compared the cross-validated (CV) performance of a light gradient-boosting machine (LGBM) model trained with a specific feature set to one trained without it. If the model including the feature set performed statistically significantly better on ten held-out data folds than the model without it, that feature set was deemed useful (Methods). The feature sets found to be useful include the following: (1) regional and total sequence lengths, (2) UTR nucleotide frequencies, (3) codon frequencies, (4) amino acid frequencies and (5) the 3-mer frequencies of the 5′ UTR (Fig. 2a). All remaining feature sets did not further contribute to TE prediction (‘other’ in Fig. 2a), including secondary structure features, in contrast to prior findings[45] . 

Given this set of selected features, we compared the following three additional ML approaches to assess their relative performance: lasso, elastic net and random forest. We confirmed that LGBM performed the best (Supplementary Fig. 3a). We then trained LGBM models on all 78 human and 68 mouse cell types. The correlation between the 

mean TE and average over the predictions of each cell type was _r_ = 0.78 for human and _r_ = 0.74 for mouse (Fig. 2b,c). The _r_[2] (averaged across the held-out folds) for predicting the mean TE across cell types was 0.61 and 0.55 for the human and mouse, respectively (Fig. 2b,c). Cell types with poorer data quality, such as a lower fraction of detectable genes, generally led to models with inferior performance (Supplementary Fig. 4). Although the hand-crafted feature sets could not easily include positional information, the regression models were still able to achieve impressive performance. We benchmarked our human LGBM model against two prior models, both of which consider only 5′ UTR information and were trained on HEK293T data. We found that Optimus[14] achieved fourfold to sixfold inferior results ( _r_[2] = 0.12 on HEK293T TE; _r_[2] = 0.10 on mean TE) relative to LGBM; similarly, the FramePool[16] model also achieved twofold to fourfold inferior results ( _r_[2] = 0.18 on HEK293T TE; _r_[2] = 0.17 on mean TE; Supplementary Fig. 3b–e). 

Next, we sought to identify the relative importance of individual features for our optimal LGBM model. Several of the top-ranked features were consistent with those reported in the literature (Fig. 2d,e). 

Nature Biotechnology 

**Article** 

https://doi.org/10.1038/s41587-025-02712-x 

For instance, both the human and mouse models capture (1) the known negative correlation between TE and both total mRNA sequence length and CDS length[24][,][58][–][61] , detected in polysome sequencing and PTR data as well (Supplementary Fig. 5a); (2) the known importance of AUG (often associated with upstream ORFs (uORFs)) and GGC trinucleotides in the 5′ UTR[62][–][64] ; and (3) to the best of our knowledge, the previously unknown positive correlations of codons AAG (lysine) and GAU (aspartic acid) as well as the negative correlations of codons AGG (arginine) and AGC (serine). Overall, the mean feature importance across cell lines was highly correlated between the human and mouse ( _r_ = 0.95, _ρ_ = 0.95; Supplementary Fig. 5b). Taken together, these results demonstrate the robust predictive power of specific sequence-encoded features on mammalian TE, underscoring the influence of nucleotide composition and sequence length across different cell types. 

## **A deep neural network to predict TE from mRNA sequence** 

Given that deep-learning-based approaches can capture positionally aware contributions of sequence features and reveal degenerate motifs that are arduous to consider in classical ML models, we compared the performance of deep-learning models on the aforementioned tasks. Specifically, we trained multitask, deep convolutional neural networks to simultaneously predict TEs in all cell types examined. The input to our models consisted of a one-hot encoding of the mRNA sequence (up to a maximum of 13,318 nucleotides (nt)), along with binary variables indicating the first reading frame of a codon for each nucleotide; the output layer consisted of multitask predictions for the TEs of either 78 human or 68 mouse cell types (Fig. 3a). 

We first repurposed a hybrid convolutional and recurrent deep neural network architecture (Saluki) designed to predict mRNA stability[7] , removing the splice site channel. In addition, we trained a new model named RiboNN, in which we removed the gated recurrent unit layer in Saluki but increased the number of convolution/max-pooling blocks from six to ten to further compress mRNA sequence length by ~1,000-fold (Fig. 3a and Extended Data Fig. 2). A hyperparameter search testing a different number of such blocks and different batch sizes showed no statistical differences in performance relative to the hyperparameters we selected (Supplementary Fig. 6). To facilitate the learning of important features (for example, Kozak sequence) near the start codon, we fixed the start codon position in the input by aligning the mRNA sequences at the start codon. To accommodate the variability in mRNA sequence length, both the 5′ and 3′ ends of mRNAs shorter than 13,318 nt were padded with Ns (Fig. 3a). RiboNN achieved an _r_[2] (averaged across held-out folds) of 0.62 for predicting the mean TE across the human cell types. As observed previously for LGBM models, the _r_[2] degraded for cell types with poorer data quality (Extended Data Fig. 3). Sequence homology among intraspecies paralogs did not drastically inflate the results, because removing mRNAs in the test that 

**Fig. 3 | Performance and interpretation of deep learning models predicting mammalian TEs from mRNA sequence. a** , Architecture of RiboNN, a deep multitask convolutional neural network trained to predict TEs of mRNAs in numerous cell types from an input of the mRNA sequence and an encoding of the first frame of each codon. **b** , **c** , Performance of RiboNN in predicting human ( **b** ) and mouse ( **c** ) mean TEs, averaged across cell types. The _r_[2] , Pearson ( _r_ ) and Spearman ( _ρ_ ) correlation coefficients, integrating the results across ten CV folds, are also shown. **d** , Comparison of different model training strategies for predicting TEs in individual cell types using _r_[2] measured on ten held-out CV folds ( _n_ = 10,242 total genes among the tenfold). The following approaches were examined: LGBM trained on a single task, RiboNN trained in either a multitask or single-task setting and RiboNN trained in a multitask setting but then fine-tuned on a single task (that is, a transfer learning approach). The center of the boxes corresponds to the median (the 50th percentile). The lower and upper hinges correspond to the first and third quartiles (the 25th and 75th percentiles). The upper whisker extends from the hinge to the largest value no further than 1.5× interquartile range (IQR; or distance between the first and third quartiles) 

were highly homologous sequences to those in the training set led to highly similar _r_[2] values (Supplementary Fig. 7). The performance of the modified Saluki and RiboNN models was similar across cell types, with RiboNN slightly outperforming the modified Saluki ( _P_ = 2.9 × 10[−10] , paired Wilcoxon signed-rank test; Extended Data Fig. 3). Moreover, deleting the codon labels or fixing the mRNA sequences at the 5′ end (that is, rather than the start codon) each resulted in significantly lower _r_[2] in most cell types ( _P_ < 2.2 × 10[−16] for both paired Wilcoxon signed-rank tests; Extended Data Fig. 3). 

We independently trained RiboNN to predict TEs in 68 mouse - cell types. Like the human models, the mouse model exhibited vari able performance among cell types, in a manner dependent on data quality. Overall, RiboNN achieved _r_[2] (averaged across held-out folds) of 0.61 for predicting the mean TE across mouse cell types (Extended Data Fig. 4a). The mouse and human RiboNN models worked almost as well when generating predictions across species as within species, suggesting an evolutionary conservation of the principles learned (Extended Data Fig. 4b,c). This performance could not be explained merely due to the interspecies training on orthologous sequences, because the sequence homology between mRNA pairs across species was typically weak (that is, <50%), and the variance in prediction errors for mRNAs with the highest homology was akin to those with low homology (Extended Data Fig. 4d,e). The final human and mouse models displayed _r_[2] of 0.62 and 0.61, respectively, in predicting mean TEs averaged across cell types (Fig. 3b,c), suggesting that RiboNN learned principles of translational regulation for endogenous mRNAs. Reinforcing our prior results (Fig. 2a), considering a set of RNA structural motifs alongside our human RiboNN model did not significantly enhance its performance relative to RiboNN alone (Supplementary Fig. 8a,b). However, a weak but detectable signal was apparent for RNA G-quadruplexes (RG4s) as a structural motif that could further explain the data (Supplementary Fig. 8c), opening the possibility that RiboNN may not comprehensively capture the effect of all such motifs. 

The availability of TEs measured in various cell types provided the possibility of testing multiple modeling strategies to improve TE prediction for specific cell types. To further improve model performance, we compared single-task models and multitask models fine-tuned to a single task (that is, a transfer learning approach) on 12 randomly selected cell types exhibiting a wide distribution of _r_[2] values (Supplementary Tables 3 and 4). Interestingly, single-task RiboNN models outperformed the multitask model for most of the cell types but were, in turn, outperformed by multitask models fine tuned to a single task (Fig. 3d). These results highlight the power of transfer learning as an effective strategy to enable information sharing between models. - Although RiboNN and LGBM displayed comparable prediction per formance, RiboNN nevertheless has distinct advantages with respect to its convenient application for transcriptome-wide TE prediction, 

from the hinge. The lower whisker extends from the hinge to the smallest value at most 1.5× IQR of the hinge. Data beyond the end of the whiskers are plotted individually. **e** , Metagene plot summarizing the absolute value of attribution scores, averaging across all mRNAs, for percentiles along the 5′ UTR, CDS and 3′ UTR. mRNAs were grouped into one of four equally sized bins according to their mean TE. **f** , Insertional analysis of 16 dinucleotides and the AUG motif. Motifs were inserted into each of 100 equally spaced positional bins along the 5′ UTR, CDS and 3′ UTRs of each mRNA. Indicated is the average predicted change in TE for each bin plotted along a metagene. **g** , Same as **f** , except it performs analysis for 61 codons (excluding the 3 stop codons) inserted into the first reading frame along the length of the CDS. **h** – **k** , Scatter plots showing the relationship between the codon influence (that is, the predicted effect size of each inserted codon, averaged across all positional bins) from the human RiboNN model with that of the mouse model ( **h** ), mean codon stability coefficients[49] ( **i** ), A-site ribosome occupancy scores[69] ( **j** ) and tRNA abundances[70] ( **k** ). Pearson ( _r_ ) and Spearman ( _ρ_ ) correlation coefficients are also shown. 

Nature Biotechnology 

**Article** 

https://doi.org/10.1038/s41587-025-02712-x 

circumventing the need to precompute features and enabling a more computationally efficient path toward the inference of genetic variant effects. Furthermore, evaluating the features that contribute to RiboNN’s success in predicting TE may uncover new principles of translational control that may have otherwise been overlooked. 

To interpret the principles learned by RiboNN, we tested its predictive behavior in different contexts. Saliency maps are commonly used 

to explain deep learning model predictions by highlighting the input variables that contribute most toward the predicted label[65][,][66] . First, for each nucleotide of every human mRNA, we calculated attribution scores contributing to the prediction of mean TE across all the cell types, multiplying these with the one-hot encoding of each mRNA sequence to evaluate the predicted contribution of the input nucleotides. Averaging across all mRNAs, we generated a metagene plot using 

**==> picture [522 x 601] intentionally omitted <==**

**----- Start of picture text -----**<br>
a b r [2]  = 0.62<br>3 r  = 0.79<br>position of first reading frame of each codon,Input one-hot encoded mRNA sequence and 2 ρ  = 0.79<br>aligned at start codon 1<br>0 nt 13,318 nt<br>0<br>5′ UTR ORF 3′ UTR N padding −1<br>−2<br>NCGAUG...UAACGN −0.5 0 0.5 1.0 1.5<br>A . . .... CV fitted prediction (human)<br>GC . . . . . ....... ......... .. . c 3 rr [2]  = 0.78 = 0.61<br>U ... . .. 2 ρ  = 0.78<br>Frame 1 . . . RiboNN, a deep convolutional neural network<br>to predict translation efficiency 1<br>0<br>d LGBM Multitask Single task Multitask + single task fine-tuning −1<br>−2<br>−0.5 0 0.5 1.0 1.5<br>0.70<br>CV fitted prediction (mouse)<br>0.60 e f 0.02 UU<br>AA<br>0.50 65 LowVery lowHighMedium 0.01 UACGCC<br>GG<br>0.40 4 AUG<br>0<br>0.30 3<br>2<br>0.20 −0.01<br>1<br>0<br>−0.02<br>5′ UTR ORF 3′ UTR 5′ UTR ORF 3′ UTR<br>g h i<br>r  = 0.95 0.15 r  = 0.76<br>0.01 5 ρ  = 0.95 ρ  = 0.76<br>GCU 0.10<br>GGU<br>GAU 0 0.05<br>0 AAC<br>AGA 0<br>UUA<br>UCAAGG −5 −0.05<br>−0.01 −0.10<br>−0.02 ORF −5 0 5 −5 0 5<br>RiboNN mean codon influence RiboNN mean codon influence<br>(×10 [−3] ), human (×10 [−3] )<br>j k<br>r  = 0.42<br>6<br>r  = −0.27 5.5 ρ  = 0.44<br>5 ρ  = −0.48 5.0<br>4 4.5<br>4.0<br>3<br>3.5<br>2<br>3.0<br>1<br>2.5<br>−5 0 5 −5 0 5<br>RiboNN mean codon RiboNN mean codon<br>influence (×10 [−3] ) influence (×10 [−3] )<br>× 10 blocks<br>64 × 5 × 5 1D convolutions64 × 64 × 5 1D convolutions1D max pooling (stride 2)Fully connected (576 neurons)Fully connected (64 neurons)Output translationefficiency<br>(number × height × width of kernels) (78 cell types)<br>HMECs T47DOSCCHeLa S3H1 hESCH9 hESCHCC adjacentNeuronsHCC tumorHSPCsKidneyMuscle tissue<br>)<br>(<br>Mean TE (human)<br>Mean TE (mouse)<br>−3<br>TE<br>∆<br>2 on held-out fold r<br>Predicted<br>Absolute (attribution score) ×10<br>), mouse<br>TE −3<br>∆<br>Predicted  RiboNN mean codon influence (×10 Mean codon stabilitycoefficient (ref. 49)<br>(ref. 70)<br>A-site ribosome treated (ref. 69) tRNA abundance<br>occupancy, CHX/TIG-<br>**----- End of picture text -----**<br>


Nature Biotechnology 

**Article** 

https://doi.org/10.1038/s41587-025-02712-x 

these scores, evaluating the attributed effect size (that is, absolute value) of each position along the length of each functional region of mRNA (Fig. 3e and Extended Data Fig. 5a). mRNAs were grouped into one of four equally sized bins according to their measured mean TE (high, medium, low and very low). This analysis revealed that 5′ UTR sequences and CDS incorporate the greatest per-nucleotide information density (~67% and 31%, respectively) in predicting translational output, followed by the 3′ UTR having the least contribution (2%). Taking into consideration the average length of each functional region, our model predicted a total global contribution of 22%, 73% and 5% for the 5′ UTR, CDS and 3′ UTR, respectively. In addition, RiboNN learned position-specific contributions to TE prediction. Specifically, the identity of the first ten codons demonstrated an approximately twofold greater impact compared to codons positioned toward the middle of the ORF (70–80 amino acids) in both human and mouse (Extended Data Fig. 5a). These general observations were consistent for the mouse, which exhibited a 67%, 31% and 2% per-nucleotide information density and 23%, 73% and 4% total global contribution for the 5′ UTR, CDS and 3′ UTR, respectively (Extended Data Fig. 5b). The positional importance of the early coding region was similarly greater in mice (Extended Data Fig. 5c), suggestive of an evolutionarily conserved principle among mammalian species. 

We further examined our attribution scores using TF-MoDIScolite[67] to identify the most significant motifs associated with TE prediction for both human and mouse RiboNN models. Our analysis revealed that short, degenerate motifs, including CC, GG, CG and AUGs upstream and downstream of the main ORF, are predictive of translation output (Extended Data Fig. 5d,e). Inspired by this finding, we performed an insertional analysis of all 16 dinucleotides and AUG to evaluate the model’s behavior upon inserting each of these short motifs along the full length of each mRNA. We observed varying influences on TE among different motifs and across different functional regions of mRNA for the same motif. Insertion of AUG and GG in the 5′ UTR demonstrated the strongest negative effect on TE prediction for both human and mouse models, while UU, AA and UA exhibited the strongest positive effect (Fig. 3f and Supplementary Fig. 9a). Notably, the impact of upstream AUG (uAUG) on TE became increasingly negative as it approached the start codon, whereas CG showed a progressively positive effect. Albeit smaller in magnitude, most of the effects seemed to be maintained in the 3′ UTR, especially for regions proximal to the stop codon, suggestive of a position-dependent modulatory role for downstream AUGs and other dinucleotides. Taken together, these results establish that RiboNN captures the positional effects of nucleotide compositions along the entirety of the mRNA. 

mRNAs with high TE are typically enriched for optimal codons[18][,][68] . To ascertain whether RiboNN has also learned this property, we reiterated our insertional analysis using 61 codons (excluding the three stop codons) inserted into the first reading frame along the length of each ORF. Similar to our previous findings, the model attributed different effect sizes to codons depending on their position along the ORF, with the greatest predicted effects occurring near the start codon (Fig. 3g and Supplementary Fig. 9b). GCU (alanine), GGU (glycine), GAU (aspartic acid) and AAC (asparagine) exhibited the strongest positive effects on TE; conversely, AGG, AGA (arginine), UCA (serine) and UUA (leucine) showed the most negative impact[44] . 

Based on the insertional analysis, we calculated the mean codon influence (that is, across the ORF) on TE for each of the 61 nonstop codons and observed a strong correlation between the scores derived from human and mouse RiboNN models ( _r_ = 0.95, _ρ_ = 0.95; Fig. 3h), indicating evolutionary conservation of predicted codon function on TE and the models’ ability to learn these reproducibly from completely independent datasets. Given the close link between codon usage and other aspects of RNA metabolism, we compared the correlation of RiboNN-based codon influence scores with several other metrics. We observed a strong positive correlation with mean codon stability 

coefficients[49] , which measure the association between codons and mRNA stability (Fig. 3i); a moderate negative correlation to propensity of ribosomes to have open A-sites[69] , which is indicative of ribosomes in the pre-accommodation state and hence slower elongation (Fig. 3j); and a moderate positive correlation with tRNA abundance[70] , which measures the availability of the cognate tRNA in the cellular pool (Fig. 3k). The correlations persisted when the scores of codons encoding the same amino acid were averaged, although no obvious trend existed with respect to hydropathy or charge of the amino acid (Extended Data Fig. 6). These findings underscore the complex interplay of multiple mechanisms that determine the fate of mRNAs in protein production. 

## **Applications to therapeutic mRNA and genetic variants** 

Given RiboNN’s strong performance in predicting TE for endogenous mRNAs, we assessed its ability to generalize to orthogonal measures of - TE and predict the impact of mRNA sequence variants on TE. Mean ribo some load, measured via polysome profiling, serves as an alternative metric of the translation rate of specific mRNAs, whether endogenous or therapeutic. Unlike ribosome profiling, mean ribosome load can differentiate translation differences between multiple RNA transcript isoforms of a given gene[21][,][71][,][72] . RiboNN, which was modeled on the full length of mRNAs, can be easily adapted to predict such isoform-specific TEs. The HEK293T RiboNN model demonstrated _r_[2] = 0.34 and _r_[2] = 0.69 between predicted TEs and mean ribosome loads measured for endogenous transcripts, which is within the realm of the reproducibility of measurement between labs ( _r_ = 0.73; Fig. 4a). Moreover, RiboNN could partially predict differences in mean ribosome load among pairs of transcript isoforms for the same gene, as measured by polysome profiling[21] ( _r_ = 0.41; Supplementary Fig. 10a). These results indicate that our model effectively captured the relationships between isoform diversity and translational regulation. 

In addition to endogenous mRNAs, polysome profiling has been used to measure translation from reporter constructs and base-modified mRNAs, as these can substantially influence protein output[73] . We next tested RiboNN’s ability to predict mean ribosome load in a massively parallel reporter assay dataset that assessed the function of thousands of 5′ UTRs in parallel[14] . Although RiboNN was never trained on polysome profiling or reporter data, its predicted TEs were still associated with mean ribosome load, achieving an _r_[2] of 0.14–0.15 for reporter mRNAs without modified bases and an _r_[2] of 0.09–0.10 for reporter mRNAs with either Ψ-modified or N1-methylpseudouridine (m[1] Ψ)-modified nucleotides (Supplementary Fig. 10b–d). Its poorer performance relative to Optimus[14] and FramePool[16] was not surprising given that the latter two were trained directly on these datasets. Thus, to more fairly benchmark RiboNN against these models, we benchmarked all three on a third-party dataset that measured ribosome recruitment scores for mRNAs with m[1] Ψ-modified 5′ UTRs linked to different ORFs[63] . RiboNN was weakly predictive of this data ( _r_[2] = 0.17 for 5′ UTRs linked to EGFP; _r_[2] = 0.19 for 5′ UTRs linked to endogenous ORFs; Supplementary Fig. 11a,b). Leveraging the paired measurement of endogenous ORF and EGFP, we observed _r_[2] = 0.11 between changes in TE and changes in ribosome recruitment scores resulting from swapping the ORFs (Supplementary Fig. 11c). In contrast, prior 5′ UTR-based models could not predict differences among 5′ UTRs linked to different ORFs. Depending on the ORFs tested, Optimus[14] performed twofold to sevenfold worse ( _r_[2] = 0.08 on EGFP ORF; _r_[2] = 0.03 on endogenous ORFs) than RiboNN; likewise, FramePool[16] performed twofold to fivefold worse ( _r_[2] = 0.08 on EGFP ORF; _r_[2] = 0.04 on endogenous ORFs; Supplementary Fig. 11d–g). Given the limited predictive power of all three models, we examined whether fine-tuning our RiboNN model on these data could improve performance (that is, via transfer learning). Indeed, fine-tuning improved performance by twofold to threefold relative to the original model ( _r_[2] = 0.49 for 5′ UTRs linked to EGFP; _r_[2] = 0.50 for 5′ UTRs linked to endogenous ORFs; _r_[2] = 0.28 for predicting ORF-dependent 5′ UTR effects; Fig. 4b–d). These improvements could 

Nature Biotechnology 

**Article** 

https://doi.org/10.1038/s41587-025-02712-x 

**==> picture [520 x 555] intentionally omitted <==**

**----- Start of picture text -----**<br>
a b c d<br>4<br>4 4 2<br>1.0 2 2 0<br>0.8 0 0<br>0.6 −2 r 2 = 0.49 −2 r 2 = 0.50 −2 r 2 = 0.28<br>0.4 r  = 0.70 −4 r  = 0.71 −4 r  = 0.53<br>0.2 −4 ρ  = 0.69 ρ  = 0.71 ρ  = 0.51<br>0 −1 0 1 2 −1 0 1 2 −1 0 1 2<br>r  = 0.58;  ρ  = 0.54 CV fitted prediction CV fitted prediction Predicted ∆(ribosome<br>10 (fine-tuned RiboNN) (fine-tuned RiboNN) recruitment score)<br>e<br>0<br>0.04 0.08<br>–10 r 2 = 0.34 0.03 0.06<br>r  = 0.83;  ρ  = 0.80 r  = 0.73;  ρ  = 0.70 0.02 0.04<br>–4<br>0.01 0.02<br>–6<br>0 0<br>–8<br>–10 r 2 = 0.69<br>–1 0 1 2 –10 0 10 –10 –8 –6 –4<br>CV fitted Polysome Polysome<br>prediction sequencing sequencing<br>(HEK293T)   (ref. 21) (ref. 111)<br>f uAUG loss<br>0.01<br>0<br>0.02<br>0.01 Gain<br>Loss<br>0<br>A 0.02<br>C<br>0<br>G<br>U −0.02<br>200 400 600 800 1,000 1,200<br>MORC2  5′ UTR (1,364 nt)<br>g<br>0.03<br>0.02<br>0.01<br>0<br>0.06<br>0.04<br>Gain<br>0.02 Loss<br>0<br>A 0.05<br>C 0<br>G<br>U −0.05<br>–34G>T: decreased TE 10 20 30<br>CDKN2A  5′ UTR (39 nt)<br>uORF createdOut-of-frame oORFCDS elongatedDistance to CDS < 50Distance to CDS ≥ 50 Kozak weakKozak moderateKozak strong<br>EGFP ORF)<br>score, EGFP ORF Ribosome recruitment score, (endogenous −<br>CV fitted prediction (HEK293T) Ribosome recruitment Ribosome recruitment score, endogenous ORF<br>(ref. 21)<br>Polysome sequencing Absolute TE)∆<br>MAPS score<br>(predicted<br>Polysome sequencing (ref. 111)<br>TE<br>∆<br>Predicted<br>TE<br>∆<br>Predicted<br>**----- End of picture text -----**<br>


**Fig. 4 | RiboNN predicts the impact of RNA modifications, genetic variants and reporter constructs on translation. a** , Comparison of HEK293T-predicted TEs relative to mean ribosome load as measured by polysome profiling[21][,][111] . **b** – **d** , Performance of RiboNN fine-tuned to predict the ribosomal recruitment score (that is, association of the 80S ribosomal subunit) to a panel of m[1] Ψ- modified 5′ UTRs linked to enhanced green fluorescent protein (EGFP) ( **b** ), their corresponding endogenous ORFs ( **c** ) or the paired difference between the endogenous and EGFP ORF ( **d** )[63] . The Pearson ( _r_ ) and Spearman ( _ρ_ ) correlation coefficients between each pair of measurements are also shown. **e** , Relationship between the observed strength of negative selection of uAUG-associated point mutations, as measured by the mutability-adjusted proportion of singletons score[74] , and the RiboNN-predicted effect size. uAUG mutations were binned 

into categories based on the type of ORF created, distance to CDS start position and association to Kozak consensus sequences of varying strength[74] . The dot or star indicates the mean value for each group. Error bars represent confidence intervals calculated using bootstrapping[74] (Methods). **f** , **g** , In silico mutagenesis results of two 5′ UTR regions of _MORC2_ ( **f** ) and _CDKN2A_ ( **g** ). ‘Gain’ alludes to a predicted increase in TE for the mutation, while ‘loss’ refers to the opposite. Plotted are the sequence logo of the wild-type sequence, with nucleotide height proportional to the average predicted gain in TE (top row); the maximum predicted gain or loss across all possible mutations at each position (middle row); or a heatmap of all predicted TE changes for all possible mutations (bottom row). Positions of wild-type uAUG are highlighted in purple at the top. The known disease-associated variant is boxed. 

Nature Biotechnology 

**Article** 

https://doi.org/10.1038/s41587-025-02712-x 

not be explained by merely retraining RiboNN from scratch, illustrating the power of transfer learning in this context (Supplementary Fig. 11h). Collectively, these findings underscore RiboNN’s ability to integrate information from both 5′ UTR and ORF regions while predicting the translational regulation of therapeutically relevant mRNA. 

Using the entire mRNA sequence enables the examination of how differences in sequence, including disease-associated variants, influence TE at single-nucleotide resolution. Given that 5′-UTR variants that generate or disrupt uORFs can lead to disease and are key _cis_ -regulators of tissue-specific translation[74] , we first assessed RiboNN’s ability to predict the impact of uAUG-associated point mutations. The RiboNN-predicted effect size had a strong association with the strength of negative selection, as indicated by the mutability-adjusted proportion of singletons score[74] (Fig. 4e). Variants creating uAUGs that result in overlapping ORFs (oORFs) or elongated CDSs exhibited a substantially higher impact on the TE of downstream protein-coding genes; moreover, uAUGs generated within 50 nt of the CDS had a greater effect size than those created further upstream (Fig. 4e). The effect size is slightly elevated if uAUG-creating variants arise in the context of strong Kozak consensus sequences relative to moderate or weak ones (Fig. 4e). These findings reveal that RiboNN learned positional and contextual features of uAUGs, both in function and evolutionary constraint. 

Next, we conducted in silico mutagenesis on the 5′ UTR regions of several disease-associated genes. _MORC2_ , a gene implicated in Charcot–Marie–Tooth disease[75] , has a long 5′ UTR region with a large number of uAUGs. Reinforcing earlier results (Fig. 4e), RiboNN predicted that loss-of-function mutations in CDS-proximal uAUGs would have a greater effect size relative to distal uAUGs (Fig. 4f). For the gene _RDH12_ , associated with inherited retinal disease, RiboNN successfully predicted the negative impact of a uAUG-creating SNP (−123 C>T), which had been experimentally validated to reduce translation[76] (Extended Data Fig. 7a). Additionally, the gene _CDKN2A_ has a reported G>T mutation at base −34 in its 5′ UTR that creates a uAUG reported to decrease translation, leading to predisposition to melanoma[77] . RiboNN consistently predicted decreased TE for this variant (Fig. 4g). The ability of RiboNN to correctly predict the impact of TE of variants extended beyond those associated with uAUGs. For example, the SNPs −127 C>T and −9 G>A in the 5′ UTR of the _ENG_ gene, associated with hereditary hemorrhagic telangiectasia, have been reported to reduce the expression levels of _ENG_[78] , consistent with the decreased TE predicted by RiboNN (Extended Data Fig. 7b). For _FGF13_ , a gene associated with congenital intellectual disability, the −32 C>G mutation reduces translation[79] . RiboNN also predicted a negative effect of this SNP on TE and indicated that a C>A mutation at the same position might have an even greater impact on TE (Extended Data Fig. 7c). However, for SNP −94 G>A in _BCL2L13_ , RiboNN predicted an increase in TE, contrary to the reported decrease in protein expression[80] (Extended Data Fig. 8). Finally, we evaluated five cancer-associated 5′ UTR mutations in genes intersecting our gene set, which were previously implicated in prostate cancer using luciferase assays[81] . Of these, four of five mutations ( _ADAM32_ (−61 C>T), _NUMA1_ (−36 G>T), _QARS_ (−14 C>T) and _AKT3_ (−75 G>A)) showed the same predicted direction of TE change as the experimental measurements (Extended Data Figs. 9–10). Interestingly, most of these mutations did not generate a uAUG, demonstrating the model’s ability to predict TE changes driven by mechanisms beyond uAUG creation. Collectively, these results suggest that RiboNN could offer an additional form of evidence to infer the regulatory impact of SNPs on disease-associated genes. 

## **Stability, translation and localization: a common language** 

Given the strong positive correlation between the RiboNN’s mean codon influence on TE and the previously estimated codon influence on mRNA stability (Fig. 3i), we further assessed the relationship between TE and mRNA stability. Indeed, both the predicted and experimentally measured mean TE, as well as mRNA stability from a previous 

study[7] were positively correlated in humans and mice ( _r_ > 0.31, _ρ_ > 0.32; Fig. 5a and Supplementary Fig. 12). Similar patterns were also observed between mRNA stability, polysome profiling and PTR data, except for the PTR dataset[32] previously observed to be an outlier (Supplementary Fig. 12a and Fig. 1c). Consistent with the predicted underlying role of codons influencing both TE and stability, mean TE (as predicted by RiboNN) was positively correlated with mRNA stability ( _r_ = 0.38, _ρ_ = 0.36; Fig. 5b); conversely, mRNA stability (as predicted by Saluki[7] was positively correlated with TE ( _r_ = 0.40, _ρ_ = 0.40; Fig. 5c). Taken together, these results suggest an interconnectedness between mRNA stability and translational regulation that can be learned by sequence-based ML models from diverse and independent datasets. 

mRNAs localized to certain subcellular compartments, such as the endoplasmic reticulum (ER) membrane, tend to be differentially translated[82][,][83] . We sought to evaluate these findings in the context of our predictive model, assessing both TEs and their associated residuals (mean TE − predicted mean TE) for mRNAs localizing to different compartments. For mRNAs encoding nonmembrane (excluding secreted) proteins, we observed a substantially higher residual TE for ER-enriched mRNAs; additionally, cytosolically enriched mRNAs exhibited a higher TE, although this signal was largely explained by the model (Fig. 5d). When considering mRNAs encoding both nonmembrane and membrane or secretory proteins, a higher TE was observed for ER-enriched mRNAs ( _P_ < 0.01). This is consistent with the result that mRNAs encoding membrane or secreted proteins tended to have higher TE, even for those lacking a signal peptide sequence (Fig. 5e). Nevertheless, membrane/secreted proteins harboring a signal peptide possessed a strongly positive residual on average (Fig. 5e), indicating that RiboNN was unable to model the association between signal peptides and TE. This was unsurprising as the model was trained on ~10K mRNA sequences, and the number of mRNA sequences encoding signal peptides is combinatorially explosive. 

Given past work finding a relationship between mRNA stability and localization[18] , we evaluated whether unexplained variation in TE from RiboNN’s predictions could also be linked to mRNA localization. Because less stable mRNAs tend to be translationally repressed and enriched in mRNA processing bodies[84] (P-bodies), we expected that mRNAs enriched in P-bodies to have lower mean TE compared to other mRNAs. This indeed appeared to be the case (Fig. 5f); however, there was no difference in the residual between mRNAs enriched in P-bodies (‘PB[+] ’) and others (‘none’), indicating that the model already learned that mRNAs enriched for localization to P-bodies were associated with differential TE (Fig. 5f). Collectively, our results thereby establish a common language governing mRNA decay, translational regulation and subcellular localization. 

## **Discussion** 

In this study, we developed deep learning models that use entire mRNA sequences to predict TE. These models were trained using data synthesized from thousands of ribosome profiling and matched RNA-seq experiments across >140 human and mouse cell types. Our models explain over 70% of the variation in TE in specific cell lines, achieving a mean _r_[2] across cell types of 0.62. This represents a 1.3- to 4.4-fold performance improvement relative to previously developed models in mammals, which achieved a maximum _r_[2] of 0.46 (range = 0.14–0.46)[16][,][26][,][27][,][85] . Furthermore, unlike earlier efforts that were limited to a few cell types, our approach enabled the development of models for a substantially larger and more diverse set of cell types. 

Recent research has primarily relied on reporter constructs to dissect regulatory elements of translation[14][,][15][,][64][,][86][,][87] . Due largely to technological limitations, such experiments use easily detectable and fixed coding regions, such as GFP, attached to variably engineered 5′ UTRs, and are typically limited to one or few cell types. Critically, these reporter constructs lack the full complement of proteins that normally accompany endogenous mRNAs throughout their lifecycle[88] , 

Nature Biotechnology 

**Article** 

https://doi.org/10.1038/s41587-025-02712-x 

**==> picture [517 x 296] intentionally omitted <==**

**----- Start of picture text -----**<br>
a b c<br>r [2]  = 0.14 r [2]  = 0.16<br>15 r  = 0.38 15 r  = 0.38 3 r  = 0.40<br>10 ρ  = 0.38 10 ρ  = 0.36 ρ  = 0.40<br>2<br>5 5<br>1<br>0 0<br>0<br>−5 −5<br>−1<br>−10 −10<br>−15 −15 −2<br>−2 −1 0 1 2 3 −0.5 0 0.5 1.0 1.5 −3 −2 −1 0 1 2<br>TE CV fitted model prediction, CV fitted model prediction,<br>RiboNN Saluki (ref. 7)<br>d 1.3 × 10–19 4.9 × 10–2 e 4.3 × 103.3 × 10–10 –4 f<br>3.1 × 10NS–26 1.4 × 103.7 × 10–8 –7 2 1 2.1 × 10NS –7 2 0.03 1.51 NS<br>2 1<br>1 0.5<br>1 0 0 0<br>0<br>0<br>−0.5<br>0 −1 −1<br>−1 −2<br>−1<br>Membrane/ Membrane/<br>secreted secreted<br>TE<br>RNA stability (ref. 7) RNA stability (ref. 7)<br>TE TE Residual<br>TE Residual<br>(TE − predicted TE)<br>Residual<br>(TE − predicted TE)<br>− + − + + +<br>(TE – predicted TE)<br>None +TG +ER +CY None +TG +ER +CY None SP SP None SP SP None PB None PB<br>**----- End of picture text -----**<br>


**Fig. 5 | Interrelationships between mRNA translation, turnover and subcellular localization. a** – **c** , Scatter plots showing the relationship between mean TE and mRNA stability[7] ( **a** ), predicted mean TE and mRNA stability ( **b** ), and predicted stability and mean TE ( **c** ). Pearson ( _r_ ) and Spearman ( _ρ_ ) correlation coefficients are also indicated. **d** – **f** , Boxplots of TE (left) and residual TE (that is, representing the difference between TE and the predicted TE, right) for mRNAs binned according to their subcellular localization. Shown are the distributions for mRNAs encoding nonmembrane (excluding secreted) proteins that are enriched in TG (TG[+] , _n_ = 1,086), rough ER (ER[+] , _n_ = 745), CY (CY[+] , _n_ = 1,299) or no apparent localization (none, _n_ = 2,754)[83] ( **d** ); membrane/secreted mRNAs either with (SP[+] , _n_ = 92) or without (SP[−] , _n_ = 289) signal peptides[120] or all others (none, 

_n_ = 9,552; **e** ); or mRNAs enriched in cytosolic P-bodies (PB[+] , _n_ = 93) or not (none, _n_ = 1,543)[84] ( **f** ). _P_ values were computed by comparing the behavior of mRNAs localized to the specified compartment relative to those not localized (that is, labeled ‘None’) using a two-sided Mann–Whitney test adjusted with a Bonferroni correction. The center of the boxes in **d** – **f** corresponds to the median (the 50th percentile). The lower and upper hinges correspond to the first and third quartiles (the 25th and 75th percentiles). The upper whisker extends from the hinge to the largest value no further than 1.5× IQR (or distance between the first and third quartiles) from the hinge. The lower whisker extends from the hinge to the smallest value at most 1.5× IQR of the hinge. Data beyond the end of the whiskers are plotted individually. 

which influences RNA metabolism[89] . Consequently, predictive models based on reporter assays offer limited insights into the translation of endogenous mRNAs, explaining less than 25% of variation in their TE[16][,][27] . In contrast, our model demonstrates superior performance in predicting the translation of endogenous mRNAs and also appears to predict the behavior of therapeutic RNAs[63] . 

Our predictive modeling approaches are particularly valuable as they provide a quantitative assessment of factors determining TE. By analyzing the position and identity of sequence elements, we were able to ascertain their relative importance in making accurate predictions. Our model highlights the dominant influence of 5′ UTRs and coding sequences in determining TE. The nucleotide compositions of 5′ UTRs heavily influenced the prediction of TE. Short, AU-rich sequences were generally associated with higher TE, whereas the impact of GC-rich sequences was negative but position-dependent. Intriguingly, recent massively parallel reporter assays conducted in both zebrafish and human cells, using different readouts to measure translation, have identified a similar pattern[63][,][64] . This concordance suggests that these particular regulatory features observed in reporter constructs are reflective of those in endogenous transcripts. 

RiboNN also learned the well-established role of uAUGs in repressing the translation of the main coding sequence[14][,][62][,][80][,][90] . Specifically, a shorter distance between the uAUG and the start codon was associated with a reduced TE of the main coding sequence, consistent with the 

depletion of uAUGs near CDS start sites[85] . Furthermore, uAUGs closer to the start codon are more likely to produce oORFs. Such oORFs, which are under more stringent selective pressure in human populations[74] , tend to inhibit the TE of the main CDS more than uORFs entirely contained within the 5′ UTR, which may allow for reinitiation following uORF translation termination[62] . 

In addition to learning the well-established role of uAUGs, our model unexpectedly predicts that downstream AUGs in 3′ UTRs reduce TE, particularly when close to the stop codon. Readthrough of stop codons can lead to C-terminal extensions, which decrease protein abundance[91] . The underlying mechanisms likely involve both proteasomal degradation[91][,][92] and reduced translation due to ribosome stalling[93][,][94] . Alternatively, downstream AUGs can be translated due to inefficient recycling of terminating ribosomes that subsequently reinitiate[95] . Although the impact of such events on the TE of the main ORF remains incompletely understood, a recent study suggested that translation of downstream ORFs can act as translational activators[96] . While our findings might appear to contradict this finding, it is conceivable that there is a distance-dependent relationship, where AUGs near stop codons are inhibitory due to their effects on recycling efficiency or readthrough, whereas ORFs positioned further downstream could have activating effects. Although our models detect specific signals in 3′ UTRs, particularly near the stop codon, overall, RiboNN predicts that 3′ UTRs generally have a minimal impact on TE. Our results do not imply 

Nature Biotechnology 

**Article** 

https://doi.org/10.1038/s41587-025-02712-x 

that 3′ UTR-dependent regulation is unimportant for specific genes[97] or particular contexts such as in early vertebrate development[98][,][99] . However, the overall contribution of 3′ UTRs to translation control is likely limited, consistent with several transcriptome-wide analyses[33][,][100] . 

A major finding from our study is the dominant influence of the coding sequence on TE predictions. Particularly, sequences proximal to the N-termini were found to be about twice as important in determining TE, a feature learned by RiboNN independently from both mouse and human datasets. Interestingly, recent work using reporter constructs and single-molecule analyses suggested that the identity of amino acids in early coding regions can affect protein synthesis efficiency, potentially through mechanisms related to translation elongation[46] . While the N-terminus-proximal codons were more important at a per-residue level, the identity of codons across the entire CDS contributed to TE predictions. Factors such as the charge of the nascent polypeptide in the exit tunnel of the ribosome[101][,][102] , the pairs of codons in the decoding center[44][,][103] and availability of charged tRNAs corresponding to specific codons[104] have all been linked to altered translation elongation. Despite these mechanisms that can alter decoding rates, there is debate over whether the average elongation rate across different mRNAs varies substantially[105][,][106] . Critically, recent studies implicate codon usage in modulating initiation efficiency through differences in ribosome decoding rates[107][,][108] . Given the importance of the entire CDS for the accuracy of RiboNN, our results suggest that both codon and amino acid compositions are critical for determining the TE of endogenous mRNAs. 

Translation elongation dynamics have emerged as an important contributor to mRNA stability as well[17][,][18][,][47][–][51] . The codon-specific effects identified by RiboNN in predicting TE closely mirror their impact on mRNA stability. For instance, the codons AGA and AGG, which were - found to exert substantial mRNA-destabilizing effects[7][,][109] , also neg atively impact TE, as inferred by RiboNN. Additionally, during the maternal-to-zygotic transition, mRNAs enriched with codons that enhance mRNA stability also show higher TE[17] . However, the relationship between translation and mRNA decay remains debated[110] , as increased TE and ribosome flux can also facilitate mRNA decay, which would predict a negative correlation between the two[111] . Specifically, slower elongation rates may result in mRNA degradation through either transiently slowed ribosomes[112][,][113] or ribosome collisions, which can activate the ribosome quality control pathway[114] . While these mechanisms have been primarily explored using reporter constructs, recent studies have also demonstrated their relevance to endogenous transcripts[115] . Detailed investigation into the translation-dependent and independent contributions to mRNA decay remains an active area of research[116] . Future studies are likely to uncover condition-specific effects on mRNA stability that vary with TE. 

A potential limitation of our work is that it solely considers the primary sequence to predict TE. In our analyses using the LGBM and RiboNN models, the inclusion of several secondary structure-related features did not enhance performance. This might be explained by several possibilities. First, the primary sequence itself is highly predictive of secondary structure, potentially capturing these influences implicitly. Second, prior results may have overstated the importance of RNA structure because they did not appropriately account for nucleotide composition[45] . Third, the list of structural motifs and features we computed, based on predicted free energy, does not accurately reflect the true secondary structures of these RNAs. Considering this last point, developing more precise secondary structure features could lead to further improvements in prediction accuracy. However, an independent analysis focused on RG4s, considered to be the most stable RNA structure that could block ribosome scanning[117] , suggested a weak but detectable translational inhibition for putative RG4-containing transcripts relative to RiboNN’s predictions. These findings would require further validation, considering the counteracting evidence that RG4s are globally unfolded in mammalian cells[56] . 

Another avenue for improvement could involve providing RiboNN with explicit knowledge of protein sequences. Including amino acid composition information improved the performance of the LGBM model, and our analyses revealed systematic bias in predicted TE for proteins harboring signal peptides. Thus, a deep learning model that accesses both nucleotide and amino acid sequences (that is, summarized protein-based information) may further enhance TE prediction. Nevertheless, because our models currently explain 62% of the variability in mean TE across a wide array of cell types, we can establish an upper bound on the impact of such features. This estimate is likely conservative, as some portion of the unexplained variance in these measurements is attributable to measurement error. 

We would also like to note that TE, as defined in our study and typically used in the literature, does not equate to the rate of protein synthesis; rather, it reflects differences in ribosome occupancy relative - to mRNA abundance. While recent work with reporter constructs sug gested that increased ribosome load may not linearly relate to protein output[111] , both our work and previous studies[34][,][118] indicate that TE is positively associated with protein abundance and synthesis rates for endogenous transcripts. Theoretical models of translation also support the general positive relationship between protein synthesis and TE[59][,][119] . 

Overall, RiboNN achieves state-of-the-art prediction of TE in humans and mice, elucidating key principles that underpin accurate predictions, including the relative importance of various molecular aspects. These predictive models distill our knowledge into a coherent framework and have the potential to advance bioengineering applications. Substantially, RiboNN can generate functional predictions on genetic variants in the human population, giving insight into the mechanisms constraining molecular evolution and underpinning genetic diseases. Overall, these advancements have implications for both genetic diagnostics and the design and optimization of mRNA and gene therapies, positioning our model at the forefront of these rapidly evolving domains. Looking ahead, we anticipate that future work will use multimodal approaches to simultaneously predict all facets of gene expression—RNA abundance, stability and translation—from primary mRNA sequence, given the interconnectedness of these phenomena. 

## **Online content** 

Any methods, additional references, Nature Portfolio reporting summaries, source data, extended data, supplementary information, acknowledgements, peer review information; details of author contributions and competing interests; and statements of data and code availability are available at https://doi.org/10.1038/s41587-025-02712-x. 

## **References** 

1. Agarwal, V. & Shendure, J. Predicting mRNA abundance directly from genomic sequence using deep convolutional neural networks. _Cell Rep._ **31** , 107663 (2020). 

2. Zhou, J. et al. Deep learning sequence-based ab initio prediction of variant effects on expression and disease risk. _Nat. Genet._ **50** , 1171–1179 (2018). 

3. Avsec, Ž. et al. Effective gene expression prediction from sequence by integrating long-range interactions. _Nat. Methods_ **18** , 1196–1203 (2021). 

4. Kelley, D. R. et al. Sequential regulatory activity prediction across chromosomes with convolutional neural networks. _Genome Res._ **28** , 739–750 (2018). 

5. Wang, J. & Agarwal, V. How DNA encodes the start of transcription. _Science_ **384** , 382–383 (2024). 

6. Linder, J., Srivastava, D., Yuan, H., Agarwal, V. & Kelley, D. R. Predicting RNA-seq coverage from DNA sequence as a unifying model of gene regulation. _Nat. Genet._ **57** , 949–961 (2025). 

7. Agarwal, V. & Kelley, D. R. The genetic and biochemical determinants of mRNA degradation rates in mammals. _Genome Biol._ **23** , 245 (2022). 

Nature Biotechnology 

**Article** 

https://doi.org/10.1038/s41587-025-02712-x 

8. Gingold, H. & Pilpel, Y. Determinants of translation efficiency and accuracy. _Mol. Syst. Biol._ **7** , 481 (2011). 

9. Zur, H. & Tuller, T. Predictive biophysical modeling and understanding of the dynamics of mRNA translation and its evolution. _Nucleic Acids Res._ **44** , 9031–9049 (2016). 

10. Nieuwkoop, T. et al. Revealing determinants of translation efficiency via whole-gene codon randomization and machine learning. _Nucleic Acids Res._ **51** , 2363–2376 (2023). 

11. Shao, B. et al. Riboformer: a deep learning framework for predicting context-dependent translation dynamics. _Nat. Commun._ **15** , 2011 (2024). 

12. Tian, T., Li, S., Lang, P., Zhao, D. & Zeng, J. Full-length ribosome density prediction by a multi-input and multi-output model. _PLoS Comput. Biol._ **17** , e1008842 (2021). 

13. Tunney, R. et al. Accurate design of translational output by a neural network model of ribosome distribution. _Nat. Struct. Mol. Biol._ **25** , 577–582 (2018). 

14. Sample, P. J. et al. Human 5′ UTR design and variant effect prediction from a massively parallel translation assay. _Nat. Biotechnol._ **37** , 803–809 (2019). 

15. Cao, J. et al. High-throughput 5′ UTR engineering for enhanced protein production in non-viral gene therapies. _Nat. Commun._ **12** , 4138 (2021). 

16. Karollus, A., Avsec, Ž. & Gagneur, J. Predicting mean ribosome load for 5′UTR of any length using deep learning. _PLoS Comput. Biol._ **17** , e1008982 (2021). 

17. Bazzini, A. A. et al. Codon identity regulates mRNA stability and translation efficiency during the maternal-to-zygotic transition. _EMBO J._ **35** , 2087–2103 (2016). 

18. Hanson, G. & Coller, J. Codon optimality, bias and usage in translation and mRNA decay. _Nat. Rev. Mol. Cell Biol._ **19** , 20–30 (2018). 

19. Li, S. et al. CodonBERT large language model for mRNA vaccines. _Genome Res._ **34** , 1027–1035 (2024). 

20. Szostak, E. & Gebauer, F. Translational control by 3′-UTR-binding proteins. _Brief. Funct. Genomics_ **12** , 58–65 (2013). 

21. Floor, S. N. & Doudna, J. A. Tunable protein synthesis by transcript isoforms in human cells. _eLife_ **5** , e10921 (2016). 

22. Schlusser, N., González, A., Pandey, M. & Zavolan, M. Current limitations in predicting mRNA translation with deep learning models. _Genome Biol._ **25** , 227 (2024). 

23. Li, S. et al. mRNA-LM: full-length integrated SLM for mRNA analysis. _Nucleic Acids Res._ **53** , gkaf044 (2025). 

24. Vogel, C. et al. Sequence signatures and mRNA concentration can explain two-thirds of protein abundance variation in a human cell line. _Mol. Syst. Biol._ **6** , 400 (2010). 

25. Eraslan, B. et al. Quantification and discovery of sequence determinants of protein-per-mRNA amount in 29 human tissues. _Mol. Syst. Biol._ **15** , e8513 (2019). 

26. Eisen, T. J., Li, J. J. & Bartel, D. P. The interplay between translational efficiency, poly(A) tails, microRNAs, and neuronal activation. _RNA_ **28** , 808–831 (2022). 

27. Li, J. J., Chew, G.-L. & Biggin, M. D. Quantitative principles of _cis_ -translational control by general mRNA sequence features in eukaryotes. _Genome Biol._ **20** , 162 (2019). 

28. Battle, A. et al. Genomic variation. Impact of regulatory variation from RNA to protein. _Science_ **347** , 664–667 (2015). 

29. Cenik, C. et al. Integrative analysis of RNA, translation, and protein levels reveals distinct regulatory variation across humans. _Genome Res._ **25** , 1610–1621 (2015). 

30. Schwanhäusser, B. et al. Global quantification of mammalian gene expression control. _Nature_ **473** , 337–342 (2011). 

31. Jovanovic, M. et al. Immunogenetics. Dynamic profiling of the protein life cycle in response to pathogens. _Science_ **347** , 1259038 (2015). 

32. Hernandez-Alias, X., Benisty, H., Radusky, L. G., Serrano, L. & Schaefer, M. H. Using protein-per-mRNA differences among human tissues in codon optimization. _Genome Biol._ **24** , 34 (2023). 

33. Spies, N., Burge, C. B. & Bartel, D. P. 3′UTR-isoform choice has limited influence on the stability and translational efficiency of most mRNAs in mouse fibroblasts. _Genome Res._ **23** , 2078–2090 (2013). 

34. Ingolia, N. T., Ghaemmaghami, S., Newman, J. R. S. & Weissman, J. S. Genome-wide analysis in vivo of translation with nucleotide resolution using ribosome profiling. _Science_ **324** , 218–223 (2009). 

35. Li, J. J., Bickel, P. J. & Biggin, M. D. System wide analyses have underestimated protein abundances and the importance of transcription in mammals. _PeerJ._ **2** , e270 (2014). 

36. Gorgoni, B., Marshall, E., McFarland, M. R., Romano, M. C. & Stansfield, I. Controlling translation elongation efficiency: tRNA regulation of ribosome flux on the mRNA. _Biochem. Soc. Trans._ **42** , 160–165 (2014). 

37. Sonenberg, N. & Hinnebusch, A. G. Regulation of translation initiation in eukaryotes: mechanisms and biological targets. _Cell_ **136** , 731–745 (2009). 

38. Jackson, R. J., Hellen, C. U. T. & Pestova, T. V. The mechanism of eukaryotic translation initiation and principles of its regulation. _Nat. Rev. Mol. Cell Biol._ **11** , 113–127 (2010). 

39. Hinnebusch, A. G., Ivanov, I. P. & Sonenberg, N. Translational control by 5′-untranslated regions of eukaryotic mRNAs. _Science_ **352** , 1413–1416 (2016). 

40. Sharp, P. M. & Li, W. H. An evolutionary perspective on synonymous codon usage in unicellular organisms. _J. Mol. Evol._ **24** , 28–38 (1986). 

41. Presnyak, V. et al. Codon optimality is a major determinant of mRNA stability. _Cell_ **160** , 1111–1124 (2015). 

42. Torrent, M., Chalancon, G., de Groot, N. S., Wuster, A. & Madan Babu, M. Cells alter their tRNA abundance to selectively regulate protein synthesis during stress conditions. _Sci. Signal._ **11** , eaat6409 (2018). 

43. Weinberg, D. E. et al. Improved ribosome-footprint and mRNA measurements provide insights into dynamics and regulation of yeast translation. _Cell Rep._ **14** , 1787–1799 (2016). 

44. Gamble, C. E., Brule, C. E., Dean, K. M., Fields, S. & Grayhack, E. J. Adjacent codons act in concert to modulate translation efficiency in yeast. _Cell_ **166** , 679–690 (2016). 

45. Mauger, D. M. et al. mRNA structure regulates protein expression through changes in functional half-life. _Proc. Natl Acad. Sci. USA_ **116** , 24075–24083 (2019). 

46. Verma, M. et al. A short translational ramp determines the efficiency of protein synthesis. _Nat. Commun._ **10** , 5774 (2019). 

47. Burke, P. C., Park, H. & Subramaniam, A. R. A nascent peptide code for translational control of mRNA stability in human cells. _Nat. Commun._ **13** , 6829 (2022). 

48. Narula, A., Ellis, J., Taliaferro, J. M. & Rissland, O. S. Coding regions affect mRNA stability in human cells. _RNA_ **25** , 1751–1764 (2019). 

49. Forrest, M. E. et al. Codon and amino acid content are associated with mRNA stability in mammalian cells. _PLoS ONE_ **15** , e0228730 (2020). 

50. Wu, Q. et al. Translation affects mRNA stability in a 

   - codon-dependent manner in human cells. _eLife_ **8** , e45396 (2019). 

51. Hia, F. et al. Codon bias confers stability to human mRNAs. _EMBO Rep._ **20** , e48220 (2019). 

52. Zhu, X., Cruz, V. E., Zhang, H., Erzberger, J. P. & Mendell, J. T. Specific tRNAs promote mRNA decay by recruiting the CCR4-NOT complex to translating ribosomes. _Science_ **386** , eadq8587 (2024). 

53. Ozadam, H., Geng, M. & Cenik, C. RiboFlow, RiboR and RiboPy: an ecosystem for analyzing ribosome profiling data at read length resolution. _Bioinformatics_ **36** , 2929–2931 (2020). 

Nature Biotechnology 

**Article** 

https://doi.org/10.1038/s41587-025-02712-x 

54. Liu, Y. et al. Translation efficiency covariation across cell types is a conserved organizing principle of mammalian transcriptomes. Preprint at _bioRxiv_ https://doi.org/10.1101/2024.08.11.607360 (2024). 

55. Larsson, O., Sonenberg, N. & Nadon, R. Identification of differential translation in genome wide studies. _Proc. Natl Acad. Sci. USA_ **107** , 21487–21492 (2010). 

56. Guo, J. U. & Bartel, D. P. RNA G-quadruplexes are globally unfolded in eukaryotic cells and depleted in bacteria. _Science_ **353** , aaf5371 (2016). 

57. Wang, D. et al. A deep proteome and transcriptome abundance atlas of 29 healthy human tissues. _Mol. Syst. Biol._ **15** , e8503 (2019). 

58. Rogers, D. W., Böttcher, M. A., Traulsen, A. & Greig, D. Ribosome reinitiation can explain length-dependent translation of messenger RNA. _PLoS Comput. Biol._ **13** , e1005592 (2017). 

59. Fernandes, L. D., de Moura, A. P. S. & Ciandrini, L. Gene length as a regulator for ribosome recruitment and protein synthesis: theoretical insights. _Sci. Rep._ **7** , 17409 (2017). 

60. Witte, F. et al. A _trans_ locus causes a ribosomopathy in hypertrophic hearts that affects mRNA translation in a protein length-dependent fashion. _Genome Biol._ **22** , 191 (2021). 

61. Thompson, M. K., Rojas-Duran, M. F., Gangaramani, P. & Gilbert, W. V. The ribosomal protein Asc1/RACK1 is required for efficient translation of short mRNAs. _eLife_ **5** , e11154 (2016). 

62. Dever, T. E., Ivanov, I. P. & Hinnebusch, A. G. Translational regulation by uORFs and start codon selection stringency. _Genes Dev._ **37** , 474–489 (2023). 

63. Lewis, C. J. T. et al. Quantitative profiling of human translation initiation reveals elements that potently regulate endogenous and therapeutically modified mRNAs. _Mol. Cell_ **85** , 445–445 (2024). 

64. Strayer, E. C. et al. NaP-TRAP reveals the regulatory grammar in 5′UTR-mediated translation regulation during zebrafish development. _Nat. Commun._ **15** , 10898 (2024). 

65. Alqaraawi, A., Schuessler, M., Weiß, P., Costanza, E. & Berthouze, N. Evaluating saliency map explanations for convolutional neural networks: a user study. Preprint at https://arxiv.org/abs/2002.00772 (2020). 

66. Simonyan, K., Vedaldi, A. & Zisserman, A. Deep inside convolutional networks: visualising image classification models and saliency maps. Preprint at https://arxiv.org/abs/1312.6034 (2013). 

67. Shrikumar, A. et al. Technical note on transcription factor motif discovery from importance scores (TF-MoDISco) version 0.5.6.5. Preprint at https://arxiv.org/abs/1811.00416 (2018). 

68. Chu, D. et al. Translation elongation can control translation initiation on eukaryotic mRNAs. _EMBO J._ **33** , 21–34 (2014). 

69. Wu, C. C.-C., Zinshteyn, B., Wehner, K. A. & Green, R. High-resolution ribosome profiling defines discrete ribosome elongation states and translational regulation during cellular stress. _Mol. Cell_ **73** , 959–970 (2019). 

70. Gogakos, T. et al. Characterizing expression and processing of precursor and mature human tRNAs by hydro-tRNAseq and PAR-CLIP. _Cell Rep._ **20** , 1463–1475 (2017). 

71. Sterne-Weiler, T. et al. Frac-seq reveals isoform-specific recruitment to polyribosomes. _Genome Res._ **23** , 1615–1623 (2013). 

72. Ritter, A. J., Draper, J. M., Vollmers, C. & Sanford, J. R. Long-read subcellular fractionation and sequencing reveals the translational fate of full-length mRNA isoforms during neuronal differentiation. _Genome Res._ **34** , 2000–2011 (2024). 

73. Nachtergaele, S. & He, C. Chemical modifications in the life of an mRNA transcript. _Annu. Rev. Genet._ **52** , 349–372 (2018). 

74. Whiffin, N. et al. Characterising the loss-of-function impact of 5′ untranslated region variants in 15,708 individuals. _Nat. Commun._ **11** , 2523 (2020). 

75. Sevilla, T. et al. Mutations in the _MORC2_ gene cause axonal Charcot–Marie–Tooth disease. _Brain_ **139** , 62–72 (2015). 

76. Dueñas Rey, A. et al. Combining a prioritization strategy and functional studies nominates 5′UTR variants underlying inherited retinal disease. _Genome Med._ **16** , 7 (2024). 

77. Liu, L. et al. Mutation of the CDKN2A 5′ UTR creates an aberrant initiation codon and predisposes to melanoma. _Nat. Genet._ **21** , 128–132 (1999). 

78. Damjanovich, K. et al. 5′UTR mutations of ENG cause hereditary hemorrhagic telangiectasia. _Orphanet J. Rare Dis._ **6** , 85 (2011). 

79. Pan, X. et al. 5′-UTR SNP of FGF13 causes translational defect and intellectual disability. _eLife_ **10** , e63021 (2021). 

80. Lee, D. S. M. et al. Disrupting upstream translation in mRNAs is associated with human disease. _Nat. Commun._ **12** , 1515 (2021). 

81. Lim, Y. et al. Multiplexed functional genomic analysis of 5′ untranslated region mutations across the spectrum of prostate cancer. _Nat. Commun._ **12** , 4217 (2021). 

82. Stephens, S. B. & Nicchitta, C. V. Divergent regulation of protein synthesis in the cytosol and endoplasmic reticulum compartments of mammalian cells. _Mol. Biol. Cell_ **19** , 623–632 (2008). 

83. Horste, E. L. et al. Subcytoplasmic location of translation controls protein output. _Mol. Cell_ **83** , 4509–4523 (2023). 

84. Hubstenberger, A. et al. P-body purification reveals the condensation of repressed mRNA regulons. _Mol. Cell_ **68** , 144–157 (2017). 

85. Chew, G.-L., Pauli, A. & Schier, A. F. Conservation of uORF repressiveness and sequence features in mouse, human and zebrafish. _Nat. Commun._ **7** , 11663 (2016). 

86. Jia, L. et al. Decoding mRNA translatability and stability from the 5′ UTR. _Nat. Struct. Mol. Biol._ **27** , 814–821 (2020). 

87. Akirtava, C., May, G. E. & McManus, C. J. Deciphering the landscape of _cis_ -acting sequences in natural yeast transcript leaders. _Nucleic Acids Res._ **53** , gkaf165 (2025). 

88. Choi, Y. et al. Time-resolved profiling of RNA binding proteins throughout the mRNA life cycle. _Mol. Cell_ **84** , 1764–1782 (2024). 

89. Singh, G., Pratt, G., Yeo, G. W. & Moore, M. J. The clothes make the mRNA: past and present trends in mRNP fashion. _Annu. Rev. Biochem._ **84** , 325–354 (2015). 

90. May, G. E. et al. Unraveling the influences of sequence and position on yeast uORF activity using massively parallel reporter systems and machine learning. _eLife_ **12** , e69611 (2023). 

91. Arribere, J. A. et al. Translation readthrough mitigation. _Nature_ **534** , 719–723 (2016). 

92. Kramarski, L. & Arbely, E. Translational read-through promotes aggregation and shapes stop codon identity. _Nucleic Acids Res._ **48** , 3747–3760 (2020). 

93. Yordanova, M. M. et al. AMD1 mRNA employs ribosome stalling as a mechanism for molecular memory formation. _Nature_ **553** , 356–360 (2018). 

94. Hashimoto, S., Nobuta, R., Izawa, T. & Inada, T. Translation arrest as a protein quality control system for aberrant translation of the 3′-UTR in mammalian cells. _FEBS Lett._ **593** , 777–787 (2019). 

95. Sherlock, M. E., Baquero Galvis, L., Vicens, Q., Kieft, J. S. & Jagannathan, S. Principles, mechanisms, and biological implications of translation termination–reinitiation. _RNA_ **29** , 865–884 (2023). 

96. Wu, Q. et al. Translation of small downstream ORFs enhances translation of canonical main open reading frames. _EMBO J._ **39** , e104763 (2020). 

97. Mayr, C. Evolution and biological roles of alternative 3′UTRs. _Trends Cell Biol._ **26** , 227–237 (2016). 

98. Subtelny, A. O., Eichhorn, S. W., Chen, G. R., Sive, H. & Bartel, D. P. Poly(A)-tail profiling reveals an embryonic switch in translational control. _Nature_ **508** , 66–71 (2014). 

Nature Biotechnology 

**Article** 

https://doi.org/10.1038/s41587-025-02712-x 

99. Ozadam, H. et al. Single-cell quantification of ribosome occupancy in early mouse development. _Nature_ **618** , 1057–1064 (2023). 

100. Gruber, A. R. et al. Global 3′ UTR shortening has a limited effect on protein abundance in proliferating T cells. _Nat. Commun._ **5** , 5465 (2014). 

101. Requião, R. D., Barros, G. C., Domitrovic, T. & Palhano, F. L. Influence of nascent polypeptide positive charges on translation dynamics. _Biochem. J_ **477** , 2921–2934 (2020). 

102. Dao Duc, K. & Song, Y. S. The impact of ribosomal interference, codon usage, and exit tunnel interactions on translation elongation rate variation. _PLoS Genet._ **14** , e1007166 (2018). 

103. Ahmed, N. et al. Pairs of amino acids at the P- and A-sites of the ribosome predictably and causally modulate translation– elongation rates. _J. Mol. Biol._ **432** , 166696 (2020). 

104. Kirchner, S. & Ignatova, Z. Emerging roles of tRNA in adaptive translation, signalling dynamics and disease. _Nat. Rev. Genet._ **16** , 98–112 (2015). 

105. Ingolia, N. T., Lareau, L. F. & Weissman, J. S. Ribosome profiling of mouse embryonic stem cells reveals the complexity and dynamics of mammalian proteomes. _Cell_ **147** , 789–802 (2011). 

106. Riba, A. et al. Protein synthesis rates and ribosome occupancies reveal determinants of translation elongation rates. _Proc. Natl. Acad. Sci. USA._ **116** , 15023–15032 (2019). 

107. Barrington, C. L. et al. Synonymous codon usage regulates translation initiation. _Cell Rep._ **42** , 113413 (2023). 

108. Lyons, E. F. et al. Translation elongation as a rate limiting step of protein production. Preprint at _bioRxiv_ https://doi.org/ 10.1101/2023.11.27.568910 (2024). 

109. Chen, K. Y., Park, H. & Subramaniam, A. R. Massively parallel identification of sequence motifs triggering ribosomeassociated mRNA quality control. _Nucleic Acids Res._ **52** , 7171–7187 (2024). 

110. Bicknell, A. A. & Ricci, E. P. When mRNA translation meets decay. _Biochem. Soc. Trans._ **45** , 339–351 (2017). 

111. Bicknell, A. A. et al. Attenuating ribosome load improves protein output from mRNA by limiting translation-dependent mRNA decay. _Cell Rep._ **43** , 114098 (2024). 

112. Mishima, Y., Han, P., Ishibashi, K., Kimura, S. & Iwasaki, S. Ribosome slowdown triggers codon-mediated mRNA decay independently of ribosome quality control. _EMBO J._ **41** , e109256 (2022). 

113. Bae, H. & Coller, J. Codon optimality-mediated mRNA degradation: linking translational elongation to mRNA stability. _Mol. Cell_ **82** , 1467–1476 (2022). 

114. Inada, T. Quality controls induced by aberrant translation. _Nucleic Acids Res._ **48** , 1084–1096 (2020). 

115. Matsuo, Y. et al. RQT complex dissociates ribosomes collided on endogenous RQC substrate SDD1. _Nat. Struct. Mol. Biol._ **27** , 323–332 (2020). 

116. Mercier, B. C. et al. Translation-dependent and -independent mRNA decay occur through mutually exclusive pathways defined by ribosome density during T cell activation. _Genome Res._ **34** , 394–409 (2024). 

117. Leppek, K., Das, R. & Barna, M. Functional 5′ UTR mRNA structures in eukaryotic translation regulation and how to find them. _Nat. Rev. Mol. Cell Biol._ **19** , 158–174 (2018). 

118. Liu, T.-Y. et al. Time-resolved proteomics extends ribosome profiling-based measurements of protein synthesis dynamics. _Cell Syst._ **4** , 636–644 (2017). 

119. Shah, P., Ding, Y., Niemczyk, M., Kudla, G. & Plotkin, J. B. Rate-limiting steps in yeast protein translation. _Cell_ **153** , 1589–1601 (2013). 

120. The UniProt Consortium. UniProt: the universal protein knowledgebase in 2021. _Nucleic Acids Res._ **49** , D480–D489 (2021). 

**Publisher’s note** Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations. 

Springer Nature or its licensor (e.g. a society or other partner) holds exclusive rights to this article under a publishing agreement with the author(s) or other rightsholder(s); author self-archiving of the accepted manuscript version of this article is solely governed by the terms of such publishing agreement and applicable law. 

© The Author(s), under exclusive licence to Springer Nature America, Inc. 2025 

Nature Biotechnology 

**Article** 

https://doi.org/10.1038/s41587-025-02712-x 

## **Methods** 

## **Generation of human and mouse TE compendia** 

To calculate cell-type-specific TEs, we initially selected 1,282 human and 995 mouse ribosome profiling datasets with matched RNA-seq data. These were screened for a series of quality control steps to retain high-quality samples. Quality control criteria included ensuring average transcript coverage exceeded 0.1× and reads mapping to CDS constituted more than 70% of the total. The remaining 1,076 human and 835 mouse ribosome profiling samples were further processed using the winsorization method to minimize the impact of PCR bias[54] . Genes with sufficient counts per million (>1 in more than 70% of samples) of RPFs were retained, and transcripts without poly(A) tails were removed. Experimental variables, such as the inclusion of elongation inhibitors, can lead to technical artifacts, manifesting as increased RPF density around start and stop codons[121] . To mitigate such biases, we only considered RPFs whose 5′ end mapped either after the first 10 nts or before the last 35 nts of the CDS. These RPFs were summed to determine the CDS count for each transcript[53] . An identical counting method was used for RNA-seq data. Total CDS counts for both RNA-seq and ribosome profiling were normalized using a centered log-ratio. TE was defined as the residual obtained from a compositional linear regression for each transcript in each sample[54] . For each transcript, if either the RNA-seq or ribosome profiling read count was 0 in all samples from a specific cell line, we assigned not available (NA) to its TE in the corresponding cell line. Finally, we calculated the average TE for each transcript in each cell line across all samples. 

## **Features considered in classical ML models** 

The length features included the log10 of the 5′ UTR, CDS, 3′ UTR and total transcript lengths. Nucleotide frequency included the percentage composition of the 5′ UTR, CDS, 3′ UTR and full sequence. Codon and amino acid frequencies were calculated as the percentage within the CDS and included annotated stop codons. _K_ -mer frequencies (for _k_ -mers of size two through six) were computed separately for each region and normalized by the total _k_ -mer count. Additional feature classes included the frequency of each nucleotide in the wobble position of all codons, a one-hot encoding of the nucleotide identity surrounding the start codon (at the −3, −2, −1, +4 and +5 positions), the counts of 20 dicodons found to affect TE in yeast[44] and several secondary-structure-related metrics. To capture secondary structure, sequences for the 5′-most 60 nt of the transcript and a 60 nt window centered on the start codon (that is, last 30 nt of the 5′ UTR and first 30 nt of the CDS) were extracted from the APPRIS v2 primary transcript references[122] . If the 5′-UTR length was <30 nt, the first 60 nt of the transcript were used instead. Secondary structure features were enumerated in these regions using seqfold v0.7.17 (https://github.com/ Lattice-Automation/seqfold, https://zenodo.org/records/7986470) at a temperature of 37 °C. These features were the min Δ _G_ , number of hairpins, number of loops, number of bifurcations, number of bulges, max stem length, max loop length and position of the first stem. Hairpins with a stem length <3 or loop length >10 were not enumerated. Some of the sequence-derived and biochemical features used previously[7] were also tested separately and in combination with the abovementioned sequence features. The sequence-derived features include G/C content, intron length, ORF exon junction density, predictions for mammalian microRNA targets and the average binding score of mammalian RBPs. The biochemical features include the measured mRNA half-life; number of CLIP, enhanced CLIP and photoactivatable-ribonucleoside-enhanced CLIP peaks of various RBPs; and the enrichment of RBP binding relative to a control immunoprecipitation measured by RIP-seq[7] . 

## **Classical ML model benchmarking** 

The lasso, elastic net, random forest (scikit-learn v1.0.2)[123] and LGBM (lightgbm v3.2.1)[124] regression models were trained using tenfold CV. 

Performance was measured as the mean of the _r_[2] values across held-out test folds. Throughout this study, _r_[2] (that is, the coefficient of determination) was computed as the square of the Pearson correlation. For lasso and elastic net, the training data were further split into five CV folds to find the optimal α (lasso and elastic net) and L1 ratio (elastic net) hyperparameters. The default hyperparameters given were used for LGBM, with the exception of the ‘gain’ option for use with importance calculations. Random forest used the same number of trees and maximum leaf nodes as LGBM. Comparisons between model types (Extended Data Fig. 3) and feature sets (Fig. 2a) were deemed significant with one-sided, paired _t_ tests, adjusted by a Bonferroni correction. We measured feature importance as the total information gain across all LGBM tree splits using that feature, averaged across all folds. In Fig. 2b,c, the importance was further averaged over all cell lines. To determine if a feature had a positive or negative effect on prediction, the Spearman correlation between the feature and cell-type-specific TE was used. 

## **RiboNN model architecture, training and interpretation** 

The input mRNA sequences were aligned at the start codons, with the maximum 5′ UTR size set to 1,381 nt and the maximum combined CDS and 3′ UTR size to 11,937 nt. Sequences were padded at the 5′ and 3′ ends with ‘N’ and one-hot encoded (with ‘N’ encoded by a vector of four 0s). We added a fifth channel, labeling the first nucleotide of each codon in the CDS[7] . 

The architecture of RiboNN consisted of a Conv1D input layer, a ‘tower’ of ten convolution blocks and a head of two linear layers (Extended Data Fig. 2), with each convolution block including the following operations: (1) layer normalization sandwiched by transpose actions, (2) ReLU activation, (3) 1D convolution with kernel width 5, (4) dropout and (5) max pooling with width 2. Overall, the model consisted of 250,382 learnable parameters. The output layer had one or multiple neurons for single-task and multitask learning, respectively. 

Following Saluki’s training procedure[7] , we trained the RiboNN multitask model with the MSE loss function using the AdamW optimizer on batches of 64 randomly selected examples, a gradually decreasing learning rate between 0.001 and 0.0000001, _β_ 1 of 0.9 and _β_ 2 of 0.998. We clipped gradients to a global norm of 0.5. We used a dropout probability of 0.3 throughout. After each epoch, the model was evaluated on the held-out validation set in batches of 128 sequences. We trained each model for 200 epochs, saving checkpoints along the way. After 200 epochs, the model parameters from the checkpoint with the highest validation _r_[2] were saved as the final model parameters. We trained the mouse and human models independently using a nested CV strategy. Specifically, we randomly split the full set of human or mouse transcripts into tenfolds of similar sizes and trained nine models for each of the ten held-out CV folds (using ninefold CV on the inner folds), producing a total of 90 trained models. For each of the nine models from the inner folds, we retained the top five models ranked based on their validation _r_[2] performance. When running RiboNN in ‘prediction’ mode, we computed the mean of these 50 models to represent the ensemble prediction. 

Transfer learning was implemented by replacing the linear head of our pretrained multitask model with a new single-task two-layer linear head. We froze all preceding layers and trained the new linear head for 50 epochs, followed by unfreezing all of the layers and training the entire network for another 150 epochs. To prevent circularity during transfer learning (for example, use of the same gene in the tissue-specific TE test set as was considered in the multitask model training set), we fine-tuned the pretrained multitask model on the matched train/test splits. 

We used the saliency method[66] within the PyTorch Captum library (v.0.6.0)[125] to compute the attribution scores for each nucleotide of the input sequence with respect to the predicted mean TE. For each of the test sets from our tenfold CV procedure, we averaged the attribution scores from the top five trained models. 

Nature Biotechnology 

**Article** 

https://doi.org/10.1038/s41587-025-02712-x 

To generate the metagene plot of attribution scores, we followed the methods established in prior work[7] . 

## **Insertional motif analysis with RiboNN** 

Using attribution scores as input, we ran TF-MoDISco-lite[67] on each functional region (5′ UTR, ORF and 3′ UTR) independently to identify the motifs most strongly influencing the predicted mean TE. Gradient correction was applied by subtracting the mean attribution score across four encoding channels[66] . The motifs were ranked based on the number of sequences (that is, seqlets) supporting the enrichment of each motif. 

As performed in earlier work[7] , the insertional analysis was performed by dividing each functional region of a valid mRNA into 100 evenly spaced positional bins. Each _k_ -mer examined (that is, the 16 dinucleotides and AUG) was inserted into one of these bins, replacing the reference sequence to maintain the mRNA’s original length. A valid mRNA was defined as one with a 5′ UTR length ≥100 nt, a CDS length ≥500 nt and a 3′ UTR length ≥500 nt[7] . For each insertion, the predicted change in mean TE relative to the corresponding wild-type mRNA was recorded. To quantify the impact of each motif across diverse sequence contexts, the predicted changes in mean TE across all valid mRNAs were averaged for each of the 300 positional bins. Identical insertional analysis was performed for the 61 nonstop codons, except that each codon was inserted into the first reading frame of the ORF. 

## **Impact of uAUG-creating variants with RiboNN** 

From an earlier study[74] , we downloaded the list of variants that create uAUGs and selected the canonical transcript based on the gnomAD v2 annotation[126] for each gene for further analysis. For each uAUG-creating variant considered, we verified that its gene name matched the list of canonical transcripts and that the distance from each uAUG variant to the start of its CDS was accurately annotated. This led to a set of 15,184 uAUG variants that were categorized into two groups based on their effects and contexts as previously annotated[74] . The effect group comprised variants that create out-of-frame oORFs ( _n_ = 2,784), elongate the CDSs ( _n_ = 1,350) or generate uORFs ( _n_ = 9,263). The context group included variants located at a distance of ≥50 nt from the CDS ( _n_ = 11,113), <50 nt from the CDS ( _n_ = 2,284) or associated with a strong ( _n_ = 2,237), moderate ( _n_ = 6,559) or weak ( _n_ = 4,601) Kozak consensus sequence. To assess the impact of each variant on TE, we recorded the change in predicted TE relative to the wild-type mRNA reference sequence. The confidence intervals were calculated using bootstrapping[74] —for each round, we randomly picked _n_ variants with replacement from the original list of _n_ and calculated the mean of ΔTE. We repeated this 10,000 times and used the 5th and 95th percentiles as the confidence intervals. 

## **In silico mutagenesis analysis of disease genes with RiboNN** 

We performed in silico mutagenesis analysis[7] on the 5′ UTR regions of genes associated with various diseases to predict the impact of genetic variants on TE. For each nucleotide position, we substituted the reference nucleotide with each of the three possible alternative alleles and computed the predicted ΔTE. 

## **Subcellular localization analysis** 

Based on prior results[83] , we categorized 5,884 nonmembrane (excluding secreted) protein-encoding mRNAs as enriched in TIS granules (TG[+] , _n_ = 1,086), the rough ER (ER[+] , _n_ = 745), the cytosol (CY[+] , _n_ = 1,299) or exhibiting no apparent localization (2,754). Human proteins with a subcellular location term of ‘membrane’, ‘secreted’, ‘endoplasmic reticulum’ or ‘Golgi apparatus’ in the UniProtKB database[120] , as of 13 July 2023, were considered as membrane/secreted. Human proteins with signal peptides were downloaded from UniProtKB[120] on 2 March 2024. Membrane/secreted proteins with and without annotated signal peptides were considered as SP[+] and SP[−] , respectively. For our analysis 

of P-body-enriched mRNAs, we examined a total of 1,636 mRNAs[84] , of which 93 exhibited P-body enrichment based on prior results[84] . _P_ values from Mann–Whitney–Wilcoxon test, two-sided with Bonferroni correction, were performed to show statistical significance. 

## **Reporting summary** 

Further information on research design is available in the Nature Portfolio Reporting Summary linked to this article. 

## **Data availability** 

We provide the processed data without restriction in supplementary tables herein. 

## **Code availability** 

Code and pretrained models are available on Zenodo[127] and GitHub (https://github.com/Sanofi-Public/RiboNN/). Our classic ML model code is available on Zenodo[128] and GitHub (https://github.com/ CenikLab/TE_classic_ML). 

## **References** 

121. Gerashchenko, M. V. & Gladyshev, V. N. Translation inhibitors cause abnormalities in ribosome profiling experiments. _Nucleic Acids Res._ **42** , e134 (2014). 

122. Rodriguez, J. M. et al. APPRIS: selecting functionally important isoforms. _Nucleic Acids Res._ **50** , D54–D59 (2022). 

123. Pedregosa, F. et al. Scikit-learn: machine learning in Python. 

   - _J. Mach. Learn. Res._ **12** , 2825–2830 (2011). 

124. Ke, G. et al. LightGBM: a highly efficient gradient boosting decision tree. In _Proc. 31st International Conference on Neural Information Processing Systems_ (eds von Luxburg, U. & Guyon, I.) 3146–3154 (Curran Associates, 2017). 

125. Kokhlikyan, N. et al. Captum: a unified and generic model interpretability library for PyTorch. Preprint at https://arxiv.org/ abs/2009.07896 (2020). 

126. Gudmundsson, S. et al. Addendum: the mutational constraint spectrum quantified from variation in 141,456 humans. _Nature_ **597** , E3–E4 (2021). 

127. Zheng, D., Wang, J. & Agarwal, V. RiboNN: a deep learning model to predict translation efficiency from mRNA sequence. _Zenodo_ https://doi.org/10.5281/zenodo.15360345 (2025). 

128. Persyn, L., Liu, Y. & Cenik, C. Classic TE prediction model. _Zenodo_ https://doi.org/10.5281/zenodo.15360966 (2025). 

129. Pagès, H., Aboyoun, P., Gentleman, R. & DebRoy, S. Biostrings: efficient manipulation of biological strings. _Bioconductor_ https://doi.org/10.18129/B9.bioc.Biostrings (2025). 

## **Acknowledgements** 

We thank I. Hoskins (UT Austin) for the code and data to generate secondary structure features and M. Miladi (Sanofi) for providing critical feedback. We thank C. Thoreen and W. Gilbert (Yale University) for sharing their data before publication. Research reported in this publication was supported in part by the National Institute of General Medical Sciences of the National Institutes of Health under award R35GM150667 (to C.C.). This work was also supported by the National Institutes of Health (grant HD110096) and the Welch Foundation (grant F-2027-20230405 to C.C.). C.C. was a CPRIT Scholar in Cancer Research supported by the CPRIT (grant RR180042). 

## **Author contributions** 

D.Z. trained RiboNN models, validated model predictions with public datasets and contributed to model interpretation. J.W. interpreted RiboNN, performed comparisons between TE and third-party measurements, and analyzed genetic variant data. L.P. trained and interpreted classic ML models. Y.L. helped synthesize 

Nature Biotechnology 

**Article** 

https://doi.org/10.1038/s41587-025-02712-x 

the data compendia and developed the compositional approach to calculate TE. F.U.-M., C.C. and V.A. supervised the study. C.C. and V.A. conceptualized and designed the study. 

## **Competing interests** 

D.Z., J.W., F.U.-M. and V.A. are employees of Sanofi and may hold shares and/or stock options in the company. The other authors declare no competing interests. 

**Supplementary information** The online version contains supplementary material available at https://doi.org/10.1038/s41587025-02712-x. 

**Correspondence and requests for materials** should be addressed to Can Cenik or Vikram Agarwal. 

**Peer review information** _Nature Biotechnology_ thanks the anonymous reviewers for their contribution to the peer review of this work. 

## **Additional information** 

**Extended data** is available for this paper at https://doi.org/10.1038/ s41587-025-02712-x. 

**Reprints and permissions information** is available at www.nature.com/reprints. 

Nature Biotechnology 

**Article** 

https://doi.org/10.1038/s41587-025-02712-x 

**==> picture [506 x 481] intentionally omitted <==**

**----- Start of picture text -----**<br>
a b<br>Resting state T cells<br>Bone marrow regulatory dendritic −6<br>Epididymal white fat<br>Interscapular brown fat<br>Subcutaneous white fat<br>NSC −8<br>Neuro2a<br>3T3<br>RAW264.7<br>Brain<br>Primary cortical neurons −10<br>Hippocampal<br>B16 melanoma cell<br>Epidermal basal cells    r = 0.61<br>MN1 cells −12 rho = 0.64<br>Dentate gyrus<br>ES cell derived neurons<br>Testis −2 −1 0 1 2 3<br>Primary Keratinocytes<br>Immortalized keratinocyte Mean TE (mouse, this study)<br>KRPC−A cells<br>Striatal cells<br>HFSC<br>Skin squamous tumours<br>A3−1 mESC<br>R1 mESC<br>Neutrophils<br>Forebrain<br>Ileum<br>Duodenum<br>Lung<br>Lymphoid ba/f3 cells<br>Mouse eye<br>Skeletal muscle<br>Bone marrow macrophage<br>Embryonic fibroblast<br>E14 mESC<br>Embryonic stem cells<br>v6.5 mESC<br>Heart<br>Tibialis anterior tissue<br>Quadriceps muscle<br>Forelimbs<br>Epiblast like cells<br>RF8 mESC<br>Neural tube<br>CD4 T−cells<br>Kidney<br>Liver<br>Mammary tissue<br>CGR8 mESC<br>E14Tg2a mESC<br>P19<br>R1/E mESC<br>Cerebellum<br>Neurons derived from CGR8 ESCs<br>J1 mESC<br>Fetal cortex<br>KH2 mESC<br>T−ALL<br>4T1<br>DRG neuronal culture<br>Bone marrow primary dendritic<br>Dorsal lumbar spinal cord<br>Flt3L−DC<br>Pancreas<br>Mouse back skins<br>Gastrocnemius tissue<br>#Exp.%NA Med.Cov.<br>Spearman r<br>Polysome sequencing      (Spies et al., 2013)<br>0 0.5 1 0 50 100 0 20 40 60 0 2 4 6Resting state T cellsBone marrow regulatory dendriticEpididymal white fatInterscapular brown fatSubcutaneous white fat NSC Neuro2a 3T3 RAW264.7 Brain Primary cortical neuronsHippocampalB16 melanoma cell Epidermal basal cellsMN1 cells Dentate gyrusES cell derived neurons Testis Primary KeratinocytesImmortalized keratinocyteKRPC−A cells Striatal cells HFSC Skin squamous tumoursA3−1 mESC R1 mESC NeutrophilsForebrain Ileum Duodenum LungLymphoid ba/f3 cellsMouse eyeSkeletal muscle Bone marrow macrophageEmbryonic fibroblastE14 mESC Embryonic stem cellsv6.5 mESC Heart Tibialis anterior tissue Quadriceps muscleForelimbs Epiblast like cellsRF8 mESC Neural tube CD4 T−cells KidneyLiver Mammary tissueCGR8 mESC E14Tg2a mESCP19 R1/E mESC Cerebellum Neurons derived from CGR8 ESCs J1 mESC Fetal cortex KH2 mESC T−ALL 4T1 DRG neuronal culture Bone marrow primary dendriticDorsal lumbar spinal cordFlt3L−DC Pancreas Mouse back skins<br>**----- End of picture text -----**<br>


**Extended Data Fig. 1 | Intercomparison of mouse cell types. a** , Same as Fig. 1b, except for the display results for 68 mouse cell types. **b** , Scatter plot to show the correlation between mouse mean TE from this study and ribosomal loading measured in 3T3 cells[33] . Pearson (r) and Spearman ( _ρ_ ) correlation coefficients are indicated. 

Nature Biotechnology 

**Article** 

https://doi.org/10.1038/s41587-025-02712-x 

**==> picture [307 x 653] intentionally omitted <==**

**----- Start of picture text -----**<br>
input-tensor<br>(1, 5, 13318)<br>depth:0<br>ReLU input: (1, 64, 9)<br>depth:2<br>output: (1, 64, 9)<br>Conv1d input: (1, 5, 13318)<br>depth:2<br>output: (1, 64, 13314)<br>Flatten input: (1, 64, 9)<br>ConvBlock depth:2 output: (1, 576)<br>input: (1, 64, 13314)<br>transpose<br>depth:2<br>output: (1, 13314, 64)<br>input: (1, 576)<br>Dropout<br>depth:2<br>output: (1, 576)<br>input: (1, 13314, 64)<br>LayerNorm<br>depth:2<br>output: (1, 13314, 64)<br>Linear input: (1, 576)<br>depth:2<br>output: (1, 64)<br>input: (1, 13314, 64)<br>transpose<br>depth:2<br>output: (1, 64, 13314)<br>ReLU input: (1, 64)<br>depth:2<br>output: (1, 64)<br>ReLU input: (1, 64, 13314)<br>depth:3<br>output: (1, 64, 13314)<br>BatchNorm1d input: (1, 64)<br>depth:2<br>output: (1, 64)<br>Conv1d input: (1, 64, 13314)<br>depth:3<br>output: (1, 64, 13310)<br>input: (1, 64)<br>Dropout<br>depth:2<br>output: (1, 64)<br>input: (1, 64, 13310)<br>Dropout<br>depth:3<br>output: (1, 64, 13310)<br>Linear input: (1, 64)<br>depth:2<br>output: (1, 78)<br>MaxPool1d input: (1, 64, 13310)<br>depth:2<br>output: (1, 64, 6655)<br>output-tensor<br>(1, 78)<br>depth:0<br>Total trainable parameters: 250,382<br>ConvBlock (x 9)<br>**----- End of picture text -----**<br>


**Extended Data Fig. 2 | Visualization of the RiboNN model architecture.** Shown is a layer-by-layer graph of the RiboNN architecture, with input/output dimensions labeled for each layer. The ConvBlock in the broken-line box was 

applied 10 times in total to compress the sequence length. Light yellow nodes reflect input/output tensors, light blue nodes reflect functions, light green nodes reflect modules and numbers in parentheses reflect tensor dimensions. 

Nature Biotechnology 

**Article** 

https://doi.org/10.1038/s41587-025-02712-x 

|Mean TE<br>C643<br>primary macrophages<br>HepG2<br>muscle tissue<br>THP 1<br>Mutu<br>BRx 142<br>Huh7<br>skeletal muscle<br>Kidney normal tissue<br>U2392<br>Primary human bronchial epithelial cells<br>PANC1<br>normal brain tissue<br>human brain tumor<br>HSB2<br>iPSC differentiated dopamine neurons<br>fibroblast<br>12T<br>RD CCL 136<br>WTC 11<br>HSPCs<br>WM902B<br>K562<br>SH SY5Y<br>hESC<br>Huh 7 5<br>Cybrid cells<br>A2780<br>SW480TetOnAPC<br>ccRCC<br>Primary CD4+ T cells<br>ZR75 1<br>MCF10A ER Src<br>early neurons<br>MD55A3<br>cardiac fibroblasts<br>Calu 3<br>PATU 8902<br>neuronal precursor cells<br>108T<br>MOLM 13<br>RPE 1<br>HCC tumor<br>HEK293<br>H1933<br>PC3<br>Molt 3<br>HAP 1<br>MCF10A<br>U2OS<br>megakaryocytes<br>BJ<br>U 251<br>neurons<br>A549<br>WI38<br>HCC adjacent normal<br>HEK293T<br>U 343<br>HCT116<br>Vero 6<br>H9 hESC<br>LuCaP PDX<br>MCF7<br>normal prostate<br>PC9<br>HeLa<br>H1 hESC<br>LCL<br>HeLa S3<br>MDA MB 231<br>CRL 1634<br>MM1 S<br>T47D<br>OSCC<br>SUM159PT<br>HMECs<br>0.6<br>1<br>Fraction of<br>detectable genes<br>0<br>5.0<br>Median<br>coverage|RiboNN RiboNN (no codons)<br>RiboNN (5’ UTR-anchored)<br>Saluki<br>0<br>0.25<br>0.50<br>0.75<br>r2on held-out fold|
|---|---|



**Extended Data Fig. 3 | See next page for caption.** 

Nature Biotechnology 

**Article** 

https://doi.org/10.1038/s41587-025-02712-x 

## **Extended Data Fig. 3 | Performance of deep learning models on all human** 

**cell types.** These panels mirror those shown in Supplementary Fig. 4, except they show the performance of multitask deep learning models with one of four architectures: (1) our final RiboNN architecture, (2) our RiboNN architecture, ablating the input channel recording codon positions, (3) our RiboNN architecture, anchoring all mRNAs at their 5′ end instead of at start codons and (4) the Saluki architecture[7] , removing the splice site input channel. For each architecture, the r[2] values were measured on ten held-out CV folds (n = 10,242 

total genes among the ten folds). The center of the boxes corresponds to the median (the 50th percentile). The lower and upper hinges correspond to the first and third quartiles (the 25th and 75th percentiles). The upper whisker extends from the hinge to the largest value no further than 1.5× IQR (interquartile range, or distance between the first and third quartiles) from the hinge. The lower whisker extends from the hinge to the smallest value at most 1.5× IQR of the hinge. Data beyond the end of the whiskers are plotted individually. 

Nature Biotechnology 

**Article** 

https://doi.org/10.1038/s41587-025-02712-x 

**==> picture [501 x 653] intentionally omitted <==**

**----- Start of picture text -----**<br>
b<br>   r [2]  = 0.59<br>Median Fraction of<br>coverage detectable genes r [2]  on held-out fold 3    r = 0.77<br>rho = 0.76<br>2<br>Kidney 1<br>CD4 T cells<br>Cerebellum 0<br>Fetal cortex<br>Dentate gyrus −1<br>Epidermal basal cells<br>Hippocampal −2<br>Epiblast like cells<br>Heart −0.5 0 0.5 1 1.5<br>CGR8 mESC<br>RF8 mESC CV fitted model prediction,<br>Mouse RiboNN<br>KH2 mESC c<br>Testis    r [2]  = 0.53<br>ES cell derived neurons 3    r = 0.73<br>Mammary tissue<br>rho = 0.73<br>v6 5 mESC 2<br>Liver<br>MN1 cells 1<br>Lymphoid ba/f3 cells<br>J1 mESC 0<br>Neuro2a<br>−1<br>Neurons derived from CGR8 ESCs<br>Embryonic stem cells −2<br>E14Tg2a mESC<br>Lung −0.5 0 0.5 1 1.5<br>Primary cortical neurons CV fitted model prediction,<br>Neural tube Human RiboNN<br>Tibialis anterior tissue d<br>Mouse eye<br>Bone marrow macrophage<br>NSC<br>Embryonic fibroblast 2<br>Brain<br>Forelimbs 1<br>Skeletal muscle<br>E14 mESC 0<br>RAW264 7<br>Ileum −1<br>Forebrain<br>B16 melanoma cell −2<br>Duodenum 0.2 0.5 1 2 5 10 20 50 100<br>R1/E mESC<br>T ALL Max homology % of<br>Skin squamous tumours e human to mouse mRNAs<br>P19<br>Gastrocnemius tissue<br>3T3<br>Neutrophils 2<br>Epididymal white fat<br>Mouse back skins<br>1<br>4T1<br>Subcutaneous white fat<br>Immortalized mouse keratinocyte 0<br>KRPC A cells<br>Interscapular brown fat<br>HFSC −1<br>Quadriceps muscle<br>Dorsal section of lumbar spinal cord 0.2 0.5 1 2 5 10 20 50 100<br>Primary Keratinocytes Max homology % of<br>Striatal cells mouse to human mRNAs<br>Pancreas<br>A3 1 mESC<br>Flt3L DC<br>Resting state T cells<br>DRG neuronal culture<br>Bone marrow regulatory dendritic cells<br>R1 mESC<br>Bone marrow primary dendritic cells<br>mean TE<br>Pearson correlation between “Fraction of detectable genes” and RiboNN r [2] : 0.46<br>Spearman correlation between “Fraction of detectable genes” and RiboNN r [2] : 0.43<br>Pearson correlation between “Median coverage” and RiboNN r [2] : 0.22<br>Spearman correlation between “Median coverage” and RiboNN r [2] : 0.41<br>0 2 4 6 0.4 0.6 0.8 1.0 0.0 0.2 0.4 0.6<br>Mean TE (human)<br>Mean TE (mouse)<br>mean TE and mouse model<br>Prediction error between  human<br>mean TE and human model<br>Prediction error between mouse<br>**----- End of picture text -----**<br>


## **a** 

**Extended Data Fig. 4 | See next page for caption.** 

Nature Biotechnology 

**Article** 

https://doi.org/10.1038/s41587-025-02712-x 

**Extended Data Fig. 4 | Performance of RiboNN on mouse cell types. a** , These panels mirror those shown in Supplementary Fig. 4, except they show the performance of our multitask RiboNN model on mouse cell types using r[2] measured on ten held-out CV folds (n = 10,242 total genes among the ten folds). The center of the boxes corresponds to the median (the 50th percentile). The lower and upper hinges correspond to the first and third quartiles (the 25th and 75th percentiles). The upper whisker extends from the hinge to the largest value no further than 1.5× IQR (interquartile range, or distance between the first and third quartiles) from the hinge. The lower whisker extends from the hinge to the smallest value at most 1.5× IQR of the hinge. Data beyond the end of the whiskers are plotted individually. **b** , **c** , Scatter plots showing the relationships between our mouse RiboNN predictions to the observed mean TEs for human mRNAs ( **b** ) as 

well as the relationships between our human RiboNN predictions to the observed mean TEs for mouse mRNAs ( **c** ). Pearson (r) and Spearman ( _ρ_ ) correlation coefficients are also shown. **d** , **e** , Scatter plots showing the relationships between sequence homology, considering the interspecies pair of mRNAs with the maximum homology, and the residual prediction error between the TE from one species and TE predicted from the alternative species. This was shown for human ( **d** ) and mouse ( **e** ) mean TE data. ‘Max homology %’ was computed as follows: (1) all human–mouse mRNA pairs were locally aligned using the ‘pairwiseAlignment’ function from the Biostrings (version 2.70.2) R package[129] (‘match: 1, mismatch: −3, gap open: −2 and gap extend: −1’) and (2) for each mRNA, the final value was computed using the highest scoring alignment from the other species, calculating the maximum homology score divided by mRNA length. 

Nature Biotechnology 

**Article** 

https://doi.org/10.1038/s41587-025-02712-x 

**==> picture [520 x 570] intentionally omitted <==**

**----- Start of picture text -----**<br>
a b c<br>1:+250 −250:0 1:+250 −250:−1 1:+250 −250:0 1:+250 −250:−1<br>10 8 High 10<br>Medium<br>Low<br>8 6 Very low 8<br>6 6<br>4<br>4 4<br>High<br>Medium<br>2 Low 2 2<br>Very low<br>0 0 0<br>5' UTR ORF 3' UTR 5' UTR ORF 3' UTR 5' UTR ORF 3' UTR<br>d Human e Mouse<br>Rank 5' UTR ORF 3' UTR Rank 5' UTR ORF 3' UTR<br>1 1<br>2 2<br>3 3<br>4 4<br>5 5<br>6 6<br>7 7<br>8 8<br>9 9<br>10 10<br>11 11<br>12 12<br>13 13<br>14 14<br>15 15<br>1:+50 50:0− 1:+50 50:0−<br>−3abs(Attribution score) x 10 −3abs(Attribution score) x 10 −3abs(Attribution score) x 10<br>**----- End of picture text -----**<br>


**Extended Data Fig. 5 | Interpretation of human and mouse RiboNN models. a** , Attribution score plot for human RiboNN model focusing on specific regions along valid mRNAs (defined in Methods). The windows include the first 50 nt of the 5′ UTR, 50 nt upstream to 250 nt downstream of the start codon, 250 nt upstream and 250 nt downstream of the stop codon and the last 250 nt of the 3′ UTR. The absolute values of attribution scores were averaged across all valid mRNAs, which were grouped into one of four equally sized bins according to their 

mean TE. **b** , Metagene plot for the absolute value of attribution scores derived from the mouse RiboNN model, averaged across all mRNAs, for percentiles along the 5′ UTR, CDS and 3′ UTR. mRNAs were grouped into one of four equally sized bins according to their mean TE. **c** , Same as **a** , except it reflects results from the mouse RiboNN model. **d** , **e** , Enriched motifs learned by human ( **d** ) and mouse ( **e** ) RiboNN models for each functional region of mRNA. Motifs are ranked by the number of seqlets[67] supporting each motif. 

Nature Biotechnology 

**Article** 

https://doi.org/10.1038/s41587-025-02712-x 

**==> picture [517 x 257] intentionally omitted <==**

**----- Start of picture text -----**<br>
a b<br>3 R<br>6 r = 0.95 N<br>W<br>rho = 0.9<br>D<br>r = −0.59<br>4 M 2.5 rho = −0.61<br>A<br>2 T I YK HydrophobicHydropathy 2 P<br>V G Hydrophilic<br>Neutral<br>0 P F E 1.5 L<br>Charge E<br>Positive C S T<br>−2 CQ S L NegativeNeutral 1 H Q I YV K G A D<br>−4 H F M<br>R<br>0.5 N<br>W<br>−6 −4 −2 0 2 4 −6 −4 −2 0 2 4<br>RiboNN mean amino acid influence, Human (x 10 [−3] ) RiboNN mean amino acid influence, Human (x 10 [−3] )<br>−3)<br>u et al., 2019)<br>A-site ribosome occupancy,<br>CHX/TIG-treated (W<br>RiboNN mean amino acid influence, Mouse (x 10<br>**----- End of picture text -----**<br>


**==> picture [285 x 305] intentionally omitted <==**

**----- Start of picture text -----**<br>
c<br>K<br>0.05 r = 0.78 M G A<br>rho = 0.77<br>V<br>D<br>I Y Hydropathy<br>F E Hydrophobic<br>Hydrophilic<br>0.00 Neutral<br>T<br>W<br>N<br>Charge<br>R P Positive<br>Q L Negative<br>Neutral<br>−0.05<br>H C<br>S<br>−6 −4 −2 0 2 4<br>RiboNN mean amino acid influence, Human (x 10 [−3] )<br>orrest et al, 2020)<br>(F<br>Mean codon stability coefficient<br>**----- End of picture text -----**<br>


**Extended Data Fig. 6 | Amino acid-level-based correlation among codon influence scores. a** – **c** , Scatter plots showing the relationship between the amino acid-level-based codon influence (that is, the predicted effect size of each inserted codon, averaged across all positional bins and across codons for each amino acid) from the human RiboNN model and the mouse model ( **a** ), A-site ribosome occupancy scores[69] ( **b** ) and mean codon stability coefficients[49] 

( **c** ). Pearson (r) and Spearman ( _ρ_ ) correlation coefficients are also shown. The properties of amino acids are labeled by different colors for hydrophobicity and by different shapes for charge. The error bar represents the standard error across codons encoding the same amino acid. To compute amino acid-level scores, we computed the mean score among codons encoding the same amino acid. All 61 non-stop codons were included in the amino acid-based analysis. 

Nature Biotechnology 

**Article** 

https://doi.org/10.1038/s41587-025-02712-x 

## **a** 

**==> picture [498 x 497] intentionally omitted <==**

**----- Start of picture text -----**<br>
uAUG loss<br>0.02<br>0.01<br>0<br>0.04<br>Gain<br>0.02<br>Loss<br>0<br>0.04<br>A<br>C<br>0<br>G<br>U −0.04<br>50 100 150 200 250 300<br>RDH12  5' UTR (324nt) -123C>T: decreased TE<br>b<br>uAUG loss<br>0.04<br>0.02<br>0<br>0.10<br>0.05 Gain<br>Loss<br>0<br>0.1<br>A<br>C<br>0<br>G<br>U −0.1<br>50 100 150 200 250 300 350 400<br>ENG  5' UTR (401nt) -127C>T: decreased TE -10C>G/T: decreased TE<br>-142A>G/T: decreased TE-142A>C: increased TE [-79C>G/T: decreased TE] -9G>A: decreased TE<br>-68G>C/T: increased TE<br>c<br>0.01<br>0<br>0.02<br>Gain<br>Loss<br>0<br>A 0.2<br>C<br>0<br>G<br>U −0.2<br>50 100 150 200 250<br>FGF13  5' UTR (250nt) -32C>G/A: decreased TE<br> ∆TE<br>Predicted<br> ∆TE<br>Predicted<br> ∆TE<br>Predicted<br>**----- End of picture text -----**<br>


**Extended Data Fig. 7 | In silico mutagenesis of disease-associated gene 5′ UTRs. a** – **c** , In silico mutagenesis of 5′ UTR regions of _RDH12_ ( **a** ), _ENG_ ( **b** ) and _FGF13_ ( **c** ). Positions of wild-type uAUG are highlighted in purple at the top. The 

known disease-associated variants are boxed. Single-point mutations resulting in predicted TE differences are shown alongside annotations reflecting the corresponding gain or loss of TE. 

Nature Biotechnology 

**Article** 

https://doi.org/10.1038/s41587-025-02712-x 

**==> picture [48 x 8] intentionally omitted <==**

**----- Start of picture text -----**<br>
uAUG loss<br>**----- End of picture text -----**<br>


**==> picture [502 x 310] intentionally omitted <==**

**----- Start of picture text -----**<br>
0.01<br>0<br>0.02<br>Gain<br>Loss<br>0<br>A 0.2<br>C<br>0<br>G<br>U<br>−0.2<br>100 200 300 400 500 600<br>BCL2L13  5' UTR (682nt)<br>uAUG loss<br>0.01<br>0<br>0.02<br>Gain<br>Loss<br>0<br>A 0.2<br>C<br>0<br>G<br>U<br>−0.2<br>-94G>A: increased TE BCL2L13  5' UTR (−100:−1)<br>TE<br>Predicted ∆<br>TE<br>Predicted ∆<br>**----- End of picture text -----**<br>


**Extended Data Fig. 8 | In silico mutagenesis of disease-associated gene 5′ UTRs.** Continuation of results from Extended Data Fig. 7, except with _BCL2L13_ . 

Nature Biotechnology 

**Article** 

https://doi.org/10.1038/s41587-025-02712-x 

**==> picture [516 x 649] intentionally omitted <==**

**----- Start of picture text -----**<br>
a uAUG loss<br>0.01<br>0<br>0.04<br>Gain<br>Loss<br>0<br>0.05<br>A<br>C<br>0<br>G<br>U −0.05<br>20 40 60 80 100 120 140 160<br>ADAM32  5' UTR (170 nt) −61C>T: decreased TE<br>b<br>0.01<br>0<br>0.02<br>Gain<br>Loss<br>0<br>A 0.02<br>C<br>0<br>G<br>U −0.02<br>25 50 75 100 125 150 175<br>NUMA1 5' UTR (187 nt) −36G>T: decreased TE<br>c<br>uAUG loss<br>0.02<br>0<br>0.04<br>Gain<br>Loss<br>0<br>A 0.04<br>C<br>0<br>G<br>U −0.04<br>50 100 150 200<br>−212G>A: decreased TE COMT 5' UTR (243 nt)<br>d<br>0.001<br>0<br>0.004<br>Gain<br>Loss<br>0<br>0.01<br>A<br>C<br>0<br>G<br>U −0.01<br>5 10 15 20<br>QARS 5' UTR (24 nt)<br>−14C>T: increased TE<br>PredictedΔTE<br>PredictedΔTE<br>PredictedΔTE<br> ΔTE<br>Predicted<br>**----- End of picture text -----**<br>


**Extended Data Fig. 9 | In silico mutagenesis of cancer-associated gene 5′ UTRs. a** – **d** , In silico mutagenesis of 5′ UTR regions of _ADAM32_ ( **a** ), _NUMA1_ ( **b** ), _COMT_ ( **c** ) and _QARS_ ( **d** ). Positions of wild-type uAUG are highlighted in purple at the 

top. The known cancer-associated variants are boxed. Single-point mutations resulting in predicted TE differences are shown alongside annotations reflecting the corresponding gain or loss of TE. 

Nature Biotechnology 

**Article** 

https://doi.org/10.1038/s41587-025-02712-x 

**==> picture [518 x 342] intentionally omitted <==**

**----- Start of picture text -----**<br>
0.04<br>0<br>0.04<br>Gain<br>Loss<br>0<br>A 0.05<br>C<br>0<br>G<br>U −0.05<br>50 100 150 200 250 300<br>AKT3 5' UTR (316 nt) −75G>A: increased TE<br>0.004<br>0<br>0.01<br>Gain<br>Loss<br>0<br>A 0.01<br>C<br>0<br>G<br>U −0.01<br>20 40 60 80 100<br>−75G>A: increased TE AKT3 5' UTR (-100:-1)<br>PredictedΔTE<br>PredictedΔTE<br>**----- End of picture text -----**<br>


## 

**Extended Data Fig. 10 | In silico mutagenesis of cancer-associated gene 5′ UTRs.** Continuation of results from Extended Data Fig. 9, except with _AKT3_ . 

Nature Biotechnology 

**==> picture [228 x 36] intentionally omitted <==**

**==> picture [365 x 47] intentionally omitted <==**

**==> picture [527 x 375] intentionally omitted <==**

**==> picture [76 x 61] intentionally omitted <==**

**==> picture [570 x 792] intentionally omitted <==**

**==> picture [41 x 32] intentionally omitted <==**

**==> picture [520 x 72] intentionally omitted <==**

