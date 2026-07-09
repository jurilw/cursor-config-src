The Thirty-Ninth AAAI Conference on Artificial Intelligence (AAAI-25) 

## **Bridging Sequence-Structure Alignment in RNA Foundation Models** 

## **Heng Yang**[1] **, Renzhi Chen**[2] **, Ke Li**[1*] 

> 1 Department of Computer Science, University of Exeter, EX4 4QF, Exeter, UK 

2 Qiyuan Lab, Beijing, China 

_{_ hy345, k.li _}_ @exeter.ac.uk, _{_ chengrenzhi1989 _}_ @gmail.com 

## **Abstract** 

The alignment between RNA sequences and structures in foundation models (FMs) has yet to be thoroughly investigated. Existing FMs have struggled to establish sequencestructure alignment, hindering the free flow of genomic information between RNA sequences and structures. In this study, we introduce OmniGenome, an RNA FM trained to align RNA sequences with respect to secondary structures based on structure-contextualised modelling. The alignment enables free and bidirectional mappings between sequences and structures by utilising the flexible RNA modelling paradigm that supports versatile input and output modalities, i.e., sequence and/or structure as input/output. We implement RNA design and zero-shot secondary structure prediction as case studies to evaluate the Seq2Str and Str2Seq mapping capacity of OmniGenome. Results on the EternaV2 benchmark show that OmniGenome solved 74% of puzzles, whereas existing FMs only solved up to 3% of the puzzles due to the oversight of sequence-structure alignment. We leverage four comprehensive _in-silico_ genome modelling benchmarks to evaluate performance across a diverse set of genome downstream tasks, where the results show that OmniGenome achieves state-of-the-art performance on RNA and DNA benchmarks, even without any training on DNA genomes. 

**Code** — https://github.com/yangheng95/OmniGenBench **Datasets** — https://huggingface.co/spaces/yangheng/ OmniGenomeLeaderboard/tree/main/benchmarks **Extended version** — https://arxiv.org/abs/2407.11242 

## **1 Introduction** 

RNA is a critical type of molecule that encodes a vast array of biological regulatory elements that orchestrate crucial aspects of plant growth, development, and adaptation to environmental stresses. To decipher the genomic code in RNA and manipulate RNA engineering and design, current research mainly uses bioinformatics in solving RNA genomeoriented challenges. Recent advancements in large-scale pre-trained foundation models (FMs) have demonstrated their unprecedented potential to back up existing genome analysis, as FMs are capable of learning and predicting the complex ‘genomic language’ (Nguyen et al. 2023) hidden in 

*Corresponding Author Copyright © 2025, Association for the Advancement of Artificial Intelligence (www.aaai.org). All rights reserved. 

genome encoding processes. Existing FMs have been widely employed as basic sequence feature extractors to improve the performance of diverse genome analysis tasks, such as secondary structure prediction (Tan et al. 2017; Danaee et al. 2018; Mathews 2019; Kalvari et al. 2021), degradation rate prediction (Yaish and Orenstein 2022; Wayment-Steele et al. 2022), and mRNA vaccine design (Corbett et al. 2020; Runge et al. 2023). In RNA, it is intriguing that the functionality and stability are intertwined with its complex structures in molecular biology (Ganser et al. 2019). However, the role of the structure as a second ‘genomic language’ to interact with sequences and solve various RNA downstream tasks has been largely ignored. 

**Sequence-Structure Alignment in GFMs** We define alignment between sequences and secondary structures[1] as the bidirectional information flows. Current FMs have been struggling to establish an alignment between RNA nucleotide sequences and their folded structures, thus impeding bidirectional genomic information flows. There has been a deep scientific challenge to align RNA sequences with structures because it is not deterministic to predict sequences from structures and vice versa. In other words, an identical sequence may be folded into different sub-optimal structures because the folding patterns of RNA sequences depend on various _in-vivo_ factors (Tinoco Jr and Bustamante 1999). Further, a structure can be folded from different sequences composed of variational combinations of nucleotide bases. The oversight of such alignment in existing FMs causes outstanding issues in understanding and leveraging RNA structures, such as mRNA design. For example, recent state-ofthe-art RNA FMs, RNA-FM (Chen et al. 2022) and RNAMSM (Zhang et al. 2024), only solved 3 out of 100 puzzles in _in-silico_ RNA design (Lee et al. 2014). This is because they fail to decipher corresponding sequences based on structures to guide RNA design. 

To address the above two problems, we propose sequencestructure alignment in RNA FMs, which leverages the largescale annotations of sequences and structures to build reliable structure to sequence (Str2Seq) and sequence to structure (Seq2Str) mappings, leading to an _aligned_ FM dubbed OmniGenome. The sequence-structure alignment 

> 1In this paper, all structures are referred to as the secondary structures. 

21929 

enables genomic information to freely flow between sequences and structures by introducing a flexible RNA modelling paradigm that supports versatile inputs and outputs modalities, i.e., sequence and/or structure as input/output. The sequence-structure alignment enables genomics information to freely flow between sequences and structures by introducing a flexible RNA modelling paradigm that supports versatile inputs and outputs modalities, i.e., sequence and/or structure as input/output. Furthermore, the sequencestructure alignment is designed to be architecture-agnostic and genome-agnostic. That is to say, it can be easily transferred to large-scale models with new architecture and different genome types like DNA. 

**Str2Seq Mapping** RNA structure serves as a vital input in most of the RNA genome analysis tasks. To induce the ability of Str2Seq mapping in genomic FMs, we formulate a structure-contextualised RNA sequence reconstruction task, which stems from the representation of RNA secondary structures in texts composed of dots and brackets. We first concatenate sequence-structure pairs as inputs and then mask a small portion of nucleotide bases in the sequence. Then, we pre-train OmniGenome to reconstruct the masked nucleotide bases given the structure contexts. This simple but effective formulation of Str2Seq mapping realises structure input awareness in genomics FM pre-training and provides substantial compatibility for structure-contextualised tasks, which has been verified in our RNA design benchmark. 

