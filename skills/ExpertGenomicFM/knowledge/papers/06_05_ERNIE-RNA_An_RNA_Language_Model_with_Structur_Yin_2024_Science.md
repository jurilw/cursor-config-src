bioRxiv preprint doi: https://doi.org/10.1101/2024.03.17.585376; this version posted March 17, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

## **ERNIE-RNA:** An RNA Language Model with Structure- 

## enhanced Representations 

Weijie Yin[1,†] , Zhaoyu Zhang[1,†] , Liang He[2,†] , Rui Jiang[1] , Shuo Zhang[1] , Gan Liu[1,3] , Xuegong Zhang[1,][*] , Tao Qin[2,][*] , Zhen Xie[1,][*] 

1MOE Key Laboratory of Bioinformatics and Bioinformatics Division, Center for Synthetic and Systems Biology, Department of Automation, Beijing National Research Center for Information Science and Technology, Tsinghua University, Beijing 100084, China. 

2Microsoft Research AI4Science. 

3Syngentech Inc., Zhongguancun Life Science Park, Changping District, Beijing 102206, China. 

*Corresponding Author Email: zhangxg@tsinghua.edu.cn , taoqin@microsoft.com and zhenxie@tsinghua.edu.cn 

† Equal first authorship 

## **Abstract** 

With large amounts of unlabeled RNA sequences data produced by high-throughput sequencing technologies, pre-trained RNA language models have been developed to estimate semantic space of RNA molecules, which facilities the understanding of grammar of RNA language. However, existing RNA language models overlook the impact of structure when modeling the RNA semantic space, resulting in incomplete feature extraction and suboptimal performance across various downstream tasks. In this study, we developed a RNA pre-trained language model named ERNIE-RNA ( **E** nhanced **R** eprese **n** tations with base-pa **i** ring r **e** striction for **RNA** modeling) based on a modified BERT (Bidirectional Encoder Representations from Transformers) by incorporating base-pairing restriction with no MSA (Multiple Sequence Alignment) information. We found that the attention maps from ERNIE-RNA with no finetuning are able to capture RNA structure in the zero-shot experiment more precisely than conventional methods such as fine-tuned RNAfold and RNAstructure, suggesting that the ERNIE-RNA can provide comprehensive RNA structural representations. Furthermore, ERNIE-RNA achieved SOTA (state-of-theart) performance after fine-tuning for various downstream tasks, including RNA structural and functional predictions. In summary, our ERNIE-RNA model provides general features which can be widely and effectively applied in various subsequent research tasks. Our results indicate that introducing key knowledge-based prior information in the BERT framework may be a useful strategy to enhance the performance of other language models. 

1 

bioRxiv preprint doi: https://doi.org/10.1101/2024.03.17.585376; this version posted March 17, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

## **Introduction** 

Ribonucleic acids (RNAs) are versatile macromolecules that not only serve as carriers of genetic information, but also act as essential regulators and structural components influencing a wide range of life processes[1, 2] . RNA can be categorized into two main types: protein-coding RNA and non-coding RNA (ncRNA)[3, 4] . Protein-coding RNA primarily refers to message RNA[5] which mainly functions by encoding genetic information through codons. NcRNA doesn't encode proteins, instead, it regulates gene expression. NcRNA includes microRNA (miRNA), long non-coding RNA (lncRNA) and so on. Short miRNAs govern post-transcriptional gene regulation, while longer lncRNAs contribute to various cellular activities, from chromatin remodeling to epigenetic control. 

For RNAs, sequence determines structure and structure determines function[6, 7] . The RNA diverse functions depend on the ability of single-stranded RNA molecules to fold into diverse secondary and tertiary structures. Understanding the structure of RNA is crucial for enhancing our overall knowledge of cellular biology and developing RNA-based therapeutics. Experimental methods like nuclear magnetic resonance[8] , X-ray crystallography[9] , cryogenic electron microscopy[10] , icSHAPE (in vivo RNA secondary structure profiles)[11] have been developed to study the structure and function of RNA, which are expensive and time-consuming. Nowadays, approaches for RNA structure and function prediction can be divided into three categories, including thermodynamics-based[12-18] , alignment-based[19, 20] and deep learningbased methods[21-25] . However, Thermodynamics-based methods are limited by inaccurate thermodynamic parameters. Alignment-based methods perform poorly when dealing with RNA sequences lacking MSA information. Although deep learning-based models demonstrate enhanced prediction accuracy across various datasets, these models usually performed worse when confronted with previously unseen data, suggesting that there is a notable drawback concerning their generalizability. 

Nowadays, the advancements in high throughput sequencing technology[26] have produced a wealth of unlabeled data, which contain rich information about RNA structures and functions. Many BERTstyle[27] RNA language models trained on abundant RNA sequences have been reported, such as RNAFM[28] , RNABERT[29] , RNA-MSM[30] , CodonBERT[31] and UNI-RNA[32] . RNA-FM is a BERT-based RNA foundation model trained on 23 million unannotated RNA sequences, demonstrating applications in predicting both structural and functional properties. RNABERT is developed by incorporating the Structure Alignment Learning (SAL) task during pre-training for the tasks like RNA structural alignment and RNA family clustering. RNA-MSM, also known as a MSA transformer[33] for RNA, is developed based on evolutionary information for the tasks like base pair prediction and solvent accessibility. CodonBERT is a BERT-based language model trained on 10 million mRNA coding sequences, adopting a similar encoding approach as DNABERT[34] , and extended its application to predict various mRNA 

2 

bioRxiv preprint doi: https://doi.org/10.1101/2024.03.17.585376; this version posted March 17, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

properties. UNI-RNA is a BERT-based language model trained on 1 billion RNA sequences with the largest parameters to date. 

RNA structure is pivotal in elucidating its functional roles, but the existing pre-trained RNA language models fail to adequately incorporate structural information when parsing the RNA language space. BERT-based models, like RNA-FM trained with only one-dimensional sequences as input, may not be effective in extracting RNA structural and functional features. This could explain why the embedding extracted by RNA-FM is inferior to one-hot in certain tasks[30] . Furthermore, zero-shot RNA secondary structure prediction task also reveals that RNA-FM's attention map does not capture RNA structural features explicitly. The attention map of RNA-MSM can be used to capture RNA secondary structure features on a specific test set with the MSA information, but this method is time-consuming and the performance decreases when dealing with RNA sequences with limited homologous sequences. The performance of current RNA language models indicate that BERT-based models designed for text feature extraction are not inherently suitable for extracting RNA features. Thus, it is necessary to explore whether integrating biological information, such as RNA structural information, into the computational framework of the BERT-based model can increase the performance. 

