bioRxiv preprint doi: https://doi.org/10.1101/2025.11.28.691095; this version posted November 29, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

## - PATCHDNA: A FLEXIBLE AND BIOLOGICALLY INFORMED ALTERNATIVE TO TOKENIZATION FOR DNA 

## **Alice Del Vecchio,** 

## **Chantriolnt-Andreas Kapourani,** 

**Abdullah M. Athar,** 

**Agnieszka Dobrowolska, Andrew Anighoro, Benjamin Tenmann, Lindsay Edwards,** 

**Cristian Regep** _[∗]_ Regent’s Place 338 Euston Road London, NW1 3BG 

## ABSTRACT 

DNA language models are emerging as powerful tools for representing genomic sequences, with recent progress driven by self-supervised learning. However, performance on downstream tasks is sensitive to tokenization strategies reflecting the complex encodings in DNA, where both regulatory elements and singlenucleotide changes can be functionally significant. Yet existing models are fixed to their initial tokenization strategy; single-nucleotide encodings result in long sequences that challenge transformer architectures, while fixed multi-nucleotide schemes like byte pair encoding struggle with character level modeling. Drawing inspiration from the Byte Latent Transformer’s combining of bytes into patches, we propose that ‘patching’ provides a competitive and more efficient alternative to tokenization for DNA sequences. Furthermore, patching eliminates the need for a fixed vocabulary, which offers unique advantages to DNA. Leveraging this, we propose a biologically informed strategy, using evolutionary conservation scores as a guide for ‘patch’ boundaries. By prioritizing conserved regions, our approach directs computational resources to the most functionally relevant parts of the DNA sequence. We show that models up to an order of magnitude smaller surpass current state-of-the-art performance in existing DNA benchmarks. Importantly, our approach provides the flexibility to change patching without retraining, overcoming a fundamental limitation of current tokenization methods. 

## 1 INTRODUCTION 

Self-supervised learning has led to a surge of interest in DNA language models, sequence models trained on raw nucleotide data to produce general-purpose genomic representations. These models have shown promise across diverse tasks, from identifying regulatory elements to variant effect prediction (Brixi et al., 2025; Nguyen et al., 2023; Schiff et al., 2024). A central challenge in adapting language modeling to DNA is how to tokenize the input sequence. Unlike natural language, where subword or word-level tokenization can exploit semantic structure and redundancy (Mielke et al., 2021), genomic sequences encode both fine-grained (e.g. letter level single-nucleotide variants) and coarse-grained (regulatory elements) information, often within the same genomic region. The choice of tokenization thus directly impacts both resolution and efficiency. 

Existing DNA models typically fix their tokenization strategy prior to training. Models that operate at the single-nucleotide level preserve maximal resolution but produce extremely long sequences that challenge transformer architectures. Conversely, fixed multi-nucleotide schemes such as k-mers or byte pair encoding improve efficiency but often lose critical single-base information. Prior work has 

- _∗_ Corresponding author: cristian@relationrx.com 

1 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.28.691095; this version posted November 29, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

shown that downstream performance can be highly sensitive to this tradeoff (Lindsey et al., 2024; Patel et al., 2024). Therefore exploring alternative tokenization strategies and their suitability for encoding DNA sequences is a compelling research direction. 

The Byte Latent Transformer (BLT), originally proposed for natural language processing, introduces a dynamic alternative to tokenization, that segments input sequences into variable-length patches based on predictive entropy (Pagnoni et al., 2024). This enables models to allocate attention and computation to regions of high uncertainty, capturing context-dependent structure more effectively. Recognizing the potential advantages that patching offers for genomic data, we introduce PatchDNA, a model that represents DNA sequences as contiguous, dynamically determined patches rather than individual tokens (Figure 1). This general framework aligns naturally with the structure of genomic data and offers clear advantages over traditional tokenization for DNA. Patching improves efficiency as patch sizes can far exceed the size of tokens, while preserving singlenucleotide resolution. Moreover, the lack of fixed vocabulary also offers greater flexibility than tokenization, enabling the design of more biologically informed approaches. 

## **Our key contributions can be summarized as follows:** 

- We extend dynamic patching for DNA by modifying the BLT framework and show that patches are a better alternative to token-level representations of genomic sequences in efficiency and flexibility. 

- We introduce a novel conservation-guided patching scheme that leverages evolutionary signals to guide patch boundaries, providing a biologically informed inductive bias. 

- We introduce re-patching, allowing the patching strategy of the model to be changed after pretraining, overcoming a fundamental limitation of current tokenization methods. This enables flexible downstream application with minimal computational overhead. 

Through extensive experiments, we show that conservation-guided patching systematically achieves the strongest results, while alternative patching strategies remain competitive. We further demonstrate the flexibility of the framework through re-patching, enabling models to adapt their patching strategy for different downstream tasks with no retraining from scratch. Our results demonstrate the value of patching in advancing genomic language modeling. 

**==> picture [417 x 146] intentionally omitted <==**

Figure 1: Overview of PatchDNA. ( **A** ) Unlike fixed tokenization methods, PatchDNA segments sequences into biologically meaningful patches without relying on a fixed vocabulary. ( **B** ) During pretraining, patch boundaries are guided by evolutionary conservation scores, enabling the model to focus computational resources on functionally important regions. ( **C** ) We introduce re-patching, enabling flexible downstream application with no retraining from scratch. 

## 2 EXISTING DNA TOKENIZATION SCHEMES 

Several tokenization strategies offer trade-offs between vocabulary size, biological interpretability, computational efficiency and exhaustiveness of coverage: 

2 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.28.691095; this version posted November 29, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

**K-mers:** The input sequence is split into fixed-length sub-strings of length _k_ , as done in the Nucleotide Transformer (Dalla-Torre et al., 2025). However, small changes to the input sequence can drastically alter the tokenized sequence, making it difficult for the model to align representations of near-identical inputs. This inconsistency hinders efficient learning and may degrade model performance (Zhou et al., 2023). 

**Byte-Pair Encoding (BPE)** To address issues with k-mer tokenization, DNABERT2 (Zhou et al., 2023) applies BPE (Sennrich et al., 2016) to DNA. This method iteratively merges the most frequent co-occurring nucleotides into variable-length tokens, enabling the discovery of common sequence motifs while controlling vocabulary growth. This is a popular approach, utilized by other DNA models such as GENA-LM (Fishman et al., 2025) and MistralDNA (Mourad, 2024). However, BPE-tokenized models have shown poor performance on character-level tasks in natural language, such as spelling (Pagnoni et al., 2024). This is a particularly relevant issue in DNA, where letter level single nucleotide variants are critical. 

**Learnable tokenization:** Approaches such as VQDNA (Li et al., 2024) and MxDNA (Qiao et al., 2024) learn discrete embeddings or mixture-of-experts assignments for sequence fragments, producing vocabularies tailored to genomic corpora. Although adaptive, these methods introduce additional training and inference overhead while not reducing the input sizes to the transformer, and the learned vocabulary are opaque. 

**Single nucleotide:** Despite these innovations, no single tokenization paradigm consistently outperforms others across diverse genomic tasks (Dotan et al., 2024; Lindsey et al., 2024; Patel et al., 2024). Consequently, the canonical nucleotide-level representation is still widely used, for instance in HyenaDNA (Nguyen et al., 2023), Caduceus (Schiff et al., 2024) and the 40B-parameter Evo2 (Brixi et al., 2025). This resolution is essential for fine-grained tasks such as variant effect prediction, which aims to accurately model DNA functional impact Benegas et al. (2025). However, it is computationally inefficient, as genomic sequences are far longer than natural language, and key regulatory elements, such as enhancers, can be over 100kb from their targets genes (Sanyal et al., 2012). Thus, effective sequence compression is critical for scalable DNA modeling. 

The approach presented here explores an alternative to tokenization that maintains single-nucleotide granularity, compresses low-information regions, remains interpretable, and allows post-training adaptation. This unique combination of features is unmet by existing methods and yields superior model performance. 

## 3 PATC HDNA: BIOLOGICALLY-INFORMED MODELING OF DNA 

## 3.1 PATCHING PRELIMINARIES 

We follow the patching framework set out by the BLT (Pagnoni et al., 2024). Let **x** = ( _x_ 1 _, x_ 2 _, . . . , xn_ ) be a vector denoting a sequence of _n_ bytes. A patching function is defined as _fp_ : **x** _�→_ **b** _∈{_ 0 _,_ 1 _}[n]_ , where _bi_ = 1 indicates that position _i_ marks the beginning of a new patch, and _bi_ = 0 otherwise. To ensure existence of at least a single patch we set _b_ 1 = 1. This binary sequence **b** = ( _b_ 1 _, b_ 2 _, . . . , bn_ ) partitions the input sequence **x** into _m_ =[�] _[n] i_ =1 _[b][i]_[contiguous] subsequences, or _patches_ , **p** = ( _p_ 1 _, p_ 2 _, . . . , pm_ ). 

We distinguish between tokens and patches in the context of sequence modeling. Tokens are predefined groupings of bytes drawn from a finite vocabulary _V_ , which is determined prior to training. In contrast, patches are variable-length subsequences derived computationally from the input **x** by the patching function _fp_ , without relying on a fixed vocabulary. 

**Entropy-based patching:** In BLT, patch boundaries are determined dynamically based on predictiveˆ uncertainty. Specifically, the patching function relies on the estimated conditional entropy _H_ ( _xi | x_ 1 _, . . . , xi−_ 1) computed by a lightweight next-token prediction model. A new patch is initiated when the entropy exceeds a predefined threshold _θH_ . Formally, the entropy-based patching function is defined as: 

**==> picture [213 x 26] intentionally omitted <==**

3 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.28.691095; this version posted November 29, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

The threshold _θH_ controls a tradeoff between granularity and efficiency: lower values yield smaller patches and longer sequences; higher values result in coarser patches and improved efficiency. 

**Generalized patching strategy:** We define a flexible class of patching functions _fp_ where boundaries are determined when the scoring function _gp_ , evaluated over the input sequence, exceeds a predefined threshold _θp_ : 

**==> picture [133 x 25] intentionally omitted <==**

Throughout, we use _gp_ and _θp_ to define the patching strategy. 

## 3.2 APPLICATION OF PATCHING FOR DNA MODELING 

The novelty of our work lies in demonstrating the unique advantages of patching for DNA language models. While the BLT framework was developed for NLP, its potential extensions to genomics remain unexplored. Unlike BLT, we move beyond entropy-based patching and show that the lack of fixed vocabulary allows more tailored patching functions that can be designed to incorporate domain-specific inductive biases. Leveraging this, we propose biologically informed patching approaches, where we highlight the superiority of conservation-based patching compared to previous methods. We further extend the framework in several ways. First, we introduce _re-patching_ , allowing patching strategies to be modified after pretraining, a capability particularly valuable for DNA and potentially other domains. Second, while BLT primarily focuses on generation, we demonstrate that extracting embeddings at single-nucleotide resolution provides unique advantages for genomic analysis. Finally, DNA sequences are much longer than typical NLP inputs. While BLT only considers sequence lengths up to 16k bytes, we process sequences exceeding 100k nucleotides by using larger average patch sizes, yielding far fewer FLOPs than existing DNA models at similar lengths (see Table 16 in Section A.3.3). Achieving equivalent efficiency with tokenization would require 20-mer tokens, leading to an intractable vocabulary of size 4[20] . Together, these extensions establish patching as a practical and scalable paradigm for modeling realistic DNA sequences. 

