bioRxiv preprint doi: https://doi.org/10.1101/2023.05.31.542682; this version posted April 4, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

# _genomicBERT_ : A Light-weight Foundation Model for Genome Analysis using Unigram Tokenization and Specialized DNA Vocabulary 

Tyrone Chen[1] _**[†]**_ , Naima Vahab[4] _**[†]**_ , Navya Tyagi[2] , Eleanor Cummins[2] , Anton Y. Peleg[1] , Sonika Tyagi[1,4] 

> 1Department of Infectious Diseases, Central Clinical School, Monash University, Melbourne, 3004,Australia. 

> 2University of Delhi, New Delhi, 110021, India. 

> 4School of Computing Technologies, Royal Melbourne Institute of Technology, Melbourne, 3000, Australia. 

Corresponding author: sonika.tyagi@rmit.edu.au; 

> _**†**_ These authors contributed equally to this work. 

## **Abstract** 

The genome, which serves as the inherent language directing the blueprint of life, offers significant analysis prospects by combining Natural Language Processing (NLP) and machine learning (ML). Integrating biological sequences with other digital healthcare information has potential to transform data-driven diagnostics. Large language models (LLMs) can be harnessed to decode the genomic language. This endeavor encounters three critical challenges: First, long biomolecular sequences require segmentation into smaller subunits, which is non-trivial since many biological ”words” remain unknown. Second, the analysis of extended DNA sequences using LLMs demands a compute-intensive infrastructure. Third, ensuring reproducibility and reusability of modeling workflows remains an unresolved issue. To tackle these challenges, we introduce an empirical DNA tokenisation approach and a versatile, semantic-aware, genome language model — _genomicBERT_ . The model is species-agnostic and operates seamlessly at the DNA or RNA levels. By introducing a reduced and specialized DNA vocabulary, our approach minimizes computational overhead and optimizes performance. Our benchmarking demonstrates that the _genomicBERT_ matches or surpasses the performance of contemporary tools on the same datasets under different experimental conditions. To encourage collaboration and ease of access, we introduce _genomicBERT_ as an integral component of the openly accessible conda package, _genomeNLP_ . Validated across diverse case studies, _genomicBERT_ lowers the barriers to decoding genomic language, relying solely on sequence data to extract meaningful insights. 

**Keywords:** BERT, Deep Learning, Genomics, Genome-NLP, Machine Learning, Natural Language Processing, BPE, Unigram, Tokenisation, max-sequence-length 

1 

## **Highlights** 

- 2 • This novel model offers a compelling solu3 tion for DNA sequence analysis by significantly 

1 

bioRxiv preprint doi: https://doi.org/10.1101/2023.05.31.542682; this version posted April 4, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

- 4 reducing model size and computational costs 53 5 without compromising performance, setting a 54 6 new standard for efficient model development. 55 

- 7 • We demonstrate that a powerful vocabulary 56 8 and tokenization method helps to derive pat57 9 terns from biological sequence data while 58 accounting for hidden semantic rules. 59 

- 10 

- 10 59 11 • Our method is agnostic to species or 60 12 biomolecule type as it is data-driven. Hence, it 61 13 can be applied to DNA and RNA 62 

- 14 • We validate the important _genomicBERT_ 63 15 tokens by mapping back to the biologically 64 16 significant motifs. 65 

- 17 • We present a publicly available genome lan66 18 guage modeling toolkit called _genomeNLP_ , 67 19 specifically designed to combine computational 68 20 linguistics and genomics, enabling researchers 69 21 from biology backgrounds to analyze and inter70 22 pret genomic sequences effectively. 71 

72 

## **1 Background** 

73 

23 

74 

- 24 Biological sequence data, encompassing 75 25 nucleotide or amino acid sequences, is rich in low76 26 level information but is commonly transformed 77 27 in analysis pipelines, leading to varied degrees of 78 28 information loss. In biology, such analyses can 79 29 involve predicting protein structure [1], analysing 80 30 images [2], identifying epigenetic features [3], and 81 31 functionally annotating sequences [4]. We con82 32 sider that many biological sequence data analysis 83 33 pipelines irreversibly summarise data to reduce 84 34 features (e.g. number of genes or variants), using 85 35 the resulting subset of data to draw conclusions 86 36 [5]. Conversely, this work concentrates on the 87 37 primary, information-rich form of data—raw 88 38 biological sequences. Multiple ways to formulate 89 39 biological problems and represent biological and 90 40 biomedical data in the context of machine learn91 41 ing exist. Biomedical images such as Magnetic 92 42 Resonance Imaging (MRI) and histology data 93 43 require comparatively little preprocessing, while 94 44 other modalities such as gene expression data 95 45 or electronic health records (EHR) often require 96 46 specific preprocessing to be reformatted into 97 47 an appropriate data representation [6][7]. How98 48 ever, the inherently sequential nature of nucleic 99 49 acid and amino acid sequences makes an NLP 100 50 framework intuitive. 101 

- 50 101 51 Generally, the first step in a NLP pipeline 102 52 involves segmenting a sequence into a series of 103 

smaller units for machine-compatible processing using a process called ”tokenisation”. In natural languages, conventional tokenisation requires as prior knowledge the concept of a “word”. While some languages such as English can be easily split into smaller elements (or words) based on space or punctuation separation, many languages do not have this exploitable property. In addition, some languages such as Mandarin have characters which change meaning depending on the context of neighbouring characters. A custom set of grammar and user-defined rules is often used, which is specific to the language of interest as well as the context of the study [8, 9]. 

Similarly, in biology, sequences are commonly partitioned into user-defined blocks of _k_ , referred to as _k_ -mers, akin to the concept of n-grams in NLP [10]. Interestingly, the challenges in defining ”words” in biological sequences align with those in character-based languages, allowing the application of the same preprocessing method to deduce ”words” from the data. 

The main biological tokenisation approach relies on manually defined segmentation rules, such as breaking a sequence into _k_ -mers of a specified length [11] [12]. The value of _k_ is typically estimated or experimented with over a range of lengths, often determined in an ad-hoc manner. Unlike human languages, where grammar and words are well-understood, biological counterparts remain elusive, making the use of _k_ - mers sufficient for yielding results, even though they might not fully reflect biological reality or the context of neighboring sequences. Additionally, the computational expense of accounting for every possible combination of a _k_ -mer, many of which may lack meaningful significance, presents a scalability challenge. Unlike natural languages, determining the start and end points of meaningful ”words” or motifs within DNA sequences is challenging. 

Compounding this problem is the known issue of out-of-vocabulary words (OOV) in NLP. In such cases, novel words or k-mers absent from the initial dataset cannot be evaluated, since conventional methods cannot reconstruct non-existing k-mers from individual characters - i.e. nucleotides or amino acids alone. Some methods attempt to mitigate the lack of biological meaning by including a range of overlapping k-mers [13] [14], but the underlying issues of defining a ”biological word” 

2 

bioRxiv preprint doi: https://doi.org/10.1101/2023.05.31.542682; this version posted April 4, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

