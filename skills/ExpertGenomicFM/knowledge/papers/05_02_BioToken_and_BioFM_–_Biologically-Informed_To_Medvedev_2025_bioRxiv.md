bioRxiv preprint doi: https://doi.org/10.1101/2025.03.27.645711; this version posted November 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

8 9 

# 1 BioToken and BioFM – Biologically-Informed Tokenization 2 Enables Accurate and Efficient Genomic Foundation Models 

3 

4 

5 

6 7 

Aleksandr Medvedev[1*] _**[†]**_ , Karthik Viswanathan[1] _**[†]**_ , Praveenkumar Kanithi[1*] _**[†]**_ , Kirill Vishniakov[1] , Prateek Munjal[1] , Cl´ement Christophe[1] , Tiago R Magalh˜aes[1] , Marco AF Pimentel[1] , Ronnie Rajan[1] , Shadab Khan[#1,2*] 

> 1M42, Abu Dhabi, United Arab Emirates. 

> 2ADIA Lab, Abu Dhabi, United Arab Emirates. 

*Corresponding author(s). E-mail(s): amedvedev@m42.ae; pkanithi@m42.ae; shadab.khan@adialab.ae; 

10 

> _**†**_ These authors contributed equally to this work. 

11 

## **Abstract** 

12 Genomic variation underlies human phenotypic diversity, disease susceptibility, and evolution13 ary adaptation. Although large-scale genomic sequencing has transformed our ability to map 14 genetic variation, accurately modeling and interpreting this data remains a central challenge; 15 while genomic foundation models (GFMs) are a promising approach, they suffer from fun16 damental limitations. Current GFMs typically treat DNA simplistically as nucleotide-only 17 sequences, overlooking critical biological context, such as genomic annotations, regulatory ele18 ments, and functional contexts central to genomic interpretation. Here, we introduce BioToken, 19 a modular and extendable tokenization framework designed to encode genomic variants and 20 biologically relevant region annotations directly into genomic representations. By utilizing intrin21 sic inductive biases, BioToken facilitates meaningful representation learning and generalization 22 across diverse molecular phenotypes, such as gene expression, alternative splicing, and variant 23 pathogenicity prediction. Built on BioToken, our genomic foundation model, BioFM, achieves 24 competitive or superior results relative to specialized models (e.g., Enformer, SpliceTransformer) 25 and GFMs up to 7B parameters across a comprehensive suite of genomic benchmarks, including 26 noncoding pathogenicity, expression modulation, sQTL prediction, and long-range genomic inter27 actions. Notably, BioFM achieves state-of-the-art performance with significantly fewer parameters 28 (265M), substantially reducing training costs and computational requirements. Our findings high29 light the substantial advantages of integrating biologically-informed inductive biases into genomic 30 foundation modeling, providing a robust and accessible path forward in genomics. We provide 31 our code and model checkpoints to support further research in this direction. 

- 32 

**Keywords:** GFM, Genomics, Variant, Foundation model, Splicing, Expression 

- 33 Genomes encode life’s biological complexity and underpin most aspects of organisms’ function and 34 phenotypic diversity through variations at the molecular level. With high-throughput sequencing, 35 our ability to map and characterize genetic variants associated with diseases and phenotypic traits 36 has improved. Despite these advances, accurately modeling and interpreting genomic data remains a 37 challenge [1, 2]. This challenge largely arises from conceptual limitations inherent in existing modeling 38 paradigms, specifically the treatment of DNA sequences as collections of nucleotides (A, C, G, T) 39 without explicit consideration of their diverse biological contexts and regulatory significance within 40 the broader genomic landscape. 

> #S.K. was with M42 (initially) and ADIA Lab (subsequently) during this research work. 

1 

bioRxiv preprint doi: https://doi.org/10.1101/2025.03.27.645711; this version posted November 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

41 Drawing inspiration from the success of Large Language Models (LLMs), recent research has 42 adapted similar architectures and pretraining strategies to genomic data, producing Genome Foun43 dation Models (GFMs) [3–9]. These models commonly employ tokenization and training objectives 44 similar to those used in natural language processing, typically treating genomic sequences as strings 45 of characters to be modeled either through sequential prediction or masked language modeling [3, 4]. 46 While effective for generation [4, 10], this approach overlooks available biological annotations and 47 regulatory context that are central to genome function. Unlike natural languages, where syntactic 48 and semantic rules are relatively well-defined, genomic meaning arises from context-dependent reg49 ulatory interactions, chromatin structure, and cellular state—areas that remain subjects of active 50 investigation [11–13]. Ignoring these inductive biases risks reducing genomes to text-like sequences 51 without capturing their regulatory and functional organization. 

52 In addition to overlooking regulatory annotations, GFMs must also contend with the sparsity of 53 human genetic variation: differences between individuals typically affect less than 1% of DNA [14, 15]. 54 This imbalance means that models trained with language-style objectives, such as autoregressive 55 prediction or masked language modeling are incentivized to memorize common reference sequence 56 patterns rather than learn representations that capture the functional impact of rare variants or 57 context-dependent regulation [16, 17]. Incorporating regulatory annotations and other functional 58 signals may provide complementary structure that helps models generalize beyond reference patterns 59 and capture variant effects in biologically meaningful contexts. As a result, current GFMs that do not 60 leverage such information tend to perform well on tasks where local sequence context is sufficient, such 61 as motif discovery or promoter classification, but underperform on tasks that require generalization 62 across diverse biological contexts, such as eQTL or variant effect prediction [18]. 

63 Recent works have highlighted these shortcomings, where they demonstrate that pretrained 64 genomic models frequently perform no better, and sometimes worse, than randomly initialized mod65 els and supervised baselines on a range of downstream tasks [18, 19]. Such results question the utility 66 of current genomic pretraining methods. These findings signal a clear need to revisit the assumptions 67 of foundational modeling, developing architectures and data representations that explicitly leverage 68 genomic structure. 

69 To address these challenges, we introduce BioToken, a modular and extendable tokenization 70 approach designed to incorporate genomic inductive biases by integrating biologically relevant anno71 tations—including Single Nucleotide Variants (SNVs), insertions, and genomic features such as exons, 72 introns, transcripts, and coding regions—directly into sequence-based genomic representation. This 73 approach fundamentally reconceptualizes how genomic foundation models process DNA information: 74 rather than treating sequences purely as collections of nucleotides, BioToken embeds biological anno75 tations as specialized tokens within the sequence context, enabling models to simultaneously learn 76 from both nucleotide patterns and their biological significance. While prior work [4] has explored 77 specialized prompt tokens for specific adaptation tasks—such as Evo’s protein-specific conditioning 78 tokens—BioToken integrates diverse biological context information directly during foundational pre79 training rather than as task-specific conditioning labels. LoRNA-SH explored different tokenization 80 of exons and introns [20], but BioToken uses annotations instead and is the first tokenization scheme 81 with variant tokens. This sequence-centric approach with embedded biological context allows for the 82 development of a single foundation model with intrinsic genomic knowledge that can be efficiently 83 adapted across diverse downstream tasks without extensive retraining. 

84 Importantly, BioToken is highly modular and can be easily extended to incorporate additional 85 biological modalities such as RNA transcript variants, epigenetic markers like methylation or histone 86 modifications, and even chromatin accessibility signals. This makes BioToken a a robust approach for 87 different modeling tasks in the rapidly evolving landscape of genomics research. Building upon BioTo88 ken, we developed BioFM, a genomic foundation model explicitly designed for computational and 89 parameter efficiency, utilizing recent advances in transformer architectures optimized for biological 90 sequences. BioFM is a decoder-only transformer architecture [21], with only 265 million parameters, 91 significantly smaller than contemporary GFMs such as Nucleotide Transformer [3] with up to 2.5B 92 parameters, Evo1 and Evo2 [4, 10], with up to 40B parameters. 93 To validate BioFM and the effectiveness of BioToken, we conducted comprehensive benchmark94 ing across diverse set of variant effect tasks, each representing distinct biological complexities. These 95 evaluations included noncoding pathogenicity assessment (BEND benchmark [22]), gene expres96 sion modulation (eQTL dataset [23], DeepSea dataset [24]), sQTL prediction [25], coding variant 97 pathogenicity (AlphaMissense [26]), meQTL prediction, and novel tasks such as local ancestry and 98 rare variant classification. BioFM consistently achieved superior performance, matching or surpassing 

2 

bioRxiv preprint doi: https://doi.org/10.1101/2025.03.27.645711; this version posted November 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

**==> picture [435 x 148] intentionally omitted <==**

**----- Start of picture text -----**<br>
Genomes BioToken BioFM<br>Decoder-only<br>Sample 1 architecture<br>1000 Genomes Project<br>Data<br>BioFM 265M<br>Reverse-Complement  Sample 1 - Tokenized Reference – A, C, T, G Parameters<br>Augmentation SNV/Insertions – Ǎ, Č, Ť, Ǧ<br>Start Transcript and End Transcript – α, /α<br>50 Whole-Genome<br>Sequences Start CDS and End CDS – λ, /λ<br>Start Exon and End Exon – β, /β<br>…<br>(a) Overview of our modeling approach: BioToken with variants and annotations, and a new foundation model BioFM<br>**----- End of picture text -----**<br>


**==> picture [435 x 304] intentionally omitted <==**

**----- Start of picture text -----**<br>
3.0<br>2.9<br><cls> Ť <cds-start> G T .... A <eos><br>2.8 BioFM-67M<br>Labels . . . . . BioFM-265M<br>BioFM-67M Variant Tokens<br>2.7 BioFM-265M Variant Tokens<br>BioFM<br>2.6<br>Inputs . . . . .<br>2.5<br><cls> Ť <cds-start> G T .... A <eos> 1 2<br>Epoch<br>(b) DNA modelling with next token prediction (c) BioFM validation perplexity<br>0.90<br>Evo2-1B Evo2-7B Caduceus NT-500M-v2-MS BioFM<br>0.75<br>0.85<br>0.80<br>BioFM<br>0.75 0.70 Evo2-7B<br>0.70<br>Evo2-1B<br>NT-500M-v2-MS<br>0.65<br>0.65 ACGT-265M<br>Caduceus<br>0.60<br>0.55<br>0.60<br>0.50 10 [18] 10 [19] 10 [20] 10 [21] 10 [22] 10 [23] 10 [24]<br>Variant Benchmark Dart Trait Gym Long-Range Benchmark Number of Pre-training FLOPs<br>(d) Average benchmark performance comparison (e) Compute-Performance Curve<br>Validation Perplexity<br>0.80 0.79<br>0.78<br>0.75<br>0.73 0.73<br>0.72<br>0.70<br>0.69<br>0.66 0.66 0.66<br>0.64 0.63 0.62 0.63 0.64 0.63 0.63<br>AUROC (Higher is Better)<br>0.54<br>Mean AUROC (Higher is Better)<br>**----- End of picture text -----**<br>


**Fig. 1** : **BioFM integrates biologically-informed tokenization, significantly outperforming GFMs and specialized models across a range of tasks and benchmarks. a)** Schematic representation of BioFM’s architecture highlighting its key components and an illustrative example showing how DNA sequences are annotated. **b)** BioFM employs next token prediction to model standard nucleotides, variants and annotations. **c)** BioFM validation perplexity decreases with increasing size and training tokens for variant and other tokens. **d)** BioFM outperforms every GFM up to 7B on three out of four variant effect benchmarks. **e)** Adding annotations to the nucleotide-only model with the same size and amount of compute (ACGT-265M) significantly increases variant effects performance across four benchmarks from (d). 

- 99 specialized models such as Enformer [27] in gene expression prediction and SpliceTransformer [28] in 

> 100 alternative splicing analysis, tasks previously considered challenging for generalized genomic models. 101 Further validating our approach, BioFM demonstrated exceptional performance in other genomic 102 tasks, outperforming existing GFMs on the Genomic Long-Range Benchmark (GLRB) [29], Trait 103 Gym [30], and Dart-Eval [31]. Moreover, BioFM also exhibited promising generative capabilities, 

- 104 as demonstrated through generation of promoter sequences conditioned solely on gene inputs. This 

- 105 enables synthetic generative biology with potential applications in discovering novel regulatory 106 structures given a gene as input. 

3 

bioRxiv preprint doi: https://doi.org/10.1101/2025.03.27.645711; this version posted November 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

107 Our results show that representing genomic sequences with biologically meaningful information 108 leads to more efficient modeling, allowing BioFM to achieve strong performance while reducing model 109 size by an order of magnitude compared to models like Evo2. By incorporating such annotations 110 during pretraining, BioFM is not restricted to function-specific applications [27] but instead learns 111 general features of the genome that can be adapted to a wide range of downstream tasks with minimal 112 fine-tuning. Our research objective is to demonstrate that this biologically informed pretraining 113 strategy provides a practical framework for genomic foundation models, linking sequence information 114 with existing biological knowledge. In the longer term, such models could support deeper studies of 115 molecular phenotypes, disease mechanisms, and applications in personalized medicine [32]. 

## 116 

## **Results** 

## 117 

## **Biologically-Informed Tokenization of Genomes with BioToken** 

