# **Sequence-to-Image Transformation for Sequence Classification Using Rips Complex Construction and Chaos Game Representation** 

Sarwan Ali[1] _[,]_[+] , Taslim Murad[2] _[,]_[+] _[,][∗]_ , and Imdadullah Khan[3] _[,][∗]_ 

> 1 Columbia University, NY, USA `sa4559@cumc.columbia.edu` 

> 2 IBA, Karachi, Pakistan `taslim.murad@yahoo.com` 

> 3 Lahore University of Management Sciences, Lahore, Pakistan `imdad.khan@lums.edu.pk` 

> +Joint First Authors, , * Corresponding author 

**Abstract.** Traditional feature engineering approaches for molecular sequence classification suffer from sparsity issues and computational complexity, while deep learning models often underperform on tabular biological data. This paper introduces a novel topological approach that transforms molecular sequences into images by combining Chaos Game Representation (CGR) with Rips complex construction from algebraic topology. Our method maps sequence elements to 2D coordinates via CGR, computes pairwise distances, and constructs Rips complexes to capture both local structural and global topological features. We provide formal guarantees on representation uniqueness, topological stability, and information preservation. Extensive experiments on anticancer peptide datasets demonstrate superior performance over vector-based, sequence language models, and existing image-based methods, achieving 86.8% and 94.5% accuracy on breast and lung cancer datasets, respectively. The topological representation preserves critical sequence information while enabling effective utilization of vision-based deep learning architectures for molecular sequence analysis. 

**Keywords:** Classification · Chaos Game Representation · Image Transformation · Protein Sequence · Lung Cancer. 

## **1 Introduction** 

Probing into sequences, particularly in the realm of protein analysis [22], is a fundamental pursuit in bioinformatics with far-reaching implications across drug discovery, disease identification, and personalized medicine. Understanding the intricacies of biological sequences, including their attributes, functions, structures, and evolutionary dynamics, holds crucial significance for unraveling biological mechanisms and devising effective therapeutic strategies [16]. 

The fundamental challenge in molecular sequence analysis lies in the _representation learning problem_ : how to encode discrete biological sequences into 

2 S. Ali et al. 

continuous vector spaces while preserving both local patterns and global structural properties. Traditional approaches face several limitations: 

1. **Curse of Dimensionality** : k-mer based methods suffer from exponential growth in feature space size ( _|Σ|[k]_ for alphabet _Σ_ and k-mer length _k_ ). 

2. **Information Loss** : Fixed-length vectorization methods lose sequential dependencies and long-range correlations. 

3. **Domain Gap** : Pre-trained language models, while powerful, may not capture domain-specific biological properties effectively. 

Methods for phylogenetic analysis of biological sequences [7], once foundational, are now hindered by the sheer volume of available data. These methods, while computationally intensive and reliant on substantial domain expertise, struggle to scale effectively, leading to incomplete or costly results. In response, a multitude of feature engineering approaches have emerged to transform sequences into numerical formats suitable for machine learning (ML) and deep learning (DL) analyses, leveraging the efficiency of ML/DL models with large datasets. For instance, techniques like One-Hot Encoding [12] (OHE) attempt to represent sequences as binary vectors, yet they are alignment-based and suffer from sparsity issues, necessitating resource-intensive sequence alignment procedures. Similarly, methods based on _k_ -mers for feature embeddings encounter challenges with sparsity and computational complexity [1]. Additionally, neural network-driven approaches for feature extraction demand significant amounts of training data for optimal performance, which can be costly and challenging to obtain, especially in medical contexts [17,23]. 

Deep learning (DL) models have demonstrated remarkable performance in various domains, such as computer vision and natural language processing. However, they often perform suboptimally compared to tree-based models when applied to tabular data [18]. This limitation has prompted the exploration of alternative data representations that can better leverage the strengths of DL models. 

One promising approach involves transforming molecular sequences into images, enabling the use of powerful vision-based DL models for sequence classification. While this technique has been explored for DNA sequences [24], its application to molecular sequences such as proteins and SMILES strings remains relatively unexplored in the literature. 

We introduce a novel method combining Rips complex construction and Chaos Game Representation (CGR) for sequence-to-image transformation. Our approach leverages topological data analysis (TDA) to capture multi-scale structural features invariant to sequence perturbations. The Rips complex captures topological features [4], while CGR maps sequences to unique 2D coordinates [11]. **Contributions:** 

1. Address the unexplored application of vision models to molecular sequences (Anti-Cancer Peptides). 

2. Introduce a novel Rips complex + CGR transformation method. 

3. Demonstrate superior performance over vector-based, image-based, and stateof-the-art baselines on two datasets. 