- 104 as well as computational complexity remain. The 153 105 segmentation problem is worsened by the length 154 106 of the biological sequences. For instance, DNA 155 107 sequences can be extremely lengthy, ranging to 156 108 millions of base pairs (bp). Managing long DNA 157 109 sequences is challenging due to repeats, long-range 158 110 interactions, and sequence variants. Since DNA 159 111 can be read bidirectionally, its ”meaning” depends 160 112 on regulatory elements (such as transcription fac161 113 tor binding sites or TFBS), chromatin structure, 162 114 and variants. Predicting variant effects on gene 163 115 expression requires capturing long-range depen164 116 dencies, where distant sequence regions influence 165 117 each other, sometimes across millions of base 166 118 pairs, which poses a challenge for standard lan167 119 guage models. The extensive length and features 168 120 of DNA sequences result in complex data, neces169 121 sitating tokenisation and modelling approaches 170 122 capable of efficiently processing and interpreting 171 123 such large-scale information. To obtain a quan172 124 titative data representation, the numeric repre173 125 sentation of words is compiled after tokenisation. 174 126 Frequency-based [15] or embedding approaches 175 127 [16] are commonly used strategies. Tokens are rep176 128 resented as count values or weighted count values 177 129 in frequency-based approaches. With embeddings, 178 130 tokens are represented as distributed vectors in n- 179 131 dimensional space, allowing users to observe the 180 132 semantic relationship between “words”, which is 181 133 a unique property among NLP data representa182 134 tions. (Table S1) 183 135 Commonly used algorithms both inside and 184 136 outside language-based processing include deci185 137 sion tree-based models such as XGBoost [17] or 186 138 Random Forest [18] and deep neural networks 187 139 (DNNs) such as RNN (Recurrent Neural Net188 140 work) [19] or Bidirectional Encoder Representa189 141 tions from Transformers (BERT) [20]. Released in 190 142 2018, the BERT language model features a bidi191 143 rectional learning architecture designed to capture 192 144 both syntactic and contextual information from 193 145 natural language texts. BERT employs two key 194 146 methods for effective learning: Next Sentence Pre195 147 diction (NSP) and Masked Language Modeling 196 148 (MLM). NSP helps the model to learn the like197 149 lihood of one sentence following another, while 198 150 MLM involves predicting masked tokens based on 199 151 their surrounding context. The model’s attention 200 152 mechanism and bidirectional processing allows it 201 202 

203 

to capture contextual information and dependencies between words, enhancing its semantic understanding. BERT’s implementation consists of two main stages: pretraining and fine-tuning. During pretraining, BERT is trained on large amounts of unlabeled data, which can be domain-specific. Fine-tuning then adapts the pretrained model to specific tasks, such as classification, using labeled datasets. We have considered BERT approach for modelling genomic analysis. 

Previously, BERT has been implemented for DNA sequence modelling in [14] and [21]. However, their approach did use traditional k-mer based segmentation and hence, would inherit previously discussed limitations of a rule-based segmentation approach. The improvement in the form of DNABERT-2 [22] addresses the challenges of k-mer tokenisation by using Byte Pair Encoding (BPE) tokenisation [23] and used a vocabulary of size 4096. Vocabulary size will be an indication of maximum genomic sequence tokens that can be modelled. Similarly, another DNA lnaguage model called GenaLM [24] uses BPE tokeniser along with sparse attention with a vocabulary size of 32k and should be able to process up to 36k long sequences. While DNABERT-2 and GenaLM are based on BERT architecture, in HyenaDNA [25] the authors have used implicit convolutions to consider the DNA sequences at single nucleotide resolution and claimed to analyse sequences of up to 1M nucleotides. 

We identified main gaps in existing language models applied to biological sequence data. First, the above mentioned BERT models are very large in size requiring millions of parameters to optimise, which can make the computing cost formidable in standards academic settings. Secondly, newer tokenisation approaches can be investigated to build high quality vocabulary of manageable size that can be customised to a given biomolecular sequence type. Additionally, existing empirical tokenisation methods have primarily focused on achieving tokens of max length up to 32 [22] and 64 [24] for DNA data but have not explored optimal lengths for DNA language models, leaving this area unaddressed in the literature. Thirdly, foundation models utilizing transformer architectures present a significant barrier to researchers from biological backgrounds due to their inherent complexity and lack of transparency. A critical need exists for a simple, 

3 

bioRxiv preprint doi: https://doi.org/10.1101/2023.05.31.542682; this version posted April 4, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

- 204 accessible and automated pipeline that enables 250 (equivalent to 1400 nucleotides), our design per205 seamless file processing, model training, hyperpa251 mits further fine-tuning on data sequences longer 206 rameter tuning, and interpretability. 252 than 1400 nucleotides. During pretraining, the 207 Our research aims to fill these gaps by inves253 model was trained for 10k steps using 4 NVIDIA 208 tigating the most effective token lengths, imple254 A10G GPUs of 48 vCPUs / 192 GiB Memory 209 menting a more flexible, robust and specialized 255 for 15 hours. Although the model was trained 210 vocabulary for DNA language, and optmising lan256 with fewer steps, our new unigram tokeniser [27] 211 guage model architecture to strike a trade-off 257 approach combined with MosaicBERT architec212 between computing cost and accuracy. Our tokeni258 ture excels on a variety of prediction tasks. The 213 sation strategy is specifically a novel approach not 259 figure 1(b) shows the pretraining loss of the 214 previously attempted in the context of the afore260 _genomicBERT_ . 215 mentioned methods. This unique DNA vocabulary 216 and tokenization method simplifies the construc- 

- 216 217 tion of foundation models specifically tailored 218 for DNA sequences and can be adapted to ana219 lyze RNA levels. Furthermore, we present a 220 user-friendly pipeline that empowers researchers 261 

- 221 from both biology and bioinformatics to conduct 262 

- 222 dynamic experimentation by systematically test223 ing different parameter, tokenization and model263 224 ing combinations. 264 

## **Benchmarking on DNA classification as Downstream tasks** 

The _genomicBERT_ was further fine-tuned on different classification tasks on five datasets namely, Human TFBS and lncRNA data, _E.coli_ promoters, mouse ChIP-seq and fruit fly transcript data. 

224 264 

265 

## **2 Results** 

266 

## 225 

267 

To compare efficiency of our tokeniser and model with existing DNA language models, we finetuned GenaLM [24] and DNABERT-2 [22] which are based on BPE tokenisation, on the above mentioned classification tasks. We evaluated their performance on the same datasets using training and testing ratio as 9:1. The hyperparameters for finetuning were selected for each model using a grid search approach. We report accuracy, F1 and Matthew Correlation Coefficient (MCC) metrics for all downstream tasks. 

## _**Data-driven Tokenisation**_ 

268 

## 226 

269 

227 The tokenisation is built on the Sentencepiece 270 228 [26] and the Unigram tokeniser [27] which is a 271 229 language model that considers the tokens as inde272 230 pendent and uses a loss function to optimize 273 231 the best tokens generated from a vocabulary by 274 232 computing and comparing its probabilities in the 275 233 corpus (See Methods). Our tokeniser has 4096 276 234 tokens in total with max token length as 16. As 277 235 shown in the figure 1 (a), most of the tokens 278 236 generated have a length between 5 to 9. While 279 237 converting each input sequence into tokens during 280 238 training of the model, a sequence of length ‘n’ can 281 239 be split into average number tokens of ‘n/5’. This 282 240 can be manged by the _max_ ~~_s_~~ _eq_ ~~_l_~~ _ength_ parameter 283 241 of the model. 

Table 1 compares the architecture of _genomicBERT_ with GenaLM, and DNABERT-2 whereas, Table 2 presents the results of these three DNA foundation models on downstream classification tasks. As observed, although _genomicBERT_ has significantly fewer training steps and a smaller model size, it achieves equal or higher accuracy compared to GenaLM (bertbase) and DNABERT-2 across all classification tasks. Furthermore, _genomicBERT_ is able to achieve this performance with much less compute time (see num ~~s~~ teps in Table 1) and smaller token size suggesting high quality vocabulary. Additionally, _genomicBERT_ is able to perform well on cross-species data and the performance is similar to that of DNABERT-2. 

241 284 

285 

## 242 **Pretraining : Development of the** 243 _**genomicBERT**_ **model** 

286 

287 

## 243 

288 

244 _genomicBERT_ is built upon the BERT architec289 245 ture and finalised with 89.2 million parameters. It 290 246 follows the MosaicBERT design to take advantage 291 247 of ALiBi, FlashAttention, Gated Linear Units and 292 248 low precision layernorm [28]. Although the model 293 

249 is initially trained with a _max-seq-length_ of 256 294 

4 

bioRxiv preprint doi: https://doi.org/10.1101/2023.05.31.542682; this version posted April 4, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

**==> picture [455 x 149] intentionally omitted <==**

**Fig. 1** : (a)Unigram tokens length analysis (b) Pretraining loss function of _genomicBERT_ 