- 118 We developed BioToken, a modular tokenization framework design that encodes variants and bio119 logical annotations directly within DNA sequences. Conventional genomic modeling simplifies DNA 120 sequences as strings of nucleotides, ignoring biological context essential for accurate genomic inter121 pretation. In contrast, to help the model focus on genetic variations, we developed a tokenization 122 strategy that replaces standard nucleotide tokens (A, G, C, T) with special variant tokens (A,[ˇ] G,[ˇ] C,[ˇ] 123 ˇT) to capture single nucleotide variants (SNV) and insertions. Similarly, BioToken introduces spe124 cial tokens that encode genomic annotations such as transcript boundaries, exon-intron architecture, 125 and coding DNA sequences (CDS) (Appendix A.2.1) (Figure 1a). Encoding these biologically mean126 ingful annotations inherently leverages genomic inductive biases, shifting the learning objective from 127 superficial positional memorization towards deeper functional representation learning. Notably, the 128 modularity and extendibility of BioToken enables it to integrate additional genomic annotations not 129 explored in this study, such as RNA secondary structures, epigenetic states (e.g., methylation, his130 tone modifications), and chromatin accessibility patterns. BioToken therefore provides a foundation 131 for genome-scale modeling across diverse downstream applications. 

## **–** 132 **BioFM Computationally Efficient Foundation Modeling** 

- 133 Using BioToken, we developed BioFM, a computationally efficient genome foundation model opti134 mized for biologically-informed representation learning. BioFM employs a decoder-only transformer 135 architecture comprising 265M parameters (Figure 1b), substantially smaller than contemporary 136 GFMs, which significantly reduces computational resource demands. To systematically exploit DNA’s 137 reverse-complement symmetry, we implemented reverse-complement augmentation during training, 138 randomly applying it to 50% of input sequences while applying only strand-specific annotations. 139 This approach compels the model to learn symmetrical representations, which is essential given that 140 many genomic regulatory and functional motifs exhibit strand symmetry. BioFM was pretrained on 141 WGS data from 50 individuals (Table A1) selected from all five superpopulations from 1000 Genomes 142 project [14], yielding approximately 166 billion tokens for one epoch of pretraining (we trained BioFM 143 for two epochs). After evaluating multiple context lengths, we empirically determined 6K nucleotide 144 as the ideal context window. Further, we adopted Rotary Position Embeddings (RoPE) but adjusted 145 the positional embedding frequency parameter _θ_ from 10[4] to 10[5] , to mitigate positional biases and 146 effectively model genomic dependencies over longer distances [33]. Our initial ablation analyses was 147 conducted using a reduced-size 67M-parameter model, and all subsequent experiments were perfomed 148 using a scaled-up 265M-parameter model. 

## 149 **BioFM Accurately Predicts Variant Effects Across Diverse Molecular** 150 **Phenotypes** 

- 151 We developed a new Variant Benchmark to evaluate BioFM’s ability to effectively utilize variant 152 information across multiple biological contexts, significantly extending beyond conventional genomic 153 benchmarks [3, 22, 29, 34, 35], which primarily emphasize region classification tasks. Although exist154 ing assessments such as BEND [22] and the Genomic Long-Range Benchmark (GLRB) [29] measure 155 critical functions like noncoding pathogenicity and tissue-specific expression, they do not repre156 sent the broader spectrum of variant-mediated molecular processes. In contrast, we organize our 157 benchmark evaluations into two major categories to systematically assess BioFM’s capabilities: **(1)** 158 Functional Effects of Genetic Variants, focusing on the direct molecular and biological consequences 

4 

bioRxiv preprint doi: https://doi.org/10.1101/2025.03.27.645711; this version posted November 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

**==> picture [435 x 587] intentionally omitted <==**

**----- Start of picture text -----**<br>
1.0<br>BioFM 0.68 0.73 0.70 0.99 0.79 0.75 0.82 0.79 0.780<br>1.00 0.994 0.989<br>NT-500M-v2-MS 0.58 0.64 0.62 0.98 0.74 0.65 0.83 0.78 0.9 0.727 0.981<br>Evo2-7B 0.68 0.64 0.71 0.95 0.68 0.62 0.86 0.67 0.8 0.726 0.949<br>Caduceus 0.59 0.73 0.68 0.95 0.67 0.69 0.72 0.60 0.705<br>0.95<br>0.7<br>HyenaDNA 0.55 0.65 0.65 0.91 0.70 0.68 0.67 0.78 0.700<br>Evo2-1B 0.67 0.63 0.72 0.89 0.66 0.55 0.81 0.60 0.6 0.69 1<br>NT-500M-1000G 0.53 0.63 0.62 0.93 0.69 0.63 0.66 0.72 0.674<br>0.5<br>0.5 0.6 0.7 0.8 0.90<br>AUC<br>Task<br>(b) Noncoding pathogenicity comparison<br>(a) AUROC on Variant Benchmark with CADD<br>0.75<br>0.90 Coding Pathogenicity Expression 0.80 eQTL<br>0.80<br>0.85 0.75 0.7<br>0.75<br>0.80 0.70<br>Adipose<br>0.75 0.70 0.65 0.65 EndocrineBrain<br>0.70 0.60 Other<br>Digestive<br>0.65 Urogenital<br>0.65 0.55 Hematopoietic<br>0.60 0.60 0.50 0.60.6 Enformer AUROC (98K Context)0.65 0.7 0.75<br>(d) eQTL per-tissue compari-<br>son with Enformer<br>Noncoding Pathogenicity 0.80 Common & Rare 0.80 meQTL 0.7<br>0.75 0.75<br>0.95<br>0.70 0.70<br>0.90 0.65 0.65<br>0.85 0.60 0.60 BioFMCaduceus 0.65 AdiposeBrainDigestive<br>0.55 0.55 Evo2-1B Endocrine<br>NT-500M-v2-MS HematopoieticOther<br>0.80 0.50 0.50 Urogenital<br>0.60.6 0.65 0.7<br>SpliceTransformer AUROC<br>Sequence Length (Evaluation)<br>(e) sQTL per-cluster compari-<br>(c) Evaluation of context length efficiency son with Splice Transformer<br>0.90 1.0<br>BioFM Evo2-7B<br>0.85 Caduceus<br>Enformer 0.9 NT-500M-v2-MS<br>0.80<br>Evo2-1B BioFM<br>0.75 0.8<br>0.70<br>0.7<br>0.65<br>0.60 0.6<br>0.55<br>0.5<br>0.50<br>Distance to Negative Control<br>(f) BioFM linear probing (LP) and fine-<br>tuned (FT) vs Enformer on expression (g) Distance to negative control for (h) Zero-shot pathogenicity prediction<br>prediction task expression prediciton task comparison with GFMs<br>sQTLNoncoding PathogenicitymeQTL eQTL ExpressionCommon & RareCoding PathogenicityAncestry<br>CADD BioFM NT-500M-v2-MSCaduceus<br>Coding PathogenicityNoncoding PathogenicityCommon & Rare<br>1024 3072 6144 8192 12288 1024 3072 6144 8192 12288 1024 3072 6144 8192 12288<br>1024 3072 6144 8192 12288 1024 3072 6144 8192 12288 1024 3072 6144 8192 12288<br><360bp <31kbp random<br>Model<br>AUROC (Higher is Better)<br>AUC (Higher is Better) BioFM AUROC (12K Context)<br>BioFM AUROC<br>AUC (Higher is Better)<br>AUROC (Higher is Better)<br>AUROC (Higher is Better)<br>**----- End of picture text -----**<br>


**Fig. 2** : **Extensive evaluation shows that BioFM does well in modeling variants, and efficiently using genomic context for superior accuracy and generalization.** Comprehensive performance evaluation of BioFM across multiple genomic prediction tasks using 11-fold crossvalidation. **a)** Across a broad spectrum of variant prediction tasks, BioFM outperforms other GFMs. Error bars are 2 standard deviations wide, centered on the mean. **b)** BioFM shows comparable performance to CADD for noncoding pathogenicity using linear probing finetuning strategy. ( _Contd._ ) 

5 

bioRxiv preprint doi: https://doi.org/10.1101/2025.03.27.645711; this version posted November 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

**Fig. 2:** ( _Continued from previous page_ ) **c)** BioFM demonstrates robust scalability and accuracy across increasing context lengths, consistently outperforming competing models, particularly in noncoding pathogenicity, rare variant, and expression prediction tasks. Error bars are 2 standard deviations wide, centered on the mean. **d)** BioFM achieves consistent, tissue-independent performance improvements over SpliceTransformer on tissue-specific splicing (sQTL) predictions. **e)** BioFM significantly outperforms Enformer on a tissue-specific eQTL dataset. **f)** BioFM with linear probing and finetuned versions both improves expression predictions, exceeding Enformer performance even when Enformer utilizes significantly longer context windows. Box plot shows median, 1st and 3rd quartile, and outliers. **g)** AUROC for BioFM, Enformer, and Evo2-1B on expression prediction using negative controls restricted to _<_ 360 bp, _<_ 31 kbp, and randomly selected variants. BioFM consistently achieves higher performance across all settings, indicating robustness to distance-based control selection. **h)** BioFM demonstrates competitive zero-shot variant pathogenicity prediction capabilities compared to other large-scale genomic foundation models, falling only behind Evo2-7B on 2 out of 3 tasks. 

- 159 of genetic variation, and **(2)** Population-Level Variation, assessing BioFM’s sensitivity to broader 160 genetic patterns across human populations. 

- 161 

## _**1. Functional Effects of Genetic Variants**_ 

- 162 We assessed BioFM’s capability to model variant effects across five key molecular processes. 

- 163 • **Coding pathogenicity assessment** : Accurate prediction of pathogenic coding variants is fun164 damental to precision medicine and clinical genomics. We assessed this using the AlphaMissense 165 dataset [26], comprising a comprehensive catalog of coding variants annotated for pathogenicity. 

- 166 • **Noncoding pathogenicity assessment** : Pathogenic variants in noncoding regions significantly 167 impact gene regulation, influencing many complex traits and diseases. To evaluate predictive accu168 racy, we employed the BEND dataset, containing 295,000 annotated SNVs in noncoding genomic 169 regions [22]. 

- 170 • **Expression effect prediction** : Variant-driven changes in gene expression contribute to pheno171 typic diversity and disease processes. To test BioFM’s representation of these regulatory effects, 172 we used the eQTL dataset from Borzoi [23] and expression dataset from DeepSea [24]. 

- 173 • **Alternative splicing** : Variant-induced alternative splicing contributes significantly to human 174 proteomic diversity and affects biological processes and diseases. To evaluate modeling accuracy for 175 splicing variations across multiple cellular contexts, we made use of sQTL dataset from Borzoi [23]. 

- 176 • **DNA methylation** : Variant-driven changes in DNA methylation patterns modulate gene177 environment interactions and influence diverse developmental and disease phenotypes. To test the 178 model’s ability to predict variant effects on DNA methylation, we utilized methylation quantitative 179 trait loci (meQTL) data from the GRASP database [36]. 

- 180 

## _**2. Population-Level Variation**_ 

- 181 We next evaluated BioFM’s ability to capture population-level insights. Specifically, we considered 182 two tasks: 

- 183 • **Local ancestry classification** : Understanding how genetic variants collectively encode ancestral 184 backgrounds informs studies of population structure, evolutionary biology, and disease suscep185 tibility. From the mechanistic perspective, local ancestry classification tests sensitiviy of GFM 186 representations to small changes in long sequences. To evaluate this capability, we used genomic 187 segments labeled by five major superpopulations from the 1000 Genomes Project [14]. 

- 188 • **Common vs synthetic variants** : This task evaluates the model’s ability to recognize biologically 189 conserved genomic contexts characteristic of authentic common variants. We randomly sampled 190 100K common variants (MAF _>_ 0.05) from GnomAD [15] and paired each with a synthetic control 191 (”rare”) variant generated by randomly substituting a nucleotide within a ±16-nucleotide local 192 context window. 

- 193 

## _**Benchmarking Protocol and Model Evaluation**_ 

- 194 We developed a standardized assessment protocol to fairly evaluate different model architectures 195 across all tasks. For each variant, we use its DNA context up to the maximum length supported by 

6 

bioRxiv preprint doi: https://doi.org/10.1101/2025.03.27.645711; this version posted November 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

- 196 the model, capped at 12K nucleotides. This limit was set because only HyenaDNA and Caduceus can 197 process longer sequences, but their performance plateaus beyond this context length. Our evaluation 198 approach differs slightly between encoder and decoder-only architectures to exploit their respective 199 strengths. For encoder models, we center the variant within its context, using equal length of sequence 200 information from both upstream and downstream regions. For decoder-only models, namely BioFM 201 and HyenaDNA, we extract embeddings from both upstream and downstream sequences of equal 202 length (half the evaluation context size each), with the downstream sequence reverse complemented. 203 We generate separate embeddings for reference and mutated sequences, average the upstream and 204 downstream embeddings for each, then concatenate the averaged reference and mutated vectors to 205 create the final variant representation. Refer Section A.4 for complete implementation details. The 206 final variant embeddings serve as inputs to a linear classifier. We avoid more complex nonlinear 207 methods or full fine-tuning, as these could obscure differences in embedding quality and require 208 extensive hyperparameter tuning for each model. 