Title Suppressed Due to Excessive Length 

3 

## **2 Related Work** 

Deep learning has revolutionized various fields, including computer vision, natural language processing, and bioinformatics. However, its application to tabular data has shown limitations, often performing suboptimally compared to traditional tree-based models. Shwartz-Ziv and Armon [18] discuss these limitations and highlight the need for new data representation techniques to leverage the strengths of deep learning models in this domain. 

In the context of molecular sequence analysis, several methods have been developed to encode sequence data for machine learning algorithms. Traditional approaches often rely on handcrafted features or sequential models such as recurrent neural networks (RNNs) and convolutional neural networks (CNNs). Zou and Huss [24] provide a comprehensive overview of deep learning applications in genomics, emphasizing the potential of DL models in extracting meaningful patterns from sequence data. However, these approaches often encounter challenges such as sparsity in binary vector representations [12,1], high computational costs in computing _k_ -mers for feature embeddings, and large training data requirements for neural network-based embeddings [17,23]. Moreover, techniques based on pre-trained models for feature extraction [9] and kernel matrix representations [2] have been proposed but face challenges related to computational efficiency and memory usage. 

To address the above issues, recent methodologies have focused on transforming sequences into images using Chaos Game Representation (CGR). CGR transforms sequences into unique visual patterns, preserving the structural properties of the sequence [11]. This method has been applied primarily to DNA sequences, enabling the visualization of genomic features and aiding in sequence classification tasks [11]. Recent efforts uses the idea of CGR for protein sequences [15,14], offering more intuitive visualizations compared to pixel-based mappings. These advancements highlight the ongoing exploration of innovative data representation techniques in bioinformatics and machine learning, aiming to enhance the analysis and interpretation of biological sequence data. However, these methods do not efficiently preserve the overall structure of the sequences while transforming the sequences into images. 

Topological Data Analysis (TDA) offers another powerful set of tools for understanding the shape and structure of data. The Rips complex, a central concept in TDA, constructs simplicial complexes based on the distances between data points, capturing topological features such as connected components and holes [4]. However, such methods are not used in the literature for sequence-toimage-based transformation to perform sequence classification. Despite the advancements discussed above, the application of vision-based deep learning models to molecular sequence data remains relatively unexplored. 

## **3 Proposed Approach** 

We transform molecular sequences into images using Chaos Game Representation (CGR) and Rips complex construction, generating visual representations 

4 S. Ali et al. 

that capture both structural and topological features for vision-based deep learning classification. 

## **3.1 Chaos Game Representation (CGR)** 

CGR maps sequences to unique 2D coordinates, preserving inherent sequence information [11]. For a molecular sequence _P_ with _n_ elements _S_ = _{s_ 1 _, s_ 2 _, . . . , sn}_ , each element _si_ maps to coordinates **p** _i_ = ( _xi, yi_ ): 

**==> picture [198 x 11] intentionally omitted <==**

where _f_ maps sequence element _si_ to point **p** _i_ . The CGR mapping is defined as: 

**==> picture [236 x 11] intentionally omitted <==**

where _α ∈_ (0 _,_ 1) is a scaling factor and _c_ ( _si_ ) is the fixed coordinate for symbol _si ∈ Σ_ (Algorithm 1, line 3). The final coordinate set is: 

**==> picture [221 x 11] intentionally omitted <==**

## **3.2 Distance Matrix Computation** 

We compute pairwise Euclidean distances to construct distance matrix **D** : 

**==> picture [242 x 85] intentionally omitted <==**

## **3.3 Rips Complex Construction** 

**Definition 1.** _The Rips complex from topological data analysis (TDA) captures topological features by connecting points (vertices) within distance ϵ [4]._ 

Given point set **P** and distance matrix **D** , simplices form if all pairwise distances satisfy _dij ≤ ϵ_ . A 1-simplex (edge) connects **p** _i_ and **p** _j_ if _dij ≤ ϵ_ ; a 2-simplex (triangle) forms when three points satisfy this condition pairwise. Formally, the Rips complex _Rϵ_ ( **P** ) is: 

**==> picture [274 x 11] intentionally omitted <==**

Algorithm 2 constructs the Rips complex to capture connected components and higher-dimensional holes. 

The threshold _ϵ_ balances Rips complex complexity and connection density; we use _ϵ_ = 0 _._ 3 based on validation experiments. The nested loop considers each point pair once, avoiding duplicates. 

Title Suppressed Due to Excessive Length 

5 

**Algorithm 1** Mapping Amino Acids to Coordinates and Plotting Rips Complex 

