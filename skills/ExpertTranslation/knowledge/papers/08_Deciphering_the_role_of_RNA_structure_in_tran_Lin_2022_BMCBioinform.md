Lin _et al. BMC Bioinformatics          (2022) 23:559_ https://doi.org/10.1186/s12859-022-05037-7 

BMC Bioinformatics 

## **RESEARCH** 

## Deciphering the role of RNA structure in translation efficiency 

## **Open Access** 

**==> picture [29 x 29] intentionally omitted <==**

Jianan Lin[1,2] , Yang Chen[1] , Yuping Zhang[3,4,5] , Haifan Lin[6] and Zhengqing Ouyang[1*] 

_From_ International Conference on Intelligent Biology and Medicine (ICIBM 2021) Philadelphia, PA, USA. 8-10 August 2021. https://icibm2021.iaibm.org/ 

*Correspondence: ouyang@schoolph.umass.edu 

1 Department of Biostatistics and Epidemiology, School of Public Health and Health Sciences, University of Massachusetts Amherst, 715 North Pleasant Street, Amherst, MA 01003, USA 2 The Jackson Laboratory for Genomic Medicine, Farmington, CT 06032, USA 3 Department of Statistics, University of Connecticut, Storrs, CT 06269, USA 4 Institute for Systems Genomics, University of Connecticut, Storrs, CT 06269, USA 5 Center for Quantitative Medicine, University of Connecticut, Farmington, CT 06030, USA 6 Yale Stem Cell Center and Department of Cell Biology, Yale University, New Haven, CT 06520, USA 

## **Abstract** 

**Background:** RNA secondary structure has broad impact on the fate of RNA metabolism. The reduced stability of secondary structures near the translation initiation site/ start codon of the coding region promotes the  efficiency of translation in both prokaryotic and eukaryotic species. However, the inaccuracy of in silico folding and the focus on the coding region limit our understanding of the global relationship between the whole mRNA structure and translation efficiency. Leveraging high-throughput RNA structure probing data in the transcriptome, we aim to systematically investigate the role of RNA structure  in regulating translation efficiency. 

**Results:** Here, we analyze the influences of hundreds of sequence and structural features on translation efficiency in the mouse embryonic stem cells (mESCs) and zebrafish developmental stages. Our findings reveal that overall in vivo RNA structure has a higher relative importance in predicting translation efficiency than in vitro RNA structure in both mESCs and zebrafish. Also, RNA structures in 3’ untranslated region (UTR) have much stronger influence on translation efficiency compared to those in coding regions or 5’ UTR. Furthermore, strong alternation between in vitro and in vivo structures in 3’ UTR are detected in highly translated mRNAs in mESCs but not zebrafish. Instead, moderate alteration between in vitro and in vivo RNA structures in the 5’ UTR and proximal coding regions are detected in highly translated mRNAs in zebrafish. 

**Conclusions:** Our results suggest the openness of the 3’ UTR promotes the translation efficiency in both mice and zebrafish, with the in vivo structure in 3’ UTR more important in mice than in zebrafish. This reveals a novel role of RNA secondary structure on translational regulation. 

**Keywords:** RNA  structure profiling, mRNA translation, 3’ UTR , Mouse embryonic stem cells, Zebrafish 

## **Background** 

The secondary structure of RNA plays an essential role in post-transcriptional regulatory processes, including splicing, localization, stabilization and translation [1–5]. 

**==> picture [28 x 29] intentionally omitted <==**

© The Author(s) 2022. **Open Access** This article is licensed under a Creative Commons Attribution 4.0 International License, which permits use, sharing, adaptation, distribution and reproduction in any medium or format, as long as you give appropriate credit to the original author(s) and the source, provide a link to the Creative Commons licence, and indicate if changes were made. The images or other third party material in this article are included in the article’s Creative Commons licence, unless indicated otherwise in a credit line to the material. If material is not included in the article’s Creative Commons licence and your intended use is not permitted by statutory regulation or exceeds the permitted use, you will need to obtain permission directly from the copyright holder. To view a copy of this licence, visit http:// creat iveco mmons. org/ licen ses/ by/4. 0/. The Creative Commons Public Domain Dedication waiver (http:// creat iveco mmons. org/ publi cdoma in/ zero/1. 0/) applies to the data made available in this article, unless otherwise stated in a credit line to the data. 

Lin _et al. BMC Bioinformatics          (2022) 23:559_ 

Page 2 of 14 

RNA structure is emerging as one of the determinants of translation efficiency (TE) in several studies [6–9]. To uncover the global relationship between the RNA secondary structure and translation efficiency, it is important to systematically study what features of RNA structure are involved in translational regulation. 

Compared to the extensive research on the relationship between synonymous codon usage and the translation efficiency of RNA, the impact of RNA structure on translation has not been well-established. In the existing study of RNA structure and translation, one of the most widely used measurement to describe the RNA structure is the RNA folding energy, which is calculated in silico by various RNA folding algorithms [6, 10–12]. However, due to the inaccuracies of in silico folding, especially in live cells, people recently take advantage of the RNA structure profiling data, such as the dimethyl sulfate sequencing (DMS-seq), in characterizing the RNA structure in the translation process [7, 8, 13]. For example, Ouyang et al. detected significant positive correlation between single-strandedness and translation efficiency 40 nt upstream and downstream of translation start site [13]. Pop et al. observed a strong positive correlation between the single-strandedness and translation efficiency at the first 50 nucleotides around the start codon via the DMS probing data [7]. 