## 3.3 CONSERVATION-DRIVEN PATCHING 

We apply the generalized patching framework to genomic sequences by treating each byte as one of the four canonical nucleotides (A, C, G, T) or the unknown base N. While entropy-based patching in BLT is motivated by linguistic ambiguity, we hypothesize that in the genomic domain, computational focus should instead align with regions of high evolutionary conservation (Figure 1B). 

To implement this, we define the scoring function _gp_ as the PhyloP conservation score (Pollard et al., 2010; Siepel et al., 2005), a scalar value derived from multi-species alignments (Edgar & Batzoglou, 2006) that quantifies the evolutionary constraint at each nucleotide. In Section 4, we demonstrate that conservation-based patching serves as a strong general-purpose strategy for DNA language models, offering robust performance across diverse downstream tasks. 

## 3.4 RE-PATCHING 

Genomic tasks often require modeling context or cell-type-specific signals, and the optimal patching strategy may vary by task. As discussed in Section 2, different tokenization schemes can yield varying performance across distinct genomic tasks. 

To accommodate this, we introduce _re-patching_ , a novel capability to redefine patch boundaries after pretraining. Unlike models constrained by fixed token vocabularies, our approach enables post-hoc modification on the patching function _fp_ , which depends only on the scoring function _gp_ and threshold _θp_ . This makes it straightforward to substitute _gp_ in inference or fine-tuning time with task- or tissue-specific epigenetic signals, such as chromatin accessibility measured by DNase-seq (Klemm et al., 2019). See Section A.6 for further implementation details. As shown in Section 4.5, this simple adaptation yields substantial gains on cell-type–specific benchmarks, without requiring model retraining from scratch. Importantly, our approach is not constrained by a need for biological information, but can exploit it to guide patching when available and informative. When conservation or other biological signals are absent, the model can readily turn to alternative patching strategies, such as fixed patching, without requiring architectural changes (see Table 12 Section A.3.1). 

4 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.28.691095; this version posted November 29, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

## 3.5 ARCHITECTURE 

The backbone for the work above is the BLT model (Pagnoni et al., 2024), which is an autoregressive model consisting of three main components: a small local encoder, a deep latent global transformer, and a small local decoder. 

**Local encoder** : This is a shallow transformer that computes patch-level representations from a single-nucleotide input sequence **x** , using patch boundaries provided by the patching function _fp_ . It alternates between sliding window self-attention layers (operating over the nucleotide sequence) and cross-attention layers, following the Perceiver architecture (Jaegle et al., 2021). Patch representations are queries, which attend only to the nucleotides (keys) within their respective patch. 

**Latent global transformer** : This is a standard transformer (Vaswani et al., 2017), using rotary positional encodings (Su et al., 2021), operating on the patch embeddings produced by the local encoder. It models long-range interactions across the full sequence using global attention. Since the patch sequence **p** is much shorter than the input sequence **x** , this module can be made significantly deeper, allowing the bulk of the model’s capacity to focus on global reasoning without incurring prohibitive computational cost. 

**Local decoder** : This lightweight transformer updates the nucleotide-level representations from the local encoder to incorporate the patch embedding output from the global transformer. Like the local encoder, it alternates between sliding window self-attention and cross-attention layers. In this case, the single-nucleotide embeddings serve as queries, while the patch embeddings act as keys and values. A language modeling head is applied to the final nucleotide embeddings to produce logits for next-nucleotide prediction during autoregressive pretraining. 

## 3.5.1 PRETRAINING AND DOWNSTREAM USAGE 

We pretrain PatchDNA on the human reference genome using a next-nucleotide prediction objective, following the same training and validation splits as Caduceus (Schiff et al., 2024) and HyenaDNA (Nguyen et al., 2023), as originally defined by Kelley (2020). During pretraining, we set the patching threshold _θp_ to the 95th percentile of the scoring function _gp_ (based on PhyloP conservation scores, or entropy), resulting in an average patch size of approximately 20 nucleotides. See Section A.7 for results using other conservation scoring and sensitivity analysis at other thresholds. This enables efficient training with input contexts up to 131,000 base pairs. To our knowledge, this is the first transformer-based architecture in DNA language modeling capable of efficiently handling such long sequences at scale. We pretrain two main models: PatchDNA, a 19.2M parameter model with a 16 kbp context window, and PatchDNA-7M, a 7.7M parameter model with a 131 kbp context window. The latter is designed to enable fairer comparisons with other long-range sequence models, such as Caduceus (7.7M) and HyenaDNA (6.6M). We set a maximum patch size to prevent over-compression of the DNA sequence in non-conserved regions. Full hyperparameter and training details are provided in Section A.2. 

While the original BLT paper focused on generation tasks in natural language processing, we show that when pretrained on genomic sequences, the decoder’s nucleotide-level embeddings yield meaningful representations for a wide range of downstream tasks. These embeddings retain singlenucleotide resolution, making them particularly well suited for fine-grained genomic prediction problems. For all downstream applications, we extract the penultimate layer of the decoder as a nucleotide-level embedding representation. 

## 4 EXPERIMENTS 

We compare against a range of strong baselines (see Section A.1), including small models such as HyenaDNA (Nguyen et al., 2023) and Caduceus (Schiff et al., 2024) both with around 7 million parameters, as well as large-scale DNA models ranging from 110 million to 500 million parameters, including GENA-LM (Fishman et al., 2025), DNABERT2 (Zhou et al., 2023), MistralDNA (Mourad, 2024) and the Nucleotide Transformer variants (Dalla-Torre et al., 2025). In Section A.4, we present extensive ablations where we compare to PatchDNA-Entropy and PatchDNA-FixedPS20 models pretrained and evaluated with entropy and fixed patching. 

5 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.28.691095; this version posted November 29, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

## 4.1 NUCLEOTIDE TRANSFORMER BENCHMARK 

The NT benchmark spans 18 supervised classification tasks (300–1000 bp sequences) across three categories: regulatory element detection, splice site prediction, and chromatin profile annotation. Each task is framed as a supervised classification problem, and all models are evaluated using a standardized protocol repeated across five random seeds. Specifically, a frozen pretrained model encodes each DNA sequence into a latent embedding space, and a linear probe is trained on top of these fixed representations, similar to Marin et al. (2024). This setup enables a controlled comparison of representational quality irrespective of the underlying architecture. 

Figure 2 shows mean Matthews Correlation Coefficient (MCC) per category. PatchDNA achieves the highest average MCC in regulatory elements and splicing tasks, and remains competitive on chromatin profile classification, matching larger-scale models such as NT-MS-500M. Detailed results for all 18 tasks are given in Section A.3.1. We further show that PatchDNA outperforms strong baselines under finetuning (Section A.3.1), in addition to the probing results reported here. 

**==> picture [397 x 128] intentionally omitted <==**

Figure 2: Mean MCC across task categories on the NT benchmark. Models are grouped by size: orange shades indicate small models, and grey shades represent large models. Error bars denote one standard deviation across five seeds. 

## 4.2 DART-EVAL BENCHMARK 

Next, we evaluate our model on DART-Eval (Patel et al., 2024), a benchmark covering five regulatory genomics tasks. These include distinguishing regulatory sequences from matched controls (Task 1), detecting transcription factor (TF) motifs (Task 2), identifying cell-type-specific signatures (Task 3), predicting regulatory activity levels (Task 4), and variant effect prediction (Task 5). The benchmark combines both classification and regression tasks, with settings that test zero-shot capabilities and supervised probing. 

We use the official DART-Eval implementation and adopt the _zero-shot_ configuration wherever it is available, specifically for Tasks 1, 2 and 5. These tasks are evaluated directly using model likelihoods or embeddings, without any additional training. For Tasks 3 and 4, which lack zero-shot variants, we follow the standard protocol and train probes on top of frozen embeddings. For Tasks 4 and 5, where multiple sub tasks exist, we report the mean across the tasks. Detailed results for sub tasks can be found in the A.3.2. 

For competing models, we report the values given in the original benchmark, which have been performed on one seed. As shown in Table 1, our model achieves the best overall performance on DART-Eval, with the best mean rank (2) across all five tasks. PatchDNA-Entropy is second best on the benchmark, highlighting the benefit of patching and the BLT architecture independently of conservation-based patching. While other models show strength on individual tasks, such as NT-MS-500M on Task 5 or HyenaDNA on Task 3, they do not generalize as broadly. 

## 4.3 BEND 

The BEND benchmark (Marin et al., 2024) combines sequence-level classification tasks, such as chromatin accessibility, histone modification, and CpG methylation, with nucleotide-level classifi- 

6 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.28.691095; this version posted November 29, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

Table 1: Performance on the DART-Eval benchmark. Raw task metrics are shown, taking the mean across sub tasks for Task 4 and Task 5. Overall mean rank across all tasks is computed in the final column. 

|**Model**<br>**Task 1 Task 2 Task 3**<br>**Task 4**<br>**Task 5**<br>Accuracy Accuracy Accuracy Spearman_R_ AUROC|**Model**<br>**Task 1 Task 2 Task 3**<br>**Task 4**<br>**Task 5**<br>Accuracy Accuracy Accuracy Spearman_R_ AUROC|**Model**<br>**Task 1 Task 2 Task 3**<br>**Task 4**<br>**Task 5**<br>Accuracy Accuracy Accuracy Spearman_R_ AUROC|**Model**<br>**Task 1 Task 2 Task 3**<br>**Task 4**<br>**Task 5**<br>Accuracy Accuracy Accuracy Spearman_R_ AUROC|**Model**<br>**Task 1 Task 2 Task 3**<br>**Task 4**<br>**Task 5**<br>Accuracy Accuracy Accuracy Spearman_R_ AUROC|**Mean rank**|
|---|---|---|---|---|---|
|||||||
|PatchDNA<br>PatchDNA-Entropy<br>HyenaDNA<br>GENA-LM-Large<br>NT-MS-500M<br>Caduceus-ps<br>DNABERT2<br>MistralDNA|0.966<br>0.965<br>0.891<br>0.947<br>0.745<br>**0.971**<br>0.876<br>0.863|**0.725**<br>0.650<br>0.645<br>0.620<br>0.565<br>0.570<br>0.590<br>0.625|0.457<br>0.465<br>**0.587**<br>0.383<br>0.420<br>0.281<br>0.371<br>0.329|0.440<br>0.555<br>0.400<br>0.523<br>0.384<br>0.515<br>**0.472**<br>0.505<br>0.422<br>**0.566**<br>0.297<br>0.514<br>0.419<br>0.493<br>0.363<br>0.498|**2.0**<br>3.0<br>3.8<br>4.2<br>4.8<br>5.8<br>6.0<br>6.4|



cation tasks like gene finding. Gene finding requires multi-class annotation of each base over sequences up to 14 kbp, making it a fine-grained task that depends on both local context and long-range dependencies. Our patching strategy, combined with cross-attention, enables precise nucleotide representations while flexibly aggregating context. 