The self-attention mechanism used in the transformer[35] -based models such as Alphafold2[36] and Unimol[37] plays a pivotal role in the feature extraction. Alphafold2 imposed an evolutionary and structural information-rich bias on the attention, which is well-suited to the iterative refinement of the protein structure. Uni-mol enhanced the molecular representation by replacing the attention map bias with the pair-wise interactions calculated from atom coordinates. Therefore, it is possible to utilize the key knowledge of RNA biology such as structural information to extract comprehensive representation of RNA features. 

In this study, we developed a pre-trained RNA language model called ERNIE-RNA based on the modified BERT architecture by introducing a base-pairing informed attention bias when calculating attention, which enhanced the characterization of the RNA structure and enabled more thorough and comprehensive RNA feature extraction. Without any fine-tuning, the ERNIE-RNA's attention maps were observed to successfully capture RNA structural features in a zero-shot manner, achieving an f1-score as high as 0.55. Through fine-tuning on diverse downstream tasks related to RNA structures and functions, ERNIE-RNA has achieved State-of-the-Art (SOTA) performance across all tested tasks, suggesting that ERNIE-RNA can be used to capture comprehensive RNA structural and functional information. 

## **Results** 

## **The architecture of ERNIE-RNA** 

To address the limitations of traditional RNA language models, we introduce a novel RNA pre- 

3 

bioRxiv preprint doi: https://doi.org/10.1101/2024.03.17.585376; this version posted March 17, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

trained language model, named ERNIE-RNA, which incorporates structural information based on the modified BERT model. The architecture of ERNIE-RNA contains 12 transformer blocks and each block contains 12 attention heads. Every token in the input sequences is mapped to a 768-dimensional vector, resulting in 86 million parameters. We utilized the one-dimensional RNA sequence to compute a pairwise position matrix to replace the bias of the first layer in ERNIE-RNA. From the second layer onward, the bias of each layer is determined by the attention map of the previous layer. Pair-wise position matrix calculation involves iterating through every pair of bases i and j (where i ≠ j) in the given sequence with a length L. If the base pair at positions i and j is AU, the corresponding elements (i, j) and (j, i) in the matrix are set to 2. If it is a CG pair, these elements are assigned to 3. For GU pairs, the matrix elements (i, j) and (j, i) are assigned to a hyperparameter α, which is initially equal to 0.8. Lastly, all elements along the main diagonal of the matrix are set to 0. We collected 34 million non-coding RNA dataset from the RNAcentral[38] database. After refining the vocabulary and removing redundant sequences, the final dataset consisted of 20.4 million RNA sequences. Subsequently, the ERNIE-RNA model was pre-trained on this dataset, which enabled the representation for RNA semantic information, including the L×L×156 attention map feature and the 12×768×L token embedding feature. 

## **ERNIE-RNA learns functional and structural information through pre-training** 

The ERNIE-RNA can extract various information simultaneously from the input sequences through multiple attention heads, which generate attention maps for illustrating the attention weight or importance assigned to different parts of input sequences by an attention mechanism. To investigate whether the attention map can provide valuable structural information, we conducted a zero-shot RNA secondary structure prediction experiment on the benchmark dataset bpRNA-1m[39] . We directly utilized the attention map from ERNIE-RNA as a probability map representing base-pairing in the RNA secondary structure. We employed the f1-score to evaluate the ability of each attention map to capture RNA secondary structures. Certain attention maps from ERNIE-RNA without fine-tuning were activated to effectively capture RNA secondary structure information with an f1-score of 0.55 (Figure 2a), which outperforms several methods fine-tuned on the bpRNA-1m training set, such as RNAfold[12] , RNAstructure[14] and E2Efold[40] (Table 1). Interestingly, we observed an increased capability of the attention map to capture RNA structural information as the attention map gets closer to the output layer, which may be due to the seamless transfer of attention information benefited from the ERNIE-RNA architecture. 

To investigate whether the presence of attention maps capturing RNA structural information is a coincidence, we further pre-trained four ERNIE-RNA models with 25 million parameters, initialized with different parameter values. In the similar zero-shot experiments, the capturing capability of RNA structural information was activated in different heads across different ERNIE-RNA models (Figure 2b). 

4 

bioRxiv preprint doi: https://doi.org/10.1101/2024.03.17.585376; this version posted March 17, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

By comparison, no activated attention map was observed when a similar RNA model was pre-trained with no pair-wise position bias (supplementary Figure 1a). Furthermore, we did not observe any activated attention map in the ERNIE-RNA with random parameter values and without pre-training (supplementary Figure 1b). In addition, we performed the similar zero-shot experiment on the RNA-FM attention maps and none of the RNA-FM attention maps demonstrated the capability of capturing RNA secondary structure information (supplementary Figure 2). 

Pseudoknot[41] is a non-canonical type of secondary structure that can form in certain RNA molecules, characterized by base pairings between the loop region of a stem-loop structure and nucleotides outside that stem-loop. This knotted configuration makes pseudoknots challenging to accurately predict and analyze. Some traditional algorithms based on thermodynamics and dynamic programming, such as Mfold[42] , often omit pseudoknot prediction due to time complexity constraints[43] . We used ERNIE-RNA to extract attention maps from two RNA sequences containing pseudoknot motifs. As shown in Figure 2e, both attention maps successfully captured the sequences' pseudoknot structural features, further demonstrating ERNIE-RNA’s capacity to learn RNA structural information after pre-training. 

Token embedding extracted by ERNIE-RNA captures the semantic meaning of the individual token in the input RNA sequences and plays a crucial role in model’s ability to understand RNA language. We conducted a dimensionality reduction and clustering experiment on a small RNA dataset[44] . The dataset comprises 244 RNA families from RFAM[45] , including various RNA types such as tRNA, small nucleolar RNA and microRNA. To ensure the reliability of experiments, we performed ten rounds of repeated experiments. In each round, we randomly selected 10 RNA categories with lengths under 200 nucleotides and randomly sampled up to 1,000 sequences from each category. We extracted the CLS token embeddings of the RNA sequences by using RNA-FM and ERNIE-RNA with or without pair-wise position bias, and extracted attention maps only from ERNIE-RNA. We then employed t-SNE[46] to reduce the feature dimensions to 2D and visualized the results. We found both CLS token embeddings and attention maps from ERNIE-RNA achieved superior performance compared to CLS token embeddings from RNA-FM, one-hot encoding features and ERNIE-RNA without pair-wise position bias, measured by using the Fowlkes-Mallows and Rand index (Figure 2c, 2d). 