Since the influence of RNA secondary structure on translation can directly result from the interaction between RNA and ribosomes, most existing research focus on the coding sequence (CDS) of the RNA, especially the translation initiation site. For example, it is reported that the high folding energy around the CDS start site promotes the efficiency of RNA translation [6, 7, 10]. However, the untranslated regions (UTRs) also play important roles in the translational regulation [14–16]. The underlying mechanisms are potentially related to the regulation of translational initiation and the polyadenylation (poly(A)) length, 5’ and 3’ RNA interaction, as well as the regulation of RNA binding proteins (RBPs) [14, 17]. Few existing studies dissect the full-length mRNA to study the relationship between RNA structure and translation efficiency. For example, by examining the DMS-seq data of zebrafish developmental stages, Beaudoin et al. suggest that the change in translation efficiency guides the dynamics in CDS RNA structure [8]. The global relationship between the whole mRNA secondary structure and translation efficiency is still a daunting problem. Here we seek to investigate the relationship between RNA sequence, secondary structure and the efficiency of translation using a machine learning approach. 

There are mainly three steps in our machine learning framework (Fig. 1). First, the high TE group (top 25%) and low TE group (bottom 25%) of transcripts are selected based on their TE values. Second, the feature space includes the sequence features and the structural features (See details in Additional file 1). The sequence features include nucleotide frequency, codon frequency, amino acid frequency, codon repetitive rate, amino acid repetitive rate, GC content, length of CDS, and length of the UTRs of the transcript. The structural features include in vivo, in vitro, and in silico structural features. The in vivo and in vitro structural features are calculated from the in vivo and in vitro icSHAPE [18]/DMS-seq [19] data, respectively. To note, the in vivo data here means the experiment was performed in living cells, whereas the in vitro data captures the re-folded RNA structure outside living cells. The in silico structural features are MFEs predicted by RNAfold [20]. Last, 100 times of random 

Lin _et al. BMC Bioinformatics          (2022) 23:559_ 

Page 3 of 14 

**==> picture [361 x 429] intentionally omitted <==**

**Fig. 1** Flowchart of the machine learning framework. First, selecting the high TE group (top 25%) and low TE group (bottom 25%) of transcripts. Second, extracting the sequence features and the structural features. Last, training and resting with 100 times of random split 

split is performed to split the data to train and test datasets. For each random split, a tenfold cross-validation is performed on the train data for hyper-parameter tuning, and the test data is for performance evaluation. 

## **Results** 

**The structures of 3’ UTR are important for RNA translation in mouse embryonic stem cells** We performed random forests [21] and elastic net [22] to model the translational efficiency of transcripts in the mouse ESCs with both the sequence features and structure features (Fig. 1). Across 100 random splits, the random forests and the elastic net model achieved an average AUC of 0.912 and 0.851, respectively (Fig. 1 and Additional file 1: 

Lin _et al. BMC Bioinformatics          (2022) 23:559_ 

Page 4 of 14 

Fig. S1). Since the random forests model significantly (p-value < 2.2e-16) outperforms the elastic net model, we used the former as our model in the downstream analysis (Additional file 1: Fig. S1). 

To interpret the effect of the features in predicting the translation efficiency in the random forests model, we used the feature importance from the random forest classifier implemented in the scikit-learn package [23]. By calculating the sum of the feature importance in four subsets of features (sequence features, in vivo structural features, in vitro structural features, and in silico structural features) in our model, we found that the sequence and in vivo _/vitro_ structure are important in predicting the translational efficiency (Fig. 2A). Sequence features are highly ranked, consistent with previous research [6, 7, 9, 11, 24]. Importantly, we found that the structural information provided by structure-probing datasets has achieved significantly higher importance than the in silico predicted minimum folding energy (MFE) in translational efficiency prediction, with Student’s t-test p-value less than 2.2e-16 (Fig. 2A). This result confirms the advantage of considering the RNA structural information measured from the structureprobing data in modeling translation. It is hard for some previous study to detect such a strong association between the RNA structure and translational efficiency [6], because MFE was used as the main feature to characterize the RNA secondary structure. Compared to the in silico predicted MFE, icSHAPE and DMS-seq profiles provide the highresolution structure information both in vivo and in vitro. By examining these structural features, we found that the in vivo structural feature set is significantly more important than that in vitro (Fig. 2A), which suggests a higher contribution of RNA conformation in vivo than in vitro to translational efficiency in mESCs. 

To further study the association between the position of RNA secondary structures and translational efficiency, we calculated the feature importance of the icSHAPE reactivities along the transcript both in vivo and in vitro (Fig. 2B). In previous studies, 

**==> picture [361 x 150] intentionally omitted <==**

