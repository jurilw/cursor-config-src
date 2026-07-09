## **Model Decides How to Tokenize: Adaptive DNA Sequence Tokenization with MxDNA** 

**Lifeng Qiao**[1] _[,]_[2] _[∗]_ **, Peng Ye**[1] _[,]_[3] _[†]_ **, Yuchen Ren**[1] _[,]_[4] **, Weiqiang Bai**[1] **, Chaoqi Liang**[1] **, Xinzhu Ma**[1] _[,]_[3] , **Nanqing Dong**[1] , **Wanli Ouyang**[1] _[,]_[3] 

1Shanghai Artificial Intelligence Laboratory, 2Shanghai Jiao Tong University 

3The Chinese University of Hong Kong, 4The University of Sydney `yepeng@pjlab.org.cn` 

## **Abstract** 

Foundation models have made significant strides in understanding the genomic language of DNA sequences. However, previous models typically adopt the tokenization methods designed for natural language, which are unsuitable for DNA sequences due to their unique characteristics. In addition, the optimal approach to tokenize DNA remains largely under-explored, and may not be intuitively understood by humans even if discovered. To address these challenges, we introduce MxDNA, a novel framework where the model autonomously learns an effective DNA tokenization strategy through gradient decent. MxDNA employs a sparse Mixture of Convolution Experts coupled with a deformable convolution to model the tokenization process, with the discontinuous, overlapping, and ambiguous nature of meaningful genomic segments explicitly considered. On Nucleotide Transformer Benchmarks and Genomic Benchmarks, MxDNA demonstrates superior performance to existing methods with less pretraining data and time, highlighting its effectiveness. Finally, we show that MxDNA learns unique tokenization strategy distinct to those of previous methods and captures genomic functionalities at a token level during self-supervised pretraining. Our MxDNA aims to provide a new perspective on DNA tokenization, potentially offering broad applications in various domains and yielding profound insights. Code is available at `https://github.com/qiaoqiaoLF/MxDNA` . 

## **1 Introduction** 

Foundation models in natural language processing (NLP) have achieved remarkable success, transforming how machines understand and generate human language [1, 2, 3]. Inspired by this success, researchers are now exploring the application of foundation models to decode the complex “language” of genomic sequences, aiming to potentially revolutionize our understanding of genomics [4, 5, 6, 7]. Tokenization, a critical initial step in NLP models, leverages human knowledge of natural language structures such as grammar and punctuation to segment text into meaningful units. However, DNA sequences present a distinct challenge: they lack natural delimiters and their “grammar” is not readily understood by humans. These challenges make the tokenization process of DNA sequences not straightforward. 

Various tokenization methods have been employed by existing foundation models to analyse DNA sequences [7, 4, 6, 5]. For example, single nucleotide tokenization [7] treats each nucleotide as an individual token, K-mer [4, 6] segments the DNA blocks of k consecutive nucleotides, and Byte-Pair 

> _∗_ Work done during an internship at Shanghai Artificial Intelligence Laboratory. 

> _†_ Corresponding Author. 

> 38th Conference on Neural Information Processing Systems (NeurIPS 2024). 

https://doi.org/10.52202/079017-2112 

66080 

**==> picture [396 x 133] intentionally omitted <==**

**----- Start of picture text -----**<br>
Simple Heuristics  Simple Heuristics  Information-theoretic<br>Ideal Genomic Tokenization<br>Natural  We proe prop······izatiozation<br>We propose learnt tokenization We propose learnt tokenization<br>Language We propose learnt tokenization Meaningful: ATCGGTCAGCTAGCTAGC<br>Single Character Character N-gram Byte-Pair Encoding<br>Discontinuous: ATC      TCAGC ‘ ‘ ‘ ‘TAGC<br>Direct DNABERT GG TAGC<br>Application HyenaDNA Nucleotide Transformer DNABERT2<br>Overlapping: ATCGGTCAGCTAGCTAGC.<br>Single Nucleotide K-mer Byte-Pair Encoding<br>ATCGGTCAGCTAGCTAGC<br>LanguageGenomic  ATCGGTCAGCTAGCTAGC ATCGGTTCGGTC······AGCTAGGCTAGC ATCGGTCAGCTAGCTAGC  ATCGGTCAGCTAGCTAGC Ambiguous: ATCGGTCAGCTAGCTAGC<br>**----- End of picture text -----**<br>


Figure 1: Evolution of tokenization and Ideal Properties. **Left:** The progression from basic tokenization methods to more sophisticated techniques, with the direct but unsuitable applications from natural language to genomic language. **Right:** the ideal tokenization properties for genomics—Meaningful, Discontinuous, Overlapping, and Ambiguous—outlined in [8], which our MxDNA aims to achieve. 

Encoding (BPE) [5] iteratively merges the most frequent pairs of existing tokens. All of these methods are borrowed directly from NLP as depicted in Fig. 1, each with its own inherent limitations. Single nucleotide tokenization, while offering high resolution for input, leads to an extremely large number of tokens, significantly increasing the complexity of the model. K-mer comes in two forms: overlapping and non-overlapping. Overlapping K-mer, despite its attempt to capture more contextual information, does not offer substantial benefits over single nucleotide approaches and can suffer from information leakage [5, 9]. Non-overlapping K-mer greatly reduces tokenized sequence length but can disrupt a potentially meaningful unit by splitting it into separate K-mers. BPE, adopted from NLP, attempts to optimize vocabulary size but often results in suboptimal segmentation that may not correspond to meaningful units [10, 11]. 

Unlike natural languages, where linguistically meaningful units such as words and sentences are almost standardized and well understood, the optimal approach to tokenize DNA remains underexplored due to the complex and varied nature of genomics. In NLP, common tokenization strategies have been validated by human knowledge, but such understanding does not extend to DNA. Consequently, rather than relying manually crafted tokenization rules, it may be better to trust a neural network to learn and determine the most effective tokenization strategy for genomic sequences. Additionally, recent research suggests that biologically meaningful protein tokens can be discontinuous, overlapping, and may require mapping to several tokenization possibilities [8, 12, 13], properties that are likely applicable to DNA sequences due to the genetic central dogma [14]. To handle these complexities, we can further equip our model with capabilities to manage discontinuities, overlaps, and the ambiguities of genomic sequences explicitly. 

Building on the analysis above, we introduce MxDNA (“Mx” draws from **M** ixture of **Ex** perts [15]), a novel framework designed to autonomously learn an effective DNA tokenization strategy solely through gradient decent. The core of the framework starts with a sparse Mixture of Convolution Experts that identifies and embeds basic units within DNA sequences. Unlike conventional Mixture of Experts models, which focus on scaling up the model while maintaining computational efficiency [15, 16, 17], the experts in MxDNA are uniquely designed to capture DNA basic units of varied lengths. Following this, a deformable convolution [18, 19] assembles these basic units into final tokens. Throughout the process, MxDNA is explicitly equipped to manage the inherent discontinuities, overlaps and ambiguities in genomic sequences, enabling it to handle complex biological characteristics it encounters. Furthermore, we incorporate a cross-attention mechanism to align the output resolution with the original input during pretraining on a masked language modeling task [1]. 

The proposed MxDNA demonstrates strong performance on both the Nucleotide Transformer Benchmarks [6] and the Genomic Benchmarks [20]. Despite only being pretrained on human reference genome, it still outperforms or matches previous models [7, 4, 6, 5]—some pretrained on multispecies data and for much longer duration, achieving state-of-the-art average performance and the best on 15 of the 26 individual tasks. Finally, by visualizing the learnt tokenization process, we illustrate that MxDNA learns unique tokenization strategy distinct to those of previous methods 

2 

https://doi.org/10.52202/079017-2112 

66081 

and captures genomic functionalities at a token level during self-supervised pretraining, potentially offering novel biological insights. Our contributions can be summarized as follows: 

- **Learnt Tokenization** : We highlight the unsuitability of current DNA tokenization methods directly borrowed from NLP. Based on the belief that humans may not know the best tokenization approach but a model could potentially discover it, we propose a novel approach where the model autonomously learns an effective tokenization strategy. 

- **Architectural Design** : We introduce a sparse Mixture of Convolution Experts coupled with a deformable convolution to dynamically learn tokenization, specifically designed to manage the inherent discontinuities overlaps and ambiguities in genomic sequences. Additionally, we leverage cross attention to align input and output sequence length to enable self-supervised pretraining. 

- **Empirical Results** : MxDNA demonstrates robust quantitative performance with less pretraining data compared to some existing models, achieving state-of-the-art average performance on both Nucleotide Transformer Benchmarks and Genomic Benchmarks. Furthermore, visual analysis of the tokenization behaviour and the token embedding space highlights the unique strategy and capability to capture genomic functionalities at a token level of MxDNA, potentially offering new biological insights. 

## **2 Background and Related Work** 

## **2.1 Tokenization Methods** 

Tokenization is a fundamental step in both natural language processing (NLP) and DNA sequence modelling, transforming complex texts or DNA sequences into manageable tokens. In NLP, whitespace tokenization uses spaces and punctuation as delimiters but faces out-of-vocabulary issues. Similarly, in both fields, character (or single nucleotide in DNA) tokenization provides high resolution but can lead to computational inefficiency [21, 22, 7, 23]. N-gram in NLP and K-mer in DNA analysis both use contiguous sequences of N (K) items from given inputs [24, 25, 6, 26, 4], but can disrupt meaningful units due to their fixed-length nature (non-overlapping) or lead to potential information redundancy or leakage (overlapping) [5, 9]. Byte-Pair Encoding (BPE) is employed across both domains to reduce vocabulary size by merging frequent pairs of existing tokens [27, 5]. However, it might not adequately encode more complex patterns and are unreliable for finding linguistically sound tokens [11, 10]. These rule-based methods show limitations in different aspects, and our study aim to develop a learning-based tokenization method without these limitations. 

## **2.2 DNA Foundation Models** 

Recent advancements in DNA modeling have leveraged foundation models to decode the complex language of genomes. **DNABERT** [4] pioneers the use of a BERT-like pretrained model for genomic sequence analysis, enhancing the understanding of nucleotide relationships via attention mechanisms. **Nucleotide Transformer** [6] offers a comprehensive analysis of foundation models pretrained on DNA sequences, with model sizes reaching up to 2.5 billion parameters and pretraining data drawn from the 1000G[28] human genomes and 850 various species. **DNABERT2** [5] introduces an enhanced genome foundation model, utilizing an efficient BPE tokenizer and techniques to address input length constraints, resulting in reduced time and memory consumption while improving performance. **HyenaDNA** [7] introduces a genomic foundation model capable of handling context with 1 million tokens at single nucleotide resolution, enabling the first exploration of in-context learning in genomics. **DNAGPT** [26] extends the traditional GPT model by integrating tasks such as binary classification of DNA sequence order and numerical regression for predicting guanine-cytosine content, alongside developing a comprehensive token language. **Caduceus** [23] designs an architecture that leverages the long-range Mamba [29] block to support bi-directionality and reverse complementarity equivariance, addressing specific challenges in genomic analysis. Following VQVAE [30], **VQDNA** [31] employs a convolutional encoder alongside a vector-quantized codebook to model tokenization, sharing a similar motivation with us yet ultimately adopting distinct solutions. Each work offers unique insights and innovations to the filed. Our research specifically concentrate on the tokenization methods for DNA, hopefully providing our unique contributions to the filed. 

3 

https://doi.org/10.52202/079017-2112 

66082 

**3 Method** 

**==> picture [396 x 227] intentionally omitted <==**

**----- Start of picture text -----**<br>
MaskedLM<br>Pretraining<br>Downstream<br>Tokens Tokens Finetuning<br>Nucleotides Nucleotides<br>Basic Units Recognition (Sec. 3.2.1)<br>(Adaptive and Ambiguous Property)<br>A A Basic Units Assembly (Sec. 3.2.2)<br>T T (Overlapping and Discontinuous Property)<br>GGC WeightsGating  GGC Convolution Expert 2 Offset<br>T T Estimation<br>AGC Basic Units Non-Max GAC Convolution Expert 3 ATCGG ATCGG Deformable<br>CT Scoring Suppression CT Convolution  TCAGCTAGC TCAGCTAGC Convolution<br>A A Expert 4 TAGC TAGC<br>GCT Jitter Noise  U (1-ε, 1+ε) GCT Convolution  ModulationEstimation<br>A A Expert 5<br>G G<br>C C<br>Q<br>‘ ‘<br>GG ‘ GG ‘<br>TAGC TAGC‘ ATC      TCAGC TAGC TAGC‘ ATC      TCAGC<br>···<br>‘<br>GG ‘<br>‘<br>TAGC TAGC‘<br>···<br>K<br>‘ ‘ V<br>‘ ‘<br>A T C G G T C A G C T A G C T A G C A T C G G T C A G C T A G C T A G C<br>ATC      TCAGC<br>‘<br>LM<br>Cross Head<br>Attention<br>Blocks Learnt  Blocks<br>Transformer Tokenization Transformer<br>Head Task<br>**----- End of picture text -----**<br>