|Feature|_genomicBERT_|GenaLM(bert-base)|DNABERT2|
|---|---|---|---|
|Model Size|89.2M|110M|117M|
|Max sequence length|256|512|128|
|tokeniser approach|Unigram|BPE|BPE|
|Mask %|10|15|15|
|Vocab size|4k|32k|4k|
|Architecture|MosaicBERT|BERT with Sparse attention|MosaicBERT|
|Hardware|4 NVIDIA A10G GPUs|8 or 16 NVIDIA A100 GPUs|8 Nvidia RTX 2080Ti GPUs|
|Number of Steps|10k|1-2 million steps|500k|



**Table 1** : Comparison between different DNA Foundation models 

- 295 **Versatile application of genomeNLP** 317 296 **pipeline on RNA sequence data and** 318 297 **demonstration of interpretability for** 319 298 **biological annotation** 320 

321 

299 To demonstrate the versatility of our automated 322 300 genomeNLP pipeline, we applied our new tokeni323 301 sation and _genomicBERT_ approach to RNA 324 302 fold classification problem. The positive class 325 303 for this work contains pre-cursor microRNA 326 304 sequences, known as pre-miRNA. Pre-miRNA 327 305 sequence lengths vary but, in general, range 328 306 between 50 and 300 nucleotides long [29]. Self329 307 complementary regions bind to each other to form 330 308 a hairpin like structure [Figure 2 (a)]. Pre-miRNA 331 309 harbour the active form known as mature miRNA 332 310 in one of its stem-loop arms which targets the 333 311 genes and silences its function. Approximately 334 312 450,000 pre-miRNA sequences were downloaded 335 313 in FASTA format from RNA Central [30], and 336 314 while no species filtering was performed, 99% of 337 315 the sequences fell within the range of 52 – 275 338 316 nucleotides, so outliers beyond this range were 339 

_∼_ removed. The negative class ( 450,000 sequences, also sourced from RNA Central) is comprised of other small non-coding RNA sequences – a combination of snRNA (small nuclear RNAs), snoRNA (small nucleolar RNAs) and siRNA (small interfering RNA). Likewise, no species filtering was performed, but dataset was filtered on length to match the range of the positive class. 

The genomeNLP pipeline allows multiple sequence tokenisation, token representation, and machine learning model options to run different combinations S3. For completeness we applied a more traditional kmer tokenisation and our new empirical tokeniser to this data. The best k-mer length was found to be 9 bp in the rulebased tokenisation (data not shown). On average kmerisation (k=9) of the same dataset generates approximately 10x the number of tokens as the empricial method. Kmerisation forces the creation of all possible tokens as previously described in Section 1, on the _chance_ that they might be important to the model. Empirical tokenisation has already ”whittled” down that set of tokens to 

5 

bioRxiv preprint doi: https://doi.org/10.1101/2023.05.31.542682; this version posted April 4, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

|Downstream Task|_genomicBERT_|_genomicBERT_|_genomicBERT_|GenaLM|GenaLM|GenaLM|DNABERT2|DNABERT2|DNABERT2|
|---|---|---|---|---|---|---|---|---|---|
||Accuracy|F1|MCC|Accuracy|F1|MCC|Accuracy|F1|MCC|
|Human TFBS and<br>mRNA<br>Identifca-<br>tion|0.98|0.98|0.96|0.51|0.39|0.06|0.99|0.99|0.99|
|Human<br>lncRNA<br>and mRNA Identi-<br>fcation|0.87|0.87|0.49|0.75|0.32|0|0.95|0.95|0.91|
|Mouse TFBS Iden-<br>tifcation|0.96|0.96|0.90|0.77|0.67|0.0|0.99|0.99|0.97|
|Fruit fy transcripts<br>classifcation|0.99|0.99|0.97|0.36|0.19|0|0.99|0.99|0.97|
|Bacterial Promoter<br>data classifcation|0.79|0.79|0.48|0.59|0.34|0.034|0.79|0.79|0.58|



**Table 2** : Evaluation of Finetuning between different DNA Foundation models 

**==> picture [500 x 280] intentionally omitted <==**

**Fig. 2** : (a) Structures of miRNA with matured sequences highlighted in green; (b) Performance of _genomicBERT_ on complete set of RNA data with graphs showing ROC curve, Confusion matrix, F1 curve, Loss curve respectively, from top left to right. 

340 commonly occurring tokens that have the most 344 The genomeNLP pipeline performed the classi341 impact on sequence rendering, which cuts down 345 fication and its interpretability function was used 342 on the inefficiency of training on features that are 346 to display important tokens projected onto the 343 potentially extraneous noise. (Table S2 ) 347 sequences as a way of explaining which tokens 348 were instrumental in deciding the classification 

6 

bioRxiv preprint doi: https://doi.org/10.1101/2023.05.31.542682; this version posted April 4, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

**==> picture [523 x 128] intentionally omitted <==**

**Fig. 3** : (a) Important Empirical tokens projected onto verified miRNA sequences with mature sequences underlined and bold (b) Important Empirical tokens projected onto promoter sequences. Known regulatory motifs are underlined and bold. 

- 349 attribution [Figure 3 (a)]. The vibrancy of the 381 350 text highlight signifies the important weights 382 351 attributed to that token. In the example shown 383 352 here, we have added the ability to emphasize 384 353 other sequences of interest. Here, the mature 385 354 sub-sequences are in bold and underline. It is 386 355 clear that the tokens of importance (either for 387 356 or against attribution) appear densely across 388 357 the miRNA sequences. Casting a qualitative eye 389 358 across the examples, it also appears that the 390 359 darkly highlighted sequences (i.e. those deemed of 391 360 highest impact) align frequently with the mature 392 361 sequences. This implies that our architecture is 393 362 able to identify the most significant tokens both 394 363 in biological and computational perspectives. The 395 364 performance of the model is visualized in [Figure 396 365 2 (b) ] 397 

- 366 Similarly, other sequence data classification 398 367 tasks resulted in important tokens overlapping 399 368 with serveral known motifs. For ease of visu400 369 alization we show the bacterial promoter data 401 370 here. Knwon regulatory motifs such as AAAGTT 402 371 (sigma-28 RNA polymerase [31]), TATA boxes 403 372 [32], CAATTT (Pribnow box [33]) and TAAGTA 404 373 (Nkx3 [34]) are highlighted [Figure 3 (b) ]. 405 

406 

407 

408 

## **3 Discussion** 

374 

409 

410 

375 Our DNA foundation model employs an efficient 376 sequence tokenization approach that flexibly han377 dles variable biological sequence lengths while pre378 serving biological context. The enhanced BERT 

411 

412 

413 

414 

- 379 architecture effectively captures bidirectional and 380 long-range interactions within genomic sequences, 

415 

essential for accurate inference of hidden biological grammar. The results show that the Unigram tokenizer, when combined with the MosaicBERT architecture, performs effectively on various DNA downstream tasks, while optimising the computation needs. Furthermore, we observe that longer tokens are not necessary to represent DNA sequences. The _genomicBERT_ tokenizer, which uses a maximum token length of 16, achieves performance comparable to other tokenizers, such as DNABERT2 tokeniser, and produces strong metrics across different species datasets, even without separate pretraining on these specific datasets. Therefore, our work asserts that DNA can be represented using fewer, more meaningful tokens, and the corresponding foundation models perform well across different downstream tasks and species. The superior performance of our tokenization approach stems from the probabilistic model of Unigram [27], which provides greater flexibility in generating biologically meaningful tokens at both the sub-word and character levels. This flexibility makes Unigram tokenization particularly advantageous due to its simplicity, predictability, and effectiveness in contexts involving well-defined vocabularies or character-level processing. 

The effective tokenization approach in our pipeline allows us to significantly reduce model size, training time, and fine-tuning time, especially compared to state-of-the-art models. This is a crucial advancement for handling biological sequences, an area that has received limited exploration regarding the optimal number of tokens for representing biological data. Our work opens 

7 

