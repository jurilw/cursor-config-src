## - HELM: HIERARCHICAL ENCODING FOR MRNA LAN GUAGE MODELING 

**Mehdi Yazdani-Jahromi**[1] _[,]_[2] _[,]_[:] _[,]_[˚] **, Mangal Prakash**[1] _[,]_[˚] **, Tommaso Mansi**[1] **, Artem Moskalev**[1] _[,]_[‹] , **Rui Liao**[1] _[,]_[‹] _{_ mpraka12,tmansi,amoskal2,rliao2 _}_ @its.jnj.com, yazdani@ucf.edu 

1Johnson & Johnson Innovative Medicine, 

2University of Central Florida 

## ABSTRACT 

Messenger RNA (mRNA) plays a crucial role in protein synthesis, with its codon structure directly impacting biological properties. While Language Models (LMs) have shown promise in analyzing biological sequences, existing approaches fail to account for the hierarchical nature of mRNA’s codon structure. We introduce Hierarchical Encoding for mRNA Language Modeling (HELM), a novel pre-training strategy that incorporates codon-level hierarchical structure into language model training. HELM modulates the loss function based on codon synonymity, aligning the model’s learning process with the biological reality of mRNA sequences. We evaluate HELM on diverse mRNA datasets and tasks, demonstrating that HELM outperforms standard language model pre-training as well as existing foundation model baselines on six diverse downstream property prediction tasks and an antibody region annotation tasks on average by around 8%. Additionally, HELM enhances the generative capabilities of language model, producing diverse mRNA sequences that better align with the underlying true data distribution compared to non-hierarchical baselines. 

## 1 INTRODUCTION 

RNA analysis is becoming increasingly important in molecular biology (Liu et al., 2023; Fu, 2014). Messenger RNA (mRNA) is of particular interest due to its unique role in protein synthesis (Sahin et al., 2014). mRNA consists of triplets of nucleotides, called codons, which directly translate to protein amino acids through a surjective many-to-one mapping (Figure 1 _left_ ). This results in multiple synonymous mRNAs that encode identical amino acid sequences while exhibiting distinct physical and biological properties at the nucleotide level (Buhr et al., 2016). The role of mRNA, serving as an intermediary between DNA and proteins, underlies its therapeutic potential in applications such as vaccines and gene therapies (Caplen, 2004; Pardi et al., 2018), while also presenting challenges for analysis and optimization (Liu et al., 2021). 

Language Models (LMs) have emerged as powerful tools for analyzing biological sequences, with notable successes in protein (Elnaggar et al., 2021; Ferruz et al., 2022; Lin et al., 2023; Hie et al., 2024) and DNA (Nguyen et al., 2024a; Zhou et al., 2023) research. Despite the importance of mRNA, the field still lacks specialized LMs tailored for its analysis. Existing RNA LMs (Li et al., 2023; Chen et al., 2023) focus on non-coding sequences and do not account properly for codon hierarchy (Fig. 1 _right_ ) which, as we demonstrate, falls short when dealing with mRNA tasks. In this work, we aim to address this gap in mRNA language modeling by focusing specifically on the unique challenges presented by mRNA sequences. 

To address the limitations of existing bio-language modeling methods, we introduce Hierarchical Encoding for mRNA Language Modeling (HELM), a novel pre-training strategy for mRNA sequences. Rather than directly adopting natural-language pre-training methods such as Masked 

> : This work was done while the author was an intern at Johnson & Johnson. 

> ˚ Equal contribution as first authors. 

> ‹ Equal contribution as last authors. 

1 

**==> picture [172 x 169] intentionally omitted <==**

**==> picture [172 x 186] intentionally omitted <==**

Figure 1: Hierarchical encoding of mRNA sequences as a biological prior. _**Left:**_ Hierarchical structure of codons for HELM and codon tokenization. The tree diagram illustrates the codon hierarchy used in the HELM approach, categorizing codons into Start, Coding (grouped by amino acids), and Stop. This hierarchy informs the loss calculation. The codon tokenizer demonstrates the process of converting an mRNA input sequence into codon tokens for modeling. _**Right:**_ Codon prediction probabilities on a amino acid codon wheel. Segments represent amino acids, bars represent codons. Orange: HELM approach; Blue: cross-entropy (XE) loss. Bar height indicates probability. Nonhierarchical XE model assigns high probabilities to non-synonymous codons for masked tokens, while HELM assigns high probabilities to synonymous codons, even when errors occur. 

Language Modeling (MLM) (Devlin et al., 2019; Liu et al., 2020c; Cheng et al., 2024) or Causal Language Modeling (CLM) (Radford, 2018; Radford et al., 2019; Brown, 2020), HELM begins by recognizing and formalizing the hierarchical structure of mRNA sequences based on codon synonymity. HELM modulates the CLM or MLM loss based on a codon’s position in this hierarchy, treating errors between synonymous codons as less significant than those resulting in different amino acids. This approach requires minimal modifications to standard pipelines while aligning the model training process with the intrinsic hierarchical structure of mRNA data (Figure 1 _right_ ). In addition, to facilitate further development of mRNA LMs, we provide a consistent comparison of various tokenization methods, hierarchical and standard pre-training strategies, and different language model architectures, including recent Mamba and Hyena models (Gu & Dao, 2023; Poli et al., 2023). 

To demonstrate the practical advantages of HELM, we focus on the important domain of antibody mRNAs where codon distribution can significantly impact physical and therapeutic properties (Zhang et al., 2023). We conduct comprehensive experiments, evaluating our hierarchical model against its non-hierarchical counterparts pre-trained with natural-language CLM and MLM as well as against other state-of-the-art RNA foundation models. Our results show that hierarchical pretraining yields significantly better representations of antibody-encoding mRNA and even excels on non-antibody mRNA data. Our hierarchy-aware model outperforms non-hierarchical counterparts pre-trained with natural-language CLM and MLM as well as other state-of-the-art RNA foundation models by around 8% on average across six diverse downstream property prediction tasks and an antibody region annotation tasks while requiring up to 2 times fewer model parameters. Beyond its excellent discriminative performance, we demonstrate that HELM-based CLM pre-training yields strong generative models capable of producing diverse mRNA sequences while preserving closer alignment with the true data distribution. Ultimately, HELM addresses the limitations of current bio-LMs by effectively capturing the hierarchical structure of mRNA as a strong biological prior, leading to improved performance in both predictive and generative tasks while requiring minimal modification of the pre-training. 

To sum up, we make the following contributions: 

2 

- We highlight the importance of biological hierarchy when modeling mRNA sequences and demonstrate that standard natural-language pre-training methods do not account for this inherent biological structure, leading to suboptimal performance in mRNA tasks. 

- We propose Hierarchical Encoding for mRNA Language Modeling (HELM), a novel pretraining strategy that incorporates mRNA hierarchical structure into language model pretraining. HELM modulates the CLM or MLM loss based on codon hierarchy, aligning the model’s learning process with the biological structure of mRNA sequences. 

- We provide a consistent comparison of various tokenization methods, hierarchical and standard pre-training strategies, and different LM architectures to facilitate further development of mRNA models. 

- We demonstrate the advantages of representation learning with HELM where our method yields substantial downstream performance improvement on multiple diverse mRNA datasets spanning property prediction, automated sequence annotation and sequence generation tasks. 

## 2 RELATED WORKS 

**Pre-training bio-language models** Recent advancements in LMs have significantly improved the analysis of biological sequences such as DNA, RNA, and proteins (Laurent et al., 2024). The standard approach for bio-language modeling adopts pre-training strategies from natural language; stateof-the-art protein or DNA LMs rely on Masked Language Modeling (Liu et al., 2020c; Lin et al., 2023; Dalla-Torre et al., 2023) or Causal Language Modeling (Brown, 2020; Lin et al., 2023) and pre-train representations on large bio-databases (Bairoch et al., 2005; Suzek et al., 2007; Consortium et al., 2013; Schoch et al., 2020). In addition, the modeling choices of pre-training bio-LMs involve network architecture and tokenization strategy. Regarding architectures, transformer-based models have been widely adopted (Elnaggar et al., 2021; Lin et al., 2023), while recent works explore structured state-space (Peng et al., 2024; Sgarbossa et al., 2024) and long-convolutional models (Nguyen et al., 2024b;a; Moskalev et al., 2024) to better handle long-range dependencies in biological sequences. Tokenization strategies vary from character-level approaches (Elnaggar et al., 2021; Lin et al., 2023) to k-mer tokenization (Dalla-Torre et al., 2023) and Byte Pair Encoding (Zhou et al., 2023). These existing pre-training and modeling choices primarily adapt natural language paradigms to biological sequences, overlooking the incorporation of inherent biological structures crucial for mRNA analysis. Moreover, the lack of consistent comparisons between these various approaches hinders the development of effective mRNA LMs. Our work addresses these limitations with HELM, a pre-training strategy incorporating mRNA’s hierarchy into the training, and we also provide analysis of various pre-training and modeling choices to facilitate further development of mRNA LMs. 

