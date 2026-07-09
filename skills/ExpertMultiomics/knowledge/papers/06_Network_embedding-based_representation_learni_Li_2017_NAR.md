_Published online 28 August 2017_ 

_Nucleic Acids Research, 2017, Vol. 45, No. 19_ _**e166** doi: 10.1093/nar/gkx750_ 

# **Network embedding-based representation learning for single cell RNA-seq data** 

**Xiangyu Li[1] , Weizheng Chen[3] , Yang Chen[1] , Xuegong Zhang[1] , Jin Gu[1,*] and Michael Q. Zhang[1,2,*]** 

> 1MOE Key Laboratory of Bioinformatics, TNLIST Bioinformatics Division _/_ Center for Synthetic & System Biology, Department of Automation, Tsinghua University, Beijing 100084, China,[2] Department of Biological Sciences, Center for Systems Biology, University of Texas at Dallas, 800 West Campbell Road, RL11 Richardson, TX 75080-3021, USA and[3] Institute of Network Computing and Information System, Department of Computer Science, Peking University, Beijing 100871, China 

Received May 17, 2017; Revised August 06, 2017; Editorial Decision August 14, 2017; Accepted August 17, 2017 

## **ABSTRACT** 

**Single cell RNA-seq (scRNA-seq) techniques can reveal valuable insights of cell-to-cell heterogeneities. Projection of high-dimensional data into a lowdimensional subspace is a powerful strategy in general for mining such big data. However, scRNA-seq suffers from higher noise and lower coverage than traditional bulk RNA-seq, hence bringing in new computational difficulties. One major challenge is how to deal with the frequent drop-out events. The events, usually caused by the stochastic burst effect in gene transcription and the technical failure of RNA transcript capture, often render traditional dimension reduction methods work inefficiently. To overcome this problem, we have developed a novel Single Cell Representation Learning (SCRL) method based on network embedding. This method can efficiently implement data-driven non-linear projection and incorporate prior biological knowledge (such as pathway information) to learn more meaningful low-dimensional representations for both cells and genes. Benchmark results show that SCRL outperforms other dimensional reduction methods on several recent scRNAseq datasets.** 

## **INTRODUCTION** 

High-throughput RNA sequencing is widely used for studying transcriptomes. Since the traditional bulk RNA-seq can only detect the average gene expression of a cell population, this technique is unable to quantify cell-to-cell heterogeneity. With the advent of new single-cell high-throughput RNA sequencing (scRNA-seq) technology (1–3), valuable 

insights into cell heterogeneity and transcriptional stochasticity can now be obtained. 

Along with the technological breakthrough of scRNAseq, it also raises new computational and analytical challenges. Due to the small amount of RNA transcripts in each cell, low capture efficiency and stochastically transcriptional bursts, scRNA-seq data contains excessive amount of drop out events (resulting in zero or near-zero transcript counts), which can complicate data analysis and biological discovery. Until now, many existing methods (4–6) originally developed for bulk RNA-seq data are still being widely used in single cell studies. However, these methods cannot account for the unique features of scRNA-seq data. Dimension reduction of high-dimensional gene expression data is an essential step for visualization and downstream analysis. Nowadays, principal component analysis (PCA) (7) and t-distributed stochastic neighbor embedding (t-SNE) (8) are the two most widely used methods in gene expression data analysis. PCA, an eigen-decomposition analysis of data covariance matrix, finds a linear transformation of the originally high-dimensional data that maximizes the variance of the projected data. The assumption about the data is that it is normally distributed. t-SNE finds a non-linear low-dimensional space that preserves the similarities of the high-dimensional data. It models the similarity among data points by a probability distance based on Gaussian kernel rather than a Euclidean distance. So the assumption of t- SNE is that the local proximity can be measured by the Student’s t-distribution in the low-dimensional space. Both of them do not account for the effects of drop-out events which occur frequently in scRNA-seq data. A recently proposed method ZIFA (9) explicitly models drop-out events, which uses zero-inflated factor analysis to do dimension reduction. This method shows advantages over the traditional dimensional reduction methods for analyzing scRNA-seq data. However, the assumption behind ZIFA is that a drop- 

> *To whom correspondence should be addressed. Tel: +86 10 6279 4294 (Ext. 866); Fax: +86 10 6277 3552; Email: jgu@tsinghua.edu.cn Correspondence may also be addressed to Michael Q. Zhang. Tel: +1 972 883 2528; Fax: +1 972 883 4551; Email: michael.zhang@utdallas.edu 