**Seq2Str Mapping** On the other hand, Seq2Str mapping, such as end-to-end secondary structure prediction (SSP) (Sato, Akiyama, and Sakakibara 2021; Fu et al. 2022), is another critical aspect of achieving the alignment. We generalise end-to-end structure pre-training (Yan, Hamilton, and Blanchette 2022) to OmniGenome pre-training. This large-scale structure pre-training on diversified genomes supervises OmniGenome to perform Seq2Str mapping. The problem of structure pre-training lies in RNA structure annotation scarcity, which leads to biased structure predictions (Chen et al. 2020) and barriers the structure prediction robustness on small datasets. To conduct Seq2Str mapping, tremendous secondary structure annotations are required to avoid data bias. A feasible solution to RNA structure pre-training is leveraging the plausible structures calculated based on the minimum free energy. In this paper, we leverage the popular ViennaRNA (Lorenz et al. 2011) to serve our purpose, ‘computing’ the structures for millions of RNA sequences and perform structure pre-training in OmniGenome. 

**Evaluations and Results** To validate the effectiveness of OmniGenome, we designed four large-scale genome benchmarks with diverse genomics tasks. The first one is the RNA genomics benchmark (RGB) compiled in the study, which contains diverse challenging genomics understanding tasks that benefit from the sequence-structure alignment, such as degradation rate prediction. The second benchmark is the plant genomics benchmark (PGB) (Mendoza-Revilla et al. 2023) which contains millions of DNA sequences to 

evaluate the DNA sequence understanding tasks. In particular, we want to use this benchmark to evaluate the generalisability of OmniGenome among diversified species and genomes. The overall performance of OmniGenome (up to 186M parameters) on both two benchmarks consistently outperforms existing genomics FMs with up to 35% improvement, even compared with Agro-NT (Mendoza-Revilla et al. 2023) which contains 1 billion parameters. The last two benchmarks, available in the Appendix[2] , are the genomics benchmark (GB) (Greˇsov´a et al. 2023) and genomics understanding evaluation (GUE) (Zhou et al. 2023), which serve as two additional DNA benchmarks to evaluate generalisability on non-plant genome modelling. 

In addition, we also conduct zero-shot Seq2Str and Str2Seq prediction experiments to verify the performance of sequence-structure alignment. As revealed in the experiments in Sections 3.4 and 3.4, OmniGenome achieves up to a 74 _._ 85% macro-F1 score in zero-shot Seq2Str prediction, i.e., secondary structure prediction, outperforming finetuned FMs and bioinformatics methods like ViennaRNA. In terms of Str2Seq prediction performance, we evaluate the performance of OmniGenome in the _in-silico_ RNA design task. We solved 74% of complex puzzles of the EternaV2 benchmark (Lee et al. 2014), while state-of-the-art FMs such as RNA-MSM and RNA-FM only solved up to 3%. Besides, OmniGenome only takes less than one hour to solve most of the puzzles, while most RNA design methods need to take up to 24 hours to solve even a single puzzle. 

**Open-source Toolkit and Tutorials** Open science is always the golden standard to promote this rising area of FM for genome modelling, which unfortunately lacks relevant high-quality resources such as code integrity, data availability, and pre-training pipeline. To address this gap, following the FAIR principles (Wilkinson et al. 2016), we developed an open-source package[3] that includes step-by-step tutorials for FM pre-training and downstream tasks fine-tuning, to name a few. It provides ready-to-use genomics benchmarks and uses the API with only a few lines of code to streamline benchmarking purposes. We believe this will be a valuable resource to make this emerging AI for the RNA community to thrive. 

## **2 Methodology** 

This section delineates the implementation details of OmniGenome including its entire pre-training workflow and downstream benchmarks. 

## **2.1 RNA Tokenization for Alignment** 

We aim to implement a fine-grained alignment between RNA sequences and structures, where each base in the sequences reflects a structural label in _{_ ‘(’, ‘)’, ‘.’ _}_ . Therefore, we propose an adapted implementation of the single nucleotide tokenization (SNT) method (Nguyen et al. 2023; Chen et al. 2023) in OmniGenome, where the whole vocabulary, _{_ ‘A’, ‘T’, ‘C’, ‘G’, ‘U’, ‘N’, ‘(’, ‘)’, ‘.’ _}_ , contains the 

2Please find the Appendix in https://arxiv.org/abs/2407.11242 

3https://github.com/yangheng95/OmniGenBench 

21930 

nucleotide-level structural labels. We illustrate our tokenization based on an example shown in the extended version. 

Our adapted SNT features bidirectional mappings between single nucleotide (SN) bases and structural labels required by sequence-structure alignment. Another reason for the adaption of SNT is that, in the realm of RNA genome modelling, the FM performance highly depends on the tokenization resolution (Nguyen et al. 2023; Chen et al. 2023). For example, the k-mers (Yang et al. 2023; Dalla-Torre et al. 2023) and BPE (Devlin et al. 2019; Zhou et al. 2023) tokenization methods combine multiple bases into tokens and embeddings, which compromise modelling resolution and thus fail to the solution of fine-grained genomic tasks like structure prediction as well as base-level degrade rate prediction. Like other encoder-only models, e..g, BERT (Devlin et al. 2019), we incorporated special tokens, e.g., ‘<mask>’, to implement masked language modelling. 

## **2.2 Pre-training Objectives** 

As discussed in Section 1, a key desideratum for SN-level genome modelling is to build the alignment between RNA sequences with corresponding secondary structures. Bearing this in mind, we formulate two pre-training objectives, i.e., _L_ Str2Seq and _L_ Seq2Str, for Str2Seq and Seq2Str predictions, respectively. Besides, we aggregate these two objectives with the masked RNA language modelling objective MRLM to pre-train OmniGenome as follows: 

**==> picture [235 x 11] intentionally omitted <==**

where _λ_ is the _ℓ_ 2 regularisation weight and _θ_ represents the parameters of OmniGenome. The following paragraphs explain the design principles of each objective function used in equation (1). 

- _L_ Str2Seq is designed to enable OmniGenome to predict bases given structure-contextualised sequences with partially masked bases. This objective aims at Str2Seq tasks and teaches OmniGenome to interpret structure information and infer the masked sequences. To achieve this objective, we mask 15% of the bases and structure tokens, encouraging the model to infer masked bases (i.e., _{_ ‘A’, ‘T’, ‘C’, ‘G’, ‘U’, ‘N’ _}_ ) and structure tokens (i.e., _{_ ‘(’, ‘)’, ‘.’ _}_ ). Specifically, _L_ Str2Seq is defined as the classic cross-entropy loss widely used in the masked language modelling: 

**==> picture [190 x 28] intentionally omitted <==**