**RNA language models** Unlike the many protein and DNA LMs (Lin et al., 2023; Elnaggar et al., 2021; Dalla-Torre et al., 2023; Nguyen et al., 2024a), there is a noticeable lack of models specifically designed for mRNA due to the smaller, specialized datasets available. Existing RNA models focus on specific RNA types or regions, such as RNA-FM (Chen et al., 2022) and RINALMO (Peni´c et al., 2024) for non-coding RNAs, UTR-LM (Chu et al., 2024) and UTRBERT (Yang et al., 2023) for untranslated regions, and SpliceBERT (Chen et al., 2023) for precursor mRNA. While these models are valuable, they are not tailored for protein-coding mRNAs. Proprietary models such as CodonBERT (Li et al., 2023) have been developed but they do not utilize the natural hierarchy of mRNA sequences. Our work addresses these limitations by introducing HELM to explicitly incorporate the biological knowledge of mRNA structure into the pre-training process of a LM. 

**Modeling hierarchical data** Hierarchical relationships are important across various domains, and several methods have been proposed to model them effectively. In computer vision, approaches range from embedding-based methods like DeViSE (Frome et al., 2013), which maximizes cosine similarity between image and label embeddings, to geometric approaches that rely on hyperbolic spaces (Liu et al., 2020b; Atigh et al., 2022) or hyperspheres with structural constraints (Barz & Denzler, 2019; Bengio et al., 2010). Hierarchical loss functions, such as hierarchical cross-entropy (HXE) (Bertinetto et al., 2020; Garg et al., 2022), have been applied to tasks like image classification and astrophysical transient classification (Villar et al., 2023). In natural language processing, hierarchical structures have been modeled both implicitly through contrastive learning (Liu et al., 2020a; 

3 

Gosselin & Zouaq, 2023) and explicitly using hyperbolic losses (He et al., 2024) or hierarchical softmax (Schuurmans & Frasincar, 2023). While these methods show great promise in their respective domains, they are not tuned for biological data. Our HELM approach addresses this gap by extending the hierarchical learning to mRNA sequences, effectively capturing the codon hierarchy in the pre-training process. This demonstrates the potential of incorporating biological priors into language modeling pre-training, paving the way for more accurate and biologically relevant models in this domain. 

## 3 HIERARCHICAL CROSS-ENTROPY LOSS 

Hierarchical cross-entropy (HXE) is a technique for training neural networks that incorporates hierarchical information into the learning process. HXE was originally proposed in computer vision for image classification (Bertinetto et al., 2020) tasks, where the data labels can be organized in a hierarchical structure, such as a tree. When the hierarchy _H_ is structured as a tree, HXE allows for a unique factorization of the categorical distribution _p_ p _C_ q over the classes in terms of the conditional probabilities along the path from each class to the root of the tree. Specifically, for any leaf node/class _C_ with a path _C_[p][0][q] “ _C, . . . , C_[p] _[h]_[q] “ _R_ , the probability of _C_ can be written as _p_ p _C_ q “[ś] _l[h]_ “[´] 0[1] _[p]_[p] _[C]_[p] _[l]_[q][|] _[ C]_[p] _[l]_[`][1][q][q] _[,]_[ where] _[ h]_[ is the height of the node] _[ C]_[.][The conditional probabilities] can be expressed in terms of the class probabilities as: 

**==> picture [287 x 29] intentionally omitted <==**

where Leavesp _C_ q denotes the set of leaf nodes within the subtree rooted at _C_ . To incorporate hierarchical information directly into the loss function, the classifier’s output can be factorized according to the hierarchical structure, and the total loss can be defined as a reweighted sum of the crossentropies of these conditional probabilities along the hierarchical path. This leads to the hierarchical cross-entropy (HXE) loss, effectively incorporating the hierarchical information into the learning process: 

**==> picture [303 x 30] intentionally omitted <==**

where _λ_ p _C_[p] _[l]_[q] q is the weight associated with the edge between nodes _C_[p] _[l]_[`][1][q] and _C_[p] _[l]_[q] . 

**Formalizing the hierarchcy for mRNA sequences** We present a novel formalism for constructing a multi-level hierarchical tree _H_ “ p _V, E_ q that captures the structured relationships within mRNA sequences at the codon level (see Fig. 1 left, Appendix Fig. 6) and well-rooted in biology (Clancy & Brown, 2008). The root node _R_ of this tree represents a node corresponding to all codons. This root node has two immediate child nodes: coding codons _C_ coding and non-coding codons _C_ non-coding. The non-coding codons _C_ non-coding further branch into two child nodes: the start codon node _C_ start and the stop codon node _C_ stop. The start codon node _C_ start has a single leaf node corresponding to the codon AUG. The stop codon node _C_ stop has three leaf nodes corresponding to the codons UAA, UAG, and UGA. On the other side of the hierarchy, the coding codons _C_ coding are organized into multiple child nodes, each corresponding to a specific amino acid _Aj_ . Each amino acid node _Aj_ has a number of child nodes, each corresponding to a synonymous codon that encodes for _Aj_ . Let Codonsp _Aj_ q “ t _Ci_ 1 _, Ci_ 2 _, . . . , Cim_ u denote the set of all synonymous codons for the amino acid _Aj_ . These synonymous codons preserve the same amino acid, allowing for degeneracy in the genetic code. The complete hierarchical structure is thus represented by the tree _H_ “ p _V, E_ q, where _V_ includes the root node, all internal nodes (corresponding to coding and non-coding codons, start/stop codons, and amino acids), and all leaf nodes (corresponding to individual codons). The edges _E_ define the hierarchical relationships between these nodes. 

**Hierarchical MLM and CLM pre-training for mRNA** We adapt the Hierarchical Cross-Entropy to incorporate the biological structure of mRNA into Masked Language Modeling and Causal Language Modeling pre-training strategies. For the hierarchical MLM, we randomly mask a portion of 

4 

codons in the input sequence and train a model to predict the masked codons supervising it by the HXE loss. In the hierarchical CLM, a model predicts the next codon given the previous ones with the HXE loss function. 

The hierarchical structure of mRNA informs the HXE objective, allowing the model’s output token probabilities to be factorized according to the tree structure. Then, the HXE loss uses Eq.1 and Eq.2 weighting the MLM or CLM errors differently based on the codon’s position in the hierarchy. We employ a practical weighting function _λ_ p _C_ q “ expp´ _αh_ p _C_ qq where _h_ p _C_ q is the height of the node _C_ in the hierarchy and ( _α_ ą 0). The value of _α_ determines how much weight is given to information at different hierarchical levels. This weighting function is applied in both MLM and CLM pre-training, allowing HELM to capture both local codon-level information and the global hierarchical structure of the genetic code. By incorporating this hierarchical loss into pre-training, HELM encourages the model to learn biologically meaningful representations of mRNA sequences, which closely aligns the model’s learning with the biological structure of mRNA sequences. Note that our approach does not require modifying the architecture or tokenization of a model and permits operating on the standard codon vocabulary. mRNA hierarchy modeling with HXE will be referred as HELM from here on. 

## 4 EXPERIMENTS 

In our experiments, we first compare various mRNA language modeling configurations by exploring different tokenization strategies and model architectures (Transformer, Mamba, Hyena) with MLM and CLM objectives. We demonstrate how HELM significantly improves mRNA property prediction over its non-hierarchical counterparts. Next, we investigate the effectiveness of hierarchical mRNA encoding, evaluating it through synonymous sequence clustering. Following this, we present generative evaluations include assessing generated sequence quality and diversity via Frechet Biological Distance (FBD), as well as testing the preservation of functional properties in generated mRNA sequences. Finally, we conclude with antibody region annotation, showcasing the model’s practical applicability in bioinformatics. 

**Datasets** Unlike protein and DNA modality which boast many large-scale datasets, mRNA does not have many curated high-quality pre-training datasets. For this reason, we curated the OAS database (Olsen et al., 2022) which contains antibody mRNA data from over 80 different studies with around 2 billion unpaired and 1.5 million paired sequences from various species. Although prior studies have curated this database on protein level (Ruffolo et al., 2021; Shuai et al., 2023; Kenlay et al., 2024) in the context of antibody-protein language modeling, a high-quality curated version of corresponding mRNA data does not exist. Due to its origin in high-throughput sequencing studies, the mRNA sequences in OAS exhibit varying levels of sequencing errors and noise. We conducted an extensive curation process to ensure high-quality mRNA data for pre-training. Dataset curation details can be found in Appendix A.9. Post-curation, we end up with 15.3 million mRNA sequences for pre-training mRNA LMs. 

For downstream evaluation, we use the following six mRNA datasets, including antibody (Ab) encoding mRNA and general mRNA sequences: 

- Ab1 (Anonymous, 2024) includes 1200 Ab-mRNA sequences with protein expression labels. 

- Ab2 (Anonymous, 2024) contains 3442 Ab-mRNA sequences with protein expression labels. 

- MLOS (Li et al., 2023) has 167 viral mRNA sequences with expression in HeLa cells. 

- iCodon (Diez et al., 2022) includes 65357 mRNA sequences with thermostability profiles from humans, mice, frogs, and fish. 

- Tc-Riboswitches (Groher et al., 2018) consists of 355 riboswitch mRNA sequences with switching factor measurements. 

- mRFP (Nieuwkoop et al., 2023) has 1459 mRNA sequences with protein production levels for various gene variants in E. coli. 

All downstream evaluation datasets provide regression labels for evaluating the quality of mRNA property prediction. 

5 