## **ERNIE-RNA improves the performance of downstream tasks by fine-tuning on labeled data (Figure 3)** 

## **RNA secondary structure prediction** 

We downloaded the benchmark dataset bpRNA-1m for RNA secondary structure prediction, which contains 13,419 RNA sequences with experimentally validated RNA structures. We randomly split the dataset into 10,814 training (TR0), 1,300 validation (VL0), and 1,305 testing (TS0) sets. 

5 

bioRxiv preprint doi: https://doi.org/10.1101/2024.03.17.585376; this version posted March 17, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

As shown in Table 1 and Figure 4a and 4c, ERNIE-RNA outperforms all other tested methods for RNA secondary structure prediction on the bpRNA-1m test set. Compared to UFold[22] that is considered as the current state-of-the-art end-to-end method for RNA secondary structure prediction, ERNIE-RNA improves the average binary f1 score by 14.4% to 0.748. Despite ERNIE-RNA having less than one-fifth of the model size and pretrained with less than one-fiftieth of the data size compared to UNI-RNA[32] , ERNIE-RNA outperforms UNI-RNA, the currently largest pre-trained RNA language model, further boosting the average macro-average f1 score by 6.3% to 0.873. We further compared ERNIR-RNA's prediction performance to RNA-FM at the single sample level. Each point represents one test sequence, as shown in Figure 4b. Clearly, The fined-tuned ERNIE-RNA provides better RNA secondary structure prediction results than RNA-FM in the majority of the samples. Among 1305 tested RNA sequences, binary f1-scores of 884 predicted by fine-tuned ERNIE-RNA are higher than that predicted by RNA-FM. 

## **RNA contact map prediction** 

RNA contact map prediction task refers to predicting the spatial distances between nucleotides within RNA molecules based on their one-dimensional sequence. A RNA contact map employs a twodimensional matrix wherein each cell indicates whether the distance between nucleotides at corresponding positions in the RNA molecule's three-dimensional structure is below a predefined threshold (typically 8Å). Nucleotides falling within this threshold are in closer spatial proximity. We downloaded the benchmark datasets from RNAcontact[47] that contains 301 sequences with >5 contacts, and we divided the dataset into 221 training (TR221) and 80 testing (TS80) sets. 

We designed various models based on the ResNet downstream architecture but with different combinations of features, including one-hot, MSA (named Cov), RNA secondary structure predicted by PETfold[20] (named SS), attention maps extracted from ERNIE-RNA and token embedding extracted from ERNIE-RNA and RNA-FM. Notably, the ResNet using attention maps from ERNIE-RNA as input outperformed all other tested models except for RNAcontact (ensemble), demonstrating 43% higher TopL/1 precision compared to Cov+SS and 100% improvement over one-hot encodings (Figure 5a and Table 2). Although the RNAcontact (ensemble) showed a better performance, the ensemble output of 100 models used in RNAcontact (ensemble) may cause over-fitted results. These results indicated that the superior performance of ERNIE-RNA may be due to RNA structural features effectively encoded by the pre-training with the pair-wise position bias. 

## **5’UTR sequence MRL prediction** 

The 5'UTR (untranslated region) sequences MRL prediction task refers to predicting the mean ribosomal loading onto the 5'UTR sequences, which is often used to evaluate the translation efficiency 

6 

bioRxiv preprint doi: https://doi.org/10.1101/2024.03.17.585376; this version posted March 17, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

of the corresponding RNA sequences. We downloaded the benchmark dataset from Optimus 5-prime[48] , which comprises 83,919 artificially synthesized random 5'UTRs and 7600 real human 5'UTRs along with corresponding mean ribosomal loading (MRL) values. 

We selected 7,600 synthesized random 5'UTRs as the random test set with the remaining 76,319 synthesized random 5'UTRs sequences as the training set. The 7600 human 5'UTRs was used as the human test set to assess the model's ability to generalize beyond synthetic 5'UTR sequences. We found that the performance of all tested models was worse on the human test set compared to the random test set. This may be due to distribution differences between the two datasets. As shown in Table 3 and Figure 5b, ERNIE-RNA-conv achieved the best performance on the random test set (R[2] =0.92) and the human test set (R²=0.86), which used all ERNIE-RNA’s token embeddings except for CLS and EOS token as input and convolutional residual neural network as the downstream architecture. Although ERNIE-RNAmlp utilized only two simple mlp layers as its downstream architecture, fine-tuning performance is close to the SOTA (R[2] =0.91 on the random test set and R²=0.84 on the human test set). Despite having the smallest model size and least pre-training data, ERNIE-RNA demonstrated the best generalizability for 5'UTR sequences MRL prediction task among all tested language models. 

## **RNA-protein binding prediction** 

RNA-protein binding is a common biological phenomenon within cells and plays a very important role in various cellular activities, including cell-signaling and translation. We conducted experiments on the benchmark dataset from PrismNet[49] , which included icSHAPE data. We divided the dataset into several sub-datasets according to different corresponding RBPs (RNA-binding proteins) and different cell environment. We finally chose 17 RBPs in HeLa cell environment. We designed two models incorporating different feature representations extracted by ERNIE-RNA. All the models except for ERNIE-RNA (MLP) used the PrismNet as the same downstream network, only with different input features, including the CLS token embedding and the token embeddings without the CLS token. 

As shown in Table 4 and Figure 5c, the model using icSHAPE and one-hot encoding features as input has a higher mean AUPRCs than that only with one-hot encoding features, which may be due to the RNA secondary structure information provided by icSHAPE. Notably, the ERNIE-RNA (MLP) which only use CLS token embedding as input performed better than all previous methods. Furthermore, the model replacing icSHAPE with token embeddings extracted by ERNIE-RNA is the best among all tested models, suggesting that ERNIE-RNA can learn sufficient information about structures and functions from raw RNA sequences, which benefits the downstream functional prediction task. 

7 

bioRxiv preprint doi: https://doi.org/10.1101/2024.03.17.585376; this version posted March 17, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

## **Discussions** 

To effectively utilize the vast amount of unlabeled RNA sequences and extract RNA features with more comprehensive semantic information, we trained an RNA language model named ERNIE-RNA using 20.4 million non-coding RNAs from RNAcentral. Our results demonstrate that ERNIE-RNA's attention maps inherently capture RNA structural features by pre-training alone. Upon fine-tuning, ERNIE-RNA achieves SOTA performance in downstream tasks like RNA secondary structure, RNA contact map, UTR-MRL and RNA-protein binding prediction. While ERNIE-RNA has offered some level of interpretability about RNA language models, deeper insights remain to be explored through further investigation. Furthermore, it is possible that when the ERNIE-RNA is pre-trained with limited RNA sequence data, simply increasing the number of model parameters may not lead to significant performance gains. Therefore, it is necessary to gather larger RNA sequence datasets to further investigate ERNIE-RNA's potential with increased model size, which may result in emergent abilities of RNA language models. In summary, our results indicate that ERNIE-RNA may play a pivotal role in uncovering the fundamental principles governing the RNA biology, and the enhanced self-attention mechanism inspired by biological principles may also be used in pre-trained language models for proteins, DNA, and other biological molecules. 