- 209 We evaluated six GFMs—Evo2-7B-Base, Evo2-1B-Base, NT-500M-v2-MS, NT-500M-1000G, 210 HyenaDNA, Caduceus—on the Variant Benchmark. We selected models with different sizes, amount 211 of compute spent ranging from 100x to 0.01x of BioFM ( Figure 1e), context length from 6144 to 212 1M tokens. Performance for all of them is shown in Figure 2a. Additionally, we included GENA-LM, 213 DNABERTv2, and a supervised convolutional neural network (CNN) with 120K parameters as a 214 baseline, trained separately for each task and fold. Results for all models are shown in Figure A2. 215 BioFM consistently generated superior representations for variant effects prediction (overall 216 _AUROC_ = 0 _._ 780) relative to second-best NT-500M-v2-MS ( _AUROC_ = 0 _._ 727), despite nearly half 217 the parameter count Figure 2a. BioFM was able to outperform Evo2-7B which used approximately 218 100x more compute during pretraining on five out of eight tasks. Notably, BioFM significantly outper219 formed NT-500M-1000G, highlighting limitations of fixed-length k-mer tokenization for variant-rich 220 data. BioFM achieved the highest performance across six of eight tasks, with significant advantages 221 particularly in distinguishing common versus rare variants ( _AUROC_ = 0 _._ 746 vs. 0 _._ 69) and expres222 sion prediction ( _AUROC_ = 0 _._ 786 vs. 0 _._ 74). Importantly, we do not claim that BioFM outperforms 223 CADD, AlphaMissense, or GPN-MSA on pathogenicity prediction Figure 2b tasks, however no GFM 224 was able to do that in our evaluations. 

## 225 

## _**Context Length Utilization and Embedding Quality**_ 

- 226 In general, transformer based GFMs are known to struggle to fully utilize their context windows [37]. 227 To investigate how feature extraction is affected by context length, we evaluated model performance 228 using variant contexts ranging from 1K to 12K nucleotides (Figure 2c). 

- 229 BioFM demonstrates strong performance even with a 1K-nucleotide context, significantly outper230 forming NT-500M-v2-MS across all tasks, including coding pathogenicity. However, NT-500M-v2-MS 231 scales slightly better for pathogenicity tasks. For expression and rare variants prediction, BioFM’s 232 performance does not saturate, suggesting potential benefits from models with even longer context 233 windows. BioFM effectively utilizes its full 6K-nucleotide window (6K in forward strand and 6K in 234 reverse strand). By contrast, Caduceus, despite being designed for long contexts, plateaued around 235 3K nucleotides across all tasks. Based on these findings, we limited evaluation contexts to a maximum 236 of 12K nucleotides. Surprisingly, the performance of larger models such as Evo2-1B and Evo2-7B 237 decays after 1K nucleotides for four out of six tasks. This is likely due to their mean pooling strategy 238 for extracting features. The detailed discussion of Evo2 evaluation protocol is in Methods. Across all 239 context lengths, BioFM was the only model consistently ranking among the top two performers. 

240 

## _**Direct Comparison with Specialized Genomic Models**_ 

- 241 Next, we compared BioFM to strong supervised baselines: Enformer for expression and tissue-specific 242 eQTL prediction and Splice Transformer for sQTL prediction. Since both models generate tissue- or 243 cell type-specific predictions, and their prediction tracks do not always match with tracks in our data, 244 we extracted their sequence embeddings for downstream linear probing to ensure a fair comparison. 245 As shown in Figure 2f, BioFM matches Enformer’s performance on expression prediction when both 246 models use 12K context, making it the first ever GFM to do so. Next, we finetuned BioFM with 247 parameter-efficient LoRA on expression prediction dataset and compared it with Enformer using 248 98K context (Figure 2f). BioFM significantly outperformed Enformer, median _AUROC_ = 0 _._ 812 vs 249 _AUROC_ = 0 _._ 782 ( _p_ = 0 _._ 002 subsection A.5). BioFM with linear probing also outperforms Enformer 250 on eQTL dataset from Borzoi [23], _AUROC_ = 0 _._ 697 vs _AUROC_ = 0 _._ 674 (Figure 2d). Moreover, 

7 

bioRxiv preprint doi: https://doi.org/10.1101/2025.03.27.645711; this version posted November 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

251 BioFM is significantly better than Splice Transformer for sQTL prediction (Figure 2e), achieving 252 median tissue _AUROC_ = 0 _._ 676 compared to _AUROC_ = 0 _._ 629 of Splice Transformer. Analyzing 253 tissue-cluster-specific performance (Figure 2e) reveals that BioFM consistently performs better across 254 all tissue clusters. However, BioFM is not able to outperform CADD on noncoding pathogenicity 255 prediction, albeit it is better than other GFMs (Figure 2b). 

256 

## _**Computational Efficiency and Generalization Compared to Large Models**_ 

257 For many models, the likelihood of a nucleotide at a given position is correlated with its pathogenicity. 258 To evaluate the zero-shot performance of BioFM, we compared it with Evo2-7B [10], which was 259 trained on 3T nucleotide tokens spanning all domains of life. We restricted the context size to 1K 260 nucleotides, as Evo2 models exhibit reduced performance at longer sequences, a trend observed in 261 our experiments (Figure 2c) and also reported in the original Evo2 paper [10]. 

262 On pathogenicity prediction tasks, Evo2-7B achieved higher accuracy, but it performed worse on 263 the Common & Rare classification task. In contrast, BioFM produced competitive results while being 264 approximately two orders of magnitude more compute-efficient in generating variant representations 265 (Figure 2a). This efficiency stems from its use of variant tokens and annotations, which allow the 266 model to encode variation explicitly rather than relying solely on scale. The performance boost on the 267 Common & Rare task can be attributed to both the incorporation of variant tokens, as demonstrated 268 in our ablation studies (Figure 5a), and training on 1000G data. Importantly, this task is particularly 269 challenging because common and rare variants were deliberately chosen to be in close proximity 270 within small genomic regions, requiring models to be sensitive to subtle, local nucleotide frequency 271 shifts. 

272 Further, authors of NT and Evo2 [3, 10] have shown that optimal performance on down273 stream tasks typically requires selecting variant representations from intermediate layers, a process 274 involving computationally expensive layer-wise evaluations. To determine whether BioFM similarly 275 requires intermediate-layer selection, we compared the performance of variant representations from 276 BioFM’s intermediate layers to those from its last layer (Figure A1). Our analysis demonstrates that 277 BioFM’s last-layer embeddings are consistently superior or equivalent to intermediate-layer embed278 dings across tasks. Thus, last-layer embeddings in BioFM serve as universally effective representations 279 for downstream applications, avoiding the computational overhead of per-task layer selection. 

- 280 In conclusion, these findings establish BioFM as a meaningful advance in genomic modeling - it is 281 currently the only genomic foundation model that demonstrates practical utility for both variant 282 expression and splicing effects, matching or exceeding the performance of specialized models designed 283 specifically for these tasks. 

284 

## **BioFM Performs Well on GLRB, Dart, Trait Gym Benchmarks** 

- 285 We evaluated BioFM on three additional benchmarks: the Genomic Long-Range Benchmark 286 (GLRB) [29], Dart-Eval [31], and Trait Gym [30]. GLRB includes noncoding pathogenicity, expres287 sion, and OMIM-versus-common variant prediction tasks, though its datasets were preprocessed 288 and filtered differently from those in our Variant Benchmark. Dart focuses on dsQTLs in African 289 and caQTLs in Yoruba populations, representing molecular phenotypes not covered in Variant 290 Benchmark. Trait Gym assesses the detection of variants influencing Mendelian and complex traits, 291 simulating GWAS-style inference. 

- 292 BioFM outperforms NT-500M-v2-MS and other models on GLRB ( _AUROC_ = 0 _._ 793), despite 

- 293 NT-500M-v2-MS being finetuned for extended context lengths (12K to 66K nucleotides, Figure 3a). 294 This suggests that inductive biases introduced through BioToken are more effective than finetuning 295 or context extension alone, and that GLRB tasks may not strongly depend on long-range interactions. 296 On Dart, BioFM performs significantly better on Yoruba caQTLs, though not on the more diverse 297 African dsQTL dataset (Figure 3c), likely reflecting both the explicit use of variant tokens and the 298 presence of two Yoruba samples in pretraining (NA19258, NA18930). On TraitGym, BioFM shows 299 strong performance in identifying variants underlying Mendelian traits (Figure 3d), likely reflecting 300 the model’s ability to leverage biological annotations and variant-aware tokenization. 

- 301 Overall, across GLRB, Dart, and Trait Gym, BioFM outperforms both longer-context models such 302 as Caduceus and substantially larger models such as Evo2-7B, underscoring the value of variant-aware 303 tokenization and genomic pretraining. 

8 

bioRxiv preprint doi: https://doi.org/10.1101/2025.03.27.645711; this version posted November 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

**==> picture [435 x 340] intentionally omitted <==**

**----- Start of picture text -----**<br>
1.0<br>Caduceus<br>0.9 DNABERTv2<br>1.0 HyenaDNA<br>BioFM 0.81 0.74 0.83 0.793 GENALM<br>0.9 0.8 NT-500M-v2-MS<br>NT-500M-v2-MS 0.72 0.74 0.78 0.746 BioFM<br>0.8 0.7<br>DNABERTv2 0.67 0.72 0.73 0.706<br>0.7 0.6<br>Caduceus 0.54 0.70 0.73 0.657<br>0.6<br>0.5<br>HyenaDNA 0.51 0.71 0.56 0.593<br>0.5<br>0.6AUC 0.8 0.4<br>Task<br>(a) Genomics Long-Range Benchmark (b) GUE MCC performance on unannotated data<br>0.85 0.40<br>Evo2-1B Evo2-1B<br>0.80 0.35<br>Evo2-7B Evo2-7B<br>0.75 Caduceus 0.30 Caduceus<br>NT-500M-v2-MS 0.25 NT-500M-v2-MS<br>0.70<br>BioFM 0.20 BioFM<br>0.65<br>0.15<br>0.60 0.10<br>0.55 0.05<br>0.50 0.00<br>(c) Dart Benchmark (d) Trait Gym Benchmark<br>Expression<br>OMIM PathogenicityClinVar Pathogenicity Human TF Promoters<br>Epigenetic Marks Core Promoters<br>African caQTLs Yoruba caQTLs Mendelian traits Complex traits<br>Model<br>MCC (Higher is Better)<br>AUROC (Higher is Better) AUPRC (Higher is Better)<br>**----- End of picture text -----**<br>


**Fig. 3** : BioFM substantially improves predictive accuracy on genomic long-range benchmarks (GLRB). Without access to BioToken, in an evaluation of worst-case performance, it achieves competitive results across genomic functional annotations in the Genomic Understanding Evaluation (GUE). **a)** On GLRB, BioFM outperforms previous GFMs that required extensive fine-tuning [29] and longer genomic contexts, demonstrating more efficient usage of short- and medium-size context. We used the same test set as [29]. Results for all models except BioFM were obtained from [29], BioFM was evaluated with linear probing, other models were finetuned. **b)** Comprehensive performance evaluation on the GUE benchmark reveals BioFM consistently excels in functional genomic annotations even when specialized tokens are excluded, highlighting its generalization ability and understanding of of intrinsic genomic regulatory features. Every model underwent full finetuning with the same hyperparameter tuning budget. Detailed performance metrics are provided in Appendix, Table A5. **c)** BioFM outperforms all models on Yoruba caQTLs and is competitive on African caQTLs. We used linear probing for every model, context length is 12K except Evo2-1B and Evo2-7B, where we set it to 1K. **d)** BioFM outperforms all models on Mendelian traits task and is second-best on Complex trats task. Metric is AUPRC, following [30]. We performed all evaluations on our codebase, matching the scheme from [30] as closely as possible. 

304 

## **BioFM Captures Broad Functional Genomic Signals** 

- 305 To assess BioFM’s general applicability as a foundation model, especially in scenarios where anno306 tations are not available (and therefore annotation tokens are not included as part of the input), we 307 evaluated its performance on the Genomic Understanding Evaluation (GUE) benchmark [34]. GUE 

- 308 benchmark encompasses human-centric genomic tasks, including prediction of epigenetic modifica- 

- 309 tions, transcription factor binding sites, and promoter region characteristics, structured as binary 

- 310 region classification problems analogous to those in the NT benchmark [3]. Notably, these evalua311 tions were conducted without BioFM’s specialized features (BioToken’s annotation tokens, variant 

- 312 tokens were not used, reverse complement augmentations was omitted), resulting in a lower-bound 313 result for BioFM. 

9 

bioRxiv preprint doi: https://doi.org/10.1101/2025.03.27.645711; this version posted November 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

**==> picture [435 x 119] intentionally omitted <==**

**----- Start of picture text -----**<br>
0.40 Generated TATA MCC 0.25 Epoch 0 0.25 Epoch 5 0.25 Epoch 10<br>Wildtype<br>0.35 0.2 0.2 0.2 Generated<br>0.15 0.15 0.15<br>0.30<br>0.1 0.1 0.1<br>0.25<br>0.05 0.05 0.05<br>0.20 0 1 2 3 4 5 6 7 8 9 10 0 0 0<br>Epoch<br>(a) TATA MCC dynamics (b) Change of 2-mer distribution during training<br>Frequency Frequency Frequency<br>MCC (Higher is Better)<br>AAACAGATCACCCGCTGAGCGGGTTATCTGTT AAACAGATCACCCGCTGAGCGGGTTATCTGTT AAACAGATCACCCGCTGAGCGGGTTATCTGTT<br>**----- End of picture text -----**<br>