where _m_ is the number of masked nucleotide and structure tokens, and _p_ ( _xi|x\i_ ) indicates the probability of predicting the masked nucleotide _xi_ based on its context. 

- In terms of structure-out modelling, we implement _L_ Seq2Str to enable OmniGenome for Seq2Str predictions. Instead of directly feeding the secondary structure into OmniGenome as inputs, this objective employs the RNA secondary structures as labels for supervised training. This objective is implemented as a token-level clas- 

sification, where the _L_ Seq2Str loss is defined in the following cross-entropy loss: 

**==> picture [184 x 30] intentionally omitted <==**

where _sic_ denotes the label _c_ of secondary structure at the _i_ -th position, and ˆ _sic_ is the probability predicted by a linear classifier deployed on OmniGenome. _N_ is the length of an RNA sequence and _C_ = 3 denotes the number of ‘ ’ the possible labels of structure, i.e., _{_ (’, ‘)’, ‘. _}_ . 

- The last objective, _L_ MRLM, is adapted to the conventional masked language modelling loss in NLP. It aims to improve the model’s understanding of genomic language in RNA sequences by predicting the masked or replaced 5% of nucleotide bases. The definition of _L_ MRLM is similar to that of _L_ Str2Seq which only considers the prediction of masked bases rather than randomly replaced bases. The loss function of MRLM is well-known so we omit its formula here. 

We cannot trust structure predictions (in _L_ Seq2Str) while the structures are leaked in inputs (in _L_ Str2Seq), i.e., the sequence inputs and outputs of these two objectives are exclusive. In practice, we only consider objectives either _L_ Seq2Str + _L_ MRLM or _L_ Str2Seq + _L_ MRLM for each input sequence. In the pre-training, 70% of RNA sequences are used for the first two objectives, while the remaining 30% are used for the latter two objectives. This proportion setting is concluded from our empirical experience to balance the capability of Str2Seq and Seq2Str predictions. 

## **2.3 Model Architecture** 

OmniGenome adopts the Transformer encoder architecture with bidirectional multi-head attention. We do not adopt recent architectures like Mamba (Gu and Dao 2023; Schiff et al. 2024) and Hyena (Nguyen et al. 2023) because our experiments in Table 4 and Table 5 show that these architectures are not competent at RNA genome understanding. This low performance is probably because RNA sequences are much shorter than DNA sequences in the wild. 

We designed two variants, dubbed OmniGenome[52][M] and OmniGenome[186][M] with 52 and 186 million parameters respectively. Some key model specifications are summarised in Table 1. 

To improve the reproducibility of OmniGenome, we list the pre-training settings and hyperparameters as follows. 

- The learning rate is set to 5 _×_ 10 _[−]_[5] and the weight decay is set to 0 _._ 01. 

- We use AdamW as the optimiser with hyperparameters _β_ 1 = 0 _._ 9 and _β_ 2 = 0 _._ 999. 

- We use a linear decay strategy with a warm-up period of 1 _,_ 000 steps in the learning rate scheduler. 

- The batch size is set to 2 _,_ 048. 

- No dropout is applied during pre-training, and we use the rotary position embeddings (Su et al. 2024) to further enhance the model’s scalability to long RNA sequences. 

21931 

**==> picture [505 x 113] intentionally omitted <==**

**----- Start of picture text -----**<br>
U A M U C A ( M . . ) ) U A MC U C A ( MG . . ) )<br>Str2Seq Input Reconstructed Seq/Str Pair<br>Curate Input Predict<br>U A C U C A G G U U C A ( ( ( . . . ) ) ) . . .<br>Seq2Str Input Predicted Structure<br>U A C U C M G G U U C A A<br>MLM Input x 32 Layers Unmasked Sequence<br>Embeddings Self-Attention Add & Norm Feed Forward Add & Norm Output Layers<br>**----- End of picture text -----**<br>


Figure 1: The workflow of OmniGenome pre-training. We craft the inputs for three pre-training objectives described in Section 2.2. The outputs are reconstructed sequences based on the context of structure, predicted secondary structure, and unmasked sequences, respectively. The predictions of shadowed tokens are not calculated in the objective functions. 

|OmniGenome|52M<br>186M|
|---|---|
|||
|# of Layers<br>Embedding dimension<br>Intermediate dimension<br>|16<br>32<br>480<br>720<br>2_,_400<br>2_,_560<br><br>|
|# of heads<br># of parameters<br>Modelling length|24<br>30<br>52M<br>186M<br>4_,_096_∗_|



Table 1: Summary of some key model specifications of two OmniGenome variants. “ _∗_ ” means that we used a modelling length of 1024 in the pre-training, while the supports up to 4096 in downstream tasks. 

- We built a distributed training environment with 8 NVIDIA RTX 4090 GPUs, while its configuration is introduced in the Appendix. The pre-training was finished in approximately 1 and 3 weeks for OmniGenome[52][M] and OmniGenome[186][M] , respectively. 

## **2.4 Pre-training Database: OneKP** 

Recent studies (Chen et al. 2023; Zhou et al. 2023) have shown that data diversity can enhance FM performance without significantly increasing model capacity. For the OmniGenome pre-training, we collected transcriptome data from the OneKP initiative[4] (Carpenter, Leebens-Mack, and et al. 2019), which compiles large-scale RNA raw sequence database from 1 _,_ 124 plant species. The raw sequences are not available for pre-training before processing and filtering. 

We adopt the following raw sequence data curation protocol to fit pre-training. 

- To enhance training efficiency and reduce bias, we removed all duplicate sequences. 

- To tackle incomplete transcriptome data and other noises, we discard sequences shorter than 50 bases. 

- To facilitate the sequence-structure alignment training, we adopt ViennaRNA[5] to obtain the secondary structures for the sequences. 

- 4https://sites.google.com/a/ualberta.ca/onekp/ 

- 5https://github.com/ViennaRNA/ViennaRNA 

- We use “cd-hit-est” (Li and Godzik 2006) and blast (Altschul et al. 1990) tools to filter the sequences in downstream tasks with similar structures. Please refer to the experiment section for more details. 

## **2.5 Benchmark Suites** 

OmniGenome is designed as a general-purpose RNA FM that can be fine-tuned for a diverse set of downstream genomics predictive tasks. In this paper, we constructed a large-scale benchmark suite for RNA FMs. According to the category of genomes, we split the benchmark into two parts, i.e, RNA Genomic Benchmark (RGB) and Plant Genomic Benchmark (PGB). Please refer to the appendix for the benchmark details. 