bioRxiv preprint doi: https://doi.org/10.1101/2023.05.31.542682; this version posted April 4, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

- 416 new opportunities to further investigate token effi451 417 ciency while enhancing model performance with 452 

- 418 larger pretraining datasets. 

- 453 

- 419 Additionally, by identifying tokens with strong 420 attribution scores for the classification task, we 454 421 could pinpoint biologically significant elements 455 422 within the sequences. For example, known reg456 423 ulatory motifs demonstrated a significant influ457 424 ence on the classification of promoter data. Sim458 459 

- 425 ilarly, important tokens frequently overlapped 460 

- 426 with mature miRNA sequences. Potentially novel 427 motifs may also be annotated with this approach 461 428 in an alignment-free manner [35]. 462 

- 463 

- 429 Furthermore, _genomeNLP_ pipeline is a user464 

- 430 friendly, open-source tool designed for data scien465 

- 431 tists working with biological sequence data. Avail466 

- 432 able through Anaconda and Git repositories,the 467 

- 433 package supports tokenization, data transfor468 

- 434 mation, and model training. Additionally, this 469 

- 435 pipeline includes visualizations that support the 470 

- 436 biological annotation of meaningful tokens and 471 

- 437 interactive exploration of training and validation 472 

- 438 metrics. This offers an intuitive means for users 473 

- 439 to explore and interpret how sequences are tok440 enized, with a focus on the underlying biological 474 441 context. 475 

- 442 Future work may involve extending the 476 443 model to handle longer sequences more efficiently 477 444 through increased computational resources and 478 479 

- 445 pretraining on diverse species datasets to broaden 480 

- 446 its applicability as a foundation model. The flex447 ibility of tokenization approach naturally extends 481 482 

- 448 to RNA (example included) and sequence data 483 

- 449 which we aim to investigate in detail in our future 484 

- 450 work. 

485 

486 

487 

488 

## **4 Conclusion** 

The analysis of large-scale genomic, transcriptomic, and proteomic data has long posed significant challenges due to its inherent complexity. With the exponential growth in biological datasets, there is an urgent need for modern computational methods capable of efficiently processing and extracting insights from such data. To address the computational resource constraints often encountered in research settings, we propose a novel model for DNA sequence analysis that achieves a balance between computational efficiency and predictive accuracy. This model, distinguished by its compact size, reduced training steps, and high-quality vocabulary, demonstrates performance that matches or surpasses state-ofthe-art models across various downstream tasks. 

Additionally, we introduce a command-line toolkit designed to streamline the application of machine learning techniques to biological sequence data. This pipeline facilitates data preprocessing and enables the identification of biologically relevant patterns in diverse sequence datasets, thereby making advanced computational methods accessible to researchers from noncomputational backgrounds. To support transparency and usability, we provide metrics as interactive visualizations, enabling users to explore and evaluate model performance effectively. Detailed explanation of the methods and usage is also included as a part of the toolkit. The toolkit is designed with extensibility in mind, and we actively encourage community contributions to further enhance its capabilities. By lowering the barriers to utilizing machine learning for biological data analysis, we aim to empower researchers to pose and address novel questions within the context of large biological datasets. 

489 

## **5 Methods** 

490 The methods section is divided into two parts. 491 First, we discuss the development of a generic 492 foundation model for genomic sequences that we 493 named “ _genomicBERT_ ”. Next, we discuss our 494 genome language toolkit called “genomeNLP” 495 that packages _genomicBERT_ along with other 496 required steps of a NLP and deep learning based 497 pipeline for genomic data classification. 

8 

bioRxiv preprint doi: https://doi.org/10.1101/2023.05.31.542682; this version posted April 4, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

**==> picture [512 x 341] intentionally omitted <==**

**Fig. 4** : Difference between keyword based and data-driven tokenisation. Both approaches are implemented in our genomeNLP package. 

## **Data** 

## 498 

515 

516 499 For building the foundation _genomicBERT_ model 517 500 the raw FASTA files were downloaded from 518 501 https://ftp.ensembl.org/pub/release-76/gtf/ 519 502 homo ~~s~~ apiens/Homo ~~s~~ apiens.GRCh38.76.gtf.gz 503 and sequences from 24 different chromosomes 520 521 504 were used as input for building the foundation 505 model. The data used for validation is listed in 522 523 506 the table(3) below. 524 

507 1. Regulatory Elements Data 

525 