**Evaluation** We ran all models for 3 random data splits (train:val:test split of 70:15:15) and we report average performance across splits. When evaluating property prediction tasks, we use Spearman rank correlation as a standard metric under commonly used probing methodology (Marquet et al., 2022; Chen et al., 2024; Outeiral & Deane, 2024; Harmalkar et al., 2023) with a TextCNN (Kim, 2014) head to assess representation quality and transferability. For generative evaluation, we take the metrics used to evaluate generative models for DNA (Stark et al., 2024; Shuai et al., 2023) and we adopt them for mRNA data. For sequence region annotation, we report region annotation accuracy. We provide comprehensive experimental details in Appendix A.3. 

## 4.1 PRE-TRAINING AND MODELING CHOICES 

We first aim to establish a strong non-hierarchical mRNA LM as a baseline. For this, we aim for consistent comparison between various standard pre-training strategies, different architectures, and various tokenization methods. We conduct the comparison on the property prediction mRNA tasks where we pre-train all our language language models on the same curated OAS data and test them on downstream property prediction tasks. 

## 4.1.1 EXPERIMENTAL DETAILS 

**Pre-training objective** To train an mRNA LM, we start with two standard pre-training objectives: Masked Language Modeling (MLM) and Causal Language Modeling (CLM). MLM is an inherently bidirectional pre-training method that relies on model learning to capture context from both directions of a sequence. CLM, on the other hand, is unidirectional, predicting each token based on previous tokens. We evaluate both objectives to determine their effectiveness in capturing the biological structure of mRNA sequences. 

**Model architectures** We evaluate various state-of-the-art architectures for sequence modeling: Transformer (Radford et al., 2019), Hyena (Poli et al., 2023), and Mamba (Gu & Dao, 2023). Transformers support both MLM and CLM objectives, while Hyena and Mamba are primary designed for CLM. All models use 50M parameters, balancing performance and efficiency. We found that models of this scale can outperforms larger existing models while maintaining reasonable run-times (see Appendix A.7 and Table 8). Detailed pre-training information is available in Appendix A.2. 

**Tokenization** Inspired by protein and DNA language modeling, we explored various tokenization strategies for mRNA sequences: nucleotide, codon-level, and 6-mer. We observed that codon-level tokenization consistently outperforms other strategies (results in Appendix Sec. A.4). We hypothesize that the superior performance of codon tokenization stems from codons’ role as the fundamental units of the genetic code, directly mapping to amino acids during protein synthesis. In addition, the codon level tokenization allows to naturally capture the variability in wobbling nucleotides, where changes in the third nucleotide do not always alter the amino acid produced (Barricelli, 1977; Outeiral & Deane, 2024). Here on, we adopt codon-level tokenization as the default strategy for our models. This way, our vocabulary includes 4[3] “ 64 codon tokens, representing all possible nucleotide combinations, plus special tokens for start, stop, padding, masking, and unknown characters. 

**Baselines** We additionally compare trained models against three state-of-the-art public foundation models: RNA-FM, SpliceBERT, and CodonBERT. While RNA-FM and CodonBERT are 100M parameter models, SpliceBERT is a 20M parameter model. We choose these baselines as CodonBERT is the only existing mRNA LM publicly available while SpliceBERT is pre-trained on premRNA, and RNA-FM is known to be one of the strongest baselines in recent works because of its reported strong performance across multiple domains (Nguyen et al., 2024a; Franke et al., 2024; Boyd et al., 2023). Additionally, we include a simple one-hot encoding-based baseline to evaluate how much LMs performances surpass basic sequence representation methods commonly used (Harmalkar et al., 2023; Boyd et al., 2023). 

## 4.1.2 RESULTS 

We first compare the performance of the transformer-based mRNA language models to state-space Mamba and long-convolutional Hyena-based architectures. In Table 1, we can see that transformer- 

6 

Table 1: Performance of mRNA LMs trained with standard cross-entropy loss on downstream tasks. Our models outperform general-purpose RNA baselines across various mRNA tasks. MLM and CLM show comparable results. Bold: best performance. Italics: second-best. Missing values: model unable to process due to sequence length limitations. 

|**Model**|**Ab1**|**Ab2**|**MLOS**|**iCodon**|**Tc-Riboswitches**|**mRFP**|
|---|---|---|---|---|---|---|
|_Baseline Models_|||||||
|One-hot|0.431|0.421|0.462|0.152|0.378|0.511|
|RNA-FM|0.595|0.515|-|-|0.504|0.527|
|SpliceBERT|0.652|0.542|-|-|0.418|0.596|
|CodonBERT|0.686|0.557|0.543|0.350|0.502|0.770|
|_mRNA LMs (Ours)_|||||||
|Transformer XE (MLM)|_0.748_|**0.599**|**0.653**|0.503|**0.569**|0.753|
|Transformer XE (CLM)|**0.752**|_0.597_|0.611|0.498|_0.531_|0.815|
|Hyena XE|0.743|0.594|_0.623_|**0.526**|0.517|**0.844**|
|Mamba XE|0.742|0.585|0.620|_0.509_|0.520|_0.823_|



based models outperform Hyena and Mamba on 4 out of 6 datasets, with the transformer CLM trailing closely behind Mamba on the remaining 2 datasets. The superior performance of transform„ ers is likely due to the relatively short sequence lengths ( 1000 tokens) of mRNA sequences in both pre-training and downstream datasets. Transformers, with their explicit global attention mechanism between each pair of tokens, excel at capturing fine-grained interactions in these relatively short sequences. In contrast, Hyena and Mamba architectures are optimized for handling much longer sequences via efficient convolutional or state-space mechanisms and may not fully leverage their strengths in this shorter sequence regime owing to their implicit handling of sequence dependencies, despite performing competitively. Given that transformer-based models generally show better performance than Hyena and Mamba models, we select transformer-based MLM and CLM models for all subsequent experiments. 

Additionally, our results indicate that for the transformer models, both MLM and CLM perform comparably on 3 out of 6 datasets (Ab1, Ab2, and iCodon), while MLM outperforms CLM on MLOS and Tc-Riboswitches data, and CLM surpasses MLM on the mRFP dataset. The comparable performance of MLM and CLM across most cases suggests that the statistical and structural properties of mRNA are adequately captured by both unidirectional and bidirectional context modeling. This implies that the underlying biological information in mRNA sequences may be robust to the specific directional biases introduced by MLM or CLM pre-training, with neither approach consistently outperforming the other across varied bio-sequence contexts. 

We then compare the performance of our transformer, Hyena, and Mamba models against various foundation model baselines. Table 1 illustrates that our transformer, Mamba, and Hyena-based LMs outperform all baselines by 5-17 percentage points across all downstream tasks which highlights the value of our curated mRNA pre-training dataset, tokenization, and architectural design choices. 

## 4.2 HELM IMPROVES MRNA PROPERTY PREDICTION 

Next, we evaluate the effect of learning hierarchical mRNA encoding with HELM for the mRNA property prediction tasks. As can be observed from Table 2, training with biological hierarchical prior consistently improves model performance for both MLM and CLM objectives on all six datasets compared to baseline models trained with standard non-hierarchical cross-entropy. For causal language modeling, HELM-CLM outperforms the non-hierarchical XE-CLM model in five out of six datasets. For the masked language modeling, HELM-MLM outperforms the nonhierarchical XE-MLM model in all datasets. Within hierarchy-aware models, we again observe the same trend that MLM and CLM HELM models perform comparably for most tasks with each performing best on three of the six datasets. 

**When and why learning hierarchical mRNA encoding is most effective?** Hierarchical HELM modeling improves the performance in all predictive tasks we considered. However, the extent of 

7 

Table 2: Performance comparison of HELM vs. XE models. HELM models encoding mRNA hierarchy outperform non-hierarchical XE models across all downstream tasks and datasets, highlighting the importance of hierarchy as a strong biological prior. Bold indicates the best performing model. 

|**Model**|**Ab1**|**Ab2**|**MLOS**|**iCodon**|**Tc-Riboswitches**|**mRFP**|
|---|---|---|---|---|---|---|
|Transformer XE (MLM)|0.748|0.599|0.653|0.503|0.569|0.753|
|Transformer HELM (MLM)|**0.767**|**0.609**|**0.701**|**0.525**|**0.626**|**0.822**|
|Transformer XE (CLM)|0.752|0.597|**0.611**|0.498|0.531|0.815|
|Transformer HELM (CLM)|**0.760**|**0.614**|0.592|**0.529**|**0.619**|**0.849**|



**==> picture [191 x 120] intentionally omitted <==**

Figure 2: Average entropy of synonymous codon distributions correlates with HELM model performance improvement. Lower entropy, indicating stronger codon bias, is observed in datasets like MLOS, Tc-Riboswitches, and mRFP, where HELM shows greater improvements over XE models. 

**==> picture [191 x 95] intentionally omitted <==**

Figure 3: Illustration of the experiment designed to validate the hierarchy encoding quality in HELM models. The experiment involves generating synonymous mRNA sequences that code for the same protein by replacing codons with their synonymous alternatives. Hierarchical models should cluster these sequences tighter than non-hierarchical models. 

improvement varies across datasets. Greater gains are seen in MLOS, Tc-Riboswitches, and mRFP datasets, while Ab1, Ab2, and iCodon show smaller improvements (see Table 2). We hypothesize that this variation is driven by synonymous codon usage bias which indicates the preference for certain synonymous codons (coding for the same amino acid) to be used more frequently than others due to factors like gene expression, tRNA availability, or evolutionary pressures (Sharp & Li, 1987; Parvathy et al., 2022). We hypothesize that datasets with more pronounced synonymous codon usage bias benefit more from learning with hierarchy as HELM treats amino acids as parent nodes and their synonymous codons as child nodes, enabling the model to learn codon usage bias by capturing preferences at both the amino acid and codon levels. 