## **3 Experiments** 

To evaluate the performance of OmniGenome across genome modelling, we implement experiments on diverse downstream tasks. We first evaluate the sequence-structure alignment capability of OmniGenome. Subsequently, we evaluate the overall performance of OmniGenome on two comprehensive genomic modelling benchmarks, i.e., RGB and the PGB, respectively. Finally, we include the GB and GUE in the appendix to evaluate the performance on nonplant genomes. 

## **3.1 RNA Sequence Filtering** 

The pertaining involves RNA sequences and structures prediction, we take the data and annotation leakage problem seriously. 

- To avoid structure annotation leakage of downstream benchmarks, the secondary structure predictors for all FMs were randomly initialised for fair comparisons, which means the pre-trained structure predictor of OmniGenome was not used in benchmarks, except for zero-shot SSP experiments. Please find the source codes for details. 

- To reduce sequence leakage caused by evolutionary conservative sequences across multiple species, we use the ch-hit-est tool to calculate the sequence similarity between sequences from the OneKP database and downstream tasks. We adopt the similarity threshold of 80% 

21932 

for ch-hit-est to eliminate sequences whose homogeneous sequences appeared in the OneKP database. Subsequently, we exploit the blastn tool to query potentially leaked sequences in downstream benchmark datasets and further alleviate the data leakage problem. The e-value has been set to 1 for rigorous sequence filtering. 

## **3.2 Pre-training and Evaluation Environment** 

The pre-training of OmniGenome was conducted on a dedicated Linux computation node, equipped with 8 NVIDIA RTX 4090 GPUs. For distributed model training, we employed version 4 _._ 37 _._ 1 of the Transformers library alongside version 0 _._ 26 _._ 1 of the Accelerate library. Our implementation framework of choice for OmniGenome was PyTorch, specifically version 2 _._ 0 _._ 0. The ViennaRNA version is 2 _._ 6 _._ 4 in our experiments. While some existing code was adapted for the modules within OmniGenome, the majority of the codebase, such as genomic sequences preprocessing, model pre-training, objective functions, and experiments, was meticulously crafted from scratch. 

## **3.3 Comparison Baselines** 

Apart from OmniGenome, we implement a plus variant, i.e., OmniGenome+. In the context of OmniGenome+, we assume the structure annotation from ViennaRNA is always available for enhancing the model based on structurecontextualised modelling. In SSP tasks, we can also use the ViennaRNA’s structure annotations as contexts to improve downstream SSP performance. Please refer to the Appendix for brief introductions of these FMs. 

We can compare OmniGenome with the following RNA and DNA FMs shown in the Appendix as baselines to help evaluate the performance of OmniGenome. We are aware that some FMs are also developed for RNA, such as UniRNA (Wang et al. 2023), 5UTR-LM (Chu et al. 2024), etc. However, we cannot compare OmniGenome with them because their source codes are very hard to work with in our efforts or not publicly available. 

## **3.4 Sequence-Structure Alignment Evaluation** 

In this section, we verify the sequence-structure alignment capability based on two experiments, i.e., Str2Seq prediction and zero-shot Seq2Str prediction via SSP and RNA design tasks, respectively. Overall, the results in Table 2 and Table 3 provide reliable evaluations of the FMs’ capabilities in sequence-structure alignment. This underscores OmniGenome’s efficacy in enabling genomic information to freely flow between structures and sequences. 

**RNA Design (Str2Seq) Evaluation** we demonstrate the Str2Seq prediction capability of OmniGenome based on RNA design. We employed the Eterna (Lee et al. 2014) V2 benchmark, which consists of 100 specified secondary structures. This task aims to design RNA sequences based on reference structures. We develop a genetic algorithm (GA) which exploits masked nucleotide modelling (a.k.a., masked language modelling) to find plausible RNA sequences that solve RNA design puzzles. The implementation details can be found in the Appendix. In the GA, the population size 

|**Model**|**Token.**|**EternaV2**|**(Acc)**|
|---|---|---|---|
|RNAInverse|—|30||
|3UTRBERT|k-mers|0||
|DNABERT2|BPE|0||
|SpliceBERT|SNT|3||
|RNA-MSM|SNT|2||
|RNA-FM|SNT|3||
|OmniGenome52M+|SNT|71||
|OmniGenome186M+|SNT|**74**||



Table 2: Performance on the EternaV2 RNA design benchmark. The best accuracy is in **bold** face. “Token.” indicates the tokenization method. 

|Model|**Zero-shot SSP (F1)**<br>**Archive2**<br>**bpRNA**<br>**Stralign**|
|---|---|
|ViennaRNA|73_._99<br>65_._04<br>74_._09|
|OmniGenome52M<br>OmniGenome186M<br>OmniGenome52M+<br>OmniGenome186M+|69_._93<br>65_._85<br>74_._71<br>74_._38<br>66_._19<br>74_._91<br>73_._58<br>65_._95<br>75_._16<br>**74**_._**72**<br>**66**_._**37**<br>**75**_._**80**|



Table 3: Performance in zero-shot SSP. The results are based on zero-shot inferences without any fine-tuning or domain adaptation. “Stralign” denotes the RNAStralign dataset. 

is set at 1000, with 100 iterations, and the mutation rate for each base is 0 _._ 5. The evaluation metric is accuracy following existing works which indicates the number of puzzles solved by FMs. The experimental results are available in Table 2. 

We include a popular baseline of RNAInverse and select recent DNA and RNA FMs which support masked language modelling. We exclude HyenaDNA in this experiment because it does not support masked nucleotide prediction. It is observed from Table 2 that RNAInverse solved 30 of the RNA design puzzles, indicating a promising capability in RNA design. The FMs, such as 3UTRBERT and DNABERT2 fail in RNA design because they cannot handle SN-level modelling. Meanwhile, RNA-MSM, RNA-FM and SpliceBERT demonstrated trivial proficiency in RNA design, solving 2 to 3 puzzles. This observation suggests these FMs cannot precisely predict the bases without any Str2Seq prediction ability. With the help of Str2Seq, i.e., structure-contextualised sequence reconstruction, OmniGenome[52][M] + and OmniGenome[186][M] + significantly outperformed other FMs with 71 and 74 puzzles solved, respectively, underscoring the significance of Str2Seq in sequence-structure alignment. Besides, we expect an increase in performance with sufficient computational budgets and the findings provide crucial evidence of the significance of Str2Seq for RNA sequence design. 

