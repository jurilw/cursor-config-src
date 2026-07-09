_RESEARCH ARTICLES_ 

Cite as: H. Zhang _et al_ ., _Science_ 10.1126/science.adr8470 (2025). 

**==> picture [64 x 13] intentionally omitted <==**

## **Deep generative models design mRNA sequences with enhanced translational capacity and stability** 

**He Zhang[1] , Hailong Liu[2] , Yushan Xu[3] †, Haoran Huang[2] , Yiming Liu[2] , Jia Wang[2] , Yan Qin[2] , Haiyan Wang[2] , Lili Ma[2] , Zhiyuan Xun[2] , Xuzhuang Hou[2] , Timothy K. Lu[4,5,6] *, Jicong Cao[1] *** 

1Raina Biosciences, Cambridge, MA, USA. 2Raina Biosciences, Beijing, China. 3Harvard T.H. Chan School of Public Health, Harvard University, Cambridge, MA, USA. 4Department of Biological Engineering, Massachusetts Institute of Technology, Cambridge, MA, USA. 5Research Laboratory of Electronics, Massachusetts Institute of Technology, Cambridge, MA, USA.[6] Synthetic Biology Center, Massachusetts Institute of Technology, Cambridge, MA, USA. 

## **†Present address: Broad Institute of MIT and Harvard, Cambridge, MA, USA.** 

## ***Corresponding author. Email: caojicong@rainabio.com (J.C.); tim@lugroup.org (T.K.L.)** 

**Despite the success of mRNA COVID-19 vaccines, extending this modality to more diseases necessitates substantial enhancements. We present GEMORNA, a generative RNA model that utilizes Transformer architectures tailored for mRNA coding sequences (CDSs) and untranslated regions (UTRs), to design novel mRNAs with enhanced expression and stability. GEMORNA-designed full-length mRNAs exhibited up to a 41-fold increase in firefly luciferase expression compared to an optimized benchmark in vitro. GEMORNA-generated therapeutic mRNAs achieved up to a 15-fold enhancement in human erythropoietin (EPO) expression and substantially elicited antibody titers of COVID vaccine in mice. Additionally, GEMORNA’s versatility extends to circular RNA, substantially enhancing circular EPO expression and boosting anti-tumor cytotoxicity in CAR-T cells. These advancements highlight deep generative AI’s vast potential for mRNA therapeutics.** 

Messenger RNA (mRNA) vaccines have proven effective in preventing COVID-19 ( _1_ , _2_ ). There are numerous efforts to extend mRNA therapeutics to other indications ( _3_ , _4_ ), but stronger and longer-lasting protein expression is necessary for these applications to be successful ( _5_ ). Designing optimal mRNA sequences, including the coding sequences (CDSs) and untranslated regions (UTRs), is of paramount importance to realizing the broad potential of mRNA therapeutics via enhancing their translational capacity ( _6_ ), but remains challenging due to the extensive potential mRNA sequence space (Fig. 1A). Within this extremely large space, mRNAs exhibit wide differences in expression-related properties. Moreover, the presence of multiple optimization metrics with complex interdependencies, along with hidden objectives linked to implicit cellular mechanisms, adds to the complexity of this problem. 

In past decades, numerous efforts have sought to address the challenges of mRNA sequence optimization. Previous studies have demonstrated that optimizing nucleotide usage, such as GC content and U percentage, or codon usage, for example via the codon adaptation index (CAI), can enhance mRNA translation efficiency ( _7_ – _9_ ). However, these methods oversimplify the problem by prioritizing a single optimization objective, focusing primarily on local optimization of individual nucleotide and codons without considering sequence and structural context. To incorporate richer contextual information, deep learning-based models have been proposed for CDS optimization ( _10_ , _11_ ), both utilizing Long Short-Term Memory (LSTM) networks. However, these 

models face limitations due to LSTM’s insufficient capacity in processing long gene sequence and also inefficiencies arising from non-parallelized training, which constrain the training data size and hindering model generalizability ( _12_ ). A recent study incorporated structural features into the optimization objective, enabled global optimization via dynamic programming ( _13_ ), and demonstrated a 128-fold increase in antibody response to COVID-19 mRNA vaccines compared to a codon-optimized baseline. However, this algorithm has not been adapted to mRNA sequences with chemical modifications ( _13_ , _14_ ), resulting in mismatches and reduced effectiveness in designing sequences for therapeutic mRNAs ( _6_ , _15_ ). 

It has been challenging to design 5′ UTRs de novo since the mechanisms governing 5′ UTR regulation of mRNA translation are not fully understood. Recently, Zeng _et al_ . developed a 5′ UTR design approach based on minimizing 5′ UTR secondary structure that demonstrated enhanced translational efficiency in cell-based assays ( _16_ ). However, other factors that may influence initiation efficiency, such as mean ribosome load (MRL) and UTR-CDS interaction, were not considered ( _17_ ). Several groups have described machine learning-based methods for 5′ UTR design ( _18_ , _19_ ), which initially trained predictive models on labeled data and then incorporated them into genetic algorithms for 5′ UTR sequence evolution. These methods depend heavily on the reliability of the predictive models, and the evolutionary algorithms can be hindered by local optima. 

We developed generative models to design mRNA sequences with improved translational capacity. Drawing 

First release: 28 August 2025 

science.org 

( _Page numbers not final at time of first release_ ) 1 

parallels between human language and genetic language, we adapted the concept and architecture of generative models from text generation to mRNA design. Specifically, designing a CDS for a given protein is analogous to generating a translated sentence from its source language, and designing an UTR is akin to freely composing a poem with accurate grammar and semantics (fig. S1). The generative model GEMORNA, which stands for Generative models for RNA, is the core of our mRNA design process. By leveraging Transformer-based RNA language models specifically tailored for CDS and UTR, GEMORNA extracts key optimization features from gene sequences, ensuring that the generated mRNA sequences fall within a high-potency space (Fig. 1B). 

The effectiveness of GEMORNA-generated sequences was confirmed through extensive in vitro and in vivo experiments. We performed cell-based experiments to compare GEMORNA-generated CDSs and UTRs to a diverse set of widely used controls, including natural, algorithm-optimized, and commercial sequences expressing both reporter and therapeutic proteins. Based on these AI-designed CDSs and UTRs, our full-length mRNAs on various targets achieved substantial improvements in translational capability in vitro, as well as enhanced expression and immunogenicity in vivo. Moreover, GEMORNA’s versatility extends to circular RNA (circRNA) design. For example, we used GEMORNA to create CD19 chimeric antigen receptor (CAR)-expressing circRNAs and showed that non-virally transduced T cells exhibited substantially stronger tumor-killing efficacy compared to a patented circRNA benchmark ( _20_ ). Taken together, our generative AI models enable the de novo generation of linear and circular RNAs with enhanced translational capacity, and have the potential to improve the potency of mRNA drugs across a variety of therapeutic areas. 

## **GEMORNA-CDS: deep generative model for CDS design** 

We first sought to develop generative models for CDS design, as CDSs are the core of mRNA therapeutics and vaccines. Drawing upon the analogy between natural language translation and CDS design, we inferred that classical sequence-to-sequence (Seq2Seq) models ( _21_ ), originally designed for human language translation tasks, could be adapted for transforming genetic sequences. Specifically, we treated protein sequences as the source language and mRNA CDSs as the target language, utilizing a Transformer architecture ( _22_ ) with an encoder module to process protein information and a decoder module to generate CDS sequences. During training, natural CDS sequences were tokenized and fed into the decoder with a causal mask for teacher-forced learning, while the decoder outputted codon probability distributions in parallel (Fig. 2A). Cross-entropy loss was computed between input and output distributions and 

backpropagated to update model parameters. At inference, teacher-forced decoding was replaced with autoregressive decoding, employing strategies such as sampling, greedy search or beam search to generate diverse CDS sequences (Fig. 2B). We observed that some key features of GEMORNA-generated CDSs, such as CAI ( _9_ ) increased progressively from unbiased sampling to biased sampling and further with greedy and beam search decoding. This indicates that, despite being trained on natural CDSs, GEMORNA can generate sequences that deviate from natural ones (fig. S2). 

## _**GEMORNA CDSs demonstrate advantageous properties across multiple optimization-related features**_ 

Recent studies suggested that multiple features, including codon usage, GC content, and mRNA structure, should be considered for CDS optimization ( _23_ , _24_ ). Following this, we analyzed over 3,000 GEMORNA-generated CDSs, each corresponding to a mammalian protein produced via greedy decoding, and compared them to their natural, randomlygenerated and CAI-optimized counterparts across eight optimization-related properties (Fig. 2C). 

Regarding codon and nucleotide usage, GEMORNA CDSs exhibited higher CAI and GC content while maintaining lower rare codon rate and U percentage. These characteristics aligned with principles for designing therapeutics mRNAs that potentially promote translation efficiency and minimize unwanted innate immunogenicity ( _8_ , _25_ , _26_ ). Additionally, we found that GEMORNA-designed sequences consistently disfavor unstable codons, and lead to a higher correlation with codon stability coefficient (CSC) ( _27_ ) (fig. S3). GEMORNA was trained in an unsupervised manner without pre-screening sequences based on CAI, GC content, or U percentage thresholds, indicating that it autonomously learned codon and nucleotide usage through data-driven modeling. 

In terms of mRNA structure, GEMORNA-generated CDSs contained more secondary structures, reflected by lower minimum free energy (MFE), compared to natural sequences and CAI-based designs, yet exhibited fewer secondary structures than MFE-optimized sequences from LinearDesign (Fig. 2D and fig. S4). Notably, the length-normalized MFE of most GEMORNA CDSs fell within the range observed in endogenous mammalian CDSs. 

Although two individual codons may each have moderate frequencies, their joint occurrence could be infrequent due to inhibitory interactions, resulting in “unwanted codon pairs” ( _28_ , _29_ ). Notably, natural sequences tend to have low frequencies of unwanted codon pairs, while CAI-optimized sequences contain more unwanted codon pairs (Fig. 2C). In contrast, our AI-generated CDSs exhibited a marked reduction in the incidence of unwanted codon pairs. Furthermore, we observed that AI-designed CDSs contained fewer slippery sites ( _30_ , _31_ ), reducing the +1 ribosomal frameshifting frequency 

First release: 28 August 2025 

science.org 

( _Page numbers not final at time of first release_ ) 2 

(Fig. 2C). These findings confirm that the GEMORNA model has the capability to learn CDS patterns within a contextual framework. 

Beyond these features, we also examined the naturalness score, which captures more complex and implicit sequence patterns within mammalian CDSs. This score, adapted from the concept of perplexity in natural language processing, has been previously applied to gene sequences ( _32_ , _33_ ). Specifically, naturalness quantifies how well a CDS sequence aligns with the genetic patterns of the mammalian genome, as inferred by a language model. We observed that GEMORNAgenerated CDSs exhibited a higher naturalness score distribution compared to other control groups (Fig. 2C), suggesting that these sequences were more aligned with the mammalian genomes in the training data. 