To evaluate synonymous codon usage bias for any dataset, we first calculate the distribution of synonymous codons for each amino acid and then compute the entropy of codon usage for the five most frequent amino acids. Lower entropy indicates less uniform codon distribution hence the preference towards specific codons or codon bias. Fig. 2 and Appendix Table 7 demonstrate that MLOS, Tc-Riboswitches, and mRFP datasets have lower entropy, suggesting stronger codon bias, which aligns with the larger improvements seen in these datasets using HELM models. These findings suggest that HELM’s hierarchical approach is particularly beneficial for datasets with pronounced codon usage biases, highlighting its potential for improved mRNA modeling in biologically diverse contexts. 

**Evaluating hierarchical encoding through synonymous sequence clustering** To assess how effectively HELM captures the hierarchical relationships between amino acids and their synonymous codons in learned representations, we conduct a clustering analysis. We hypothesize that hierarchyaware models should group biologically synonymous mRNAs (those coding for the same protein) more tightly than non-hierarchical models. To this end, we conduct experiment on a holdout set of 20000 curated OAS mRNA sequences not used in pre-training. For each sequence, we create 100 synonymous sequences by replacing codons with synonymous alternatives that code for the same amino acid, resulting in nucleotide-level variations but coding for the same protein sequences (see Fig. 3). We extract embeddings from both HELM and XE models and apply k-means clustering. 

8 

The results, summarized in Table 3, support our hypothesis as HELM models produce significantly tighter clusters as measured by the Silhouette score (Rousseeuw, 1987), confirming their superior ability to learn and represent the hierarchical structure of mRNA sequences. This clustering behavior confirms HELM’s ability to effectively learn these hierarchical relationships. 

Table 3: Clustering performance metrics comparing hierarchical HELM models with vanilla XE models. Bold indicates better clustering. 

Table 4: Annotation accuracy metrics comparing hierarchical HELM models with vanilla XE models. Bold indicates best performance. 

|MLM Silh. (Ò)<br>CLM Silh. (Ò)<br>XE<br>0.74<br>0.68<br>HELM<br>**0.91**<br>**0.83**|MLM Acc. (Ò)<br>CLM Acc. (Ò)|
|---|---|
||XE<br>78.68<br>67.51<br>HELM<br>**83.39**<br>**73.39**|



## 4.3 HELM IMPROVES GENERATIVE MRNA SEQUENCE DESIGN 

Our HELM-CLM models are inherently generative and can be used for mRNA sequence generation. We evaluate their ability to produce biologically relevant and diverse mRNA sequences through two experiments: Frechet Biological Distance and functional properties preservation. 

**Evaluating sample quality of generated mRNA** We adopt the Frechet Biological Distance (FBD) metric (Stark et al., 2024) to assess the quality of generated sequences. FBD is a standard generative evaluation metric which quantifies the similarity between generated and real sample distributions, and is used for biological sequences. Our experiment uses XE and HELM CLM models to generate 2000 mRNA sequences encoding antibody D and J regions, conditioned on signal peptide and V regions from the OAS hold-out dataset. Generated and real mRNAs are translated to protein sequences, from which we extract embeddings using the ESM-2 model (Lin et al., 2023). FBD is computed as the Wasserstein distance between Gaussian distributions fitted to these embeddings, with lower scores indicating better alignment with real data. We focus on amino acid (and hence protein) level FBD since the encoding hierarchy reflects the codon-amino acid relationship. 

In the absence of any other existing generative models for mRNA, we benchmark the HELM model against the non-hierarchical baseline trained with vanilla cross-entropy (XE) loss. As an additional control, we establish a random baseline by generating sequences randomly, following the approach of Stark et al. (2024). The random baseline serves as a control to assess the significance of the sequence generation capabilities of both our HELM model and the XE baseline. 

Results in Fig. 4 demonstrate that both the HELM model and the XE baseline significantly outperform the random baseline, indicating that both models generate mRNA sequences that are meaningfully aligned with real data distributions. Unsurprisingly, the generative performance varies with generation temperature, with higher temperatures leading to greater diversity but worse FBD scores. Notably, HELM consistently achieves better FBD scores than XE across all temperatures, suggesting it produces sequences more representative of real mRNA data while maintaining generation diversity. These results demonstrate HELM’s effectiveness in both predictive and generative tasks, highlighting its potential for improved mRNA sequence design. 

**Evaluating functional properties of generated mRNA** We assess the models’ ability to generate sequences that maintain functional properties across six datasets from our downstream predictive tasks (Sec. 4.1.2). For each dataset, we select up to 2000 sequences, condition the models on the first third of each sequence, and task them with generating the remaining two-thirds. To evaluate the retention of functional properties in generated sequences, we employ pre-trained property prediction models to estimate task-specific labels, following the protocol established in Stark et al. (2024); Avdeyev et al. (2023). We use Mean Squared Error (MSE) between predicted labels of generated sequences and true labels of corresponding real sequences as our performance metric, with lower MSE indicating better preservation of functional properties. 

Fig.5 illustrates the relative improvement in MSE for HELM models compared to non-hierarchical XE models across all datasets. HELM consistently outperforms XE, with improvements ranging from 2% to 31%. This demonstrates that HELM’s hierarchical encoding better preserves functional 

9 

**==> picture [191 x 134] intentionally omitted <==**

**----- Start of picture text -----**<br>
2140<br>HELM<br>2130<br>XE<br>2120 Random<br>310<br>300<br>290<br>280<br>270<br>260<br>250<br>240<br>0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9 1.0<br>Temperature<br>FBD<br>**----- End of picture text -----**<br>


Figure 4: FBD comparison of generative HELM, XE, and random models across varying temperature. Higher temperatures increase diversity but worsen FBD scores. HELM consistently beats XE, suggesting better alignment with real mRNA data while maintaining diversity. 

**==> picture [191 x 135] intentionally omitted <==**

Figure 5: Percentage MSE reduction: HELM vs XE models. MSE compares the predicted properties of generated sequences to the predicted properties of original sequences. HELM consistently outperforms non-hierarchical models, indicating better retention of key mRNA properties in generated sequences. 

properties across diverse tasks and datasets. Notably, we observe greater improvements for MLOS, Tc-Riboswitches, and mRFP datasets, which aligns with the stronger synonymous codon usage bias observed in these datasets (as discussed in Sec.4.2). These results further underscore HELM’s effectiveness in capturing and preserving the biological nuances of mRNA sequences during generation. 

## 4.4 HELM IMPROVES AB-MRNA SEQUENCE REGION ANNOTATION 

We evaluate HELM’s performance in annotating specific regions within antibody-encoding mRNA sequences. This task is crucial for understanding immune diversity, guiding therapeutic antibody development, and studying immune-related diseases (Briney & Burton, 2018). Currently, no machine learning-based tool exists for this specific annotation task. 

We use a hold-out set of 2000 antibody-encoding sequences from curated OAS data, previously employed in our clustering and generative experiments. The objective is to predict whether each nucleotide belongs to one of four regions: signal peptides, V, DJ, or constant regions, effectively annotating the entire antibody-encoding sequence. Region labels are curated from the OAS database. 

Table 4 shows that HELM significantly improves annotation accuracy compared to the nonhierarchical XE model, particularly when using the Masked Language Modeling (MLM) objective. This improvement can be attributed to two factors. First, HELM’s hierarchical prior better captures the inherent structure of mRNA sequences, where certain regions are functionally and structurally dependent on others. Second, the bidirectional attention in MLM more effectively captures the context needed for precise sequence annotation, which is crucial for identifying distinct regions where both upstream and downstream nucleotide dependencies are important. For details see (Sec. A.8). 

## 5 CONCLUSIONS 

In this work, we highlight the importance of biological hierarchy in mRNA language modeling and show that standard natural language modeling approaches fall short in capturing the biological structure of mRNA sequences. We introduce HELM, a method to incorporate mRNA’s hierarchical structure into bio-language model pre-training. By modulating loss based on codon hierarchy, HELM aligns the learning process with mRNA’s inherent biological structure. In addition, we provide a consistent comparison of various tokenization methods, pre-training strategies, and model architectures to guide future mRNA LM development. HELM consistently outperforms non-hierarchical models by an average of 8% across six diverse downstream property prediction tasks with the biggest improvement observed on datasets with pronounced synonymous codon bias. Moreover, HELM models demonstrate significantly better generative capabilities than the non-hierarchical generative LMs enabling generation of more diverse and plausible mRNA sequences. 

10 

One limitation of our work is learning hierarchical relationships in Euclidean space, which may limit the model’s ability to fully leverage the hierarchical prior. In contrast, hyperbolic spaces are naturally better suited for capturing hierarchical relationships, as they can effectively model the exponential growth of tree-like structures. This can be explored in future work to improve hierarchical learning and further enhance mRNA sequence modeling. 

## REFERENCES 

- A. Anonymous. Bridging biomolecular modalities for knowledge transfer in bio-language models. _Under review_ , 2024. 

- Mina Ghadimi Atigh, Julian Schoep, Erman Acar, Nanne Van Noord, and Pascal Mettes. Hyperbolic image segmentation. In _Proceedings of the IEEE/CVF conference on computer vision and pattern recognition_ , pp. 4453–4462, 2022. 