508 We focused on human regulatory sequences 526 509 containing TFBS that could come from pro527 510 moter or enhancer regions. The sequence 528 511 locations were identified from JASPAR 529 512 database (https://frigg.uio.no/JASPAR/ 530 513 JASPAR ~~T~~ FBSs) [36] to prepare the positive 531 514 set. Specifically, we extracted 100 bp region on 532 

either sides of TFBS start and end location to prepare the positive sequence data and an equal number of human coding sequence were sampled from human genome build GRCh38. 2. Long non-coding Transcripts Data 

We used positive lncRNA sequence data from a previously published curated set [37] where annotations from multiple lncRNA repositories were combined. Our negative data included equal number of coding transcripts from human release v34 (GRCh38.p13). 3. Mouse ChIP-seq Data 

We chose a publicly available mouse ChIP-seq data to investigate include data on long range regulatory interaction specifically focusing on DNase I hypersensitivity, transcription factor binding, and chromatin modifications. We downloaded this 

9 

bioRxiv preprint doi: https://doi.org/10.1101/2023.05.31.542682; this version posted April 4, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

|Data|Description|Min, Max sequence<br>Length in bps|Number<br>of<br>Samples|
|---|---|---|---|
|Regulatory sequences containing TFBS [36]|Identifes<br>human<br>sequences as having<br>TFBS (non-coding<br>regions)|200, 1000|10000|
|Long non-coding RNA and mRNA [37]|Classifes<br>RNAs<br>into<br>lncRNA<br>or<br>mRNA sequences|202, 9996|1174|
|Mouse ChIP-seq [38]|Classifes sequences<br>capture<br>by<br>ChIP<br>sequencing|200, 9421|8350|
|Transcriptomics Data [37]|Classifes<br>between<br>coding<br>and<br>non-<br>coding<br>transcripts<br>of fruit fy|200, 9999|3093|
|Promoter-non Promoter [39]|Classifes<br>bacte-<br>rial<br>sequences<br>as<br>promoter and non-<br>promoter|81,81|6764|



**Table 3** : Validation data used for downstream tasks 

- 533 data from http://genome.ucsc.edu/cgi-bin/ 560 sequence categories without prior knowledge of 534 hgFileUi?db=mm9&g=wgEncodeSydhTfbs ( 561 motifs. 535 GEO ID GSM912922, accessed in December 536 2024). We only used narrow peak data pri562 **Preprocessing and tokenisation** 537 marily focusing on long-range chromatin mod538 ifications and TFBS as positive samples and 563 There are two types of tokenisation approaches in 539 non-overlapping sequences of similar length as 564 language models; rule based and data driven. Rule 540 negative sequence class. [38] 565 based approach consists of k-mer based meth- 

There are two types of tokenisation approaches in language models; rule based and data driven. Rule based approach consists of k-mer based methods where each sentence is split into tokens of a predefined k-length with or without overlapping. The main issue with k-mer tokenisation is that it does not capture any semantic relationship between the generated tokens as well as generates much larger sized vocabulary that adds to the computational complexity of the pipeline. The data-driven tokenisation approaches consists of techniques such as BPE [41], Unigram [42] and Wordpiece [43] 

- 540 sequence 541 4. Fruit fly trasnscripts data 566 542 Similar to the lncRNA dataset, we curated 567 543 non-coding RNAs as positive samples and cod568 544 ing transcripts as negative samples for fruit fly 569 545 from the Ensembl database. 570 

   5. Promoter Data 571 

- 546 

- 547 Promoters are important modulators of 572 548 gene expression, and contain short informa573 549 tion rich motifs that provide binding sites 574 550 for regulatory proteins and co-factors. Bac575 551 terial promoter dataset was selected from a 576 552 previous study [39]. This data was originally 577 553 collected from RegulonDB [40] for _E. coli_ . 578 554 The sequences were divided into 81-bp frag579 555 ments. Using CD-HIT with a threshold of 580 556 0.85, redundant sequences were removed. The 581 557 dataset consists of 3382 promoters and 3382 582 558 non-promoters sequences. Our aim is to clas583 559 sify sequences into promoter and non-promoter 584 585 

With an aim to capture the most frequent and sufficiently diverse subwords, we employed the Unigram language model [27] that creates the vocabulary using a probabilistic and loss computation method. The unigram language model provides a subword segmentation that can be seen as a probabilistic mixture of characters, subwords and word segmentation [42]. BPE and Unigram are expected to have similar results, however since the unigram tokeniser is based on probabilistic 

10 

bioRxiv preprint doi: https://doi.org/10.1101/2023.05.31.542682; this version posted April 4, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

586 model, it’s more flexible and can output multiple 623 587 subword segments at character-level along with 624 588 their probabilities. 625 589 The probability of a subword sequence 626 627 

_x_ = ( _x_ 1 _, . . . , xM_ ) 628 

629 

590 is derived as the product of the subword occur630 591 rence probabilities _p_ ( _xi_ ) using the equation (1) 631 592 where V is the vocabulary set. 632 

633 

DNA data for dynamically updating the vocabulary. The maximum token length is set as 16 and _vocab size_ as 4096. The Unigram tokenisation involves treating each word or character as a separate token. This enables character level modelling which is specially useful for analysing nucleotide level pairing interactions of sequences. Unigram is also less computationally expensive algorithm as compared to BPE and is known to produce more stable and consistent vocabulary due to the nature of the algorithm. 

**==> picture [208 x 43] intentionally omitted <==**

**==> picture [248 x 139] intentionally omitted <==**

599 where ‘L’ is the maximum likelihood, and p(x) 645 600 is the hidden variables. Figure 5(a) depicts the 646 601 unigram approach for DNA sequence. 647 602 Before tokenisation the sequences are split into 648 603 chunks of 1400 nucleotides to achieve _max-seq-_ 649 604 _length_ of 256 using the _genomicBERT_ tokeniser. 650 ” 605 The tokeniser contains special tokens of _< s >_ 651 ” ” ” 606 _,_ ” _< /s > ,_ ” _< unk > ,_ ” _< pad >_ 652 ” 607 _,_ ” _< mask >_ ”. The reverse complement of the 653 608 sequences are also added to the training dataset 654 609 to account for any pairing of sequences. We keep 655 610 pre-processing to minimal to keep the maximum 656 611 biological information intact. 657 612 To construct a genome-specific tokenizer, the 658 613 process begins with a single chromosome or con659 614 tig. The tokenizer’s vocabulary is then iteratively 660 615 refined and expanded through further pretraining 661 616 on the remaining chromosomes or contigs. Specifi662 617 cally, we start by initialising the unigram tokeniser 663 618 using sentence-piece package [26] for one of the 664 619 chromosome files and generated the tokeniser and 665 620 saved this as _intial_ ~~_v_~~ _ocab_ . For the remaining chro666 621 mosome, we initialise the unigram vocab from 667 622 _intial_ ~~_v_~~ _ocab_ and repeated the process for entire 668 

## **Pretraining the** _**genomicBERT**_ 

We use the BERT architecture as a baseline to our pipeline. MosaicBERT [28] is an enhanced version of BERT architecture to make the pretraining process faster. It implies ALiBi, FlashAttention, GatedLinearUints and Low Precision LayerNorm techniques to improve the pretraining of MLMs. The methods like rotatory positional embeddings in BERT, exhibit poor quality when applied to real data which is longer than the training data. ALiBi handles this issue by adding positional information to the attention using non learned biases which is a static set. Using this property, genomicBERT can be finetuned on different DNA sequences of length greater than 1400 nucleotides on which the model was initially pretrained. Flash attention helps to calculate the attentions in the BERT architecture in a more memory and time efficient way which help to significantly reduce the pretraining of the model. Additionally, LayerNorm operation is bfloat16 precision instead of the typical float32 precision in the MosiacBERT architecture. Due to these modifications in architecture, MosaicBERT-Base reaches higher accuracy faster than BERT-Base despite having more parameters than BERT. 

The BERT MLM process involves replacing random words in a text with a [MASK] token and then learns to predict the original words. Using MosaicBERT, we have pretrained the MLM with 10% masking using the unigram tokeniser file 5(b). The detailed setting of the experiment is provided in the below Table 4. Additional details are also available in Supplementary ( Figures S1 to S2 ) 

11 

bioRxiv preprint doi: https://doi.org/10.1101/2023.05.31.542682; this version posted April 4, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

**==> picture [500 x 223] intentionally omitted <==**

**Fig. 5** : (a) Unigram tokenisation process using probabilistic model to create final vocabulary (b) _genomicBERT_ architecture involving pretraining and model building. 

|Parameter|Value|
|---|---|
|Mask ratio|10%|
|Batch size|2000|
|Seq length|256(1400 Ns)|
|Steps|10k|
|_β_1|0.9|
|_β_2|0.98|
|_ϵ_|1.00E-06|
|weight decay|R1.00E-02|
|optimizer|adamw|
|Learning rate|5.0e-4|
|warmup|R0.06dur|



682 The pipeline employs the empirical tokenisa683 tion approach as described in the Methods (5) 684 section. In all cases, resulting tokens were mapped 685 to unique integers (InputIDs) as a base step before 686 further data transformations into the final input 687 format which the model accepts for training. Data 688 is then assigned into training, testing, and valida689 tion buckets for future use and stored on disk as 690 csv, json and parquet files. Each file type contains 691 the same information, but are formatted in both 692 human readable and machine readable formats for 693 user convenience. The pipeline also packages sim694 ple and easy to use command line utilities for 695 training, hyper parameter tuning and interpreta696 tion of the model. The pipeline allows one to select 697 between multiple rule-based and deep learning 698 models to run and compare. 

**Table 4** : Hyper parameters used for _genomicBERT_ pre-training 

## **The genomeNLP pipeline** 

669 

- 670 We packaged a pipeline with a specific focus on 699 671 user-friendliness, high-level abstraction, intuitive 700 672 visualisations [44] and open-source licensing. In 701 673 addition, we present a systematic review of multi702 674 ple case studies using our package. This package, 703 675 currently available through anaconda [45] and 704 676 Git repositories, is intended to be extended and 677 built on, with any open source software develop705 

- 678 ers welcome to contribute and add methods to the 679 library. This section details about the genomeNLP 706 680 pipeline is useful for data scientists working in 707 681 biological data. 708 

For completeness we also allow for a rule-based conventional tokenisation option as part of our workflow. Since “word” delimiters are not consistently defined in biology, we arbitrarily split the sequence into equal length blocks known as k-mers on a sliding window. 

## **Model Interpretability** 

To understand how our model captures biologically meaningful information, we employed _transformers interpret_ [46] to analyze the attributions 

- 708 

12 

bioRxiv preprint doi: https://doi.org/10.1101/2023.05.31.542682; this version posted April 4, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

- 709 of individual tokens in downstream tasks. By map748 710 ping tokens with high attribution scores to biolog749 

- 711 ically significant motifs, we assessed whether the 750 

- 712 model effectively identifies key features from the 751 

- 713 dataset. Transformers Interpret [46], a package 752 

- 714 built on Captum, focuses on natural language pro753 

- 715 cessing (NLP) tasks, providing streamlined word 754 

- 716 attributions and visualizations for sequence classi717 fication models. An important feature of Captum 755 756 

- 718 is its support for Integrated Gradients (IG) [47] 757 

- 719 and Layer Integrated Gradients (LIG). LIG com720 putes attributions by integrating gradients with 721 respect to layer inputs or outputs along a straight758 722 line path from baseline to the input layer activa759 723 tions, offering a detailed understanding of model 760 724 behavior. With its user-friendly design philosophy, 725 similar to Hugging Face’s Transformers, _trans-_ 

- 726 _formers interpret_ enables researchers to generate 761 727 interpretability outputs with minimal code. 

762 

**==> picture [230 x 40] intentionally omitted <==**

766 

728 Above formula denotes IG along the i - th 767 729 dimension of input X. Alpha is the scaling coeffi768 730 cient. 

769 

770 

## **6 Abbreviations** 

731 771 

772 

- 732 Byte Pair Encoding (BPE), Natural language 

   - Processing (NLP), Deep learning (DL), Bidirec- 

- 733 

773 

- 734 tional encoder representations from transformers 735 (BERT). 

774 

775 

## **Declarations** 

736 776 

777 

## **Ethics approval** 

778 

737 

779 

- Not applicable. 

738 

780 

781 

## **Clinical trial number** 

739 

- Not applicable 

740 

782 

783 

## **Availability of data and materials** 

741 

784 

- 742 Source DNA data was obtained from asso785 743 ciated genomic assemblies for _Homo sapiens_ 786 744 **Homo sapiens.GRCh38.76** . Code associated 787 745 with this project is located in https://gitlab.com/ 788 

- 746 tyagilab/genomenlp. For full details on data and 789 747 code please refer to Methods. 790 

## **Code availability** 

Git repository link and documentation: https: //gitlab.com/tyagilab/genomenlp. Detailed documentation is available in the same repository and is also hosted online with case studies: https://genomenlp.readthedocs.io/en/latest/ index.html. A python package is available for download and install via conda or mamba through: **mamba install -c tyronechen -c conda-forge genomenlp** . 

## **Competing interests** 

The authors declare that they have no competing interests. 

## **Funding** 

T.C. was supported by an Australian Government Research Training Program (RTP) Scholarship and Monash Faculty of Science Dean’s Postgraduate Research Scholarship. N.V was supported by RMIT International Tuition Fee Scholarship (RRITFS) and STEM Scholarship. S.T. acknowledges support from Early Mid-Career Fellowship by Australian Academy of Science and Australian Women Research Success Grant at Monash University. A.Y.P. and S.T. acnowledge MRFF funding for the SuperbugAI flagship. 

## **Authors’ contributions** 

T. C., N. V.: Methodology, Software, Data Curation, Writing- Original draft preparation, WritingReviewing and Editing, Visualisation, Investigation, Validation. N. T., E.C: Software, WritingOriginal draft preparation. A. P.: Supervision. S. T.: Conceptualisation, Methodology, WritingOriginal draft preparation, Writing- Reviewing and Editing, Supervision. 

## **Acknowledgments** 

This work was supported by the MASSIVE HPC facility (www.massive.org.au) and RMIT RACE Platform. We acknowledge the helpful discussions and compute resources from the Monash eResearch Platform and Monash Bioinformatics Platform. We thank Yashpal Ramakrishnaiah for helpful suggestions on package management, code architecture and documentation hosting online. 

13 

bioRxiv preprint doi: https://doi.org/10.1101/2023.05.31.542682; this version posted April 4, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

791 We thank Jane Hawkey for advice on recover834 motif mining. Briefings in Bioinformatics. 792 ing deprecated bacterial protein identifier map835 2021;22(4):bbaa229. 793 pings in NCBI. We thank Andrew Perry and 794 Richard Lupat for helping resolve an issue with 836 [9] Akiyama M, Sakakibara Y. Informative RNA 795 the package building process. BioRender was used 837 base embedding for RNA structural align796 to create many figures in this publication. We 838 ment and clustering by deep representation 797 acknowledge and pay respects to the Elders and 839 learning. NAR genomics and bioinformatics. 798 Traditional Owners of the land on which our four 840 2022;4(1):lqac012. 799 Australian campuses stand. 

   - [9] Akiyama M, Sakakibara Y. Informative RNA base embedding for RNA structural alignment and clustering by deep representation learning. NAR genomics and bioinformatics. 2022;4(1):lqac012. 

- 841 [10] Waterman MS. [52] Computer analysis of 842 nucleic acid sequences. In: Methods in enzy843 mology. vol. 164. Elsevier; 1988. p. 765–793. 

## **References** 

## 800 

- 801 [1] Jumper J, Evans R, Pritzel A, Green T, 802 Figurnov M, Ronneberger O, et al. Highly 803 accurate protein structure prediction with 804 AlphaFold. Nature. 2021;596(7873):583–589. 

   - [11] Crusoe MR, Alameldin HF, Awad S, Boucher E, Caldwell A, Cartwright R, et al. The khmer software package: enabling efficient nucleotide sequence analysis [version 1; referees: 2 approved, 1 approved with reservations]. F1000research. 2015;. 

- 844 

- 845 

- 846 

847 

   - 848 

- [2] Angermueller C, P¨arnamaa T, Parts L, Stegle O. Deep learning for computational biology. Molecular systems biology. 2016;12(7):878. 

805 

849 

806 

- [12] Brown CT, Irber L. sourmash: a library for MinHash sketching of DNA. Journal of open source software. 2016;1(5):27. 

807 

   - 850 

   - 851 

- 808 [3] Li Y, Shi W, Wasserman WW. Genome-wide 809 prediction of cis-regulatory regions using 810 supervised deep learning methods. BMC 811 bioinformatics. 2018;19(1):1–14. 

852 

   - [13] Ng P. dna2vec: Consistent vector representations of variable-length k-mers. arXiv preprint arXiv:170106279. 2017;. 

- 853 

- 854 

855 

- 812 [4] Yang C, Yang L, Zhou M, Xie H, Zhang C, 813 Wang MD, et al. LncADeep: an ab initio 814 lncRNA identification and functional anno815 tation tool based on deep learning. Bioinfor816 matics. 2018;34(22):3825–3834. 

   - [14] Ji Y, Zhou Z, Liu H, Davuluri RV. DNABERT: pre-trained Bidirectional Encoder Representations from Transformers model for DNA-language in genome. Bioinformatics. 2021 02;37(15):2112–2120. https: //doi.org/10.1093/bioinformatics/btab083. 

- 856 

- 857 

- 858 

- 859 

860 

- 817 [5] Chen T, Tyagi S. Integrative compu818 tational epigenomics to build data-driven 819 gene regulation hypotheses. GigaScience. 820 2020;9(6):giaa064. 

861 

- [15] Salton G, Buckley C. Term-weighting approaches in automatic text retrieval. Information processing & management. 1988;24(5):513–523. 

862 

863 

864 

- 821 [6] Wang S, Celebi ME, Zhang YD, Yu X, Lu S, 822 Yao X, et al. Advances in data preprocess823 ing for biomedical data fusion: An overview 824 of the methods, challenges, and prospects. 825 Information Fusion. 2021;76:376–421. 

865 

   - [16] Mikolov T, Chen K, Corrado G, Dean J. Efficient estimation of word representations in vector space. arXiv preprint arXiv:13013781. 2013;. 

- 866 

867 

868 

869 

- 826 [7] Ramakrishnaiah Y, Macesic N, Webb GI, 827 Peleg AY, Tyagi S. HR-QC: A stream870 828 lined pipeline for automated electronic health 871 829 records standardisation and preprocessing to 872 830 predict clinical outcomes. Journal of biomed873 831 ical informatics. 2023;. 

- [17] Chen T, Guestrin C. Xgboost: A scalable tree boosting system. In: Proceedings of the 22nd acm sigkdd international conference on knowledge discovery and data mining; 2016. p. 785–794. 

874 

- 832 [8] He Y, Shen Z, Zhang Q, Wang S, Huang 833 DS. A survey on deep learning in DNA/RNA 

14 

bioRxiv preprint doi: https://doi.org/10.1101/2023.05.31.542682; this version posted April 4, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

- 875 [18] Breiman L. Random forests. Machine learn918 [27] Kudo T. Subword regularization: Improv876 ing. 2001;45:5–32. 919 ing neural network translation models with 920 multiple subword candidates. arXiv preprint 

- 877 [19] Rumelhart DE, Hinton GE, Williams RJ. 921 arXiv:180410959. 2018;. 

- 877 [19] Rumelhart DE, Hinton GE, Williams RJ. 921 arXiv:180410959. 2018;. 878 Learning internal representations by error 879 propagation. California Univ San Diego La 922 [28] Portes J, Trott AR, Havens S, King 880 Jolla Inst for Cognitive Science; 1985. 923 D, Venigalla A, Nadeem M, et al. 924 MosaicBERT: A Bidirectional Encoder 

- 881 [20] Devlin J, Chang MW, Lee K, Toutanova K. 925 Optimized for Fast Pretraining. NeuRIPS 882 Bert: Pre-training of deep bidirectional trans926 https://openreviewnet/pdf?id=5zipcfLC2Z. 883 formers for language understanding. arXiv 927 2023;. 

- 881 [20] Devlin J, Chang MW, Lee K, Toutanova K. 925 882 Bert: Pre-training of deep bidirectional trans926 883 formers for language understanding. arXiv 927 884 preprint arXiv:181004805. 2018;. 

- 928 [29] Zhang Y. In: Dubitzky W, Wolkenhauer 

- 885 [21] Dalla-Torre H, Gonzalez L, Revilla JM, Car929 O, Cho KH, Yokota H, editors. Pre-miRNA. 886 ranza NL, Grzywaczewski AH, Oteri F, et al. 930 New York, NY: Springer New York; 2013. p. 887 The Nucleotide Transformer: Building and 931 1735–1736. Available from: https://doi.org/ 888 Evaluating Robust Foundation Models for 932 10.1007/978-1-4419-9863-7 ~~3~~ 23. 889 Human Genomics. bioRxiv. 2023;https:// 890 doi.org/10.1101/2023.01.11.523679. 933 [30] Institute EB.: Available from: https:// 934 . 

   - [30] Institute EB.: Available from: https:// rnacentral.org/. 

- 891 [22] Zhou Z, Ji Y, Li W, Dutta P, Davuluri 892 R, Liu H.: DNABERT-2: Efficient Founda935 893 tion Model and Benchmark For Multi-Species 936 894 Genome. 937 938 

   - [31] Shi W, Zhou W, Zhang B, Huang S, Jiang Y, Schammel A, et al. Structural basis of bacterial _σ_[28] -mediated transcription reveals roles of the RNA polymerase zinc-binding domain. The EMBO Journal. 2020;39(14):e104389. https://doi.org/10.15252/embj.2020104389.. 

- 895 [23] Shibata Y, Kida T, Fukamachi S, Takeda 939 The EMBO Journal. 2020;39(14):e104389. 896 M, Shinohara A, Shinohara T, et al. Byte 940 https://doi.org/10.15252/embj.2020104389.. 897 Pair encoding: A text compression scheme 898 that accelerates pattern matching. Technical 941 [32] Sharma S, Pant P, Arya R, Jayaram B, 899 Report DOI-TR-161. 1999;. 942 Kumar Das H. Bases immediate upstream 943 of the TATAAT box of the sigma 70 pro- 

- 900 [24] Fishman V, Kuratov Y, Petrov M, 944 moter of _Escherichia coli_ significantly influ901 Shmelev A, Shepelin D, Chekanov N, 945 ence the activity of a model promoter by 902 et al. GENA-LM: A Family of Open946 altering the bending angle of DNA. Gene. 903 Source Foundational Models for Long 947 2023;851:146968. https://doi.org/10.1016/j. 904 DNA Sequences. bioRxiv. 2023;https: 948 gene.2022.146968. 905 //doi.org/10.1101/2023.06.12.544594. 906 https://www.biorxiv.org/content /ear949 [33] Charlier D, Piette J, Glansdorff N. IS3 can 907 ly/2023/06/13/2023.06.12.544594.full.pdf. 950 function as a mobile promoter in E. coli. 951 Nucleic Acids Research. 1982;10(19):5935– 

- 908 [25] Nguyen E, Poli M, Faizi M, Thomas A, Birch952 5948. https://doi.org/10.1093/nar/10.19. 909 Sykes C, Wornow M, et al.: HyenaDNA: 953 5935. 910 Long-Range Genomic Sequence Modeling at 911 Single Nucleotide Resolution. Available from: 954 [34] Wang LH, Chmelik R, Nirenberg M. 912 https://arxiv.org/abs/2306.15794. 955 Sequence-specific DNA binding by the 

   - [34] Wang LH, Chmelik R, Nirenberg M. Sequence-specific DNA binding by the vnd/NK-2 homeodomain of Drosophila. Proceedings of the National Academy of Sciences of the United States of America. 2002;99(20):12721–12726. https://doi.org/ 10.1073/pnas.202461199. 

- 956 

- 913 [26] Kudo T, Richardson J. Sentencepiece: A 957 914 simple and language independent subword 958 915 tokenizer and detokenizer for neural text pro959 916 cessing. arXiv preprint arXiv:180806226. 960 917 2018;. 

15 

bioRxiv preprint doi: https://doi.org/10.1101/2023.05.31.542682; this version posted April 4, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

Papers). Melbourne, Australia: Association for Computational Linguistics; 2018. p. 66– 75. Available from: https://aclanthology.org/ P18-1007. 