**Input:** Molecular sequence _P_ , threshold distance _ϵ_ **Output:** Plot of Rips complex 1: amino_acids _←_ P 2: AA_to_coord _←{}_ 3: **for** aa _∈_ amino_acids **do** 4: AA_to_coord[aa] _← f_ ( _aa_ ) from Equation 1 5: **end for** 6: coords _←_ [AA_to_coord[ _aa_ ] for _aa_ in _P_ ] 7: dist_matrix _←_ distance_matrix(coords _,_ coords) 8: simplices _←_ RipsComplex(coords, dist_matrix, _ϵ_ ) 9: plt.figure(figsize = (8 _,_ 8)) 10: **for** simplex _∈_ simplices **do** 11: **if** len(simplex) == 1 **then** 12: _i ←_ simplex[0] 13: plt.plot(coords[ _i,_ 0] _,_ coords[ _i,_ 1]) 14: **else if** len(simplex) == 2 **then** 15: _i, j ←_ simplex 16: xCoord _←_ coords[i, 0], coords[j, 0] 17: yCoord _←_ coords[i, 1], coords[j, 1] 18: plt.plot([ _xCoord_ ] _,_ [ _yCoord_ ]) 19: **end if** 20: **end for** 21: plt.title(f’Rips Complex with epsilon = ’ _, ϵ_ ) 22: plt.xlabel( _[′] X[′]_ ), plt.ylabel( _[′] Y[′]_ ), plt.grid(True), plt.show() 

**Algorithm 2** Rips Complex Construction 

1: **function** RipsComplex(coords _,_ dist_matrix _, ϵ_ ) 2: _n ←_ length(coords) 3: simplices _←_ [] 4: //*Adding vertices*// 5: **for** _i ←_ 0 to _n −_ 1 **do** 6: simplices.append([ _i_ ]) 7: **end for** 8: //*Adding edges*// 9: **for** _i ←_ 0 to _n −_ 1 **do** 10: **for** _j ← i_ + 1 to _n −_ 1 **do** 11: **if** dist_matrix[ _i, j_ ] _≤ ϵ_ **then** 12: simplices.append([ _i, j_ ]) 13: **end if** 14: **end for** 15: **end for** 16: **return** simplices 17: **end function** 

_Remark 1._ We focus on vertices and edges for simplified construction and visualization. Including higher-order simplices would require additional computational steps. 

Vertices and edges are visualized as points and connecting lines, providing visual representations of structural and topological features for deep learning classification. Figure 1 shows an example for protein sequence “ACDEFGHIKLMNPQRSTVWYAAAA”. 

The isolated point at [0.5,0] in Figure 1 represents a separate connected component—no other points are within distance _ϵ_ . This may indicate a structurally or functionally distinct sequence element (amino acid/nucleotide) with unique properties, suggesting a rare feature or outlier in the sequence structure. 

6 S. Ali et al. 

**==> picture [104 x 98] intentionally omitted <==**

Fig. 1: Rips complex for sample protein sequence “ACDEFGHIKLMNPQRSTVWYAAAA" 

## **3.4 Justification** 

Combining CGR and Rips complex construction captures both structural (via unique coordinate mapping) and topological features (connected components, higher-order simplices). This generates informative visual representations suitable for vision-based deep learning, particularly for molecular sequences with complex structural and topological properties. 

## **4 Formal Guarantees on Representational Power** 

We establish mathematical guarantees for uniqueness, stability, and expressiveness of our CGR-Rips approach. 

## **4.1 Uniqueness Guarantee for CGR** 

Let _S_ = _{s_ 1 _, s_ 2 _, . . . , sn}_ be a molecular sequence where _si ∈ Σ_ (finite alphabet). CGR maps each _si_ to a 2D point: 

**==> picture [236 x 11] intentionally omitted <==**

where _pi_ is the position of the _i_ -th element, _α ∈_ (0 _,_ 1) is a scaling factor, and _c_ ( _si_ ) is the fixed coordinate for _si ∈ Σ_ . 

**Uniqueness of CGR Mapping** For distinct sequences _S_ 1 = _S_ 2 of length _n_ , the CGR images differ: _I_ ( _S_ 1) = _I_ ( _S_ 2). The recursive definition of _pi_ uniquely encodes the entire sequence up to position _i_ . 

**Mathematical Guarantee** Let _f_ CGR : _Σ[n] →_ R[2] be the CGR mapping. For any distinct sequences: 

_f_ CGR( _S_ 1) _̸_ = _f_ CGR( _S_ 2) for all _S_ 1 = _S_ 2 _∈ Σ[n] ._ 

This establishes that CGR uniquely encodes molecular sequences into the 2D plane. 

Title Suppressed Due to Excessive Length 

7 

