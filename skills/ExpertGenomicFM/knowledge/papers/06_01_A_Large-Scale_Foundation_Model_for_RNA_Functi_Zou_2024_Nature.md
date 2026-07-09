bioRxiv preprint doi: https://doi.org/10.1101/2024.11.28.625345; this version posted November 29, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

## **A Large-Scale Foundation Model for RNA Function and Structure Prediction** 

**Shuxian Zou**[1] _[,]_[2] _[∗]_ **, Tianhua Tao**[1] _[,]_[4] _[∗]_ **, Sazan Mahbub**[1] _[,]_[3] _[∗]_ **, Caleb N. Ellington**[1] **, Robin Algayres**[1] **, Dian Li**[1] **, Yonghao Zhuang**[1] _[,]_[3] _[∗]_ **, Hongyi Wang**[1] **, Le Song**[1] _[,]_[2] _[†]_ **, Eric P. Xing**[1] _[,]_[2] _[,]_[3] _[†]_ 

1GenBio AI 

2Mohamed bin Zayed University of Artificial Intelligence 3Carnegie Mellon University 4University of Washington 

## **Abstract** 

Originally marginalized as an intermediate in the information flow from DNA to protein, RNA has become the star of modern biology, holding the key to precision therapeutics, genetic engineering, evolutionary origins, and our understanding of fundamental cellular processes. Yet RNA is as mysterious as it is prolific, serving as an information store, a messenger, and a catalyst, spanning many undercharacterized functional and structural classes. Deciphering the language of RNA is important not only for a mechanistic understanding of its biological functions but also for accelerating drug design. Toward this goal, we introduce AIDO.RNA, a pre-trained module for RNA in an AI-driven Digital Organism [1]. AIDO.RNA contains a scale of 1.6 billion parameters, trained on 42 million non-coding RNA (ncRNA) sequences at single-nucleotide resolution, and it achieves state-of-theart performance on a comprehensive set of tasks, including structure prediction, genetic regulation, molecular function across species, and RNA sequence design. AIDO.RNA after domain adaptation learns to model essential parts of protein translation that protein language models, which have received widespread attention in recent years, do not. More broadly, AIDO.RNA hints at the generality of biological sequence modeling and the ability to leverage the central dogma to improve many biomolecular representations. Models and code are available through ModelGenerator in `https://github.com/genbio-ai/AIDO` and on Hugging Face. 

## **1 Introduction** 

RNA, an essential biomolecule found in all living organisms, holds the distinction of being considered the original molecule of life [2]. Its significance extends beyond its role in bridging genetic information and protein synthesis, as it plays a crucial part in various cellular processes such as metabolism, transport, signaling, and regulation. Messenger RNA (mRNA) carries genetic instructions, transfer RNA (tRNA) aids in translating mRNA into amino acids, and ribosomal RNA (rRNA) forms an integral part of ribosomes involved in protein synthesis. Furthermore, small non-coding RNA molecules, such as microRNA and small interfering RNA, regulate gene expression by silencing or degrading specific mRNA molecules. Understanding the emergence of diverse structures and functions from a simple 4-letter chemical vocabulary is vital for comprehending cellular processes, genetic regulation, 

> _∗_ Work done during internship at GenBio AI. 

> _†_ Corresponding authors: le.song@genbio.ai, eric.xing@genbio.ai. 

AI for New Drug Modalities at NeurIPS 2024. 

bioRxiv preprint doi: https://doi.org/10.1101/2024.11.28.625345; this version posted November 29, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

and disease mechanisms. RNA’s synthesizability, programmability, and broad functionality make it an attractive candidate for therapeutic development and metabolic engineering [3]. 

However, due to the dynamic nature of RNA structures, there are only a few thousand RNA structure data available in the Protein Data Bank [4], making it difficult for RNA to get its AlphaFold [5] moment [6]. Furthermore, functional labels specific to RNA tasks are often scarce. Despite the scarcity of RNA structural and functional data, the rapid progress in next-generation sequencing technology has led to a substantial accumulation of RNA sequence data. Similar scenarios have been observed in the fields of Natural Language Processing (NLP) and protein science, where substantial quantities of unannotated sequences are accessible. Inspired by the huge success of foundation models in the two domains, we seek a foundation model for RNA, aiming to benefit a diverse set of RNA-related tasks, including RNA structure/function prediction and RNA sequence design. 

In recent years, several RNA FMs have been proposed [11, 12, 13, 9, 14, 15, 16, 17, 7, 10, 8, 18], most of which are encoder-only transformers pre-trained using the Masked Language Modeling (MLM) objective [19, 20] (See Appendix E). These models have shown impressive results in RNA secondary structure prediction and function prediction [9, 10], demonstrating the potential of large language models (LLMs) in the RNA domain. However, existing RNA foundation models are relatively small (up to 650M parameters) compared to protein language models (up to 100B parameters) [10, 21]. Scaling LLMs for RNA remains an interesting and open challenge. 

Furthermore, translating sequence modeling methods from NLP to RNA requires substantial improvements beyond protein language models. While LLM technology is directly applicable to RNA, determining the ideal pre-training dataset for general-purpose RNA foundation models remains unresolved. Unlike the protein domain, where UniRef [22] is a typical pre-training data source, RNA sequences are scattered across various biological databases. Currently, there exist two easily accessible RNA sequence databases: 1) RNAcentral, a high-quality ncRNA sequence database with 42 million samples, and 2) MARS, a noisy RNA sequence database containing 1.7 billion sequences. We investigate both datasets for pre-training purposes and discover that utilizing a high-quality database is crucial, resulting in improved overall downstream performance (See Section 3.5). 

We introduce AIDO.RNA, a 1.6B-parameter RNA foundation model pre-trained on 42 million ncRNA sequences from RNAcentral. To the best of our knowledge, AIDO.RNA is the largest RNA foundation model to date. To evaluate its performance, we create a comprehensive RNA sequence 

**==> picture [378 x 223] intentionally omitted <==**

Figure 1: **AIDO.RNA achieves SOTA results on 24 out of 26 RNA sequence understanding tasks.** We compare our model with two domain expert models UTR-LM [7] and CaLM [8], and two general models Uni-RNA [9] and RiNALMo [10]. For all tasks, higher metric values indicate better performance. 

2 

bioRxiv preprint doi: https://doi.org/10.1101/2024.11.28.625345; this version posted November 29, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

understanding benchmark comprising 26 datasets from 9 task categories, including structure, function, and mRNA-related tasks relevant to mRNA vaccine design. As shown in Figure 1, AIDO.RNA surpasses previous state-of-the-art (SOTA) results on 24 out of 26 tasks. In particular, our model excels in RNA secondary structure prediction and translation efficiency prediction, which are tasks specifically relevant to the RNA level, as opposed to DNA or protein levels. Furthermore, we evaluate AIDO.RNA on the 3D RNA inverse design, which involves generating sequences based on 3D RNA backbones. Experiment results show that our model enhances performance compared to the previous SOTA method, gRNAde [23], with or without fine-tuning. These results demonstrate AIDO.RNA’s strong capabilities in RNA language understanding and generation, positioning it as a potent foundation model for diverse RNA tasks. 

## **2 Pre-training AIDO.RNA** 

In this work, we explore scaling up RNA foundation models. We adopt encoder-only transformer as our model architecture and use masked language modeling (MLM) as the pre-training objective. Special focus is given to the pre-training data, which remains under-explored and lacks consensus in the RNA domain. Our exploration in the pre-training data suggests that data quality outweigh data quantity, as illustrated in Section 3.5. Therefore, we leverage high-quality RNA sequences from RNAcentral [24] as the pre-training data and pre-train the first RNA foundation model at the scale of 1.6 billion parameters. 

**Pre-training data** RNAcentral database contains a comprehensive non-coding RNA sequence collection representing all ncRNA types from a broad range of organisms. In specific, we collect sequences from `rnacentral_active.fasta.gz` and `rnacentral_inactive.fasta.gz` from version 24.0 and then remove duplications using `SeqKit` toolkit. The resulting dataset contains 42 million unique ncRNA sequences. Notably, we do not use clustered sequences as RiNALMo [10] did for two reasons: 1) The similarity between sequences in a carefully curated dataset represents evolutionary selection and conservation, which should be kept for the model to learn; 2) It is very likely that clustering won’t help since the average cluster size is just 2.2 when we cluster the sequences 

**==> picture [318 x 264] intentionally omitted <==**

Figure 2: Pre-training model architecture of AIDO.RNA. AIDO.RNA takes masked sequences from RNAcentral as input and aims to reconstruct the masked tokens through MLM objective. After pre-training, the model can be applied to various downstream tasks. Figure created in BioRender.com. 

3 

bioRxiv preprint doi: https://doi.org/10.1101/2024.11.28.625345; this version posted November 29, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

to 0.7 sequence identity using MMseqs2 [25]. Furthermore, we find that the data follows a long tail distribution in terms of RNA types, as shown in Appendix Table 12. To have a better understanding of the generalization ability of our model on different RNA types, we downsample the frequent types and upsample the infrequent types for validation and testing. Distributions of the train, validation, and test set are shown in Appendix Table 12. The training dataset consists of 41.5M distinct ncRNA sequences, comprising a total of 30 billion nucleotides. On average, each sequence has 728 nucleotides. 

**Sequence tokenization** We encode each nucleotide ( `A, T, C, G` ) as a token and use `N` to represent other rare bases ( `U` has been transformed to `T` in our dataset). We also introduce some special tokens, including `[CLS], [SEP], [MASK], [PAD]` . The vocabulary size is set to 16. When processing each RNA sequence, we prepend the `[CLS]` token at the beginning and append the `[SEP]` token at the end. This allows the model to separate a full-sized RNA from a cropped one. 

**Model architecture** Following common practice in the literature as summarized in Appendix Table 22, we adopt encoder-only transformer as our pre-training model architecture to extract meaningful biological representations from RNA sequences [19, 20]. Figure 2 illustrates our pre-training model architecture. In experiment, our 1.6B model AIDO.RNA contains 32 layers and 32 attention heads. The hidden size is set to 2,048 and the feed-forward hidden size is 5,440. We use Rotary Position Embedding (RoPE) [26] to allow better position modeling. In addition, we use LayerNorm [27] and SwiGLU activation function in our model to make it more expressive and stable in pre-training. 

**Pre-training setting** We pre-train two models with different sizes, i.e., 650M, 1.6B, on non-coding RNA sequences. Unless otherwise specified, AIDO.RNA denotes the 1.6B one. We use the MLM objective with a masking ratio 0.15. In specific, this involves randomly selecting 15% of the input tokens for each input sequence. For the selected tokens, there are three possible operations: 1) The token is masked with a probability of 0.8; 2) The token is replaced with a random token with a probability of 0.1; 3) The token remains unchanged with a probability of 0.1. Cross entropy loss is computed on those selected tokens. We train our models on 30 billion unique nucleotides for 6 epochs. We use AdamW optimizer with weight decay of 0.01 [28]. The peak learning rate is set to 5e-5 and gradually decay to 1e-5 via cosine learning rate scheduler. All hyperparameters for pre-training are summarized in Appendix Table 13. We implement our code using the Megatron-LM framework. To accelerate pre-training, we use FlashAttention-2 [29] and use BFloat16 mixed precision training. 

## **3 Results** 

## **3.1 AIDO.RNA captures RNA structural information** 

As with proteins, structure determines RNA function. RNA secondary structure, formed by base pairing, is more stable and accessible than its tertiary form within cells. Accurate prediction of RNA secondary structure is essential for tasks such as higher-order structure prediction and function prediction [30]. We utilize two benchmark datasets created by Singh et al. (2019) [31] and Szikszai et al. (2022) [32] for RNA secondary structure prediction. The first dataset, derived from bpRNA1m [33], is divided into three splits: TR0 for training, VL0 for validation, and TS0 for testing. The second dataset, which is used for generalization assessment, contains nine distinct RNA families. Following RiNALMo, we use the same metric calculation approach proposed by [34]. We consider ( _i ±_ 1 _, j_ ) and ( _i, j ±_ 1) pairings as correct predictions for a nucleotide pairing ( _i, j_ ), where _i_ and _j_ denote nucleotide index in the RNA sequence. 