- 961 [35] Wade KE, Chen L, Deng C, Zhou G, Hu 1006 962 P. Investigating alignment-free machine 1007 963 learning methods for HIV-1 subtype clas1008 964 sification. Bioinformatics Advances. 2024 1009 965 07;4(1):vbae108. https://doi.org/10.1093/ 966 bioadv/vbae108. 1010 

   - 1010 [43] Wu Y. Google’s neural machine translation 1011 system: Bridging the gap between human 1012 and machine translation. arXiv preprint 1013 arXiv:160908144. 2016;. 

- 967 [36] Database J.: JASPAR: The Comprehen1012 968 sive Transcription Factor Binding Profiles 1013 969 Database. Accessed: 2024-12-20. https:// 970 jaspar.elixir.no/. 1014 

   - 1014 [44] Biewald L. Experiment tracking with weights 1015 and biases, software available from wandb. 1016 com (2020). URL https://www wandb com. 1017 2020;. 

- 971 [37] Ramakrishnaiah Y, Morris AP, Philip JDM, 1016 com (2020). URL https://www wandb com. 972 Kuhlmann L, Tyagi S. Linc2function: A 1017 2020;. 973 Comprehensive Pipeline and Webserver 974 for Long Non-Coding RNA (lncRNA) 1018 [45] : Anaconda Software Distribution. Anaconda 975 Identification and Functional Predic1019 Inc. Available from: https://docs.anaconda. 976 tions Using Deep Learning Approaches. 1020 com/. 977 Epigenomes. 2023;https://doi.org/https: 978 //doi.org/10.3390/epigenomes7030022. 1021 [46] Pierse CD.: Transformers Interpret: Explain- 

      - [46] Pierse CD.: Transformers Interpret: Explainability for Transformer Models in NLP. Accessed: December 13, 2024. Available from: https://github.com/cdpierse/ transformers-interpret. 

   - 1021 1022 