**Fig. 2** The relative importance of RNA secondary structures for predicting translational efficiency in mESCs. **A** The boxplot of the feature importance of 4 feature sets (the sequence features, the in vivo, the in vitro features, and the in silico features in terms of MFE). The feature importance is from the random forests model calculated by the scikit-learn package and the boxplot is generated based on the results from 100 times random split shown in Fig. 1. **B** Line chart of the in vivo vs. in vitro feature importance. The X-axis is the bin index along the entire transcript. Y-axis shows the feature importance of the icSHAPE reactivities in the corresponding bin. In vivo and in vitro transcripts are highlighted by red and blue curves, respectively. In vivo and in vitro CDS head are highlighted by purple and green curves, respectively. The CDS head is defined as the first six codons of the CDS region 

Lin _et al. BMC Bioinformatics          (2022) 23:559_ 

Page 5 of 14 

researchers focused on the translational initiation site when they studied the effect of RNA secondary structures in translational efficiency [10, 11], which is reasonable because it is known that stable local structure around the translation initiation site reduces translational efficiency in the yeast _Saccharomyces cerevisiae_ and _Escherichia coli_ [6, 7]. Here, we found that the structures of the 3’ UTR in mouse ESC, surprisingly, consist of the most important feature set in terms of feature importance in relation to the translation efficiency both in vivo and in vitro (Fig. 2B), which suggests that the 3’ UTR plays an essential role in the translation regulation via its structure. Following the report that the folding energy in the head region of the CDS is one of the most important indicators of the translational efficiency in _Escherichia coli_ [11], we checked the feature importance of the icSHAPE reactivities in the CDS head region and found that it did obtain higher importance than the 5’ UTR, but not comparable to that in the 3’ UTR (Fig. 2B). In addition, we found that the largest difference between in vivo and in vitro feature importance appears at the 5’ end of the 3’ UTR, which suggests that the local structure formed in vivo in this region is essential in translational regulation in mouse ESCs. 

## **The structures of 3’ UTR in vivo and in vitro are differently associated with RNA translation in mESCs** 

To further understand the role of the 3’ UTR structure on translation in mESCs, we compared the icSHAPE reactivities in the high TE and low TE transcripts, which are defined as the transcripts with the top and bottom 25% translation efficiency among all expressed transcripts, respectively. We first found the low TE group showed lower reactivities than the high TE group in the CDS head region both in vivo (Fig. 3A) and in vitro (Fig. 3B), which is consistent with the previous studies in other species [6, 7, 10, 11]. Strikingly, we found that the high TE transcripts have higher reactivities than the low TE transcripts along the entire transcript except the 3’ end of the 3’ UTR in vivo and this difference is highest immediately following the translational termination site (Fig. 3A). These results suggest that the higher accessibility of the 5’ end of the 3’ UTR is associated with translation in mESCs. Interestingly, in vitro structure does not show the same pattern as that in vivo, where the high TE transcripts have lower reactivity than that of low TE transcript at the entire 3’ UTR (Fig. 3B). We then examined the statistical significance of the difference between the high TE and low TE reactivities in each bin along the transcript. The adjusted KS test -10log(adjusted p-value) along the transcript confirms that the difference is statistically significant in the 3’ UTR for both in vivo and in vitro (Fig. 3C). The results suggest that the unfolding of the 5’ end of the 3’ UTR from in vitro to in vivo is associated with the translation process in mESCs. 

## **In vivo vs. in vitro structural differences in the 3’ UTRs are the highest for High TE transcripts** 

We then examined the delta reactivity that is defined as the in vivo reactivity subtracting the in vitro reactivities along the transcripts. This measurement can reflect how much unfolding of RNA structure in vivo versus in vitro. We observed that the highest unfolding happened at the 3’ UTR for both the high TE and low TE transcripts (Fig. 3D). However, the high TE group have a stronger unfolding than the low TE group at the 3’ 

Lin _et al. BMC Bioinformatics          (2022) 23:559_ 

Page 6 of 14 

**==> picture [361 x 286] intentionally omitted <==**

**Fig. 3** Differential icSHAPE reactivities in high TE and low TE transcripts in mESCs. **A** in vivo icSHAPE reactivities in the high TE and low TE group. X-axis is the bin index along the entire transcript. Y-axis shows the in _vivo_ icSHAPE reactivities of bins. The high TE and low TE transcripts are highlighted by red and blue curves, respectively. The CDS head of the high TE and low TE transcripts are highlighted by purple and green curves, respectively. **B** Similar plot as ( **A** ), but in vitro. **C** Significance test of the differences of icSHAPE reactivities between the high TE and low TE transcripts. X-axis is the bin index along the entire transcript (60 bins in total). Y-axis is the -log10(adjusted p-value) of the KS test between the high TE and low TE reactivity in each bin. Red: in vivo; blue: in vitro. The gray horizontal line corresponds to the nominal adjusted p-value cutoff, which is 0.05. **D** icSHAPE reactivities difference between in vivo and in vitro for high TE and low TE transcripts, respectively. X-axis is the bin index along the entire transcript. Y-axis is in vivo reactivity minus in vitro reactivity. The high TE group and low TE group are highlighted by red and blue curves, respectively. The gray horizontal line indicates zero difference between in vivo and in vitro reactivity 