- Pavel Avdeyev, Chenlai Shi, Yuhao Tan, Kseniia Dudnyk, and Jian Zhou. Dirichlet diffusion score model for biological sequence generation. In _International Conference on Machine Learning_ , pp. 1276–1301. PMLR, 2023. 

- Amos Bairoch, Rolf Apweiler, Cathy H Wu, Winona C Barker, Brigitte Boeckmann, Serenella Ferro, Elisabeth Gasteiger, Hongzhan Huang, Rodrigo Lopez, Michele Magrane, et al. The universal protein resource (uniprot). _Nucleic acids research_ , 33(suppl ~~1~~ ):D154–D159, 2005. 

- Nils Aall Barricelli. On the origin and evolution of the genetic code i. wobbling and its potential significance. _Journal of Theoretical Biology_ , 67(1):85–109, 1977. 

- Bj¨orn Barz and Joachim Denzler. Hierarchy-based image embeddings for semantic image retrieval. In _2019 IEEE winter conference on applications of computer vision (WACV)_ , pp. 638–647. IEEE, 2019. 

- Samy Bengio, Jason Weston, and David Grangier. Label embedding trees for large multi-class tasks. _Advances in neural information processing systems_ , 23, 2010. 

- Luca Bertinetto, Romain Mueller, Konstantinos Tertikas, Sina Samangooei, and Nicholas A Lord. Making better mistakes: Leveraging class hierarchies with deep networks. In _Proceedings of the IEEE/CVF conference on computer vision and pattern recognition_ , pp. 12506–12515, 2020. 

- Nicholas Boyd, Brandon M Anderson, Brent Townshend, Ryan Chow, Connor J Stephens, Ramya Rangan, Matias Kaplan, Meredith Corley, Akshay Tambe, Yuzu Ido, et al. Atom-1: A foundation model for rna structure and function built on chemical mapping data. _bioRxiv_ , pp. 2023–12, 2023. 

- Bryan Briney and Dennis R Burton. Massively scalable genetic analysis of antibody repertoires. _BioRxiv_ , pp. 447813, 2018. 

- Tom B Brown. Language models are few-shot learners. _arXiv preprint arXiv:2005.14165_ , 2020. 

- Florian Buhr, Sujata Jha, Michael Thommen, Joerg Mittelstaet, Felicitas Kutz, Harald Schwalbe, Marina V Rodnina, and Anton A Komar. Synonymous codons direct cotranslational folding toward different protein conformations. _Molecular cell_ , 61(3):341–351, 2016. 

- NJ Caplen. Gene therapy progress and prospects. downregulating gene expression: the impact of rna interference. _Gene therapy_ , 11(16):1241–1248, 2004. 

- Bo Chen, Xingyi Cheng, Pan Li, Yangli-ao Geng, Jing Gong, Shen Li, Zhilei Bei, Xu Tan, Boyan Wang, Xin Zeng, et al. xtrimopglm: unified 100b-scale pre-trained transformer for deciphering the language of protein. _arXiv preprint arXiv:2401.06199_ , 2024. 

- Jiayang Chen, Zhihang Hu, Siqi Sun, Qingxiong Tan, Yixuan Wang, Qinze Yu, Licheng Zong, Liang Hong, Jin Xiao, Tao Shen, et al. Interpretable rna foundation model from unannotated data for highly accurate rna structure and function predictions. _arXiv preprint arXiv:2204.00300_ , 2022. 

- Ken Chen, Yue Zhou, Maolin Ding, Yu Wang, Zhixiang Ren, and Yuedong Yang. Self-supervised learning on millions of pre-mrna sequences improves sequence-based rna splicing prediction. _bioRxiv_ , pp. 2023–01, 2023. 

11 

- Xingyi Cheng, Bo Chen, Pan Li, Jing Gong, Jie Tang, and Le Song. Training compute-optimal protein language models. _bioRxiv_ , pp. 2024–06, 2024. 

- Yanyi Chu, Dan Yu, Yupeng Li, Kaixuan Huang, Yue Shen, Le Cong, Jason Zhang, and Mengdi Wang. A 5’ utr language model for decoding untranslated regions of mrna and function predictions. _Nature Machine Intelligence_ , 6(4):449–460, 2024. 

- Suzanne Clancy and William Brown. Translation: Dna to mrna to protein. _Nature Education_ , 1(1): 101, 2008. 

- Genome Reference Consortium et al. Genome reference consortium human build 38 (grch38). _Database (GenBank or RefSeq)_ , 2013. 

- Hugo Dalla-Torre, Liam Gonzalez, Javier Mendoza-Revilla, Nicolas Lopez Carranza, Adam Henryk Grzywaczewski, Francesco Oteri, Christian Dallago, Evan Trop, Bernardo P de Almeida, Hassan Sirelkhatim, et al. The nucleotide transformer: Building and evaluating robust foundation models for human genomics. _BioRxiv_ , pp. 2023–01, 2023. 

- Jacob Devlin, Ming-Wei Chang, Kenton Lee, and Kristina Toutanova. Bert: Pre-training of deep bidirectional transformers for language understanding, 2019. URL https://arxiv.org/ abs/1810.04805. 

- Michay Diez, Santiago Gerardo Medina-Mu˜noz, Luciana Andrea Castellano, Gabriel da Silva Pescador, Qiushuang Wu, and Ariel Alejandro Bazzini. icodon customizes gene expression based on the codon composition. _Scientific Reports_ , 12(1):12126, 2022. 

- Ahmed Elnaggar, Michael Heinzinger, Christian Dallago, Ghalia Rehawi, Yu Wang, Llion Jones, Tom Gibbs, Tamas Feher, Christoph Angerer, Martin Steinegger, et al. Prottrans: Toward understanding the language of life through self-supervised learning. _IEEE transactions on pattern analysis and machine intelligence_ , 44(10):7112–7127, 2021. 

- Noelia Ferruz, Steffen Schmidt, and Birte H¨ocker. Protgpt2 is a deep unsupervised language model for protein design. _Nature communications_ , 13(1):4348, 2022. 

- Joerg KH Franke, Frederic Runge, Ryan Koeksal, Rolf Backofen, and Frank Hutter. Rnaformer: A simple yet effective deep learning model for rna secondary structure prediction. _bioRxiv_ , pp. 2024–02, 2024. 

- Andrea Frome, Greg S Corrado, Jon Shlens, Samy Bengio, Jeff Dean, Marc’Aurelio Ranzato, and Tomas Mikolov. Devise: A deep visual-semantic embedding model. _Advances in neural information processing systems_ , 26, 2013. 

- Xiang-Dong Fu. Non-coding rna: a new frontier in regulatory biology. _National science review_ , 1 (2):190–204, 2014. 

- Ashima Garg, Depanshu Sani, and Saket Anand. Learning hierarchy aware features for reducing mistake severity. In _European Conference on Computer Vision_ , pp. 252–267. Springer, 2022. 

- Francis Gosselin and Amal Zouaq. Sorbet: A siamese network for ontology embeddings using a distance-based regression loss and bert. In _International Semantic Web Conference_ , pp. 561–578. Springer, 2023. 

- Ann-Christin Groher, Sven Jager, Christopher Schneider, Florian Groher, Kay Hamacher, and Beatrix Suess. Tuning the performance of synthetic riboswitches using machine learning. _ACS synthetic biology_ , 8(1):34–44, 2018. 

- Albert Gu and Tri Dao. Mamba: Linear-time sequence modeling with selective state spaces. _arXiv preprint arXiv:2312.00752_ , 2023. 

- Ameya Harmalkar, Roshan Rao, Yuxuan Richard Xie, Jonas Honer, Wibke Deisting, Jonas Anlahr, Anja Hoenig, Julia Czwikla, Eva Sienz-Widmann, Doris Rau, et al. Toward generalizable prediction of antibody thermostability using machine learning on sequence and structure features. In _Mabs_ , volume 15, pp. 2163584. Taylor & Francis, 2023. 

12 

Yuan He, Zhangdie Yuan, Jiaoyan Chen, and Ian Horrocks. Language models as hierarchy encoders. _arXiv preprint arXiv:2401.11374_ , 2024. 

- Brian L Hie, Varun R Shanker, Duo Xu, Theodora UJ Bruun, Payton A Weidenbacher, Shaogeng Tang, Wesley Wu, John E Pak, and Peter S Kim. Efficient evolution of human antibodies from general protein language models. _Nature Biotechnology_ , 42(2):275–283, 2024. 

- Henry Kenlay, Fr´ed´eric A Dreyer, Aleksandr Kovaltsuk, Dom Miketa, Douglas Pires, and Charlotte M Deane. Large scale paired antibody language models. _arXiv preprint arXiv:2403.17889_ , 2024. 

- Yoon Kim. Convolutional neural networks for sentence classification. In Alessandro Moschitti, Bo Pang, and Walter Daelemans (eds.), _Proceedings of the 2014 Conference on Empirical Methods in Natural Language Processing (EMNLP)_ , pp. 1746–1751, Doha, Qatar, October 2014. Association for Computational Linguistics. doi: 10.3115/v1/D14-1181. URL https://aclanthology.org/D14-1181. 