Table 1: **RNA secondary structure prediction results on bpRNA-TS0.** 

||Precision|Recall|F1-score|
|---|---|---|---|
|SPOT-RNA [35]|0.594|0.693|0.619|
|UFold [36]|0.607|0.741|0.654|
|RNA-FM [12]|0.709|0.664|0.676|
|RNAErnie[18]|0.575|0.678|0.622|
|RiNALMo [10]|0.784|0.730|0.747|
|AIDO.RNA(ours)|**0.815**|**0.769**|**0.783**|



4 

bioRxiv preprint doi: https://doi.org/10.1101/2024.11.28.625345; this version posted November 29, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

Table 2: **Inter-family generalization for secondary structure prediction on filtered Archive-II** . Reported is the average F1 score. Bold denotes the best performance within a family. 

|RNA family|AIDO.RNA (ours)|RNAstructure|CONTRAfold|RiNALMo|RNA-FM|MXfold2|UFold|
|---|---|---|---|---|---|---|---|
|5S rRNA|0.853|0.63|0.63|**0.88**|0.57|0.54|0.53|
|SRP RNA|**0.739**|0.63|0.55|0.70|0.25|0.50|0.26|
|tRNA|**0.945**|0.70|0.77|0.93|0.79|0.64|0.26|
|tmRNA|**0.838**|0.43|0.49|0.80|0.28|0.46|0.40|
|RNase P RNA|**0.804**|0.55|0.63|0.80|0.31|0.51|0.41|
|Group I Intron|0.644|0.54|0.60|**0.66**|0.16|0.45|0.45|
|16S rRNA|**0.795**|0.57|0.58|0.74|0.14|0.55|0.41|
|Telomerase RNA|0.085|0.50|0.54|0.12|0.07|0.34|**0.80**|
|23S rRNA|**0.896**|0.73|0.71|0.85|0.19|0.64|0.45|
|Average|**0.733**|0.59|0.61|0.72|0.31|0.51|0.44|



**==> picture [278 x 297] intentionally omitted <==**

Figure 3: Unsupervised pre-training captures secondary and tertiary structures in the RNAseP component of the eukaryotic ribosome. Left: predictions; Right: ground truths. 

Table 1 shows the results of our model and several baselines on the bpRNA-TS0 test set. AIDO.RNA achieves SOTA results on this dataset, with an F1 score of 0.787, outperforming RNAErnie [18] and RiNALMo by large margins. This result indicates that our model pre-trained on sequence data learns substantially more structural information than previous methods. Furthermore, a case study detailed in Appendix Section D reveals that our model learns functional dependencies within RNA sequences without labeled data, as shown in Figure 3. 

We further test the generalization ability of AIDO.RNA using the dataset from [32]. We use 9-fold cross-validation, with each fold corresponding to one RNA family. We compare our model with RNA-FM [12], RNAstructure [37], CONTRAfold [38], UFold [36], and MXfold2 [39]. These models are trained and tested on the split datasets, with CONTRAfold using EternaFold parameters from the EternaBench dataset. Table 2 shows the inter-family generalization results in RNA secondary structure prediction. Our model outperforms RNAstructure in 6 out of 9 families and achieves the second-highest scores in two families. 

5 

bioRxiv preprint doi: https://doi.org/10.1101/2024.11.28.625345; this version posted November 29, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

Table 3: **mRNA translation efficiency and expression level prediction results** . We use 10-fold cross-validation. Reported is the average Spearman correlation coefficient across 10 folds. 

||**mRNA translation effciency**<br>**mRNA expression level**|
|---|---|
||Muscle<br>PC3<br>HEK<br>AVG<br>Muscle<br>PC3<br>HEK<br>AVG|
|Optimus 5-Prime [40]<br>Cao-RF [41]<br>RNABERT [11]<br>RNA-FM [12]<br>UTR-LM [7]<br>AIDO.RNA (ours)|0.41<br>0.38<br>0.36<br>0.38<br>0.15<br>0.19<br>0.18<br>0.17<br>0.63<br>0.63<br>0.55<br>0.60<br>0.64<br>0.59<br>0.57<br>0.60<br>0.56<br>0.48<br>0.41<br>0.48<br>0.60<br>0.45<br>0.47<br>0.51<br>0.30<br>0.32<br>0.23<br>0.28<br>0.30<br>0.20<br>0.22<br>0.24<br>0.67<br>0.65<br>0.60<br>0.64<br>0.66<br>0.63<br>0.65<br>0.65<br>**0.73**<br>**0.72**<br>**0.68**<br>**0.71**<br>**0.73**<br>**0.68**<br>**0.72**<br>**0.71**|



## **3.2 AIDO.RNA facilitates genetic engineering** 

Genes introduced to a cell via genetic engineering often must be expressed as proteins to affect cellular functions. mRNA plays a vital role in protein synthesis by transferring genetic information from DNA to ribosomes for protein production. It consists of three main regions: the 5’ untranslated region (5’ UTR), coding sequence (CDS), and 3’ untranslated region (3’ UTR), each serving specific functions in mRNA regulation. Understanding their effect on transcription and translation is essential for improving the success of genetic engineering and gene therapies. 

## **3.2.1 mRNA translation efficiency and expression level prediction based on 5’ UTR** 

Protein expression is highly dependent on 1) the relative abundance of the mRNA transcript in the cell (refer as mRNA expression level), and 2) the rate at which mRNA molecules are translated into proteins within a cell (refer as mRNA translation efficiency). Following UTR-LM [7], we use the same datasets and metrics for mRNA translation efficiency and expression level prediction. Specifically, mRNA expression level is quantified using RNA-sequencing RPKM (reads per kilobase of transcript per million mapped reads), while mRNA translation efficiency is determined by dividing Ribo-seq RPKM by RNA-sequencing RPKM. To evaluate these tasks, we employ three datasets collected from human muscle tissue (muscle), the human prostate cancer cell line PC3 (PC3), and the human embryonic kidney 293T cell line (HEK). 

We fully fine-tune our model on each of the cell line dataset using 10-fold cross-validation. We adopt Spearman correlation coefficient as the evaluation metric. Table 3 shows the results of our model and baseline models, including the domain expert UTR-LM which is pre-trained on 5’ UTR sequences. On the mRNA translation efficiency prediction task, AIDO.RNA achieves SOTA on each cell line, outperforming UTR-LM by large margins. On average across the three cell lines, AIDO.RNA attains a Spearman correlation coefficient of 0.71, with a relative improvement over UTR-LM of +10.9%. Similarly, our model achieves SOTA results on all cell lines in the mRNA expression level prediction task. On the one hand, these results showcase the superior performance of our model on the two types of tasks. On the other hand, they indicate that our model has strong generalization capabilities, successfully adapting to a new domain beyond its original pre-training scope. 

## **3.2.2 Mean ribosome load prediction based on 5’ UTR** 

Ribosomes are cellular structures responsible for protein synthesis, and the ribosome load on an mRNA molecule can influence the Table 4: **Mean ribosome load** rate and efficiency of protein production, and the success of genetic **prediction results.** engineering. Predicting ribosome load can provide valuable insights into gene expression regulation, translation efficiency, and cellular _R_[2] score _↑_ processes. Due to its significance, several studies emphasize on Optimus 5-Prime [40] 0.78 computational prediction of mean ribosome load (MRL), which RNA-FM [12] 0.79 is defined as the number of ribosomes bound to a specific mRNA Uni-RNA [9] 0.85 molecule at any given time [40, 12, 9]. We use datasets from [40], RiNALMo [10] **0.86** AIDO.RNA (ours) **0.86** which include 5’ UTR sequences with measured MRL values. The validation and test sets, namely Random7600 and Human7600, are generated by sampling sequences of varying lengths (25-100 nucleotides) from random and human 

6 

bioRxiv preprint doi: https://doi.org/10.1101/2024.11.28.625345; this version posted November 29, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

Table 5: **Transcript abundance prediction results.** We use 5-fold cross-validation for each dataset. Reported is the average Pearson correlation coefficient across 5 folds. AIDO.RNA-CDS denotes our CDS domain-adaptive model. 

||_A. thaliana_|_D. melanogaster_|_E.coli_|_H. sapiens_|_S. cerevisiae_|_P. pastoris_|_P. pastoris_|_H. volcanii_|AVG|
|---|---|---|---|---|---|---|---|---|---|
|CaLM [8]|0.270|0.330|0.420|0.220|0.460||0.470|0.100|0.324|
|ESM2-650M(LoRA)|0.460|0.488|0.430|0.449|0.672||0.602|0.269|0.482|
|AIDO.RNA(ours)|0.510|0.535|0.632|0.527|0.656||0.684|0.377|0.560|
|AIDO.RNA-CDS(ours)|**0.573**|**0.601**|**0.685**|**0.560**|**0.699**||**0.729**|**0.397**|**0.606**|



Table 6: **Protein abundance prediction results.** We use 5-fold cross-validation for each dataset. Reported is the average Pearson correlation coefficient across 5 folds. 

||_A. thaliana_|_D. melanogaster_|_E.coli_|_H. sapiens_|_S. cerevisiae_|AVG|
|---|---|---|---|---|---|---|
|CaLM [8]|0.410|0.450|0.430|0.330|0.520|0.428|
|ESM2-650M(LoRA)|0.689|0.662|0.595|**0.682**|0.682|0.662|
|AIDO.RNA(ours)|0.644|0.688|0.685|0.560|0.757|0.667|
|AIDO.RNA-CDS(ours)|**0.728**|**0.748**|**0.736**|0.671|**0.791**|**0.735**|



UTR sequences. Each length category contains 100 sequences with the deepest read coverage. The remaining random 5’ UTRs with sufficient read coverage formed the training dataset. As shown in Table 4, our model fine-tuned on the dataset attains the same _R_[2] score as the SOTA model RiNALMo. 

## **3.2.3 Transcript abundance prediction based on CDS** 

Transcript abundance refers to the quantity of a specific RNA transcript within a cell or tissue at a given time. It represents the amount of mRNA molecules produced from a particular gene and serves as an indicator of gene expression. We leverage the transcript abundance datasets from CaLM [8], which contain samples from seven organisms. Notably, although sharing conceptual similarities with the mRNA expression level prediction task described in Section 3.2.1, this task diverges in terms of input requirements. Instead of utilizing 5’ UTR sequences, it focuses on coding sequences. In essence, this task aligns more closely with protein-level tasks rather than RNA-level tasks. 

We fine-tune our models on each of the seven organisms using LoRA [42]. We use 5-fold crossvalidation and adopt the Pearson correlation coefficient as the evaluation metric, following the setting in CaLM. Table 5 shows the results of our models and the baselines. AIDO.RNA outperforms the codon language model CaLM by large margins on all organisms. On average across the seven organisms, it achieves a 0.560 Pearson correlation coefficient, outperforming CaLM by an absolute improvement of 0.236. When comparing to the protein language model ESM2-650M [43], our model also achieves better results on most of the organisms, indicating that the nucleotide space provides additional information compared to the amino acid space. 

To better adapt our model from the ncRNA domain to the CDS domain, we continue to pre-train our model on 9 million CDS sequences from CaLM [44]. Intriguingly, our domain-adaptive model achieves impressive performance gain across all datasets over the pre-trained model, setting new SOTAs on these tasks. These results suggest that: 1) Patterns learned from ncRNA sequences lay a solid foundation for generalization to the coding sequence region, and 2) Continued pre-training proves to be an effective strategy in the RNA domain. 

## **3.2.4 Protein abundance prediction based on CDS** 