The complexity of CDS optimization arises in part from the intricate interdependencies among optimization objectives. To analyze these interdependencies, we visualized them in two-dimensional plots (Fig. 2D). The CDSs from different sources formed district clusters in most 2D plots, suggesting varying patterns in sequential and structural features among random, natural and synthetic CDSs. The natural CDS clusters consistently shifted to the upper-right direction of the random CDS clusters, aligning with the trajectory of joint optimization of two objectives. This likely reflects a directional adaptation of mRNA sequences in mammals. Notably, CAIoptimized and GEMORNA-generated CDSs extended along these adaptive patterns, while GEMORNA CDSs were positioned farther from natural groups than CAI-optimized sequences. This suggests that GEMORNA assigned higher probabilities to mammalian-favored codons. In contrast, CDSs generated by the LinearDesign algorithm ( _13_ ) displayed distinct characteristics in most plots, highlighting how MFEdriven optimization diverged from broader mRNA patterns observed in nature. 

## _**Naturalness and other metrics correlate with experimentally validated expression and stability data**_ 

To establish a link between in silico metrics and in vitro CDS performance, we analyzed their correlations with expression and stability data from multiple sources. Specifically, we incorporated two independent datasets: (1) the Bicknell _et al_ . dataset, which assessed m1Ψ-modified exogenous mRNAs in human cells as well as mice ( _23_ ); (2) the Leppek _et al_ . dataset, which examined unmodified exogenous mRNAs in human cells ( _15_ ). We compared the correlations of various metrics with experimental data, including those shown in Fig. 2, C and D, as well as a joint metric (MFE-CAI) combining structure and codon optimality, following previous studies ( _13_ , _23_ , _34_ ). 

For the Bicknell dataset, most metrics, except for CAI, demonstrated strong correlations with expression and 

stability (Fig. 2E). Notably, naturalness score exhibited the strongest correlation, achieving _r_ values of 0.92 and 0.96 for in vitro half-life and in vivo expression, respectively. In contrast, for the Leppek dataset, overall correlations were lower. The nucleotide usage metrics showed the highest correlations, with U percentage correlating most at the 6-hour time point and GC content at 24 hours. This suggests that GC richness and U depletion are key factors in optimizing unmodified mRNAs, potentially due to the innate immune response triggered by exogenous uridines. 

We also incorporated an in-house dataset evaluating m1Ψmodified mRNAs encoding destabilized firefly luciferase (Fluc2P) in HEK293T cells. This dataset further confirmed that U percentage and naturalness were the most correlated factors with in vitro expression at 24 and 48 hours. On average, naturalness demonstrated the strongest correlation across different data sources, slightly surpassing nucleotide usage metrics (Fig. 2E). This suggests that GEMORNA’s ability to achieve zero-shot generation of mRNAs with high naturalness, along with other beneficial metrics, may contribute its success in generating mRNAs with strong performance. 

## _**GEMORNA-generated CDS demonstrated stronger and long-lasting expression**_ 

Next, we validated these results with Fluc2P, a luciferase variant with degradation-promoting mutations ( _35_ ). We first generated four CDS sequences, labeled from GMR-FL-CDS1 to GMR-FL-CDS4, using the GEMORNA-CDS model, employing both greedy and sampling decoding. These four CDSs were then compared against five controls: codon-optimized CDSs from online tools of GenScript (CAI-G) and IDT (CAII), a CAI- and structure-jointly optimized CDS from LinearDesign (LinearDesign) ( _13_ ), a deep-learning-based CDS from a biLSTM-CRF model (biLSTM-CRF) ( _10_ ), and a CDS from a commercially available vector (pGL4.11). Our AIdesigned CDSs exhibited up to a 20-fold improvement over biLSTM-CRF, and a 4.8-fold over pGL4.11 48 hours after transfection (Fig. 2F). Given the rapid degradation of destabilized luciferase post-production, the Fluc activity ratio at 48 hours relative to 24 hours was used as a metric to evaluate the in-cell stability of mRNA constructs. GEMORNAdesigned sequences exhibited higher Fluc activity ratio, suggesting they have greater in-cell stability (Fig. 2G). These experiments performed in HepG2 cells showed consistent results with those generated in HEK293T cells (fig. S5). 

## _**GEMORNA-UTR: deep generative model for UTR design**_ 

In addition to mRNA CDSs themselves, the UTR sequences that surround the CDSs play major roles in the performance of mRNA therapeutics and vaccines by controlling expression levels and mRNA stability ( _36_ , _37_ ). We built the 

First release: 28 August 2025 

science.org 

( _Page numbers not final at time of first release_ ) 3 

GEMORNA-UTR model to generate UTRs by stacking Transformer decoders rather than using an encoder-decoder architecture as with the GEMORNA-CDS model (Fig. 3, A and B). A notable advantage of this decoder-only architecture is its capability for auto-regressive generation of nucleotides with no reliance on source information, which is more suitable for de novo UTR generation, as UTRs are not constrained by protein-coding requirements like CDSs (Fig. 1A). 

The GEMORNA-UTR model was first pre-trained on natural UTRs, which allows it to mimic and learn implicit rules from natural genetic sequences. Then we fine-tuned GEMORNA-UTR with selected natural UTRs that tend to possess higher translation efficiency or stability. This makes a difference in the training methodology between the GEMORNA-CDS and GEMORNA-UTR models. Specifically, GEMORNA-CDS was trained without a fine-tuning process; instead, by applying more biased sampling strategies at inference time, such as greedy decoding, it can generate CDSs with the desired properties and superior performance (Fig. 2, C to G). In contrast, GEMORNA-UTR undergoes fine-tuning to better learn sequence patterns, context-dependent motifs and functional properties, as these features are highly diverse or sparsely distributed across natural UTR datasets used for pretraining. 

To do fine-tuning, we used 5′ UTRs with high mean ribosome loads (MRLs), since MRL is considered to be correlated with translation efficiency ( _18_ ). We built an MRL-predictive model with high accuracy and identified 5′ UTRs to be used for fine-tuning based on this model (Fig. 3C and fig. S6). Similarly, we trained a predictive model that estimates the stability contributed by 3′ UTRs based on previously published experimental data (fig. S7) ( _38_ ), and identified 3′ UTRs for fine-tuning. 

## _**GEMORNA-UTR generated novel UTRs with higher MRL, MFE and enhanced protein expression**_ 

We first assessed the similarities between GEMORNAgenerated UTRs and natural UTRs using BLAST. Maximum Identity Score (MIS) distributions suggest that the GEMORNA-UTR AI model, with or without fine-tuning, is able to generate novel UTRs that are dissimilar to natural UTRs (Fig. 3D and fig. S7). Next, we evaluated the MRL and MFE of GEMORNA 5′ UTRs. Prior to fine-tuning, the predicted MRLs and MFEs of GEMORNA 5′ UTRs showed considerable concordance with natural ones, which suggests that GEMORNA-UTR can generate 5′ UTRs that mimic the properties of natural ones. Post-fine-tuning, the MRL and MFE distributions of GEMORNA-generated 5′ UTRs shifted rightwards to higher values (Fig. 3D), which can potentially lead to high efficiencies in translation initiation. 

We experimentally compared GEMORNA-generated 5′UTRs against a comprehensive benchmark of diverse 5′ 