8 

bioRxiv preprint doi: https://doi.org/10.1101/2024.03.17.585376; this version posted March 17, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

## **Methods** 

## **Training Dataset** 

We collected 34 million raw non-coding RNA (ncRNA) dataset from RNAcentral database, which is the largest dataset of ncRNA to date. We substituted T with U within the sequences and used 11 different symbols, namely 'N,' 'Y,' 'R,' 'S,' 'K,' 'W,' 'M,' 'D,' 'H,' 'V,' and 'B,' to represent distinct degenerate bases, as illustrated in Table 5. After refining the vocabulary, CD-HIT-EST[50] was used to remove redundant sequences above 100% similarity, resulting in 25 million non-redundant sequences. We further filtered sequences longer than 1024 and obtained a large-scale pre-training dataset consisting of 20.4 million ncRNA sequences finally. Figure 6 shows the length distribution and type distribution of this dataset. 

**Table5: Base combinations of different symbols** 

|**Symbols**|**Combinations**|
|---|---|
|R<br>Y<br>M<br>K<br>S<br>W<br>H<br>B<br>V<br>D<br>N|A/G<br>C/T<br>A/C<br>G/T<br>G/C<br>A/T<br>A/T/C<br>G/T/C<br>G/A/C<br>G/A/T<br>A/G/C/T|



9 

bioRxiv preprint doi: https://doi.org/10.1101/2024.03.17.585376; this version posted March 17, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

**==> picture [253 x 161] intentionally omitted <==**

**==> picture [359 x 183] intentionally omitted <==**

**Figure 6: Length distribution and type distribution of 20.4M pre-training dataset.** 

## **Model architecture** 

In this work, we introduced a RNA pre-trained language model, named ERNIE-RNA, which enhances structural information based on the modified BERT. ERNIE-RNA consists of 12 transformer blocks and each block contains 12 attention heads. Every token in the sequence is mapped to a 768dimensional vector, resulting in 86 million parameters. Specifically, we utilized the one-dimensional RNA sequence to compute a pair-wise position matrix to replace the bias of the first layer in the ERNIERNA. From the second layer onward, the bias of each layer is determined by the attention map of the previous layer. This integration introduces RNA structural information into the attention map calculation at each layer, allowing for the extraction of more comprehensive semantic features. The improved selfattention formula is as follows: 

**==> picture [269 x 11] intentionally omitted <==**

**==> picture [361 x 54] intentionally omitted <==**

10 

bioRxiv preprint doi: https://doi.org/10.1101/2024.03.17.585376; this version posted March 17, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

**==> picture [280 x 26] intentionally omitted <==**

**==> picture [358 x 21] intentionally omitted <==**

For a RNA sequence with length L, ERNIE-RNA takes raw sequential tokens as input, resulting in an L×768×12 embedding matrix and an L×L×156 attention maps, where 156 equals 12×13, 12 represents the num of attention heads and 13 represents the num of transformer blocks plus 1 (manually calculated pair-wise position matrix). 

## **Training details** 

For pre-training, we followed a self-supervised training manner in RNA-FM. Around 15% of nucleotide tokens are randomly replaced with a special token. (If the i-th token is chosen, we replace the i-th token with (1) the [MASK] token 80% of the time (2) a random token 10% of the time (3) the unchanged i-th token 10% of the time). We train ERNIE-RNA with masked language modeling (MLM), which predict the masked token with cross-entropy loss. 

We use fairseq[51] to train ERNIE-RNA for about 20 days on 24 32G-V100. During the pre-training process, we adopted the following hyperparameter configuration: the base learning rate was set to 0.0001, the warmup step was set to 20000 steps, and the weight-decay was set to 0.01. In order to speed up the training of the network while reducing the memory usage, we constrain the maximum length of the input sequence to 1024. 

## **Downstream dataset** 

## **RNA secondary structure dataset** 

The benchmark dataset bpRNA-1m is built according to Ufold and RNA-FM. This dataset was preprocessed by removing sequences with >80% identity and restricting maximum lengths under 500 nucleotides. The resulting dataset contains 13,419 sequences, randomly split into 10,814 training (TR0), 1,300 validation (VL0), and 1,305 testing (TS0) sets. Our data splitting ensures consistency with previous work to allow fair comparison. Different from UNI-RNA which use RNAstralign and TR0 as training dataset, we only use TR0 to train ERNIE-RNA and test on TS0. 

## **RNA 3D closeness dataset** 

We utilized the benchmark datasets from Leontis and Zirbel. The original 1,786 sequences were downloaded from PDB and those lengths outside the range of 32 to 1000 were first excluded, leaving 511 sequences remained. CD-HIT-EST and BLASTclust[52] were used to remove redundant sequences above 30% similarity, resulting in 336 non-redundant sequences. The distance between any two bases 

11 

bioRxiv preprint doi: https://doi.org/10.1101/2024.03.17.585376; this version posted March 17, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

was defined as the minimum atom-pair distance. Bases’ distance within 8Å were labeled positive contacts. Finally, sequences with <5 contacts were removed, leaving 301 sequences divided into 221 training (TR221) and 80 testing (TS80) sets. In order to select the model checkpoint more fairly, we further randomly divided TR221 into two parts according to the ratio of 8:2, recorded as TR168 and VL43. 

## **RNA 5’UTR mean ribosome loading dataset** 

Our experiments relied on a benchmark dataset obtained from Optimus 5-prime, including 83,919 artificially synthesized random 5'UTRs with their corresponding mean ribosomal loading (MRL) values. These sequences ranged from 25 to 100 nucleotides in length. To ensure the accuracy of our model testing across various 5'UTR lengths, we meticulously selected the top 100 5'UTRs of each length, prioritizing those with the deepest sequencing and highest read counts to enhance confidence in sequencing outcomes. This yielded a total of 7,600 sequences for the test set, while the remaining 76,319 sequences constituted the training set. Additionally, we enriched our analysis by incorporating an extra dataset comprising 7,600 real human 5'UTRs with the similar length distribution. 

## **RNA protein binding dataset** 