Protein abundance refers to the quantity of a specific protein present within a cell or tissue at a given time. Analyzing protein abundance provides insights into protein expression patterns, cellular processes, and regulatory mechanisms. We utilize protein abundance datasets from CaLM, encompassing five organisms. The abundance labels are estimated as the number of protein copies per cell, as annotated in PAXdb [45]. In machine learning, this task is formulated as a sequence-level regression problem. We use the same fine-tuning and evaluation schemes for these tasks as in Section 3.2.3. As shown in Table 6, our model achieves SOTA performance on most datasets, in line with the results in transcript abundance prediction tasks. This consistency across tasks demonstrates that our model is competent in protein-level tasks, opening a new avenues for studying proteins. 

7 

bioRxiv preprint doi: https://doi.org/10.1101/2024.11.28.625345; this version posted November 29, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

## **3.3 AIDO.RNA predicts RNA function** 

## **3.3.1 Cross-species splice site prediction** 

RNA splicing is a crucial step in gene expression, particularly in eukaryotic organisms. It is the process by which introns (non-coding regions) are removed from pre-messenger RNA (pre-mRNA) sequences, and the remaining exons (coding regions) are joined together to form mature mRNA. Predicting splice sites is essential for uncovering the structure of genes and gaining insights into the mechanisms of alternative splicing. Depending on the location in the pre-mRNA sequence, the splice site can be classified into two types: donor and acceptor. We leverage the dataset from Spliceator [46], which contains a donor dataset and an acceptor dataset. For each dataset, the task is formulated as a sequence-level binary classification task, which is to predict whether a given RNA sequence contains a donor/acceptor or not. We fine-tune AIDO.RNA on the donor and acceptor datasets separately using LoRA. We then test it on four unseen species that are not shown in the training data, including Zebrafish, fly, worm, and plant. Table 7 shows the average scores of the acceptor and donor dataset for our model and baselines. AIDO.RNA performs slightly better on 3 out of 4 species, with an average F1 score of 0.949 across four species. 

Table 7: **Cross-species splice site prediction results.** The average F1 score across the donor and acceptor datasets is reported. Results of RiNALMo are reproduced by us by using their codebase and hyperparameters. 

|.||||||
|---|---|---|---|---|---|
||Zebrafsh|Fly|Worm|Plant|AVG|
|Spliceator [46]|0.935|0.929|0.916|0.929|0.927|
|DNABERT [47]|0.951|0.931|0.909|0.909|0.925|
|SpliceBERT [14]|0.957|0.946|0.934|0.936|0.943|
|Uni-RNA [9]|0.964|0.950|**0.939**|0.936|0.947|
|RiNALMo* [10]|**0.965**|0.948|0.935|0.932|0.945|
|AIDO.RNA (ours)|**0.965**|**0.949**|0.936|**0.945**|**0.949**|



## **3.3.2 Non-coding RNA family classification** 

ncRNAs play important regulatory roles in various cellular processes. Depending on the sequence length, ncRNAs can be classified as short ( _≤_ 200 nucleotides) or long (>200 nucleotides). Following [48], we leverage our model to predict short ncRNA functional families curated from Rfam [49] using only sequences as input. In machine learning, this task is a sequence-level classification task, with 88 classes in the label space. We assess the prediction performance under the uncertainty of where the ncRNA sequence starts and ends. We use the dataset from [48], which contains sequences with different levels of added boundary noise. In specific, a sequence with 0% boundary noise denotes the original ncRNA sequence. A sequence with 200% boundary noise refers to the addition of random nucleotides, equivalent to 100% of the sequence length, at both the beginning and the end of the ncRNA sequence. We fine-tune our model on datasets with different boundary noises using LoRA. Table 8 shows the results of our model and the baseline models. AIDO.RNA achieves a 0.993 accuracy on the dataset with 0% boundary noise, significantly outperforms Uni-RNA [9]. When dealing with 200% boundary noise, AIDO.RNA attains a SOTA score of 0.994, showing its robustness against boundary noise. 

Table 8: **ncRNA family classification results.** Accuracy is reported. 

||0% boundary noise|200% boundary noise|AVG|
|---|---|---|---|
|1-mer-CNN [48]|0.870|0.810|0.840|
|2-mer-CNN [48]|0.880|0.840|0.860|
|3-mer-CNN [48]|0.890|0.840|0.865|
|Uni-RNA [9]|0.985|0.984|0.985|
|AIDO.RNA (ours)|**0.993**|**0.994**|**0.993**|



8 

bioRxiv preprint doi: https://doi.org/10.1101/2024.11.28.625345; this version posted November 29, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

## **3.3.3 RNA modification site prediction** 

Post-transcriptional RNA modifications are chemical modifications that occur on RNA molecules after transcription, which can alter the structure, stability, function, and processing of RNA molecules, playing crucial roles in various biological processes. Following [50], we assess our model’s ability to predict 12 types of RNA modification sites. In machine learning, this task is formulated as a sequence-level multi-label classification task. For evaluation, we compute the AUROC score for each modification site following the common practice in the literature. We fine-tune AIDO.RNA using LoRA. Table 9 shows the results of our model and the baseline models. AIDO.RNA achieves SOTA results on 12 types of modifications, with an average AUROC score of 0.971, outperforming MultiRM [50] and Uni-RNA [9]. 

Table 9: **RNA modification site prediction results.** AUROC score is reported. 

||_Am_|_Cm_|_Gm_|_Tm_|_m_1_A_|_m_5_C_|_m_5_U_|_m_6_A_|_m_6_Am_|_m_7_G_|Φ|I|AVG|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|MultiRM [50]|0.789|0.860|0.926|0.878|0.779|0.906|0.948|0.856|0.891|0.677|0.853|0.670|0.836|
|Uni-RNA [9]|0.929|0.968|0.986|**0.959**|**0.954**|0.976|0.958|**0.994**|0.978|0.956|**0.942**|0.993|0.966|
|AIDO.RNA (ours)|**0.951**|**0.975**|**0.988**|0.957|**0.954**|**0.980**|**0.961**|**0.994**|**0.985**|**0.970**|0.937|**0.994**|**0.971**|



## **3.4 AIDO.RNA benefits 3D RNA inverse design** 

RNA sequence design involves the process of creating or generating RNA sequences with specific properties or functions [23, 51]. It is crucial to therapeutic innovation [52], synthetic biology [53, 54], and fundamental molecular biology research [55]. In this section, we extend AIDO.RNA with a discrete diffusion modeling framework to enable generative capabilities for RNA sequence design. We adopt a probabilistic diffusion approach [56, 57], iteratively refining sequences by masking and predicting optimal nucleotide compositions. It is a general method which supports both unconditional and conditional design. For details of our method, please refer to Appendix Section C.1.1. 

We conduct experiments on RNA inverse folding, a task aiming to generate RNA sequences that fold into the given 3D structure [23, 58]. We use the dataset from Das et al. [59], which contains 4,025/100/98 train/validation/test samples. We evaluate our model in two settings: (1) adaptation with conditional diffusion where AIDO.RNA is fine-tuned for the inverse folding task; and (2) zero-shot generation where AIDO.RNA is frozen (refer to Appendix Section C for more details). As shown in Table 10, AIDO.RNA, integrated with the pipeline of a SOTA RNA inverse folding method, gRNAde [23], improves upon the original gRNAde in both zero-shot and diffusion-adaptation settings. In Appendix Table 21, we show results for 14 RNA structures of interest identified by Das _et al._ [59], where we can see that AIDO.RNA with diffusion-adaptation can enhance gRNAde’s performance by about 3%. We also provide a visualization of generated sequences for an example RNA (PDB ID: 3B58) in Appendix Figure 4, showing preserved structural details. These results showcase that AIDO.RNA can benefit RNA sequence design. 

Table 10: **RNA inverse folding results.** 

|Table 10: **RNA inverse f**|**olding results.**|
|---|---|
||Avg. Seq. Recovery_↑_|
|gRNAde [23]|52.78|
|gRNAde+AIDO.RNA-zeroshot|53.16|
|gRNAde+AIDO.RNA-cDiffusion|**54.41**|



## **3.5 High-quality small data is better than low-quality large data for pre-training** 

From the literature (as shown in Table 22), we find that there is no consensus regarding the ideal dataset for pre-training a versatile RNA FM that can benefit diverse RNA downstream tasks. UniRNA [9] employs 1B potential RNA sequences for pre-training, while RiNALMo [10] utilizes 36M ncRNA sequences. The extensive number of sequences used in Uni-RNA’s pre-training is enticing for training a general-purpose RNA foundation model. Although Uni-RNA does not publicly release their pre-training data, the MARS dataset [60] contains similar data sources. We analyze the data and find that approximately 85% of the sequences within MARS are whole-genome shotgun sequences, 

9 

bioRxiv preprint doi: https://doi.org/10.1101/2024.11.28.625345; this version posted November 29, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

Table 11: **Downstream task performance comparison regarding the pre-training dataset.** The result of RiNALMo on cross-species splice site prediction is reproduced by us. 

|Model|Pre-training data|SS TS0 (F1)|MRL(_R_2)|CSP (F1)|
|---|---|---|---|---|
|Uni-RNA [9]|1B noisy RNA sequences/DNA fragments|-|0.85|0.947|
|AIDO.RNA-1B(ours)|886M noisy RNA sequences/DNA fragments|0.69|0.86|**0.967**|
|RiNALMo [10]|36M high-quality ncRNA sequences|0.75|**0.86**|0.945|
|AIDO.RNA-1.6B(ours)|42M high-quality ncRNA sequences|**0.79**|**0.86**|0.949|



indicating a significant portion of the data consists of DNA fragments. Consequently, despite the dataset’s substantial size, its quality is considerably low. To explore the effect of noisy data, we pre-train a 1B model utilizing this extensive yet low-quality dataset and compare the model with models trained using a smaller but high-quality dataset. For details of our 1B model’s pre-training data and setting, see Appendix Section F. We compare AIDO.RNA-1B with Uni-RNA, RiNALMo, and our AIDO.RNA-1.6B model on RNA secondary structure prediction, mean ribosome load prediction, and cross-species splice site prediction tasks. As shown in Table 11, our AIDO.RNA-1B trained on a low-quality large dataset performs worse than RiNALMo trained on a high-quality small dataset. This suggests that a large pre-training dataset does not necessarily benefit downstream tasks if the data quality is low and the data distribution differs from the specific task. Moreover, we observe that AIDO.RNA-1B achieves SOTA performance on cross-species splice site prediction, outperforming both RiNALMo and AIDO.RNA-1.6B, which were trained on the RNAcentral database. This improvement may be attributed to the similarity between the input sequences for this task and the majority of sequences in MARS50. Aligning the pre-training dataset with the downstream task dataset holds promise for enhancing downstream task performance. 

## **4 Conclusions and future work** 

In this work, we present AIDO.RNA, the largest general-purpose RNA foundation model to-date and a key module in an AI-driven Digital Organism. AIDO.RNA excels in a diverse set of RNA understanding and generation tasks. We find that high-quality data is crucial for pre-training powerful RNA foundation models. We also find that domain-adaptive pre-training yields significant performance gain in the target domain, further emphasizing the importance of pre-training data. By collecting more high-quality RNA sequences and better mixing different domains, it is promising to build a larger and stronger RNA foundation model. We leave this part for future work. 

10 

bioRxiv preprint doi: https://doi.org/10.1101/2024.11.28.625345; this version posted November 29, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

## **References** 

- [1] Le Song, Eran Segal, and Eric Xing. Toward AI-Driven Digital Organism: A System of Multiscale Foundation Models for Predicting, Simulating, and Programming Biology at All Levels . _Technical Report_ , 2024. 

- [2] Walter Gilbert. Origin of life: The RNA world. _Nature_ , 319(6055):618–618, February 1986. Publisher: Nature Publishing Group. 