- Jon M Laurent, Joseph D Janizek, Michael Ruzo, Michaela M Hinks, Michael J Hammerling, Siddharth Narayanan, Manvitha Ponnapati, Andrew D White, and Samuel G Rodriques. Lab-bench: Measuring capabilities of language models for biology research. _arXiv preprint arXiv:2407.10362_ , 2024. 

- Sizhen Li, Saeed Moayedpour, Ruijiang Li, Michael Bailey, Saleh Riahi, Lorenzo Kogler-Anele, Milad Miladi, Jacob Miner, Dinghai Zheng, Jun Wang, et al. Codonbert: Large language models for mrna design and optimization. _bioRxiv_ , pp. 2023–09, 2023. 

- Zeming Lin, Halil Akin, Roshan Rao, Brian Hie, Zhongkai Zhu, Wenting Lu, Nikita Smetanin, Robert Verkuil, Ori Kabeli, Yaniv Shmueli, et al. Evolutionary-scale prediction of atomic-level protein structure with a language model. _Science_ , 379(6637):1123–1130, 2023. 

- Chuang Liu, Qiangqiang Shi, Xiangang Huang, Seyoung Koo, Na Kong, and Wei Tao. mrna-based cancer therapeutics. _Nature Reviews Cancer_ , 23(8):526–543, 2023. 

- Hao Liu, Yehoshua Perl, and James Geller. Concept placement using bert trained by transforming and summarizing biomedical ontology structure. _Journal of Biomedical Informatics_ , 112:103607, 2020a. 

- Shaoteng Liu, Jingjing Chen, Liangming Pan, Chong-Wah Ngo, Tat-Seng Chua, and Yu-Gang Jiang. Hyperbolic visual embedding learning for zero-shot recognition. In _Proceedings of the IEEE/CVF conference on computer vision and pattern recognition_ , pp. 9273–9281, 2020b. 

- Yi Liu, Qian Yang, and Fangzhou Zhao. Synonymous but not silent: the codon usage code for gene expression and protein folding. _Annual review of biochemistry_ , 90(1):375–401, 2021. 

- Yinhan Liu, Myle Ott, Naman Goyal, Jingfei Du, Mandar Joshi, Danqi Chen, Omer Levy, Mike Lewis, Luke Zettlemoyer, and Veselin Stoyanov. Ro _{_ bert _}_ a: A robustly optimized _{_ bert _}_ pretraining approach, 2020c. URL https://openreview.net/forum?id=SyxS0T4tvS. 

- C´eline Marquet, Michael Heinzinger, Tobias Olenyi, Christian Dallago, Kyra Erckert, Michael Bernhofer, Dmitrii Nechaev, and Burkhard Rost. Embeddings from protein language models predict conservation and variant effects. _Human genetics_ , 141(10):1629–1647, 2022. 

- Artem Moskalev, Mangal Prakash, Rui Liao, and Tommaso Mansi. Se(3)-hyena operator for scalable equivariant learning, 2024. URL https://arxiv.org/abs/2407.01049. 

- Eric Nguyen, Michael Poli, Matthew G Durrant, Armin W Thomas, Brian Kang, Jeremy Sullivan, Madelena Y Ng, Ashley Lewis, Aman Patel, Aaron Lou, et al. Sequence modeling and design from molecular to genome scale with evo. _BioRxiv_ , pp. 2024–02, 2024a. 

- Eric Nguyen, Michael Poli, Marjan Faizi, Armin Thomas, Michael Wornow, Callum Birch-Sykes, Stefano Massaroli, Aman Patel, Clayton Rabideau, Yoshua Bengio, et al. Hyenadna: Long-range genomic sequence modeling at single nucleotide resolution. _Advances in neural information processing systems_ , 36, 2024b. 

13 

- Thijs Nieuwkoop, Barbara R Terlouw, Katherine G Stevens, Richard A Scheltema, Dick De Ridder, John Van der Oost, and Nico J Claassens. Revealing determinants of translation efficiency via whole-gene codon randomization and machine learning. _Nucleic acids research_ , 51(5):2363– 2376, 2023. 

- Tobias H Olsen, Fergus Boyles, and Charlotte M Deane. Observed antibody space: A diverse database of cleaned, annotated, and translated unpaired and paired antibody sequences. _Protein Science_ , 31(1):141–146, 2022. 

- Carlos Outeiral and Charlotte M Deane. Codon language embeddings provide strong signals for use in protein engineering. _Nature Machine Intelligence_ , 6(2):170–179, 2024. 

- Norbert Pardi, Michael J Hogan, Frederick W Porter, and Drew Weissman. mrna vaccines—a new era in vaccinology. _Nature reviews Drug discovery_ , 17(4):261–279, 2018. 

- Sujatha Thankeswaran Parvathy, Varatharajalu Udayasuriyan, and Vijaipal Bhadana. Codon usage bias. _Molecular biology reports_ , 49(1):539–565, 2022. 

- Zhangzhi Peng, Benjamin Schussheim, and Pranam Chatterjee. Ptm-mamba: A ptm-aware protein language model with bidirectional gated mamba blocks. _bioRxiv_ , 2024. 

- Rafael Josip Peni´c, Tin Vlaˇsi´c, Roland G Huber, Yue Wan, and Mile Siki´c.[ˇ] Rinalmo: Generalpurpose rna language models can generalize well on structure prediction tasks. _arXiv preprint arXiv:2403.00043_ , 2024. 

- Michael Poli, Stefano Massaroli, Eric Nguyen, Daniel Y Fu, Tri Dao, Stephen Baccus, Yoshua Bengio, Stefano Ermon, and Christopher R´e. Hyena hierarchy: Towards larger convolutional language models. In _International Conference on Machine Learning_ , pp. 28043–28078. PMLR, 2023. 

- A Radford. Improving language understanding by generative pre-training. 2018. 

- Alec Radford, Jeffrey Wu, Rewon Child, David Luan, Dario Amodei, Ilya Sutskever, et al. Language models are unsupervised multitask learners. _OpenAI blog_ , 1(8):9, 2019. 

- Peter J Rousseeuw. Silhouettes: a graphical aid to the interpretation and validation of cluster analysis. _Journal of computational and applied mathematics_ , 20:53–65, 1987. 

- Jeffrey A Ruffolo, Jeffrey J Gray, and Jeremias Sulam. Deciphering antibody affinity maturation with language models and weakly supervised learning. _arXiv preprint arXiv:2112.07782_ , 2021. 

- Ugur Sahin, Katalin Karik´o, and Ozlem T¨ureci.[¨] mrna-based therapeutics—developing a new class of drugs. _Nature reviews Drug discovery_ , 13(10):759–780, 2014. 

- Conrad L Schoch, Stacy Ciufo, Mikhail Domrachev, Carol L Hotton, Sivakumar Kannan, Rogneda Khovanskaya, Detlef Leipe, Richard Mcveigh, Kathleen O’Neill, Barbara Robbertse, et al. Ncbi taxonomy: a comprehensive update on curation, resources and tools. _Database_ , 2020:baaa062, 2020. 

- Jetze Schuurmans and Flavius Frasincar. Global hierarchical neural networks using hierarchical softmax. _arXiv preprint arXiv:2308.01210_ , 2023. 

- Damiano Sgarbossa, Cyril Malbranke, and Anne-Florence Bitbol. Protmamba: a homology-aware but alignment-free protein state space model. _bioRxiv_ , pp. 2024–05, 2024. 

- Paul M Sharp and Wen-Hsiung Li. The codon adaptation index-a measure of directional synonymous codon usage bias, and its potential applications. _Nucleic acids research_ , 15(3):1281–1295, 1987. 

- Richard W Shuai, Jeffrey A Ruffolo, and Jeffrey J Gray. Iglm: Infilling language modeling for antibody sequence design. _Cell Systems_ , 14(11):979–989, 2023. 

- Hannes Stark, Bowen Jing, Chenyu Wang, Gabriele Corso, Bonnie Berger, Regina Barzilay, and Tommi Jaakkola. Dirichlet flow matching with applications to dna sequence design. _arXiv preprint arXiv:2402.05841_ , 2024. 

14 

- Baris E Suzek, Hongzhan Huang, Peter McGarvey, Raja Mazumder, and Cathy H Wu. Uniref: comprehensive and non-redundant uniprot reference clusters. _Bioinformatics_ , 23(10):1282–1288, 2007. 

- V Ashley Villar, Kaylee de Soto, and Alex Gagliano. Hierarchical cross-entropy loss for classification of astrophysical transients. _arXiv preprint arXiv:2312.02266_ , 2023. 

- Yuning Yang, Gen Li, Kuan Pang, Wuxinhao Cao, Xiangtao Li, and Zhaolei Zhang. Deciphering 3’utr mediated gene regulation using interpretable deep representation learning. _bioRxiv_ , pp. 2023–09, 2023. 

- He Zhang, Liang Zhang, Ang Lin, Congcong Xu, Ziyu Li, Kaibo Liu, Boxiang Liu, Xiaopin Ma, Fanfan Zhao, Huiling Jiang, et al. Algorithm for optimized mrna design improves stability and immunogenicity. _Nature_ , 621(7978):396–403, 2023. 

- Zhihan Zhou, Yanrong Ji, Weijian Li, Pratik Dutta, Ramana Davuluri, and Han Liu. Dnabert2: Efficient foundation model and benchmark for multi-species genome. _arXiv preprint arXiv:2306.15006_ , 2023. 

15 