We conduct experiments on benchmark dataset from PrismNet, which includes icSHAPE data. We divided them into several sub-datasets according to different corresponding RBPs and different cell environment. We finally chose 17 RBPs in HeLa cell environment as RNA-FM did to make a fair comparison. The number of RNA sequences of each RBP ranges from 1827 to 15002. We partitioned 20% of the data into a test set following an 8:2 ratio. Subsequently, the remaining 80% of the data was divided into a training set and a validation set at a ratio of 9:1. The length of all sequences from different RBPs is 101 nucleotides. 

## **Downstream tasks** 

## **RNA secondary structure & 3D closeness prediction** 

As both RNA secondary structure and the 3D contact map can be effectively represented by twodimensional matrices, we used same downstream networks architecture in RNA secondary structure & 3D closeness prediction tasks. We designed the models based on ERNIE-RNA which is followed by several CNN layers. ERNIE-RNA uses pre-trained model parameters and the parameters of downstream CNN layers are initialized randomly. The models took token embedding and attention maps extracted by ERNIE-RNA as input. In the fine-tuning stage, we set the base learning rate to 1e-5 and batch size was set to 1; We use the cross-entropy loss function to update the model parameters. According to statistics based on bpRNA-1m, we set the weight ratio of loss function to 300:1; We also used an early stopping 

12 

bioRxiv preprint doi: https://doi.org/10.1101/2024.03.17.585376; this version posted March 17, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

mechanism during the training process, when the performance of validation set does not improve for 20 consecutive epochs, model training will be terminated early. For RNA secondary structure prediction task, we used the same postprocess as E2Efold. 

The Long-Range Top-L precision is a metric used to evaluate the accuracy of long-range contact prediction in the RNA contact map prediction task. The "Long-Range" aspect focuses on evaluating the effectiveness of base contact prediction for nucleotides with a distance greater than 24 (|i-j|≥24) in the contact map. So the predicted contact map's elements with a difference in their x and y coordinates (|i-j|) less than or equal to 24 are set to 0. For example, the computation process for L/10 precision involves sorting all the values in the contact map from highest to lowest and selecting the top L/10 values as the predicted positive samples. The precision is then calculated based on the proportion of true positive samples among these selected samples. The Long-Range Top Precision is further divided into four categories: L/10, L/5, L/2, and L/1, all ranging between 0 and 1, with a higher value indicating better model performance. 

## **RNA 5’UTR mean ribosome loading prediction** 

Prior to model construction and training, we firstly standardized the Mean Ribosomal Loading (MRL) values to be predicted, which may improve the convergence and overall performance of the model during fine-tuning. Two distinct models were constructed: ERNIE-RNA-token-conv and ERNIE-RNAtoken-mlp. The former used Token Embedding except for CLS and EOS token from ERNIE-RNA, and employed a convolutional residual neural network as its downstream architecture. Conversely, ERNIERNA-token-mlp utilized the CLS Token Embedding provided by ERNIE-RNA to mitigate the impact of sequences of varying lengths. It employed a simple two-layer fully connected network to further extract features. During the fine-tuning phase, we initialized the base learning rate to 1e-5 and employed the Mean Squared Error (MSE) loss function to iteratively update model parameters. The number of tolerable epochs is 10. Considering that the design of ERNIE-RNA-token-conv is related to the input length, and the longest sequence length in the training set is 100, we applied padding to standardize the sequence length across the entire dataset to 100 for model input. 

## **RNA protein binding prediction** 

We designed two models: ERNIE-RNA-PRSIMNET and ERNIE-RNA-MLP. ERNIE-RNAPRSIMNET adopted the main architecture of PrismNet, but replaced the icSHAPE input with token embedding except for CLS and EOS token from ERNIE-RNA. ERNIE-RNA-MLP only took the CLS token embedding provided by ERNIE-RNA as input and further extracted features through a straightforward two-layer fully connected network. During the fine-tuning phase, we initialized the base 

13 

bioRxiv preprint doi: https://doi.org/10.1101/2024.03.17.585376; this version posted March 17, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

learning rate to 1e-5 and employed the cross-entropy loss function to update model parameters. Additionally, we set 10 as tolerable epochs. 

## **Code availability** 

The scripts are available at https://github.com/Bruce-ywj/ERNIE-RNA 

## **Acknowledgements** 

We thank members of Xie lab for helpful discussions. This research is supported by the National Key Research and Development Program of China (2021YFC2302401 to G.L.; 2019YFA0906103 to Z.X.), National Natural Science Foundation of China (No. 32341014 [Z.X.]), Beijing Natural Science Foundation (No. Z230015 [Z.X.]). 

## **Author Contributions** 

Z.X. and W.Y. conceived of the ideas implemented in this project. W.Y. and L.H. designed the ERNIERNA models. W.Y. performed the pre-trained and downstream experiments, S.Z. assisted with experiments. Z.Z., X.Z., T.Q. and L.H. analyzed the results, R.J. and G.L. assisted with analysis. Z.X. supervised the project. Z.X. and W.Y. wrote the paper. 

## **Competing Interests** 

One patent based on the study was submitted by Z.X. and W.Y., which is entitled as “A Pre-training Approach for RNA Sequences and Its Applications” (application number, no 202410262527.5). The remaining authors declare no competing interests. 

14 

bioRxiv preprint doi: https://doi.org/10.1101/2024.03.17.585376; this version posted March 17, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

## **References** 

1. Caprara, M.G. & Nilsen, T.W. RNA: versatility in form and function. _Nature structural biology_ **7** , 831-833 (2000). 

2. Sharp, P.A. The centrality of RNA. _Cell_ **136** , 577-580 (2009). 

3. Fu, X.-D. Non-coding RNA: a new frontier in regulatory biology. _National science review_ **1** 190-204 (2014). 

4. Mattick, J.S. & Makunin, I.V. Non-coding RNA. _Human molecular genetics_ **15** , R17-R29 (2006). 

5. Cobb, M. Who discovered messenger RNA? _Current Biology_ **25** , R526-R532 (2015). 

6. Mortimer, S.A., Kidwell, M.A. & Doudna, J.A. Insights into RNA structure and function from genome-wide studies. _Nature Reviews Genetics_ **15** , 469-479 (2014). 

7. Ganser, L.R., Kelly, M.L., Herschlag, D. & Al-Hashimi, H.M. The roles of structural dynamics in the cellular functions of RNAs. _Nature reviews Molecular cell biology_ **20** , 474-489 (2019). 

8. Fürtig, B., Richter, C., Wöhnert, J. & Schwalbe, H. NMR spectroscopy of RNA. _ChemBioChem_ **4** , 936-962 (2003). 