- 979 [38] Yue F, Cheng Y, Breschi A, Vierstra J, Wu 1023 980 W, Ryba T, et al. A comparative encyclope1024 981 dia of DNA elements in the mouse genome. 1025 982 Nature. 2014 Nov;515(7527):355–364. https: 1026 

- 983 //doi.org/10.1038/nature13992. 

      - [47] Sundararajan M, Taly A, Yan Q. Axiomatic attribution for deep networks. In: Proceedings of the 34th International Conference on Machine Learning - Volume 70. ICML’17. JMLR.org; 2017. p. 3319–3328. 

   - 1027 

- 984 [39] Le NQK, Ho QT, Nguyen VN, Chang 1028 985 JS. BERT-Promoter: An improved 1029 986 sequence-based predictor of DNA pro1030 987 moter using BERT pre-trained model and 988 SHAP feature selection. Computational 989 Biology and Chemistry. 2022;99:107732. 1031 990 https://doi.org/https://doi.org/10.1016/j. 1032 

- 991 compbiolchem.2022.107732. 

## **7 Supplementary Material** 

The advantages and limitations of different tokenisation apporaches are discussed in table 1. 

- 1033 

The pretraining metrics of _genomicBERT_ are captured in the figure S1. As expected the language perplexity, cross entropy are decreasing during the pretraining. Total time taken for the pretraining is 15 hours (Figure S1 (c)). Additionally, the GPU usage for pretraining are visualized in Figure S2 (a), (b). 