## A APPENDIX 

## A.1 CODON HIERARCHY 

Figure 6 shows the formalized codon hierarchy used in Helm pre-training.The root node _R_ of this tree represents a node corresponding to all codons. This root node has two immediate child nodes: coding codons _C_ coding and non-coding codons _C_ non-coding. The non-coding codons _C_ non-coding further branch into two child nodes: the start codon node _C_ start and the stop codon node _C_ stop. The start codon node _C_ start has a single leaf node corresponding to the codon AUG. The stop codon node _C_ stop has three leaf nodes corresponding to the codons UAA, UAG, and UGA. On the other side of the hierarchy, the coding codons _C_ coding are organized into multiple child nodes, each corresponding to a specific amino acid _Aj_ . Each amino acid node _Aj_ has a number of child nodes, each corresponding to a synonymous codon that encodes for _Aj_ . Let Codonsp _Aj_ q “ t _Ci_ 1 _, Ci_ 2 _, . . . , Cim_ u denote the set of all synonymous codons for the amino acid _Aj_ . These synonymous codons preserve the same amino acid, allowing for degeneracy in the genetic code. The complete hierarchical structure is thus represented by the tree _H_ “ p _V, E_ q, where _V_ includes the root node, all internal nodes (corresponding to coding and non-coding codons, start/stop codons, and amino acids), and all leaf nodes (corresponding to individual codons). The edges _E_ define the hierarchical relationships between these nodes. 

**==> picture [198 x 116] intentionally omitted <==**

Figure 6: Formalized tree of the codon hierarchy used for pre-training HELM models 

## A.2 PRE-TRAINING DETAILS 

We experimented with GPT-2, Mamba, and Hyena architectures pre-trained on a curated dataset. GPT-2 was trained with both MLM and CLM objective, while Mamba and Hyena were trained exclusively with CLM, given that Mamba is specifically designed for Causal Language Modeling, and recent findings show that CLM is superior to MLM for representation learning (Nguyen et al., 2024b). The models are pre-trained with either vanilla cross-entropy loss (vanilla XE) or hierarchical cross-entropy loss (HXE), also referred to as the HELM model (See Sec. 4.1 in main text). 

With codon tokenization, the maximum context length for pre-training is 444 tokens, equivalent to the longest sequence of 1332 nucleotides in the dataset. However, the models are designed to support sequences up to 2048 tokens, thanks to a positional embedding layer that scales to 2048 positional embeddings, offering flexibility for future use with longer sequences without architectural changes. All models were pre-trained for 40 epochs on 8 Nvidia A100 GPUs. For downstream tasks, a 1 million-parameter TextCNN(Kim, 2014) head was used for fine-tuning, following common probing techniques(Marquet et al., 2022; Chen et al., 2024; Outeiral & Deane, 2024; Harmalkar et al., 2023). 

All models are designed to have approximately 50 million parameters. GPT-2 used 10 layers with a hidden size of 640 and an intermediate size of 2560. For position embedding, we follow the strategy used in GPT-2. We employ an embedding layer and add the embedded positional embeddings to the token embeddings. This approach is consistent across all models in our study. 

Although GPT-2 supports CLM by design, we use attention without causal masking for creating MLM variant of it. We employ the AdamW optimizer with a learning rate scheduler using linear warmup and cosine decay. Initially, we use a learning rate of 1e-3 for all models. For hierarchical HELM models trained with HXE loss, we reduced the learning rate to 1e-4 for all models to accom- 

16 

modate the smaller scale of the loss compared to XE. We experimented with three different _α_ values for HXE: 0.2, 0.4, and 0.6 (See Sec. 3 in main text for details) with _α_ “ 0 _._ 2 performing the best overall. 

All models are trained using 8 NVIDIA A100 GPUs, each with 80GB of GPU memory. We utilized mixed-precision training (AMP) to improve computational efficiency. The distributed training setup allowed us to effectively use a batch size of 1024 (128 per GPU across 8 GPUs). 

We initially experimented with longer training durations but found no significant improvement beyond 40 epochs. Therefore, all models are trained for 40 epochs to ensure consistent comparison and efficient use of computational resources. The hyperparameters used for training are summarized in the following table: 

Table 5: Hyperparameters for trained LM Models 

|**Hyperparameter**|**GPT-2**|**Mamba**|**Hyena**|
|---|---|---|---|
|Number of layers|10|40|7|
|Hidden size|640|256|768|
|Intermediate size|2560|1024|3072|
|Batch size|1024|1024|1024|
|Learning rate (XE)|1e-3|1e-3|1e-4|
|Learning rate (HXE)|1e-4|1e-4|1e-4|
|Minimum learning rate|1e-5|1e-5|1e-6|
|Weight decay|0.1|0.1|0.1|
|Number of epochs|40|40|40|
|Vocabulary size|70|70|70|



## A.3 DOWNSTREAM TASK FINETUNING DETAILS 

To evaluate the effectiveness of our pre-trained LMs on downstream tasks, we employ probing approach (Marquet et al., 2022; Chen et al., 2024; Outeiral & Deane, 2024; Harmalkar et al., 2023) using TextCNN (Kim, 2014). This allows us to assess the quality and transferability of the learned representations across various downstream predictive tasks. 

In our implementation of TextCNN, we set the embedding size to 640 to match the hidden size of our models, ensuring consistency across all probing experiments. The convolutional layer size is fixed at 100, which we find to provide a good balance between model capacity and computational efficiency. To focus solely on evaluating the quality of the learned representations, we freeze the weights of the pre-trained LMs, using them as fixed feature extractors to generate embeddings for the probing experiments. We conduct a comprehensive hyperparameter search to optimize the performance of the TextCNN probe on each downstream task. Our search strategy employs a grid search methodology, exploring a range of learning rates and batch sizes. Specifically, we investigate learning rates of 3e-4, 1e-4, and 1e-5, which span a reasonable range for finetuning neural networks. For batch sizes, we examine values of 8, 16, 32, and 64, allowing us to balance between update frequency and the stability of gradient estimates. The combination of three learning rates and four batch sizes results in twelve distinct configurations for each downstream task. We train the TextCNN probe using each of these configurations and evaluate their performance on a hold-out validation set to choose the best hyperparameters. For our final results, we report the performance as measured on a separate test set. This approach ensures that we are comparing the most optimized versions of each probing model, providing a fair assessment of the underlying representations learned by our pre-trained models. For all datasets, whether they come with predefined splits or not, we maintained a consistent data partitioning strategy. We divide the data into training, validation, and test sets with ratios of 0.75, 0.15, and 0.15, respectively. This split ensures a substantial portion of data for training while allocating sufficient samples for validation and testing. In cases where the datasets for downstream tasks does not come with predefined train-validation-test splits, we implement a robust splitting strategy. We randomly divide the data into training, validation, and test sets, maintaining consistent proportions across all tasks. To account for potential variability introduced by this random splitting, we repeat the entire process using three different random seeds. The reported results for these tasks represent the average performance across these three splits, providing a more reliable estimate of the model’s 

17 

generalization capabilities. This comprehensive finetuning and evaluation process allows us to systematically and fairly assess the transferability and quality of the representations learned by our pre-trained models. 

## A.4 TOKENIZATION STRATEGY EXPERIMENTS 

We conducted experiments to compare the performance of different tokenization strategies on various mRNA datasets, including nucleotide-level, 6-mer, and codon-level tokenization. The experiments were performed using a 50M parameter GPT-2 model with a Masked Language Modeling (MLM) objective. Other experimental setups, such as data processing, training pipelines, and evaluation metrics, were kept consistent across all models to ensure a fair comparison of tokenization strategies. 

- A.4.1 TOKENIZATION STRATEGIES 

   - **Nucleotide-level Tokenization:** This strategy treats each nucleotide (A, C, G, U) as a single token, resulting in a vocabulary size of 4. 

   - **6-mer Tokenization:** In this approach, sequences are split into overlapping or nonoverlapping chunks of six nucleotides, generating a more complex vocabulary. 

   - **Codon-level Tokenization:** Codon-level tokenization represents sequences as triplets of nucleotides, resulting in a vocabulary of 64 codons, corresponding directly to amino acids. 

## A.4.2 RESULTS 

Table 6 presents a comparison of the performance of different tokenization strategies across several mRNA datasets in terms of Spearman rank correlation (higher the better). Codon-level tokenization generally performs best across most datasets, except for mRFP, where 6-mer tokenization outperformed codon-level tokenization. 

Table 6: Comparison of tokenization strategies across different mRNA datasets. Codon-level tokenization generally performs best, with 6-mer outperforming on mRFP. 

|**Dataset**|**Nucleotide-level**|**Codon-level**|**6-mer**|
|---|---|---|---|
|Ab1|0.699|**0.747**|0.733|
|Ab2|0.569|**0.599**|0.582|
|MLOS|0.528|**0.654**|0.625|
|Tc-Riboswitches|0.533|**0.570**|0.562|
|mRFP|0.820|0.754|**0.857**|



The results show that codon-level tokenization captures the biological significance of mRNA sequences and is more suitable for most tasks. However, on MRFP and iCodon datasets, 6-mer tokenization yielded better performance.. The 50M parameter GPT-2 model with the MLM objective was used in all experiments, and all other experimental setups remained the same to facilitate fair comparison. For further experimental details and setup, please refer to this appendix. 

## A.5 ENTROPY DETAILS 