## **4.2 Topological Stability Guarantee for Rips Complex** 

The Rips complex _Rϵ_ ( _S_ ) connects vertices based on pairwise distances with distance metric _d_ : 

**==> picture [264 x 12] intentionally omitted <==**

**Persistence and Stability** Rips complex construction is stable under perturbations. For sequences _S_ 1 _, S_ 2 with Gromov-Hausdorff distance _d_ GH( _S_ 1 _, S_ 2), the bottleneck distance _dB_ between persistence diagrams satisfies: 

**==> picture [260 x 11] intentionally omitted <==**

where _DR_ ( _S_ ) is the persistence diagram and _C_ is a constant. 

**Definition 2.** _**Gromov-Hausdorff Distance** (dGH): Measures distance between metric spaces; quantifies difference between point clouds from S_ 1 _and S_ 2 _._ 

**Definition 3.** _**Bottleneck Distance** (dB): Measures discrepancy between persistence diagrams; compares topological features from different Rips complexes._ 

Equation 9 ensures small sequence perturbations yield small topological feature changes, providing stability guarantees and robustness to data perturbations. 

## **4.3 Expressiveness Guarantee** 

Combined CGR-Rips representation captures local structural information (CGR) and global topological features (Rips complex). 

**Information Preservation** Let _I_ CGR-Rips : _Σ[n] →_ R[2] _× Rϵ_ represent the combined transformation. The map is injective: 

**==> picture [195 x 12] intentionally omitted <==**

This ensures sufficient information retention to distinguish different molecular sequences. 

## **4.4 Multi-Scale Representation** 

Varying threshold _ϵ_ provides multi-scale representation, capturing topological features at different granularities. For sequence _S_ , we obtain _{Rϵ_ ( _S_ ) _| ϵ ≥_ 0 _}_ , each encoding features at different scales. 

8 S. Ali et al. 

**Guarantee** For sequences _S_ 1 and _S_ 2 distinguishable at any scale: 

**==> picture [260 x 11] intentionally omitted <==**

Even if sequences have similar topological features at one scale, they can be distinguished at others. This multi-scale approach captures both coarse and fine-grained topological structures. 

## **4.5 Approximation Quality** 

**Lemma 1 (Rips Complex Approximation Error).** _For point cloud P from CGR, the Rips complex Rϵ_ ( _P_ ) _provides a_ (1+ _δ_ ) _-approximation to true topological features, where δ_ = _O_ ( _ϵ/σ_ ) _and σ is the minimum separation between sequence elements in CGR space._ 

## **4.6 Generalization Bounds** 

**Theorem 1 (PAC-Bayes Bound for CGR-Rips Classification).** _Let H be the CNN classifier hypothesis class on CGR-Rips images. With probability at least_ 1 _− δ, for any h ∈H:_ 

**==> picture [175 x 25] intentionally omitted <==**

_where R_ ( _h_ ) _is true risk, R_[ˆ] ( _h_ ) _is empirical risk, d is effective dimension, and m is sample size._ 

## **4.7 Robustness Analysis** 

**Definition 4 (Sequence Perturbation Model).** _Perturbation model Pσ introduces noise through: (1) point mutations (σp), (2) insertions/deletions (σindel), (3) sequence truncation (σtrunc)._ 

**Theorem 2 (Robustness to Sequence Perturbations).** _Classification accuracy degrades gracefully under Pσ:_ 

**==> picture [147 x 11] intentionally omitted <==**

_for constant C depending on the Lipschitz constant of the pipeline._ 

## **5 Experimental Setup** 

Experiments were conducted on Intel(R) Xeon(R) CPU E7-4850 v4 @ 2.40GHz, Ubuntu 64-bit OS (16.04.7 LTS) with 3023 GB RAM using Python. We evaluate using accuracy, precision, recall, weighted F1, macro F1, ROC-AUC, and training runtime. 

Title Suppressed Due to Excessive Length 

9 

## **5.1 Dataset Statistics** 

The Membranolytic anticancer peptides (ACPs) dataset [6] contains peptide sequences and anticancer activities against breast and lung cancer cell lines. We use Breast Cancer (949 sequences) and Lung Cancer (901 sequences) datasets with four activity labels: "very active," "moderately active," "experimental inactive," and "virtual inactive." Table 1 presents dataset statistics. 