We follow the original BEND evaluation protocol, by training a probe on top of frozen embeddings. For competing models, we report the values given in the original benchmark, which have been performed on one seed. As shown in Table 2, PatchDNA achieves consistently strong performance, outperforming other models in 3 out of 4 tasks. On the gene finding task, it outperforms larger models such as GENA-LM-Large and DNABERT2 ranking second only to NT-MS-500M; a model with 25 fold greater capacity (500M vs 19.2M parameters), and pre-trained on a substantially larger, multi-species dataset. 

Table 2: Performance across BEND short and long range tasks. Gene finding is reported with MCC, while other tasks are reported with AUROC. 

|**Model**|**Gene fnding **|**Chromatin accessibility **|**Histone modifcation CpG Methylation**|**Histone modifcation CpG Methylation**|
|---|---|---|---|---|
||MCC|AUROC|AUROC|AUROC|
|PatchDNA|0.58|**0.84**|**0.79**|**0.92**|
|PatchDNA-Entropy|0.37|0.83|0.78|0.90|
|NT-MS-500M|**0.64**|0.80|0.76|0.91|
|GENA-LM-Large|0.52|0.76|0.78|0.91|
|Caduceus-ph|0.44|0.80|**0.79**|0.90|
|HyenaDNA|0.35|**0.84**|0.76|0.91|
|DNABERT-2|0.43|0.81|0.78|0.90|



## 4.4 CAGE PREDICTION BENCHMARK 

To evaluate performance on long DNA sequences, we benchmark PatchDNA on CAGE prediction (Trop et al., 2025). CAGE (Cap Analysis of Gene Expression) quantifies gene expression and identifies transcription start sites. The prediction task involves regressing expression values across bins in a 114,688 bp input sequence, leveraging distal regulatory elements that may lie kilobases away from the target gene. 

We follow the setup from Trop et al. (2025), using 50 CAGE tracks and the full 114 kbp context window. We only compare to other DNA language models that can handle such long sequences in one forward pass. For fair comparison, we use the PatchDNA-7M model to match the parameter budget of HyenaDNA and Caduceus. All models are fine-tuned for one epoch using an MLP head and evaluated using Pearson correlation at the gene, cell, and full-track levels, following the metrics introduced in Enformer (Avsec et al., 2021). We give detailed explanations of these metrics in Supplementary A.3.3. 

As shown in Table 3, PatchDNA-7M outperforms all baselines across evaluation metrics, achieving the highest gene- and cell-level Pearson correlations. To further boost performance, we introduce a 

7 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.28.691095; this version posted November 29, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

variant that adjusts the patching strategy during fine-tuning by leveraging cCRE annotations (Moore et al., 2020) to focus attention on known regulatory regions. This modification, which is applied only at fine-tuning time, and can only be done with PatchDNA, leads to additional gains. This demonstrates that our framework can flexibly incorporate biological priors without requiring model retraining or changes to the underlying architecture. PatchDNA also offers practical efficiency advantages, finetuning up to 4 _×_ faster than HyenaDNA (see Table 16, Section A.3.3), highlighting the benefit of moving beyond single-nucleotide tokenization. 

Table 3: Performance on the CAGE prediction task. We report mean Pearson correlation across genes, cells, and full sequence bins. Error bars denote one standard deviation across five seeds. 

|**Model**|**Gene Pearson**<br>**Cell Pearson**|**Full Pearson**|
|---|---|---|
|PatchDNA-7M<br>PatchDNA-7M + cCRE-aware re-patching<br>HyenaDNA<br>Caduceus-ph<br>Caduceus-ps|0.369<br>_±_0.001<br>0.771<br>_±_0.002<br>**0.373**_±_0.001<br>**0.792**_±_0.002<br>0.362_±_0.001<br>0.745_±_0.002<br>0.362_±_0.001<br>0.750_±_0.002<br>0.365_±_0.001<br>0.766_±_0.001|**0.471**_±_0.002<br>0.408_±_0.004<br>0.290_±_0.004<br>0.309_±_0.003<br>0.420<br>_±_0.006|



## 4.5 CELL TYPE SPECIFIC RE-PATCHING 

Because the DNA sequence is invariant across cell types, sequence-only models often struggle with context-specific tasks such as predicting cell-type-specific expression (Patel et al., 2024). We show that our model can be adapted to such tasks with minimal modification and without changing the architecture or retraining from scratch. Using the setup in Section 4.4, we evaluate performance on CAGE prediction across three cell types: K562, hepatocytes, and neurons. For each task, we predict expression for a single CAGE track corresponding to the target cell type. 

Cell-type-specific epigenetic inputs like DNase-seq data can help provide cellular context by highlighting regulatory regions of the genome that are accessible and potentially active in transcription (Carter & Zhao, 2021). While previous methods like EPInformer (Lin et al., 2024) and Seq2Exp (Su et al., 2025) rely on custom architectures that fuse sequence with epigenetic inputs, we instead only re-patch the DNA using DNase-seq signal from the target cell type. This only alters the patches, preserving the underlying model architecture while focusing computation on regulatory regions inferred from chromatin accessibility. 

As shown in Table 4, PatchDNA outperforms all competing baselines on cell type-specific CAGE prediction. Given that Caduceus-ps outperforms Caduceus-ph in Section 4.4, we only compare to Caduceus-ps in this task. Incorporating DNase-aware patching further improves performance across all three cell types, demonstrating that context-specific patching is highly informative for modeling regulatory activity. Table 5 shows that these gains are maximized when the DNase-seq signal used for patching matches the target tissue. In contrast, mismatched signals lead to consistently lower performance, highlighting the importance of aligning the patching strategy with the underlying cellular context. Notably, these improvements are achieved without altering the model architecture or retraining from scratch. 

Table 4: Performance on cell type-specific CAGE prediction, reported as Pearson correlation across cells. Error bars denote one standard deviation across five seeds. 

|**Model**|**K562**|**Hepatocyte**|**Neuron**|
|---|---|---|---|
|PatchDNA-7M<br>PatchDNA-7M + DNase-aware re-patching<br>HyenaDNA<br>Caduceus-ps|0.754<br>_±_0.003<br>**0.828**_±_0.001<br>0.703_±_0.012<br>0.732_±_0.006|0.717<br>_±_0.002<br>**0.727**_±_0.001<br>0.667_±_0.006<br>0.705_±_0.001|0.799<br>_±_0.001<br>**0.831**_±_0.001<br>0.763_±_0.003<br>0.798_±_0.002|



8 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.28.691095; this version posted November 29, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

Table 5: Performance on DNase-aware cell type-specific CAGE prediction, reported as Pearson correlation across cells. Maximum performance is achieved when patching is guided by DNaseseq signal from the corresponding tissue (the diagonal), and applied during fine-tuning. Error bars denote one standard deviation across five seeds. 

|**Model**|**K562**|**Hepatocyte**|**Neuron**|
|---|---|---|---|
|PatchDNA-7M DNase-aware (K562)|**0.828**_±_0.001|0_._713_±_0_._001|0_._807_±_0_._002|
|PatchDNA-7M DNase-aware (Hepatocyte)|0_._775_±_0_._002|**0.727**_±_0_._001|0_._822_±_0_._001|
|PatchDNA-7M DNase-aware (Neuron)|0_._770_±_0_._001|0_._707_±_0_._001|**0.831**_±_0_._001|



## 5 DISCUSSION 

We introduce PatchDNA, a novel DNA language modeling framework that replaces fixed tokenization with a dynamic patching mechanism, which improves efficiency, enables models to focus adaptively on functionally relevant genomic regions, and provides flexibility through re-patching. By introducing conservation-driven and context-aware patching strategies, PatchDNA allocates model capacity to the most informative regions of the genome, without relying on fixed vocabularies. Beyond pretraining, PatchDNA introduces _re-patching_ : the ability to redefine patch boundaries post hoc. This property allows our model to use tissue-specific or task-specific signals to adapt to downstream tasks, such as cell-type–specific expression prediction, without retraining from scratch. Furthermore, our framework supports re-patching with alternative strategies when biological signals are unavailable, demonstrating that it is not dependent on such inputs but can flexibly exploit them whenever they are present and informative. 

Through extensive benchmarking, we demonstrate that PatchDNA consistently outperforms or matches state-of-the-art models across regulatory element prediction, splicing, and gene expression tasks, while training significantly faster. Complementary ablations further highlight the effectiveness of our approach: conservation-guided patching outperforms entropy-based and fixed-size baselines, as well as using PhyloP conservation scores directly (see Section A.4). Notably, while raw conservation scores are only weakly correlated with task labels in most benchmarks, conservation-based patching still yields substantial gains, demonstrating that PatchDNA extracts richer, functionally grounded representations than conservation scores alone. 

## 5.1 LIMITATIONS AND FUTURE WORK 

While PatchDNA offers a versatile framework for DNA modeling, several limitations remain. First, the architecture we used is autoregressive and decoder-only, which limits its ability to fully capture the bidirectional context that is often critical in genomics (Schiff et al., 2024). Extending the framework to support bidirectional encoding could further improve performance on context-rich tasks (Schiff et al., 2024; Schmidinger et al., 2025). Second, we currently pretrain only on the human reference genome. Incorporating multi-species data (see Section A.5) or genetic variation from population-scale datasets could expand the model’s applicability and improve generalization to unseen genomic contexts (Brixi et al., 2025; Dalla-Torre et al., 2025). Another open direction is the incorporation of reverse-complement (RC) equivariance, which is a desirable inductive bias in DNA modeling (Mallet & Vert, 2021). 

While we demonstrate re-patching on selected tasks, future work should evaluate the generality of this mechanism across a broader range of biological applications, including regulatory activity prediction and variant effect interpretation (Avsec et al., 2021; Linder et al., 2025). PatchDNA provides a modular foundation to explore these extensions with minimal architectural changes. Furthermore, assessing the scaling-law behavior of these models and comparing their performance to existing approaches will be an important avenue for future work (Nguyen et al., 2024). 

We hope that our general framework will serve as a foundation for future work, inspiring the development of new patching strategies and advancing the broader field of DNA language models through task- and biology-aware modeling in contrast to the current emphasis on scaling laws Brixi et al. (2025). 

9 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.28.691095; this version posted November 29, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

## 6 REPRODUCIBILITY STATEMENT 

We provide detailed hyperparameters and setup for pretraining the PatchDNA models in Section A.2. For downstream tasks, we provide the methodology we use in A.3, where we default to established practices in the literature where available. All datasets that we use are publicly available and links are given in each section where we use external datasets (Section A.2, Section A.3). All baselines that we use from literature can be downloaded from publicly available sources, with links given in Section A.1. 

## REFERENCES 

- ˇZiga Avsec, Vikram Agarwal, Daniel Visentin, Joseph R. Ledsam, Agnieszka Grabska-Barwinska, Kyle R. Taylor, Yannis Assael, John Jumper, Pushmeet Kohli, and David R. Kelley. Effective gene expression prediction from sequence by integrating long-range interactions. _Nature Methods_ , 18: 1196–1203, 2021. doi: 10.1038/s41592-021-01252-x. 