**Zero-shot SSP (Seq2Str) Evaluation** This subsection evaluates both Seq2Str and Str2Seq prediction in sequence- 

21933 

|**Model**|**PolyA LncRNA Chrom Acc Prom Str Term Str Splice Gene Exp Enhancer**|
|---|---|
||F1<br>F1<br>F1<br>RMSE<br>RMSE<br>F1<br>RMSE<br>F1|
|DNABERT2<br>HyenaDNA<br>Caduceus<br>NT-V2<br>Agro-NT<br>SpliceBERT<br>3UTRBERT<br>RNA-BERT<br>RNA-MSM<br>RNA-FM|41_._35<br>72_._55<br>61_._49<br>0_._99<br>0_._24<br>45_._34<br>14_._78<br>36_._40<br>83_._11<br>58_._21<br>52_._20<br>0_._88<br>0_._26<br>90_._28<br>14_._79<br>66_._17<br>70_._89<br>68_._40<br>64_._53<br>0_._91<br>0_._26<br>78_._51<br>14_._72<br>60_._83<br>71_._26<br>73_._08<br>65_._71<br>0_._81<br>0_._27<br>95_._05<br>14_._79<br>73_._89<br>78_._89<br>67_._24<br>63_._27<br>0_._94<br>0_._78<br>88_._45<br>15_._56<br>62_._83<br>65_._23<br>71_._88<br>63_._62<br>0_._75<br>0_._22<br>96_._45<br>14_._70<br>69_._71<br>76_._48<br>70_._75<br>63_._71<br>1_._04<br>0_._36<br>94_._44<br>14_._87<br>71_._67<br>78_._54<br>61_._99<br>48_._94<br>1_._81<br>0_._38<br>94_._45<br>14_._89<br>57_._61<br>84_._25<br>67_._49<br>53_._52<br>1_._28<br>0_._28<br>95_._49<br>14_._87<br>61_._45<br>84_._94<br>68_._75<br>54_._92<br>0_._95<br>0_._27<br>95_._95<br>14_._83<br>57_._14|
|OmniGenome52M<br>OmniGenome186M|85_._47<br>75_._71<br>64_._23<br>0_._67<br>0_._21<br>97_._40<br>14_._76<br>68_._31<br>86_._87<br>77_._53<br>66_._88<br>0_._65<br>0_._19<br>98_._15<br>14_._76<br>72_._45|
|OmniGenome52M+<br>87_._05<br>76_._23<br>65_._41<br>0_._65<br>0_._20<br>97_._70<br>14_._76<br>70_._71<br>OmniGenome186M+ **87**_._**55**<br>**77**_._**96**<br>**67**_._**69**<br>**0**_._**59**<br>**0**_._**18**<br>**98**_._**41**<br>**14**_._**71**<br>**79**_._**77**||



Table 4: Performance of OmniGenome and baseline FMs on PGB. “PolyA” stands for Polyadenylation, “Chrom Acc” for Chromatin Accessibility, “Prom Str” for Promoter Strength, “Term Str” for Terminator Strength, “Splice” for Splice Site, “Gene Exp” for Gene Expression, and “Enh Reg” for Enhancer Region. Results for OmniGenome[186][M] + are excluded due to the time-intensive nature of the experiments. 

structure alignment. The evaluation of Seq2Str is based on zero-shot SSP. We use OmniGenome and OmniGenome+ without fine-tuning to predict the secondary structures of sequences from the testing datasets and measure the macro-F1 score, where better structure prediction performance indicates a stronger capability for Seq2Str prediction. The experimental results are available in Table 3. 

The results in Table 3 indicate that OmniGenome FMs mirrored the zero-shot secondary structure prediction (i.e., Seq2Str) performance of ViennaRNA. Moreover, OmniGenome[52][M] + and OmniGenome[186][M] + outperform OmniGenome FMs based on structure contexts from ViennaRNA. Given the ablation of structure contexts, OmniGenome[186][M] also achieves performance comparable with ViennaRNA on the Archive2, bpRNA and RNAStralign datasets. Besides, we found that OmniGenome+ generally obtains better performance on a wide genome downstream tasks owing to the structure awareness, and random or noise structure contexts have no obvious effects on the structure prediction. We cannot compare with other FMs in the zeroshot SSP experiments, because existing FMs were not pertained for secondary structure prediction. 

## **3.5 Results on RGB** 

The results in Table 5 demonstrate the performance of OmniGenome and its generalizability across various fine-grained RNA downstream tasks. It is observed that OmniGenome models achieve better results than both RNA and DNA FM baselines, including Agro-NT and DNABERT2, which contain hundreds of millions of parameters. This is because the existing FMs usually adopt k-mers or BPE tokenization that cannot handle SN resolution tasks, e.g., single nucleotide mutation detection and re- 

pair, and structure prediction. Because of the Seq2Str pretraining, OmniGenome and OmniGenome+ models exhibit strong results in secondary structure prediction, underscoring OmniGenome’s capabilities in SN-level RNA sequence understanding and manipulation. 

## **3.6 Results on PGB** 

The PGB is a plant-oriented genomic benchmark. Although the benchmark datasets in PGB are DNA-based tasks, we can still evaluate the performance of OmniGenome and its generalizability on multi-modal (i.e., DNA and RNA) genomic tasks. The results in Table 4 reveal substantial variability in the performance of different FMs, where OmniGenome[52][M] outperformed other baseline models across most tasks, particularly in tasks like Polyadenylation, Splice Site, and Enhancer Region classification, where they achieved the highest F1 scores. This suggests that OmniGenome’s architecture is particularly adept at handling complex genomic sequences. In comparison, existing FMs, e.g., NT-V2 and Agro-NT, showed lower performance with more parameters than OmniGenome. Besides, the performance of OmniGenome[52][M] + suggests that the structure context can further enhance the performance of genomic modelling. Overall, OmniGenome models achieve stateof-the-art performance on both benchmarks, especially for OmniGenome+ variants. The results underscore the importance of sequence-structure alignment in achieving complex genomic modelling tasks. 

## **4 Related Works** 