|ACPs Category<br>Count Min. Max. Avg.<br>Inactive-Virtual<br>750<br>8<br>30<br>16.64<br>Moderate Active<br>98<br>10<br>38<br>18.44<br>Inactive-Experimental<br>83<br>5<br>38<br>15.02<br>Very Active<br>18<br>13<br>28<br>19.33<br>Total<br>949<br>-<br>-<br>-<br>Breast cancer data|ACPs Category<br>Count Min. Max. Avg.|
|---|---|
||Inactive-Virtual<br>750<br>8<br>30<br>16.64<br>Moderate Active<br>75<br>11<br>38<br>17.76<br>Inactive-Experimental<br>52<br>5<br>38<br>14.5<br>Very Active<br>24<br>13<br>28<br>20.70|
||Total<br>901<br>-<br>-<br>-|
||Lung cancer data|



Table 1: Dataset statistics showing min., max., and average sequence lengths. 

We compare against three baseline groups: vector-based, sequence LLM, and image-based methods. Vector-based and sequence LLM baselines (OHE [12], Spike2Vec [1], Minimizer [5], Spaced _k_ -mer [20], PWM2Vec [3], WDGRL [17], Auto-Encoder [23], SeqVec [9]) generate embeddings using feature engineering or neural networks for ML/DL supervised analysis. Image-based baselines (FCGR [13], RandomCGR [14], Spike2CGR [15]) transform sequences into 2D images for vision DL models. 

For vector-based baselines, we use nearest neighbor classifier with neighbors selected via validation. Data is split 80-20% for training-testing, with training further split 70-30% for training-validation using stratified sampling to preserve class distribution. 

For image-based baselines, we use custom CNNs (1-layer, 3-layer, 4-layer) with each block containing convolution, ReLU activation, and max-pooling layers to investigate hidden layer impact. We also use pre-trained vision models: ResNet-50 [8], EfficientNet [21], DenseNet [10], and VGG19 [19]. All hyperparameters are tuned via validation. 

## **6 Results And Discussion** 

The classification results for the Breast Cancer dataset are summarized in Table 2. In the Breast Cancer dataset, our method achieved an accuracy of 86 _._ 8%, surpassing all vector-based and image-based baselines. Compared to the embeddingbased pre-trained language model, i.e., SeqVec, the performance of our method is better by 19 _._ 4%. The precision, recall, F1-score, and ROC-AUC metrics also demonstrate the superiority of our approach. We also observed that the F1weighted score indicates a robust performance across different classes, especially in distinguishing between "Very Active", which is crucial for clinical applications. 

10 S. Ali et al. 