- Gonzalo Benegas, Chengzhong Ye, Carlos Albors, Jianan Canal Li, and Yun S Song. Genomic language models: opportunities and challenges. _Trends in Genetics_ , 2025. 

- Garyk Brixi, Matthew G Durrant, Jerome Ku, Michael Poli, Greg Brockman, Daniel Chang, Gabriel A Gonzalez, Samuel H King, David B Li, Aditi T Merchant, et al. Genome modeling and design across all domains of life with evo 2. _BioRxiv_ , pp. 2025–02, 2025. 

- Benjamin Carter and Keji Zhao. The epigenetic basis of cellular heterogeneity. _Nature Reviews Genetics_ , 22(4):235–250, 2021. 

- Hugo Dalla-Torre, Liam Gonzalez, Javier Mendoza-Revilla, Nicolas Lopez Carranza, Adam Henryk Grzywaczewski, Francesco Oteri, Christian Dallago, Evan Trop, Bernardo P de Almeida, Hassan Sirelkhatim, et al. Nucleotide transformer: building and evaluating robust foundation models for human genomics. _Nature Methods_ , 22(2):287–297, 2025. 

- Edo Dotan, Gal Jaschek, Tal Pupko, and Yonatan Belinkov. Effect of tokenization on transformers for biological sequences. _Bioinformatics_ , 40(4):btae196, 2024. 

- Robert C Edgar and Serafim Batzoglou. Multiple sequence alignment. _Current opinion in structural biology_ , 16(3):368–373, 2006. 

- Veniamin Fishman, Yuri Kuratov, Aleksei Shmelev, Maxim Petrov, Dmitry Penzar, Denis Shepelin, Nikolay Chekanov, Olga Kardymon, and Mikhail Burtsev. Gena-lm: a family of open-source foundational dna language models for long sequences. _Nucleic Acids Research_ , 53(2):gkae1310, 2025. 

- Andrew Jaegle, Felix Gimeno, Andy Brock, Oriol Vinyals, Andrew Zisserman, and Jo˜ao Carreira. Perceiver: General perception with iterative attention. In _Proceedings of the International Conference on Machine Learning (ICML)_ , volume 139 of _Proceedings of Machine Learning Research_ , pp. 4651–4664. PMLR, 2021. 

- David R. Kelley. Cross-species regulatory sequence activity prediction. _PLoS Computational Biology_ , 16(7):e1008050, 2020. doi: 10.1371/journal.pcbi.1008050. 

- Sandy L Klemm, Zohar Shipony, and William J Greenleaf. Chromatin accessibility and the regulatory epigenome. _Nature Reviews Genetics_ , 20(4):207–220, 2019. 

- Siyuan Li, Zedong Wang, Zicheng Liu, Di Wu, Cheng Tan, Jiangbin Zheng, Yufei Huang, and Stan Z Li. Vqdna: Unleashing the power of vector quantization for multi-species genomic sequence modeling. _arXiv preprint arXiv:2405.10812_ , 2024. 

- Jiecong Lin, Ruibang Luo, and Luca Pinello. Epiformer: A scalable deep learning framework for gene expression prediction by integrating promoter-enhancer sequences with multimodal epigenomic data. _bioRxiv_ , pp. 2024–08, 2024. 

10 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.28.691095; this version posted November 29, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

- Johannes Linder, Divyanshi Srivastava, Han Yuan, Vikram Agarwal, and David R Kelley. Predicting rna-seq coverage from dna sequence as a unifying model of gene regulation. _Nature Genetics_ , pp. 1–13, 2025. 

- LeAnn M. Lindsey, Nicole L. Pershing, Anisa Habib, W. Zac Stephens, Anne J. Blaschke, and Hari Sundar. A comparison of tokenization impact in attention based and state space genomic language models. _bioRxiv_ , 2024. doi: 10.1101/2024.09.09.612081. URL https://doi. org/10.1101/2024.09.09.612081. Preprint. 

- Vincent Mallet and Jean-Philippe Vert. Reverse-complement equivariant networks for dna sequences. _Advances in neural information processing systems_ , 34:13511–13523, 2021. 

- Frederikke Isa Marin, Felix Teufel, Marc Horlacher, Dennis Madsen, Dennis Pultz, Ole Winther, and Wouter Boomsma. BEND: Benchmarking DNA language models on biologically meaningful tasks. _The Twelfth International Conference on Learning Representations_ , 2024. URL https: //openreview.net/forum?id=uKB4cFNQFg. 

- Sabrina J Mielke, Zaid Alyafeai, Elizabeth Salesky, Colin Raffel, Manan Dey, Matthias Gall´e, Arun Raja, Chenglei Si, Wilson Y Lee, Benoˆıt Sagot, et al. Between words and characters: A brief history of open-vocabulary modeling and tokenization in nlp. _arXiv preprint arXiv:2112.10508_ , 2021. 

- Jill E Moore, Michael J Purcaro, Henry E Pratt, Charles B Epstein, Noam Shoresh, Jessika Adrian, Trupti Kawli, Carrie A Davis, Alexander Dobin, et al. Expanded encyclopaedias of dna elements in the human and mouse genomes. _Nature_ , 583(7818):699–710, 2020. 

- Rapha¨el Mourad. Mistral-dna: Mistral model for genomics. https://medium.com/ @morphos77/mistral-dna-mistral-model-for-genomics-e800e8349ed4, 2024. 

- Eric Nguyen, Michael Poli, Marjan Faizi, Armin Thomas, Michael Wornow, Callum Birch-Sykes, Stefano Massaroli, Aman Patel, Clayton Rabideau, Yoshua Bengio, Stefano Ermon, Christopher R´e, and Stephen Baccus. Hyenadna: Long-range genomic sequence modeling at single nucleotide resolution. _Advances in Neural Information Processing Systems_ , 36, 2023. 

- Eric Nguyen, Michael Poli, Matthew G Durrant, Brian Kang, Dhruva Katrekar, David B Li, Liam J Bartie, Armin W Thomas, Samuel H King, Garyk Brixi, et al. Sequence modeling and design from molecular to genome scale with evo. _Science_ , 386(6723):eado9336, 2024. 

- Artidoro Pagnoni, Ram Pasunuru, Pedro Rodriguez, John Nguyen, Benjamin Muller, Margaret Li, Chunting Zhou, Lili Yu, Jason Weston, Luke Zettlemoyer, et al. Byte latent transformer: Patches scale better than tokens. _arXiv preprint arXiv:2412.09871_ , 2024. 

- Aman Patel, Arpita Singhal, Austin Wang, Anusri Pampari, Maya Kasowski, and Anshul Kundaje. Dart-eval: A comprehensive dna language model evaluation benchmark on regulatory dna. _arXiv preprint arXiv:2412.05430_ , 2024. 

- Katherine S Pollard, Melissa J Hubisz, Kate R Rosenbloom, and Adam Siepel. Detection of nonneutral substitution rates on mammalian phylogenies. _Genome research_ , 20(1):110–121, 2010. 

- Lifeng Qiao, Peng Ye, Yuchen Ren, Weiqiang Bai, Chaoqi Liang, Xinzhu Ma, Nanqing Dong, and Wanli Ouyang. Model decides how to tokenize: Adaptive dna sequence tokenization with mxdna. _Advances in Neural Information Processing Systems_ , 37:66080–66107, 2024. 

- Amartya Sanyal, Bryan R Lajoie, Gaurav Jain, and Job Dekker. The long-range interaction landscape of gene promoters. _Nature_ , 489(7414):109–113, 2012. 

- Yair Schiff, Chia Hsiang Kao, Aaron Gokaslan, Tri Dao, Albert Gu, and Volodymyr Kuleshov. Caduceus: Bi-directional equivariant long-range dna sequence modeling. In _Proceedings of the 41st International Conference on Machine Learning (ICML)_ , 2024. 

11 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.28.691095; this version posted November 29, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

- Niklas Schmidinger, Lisa Schneckenreiter, Philipp Seidl, Johannes Schimunek, Pieter-Jan Hoedt, Johannes Brandstetter, Andreas Mayr, Sohvi Luukkonen, Sepp Hochreiter, and G¨unter Klambauer. Bio-xlstm: Generative modeling, representation and in-context learning of biological and chemical sequences. In _Proceedings of the International Conference on Learning Representations (ICLR)_ , 2025. 

- Rico Sennrich, Barry Haddow, and Alexandra Birch. Neural machine translation of rare words with subword units. In _Proceedings of the 54th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)_ , pp. 1715–1725, Berlin, Germany, 2016. Association for Computational Linguistics. doi: 10.18653/v1/P16-1162. URL https://aclanthology. org/P16-1162. 

- Adam Siepel, Gill Bejerano, Jakob S Pedersen, Angie S Hinrichs, Minmei Hou, Kate Rosenbloom, Hiram Clawson, John Spieth, LaDeana W Hillier, Stephen Richards, et al. Evolutionarily conserved elements in vertebrate, insect, worm, and yeast genomes. _Genome research_ , 15(8):1034– 1050, 2005. 

Jianlin Su, Yu Lu, Shengfeng Pan, Ahmed Murtadha, Bo Wen, and Yunfeng Liu. “roformer: Enhanced transformer with rotary position embedding”, 2021. 

- Xingyu Su, Haiyang Yu, Degui Zhi, and Shuiwang Ji. Learning to discover regulatory elements for gene expression prediction. In _Proceedings of the International Conference on Learning Representations (ICLR)_ , 2025. 

- Evan Trop, Yair Schiff, Edgar Mariano Marroquin, Chia Hsiang Kao, Aaron Gokaslan, McKinley Polen, Mingyi Shao, Aymen Kallala, Bernardo P de Almeida, Thomas PIERROT, Yang I Li, and Volodymyr Kuleshov. The genomics long-range benchmark: Advancing DNA language models. 2025. URL https://openreview.net/forum?id=8O9HLDrmtq. 

- Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N Gomez, Łukasz Kaiser, and Illia Polosukhin. Attention is all you need. In _Advances in neural information processing systems_ , volume 30, 2017. 

- Zhihan Zhou, Yanrong Ji, Weijian Li, Pratik Dutta, Ramana Davuluri, and Han Liu. Dnabert2: Efficient foundation model and benchmark for multi-species genome. _arXiv preprint arXiv:2306.15006_ , 2023. 

12 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.28.691095; this version posted November 29, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

## A APPENDIX 

## A.1 DETAILS OF PRETRAINED BASELINE MODELS 

Table 6: Overview of pretrained DNA language models used in this study. We list HuggingFace IDs, number of parameters, and species coverage. 