UTR (Fig. 3D), which suggests that the conformation of the 3’ UTR needs to be strongly unfolded in vivo in order to promote their translational efficiency in mESCs. These novel findings confirm that the structure of 3’ UTR does play an essential role in translational efficiency. 

We then investigated specific genes with known biological functions in the mouse. The first gene is _Pre-MRNA Processing Factor 8_ ( _Prpf8_ ), which is known to be highly expressed at the protein level in mESCs [25]. The high translational efficiency of _Prpf8_ was also confirmed in our mESC data as it was among the top 25% TE transcripts in the positive set. By examining the in vivo reactivity along the transcript, we confirmed that _Prpf8_ has the highest accessibility at the 5’ end of its 3’UTR (Fig. 4A), which is consistent with the findings from all the transcripts in the high TE group. Another gene called _Golgin Subfamily A Member 4_ ( _Golga4_ ) is among the bottom 25% TE transcripts. It has been reported that _Golga4_ -knockout mice do not show any discernable phenotype [26]. We found that the 3’ UTRs of _Golga4_ and _Prpf8_ have distinct 

Lin _et al. BMC Bioinformatics          (2022) 23:559_ 

Page 7 of 14 

**==> picture [361 x 449] intentionally omitted <==**

**Fig. 4** The icSHAPE reactivity of _Prpf8_ and _Golga4_ in mESCs. **A** In vivo icSHAPE reactivity along the _Prpf8_ transcript. X-axis is the bin index along the entire transcript. Y-axis shows the in vivo icSHAPE reactivity of bins. The transcript and the CDS head are highlighted by red and purple curves, respectively. **B** Similar plot as ( **A** ), but _Golga4_ . **C** The icSHAPE reactivity difference between in vivo and in vitro for _Prpf8_ transcript. X-axis is the bin index along the entire transcript (60 bins in total). Y-axis is in vivo reactivity minus in vitro reactivity. The gray horizontal line indicates zero difference between in vivo and in vitro reactivity. **D** Similar plot as ( **C** ), but for _Golga4_ 

in vivo reactivity patterns. While the in vivo reactivity is enriched at the 5’ end of the 3’ UTR in _Prpf8_ , it is enriched at the 3’ end of the 3’ UTR in _Golga4_ (Fig. 4B). In contrast, the difference is smaller between the in vitro reactivity patterns in the 3’ UTR of _Golga4_ and that of _Prpf8_ (Fig. 4C, D). By examining the delta reactivity along both transcripts, we found _Prpf8_ has a stronger unfolding activity than _Golga4_ at the 3’ UTR and the strongest unfolding happens at the 5’ end of the 3’ UTR (Fig. 4E, F). 

Lin _et al. BMC Bioinformatics          (2022) 23:559_ 

Page 8 of 14 

These two examples confirm the global pattern we revealed on the high and low TE transcripts, which again indicates the essential role of the secondary structure of the 3’ UTR in the translation regulation. 

## **The structures in the 3’ UTR are important for translation in zebrafish while having different patterns than those in mESCs** 

We did a similar analysis on the translation in 64-cell zebrafish embryos using both the sequence and structural features, which achieved the averaged AUC of ROC as high as 0.908 across the 100 random splits. We found some similar feature-importance pattern to that of the mESC data (Fig. 5A), which shows that the structural information collected from the probing experiment is more important than the MFE structure in modeling the translational efficiency. In addition, we found that the importance of in vivo structure feature along the transcript is very close to that in vitro, which is different from the mESC data (Fig. 5B). The feature importance of both in vivo and in _vitro_ structure reaches its peak at the 3’ end of the 3’ UTR, which indicates the essential role of the 3’ end structure of the transcript in the translation regulation of zebrafish. 