Figure 2: Our proposed MxDNA. **(Top) Overall pipeline of the MxDNA model:** Black arrows indicate pretraining data flow, and red arrows indicate finetuning data flow. The learnt tokenization module tokenizes single nucleotide input into learnt tokens. **(Bottom) Illustration of the learnt tokenization module:** Meaningful basic units are recognized with a linearly scoring layer and nonmaximum suppression, embedded through convolution experts (Sec. 3.2.1), and assembled into final tokens by a deformable convolution. (Sec. 3.2.2) This process ensures meaningful, discontinuous, overlapping, and ambiguous tokenization, addressing the unique properties of genomic data. 

## **3.1 Motivation** 

The concept of “correct” tokenization in genomic sequences analysis remains undefined due to the complex nature of genomics. Unlike natural languages, where linguistically meaningful units are well-understood, biological units in genomics are not limited to contiguous nucleotide or amino acid sequences. Instead, they often encompass discontinuous, overlapping, and ambiguous segments crucial for understanding biological functions [8]. Current DNA modeling practices directly borrow tokenization methods from natural language processing (NLP), such as single nucleotide tokenization, K-mer and Byte-Pair Encoding (BPE). These fixed, predefined approaches, though useful, often fail to capture the unique properties of DNA sequences, which lack explicit delimiters and consist of biologically meaningful units that defy simple segmentation. 

Recognizing these challenges, MxDNA was developed based on the belief that although an optimal tokenization schema for genomic sequences is yet to be discovered, we can explicitly equip our model with the desired tokenization properties—such as handling discontinuities, overlaps, and ambiguities, and allow it to learn and adapt its tokenization strategy all by itself. 

## **3.2 Learnt Tokenization Module** 

This section introduces our learned tokenization module, which is central to our approach. The module first identifies meaningful basic units within the input sequence, which are then assembled into tokens with discontinuous, overlapping, and ambiguous properties. Implementation details are in Appx. A.2. 

4 

https://doi.org/10.52202/079017-2112 

66083 

## **3.2.1 Basic Units Recognition** 

**Basic Units Scoring** Initially, MxDNA identifies the basic units that serve as the building blocks for tokens. It estimates the probability of the existence of various sized basic units centred at each nucleotide position by a linear gating mechanism commonly used in Mixture of Experts models. Following this, one-dimensional non-maximum suppression is applied to eliminate redundant proposals and select the most significant basic units. 

Specifically, given the input nucleotide sequence _X ∈_ R _[l][×][d]_ , where _l_ is the sequence length and _d_ is the hidden dimension, _X_ is first linearly scored to produce _S ∈_ R _[l][×][n]_ , where _n_ represents the number of experts. Training-time multiplicative jitter noise [16] is applied to introduce **ambiguity** , while ensuring deterministic inference. The jitter noise is applied by multiplying the scores with a random factor sampled uniformly between [1 _−_ 0 _._ 01 _,_ 1 + 0 _._ 01], resulting in slight perturbations to the probability distribution used for tokenization. 

Modified non-maximum suppression is then applied to _S_ , where _Sij_ indicates the presence probability of a basic unit of length _Lj_ centered at position _i_ , and _L ∈_ N _[n]_ is a predefined set of lengths. The results are tracked using an expert mask _M ∈_ N _[l]_ , where each _Mi_ is a natural integer indicating the presence of a basic unit’s center of length _Mi_ at position _i_ . 

**Basic Units Embedding** After identifying the basic units, the nucleotides within each unit are aggregated to form embeddings. Convolution kernels of corresponding sizes are applied to the center of each basic unit to capture local features. The initial scoring and gating into specific convolution experts is similar to the Mixture of Experts paradigm, with each expert being a convolutional unit focusing on a specific segment rather than a single nucleotide. Specifically, a basic unit at position _i_ of length _Lj_ = _Mi_ is processed by the convolution expert _Ej_ with kernel size _Lj_ , and weighted by softmax( _Si_ ) _j_ , aggregating the nucleotides within the unit. This transforms the original input _X ∈_ R _[l][×][d]_ into an array of basic units _U ∈_ R _[l][×][d]_ , where _k_ is the number of basic units: 

**==> picture [358 x 31] intentionally omitted <==**

Then, the unwanted entries _{i|Mi_ = 0 _}_ of _U_ are removed to keep the basic units _U ∈_ R _[k][×][d]_ only, where _k_ is the number of basic units. 

## **3.2.2 Basic Units Assembly** 

**Distal Relation Estimation** Building upon the identified basic units, the more complex genomic patterns that extend beyond simple segmentation are modelled by a one-dimensional deformable convolution. This technique uniquely accommodates the modeling of complex local geometric transformations, adaptively adjusting to the input sequence. The linkages between the distal basic units are modeled by the offsets and modulation factors of each basic unit. 

Following [18, 19], offsets ∆ _P ∈_ R _[k][×][f]_ and modulation factors ∆ _M ∈_ R _[k][×][f]_ are computed based on the basic units _U_ to model the distal relationships among them. This strategy ensures the combination of basic units is **discontinuous** , and reuses units across tokens achieve the **overlapping** property. 

**Final Tokens Embedding** Using the computed offsets and modulation factors, deformable convolution is applied to embed basic units into final tokens. The embedding process for each position incorporates deformations of the convolution kernel specified by the offsets, with the results modulated by the modulation factors. 

Specifically, a one-dimensional deformable convolution with kernel size _f_ is applied to embed these basic units into the final learnt tokens _T ∈_ R _[k][×][d]_ : 

**==> picture [291 x 27] intentionally omitted <==**

5 

https://doi.org/10.52202/079017-2112 

66084 

For a fractional location _p[′]_ = _i_ + _p_ + ∆ _p_ , bilinear interpolation is implemented as: 

**==> picture [284 x 25] intentionally omitted <==**

## **3.3 Overall Pipeline** 

The framework begins with single nucleotide input represented as _Xinput ∈_ R _[l][×][d]_ . This single nucleotide resolution input allows for fine-grained analysis of genomics from the beginning. 

Initially, _Xinput_ is processed through several transformer encoder blocks designed to extract global relationships within the sequence, producing _X ∈_ R _[l][×][d]_ . This sets the stage for effective tokenization. Following this, the learnt tokenization module transforms the nucleotide sequence _X_ into a more manageable form _T ∈_ R _[k][×][d]_ , improving the efficiency and focus of subsequent layers. The tokenized output _T_ is then passed through another series of transformer encoder blocks to further refine the token representation to _Toutput ∈_ R _[k][×][d]_ , enhancing the model’s ability to encode deeper genomic information. 

For the mask language modeling pretraining stage, the enriched nucleotide level representation _X_ serves as the query, with the refined tokenized output _Toutput_ acting as both the key and value. This setup maps the output resolution to single nucleotides, essential for reconstructing masked tokens. During the finetuning stage, the [CLS] token of _Toutput_ is used for classification by convention. 

## **4 Experiments** 

In this section, we first introduce the implementation and pretraining settings of MxDNA. Then, we evaluate MxDNA against other foundation models on Genomic Benchmarks [20] and Nucleotide Transformer Benchmarks [6]. Next, we present ablation studies on the effect of different tokenization methods and different components of MxDNA. Finally, we conduct a simple analysis on the tokenization behaviors of MxDNA. Experiment settings and results are detailed in Appx. A.4. 

## **4.1 Model Implementation & Pretraining** 

Our MxDNA is built on the architecture Nucleotide Transformer v2 100M model with 512 hidden units and 22 layers, totaling approximately 100M parameters. Specifically, the model’s learnt tokenization module includes 10 convolution experts with kernel sizes ranging from 1 to 10, along with a deformable convolution block with a kernel size of three. We integrate this module by replacing the fifth transformer block, aiming to avoid introducing additional computations. 

MxDNA is pretrained on the whole Human Reference Genome [32] on masked language modeling task [1] with 15% of the nucleotides randomly masked. An auxiliary balancing loss with a weight of 0.01 is used to prevent degradation towards a single expert, following [16]. The model undergoes training for 500k steps for main performance comparisons and 100k steps for ablations. 

## **4.2 Downstream Evaluation** 

We primarily follow the evaluation settings of HyenaDNA [7], performing evaluation on Nucleotide Transformer Benchmarks and Genomic Benchmarks. To ensure fair comparison, we fully finetune all the BERT-like DNA foundation models including Nucleotide Transformer v2 [6], DNABERT [4], DNABERT2 [5], MxDNA under same hyperparameter settings. For HyenaDNA, we utilize the hyperparameters recommended by [7, 23]. All experiments are repeated with three random seeds, and we report the average performance with sample standard deviations.[3] 

## **4.2.1 Genomic Benchmarks** 

First, we begin our evaluation on the Genomic Benchmarks [20], which consists of eight regulatory element classification tasks. For this benchmark, all BERT-like models are finetuned for 10 epochs with Top-1 accuracy reported for each dataset. 

> 3The Nucleotide Transformer and DNABERT2 are pretrained on much larger datasets than other models. 

6 

https://doi.org/10.52202/079017-2112 

66085 

Table 1: Genomic Benchmarks. Average performance across three random seeds for Nucleotide Transformer v2 100M, DNABERT, DNABERT2, HyenaDNA and MxDNA with sample standard deviations. We highlight the best values in **bold** type and underline the second best. 

|Dataset|NTv2|DNABERT|DNABERT2<br>HyenaDNA|MxDNA|
|---|---|---|---|---|
|Average|88.13 _±_0.03|87.50 _±_0.13|88.29<br>_±_0.19<br>87.17 _±_0.15|**89.13** _±_0.13|
|Mouse Enhancers<br>Coding vs Intergenomic<br>Human vs Worm<br>Human Enhancer Cohn<br>Human Enhancer Ensembl<br>Human Regulatory<br>Human OCR Ensembl<br>Human NonTATA Promoters|**83.94** _±_0.41<br>94.50 _±_0.06<br>96.88 _±_0.18<br>74.33 _±_0.40<br>92.05 _±_0.38<br>93.79<br>_±_0.12<br>78.51 _±_0.55<br>91.05 _±_0.47|81.54<br>_±_0.86<br>93.13 _±_0.05<br>96.98 _±_0.07<br>74.54 _±_0.27<br>92.18 _±_0.14<br>88.16 _±_0.09<br>**81.40** _±_0.11<br>92.06 _±_0.20|81.34 _±_0.84<br>80.99 _±_0.72<br>94.94<br>_±_0.34<br>90.74 _±_0.11<br>97.57<br>_±_0.04<br>96.53 _±_0.04<br>**75.93** _±_0.20<br>73.36 _±_0.15<br>92.31<br>_±_0.03<br>88.12 _±_0.17<br>87.94 _±_0.54<br>93.08 _±_0.22<br>80.94 _±_0.09<br>79.15 _±_0.34<br>95.34 _±_0.17<br>95.39<br>_±_0.26|80.57 _±_0.97<br>**95.28** _±_0.08<br>**97.64** _±_0.01<br>74.67<br>_±_0.09<br>**93.13** _±_0.35<br>**94.11** _±_0.08<br>81.05<br>_±_0.07<br>**96.56** _±_0.29|



Table 2: Nucleotide Transformer Benchmarks. Average performance across three random seeds for Nucleotide Transformer v2 100M, DNABERT, DNABERT2, HyenaDNA and MxDNA with sample standard deviations. We highlight the best values in **bold** type and underline the second best. 