|**Model**|**HuggingFace ID**|||||**Parameters**|**Species**|
|---|---|---|---|---|---|---|---|
|HyenaDNA|LongSafari/hyenadna-large-1m-seqlen-hf|||||6.6M|Human|
|Caduceus-ps|kuleshov-group/caduceus-ps<br>seqlen-131k|~~d~~|model-256|n|~~l~~ayer-16|7.7M|Human|
|Caduceus-ph|kuleshov-group/caduceus-ph<br>~~s~~eqlen-131k|~~d~~|~~m~~odel-256|~~n~~|~~l~~ayer-16|7.7M|Human|
|DNABERT2|zhihan1996/DNABERT-2-117M|||||117M|Multispecies|
|GENA-LM-Base|AIRI-Institute/gena-lm-bert-base-t2t|||||110M|Human|
|GENA-LM-Large|AIRI-Institute/gena-lm-bert-large-t2t|||||336M|Multi-species|
|MistralDNA|RaphaelMourad/Mistral-DNA-v1-1.6B-hg38|||||1.6B|Human|
|NT-MS-500M|InstaDeepAI/nucleotide-transformer-v2-500m-multi-species|||||500M|Multi-species|
|NT-MS-100M|InstaDeepAI/nucleotide-transformer-v2-100m-multi-species|||||100M|Multi-species|
|MxDNA|github.com/qiaoqiaoLF/MxDNA/tree/full-model|||||100M|Human|



## A.2 PRETRAINING DETAILS 

## ARCHITECTURE HYPERPARAMETERS 

Table 7: Architecture hyperparameters for PatchDNA and PatchDNA-7M. The patching threshold is the 95% quantile of all PhyloP scores 

|**Hyperparameter**|**PatchDNA**|**PatchDNA-7M**|
|---|---|---|
|Num Local Encoder Layers|4|2|
|Num Local Decoder Layers|4|2|
|Num Global Transformer Layers|8|3|
|Embedding Dimension|256|256|
|Context Length|16,000|131,072|
|Max Patch Length|128|1,024|
|Number of Global Transformer Heads|8|4|
|Number of Local Encoder Heads|8|4|
|Number of Local Decoder Heads|8|4|
|PhyloP Patching Threshold|1.5|1.5|
|Num parameters|19.2M|7.7M|



## TRAINING HYPERPARAMETERS 

We use the same optimizer, learning rate, weight decay, and gradient clipping as Pagnoni et al. (2024). 

Table 8: Training hyperparameters for PatchDNA and PatchDNA-7M. 

|**Hyperparameter**|**PatchDNA**|**PatchDNA-7M**|
|---|---|---|
|Learning Rate|0.0004|0.0004|
|Training Steps|100,000|100,000|
|Weight Decay|0.1|0.1|
|Optimizer|AdamW|AdamW|
|Batch Size|64|8|
|Gradient Clipping|1.0|1.0|
|Training Time (4_×_A100 80GB)|_∼_18 hours|_∼_10 hours|



13 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.28.691095; this version posted November 29, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

## PATCHING ABLATION CONFIGURATIONS 

- **PatchDNA Entropy:** Uses identical hyperparameters to PatchDNA, except it employs a small entropy model for patching with a threshold of 1.37 (which is 95% quantile of all scores from the entropy model across the genome). Hyperparameter details for the entropy model are in Table 9. 

- **PatchDNA Fixed Patch Size 20:** Shares the same hyperparameters as PatchDNA, but uses a fixed patch size of 20. i.e., every 20 nucleotides are in one patch. We use this because a patching threshold of the 95% quantile of all scores gives an average patch size of approximately 20. 

Table 9: Hyperparameters for the entropy model used in PatchDNA Entropy. 

|**Hyperparameter**|**Value**|
|---|---|
|Number of Layers|8|
|Embedding Dimension|256|
|Context Length|8,192|
|Sliding window|512|
|Number of Heads|8|
|Batch size|256|
|Learning Rate|0.0004|
|Training Steps|100,000|
|Weight Decay|0.1|
|Optimizer|AdamW|
|Gradient Clipping|1.0|
|Num parameters|6.8M|



## DATA 

We use the same train and validation splits as HyenaDNA (Nguyen et al., 2023) and Caduceus (Schiff et al., 2024), which originate from Kelley (2020), available at https://console.cloud.google.com/storage/browser/basenji ~~b~~ arnyard/data 

We use the PhyloP scores (Siepel et al., 2005; Pollard et al., 2010) downloaded from https://hgdownload.cse.ucsc.edu/goldenpath/hg38/phyloP100way/ 

## CODE 

We use publicly available code from Pagnoni et al. (2024) to define the model architecture. All code, including model checkpoints, will be released upon publication. 

## A.3 BENCHMARK TASKS DETAILS 

A.3.1 NUCLEOTIDE TRANSFORMER BENCHMARK 

We evaluated model performance on the Nucleotide Transformer (NT) benchmark, a diverse collection of 18 classification tasks designed to assess the biological utility of pretrained DNA language models. The benchmark was accessed via the HuggingFace Hub[1] , and includes pre-defined train and test splits for each task. For each task, we further partitioned the provided training set into 90% training and 10% validation splits. All experiments were repeated across five random seeds, with each seed generating a new train/validation split to evaluate consistency and robustness. 

To ensure fair and consistent evaluation across models, we adopted a linear probing protocol. Specifically, each pretrained model was frozen and used to encode input DNA sequences into latent embeddings, over which a linear classifier was trained. The input representation dimensionality varied 

> 1 https://huggingface.co/datasets/InstaDeepAI/nucleotide ~~t~~ ransformer ~~d~~ ownstream ~~t~~ asks ~~r~~ evised 

14 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.28.691095; this version posted November 29, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

across models: PatchDNA, Caduceus-ph and HyenaDNA produced 256-dimensional embeddings, while GENA-LM-Base and NT-MS-500M yielded 768 and 1024-dimensional embeddings, respectively. 

All models were evaluated under identical training conditions: a batch size of 64, a total of 50 training epochs, and optimization using AdamW with a learning rate of 5 _e −_ 4 and weight decay of 0 _._ 01. For each model and seed, we report performance on the official test set using Matthews Correlation Coefficient (MCC), averaged across all runs. Full per-task results with standard deviations are presented in Supplementary Table 10. 

Table 10: Detailed performance across all 18 tasks in the Nucleotide Transformer Benchmark. 

||Dataset<br>Model|Dataset<br>Model|promoter<br>~~a~~ll<br>promoter<br>~~n~~o<br>~~t~~ata<br>promoter<br>~~t~~ata|promoter<br>~~a~~ll<br>promoter<br>~~n~~o<br>~~t~~ata<br>promoter<br>~~t~~ata|promoter<br>~~a~~ll<br>promoter<br>~~n~~o<br>~~t~~ata<br>promoter<br>~~t~~ata|promoter<br>~~a~~ll<br>promoter<br>~~n~~o<br>~~t~~ata<br>promoter<br>~~t~~ata|promoter<br>~~a~~ll<br>promoter<br>~~n~~o<br>~~t~~ata<br>promoter<br>~~t~~ata|promoter<br>~~a~~ll<br>promoter<br>~~n~~o<br>~~t~~ata<br>promoter<br>~~t~~ata|promoter<br>~~a~~ll<br>promoter<br>~~n~~o<br>~~t~~ata<br>promoter<br>~~t~~ata||en|hancers<br>|enh|ancers<br>~~t~~ypes<br>splice<br>~~s~~ites<br>acceptors|ancers<br>~~t~~ypes<br>splice<br>~~s~~ites<br>acceptors|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
||PatchDNA<br>PatchDNA Entropy<br>Caduceus-ph<br>HyenaDNA<br>GENA-LM-Base<br>NT-MS-500M<br>MxDNA||**0.779 ± 0.007**<br>0.719 ± 0.007<br>0.679 ± 0.001<br>0.712 ± 0.002<br>0.7 ± 0.008<br>0.718 ± 0.003<br>0.729 ± 0.006|||**0.786 ± 0.003**<br> <br>0.743 ± 0.003<br>0.727 ± 0.002<br>0.729 ± 0.001<br>0.741 ± 0.013<br>0.741 ± 0.004<br> <br>0.757 ± 0.007<br>||**0.8**<br>0.7<br>0<br>0.7<br>0.7<br>0.6<br>0.7|**53 ± 0.009**<br>49 ± 0.04<br>.67 ± 0.0<br>1 ± 0.009<br>07 ± 0.02<br>85 ± 0.032<br>59 ± 0.011|0<br>0<br>0<br>0<br>**0**<br>0|.47<br>.4<br>.42<br>.41<br>**.4**<br>.48|5 ± 0.004<br>54 ± 0.01<br>9 ± 0.002<br>4 ± 0.005<br>**88 ± 0.01**<br>5 ± 0.003<br>8 ± 0.004|0.<br>0.<br>0.<br>0.<br>**0.**<br>0.|441 ± 0.005<br>421 ± 0.008<br>39 ± 0.002<br>38 ± 0.004<br>**452 ± 0.008**<br>445 ± 0.003<br>428 ± 0.004|**0.669 ± 0.006**<br>0.497 ± 0.005<br>0.448 ± 0.002<br>0.391 ± 0.009<br>0.54 ± 0.007<br>0.468 ± 0.005<br>0.57 ± 0.004|
|||||||||||0|.45||0.|||
|||||||||||||||||
||||||||||||||||H3K36me3<br>0.542 ± 0.004<br>0.498 ± 0.006<br>0.354 ± 0.003<br>0.498 ± 0.001<br>**0.553 ± 0.006**<br>0.496 ± 0.006<br>0.474 ± 0.006<br>4K20me1<br>576 ± 0.008<br>554 ± 0.005<br>513 ± 0.004<br>554 ± 0.004<br>**604 ± 0.01**<br>561 ± 0.001<br>559 ± 0.003|
|||Dataset<br>Model|splice<br>~~s~~ites<br>all|||splice<br>~~s~~ites<br>~~d~~onors|||H2AFZ|||H3K27ac||H3K27me3||
|||PatchDNA<br>PatchDNA Entropy<br>Caduceus-ph<br>HyenaDNA<br>GENA-LM-Base<br>NT-MS-500M<br>MxDNA||**0**<br>0<br>0<br>0<br>0<br>0<br>0|**.454 ± 0.018**<br>.311 ± 0.011<br>.267 ± 0.002<br>.258 ± 0.008<br>.312 ± 0.005<br>.336 ± 0.005<br>.34 ± 0.006||**0.692 ± 0.014**<br>0.512 ± 0.007<br>0.455 ± 0.003<br>0.387 ± 0.005<br>0.578 ± 0.007<br>0.509 ± 0.004<br>0.585 ± 0.006||0.396 ± 0.005<br>0.401 ± 0.007<br>0.337 ± 0.002<br>**0.444 ± 0.004**<br>0.403 ± 0.012|<br> <br> <br> <br> <br> <br>||0.41 ± 0.022<br>0.352 ± 0.008<br>0.28 ± 0.003<br>0.375 ± 0.003<br>**0.449 ± 0.01**<br>0.398 ± 0.004<br>0.363 ± 0.004||0.557 ± 0.004<br>0.529 ± 0.004<br>0.476 ± 0.003<br>0.507 ± 0.002<br>**0.565 ± 0.013**<br>0.536 ± 0.004<br>0.532 ± 0.003||
||||||||||0.392 ± 0.005<br>0.366 ± 0.004|||||||
|||||||||||||||||
|||||||||||||||||
|||Dataset<br>Model|||H3K4me1||H3K4me2||H3K4me3|||H3K9ac||H3K9me3<br>H||
|||PatchDNA<br>PatchDNA Entropy<br>Caduceus-ph<br>HyenaDNA<br>GENA-LM-Base<br>NT-MS-500M<br>MxDNA|||0.406 ± 0.009||0.459 ± 0.004<br>0.457 ± 0.013<br>0.403 ± 0.005<br>**0.493 ± 0.006**<br>0.486 ± 0.006<br>0.47 ± 0.005<br>0.458 ± 0.003|0.<br>0.<br>0.<br>**0.**<br>0.|614 ± 0.006<br>583 ± 0.006<br>489 ± 0.002<br>**627 ± 0.005**<br>624 ± 0.011<br>622 ± 0.007<br>.568 ± 0.0|<br> <br> <br> <br>|0.<br>0.4<br>0.3<br>0.4<br>0.|47 ± 0.011<br>58 ± 0.023<br>79 ± 0.005<br>85 ± 0.004<br>5 ± 0.005<br>**14 ± 0.005**<br>63 ± 0.013|0.|393 ± 0.012<br>0.<br>346 ± 0.009<br>0.<br>214 ± 0.007<br>0.<br>291 ± 0.013<br>0.<br>**.4 ± 0.013**<br>**0.**<br>304 ± 0.016<br>0.<br>36 ± 0.016<br>0.||
||||||0.381 ± 0.009<br>0.333 ± 0.001<br>0.387 ± 0.004<br>**0.42 ± 0.01**<br>0.391 ± 0.009<br>0.387 ± 0.004||||||||0.<br>0.<br>0.<br>**0**<br>0.<br>0.|||
|||||||||0.<br>0|||**0.5**<br>0.4|||||