|Method|Algorithm|DL<br>Model<br>Acc. _↑_Prec. _↑_Recall _↑_F1 weigh.<br>_↑_<br>F1 Macro<br>_↑_<br>ROC-<br>AUC _↑_|Train.<br>run-<br>time (sec.) _↓_|
|---|---|---|---|
|Vector<br>Based|OHE<br>Spike2Vec<br>Minimizer<br>Spaced k-mer <br>PWM2Vec<br>WDGRL<br>Auto-Encode|-<br>0.609<br>0.853<br>0.609<br>0.676<br>0.395<br>0.678|0.069|
|||-<br>0.241<br>0.298<br>0.241<br>0.212<br>0.200<br>0.550|0.133|
|||-<br>0.577<br>0.807<br>0.577<br>0.635<br>0.332<br>0.616|0.149|
|||-<br>0.276<br>0.460<br>0.276<br>0.253<br>0.216<br>0.559|1.036|
|||-<br>0.199<br>0.808<br>0.199<br>0.221<br>0.190<br>0.541|0.618|
|||-<br>0.794<br>0.715<br>0.794<br>0.730<br>0.270<br>0.518|**0.016**|
|||r -<br>0.832<br>0.802<br>0.832<br>0.804<br>0.431<br>0.645|0.067|
|LLM|SeqVec|-<br>0.674<br>0.819<br>0.674<br>0.725<br>0.389<br>0.651|22.253|
|Image<br>Based|FCGR|1 Layer CNN 0.863<br>0.831<br>0.863<br>0.844<br>**0.490**<br>0.677<br>3 Layer CNN 0.800<br>0.640<br>0.800<br>0.711<br>0.222<br>0.500<br>4 Layer CNN 0.831<br>0.735<br>0.831<br>0.779<br>0.329<br>0.586<br>VGG<br>0.803<br>0.684<br>0.803<br>0.720<br>0.243<br>0.509<br>RESNET<br>0.800<br>0.642<br>0.800<br>0.712<br>0.222<br>0.501<br>Efcient Net<br>0.089<br>0.008<br>0.089<br>0.014<br>0.041<br>0.500<br>Dense Net<br>0.116<br>0.013<br>0.116<br>0.024<br>0.052<br>0.500|5410.357<br>52147.851<br>56873.749<br>51234.241<br>49715.758<br>8731.614<br>11482.259|
||Spike2CGR|1 Layer CNN 0.783<br>0.613<br>0.783<br>0.687<br>0.219<br>0.500<br>3 Layer CNN 0.783<br>0.612<br>0.783<br>0.687<br>0.219<br>0.500<br>4 Layer CNN 0.783<br>0.612<br>0.783<br>0.687<br>0.219<br>0.500<br>VGG<br>0.765<br>0.650<br>0.765<br>0.650<br>0.200<br>0.500<br>RESNET<br>0.770<br>0.559<br>0.770<br>0.654<br>0.198<br>0.500<br>Efcient Net<br>0.085<br>0.005<br>0.085<br>0.009<br>0.008<br>0.500<br>Dense Net<br>0.116<br>0.011<br>0.116<br>0.022<br>0.050<br>0.500|6547.979<br>55419.449<br>56482.458<br>49851.852<br>50179.716<br>9812.984<br>10248.154|
||RandomCGR|1 Layer CNN 0.792<br>0.638<br>0.792<br>0.707<br>0.221<br>0.497<br>3 Layer CNN 0.800<br>0.640<br>0.800<br>0.711<br>0.222<br>0.500<br>4 Layer CNN 0.800<br>0.640<br>0.800<br>0.711<br>0.222<br>0.500<br>VGG<br>0.800<br>0.640<br>0.800<br>0.711<br>0.222<br>0.500<br>RESNET<br>0.800<br>0.640<br>0.800<br>0.711<br>0.222<br>0.500<br>Efcient Net<br>0.028<br>0.002<br>0.028<br>0.004<br>0.027<br>0.500<br>Dense Net<br>0.095<br>0.011<br>0.095<br>0.010<br>0.095<br>0.500|4982.864<br>53214.341<br>64128.387<br>53214.524<br>55654.851<br>9547.759<br>10247.751|
||Ours|1 Layer CNN 0.858<br>0.845<br>0.858<br>0.847<br>0.446<br>0.691<br>3 Layer CNN 0.826<br>0.820<br>0.826<br>0.815<br>0.425<br>0.691<br>4 Layer CNN 0.858<br>**0.856** 0.858<br>**0.850**<br>0.464<br>**0.709**<br>VGG<br>0.842<br>0.827<br>0.842<br>0.828<br>0.450<br>0.697<br>RESNET<br>**0.868** 0.833<br>**0.868** 0.840<br>0.444<br>0.673<br>Efcient Net<br>0.800<br>0.769<br>0.800<br>0.771<br>0.353<br>0.697<br>Dense Net<br>0.511<br>0.561<br>0.511<br>0.533<br>0.180<br>0.430|5254.710<br>45980.530<br>46104.010<br>63290.280<br>49751.610<br>9847.850<br>10393.380|



Table 2: Classification results for **Breast Cancer dataset** . 

The results for the Lung Cancer dataset are in Table 3. Here we also observe similar trends, with our method achieving an accuracy of 94 _._ 5%, outperforming all baselines. Notably, the precision and recall values for our method are on the higher end, indicating a balanced performance in correctly identifying both positive and negative cases. The F1-macro score is particularly noteworthy, as it reflects the model’s ability to generalize well to all classes. 

The superiority of our method can be attributed to several factors. Firstly, the utilization of deep learning models, specifically customized CNN architectures, allows for the extraction of intricate features from molecular sequences. The hierarchical representation learning in CNNs captures both local and global patterns, enhancing the model’s discriminatory power. Additionally, the incorporation of pre-trained vision models such as ResNet and VGG19 further boosts the model’s performance by leveraging learned features from large-scale image datasets. Furthermore, our method benefits from the sequence-to-image transformation, which enables the utilization of advanced vision-based techniques for classification. By converting sequences into visual representations, the model 

Title Suppressed Due to Excessive Length 

11 