|Dataset<br>NTv2|DNABERT|DNABERT2|HyenaDNA|MxDNA|
|---|---|---|---|---|
|Average<br>70.70 _±_0.12|68.61 _±_0.16|76.66<br>_±_0.20|75.96 _±_0.20|**78.14** _±_0.12|
|Histone Markers Avg.<br>55.22 _±_0.21|51.67 _±_0.17|65.89<br>_±_0.46|65.24 _±_0.26|**68.14** _±_0.19|
|H3<br>78.22 _±_1.15<br>H3K14ac<br>51.76 _±_0.99<br>H3K36me3<br>59.18 _±_0.53<br>H3K4me1<br>51.87 _±_1.09<br>H3K4me2<br>29.63 _±_1.68<br>H3K4me3<br>38.76 _±_1.30<br>H3K79me3<br>60.98 _±_1.06<br>H3K9ac<br>54.57 _±_0.71<br>H4<br>79.19 _±_0.49<br>H4ac<br>48.02 _±_1.40|77.41 _±_1.01<br>46.51 _±_1.83<br>50.98 _±_0.75<br>43.83 _±_0.34<br>32.38 _±_0.98<br>31.49 _±_3.40<br>60.48 _±_0.50<br>52.55 _±_0.85<br>79.60 _±_0.55<br>41.53 _±_0.24|82.31<br>_±_0.22<br>65.13 _±_1.10<br>**68.19** _±_0.82<br>56.09<br>_±_0.48<br>49.25 _±_2.06<br>57.90 _±_0.92<br>71.94<br>_±_0.44<br>64.35<br>_±_1.03<br>80.71<br>_±_0.43<br>63.03 _±_0.81|80.86 _±_0.52<br>65.96<br>_±_0.26<br>64.31 _±_0.33<br>55.04 _±_1.07<br>49.96<br>_±_0.90<br>60.92<br>_±_0.72<br>70.97 _±_0.77<br>62.57 _±_0.46<br>78.73 _±_0.66<br>63.06<br>_±_0.62|**82.78** _±_0.14<br>**68.27** _±_0.19<br>67.05<br>_±_1.05<br>56.15<br>_±_0.63<br>**55.59** _±_1.08<br>**63.68** _±_0.34<br>**74.29** _±_0.08<br>**64.78** _±_0.50<br>**81.18** _±_0.25<br>**67.65** _±_0.39|
|Regulatory Annotation Avg.<br>84.86 _±_0.01|84.83 _±_0.29|**86.16** _±_0.17|84.87 _±_0.20|**86.16** _±_0.07|
|Enhancer<br>78.16 _±_0.29<br>Enhancer Types<br>58.14 _±_1.02<br>Promoter All<br>96.23 _±_0.61<br>Promoter Non-TATA<br>96.69 _±_0.16<br>Promoter TATA<br>95.10 _±_0.24|79.13 _±_0.56<br>54.73 _±_1.24<br>97.05 _±_0.05<br>97.02 _±_0.16<br>96.22<br>_±_0.33|79.40<br>_±_0.29<br>59.84<br>_±_0.45<br>**97.37** _±_0.04<br>**97.65** _±_0.12<br>**96.55** _±_0.24|78.81 _±_0.54<br>58.36 _±_0.58<br>96.19 _±_0.14<br>96.43 _±_0.09<br>94.55 _±_0.38|**79.90** _±_0.39<br>**60.50** _±_0.59<br>97.16<br>_±_0.12<br>97.24<br>_±_0.14<br>96.01 _±_0.09|
|Splice Site Annotation Avg.<br>**98.71** _±_0.05|98.02 _±_0.09|96.69 _±_0.09|96.82 _±_0.11|98.09<br>_±_0.09|
|All<br>**98.36** _±_0.04<br>Accpetor<br>**98.69** _±_0.14<br>Donor<br>**99.09** _±_0.05|97.83 _±_0.06<br>97.81 _±_0.28<br>98.43<br>_±_0.05|95.68 _±_0.11<br>97.71 _±_0.11<br>96.67 _±_0.17|96.78 _±_0.18<br>96.52 _±_0.19<br>97.16 _±_0.16|98.14<br>_±_0.08<br>98.01<br>_±_0.13<br>98.10 _±_0.13|



As shown in Table 1, MxDNA achieves the best performance on 5 out of 8 datasets and ranks in the top-2 on 7 out o f 8 datasets. On average, MxDNA shows an improvement of 0.84 points compared to the second-best model, DNABERT2. These results demonstrate MxDNA’s robustness and effectiveness in regulatory element classification. 

## **4.2.2 Nucleotide Transformer Benchmarks** 

Next, we evaluate MxDNA on the Nucleotide Transformer Benchmarks [6], which includes 18 datasets across three task types: histone marker prediction, regulatory annotation prediction, and splice site annotation prediction. For this benchmark, the BERT-like models are finetuned for 20 epochs. Following [23], we use the Matthews Correlation Coefficient (MCC) for histone markers tasks, F1 score for regulatory and splice site annotation tasks, except accuracy for splice site all task. 

7 

https://doi.org/10.52202/079017-2112 

66086 

Table 3: Average results on Nucleotide Transformer Benchmarks and Genomic Benchmarks with different tokenization methods. We highlight the best values in **bold** type, underline the second best. 

|Method|NT Benchmarks|Genomic Benchmarks|
|---|---|---|
|Single Nucleotide (1-mer)<br>Overlapping k-mer (6-mer)<br>Non-overlapping k-mer (6-mer)<br>Byte-pair Encoding (4096 tokens)<br>MxDNA (Learnt Tokenization)|75.07<br>_±_0.26<br>74.35 _±_0.35<br>67.65 _±_0.17<br>74.96 _±_0.16<br>**77.52** _±_0.18|88.56<br>_±_0.02<br>88.55 _±_0.07<br>86.83 _±_0.06<br>87.30 _±_0.16<br>**88.89** _±_0.05|



Table 4: Average results on Nucleotide Transformer Benchmarks and Genomic Benchmarks with components added successively. We highlight the best values in **bold** type, underline the second best. 

|Method|NT Benchmarks|Genomic Benchmarks|
|---|---|---|
|Single Nucleotide Baseline<br>+ Mixture of Convolution Experts<br>+ Deformable Convolution<br>+ Jitter Noise (MxDNA)|75.07 _±_0.26<br>77.00 _±_0.05<br>77.35<br>_±_0.12<br>**77.52** _±_0.18|88.56 _±_0.02<br>88.72 _±_0.07<br>88.86<br>_±_0.18<br>**88.89** _±_0.05|



As shown in Table 2, MxDNA achieves the best performance on 10 out of 18 datasets and ranks in the top-2 on 16 out of 18 datasets. On average, MxDNA shows an improvement of 1.48 points compared to the second-best model, DNABERT2. Notably, MxDNA significantly outperforms all other models in the histone markers tasks while maintaining competitive performance in regulatory annotation and splice site annotation tasks. 

## **4.3 Ablation Studies** 

**Different Tokenization Methods:** We compare various tokenization methods by pretraining models for 100k steps using the same backbone but different tokenization methods. The results in Table 3 show that our learnt tokenization significantly outperforms traditional methods such as non-overlapping K-mer, BPE, overlapping K-mer, and single nucleotide tokenization. Among the rule-based methods, single nucleotide tokenization performs best, possibly because it doesn’t incorporate human biases and focuses solely on the raw data, though it may make it difficult to capture higher-level semantics. Conversely, non-overlapping K-mer might disrupt meaningful units, BPE might fail to segment DNA sequences meaningfully, and overlapping K-mer could suffer from information leakage. 

**Different Components:** We assess the impact of individual components by incrementally integrating each into the baseline model and pretraining them for 100k steps. Starting with a baseline of single nucleotide tokenization, we sequentially add the Mixture of Convolution Experts, the deformable convolution and jitter noise, resulting in the proposed MxDNA. The results in Table 4 show substantial performance gains from the Mixture of Convolution Experts alone, demonstrating the effectiveness of the idea which allows the model to learn tokenization autonomously rather than depending on predefined tokenization. There are also noticeable performance improvements contributed by the deformable convolution and jitter noise, showing the effectiveness of explicitly equipping the model with capabilities to handle discontinuities, overlaps and ambiguities. 

## **4.4 Analysis** 

We conduct an analysis of the tokenization behaviors of MxDNA against previous methods on both a sample and dataset level, and present a output embedding analysis at a token level. Notably, MxDNA exhibits unique tokenization strategy distinct from prior methods and is able to inherently capture and differentiate genomic functionalities at a token level during self-supervised pretraining, potentially providing new biological insights. Visualization details are in Appx A.6. 

**Sample Level** We first visualize the tokenization of a DNA sequence. For MxDNA, two individual forward passes with identical input and model yield slightly different results during training. It is 

8 

https://doi.org/10.52202/079017-2112 

66087 

**Input DNA Sequence : GAGAAGGAGCAGCCTGTGAGGTAGCGAAAATCAAGT** 

**==> picture [394 x 402] intentionally omitted <==**

**----- Start of picture text -----**<br>
Adaptive Tokenization with MxDNA Previous Rule-based Methods<br>Forward Pass Ⅰ Basic Units  Forward Pass Ⅱ Basic Units  Single Nucleotide<br>Recognition Recognition GAGAAGGAGCAGCCTGTGAGGTAGCGAAAATCAAGT<br>GAGAAGGAGCAGCCTGTGAGGTAGCGAAAATCAAGT GAGAAGGAGCAGCCTGTGAGGTAGCGAAAATCAAGT Overlapping K-mer<br>GAGAAGAGAAGGGAAGGA······AATCAAATCAAGTCAAGT<br>Basic Units  Basic Units<br>Assembly Assembly Non-overlapping K-mer<br>GAGAAGGAGCAGCCTGTGAGGTAGCGAAAATCAAGT<br>GAGAAGGAGC          TGTGAGGTAG             ATCAAGT GAGAAGG          GCCTGTGAGGTAGCGAAAATCAAGT Byte-Pair Encoding<br>AGCC          AGGTAGCGAAAATCAAGT AGCAGCCTGTGAGGTAGCGAAAATCAAGT GAGAAGGAGCAGCCTGTGAGGTAGCGAAAATCAAGT<br>AGCCTGTGAGGTAG GCCTGTGAGG  AGCGAAA<br>Figure 3: Tokenization results of MxDNA over two individual forward passes (left) compared to<br>those of traditional rule-based methods (right). A block of the same colour refers to a single token.<br>0.30 Token Length Distribution of BPE<br>0.25<br>0.20<br>0.15<br>0.10<br>0.05<br>0.00<br>1 2 3 4 5 6 7 8 9 10<br>Token Length<br>0.16 Token Length Distribution of MxDNA<br>0.14<br>0.12<br>0.10<br>0.08<br>0.06<br>0.04<br>0.02<br>0.00<br>1 2 3 4 5 6 7 8 9 10<br>Token Length<br>Histone Marker Enhancer Promoter Splice Site<br>Proportion of Tokens<br>Proportion of Tokens<br>**----- End of picture text -----**<br>


Figure 3: Tokenization results of MxDNA over two individual forward passes (left) compared to those of traditional rule-based methods (right). A block of the same colour refers to a single token. 

Figure 4: Distribution of token lengths for BPE (top) and MxDNA (bottom) across different downstream datasets, illustrating the distinct strategy of MxDNA for handling DNA tokenization. For the sake of simplicity, we regard the basic units as tokens for MxDNA. 

worth mentioning that there are usually a small number of differences between the two results, and we display the region where the tokenization outcomes are different to show the ambiguous property for illustrative purposes. For previous rule-based methods, tokenization is static and performed only once. As depicted in Fig. 3, our learnt tokenization method tokenize the DNA sequence in a way distinctly different from previous rule-based method. Moreover, the discontinuous, overlapping and ambiguous tokenization results validate our design choices to manage these properties. 

**Dataset Level** To gain more insights, we measure the distribution of token lengths across different downstream datasets for both MxDNA and BPE. For simplicity, we regard the basic units as tokens for MxDNA. BPE and MxDNA shows very distinct distribution of token lengths. As shown in Fig. 4, BPE tends to produce a bell-shaped distribution, inherently biased by its frequency-based merging rule. Conversely, MxDNA’s distribution is closer to a uniform distribution with preferences for specific lengths, reflecting its adaptive, task-oriented segmentation capabilities. Moreover, the 

9 

https://doi.org/10.52202/079017-2112 

66088 

**==> picture [396 x 248] intentionally omitted <==**

**----- Start of picture text -----**<br>
MxDNA DNABERT DNABERT2<br>HyenaDNA-tiny HyenaDNA-large NTv2-100M<br>Histone Marker Enhancer Promoter Splice Site<br>**----- End of picture text -----**<br>


Figure 5: t-SNE visualization of the output embeddings at a token level across different functional sequences of different models, demonstrating MxDNA’s unique capability to inherently capture and differentiate genomic functionalities at a token level. 

variability in token distribution across datasets might suggest that DNA sequences of different functions might possess distinct patterns and meaningful units. 

**Token Embedding Analysis** Next, we use t-SNE to visualize the pretrained output tokens in sequences with different genomic functions of different foundation models. As is shown in Fig. 4.4, without any finetuning, the token embedding distributions of MxDNA are different across sequences with different functions: the tokens of Histone Marker, Promoter and Splice Site form unique clusters. While for all other foundation models, their tokens do not form clear clusters as MxDNA does. This shows MxDNA’s superior capability to inherently capture and differentiate genomic functionalities at a token level, suggesting its robustness and specificity in representing biological sequences even before any supervised finetuning is applied. 

## **5 Conclusion** 

**Summary** We present MxDNA, a framework developed to autonomously learn effective DNA tokenization strategies solely through gradient descent. MxDNA demonstrates strong performance against existing sota models and tokenization methods across 26 diverse genomic tasks in Nucleotide Transformer Benchmarks and Genomic Benchmarks with no additional cost. We also perform an analysis of the tokenization mechanism and the token embedding space of MxDNA, showing its distinct tokenization strategy against previous methods and unique capability to capture genomic functionalities at a token level. 

**Limitations & Future Works** While MxDNA demonstrates strong quantitative performance on various downstream tasks, direct biological validation of the model’s tokenization decision remains limited. Furthermore, the evaluation on long range tasks is lacking due to quadratic cost of selfattention, although the learnt tokenization is expected to help reduce sequence length effectively and can be combined with sub-quadratic architectures [29, 33]. Future research will focus on refining MxDNA’s design to learn a better and more interpretable tokenization strategy, and testing its applicability to broader genomic analyses especially on more long range tasks. 

10 

https://doi.org/10.52202/079017-2112 

66089 

## **Acknowledgments and Disclosure of Funding** 