FINETUNING RESULTS 

Using the same finetuning protocol and hyperparameters as Qiao et al. (2024), we fully finetune all models across 3 seeds for a maximum of 20 epochs. The results in Table 11 show that PatchDNA performs strongly across the benchmark, outperforming all other models in 11 out of 18 tasks. 

15 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.28.691095; this version posted November 29, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

Table 11: Comparison of finetuning results on NT benchmark. 

|Dataset<br>promoter<br>~~a~~ll<br>promoter<br>~~n~~o<br>~~t~~ata<br>promoter<br>~~t~~ata<br>enhancers<br>enhancers<br>~~t~~ypes<br>splice<br>~~s~~ites<br>acceptors<br>Model|Dataset<br>promoter<br>~~a~~ll<br>promoter<br>~~n~~o<br>~~t~~ata<br>promoter<br>~~t~~ata<br>enhancers<br>enhancers<br>~~t~~ypes<br>splice<br>~~s~~ites<br>acceptors<br>Model|
|---|---|
|PatchDNA<br>**0.791 ± 0.009**<br>**0.788 ± 0.005**<br>**0.84 ± 0.019**<br>**0.528 ± 0.009**<br>**0.496 ± 0.008**<br>0.754 ± 0.04<br>PatchDNA Entropy<br>0.725 ± 0.008<br>0.73 ± 0.007<br>0.785 ± 0.016<br>0.523 ± 0.001<br>0.488 ± 0.008<br>0.868 ± 0.015<br>Caduceus-ps<br>0.742 ± 0.01<br>0.764 ± 0.013<br>0.761 ± 0.028<br>0.51 ± 0.017<br>0.471 ± 0.006<br>0.765 ± 0.006<br>HyenaDNA<br>0.693 ± 0.007<br>0.724 ± 0.004<br>0.831 ± 0.057<br>0.479 ± 0.005<br>0.45 ± 0.003<br>0.82 ± 0.015<br>GENA-LM-Base<br>0.738 ± 0.007<br>0.736 ± 0.025<br>0.689 ± 0.038<br>0.483 ± 0.023<br>0.467 ± 0.012<br>0.76 ± 0.005<br>NT-MS-100M<br>0.737 ± 0.019<br>0.756 ± 0.003<br>0.818 ± 0.052<br>0.513 ± 0.001<br>0.478 ± 0.002<br>**0.952 ± 0.002**<br>MxDNA<br>0.734 ± 0.013<br>0.755 ± 0.01<br>0.831 ± 0.038<br>0.519 ± 0.014<br>0.48 ± 0.01<br>0.812 ± 0.032<br>PhyloP<br>0.405 ± 0.002<br>0.393 ± 0.006<br>0.469 ± 0.006<br>0.181 ± 0.007<br>0.167 ± 0.002<br>0.543 ± 0.001||
||Dataset<br>splice<br>~~s~~ites<br>~~a~~ll<br>splice<br>sites<br>~~d~~onors<br>H2AFZ<br>H3K27ac<br>H3K27me3<br>H3K36me3<br>Model<br>PatchDNA<br>0.76 ± 0.019<br>0.706 ± 0.026<br>**0.523 ± 0.01**<br>0.486 ± 0.015<br>**0.607 ± 0.008**<br>**0.621 ± 0.007**<br>PatchDNA Entropy<br>0.884 ± 0.013<br>0.654 ± 0.016<br>0.521 ± 0.009<br>0.484 ± 0.035<br>0.595 ± 0.004<br>0.584 ± 0.02<br>Caduceus-ps<br>0.796 ± 0.021<br>0.771 ± 0.013<br>0.507 ± 0.007<br>0.475 ± 0.021<br>0.591 ± 0.009<br>0.607 ± 0.008<br>HyenaDNA<br>0.849 ± 0.006<br>0.84 ± 0.029<br>0.481 ± 0.005<br>0.44 ± 0.003<br>0.554 ± 0.014<br>0.549 ± 0.002<br>GENA-LM-Base<br>0.764 ± 0.013<br>0.781 ± 0.004<br>0.466 ± 0.035<br>0.495 ± 0.01<br>0.588 ± 0.004<br>0.602 ± 0.021<br>NT-MS-100M<br>**0.966 ± 0.0**<br>**0.962 ± 0.003**<br>0.501 ± 0.009<br>**0.496 ± 0.009**<br>0.599 ± 0.009<br>0.617 ± 0.004<br>MxDNA<br>0.86 ± 0.007<br>0.931 ± 0.021<br>0.512 ± 0.003<br>0.489 ± 0.031<br>0.599 ± 0.015<br>0.618 ± 0.002<br>PhyloP<br>0.283 ± 0.004<br>0.547 ± 0.001<br>-0.017 ± 0.062<br>0.105 ± 0.028<br>0.233 ± 0.032<br>0.304 ± 0.003<br>Dataset<br>H3K4me1<br>H3K4me2<br>H3K4me3<br>H3K9ac<br>H3K9me3<br>H4K20me1<br>Model<br>PatchDNA<br>0.48 ± 0.003<br>**0.573 ± 0.004**<br>**0.634 ± 0.005**<br>**0.569 ± 0.01**<br>0.47 ± 0.017<br>0.637 ± 0.007<br>PatchDNA Entropy<br>0.472 ± 0.011<br>0.568 ± 0.021<br>0.589 ± 0.01<br>0.546 ± 0.009<br>**0.473 ± 0.019**<br>0.626 ± 0.027<br>Caduceus-ps<br>0.471 ± 0.014<br>0.565 ± 0.008<br>0.617 ± 0.009<br>0.526 ± 0.009<br>0.435 ± 0.015<br>0.639 ± 0.009<br>HyenaDNA<br>0.438 ± 0.007<br>0.523 ± 0.025<br>0.618 ± 0.007<br>0.497 ± 0.014<br>0.371 ± 0.026<br>0.617 ± 0.008<br>GENA-LM-Base<br>0.465 ± 0.014<br>0.538 ± 0.027<br>0.61 ± 0.055<br>0.525 ± 0.007<br>0.44 ± 0.009<br>0.644 ± 0.011<br>NT-MS-100M<br>0.487 ± 0.01<br>0.551 ± 0.005<br>0.624 ± 0.003<br>0.531 ± 0.002<br>0.469 ± 0.006<br>**0.646 ± 0.01**<br>MxDNA<br>**0.497 ± 0.001**<br>0.563 ± 0.012<br>0.627 ± 0.017<br>0.534 ± 0.015<br>0.467 ± 0.023<br>**0.646 ± 0.007**<br>PhyloP<br>0.006 ± 0.041<br>-0.02 ± 0.058<br>0.009 ± 0.084<br>0.026 ± 0.041<br>0.072 ± 0.035<br>0.059 ± 0.103|



On splice sites, Lindsey et al. (2024) show that a model trained with single nucleotide tokenization significantly outperforms an equivalent BPE based model. They also postulate that consistent token size facilitates the model’s learning of specific distances for these tasks. Inspired by this, we re-patch the model after pretraining, using single nucleotide patching with the same base model. Table 12 shows the expected improvement demonstrated by prior work. Although single-nucleotide patching introduces additional computational overhead during fine-tuning, re-patching avoids the costly requirement of pretraining from scratch at this resolution. 

Table 12: Comparison of PatchDNA vs PatchDNA with single nucleotide re-patching on splice site tasks. 

||||**PatchDNA**|**PatchDNA re-patch size 1**|
|---|---|---|---|---|
|**Pre-training patching**|||PhyloP|PhyloP|
|**Finetuning **||**Patching**|PhyloP|Single Nucleotide|
|splice|~~s~~ites|acceptors|0.754_±_0.040|**0.946**_±_**0.002**|
|splice|~~s~~ites|all|0.760_±_0.019|**0.953**_±_**0.006**|
|splice|~~s~~ites|donors|0.706_±_0.026|**0.948**_±_**0.002**|



## A.3.2 DART-EVAL 

We evaluated our model’s performance by adding it to each task using the original evaluation code provided by the authors at https://github.com/kundajelab/DART-Eval. To ensure consistency, we maintained the original experimental setup and report the published results for all other baseline models directly from the original paper (Patel et al., 2024). We use 1 A100 80GB GPU for each task. 

For Task 1 and Task 2, we use the zero-shot likelihoods formulation, while for Task 5, we apply the zero-shot embeddings approach. When both likelihoods and embeddings could be used, we choose between them based on the relative performance of models across tasks. For example, in Task 2, 

16 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.28.691095; this version posted November 29, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

embeddings from all DNA models perform significantly worse than likelihoods, making the latter the preferred choice. For Task 2, we report median accuracy. 

For Task 3 and Task 4, where no zero-shot formulation exists, a lightweight probe is trained on top of frozen model embeddings. 

For Task 2, no conservation scores are available, so we re-patch to single nucleotide scores at inference time, showing the flexibility of our modeling approach when conservation scores are unavailable. 

## EXTENDED RESULTS 

We present extended results for Tasks 3, 4 and 5 in Tables 13, 15, 14. In the main results in the paper, we report the Overall Accuracy for Task 3, the mean Spearman _r_ across the 5 cell types for Task 4, and the mean AUROC for Task 5. 

Table 13: Accuracy and AUROC across different cell types for Task 3 in DART-Eval 