- [3] Norbert Pardi, Michael J Hogan, Frederick W Porter, and Drew Weissman. mrna vaccines—a new era in vaccinology. _Nature reviews Drug discovery_ , 17(4):261–279, 2018. 

- [4] Helen M Berman, John Westbrook, Zukang Feng, Gary Gilliland, Talapady N Bhat, Helge Weissig, Ilya N Shindyalov, and Philip E Bourne. The protein data bank. _Nucleic acids research_ , 28(1):235–242, 2000. 

- [5] John Jumper, Richard Evans, Alexander Pritzel, Tim Green, Michael Figurnov, Olaf Ronneberger, Kathryn Tunyasuvunakool, Russ Bates, Augustin Žídek, Anna Potapenko, Alex Bridgland, Clemens Meyer, Simon A. A. Kohl, Andrew J. Ballard, Andrew Cowie, Bernardino Romera-Paredes, Stanislav Nikolov, Rishub Jain, Jonas Adler, Trevor Back, Stig Petersen, David Reiman, Ellen Clancy, Michal Zielinski, Martin Steinegger, Michalina Pacholska, Tamas Berghammer, Sebastian Bodenstein, David Silver, Oriol Vinyals, Andrew W. Senior, Koray Kavukcuoglu, Pushmeet Kohli, and Demis Hassabis. Highly accurate protein structure prediction with AlphaFold. _Nature_ , 596(7873):583–589, August 2021. Number: 7873 Publisher: Nature Publishing Group. 

- [6] Bohdan Schneider, Blake Alexander Sweeney, Alex Bateman, Jiri Cerny, Tomasz Zok, and Marta Szachniuk. When will rna get its alphafold moment? _Nucleic Acids Research_ , 51(18):9522–9532, 2023. 

- [7] Yanyi Chu, Dan Yu, Yupeng Li, Kaixuan Huang, Yue Shen, Le Cong, Jason Zhang, and Mengdi Wang. A 5 utr language model for decoding untranslated regions of mrna and function predictions. _Nature Machine Intelligence_ , pages 1–12, 2024. 

- [8] Carlos Outeiral and Charlotte M Deane. Codon language embeddings provide strong signals for use in protein engineering. _Nature Machine Intelligence_ , 6(2):170–179, 2024. 

- [9] Xi Wang, Ruichu Gu, Zhiyuan Chen, Yongge Li, Xiaohong Ji, Guolin Ke, and Han Wen. Uni-rna: universal pre-trained models revolutionize rna research. _bioRxiv_ , pages 2023–07, 2023. 

- [10] Rafael Josip Peni´c, Tin Vlaši´c, Roland G Huber, Yue Wan, and Mile Šiki´c. Rinalmo: General-purpose rna language models can generalize well on structure prediction tasks. _arXiv e-prints_ , pages arXiv–2403, 2024. 

- [11] Manato Akiyama and Yasubumi Sakakibara. Informative rna base embedding for rna structural alignment and clustering by deep representation learning. _NAR genomics and bioinformatics_ , 4(1):lqac012, 2022. 

- [12] Jiayang Chen, Zhihang Hu, Siqi Sun, Qingxiong Tan, Yixuan Wang, Qinze Yu, Licheng Zong, Liang Hong, Jin Xiao, Tao Shen, et al. Interpretable rna foundation model from unannotated data for highly accurate rna structure and function predictions. _bioRxiv_ , pages 2022–08, 2022. 

- [13] Yikun Zhang, Mei Lang, Jiuhong Jiang, Zhiqiang Gao, Fan Xu, Thomas Litfin, Ke Chen, Jaswinder Singh, Xiansong Huang, Guoli Song, et al. Multiple sequence-alignment-based rna language model and its application to structural inference. _bioRxiv_ , pages 2023–03, 2023. 

- [14] Ken Chen, Yue Zhou, Maolin Ding, Yu Wang, Zhixiang Ren, and Yuedong Yang. Self-supervised learning on millions of pre-mrna sequences improves sequence-based rna splicing prediction. _bioRxiv_ , pages 2023–01, 2023. 

- [15] Sizhen Li, Saeed Moayedpour, Ruijiang Li, Michael Bailey, Saleh Riahi, Lorenzo Kogler-Anele, Milad Miladi, Jacob Miner, Dinghai Zheng, Jun Wang, et al. Codonbert: Large language models for mrna design and optimization. _bioRxiv_ , pages 2023–09, 2023. 

- [16] Yuning Yang, Gen Li, Kuan Pang, Wuxinhao Cao, Xiangtao Li, and Zhaolei Zhang. Deciphering 3’utr mediated gene regulation using interpretable deep representation learning. _bioRxiv_ , pages 2023–09, 2023. 

- [17] Nicholas Boyd, Brandon M Anderson, Brent Townshend, Ryan Chow, Connor J Stephens, Ramya Rangan, Matias Kaplan, Meredith Corley, Akshay Tambe, Yuzu Ido, et al. Atom-1: A foundation model for rna structure and function built on chemical mapping data. _bioRxiv_ , pages 2023–12, 2023. 

- [18] Ning Wang, Jiang Bian, Yuchen Li, Xuhong Li, Shahid Mumtaz, Linghe Kong, and Haoyi Xiong. Multipurpose rna language modelling with motif-aware pretraining and type-guided fine-tuning. _Nature Machine Intelligence_ , pages 1–10, 2024. 

11 

bioRxiv preprint doi: https://doi.org/10.1101/2024.11.28.625345; this version posted November 29, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

- [19] A Vaswani. Attention is all you need. _Advances in Neural Information Processing Systems_ , 2017. 

- [20] Jacob Devlin Ming-Wei Chang Kenton and Lee Kristina Toutanova. Bert: Pre-training of deep bidirectional transformers for language understanding. In _Proceedings of NAACL-HLT_ , pages 4171–4186, 2019. 

- [21] Bo Chen, Xingyi Cheng, Pan Li, Yangli-ao Geng, Jing Gong, Shen Li, Zhilei Bei, Xu Tan, Boyan Wang, Xin Zeng, et al. xtrimopglm: unified 100b-scale pre-trained transformer for deciphering the language of protein. _arXiv preprint arXiv:2401.06199_ , 2024. 

- [22] Baris E Suzek, Hongzhan Huang, Peter McGarvey, Raja Mazumder, and Cathy H Wu. Uniref: comprehensive and non-redundant uniprot reference clusters. _Bioinformatics_ , 23(10):1282–1288, 2007. 

- [23] Chaitanya K Joshi, Arian R Jamasb, Ramon Viñas, Charles Harris, Simon V Mathis, Alex Morehead, Rishabh Anand, and Pietro Liò. grnade: Geometric deep learning for 3d rna inverse design. _bioRxiv_ , 2024. 

- [24] Rnacentral 2021: secondary structure integration, improved sequence search and new member databases. _Nucleic acids research_ , 49(D1):D212–D220, 2021. 

- [25] Martin Steinegger and Johannes Söding. Mmseqs2 enables sensitive protein sequence searching for the analysis of massive data sets. _Nature biotechnology_ , 35(11):1026–1028, 2017. 

- [26] Jianlin Su, Murtadha Ahmed, Yu Lu, Shengfeng Pan, Wen Bo, and Yunfeng Liu. Roformer: Enhanced transformer with rotary position embedding. _Neurocomputing_ , 568:127063, 2024. 

- [27] Jimmy Lei Ba, Jamie Ryan Kiros, and Geoffrey E Hinton. Layer normalization. _arXiv preprint arXiv:1607.06450_ , 2016. 

- [28] I Loshchilov. Decoupled weight decay regularization. _arXiv preprint arXiv:1711.05101_ , 2017. 

- [29] Tri Dao. Flashattention-2: Faster attention with better parallelism and work partitioning. _arXiv preprint arXiv:2307.08691_ , 2023. 

- [30] Jaswinder Singh, Kuldip Paliwal, Thomas Litfin, Jaspreet Singh, and Yaoqi Zhou. Predicting rna distancebased contact maps by integrated deep learning on physics-inferred secondary structure and evolutionaryderived mutational coupling. _Bioinformatics_ , 38(16):3900–3910, 2022. 

- [31] Jaswinder Singh, Jack Hanson, Kuldip Paliwal, and Yaoqi Zhou. Rna secondary structure prediction using an ensemble of two-dimensional deep neural networks and transfer learning. _Nature communications_ , 10(1):5407, 2019. 

- [32] Marcell Szikszai, Michael Wise, Amitava Datta, Max Ward, and David H Mathews. Deep learning models for rna secondary structure prediction (probably) do not generalize across families. _Bioinformatics_ , 38(16):3892–3899, 2022. 

- [33] Padideh Danaee, Mason Rouches, Michelle Wiley, Dezhong Deng, Liang Huang, and David Hendrix. bprna: large-scale automated annotation and analysis of rna secondary structure. _Nucleic acids research_ , 46(11):5381–5394, 2018. 

- [34] David H Mathews. How to benchmark rna secondary structure prediction accuracy. _Methods_ , 162:60–67, 2019. 

- [35] Jaswinder Singh, Jack Hanson, Kuldip Paliwal, and Yaoqi Zhou. Rna secondary structure prediction using an ensemble of two-dimensional deep neural networks and transfer learning. _Nature communications_ , 10(1):5407, 2019. 

- [36] Laiyi Fu, Yingxin Cao, Jie Wu, Qinke Peng, Qing Nie, and Xiaohui Xie. Ufold: fast and accurate rna secondary structure prediction with deep learning. _Nucleic acids research_ , 50(3):e14–e14, 2022. 

- [37] Jessica S Reuter and David H Mathews. Rnastructure: software for rna secondary structure prediction and analysis. _BMC bioinformatics_ , 11:1–9, 2010. 

- [38] Chuong B Do, Daniel A Woods, and Serafim Batzoglou. Contrafold: Rna secondary structure prediction without physics-based models. _Bioinformatics_ , 22(14):e90–e98, 2006. 

- [39] Kengo Sato, Manato Akiyama, and Yasubumi Sakakibara. Rna secondary structure prediction using deep learning with thermodynamic integration. _Nature communications_ , 12(1):941, 2021. 

- [40] Paul J Sample, Ban Wang, David W Reid, Vlad Presnyak, Iain J McFadyen, David R Morris, and Georg Seelig. Human 5 utr design and variant effect prediction from a massively parallel translation assay. _Nature biotechnology_ , 37(7):803–809, 2019. 

12 

bioRxiv preprint doi: https://doi.org/10.1101/2024.11.28.625345; this version posted November 29, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

- [41] Jicong Cao, Eva Maria Novoa, Zhizhuo Zhang, William CW Chen, Dianbo Liu, Gigi CG Choi, Alan SL Wong, Claudia Wehrspaun, Manolis Kellis, and Timothy K Lu. High-throughput 5 utr engineering for enhanced protein production in non-viral gene therapies. _Nature communications_ , 12(1):4138, 2021. 

- [42] Edward J Hu, Yelong Shen, Phillip Wallis, Zeyuan Allen-Zhu, Yuanzhi Li, Shean Wang, Lu Wang, and Weizhu Chen. Lora: Low-rank adaptation of large language models. _arXiv preprint arXiv:2106.09685_ , 2021. 

- [43] Zeming Lin, Halil Akin, Roshan Rao, Brian Hie, Zhongkai Zhu, Wenting Lu, Nikita Smetanin, Robert Verkuil, Ori Kabeli, Yaniv Shmueli, Allan dos Santos Costa, Maryam Fazel-Zarandi, Tom Sercu, Salvatore Candido, and Alexander Rives. Evolutionary-scale prediction of atomic-level protein structure with a language model. _Science_ , 379(6637):1123–1130, 2023. 

- [44] Suchin Gururangan, Ana Marasovi´c, Swabha Swayamdipta, Kyle Lo, Iz Beltagy, Doug Downey, and Noah A Smith. Don’t stop pretraining: Adapt language models to domains and tasks. _arXiv preprint arXiv:2004.10964_ , 2020. 