In addition, we found that high TE transcripts obtain higher accessibility than low TE transcripts both in vivo and in vitro along the entire 3’ UTR (Fig. 6A–B), which again suggests the important role of 3’ UTR structure in regulating the translational process. Interestingly, the obvious difference between in vivo and in vitro RNA structures observed in mESCs is not found in zebrafish (Fig. 6A–B). We then further evaluated the reactivity difference between high TE and low TE along the transcript using the -10log(adjusted p-value) of the KS test. We found that the strongest difference between the high and low TE transcripts appears to be at the 3’ end of the 3’ UTR. In contrast, the reactivity pattern in the CDS region indicates that the difference between high TE and low TE transcripts is not statistically significant (adjust 

**==> picture [361 x 149] intentionally omitted <==**

**Fig. 5** The relative importance of RNA secondary structures for predicting the translational efficiency in zebrafish. **A** The boxplot of the feature importance of four feature sets. The feature importance is from the random forest model and the boxplot is generated based on the results from 100 times of random split shown in Fig. 1. **B** Line chart of the in vivo vs. in vitro feature importance. The X-axis is the bin index along the entire transcript (60 bins in total). Y-axis shows the feature importance of the icSHAPE reactivity in the corresponding bin. In vivo and in vitro transcripts are highlighted by red and blue curves, respectively. In vivo and in vitro CDS head are highlighted by purple and green curves, respectively. The CDS head is defined as the first 6 codons of the CDS region 

Lin _et al. BMC Bioinformatics          (2022) 23:559_ 

Page 9 of 14 

**==> picture [361 x 300] intentionally omitted <==**

**Fig. 6** Differential DMS-seq reactivity in high TE and low TE transcripts in zebrafish. **A** in vivo DMS-seq reactivity in the high TE and low TE group. X-axis is the bin index along the entire transcript. Y-axis shows the in vivo DMS-seq reactivity of bins. The high TE and low TE transcripts are highlighted by red and blue curves, respectively. The CDS head of the high TE and low TE transcripts are highlighted by purple and green curves, respectively. **B** Similar plot as ( **A** ), but in vitro. **C** Significance test of the differences of DMS-seq reactivities between the high TE and low TE transcripts. X-axis is the bin index along the entire transcript (60 bins in total). Y-axis is the -log10(adjusted p-value) of the KS test between the high TE and low TE reactivity in each bin. Red: in vivo; blue: in vitro. The gray horizontal line corresponds to the nominal adjusted p-value cutoff, which is 0.05. **D** DMS-seq reactivity difference between in vivo and in vitro for high TE and low TE transcripts, respectively. X-axis is the bin index along the entire transcript. Y-axis is in vivo reactivity minus in vitro reactivity. The high TE group and low TE group are highlighted by red and blue curves, respectively. The gray horizontal line indicates zero difference between in vivo and in vitro reactivity 

p-value cutoff 0.05) (Fig. 6C). We then calculated the delta reactivity (in vivo–in vitro) along the transcripts. We found that delta reactivity is around zero at the 3’ UTR for both the high TE and low TE transcripts, which indicates there’s nearly no structural change between in vivo and in vitro at the 3’ UTR in zebrafish (Fig. 6D). These features are distinct from mESC data and are probably due to the fact that the zebrafish is a simpler organism and has simpler regulating components in vivo. Interestingly, we found that the high TE transcripts have slightly higher delta reactivity in 5’ UTR and proximal CDS region compared to the low TE transcripts (Fig. 6D), which suggests some extent of structural unfolding from in vitro to in vivo possibly reshaped by RNA binding proteins to facilitate translation elongation. Alternatively, the CDS region may be unfolded by ribosome in zebrafish, as suggested in Beaudoin et al. [8]. 

Lin _et al. BMC Bioinformatics          (2022) 23:559_ 

Page 10 of 14 

## **Discussion** 

Translational regulation is far more complex than what we have modeled in this paper. For example, the extensive RBP binding and miRNA targeting in the 3’ UTR of RNAs can both play essential roles in regulating translational efficiency [27–31]. Here, we explored a new direction in analyzing the translational regulome. Previous studies of the relationship between RNA structure and the translation efficiencyis focused on CDS  due to its direct interaction with ribosomes. 5’ UTR is also frequently studied partly due to the presence of uORFs [32]. Moreover, there are many studies on the role of 3’UTR in translational regulation, e.g., Pumilo-mediated translational regulation [33], miRNA-mediated regulation [27], and poly(A)-mediated regulations [17]. Those studies take experimental approaches. In this study, we employ a computational approach to systematically evaluate the role of RNA structure in regulating translation efficiency. By showing that the in vivo RNA structure in the 3’ UTR, especially near the translational termination site, significantly contributes to translation efficiency, we validate an important biological role for the 3’ UTR. 

Furthermore, our study revealed a strong signature of alteration between in vitro and in vivo reactivities in the 3’ UTR in high TE transcripts in mESCs but not zebrafish. This finding suggests a novel mechanism that regulates RNA translation efficiency in mESCs: the translational termination site and 3’ UTR may be unfolded for highly efficient translation. We do not detect this potential mechanism in the zebrafish. It suggests that the mechanisms of RNA structure-mediated translation regulation may be different between lower vertebrates and mammals. However, further experimental data is needed in the future to draw the conclusion in a more comprehensive cross-species analysis. 

Under in vivo conditions, RNA binding proteins (RBPs) may interact with 3’ UTRs, which forms specific RNA structures. Under in vitro conditions, those RBPs are removed, resulting in different 3’ UTR RNA structure patterns compared to in vivo conditions. It is reported that some RBPs target 3’ UTRs to modify the translatability of mRNAs [30, 31, 33]. We reason that the different roles of in vivo and in vitro 3’ UTR structures in translation efficiency can be explained by the binding of translation-controlling RBPs in vivo. mRNA closed-loop formation mediated by RBPs that affect the recruitments of the translation-initiation factors such as eIFs and rRNAs is one plausible model to explain how 3’ UTRs regulate translation [33]. Our findings point to future studies to elucidate the detailed mechanisms of how 3’ UTR RNA structures are involved in RBP binding and translation control. 

## **Conclusions** 