This work is funded in part by Shanghai Artificial Intelligence Laboratory and supported by the Beijing Super Cloud Computing Center serve platform. 

## **References** 

- [1] Jacob Devlin, Ming-Wei Chang, Kenton Lee, and Kristina Toutanova. Bert: Pre-training of deep bidirectional transformers for language understanding. _arXiv preprint arXiv:1810.04805_ , 2018. 

- [2] Tom Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared D Kaplan, Prafulla Dhariwal, Arvind Neelakantan, Pranav Shyam, Girish Sastry, Amanda Askell, et al. Language models are few-shot learners. _Advances in neural information processing systems_ , 33:1877–1901, 2020. 

- [3] Hugo Touvron, Thibaut Lavril, Gautier Izacard, Xavier Martinet, Marie-Anne Lachaux, Timothée Lacroix, Baptiste Rozière, Naman Goyal, Eric Hambro, Faisal Azhar, et al. Llama: Open and efficient foundation language models. _arXiv preprint arXiv:2302.13971_ , 2023. 

- [4] Yanrong Ji, Zhihan Zhou, Han Liu, and Ramana V Davuluri. Dnabert: pre-trained bidirectional encoder representations from transformers model for dna-language in genome. _Bioinformatics_ , 37(15):2112–2120, 2021. 

- [5] Zhihan Zhou, Yanrong Ji, Weijian Li, Pratik Dutta, Ramana Davuluri, and Han Liu. Dnabert-2: Efficient foundation model and benchmark for multi-species genome. _arXiv preprint arXiv:2306.15006_ , 2023. 

- [6] Hugo Dalla-Torre, Liam Gonzalez, Javier Mendoza-Revilla, Nicolas Lopez Carranza, Adam Henryk Grzywaczewski, Francesco Oteri, Christian Dallago, Evan Trop, Bernardo P. de Almeida, Hassan Sirelkhatim, Guillaume Richard, Marcin Skwark, Karim Beguir, Marie Lopez, and Thomas Pierrot. The nucleotide transformer: Building and evaluating robust foundation models for human genomics. _bioRxiv_ , pages 2023–01, 2023. 

- [7] Eric Nguyen, Michael Poli, Marjan Faizi, Armin Thomas, Michael Wornow, Callum Birch-Sykes, Stefano Massaroli, Aman Patel, Clayton Rabideau, Yoshua Bengio, et al. Hyenadna: Long-range genomic sequence modeling at single nucleotide resolution. _Advances in neural information processing systems_ , 36, 2024. 

- [8] Mai Ha Vu, Rahmad Akbar, Philippe A Robert, Bartlomiej Swiatczak, Geir Kjetil Sandve, Victor Greiff, and Dag Trygve Truslew Haug. Linguistically inspired roadmap for building biologically reliable protein language models. _Nature Machine Intelligence_ , 5(5):485–496, 2023. 

- [9] Chaoqi Liang, Weiqiang Bai, Lifeng Qiao, Yuchen Ren, Jianle Sun, Peng Ye, Hongliang Yan, Xinzhu Ma, Wangmeng Zuo, and Wanli Ouyang. Rethinking the bert-like pretraining for dna sequences. _arXiv preprint arXiv:2310.07644_ , 2023. 

- [10] Kaj Bostrom and Greg Durrett. Byte pair encoding is suboptimal for language model pretraining. _arXiv preprint arXiv:2004.03720_ , 2020. 

- [11] Valentin Hofmann, Janet B Pierrehumbert, and Hinrich Schütze. Superbizarre is not superb: Derivational morphology improves bert’s interpretation of complex words. _arXiv preprint arXiv:2101.00403_ , 2021. 

- [12] Philippe A Robert, Rahmad Akbar, Robert Frank, Milena Pavlovi´c, Michael Widrich, Igor Snapkov, Andrei Slabodkin, Maria Chernigovskaya, Lonneke Scheffer, Eva Smorodina, et al. Unconstrained generation of synthetic antibody–antigen structures to guide machine learning methodology for antibody specificity prediction. _Nature Computational Science_ , 2(12):845–865, 2022. 

- [13] Rahmad Akbar, Philippe A Robert, Milena Pavlovi´c, Jeliazko R Jeliazkov, Igor Snapkov, Andrei Slabodkin, Cédric R Weber, Lonneke Scheffer, Enkelejda Miho, Ingrid Hobæk Haff, et al. A compact vocabulary of paratope-epitope interactions enables predictability of antibody-antigen binding. _Cell Reports_ , 34(11), 2021. 

- [14] Francis Crick. Central dogma of molecular biology. _Nature_ , 227(5258):561–563, 1970. 

- [15] Noam Shazeer, Azalia Mirhoseini, Krzysztof Maziarz, Andy Davis, Quoc Le, Geoffrey Hinton, and Jeff Dean. Outrageously large neural networks: The sparsely-gated mixture-of-experts layer. _arXiv preprint arXiv:1701.06538_ , 2017. 

- [16] William Fedus, Barret Zoph, and Noam Shazeer. Switch transformers: Scaling to trillion parameter models with simple and efficient sparsity. _Journal of Machine Learning Research_ , 23(120):1–39, 2022. 

11 

https://doi.org/10.52202/079017-2112 

66090 

- [17] Albert Q Jiang, Alexandre Sablayrolles, Antoine Roux, Arthur Mensch, Blanche Savary, Chris Bamford, Devendra Singh Chaplot, Diego de las Casas, Emma Bou Hanna, Florian Bressand, et al. Mixtral of experts. _arXiv preprint arXiv:2401.04088_ , 2024. 

- [18] Jifeng Dai, Haozhi Qi, Yuwen Xiong, Yi Li, Guodong Zhang, Han Hu, and Yichen Wei. Deformable convolutional networks. In _Proceedings of the IEEE international conference on computer vision_ , pages 764–773, 2017. 

- [19] Xizhou Zhu, Han Hu, Stephen Lin, and Jifeng Dai. Deformable convnets v2: More deformable, better results. In _Proceedings of the IEEE/CVF conference on computer vision and pattern recognition_ , pages 9308–9316, 2019. 

- [20] Katarína Grešová, Vlastimil Martinek, David Cechák, Petr Šimeˇcek, and Panagiotis Alexiou.[ˇ] Genomic benchmarks: a collection of datasets for genomic sequence classification. _BMC Genomic Data_ , 24(1):25, 2023. 

- [21] Yoon Kim, Yacine Jernite, David Sontag, and Alexander Rush. Character-aware neural language models. In _Proceedings of the AAAI conference on artificial intelligence_ , volume 30, 2016. 

- [22] Rami Al-Rfou, Dokook Choe, Noah Constant, Mandy Guo, and Llion Jones. Character-level language modeling with deeper self-attention. In _Proceedings of the AAAI conference on artificial intelligence_ , volume 33, pages 3159–3166, 2019. 

- [23] Yair Schiff, Chia-Hsiang Kao, Aaron Gokaslan, Tri Dao, Albert Gu, and Volodymyr Kuleshov. Caduceus: Bi-directional equivariant long-range dna sequence modeling. _arXiv preprint arXiv:2403.03234_ , 2024. 

- [24] Peter F Brown, Vincent J Della Pietra, Peter V Desouza, Jennifer C Lai, and Robert L Mercer. Class-based n-gram models of natural language. _Computational linguistics_ , 18(4):467–480, 1992. 

- [25] Paul McNamee and James Mayfield. Character n-gram tokenization for european language text retrieval. _Information retrieval_ , 7:73–97, 2004. 

- [26] Daoan Zhang, Weitong Zhang, Bing He, Jianguo Zhang, Chenchen Qin, and Jianhua Yao. Dnagpt: A generalized pretrained tool for multiple dna sequence analysis tasks. _bioRxiv_ , pages 2023–07, 2023. 

- [27] Rico Sennrich, Barry Haddow, and Alexandra Birch. Neural machine translation of rare words with subword units. _arXiv preprint arXiv:1508.07909_ , 2015. 

- [28] Marta Byrska-Bishop, Uday S Evani, Xuefang Zhao, Anna O Basile, Haley J Abel, Allison A Regier, André Corvelo, Wayne E Clarke, Rajeeva Musunuri, Kshithija Nagulapalli, et al. High-coverage whole-genome sequencing of the expanded 1000 genomes project cohort including 602 trios. _Cell_ , 185(18):3426–3440, 2022. 

- [29] Albert Gu and Tri Dao. Mamba: Linear-time sequence modeling with selective state spaces. _arXiv preprint arXiv:2312.00752_ , 2023. 

- [30] Aaron Van Den Oord, Oriol Vinyals, et al. Neural discrete representation learning. _Advances in neural information processing systems_ , 30, 2017. 

- [31] Siyuan Li, Zedong Wang, Zicheng Liu, Di Wu, Cheng Tan, Jiangbin Zheng, Yufei Huang, and Stan Z Li. Vqdna: Unleashing the power of vector quantization for multi-species genomic sequence modeling. _arXiv preprint arXiv:2405.10812_ , 2024. 

- [32] Valerie A Schneider, Tina Graves-Lindsay, Kerstin Howe, Nathan Bouk, Hsiu-Chuan Chen, Paul A Kitts, Terence D Murphy, Kim D Pruitt, Françoise Thibaud-Nissen, Derek Albracht, et al. Evaluation of grch38 and de novo haploid genome assemblies demonstrates the enduring quality of the reference assembly. _Genome research_ , 27(5):849–864, 2017. 

- [33] Michael Poli, Stefano Massaroli, Eric Nguyen, Daniel Y Fu, Tri Dao, Stephen Baccus, Yoshua Bengio, Stefano Ermon, and Christopher Ré. Hyena hierarchy: Towards larger convolutional language models. In _International Conference on Machine Learning_ , pages 28043–28078. PMLR, 2023. 

- [34] Mark Chen, Alec Radford, Rewon Child, Jeffrey Wu, Heewoo Jun, David Luan, and Ilya Sutskever. Generative pretraining from pixels. In _International conference on machine learning_ , pages 1691–1703. PMLR, 2020. 

- [35] Alexey Dosovitskiy, Lucas Beyer, Alexander Kolesnikov, Dirk Weissenborn, Xiaohua Zhai, Thomas Unterthiner, Mostafa Dehghani, Matthias Minderer, Georg Heigold, Sylvain Gelly, et al. An image is worth 16x16 words: Transformers for image recognition at scale. _arXiv preprint arXiv:2010.11929_ , 2020. 

12 

https://doi.org/10.52202/079017-2112 

66091 

- [36] Aditya Ramesh, Mikhail Pavlov, Gabriel Goh, Scott Gray, Chelsea Voss, Alec Radford, Mark Chen, and Ilya Sutskever. Zero-shot text-to-image generation. In _International conference on machine learning_ , pages 8821–8831. Pmlr, 2021. 

- [37] Hangbo Bao, Li Dong, Songhao Piao, and Furu Wei. Beit: Bert pre-training of image transformers. _arXiv preprint arXiv:2106.08254_ , 2021. 

- [38] Peter Anderson, Xiaodong He, Chris Buehler, Damien Teney, Mark Johnson, Stephen Gould, and Lei Zhang. Bottom-up and top-down attention for image captioning and visual question answering. In _Proceedings of the IEEE conference on computer vision and pattern recognition_ , pages 6077–6086, 2018. 

- [39] Emanuele Bugliarello, Ryan Cotterell, Naoaki Okazaki, and Desmond Elliott. Multimodal pretraining unmasked: A meta-analysis and a unified framework of vision-and-language berts. _Transactions of the Association for Computational Linguistics_ , 9:978–994, 2021. 

- [40] Shaoqing Ren, Kaiming He, Ross Girshick, and Jian Sun. Faster r-cnn: Towards real-time object detection with region proposal networks. _Advances in neural information processing systems_ , 28, 2015. 

- [41] Delong Chen, Samuel Cahyawijaya, Jianfeng Liu, Baoyuan Wang, and Pascale Fung. Subobject-level image tokenization. _arXiv preprint arXiv:2402.14327_ , 2024. 

- [42] Young Kyung Kim, J Matías Di Martino, and Guillermo Sapiro. Vision transformers with natural language semantics. _arXiv preprint arXiv:2402.17863_ , 2024. 

- [43] Alexander Kirillov, Eric Mintun, Nikhila Ravi, Hanzi Mao, Chloe Rolland, Laura Gustafson, Tete Xiao, Spencer Whitehead, Alexander C Berg, Wan-Yen Lo, et al. Segment anything. In _Proceedings of the IEEE/CVF International Conference on Computer Vision_ , pages 4015–4026, 2023. 

- [44] Nithin Chalapathi, Yiheng Du, and Aditi Krishnapriyan. Scaling physics-informed hard constraints with mixture-of-experts. _arXiv preprint arXiv:2402.13412_ , 2024. 

- [45] Anmol Gulati, James Qin, Chung-Cheng Chiu, Niki Parmar, Yu Zhang, Jiahui Yu, Wei Han, Shibo Wang, Zhengdong Zhang, Yonghui Wu, et al. Conformer: Convolution-augmented transformer for speech recognition. _arXiv preprint arXiv:2005.08100_ , 2020. 