Biological sequence modelling, including DNA, RNA, and protein, has attracted attention in recent years. Protein modelling, e.g., AlphaFold (Jumper et al. 2021; Evans et al. 

21934 

|**Model**|**mRNA**<br>**SNMD**<br>**SNMR**<br>**Archive2**<br>**Stralign**<br>**bpRNA**|
|---|---|
||RMSE<br>AUC<br>F1<br>F1<br>F1<br>F1|
|ViennaRNA<br>MXFold2<br>Ufold|N.A.<br>N.A.<br>N.A.<br>73_._99<br>74_._09<br>65_._03<br>N.A.<br>N.A.<br>N.A.<br>90_._09<br>97_._01<br>64_._99<br>N.A.<br>N.A.<br>N.A.<br>89_._78<br>95_._76<br>78_._38|
|DNABERT2<br>HyenaDNA<br>Caduceus<br>NT-V2<br>Agro-NT<br>SpliceBERT<br>3UTRBERT<br>RNABERT<br>RNA-MSM<br>RNA-FM|0_._8158<br>49_._94<br>15_._86<br>55_._73<br>64_._09<br>33_._77<br>0_._8056<br>53_._32<br>39_._80<br>71_._18<br>91_._24<br>57_._43<br>0_._8026<br>57_._01<br>39_._59<br>74_._37<br>92_._28<br>59_._76<br>0_._7826<br>50_._49<br>26_._01<br>68_._36<br>83_._18<br>56_._95<br>0_._7830<br>49_._99<br>26_._38<br>62_._81<br>72_._54<br>46_._87<br>0_._7340<br>58_._11<br>46_._44<br>79_._89<br>93_._81<br>71_._59<br>0_._7772<br>50_._02<br>24_._01<br>68_._62<br>88_._55<br>57_._90<br>0_._8087<br>51_._32<br>29_._14<br>24_._66<br>83_._68<br>47_._96<br>0_._7321<br>57_._86<br>45_._22<br>68_._72<br>91_._15<br>64_._44<br>0_._7297<br>59_._02<br>42_._21<br>82_._55<br>95_._07<br>78_._16|
|OmniGenome52M<br>OmniGenome186M<br>OmniGenome52M+<br>OmniGenome186M+|0_._7191<br>62_._44<br>49_._91<br>88_._48<br>97_._46<br>80_._51<br>0_._7164<br>63_._81<br>50_._80<br>90_._32<br>97_._82<br>83_._09<br>0_._7174<br>63_._11<br>51_._21<br>88_._58<br>97_._33<br>81_._29<br>**0**_._**7121**<br>**64**_._**13**<br>**52**_._**44**<br>**91**_._**89**<br>**98**_._**21**<br>**83**_._**18**|



Table 5: The performance of OmniGenome and baseline models on the RGB, with results averaged based on five random seeds. “N.A.” means not available for predictive tasks. 

2021; Abramson et al. 2024) and ESM (Lin et al. 2022), has been studied for many years compared to DNA and RNA modelling. However, the RNA foundation model development has been struggling because the data scale and quality of RNA sequences are limited. Nevertheless, the RNA secondary structures are expensive to verify via in vivo experiments, leading to a grad challenge in the past to model the alignment between RNA sequences and structures. 

Current RNA FMs focused on sequence-to-structure mapping, e.g., end-to-end secondary structure prediction. However, to the best of our knowledge, the sequencestructure alignment in RNA genome modelling has yet been investigated in the literature. There have been some preliminary works, such as scBERT (Yang et al. 2022), RNABERT (Akiyama and Sakakibara 2022), RNAFM (Chen et al. 2022), RNA-MSM (Zhang et al. 2023), and RNAErnie (Wang et al. 2024), to name a few. However, these methods have only trained the FMs on a limited-scale database, as RNA sequences are generally expensive to obtain. Some FMs focus on specific types of RNA sequences, such as coding sequences (CDS) (Hallee, Rafailidis, and Gleghorn 2023), 5’ untranslated regions (5’UTR) (Chu et al. 2024), 3’ untranslated regions (3’UTR) (Yang et al. 2023), or precursor mRNA sequences (Chen et al. 2023), thus limiting the models’ ability to capture the diversity of RNA sequences. Uni-RNA (Wang et al. 2023) has been reported to achieve good performance, however, it is not open-sourced and cannot be compared in the experiments. 

In short, the existing RNA FMs neglect the significance of sequence-structure alignment in RNA genome modelling, while the 5UTR-LM (Chu et al. 2024) adopts the secondary structure prediction as a pre-training objective to achieve 

Seq2Str prediction in pre-training. However, these FMs are not available for Str2Seq mapping and suffer from limited model and data scales that fail to uncover the comprehensive efficacy of sequence-structure alignment on a wide set of genomic tasks. ERNIE-RNA (Yin et al. 2024) feeds the RNA structure along with the sequence into the model and improves the downstream tasks. However, it also ignores the significance of Str2Seq prediction capability. In a nutshell, existing FMs fail to achieve sequence-structure alignment without exception. 

## **5 Conclusion** 

We introduced OmniGenome to tackle the challenge of sequence-structure alignment in genome modelling, which bridges the gap between sequence and structural information and improves the reliability of genome analysis. Experimental results on four comprehensive in-silico RNA and DNA benchmarks demonstrate that OmniGenome outperforms existing FMs across diversified downstream tasks, e.g., up to 98% F1 score for SSP and 74% accuracy of RNA design. The superior performance highlights the potential of sequence-structure alignment in the field of genomics. 

## **Acknowledgements** 

This work was supported in part by the UKRI Future Leaders Fellowship under Grant MR/S017062/1 and MR/X011135/1; in part by NSFC under Grant 62376056 and 62076056; in part by the Royal Society under Grant IES/R2/212077; in part by the EPSRC under Grant 2404317; in part by the Kan Tong Po Fellowship (KTP _\_ R1 _\_ 231017); and in part by the Amazon Research Award and Alan Turing Fellowship. 

21935 

## **References** 

Abramson, J.; Adler, J.; Dunger, J.; Evans, R.; Green, T.; Pritzel, A.; Ronneberger, O.; Willmore, L.; Ballard, A. J.; Bambrick, J.; et al. 2024. Accurate structure prediction of biomolecular interactions with AlphaFold 3. _Nature_ , 1–3. Akiyama, M.; and Sakakibara, Y. 2022. Informative RNA base embedding for RNA structural alignment and clustering by deep representation learning. _NAR genomics and bioinformatics_ , 4(1): lqac012. 