**Fig. 4** : BioFM effectively generates biologically plausible synthetic promoter sequences, progressively aligning with naturally occurring promoter features through fine-tuning. **a)** MCC tracking of TATA prediction accuracy across 10 training epochs. Performance is evaluated based on the model’s ability to correctly generate TATA-box-containing promoters for genes naturally possessing wildtype TATAbox promoters (true positives) while avoiding incorrect TATA-box insertions in naturally non-TATA promoters (false positives). **b)** Comparative analysis of 2-mer frequency distributions between generated and wildtype promoter sequences, demonstrating progressive convergence of synthetic promoter sequence composition toward natural distributions during the finetuning process. 

314 BioFM demonstrated consistently strong performance across all task categories within the GUE 315 benchmark, ranking second overall. It was surpassed only by DNABERTv2 on epigenetic mark 316 and transcription factor binding predictions, and by NT-500M-v2-MS on promoter-specific tasks. 317 Nonetheless, BioFM consistently outperformed competing models such as HyenaDNA, Caduceus, and 318 GENA-LM across all evaluated categories. Further, despite having nearly half the parameter count 319 and lacking domain-specific adaptations, BioFM surpassed NT-500M-v2-MS on epigenetic mark and 320 transcription factor binding tasks. These results demonstrate that BioFM remains a useful model 321 even in applications where it doesn’t fully utilize its strengths. 

322 

## **Instruction-Tuning Enables BioFM to Generate Regulatory Sequences** 

323 The generation of synthetic promoters represents a strong test for evaluating BioFM’ generative 324 capabilities. The ability to design synthetic promoters can enable precise control over transcriptional 325 activity, with applications in optimizing gene expression for research and therapeutic interven326 tions [38, 39]. As promoters are typically located upstream of the corresponding gene sequence, 327 BioFM requires fine-tuning to generate them effectively. Applying the ideas of instruction tuning 328 used in training language models for this task, we prompt model with a gene sequence and a special 329 token _[′] P[′]_ after it, creating instruction set of _⟨_ `DNA sequence` _⟩⟨_ `Task-identifier token` _⟩⟨_ `Output` _⟩_ . 330 Training was done using instruction-answer pair of genes-promoters set and testing on a held-out 331 set. Promoter sequences were drawn from the EPDNew dataset [40] 

332 We systematically validated BioFM-generated promoters using three independent biological cri333 teria: (1) compositional similarity to natural promoter sequences, and (2) accurate modeling of 334 biologically significant promoter types (TATA versus non-TATA). 

335 First, we assessed compositional similarity by analyzing k-mer distributions of generated promoter 336 sequences. We found that after 10 epochs of fine-tuning, BioFM-generated promoters successfully 337 captured the k-mer distributions of wildtype promoters, indicating convergence toward biologically 338 realistic promoter compositions (Figure 4b). 

- 338 

339 Second, we measured BioFM’s ability to model biologically significant promoter types accurately. 340 Notably, the Matthews Correlation Coefficient (MCC) for predicting TATA-containing promoters 341 was 0.28 after fine-tuning (Figure 4a), confirming the model’s capability in discriminating genes more 342 likely to possess TATA promoters. Interestingly, we observed an early training phenomenon where 343 the TATA MCC peaked higher (approximately 0.38 within the first two epochs), coinciding with the 344 generation of promoter sequences enriched in CC and GG dinucleotides compared to the wildtype 

- 345 distribution. This suggests an initial overfitting to easily identifiable motifs, which was subsequently 346 refined toward wildtype distribution. 

- 347 Collectively, these evaluations indicate that BioFM effectively internalizes the relationships 

- 348 between genes and promoters, applying this understanding to generate biologically plausible synthetic 349 promoters for previously unseen genes. 

10 

bioRxiv preprint doi: https://doi.org/10.1101/2025.03.27.645711; this version posted November 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

350 **Ablation, Scaling, Representation Analysis, and Attention Specialization** 

351 We assessed the contributions of BioToken and genomic variance data to BioFM’s performance 352 by performing systematic ablation experiments, embedding analyses, and evaluations of sample 353 efficiency. 

354 First, we quantified the impact of BioToken and genetic diversity through ablation experiments, 355 where we ablated the variant and annotation tokens (Figure 5a). We established baseline comparisons 356 by training a nucleotide-only model (ACGT-265M) on the same subset from 1000 Genomes data, 357 without any specialized tokens. Then, we assessed the specific impact of annotation tokens by training 358 an intermediate model that included variant tokens but excluded annotations. Additionally, during 359 evaluation, we selectively removed annotation and/or variant tokens from test sequences to quantify 360 their effect on model’s performance. 

361 Next, we investigated the structure of variant representations learned by BioFM using UMAP 362 embeddings derived from pathogenicity benchmark datasets (Figure 5b). This embedding analysis 363 revealed progressive differentiation of variants in deeper model layers. While initial layers showed no 364 biologically coherent separation, the final layer clearly distinguished coding from noncoding variants, 365 with further sub-structuring between exonic and intronic variants. This aligns well with biological 366 intuition, as coding variants primarily affect protein structure and function, whereas noncoding 367 variants are predominantly involved in splicing and regulatory mechanisms. 

368 We also evaluated BioFM’s ability to utilize large-scale pretraining well by analyzing its sample 369 efficiency with linear probing on variant benchmark tasks. We expected the downstream task per370 formance differences to be larger when the number of finetuning samples is low. In agreement with 371 this hypothesis, we observed that the difference between undertrained (8.6B, 17.2B) and trained 372 models (68.7B, 103.1B) is particularly pronounced when the number of finetuning samples is low 373 (Figure 5c). The difference reduces when we increase number of fine-tuning samples for linear prob374 ing. This observation illustrates that there is a clear benefit to scaling training data size, with the 375 law of diminishing returns eventually becoming apparent. 

376 Lastly, we probed BioFM’s internal attention patterns to explore how biologically-informed anno377 tations and variant tokens affect representation learning at a mechanistic level (Figure 5d). We 378 hypothesized that specific attention heads may be specializing in processing annotation and variant 379 tokens based on inherent sequence differences between coding and noncoding regions. This expecta380 tion aligns with the biological observation that the probability distribution of DNA k-mers differs 381 between coding and noncoding regions–coding regions exhibit constrained sequence variation, while 382 noncoding regions often contain repetitive elements. Attention mechanisms should thus help the 383 model distinguish between these contexts by learning distinct probability distribution patterns. 384 To test this hypothesis, we selected a 64-base sequence that includes a short exon sequence 385 in the middle, flanked by _⟨_ `start` ~~`e`~~ `xon` _⟩_ and _⟨_ `end exon` _⟩_ tokens, with a variant token at the end. 386 Visualization of attention maps for this sequence revealed distinct patterns among attention heads 387 (Figure 5d). Some attention heads were dedicated to annotation tokens, while others focused on 388 sequence start and variant tokens, potentially aiding in the recognition of contextual boundaries 389 and mutation sites. Certain other attention heads exhibited periodic patterns, which may reflect 390 the repetitive structure of noncoding regions, often associated with regulatory or structural genomic 391 elements. Additionally, some attention heads segregated exonic and intronic regions, indicating a 392 learned distinction between protein-coding and noncoding sequences. These findings indicate that 393 the model recognizes biologically meaningful sequence features, offering insights into how BioToken 394 benefits BioFM in encoding genomic information. 

## 395 

## **Discussion and Conclusion** 

- 396 In this work, we introduced BioToken, a biologically-informed tokenization framework designed to 397 improve the computational representation of genomic sequences and their variants. Using BioToken, 398 we developed BioFM, a foundation model that achieves superior performance across a wide spectrum 399 of downstream tasks. Unlike conventional genomic foundation models, BioFM explicitly encodes bio400 logical structures and variants into its token representations, enabling it to surpass existing GFMs 401 of comparable size and even much larger models such as Evo2 7B across several tasks. Most sig402 nificantly, BioFM matches or exceeds specialized models like Enformer and SpliceTransformer on 403 their respective domain-specific benchmarks, bridging the longstanding gap between general-purpose 

- 404 genomic models and task-specific architectures. This makes BioFM the first GFM with a capability 

11 

bioRxiv preprint doi: https://doi.org/10.1101/2025.03.27.645711; this version posted November 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

**==> picture [435 x 378] intentionally omitted <==**

**----- Start of picture text -----**<br>
Coding Pathogenicity Common & Rare Expression Layer 1 Layer 8<br>BioFM - Full<br>w/o Variant Tokens (Test) 2 2 10 10<br>w/o Annotations (Test) 5<br>only ACGT Tokens (Train & Test) 0 0 0<br>-10% -5% 0% -10% -5% 0% -10% -5% 0% 0<br>Relative AUC Change Relative AUC Change Relative AUC Change 10 0 20 0 10<br>Noncoding Pathogenicity eQTL meQTL Last Layer<br>BioFM - Full 10<br>w/o Variant Tokens (Test) 2 2 5 Coding VariantExon Variant<br>w/o Annotations (Test) Intron Variant<br>0<br>only ACGT Tokens (Train & Test) 0 0 Noncoding Variant<br>-10% -5% 0% -10% -5% 0% -10% -5% 0% 5<br>Relative AUC Change Relative AUC Change Relative AUC Change 0 10 20<br>(a) BioFM Ablations (b) UMAP embeddings<br>Eval Performance by #Pretraining Tokens<br>0.80<br>Annotations Start/Variant<br>#Pretraining Tokens 1.0<br>8.6B start_exon 0.8<br>0.78<br>17.2B 0.6<br>34.4B<br>0.4<br>0.76 68.7B<br>103.1B 0.2<br>end_exon<br>0.0<br>0.74 Periodic Coding/Noncoding 1.0<br>start_exon 0.8<br>0.72<br>0.6<br>0.4<br>0.70 0.2<br>end_exon<br>0.0<br>0.68<br>512 1024 2048 4096 8192 16384<br>#Finetuning Samples Key Key<br>(c) Evaluation linear probing sample efficiency (d) Emergence of specialized attention heads<br>start_exon end_exon start_exon end_exon<br>Query<br>Attention Score<br>Query<br>Mean AUROC (Higher is Better) Attention Score<br>**----- End of picture text -----**<br>


**Fig. 5** : Detailed analysis shows that biologically-informed tokenization using BioToken in BioFM significantly enhances genomic modeling accuracy and computational efficiency. **a)** Ablation experiments clearly demonstrate that both annotation and variant-specific tokens in BioToken significantly contribute to improved genomic representation quality, with pronounced impacts on coding pathogenicity and splicing variant prediction. We removed annotations and variant tokens from test sequences and tested the original BioFM on them. Additionally, we trained a version of BioFM without annotation tokens and another version without annotation and variant tokens. Error bars are 2 standard deviations wide, centered on the mean. **b)** UMAP embeddings illustrate progressive differentiation of variant types through model layers, indicating BioFM effectively learns biologically meaningful distinctions such as coding versus noncoding variants. **c)** Evaluation of linear probing efficiency highlights BioFM’s sample efficiency and scalability, benefiting significantly from increased genomic training data while achieving superior downstream performance. **d)** Visualization of attention maps provides mechanistic insight into specialized attention heads, clearly demonstrating BioFM’s ability to selectively attend to biologically significant genomic annotations and regions, further validating the functional interpretability and efficacy of the BioToken strategy. 

405 to model variant effects across the central dogma. We also showed that BioFM is competitive on 406 region classification tasks and is able to generate promoters given a gene sequence. 

> 407 The core innovation of BioFM stems from a fundamental shift in how genomic data is repre408 sented in machine learning models. Traditional approaches typically model DNA sequences as linear 409 nucleotide strings devoid of biological context. BioToken corrects this limitation by encoding genomic 410 variants (including SNVs, insertions, and deletions) and region annotations (such as exons, introns, 411 transcripts, and coding regions) directly into specialized tokens. Our comprehensive ablation stud412 ies confirm that integrating these biologically meaningful annotations is the primary factor driving 413 BioFM’s enhanced predictive performance. 

12 

bioRxiv preprint doi: https://doi.org/10.1101/2025.03.27.645711; this version posted November 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

- 414 A key strength of the BioToken framework is its modularity and extensibility. While our current 415 implementation focuses on SNVs and basic genomic annotations, the framework can be readily 416 extended to incorporate additional biological contexts. Future iterations could include tokens for 417 chromatin 3D structure, methylation rates, histone modifications, or even cell- and tissue-type specific 418 annotations. Another direction is to add information from single-cell foundational models [41–44] in 419 special tokens similar to multimodal LLMs [45]. This extensibility ensures that BioToken can evolve 420 alongside our growing understanding of genomic function and structure. 

- 421 Another significant contribution of BioToken is its demonstration that encoding intrinsic bio422 logical biases directly into model inputs can dramatically improve computational efficiency without 423 sacrificing performance. By providing the model with structured, biologically meaningful tokens, this 424 method reduces the model’s reliance on implicit learning of genomic patterns, significantly boosting 425 computational efficiency. BioFM achieved its results using only 333 billion training tokens compared 426 to trillions of tokens used to train other models [3, 10]. Another relevant finding was that BioFM 427 does not require the expensive task-specific layer-wise search for best representation, as the last-layer 428 embedding from BioFM leads to superior or equivalent performance on downstream tasks compared 429 to the intermediate layers. Together, these results make genome foundation modeling more accessible 430 for the community. 