- [46] Haiping Wu, Bin Xiao, Noel Codella, Mengchen Liu, Xiyang Dai, Lu Yuan, and Lei Zhang. Cvt: Introducing convolutions to vision transformers. In _Proceedings of the IEEE/CVF international conference on computer vision_ , pages 22–31, 2021. 

- [47] Tete Xiao, Mannat Singh, Eric Mintun, Trevor Darrell, Piotr Dollár, and Ross Girshick. Early convolutions help transformers see better. _Advances in neural information processing systems_ , 34:30392–30400, 2021. 

- [48] Žiga Avsec, Vikram Agarwal, Daniel Visentin, Joseph R Ledsam, Agnieszka Grabska-Barwinska, Kyle R Taylor, Yannis Assael, John Jumper, Pushmeet Kohli, and David R Kelley. Effective gene expression prediction from sequence by integrating long-range interactions. _Nature methods_ , 18(10):1196–1203, 2021. 

- [49] Jianlin Su, Murtadha Ahmed, Yu Lu, Shengfeng Pan, Wen Bo, and Yunfeng Liu. Roformer: Enhanced transformer with rotary position embedding. _Neurocomputing_ , 568:127063, 2024. 

- [50] Noam Shazeer. Glu variants improve transformer. _arXiv preprint arXiv:2002.05202_ , 2020. 

- [51] Aakanksha Chowdhery, Sharan Narang, Jacob Devlin, Maarten Bosma, Gaurav Mishra, Adam Roberts, Paul Barham, Hyung Won Chung, Charles Sutton, Sebastian Gehrmann, et al. Palm: Scaling language modeling with pathways. _Journal of Machine Learning Research_ , 24(240):1–113, 2023. 

- [52] Tri Dao, Dan Fu, Stefano Ermon, Atri Rudra, and Christopher Ré. Flashattention: Fast and memory-efficient exact attention with io-awareness. _Advances in Neural Information Processing Systems_ , 35:16344–16359, 2022. 

- [53] Tri Dao. Flashattention-2: Faster attention with better parallelism and work partitioning. _arXiv preprint arXiv:2307.08691_ , 2023. 

- [54] Jason Ansel, Edward Yang, Horace He, Natalia Gimelshein, Animesh Jain, Michael Voznesensky, Bin Bao, Peter Bell, David Berard, Evgeni Burovski, Geeta Chauhan, Anjali Chourdia, Will Constable, Alban Desmaison, Zachary DeVito, Elias Ellison, Will Feng, Jiong Gong, Michael Gschwind, Brian Hirsh, Sherlock Huang, Kshiteej Kalambarkar, Laurent Kirsch, Michael Lazos, Mario Lezcano, Yanbo Liang, Jason Liang, Yinghai Lu, CK Luk, Bert Maher, Yunjie Pan, Christian Puhrsch, Matthias Reso, Mark Saroufim, Marcos Yukio Siraichi, Helen Suk, Michael Suo, Phil Tillet, Eikan Wang, Xiaodong Wang, 

13 

https://doi.org/10.52202/079017-2112 

66092 

William Wen, Shunting Zhang, Xu Zhao, Keren Zhou, Richard Zou, Ajit Mathews, Gregory Chanan, Peng Wu, and Soumith Chintala. PyTorch 2: Faster Machine Learning Through Dynamic Python Bytecode Transformation and Graph Compilation. In _29th ACM International Conference on Architectural Support for Programming Languages and Operating Systems, Volume 2 (ASPLOS ’24)_ . ACM, April 2024. 

- [55] William Falcon and The PyTorch Lightning team. PyTorch Lightning, March 2019. 

- [56] Thomas Wolf, Lysandre Debut, Victor Sanh, Julien Chaumond, Clement Delangue, Anthony Moi, Pierric Cistac, Tim Rault, Rémi Louf, Morgan Funtowicz, Joe Davison, Sam Shleifer, Patrick von Platen, Clara Ma, Yacine Jernite, Julien Plu, Canwen Xu, Teven Le Scao, Sylvain Gugger, Mariama Drame, Quentin Lhoest, and Alexander M. Rush. Transformers: State-of-the-art natural language processing. In _Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing: System Demonstrations_ , pages 38–45, Online, October 2020. Association for Computational Linguistics. 

- [57] Wenzel Jakob, Jason Rhinelander, and Dean Moldovan. pybind11 – seamless operability between c++11 and python, 2017. https://github.com/pybind/pybind11. 

- [58] F. Pedregosa, G. Varoquaux, A. Gramfort, V. Michel, B. Thirion, O. Grisel, M. Blondel, P. Prettenhofer, R. Weiss, V. Dubourg, J. Vanderplas, A. Passos, D. Cournapeau, M. Brucher, M. Perrot, and E. Duchesnay. Scikit-learn: Machine learning in Python. _Journal of Machine Learning Research_ , 12:2825–2830, 2011. 

- [59] Charles R. Harris, K. Jarrod Millman, Stéfan J. van der Walt, Ralf Gommers, Pauli Virtanen, David Cournapeau, Eric Wieser, Julian Taylor, Sebastian Berg, Nathaniel J. Smith, Robert Kern, Matti Picus, Stephan Hoyer, Marten H. van Kerkwijk, Matthew Brett, Allan Haldane, Jaime Fernández del Río, Mark Wiebe, Pearu Peterson, Pierre Gérard-Marchant, Kevin Sheppard, Tyler Reddy, Warren Weckesser, Hameer Abbasi, Christoph Gohlke, and Travis E. Oliphant. Array programming with NumPy. _Nature_ , 585(7825):357–362, September 2020. 

- [60] J. D. Hunter. Matplotlib: A 2d graphics environment. _Computing in Science & Engineering_ , 9(3):90–95, 2007. 

- [61] Michael L. Waskom. seaborn: statistical data visualization. _Journal of Open Source Software_ , 6(60):3021, 2021. 

14 

https://doi.org/10.52202/079017-2112 

66093 

## **A Appendix / supplemental material** 

## **A.1 Extended Related Works** 

## **A.1.1 Image Tokenization** 

Tokenization in computer vision (CV) attempts to transform images into formats that can be efficiently processed by machine learning models especially transformers. In line with Character-level tokenization, [34] directly using raw pixels as input units. The Vision Transformer (ViT) [35] splits an image into patches of identical sizes and treats these patches as tokens in NLP, demonstrating remarkable performance on standard image recognition tasks. Inspired by [30], [36, 37] utilized an image tokenizer learnt by discrete variational autoencoder (dVAE) to map pixels into discrete tokens according to a visual codebook. Meanwhile, researchers also utilize detection or segmentation features for visual representations. For instance, [38, 39] used a pretrained Faster R-CNN model [40] to extract region features. Recently, [41, 42] exploit Segment Anything Model (SAM) [43] to construct a sub-word tokenization and semantic tokenization respectively. 

## **A.1.2 Mixture of Experts** 

(Sparse) MoE is first designed to improve the capacity of neural networks while maintaining total computations. [15] uses MoE as a general purpose neural network component and realizes sparse gating, demonstrating its use as a practical way to massively increase model capacity. By replacing FNN with Mixture of Experts, [16, 17] successfully combine sparse MoE and Transformers, achieving superior capabilities with less computational cost. Previous methods generally replace a layer of the neural networks with multiple, sparsely activated identical alternatives, governed by a gating mechanism. Recently, [44] explicitly adds interpretability to each expert by letting each expert solve the constraint over smaller decomposed domains through differentiable optimization. 

## **A.1.3 Deformable Convolution** 

Deformable convolution explicitly equips the model with ability to adapt to the geometric variations of different objects [18, 19]. Unlike the attention mechanism, which focuses on capturing long-range relationships, deformable convolution locally samples feature maps using learnt offsets and modulation factors. By modeling complex geometric transformations effectively, deformable convolution networks achieve significant performance improvements in various tasks, including image classification, object detection and semantic segmentation. 

## **A.1.4 Combination of Convolution and Transformer** 

The integration of convolutional layers with transformer architectures has emerged as a powerful approach across various domains, effectively combining the strengths of both techniques. Conformer [45] applies this hybrid design to audio processing, enhancing the capture of local and global dependencies in audio signals. In computer vision, the CvT [46] introduces convolutions into transformers to improve efficiency and representational power, while Early Convolution [47] in Vision Transformer incorporates convolutional layers early in the architecture to enhance input feature representations. Extending to genomic data, Enformer [48] applies a similar approach as in [47] to model complex dependencies in DNA sequences and reduce the computational cost, showcasing the potential of hybrid architectures to handle highly specialized data types like genomic sequences. 

## **A.2 Method Details** 

For the convolution expert, we adapt design principles from [45]. Our 1-D convolution expert starts with a pointwise convolution _Wpj[in]_[paired with a Gated Linear Unit (GLU), followed by a 1-D grouped] convolution _Wgj_ . Subsequent to the grouped convolution, a Layer Normalization (LayerNorm) and a Swish activation layer _Wpj[out]_[(][Swish][())][ are applied.][The grouped convolution here has number of] groups equal to the factor of hidden size closest to kernel size, and number of output channel equal to number of input channels. This ensures that each convolution expert has similar parameter counts in spite of different kernel sizes. 

**==> picture [327 x 13] intentionally omitted <==**

15 

https://doi.org/10.52202/079017-2112 

66094 

|**Term**|**Description**|
|---|---|
|_l_|Number of nucleotides|
|_d_|Dimension of hidden states|
|_n_|Number of experts|
|_k_|Number of basic units|
|_f_|Kernel size of the deformable convolution|
|_i_|Indices of nucleotides or tokens|
|_j_|Indices of experts|
|**X**_∈_R_l×d_|Input nucleotide sequence|
|**S**_∈_R_l×n_|Confdence scores of basic units existence|
|**L**_∈_N_n_|Kernel sizes of convolution experts|
|**M**_∈_N_l_|Mask indicating the existence of basic units|
|**Ej** _∈_R_Lj×d →_R_d_|Convolution experts|
|**U**_∈_R_k×d_|Basic units|
|∆**P**_∈_R_k×f_|Offsets ofthe deformable convolution|
|∆**M**_∈_R_k×f_|Modulation factors of the deformable convolution|
|**T**_∈_R_k×d_|Final tokens|



Table 5: Glossary of terms used in describing the method. 

## **A.2.1 Non-Maximum Suppression** 

The pseudocode in 1 describes the selection process for optimal basic units based on scores, ensuring no overlaps, and using kernel sizes to guide the selection. 

The input consists of: positions (all nucleotide positions), kernel sizes (all kernel sizes), scores (scores for each (position, kernel size) pair) for the possibility of a basic unit of a given size existing at a given position. The output is a mask indicating selected basic units with their corresponding kernel sizes. 

**Algorithm 1** Detailed Non-Maximum Suppression for Basic Unit Placement 

|**Alg**|**orithm 1**Detailed Non-Maximum Suppression for Basic Unit Placement|
|---|---|
|1:|**procedure**NMS(positions_P_ = [1_,_2_, . . . , l_], kernel sizes_L ∈_N_n_, scores_S ∈_R_l×n_)|
|2:|Sort all (_Pi_,_Lj_) pairs by_Sij_ in descending order, where_i ∈_[1_,_2_, . . . , l_]and_j ∈_[1_,_2_, . . . , n_].|
|3:|Initialize an output array with zeros_M ∈_N_l_.|
|4:|**for**each (_Pi_,_Lj_) pair in the sorted pairs**do**|
|5:|Calculate the start and end of the region at_Pi_ with width_Lj_.|
|6:|**if**the region is not overlapped with any region in_M_ **then**|
|7:|_MPi ∈_N_←Lj_|
|8:|**end if**|
|9:|**end for**|
|10:|**return**_M_.|
|11:|**end procedure**|



## **A.2.2 Sparse Mixture of Convolution Experts** 

The pseudocode in 2 outlines the selective activation of convolutions at positions determined by Non-Maximum Suppression, using corresponding kernel sizes. 

The input consists of: input (embeddings of nucleotides), positions (at a nucleotide level) of selected basic units with their corresponding kernel sizes. The output is the embeddings of the selected basic units. 

## **A.2.3 Deformable Convolution** 

The pseudocode in 3 details how deformable convolution dynamically adjusts based on input features by modifying its parameters for each input segment. 

The input consists of: input (embeddings of selected basic units). The output is the embeddings of the final tokens. 

16 

https://doi.org/10.52202/079017-2112 

66095 

## **Algorithm 2** Detailed Sparse Convolution 

1: **procedure** SPARSE CONVOLUTION(input _X ∈_ R _[l][×][d]_ , selected positions with kernel sizes _M ∈_ N _[l]_ ) 

2: _k ←_ number of non-zero elements in _M_ . 3: Initialize an output array with zeros _U ∈_ R _[k][×][d]_ . 4: Initialize counter _cnt_ = 0. 5: **for** each _i_ in [1 _,_ 2 _, . . . , l_ ] **do** 6: **if** _Mi_ = 0 **then** 7: cnt _←_ cnt + 1. 8: Extract the segment of _X_ centered at _i_ with width _Mi_ . 9: _Ucnt ∈_ R _[d] ←_ Apply the convolution expert of kernel size _Mi_ to the segment. 10: **end if** 11: **end for** 12: **return** _U_ . 13: **end procedure** 