Altschul, S. F.; Gish, W.; Miller, W.; Myers, E. W.; and Lipman, D. J. 1990. Basic local alignment search tool. _Journal of molecular biology_ , 215(3): 403–410. 

Carpenter, E. J.; Leebens-Mack, J. H.; and et al., M. S. B. 2019. One thousand plant transcriptomes and the phylogenomics of green plants. _Nature_ , 574(7780): 679–685. 

Chen, J.; Hu, Z.; Sun, S.; Tan, Q.; Wang, Y.; Yu, Q.; Zong, L.; Hong, L.; Xiao, J.; Shen, T.; et al. 2022. Interpretable RNA foundation model from unannotated data for highly accurate RNA structure and function predictions. _bioRxiv_ , 2022–08. 

Chen, K.; Zhou, Y.; Ding, M.; Wang, Y.; Ren, Z.; and Yang, Y. 2023. Self-supervised learning on millions of pre-mRNA sequences improves sequence-based RNA splicing prediction. _bioRxiv_ , 2023–01. 

Chen, X.; Li, Y.; Umarov, R.; Gao, X.; and Song, L. 2020. RNA Secondary Structure Prediction By Learning Unrolled Algorithms. In _International Conference on Learning Representations_ . 

Chu, Y.; Yu, D.; Li, Y.; Huang, K.; Shen, Y.; Cong, L.; Zhang, J.; and Wang, M. 2024. A 5’ UTR language model for decoding untranslated regions of mRNA and function predictions. _Nature Machine Intelligence_ , 1–12. 

Corbett, K. S.; Edwards, D. K.; Leist, S. R.; Abiona, O. M.; Boyoglu-Barnum, S.; Gillespie, R. A.; Himansu, S.; Sch¨afer, A.; Ziwawo, C. T.; DiPiazza, A. T.; et al. 2020. SARS-CoV2 mRNA vaccine design enabled by prototype pathogen preparedness. _Nature_ , 586(7830): 567–571. 

Dalla-Torre, H.; Gonzalez, L.; Mendoza-Revilla, J.; Carranza, N. L.; Grzywaczewski, A. H.; Oteri, F.; Dallago, C.; Trop, E.; de Almeida, B. P.; Sirelkhatim, H.; et al. 2023. The nucleotide transformer: Building and evaluating robust foundation models for human genomics. _bioRxiv_ , 2023–01. 

Danaee, P.; Rouches, M.; Wiley, M.; Deng, D.; Huang, L.; and Hendrix, D. 2018. bpRNA: large-scale automated annotation and analysis of RNA secondary structure. _Nucleic acids research_ , 46(11): 5381–5394. 

Devlin, J.; Chang, M.; Lee, K.; and Toutanova, K. 2019. BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding. In _NAACL-HLT (1)_ , 4171–4186. Association for Computational Linguistics. 

Evans, R.; O’Neill, M.; Pritzel, A.; Antropova, N.; Senior, A.; Green, T.; Z´ıdek,[ˇ] A.; Bates, R.; Blackwell, S.; Yim, J.; Ronneberger, O.; Bodenstein, S.; Zielinski, M.; Bridgland, A.; Potapenko, A.; Cowie, A.; Tunyasuvunakool, K.; Jain, R.; Clancy, E.; Kohli, P.; Jumper, J.; and Hassabis, D. 2021. Protein complex prediction with AlphaFoldMultimer. _bioRxiv_ . 

Fu, L.; Cao, Y.; Wu, J.; Peng, Q.; Nie, Q.; and Xie, X. 2022. UFold: fast and accurate RNA secondary structure prediction with deep learning. _Nucleic acids research_ , 50(3): e14– e14. 

Ganser, L. R.; Kelly, M. L.; Herschlag, D.; and Al-Hashimi, H. M. 2019. The roles of structural dynamics in the cellular functions of RNAs. _Nature reviews Molecular cell biology_ , 20(8): 474–489. 

Greˇsov´a, K.; Martinek, V.; Cech´ak,[ˇ] D.; Simeˇcek,[ˇ] P.; and Alexiou, P. 2023. Genomic benchmarks: a collection of datasets for genomic sequence classification. _BMC Genomic Data_ , 24(1): 25. 

Gu, A.; and Dao, T. 2023. Mamba: Linear-time sequence modeling with selective state spaces. _arXiv preprint arXiv:2312.00752_ . 

Hallee, L.; Rafailidis, N.; and Gleghorn, J. P. 2023. cdsBERT-Extending Protein Language Models with Codon Awareness. _bioRxiv_ . 

Jumper, J.; Evans, R.; Pritzel, A.; Green, T.; Figurnov, M.; Ronneberger, O.; Tunyasuvunakool, K.; Bates, R.; Z´ıdek,[ˇ] A.; Potapenko, A.; Bridgland, A.; Meyer, C.; Kohl, S. A. A.; Ballard, A. J.; Cowie, A.; Romera-Paredes, B.; Nikolov, S.; Jain, R.; Adler, J.; Back, T.; Petersen, S.; Reiman, D.; Clancy, E.; Zielinski, M.; Steinegger, M.; Pacholska, M.; Berghammer, T.; Bodenstein, S.; Silver, D.; Vinyals, O.; Senior, A. W.; Kavukcuoglu, K.; Kohli, P.; and Hassabis, D. 2021. Highly accurate protein structure prediction with AlphaFold. _Nature_ , 596(7873): 583–589. 

Kalvari, I.; Nawrocki, E. P.; Ontiveros-Palacios, N.; Argasinska, J.; Lamkiewicz, K.; Marz, M.; Griffiths-Jones, S.; Toffano-Nioche, C.; Gautheret, D.; Weinberg, Z.; et al. 2021. Rfam 14: expanded coverage of metagenomic, viral and microRNA families. _Nucleic Acids Research_ , 49(D1): D192– D200. 

Lee, J.; Kladwang, W.; Lee, M.; Cantu, D.; Azizyan, M.; Kim, H.; Limpaecher, A.; Gaikwad, S.; Yoon, S.; Treuille, A.; et al. 2014. RNA design rules from a massive open laboratory. _Proceedings of the National Academy of Sciences_ , 111(6): 2122–2127. 