UTRs, covering natural UTRs and natural derivatives, structure-based rational designs from previous studies, genetic algorithm-generated designs with machine learning predictors, and UTRs used in commercial mRNA drugs ( _15_ , _16_ , _39_ , _40_ ). To isolate the effects of the 5′ UTR, we used Fluc2P as the target protein and kept the CDS and 3′ UTR constant across all constructs. Among the comparison benchmarks, the 5′ UTRs used in BNT162b2 COVID mRNA vaccines showed the highest Fluc activity in HEK293T (Fig. 3E). We assessed 12 GEMORNA-designed UTRs for their ability to enhance protein expression and confirmed that five GEMORNA 5′ UTRs exhibited similar or higher Fluc activities compared with BNT162b2 5′ UTR (Fig. 3F). The performance of 5′ UTRs in HepG2 cell line showed a strong correlation with their performance in HEK293T, with an _r_[2] value of 0.92 (Fig. 3G). Similarly, we designed ten 3′ UTRs using GEMORNAUTR and benchmarked them against natural, algorithm-designed, and commercial mRNA drug 3′ UTRs (fig. S8). Many sequences, including those from GEMORNA and the benchmarks, exhibited comparable expression levels, with less variation than 5′ UTR benchmarking, likely because 3′ UTRs play a secondary role in translation efficiency. Notably, eight of the ten GEMORNA 3′ UTRs matched or outperformed BNT162b2’s 3′ UTR, offering viable de novo alternatives. **5′ UTRs regulate expression levels in combination with 3′ UTRs** The influence of 5′ UTRs on expression levels varies de-′ UTRs on expression levels varies de- UTRs on expression levels varies depending on the 3′ UTR with which it is paired (′ UTR with which it is paired ( UTR with which it is paired ( _41_ ). To investigate this relationship, we examined the effects of various 5′′ UTR and 3′ UTR pairs with a fixed CDS, using two different ′ UTR pairs with a fixed CDS, using two different  UTR pairs with a fixed CDS, using two different CDSs encoding Fluc2P reporter and CD19 CAR (Fig. 3H). Specifically, we paired eight 5′ UTRs with eleven different 3′′ UTRs with eleven different 3′ UTRs with eleven different 3′′ UTRs, forming eight groups where each group shared the same 5′ UTR. Overall, more than 80% UTR pairs demon-′ UTR. Overall, more than 80% UTR pairs demon- UTR. Overall, more than 80% UTR pairs demonstrated improved expression compared to the BNT162b2 benchmark (Fig. 3I). For Fluc2P, fig. 3J demonstrated that the 

The influence of 5′ UTRs on expression levels varies de-′ UTRs on expression levels varies de- UTRs on expression levels varies depending on the 3′ UTR with which it is paired (′ UTR with which it is paired ( UTR with which it is paired ( _41_ ). To investigate this relationship, we examined the effects of various 5′′ UTR and 3′ UTR pairs with a fixed CDS, using two different ′ UTR pairs with a fixed CDS, using two different  UTR pairs with a fixed CDS, using two different CDSs encoding Fluc2P reporter and CD19 CAR (Fig. 3H). Specifically, we paired eight 5′ UTRs with eleven different 3′′ UTRs with eleven different 3′ UTRs with eleven different 3′′ UTRs, forming eight groups where each group shared the same 5′ UTR. Overall, more than 80% UTR pairs demon-′ UTR. Overall, more than 80% UTR pairs demon- UTR. Overall, more than 80% UTR pairs demonstrated improved expression compared to the BNT162b2 benchmark (Fig. 3I). For Fluc2P, fig. 3J demonstrated that the average Fluc activity across groups closely aligned with the 5′ UTR performance shown in Fig. 3F. Within each group, different 3′ UTR introduced variances in expression levels, with greater variability observed at higher expression levels. This is likely due to the 3′ UTR’s role in stability and localization, as well as interactions with the 5′ UTR ( _42_ ). Additionally, utilizing these UTR pairs led to an up-to 7-fold increase in Fluc activity compared to the benchmark BNT162b2 UTRs. For CD19 CAR, the influence of UTR pairs were also evident within each group (Fig. 3K). 

To further examine the contributions of 5′ and 3′ UTRs to expression levels, we plotted the average fold-change for each group, where the 5′ UTR is constant while the 3′ UTR varies (i.e., the mean expression levels represented by short lines in Fig. 3, J and K), against the corresponding values for 

First release: 28 August 2025 

science.org 

( _Page numbers not final at time of first release_ ) 4 

the same 5′ UTR when paired with the BNT162b2 3′ UTR. The results in Fig. 3L revealed a correlation between the group average fold-change observed with varied 3′ UTRs and that observed with a fixed BNT162b2 3′ UTR, indicating that the 5′ UTR primarily drives expression regulation. On the other hand, UTR pairs did not perform consistently across both protein targets, with a low correlation ( _r_[2] = 0.096) (Fig. 3M). This indicates that UTR regulation is highly target-dependent, making it unlikely that a universally optimal UTR pair exists. Consequently, this highlights the need for generative models capable of producing diverse 5′ and 3′ UTRs, combined with accurate and high-throughput experimentation to validate optimal designs for specific applications. 

## **Full-length mRNA design with GEMORNA** 

In previous sections, we showed that both GEMORNAgenerated CDSs and UTRs achieve higher in vitro translational capacity compared to a variety of baseline sequences. Next, we investigated whether full-length mRNA designs, derived from GEMORNA elements, could further enhance protein expression and lead to better immunogenicity in mRNA vaccines. To conduct a comprehensive analysis, we examined these questions with four distinct protein targets: Fluc2P reporter, COVID-19 spike protein as an antigen for mRNA vaccine, NanoLuc luciferase (NanoLuc) reporter, and human erythropoietin as a representative for gene replacement therapy (Fig. 4A). Notably, for Fluc2P and COVID-19 targets, we utilized a two-step design process: first, we designed and validated an optimal CDS, then integrated it with various UTR pairs for a full-length mRNA evaluation. In contrast, for NanoLuc and EPO, we directly designed and validated fulllength mRNA sequences without a separate CDS selection step. 

## _**GEMORNA full-length mRNA reporters achieved enhanced protein expression and durable expression**_ 

For the Fluc2P reporter CDS sequence, we used the GMRFL2 across all full-length mRNA designs since it had the strongest translational capacity out of four GEMORNA CDSs we tested (Fig. 2G). For the UTRs, we randomly selected three 5′ UTRs and three 3′ UTRs from validated GEMORNA UTRs to create five random UTR pairs for full-length mRNAs that were then compared against two benchmark mRNAs: the first consisting of an IDT-designed CDS with natural alpha globin (AG) UTRs (Benchmark-FL1), and the second consisting of the pGL4.11 CDS with BNT162b2 UTRs (BenchmarkFL2). We observed that all GEMORNA-designed sequences achieved significantly higher Fluc activity than the benchmarks, with a more pronounced enhancement at 48 hours compared to 24 hours (Fig. 4B). Specifically, GMR-FL-F5 demonstrated a 41-fold increase in expression compared to Benchmark-FL1 and an 8.2-fold increase relative to 

Benchmark-FL2. Protein expression improvements were also observed in HepG2 cells. Remarkably, GMR-FL-F5 achieved a 15.9-fold increase relative to Benchmark-FL2 (Fig. 4C). 

## _**GEMORNA-designed mRNA vaccine demonstrated higher antigen expression and immunogenicity**_ 

We further validated the GEMORNA model on synthetic CDSs for COVID-19 mRNA vaccines. We observed that GEMORNA-generated CDSs outperformed both LinearDesign Seq-C ( _13_ ) and the commercial BNT162b2 (Fig. 4D). The benefits were more pronounced when the top-performing GEMORNA CDS was combined with GEMORNA UTR pairs in full-length designs (Fig. 4E). Next, we tested the immunogenicity of our full-length designs against the benchmarks. Lipid nanoparticle (LNP)-encapsulated mRNAs were injected into five BALB/c mice for each sequence (Fig. 4F). GEMORNA-derived full-length mRNA induced higher antibody titers than both the BNT162b2 and the LinearDesign mRNAs at multiple time points post-immunization (Fig. 4, G and H and fig. S9). These results confirm the generalizability of GEMORNA model to different proteins, including therapeutically relevant ones. _**GEMORNA can directly design full-length mRNAs with strong expression**_ Directly designing and experimentally validating superior full-length mRNAs without first identifying the best CDS would accelerate mRNA development process. To explore this approach, we combined five GEMORNA CDSs with three GEMORNA UTR pairs, and randomly selected seven fulllength designs. This strategy was applied and evaluated with two targets: NanoLuc and EPO. For the NanoLuc luciferase reporter, GEMORNAdesigned mRNAs exhibited higher expression levels than a strong benchmark sequence that utilizes BNT162b2 UTRs and a CDS from the literature ( _39_ ), with improvements observed from 24 to 72 hours (fig. S10). For EPO, seven 

For the NanoLuc luciferase reporter, GEMORNAdesigned mRNAs exhibited higher expression levels than a strong benchmark sequence that utilizes BNT162b2 UTRs and a CDS from the literature ( _39_ ), with improvements observed from 24 to 72 hours (fig. S10). For EPO, seven GEMORNA-created mRNAs were compared to a benchmark sequence that consisted of codon-optimized CDS ( _39_ ) and BNT162b2 UTRs; six of the GEMORNA designs achieved enhanced EPO activities (Fig. 4I). Notably, our design, GMREPO-F6, demonstrated expression that lasted longer than the benchmark (Fig. 4J). GEMORNA designs also showed higher expression levels in HepG2 cells (Fig. 4K). We subsequently selected three EPO designs with the highest in vitro expression for in vivo validation. GEMORNA sequences demonstrated longer durability and stronger expression levels than the benchmark in mice (Fig. 4L). Notably, GMR-EPO-F7 achieved 15-fold increase in expression compared to the benchmark at 24 hours. 

First release: 28 August 2025 

science.org 

( _Page numbers not final at time of first release_ ) 5 

## **Circular RNA design with GEMORNA** 

CircRNAs exhibit increased resistance to exonucleases compared to their linear RNA counterparts ( _43_ ). Here we showed GEMORNA is extensible to circRNA design, generating circRNAs with enhanced durability, improved expression levels, and strong efficacy. 

## _**GEMORNA-generated circRNAs demonstrated high and long-lasting expression**_ 

Initial tests using Fluc2P luciferase assays revealed that GEMORNA-generated CDSs outperformed conventionally designed CDSs within circRNAs (fig. S11). In addition to CDS optimization, a previous study demonstrated enhanced circRNA expression with optimized topology, screened UTRs and engineered IRES ( _39_ ). We hypothesized that the performance of circRNA could be further enhanced by AI-generated CDSs and mined IRESs, even with a simplified topology (Fig. 5, A and B). To verify this, we conducted additional experiments with NanoLuc luciferase assays, using a systematically optimized circRNA ( _39_ ) as the benchmark (labeled as Chen _et al_ .)., while our designs maintained a simplified topology. All our designs exhibited substantially higher accumulated NanoLuc luciferase expression and strong expression durability (Fig. 5, C to E). One design, GMR-NL3, maintained a high NanoLuc luciferase activity over 144 hours, achieving a 3-fold increase in NanoLuc luciferase activity at 72 hours compared to 24 hours. In contrast, the NanoLuc luciferase activity of the benchmark continuously declined after 48 hours. We observed similar results in HepG2 cells (fig. S12). 

We further evaluated circRNAs encoding EPO. Similarly, the benchmark sequence was also from Chen _et al_ . ( _39_ ), constructed with optimized IRES, UTRs and CDS. Figure 5F shows EPO expression levels from 24 hours to 144 hours in HEK293T cells and demonstrates that the best GEMORNA design exhibited a 13.8-fold increase in accumulated expression compared to the benchmark. Additionally, GEMORNA sequences showed superior ratios of expression levels at 144 hours compared to 24 hours, with the highest ratio being 46.5%, in contrast to the benchmark’s 2.5%, thus achieving greater expression longevity (Fig. 5G). Similar results were observed in HepG2 cells (fig. S13). 

Subsequently, we conducted in vivo evaluation on three GEMORNA circRNAs that exhibited strong translation capacity in vitro. All three GEMORNA circRNAs demonstrated significantly higher in vivo EPO expression levels at 24 hours compared to the benchmark, with the most effective circRNA showing a 121-fold increase (Fig. 5H). Additionally, our AIdesigned sequences maintained long-lasting and higher expression levels from 6 hours to 168 hours in vivo. 

## **GEMORNA circRNAs achieved enhanced efficacy for non-viral CD19 CAR-T therapy** 

Given the success of mRNA vaccines, interest in leveraging mRNA technology for in vivo CD19 CAR-T therapy has been growing,and it is currently under evaluation in clinical trials ( _44_ , _45_ ). We conducted non-viral CD19 CAR T experiments in vitro to assess the durability and the therapeutic potential of GEMORNA-enabled circRNAs for CAR-T therapy (Fig. 5I). 

We first constructed two baseline constructs, one denoted as “Benchmark-1” where the coding region was designed using a conventional CAI-based approach, and the other denoted as “Benchmark-2”, a patented circRNA ( _20_ ). The baselines and GEMORNA-designed circRNA were then delivered into human primary T cells. Our circRNA exhibited substantial increases in gene expression, surpassing “Benchmark-1” by 28-fold and “Benchmark-2” by 5.6-fold at 24 hours post-electroporation (Fig. 5J). Additionally, 50% of the cells with GEMORNA-designed circRNA were still CD19 CAR-positive 120 hours post-electroporation, compared to less than 72 hours for the benchmark circRNAs (Fig. 5K). We also confirmed GEMORNA circRNA showed robust improvements in gene expression level and tumor cell cytotoxicity over a linear mRNA control (fig. S14). We further investigated the cytotoxic efficacy of circRNA candidates in human primary T cells against NALM-6 (Fig. 5L). As shown in Fig. 5M and fig. S15, our highly expressive and long-lasting circRNA effectively eliminated the NALM-6 cells, while the codon-optimized benchmark showed virtually no cytotoxic effect. The benchmark sequence “Benchmark-2” was also less efficient than our design. Our results indicate that generative AI-designed circRNAs effectively enhanced CD19 CAR-T cell cytotoxicity in vitro, and that this approach may have utility for in vivo CAR-T therapy. **Discussion** 

Our results indicate that generative AI-designed circRNAs effectively enhanced CD19 CAR-T cell cytotoxicity in vitro, and that this approach may have utility for in vivo CAR-T therapy. 

mRNA therapeutics have emerged as a promising nextgeneration modality, yet their broader application is hindered by low protein expression levels and short expression duration. To address these challenges, we propose GEMORNA, deep generative models designed to enhance mRNA translational capacity. Experimental validation confirms that GEMORNA-derived elements contribute to the development of superior mRNA drug molecules, offering distinct advantages over existing mRNA optimization approaches. First, GEMORNA-generated elements demonstrate enhanced translational capacity when combined with m1Ψ nucleotide, a critical modification to the success of marketed mRNA drugs ( _14_ , _46_ ). Second, GEMORNA is extensible to the design of circRNAs, leading to substantial improvements in long-lasting expression. Third, unlike prior RNA language 

First release: 28 August 2025 

science.org 

( _Page numbers not final at time of first release_ ) 6 

models developed primarily for predictive tasks ( _47_ – _49_ ), GEMORNA is conceived as deep generative models specifically designed to directly generating high-quality mRNA elements. Finally, GEMORNA-derived sequences were benchmarked against commercial products and state-of-theart designs, exhibiting substantial improvements in expression levels, durability and immunogenicity. Despite its strengths, GEMORNA could be enhanced with high-throughput expression and stability data for exogenous sequences. Additionally, GEMORNA’s framework could support the development of specialized models tailored to tissue- or diseasespecific applications, further broadening its utility. On the other hand, as a deep learning-based model, GEMORNA remains somewhat of a black box, making it difficult to interpret the implicitly learned features. Further validation will be valuable in gaining a deeper understanding as new insights into translation and degradation mechanisms emerge. In conclusion, our generative AI-based model constitutes a novel and efficacious strategy for mRNA sequence design, with the potential to notably advance the development of mRNA vaccines and therapeutics. 

## **Materials and Methods** 

## _**Data collection for GEMORNA models**_ 

The training dataset for the GEMORNA-CDS comprised over 1 million natural protein sequences and their corresponding CDSs from 115 mammalian species, sourced from Ensembl ( _50_ ). All sequences were validated to ensure that each CDS was exactly three times the length of the corresponding protein sequence plus three, accounting for the stop codon. Sequences with mismatches in codon usage were further filtered to maintain consistency with the codon usage table. The pre-training dataset for GEMORNA-UTR was obtained from Refseq ( _51_ ) and UTRdb ( _52_ ). Mammalian sequences were selected, and filtering steps were applied to exclude long and redundant sequences, resulting in a final dataset of approximately 8 million 5′ UTRs and 2 million 3′ UTRs. 

For fine-tuning, we applied filtering criteria based on predictions from the PRED-5UTR and PRED-3UTR models. Specifically, 5′ UTRs with high MRL predicted from PRED-5UTR and 3′ UTRs with high stability predicted from PRED-3UTR were selected and then randomly sampled for fine-tuning. This process results in fine-tuning datasets of approximately 800k samples for 5′ UTRs and 200k samples for 3′ UTRs, representing one-tenth of the size of their respective pretraining datasets. 

## _**GEMORNA model training**_ 

attention and cross-attention. The hidden dimension is set to 128, and each layer is followed by residual connections, layer normalization, and fully connected feedforward networks. 

GEMORNA-UTR employs 12 decoder layers with 12 selfattention heads per layer. Given that 3′ UTRs are generally longer and contain more complex functions and regulatory motifs compared to 5′ UTRs, we employed 144 hidden dimensions for 5′ UTR model, and a larger hidden dimension size of 288 for 3′ UTR model. As a result, the 3′ UTR model is approximately 4 times larger than the 5′ UTR model. The above models were trained on two NVIDIA L20 GPUs using mixed precision (FP16) to optimize memory and computation efficiency. The AdamW optimizer was employed with a learning rate of 5 × 10[−4] . A linear learning rate scheduler was used with 1,000 warm up steps followed by decay over 400,000 total training steps. Each GPU processed a batch size of 32, with gradient accumulation over 4 steps to effectively increase the batch size. Dropout rate of 0.1 was applied to both attention and hidden layers for regularization. 

## _**GEMORNA-CDS model score and naturalness score**_ 

To evaluate the quality of the generated CDS sequences, we assign each sequence a log-likelihood score conditioned on the corresponding protein sequence, using this score as a zero-shot metric for CDS design. This model score _M_ s is computed similarly to the training objective, but in this case, it is applied to the generated CDS sequence _x_ = ( _x_ 1, _x_ 2, ..., _x_ L) under the constrain of the protein sequence _y_ = ( _y_ 1, _y_ 2, ..., _y_ L), which is given by 

**==> picture [128 x 24] intentionally omitted <==**

A higher model score indicates that the CDS sequence better fits the model’s learned parameters and aligns more closely with the distribution of natural CDSs, under the constraint of the given protein sequence. Naturalness score _N_ s is the exponential form of the length-normalized model score: 

**==> picture [150 x 19] intentionally omitted <==**

## _**Maximum identity score calculation**_ 

The maximum identity score (MIS), defined as the longest aligned subsequence divided by the length of the query sequence, was employed as the measure of similarity. The reference library for BLAST search is composed of all UTRs used in the pre-training phase. The word size for alignment was set at 15 nucleotides. In BLAST search, the word size defines the shortest length of matching sub-sequences between the query and the database sequences. 

The default configuration of GEMORNA-CDS consists of a transformer architecture with 12 layers each for the encoder and decoder. Each layer includes 8 attention heads for self- 

First release: 28 August 2025 

science.org 

( _Page numbers not final at time of first release_ ) 7 

## _**Pred-5UTR: mean ribosome load prediction model for 5′ UTRs**_ 

We developed a model to predict the mean ribosome load (MRL) value for a given 5′ UTR sequence. This model incorporates two layers of unidirectional gated recurrent units (GRUs). The final states from these two layers are concatenated and followed by a fully connected layer. The input and output dimensions of the GRU model are 64 and 128, respectively. The training dataset ( _18_ ) comprises 166,530 5′ UTR sequences with labeled MRL values. The sequence length varies from 50 to 100 nt, and all shorter sequences were padded on the right side. During training, the ratio of the training, evaluation, and testing sets is 0.7, 0.15, and 0.15, respectively. The learning rate is set to 0.0005, with a dropout rate of 0.1. 

## _**Pred-3UTR: stability prediction model for 3′ UTRs**_ 

We trained a TextCNN-based model ( _53_ ) to predict the stability of 3′ UTR sequences. The dataset was sourced from Rabani _et al_ ., comprising 90,000 3′ UTR sequences ( _38_ ). Degradation rates were computed based on the experimental data for all sequences as the reference values. For the model, the embedding dimension is 256, and the kernel sizes are 2, 4, 6, 8, and 10, with a total of 200 kernels. No length limit was imposed. During training, the ratio of the training, evaluation, and testing sets was set to 0.7, 0.15, and 0.15, respectively. The learning rate was set to 0.0005, with a dropout rate of 0.1. 

## _**Plasmid construction**_ 

The plasmids used in this study were built using restriction enzyme cloning and Gibson assembly. Sequences of mRNA and circRNA constructs used in this study are detailed in tables S1 and S2. 

GTP was added to a final concentration of 2 mM, and the reaction mixtures were incubated at 55°C for 15 min. The IVT products were purified with the beads and the residual linear RNA precursors were removed with RNase R (LGC Biosearch Technologies, RNR07250). The circRNAs were purified again with the beads for the following studies. 

## _**Cell culture and transfections**_ 

Mammalian cell culture experiments were conducted using HEK293T (ATCC CRL-3216), HepG2 (ATCC HB-8065), Jurkat (ATCC TIB-152), and NALM-6 expressing firefly luciferase- GFP (Shanghai Aowei Biotechnology, SAc0269LG) cells. HEK293T and HepG2 cells were cultured in DMEM (Gibco, 10569010) supplemented with 10% FBS (Gibco, A5669701) and 100 units/ml penicillin and 100 μg/ml streptomycin. Jurkat cells and NALM-6 expressing firefly luciferase-GFP (NALM-6) were cultured in RPMI 1640 (Gibco, 11875093) supplemented with 10% FBS (Gibco, A5669701) and 100 units/ml penicillin and 100 μg/ml streptomycin (Gibco, 15140122). HEK293T and HepG2 cells were seeded in 96-well plates one day before transfection, and the transfection was performed using Lipofectamine MessengerMax (Gibco, LMRNA015) according to the manufacturer’s manual. Jurkat cells were electroporated using Gene Pulser Xcell Electroporation System (Bio-Rad) according to the manufacturers’ manuals. 

## _**Firefly luciferase assays**_ 

To measure firefly luciferase activity, 100 μl of Bright-Glo Luciferase reagent (Promega, E2620) was added to each well, mixed, and incubated for 5 min. 100 μl of the mix was transferred to a flat-bottomed white opaque plate, and luminescence was measured using a microplate reader. 

## _**Nanoluc luciferase assay**_ 

## _**mRNA synthesis**_ 

The IVT templates were amplified by PCR and purified with Zymoclean Gel DNA Recovery Kit (Zymo Research, D4008). The mRNAs were synthesized using T7 Co-transcription RNA Synthesis Kit (Synthgene, 10111-3011) with UTP fully substituted with N1-Methylpseudo UTP. Reaction mixtures were incubated at 37°C for 2 hours (1 hour for covid vaccine mRNAs), and the templates were removed with DNase I (NEB). The mRNAs were purified with the beads for the following studies. 

## _**CircRNA synthesis**_ 

The IVT templates were amplified via PCR and purified with Zymoclean Gel DNA Recovery Kit. The circRNAs were synthesized using HiScribe T7 High Yield RNA Synthesis Kit (NEB). Reaction mixtures were incubated at 37°C for 2 hours, and the templates were removed with DNase I. Additional 

At the indicated time points, 5-20 μl cell culture supernatants were transferred to a flat-bottomed white opaque and diluted with cell culture medium to a final volume of 100 μl. Equal volume of Nano-Glo Luciferase Assay Reagent (Promega, N1130) was added to each sample, and luminescence was measured using a microplate reader. 

## _**EPO ELISA assay**_ 

Erythropoietin levels were measured by ELISA (Abcam, ab274397) according to the manufacturer’s instructions, except that cell culture supernatants collected at indicated time points post-transfection were used, and samples were diluted 1:200 prior to analysis. 

## _**T cell activation and expansion**_ 

Cryopreserved primary human peripheral blood mononuclear cells (PBMCs) were purchased from Shanghai Origin 

First release: 28 August 2025 

science.org 

( _Page numbers not final at time of first release_ ) 8 

Biotechnology Co., Ltd. (PB003F-C). PBMCs were thawed from cryogenic storage and were activated using coated antiCD3 (BioLegend, 317301) and anti-CD28 (BioLegend, 302901) antibodies at 50 ng/ml. Activated T cells were expanded for 6 days in T Cell Expansion medium consisting of RPMI 1640 medium supplemented with 10% CTS Immune Cell Serum Replacement (Gibco, A2596101), 2 mM GlutaMAX supplement (Gibco, 35050061), 50 μM mercaptoethanol, 100 IU/ml IL-2 (PeproTech, 200-02), 100 units/ml penicillin, and 100 μg/ml streptomycin (Gibco, 15140122). Cell cultures were maintained at 37°C in a humidified 5% CO2 atmosphere. 

Fc (1:100 dilution, BioLegend, 410708) for 30 min. Samples were analyzed on BD FACSVerse. 

## _**In vitro cytotoxicity of CD19 CAR T-cells**_ 

NALM-6 (constitutively expressing the firefly luciferase) target cells were seeded into 96-well plates and co-cultured with CD19 CAR T cells at the indicated ratios of for up to 7 days. Cells were washed with DPBS, lysed and assayed for firefly luciferase activity according to the manufacturer’s instructions (Promega, E2620). 

## _**LNP encapsulation of the RNAs**_ 

## _**Generation of CD19-CAR T-cells by electroporation**_ 

In vitro expanded human primary T cells were electroporated with mRNAs or circRNAs using the Gene Pulser Xcell Eukaryotic System (Bio-Rad) according to the manufacturer’s instructions. Prior to electroporation, expanded T cells were counted, assessed for viability using Trypan Blue, and washed twice with sterile phosphate-buffered saline. Cells were then resuspended at a density of 1 _×_ 10[7] cells/ml in Gene Pulser Electroporation Buffer (Bio-Rad). Aliquots of the mixture were transferred into 1.5 ml microcentrifuge tubes (100 μl per condition). In vitro transcribed circRNAs was added to each mixture. The mixture was homogenized by pipetting and transferred into a sterile Gene Pulser/MicroPulser Electroporation Cuvette with 0.2 cm gap (Bio-Rad). Electroporation was performed using a square-wave pulse at 220 V for 2 ms. Immediately after pulsing, cells were transferred into a 24well plate containing 900 μl prewarmed T Cell Expansion Medium. 

## _**Flow cytometry**_ 

Expanded T cells were electroporated with CD19 CAR mRNAs and stained for CD19 CARs with PE-labeled human CD19 (Acrobiosystems, CD9-HP2H3) at indicated time points. Cells wer co-stained with anti-human CD3 (BioLegend, 300412), anti-human CD4 (BioLegend, 344612), and anti-human CD8 (BioLegend, 344748), and analyzed on a BD FACSVerse flow cytometer. For flow cytometry analysis, lymphocytes were first gated based on forward and side scatter (FSC-A/SSC-A), followed by selection of single cells using FSC-A/FSC-H. The in vitro experiments included a viability stain (Zombie Violet Fixable Viability Kit, BioLegend), confirming that > 98% of gated lymphocytes were viable. 

Spike protein expression levels on the cell membrane were quantified by flow cytometry at 24h and 48 hours after transfection into HEK293T cells. For flow cytometric analysis, cells were harvested and stained with a viability dye for 5 min. After washing, cells were incubated with anti-spike receptor-binding domain (RBD) chimeric monoclonal antibody (1:100 dilution, Sino Biological, 40150-D001) for 30 min, followed by washing and incubation with PE-anti-human IgG 

The mRNAs or circRNAs were encapsulated in lipid nanoparticles (LNPs). The RNAs were first diluted in citrate buffer (pH 4.0) to a final concentration of 90 μg/ml. The lipids (the molar ratio of lipids in this formulation is ALC-0315: DSPC: Cholesterol: ALC-0159 = 46.3: 9.4: 42.7: 1.6) were mixed with the RNA solution at the volume ratio of 1:3 using INano L+ (Micro&Nano). The LNP-RNA formulations were diluted 40fold in 1×PBS buffer (pH 7.2-7.4) and concentrated by ultrafiltration with Amicon Ultra Centrifugal Filter Unit (Merck). The RNA concentration and encapsulation efficiency were measured using the Quant-it RiboGreen RNA Assay Kit (Invitrogen, R11490). The particle sizes were measured by dynamic light scattering using Zetasizer Lab (Malvern). 

## _**In vivo delivery of mRNA and circRNA**_ 

The mouse studies were conducted in strict accordance with the guidelines set by the Chinese Regulations of Laboratory Animals and Laboratory Animal-Requirements of Environment and Housing Facilities. The protocols (20240017MSE) were approved by the Institutional Animal Care and Use Committee (IACUC) of Beijing Morningrise HiTech Biotechnology Co. Mice were randomly assigned to experimental or control groups. The investigator was not blinded to assignments. 

For mouse vaccination, groups of 6- to 8-week-old female C57BL/6J mice ( _n_ = 5/group) were intramuscularly immunized with either 1 μg or 3 μg LNP-formulated mRNAs or LNPs alone as a placebo control, using a 1-ml sterile syringe. A booster dose was administered 2 weeks later to boost immune responses. The sera were collected to measure the SARS-CoV-2-specific IgG antibody levels by ELISA as described below. The mouse experiments were conducted in accordance with ethical regulations and approved by local ethical committees. 

For in vivo EPO expression studies, groups ( _n_ = 4/group) of 6- to 8-week-old female BALB/c mice ( _n_ = 4/group) were intravenously injected via the tail vein with either 3 μg LNPformulated RNAs or LNPs alone as a placebo control as indicated or a placebo (LNP only), using a 1-ml sterile syringe. The Sera were collected at indicated time points, and the EPO 

First release: 28 August 2025 

science.org 

( _Page numbers not final at time of first release_ ) 9 

levels were measured by ELISA as previously described. The mouse experiments were conducted in accordance with ethical regulations and approved by local ethical committees. 

## _**IgG antibody ELISA**_ 

All immunized mouse serum samples were heat-inactivated at 56°C for 30 min prior to use. Serial 2-fold dilutions of heat-inactivated sera, starting at 1:100, were added to 96well plates (100 μl/well) coated with recombinant SARS-CoV2 S antigen (Novoprotein, DRA49) and incubated for 2 hours at room temperature. After three washes with the wash buffer, horseradish peroxidase HRP-conjugated goat antimouse IgG antibody (1:10000 dilution) was added to the plates and incubated for 30 min at room temperature. The plates were washed for four times with the wash buffer. The HRP substrates and stop solution were added, and the absorbance at 450 nm with a 630 nm reference was measured using a TECAN Spark microplate reader. The antibody specific for the RBD of SARS-CoV-2 spike protein (Sinobiological, 40592-MP01) was used as a positive control. Endpoint titers were calculated as the reciprocal serum dilution yielding a signal 2.1-fold above background, based on a four-parameter logistic curve fit ( _54_ ). 

## **REFERENCES AND NOTES** 

1. G. Zhang, T. Tang, Y. Chen, X. Huang, T. Liang, mRNA vaccines in disease prevention and treatment. _Signal Transduct. Target. Ther._ 8 , 365 (2023). doi:10.1038/s41392-023-01579-1 Medline 

2. N. Chaudhary, D. Weissman, K. A. Whitehead, mRNA vaccines for infectious diseases: Principles, delivery and clinical translation. _Nat. Rev. Drug Discov._ 20 , 817–838 (2021). doi:10.1038/s41573-021-00283-5 Medline 

3. N. Pardi, M. J. Hogan, F. W. Porter, D. Weissman, mRNA vaccines - a new era in vaccinology. _Nat. Rev. Drug Discov._ 17 , 261–279 (2018). doi:10.1038/nrd.2017.243 Medline 

4. S. Qin, X. Tang, Y. Chen, K. Chen, N. Fan, W. Xiao, Q. Zheng, G. Li, Y. Teng, M. Wu, X. Song, mRNA-based therapeutics: Powerful and versatile tools to combat diseases. _Signal Transduct. Target. Ther._ 7 , 166 (2022). doi:10.1038/s41392-02201007-w Medline 

5. E. Rohner, R. Yang, K. S. Foo, A. Goedel, K. R. Chien, Unlocking the promise of mRNA therapeutics. _Nat. Biotechnol._ 40 , 1586–1600 (2022). doi:10.1038/s41587-02201491-z Medline 

6. M. Metkar, C. S. Pepin, M. J. Moore, Tailor made: The art of therapeutic mRNA design. _Nat. Rev. Drug Discov._ 23 , 67–83 (2024). doi:10.1038/s41573-02300827-x Medline 

7. C. Gustafsson, S. Govindarajan, J. Minshull, Codon bias and heterologous protein expression. _Trends Biotechnol._ 22 , 346–353 (2004). doi:10.1016/j.tibtech.2004.04.006 Medline 

8. P. M. Sharp, W.-H. Li, The codon Adaptation Index—A measure of directional synonymous codon usage bias, and its potential applications. _Nucleic Acids Res._ 15 , 1281–1295 (1987). doi:10.1093/nar/15.3.1281 Medline 

9. D. Meyer, J. Kames, H. Bar, A. A. Komar, A. Alexaki, J. Ibla, R. C. Hunt, L. V. SantanaQuintero, A. Golikov, M. DiCuccio, C. Kimchi-Sarfaty, Distinct signatures of codon and codon pair usage in 32 primary tumor types in the novel database CancerCoCoPUTs for cancer-specific codon usage. _Genome Med._ 13 , 122 (2021). doi:10.1186/s13073-021-00935-6 Medline 

10. H. Fu, Y. Liang, X. Zhong, Z. Pan, L. Huang, H. Zhang, Y. Xu, W. Zhou, Z. Liu, Codon optimization with deep learning to enhance protein expression. _Sci. Rep._ 10 , 17617 (2020). doi:10.1038/s41598-020-74091-z Medline 

11. R. Jain, A. Jain, E. Mauro, K. LeShane, D. Densmore, ICOR: Improving codon optimization with recurrent neural networks. _BMC Bioinformatics_ 24 , 132 (2023). doi:10.1186/s12859-023-05246-8 Medline 

12. Y. Zhang, C. Liu, M. Liu, T. Liu, H. Lin, C.-B. Huang, L. Ning, Attention is all you need: Utilizing attention in AI-enabled drug discovery. _Brief. Bioinform._ 25 , bbad467 (2023). doi:10.1093/bib/bbad467 Medline 

13. H. Zhang, L. Zhang, A. Lin, C. Xu, Z. Li, K. Liu, B. Liu, X. Ma, F. Zhao, H. Jiang, C. Chen, H. Shen, H. Li, D. H. Mathews, Y. Zhang, L. Huang, Algorithm for optimized mRNA design improves stability and immunogenicity. _Nature_ 621 , 396–403 (2023). doi:10.1038/s41586-023-06127-z Medline 

14. K. Karikó, H. Muramatsu, F. A. Welsh, J. Ludwig, H. Kato, S. Akira, D. Weissman, Incorporation of pseudouridine into mRNA yields superior nonimmunogenic vector with increased translational capacity and biological stability. _Mol. Ther._ 16 , 1833–1840 (2008). doi:10.1038/mt.2008.200 Medline 

15. K. Leppek, G. W. Byeon, W. Kladwang, H. K. Wayment-Steele, C. H. Kerr, A. F. Xu, D. S. Kim, V. V. Topkar, C. Choe, D. Rothschild, G. C. Tiu, R. Wellington-Oguri, K. Fujii, E. Sharma, A. M. Watkins, J. J. Nicol, J. Romano, B. Tunguz, F. Diaz, H. Cai, P. Guo, J. Wu, F. Meng, S. Shi, E. Participants, P. R. Dormitzer, A. Solórzano, M. Barna, R. Das, Combinatorial optimization of mRNA structure, stability, and translation for RNA-based therapeutics. _Nat. Commun._ 13 , 1536 (2022). doi:10.1038/s41467-022-28776-w Medline 

16. C. Zeng, X. Hou, J. Yan, C. Zhang, W. Li, W. Zhao, S. Du, Y. Dong, Leveraging mRNA sequences and nanoparticles to deliver SARS-CoV-2 antigens in vivo. _Adv. Mater._ 32 , e2004452 (2020). doi:10.1002/adma.202004452 Medline 

17. D. E. Andreev, P. B. F. O’Connor, G. Loughran, S. E. Dmitriev, P. V. Baranov, I. N. Shatsky, Insights into the mechanisms of eukaryotic translation gained with ribosome profiling. _Nucleic Acids Res._ 45 , 513–526 (2017). doi:10.1093/nar/gkw1190 Medline 

18. P. J. Sample, B. Wang, D. W. Reid, V. Presnyak, I. J. McFadyen, D. R. Morris, G. Seelig, Human 5′ UTR design and variant effect prediction from a massively parallel translation assay. _Nat. Biotechnol._ 37 , 803–809 (2019). doi:10.1038/s41587-019-0164-5 Medline 

19. J. Cao, E. M. Novoa, Z. Zhang, W. C. W. Chen, D. Liu, G. C. G. Choi, A. S. L. Wong, C. Wehrspaun, M. Kellis, T. K. Lu, High-throughput 5′ UTR engineering for enhanced protein production in non-viral gene therapies. _Nat. Commun._ 12 , 4138 (2021). doi:10.1038/s41467-021-24436-7 Medline 

20. A. T. Horhota, B. Goodman, R. A. Wesselhoeft, J. Yang, Circular RNA compositions and methods. U.S. patent US11679120B2. 

21. I. Sutskever, O. Vinyals, Q. V. Le, “Sequence to sequence learning with neural networks” in _Proceedings of the 2014 Advances in neural information processing systems_ (MIT Press, 2014), pp. 3104–3112. 

22. A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit, L. Jones, A. N. Gomez, Ł. Kaiser, I. Polosukhin, “Attention is all you need” in _Proceedings of the 2017 Advances in neural information processing_ systems (Curran Associates Inc., 2017), pp. 6000– 6010. 

23. A. A. Bicknell, D. W. Reid, M. C. Licata, A. K. Jones, Y. M. Cheng, M. Li, C. J. Hsiao, C. S. Pepin, M. Metkar, Y. Levdansky, B. R. Fritz, E. A. Andrianova, R. Jain, E. Valkov, C. Köhrer, M. J. Moore, Attenuating ribosome load improves protein output from mRNA by limiting translation-dependent mRNA decay. _Cell Rep._ 43 , 114098 (2024). doi:10.1016/j.celrep.2024.114098 Medline 

24. Y. A. Kim, K. Mousavi, A. Yazdi, M. Zwierzyna, M. Cardinali, D. Fox, T. Peel, J. Coller, K. Aggarwal, G. Maruggi, Computational design of mRNA vaccines. _Vaccine_ 42 , 1831–1840 (2024). doi:10.1016/j.vaccine.2023.07.024 Medline 

25. S. Vaidyanathan, K. T. Azizian, A. K. M. A. Haque, J. M. Henderson, A. Hendel, S. Shore, J. S. Antony, R. I. Hogrefe, M. S. D. Kormann, M. H. Porteus, A. P. McCaffrey, Uridine depletion and chemical modification increase Cas9 mRNA activity and reduce immunogenicity without HPLC purification. _Mol. Ther. Nucleic Acids_ 12 , 530–542 (2018). doi:10.1016/j.omtn.2018.06.010 Medline 

26. M. Courel, Y. Clément, C. Bossevain, D. Foretek, O. Vidal Cruchez, Z. Yi, M. Bénard, M.-N. Benassy, M. Kress, C. Vindry, M. Ernoult-Lange, C. Antoniewski, A. Morillon, P. Brest, A. Hubstenberger, H. Roest Crollius, N. Standart, D. Weil, GC content shapes mRNA storage and decay in human cells. _eLife_ 8 , e49708 (2019). doi:10.7554/eLife.49708 Medline 

First release: 28 August 2025 

science.org 

( _Page numbers not final at time of first release_ ) 10 

27. Q. Wu, S. G. Medina, G. Kushawah, M. L. DeVore, L. A. Castellano, J. M. Hand, M. Wright, A. A. Bazzini, Translation affects mRNA stability in a codon-dependent manner in human cells. _eLife_ 8 , e45396 (2019). doi:10.7554/eLife.45396 Medline 

28. A. Alexaki, J. Kames, D. D. Holcomb, J. Athey, L. V. Santana-Quintero, P. V. N. Lam, N. Hamasaki-Katagiri, E. Osipova, V. Simonyan, H. Bar, A. A. Komar, C. KimchiSarfaty, Codon and codon-pair usage tables (CoCoPUTs): Facilitating genetic variation analyses and recombinant gene design. _J. Mol. Biol._ 431 , 2434–2441 (2019). doi:10.1016/j.jmb.2019.04.021 Medline 

29. C. E. Gamble, C. E. Brule, K. M. Dean, S. Fields, E. J. Grayhack, Adjacent codons act in concert to modulate translation efficiency in yeast. _Cell_ 166 , 679–690 (2016). doi:10.1016/j.cell.2016.05.070 Medline 

30. K. Q. Kim, B. D. Burgute, S.-C. Tzeng, C. Jing, C. Jungers, J. Zhang, L. L. Yan, R. D. Vierstra, S. Djuranovic, B. S. Evans, H. S. Zaher, N1-methylpseudouridine found within COVID-19 mRNA vaccines produces faithful protein products. _Cell Rep._ 40 , 111300 (2022). doi:10.1016/j.celrep.2022.111300 Medline 

31. T. E. Mulroney, T. Pöyry, J. C. Yam-Puc, M. Rust, R. F. Harvey, L. Kalmar, E. Horner, L. Booth, A. P. Ferreira, M. Stoneley, R. Sawarkar, A. J. Mentzer, K. S. Lilley, C. M. Smales, T. von der Haar, L. Turtle, S. Dunachie, P. Klenerman, J. E. D. Thaventhiran, A. E. Willis, N[1] -methylpseudouridylation of mRNA causes +1 ribosomal frameshifting. _Nature_ 625 , 189–194 (2024). doi:10.1038/s41586-02306800-3 Medline 

32. S. Bachas, G. Rakocevic, D. Spencer, A. V. Sastry, R. Haile, J. M. Sutton, G. Kasun, A. Stachyra, J. M. Gutierrez, E. Yassine, B. Medjo, V. Blay, C. Kohnert, J. T. Stanton, A. Brown, N. Tijanic, C. McCloskey, R. Viazzo, R. Consbruck, H. Carter, S. Levine, S. Abdulhaqq, J. Shaul, A. B. Ventura, R. S. Olson, E. Yapici, J. Meier, S. McClain, M. Weinstock, G. Hannum, A. Schwartz, M. Gander, R. Spreafico, Antibody optimization enabled by artificial intelligence predictions of binding affinity and naturalness. bioRxiv 2022.08.16.504181 [Preprint] (2022). 

33. D. A. Constant, J. M. Gutierrez, A. V. Sastry, R. Viazzo, N. R. Smith, J. Hossain, D. A. Spencer, H. Carter, A. B. Ventura, M. T. M. Louie, C. Kohnert, R. Consbruck, J. Bennett, K. A. Crawford, J. M. Sutton, A. Morrison, A. K. Steiger, K. A. Jackson, J. T. Stanton, S. Abdulhaqq, G. Hannum, J. Meier, M. Weinstock, M. Gander, Deep learning-based codon optimization with large-scale synonymous variant datasets enables generalized tunable protein expression. bioRxiv 2023.02.11.528149 [Preprint] (2023). 

34. D. M. Mauger, B. J. Cabral, V. Presnyak, S. V. Su, D. W. Reid, B. Goodman, K. Link, N. Khatwani, J. Reynders, M. J. Moore, I. J. McFadyen, mRNA structure regulates protein expression through changes in functional half-life. _Proc. Natl. Acad. Sci. U.S.A._ 116 , 24075–24083 (2019). doi:10.1073/pnas.1908052116 Medline 

35. A. G. Orlandini von Niessen, M. A. Poleganov, C. Rechner, A. Plaschke, L. M. Kranz, S. Fesser, M. Diken, M. Löwer, B. Vallazza, T. Beissert, V. Bukur, A. N. Kuhn, Ö. Türeci, U. Sahin, Improving mRNA-based therapeutic gene delivery by expressionaugmenting 3′ UTRs identified by cellular library screening. _Mol. Ther._ 27 , 824– 836 (2019). doi:10.1016/j.ymthe.2018.12.011 Medline 

36. S. Dvir, L. Velten, E. Sharon, D. Zeevi, L. B. Carey, A. Weinberger, E. Segal, Deciphering the rules by which 5′-UTR sequences affect protein expression in yeast. _Proc. Natl. Acad. Sci. U.S.A._ 110 , E2792–E2801 (2013). doi:10.1073/pnas.1222534110 Medline 

37. W. S. Koh, J. R. Porter, E. Batchelor, Tuning of mRNA stability through altering 3′UTR sequences generates distinct output expression in a synthetic circuit driven by p53 oscillations. _Sci. Rep._ 9 , 5976 (2019). doi:10.1038/s41598-019-42509-y Medline 

38. M. Rabani, L. Pieper, G.-L. Chew, A. F. Schier, A massively parallel reporter assay of 3′ UTR sequences identifies in vivo rules for mRNA degradation. _Mol. Cell_ 68 , 1083–1094.e5 (2017). doi:10.1016/j.molcel.2017.11.014 Medline 

39. R. Chen, S. K. Wang, J. A. Belk, L. Amaya, Z. Li, A. Cardenas, B. T. Abe, C.-K. Chen, P. A. Wender, H. Y. Chang, Engineering circular RNA for enhanced protein production. _Nat. Biotechnol._ 41 , 262–272 (2023). doi:10.1038/s41587-02201393-0 Medline 

40. Y. Liu, J. Gao, X. Zhang, X. Fang, Joint design of 5′ untranslated region and coding sequence of mRNA. arXiv:2410.20781 [q-bio.BM] (2024). 

   42. C. Mayr, Evolution and biological roles of alternative 3′UTRs. _Trends Cell Biol._ 26 , 227–237 (2016). doi:10.1016/j.tcb.2015.10.012 Medline 

   43. R. A. Wesselhoeft, P. S. Kowalski, D. G. Anderson, Engineering circular RNA for potent and stable translation in eukaryotic cells. _Nat. Commun._ 9 , 2629 (2018). doi:10.1038/s41467-018-05096-6 Medline 

   44. A. D. Kaiser, M. Assenmacher, B. Schröder, M. Meyer, R. Orentas, U. Bethke, B. Dropulic, Towards a commercial process for the manufacture of genetically modified T cells for therapy. _Cancer Gene Ther._ 22 , 72–78 (2015). doi:10.1038/cgt.2014.78 Medline 

   45. E. P. English, R. N. Swingler, S. Patwa, M. Tosun, J. F. Howard Jr., M. D. Miljković, C. M. Jewell, Engineering CAR-T therapies for autoimmune disease and beyond. _Sci. Transl. Med._ 16 , eado2084 (2024). doi:10.1126/scitranslmed.ado2084 Medline 

   46. K. Karikó, M. Buckstein, H. Ni, D. Weissman, Suppression of RNA recognition by Toll-like receptors: The impact of nucleoside modification and the evolutionary origin of RNA. _Immunity_ 23 , 165–175 (2005). doi:10.1016/j.immuni.2005.06.008 Medline 

   47. M. Akiyama, Y. Sakakibara, Informative RNA base embedding for RNA structural alignment and clustering by deep representation learning. _NAR Genom. Bioinform._ 4 , lqac012 (2022). doi:10.1093/nargab/lqac012 Medline 

   48. Y. Chu, D. Yu, Y. Li, K. Huang, Y. Shen, L. Cong, J. Zhang, M. Wang, A 5′ UTR language model for decoding untranslated regions of mRNA and function predictions. _Nat. Mach. Intell._ 6 , 449–460 (2024). doi:10.1038/s42256-02400823-9 Medline 

   49. N. Wang, J. Bian, Y. Li, X. Li, S. Mumtaz, L. Kong, H. Xiong, Multi-purpose RNA language modelling with motif-aware pretraining and type-guided fine-tuning. _Nat. Mach. Intell._ 6 , 548–557 (2024). doi:10.1038/s42256-024-00836-4 

   50. F. Cunningham, J. E. Allen, J. Allen, J. Alvarez-Jarreta, M. R. Amode, I. M. Armean, O. Austine-Orimoloye, A. G. Azov, I. Barnes, R. Bennett, A. Berry, J. Bhai, A. Bignell, K. Billis, S. Boddu, L. Brooks, M. Charkhchi, C. Cummins, L. Da Rin Fioretto, C. Davidson, K. Dodiya, S. Donaldson, B. El Houdaigui, T. El Naboulsi, R. Fatima, C. G. Giron, T. Genez, J. G. Martinez, C. Guijarro-Clarke, A. Gymer, M. Hardy, Z. Hollis, T. Hourlier, T. Hunt, T. Juettemann, V. Kaikala, M. Kay, I. Lavidas, T. Le, D. Lemos, J. C. Marugán, S. Mohanan, A. Mushtaq, M. Naven, D. N. Ogeh, A. Parker, A. Parton, M. Perry, I. Piližota, I. Prosovetskaia, M. P. Sakthivel, A. I. A. Salam, B. M. Schmitt, H. Schuilenburg, D. Sheppard, J. G. Pérez-Silva, W. Stark, E. Steed, K. Sutinen, R. Sukumaran, D. Sumathipala, M.-M. Suner, M. Szpak, A. Thormann, F. F. Tricomi, 

      - D. Urbina-Gómez, A. Veidenberg, T. A. Walsh, B. Walts, N. Willhoft, A. Winterbottom, E. Wass, M. Chakiachvili, B. Flint, A. Frankish, S. Giorgetti, L. Haggerty, S. E. Hunt, G. R. IIsley, J. E. Loveland, F. J. Martin, B. Moore, J. M. Mudge, 

      - M. Muffato, E. Perry, M. Ruffier, J. Tate, D. Thybert, S. J. Trevanion, S. Dyer, P. W. Harrison, K. L. Howe, A. D. Yates, D. R. Zerbino, P. Flicek, Ensembl 2022. _Nucleic Acids Res._ 50 (D1), D988–D995 (2022). doi:10.1093/nar/gkab1049 Medline 

   51. N. A. O’Leary, M. W. Wright, J. R. Brister, S. Ciufo, D. Haddad, R. McVeigh, B. Rajput, B. Robbertse, B. Smith-White, D. Ako-Adjei, A. Astashyn, A. Badretdin, Y. Bao, O. Blinkova, V. Brover, V. Chetvernin, J. Choi, E. Cox, O. Ermolaeva, C. M. Farrell, T. Goldfarb, T. Gupta, D. Haft, E. Hatcher, W. Hlavina, V. S. Joardar, V. K. Kodali, W. Li, D. Maglott, P. Masterson, K. M. McGarvey, M. R. Murphy, K. O’Neill, S. Pujar, S. H. Rangwala, D. Rausch, L. D. Riddick, C. Schoch, A. Shkeda, S. S. Storz, H. Sun, F. Thibaud-Nissen, I. Tolstoy, R. E. Tully, A. R. Vatsan, C. Wallin, D. Webb, W. Wu, M. J. Landrum, A. Kimchi, T. Tatusova, M. DiCuccio, P. Kitts, T. D. Murphy, K. D. Pruitt, Reference sequence (RefSeq) database at NCBI: Current status, taxonomic expansion, and functional annotation. _Nucleic Acids Res._ 44 (D1), D733–D745 (2016). doi:10.1093/nar/gkv1189 Medline 

   52. C. Lo Giudice, F. Zambelli, M. Chiara, G. Pavesi, M. A. Tangaro, E. Picardi, G. Pesole, UTRdb 2.0: A comprehensive, expert curated catalog of eukaryotic mRNAs untranslated regions. _Nucleic Acids Res._ 51 (D1), D337–D344 (2023). doi:10.1093/nar/gkac1016 Medline 

   53. Y. Kim, Convolutional neural networks for sentence classification. arXiv:1408.5882 [cs.CL] (2014). 

41. J. Chen, M. B. Kastan, 5′-3′-UTR interactions regulate p53 mRNA translation and provide a target for modulating p53 induction after DNA damage. _Genes Dev._ 24 , 2146–2156 (2010). doi:10.1101/gad.1968910 Medline 

First release: 28 August 2025 

science.org 

( _Page numbers not final at time of first release_ ) 11 

54. J. A. Juno, H.-X. Tan, W. S. Lee, A. Reynaldi, H. G. Kelly, K. Wragg, R. Esterbauer, H. E. Kent, C. J. Batten, F. L. Mordant, N. A. Gherardin, P. Pymm, M. H. Dietrich, N. E. Scott, W.-H. Tham, D. I. Godfrey, K. Subbarao, M. P. Davenport, S. J. Kent, A. K. Wheatley, Humoral and circulating follicular helper T cell responses in recovered patients with COVID-19. _Nat. Med._ 26 , 1428–1434 (2020). doi:10.1038/s41591020-0995-0 Medline 

55. H. Zhang, H. Liu, Y. Xu, H. Huang, Y. Liu, J. Wang, Y. Qin, H. Wang, L. Ma, Z. Xun, X. Hou, T. K. Lu, J. Cao, Deep generative models design mRNA sequences with enhanced translational capacity and stability. Zenodo (2025); https://doi.org/10.5281/zenodo.16395768. 

56. A. Radford, K. Narasimhan, T. Salimans, I. Sutskever, Improving language understanding by generative pre-training (2018); - - 

https://cdn.openai.com/research covers/language unsupervised/language_understanding_paper.pdf. 

ACKNOWLEDGMENTS 

- The authors thank other current or former employees, contractors, or consultants of Raina Biosciences who provide advice or assistance on the studies described in the manuscript. The authors thank J. Zha and C. Lai for their valuable discussion. Funding: The work is funded by Raina Biosciences. Author contributions: Conceived idea and designed the study: H.Z., T.K.L., J.C.; Designed the algorithms: H.Z.; Implemented the algorithm and performance bioinformatic analysis: H.Z., Y.X., H.H.; Designed and performed in vitro and in vivo experiments and analyzed data: J.C., H.Z., H.L., Y.L., Y.Q., Z.H., X.H.; Performed DNA construction, mRNA and circular RNA production and analysis, luciferase assays: J.W., H.W., L.M.; Wrote the paper: H.Z., T.K.L., J.C.; All authors discussed the results and edited the manuscript. Competing interests: H.Z. and J.C. have filed patent applications on the work. T.K.L. is a co-founder of Senti Biosciences, Synlogic, Engine Biosciences, Tango Therapeutics, Corvium, BiomX, Eligo Biosciences, Bota.Bio, NE47Bio, Raina Bio. T.K.L. also holds financial interests in nest.bio, CognitoHealth, Quark Biosciences, Personal Genomics, Lexent Bio, Pulmobiotics, Provectus Algae, Invaio, NSG Biolabs, PairX, NSG Ventures, Integrated Biosciences, Flagship VL43, Resvita Bio, Absci. H.Z., H.L., H.H., Y.L., J.W., Y.Q., H.W., L.M., Z.X., X.H., J.C. are employees of Raina Biosciences. Y.X. is the intern of Raina Biosciences. Other authors declare no competing interests. Data and materials availability: The mRNA sequences used in the biological experiments were listed in the supplementary materials and data S1. The training datasets and in silico analysis data are described in the supplementary materials and available in data S2 to S4. The code and models are available on Zenodo ( _55_ ). The most updated code can be found at Github 

   - (https://github.com/RainaBio/GEMORNA). License information: Copyright © 2025 the authors, some rights reserved; exclusive licensee American Association for the Advancement of Science. No claim to original US government works. https://www.science.org/about/science-licenses-journal-article-reuse 

## **SUPPLEMENTARY MATERIALS** 

science.org/doi/10.1126/science.adr8470 Supplementary Text Figs. S1 to S15 Tables S1 and S2 Reference ( _56_ ) MDAR Reproducibility Checklist Data S1 to S4 

Submitted 18 July 2024; resubmitted 4 March 2025 Accepted 6 August 2025 Published online 28 August 2025 10.1126/science.adr8470 

First release: 28 August 2025 

science.org 

( _Page numbers not final at time of first release_ ) 12 

**==> picture [540 x 434] intentionally omitted <==**

Fig. 1. Overview of designing full-length therapeutic mRNAs with GEMORNA. ( A ) Schematic representation of all possible mRNAs encoding firefly luciferase, including the 5′ UTR, CDS, and 3′ UTR sequences, illustrating the vast potential mRNA design space. Arrows between adjacent nucleotides (or codons) indicate possible choices at each position, with each path in the graph represents a unique full-length mRNA sequence with distinct UTR and CDS configurations. The highlighted blue path represents the natural alpha-globin UTRs with a codon-optimized CDS, while the purple path corresponds to GEMORNA’s design. Note that the UTR’s length ( _N_ 1 and _N_ 2) can vary, whereas the CDS length ( _L_ ) is constrained by the required protein length. _C_ ( _yi_ ) denotes the number of possible codon choice for a given amino acid _yi_ at each position. ( B ) GEMORNA-driven full-length mRNA design pipeline. The vast total design space is narrowed down by GEMORNA into a high-potency generation space, further validated through in vitro and in vivo experiments to reach hit space. To achieve this, GEMORNA models are trained to capture key features influencing mRNA expression and stability, ensuring that the GEMORNA mRNAs fall within the high-potency generation space. 

First release: 28 August 2025 

science.org 

( _Page numbers not final at time of first release_ ) 13 

**==> picture [540 x 603] intentionally omitted <==**

First release: 28 August 2025 

science.org 

( _Page numbers not final at time of first release_ ) 14 

Fig. 2. The architecture of our GEMORNA-CDS model for CDS design, along with in silico analysis and in vitro experimental results of CDS sequences generated by GEMORNA-CDS. Compared to conventionally designed CDS sequences, GEMORNA-generated CDSs exhibited better codon usage and enhanced translational capacity. ( A and B ) Schematic visualization of the GEMORNA-CDS model for training (A) and inference (B). ( C and D ) One-dimensional (C) and two-dimensional (D) visualizations of various optimization objectives for CDSs from different sources. More than 3,700 proteins from were used as the target sequences. Random CDSs were generated by randomly selecting codons at each position. CAI-optimized CDSs were generated using high-frequency codons, ensuring a CAI > 0.9. ( E ) Correlations between the optimization objectives and experimental data on expression levels and half-life. ( F ) Expression levels of different Fluc2P CDSs at 48 hours in HEK293T cells ( _n_ = 3 biological replicates). Error bars represent the standard deviation of mean. GEMORNA-generated CDSs (abbreviated as “GMR-”) were compared to a variety of CDSs generated from classical methods, while UTRs were kept unchanged. ( G ) Ratio of expression levels at 48 hours to expression levels at 24 hours in HEK293T cells as a measure of in-cell stability over time. One-way ANOVA was used for statistical analysis (** _P <_ 0.01, *** _P <_ 0.001, **** _P <_ 0.0001). 

First release: 28 August 2025 

science.org 

( _Page numbers not final at time of first release_ ) 15 

**==> picture [504 x 663] intentionally omitted <==**

First release: 28 August 2025 

science.org ( _Page numbers not final at time of first release_ ) 16 

Fig. 3. The architecture of our GEMORNA-UTR model, and the in silico analysis and in vitro experimental results of UTR sequences generated by GEMORNA-UTR. ( A and B ) Schematic visualization of the GEMORNA-UTR model architecture at training time (A) and inference time (B). ( C ) Utilizing a predictive model, PRED-5UTR, to identify natural UTRs with high predicted mean ribosome load for fine-tuning. ( D ) Distributions of max identity, MRL and MFE between natural and GEMORNA 5′ UTRs. A small max identity indicates a low sequence similarity between our AI-generated UTRs and all natural UTRs in the reference database. ( E and F ) Relative Fluc activities of the benchmark 5′ UTRs (E) and the GEMORNA-generated 5′ UTRs (F), normalized to BNT162b2 5′ UTR. Error bars represent the standard deviation of mean. ( G ) Correlation of Fluc activities between HEK293T and HepG2 cells with varying 5′ UTRs. ( H ) Illustration of UTR pairs and their validation on Fluc2P and CD19-CAR targets. ( I ) Most UTR pairs exhibited enhanced expression levels than the BNT162b2 benchmark across both targets. ( J ) Normalized Fluc activities of UTR pair groups, where each 5′ UTR is paired with varying 3′ UTRs. ( K ) Normalized CD19 CAR expression levels of UTR pair groups. ( L ) 5′ UTR activities as shown in (F) compared to the mean of 5′ UTR activities presented in (J) and (K). ( M ) Correlation of UTR pair performance across two protein targets. The experiments were performed with _n_ = 3 biological replicates. 

First release: 28 August 2025 

science.org 

( _Page numbers not final at time of first release_ ) 17 

**==> picture [540 x 560] intentionally omitted <==**

First release: 28 August 2025 

science.org 

( _Page numbers not final at time of first release_ ) 18 

Fig. 4. By combining GEMORNA-generated CDS and UTRs, we designed full-length mRNAs with stronger in vitro protein expression and in vivo potency compared with conventionally-designed counterparts and commercial products. ( A ) Summary of the targets and pipelines for full-length mRNA validation. ( B ) Normalized Fluc activities of seven full-length mRNAs encoding the Fluc2P reporter with varying UTRs and CDSs. ( C ) Normalized Fluc activities across two cell lines. ( D to H ) In vitro antigen expression and in vivo immunogenicity experimental results of COVID-19 mRNA vaccine. (D) In vitro expression level comparison of five optimized CDSs for the COVID-19 vaccine antigen. All sequences were constructed with BNT162b2’s UTRs; LinearDesign represents the CDS of LinearDesign Seq-C (13), but with two changes: (1) two corresponding codons were altered to include the “2P” mutation in protein sequence, and (2) m1Ψ modification was used in place of unmodified uridine. (E) In vitro expression level comparison of full-length mRNA design for the COVID-19 vaccine antigen. (F) Timeline of injections and serum collection for in vivo COVID-19 mRNA experiment. (G) Comparison of anti-spike IgG titer on Day 21 at a 3 μg dose ( _n_ = 5 mice per group). (H) Timecourse of anti-spike IgG titers through Day 56. (I-L) In vitro and in vivo protein expression of EPO mRNAs. ( I ) Normalized EPO activity comparison of eight full-length mRNAs in HEK293T cells. ( J ) Time-course of EPO activity through 72 hours post-transfection. ( K ) Distribution of EPO activity at 48 hours post-transfection in HEK293T and HepG2 cells, comparing GEMORNA designs to the benchmark. ( L ) Comparison of EPO expression in mice over time ( _n_ = 4 mice per group); values below 1 are not displayed. In vitro experiments were performed with _n_ = 3 biological replicates. Error bars represent the standard deviation of mean for all in vitro data and in vivo EPO data. Error bars represent geometric error of geometric mean for in vivo COVID data. One-way ANOVA was used for statistical analysis (* _P <_ 0.05, ** _P <_ 0.01, *** _P <_ 0.001, **** _P <_ 0.0001). 

First release: 28 August 2025 

science.org 

( _Page numbers not final at time of first release_ ) 19 

**==> picture [540 x 598] intentionally omitted <==**

First release: 28 August 2025 

science.org 

( _Page numbers not final at time of first release_ ) 20 

Fig. 5. The GEMORNA platform is able to generate circRNAs with improved expression level, durability and potency compared with conventionally-designed and patented counterparts. ( A ) Our GEMORNA circRNA topology integrates with mined IRESs and AI-generated CDSs. ( B ) The optimized circRNA topology proposed by Chen _et al_ . which uses screened or optimized UTRs, IRES and CDSs; this topology was used as a benchmark compared with our GEMORNA-enabled design approach. ( C to E ) Comparison of NanoLuc luciferase expression levels and expression durability between GEMORNA circRNAs and a benchmark circRNA in HEK293T cells. Accumulated NanoLuc luciferase within 144 hours post-transfection (C), ratios of NanoLuc product at 144 hours to product at 24 hours (D), and normalized NanoLuc luciferase activities from 24 hours to 144 hours (E) are shown. ( F to H ) Comparison between GEMORNA circRNAs and benchmark circRNA expressing EPO protein in HEK293T cells and in mice. Accumulated EPO protein levels over 144 hours are shown in (F), and expression level ratios of 144 hours to 24 hours are also shown in (G). EPO protein expression levels in mice ( _n_ = 4 mice per group) are shown in (H); values below 1 are not displayed. (I-M) Expression levels, durability and anti-tumor efficacy of three circRNAs expressing CD19 CAR. ( I ) Schematic illustration of the in vitro assay used to measure CD19 CAR activity in T cells. ( J ) Mean Fluorescence Intensity (MFI) of three circRNAs at 24 hours post-transfection. ( K ) Time-course of CD19 CAR positive rate through 168 hours post-transfection. ( L ) Schematic illustration of the PBMC assay used to measure anti-tumor efficacy. ( M ) Comparisons of in vitro T cell-mediated killing of NALM6 cells (E:T=1:6) between GEMORNA circRNAs and two control mRNAs. “Tumor cells”: no T cell-mediated treatment. “Mock”: T cell-mediated treatment without CD19 CAR circRNAs transfected. “Benchmark-1”, “Benchmark-2” and “GEMORNA”: T cell-mediated treatments with transfected codon-optimized circRNAs, patented circRNAs and GEMORNA circRNAs, respectively; all these circRNAs encode CD19 CAR. In vitro experiments were performed with _n_ = 3 biological replicates. Error bars represent the standard deviation of mean. One-way ANOVA was used for statistical analysis (* _P <_ 0.05, ** _P <_ 0.01, *** _P <_ 0.001, **** _P <_ 0.0001). 

First release: 28 August 2025 

science.org 

( _Page numbers not final at time of first release_ ) 21 