## **Algorithm 3** Detailed Deformable Convolution 

1: **procedure** DEFORMABLE CONVOLUTION(input _U ∈_ R _[k][×][d]_ ) 2: Initialize an output array with zeros _T ∈_ R _[k][×][d]_ . 3: **for** each _i_ in [1 _,_ 2 _, . . . , k_ ] **do** 4: Calculate offsets ∆ _Pi ∈_ R _[f]_ based on _Ui_ . 5: Calculate modulation factors ∆ _Mi ∈_ R _[f]_ based on _Ui_ . 6: Extract the deformed segment of _U_ centred at _i_ according to ∆ _Pi_ . 7: Weight the segment by ∆ _Mi_ . 8: _Ti ∈_ R _[d] ←_ Compute the segment’s dot product with the convolution kernel of size _f_ . 9: **end for** 10: **return** _T_ . 11: **end procedure** 

## **A.3 Back Propagation** 

The tokenization module is learnt solely through gradient descent. In this section, we will focus on the gradients with respect to the Basic Units Scoring Block and Distal Relation Estimation Block. 

## **A.3.1 Sparse Mixture of Convolution Experts** 

Recall the forward process in Eq. 1: 

**==> picture [360 x 49] intentionally omitted <==**

The gradient w.r.t the score _Sik_ is as follows: 

**==> picture [366 x 53] intentionally omitted <==**

## **A.3.2 Deformable Convolution** 

Recall the forward process in Eq. 2: 

17 

https://doi.org/10.52202/079017-2112 

66096 

**==> picture [291 x 63] intentionally omitted <==**

The gradients w.r.t the offset ∆ _p_ and the modulation ∆ _m_ are as follows: 

**==> picture [384 x 80] intentionally omitted <==**

## **A.4 Experiment Setting Details** 

## **A.4.1 Settings** 

**Model Implementation** MxDNA is built on the Nucleotide Transformer V2 architecture which incorporates several architectural improvements recognized in the NLP community, such as rotary positional encodings [49], SwishGLU MLP [50], and the exclusion of linear bias terms [3, 51]. Consistent with Nucleotide Transformer V2 100M, MxDNA has 512 hidden units, an expansion factor of 4, 16 attention heads, and 22 layers, totaling approximately 100M parameters. Specifically, the model’s learnt tokenization module includes 10 convolution experts with kernel sizes ranging from 1 to 10, along with a deformable convolution block with a kernel size of three. We integrate this module by replacing the fifth transformer block, aiming to avoid introducing additional computations. We utilize FlashAttention [52, 53] for efficient attention calculations. 

**Pretraining** Following [4], MxDNA is pretrained on the whole Human Reference Genome [32] using Masked Language Modeling. We removed all sequences gaps and unannotated regions and extracted 70 to 510-nt-long sequences as training data. We mask 15% of the tokens, with 80% replaced by a special [MASK] token, 10% replaced with a random vocabulary token, and 10% left unchanged. All masking happens at the initial input stage(single nucleotide, 6mer tokens, bpe tokens). For model using single nucleotide tokenization, non-overlapping 6mer and BPE, the masking is performed randomly and mask out 15% of total tokens except of special tokens. For model using overlapping 6mer, we follow the strategy used in [4], with contiguous k-length spans of certain k-mers are masked, totalling around 15% of the tokens. An auxiliary balancing loss with a weight of 0.01 is used to prevent degradation towards a single expert, following [16]. The model is trained with a learning rate of 1e-4 and a batch size of 512. We employ the AdamW optimizer with _β_ 1 = 0 _._ 9, _β_ 2 = 0 _._ 98, _ϵ_ = 1 _e −_ 6, a weight decay of 0.01, and a cosine annealing learning rate scheduler with a linear warm-up over the first 10% of steps. The model undergoes training for 500k steps for main performance comparisons and 100k steps for ablations. 

**Downstream** We download the data from `https://huggingface.co/spaces/InstaDeepAI/ nucleotide_transformer_benchmark` for Nucleotide Transformer Benchmarks and `https:// github.com/ML-Bioinfo-CEITEC/genomic_benchmarks` for Genomic Benchmarks. Moreover, in Nucleotide Transformer Benchmarks, the BERT-like models are finetuned using PEFT (parameter efficient finetuning) without providing the exact hyperparameters. Believing that fully fine-tuning these models will better leverage their capabilities and provide a fairer comparison , we decide to proceed with full finetuning for all models. We keep the original data splits in [6, 20]. We do not perform cross validation as [23] does since it will be too computationally expensive for BERT-like models and we decide to follow the practice of HyenaDNA [7] instead. Additionally, we repeat all experiments under three random seeds, report the average results with sample standard deviations. 

All the BERT-like models are fully finetuned with a batch size of 32 and a learning rate of 3e-5. We employ the AdamW optimizer with _β_ 1 = 0 _._ 9, _β_ 2 = 0 _._ 999, _ϵ_ = 1 _e −_ 8, and a weight decay of 0.01. 

18 

https://doi.org/10.52202/079017-2112 

66097 

Models are trained for 10 epochs on Genomic Benchmarks and 20 epochs on Nucleotide Transformer Benchmarks, with the learning rate linearly warmed up over the first epoch and then decaying to zero during the remaining epochs. For the Mouse Enhancers dataset (sequence lengths with mean = 2381, std = 984.4, max = 4707), we truncate the sequence to a maximum length of 4096, which is considered acceptable. For DNABERT, which can not handle sequences of length over 512, we truncate the sequence to a maximum length of 512. 

For HyenaDNA, we fully finetune the pretrained model from `https://huggingface.co/ LongSafari/hyenadna-tiny-1k-seqlen-d256` using the hyperparameters provided by [7] in docker image `hyenadna/hyena-dna-nt6:latest` for Nucleotide Transformer Benchmarks, and `https://huggingface.co/LongSafari/hyenadna-tiny-1k-seqlen` with modified hyperparameters recommended by [23] for Genomic Benchmarks. Their research suggests that training with sequence lengths 2 to 4 times the length of sequences used in downstream tasks typically yields the best performance. Thus, the tiny models are the best choice for most of the downstream tasks in Nucleotide Transformer Benchmarks and Genomic Benchmarks since most of tasks have sequence length of around a few hundreds and the tiny model are pretrained with 1000 length sequence. Notice that although our reproduced results is a bit lower than the results reported by the authors of HyenaDNA, the performance of MxDNA is still better than originally reported results on most of the tasks. 

## **A.4.2 Metrics** 

This section defines the metrics used to evaluate the performance of models on various genomic tasks. On Nucleotide Transformer Benchmarks, We used the Matthews Correlation Coefficient (MCC) for histone marker tasks, F1 scores for regulatory and splice site annotation tasks, except accuracy for splice site all task. Top-1 Accuracy is used for all tasks in Genomics Benchmarks. 

**Matthews Correlation Coefficient (MCC)** The Matthews Correlation Coefficient is a robust statistical rate which takes into account true and false positives and negatives and is generally regarded as a balanced measure that can be used even if the classes are of very different sizes. 

**==> picture [100 x 8] intentionally omitted <==**

**==> picture [255 x 19] intentionally omitted <==**

where _TP_ , _TN_ , _FP_ , and _FN_ are the numbers of true positives, true negatives, false positives, and false negatives, respectively. 

**F1 Score** We use the macro-averaged F1 score, which is computed using the arithmetic mean of all the per-class F1 scores. The (per-class) F1 score is the harmonic mean of precision and recall and is particularly useful when the costs of false positives and false negatives are high. 

**==> picture [159 x 23] intentionally omitted <==**

**==> picture [201 x 14] intentionally omitted <==**

**Accuracy** Accuracy is the proportion of true results (both true positives and true negatives) among the total number of cases examined. 

**==> picture [153 x 22] intentionally omitted <==**

## **A.5 Ablation Results Details** 

## **A.5.1 Different Tokenization Methods** 

Detailed results on each datasets with different tokenization methods are presented in Table 6 and Table 7. “1-mer” stands for single nucleotide. “Ovlp 6-mer” stands for overlapping 6-mer. “NonOvlp” stands for non-overlapping 6-mer. “BPE” stands for Byte-pair Encoding with a vocabulary 

19 

https://doi.org/10.52202/079017-2112 

66098 

Table 6: Genomic Benchmarks. Different tokenization methods. 

|Dataset|1-mer|Ovlp 6-mer|Non-Ovlp 6-mer|BPE|MxDNA|
|---|---|---|---|---|---|
|Average|88.56 _±_0.02|88.55 _±_0.07|86.83 _±_0.06|87.30 _±_0.16|88.89 _±_0.05|
|Mouse Enhancers|77.56 _±_0.94|78.81 _±_0.85|82.43 _±_0.90|80.44 _±_1.44|80.44 _±_0.63|
|Coding vs Intergenomic|95.05 _±_0.13|94.97 _±_0.06|92.73 _±_0.08|92.25 _±_0.11|94.78 _±_0.04|
|Human vs Worm|97.52 _±_0.04|97.14 _±_0.11|96.35 _±_0.04|96.59 _±_0.01|97.27 _±_0.07|
|Human Enhancer Cohn|73.70 _±_0.53|73.07 _±_0.56|72.72 _±_0.19|72.92 _±_0.23|73.98 _±_0.40|
|Human Enhancer Ensembl|92.79 _±_0.09|92.98 _±_0.07|91.79 _±_0.23|92.38 _±_0.08|92.73 _±_0.08|
|Human Regulatory|94.03 _±_0.02|94.21 _±_0.08|93.73 _±_0.08|89.70 _±_0.10|94.10 _±_0.12|
|Human OCR Ensembl|80.84 _±_0.50|81.36 _±_1.05|75.64 _±_0.64|77.87 _±_0.45|80.62 _±_0.42|
|Human NonTATA Promoters|97.00 _±_0.05|95.84 _±_0.69|89.24 _±_0.24|96.22 _±_0.17|97.22 _±_0.23|



Table 7: Nucleotide Transformer Benchmarks. Different tokenization methods. 

|Dataset|1-mer|Ovlp 6-mer|Non-Ovlp 6-mer|BPE|MxDNA|
|---|---|---|---|---|---|
|Average|75.07 _±_0.26|74.35 _±_0.35|67.65 _±_0.17|74.96 _±_0.16|77.52 _±_0.18|
|Histone Markers Avg.|63.13 _±_0.34|61.88 _±_0.66|50.36 _±_0.28|64.58 _±_0.13|67.29_±_0.23|
|H3|80.92 _±_0.85|80.94 _±_0.64|74.77 _±_0.32|80.26 _±_0.15|82.14 _±_0.76|
|H3K14ac|62.00 _±_1.79|62.17 _±_0.80|46.33 _±_0.72|65.91 _±_0.72|68.29 _±_0.65|
|H3K36me3|62.59 _±_1.50|63.26 _±_1.60|50.49 _±_1.72|63.83 _±_0.73|65.46 _±_1.74|
|H3K4me1|51.66_±_0.57|50.11 _±_3.63|41.26 _±_1.05|54.33 _±_0.53|54.97 _±_1.50|
|H3K4me2|49.51 _±_0.95|35.59 _±_5.72|29.99 _±_0.93|49.48 _±_0.74|55.30 _±_0.49|
|H3K4me3|54.14 _±_0.95|54.15 _±_0.56|30.83 _±_0.59|58.10 _±_0.55|63.82 _±_0.92|
|H3K79me3|70.36_±_1.58|71.30 _±_0.04|59.99 _±_0.45|70.89 _±_0.74|73.74 _±_0.78|
|H3K9ac|60.63 _±_2.73|64.70 _±_0.32|50.24 _±_1.31|62.22 _±_0.54|63.15 _±_0.26|
|H4|80.23 _±_0.79|80.09 _±_0.59|78.27 _±_0.60|79.29 _±_0.41|80.89 _±_0.23|
|H4ac|59.25 _±_1.36|56.49 _±_1.02|41.42 _±_0.89|61.45 _±_0.80|65.14 _±_0.23|
|Regulatory Annotation Avg.|85.38 _±_0.15|84.95 _±_0.12|84.13 _±_0.09|84.62 _±_0.32|85.70 _±_0.21|
|Enhancer|78.93 _±_0.70|76.65 _±_0.80|78.48 _±_0.88|77.17 _±_0.80|79.73 _±_0.42|
|Enhancer Types|58.90 _±_0.72|59.12 _±_0.13|56.50 _±_0.61|59.57 _±_0.39|59.79 _±_0.52|
|Promoter All|96.92 _±_0.08|96.94 _±_0.12|95.76 _±_0.10|95.77 _±_0.09|96.87 _±_0.10|
|Promoter Non-TATA|97.04 _±_0.05|96.84 _±_0.07|95.87 _±_0.08|95.83 _±_0.16|96.81 _±_0.13|
|Promoter TATA|95.09 _±_0.34|95.21 _±_0.18|94.02 _±_0.01|94.77 _±_0.33|95.32 _±_0.17|
|Splice Site Annotation Avg.|97.70 _±_0.19|98.25 _±_0.06|97.85 _±_0.08|93.46 _±_0.02|98.00 _±_0.13|
|All|98.07 _±_0.17|98.18 _±_0.11|97.91 _±_0.15|93.25 _±_0.41|98.05 _±_0.13|
|Accpetor|97.61 _±_0.44|98.18 _±_0.15|97.65 _±_0.15|94.40 _±_0.34|97.68 _±_0.20|
|Donor|97.42 _±_0.58|98.39 _±_0.16|98.00 _±_0.16|92.72 _±_0.42|98.28 _±_0.07|