> ⃝C The Author(s) 2017. Published by Oxford University Press on behalf of Nucleic Acids Research. This is an Open Access article distributed under the terms of the Creative Commons Attribution License (http: _//_ creativecommons.org _/_ licenses _/_ by-nc _/_ 4.0 _/_ ), which permits non-commercial re-use, distribution, and reproduction in any medium, provided the original work is properly cited. For commercial re-use, please contact journals.permissions@oup.com 

_**e166** Nucleic Acids Research, 2017, Vol. 45, No. 19_ 

PAGE 2 OF 8 

out event results in zero count, so it models exact zero rather than near-zero found in real scRNA-seq data. In addition, ZIFA assumes that the projection between the reduced subspace and the original data space is linear. The assumption about the data is that it is zero inflated Gaussian distributed. All of these three widely used methods have specific assumptions about the data. However, these assumptions imposed on the real data may result in a loss of power and accuracy. 

In order to better learn the meaningful features from scRNA-seq data, we developed a data-driven and nonlinear dimension reduction method named Single Cell Representation Learning (SCRL) based on network-based embedding technique (10). SCRL learns more meaningful representations for scRNA-seq data by considering the prior gene–gene association (such associations can be, for instance, derived from annotated pathways, protein–protein interaction networks or gene co-expression networks constructed from some related bulk RNA-seq data, etc.). In this way, even if the expression of a gene is dropped out as zero or near-zero, the low-dimensional representations can still provide some signals from its associated or covariant genes. We conducted experiments on several scRNA-seq datasets to demonstrate that SCRL can significantly outperform those existing methods. SCRL provides two unique advantages: (i) it can integrate both scRNA-seq data and prior biological knowledge for more insightful low-dimensional representations; and (ii) it can simultaneously learn a shared low-dimensional representation for both cells and genes. Consequently, the associations of cell clusters and genes can be explored by examining their correlations in the shared subspace. 

## **MATERIALS AND METHODS** 

## **Overview** 

The basic idea of SCRL is to learn low-dimensional representations by preserving the cell-to-cell proximity and by integrating with the prior gene–gene network. The cells with similar gene expression patterns (constraint by the prior gene–gene network) should be projected to neighbor regions in the reduced subspace. As shown in Figure 1, the method SCRL consists of two steps, the first step is network construction: we construct a Cell-ContextGene network based on the scRNA-seq data and a Gene-ContextGene network based on pathway annotations. The _context-genes_ are introduced in both networks for considering the shared information from the gene expression data and the pathway priors. This formulation is adapted from the concept of ‘context’ in natural language processing (10). In the second step, we combine these two networks and implement joint bipartite network embedding to learn low-dimensional representations for both the cells and the genes. 

## **Model** 

_Network construction._ 

_**Cell-ContextGene network.**_ Given a scRNA-seq dataset with _C cells_ and _A context-genes_ , a bipartite _CellContextGene_ network _Eca_ was constructed as follows: an 

edge was added between the _i_ -th _cell_ and the _j_ -th _contextgene_ , if the corresponding expression _yij >_ 0 (the weight of the edge is equal to _yij_ ). 

_**Gene-ContextGene network.**_ We constructed a bipartite _Gene-ContextGene_ network _Ega_ based on the prior gene– gene interaction or the correlation knowledge (IntPath (11) in this study): an edge with weight 1 was added between the _j*_ -th _gene_ and the _j_ -th _context-gene_ , if the two genes directly connected according to the prior knowledge. 

_Joint bipartite network embedding._ Joint bipartite network embedding aims to learn a mapping function from the original network space to a low-dimensional vector space through embedding multiple bipartite networks ( _CellContextGene_ network and _Gene-ContextGene_ network in this study). 

Let _C_ be the number of _cells_ , _A_ be the number of _contextgenes_ , _G_ be the number of _genes_ . _c_ is a _cell_ , _a_ is a _contextgene_ , _g_ is a _gene_ , we use _i_ = 1,2,..., _C_ to index over the _cells_ , _j_ = 1,2,..., _A_ to index over the _context-genes_ , _j_[∗] = 1 _,_ 2 _, . . . , G_ to index over the _genes_ . The low-dimensional ⃗ representation of _ci_ is _ui_ , the low-dimensional representationis _v_ ⃗ _j_[∗] of _, yai j j_ isis _h_[⃗] the _j_ , theexpressionlow-dimensionallevel of therepresentation _context-gene_ of _jg_ in _j_[∗] the _cell i_ , _w j_[∗] _j_ is the weight between the _gene j_[∗] and the _context-gene j_ . _u_ ⃗ _i , h_[⃗] _j ,_ ⃗ _v j_[∗] ∈ _R[L]_ , where _L_ is the dimension of the low-dimensional representations. For most applications, _L_ varies from 100 to 500, for a balance of the computational time and the memory requirement. 

We define the conditional probability that a _context-gene a j_ in a _cell ci_ as the following softmax function: 

**==> picture [188 x 31] intentionally omitted <==**

According to the observed data, its corresponding empirical distribution is: 

**==> picture [159 x 21] intentionally omitted <==**

**==> picture [159 x 20] intentionally omitted <==**

In this way, we can get the conditional probability distribution of the _cell ci_ over all the _context-genes p_ 1(·| _ci_ ) and the corresponding empirical conditional distribution _p_ ˆ1(·| _ci_ ). 

For preserving the cell-to-cell similarity, naturally we would wish that the conditional distribution _p_ 1(·| _ci_ ) of the _cell ci_ , which is specified by the low-dimensional representation, should be close to the empirical conditional distribution _p_ ˆ1(·| _ci_ ). 

Therefore, our goal is to minimize the following objective function by using the Kullback–Leibler divergence(omitting some constants): 

**==> picture [207 x 24] intentionally omitted <==**

_Nucleic Acids Research, 2017, Vol. 45, No. 19_ _**e166**_ 

PAGE 3 OF 8 

**==> picture [314 x 378] intentionally omitted <==**

**----- Start of picture text -----**<br>
A<br>scRNA-seq data Pathway  data<br>Gene1 Gene2 Gene3 Gene4 Gene5 Gene6 Gene1 Gene2 Gene3 Gene4 Gene5<br>Cell1 0 5 0 0 0 0 Gene1 0 0 1 0 0<br>Cell2 3 0 0 0 0 0 Gene2 0 0 1 0 0<br>Cell3 0 0 100 50 0 0 Gene3 1 1 0 0 0<br>Cell4 0 56 0 0 10 0 Gene4 0 0 0 0 1<br>Cell5 0 0 0 99 0 10 Gene5 0 0 0 1 0<br>Network  Network<br>B Construction Construction<br>Gene 1 Gene 1<br>Gene 1<br>Cell 1 Gene 2 Gene 2<br>Gene 2<br>Cell 2<br>Gene 3 Gene 3<br>Cell 3 Gene 3<br>Gene 4 Gene 4<br>Cell 4 + Gene 4<br>Gene 5 Gene 5<br>Cell 5<br>Gene 5<br>Gene 6 Gene 6<br>Cell Context-Gene Gene Context-Gene<br>Joint bipartite<br>network embedding<br>C         D<br>Low dimensional representation  2D visualization<br>Cell 1<br>Context- Gene 1 gene1Cell 2<br>Context- Gene 2 gene2Cell 3<br>Context- Gene 3 gene3Cell 4 Visualization<br>Context- Gene 4 gene4Cell 5<br>Gene 5<br>Context-gene5<br>Context-gene 6<br>**----- End of picture text -----**<br>


**Figure 1.** Overview of SCRL. ( **A** ) Input data. The left matrix is the scRNA-seq data and the right matrix is the pathway data. ( **B** ) Network construction. SCRL builds a _Cell-ContextGene_ network (left) based on the scRNA-seq data and a _Gene-ContextGene_ network (right) based on the pathway annotations. In these two bipartite networks, the _cells_ are colored blue, the _context-genes_ are colored green and the _genes_ are colored red. The _context-genes_ are shared in the two networks. Then, SCRL combines these two bipartite networks to learn the low-dimensional vector representations for _cells_ , _genes_ and _context-genes_ . ( **C** ) The low-dimensional representation matrixes for _cells_ (blue), _context-genes_ (green) and _genes_ (red). Each row in the matrix represents a low-dimensional vector representation. ( **D** ) Visualization of the low-dimensional representations of the cells learned from SCRL. 

Similarly, we can also get the objective function of the _Gene-ContextGene_ network: 

**==> picture [213 x 19] intentionally omitted <==**

In order to integrate these two sources of information, a straight forward way is to embed the two bipartite networks simultaneously. This can be achieved by minimizing the linear combination of _Oca_ and _Oga_ .The final objective function is therefore: 

**==> picture [174 x 11] intentionally omitted <==**

Finally, we can get the low-dimensional representations for both the cells and the genes. Here, _β_ is the weight for the _Gene-ContextGene_ network. Experiments show that the performance is similar for a wide range of _β_ . So we set _β_ = 1 in the following analysis. However, directly optimizing the softmax term (Equation 1) is computationally expensive, as it needs summing over all _context-genes_ , which could 

be very large. Hence, we adopted sampling-based strategies ‘Negative sampling’ (12) to overcome this problem. Negative sampling transforms the originally computationexpensive loss function into a binary classification proxy objective, which has the same parameters but with much lower computational complexity. The binary classification function aims to discriminate the genuine samples from the real data (the empirical distribution) versus the multiple random samples generated by the noise distribution. Specifically, the Equation (6) can be rewritten as the following objective function: 

**==> picture [248 x 88] intentionally omitted <==**

_**e166** Nucleic Acids Research, 2017, Vol. 45, No. 19_ 

PAGE 4 OF 8 

**Table 1.** A list of scRNA-seq datasets 

|**Table 1.** A list o|f scRNA-seq|datasets||
|---|---|---|---|
|Dataset|Cells|Contextgenes|Genes|
|Guo (13)|330|14 807|5734|
|Petropoulos (14)|1529|19 651|5734|
|Pollen(15)|301|17 277|5734|



bution of the _context-genes_ , which can be used to generate the negative samples. 

We used asynchronous stochastic gradient descent algorithm to optimize the loss function (7). For a random sampled edge (i, j), the gradient will be multiplied by the weight of the edge. There would potentially be a serious problem if the weights of any edges had a large variance, which could have led to ‘gradient explosion and vanishing problem’. To overcome this, we used the edge sampling technique proposed previously by Tang (10). The basic idea is to split the weighted edge into several binary edges. For example, if the weight of edge (i, j) is 10, then we can transform this edge into 10 binary edges. 

The algorithm can be summarized as follows: 

**==> picture [241 x 70] intentionally omitted <==**

In practice, the iteration number T should be proportional to the maximum number of the edges of the two networks. 

_Performance comparison._ We compared the performance of our method SCRL with PCA, t-SNE and ZIFA for cell type identification on three publicly available scRNA-seq datasets. Their cell types are known apriori, providing a golden standard. The datasets used in this study are listed in Table 1. Specifically, we compared our method SCRL with others from both aspects: ‘unsupervised’ (visualization and clustering) and ‘supervised’ (classification). Here, by default, we set the final dimension for the low-dimensional representation learnt by SCRL to be 200 (which may be adjusted by the user). 

In the unsupervised comparison, we firstly showed the cells in 2D, so that we can explore the data structure visually. For SCRL results, we used PCA to project the 200 dimensional representations to 2D for visualization. Then we used the WB-ratio metric (the ratio of average distance within _/_ between clusters) to evaluate the cell separation, where _ci , c j_ represent different cells, _Ck_ represents the cells within the same cluster k, we use _k_ = _1,2,...K_ to index over all clusters. 

**==> picture [154 x 10] intentionally omitted <==**

**==> picture [217 x 10] intentionally omitted <==**

**==> picture [73 x 16] intentionally omitted <==**

In the supervised comparison, we calculated the classification accuracy. For a fair comparison, we projected the data from the initial dimensions to 10 dimensions (the initial low-dimensional representations learnt by SCRL was 200 

dimensions, so we used PCA to get the most important 10 principle components for the following analysis). Then we random sampled a certain proportion of the cells to train the classifiers using one-versus-the-rest linear SVM, and calculated the accuracy rate for the remaining test dataset. We repeated the process 20 times and got the final averaged accuracy rate. 

At last, we found several significant pathways corresponding to each cell type on Guo’s dataset. First, we filtered several cancer and drug-related pathways. Then we calculated the Spearman correlations between one cell type and the genes in each pathway in the low-dimensional representations. We can get some significant pathways among the top 10 percentage ranked pathways for each cell type according to the absolute value of Spearman correlation. 

_Datasets._ We applied our method to three publicly available datasets (Table 1). Guo dataset (13) was from 330 single cells including primordial germ cells (PGC cells), somatic cells (SOMA cells) and inner cell mass cells (ICM cells). Petropoulos dataset (14) was from 1529 single cells representing continuous different embryonic stages (E3–E7) of 88 human preimplantation embryos. Pollen dataset (15) was from 301 single cells that including pluripotent cells, blood cells, skin cells and neural cells from 11 cell lines. 

## **RESULTS** 

How to characterize the cell heterogeneity is a key question in single cell data analysis. So we compared our method SCRL with PCA, t-SNE and ZIFA for the cell type identification from the following two aspects: clustering _/_ visualization and classification. 

## **Clustering and visualization** 

We visualized the results of these datasets in 2D so that the structure of the data can be intuitively explored. Results in Figure 2A show that SCRL can separate the three clusters clearly on the Guo dataset. However, other dimension reduction methods mix the three clusters together. Especially for the rare ICM cells, only SCRL can distinguish them from other cell types. In addition, SCRL with gene–gene information shows better performance than SCRL without it. In the results of SCRL without prior information, ICM cells are still close to several SOMA cells. However, with the prior information, they are well separated. Results in Figure 2B show that for the Petropoulos dataset, SCRL can separate the cells more clearly than the other methods. In the results of SCRL, E6 and E7 cells are obviously separated comparing to other methods. Despite the five cell types are still somewhat mixed, it is expected as those cells used in the study representing a temporal progression, which is more apt to be a continuous time series than discrete cell types. In the low-dimensional space, we also showed the labels of cells which are picked several hours later than E4 cells (marked as E4.late) and several hours earlier than E5 cells (marked as E5.early) in the results, for a better understanding of the developmental process. We can observe that the cells are clearly ordered in agreement with the developmental time. In Figure 2C, for the four cell types in the Pollen 

_Nucleic Acids Research, 2017, Vol. 45, No. 19_ _**e166**_ 

PAGE 5 OF 8 

**==> picture [449 x 596] intentionally omitted <==**

**Figure 2.** Performance comparison of the four-dimensional reduction methods for visualization on the three datasets. ( **A** ) Guo dataset. ( **B** ) Petropoulos dataset. ( **C** ) Pollen dataset. Each point represents a cell and the cell is colored according to its known cell type label. SCRL (no prior) represents the method without using the pathway information. 

_**e166** Nucleic Acids Research, 2017, Vol. 45, No. 19_ 

PAGE 6 OF 8 

**==> picture [232 x 178] intentionally omitted <==**

**----- Start of picture text -----**<br>
0.8 PCA<br>ZIFA<br>0.6<br>0.4<br>0.2<br>0.0<br>Guo Petropoulos Pollen<br>**----- End of picture text -----**<br>


**Figure 3.** Performance comparison of the four-dimensional reduction methods for within-cluster and between-cluster (WB) ratio on the three datasets. The _x_ -axis represents different datasets and the _y_ -axis represents WB-ratio (smaller ratio means better performance). 

dataset, all the methods have similarly good performances expect for ZIFA which behaves relatively worse. 

In order to measure the cell separation more quantitatively, we used the metric WB-ratio (ratio of average distance within _/_ between clusters) to assess the cell separation in 2D, a smaller ratio means a better performance. As show in Figure 3, the quantitative results are indeed consistent with the intuitive visualization. The value of SCRL’s WBratio is the best comparing with the other three methods for these three datasets. Overall, these results indicate that SCRL has a superior unsupervised performance. 

## **Classification** 

In general, the results in Figure 4 show that SCRL always has a better classification performance than PCA, t-SNE and ZIFA on these three datasets, when the proportion of training cells varies from 1 to 10%. The performance of SCRL is persistently better than others even as the proportion of training data decreases, which indicates that SCRL is more robust to the change in the number of training samples. More specifically, for the Guo dataset and the Petropoulos dataset, SCRL shows obvious improvements than PCA, t-SNE and ZIFA. For the Pollen dataset, these four methods have comparable performances, except that ZIFA had worse behavior for the lower proportion of training dataset. Regarding to the prior gene–gene information, the SCRL with the prior information consistently outperformed that without. All these results suggest that the prior biological network information can improve the cell classification performance. When the proportion of training cells varies from 5% to 95%, we can observe that t-SNE has poor performances even when 95% cells were used as training dataset. The other methods show comparable performances for the Guo and Pollen datasets when more than 50% cells were used for training(see Supplementary Figure S1). For the two datasets, we can see different cell populations can be easily separated based on the visualization 

results (Figure 2). However, for the Petropoulos dataset, the cells in some developmental stages are mixed. In that dataset, SCRL shows consistent better performances than the other methods. These results indicate that SCRL can better represent the heterogeneities when the differences between different cell populations are small. 

In addition, we tested the dimension sensitivity of SCRL on the three datasets. We set the percentage of training data as 10%. The dimension ranged from 10 to 1280. Given a fixed dimension of low-dimensional representations, we learned the low-dimensional representation for each cell. We randomly sampled 10% of cells to train the classifier by using the one-versus-the-rest linear SVM, and calculated the accuracy rate for the left 90% test cells. We repeated the process 20 times and got the final accuracy rate. The results of classification accuracy were shown in Figure 5A. Before the step of training the classifier, we used PCA to project the initial dimensional representations to 10D for classification, the results were shown in Figure 5B. We can observe that the classification accuracy of SCRL is not sensitive to the dimension number from 100 to 200 dimensions. 

## **Finding the significant pathways for each cell type** 

SCRL gets the low-dimensional representations for both the genes and the cells simultaneously. By calculating the similarity between cell types and pathways based on the low-dimensional representations of the cells and the genes, we can extract the significant pathways corresponding to a specific cell type as a supplement to the GO enrichment. First, we calculated the mean representation of this cell type and the mean representation of each pathway. Then we calculated the Spearman correlation between them. Here we take the Guo dataset as an example, which aims at studying the development and regulation of human primordial germ cells (PGCs). They generated 11 ICM cells from the blastocysts, 233 PGCs (84 female PGCs and 149 male PGCs) and 86 SOMA cells. We extracted several interesting pathways among the top 10% ranked pathways for each cell type. As shown in Table 2, in ICM cells, we found the Wnt signaling pathway, the cell cycle pathway and the MAPK signaling pathway were among the top-ranked pathways. Among them, the Wnt signaling pathway is known to play an important role in regulating pluripotency (16). The cell cyclerelated pathways are essential for the self-renewal and proliferation of ICM cells (17). The estrogen signaling pathway, the GnRH signaling pathway, the Wnt signaling pathway and the TGF Beta signaling pathway were ranked on top for the female PGCs, so were the GnRH signaling pathway and the Wnt signaling pathway for the male PGCs. Among them, the Wnt signaling pathway is essential in affecting PGC’s fate (18), and the TGF Beta signaling pathway is essential in modulating PGC mitosis (19). The GnRH signaling pathway and the gonadal hormones-related pathway are important in PGC cells (20). For SOMA cells, the B-cell receptor signaling pathway, the T-cell receptor signaling pathway and the Oocyte meiosis pathway were identified. For the Oocyte meiosis pathway, as reported in a recent study (21), SOMA cells could secrete Retinoic Acid, which is the key signal for induction of meiosis. 

_Nucleic Acids Research, 2017, Vol. 45, No. 19_ _**e166**_ 

PAGE 7 OF 8 

**==> picture [499 x 139] intentionally omitted <==**

**----- Start of picture text -----**<br>
A                                                           B                                                              C<br>Guo classifier accuracy Petropoulos classifier accuracyGuo classifier accuracy Petropoulos classifier accuracyPGuo classifier accuracyllen Cla s fier a curacy<br>1.0 0.91.0 0.91.0<br>1.0<br>0.9 0.9 0.9<br>0.8 0.8<br>0.8<br>0.8 0.8 0.8<br>0.7 0.70.6<br>0.7 0.7 0.7<br>PCA PCA PCA<br>0.6 t−SNEZIFA 0.60.6 t−SNE ZIFA 0.60.40.6 t−SNE ZIFA<br>SCRL(no prior) SCRL(no prior) SCRL(no prior)<br>SCRL SCRL SCRL<br>2.5 5.0 7.5 10.0 2.5 5.0 7.5 10.0 2.5 5.0 7.5 10.0<br>percentage of cells for training classifier percentage of cells for training classifier percentage of cells for training classifier<br>accuracy accuracy accuracy<br>**----- End of picture text -----**<br>


**Figure 4.** Performance comparison of the four-dimensional reduction methods for classification accuracy on the three datasets. ( **A** ) Guo dataset. ( **B** ) Petropoulos dataset. ( **C** ) Pollen dataset. The _x_ -axis corresponds to the percentage (from 1 to 10%) of the cells for training classifier, each color represents one method. The _y_ -axis represents the classification accuracy for the test data. 

**==> picture [399 x 161] intentionally omitted <==**

**----- Start of picture text -----**<br>
A                                                                                        B<br>Dimension sensitivity of SCRL Dimension ensitivity of SCRL after PCADimension sensitivity of SCRL<br>1.0 1.0<br>0.9 0.9<br>0.8 0.8<br>0.7 0.7<br>Guo Guo<br>Petropoulos Petropoulos<br>Pollen Pollen<br>0 200 400 600 800 1000 1200 0 200 400 600 800 1000 1200<br>dimension number dimension number<br>accuracy accuracy<br>**----- End of picture text -----**<br>


**Figure 5.** Dimension sensitivity of SCRL on the three datasets. ( **A** ) Dimension sensitivity of SCRL. ( **B** ) Dimension sensitivity of SCRL after PCA. Each color corresponds to one dataset, the _x_ -axis represents different dimensions, the _y_ -axis represents the classification accuracy. 

**Table 2.** Significant pathways corresponding to each cell type 

|**Table 2.** Signifca|nt pathways corresponding to each ce|ll type|
|---|---|---|
|Cell type|Signifcantpathway|Rank|
|ICM cell|Wnt signaling pathway|9|
||Cell cycle|12|
||MAPK signaling pathway|13|
|Female PGC cell|Estrogen signaling|8|
||GnRH signaling pathway|19|
||Wnt signaling pathway|35|
||TGF beta signaling pathway|37|
|Male PGC cell|GnRH signaling pathway|30|
||Wnt signaling pathway|44|
|SOMA cell|B cell receptor signaling pathway|10|
||T cell receptor signaling pathway|16|
||Oocyte meiosis|19|



In addition, we projected several marker genes and all cells in the same space. As shown in Supplementary Figures S2 and 3, interestingly, we could observe that the pluripotency marker genes POU5F1 and NANOG, the germline marker genes KIT, ALPL, SOX17 and CD38 were closely linked to the PGCs (The details are in the Supplementary File). As shown in Supplementary Table S1, the Euclidean distance between the selected marker gene and the cell type is consistent with the visualization. This result further supports the utility of the joint embedding for both the cells and the genes. 

## **DISCUSSION** 

In summary, our results demonstrate that SCRL outperforms other existing dimensional reduction methods based on different criteria in the study of the cell heterogeneity. In addition, the edge-sampling based optimization method ensures the efficiency and the effectiveness, which is able to handle large datasets (the detailed runtime comparison is shown in Supplementary Figure S5). Furthermore, SCRL offers a novel integrative framework for the comprehensive single cell heterogeneity analysis. It can simultaneously integrate multiple sources of network information for learning low-dimensional representations, hence overcoming the high noise of scRNA-seq data. For a proof of principle, here we combined scRNA-seq data and pathway information. This framework may be extended to integrate scRNAseq data with bulk RNA-seq data, mass cytometry data, etc., which is specially promising in future single cell multiomics data analysis. In addition, SCRL can project cells and genes into a common (shared) subspace, therefore providing a novel way to further explore the relationship between genes and cells. 

Bringing in prior pathway information can help reduce the effects of drop-out events to some extent. However, just as every coin has two sides, the gene pair information that 

_**e166** Nucleic Acids Research, 2017, Vol. 45, No. 19_ 

PAGE 8 OF 8 

IntPath has provided only includes a subset of the full reference genes, so the low representations learnt for the genes are incomplete. This incompleteness could reduce the power of SCRL for finding marker genes and significant pathways. After getting the low-dimensional representations for both the genes and the cells, we adopted a simple straightforward way to explore the relationship between them. Further experiments would be required to narrow down and validate any predicted marker genes and significant pathways. 

## **DATA AVAILABILITY** 

A C++ based software implementation of SCRL is made freely available online via https://github.com/SuntreeLi/ SCRL. 

## **SUPPLEMENTARY DATA** 

Supplementary Data are available at NAR Online. 

## **ACKNOWLEDGEMENTS** 

The authors wish to thank Minping Qian and Jiakui Ji for their comments and suggestions; Mohamed Nadhir Djekidel, Qingyang Ding, Peng Zhang, Qiongye Dong, Daniel Edsg¨ard and Alex A Pollen for their technical support; Guiying Wu, Jiadong Zhu, Dongfang Wang, Zehua Liu, Jie Xiong, Jianlin Liang, Qiang Song and Kui Hua for the discussions. 

_Authors’ contributions:_ X.Y.L., M.Q.Z. and J.G. initiated the project. X.Y.L. developed the method and performed the data analysis. X.Y.L. and W.Z.C. wrote the codes and implemented the software. W.Z.C., Y.C. and X.G.Z. suggested some improvements on the workflow and did some results checks. X.Y.L., M.Q.Z. and J.G. wrote the manuscript. All authors read and approved the final manuscript. 

## **FUNDING** 

National Nature Science Foundation of China [31301044, 31671384, 31361163004, 61370035]; National Basic Research Program of China [2017YFA0505500]; Tsinghua National Laboratory for Information Science and Technology Cross-discipline Foundation; NIH [MH102616 to M.Q.Z.]. 

_Conflict of interest statement._ None declared. 

## **REFERENCES** 

1. Tang,F., Barbacioru,C., Wang,Y., Nordman,E., Lee,C., Xu,N., Wang,X., Bodeau,J., Tuch,B.B., Siddiqui,A. _et al._ (2009) mRNA-Seq whole-transcriptome analysis of a single cell. _Nat. Methods_ , **6** , 377–382. 

2. Wu,A.R., Neff,N.F., Kalisky,T., Dalerba,P., Treutlein,B., Rothenberg,M.E., Mburu,F.M., Mantalas,G.L., Sim,S. _et al._ (2014) Quantitative assessment of single-cell RNA-sequencing methods. _Nat. Methods_ , **11** , 41–46. 

3. Kolodziejczyk,A.A., Kim,J.K., Svensson,V., Marioni,J.C. and Teichmann,S.A. (2015). The technology and biology of single-cell RNA sequencing. _Mol. Cell_ , **58** , 610–620. 

4. Anders,S. and Huber,W. (2010) Differential expression analysis for sequence count data. _Genome Biol._ , **11** , R106. 

5. Trapnell,C., Roberts,A., Goff,L., Pertea,G., Kim,D., Kelley,D.R., Pimentel,H., Salzberg,S.L., Rinn,J.L. and Pachter,L. (2012) Differential gene and transcript expression analysis of RNA-seq experiments with TopHat and Cufflinks. _Nat. Protoc._ , **7** , 562–578. 

6. Robinson,M.D., McCarthy,D.J. and Smyth,G.K. (2010) edgeR: a Bioconductor package for differential expression analysis of digital gene expression data. _Bioinformatics_ , **26** , 139–140. 

7. Wold,S., Esbensen,K. and Geladi,P. (1987) Principal Component Analysis. _Chemometrics and intelligent laboratory systems_ , **2** , 37–52. 

8. Maaten,L.V.D. and Hinton,G. (2008) Visualizing data using t-SNE. _J. Mach. Learn. Res._ , **9** , 2579–2605. 

9. Pierson,E. and Yau,C. (2015) ZIFA: dimensionality reduction for zero-inflated single-cell gene expression analysis. _Genome Biol._ , **16** , 241. 

10. Tang,J., Qu,M., Wang,M., Zhang,M., Yan,J. and Mei,Q. (2015) Line: large-scale information network embedding. In: _Proceedings of the 24th International Conference on World Wide Web_ . Florence, pp. 1067–1077. 

11. Zhou,H., Jin,J., Zhang,H., Yi,B., Wozniak,M. and Wong,L. (2012) IntPath–an integrated pathway gene relationship database for model organisms and important pathogens. _BMC Syst. Biol._ , **6** , S2. 

12. Mikolov,T., Sutskever,I., Chen,K., Corrado,G.S. and Dean,J. (2013) Distributed representations of words and phrases and their compositionality. In: Burges,CJC, Bottou,L, Welling,M, Ghahramani,Z and Weinberger,KQ (eds). _Advances in Neural Information Processing Systems_ . Lake Tahoe, pp. 3111–3119. 

13. Guo,F., Yan,L., Guo,H., Li,L., Hu,B., Zhao,Y., Yong,J., Hu,Y., Wang,X., Wei,Y. _et al._ (2015) The transcriptome and DNA methylome landscapes of human primordial germ cells. _Cell_ , **161** , 1437–1452. 

14. Petropoulos,S., Edsg¨ard,D., Reinius,B., Deng,Q., Panula,S.P., Codeluppi,S., Plaza Reyes,A., Linnarsson,S., Sandberg,R. and Lanner,F. (2016) Single-cell RNA-seq reveals lineage and X chromosome dynamics in human preimplantation embryos. _Cell_ , **165** , 1012–1026. 

15. Pollen,A.A., Nowakowski,T.J., Shuga,J., Wang,X., Leyrat,A.A., Lui,J.H., Li,N., Szpankowski,L., Fowler,B., Chen,P. _et al._ (2014) Low-coverage single-cell mRNA sequencing reveals cellular heterogeneity and activated signaling pathways in developing cerebral cortex. _Nat. Biotechnol._ , **32** , 1053–1058. 

16. Sokol,S.Y. (2011) Maintaining embryonic stem cell pluripotency with Wnt signaling. _Development_ , **138** , 4341–4350. 

17. Lee,J., Go,Y., Kang,I., Han,Y.M. and Kim,J. (2010) Oct-4 controls cell-cycle progression of embryonic stem cells. _Biochem. J._ , **426** , 171–181. 

18. Nikolic,A., Volarevic,V., Armstrong,L., Lako,M. and Stojkovic,M. (2015) Primordial germ cells: current knowledge and perspectives. _Stem Cells Int._ , **2016** , 1741072. 

19. James,D., Levine,A.J., Besser,D. and Hemmati-Brivanlou,A. (2005) TGF� _/_ activin _/_ nodal signaling is necessary for the maintenance of pluripotency in human embryonic stem cells. _Development_ , **132** , 1273–1282. 

20. Pareek,T.K., Joshi,A.R., Sanyal,A. and Dighe,R.R. (2007) Insights into male germ cell apoptosis due to depletion of gonadotropins caused by GnRH antagonists. _Apoptosis_ , **12** , 1085–1100. 

21. Mu,X., Wen,J., Guo,M., Wang,J., Li,G., Wang,Z., Wang,Y., Teng,Z., Cui,Y. and Xia,G. (2013) Retinoic acid derived from the fetal ovary initiates meiosis in mouse germ cells. _Journal of cellular physiology_ , **228** , 627–639. 