|Method|Algorithm|DL<br>Model<br>Acc. _↑_Prec. _↑_Recall _↑_F1 weigh.<br>_↑_<br>F1 Macro<br>_↑_<br>ROC-<br>AUC _↑_|Train.<br>run-<br>time (sec.) _↓_|
|---|---|---|---|
|Vector<br>Based|OHE<br>Spike2Vec<br>Minimizer<br>Spaced k-mer<br>PWM2Vec<br>WDGRL<br>Auto-Encode|-<br>0.804<br>0.907<br>0.804<br>0.835<br>0.537<br>0.781|0.117|
|||-<br>0.877<br>0.919<br>0.877<br>0.883<br>0.590<br>0.790|0.590|
|||-<br>0.858<br>0.835<br>0.858<br>0.840<br>0.455<br>0.681|0.837|
|||-<br>0.883<br>0.871<br>0.883<br>0.862<br>0.530<br>0.699|21.594|
|||-<br>0.452<br>0.842<br>0.452<br>0.511<br>0.335<br>0.614|0.931|
|||-<br>0.862<br>0.820<br>0.862<br>0.822<br>0.360<br>0.583|**0.050**|
|||r -<br>0.910<br>0.908<br>0.910<br>0.906<br>0.602<br>0.771|0.090|
|LLM|SeqVec|-<br>0.886<br>0.882<br>0.886<br>0.878<br>0.604<br>0.761|33.326|
|Image<br>Based|FCGR|1 Layer CNN 0.910<br>0.911<br>0.910<br>0.910<br>0.582<br>0.755<br>3 Layer CNN 0.930<br>0.925<br>0.930<br>0.929<br>0.681<br>0.810<br>4 Layer CNN 0.909<br>0.912<br>0.909<br>0.911<br>0.587<br>0.751<br>VGG<br>0.921<br>0.919<br>0.921<br>0.918<br>0.600<br>0.776<br>RESNET<br>0.915<br>0.918<br>0.915<br>0.914<br>0.598<br>0.777<br>Efcient Net<br>0.101<br>0.012<br>0.101<br>0.023<br>0.059<br>0.500<br>Dense Net<br>0.231<br>0.030<br>0.231<br>0.031<br>0.061<br>0.500|5023.028<br>41247.742<br>42215.749<br>59713.943<br>49853.749<br>9024.137<br>9851.749|
||Spike2CGR|1 Layer CNN 0.833<br>0.779<br>0.833<br>0.764<br>0.291<br>0.551<br>3 Layer CNN 0.831<br>0.780<br>0.831<br>0.749<br>0.587<br>0.548<br>4 Layer CNN 0.825<br>0.771<br>0.825<br>0.751<br>0.585<br>0.545<br>VGG<br>0.805<br>0.852<br>0.805<br>0.851<br>0.573<br>0.544<br>RESNET<br>0.837<br>0.799<br>0.837<br>0.843<br>0.555<br>0.541<br>Efcient Net<br>0.054<br>0.011<br>0.054<br>0.015<br>0.019<br>0.509<br>Dense Net<br>0.324<br>0.021<br>0.324<br>0.030<br>0.095<br>0.507|5987.149<br>58745.217<br>59412.743<br>50125.126<br>51249.354<br>8712.258<br>11423.017|
||RandomCGR|1 Layer CNN 0.854<br>0.798<br>0.854<br>0.814<br>0.314<br>0.588<br>3 Layer CNN 0.853<br>0.791<br>0.853<br>0.801<br>0.302<br>0.580<br>4 Layer CNN 0.852<br>0.784<br>0.852<br>0.795<br>0.310<br>0.567<br>VGG<br>0.892<br>0.714<br>0.892<br>0.769<br>0.297<br>0.524<br>RESNET<br>0.890<br>0.701<br>0.890<br>0.755<br>0.294<br>0.532<br>Efcient Net<br>0.035<br>0.003<br>0.035<br>0.006<br>0.032<br>0.500<br>Dense Net<br>0.099<br>0.015<br>0.099<br>0.014<br>0.098<br>0.500|5024.749<br>51249.149<br>67418.249<br>60214.143<br>51478.215<br>8745.149<br>11427.137|
||Ours|1 Layer CNN 0.923<br>0.924<br>0.923<br>0.923<br>0.603<br>0.788<br>3 Layer CNN **0.945 0.944 0.945 0.943**<br>**0.709**<br>**0.844**<br>4 Layer CNN 0.917<br>0.926<br>0.917<br>0.921<br>0.599<br>0.772<br>VGG<br>0.934<br>0.916<br>0.934<br>0.924<br>0.610<br>0.792<br>RESNET<br>0.928<br>0.917<br>0.928<br>0.921<br>0.614<br>0.787<br>Efcient Net<br>0.597<br>0.814<br>0.597<br>0.663<br>0.245<br>0.626<br>Dense Net<br>0.796<br>0.699<br>0.796<br>0.744<br>0.222<br>0.487|4410.240<br>43978.230<br>49696.040<br>60784.007<br>47187.103<br>9226.060<br>10192.830|



Table 3: Classification results for **Lungs Cancer dataset** . 

can exploit spatial relationships and structural characteristics that may not be apparent in the original sequence data. 

We performed McNemar’s test to assess the statistical significance of improvements: (a) Breast Cancer: _p <_ 0 _._ 005 vs. best baseline (FCGR), (b) Lung Cancer: _p <_ 0 _._ 004 vs. best baseline (FCGR). These results confirm that improvements are statistically significant rather than due to random variation. 