- 431 Moreover, the principles underlying BioToken are not limited to DNA sequences. The same 432 approach can be adapted for protein language models by augmenting traditional amino acid tok433 enizers with domain annotations and variant tokens. This could significantly enhance our ability to 434 model protein structure-function relationships and predict the functional consequences of amino acid 435 substitutions. The potential applications extend to multi-modal models that integrate DNA, RNA, 436 and protein data within a unified representation framework. 

- 437 While our results are promising, several limitations merit consideration. First, the current imple438 mentation of BioToken and BioFM relies on high-quality annotations and variant data, which may 439 not be equally available across all organisms. Application to non-model organisms or species with 440 limited genomic resources would require adaptation and potentially alternative approaches to annota441 tion. Second, the scaling properties of our model with increased variant data remains open for future 442 works. While we trained on data from 50 individuals from the 1000 Genomes project, extending to 443 the full scale of this dataset (nearly 3200 whole genomes) or biobank-scale data [46] could provide 444 significant gains with a proportional increase in the model size. Third, we recognize that annota445 tion tokens may introduce systematic biases during evaluation. For example, eQTLs and sQTLs are, 446 on average, closer to transcript or exon boundaries than negative controls. To address this, we con447 ducted experiments with distance-matched negative controls and found that performance decreased 448 across all models, yet BioFM consistently maintained the strongest results (Figure 2g). Furthermore, 449 several of our tasks incorporate such disntance-matched negative controls by design. The overarch450 ing premise of large-scale foundational pretraining, as outlined in Evo2 [10], is that models should 451 eventually internalize the structure of genes, exons, and coding regions. From this perspective, pro452 viding accurate annotation tokens offers a more efficient alternative to forcing the model to learn 453 these features indirectly. At the same time, our findings suggest that incorporating available genomic 454 annotations into sequence-based models may facilitate more effective learning and prioritization of 455 relevant features, although the extent of this benefit warrants further investigation. 

- 456 In conclusion, BioToken and BioFM represent a meaningful advance in genomic modeling, pro457 viding a robust and extendable framework for modeling the complex relationships between genetic 458 variation and molecular phenotypes. This work establishes a new paradigm for genomic foundation 459 models that prioritizes biological context and computational efficiency, offering a promising path 460 forward for the field of computational genomics and its applications in precision medicine. 

461 

- 462 

## **Code and Model Availability** 

   - BioFM model is available on Hugging Face: https://huggingface.co/m42-health/BioFM-265M 

- 463 • Python package for inference and embedding extraction is available on GitHub: https://github. 464 com/m42-health/biofm-eval/ 

- 465 • Variant benchmark is available on Hugging Face: https://huggingface.co/datasets/m42-health/ 466 variant-benchmark 

- 467 • The training code is adapted from Meta’s llama-cookbook: https://github.com/meta-llama/ 468 llama-cookbook 

13 

bioRxiv preprint doi: https://doi.org/10.1101/2025.03.27.645711; this version posted November 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

## 469 

## **Data Availability** 

- 470 • The BioFM pre-training sequences were obtained from publicly available resources. The 1000 471 Genome Project sequences were obtained form https://ftp.1000genomes.ebi.ac.uk/vol1/ftp/data 472 collections/1000G ~~2~~ 504 ~~h~~ igh ~~c~~ overage, and the human reference genome from https://www.ncbi. 473 nlm.nih.gov/datasets/genome/GCF ~~0~~ 00001405.26/. 

- 474 • Gene annotations were obtained form GENCODE, https://www.gencodegenes.org/human/ 475 release ~~3~~ 8.html. 

475 

- 476 • The process of creating variant benchmark and the processed data is made available on Hugging 477 Face: https://huggingface.co/datasets/m42-health/variant-benchmark which encompasses tasks 478 like coding and non-coding pathogenicity assessment, expression effect prediction, alternative 479 splicing, DNA methylation, ancestry classification, and common vs. rare variant prediction. 

- 480 • Genomic long range range benchmark is collected from https://huggingface.co/datasets/ 481 InstaDeepAI/genomics-long-range-benchmark. 

- 482 • GUE benchmarks are prepared using the official GitHub repo from authors: https://github.com/ 483 ML-Bioinfo-CEITEC/genomic ~~b~~ enchmarks. 

- 483 

- 484 • The data used for regulatory sequence analysis is collected from https://epd.expasy.org/epd. 

14 

bioRxiv preprint doi: https://doi.org/10.1101/2025.03.27.645711; this version posted November 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

## 485 **Appendix A Methods** 

486 

- 487 

## **A.1 Data** 

## **A.1.1 Pretraining Dataset** 

- 488 We utilized whole genome sequencing (WGS) data from the 1000 Genomes Project [14] as the 489 pretraining dataset. From the total pool of 3,202 available samples, we selected a subset of 50 indi490 viduals. This subset was balanced across the five superpopulations defined in the 1000 Genomes 491 dataset, with 10 individuals randomly chosen from each superpopulation. The list of individuals is 492 in table Table A1. We used Phase 3 WGS data in HG38 assembly. Variants are phased as described 493 in [14]. 

- 494 During training, we generated input sequences by sampling genomic regions of 6,144 nucleotides 495 in length. To increase data diversity and ensure overlap between sequences, we introduced a sliding 496 window approach with an overlap of 1,000 nucleotides between consecutive regions. Additionally, for 497 each sequence, we applied a random start shift uniformly sampled between 0 and 1,000 nucleotides 498 to further vary the input segments. As data is phased, each time we randomly selected one of two 499 haplotypes. 

- 500 We excluded any 6,144-nucleotide region in which more than 50% of the bases were unknown 501 (i.e., represented by ’N’) in the human reference genome, to ensure data quality. For the remaining 502 sequences, we introduced sample-specific genetic variation. Specifically, for each selected region, we 503 randomly chose one of the 50 individuals and applied all of their corresponding single nucleotide 504 variants (SNVs) and insertions or deletions (indels) that mapped to that region. This process was 505 expected to yield a mutated sequence reflecting real human genetic diversity. The training process 506 covers each region for each individual exactly twice. The total number of regions is 542,688, each of 507 them is seen by the model 100 times, yielding total number of tokens equal to 333B. 

- 508 To standardize input length for the model, each mutated sequence was truncated or padded to 509 exactly 6,144 tokens. We further applied reverse complement augmentation with a probability of 510 50% for each region. When reverse complementing, transcript, exon, and coding sequence boundary 511 annotations were flipped only if the original strand corresponded to the forward strand; otherwise, 512 they were left unchanged to preserve correct strand-specific annotation. Pretraining was performed 513 using data from autosomes (chromosomes 1 to 22) and the X chromosome. 

|AFR|EUR|SAS|EAS|AMR|
|---|---|---|---|---|
|NA19835<br>HG03571<br>NA19258<br>HG03055<br>NA18930<br>NA19320<br>NA19035<br>HG02307<br>HG03086<br>NA19379|NA20506<br>HG00251<br>HG01707<br>HG00365<br>NA12872<br>NA12812<br>HG00159<br>HG00272<br>NA12275<br>HG01771|NA20902<br>HG04001<br>HG03899<br>HG03905<br>HG02662<br>HG03703<br>HG04176<br>HG02649<br>HG03885<br>HG03778|HG02040<br>HG01808<br>NA18637<br>HG01858<br>HG01878<br>HG00706<br>HG00472<br>HG01597<br>NA18608<br>HG00694|HG01281<br>HG02312<br>HG00639<br>HG01374<br>HG01950<br>HG01974<br>HG01178<br>HG02285<br>HG02292<br>HG01200|



**Table A1** : 50 samples used for pretraining BioFM 

514 

## **A.1.2 Evaluation Datasets** 

515 **Noncoding Pathogenicity:** This task involves classifying genetic variants located in noncoding 516 regions of the human genome as either pathogenic (disease-causing) or benign (non-disease-causing). 517 We use the BEND benchmark dataset [22], derived from ClinVar [47] and includes single nucleotide 518 polymorphisms (SNPs) annotated with binary pathogenicity labels. Specifically, the dataset com519 prises 295,923 SNPs, of which 21,524 are labeled as pathogenic and 274,399 as benign, resulting in 520 a significant class imbalance ( 5% pathogenic). All variants are mapped to the GRCh38 reference 521 genome. 

522 To construct BEND, the authors first filtered ClinVar (variant summary file dated 2023-07523 02) for single nucleotide variants with at least one-star review status. To isolate noncoding SNPs, 524 they removed variants annotated as coding in ClinVar, and further excluded SNPs located in cod525 ing sequences (CDS), start codons, and stop codons based on GENCODE v43 annotations [48]. 

15 

bioRxiv preprint doi: https://doi.org/10.1101/2025.03.27.645711; this version posted November 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

526 Variants from the mitochondrial genome were also omitted to maintain consistency with prior lit527 erature baselines. Pathogenicity annotations were binarized by combining the ”Likely pathogenic” 528 and ”Pathogenic” categories into a single pathogenic class, and ”Likely benign” and ”Benign” into a 529 single benign class, following [48]. Additionally, the authors applied Ensembl VEP [49] to categorize 530 variants by consequences. The original task from BEND benchmark is designed as a zero-shot clas531 sification task, but in this work, we applied it in a supervised classification setting. Further details 532 on the evaluation procedure are provided in Appendix A.3 

- 533 The current state-of-the-art performance on this benchmark is achieved by CADD v1.7, which 534 reports an AUROC of 0.992 [50]. It is important to note that CADD is an aggregate scoring method 535 that integrates multiple predictive features, some of which may incorporate signals from models 536 trained on ClinVar data. 

537 **Coding Pathogenicity:** The coding pathogenicity prediction task focuses on classifying genetic 538 variants located within coding regions of the genome as either pathogenic (disease-causing) or benign 539 (non-disease-causing). Coding regions are responsible for protein synthesis and are therefore central 540 to understanding disease mechanisms, making this task a critical component of medical genomics 541 and precision medicine. 

542 For this task, we use a dataset derived from the AlphaMissense [26], which filters and curates 543 missense variants from ClinVar (release date: 2022-09-10). Variants were mapped to the canonical 544 transcript, and those labeled as “Benign” or “Likely benign” in ClinVar were treated as benign, 545 while those labeled as “Pathogenic” or “Likely pathogenic” were treated as pathogenic. Variants 546 containing the term “splice” in their annotation were removed (29 variants), as the focus of this task 547 is on missense mutations rather than splicing effects. Following this processing, a total of 100,796 548 missense variants with at least one review star were considered. 

549 The final test dataset consists of 82,872 variants from 7,951 proteins, after removing those used 550 for validation. Of these, 30,884 are pathogenic and 51,988 are benign. This dataset reflects real-world 551 class imbalance but remains significantly more balanced than typical noncoding variant datasets, 552 offering a robust benchmark for model evaluation. Moreover, coding variants are generally better 553 annotated and more frequently subjected to functional validation, which contributes to higher data 554 quality in this task. 

555 Importantly, variants in coding regions frequently lead to missense mutations that directly alter 556 protein structure or function. While traditional tools such as CADD [50] have been widely used 557 for this problem, novel GFM approaches, such as GPN-MSA, are beginning to surpass conventional 558 methods in predictive performance. 

559 In this study, we adopt the test set proposed in the AlphaMissense paper for both model train560 ing and evaluation to assess coding pathogenicity performance. AlphaMissense has AUROC of 0.940. 561 Further details on the evaluation procedure are provided in Appendix A.3. 

562 **eQTL Prediction:** This task involves predicting whether a genetic variant influences gene 563 expression. The ability to predict expression-altering variants has far-reaching implications for under564 standing the genetic basis of traits and diseases. Accurate predictions can guide experimental 565 validation, prioritize variants for functional studies, and inform the development of gene therapies. 

566 The dataset used for this task was adapted from the Borzoi study [23] and consists of tissue-specific 567 VCF files for 41 human tissues (filtered from the original 49 due to too few data samples in 8 tissues), 568 publicly available at https://console.cloud.google.com/storage/browser/borzoi-paper/qtl/eqtl. The 569 balanced dataset comprises a total of 97,922 variants, consisting of half positive eQTLs and an equal 570 number of matched negative controls. The positive set includes variants with a posterior inclusion 571 probability greater than 0.99 following SuSiE fine-mapping [51]. To control for genomic proximity as 572 a confounding factor, negative controls were specifically chosen to match the positive eQTLs in their 573 distance to the transcription start site (TSS), following the procedure detailed in the original study. 574 For the linear probing evaluation on Variant Benchmark, a separate logistic regression model was 575 trained for each fold within each tissue. Performance was evaluated using an 11-fold cross-validation 576 scheme. AUROC was calculated for each fold and subsequently averaged to yield a mean AUROC 577 for each tissue. A final aggregate AUROC and standard deviation were then computed by taking a 578 weighted average of the per-tissue results. 