Table 8: Genomic Benchmarks. Different components. 

|Dataset|1-mer|+ MoCE|+ Def Conv|+ Noise (MxDNA)|
|---|---|---|---|---|
|Average|88.56 _±_0.02|88.72 _±_0.07|88.86 _±_0.18|88.89 _±_0.05|
|Mouse Enhancers|77.56 _±_0.94|79.66 _±_0.79|80.36 _±_0.39|80.44 _±_0.63|
|Coding vs Intergenomic|95.05 _±_0.13|94.64 _±_0.10|94.57 _±_0.43|94.78 _±_0.04|
|Human vs Worm|97.52 _±_0.04|97.20 _±_0.03|97.31 _±_0.05|97.27 _±_0.07|
|Human Enhancer Cohn|73.70 _±_0.53|74.78 _±_0.52|73.75 _±_1.10|73.98 _±_0.40|
|Human Enhancer Ensembl|92.79 _±_0.09|92.59 _±_0.19|92.78 _±_0.19|92.73 _±_0.08|
|Human Regulatory|94.03 _±_0.02|93.93 _±_0.04|94.15 _±_0.11|94.10 _±_0.12|
|Human OCR Ensembl|80.84 _±_0.50|80.27 _±_0.34|81.14 _±_0.08|80.62 _±_0.42|
|Human NonTATA Promoters|97.00 _±_0.05|96.92 _±_0.32|96.81 _±_0.26|97.22 _±_0.23|



20 

https://doi.org/10.52202/079017-2112 

66099 

Table 9: Nucleotide Transformer Benchmarks. Different components. 

|Dataset|1-mer|+ MoCE|+ Def Conv|+ Noise (MxDNA)|
|---|---|---|---|---|
|Average|75.07 _±_0.26|77.00 _±_0.05|77.35 _±_0.12|77.52 _±_0.18|
|Histone Markers Avg.|63.13 _±_0.34|66.58 _±_0.11|67.02 _±_0.10|67.29_±_0.23|
|H3|80.92 _±_0.85|81.18 _±_0.52|81.65 _±_0.82|82.14 _±_0.76|
|H3K14ac|62.00 _±_1.79|67.68 _±_0.44|66.12 _±_0.46|68.29 _±_0.65|
|H3K36me3|62.59 _±_1.50|66.51 _±_0.46|65.26 _±_1.33|65.46 _±_1.74|
|H3K4me1|51.66_±_0.57|53.18 _±_2.31|56.14 _±_1.04|54.97 _±_1.50|
|H3K4me2|49.51 _±_0.95|53.86 _±_4.01|54.13 _±_1.22|55.30 _±_0.49|
|H3K4me3|54.14 _±_0.95|63.82 _±_1.72|61.42 _±_1.58|63.82 _±_0.92|
|H3K79me3|70.36_±_1.58|72.72 _±_0.71|72.88 _±_0.75|73.74 _±_0.78|
|H3K9ac|60.63 _±_2.73|63.78 _±_0.43|64.95 _±_1.57|63.15 _±_0.26|
|H4|80.23 _±_0.79|79.96 _±_0.42|81.47 _±_0.97|80.89 _±_0.23|
|H4ac|59.25 _±_1.36|64.09 _±_0.73|66.21 _±_0.41|65.14 _±_0.23|
|Regulatory Annotation Avg.|85.38 _±_0.15|85.60 _±_0.32|85.71 _±_0.29|85.70 _±_0.21|
|Enhancer|78.93 _±_0.70|79.07 _±_0.29|78.91 _±_0.29|79.73 _±_0.42|
|Enhancer Types|58.90 _±_0.72|60.07 _±_0.82|60.28 _±_1.20|59.79 _±_0.52|
|Promoter All|96.92 _±_0.08|96.92 _±_0.17|96.80 _±_0.03|96.87 _±_0.10|
|Promoter Non-TATA|97.04 _±_0.05|96.71 _±_0.13|96.96 _±_0.11|96.81 _±_0.13|
|Promoter TATA|95.09 _±_0.34|95.25 _±_0.34|95.69 _±_0.25|95.32 _±_0.17|
|Splice Site Annotation Avg.|97.70 _±_0.19|97.39 _±_0.14|97.86 _±_0.11|98.00 _±_0.13|
|All|98.07 _±_0.17|98.20 _±_0.03|98.13 _±_0.09|98.05 _±_0.13|
|Accpetor|97.61 _±_0.44|97.08 _±_0.13|97.76 _±_0.21|97.68 _±_0.20|
|Donor|97.42 _±_0.58|96.90 _±_0.52|97.69 _±_0.50|98.28 _±_0.07|



size of 4096 borrowed from DNABERT2. All models are trained for 100k steps with same backbone but different tokenization methods. 

## **A.5.2 Different Components** 

Detailed results on each datasets with components added from the single nucleotide tokenization baseline are presented in Table 8 and Table 9. “1-mer” stands for the baseline. “+ MoCE” stands for adding the sparse Mixture of Convolution Experts.“+ Def Conv” stands for adding the deformable convolution block. “+ Noise” stands for adding the multiplicative jitter noise. These components are added successively, finally equivalent to MxDNA. All models are trained for 100k steps with same backbone and components added sequentially. 

## **A.6 Visualization Details** 

The BPE tokenizer used here is directly borrowed from DNABERT2 with a vocabulary of size 4096. The visualization methods for traditional tokenization methods is straightforward. Below are the visualization details for MxDNA. 

**Sample Level:** For MxDNA, we perform a forward process of the model using the sequence as input, extracting the Mask of basic units existence _M_ , Offsets ∆ _P_ and Modulation factors ∆ _M_ of the deformable convolution. First, we colour the recognized basic units based on _M_ . Then, we determine the distal relations using ∆ _P_ and ∆ _M_ . Specifically, a distal relation is considered to be visualized only if the the product of the corresponding modulation weight and the bilinearly interpolated offset weight exceeds one. Eventually, a final learnt token is made up of a group of related basic units and coloured by the colour of the central basic unit. 

**Dataset Level:** For dataset level, we first finetune the MxDNA model on downstream datasets and use the refined models to generate the Mask of basic units existence _M_ for all samples in the dataset. We then calculate the proportion of the lengths of each recognized basic units as indicated by _M_ . Specifically, we finetune MxDNA on H3, Enhancer, Promoter All and Splice Site All in Nucleotide Transformer Benchmarks for Histone Marker, Enhancer, Promoter and Splice Site respectively. 

21 

https://doi.org/10.52202/079017-2112 

66100 

Table 10: Comparison of various models based on their computational complexity. 

|**Model**|Flops (G)|Macs (G)|Parameters (M)|Number of Tokens|
|---|---|---|---|---|
|DNABERT2|24.80|12.39|117.07|104.2|
|NTv2 100M|16.63|8.31|97.89|86|
|DNABERT|99.48|49.70|89.20|507|
|HyenaDNA tiny d256|1.67|0.832|1.64|511|
|HyenaDNA tiny|0.441|0.219|0.436|511|
|MxDNA|35.94|17.93|100.09|512_→_101.6|
|Learnt Tokenization Module|0.914|0.446|11.69|512_→_101.6|
|Single Nucleotide Baseline|94.85|47.38|92.95|512|



Table 11: Assets used in this work 

|Asset|License|
|---|---|
|GRCh38 [32]|CC BY 4.0|
|Genomic Benchmarks [20]|Apache-2.0|
|Nucleotide Transformer [6]|CC BY-NC-SA 4.0|
|DNABERT [4]|Apache-2.0|
|DNABERT2 [5]|Apache-2.0|
|HyenaDNA [7]|Apache-2.0|
|FlashAttention [52, 53]|BSD-3-Clause|
|Pytorch [54]|BSD-3-Clause|
|Pytorch Lightning [55]|Apache-2.0|
|Huggingface [56]|Apache-2.0|
|Pybind11 [57]|BSD-3-Clause|
|Scikit-Learn [58]|BSD-3-Clause|
|Numpy [59]|BSD-3-Clause|
|Matplotlib [60]|Matplotlib License|
|Seaborn [61]|Apache-2.0|



**Token Embedding Analysis:** For the token embedding analysis, we utilize various pretrained models to embed sequences with different functions and analyse the output embeddings at the token level. Initially, we perform principal component analysis to reduce the dimensionality to one hundred, which facilitates the visualization process. Subsequently, we employ t-SNE to visualize these token embeddings in a two-dimensional space. Specifically, we use the H3, Enhancer, Promoter All, and Splice Site All sequences from the test set of the Nucleotide Transformer Benchmarks to represent Histone Marker, Enhancer, Promoter, and Splice Site, respectively. 

## **A.7 Computational Resources** 

We train and evaluate the models on NVIDIA RTX 3090 and NVIDIA A100 GPUs. The pretraining of MxDNA takes around 3 days for 500k steps using 4 A100 GPUs. Finetuing MxDNA on all the downstream tasks takes approximately 1.5 Days using 1 A100 GPU. This is true for other BERT-like foundation models with around 100M parameters. 

The detailed computational costs of the models (averaged across 5 samples of sequence length of 510) are outlined in Table 10. The integration of a mixture of convolution experts and the deformable convolution introduces an increased computational overhead initially due to the _O_ ( _l_ log( _l_ )) time complexity of the learned tokenization mechanism (where _l_ represents the number of nucleotides). This complexity is mitigated by the substantial reduction in sequence length after tokenization, which decreases the number of tokens processed by subsequent transformer layers. 

## **A.8 Assets** 

The assets used in this work along with their licenses including data, pretrained weights, benchmarks, libraries, and software are presented in Table 11. 

22 

https://doi.org/10.52202/079017-2112 

66101 

## **NeurIPS Paper Checklist** 

## 1. **Claims** 

Question: Do the main claims made in the abstract and introduction accurately reflect the paper’s contributions and scope? 

Answer: [Yes] 

Justification: As pointed out in Sec. 1, We propose a method where the model autonomously learns to tokenize DNA and it achieves great performance. Guidelines: 

   - The answer NA means that the abstract and introduction do not include the claims made in the paper. 

   - The abstract and/or introduction should clearly state the claims made, including the contributions made in the paper and important assumptions and limitations. A No or NA answer to this question will not be perceived well by the reviewers. 

   - The claims made should match theoretical and experimental results, and reflect how much the results can be expected to generalize to other settings. 

   - It is fine to include aspirational goals as motivation as long as it is clear that these goals are not attained by the paper. 

2. **Limitations** 

Question: Does the paper discuss the limitations of the work performed by the authors? Answer: [Yes] 

Justification: Limitations are discussed in Sec. 5. 

Guidelines: 

- The answer NA means that the paper has no limitation while the answer No means that the paper has limitations, but those are not discussed in the paper. 

- The authors are encouraged to create a separate "Limitations" section in their paper. 

- The paper should point out any strong assumptions and how robust the results are to violations of these assumptions (e.g., independence assumptions, noiseless settings, model well-specification, asymptotic approximations only holding locally). The authors should reflect on how these assumptions might be violated in practice and what the implications would be. 

- The authors should reflect on the scope of the claims made, e.g., if the approach was only tested on a few datasets or with a few runs. In general, empirical results often depend on implicit assumptions, which should be articulated. 

- The authors should reflect on the factors that influence the performance of the approach. For example, a facial recognition algorithm may perform poorly when image resolution is low or images are taken in low lighting. Or a speech-to-text system might not be used reliably to provide closed captions for online lectures because it fails to handle technical jargon. 

- The authors should discuss the computational efficiency of the proposed algorithms and how they scale with dataset size. 

- If applicable, the authors should discuss possible limitations of their approach to address problems of privacy and fairness. 

- While the authors might fear that complete honesty about limitations might be used by reviewers as grounds for rejection, a worse outcome might be that reviewers discover limitations that aren’t acknowledged in the paper. The authors should use their best judgment and recognize that individual actions in favor of transparency play an important role in developing norms that preserve the integrity of the community. Reviewers will be specifically instructed to not penalize honesty concerning limitations. 

## 3. **Theory Assumptions and Proofs** 

Question: For each theoretical result, does the paper provide the full set of assumptions and a complete (and correct) proof? 

Answer: [NA] 

23 

https://doi.org/10.52202/079017-2112 

66102 

Justification: The paper is generally empirical, not theoretical. Guidelines: 