- [45] Mingcong Wang, Manuel Weiss, Milan Simonovic, Gabriele Haertinger, Sabine P Schrimpf, Michael O Hengartner, and Christian von Mering. Paxdb, a database of protein abundance averages across all three domains of life. _Molecular & cellular proteomics_ , 11(8):492–500, 2012. 

- [46] Nicolas Scalzitti, Arnaud Kress, Romain Orhand, Thomas Weber, Luc Moulinier, Anne Jeannin-Girardon, Pierre Collet, Olivier Poch, and Julie D Thompson. Spliceator: Multi-species splice site prediction using convolutional neural networks. _BMC bioinformatics_ , 22(1):1–26, 2021. 

- [47] Yanrong Ji, Zhihan Zhou, Han Liu, and Ramana V Davuluri. Dnabert: pre-trained bidirectional encoder representations from transformers model for dna-language in genome. _Bioinformatics_ , 37(15):2112–2120, 2021. 

- [48] Teresa Maria Rosaria Noviello, Francesco Ceccarelli, Michele Ceccarelli, and Luigi Cerulo. Deep learning predicts short non-coding rna functions from only raw sequence data. _PLoS computational biology_ , 16(11):e1008415, 2020. 

- [49] Ioanna Kalvari, Joanna Argasinska, Natalia Quinones-Olvera, Eric P Nawrocki, Elena Rivas, Sean R Eddy, Alex Bateman, Robert D Finn, and Anton I Petrov. Rfam 13.0: shifting to a genome-centric resource for non-coding rna families. _Nucleic acids research_ , 46(D1):D335–D342, 2018. 

- [50] Zitao Song, Daiyun Huang, Bowen Song, Kunqi Chen, Yiyou Song, Gang Liu, Jionglong Su, João Pedro de Magalhães, Daniel J Rigden, and Jia Meng. Attention-based multi-label neural networks for integrated prediction and interpretation of twelve widely occurring rna modifications. _Nature communications_ , 12(1):4011, 2021. 

- [51] Divya Nori and Wengong Jin. Rnaflow: Rna structure & sequence design via inverse folding-based flow matching. _arXiv preprint arXiv:2405.18768_ , 2024. 

- [52] Jessica Chery. Rna therapeutics: Rnai and antisense mechanisms and clinical applications. _Postdoc journal: a journal of postdoctoral research and postdoctoral affairs_ , 4(7):35, 2016. 

- [53] Vijai Singh. Recent advancements in synthetic biology: current status and challenges. _Gene_ , 535(1):1–11, 2014. 

- [54] Farren J Isaacs, Daniel J Dwyer, and James J Collins. Rna synthetic biology. _Nature biotechnology_ , 24(5):545–554, 2006. 

- [55] Alexander Churkin, Matan Drory Retwitzer, Vladimir Reinharz, Yann Ponty, Jérôme Waldispühl, and Danny Barash. Design of rnas: comparing programs for inverse rna folding. _Briefings in bioinformatics_ , 19(2):350–358, 2018. 

- [56] Subham Sekhar Sahoo, Marianne Arriola, Yair Schiff, Aaron Gokaslan, Edgar Marroquin, Justin T Chiu, Alexander Rush, and Volodymyr Kuleshov. Simple and effective masked diffusion language models. _arXiv preprint arXiv:2406.07524_ , 2024. 

- [57] Lin Zheng, Jianbo Yuan, Lei Yu, and Lingpeng Kong. A reparameterized discrete diffusion model for text generation. _arXiv preprint arXiv:2302.05737_ , 2023. 

- [58] Anke Busch and Rolf Backofen. Info-rna—a fast approach to inverse rna folding. _Bioinformatics_ , 22(15):1823–1831, 2006. 

13 

bioRxiv preprint doi: https://doi.org/10.1101/2024.11.28.625345; this version posted November 29, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

- [59] Rhiju Das, John Karanicolas, and David Baker. Atomic accuracy in predicting and designing noncanonical rna structure. _Nature methods_ , 7(4):291–294, 2010. 

- [60] Ke Chen, Thomas Litfin, Jaswinder Singh, Jian Zhan, and Yaoqi Zhou. The master database of all possible rna sequences and its integration with rnacmap for rna homology search. _bioRxiv_ , pages 2023–02, 2023. 

- [61] Michael F Sloma and David H Mathews. Exact calculation of loop formation probability identifies folding motifs in rna secondary structures. _RNA_ , 22(12):1808–1818, 2016. 

- [62] Clément Bernard, Guillaume Postic, Sahar Ghannay, and Fariza Tahi. State-of-the-rnart: benchmarking current methods for rna 3d structure prediction. _NAR Genomics and Bioinformatics_ , 6(2):lqae048, 2024. 

- [63] Han Huang, Ziqian Lin, Dongchen He, Liang Hong, and Yu Li. Ribodiffusion: tertiary structure-based rna inverse folding with generative diffusion models. _Bioinformatics_ , 40(Supplement_1):i347–i356, 2024. 

- [64] Giacomo Fabrini, Nada Farag, Sabrina Pia Nuccio, Shiyi Li, Jaimie Marie Stewart, Anli A Tang, Reece McCoy, Róisín M Owens, Paul WK Rothemund, Elisa Franco, et al. Co-transcriptional production of programmable rna condensates and synthetic organelles. _Nature Nanotechnology_ , pages 1–9, 2024. 

- [65] Simona Cocco, Jorge Fernández de Cossío Díaz, Pierre Hardouin, Francois-Xavier Lyonnet du Moutier, Andrea Di Gioacchino, Bertrand Marchand, Yann Ponty, Bruno Sargueil, and Rémi Monasson. Designing molecular rna switches with restricted boltzmann machines. 2024. 

- [66] Juan Pablo Tosar, Mauricio Castellano, Bruno Costa, and Alfonso Cayota. Small rna structural biochemistry in a post-sequencing era. _Nature Protocols_ , 19(3):595–602, 2024. 

- [67] F Tosti Guerra, E Poppleton, P Šulc, and L Rovigatti. Annamo: Coarse-grained modeling for folding and assembly of rna and dna systems. _The Journal of Chemical Physics_ , 160(20), 2024. 

- [68] Jonathan Ho, Ajay Jain, and Pieter Abbeel. Denoising diffusion probabilistic models. _Advances in neural information processing systems_ , 33:6840–6851, 2020. 

- [69] Jacob Austin, Daniel D Johnson, Jonathan Ho, Daniel Tarlow, and Rianne Van Den Berg. Structured denoising diffusion models in discrete state-spaces. _Advances in Neural Information Processing Systems_ , 34:17981–17993, 2021. 

- [70] John R Hershey and Peder A Olsen. Approximating the kullback leibler divergence between gaussian mixture models. In _2007 IEEE International Conference on Acoustics, Speech and Signal ProcessingICASSP’07_ , volume 4, pages IV–317. IEEE, 2007. 

- [71] Xinyou Wang, Zaixiang Zheng, Fei Ye, Dongyu Xue, Shujian Huang, and Quanquan Gu. Diffusion language models are versatile protein learners. _arXiv preprint arXiv:2402.18567_ , 2024. 

- [72] Zaixiang Zheng, Yifan Deng, Dongyu Xue, Yi Zhou, Fei Ye, and Quanquan Gu. Structure-informed language models are protein designers. In _International conference on machine learning_ , pages 42317– 42338. PMLR, 2023. 

- [73] Neil Houlsby, Andrei Giurgiu, Stanislaw Jastrzebski, Bruna Morrone, Quentin De Laroussilhe, Andrea Gesmundo, Mona Attariyan, and Sylvain Gelly. Parameter-efficient transfer learning for nlp. In _International conference on machine learning_ , pages 2790–2799. PMLR, 2019. 

- [74] Pedro Tomaz Da Silva, Alexander Karollus, Johannes Hingerl, Gihanna Galindez, Nils Wagner, Xavier Hernandez-Alias, Danny Incarnato, and Julien Gagneur. Nucleotide dependency analysis of DNA language models reveals genomic functional elements, July 2024. 

- [75] Žiga Avsec, Vikram Agarwal, Daniel Visentin, Joseph R. Ledsam, Agnieszka Grabska-Barwinska, Kyle R. Taylor, Yannis Assael, John Jumper, Pushmeet Kohli, and David R. Kelley. Effective gene expression prediction from sequence by integrating long-range interactions. _Nature Methods_ , 18(10):1196–1203, October 2021. Number: 10 Publisher: Nature Publishing Group. 

14 

bioRxiv preprint doi: https://doi.org/10.1101/2024.11.28.625345; this version posted November 29, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

## **Appendix** 

## **A Pre-training data and hyperparameters** 

We pre-train two RNA foundation models with different model size using ncRNA sequences from RNAcentral database. Table 12 shows the data distribution of our pre-training data. Table 13 shows the key configurations of our models. 

Table 12: RNA type distribution of training, validation, and test set. 

|RNA type|# train|# valid|# test|train ratio|valid ratio|test ratio|
|---|---|---|---|---|---|---|
|rRNA|28,913,600|10,000|10,000|69.7%|12.5%|12.5%|
|tRNA|3,543,484|10,000|10,000|8.5%|12.5%|12.5%|
|lncRNA|3,531,218|10,000|10,000|8.5%|12.5%|12.5%|
|misc_RNA|2,463,079|10,000|10,000|5.9%|12.5%|12.5%|
|sRNA|468,084|5,000|5,000|1.1%|6.3%|6.3%|
|pre_miRNA|360,711|5,000|5,000|0.9%|6.3%|6.3%|
|ncRNA|348,184|5,000|5,000|0.8%|6.3%|6.3%|
|snRNA|302,658|5,000|5,000|0.7%|6.3%|6.3%|
|snoRNA|281,057|5,000|5,000|0.7%|6.3%|6.3%|
|piRNA|209,806|5,000|5,000|0.5%|6.3%|6.3%|
|SRP_RNA|200,854|5,000|5,000|0.5%|6.3%|6.3%|
|others|879,659|5,000|5,000|2.1%|6.3%|6.3%|
|total|41,502,394|80,000|80,000|100.0%|100.0%|100.0%|



Table 13: Hyperparameters for training AIDO.RNA models. 

||AIDO.RNA-650M|AIDO.RNA-1.6B|
|---|---|---|
|dataset|RNAcentral (30B tokens)|RNAcentral (30B tokens)|
|num-layers|33|32|
|hidden-size|1,280|2,048|
|num-attn-heads|20|32|
|ffn-hidden-size|3,392|5,440|
|tie emebdding|TRUE|TRUE|
|max-seq-len|1,024|1,024|
|batch size|2M tokens|2M tokens|
|epochs|6|6|
|optimizer|AdamW|AdamW|
|peak learning rate|5e-5|5e-5|
|min learning rate|1e-5|1e-5|
|lr scheduler|cosine|cosine|
|warmup steps|2,000|2,000|
|weight decay|0.01|0.01|
|hidden dropout|0.0|0.0|
|attention dropout|0.1|0.1|
|residual dropout|0.1|0.1|
|clipnorm|1.0|1.0|
|precision|bf16|bf16|
|use fash attention|No|Yes|
|distributed backend|DDP|DDP|



## **B RNA sequence understanding tasks** 

We build a comprehensive benchmark to fully evaluate our RNA foundation model by integrating tasks from the literature [9, 7, 8]. As shown in Table 14, the benchmark encompasses a total of 26 

15 

bioRxiv preprint doi: https://doi.org/10.1101/2024.11.28.625345; this version posted November 29, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

subtasks from 9 distinct tasks, including RNA structure, function prediction, and mRNA-related prediction tasks critical for mRNA therapeutic design. 

Table 14: Overview of RNA sequence understanding tasks. Bold denotes the most important task at the RNA level. 

