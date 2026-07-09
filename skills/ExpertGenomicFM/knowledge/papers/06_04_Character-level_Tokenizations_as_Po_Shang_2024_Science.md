# **Character-level Tokenizations as Powerful Inductive Biases for RNA Foundational Models** 

**Adri´an Morales-Pastor**[1] **Raquel V´azquez-Reza**[1] **Miłosz Wiecz´or**[2] **Cl`audia Valverde**[1] **Manel Gil-Sorribes**[1] **Bertran Miquel-Oliver**[3] **´Alvaro Ciudad**[1] **Alexis Molina**[1] 

## **Abstract** 

RNA is a vital biomolecule with numerous roles and functions within cells, and interest in targeting it for therapeutic purposes has grown significantly in recent years. However, fully understanding and predicting RNA behavior, particularly for applications in drug discovery, remains a challenge due to the complexity of RNA structures and interactions. While foundational models in biology have demonstrated success in modeling several biomolecules, especially proteins, achieving similar breakthroughs for RNA has proven more difficult. Current RNA models have yet to match the performance observed in the protein domain, leaving an important gap in computational biology. In this work, we present ChaRNABERT, a suite of sample and parameter-efficient RNA foundational models, that through a learnable tokenization process, are able to reach stateof-the-art performance on several tasks in established benchmarks. We extend its testing in relevant downstream tasks such as RNA-protein and aptamer-protein interaction prediction. Weights and inference code for ChaRNABERT-8M will be provided for academic research use. The other models will be available upon request. 

## **1. Introduction** 

RNA is known to be a pivotal molecule in molecular biology and research on its functions has significantly transformed our understanding of gene expression, regulation, and therapeutic potential. Unlike DNA, which primarily serves as a stable repository of genetic information, RNA is dynamic 

> 1Department of Artificial Intelligence, Nostrum Biodiscovery, Barcelona, Spain[2] Institute for Research in Biomedicine (IRB Barcelona), The Barcelona Institute of Science and Technology, Barcelona, Spain 3Barcelona Supercomputing Center, Barcelona, Spain. Correspondence to: Alexis Molina _<_ alexis.molina@nostrumbiodiscovery.com _>_ . 

and versatile, taking on multiple roles within cells. It acts not only as the messenger that conveys genetic instructions from DNA to the protein synthesis machinery (mRNA) but also as a regulator of gene expression through molecules like microRNAs (miRNAs) and small interfering RNAs (siRNAs) (Shang et al., 2023). Additionally, some RNAs function as catalysts in biochemical reactions, exemplified by ribozymes (Weinberg et al., 2019). These unique structural and functional properties enable RNA to influence nearly every aspect of cellular biology, making it essential to both fundamental life processes and modern medical applications. 

Recent breakthroughs in RNA biology have opened new avenues for therapeutic interventions, turning RNA into a powerful tool for combating diseases previously considered undruggable by conventional treatments. RNA therapeutics, such as RNA interference (RNAi) for gene silencing and mRNA vaccines that instruct the immune system, offer immense potential. The rapid development and deployment of mRNA vaccines during the COVID-19 pandemic showcased the speed, flexibility, and effectiveness of RNA technology in addressing global health crises (Chaudhary et al., 2021). Beyond vaccines, RNA-based therapies are being explored to treat a wide range of conditions, including genetic disorders, cancer, neurodegenerative diseases, and metabolic syndromes. Techniques like antisense oligonucleotides (ASOs), siRNAs, and RNA aptamers leverage RNA molecules to modulate gene expression, inhibit harmful proteins, or even repair genetic mutations (Zhu et al., 2022). Furthermore, RNA-guided genome editing tools, such as CRISPR-Cas systems, represent a new frontier in precision medicine by targeting RNA directly and offering unparalleled specificity in gene modulation without permanently altering DNA (Fellmann et al., 2017). 

However, despite these advancements, challenges remain particularly in enhancing RNA stability, improving delivery mechanisms, and reducing off-target effects (Saw & Song, 2024). As RNA-mediated therapies advance, there is an increasing need for methodologies that not only rationalize RNA behavior and properties but also scale effectively to meet the demands of the field. Computational biology plays a critical role in predicting RNA behavior prior to experi- 

1 

**Character-level Tokenizations are Powerful Priors for RNA Foundation Models** 

mental validation. Several software tools have been developed to predict RNA features, with ViennaRNA (Lorenz et al., 2011) being one of the most prominent. While the primary focus of RNA tool development has been on predicting properties, molecular simulations have played a crucial role in studying RNA’s dynamic behavior and validating its secondary and tertiary structures (Sponer et al., 2018). However, these simulations are often resource-intensive, requiring significant engineering expertise and deep knowledge of the modeled systems. Moreover, they may not always provide the resolution needed to capture the full complexity of RNA behavior. 

In contrast, the emergence of artificial intelligence in RNA research holds the promise of expanding the field, offering appealing opportunities that surpass traditional computational methods. AI models, especially at the inference stage, are dramatically more efficient to run and can tackle a vast array of tasks, many of which can be learned directly from RNA sequence data alone. While protein language models (pLMs) have revolutionized our understanding of protein folding, function, and design with models like Evolutionary Scale Modeling (ESM) (Lin et al., 2023) excelling in applications ranging from drug discovery to protein engineering, AI applications for RNA have developed more gradually. Protein models have rapidly expanded their use cases, whereas RNA-focused models have often specialized in narrower tasks, such as predicting RNA splicing patterns or optimizing codon usage, limiting their broader impact. 

Recent efforts to create general-purpose RNA models show promise but still lag behind the advances seen in protein modeling. Even the most advanced RNA models, which have achieved state-of-the-art performance in areas like secondary structure prediction (Penic et al.´ , 2024), have yet to achieve the transformative success that AI has brought to protein science. 

This work aims to take a step toward establishing a robust RNA foundation model, ChaRNABERT, capable of performing a wide range of downstream tasks. Our approach is built on two core concepts: first, utilizing learnable tokenization to move beyond human-curated motif-selection, which may not be optimal for a biomolecule like RNA; and second, training on a diverse set of RNA types to ensure the model’s ability to generalize across different types and tasks. To assess the ChaRNABERT’s performance in relevant scenarios, we evaluate its performance on an standardized benchmark, expand the benchmark with additional tasks, and test its capabilities in high-impact applications such as aptamer interaction prediction. 

## **2. Related Work** 

The rapid advancement of RNA language models has tried to mirror the transformative impact of language models in protein science, aiming to decode the ”language” of RNA sequences. These models endeavor to capture the underlying patterns, structural motifs, and functional elements inherent in RNA, thereby facilitating breakthroughs in structure prediction, functional annotation, and therapeutic design. The progression of these models reflects a concerted effort to overcome the unique challenges posed by RNA’s structural diversity and functional versatility. 

Early pioneers in this field, such as RNA-FM (Chen et al., 2022) and RNABERT (Akiyama & Sakakibara, 2022), laid the foundational groundwork for RNA language modeling. RNA-FM was one of the first general-purpose models designed for non-coding RNA (ncRNA) sequences. RNA-FM, a 100M parameter model, was trained on a previous RNAcentral release, encompassing 23 million samples. This model demonstrated the potential of language models to learn directly from RNA sequences, enabling tasks like secondary structure prediction and functional annotation. Concurrently, RNABERT emerged with a focus on structural alignment and clustering of ncRNA. By incorporating partial multiple sequence alignments from RNAcentral and the Rfam 14.3 dataset, totaling over 762 thousand sequences, RNABERT leveraged evolutionary information to enhance its ability to discern structural similarities among RNA molecules. This integration of evolutionary data marked a step toward understanding RNA structure-function relationships with a special focus over clustering and alignment. 

Building on these foundations, models like UNI-RNA (Wang et al., 2023) sought to scale up both in model complexity and dataset size. UNI-RNA featured 400M parameters and was trained on an expansive dataset of 1 billion sequences from RNAcentral, the Nucleotide Collection (nt), and Genome Warehouse (GWH). Aiming to be a universal RNA model, UNI-RNA endeavored to capture a broad spectrum of RNA types and functions, enabling the modeling of very long RNA sequences without truncation. 

Application specific models also made significant contributions. RNA-MSM (Zhang et al., 2023) introduced a novel approach by directly utilizing evolutionary information from multiple sequence alignments to model ncRNA sequences, benchmarking a diverse array of dowstream tasks. SpliceBERT (Chen et al., 2024b) addressed the critical aspect of RNA splicing in precursor messenger RNA (pre-mRNA), aiding in the prediction of splice sites and alternative splicing events. These advancements underscored the importance of specialized models in tackling specific biological questions. 

Models like CodonBERT, UTR-LM, and 3UTRBERT (Ren 

2 

**Character-level Tokenizations are Powerful Priors for RNA Foundation Models** 

et al., 2024b; Chu et al., 2024; Yang et al., 2024) focused on different regions of mRNA, capturing codon usage patterns and post-transcriptional regulation mechanisms mediated by untranslated regions (UTRs). CodonBERT, concentrated exclusively on the coding sequences (CDS) of mRNA, employing codon-level tokenization to capture patterns crucial for gene expression optimization. UTR-LM and 3UTRBERT specialized in the 5’ and 3’ UTRs, respectively, enhancing our understanding of mRNA expression, translational efficiency, and gene regulation mediated by UTRs. 

BigRNA (Celaj et al., 2023) diverged from sequence-based models by integrating genomic context and utilizing thousands of genome-matched datasets. This approach underscored the importance of multi-omics data in capturing the complexity of RNA regulation in different cellular contexts, moving beyond sequence information to include expression patterns and regulatory interactions. 

Despite these advancements, a noticeable gap remained when compared to the transformative impact of language models in protein science. Many existing RNA models were specialized or limited in scope, hindering their generalizability and broader applicability. Addressing this challenge, RiNALMo (RNA Integrated Language Model Optimization) (Penic´ et al., 2024) emerged as a notable milestone in RNA language modeling. RiNALMo was designed to bridge this gap by providing a comprehensive and versatile framework capable of capturing the full complexity of RNA sequences and structures. This model employed a deep transformer-based architecture with attention mechanisms tailored specifically for RNA. 

One of the key introductions of RiNALMo was its pretraining strategy. The model was trained on an extensive and diverse dataset that included a wide array of RNA sequences from databases such as RNAcentral, as well as experimentally derived structural data. This multimodal training approach allowed RiNALMo to learn rich representations that encapsulate both linear sequence information and three-dimensional conformations of RNA, bridging the gap between sequence and structure. Moreover, RiNALMo introduced a modification in comparison to standard tokenization methods that went beyond simple nucleotide or codon representations. By utilizing k-mer embeddings and incorporating secondary structure annotations, the model could understand folding patterns and motifs crucial for RNA function. 

In practical applications, RiNALMo set new benchmarks across multiple RNA-related tasks. It achieved state-of-theart results in secondary and tertiary structure prediction, surpassing previous models in accuracy and reliability. Additionally, RiNALMo demonstrated exceptional capabilities in predicting RNA-protein and RNA-RNA interactions, key for understanding cellular processes and developing RNA- 

based therapeutics. 

RNA language modeling currently lacks a foundational model that can handle a wide range of tasks through a straightforward token-masking framework without depending on task-specific data or dedicated pre-processing. Such a model would excel at efficiently learning from the intrinsic structure of RNA sequences. 

To move away from imposed biases, we propose a new tokenization strategy. Instead of relying on single nucleotides, codons, or static k-mers, which each bring arbitrary assumptions and fixed nucleotide groupings, we introduce a learnable tokenization scheme that adapts to capture sequence details at multiple levels of granularity. Paired with a BERT-like transformer optimized for contextual understanding, this approach achieves competitive or superior performance relative to larger, task-specific RNA models while substantially reducing parameter demands. 

## **3. Methods** 

## **3.1. ChaRNABERT architecture** 

The ChaRNABERT (CRB) architecture is designed to be able to capture both fine-grained nucleotide details and broader contextual relationships efficiently, optimized for understanding the complex structures of RNA. At its core, CRB employs a modified Gradient-Based Subsequence Tokenization (GBST) (Tay et al., 2022), paired with a bidirectional BERT encoder (Devlin et al., 2019). This combination allows the model to dynamically identify and emphasize biologically relevant subsequences without the constraints of a predefined vocabulary. Simultaneously, it captures the long-range dependencies and bidirectional context crucial for accurately modeling RNA structures and functions. 

## **3.2. Character-level tokenization** 

To effectively model subsequence information directly from nucleotide-level inputs, we employ a ”soft” subword tokenization approach from character-level inputs. The original idea behind this approach is to allow the model to learn latent subsequence segmentations by dynamically selecting the most appropriate subsequence block at each character position during training procedure. 

This key idea is extended through the enumeration of offsets in the sequences in a sliding window manner, as to model the equivalent of open reading frames (ORFs). The learnable combination of both approaches allows us to dynamically select the best tokenization possible for each of the nucleotides and whether or not to take into account the local environment of the sequence. 

We also differ from the original implementation in the removal of the downsampling procedure, as single nucleotide 

3 

**Character-level Tokenizations are Powerful Priors for RNA Foundation Models** 

**==> picture [487 x 180] intentionally omitted <==**

_Figure 1._ ChaRNABERT’s architecture. We train our models utilizing two datasets: one with exclusively non-coding sequences and another that combines both coding and non-coding sequences. Through Gradient-Based Subsequence Tokenization (GBST), the model learns optimal tokenization patterns for RNA sequences. ChaRNABERT employs a standard BERT transformer encoder, accommodating an input context of up to 8,190 nucleotides, and is trained using a masked language modeling objective to capture sequence information. 

resolution is highly desirable for several downstream applications. 

## 3.2.1. CONSTRUCTING CANDIDATE SUBSEQUENCE EMBEDDINGS 

Given an input sequence of nucleotides, they are embedded as a tensor **X** _∈_ R _[L][×][d]_ , where _L_ is the sequence length and _d_ is the nucleotide embedding dimension. To this individual representation GBST applies a one-dimensional depthwise convolution of kernel size equal to the maximum block size _M_ , that acts as a smoothing operation, encouraging block level representations and allowing model to consider small shifts in the starting positions of blocks and the influence of non-adjacent nucleotides to some extent. 

**==> picture [169 x 13] intentionally omitted <==**

example, for block size of one it obtains single nucleotides representations, whereas for block size two it is able to extract information from each pair of nucleotides starting from position 0 and position 1. This is continued up to the maximum block size _M_ . 

**==> picture [174 x 19] intentionally omitted <==**

## 3.2.2. FORMING LATENT SUBSEQUENCE REPRESENTATIONS 

To determine the most suitable subsequence block and offset at each nucleotide position, the approach introduces a scoring network _FR_ : R _[d] →_ R. This network computes a scalar score _pb,i_ for each candidate **X** _b,i,o_ , reflecting the model’s confidence in selecting that representation: 

Afterwards, we generate candidate subsequence blocks by enumerating contiguous and overlapping spans of nucleotides up to a maximum block size _M_ . For each block size _b_ (where 1 _≤ b ≤ M_ ), we construct subsequence blocks **X** _b,i_ starting at position _i_ by applying a pooling function over the embeddings of the nucleotides in the block: 

**==> picture [161 x 19] intentionally omitted <==**

where _F_ : R _[b][×][d] →_ R _[d]_ is a non-parametric pooling function, in our case a sum pooling, that aggregates the embeddings within the selected subsequence into a single vector. 

This procedure is also repeated for _b −_ 1 offsets _o_ of 1 for each of the block sizes in a sliding window manner. For 

**==> picture [163 x 19] intentionally omitted <==**

We then compute a softmax over the scores for all representation sizes at position _i_ , producing a probability distribution _Pi_ over the candidate blocks and offsets: 

**==> picture [196 x 11] intentionally omitted <==**

This probabilistic weighting allows the model to softly select among the candidate representations based on their scores. 

To enhance the model capabilities of capturing global context in the initial representation selection, we decided to incorporate the position-wise score calibration procedure from the original implementation. This layer computes a 

4 

**Character-level Tokenizations are Powerful Priors for RNA Foundation Models** 

pseudo self-attention score between the different positions, encouraging the model to learn consensus among representation selection across the entire sequence. Specifically, updates are applied to the representation scores _P_ using a self-attention mechanism without additional projections: 

**==> picture [168 x 13] intentionally omitted <==**

We introduce a few other common architectural modifications, namely SwiGLU’s non-linearities (Shazeer, 2020), Rotary Positional Encodings (ROPE) (Su et al., 2024), Query Key Normalization (QKNorm) (Dehghani et al., 2023) and Flash Attention 2 (Dao, 2024). 

**==> picture [198 x 11] intentionally omitted <==**

where the Swish function is defined as: 

where _P_ ˜ is the consensus probability matrix. _P ∈_ R _[L][×][M]_ is the matrix of block probabilities, and 

The latent subsequence representation at position _i_ is obtained by computing a weighted sum of the candidate representation embeddings, using the probabilities from the modified probability matrix as weights: 

**==> picture [175 x 31] intentionally omitted <==**

This operation effectively allows the model to learn a soft subsequence segmentation, where each nucleotide position contributes to the final representation based on the likelihood of various block sizes and offsets. This soft selection mechanism ensures that the entire process is differentiable, enabling data-driven changes in the tokenization scheme during the training procedure and end-to-end training of the model. 

Overall, by integrating GBST into our model, we leverage the strengths of subword representations while maintaining the flexibility, adaptability and resolution of nucleotide-level processing. 

## **3.3. Bidirectional BERT encoder** 

As the main architecture we employ a BERT-based model with a few improvements. This model is a transformer encoder that enables bidirectional context learning through a self-attention mechanism and pre-training objectives. Each input token is mapped to an embedding and tokenized, combined with a positional encoding to maintain token order, and passed through multiple layers of the encoder. The core mechanism in each layer is _multi-head self-attention_ (multiheads are omited from all equations for clarity), where for each token _i_ , its attention with all tokens _j_ in the sequence is computed as: 

**==> picture [207 x 25] intentionally omitted <==**

where _Q_ = _XWQ_ , _K_ = _XWK_ , and _V_ = _XWV_ are linear projections of the input _X_ , i.e. token embeddings, and _dk_ is the dimensionality of the keys/queries. 

**==> picture [160 x 11] intentionally omitted <==**

and _σ_ is the standard sigmoid non-linearity. 

**==> picture [153 x 22] intentionally omitted <==**

SwiGLU non-linearities are a combination of the Swish and Gated Linear Unit (GLU) non-linearities that have shown improved performance over its individual parts or classical functions like ReLU. 

We additionally move away from absolute positional encodings and introduce ROPE to our model, which has been shown to increase performance and length generalization capabilities in comparison with absolute and other relative positional encodings. This approach is based upon a rotation mechanism, where positions in the sequence are represented as rotations in the embedding space. 

**==> picture [242 x 70] intentionally omitted <==**

with to the following values for _θ_ to add the the long-term decay property between the relative positions to the positional encoding. 

**==> picture [155 x 12] intentionally omitted <==**

Moreover, to reduce the amount of training instabilities and loss spikes we decide to introduce QKNorm, effectively reducing the growth of the attention logits, which we found was a cause of instability in our training procedure. This mechanism applies a LayerNorm (LN) to the output of the Query and Key linear transformations. 

**==> picture [214 x 25] intentionally omitted <==**

Lastly, we include the hardware-aware Flash Attention 2 algorithm, allowing for an efficient increase of our context 

5 

**Character-level Tokenizations are Powerful Priors for RNA Foundation Models** 

window and accelerated computation during training and inference. 

## **4. Pretraining** 

## **4.1. Masking strategies** 

Typically, BERT’s pre-training uses a masked language model (MLM) objective, where a random subset of tokens is replaced with a special mask token. The model is trained to predict the original tokens based on both preceding and following context, forcing it to encode bidirectional information. The prediction of the masked token is computed as: 

**==> picture [194 x 11] intentionally omitted <==**

where _hi_ is the hidden state of token _i_ after passing through multiple self-attention layers, and _Wo_ is a learned output projection matrix. 

Learning from more complex corruption schemes can enhance a model’s ability to capture complex patterns and dependencies, therefore we chose to incorporate the UL2 (Unifying Language Learning) (Tay et al., 2023) paradigm into our training regimen. UL2 is a pre-training framework that unifies various language modeling objectives to create a more versatile and robust language model. 

It introduces a novel masking strategy that combines different types of denoising objectives. These include shortspan masking (S-denoising), extreme-span masking (Xdenoising), and retrieval-augmented masking (R-denoising). S-denoising is similar to BERT’s MLM objective, where individual tokens or short spans are randomly masked within the input sequence, and the model learns to predict these masked tokens using bidirectional context. X-denoising involves masking longer contiguous spans of text, which forces the model to understand and reconstruct larger chunks of information, thereby enhancing its ability to handle longer dependencies. R-denoising trains the model in an autoregressive fashion, predicting future tokens based on past context, akin to models like GPT. 

UL2 employs a shared g-masked token between the strategies to replace the masked spans, providing a unified way for the model to identify and reconstruct the missing information regardless of the span length. These strategies are selected based on a predefined sampling strategy, exposing the model to the different denoising strategies along the training process. 

This process involves preparing the input by selecting a mode (S, X, or R) according to a series of specified probabilities and masking the input text accordingly. The model processes the masked input to generate hidden states for 

each token, and for the masked positions, it predicts the original tokens using the surrounding context. The training objective is to minimize the cross-entropy loss between the model’s predictions and the actual masked tokens across all modes. Therefore the prediction for each masked token _i_ can be computed in the same way as the MLM objective (see Eq.15). 

By leveraging UL2 masking, the model benefits from enhanced context understanding, versatility, and improved generalization. First, training on both short and long spans allows the model to comprehend and generate text over varying lengths, improving its understanding of context and long-range dependencies. Second, the combination of bidirectional and autoregressive objectives enables the model to perform well on a wide range of tasks.Last, exposure to different types of denoising tasks helps the model generalize better to unseen data and tasks. 

## **4.2. RNA datasets** 

For our study, we employed RNAcentral (Consortium, 2020) as the primary source for non-coding RNA sequences in our training dataset. RNAcentral is an extensive repository that consolidates non-coding RNA data from multiple expert databases, providing a unified and comprehensive resource. The dataset encompasses a diverse range of RNA families, including but not limited to: microRNAs (miRNAs), small nuclear RNAs (snRNAs), small nucleolar RNAs (snoRNAs), transfer RNAs (tRNAs), ribosomal RNAs (rRNAs), long non-coding RNAs (lncRNAs), Piwi-interacting RNAs (piRNAs), and small interfering RNAs (siRNAs). In total, RNAcentral contributed approximately 31 million non-coding RNA sequences to our dataset, offering a rich and varied collection for training our models. 

To enable a comprehensive analysis that includes both noncoding and coding sequences, we expanded our dataset by incorporating coding sequences from RefSeq (Reference Sequence) database at the National Center for Biotechnology Information (NCBI) (O’Leary et al., 2016). Specifically, we added 31 million coding sequences to our dataset. This augmentation resulted in a balanced and extensive dataset comprising both non-coding and coding sequences, which is crucial for training robust models capable of distinguishing between the two types. 

## **4.3. Model sizes** 

To assess the impact of model size on performance and explore scalability in RNA sequence analysis, we trained models with parameter counts mostly aligned with the main ESM models, specifically developing models with approximately 8M, 33M, 50M, 100M, 150M, and 650M parameters. 

Our exploration of scaling effects, both with and without 

6 

**Character-level Tokenizations are Powerful Priors for RNA Foundation Models** 

GBST, involved training these models to examine the combined impact of character-level tokenization with the BERT encoder. This investigation not only focuses on MLM/UL2 loss performance but also evaluates the models’ effectiveness on downstream tasks and generalization capabilities. 

Despite we investigate scaling parametrically (see Section 5.3), we chose to train models at these specific sizes as a baseline, even though it may not represent the optimal approach for all scenarios. This decision allows us to better analyze the interaction between model size and GBST. Our objective is to understand how these factors influence not only loss metrics but also broader performance across downstream applications. 

For a thorough analysis, all model sizes were trained on two datasets: 31 million non-coding RNA sequences from RNAcentral and the combination of this dataset and the 31 million coding sequences from RefSeq. 

All the models are trained in BF16 precision using Distributed Data Parallel with the DeepSpeed (Rasley et al., 2020) and ZeRO (Rajbhandari et al., 2020) frameworks for maximum optimization of computational resources. 

|**Parameters**|**num**<br>~~**l**~~**ayers**|**d**|~~**m**~~**odel**|**num**<br>~~**h**~~**eads**|
|---|---|---|---|---|
|8M|6||320|20|
|33M|12||480|20|
|50M|15||500|20|
|100M|23||600|20|
|150M|30||640|20|
|650M|33||1280|20|



_Table 1._ Dimensions by model parameters of ChaRNABERT models. 

## **5. Experiments** 

In this section, we show several analyses on the factors that influence the performance of ChaRNABERT in order to identify the settings that provide the best performance of the model as well as to identify the optimal trade-off between performance and computational cost. 

Advances in large language models (LLMs) have been driven by scaling up parameters, enhancing their applications in natural language processing (NLP), as detailed by the studies of (Kaplan et al., 2020) and (Hoffmann et al., 2022). While scaling studies have also progressed in fields like pLMs (Serrano et al., 2024), with research investigating model size effects, a comprehensive analysis of LLM scaling applied to RNA remains underexplored. Works such as RiNALMo (Penic et al.´ , 2024) have examined performance differences under variations of the parameter count, yet a 

detailed investigation of RNA-specific scaling laws is still absent. This analysis aims to bridge that gap, using ChaRNABERT as an initial model to guide future large-scale RNA LLM research. 

First, we explore how various learning rates and context window sizes affect ChaRNABERT’s performance across model sizes, aiming to understand the impact of key hyperparameters. Next, we assess the model’s efficiency with datasets of different sizes to evaluate the effects of data scaling. Finally, we analyze computational efficiency by measuring the impact of increased floating-point operations (FLOPs) on model improvements. Throughout, we follow (Hoffmann et al., 2022)’s scaling principles and compare tokenization strategies, highlighting the performance gains of using GBST over embeddings alone. 

## **5.1. Impact of learning rate and context window** 

We analyzed the impact of using different learning rates and context window sizes on three models of different sizes: 5 million, 50 million, and 100 million parameters, using a dataset composed of 31 million non-coding sequences extracted from RNACentral (Consortium, 2020). 

For each model size, three learning rates were tested, selected on the basis of the number of parameters in the model. Specifically, for the 5M and 50M parameter models, the learning rates tested were 5e-4, 1e-4, and 5e-5. For the 100M parameter model, the learning rates tested were 1e-4, 5e-5, and 1e-5. We choose different learning rates per model size in order to avoid training instabilities. The aforementioned tests permitted an evaluation of the influence of the learning rate on convergence. 

In general, it was observed that in smaller models (Table 2), such as the 5 million parameter model, higher learning rates, 5e-4 or 1e-4, achieved a slightly lower loss compared to lower rates like 5e-5. Nevertheless, these gains, while present, were not substantial. In the middle models, such as the 50M parameter model (Table 3), learning rates such as 1e-4 or 5e-5 achieved lower losses compared to higher learning rates like 5e-4 which resulted in high instability. For larger models, such as 100M model (Table 4), higher learning rates, 1e-4 and 5e-5, similarly resulted in a lower loss compared to 1e-5. However, upon examining the convergence curves, lower learning rates helped to avoid instability in mid and large-sized models. 

|**Model — Learning Rate**|**5e-4**|**1e-4**|**5e-5**|
|---|---|---|---|
|EM|0.508|0.580|0.639|
|GBST|0.498|0.537|0.581|



_Table 2._ Comparison of Final Loss by Learning Rate - Model Size 5M 

7 

## **Character-level Tokenizations are Powerful Priors for RNA Foundation Models** 

|**Model — Learning Rate**|**5e-4**|**1e-4**|**5e-5**|
|---|---|---|---|
|EM|3.516|0.437|0.469|
|GBST|19.52|0.434|0.450|



_Table 3._ Comparison of Final Loss by Learning Rate - Model Size 50M 

|**Model — Learning Rate**<br>EM|**1e-4**<br>0.446|**5e-5**<br>0.465|**1e-5**<br>0.640|
|---|---|---|---|
|GBST|0.454|0.460|0.577|



_Table 4._ Comparison of Final Loss by Learning Rate - Model Size 100M 

To explore how context window size affects performance, tests were conducted with window sizes of 8192, 4096, 2048 (Figure 2). For RNA language models, the context window is especially relevant due to the biological nature of the sequences processed by these models. Interactions, such as base pairing and secondary structures, can be scattered throughout the sequence, making it essential that the model is able to capture a context wide enough to identify relevant patterns. 

**==> picture [235 x 188] intentionally omitted <==**

_Figure 2._ Performance comparison with different context windows. We present the final exponential moving average (EMA) loss results for two tokenisation methods, EM (dashed lines) and GBST (solid lines), evaluated in different model size configurations, which are plotted in logarithmic scale on the X-axis. Each colour indicates a different context window length (2048, 4096 and 8192). 

The results in Figure 2, reveal a consistent trend for both tokenization strategies: single nucleotide embedding (EM) and GBST. The curves generally follow a U-shaped pattern, indicating that for each sequence size there is an optimal 

point at which the model reaches its minimum loss. After this point, further increase in model size result in diminishing returns. This saturation point appears to be around 30 to 50 million parameters, beyond which there is no significant improvement in performance, and the loss tends to increase slightly. 

One notable aspect of these results is that, despite the existence of some differences between the context window sizes, these are not pronounced enough to conclude that one size is clearly superior to another in terms of performance. Nevertheless, is noteworthy that, in models with EM tokenization, smaller window sizes (2048 and 4096) tend to achieve lower final losses compared to larger windows such as 8192, suggesting that a smaller window might be more effective in certain cases. This indicates that, although the size of the context window has some impact, this seems to be more limited, especially when GBST tokenization is used. 

## **5.2. Varying token counts** 

We also aimed to identify the impact of token count in model performance. We retained the three model sizes, 5M, 50M and 100M parameters, and generated datasets of varying sizes: 15M, 66M, 100M and 150M sequences which by the average number of tokens per sequence correspond to 2.4B, 10.9B, 16.5B, and 24.8B tokens respectively. 

Since the amount of non-coding sequences is limited, we included both coding and non-coding, extracted from the MARS (Chen et al., 2024a) sequence database. The sequences were randomly selected. In Figure 3, the loss obtained per model size and per dataset for both tokenization methods, GBST and EM, is shown. 

From the results displayed in Figure 3, it can be observed that the size of the dataset has a visible but not substantial impact on the overall performance of the model. In both GBST and EM tokenization experiments, the losses decreased slightly as the dataset size increased, but these improvements were not substantial enough to drastically improve the performance of the models. Furthermore, for both tokenization techniques, a clear U-shaped trend is still observed in the plots, suggesting that model performance can saturate at around 30M to 50M parameters, regardless of the size of the dataset used. 

Based on the analysis conducted, it is clear that while learning rate and context window size have some impact on performance, the factor that most significantly affects ChaRNABERT’s performance is the size of the model. Larger models tend to perform better up to a certain point, after which performance gains become marginal, and in some cases, loss even increases slightly. In the following section, we will further explore this by conducting a detailed study 

8 

**Character-level Tokenizations are Powerful Priors for RNA Foundation Models** 

**==> picture [235 x 222] intentionally omitted <==**

_Figure 3._ Performance comparison across data sizes. The figure displays the final EMA loss for two tokenization methods, EM (dashed lines) and GBST (solid lines), evaluated across various model sizes (plotted in logarithmic scale on the X-axis). Different colors represent distinct data sizes (15M, 66M, 100M, and 150M of sequences). 

on model scaling, with the aim of understanding how the number of parameters influences performance and identifying the optimal scaling strategies for ChaRNABERT. 

**==> picture [235 x 200] intentionally omitted <==**

_Figure 4._ FLOPs vs. training loss across model sizes. We show the relationship between computational cost (FLOPs, on a logarithmic scale, X-axis) and training loss (Y-axis) for models of varying sizes. 

## **5.3. Increasing model size** 

We follow Hoffmann et al. (2022) to fit a parametric loss function. Using the data collected during the experimental phases, we fit the power laws to establish the relationships _Nopt ∝ C[a]_ and _Dopt ∝ C[b]_ , where _N_ is the model size, _D_ is the number of tokens, and _C_ represents the computational budget in FLOPs[1] . The exponents _a_ and _b_ were determined based on the fitted parameters, of the scaling law: 

**==> picture [177 x 22] intentionally omitted <==**

Here, _N_ is the number of model parameters, _D_ is the size of the data set (in tokens), and _E_ captures the natural entropy of the text (ideal loss). The terms with _A_ and _B_ reflect the deviation of the model from the ideal loss, due to the limited size of the model and data. The exponents _α_ and _β_ determine the impact of model and dataset size on the loss[2] . 

We fit the expression in Eq. 16 following (Hoffmann et al., 2022)[3] . In particular, we utilized the most optimal results obtained for each model size from the experiment described in Section 5.2. This analysis was intended to capture the effects of both model size and dataset size on the model performance. 

We found that for both GBST and EM, the final loss decreases predictably as the model parameters increase (Figure 11), following a general trend of improvement with larger models. However, in both cases, improvements plateau or even cease to be significant once a certain parameter threshold is exceeded, particularly around 30 to 50 million parameters. 

From the obtained parameters we derived the power-law exponents for model size and token count as a function of compute _Nopt ∝ C_[0] _[.]_[2279] and _Dopt ∝ C_[0] _[.]_[7720] . A key finding is that the optimal model size scales sublinearly with the compute budget. Specifically, the relationship _Nopt ∝ C_[0] _[.]_[2279] indicates that the model size grows at a slower rate than the compute budget. In contrast, the optimal number of training tokens scales superlinearly with compute. The relationship _Dopt ∝ C_[0] _[.]_[7720] shows that, as compute grows, the number of training tokens increases more rapidly than the model size. 

We observe that model performance improves rapidly with increased compute at first, but after a certain threshold, approximately 10[16] FLOPs, the improvements in training loss begin to plateau (Figure 4). This trend suggests that, while scaling up model size and compute provides significant 

- 1FLOPs computation is equivalent to the one defined in Hoff- 

- mann et al. (2022) and can be found at Appendix B. 

2 Parameter counts for our models are defined at Appendix C. 

- 3Detailed procedure can be found at Appendix D. 

9 

**Character-level Tokenizations are Powerful Priors for RNA Foundation Models** 

|**Task**|**SSP**|**CMP**|**DMP**|**SSI**|**SPL**|**APA**|**NcRNA**|
|---|---|---|---|---|---|---|---|
|**Metric**|F1|P@L_R_|_R_2|F1|_R_2|ACC||
|Baseline|0.59_±_0.00|**0.60**_±_**0.01**|0.45_±_0.00|0.38_±_0.00|–|0.67_±_0.01|0.89_±_0.00|
|RNA LM|0.69_±_0.01|**0.60**_±_**0.07**|0.56_±_0.00|0.42_±_0.00|–|0.73_±_0.85|0.97_±_0.00|
|RiNALMo|**0.72**_±_**0.01**|0.49_±_0.06|0.59_±_0.04|0.39_±_0.01|**0.96**_±_0.01|**0.82**_±_**0.01**|**0.98**_±_**0.01**|
|CRB-8M|0.61_±_0.06|0.54_±_0.03|0.59_±_0.03|**0.43**_±_**0.00**|0.93_±_0.00|**0.83**_±_**0.01**|0.95_±_0.00|
|CRB-33M|0.52_±_0.15|0.56_±_0.02|0.60_±_0.04|**0.43**_±_**0.00**|0.93_±_0.00|**0.82**_±_**0.00**|0.95_±_0.00|
|CRB-50M|0.66_±_0.06|**0.59**_±_**0.01**|**0.61**_±_**0.02**|**0.43**_±_**0.00**|0.94_±_0.00|**0.83**_±_**0.00**|0.96_±_0.01|



|**Task**|**Modif**|**MRL**|**VDP**|**PRS**|**CRI-On**|**CRI-Off**|
|---|---|---|---|---|---|---|
|**Metric**|AUC|_R_2|MCRMSE|_R_2|SC||
|Baseline|**0.95**_±_**0.01**|0.84_±_0.00|0.33_±_0.00|0.55_±_0.01|0.27_±_0.01|**0.12**_±_**0.00**|
|RNA LM|**0.95**_±_**0.00**|0.85_±_0.00|0.31_±_0.00|**0.58**_±_**0.01**|0.35_±_0.00|0.05_±_0.01|
|RiNALMo|0.76_±_0.09|0.86_±_0.01|**0.23**_±_**0.01**|0.47_±_0.02|0.39_±_0.07|0.01_±_0.04|
|CRB-8M|0.94_±_0.00|0.86_±_0.02|0.25_±_0.00|0.52_±_0.01|0.37_±_0.01|0.11_±_0.00|
|CRB-33M|0.94_±_0.00|**0.90**_±_**0.00**|0.25_±_0.01|0.52_±_0.01|**0.39**_±_**0.01**|0.11_±_0.00|
|CRB-50M|**0.95**_±_**0.00**|**0.90**_±_**0.00**|0.25_±_0.00|0.45_±_0.01|0.35_±_0.00|0.11_±_0.01|



_Table 4._ Tasks and their associated metrics, with model performance values across six different models. Baseline corresponds to the best performing LSTM, CNN, or ResNet as stated in BEACON. RNA LM corresponds to the best performing RNA language model in BEACON. We report performance of ChaRNABERT model of sizes 8M, 33M, and 50M parameters. Average performances and standard deviations were computed over five independent runs. **Bold** measures correspond to the best performing model(s) for the given tasks under a Bonferroni-corrected t-test (p-value _<_ 0.05). 

early gains, we rapidly find a model size as a point where increasing parameter count yields diminishing returns. 

## **6. Assessing CRB’s performance in downstream applications** 

## **6.1. BEACON benchmark** 

**Implementing BEACON benchmark.** We leverage BEACON (BEnchmArk for COmprehensive RNA tasks and language models) to assess the performance of the CRB models in downstream tasks (Ren et al., 2024a). BEACON is the first comprehensive benchmark designed to evaluate deep learning methods for RNA analysis, encompassing 13 tasks across structural analysis, functional studies, and engineering applications. BEACON evaluates both traditional models such as CNNs, ResNets, and LSTMs, as well as advanced RNA foundation models like RNA-FM and RNA-BERT. 

For each downstream task in the BEACON benchmark, we integrated a head module and trained it alongside the CRB architecture. The choice of the head module was based on the best benchmark available, either from BEACON or RiNALMo, depending on the type of task. ChaRNABERT successfully matched or exceeded the reference baselines for most downstream tasks, as shown in Figure 5 and Table 4. Multiple training runs were conducted for each task. 

We fine-tuned models of different sizes, dataset compositions and masking strategies, starting from the checkpoint corresponding to the first epoch of pre-training. A more detailed explanation of the implementation of BEACON’s downstream tasks can be found at Appendix A. For a more fair comparison, we add RiNALMo’s 650M model to the BEACON benchmark. 

**CRB performs competitively on all tasks compared with the best RNA LM.** In Figure 5 we show the performance of the best model configuration for each downstream task relative to the goal metric, obtained from BEACON benchmark or RiNALMo. For downstream tasks where the performance metric had to be maximized, the relative score was computed as the ratio between the best score obtained by CRB and the baseline score. For tasks where the metric aligns with the optimization objective (i.e., ranging from 0 to + _∞_ , where 0 is the optimal value), the relative score improvement was computed as the difference in scores relative to the baseline. 

In structural prediction tasks, CRB models demonstrate competitive performance, particularly in mapping spatial relationships essential related to RNA’s tertiary structure. In Distance Map Prediction, CRB-50M surpasses all models, effectively capturing RNA spatial patterns. Similarly, in Structural Score Imputation, CRB-33M and CRB-50M outperform other models, showcasing their precision in re- 

10 

**Character-level Tokenizations are Powerful Priors for RNA Foundation Models** 

**==> picture [235 x 229] intentionally omitted <==**

_Figure 5._ Best performance achieved by CRB relative to the corresponding baseline for each downstream task. 

constructing complex structural information despite missing data points. However, in Secondary Structure Prediction, RiNALMo, with its larger parameter count and capitalizing over a structure focused training, slightly outperforms CRB, indicating that while CRB captures structural features effectively, further optimization may enhance its capabilities in this area. 

We observe that, for functional prediction tasks, CRB models excel in discerning biologically significant RNA sequence patterns. An example, APA Isoform Prediction, CRB-8M significantly outperforms other models, precisely predicts the usage ratio of the proximal polyadenylation site (PAS). Also, the CRB-50M model performs on par with RiNALMo, effectively predicting translation efficiency across different mRNA sequences. Nonetheless, in Non-coding RNA Function Classification and Splice Site Prediction, RiNALMo slightly edges out CRB, suggesting that for tasks involving nuanced ncRNA classifications, RiNALMo’s architecture and training may better accommodate diverse functional features. 

In the engineering category, CRB models prove competitive, particularly in RNA vaccine degradation prediction, where the CRB-8M greatly outperforms reference models from the BEACON benchmark and achieves similar performance to RiNALMo. In CRISPR On-Target Prediction, CRB-33M matches top performance, revealing the model’s promise in guiding genome editing applications. However, for CRISPR Off-Target Prediction, a baseline model achieves higher accuracy than both CRB and RiNALMo, suggesting that 

**==> picture [235 x 183] intentionally omitted <==**

_Figure 6._ Best performance achieved by CRB relative to the corresponding baseline for each downstream task category. 

simpler models may more effectively avoid overfitting, particularly in capturing off-target effects that may benefit from targeted training approaches. However, it is worth noticing that the performance of CRB outperforms any other RNA LM included in this study by a large margin on this particular task. 

Overall, we emphasize CRB’s capacity to achieve competitive or state-of-the-art results with significantly fewer parameters than other models, all without requiring specialized training. This efficiency highlights the power of character-level tokenization in delivering high performance with reduced computational demands. A complete compilation of results over BEACON can be found in Table 4. 

## **Certain tasks benefit from scaling but overall impact is** 

**small.** Figure 6 presents boxplots illustrating the distribution of best scores across task categories. Notably, these distributions do not exhibit means significantly different from one, suggesting substantial variability in performance depending on the downstream task. This variability appears to lack a consistent pattern linked to task category, indicating that performance may be largely task-specific. 

We also analyzed how model performance evolved across different downstream tasks and categories in relation to model size (Figure 7). With this purpose, we normalized the performance of different model configurations with respect to the mean performance of the smallest model. For most tasks the impact of increasing the model size from 8 to 50 million is relatively small. However, there are certain instances where the scale of the impact is large enough to be taken into account. This is the case for contact map prediction, where increasing model size from 33 to 50 million 

11 

**Character-level Tokenizations are Powerful Priors for RNA Foundation Models** 

**==> picture [235 x 237] intentionally omitted <==**

_Figure 7._ Best performance achieved by CRB relative to the smallest model size for each downstream task. 

parameters causes an increase in performance of _∼_ 15%. An interesting case is the CRISPR off-target prediction task, where the model with 33 million parameters performs the worst, with significantly lower accuracy compared to models with 8 million and 50 million parameters. 

**==> picture [235 x 207] intentionally omitted <==**

_Figure 8._ Best performance achieved by CRB relative to the smallest model size for each downstream task grouped by task category. 

We further examined the impact of model size by grouping tasks into categories (Figure 8). For models between 8 and 

50 million parameters, there were no statistically significant changes in mean performance across categories. This could reflect the varied influence of model size on different tasks within each group. However, we observed greater performance variability, particularly in engineering and structural prediction tasks, suggesting that model size may have a more nuanced effect in these areas. 

## **6.2. Extending the benchmark tasks for RNA** 

Given the numerous possible downstream applications of foundational language models, we wanted to benchmark the performance of our model across a broader range of tasks to explicitly identify their strengths and weaknesses. To this end, we leveraged existing databases to construct four new datasets that probe the limits of the models’ capacity to generalize from sequence data to biologically relevant applications. 

## 6.2.1. RNA-RNA-BINDING PROTEIN INTERACTION PREDICTION 

**CLIP database** . The CLIP database identifies experimentally validated protein-RNA interactions from several experimental sources (Yang et al., 2015; Van Nostrand et al., 2020; Zhao et al., 2022). Here, we used it to generate a dataset of pairs of genomic-context RNA sequences that share a binding site for either identical or different RNAbinding proteins (RBPs), forcing the predictive model to look for possibly degenerate motifs that repeat in both sequences. To keep the difficulty of the task manageable, we selected five proteins with distinct and sufficiently different position weight matrices and abundant hits: CSTF2T, HNRNPM, KHSRP, SF3B1 and U2AF2, and chose the high-resolution eCLIP dataset as a reference. Since between any two protein-specific datasets ca. 2% of binding sites were found to overlap, we filtered the data to only extract genomic-context windows with a unique RBP binding site. Here, each sequence length was drawn from the uniform distribution between 200 and 250 nucleotides. 

We approached this task as a single-label, multi-class classification problem, mapping each sequence to one of five RNA-interacting proteins. The task-specific head consisted of a simple linear layer that mapped the class token to a tensor of size five. All CRB configurations achieved F1 scores above 80, highlighting the model’s effectiveness in capturing sequence patterns associated with recognition by these proteins. Figure 9 presents boxplots for various CRB configurations, grouped by model size and dataset type used in pretraining. We observe that there are statistically significant differences between base and extended datasets for the sizes of 33 and 50 million parameters. This shows that the expansion of the pretraining dataset with coding-RNA sequences is detrimental for performance in this downstream 

12 

**Character-level Tokenizations are Powerful Priors for RNA Foundation Models** 

task. When comparing model configurations with different sizes, the only statistically significant difference appears between the 33M model pretrained with the base dataset and the 50M model trained with the extended dataset. With the amount of data available, it is not possible to determine how model size affects models pretrained with the same dataset. However, the general tendency indicates that increasing model size is also detrimental to performance in this downstream task. 

Table 5 shows the performance of CRB along with other reference models in our study. Comparing CRB with other models, we observe that it significantly outperforms LSTM and CNN baselines, highlighting the advantages of a more complex architecture for enhanced representation in this task. CRB also surpasses RiNALMo by a statistically significant margin, demonstrating the benefits of using GBST as the tokenizer, enabling an 8M parameter model to outperform a 650M model. 

**==> picture [235 x 182] intentionally omitted <==**

_Figure 9._ Performance of different CRB configurations on the RNA-RBP interaction task. 

|**Model**|**Performance**|
|---|---|
|LSTM|0.719_±_0.006|
|CNN|0.770_±_0.054|
|RiNALMo|0.831_±_0.001|
|ChaRNABERT|**0.833**_±_**0.015**|



_Table 5._ F1 performance in the CLIP derived dataset. **Bold** measures indicate the best model for a dataset under a t-test with p-value _<_ 0.05. 

## **6.3. Predicting aptamer-protein interactions** 

An RNA aptamer is a short, single-stranded nucleic acid that can selectively bind to a specific target molecule, such as proteins, small molecules, or even entire cells. Aptamers are 

typically identified through a process known as SELEX (Systematic Evolution of Ligands by EXponential enrichment) (Tuerk & Gold, 1990), where a large, randomized library of sequences is screened to find those that bind strongly and specifically to the desired target. Aptamers are versatile molecules that can bind to various targets, including ions, small organic compounds, proteins, and even cells and viruses. Their specificity makes them highly useful across multiple fields. In diagnostics, they enable the detection of disease biomarkers, such as those in cancer and HIV, via biosensors. In therapeutics, aptamers are being developed as targeted treatments, like Macugen, approved for age related macular degeneration (Ng et al., 2006). As research tools, they help explore molecular interactions due to their precise binding capabilities. Additionally, aptamers can facilitate drug delivery by targeting and delivering therapeutic agents directly to diseased cells (Dunn et al., 2017). 

**University of Texas Aptamer Database.** We leverage the University of Texas Aptamer Database (TAD) (Askari et al., 2024) to curate a dataset of 2310 pairs of aptamerprotein interactions. The database comprises 1443 aptamer sequences and 561 different protein sequences. Since TAD only encompasses positive examples, we generated negative samples dataset by leveraging sequence dissimilarity as the primary criterion. Specifically, we ensured that the protein sequences selected for negative pairing did not share more than 50% sequence similarity with any of the positive interaction partners. We then split in training and testing sets by ensuring a maximum of 50% identity in sequence similarity between training and testing aptamer sequences. 

**==> picture [235 x 184] intentionally omitted <==**

_Figure 10._ Performance of different CRB configurations on the aptamer-protein interaction task. 

We extracted protein sequence representations using ESM650M which we used statically. In order to compress the information of the whole representation into a single di- 

13 

**Character-level Tokenizations are Powerful Priors for RNA Foundation Models** 

|**Model**|**Sequence 0.5**|
|---|---|
|LSTM|0.724_±_0.014|
|CNN|0.647_±_0.024|
|RiNALMo|0.744_±_0.015|
|ChaRNABERT|**0.791**_±_**0.018**|



_Table 6._ F1 performance in the TAD datasets. _Sequence 0.5_ corresponds to model performance in the TAD test set by sequence identity split. **Bold** measures indicate best model for a dateset under a t-test with p-value _<_ 0.05. 

mensional tensor we used 10 blocks of residual convolution followed by an adaptive average pooling. The aptamer sequence was processed by CRB and the class token was used for the following steps. Finally, the protein and RNA derived tensors are concatenated and passed through a linear layer. We used a binary cross entropy as the loss function and the F1 as main performance metric following the choices performed in the BEACON benchmark. 

Figure 10 shows the performance of different CRB configurations grouped by pretraining dataset and model size. Despite no statistically significant difference is found between any of the groups, a trend is observed. Model performance tends to increase with model size, suggesting that for this task in particular may be beneficial to further increase the size of the model. Interestingly, the CRB architecture with 50 million parameters trained with extended pretraining dataset already surpasses RiNALMo’s performance, suggesting that GBST greatly compensates the need for parameters while still allowing model improvement by increasing them (Table 6). 

## **7. Conclusion** 

In this study, we introduced ChaRNABERT, a suite of RNA foundational models that employ a learnable character-level tokenization as an inductive bias. Our evaluation across the BEACON benchmark highlights that CRB models achieve competitive or superior performance relative to existing models, often with significantly fewer parameters. 

CRB models performed well in structural prediction tasks, specifically, the CRB-50M model, surpassed larger and specialized models, demonstrating its ability to effectively learn complex structural features directly from sequence data. In functional prediction tasks, CRB models excelled at identifying modeling alternative polyadenylation site usage, essential for insights in post-transcriptional modifications. CRB models demonstrated robust performance across a wide range of tasks, with only a few areas where other models held a slight advantage. For instance, in secondary structure prediction, RiNALMo’s larger parameter count and taskspecific training provided a modest advantage. However, 

these differences were minimal, particularly given CRB’s generalistic training approach and parameter count. 

In general, increasing the CRB model size parameters did not lead to significant gains in performance across most task categories. This suggests that the advantages of scaling model size may plateau beyond a certain point, allowing CRB models to maintain efficiency without sacrificing accuracy. However, tasks such as non-coding RNA classification and distance prediction did show some performance benefits with larger model sizes, indicating that certain tasks may benefit from targeted scaling. Examining the impact of training on datasets that include both coding and noncoding sequences, we found that combining these sources can enhance CRB’s performance, particularly when paired with parameter scaling. 

With the aim of expanding current benchmarks, we also devised and implemented two additional RNA tasks: RNARBP and aptamer-protein interaction prediction. The RNARBP interaction task demonstrated CRB’s superior ability to capture RNA-binding protein motifs and structural features, surpassing both baseline models and RiNALMo in classifying RNA-protein interactions accurately. Similarly, in the aptamer-protein interaction prediction task, which involved synthetic RNA molecules engineered for high-affinity binding, CRB outperformed both standards. These results confirm that CRB models are versatile foundational models, capable of handling a broad range of RNA-related tasks across both natural biological processes and synthetic biology applications, including drug discovery. 

CRB models were able to achieve a strong and consistent performance across various tasks, with only slight differences observed in specific areas where models, with larger parameter counts and task-specific training, had a modest edge. Our findings emphasize that rethinking tokenization strategies is crucial when modeling biomolecules, as similar sequence patterns can mask vastly different functions and behaviors. The use of GBST provides a powerful inductive bias, enabling a straightforward BERT architecture to achieve competitive or superior performance with a fraction of the parameters required by other models. We hope this work sets a new direction for RNA language models, with a stronger focus on adaptable sequence representation that minimizes reliance on manually defined tokenization choices. 

## **8. Future Work** 

This preprint is a first version of this work. We aim to expand this manuscript with downstream tasks related to general RNA-protein interaction prediction, RNA inverse folding, RNA folding, and RNA sequence generation. We will also provide a more detailed comparison of model sizes, 

14 

**Character-level Tokenizations are Powerful Priors for RNA Foundation Models** 

specifically 150M and 650M and the differences in performance of MLM and UL2. 

## **Acknowledgments** 

We extend our gratitude to the PRACE-EuroHPC Joint Undertaking initiative for establishing competitive compute calls accessible to European SMEs. Part of this work was conducted under an AI and Data Intensive Applications call, awarded through the CINECA HPC network. Additionally, we would like to thank the Barcelona Supercomputing Center for organizing a competitive call to provide Spanish SMEs with access to MareNostrum 5 resources, which have also supported parts of this work. Thanks to S.T. for her support with graphics. 

## **References** 

- Akiyama, M. and Sakakibara, Y. Informative RNA base embedding for RNA structural alignment and clustering by deep representation learning. _NAR Genomics and Bioinformatics_ , 4(1):lqac012, 02 2022. 

- Askari, A., Kota, S., Ferrell, H., Swamy, S., Goodman, K. S., Okoro, C. C., Spruell Crenshaw, I. C., Hernandez, D. K., Oliphant, T. E., Badrayani, A. A., et al. UTexas aptamer database: the collection and long-term preservation of aptamer sequence information. _Nucleic Acids Research_ , 52(D1):D351–D359, 2024. 

- Celaj, A., Gao, A. J., Lau, T. T., Holgersen, E. M., Lo, A., Lodaya, V., Cole, C. B., Denroche, R. E., Spickett, C., Wagih, O., Pinheiro, P. O., Vora, P., MohammadiShemirani, P., Chan, S., Nussbaum, Z., Zhang, X., Zhu, H., Ramamurthy, E., Kanuparthi, B., Iacocca, M., Ly, D., Kron, K., Verby, M., Cheung-Ong, K., Shalev, Z., Vaz, B., Bhargava, S., Yusuf, F., Samuel, S., Alibai, S., Baghestani, Z., He, X., Krastel, K., Oladapo, O., Mohan, A., Shanavas, A., Bugno, M., Bogojeski, J., Schmitges, F., Kim, C., Grant, S., Jayaraman, R., Masud, T., Deshwar, A., Gandhi, S., and Frey, B. J. An RNA foundation model enables discovery of disease mechanisms and candidate therapeutics. _bioRxiv_ , 2023. 

- Chaudhary, N., Weissman, D., and Whitehead, K. A. mrna vaccines for infectious diseases: principles, delivery and clinical translation. _Nature reviews Drug discovery_ , 20 (11):817–838, 2021. 

- Chen, J., Hu, Z., Sun, S., Tan, Q., Wang, Y., Yu, Q., Zong, L., Hong, L., Xiao, J., King, I., et al. Interpretable RNA foundation model from unannotated data for highly accurate RNA structure and function predictions. _arXiv preprint arXiv:2204.00300_ , 2022. 

- Chen, K., Litfin, T., Singh, J., Zhan, J., and Zhou, Y. Mars 

- and rnacmap3: The master database of all possible rna sequences integrated with rnacmap for rna homology search. _Genomics, Proteomics & Bioinformatics_ , 22(1), 2024a. 

- Chen, K., Zhou, Y., Ding, M., Wang, Y., Ren, Z., and Yang, Y. Self-supervised learning on millions of primary RNA sequences from 72 vertebrates improves sequence-based RNA splicing prediction. _Briefings in bioinformatics_ , 2024b. 

- Chu, Y., Yu, D., Li, Y., Huang, K., Shen, Y., Cong, L., Zhang, J., and Wang, M. A 5’ UTR language model for decoding untranslated regions of mRNA and function predictions. _Nat. Mach. Intell._ , 6(4):449–460, April 2024. 

- Consortium, R. RNAcentral 2021: secondary structure integration, improved sequence search and new member databases. _Nucleic Acids Research_ , 49(D1):D212–D220, 10 2020. 

- Dao, T. FlashAttention-2: Faster attention with better parallelism and work partitioning. In _International Conference on Learning Representations_ , 2024. 

- Dehghani, M., Djolonga, J., Mustafa, B., Padlewski, P., Heek, J., Gilmer, J., Steiner, A. P., Caron, M., Geirhos, R., Alabdulmohsin, I., Jenatton, R., Beyer, L., Tschannen, M., Arnab, A., Wang, X., Riquelme Ruiz, C., Minderer, M., Puigcerver, J., Evci, U., Kumar, M., Steenkiste, S. V., Elsayed, G. F., Mahendran, A., Yu, F., Oliver, A., Huot, F., Bastings, J., Collier, M., Gritsenko, A. A., Birodkar, V., Vasconcelos, C. N., Tay, Y., Mensink, T., Kolesnikov, A., Pavetic, F., Tran, D., Kipf, T., Lucic, M., Zhai, X., Keysers, D., Harmsen, J. J., and Houlsby, N. Scaling vision transformers to 22 billion parameters. In _Proceedings of the 40th International Conference on Machine Learning_ , volume 202 of _Proceedings of Machine Learning Research_ , pp. 7480–7512. PMLR, 23–29 Jul 2023. 

- Devlin, J., Chang, M.-W., Lee, K., and Toutanova, K. BERT: Pre-training of deep bidirectional transformers for language understanding. In _Proceedings of the 2019 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies, Volume 1 (Long and Short Papers)_ , pp. 4171– 4186, Minneapolis, Minnesota, June 2019. Association for Computational Linguistics. 

- Dunn, M. R., Jimenez, R. M., and Chaput, J. C. Analysis of aptamer discovery and technology. _Nature Reviews Chemistry_ , 1(10):0076, 2017. 

- Fellmann, C., Gowen, B. G., Lin, P.-C., Doudna, J. A., and Corn, J. E. Cornerstones of crispr–cas in drug discovery and therapy. _Nature reviews Drug discovery_ , 16(2):89– 100, 2017. 

15 

**Character-level Tokenizations are Powerful Priors for RNA Foundation Models** 

- Hoffmann, J., Borgeaud, S., Mensch, A., Buchatskaya, E., Cai, T., Rutherford, E., Casas, D. d. L., Hendricks, L. A., Welbl, J., Clark, A., et al. Training compute-optimal large language models. _arXiv preprint arXiv:2203.15556_ , 2022. 

- Huber, P. J. Robust estimation of a location parameter. In _Breakthroughs in statistics: Methodology and distribution_ , pp. 492–518. Springer, 1992. 

- Kaplan, J., McCandlish, S., Henighan, T., Brown, T. B., Chess, B., Child, R., Gray, S., Radford, A., Wu, J., and Amodei, D. Scaling laws for neural language models. _arXiv preprint arXiv:2001.08361_ , 2020. 

- Lin, Z., Akin, H., Rao, R., Hie, B., Zhu, Z., Lu, W., Smetanin, N., Verkuil, R., Kabeli, O., Shmueli, Y., dos Santos Costa, A., Fazel-Zarandi, M., Sercu, T., Candido, S., and Rives, A. Evolutionary-scale prediction of atomiclevel protein structure with a language model. _Science_ , 379(6637):1123–1130, 2023. 

- Lorenz, R., Bernhart, S. H., Honer¨ zu Siederdissen, C., Tafer, H., Flamm, C., Stadler, P. F., and Hofacker, I. L. Viennarna package 2.0. _Algorithms for molecular biology_ , 6:1–14, 2011. 

- Ng, E. W., Shima, D. T., Calias, P., Cunningham Jr, E. T., Guyer, D. R., and Adamis, A. P. Pegaptanib, a targeted anti-VEGF aptamer for ocular vascular disease. _Nature reviews drug discovery_ , 5(2):123–132, 2006. 

- Nocedal, J. Updating quasi-newton matrices with limited storage. _Mathematics of computation_ , 35(151):773–782, 1980. 

- O’Leary, N. A., Wright, M. W., Brister, J. R., Ciufo, S., Haddad, D., McVeigh, R., Rajput, B., Robbertse, B., Smith-White, B., Ako-Adjei, D., Astashyn, A., Badretdin, A., Bao, Y., Blinkova, O., Brover, V., Chetvernin, V., Choi, J., Cox, E., Ermolaeva, O., Farrell, C. M., Goldfarb, T., Gupta, T., Haft, D., Hatcher, E., Hlavina, W., Joardar, V. S., Kodali, V. K., Li, W., Maglott, D., Masterson, P., McGarvey, K. M., Murphy, M. R., O’Neill, K., Pujar, S., Rangwala, S. H., Rausch, D., Riddick, L. D., Schoch, C., Shkeda, A., Storz, S. S., Sun, H., Thibaud-Nissen, F., Tolstoy, I., Tully, R. E., Vatsan, A. R., Wallin, C., Webb, D., Wu, W., Landrum, M. J., Kimchi, A., Tatusova, T., DiCuccio, M., Kitts, P., Murphy, T. D., and Pruitt, K. D. Reference sequence (RefSeq) database at NCBI: current status, taxonomic expansion, and functional annotation. _Nucleic Acids Res._ , 44(D1):D733–45, January 2016. 

- Penic,´ R. J., Vlasiˇ c,´ T., Huber, R. G., Wan, Y., and Siki[ˇ] c,´ M. Rinalmo: General-purpose RNA language models can generalize well on structure prediction tasks. _arXiv preprint arXiv:2403.00043_ , 2024. 

- Rajbhandari, S., Rasley, J., Ruwase, O., and He, Y. ZeRO: memory optimizations toward training trillion parameter models. In _Proceedings of the International Conference for High Performance Computing, Networking, Storage and Analysis_ , SC ’20. IEEE Press, 2020. ISBN 9781728199986. 

- Rasley, J., Rajbhandari, S., Ruwase, O., and He, Y. Deepspeed: System optimizations enable training deep learning models with over 100 billion parameters. In _Proceedings of the 26th ACM SIGKDD International Conference on Knowledge Discovery & Data Mining_ , KDD ’20, pp. 3505–3506, New York, NY, USA, 2020. Association for Computing Machinery. ISBN 9781450379984. 

- Ren, Y., Chen, Z., Qiao, L., Jing, H., Cai, Y., Xu, S., Ye, P., Ma, X., Sun, S., Yan, H., Yuan, D., Ouyang, W., and Liu, X. BEACON: Benchmark for comprehensive RNA tasks and language models. _arXiv preprint arXiv:2406.10391_ , 2024a. 

- Ren, Z., Jiang, L., Di, Y., Zhang, D., Gong, J., Gong, J., Jiang, Q., Fu, Z., Sun, P., Zhou, B., and Ni, M. CodonBERT: a BERT-based architecture tailored for codon optimization using the cross-attention mechanism. _Bioinformatics_ , 40(7):btae330, 05 2024b. 

- Saw, P. E. and Song, E. Advancements in clinical rna therapeutics: Present developments and prospective outlooks. _Cell Reports Medicine_ , 5(5), May 2024. ISSN 26663791. doi: 10.1016/j.xcrm.2024.101555. URL https: //doi.org/10.1016/j.xcrm.2024.101555. 

- Serrano, Y., Ciudad, A., and Molina, A. Are protein language models compute optimal? In _ICML 2024 Workshop on Efficient and Accessible Foundation Models for Biological Discovery_ , 2024. 

- Shang, R., Lee, S., Senavirathne, G., and Lai, E. C. micrornas in action: biogenesis, function and regulation. _Nature Reviews Genetics_ , 24(12):816–833, 2023. 

- Shazeer, N. GLU variants improve transformer. _arXiv preprint arXiv:2002.05202_ , 2020. 

- Sponer, J., Bussi, G., Krepl, M., Bana´s,ˇ P., Bottaro, S., Cunha, R. A., Gil-Ley, A., Pinamonti, G., Poblete, S., Jurecka, P., et al. Rna structural dynamics as captured by molecular simulations: a comprehensive overview. _Chemical reviews_ , 118(8):4177–4338, 2018. 

- Su, J., Ahmed, M., Lu, Y., Pan, S., Bo, W., and Liu, Y. RoFormer: Enhanced transformer with rotary position embedding. _Neurocomput._ , 568(C), March 2024. 

- Tay, Y., Tran, V. Q., Ruder, S., Gupta, J., Chung, H. W., Bahri, D., Qin, Z., Baumgartner, S., Yu, C., and Metzler, 

16 

**Character-level Tokenizations are Powerful Priors for RNA Foundation Models** 

- D. Charformer: Fast character transformers via gradientbased subword tokenization. In _International Conference on Learning Representations_ , 2022. 

- Tay, Y., Dehghani, M., Tran, V. Q., Garcia, X., Wei, J., Wang, X., Chung, H. W., Bahri, D., Schuster, T., Zheng, S., Zhou, D., Houlsby, N., and Metzler, D. UL2: Unifying language learning paradigms. In _The Eleventh International Conference on Learning Representations_ , 2023. 

- Tuerk, C. and Gold, L. Systematic evolution of ligands by exponential enrichment: RNA ligands to bacteriophage T4 DNA polymerase. _Science_ , 249(4968):505–510, 1990. 

- Van Nostrand, E. L., Freese, P., Pratt, G. A., Wang, X., Wei, X., Xiao, R., Blue, S. M., Chen, J.-Y., Cody, N. A., Dominguez, D., et al. A large-scale binding and functional map of human RNA-binding proteins. _Nature_ , 583 (7818):711–719, 2020. 

- Wang, X., Gu, R., Chen, Z., Li, Y., Ji, X., Ke, G., and Wen, H. UNI-RNA: Universal pre-trained models revolutionize RNA research. _bioRxiv_ , 2023. 

- Weinberg, C. E., Weinberg, Z., and Hammann, C. Novel ribozymes: discovery, catalytic mechanisms, and the quest to understand biological function. _Nucleic acids research_ , 47(18):9480–9494, 2019. 

- Yang, Y., Li, G., Pang, K., Cao, W., Zhang, Z., and Li, X. Deciphering 3’UTR mediated gene regulation using interpretable deep representation learning. _Adv. Sci. (Weinh.)_ , pp. e2407013, August 2024. 

- Yang, Y.-C. T., Di, C., Hu, B., Zhou, M., Liu, Y., Song, N., Li, Y., Umetsu, J., and Lu, Z. J. CLIPdb: a CLIP-seq database for protein-RNA interactions. _BMC Genomics_ , 16(1):51, Feb 2015. 

- Zhang, Y., Lang, M., Jiang, J., Gao, Z., Xu, F., Litfin, T., Chen, K., Singh, J., Huang, X., Song, G., Tian, Y., Zhan, J., Chen, J., and Zhou, Y. Multiple sequence alignmentbased RNA language model and its application to structural inference. _Nucleic Acids Research_ , 52(1):e3–e3, 11 2023. 

- Zhao, W., Zhang, S., Zhu, Y., Xi, X., Bao, P., Ma, Z., Kapral, T. H., Chen, S., Zagrovic, B., Yang, Y. T., et al. POSTAR3: an updated platform for exploring post-transcriptional regulation coordinated by RNA-binding proteins. _Nucleic Acids Research_ , 50(D1):D287–D294, 2022. 

- Zhu, Y., Zhu, L., Wang, X., and Jin, H. RNA-based therapeutics: an overview and prospectus. _Cell death & disease_ , 13(7):644, 2022. 

17 

**Character-level Tokenizations are Powerful Priors for RNA Foundation Models** 

## **A. BEACON tasks implementations** 

In the implementation of downstream tasks of the BEACON RNA benchmark, we followed the established methodology available in the benchmark’s GitHub repository. All tasks utilized the same dataset, except for the splice site prediction task. For this particular task, we aligned with the dataset and task objective outlined in RiNALMo to enable direct comparison with a potentially stronger baseline. For all other tasks, we applied preprocessing protocols identical to those in the BEACON implementation, with one exception: sequence encoding was consistent with the encoding method used in pretraining. 

For task-specific modules, we used the same prediction heads as BEACON for most tasks. However, for structure-related tasks such as contact and distance map prediction, we adopted the head developed in RiNALMo for secondary structure prediction. This choice allows for comparison with a potentially stronger reference model, leveraging a task-specific module that has been optimized and validated for structural prediction. We kept these task-specific modules minimalistic to reduce the potential impact of module complexity, thus emphasizing the quality of the foundational model’s sequence embeddings. 

In all tasks, we employed the evaluation metric used in the main reference model. Thus, for most cases, we relied on the BEACON benchmark’s metrics, with the exception of the splice site prediction task. For this task, we used the F1 score from RiNALMo’s framework instead of top-k precision to align with the framing used in RiNALMo. 

To ensure training convergence, we implemented an early stopping protocol. We monitored a smoothed version of the validation loss with a patience threshold of 50,000 steps. The smoothed metric was achieved by applying an exponential moving average with an alpha of 0.1. This patience threshold was selected based on the distribution of steps during which the maximum validation score was maintained before being surpassed, thereby ensuring that training reached the absolute best score by preventing premature stopping. In some downstream tasks, there was an observed divergence between the evaluation metric and the validation loss, particularly under overfitting conditions. In these cases, the validation loss would increase while the evaluation metric continued to improve. To address this, we monitored a smoothed version of the evaluation metric for early stopping, ensuring that the recorded performance accurately reflected the model’s capabilities for each configuration. 

As for the datasets used, the BEACON benchmark largely shares its datasets with RiNALMo for tasks such as secondary structure prediction and ribosome loading. However, in the splice site prediction task, the dataset and goal differ between the two publications. In RiNALMo, sequences are classified based on the presence or absence of splice sites, whereas in BEACON, each nucleotide in the sequence is classified into three categories: splice site donor, acceptor, or neither. To facilitate a fair comparison, we adopted the RiNALMo dataset and task framing, providing a stronger benchmark for evaluating model performance. 

In certain downstream tasks framed as classification problems, class imbalance posed a challenge for effectively learning patterns in the data. In cases where this imbalance hindered performance, we applied a correction to the loss function by weighting sample contributions inversely to their frequency. This adjustment helped the model prioritize positive samples, even when they were underrepresented in the dataset. 

18 

## **Character-level Tokenizations are Powerful Priors for RNA Foundation Models** 

|**Abbreviation**|**Full Task Name**|**Task Category**|**Metric(Abbreviation)**|
|---|---|---|---|
|SSP|SecondaryStructure Prediction|Structure|F1 Score(F1)|
|CMP|Contact MapPrediction|Structure|Precision at Length(P@L)|
|DMP|Distance MapPrediction|Structure|Coeffcient of Determination(_R_2)|
|SSI|Structural Score Imputation|Structure|Coeffcient of Determination(_R_2)|
|SPL|Splice Site Prediction|Functional|Accuracyat K(ACC@K)|
|APA|APA Isoform Prediction|Functional|Coeffcient of Determination(_R_2)|
|NcRNA|Non-codingRNA Function Classifcation|Functional|Accuracy (ACC)|
|MRL|Mean Ribosome Loading|Functional|Coeffcient of Determination(_R_2)|
|Modif|RNA Modifcation Prediction|Functional|Area Under Curve(AUC)|
|VDP|Variant Distance Prediction|Engineering|Mean<br>Columnwise<br>Root<br>Mean<br>Square Error(MCRMSE)|
|PRS|Prediction of RiboSwitches|Functional|Coeffcient of Determination(_R_2)|
|CRI-On|CRISPR On-Target Prediction|Engineering|Spearman Correlation(SC)|
|CRI-Off|CRISPR Off-Target Prediction|Engineering|Spearman Correlation(SC)|



_Table 7._ Summary of BEACON Benchmark Tasks, Categories, and Metrics 

## **B. FLOPS forward pass computation** 

We follow the protocol of (Hoffmann et al., 2022) Embedding matrices are counted in both FLOPS and parameter counts, while non-linearities, biases and layer normalizations are omitted. Due to the small differences in both FLOPs and parameter counts of GBST and non-GBST embeddings, they were omitted from the scaling analysis. 

|**Operation**|**FLOPs**|||||||
|---|---|---|---|---|---|---|---|
|**GBST**||||||||
|Embedding layer|2_×_seq|~~l~~en_×_vocab<br>~~s~~ize_×_d<br>~~m~~odel||||||
|GBST Convolutions|2_×_(max<br>~~b~~locksize2 _×_d<br>~~m~~odel+d||~~m~~odel2)|||||
|GBST Scoring|2_×_seq|~~l~~en_×_d<br>~~m~~odel||||||
|**Attention Layer**||||||||
|KQV projections|2_×_3_×_|seq<br>~~l~~en_×_d<br>~~m~~odel_×_(key<br>~~s~~ize||_×_|num|~~h~~eads)||
|Key @ Query|2_×_seq|~~l~~en_×_seq<br>~~l~~en_×_(key<br>~~s~~ize_×_|num||~~h~~eads)|||
|Softmax|3_×_num<br>~~h~~eads_×_seq<br>~~l~~en_×_seq<br>~~l~~en|||||||
|Softmax @ Query reductions|2_×_seq|~~l~~en_×_seq<br>~~l~~en_×_(key<br>~~s~~ize_×_|num||~~h~~eads)|||
|Output projection|2_×_seq|~~l~~en_×_d<br>~~m~~odel_×_(key<br>~~s~~ize_×_num<br>~~h~~eads)||||||
|**FFN Layer**|2_×_seq|~~l~~en_×_(d<br>~~m~~odel_×_ffw<br>~~s~~ize+d||~~m~~odel||_×_ffw|~~s~~ize)|
|**Total FLOPs**|Embeddings + num<br>~~l~~ayers_×_(Attention|||Layer + FFN|||Layer)|



_Table 8._ Forward pass FLOPS computation. The backwards pass is assumed to have twice the amount of FLOPS as the forward pass. 

19 

**Character-level Tokenizations are Powerful Priors for RNA Foundation Models** 

## **C. Parameter count** 

We follow the parameter count schema of Kaplan et al. (2020), removing sub-leading terms such layer normalizations and biases. 

|**Operation**|**Parameters**|
|---|---|
|||
|**GBST**<br>Embedding layer<br>GBST Convolutions<br>GBST Scoring|vocab<br>~~s~~ize x d<br>~~m~~odel<br>d<br>~~m~~odel x max<br>~~b~~locksize + d<br>~~m~~odel2<br>d<br>~~m~~odel|
|||
|**Attention Layer**<br>KQV projections<br>Output projection|3 x d<br>~~m~~odel x (key<br>~~s~~ize x num<br>~~h~~eads)<br>d<br>~~m~~odel x (key<br>~~s~~ize x num<br>~~h~~eads))|
|||
|**FFN Layer**|2 x (d<br>~~m~~odel x ffw<br>~~s~~ize)|
|||
|**Linear Language Head**|d<br>~~m~~odel x vocab<br>~~s~~ize|
|**Total Parameters**<br>Embeddings + num<br>~~l~~ayers x (Attention Layer + FFN Layer) + RoBERTa Head||



_Table 9._ Parameter computation 

## **D. Scaling law from (Hoffmann et al., 2022)** 

Following the methodology outlined in (Hoffmann et al., 2022), we estimated the parameters ( _A, B, E, α, β_ ) of the proposed scaling law: 

**==> picture [304 x 21] intentionally omitted <==**

To achieve this, we applied the optimization procedure recommended by (Hoffmann et al., 2022), minimizing the Huber loss (Huber, 1992) to account for the difference between the predicted and observed logarithmic losses. This was done using the L-BFGS algorithm (Nocedal, 1980), which is well-suited for optimizing smooth, differentiable functions. 

**==> picture [353 x 23] intentionally omitted <==**

To solve this optimization problem, we first conducted a grid search to explore a range of initial parameter values. The results from the grid search were then refined using L-BFGS, which efficiently minimized the function. 

For the exponents _α_ and _β_ , which define how the loss scales with model size and the number of tokens, we used the following relationships derived from the scaling law: 

**==> picture [109 x 23] intentionally omitted <==**

where _a_ and _b_ are constants determined by fitting the parametric model to the observed data. 

20 

**Character-level Tokenizations are Powerful Priors for RNA Foundation Models** 

**==> picture [244 x 195] intentionally omitted <==**

_Figure 11._ Parametric Loss function 

## **E. CNN, LSTM and RiNALMo configuration and architecture** 

We describe the architectures and parameters used in the downstream tasks for the CNN, LSTM and RiNALMo models. All configurations employ the Adam optimizer and follow the strategies described in 6.2. Heads used in the downstreams tasks are the same as the ones used in ChaRNABERT. 

CNN architecture: 

- **Convolutional Layer 1** : 1D convolution with 64 filters, kernel size of 25, padding of 1, and stride of 5. Includes _batch normalization_ , followed by ReLU activation and _max pooling_ (filter size of 2, stride of 1). 

- **Convolutional Layer 2** : 1D convolution with 128 filters, kernel size of 3, padding of 1, and stride of 1. Includes _batch normalization_ , followed by ReLU activation and _max pooling_ (filter size of 2, stride of 1). 

- **Global Average Pooling** : adaptive pooling to reduce the output dimension to 1 per channel. 

- **Fully Connected Layer** : 128 neurons with ReLU activation, followed by dropout at a rate of 50%. 

|**Parameter**|**CLIP**<br>**Aptamers**|
|---|---|
|**Learning Rate(lr)**|1_×_10_−_3<br>1_×_10_−_3|
|**Batch Size**|128<br>128|



_Table 10._ Parameters used for each downstream task in the CNN model 

LSTM architecture: 

- **LSTM Layer** : bidirectional LSTM with a hidden size of 128, and 2 layers. Configured with batch ~~f~~ irst as True. 

- **Dropout Layer** : with a rate of 50% 

- **Layer Normalization** : with an output dimension of 128 * 2. 

- **Fully Connected Layer** : reduces the output to 128 neurons with a linear transformation. 

21 

**Character-level Tokenizations are Powerful Priors for RNA Foundation Models** 

|**Parameter**|**CLIP**<br>**Aptamers**|
|---|---|
|**Learning Rate(lr)**|1_×_10_−_4<br>1_×_10_−_3|
|**Batch Size**|256<br>64|



_Table 11._ Parameters used for each downstream task in the LSTM model 

RiNALMo was used in its pretrained version. For all downstream tasks, except for the ones already done in (Penic et al.´ , 2024), we followed the same strategies applied in ChaRNABERT and described in 6.2. 

||**Parameter**|**Parameter**|
|---|---|---|
||**Learning Rate(lr)**||
||**Batch Size**||
|**Parameter**<br>**CRI-Off**<br>**VDP**<br>**SSI**<br>**APA**<br>**Modif**<br>**NcRNA**<br>**PRS**|||
|**Learning Rate(lr)**||1_×_10_−_6<br>1_×_10_−_5<br>1_×_10_−_6<br>1_×_10_−_5<br>1_×_10_−_6<br>1_×_10_−_5<br>1_×_10_−_5|
|**Batch Size**||1024<br>16<br>128<br>128<br>256<br>32<br>128|



_Table 12._ Parameters used for each downstream task in RiNALMo 

22 