In silico RNA structures predicted from the RNA folding algorithms have been a major source of the structure information in the previous studies. In this paper, we systematically analyzed the influence of both sequence and structural features on the translational efficiency of mRNA using high-throughput RNA structure-probing data in mESCs and the zebrafish. We found that the in vivo reactivities in the 3’ UTR are the most important structural features in predicting translational efficiency in 

Lin _et al. BMC Bioinformatics          (2022) 23:559_ 

Page 11 of 14 

both mESCs and the zebrafish, with unfolded 3’ UTR structures possibly promoting translational efficiency. This finding may be used to guide future investigations of regulatory elements for controlling RNA translation. 

## **Methods** 

## **Translational efficiency calculation** 

We collected the Ribo-seq and RNA-seq data that were generated from the mESCs by Ingolia et.al. [34]. We calculated the read per kilo per million (RPKM) value of the Riboseq and RNA-seq as the abundance of ribosomes and transcript, respectively. Then, we calculated the translational efficiency of a transcript as the log2-ratio of Ribo-seq RPKM over RNA-seq RPKM. We only kept transcripts with RNA-seq RPKM over 1 to avoid the extreme TE values resulted from the low expression of the transcript. Each transcript is assigned with its own translation efficiency value. 

We also collected the Ribo-seq and RNA-seq data from the zebrafish by Beaudoin et al. [8] and performed the same data processing as that done in mESCs. 

## **Defining the classification problem** 

We then ranked the transcripts by their TE values. We selected the top 25% and bottom 25% transcripts as the positive and negative dataset, respectively. The aim was to build a classification model to differentiate transcripts with high TE and those with low TE. The transcripts with intermediate TE were removed from the following analysis. 

## **Feature space construction** 

We created the feature space in two parts, sequence features and structural features. The sequence features of RNA include nucleotide frequency, codon frequency, amino acid frequency, GC content, codon repetitive rate, amino acid repetitive rate, and the lengths of CDS and UTRs. In total, we collected 219 sequence features. The structural features include three parts, the in vivo structure, the in vitro structure and the in silico structure. The in vivo and in vitro structural features were generated from the icSHAPE data (for mouse) and DMS-seq data (for zebrafish), and the _in-silico_ structural features was generated from the minimum free energy (MFE) structure predicted by the RNAfold [20]. To note, the RNA structure probing experiments generated either in vivo (RNA structure in living cells) or in vitro (re-folded RNA structure outside living cells) data. There are 136 structural features in total. The detailed calculation of these features can be found in the section “feature generation” of Additional file 1. The feature values were assigned to each of the pre-selected transcripts as aforementioned. 

Reactivity of a nucleotide is defined as the accessibility of a nucleotide in the chemical probing with high-throughput sequencing data. A higher reactivity of a nucleotide compared to a lower reactivity indicates that the nucleotide is more likely to be singlestranded in the structure. The single nucleotide-level reactivities were from Spitale et. al. [18] for icSHAPE in mESCs, and from Beaudoin et. al. [8] for DMS-seq in zebrafish. To obtain the same number of in vivo _/vitro_ structural features for transcripts with various lengths, we normalized the lengths of all the transcripts to the same scale. We first 

Lin _et al. BMC Bioinformatics          (2022) 23:559_ 

Page 12 of 14 