|Category|Task|#subtask|Input|Task formulation|
|---|---|---|---|---|
|Structure|**RNA secondary structure prediction**|2|ncRNA|pairwise token-level binary classifcation|
||**Translation effciency prediction**|3|5’ UTR|seq-level regression|
||Expression level prediction|3|5’ UTR|seq-level regression|
|mRNA-related|Mean ribosome load prediction|1|5’ UTR|seq-level regression|
||Transcript abundance prediction|7|CDS|seq-level regression|
||Protein abundance prediction|5|CDS|seq-level regression|
||Cross-species splice site prediction|2|pre-mRNA|seq-level binary classifcation|
|Function|ncRNA family classifcation|2|ncRNA|seq-level multi-class classifcation|
||RNA modifcation site prediction|1|RNA|seq-level multi-label classifcation|



## **B.1 Task datasets** 

**RNA secondary structure prediction** In this study, we employed two benchmark datasets for secondary structure prediction, as developed by Singh et al. (2019)[31] and Szikszai et al. (2022)[32]. The former dataset was derived from bpRNA-1m [33] by filtering out sequences longer than 500 bases and applying an 80% sequence similarity cut-off. This preprocessed dataset was divided into three splits: TR0 for training with 10,814 samples, VL0 for validation with 1,300 samples, and TS0 for testing with 1,305 samples. 

For generalization assessment, we used the dataset by Szikszai et al. (2022)[32], consisting of 3,865 RNAs from nine families. This dataset was generated from the Archive-II dataset[61] by filtering out sequences longer than 512 nucleotides. It was then split into nine subsets, each time leaving out one family for evaluation while using the remaining families for training and validation. In Table 15, we show the statistics of each family in filtered version of ArchiveII dataset. 

Table 15: Family-wise statistics of RNA sequences in filtered ArchiveII. 

|RNA family|Mean length|Total count|
|---|---|---|
|5S rRNA|119|1283|
|SRP RNA|180|918|
|tRNA|77|557|
|tmRNA|366|462|
|RNase P RNA|332|454|
|Group I Intron|375|74|
|16S rRNAa|317|67|
|Telomerase RNA|438|35|
|23S rRNAa|326|15|
|Mean|281|429|
|Total|-|3865|



**Translation efficiency and expression level prediction** We use the data from UTR-LM [7], which contains three datasets gathered from human muscle tissue (Muscle), human prostate cancer cell line PC3 (PC3), and human embryonic kidney 293T cell line (HEK)[3] . The Muscle, PC3, and HEK datasets contain 1,257, 12,579, and 14,410 samples correspondingly. Each sample in these datasets includes a UTR sequence, a translation efficiency label, and an expression level label. The expression level label is measured using RNA-sequencing RPKM, where RPKM refers to reads per kilobase of transcript per million mapped reads. The translation efficiency label is measured by dividing the Ribo-seq RPKM by the RNA-sequencing RPKM. Note that in the datasets released by UTR-LM, all labels are transformed into the natural logarithm space. Following UTR-LM, we use these datasets for training and testing via 10-fold cross-validation. Table 16 summarizes the data statistics. 

> 3 `https://drive.google.com/drive/folders/190oihtrwCxWjtDCK9kJzyhXPKxbr5xoR` 

16 

bioRxiv preprint doi: https://doi.org/10.1101/2024.11.28.625345; this version posted November 29, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

Table 16: Statistics of translation efficiency and expression level prediction datasets. “TE” denotes translation efficiency, “EL” denotes expression level. 

|Cell line|Samples||Seq len||TE|label|EL label|EL label|
|---|---|---|---|---|---|---|---|---|
|||Min|Max|Mean|Mean|Std|Mean|Std|
|Muscle|1,257|45|100|91|-0.26|1.46|3.12|1.30|
|PC3|12,579|45|100|91|-0.36|1.01|3.07|1.09|
|HEK|14,410|45|100|91|-0.65|1.08|3.01|1.01|



**Mean ribosome load prediction** For this task, we use the same benchmark dataset used by previous best-performing methods, which is a large-scale synthetic Human 5’UTR library [40] consisting of 83,919 5’UTRs (untranslated regions) spanning 75 distinct lengths, each paired with its associated MRLs. To ensure balanced validation, 7,600 sequences are uniformly sampled at each length (namely Random7600), while the remaining data is allocated for training purposes. Note that we use the same splitting as the previous studies for a fair comparison [12, 40]. Furthermore, an extra dataset containing 7,600 authentic human 5’UTRs, distributed in a similar manner as the synthetic collection, is employed as the test set (namely Human7600). 

**Transcript abundance prediction** We use the public data from caLM [8] for transcript abundance prediction[4] . It contains seven datasets from _A. thaliana_ , _D. melanogaster_ , _E.coli_ , _H. sapiens_ , _S. cerevisiae_ , _H. volcanii_ and _P. pastoris_ , respectively. The abundance label is the natural logarithm of the transcript count per million, ranging between -16 and 16. Table 17 shows the overall data statistics for each organism. 

Table 17: Statistics of transcript abundance prediction datasets. 

|Organism<br>Sample|Seq len<br>Label|
|---|---|
||Min<br>Max<br>Mean<br>Min<br>Max<br>Mean|
|_A. thaliana_<br>12,664<br>_D. melanogaster_<br>9,836<br>_E. coli_<br>3,528<br>_H. sapiens_<br>5484<br>_S. cerevisiae_<br>5,448<br>_H. volcanii_<br>3,189<br>_P. pastoris_<br>4,682|120<br>16182<br>1312<br>-3.32<br>16.13<br>2.55<br>132<br>45318<br>1718<br>-3.32<br>13.59<br>3.42<br>117<br>7077<br>971<br>-5.81<br>14.16<br>4.49<br>117<br>16941<br>1578<br>1.85<br>13.63<br>5.21<br>105<br>14733<br>1408<br>-3.32<br>14.30<br>5.72<br>135<br>6717<br>892<br>-6.04<br>13.99<br>5.17<br>207<br>14811<br>1494<br>-16.30<br>15.44<br>5.11|



**Protein abundance prediction** We use the public data from caLM [8] for protein abundance prediction[5] . It contains five datasets from _A. thaliana_ , _D. melanogaster_ , _E.coli_ , _H. sapiens_ , and _S. cerevisiae_ , respectively. The abundance labels are the estimated number of copies per cell annotated in PAXdb [45], ranging between 0 and 10[5] . Table 18 shows the overall data statistics for each organism. 

Table 18: Statistics of protein abundance prediction datasets. 

|Organism<br>Sample|Seq len<br>Label|
|---|---|
||Min<br>Max<br>Mean<br>Min<br>Max<br>Mean|
|_A. thaliana_<br>11,451<br>_D. melanogaster_<br>10,335<br>_E. coli_<br>3,627<br>_H. sapiens_<br>11,789<br>_S. cerevisiae_<br>4,937|135<br>15417<br>1418<br>0<br>70146<br>49<br>132<br>48672<br>1626<br>0<br>23894<br>66<br>126<br>7077<br>952<br>0<br>82534<br>244<br>156<br>16791<br>1654<br>0<br>30702<br>43<br>105<br>14733<br>1494<br>0<br>18406<br>143|



- 4 `https://github.com/oxpig/CaLM/tree/main/data/transcript_abundance` 

> 5 `https://github.com/oxpig/CaLM/tree/main/data/protein_abundance` 

17 

bioRxiv preprint doi: https://doi.org/10.1101/2024.11.28.625345; this version posted November 29, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

**Cross-species splice site prediction** We use the data from Spliceator, which contains confirmed error-free splice sites from more than 100 eukaryotic species [46]. In specific, we use the acceptor and donor datasets from GS-1 subset[6] for training and validation. For testing, we use data from four different species that are not shown in the training set, including zebrafish, fruit fly, worm, and plant 7 . Each sample in the dataset is a 400nt sequence centered on a splice/non-splice site. Table 19 shows the overall data statistics. 

Table 19: Statistics of splice site prediction datasets. 

|Train<br>Valid|Test|
|---|---|
||Zebrafsh<br>Fly<br>Worm<br>Plant|
|Acceptor<br>17,723<br>4,431<br>Donor<br>17,556<br>4,389|20,000<br>20,000<br>20,000<br>20,000<br>20,000<br>20,000<br>20,000<br>20,000|



**Non-coding RNA family classification** We use the preprocessed Rfam-novel dataset[8] from [48], which contains 105,864/17,324/25,342 in the train/valid/test sets correspondingly. The dataset contains 88 Rfam classes, with an imbalanced class distribution in the training set. The ncRNA sequence length with 0 boundary noise is _≤_ 200. When the boundary noise increases to 200%, the sequence length increases two times. **RNA modification site prediction** We use the processed data from MultiRM [50], which is obtained from 20 epi-transcriptome profiles generated from 15 different base-resolution technologies for 12 different types of RNA modifications. The 12 modifications are _Am_ , _Cm_ , _Gm_ , _Tm_ , _m_[1] _A_ , _m_[5] _C_ , _m_[5] _U_ , _m_[6] _A_ , _m_[6] _Am_ , _m_[7] _G_ , Φ, and _I_ . The train/valid/test data contains 304,661/3,599/1,200 samples respectively, with a sequence length of 1,001. Negative sites were chosen at random from the unmodified bases within the same transcript that also contains the positive sites. Table 20 shows label distribution for each modification type. 

Table 20: Number of positive samples for each modification site in the RNA modification site prediction dataset. 

||_Am_|_Cm_|_Gm_|_Tm_|_m_1_A_|_m_5_C_|_m_5_U_|_m_6_A_|_m_6_Am_|_m_7_G_|Φ|_I_|
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Train|1,391|1,678|1,271|2,053|16,146|3,007|3,496|64,978|2,247|836|2,937|52,418|
|Valid|150|150|150|150|150|150|150|150|150|150|150|150|
|Test|50|50|50|50|50|50|50|50|50|50|50|50|



## **B.2 Fine-tuning settings** 

**RNA secondary structure prediction** We generate pair representations by applying outer concatenation to the language model’s outputs, concatenating the representation of nucleotide _j_ with that of nucleotide _i_ for each pair ( _i, j_ ). In the prediction head the concatenated representation is first linearly projected to an embedding dimension of 64. This is followed by two bottlenecked ResNet-2D blocks and a convolution layer, all with 64 kernels of size 3 and followed by instance normalization and ReLU activation. The output matrix represents pairing probability logits for nucleotide pairs, with binary cross-entropy loss calculated only for elements above the main diagonal due to the symmetry of secondary structures. To train the model, we use AdamW optimizer with weight decay 0.01. To prevent the model from overfitting, we regularize both the language model and the prediction head with dropout rate of 0.1. Fine-tuning involved a gradual unfreezing method, starting with training the prediction head for the first three epochs, then unfreezing three additional layers every three epochs over a total of 60 epochs with a batch size of 4, and a learning rate decreasing from 10 _[−]_[4] to 10 _[−]_[5] . A greedy algorithm was used to convert base pairing probabilities into secondary structures, prioritizing 

> 6 `https://www.lbgi.fr/spliceator/?source=download` 

> 7 `https://git.unistra.fr/nscalzitti/spliceator/-/tree/master/Data/Benchmarks?ref_ type=heads` 

> 8 `https://github.com/bioinformatics-sannio/ncrna-deep/tree/master/datasets/ Rfam-novel` 

18 

bioRxiv preprint doi: https://doi.org/10.1101/2024.11.28.625345; this version posted November 29, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

the highest probabilities and excluding conflicting pairs, avoiding non-canonical pairings and sharp hairpin loops ( _|i − j| <_ 4). The classification threshold was tuned on the validation set to balance the pairing ratio. 