579 **Expression Prediction:** The dataset for this task was derived from DeepSea [24]. Variants with 580 positive labels were obtained from the GRASP eQTL database [36], lifted over from hg37 to hg38 581 using PyLiftOver (https://pypi.org/project/pyliftover/), and filtered to exclude conversion errors. 

16 

bioRxiv preprint doi: https://doi.org/10.1101/2025.03.27.645711; this version posted November 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

582 To construct a balanced dataset, each positive variant was paired with a randomly selected negative 583 control from the original dataset, resulting in 156,162 variants in total. 

- 584 To further investigate the role of TSS distance to variants, we created two additional datasets 585 corresponding to _<_ 360 bp and _<_ 31 kbp negative control sets, as outlined in Figure 2g. For the _<_ 360 586 bp version, negative controls were restricted to variants within 360 bp of a positive sample, following 587 the evaluation procedure in DeepSea. This subset included 57,457 negative controls, compared to 588 78,081 negatives in the default balanced dataset. For the _<_ 31 kbp version, we combined the _<_ 360 

- 589 bp set with additional negatives within 710 bp, 6.3 kbp, and 31 kbp of positive variants, using the 590 original DeepSea controls. 

- 591 These additional configurations for datasets were designed to test whether BioFM performance 

- 592 relies on variant-TSS distance information encoded by annotation tokens. This process enables a 593 clearer assessment of whether model performance reflects genuine learning of regulatory effects rather 594 than dependence on distance-based signals. 

595 **sQTL Prediction:** The splicing effect prediction task aims to determine whether a genetic variant 596 influences alternative splicing patterns. Evaluation splicing effects is critical for understanding the 597 mechanisms by which variants contribute to diseases, particularly for disorders caused by aberrant 598 RNA processing. Existing methods primarily focus on predicting splicing sites, rather than the direct 599 effects of specific variants on splicing, leaving a gap in accurate variant-level predictions. 

- 600 The dataset for this task was obtained from the Borzoi study [23], comprising tissue-specific VCF 601 files with positive sQTLs and matched negative controls (https://console.cloud.google.com/storage/ 602 browser/borzoi-paper/qtl/sqtl ), following a similar procedure as for the eQTL dataset. In total, 603 43,028 variants were collected. Initial evaluations revealed that several tissue-specific folds contained 604 very few variants, in some cases lacking either positive or negative samples. To address this limitation 605 and ensure robust evaluation, tissues were grouped into broader categories (brain, hematopoietic, 606 digestive, urogenital, adipose, endocrine, and others). Within each cluster, duplicate variants across 607 tissues were removed to avoid redundancy (e.g., overlapping positive sets from multiple brain tis608 sues). Variant counts for each tissue cluster are reported in Table A2. Evaluation was performed by 609 computing AUROC for each fold within a cluster, followed by a weighted average across folds to obtain the final AUROC and standard deviation. 

|Tissue Cluster|Variant Count|
|---|---|
|Brain<br>Hematopoietic<br>Digestive<br>Urogenital<br>Adipose<br>Endocrine<br>Others|2923<br>2281<br>5624<br>2875<br>2657<br>2901<br>4280|



**Table A2** : sQTL statistics 

610 

611 **Ancestry Prediction:** The ancestry prediction task aims to classify individuals into one of five 612 superpopulations based on genomic sequence data. To construct the dataset, we started with the 613 human reference genome (HG38) and generated consensus sequences for each individual in the 1000 614 Genomes Project [14] by applying their corresponding mutations. For each individual, 11 genomic 615 regions were selected, with each region comprising 32,000 nucleotides. These regions are sampled 616 from alternate chromosomes (e.g., chromosomes 1, 3, 5, etc.), and their positions are fixed across 617 all individuals in the dataset. Variability arises exclusively from the individual-specific mutations 618 applied to these regions. 

619 On average, the sequences differ from the reference at approximately 0.5% of positions, corre620 sponding to around 33 variants per sequence. These variants include single nucleotide polymorphisms, 621 insertions, and deletions. To ensure data quality, the selected regions are constrained such that all 622 individuals in the 1000 Genomes dataset are fully represented in each region, i.e., there are no 623 ambiguous or unknown bases, and the regions exhibit sufficient genetic variation across samples. 

624 In the final dataset, the 11 regions are treated as independent samples, and each is assigned a 625 superpopulation label corresponding to the individual from whom it was derived. This design results 626 in a dataset that is 11 times larger than the number of individuals in the original 1000 Genomes 627 dataset. 

17 

bioRxiv preprint doi: https://doi.org/10.1101/2025.03.27.645711; this version posted November 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

- 628 For model training, each 32,000-nucleotide sequence is divided into smaller chunks to accommo629 date model-specific context length limitations (e.g., 6,144 for our BioFM, 8,192 for Evo2-1B-Base, 630 and 12,288 for NT). Embeddings are extracted for each chunk, and a mean pooling operation is 631 applied to obtain a single representation for the entire sequence. These aggregated embeddings are 632 then used as inputs to a linear classifier to predict ancestry. 

- 633 **Common vs Rare Variants Classification:** This task assesses whether model embeddings capture 634 biologically conserved genomic contexts typical of authentic common variants. We randomly sam635 pled 100,000 common variants (Minor Allele Frequency (MAF) _>_ 0.05) from GnomAD [15] and, for 636 each common variant, generated a synthetic negative control by randomly substituting a nucleotide 637 within a ±16-nucleotide local sequence window. The resulting balanced dataset consists of exactly 638 200,000 single-nucleotide variants (SNVs), equally divided between genuine common variants and 639 synthetic controls. 

- 640 Generation of synthetic negative controls in a close proximity to common variants ensures that 641 annotation tokens do not leak the information into the testing set. Moreover, during evaluation stage, 642 both common variants and negative control variants are encoded with a variant token, therefore this 643 task tests models ability to generate different embeddings for common and rare variants. 

- 644 **meQTL Prediction:** This task involves predicting if a genetic variant influences nearby methy645 lation rates. We downloaded meQTL dataset from GRASP [36] which contains 52,418 datapoints. 646 We filtered out duplicates by rsid, lifted variant coordinates to hg38 and obtained 25,496 variants 647 (meQTLs) total. GRASP meQTL dataset itself is a compilation of meQTLs found by many stud648 ies, some of them are verified experimentally, others are fine-mapped. As this dataset contains only 649 positive samples, to create negative controls, we randomly sampled 100,000 common variants (Minor 650 Allele Frequency (MAF) _>_ 0.05) from GnomAD [15], grouped them by chromosome and GC-content 651 percentage with an precision of 1%, and for each meQTL variant we selected a random negative 652 control from the corresponding group with the same chromosome and GC-content percentage. This 653 procedure ensures that positive samples and negative controls are not easily distinguishable by 654 GC-content around variant. 

## 655 **A.2 Modelling** 

|**ID**|**Token**|
|---|---|
|0<br>1<br>2<br>3<br>4<br>5<br>6<br>7<br>8<br>9<br>10<br>11<br>12<br>13<br>14<br>15<br>16<br>17<br>18<br>19<br>20<br>21<br>22|`D`<br>`N`<br>`A`<br>`T`<br>`G`<br>`C`<br>`[CLS]`<br>`[SEP]`<br>`[UNK]`<br>`[PAD]`<br>`[EOS]`<br>`[BOS]`<br>`[SPECIAL]`<br>`ˇA`<br>`ˇT`<br>`ˇG`<br>`ˇC`<br>`[START`<br>~~`C`~~`DS]`<br>`[END`<br>~~`C`~~`DS]`<br>`[START`<br>`TRANSCRIPT]`<br>`[END`<br>~~`T`~~`RANSCRIPT]`<br>`[START`<br>~~`E`~~`XON]`<br>`[END`<br>~~`E`~~`XON]`|



**Table A3** : BioToken Annotation Variant Vocabulary 

18 

bioRxiv preprint doi: https://doi.org/10.1101/2025.03.27.645711; this version posted November 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

## 656 **A.2.1 BioToken** 

- 657 We experiment with three variants of BioToken to explore varying levels of genomic complexity. Each 658 tokenizer incorporates unique aspects of genomic data, enhancing model understanding and perfor659 mance. Figure 1a provides an overview of nucleotide-level points of interest and their integration into 660 tokenization strategies. A brief description of the tokenizers is provided below: 

- 661 **BioToken-Base** : This baseline tokenizer maps each nucleotide (A, T, G, C) to a distinct token. It is 662 commonly used in genomic foundation models [4] and offers a simple yet effective representation that 663 preserves base-level positional information and facilitates preprocessing. However, this character-level 664 encoding treats all genomic positions equivalently, ignoring biological context or inductive biases. 665 Unlike natural languages, DNA sequences convey meaning not through syntactic rules, but through 666 biochemical mechanisms, spatial chromatin structure, and regulatory interactions. As a result, model667 ing the genome purely as linguistic text overlooks its intrinsic organization and biological regularities. 

- 668 **BioToken-Variant:** To capture individual-specific genetic variation, this tokenizer extends the 669 BioToken-Base by incorporating variant information relative to the reference genome. For each indi670 vidual from the Genome1000 dataset, variants within the sampled genomic regions are explicitly 671 identified and encoded. Special symbols—A,[ˇ] T,[ˇ] G,[ˇ] C—are[ˇ] used to represent single nucleotide vari672 ants and insertions. This design enhances the model’s ability to detect and learn from regions of 673 genomic diversity. 

- 674 **BioToken–Annotation-Variant** : Building upon the BioToken-Variant, this approach incorporates 675 additional functional annotations crucial for understanding genomic patterns. Annotations include 676 start and end of coding sequences, transcription regions, and exon regions providing context about 677 regions critical to gene expression. These annotations enable the model to better capture biologically 678 significant patterns. We use the GENCODE annotations version 38 [52]. We retain only CDS, tran679 script, and exon annotations, and remove exact duplicates based on annotation type and start/end 680 coordinates. If two annotations of the same type share the same start position, both are included in 681 sequence (e.g., two consecutive start ~~e~~ xon tokens). It is important for the model to know the extent 

- 682 of alternative splicing of genes. The vocabulary for the annotation variant tokenizer is provided in 683 Table A3. 

## 684 **A.2.2 BioFM** 

- 685 We utilize a decoder-only transformer architecture derived from Mistral [53] as the foundation for 686 our model. The architecture consists of 23 transformer layers with a total of 265M parameters. 687 While we retained the grouped-query attention mechanism from the original Mistral architecture to 688 improve inference efficiency, we disabled the sliding-window attention feature to allow the model to 689 access the full input context without local attention constraints. To accommodate longer genomic 690 sequences, we modified the Rotary Position Embeddings (RoPE) by increasing the _θ_ parameter from 691 10[4] to 10[5] , following established approaches for extending context length in transformer models [33]. 692 This modification enables the model to better handle positional information across extended DNA 693 sequences that are typical in genomic applications. All remaining hyperparameters, including learning 694 rate, batch size, and optimization settings, are detailed in Table A4. 

695 

## **A.3 Evaluation** 

- 696 **Variant Benchmark:** For each task in Variant Benchmark, except ancestry prediction, we divide 697 variants into 11 folds. Each fold has 21 chromosomes as training set and 2 chromosomes as testing 698 set, except fold 0, which has chromosomes 21, 22, and X as testing set. For encoder models, we put 699 variant in the center of context window, construct embeddings of reference sequence and mutated 700 sequence and concatenate them. For decoder-only models, we construct forward mutated sequence 701 which ends with variant, and reverse complement mutated sequence which also ends with variant. 702 Both forward and reverse sequences have length of exactly half of evaluation context size. After that, 703 we average forward and reverse reference sequences, and forward and reverse mutated sequences, 704 and concatenate the resulting two vectors. This approach ensures that each model has access to the 705 exact same amount of context information and also works around the fact that decoder-only models 706 are causal. 

- 707 After obtaining embeddings for each variant, we concatenate them into a feature matrix for a 708 linear regression. We call it linear probing. We decided against full or parameter-efficient finetuning to 

19 

bioRxiv preprint doi: https://doi.org/10.1101/2025.03.27.645711; this version posted November 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

|**Parameter**|**Value**|
|---|---|
|optimizer<br>AdamW<br>max<br>~~l~~earning<br>~~r~~ate<br>7_._2_e −_4<br>min<br>~~l~~earning<br>~~r~~ate<br>3_._2_e −_5<br>weight<br>~~d~~ecay<br>0.1<br>optimizer<br>~~m~~omentum<br>_β_1_, β_2 = 0_._9_,_0_._999<br>batch<br>~~s~~ize<br>64<br>context<br>~~s~~ize<br>6144<br>lr schedule<br>cosine with warmup<br>epochs<br>2<br>initializer<br>~~r~~ange<br>0.03<br>hidden<br>~~s~~ize<br>640<br>n<br>~~l~~ayers<br>23<br>n<br>~~h~~eads<br>32<br>n<br>~~g~~qa<br>8<br>**Table**<br>**A4**:<br>**Hyperparameters**<br>**for**<br>**BioFM 265M.**||



709 mitigate the overfitting effects and effect of many additional degrees of freedom coming from having 710 many hyperparameter combinations to select from. Linear probing of model embeddings also allows 711 us to isolate the quality of obtained representations. We used default settings in a sklearn package, 712 but with number of steps for lbgfs method set to 5000. We report AUROC for each test set in each 713 fold, and then obtain average AUROC for Figure 2a or median AUROC for Figure 1d and **??** . It 714 allows us to get more robust performance estimates for each model. 715 For comparison with Enformer, we use a PyTorch Enformer implementation from EleutherAI 716 github.com/lucidrains/enformer-pytorch. Enformer first compresses each sequence into blocks using 717 convolutions. Following original evaluation approach in [27], we extract three hidden states for blocks 718 centered about variant of interest, average them into one hidden state over sequence dimension and 719 use it for the linear probing. Additionally, we ran an experiment where we used only block with the 720 variant, but results did not change. We evaluated Enformer on expression prediction task from Variant 721 Benchmark using context sizes of 12K, 24K, 48K, and 96K. Performance of Enformer saturated for 722 48K and 96K nucleotides, therefore we did not evaluate it on 192K context. 

723 For comparison with Splice Transformer, we use an official implementation from authors at github. 724 com/ShenLab-Genomics/SpliceTransformer. We always use the maximum available context size of 725 8K nucleotides, centered about variant of interest, extract embeddings for this variant only, and use 726 linear probing on top. 

727 For comparison with Evo2-1B and Evo2-7B-Base models, we use embeddings from layer 19 and 728 layer 24, respectively. We selected these layer indices, because embeddings from last layer performed 729 significantly worse and in [10] these layer embeddings were generally among the best for coding 730 pathogenicity prediction in BRCA1 and BRCA2 tasks. We also use mean pooling for all results 731 shown in Figure 2a. It consistently shows better performance compared to last token pooling. We 732 also evaluated context sizes (sequence length) for both last token pooling and mean pooling from 733 1024 to 8192, and on average, mean pooling with sequence length of 1024 works better. Therefore, to 734 create a maximally favourable conditions for Evo2 set of models, we use specific layer embeddings, 735 mean pooling, and context size of 1024. 

736 **GUE Evaluation:** We use the existing train-validation-test splits on the original GUE dataset 737 for finetuning purposes. For each model, we ran a sweep through 4 values of learning rate and 2 738 values of maximum epochs. The validation dataset is used for model selection, and the test scores 739 corresponding to model with the best validation score is reported. As stated in Vishniakov et al., we 740 find that max-pooling performs better than cls/last token pooling during our initial experiments [18]. 741 Our finetuning configuration is provided in Table A6. 

742 **Dart Evaluation:** We selected two tasks from Dart-Eval benchmark [31], namely African caQTL 743 prediction and Yoruba dsQTL prediction. As original datasets are in HG37 assembly, we lifted them 744 to HG38 assembly and filtered out variants with reference allele mismatch. After liftover, number of 745 variants in African caQTL dataset is 79,026, and number of variants in Yoruba dsQTL dataset is 746 27,373. Prevalence of caQTLs in African dataset is 0.086, and prevalence of Yoruba dsQTLs is 0.02. 

20 

bioRxiv preprint doi: https://doi.org/10.1101/2025.03.27.645711; this version posted November 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

|Metric|Caduceus|HyenaDNA|NT-500m-v2-Multispecies|GenaLM|DNABERTv2|BioFM|
|---|---|---|---|---|---|---|
|EM Mean|0.563|0.497|0.588|0.493|0.648|0.628|
|H3|0.721|0.727|0.765|0.699|0.806|0.773|
|H3K14ac|0.513|0.406|0.565|0.455|0.653|0.604|
|H3K36me3|0.583|0.472|0.632|0.473|0.641|0.640|
|H3K4me1|0.459|0.412|0.552|0.380|0.537|0.537|
|H3K4me2|0.422|0.331|0.381|0.321|0.504|0.442|
|H3K4me3|0.445|0.341|0.444|0.343|0.545|0.572|
|H3K79me3|0.657|0.588|0.645|0.611|0.721|0.688|
|H3K9ac|0.513|0.515|0.601|0.517|0.655|0.607|
|H4|0.775|0.758|0.815|0.723|0.808|0.804|
|H4AC|0.544|0.424|0.480|0.410|0.606|0.612|
|PD Mean|0.720|0.780|0.911|0.772|0.802|0.831|
|all|0.844|0.841|0.931|0.828|0.778|0.869|
|notata|0.923|0.915|0.949|0.915|0.940|0.944|
|tata|0.394|0.584|0.854|0.573|0.687|0.680|
|TFH Mean|0.619|0.588|0.661|0.580|0.700|0.663|
|TF0|0.641|0.611|0.663|0.668|0.708|0.705|
|TF1|0.692|0.662|0.718|0.661|0.740|0.709|
|TF2|0.585|0.596|0.634|0.561|0.660|0.659|
|TF3|0.488|0.452|0.539|0.316|0.598|0.553|
|TF4|0.690|0.620|0.750|0.692|0.792|0.691|
|CPD Mean|0.541|0.631|0.752|0.607|0.694|0.695|
|all.1|0.621|0.633|0.719|0.599|0.663|0.652|
|tata.1|0.350|0.596|0.822|0.561|0.730|0.741|
|notata.1|0.653|0.664|0.715|0.660|0.688|0.691|



**Table A5** : Full GUE Results. 

|**confg**|**value**|
|---|---|
|optimizer<br>learning<br>~~r~~ate<br>weight<br>~~d~~ecay<br>warmup<br>~~s~~teps<br>optimizer<br>~~m~~omentum<br>batch<br>~~s~~ize<br>lr schedule<br>epochs|AdamW<br>3e-5, 5e-5, 7e-5, 1e-4<br>0.01<br>40<br>_β_1_, β_2 = 0_._9_,_0_._999<br>32<br>cosine<br>10 / 20|



**Table A6** : Configuration for GUE finetuning. 

- 747 We used the same evaluation procedure as for our own Variant Benchmark, splitting data into 11 748 folds by chromosome and performing linear probing on top of every model embeddings afterwards. 749 We used last layer embeddings and maximum context size up to 12K for every model, except Evo2 750 models, where we used context size of 1K and layers 19 and 24 for Evo2-1B-Base and Evo2-7B-Base, 751 respectively. We chose to report AUROC to be consistent with choice of other benchmarks metrics. 

- 752 **Trait Gym Evaluation:** Trait Gym has two variant-related tasks, called Complex traits predic753 tion and Mendelian traits prediction. Both tasks include binary classification of variants which can 754 influence a trait. The detailed variant selection procedure is described in [30]. Complex traits dataset 755 has 10K variants, and Mendelian traits dataset has 3380 variants. We are using the same evaluation 756 protocol, as in [30]. More specifically, for complex traits dataset, we split data into 22 folds, one fold 757 per chromosome. We use linear probing with Elastic-Net regularization using GridCV search for the 758 regularization parameter _C_ from scikit-learn library. The _C_ parameter grid is from 10 _[−]_[8] to 10[10] , 759 similar to [30]. For the selection of the best value of _C_ , we split training part of the dataset into 760 5 folds with train and validation parts and select _C_ based on validation part of the dataset. Final 761 reported metric is a weighted average AUROC, calculated on test splits of the dataset. We used last 762 layer embeddings and maximum context size up to 12K for every model, except Evo2 models, where 763 we used context size of 1K and layers 19 and 24 for Evo2-1B-Base and Evo2-7B-Base, respectively. 

- 764 **Promoter Generation:** We use a high-quality experimental dataset EPDNew [40] for the Super- 

- 765 vised Fine-Tuning (SFT). It contains 20,172 promoters for 9K genes. We split this dataset into 

21 

bioRxiv preprint doi: https://doi.org/10.1101/2025.03.27.645711; this version posted November 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

766 90% train genes and 10% test genes. After constructing gene sequences and accounting for reverse 767 strands, we annotate each gene sequence with relevant metadata corresponding to the promoter 768 dataset. Promoters are extracted using a _−_ 249,+50 bp window around the transcription start site, 769 following the approach used in the GUE dataset [54]. Additionally, we collect gene-specific informa770 tion, including gene symbol, start, and end positions, to provide better contextual representation 771 of the generated promoters. We fine-tune our pre-trained model for promoter generation using the 772 SFTTrainer from the TRL library [55]. Our training data follows the structured response template: 773 _<_ gene ~~s~~ equence _>_ P _<_ promoter ~~s~~ equence _>_ , which serves as inputs for the SFTTrainer. 

773 

774 **Ablation, Scaling, Representation Analysis, and Attention Specialization:** We con775 ducted detailed analyses to better understand BioFM’s internal representations and the influence of 776 training scale on downstream task performance. 

777 For representation analysis, we constructed two-component UMAP embeddings of variant repre778 sentations from the smaller 134M-parameter BioFM model, which contains 15 layers. Sequences used 779 for embedding were fixed at 1024 nucleotides in length for both forward and reverse strands, with 780 each variant consistently positioned at the sequence end. We averaged embeddings from forward and 781 reverse strands to obtain the final variant representation. UMAP embeddings were computed using 782 the Python umap package, with parameters set to minimal distance 0 _._ 05 and number of neighbors 783 10. To assess biological distinctions captured by these embeddings, we subsampled 500 variants for 784 each Ensembl VEP consequence type from pathogenicity datasets within the Variant Benchmark. 

785 To evaluate how downstream linear probing performance scales with the number of training 786 tokens and finetuning samples, we subsampled only the training sets from each fold across seven 787 tasks in the Variant Benchmark. The test sets remained constant throughout these evaluations. We 788 considered five model checkpoints trained on varying amounts of genomic data, ranging from 8 _._ 6 _B_ 789 tokens (equivalent to approximately 2.5 genomes) to 103 _._ 1 _B_ tokens (approximately 35 genomes). For 790 each subsampled training dataset, we computed the average AUROC across the full test sets of each 791 task, thereby systematically quantifying the relationship between pretraining scale and downstream 792 prediction accuracy. 

793 Finally, to investigate attention specialization, we analyzed attention maps using a fixed 64794 nucleotide sequence containing a small exon and coding sequence (CDS) at its center. We examined 795 attention heads specifically selected for their hypothesized biological relevance: annotation and start/796 variant token heads from the initial layer (layer 0), and periodic and coding/noncoding heads from 797 the final layer. This analysis aimed to provide mechanistic insights into how BioFM learns biologically 798 meaningful patterns at the nucleotide level. 

|**confg**|**value**|
|---|---|
|train<br>~~b~~atch<br>~~s~~ize<br>eval<br>~~b~~atch<br>~~s~~ize<br>learning<br>rate<br>weight<br>~~d~~ecay<br>warmup<br>steps<br>lr schedule<br>epochs<br>max<br>~~s~~eq<br>~~l~~ength|16<br>16<br>1e-3<br>0.01<br>40<br>cosine<br>10<br>6144|



**Table A7** : Configuration for SFT step. 

22 

bioRxiv preprint doi: https://doi.org/10.1101/2025.03.27.645711; this version posted November 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

**==> picture [348 x 242] intentionally omitted <==**

**----- Start of picture text -----**<br>
Common & Rare meQTL sQTL<br>0.74<br>0.61<br>0.70<br>0.72 0.60<br>0.59<br>0.68<br>0.70 0.58<br>0.68 0.66 0.57<br>0.56<br>0.66 0.64 0.55<br>0.54<br>0.64<br>0.62<br>Layer Index Layer Index Layer Index<br>Coding Pathogenicity Noncoding Pathogenicity Expression<br>0.80 1.00 0.74<br>0.99 0.73<br>0.78<br>0.98 0.72<br>0.76<br>0.71<br>0.97<br>0.74 0.70<br>0.96<br>0.69<br>0.72<br>0.95<br>0.68<br>0.70 0.94 0.67<br>6 12 18 23 6 12 18 23 6 12 18 23<br>Layer Index Layer Index Layer Index<br>Mean Test AUC Mean Test AUC Mean Test AUC<br>Mean Test AUC Mean Test AUC Mean Test AUC<br>**----- End of picture text -----**<br>


**Fig. A1** : Different layer embeddings performance of BioFM 265M. 

**==> picture [283 x 258] intentionally omitted <==**

**----- Start of picture text -----**<br>
1.0<br>BioFM 0.59 0.99 0.73 0.79 0.79 0.778<br>NT-500M-v2-MS 0.53 0.97 0.68 0.74 0.78 0.739<br>0.9<br>HyenaDNA 0.54 0.90 0.68 0.66 0.78 0.713<br>NT-500M-1000G 0.53 0.93 0.69 0.66 0.72 0.8 0.705<br>CNN 0.53 0.95 0.65 0.63 0.75 0.703<br>Caduceus 0.55 0.94 0.66 0.71 0.60 0.7 0.691<br>GENALM 0.54 0.72 0.66 0.66 0.64 0 .644<br>0.6<br>RandomWeights 0.54 0.79 0.61 0.64 0.64 0.644<br>DNABERTv2 0.55 0.61 0.65 0.63 0.64 0.616<br>0.5<br>0.5 0.6 0.7 0.8<br>AUROC<br>Task<br>Noncoding PathogenicitysQTL ExpressionCoding Pathogenicity Ancestry<br>Model<br>**----- End of picture text -----**<br>


**Fig. A2** : Variant Benchmark linear probing GFM comparison using context length of 1K. RandomWeights model correspond to the untrained version of BioFM 134M, which essentially produces random embeddings. 

799 

## **A.4 Pseudocode for BioFM Inference and Embedding Extraction** 

- 800 This pseudocode illustrates how `BioFM-Eval` Python library processes VCF files to generate biolog- 

- 801 ically informed embeddings using the BioFM model. It includes variant annotation, context-aware 802 sequence construction, tokenization, and final embedding extraction. 

23 

bioRxiv preprint doi: https://doi.org/10.1101/2025.03.27.645711; this version posted November 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

**Algorithm 1** Variant Embedding Extraction Pipeline in BioFM-Eval 

**Input :** VCF file _V_ , reference genome _G_ , gene annotations _A_ , pretrained model _M_ , tokenizer _T_ **Output:** Embeddings **E** _∈_ R _[N][×]_[2] _[d]_ for _N_ valid variants Initialize Annotator using ( _A, G_ ) Load pretrained model _M_ and tokenizer _T_ `Embed` _←_ Initialize Embedder with ( _M, T_ ) **foreach** _variant vi in VCF file V_ **do** Extract reference context: _s[ref] up[←]_[upstream][reference][sequence][before] _[v][i] s[ref] down[←]_[downstream][reference][sequence][after] _[v][i]_ Apply mutation to get mutated sequences: _s[mut] up ←_ mutated upstream sequence ending at _vi s[mut] down[←]_[mutated][downstream][sequence][starting][at] _[v][i]_ Reverse complement downstream sequences: _s[ref] down[←]_ `[RevComp]`[(] _[s][ref] down_[)] _s[mut] down[←]_ `[RevComp]`[(] _[s][mut] down_[)] Compute embeddings: _e[ref] up[←]_ `[Embed]`[(] _[s][ref] up_[)] _e[ref] down[←]_ `[Embed]`[(] _[s][ref] down_[)] _e[mut] up ←_ `Embed` ( _s[mut] up_[)] _e[mut] down[←]_ `[Embed]`[(] _[s][mut] down_[)] Average embeddings: _eref ←_ 2[1][(] _[e][ref] up_[+] _[ e][ref] down_[)] _emut ←_[1] 2[(] _[e][mut] up_ + _e[mut] down_[)] Concatenate to form final embedding: _ei ←_ [ _eref ∥emut_ ] Append _ei_ to embedding matrix **E end return E** 

803 

## **A.5 Statistical Tests** 

804 We performed a two-sided Wilcoxon signed-rank test (exact method; SciPy library [56]) to evaluate 

805 whether the differences in AUC between BioFM and Enformer across 11 cross-validation folds were 806 symmetrically distributed around zero. This non-parametric test does not require normality but 

807 assumes symmetry of the differences around the median. BioFM significantly outperformed Enformer 808 (Wilcoxon signed-rank statistic T=1, and p=0.002). 

24 

bioRxiv preprint doi: https://doi.org/10.1101/2025.03.27.645711; this version posted November 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

## 809 

## **References** 

- 810 [1] Marwaha, S., Knowles, J. W. & Ashley, E. A. A guide for the diagnosis of rare and undiagnosed 811 disease: beyond the exome. _Genome medicine_ **14** , 23 (2022). 

- 812 [2] Cipriani, V. _et al._ Rare disease gene association discovery in the 100,000 genomes project. 813 _Nature_ 1–9 (2025). 

- 814 [3] Dalla-Torre, H. _et al._ Nucleotide transformer: building and evaluating robust foundation models 815 for human genomics. _Nature Methods_ **22** , 287–297 (2025). 

- 816 [4] Nguyen, E. _et al._ Sequence modeling and design from molecular to genome scale with evo. 817 _Science_ (2024). 

- 818 [5] Benegas, G., Albors, C., Aw, A. J., Ye, C. & Song, Y. S. A dna language model based on 819 multispecies alignment predicts the effects of genome-wide variants. _Nature Biotechnology_ 1–6 820 (2025). 

- 821 [6] Sanabria, M., Hirsch, J., Joubert, P. M. & Poetsch, A. R. Dna language model grover learns 822 sequence context in the human genome. _Nature Machine Intelligence_ **6** , 911–923 (2024). 

- 823 [7] Nguyen, E. _et al. HyenaDNA: Long-range genomic sequence modeling at single nucleotide_ 824 _resolution_ (2023). 

- 825 [8] Fishman, V. _et al._ Gena-lm: A family of open-source foundational models for long dna sequences. 826 _bioRxiv_ (2023). 

- 827 [9] Shao, B. & Yan, J. A long-context language model for deciphering and generating bacteriophage 828 genomes. _Nature Communications_ **15** , 9392 (2024). 

- 829 [10] Brixi, G. _et al._ Genome modeling and design across all domains of life with evo 2. _bioRxiv_ 830 2025–02 (2025). 

- 831 [11] Gerstein, M. B. _et al._ Architecture of the human regulatory network derived from encode data. 832 _Nature_ **489** , 91–100 (2012). 

- 833 [12] Kellis, M. _et al._ Defining functional dna elements in the human genome. _Proceedings of the_ 834 _National Academy of Sciences_ **111** , 6131–6138 (2014). 

- 835 [13] Papp, B. & Oliver, S. Genome-wide analysis of the context-dependence of regulatory networks. 836 _Genome biology_ **6** , 206 (2005). 

- 837 [14] Consortium, . G. P. _et al._ A global reference for human genetic variation. _Nature_ (2015). 

- 838 [15] Chen, S. _et al._ A genomic mutational constraint map using variation in 76,156 human genomes. 839 _Nature_ **625** , 92–100 (2024). 

- 840 [16] Tirumala, K., Markosyan, A., Zettlemoyer, L. & Aghajanyan, A. Memorization without overfit841 ting: Analyzing the training dynamics of large language models. _Advances in Neural Information_ 842 _Processing Systems_ **35** , 38274–38290 (2022). 

- 843 [17] Kiyomaru, H., Sugiura, I., Kawahara, D. & Kurohashi, S. _A comprehensive analysis of_ 844 _memorization in large language models_ , 584–596 (2024). 

- 845 [18] Vishniakov, K. _et al._ Genomic foundationless models: Pretraining does not promise performance. 846 _bioRxiv_ (2024). URL https://www.biorxiv.org/content/early/2024/12/20/2024.12.18.628606. 

- 847 [19] Xu, Z. _et al._ Specialized foundation models struggle to beat supervised baselines. _arXiv preprint_ 848 _arXiv:2411.02796_ (2024). 

25 

bioRxiv preprint doi: https://doi.org/10.1101/2025.03.27.645711; this version posted November 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

- 849 [20] Saberi, A. _et al._ A long-context rna foundation model for predicting transcriptome architecture. 850 _BioRxiv_ 2024–08 (2024). 

850 

- [21] Vaswani, A. _et al. Attention is all you need_ (2017). 

851 

- 852 [22] Marin, F. I. _et al._ Bend: Benchmarking dna language models on biologically meaningful tasks. 853 _ICLR_ (2024). 

- 854 [23] Linder, J., Srivastava, D., Yuan, H., Agarwal, V. & Kelley, D. R. Predicting rna-seq coverage 855 from dna sequence as a unifying model of gene regulation. _Nature Genetics_ 1–13 (2025). 

- 856 [24] Zhou, J. & Troyanskaya, O. G. Predicting effects of noncoding variants with deep learning–based 857 sequence model. _Nature methods_ (2015). 

- 857 

- 858 [25] Garrido-Mart´ın, D., Borsari, B., Calvo, M., Reverter, F. & Guig´o, R. Identification and anal859 ysis of splicing quantitative trait loci across multiple tissues in the human genome. _Nature_ 860 _communications_ (2021). 

- 861 [26] Cheng, J. _et al._ Accurate proteome-wide missense variant effect prediction with alphamissense. 862 _Science_ **381** , eadg7492 (2023). 

- 863 [27] Avsec, Z.[ˇ] _et al._ Effective gene expression prediction from sequence by integrating long-range 864 interactions. _Nature methods_ (2021). 

- 865 [28] You, N. _et al._ Splicetransformer predicts tissue-specific splicing linked to human diseases. _Nature_ 866 _Communications_ **15** , 9129 (2024). 

- 866 

- 867 [29] Kao, C. H. _et al. Advancing dna language models: The genomics long-range benchmark_ (ICLR, 868 2024). 

- 868 

- 869 [30] Benegas, G., Eraslan, G. & Song, Y. S. Benchmarking dna sequence models for causal regulatory 870 variant prediction in human genetics. _bioRxiv_ (2025). 

- 871 [31] Patel, A. _et al._ Dart-eval: A comprehensive dna language model evaluation benchmark on 872 regulatory dna. _Advances in Neural Information Processing Systems_ **37** , 62024–62061 (2024). 

- 873 [32] Reshef, Y. A. _et al._ Detecting genome-wide directional effects of transcription factor binding on 874 polygenic disease risk. _Nature genetics_ **50** , 1483–1493 (2018). 

- 875 [33] Xiong, W. _et al._ Effective long-context scaling of foundation models. _arXiv preprint_ 876 _arXiv:2309.16039_ (2023). 

- 876 

- 877 [34] Greˇsov´a, K., Martinek, V., Cech´ak,[ˇ] D., Simeˇcek,[ˇ] P. & Alexiou, P. Genomic benchmarks: a 878 collection of datasets for genomic sequence classification. _BMC Genomic Data_ (2023). 

- 878 

- 879 [35] Liu, Z. _et al._ Genbench: A benchmarking suite for systematic evaluation of genomic foundation 880 models. _arXiv preprint arXiv:2406.01627_ (2024). 

- 881 [36] Leslie, R., O’Donnell, C. J. & Johnson, A. D. Grasp: analysis of genotype–phenotype results from 882 1390 genome-wide association studies and corresponding open access database. _Bioinformatics_ 883 **30** , i185–i194 (2014). 

- 884 [37] Kuratov, Y. _et al._ Babilong: Testing the limits of llms with long context reasoning-in-a-haystack. 885 _arXiv preprint arXiv:2406.10149_ (2024). 

- 885 

- 886 [38] Mohamed, H., Chernajovsky, Y. & Gould, D. Assembly pcr synthesis of optimally designed, 887 compact, multi-responsive promoters suited to gene therapy application. _Scientific reports_ **6** , 888 29388 (2016). 

- 888 

- 889 [39] Tominaga, M. _et al._ Designing strong inducible synthetic promoters in yeasts. _Nature_ 890 _Communications_ **15** , 10653 (2024). 

26 

bioRxiv preprint doi: https://doi.org/10.1101/2025.03.27.645711; this version posted November 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC 4.0 International license. 

- 891 [40] Meylan, P., Dreos, R., Ambrosini, G., Groux, R. & Bucher, P. Epd in 2020: enhanced data 892 visualization and extension to ncrna promoters. _Nucleic acids research_ **48** , D65–D69 (2020). 

- 893 [41] Yang, F. _et al._ scbert as a large-scale pretrained deep language model for cell type annotation 894 of single-cell rna-seq data. _Nature Machine Intelligence_ **4** , 852–866 (2022). 

- 895 [42] Cui, H. _et al._ scgpt: toward building a foundation model for single-cell multi-omics using 896 generative ai. _Nature Methods_ **21** , 1470–1480 (2024). 

- 896 

- 897 [43] Cui, Z., Xu, T., Wang, J., Liao, Y. & Wang, Y. _Geneformer: Learned gene compression using_ 898 _transformer-based context modeling_ , 8035–8039 (IEEE, 2024). 

   - [44] Fu, X. _et al._ A foundation model of transcription across human cell types. _Nature_ 1–9 (2025). 

- 899 

- 900 [45] Team, C. Chameleon: Mixed-modal early-fusion foundation models. _arXiv preprint_ 901 _arXiv:2405.09818_ (2024). 

- 901 

- 902 [46] Tr¨auble, F. _et al._ Multi-megabase scale genome interpretation with genetic language models 903 (2025). URL https://arxiv.org/abs/2501.07737. 2501.07737. 

- 904 [47] Landrum, M. J. _et al._ Clinvar: improvements to accessing data. _Nucleic acids research_ **48** , 905 D835–D844 (2020). 

- 906 [48] Frazer, J. _et al._ Disease variant prediction with deep generative models of evolutionary data. 907 _Nature_ **599** , 91–95 (2021). 

- 907 

   - [49] McLaren, W. _et al._ The ensembl variant effect predictor genome biology17, 122 (2016). 

- 908 

- 909 [50] Rentzsch, P., Witten, D., Cooper, G. M., Shendure, J. & Kircher, M. Cadd: predicting the 910 deleteriousness of variants throughout the human genome. _Nucleic acids research_ **47** , D886– 911 D894 (2019). 

- 912 [51] Wang, Q. S. _et al._ Leveraging supervised learning for functionally informed fine-mapping of 913 cis-eqtls identifies an additional 20,913 putative causal eqtls. _Nature Communications_ **12** , 3394 914 (2021). 

- 915 [52] Mudge, J. M. _et al._ Gencode 2025: reference gene annotation for human and mouse. _Nucleic_ 916 _acids research_ (2025). 

- 917 

   - [53] Jiang, A. Q. _et al._ Mistral 7b. _arXiv preprint arXiv:2310.06825_ (2023). 

- 918 [54] Zhou, Z. _et al._ DNABERT-2: Efficient foundation model and benchmark for multi-species 919 genomes. _ICLR_ (2024). 

- 920 [55] von Werra, L. _et al._ Trl: Transformer reinforcement learning. https://github.com/huggingface/ 921 trl (2020). 

- 922 [56] Virtanen, P. _et al._ SciPy 1.0: Fundamental Algorithms for Scientific Computing in Python. 923 _Nature Methods_ **17** , 261–272 (2020). 

- 923 

27 