Table 7 reveals that MLOS, Tc-Riboswitches, and mRFP datasets exhibit lower entropy values, indicating stronger codon usage bias compared to Ab1, Ab2, and iCodon datasets which have higher entropy and more uniform codon distributions. This observation aligns with our hypothesis, as HELM models achieve greater improvements in datasets with skewed codon usage, suggesting that hierarchical learning better captures and leverages these codon biases for enhanced accuracy. 

## A.6 IMPACT OF THE CHOICE OF _α_ FOR HXE LOSS 

In this section, we present a detailed analysis of the impact of the hyperparameter _α_ on the performance of models trained using the Hierarchical Cross-Entropy (HXE) loss. The _α_ parameter in 

18 

Table 7: Average entropy values of synonymous codon distributions for the top five most frequent amino acids in each dataset. Datasets with lower entropy values, such as MLOS, Tc-Riboswitches, mRFP, and iCodon, exhibit stronger synonymous codon usage bias, correlating with the enhanced performance of hierarchical HELM models on these datasets (see Fig. 2 and Table 2). 

|Dataset|Average Entropy (top-5)|
|---|---|
|Ab1|1.81|
|Ab2|1.81|
|MLOS|1.62|
|iCodon|1.77|
|Tc-Riboswitches|1.63|
|mRFP|1.20|



the HXE loss plays a crucial role in weighting the importance of hierarchical relationships during model training. Specifically, _α_ controls how much weight is given to mistakes that violate the hierarchical structure of mRNA sequences, where codons are organized based on their synonymous relationships. 

As explained in Sec. 3, the HXE loss leverages the hierarchical nature of mRNA sequences by applying differential penalties to the prediction errors based on their position within the hierarchy. The weighting function _λ_ p _C_ q is _λ_ p _C_ q “ expp´ _αh_ p _C_ qq, where _h_ p _C_ q is the height of the node _C_ and _α_ ą 0, determines the extent to which errors are penalized. Higher values of _α_ increase the penalty for mistakes higher up in the hierarchy (e.g., confusing codons that code for different amino acids), while lower values of _α_ result in a more uniform penalty across the hierarchy. 

Table 8: Ablation study on HXE loss _α_ across downstream tasks 

|**Hyperparameter**|**Ab1**|**Ab2**|**iCodon**|**mRFP**|**Tc-Riboswitches**|
|---|---|---|---|---|---|
|_Transformer HELM_|_(MLM)_|||||
|_α_“0_._2|0.767|0.609|0.525|0.822|0.626|
|_α_“0_._4|0.767|0.608|0.511|0.831|0.653|
|_α_“0_._6|0.762|0.599|0.508|0.796|0.582|
|_Transformer HELM_|_(CLM)_|||||
|_α_“0_._2|0.760|0.614|0.529|0.849|0.619|
|_α_“0_._4|0.762|0.608|0.527|0.841|0.551|
|_α_“0_._6|0.752|0.592|0.526|0.798|0.580|



To assess the impact of _α_ we evaluated the performance of the transformer models trained with the HXE loss using three different values of _α_ : 0.2, 0.4, and 0.6. These values were chosen to explore a range of hierarchical weighting, from mild to strong penalties for hierarchical errors. Table 8 summarizes the performance of the models on each downstream task. We observe the following trends: 

- _α_ =0.2: At this lower value of _α_ , the model applies relatively mild penalties for hierarchical mistakes. The performance across most tasks is stable, indicating that even a modest incorporation of hierarchical weighting can enhance the model’s performance by aligning with the biological structure of mRNA sequences. 

- _α_ =0.4: Increasing _α_ to 0.4 generally results in improved performance for MLM, particularly for the mRFP and Tc-Riboswitches tasks. This suggests that at this level, the model benefits from a stronger alignment with the hierarchical structure, which is critical for these tasks. However, the performance on some tasks (e.g., Ab1 and Ab2) remains stable, indicating that the benefit of increased _α_ might be task-dependent. 

- _α_ =0.6: When _α_ is further increased to 0.6, we observe a decline in performance for several tasks, including mRFP and Tc-Riboswitches. This suggests that an overly strong hierar- 

19 

chical penalty can restrict the model’s flexibility, leading to overfitting to the hierarchical relationships and a loss of generalization across diverse tasks. 

Thus, our experiments show that a moderate value of _α_ (0.2 to 0.4) generally yields the best results across the diverse set of tasks. This value strikes a balance between enforcing hierarchical structure and maintaining model flexibility. 

## A.7 SCALABILITY EXPERIMENTS 

In this section, we provide the details of our experiments with three GPT-2-based models: 20 million (20M), 50 million (50M), and 100 million (100M) parameters. All models were trained using the HELM framework with a Causal Language Modeling (CLM) objective. The performance was evaluated on downstream mRNA property prediction tasks. 

- A.7.1 MODEL CONFIGURATIONS 

   - **20M Model:** This model consists of 12 transformer layers, each with hidden size of 384 and intermediate size of 1536. 

   - **50M Model:** This model consists of 10 transformer layers, each with a hidden size of 640 and intermediate size of 2560. 

   - **100M Model:** This model consists of 14 transformer layers, each with a hidden size of 768 and intermediate size of 3072. 

All models were trained on the same mRNA dataset using the HELM-modified CLM objective, and we maintained a consistent training pipeline across all experiments. 

## A.7.2 RESULTS 

**==> picture [358 x 184] intentionally omitted <==**

Figure 7: Performance comparison of GPT-2 models with 20M, 50M, and 100M parameters trained using the HELM framework. 

This analysis illustrates the scalability of HELM and highlights the balance between model size and performance efficiency (see Fig. 7. The diminishing returns beyond 50M parameters suggest that optimal model sizes for mRNA tasks may lie within the 50M-100M parameter range. 

The training duration for each model configuration is illustrated in Figure 8. 

## A.8 AB-MRNA SEQUENCE REGION ANNOTATION EXPERIMENT 

In this experiment, we approached the problem of annotating specific regions within b-mRNA sequences as a multi-class classification task. Specifically, we aimed to predict the start and end 

20 

**==> picture [358 x 133] intentionally omitted <==**

Figure 8: Average Pre-training Time Across Models with Varying Parameter Counts 

positions of critical regions within the sequence: V (variable), SP (signal peptide), DJ (diversity and joining), and C (constant) regions. To achieve this, we designed a model that predicted seven key positions: the start and end of the V region, the start and end of the SP region, the start and end of the DJ region, and the start of the C region. Notably, we did not predict the end of the C region since this boundary is trivially determined in the context of the sequences. 

To ensure consistency across the dataset, we fixed the maximum number of nucleotides in the test dataset to 902. This allowed us to normalize the sequence length, ensuring that predictions were made for uniform positional slots across all samples. Each of the seven positions was treated as a separate prediction task within the classification framework. 

As a comparison metric, we utilized the average accuracy across all predicted regions. By measuring the accuracy for each start and end position independently and averaging these results, we obtained a holistic view of the model’s performance across the entire Ab-mRNA sequence. This metric enabled us to evaluate how well the model generalized across various regions and how effectively it could predict the boundaries of biologically relevant areas within the sequence. 

## A.9 PRE-TRAINING DATA CURATION AND STATISTICS 

As discussed in Sec. 4 in main text, we ensure that the mRNA data used for pre-training our models in this study is of the highest quality, with careful attention to preserving the biological diversity and representativeness of the sequences. We conduct statistical analyses to confirm that the curated dataset maintains a balanced representation of gene types, comparable to the original OAS human dataset and did not introduce any biases in the gene representation. 

First, we filtered sequences based on the _ANARCI status_ annotation in the dataset, excluding those with unusual residues, indels, truncations, or a lack of conserved cysteines, which are often problematic. We further refined our selection by focusing only on sequences with a V and J identity greater than 0.7, ensuring a high degree of similarity to known reference sequences. Additionally, we retained only those sequences labeled as _productive_ and _complete vdj_ , indicating they are fully functional and contain complete variable, diversity, and joining regions. For the purpose of this study, we restricted the dataset to human sequences only. Recognizing that the paired sequences in the database are significantly fewer in number compared to unpaired ones, we unpaired these sequences to increase the dataset’s size and diversity. We then performed sequence similarity analysis separately on paired and unpaired sequences to eliminate redundancy with a threshold of 0.5. To maintain a balanced representation, we manually adjusted the number of heavy and light chains. Finally, we compared the gene frequencies of heavy and light chains in our curated dataset against the original human OAS dataset to ensure that our curation process did not introduce artificial overrepresentation or underrepresentation of any gene types. This process yields 15 _._ 3 million sequences with 7 _._ 7 million heavy and 7 _._ 6 million light chains each. 

The following figures present the distribution of gene types for heavy and light chains in both the original and curated datasets, as well as a breakdown of heavy and light chain numbers, including Kappa (K) and Lambda (L) isotypes. 

21 

**==> picture [396 x 119] intentionally omitted <==**

**==> picture [396 x 170] intentionally omitted <==**

**==> picture [397 x 195] intentionally omitted <==**

Figure 9: Comparison of gene distributions between the original OAS human data and the curated dataset. (a) shows the gene distribution for heavy chains, and (b) shows the gene distribution for light chains. (c) illustrates the balanced numbers of heavy and light chains, including the distribution of Kappa and Lambda isotypes, along with V-allele distribution. 

22 