- 992 [40] RegulonDB Team.: RegulonDB: A Compre1034 993 hensive Database of Transcriptional Regula1035 994 tion in Escherichia coli. Accessed: 2024-12-13. 1036 995 https://regulondb.ccg.unam.mx/. 1037 

   - 1038 

- 996 [41] Sennrich R, Haddow B, Birch A.: Neural 1039 997 Machine Translation of Rare Words with 1040 998 Subword Units. Available from: https:// 1041 999 arxiv.org/abs/1508.07909. 1042 

Furthermore, the GenomeNLP workflow is depicted in figure S3. It implies the use of a tokenisation approach, creating the dataset similar to hugging face format and finetuning using BERT with hyper parameter sweeps to select the best parameters. Final step is the evaluation and visualization using Wandb. 

   - 1043 

- 1000 [42] Kudo T. Subword Regularization: Improv1044 1001 ing Neural Network Translation Models with 1045 1002 Multiple Subword Candidates. In: Gurevych 1046 1003 I, Miyao Y, editors. Proceedings of the 1047 1004 56th Annual Meeting of the Association for 1048 1005 Computational Linguistics (Volume 1: Long 1049 

We also also include more analysis from _genomicBERT_ finetuning for RNA data. Table 

16 

bioRxiv preprint doi: https://doi.org/10.1101/2023.05.31.542682; this version posted April 4, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

- 1050 S2 compares the number of tokens generated for 

1051 different sets of training data from k-mer and uni- 

1052 gram tokeniser. Figure S4 shows distribution of 

1053 empirical token length in different sets of data as 1054 denoted by the S2. 

17 

bioRxiv preprint doi: https://doi.org/10.1101/2023.05.31.542682; this version posted April 4, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

**==> picture [512 x 358] intentionally omitted <==**

**Fig. S1** : Pretraining metrics analysis.(a) Language perplexity (b) Language cross entropy (c) time taken for the analysis 

**==> picture [512 x 149] intentionally omitted <==**

**Fig. S2** : (a) Pretraining GPU Power Usage (a) GPU memory utilisation 

18 

bioRxiv preprint doi: https://doi.org/10.1101/2023.05.31.542682; this version posted April 4, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

**==> picture [512 x 115] intentionally omitted <==**

**Fig. S3** : Empirical Token + BERT Workflow 

**==> picture [341 x 171] intentionally omitted <==**

**Fig. S4** : Distribution of Empirical Tokens - Length vs Count 

19 

bioRxiv preprint doi: https://doi.org/10.1101/2023.05.31.542682; this version posted April 4, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

|**Examples or published methods**|_[“hello”, “world”] →[[0 0 0 0 1], [0 0 0 1_<br>_0]]_|_[“hello”, “world”] →[0, 1]_|_[“hello”, “world”] →[0, 1] (0, 0)_|_[“hello”, “world”] →[0, 1] (0, 0); [“hello”,_<br>_“moon”] →[0, 2] (1, 1)_|_[“hello”, “world”] →[0]_|Count vectorisation [16], TF-IDF [15]|
|---|---|---|---|---|---|---|
|**Limitations**|Unrealistic compute<br>time especially with<br>large<br>vocabulary<br>sizes|Base transformation<br>which<br>many<br>other<br>data representations<br>are built on.|Compatible<br>with<br>specifc<br>architec-<br>tures,<br>sequence<br>length is limited.|Situational,<br>used<br>mostly in comparing<br>two sentences in a<br>question and answer<br>context.|Low<br>level<br>informa-<br>tion<br>is<br>lost,<br>situa-<br>tional usage.|Positional and con-<br>textual<br>information<br>is lost. Inefective on<br>tokens absent from<br>vocabulary.|
|**Advantages**|Intuitive|Intuitive, concise and<br>fast|Positional<br>informa-<br>tion is accounted for<br>during training|Allows<br>comparison<br>of<br>multiple<br>token<br>groups|Faster than individ-<br>ual tokens|Intuitive<br>and<br>fast,<br>often sufcient even<br>with information loss|
|**Strategy**|Each token is<br>represented as<br>a sparse vec-<br>tor|Each token is<br>mapped to a<br>unique value|Each<br>token<br>position<br>is<br>recorded|Each<br>token<br>type<br>is<br>recorded<br>in<br>the<br>context<br>of<br>multi-<br>ple<br>group<br>comparisons|A<br>group<br>of<br>tokens<br>or<br>sequences<br>(such<br>as<br>a<br>sentence)<br>is<br>assigned<br>a<br>value.|Encoded<br>tokens<br>are<br>mapped<br>to<br>frequencies<br>or<br>weighted<br>frequencies|
|**Type**|Token Encod-<br>ing (one-hot)|Token Encod-<br>ing (ordinal)|Token<br>Encoding<br>(positional)|Token Encod-<br>ing (type)|Token Encod-<br>ing (group)|Dataset<br>Encoding<br>(frequency)|



20 

|bioRxiv preprint|bioRxiv preprint|bioRxiv preprint|doi:<br>|this version posted April 4,<br>;<br>https://doi.org/10.1101/2023.05.31.542682<br>|this version posted April 4,<br>;<br>https://doi.org/10.1101/2023.05.31.542682<br>|this version posted April 4,<br>;<br>https://doi.org/10.1101/2023.05.31.542682<br>|The copyright holder for this preprint<br>2025.|The copyright holder for this preprint<br>2025.|
|---|---|---|---|---|---|---|---|---|
|(which||was not certified|||by|peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is|||
|||||||CC-BY-NC-ND 4.0 International<br>made available under a|.<br>license||
||**Type**<br>**Strategy**<br>**Advantages**<br>**Limitations**<br>**Examples or published methods**|Dataset<br>Encoding<br>(embedding)<br>Encoded<br>tokens<br>are<br>mapped<br>as<br>Preserves<br>semantic<br>relationship between<br>language elements<br>Inefective on tokens<br>absent from vocabu-<br>lary.<br>CBOW [16], word2vec [16], dna2vec [13]|vectors<br>onto|n-dimensional|space|Sub-word<br>Tokenization<br>The<br>text<br>is<br>broken<br>down<br>into<br>subword<br>units<br>(or<br>n-gram<br>char-<br>acters).<br>The<br>most<br>com-<br>mon<br>tokens<br>are<br>assigned<br>unique<br>iden-<br>tifers,<br>while<br>less<br>fre-<br>quent<br>tokens<br>are<br>fur-<br>ther<br>divided<br>into<br>smaller<br>subword<br>units.<br>Preserves<br>semantic<br>relationship between<br>language elements<br>Can<br>increase<br>the<br>computational<br>cost<br>due<br>to<br>variable<br>length<br>BPE [27], Unigram [13]<br>**Table. S1**: Comparison of Tokenisation approaches: Tokens are frst recoded into a numeric form as a base. After this base step, more|sophisticated transformations can be applied. Positional and group encodings are common in deep learning, while vector and frequency<br>encodings are common in conventional machine learning.||



21 

bioRxiv preprint doi: https://doi.org/10.1101/2023.05.31.542682; this version posted April 4, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

|Data|Samples|Token count (Empirical)|K-mer Count(k=9)|
|---|---|---|---|
|SD1|1000/class|30721|221271|
|SD2|10000/class|279225|2216539|
|SD3|1,00,000/class|2882443|22192432|
|FULL|4,50,000|12694670|98049771|



**Table. S2** : Token counts : kmer9 vs Empirical 

22 