9. Cheong, H.-K., Hwang, E., Lee, C., Choi, B.-S. & Cheong, C. Rapid preparation of RNA samples for NMR spectroscopy and X-ray crystallography. _Nucleic acids research_ **32** , e84-e84 (2004). 

10. Fica, S.M. & Nagai, K. Cryo-electron microscopy snapshots of the spliceosome: structural insights into a dynamic ribonucleoprotein machine. _Nature structural & molecular biology_ **24** 791-799 (2017). 

11. Spitale, R.C. et al. Structural imprints in vivo decode RNA regulatory mechanisms. _Nature_ **519** 486-490 (2015). 

12. Lorenz, R. et al. ViennaRNA Package 2.0. _Algorithms for molecular biology_ **6** , 1-14 (2011). 

13. Mathews, D.H. & Turner, D.H. Prediction of RNA secondary structure by free energy minimization. _Current opinion in structural biology_ **16** , 270-278 (2006). 

14. Reuter, J.S. & Mathews, D.H. RNAstructure: software for RNA secondary structure prediction and analysis. _BMC bioinformatics_ **11** , 1-9 (2010). 

15. Do, C.B., Woods, D.A. & Batzoglou, S. CONTRAfold: RNA secondary structure prediction without physics-based models. _Bioinformatics_ **22** , e90-e98 (2006). 

16. Huang, L. et al. LinearFold: linear-time approximate RNA folding by 5'-to-3'dynamic programming and beam search. _Bioinformatics_ **35** , i295-i304 (2019). 

17. Hafner, M. et al. CLIP and complementary methods. _Nature Reviews Methods Primers_ **1** , 1-23 (2021). 

18. Van Nostrand, E.L. et al. Robust transcriptome-wide discovery of RNA-binding protein binding sites with enhanced CLIP (eCLIP). _Nature methods_ **13** , 508-514 (2016). 

19. Tan, Z., Fu, Y., Sharma, G. & Mathews, D.H. TurboFold II: RNA structural alignment and secondary structure prediction informed by multiple homologs. _Nucleic acids research_ **45** 11570-11581 (2017). 

20. Seemann, S.E., Gorodkin, J. & Backofen, R. Unifying evolutionary and thermodynamic information for RNA folding of multiple alignments. _Nucleic Acids Research_ **36** , 6355-6362 (2008). 

15 

bioRxiv preprint doi: https://doi.org/10.1101/2024.03.17.585376; this version posted March 17, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

|21.|Singh, J., Hanson, J., Paliwal, K. & Zhou, Y. RNA secondary structure prediction using an|
|---|---|
||ensemble of two-dimensional deep neural networks and transfer learning._Nature_|
||_communications_ **10**, 5407 (2019).|
|22.|Fu, L. et al. UFold: fast and accurate RNA secondary structure prediction with deep learning.|
||_Nucleic acids research_ **50**, e14-e14 (2022).|
|23.|Sato, K., Akiyama, M. & Sakakibara, Y. RNA secondary structure prediction using deep|
||learning with thermodynamic integration._Nature communications_ **12**, 941 (2021).|
|24.|Pan, X., Rijnbeek, P., Yan, J. & Shen, H.-B. Prediction of RNA-protein sequence and structure|
||binding preferences using deep convolutional and recurrent neural networks._BMC genomics_ **19**,|
||1-11 (2018).|
|25.|Pan, X. & Shen, H.-B. Predicting RNA–protein binding sites and motifs through combining|
||local and global deep convolutional neural networks._Bioinformatics_ **34**, 3427-3436 (2018).|
|26.|Reuter, J.A., Spacek, D.V. & Snyder, M.P. High-throughput sequencing technologies._Molecular_|
||_cell_ **58**, 586-597 (2015).|
|27.|Devlin, J., Chang, M.-W., Lee, K., Toutanova, K. & Assoc Computat, L. in Conference of the|
||North-American-Chapter of the Association-for-Computational-Linguistics - Human Language|
||Technologies (NAACL-HLT) 4171-4186 (Minneapolis, MN; 2019).|
|28.|Chen, J. et al. Interpretable RNA foundation model from unannotated data for highly accurate|
||RNA structure and function predictions._bioRxiv_, 2022.2008. 2006.503062 (2022).|
|29.|Akiyama, M. & Sakakibara, Y. Informative RNA base embedding for RNA structural alignment|
||and clustering by deep representation learning._NAR genomics and bioinformatics_ **4**, lqac012|
||(2022).|
|30.|Zhang, Y. et al. Multiple sequence alignment-based RNA language model and its application to|
||structural inference._Nucleic Acids Research_ **52**, e3-e3 (2024).|
|31.|Li, S. et al. CodonBERT: Large Language Models for mRNA design and optimization._bioRxiv_,|
||2023.2009. 2009.556981 (2023).|
|32.|Wang, X. et al. UNI-RNA: universal pre-trained models revolutionize RNA research._bioRxiv_,|
||2023.2007. 2011.548588 (2023).|
|33.|Rao, R.M. et al. in International Conference on Machine Learning 8844-8856 (PMLR, 2021).|
|34.|Ji, Y., Zhou, Z., Liu, H. & Davuluri, R.V. DNABERT: pre-trained Bidirectional Encoder|
||Representations from Transformers model for DNA-language in genome._Bioinformatics_ **37**,|
||2112-2120 (2021).|
|35.|Vaswani, A. et al. Attention is all you need._Advances in neural information processing systems_|
||**30**(2017).|
|36.|Jumper, J. et al. Highly accurate protein structure prediction with AlphaFold._Nature_ **596**, 583-|
||589 (2021).|
|37.|Zhou, G. et al. Uni-mol: A universal 3d molecular representation learning framework.  (2023).|
|38.|RNAcentral 2021: secondary structure integration, improved sequence search and new member|
||databases._Nucleic acids research_ **49**, D212-D220 (2021).|
|39.|Danaee, P. et al. bpRNA: large-scale automated annotation and analysis of RNA secondary|
||structure._Nucleic acids research_ **46**, 5381-5394 (2018).|
|40.|Chen, X., Li, Y., Umarov, R., Gao, X. & Song, L. RNA secondary structure prediction by|
||learning unrolled algorithms._arXiv preprint arXiv:2002.05810_(2020).|
|41.|Staple, D.W. & Butcher, S.E. Pseudoknots: RNA structures with diverse functions._PLoS_|
||16|



bioRxiv preprint doi: https://doi.org/10.1101/2024.03.17.585376; this version posted March 17, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

_biology_ **3** , e213 (2005). 