**Translation efficiency and expression level prediction** Since translation efficiency and expression level prediction are sequence-level regression tasks, we take the mean pooling of the output of the transformer model as sequence representation and add a two-layer MLP with a hidden dimension of 512 as the prediction head. Mean square error (MSE) is then used as the loss for both tasks. We fully fine-tune the model using AdamW with a peak learning rate of 1e-5 and weight decay of 0.01. The dropout probability is set to 0.1. For the Muscle dataset, the batch size is set to 8 while for the PC3 and HEK datasets, the batch size is set to 32. We train the model for 30 epochs and select the best checkpoint based on the validation score. To make results comparable with UTR-LM[7], we use 10-fold cross-validation for each cell line on both translation efficiency prediction and expression level prediction tasks. 

**Mean ribosome load prediction** Predicting mean ribosome load is also a regression task performed at the sequence level. The prediction head comprises a linear projection into 256 dimensions and nine ResNet-1D blocks. Each block includes two convolution layers with 256 kernels of size 3, followed by instance normalization and an ELU activation function. The model is also regularized with dropout at rate 0.1. The MRL targets were standardized using the mean and standard deviation of the training MRL values. The model underwent fine-tuning for 60 epochs. During the first 3 epochs, only the prediction head was trained. The learning rate, similar to that used in RNA secondary structure prediction, started at 10 _[−]_[4] and linearly decreased to 10 _[−]_[5] over the first 5000 training steps before remaining constant. The batch size for the training process was set to 64. We train the model with AdamW optimizer for this task as well. 

**Protein abundance and transcript abundance prediction** To adapt our model to the CDS domain, we continue to pre-train our model on 9 million CDS sequences released by CaLM [8]. We trained our model for 13,000 steps with a peak learning rate of 5e-5 and a mask ratio 0.25. For both tasks, we take the mean pooling of the transformer’s output as sequence representation and add a two-layer MLP with a hidden dimension of 512 as the prediction head. Mean square error (MSE) is used as the loss. Following CaLM, we perform 5-fold cross-validation on each organism dataset. We use LoRA fine-tuning with rank=32 and alpha=64. The trainable parameters amount to 9 million, which constitutes 0.58% of the total size of the pre-trained model. We use AdamW with a weight decay of 0.01. Both the hidden layer and LoRA dropout probabilities are set to 0.1. The batch size is set to 16. We train the model for 15 epochs and select the best checkpoint based on the validation score. For the protein abundance prediction task, we convert the label _y_ to natural logarithm space by using _log_ (1 + _y_ ). The peak learning rate is set to 3e-4 for both tasks. Since the sequences on each organism are generally long, we truncate each sequence to 1,024 nucleotides as input. 

**Cross-species splice site prediction** For this sequence-level binary classification task, we take the `[CLS]` embedding from the output of the transformer as sequence representation and add a three-layer MLP with hidden dimensions of 512 and 128 as the prediction head. Cross-entropy loss is used as the loss. We use LoRA fine-tuning with rank=32 and alpha=64. The trainable parameters amount to 9.6 million, which constitutes 0.59% of the total size of the pre-trained model. We train the model using AdamW with a peak learning rate of 2.5e-4 and weight decay of 0.01. The batch size is set to 32. Both the hidden layer and LoRA dropout probabilities are set to 0.1. We train the model for 10 epochs and select the best checkpoint based on the validation score. 

**Non-coding RNA family classification** For this sequence-level classification task, we take the mean pooling of the output of the transformer as sequence representation and add a two-layer MLP with a hidden dimension of 512 as the prediction head. Cross-entropy loss is used as the loss. We use LoRA fine-tuning with rank=16 and alpha=32. The trainable parameters amount to 5 million, which constitutes 0.33% of the total size of the pre-trained model. We train the model using AdamW with a peak learning rate of 4e-4 and weight decay of 0.01. The batch size is set to 64. Both the hidden layer and LoRA dropout probabilities are set to 0.1. We train the model for 15 epochs and select the best checkpoint based on the validation score. 

19 

bioRxiv preprint doi: https://doi.org/10.1101/2024.11.28.625345; this version posted November 29, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

**RNA modification site prediction** For this sequence-level multi-label classification task, we take the `[CLS]` embedding from the output of the transformer as sequence representation and add a two-layer MLP with a hidden dimension of 512 as the prediction head. Binary cross-entropy loss is computed for each modification site at the same time. We use LoRA fine-tuning with rank=16 and alpha=32. We train the model using AdamW with a peak learning rate of 4e-4 and weight decay of 0.01. The batch size is set to 64. Both the hidden layer and LoRA dropout probabilities are set to 0.1. We train the model for 10 epochs and select the best checkpoint based on the validation score. 

## **C RNA inverse folding** 

RNA inverse folding, also referred to as structure-conditioned RNA design, aims to generate RNA sequences that fold into a predefined 3D structure [23, 58]. It is an inverse task of RNA structure prediction which aims to predict the structure based on a given sequence [62]. In RNA inverse folding, the challenge lies in identifying sequences that can reliably adopt the desired structure [63, 51]. In particular, we focus on designing sequences with known RNA backbone structure [23, 63]. This task is vital for synthetic biology and nanotechnology applications [64], where specific RNA structures are needed to perform essential biological functions, such as acting as molecular switches [65], facilitating biochemical interactions [66], or serving as scaffolds for molecular assemblies [67]. 

The complexity of RNA inverse folding stems from the intricate relationship between RNA sequence and structure. RNA molecules exhibit a high degree of structural variability, and even small changes in sequence can lead to significantly different folding patterns [63]. Therefore, the challenge for computational models is to identify sequences that thermodynamically favor the target structure while avoiding undesired or alternative configurations. This task requires advanced algorithms capable of optimizing sequences based on both stability and specificity. Recent advances in computational modeling, particularly those leveraging deep generative models, have significantly improved the accessibility and effectiveness of RNA inverse folding approaches [23, 63, 51]. 

## **C.1 Method** 

Building on a state-of-the-art method gRNAde [23], we demonstrate how AIDO.RNA can be used to enhance RNA inverse folding performance. We conduct two separate experiments to showcase the capabilities of AIDO.RNA: one focusing on adaptation with conditional diffusion and the other on zero-shot generation. In the diffusion-adapted model, AIDO.RNA is fine-tuned for the inverse folding task, while in the zero-shot setting, we evaluate its refinement capabilities without any adaptation. 

## **C.1.1 Masked diffusion for RNA sequence generation** 

We aim to approximate a data distribution _q_ ( _x_ ) by training a diffusion model, by first iteratively adding noise to a sample _x_ 0 _∼ q_ ( _x_ ) for _T_ discrete steps (forward process) that results in a sample with entire noise _xT_ ; and then training a model, parameterized by _θ_ , to denoise _xT_ iteratively to retrieve the original signal _x_ 0 (reverse process). For continuous signals, such as image or audio, at any time step _t ∈_ [0 _, T_ ], the sample _xt_ can be assumed as a linear combination of the original signal _x_ 0 and Gaussian noise _ϵ ∼N_ (0 _,_ 1) as follows: 

**==> picture [262 x 13] intentionally omitted <==**

where _π_ ( _t_ ) _∈_ [0 _,_ 1] is a monotonically decreasing function of _t_ [68]. The model learns a marginal distribution _pθ_ ( _xt−_ 1 _|xt_ ), which aims to approximate the true transition probability _q_ ( _xt−_ 1 _|xt, x_ 0) of estimating a less noisy variant _xt−_ 1 given a relatively more noisy variant _xt_ . Assume we have _xt_ = _x_ 0, _π_ ( _t_ ) = 1 at _t_ = 0, and _xt_ = _xT_ = _ϵ ∼N_ (0 _,_ 1), _π_ ( _t_ ) = 0 at _t_ = _T_ . For discrete signals like RNA sequence, however, it is infeasible to represent _xT_ as a sample from standard normal distribution. To address this issue, we represent _xT_ by _absorbing state_ [69, 56] that contain no data-specific signal, analogous to pure Gaussian noise. Following [69], we use the `[MASK]` token as the absorbing state. 

**Training objective** We adopt the formulation proposed by [56] as our masked diffusion model training objective. It is a negative evidence lower bound on log likelihood (NELBO) [69] and can be decoupled into three disjoint objectives for reconstruction _Jrecon_ , diffusion _Jdiff_ , and prior _Jprior_ . 

20 

bioRxiv preprint doi: https://doi.org/10.1101/2024.11.28.625345; this version posted November 29, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

As derived by [69, 56, 57], for diffusion directly on data samples _x_ , it is possible to show that _Jrecon_ = 0 _, Jprior_ = 0. Given this, NELBO for discrete times step _T_ can be simplified as follows: 

**==> picture [359 x 24] intentionally omitted <==**

where _U_ [1 _, T_ ] is a uniform distribution integers between 1 and _T_ , and _⟨xt−_ 1 _, x_ 0 _⟩_ computes the similarity between _xt−_ 1 and _x_ 0. In our experiment, we use cross-entropy loss between _x_ 0 and _xt−_ 1, _LCE_ ( _x_ 0 _, xt−_ 1), for _−_ log _⟨xt−_ 1 _, x_ 0 _⟩_ . As shown in [70], we can get a tighter bound on _J[<T >]_ with higher number of diffusion steps T. When _T →∞_ , Equation 2 becomes follows: 

**==> picture [348 x 24] intentionally omitted <==**

where _π_ (0) = 1. Note that for _T →∞_ , _π_ ( _t −_ 1) _→ π_ ( _t_ ), i.e., the change in _π_ ( _t_ ) at any time _t_ should be infinitesimal. Besides, we have _π_ ( _t −_ 1) _− π_ ( _t_ ) _>_ 0 since _π_ ( _t_ ) is monotonically decreasing. With _T →∞_ , we can represent this change with the negative time-derivative of _π_ ( _t_ ) at time _t_ , _−[dπ] dt_[(] _[t]_[)] = _−π[′]_ ( _t_ ). This leads to the continuous-time likelihood bound as follows: 

**==> picture [337 x 24] intentionally omitted <==**

As shown by [56], the choice of _π_ ( _t_ ) has insignificant effect on the overall performance of the training algorithm. We adopt _π_ ( _t_ ) = 1 _− T[t]_[;] _[ ∀][t][ ∈]_[[1] _[,][ ∞]_[)][ as our noise schedule for its simplicity and efficiency.] This further simplifies Equation 4 as follows: 

**==> picture [316 x 22] intentionally omitted <==**

**Intuition behind the objective function** Note that the loss computed on any sample _xt_ is now inversely proportional to _t_ . Intuitively, if _t_ is large, _xt_ is more noisy and hence it can potentially lead to many varieties of reconstructed samples _x_ ˆ from _q_ ( _x_ ), i.e., all of them can be valid. However, with _LCE_ ( _x_ 0 _, xt_ ) loss we are always pushing the _xt_ to be more similar to _x_ 0, i.e., encouraging less diversity in generation, which is only expected if _xt_ is already very similar to _x_ 0 (when _t_ is smaller). To address this conflict, the loss _LCE_ ( _x_ 0 _, xt_ ) is down-weighted by the factor[1] _t_[.] 

## **C.1.2 Adaptation with conditional diffusion** 

For a given 3D RNA structure, we begin by taking the predicted sequence and structural embedding by gRNAde, _S_ 0 and _e[st]_ , respectively. We then mask out _T[t]_[(where] _[ t][ ∼U]_[[1] _[, T]_[]][) portion of] _[ S]_[0][, that] produces _xt_ , which can be assumed as a noisy variant of the expected RNA sequence. We then pass _xt_ through AIDO.RNA’s encoder that produces sequence embedding _e[seq] t_ . Then _e[st]_ and _e[seq] t_ are processed by an adaptor module [71, 72], which in our design is a multi-head self-attention layer [19] with bottleneck [73], that generates a new estimate of the RNA sequence _xt−_ 1. Note that here the AIDO.RNA and the adaptor combined work as the estimated transition function _pθ_ ( _xt−_ 1 _|xt_ ) we discussed in the previous section. During training, we optimize the diffusion objective in Equation 5, where _x_ 0 is the ground truth sequence. After training, we can generate sequences starting from the initial estimate _S_ 0 and structural embedding _e[str]_ provided by gRNAde, and applying masking to the top _M_ least confident tokens in _S_ 0 (based on predicted class probabilites of the tokens), resulting in a masked sequence _xt_ . We then iteratively denoise this sequence over several steps to obtain _x_ ˆ0, our final estimate. 

