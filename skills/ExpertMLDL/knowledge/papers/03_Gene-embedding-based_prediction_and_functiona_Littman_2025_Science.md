# 1 Gene-embedding-based prediction and functional 2 evaluation of perturbation expression responses with 3 PRESAGE 

4 

5 Russell Littman[1,] *, Jacob Levine[2,] *, Sepideh Maleki[2] , Yongju Lee[1] , Vladimir Ermakov[2] , Lin Qiu[2,3,+] , 6 Alexander Wu[2] , Kexin Huang[1,4,+] , Romain Lopez[1,5,6,+] , Gabriele Scalia[2] , Tommaso Biancalani[2] , 7 David Richmond[2] , Aviv Regev[1,#] , Jan-Christian Hütter[2,# ] 

8 

9 

10 

11 

12 

13 

14 

15 

16 

1Genentech Research and Early Development, Genentech, South San Francisco, CA, USA 

2gRED Computational Sciences (gCS), Genentech, South San Francisco, CA, USA 3Present address: Meta AI, Menlo Park, CA, USA 

4Present address: Department of Computer Science, Stanford University, Stanford, CA, USA 

5Department of Genetics, Stanford University, Stanford, CA, USA 

6Present address: Courant Institute of Mathematical Sciences, New York University, New York, NY, USA *Equal contribution,[+] Work performed while employed at Genentech 

#Correspondence: {huetter.janchristian-klaus, regev.aviv}@gene.com 

17 

## Abstract 

18 Understanding the impact of genetic perturbations on cellular behavior is crucial for biological 19 research, but comprehensive experimental mapping remains infeasible. We introduce PRESAGE 20 (Perturbation Response EStimation with Aggregated Gene Embeddings), a simple, modular, and 21 interpretable framework that predicts perturbation-induced expression changes by integrating 22 diverse knowledge sources via gene embeddings. PRESAGE transforms gene embeddings 23 through an attention-based model to predict perturbation expression outcomes. To assess model 24 performance, we introduce a comprehensive evaluation suite with novel functional metrics that 25 move beyond traditional regression tasks, including measures of accuracy in effect size 26 prediction, in identifying perturbations with similar expression profiles (phenocopy), and in 27 prediction of perturbations with the strongest impact on specific gene set scores. PRESAGE 28 outperforms existing methods in both classical regression metrics and our novel functional 29 evaluations. Through ablation studies, we demonstrate that knowledge source selection is more 30 critical for predictive performance than architectural complexity, with cross-system Perturb-seq 31 data providing particularly strong predictive power. We also find that performance saturates 32 quickly with training set size, suggesting that experimental design strategies might benefit from 33 collecting sparse perturbation data across multiple biological systems rather than exhaustive 34 profiling of individual systems. Overall, PRESAGE establishes a robust framework for advancing 35 perturbation response prediction and facilitating the design of targeted biological experiments, 36 significantly improving our ability to predict cellular responses across diverse biological systems. 

37 

1 

## 38 

## Introduction 

39 Understanding the effect of genetic perturbations on a biological system is a fundamental and 40 challenging problem in biological research[1] , and the basis of genotype to phenotype mapping. 41 For example, in cell and tissue biology, genetic perturbation experiments can identify causality in 42 molecular pathways and circuits, and in human genetics, they help associate genotypic variation 43 to physiological traits, including the risk of disease onset or progression. 

- 44 

45 Advances in high-throughput genetic screens, including CRISPR screens, have made it possible 46 to assess the impact of thousands of perturbations of large numbers of phenotypes in a single 47 pooled experiment. For example, Perturb-seq experiments[2,3] that combine pooled genetic 48 screens with single cell profiles of RNA, chromatin, or proteins can assess tens of thousands of 49 perturbations (or more) each for many thousands of phenotypes. Similarly, optical pooled 50 screens[4] can assess the impact of each perturbation on multiple cellular imaging features, as well 51 as associated molecular features[5–8] . These methods have accelerated the systematic mapping of 52 genotypes to molecular and cellular phenotypes at unprecedented scale. 

- 53 

54 Nonetheless, the relevant biological space of gene perturbations (including combinations), 55 conditions and cellular contexts far exceeds experimental capacity, or even the number of 56 available cells for experimentation[9] , making the possibility of exhaustive data collection infeasible. 57 Nonetheless, large-scale and complex readouts may open the way to bridge this gap, by 58 combining experimental data with computational modeling. One strategy relies on more efficient 59 experimental designs, such as compressed Perturb-Seq followed by computational decoding, that 60 can improve scale ~10 fold[10] (albeit with some loss of information[10] ), but not nearly to the extent 61 needed to match biological scope. Another approach is to maximize the useful information from 62 any given experiment, by focusing on the perturbations most likely to be informative (i.e., impact 63 phenotypes) in a given biological context, either by prior biological knowledge or through a 64 computational model informed by prior biological data from the same or other systems[11,12] . While 65 this approach is robust when the phenotype of interest is known a priori and straightforward to 66 measure, it is less effective in an exploratory setting. A third strategy is to develop predictive 67 models of cellular response to perturbation (sometimes referred to as "virtual cells") trained on 68 previously obtained data that can generalize to novel systems[13] . Such models can be used to 69 nominate target genes for follow-up validation experiments or enable more efficient experimental 70 design through “lab in the loop” frameworks. Importantly, the successful application of this 71 strategy fundamentally depends on the predictive accuracy[14] of the “virtual cell” model and on 72 efficient experimental design strategies that can improve its predictive performance within the 73 resource constraints of experimental data collection. 

74 

75 Given the enormous impact that such a “virtual cell” model would have, there have been 76 numerous efforts in recent years that aim to predict the effects of single-gene perturbations (and 77 sometimes gene pairs) from a limited set of observed perturbations in the same system. Either 78 explicitly or implicitly, these methods all rely on prior information about gene-gene relationships 79 to predict unobserved perturbations from observed ones. For example, GEARS[15] , AttentionPert[16] 80 and biolord[17] rely on the Gene Ontology (GO)[18] and co-expression patterns in the underlying 

- 81 perturbation dataset, while single-cell foundation models like Geneformer[19] , scGPT[20] and 82 xTrimoscFoundation-alpha[21 ] utilize co-expression information learned during pre-training. Some 83 approaches, such as GenePert[22] and scLAMBDA[23] , draw on information encoded in large 84 language model (LLM) embeddings of gene names[24] , while others, such LPM[25] , rely exclusively 85 on combining information from other perturbation datasets. Some methods combine a small 86 number of these knowledge sources, such as Prophet[26] (perturbation data, co-expression, and 87 coding sequence of gene in question) and scGenePT[27] (co-expression and LLM embeddings). 88 Notably, the lab-in-the-loop method IterPert[14] combines a variety of knowledge sources, but only 89 to augment an existing “virtual cell” (e.g. GEARS) used to drive iterative experimental design, not 90 to directly improve predictive performance of the underlying model. 

- 91 

- 92 There are two general limitations of these approaches. First, while the choice of knowledge source 93 likely has a large impact on the predictive performance of these methods[15,28] , many proposed 94 architectures are highly specific to their employed knowledge source[29] , posing practical limits to 95 exploiting additional knowledge sources. These architectures range from simple linear regression 96 models[22,30] through graph neural networks (GNNs)[15,16] to transformer architectures[19–21] and 97 generative models using optimal transport (OT)[31,32] . Second, current evaluation methodologies 

- 98 and benchmarks have limited depth and practical relevance, such that prior work has questioned 99 the efficacy of these models compared to uninformative baselines[33] . In particular, commonly used 

- 100 evaluation metrics like mean squared error of entire profiles do not easily translate to assessing 101 these methods' utility in practice[25,32] , partly because many phenotypic impacts are unchanged or 102 easily predictable by a baseline, whereas biological insights may often be derived from the impact 103 on a handful of outlier features. Moreover, it is often unclear what experimental design choices — 104 such as the desired tradeoff between diversity of biological systems, number of perturbations, 105 and accuracy of measurement (number of profiled cells) — are optimal for building a performant 106 “virtual cell” utilizing a specific prediction method. 

- 107 

108 Here, we develop Perturbation Response EStimation with Aggregated Gene Embeddings 109 (PRESAGE) to predict the effects of unseen single-gene perturbations on expression profiles in 110 a cell system. PRESAGE is built on a simple, modular, and interpretable framework that maps 111 knowledge-source-derived gene embeddings to perturbation outcomes, making it straightforward 112 to extend to additional knowledge sources and to attribute predictions to individual knowledge 113 sources. We also introduce an extensive evaluation framework that incorporates both traditional 114 regression metrics and application-based metrics that assess a method's practical utility in diverse 115 phenotype identification tasks. Using this framework, we demonstrate that PRESAGE 116 outperforms all established methods on these tasks and that it performs particularly well in an 117 experimental design setting featuring multiple targeted Perturb-seq screens across biological 118 systems. Together, these advances establish PRESAGE as a promising new standard in both 119 performance and evaluation rigor for predicting Perturb-seq outcomes. 120 

## 121 Results 

122 _Leveraging gene embeddings for perturbation prediction_ 

123 

124 The PRESAGE framework consists of two major parts. First, it integrates heterogeneous prior 125 knowledge sources by transforming gene identities into multidimensional embedding vectors for 126 each knowledge source and combining them. Next, using Perturb-seq data from a subset of 127 genes observed in the model system of interest, the PRESAGE model is trained to predict the 128 expression response of unobserved genetic perturbations in the same system. When applied, 129 PRESAGE effectively generates an _in silico_ genome-wide Perturb-seq experiment from a real-life 130 targeted Perturb-Seq experiment ( **Fig. 1a, Methods** ). 

- 131 

132 Two straightforward strategies were sufficient to produce informative gene embeddings across 133 diverse knowledge sources. For graph-structured knowledge sources of biological relationships 134 (e.g., GO[18,34] , Reactome[35] , STRING[36] ), we computed node embeddings with node2vec[37] for all 135 nodes corresponding to genes. For tabular/structured data (with one dimension corresponding to 136 gene identities and the other to features), such as embeddings derived from machine learning 137 models (e.g., ESM[38] , BioGPT[39] ), from Perturb-Seq in other systems, and from other perturbation 138 assays (e.g., Optical Pooled Screens[40,41] , viability screens[42] ), we apply principal component 139 analysis (PCA) and extract the principal component (PC) scores corresponding to each gene 140 identity ( **Methods** ). In total, PRESAGE combines gene embeddings from 40 open-source 141 knowledgebases or datasets (mostly CC-BY) and can be readily extended with additional ones 142 provided by the user. Promisingly, simply concatenating all available embeddings yields a gene 143 embedding space that shows concordance with gene embeddings from a Perturb-seq data set 144 ( **Fig. 1b** , **Extended Data Fig. 1** ), suggesting the presence of relevant signals that can be further 145 refined by a predictive model. 

- 146 

147 For training and prediction on a specific perturbation dataset, PRESAGE processes the gene 148 embeddings further through several stages ( **Fig. 1c, Methods** ). First, the embeddings for a given 149 perturbed gene are transformed into a common latent space using source-specific mappings, 150 each parametrized by a feed-forward neural network. Next, PRESAGE computes a weighted 151 average of the transformed gene embeddings, guided by an attention framework that combines 152 both perturbation-specific and global weights. To generate a perturbation profile for the perturbed 153 gene, a linear layer transforms this averaged embedding into predicted log fold changes. The 154 entire model is trained end-to-end via backpropagation using mean squared error (MSE) loss on 155 the log fold changes. Finally, PRESAGE predicts the expression profile under new unseen 156 perturbations based on a limited set of observed perturbations in a biological system of interest, 157 enabling identification of genes with desired phenotypes, and completing the limited screen to a 158 genome-scale one. 

159 

- 160 _PRESAGE outperforms existing methods in both prior and novel evaluation metrics_ 

- 161 

162 To explore the accuracy of PRESAGE and existing methods, we focus on the prediction of held163 out genetic perturbations in the five largest Perturb-seq datasets that are publicly available to date 

- 164 (80/20 train/test splits using five-fold cross validation, **Methods** , and see below for comprehensive 

- 165 downsampling analysis). Four of the datasets are limited to essential gene perturbations in 166 different cell lines (K562, RPE1, Jurkat, HepG2, each containing ~2,000 perturbed genes)[3,43] 

- 167 while one is genome-scale (~10,000 perturbations) in K562 cells. All employ CRISPRi knockdown 168 perturbations. Since the essential genes screens were performed using the same perturbation 169 library, we could investigate the effect of including additional prior perturbation information from 170 different systems, facilitated by the modular nature of PRESAGE. To this end, we introduce a 171 variant of our model, PRESAGE (+Perturb-seq), which is provided with embeddings derived from 172 some of the other perturbation datasets in addition to the default knowledge sources ( **Extended** 173 **Data Fig. 2** , **Methods** ). 

- 174 

175 We compared PRESAGE to a representative selection of baseline methods: the mean of all 176 perturbations in the training data[33] ("Mean"), which should be uninformative of perturbation177 specific responses when evaluating predictive performance within a single dataset; GEARS, a 178 framework based on Graph Neural Networks (GNN) using GO as knowledge source; scGPT[15] , a 179 single-cell foundation model[20] fine-tuned for perturbation prediction; and scLAMBDA[23] , a deep 180 generative model using large language model (LLM)-derived embeddings as knowledge source[22] 

- 181 

182 First, we compare methods following a common established practice[15] , where we subset each 183 dataset to perturbations with a strong overall effect ( **Methods** ) and report the MSE on the top 20 184 differentially expressed genes (DEGs) per perturbation, normalized by the MSE of predicting no 185 expression changes ("relative MSE"). Despite its simpler architecture, PRESAGE outperforms all 186 other methods. Importantly, incorporating Perturb-seq data from other systems as an additional 187 knowledge source provides a substantial performance boost ( **Extended Data Fig. 3** ), suggesting 188 that PRESAGE should continue to improve as additional Perturb-seq data become available. 

- 189 

190 However, there are three conceptual problems with this evaluation strategy. First, restricting 191 evaluation to the top 20 DEGs per perturbation risks focusing on a very small subset of the 192 expression response, which may reflect only one or few aspects of the cell’s phenotypes affected 193 by perturbations. Multiple prior Perturb-Seq studies showed that responding genes (phenotypes) 194 typically group by shared responses (across perturbations) and each perturbation typically affects 195 multiple such programs[9] . Some of those programs may have much stronger effect sizes across 196 all their genes (e.g. one program dominates six others in Frangieh et al.[44] ). In this scenario, a top197 20 DEG approach would have remained blind to all other phenotypes. Thus, we revised our focus 198 to the **union** of the top 20 DEGs across all perturbations in the dataset, excluding uninformative 199 noisy features while still capturing the overall response. Second, restricting evaluations to 200 perturbations with strong effect for both training and testing is unrealistic, as this information is 201 not available _a priori_ . Instead, we eliminated this pre-filtering step, and we directly assess the 202 model's capability to predict effect size. Third, investigating error metrics per perturbation revealed 203 a strong linear correlation between perturbation effect size and the relative MSE metric ( **Fig. 2b** 204 **Extended Data Fig. 4** ), a relationship less apparent in previous analyses using energy distance[45] 205 effectively upweighting perturbations with large effect sizes during evaluation. To address this, 206 we quantified the directional alignment between predicted and ground truth responses via cosine 207 similarity when centered at the mean perturbation response. 

208 209 While the cosine similarity shows only mild positive correlation with perturbation effect size ( **Fig.** 210 **2c** , **Methods** ) — as expected, since stronger effects may be easier to learn — it requires careful 211 handling of perturbations with small effect sizes due to the instability of cosine similarity near the 212 origin. To address these limitations, we propose a two-stage evaluation framework that first 213 identifies perturbations causing significant global expression shifts through a non-parametric test 214 ( **Fig. 2d** , **Methods** ). This enables evaluation of two complementary predictive capabilities: ( **1** 215 effect size prediction, measured by the area under the receiver operating characteristic curve 216 (AUROC) using the Euclidean norm of predicted expression as a score, and ( **2** ) response 217 direction prediction, measured by the average cosine similarity over all perturbations with a 218 significant effect. This framework provides a more comprehensive assessment of model 219 performance, while addressing the instability concerns for small effect sizes, advancing beyond 220 previous approaches that focused on statistical significance of individual genes instead of overall 221 effects[46,47] . 222 223 In this enhanced evaluation framework, PRESAGE outperformed other methods in predicting 224 effect size, exceeding the next-best method, scLAMBDA, by 6–10% ( **Fig. 2e** ). This margin widens 225 to more than 20% when PRESAGE has access to Perturb-seq experiments from other cell lines, 226 achieving an average AUROC of over 0.85 on the essential genes datasets. Notably, the GEARS 227 and scGPT baselines barely exceed random performance (AUROC ≈ 0.5) on some datasets, 228 highlighting the importance of evaluating effect size prediction as a distinct task. 229 230 Evaluating PRESAGE, we observed similarly superior performance on the prediction of the 231 direction of each perturbation response, with PRESAGE and its +Perturb-seq variant markedly 232 outperforming other methods, both for the top 20 DEGs per perturbation and for the union of the 233 top 20 DEGs. Methods generally had corresponding performance in both settings, except for 234 scGPT on all datasets and GEARS on the RPE1 dataset ( **Fig. 2f** ). We also performed a stratified 235 analysis on the genome-scale dataset, where predictive performance was tabulated separately 236 for perturbations of essential genes and non-essential genes ( **Extended Data Fig. 5** , **Methods** 237 When predicting on essential genes, PRESAGE and PRESAGE (+Perturb-seq) widened their 238 lead, outperforming scLAMBDA by 123.6% and 213.9%, respectively, highlighting the large gains 239 obtained by incorporating additional Perturb-seq datasets. On the other hand, when predicting on 240 non-essential genes, gains were more moderate (10.9% and 8.5% gains for PRESAGE and 241 PRESAGE (+Perturb-seq) relative to scLAMBDA) and predictive performance is overall lower 242 (~0.05 average cosine similarity, as compared to ~0.25 for PRESAGE on essential genes). This 243 is likely due to a combination of ( **1** ) weaker perturbation effects, ( **2** ) the higher dependence on 244 cell line identity of responses to perturbation in non-essential genes, and ( **3** ) no perturbations on 245 non-essential genes being contained in the Perturb-seq knowledge sources. 246 247 

Evaluating PRESAGE, we observed similarly superior performance on the prediction of the direction of each perturbation response, with PRESAGE and its +Perturb-seq variant markedly outperforming other methods, both for the top 20 DEGs per perturbation and for the union of the top 20 DEGs. Methods generally had corresponding performance in both settings, except for scGPT on all datasets and GEARS on the RPE1 dataset ( **Fig. 2f** ). We also performed a stratified analysis on the genome-scale dataset, where predictive performance was tabulated separately for perturbations of essential genes and non-essential genes ( **Extended Data Fig. 5** , **Methods** When predicting on essential genes, PRESAGE and PRESAGE (+Perturb-seq) widened their lead, outperforming scLAMBDA by 123.6% and 213.9%, respectively, highlighting the large gains obtained by incorporating additional Perturb-seq datasets. On the other hand, when predicting on non-essential genes, gains were more moderate (10.9% and 8.5% gains for PRESAGE and PRESAGE (+Perturb-seq) relative to scLAMBDA) and predictive performance is overall lower (~0.05 average cosine similarity, as compared to ~0.25 for PRESAGE on essential genes). This is likely due to a combination of ( **1** ) weaker perturbation effects, ( **2** ) the higher dependence on cell line identity of responses to perturbation in non-essential genes, and ( **3** ) no perturbations on non-essential genes being contained in the Perturb-seq knowledge sources. 

250 

248 _PRESAGE performance adapts to diverse knowledge sources and benefits greatly from additional_ 249 _Perturb-seq data_ 

251 To understand the relative contributions of prior knowledge selection and model architecture, we 252 performed ablation studies with several model variants. 

253 

254 First, to assess the impact of the neural network architecture, we compare PRESAGE with simpler 255 models operating on the concatenated embeddings: an elastic net regressor (PRESAGE (linear)) 256 and a _k_ -nearest neighbor ( _k_ -NN) regressor (PRESAGE (kNN)). While much of the predictive 257 performance is derived from the gene embeddings themselves, our neural network architecture 258 provides a moderate average boost of 3.6–8.1% in effect size prediction and a more substantial 259 13.6–30.9% enhancement in response direction prediction over these variants ( **Fig. 3a,b** ). 260 Further, a PRESAGE version with a larger parameter count ( **Methods)** improves the predictive 261 performance on the larger genome-scale K562 dataset relative to the smaller version used for the 262 essential gene screens ( **Extended Data Fig. 6** ). 

263 264 265 266 

264 Next, to evaluate PRESAGE's ability to leverage specific knowledge sources, we created variants 265 with access to only the GO knowledge graph (PRESAGE (GO)), GenePT embeddings 266 (PRESAGE (GenePT)), or scGPT gene embeddings (PRESAGE (scGPT)), matching the 267 knowledge sources used by GEARS, scLAMBDA, and scGPT, respectively. These PRESAGE 268 variants match or exceed the performance of their counterparts, demonstrating that the 269 PRESAGE architecture effectively leverages each of these diverse knowledge sources 270 ( **Extended Data Fig. 7** ). 

271 272 

272 We then assessed the impact of using Perturb-seq data as a knowledge source. A PRESAGE 273 variant using only Perturb-seq data (PRESAGE (Perturb-seq only)) outperforms basic PRESAGE 274 in both effect size prediction ( **Extended Data Fig. 8a** ) and response direction prediction 275 ( **Extended Data Fig. 8b** ), and combining Perturb-seq data with the other knowledge sources 276 (PRESAGE (+Perturb-seq)) further modestly improves performance on the response prediction 277 task (2.3% – 4.9%). This suggests that Perturb-Seq data, reflecting other immortalized or 278 transformed cell lines, hold the most relevant prior information for another cell line, compared to 279 information from prior biology knowledge or observational profiles (see **Discussion** ). Moreover, 280 PRESAGE should be able to seamlessly integrate additional Perturb-seq data as they become 281 available. 

282 

283 We also investigated whether certain features of the perturbed genes can explain PRESAGE's 284 performance. Visualizing response direction prediction performance on a Uniform Manifold 285 Approximation and Projection (UMAP) representation of the concatenated embedding space 286 (restricted to perturbed genes with a significant effect in the K562 dataset) reveals clusters of well287 predicted perturbations ( **Fig. 3c** , **Extended Data Fig. 9a** ). These clusters correlate with the 288 density of the embedding space as quantified by the average distance of each perturbed gene to 289 its _k_ -nearest neighbors ( _k_ -NNs) in the embedding space ( **Fig. 3d** , **Extended Data Fig. 9b** ). This 290 suggests that PRESAGE's performance depends on how many other perturbed genes with high 291 similarity to a given query gene are present in the knowledge source embeddings. Quantitatively, 

7 

292 there is a moderate linear relationship between the average _k_ -NN distance and predictive 293 performance (Pearson’s r = -0.51, **Fig. 3e** , **Extended Data Fig. 9c** ), with variance around the 294 trend line suggesting additional influencing factors, which could be, for example, cluster-specific 295 biological gene functions or other functional relationships poorly captured in the embeddings. 296 

297 Finally, we examine PRESAGE's sensitivity to training set size, evaluating both effect size 298 prediction ( **Fig. 3f** ) and response direction prediction ( **Fig. 3g** ). Both tasks show rapid 299 performance improvements up to 20% of the full dataset on all but the K562 genome-scale 300 dataset, followed by more gradual gains, with effect size prediction showing a flatter slope. For 301 the K562 genome-scale data, a much smaller (40%) sample already nearly saturates the signal. 302 As a practical reference point, we compare these results against baselines derived by 303 subsampling the test dataset to an average of 10 or 20 cells per genetic perturbation and using 304 the resulting average perturbation responses as predictions. Notably, PRESAGE's effect size 305 predictions often surpass the quality of 20-cell/perturbed gene subsampling, while its response 306 direction predictions typically match 10-cell/perturbed gene subsampling performance. These 307 results demonstrate that PRESAGE can already perform on par with a shallow Perturb-seq 308 screen, especially when provided Perturb-seq data across multiple biological systems. 

307 308 309 310 

## _Knowledge source attribution via attention scores_ 

311 312 313 314 

PRESAGE combines two mechanisms to assign attention weights to knowledge sources ( **Fig. 1c** , **Methods** ): ( **1** ) global weights (shared across genes) for each knowledge source are used to produce a weighted sum of the knowledge-source-specific gene embeddings (“global pooling”), and ( **2** ) the knowledge-source-specific gene embeddings are combined using a graph convolution layer[48] that assigns gene-specific weights to each knowledge source (“attention-based pooling”). The two resulting embedding vectors are combined in a weighted sum, increasing attention on informative priors, while suppressing uninformative ones for each dataset and perturbation. 

315 

316 317 318 319 

320 Analysis of the global prior weights reveals both shared patterns and distinctions across datasets 321 ( **Fig. 4a** ). Comparing across knowledge sources, PRESAGE’s global weights show that it 322 generally favors model-derived embeddings (e.g., ESM, BioGPT) and perturbation data (e.g., 323 OPS datasets) over classical knowledge graph-derived priors (e.g., MSigDB). A notable exception 324 is the GO Cellular Components (GO CC; e.g., compartments, complexes, etc.) knowledge graph, 325 which maintains high weights across all datasets. Comparing across datasets, the essential 326 genes datasets show largely consistent weighting patterns, particularly favoring GenePT, 327 BioGPT, and OPS datasets. In contrast, the genome-scale K562 dataset exhibits distinct 328 preferences, notably upweighting STRING and HeLa OPS, while downweighting several sources 329 highly ranked in other datasets (GenePT (Protein), BioGPT, GO CC, A549 OPS, and ESM). 

328 329 330 331 

Examining the attention scores for each genetic perturbation in the K562 essential genes dataset reveals varying patterns of knowledge source utilization ( **Fig. 4b** , **Extended Data Fig. 10** ): while some perturbed genes show uniform attention distributions, others display strong preferences for specific knowledge sources. To understand the biological basis of this heterogeneity, we performed GO enrichment analysis on the highly ranked perturbations per knowledge source 

332 

333 

334 335 

8 

336 ( **Methods** ). Notable examples from this analysis are that genes involved in transcription initiation 337 and RNA localization tend to focus on STRING (medium; which should capture complexes and 338 physical interactions highly relevant to the ribosome and translation), genes involved in Mediator 339 Complex and Nuclear Receptor Binding concentrate on DepMap gene perturbation effect 340 estimates, and genes related to exonuclease activity primarily attend to GenePT (Protein; which 341 may capture the relationships between enzymes). These biologically coherent patterns 342 demonstrate that PRESAGE's attention mechanism captures meaningful relationships between 343 gene function and knowledge sources. 

344 345 _PRESAGE accurately identifies perturbations with similar profiles_ 

346 347 While regression accuracy is a convenient global metric, it does not sufficiently reflect two key 348 use cases of Perturb-Seq data ( **Fig. 1a** ): ( **1** ) identifying perturbations that mimic the expression 349 response of another gene perturbation (“phenocopy task”), and ( **2** ) identifying perturbations with 350 the strongest impact on a gene set, reflecting a specific phenotype of interest (“gene set 351 phenotype task”). We next evaluated PRESAGE's ability to extrapolate from experimental data 352 for these practical downstream applications. 353 354 We first focused on the phenocopy task: identifying perturbations that mimic or “phenocopy” the 355 expression effect of an “anchor” or “target” perturbation ( **Fig. 5a** ), such as knockout of an 356 undruggable gene target. To this end, we compared the similarity between perturbations in 357 measured vs. PRESAGE-generated data, finding strong agreement ( **Fig., 5b,c** , **Extended Data** 358 **Fig. 11** ), particularly in capturing the correlation structure of strongly similar perturbations ( **Fig.** 359 **5c** ). Moreover, PRESAGE excelled at recalling the top 10 ground truth neighbors of each train 360 perturbation with significant global effect among the top 10 neighbors in the PRESAGE-generated 361 test data (‘recall at 10’) ( **Fig. 5d** ). That is, PRESAGE correctly predicted perturbations in the test 362 set that phenocopy the profiles of perturbations in the training set. In this, it significantly 363 outperformed the baselines (75.8%–153.1% improvement over scLAMBDA, **Fig. 5d** ), with the 364 +Perturb-seq variant approaching 50% recall across most essential genes datasets. Furthermore, 365 we observe similar results when considering an AUROC at 4 times MAD metric ( **Methods** ), which 366 does not employ a rigid _k-_ NN threshold ( **Extended Data Fig. 12a** ). Using measured perturbations 367 as anchors, while practically relevant, ignores the portion of the perturbation geometry that only 368 includes unseen perturbations. Importantly, PRESAGE’s ‘recall at 10’ anchoring on unseen test 369 perturbations ( **Methods** ) showed concordant results, likely due to random training splits 370 ( **Extended Data Fig. 12b** ). That is, PRESAGE also correctly predicted perturbations in the test 371 set that phenocopy the profiles of other perturbations in the test set. Comparing PRESAGE to its 372 variant augmented by Perturb-Seq or relying on Perturb-Seq data sources only shows that much 373 of the performance on essential genes can be attributed to the Perturb-seq priors ( **Extended Data** 374 **Fig. 12c,d** ), but having all priors outperforms both variants with a wider margin on genome-wide 375 data. 

376 

377 378 379 

Importantly, this performance cannot be attributed to simple overlap in neighborhood structure between the knowledge sources and the ground truth data, as neighborhood relationships given by the raw concatenated PRESAGE embeddings perform 53.0% - 73.6% worse ( **Fig. 5e** ). To 

380 assess these metrics in the context of biological reproducibility, we used the essential genes 381 portion of the K562 genome-scale dataset as a biological replicate, treating its neighborhood 382 relations as predictions for the essential genes dataset. PRESAGE and PRESAGE(+Perturb-seq) 383 outperformed the biological replicate by 12.6% and 41.8%, respectively ( **Fig. 5f** ). The utility of 384 Perturb-seq embeddings varies by biological process, for example providing a 50% performance 385 boost for spliceosome-associated perturbations but minimal improvement for proteasome386 associated ones ( **Fig. 5g** , **Extended Data Fig. 13** ). 387 388 _PRESAGE accurately identifies perturbations with enriched gene set scores_ 389 390 While the phenocopy task captures phenotypes defined by a single anchor perturbation, the RNA391 seq readout of Perturb-seq datasets enables the definition of finer-grained phenotypes, captured 392 as impact on gene set expression scores for a pathway or process of interest. 393 394 We thus evaluated each model’s ability to identify perturbations that impact the expression of 395 specific gene sets (and, by extension, impact the relevant processes) ( **Fig. 6a** ). To define an 396 evaluation approach, we noted that in ground truth data, the same gene set can be impacted by 397 perturbations in genes that belong to different perturbation clusters in expression similarity space, 398 demonstrating this task's complementarity to phenocopy prediction ( **Fig. 6b** , **Extended Data Fig.** 399 **14** ). Additionally, the number of perturbations significantly impacting specific gene sets varies 400 widely (~130–250 per gene set in genome-scale data), and the global expression impact of some 401 of these perturbations is not strong enough to be considered as significant in our earlier 402 significance test ( **Extended Data Fig. 15** ). Thus, to evaluate performance on the “gene set 403 phenotype task”, we defined for each gene set a ground truth perturbation set as those 404 perturbations with significant impact on that gene set and evaluated the predictive performance 405 using AUROC, separately considering the identification of high-scoring (“up-regulation AUROC”) 406 and low-scoring (“down-regulation AUROC”) perturbations. 407 408 PRESAGE, particularly PRESAGE (+Perturb-seq), significantly outperformed other methods in 409 identifying these perturbations (9.4% and 16.5% improvement over the next-best baseline 410 (scLAMBDA) for up-regulation, respectively; 6.2% and 14.2% improvement over the next-best 411 baseline (scLAMBDA) for down-regulation, respectively). For example, PRESAGE and 412 PRESAGE (+Perturb-seq) accurately identified perturbations leading to increased expression of 413 growth signaling genes ( **Fig. 6c-e** ) and reduced expression of translation genes ( **Fig. 6f-h** 414 Overall, PRESAGE and PRESAGE (+Perturb-seq) are more accurate than other baselines across 415 all gene sets in identifying both up-regulating and down-regulating effectors ( **Fig. 6i,j** , **Extended** 416 **Data Fig. 16, 17** ). 

417 

10 

## 418 

## Discussion 

419 While Perturb-seq and other high-content perturbation technologies are rapidly increasing the 420 scale of biological hypothesis generation and validation, their scope remains limited by both cost, 421 time, and sheer experimental feasibility[14] . Predictive models, ranging from targeted approaches 422 to more universal “virtual cells”, offer a promising path toward a “lab in the loop” framework for 423 hypothesis generation and biomedical target discovery[13] . PRESAGE advances this field through 424 both methodological innovations, practical utility, and insights that can serve experimental design. 

425 426 Methodologically, PRESAGE establishes new standards for perturbation response prediction. Its 427 simple and flexible framework enables straightforward integration of diverse knowledge sources 428 while maintaining state-of-the-art performance, outperforming more complex architectures. This 429 design makes PRESAGE an ideal framework for evaluating additional sources of prior knowledge, 430 a strong foundation for active learning approaches to guide experimental design, and a 431 benchmark for new model architectures. Additionally, PRESAGE’s attention mechanism provides 432 insights into which knowledge sources are most relevant for different biological contexts and gene 433 functions. 

431 432 433 434 435 436 

Our comprehensive evaluation framework moves beyond established regression-based metrics to assess performance on practical tasks, such as phenocopying and gene set phenotyping tasks. This expands existing retrieval-based evaluation metrics[49] and provides a more relevant benchmark for the field. By evaluating performance on phenocopy identification and gene set impact prediction, we gain insight into how models might support real-world biological discovery. In particular, PRESAGE's strong performance in identifying functionally similar perturbations demonstrates its utility for applications like finding alternative targets when primary targets are undruggable. 

437 

438 

439 440 

441 442 

443 444 445 446 447 448 449 

444 Our ablation studies revealed several key insights about the relative contributions of model 445 architecture and knowledge sources. While the neural network architecture provides meaningful 446 performance improvements over simpler models, the selection and integration of knowledge 447 sources emerge as the primary drivers of predictive performance. Most notably, our results 448 highlight the exceptional value of cross-system Perturb-seq data as a knowledge source, with the 449 PRESAGE variant using additional Perturb-seq data strongly outperforming the baseline 450 PRESAGE model, and many prior models. This finding, combined with our analysis of 451 performance across varying training set sizes, has important implications for experimental design. 452 The rapid performance improvements with small training sets and early saturation on essential 453 genes datasets — where performance increases steeply up to using ~20% of the full dataset and 454 then shows a much shallower scaling curve — suggest potential advantages to an experimental 455 design approach that collects sparse perturbation data across multiple systems rather than 456 upfront exhaustive profiling of a single system. This approach, integrated through predictive 457 modeling, could potentially enhance the efficiency of perturbation experiments while expanding 458 biological coverage. 459 

11 

- 460 Despite PRESAGE's strong performance, several limitations and opportunities for future 461 improvement remain. While our model excels at predicting responses for essential genes, 462 performance on non-essential genes remains more modest. This disparity likely reflects a 463 combination of weaker perturbation effects, greater context-specificity of responses, and limited 464 representation in available Perturb-seq knowledge sources. Our current implementation also 465 focuses on single-gene perturbations, while extending to combinatorial perturbations represents 466 an important future direction. Although prior work has made some progress on predicting the 467 effect of combinatorial perturbations[15,50,51] , currently available datasets remain limited in scale 468 compared to single-gene perturbation data, presenting challenges for both model training and 469 evaluation. 

- 470 

- 471 Future work could also address methodological refinements suggested by our evaluation 472 framework. Our move beyond MSE as a benchmarking metric was motivated by its high 473 correlation with overall perturbation effect size and lack of sensitivity to small but biologically 474 important changes — these same issues suggest that alternative loss functions during model 475 fitting might further improve performance. Additionally, the success of our phenocopy evaluation 476 metrics points to the potential value of models that operate directly on latent representations of 477 biological state rather than predicting full expression profiles. As more diverse perturbation 478 datasets continue to emerge, PRESAGE's modular framework is well-positioned to incorporate 479 these advances and methodological refinements. 

- 480 

- 481 In summary, PRESAGE establishes a new standard for perturbation response prediction by 482 combining a simple, modular architecture with diverse knowledge sources and comprehensive 483 evaluation metrics. Our results demonstrate that knowledge source selection, particularly the 484 integration of cross-system perturbation data, is more critical for predictive performance than 485 architectural complexity. By enabling accurate prediction of perturbation responses from limited 486 experimental data, PRESAGE advances the field toward the goal of a "virtual cell" model that can 487 generalize across biological systems and perturbations, ultimately accelerating biological 488 discovery and therapeutic development. 

12 

490 

## 489 Figures 

491 

**==> picture [468 x 437] intentionally omitted <==**

492 **Figure 1. PRESAGE overview** 

493 

494 **a** , PRESAGE workflow. From left: Knowledge sources (left) are transformed (1) into gene 495 embeddings through source-specific featurization. PRESAGE is trained (2) on Perturb-seq data 496 from a subset of genetic perturbations, learning to map these embeddings to expression 497 responses. The trained model is used to predict (3) genome-wide perturbation effects _in silico_ 498 Predictions are used for three downstream virtual screening tasks (right). **b** , Concordance 499 between knowledge source embeddings and Perturb-Seq data. Uniform manifold approximation 500 and projection (UMAP) embedding of perturbed essential genes (dots) based on concatenated 501 knowledge source embeddings (left) or their measured Perturb-seq profiles in K562 cells (right), 502 colored by Leiden clusters in the knowledge source embeddings ( **Methods** ). **c** , PRESAGE model 

13 

- 503 architecture. From top: Gene identities are transformed into embeddings for each knowledge 504 source. Source-specific feed-forward neural networks map these embeddings to a shared latent 505 space. A weighted average combines the transformed embeddings using both global weights and 506 attention-based pooling, followed by a final linear transformation to predict gene expression 507 changes ( **Methods** ). 

14 

508 509 

**==> picture [468 x 463] intentionally omitted <==**

510 **Figure 2. PRESAGE outperforms existing methods in predicting perturbation effect size** 511 **and response direction** . 

512 

513 **a** , Performance by relative mean squared error (MSE). Mean relative MSE over data splits on the 514 top 20 differentially expressed genes per perturbation (x-axis, truncated at 1) for PRESAGE 515 variants and each baseline method (y axis) in each screen (panels). **b,c** , Cosine similarity has 516 less metric bias than MSE. Effect size (x-axis, Euclidean norm of log fold changes) and relative 517 root mean squared error (RMSE, b, y-axis) or cosine similarity (c, y-axis; centered at mean 518 perturbation response) between ground truth and PRESAGE predictions for each perturbation 519 (dot) in the K562 dataset. Side annotation: Pearson's rₚ and Spearman's rₛ. **d** , Effect size 520 prediction evaluation framework. Left: Perturbations (dots) are called as significant based on their 

15 

- 521 shift away from the average perturbation response. Middle: predictions are scored by their 522 predicted norm. Right: Overall performance is evaluated with area under the receiver-operator523 curve (AUROC). **e** , PRESAGE excels in effect size prediction. Mean AUROC over data splits (x524 axis) for each method (y-axis) in each dataset (panels). Percentages: performance improvement 525 over the next-best baseline method. **f** , PRESAGE excels by cosine similarity in different DEG 526 evaluation approaches. Mean cosine similarity values across data splits based on either top 20 527 DEG (y-axis) or union of top 20 DEG (x-axis) evaluation strategies for each method (dots, color 528 code) in each dataset (panels). Error bars: 95% confidence intervals from 1,000 bootstrap 529 samples. All metrics averaged across five cross-validation folds, excluding fold used for 530 hyperparameter tuning. Arrows: higher (↑) or lower (↓) values represent better performance. 

16 

531 532 533 **Figure 3. Model architecture and data determinants of PRESAGE performance** 

534 

535 **a,b** , PRESAGE architecture determinants. Prediction of effect size (a, AUROC, x-axis) and of 536 response direction (b, average cosine similarity, x-axis) of different PRESAGE architectural 537 variants (y-axis) in each dataset (panels). Comparison percentages are relative to the PRESAGE 538 base model. **c-e** , Enhanced PRESAGE performance for query genes from dense neighborhoods 

17 

- 539 of other perturbed genes in the knowledge source embeddings. **c, d** UMAP visualization of 540 concatenated gene embeddings of perturbed genes with significant effect (dots, **Methods** ) from 541 the K562 dataset colored by cosine similarity between PRESAGE predicted and ground truth 542 responses on the union of top 20 DEGs ( **c** , truncated at bottom 5th and top 95th percentile) or by 543 average k-nearest neighbor distance in embedding space ( **d,** truncated at bottom 5th and top 

- 544 95th percentile). **e** , Average k-nearest neighbor distance (x-axis) and prediction performance (y- 

- 545 axis, cosine similarity) for each perturbation (dots) in the K562 data. Bottom left: Pearson's rₚ and 

- 546 Spearman's rₛ. **f,g** , Impact of training set size on performance. Effect size (f, y-axis, AUROC) and 

- 547 response (g, y-axis, average cosine similarity) prediction with varying training set size (x-axis: 548 percentage of dataset used for training, **Methods** ) in each datasets (panels) for PRESAGE 549 variants (solid lines) and subsampling baselines (horizontal dashed lines). Vertical dotted line: the 

- 550 80% training fraction point that is used in the other experiments in the paper. Error bars: 95% 551 confidence intervals from 1,000 bootstrap samples. All metrics averaged across five cross552 validation folds, excluding fold used for hyperparameter tuning. Arrows: higher (↑) or lower (↓) 553 values represent better performance. 

18 

554 555 

**==> picture [468 x 237] intentionally omitted <==**

556 **Figure 4. PRESAGE's attention mechanism reveals dataset-specific and perturbation-** 557 **specific utilization of prior knowledge sources** 558 559 **a** , Global utilization of data sources. Left heatmap: Global attention weights (color bar, truncated 560 at 0.075) for each knowledge source (rows) in each dataset (columns). Rows and columns are 561 hierarchically clustered by Manhattan distance (dendrogram, **Methods** ). Right bar plot: number 562 of perturbations where each source receives high (>0.05) attention. **b** , Perturbation-specific 563 utilization of data sources in the K562 dataset. Attention weights (color bar) for each knowledge 564 source (rows) in each perturbation (columns). Rows are ordered by the dendrogram in a, columns 565 are hierarchically clustered by Manhattan distance ( **Methods** ). Higher attention weights (darker 566 red) indicate stronger reliance on that prior knowledge source for prediction. Right: Selected 567 enriched pathways of perturbations with high attention from specific priors annotated with GO 568 gene set enrichment ( **Methods** ). 

19 

569 

**==> picture [468 x 540] intentionally omitted <==**

570 

571 **Figure 5. PRESAGE accurately predicts similarity relationships between perturbations** 

572 

573 **a** , Phenocopy prediction task. From top: given a perturbation of interest (target, orange) its 574 nearest neighbors in measured data (dark blue) are identified as ground truth phenocopy 575 perturbations (top left). Predicted perturbations are ranked by their distance to the target 576 perturbation (top right) and predicted nearest neighbors (light blue) are considered phenocopy 

20 

577 candidates. Performance is reported via the recall of true neighbors (bottom left) and the area 578 under receiver-operator-curve (AUROC, bottom right). **b,c** , PRESAGE predicted profiles 579 qualitatively recapitulate ground truth phenocopies. Cosine similarity (color bar) between each 580 pair of perturbation (rows, column) profiles in ground truth (left) and PRESAGE predicted (right) 581 K562 data. Rows and columns are hierarchically clustered on the ground truth profiles by cosine 582 similarity metric and ordered in the same way in PRESAGE predictions. Color bar on the left: 583 Leiden clustering of ground truth profiles ( **Methods** ). **d** , PRESAGE excels in phenocopy 584 prediction. Mean recall at 10 nearest neighbors in phenocopy prediction (x-axis) by each method 585 (y-axis) in each dataset (panels). Percentages: performance improvements relative to next-best 586 baseline method. **e** , Architecture determinants of phenocopy performance. Mean recall at 10 587 nearest neighbors in phenocopy prediction (x-axis) in PRESAGE variants with different ablations 588 (y-axis). Percentages: performance relative to PRESAGE. **f** . Comparison to a biological replicate. 589 Mean recall at 10 nearest neighbors in phenocopy prediction (x-axis) on K562 essential genes for 590 PRESAGE and for a biological replicate (K562 genome wide evaluated on essential genes). **g** 591 Phenocopy prediction on perturbations from specific processes. Phenocopy performance (x-axis: 592 mean recall at 10 nearest neighbors) for each method (y-axis) in each dataset (panels) for 593 spliceosome (top) and proteasome (bottom) perturbation clusters. Error bars: 95% confidence 594 intervals from 1,000 bootstrap samples. All metrics averaged across five cross-validation folds, 595 excluding fold used for hyperparameter tuning. Arrows: higher (↑) or lower (↓) values represent 596 better performance. 

21 

**==> picture [468 x 556] intentionally omitted <==**

597 598 599 **Figure 6. PRESAGE identifies perturbations enriched for specific gene programs** 600 601 **a** , Virtual screening evaluation. From top: perturbations with significantly high (red) or low (blue) 602 impact on gene set scores (i.e., cellular phenotypes) are identified as ground truth (top left) and 603 ranked by their predicted effects (right) on predefined gene sets. Performance is reported via area 

22 

604 under receiver-operator-curve (AUROC, bottom). **b** , Qualitative concordance of gene set effects 605 between PRESAGE and ground truth. Effect (color bar, truncated at bottom 1st and top 99th 606 percentile of all scores across gene sets) on gene set (rows) score under each perturbation 607 (columns) in ground truth (left) and PRESAGE predicted (right) data in the K562 dataset. Rows 608 (gene sets) are hierarchically clustered based on correlation metric on ground truth data (and 609 ordered accordingly on the left, **Methods** ). Columns (perturbations) in both matrices are ordered 610 by the hierarchical clustering in **Fig. 5b** . Color bar on top: Leiden clusters in **Fig. 5b** . **c-h** 611 Prediction performance for growth signaling and translation gene sets. **c,f** . UMAP visualization 612 (as in **Fig. 1b** , right) of perturbation expression changes (dots) colored by the score (color bar, 613 truncated as in b) for growth signaling (top) and translation (bottom) gene set. **d,g** , Predicted rank 614 (x-axis) and ground-truth score (y-axis) for growth signaling (top) and translation (bottom) gene 615 sets in each perturbation (dots). **e,h** , Performance (x-axis, AUROC) for each method (y-axis) at 616 predicting perturbations with the largest (up-regulation) or smallest (down-regulation) scores for 617 growth signaling (top) or translation (bottom) gene sets. **i,j** , PRESAGE excels at gene set score 618 prediction. Distribution of gene set score prediction metrics (AUROC, x-axis) for positive (top) and 619 negative (bottom) regulators of each gene set for each method (y-axis) in each dataset (panels). 620 Dashed lines: median and interquartile ranges. Error bars: 95% confidence intervals from 1,000 621 bootstrap samples. All metrics averaged across five cross-validation folds, excluding fold used for 622 hyperparameter tuning. Arrows: higher (↑) or lower (↓) values represent better performance. 

23 

**==> picture [438 x 648] intentionally omitted <==**

623 

24 

- 624 **Extended Data Figure 1. Concordance between knowledge source embeddings and** 625 **Perturb-seq data in additional data sets** 

- 626 

- 627 UMAP embedding of PRESAGE gene embeddings of perturbed genes (dots) based on 628 concatenated knowledge source embeddings (left) or their measured Perturb-seq profiles (right) 629 in different datasets (rows), colored by Leiden clusters in the knowledge source embeddings as 630 in **Fig. 1b** . 

25 

**==> picture [370 x 648] intentionally omitted <==**

631 

26 

## 632 **Extended Data Figure 2. Perturb-seq data sets used by PRESAGE (+Perturb-seq)** 

633 

634 Datasets (boxes) used for training and prediction (yellow) or to derive gene embeddings (blue) 635 for PRESAGE (+Perturb-seq) for each target dataset (rows). White box: not used. Arrows: data 636 flow. 

27 

**==> picture [288 x 149] intentionally omitted <==**

637 638 639 **Extended Data Figure 3. PRESAGE outperforms existing methods in predicting** 640 **perturbation response on filtered data from Roohani et al.**[15] 641 642 Mean relative mean squared error (MSE, x-axis, truncated at 1) over data splits on the top 20 643 differentially expressed genes per perturbation for predictions by each method (y-axis) in K562 644 (left) and RPE1 (right) essential genes, when perturbed genes as in Roohani et al.[15] are used for 645 training and prediction. Percentages: performance improvement over the next-best baseline 646 method. Error bars: 95% confidence intervals from 1,000 bootstrap samples. All metrics averaged 647 across five cross-validation folds, excluding fold used for hyperparameter tuning. Arrows: higher 648 (↑) or lower (↓) values represent better performance. 

28 

649 650 651 **Extended Data Figure 4. Metric bias of MSE is present across datasets and prediction** 652 **methods** 

653 654 Effect size (x-axis, Euclidean norm of log fold changes) and relative root mean squared error 655 (RMSE, y-axis) between ground truth and PRESAGE predictions for each perturbation (dot) as in 656 **Fig. 2b** for different datasets (columns) and prediction methods (rows). Top left: Pearson's rₚ and 657 Spearman's rₛ. Arrows: higher (↑) or lower (↓) values represent better performance. 

29 

658 659 660 **Extended Data Figure 5. PRESAGE outperforms baselines by a wider margin on essential** 661 **genes** 

662 

663 **a,b,** Average cosine similarity (x-axis) on the union of top 20 DEG for predictions by each method 664 (y-axis) for the K562 genome-scale screen as in **Fig. 2f,** but subset to essential (a) and non665 essential (b) genes. Percentages: performance improvement over the next-best baseline method. 666 Error bars: 95% confidence intervals from 1,000 bootstrap samples. All metrics averaged across 667 five cross-validation folds, excluding fold used for hyperparameter tuning. Arrows: higher (↑) or 668 lower (↓) values represent better performance. 

30 

669 670 

671 **Extended Data Figure 6. Higher-capacity PRESAGE performs better on the K562 genome-** 672 **scale dataset** 

**==> picture [252 x 194] intentionally omitted <==**

673 

674 Average cosine similarity (x-axis) on the union of top 20 DEG on predictions by each method (y675 axis) as in **Fig. 2f** . PRESAGE (small): the lower-capacity variant used on essential gene screens. 676 PRESAGE: larger-capacity variant. Percentages: performance improvement over the next-best 677 baseline method. Error bars: 95% confidence intervals from 1,000 bootstrap samples. All metrics 678 averaged across five cross-validation folds, excluding fold used for hyperparameter tuning. 679 Arrows: higher (↑) or lower (↓) values represent better performance. 

31 

680 

681 

682 **Extended Data Figure 7. PRESAGE outperforms baselines when fitted with comparable** 683 **input knowledge sources** 

**==> picture [468 x 339] intentionally omitted <==**

684 685 **a,b,** Prediction of effect size (a, AUROC, x-axis) and of response direction (b, average cosine 686 similarity, x-axis) by each method (y-axis) in each dataset (panels) as in **Fig. 3a,b** , respectively, 687 but including additional PRESAGE variants that restrict the PRESAGE knowledge sources to be 688 comparable to those used in each baseline method. PRESAGE (co-expression) and PRESAGE 689 (GO) correspond to the knowledge sources used in GEARS, PRESAGE (scGPT) to scGPT, and 690 PRESAGE (GenePT) to scLAMBDA, respectively. Percentages: performance relative to the 691 baseline method that the embeddings are derived from. Error bars: 95% confidence intervals from 692 1,000 bootstrap samples. All metrics averaged across five cross-validation folds, excluding fold 693 used for hyperparameter tuning. Arrows: higher (↑) or lower (↓) values represent better 694 performance. 

32 

695 

696 

**==> picture [468 x 229] intentionally omitted <==**

## 697 **Extended Data Figure 8. Perturb-seq knowledge sources account for most of the** 698 **performance gain by PRESAGE (+Perturb-seq)** 

699 

700 **a,b,** Prediction of effect size (a, AUROC, x-axis) and of response direction (b, average cosine 701 similarity, x-axis) by each method (y-axis) in each dataset (panels) as in **Fig. 3a,b** , respectively, 702 but including the PRESAGE (Perturb-seq only) variant. PRESAGE (Perturb-seq only) leverages 703 only other Perturb-seq screens, PRESAGE only leverages non-Perturb-seq knowledge sources, 704 and PRESAGE (+Perturb-seq) leverages all knowledge sources as in **Extended Data Fig. 2** . 705 Percentages: performance relative to PRESAGE (+Perturb-seq). Error bars: 95% confidence 706 intervals from 1,000 bootstrap samples. All metrics averaged across five cross-validation folds, 707 excluding fold used for hyperparameter tuning. Arrows: higher (↑) or lower (↓) values represent 708 better performance. 

33 

709 710 711 **Extended Data Figure 9. PRESAGE performance enhancement for query genes from dense** 712 **neighborhoods is observed across datasets** 

713 

714 **a,b,** UMAP visualization of concatenated gene embeddings of perturbed genes with significant 715 effect (dots, **Methods** ) colored by cosine similarity between PRESAGE predicted and ground 716 truth responses on the union of top 20 DEGs (c, higher values better, truncated at bottom 5th and 717 top 95th percentile) or by average _k_ -nearest neighbor distance in embedding space (d, truncated 

34 

718 at bottom 5th and top 95th percentile) as in **Fig. 3c,d** , but for additional datasets (rows). **c** 719 Average k-nearest neighbor distance (x-axis) and prediction performance (y-axis, cosine 720 similarity) for each perturbation (dots) in each dataset from a,b (rows). Bottom left: Pearson's rₚ 721 and Spearman's rₛ. 

35 

722 

723 

**==> picture [468 x 376] intentionally omitted <==**

## 724 **Extended Data Figure 10. PRESAGE’s attention mechanism reveals perturbation-specific** 725 **utilization of prior knowledge sources across datasets** 

726 727 Attention weights (color bar, truncated at 0.075) for each prior knowledge source (rows) in each 728 perturbation (columns) in each data set (panels, label on top). Perturbations are clustered by 729 hierarchical clustering with Manhattan metric ( **Methods** ). Knowledge sources are clustered 730 according to the global weight clustering in **Fig. 4a** . 

36 

**==> picture [364 x 648] intentionally omitted <==**

731 

37 

- 732 **Extended Data Figure 11. PRESAGE predicted profiles qualitatively recapitulate ground** 733 **truth phenocopies across datasets** 

- 734 

- 735 **a,b,** Cosine similarity (color bar) between each pair of perturbation (rows, columns) profiles in 736 ground truth (a) and PRESAGE predicted (b) data for each dataset (panels, labeled on top). Rows 737 and columns are hierarchically clustered on the ground truth profiles by cosine similarity metric 738 and ordered in the same way in PRESAGE predictions. Color bar on the left: Leiden clustering of 739 ground truth profiles ( **Methods** ). 

38 

740 

741 

742 **Extended Data Figure 12. PRESAGE excels in phenocopy prediction across ground truth** 743 **annotation variants, with Perturb-seq knowledge sources providing large gains** 

**==> picture [468 x 457] intentionally omitted <==**

744 

745 **a,** Phenocopy performance over an expanded neighborhood definition. AUROC in phenocopy 746 prediction (x-axis) when calling significantly similar neighbors as those whose cosine similarity to 747 the target perturbation exceeds 4 times median absolute deviation (MAD4) by each method (y748 axis) in each dataset (panels). Percentages: performance improvements relative to the next-best 749 baseline method. **b,** Phenocopy performance with test set targets. Mean recall at 10 nearest 750 neighbors in phenocopy prediction (x-axis) by each method (y-axis) in each dataset (panels) as 751 in **Fig. 5e,** but using test set perturbations as targets instead of train set perturbations. 752 Percentages: performance improvements relative to the next-best baseline method. **c,d,** Perturb753 seq knowledge sources account for the majority of the performance gain by PRESAGE (+Perturb- 

39 

- 754 seq). Phenocopy prediction performance by mean recall at 10 nearest neighbors (x-axis, c) or 755 AUROC with MAD4 perturbations (x-axis, d) in PRESAGE variants with different ablations (y-axis) 756 in each dataset (panels). The comparison includes the PRESAGE (Perturb-seq only) variant as 757 in **Extended Data Fig. 8** . Percentages: performance relative to PRESAGE (+Perturb-seq). Error 758 bars: 95% confidence intervals from 1,000 bootstrap samples. All metrics averaged across five 759 cross-validation folds, excluding fold used for hyperparameter tuning. Arrows: higher (↑) or lower 760 (↓) values represent better performance. 

40 

761 762 763 **Extended Data Figure 13. Phenocopy prediction performance varies by biological process** 

764 765 Phenocopy prediction performance (x-axis: mean recall at 10 nearest neighbors) for each method 766 (y-axis, color code) in each dataset (columns) as in **Fig. 5g** , but for different perturbation clusters 767 derived from Replogle et al.[3] (rows, split across two panels). Error bars: 95% confidence intervals 768 from 1,000 bootstrap samples. All metrics averaged across five cross-validation folds, excluding 769 fold used for hyperparameter tuning. Arrows: higher (↑) or lower (↓) values represent better 770 performance. 

41 

**==> picture [400 x 648] intentionally omitted <==**

771 

42 

- 772 **Extended Data Figure 14. Qualitative concordance of gene set effects between PRESAGE** 773 **and ground truth across datasets** 

- 774 

- 775 Effect (color bar, truncated at bottom 1st and top 99th percentile of all scores across gene sets) 

- 776 on gene set (rows) score under each perturbation (columns) in ground truth (left) and PRESAGE 

- 777 predicted (right) data as in **Fig. 6b,** but across the remaining datasets (panels, label on top). Gene 

- 778 sets (rows) are hierarchically clustered by correlation metric on ground truth data (and ordered 

- 779 accordingly on the left, **Methods** ). Columns (perturbations) in both matrices are ordered by the 

- 780 hierarchical clustering for each dataset in **Extended Data Fig. 11** . Color bar on top: Leiden 781 clusters as in **Extended Data Fig. 11** . 

43 

782 

**==> picture [468 x 477] intentionally omitted <==**

783 

784 **Extended Data Figure 15. The number of significant gene set modulators varies across** 785 **datasets** 

786 

787 Number of perturbations (x-axis) that significantly (MAD > 4, **Methods** ) modulate each gene set 788 (y-axis) in each dataset (panels, label on top), colored by whether perturbations have a significant 789 global expression effect (light gray) or not (dark gray). 

44 

**==> picture [360 x 648] intentionally omitted <==**

790 

45 

- 791 **Extended Data Figure 16. Performance in gene set score up-regulation prediction varies** 792 **by biological process** 

- 793 

- 794 Performance (x-axis, AUROC) for each method (color) at predicting perturbations with the largest 795 (up-regulation) scores as in **Fig. 6e** , but across datasets (columns) and multiple perturbation 796 clusters derived from Replogle et al.[3] (rows). Empty panels: dataset/cluster combinations where 

- 797 no perturbation reached the significance method of four times median absolute deviation 798 ( **Methods** ). Error bars: 95% confidence intervals from 1,000 bootstrap samples. All metrics 799 averaged across five cross-validation folds, excluding fold used for hyperparameter tuning. 800 Arrows: higher (↑) or lower (↓) values represent better performance. 

46 

**==> picture [360 x 648] intentionally omitted <==**

801 

47 

802 **Extended Data Figure 17. Performance in gene set score down-regulation prediction varies** 803 **by biological process** 

804 

805 Performance (x-axis, AUROC) for each method (color) at predicting perturbations with the 806 smallest (down-regulation) scores as in **Fig. 6h** , but across datasets (columns) and multiple 807 perturbation clusters derived from Replogle et al.[3] (rows). Error bars: 95% confidence intervals 808 from 1,000 bootstrap samples. All metrics averaged across five cross-validation folds, excluding 809 fold used for hyperparameter tuning. Arrows: higher (↑) or lower (↓) values represent better 810 performance. 

48 

## 811 Methods 

812 

## _Perturb-seq datasets_ 

813 Evaluation and analysis spanned five datasets from four cell lines from Replogle et al.[3] and Nadig 814 et al.[43] . Replogle et al. performed two essential gene screens (knockdown of 2,057 genes in K562, 815 knockdown of 2,393 genes in RPE1) as well as a genome-scale screen (knockdown of 9,866 816 expressed genes) in K562. Nadig et al. performed two essential gene screens (knockdown of 817 2,393 genes in both HEPG2 and Jurkat cells). The preprocessed K562 genome-wide, K562 and 818 RPE1 essential gene Perturb-seq datasets were downloaded from 819 https://zenodo.org/records/7041849[52] _,_ and the preprocessed HepG2 and Jurkat essential gene 820 perturb-seq datasets were downloaded from GEO (GSE264667)[43] 

821 822 _Dataset preprocessing_ 

To improve the feasibility of running computationally intensive baselines, reduce overall compute time for any method, and mildly denoise the Perturb-seq data, following prior work[15] models were trained and evaluated on the top 5,000 highly variable (feature) genes (HVG) determined with scanpy’s[53] sc.pp.highly_variable (parameters: min_disp=0.5, max_disp=inf, min_mean=0.0125, max_mean=3, span=0.3, n_bins=20, flavor='seurat') on single cell non-targeting controls (NTCs) for each dataset. To maximize the amount of information captured about the perturbed genes, any genes that were perturbed in a dataset but that did not meet the 5000 HVG cutoff were added back into the feature set[[53]] . Count data were transformed to log(TP10k+1) using scanpy’s sc.pp.normalize_total and sc.pp.log1p functions, and converted to log-fold changes (logFC) by subtracting the gene’s mean expression in cells that were assigned non-targeting control guides. For PRESAGE training and all evaluations, each perturbation was pseudobulked by taking the mean over logFC across all cells for that perturbation. 

823 

824 

825 

826 

827 

828 829 830 back into the feature set[[53]] 831 832 833 834 mean over logFC across all cells for that perturbation. 835 836 _Computation of differentially expressed genes_ 837 To 

837 To compute differentially expressed genes under each perturbation, scanpy’s 838 sc.tl.rank_genes_groups was used with default parameters (t-test), comparing the gene’s 839 expression in perturbed cells with its expression in cells with non-targeting control guides (non840 targeting control cells; NTCs). Genes were ranked by the absolute value of the score, capturing 841 both up- and down-regulated genes. To avoid issues regarding the calibration of this test on 842 Perturb-seq data or multiple testing, the top-k scoring feature genes (up- and downregulated) 843 were used for each perturbation for evaluation (irrespective of p-value), as previously described[15] . 

844 845 _Training and evaluation splits_ 

846 To evaluate predictive models, perturbations from each dataset were split into 5 folds with scikit847 learn’s K-fold cross validator KFold[54] . The 20% fold of each split was used for testing. The 848 remaining 80% were split into 2/3 for training and 1/3 for validation. The validation data were used 849 for early stopping. Five-fold splits were chosen so that for each dataset, every perturbation is seen 850 only once in any test set, assuring equal contribution of any given perturbations in quantitative 851 evaluation metrics (i.e., all cells with a given perturbation are members of one and only one fold). 852 This splitting strategy also ensures each perturbation appears at least once in a test set, enabling 853 qualitative exploration of hold-out predictions on the full dataset. 

49 

854 

- 855 _Gene embedding sources_ 

856 Knowledge graphs were downloaded from MsigDB[55] or StringDB[36] . Pretrained model embeddings 857 were obtained from GenePT[24] , BioGPT[39] , and ESM[38] . Experimental data included Optical Pooled 858 Screening (OPS) datasets[40,41] and the Cancer Dependency Map[42] . 

859 860 _Preprocessing of gene embeddings_ 

861 Different strategies were employed for processing different types of input data into gene 862 embeddings. For PRESAGE, there were four types of knowledge sources: ( **1** ) knowledge graphs, 863 ( **2** ) pretrained model embeddings, ( **3** ) experimental data, ( **4** ) co-expression-based information. 864 The accumulation and preprocessing of each source is described next. 

865 

866 _Processing of knowledge graphs_ 

867 

868 

869 

870 

871 

- 872 

To build representations of gene nodes that serve as perturbation embeddings, each knowledge graph was passed as a bipartite graph (genes × pathways) or adjacency matrix (genes × genes) to node2Vec[37] . Node2Vec was run with the following hyperparameters: embedding size = 128, walk length = 100, context size = 5, walks per node = 3, number of negative samples = 3, p = 1.0, q = 2.0, and batch size = 32. The Adam optimizer was used with a learning rate of 0.01 and trained until the train loss converges with a patience of 3. 

- 873 

- 874 _Processing of pretrained model embeddings and experimental data_ 

875 Gene embeddings were extracted from pretrained models (genes × embeddings) and from 876 experimental tabular data, where one axis corresponds to genes (perturbation datasets, 877 (perturbed) genes × features). To ensure all gene embeddings had the same input size, gene 878 embeddings were condensed to an embedding size of 128 with PCA. In knowledge sources that 879 have an embedding size of less than 128, missing dimensions were zero padded. 

- 880 

- 881 _Computing and processing of co-expression-based information_ 

882 In addition to knowledge sources derived from prior knowledge or other assays, prior work has 883 also used gene co-expression information contained in the (training) Perturb-seq dataset 884 itself[15,56] . To add this as a knowledge source, the input Perturb-seq data for training perturbations 885 was used to extract two sets of gene embeddings, one capturing variation at the single-cell level 886 and one capturing variation at the pseudobulk level. To obtain single-cell-level embeddings, a 887 PCA decomposition was computed with 128 components on the cell × (feature) gene training 888 logFC data matrix and the (feature) gene factor loadings were used as gene embeddings. 889 Similarly, to obtain pseudobulk-level embeddings, the single-cell logFC matrix was aggregated 890 into a perturbation × (feature) gene pseudobulk matrix by computing the mean over the single891 cell logFC vectors of all cells associated with one perturbation. Then, a PCA decomposition was 892 computed with 128 components on this matrix and the (feature) gene factor loadings were used 893 as embeddings. 

- 894 

895 896 _PRESAGE (+Perturb-seq) embeddings from other Perturb-seq datasets_ 

50 

897 In PRESAGE (+Perturb-seq), other Perturb-seq datasets (not used for training) were used as 898 knowledge sources for a given Perturb-seq dataset in addition to the standard embeddings in 899 PRESAGE. To generate these embeddings, the pseudobulk matrix of perturbations by (feature) 900 genes was computed, followed by the standard processing for experimental datasets above, i.e., 901 computing PCA with 128 components and using the perturbation scores as embeddings. When 902 training on a given essential genes dataset ( _e.g._ , K562 essential), the embeddings from the other 903 3 essential gene datasets were used as priors ( _e.g._ , RPE1, HEPG2, Jurkat). For the K562 904 genome-scale dataset, all four essential gene datasets were used as priors. 

- 905 

906 _Visualization of gene embeddings_ 

907 To visualize the knowledge source gene embeddings in **Fig. 1b (left), 3c,d** and **Extended Data** 908 **Fig. 1, 9a,b,** gene embeddings from all knowledge sources were concatenated and intersected 909 with the genes in each Perturb-seq dataset. Then, PCA was applied to reduce the overall 910 dimensionality per gene to 128 principal components. The average nearest neighbor distance in 911 **Fig. 3c, d** and **Extended Data Fig. 9a,b** was calculated with sklearn’s[54] NearestNeighbor function 912 (n_neighbors=20, metric=“cosine”, algorithm=“auto”), fitted on the train set in each fold and 913 applied to each perturbed gene in the test fold. A 2D UMAP representation was obtained with the 914 UMAP function in the UMAP python package (metric=”cosine”, min_dist=0.5) applied to the PCA 915 representation. Leiden clusters in **Fig. 1b** and **Extended Data Fig. 1** were computed with 916 scanpy’s sc.tl.leiden (resolution=1). 

917 

918 _PRESAGE method overview_ 

919 

920 

921 

922 

PRESAGE consists of the following three modules, detailed below: ( **1** ) embedding transformation and alignment, ( **2** ) gene embedding pooling, and ( **3** ) transformation to perturbation outcome. PRESAGE is trained end-to-end with a mean-squared error (MSE) loss on the average logFC of each perturbation. 

923 

924 _Embedding transformation and alignment_ 

925 Although all gene embeddings were preprocessed to 128-dimensional vectors (above), they 926 arose from many different sources and therefore are not aligned with each other. To allow 927 knowledge-source-specific transformation and embedding alignment, the first PRESAGE module 928 transforms these embeddings with knowledge-source-specific fully-connected feed forward layers 929 (multi-layer perceptrons, MLPs), each with its own unique set of parameters per knowledge 930 source. The embeddings are masked to only keep knowledge sources for which there is 931 information about a particular gene. 932 

933 _Gene embedding pooling_ 

934 Two approaches are employed to aggregate the individual transformed knowledge-source935 specific gene embedding vectors into a single shared latent space: ( **1** ) a global pooling approach 936 based on a single learnable weight vector to increase or decrease the contribution of specific 937 knowledge sources irrespective of the perturbed gene, and ( **2** ) an attention-based framework to 938 weight the knowledge-source-specific embeddings in a gene-specific manner. These two pooled 939 vectors are then combined through a weighted average, with the weight given to the attention940 based vector determined by a hyperparameter (“attention weight”). 

51 

941 

- 942 For global pooling, a learnable vector of the same length as there are knowledge sources is 943 randomly initialized and then transformed into a weights vector through a softmax layer with a 944 temperature parameter (“softmax temperature” hyperparameter) to increase sparsity. The final 945 pooled embedding vector is computed as the average of the individual knowledge specific 946 embeddings, weighted by the entries of the weights vector. 

- 947 

948 For attention-based pooling, a graph attention network (GAT)[48] is used as follows: A learnable 949 virtual node is initialized with the same feature dimensionality as the individual knowledge source 950 embeddings, and a graph is then created by considering each knowledge source as an additional 951 node and connecting knowledge source nodes with this virtual node. Shared GAT weights were 952 used across all GAT layers. Message passing only flows from the knowledge source to the virtual 953 nodes, but not back to the knowledge sources. For the concrete implementation, the GATConv 954 function in pytorch geometric was used.[48] 

955 

956 _Transformation to perturbation outcome_ 

957 The aggregated latent space is transformed to the resulting perturbation outcome space with a 958 linear transformation. A simple linear transformation works well in practice, but the option for an 959 MLP is also provided to accommodate future datasets that might benefit from a layer with higher 960 capacity. 

961 962 _Hyperparameter tuning process_ 

963 For PRESAGE, hyperparameters were tuned on the test loss (MSE) for the first fold of each 964 dataset. This seed was excluded from all quantitative evaluation metrics. The architecture 965 hyperparameters for node2Vec, MLP size and depth, softmax temperature, attention weight, as 966 well as weight decay and batch size were first tuned on the first fold of the K562 essential gene 967 dataset. These architecture hyperparameters were used for all following essential gene datasets. 968 The learning rate was then tuned for each dataset independently on the first fold. Because a need 969 for increased capacity was expected for the genome-scale dataset, the batch size, size and depth 970 of the pathway encoder, and the latent space embedding size were increased, and the learning 971 rate was subsequently tuned on the first fold. 972 973 _Hyperparameter choices_ 974 The following hyperparameters were used for all datasets: embedding size of 128, attention 975 weight of 0.85, softmax temperature of 0.1, two attention layers, linear transformation to the 976 resulting logFC output, and weight decay of 10[-15] . For the essential gene datasets and the 977 PRESAGE (small) variant, knowledge-source-specific transformations were instantiated by MLPs 978 with latent embeddings of size 128 with 2 hidden layers with a final embedding size of 512. The 979 size of the model was increased for genome-scale data to latent embeddings of size 256, 3 hidden 980 layers, and a final embedding size of 1024. GATConv-based pooling uses default parameters, 981 but sets the number of heads to 5 and concatenation to False to mean pool the multiple heads. 982 Batch sizes of 16 and 256 were used for essential gene and genome-scale datasets, respectively. 983 The learning rate was tuned for each dataset according to the process above on the test loss for 984 the first fold which is excluded from eval metrics and resulted in the following learning rates. 

52 

985 986 

987 

988 _Method variants and ablations_ 989 Different method variants were introduced to elucidate the performance impact of different 990 components of PRESAGE. 

||||||
|---|---|---|---|---|
|K562 GW|K562|RPE1|HEPG2|Jurkat|
|1.24e-3|2.44e-3|1.7e-3|1.40e-3|2.99e-3|



991 992 

993 994 995 

For “PRESAGE (linear)”, the same 128-dimensional gene embeddings as PRESAGE was used, but instead of aligning and pooling them, they were simply concatenated, followed by an elastic net[57] regressor fitting to predict logFC gene expression output from these raw embeddings with alpha of 0.117, and l1 ratio of 0.0254, determined through hyperparameter tuning. 

996 

997 

998 

999 

1000 

For “PRESAGE (kNN)”, the same concatenated embeddings were used as for PRESAGE (linear), but instead of an elastic net regressor, PCA dimensionality reduction was performed (100 components) and an sklearn[54] KNeighborsRegressor was fit with k=5 to predict the logFC expression output. 

1001 

1002 

1003 

1004 

1005 1006 1007 

For “Raw embeddings”, PCA (50 components) was performed on the same concatenated raw embeddings as PRESAGE (linear) to obtain gene embeddings that were used directly as an ablation for the phenocopy prediction task. This is conceptually very similar to PRESAGE (kNN), but sidesteps predicting the gene expression readout, instead directly obtaining the embedding space that neighborhood relationships are assessed in. 

1008 _Biological enrichment of knowledge source utilization_ 

1009 To identify enriched biological processes for the attention scores ( **Fig. 4b** ) in a given knowledge 1010 source we leveraged gene-set enrichment analysis (GSEA) with gseapy[58] . We used the 1011 gseapy.prerank function (permutation_num=1000) with three GO knowledge sources (biological 1012 process, cellular component, molecular function), along with the attention scores across all 1013 perturbations for a given PRESAGE knowledge source. To retain significantly enriched pathways, 1014 we subsetted the enrichment results to those with FDR < 0.05 (controlling false discovery per 1015 knowledge source) and enrichment score > 0 (only positive enrichment). 

1016 

1017 _Baseline computational methods_ 

1018 PRESAGE was compared to several other predictors, spanning varying levels of complexity and 1019 including both previously published predictive methods as well as baselines derived from the 1020 underlying data. 

1021 

1022 The simplest baseline method was the mean response over all perturbations in the training data. 1023 Despite its simplicity, previous work reported that it outperformed many methods[33] . Indeed, this 1024 baseline is not completely uninformative in the cosine and MSE evaluations as the presence of a 1025 consistent average effect per perturbation relative to the negative control perturbations can still 

53 

1026 lead to non-trivial performance in these benchmarks. By contrast, since it captures no relevant 1027 variation between perturbations in the dataset, the mean is a completely uninformative baseline 1028 in the mean centered cosine, neighborhood prediction, phenocopy and gene set score 1029 evaluations. 1030 1031 GEARS[[15]] (version: 0.1.2) was trained according to the recommendations in the original study and 1032 associated Github tutorial -stanford/GEARS/stanford/GEARS/). The provided GO graph 

1031 GEARS[[15]] (version: 0.1.2) was trained according to the recommendations in the original study and 1032 associated Github tutorial (https://github.com/snap-stanford/GEARS/stanford/GEARS/). The provided GO graph 1033 and co-expression graph computed by the GEARS codebase were used, and a hidden size of 1034 64, 1 simple graph convolution layer, co-expression threshold of 0.4, and direction lambda loss 1035 of 1. Training was performed with a learning rate of 10[-3] for 20 epochs. To predict logFC rather 1036 than log1p(tp10k) expression values, the average expression in control cells with non-targeting 1037 guides was subtracted. 1038 1039[[23]] 

scLAMBDA was used its default configuration[[23]] . The model was trained for 200 epochs with a batch size of 500 and an initial learning rate of 0.0005, which was decayed by a factor of 0.2 every 30 epochs. Optimization was performed using the Adam optimizer. The latent space dimensionality was set to 30, and the regularization parameter was fixed at 200. This configuration ensured consistency with the original implementation and enabled reliable comparative evaluation. 

1040 

1041 

1042 1043 1044 evaluation. 1045 1046 1047 1048 1049 1050 1051 1052 1053 1054 1055 _Subsampling analysis_ 1056 1057 1058 1059 calculated on the same fixed test set per split. 1060 1061 _Comparison to experimental design strategies_ 1062 1063 1064 

scGPT was fine-tuned with the method provided in the original study[20] , utilizing the whole-human pretrained model. The entire model was fine-tuned with input as a pseudobulk control sample, where a perturbation token was added to the target gene. The model's output was a pseudobulk perturbed sample, and the mean squared error (MSE) loss function was used for optimization. The pretrained model underwent further fine-tuning for 20 epochs, with a batch size of 64 and a learning rate of 0.0001. A learning rate scheduler was employed to decay the learning rate by a factor of 0.9 at the end of each epoch. Imputation was performed when genes were missed due to scGPT's gene tokenization using the mean of perturbed gene expression from the training data. 

To simulate the effect of a smaller dataset available for training in **Fig. 3,g** , for each data fold, the training set was further subsampled once per fold to 5%, 10%, 20%, 40%, 60%, and 80% of the full dataset. PRESAGE was then trained as outlined above and performance metrics were calculated on the same fixed test set per split. 

1062 To compare the predictive performance and cost savings obtained by PRESAGE to simple 1063 experimental strategies to limit cost, a class of baselines was defined by subsampling the ground 1064 truth data. To accurately reflect the pooled data collection process of Perturb-seq data, 1065 subsampling was performed by calculating the total number of cells in the test set of each split to 1066 obtain a desired average number of cells per perturbed gene and then subsampling each test set 1067 uniformly at random without replacement at the desired level. This can lead to dropout of 1068 perturbations if there are no cells with a particular perturbation sampled, as would be the case 

54 

1069 experimentally as well. In this case, the 0 vector was predicted. This subsampling was performed 1070 once per fold. 

1071 

1072 As a baseline of biological reproducibility, predictions were obtained for the K562 essential genes 1073 dataset from the K562 genome-scale dataset. For this, the genome-scale dataset was subset to 1074 the same genes as in the essential gene screen followed by the same map building pipeline as 1075 the other predictive models for the phenocopy evaluation. 

1076 

1077 _Effect size prediction evaluation_ 

1078 To evaluate how well a model predicts whether or not a perturbation has a strong effect, binary 1079 ground truth labels were first assigned to each perturbation, classifying them into those that lead 1080 to a significant overall expression effect and those that do not. To assign ground truth labels, a 1081 norm-based non-parametric approach was used that accounts for the varying noise level in the 1082 pseudobulk responses due to varying cell numbers collected for each perturbation. Specifically, 1083 for each perturbation, a null distribution was generated based on the number of cells _n_ observed 1084 for that perturbation, as follows: _n_ cells were randomly sampled from all cells in the dataset, a 1085 pseudobulk profile was computed across the sampled cells, followed by the Euclidean norm of 1086 the resulting vector. This procedure was repeated 1,000 times, and a p-value for each 1087 perturbation was obtained by comparing the ground truth norm of the pseudobulk of the 1088 perturbation to the null distribution. Finally, a label was assigned based on a nominal p-value 1089 cutoff of 0.05. This process was repeated for every perturbation in the dataset to identify which 1090 perturbations have a significant effect relative to the average effect of perturbing a gene. Note 1091 that for the null distribution, cells were sampled from all cells in the dataset instead of just negative 1092 controls to account for potential changes in the expression response that are shared by most 1093 perturbations in the dataset. 1094 1095 Most predictive methods, including PRESAGE, do not reflect the heterogeneous noise levels of 1096 the ground truth data and instead output a predicted expression vector. Because of this, to obtain 1097 prediction scores for the effect labels, the Euclidean norm of the predicted vectors was calculated 1098 and used to rank perturbations and obtain binary classification metrics that do not rely on an 1099 operating point, such as AUROC. 1100 

1101 _Residual and response direction evaluation_ 

1102 Two metrics that operate directly in gene expression space were used for the predictive accuracy 1103 of a model, comparing the predicted output with the ground truth expression vector: ( **1** ) Mean 1104 Squared Error (MSE) and ( **2** ) cosine similarity (Cos-Sim). To focus evaluation on each method’s 1105 ability to accurately predict the genes that undergo the strongest change upon each perturbation, 1106 previous studies[15] suggested restricting features for the metric calculation to the top _k_ DEGs for 1107 each perturbation for varying values of _k_ . This convention was adopted, but also expanded to a 1108 more comprehensive feature set given by the _union_ over the _k_ DEGs of all perturbations, providing 1109 a more balanced feature selection approach (see **Results** ). 

1110 

1111 When calculating the cosine similarity between predicted and ground truth perturbation response, 1112 deviating from prior work[15,23] , the average logFC perturbation response in the training dataset was 

55 

1113 subtracted from both prediction and ground truth to increase the dynamic range of the metric. This 1114 is particularly important for the essential genes datasets, where perturbations often share effects 1115 on basic cellular processes ( _e.g._ , cell cycle), while differing in pathway-specific responses. The 1116 conventional approach of centering on the negative control profiles obscures these more subtle— 1117 but biologically important—differences and allows uninformative baselines, such as the mean 1118 perturbation response, to achieve non-trivial performance[33] . While the MSE metric shares these 1119 shortcomings, it was maintained for compatible comparison with prior work and the total reported 1120 MSE values were normalized for each method by the MSE of the all-zeroes vector, which 1121 corresponds to predicting no change from non-targeting cells (relative MSE). As summary 1122 statistics, for both MSE and cosine similarity, average over all perturbations in the test set were 1123 reported. 

1124 

1125 _Building a representation of perturbations_ 

1126 To assign a similarity metric between perturbations that captures meaningful biological 1127 relationships, a preprocessing routine was applied to obtain perturbation embeddings from both 1128 the ground truth data and predicted expression changes[59] . First, the logFC matrix was projected 1129 into a 100-dimensional embedding space with PCA. To decorrelate and re-weight the impact on 1130 different pathways, the data were then sphered with a regularization parameter of 0.5. More 1131 specifically, given a matrix of pseudobulk principal component scores 𝑋, its empirical mean 𝜇̂ and 1132 empirical covariance matrix 𝛴[%] were calculated, 𝛴[%] was shrunk towards the identity matrix as 

1133 

**==> picture [104 x 29] intentionally omitted <==**

1134 its eigendecomposition 𝛴[&] = 𝑉𝛬𝑉[!] was calculated, and the data matrix was transformed as 1135 𝑋[&] = (𝑋−𝜇̂) 𝑉√𝛬["#] , 

1136 where the square root is applied element-wise along the diagonal. Note that in order to keep this 1137 calculation compatible with the predicted pseudobulk outputs, the sphering transform was 1138 computed on the entire dataset rather than just controls and centered based on the mean of the 1139 data. Finally, the similarity between perturbations was calculated as the cosine similarity between 1140 their representations. 

1141 

1142 The same representation pipeline was used for perturbation space visualizations in **Fig. 1b, 5c,** 1143 **6c,f** and **Extended Data Fig. 1, 11** , except that the number of components was set to 200. For 1144 plots of predicted perturbation space, the same pipeline was applied to the concatenated 1145 predictions on the test sets of all five cross-validation folds. Perturbation representation UMAPs 1146 in **Fig. 1b, 6c,f** and **Extended Data Fig. 1** , were obtained with scanpy’s sc.pp.neighbors function 1147 (n_neighbors=10, metric=”cosine”) and sc.tl.umap(min_dist=0.25, spread=0). Leiden clusters in 1148 **Fig. 5b, 6b** and **Extended Data Fig. 11, 14** were computed with scanpy’s sc.tl.leiden 1149 (resolution=0.5). 

1150 

- 1151 _Phenocopy prediction evaluation_ 

1152 A model’s ability to correctly identify perturbations with an overall similar expression effect was 1153 evaluated as follows. First, perturbation representations were built separately on predictions and 1154 ground truth data as described above, querying perturbations in both the test and the train set. 1155 Second, to quantify phenocopy performance, each perturbation in the training set with a 

56 

1156 significant effect (according to the nonparametric test above) was treated as an anchor and its 1157 nearest neighbors in the ground truth representation test set were defined as the ground truth set 1158 of perturbations to retrieve. Finally, the nearest neighbors of the anchor perturbation in the 1159 predicted representation were defined as the predicted set and the set was scored according to 1160 established metrics for retrieval tasks such as recall at a given budget and AUROC. Two 1161 variations of this evaluation were considered based on how the number of ground truth nearest 1162 neighbors was defined. In the first variant, a fixed budget of 10 neighbors was defined as the 1163 ground truth and a budget 10 of the operating point was chosen for the predictions, yielding recall 1164 at 10 as a readily interpretable metric. A second variant was introduced in order to safeguard this 1165 metric from considering potentially spurious and weak neighborhood relations as ground truth 1166 nearest neighbors. In this second variant, the median and median absolute deviation (MAD) of 1167 the cosine similarity distribution of each anchor to all other perturbations were first calculated and 1168 only perturbations’ ground truth neighbors whose cosine similarity with the anchor exceeds the 1169 median by more than four times the MAD were considered. For this metric, the average AUROC 1170 over all anchors were reported as the evaluation metric. Finally, to cover the case where 1171 perturbations in the test set are not neighbors of anything in the training set, the first phenocopy 1172 task was performed with the test set perturbations with significant global effect as the anchors, 1173 and all other perturbations as potential neighbors. This was evaluated by recall with a budget of 1174 10. 

- 1175 

1176 _Gene set score evaluation_ 

1177 To quantify the retrieval accuracy of phenotypes that are given by gene set scores, gene sets 1178 were obtained from Replogle et al.[3] based on the K562 essential genes screen. For each gene 1179 set, the logFC values for the pseudobulked logFC data were scored with sc.tl.score_genes from 1180 scanpy. Perturbations that significantly up- or downregulate each gene set were defined on the 1181 ground truth dataset as those with scores more than four median absolute deviations above and 1182 below the median gene set score. This gave rise to two ground truth sets comprising the positive 1183 and negative regulators of the gene set, respectively. The gene set scores of the predictions 1184 (calculated in the same manner) were defined as the predictive scores and predictive accuracy 1185 was quantified with AUROC, changing the sign of the predicted scores when predicting negative 1186 regulators. The two corresponding metrics were denoted as upregulation and downregulation 1187 AUROC, respectively. 

- 1188 

- 1189 _Predictive performance on individual clusters_ 

1190 To provide a more fine-grained view of predictive performance for perturbations with different 1191 biological functions, each metric was evaluated on subclusters of perturbations defined in 1192 Replogle et al. on the K562 essential genes screen, averaging metrics for all perturbations in each 1193 cluster 

- 1194 

- 1195 _Uncertainty quantification for evaluation metrics_ 

1196 All plotted error bars are 95% confidence intervals provided by seaborn’s[60] bootstrap 1197 implementation with 1000 bootstrap samples. 

- 1198 

1199 _Hierarchical clustering_ 

57 

1200 The hierarchical clusterings shown as dendrograms in **Fig. 4a,b** and **Extended Data Fig. 10** were 1201 computed using seaborn’s[60] clustermap function (distance=“cityblock”). The clusterings in **Fig. 5b** 1202 and **Extended Data Fig. 11** were computed using scipy’s[61] linkage function applied to the cosine 1203 similarity matrix (method=“complete”). The clusterings in **Fig. 6b** and **Extended Data Fig. 14** 1204 were taken from the ones in **Fig. 5b** and **Extended Data Fig. 11** (columns) and computed using 1205 seaborn’s[60] clustermap function (distance=“correlation”). 

## 1206 Data Availability 

1207 K562 genome-wide, K562 and RPE1 essential gene Perturb-seq datasets were downloaded from 1208 https://zenodo.org/records/7041849[52] _,_ HepG2 and Jurkat essential gene perturb-seq datasets 1209 were downloaded from GEO (GSE264667)[43] _._ Embeddings for PRESAGE are accessible as part 1210 of our data distribution at https://doi.org/10.5281/zenodo.15587986. 

1211 Code Availability 

1212 Code to run PRESAGE is available at: https://github.com/genentech/PRESAGE 

58 

## 1213 Acknowledgements 

1214 We thank Basak Eraslan for input on how to encode baseline co-expression information with the 1215 help of the transposed perturbation response matrix, Tim Sterne-Weiler for advice on how to 1216 incorporate DepMap as a knowledge source, Heming Yao for providing us with embeddings 1217 from optical pooled screening perturbation studies and Leslie Gaffney for help in figure 1218 preparation. Some figure elements were created with BioRender.com. 

## 1219 

## Competing Interest Statement 

1220 All authors are or were employed by Genentech Inc., South San Francisco, CA, USA, at the time 1221 of their contribution to this work, and J.L., V.E., L.Q., A.W., G.S., T.B., D.R., A.R., and J.H. are 1222 equity holders in Roche.. A.R. was a founder and equity holder of Celsius Therapeutics, is an 1223 equity holder in Immunitas Therapeutics and, until 31 August 2020, was an scientific advisory 1224 board member of Syros Pharmaceuticals, Neogene Therapeutics, Asimov and Thermo Fisher 1225 Scientific. 

59 

## 1226 

## Bibliography 

- 1227 1. Bock, C. _et al._ High-content CRISPR screening. _Nature Reviews Methods Primers_ **2** , 1–23 1228 (2022). 

- 1229 2. Dixit, A. _et al._ Perturb-Seq: Dissecting Molecular Circuits with Scalable Single-Cell RNA 1230 Profiling of Pooled Genetic Screens. _Cell_ **167** , (2016). 

- 1231 3. Replogle, J. M. _et al._ Mapping information-rich genotype-phenotype landscapes with 1232 genome-scale Perturb-seq. _Cell_ **185** , (2022). 

- 1233 4. Feldman, D. _et al._ Optical pooled screens in human cells. _Cell_ **179** , 787–799.e17 (2019). 

- 1234 5. Kudo, T. _et al._ Multiplexed, image-based pooled screens in primary cells and tissues with 1235 PerturbView. _Nat. Biotechnol._ (2024) doi:10.1038/s41587-024-02391-0. 

- 1236 6. Fandrey, C. I. _et al._ NIS-Seq enables cell-type-agnostic optical perturbation screening. _Nat._ 1237 _Biotechnol._ 1–11 (2024). 

- 1238 7. Binan, L. _et al._ Simultaneous CRISPR screening and spatial transcriptomics reveal 1239 intracellular, intercellular, and functional transcriptional circuits. _Cell_ **188** , 2141–2158.e18 1240 (2025). 

- 1241 8. Gu, J. _et al._ Mapping multimodal phenotypes to perturbations in cells and tissue with 1242 CRISPRmap. _Nat. Biotechnol._ 1–15 (2024). 

- 1243 9. Rood, J. E., Hupalowska, A. & Regev, A. Toward a foundation model of causal cell and 1244 tissue biology with a Perturbation Cell and Tissue Atlas. _Cell_ **187** , 4520–4545 (2024). 

- 1245 10. Yao, D. _et al._ Scalable genetic screening for regulatory circuits using compressed Perturb1246 seq. _Nat. Biotechnol._ **42** , 1282–1295 (2024). 

- 1247 11. Chen, K. Y. _et al._ Genome-wide CRISPR screen in human T cells reveals regulators of 1248 FOXP3. _Nature_ 1–10 (2025). 

- 1249 12. Schmidt, R. _et al._ CRISPR activation and interference screens decode stimulation 1250 responses in primary human T cells. _Science_ (2022) doi:10.1126/science.abj4008. 

60 

- 1251 13. Bunne, C. _et al._ How to build the virtual cell with artificial intelligence: Priorities and 1252 opportunities. _Cell_ **187** , 7045–7063 (2024). 

- 1253 14. Huang, K. _et al._ Sequential optimal experimental design of perturbation screens guided by 1254 multi-modal priors. in _Lecture Notes in Computer Science_ 17–37 (Springer Nature 1255 Switzerland, Cham, 2024). 

- 1256 15. Roohani, Y., Huang, K. & Leskovec, J. Predicting transcriptional outcomes of novel 1257 multigene perturbations with GEARS. _Nature Biotechnology_ **42** , 927–935 (2023). 

- 1258 16. Bai, D., Ellington, C. N., Mo, S., Song, L. & Xing, E. P. AttentionPert: accurately modeling 1259 multiplexed genetic perturbations with multi-scale effects. _Bioinformatics_ **40** , i453–i461 1260 (2024). 

- 1261 17. Piran, Z., Cohen, N., Hoshen, Y. & Nitzan, M. Disentanglement of single-cell data with 1262 biolord. _Nat. Biotechnol._ **42** , 1678–1683 (2024). 

- 1263 18. Gene Ontology Consortium _et al._ The Gene Ontology knowledgebase in 2023. _Genetics_ 1264 **224** , (2023). 

- 1265 19. Theodoris, C. V. _et al._ Transfer learning enables predictions in network biology. _Nature_ **618** 1266 616–624 (2023). 

- 1267 20. Cui, H. _et al._ scGPT: toward building a foundation model for single-cell multi-omics using 1268 generative AI. _Nature Methods_ **21** , 1470–1480 (2024). 

- 1269 21. Hao, M. _et al._ Large-scale foundation model on single-cell transcriptomics. _Nature Methods_ 1270 **21** , 1481–1491 (2024). 

- 1271 22. Chen, Y. & Zou, J. GenePert: Leveraging GenePT Embeddings for Gene Perturbation 1272 Prediction. _bioRxiv_ 2024.10.27.620513 (2024) doi:10.1101/2024.10.27.620513. 

- 1273 23. Wang, G., Liu, T., Zhao, J., Cheng, Y. & Zhao, H. Modeling and predicting single-cell multi1274 gene perturbation responses with scLAMBDA. _bioRxiv_ (2024) 1275 doi:10.1101/2024.12.04.626878. 

- 1276 24. Chen, Y. & Zou, J. GenePT: A simple but effective foundation model for genes and cells 

61 

- 1277 built from ChatGPT. _bioRxiv_ (2023) doi:10.1101/2023.10.16.562533. 

- 1278 25. Miladinovic, D. _et al._ In-silico biological discovery with large perturbation models. _arXiv_ 1279 (2025). 

- 1280 26. Ji, Y. _et al._ Scalable and universal prediction of cellular phenotypes. _bioRxiv_ (2024) 1281 doi:10.1101/2024.08.12.607533. 

- 1282 27. Istrate, A.-M., Li, D. & Karaletsos, T. scGenePT: Is language all you need for modeling 1283 single-cell perturbations? _Bioinformatics_ (2024). 

- 1284 28. Wenkel, F. _et al._ TxPert: Leveraging biochemical relationships for out-of-distribution 

- 1285 transcriptomic perturbation prediction. _arXiv [cs.LG]_ (2025). 

- 1286 29. Gavriilidis, G. I., Vasileiou, V., Orfanou, A., Ishaque, N. & Psomopoulos, F. A mini-review 

- 1287 on perturbation modelling across single-cell omic modalities. _Comput. Struct. Biotechnol. J._ 1288 **23** , 1886–1896 (2024). 

- 1289 30. Ahlmann-Eltze, C., Huber, W. & Anders, S. Deep learning-based predictions of gene 

- 1290 perturbation effects do not yet outperform simple linear baselines. _Bioinformatics_ (2024). 

- 1291 31. Dong, M. _et al._ Causal identification of single-cell experimental perturbation effects with 1292 CINEMA-OT. _Nat. Methods_ **20** , 1769–1779 (2023). 

- 1293 32. Bunne, C. _et al._ Learning single-cell perturbation responses using neural optimal transport. 1294 _Nat. Methods_ 1–10 (2023). 

- 1295 33. Kernfeld, E., Yang, Y., Weinstock, J. S., Battle, A. & Cahan, P. A systematic comparison of 1296 computational methods for expression forecasting. _bioRxiv_ 2023.07.28.551039 (2024) 1297 doi:10.1101/2023.07.28.551039. 

- 1298 34. Subramanian, A. _et al._ Gene set enrichment analysis: a knowledge-based approach for 

- 1299 interpreting genome-wide expression profiles. _Proc Natl Acad Sci U S A_ **102** , 15545–15550 1300 (2005). 

- 1301 35. Milacic, M. _et al._ The Reactome Pathway Knowledgebase 2024. _Nucleic Acids Res_ **52** , 1302 D672–D678 (2024). 

62 

- 1303 36. Szklarczyk, D. _et al._ The STRING database in 2023: protein-protein association networks 1304 and functional enrichment analyses for any sequenced genome of interest. _Nucleic Acids_ 1305 _Res_ **51** , D638–D646 (2023). 

- 1306 37. Grover, A. & Leskovec, J. node2vec: Scalable Feature Learning for Networks. (2016). 

- 1307 38. Lin, Z. _et al._ Evolutionary-scale prediction of atomic-level protein structure with a language 1308 model. _Science_ (2023) doi:10.1126/science.ade2574. 

- 1309 39. Luo, R. _et al._ BioGPT: Generative Pre-trained Transformer for Biomedical Text Generation 1310 and Mining. (2022) doi:10.1093/bib/bbac409. 

- 1311 40. Funk, L. _et al._ The phenotypic landscape of essential human genes. _Cell_ **185** , 4634– 1312 4653.e22 (2022). 

- 1313 41. Ramezani, M. _et al._ A genome-wide atlas of human cell morphology. _Nature Methods_ **22** , 1314 621–633 (2025). 

- 1315 42. Tsherniak, A. _et al._ Defining a Cancer Dependency Map. _Cell_ **170** , 564–576.e16 (2017). 1316 43. Nadig, A. _et al._ Transcriptome-wide characterization of genetic perturbations. _bioRxiv_ 1317 2024.07.03.601903 (2024) doi:10.1101/2024.07.03.601903. 

- 1318 44. Frangieh, C. J. _et al._ Multimodal pooled Perturb-CITE-seq screens in patient models define 1319 mechanisms of cancer immune evasion. _Nat. Genet._ **53** , 332–341 (2021). 

- 1320 45. Wenteler, A. _et al._ PertEval-scFM: Benchmarking Single-Cell Foundation Models for 1321 Perturbation Effect Prediction. _bioRxiv_ (2024). 

- 1322 46. Gao, Y. _et al._ Toward subtask-decomposition-based learning and benchmarking for 1323 predicting genetic perturbation outcomes and beyond. _Nat. Comput. Sci._ **4** , 773–785 1324 (2024). 

- 1325 47. Wu, M. _et al._ Contextualizing biological perturbation experiments through language. _arXiv_ 1326 _[cs.AI]_ (2025). 

- 1327 48. Veličković, P. _et al._ Graph Attention Networks. in _The Sixth International Conference on_ 1328 _Learning Representations_ (2018). 

63 

- 1329 49. Wu, Y. _et al._ PerturBench: Benchmarking machine learning models for cellular perturbation 1330 analysis. _arXiv [cs.LG]_ (2024). 

- 1331 50. Gaudelet, T. _et al._ Season combinatorial intervention predictions with Salt & Peper. _arXiv_ 1332 _[q-bio.GN]_ (2024). 

- 1333 51. Klein, D. _et al._ CellFlow enables generative single-cell phenotype modeling with flow 1334 matching. _Bioinformatics_ (2025). 

- 1335 52. Peidli, S. _et al._ scPerturb: harmonized single-cell perturbation data. _Nat. Methods_ **21** , 531– 1336 540 (2024). 

- 1337 53. Wolf, F. A., Angerer, P. & Theis, F. J. SCANPY: large-scale single-cell gene expression 1338 data analysis. _Genome Biology_ **19** , 1–5 (2018). 

- 1339 54. Varoquaux, G. & Duchesnay, É. Scikit-learn: Machine Learning in Python. _The Journal of_ 1340 _Machine Learning Research_ (2011) doi:10.5555/1953048.2078195. 

- 1341 55. Liberzon, A. _et al._ Molecular signatures database (MSigDB) 3.0. _Bioinformatics_ **27** , 1739– 1342 1740 (2011). 

- 1343 56. Eraslan, B. PerturbDecode, a probabilistic analysis framework to recover regulatory circuits 1344 and predict genetic interactions from large-scale perturbation screens. in _Cold Spring_ 1345 _Harbor Laboratory, Probabilistic Modeling in Genomics_ (2023). 

- 1346 57. Hui Zou, T. H. Regularization and Variable Selection Via the Elastic Net. _J. R. Stat. Soc._ 1347 _Series B Stat. Methodol._ **67** , 301–320 (2005). 

- 1348 58. Fang, Z., Liu, X. & Peltz, G. GSEApy: a comprehensive package for performing gene set 1349 enrichment analysis in Python. _Bioinformatics_ **39** , (2023). 1350 59. Celik, S. _et al._ Building, benchmarking, and exploring perturbative maps of transcriptional 1351 and morphological data. _PLoS Comput. Biol._ **20** , e1012463 (2024). 

- 1352 60. Waskom, M. seaborn: statistical data visualization. _J. Open Source Softw._ **6** , 3021 (2021). 1353 61. Virtanen, P. _et al._ SciPy 1.0: fundamental algorithms for scientific computing in Python. _Nat._ 1354 _Methods_ **17** , 261–272 (2020). 

64 