|**Model**<br>**Overall Accuracy**<br>**GM12878**<br>**H1ESC**<br>**HEPG2**<br>**IMR90**|**Model**<br>**Overall Accuracy**<br>**GM12878**<br>**H1ESC**<br>**HEPG2**<br>**IMR90**|**Model**<br>**Overall Accuracy**<br>**GM12878**<br>**H1ESC**<br>**HEPG2**<br>**IMR90**|**Model**<br>**Overall Accuracy**<br>**GM12878**<br>**H1ESC**<br>**HEPG2**<br>**IMR90**|**Model**<br>**Overall Accuracy**<br>**GM12878**<br>**H1ESC**<br>**HEPG2**<br>**IMR90**|**Model**<br>**Overall Accuracy**<br>**GM12878**<br>**H1ESC**<br>**HEPG2**<br>**IMR90**|**K562**|
|---|---|---|---|---|---|---|
|PatchDNA<br>Caduceus<br>DNABERT2<br>GENA-LM-Large<br>HyenaDNA<br>Mistral-DNA<br>NT-MS-500M|0.457<br>0.281<br>0.371<br>0.383<br>**0.587**<br>0.329<br>0.420|0.740<br>0.535<br>0.652<br>0.627<br>**0.849**<br>0.582<br>0.744|0.817<br>0.622<br>0.757<br>0.787<br>**0.889**<br>0.678<br>0.795|0.806<br>0.680<br>0.762<br>0.773<br>**0.862**<br>0.723<br>0.783|0.783<br>0.576<br>0.691<br>0.714<br>**0.882**<br>0.643<br>0.779|0.710<br>0.587<br>0.691<br>0.693<br>**0.799**<br>0.646<br>0.711|



Table 14: Zero-shot AUROC performance using embedding-based predictions for African and Yoruban datasets for Task 5 in DART-Eval 

|**Model**<br>**African AUROC**<br>**Yoruban AUROC**|**Model**<br>**African AUROC**<br>**Yoruban AUROC**|**Model**<br>**African AUROC**<br>**Yoruban AUROC**|
|---|---|---|
|PatchDNA<br>Caduceus<br>DNABERT2<br>GENA-LM-Large<br>HyenaDNA<br>Mistral-DNA<br>NT-MS-500M|**0.545**<br>0.519<br>0.480<br>0.508<br>0.515<br>0.520<br>0.519|0.564<br>0.508<br>0.505<br>0.501<br>0.515<br>0.475<br>**0.613**|



Table 15: Spearman _r_ among positives across five cell types for Task 4 in DART-Eval 

|**Model**<br>**GM12878**<br>**H1ESC**<br>**HEPG2**<br>**IMR90**|**Model**<br>**GM12878**<br>**H1ESC**<br>**HEPG2**<br>**IMR90**|**Model**<br>**GM12878**<br>**H1ESC**<br>**HEPG2**<br>**IMR90**|**Model**<br>**GM12878**<br>**H1ESC**<br>**HEPG2**<br>**IMR90**|**Model**<br>**GM12878**<br>**H1ESC**<br>**HEPG2**<br>**IMR90**|**K562**|
|---|---|---|---|---|---|
|PatchDNA<br>Caduceus<br>DNABERT2<br>GENA-LM-Large<br>HyenaDNA<br>Mistral-DNA<br>NT-MS-500M|0.434<br>0.251<br>0.395<br>**0.490**<br>0.362<br>0.293<br>0.410|0.636<br>0.371<br>0.584<br>**0.678**<br>0.538<br>0.500<br>0.595|0.400<br>0.312<br>0.357<br>**0.401**<br>0.345<br>0.349<br>0.337|0.319<br>0.149<br>0.275<br>**0.329**<br>0.237<br>0.244<br>0.270|0.412<br>0.401<br>0.483<br>0.461<br>0.438<br>0.431<br>**0.499**|



## A.3.3 CAGE PREDICTION BENCHMARK 

We use the CAGE dataset from https://huggingface.co/datasets/InstaDeepAI/genomics-long-rangebenchmark, consisting of 50 CAGE tracks selected from the original 638 in the Basenji dataset. 

Each model receives a sequence of 114,688 single nucleotides. We extract per-nucleotide embeddings and pass them through a two-layer MLP, where the hidden dimension is set to twice the 

17 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.28.691095; this version posted November 29, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

embedding size and the output dimension is 50, following the setup in Brixi et al. (2025). The MLP outputs are mean-pooled over non-overlapping windows of 128 nucleotides, resulting in a final output of shape 896×50. 

Training is performed using the Poisson negative log-likelihood loss, as in Enformer (Avsec et al., 2021). We fully finetune each model for one epoch, consistent with Brixi et al. (2025). We use the Adam optimizer, with a learning rate of 5 _e −_ 5 and a total batch size of 8. 

For baseline models, HyenaDNA, Caduceus-ps and Caduceus-ph we use the pretrained weights available via Hugging Face, with model identifiers listed in Table 6. 

For regulatory element based patching, we use annotations from Moore et al. (2020), creating a score function, _gp_ , that assigns a value of 1 to nucleotides in these regions, and 0 otherwise. We then use a patching threshold, _θp_ , of 0.99. 

All experiments are repeated with five random seeds. We report the mean and standard deviation of performance on the test set, using the same metrics as Avsec et al. (2021), described in Section A.9. Finetuning runtimes for one epoch are reported in Table 16. 

Table 16: One epoch finetuning time and FLOPS for various models, using 4 A100 80GB GPUs on CAGE prediction benchmark. 

|**Model**|**Time(minutes)**|**FWD FLOPS(G)**|
|---|---|---|
|PatchDNA|22.4|678.60|
|HyenaDNA|76.6|1493.96|
|Caduceus-ph|99.2|3142.71|
|Caduceus-ps|238.3|6285.42|



## A.3.4 CELL TYPE SPECIFIC RE-PATCHING 

We pick paired CAGE-DNase tracks from the Basenji dataset (Kelley, 2020), focusing on Neurons, Hepatocytes and K562. The ids for the tracks that we used are in Table 17. We keep the same train/validation/test splits. For each cell type we follow the same protocol outlined in Section A.3.3, where instead of predicting 50 tracks we predict only 1 track. Since only 1 track is predicted, we opt to focus on cell correlation. 