42. Zuker, M. Mfold web server for nucleic acid folding and hybridization prediction. _Nucleic acids research_ **31** , 3406-3415 (2003). 

43. Cao, S. & Chen, S.-J. Predicting RNA pseudoknot folding thermodynamics. _Nucleic acids research_ **34** , 2634-2652 (2006). 

44. Weinreb, C. et al. 3D RNA and functional interactions from evolutionary couplings. _Cell_ **165** 963-975 (2016). 

45. Kalvari, I. et al. Rfam 14: expanded coverage of metagenomic, viral and microRNA families. _Nucleic Acids Research_ **49** , D192-D200 (2021). 

46. Van der Maaten, L. & Hinton, G. Visualizing data using t-SNE. _Journal of machine learning research_ **9** (2008). 

47. Sun, S., Wang, W., Peng, Z. & Yang, J. RNA inter-nucleotide 3D closeness prediction by deep residual neural networks. _Bioinformatics_ **37** , 1093-1098 (2021). 

48. Sample, P.J. et al. Human 5′ UTR design and variant effect prediction from a massively parallel translation assay. _Nature biotechnology_ **37** , 803-809 (2019). 

49. Xu, Y. et al. PrismNet: predicting protein–RNA interaction using in vivo RNA structural information. _Nucleic Acids Research_ , gkad353 (2023). 

50. Li, W. & Godzik, A. Cd-hit: a fast program for clustering and comparing large sets of protein or nucleotide sequences. _Bioinformatics_ **22** , 1658-1659 (2006). 

51. Ott, M. et al. fairseq: A fast, extensible toolkit for sequence modeling. _arXiv preprint arXiv:1904.01038_ (2019). 

52. Altschul, S.F. et al. Gapped BLAST and PSI-BLAST: a new generation of protein database search programs. _Nucleic acids research_ **25** , 3389-3402 (1997). 

17 

bioRxiv preprint doi: https://doi.org/10.1101/2024.03.17.585376; this version posted March 17, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

## **Figure legends** 

**Figure 1: Overview of the ERNIE-RNA model architecture and application.** ERNIE-RNA incorporates RNA structural information into the self-attention mechanism. **a** . In the pre-training stage, ERNIE-RNA consisting of 12 transformer layers was pre-trained with 20.4 million non-coding RNA sequences from RNAcentral via self-supervised learning. **b** . In the fine-tuning stage, ERNIE-RNA provides attention maps and token embeddings encoding rich structural and semantic RNA features, achieving state-of-the-art performance on diverse downstream tasks spanning structure prediction and functional annotation. 

**Figure 2: Zero-shot RNA secondary structure prediction experiment on bpRNA-1m test set and dimensionality reduction clustering experiment on small RNA dataset. a.** Average binary f1 scores of 156 attention maps extracted from ERNIE-RNA (86M parameters; 12 attention heads; 12 transformer layers) on the bpRNA-1m test set. **b.** Average binary f1 scores of 72 attention maps from four 25M ERNIE-RNA with different initialization parameters (8 attention heads; 8 transformer layers) on the bpRNA-1m test set. **c.** Visualization of dimensionality reduction clustering results across features from 10 distinct small RNA categories. The best feature is attention map from ERNIE-RNA. **d.** FowlkesMallows and Rand Index are used to quantitatively measure the disparities between cluster predictions and the true categories. **e.** The attention map extracted by ERNIE-RNA captures pseudoknot features on randomly selected two RNA sequences. 1-d base represents ERNIE-RNA without pair-wise position bias. 

**Figure 3: Framework diagram for downstream task fine-tuning based on ERNIE-RNA.** Downstream network architectures comprise two broad categories: convolutional residual neural networks taking ERNIE-RNA’s attention maps or token embeddings as inputs, and fully connected feedforward networks using the CLS token embedding. 

**Figure 4: Performance of ERNIE-RNA on RNA structure prediction tasks.** RNA secondary structure dataset and tertiary structure dataset: bpRNA-1m and PDB data **. a.** The bar chart compares the performance of different tested methods on the bpRNA-1m test set, with binary metrics (up) and macro average metrics (down). ERNIE-RNA outperforms all other tested methods on all kinds of f1-scores. **b.** The scatter plot benchmarks per-sample predictions of ERNIE-RNA against RNA-FM, with RNA-FM f1 scores on the x-axis and ERNIE-RNA F1 scores on the y-axis. **c.** RNA secondary structure predicted by different methods for two randomly selected samples. The first column is true label for each sample and f1-score represents binary f1-score. 

18 

bioRxiv preprint doi: https://doi.org/10.1101/2024.03.17.585376; this version posted March 17, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

**Figure 5: Performance of ERNIE-RNA on other downstream tasks. a.** RNA contact maps of two randomly selected samples which are predicted by different methods. The first column is true label. **b** . ERNIE-RNA-conv’s performance (R²) on 5’UTR sequence MRL prediction dataset, including random test set (up) and human test set (down). **c** . Histogram depicting AUPRC distributions across 17 proteins compared to Seq baseline, denoted by the horizontal dashed line. ERNIE-RNA outperforms all other tested methods in most cases. 

19 

bioRxiv preprint doi: https://doi.org/10.1101/2024.03.17.585376; this version posted March 17, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

## **Tables** 

**Table1: RNA secondary structure prediction performance.** Despite not specifically designed for RNA secondary structure prediction, the ERNIE-RNA outperformed 14 other tested methods on all evaluation metrics. The benchmarks of other tested methods were adopted from RNA-FM and UNI-RNA paper. The (macro-avg) under several methods represents macro average f1-score, and other tested methods was evaluated with binary f1-score. 

|d with binaryf1-score.||
|---|---|
|**Methods**<br>**Model Size**|**bpRNA-1m test set**|
||**Precision**<br>**Recall**<br>**F1-Score**|
|**ERNIE-RNA-zero shot**<br>86M<br>**ERNIE-RNA**<br>86M<br>**ERNIE-RNA**<br>**(macro-avg)**<br>86M|0.508<br>0.655<br>0.549<br>0.780<br>0.735<br>0.748<br>0.887<br>**0.867**<br>**0.873**|
|**Uni-RNA**<br>**(macro-avg)**<br>400M<br>**RNA-FM**<br>**(macro-avg)**<br>100M<br>**Ufold**<br>—<br>**E2Efold**<br>**LinearFold**<br>**Mfold**<br>**RNAstructure**<br>**RNAfold**<br>**CONTRAfold**<br>**SPOT-RNA**<br>**RNAsoft**<br>**MXfold2**<br>**Contextfold**<br>**Eternafold**|**0.894**<br>0.801<br>0.821<br>0.718<br>0.713<br>0.704<br>0.607<br>0.741<br>0.654<br>0.140<br>0.129<br>0.130<br>0.561<br>0.581<br>0.550<br>0.501<br>0.627<br>0.538<br>0.494<br>0.622<br>0.533<br>0.494<br>0.631<br>0.536<br>0.528<br>0.655<br>0.567<br>0.594<br>0.693<br>0.619<br>0.497<br>0.626<br>0.535<br>0.519<br>0.646<br>0.558<br>0.529<br>0.607<br>0.546<br>0.516<br>0.666<br>0.563|