## **7 Conclusion** 

Our study presents a novel approach utilizing deep learning and sequence-toimage transformation for accurate cancer prediction using anti-cancer peptides. By leveraging vision models, we achieved superior performance compared to traditional baselines, showcasing the potential of deep learning in bioinformatics and healthcare analytics. Our findings underscore the importance of advanced computational techniques in improving predictive modeling for molecular data, with implications for drug discovery and precision medicine. In the future, we will apply the proposed method to other biological datasets, such as SMILES strings and nucleotide sequences. 

12 S. Ali et al. 

## **References** 

1. Ali, S., Patterson, M.: Spike2vec: An efficient and scalable embedding approach for covid-19 spike sequences. In: IEEE Big Data. pp. 1533–1540 (2021) 

2. Ali, S., Sahoo, B., Khan, M.A., Zelikovsky, A., Khan, I.U., Patterson, M.: Efficient approximate kernel based spike sequence classification. IEEE/ACM TCBB (2022) 

3. Ali, S., et al.: Pwm2vec: An efficient embedding approach for viral host specification from coronavirus spike sequences. MDPI Biology (2022) 

4. Carlsson, G.: Topology and data. Bulletin of the American Mathematical Society **46** (2), 255–308 (2009) 

5. Girotto, S., Pizzi, C., et al.: Metaprob: accurate metagenomic reads binning based on probabilistic sequence signatures. Bioinformatics **32** (17), i567–i575 (2016) 

6. Grisoni, et al.: ’de novo design of anticancer peptides by ensemble artificial neural networks’. ’Journal of Molecular Modeling’ **’25’** (’5’), ’112’ (’2019’) 

7. Hadfield, J., et al.: Nextstrain: real-time tracking of pathogen evolution. Bioinformatics **34** , 4121–4123 (2018) 

8. He, K., Zhang, X., Ren, S., Sun, J.: Deep residual learning for image recognition. In: IEEE conference on computer vision and pattern recognition. pp. 770–778 (2016) 

9. Heinzinger, M., et al.: Modeling aspects of the language of life through transferlearning protein sequences. BMC bioinformatics **20** (1), 1–17 (2019) 

10. Iandola, F., et al.: Densenet: Implementing efficient convnet descriptor pyramids. arXiv preprint arXiv:1404.1869 (2014) 

11. Jeffrey, H.J.: Chaos game representation of gene structure. Nucleic acids research **18** (8), 2163–2170 (1990) 

12. Kuzmin, K., et al.: Machine learning methods accurately predict host specificity of coronaviruses based on spike sequences alone. Biochemical and Biophysical Research Communications **533** (3), 553–558 (2020) 

13. Löchel, H.F., Eger, D., Sperlea, T., Heider, D.: Deep learning on chaos game representation for proteins. Bioinformatics **36** (1), 272–279 (2020) 

14. Murad, T., et al.: A new direction in membranolytic anticancer peptides classi.: Combining spaced k-mers with cgr. Procedia Computer Sci. **222** , 666–675 (2023) 

15. Murad, T., et al.: Spike2cgr: an efficient method for spike sequence classification using chaos game representation. Machine Learning pp. 1–26 (2023) 

16. Rognan, D.: Chemogenomic approaches to rational drug design. British journal of pharmacology **152** (1), 38–52 (2007) 

17. Shen, J., Qu, Y., Zhang, W., Yu, Y.: Wasserstein distance guided representation learning for domain adaptation. In: AAAI (2018) 

18. Shwartz-Ziv, R., Armon, A.: Tabular data: Deep learning is not all you need. Information Fusion **81** , 84–90 (2022) 

19. Simonyan, K., Zisserman, A.: Very deep convolutional networks for large-scale image recognition. In: International Conference on Learning Representations (2015) 

20. Singh, R., Sekhon, A., et al.: Gakco: a fast gapped k-mer string kernel using counting. In: Joint ECML and Knowledge Discovery in Databases. pp. 356–373 (2017) 

21. Tan, M., Le, Q.: Efficientnet: Rethinking model scaling for convolutional neural networks. In: ICML. pp. 6105–6114. PMLR (2019) 

22. Whisstock, J.C., Lesk, A.M.: Prediction of protein function from protein sequence and structure. Quarterly reviews of biophysics **36** (3), 307–340 (2003) 

23. Xie, J., Girshick, R., Farhadi, A.: Unsupervised deep embedding for clustering analysis. In: ICML. pp. 478–487 (2016) 

24. Zou, J., Huss, M., Abid, A., Mohammadi, P., Torkamani, A., Telenti, A.: A primer on deep learning in genomics. Nature genetics **51** (1), 12–18 (2019) 