**DNase patching details** The DNase-seq data used for patching were obtained from the ENCODE Project portal (https://www.encodeproject.org/) using the ENCODE ids in Table 17. We use a patching threshold, _θp_ , of 0.99 for all DNase sources. 

Table 17: Dataset identifiers for paired DNase-seq and CAGE expression tracks used in the celltype-specific prediction task. 

|**Cell Type**|**DNase ENCODE ID**|**CAGE FANTOM5 ID**|
|---|---|---|
|K562|ENCFF413AHU|CNhs11250|
|Hepatocyte|ENCFF136YOJ|CNhs12338|
|Neuron|ENCFF399ISP|CNhs12338|



## A.4 ABLATIONS 

We present ablations to assess (i) how a conservation score only baseline performs, (ii) the effectiveness of conservation-based patching versus entropy and fixed size patching, and (iii) the contribution of patching and the BLT architecture itself. 

PatchDNA-Entropy and PatchDNA-FixedPS20 are pretrained and evaluated with entropyand fixed- patching at matched efficiency to conservation-based patching (see Section A.2 for hyperparameters). For reference, we also include NT-MS-500M, the largest baseline in our benchmarks (500M parameters, multi-species). 

18 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.28.691095; this version posted November 29, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

We also construct a PhyloP baseline. For sequence-level tasks, PhyloP scores are pooled across the sequence by summation. For binary classification, we report AUROC or MCC depending on the established metric in literature for the benchmark. In the case of MCC, we fit a small linear probe to the scores to obtain binary predictions. For multiclass classification, we train a probe on PhyloP scores. For regression, we report direct correlation between scores and labels. For variant effect prediction, we follow Brixi et al. (2025) by taking the PhyloP score at the variant site and computing AUROC against effect/no-effect labels. 

Across benchmarks, conservation-based patching outperforms entropy and fixed patching, highlighting the advantage of a biologically informed patching strategy. Furthermore, entropy and fixed patching remain strong competitors in comparison to NT-MS-500M, highlighting the strength of patching and the BLT architecture itself in DNA modeling. We also directly examine the relationship between conservation scores and task labels. We find that conservation scores alone cannot reproduce model performance. In most tasks, there is weak or no correlation to labels, and PatchDNA still outperforms baselines. In tasks where conservation is more predictive, conservation based patching achieves substantial gains over the PhyloP baseline. 

Table 18: Performance across NT benchmark, with a linear probe on top of model embeddings. All results are using MCC. PhyloP baseline uses a linear probe. 

|**Task**|||**PatchDNA**|**PatchDNA-Entropy**|**PatchDNA-FixedPS20**|**NT-MS-500M**|**PhyloP**|
|---|---|---|---|---|---|---|---|
|H2AFZ|||0.396_±_0.005|0.401_±_0.007|**0.405**_±_**0.005**|0.392_±_0.005|-0.017_±_0.062|
|H3K27ac|||**0.410**_±_**0.022**|0.352_±_0.008|0.386_±_0.006|0.398_±_0.004|0.105_±_0.028|
|H3K27me3|||**0.557**_±_**0.004**|0.529_±_0.004|0.522_±_0.008|0.536_±_0.004|0.233_±_0.032|
|H3K36me3|||**0.542**_±_**0.004**|0.498_±_0.006|0.486_±_0.017|0.496_±_0.006|0.304_±_0.003|
|H3K4me1|||**0.406**_±_**0.009**|0.381_±_0.009|0.392_±_0.005|0.391_±_0.009|0.006_±_0.041|
|H3K4me2|||0.459_±_0.004|0.457_±_0.013|0.469_±_0.012|**0.470**_±_**0.005**|-0.020_±_0.058|
|H3K4me3|||0.614_±_0.006|0.583_±_0.006|0.592_±_0.010|**0.622**_±_**0.007**|0.009_±_0.084|
|H3K9ac|||0.470_±_0.011|0.458_±_0.023|0.486_±_0.015|**0.514**_±_**0.005**|0.026_±_0.041|
|H3K9me3|||**0.393**_±_**0.012**|0.346_±_0.009|0.350_±_0.013|0.304_±_0.016|0.072_±_0.035|
|H4K20me1|||**0.576**_±_**0.008**|0.554_±_0.005|0.563_±_0.005|0.561_±_0.001|0.059_±_0.103|
|enhancers|||0.475_±_0.004|0.454_±_0.010|0.448_±_0.013|**0.485**_±_**0.003**|0.181_±_0.007|
|enhancers<br>~~t~~ypes|||0.441_±_0.005|0.421_±_0.008|0.413_±_0.014|**0.445**_±_**0.003**|0.167_±_0.002|
|promoter<br>all|||**0.779**_±_**0.007**|0.719_±_0.007|0.719_±_0.005|0.718_±_0.003|0.405_±_0.002|
|promoter<br>no||tata|**0.786**_±_**0.003**|0.743_±_0.003|0.751_±_0.009|0.741_±_0.004|0.393_±_0.006|
|promoter<br>tata|||**0.853**_±_**0.009**|0.749_±_0.040|0.765_±_0.018|0.685_±_0.032|0.469_±_0.006|
|splice<br>~~s~~ites|acceptors||**0.669**_±_**0.006**|0.497_±_0.005|0.512_±_0.012|0.468_±_0.005|0.543_±_0.001|
|splice<br>~~s~~ites|all||**0.454**_±_**0.018**|0.311_±_0.011|0.310_±_0.013|0.336_±_0.005|0.283_±_0.004|
|splice<br>~~s~~ites|donors||**0.692**_±_**0.014**|0.512_±_0.007|0.521_±_0.019|0.509_±_0.004|0.547_±_0.001|



Table 19: Performance on DART-Eval. Task 3 is a 5 way classification task, where random performance is approximately 0.200. Task 4 is a regression task, Task 5 is a variant effect prediction task. 

|**Model**|**Task 1 **|**Task 2 **|**Task 3**|**Task 4**|**Task 5**|
|---|---|---|---|---|---|
||Accuracy|Accuracy|Accuracy|Spearman_R_|AUROC|
|PatchDNA|0.966|**0.725**|0.457|**0.440**|0.555|
|PatchDNA-FixedPS20|**0.967**|0.675|**0.477**|0.417|0.539|
|PatchDNA-Entropy|0.965|0.650|0.465|0.400|0.523|
|NT-MS-500M|0.745|0.565|0.420|0.422|**0.566**|
|PhyloP|N/A|N/A|0.260|0.027|0.536|



19 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.28.691095; this version posted November 29, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

Table 20: Performance across BEND short and long range tasks. Gene finding is a multi class classification task, reported with MCC, while other tasks are binary classification. 

|**Model**|**Gene fnding **|**Chromatin accessibility **|**Histone modifcation CpG Methylation**|**Histone modifcation CpG Methylation**|
|---|---|---|---|---|
||MCC|AUROC|AUROC|AUROC|
|PatchDNA|0.58|**0.84**|**0.79**|**0.92**|
|PatchDNA-FixedPS20|0.38|0.83|0.78|0.90|
|PatchDNA-Entropy|0.37|0.83|0.78|0.90|
|NT-MS-500M|**0.64**|0.80|0.76|0.91|
|PhyloP|0.19|0.54|0.51|0.49|



## A.5 SCALING PATCHDNA TO MULTIPLE SPECIES AND TO MULTIPLE GENOMES WITHIN THE SAME SPECIES 

PhyloP scores quantify conservation at each genomic position using multi-species alignments. By leveraging evolutionary constraints, biologically relevant indicators of functional importance across species, the conservation-based patching approach is conceptually robust. Since PhyloP tracks are available for many organisms and genome assemblies, extending our model to a multi-species framework is straightforward. 

We constructed a mouse version of the CAGE prediction task, by selecting 50 mouse CAGE tracks from the Basenji dataset. We applied PatchDNA using PhyloP conservation scores from the 60way multi-species alignment for mouse (mm10.60way.phyloP60way.bw). The setup was the same as in Section 4.4: all models were fine-tuned for one epoch using an MLP head. Due to time constraints, we report only the Full Pearson correlation between predicted and observed CAGE signal across gene-cell pairs (computing gene-wise and cell-wise correlations required incorporating transcription start site annotations for the mouse genome, which we plan to include in the final version). Despite being trained on the human genome, PatchDNA achieves strong performance on this task, outperforming HyenaDNA. This result highlights PatchDNA’s ability to generalize across species, leveraging evolutionary priors without retraining. 

Results are reported on the test set, averaged across 6 random seeds. 

|**Model**|**Full Pearson**|
|---|---|
|HyenaDNA-1m-seqlen|0_._219_±_0_._004|
|PatchDNA-7M|0_._338_±_0_._004|



Table 21: Mouse CAGE prediction results using conservation-based PatchDNA. 

## A.6 PSEUDOCODE FOR RE-PATCHING 

We also provide a simplified algorithm for establishing the patch boundaries below: 

## **Algorithm 1** DetectPatchBoundaries 

**Require:** Input byte sequence _input_ of length _L_ ; genome scores _genome_ ~~_s_~~ _cores_ of length _L_ ; threshold _τ_ **Ensure:** List _patch_ ~~_b_~~ _oundaries_ 1: Initialize empty list _patch_ ~~_b_~~ _oundaries ←_ [ ] 

2: **append-front** 1 to _patch_ ~~_b_~~ _oundaries_ 3: **append-front** 0 to _patch_ ~~_b_~~ _oundaries_ 4: **for** _i ←_ 0 **to** _L −_ 1 **do** 5: **if** _genome_ ~~_s_~~ _cores_ [ _i_ ] _> τ_ **then** 6: **append** _i_ to _patch_ ~~_b_~~ _oundaries_ 7: **end if** 8: **end for** 

- 9: **return** _patch boundaries_ 

20 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.28.691095; this version posted November 29, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

Integrating re-patching is straightforward. The patchDNA backbone accepts a patching ~~m~~ ode argument specifying the patching strategy, which dynamically defines the patch boundaries. These boundaries are used by the local encoder and decoders to determine how patches interact via crossattention. This method is entirely data driven and does not require retraining. Below is a simple example: 

model = PatchDNA.load_checkpoint("best.ckpt") # Trained with PhyloP data_cfg = { "genome_score_fn": "dnase_k562", # instead of phylop # other cfg items } dataset = Dataset.from_config(data_cfg) model.architecture.patcher.threshold = 0.99 model.architecture.patcher.patching_mode = "custom_genome_scores" # inference or finetune loop ... preds = trainer.validate(model, datamodule) 

## A.7 ALTERNATIVE CONSERVATION SCORES AND SENSITIVITY TO THRESHOLDS 

PhastCons is an alternative conservation scoring method, but we deprioritized using it due to its window-based smoothing which results in lack of single nucleotide granularity. We present results in Table 23, showing that it underperforms compared to PhyloP on 3 out of the 4 tasks. 

We pick the 95% threshold for efficiency reasons, as this allows us to easily train models at long sequences. Lower thresholds result in more number of patches, on average, increasing the computational cost. However, to investigate performance at other thresholds, we’ve run threshold-sensitivity analyses for Dart-eval on the 7M-parameter PatchDNA using less stringent cutoffs (Task 4 was omitted due to increased computational costs). We highlight that performance does not change significantly between various thresholds (Table 22). 

Table 22: Performance comparison of PatchDNA-7M variants on a subset of Dart-eval tasks 

|**Model**||**Task 1**|**Task 2**|**Task 3**|**Task 5**|
|---|---|---|---|---|---|
|||Accuracy|Accuracy|Accuracy|AUROC|
|PatchDNA-7M|75%|0.938|0.645|0.343|0.524|
|PatchDNA-7M|90%|0.940|0.650|0.357|0.525|
|PatchDNA-7M|95%|0.950|0.650|0.380|0.539|



Table 23: Performance comparison of PatchDNA-7M with PhastCon on a subset of Dart-eval tasks 

|**Model**||**Task 1**|**Task 2**|**Task 3**|**Task 5**|
|---|---|---|---|---|---|
|||Accuracy|Accuracy|Accuracy|AUROC|
|PatchDNA-7M|75% PhastCon|0.882|0.615|0.332|0.534|
|PatchDNA-7M|90% PhastCon|0.932|0.645|0.326|0.542|
|PatchDNA-7M|95% PhastCon|0.943|0.640|0.333|0.549|



## A.8 COMPUTATIONAL EFFICIENCY OF PATCHING AND RE-PATCHING 

The re-patching itself incurs no additional computational overhead: the local encoder and decoder already expect a patch-based layout, which can be swapped in without changing the architecture. The patch size distribution will have a direct effect on computations. The computational complexity of marking patch boundaries is an _O_ ( _L_ ) operation (with _L_ being the sequence length): we make a single pass over the sequence, inserting boundaries whenever a pre-established threshold is reached. In our implementation this step runs on the CPU, though an entropy-based patching strategy would necessitate executing a small model on the GPU and will have different computational complexity considerations. To clarify this further, we present the theoretical computational cost (in GFLOPs) in Table 24 comparing PatchDNA directly against its single-nucleotide baseline, where the patch size 

21 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.28.691095; this version posted November 29, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

is fixed at 1. These theoretical estimates were calculated using the formulas described in the BLT paper, as the BLT implementation uses FlexAttention (which Pytorch FLOP profilers don’t support). 

Table 24: Forward FLOPs comparison across models at different sequence lengths. 

|**Model**|**511 bp FWD FLOPS(G)**|**16 kbp FWD FLOPS(G)**|
|---|---|---|
|PatchDNA (19.2 M)|5.64|179.07|
|Single-nucleotide baseline (19.2 M)|11.80|1384.53|
|PatchDNA (7.7 M)|2.79|88.6|
|Single-nucleotide baseline(7.7 M)|5.36|548.62|



A.9 METRICS 

**Matthews Correlation Coefficient (MCC)** The Matthews Correlation Coefficient is a robust statistical rate which takes into account true and false positives and negatives and is regarded as a balanced measure that can be used even if the classes are of very different sizes. 

**==> picture [257 x 26] intentionally omitted <==**

where _TP_ , _TN_ , _FP_ , and _FN_ are the numbers of true positives, true negatives, false positives, and false negatives, respectively. 

## A.9.1 ENFORMER EVALUATION METRICS 

To assess model performance in predicting gene expression, we follow Pearson correlation evaluation strategies as proposed in the Enformer manuscript (Avsec et al., 2021). The following three metrics are used to evaluate model predictions: gene correlation, cell correlation, and full correlation. 

Let _W_[ˆ] _∈_ R _[B][×][C]_ and _W ∈_ R _[B][×][C]_ denote the predicted and observed CAGE matrices across the genome, where _B_ is the number of genomic bins (each spanning 128 base pairs) and _C_ is the number of cell types. 

To obtain gene-level predictions, we extract the row of _W_[ˆ] and _W_ corresponding to the bin that contains the transcription start site (TSS) of each gene. This gives the predicted and observed gene expression matrices _Y , Y_[ˆ] _∈_ R _[G][×][C]_ , where _G_ is the number of genes. 

**Gene Correlation** Gene correlation evaluates how well the model captures cell type–specific expression patterns for each gene. Prior to computing this metric, both predicted and observed gene expression values are log-transformed as: 

**==> picture [154 x 13] intentionally omitted <==**

For each gene _g ∈{_ 1 _, . . . , G}_ , we compute the Pearson correlation across all cell types: 

**==> picture [92 x 14] intentionally omitted <==**

The final gene correlation score is the average over all genes: 

**==> picture [79 x 31] intentionally omitted <==**

**Cell Correlation** Cell correlation evaluates how well the model predicts gene expression patterns across genes within each cell type. As with gene correlation, a log-transformation is applied to all input values before computing correlation. 

For each cell type _c ∈{_ 1 _, . . . , C}_ , we compute the Pearson correlation across genes: 

**==> picture [88 x 13] intentionally omitted <==**

22 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.28.691095; this version posted November 29, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

The final cell correlation score is the average over all cell types: 

**==> picture [72 x 30] intentionally omitted <==**

**Full Correlation** Full correlation measures how well the model predicts CAGE signal profile across the genome. 

For each cell type _c ∈{_ 1 _, . . . , C}_ , we compute the Pearson correlation across bins: 

**==> picture [94 x 14] intentionally omitted <==**

The final full correlation score is the average over all the cell types 

**==> picture [72 x 30] intentionally omitted <==**

A.10 LLM USAGE 

We have used LLMs to improve grammar and wording throughout the manuscript. 

23 

