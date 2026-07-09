## **AlphaGenome: advancing regulatory variant effect prediction with a unified DNA sequence model** 

**Žiga Avsec**[1*][�] **, Natasha Latysheva**[1*] **, Jun Cheng**[1*] **, Guido Novati**[1*] **, Kyle R. Taylor**[1*] **, Tom Ward**[1*] **, Clare Bycroft**[1*] **, Lauren Nicolaisen**[1*] **, Eirini Arvaniti**[1*] **, Joshua Pan**[1] **, Raina Thomas**[1] **, Vincent Dutordoir**[1] **, Matteo Perino**[1] **, Soham De**[1] **, Alexander Karollus**[1] **, Adam Gayoso**[1] **, Toby Sargeant**[1] **, Anne Mottram**[1] **, Lai Hong Wong**[1] **, Pavol Drotár**[1] **, Adam Kosiorek**[1] **, Andrew Senior**[1] **, Richard Tanburn**[1] **, Taylor Applebaum**[1] **, Souradeep Basu**[1] **, Demis Hassabis**[1] **and Pushmeet Kohli**[1][�] 

1Google DeepMind, *These authors contributed equally to this work, �avsec@google.com (Z.A.); pushmeet@google.com (P.K.) 

**Deep learning models that predict functional genomic measurements from DNA sequence are powerful tools for deciphering the genetic regulatory code. Existing methods trade off between input sequence length and prediction resolution, thereby limiting their modality scope and performance. We present AlphaGenome, which takes as input 1 megabase of DNA sequence and predicts thousands of functional genomic tracks up to single base pair resolution across diverse modalities – including gene expression, transcription initiation, chromatin accessibility, histone modifications, transcription factor binding, chromatin contact maps, splice site usage, and splice junction coordinates and strength. Trained on human and mouse genomes, AlphaGenome matches or exceeds the strongest respective available external models on 24 out of 26 evaluations on variant effect prediction. AlphaGenome’s ability to simultaneously score variant effects across all modalities accurately recapitulates the mechanisms of clinically-relevant variants near the** _**TAL1**_ **oncogene. To facilitate broader use, we provide tools for making genome track and variant effect predictions from sequence.** 

## **Introduction** 

Interpreting the impact of genome sequence variation remains a central biological challenge. Non-coding variants, which reside outside of protein-coding regions, are particularly challenging to interpret due to the diverse molecular consequences they can elicit. For example, non-coding variants can modulate genome properties such as chromatin accessibility, epigenetic modifications, and 3D chromatin conformation. Variants can further influence messenger RNA (mRNA) availability by altering expression levels or modifying sequence composition through splicing changes. Additionally, variants can exhibit cell type or tissue-specific effects. Given that over 98% of observed genetic variation in humans is non-coding[1] , global characterization of the complex effects of this vast majority of variants remains intractable without computational predictions. 

Computational methods can learn patterns from experimental data to predict and explain variant effects. One class of methods, sequence-to-function models[2][–][6] , takes a DNA sequence as input and predicts _genome tracks_ – a data format associating each DNA base pair with a value (representing read coverage, count, or signal) derived from experimental assays performed in cell lines or tissues. Genome tracks span various data _modalities_ measuring gene expression (with _output types_ comprising RNAseq, CAGE-seq, PRO-cap), splicing (splice sites, splice site usage, splice junctions), DNA accessibility (DNase-seq, ATAC-seq), histone modification (ChIP-seq), transcription factor binding (TF ChIP-seq), or chromatin conformation (Hi-C/micro-C). Successfully trained sequence-to-function models accurately predict experimental measurements from input sequences. Furthermore, by comparing genome track predictions from an alternative sequence versus a reference sequence, these models can predict the molecular effects of variants. 

Currently, deep learning-based sequence-to-function models face two fundamental tradeoffs con- 

© 2025 Google. All rights reserved 

straining their ability to predict how variants affect diverse modes of biological regulation. First, often due to computational limitations, models must trade off between capturing long-range genomic interactions and achieving nucleotide-level predictive resolution. While models like SpliceAI[5] , BPNet[7] , ProCapNet[8] , and APARENT2[9] provide base-resolution predictions, they are restricted to short input sequences (e.g., 10kb or less), thus missing the influence of distal regulatory elements. Conversely, models such as Enformer[2] and Borzoi[3] can process longer sequences (~200kb to ~500kb) to capture broader context, but at the cost of reducing output resolution (128bp or 32bp bins), which can blur fine-scale regulatory features like splice sites, transcription factor footprints or polyadenylation sites. 

A second tradeoff exists between capturing diverse modalities versus specializing in one or a few. Several state-of-the-art (SOTA) models are highly specialized for single modalities, such as SpliceAI[5] for splice site prediction, ChromBPNet[10] for local chromatin accessibility, or Orca[4] for 3D genome architecture. However, specialized models alone are insufficient for capturing the diverse molecular consequences of variants across modalities. Even within a single modality like splicing, specialized models such as SpliceAI[5] or Pangolin[11] predict certain aspects (such as splice site prediction) while omitting others (such as splice junction prediction or competition between splice sites). Models like DeepSEA[12] , Basenji[13] , Enformer[2] , Sei[14] , and Borzoi[3] have demonstrated the utility and practicality of multimodal models. They allow users to employ a single model for several modalities, instead of requiring multiple specialized models. Furthermore, their learned general sequence representation enables them to be readily fine-tuned for new tasks[15][,][16] . However, these more generalist models can lag behind their specialized counterparts on certain tasks, like splicing, or may lack particular modalities, such as contact maps. 

Here we present AlphaGenome, a model that unifies multimodal prediction, long sequence context, and base-pair resolution into a single framework. The model takes 1 megabase (Mb) of DNA sequence as input and predicts a diverse range of genome tracks across numerous cell types. AlphaGenome’s splicing predictions include a novel splice junction prediction approach alongside splice site usage prediction. We evaluated AlphaGenome’s performance using a comprehensive set of benchmarks, covering both its ability to accurately predict genome tracks on previously unseen DNA sequences and its effectiveness in variant effect prediction tasks. AlphaGenome achieved SOTA performance on 22 out of 24 genome track prediction tasks and 24 out of 26 variant effect prediction tasks. We performed extensive ablations of target resolution, sequence length, distillation, and modality combinations to explain AlphaGenome’s performance and inform design choices for future sequence-to-function models. We envisage AlphaGenome will provide a powerful and extensible foundation for analyzing the regulatory code within the genome. 

We first present key technical details of the AlphaGenome data and training procedure, alongside a high-level summary of our evaluations (Fig. 1). We then demonstrate high-fidelity genome track prediction performance, a prerequisite for variant effect prediction (Fig. 2). Next, we focus on variant effect prediction with modality-specific deep dives into splicing (Fig. 3), gene expression (Fig. 4), and chromatin accessibility (Fig. 5). Finally, we highlight the model’s utility in cross-modality variant interpretation (Fig. 6) and dissect the impact of modeling choices on AlphaGenome’s performance (Fig. 7). 

## **Results** 

## **A unifying DNA sequence-to-function model** 

AlphaGenome is a deep learning model designed to learn the sequence basis of diverse molecular phenotypes from human and mouse DNA (Fig. 1a). It simultaneously predicts 5,930 human or 1,128 mouse genome tracks across 11 modalities covering gene expression (RNA-seq, CAGE, PRO-cap), detailed splicing patterns (splice sites, splice site usage, splice junctions), chromatin state (DNase, ATAC-seq, histone modifications, TF binding), and chromatin contact maps. These span a variety of biological contexts, such as different tissue types, cell types and cell lines (see Supplementary Table 1 

2 

**==> picture [452 x 200] intentionally omitted <==**

**----- Start of picture text -----**<br>
a Input 1 Mb DNA sequence b  Pre-training process c  Distillation process<br>Sequencepartitioning 1 Mb intervalsSample A G T C AG T C 1 Mb intervalsSample AG T C A G T C<br>Encoders Random shift T C A G TC A G Random shift TC A G T C A G<br>Interconnecteddevices Transformers 50% reverse C T G A CT G A 50% reversecomplement CT G A C T G A<br>complement Random<br>Decoders mutations C G G C C T G A<br>Output types<br>RNA-seq 667 173 1 bp Teachers Student<br>CAGE 546 188 1 bp<br>PRO-cap 12 0 1 bp<br>DNase 305 67 1 bp<br>ATAC 167 18 1 bp<br>Histone mods 1116 183 128 bp Observed Predicted Predicted Predicted<br>target<br>TF binding 1617 127 128 bp<br>Loss Loss<br>Splice sites 4 4 1 bp<br>Splice junctions 734 180 1 bp<br>Splice site usage 734 180 1 bp Model type Data split<br>Contact maps 28 8 2048 bp<br>5930 1128<br>Pre-trained Distilled Fold split (0 – 3) All-folds<br>HumanMouse Resolution<br>**----- End of picture text -----**<br>


|Alph<br>im<br>**d  Track prediction: Pre-trained model, fold split**<br>Splicing<br>Splice site usage<br>1 bp<br>DeltaSplice<br>Pearson r<br>RNA<br>expression<br>RNA-seq coverage<br>1 bp<br>Borzoi<br>Pearson r<br>1 bp<br>Gene<br>DeltaSplice<br>auPRC<br>Splice site classification<br>**Evaluation**<br>**Resolution**<br>**Compa**<br>**Metric**<br>**Modality**<br>32 bp<br>Borzoi<br>RNA-seq gene expr. LFC<br>Gene<br>Borzoi<br>Pearson r<br>CAGE coverage<br>32 bp<br>Borzoi<br>Borzoi<br>Pearson r<br>Spearman r<br>128 bp<br>Enformer<br>32 bp<br>Borzoi<br>DNA<br>accessibility<br>128 bp<br>Enformer<br>32 bp<br>Borzoi<br>128 bp<br>Enformer<br>Histone ChIP-seq<br>coverage<br>32 bp<br>Borzoi<br>Pearson r<br>128 bp<br>Enformer<br>TF ChIP-seq<br>coverage<br>32 bp<br>Borzoi<br>Pearson r<br>128 bp<br>Enformer<br>Orca Contact maps<br>4000 bp<br>Orca<br>Pearson r<br>Orca Contact maps<br>cell type diff<br>4000 bp<br>Orca<br>Pearson r<br>Histone<br>modifications<br>TF binding<br>Contact maps<br>DNase-seq<br>coverage<br>Pearson r<br>1b p<br>ChromBPNet<br>ATAC-seq<br>coverage<br>Pearson r<br>1 bp<br>ChromBPNet<br><br>Alternative PA|**e  Variant effect prediction: Distilled model, all-folds**<br>**Evaluation**<br>**Modality**<br>**Type**<br>**rison**|**e  Variant effect prediction: Distilled model, all-folds**<br>**Evaluation**<br>**Modality**<br>**Type**<br>**rison**|**e  Variant effect prediction: Distilled model, all-folds**<br>**Evaluation**<br>**Modality**<br>**Type**<br>**rison**|AlphaGenome relative<br>improvement (%)<br>eltaSplice<br>Pangolin<br>Pangolin<br>Pangolin<br>Pangolin<br>Borzoi<br>Borzoi<br>Borzoi<br>Borzoi<br>omBPNet<br>Borzoi<br>Borzoi<br>Borzoi<br>Pangolin<br>**Comparison**<br>Borzoi<br>AbSplice<br>Borzoi<br>8.8<br>13.0<br>15.0<br>-1.1<br>25.5<br>-5.7<br>13.9<br>13.0<br>59.1<br>13.7<br>2.9<br>3.7<br>6.0<br>2.8<br>18.0<br>8.0<br>6.3<br>0<br>20<br>40<br>60|
|---|---|---|---|---|
||1.0<br>67||ClinVar noncoding<br>ClinVar splice site region<br>Causality||
||42<br>6.3<br>1.4<br>2.4<br>5.0<br>3.1<br>2.7<br>3.4<br>8.3<br>2.4<br>4.7<br>19.0<br>13.1<br>-0.3<br>4.4<br>17.4<br>.<br>32.6<br>4.6||||



Figure 1 _|_ **AlphaGenome model architecture, training regimes, and comprehensive evaluation performance. (a)** Model overview. AlphaGenome processes 1 Mb DNA sequences and species identity (human/mouse) to predict 5,930 human or 1,128 mouse genome tracks across diverse cell types and 11 output types at specific resolutions (indicated far right). Computation leverages sequence parallelism, breaking the 1 Mb DNA sequence into 131 kb chunks processed across devices. The core architecture features a U-Net-style design comprising an encoder (downsampling the sequence), transformers with inter-device communication, and a decoder (upsampling), which feed into task-specific output heads responsible for generating the final predictions at their respective assay-specific resolutions (detailed in Extended Data Fig. 1). **(b)** 1 Mb DNA intervals are sampled from cross-validation folds, augmented (shifted and reverse complemented), and used to train the model against experimental targets, yielding fold-specific and _all-folds_ teacher models. **(c)** A student model learns to reproduce predictions from frozen _all-folds_ teacher models using augmented and mutationally perturbed input sequences, yielding a single model suitable for variant effect prediction. **(d)** Relative performance improvement (%) of AlphaGenome over the best competing model for a selection of genome track prediction tasks across different modalities and resolutions (Supplementary Table 3). For classification tasks, we adjust the relative improvement to account for the performance of a random classifier (Methods). PA: polyadenylation. **(e)** Relative performance improvement of AlphaGenome over the best competing model for a subset of variant effect prediction tasks (Supplementary Table 4). The ds/caQTL direction (causality) rows represent the average relative improvement across multiple similar datasets (Methods). 

3 

for summary and Supplementary Table 2 for complete metadata). These predictions are made on the basis of 1 Mb of DNA sequence, a context length designed to encompass a substantial portion of the relevant distal regulatory landscape; for instance, 99% (465/471) of validated enhancer-gene pairs fall within 1 Mb[17] . 

AlphaGenome employs a U-Net-inspired[3][,][18] backbone architecture (Fig. 1a; Extended Data Fig. 1) to efficiently process input sequences into two types of sequence representations: 1-dimensional embeddings (at 1 bp and 128 bp resolutions) that correspond to representations of the linear genome, and 2-dimensional embeddings (2048 bp resolution) that correspond to representations of spatial interactions between genomic segments. The 1-dimensional embeddings serve as the basis for genomic track predictions, while the 2-dimensional embeddings are the basis for predicting pairwise interactions (contact maps). Within the architecture, convolutional layers model local sequence patterns necessary for fine-grained predictions, while transformer blocks model coarser but longer-range dependencies in the sequence such as enhancer-promoter interactions. Basepair resolution training on the full 1 Mb sequence is enabled by sequence parallelism across 8 interconnected Tensor Processing Unit (TPUv3) devices. Genomic track predictions are linear transformations of these sequence embeddings, aside from splice junction count prediction, which uses a separate mechanism that captures interactions between 1-dimensional embeddings of donor/acceptor pairs (Extended Data Fig. 1). 

We trained the model using a two-stage process: pre-training and distillation. The pre-training phase (Fig. 1b) utilizes the observed experimental data to produce two types of models. _Fold-specific_ models are trained using a 4-fold cross-validation scheme (Methods), training on 3/4 of the reference genome while holding out the remaining 1/4 for validation and testing, and are used to evaluate AlphaGenome’s generalization by predicting genomic tracks on unseen (test) reference genome intervals (Fig. 1b). Additionally, _all-folds_ models are trained on all available intervals of the reference genome, and serve as teachers for the second stage: distillation (Fig. 1c). In the distillation phase, a single _student_ model, sharing the pre-trained architecture, is trained to predict the output of an ensemble of _all-folds_ teachers using randomly augmented input sequences (Methods). This distilled student model, as shown previously[19] , achieves improved robustness and variant effect prediction (VEP) accuracy in a single model instance, making predictions across all modeled modalities and cell types with a single device call per variant. Taking less than one second on a NVIDIA H100 GPU, the student model is highly efficient for large-scale variant effect prediction relative to the alternative approach of ensembling several independently trained models. 

## **Evaluating AlphaGenome on genome track and variant effect prediction tasks** 

To characterize AlphaGenome’s model performance, we first assessed its generalization to unseen genome intervals, a prerequisite for high-quality variant effect prediction. We conducted 24 genome track evaluations, encompassing all 11 predicted modalities (Methods, Supplementary Table 3). For out-of-fold evaluations, pre-trained, fold-specific AlphaGenome models were used and compared against the strongest available external model for each respective task. AlphaGenome outperformed these external models on 22 out of 24 evaluations (Fig. 1d; Extended Data Fig. 3, Supplementary Table 3). Notably, AlphaGenome exhibited a +17.4% relative improvement in cell type-specific gene-level expression log-fold change (LFC) prediction compared to Borzoi[3] , another multimodal sequence model (Fig. 1e, stratified metrics in Extended Data Fig. 3e). AlphaGenome also outperformed specialized single-modality models on their respective tasks, such as Orca[4] on contact maps (contact map Pearson _r_ +6.3%, cell type-specific differences +42.3%, Fig. 1d; Extended Data Fig. 4), ProCapNet[8] on transcription initiation tracks (+15% total counts Pearson _r_ , Extended Data Fig. 3f), and ChromBPNet[10] on accessibility (+8% for ATAC, +19% for DNase on total counts Pearson _r_ , Extended Data Fig. 3g). 

We next evaluated the model’s performance on predicting variant effects. We assembled a second set of 26 variant effect prediction benchmarks across gene expression, splicing, polyadenylation, enhancergene linking, DNA accessibility and TF binding. Again, we compared against the strongest externally 

4 

available model on each task (Methods, Supplementary Table 4). For variant effect prediction, we used the distilled student model. AlphaGenome matched or outperformed the external models on 24 out of 26 evaluations (Fig. 1e, Supplementary Table 4). This included strong performance in quantitative trait loci (QTL) evaluations, such as sign prediction for expression QTLs (+25.5% versus Borzoi[3] ) and accessibility QTLs (+8.0% versus ChromBPNet[10] , average across five datasets; Methods), demonstrating its strength against both multimodal and specialized single-modality baselines. Collectively, these results demonstrate that AlphaGenome more accurately models both genome tracks and variant effects. 

## **AlphaGenome achieves state-of-the-art genome track prediction across modalities** 

Given AlphaGenome’s strong performance on genome track evaluations, we investigated its track predictions in more detail. Fold-specific, pre-trained AlphaGenome models demonstrated high concordance between predicted and observed read coverage on unseen genome intervals (Fig. 2). As an example, predicted HepG2 genome tracks over the _LDLR_ gene showcased strand-specific, basepair-resolution RNA-seq coverage over exons, along with predicted splice sites, splice site usage and splice junction read coverage (Fig. 2b). Additional examples illustrating splicing, gene expression, and chromatin track predictions are provided in Supplementary Figs. 1 to 3, and finer delineation of genomic features such as exon boundaries is highlighted in Supplementary Fig. 4. 

Quantitatively, we observed strong Pearson correlations ( _r_ ) between predicted and observed signals for functional genomics tracks in both human and mouse genomes (Fig. 2c), both across all tracks and when subsetting by biosample types or data sources (Supplementary Fig. 5). While overall expression levels are predicted well, accurately capturing cell type-specific expression deviations remains a challenging task (Fig. 2d, Supplementary Fig. 2j). 

On splicing modalities (Extended Data Fig. 2a), AlphaGenome accurately predicts splice sites (Extended Data Fig. 2b) and splice site usage (Extended Data Fig. 2b,c). It also accurately predicts quantitative splice junction read coverage, PSI5, and PSI3 within various tissues, achieving high correlation with experimental measurements (Fig. 2e; Extended Data Fig. 2b,d,e; Methods). While AlphaGenome demonstrates the ability to predict tissue-specific alternative splicing in some instances (Supplementary Fig. 1), further improvements are needed to precisely predict intermediate splicing efficiencies and to capture tissue-specific nuances (Extended Data Fig. 2c,e). 

## **AlphaGenome is a state-of-the-art splicing variant effect prediction model** 

One of the major ways genetic variants cause disease is by disrupting splicing[21] , a process that produces mature RNA sequences by excising introns and ligating exons at splice junctions. Splicing outcomes can be modeled at three levels: the probability that any given nucleotide acts as a splice donor or acceptor (splice site prediction)[5][,][11][,][22] , the competitive selection among potential splice sites (splice site usage prediction)[11][,][22] , and the prediction of specific introns (splice junction prediction). AlphaGenome is the first system to predict all three of these quantities alongside direct RNA-seq coverage prediction, thereby providing a more comprehensive view of the splicing-related molecular consequences of variants (Fig. 3a). 

To illustrate the distilled AlphaGenome’s capacity to simultaneously predict multiple relevant splicing variant effects, we first probed its ability to recapitulate known biological outcomes. We interrogated a 4 bp deletion (chr3:197081044:TACTC>T), a variant empirically observed to cause exon skipping in tibial artery tissue in a GTEx[23] sample (Fig. 3b). AlphaGenome accurately predicted this established consequence across all levels: a substantial reduction in the predicted usage of the affected exon’s splice site, the loss of predicted junctions linking the skipped exon edges, the emergence of a putative junction bypassing the exon, and a strong decrease in predicted RNA-seq coverage of the exon. Similarly, AlphaGenome’s predictions accurately captured the novel splice junction and extended exon induced by the chr21:46126238:G>C variant, an effect observed in a heterozygous GTEx RNA-seq sample 

5 

**==> picture [461 x 301] intentionally omitted <==**

**----- Start of picture text -----**<br>
a  Example AlphaGenome track predictions b  Example predictions with splicing<br>DNM2 SMARCA4 DOCK6 RGL3 ZNF627 Transcript LDLR<br>SLC44A2 CARM1 LDLR TSPAN16 ECSIT 1.0<br>(GENCODETranscriptsv46) ILF3QTRT1 C19orf38TMED1TIMM29YIPF2 SPC24KANK2ANGPTL8RAB3DPLPPR2PRKCSHODAD3ZNF653CNN1ACP5 Pred splice acceptor (+)Pred splice donor (+) 0.51.00.5<br>EPOR 1<br>TMEM205 Splice site Obs 0<br>10 SWSAP1 Usage (+) Pred 1<br>Obs 0 0<br>RNA-seq (+) 10<br>Pred 0 Pred splicejunctions<br>10<br>RNA-seq (–) ObsPred 1000 RNA-seq (+) ObsPred 2.50.02.50.0<br>100 1.109 1.110 1.111 1.112 1.113<br>Obs 0 Position on chromosome 19 ×10 [7]<br>ATAC Pred 100<br>0 Cell line: HepG2 chr19:11086619-11136619 (50 kb)<br>DNase Obs 500 c  Track prediction performance on held out intervals<br>Pred 50 Resolution: 1 bp 128 bp 2048 bp<br>0<br>H3K27ac ObsPred 500050000 1.000.50 0.86 0.820.70 0.560.81 0.810.60 0.46 0.490.70 0.730.67 0.710.52 0.570.59 0.780.70 0.63 Human<br>0 Mouse<br>Obs 50000 0.00<br>CTCF<br>Pred 5000<br>0<br>1.06 Obs<br>1.08 d  RNA-seq gene-level prediction e  Splice junction counts prediction<br>Contactmaps 1.101.12 1.00 0.82 [0.85] 0.52 0.560.58 0.62 54 Brain cortex0.76 Lung0.75 Whole blood0.75<br>0.50 3<br>1.14 2<br>1.16 Pred 0.00 Raw Norm. Norm. 10<br>1.06 1.08 1.10 1.12 1.14 1.16 Cross-gene Cross-track 0 2 Measured normalized read counts4 0 2 4 0 2 4<br>chr19:10587331-11635907 (1 Mb) Position on chromosome 19 ×10 [7]<br>Cell line: HepG2<br>Splice SpliceRNA-seqPRO-cap CAGE ATAC DNase Histone Contactmaps<br>site usagejunctions TF ChIP-seq ChIP-seq<br>0.08 0.08 0.08 0.050.08 0.06 0.070.060.070.050.06 0.04 0.06 0.05 0.04 0.03 0.03<br>Pearson  r per track<br>Pearson  r<br>per track or gene<br>Position on chromosome 19 Predicted counts<br>**----- End of picture text -----**<br>


Figure 2 _|_ **Example AlphaGenome track predictions and detailed performance evaluations. (a)** Observed (Obs) and AlphaGenomepredicted (Pred) genome tracks within a 1 Mb held-out region of human chromosome 19 (0-based coordinates: 10587331-11635907) in the HepG2 cell line. Y-axis scales for each assay are defined in the Methods section. Strand-specific tracks are denoted as positive (+) or negative (-), while strand-agnostic tracks are shown without a strand symbol. Contact maps are pairwise interaction matrices, therefore both x- and y-axes display genome coordinate positions. RNA-, ATAC- and DNase-seq track predictions are at 1 bp resolution; H3K27ac and CTCF ChIP-seq are at 128 bp; and contact maps are at 2048 bp resolution. **(b)** Basepair resolution AlphaGenome predictions for a 50 kb (kilobase) region highlighting detailed splicing (donor/acceptor sites, splice site usage, splice junctions) and RNA-seq predictions around the _LDLR_ gene. ( **b** ) is a zoomed-in view from ( **a** ). **(c)** Performance evaluation across different modalities. Violin plots display the distribution of Pearson correlations between predicted and observed tracks evaluated on held-out test intervals. Each violin plot is grouped by modality and split by organism (human in red, mouse in blue). Filled circles with accompanying numerical values indicate the mean Pearson _r_ per assay group and organism. Splice junction, RNA-seq, PRO-cap, CAGE, and ChIP-seq tracks were log(1 + _𝑥_ ) transformed, while the remainder were untransformed. **(d)** Evaluation of RNA-seq gene log-expression prediction on held-out test intervals. The left-most panel assesses Pearson correlation between predicted and observed log-expression values across all genes within individual tracks. The middle and right-most panels evaluate the prediction of tissue- or cell type-specificity using quantile-normalized expression values (detailed in Methods); correlations are computed either across genes per track (middle) or across tracks per gene (right). **(e)** Predicted versus observed splice junction read counts (log(1 + _𝑥_ ) transformed, _𝑛_ = 1 _,_ 344 _,_ 738) and Pearson r between them in selected human tissues known for having distinct splicing patterns[20] . Each hexagonal bin is colored by the density of the data points in that bin, with warmer colors corresponding to higher density. The diagonal dotted line indicates perfect agreement (predicted = observed). Additional tissues displayed in Extended Data Fig. 2d. 

6 

(Fig. 3c). Finally, _in silico_ mutagenesis (ISM), which systematically predicts effects of all possible single nucleotide variations in a sequence region (Methods), revealed the sequence determinants of the splicing predictions. For example, ISM analysis of exon 9 of the gene _U2SURP_ and its flanking introns highlighted recognizable splicing-related sequence motifs[24][,][25] (Fig. 3d). Further examples of experimentally validated splice disrupting variants identified in individuals with autism spectrum disorders[5] are shown in Supplementary Fig. 6. 

Building on AlphaGenome’s multifaceted splicing predictions, we developed a unified splicing variant scorer to systematically detect splicing-disrupting variants. Specifically, we designed a custom variant scoring strategy for each prediction modality (Fig. 3e, Methods) and summed the individual scores to provide a composite measure of a variant’s predicted effect. We benchmarked this composite scorer against existing methods on a wide range of splicing-related VEP tasks: AlphaGenome performed best on fine-mapped splicing QTL (sQTL) classification[3][,][26] , including both single nucleotide polymorphisms (SNPs) within 10kb of the closest splice site, and proximal variants within 200 bp of splice sites (Fig. 3f); furthermore, it achieved the highest performance at predicting rare SNPs and indels associated with GTEx splicing outliers in both supervised and unsupervised settings (Fig. 3g, Methods). We also evaluated AlphaGenome’s performance at distinguishing pathogenic variants from benign variants in ClinVar[27] , where its composite scores outperformed the existing best method in each category across all three variant categories: deep intronic and synonymous (area under the precision-recall curve, auPRC, 0.66 vs. 0.64 by Pangolin), splice region (auPRC 0.57 vs. 0.55 by Pangolin), and missense (auPRC 0.18 vs. 0.16 by DeltaSplice and Pangolin; Fig. 3h, Supplementary Fig. 7). Conversely, when assessing AlphaGenome’s ability to predict if rare variants disrupt splicing using data from a massively parallel splicing minigene reporter assay (MFASS)[28] , it was outperformed by Pangolin (auPRC 0.54 vs. 0.51) but surpassed SpliceAI and DeltaSplice (both auPRC 0.49; Fig. 3i). Notably, the splice junction scorer alone outperformed previous approaches on all benchmarks except “deep intronic and synonymous” ClinVar variants and MFASS variants, underscoring the importance of modeling splicing at the junction level. In summary, AlphaGenome achieves SOTA splicing variant effect prediction on 6 out of 7 benchmarks, providing a more comprehensive view of altered splicing events and transcript structure. 

## **AlphaGenome improves performance across gene expression regulation tasks** 

Beyond impacting isoform composition via splicing modulation, non-coding variants can significantly influence traits and cause diseases by altering gene expression[31][,][32] . We evaluated AlphaGenome’s ability to predict the impact of variants on gene expression across a range of regulatory mechanisms, including expression quantitative trait loci (eQTLs), enhancer-gene interactions, and alternative polyadenylation (APA). 

## _**Improved prediction of eQTL effects**_ 

We first evaluated AlphaGenome’s ability to predict the impact of eQTLs, which are variants associated with gene expression variation. We developed a variant scoring strategy to quantify a variant’s predicted effect on a gene’s expression level (Fig. 4a; Methods). An example at a known eQTL/sQTL locus (rs9610445, chr22:36201698:A>C, posterior inclusion probability (PIP)=0.90) illustrates the model’s predictions aligning with observed allele-specific expression differences from GTEx data (Fig. 4b). Furthermore, ISM around the variant suggests a possible mechanism: disruption of a predicted splicing motif by the alternative ‘C’ allele, potentially leading to an aberrant transcript (Fig. 4b, inset). Additional examples of eQTL variant prediction and mechanistic interpretation by ISM are shown in Supplementary Fig. 8. 

Using fine-mapped GTEx eQTLs as ground truth, we benchmarked AlphaGenome against the SOTA 

7 

**==> picture [459 x 402] intentionally omitted <==**

**----- Start of picture text -----**<br>
a  Prediction outputs of deep learning splicing models b  Example: skipped exon in GTEx<br>Tissue: Artery (tibial) chr3:197081044:TACTC>T REFALT<br>DLG1<br>0.54 1.02<br>Splice<br>junctions<br>Prediction 0.32<br>** RNA-seq Splice sites/splice sitesusage 10<br>Splice site (SS) RNA-seq 1<br>*32 bp resolution (predicted) 0<br>Splice site usage Predicted RNA-seq 1 #Hom REF: 20  #Het ALT: 1<br>Splice junctions Not predicted (observed) 0<br>chr3:197076044-197086544 (10.5 kb)<br>c  Example: novel splice junction in GTEx d  Example:  in silico  mutagenesis with splice junction scorer<br>Tissue: Aorta   chr21:46126238:G>C<br>COL6A2 Sequence color code:  ACGT<br>25.0 28.64 28.75<br>Donor motif<br>Splice<br>junctions 24.45 27.96 25.9 Branchpoint Acceptor motif (GT)<br>(Upstream A)  (AG)<br>5 Polypyrimidine<br>Splice site 1 (Poly T) Exonic motif Intronic motif<br>usage 0<br>RNA-seq 25<br>(predicted) 0 #Hom REF: 20  #Het ALT: 1 0<br>RNA-seq 100<br>(observed) 0<br>chr21:46125238-46126738 (1.5 kb) chr3:143021308-143021408 (100 bp) Exon 9 of  U2SURP<br>e  Splice variant scoring f  sQTL variant causality<br>Gene Variant AlphaGenome<br>0.8 (composite)<br>REF ALT – REF ABS MAX 0.6 AlphaGenome(splice junction)<br>– 0.3, -1.1 0.3, 1.1 1.1 0.4 Pangolin<br>SpliceAl<br>ALT 0.2 DeltaSplice<br>0.0 Borzoi (ensemble)<br>Splice site or splice  Distance <=10 k  Distance <=200<br>junction scores (n=28, 256) (n=20, 210)<br>g  Splicing outlier associated rare variants h  ClinVar (variant pathogenicity prediction) i  MFASS (MPRA tested variants)<br>Zero shot Supervised Deep intronic and synonymous Splice site region Missense<br>0.6<br>0.3 0.3 0.75<br>0.4<br>0.2 0.2 0.50<br>0.1 0.1 AlphaGenome(ensemble) 0.25 0.2<br>0.0 0.0 AbSplice 0.00 0.0<br>SpliceAI Borzoi DeltaSplice Pangolin AlphaGenome<br>ISM score (tissue average)<br>0.76 0.76 0.73 0.73 0.71 0.73 0.79 0.79 0.76 0.75 0.74 0.75<br>mean auPRC<br>Tissue-weighted<br>0.51 0.49 0.49 0.54 0.49<br>0.22 0.23 0.28 0.25 0.66 0.62 0.64 0.62 0.56 0.57 0.56 0.55 0.53 0.55<br>0.14 0.13 0.14<br>auPRC<br>auPRC auPRC 0.19 0.18 0.18 0.16 0.15 0.16<br>0.12 0.05 0.08<br>**----- End of picture text -----**<br>


Figure 3 _|_ **AlphaGenome is a state-of-the-art splicing variant effect prediction model. (a)** Splicing prediction types across deep learning based models (SpliceAI[5] , Borzoi[3] , DeltaSplice[22] , Pangolin[11] , and AlphaGenome). All models predict at 1 bp resolution, with the exception of Borzoi at 32 bp resolution. All models produce explicit splicing predictions except Borzoi, whose splice site predictions are calculated implicitly through the 32 bp RNA-seq coverage outputs. **(b)** Example of a variant causing exon skipping in the _DLG1_ gene. Predicted splice junction, splice site usage, and RNA-seq coverage, as well as the observed RNA-seq coverage for the reference allele (REF, blue) and the alternative allele (ALT, red) are shown. Predicted and observed tracks are from Artery (tibial) tissue. Observed RNA-seq coverage is obtained from GTEx by averaging samples with either the REF or ALT allele. The number of samples per genotype are annotated. #Hom REF: number of individuals homozygous for the REF sequence in GTEx. #Het ALT: number of individual heterozygous for the ALT sequence in GTEx . **(c)** Example of a variant causing alternative splice junction formation in the _COL6A2_ gene by creating a new splicing donor and disrupting the extant one. Predicted and observed tracks are from Aorta tissue. **(d)** _In silico_ mutagenesis of exon 9 of the _U2SURP_ gene and the flanking introns using the mean splice junction score across tissues. Splicing related motifs are highlighted. **(e)** Schema of variant effect prediction with AlphaGenome. The maximum difference between REF and ALT predictions across splice sites or splice junctions is used to score variants (Methods). **(f)** Comparison of AlphaGenome composite and splice junction scorers versus other methods for classifying fine-mapped sQTL variants. Variants are stratified into two groups by distance to the splice site, as done in Borzoi[3] . Tissue-specific scores were used for Borzoi and AlphaGenome. Tissue-specific auPRCs were averaged, weighted by the variant count per tissue. **(g)** Comparison of AlphaGenome versus other methods for predicting whether a rare GTEx variant is associated with a splicing outlier event, as done in AbSplice[29] . AlphaGenome was evaluated in two settings: zero-shot (unsupervised) and supervised. In the latter, AlphaGenome’s scores were used to train an ensemble model, similar to the ensemble model AbSplice. Both ensemble models were trained/evaluated on the same data split of splicing outlier variants (Methods). **(h)** Classifying pathogenic versus benign ClinVar variants based on splicing effects for deep intronic (>6 bp from splice sites) and synonymous (>3 bp from splice sites) variants, variants in the splice site region (within 6 bp intronic or 3 bp exonic or), and missense variants predicted as ‘likely_benign’ by AlphaMissense[30] . **(i)** auPRC on the classification of experimentally validated splice disrupting variants (data from Chong _et al.[28]_ ). MFASS: Multiplexed Functional Assay of Splicing using Sort-seq. MPRA: Massively Parallel Reporter Assay. 

8 

models Borzoi[3] and Enformer[2] . AlphaGenome demonstrated significantly improved prediction of both the magnitude (‘Coefficient’, Spearman _𝜌_ with SuSiE[33] ‘beta posterior’) and direction (‘Sign’, area under the receiver operating curve, auROC) of eQTL effects compared to the previous SOTA, Borzoi (Fig. 4c-f). AlphaGenome improves tissue-weighted mean Spearman _𝜌_ from 0.39 to 0.49 and mean Sign auROC from 0.75 to 0.80. These improvements in Coefficient and Sign prediction were observed broadly across the majority of GTEx tissues, variant-to-TSS distance bins, and variant functional annotation classes (Extended Data Fig. 5a-c). 

As previously reported[34] , performance decays with distance to the target gene across all eQTL tasks (Extended Data Fig. 5f); however, AlphaGenome exhibits mild improvement on Sign/Coefficient prediction for distal variants (>35kb, Fig. 4f, Extended Data Fig. 5b), and top-scoring predictions exhibit high sign accuracy across distance categories (Extended Data Fig. 5g). Additionally, AlphaGenome outperforms Borzoi on Coefficient and Sign prediction for indel (insertion or deletion) eQTLs (Fig. 4c,e, Extended Data Fig. 5d). Notably, AlphaGenome’s effect size predictions for high-confidence eQTLs (scores >99th percentile of common variant effects) highly correlate with observed effects (Spearman _𝜌_ = 0 _._ 73; Extended Data Fig. 5h) and consistently surpass Borzoi’s performance across various quantile score thresholds (e.g., Spearman _𝜌_ 0.73 vs. 0.61 at the ~99th percentile threshold; Extended Data Fig. 5i). 

The overall improvement in prediction accuracy, particularly for the sign of a variant’s effect, translates to substantial gains in practical applications. At a score threshold yielding 90% Sign prediction accuracy, AlphaGenome recovers over twice as many GTEx eQTLs (41%) as Borzoi (19%; Fig. 4g). Applying this improved Sign prediction capability to GWAS interpretation, we evaluated AlphaGenome’s ability to assign a direction of effect to candidate target genes for 18,537 GWAS credible sets (Methods). Using a threshold calibrated to 80% accuracy on eQTLs (Fig. 4g), AlphaGenome assigned a confident sign prediction for at least one variant in 49% of GWAS credible sets (11% using a conservative PIP-weighted scoring approach; Fig. 4h). AlphaGenome and a widely used colocalization method for sign prediction (COLOC H4>0.95)[35] resolve the direction of effect for largely non-overlapping sets of loci (Fig. 4h). This indicates their complementary utility, collectively increasing the total yield of loci with determined effect directions. Furthermore, AlphaGenome resolved ~4-fold more credible sets in the lowest minor allele frequency (MAF) quintile compared to COLOC, likely reflecting its reduced dependence on population genetics parameters that affect power to detect associations (Fig. 4h, stratified bars). Thus, AlphaGenome expands our ability to generate functional hypotheses regarding the direction of GWAS signals, particularly for low-frequency variants. 

AlphaGenome’s performance on distinguishing fine-mapped eQTLs from distance-matched variants (‘Causality’, auROC) was comparable to Borzoi (Fig. 4i). However, leveraging AlphaGenome’s predictions in a supervised framework significantly boosted performance on the causality task: training a random forest model using AlphaGenome’s scores from multiple modalities increased the mean auROC from 0.68 to 0.75, also surpassing previous SOTA performance (mean auROC 0.71 for Borzoi, Fig. 4i). Notably, using features derived from variant scores across _all_ predicted modalities provided a significant performance uplift in this supervised setting compared to using RNA-seq derived scores alone (Extended Data Fig. 5e), highlighting the practical benefit of AlphaGenome’s multimodal predictions for identifying causal expression-modulating variants. 

## _**AlphaGenome enables state-of-the-art enhancer-gene linking**_ 

We then assessed whether AlphaGenome can link enhancer elements to their target genes, given that tissue-specific gene expression is modulated by enhancer-promoter (E-P) interactions, often involving enhancers in distal genomic regions. For this task, we leveraged an independent CRISPRi perturbation dataset from the ENCODE-rE2G study[17] . Evaluated zero-shot, AlphaGenome outperformed Borzoi in identifying validated E-P links, particularly for enhancers located beyond 10kb from the target gene’s TSS (Fig. 4j, Extended Data Fig. 7a; Methods), although both models still somewhat underestimate the impact 

9 

**==> picture [440 x 383] intentionally omitted <==**

**----- Start of picture text -----**<br>
a  RNA-seq variant scoring b  Predictions for a known eQTL<br>APOL4<br>REF Variant Gene MEAN 1.8 LOG(x+1e–3) 0.6 0.40.2 chr22:36201698:A>C#Hom REF:#Hom ALT: 202 REF 1 APOL4 Exon 3<br>0.0 0<br>Exon mask ALT – REF – -0.2 0.60.4 REFALT ALT 0.0−1<br>ALT 1.5 0.4 0.2 in silico  mutagenesis<br>0.0<br>chr22:36201688-36201708 (20 bp)<br>chr22:36184123-36209840 (25 kb) Tissue: Colon (Sigmoid)<br>c  eQTL effect size prediction d  Predicted versus observed e  eQTL sign prediction f  eQTL sign stratified by distance to TSS<br>AlphaGenome<br> ρ = 0.50 (distilled)<br>0.6 1.0 1.0 1.0 Borzoi<br>(ensemble)<br>0.4 0.9 0.9 Enformer<br>0.0 0.8 0.8<br>0.2 0.7 0.7<br>−1.0 0.6 0.6<br>n = 17675<br>0.0 0.5 0.5<br>Coefficient Coefficient(indels) Observed effect size−1 0 1 Sign Sign (indels) 0–3Distance from target gene TSSkb 3–12 kb 12–35 kb >35 kb<br>g  Fraction correct sign h  Coverage of predictions across GWAS loci i  eQTL causality prediction<br>PIP-weighted (90%)<br>1.00 PIP-weighted (80%)<br>0.75 PIP-max (90%)PIP-max (80%) Unresolved 0.8<br>Any variant (90%) AlphaGenome<br>0.50 0.41 0.90 Any variant (80%) only 0.7<br>Small MAF (3678) Both<br>0.25 0.19 Single variant (2046) 0.6<br>Small effect size (3708) COLOC only<br>0.00 Gene probability >0.8 (2014)<br>0.6 0.7 0.8 0.9 1.0 Large effect size (3708) 0.5<br>Target metric value Large MAF (3678)<br>Causality Causality (RF)<br>0.00 0.25 0.50 0.75 1.00 zero-shot supervised<br>Fraction with prediction<br>j  Enhancer-gene linking: ENCODE-rE2G benchmark k  paQTL auPRC by threshold<br>Zero-shot AlphaGenome (distilled) Supervised AlphaGenome+rE2G-extended 0.80 AlphaGenome (distilled)Borzoi (ensemble)<br>1.00 Borzoi 1.00 rE2G extended 0.75<br>(ensemble) rE2G<br>0.75 1/TSS distance 0.75 0.70<br>0.50 0.50 0.65<br>0.25 0.25 0.60<br>0.00 0.00 0.55<br>n = 111 156 202 249 281 407 613<br>0.50<br>50 100 200 300 500 2000 10000<br>Distance (bp) threshold<br>Distance to TSS Distance to TSS<br>All kb kb kb All kb kb kb<br>0–10 10–100 100–2500 0–10 10–100 100–2500<br>Observed<br>Predicted<br>0.49 0.45 0.91<br>0.39 0.24 0.29 0.23 0.80 0.75 0.66 0.77 0.68 0.64 0.84 0.77 0.77 0.70 0.58 0.73 0.73 0.63 0.67 0.61 0.57<br>Tissue-weighted mean Spearman ρ Predicted effect size Tissue-weighted mean auROC Tissue-weighted mean auROC<br>0.75<br>0.71<br>0.68 0.69<br>recovered 0.63 0.64<br>Fraction eQTLs<br>mean auROC<br>Tissue-weighted<br>0.75 0.67 0.91 0.88 0.70 0.80 0.69 0.78 0.76 0.63 0.91 0.90 0.82 0.83 0.80 0.64<br>auPRC 0.43 0.29 0.35 0.24 0.38 0.35 0.18 auPRC<br>0.03<br>**----- End of picture text -----**<br>


Figure 4 _|_ **AlphaGenome predicts the effect of variants on gene expression** . **(a)** Schematic of the variant scoring strategy summarizing the predicted effect of a genetic variant on the expression of a target gene (Methods). **(b)** Example predictions for a known eQTL (chr22:36201698:A>C) with SuSiE PIP > 0.9 in GTEx Colon (Sigmoid) tissue. The alternative ‘C’ allele is associated with lower expression (SuSiE ’beta posterior’ = -0.709), recapitulated in AlphaGenome’s variant score of -1.52 (quantile score -1.00; Methods) for the _APOL4_ gene. Predicted and observed tracks are from Colon (Sigmoid) tissue. Observed RNA-seq coverage is obtained from GTEx by averaging samples with either the REF or ALT allele. The number of samples per genotype are annotated. #Hom REF: number of individuals homozygous for the REF sequence in GTEx. #Hom ALT: number of individuals for the ALT sequence in GTEx. _Inset:_ Comparative _in silico_ mutagenesis (ISM) on reference and alternative sequences over a 20 bp window centered on the variant (Methods). Lower values indicate that the allele shown is predicted to result in lower expression of _APOL4_ relative to other alleles. **(c)** eQTL effect size (‘Coefficient’) prediction performance. Bar plot comparing tissue-weighted mean Spearman _𝜌_ for AlphaGenome (distilled) against Borzoi (ensemble) and Enformer for predicting eQTL effect magnitudes for single nucleotide variants (SNVs; ‘Coefficient’) and insertions/deletions (‘Coefficient (indels)’) across 49 GTEx tissues. **(d)** Observed versus AlphaGenome-predicted eQTL effect sizes. Scatterplot comparing observed SuSiE ‘beta posterior’ values to AlphaGenome (distilled) predicted effect sizes for 17,675 fine-mapped GTEx eQTLs (SNVs). Each point is a unique variant/gene/tissue combination). Spearman’s _𝜌_ (signed) = 0.50; Spearman’s _𝜌_ (unsigned, absolute values) = 0.10. **(e)** eQTL direction of effect (‘Sign’) prediction performance. Bar plots comparing tissue-weighted mean Area Under the ROC Curve (auROC) for AlphaGenome (distilled) against Borzoi (ensemble) and Enformer for SNVs and indels. **(f)** eQTL Sign prediction performance stratified by variant-TSS distance for SNVs. Bar plots show tissue-weighted mean auROC per model across distance bins. **(g)** Sign prediction accuracy versus eQTL recovery. Plot relating target Sign accuracy (achieved by applying different AlphaGenome or Borzoi variant score thresholds) to the fraction of GTEx eQTLs recovered for AlphaGenome (distilled) versus Borzoi (ensemble). Dashed lines indicate eQTL recovery rates at score thresholds yielding 90% Sign accuracy for each model. **(h)** GWAS credible set direction of effect (Sign) prediction coverage. Fraction of GWAS loci (from Open Targets[36] ) with a predicted direction of effect for a plausible target gene, comparing AlphaGenome (distilled) predictions at different accuracy thresholds (80% or 90%) against an eQTL colocalization approach (COLOC H4>0.95[35] , stratified by variant/locus properties (Methods). Bar segments indicate loci resolved by: COLOC only (blue), AlphaGenome only (red), both methods (purple), or neither (grey). **(i)** eQTL causality prediction (‘Causality’, tissue-weighted mean auROC). The bar plot compares zero-shot performance of AlphaGenome (distilled) against baselines and supervised performance using a Random Forest on model variant scores (‘Causality (RF)’). **(j)** Enhancer-gene linking performance (ENCODE-rE2G CRISPRi dataset[17] ). Zero-shot evaluation: Performance (auPRC) comparison stratified by enhancer-TSS distance for AlphaGenome (distilled) vs Borzoi vs TSS distance baseline. Supervised evaluation: AlphaGenome input gradient score integrated into ENCODE-rE2G-extended vs ENCODE-rE2G models. **(k)** Performance of paQTL variant effect prediction for Borzoi and AlphaGenome, thresholded by distance from the polyadenylation site. AlphaGenome outperforms Borzoi at all the considered distances, although auPRC declines for both models as more distal paQTLs are included. Each swarmplot represents the values obtained from 100 permutations of randomly matching each positive SNP with one of its distance and expression-matched negatives (Methods) and computing the auPRC **,** with the overlaid dot representing the mean value. 

10 

of very distal enhancers (Extended Data Fig. 7d). Furthermore, AlphaGenome’s zero-shot performance was comparable (within 1% auPRC) to the ENCODE-rE2G-extended model which was explicitly trained on this task and cell line data (Fig. 4j). It also strongly outperformed the simpler DNase-based ENCODErE2G model and a distance-to-TSS baseline. Beyond their standalone predictive power, features derived from AlphaGenome enhanced supervised E-P linking models. Incorporating AlphaGenome predictions into the ENCODE-rE2G-extended model yielded a new SOTA performance across all distance-to-TSS categories (Fig. 4j, Extended Data Fig. 7b-c; Methods). 

Altogether, these results together demonstrate AlphaGenome’s improved capacity to capture longrange functional regulatory connections directly from sequence, which is vital for interpreting distal genetic variants. 

## _**Accurate prediction of alternative polyadenylation and paQTLs**_ 

We further evaluated AlphaGenome on variants affecting alternative polyadenylation (APA). APA is a process that generates transcript diversity by varying the 3’ untranslated region (3’ UTR) of mRNA molecules, often with concomitant impacts on RNA half-life and tissue specificity[37] . By predicting RNAseq coverage, AlphaGenome also intrinsically models the competition between proximal and distal polyadenylation signals (PASs) and thus can be used to detect alternative polyadenylation. We found that AlphaGenome achieves SOTA performance in predicting APA (Spearman _𝜌_ = 0.894 vs. Borzoi’s 0.790; Extended Data Fig. 6a; Methods)[3] . Given this, we next examined its ability to distinguish 3’ polyadenylation QTLs (paQTLs) from expression-matched negatives (Fig. 4k; Methods). AlphaGenome outperformed Borzoi on this task (all paQTLs within 10,000 bp of PAS: auPRC 0.629 vs. Borzoi’s 0.621; proximal paQTLs within 50bp of PAS: auPRC 0.762 vs Borzoi’s 0.727), although the predictive accuracy of both models decayed with distance to the polyadenylation site (Fig. 4k, Supplementary Table 5). _In silico_ mutagenesis revealed that AlphaGenome learned the relevance of the canonical polyadenylation motif and could detect variants which disrupt or create this motif (Extended Data Fig. 6ch), although it occasionally underpredicted the expression impact (Extended Data Fig. 6i-j). Overall, these results demonstrate AlphaGenome’s improved accuracy in predicting genetic variant effects on 3’ UTR processing – a distinct regulatory mechanism – using only RNA-seq predictions and without any explicit training on polyadenylation data or associated variants. 

## **AlphaGenome improves on predicting variant effects on chromatin accessibility and transcription factor binding** 

We next assessed AlphaGenome’s ability to predict the effects of variants on chromatin states, focusing on QTLs associated with chromatin accessibility (caQTLs), DNase sensitivity (dsQTLs), and transcription factor binding (bQTLs). Variant effects were scored by comparing model predictions for reference and alternative alleles in a local window around the variant (Methods; Fig. 5a). Benchmarking performance using fine-mapped QTLs from diverse ancestries (using benchmarks from ChromBPNet[10] ), AlphaGenome consistently achieved SOTA performance compared to both Borzoi and the specialized ChromBPNet model. This was observed across QTL types and ancestries for both predicting QTL causality (Average Precision, Fig. 5b, Supplementary Fig. 9) and correlating with experimentally determined effect sizes (‘Coefficient’, Pearson r, Fig. 5c, Supplementary Fig. 9). This strong performance generalized across additional datasets, including European ancestry caQTLs, Yoruba ancestry dsQTLs, and predictions within specific cell types like microglia and cardiac smooth muscle cells (SMC). To illustrate this performance and gain mechanistic insight, we examined specific examples including fine-mapped caQTLs (African ancestry) and SPI1 bQTLs[38] . In both cases, AlphaGenome outperformed alternative models in causality prediction (precision-recall curves, Supplementary Fig. 9e, h) and its predicted effect sizes correlated with observed values (Fig. 5d,g; Pearson r=0.74 for caQTLs, r=0.55 for SPI1 bQTLs). Furthermore, ISM applied to high-impact variants revealed that predicted changes in accessibility or TF binding scores generally corresponded to altered motifs for transcription factors known to modulate chromatin 

11 

accessibility, such as NF- _𝜅_ B (Fig. 5e,f). For SPI1-specific variants, ISM further highlighted altered SPI1 motifs within the local sequence context (Fig. 5h,i). 

Beyond population-level QTLs, understanding the impact of local sequence context on gene regulation is crucial. We therefore assessed AlphaGenome’s performance on the CAGI5 saturation mutagenesis MPRA challenge[40][,][41] (Supplementary Note: AlphaGenome shows competitive performance on the CAGI5 MPRA benchmark). MPRAs measure the regulatory activity of short DNA sequences (typically via reporter gene expression), a process that is closely linked to local chromatin accessibility and transcription factor binding. We therefore evaluated this benchmark using DNase, RNA-seq, and ChIP output types, comparing against Enformer, Borzoi, and ChromBPNet (Methods; Extended Data Fig. 8). Notably, AlphaGenome’s cell type-matched DNase predictions achieved performance comparable to both ChromBPNet and the Borzoi Ensemble (Fig. 5j, top; Pearson _r_ =0.57). Furthermore, aggregating features from DNase predictions across all modeled cell types using LASSO regression further improved performance over cell type-matched DNase features and over the analogous approach with Borzoi Ensemble (Fig. 5j, middle; Pearson _r_ =0.63). Finally, by integrating features across multiple modalities and all cell types with LASSO, AlphaGenome achieved SOTA performance on the CAGI5 benchmark (Fig. 5j, bottom **;** Pearson _r_ =0.65). Overall, these analyses highlight AlphaGenome’s strong performance in predicting variant effects on chromatin states in QTL benchmarks, as well as its ability to leverage accessibility predictions to model the regulatory activity of sequences as measured by MPRAs. 

## **AlphaGenome enables a multimodal analysis of variants** 

We next interrogated how AlphaGenome’s unified modeling approach can be used to virtually screen a locus. We evaluated three groups of gain-of-function mutations affecting the _TAL1_ gene in T-cell acute lymphoblastic leukemia (T-ALL): a cluster of 5’ neo-enhancer mutations upstream of the _TAL1_ TSS[42][,][43] , an intronic single nucleotide variant[44] , and a 3’ neo-enhancer[45] . All three variant groups were shown to converge on a common mechanism – upregulation of the _TAL1_ oncogene (Fig. 6a,b). 

To assess AlphaGenome, we analyzed predictions in CD34+ common myeloid progenitor (CD34+ CMP) data, the closest available match to T-ALL cell of origin. For the oncogenic mutation chr1:47239296: C>ACG[42] , AlphaGenome predicted increases in activating histone marks H3K27ac, H3K4me1 and H3K4me3 at the variant, consistent with experimentally observed neo-enhancer formation at that position[42][,][43] (Fig. 6b). It also predicted decreased levels of the repressive histone marks H3K9me3 and H3K27me3 near the _TAL1_ TSS, and elevated active transcription mark H3K36me3 across the _TAL1_ gene body, both of which are concordant with its predicted increase in _TAL1_ mRNA expression levels (Fig. 6b). 

We expanded our analysis to include all oncogenic variants across studies[42][–][45] , comparing each variant to a background set of length-matched and sequenced shuffled control variants (for the sole intronic SNV, we compared it to other possible SNVs at that site). Oncogenic mutations were predicted to increase _TAL1_ expression in CD34+ CMPs more than shuffled controls (Fig. 6c). Across modalities, oncogenic variants exhibited a distinct predicted mechanism compared to shuffled controls, as shown via unsupervised clustering (Fig. 6d). 

To understand the sequence determinants of AlphaGenome’s predictions in CD34+ CMP, we performed ISM on the reference and alternative sequence of the oncogenic chr1:47239296:C>ACG variant. No mutations within 40 bp of the variant had a predicted effect on _TAL1_ expression in the reference sequence (Fig. 6e). In contrast, the alternative sequence introduces a MYB motif at the variant position predicted to increase _TAL1_ expression, chromatin accessibility, and H3K27ac chromatin marks (Fig. 6e), as discovered previously[42] . The model additionally highlights a second ETS-like motif nearby, which only affects _TAL1_ expression in the alternative but not in the reference sequence. The role of this motif is currently unknown. 

We then quantitatively evaluated AlphaGenome’s utility for analysing trait-altering non-coding variants. While models of molecular effect do not directly predict phenotypic consequences (Supplementary Note: 

12 

**==> picture [462 x 304] intentionally omitted <==**

**----- Start of picture text -----**<br>
a  Accessibility variant scoring b  Causality tasks c  Coefficient tasks AlphaGenome (distilled)<br>Borzoi (ensemble)<br>Variant 1.0 ChromBPNet<br>SUM LOG2(x+1) 0.8<br>REF 0.4 0.5 0.75<br>0.6<br>Center mask ALT – REF – 0.7 0.4 0.50<br>0.2 0.25<br>ALT 1.3 1.2<br>0.0 0.00<br>caQTL caQTL dsQTL bQTL caQTL caQTL dsQTL caQTL caQTL bQTL<br>African European Yoruba SPI1 African European Yoruba SMC Microglia SPI1<br>d  caQTL African coefficient e  ALT-REF differences f In silico  mutagenesis j  CAGI5 saturation mutagenesis (MPRA)<br>2 r  = 0.74 2.5 chr3:120280774:G>T REF 20 NF-kB like:<br>1 −2.50.0 ALT 20 0.6<br>0 chr3:120280518-120281030 (512bp) 0.4<br>−1 0.2<br>−2−3−4 −2.52.50.0 chr3:62571116:A>C REFALT 2020 NF-kB1 like: 0.0<br>n = 2219<br>chr12:103880511-103881023 (512bp) 21 bp centered on variant<br>−1 0 1 2 0.6<br>Observed effect size DNase, GM12878 0.4<br>g  bQTL coefficient h  ALT-REF differences i In silico  mutagenesis 0.2<br>4 r  = 0.55 chr3:62571116:A>C 2.5 0.0<br>2 −250025000 REFALT–2.50.02.50.0 SPI1/B like: Cell type matched Cell typeagnostic<br>chr3:62570604-62571628 (1024bp) –2.5<br>0 AlphaGenome<br>0.6 (distilled)<br>−2−4 n = 138 −250025000 chr12:26131017:A>G REFALT 1010 SPI1: 0.40.2 Borzoi(ensemble)ChromBPNetEnformer<br>−4 −2 0 2 4 chr12:26130505-26131529 (1024bp) 21 bp centered on variant 0.0<br>Observed effect size SPI1 ChIP-TF, GM12878<br>0.56 0.46 0.41 0.63 0.61 0.54 0.50 0.47 r 0.74 0.65 0.67 0.59 0.51 0.52 0.83 0.79 0.77 0.70 0.63 0.66 0.64 0.62 0.61 0.55 0.53 0.52<br>0.36 0.36<br>0.31 0.28 Pearson<br>Average precision<br>r 0.57 0.55 0.55 0.51<br>Zero-shot DNase<br>Predicted effect size ALT-REF mean Pearson<br>r 0.58 0.57 0.63 0.58<br>DNase<br>mean Pearson<br>LASSO Regression r 0.65 0.62 0.55<br>ALT-REF<br>Predicted effect size<br>Composite<br>mean Pearson<br>**----- End of picture text -----**<br>


Figure 5 _|_ **AlphaGenome accurately predicts variant effects on chromatin accessibility and SPI1 transcription factor binding. (a)** Schematic of the center-mask variant scoring strategy. This approach, detailed in Methods, is used for accessibility (DNase-seq, ATAC-seq) and ChIP-seq predictions. **(b)** Performance comparison on QTL causality prediction. Average Precision (AP) for AlphaGenome, Borzoi, and ChromBPNet across QTL types (caQTL, dsQTL, bQTL) and ancestries. **(c)** Performance comparison on QTL effect size prediction. Pearson _r_ is shown for AlphaGenome, Borzoi, and ChromBPNet across QTL types (caQTL, dsQTL, bQTL) and ancestries. **(d)** AlphaGenome’s predicted versus observed effect sizes for causal caQTLs (African ancestry). Scatterplot displays predictions using the DNase track for the GM12878 cell line. Signed Pearson _r_ = 0.74; unsigned Pearson _r_ = 0.45. Signed Pearson _r_ correlation uses raw values; unsigned Pearson _r_ uses absolute values. Red and blue circles highlight variants detailed in **(e, f)** . **(e)** Example AlphaGenome predictions for selected caQTLs. Shown are ALT-REF differences in predicted DNase track (GM12878) around the variants highlighted in **(d)** . **(f)** ISM-derived sequence logos for REF and ALT alleles of example caQTLs from **(e).** The examples suggest variant disruption or modulation of TF binding motifs. Putative binding factors and JASPAR[39] matrix IDs (MA0105.1, MA0105.3) are indicated on the right. **(g)** AlphaGenome’s predicted versus observed effect sizes for causal SPI1 bQTLs. Scatterplot displays predictions using the SPI1 ChIP-seq track for the GM12878 cell line. Signed Pearson _r_ = 0.55; unsigned Pearson _r_ = 0.12. Red and blue circles highlight variants detailed in **(h, i)** . **(h)** Example AlphaGenome predictions for selected SPI1 bQTLs. Shown are ALT-REF differences in predicted SPI1 ChIP-TF track (GM12878) around the variants highlighted in **(g)** . **(i)** ISM-derived sequence logos for REF and ALT alleles of example SPI1 bQTLs from **(h)** . Examples indicate potential motif impacts such as creation or disruption of SPI1 or related motifs. Putative binding factors and JASPAR matrix IDs (MA0081.2, MA0080.5) are indicated on the right. **(j)** CAGI5 MPRA challenge performance (average across loci). **Top:** Average zero-shot Pearson _r_ performance, using cell type-matched raw DNase model outputs. **Middle:** Average Pearson _r_ from LASSO regression using cell type-matched or cell type-agnostic DNase outputs. **Bottom:** LASSO regression Pearson _r_ performance using features from multiple modalities and the full set of cell types (DNase + RNA + ChIP-Histone output types for AlphaGenome and Borzoi; DNase + CAGE output types for Enformer). 

13 

**==> picture [459 x 311] intentionally omitted <==**

**----- Start of picture text -----**<br>
a  Non-coding cancer mutations in T-ALL  d Clustered heatmap of predicted variant effects  –1 0 1 Scaled variant<br>TSS 7–183 bpbp effect score<br>216 bpbp TAL1 C->TC->T 21 bpbp TAL1  expression<br>chr1: 47212072 chr1: 47230639 chr1: 47239296 H3K27ac<br>DNase<br>(Smith  et al.  2023) (Liu  et al.  2020) (Mansour  et al.  2014, H3K4me1<br>chr1:47209255-47242023 (32.7 kb) T-ALL patient mutation Liu  et al.  2017) H3K4me3Contact Map<br>H3K36me3<br>b  Predicted ALT-REF differences in CD34+ CMPs H3K27me3<br>Ref:C H3K9me3<br>Track: TAL1 TSS Alt: ACG Cancer associated<br>RNA-seq 0.00.5 e  In silico  mutagenesis of REF and ALT sequences<br>DNase −2525 DNase 1<br>0<br>H3K27ac 02 H3K27ac 1<br>H3K36me3 0.5 0<br>H3K4me1 0.02.5 RNA-seq 0.250.00<br>0.0 −0.25 chr1:47239296:C>ACG<br>H3K4me3 2<br>0<br>H3K9me3 0.000.05 DNase 10<br>H3K27me3 −0.50.0 H3K27ac 1<br>chr1:47209255-47242023 (32.7 kb)  chr1:47239296 RNA-seq 0.250.000<br>−0.25<br>c  Predicted  TAL1  expression change (ALT-REF) in CD34+ CMPs chr1:47239276-47239316 (40 bp) MYB:<br>chr1: 47212072 chr1: 47230639 chr1: 47239296 f Multimodality in trait-altering non-coding variants<br>21 bp ins. 6 bp ins. SNV 1 bp ins. 2 bp ins. 3 bp ins. 7–18 bp ins. Control Causal<br>0.5 0.8 1.0 1.3<br>0.4 0.2 0.03 0.20 0.4 0.3 0.050.50.1 1.52.63.4 Not detected<br>–0.20.20.0 –0.20.0 0.020.010.00 0.150.100.05 0.30.20.1 0.20.1 0.40.0 0.0050.010.050.011.00.50.1 10.77.41.31.52.42.94.5 Local regulation(ChIP/DNase/ATAC)Expression only(RNA/CAGE)Multimodal<br>–0.01 0.00 0.0 0.0 0.005 5.1 (combination of above)<br>T-ALL patient mutation 100 75 50 25 0 0 25 50 75 100<br>Mutation length-matched shuffle Fraction (%) of variants exceeding selected percentile<br>REF<br>ALT<br>Mendelian<br>Selected percentile (max across tracks)<br>Complex<br>**----- End of picture text -----**<br>


Figure 6 _|_ **Interpreting variant effects across modalities with AlphaGenome. (a)** Overview of groups of mutations affecting _TAL1_ in T-ALL patients. **(b)** Detailed ALT-REF predictions for an oncogenic insertion (chr1:47239296:C>ACG) characterized in Mansour et al. 2014[42] . Shown are differences between AlphaGenome predictions between the ALT sequence and the REF sequence of the variant in CD34+ CMP tracks. The ALT sequence increases expression of the _TAL1_ gene 7.5kb away. **(c)** RNA-seq variant scores for TAL1 expression in CD34+ CMPs. Oncogenic mutations (orange) are compared against randomly sampled, length-matched indels (gray). **(d)** Multimodal heatmap of variant effects. Each column is a distinct variant from **(c)** . Each row is a variant effect score associated with a genome track in CD34+ CMPs, except for contact map variant effect scores, which were averaged across tissues (as there is no CD34+ CMP contact map in our data). Background mutations are included alongside oncogenic mutations. Variants were grouped by their insertion length and position (as displayed in Fig. 6c) and their scores were min-max scaled. **(e)** ISM results for DNase, H3K27ac and TAL1 RNA-seq expression prediction by AlphaGenome in CD34+ CMPs. Top: ISM on the reference sequence. Bottom: ISM on the oncogenic insertion sequence (chr1:47239296:C>ACG). Myb motif from the Mansour et al 2014 study[42] , originally from UniProbe[46] . **(f)** Fraction of trait-affecting variants[47] (338 for mendelian and 1140 for complex traits), as well as matched control variants[47] (3042 and 10260, respectively), which exceed varying quantile-score thresholds in at least one predicted track. Variants are categorized depending on the tracks where the threshold was passed: ‘Local Regulation’ (ChIP/DNase/ATAC), ‘Expression only’ (RNA/CAGE) and ‘Multimodal’ (combination of the above). Numbers in the center indicate the relative enrichment of detected variants among causal variant candidates. 

14 

Trait-altering variants, Supplementary Fig. 10), AlphaGenome’s predictions could nevertheless prove useful for interpreting the gene-regulatory implications of such variants. Setting a high threshold on AlphaGenome’s quantitative scores (e.g., predicted expression change) strongly enriched for causal variant candidates among matched controls (Fig. 6f), albeit at the cost of low recall, particularly for GWAS variants. Inspecting some of these predictions for Mendelian disease variants in detail (Extended Data Fig. 9a-h) illustrates how the multimodal outputs of the model can be used to simultaneously elucidate a variant’s effect on transcription factor binding, accessibility and gene expression, particularly also predicting the direction of variant-induced expression changes. This makes AlphaGenome a useful complement to conservation-based measures of deleteriousness which are agnostic to a variant’s mechanism of action. 

## **Model and data ablations** 

To understand the contributions of key design and training decisions to AlphaGenome’s performance, we conducted ablation studies evaluating the impact of target resolution, sequence length, ensembling, distillation, and multimodal learning (Fig. 7). First, we found that base-pair resolution is important for achieving the highest performance. Training with target tracks at 1 bp resolution consistently yielded the best results, particularly for tasks requiring fine-scale detail like splicing (PSI5 and PSI3) and accessibility (ATAC), where performance generally declined as target resolution became coarser (Fig. 7a). In contrast, performance on tracks with coarser assay-specific resolution such as contact map correlation or histone ChIP-seq correlation was relatively insensitive to the target resolution used during training. Similarly, variant effect prediction metrics which involve aggregating effects over larger regions (like gene bodies or exons) were also robust to resolution changes. 

We next evaluated AlphaGenome’s performance across various combinations of training sequence lengths and inference context lengths, finding that training with 1 Mb input sequences and subsequently performing inference using the full 1 Mb context yielded the best overall results (Fig. 7b). First, models trained on longer DNA sequences (up to the full 1 Mb) significantly outperformed those trained on shorter sequences (32kb or less), even when the latter were evaluated using 1 Mb contexts (Methods; Fig. 7b, purple crosses), underscoring the benefits of providing more sequence context during training. Second, inference also benefited from longer context: the 1 Mb-trained AlphaGenome model performed optimally when evaluated on the full 1 Mb sequence, with its performance progressively declining as shorter segments were used for inference input (Fig. 7b, blue dots). Finally, the 1 Mb-trained model, even when assessed on shorter inference contexts, often achieved comparable performance to models that were specifically trained and evaluated at those same matched shorter lengths (Fig. 7b, green triangles). This implies that the same model trained on the full 1 Mb sequence can also be used with a more limited context at inference time, providing an option for further increasing prediction speed if needed. 

We compared distillation (Fig. 1c) against standard ensembling as a strategy for achieving high performance efficiently (Fig. 7c). Distillation using many teacher models (e.g., 64; orange crosses) produced single models whose performance was competitive with, or sometimes surpassed, mean ensembles of several independently pre-trained models (e.g., 4-model ensemble; blue dots). Interestingly, distillation of even just a single teacher model was beneficial for some variant effect prediction tasks such as caQTLs, splicing outliers or eQTL sign prediction. Overall, distillation offers a way to achieve strong performance with significantly reduced inference cost compared to evaluating large ensembles, facilitated by scalable training strategies like assigning one unique teacher per training device (Methods). 

Finally, we assessed the importance of multimodal learning (Fig. 7d, Supplementary Fig. 11). The fully multimodal model generally outperformed models trained on single modality groups, confirming the overall benefit of integrating diverse data types for learning shared representations (Fig. 7). This benefit was task-dependent; for example, predicting accessibility variants was effective using only Accessibility data, whereas predicting eQTLs benefited from the full multimodal input ( a more complete set of experiments shown in Supplementary Fig. 11). Complementary experiments showed that excluding single modality 

15 

**==> picture [465 x 440] intentionally omitted <==**

**----- Start of picture text -----**<br>
a  Targets resolutions b  Sequence length c  Ensembling and distillation  d  Modality ablations<br>Single model 1 Mb train, eval length varies Distilled models Multimodal baseline<br>Mean across seeds Train length varies, 1 Mb eval Pretrained ensembles Single modality training<br>2 stdev interval Train and eval length vary Eval matches modality<br>RNA-Seq 0.80 0.75 0.82 0.75<br>Pearson 0.75 0.50 0.81 0.50<br>0.25 0.25<br>RNA-Seq gene 0.620 0.50 0.64 0.6<br>Pearson LFC 0.615 0.25 0.62 0.4<br>Junction Counts 0.62 0.5 0.66 0.50<br>Ratio Pearson 0.64<br>0.60 0.0 0.25<br>0.7<br>PearsonATAC 0.6 0.6 0.7050 700 0.50<br>0.4<br>0.695 0.25<br>0.75<br>ChIP Histone 0.773 0.78 0.7<br>Pearson 0.772 0.50 0.6<br>0.77 0.5<br>0.750 0.70 0.75<br>Contact Maps 0.5 0.50<br>Pearson 0.745 0.69 0.25<br>0.0<br>0.74 0.775<br>eQTL SignauROC 0.700.65 0.750 0.700.65<br>0.72 0.725<br>0.655 0.65 0.67 0.65<br>eQTL CausalityauROC 0.650 0.60 0.660.65<br>0.645 0.60<br>0.8 0.80 0.8<br>sQTL Causality 0.775<br>auPRC 0.7<br>0.750 0.78 0.6<br>0.2 0.225<br>Splicing outlierauPRC 0.150.10 0.1 0.200 0.150.10<br>0.05 0.05<br>caQTL + dsQTL 0.46 0.45 0.4<br>CausalityauPRC 0.45 0.40 0.475 0.2<br>0.450<br>paQTL 0.700 0.70 0.70 0.65<br>auPRC 0.675 0.65 0.600.55<br>0.65<br>1 bp 2 bp 8 bp 32 bp 128 bp 8 kb 32 kb 131 kb 512 kb 1 Mb 1 2 4 8 16 64<br>Targets resolutions Sequence length Number of<br>aggregated models ExpressionSplicingChIP Histone<br>Accessibility andcontact maps<br>Track prediction<br>Variant effect prediction<br>**----- End of picture text -----**<br>


Figure 7 _|_ **Impact of resolution, sequence length, ensembling, distillation, and multimodal training on AlphaGenome performance.** Ablation studies evaluating key model design choices across various performance metrics (y-axis). For all panels, lines represent the mean over replicate training runs with different random seeds ( _𝑛_ = 4 unless otherwise stated), and shaded contours denote the uncertainty interval (two standard deviations). **(a)** Impact of target resolution. Performance comparison across models trained to predict targets (e.g., DNA accessibility, gene expression, splicing) at varying resolutions (x-axis, 1 bp to 128 bp). stdev: Standard deviation. **(b)** Impact of sequence length during training and inference **.** Blue dots represent a single set of models trained with 1 Mb input, evaluated using varying input sequence lengths (x-axis). Purple crosses represent models trained at the sequence length indicated on the x-axis but evaluated at a fixed 1 Mb input length. Green triangles represent models trained and evaluated using the same matched sequence length (x-axis). **(c** ) Impact of the number of sub-models in ensembling and distillation. Performance comparison for mean ensembles of pre-trained models (blue dots/contours, x-axis indicates ensemble size) versus single models produced by distillation using 1, 4, or 64 teacher models (orange crosses/contours, x-axis indicates number of teachers). ( **d)** Impact of multimodal learning. Performance comparison evaluating models trained only on specific modality groups (blue dots, _𝑛_ = 8 seeds per group, highlighted in green if the modality matches the evaluation metric) against the full multimodal model (black dashed line, _𝑛_ = 4 seeds average). During training for these models, we ensured that only the target modality group’s prediction heads contributed updates to the shared representations, allowing assessment of that modality group’s contribution to overall model performance. Groups shown (x-axis) include models trained using gradients only from Accessibility (ATAC, DNase, Contact Maps), Expression (RNA-Seq, CAGE, PRO-cap), Splicing (sites, usage, junctions), or Histone ChIP-seq. 

16 

groups during training typically resulted in only modest performance decreases, suggesting model robustness likely aided by informative redundancy between modalities (Supplementary Fig. 11, left columns). Together, these results demonstrate the value of the unified multimodal approach for achieving broad, high performance, particularly for tasks integrating diverse regulatory signals. 

## **Discussion** 

AlphaGenome advances efforts to decipher the genome’s regulatory code, offering a unified deep learning model that simultaneously predicts diverse functional genomic signals from megabase-scale DNA sequences. It matches or surpasses specialized SOTA models in their respective domains, which highlights the model’s robust grasp of fundamental regulatory principles encoded in DNA and its utility for mechanistic interpretation of non-coding variation. A core strength is AlphaGenome’s efficient multimodal variant effect prediction, which simultaneously scores variant impacts across all predicted modalities in a single inference pass. This integrated capability is crucial for understanding variants with complex mechanisms, as illustrated by the recapitulation of oncogenic _TAL1_ variant effects, and could power largescale analyses that dissect regulatory sequence elements genome-wide. Furthermore, AlphaGenome’s novel capability to directly model splice junctions enables a more holistic view of splice-disrupting variants. 

Going forward, AlphaGenome holds promise across diverse biological disciplines. For molecular biology, AlphaGenome can serve as an engine for _in silico_ experimentation, enabling rapid hypothesis generation and prioritization of resource-intensive wet-lab experiments. For rare disease diagnostics, AlphaGenome’s improved variant effect predictions could provide additional functional evidence to current annotation pipelines, offering new diagnostic avenues for non-coding variants of uncertain significance. AlphaGenome’s improved splicing, expression, and accessibility predictions could be used “in-the-loop” to accelerate sequence design applications such as therapeutic antisense oligonucleotides[48] and tissuespecific enhancers[49][,][50] . Finally, AlphaGenome can complement the capabilities of generative models trained on DNA sequences by predicting functional properties of newly generated sequences[51] . To widely enable these broad applications, we provide accessible tooling to access AlphaGenome through a hosted model and API. 

Despite its advances, AlphaGenome shares challenges common to current sequence-based models and has specific scope limitations. Accurately capturing the influence of distal regulatory elements (>100 kb) remains an ongoing objective. Moreover, although the model predicts tissue and cell typespecific genome tracks with some success, accurately recapitulating tissue-specific patterns across cellular contexts and predicting condition-specific variant effects remains challenging. Our species coverage remains limited to human and mouse, and the evaluations in this work are primarily humanfocused. We have not yet benchmarked the model on personal genome prediction, which is a known weakness of models in this space[52][,][53] . Finally, application to complex trait analysis is limited given that AlphaGenome predicts molecular consequences of variants, while these phenotypes involve broader biological processes (including gene function, development, and environmental factors) beyond the model’s direct sequence-to-function scope. 

Addressing these limitations motivates several future research directions. Key avenues include refining variant prediction accuracy and utility (e.g., through task-specific calibration, fine-tuning on perturbational datasets, or integration of single-cell data[15][,][54] ), incorporating a broader range of data modalities (such as DNA methylation and DNA/RNA structural features), and pursuing foundational model improvements (e.g., leveraging DNA language models[55][–][57] , expanding multi-species capabilities, and developing robust methods for assay bias correction[10][,][58] ). Moreover, integrating AlphaGenome predictions with other measures of variant effect, such as conservation-based scores, as well as existing data on gene functions and pathways could prove useful in advancing common and rare-variant analysis. 

In summary, AlphaGenome provides a powerful and unified model for analyzing the regulatory genome. It significantly advances our ability to predict molecular functions and variant effects from DNA, 

17 

offering valuable tools for biological discovery and applications in biotechnology. Ultimately, AlphaGenome serves as a foundational step towards the broader scientific goal of deciphering the complex cellular processes encoded in DNA sequence. 

## **Methods** 

## **Data acquisition and processing** 

## _**Reference Genomes and Genomic Annotations**_ 

AlphaGenome was trained using functional genomics data derived from human and mouse samples. Input sequences were extracted from the hg38 (human) and mm10 (mouse) reference genomes. For sequence intervals that extended beyond chromosomal boundaries, padding with ‘N’ characters was used to ensure consistent input length. Gene and transcript annotations used for model evaluations were based on the GTF V46 annotations ( `https://www.gencodegenes.org/human/release_46.html` ), unless otherwise specified. 

## _**Genomic coordinate system**_ 

For all genome intervals reported in the manuscript, we use a 0-based coordinate system (in which the starting element receives an index of 0, the second receives an index of 1, etc.). Each 0-based interval is non-inclusive or “half-open”, meaning that each reported interval includes the basepairs at the _start_ position (again, reported in a 0-based manner) up to the base pair at the _end_ -1 position, and excludes the base pair at the end position. The width of a 0-based interval is therefore simply _end - start._ 

For variants, we follow the 1-based coordinate system that is conventional in the human genetics literature. 

## _**Metadata Standardization and Data Grouping**_ 

To ensure consistent data interpretation and enable robust aggregation across experiments, metadata were standardized using established ontologies. These included UBERON[59] for tissue-level contexts, the Experimental Factor Ontology (EFO[60] ) and Cell Line Ontology (CLO[61] ) for cell lines, and Cell Ontology (CL[62] ) for bulk primary cell type contexts. 

Datasets were subsequently grouped to delineate distinct biological contexts for downstream analysis and signal averaging. The primary parameters for this grouping included: 

- The assigned ontology term for the biosample, referenced using Compact Uniform Resource Identifiers (CURIEs). CURIEs are standardized, abbreviated codes (e.g., ‘UBERON:0001114’ for liver) that uniquely identify specific ontology terms. 

- The specific assay type (e.g., ‘polyA plus RNA-seq’ versus ‘total RNA-seq’). 

- The data source (e.g., ENCODE versus GTEx via RECOUNT3). 

- Strand information, where applicable. 

- For ChIP-seq experiments, the specific transcription factor (TF) or histone modification target (e.g., ‘CTCF’ or ‘H3K27ac’) was also a key grouping factor. 

Within these groups, genomic signals were averaged across experiments to create representative tracks as detailed in the processing sections for individual assay types below. The selection of which experiments contributed to these averaged tracks was itself guided by hierarchical priority filters (as detailed in relevant sections, such as ENCODE Audit Tags Processing). 

18 

## _**Training Data**_ 

To generate training targets for AlphaGenome, RNA-seq and epigenomic datasets were sourced from the ENCODE[63] , FANTOM5[64] , and GTEx[23] consortia. Specifically, this included RNA-seq, PRO-cap, DNase-seq, ATAC-seq, transcription factor (TF) and histone ChIP-seq data from ENCODE; RNA-seq data from GTEx; CAGE data from Fantom5 portals; and genomic contact maps from the 4D Nucleome portal[65] . 

**ENCODE Audit Tags Processing** A consistent quality control (QC) step based on ENCODE’s extensive audit system was applied to all ENCODE-derived datasets used in this study. For each experiment, metadata including detailed audit logs were downloaded via the ENCODE REST API (download link: `https://www.encodeproject.org/search/?type=Experiment&format=json` ). Each ENCODE experiment can be associated with multiple audit flags, which are categorized by type and severity level (e.g., ERROR, NOT_COMPLIANT, WARNING; comprehensive details available at `https://www.encodeproject.org/data-standards/audits/` ). 

To facilitate an initial quality assessment, we processed these audit results to generate a single binary audit_filter_pass status for each experiment. An experiment was assigned audit_filter_pass = True (i.e., passed this initial QC) unless it contained any ‘ERROR’ level audits. Furthermore, experiments were also failed (assigned audit_filter_pass = False) if they possessed specific ‘NOT_COMPLIANT’ flags deemed critical for data quality. These exclusionary ‘NOT_COMPLIANT’ flags relating to issues with ligation motifs, long-range interactions, insufficient coverage or read counts, poor peak reproducibility or replicate concordance, low TSS enrichment, high PET redundancy, low library complexity, significant bottlenecking, or age consistency concerns (see Supplementary Table 6 for the comprehensive list and definitions of all exclusionary audit flags). This audit_filter_pass status served as a primary QC filter for all processed ENCODE datasets. The original, more granular audit categories for experiments passing this initial filter were also retained for consideration in subsequent prioritization steps. 

**RNA-seq Data** To capture gene expression information, we integrated RNA-seq data from both ENCODE[63] and GTEx[23] . 

**ENCODE RNA-seq Data** Processing of ENCODE RNA-seq data commenced with the metadata file report (downloaded between January 9-17, 2025) and associated experiment, analysis, and biosample reports from the ENCODE portal. We filtered for ‘total RNA-seq’ and ‘polyA plus RNA-seq’ assays available as bigWig files for the GRCh38 (hg38) or mm10 assemblies. The selected output types were ‘minus strand signal of unique reads’, ‘plus strand signal of unique reads’, and ‘signal of unique reads’. Only ‘released’ files processed in 2020 or later were considered, and files known to have missing chromosome information were excluded. 

To focus on baseline biological conditions, biosamples were selected if annotated as non-genetically modified, untreated, and not arrested in a specific cell cycle phase, according to the ‘Simple biosample summary’ field. Quality control measures included: 

1. Applying an audit_filter_pass filter as described in the ENCODE Audit Tags Processing section above. 

2. Ensuring a minimum mapped read length of 50 nucleotides (nt). 

3. Selecting the single most representative bigWig file per experiment and output type, based on ENCODE’s replicate information and processing date. 

Finally, to ensure consistency when multiple experiments represented the same biological context, we applied a hierarchical priority filtering step. This favored experiments that, in order: 

19 

1. Used non-genetically modified samples (this preference primarily impacts TF ChIP-seq selection). 

2. Had less severe audit flags (PASS > WARNING > NOT_COMPLIANT). 

3. Used paired-end sequencing. 

4. Derived from primary cells (vs. _in vitro_ differentiated cells) or tissues (vs. organoids). 

5. Originated from more commonly profiled life stages (e.g., adult > embryonic > child). 

6. Were not from subcellular fractions. 

By default, ENCODE RNA-seq BigWigs represent read coverage per position and come normalized as Reads per Million (RPM). As each read is counted for each alignment position, this means that each bigWig (or bigWig pair for stranded assays) sums to 1 million reads times the read length. To ensure robust aggregation of tracks within a metadata group as defined above, we renormalized bigWigs to a common factor of 1 million reads times a common read length (100 in this work). This re-normalized signal representation was then used for all subsequent analyses. 

**GTEx RNA-seq Data** We utilized processed bigWig files derived from the RECOUNT3 project[66] , which are unnormalized. From this, we selected only high-quality samples that corresponded to the set used for eQTL analysis within the GTEx consortium. In contrast to Borzoi, in which specific representative GTEx individuals were selected[3] , our analysis incorporated data from all individuals for each tissue. Each individual bigWig file was normalized as RPM similarly to ENCODE. 

**RNA-seq Processing and Aggregation** Normalized RNA-seq tracks from ENCODE and GTEx were grouped by their ontology CURIE and assay type, distinguishing between ENCODE total RNA-seq, ENCODE polyA plus RNA-seq, and GTEx RNA-seq. Within each group, the normalized signals were averaged across all included experiments or individuals. This procedure yielded a final set of consolidated RNA-seq tracks, each representing the average normalized expression profile for a distinct biological context. 

**CAGE Data** Cap Analysis Gene Expression (CAGE) data from the FANTOM5 consortium was used to profile transcription start site (TSS) activity[64][,][67] . We obtained CAGE Tag Starting Site (CTSS) information as BED files, filtering to include only samples derived from untreated biological conditions. The stranded counts from these CTSS BED files were converted into corresponding stranded signal bigWig files. Following the pre-aggregation normalization strategy applied to RNA-seq data, each individual CAGE signal bigWig track was normalized to represent a total of 100 million reads. These normalized tracks were then grouped based on their mapped ontology CURIE and assay type (‘LQhCAGE’ or ‘hCAGE’). Finally, within each group, the signals from the normalized tracks were averaged to produce a consolidated set of CAGE tracks representing average TSS activity across replicates or related samples for specific biological contexts. 

**PRO-cap Data** For Precision Run-On sequencing with cap analysis (PRO-cap), we utilized a set of 12 stranded, processed bigWig files previously curated for the ProCapNet training dataset[8] , obtained directly from the ENCODE portal ( `https://www.encodeproject.org` ). Consistent with the normalization strategy used for RNA-seq and CAGE data, each of these 12 individual bigWig tracks was normalized so that its signal summed to 100 million. Further aggregation was not needed as the tracks were already unique by biosample and strand. 

**DNase and ATAC Data** DNase-seq and ATAC-seq datasets were obtained from the ENCODE portal. Strict Fraction of Reads in Peaks (FRiP) score thresholds were applied (>10% for both assays, determined 

20 

via manual inspection to balance coverage versus quality), along with different minimum read length requirements ( _≥_ 36 nt for DNase-seq, _≥_ 45 nt for ATAC-seq, following ENCODE guidelines). 

Instead of using ENCODE pre-processed p-value or fold-change signal bigWigs, which can obscure base-resolution information, we ingested the raw alignment (BAM) files for individual replicates. These BAM files were converted to base-resolution count bigWig files using the reads_to_bigwig.py script (from the ChromBPNet repository[10] , `https://github.com/kundajelab/chrombpnet/blob/master/ chrombpnet/helpers/preprocessing/reads_to_bigwig.py` ), with default parameters. These files record counts of Tn5 transposase insertions (for ATAC-seq) or DNase-I cleavage sites (for DNaseseq) at each base. This approach preserves the base-resolution nature of the data and facilitates decoupling enzyme cut bias from true signal by applying appropriate read shifts. Specifically, shifts of +4/-4 for ATAC-seq and 0/+1 for DNase-seq were applied to correct for the misalignment of strand-specific Tn5 and DNase-I position weight matrices (PWMs), respectively. 

The assays were grouped by biosample ontology CURIE. The resulting base-resolution count BigWigs within each ontology group were then averaged. Following this averaging step, these consolidated tracks underwent post-aggregation normalization, rescaling the signal such that the total counts summed to 100 million insertions per track. 

**Transcription Factor and Histone ChIP-seq Data** Processing of ENCODE transcription factor (TF) and histone ChIP-seq data began with the same comprehensive metadata acquisition from the ENCODE portal (https://www.encodeproject.org/, downloaded January 9-17, 2025) and initial bigWig file filtering criteria (GRCh38/mm10 assemblies, ‘released’ status, processed 2020 or later, exclusion of files with missing chromosome data) as detailed for ENCODE RNA-seq data. Specific to ChIP-seq, only files representing ‘fold change over control’ signal were selected. 

Key biosample filters, focusing on baseline cellular states (untreated, non-arrested), were applied as described previously, with specific criteria for genetic modifications: Histone ChIP-seq samples were required to be non-genetically modified, while for TF ChIP-seq, genetically modified samples were initially included if necessary (to enable profiling of TFs not typically expressed in the most studied cancer cell lines used by ENCODE), but non-modified samples were strongly preferred during priority filtering. 

For quality control: 

1. Experiments were filtered based on the audit_filter_pass status, determined as described in the ENCODE Audit Tags Processing section. 

2. A frip_filter_pass flag was assigned based on the Fraction of Reads in Peaks (FRiP) score (>1% for TF ChIP-seq, >6% for Histone ChIP-seq). Experiments were retained if they passed either the initial audit or the FRiP filter (audit_filter_pass = True or frip_filter_pass = True), allowing inclusion of high-signal experiments potentially affected by single-replicate audit issues. 

A minimum mapped read length of 50 nt was required, consistent with RNA-seq data. Where multiple signal files existed per experiment accession, the most recent file representing the most complete set of biological replicates (guided by the ‘Biological replicates’ metadata field) was chosen. 

Finally, to ensure consistency for experiments representing the same biological context (cell type and target), we applied the hierarchical priority filtering step as outlined in the _ENCODE RNA-seq Data_ section. The preference for non-genetically modified samples within this scheme primarily impacts TF ChIP-seq selection. 

Following these steps, selected ChIP-seq experiments were grouped by their ontology CURIE, strand, and specific ChIP-seq target (TF or histone modification, Supplementary Table 2). Within each group, the ‘fold change over control’ signal was averaged. These resulting ChIP-seq tracks were used without further normalization, as fold-change values inherently account for control signals. 

21 

**Summary of data processing parameters** Supplementary Table 7 provides a consolidated summary of the data processing parameters applied to generate each type of 1D genomic track used in this study. It outlines critical aspects for each assay, including data sources, quality control filters, normalization approaches, and final aggregation methods. 

**Preparation of RNA-seq Data for Splicing Analyses** Training data for AlphaGenome’s splicing-related predictions (splice junctions, splice site usage (SSU), and splice site classification) were derived from the same ENCODE and GTEx RNA-seq datasets used for gene expression analyses, and samples were grouped by ontology CURIEs consistently with the RNA-seq processing pipeline. 

To quantify splice junction count, reads from each RNA-seq sample were realigned using STAR (version 2.7.11b)[68] from the BAM files downloaded from GTEx and ENCODE. For human samples, alignment was performed against the GRCh38.p13 reference genome, with GENCODE v32 gene annotations guiding splice junction discovery. For mouse samples, the GRCm38.p6 reference genome and GENCODE vM23 annotations were used. 

Key STAR alignment parameters were configured to optimize for junction detection, including setting a minimum splice junction overhang of 8 base pairs ( `--alignSJoverhangMin 8` ), allowing a maximum of 20 alignments for multi-mapping reads ( `--outFilterMultimapNmax 20` ), defining standard intron size limits (e.g., `--alignIntronMin 20` , `--alignIntronMax 1000000` ), and outputting strand information derived splice dinucleotide motifs ( `--outSAMstrandField intronMotif` ). 

The precise STAR command used was: 

```
STAR--runModealignReads\
--genomeDir"gcs/${GENOME}"\
--readFilesType${read_file_type}\
--readFilesCommand${read_file_command}\
--readFilesIn${input_path}\
--outSAMtypeBAMUnsorted\
--outFilterMultimapNmax20\
--alignSJoverhangMin8\
--alignSJDBoverhangMin1\
--outFilterMismatchNmax999\
--outFilterMismatchNoverReadLmax0.04\
--alignIntronMin20\
--alignIntronMax1000000\
--alignMatesGapMax1000000\
--outSAMstrandFieldintronMotif--outSAMunmappedWithin\
--outFileNamePrefix"${output_prefix}"\
--outTmpDirdata/tmp
```

The primary output files containing splice junction information ( `sj.out.tab` ) from STAR served as the raw data for all subsequent splicing data curation, specifically to define training targets for the three types of splicing-related predictions. Samtools (version 1.21)[69] was used for standard intermediate processing of BAM files generated during alignment. 

**1. Splice Junction Quantification, Filtering, and Normalization** Individual splice junction output files for each sample were first combined into a single comprehensive table, indexed by chromosome, junction start coordinate, junction end coordinate, and strand, separately for human and mouse species. 

22 

A stringent quality filtering pipeline was then applied to these compiled junction lists using the `splicemap` package (available at `https://github.com/gagneurlab/splicemap` ) to ensure high data fidelity: 

- _Human GTEx Samples_ **:** A junction was retained if its 90th percentile read count across all GTEx samples was greater than 1, AND the median of total read counts supporting any alternative splicing event sharing either its donor or acceptor site was at least 1. 

- _Human ENCODE Samples_ **:** Junctions from human ENCODE RNA-seq samples were filtered against the set of high-confidence junctions derived from GTEx; any ENCODE human RNA-seq splice junction not present in the filtered GTEx junction set was discarded. 

- _Mouse ENCODE Samples_ **:** For mouse ENCODE RNA-seq samples, a junction was retained if its median read count across all mouse RNA-seq samples within the same ontology CURIE group was greater than 3. 

After these filtering steps, the retained junction counts for each sample were normalized to 1 million total filtered junction reads per sample. 

For use in model training (loss calculation) and evaluation, these normalized junction counts underwent further tissue-specific preprocessing. Within each tissue: 

1. Raw counts were first clipped at the 99.99th percentile for that tissue to mitigate the influence of extreme outliers. 

2. Subsequently, these clipped counts were scaled by dividing by the mean count value, where this mean was calculated only across actively expressed junctions (defined as those with a clipped count > 0) within that specific tissue. 

During training on splice junctions, the donor-acceptor pairing of a maximum of 512 splice sites on each strand are considered per input interval. If the sampled interval has more than 512 splice sites, we narrow the interval size to consider splice junctions until a maximum of 512 splice sites are in the interval on either strands. (Note: This only affects the interval used for inference; the input sequence length of the model, for example 1 Mb, remains unchanged). For each strand and each CURIE condition, splice junction counts are represented as a square matrix of shape [512, 512] corresponding to donor/acceptor pairs. Each element of the matrix represents the observed normalized read counts for the donor/acceptor pair. If less than 512 splice sites are observed, the matrix is padded to 512 with 0. 

**2. Splice Site Usage** Splice Site Usage (SSU) was calculated for each potential splice site using the formula: 

# reads using the splice site SSU = # reads using the splice site + # reads supporting skipping of the splice site 

We adapted the basic splice site strength definition from Dent et al[70] . SSU quantification was performed using a custom script. For this calculation, we considered all reads spanning the splice sites regardless of the strand. SSU counting was done with a custom script. Reads flagged as PCR/optical duplicates, those with a mapping quality (MQ) below 30, or reads containing base calls with a base quality (BQ) below 20 were excluded from the counts. The counting of each RNA-seq sample was performed independently, and the SSU for each RNA-seq sample was calculated independently. Only splice sites that were detected in the corresponding STAR splice junction output ( `sj.out.tab` files) and passed the above splice junction filtering step were considered in this quantification process. 

The splice site usage has two tracks per CURIE condition, corresponding to the two strands. Unlike splice sites, SSU does not distinguish between donor usage and acceptor usage. 

23 

**3. Splice Site Definition for Classification** The set of splice sites used for training the splice site classification task was defined as the union of all unique donor and acceptor sites present in the filtered splice junction data (from step 2 above) for each ontology CURIE. Notably, unlike splice junction counts or SSU values which can be tissue/sample-specific, the defined splice site training examples were not treated as tissue-specific. 

The splice site classification task was formulated as a 5-class classification problem, where each relevant position could be classified as: 

- Donor site on the positive strand (Donor+) 

- Acceptor site on the positive strand (Acceptor+) 

- Donor site on the negative strand (Donor-) 

- Acceptor site on the negative strand (Acceptor-) 

- Not a splice site on either strand 

**Contact maps** Chromatin contact maps, which represent average inter-nucleotide contact probabilities typically derived from assays like Hi-C or Micro-C, are crucial for understanding gene regulation via 3D genome organization. We sourced contact map datasets from the 4D Nucleome portal ( `https: //data.4dnucleome.org/` , accessed 2021/03/04), aiming for quality comparable to or exceeding that of the 5 datasets used by Akita[71] and the 2 datasets used by Orca. To achieve this, we selected datasets provided as multi-resolution cooler files (.mcool) that were at least 7.74 GB (the size of the smallest Akita contact map). We retained only those files that were at 1000 bp resolution. This resulted in a curated collection of twenty-eight human and eight mouse datasets (see Supplementary Table 2 for file accessions), which importantly includes the 5 Akita and 2 Orca datasets. We did not directly compare our model’s performance to Akita’s, as their dataset preprocessing includes an additional Gaussian blurring step not present in Orca’s methods or ours, which prevents direct output comparisons. 

We preprocessed these contact maps following the protocol established for the Orca 1 Mb model[19] . Briefly, 1000 bp resolution contact maps underwent two standard preprocessing steps: matrix balancing to scale the values and adaptive coarse-graining to apply smoothing. Subsequently, a distance-based normalization was applied: 

- First, an average coarse-grained contact value was computed for each pairwise genomic distance ( _𝑚𝑒𝑎𝑛_ [ _𝑎𝑏𝑠_ ( _𝑖 − 𝑗_ )]) across each dataset (excluding all zero-valued bins). 

- Distance-based normalization was then applied: the normalized contact map values y(i, j) were computed as the log-fold change over the distance-dependent means: _𝑦_ [ _𝑖, 𝑗_ ] = log(( _𝑥_ [ _𝑖, 𝑗_ ] + _𝑒𝑝𝑠_ ) _/_ ( _𝑚𝑒𝑎𝑛_ [ _𝑎𝑏𝑠_ ( _𝑖 − 𝑗_ )] + _𝑒𝑝𝑠_ )). Here _𝑥_ [ _𝑖, 𝑗_ ] is the coarse-grained count and the numerical relaxation constant, _𝑒𝑝𝑠_ , was set to the minimum value of the mean profile. 

During model training, these preprocessed 1000 bp resolution contact matrices were interpolated to the 2048 bp resolution of AlphaGenome’s pairwise representation blocks and aligned with the sampled input intervals. This interpolation used an area-weighted averaging scheme, where the value for each target 2048 bp bin was the average of overlapping source 1000 bp bins, weighted by their fractional area of overlap. 

**Dataset splitting and cross-validation** For a robust comparison with Borzoi and other baselines, we utilized the identical cross-validation fold definitions ( _fold-0_ , _fold-1_ , _fold-2_ , and _fold-3_ ) previously established by Borzoi for both human and mouse genomes (sequences_*.bed.gz files in `https://github.com/ calico/borzoi/tree/5c9358222b5026abb733ed5fb84f3f6c77239b37/data` ). Each genome is split into eight distinct sections; each fold uses six sections for training, one for validation, and one 

24 

for testing. In addition to these cross-validation setups, we also trained comprehensive _all-folds_ models using all eight genomic sections for the training set; these models were exclusively evaluated on variant interpretation benchmarks. 

Within the genomic regions assigned to each set by these folds, we specifically used the pre-defined target intervals (approximately 196kb) defined in the Borzoi study. Since AlphaGenome operates on 1 Mb input and output sequences, each 1 Mb input window was centered around the midpoint of the corresponding 196kb Borzoi target interval. Crucially, to prevent data leakage between sets arising from AlphaGenome’s larger input window, a strict exclusion criterion was applied: any validation or test interval was removed from its respective set if its corresponding 1 Mb AlphaGenome input window overlapped with any 1 Mb input window derived from a training interval within that same fold. 

**Final data representations** Processed genomic tracks, serving as model prediction targets, were converted to brain floating point ( `bfloat16` ) format for numerical efficiency and stored in z-standard compressed sharded matrices. Most data tracks were maintained at base-pair resolution, except for ChIPseq (TF and Histone) tracks, which represent fold-change values, and were stored as base-resolution cumulative sums. This strategy allows for efficient querying of their average signal at 128 bp resolution. 

The model directly uses the track values resulting from the upstream processing steps, which typically represent normalized read or insertion counts (often scaled to a total of 100 million signals per track for sequencing assays) or fold-change enrichments (for ChIP-seq). No additional scaling transformations (e.g., log-scaling or z-score normalization across tracks) are applied before model input. Predicted splice junction counts are an exception; while their values are additionally scaled (as described in the training methods), this does not affect their primary use in calculating ratios for relative splice site assessment. 

## **Model** 

AlphaGenome is a deep learning based model that processes a 1 Mb DNA sequence along with a species identifier (human or mouse) to predict a diverse array of genomic features. These outputs include 1D tracks representing signals such as chromatin accessibility, TF binding, and gene expression at various resolutions; 2D chromosomal contact maps; and specific splicing-related predictions like splice site probabilities, splice site usage (SSU), and splice junction counts. 

AlphaGenome employs an encoder-decoder framework that integrates convolutional and transformer components, drawing inspiration from models such as Enformer[2] and Borzoi[3] . It introduces several key architectural features, including a U-Net-style decoder incorporating residual (skip) connections from the encoder. The model processes information through five core components: (1) a sequence encoder, (2) a transformer tower, (3) pairwise interaction blocks, (4) a sequence decoder, and (5) task-specific output heads. AlphaGenome has approximately 450 million trainable parameters (20% in the encoder, 28% in the sequence transformer, 15% in the pairwise blocks, 25% in the decoder, and 12% in the output embedding and prediction heads). The model was implemented using JAX[72] and Haiku[73] . 

## _**Sequence Encoder**_ 

The sequence encoder progressively downsamples the input DNA sequence from 1 bp resolution (length 1 Mb or 2[20] bp) to 128 bp resolution embeddings (length 8192 or 2[13] ) over 7 stages. The number of feature channels increases from 768 up to 1536 to enhance representational capacity. This downsampling is achieved through repeated convolutional blocks, each followed by max-pooling with a stride of 2. The corresponding pseudocode is as follows: 

> **`def`** `conv_block(x: Array, num_channels: int, width: int = 5) -> Array: x = RMSBatchNorm(x)` 

25 

```
x=GeLU(x)
ifwidth==1:
x=Linear(num_channels=num_channels)(x)
else:
x=StandardizedConv1D(num_channels=num_channels,width=width)(x)
returnx
```

```
defdna_embedder(x:Array):
out=Conv1D(num_channels=768,width=15)(x)
returnout+conv_block(out,num_channels=768)
```

```
defdownres_block(x:Array)->Array:
#Increasenumberofchannelsby128andapplyskipconnectionbypadding.
out=conv_block(x,num_channels=x.shape[-1]+128)
out=out+Pad(x,[(0,0),(0,0),(0,128)])
returnout+conv_block(out,num_channels=out.shape[-1])
```

```
defsequence_encoder(x:Array)->tuple[Array,map[str,Array]]:
intermediates={}
forbin_sizein[1,2,4,8,16,32,64]:
block=dna_embedderifbin_size==1elsedownres_block
x=block(x)
intermediates[f'bin_size_{bin_size}']=x
x=MaxPool(pool_size=2)(x)
returnx,intermediates
```

The core component of the above code is a `conv_block` , which applies root mean square batch normalization ( `RMSBatchNorm` —same as `BatchNorm`[74] with learned scale and offset, but without shifting by the sample mean), a GeLU[75] activation, and then a standardized 1D convolution ( `StandardizedConv1D` ) with a kernel width of 5. Following Brock _et al.[76]_ , these convolutions employ scaled weight standardization – re-parameterizing by standardizing and scaling the weights – which we found effective for stabilizing activation magnitudes. Each `RMSBatchNorm` layer maintains an exponential moving average (EMA, decay 0.9) of per-channel variance during training; this EMA variance is used for normalization during inference. To facilitate training and gradient flow[77] , residual skip connections are added around each convolutional block. When channel dimensions differ across a residual connection (as in `downres_block` ), the input is padded with zeros before addition. All convolution layers used “same” padding. 

The initial stage uses the `dna_embedder` block, which applies a wider 1D convolution (kernel width 15, embedding to 768 channels), similar to Enformer[2] , followed by a residual `conv_block` . The subsequent six `downres_block` stages each apply two `conv_block` layers (the first increasing the channel count by 128) with skip connections. Intermediate representations from each of the 7 stages, corresponding to resolutions of 1 bp, 2 bp, 4 bp, . . . , 64 bp before the max-pooling step, are stored for use as U-net skip connections in the sequence decoder. The final output of the encoder has a resolution of 128 bp, sequence axis length 8192 (1 Mb / 128 bp) and 1536 channels (768 + 6 * 128). 

## _**Transformer Tower**_ 

Following the encoder, a transformer tower processes the 128 bp resolution sequence embeddings to model long-range interactions across the full 1 Mb input context. The tower consists of 9 stacked transformer blocks. Each block contains a multi-head attention (MHA) layer followed by a two-layer perceptron (MLP) layer, both wrapped in residual connections. We use standard array dimension conventions where ‘B’ denotes batch size, ‘S’ sequence length ( _𝑆_ = 1 _𝑀𝑏/_ 128 _𝑏𝑝_ = 8192), ‘C’ channels, 

26 

‘P’ pairwise sequence length, and ‘F’ pairwise channels. In pseudocode, these components can be written as: 

```
defmha_block(
x:Array[B,S,C],attention_bias:Array[B,8,S,S]
)->Array[B,S,C]:
x=RMSBatchNorm(x)
#Multi-queryattention:8queryheads,1sharedkey/valuehead.Each
#queryandkeyheadhas128channels.Thevalueheadhas192channels.
q=LayerNorm(Linear((8,128),with_bias=False)(x),axis=-1)
k=LayerNorm(Linear((1,128),with_bias=False)(x),axis=-1)
v=LayerNorm(Linear((1,192),with_bias=False)(x),axis=-1)
#ApplyRoPEwithmax_position=S=8192(1Mb/128bp).
q=apply_rope(q,max_position=8192)
k=apply_rope(k,max_position=8192)
attention_logits=Einsum('bshc,bS1c->bhsS',q,k)/sqrt(128)
#Addbiasfrompairwiseactivationsandsoft-cliplogitsin[-5,5].
attention_logits=Tanh((attention_logits+attention_bias)/5.0)*5.0
attention_weights=Softmax(attention_logits,axis=-1)
y=Einsum('bhsS,bS1c->bshc',attention_weights,v)
#ReshapeandprojectbacktoinputchannelsC=1536.
y=Linear(x.shape[-1])(y.reshape(y.shape[:2]+(-1,)))
returnDropout(RMSBatchNorm(y))
```

```
defmlp_block(x:Array[B,S,C])->Array[B,S,C]:
x=RMSBatchNorm(x)
x=Linear(2*x.shape[-1])(x)
x=Dropout(ReLU(x))
x=Linear(x.shape[-1])(x)
returnDropout(RMSBatchNorm(x))
defattention_bias_block(x:Array[B,P,P,F])->Array[B,8,S,S]:
x=GeLU(RMSBatchNorm(x))
x=Linear(8,with_bias=False)(x)
#RepeatattentionbiastoS=8192length(factorS/P=8192/512=16).
x=Repeat(x,16,axis=(1,2))
returnMoveaxis(x,3,1)
```

```
deftransformer_tower(
x:Array[B,S,C]
)->tuple[Array[B,S,C],Array[B,P,P,F]]:
pair_x=None
foriinrange(9):
ifi%2==0:
pair_x=pair_update_block(x,pair_x)
x=x+mha_block(x,attention_bias=attention_bias_block(pair_x))
x=x+mlp_block(x)
returnx,pair_x
```

Before every second MHA block, pairwise representations at 2048 bp resolution ( _𝑃_ = 1 _𝑀𝑏/_ 2048 _𝑏𝑝_ = 512) are initialized or updated based on the sequence embeddings (detailed in Pairwise blocks section). They are primarily used for contact map prediction but also provide a bias term to the MHA layers. The `attention_bias_block` function projects the pairwise channels (F) to match the number 

27 

of attention heads (8) and then repeats the result 16 times (2048 bp / 128 bp) along the two sequence axes to match the sequence length dimension. This bias is added directly to the attention logits before the softmax, analogous to techniques used in AlphaFold2[78] . 

Our MHA implementation ( `mha_block` ) uses multi-query attention[79] , where key (k) and value (v) projections are shared across all 8 attention heads, reducing computational cost. We apply smooth clipping to the attention logits[80] , constraining them to the range [-5.0, 5.0] using a scaled hyperbolic tangent function before the `Softmax` . Relative positional information is incorporated using Rotary Position Embeddings (RoPE[81] ) applied to query and key vectors. We use a modified calculation for the inverse frequencies compared to the standard RoPE formulation ( `apply_rope` ). This modification reduces the density of rotational frequencies corresponding to short relative distances and is applied consistently throughout the model. The core of this implementation is detailed in pseudocode: 

```
defapply_rope(x:Array,max_position:int,positions:Array|None=None):
positions=positionsorArange(x.shape[1])
num_freq=x.shape[-1]//2
freq=1.0/(Arange(num_freq)+Geomspace(1,max_position-num_freq+1,num_freq))
theta=Repeat(Einsum('...s,f->...sf',positions,freq),2,axis=-1)
x_rotated=Stack((-x[...,1::2],x[...,::2]),axis=-1).reshape(x.shape)
returnx*Cos(theta)+x_rotated*Sin(theta)
```

The MLP block ( `mlp_block` ) follows standard transformer design, using ReLU activation and expanding the number of channels by a factor of 2 in the hidden layer. Dropout is applied within the MHA and MLP blocks during training only, with rates of 0.3 for pretraining and 0.1 for distillation. 

## _**Pairwise Blocks**_ 

Interleaved with the transformer tower blocks (specifically, executed before the MHA layer in blocks 0, 2, 4, 6, and 8), `pair_update_block` modules operate on and update a 2D tensor representing pairwise interactions between sequence positions. These pairwise representations have 2048 bp resolution (sequence length _𝑃_ = 512) and have _𝐾_ = 128 channels; they are primarily used for contact map prediction but also contribute a bias to the transformer’s attention mechanism (described in the Transformer Tower section). Each `pair_update_block` first computes an update from the sequence embeddings ( `sequence_to_pair_block` ), which initializes or is added to the previous pairwise state, and then performs two residual refinement steps ( `row_attention_block` and `pair_mlp_block` ). 

```
defpair_update_block(
sequence_input:Array[B,S,C],pair_input:Array[B,P,P,F]|None
)->Array[B,P,P,F]:
y=sequence_to_pair_block(sequence_input)
```

```
x=yifpair_inputisNoneelsepair_input+y
x+=row_attn_block(x)
x+=pair_mlp_block(x)
returnx
```

The `sequence_to_pair_block` function first downsamples the 128 bp resolution sequence embeddings ( _𝑆_ = 8192) to 2048 bp resolution ( _𝑃_ = 512) using average pooling. It then computes pairwise features using a form of attention enhanced with relative positional encodings. The positional encodings are generated by `central_mask_features` using 32 exponentially spaced distance thresholds. Directionality is then incorporated by concatenating these 32 features with a copy multiplied by the sign of the relative distance, yielding a 64-channel positional representation. This relative attention term is 

28 

calculated efficiently using the `relative_shift` operation, as detailed in Transformer-XL[82] . The final sequence-to-pair representation is obtained by projecting the combined query-key and relative position terms, adding an outer sum of projections derived from the sequence embeddings, and applying dropout. 

- **`def`** `sequence_to_pair_block(x: Array[B, S, C]) -> Array[B, P, P, F]:` 

   - _`# Downsample sequence to P=512 length (Factor S/P = 8192/512 = 16).`_ 

   - `x = RMSNorm(AvgPool(pool_size=16)(x))` 

   - _`# 32 query and key heads with 128 feature channels each.`_ 

   - `q = Linear((32, 128), with_bias=` **`False`** `)(x)` 

   - `k = Linear((32, 128), with_bias=` **`False`** `)(x)` 

   - _`# Generate and project the directional positional relative encodings.`_ 

```
pos_features=central_mask_features(sequence_length=512,feature_size=64)
```

```
pos_encoding=Linear((32,128))(pos_features)
```

   - `q_bias = GetParameter('q_r_bias', (1, 1, 32, 128))` 

   - `k_bias = GetParameter('k_r_bias', (1, 1, 32, 128))` 

   - `rel_q_a = relative_shift(Einsum('bqhc,bphc->bqph', q + q_bias, pos_encoding)) rel_k_a = relative_shift(Einsum('bkhc,bphc->bkph', k + k_bias, pos_encoding))` 

   - `a = Einsum('bqhc,bkhc->bqkh', q, k) + (rel_q_a + rel_k_a.swapaxes(1, 2))/2` 

   - _`# Additional projection based on outer sum of sequence embeddings.`_ 

   - `y_q = Linear(128, with_bias=` **`False`** `)(GeLU(x))` 

   - `y_k = Linear(128, with_bias=` **`False`** `)(GeLU(x))` 

   - `pair_activations = Linear(128)(a) + y_q[:, :,` **`None`** `, :] + y_k[:,` **`None`** `, :, :]` **`return`** `Dropout(pair_activations)` 

- **`def`** `central_mask_features(sequence_length: int, feature_size: int):` 

   - _`# `relative_positions` spans from the min to the max `i_k - i_q`, i.e. -(L-1) to +(L-1)`_ `relative_positions = Arange(2 * sequence_length - 1) - (sequence_length - 1) center_widths = Arange(feature_size // 2) + Geomspace(` 

   - `1, sequence_length - feature_size // 2 + 1, feature_size // 2, endpoint=` **`False`** `)` 

   - `embeddings = (center_widths[` **`None`** `, :] > Abs(relative_positions)[:,` **`None`** `])` **`return`** `Concatenate(` 

      - `[embeddings, Sign(relative_positions)[:,` **`None`** `] * embeddings], axis=-1)` 

- **`def`** `relative_shift(x: Array[..., S, 2 * S - 1]) -> Array:` 

   - `*batch_shapes, seq_length, num_diagonals = x.shape` 

   - `x = Pad(x, [(0,0)] * (len(batch_shapes)+1) + [(1,0)])` 

   - `x = x.reshape(batch_shapes + [num_diagonals + 1, sequence_length])` 

   - **`return`** `x[..., 1:, :].reshape(batch_shapes + [sequence_length, num_diagonals])` 

The pairwise embeddings undergo further refinement by two transformer-style operations, each within a residual connection. The `row_attention_block` implements a self-attention mechanism that operates only along the second axis of the `PxP` pairwise matrix (each position ( `i,j` ) attends to all positions ( `i,k` ) in the same row `i` ). We found that applying a second attention block that operates over columns yielded no empirical accuracy gains for downstream tasks (likely due to the explicit symmetrization applied before contact map prediction) and was less computationally efficient, particularly in distributed training settings. The `pair_mlp_block` then applies a standard two-layer MLP with a ReLU activation and 2x channel expansion for further feature refinement. 

- **`def`** `row_attention_block(pair_input: Array[B, P, P, F]) -> Array[B, P, P, F]: x = RMSNorm(pair_input)` 

   - _`# Single queries, keys and values heads with 128 feature channels.`_ 

   - `k = Linear(128, with_bias=` **`False`** `)(x)` 

29 

```
q=Linear(128,with_bias=False)(x)
```

```
v=Linear(128)(x)
x=Einsum('bpPf,bpkf->bpPk',q,k)/Sqrt(128)
x=Einsum('bpPk,bpkf->bpPf',Softmax(x,axis=3),v)
returnDropout(x)
```

```
defpair_mlp_block(pair_input:Array[B,P,P,F])->Array[B,P,P,F]:
x=RMSNorm(pair_input)
```

```
x=Linear(2*pair_input.shape[-1])(x)
x=Linear(pair_input.shape[-1])(ReLU(x))
returnDropout(x)
```

## _**Sequence Decoder**_ 

The sequence decoder mirrors the encoder’s structure but operates in reverse: it progressively upsamples the 128 bp resolution embeddings (output from the transformer tower, with 1536 channels) back to the original 1 bp resolution, while simultaneously decreasing the number of feature channels down to 768. This is achieved through 7 iterative stages, each applying an `upres_block` module. As is standard in U- Net architectures[18] , the decoder incorporates skip connections, adding embeddings ( `intermediates` ) stored at corresponding resolutions during the encoder pass. The corresponding pseudocode is as follows: 

```
defupres_block(x:Array,unet_skip:Array)->Array:
num_channels=unet_skip.shape[2]
out=conv_block(x,num_channels)+x[:,:,:num_channels]
out=Repeat(out,2,axis=1)*GetParameter('residual_scale',(1,),init=0.9)
out+=conv_block(unet_skip,num_channels,width=1)
returnout+conv_block(out,num_channels)
```

```
defsequence_decoder(x:Array,intermediates:map[str,Array])->Array:
forbin_sizein[64,32,16,8,4,2,1]:
```

```
x=upres_block(x,intermediates[f'bin_size_{bin_size}'])
returnx
```

Each `upres_block` takes the output from the previous stage and the corresponding resolution skip connection from the encoder. First, a `conv_block` reduces the channel dimension of the embedding to match that of the skip connection. As usual, the convolution is paired with a residual connection which handles the reduction in channel dimension by cropping. The result is then upsampled by a factor of two along the sequence length axis via repetition and scaled by a learnable coefficient specific to that resolution level. Concurrently, the incoming skip connection is processed through its own `conv_block` (using a kernel width of 1). This processed skip connection is then added to the scaled, upsampled representation. Finally, this combined tensor passes through one more `conv_block` , again including an internal residual connection, before being passed to the next stage or returned as the final 1 bp resolution sequence embedding. 

## _**Output Heads**_ 

The AlphaGenome architecture, after processing the input DNA through its encoder, transformer, and decoder stages, produces key internal representations at multiple resolutions. These learned embeddings (specifically the 1D embeddings at 1 bp and 128 bp resolution along the sequence, and the 2D pairwise embedding at 2048 bp resolution) form the basis for predicting a diverse array of genomic 

30 

features. Predictions are adapted to the specific organism (human or mouse) by incorporating learned, organism-specific embeddings within these functions. The following pseudocode illustrates the core data flow that generates these embeddings via the main model components ( `sequence_encoder` , `transformer_tower` , `sequence_decoder` ) and output embedding functions ( `output_embedder` , `output_pair` ). 

```
defoutput_embedder(x:Array,organism_index:int,skip_x:Array|None=None)->Array:
x=Linear(2*x.shape[2])(x)
```

```
ifskip_xisnotNone:
skip_x=Linear(x.shape[2],with_bias=False)(skip_x)
x+=Repeat(skip_x,x.shape[1]//skip_x.shape[1],axis=1)
returnGeLU(RMSBatchNorm(x)+Embedding(x.shape[2])(organism_index))
```

```
defoutput_pair(x:Array,organism_index:int)->Array:
x=(x+Swapaxes(x,1,2))/2.0#Symmetrize.
returnGeLU(RMSNorm(x)+Embedding(128)(organism_index))
```

```
defmodel_embeddings(dna_sequence:Array,organism_index:int)->tuple[Array,Array,Array]:
trunk,intermediates=sequence_encoder(dna_sequence)
trunk+=Embedding(1535)(organism_index)
trunk,pair_activations=transformer_tower(trunk)
x=sequence_decoder(trunk,intermediates)
embeddings_128bp=output_embedder(trunk,organism_index)
embeddings_1bp=output_embedder(x,organism_index,embeddings_128bp)
embeddings_pair=output_pair(pair_activations,organism_index)
returnembeddings_1bp,embeddings_128bp,embeddings_pa
```

Beyond the organism-specific embeddings applied during the generation of these shared representations ( `embeddings_1bp` , `embeddings_128bp` , `embeddings_pair` ), each output head itself learns a distinct set of parameters for human and mouse predictions. The subsequent sections detail the specific parameterization and loss function defined for each prediction modality. The total training loss for AlphaGenome is the sum of these losses defined by each head with no additional weighting coefficients. 

**RNA-seq, CAGE, ATAC, DNase and PRO-Cap Output Heads** Predictions for these assays are generated from both the 1 bp and 128 bp resolution embeddings. Each resolution uses a dedicated head consisting of a linear layer mapping the input channel dimension to the number of target tracks for that assay type. A softplus activation is applied to the linear layer’s output, which is then multiplied by a learnable, per-track positive scaling factor, ensuring non-negative outputs. Strand-specific readouts are treated as distinct output tracks. Each head predicts tracks as in the pseudocode: 

```
deftracks_scaled_predictions(
embeddings:Array[S,C],num_tracks:int
)->Array[S,num_tracks]:
x=Linear(num_tracks)(x)
scale=GetParameter('scale',(num_tracks,),init=0.0)
returnSoftplus(x)*Softplus(scale)
```

To improve numerical stability, experimental target tracks undergo a scaling procedure before loss calculation ( `targets_scaling` ). Tracks are first normalized by dividing by the mean of their non-zero values (pre-calculated per track across the entire genome during dataset generation). High values are then dampened using square-root-based smooth clipping. For RNA-Seq tracks only, an additional power 

31 

transformation is applied for further compression. These scaling and clipping operations are reversed ( `predictions_scaling` ) when evaluating model predictions against the original experimental data. The scaling and inverse scaling functions are: 

```
deftargets_scaling(
targets:Array[S,C],track_means:Array[C],apply_squashing:bool
)->Array[S,C]:
targets=targets/track_means
ifapply_squashing:#AppliedRNA-seqtracksonly.
targets=targets**0.75
returnWhere(targets>10.0,2*Sqrt(x*10.0)-10.0,targets)
```

```
defpredictions_scaling(
x:Array[S,C],track_means:Array[C],apply_squashing:bool
)->Array[S,C]:
x=Where(x>10.0,(x+10.0)**2/(4*10.0),x)
ifapply_squashing:
x=x**(1.0/0.75)
returnx*track_means
```

The training loss follows the approach of Borzoi, calculated as a weighted sum of Poisson and Multinomial negative log-likelihoods (NLL). For each track, the relevant sequence axis (e.g., 2[20] bins for 1 bp, 8192 bins for 128 bp resolution outputs) is divided into 8 equal segments. Within each segment, the loss combines two components: 

1. A Multinomial NLL term comparing the predicted distribution of counts across bins to the target distribution, which ensures the model learns the relative values and overall shape of the predictions within each segment. This multinomial component is weighted by a factor of 5.0, as in Borzoi. 

2. A Poisson NLL term comparing the sum of predicted and target counts for each segment, which encourages the model to learn the accurate overall count (regardless of shape). This term is scaled inversely by the segment length ( `multinomial_resolution` = 2[17] ). 

Calculating the loss over 8 segments, rather than the full sequence, mitigates numerical instability (using smaller segments was found to empirically degrade performance). The loss function is implemented as shown in the pseudocode: 

```
defmultinomial_loss(
```

```
x:Array[S,C],targets:Array[S,C],multinomial_resolution:int
```

```
)->Array[]:
x=x.reshape((-1,multinomial_resolution,x.shape[-1]))
targets=targets.reshape((-1,multinomial_resolution,targets.shape[-1]))
sum_pred=Sum(x,axis=1,keepdims=True)
sum_target=Sum(targets,axis=1,keepdims=True)
poisson_loss=Sum(sum_pred-sum_target*Log(sum_pred+1e-7))
multinomial_prob=x/(sum_pred+1e-7)
positional_loss=Sum(-targets*Log(multinomial_prob+1e-7))
return(poisson_loss/multinomial_resolution+5.0*positional_loss)
```

For RNA-seq tracks, an additional loss component, inspired by Decima[54] , promotes tissue-specific expression patterns. First, predicted and scaled target counts are aggregated within annotated gene 

32 

boundaries found in the input interval and subsequently normalized by gene length to yield per-gene counts. These per-gene counts are then used to compute a loss across the tissue/cell type dimension for each gene. This loss calculation mirrors the structure of the main track loss described above: it combines a Poisson NLL term on the total normalized expression per gene across all tissues and a Multinomial NLL term on the distribution across tissues. The Multinomial term within this calculation is weighted by a factor of 5.0. This auxiliary gene-level loss contributes to the model’s total training loss with an overall weight of 0.1. 

**TF ChIP-seq and Histone ChIP-seq Output Heads** These tracks are predicted from the 128 bp resolution embeddings. The prediction head structure, target scaling (without squashing), loss calculation (Poisson and Multinomial over 8 segments), and inverse scaling are identical to those used for the other genomic tracks described above, but applied only to the 128 bp resolution pathway (e.g., `multinomial_resolution` = 2[17] _/_ 128 = 1024). 

**Contact Maps Output Head** Contact frequency predictions are derived from the 2048 bp resolution pairwise embeddings. The raw pairwise activations are first explicitly symmetrized. An organism-specific embedding is added, followed by `RMSNorm` and `GeLU` activation. A final linear transformation (not shown in snippets) maps these processed pairwise embeddings (with _𝐾_ = 128) to the predicted target contact map tracks. The contact map outputs are trained using a mean squared error (MSE) loss between the predictions and the targets. 

**Splice Sites Classification Output Head** This head predicts the probability of each base belonging to one of five classes: Donor+, Acceptor+, Donor-, Acceptor-, or not a splice site (see Splice Site Definition for Classification section in Training Data). A linear layer is applied to the 1 bp resolution embeddings that maps to 5 logits per base, followed by a Softmax activation to produce class probabilities. Training uses a standard per-base cross-entropy loss function against the true splice site labels. 

**Splice Site Usage Output Head** This head predicts the proportion of splicing events utilizing each potential splice site (SSU), separately for each strand and tissue/cell type. It takes the 1 bp resolution embeddings as input. A linear layer maps the embedding dimension to the number of tissues/cell types per strand at each potential splice site location, followed by a Sigmoid activation to constrain outputs between 0 and 1. The model is trained using a binary cross-entropy loss against the observed SSU values. 

**Splice Junctions Output Head** This head predicts counts for potential splice junctions between donor and acceptor sites. It operates on the 1 bp resolution embeddings. Because each sequence in the batch might have a different number of donor and acceptor splice sites, in practice we perform the calculation using batch padding. In the pseudocode below, we show the calculation for a single sequence: 

- **`def`** `tissue_scaled_rope(x: Array[S, 512], indices: Array[P]) -> Array[P, num_tissues, 512]: x = x[indices, :] scale = GetParameter('scale', (num_tissues, 512)) offset = GetParameter('offset', (num_tissues, 512))` 

```
x=scale[None,:,:]*x[:,None,:]+offset[None,:,:]
returnapply_rope(x,max_position=2**20,positions=indices)
```

```
defsplice_junctions(
```

```
x:Array[S,C],donor_indices:Array[D],acceptor_indices:Array[A]
```

33 

```
)->Array[D,A,N_tissues]:
x=Linear(512)(x)
donor_embedding=tissue_scaled_rope(x,donor_indices)
acceptor_embedding=tissue_scaled_rope(x,acceptor_indices)
returnSoftplus(
```

```
Einsum('dtk,atk->dat',donor_embedding,acceptor_embedding))
```

First, a linear layer projects the embeddings to an intermediate dimension. For sequence-level pre-training and evaluation (as described in this section), the tissue-specific genomic coordinates of expressed donor ( `donor_indices` ) and acceptor ( `acceptor_indices` ) sites, derived from the data processing pipeline, are provided as input. During distillation, these sites are obtained by selecting the top-k (with _𝑘_ = 512) highest probability sites from the teacher’s splice site classification head. The procedure for identifying splice sites differs during variant effect prediction, as described in the Variant Scoring section. The projected embeddings corresponding to these ground truth site coordinates are then processed by the `tissue_scaled_rope` function. This function first extracts the embeddings at the provided site locations and then applies the modified RoPE implementation described previously. Because splice sites are not contiguous, the function uses relative genomic coordinates as positions to incorporate distance information accurately. The modification to RoPE’s frequency calculation is particularly relevant here, reducing density at short ranges to better focus on the longer distances typical for splice junctions. Finally, the function applies a learnable, tissue-specific affine transformation (with distinct parameters per site type, strand, and organism). The main `splice_junctions` function computes the predicted count for each potential junction via an inner product (Einsum) between the corresponding processed donor and acceptor embeddings, followed by a Softplus activation to ensure positive values. 

The training loss for splice junction predictions ( `junctions_loss` ) combines multiple terms. Two cross-entropy terms compare predicted and target count ratio distributions. These ratios represent conditional splicing probabilities. The first term evaluates the distribution of acceptor site usage for each donor, akin to a Percent Spliced In from the 5’ site (PSI5) perspective. This is achieved by normalizing counts over all acceptors for each donor (i.e., _𝑎𝑥𝑖𝑠_ = 1, effectively _𝑃_ (Acceptor _|_ Donor _,_ Tissue)). The second term evaluates the distribution of donor site usage for each acceptor, akin to a PSI3 perspective. This normalizes counts over all donors for each acceptor (e.g., axis=0, effectively _𝑃_ (Donor _|_ Acceptor _,_ Tissue)). Additionally, two Poisson loss terms compare the marginal sums: one compares the total predicted and target counts summed across all acceptors for each donor (e.g., _𝑎𝑥𝑖𝑠_ = 1), and the other sums across all donors for each acceptor (e.g., _𝑎𝑥𝑖𝑠_ = 0). For numerical stability of the Poisson loss term calculation, the sums of the target counts undergo an additional `soft_clip` operation. The final loss is a weighted combination of the cross-entropy and Poisson components. This entire loss calculation is performed independently for positive and negative strand predictions using their respective splice sites and targets. It is specified by the pseudocode: 

```
defsoft_clip(x:Array)->Array:
returnWhere(x>10.0,2*Sqrt(x*10.0)-10.0,x)
```

```
defmultinomial_cross_entropy(
x:Array[D,A,N_tissues],targets:Array[D,A,N_tissues],axis:int
)->Array[]:
pred_ratios=(x+1e-7)/(x+1e-7).sum(axis=axis,keepdims=True)
target_ratios=(targets+1e-7)/(targets+1e-7).sum(
axis=axis,keepdims=True)
return-(targets*Log(pred_ratios)).sum()
```

```
defpoisson_loss(
```

34 

```
x:Array[D,A,N_tissues],targets:Array[D,A,N_tissues],axis:int
)->Array[]:
sum_pred=x.sum(axis=axis)
sum_targets=soft_clip(targets.sum(axis=axis))
return(sum_pred-sum_targets*Log(sum_pred+1e-7)).sum()
defjunctions_loss(
x:Array[D,A,N_tissues],targets:Array[D,A,N_tissues]
)->Array[]:
ratios_loss=(multinomial_cross_entropy(x,targets,axis=0)+
multinomial_cross_entropy(x,targets,axis=1))
counts_loss=(
poisson_loss(x,targets,axis=0)+poisson_loss(x,targets,axis=1))
return0.2*ratios_loss+0.04*counts_loss
```

## **Training** 

AlphaGenome was trained in a multi-task setting to jointly predict genomic features across both human and mouse reference genomes. We use two training strategies: the first is pretraining, where a model learns from experimental data, and the second is distillation, where a model is trained to reproduce the predictions of an ensemble of pretrained models. Model architecture is unchanged between training regimes. 

## _**Pretraining**_ 

When training from data, at every step we sampled contiguous 1 Mb intervals from the training set along with the corresponding experimental data for all model outputs. The training, validation, and test sets for these pretraining runs strictly followed the Borzoi-defined cross-validation folds. Borzoi’s original target intervals of 196Kb were extended to 1 Mb input windows for AlphaGenome, and any validation or test intervals that overlapped with training windows after extending were excluded (see Training Data). 

We employed two forms of data augmentation during training. First, we applied a shift augmentation, where each sampled interval was shifted by a distance sampled uniformly at random from -1024 to +1024 bp. Second, reverse complementation was applied to the input sequence and corresponding outputs with a 50% probability. 

**Sequence Parallelism** Pretraining utilized TPU v3 hardware, employing sequence parallelism to distribute the computation for each 1 Mb input interval across 8 TPU cores. AlphaGenome’s architecture, which alternates between local convolutional processing at high resolutions and global transformer-based processing at lower resolutions, is particularly amenable to this strategy. 

For the sequence encoder, the 2[20] bp input (1 Mb) is divided into 8 sub-sequences, each of length 2[13] bp. To handle convolutional operations efficiently with minimal cross-device communication, each sub-sequence is extended with a 1024 bp copy of sequence from its neighbors on both sides before being processed by its assigned TPU core. After the encoder converts the input to 128 bp resolution embeddings, 8 embedding vectors (corresponding to the 1024 bp overlap) are trimmed from each end of the processed sub-sequences. This overlap/trimming strategy ensures that the encoder’s receptive field is accounted for (each 128 bp output bin embedding vector is influenced by an additional context of 513 bp to either side) and yields results nearly identical to non-parallel execution. A minor deviation is caused by batch normalization, which requires communication across all devices to aggregate statistics and slightly alters results due to double-counting the overlapping regions (2048 bp from each subsequence are double counted in the variance calculation). However, we observed no practical impact on model 

35 

performance from this effect. 

Processing the transformer tower and pairwise blocks under sequence parallelism requires more inter-core communication compared to the encoder’s convolutional layers. For instance, computing multi-query attention does not require communicating the queries ( _𝑞_ ) but requires gathering the key ( _𝑘_ ) and value ( _𝑣_ ) tensors from all 8 cores onto each core. The pairwise activations are distributed along only the first sequence axis; this allows optimizations, such as only gathering the _𝑘_ tensor (and not the _𝑞_ tensor) during the `sequence_to_pair` operation. 

Sequence parallelism for the sequence decoder mirrors the encoder’s strategy but operates in reverse. The 128 bp resolution embeddings entering the decoder on each core are first extended by concatenating 8 embedding vectors (corresponding to 1024 bp) from neighbors on each side. After the decoder upsamples these to 1 bp resolution, the overlapping regions (1024 bp on each side) are removed from the final output sub-sequences. Subsequent track prediction heads operate independently on the 1 bp output of each core, and the final loss computation and gradient updates are aggregated across all devices, akin to standard data parallelism. 

**Model Training Parameters** In pretraining and distillation for the fold-specific and _all-folds_ models, we trained the model using the AdamW[83] optimizer with default hyperparameters ( _𝛽_ 1 = 0 _._ 9, _𝛽_ 2 = 0 _._ 999, _𝜖_ = 10 _[−]_[8] ) and a weight decay of 0.4. Each gradient step processed a batch size of 64 samples using 8-way sequence parallelism, requiring 512 TPUv3 cores, with pre-training runs typically completing in approximately 4 hours. Training proceeded for a fixed duration of 15,000 steps without early stopping. The learning rate followed a schedule with a linear warmup from 0 to 0.004 over the first 5,000 steps, followed by a cosine decay to 0 over the remaining 10,000 steps. The number of steps was selected to balance expected model performance across both reference genome prediction tasks and zero-shot variant effect prediction tasks, as evaluated on validation data subsets. 

Using this protocol, we trained a model for each of the four cross-validation folds ( _fold0_ , _fold-1_ , _fold-2_ , and _fold-3_ ), evaluated on their respective held-out reference genome validation sets. Following best practice, final test set performance was assessed only once, after all dataset choices and model training runs were finalized. Additionally, 64 models were trained using all available reference genome intervals ( _all-folds_ ). As these models lack a dedicated reference genome holdout set, they were not used for track prediction evaluations, and they serve as the teacher ensemble for distillation. 

## _**Distillation**_ 

Model distillation begins with the same 1 Mb interval sampling and 50% reverse complement augmentation strategy used during pretraining. At this stage, we introduce additional input perturbations to increase the diversity of input sequences. Firstly, 4% of the nucleotides in each input sequence are randomly mutated by substituting with a nucleotide chosen uniformly at random. Secondly, we apply structural variations: insertions (using random sequences), deletions, and inversions. The number of such structural variations per 1 Mb sequence is sampled from a Poisson distribution ( _𝜆_ = 1 _._ 0), and the length of each variation is chosen uniformly from the range [1, 20] base pairs. 

Distillation training was performed without sequence parallelism across 64 NVIDIA H100 GPUs, with a batch size of 64 (effectively one sample per GPU). Each GPU loaded a different frozen teacher model from the pool of 64 pretrained _all-folds_ models. For each GPU, an interval is randomly sampled and predictions were generated using its assigned frozen teacher model. The student model’s parameters were replicated across all devices and it was then trained using the teacher predictions as targets by minimizing the same set of loss functions used during the pretraining phase. By averaging gradients computed against different teachers, this setup provides a computationally efficient stochastic approximation of training the student against the expected predictions of the full teacher ensemble, without needing to run all teachers for every sample. 

36 

**Model Training Parameters** The distillation process ran for 250,000 steps, taking approximately 3 days. We used the AdamW optimizer with default parameters and a reduced weight decay coefficient of 0.04 compared to pretraining. The learning rate schedule consisted of three phases: a linear ramp-up to 0.002 over the initial 5,000 steps, a constant phase at 0.002 for the next 120,000 steps, and finally a cosine decay down to 0 over the concluding 125,000 steps. 

## **Benchmarking Against Existing Methods** 

AlphaGenome’s performance was benchmarked against several existing state-of-the-art sequence-tofunction models. These included general-purpose models like Enformer[2] and Borzoi[3] , as well as models specialized for specific tasks: ProCapNet[8] for PRO-cap signal prediction; SpliceAI[5] , DeltaSplice[84] , Pangolin[11] , and Splam[85] for splicing predictions; Orca[19] for contact map prediction; and ChromBPNet[10] for local chromatin feature prediction. For these comparisons, evaluations were performed on held-out human test intervals, using metrics appropriate for each prediction task. Pearson correlation coefficient (Pearson _r_ ) was used for quantitative coverage-based tracks, while the Area Under the Precision-Recall Curve (auPRC) was used for binary classification tasks (details and full results in Supplementary Table 3 and Supplementary Table 4). 

Publicly available pre-trained models, weights, or source code for these comparison models were utilized as explained in Supplementary Table 8. Specific considerations were applied for certain comparisons to ensure fair evaluation. When scoring variants with SpliceAI, Pangolin, and DeltaSplice, predictions were made by considering a 2,000 base pair window on either side of the variant, overlapped with the gene mask for this region. For performance comparisons between AlphaGenome and ChromBPNet, evaluations were conducted exclusively on experimental tracks with directly matching ENCODE accessions. For ATAC, these were ENCSR200OML (IMR-90) and for DNase: ENCSR000EOT (K562), ENCSR149XIL (HepG2), ENCSR000EMT (GM12878) and ENCSR477RTP (IMR-90). 

## **Genome Track Evaluation** 

We evaluated AlphaGenome’s ability to predict various genomic features using several metrics tailored to the nature of each output type. 

## _**Correlation for Continuous Tracks**_ 

Concordance between predicted and observed continuous track signals (such as those for ChIP-seq, DNase-seq, ATAC-seq, CAGE, and PRO-cap) was primarily measured using the Pearson correlation coefficient (r). For a given track and a held-out test interval, Pearson r was calculated between the vector of predicted values and the vector of observed values across all corresponding genomic bins within that interval. The distributions shown in Fig. 2c represents the Pearson r values calculated for all tracks within a specific assay group (e.g., all TF ChIP-seq tracks) and organism (e.g., human and mouse) across all held-out test intervals. The average Pearson r for each group (shown as text and circle) is the mean of these individual track correlations. 

## _**Gene Expression Correlation**_ 

Pearson correlation (r) was also computed between observed and predicted gene expression values on held-out test intervals. Gene expression values for both observed and predicted tracks were calculated as the log-transformed mean read coverage across all annotated exons for a given gene, using GENCODE version 46 annotations and considering strand matching. To avoid duplicate genes across test intervals, we only considered genes with at least 50% of their exons falling within a test interval. Three specific correlation approaches were used: 

37 

- _Raw; Across Genes (Fig. 2d, left):_ For each cell type/track, correlation was computed across all genes between their predicted and observed log-transformed expression values. 

- _Normalized; Across Genes (Fig. 2d, middle):_ For each track, log-transformed expression values were quantile normalized across genes. Then, for each gene, its mean expression across all tracks was subtracted. Correlation was then computed across genes between these normalized predicted and observed values within each track. 

- _Normalized; Across Tracks (Fig. 2d, right):_ Using the same quantile-normalized, gene-meancentered data as above, correlation was computed _across_ tracks/cell types for each gene separately, assessing per-gene prediction consistency over different cellular contexts. 

## _**Alternative Polyadenylation**_ 

To assess the model’s understanding of alternative polyadenylation site usage, we compute polyadenylationcentric coverage ratios (COVR), as defined in the Borzoi paper. These COVR values quantify the relative usage of the distal versus proximal polyadenylation sites for a gene as annotated by PolyADB[86] . We compare AlphaGenome’s and Borzoi’s predicted COVR values on held-out test sites against the true COVR values derived from tissue-pooled GTEx data. 

## _**Splicing Prediction Performance**_ 

AlphaGenome’s performance on various splicing-related track prediction tasks was assessed using specific test sets, metrics, and comparisons depending on the specific output type. 

**Splice Site Classification** The model’s ability to correctly identify and classify splice sites was primarily evaluated using the auPRC metric. For this task, we evaluated separately with true labels derived from RNA-seq observed splice sites and those annotated in GENCODE GTF files. At each relevant genomic position, the model predicted probabilities for four positive splice site classes: Donor site on the plus strand (Donor+), Acceptor site on the plus strand (Acceptor+), Donor site on the minus strand (Donor-), and Acceptor site on the minus strand (Acceptor-). The test sequences were split into batches with input sequence length 1M base pair. A separate auPRC was computed for each of these four classes, comparing predicted probabilities against true labels, and the overall reported performance is the average auPRC across them. 

For specific comparisons against models like SpliceAI and DeltaSplice, AlphaGenome’s performance (using the ensemble of four _fold-1_ models, chosen for maximal test set overlap with these peer models) was assessed on test intervals derived from human chromosomes 1, 3, 5, 7, and 9 for consistency. Pangolin was not evaluated for this task as it does not predict separately donors or accepters, only splice sites in general. 

**Splice Site Usage Prediction** The evaluation of splice site usage (SSU) was conducted using Pearson correlation coefficients (r). These were computed between the vector of AlphaGenome’s predicted SSU values and the vector of observed SSU values (derived from RNA-seq) for each tissue across held-out test intervals, treating each tissue’s SSU profile as a distinct track. 

For comparative benchmarking (e.g., against DeltaSplice), the same held-out test intervals and SSU predictions FROM AlphaGenome _fold-1_ were used. Annotated SSU values were derived from RNA-seq. Comparisons with Pangolin for SSU were not performed due to differing SSU definitions and due to Pangolin not using its SSU prediction head for variant effect prediction. 

**Splice Junction Prediction** The model’s performance in predicting splice junctions was evaluated through three distinct approaches on the held out test intervals of _fold-1_ with an ensemble model trained 

38 

with _fold-1_ training data. 

1. _Classification of true vs. false junctions:_ This task assessed the model’s ability to distinguish true junctions (defined as donor-acceptor pairs with supporting RNA-seq read counts after the filtering steps described in the data section) from the vast majority of false junctions (defined as donor-acceptor pairs with no RNA-seq supporting). This task is challenging since only a small set of donor/acceptor pairs are true within 1M base range. The model’s predicted junction counts were the classification scores. For Splam, since it does not directly predict a junction score, we used the min of the donor and acceptor splice site probabilities as a prediction for the junction score for each splice junction. An auPRC was computed for each tissue independently by comparing flattened matrices of these predicted scores against the corresponding flattened binary ground truth labels. The final reported performance is the average auPRC across all tissues. 

2. _Quantitative prediction of junction counts:_ The accuracy of predicting the strength of junction usage was assessed using the Pearson correlation between log(1 + _𝑥_ ) transformed predicted junction counts and log(1 + _𝑥_ ) transformed measured junction counts (interpreted as junction strength). This correlation was only computed over junctions that had non-zero read counts in the ground truth test set data. 

_Prediction of PSI5 and PSI3 levels:_ The model’s ability to predict local splicing choices was further evaluated by comparing measured and predicted PSI5 and PSI3 levels using Pearson correlation. These metrics are defined as: PSI5(D,A)=n(D,A) /A’n(D,A’), PSI3(D,A)=n(D,A) /D’n(D’,A), where n(D,A) is the number of split reads supporting the specific junction from donor D to acceptor A, A’n(D,A’) is the total number of split reads supporting all splice junctions originating from donor D, and D’n(D’,A) is the total for all splice junctions ending at acceptor A. The PSI correlation reported in Extended Data Fig. 2 are from the test intervals in chr2 only. 

Together, these three approaches provide a multifaceted assessment of AlphaGenome’s ability to accurately predict both the presence and quantitative strength of splice junctions, as well as local splice isoform choices. 

## _**Contact Maps Performance**_ 

Our evaluation of contact map predictions was designed to closely mirror the evaluations performed on the Orca 1 Mb model[19] . The primary metric for assessing performance was the mean Pearson correlation coefficient (r), where individual Pearson r values were calculated between AlphaGenome’s predicted contact scores and the observed experimental contact scores within each held-out genomic interval in a specific human tissue type. The held-out test intervals were defined by intersecting the Orca test split (human chromosomes 9 and 10) with AlphaGenome’s cross-validation splits (specifically, those aligned with Borzoi FOLD_0). Human tissue types chosen for this evaluation matched key training samples from the Orca study, specifically the H1-hESC and HFFc6 Micro-C datasets. 

To align with Orca 1 Mb model’s headline evaluations, genomic intervals for comparison were 1,000,000 bases (1 Mb) in length, divided into 250 bins of 4 kb each (the native output resolution of Orca). Since AlphaGenome’s native output resolution for contact maps is 2048 bp bins over a 1,048,576 bp interval, AlphaGenome’s predictions were resized and interpolated to match Orca’s 4 kb resolution using bilinear interpolation ( `jax.image.resize` ). 

Furthermore, the H1-hESC - HFF Micro-C _difference_ prediction evaluation was re-implemented following the specific protocol detailed in the Orca code repository (Cell 20 of `https://github. com/jzhoulab/orca_manuscript/blob/main/Model_performance.ipynb` ). This difference analysis was performed over the same held-out chromosomal splits mentioned above. 

39 

## _**Benchmarking Against Enformer Track Predictions**_ 

To facilitate a direct and fair comparison with Enformer[2] , a specialized AlphaGenome model was trained using the identical training sequence intervals as the original Enformer model. This AlphaGenome variant incorporated a dedicated “Enformer head” to predict Enformer’s target tracks at their native 128 bp resolution (while the model’s other heads predicted standard AlphaGenome outputs). For this Enformer-specific head, loss was calculated exclusively over the central 114,688 bp region corresponding to Enformer’s target width, using AlphaGenome’s full 1 Mb input. To prevent data leakage, test set intervals whose 1 Mb AlphaGenome input windows overlapped these Enformer training intervals were excluded from evaluation. 

## _**Benchmarking Against Borzoi Track Predictions**_ 

For a direct comparison with the Borzoi _fold-1_ model[3] , an AlphaGenome model, which was initially trained on the identical Borzoi _fold-1_ data split, underwent fine-tuning. This fine-tuning process involved augmenting the AlphaGenome architecture with two additional heads to mirror Borzoi’s outputs. 

The first head aggregates AlphaGenome’s 1 bp embeddings into 32 bp embeddings and makes predictions matching the Borzoi tracks (7,611 human and 2,608 mouse). This head is trained on Borzoi’s TFRecords dataset (original resolution and scaling) to allow for a direct comparison with the published Borzoi model. This head is used for metrics reported in Fig. 1d where we compare against Borzoi at 32 bp resolution. 

The second RNA-seq head is trained on the same RNA-seq tracks as Borzoi but reprocessed at 1 bp resolution and without any Borzoi specific scaling. When comparing this head against Borzoi, we unscale and repeat Borzoi’s predictions 32 times (to equal 1 bp unscaled predictions). This head is used for metrics reported in Fig. 1d where we compare against Borzoi at 1 bp resolution. 

We validated the approach of upsampling and scaling the additional RNA-seq head to match Borzoi by applying the same procedure to the training data. AlphaGenome’s base-resolution data was aggregated to a 32 bp resolution and Borzoi’s original scaling methodology was applied. Compared to Borzoi’s provided TFRecord files, we achieved high concordance (0.988 average Pearson r correlation) . This comparison excluded unmappable regions, as flagged by the ‘umap’ entry in the Borzoi data examples. Finally, in the Borzoi’s and AlphaGenome’s RNA-seq comparison at 1 bp resolution, we only include the tracks for which the Pearson r correlation is larger or equal than 0.99 and exclude the unmappable regions. 

## _**Relative Improvement Metric**_ 

To contextualize performance gains, particularly when comparing AlphaGenome against various models and random baselines across different tasks, we calculated a Relative Improvement score (as shown in Fig. 1d for tracks and Fig. 1e for variant effect prediction). This metric is defined by the formula: 

alphagenome_metric _−_ comparison_metric _Relative Improvement (%)_ = 100 _×_ comparison_metric _−_ random_baseline_metric 

In this formula: 

- `alphagenome metric` refers to the performance score (e.g., auPRC, Pearson _r_ ) achieved by AlphaGenome. 

- `comparison_model_metric` is the performance score of the specific model AlphaGenome is being compared against (e.g., Borzoi, Enformer) on the identical task and dataset. 

- `random_baseline_metric` represents the expected performance of a random predictor, chosen appropriately for the primary evaluation metric being used. 

40 

Random baseline metrics were computed as follows: 

- For tasks evaluated with either Pearson or Spearman correlation, the `random_baseline_metric` was set to 0. 

- For tasks evaluated with auPRC, the `random_baseline_metric` was set to the fraction of positive instances in the dataset (i.e., the class prevalence). 

- For tasks with class-balanced datasets evaluated with auROC, the `random_baseline_metric` was set to 0.5. 

This relative improvement metric normalizes the gain achieved by AlphaGenome over a comparison model by the amount that comparison model itself improved over a random baseline. Detailed individual comparisons that contribute to these relative improvement calculations are presented in Supplementary Table 3 and Supplementary Table 4. 

For accessibility variants, we evaluated AlphaGenome and the SOTA models on a number of highly similar tasks, specifically five directionality benchmarks and three causality benchmarks, as described in the section Chromatin accessibility variants & bQTLs. We outperform SOTA in each individual case. However, to present a consolidated number in Fig. 1, we computed the average relative improvement across these benchmarks. 

## _**Variant evaluations**_ 

## _**Variant scoring**_ 

Variant scoring aims to distill AlphaGenome’s multifaceted genomic predictions into a single, informative scalar value for each genetic variant, representing its predicted biological impact. This score quantifies the difference in predicted features (e.g., chromatin accessibility, TF binding, gene expression, splicing outcomes) between sequences carrying the reference (REF) and alternative (ALT) alleles. The methodology for deriving this score is critical, involving choices about the genomic region analyzed, the function used to aggregate allelic differences or activity levels across this region, and any applied transformations (e.g., log ratios). 

Based on optimization against downstream evaluation tasks, we established a set of 19 recommended variant scoring configurations covering diverse genomic modalities (details in Supplementary Table 9, with illustrated workflows in Supplementary Fig. 12). These scorers primarily fall into two categories – those using masks centered on the variant ( _center mask scorers_ ) and those using masks derived from gene annotations ( _gene mask scorers_ ) – supplemented by specialized scorers for features like contact maps and specific splicing or polyadenylation events. 

## _**Scoring pipeline overview**_ 

Before detailing scorer-specific configurations, we first outline the overall pipeline for center mask and gene mask variant scorers. 

**1. Allele-Specific Predictions** AlphaGenome generates two sets of genomic predictions centered on the variant: one for the DNA sequence containing the REF allele and another for the sequence with the ALT allele. The REF allele sequence used for comparison is either the standard reference genome allele or, when specified, the specific REF allele defined by the evaluation dataset. 

**2. Indel Alignment (Optional)** Following previous work[5] , for insertion or deletion (indel) variants , the ALT allele’s prediction profile is aligned to the REF allele’s coordinate space. Inserted bases are 

41 

summarized by taking the maximum value over the inserted segment, while deleted bases are treated as having zero signal in the ALT context, thereby enabling consistent positional comparisons. 

**3. Mask Application and Spatial Aggregation** A spatial mask is applied to focus on the relevant genomic regions within the 1 Mb input window. 

- For **center-mask approaches** , a fixed-width window (e.g., 501 bp for local marks like ATAC-seq or DNase-seq; 2001 bp for broader histone modifications) is defined around the variant. 

- For **gene-mask approaches** , windows for each gene are defined by gene annotations (e.g., gene bodies, exons, or TSS locations from a GTF file). 

Predictions across the spatial windows are then aggregated using sum, mean, L2 norm, or taking the maximum across all REF and ALT signals. This results in a single output per track (center-mask) or per track and gene (gene-mask) for both the REF and ALT allele. 

**4. Transformation and Allelic Comparison** Mathematical transformations (e.g., log, log1p, absolute value) may be applied to stabilize variances or emphasize particular types of effects, either before or after spatial aggregation, depending on the specific scorer configuration. Finally, the REF and ALT predictions are compared to yield a final score per track (center-mask) or per track and gene (gene-mask). 

**5. Track Aggregation (Optional)** After a score is derived for each output track (e.g., per cell type or assay target), a final step may aggregate these scores (e.g., by taking the maximum absolute score across relevant tracks or selecting a specific track of interest) to produce a single scalar value representing the variant’s overall predicted impact for that specific scoring configuration. 

**Core Differential Variant Scorers** We provide the following core scorers for quantifying the impact of variants by comparing REF and ALT allele predictions: 

- _Gene expression (using RNA_SEQ outputs):_ To score effects on RNA abundance (from RNA_SEQ model outputs), predictions are aggregated over annotated gene regions (mean signal across exons). The variant score is the log-fold change of this aggregated gene expression level between the ALT and REF alleles (Supplementary Fig. 12b). Only genes fully contained within the input interval are scored. 

- _Splicing – Site-based Impact (SPLICE_SITES AND SPLICE_SITE_USAGE outputs):_ Variant effects on predicted splice site probabilities (from SPLICE_SITES outputs) or usage percentages (from SPLICE_SITE_USAGE outputs) are evaluated within gene boundaries. The score is the maximum absolute difference in these predicted values between the REF and ALT alleles across all positions within a gene body (Supplementary Fig. 13a). Only genes overlapping the variant are scored. 

- _Splicing – Junction-based Impact (SPLICE_JUNCTIONS output):_ To assess effects on specific splice junctions, scores are derived from the change in predicted junction counts or strengths between REF and ALT alleles, after a log transformation. Splice junction prediction for the REF and ALT are based on the same set of splice sites. In contrast to the model training stage, the splice sites used are a union of those observed from RNA-seq data (described in splice site training data), those predicted from the reference sequence, and those predicted from the alternative sequence. The splice site probability is an element-wise maximum of the three sources (RNA-seq splice sites are labeled as probability 1 to ensure they have the highest priority). For indels, an alignment step is performed before taking the element-wise maximum. Only splice sites within the gene body of 

42 

the genes overlapping the variant are considered. For each variant, we consider a maximum of 256 donor or acceptor sites. To score the variant for each tissue, the maximum absolute log fold change of the junction score per junction across all junctions within a gene is reported (Supplementary Fig. 13b). 

- _Polyadenylation site usage (using RNA_SEQ outputs):_ Variant effects on polyadenylation (from RNA_SEQ model outputs) are scored using a method analogous to Borzoi’s paQTL approach. This gene-based score compares predicted RNA coverage at annotated 3’ cleavage junctions for REF and ALT alleles. It reflects the maximum change in relative usage between any two potential polyadenylation sites (one considered proximal, one distal) within a gene’s 3’ UTR, expressed as an absolute log2 fold change of these isoform ratios (Supplementary Fig. 12c). Only genes with 80%+ of their polyadenylation sites within the input interval are scored. 

- _Local chromatin accessibility and activity (using ATAC, DNASE, CAGE, PRO_CAP outputs):_ For assays measuring local chromatin state or transcriptional start site (TSS) activity, variant effects are assessed using a mask centered on the variant (501 bp). The score represents the log2 fold change of total signal summed within the window for the ALT allele versus the REF allele (e.g., log2((sum(ALT) + p) / (sum(REF) + p)), Supplementary Fig. 12a). 

- _Transcription factor binding and histone modifications (CHIP_TF and CHIP_HISTONE outputs):_ For these assays, variant effects are assessed using a 501 bp centered window for CHIP_TF and 2001 bp for CHIP_HISTONE to account for the broader nature of some histone marks. The score represents the log2 fold change of summed ALT vs. REF signals. 

- _Contact Maps (CONTACT_MAPS output):_ For variants affecting 3D chromatin contacts, a method similar to that used by Orca is employed for SNVs. This calculates the mean absolute difference between REF and ALT contact map predictions for all interactions involving the single genomic bin containing the variant and other bins within a defined local window (e.g., 1 Mb). 

This suite of scoring strategies allows for a multifaceted interpretation of variant effects across various genomic functions predicted by AlphaGenome. 

**Active Allele Scoring** In addition to the differential scores described above, we also provide scoring configurations that capture the _absolute activity level_ associated with an allele, rather than quantifying the change between REF and ALT. This is calculated by taking the maximum of the aggregated signals from the REF and ALT alleles over the central window (center-mask scorers) or gene region (gene-mask scorers). Active allele scorers provide insight into the overall strength of a regulatory element harboring the variant by reporting the maximum of the summed signals for the REF and ALT alleles within the defined centered window. 

**Composite splicing variant scorer** To provide a comprehensive measure of a variant’s overall impact on splicing, predictions from the splice junction, splice site, and splice site usage heads are integrated. Splice site and usage scores inherently range from 0 to 1. Splice junction scores, representing absolute log-fold changes, predominantly exhibit values up to approximately 5 in typical scenarios. Therefore, to ensure comparable contributions from each component, the splice junction scores are first normalized by dividing by 5. The final aggregated splicing score is then the sum of this normalized junction score and the original splice site and usage scores. 

## _**Calibration Methodology**_ 

To make raw variant scores more interpretable and comparable across different assays and genomic contexts, we implemented an empirical quantile calibration procedure against a background set of common genetic variants. This variant set comprised 348,126 common human SNPs from chromosome 22 with MAF>0.01 in any of gnomAD’s ancestral groups (gnomAD v3). We used this set of variants 

43 

to estimate a background score distribution for each variant scorer and track. We can then derive a ‘quantile score’ for any arbitrary variant (using the procedure below), representing its percentile rank (or signed percentile rank) within the distribution of scores from common variants for a given scorer and track. This provides a measure of predicted impact that is standardized to the same scale across variant scorers and tracks. We used common variants as they are more likely to be depleted for high-impact variants compared to random genomic variants, and are less likely to be biased to a particular use-case or modality. 

The calibration process was as follows: 

1. _Raw score generation:_ The full set of 19 recommended AlphaGenome variant scorers was run on these 348,126 background variants to generate their raw effect scores. 

2. _Quantile computation:_ For each unique combination of scorer and output track (e.g., a specific epigenetic mark in a particular cell type), empirical quantile probabilities were computed from the distribution of raw scores. This was achieved by stratifying the raw scores into 1,000 bins. To enhance precision at the extremities of the score distributions (i.e., for very strong or very weak predicted effects), the spacing of these bins was determined using a sigmoid function. 

3. _Handling of invalid scores:_ Any Not-a-Number (NaN) scores were ignored during this process. NaN scores arise in scenarios such as when a gene-based scorer is applied to a variant outside of any relevant gene mask (e.g., a splicing scorer applied outside of a gene mask, such as for an intergenic variant) or when predictions are made for genes on the incorrect strand relative to the scorer’s expectation. 

4. _Minimum thresholding:_ Quantile probabilities were thresholded at 1 _×_ 10 _[−]_[5] (e.g., values below this were floored to this minimum) to mitigate the impact of extreme outliers, and due to the number of variants in the background set, _𝑂_ (1 _𝑒_ 5). 

5. _Adjustment for signed scores:_ For signed variant scores (which indicate effect direction like upregulation or down-regulation), their [0,1] quantile probabilities – derived directly from the rank order of the original signed raw scores – are linearly transformed to a [-1,1] range. This rescaling ensures the calibrated score reflects the original directionality: for instance, the 0th percentile (representing the most negative raw scores) maps to -1, the 50th percentile (raw scores around zero) to 0, and the 100th percentile (most positive raw scores) to +1. 

6. _Tie-breaking:_ Occasionally, multiple background variants yielded identical raw scores, such that the same score would map to multiple quantiles. To enforce unique ranks, a tie-breaking procedure was applied: variants in a tied group were randomly (with uniform distribution) assigned a distinct quantile score, spanning the percentile range they collectively occupy. 

## **In Silico** _**Mutagenesis (ISM) for Contribution Scores**_ 

To interpret which nucleotides in a sequence of interest contribute most to AlphaGenome’s predictions for a specific genomic feature, we employed an _in silico mutagenesis_ (ISM) approach. This method estimates a contribution score for each position in the sequence. 

The procedure is as follows: 

1. _Systematic single nucleotide variant (SNV) generation:_ For each position within the _𝐿_ -length input sequence, all three possible alternative nucleotide substitutions are generated. This creates a comprehensive set of SNVs covering every possible single base change from the original sequence. 

2. _Variant scoring:_ Each of these generated SNVs is then scored using a chosen AlphaGenome variant scorer (as described in the Variant Scoring section) to obtain a single scalar value representing the predicted impact of that specific mutation on a particular model output (e.g., an epigenomic track or gene expression value in a specific cell type). 

3. _Construction of an effect matrix:_ The resulting scalar scores for the three alternative mutations at each position are organized into an _𝐿 ×_ 4 matrix, where _𝐿_ is the sequence length and the 4 

44 

columns correspond to the four possible nucleotides (A, C, G, T). For each position, the entries for the three alternative (mutant) nucleotides are populated with their respective variant scores, while the entry for the original reference nucleotide at that position has a score of 0 (as it represents the baseline against which mutations are compared). 

4. _Mean-centering:_ To normalize these effects, for each position _𝑖_ in the sequence, the mean of the three variant scores (i.e., the scores associated with mutating the original base to its three alternatives) is calculated. This mean is then subtracted from all four entries (A, C, G, T) in the matrix at that position _𝑖_ . Consequently, after this step, the matrix entry corresponding to the original reference base at position _𝑖_ now holds the value 0 _−_ mean_of_alternative_scores. 

5. _Computing the final contribution scores_ . The final contribution score for each nucleotide in the original input sequence is then taken directly from this mean-centered _𝐿 ×_ 4 matrix by selecting the value that corresponds to the actual reference base at that position. These _𝐿_ resulting scores (one per position) represent the influence of each reference base relative to the average of its alternatives and are typically visualized as a contribution score track or “saliency map”. 

These per-position contribution scores are then visualized as sequence logos, where the height of each letter in the original reference sequence is scaled by its calculated contribution score. The value thus obtained for each position quantifies the specific contribution of the reference base to the predicted outcome, relative to the average effect of substituting it with alternative nucleotides. 

Signed values are meaningful for two-sided scorers. For variant scorers producing strictly nonnegative scores, we always report non-negative values corresponding to the mean of alternative scores. 

**Comparative ISM for Variant Effect Interpretation** Furthermore, to specifically investigate how a genetic variant might alter local sequence motifs, this ISM procedure is applied independently to both the reference (REF) sequence and the sequence containing the alternative (ALT) allele. The resulting REF and ALT contribution score profiles (as sequence logos) are then compared. This comparison is powerful because the single nucleotide change in the ALT sequence can alter the model’s interpretation of the entire local region, not just the mutated base itself. This comparative approach is particularly useful for identifying if a variant potentially disrupts an existing regulatory motif present in the REF sequence or, conversely, creates a novel motif in the ALT sequence. 

## _**Test-time augmentation**_ 

A test-time augmentation (TTA) strategy involving strand averaging was employed when evaluating performance on variant and unaggregated track evaluations. Predictions were generated for both the forward DNA sequence and its reverse complement. For track evaluations, performance metrics were computed on the average of the two predictions. For variant evaluations, variant effect scores were computed independently based on each stranded prediction, and the final reported score for a variant was the average of these two. This approach generally improved the performance metrics observed for non-distilled models, but did not consistently enhance the performance of AlphaGenome’s distilled model evaluations. 

## _**Chromosome Splits for Variant Benchmarks**_ 

For zero-shot evaluations, each variant was assigned to either the validation or test set, according to the following chromosome split: variants in chromosomes 1, 2, 4, 5, 7, 8, 10, 11, 13, 14, 15, 17, 20, 22, X were used as the validation set to inform model design and for variant scoring strategy development, whereas variants in chromosomes 3, 6, 9, 12, 16, 18, 19, 21 were used as the test set, on which all final performance metrics are reported. 

For supervised evaluations, we used the following split: chromosomes 1, 4, 7, 8, 10, 13, 15 were 

45 

used as the training set, chromosomes 2, 5, 11, 14, 17, 20, 22, X as the validation set, and chromosomes 3, 6, 9, 12, 16, 18, 19, 21 as the test set. Supervised models were developed on the basis of the training and validation set, with final performance metrics reported on the test set. 

## _**Splicing Variant Benchmarks**_ 

To assess AlphaGenome’s ability to predict the functional consequences of variants on splicing, we utilized several curated datasets and benchmarks, each focusing on different aspects of splicing regulation. Different models were evaluated on these benchmarks using suitable variant scorers corresponding to their supported output types. AlphaGenome was evaluated using composite splicing scores and splice junction scores. Borzoi was evaluated using RNA-seq scores computed as the maximum absolute difference in normalized coverage across the gene span, as in the original study[3] . SpliceAI was evaluated using splice site prediction scores. DeltaSplice and Pangolin were evaluated using splice site usage scores. 

**1. Splicing Quantitative Trait Loci (sQTLs)** Splicing QTLs (sQTLs) are genetic variants that influence gene splicing, often by altering isoform abundance. We utilized a curated dataset previously developed for the Borzoi model based on the eQTL catalogue[3][,][87] . This dataset comprises 21,514 fine-mapped causal sQTLs and tissue pairs (positive examples) and 21,514 carefully selected distance-matched non-sQTL variants and tissue pairs (negative controls) across 49 GTEx tissues. 

The task was to distinguish between these causal sQTLs and the matched negative controls, evaluated using auPRC per tissue. 

**2. ClinVar Variants** ClinVar variants were downloaded from ClinVar ftp portal ( `https://ftp.ncbi. nlm.nih.gov/pub/clinvar/vcf_GRCh38/` , release date 20250323). Only variants that meet the following criteria were considered: 

1. Annotated as one of ‘Pathogenic’, ‘Likely_Pathogenic’, ‘Benign’, ‘Likely_Benign’. 

2. Has at least one review star. 

3. In autosome 

4. Annotated either intronic, synonymous, or missense 

All ‘Pathogenic’, ‘Likely_Pathogenic’ variants are labelled as 1 and all ‘Benign’ and ‘Likely_Benign’ variants are labelled as 0. ClinVar variants are divided into three categories based on molecular consequences from the ClinVar VCF file and distance to the nearest splice site: 

1. _Deep intronic and deep synonymous_ : variants annotated as ‘intronic’ and >6 bp from the closest splice site, or variants annotated as ‘synonymous’ and >3 bp from the closest splice site. Since the majority of intronic and and synonymous variants are benign, a further sampling step was performance for ‘clinvar_splicing’. For each pathogenic/likely_pathogenic variant, up to 100 benign/likely_benign were sampled randomly. All benign/likely_benign were sampled for the gene if the negative variant is less than 100 fold of the positive variant. 1,628 positive and 95,269 negative variants are in this category. 

2. _Missense variant_ : all variants annotated as ‘missense’ and are predicted by AlphaMissense as ‘Likely Benign’. 5,108 positive and 100,031 negative variants are in this category. 

3. _Splice site region_ : intronic, synonymous, and missense variants that are less than 3 bp from splice sites for exonic variants or less than 6 bp from splice sites for intronic variants. 7,155 positive and 47,354 negative variants are in this category. 

46 

**3. Splicing Outliers from GTEx** Splicing outliers junctions are characterized by highly aberrant splicing patterns (e.g., exon skipping, intron retention, or cryptic splice site usage). Aberrant spliced splicing outliers and the associated rare variants were derived from GTEx RNA-seq data following the description in the AbSplice study[29] . Specifically, splicing outliers were detected with the FRASER 2.0[88] and DROP pipeline (version 1.3.3)[89] . Variant allele frequency was derived from GnomAD release 4.0 (accessed February 2024)[90] . Only GTEx variants with minor allele frequency less than 0.1% and that are present in at most two individuals are considered. Splicing outlier junctions are paired with rare GTEx variants matching the individual and require that the rare variant is at most 250 bp from the aberrant splice junction. We refer to the AbSplice study[29] for more detailed data processing steps. This comprehensive dataset includes over 1 million rare variants of which 5,819 are splicing outliers in one or more GTEx human tissues, annotated for their potential to cause tissue-specific aberrant splicing. 

On this benchmark, AlphaGenome was evaluated in two ways on the same test subset of variants: 

- _Zero-shot evaluation:_ Directly using AlphaGenome aggregated splicing scores and splice junction scores. 

- _Supervised evaluation:_ Training an Explainable Boosting Classifier model (from the InterpretML python package[91] ) and evaluating on the held-out test subset of variants. Features for this classifier included splicing-related variant scores derived from AlphaGenome (scores from splice site, splice site usage, and splice junction predictions, as well as RNA-seq scores computed as the maximum absolute difference in normalized coverage across the gene span[3] ). An additional binary feature, indicating whether a splice site is expressed in a given tissue (using a cutoff of 10 reads for the median number of split reads sharing the splice site from GTEx RNA-seq samples), was also included. As baseline, we used the AbSplice ensemble model[29] re-trained and evaluated on the same dataset split as AlphaGenome. 

The metric used was auPRC across all GTEx tissues, computed by assigning a tissue to each rare variant: positive variants were mapped to their corresponding GTEx tissue, while negative variants were randomly assigned a tissue according to the positive variants’ tissue distribution. 

**4. MFASS (Massively Parallel Assay of Splicing Sequences)** To evaluate predictions against highthroughput experimental measurements of splicing, we used data from the MFASS study[28] , a massively parallel reporter assay that tested the exon skipping effects of 27,733 ExAC single nucleotide variants (SNVs) spanning or adjacent to 2,339 exons. Data processing for the MFASS dataset followed the pipeline detailed in the MMSplice paper’s code repository ( `https://github.com/gagneurlab/MMSplice_ paper/blob/master/code/Figure2/MFASS.ipynb` ). 

Model performance was assessed using auPRC for predicting whether a variant is a “splice disrupting variant” (SDV) or not. SDVs were defined in the MFASS study as variants that change the exon inclusion index by at least 0.5. Variants with mislabelled strand information were removed. The final dataset has 1,040 positive splice disrupting variants and 26,464 negative variants. 

To score MFASS variants, we found that using predicted splice site logits instead of probabilities improved the performance of all models, therefore logits are used to score variants in this benchmark instead of probabilities as in other benchmarks. MFASS measures exon inclusion index. To score MFASS variants, the mean predicted splice site probability and splice site usage differences at the donor and acceptor of the target exon are used to score variants. To score variants with the splice junction head, we compute the predicted junction score differences for all junctions using the donor or acceptor of the target exon, take the max absolute difference for donor and acceptor separately and then take the sum. The aggregate splicing score sums the scores from splice sites, SSU, and splice junctions. Scores across tissues are averaged. 

47 

## _**Expression Quantitative Trait Loci (eQTL) Variants**_ 

To evaluate AlphaGenome’s ability to predict the impact of variants on gene expression regulation, we built upon eQTL benchmarks established by Borzoi[3] . 

**1. eQTL Dataset Preparation** For SNP eQTL evaluations we use a dataset of eQTLs from GTEx v8[23] , fine-mapped using the SuSiE method[33] . Variants with a posterior inclusion probability (PIP) _≥_ 0.9 are labeled as causal, while those with PIP < 0.01 are deemed noncausal. For all reported metrics and counts of eQTLs we used variants only in the ‘test’ set chromosomes (see ‘Chromosome splits for variant benchmarks’ above), which correspond to approximately one third of the fine-mapped variants. 

For Indel eQTL evaluations we downloaded the reprocessed and SuSiE fine-mapped GTEx data provided via the EMBL-EBI eQTL catalogue[92] . We filtered this data down to non-SNV variants with PIP _≥_ 0.9. We excluded variant-gene pairs where the eGene was not annotated in the GTF used throughout our analyses (Gencode V46). The resulting set contains 2645 indel eQTL (variant/gene/tissue triplets), 1535 of which are deletions. 

**2. Variant Effect Scoring for eQTLs** For all zero-shot eQTL evaluations we used the gene-specific RNA-seq scorer, using the ALT and REF alleles as specified for each eQTL in a given evaluation dataset, regardless of whether this REF allele corresponds to the reference genome used. This scorer summarizes the impact of the ALT allele compared to the REF allele by aggregating log fold change in predicted RNA-seq counts over a gene’s exons (Fig. 4a; Methods). We use the score for the GTEx tissue and gene corresponding to each eQTL in the evaluation dataset. For simplicity, we applied the same scoring strategy to Borzoi’s RNA-seq predictions (we note that this yielded very similar results to the author’s published best scoring method for eQTLs). For GTEx tissues unavailable in Borzoi outputs, we averaged the scores corresponding to other tissues belonging to the same broad category, as defined by Borzoi[3] (e.g. for ‘Brain (Hippocampus)’ we used the average of scores from other brain tissues available in Borzoi outputs). For Enformer, a linear layer was fitted to predict the GTEx expression counts at TSSs from the output predicting on Enformer’s training intervals. Scores were calculated by aggregating the log fold change in predicted RNA-seq counts over a gene’s annotated transcription start site, following the variant scoring strategy as previously published (with the primary adaptation being that input sequences consistently centered the variant, in line with AlphaGenome’s standard variant input preparation). 

**3. Prediction of eQTL Effect Size (Coefficient)** To assess the model’s ability to predict the magnitude of the effect of known causal variants, we evaluate its performance at predicting an eQTL’s effect size (SuSiE ‘beta posterior’). This value need not be in the same scale as the predicted effect size, but we expect the ranks and sign to be consistent. Thus, for each GTEx tissue, we compute the Spearman correlation between the predicted variant scores and observed effect size across all variant/gene pairs. We report this Spearman _𝜌_ value averaged across all tissues, weighted by the number of eQTLs in each tissue. For this evaluation we used causal eQTLs as described above, consisting of n=17,675 unique variant/gene/tissue combinations, which comprises 6,626 unique variant/gene pairs, and 6,208 unique variants. 

**4. Prediction of eQTL Effect Direction (Sign)** We evaluate the ability of the model to predict whether a causal variant will have a positive or negative effect on gene expression in their causal gene and tissue. An eQTL is designated as “positive” if its beta posterior is _≥_ 0 (n=9,759) and “negative” if beta posterior is < 0 (n=7,916). For each tissue, we compute the auROC for the predicted values against the binary sign labels, and report the average auROC across tissues, weighted by the number of eQTLs in each tissue. 

48 

**5. Zero-Shot eQTL Causality Prediction** We evaluated the model’s zero-shot ability to differentiate causal from non-causal eQTLs using the same eQTL causality dataset as Borzoi[3] (described above), with one adjustment to account for a distance-to-TSS bias in the original dataset (Extended Data Fig. 5b). Specifically, we computed the log of the absolute distance (bp) between the eQTL variant and the TSS of its target gene (using the median TSS across all transcripts of that gene in the GENCODE V46 GTF). We then divided the range of distances into 10 equal-width bins, and within each bin, randomly downsampled the variant/gene/tissue tuples belonging to the non-causal class to match the number in the causal class. This resulted in 21,342 variant/gene/tissue tuples in the test set, with a class balance of exactly 50%. We measured model performance at distinguishing causal from non-causal eQTLs using the auROC metric, averaged across GTex tissues weighted by the fraction of eQTLs in each tissue. We also evaluated distance-to-TSS as a predictor using the same metric, and confirmed that it was no longer predictive in the distance-balanced causality dataset. 

**6. Supervised eQTL Causality Prediction** In order to leverage AlphaGenome’s multimodal predictions (not just RNA-seq) to differentiate causal from non-causal eQTLs, we trained a random forest model using the absolute values of the variant scores from multiple modalities as features (‘Causality (RF)’). We used the same dataset and metric as for zero-shot eQTL causality evaluation (see above), but used a 5-fold cross-validation approach to train and evaluate the random forest. Specifically, we trained a random forest model for each fold only using eQTLs within chromosomes _not_ in the test set. We then evaluated the supervised model by making predictions using these trained models for the eQTLs in the held-out test set, and calculated the mean auROC across the 5 folds. 

We used the following sets of features, each trained and evaluated separately. For a full list, see the results reported in Extended Data Fig. 5e: 

- For AlphaGenome, the features consisted of a comprehensive set of variant scores derived from all its output modalities, using the scorer configurations described in the “Variant Scoring” section. For gene-specific variant scorers we used the score corresponding to an eQTL’s target gene. 

- For Borzoi, features were generated using its published gene-agnostic variant scoring strategy[3] , i.e. the L2 norm of log1p-transformed differences computed over a 524,288 bp window across all track outputs. For RNA-seq we used the same scorer as for AlphaGenome. 

The Random Forest classifier was implemented using Scikit-learn’s `RandomForestClassifier` (version 1.0.2)[93] , with a `max_depth` of 5 and default values for other hyperparameters. 

**7. Stratification of eQTLs by Functional Annotation** To investigate the influence of functional context on model performance (Extended Data Fig. 5c), we categorized variants based on their overlap with known functional annotations, including: 

- Locations of 15 ChromHMM-derived chromatin states (like enhancers and repressed polycomb regions) from ROADMAP Epigenomics[23][,][94] . 

- Locations of candidate _cis_ regulatory elements (enhancers, promoters, and CTCF-bound regions) from ENCODE[63][,][95] . 

- Locations of enhancers in 5 cell types from the activity-by-contact (ABC) method[96] and enhancers and promoters (tissue-aggregated) from the updated ABC paper[97] . 

- Variant effect prediction annotation from Ensembl’s VEP[98] for variants with a minor allele frequency (MAF) _≥_ 0.01. 

- Gene-level features on expression levels and tissue-specificity of gene expression derived from GTEx. 

- We also derive GTF-based features such as whether the variant is in an intron, whether the target gene is protein-coding or a lncRNA etc. from a GTF. 

49 

## _**Measuring Sign Prediction Coverage of GWAS**_ 

To evaluate AlphaGenome’s ability to predict the direction of effect for variants underlying GWAS signals, we developed a pipeline involving curation of GWAS credible sets, derivation of predicted effect signs, calibration against eQTLs, and stratified analysis. 

**1. Curation of GWAS Credible Sets** We accessed GWAS data from Open Targets (data release 22_09, sourced from `bigquery-public-data.open_targets_genetics` ). Starting with the Open Targets _variant_disease_credset_ table, we first retained only GWAS studies. Subsequently, we selected credible sets exhibiting robust association signals, defined by having at least one variant with genomewide significant marginal and conditional p-values (marginal _𝑃<_ 5 _×_ 10 _[−]_[8] and conditional _𝑃<_ 5 _×_ 10 _[−]_[8] ), and where the sum of Posterior Inclusion Probabilities (PIPs) for all variants within the set was 1. 

To ensure the independence of these signals, we resolved instances of colocalizing signals (identified through Open Targets’ colocalization analysis across studies) by selecting the credible set from the GWAS study that reported the largest number of associated loci genome-wide, using the `num_assoc_loci` field in the Open Targets _studies_ table. If credible sets still shared the same lead variant after this step, we prioritized the study where the shared lead variant had the highest PIP, a step that excluded approximately 1,400 credible sets. Finally, we excluded credible sets from any GWAS study (n=73) that were not available in Open Targets’ _locus2gene_ table. This curation process yielded 18,537 distinct credible sets from 2,476 unique GWAS studies, encompassing 581,248 unique variants. 

**2. Deriving a Predicted Effect Sign for GWAS Loci** To hypothesize the direction of effect for the causal variant underlying a GWAS signal (i.e., a credible set) on its putative causal gene, we utilized AlphaGenome’s RNA-seq variant scores. These scores provide predictions for all proximal genes across numerous GTEx tissues, which is advantageous for subsequent calibration using eQTLs. The putative causal gene for each credible set was assigned using Open Targets’ _locus2gene_ table, selecting the gene with the highest `y_proba_full_model` score. 

We first ensure that all variants in the credible set are aligned with respect to sign. That is, the GWASsigned AlphaGenome score for a variant and gene, _𝑆_[ˆ] _𝑣𝑔_ , is the AlphaGenome score ( _𝑆𝑣𝑔_ ) flipped such that it is aligned with respect to the risk allele (or trait-increasing allele) for a given binary (quantitative) phenotype, p. For example, if the alternative allele is associated with _decreased_ risk of diabetes, we flip the sign of the score. This ensures that variants within the same credible set are always oriented such that their sign is with respect to the risk (or trait-increasing) allele. 

**==> picture [103 x 15] intentionally omitted <==**

Since typically the causal tissue(s) is unknown for a GWAS, we define the AlphaGenome score _𝑆_[ˆ] _𝑣𝑔_ as the one with the largest absolute value across tracks corresponding to GTEx tissues. 

Given that the true causal variant within a GWAS credible set is also usually unknown, we applied several strategies to derive a single, representative AlphaGenome score (SCG) per credible set (C) and its putative causal gene (G): 

- _PIP-weighted average:_ A credible set provides a discrete probability distribution over multiple candidate variants, assuming it contains a single causal variant. We can estimate the expected value of the score for the causal variant (and a given gene), by integrating over the uncertainty about which variant is causal using the law of total expectation: 

ˆ ˆ _𝑆𝐶𝐺_ = E[ ˆ _𝑆𝐶𝐺 | 𝐺_ = _𝑔_ ] = ∑︁ E[ _𝑆_[ˆ] _𝐶𝐺 | 𝐶_ = _𝑣, 𝐺_ = _𝑔_ ] _𝑃_ ( _𝐶_ = _𝑣_ ) = ∑︁ _𝑆𝑣𝑔𝑃_ ( _𝐶_ = _𝑣_ ) _𝑣 𝑣_ 

50 

- We can estimate _𝑃_ ( _𝐶_ = _𝑣_ ) by using the PIP for each variant in a 99% credible set, normalized to sum to one. 

- _PIP-max:_ We use the AlphaGenome score corresponding to the variant with the largest PIP in a credible set, thus assuming that the largest PIP is the causal variant. 

- _Any-variant max effect:_ We use the variant with the largest absolute AlphaGenome score in the credible set. This approach assumes that variants with large AlphaGenome scores are more likely to be the causal variant for the GWAS trait. 

This analysis relies on the following simplifying assumptions: 

- The putative causal gene identified by Open Targets’ predictive model is correct. 

- The (unknown) GWAS causal variant exerts its phenotypic effect primarily through changes in the expression of this putative causal gene, detectable within one of the GTEx tissues or cell types for which AlphaGenome provides predictions. 

**3. Calibrating to a specific sign accuracy** Many credible sets may have an AlphaGenome score that is non-zero. However, some of these may be close to zero, and not be predicting the sign reliably. We can use known expression-modulating variants (eQTLs) to pick a score threshold, _𝑇𝑘_ , that yields a particular accuracy (e.g. _𝑘_ = 80%) for predicting the correct sign. We can then ask how many GWAS credible sets (and their corresponding putative causal genes) have an absolute score greater than a threshold, _𝑇𝑘_ . To determine _𝑇𝑘_ we used the same set of fine-mapped eQTLs as in the ‘eQTL Sign’ evaluation, where we have AlphaGenome scores and strong evidence (PIP>0.9) that the variants are causal (for gene expression) in a given gene, as well as their observed direction of effect, with one change to account for the uncertainty in the causal tissue in the GWAS setting. That is, for a given variant/gene pair in the evaluation dataset, we define the ground truth sign as the sign of the tissue with the largest maximum absolute observed effect size, but we use the sign of the tissue with the largest maximum AlphaGenome score across _all_ GTEx tissues in order to calculate accuracy. In Fig. 4h the calibrated score thresholds used for 80% (90%) accuracy are _𝑇_ 80 = 0 _._ 015 ( _𝑇_ 90 = 0 _._ 107). 

**4. Identification of eQTL-Colocalizing GWAS Loci** We identified GWAS credible sets likely sharing a causal variant with an eQTL by utilizing Open Targets’ colocalization data ( _variant_disease_coloc_ table). Credible sets demonstrating a COLOC[35] posterior probability of a shared causal variant (H4) greater than 0.95 were classified as colocalizing. Out of the 18,537 curated GWAS credible sets, 3,132 (17%) satisfied this colocalization criterion. 

**5. Stratification of GWAS Loci for Analysis** To explore how sign prediction coverage by AlphaGenome and eQTL colocalization varied with the characteristics of GWAS signals, credible sets were stratified based on the following criteria: • _Single-variant credible sets:_ These are sets that contain only one variant, thereby having little to no ambiguity regarding the identity of the potential causal variant. 

- _Minor Allele Frequency (MAF):_ Credible sets were categorized by the PIP-weighted average MAF of their constituent variants. Sets falling into the lowest quintile of these weighted average MAFs were labeled ‘small MAF,’ and those in the highest quintile were labeled ‘large MAF.’ MAF values for Non-Finnish Europeans were used, as supplied in the Open Targets’ _variants_ table (originally sourced from gnomAD). 

- _GWAS effect size_ : A similar quintile-based categorization was applied using the PIP-weighted average of the absolute value of each variant’s estimated GWAS effect size (beta coefficient, from the _tag_beta_ column in the Open Targets credible set table), defining ‘small effect size’ and ‘large effect size’ subsets. 

51 

- _High Causal Gene Probability:_ Credible sets where the putative causal gene – as assigned by Open Targets’ predictive causal gene model (detailed in their _locus2gene_ table) – had an estimated probability ( `y_proba_full_model` column) greater than 0.8. 

## _**Polyadenylation variants**_ 

We evaluate the model’s ability to predict the effects of polyadenylation-altering variants using the tissuepooled paQTL variant set from Borzoi, which contains fine-mapped 3’ QTLs from the eQTL Catalog[87] . For all paQTL metrics, we used variants only in the ‘test’ set chromosomes (see ‘Chromosome splits for variant benchmarks’ above). We follow Borzoi paQTL processing steps to generate a dataset of causal paQTLs (n=613) that affect mRNA isoform abundance by altering polyadenylation (pA) site usage, together with a negative set (n=1950) controlled for distance to the nearest 3’ cleavage site and for similar expression levels. We applied Borzoi’s approach to calculating AUPRC by performing 100 permutations of randomly matching each positive SNP to one of multiple potential negative SNP matches and calculating the AUPRC. We then average AUPRC performance across all permutations to get our final metric. SNPs that are not scored because they do not have > 80% of PAS within the input interval or only have one PAS site are imputed as 0 scores for metric calculations. 

Following Borzoi’s methodology, we score paQTLs by comparing predicted RNA-seq coverage between the reference and alternative alleles at 3’ cleavage sites i.e. polyadenylation signals (PASs). The scoring approach quantifies the log fold change in expression between the set of proximal PASs vs. the set of distal PASs, where the sets of proximal and distal PASs are the PASs upstream or downstream a given 3’ cleavage site respectively. For each gene within the input window, and for both REF and ALT predictions: 

1. Each PASs is extended with 400 bp of upstream context. 

2. Predicted RNA-seq coverage is summed spatially to produce a single aggregated value per PASs per RNA-seq track. 

3. For each possible split of PASs into proximal and distal sets, we compute the absolute log fold change: _|_ log(ALT _/_ REF) _|_ . 

4. The maximum value over all possible splits is taken for each track, producing one score per track. 

5. The average score across tracks is then used as the final score for metric calculations. 

## _**Chromatin accessibility variants & bQTLs**_ 

We sourced the following chromatin accessibility variants - DNase-seq quantitative trait loci (dsQTLs) and chromatin accessibility QTL (caQTL) - evaluations from ChromBPNet paper. 

We evaluate the models on their ability to distinguish causal versus non-causal variants, and the effect size of causal variants, on the following datasets: 

- _dsQTL Yoruba_ . Yoruba African ancestry dsQTLs from 70 lymphoblastoid cell-lines (LCLs). 

- _caQTL European._ European ancestry caQTLs from ATAC-seq profiling in ~100 LCLs. 

- _caQTL African._ Representing African ancestry of six ancestry subgroups caQTLs from ATAC-seq profiling in ~100 LCLs. 

As per ChromBPNet, we further evaluate the models on their ability to predict the reported effect size of significant caQTLs in 2 specific cell types _microglia_ and _coronary smooth muscle cells (SMCs)_ by indexing into closest matching tracks. We also evaluate the model on their ability to predict binding QTL (bQTL) variants for the SPI1 pioneer TF identified from 60 Yoruban LCLs by indexing into SPI1 ChIP-seq tracks for Borzoi and AlphaGenome. 

52 

Although ChromBPNet trained specialized cell type-specific models for these tissues, we evaluate AlphaGenome and Borzoi zero-shot on these tasks by indexing into the closest matching tracks. As with all variant evals, we assign a VALID/TEST chromosome split and only report the TEST numbers. 

- _Cell type matching for GM12878._ For the Yoruba dsQTL, European caQTL, and African caQTL tasks (causality and effect size prediction), these variants are from LCLs. The ChromBPNet model was trained on a single reference LCL (GM12878). We zero-shot extract AlphaGenome GM12878 predictions. AlphaGenome contains GM12878 predictions for both ATAC and DNase outputs, and we find that DNase GM12878 predictions perform slightly better. For Borzoi, GM12878 was only available for DNase, there are 2 tracks and we take the mean of these. We use the same recommended scorer for both (center mask, width=501, aggregation DIFF_LOG2_SUM which is LFC). 

- _Cell type matching for microglia_ . On the validation set, we examined which AlphaGenome tracks performed best for predicting microglia caQTL effect sizes and found that it was Microglia ATAC for Borzoi (kai182) and suppressor macrophage DNase (CL:0000862) for AlphaGenome (microglia are a type of macrophage). We then used these columns for predictions on the test set. 

- _Cell type matching for coronary smooth muscle cells_ . Similarly, we found that AlphaGenome’s “Left cardiac atrium” (UBERON:0002079) ATAC track and Borzoi’s “Vascular Smooth Muscle 2” (kai222) ATAC track performed best on the validation set. 

- _Cell type matching for SPI1 bQTL tasks._ For AlphaGenome, we use ChIP-seq predictions for the SPI1 TF in GM12878 (EFO:0002784). Borzoi did not have SPI1 GM12878 ChIP-seq, the closest match was SPI1 GM12891. 

## _**Prioritization of Trait-Associated GWAS Variants**_ 

To assess AlphaGenome’s ability to prioritize functional variants from GWAS, we first curated a benchmark dataset using credible set data from Open Targets[99] (sourced from `bigquery-public-data.open_ targets_genetics` , release 22_09). This initial dataset contains variants statistically associated with a wide range of diseases and complex traits such as height and BMI. We applied stringent filtering to retain only high-confidence credible sets, requiring that at least one variant within each set demonstrated genome-wide significance for both marginal and conditional associations (marginal ‘tag_pval’ _𝑃<_ 5 _×_ 10 _[−]_[8] and conditional ‘tag_pval_cond’ _𝑃<_ 5 _×_ 10 _[−]_[8] ), and that the sum of Posterior Inclusion Probabilities (PIPs) for variants within any given set did not exceed 1. 

To focus on potentially non-coding regulatory variants, we then excluded variants whose most severe consequence, as annotated by the Ensembl Variant Effect Predictor (VEP)[98] , fell into protein-altering categories. T excluded categories comprised: ‘missense_variant’, ‘frameshift_variant’, ‘stop_gained’, ‘inframe_deletion’, ‘inframe_insertion’, ‘start_lost’, ‘stop_lost’, ‘coding_sequence_variant’, and ‘protein_altering_variant’. Following this, variants were deduplicated by selecting their maximum PIP value across all associated phenotypes. For the benchmark, variants with a final PIP _≥_ 0 _._ 9 were labeled as ‘causal’ (positive examples), while those with PIP _<_ 0 _._ 01 were labeled as ‘non-causal’ (negative examples). This dataset was subsequently rebalanced at the variant ID level to achieve an equal 50/50 ratio of causal to non-causal variants. 

Given that GWAS variants can influence phenotypes through diverse molecular mechanisms affecting multiple genomic features, we trained a Random Forest (RF) classifier to integrate information from model-derived variant scores across modalities. This allowed us to evaluate the collective power of these scores in distinguishing causal from non-causal GWAS variants. The RF models were trained and evaluated using a 5-fold cross-validation scheme on the curated GWAS variant dataset, with average auROC performance reported. Input features were as follows: 

- For AlphaGenome, the features input to the classifier consisted of a comprehensive set of variant 

53 

scores derived from all its output modalities, using scorer configurations previously optimized on modality-specific evaluations (see Variant Scoring section). 

- For Borzoi, features were generated using its published gene-agnostic variant scoring strategy[3] , which involves calculating the L2 norm of log1p-transformed differences over a 524,288 bp window across all its track outputs. 

In all cases we used the absolute values of scores for this task. The Random Forest classifier was implemented using the `RandomForestClassifier` function from Scikit-learn (version 1.0.2)[93] , with the `max_depth` parameter set to 5 and other hyperparameters kept at their default values without further optimization. Note that this benchmark does not use the chromosome split described previously, as we did not use it to optimize our variant scorers. 

The features used for the ‘baseline’ analysis were derived from publicly-available sources. We used the same set of features as listed in _eQTL functional segmentation_ , except for those related to a specific gene (last to bullets). 

## _**TraitGym**_ 

To train and evaluate models using a random forest on the Traitgym complex variant benchmark, we followed the same approach as above. 

To evaluate the ability of sequence-to-function models to predict trait-affecting variants (mendelian and complex) in a zero-shot fashion, we followed Benegas et al[47] . Specifically, for each track predicted by a model, we first computed the predicted log-fold change in activity per position (or bin) due to the variant and then calculated the L2 norm across the sequence. For simplicity, we excluded tracks which were not easily amenable to this score, either due to their sparsity (splice-site location and usage) or because they involved an additional dimension (contact maps and splice junctions). As a result, Borzoi and AlphaGenome have access to the same modalities in this evaluation. As in Benegas et al., we averaged effect predictions from the forward and reverse strand sequence for all models (see ‘Test-time augmentation’). 

To aggregate variant scores across modalities, Benegas et al. applied another L2 norm along the track dimension. However, the models we analyzed differ in the number of tracks they predict, how these tracks are scaled and at which resolution they are predicted. Therefore, a single aggregation strategy may not perform well for all tested models. To account for this possibility, we evaluated each model under three different aggregations (L2, mean and max) and took the respective best. We found that AlphaGenome always performed best when taking the max across tracks. For mendelian traits, the max across tracks also performed best for Enformer and the Borzoi ensemble, but not for Borzoi _fold-0_ , which exhibited a slight boost from using the L2. For complex traits, both Borzoi and Enformer performed best under the L2 norm. Note that this benchmark does not use the chromosome split described previously, as we did not use it to optimize our variant scorers. 

## _**Enhancer-gene linking**_ 

Our evaluations are based on the dataset of CRISPRi-validated enhancer-gene pairs assembled in the ENCODE-rE2G study[17] . We followed the authors’ approach of filtering for genes present in their annotations, resulting in 471 positives and 10356 pairs in total. We needed to also drop 3 additional element-gene pairs whose gene ids were not present in our annotation file (GENCODE v46), resulting in a final dataset of 471 positives and 10353 examples in total. 

**Zero-shot evaluation** Each element-gene pair was scored using an established input gradient scoring method, derived from K562 RNA-seq data as previously described[3] , to directly assess sequence 

54 

importance. That is, we centered the reference input sequence on the target gene midpoint and computed gradients with respect to the input. The scalar used for gradient computation was the average predicted gene expression (log sum across exons) across K562 tracks. We then computed each elementgene pair score by taking a weighted average of absolute input gradient contribution scores in the local window centered at the element. A Gaussian kernel was used to compute the weighted average, with window size 2400 and standard deviation 300. Element-gene pair scores were normalized by dividing by the mean absolute input gradient across the input sequence, to account for genes being expressed at different levels. Putative enhancers falling outside a model’s input context window (i.e. too far from the target gene) were imputed with zero scores. 

The above strategy was applied to AlphaGenome and Borzoi-ensemble models. We benchmarked the models by comparing the area under the Precision-Recall curve for selected TSS distance bins, borrowing the ones reported in the ENCODE-rE2G paper. We used the TSS annotations provided by ENCODE-rE2G for binning the elements. As simple baselines, we have included random predictions and the inverse distance to TSS. 

Complementing this, we also scored enhancer-gene pairs using our variant scorers by permuting the 2kb interval centered on the enhancer element 10 times and taking the mean effect on a specified track as the score (Extended Data Fig. 7a). 

**Supervised evaluation** The ENCODE-rE2G models[17] are logistic regression models trained on bundles of features, and evaluated on out-of-fold predictions. For ENCODE-rE2G and ENCODE-rE2G extended, we used the precomputed cross-validated scores on the K562 cell line provided by the authors. We evaluated the effect of including AlphaGenome-based features in their feature bundles by including the K562 RNA-seq input x gradient score from AlphaGenome as a single additional feature into the full ENCODE-rE2G extended feature set (Extended Data Fig. 7b) and re-running their full training pipeline (forked from their repository). We also evaluated the performance of this input x gradient feature alone, and in combination with the TSS distance feature. 

Subsequently, we used a more comprehensive set of AlphaGenome variant scorer-based features from K562 including Allele-Specific Activity Scores (AAS) and differential variant effect scores for RNAseq of the target gene, ChIP-seq for EP300 and H3K27ac, CAGE, Pro-cap, as well as H1-ESC contact maps (K562 contact maps were not in our model outputs). These variant scores were combined with the existing ENCODE features for training the supervised regression model (Extended Data Fig. 7c). 

## _**Benchmarking on the CAGI5 MPRA challenge**_ 

AlphaGenome’s performance variant effect prediction was further evaluated on the experimental massively parallel reporter assays (MPRA) data from the CAGI5 challenge. All predictions were made using the native genomic sequence surrounding each variant, using hg19 (human) reference genome and GTF V19 annotations to extract input sequences to match vcf file coordinates. Variant effect scores were computed following either using our recommended variant scorers or the Enformer or Borzoi strategies as described below. Zero-shot performance was computed by taking the Pearson _r_ correlation between DNASE variant effect scores averaged across cell type-matched DNase tracks and observed CAGI5 effects. Following our previous work, for the lasso regression we scaled test set features using scaling factors from the training set such that the training features had a mean and standard deviation of 0 and 1 respectively. We then applied sklearn.LassoCV to train a model for each locus using the corresponding CAGI5 challenge training set with 10-fold cross validation and n_alphas = 100. Enformer Lasso comparisons were cell type-agnostic, using the full set of cell type tracks for CAGE and DNase. Borzoi comparisons used either DNase alone, or jointly with ChIP-Histone and RNA output types, in combination with either a cell type-agnostic or cell type-matched strategies described below. 

For comparisons against Enformer, we used the previously defined variant scoring strategy of using 

55 

the predicted difference in coverage between the reference and alternative allele summed across a 512 bp mask centered on the variant (CAGE and DNase modalities). All CAGE features had a 1 pseudocount added and then were log transformed before computing this difference. For cell typematched comparisons, we used the same gene name to substring mapping as defined by the paper with the following modifications for when there was no available match. (1) The additional inclusion of ‘melanocyte’ for _IRF4_ , (2) The addition of ‘adrenal gland’ for _TERT_ performed in GBM cells. 

For Borzoi comparisons, we followed their strategy of using the log-fold changes of total coverage summed across a 4000 bp window centered on the variant (DNase, CHIP-HISTONE) or from the log fold changes of summed exon coverage of the target gene (RNA-SEQ). For cell type-matched comparisons, we used the same gene name to substring mapping as defined in their report with the following modifications. (1) The additional inclusion of ‘melanocyte’ for IRF4, (2) the substitution of the substring ‘adrenal gland’ for the kidney tubule cell ontology CURIE ‘CL:1000507’ for the loci _LDLR, HNF4A, MSMB, TERT, MYC_ for subsetting DNASE and CHIP-HISTONE predictions _._ RNA predictions were still subsetted using ‘adrenal gland’ for these loci. See Supplementary Table 10 for complete list of ontology CURIEs extracted from AlphaGenome predictions. 

For average comparisons described in Figure 5j, the following loci are excluded to ensure a fair comparison: TERT-GBM (TERT variants tested in GBM cells) because ChromBPNet only reports TERT-HEK293T variant performance, and MYC due to non-convergence of LASSO regression for both AlphaGenome and Borzoi. F9 is excluded from comparisons of LASSO regressions using only DNASE features due to non-convergence when using cell type-matched DNase features for both AlphaGenome and Borzoi. The F9 Pearson r performances using cell type-agnostic DNase features for AlphaGenome and Borzoi were 0.62 and 0.54 respectively. When cell type-matched comparisons are specified, AlphaGenome used the modified Borzoi cell type-matching strategy as described above. 

## _**Multimodal variant example: TAL1**_ 

We gathered clinically observed variants from published literature reporting T-ALL noncoding variants around _TAL1_ (Supplementary Table 11): a cluster of 5’ neo-enhancer mutations upstream of the _TAL1_ TSS[42][,][43] ; an intronic single nucleotide variant[44] ; and a 3’ neo-enhancer[45] . 

To predict the impact of mutations on TAL1 gene expression and local epigenetic changes, we used AlphaGenome’s variant scorers. Variant effects of cancer-associated mutations were compared against background variants (length-matched randomly shuffled insertions at the loci). Background variants were either saturating (all possible combinations at that length), otherwise 100 shuffles were used. Variant scores in CD34+ common myeloid progenitors from TAL1 RNA-seq, DNAase, histone modifications such as H3K4me1/3, H3K27ac, H3K27me3, H3K9me3, H3K36me3) were collected. There is no tissue matched contact map, therefore we reported the mean effect across all contact map tracks. 

To visualize a heatmap of these predicted effects, variant effects for each track were min-max scaled, grouped by their insertion length and position (as grouped in Fig. 6c). 

## _**Model Ablations**_ 

The following sections detail the specific experimental setups for the ablation studies presented in Fig. 7. Unless otherwise specified, models were trained using the same architecture, pre-training data, optimization procedures and evaluation metrics as described throughout the Methods section. All ablation experiments were conducted using four independent training runs with different random seeds, unless stated otherwise. 

**Impact of Target Resolution** To evaluate the impact of prediction resolution, models were trained to predict targets for DNA accessibility (ATAC-seq, DNase-seq), gene expression (RNA-Seq, CAGE-seq, 

56 

PRO-cap), and splicing (splice site classification, splice site usage, splice junction counts) at varying output resolutions (1 bp, 2 bp, 8 bp, 32 bp, and 128 bp). 

This required different treatment depending on the specific output: 

- For track modalities (RNA-Seq, ATAC-seq, DNase-seq, CAGE-seq), lower-resolution targets were generated by summing the 1 bp resolution ground truth counts across consecutive bins corresponding to the target resolution after augmentation was applied at base resolution. 

- For splice site classification and usage, which are per-base predictions, the 1 bp resolution ground truth labels (positive classes) were max-pooled to the target resolution. 

- For splice junction count prediction, which relies on base-resolution positions of donor and acceptor sites, lower resolution embeddings from the Output Embedder were upsampled by repeating along the sequence axis (e.g., 4 times for 4 bp embedding), and used by the junction prediction head as if at base-resolution. 

For these ablations, the core model architecture, including the decoder structure up to the point of embedding extraction, remained unchanged; only the extraction point of the final output embedder and the resolution of the target data and corresponding loss calculations were modified. 

**Impact of Sequence Length during Training and Inference** This ablation explored the effect of varying input DNA sequence length (8kb, 32kb, 131kb, 512kb, and 1 Mb) on model performance. AlphaGenome’s architecture is designed to be trained or evaluated at any sequence length that is a multiple of 2048 (the resolution of the pair activations modules), and the training and evaluation sequence lengths can differ. Three scenarios were tested: Three scenarios were tested: 

- _Fixed Training Length, Variable Evaluation Length (Blue Series):_ A single set of models, pre-trained using 1 Mb input sequences, was evaluated using varying input sequence lengths at inference time. 

- _Variable Training Length, Fixed Evaluation Length (Purple Series):_ Models were trained using input sequences of varying lengths. During training, the batch size was adjusted inversely to the input sequence length to maintain a constant cumulative sequence length processed per gradient step across runs. All models in this series were subsequently evaluated using a fixed 1 Mb input sequence length during inference. 

- _Matched Training and Evaluation Length (Green Series):_ Models were trained and evaluated using the same matched input sequence length. 

**Impact of Ensembling and Distillation** To assess the benefits of ensembling and distillation, 64 independent models were pre-trained using the Fold 0 data partition. The performance of mean ensembles was evaluated by averaging the predictions of randomly selected subsets of these 64 pre-trained models, with ensemble sizes ranging from 1 to 4. Single student models (with the same architecture) were produced by distilling knowledge from ensembles of these 64 Fold 0 pre-trained teacher models, using 1, 4, or 64 unique teachers in the distillation process, following the procedure described in the main “Distillation” methods. 

**Impact of Multimodal Learning (Modality Ablations)** To investigate the contribution of different data types to learning shared representations and to overall predictive performance, models were trained with gradients restricted to specific modality groups. For each ablated model, the standard loss functions were applied normally to all prediction heads. However, for prediction heads outside this target group, stop-gradients were applied between the model embeddings and the head linear layer for both mouse 

57 

and human tracks within each modality group. This ensured that these other heads were still trained (allowing their accuracy to be evaluated) but did not contribute to the learning of the shared model trunk representations. 

The performance of these modality-specific models (n=8 seeds per group) was compared against the fully trained multimodal model (n=4 seeds). The modality groups investigated were: accessibility (ATAC-seq, DNase-seq, and chromatin contact maps), expression (RNA-Seq, CAGE-seq, and PRO-cap), splicing (splice site classification, splice site usage, and splice junction counts), and Histone ChIP-seq. 

**Evaluation Metrics for Ablation Studies** The performance across these ablation studies was assessed using a consistent set of metrics. These include: RNA-Seq Pearson correlation (log1p transformed counts), RNA-Seq gene-level Pearson correlation (Log Fold Change), Junction Counts Ratio Pearson correlation, ATAC-seq Pearson correlation, Histone ChIP-seq Pearson correlation, Contact Maps Pearson correlation (computed at 2048 bp resolution and averaged over all 28 human datasets), eQTL Sign prediction auROC, eQTL Causality prediction auROC (gene-balanced dataset), sQTL Causality prediction auPRC, Splicing Outlier prediction auPRC, Chromatin Accessibility Variants Causality auPRC (average of dsQTL Yoruba, European caQTL, and African caQTL tasks), and paQTL prediction auPRC. These evaluations were done on human tracks only. 

## _**Model performance analysis and visualization**_ 

Data analysis used Python v.3.11.8 ( `https://www.python.org/` ), NumPy v2.2.5 ( `https://github.com/ numpy/numpy` ), SciPy v.1.14.1 ( `https://www.scipy.org/` ), seaborn v.0.12.2 ( `https://github.com/ mwaskom/seaborn` ), Matplotlib v.3.9.1 ( `https://github.com/matplotlib/matplotlib` ), Pandas v.2.2.3 ( `https://github.com/pandas-dev/pandas` ), anndata v0.11.4 ( `https://github.com/scverse/anndata` ), Scikit-learn v1.6.1, ( `https://github.com/scikit-learn/scikit-learn` ), InterpretML v0.6.10 ( `https: //github.com/interpretml/interpret` ), and Colab ( `https://research.google.com/colaboratory` ). 

## **Acknowledgements** 

We thank Dhavanthi Hariharan, Charlie Taylor, and Ottavia Bertolli for product and program management support, and Molly Beck and Uchechi Okereke for legal counsel. We are grateful to Yannis Assael and Alex Botev for contributions to modeling and engineering; and to Anna Trostanetski, Lucas Tenório, Victoria Johnston, Richard Green and Sarah Chakera for their work on the API release. We also thank Kathryn Tunyasuvunakool for feedback on the manuscript, Rachael Tremlett for assistance with graphic design and figure preparation, and former interns Ibrahim I. Taskiran, Andreea-Alexandra Mu¸sat, Raiyan Khan, and Ren Yi for their contributions to earlier stages of this research. Gemini (Google) was used for assistance with language editing and improving the clarity of the manuscript. 

This work extensively utilized publicly available datasets. We extend our sincere gratitude to the numerous research consortia (including, but not limited to, ENCODE, GTEx, FANTOM5, and the 4D Nucleome Project), their members, data contributors, and all study participants whose efforts in generating and openly sharing these foundational genomic resources were essential for this study. 

## **Author Contributions** 

Z.A. conceptualized the study with input from N.L., J.C., C.B., T.W., G.N., K.R.T, P.K and D.H. Z.A. led the project with help from N.L. leading manuscript preparation, G.N. leading overall model development, J.C. conceiving and leading the splicing-related research, and K.R.T., T.W leading engineering. Z.A., G.N. conceived the device-distributed model architecture with input from R.T.. G.N. conceived the contact-maps pair stack. J.C., G.N. conceived and 

58 

developed splice junction prediction head with contributions from Z.A.. Z.A., G.N. conceived model distillation with input from J.C., V.D., K.R.T., G.N. developed the model with contributions from Z.A., J.C., K.R.T., T.W., E.A., V.D., S.D.. A.G., A.M., A.K., A.S.. Z.A., J.C. and G.N., curated, processed and prepared the training data with contributions from L.N., K.R.T, T.W., J.P., M.P., T.S., A.M.. T.W, T.S., developed the data pipeline with contributions from Z.A., J.C., G.N., K.R.T., L.N.. Z.A., J.C., K.R.T., T.W., L.N., E.A designed variant scoring infrastructure with contributions from N.L., C.B., R.T., T.A. G.N., K.R.T., T.W., L.N., E.A., V.D. optimised the model and variant scoring runtime. C.B. conceived and developed variant score normalization with contributions from Z.A. and T.W.. T.W. conceived and developed model serialization and inference infrastructure with contributions from Z.A., K.R.T., L.N.. L.N. developed the evaluation infrastructure with contributions from N.L., K.R.T., T.W., R.T., V.D., and A.M. Z.A., N.L., J.C., G.N., C.B., L.N., E.A., J.P., R.T., V.D., M.P., A.K., A.G., A.M., P.D. evaluated the model. Specific evaluation areas were covered as follows: Z.A. and V.D. covered track evaluation, J.C. and E.A. covered splicing track and variant evaluation; N.L. and C.B. covered eQTLs, E.A. and J.P. covered enhancer to gene linking, A.Ka. covered eQTL indel effects; N.L. covered accessibility QTLs; J.P. covered multimodal examples, N.L. and G.N. covered contact maps; C.B. covered GWAS and complex traits analysis with help from A.Ka., J.P., and T.A.; R.T. and M.P. covered polyadenylation QTLs and CAGI5; A.Ka. covered TraitGym. Z.A., N.L., J.C., G.N., K.R.T., T.W., C.B., L.N., E.A., J.P., R.T., V.D., M.P., A.Ka. analyzed data and prepared figures. Z.A., N.L., J.C., G.N., K.R.T., T.W., C.B., L.N., E.A., J.P., R.T., V.D., M.P., A.Ka., A.G., S.B. wrote the manuscript. L.H.W. managed and coordinated the project planning and execution Z.A. and P.K. managed the project. All authors reviewed the manuscript. 

## **Funding** 

This work was funded by Google DeepMind. 

## **Ethics declarations** 

## **Competing interests** 

This work was done in the course of employment at Google DeepMind, with no other competing financial interests. 

## **Data Availability** 

All primary experimental datasets utilized for the training and evaluation of AlphaGenome in this study were obtained from publicly accessible sources. A comprehensive manifest detailing these data sources including specific repositories (e.g., ENCODE portal, GTEx portal, 4D Nucleome portal, ClinVar, gnomAD), individual accession numbers, relevant version information, and direct URLs where applicable is provided in Supplementary Table 2. This study did not generate new primary experimental data requiring deposition. 

## **Code Availability** 

AlphaGenome will be available for non-commercial use via an online API at `http://deepmind. google.com/science/alphagenome` , with an accompanying Python software development kit (SDK) provided to interact with the model. The model source code and weights will also be provided upon final publication. 

We also provide a genome interpretation suite to facilitate the exploration and interpretation of AlphaGenome. This offers a range of functionalities, for example streamlined variant scoring with quantile calibration, and identification of critical sequence regions via contribution scores from ISMbased experiments. Both the model and interpretation SDK are available at `https://github.com/ google-deepmind/alphagenome` . 

59 

## **References** 

1. Halldorsson, B. V. _et al._ The sequences of 150,119 genomes in the UK Biobank. _Nature_ **607,** 732–740 (2022). Cited on page 1. 

2. Avsec, Ž. _et al._ Effective gene expression prediction from sequence by integrating long-range interactions. _Nature methods_ **18,** 1196–1203 (2021). Cited on pages 1, 2, 9, 25, 26, 37, 40. 

3. Linder, J., Srivastava, D., Yuan, H., Agarwal, V. & Kelley, D. R. Predicting RNA-seq coverage from DNA sequence as a unifying model of gene regulation. _Nature Genetics,_ 1–13 (2025). Cited on pages 1, 2, 4, 5, 7–9, 11, 20, 25, 37, 40, 46–49, 54. 

4. Zhou, J. Sequence-based modeling of three-dimensional genome architecture from kilobase to chromosome scale. _Nature genetics_ **54,** 725–734 (2022). Cited on pages 1, 2, 4. 

5. Jaganathan, K. _et al._ Predicting splicing from primary sequence with deep learning. _Cell_ **176,** 535–548 (2019). Cited on pages 1, 2, 5, 7, 8, 37, 41. 

6. Kelley, D. R., Snoek, J. & Rinn, J. L. Basset: learning the regulatory code of the accessible genome with deep convolutional neural networks. _Genome research_ **26,** 990–999 (2016). Cited on page 1. 

7. Avsec, Ž. _et al._ Base-resolution models of transcription-factor binding reveal soft motif syntax. _Nature genetics_ **53,** 354–366 (2021). Cited on page 2. 

8. Cochran, K. _et al._ Dissecting the cis-regulatory syntax of transcription initiation with deep learning. _bioRxiv_ (2024). Cited on pages 2, 4, 20, 37. 

9. Linder, J., Koplik, S. E., Kundaje, A. & Seelig, G. Deciphering the impact of genetic variation on human polyadenylation using APARENT2. _Genome biology_ **23,** 232 (2022). Cited on page 2. 

10. Pampari, A. _et al._ ChromBPNet: bias factorized, base-resolution deep learning models of chromatin accessibility reveal cis-regulatory sequence syntax, transcription factor footprints and regulatory variants. _BioRxiv,_ 2024–12 (2025). Cited on pages 2, 4, 5, 11, 17, 21, 37. 

11. Zeng, T. & Li, Y. I. Predicting RNA splicing from DNA sequence using Pangolin. _Genome biology_ **23,** 103 (2022). Cited on pages 2, 5, 8, 37. 

12. Zhou, J. & Troyanskaya, O. G. Predicting effects of noncoding variants with deep learning–based sequence model. _Nature methods_ **12,** 931–934 (2015). Cited on page 2. 

13. Kelley, D. R. _et al._ Sequential regulatory activity prediction across chromosomes with convolutional neural networks. _Genome research_ **28,** 739–750 (2018). Cited on page 2. 

14. Chen, K. M., Wong, A. K., Troyanskaya, O. G. & Zhou, J. A sequence-based global map of regulatory activity for deciphering human genetics. _Nature genetics_ **54,** 940–949 (2022). Cited on page 2. 

15. Hingerl, J. C. _et al._ scooby: Modeling multi-modal genomic profiles from DNA sequence at single-cell resolution. _bioRxiv,_ 2024–09 (2025). Cited on pages 2, 17. 

16. Yuan, H., Linder, J. & Kelley, D. R. Parameter-Efficient Fine-Tuning of a Supervised Regulatory Sequence Model. _bioRxiv,_ 2025–05 (2025). Cited on page 2. 

17. Gschwind, A. R. _et al._ An encyclopedia of enhancer-gene regulatory interactions in the human genome. _bioRxiv_ (2023). Cited on pages 4, 9, 10, 54, 55. 

18. Ronneberger, O., Fischer, P. & Brox, T. _U-Net: Convolutional networks for biomedical image segmentation_ in _Medical image computing and computer-assisted intervention–MICCAI 2015: 18th international conference, Munich, Germany, October 5-9, 2015, proceedings, part III 18_ (2015), 234–241. Cited on pages 4, 30. 

19. Zhou, J., Rizzo, K., Tang, Z. & Koo, P. K. Uncertainty-aware genomic deep learning with knowledge distillation. _bioRxiv,_ 2024–11 (2024). Cited on pages 4, 24, 37, 39. 

20. Ling, J. P. _et al._ ASCOT identifies key regulators of neuronal subtype-specific splicing. _Nat Commun_ **11,** 137 (Jan. 2020). Cited on page 6. 

21. López-Bigas, N., Audit, B., Ouzounis, C., Parra, G. & Guigó, R. Are splicing mutations the most frequent cause of hereditary disease? _FEBS letters_ **579,** 1900–1903 (2005). Cited on page 5. 

22. Xu, C. _et al._ Reference-informed prediction of alternative splicing and splicing-altering mutations from sequences. _Genome Research_ **34,** 1052–1065 (2024). Cited on pages 5, 8. 

23. GTEx Consortium. The GTEx Consortium atlas of genetic regulatory effects across human tissues. _Science_ **369,** 1318–1330 (Sept. 2020). Cited on pages 5, 19, 48, 49. 

60 

24. Wang, Z. & Burge, C. B. Splicing regulation: from a parts list of regulatory elements to an integrated splicing code. _Rna_ **14,** 802–813 (2008). Cited on page 7. 

25. Fairbrother, W. G., Yeh, R.-F., Sharp, P. A. & Burge, C. B. Predictive identification of exonic splicing enhancers in human genes. _Science_ **297,** 1007–1013 (2002). Cited on page 7. 

26. Alasoo, K. _et al._ Genetic effects on promoter usage are highly context-specific and contribute to complex traits. _elife_ **8,** e41673 (2019). Cited on page 7. 

27. Landrum, M. J. _et al._ ClinVar: improving access to variant interpretations and supporting evidence. _Nucleic acids research_ **46,** D1062–D1067 (2018). Cited on page 7. 

28. Chong, R. _et al._ A multiplexed assay for exon recognition reveals that an unappreciated fraction of rare genetic variants cause large-effect splicing disruptions. _Molecular cell_ **73,** 183–194 (2019). Cited on pages 7, 8, 47. 

29. Wagner, N. _et al._ Aberrant splicing prediction across human tissues. _Nature genetics_ **55,** 861–870 (2023). Cited on pages 8, 47. 

30. Cheng, J. _et al._ Accurate proteome-wide missense variant effect prediction with AlphaMissense. _Science_ **381,** eadg7492 (2023). Cited on page 8. 

31. Albert, F. W. & Kruglyak, L. The role of regulatory variation in complex traits and disease. _Nature Reviews Genetics_ **16,** 197–212 (2015). Cited on page 7. 

32. Maurano, M. T. _et al._ Systematic localization of common disease-associated variation in regulatory DNA. _Science_ **337,** 1190–1195 (2012). Cited on page 7. 

33. Wang, G., Sarkar, A., Carbonetto, P. & Stephens, M. A simple new approach to variable selection in regression, with application to genetic fine mapping. _Journal of the Royal Statistical Society Series B: Statistical Methodology_ **82,** 1273–1300 (2020). Cited on pages 9, 48. 

34. Karollus, A., Mauermeier, T. & Gagneur, J. Current sequence-based models capture gene expression determinants in promoters but mostly ignore distal enhancers. _Genome biology_ **24,** 56 (2023). Cited on page 9. 

35. Giambartolomei, C. _et al._ Bayesian test for colocalisation between pairs of genetic association studies using summary statistics. _PLoS genetics_ **10,** e1004383 (2014). Cited on pages 9, 10, 51. 

36. Mountjoy, E. _et al._ An open approach to systematically prioritize causal variants and genes at all published human GWAS trait-associated loci. _Nature genetics_ **53,** 1527–1533 (2021). Cited on page 10. 

37. Tian, B. & Manley, J. L. Alternative polyadenylation of mRNA precursors. _Nature reviews Molecular cell biology_ **18,** 18–30 (2017). Cited on page 11. 

38. Tehranchi, A. K. _et al._ Pooled ChIP-Seq links variation in transcription factor binding to complex disease risk. _Cell_ **165,** 730–741 (2016). Cited on page 11. 

39. Rauluseviciute, I. _et al._ JASPAR 2024: 20th anniversary of the open-access database of transcription factor binding profiles. _Nucleic acids research_ **52,** D174–D182 (2024). Cited on page 13. 

40. Kircher, M. _et al._ Saturation mutagenesis of twenty disease-associated regulatory elements at single base-pair resolution. _Nature communications_ **10,** 3583 (2019). Cited on page 12. 

41. Shigaki, D. _et al._ Integration of multiple epigenomic marks improves prediction of variant impact in saturation mutagenesis reporter assay. _Human mutation_ **40,** 1280–1291 (2019). Cited on page 12. 

42. Mansour, M. R. _et al._ An oncogenic super-enhancer formed through somatic mutation of a noncoding intergenic element. _Science_ **346,** 1373–1377 (2014). Cited on pages 12, 14, 56. 

43. Liu, Y. _et al._ The genomic landscape of pediatric and young adult T-lineage acute lymphoblastic leukemia. _Nature genetics_ **49,** 1211–1218 (2017). Cited on pages 12, 56. 

44. Liu, Y. _et al._ Discovery of regulatory noncoding variants in individual cancer genomes by using cis-X. _Nature genetics_ **52,** 811–818 (2020). Cited on pages 12, 56. 

45. Smith, C. _et al._ TAL1 activation in T-cell acute lymphoblastic leukemia: a novel oncogenic 3’neo-enhancer. _Haematologica_ **108,** 1259 (2023). Cited on pages 12, 56. 

46. Newburger, D. E. & Bulyk, M. L. UniPROBE: an online database of protein binding microarray data on protein-DNA interactions. _Nucleic Acids Res_ **37,** D77–82 (Jan. 2009). Cited on page 14. 

61 

47. Benegas, G., Eraslan, G. & Song, Y. S. Benchmarking DNA Sequence Models for Causal Regulatory Variant Prediction in Human Genetics. _bioRxiv_ (Mar. 2025). Cited on pages 14, 54. 

48. Celaj, A. _et al._ An RNA foundation model enables discovery of disease mechanisms and candidate therapeutics. _bioRxiv,_ 2023.09.20.558508 (Sept. 2023). Cited on page 17. 

49. De Almeida, B. P. _et al._ Targeted design of synthetic enhancers for selected tissues in the Drosophila embryo. _Nature_ **626,** 207–211 (Dec. 2023). Cited on page 17. 

50. Taskiran, I. I. _et al._ Cell-type-directed design of synthetic enhancers. _Nature_ **626,** 212–220 (Dec. 2023). Cited on page 17. 

51. Brixi, G. _et al._ Genome modeling and design across all domains of life with Evo 2. _bioRxiv,_ 2025.02.18.638918 (Feb. 2025). Cited on page 17. 

52. Sasse, A. _et al._ Benchmarking of deep neural networks for predicting personal gene expression from DNA sequence highlights shortcomings. _Nat Genet_ **55,** 2060–2064 (Dec. 2023). Cited on page 17. 

53. Huang, C. _et al._ Personal transcriptome variation is poorly explained by current genomic deep learning models. _Nat Genet_ **55,** 2056–2059 (Dec. 2023). Cited on page 17. 

54. Lal, A. _et al._ Decoding sequence determinants of gene expression in diverse cellular and disease states. _bioRxiv,_ 2024.10.09.617507 (Apr. 2025). Cited on pages 17, 32. 

55. Dalla-Torre, H. _et al._ Nucleotide Transformer: building and evaluating robust foundation models for human genomics. _Nature Methods_ **22,** 287–297 (2025). Cited on page 17. 

56. Karollus, A. _et al._ Species-aware DNA language models capture regulatory elements and their evolution. _Genome Biol_ **25,** 83 (Apr. 2024). Cited on page 17. 

57. Benegas, G., Batra, S. S. & Song, Y. S. DNA language models are powerful predictors of genome-wide variant effects. _Proc. Natl. Acad. Sci. U. S. A._ **120** (Oct. 2023). Cited on page 17. 

58. Hu, Y. _et al._ Multiscale footprints reveal the organization of cis-regulatory elements. _Nature_ **638,** 779–786 (Feb. 2025). Cited on page 17. 

59. Mungall, C. J., Torniai, C., Gkoutos, G. V., Lewis, S. E. & Haendel, M. A. Uberon, an integrative multi-species anatomy ontology. _Genome Biol_ **13,** R5 (Jan. 2012). Cited on page 18. 

60. Malone, J. _et al._ Modeling sample variables with an Experimental Factor Ontology. _Bioinformatics_ **26,** 1112– 1118 (Apr. 2010). Cited on page 18. 

61. Sarntivijai, S. _et al._ CLO: The cell line ontology. _J Biomed Semantics_ **5,** 37 (Aug. 2014). Cited on page 18. 

62. Diehl, A. D. _et al._ The Cell Ontology 2016: enhanced content, modularization, and ontology interoperability. _J Biomed Semantics_ **7,** 44 (July 2016). Cited on page 18. 

63. ENCODE Project Consortium. An integrated encyclopedia of DNA elements in the human genome. _Nature_ **489,** 57–74 (Sept. 2012). Cited on pages 19, 49. 

64. Lizio, M. _et al._ Gateways to the FANTOM5 promoter level mammalian expression atlas. _Genome biology_ **16,** 1–14 (2015). Cited on pages 19, 20. 

65. Reiff, S. B. _et al._ The 4D Nucleome Data Portal as a resource for searching and visualizing curated nucleomics data. _Nat Commun_ **13,** 2365 (May 2022). Cited on page 19. 

66. Wilks, C. _et al._ recount3: summaries and queries for large-scale RNA-seq expression and splicing. _Genome Biology_ **22,** 1–40 (Nov. 2021). Cited on page 20. 

67. Noguchi, S. _et al._ FANTOM5 CAGE profiles of human and mouse samples. _Sci Data_ **4,** 170112 (Aug. 2017). Cited on page 20. 

68. Dobin, A. _et al._ STAR: Ultrafast universal RNA-seq aligner. _Bioinformatics_ **29,** 15–21 (Jan. 2013). Cited on page 22. 

69. Danecek, P. _et al._ Twelve years of SAMtools and BCFtools. _Gigascience_ **10** (Feb. 2021). Cited on page 22. 

70. Dent, C. I. _et al._ Quantifying splice-site usage: a simple yet powerful approach to analyze splicing. _NAR Genom Bioinform_ **3,** lqab041 (June 2021). Cited on page 23. 

71. Fudenberg, G., Kelley, D. R. & Pollard, K. S. Predicting 3D genome folding from DNA sequence with Akita. _Nat. Methods_ **17,** 1111–1117 (Nov. 2020). Cited on page 24. 

72. Bradbury, J. _et al. JAX: composable transformations of Python+NumPy programs_ 2018. Cited on page 25. 

62 

73. Hennigan, T., Cai, T., Norman, T., Martens, L. & Babuschkin, I. _Haiku: Sonnet for JAX_ 2020. Cited on page 25. 

74. Ioffe, S. & Szegedy, C. _Batch normalization: Accelerating deep network training by reducing internal covariate shift_ in _International conference on machine learning_ (2015), 448–456. Cited on page 26. 

75. Hendrycks, D. & Gimpel, K. Gaussian Error Linear Units (GELUs). eprint: `1606.08415` (June 2016). Cited on page 26. 

76. Brock, A., De, S. & Smith, S. L. _Characterizing signal propagation to close the performance gap in unnormalized ResNets_ in _International Conference on Learning Representations_ (Oct. 2020). Cited on page 26. 

77. De, S. & Smith, S. Batch Normalization Biases Residual Blocks Towards the Identity Function in Deep Networks. _Advances in Neural Information Processing Systems_ **33,** 19964–19975 (2020). Cited on page 26. 

78. Jumper, J. _et al._ Highly accurate protein structure prediction with AlphaFold. _nature_ **596,** 583–589 (2021). Cited on page 28. 

79. Shazeer, N. Fast transformer decoding: One write-head is all you need. _arXiv preprint arXiv:1911.02150_ (2019). Cited on page 28. 

80. Bello, I., Pham, H., Le, Q. V., Norouzi, M. & Bengio, S. Neural Combinatorial Optimization with Reinforcement Learning. eprint: `1611.09940` (Nov. 2016). Cited on page 28. 

81. RoFormer: Enhanced transformer with Rotary Position Embedding. _Neurocomputing_ **568,** 127063 (Feb. 2024). Cited on page 28. 

82. Dai, Z. _et al._ Transformer-XL: Attentive Language Models Beyond a Fixed-Length Context. eprint: `1901. 02860` (Jan. 2019). Cited on page 29. 

83. Loshchilov, I. & Hutter, F. Decoupled Weight Decay Regularization. eprint: `1711.05101` (Nov. 2017). Cited on page 36. 

84. Jeanteur, P. _Alternative Splicing and Disease_ (Springer Science & Business Media, Oct. 2006). Cited on page 37. 

85. Chao, K.-H., Mao, A., Salzberg, S. L. & Pertea, M. Splam: a deep-learning-based splice site predictor that improves spliced alignments. _Genome Biol_ **25,** 243 (Sept. 2024). Cited on page 37. 

86. Wang, R., Nambiar, R., Zheng, D. & Tian, B. PolyA_DB 3 catalogs cleavage and polyadenylation sites identified by deep sequencing in multiple genomes. _Nucleic Acids Res_ **46,** D315–D319 (Jan. 2018). Cited on page 38. 

87. Kerimov, N. _et al._ A compendium of uniformly processed human gene expression and splicing quantitative trait loci. _Nat Genet_ **53,** 1290–1299 (Sept. 2021). Cited on pages 46, 52. 

88. Scheller, I. F., Lutz, K., Mertes, C., Yépez, V. A. & Gagneur, J. Improved detection of aberrant splicing with FRASER 2.0 and the intron Jaccard index. _Am J Hum Genet_ **110,** 2056–2067 (Dec. 2023). Cited on page 47. 

89. Yépez, V. A. _et al._ Detection of aberrant gene expression events in RNA sequencing data. _Nat Protoc_ **16,** 1276–1296 (Feb. 2021). Cited on page 47. 

90. Koenig, Z. _et al._ A harmonized public resource of deeply sequenced diverse human genomes. _Genome Res_ **34,** 796–809 (June 2024). Cited on page 47. 

91. Nori, H., Jenkins, S., Koch, P. & Caruana, R. InterpretML: A Unified Framework for Machine Learning Interpretability. eprint: `1909.09223` (Sept. 2019). Cited on page 47. 

92. Kerimov, N. _et al._ eQTL Catalogue 2023: New datasets, X chromosome QTLs, and improved detection and visualisation of transcript-level QTLs. _PLoS Genet_ **19,** e1010932 (Sept. 2023). Cited on page 48. 

93. Pedregosa, F. _et al._ Scikit-learn: Machine Learning in Python. _Journal of Machine Learning Research_ **12,** 2825–2830 (2011). Cited on pages 49, 54. 

94. Roadmap Epigenomics Consortium _et al._ Integrative analysis of 111 reference human epigenomes. _Nature_ **518,** 317–330 (Feb. 2015). Cited on page 49. 

95. Luo, Y. _et al._ New developments on the Encyclopedia of DNA Elements (ENCODE) data portal. _Nucleic Acids Res._ **48,** D882–D889 (Jan. 2020). Cited on page 49. 

96. Fulco, C. P. _et al._ Activity-by-contact model of enhancer–promoter regulation from thousands of CRISPR perturbations. _Nature genetics_ **51,** 1664–1669 (Nov. 2019). Cited on page 49. 

97. Nasser, J. _et al._ Genome-wide enhancer maps link risk variants to disease genes. _Nature_ **593,** 238–243 (May 2021). Cited on page 49. 

63 

98. McLaren, W. _et al._ The Ensembl Variant Effect Predictor. _Genome Biol._ **17,** 122 (June 2016). Cited on pages 49, 53. 

99. Koscielny, G. _et al._ Open Targets: a platform for therapeutic target identification and validation. _Nucleic Acids Res._ **45,** D985–D994 (Jan. 2017). Cited on page 53. 

64 

## **Extended Data Figures** 

65 

**a  AlphaGenome Model Overview** 

**b  Detailed diagrams for key model components** 

**==> picture [459 x 493] intentionally omitted <==**

**----- Start of picture text -----**<br>
Input:  1Mb DNA sequence<br>Conv block (width) Downres block Upres block<br>Shape (2 [20] , 4)<br>1 bp resolution Shape (2 [n] , c) Shape (2 [n] , c-128) Shape (2 [n–1] , c+128)<br>DNA embedder r bp resolution r bp resolution r bp resolution<br>2Shape (2bp resolution [19] , 768) Normalization Conv block (width = 5) Conv block (width = 5)<br>Downres block 1 + Shape (2 [n] , c) + Shape (2 [n–1] , c)<br>r bp resolution r bp resolution<br>Shape (2 [18] , 896) GeLU Same<br>...4 bp resolution Conv block (width+ = 5) skip connectresolution Repeat × 2<br>Downres block 6Shape (264 bp resolution [14] , 1408) Conv1D (width = width) Conv block(width=1) + r/2Shape (2bp resolution [n] , c)<br>Max pool<br>Shape (2 [13] , 1536)<br>128 bp resolution Conv block (width = 5)<br>Transformer Shape (2 [n] , c) Skip connection Shape (2 [n–1] , c) +<br>tower r bp resolution shape (2 [n] , c) 2r bp resolution Shape (2 [n] , c)<br>Shape (2 [13] , 1536) 2r bp resolution r/2 bp resolution<br>128 bp resolution<br>Upres block 1 Transformer tower Pair update block<br>Shape (2 [14] , 1408)<br>64 bp resolution Shape (2 [13] , 1536) Shape (2 [13] , 1536) Sequence Pair<br>... 128 bp resolution × 4 128 bp resolutionSequence to  Shape (22048 bp resolution [9] , 2 [9] , 128)<br>Shape (2 [18] , 1024) Pair update pair block<br>4 bp resolution Transformer block +<br>Upres block 6 block<br>Normalization<br>Shape (2 [19] , 896) Transformer<br>2 bp resolution block<br>Row-wise<br>Upres block 7 attention<br>Shape (2 [20] , 768) Pair update +<br>1 bp resolution Transformer block<br>Output embedder block<br>Normalization<br>Shape (2 [9] , 2 [9] , 128) Pair<br>2048 bp resolution MLP Shape (2 [9] , 2 [9] , 128)<br>+ 2048 bp resolution<br>Output heads<br>Sequence to pair block Output embedder Splice junction head<br>Sequence 128Shape (2bp resolution [13] , 1536) Shape (2 [13] , 1536) Shape (2 [20] , 768) Shape (21 bp resolution [20] , 1536)<br>128 bp resolution 1 bp resolution Linear<br>Pooling Positive Negative<br>strand strand<br>Normalization Linear Linear Donor Acceptor Donor Acceptor<br>Linear Linear GeLU Normalization Repeat 128 × + Scale  Scale  Scale  Scale<br>and and and and<br>q k GeLU Normalization offset offset offset offset<br>Positional  Attention with Linear Linear<br>features pos. encoding RoPE RoPE RoPE RoPE<br>Outer sum Linear GeLU<br>Linear<br>+ Shape (2128 bp resolution [13] , 3072) Shape (21 bp resolution [20] , 1536) Splice site junctions<br>Shape (2 [9] ,  2 [9] , 128) Shape (512, 512, 734)<br>128 bp resolution 1 bp resolution<br>Encoder<br>2048<br>128<br>Decoder bp res activations<br>bp res pairwise activations<br>**----- End of picture text -----**<br>


Extended Data Figure 1 _|_ **AlphaGenome model architecture. (a)** Overview schematic illustrating the flow of activations through the model. The architecture follows a U-Net-like structure with an Encoder, a central Transformer Tower, and a Decoder processing a 1Mb DNA input sequence. The Encoder uses convolutional blocks and max pooling to progressively downsample the sequence resolution (from 1 bp to 128 bp) while increasing feature channels. The Transformer Tower operates at 128 bp resolution, iteratively refining sequence representations and generating pairwise (2D) representations. The Decoder uses convolutional blocks and upsampling, incorporating skip connections (dashed lines) from corresponding Encoder stages, to restore sequence resolution up to 1 bp. An Output Embedder performs final processing before feeding representations to task-specific output heads. **(b)** Internal structure of key component blocks used repeatedly within the architecture overview shown in (a). Diagrams detail the layers within the convolutional blocks (Conv block, Upres block), the Transformer blocks, and the blocks responsible for generating and updating pairwise representations (Pair update block, Sequence to pair block). Tensor shapes are shown excluding the batch dimension. Abbreviations: r = log-resolution, c = channels. 

66 

**==> picture [464 x 516] intentionally omitted <==**

**----- Start of picture text -----**<br>
a Concept of splice site, splice site usage, and splice junction predictions<br>Splice site (SS) prediction Splice site usage (SSU) prediction Splice junction (SJ) prediction<br>1 Adipose isoforms: 90% 10% 1<br>P (donor) 0<br>1 SSU 1 Adipose junction  9 9<br>P (acceptor) 0 (adipose) 0 normalized<br>Donor Acceptor read counts<br>Whole blood isoforms: 10% 90% ... 9<br>SSU 1<br>(whole blood) 0 Whole bloodnormalized 1 1<br>read counts<br>b<br>Splice junction and splice site classification Splice site usage and splice junction score prediction<br>0.75 0.82 0.82 0.85 0.82 0.79 0.78 0.76 Model 0.8 0.86 0.81 0.77 0.82 Model<br>0.51 AlphaGenome 0.6 0.55 AlphaGenome<br>0.50 0.32 DeltaSplice 0.4 DeltaSplice<br>0.25 SplamSpliceAI 0.2 0.14 PangolinSplam<br>0.00 Baseline 0.0 SpliceAI<br>Splice junction Splice site Splice site SSU (Pearson r) Splice junction<br> classification (auPRC)  annotated (auPRC)  classification (auPRC)  tissue mean  score (Pearson r)<br>c  Splice site usage<br>Brain Cerebellum Skin not sun exposed K562 cell line Heart Liver Testis Muscle Skeletal<br>1.0<br>0.8 r = 0.86 r = 0.87 r = 0.82 r = 0.87 r = 0.85 r = 0.84 r = 0.86<br>0.6<br>0.4<br>0.2<br>0.0<br>0.0 0.2 0.3 0.6 0.8 1.0 0.0 0.2 0.3 0.6 0.8 1.0 0.0 0.2 0.3 0.6 0.8 1.0 0.0 0.2 0.3 0.6 0.8 1.0 0.0 0.2 0.3 0.6 0.8 1.0 0.0 0.2 0.3 0.6 0.8 1.0 0.0 0.2 0.3 0.6 0.8 1.0<br>Measured SSU<br>d  Splice junction count prediction<br>Brain Cerebellum Skin not sun exposed K562 cell line Heart Liver Testis Muscle Skeletal<br>5<br>4 0.76 0.80 0.84 0.74 0.77 0.76 0.75<br>3<br>2<br>1<br>0<br>0 2 4 0 2 4 0 2 4 0 2 4 0 2 4 0 2 4 0 2 4<br>Measured (log1p)<br>e  Splice junction histograms<br>PSI3 PSI5 Cross condition<br>80 Mean: 0.68 Mean: 0.69 600 Mean: 0.19<br>75<br>60<br>400<br>50<br>40<br>20 25 200<br>0 0 0<br>0.64 0.68 0.72 0.76 0.64 0.68 0.72 0.76 -0.5 0.0 0.5 1.0<br>Pearson correlation<br>Avg. metric Avg. metric<br>Predicted SSU<br>Predicted (log1p)<br>PSI<br>**----- End of picture text -----**<br>


Extended Data Figure 2 _|_ **Splicing track performance. (a)** Schematic overview of splice site (SS) classification, splice site usage (SSU) prediction, and splice junction read count (SJ) prediction tasks. **(b)** (left) Performance comparison (AUPRC) of SS classification and SJ classification against reference methods. ‘Baseline’ means fraction of positive splice junctions in the evaluated data. Splice site classification is evaluated with both GTF (GENCODE v46) annotated splice sites only, and also splice sites derived from GTEx RNA-seq data (Methods). Splice junction classification is to classify true splice junctions observed from RNA-seq versus false junctions not observed from RNA-seq (but the splice sites are observed). Splice junction classification was evaluated per tissue and then the mean AUPRC across tissues were reported. (right) Performance comparison (Pearson r) of predicted vs. measured SSU and SJ counts (log(1 + _𝑥_ ) transformed). This metric is computed per tissue and the mean across tissues were reported. **(c)** Scatter plot between predicted and measured donor SSU across seven example human tissues (from GTEx). Pearson r in each tissue is displayed as text. **(d)** Scatter plot between predicted and measured splice junction counts across seven human tissues (from GTEx). Pearson r in each tissue is displayed as text. **(e)** Distribution of Pearson correlation coefficients between predicted and measured PSI3 per tissue (left), PSI5 per tissue (middle), and junction counts across tissues (measure tissue specificity of splice junction predictions). 

67 

**==> picture [458 x 599] intentionally omitted <==**

**----- Start of picture text -----**<br>
a Enformer (not fine-tuned) on Enformer human tracks<br>DNase ATAC ChIP-TF ChIP-Histone CAGE<br>1.00 Mean: 0.87 Mean: 0.72 Mean: 0.58 Mean: 0.71 Mean: 0.71<br>0.75<br>0.50<br>0.25<br>Mean: 0.83 Mean: 0.67 Mean: 0.54 Mean: 0.68 Mean: 0.70<br>0.00<br>0.00 0.25 0.50 0.75 1.00 0.00 0.25 0.50 0.75 1.00 0.00 0.25 0.50 0.75 1.00 0.00 0.25 0.50 0.75 1.00 0.00 0.25 0.50 0.75 1.00<br>Enformer not fine-tuned (Pearson  r )<br>b Enformer (fine-tuned) on Enformer human tracks<br>DNase ATAC ChIP-TF ChIP-Histone CAGE<br>1.00 Mean: 0.87 Mean: 0.72 Mean: 0.58 Mean: 0.71 Mean: 0.71<br>0.75<br>0.50<br>0.25<br>0.00 Mean: 0.85 Mean: 0.71 Mean: 0.57 Mean: 0.70 Mean: 0.71<br>0.00 0.25 0.50 0.75 1.00 0.00 0.25 0.50 0.75 1.00 0.00 0.25 0.50 0.75 1.00 0.00 0.25 0.50 0.75 1.00 0.00 0.25 0.50 0.75 1.00<br>Enformer fine-tuned (Pearson  r )<br>c Borzoi at base-pair resolution<br>Track @1bp  Track @1bp  Gene TPM  Gene TPM normalized  Gene TPM normalized<br>(normal scale) (log1p scale) (cross-gene) (cross-gene) (cross-track)<br>1.00 Mean: 0.61 Mean: 0.81 Mean: 0.80 Mean: 0.51 Mean: 0.57<br>0.75<br>0.50<br>0.25<br>0.00 Mean: 0.46 Mean: 0.75 Mean: 0.76 Mean: 0.43 Mean: 0.48<br>0.00 0.25 0.50 0.75 1.00 0.00 0.25 0.50 0.75 1.00 0.00 0.25 0.50 0.75 1.00 0.00 0.25 0.50 0.75 1.00 0.00 0.25 0.50 0.75 1.00<br>Borzoi (Pearson  r )<br>d Borzoi at 32 bp resolution<br>DNase ATAC ChIP-TF ChIP-Histone CAGE RNA<br>1.00 Mean: 0.86 Mean: 0.57 Mean: 0.55 Mean: 0.69 Mean: 0.74 Mean: 0.78<br>0.75<br>0.50<br>0.25<br>Mean: 0.82 Mean: 0.55 Mean: 0.52 Mean: 0.67 Mean: 0.71 Mean: 0.75<br>0.00<br>0.00 0.25 0.50 0.75 1.00 0.00 0.25 0.50 0.75 1.00 0.00 0.25 0.50 0.75 1.00 0.00 0.25 0.50 0.75 1.00 0.00 0.25 0.50 0.75 1.00 0.00 0.25 0.50 0.75 1.00<br>Borzoi (Pearson  r )<br>e Gene TPM normalized (cross-track) f ProCapNet g ChromBPNet<br>Borzoi AlphaGenome AlphaGenome ProCapNet AlphaGenome ChromBPNet<br>1.00 ATAC DNase<br>0.75<br>0.6<br>0.50 0.75<br>0.4 0.50<br>0.25<br>0.2 0.25<br>0.00 0.0 0.00<br>0.75 0.75<br>0.50 0.50<br>0.25 0.25<br>Median TPM  Number of tissues with<br>0.00 0.00<br>across tissues (quintiles) TPM ≥ 0.001 (quintiles)<br>0.6<br>0.6<br>0.4<br>0.4<br>0.2 0.2<br>0.0 0.0<br>All (1562)Very low (35)Low (45)Medium (174)High (363)Very high (891)Very low (3)Low (44)Medium (147)High (584)Very high (730)Housekeeping (202)<br>A673Caco-2 Calu3HUVEC K562MCF10A IMR-90GM12878HepG2IMR-90 K562<br>)(Pearson  r<br>AlphaGenome<br>)(Pearson  r<br>AlphaGenome<br>)(Pearson  r<br>AlphaGenome<br>)(Pearson  r<br>AlphaGenome<br>r<br>Pearson  Track r 0.53 0.36 0.63 0.45 0.32 0.25 0.56 0.47 0.37 0.32 0.56 0.41 0.86 0.79 0.65 0.45 0.72 0.51 0.79 0.57 0.83 0.58<br>Pearson<br>0.79 0.69 0.80 0.72 0.78 0.66 0.77 0.65 0.77 0.67 0.83 0.74 0.85 0.78 0.78 0.67 0.76 0.63 0.78 0.64 0.82 0.71<br>Total count<br>Pearson r (log1p)<br>0.55 0.58 0.53 0.56 0.52 0.57 0.50 0.54 0.55 0.58 0.53 0.57 0.46 0.47 0.62 0.66 0.51 0.56 0.44 0.51 0.46 0.53<br>Profile<br>JSD (lower is better)<br>**----- End of picture text -----**<br>


Extended Data Figure 3 _|_ **Track-level performance benchmarking.** Performance comparison of AlphaGenome with Enformer and Borzoi on held-out genomic track prediction. 

68 

Extended Data Figure 3 _| (continued)_ 

**(a, b)** Comparison of AlphaGenome test set performance on Enformer human tracks (each dot is one track) against Enformer models either (a) not fine-tuned or (b) fine-tuned on human data (the main released Enformer version). AlphaGenome model was re-trained for direct comparability using matched training intervals and an additional Enformer prediction head (see Methods). **(c)** Evaluation of RNA-seq prediction performance at base and gene resolution using the same source of RNA-seq data as Borzoi, but processed at base-resolution and not scaled (see Methods). Borzoi’s 32 bp RNA-seq predictions were upsampled and unscaled to the original scale for comparison. The larger performance difference observed on the normal scale (first column) likely reflects resolution differences at exon-intron boundaries. This difference decreased when using log(1 + _𝑥_ ) transformed values (second column), suggesting better agreement on overall gene expression levels. A similar trend was observed when aggregating expression per gene (average exon coverage, third column). Cell-type specificity was evaluated by correlating quantile-normalized, mean-subtracted expression profiles across genes (fourth column) and across tracks (fifth column). **(d)** Test set performance comparison of AlphaGenome against Borzoi (fold 1) on Borzoi track data at 32 bp resolution (each dot is one track). AlphaGenome was fine-tuned with an additional ‘Borzoi head’ at matched resolution (see Methods). **(e)** Stratification of cell-type specific prediction accuracy. The per-gene log-fold change correlation performance (from panel c, fourth column) was stratified by gene characteristics: median expression level across tissues (Median TPM; quintile breakpoints: 5 _._ 5 _×_ 10 _[−]_[9] , 4 _._ 1 _×_ 10 _[−]_[4] , 8 _._ 1 _×_ 10 _[−]_[4] , 0 _._ 17, 4 _._ 1, 3 _._ 6 _×_ 10[4] TPM), number of tissues with the gene expressed (TPM _≥_ 0.001; quintile breakpoints: 9 _._ 4 _×_ 10 _[−]_[8] , 9 _._ 4 _×_ 10 _[−]_[4] , 8 _._ 0, 52, 54, 54 tissues), and housekeeping gene status. **(f, g)** Performance comparison of AlphaGenome against (f) ProCapNet (on PRO-Cap data) and (g) ChromBPNet (on ATAC and DNase). Evaluation was performed on ProCapNet fold 5 and ChromBPNet fold 0 test peak regions, respectively, where regions overlapping with AlphaGenome fold 0 training intervals were excluded. Performance is quantified by track Pearson r, Pearson r on the log total count, and Jensen-Shannon distance (JSD; lower indicates better performance). AlphaGenome outperforms the baselines across all metrics, modalities and cell-lines. For (g), only tracks with matching experiment accessions between AlphaGenome and ChromBPNet training sets were considered. 

69 

**==> picture [461 x 464] intentionally omitted <==**

**----- Start of picture text -----**<br>
a Example contact map predictions<br>chr10:120714877-121714877 chr10:104438614-105438614 chr9:26702627-27702627 chr9:14753588-15753588 chr9:2165300-3165300<br>r = 0.718 r = 0.794 r = 0.798 r = 0.596 r = 0.730<br>r = 0.856 r = 0.823 r = 0.834 r = 0.708 r = 0.854<br>b Contact map prediction performance<br>H1-hESC HFFc6<br>Mean: 0.79 Mean: 0.75<br>0.75 0.75<br>0.50 0.50<br>0.25 0.25<br>0.00 Mean: 0.75 0.00 Mean: 0.69<br>0.00 0.25 0.50 0.75 0.00 0.25 0.50 0.75<br>Orca Orca<br>(H1-hESC)<br>Ground Truth<br>Orca<br>AlphaGenome<br>AlphaGenome<br>AlphaGenome<br>**----- End of picture text -----**<br>


Extended Data Figure 4 _|_ **Contact map prediction and comparison with Orca baseline. (a)** Comparison of predicted chromatin contact maps for five randomly selected 1Mb intervals from the validation set. Rows show ground truth experimental data (H1-hESC Micro-C), predictions from the baseline model Orca, and predictions from AlphaGenome. Pearson correlation coefficients (R) between prediction and ground truth are displayed in the upper right corner of each corresponding predicted map. **(b)** Scatterplot comparing overall contact map prediction performance of AlphaGenome and Orca across all 1Mb test intervals, for the two cell-types predicted by Orca. Each point represents an interval, plotting the Pearson R achieved by AlphaGenome (y-axis) versus Orca (x-axis) when comparing predictions to the ground truth. Points above the diagonal indicate intervals where AlphaGenome achieved higher correlation than Orca. 

70 

**==> picture [461 x 609] intentionally omitted <==**

**----- Start of picture text -----**<br>
a eQTLs stratified by tissue<br>eQTL Sign eQTL Coefficient eQTL Causality eQTL Causality (RF)<br>Metric: tissue auROC Metric: tissue Spearman ρ  Metric: tissue auROC Metric: tissue auROC Tissue group<br>Adipose Tissue Kidney Salivary Gland<br>0.809 0.6 0.488 0.680 0.8 0.748 Adrenal Gland Liver Skin<br>0.8 0.7 Blood Lung Small Intestine<br>0.4 0.7 Blood Vessel Muscle Spleen<br>Brain Nerve Stomach<br>0.7 0.2 0.6 0.6 Breast Ovary Testis<br>0.751 0.380 0.684 0.711 Colon Pancreas Thyroid<br>0.6 Esophagus Pituitary Uterus<br>0.6 0.7 0.8 0.2 0.4 0.6 0.6 0.7 0.6 0.7 0.8 Heart Prostate Vagina<br>Borzoi Ensemble Borzoi Ensemble Borzoi Ensemble Borzoi Ensemble<br>b eQTLs stratified by distance c eQTLs stratified by functional class d Performance on indels<br>eQTL sign eQTL Sign eQTL Sign<br>1.0 1.0 1.0<br>0.9 0.9<br>0.8 0.8 0.8<br>0.7 0.7 0.6<br>0.6 0.6 0.4<br>0.5 0.5<br>eQTL coefficient eQTL Coefficient<br>1.00<br>0.75 0.8<br>0.50 eQTL Coefficient 0.4<br>1.00<br>0.25<br>0.00 0.75 0.0<br>eQTL causality 0.50<br>0.9 0.25<br>0.8 0.00<br>0.7 h  eQTLs with predicted scores larger<br>0.6 than 99% of common variants<br>0.5<br>eQTL causality (Borzoi dataset) 0.9 eQTL Causality 2 Spearman Spearman ρρ (signed) (unsigned)= 0.73= 0.29<br>0.9<br>0.8<br>0.8 0.7 1<br>0.7<br>0.6 0.6 0<br>0.5 0.5<br>–1<br>AlphaGenome (distilled) –2 n = 8678<br>Borzoi Ensemble TG = Target gene −2 −1 0 1 2<br>Enformer VTG = Variant target gene Observed effect size<br>1/TSS distance<br>e Impact of individual variant scorers on eQTL causaliy RF performance<br>Model name eQTL Causality (Random forest) i  Performance on eQTLs at different quantile score thresholds<br>AlphaGenome(distilled) BORZOI: 512kb window; L2(Log1p-FC)All scorers combined Frac. correct sign<br>Borzoi  RNA_SEQ: gene exons; Log1-FC 1.00<br>Ensemble CHIP_HISTONE: 2001bp window; Log2-FCCHIP_TF: 501bp window; active allele sumCAGE: 501bp window; active allele sumCAGE: 501bp window; Log2-FC 0.900.80 0.870.80<br>CONTACT_MAPS: 2048bp window; Log2-FCDNASE: 501bp window; active allele sum 0.70<br>CHIP_HISTONE: 2001bp window; active allele sumCHIP_TF: 501bp window; Log2-FC 0.60<br>PROCAP: 501bp window; Log2-FC Sign auROC<br>ATAC: 501bp window; active allele sum<br>PROCAP: 501bp window; active allele sum 1.00<br>DNASE: 501bp window; Log2-FCATAC: 501bp window; Log2-FC 0.90 0.93<br>SPLICE_SITES: gene body; max (abs(diff)) 0.87<br>RNA_SEQ (pas): paSite 400bp window; max (FC(sum))SPLICE_SITE_USAGE: gene body; max (abs(diff)) 0.80<br>RNA_SEQ: gene exons; active allele mean<br>0.70<br>0.5 Tissue weighted mean auROC0.6 0.7 0.8 Spearman ρ (signed)<br>0.80<br>f Effect of eQTL-TSS distance g Sign accuracy vs Recall 0.70 0.73<br>1.0 0.60 0.61<br>1 0.9 Distance0–3 kb 0.500.40<br>3–v12 kb<br>1e-2 Observed  0.8 12–35 kb 1.00 eQTLs recovered<br>(aFC) >35 kb<br>Predicted  0.7 0.75 AlphaGenome<br>1e-4 (AlphaGenome)Predicted  0.6 Quantilethreshold0.9973 0.500.25 0.490.44 Borzoi (distilled)<br>(Borzoi) 0.00 0.25 0.50 0.75 1.00 0.00 Ensemble<br>1e1 1e3 1e5 0.90 0.93 0.96 0.99<br>Fraction of causal eQTL scored<br>Distance between eQTL and eGene TSS Quantile threshold<br>All Insertion Deletion Δ=11<Δ<=4 4<Δ<br>All 0–3kb 3–12kb 12–35kb >35kb PLSdELSCTCF-boundpELSAny CCRE3 prime UTR VTGIs dsQTL5 prime UTR VTGPromoter flanking region TGIntron VTGPromoter TG PLS TGTssA TGTssAFlnk TG All<br>AlphaGenome (distilled)<br>0.80 0.75 0.91 0.84 0.77 0.77 0.70 0.73 0.73 0.77 0.68 0.64 0.82 0.65 0.65 0.73 0.69 0.64 0.81 0.73 0.64 0.75 0.78 0.77 0.71<br>0.66 0.58 0.63 0.67 0.61 0.57 0.46 0.52<br>mean auROC<br>Tissue-weighted mean auROC Tissue-weighted mean aurROC Tissue-weighted<br>0.71<br>0.49 0.39 0.24 0.57 0.43 0.44 0.32 0.10 0.36 0.38 0.19 0.26 0.14 0.12 0.45 0.29 0.23 0.54 0.28 0.26 0.38 0.29 0.22 0.55 0.48 0.24 0.40 –0.13 0.04 0.43 0.40 0.34<br>Tissue-weighted mean Spearman ρ Tissue-weighted mean Spearman ρ<br>0.68 0.69 0.63 0.74 0.71 0.68 0.74 0.74 0.68 0.69 0.71 0.65 0.64 0.65 0.58 Tissue-weighted mean Spearman ρ<br>Tissue-weighted mean auROC 0.52 0.51 0.49 0.46 0.51<br>0.77 0.78 0.75 0.72 0.81 0.79 0.76 0.70 0.74 0.74 0.68 0.69 0.71 0.65 0.64 0.66<br>0.59<br>Tissue-weighted mean auROC 0.54 0.52 0.54 Tissue-weighted mean auROC<br>Predicted effect size<br>Metric value<br> foldchange2<br>Log (absolute value) Sign accuracy<br>frac. eQTLs<br>**----- End of picture text -----**<br>


Extended Data Figure 5 _|_ **Additional eQTL analysis.** Further characterization and stratification of AlphaGenome’s eQTL prediction performance. 

71 

Extended Data Figure 5 _| (continued)_ 

**(a)** Performance comparison on eQTL tasks (Coefficient Spearman R, Sign auROC, Causality auROC zero-shot, Causality RF auROC) across individual GTEx tissues (see Methods for specific scorer configurations). For zero-shot tasks, AlphaGenome’s default variant scorer is used (Methods; Fig. 4a). For the supervised causality task (’eQTL Causality (RF)’), results use the best-performing feature set (’All scorers combined’; (e)). For Borzoi comparison, the published L2_DIFF scorer across all output tracks is used. **(b)** Performance on eQTL tasks (Coefficient, Sign, Causality) stratified by distance from variant to target gene TSS, compared to Borzoi and a 1/distance baseline for the causality task. **(c)** Performance on eQTL tasks stratified by broad functional classes based on variant location. **(d)** Performance on indel eQTLs for the Sign and Coefficient tasks stratified by indel size, comparing AlphaGenome and Borzoi. **(e)** Random forest performance on the eQTL causality task using different feature sets. Horizontal bar plot compares RF performance (auROC from Fig. 4g) when trained using features derived from all scorers combined or individual modality scorers (also comparing AlphaGenome to Borzoi outputs). **(f)** Observed versus predicted eQTL log2 fold change plotted against variant-TSS distance (within 262 kb, ensuring target TSS is within receptive field context). Observed values are allelic log-fold changes from[1] were used to allow direct comparison with the scale of AlphaGenome’s predicted log-fold changes (Methods). **(g)** Sign accuracy as well as the fraction of eQTLs that pass a certain quantile-score cutoff visualized for all possible thresholds and four eQTL distance categories. The quantile score cutoff which leads to an overall (across distance-bins) sign accuracy of 90At this cutoff, sign accuracy is similar across distance categories, although recall is notably lower for distal variants. **(h)** Scatterplot comparing observed versus predicted effect sizes for 8,678 fine-mapped eQTLs filtered for high AlphaGenome prediction scores (>99th percentile of common variants). **(i)** Relationship between AlphaGenome’s quantile score threshold (x-axis; Methods) and the resulting performance (y-axis) for eQTL Sign accuracy and Coefficient Spearman R tasks. 

72 

**==> picture [460 x 605] intentionally omitted <==**

**----- Start of picture text -----**<br>
a Alternative polyadenylation prediction b Polyadenylation variant scoring<br>Spearman ρ pA sites<br>AlphaGenome = 0.894<br>5 Borzoi = 0.790  Gene P D<br>0 REF D 1.0 D/P 1.3 LOG2 ABS 0.4<br>P 0.75<br>Variant<br>–5 P D ALT – REF – 1.6<br>–10 D 1.0 D/P LOG2 ABS<br>ALT 4.0 2.0<br>P 0.25<br>–15<br>–15 –10 –5 0 5<br>Observed coverage ratio<br>ALT<br>c Cultured fibroblasts d REF<br>3.0 TP53<br>chr17:7668434:T>G<br>2.5 Obs 2 #REF/REF: 20 #REF/ALT: 9<br>0<br>2.0<br>Pred 2<br>1.5 0<br>7667 7668 7669 7670 7671 7672<br>1.0 REF 42 chr17:7668434:T>G<br>0.5 0<br>4<br>ALT 2<br>0.0 0<br>chr17 7668434 T G 0 10 20 30 40 50 60<br>e Brain putamen basal ganglia f<br>3.0 ACO1 RIGI<br>chr9:32455322:C>T<br>2.5 Obs 0.5 #REF/REF: 20 #ALT/ALT: 20<br>0.0<br>2.0<br>0.5<br>Pred<br>1.5 0.0<br>4000 5000 6000 7000 8000 9000<br>1.0 REF 0.750.50 chr9:32455322:C>T<br>0.25<br>0.5<br>ALT 0.750.50 [0]<br>0.0 chr9 32455322 C T 0.250 290 300 310 320 330 340 350<br>g Liver h<br>3.0 PMP22<br>chr17 15229797 A G<br>1 #REF/REF: 20 #REF/ALT: 13<br>0<br>Obs<br>2<br>0.04 Pred 0 15228 15229 15230 15231 15232 15233<br>0.02 REF 0.20.1 chr17:15229797:A>G<br>0.0<br>0.00 ALT 0.20.1<br>chr17 15229797 A G 0.0 770 780 790 800 810 820 830<br>i Heart Left ventricle j<br>3.0 ADORA2B ZSWIM7<br>chr17:15976596:C>T<br>2.5<br>Obs 2 #REF/REF: 20 #ALT/ALT: 20<br>2.0 0<br>2<br>Pred 1<br>1.5 0<br>15975 15976 15977 15978 15979 15980<br>1.0<br>REF 1.51.0 chr17:15976596:C>T<br>0.5 0.5<br>0<br>0.0 ALT 1.51.00.5<br>chr17 15976596 C T 0<br>560 570 580 590 600 610 620 630<br>Predicted coverage ratio<br>paQTL score per tissue<br>paQTL score per tissue<br>paQTL score per tissue<br>paQTL score per tissue<br>**----- End of picture text -----**<br>


Extended Data Figure 6 _|_ **Improved prediction of 3’ UTR polyadenylation and paQTLs with AlphaGenome.** 

73 

Extended Data Figure 6 _| (continued)_ 

**(a)** Polyadenylation predicted vs observed coverage ratio (COVR) for each gene’s most distal and proximal PAS for Borzoi and AlphaGenome. **(b)** Polyadenylation variants scoring scheme. **(d,e)** Example of variant disrupting a polyadenylation motif in the TP53 gene. (d) Distribution of scores for the indicated variant across GTEx tissues (gray swarmplot) with the highest and lowest scoring tissues and average score highlighted (red dots). (e) Observed and predicted RNAseq for the tissues highlighted in (d), and in silico saturation mutagenesis scores (ISM) of the 72 bp flanking the variant. ISM clearly highlights the relevance of the polyadenylation motif exclusively in the reference background, where the variant does not compromise the motif. **(f,g)** As (d) and (e) but for a variant generating a new polyadenylation motif in the RIGI gene. **(h,i)** As (d) and (e) but for a paQTL with a low variant score. The variant disrupts the PAS but a cryptic one emerges nearby with limited effect on gene expression. **(j,k)** As (d) and (e) but for a failure case. AlphaGenome correctly identifies the emergence of a novel PAS but fails to correctly predict the effect on gene expression. 

74 

**==> picture [408 x 459] intentionally omitted <==**

**----- Start of picture text -----**<br>
a  Zero shot evaluation b Supervised logistic regression<br>with AlphaGenome Input x gradient<br>Input x gradient RNA-seq scorer<br>All | # EG = 10353 | # Positives = 471<br>0.8 0.749 0.733<br>0.668 1.0<br>0.6<br>0.501<br>0.8<br>0.4<br>0.2 0.6<br>0.0<br>0.4<br>AlphaGenome Borzoi AlphaGenome Borzoi<br>0.2<br>c Supervised logistic regression with<br>AlphaGenome K562 variant effect scores<br>0.0<br>All | # EG = 10353 | # Positives = 471 0.0 0.2 0.4 0.6 0.8 1.0<br>Recall<br>1.0<br>auPRC Feature set<br>0.7810 rE2G extended with AlphaGenome features<br>0.8 0.7471 AlphaGenome features only<br>0.7453 TSS distance with AlphaGenome features<br>0.7600 rE2G extended<br>0.6 0.6191 ABC features only<br>0.4247 TSS distance<br>0.4 d Effect of enhancer-TSS distance on model predictions<br>100<br>0.2<br>0.0<br>0.0 0.2 0.4 0.6 0.8 1.0<br>10<br>Recall<br>auPRC Feature set<br>0.7841 rE2G extended with AlphaGenome features<br>0.7446 AlphaGenome features only<br>1<br>0.7590 TSS distance with AlphaGenome features<br>0.7600 rE2G extended<br>0.6191 ABC features only<br>Observed<br>0.4247 TSS distance<br>Predicted (AlphaGenome) 0.1<br>Predicted (Borzoi) 1e3 1e4 1e5<br>Distance between Enhancer and TSS<br>auPRC<br>Precision<br>Precision<br>  Change in expression (%) due to enhancer knockdown<br>**----- End of picture text -----**<br>


Extended Data Figure 7 _|_ **AlphaGenome improves enhancer-gene linking using input gradients and shows enhanced sensitivity to distal enhancers. (a)** Zero-shot performance of AlphaGenome and Borzoi on the ENCODE-rE2G benchmark. Bars indicate the area under the precision-recall curve (auPRC) for predicting enhancer-gene links. Two scoring methods derived from each model were evaluated: input gradient scores and RNA-seq variant effect scores. **(b)** Impact of incorporating AlphaGenome’s input gradient score as a feature in the ENCODE-rE2G extended logistic regression model, evaluated on the ENCODE-rE2G benchmark. ENCODE-rE2G is a logistic regression model trained to predict enhancer-gene interactions from features[2] . Precision-recall curves are shown, colored by the feature sets used for training the regression model (auPRC values indicated in the legend). Feature sets are: 

- _rE2G extended with AlphaGenome features_ : All ENCODE-rE2G extended model features plus a single AlphaGenome’s input x gradient score. 

- _AlphaGenome features only_ : The AlphaGenome input x gradient score alone. 

- _TSS distance with AlphaGenome features_ : AlphaGenome input x gradient score plus the distance to TSS feature. 

- _rE2G extended_ : All features from the ENCODE-rE2G extended model[2] . 

- _TSS distance_ : Distance to TSS feature from[2] . 

- _ABC features only_ : Subset of ’rE2g extended’, with only features related to the Activity-By-Contact (ABC) model[2] . 

75 

Extended Data Figure 7 _| (continued)_ 

**(c)** Precision-recall curves for the ENCODE-rE2G benchmark, similar to panel (b), evaluating the ENCODE-rE2G extended regression model with different feature sets. Area under the precision-recall curve (auPRC) values for the different feature sets are indicated in the legend. In this configuration, ‘AlphaGenome features’ consist of a more comprehensive set of K562 cell line-specific variant effect scores. These include Allele-Specific Activity Scores (AAS) and variant effect scores calculated as the difference between alternate (ALT) and reference (REF) allele predictions (ALT-REF Diff scores). These scores were derived from AlphaGenome for the following genomic assays: 

- RNA-seq of the target gene 

- ChIP-TF EP300 

- ChIP-Histone H3K27ac 

- CAGE 

- PRO-cap 

- H1-ESC contact maps 

**(d)** Relationship between enhancer perturbation effects (ENCODE-rE2G dataset[2] ) and enhancer-promoter distance. The scatter plot shows experimentally observed percentage changes in gene expression upon enhancer knockout (grey points and trend line) versus the genomic distance between the enhancer and the target gene’s Transcription Start Site (TSS). Overlaid are trend lines for AlphaGenome’s (AG, dark blue) and Borzoi’s (green) predictions of these expression changes, derived from their respective model input gradient scores. Each point corresponds to a validated enhancer-gene pair 

76 

**==> picture [434 x 237] intentionally omitted <==**

**----- Start of picture text -----**<br>
a Zero-shot performance of cell-matched DNase b LASSO regression on DNase predictions c LASSO regression on composite scorers<br>Pearson  r : DNase Pearson  r : DNase  Pearson  r : Pearson  r :<br>DNase+ChIPseq+RNAseq DNase+CAGE<br>Scorer: Borzoi Scorer: Enformer<br>Cell type match: Borzoi Cell type match: Enformer Cell type matched Cell type agnostic DNase(4000bp), ChIPseq (4000bp) DNase(512bp)<br>Scorer: Borzoi DNase (4000bp width) RNAseq (exon sum) CAGE (512bp)<br>1.0 1.0 1.0<br>AlphaGenome  r :   AlphaGenome  r :   AlphaGenome  r :   AlphaGenome  r :   AlphaGenome  r :   AlphaGenome  r :<br>0.8 0.553 0.547 0.8 0.585 0.628 0.8 0.653 0.624<br>0.6 0.6 0.6<br>0.4 0.4 0.4<br>0.2 ChromBPNet  r : ChromBPNet  r : 0.2 Borzoi  r : Borzoi r: 0.2 Borzoi r: Enformer r:<br>0.0 0.544 0.544 0.0 0.570 0.572 0.0 0.599 0.555<br>0.0 0.2 0.4 0.6 0.8 1.0 0.0 0.2 0.4 0.6 0.8 1.0 0.0 0.2 0.4 0.6 0.8 1.0 0.0 0.2 0.4 0.6 0.8 1.0 0.0 0.2 0.4 0.6 0.8 1.0 0.0 0.2 0.4 0.6 0.8 1.0<br>ChromBPNet ChromBPNet Borzoi Borzoi Borzoi Enformer<br>Scorer: AlphaGenome  Scorer: Enformer<br>Cell type match: Borzoi Cell type match: Enformer Cell type matched Cell type agnostic DNase(501bp), ChIPseq (2000bp) DNase(512bp)<br>Scorer: AlphaGenome DNase (501bp width) RNAseq (exon sum) CAGE (512bp)<br>1.0 1.0 1.0<br>AlphaGenome r:   AlphaGenome  r :   AlphaGenome  r :   AlphaGenome  r :   AlphaGenome  r :   AlphaGenome  r :<br>0.8 0.562 0.555 0.8 0.595 0.645 0.8 0.662 0.613<br>0.6 0.6 0.6<br>0.4 0.4 0.4<br>0.2 Borzoi r: Enformer  r : 0.2 Borzoi  r : Borzoi r: 0.2 Borzoi r: Borzoi r:<br>0.0 0.550 0.511 0.0 0.575 0.582 0.0 0.606 0.549<br>0.0 0.2 0.4 0.6 0.8 1.0 0.0 0.2 0.4 0.6 0.8 1.0 0.0 0.2 0.4 0.6 0.8 1.0 0.0 0.2 0.4 0.6 0.8 1.0 0.0 0.2 0.4 0.6 0.8 1.0 0.0 0.2 0.4 0.6 0.8 1.0<br>Borzoi Enformer Borzoi Borzoi Borzoi Borzoi<br>F9 GP1BB HBB HBG1 HNF4A IRF4 IRF6 LDLR MSMB MYC PKLR SORT1 TERT TERT ZFAND3<br>(GBM) (HEK293T)<br>AlphaGenome AlphaGenome AlphaGenome<br>AlphaGenome AlphaGenome AlphaGenome<br>**----- End of picture text -----**<br>


Extended Data Figure 8 _|_ **AlphaGenome performance on the CAGI5 MPRA challenge.** Comparison of models predicting the effects of regulatory variants on gene expression using CAGI5 MPRA data. **(a)** Pairwise comparisons of zero-shot, cell-type matched performance using raw DNase model outputs. Scatter plots show per-gene or per-context Pearson correlations. AlphaGenome shows comparable or slightly improved performance compared to Enformer, ChromBPNet, and Borzoi Ensemble based on overall correlations across compared loci (details in plot annotations; cell-type matching strategy adapted from Enformer/Borzoi papers, see Methods). Note that ChromBPNet only reports performance for TERT-HEK293T, thus TERT-GBM is excluded in the AlphaGenome vs ChromBPNet comparison. **(b)** Pairwise comparisons of cell-type matched (see a) and cell type agnostic performance using LASSO regression on spatially summed DNase features (Methods). Comparison of the original Borzoi scorer (upper row) and AlphaGenome recommended scoring strategy (bottom row). AlphaGenome outperforms Borzoi in all settings and shows the lack of need for cell type matching when applying lasso regression. **(c)** Pairwise comparisons of cell-type agnostic performance using LASSO regression with different input features: left column shows the composite scorer described in Borzoi (DNase + Histone ChIPseq + RNA), right column sows the composite scorer described in Enformer (DNase + CAGE). AlphaGenome generally outperforms Enformer and Borzoi for all input feature settings. 

77 

**==> picture [431 x 439] intentionally omitted <==**

**----- Start of picture text -----**<br>
a  Hypoalphalipoproteinemia chr11:116837649:T>G b  Hemoglobin H disease chr16:173694:A>G<br>APOA1 HBA2<br>2.5<br>Heart RNA (–) PBMC RNA (–) 10<br>0.0 0<br>5750 6000 6250 6500 6750 7000 7250 7500 7750 172600 172800 173000 173200 173400 173600 173800<br>chr11:116835649-116837800 (2.1 kb) chr16:172600-173800 (1.2 kb)<br>REF<br>ALT REF REF<br>c  N-acetylglutamate synthase deficiency (Hyperammonemia) d  Sideroblastic anemia<br>chr17:44001600:C>A chrX:55028202:A>G<br>NAGS ALAS2<br>HNF1A HepG2 ChIP 500 GATA2 K562 ChIP 2500<br>0 0<br>HepG2 ATAC 10 TAL1 K562 ChIP 10000<br>0 0<br>Liver RNA (+) 5 K562 RNA (–) 1<br>0 0<br>4.4000 4.4002 4.4004 4.4006 4.4008 4.4010 5.5010 5.5015 5.5020 5.5025 5.5030<br>chr17:44000000-44010000 (10 kb) chrX:55008202-55033202 (25 kb)<br>REF REF<br>HNF1A GATA-TAL1<br>e  Malignant melanoma chr5:1295046:T>G f  Persistence of fetal hemoglobin chr11:5254983:G>C<br>TERT HBG2<br>ELF1 LCL ChIP 500 CTCF CD14+ ChIP 300200<br>0 100<br>0.1 1<br>Melanocyte RNA (–) CD14+ RNA (–)<br>0.0 0<br>1.25 1.26 1.27 1.28 1.29 5.2530 5.2535 5.2540 5.2545 5.2550 5.2555<br>chr5:1247046-1297800 (50.7 kb) chr11:5252983-5255500 (2.5 kb)<br>REF REF<br>ALT ALT<br>ELF1 CTCF<br>g  LDL cholesterol chr1:109274968:G>T h  Bone mineral density<br>chr22:45969257:G>A<br>CELSR2<br>PSRC1 WNT7B<br>CEBPA HepG2 ChIP 5000 JUNB A549 ChIP 500<br>0 0<br>0.2 25<br>Liver RNA (+) HT1080 DNASE<br>0.0 0<br>0.25<br>Liver RNA (–) 0.5 HT1080 RNA (–)<br>0.0 0.00<br>50000 55000 60000 65000 70000 75000 80000 4.591 4.592 4.593 4.594 4.595 4.596 4.597 4.598<br>chr1:109248968-109283968 (35 kb) chr22:45904257-45980000 (75.7 kb)<br>REF REF<br>JUNB<br>ALT<br>CEBPA<br>**----- End of picture text -----**<br>


Extended Data Figure 9 _|_ **Interpreting trait-affecting variants using AlphaGenome. (a)** AlphaGenome predictions for the variant chr11:116837649:T>G, previously reported to result in underexpression of APOA1 and Hypoalphalipoproteinemia[3] . The variant strongly reduces the predicted expression of the APOA1 transcript in heart tissue. ISM of the reference sequence suggests that the variant disrupts a TATA-like motif. **(b)** AlphaGenome predictions for the variant chr16:173692:A>G, previously reported to cause Hemoglobin H disease[4] . The model predicts that the variant strongly reduces the predicted expression of the HBA2 transcript. ISM of the reference sequence suggests that the variant disrupts the polyadenylation hexamer. **(c)** AlphaGenome predictions for the variant chr17:44001600:C>A, previously reported to result in reduced binding of HNF1, underexpression of NAGS and ultimately N-acetylglutamate Synthase Deficiency[5] . AlphaGenome predicts reduced binding of HNF1A, local DNA accessibility, as well as a strong reduction in expression of the NAGS transcript in liver and related cell types. ISM of the reference sequence suggests that the variant disrupts a HNF1 motif. **(d)** AlphaGenome predictions for the variant chrX:55028202:A>G, previously reported to result in reduced GATA binding and reduced expression of ALAS2, thereby possibly causing Sideroblastic Anemia[6] . The model predicts reduced binding of GATA factors (GATA2 shown), as well as TAL1, and drastically reduced expression of the ALAS2 transcript in K562. ISM of the reference sequence suggests that the variant disrupts a GATA-TAL composite motif. 

78 

Extended Data Figure 9 _| (continued)_ 

**(e)** AlphaGenome predictions for the variant chr5:1295046:T>G, previously reported to cause TERT overexpression associated with malignant melanoma[7] . AlphaGenome predicts increased binding of ETS factors (ELF1 shown) and a significant increase in TERT expression in melanocytes. Comparing the ISM around the reference and alternative alleles suggests that the variant creates an ETS factor binding motif. **(f)** AlphaGenome predictions for the variant chr11:5254983:G>C, previously implicated in hereditary persistence of fetal hemoglobin[8] . The model predicts increased CTCF binding, as well as increased HBG2 expression (shown for CD14+ monocytes). Comparing the ISM around the reference and alternative alleles suggests that the variant creates a CTCF binding motif. **(g)** AlphaGenome predictions for the variant rs12740374, previously found to be associated with low-density lipoprotein cholesterol levels[9] . Additionally, the variant is a plasma pQTL for CELSR2, as well as GTEx eQTL for CELSR2 and PSRC1[10][,][11] . Consistent with the observed molecular QTL effects, AlphaGenome predicts increased expression of both of these genes in liver tissue. Moreover the model predicts increased CEBP binding on the alternative allele. Comparing the ISM around the reference and alternative alleles suggests that the variant creates a CEBP binding motif. **(h)** AlphaGenome predictions for the variant, rs570639864 previously found to be associated with reduced bone mineral density[12] . AlphaGenome predicts decreased binding of JUN/FOS factors (JUNB shown), as well as a strong reduction in expression of WNT7B, a gene implicated in bone formation[13] . ISM of the reference sequence suggests that the variant disrupts a JUN/FOS motif. 

79 

## **Supplementary Information** 

80 

**==> picture [431 x 603] intentionally omitted <==**

**----- Start of picture text -----**<br>
a Brain-specific exon in CAMK2B b Brain-specific exon in SH3GLB2<br>CAMK2B SH3GLB2<br>Brain Cerebellum (–) 3.83 1.7 PSI = 0.363.0 Brain Cerebellum (–) 1.61 0.45<br>4.24 1.44<br>PSI = 0.77<br>0.1 0.02<br>Heart Left Ventricle (–) 0.09 PSI = 0.10 Whole Blood (–) 0.13<br>PSI = 0<br>Brain Cerebellum – 0.750.25 Brain Cerebellum – 0.750.25<br>Heart Left Ventricle – 0.750.25 Whole Blood – 0.750.25<br>Obs 105 Obs 7.52.5<br>Brain Cerebellum Pred 105 Brain Cerebellum Pred 7.52.5<br>Obs 105 Obs 7.52.5<br>Heart Left Ventricle Pred 105 Whole Blood Pred 7.52.5<br>4.4235 4.4236 4.4237 4.4238 4.4239 4.4240 2000 2500 3000 3500 4000 4500<br>chr7:44234577-44240806 (6.2 kb) 1e7 chr9:129011949-129014510 (2.5 kb) +1.29018<br>c Brain-specific exon in MAPKBP1 d Brain-specific exon in CLTB<br>МАРКВР1 C LTB<br>0.73 3.7 PSI = 0.84 4.18<br>0.92<br>Brain Cerebellum (+) Brain Cerebellum (–) 0.76<br>0.56<br>PSI = 0.41 0.09 PSI = 0.37 0.14<br>0.03<br>Whole Blood (+) Whole Blood (–) 0.2<br>PSI = 0<br>Brain Cerebellum + 0.250.75 Brain Cerebellum – 0.750.25<br>Whole Blood + 0.500.25 Whole Blood – 0.750.25<br>Obs 31 Obs 155<br>Brain Cerebellum Pred 31 Brain Cerebellum Pred 155<br>Obs 31 Obs 155<br>Whole Blood 3 Whole Blood 15<br>Pred 1 Pred 5<br>100 200 300 400 500 600 3000 4000 5000 6000 7000<br>chr15:41813030-41813647: (600 bp) +4.18137 chr5:176392846-176397706 (4.9 kb) +1.76398<br>e Missed muscle-specific exon in SLC25A3  f Missed mutually exclusive exons in PKM<br>SL C25A3 PKM<br>0.59 7.19 6.45 PSI = 0.77 6.05<br>Muscle Skeletal (+) 4.11 PSI = 0.90 6.57 Muscle Skeletal (–) 1.88<br>Whole Blood (+) 1.5 PSI = 1 3.22 Whole Blood (–) 5.24 3.78 PSI = 0.87 2.63<br>0.48<br>Muscle Skeletal + 0.750.25 Muscle Skeletal – 0.750.25<br>Whole Blood + 0.750.25 Whole Blood – 0.750.25<br>Muscle Skeletal Obs 4020 Muscle Skeletal Obs 5025<br>Pred 4020 Pred 5025<br>Obs 4020 Obs 5025<br>Whole Blood Pred 4020 Whole Blood Pred 5025<br>4000 4500 5000 5500 6000 6500 7000 7500 8000 1000 2000 3000 4000 5000 6000<br>chr12:98594000-98598000: (4 kb) +9.859e7 chr15:72200489-72206850 (6.4 kb) +7.227<br>g Missed heart-specific exon in TTN h Missed exon skipping in MARK4<br>TTN MARK4<br>Heart Left Ventricle (–) 0.02 0.01 0.02 Brain Cerebellum (+) 4.91 PSI = 0.60 3.39<br>PSI = 0.5 5.4<br>Muscle Skeletal (–) 0.23 0.1 0.23 Whole Blood (+) 0.08 PSI = 0.72 0.13<br>PSI = 0.53 0.04<br>Heart Left Ventricle – 0.40.2 Brain Cerebellum + 0.750.25<br>Muscle Skeletal – 0.40.2 Whole Blood + 0.750.25<br>Obs 7.5 Obs 3<br>Heart Left Ventricle 2.5 Brain Cerebellum 1<br>Pred 7.52.5 Pred 31<br>Muscle Skeletal ObsPred 7.52.57.52.5 Whole Blood ObsPred 3131<br>36000 38000 40000 42000 44000 8000 8250 8500 8750 9000 9250 9500 9750<br>chr2:178735582-178745421 (9.8 kb) +1.7878 chr19:45297855-45299910 (2 kb) +4.5297<br>Splice junctions Splice site usage RNA-SEQ<br>**----- End of picture text -----**<br>


Supplementary Figure 1 _|_ **Examples of AlphaGenome predictions for tissue-specific alternative splicing.** 

81 

Supplementary Figure 1 _| (continued)_ 

**(a)** Panels illustrate both successful predictions and specific challenges/failure modes. Coordinates are hg38. AlphaGenome generally predicts differential splice site usage and splice junction patterns across tissues, with failures typically involving missed predictions of specific tissueregulated exon inclusion or skipping events. Measured data from GTEx. Predicted and observed RNA-seq, predicted splice site usage, and splice junctions surrounding an alternative exon (chr7:44239589-44239663) in CAMK2B, exhibiting differential splicing between neuronal and non-neuronal tissues[14] . **(b-d)** Additional examples of predicted splicing patterns around alternative exons exhibiting neuronal vs non-neuronal splicing[14] in: (b) SH3GLB2 (chr9:129013008-129013019), (c) MAPKBP1 (chr15:41813330-41813347), and (d) CLTB (chr5:176396479176396532). **(e)** Failure case: Predictions surrounding an alternatively spliced exon in SLC25A3. AlphaGenome fails to predict the observed inclusion of the muscle-specific exon. **(f)** Failure case: Predictions surrounding mutually exclusive exons in PKM. AlphaGenome erroneously predicts the inclusion of both exons in Muscle and Blood tissues where only one is expected. **(g)** Failure case: Predictions surrounding exons 49 and 50 of TTN. AlphaGenome fails to predict the observed inclusion of the heart-specific exon 49. **(h)** Failure case: Predictions surrounding an alternative exon (chr19:45298143-45298222) in MARK4. AlphaGenome fails to predict the observed exon skipping event in Blood relative to neuronal tissues[14] . 

82 

**==> picture [459 x 589] intentionally omitted <==**

**----- Start of picture text -----**<br>
a MAP2  RNA-seq (+ strand) b ACTN3  RNA-seq (+ strand) c BHMT  RNA-seq (+ strand)<br>Transcripts: MAP2 ACTN3 BHMT<br>10 2.5 5<br>(CL:0000127)Astrocyte ObsPred 100 Astrocyte ObsPred 0.02.5 Astrocyte ObsPred 05<br>0 0.0 0<br>10 2.5 5<br>Smooth muscle Obs 0 Smooth Obs 0.0 Smooth Obs 0<br>(CL:0000192) Pred 10 muscle Pred 2.5 muscle Pred 5<br>0 0.0 0<br>Skeletal muscle(UBERON:0001134) ObsPred 10100 Skeletalmuscle ObsPred 2.50.02.5 Skeletalmuscle ObsPred 505<br>0 0.0 0<br>Frontal cortex(UBERON: Obs 100 Frontal Obs 2.50.0 Frontal Obs 50<br>0001870) Pred 10 cortex Pred 2.5 cortex Pred 5<br>0 0.0 0<br>Cerebellum Obs 10 Obs 2.5 Obs 5<br>(UBERON:0002037) Pred 100 Cerebellum Pred 0.02.5 Cerebellum Pred 05<br>0 0.0 0<br>Liver Obs 10 Obs 2.5 Obs 5<br>(UBERON: 0 Liver 0.0 Liver 0<br>0002107) Pred 10 Pred 2.5 Pred 5<br>0 0.0 0<br>Kidney Obs 10 Obs 2.5 Obs 5<br>(UBERON:0002113) Pred 100 Kidney Pred 0.02.5 Kidney Pred 05<br>0 0.0 0<br>2.094 2.095 2.096 2.097 2.098 6.6545 6.6550 6.6555 6.6560 6.6565 7.9110 7.9115 7.9120 7.9125 7.9130<br>chr2:209316953-209841241 (524kb)  chr11:66542364-66567364 (25kb)  chr5:79109548-79134548 (25kb)<br>d RPS18  RNA-seq (+ strand) e TFRC  gene expression (– strand) g KLF1 g ene expression (– strand)<br>RPS18 TFRC KLF1<br>Astrocyte ObsPred 10010000 (EFO:0002067)RNA-seqK562 ObsPred 252500 RNA-seqCaco-2 ObsPred 5050<br>SkeletalSmoothmusclemuscle ObsPredObsPred 1001001001000000 (EFO:0002067)(EFO:0002067)PRO-capCAGEK562K562 ObsPredObsPred 100001000050005000000040000 50000 60000 70000 80000 PRO-capRNA-seqCaco-2K562 ObsPredObsPred 25025050500<br>Frontal Obs 1000 chr3:196039331-196089331 (50kb) 2500<br>cortex Pred 1001000 f Gene expression (– strand) NFE2 PRO-capK562 ObsPred 2500<br>CerebellumKidneyLiver ObsPredObsPredObsPred 100100100100100000000 2000 3000 4000 5000 6000 7000 (EFO:0002067)(EFO:0002067)(EFO:0002067)PRO-capRNA-seqCAGEK562K562K562 ObsPredObsPredObsPred 1000100025002500101000000 Caco-2CAGECAGEK562 ObsPredObsPred 200020002000200000000  chr19:12883311-12888311 (5kb)4000 5000 6000 7000 8000<br>0<br>chr6:33271293-33277293 (6kb) 5.42900 5.42950 5.42975 5.43025<br>chr12:54289062-54304062 (15kb)<br>h UnderPredicting RNA-seq (+ strand) i OverPredicting RNA-seq (+ strand) j Incorrect RNA-seq tissue specificity (- strand)<br>ALB MRPL23 MYH2<br>RNA-seqLiver ObsPred 250025000 AstrocyteRNA-seq ObsPred 10100 (UBERON:Skeletalmuscle ObsPred 10100<br>0 0 0001134) 0<br>7.33957.34007 .34057 .34107 .34157 .34207 .3425 1.946 1.948 1.950 1.952 1.954 1.956 1.958 10<br>chr4:73392914-73425682 (32kb) chr11:1945000-1958000 (13kb) Skeletalmuscle Obs 0<br>TF NEFL (CL:0000515)Myoblast Pred 100<br>200 2.5 10<br>RNA-seqLiver ObsPred 2000 AstrocyteRNA-seq ObsPred 0.02.5 (UBERON:Heart ObsPred 100<br>1.33741.337510 .33761 .33771 .33781 .33791 .3380 0.0 2.49475 2.49525 2.49550 2.49600 0000948) 0 1.0520 1.0530 1.0535 1.0540 1.0550<br>chr3:133738572-133804108 (65kb) chr8:24945645-24962029 (16kb) chr17:10517923-10552923 (35kb)<br>**----- End of picture text -----**<br>


Supplementary Figure 2 _|_ **Examples of AlphaGenome gene expression predictions.** Observed (obs) versus predicted (pred) signals for various expression-related assays across different genomic loci (hg38 coordinates) and tissues/cell types, illustrating both successful predictions and limitations. AlphaGenome generally captures expression patterns across multiple expression assays (RNA-seq, CAGE, PRO-cap), with failures typically involving underprediction of signal magnitude and errors in tissue specificities. 

83 

Supplementary Figure 2 _| (continued)_ 

**(a)** Accurate prediction of _MAP2_ (Microtubule Associated Protein 2) expression in brain tissues (frontal cortex, cerebellum) but absence in astrocytes. **(b)** Accurate prediction of _ACTN3_ (Actinin Alpha 3) expression specifically in skeletal muscle tissue. **(c)** Accurate prediction of _BHMT_ (Betaine-Homocysteine S-Methyltransferase) expression in liver and kidney tissues. **(d)** Prediction for the housekeeping gene _RPS18_ (Ribosomal Protein S18). The RNA-seq expression patterns are largely correct, but signal magnitude is underestimated across tissues. **(e)** Example of multi-output type expression analysis (RNA-seq, CAGE, PRO-cap shown) for _TFRC_ (Transferrin Receptor) in K562 cells. Predicted signal output shapes are accurate but magnitudes are underestimated. **(f)** Additional multi-output type expression analysis example for _NFE2_ (Nuclear Factor, Erythroid 2) in K562 cells. **(g)** Multi-output and multi-tissue expression analysis for _KLF1_ (KLF Transcription Factor 1), correctly predicting high expression in K562 but absence in Caco-2 cells. **(h)** Failure cases: Significant underprediction of RNA-seq signal for liver-specific genes _ALB_ (Albumin) and _TF_ (Transferrin). **(i)** Failure cases: Significant overprediction of _MRPL23_ (Mitochondrial Ribosomal Protein L23) and _NEFL_ (Neurofilament Light Chain) RNA-seq signal in astrocytes. **(j)** Failure case: Incorrect tissue-specificity predicted for _MYH2_ (Myosin Heavy Chain 2), showing slight underprediction in skeletal muscle alongside overprediction in skeletal muscle myoblasts and heart tissue. 

84 

**==> picture [457 x 578] intentionally omitted <==**

**----- Start of picture text -----**<br>
a Active marks and TFs in leukemia vs healty lymphocyte lines b Active marks and TFs across cell types<br>IL4I1 SIGLEC11<br>17 NUP62<br>CD47 IFT57 ATF5<br>K562 ObsPred 500500 MCF7 ObsPred 500500<br>GM12878 ObsPred 500500 GM12878 ObsPred 500500<br>K562 ObsPred 100000100000 MCF7 ObsPred 5000050000<br>GM12878 ObsPred 100000100000 GM12878 ObsPred 5000050000<br>K562 ObsPred 2500025000 MCF7 ObsPred 1000010000<br>GM12878 ObsPred 2500025000 GM12878 ObsPred 1000010000<br>K562 ObsPred 2500025000 MCF7 ObsPred 5000050000<br>GM12878 ObsPred 2500025000 GM12878 ObsPred 5000050000<br>K562 ObsPred 2000020000 MCF7 ObsPred 5000050000<br>GM12878 ObsPred 2000020000 GM12878 ObsPred 5000050000<br>GM12878K562 ObsPredObsPred 100000100000100000100000 1.0804 1.0806 1.0808 1.0810 1.0812 1.0814 1.0816 GM12878MCF7 ObsPredObsPred 20001000200010002000100020001000 4.988 4.989 4.990 4.991 4.992 4.993 4.994 4.995<br>Chromosome position; interval=chr3:108022596-108166418:. 1e8 Chromosome position; interval=chr19:49870900-49958228:. 1e7<br>ENCODE cCRE: K562 GM12878 ENCODE cCRE: MCF7 GM12878<br>c Active enhancers and promoter marks in different cancer cell lines d Repressive marks and RNA Pol II across cell types<br>GAPDH NOP2 UNC5CLTSPO2APOBEC2OARD1NFYA TREML1TREM2 TREML2 TREML4 TREM1<br>HepG2K562 ObsPredObsPred 500500500500 IMR90H1 ObsPredObsPred 500500500500<br>HepG2K562 ObsPredObsPred 50000500005000050000 IMR90H1 ObsPredObsPred 10000100001000010000<br>HepG2K562 ObsPredObsPred 100000100000100000100000 IMR90H1 ObsPredObsPred 10000100001000010000<br>HepG2K562 ObsPredObsPred 25000250002500025000 IMR90H1 ObsPredObsPred 5000500050005000<br>HepG2K562 ObsPredObsPred 25000100001000010000 IMR90H1 ObsPredObsPred 50000500005000050000<br>HepG2K562 ObsPredObsPred 50000500005000050000 IMR90H1 ObsPredObsPred 25000250002500025000<br>6.50 6.52 6.54 6.56 6.58 6.60 4.090 4.095 4.100 4.105 4.110 4.115 4.120 4.125<br>Chromosome position; interval=chr12:6487367-6603016:. 1e6 Chromosome position; interval=chr6:40889037-41286341:. 1e7<br>ENCODE cCRE: HepG2 K562<br>e Incorrect prediction of repressive marks and RNAPol II f Incorrect prediction of active enhancers and promoter marks<br>HOXA1HOXA2HOXA3HOXA4HOXA5HOXA6HOXA7HOXA9HOXA10HOXA11 EVX1 IGF2 INS-IGF2 INS TH<br>IMR90H1 ObsPredObsPred 2000200020002000 HepG2K562 ObsPredObsPred 250250250250<br>IMR90 ObsPred 100000100000 HepG2 ObsPred 2500025000<br>H1 ObsPred 100000100000 K562 ObsPred 2500025000<br>IMR90 ObsPred 1000010000 HepG2 ObsPred 5000050000<br>H1 ObsPred 1000010000 K562 ObsPred 5000050000<br>IMR90 ObsPred 50005000 HepG2 ObsPred 1000010000<br>H1 ObsPred 50005000 K562 ObsPred 1000010000<br>IMR90 ObsPred 2500025000 HepG2 ObsPred 1000010000<br>H1 ObsPred 2500025000 K562 ObsPred 1000010000<br>IMR90 ObsPred 5000050000 HepG2 ObsPred 5000050000<br>H1 ObsPred 5000050000 K562 ObsPred 5000050000<br>2.69 2.70 2.71 2.72 2.73 2.13 2.14 2.15 2.16 2.17<br>Chromosame position; interval=chr7:26896953-27348446:. 1e7 Chromosome position; interval=chr11:2123899-2170127:. 1e6<br>ENCODE cCRE: HepG2 K562<br>ATACseq ATACseq<br>H3K27Ac H3K27Ac<br>EP300 ATF7<br>JUND ZNF217<br>YY1 EP300<br>NRF1 CTCF<br>ATACseq DNase<br>H3K27Ac H3K27me3<br>H3K4me3 H3K9me3<br>H3K4me1 H4K20me3<br>Pol II<br>H3K36me3<br>Pol II CEPBP<br>DNase ATACseq<br>H3K27me3 H3K27Ac<br>H3K9me3 H3K4me3<br>H4K20me3 H3K4me1<br>Pol II<br>H3K36me3<br>CEPBP Pol II<br>**----- End of picture text -----**<br>


Supplementary Figure 3 _|_ **AlphaGenome prediction examples for chromatin tracks.** Comparison of predicted (pred) and observed (obs) epigenetic features and transcription factor (TF) binding profiles on held-out genomic locations (hg38), illustrating capabilities and limitations. AlphaGenome is broadly accurate at predicting diverse chromatin landscapes, including accessibility, histone modifications, and protein binding, often capturing cell-type specific patterns seen across lineages. Observed prediction failures typically involve underpredicting expected signal magnitude or presence in specific contexts, rather than placing marks in incorrect locations. 

85 

Supplementary Figure 3 _| (continued)_ 

**(a)** Differential regulatory landscape at the _CD47_ locus between K562 (leukemia) and GM12878 (lymphoblastoid) cell lines. Despite shared lymphoid origin and _CD47_ expression, AlphaGenome correctly captures cell-line-specific differences in TF binding, EP300 DNA-binding cofactor occupancy, and histone modifications in the proximal regulatory region. **(b)** Cell-type-specific predictions at the _IL4I1_ (Interleukin 4 Induced 1) locus. AlphaGenome accurately recapitulates chromatin accessibility and TF binding in GM12878 versus MCF7 (breast cancer) cells. **(c)** Active transcription marks at the ubiquitously expressed housekeeping gene _GAPDH_ (Glyceraldehyde-3-Phosphate Dehydrogenase). AlphaGenome correctly predicts patterns for both broad and sharp active chromatin marks, as well as RNA Polymerase II binding. **(d)** Prediction of an active _NFYA_ (Nuclear Transcription Factor Y Subunit Alpha) promoter region embedded within heterochromatin. AlphaGenome accurately predicts the overall chromatin landscape, including broad flanking repressive marks. **(e)** Failure case: Developmentally regulated _HoxA_ (Homeobox A) cluster. AlphaGenome correctly predicts the repressed state in H1 human embryonic stem cells but fails to capture the activation of the anterior part of the cluster in IMR90 fibroblasts. **(f)** Failure case: Liver-specific gene regulation at the _IGF2_ (Insulin Like Growth Factor 2) locus. While correctly predicting inactivity in non-expressing K562 cells, AlphaGenome fails to predict expression-associated histone modifications and RNA Polymerase II binding in expressing HepG2 liver cancer cells. 

86 

**==> picture [452 x 228] intentionally omitted <==**

**----- Start of picture text -----**<br>
a Base pair precision exon boundary prediction in Frontal cortex b Base pair precision exon boundary prediction in Skeletal muscle<br>ENST00000199940, exon 3 ENST00000513398, exon 13<br>MAP2 ACTN3<br>Observed 105 Observed 1<br>0<br>4 1.0<br>AlphaGenome 2 AlphaGenome 0.5<br>1.0 0.4<br>Borzoi 0.5 Borzoi 0.2<br>20 40 60 80 100 120 −40 −20 0 20 40 60 80 100<br>chr2:209580010-209580125 +2.0958 × 10 [8] chr11:66559942-66560101 +6.656 × 10 [7]<br>c Base pair precision exon boundary prediction in Liver d Base pair precision exon boundary prediction in  Astrocyte<br>ENST00000274353, exon 3 ENST00000439602, exon 4<br>BHMT RPS18<br>Observed 1.00.5 Observed 100<br>0<br>0.50 30<br>AlphaGenome 0.25 AlphaGenome 2010<br>1.5 15<br>Borzoi 1.0 Borzoi 10<br>0.5 5<br>240 260 280 300 320 340 360 380 400 5940 5960 5980 6000 6020 6040 6060 6080<br>chr5:79119233-79119402 +7.9119 × 10 [7] chr6:33275939-33276091 +3.327 × 10 [7]<br>**----- End of picture text -----**<br>


Supplementary Figure 4 _|_ **AlphaGenome enables single base-pair predictions of RNA-seq coverage at exon-boundaries. (a)** Observed and predicted RNA-seq coverage for exon 3 of the _MAP2_ gene in frontal cortex tissue (same gene as in S2.2a). AlphaGenome correctly predicts the exon boundaries. Borzoi predicts RNA-seq coverage in 32 bp bins, preventing exact inference of the beginning and end of the exon. **(b)** Observed and predicted RNA-seq coverage for exon 13 of the _ACTN3_ gene in skeletal muscle tissue (c.f. S2.2b). **(c)** Observed and predicted RNA-seq coverage for exon 3 of the _BHMT_ gene in liver tissue (c.f. S2.2c). **(d)** Observed and predicted RNA-seq coverage for exon 4 of the _RPS18_ gene in astrocytes (c.f. S2.2d). 

87 

**==> picture [458 x 439] intentionally omitted <==**

**----- Start of picture text -----**<br>
a Track performance stratified by biosample type<br>Splice site usage Splice junctions RNA-seq PRO-cap CAGE<br>1.00<br>0.75<br>0.50<br>0.25<br>Human<br>0.00 Mouse<br>ATAC DNase TF ChIP-seq Histone ChIP-seq Contact maps<br>1.00<br>0.75<br>0.50<br>0.25<br>0.00<br>Biosample type<br>b Gene expression performance stratified by biosample type<br>RNA-seq gene counts<br>RNA-seq gene counts (quantile normalized and<br>(only gene-length normalized) tissue-mean subtracted)<br>1.00<br>0.75<br>0.50<br>0.25<br>0.00<br>Biosample type<br>c RNA-seq related performance stratified by data source<br>1 bp track resolution Gene resolution<br>RNA-seq gene counts RNA-seq gene counts<br>(only gene-length (quantile normalized and<br>Splice site usage Splice junctions RNA-seq normalized) tissue-mean subtracted)<br>1.00<br>0.75<br>0.50<br>0.25<br>0.00<br>ENCODE GTEx ENCODE GTEx ENCODE GTEx ENCODE GTEx ENCODE GTEx<br>RNA-seq data source<br>Cell linePrimary cell In vitro Tissue Cell linePrimary cell In vitro Tissue Cell linePrimary cell In vitro Tissue Cell linePrimary cell In vitro Tissue Cell linePrimary cell In vitro Tissue<br>differentiated cells differentiated cells differentiated cells differentiated cells differentiated cells<br>Cell linePrimary cell In vitro Tissue Cell linePrimary cell In vitro Tissue<br>differentiated cells differentiated cells<br>Pearson r<br>Pearson r<br>Pearson r<br>**----- End of picture text -----**<br>


Supplementary Figure 5 _|_ **Stratification of model performance supplementary to main Fig. 2c,d** . Model performance evaluation metrics stratified by metadata variables. **(a)** Track correlation performance (Pearson r, related to Fig. 2c) stratified by biosample type (cell line, primary cell, in vitro differentiated cells, tissue) for Human (red) and Mouse (blue). Performance is broadly consistent across types for most assays, with notable exceptions including lower performance observed for splice junctions in mouse primary cells, and for DNase-seq and ATAC-seq in cell lines compared to tissues. **(b)** Gene expression correlation performance (Pearson r, related to Fig. 2d) stratified by biosample type. Performance on both raw and normalized/mean-subtracted gene expression metrics remains generally consistent across different biosample types for both species. **(c)** Performance comparison for RNA-seq derived metrics (Pearson r, related to Fig. 2c,d) stratified by data source (ENCODE vs GTEx). Only minor performance differences are observed between the two data sources, such as slightly lower correlation for splice junctions derived from ENCODE data compared to GTEx. 

88 

## **a  Predicted REF vs. ALT effects of variant in Brain Cerebellum** 

**==> picture [207 x 133] intentionally omitted <==**

**----- Start of picture text -----**<br>
chr1:43364140:A>C<br>ELOVL1<br>REF splice 5.34 3.71<br>junctions 0.08 3.61<br>ALT splice REF<br>junctions ALT<br>Splice site 0.5<br>usage 0.0<br>RNA SEQ 0.250.00<br>3400 3600 3800 4000 4200 4400 4600<br>chr1:43363240-43364640 (1.4 kb) +4.336e7<br>chr1:43364140:A>C<br>5<br>REF ISM 0<br>80 100 120 140 160 180 200<br>5<br>ALT ISM 0<br>80 100 120 140 160 180 200<br>chr1:43364076-43364204 +4.3364e7<br>**----- End of picture text -----**<br>


## **b  Predicted REF vs. ALT effects of variant in Brain Cerebellum** 

**==> picture [212 x 133] intentionally omitted <==**

**----- Start of picture text -----**<br>
chr11:117228211:C>T<br>PCSK7<br>1.33<br>REF splice<br>junctions 0.09<br>ALT splice<br>junctions 0.17<br>Splice site 0.5<br>usage 0.0<br>RNA SEQ 0.250.00<br>7400 7600 7800 8000 8200 8400 8600<br>chr11:117227211-117228711 (1.5 kb) +1.1722e8<br>chr11:117228211:C>T<br>2.5<br>REF ISM 0.0<br>160 180 200 220 240 260<br>2.5<br>ALT ISM 0.0<br>160 180 200 220 240 260<br>chr11:117228147-117228275 +1.17228e8<br>**----- End of picture text -----**<br>


## **c  Predicted REF vs. ALT effects of variant in Brain Cerebellum** 

**==> picture [209 x 137] intentionally omitted <==**

**----- Start of picture text -----**<br>
chr1:241513592:T>C<br>F H<br>REF splice 2.44<br>junctions 1.17<br>ALT splice<br>junctions<br>Splice site 10<br>usage<br>RNA SEQ 0.50.0<br>2000 2250 2500 2750 3000 3250 3500 3750<br>chr1:241511992-241513992 (1.6 kb) +2.4151e8<br>chr1:241513592:T>C<br>10<br>REF ISM<br>0<br>540 560 580 600 620 640<br>10<br>ALT ISM<br>0<br>540 560 580 600 620 640<br>chr1:241513528-241513656 +2.41513e8<br>**----- End of picture text -----**<br>


## **d  Predicted REF vs. ALT effects of variant in Brain Cerebellum** 

**==> picture [208 x 138] intentionally omitted <==**

**----- Start of picture text -----**<br>
chr4:1004111:A>T<br>IDUA<br>REF splice 2.69 4.43<br>junctions<br>2.68 2.0<br>ALT splice<br>junctions 0.97<br>Splice site 0.5<br>usage 0.0<br>RNA SEQ 0.050.00<br>1.0037 1.0038 1.0039 1.0040 1.0041 1.0042 1.0043<br>chr4:1003611-1004311 (700 bp) 1e6<br>chr4:1004111:A>T<br>REF ISM 5<br>0<br>60 80 100 120 140 160<br>ALT ISM 50<br>60 80 100 120 140 160<br>Chromosome position; interval=chr4:1004047-1004175:. +1.004e6<br>**----- End of picture text -----**<br>


## **e  Predicted REF vs. ALT effects of variant in Brain Cerebellum** 

**==> picture [207 x 137] intentionally omitted <==**

**----- Start of picture text -----**<br>
chr11:67441328:C>T<br>CORO1B<br>2.53 2.53 2.09<br>REF splice<br>ALT splicejunctions 2.46 2.0<br>junctions<br>Splice site 0.5<br>usage 0.0<br>RNA SEQ 0.250.00<br>400 600 800 1000 1200 1400 1600 1800<br>chr11:67440328-67441828 (1.6kb) +6.744e7<br>chr11:67441328:C>T<br>REF ISM 2.5<br>0.0<br>280 300 320 340 360 380<br>ALT ISM 2.5<br>0.0<br>280 300 320 340 360 380<br>chr11:67441264-67441392 +6.7441e7<br>**----- End of picture text -----**<br>


## **f  Predicted REF vs. ALT effects of variant in Brain Cerebellum** 

**==> picture [208 x 137] intentionally omitted <==**

**----- Start of picture text -----**<br>
chr4:82457043:G>T<br>ENOPH1<br>REF splice 3.59 3.62<br>ALT splicejunctions 1.51 2.05 1.61<br>junctions<br>Splice site 1<br>usage 0<br>1<br>RNA SEQ 0<br>8.2455 8.2456 8.2457 8.2458 8.2459 8.2460<br>chr4:82454043-82460043 (6 kb) 1e7<br>chr4:82457043:G>T<br>10<br>REF ISM<br>0<br>6980 7000 7020 7040 7060 7080 7100<br>10<br>ALT ISM<br>0<br>6980 7000 7020 7040 7060 7080 7100<br>chr4:82456979-82457107 +8.245e7<br>**----- End of picture text -----**<br>


## **g  Predicted REF vs. ALT effects of variant in Brain Cerebellum** 

## **h  Predicted REF vs. ALT effects of variant in Brain Cerebellum** 

**==> picture [456 x 137] intentionally omitted <==**

**----- Start of picture text -----**<br>
chr3:73063670:T>G chr2:190985636:C>T<br>PPP4R2 STAT1<br>REF splice 0.64 1.03 REF splice 0.57 0.52 0.45 0.29<br>ALT splicejunctions 0.59 ALT splicejunctions 0.56 0.36 0.32 0.28<br>junctions junctions<br>Splice site 0.5 Splice site 0.5<br>usage 0.0 usage 0.0<br>RNA SEQ 10 RNA SEQ 0.50.0<br>1000 1500 2000 2500 3000 3500 4000 4500 4000 4500 5000 5500 6000 6500 7000 7500<br>chr3:73060670-73064670 (4 kb) +7.306e7 chr2:190983636-190987636 (4 kb) +1.9098e8<br>chr3:73063670:T>G chr2:190985636:C>T<br>REF ISM 5 REF ISM 5<br>0 0<br>620 640 660 680 700 720 580 600 620 640 660 680 700<br>ALT ISM 5 ALT ISM 5<br>0 0<br>620 640 660 680 700 720 580 600 620 640 660 680 700<br>hr3:73063606-73063734 +7.3063e7 chr2:190985572-190985700 +1.90985e8<br>**----- End of picture text -----**<br>


Supplementary Figure 6 _|_ **AlphaGenome predictions on validated de novo cryptic splice mutations in autism spectrum disorder (ASD) individuals from the SpliceAI study[15] .** 

89 

Supplementary Figure 6 _| (continued)_ 

**(a-b)** Reference and Alternate Splice Junction, Splice Site Usage and RNA-seq AlphaGenome predictions on cases with validated intron retention with the variant. ISM on both the Reference and Alternate sequences is also shown. **(c-e)** Example predictions where the variant results in the creation of novel junctions. In examples (c) and (d), AlphaGenome clearly predicts the novel junctions, whereas in example (e) the model predicts an intron retention event. **(f-h)** Example predictions where the variant results in exon skipping. In examples (f) and (g), AlphaGenome correctly predicts the exon skipping event, whereas in example (h) it misses it. 

90 

**==> picture [207 x 139] intentionally omitted <==**

**----- Start of picture text -----**<br>
a  Predicted REF vs. ALT effects of variant in liver<br>chr13:51961849:A>C<br>ATP7B<br>REF splice 0.03 0.01 0.03<br>junctions<br>ALT splice 0.01 0.02 0.01 REF<br>junctions ALT<br>Splice siteusage 0.50.0<br>RNA SEQ 0.50.0<br>0 1000 2000 3000 4000 5000<br>chr13:51959849-51965849 (6 kb) +5.196e7<br>chr13:51961849:A>C<br>5<br>REF ISM<br>0<br>800 820 840 860 880 900<br>5<br>ALT ISM<br>0<br>800 820 840 860 880 900<br>chr13:51961785-51961913 +5.1961e7<br>**----- End of picture text -----**<br>


**==> picture [205 x 140] intentionally omitted <==**

**----- Start of picture text -----**<br>
b  Predicted REF vs. ALT effects of variant in nerve tibial<br>chr16:56502335:G>C<br>BBS2<br>REF splice 1.92 1.94<br>junctions 1.51 2.1<br>ALT splice<br>junctions<br>Splice site 10<br>usage<br>RNA SEQ 10<br>1400 1600 1800 2000 2200 2400 2600 2800<br>chr16:56501335-56502935 (1.6 kb) +5.65e7<br>chr16:56502335:G>C<br>10<br>REF ISM<br>0<br>280 300 320 340 360 380<br>ALT ISM 10<br>0<br>280 300 320 340 360 380<br>chr16:56502271-56502399 +5.6502e7<br>**----- End of picture text -----**<br>


## **c  Predicted REF vs. ALT effects of variant in adrenal gland** 

**==> picture [206 x 127] intentionally omitted <==**

**----- Start of picture text -----**<br>
chr19:11105439:A>G<br>LDLR<br>REF splice 1.37 1.46 1.91<br>ALT splicejunctions 1.56 1.5 2.03<br>junctions<br>Splice site 0.5<br>usage 0.0<br>RNA SEQ 2.50.0<br>3000 4000 5000 6000 7000 8000<br>chr19:11102439-1110843 (6 kb) +1.11e7<br>chr19:11105439:A>G<br>REF ISM 5<br>0<br>380 400 420 440 460 480 500<br>ALT ISM 5<br>0<br>380 400 420 440 460 480 500<br>chr19:11105375-11105503 +1.1105e7<br>**----- End of picture text -----**<br>


## **d  Predicted REF vs. ALT effects of variant in kidney cortex** 

**==> picture [203 x 127] intentionally omitted <==**

**----- Start of picture text -----**<br>
chr16:56868340:G>A<br>SLC12A3<br>REF splice 0.11 0.01 0.01 0.19 0.03 0.12<br>ALT splicejunctions 0.11 0.01 0.01 0.19 0.03 0.12<br>junctions<br>Splice site 0.250.00<br>usage<br>RNA SEQ 0 [1]<br>5.68670 5.68675 5.68680 5.68685 5.68690 5.68695 5.68700<br>chr16:56866840-56870340 (3.5 kb) 1e7<br>chr16:56868340:G>A<br>REF ISM 5<br>0<br>280 300 320 340 360 380 400<br>ALT ISM 5<br>0<br>280 300 320 340 360 380 400<br>chr16:56868276-56868404 +5.6868e7<br>**----- End of picture text -----**<br>


## **f  Predicted REF vs. ALT effects of variant in whole blood** 

## **e  Predicted REF vs. ALT effects of variant in skeletal muscle** 

**==> picture [450 x 291] intentionally omitted <==**

**----- Start of picture text -----**<br>
chr21:45989967:C>T chr11:5225923:G>A<br>COL6A1 HBB<br>4.0 3.79 4.02 41.98<br>REF splice REF splice<br>junctions 3.83 0.82 1.12 2.21 3.93 junctions 31.28 34.23 27.63<br>ALT splice ALT splice<br>junctions junctions<br>Splice siteusage 10 Splice siteusage 10<br>RNA SEQ 2.50.0 RNA SEQ 1000<br>−400 −300 −200 −100 0 100 200 300 400 5.2256 5.2258 5.2260 5.2262 5.2264 5.2266 5.2268<br>chr21:45989567-45990467 (900 bp) +4.599e7 chr11:5225423-5226923 (1.5 kb) 1e6<br>chr21:45989967:C>T chr11:5225923:G>A<br>REF ISM 10 REF ISM 10<br>0 0<br>−80 −60 −40 −20 0 20 860 880 900 920 940 960 980<br>ALT ISM 10 ALT ISM 10<br>0 0<br>−80 −60 −40 −20 0 20 860 880 900 920 940 960 980<br>chr21:45989903-45990031 +4.599e7 chr11:5225859-5225987 +5.225e6<br>g  Predicted REF vs. ALT effects of variant in cells cultured fibroblasts Predicted REF vs. ALT effects of variant in cells cultured fibroblasts  h  Predicted REF vs. ALT effects of variant in liver<br>chr15:48429432:T>C chr9:130457282:G>A<br>FBN1 ASS1<br>REF splice 10.87 REF splice 12.77 3.96 14.17<br>junctions junctions<br>ALT splice 10.75 1.94 10.74 ALT splice 12.61 3.96 14.17<br>junctions junctions<br>Splice site 10 Splice site 10<br>usage usage<br>20 25<br>RNA SEQ 0 RNA SEQ 0<br>4.84285 4.84290 4.84295 4.84300 4.84305 4.84310 54000 56000 58000 60000 62000 64000<br>chr15:48428232-48431232 (3 kb) 1e7 chr9:130453782-130464482 (10.7 kb) +1.304e8<br>chr15:48429432:T>C chr9:130457282:G>A<br>REF ISM 100 REF ISM 2.50.0<br>380 400 420 440 460 480 220 240 260 280 300 320 340<br>ALT ISM 100 ALT ISM 2.50.0<br>380 400 420 440 460 480 220 240 260 280 300 320 340<br>chr15:48429368-48429496 +4.8429e7 chr9:130457218-130457346 +1.30457e8<br>**----- End of picture text -----**<br>


## **g  Predicted REF vs. ALT effects of variant in cells cultured fibroblasts Predicted REF vs. ALT effects of variant in cells cultured fibroblasts** 

Supplementary Figure 7 _|_ **AlphaGenome predictions for missense and deep intronic variant examples from ClinVar. Success and failure examples.** 

91 

Supplementary Figure 7 _| (continued)_ 

**(a)** Reference and Alternate Splice Junction, Splice Site Usage and RNA-seq AlphaGenome predictions on a missense variant associated with Wilson disease[16] . ISM on both the reference (REF) and alternate (ALT) sequences is also shown. AlphaGenome predicts an exon skipping event in the presence of the variant ( _𝑅𝑒𝑓𝑃𝑆𝐼_ = 0 _._ 75, _𝐴𝑙𝑡𝑃𝑆𝐼_ = 0 _._ 33). **(b-c)** AlphaGenome predictions indicate the creation of novel junctions for two missense variants associated with (b) Bardet-Biedl syndrome[16][,][17] and (c) familial hypercholesterolemia5. **(d)** AlphaGenome fails to predict a splicing effect for a missense variant associated with Gitelman syndrome[18] . **(e-g)** AlphaGenome predictions on ClinVar pathogenic deep intronic (distance to closest splice junction > 50 bp) variants. Predictions indicate exon inclusion events due to intronic variants associated with (e) Bethlem myopathy[19] and Ullrich congenital muscular dystrophy[20] , (f) beta-thalassemia[21][,][22] , and (g) Marfan syndrome[21] . 

92 

**==> picture [457 x 595] intentionally omitted <==**

**----- Start of picture text -----**<br>
a TSS-distal variant with positive effect. Correclty predicted sign b TSS-distal variant with negative effect. Correclty predicted sign<br>ABO IL20RA<br>Observed effect size 1.97<br>0.4 4<br>Obs 0.2 #REF/REF: 20 #ALT/ALT: 6 Obs 2 #REF/REF: 20 #ALT/ALT: 2<br>0.0 0<br>AlphaGenome variant score: 0.87 (1.00) AlphaGenome variant score: –0.65 (–1.00)<br>0.15 ALT 0.15<br>Pred 0.100.05 REF Pred 0.100.05<br>0.00 0.00<br>3000 4000 5000 6000 7000 8000 0 10000 20000 30000 40000 50000<br>chr9:133228277-133281024 (52.7 kb) chr6:136994970-137050180 (55.2 kb)<br>1 0.5<br>REF 0 REF 0.0<br>ALT 1 ALT 0.5<br>0 0.0<br>REF 1 REF 0.5<br>0 0.0<br>ALT 1 ALT 0.5<br>0 0.0<br>–40 –30 –20 –10 0 690 700 710 720 730 740<br>chr9:133251953-133252004  chr6:137026689-137026740<br>c TSS-proximal variant with positive effect. Correclty predicted sign d TSS-proximal variant with negative effect. Correclty predicted sign<br>RGS11 ARHGDIG ZNF221 ZNF155 ZNF230<br>Observed effect size 0.43 Observed effect size –1.27<br>4 0.6<br>0.4<br>Obs 2 Obs 0.2<br>0 0.0<br>#REF/REF: 20 #ALT/ALT: 3<br>AlphaGenome variant score: 0.03 (0.999) AlphaGenome variant score: –0.18 (–1.00)<br>3 0.6<br>Pred 2 Pred 0.4<br>1 0.2<br>0 0.0<br>265000 267500 270000 272500 275000 277500 280000 43965 43970 43975 43980 43985 43990 43995 44000<br>chr16:263300-281555 (18.2 kb) chr19:43962861-44003326 (40.4 kb)<br>REF 0.0250 REF 0.20.0<br>ALT –0.0250.0250 ALT 0.20.0<br>REF –0.0250.0250 REF 0.20.0<br>ALT –0.0250.0250 ALT 0.20.0<br>–0.025<br>30 40 50 60 70 80 180 190 200 210 220<br>chr16:276429-276480 chr19:43984174-43984225<br>e Variant with uncertain effect f Variant with incorrect sign prediction<br>RMI2 PRDM15<br>1.0 0.6<br>0.4 #REF/REF: 20 #ALT/ALT: 20<br>Obs 0.5 #REF/REF: 20 #ALT/ALT: 20 Obs 0.2<br>0.0 0.0<br>AlphaGenome variant score: –0.06 (–0.999) AlphaGenome variant score: –0.00 (–0.477)<br>1.0 0.2<br>Pred 0.5 Pred 0.1<br>0.0 0.0<br>1126 1128 1130 1132 1134 1136 1138 4180 4182 4184 4186 4188<br>chr16:11244618-11386662 (142 kb) chr21:41793224-41884482 (91.3 kb)<br>0<br>0.000<br>REF –2 REF –0.002<br>0 0.000<br>ALT –2 ALT –0.002<br>REF 0 REF 0.000<br>–2 –0.002<br>ALT 0 ALT 0.000<br>–2 –0.002<br>20 30 40 50 60 70 50 60 70 80 90<br>chr16:11345420-11345471 chr21:41850944-41850995<br>chr9:133251979:C>T chr6:137026715:G>A<br>Observed effect size –0.32<br>chr9:133251979:C>T chr6:137026715:G>A<br>chr16:276455:G>T chr19:43984200:G>A<br>chr16:276455:G>T chr19:43984200:G>A<br>chr16:11345446:G>T chr21:41850970:C>G<br>Observed effect size –0.69 Observed effect size 0.54<br>chr16:11345446:G>T chr21:41850970:C>G<br>Whole Blood  Skin not sun<br>exposed – Suprapubic<br>Causal: Causal:<br>Whole Blood Skin not Sun exp. sup. pubic<br>Non causal: Esophagus Muscularis Non causal: Pituitary<br>Artery Tibial Adrenal Gland<br>Causal: Artery Tibial Causal:<br>Skin not Sun exp. sup. pubic<br>Non causal: Small intestine terminal Ileum<br>Pituitary<br>Non causal:<br>Breast<br>Mammary tissue Muscle Skeletal<br>Causal: Mammary Breast Tissue Causal: Muscle skeletal<br>Non causal: Adrenal gland Non causal: Cultured fibroblasts<br>**----- End of picture text -----**<br>


Supplementary Figure 8 _|_ **AlphaGenome eQTL effect predictions.** 

93 

Supplementary Figure 8 _| (continued)_ 

**(a)** Example of distal variant (12-35kb from the target gene TSS) with a positive effect and correctly predicted sign. The variant generates a new ETS-like binding site resembling a known binding site (Jaspar matrix #MA0080.2) for SPI1, a critical transcription factor for myeloid and lymphoid cells development. ISM scores highlight how the motif is only relevant in the GTex tissue where this eQTL was identified, Whole Blood. **(b)** Example of distal variant with a negative effect and correctly predicted sign, with the variant leading to reduced gene expression. **(c)** Example of proximal variant with positive effect and correctly predicted sign. The variant generates a CCTGG sequence, a known non-CpG target for DNA methylation associated with gene repression. **(d)** Example of proximal variant with negative effect and correctly predicted sign. The variant disrupts the edge of an ETS1-like motif (Jaspar matrix #MA0098.1) leading to strongly reduced motif score and correctly predicted reduction in gene expression. **(e)** Example of an ambiguous case for a distal variant with correctly predicted sign. ISM scores do not highlight any relevant motif for either alleles overlapping the variant. Only a tissue non-specific motif is evident nearby. **(f)** Example of failure case on a variant with incorrectly predicted effect and very low ISM scores. 

94 

**==> picture [449 x 303] intentionally omitted <==**

**----- Start of picture text -----**<br>
a  caQTL European causality b  caQTL European coefficient c  dsQTL Yoruba causality d  dsQTL Yoruba coefficient<br>1.0 1.0 3<br>4<br>2<br>0.8 3 0.8<br>1<br>2<br>0.6 1 0.6 0<br>–1<br>0<br>0.4 –1 0.4 –2<br>–2 0.2 –3<br>0.2<br>n = 31621 –3 n = 2618 n = 8235 –4 n = 165<br>AlphaGenome GM12878 DNase 0.0 –5 AlphaGenome GM12878 DNase<br>0.0 0.2 0.4 0.6 0.8 1.0 –2 –1 0 1 2 0.0 0.2 0.4 0.6 0.8 1.0 –2 –1 0 1 2<br>Recall Observed effect size Recall Observed effect size<br>AlphaGenome (AP = 0.36) Pearson  r  (signed) = 0.59 AlphaGenome (AP = 0.63) Pearson  r  (signed) = 0.83<br>Borzoi (AP = 0.31) Pearson  r  (unsigned) = 0.34 Borzoi (AP = 0.61) Pearson  r (unsigned) = 0.39<br>ChromBPNet (AP = 0.28) ChromBPNet (AP = 0.54)<br>e  caQTL African causality f  Microglia coefficient g  SMC coefficient h  SPI1 bQTL causality<br>1.0 4 2 1.0<br>3<br>0.8 2 1 0.8<br>0.6 1 0 0.6<br>0<br>0.4 –1 –1 0.4<br>–2<br>0.2<br>0.2 n = 26042 –3 n = 285 –2 n = 144 n = 19131<br>–4 AlphaGenome Supressor macrophage DNase AlphaGenome Left cardiac atrium ATAC 0.0<br>0.0 0.2 0.4 0.6 0.8 1.0 –2 –1 0 1 2 0.0 0.5 1.0 0.0 0.2 0.4 0.6 0.8 1.0<br>Recall Observed effect size Observed effect size Recall<br>AlphaGenome (AP = 0.56) Pearson  r  (signed) = 0.64 Pearson  r  (signed) = 0.70 AlphaGenome (AP = 0.50)<br>Borzoi (AP = 0.46) Pearson  r  (unsigned) = 0.33 Pearson  r  (unsigned) = –0.00 Borzoi (AP = 0.47)<br>ChromBPNet (AP = 0.41) ChromBPNet (AP = 0.36)<br>Precision Precision<br>Predicted effect size Predicted effect size<br>Precision Precision<br>Predicted effect size Predicted effect size<br>**----- End of picture text -----**<br>


Supplementary Figure 9 _|_ **Additional accessibility variant analysis.** Extended evaluation of variant effect prediction on chromatin accessibility across diverse contexts. AP = average precision (auPRC). Signed Pearson R correlation uses raw values; unsigned Pearson R uses absolute values first. **(a)** Precision-Recall curves comparing AlphaGenome, Borzoi, and ChromBPNet performance on caQTL causality prediction in European ancestry. **(b)** Scatterplot comparing AlphaGenome’s predicted versus observed effect sizes (Coefficient) for causal caQTL variants in European ancestry. **(c)** Precision-Recall curves comparing AlphaGenome, Borzoi, and ChromBPNet performance on dsQTL causality prediction in Yoruba ancestry. **(d)** Scatterplot comparing AlphaGenome’s predicted versus observed effect sizes (Coefficient) for causal dsQTL variants in Yoruba ancestry. **(e)** Precision-Recall curves comparing model performance for caQTL causality prediction (African ancestry). **(f)** Effect size prediction for microglia causal caQTL variants. Scatterplot compares observed effects versus AlphaGenome’s predicted DNase effects in a closely-related available cell type (suppressor macrophage). **(g)** Effect size prediction for cardiac smooth muscle cell (SMC) causal caQTL variants. Scatterplot compares observed effects versus AlphaGenome’s predicted ATAC effects in a closely-related available cell type (left cardiac atrium ATAC). **(h)** Precision-Recall curves comparing model performance for SPI1 bQTL causality prediction. 

95 

**==> picture [309 x 475] intentionally omitted <==**

**----- Start of picture text -----**<br>
a Random Forest performance on OpenTargets GWAS<br>All scorers combined + baseline annotations [AG]<br>All scorers combined [AG]<br>CHIP HISTONE: 2001bp window; active allele sum [AG]<br>CHIP TF: 501bp window; active allele sum [AG]<br>BORZOI: 512kb window; L2(Log1p-FC) [Borzoi]<br>Baseline annotations [BL]<br>DNASE: 501bp window; active allele sum [AG]<br>CAGE: 501bp window; active allele sum [AG]<br>ATAC: 501bp window; active allele sum [AG]<br>PROCAP: 501bp window; active allele sum [AG]<br>CHIP HISTONE: 2001bp window; Log2-FC [AG]<br>CAGE: 501bp window; Log2-FC [AG]<br>RNA SEQ: gene exons; active allele mean (gene-max) [AG]<br>CHIP TF: 501bp window; Log2-FC [AG]<br>PROCAP: 501bp window; Log2-FC [AG]<br>CONTACT MAPS: 2048bp window; Log2-FC [AG]<br>DNASE: 501bp window; Log2-FC [AG]<br>ATAC: 501bp window; Log2-FC [AG]<br>RNA SEQ: gene exons; Log1-FC (gene-max) [AG]<br>Splice junction;log;protein coding [AG] AlphaGenome (distilled)<br>SPLICE SITE USAGE: gene body; max (abs(diff)) (gene-max) [AG] Baseline annotations<br>RNA SEQ (pas): paSite 400bp window; max (FC(sum)) (gene-max) [AG] Borzoi Ensemble<br>SPLICE SITES: gene body; max (abs(diff)) (gene-max) [AG]<br>0.55 0.60 0.65 0.70 0.75<br>auROC<br>b Random Forest performance on TraitGym GWAS<br>All scorers combined [AG]<br>All scorers combined + baseline annotations [AG]<br>BORZOI: 512kb window; L2(Log1p-FC) [Borzoi]<br>CAGE: 501bp window; Log2-FC [AG]<br>CHIP TF: 501bp window; Log2-FC [AG]<br>CHIP HISTONE: 2001bp window; Log2-FC [AG]<br>ATAC: 501bp window; Log2-FC [AG]<br>CHIP TF: 501bp window; active allele sum [AG]<br>CONTACT MAPS: 2048bp window; Log2-FC [AG]<br>DNASE: 501bp window; Log2-FC [AG]<br>RNA SEQ: gene exons; Log1-FC (gene-max) [AG]<br>DNASE: 501bp window; active allele sum [AG]<br>CAGE: 501bp window; active allele sum [AG]<br>ATAC: 501bp window; active allele sum [AG]<br>PROCAP: 501bp window; Log2-FC [AG]<br>CHIP HISTONE: 2001bp window; active allele sum [AG]<br>RNA SEQ: gene exons; active allele mean (gene-max) [AN]<br>PROCAP: 501bp window; active allele sum [AG]<br>Splice junction;log;protein coding [AG]<br>SPLICE SITE USAGE: gene body; max (abs(diff)) (gene-max) [AG]<br>Baseline annotations [BL]<br>RNA SEQ (pas): paSite 400bp window; max (FC(sum)) (gene-max) [AG]<br>SPLICE SITES: gene body; max (abs(diff)) (gene-max) [AG]<br>0.15 0.20 0.25 0.30<br>Average precision<br>c Zero-shot performance on TraitGym GWAS d Zero-shot performance on TraitGym Mendelian<br>0.3 0.8 0.69<br>0.22 0.22 0.22 0.24 0.24 0.6<br>0.2 0.41 0.41 0.42 0.49<br>0.4<br>0.1<br>0.2<br>0.0 0.0<br>Borzoi Fold0Borzoi Ensemble Enformer CADDAlphaGenome Borzoi Fold0 EnformerBorzoi EnsembleAlphaGenome CADD<br>Average precision Average precision<br>**----- End of picture text -----**<br>


Supplementary Figure 10 _|_ **Evaluating models on complex and mendelian traits. (a)** AUROC for classifying whether variants are implicated in complex traits using random forests trained on model predictions or baseline features ( _𝑛_ = 7636). This evaluation uses positive and negative variants derived from the OpenTargets dataset[23] (Methods). Random forests were evaluated using five-fold cross-validation, white dot indicates the mean across folds. Whiskers represent 1.5 times the interquartile range. **(b)** Average Precision (auPRC) for classifying whether variants are implicated in complex traits using random forests trained on model predictions or baseline features ( _𝑛_ = 11400). This evaluation uses causal and control variants as defined in Traitgym[24] . Random forests were evaluated using five-fold cross-validation, white dot indicates the mean across folds. Whiskers represent 1.5 times the interquartile range. **(c)** Average Precision (auPRC) for classifying whether variants are implicated in complex traits using aggregated zero-shot model predictions (Methods, _𝑛_ = 11400). This evaluation uses the same variants as in (b). However, as no random forest is trained, no cross-validation is performed. Grey line indicates random performance (class balance). All methods, including CADD, exhibit moderate predictive power. **(d)** Average Precision (auPRC) for zero-shot classification of whether a variant is implicated in a mendelian trait or is a matched negative control, sampled from common variants ( _𝑛_ = 3380). Causal and control variants are taken from TraitGym. AlphaGenome outperforms previous sequence-to-function models. However, CADD strongly outperforms all other methods, likely because it can leverage conservation information to separate rare from common variants. Grey line and error bars as in (c). 

96 

**==> picture [364 x 515] intentionally omitted <==**

**----- Start of picture text -----**<br>
Exclude modalities Train only specific modalities<br>0.75 0.75<br>RNA-Seq 0.50 0.50<br>Pearson  r<br>0.25 0.25<br>RNA-Seq gene 0.50 0.50<br>Pearson  r  LFC 0.25 0.25<br>0.4 0.4<br>CAGE<br>Pearson  r 0.2 0.2<br>DNase 0.50 0.50<br>Pearso n  r 0.25 0.25<br>ATAC 0.50 0.50<br>Pearson  r 0.25 0.25<br>Contact maps 0.5 0.5<br>Pearson  r<br>0.0 0.0<br>0.75 0.75<br>ChIP Histone<br>Pearson  r 0.50 0.50<br>0.25 0.25<br>0.5 0.5<br>ChIP TF<br>Pearson  r 0.4 0.4<br>0.3 0.3<br>Splice site 0.5 0.5<br>auPRC<br>0.0 0.0<br>Splice site 0.5 0.5<br>usage Pearson  r<br>0.0 0.0<br>Junction Counts 0.50 0.50<br>Ratio Pearson  r<br>0.25 0.25<br>eQTL Sign 0.7 0.7<br>auROC 0.6 0.6<br>0.65 0.65<br>eQTL Causality<br>auROC 0.60 0.60<br>0.55 0.55<br>0.50 0.50<br>caQTL + dsQTL<br>Causality 0.25 0.25<br>auPRC<br>0.7 0.7<br>auPRCpaQTL 0.6 0.6<br>0.5 0.5<br>0.8 0.8<br>sQTL Causality<br>auPRC<br>0.6 0.6<br>0.2 0.2<br>Splicing outlierauPRC 0.1 0.1<br>Expression 0.0 Accessibility + contact maps RNA-seqCAGEPRO-cap DNaseContact mapsATACChIP-HistoneChIP-TF Splicing Splice sitesSplice site usageSplice junctions ExpressionAccessibility + contact maps RNA-seqCAGEPRO-cap DNaseContact mapsATACChIP-HistoneChIP-TF Splicing Splice sitesSplice site usageSplice junctions<br>**----- End of picture text -----**<br>


Supplementary Figure 11 _|_ **Impact of excluding or isolating single modalities on track and variant tasks.** Comparison of AlphaGenome performance on variant and track prediction tasks when training excludes a single output/modality group versus when training only a single modality group. The x-axis indicates the specific output head (e.g., ’CAGE’; regular size label) or the broader modality group (Expression, Accessibility + contact maps, and Splicing; bolded label) targeted by the ablation. Each dot represents an independent training run (n=4 for ’Exclude Modalities’ and n=8 for ’Train only Specific Modalities’ random seeds); black dashed lines indicate the mean performance of the full multi-task model for reference; green dots indicate when the tasks is related to the ablated modality and blue is the default color. 

97 

**==> picture [419 x 345] intentionally omitted <==**

**----- Start of picture text -----**<br>
a  DNase and ATAC variant scoring  b  RNA-seq variant scoring<br>Predict REF  and  ALT Aggregate and Index into Predict REF  and  ALT Aggregate and Index into<br>and apply masks transform biosample and apply masks transform biosample<br>Variant Track One score Gene A Gene B Track One score per<br>Sequence index per track Variant index MEAN gene per track<br>0 0 PER<br>SUM +1 LOG2 0.7 GENE +1e-3 LOGe<br>...Center maskShape (501,num tracks)... # tracks...12345 (num tracks)Shape... ALT – REF... – -0.20.30.01.4 for variant inFinal scorebiosample 0.3 (exons length, Gene A exonmask shape... exons length, Gene B exon...mask shape# tracks...12345 (num tracks,num genes)Shape... ... ... ... -0.9-0.2-0.70.4 1.11.40.70.8 and gene inFinal scorefor variant 1.4<br>Sequence... Variant ... # tracksTrackindex...012345 SUM ... +1 LOG2 ... (num tracks, )Shape 0.10.7 ... Gene Anum tracks)Variantnum tracks)Gene B Trackindex0 MEANGENEPER +1e-3 LOGALT – REFe – -0.3-0.10.2 ...Shape 0.31.30.1 ... biosample<br>Center mask ... ... # tracks...12345 ... ... ... ... (num tracks,num genes)<br>Gene A Gene B<br>exon mask exon mask<br>c  Polyadenylation variant scoring<br>Predict REF and  ALT Aggregate and transform predictions Index into<br>and apply masks (use the pA site split that maximises final score) biosample<br>Gene A One score per<br>Variant 1 2 3 Trackindex SUM 1 2 3 Split intoproximal Split1 2 3 gene per trackGene A<br>... ...3 pA sites# tracks...01234 PERpA Shape... ... ... vs distalsets ... ...... MEANby set Shape... ... D/P ...LOG2 ABSShape... 1.30.80.7 Final scorefor variant 0.8<br>each with 160 bp  (num tracks, 3) (num tracks, 2) (num tracks,) ALT – 1.1 and gene in<br>upstream context REF biosample<br>– 0.5<br>Gene A<br>Variant 1 2 3 Trackindex SUM 1 2 3 Split intoproximal Split1 2 3 0.4 ...<br>01 PER vs distal MEAN 0.9<br>... ... ...234 pA ... ... ... sets ... ...... by set ... ... D/P ...LOG2 ABS ... (num tracks,Shape<br># tracks num genes)<br>Gene AGene B Gene AGene B<br>Gene A Gene B<br>Gene AGene B Gene AGene B<br>ProximalDistal<br>ProximalDistal<br>Tracks<br>Tracks<br>**----- End of picture text -----**<br>


Supplementary Figure 12 _|_ **Illustrative workflows for selected variant scoring mechanisms. (a) Chromatin accessibility variant scoring (i.e. DNase/ATAC)** . Schematic illustrating a center-mask based approach. Signals from reference (REF) and alternative (ALT) allele predictions are summed within a window, log2-transformed, and then subtracted to quantify variant impact on local chromatin accessibility. **(b) RNA-seq gene expression variant scoring** . Schematic for gene-based scoring of expression changes. REF and ALT predictions are averaged within gene boundaries, log-transformed, and then subtracted to estimate a log-fold change per gene. **(c) Polyadenylation variant scoring** Schematic for assessing variant effects on polyadenylation site usage. The workflow involves comparing REF and ALT predictions at potential polyA sites to determine changes in relative proximal versus distal site usage, summarized as a maximum log-fold change of isoform ratios. 

98 

**==> picture [446 x 347] intentionally omitted <==**

**----- Start of picture text -----**<br>
a  Splice site and splice site usage variant scoring<br>Predict REF and  ALT  and apply masks Transform and Index into<br>Take regions within gene mask aggregate biosample<br>Track<br>Variant index<br>0<br>1<br>2<br>... ... # tracks...3 0.1, 0.0, 0.0 -0.4, 0.1 0.1 0.4<br>Gene A Gene B 0.0, 0.5, 0.0 -0.7, 0.1 0.5 0.7 0.7<br>(gene length,mask shapenum tracks) mask shape(gene length, num tracks) – ALT –REF 0.0, 0.4, -0.30.1, 0.3, 0.0 -0.3, 0.0-0.9, 0.0 ABS GENEMAXPER 0.40.3 0.30.9 and gene inFinal scorefor variant<br>Track biosample<br>Variant index 0.0, 0.5, 0.0 -0.9, 0.0 0.5 0.9<br>0<br>12 0.2, 0.6, 0.0 0.4, -0.1 0.6 0.4<br>... ... # tracks...3 ... ... ... ...<br>-0.2, 0.3, 0.0 -0.8, -0.2 0.3 0.8<br>Gene A Gene B Per gene shape Shape<br>mask mask (num tracks, gene length) (num tracks, num genes)<br>b  Splice junction variant scoring<br>Index into<br>Predict splice sites Predict splice junctions Transform and aggregate biosample<br>Predict splice junction from<br>• Insert REF alelle • Annotated splice sites (binary) predicted and annotated • Splice junction score diff<br>• Make SPLICE_SITE predictions • Apply gene mask splice sites<br>sequence• Apply gene maskGene AvariantGene BDonor (+) sequence variant Donor (+)Donor (-)Acceptor (+)Accepter (-) • Reference splice junctionschromchr1chr1 startXX endXX strand++ [tissue] 1 tissue2 tissue... • Computed for a union of   junctions in • Annotate geneREF and  ALT GENEMAXPER 0.10.90.6 0.42.80.3 Final scorefor variant 2.8<br>Donor (-)Acceptor (+)Accepter (-) • Max splice site probability  over REF,  ALT , annotation chr1chr1 XX XX -- ALT/LOG(ABSREF) chromchr1chr1 startXX endXX strand++ geneAA tissue1 tissue2 tissue... 0.31.5 1.90.9 and gene inbiosample<br>• Insert • Make SPLICE_SITE predictions ALT  alelle sequence variant Donor (+) • Alternative splice junctionschrom start end strand [tissue] 1 tissue2 tissue... chr1chr1 XX XX -- BB 1.8 ... 0.4 ...<br>• Apply gene maskvariant Donor (-)Acceptor (+)Accepter (-) chr1chr1 XX XX ++ 0.3 0.9<br>sequence topK (k=256) chr1 X X -<br>Donor (+)Donor (-)Acceptor (+)Accepter (-) Select top 256 splice sitesmin probabilty 0.1 chr1 X X - one score per gene per tissue(num_tissue, num_genes)shape<br>Gene A Gene B Gene A Gene B<br>Gene A Gene B<br>tracks<br>tracks<br>tracks<br>tracks<br>**----- End of picture text -----**<br>


Supplementary Figure 13 _|_ **Illustrative workflows for splicing variant scoring mechanisms. (a) Splice site and splice site usage variant scoring** . Schematic for gene-based splicing impact. Differences between REF and ALT splicing predictions are calculated within gene body regions, an absolute value is taken, and the maximum absolute difference across relevant sites forms the variant score. **(a) Splice junction variant scoring** . Schematic for gene-based splicing impact scored with the splice junction head. Only predicted and annotated splice sites from the genes overlapping the variant are considered for splice junction predictions. Absolute log fold change on splice junction scores is computed for all predicted junctions. A maximum score per tissue is used as the variant score for that tissue. 

99 

## **Supplementary Note: AlphaGenome shows competitive performance on the CAGI5 MPRA benchmark** 

Massively parallel reporter assays (MPRAs) provide high-throughput functional readouts, experimentally measuring the impact of sequence variation on gene regulation, albeit in artificial constructs lacking native chromatin context. Building upon previous work demonstrating strong performance by models like Enformer on the CAGI5 saturation mutagenesis MPRA challenge[25][,][26] , we evaluated AlphaGenome on the same dataset, comparing against Enformer, Borzoi, and ChromBPNet (Extended Data Fig. 8). Using a zero-shot approach with cell-type matched scores derived from accessibility predictions alone (DNase), AlphaGenome performed comparably to both ChromBPNet and the Borzoi Ensemble (overall Pearson _𝑟 ≈_ 0.54-0.56; Extended Data Fig. 8A). Furthermore, employing a cell-type agnostic strategy and using LASSO regression to aggregate features derived from multiple AlphaGenome tracks (e.g., DNase combined with CAGE), AlphaGenome achieved strong correlations ( _𝑟 ≈_ 0.61) comparing favorably to both Enformer ( _𝑟 ≈_ 0.548) and Borzoi ( _𝑟 ≈_ 0.549) across different feature sets (Extended Data Fig. 8B). We then explored the use of LASSO regression on other modalities. Using Borzoi’s variant scoring strategy of ensembling over cell-type matched tracks from multiple modalities (DNASE and CHIP and RNA or only DNASE and CHIP, Extended Data Fig. 8C) improved both AlphaGenome ( _𝑟 ≈_ 0.609 - 0.635) and Borzoi’s ( _𝑟 ≈_ 0.599 - 0.635) performances. Finally, we tried a cell type agnostic LASSO regression across these combined modalities using recommended scorers for each modality (Extended Data Fig. 8D) and saw AlphaGenome’s highest performance ( _𝑟 ≈_ 0.648 - 0.662) and (Borzoi _𝑟 ≈_ 0.584 - 0.601), indicating that specific cell type matching may not be necessary, and can hinder performance if they are not optimized properly. These results on an independent MPRA benchmark further validate AlphaGenome’s ability to predict the effects of regulatory variants on gene expression, achieving performance competitive with state-of-the-art models. 

## **Supplementary Note: Trait-altering variants** 

Linking genetic variants to their phenotypic consequences, particularly complex traits and diseases, remains a central challenge in genomics. This task is complicated by the difficulty in establishing goldstandard causal variants for benchmarking, often relying on fine-mapped GWAS signals or curated databases like OMIM. Such limitations frequently necessitate aggregating data across diverse traits, potentially introducing heterogeneity. Furthermore, the optimal strategy for selecting negative variants in these benchmarks is often unclear, yet it critically influences performance assessment. To evaluate AlphaGenome’s utility in prioritizing trait-associated variants, we explored two benchmarking approaches. The first was an in-house benchmark using Open Targets data, where positives were fine-mapped GWAS variants (PIP >= 0.9) and negatives were sampled from low-PIP variants (PIP < 0.01) to achieve a 50:50 class balance. The second, TraitGym, also uses fine-mapped GWAS variants as positives but employs a negative set matched for baseline features like TSS distance, MAF, and linkage disequilibrium (LD), with a 9:1 negative-to-positive class balance. A key question is how to best leverage sequenceto-function models like AlphaGenome for this task, as they do not directly predict traits or pathogenicity. Intuitively, non-coding trait-associated variants should alter regulatory outcomes detectable by such models. However, the specific gene, tissue, and regulatory modality affected are often unknown, necessitating methods to aggregate multiple model predictions. We explored both training random forests for this aggregation and a simpler zero-shot approach (e.g., taking the maximum predicted effect). Our benchmarking revealed that the choice of negative set heavily influences apparent predictor performance. When negative variants were not matched for baseline features, these baseline features themselves showed predictive power, although AlphaGenome modestly outperformed them and Borzoi (Supplementary Fig. 10a). In this scenario, modalities detecting variant location within cis-regulatory elements were more predictive than actual variant effect scores. Conversely, when negatives were matched for baseline features (as in TraitGym), these features were, unsurprisingly, not predictive (Supplementary Fig. 10b). Here, variant effect scores became more informative, though the performance differences between models using either random forest aggregation or zero-shot approaches were not 

100 

substantial (Supplementary Fig. 10c). We found no evidence that explicitly adding baseline features improved AlphaGenome’s predictions, suggesting it inherently captures such information. Overall, however, robustly solving the general variant-to-trait prioritization problem remains challenging. GWAS signals are often distally located, posing difficulties for current sequence-based models, and complex traits likely require integrating information beyond cis-regulatory effects, such as gene function and network interactions. Even perfect prediction of steady-state gene expression changes due to cisregulatory variants would likely be insufficient for many traits. TraitGym also provides a benchmark for distinguishing Mendelian disease variants (typically rare and monogenic) from TSS-distance and consequence matched common variants. On this task, where mechanisms might be simpler and more directly tied to strong regulatory feature changes, sequence-to-function models, including AlphaGenome, generally performed better than on the GWAS benchmark (Supplementary Fig. 10d). AlphaGenome offered a slight improvement over previous sequence-based models. However, broad-spectrum predictors like CADD16, which leverage conservation, remain highly competitive, partly because conservation implicitly accounts for gene essentiality and function – factors that sequence-to-function models focusing purely on regulatory impact by design will not capture. We also note that in the TraitGym Mendelian benchmark, due to matching criteria, about 7% of negative control variants had a high probability (PIP > 0.5) of being eQTLs in at least one study in the eQTL catalogue, which sequence-to-function models might understandably rank highly. Overall, it will likely be necessary to integrate sequence-to-function models with other measures, such as conservation and estimates of gene function, to enable direct predictions of variant deleteriousness. 

101 

## **Supplementary References** 

1. Mohammadi, P., Castel, S. E., Brown, A. A. & Lappalainen, T. Quantifying the regulatory effect size of -acting genetic variation using allelic fold change. _Genome Res_ **27,** 1872–1884 (Nov. 2017). Cited on page 72. 

2. Gschwind, A. R. _et al._ An encyclopedia of enhancer-gene regulatory interactions in the human genome. _bioRxiv_ (2023). Cited on pages 75, 76. 

3. Matsunaga, A. _et al._ Compound heterozygosity for an apolipoprotein A1 gene promoter mutation and a structural nonsense mutation with apolipoprotein A1 deficiency. _Arteriosclerosis, thrombosis, and vascular biology_ **19,** 348–355 (1999). Cited on page 78. 

4. Yüregir, G. _et al._ Hb H disease in a Turkish family resulting from the interaction of a deletional _𝛼_ -thalassaemia1 and a newly discovered poly A mutation. _British journal of haematology_ **80,** 527–532 (1992). Cited on page 78. 

5. Heibel, S. K. _et al._ N-carbamylglutamate enhancement of ureagenesis leads to discovery of a novel deleterious mutation in a newly defined enhancer of the NAGS gene and to effective therapy. _Human mutation_ **32,** 1153– 1160 (2011). Cited on page 78. 

6. Kaneko, K. _et al._ Identification of a novel erythroid-specific enhancer for the ALAS2 gene and its loss-offunction mutation which is associated with congenital sideroblastic anemia. _Haematologica_ **99,** 252 (2014). Cited on page 78. 

7. Horn, S. _et al._ TERT promoter mutations in familial and sporadic melanoma. _Science_ **339,** 959–961 (2013). Cited on page 79. 

8. Collins, F. S. _et al._ Concordance of a point mutation 5’to the G gamma globin gene with G gamma beta+. Hereditary persistence of fetal hemoglobin in the black population (1984). Cited on page 79. 

9. Graham, S. E. _et al._ The power of genetic diversity in genome-wide association studies of lipids. _Nature_ **600,** 675–679 (2021). Cited on page 79. 

10. Sun, B. B. _et al._ Plasma proteomic associations with genetics and health in the UK Biobank. _Nature_ **622,** 329–338 (2023). Cited on page 79. 

11. GTEx Consortium. The GTEx Consortium atlas of genetic regulatory effects across human tissues. _Science_ **369,** 1318–1330 (Sept. 2020). Cited on page 79. 

12. Mbatchou, J. _et al._ Computationally efficient whole-genome regression for quantitative and binary traits. _Nature genetics_ **53,** 1097–1103 (2021). Cited on page 79. 

13. Chen, J. _et al._ WNT7B promotes bone formation in part through mTORC1. _PLoS genetics_ **10,** e1004145 (2014). Cited on page 79. 

14. Ling, J. P. _et al._ ASCOT identifies key regulators of neuronal subtype-specific splicing. _Nature communications_ **11,** 137 (2020). Cited on page 82. 

15. Jaganathan, K. _et al._ Predicting splicing from primary sequence with deep learning. _Cell_ **176,** 535–548 (2019). Cited on page 89. 

16. Merico, D. _et al._ ATP7B variant c. 1934T> G p. Met645Arg causes Wilson disease by promoting exon 6 skipping. _NPJ genomic medicine_ **5,** 16 (2020). Cited on page 92. 

17. Nishimura, D. Y. _et al._ Positional cloning of a novel gene on chromosome 16q causing Bardet–Biedl syndrome (BBS2). _Human Molecular Genetics_ **10,** 865–874 (2001). Cited on page 92. 

18. Vargas-Poussou, R. _et al._ Spectrum of mutations in Gitelman syndrome. _Journal of the American Society of Nephrology_ **22,** 693–703 (2011). Cited on page 92. 

19. Cummings, B. B. _et al._ Improving genetic diagnosis in Mendelian disease with transcriptome sequencing. _Science translational medicine_ **9,** eaal5209 (2017). Cited on page 92. 

20. Bolduc, V. _et al._ A recurrent COL6A1 pseudoexon insertion causes muscular dystrophy and is effectively targeted by splice-correction therapies. _JCI insight_ **4,** e124403 (2019). Cited on page 92. 

21. Gillis, E. _et al._ An FBN 1 Deep Intronic Mutation in a Familial Case of M arfan Syndrome: An Explanation for Genetically Unsolved Cases? _Human Mutation_ **35,** 571–574 (2014). Cited on page 92. 

22. Kazazian, H. J., Dowling, C. E., Waber, P. G., Huang, S. & Lo, W. The spectrum of beta-thalassemia genes in China and Southeast Asia (1986). Cited on page 92. 

102 

23. Koscielny, G. _et al._ Open Targets: a platform for therapeutic target identification and validation. _Nucleic acids research_ **45,** D985–D994 (2017). Cited on page 96. 

24. Benegas, G., Eraslan, G. & Song, Y. S. Benchmarking dna sequence models for causal regulatory variant prediction in human genetics. _bioRxiv_ (2025). Cited on page 96. 

25. Kircher, M. _et al._ Saturation mutagenesis of twenty disease-associated regulatory elements at single base-pair resolution. _Nature communications_ **10,** 3583 (2019). Cited on page 100. 

26. Shigaki, D. _et al._ Integration of multiple epigenomic marks improves prediction of variant impact in saturation mutagenesis reporter assay. _Human mutation_ **40,** 1280–1291 (2019). Cited on page 100. 

103 