**Table2: RNA contact map prediction performance.** The first column of the table represents different features of RNA, ResNet represents the downstream network. The calculation methodology for the LongRange Top Precision metric is detailed in the Methods section. The model using ERNIE-RNA’s attention map features outperformed all other tested methods except for RNAcontact with Cov+SS as input. The results of models that using one-hot or cov features as input were obtained from RNA-FM. 

20 

bioRxiv preprint doi: https://doi.org/10.1101/2024.03.17.585376; this version posted March 17, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

|**Features**<br>**Methods**|**Long-Range Top Precision**|
|---|---|
||**L/10**<br>**L/5**<br>**L/2**<br>**L/1**|
|One-hot<br>RNAcontact<br>(100 ensemble)<br>Token-Embedding<br>(RNA-FM)<br>ResNet<br>Cov<br>ResNet<br>Cov+SS<br>ResNet|0.48<br>0.45<br>0.40<br>0.33<br>0.56<br>0.55<br>0.49<br>0.42<br>0.57<br>0.54<br>0.45<br>0.34<br>0.62<br>0.61<br>0.54<br>0.46|
|Token-Embedding<br>(ERNIE-RNA)<br>ResNet|0.65<br>0.62<br>0.56<br>0.47|
|Attention-Map<br>(ERNIE-RNA)<br>ResNet<br>Cov+SS<br>RNAcontact<br>(100 ensemble)|0.81<br>0.78<br>0.74<br>**0.66**<br>**0.89**<br>**0.88**<br>**0.81**<br>0.66|



Cov represents multiple sequence alignment covariance features; SS represents RNA secondary structure predicted by PETfold which use MSA information; Token-Embedding represents all the token embeddings except for CLS token embedding and EOS token embedding; + represents channel-wise concatenation integrating different input representations. 

**Table3: 5’UTR sequence MRL prediction performance (R[2] ).** We replaced the original input features of Optimus 5-Prime with token embeddings extracted from various language models. All pre-trained language models had better performance than traditional methods. Remarkably, ERNIE-RNA-conv outperformed all other tested methods. 

|**Methods**<br>**Model Size**|**Random 7600**<br>**Human 7600**|
|---|---|
||**R2**|
|ERNIE-RNA-conv<br>86M<br>ERNIE-RNA-mlp|**0.92**<br>**0.86**<br>0.91<br>0.84|
|UNI-RNA-conv<br>400M<br>RNA-FM-conv<br>100M<br>Optimus 5-Prime<br>-<br>FramePool|0.91<br>0.85<br>0.85<br>0.79<br>0.84<br>0.78<br>0.82<br>0.78|



-conv represents Convolutional Residual Neural Network, of which input is the whole token embedding except for CLS token and EOS token; -mlp represents MultiLayer Perceptron, of which input is only CLS token embedding 

**Table4: RBP-RNA binding prediction performance (AUPRC).** Binary classification models were trained for each protein and mean ARPRCs was used to evaluate model performance. ERNIERNA+Seq and ERNIE-RNA (MLP) outperformed all other models except for UPF1 and PTBP1. ERNIE-RNA+Seq had the highest mean AUPRCs than others. Even ERNIE-RNA (MLP) was better 

21 

bioRxiv preprint doi: https://doi.org/10.1101/2024.03.17.585376; this version posted March 17, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

than RealSS+Seq which used experimental data. 

|**RBPs**|**Seq**<br>**(Prismnet)**|**RealSS+Seq**<br>**(Prismnet)**|**RNA-FM+Seq**<br>**(Prismnet)**|**ERNIE-RNA+Seq**<br>**(Prismnet)**|**ERNIE-RNA**<br>**(MLP)**|
|---|---|---|---|---|---|
|ELAVL1|0.946|0.938|0.950|0.948|**0.952**|
|UPF1|0.933|**0.956**|0.934|0.943|0.945|
|TIA1|0.917|0.925|0.929|0.943|**0.944**|
|METTL14|0.889|0.876|0.866|**0.912**|0.892|
|HNRNPC|0.874|0.873|0.883|0.895|**0.901**|
|CSTF2|0.860|0.870|0.867|0.891|**0.894**|
|TIAL1|0.853|0.869|0.852|0.869|**0.871**|
|U2AF65|0.852|0.886|0.899|**0.921**|0.921|
|Eif4AⅢ|0.818|0.829|0.814|**0.853**|0.815|
|WTAP|0.804|0.843|0.801|**0.876**|0.862|
|HNRNPU|0.798|0.821|0.829|**0.849**|0.840|
|PTBP1|0.793|**0.840**|0.799|0.839|0.822|
|PTBP1PTBP2|0.743|0.775|0.749|**0.776**|0.756|
|EIF4A3|0.738|0.758|0.751|**0.834**|0.822|
|U2AF2|0.712|0.764|0.705|**0.807**|0.783|
|METTL3|0.709|0.704|0.750|**0.832**|0.805|
|YTHDF2|0.610|0.629|0.638|**0.725**|0.678|
|Mean|0.815|0.833|0.824|**0.865**|0.853|



seq represents one-hot encoding of sequence (4 dim); RealSS represents features from icSHAPE (1 dim); + indicates channel-wise concatenation integrating different input features; MLP, input is only CLS token embedding (768 dim). 

22 

bioRxiv preprint doi: https://doi.org/10.1101/2024.03.17.585376; this version posted March 17, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

bioRxiv preprint doi: https://doi.org/10.1101/2024.03.17.585376; this version posted March 17, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

bioRxiv preprint doi: https://doi.org/10.1101/2024.03.17.585376; this version posted March 17, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

bioRxiv preprint doi: https://doi.org/10.1101/2024.03.17.585376; this version posted March 17, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

**==> picture [3376 x 4876] intentionally omitted <==**

**----- Start of picture text -----**<br>
bioRxiv preprint doi: https://doi.org/10.1101/2024.03.17.585376; this version posted March 17, 2024. The copyright holder for this preprint<br>(which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is<br>made available under aCC-BY-NC-ND 4.0 International license.<br>**----- End of picture text -----**<br>