- The answer NA means that the paper does not include theoretical results. 

- All the theorems, formulas, and proofs in the paper should be numbered and crossreferenced. 

- All assumptions should be clearly stated or referenced in the statement of any theorems. 

- The proofs can either appear in the main paper or the supplemental material, but if they appear in the supplemental material, the authors are encouraged to provide a short proof sketch to provide intuition. 

- Inversely, any informal proof provided in the core of the paper should be complemented by formal proofs provided in appendix or supplemental material. 

- Theorems and Lemmas that the proof relies upon should be properly referenced. 

## 4. **Experimental Result Reproducibility** 

Question: Does the paper fully disclose all the information needed to reproduce the main experimental results of the paper to the extent that it affects the main claims and/or conclusions of the paper (regardless of whether the code and data are provided or not)? 

Answer: [Yes] 

Justification: The detailed experiment settings are provided in Appx. A.4. The results can be reproduced following these settings. 

Guidelines: 

   - The answer NA means that the paper does not include experiments. 

   - If the paper includes experiments, a No answer to this question will not be perceived well by the reviewers: Making the paper reproducible is important, regardless of whether the code and data are provided or not. 

   - If the contribution is a dataset and/or model, the authors should describe the steps taken to make their results reproducible or verifiable. 

   - Depending on the contribution, reproducibility can be accomplished in various ways. For example, if the contribution is a novel architecture, describing the architecture fully might suffice, or if the contribution is a specific model and empirical evaluation, it may be necessary to either make it possible for others to replicate the model with the same dataset, or provide access to the model. In general. releasing code and data is often one good way to accomplish this, but reproducibility can also be provided via detailed instructions for how to replicate the results, access to a hosted model (e.g., in the case of a large language model), releasing of a model checkpoint, or other means that are appropriate to the research performed. 

   - While NeurIPS does not require releasing code, the conference does require all submissions to provide some reasonable avenue for reproducibility, which may depend on the nature of the contribution. For example 

   - (a) If the contribution is primarily a new algorithm, the paper should make it clear how to reproduce that algorithm. 

   - (b) If the contribution is primarily a new model architecture, the paper should describe the architecture clearly and fully. 

   - (c) If the contribution is a new model (e.g., a large language model), then there should either be a way to access this model for reproducing the results or a way to reproduce the model (e.g., with an open-source dataset or instructions for how to construct the dataset). 

   - (d) We recognize that reproducibility may be tricky in some cases, in which case authors are welcome to describe the particular way they provide for reproducibility. In the case of closed-source models, it may be that access to the model is limited in some way (e.g., to registered users), but it should be possible for other researchers to have some path to reproducing or verifying the results. 

5. **Open access to data and code** 

Question: Does the paper provide open access to the data and code, with sufficient instructions to faithfully reproduce the main experimental results, as described in supplemental material? 

24 

https://doi.org/10.52202/079017-2112 

66103 

## Answer: [Yes] 

Justification: Our code will be make public in the github repository once ready. We use publicly available data for our experiments as illustrated in Appx. A.4. Guidelines: 

- The answer NA means that paper does not include experiments requiring code. 

- Please see the NeurIPS code and data submission guidelines ( `https://nips.cc/ public/guides/CodeSubmissionPolicy` ) for more details. 

- While we encourage the release of code and data, we understand that this might not be possible, so “No” is an acceptable answer. Papers cannot be rejected simply for not including code, unless this is central to the contribution (e.g., for a new open-source Benchmarks). 

- The instructions should contain the exact command and environment needed to run to reproduce the results. See the NeurIPS code and data submission guidelines ( `https: //nips.cc/public/guides/CodeSubmissionPolicy` ) for more details. 

- The authors should provide instructions on data access and preparation, including how to access the raw data, preprocessed data, intermediate data, and generated data, etc. 

- The authors should provide scripts to reproduce all experimental results for the new proposed method and baselines. If only a subset of experiments are reproducible, they should state which ones are omitted from the script and why. 

- At submission time, to preserve anonymity, the authors should release anonymized versions (if applicable). 

- Providing as much information as possible in supplemental material (appended to the paper) is recommended, but including URLs to data and code is permitted. 

## 6. **Experimental Setting/Details** 

Question: Does the paper specify all the training and test details (e.g., data splits, hyperparameters, how they were chosen, type of optimizer, etc.) necessary to understand the results? 

Answer: [Yes] 

Justification: The detailed experiment settings are provided in Appx. A.4. 

Guidelines: 

- The answer NA means that the paper does not include experiments. 

- The experimental setting should be presented in the core of the paper to a level of detail that is necessary to appreciate the results and make sense of them. 

- The full details can be provided either with the code, in appendix, or as supplemental material. 

## 7. **Experiment Statistical Significance** 

Question: Does the paper report error bars suitably and correctly defined or other appropriate information about the statistical significance of the experiments? 

Answer: [Yes] 

Justification: We finetune all the models under three random seeds and report the average results with sample standard deviations. 

Guidelines: 

- The answer NA means that the paper does not include experiments. 

- The authors should answer "Yes" if the results are accompanied by error bars, confidence intervals, or statistical significance tests, at least for the experiments that support the main claims of the paper. 

- The factors of variability that the error bars are capturing should be clearly stated (for example, train/test split, initialization, random drawing of some parameter, or overall run with given experimental conditions). 

- The method for calculating the error bars should be explained (closed form formula, call to a library function, bootstrap, etc.) 

- The assumptions made should be given (e.g., Normally distributed errors). 

25 

https://doi.org/10.52202/079017-2112 

66104 

- It should be clear whether the error bar is the standard deviation or the standard error of the mean. 

- It is OK to report 1-sigma error bars, but one should state it. The authors should preferably report a 2-sigma error bar than state that they have a 96% CI, if the hypothesis of Normality of errors is not verified. 

- For asymmetric distributions, the authors should be careful not to show in tables or figures symmetric error bars that would yield results that are out of range (e.g. negative error rates). 

- If error bars are reported in tables or plots, The authors should explain in the text how they were calculated and reference the corresponding figures or tables in the text. 

## 8. **Experiments Compute Resources** 

Question: For each experiment, does the paper provide sufficient information on the computer resources (type of compute workers, memory, time of execution) needed to reproduce the experiments? 

Answer: [Yes] 

Justification: The experiments compute resources are given in Appx. A.7. Guidelines: 

- The answer NA means that the paper does not include experiments. 

- The paper should indicate the type of compute workers CPU or GPU, internal cluster, or cloud provider, including relevant memory and storage. 

- The paper should provide the amount of compute required for each of the individual experimental runs as well as estimate the total compute. 

- The paper should disclose whether the full research project required more compute than the experiments reported in the paper (e.g., preliminary or failed experiments that didn’t make it into the paper). 

## 9. **Code Of Ethics** 

Question: Does the research conducted in the paper conform, in every respect, with the NeurIPS Code of Ethics `https://neurips.cc/public/EthicsGuidelines` ? 

Answer: [Yes] 

Justification: We review and follow the NeurIPS Code of Ethics. Guidelines: 

- The answer NA means that the authors have not reviewed the NeurIPS Code of Ethics. 

- If the authors answer No, they should explain the special circumstances that require a deviation from the Code of Ethics. 

- The authors should make sure to preserve anonymity (e.g., if there is a special consideration due to laws or regulations in their jurisdiction). 

## 10. **Broader Impacts** 

Question: Does the paper discuss both potential positive societal impacts and negative societal impacts of the work performed? 

Answer: [NA] 

Justification: The paper focuses on tokenization techniques of DNA foundation models. While there maybe misuse of DNA foundation models, our learnt tokenization method will neither increase nor decrease the risk of the potential misuse. 

Guidelines: 

- The answer NA means that there is no societal impact of the work performed. 

- If the authors answer NA or No, they should explain why their work has no societal impact or why the paper does not address societal impact. 

- Examples of negative societal impacts include potential malicious or unintended uses (e.g., disinformation, generating fake profiles, surveillance), fairness considerations (e.g., deployment of technologies that could make decisions that unfairly impact specific groups), privacy considerations, and security considerations. 

26 

https://doi.org/10.52202/079017-2112 

66105 

- The conference expects that many papers will be foundational research and not tied to particular applications, let alone deployments. However, if there is a direct path to any negative applications, the authors should point it out. For example, it is legitimate to point out that an improvement in the quality of generative models could be used to generate deepfakes for disinformation. On the other hand, it is not needed to point out that a generic algorithm for optimizing neural networks could enable people to train models that generate Deepfakes faster. 

- The authors should consider possible harms that could arise when the technology is being used as intended and functioning correctly, harms that could arise when the technology is being used as intended but gives incorrect results, and harms following from (intentional or unintentional) misuse of the technology. 

- If there are negative societal impacts, the authors could also discuss possible mitigation strategies (e.g., gated release of models, providing defenses in addition to attacks, mechanisms for monitoring misuse, mechanisms to monitor how a system learns from feedback over time, improving the efficiency and accessibility of ML). 

## 11. **Safeguards** 

Question: Does the paper describe safeguards that have been put in place for responsible release of data or models that have a high risk for misuse (e.g., pretrained language models, image generators, or scraped datasets)? 

Answer: [NA] 

Justification: Our paper poses no such risk. 

Guidelines: 

- The answer NA means that the paper poses no such risks. 

- Released models that have a high risk for misuse or dual-use should be released with necessary safeguards to allow for controlled use of the model, for example by requiring that users adhere to usage guidelines or restrictions to access the model or implementing safety filters. 

- Datasets that have been scraped from the Internet could pose safety risks. The authors should describe how they avoided releasing unsafe images. 

- We recognize that providing effective safeguards is challenging, and many papers do not require this, but we encourage authors to take this into account and make a best faith effort. 

## 12. **Licenses for existing assets** 

Question: Are the creators or original owners of assets (e.g., code, data, models), used in the paper, properly credited and are the license and terms of use explicitly mentioned and properly respected? 

Answer: [Yes] 

Justification: The assets are summarized in Appx. A.8 and cited throughout the paper. 

Guidelines: 

- The answer NA means that the paper does not use existing assets. 

- The authors should cite the original paper that produced the code package or dataset. 

- The authors should state which version of the asset is used and, if possible, include a URL. 

- The name of the license (e.g., CC-BY 4.0) should be included for each asset. 

- For scraped data from a particular source (e.g., website), the copyright and terms of service of that source should be provided. 

- If assets are released, the license, copyright information, and terms of use in the package should be provided. For popular datasets, `paperswithcode.com/datasets` has curated licenses for some datasets. Their licensing guide can help determine the license of a dataset. 

- For existing datasets that are re-packaged, both the original license and the license of the derived asset (if it has changed) should be provided. 

27 

https://doi.org/10.52202/079017-2112 

66106 

- If this information is not available online, the authors are encouraged to reach out to the asset’s creators. 

## 13. **New Assets** 

Question: Are new assets introduced in the paper well documented and is the documentation provided alongside the assets? 

Answer: [NA] 

Justification: We do not release new assets for now since it is not ready. 

Guidelines: 

- The answer NA means that the paper does not release new assets. 

- Researchers should communicate the details of the dataset/code/model as part of their submissions via structured templates. This includes details about training, license, limitations, etc. 

- The paper should discuss whether and how consent was obtained from people whose asset is used. 

- At submission time, remember to anonymize your assets (if applicable). You can either create an anonymized URL or include an anonymized zip file. 

## 14. **Crowdsourcing and Research with Human Subjects** 

Question: For crowdsourcing experiments and research with human subjects, does the paper include the full text of instructions given to participants and screenshots, if applicable, as well as details about compensation (if any)? 

Answer: [NA] 

Justification: We do not involve crowdsourcing nor research with human subjects. 

Guidelines: 

   - The answer NA means that the paper does not involve crowdsourcing nor research with human subjects. 

   - Including this information in the supplemental material is fine, but if the main contribution of the paper involves human subjects, then as much detail as possible should be included in the main paper. 

   - According to the NeurIPS Code of Ethics, workers involved in data collection, curation, or other labor should be paid at least the minimum wage in the country of the data collector. 

15. **Institutional Review Board (IRB) Approvals or Equivalent for Research with Human** 

## **Subjects** 

Question: Does the paper describe potential risks incurred by study participants, whether such risks were disclosed to the subjects, and whether Institutional Review Board (IRB) approvals (or an equivalent approval/review based on the requirements of your country or institution) were obtained? 

Answer: [NA] 

Justification: We do not involve crowdsourcing nor research with human subjects. 

Guidelines: 

- The answer NA means that the paper does not involve crowdsourcing nor research with human subjects. 

- Depending on the country in which research is conducted, IRB approval (or equivalent) may be required for any human subjects research. If you obtained IRB approval, you should clearly state this in the paper. 

- We recognize that the procedures for this may vary significantly between institutions and locations, and we expect authors to adhere to the NeurIPS Code of Ethics and the guidelines for their institution. 

- For initial submissions, do not include any information that would break anonymity (if applicable), such as the institution conducting the review. 

28 

https://doi.org/10.52202/079017-2112 

66107 