normalized the length of each transcript to 60 bins, in which 20 bins are assigned to each of 5’ UTR, CDS, and 3’ UTR. The number of nucleotides in each bin is determined by the total length of the corresponding region. Then the average reactivity across all the nucleotide within each bin is calculated. The meta-gene analysis was performed by our newly developed Python package named Meta-Feature Analysis System (MFAS). We implemented more than 20 types of meta-feature analysis in both genome and transcriptome levels. The details of MFAS can be accessed at (https:// github. com/ ouyang- lab/ MFAS). 

## **Parameter tuning and model selection** 

We selected random forests [21] and penalized logistic regression as our model candidates. Specifically, in logistic regression, we set the elastic net [22] as the penalty term. We randomly divided the entire dataset to 70% training and 30% testing sets for 100 times. In each random split, we performed tenfold cross validation in the training data and selected the best set of tuning parameters with the highest averaged AUC value across the cross-validated datasets. The best set of parameters were used to train a new model on the entire training data of the split and the performance of this model on the test dataset were collected. The averaged performance across the testing datasets of the 100 random splits was then calculated for both random forests and logistic regression. The tuned parameters in the random forest were recorded, and the performances of the random splits were summarized. 

## **Abbreviations** 

|mESCs|Mouse embryonic stem cells|
|---|---|
|CDS|Coding sequence|
|UTR|Untranslated regions|
|FE|Folding energy|
|TE|Translation efciency|
|RBP|RNA binding protein|
|uORF|Upstream open reading frame|
|eIFs|Eukaryotic translation initiation factors|
|ROC|Receiver operating characteristic|
|AUC|Area under the ROC curve|



## **Supplementary Information** 

The online version contains supplementary material available at https:// doi. org/ 10. 1186/ s12859- 022- 05037-7. 

**Additional file 1** : Supplementary document containing information about feature generation and an additional figure. 

## **Acknowledgements** 

We thank the Ouyang Lab members for discussions. 

## **About this supplement** 

This article has been published as part of BMC Bioinformatics Volume 23 Supplement 3, 2022: Selected articles from the International Conference on Intelligent Biology and Medicine (ICIBM 2021): bioinformatics. The full contents of the supplement are available online at https:// bmcbi oinfo rmati cs. biome dcent ral. com/ artic les/ suppl ements/ volume- 23- suppl ement-3. 

## **Author contributions** 

ZO conceptualized the idea, designed the study, performed the data analysis, and interpreted the data. JL performed the data acquisition, data analysis, interpreted the data, and created and implemented the MFAS software under the guidance of ZO and YZ. ZO and JL wrote the manuscript. YC performed the data analysis under the guidance of ZO. YZ and HL interpreted the analysis results and contributed to the manuscript writing. All authors read and approved the final manuscript. 

Lin _et al. BMC Bioinformatics          (2022) 23:559_ 

Page 13 of 14 

## **Funding** 

Z.O. is supported by NIH/NIGMS grant R35GM124998. The publication costs for this article are funded by NIH/NIGMS grant R35GM124998. The funder had no role in the study design, data collection and analysis, decision to publish, or preparation of the manuscript. 

## **Availability of data and materials** 

All processed datasets are available at https:// github. com/ ouyang- lab/ trans lation. The raw icSHAPE data of mESCs were downloaded from Spitale et. al. [18] with the GEO accession number GSE60034. The raw Ribo-seq and RNA-seq of mESCs were downloaded from Ingolia et al. [34] with GEO accession number GSE30839. The raw DMS-seq, Ribo-seq, as well as RNA-seq data of zebrafish were downloaded from Supplementary Dataset 2 and Supplementary Dataset 5 of Beaudoin et. al. [8] 

## **Declarations** 

## **Ethics approval and consent to participate** 

Not Applicable. 

## **Consent for publication** 

Not Applicable. 

## **Competing interests** 

The authors declare that they have no competing interests. 

Received: 3 November 2022   Accepted: 4 November 2022 

**==> picture [133 x 12] intentionally omitted <==**

## **References** 

1. Kedde M, van Kouwenhove M, Zwart W, Oude Vrielink JA, Elkon R, Agami R. A Pumilio-induced RNA structure switch in p27–3’ UTR controls miR-221 and miR-222 accessibility. Nat Cell Biol. 2010;12(10):1014–20. 

2. Warf MB, Berglund JA. Role of RNA structure in regulating pre-mRNA splicing. Trends Biochem Sci. 2010;35(3):169–78. 

3. Martin KC, Ephrussi A. mRNA localization: gene expression in the spatial dimension. Cell. 2009;136(4):719–30. 4. Ray PS, Jia J, Yao P, Majumder M, Hatzoglou M, Fox PL. A stress-responsive RNA switch regulates VEGFA expression. Nature. 2009;457(7231):915–9. 

5. Weingarten-Gabbay S, Elias-Kirma S, Nir R, Gritsenko AA, Stern-Ginossar N, Yakhini Z, Weinberger A, Segal E. Comparative genetics. Systematic discovery of cap-independent translation sequences in human and viral genomes. Science. 2016;351(6270):555. 

6. Tuller T, Waldman YY, Kupiec M, Ruppin E. Translation efficiency is determined by both codon bias and folding energy. Proc Natl Acad Sci U S A. 2010;107(8):3645–50. 

7. Pop C, Rouskin S, Ingolia NT, Han L, Phizicky EM, Weissman JS, Koller D. Causal signals between codon bias, mRNA structure, and the efficiency of translation and elongation. Mol Syst Biol. 2014;10:770. 

8. Beaudoin JD, Novoa EM, Vejnar CE, Yartseva V, Takacs CM, Kellis M, Giraldez AJ. Analyses of mRNA structure dynamics identify embryonic gene regulatory programs. Nat Struct Mol Biol. 2018;25(8):677–86. 

9. Kudla G, Murray AW, Tollervey D, Plotkin JB. Coding-sequence determinants of gene expression in _E. coli_ . Science. 2009;324(5924):255–8. 

10. Gu W, Zhou T, Wilke CO. A universal trend of reduced mRNA stability near the translation-initiation site in prokaryotes and eukaryotes. PLoS Comput Biol. 2010;6(2):e1000664. 

11. Boel G, Letso R, Neely H, Price WN, Wong KH, Su M, Luff J, Valecha M, Everett JK, Acton TB, et al. Codon influence on protein expression in _E. coli_ correlates with mRNA levels. Nature. 2016;529(7586):358–63. 

12. McCaskill JS. The equilibrium partition function and base pair binding probabilities for RNA secondary structure. Biopolymers. 1990;29(6–7):1105–19. 

13. Ouyang Z, Snyder MP, Chang HY. SeqFold: genome-scale reconstruction of RNA secondary structure integrating high-throughput sequencing data. Genome Res. 2013;23(2):377–87. 

14. Gray NK, Wickens M. Control of translation initiation in animals. Annu Rev Cell Dev Biol. 1998;14:399–458. 

15. Preiss T, Hentze MW. From factors to mechanisms: translation and translational control in eukaryotes. Curr Opin Genet Dev. 1999;9(5):515–21. 

16. Wilkie GS, Dickson KS, Gray NK. Regulation of mRNA translation by 5’- and 3’-UTR-binding factors. Trends Biochem Sci. 2003;28(4):182–8. 

17. Mazumder B, Seshadri V, Fox PL. Translational control by the 3’-UTR: the ends specify the means. Trends Biochem Sci. 2003;28(2):91–8. 

18. Spitale RC, Flynn RA, Zhang QC, Crisalli P, Lee B, Jung JW, Kuchelmeister HY, Batista PJ, Torre EA, Kool ET, et al. Structural imprints in vivo decode RNA regulatory mechanisms. Nature. 2015;519(7544):486–90. 

19. Rouskin S, Zubradt M, Washietl S, Kellis M, Weissman JS. Genome-wide probing of RNA structure reveals active unfolding of mRNA structures in vivo. Nature. 2014;505(7485):701–5. 

20. Lorenz R, Bernhart SH, Honer Z, Siederdissen C, Tafer H, Flamm C, Stadler PF, Hofacker IL. ViennaRNA package 2.0. Algorithms Mol Biol. 2011;6:26. 

21. Andy Liaw MW. Classification and regression by randomForest. R News. 2002;2(3):18–22. 

22. Zou H, Hastie T. Regularization and variable selection via the elastic net. J R Stat Soc Ser B. 2005;67(2):301–20. 

Lin _et al. BMC Bioinformatics          (2022) 23:559_ 

Page 14 of 14 

23. Pedregosa F, Varoquaux G, Gramfort A, Michel V, Thirion B, Grisel O, Blondel M, Prettenhofer P, Weiss R, Dubourg V. Scikit-learn: machine learning in python. J Mach Learn Res. 2011;12:2825–30. 

24. Yu CH, Dang Y, Zhou Z, Wu C, Zhao F, Sachs MS, Liu Y. Codon usage influences the local rate of translation elongation to regulate co-translational protein folding. Mol Cell. 2015;59(5):744–54. 

25. Van Hoof D, Passier R, Ward-Van Oostwaard D, Pinkse MW, Heck AJ, Mummery CL, Krijgsveld J. A quest for human and mouse embryonic stem cell-specific proteins. Mol Cell Proteomics. 2006;5(7):1261–73. 

26. Guo S, Chunyu L, Ouyang S, Wang X, Liao A, Yuan S. GOLGA4, A Golgi matrix protein, is dispensable for spermatogenesis and male fertility in mice. Biochem Biophys Res Commun. 2020;529(3):642–6. 

27. Valencia-Sanchez MA, Liu J, Hannon GJ, Parker R. Control of translation and mRNA degradation by miRNAs and siRNAs. Genes Dev. 2006;20(5):515–24. 

28. Yamasaki S, Anderson P. Reprogramming mRNA translation during stress. Curr Opin Cell Biol. 2008;20(2):222–6. 

29. Hausser J, Syed AP, Bilen B, Zavolan M. Analysis of CDS-located miRNA target sites suggests that they can effectively inhibit translation. Genome Res. 2013;23(4):604–15. 

30. Copeland PR, Fletcher JE, Carlson BA, Hatfield DL, Driscoll DM. A novel RNA binding protein, SBP2, is required for the translation of mammalian selenoprotein mRNAs. EMBO J. 2000;19(2):306–14. 

31. Mazan-Mamczarz K, Galban S, de Lopez SI, Martindale JL, Atasoy U, Keene JD, Gorospe M. RNA-binding protein HuR enhances p53 translation in response to ultraviolet light irradiation. Proc Natl Acad Sci U S A. 2003;100(14):8354–9. 

32. Singh K, Lin J, Zhong Y, Burcul A, Mohan P, Jiang M, Sun L, Yong-Gonzalez V, Viale A, Cross JR, et al. c-MYC regulates mRNA translation efficiency and start-site selection in lymphoma. J Exp Med. 2019;216(7):1509–24. 

33. Zhang M, Chen D, Xia J, Han W, Cui X, Neuenkirchen N, Hermes G, Sestan N, Lin H. Post-transcriptional regulation of mouse neurogenesis by Pumilio proteins. Genes Dev. 2017;31(13):1354–69. 

34. Ingolia NT, Lareau LF, Weissman JS. Ribosome profiling of mouse embryonic stem cells reveals the complexity and dynamics of mammalian proteomes. Cell. 2011;147(4):789–802. 

## **Publisher’s Note** 

Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations. 

## Ready to submit your research?  Choose BMC and benefit from: 

**==> picture [215 x 99] intentionally omitted <==**

**----- Start of picture text -----**<br>
• fast, convenient online submission<br>• thorough peer review by experienced researchers in your field<br>•  rapid publication on acceptance<br>•  support for research data, including large and complex data types<br>• gold Open Access which fosters wider collaboration and increased citations<br>• maximum visibility for your research: over 100M website views per year<br>At BMC, research is always in progress.<br>Learn more  biomedcentral.com/submissions<br>**----- End of picture text -----**<br>