Li, W.; and Godzik, A. 2006. Cd-hit: a fast program for clustering and comparing large sets of protein or nucleotide sequences. _Bioinformatics_ , 22(13): 1658–1659. 

Lin, Z.; Akin, H.; Rao, R.; Hie, B.; Zhu, Z.; Lu, W.; dos Santos Costa, A.; Fazel-Zarandi, M.; Sercu, T.; Candido, S.; et al. 2022. Language models of protein sequences at the scale of evolution enable accurate structure prediction. _BioRxiv_ , 2022: 500902. 

Lorenz, R.; Bernhart, S. H.; H¨oner zu Siederdissen, C.; Tafer, H.; Flamm, C.; Stadler, P. F.; and Hofacker, I. L. 2011. ViennaRNA Package 2.0. _Algorithms for molecular biology_ , 6: 1–14. 

Mathews, D. H. 2019. How to benchmark RNA secondary structure prediction accuracy. _Methods_ , 162: 60–67. 

Mendoza-Revilla, J.; Trop, E.; Gonzalez, L.; Roller, M.; Dalla-Torre, H.; de Almeida, B. P.; Richard, G.; Caton, J.; 

21936 

Lopez Carranza, N.; Skwark, M.; et al. 2023. A Foundational Large Language Model for Edible Plant Genomes. _bioRxiv_ , 2023–10. 

Nguyen, E.; Poli, M.; Faizi, M.; Thomas, A. W.; BirchSykes, C.; Wornow, M.; Patel, A.; Rabideau, C. M.; Massaroli, S.; Bengio, Y.; Ermon, S.; Baccus, S. A.; and R´e, C. 2023. HyenaDNA: Long-Range Genomic Sequence Modeling at Single Nucleotide Resolution. _CoRR_ , abs/2306.15794. 

Runge, F.; Franke, J. K.; Fertmann, D.; Backofen, R.; and Hutter, F. 2023. Partial RNA Design. _bioRxiv_ . 

Sato, K.; Akiyama, M.; and Sakakibara, Y. 2021. RNA secondary structure prediction using deep learning with thermodynamic integration. _Nature communications_ , 12(1): 941. 

Schiff, Y.; Kao, C.-H.; Gokaslan, A.; Dao, T.; Gu, A.; and Kuleshov, V. 2024. Caduceus: Bi-directional equivariant long-range dna sequence modeling. _arXiv preprint arXiv:2403.03234_ . 

Su, J.; Ahmed, M. H. M.; Lu, Y.; Pan, S.; Bo, W.; and Liu, Y. 2024. RoFormer: Enhanced transformer with Rotary Position Embedding. _Neurocomputing_ , 568: 127063. 

interpretable deep representation learning. _bioRxiv_ , 2023– 09. 

Yin, W.; Zhang, Z.; He, L.; Jiang, R.; Zhang, S.; Liu, G.; Zhang, X.; Qin, T.; and Xie, Z. 2024. ERNIE-RNA: An RNA Language Model with Structure-enhanced Representations. _bioRxiv_ , 2024–03. 

Zhang, Y.; Ge, F.; Li, F.; Yang, X.; Song, J.; and Yu, D.-J. 2023. Prediction of multiple types of RNA modifications via biological language model. _IEEE/ACM Transactions on Computational Biology and Bioinformatics_ . 

Zhang, Y.; Lang, M.; Jiang, J.; Gao, Z.; Xu, F.; Litfin, T.; Chen, K.; Singh, J.; Huang, X.; Song, G.; et al. 2024. Multiple sequence alignment-based RNA language model and its application to structural inference. _Nucleic Acids Research_ , 52(1): e3–e3. 

Zhou, Z.; Ji, Y.; Li, W.; Dutta, P.; Davuluri, R. V.; and Liu, H. 2023. DNABERT-2: Efficient Foundation Model and Benchmark For Multi-Species Genome. _CoRR_ , abs/2306.15006. 

Tan, Z.; Fu, Y.; Sharma, G.; and Mathews, D. H. 2017. TurboFold II: RNA structural alignment and secondary structure prediction informed by multiple homologs. _Nucleic acids research_ , 45(20): 11570–11581. 

Tinoco Jr, I.; and Bustamante, C. 1999. How RNA folds. _Journal of molecular biology_ , 293(2): 271–281. 

Wang, N.; Bian, J.; Li, Y.; Li, X.; Mumtaz, S.; Kong, L.; and Xiong, H. 2024. Multi-purpose RNA language modelling with motif-aware pretraining and type-guided fine-tuning. _Nature Machine Intelligence_ , 1–10. 

Wang, X.; Gu, R.; Chen, Z.; Li, Y.; Ji, X.; Ke, G.; and Wen, H. 2023. UNI-RNA: universal pre-trained models revolutionize RNA research. _bioRxiv_ , 2023–07. 

Wayment-Steele, H. K.; Kladwang, W.; Watkins, A. M.; Kim, D. S.; Tunguz, B.; Reade, W.; Demkin, M.; Romano, J.; Wellington-Oguri, R.; Nicol, J. J.; et al. 2022. Deep learning models for predicting RNA degradation via dual crowdsourcing. _Nature Machine Intelligence_ , 4(12): 1174–1184. 

Wilkinson, M. D.; Dumontier, M.; Aalbersberg, I. J.; Appleton, G.; Axton, M.; Baak, A.; Blomberg, N.; Boiten, J.-W.; da Silva Santos, L. B.; Bourne, P. E.; et al. 2016. The FAIR Guiding Principles for scientific data management and stewardship. _Scientific data_ , 3(1): 1–9. 

Yaish, O.; and Orenstein, Y. 2022. Computational modeling of mRNA degradation dynamics using deep neural networks. _Bioinformatics_ , 38(4): 1087–1101. 

Yan, Z.; Hamilton, W.; and Blanchette, M. 2022. Integrated pretraining with evolutionary information to improve RNA secondary structure prediction. _bioRxiv_ , 2022–01. 

Yang, F.; Wang, W.; Wang, F.; Fang, Y.; Tang, D.; Huang, J.; Lu, H.; and Yao, J. 2022. scBERT as a large-scale pretrained deep language model for cell type annotation of single-cell RNA-seq data. _Nat. Mac. Intell._ , 4(10): 852–866. 

Yang, Y.; Li, G.; Pang, K.; Cao, W.; Li, X.; and Zhang, Z. 2023. Deciphering 3’UTR mediated gene regulation using 

21937 