## **C.1.3 Zero-shot generation** 

This method is utilizes the generation approach in the conditional diffusion discussed above; however, it operates entirely in a zero-shot manner. This means we utilize our pre-trained AIDO.RNA without any fine-tuning or the implementation of an adaptor module. Specifically, we begin with the initial estimate _S_ 0 generated by gRNAde. Subsequently, we apply a masking technique to the top _M_ least confident tokens in _S_ 0, resulting in a masked sequence _xt_ . Following this, we iteratively denoise the 

21 

bioRxiv preprint doi: https://doi.org/10.1101/2024.11.28.625345; this version posted November 29, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

sequence over several steps, gradually refining it until we arrive at _x_ ˆ0, which serves as our generated sequence. Please note that, unlike the diffusion-adaption settings, here we utilize the full AIDO.RNA architecture (i.e., both the AIDO.RNA’s encoder and its masked language modeling prediction head). This approach ensures that we can leverage the pre-trained capabilities of AIDO.RNA effectively while maintaining simplicity in the process. 

## **C.2 Results** 

**==> picture [396 x 166] intentionally omitted <==**

Figure 4: **Generated sequence by our inverse folding framework leads to similar structures.** Here we show the ground truth distogram (distances between base-pairs) of the given RNA 3D structure (PDB ID: 3B58) and the predicted distogram (by RhoFold) of two sequences generated by our framework. **Top row:** At the very left, we show the true structure of the RNA. The second image shows the ground truth distogram. The third image from the left (labeled as `gen1` ) show the predicted distogram of RNA sequences generated by our framework, conditioned on the true structure, with low sampling temperature (temp=0.1). Note that sampling temperature controls how much randomness we allow for the generation (see [23] for details). We can see that, even though this distogram is a bit different from the ground truth, it shows structural similarity in several regions. We have marked a region of interest with rectangle for demonstration. The right-most image in the top row shows how the structure (represented as distrogram, denoted at `gen2` ) changes when we allow more randomness in sampling, by introducing high sampling temperature (temp=1.5) [68, 69]. As expected, compared to the ground truth and `gen1` , the structural details are lost to a great extent in `gen2` as we allow more randomness. However, it is interesting to see that some structural properties are still preserved, for instance, the region within the marked rectangle. **Bottom row:** We annotate the pair of segments corresponding to the region of interest we discussed above. These segments seem to have contact in 3D space even for the sequence generated with high temperature ( `gen2` ). 

22 

bioRxiv preprint doi: https://doi.org/10.1101/2024.11.28.625345; this version posted November 29, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

Table 21: Inverse folding performance comparison on 14 RNA structures of interest identified by Das _et al._ [59]. All of these 14 RNAs belong to the test set. The results by gRNAde [23] were produced by the model checkpoint provided in the official github repository (source: `https://github.com/ chaitjo/geometric-rna-design` , checkpoint file name `gRNAde_ARv1_1state_all.h5` . Last accessed: Sept 25, 2024). 

|PDB ID|Description|gRNAde|gRNAde +|
|---|---|---|---|
||||AIDO.RNA-cDiffusion|
|1CSL|RRE high affnity site|50.0|53.846|
|1ET4|Vitamin B12 binding RNA aptamer|42.857|45.714|
|1F27|Biotin-binding RNA pseudoknot|50.0|44.444|
|1L2X|Viral RNA pseudoknot|59.259|62.963|
|1LNT|RNA internal loop of SRP|65.0|60.0|
|1Q9A|Sarcin/ricin domain from E.coli 23S rRNA|88.889|92.593|
|4FE5|Guanine riboswitch aptamer|41.791|46.269|
|1X9C|All-RNA hairpin ribozyme|40.0|48.333|
|1XPE|HIV-1 B RNA dimerization initiation site|60.87|65.217|
|2GCS|Pre-cleavage state of glmS ribozyme|45.902|47.541|
|2GDI|Thiamine pyrophosphate-specifc riboswitch|58.974|60.256|
|20EU|Junctionless hairpin ribozyme|38.095|33.333|
|2R8S|Tetrahymena ribozyme P4-P6 domain|70.886|68.987|
|354D|LoopE from E. coli 5S rRNA|60.0|65.0|
||Average|55.18|56.74|



## **D AIDO.RNA captures structure information through self-supervised pre-training** 

Self-supervised pre-training is a powerful tool to infer conditional dependencies, which can be probed and cataloged through _in silico_ mutagenesis. To assess conditional dependencies, we implement the dependency mapping strategy in [74], 

**==> picture [280 x 31] intentionally omitted <==**

where _n_ is a length _ei,j_ are the "pixel" values of the dependency map, _L_ DNA sequence, and oddsˆ are the odds inferred by the pre-trained RNA Foundation. _k_ and _q_ are the key and query nucleotides, 

**==> picture [397 x 162] intentionally omitted <==**

Figure 5: Comparing dependency mapping [74] with AIDO.RNA and RiNALMo for identifying tRNA secondary structure. 

23 

bioRxiv preprint doi: https://doi.org/10.1101/2024.11.28.625345; this version posted November 29, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

While _in silico_ mutagenesis studies normally require _O_ ( _L_[2] ) inferences using a supervised model such as Enformer [75] to compute all pairwise interactions, self-supervised models infer the probability of all key mutations under a given query mutation at once, allowing us to compute this dependency mapping with only _O_ ( _L_ ) inferences. 

## **E Related work** 

Table 22 provides an overview of the literature on pre-training RNA foundation models. These models predominantly use an encoder-only transformer architecture and employ masking language modeling (MLM) as the pre-training objective. The key distinctions among these models are the pre-training dataset and model size. In comparison, our AIDO.RNA is the largest RNA foundation model up-to-date and it is pre-trained on ncRNA sequences from RNAcentral. 

Table 22: Related work of RNA foundation models. 

|**FM**|**Architecture**|**Model size**|**Pre-training dataset**|**Tokenization**|**Pre-training objective**|
|---|---|---|---|---|---|
|RNABERT[11]|encoder-only<br>transformer|<10M|RNAcentral (76,237 human-derived small<br>ncRNA sequences) & Rfam alignment|base|MLM(15%) + others|
|RNA-FM[12]|encoder-only<br>transformer|100M|RNAcentral v19(23M ncRNA sequences)|base|MLM(15%)|
|RNA-MSM[13]|MSA<br>transformer|_∼_200M|Rfam v14.7|base|MLM(20%)|
|Uni-RNA[9]|encoder-only<br>transformer|_≤_400M|RNAcentral & nt & Genome Warehouse<br>(1B potential RNA sequences)|base|MLM|
|SpliceBERT[14]|encoder-only<br>transformer|20M|2M pre-mRNA sequences from<br>UCSC genome browser|base|MLM (15%)|
|CodonBERT[15]|encoder-only<br>transformer|_∼_100M|NCBI (10M mRNA coding sequences)|codon|MLM(15%) + others|
|3UTRBERT[16]|encoder-only<br>transformer|_∼_100M|86k 3’UTRs curated from<br>GRCh38.p13, Release 40|k-mer|MLM (15%)|
|UTR-LM[7]|encoder-only<br>transformer|<10M|Ensembl & eGFP & mCherry & Cao<br>(700K 5’UTRs)|base|MLM + others|
|ATOM-1[17]|encoder-decoder<br>transformer|unknown|chemical mapping data|base|unknown|
|RiNALMo[10]|encoder-only<br>transformer|650M|RNAcentral & Rfam & nt & Ensembl<br>(36M unique ncRNA sequences)|base|MLM|
|CaLM[8]|encoder-only<br>transformer|86M|European Nucleotide Archive<br>(9M cDNA sequences)|codon|MLM (25%)|
|RNAErnie[18]|encoder-only<br>transformer|_∼_100M|RNAcentral<br>(23M ncRNA sequences)|base|MLM(15%) + others|
|AIDO.RNA (ours)|encoder-only<br>transformer|1.6B|RNAcentral v24.0<br>(42M ncRNA sequences)|base|MLM (15%)|



## **F Pre-training AIDO.RNA-1B on a vast number of noisy RNA sequences** 

**MARS50** To pre-train the 1B model, we use genomic sequences from the MARS database, which contains 1.7 billion nucleotide sequences from various biological databases [60]. The sequences are aligned to a standardized DNA alphabet and undergo filtering and clustering steps. Extremely long and short sequences (exceeding 4,096 bases or below 10 bases) are excluded. We perform a two-step clustering approach using the MMseqs2 algorithm [25]. The first step clusters sequences with at least 90% identity and 80% overlap with the longest sequence in each cluster, resulting in the MARS90 dataset. In the second step, sequences with at least 50% identity and 80% overlap with the longest sequence are clustered, yielding the refined MARS50 dataset. MARS50 comprises 886 million sequences, totaling 344 billion bases, with an average length of 389 bases. Finally, the dataset is randomly split, with 0.2% allocated for validation and another 0.2% for testing purposes. 

**Pre-training** We pre-train the AIDO.RNA-1B model, which consists of 1 billion parameters, using the MARS50 dataset. This model has 36 layers, 32 attention heads, and a hidden size of 1,536. The other architecture hyperparameters are the same as our 1.6B model. During pre-training, we train the model for 145k steps, employing MLM loss with a mask ratio of 15%. We use AdamW optimizer with a peak learning rate of 1.5e-4 and a weight decay of 0.02. 

24 

bioRxiv preprint doi: https://doi.org/10.1101/2024.11.28.625345; this version posted November 29, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

## **G AIDO.RNA-650M: our reproduction of RiNALMo** 

Before our work, the largest RNA foundation model available was RiNALMo [10], which consisted of 650 million parameters. It was pre-trained using 36 million ncRNA sequences collected from the RNAcentral database, Rfam, nt, and Ensembl. It achieved SOTA results on RNA secondary structure prediction. Given its impressive performance on downstream tasks, we set out to pre-train a 650M RNA foundation model using almost the same architecture and training setting as RiNALMo before training our 1.6B model. Since RiNALMo does not release its pre-training data, we use the ncRNA sequences from RNAcentral version 24.0 as described in Section 2, which contains all the ncRNA sequences used in RiNALMo’s pre-training in theory. For model comparison, we fine-tune our 650M model and RiNALMo on RNA secondary structure prediction, translation efficiency prediction, and expression level prediction datasets using the same prediction head and training settings. Table 23 shows the results of our AIDO.RNA-650M and RiNALMo. On all 8 datasets from the three tasks, our model achieves similar results as RiNALMo. These results demonstrate that we successfully reproduce RiNALMo, showing the effectiveness of pre-training on a high-quality ncRNA sequence database. 

Table 23: Comparsion of downstream task performance between AIDO.RNA-650M and RiNALMo [10]. 

|10].|||||
|---|---|---|---|---|
|Task|Dataset|Metric|RiNALMo|AIDO.RNA-650M (ours)|
|Secondary structure|bpRNA TS0<br>Archive-II|F1-score<br>F1-score|0.772<br>0.720|**0.778**<br>**0.743**|
||Muscle|Spearman CC|**0.711**|0.697|
|Translation effciency|PC3|Spearman CC|0.698|**0.699**|
||HEK|Spearman CC|0.661|**0.664**|
||Muscle|Spearman CC|**0.698**|0.688|
|Expression level|PC3|Spearman CC|0.672|**0.683**|
||HEK|Spearman CC|0.697|**0.707**|



## **H Data and code availability** 

We have developed the `ModelGenerator` package to reproduce, apply, and extend the results in this manuscript `https://github.com/genbio-ai/ModelGenerator` . Pre-trained models and downstream datasets are also available on Hugging Face at `https://huggingface.co/genbio-ai` . 

25 

