bioRxiv preprint doi: https://doi.org/10.1101/2024.02.26.582217; this version posted March 1, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

## 1 **Deep learning modeling of ribosome profiling reveals regulatory** 2 **underpinnings of translatome and interprets disease variants** 

- 3 Jialin He[1,2,3,#] , Lei Xiong[4,#,*] , Shaohui Shi[1,2,3] , Chengyu Li[1,2,3] , Kexuan Chen[1,2,3] , Qianchen 

- 4 Fang[1,2,3] , Jiuhong Nan[1,2,3] , Ke Ding[1,2,3] , Jingyun Li[5] , Yuanhui Mao[2] , Carles A. Boix[6] , 5 Xinyang Hu[1,3] , Manolis Kellis[4] , Xushen Xiong[1,2,3,*] 

- 6 1. The Second Affiliated Hospital, Zhejiang University School of Medicine, Hangzhou 311121, China 

- 7 2. Liangzhu Laboratory, School of Medicine, Zhejiang University, Hangzhou 311121, China 

- 8 3. State Key Laboratory of Transvascular Implantation Devices, The Second Affiliated Hospital, Zhejiang University School of 9 Medicine, Hangzhou 311121, China 

- 10 4. Computer Science and Artificial Intelligence Lab, Massachusetts Institute of Technology, Cambridge, MA 02139, USA 

- 11 5. Sir Run Run Shaw Hospital, Zhejiang University School of Medicine, Hangzhou 310016, China 

- 12 6. Department of Biomedical Informatics, Harvard Medical School, Boston, MA 02115, USA 

- 13 # These authors contributed equally 

- 14 * Correspondence to: xiongxs@zju.edu.cn, leixiong@mit.edu 

- 15 

## **Abstract** 

- 16 Gene expression involves transcription and translation. Despite large datasets and 

- 17 increasingly powerful methods devoted to calculating genetic variants’ effects on 

- 18 transcription, discrepancy between mRNA and protein levels hinders the systematic 

- 19 interpretation of the regulatory effects of disease-associated variants. Accurate models of 

- 20 the sequence determinants of translation are needed to close this gap and to interpret 

- 21 disease-associated variants that act on translation. Here, we present Translatomer, a 

- 22 multimodal transformer framework that predicts cell-type-specific translation from mRNA 

- 23 expression and gene sequence. We train Translatomer on 33 tissues and cell lines, and 

- 24 show that the inclusion of sequence substantially improves the prediction of ribosome 

- 25 profiling signal, indicating that Translatomer captures sequence-dependent translational 26 regulatory information. Translatomer achieves accuracies of 0.72 to 0.80 for _de novo_ 

- 27 prediction of cell-type-specific ribosome profiling. We develop an _in silico_ mutagenesis tool to 28 estimate mutational effects on translation and demonstrate that variants associated with 

- 29 translation regulation are evolutionarily constrained, both within the human population and 

- 30 across species. Notably, we identify cell-type-specific translational regulatory mechanisms 

- 31 independent of eQTLs for 3,041 non-coding and synonymous variants associated with 

- 32 complex diseases, including Alzheimer’s disease, schizophrenia, and congenital heart 

- 33 disease. Translatomer accurately models the genetic underpinnings of translation, bridging 

- 34 the gap between mRNA and protein levels, and providing valuable mechanistic insights 35 toward mapping “missing regulation” in disease genetics. 

- 36 

## **Introduction** 

- 37 Gene expression is a complex process that involves transcription and translation. Although 

- 38 message RNA (mRNA) level is predictive of the corresponding protein level, the discrepancy 39 between these two expression layers has increasingly been realized[1–4] . Studies have 

- 40 revealed that the correlation between mRNA and protein abundance is roughly 0.6, as 

- 41 represented by Pearson correlation coefficient. The transcription-translation discrepancy 

- 42 varies across different cell types and tissues, with a range of correlation between 0.39 to 

- 43 0.79 in human[3,5] . However, the mechanisms and regulatory rules underlying such context44 dependent discrepancy remain largely uncharted. 

- 45 Over 93% of human disease-related variants do not alter protein sequences[6,7] . Enormous 46 efforts have been made to understand the mechanisms of how these non-protein-coding 

- 47 variants contribute to human traits and phenotypes, with the majority of the studies focusing 

- 48 on interpreting disease loci at the layer of mRNA expression[8–10] . However, a large fraction of 

- 49 non-coding variants remain uninterpreted, leading to the puzzle of “missing regulation” in the 

1 

bioRxiv preprint doi: https://doi.org/10.1101/2024.02.26.582217; this version posted March 1, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

- 1 field of disease genetics[3,11] . Given the discrepancy between mRNA and protein, using 

- 2 mRNA level to represent the functional output of a gene may lead to the neglect of biological 3 mechanisms at the translation level. However, there are relatively limited studies focused on 4 the level of translation, although protein is arguably more closely related to 

- 5 phenotype[12,13,14,15] . In fact, a considerable fraction of disease-relevant variants (~58% based 

- 6 on the GWAS catalog) are located in gene body instead of promoter or enhancer and likely 

- 7 exert little effect on transcription. The regulatory mechanisms of the variants located in the 5’ 8 untranslated region (5’ UTR), 3’ untranslated region (3’ UTR) and synonymous mutations are 9 largely unclear. 

- 10 Ribosome profiling is a high-throughput technique that monitors the footprints of ribosome 11 movement on mRNA, which is one of the most well-established proxies for protein 12 synthesis[16,17] . There have been studies utilizing ribosome profiling to build connections 

- 13 between genetic variants and translation, namely ribosome profiling QTLs and translation 14 efficiency QTLs[18,19] . However, the identified genetically-driven translational regulation loci 

- 15 are very limited thus far, likely due to the technical hurdles and the high cost of ribosome 16 profiling experiments[18,19] . By contrast, RNA sequencing (RNA-seq) is more cost-effective 

- 17 and easier to handle experimentally. Therefore, building a model that predicts ribosome 18 profiling from RNA-seq signal will provide an opportunity to interrogate the translation 

- 19 process even with transcription information available only, and meanwhile help understand 20 the regulation underlying the gap between transcription and translation. 

- 21 The advent of deep learning has largely facilitated the prediction of various layers of 22 molecular phenotypes and the investigation of the regulatory information underlying genomic 23 sequence[20–23] . Likewise, several deep learning models have been developed to predict 24 ribosome profiling density along mRNA molecules using gene sequence as an input[24–26] . 25 However, while there has been a variety of known and presumably more unknown sequence 26 elements in 5’ UTR and 3’ UTR that regulate the translation process, the existing models are 27 primarily focused on coding sequence, with the untranslated regions largely neglected. 

- 28 Transformer applies attention modules and is frequently used in natural language processing 29 (NLP) and computer vision to capture long-distance relationships[27] . Given that mRNA can be 30 translated in a “looping form” and that tertiary structure of mRNA may affect translation[28–30] , 

- 31 the attention mechanism holds the promise for identifying distal interactions within an mRNA 32 molecule during translation. Most importantly, none of the currently available methods for 33 ribosome profiling prediction integrate transcriptome information as input, therefore losing 34 the ability to study the relationship between transcription and translation. 

- 35 Here, we present Translatomer (a portmanteau of translatome and transformer), a 

- 36 transformer-based multimodal deep learning framework that predicts ribosome profiling track 37 using gene sequence and cell-type-specific RNA-seq as inputs ( **Fig. 1a-b** ). We curate 33 

- 38 ribosome profiling and the paired RNA-seq across a wide range of tissues and cell types for 39 model training, which enables the reservation of tissue/cell-type specificity of translation from 40 the corresponding mRNA information. Translatomer outperforms the state-of-the-art deep 41 learning models in both the prediction accuracy and the ability to capture translation 

- 42 regulatory information. We show that the prediction accuracy is increased by 5.3% upon the 43 inclusion of sequence as an additional input along with RNA-seq. Translatomer is capable of 44 accurately predicting the ribosome profiling signal from unseen cell types, indicating the 45 generalizability of the model. To enable the interrogation of the effect of genetic variants on 46 translation, we develop an _in silico_ mutagenesis approach that estimates the translational 47 alteration upon sequence mutation. We demonstrate that the untranslated regions (UTRs), 48 which do not directly affect protein sequences, contribute to evolutionary constraints by 49 affecting the translation efficiency. We then utilize Translatomer to interpret the mechanism 

- 50 of the synonymous and the UTR-located variants curated by ClinVar that are reportedly 51 relevant to human diseases. Intriguingly, we characterize 3,041 genetic variants that are 

- 52 related to brain diseases such as Alzheimer’s disease, amyotrophic lateral sclerosis, 

2 

bioRxiv preprint doi: https://doi.org/10.1101/2024.02.26.582217; this version posted March 1, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

- 1 schizophrenia, and autism, as well as heart diseases including cardiomyopathy, congenital 2 heart disease, and heart failure. 

- 3 **Results** 

- 4 **The multimodal design of Translatomer** 

- 5 To bridge the gap between transcriptional and translational levels, we developed 

- 6 Translatomer, a transformer-based deep learning framework that integrates gene sequence 

- 7 with RNA-seq data as inputs to model translation and to understand the regulatory elements 

- 8 in sequence during ribosome movement ( **Fig. 1a-b** ). Translatomer is composed of two input 

- 9 encoders that take in RNA-seq and gene sequence, a one-dimension (1D) convolution block 

- 10 (Input layer), a transformer tower consisting of a 12-layer self-attention block and a positional 

- 11 encoding layer, and an output layer ( **Fig. 1a, Extended Data Fig. 1a, Methods** ). The input 

- 12 layer tokenizes the concatenated input of RNA-seq and one-hot-represented gene sequence 

- 13 into 512 tokens, which were then fed into the transformer tower to learn the distal interaction 

- 14 between translational regulatory elements. Lastly, we decode the output by the transformer 15 tower and predict ribosome profiling coverage ( **Fig. 1a, Methods)** . 

- 16 We first compared Translatomer with the state-of-the-art models for ribosome profiling 

- 17 prediction, including a neural network regression model iXnos[26] and a gated recurrent unit 18 (GRU)-based network RiboMIMO[31] . We selected the ribosome profiling signals from four 

- 19 distinct cell lines and tissues, including K562, epithelial cells, brain, and HepG2, and carried 

- 20 out extensive benchmarking using an 11-fold cross-validation ( **Methods** ). While we 

- 21 observed accuracies ranging from 0.31 to 0.49 for iXnos, and 0.45 to 0.55 for RiboMIMO 

- 22 across different datasets, Translatomer shows substantially increased accuracies ranging 

- 23 from 0.62 to 0.78 ( **Fig. 1c** ). The substantial increase of prediction accuracy is likely ascribed 

- 24 to multiple aspects, including the employment of transformer layers in the model, the 

- 25 inclusion of untranslated regions (UTRs) sequence in addition to coding regions, and the 

- 26 inclusion of RNA-seq signal ( **Extended Data Fig. 1b** ). Given the essential roles of 5’ UTR 

- 27 and 3’ UTR in regulating translation, the addition of these UTR sequences and the 

- 28 employment of transformers together enable the model to utilize and to capture the 

- 29 embedded regulatory information in these regions. The inclusion of RNA-seq signal provides 

- 30 a cell-type/tissue context for accurate translation modeling, and more importantly, provides a 

- 31 unique opportunity to study the sequence-dependent relationship between transcription and 

- 32 translation. These optimizations together greatly enhance the ability of Translatomer in 

- 33 predicting ribosome profiling and in bridging the regulatory gap between transcription and 34 translation ( **Extended Data Fig. 1b** ). 

- 35 **Translatomer utilizes sequence information to promote prediction of translatome from** 36 **transcriptome** 

- 37 We integrated 33 paired RNA-seq and ribosome profiling datasets to train the model, which 

- 38 achieves an accuracy of 0.784, as represented by the Pearson correlation coefficient 

- 39 between the observed and the predicted ribosome density for the held-out chromosome 

- 40 upon the convergence of mean squared error (MSE) loss ( **Fig. 1d, Extended Data Fig. 1c-** 

- 41 **e, Methods** ). The predicted ribosome profiling signal is consistent with the observed 

- 42 ribosome profiling, but is distinct from the RNA-seq signal, with strong enrichments at the 

- 43 start codon and negligible signals in the 3’ UTR and intron regions ( **Fig. 1e** ). This suggests 

- 44 that the model utilizes the sequence information to learn the difference between RNA-seq 

- 45 and ribosome profiling. To quantify the contribution of sequence in modeling ribosome 

- 46 profiling, we trained a model with the same architecture that utilizes only RNA-seq data as 

- 47 input by masking the sequence as zeros for predicting ribosome profiling signals (RNA-seq- 

- 48 only model). This RNA-seq-only model resulted in a Pearson correlation coefficient of 0.731, 

- 49 indicating that the inclusion of sequence information leads to a ~5.3% (from 0.731 to 0.784) 

- 50 increased accuracy for predicting translation ( **Fig. 1d, Extended Data Fig. 1d** ). Consistently, 

3 

bioRxiv preprint doi: https://doi.org/10.1101/2024.02.26.582217; this version posted March 1, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

- 1 the MSE loss shows a 20% reduction from 0.060 to 0.048 ( **Extended Data Fig. 1e** ). To 2 further evaluate the contribution of sequence information in modeling translation, we applied 3 the model to each of the 33 datasets used for training, with sequence included and excluded 4 as an input, respectively. We observed an elevation of median accuracy from 0.696 to 0.734, 5 and a decrease of median MSE loss from 0.086 to 0.073 upon the inclusion of sequence as 6 an input along with RNA-seq ( **Fig. 1f** ). 

- 7 To intuitively demonstrate the importance of sequence information in ensuring the precise 8 prediction of ribosome density, we show the _SYT6_ gene as an example, which encodes a 9 synaptotagmin that plays a key role in the acrosomal exocytosis process[32,33] . The Pearson 

- 10 correlation coefficient between the observed RNA-seq and Ribo-seq is 0.41 for _SYT6_ , 11 indicating a considerable gap between the two layers ( **Fig. 1g** ). The full model with both 

- 12 RNA-seq and gene sequence as inputs gave rise to a Pearson correlation coefficient of 0.78 13 in predicting _SYT6_ translation in neurons, while the performance dropped to 0.70 (~10.3% 

- 14 decrease) when using the model without sequence information ( **Fig. 1g** ). Additionally, we 15 utilized a second metric that masks the gene sequence in the multi-input model, to evaluate 16 the contribution of sequence information, and again show that the performance is largely 

- 17 attenuated (accuracy = 0.41; **Fig. 1g** ). Collectively, the multi-input design of Translatomer 

- 18 extracts sequence information to enhance the accuracy of modeling translation, and to 19 mitigate the gap between transcription and translation by harnessing the regulatory 20 information embedded in the sequence. 

- 21 **Translatomer enables** _**de novo**_ **predictions of ribosome profiling** 

- 22 We envision that Translatomer is capable of _de novo_ prediction of ribosome profiling for 

- 23 unseen tissues or cell types. This is because our model is trained on 33 datasets across a 

- 24 variety of tissues and cell lines, which allows the model to learn the context-specific 25 regulation from the interaction between gene sequence and RNA-seq signals. 

- 26 We first applied the model to four human tissues/cell-lines that have not been seen by the 27 model, including prostate, epithelial, hTERT-RPE1, and rhabdomyosarcoma 

- 28 ( **Supplementary Table 2** ). We fed the model with gene sequence and cell-type/tissue- 

- 29 specific RNA-seq data as inputs to predict the corresponding ribosome profiling signals. 

- 30 While the model without sequence shows lower accuracies, the full model achieves an 31 accuracy of 0.72 for prostate, 0.79 for epithelial, 0.79 for hTERT-RPE1 and 0.80 for 

- 32 rhabdomyosarcoma, with MSE losses of 0.16, 0.11, 0.07 and 0.08, respectively ( **Fig. 2a** ). 

- 33 We then visualized _KLF6_ gene, which encodes a Kruppel-like family transcriptional activator 

- 34 and has been reported to induce apoptosis in epithelial cell[34,35] , as an example to 

- 35 demonstrate the ability of Translatomer in capturing cell-type specificity. The predicted 

- 36 ribosome footprints of _KLF6_ in epithelial cells and hTERT-RPE1 (a retinal pigment epithelial 

- 37 cell line) are highly consistent with the observed epithelial ribosome profile (PCC = 0.76 and 38 0.77, respectively; **Fig. 2b** ). The predictions based on the other two non-epithelial 

- 39 tissues/cells, including prostate and rhabdomyosarcoma, show relatively decreased 40 correlation with the observed _KLF6_ translation in epithelial (PCC = 0.64 and 0.62, 

- 41 respectively; **Fig. 2b** ). Notably, the RNA-seq profiles of _KLF6_ between the non-epithelial and 

- 42 epithelial contexts are highly consistent (PCC = 0.92, 0.85 and 0.95), indicating that the cell43 type specificity of the predicted Ribo-seq is driven by the specificity at the translational level 

- 44 instead of the transcription level ( **Fig. 2c** ). As a comparison, the predicted Ribo-seq and the 

- 45 observed RNA-seq signals of _ACTB_ , which is a housekeeping gene, are both highly 

- 46 consistent between different tissues (ribosome profiling PCC ranges from 0.88 to 0.91, RNA- 

- 47 seq PCC ranges from 0.96 to 0.98; **Extended Data Fig. 2a-b** ). Therefore, our model is 

- 48 capable of preserving different degrees of transcription-translation discrepancy for different 49 genes across tissues. 

- 50 In addition to the human context, we evaluated the ability of our model in _de novo_ prediction 

- 51 for mouse translation. Notably, the model trained on human data achieves an accuracy of 

4 

bioRxiv preprint doi: https://doi.org/10.1101/2024.02.26.582217; this version posted March 1, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

- 1 0.53, 0.59 and 0.65 for mouse brain, heart, and liver in predicting ribosome profiling signals 2 ( **Fig. 2d** ). These results indicate the conservation of translational regulatory rules between 

- 3 human and mouse, and meanwhile strongly support the accuracy and generalizability of the 4 Translatomer model in translatome prediction. 

- 5 **Sequence contribution to translatome prediction** 

- 6 To understand the contribution of sequence in the multi-input modeling of translation, we 

- 7 calculated the gradient-weighted input (gradient × input) to quantify the contribution scores 

- 8 of gene sequence at a base-resolution ( **Methods** ). We first evaluated the overall 

- 9 contributions of the sequence surrounding the start codon and stop codon on the translation 

- 10 prediction. The sequence ranging from -10 to +15 bp surrounding the start codon 

- 11 demonstrated the most crucial contribution to translation regulation, in concordant with the 12 fundamental role of translation initiation in ensuring translation efficiency ( **Fig. 3a** ). 

- 13 Intriguingly, the sequence at the region of -50 to -25 bp relative to the stop codon displayed 

- 14 the most pronounced contribution during translation termination ( **Fig. 3a** ). Subsequently, we 15 quantified the overall sequence contributions across various mRNA regions. While the 

- 16 coding regions exhibited the highest contribution and introns the lowest, we found that 5’ 

- 17 UTR wields a relatively more significant influence on translation regulation compared to 3’ 18 UTR ( **Fig. 3b** ), again indicating the crucial role of the translation initiation process in 19 modulating the overall translation strength of a gene. 

- 20 To further demonstrate the ability of the contribution score in capturing sequence elements 21 that modulate translation efficiency, we examined the contribution score along the _RPS3_ 

- 22 gene as an example, which is a multifunctional gene that contains the 5’ Terminal 

- 23 OligoPyrimidine (5’ TOP) motif[36] . The 5’ TOP motif is a cis-regulatory RNA element 

- 24 frequently occurring in the genes that encode proteins essential for protein synthesis, which 25 acts as an important mechanism against environmental stress[36,37] . We show that the 

- 26 contribution score aligns well with the predicted ribosome footprints along the _RPS3_ gene 27 ( **Fig. 3c** ). We further enlarged the 5’ end of _RPS3_ and visualized the contribution of each 

- 28 nucleotide of the first 100 bp downstream the transcription start site, and observed a strong 

- 29 5’ TOP sequence consensus formed by pyrimidines ( **Fig. 3c** ). We also looked into _RPSA_ , 

- 30 which is another 5’ TOP-motif-containing gene that encodes ribosomal protein, and robustly 

- 31 captured the relevant oligo pyrimidine sequence near the transcription start site ( **Extended** 32 **Data Fig. 3a** ). 

- 33 _**In silico**_ **mutagenesis for predicting translational effect enabled by Translatomer and** 34 **validated by luciferase reporter** 

- 35 To enable _in silico_ perturbation on translation at a single-base resolution, we developed an 

- 36 _silico_ mutagenesis approach to quantify the mutational effect on the ribosome density 37 prediction ( **Methods** ). We evaluated the accuracy of this Translatomer _-_ based _in silico_ 

- 38 mutagenesis assay using both computational and experimental approaches based on the 

- 39 Kozak sequence, which is a well-established consensus element surrounding the start 

- 40 codon that ensures translation initiation[38,39] . For a “strong” Kozak consensus that mediates 

- 41 high translation efficiency, the nucleotides at positions -3 and +4 are invariantly A/G and G, 42 respectively[38,39] ( **Fig. 3d** ). 

- 43 We defined the perturbation effect as the predicted translational alteration of the start codon 

- 44 bin, which represents the translational initiation ramp that determines the translation 

- 45 efficiency of a gene[40,41] ( **Methods** ). _In silico_ mutations from A/G to C/T at position -3 relative 

- 46 to the ATG start codon led to a strong and significant negative impact on translation, while a 

- 47 negligible effect was observed for the counterpart of mutation located outside of Kozak 

- 48 sequence ( **Fig. 3e-f** , **Extended Data Fig. 3b, Supplementary Table 3** ). On the contrary, the 

- 49 mutation from C/T to A/G at the same position was predicted to increase the translation 

- 50 efficiency of the corresponding genes ( **Fig. 3g** , **Extended Data Fig. 3c** ). Additionally, we 

- 51 observed a dramatic reduction of translation when changing G at position +4 to other 

5 

bioRxiv preprint doi: https://doi.org/10.1101/2024.02.26.582217; this version posted March 1, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

- 1 nucleotides (P= 0.76, 2 × 10[-16] and 2 × 10[-16] for A, C and T, respectively, **Fig. 3h** ). Therefore, 2 the predicted mutational effects on translation initiation match the expected effect of the 3 Kozak sequence. To further estimate the mutation-induced translational effect at the level of 4 transcript in addition to simply focusing on the translational initiation ramp, we additionally 

- 5 defined an _in silico_ mutagenesis metric that measures the translation change of the whole 

- 6 coding region ( **Methods** ). We found a strong correlation between the predicted effects of the 7 translation-initiation-ramp-based and the CDS-based scores (R = 0.55, P < 2.2 × 10[-16] , 

- 8 **Extended Data Fig. 3d** ), indicating the robustness of our _in silico_ mutagenesis assays in 

- 9 capturing translation initiation ramp and full-length coding region. Consistently, we observed 

- 10 highly reproducible translational effects upon the _in silico_ mutagenesis at positions -3 and +4 

- 11 relative to the ATG start codon, which provides further support to the accuracy of our 12 prediction ( **Extended Data Fig. 3e-f** ). 

- 13 Notably, despite the global down-regulation of translation upon _in silico_ mutagenesis, we 

- 14 noticed several cases where disrupting Kozak sequence leads to an unexpected 15 translational effect ( **Supplementary Table 3** ). To confirm the accuracy of these _in silico_ 

- 16 perturbation results, we randomly selected two mutations that show unexpected predicted 17 outcomes and carried out luciferase-based experiments to investigate the _in vivo_ 

- 18 translational effects ( **Fig. 3i-j** ). For a T-to-A mutation that forms a Kozak sequence (position - 

- 19 3) in _ZNF619_ yet is predicted to decrease the translation, the luciferase result indeed shows 

- 20 a down-regulation effect ( **Fig. 3i** ). For an A-to-C mutation that disrupts Kozak sequence 

- 21 (position -3) in _ATXN7L3B_ yet being predicted to increase the translation, the luciferase 

- 22 assay supported its positive effect on the translation of _ATXN7L3B_ ( **Fig. 3j** ). For a G-to-T 23 mutation that disrupts the Kozak position +4 in the same gene, where our _in silico_ 

- 24 mutagenesis suggested a translation repression prediction that is consistent with the Kozak 25 disruption effect, the luciferase result again supported the predicted effect on _ATXN7L3B_ 26 ( **Fig. 3j** ). 

- 27 Collectively, the translational effects of these _in silico_ mutagenesis at positions -3 and +4 are 28 mostly consistent with the known regulatory mode of the Kozak sequence[38,39] , with rare 

- 29 unexpected cases that are supported by experiments. This demonstrates the accuracy of 

- 30 Translatomer and the _in silico_ perturbation assay that we established, and meanwhile 

- 31 indicates the regulatory information embedded in the sequence that potentially explains the 32 discrepancy between transcription and translation. 

- 33 **Evolutionary constraint of UTR regions underlying translational regulation** 

- 34 Different from protein-coding sequences, 5’ UTR and 3’ UTR regions are not subjected to 

- 35 evolutionary constraints caused by protein sequence alterations. Here, we hypothesize that 

- 36 the genetic variants in these untranslated regions can also undergo evolutionary constraints 

- 37 by modulating the translation efficiency of mRNA transcripts. To test this hypothesis, we took 

- 38 advantage of our model and performed unbiased _in silico_ perturbation experiments across 

- 39 the variants curated by the Genome Aggregation Database (gnomAD), which is the largest 40 collection of natural human genetic variations[42] . We quantified the impacts of 851,636 

- 41 gnomAD variants on translation by aggregating the ribosome density alteration along the 

- 42 coding region for each transcript ( **Methods** ). We observed that the variants with higher 

- 43 phyloP scores, which represent a tendency of being conserved during evolution[43–45] , show 

- 44 significantly increased influences on translation ( **Extended Data Fig. 4a** ). Compared to the 

- 45 variants with negative phyloP score (phyloP < 0), the variants with medium conservation 

- 46 signals (0 < phyloP < 5) show a 1.4-fold of increase in median effect size on translation (P < 47 2.2 × 10[-16] , Wilcoxon test), and the variants with high conservation (phyloP >= 5) are 

- 48 predicted to have a 2.4-fold of impact on translation (P < 2.2 × 10[-16] , Wilcoxon test). To avoid 

- 49 potential confounders caused by overall difference in phyloP scores between different 

- 50 mRNA regions, we further partitioned the variants based on their locations ( **Fig. 4a** ). We 

- 51 observed that the variants located in the coding regions, including synonymous and 

6 

bioRxiv preprint doi: https://doi.org/10.1101/2024.02.26.582217; this version posted March 1, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

- 1 nonsynonymous mutations, are predicted to cause an overall stronger translational effect 2 compared to those in the untranslated regions. On top of these differences between mRNA 3 regions, the observation of the positive correlation between conservation and translational 4 impact holds true when partitioning the variants based on their locations in 5’ UTR (N = 5 25,839; P < 2 × 10[-16] ), synonymous (N = 131,544; P < 2 × 10[-16] ), nonsynonymous (N = 6 343,860; P < 2 × 10[-16] ) and 3’ UTR (N = 74,796; P < 2 × 10[-16] ) ( **Fig. 4a** ). 

- 7 Further, we interrogated the relationship between the influence of a variant on translation 

- 8 and its minor allele frequency (MAF), which represents the evolutionary constraint within the 

- 9 human population. Studies have revealed the correlation between purifying selection and 

- 10 MAF for genetic variations meditated by their effects on gene expression and RBP 

- 11 binding[46,47] . Notably, we also observed significantly elevated effects on translation for the 

- 12 variants with lower MAFs ( **Extended Data Fig. 4b** ). While the common variants (MAF > 5%) 

- 13 show a negligible median translational effect size (0.013), the rare variants (MAF < 0.1%) 14 induce a considerable impact on translation (1.7 fold, P < 2.2 × 10[-16] ). Moreover, the 

- 15 negative correlation between MAF and translational effect is consistently observed for the 

- 16 variants across different mRNA regions ( **Fig. 4b** ). Collectively, we used Translatomer to 

- 17 establish the role of translational regulation in driving evolution constraint, both across 

- 18 species and within human population as indicated by phyloP score and allele frequency, 19 respectively. 

- 20 **Cell-type/tissue-specific** _**in silico**_ **perturbation identifies genetic variants relevant to** 21 **complex brain and heart diseases** 

- 22 Having demonstrated the ability of Translatomer in capturing functionally-important 

- 23 sequences that are evolutionary constraint, we next sought to utilize the model to gain 

- 24 mechanistic insights into disease variants. We leveraged Translatomer to interrogate the 

- 25 disease variants located in the untranslated regions, including 5’ UTR and 3’ UTR, as well as 26 the synonymous mutations in the coding regions. These variants do not change the 

- 27 sequence of protein, and the mechanisms through which they contribute to human genetic 

- 28 diseases remain largely elusive. We carried out _in silico_ perturbation to investigate the 

- 29 potential mechanism mediated by translational effect for the disease-related genetic variants 30 curated by ClinVar[48] ( **Extended Data Fig. 4c** ). 

- 31 Taking advantage of the ability of Translatomer in retaining cell-type/tissue-specific 

- 32 regulatory information, we modeled the translatome of human brain, neuron, macrophage 

- 33 and cardiomyocytes, and interrogated the risk variants relevant to 9 brain-related and 7 

- 34 heart-related diseases ( **Methods, Supplementary Table 4** ). At the global level, these 

- 35 disease-relevant variants show context-dependent effects on the translation of the 

- 36 corresponding genes, as represented by the averaged effect sizes predicted by the _in silico_ 

- 37 mutagenesis assay ( **Fig. 4c** ). Specifically, the variants related to brain disorders, including 

- 38 Parkinson's disease (PD), neurodevelopmental disorder, and brain small vessel disease are 

- 39 predicted to induce an overall higher impact on the translation efficiency of the host genes in 

- 40 brain and neuron ( **Fig. 4c-d** ), while the variants in heart diseases, including cardiomyopathy, 

- 41 conotruncal heart malformations and heart failure, lead to the strongest translational 

- 42 influence in heart tissue ( **Fig. 4c,e** ). Notably, the translation-dependent genetic heritability of 

- 43 Alzheimer's disease (AD), amyotrophic lateral sclerosis (ALS) and atrophy are primarily 

- 44 related to macrophage, indicating the immune component of these brain diseases ( **Fig.** 45 **4c,f** ). 

- 46 We defined 3,041 brain- and heart-disease-relevant ClinVar variants that are predicted to 47 impact translation efficiency of 140 genes ( **Fig. 4g-h** , **Extended Data Fig. 4c-e,** 

- 48 **Supplementary Table 4),** using the gnomAD SNPs as background ( **Extended Data Fig.** 

- 49 **4c,f; Methods** ). The variants predicted to affect translation account for roughly 10% to 40% 

- 50 among the tested ClinVar loci across the 16 brain- and heart-related diseases ( **Extended** 51 **Data Fig. 4g** ). Of note, we excluded the nonsynonymous variants to avoid the potential 

7 

bioRxiv preprint doi: https://doi.org/10.1101/2024.02.26.582217; this version posted March 1, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

- 1 confusion of mechanisms mediated by protein sequence disruption ( **Extended Data Fig.** 2 **4c** ). For brain disorders, we identified 341 variants in ALS, 27 in AD, 113 for PD and 40 for 3 autism whose molecular mechanisms are likely attributed to influencing translation efficiency 4 ( **Extended Data Fig. 4d** ). For heart diseases, we uncovered 58 variants for congenital heart 5 disease (CHD), 2,236 for cardiomyopathy, 95 for cardiac arrhythmia and 33 for hypoplastic 

- 6 left heart syndrome that may lead to phenotypic dysfunctions via a translation-dependent 7 mechanism ( **Extended Data Fig. 4e** ). 

- 8 To further confirm that the mechanisms of these disease variants rely on their impacts on 9 translation rather than transcription, we asked whether these variants show eQTL effects 

- 10 based on the GTEx V8 datasets[10] . For the 33 brain-disease-related variants that were tested 11 in the GTEx dataset, none of them was identified as a significant eQTL in the 5 brain tissues 12 ( **Fig. 4i-j** ). For the 43 heart-disease-related variants that were tested by GTEx, only 2 

- 13 (4.65%) were identified as significant eQTLs in heart ( **Fig. 4i** ), with the vast majority showing 14 negligible eQTL effects ( **Fig. 4j** ). Notably, we further compared the 2 significant eQTLs to 15 their lead variants, and observed that their _p_ -values were considerably lower, indicating that 16 these 2 variants are unlikely to play causal eQTL roles ( **Extended Data Fig. 4h** ). These 17 observations together strongly approve that the variants we identified are dependent on a 18 mechanism of regulation at the translation instead of the transcription level. 

- 19 Of the 3,041 disease variants identified, 1,058 (35%) affect translation efficiency in at least 20 two tissues or cell types, while 1,983 (65%) function in a context-specific manner ( **Fig. 4k,** 21 **Extended Data Fig. 4i** ). For instance, the ALS-related chr5:179,824,018:C>T mutation in 22 _SQSTM1_ , which encodes an autophagy receptor and has been reported to be involved in 23 frontotemporal lobar degeneration (FTLD), AD and ALS[49–52] , leads to consistent translation 24 decrease in macrophage, brain, neuron, and heart contexts ( **Fig. 4l** ). Of note, the predicted 25 effects in macrophage (-1.04) and brain (-1.98) are over two folds stronger than the effects in 26 the neuron (-0.47) and heart (-0.33), reflecting a context-dependent regulation for the 

- 27 expression of _SQSTM1_ underlying ALS ( **Fig. 4l** ). The cardiomyopathy-related ClinVar locus, 28 chr1:156,134,495:G>T, which is located in _LMNA_ that encodes lamin A/C protein and plays 29 a fundamental role in maintaining chromatin structure[53,54] , also shows considerable influence 

- 30 on the _LMNA_ translation ( **Extended Data Fig. 4j** ). This cardiomyopathy-related variant 

- 31 causes the strongest translational impact in the heart context (0.98) over the other 

- 32 tissues/cell-types (0.24-0.42) ( **Extended Data Fig. 4j** ). To further confirm the reliability of the 33 _in silico_ mutagenesis in predicting the effect of disease variants, we performed luciferase 34 experiments and verified the translational disturbance of AD-associated variants in _PSEN1_ 35 and _PSEN2_ genes, respectively ( **Fig. 4m-n** ). 

- 36 Collectively, the combination of Translatomer and _in silico_ translation perturbation enables a 37 context-dependent interrogation of disease-relevant variants, with which we provided 38 mechanistic insights for multiple brain and heart diseases. 

- 39 **Discussion** 

- 40 In this study, we developed a multimodal and multi-input deep learning framework, namely 41 Translatomer, that predicts ribosome profiling signature using RNA-seq data and genomic 42 sequence as input. We demonstrated that the regulatory information embedded in the 

- 43 sequence can be learned and utilized by the model to better estimate translatome from 

- 44 transcriptome. Combining Translatomer and the further developed _in silico_ mutagenesis tool, 

- 45 we uncovered evolutionary constraints and disease risk variants that are ascribed to 46 translational regulation. 

- 47 Transcription and translation are two fundamental components of Central Dogma. However, 

- 48 the discrepancy between mRNA and protein levels has been increasingly realized[1–4] . While 

- 49 protein is arguably more closely related to individual phenotypes, mechanistic interpretation 

8 

bioRxiv preprint doi: https://doi.org/10.1101/2024.02.26.582217; this version posted March 1, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

- 1 of disease-related variants has been largely centered on mRNA levels that are measured 2 from RNA-seq data. For example, the number of expression QTL (eQTL) datasets (N = 933) 3 is over 20 folds of the numbers of protein QTL (pQTL) and ribosome profiling QTL (riboQTL) 4 datasets (N = 31 and 1, respectively), according to the Release 2.2 of QTLbase[12] . The 

- 5 relatively fewer research at the translation layer may partially account for the “missing 6 regulation” of genetic diseases. Our model enables an accurate prediction of translation 7 relying on the commonly-accessible RNA-seq data, which will facilitate the mechanistic 8 interrogation of translation in human diseases. Moreover, mining the regulatory information 

- 9 embedded in the sequence may help explain non-coding disease loci and shed light on the 

- 10 “missing regulation” problem. 

- 11 Natural language processing (NLP) models have been adapted to study the underlying 12 regulation and context of genomic sequence, considering the intrinsic similarity between 13 natural language and genomic sequence. The translation process in a cell is essentially a 14 process of decoding mRNA sequence, which involves not only the sequence of coding 15 regions, but also the regulatory information stemming from untranslated regions. Although 16 there have been several deep learning frameworks developed for modeling ribosome 17 profiling, our model for the first time integrates information from two modalities, including 18 RNA-seq data and genomic sequence, to improve the accuracy of prediction. Importantly, 19 the multi-input design of our model provides an opportunity to understand the gap between 20 translation and transcription at the regulatory layer of sequence. 

- 21 With the _in silico_ mutagenesis assay developed to estimate the effect of genetic variants on 22 translation, we systematically investigated the relationship between evolutionary constraint 23 and translational effect. Although UTR regions do not immediately alter protein sequence, 24 there are various regulatory elements in UTRs that modulate the translation efficiency of the 25 host genes. We examined two relevant but different aspects, including phyloP and MAF, 26 which represent evolution signals at the levels of inter-species and intra-human populations, 27 respectively. For both results, our model revealed that the effect on translation mediates the 28 evolutionary constraints of the variants in the UTR regions. 

- 29 Importantly, our model sheds light on 3,041 non-coding variants that are reported to be 30 relevant to 16 diseases, including ALS, schizophrenia, autism, AD, small vessel disease, 31 cardiomyopathy, congenital heart disease and more. We also identified 2,899 synonymous 32 variants, which do not alter protein sequence, that contribute to human diseases by 

- 33 influencing the translation efficiency of the coding regions. We excluded the possibility that 34 these variants function through transcriptional effect based on our observation that they are 35 eQTL-independent. We show that the risk variants of a certain disease tend to show an 36 overall stronger effect on translation in the relevant tissue. For example, the translatome of 37 neuronal diseases, including ALS, schizophrenia and autism, tends to be more responsive to 38 the genetic alterations in brain and neuron cells, while small vessel disease, heart failure and 39 cardiomyopathy are more relevant to heart. Interestingly, AD-related variants are predicted 

- 40 to cause stronger translational alteration in macrophage, instead of in neuron or brain, in line 41 with the recent realization that AD is an immune onset disorder[55] . Therefore, our results 

- 42 provided mechanistic insights into the disease variants that affect translation in a context43 specific fashion. 

- 44 Overall, Translatomer provides not only a framework for _de novo_ prediction of translatome 45 from the easily-accessible RNA-seq data, but also an interface for the interrogation of the 46 effect of genomic sequence on translation process. We envision that our model will help 47 accelerate our understanding of functional genomics and missing regulation in the field of 48 disease genetics. 

- 49 **Methods** 

9 

bioRxiv preprint doi: https://doi.org/10.1101/2024.02.26.582217; this version posted March 1, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

- 1 **Processing of ribosome profiling and the paired RNA-seq data** 

- 2 The ribosome profiling data and RNA-seq data used in this study were obtained from 

- 3 publicly available sources on the Gene Expression Omnibus (GEO) website 

- 4 (www.ncbi.nlm.nih.gov/geo). In total, we curated 40 paired datasets in raw FASTQ format 

- 5 ( **Supplementary Table 1, Supplementary Table 2** ), comprising 37 human datasets and 3 6 mouse datasets. 

- 7 For the ribosome profiling data preprocessing, we initiated the pipeline by excluding rRNA 8 and tRNA sequences. Reference rRNA and tRNA sequences were downloaded from the 9 UCSC table browser. We employed Bowtie2[56] (v.2.2.5) to align the raw Ribo-seq data 

- 10 against the reference rRNA and tRNA sequences. Subsequently, the resulting reads that did 11 not align to rRNA and tRNA were mapped to the hg38 human reference genome and the 

- 12 mm10 mouse genome, respectively, utilizing Bowtie2 with the "--local" parameter. We 

- 13 employed SAMtools[57] (v.1.6) to convert the mapped reads into BAM (Binary Alignment Map) 

- 14 format, followed by sorting the resulting BAM files. To ensure signal consistency across 

- 15 diverse cell lines, we adopted a strategy of merging FASTQ data from various replicates. 

- 16 Finally, the processed BAM file was transformed into the bigwig format employing 17 bamCoverage[58] (v.3.5.1), with the "--binSize 1" parameter. 

- 18 For the RNA-seq data preprocessing, quality control was first performed using FASTP[59] 19 (v.0.23.2), and low-quality reads were trimmed or removed. Subsequently, we performed 

- 20 sequence alignment using Bowtie2 with the command "--local" to align the processed RNA21 seq reads to the reference genome. The aligned reads were then converted into BAM format 22 using SAMtools. Then we merged the BAM files generated from different replicates into a 23 single, unified BAM file. Finally, we utilized the bamCoverage tool with the "--binSize 1" 24 parameter to create bigwig files. 

- 25 **Input and output preprocessing for the model** 

- 26 **Input** : We defined gene regions as the target regions for each input. Specifically, we 

- 27 extracted the genomic intervals including chromosomes, start site, and end site from the 

- 28 gene annotation file in the GFF format downloaded from GENCODE (v43) by selecting 

- 29 'protein_coding' in the column 'gene_type', and subsequently saved into a BED file, serving 

- 30 as the target regions of our model. To define the region for training, we fed in the start and 

- 31 end positions and obtained a region of 65,536 bp centered at the middle of each gene. If a 

- 32 gene is shorter than 65,536 bp, the region upstream of TSS and downstream of TES will 33 also be included. 

- 34 For the processing of gene sequence input, we used the reference genome sequence (hg38 

- 35 and mm10) from the UCSC Genome Browser database. The original FASTA file includes 

- 36 four types of nucleotides and ‘N’ for unknown nucleotides. We retained the ‘N’ nucleotides 37 and encoded them as the fifth ‘nucleotide’ type. We employed one-hot encoding to represent 38 DNA sequences, where each nucleotide was mapped to a 5-dimensional vector (A = [1, 0, 0, 39 0, 0], T = [0, 1, 0, 0, 0], C = [0, 0, 1, 0, 0], G = [0, 0, 0, 1, 0], N = [0, 0, 0, 0, 1]). 

- 40 RNA-seq sequence coverage values of target regions are extracted using the Python 

- 41 package pyBigWig from the bigwig files and resized to 65,536 bp utilizing the _resize_ function 

- 42 within the _Interval_ module of the kipoiseq Python package. The same procedures were used 

- 43 to obtain aggregated RNA-seq signals and were subsequently used as input for the model. 

- 44 To mitigate the effect of extreme values, we performed a log(x + 1) transformation on both 45 RNA-seq and Ribo-seq bigWig files. 

- 46 The input consists of RNA-seq and gene sequence. We combined the one-dimensional 

- 47 RNA-seq value and five-dimensional gene sequence, which resulted in a six-dimension 

- 48 vector (N × 65,536 × 6). The combined features were transposed into dimension (N × 6 × 

- 49 65,536) as inputs for the Translatomer model, where N is the total sample size. 

10 

bioRxiv preprint doi: https://doi.org/10.1101/2024.02.26.582217; this version posted March 1, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

- 1 **Output** : Following the same way of preprocessing for RNA-seq data, we extracted 2 sequencing coverage values of Ribo-seq from bigwig files, which were initially of length 3 65,536. Then the 65,536 dimensions were aggregated into values of length 1,024 with a bin 

- 4 size of 64. These aggregated Ribo-seq values with shape (N × 1024) were set as the output 5 for the Translatomer model. 

- 6 **Model architecture of Translatomer** 

- 7 The Translatomer model takes the gene sequence and RNA-seq as inputs, and Ribo-seq as 8 output. The Translatomer architecture consists of an input layer, a transformer tower, and an 9 output layer[27] . The architecture was implemented in Pytorch. 

- 10 The input layer is composed of a one-layer one-dimension convolution block (nn.Conv1d 11 with kernel size = 129, stride = 128, and padding = 64), a Batch Normalization layer, and a 12 ReLU activation layer. The input layer transforms the input dimension from (N × 6 × 65,536) 13 to (N × 512 × 512) to feed into the transformer tower, where N is the batch size. 

- 14 The transformer tower is an attention module composed of a 12-layer Transformer 

- 15 EncoderLayer block (nn.TransformerEncoderLayer with hidden dimension is 512 and 

- 16 number of attention heads is 8). Relative key-query positional embedding is also applied and 

- 17 the maximum length is set to be 512. The Transformer tower is responsible for extracting the 

- 18 features from input RNA-seq and DNA sequences. The dropout rate is set to 0.1 in the 19 positional encoding and within each Transformer layer. 

- 20 The output layer is composed of a one-layer one-dimension convolution block (nn.Conv1d 

- 21 with kernel size = 3, stride = 1, and padding = 1) and a fully connected layer (nn.Linear), and 22 a Dropout layer with dropout rate of 0.1, ReLU activation. The output layer transforms the 

- 23 features extracted by the transformer tower into output (N × 1 × 1024) and squeezes into (N 24 × 1024) as predicted ribosome profiling coverage. 

- 25 The mean-squared error (MSE) loss is calculated between the predicted and the 26 experimental Ribo-seq tracks (ground truth). The average Pearson correlation coefficient 27 (PCC) is calculated to evaluate the model. 

- 28 **Model training, validation and testing** 

- 29 The training data comprises the reference gene sequence and RNA-seq signal as inputs, 30 and Ribo-seq signal output, where the pairwise RNA-seq and Ribo-seq were obtained from 31 33 human tissues and cell lines. Genes located in chromosomes 10 and 15 were used as 

- 32 the validation set and the test set, respectively, and the genes in the remaining 33 chromosomes were utilized for model training. 

- 34 The Translatomer model was trained within Pytorch Lightning (v.1.7.6) framework with a 35 batch size of 32, AdamW optimizer (learning rate = 1e-5), a weight decay of 0.05, and early 36 stopping with a patience of 8 epochs. A cosine learning rate scheduler with 2,000 warm-up 37 steps was employed for stabilizing training. Two types of data augmentations were applied, 38 including reverse complementation of the sequence and flipping of the target Ribo-seq and 39 RNA-seq values. The model achieved minimal validation loss after 38 epochs of training on 40 a single NVIDIA Tesla 80G A100 GPU. 

- 41 **Benchmark with the state-of-the-art methods** 

- 42 We compared our model with two state-of-the-art methods for modeling ribosome density: 43 iXnos[26] , a machine learning based approach, and RiboMIMO[31] , a deep learning architecture. 44 We used ribosome profiling data from K562, epithelial cells, brain, and HepG2 human cell 

- 45 lines for the model comparison. Our model takes both RNA-seq and full mRNA sequence (5’ 

- 46 UTR, coding region, and 3’ UTR) as input, while the other two models take the coding region 

11 

bioRxiv preprint doi: https://doi.org/10.1101/2024.02.26.582217; this version posted March 1, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

- 1 of mRNA sequence as input. We strictly followed the same mRNA sequence encoding 2 methods as the original papers for iXnos and RiboMIMO, with both methods taking a 3 preprocessing step to encode the coding sequence as 3-bp codons. In this scheme, codons 4 are represented as one-hot vectors of 64 dimensions, while nucleotides are formed by 

- 5 concatenating three one-hot vectors representing the four nucleotide types (A, C, G, and T). 6 Similarly, amino acids and stop codons are represented as one-hot vectors of 21 

- 7 dimensions. To robustly evaluate the performance of the models, we used an 11-fold cross8 validation by holding out genes in different chromosomes as validation and testing datasets 9 at each fold. 

- 10 For a fair and straightforward comparison under a consistent feature condition, we adjusted 

- 11 the input and output sequence lengths for each of the models. We utilized an input length of 12 5,120 for our model, and 1,024 as the length of the output Ribo-seq signal. For the other 

- 13 codon-based models, both the input and output lengths were set to 1,707, corresponding to 14 a 5,121 sequence length (1,707 x 3 bp). This adjusted data size allows for a more focused 

- 15 comparison of model performance. The iXnos and RiboMIMO models were implemented 

- 16 based on the publicly available code provided from the original papers. We used the best 

- 17 hyperparameter settings as mentioned in the papers for each of the models, and then 

- 18 evaluated model performance using the average Pearson correlation coefficient (PCC). The 

- 19 comparison gave rise to accuracies ranging from 0.31 to 0.49 for iXnos, and 0.45 to 0.55 for 

- 20 RiboMIMO, which were both comparable to the accuracies reported by the original 21 papers[26,31] . 

- 22 

## **Contribution score of gene sequence** 

- 23 We employed a backpropagation algorithm to compute the gradient of the model's output in 24 correspondence to the input sequence. Specifically, we used the gradient × input[60] approach 

- 25 to compute the contribution score of each position in the input sequence of the model. To 

- 26 remove the effect of RNA-seq input, we normalized the input × gradient results over RNA27 seq. 

- 28 _**In silico**_ **mutagenesis effect scoring** 

- 29 For each variant and locus, we calculated an _in silico_ mutagenesis effect score to estimate 

- 30 its impact on translation. This score is defined as the difference between the prediction 

- 31 generated from the original input (reference allele) and the prediction derived from the 32 perturbed input (alternative allele). The representation is expressed as follows: 

- 33 𝐸 = ∑!)*+&$'&(𝑓(𝑥!"#, 𝑥$%&) −𝑓(𝑥!"#, 𝑥'!()) , 

- 34 where 𝑥!"# represents the RNA-seq signals,  𝑥$%& represents the modified sequence with the 35 alternative allele, while 𝑥'!( represents the reference genome sequence. The [start:end] 

- 36 notations denote the start and end bins encompassing the start codon bin and all coding 37 sequence (CDS) regions, respectively. 

- 38 **Mutational effect evaluation against Kozak motifs** 

- 39 We first utilized the Kozak motif, which is a well-known sequence consensus that drives 40 translation initiation, as a positive control to evaluate the performance of the _in silico_ 

- 41 mutagenesis tool that we established. For each gene in the genome, the position -3 relative 

- 42 to the ATG start codon, which is crucial in the Kozak motif, was mutated to the other three 

- 43 nucleotides, and the mutation effects were calculated. For example, for a gene with an “A” at 

- 44 position -3, the _in silico_ mutation effect upon _in silico_ mutations to G, T, and C were 

- 45 quantified, respectively. Additionally, for all the genes with a “G” at their positions +4, we 

- 46 performed _in silico_ mutation to A, T, and C, and estimated their effects on the translation 

- 47 predictions. The general effects of _in silico_ mutations at these two positions were examined 48 across all the genes in the genome. We tried two different regions to define _in silico_ 

12 

bioRxiv preprint doi: https://doi.org/10.1101/2024.02.26.582217; this version posted March 1, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

- 1 mutagenesis effect on translation, one was based on the start codon bin that represents the 2 translation initiation ramp, and the other one was based on the whole coding region. The 3 mutational effects based on these two regions were highly consistent with each other, and 4 were both in concordance with the known regulatory roles of the Kozak sequence. 

- 5 **Evolutionary constraints assessed by** _**in silico**_ **mutagenesis effect on translation** 

- 6 We tested the potential relationship between the effects on translation efficiency and the 7 evolutionary constraints for the variants collected by the Genome Aggregation Database 8 (gnomAD)[42] . This analysis was confined to the genetic variants located in the gene regions, 

- 9 including 5’ UTRs, coding regions, and 3’ UTRs, which resulted in a total of 851,636 

- 10 variants. Evolutionary constraint was represented by minor allele frequency (MAF), which 

- 11 was obtained from the gnomAD annotation, as well as phyloP score, which was downloaded 

- 12 from the UCSC genome browser (basewise conservation scores of 99 vertebrate genomes 

- 13 with human). MAF and phyloP represent the evolutionary constraint within human 

- 14 populations and across species, respectively. For each of these variants, we calculated the 15 effect on translation based on the _in silico_ tool detailed above, and then performed 

- 16 association analysis with MAF and phyloP, respectively. The comparison was further 

- 17 partitioned based on the mRNA location of variants, including 5’ UTRs, 3’ UTRs, and the 18 synonymous and nonsynonymous variants in coding regions. 

- 19 **Experimental validation using luciferase reporter assays** 

- 20 To examine the effect of mutations on translation, we constructed reporter plasmids based 

- 21 on pmirGLO Dual-Luciferase miRNA Target Expression Vector (Promega). We used 

- 22 ClonExpress II One Step Cloning Kit (Vazyme, C112) to insert the mRNA 5' UTR and CDS 23 regions that contain the mutations of interest to the upstream of FLAG-T2A tag. 

- 24 Subsequently, a mutation primer was designed and synthesized to introduce site-specific 

- 25 mutations based on the wildtype plasmids. The mutagenesis PCR was performed using the 

- 26 Q5® High-Fidelity 2X Master Mix, followed by DpnI digestion of the original plasmid. Gel 

- 27 purification and re-ligation steps were carried out. The wild type and mutation plasmids were 28 then purified using the EasyPure® HiPure Plasmid MiniPrep Kit (Transgen, EM111-01). 

- 29 HEK-293T cells were cultured in DMEM medium, supplemented with 10% FBS (Gibco) and 

- 30 1% glutaMAX (Gibco). Transfection of HEK-293T cells was performed using lipo3000 

- 31 (Invitrogen, L3000001), following the instructions provided in the manuscript. Briefly, the 

- 32 plasmid and P3000 were diluted in Opti-MEM, while lipo3000 was diluted in a separate tube 

- 33 of Opti-MEM. The two tubes of medium were mixed, and the resulting complex was added to 34 the cells. 

- 35 After 72 hours of transfection with the reporter plasmid, the activity of firefly luciferase was 36 analyzed using the Dual-Glo® Luciferase Assay System (Promega, E2920), along with the 37 Renilla luciferase control, to assess the transfection efficiency and normalization. 

- 38 **Acknowledgements** 

- 39 We thank Dr. Xiaoyu Li for sharing the luciferase reporter plasmid for the experimental 40 validation of the identified disease risk loci. We thank Dr. Lei Hou for the discussion and 41 suggestions. We thank the members in the Xiong Lab for discussion and suggestions 

- 42 throughout the project. We thank the support from the core facilities and computing platform 43 of Liangzhu Laboratory at Zhejiang University. This work was supported by the National 44 Natural Science Foundation of China nos. 32370609 and 92353301 to X.X. and no. 

- 45 82303974 to J.L., and the funding from Liangzhu Laboratory at Zhejiang University and the 46 State Key Laboratory of Transvascular Implantation Devices. 

- 47 **Author Contributions** 

13 

bioRxiv preprint doi: https://doi.org/10.1101/2024.02.26.582217; this version posted March 1, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

- 1 This study was designed by J.H., L.X., and X.X., and directed and coordinated by X.X.. J.H., 

- 2 C.L. trained and fine-tuned the model with the help and under supervision of J.N., K.D., L.X., 

- 3 Y.M., M.K. and X.X.. S.S. and K.C. performed experimental validation under supervision of 

- 4 J.L. and X.H.. All authors participated in the discussion of the project. J.H., L.X. and X.X. 5 wrote the manuscript. 

- 6 

## **Competing interests** 

- 7 The authors declare no competing interests. 

- 8 

## **Code availability** 

- 9 The code will be available upon formal publication. 

- 10 

## **Data availability** 

- 11 All data is publicly available at GEO, with detailed information and accession numbers 12 available in Table S1 and Table S2. 

- 13 **References** 

- 14 1. Liu, Y., Beyer, A. & Aebersold, R. On the Dependency of Cellular Protein Levels on 15 mRNA Abundance. _Cell_ **165** , 535–550 (2016). 

- 16 2. Fortelny, N., Overall, C. M., Pavlidis, P. & Freue, G. V. C. Can we predict protein from 17 mRNA levels? _Nature_ **547** , E19–E20 (2017). 

- 18 3. Buccitelli, C. & Selbach, M. mRNAs, proteins and the emerging principles of gene 19 expression control. _Nat. Rev. Genet._ **21** , 630–644 (2020). 

- 20 4. Franks, A., Airoldi, E. & Slavov, N. Post-transcriptional regulation across human tissues. 21 _PLoS Comput. Biol._ **13** , e1005535 (2017). 

- 22 5. Edfors, F. _et al._ Gene-specific correlation of RNA and protein levels in human cells and 23 tissues. _Mol. Syst. Biol._ **12** , 883 (2016). 

- 24 6. Ward, L. D. & Kellis, M. Interpreting noncoding genetic variation in complex traits and 25 human disease. _Nat. Biotechnol._ **30** , 1095–1106 (2012). 

- 26 7. Tak, Y. G. & Farnham, P. J. Making sense of GWAS: using epigenomics and genome 27 engineering to understand the functional relevance of SNPs in non-coding regions of 28 the human genome. _Epigenetics Chromatin_ **8** , 57 (2015). 

- 29 8. Võsa, U. _et al._ Large-scale cis- and trans-eQTL analyses identify thousands of genetic 30 loci and polygenic scores that regulate blood gene expression. _Nat. Genet._ **53** , 1300– 31 1310 (2021). 

- 32 9. Kerimov, N. _et al._ A compendium of uniformly processed human gene expression and 33 splicing quantitative trait loci. _Nat. Genet._ **53** , 1290–1299 (2021). 

- 34 10. GTEx Consortium. The GTEx Consortium atlas of genetic regulatory effects across 35 human tissues. _Science_ **369** , 1318–1330 (2020). 

- 36 11. Connally, N. J. _et al._ The missing link between genetic association and regulatory 37 function. _Elife_ **11** , (2022). 

- 38 12. Huang, D. _et al._ QTLbase2: an enhanced catalog of human quantitative trait loci on 39 extensive molecular phenotypes. _Nucleic Acids Res._ **51** , D1122–D1128 (2023). 

- 40 13. Alberts, B. _et al. Molecular Biology of the Cell_ . (Garland Science, 2002). 

- 41 14. Khan, Z. _et al._ Primate transcript and protein expression levels evolve under 42 compensatory selection pressures. _Science_ **342** , 1100–1104 (2013). 

14 

bioRxiv preprint doi: https://doi.org/10.1101/2024.02.26.582217; this version posted March 1, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

- 1 15. Battle, A. _et al._ Genomic variation. Impact of regulatory variation from RNA to protein. 2 _Science_ **347** , 664–667 (2015). 

- 3 16. Ingolia, N. T., Ghaemmaghami, S., Newman, J. R. S. & Weissman, J. S. Genome-wide 4 analysis in vivo of translation with nucleotide resolution using ribosome profiling. 5 _Science_ **324** , 218–223 (2009). 

- 6 17. Brar, G. A. & Weissman, J. S. Ribosome profiling reveals the what, when, where and 7 how of protein synthesis. _Nat. Rev. Mol. Cell Biol._ **16** , 651–664 (2015). 

- 8 18. Witte, F. _et al._ A trans locus causes a ribosomopathy in hypertrophic hearts that affects 9 mRNA translation in a protein length-dependent fashion. _Genome Biol._ **22** , 191 (2021). 

- 10 19. Li, Q. _et al._ Genome-wide search for exonic variants affecting translational efficiency. 11 _Nat. Commun._ **4** , 2260 (2013). 

- 12 20. Long, E., Wan, P., Chen, Q., Lu, Z. & Choi, J. From function to translation: Decoding 13 genetic susceptibility to human diseases via artificial intelligence. _Cell Genom_ **3** , 100320 14 (2023). 

- 15 21. Eraslan, G., Avsec, Ž., Gagneur, J. & Theis, F. J. Deep learning: new computational 16 modelling techniques for genomics. _Nat. Rev. Genet._ **20** , 389–403 (2019). 

- 17 22. Huang, X., Rymbekova, A., Dolgova, O., Lao, O. & Kuhlwilm, M. Harnessing deep 18 learning for population genetic inference. _Nat. Rev. Genet._ (2023) doi:10.1038/s4157619 023-00636-3. 

- 20 23. Acosta, J. N., Falcone, G. J., Rajpurkar, P. & Topol, E. J. Multimodal biomedical AI. _Nat._ 21 _Med._ **28** , 1773–1784 (2022). 

- 22 24. Cui, H., Hu, H., Zeng, J. & Chen, T. DeepShape: estimating isoform-level ribosome 23 abundance and distribution with Ribo-seq data. _BMC Bioinformatics_ **20** , 678 (2019). 

- 24 25. Hu, H. _et al._ Riboexp: an interpretable reinforcement learning framework for ribosome 25 density modeling. _Brief. Bioinform._ **22** , (2021). 

- 26 26. Tunney, R. _et al._ Accurate design of translational output by a neural network model of 27 ribosome distribution. _Nat. Struct. Mol. Biol._ **25** , 577–582 (2018). 

- 28 27. Vaswani, A. _et al._ Attention Is All You Need. (2017). 

- 29 28. Imataka, H., Gradi, A. & Sonenberg, N. A newly identified N-terminal amino acid 30 sequence of human eIF4G binds poly(A)-binding protein and functions in poly(A)31 dependent translation. _EMBO J._ **17** , 7480–7489 (1998). 

- 32 29. Wells, S. E., Hillner, P. E., Vale, R. D. & Sachs, A. B. Circularization of mRNA by 33 eukaryotic translation initiation factors. _Mol. Cell_ **2** , 135–140 (1998). 

- 34 30. Tarun, S. Z., Jr & Sachs, A. B. Association of the yeast poly(A) tail binding protein with 35 translation initiation factor eIF-4G. _EMBO J._ **15** , 7168–7177 (1996). 

- 36 31. Tian, T., Li, S., Lang, P., Zhao, D. & Zeng, J. Full-length ribosome density prediction by 37 a multi-input and multi-output model. _PLoS Comput. Biol._ **17** , e1008842 (2021). 

- 38 32. Castillo Bennett, J., Roggero, C. M., Mancifesta, F. E. & Mayorga, L. S. Calcineurin39 mediated dephosphorylation of synaptotagmin VI is necessary for acrosomal 40 exocytosis. _J. Biol. Chem._ **285** , 26269–26278 (2010). 

- 41 33. Roggero, C. M. _et al._ Protein kinase C-mediated phosphorylation of the two polybasic 42 regions of synaptotagmin VI regulates their function in acrosomal exocytosis. _Dev. Biol._ 43 **285** , 422–435 (2005). 

- 44 34. Li, D. _et al._ Regulation of Kruppel-like factor 6 tumor suppressor activity by acetylation. 45 _Cancer Res._ **65** , 9216–9225 (2005). 

15 

bioRxiv preprint doi: https://doi.org/10.1101/2024.02.26.582217; this version posted March 1, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

- 1 35. Tian, F. _et al._ KLF6 Induces Apoptosis in Human Lens Epithelial Cells Through the 2 ATF4-ATF3-CHOP Axis. _Drug Des. Devel. Ther._ **14** , 1041–1055 (2020). 

- 3 36. Cockman, E., Anderson, P. & Ivanov, P. TOP mRNPs: Molecular Mechanisms and 4 Principles of Regulation. _Biomolecules_ **10** , (2020). 

- 5 37. Meyuhas, O. Synthesis of the translational apparatus is regulated at the translational 6 level. _Eur. J. Biochem._ **267** , 6321–6330 (2000). 

- 7 38. Kozak, M. The scanning model for translation: an update. _J. Cell Biol._ **108** , 229–241 8 (1989). 

- 9 39. Kozak, M. Point mutations define a sequence flanking the AUG initiator codon that 

- 10 modulates translation by eukaryotic ribosomes. _Cell_ **44** , 283–292 (1986). 

- 11 40. Tuller, T. _et al._ An evolutionarily conserved mechanism for controlling the efficiency of 12 protein translation. _Cell_ **141** , 344–354 (2010). 

- 13 41. Verma, M. _et al._ A short translational ramp determines the efficiency of protein 14 synthesis. _Nat. Commun._ **10** , 5774 (2019). 

- 15 42. Karczewski, K. J. _et al._ The mutational constraint spectrum quantified from variation in 16 141,456 humans. _Nature_ **581** , 434–443 (2020). 

- 17 43. Rhead, B. _et al._ The UCSC Genome Browser database: update 2010. _Nucleic Acids_ 18 _Res._ **38** , D613–9 (2010). 

- 19 44. Sun, L. _et al._ Predicting dynamic cellular protein-RNA interactions by deep learning 20 using in vivo RNA structures. _Cell Res._ **31** , 495–516 (2021). 

- 21 45. Siepel, A., Pollard, K. S. & Haussler, D. New Methods for Detecting Lineage-Specific 22 Selection. _Res. Comput. Mol. Biol._ 190–205 (2006). 

- 23 46. Josephs, E. B., Lee, Y. W., Stinchcombe, J. R. & Wright, S. I. Association mapping 24 reveals the role of purifying selection in the maintenance of genomic variation in gene 25 expression. _Proc. Natl. Acad. Sci. U. S. A._ **112** , 15390–15395 (2015). 

- 26 47. Park, C. Y. _et al._ Genome-wide landscape of RNA-binding protein target site 27 dysregulation reveals a major impact on psychiatric disorder risk. _Nat. Genet._ **53** , 166– 28 173 (2021). 

- 29 48. Landrum, M. J. _et al._ ClinVar: improvements to accessing data. _Nucleic Acids Res._ **48** 30 D835–D844 (2020). 

- 31 49. Turco, E. _et al._ Reconstitution defines the roles of p62, NBR1 and TAX1BP1 in ubiquitin 32 condensate formation and autophagy initiation. _Nat. Commun._ **12** , 5212 (2021). 

- 33 50. Bjørkøy, G. _et al._ p62/SQSTM1 forms protein aggregates degraded by autophagy and 34 has a protective effect on huntingtin-induced cell death. _J. Cell Biol._ **171** , 603–614 35 (2005). 

- 36 51. Rubino, E. _et al._ SQSTM1 mutations in frontotemporal lobar degeneration and 37 amyotrophic lateral sclerosis. _Neurology_ **79** , 1556–1562 (2012). 

- 38 52. Ma, S., Attarwala, I. Y. & Xie, X.-Q. SQSTM1/p62: A Potential Target for 39 Neurodegenerative Disease. _ACS Chem. Neurosci._ **10** , 2094–2114 (2019). 

- 40 53. Lin, F. & Worman, H. J. Structural organization of the human gene encoding nuclear 41 lamin A and nuclear lamin C. _J. Biol. Chem._ **268** , 16321–16326 (1993). 

- 42 54. Kamat, A. K., Rocchi, M., Smith, D. I. & Miller, O. J. Lamin A/C gene and a related 43 sequence map to human chromosomes 1q12.1-q23 and 10. _Somat. Cell Mol. Genet._ 44 **19** , 203–208 (1993). 

- 45 55. Gjoneska, E. _et al._ Conserved epigenomic signals in mice and humans reveal immune 

16 

bioRxiv preprint doi: https://doi.org/10.1101/2024.02.26.582217; this version posted March 1, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

- 1 basis of Alzheimer’s disease. _Nature_ **518** , 365–369 (2015). 

- 2 56. Langmead, B. & Salzberg, S. L. Fast gapped-read alignment with Bowtie 2. _Nat._ 3 _Methods_ **9** , 357–359 (2012). 

- 4 57. Li, H. _et al._ The Sequence Alignment/Map format and SAMtools. _Bioinformatics_ **25** 5 2078–2079 (2009). 

- 6 58. Ramírez, F. _et al._ deepTools2: a next generation web server for deep-sequencing data 7 analysis. _Nucleic Acids Res._ **44** , W160–5 (2016). 

- 8 59. Chen, S., Zhou, Y., Chen, Y. & Gu, J. fastp: an ultra-fast all-in-one FASTQ 9 preprocessor. _Bioinformatics_ **34** , i884–i890 (2018). 

- 10 60. Shrikumar, A., Greenside, P. & Kundaje, A. Learning Important Features Through 11 Propagating Activation Differences. (2017). 

- 12 

17 

Figure 1 bioRxiv preprint doi: https://doi.org/10.1101/2024.02.26.582217; this version posted March 1, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is a made available under aCC-BY-NC-ND 4.0 International licenseb . 

**==> picture [565 x 727] intentionally omitted <==**

**----- Start of picture text -----**<br>
Model overview Model application and interpretation<br>Ribosome profiling  De novo  prediction<br>(output tracks)<br>1024<br>AAAAA<br>ReLU AAAAAAAAAA AAAAA<br>Output layer Linear<br>Conv1D RNA-seq Ribo-seq<br>512 × 512<br>Evolutionary constraint underlying translation regulation<br>Transformer<br>x12<br>Transformer Encoder Layer<br>Tower Positional<br>Encoding<br>512 × 512<br>ReLU<br>Input layer BatchNorm<br>Conv1D<br>6 × 65,536 Increased phyloP Increased MAF<br> Transpose<br>Disease variant interpretation ( in silico  mutagenesis)<br>AAAAA<br>Concatenate signals AUG AAAAA<br>Log change One-hot Translation-dependent<br>AUG AAAAA mechanism<br>Disease<br>RNA-seq Gene sequence variant AAAAA<br>(input 1) (input 2)<br>c Comparison of the performance between  d Model performance evaluated by  e Enrichments of observed/predicted<br>ribosome profiling prediction models Pearson correlation coefficient signals in different gene regions<br>Model<br>1.00 Methods RNA−seq only Scaled<br>iXnos RNA-seq + Gene sequence 3' UTR enrichment<br>RiboMIMO 0.8 1.5<br>0.75 Translatomer Intron 0<br>−1.5<br>0.6 5' UTR<br>0.50<br>Start codon<br>0.4<br>CDS<br>0.25<br>0.2<br>Stop codon<br>0.00<br>K562 Epithelial Brain HepG2 0.0<br>Train Validation Test<br>Dataset<br>f g<br>2 [Observed Ribo-seq]<br>Performance comparison between models with and<br>without sequence as input 0<br>2 Observed RNA-seq PCC = 0.41<br>RNA-seq + gene sequence<br>(with sequence) 0<br>P = 0.006<br>RNA-seq only 2 Predicted Ribo-seq (RNA-seq + gene sequence) PCC = 0.78<br>(w/o sequence)<br>0<br>0.5 0.6 0.7 0.8<br>Pearson correlation coefficient 2 Predicted Ribo-seq (RNA-seq only) PCC = 0.70<br>RNA-seq + gene sequence 0<br>(with sequence)<br>P = 0.042 2 Predicted Ribo-seq (RNA-seq, gene sequence masked)<br>RNA-seq only PCC = 0.41<br>(w/o sequence)<br>0<br>0.1 0.2 0.3 114,090 kb 114,110 kb 114,130 kb 114,150 kb<br>MSE loss<br>chr1:114,088,812-114,154,348 SYT6<br>A T A C T G G T A C G N<br>Decreased impact<br>Increased impact on translation<br>on translation<br>Observed Observed Predicted<br>RNA-seq Ribo-seq Ribo-seq<br>Translational effect<br>PCC<br>PCC<br>signal<br>Observed<br>signal<br>Observed<br>signal<br>Predicted<br>signal<br>Predicted<br>signal<br>Predicted<br>**----- End of picture text -----**<br>


bioRxiv preprint doi: https://doi.org/10.1101/2024.02.26.582217; this version posted March 1, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

## **Figure legends** 

## **Figure 1. Sequence information bridges the gap between transcription and translation** 

- a) Overview of the multimodal and multi-input design of Translatomer. The model takes in RNA-seq and gene sequence as inputs to predict ribosome profiling signals. 

- b) The applications of the model, including _de novo_ prediction for unseen data, evolutionary constraint interrogation and translation-dependent disease variant interpretation. 

- c) Comparison of the accuracy between Translatomer and other cutting-edge ribosome profiling prediction models, including iXnos and RiboMIMO, using an 11-fold cross-validation strategy in K562, epithelial cells, brain and HepG2 datasets. Translatomer consistently outperforms the other models across different cell type contexts. 

- d) The training, validation and testing Pearson correlation coefficients of the RNA-seq only model and the full model across the 33 cell lines and tissues. 

- e) Enrichments of the observed RNA-seq, and the observed and predicted ribosome profiling signals in different gene regions. Hierarchical clustering reveals that the predicted ribosome profiling resembled the observed ribosome profiling signal. 

- f) Pearson correlation (upper) and MSE loss (bottom) between the observed versus the predicted ribosome profiling across the 33 datasets for the full model with sequence information and the RNAseq only model. Wilcoxon rank-sum test is used for the comparison between the two models. 

- g) Example tracks showing the observed/predicted ribosome profiling and RNA-seq signals in the _SYT6_ gene. Pearson correlation coefficient against the observed Ribo-seq signal is labeled at the top right corner for each model. 

Figure 2 bioRxiv preprint doi: https://doi.org/10.1101/2024.02.26.582217; this version posted March 1, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

**==> picture [8 x 10] intentionally omitted <==**

**----- Start of picture text -----**<br>
d<br>**----- End of picture text -----**<br>


**==> picture [573 x 616] intentionally omitted <==**

**----- Start of picture text -----**<br>
a<br>De novo  prediction in  human De novo  prediction in  mouse<br>Accuracy Loss<br>1.00 with seq w/o seq 0.75 Accuracy Loss<br>Accuracy of the 1.00 0.75<br>with seq w/o seq<br>trained model (with seq)<br>0.75<br>0.50 with seq w/o seq 0.75<br>0.50 with seq w/o seq<br>0.50<br>0.50<br>MSE loss of the<br>0.25 trained model (with seq)<br>0.25<br>0.25<br>0.25<br>0.00 0.00<br>0.00 0.00<br>b c<br>Translatomer captures context-dependent ribosome RNA-seq of  KLF6  shows a neglible specificity<br>profiling across cell-types/tissues ( KLF6  locus) across cell-types/tissues<br>Observed ribosome profiling in epithelial Observed RNA-seq in epithelial<br>5<br>5<br>0<br>0<br>5 Predicted ribosome profiling in epithelial Observed RNA-seq in hTERT-RPE1<br>PCC = 0.76 PCC = 0.92<br>5<br>0 0<br>chr10 3,778 kb 3,782 kb 3,786 kb<br>Predicted ribosome profiling in hTERT-RPE1 (an epithelial cell-line)<br>5<br>PCC = 0.77 Non-epithelial tissue/cell<br>0 Observed RNA-seq in prostate<br>PCC = 0.85<br>chr10 3,778 kb 3,782 kb 3,786 kb 5<br>Non-epithelial tissue/cell 0<br>5 Predicted ribosome profiling in prostate<br>PCC = 0.64 Observed RNA-seq in rhabdomyosarcoma<br>PCC = 0.95<br>5<br>0<br>0<br>chr10 3,778 kb 3,782 kb 3,786 kb<br>5 Predicted ribosome profiling in rhabdomyosarcoma<br>PCC = 0.62<br>KLF6<br>0<br>chr10 3,778 kb 3,782 kb 3,786 kb<br>KLF6<br>EpithelialhTERT−RPE1RhabdomyosarcomaProstate EpithelialhTERT−RPE1RhabdomyosarcomaProstate<br>Brain Heart Liver Brain Heart Liver<br>MSE Loss<br>MSE Loss<br>Pearson correlation coefficient<br>Pearson correlation coefficient<br>signal<br>Observed signal<br>Observed<br>signal<br>Predicted signal<br>Observed<br>signal<br>Predicted<br>signal<br>Observed<br>signal<br>Predicted<br>signal<br>Observed<br>signal<br>Predicted<br>**----- End of picture text -----**<br>


bioRxiv preprint doi: https://doi.org/10.1101/2024.02.26.582217; this version posted March 1, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

## **Figure 2. Translatomer enables accurate** _**de novo**_ **prediction of ribosome profiling** 

- a) Pearson correlation coefficient (left) and MSE loss (right) of _de novo_ prediction of ribosome profiling in 4 human tissues/cell lines that are not used in the training set. The accuracy of the trained full model with sequence is indicated with the red dotted line. 

- b) Observed and predicted ribosome profiling tracks of _KLF6_ in epithelial and non-epithelial cell contexts. The Pearson correlation coefficient is calculated against the observed signal in epithelial and is labeled at the top right. 

- c) Observed RNA-seq tracks of _KLF6_ in epithelial and non-epithelial cells. The Pearson correlation coefficient is calculated against the RNA-seq signal in epithelial and is labeled at the top right. 

- d) Pearson correlation coefficient (left) and MSE loss (right) of _de novo_ prediction of ribosome profiling in mouse tissues. 

Figure 3 bioRxiv preprint doi: https://doi.org/10.1101/2024.02.26.582217; this version posted March 1, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is a Contribution score surrounding start/stop codonsmade available under aCC-BY-NC-ND 4.0 International licenseb . Contribution of sequence in different regions 

**==> picture [582 x 773] intentionally omitted <==**

**----- Start of picture text -----**<br>
9 1e-5 Start Codon 9 1e-5 Stop Codon * P <2.2×10 [-16]<br>8 8<br>7 7 Intron<br>6 6 *<br>5 5 3’ UTR *<br>* *<br>4 4<br>5’ UTR *<br>3 3<br>*<br>2 2<br>CDS<br>1 1<br>0-100 -75 -50 -25 0 25 50 75 100 0-100 -75 -50 -25 0 25 50 75 100 0 0.0005 0.0010 0.0015 0.0020<br>Position Position Absolute contribution score<br>c d<br>Predicted Ribo-seq<br>5<br>0<br>Kozak positions tested for<br>Predicted sequence contribution score<br>25 in silico mutation effects<br>0<br>Predicted sequence contribution score (pooled) 0.3<br>10<br>0 0.2<br>chr11 75,401kb 75,402kb 75,403kb 75,404kb 75,405kb 75,406kb A<br>RPS3 0.1<br>5 5’ TOP sequence 0.0 CGATCGATGCACGATCGATCGATCGAT [C][G] TCGAT [C][G][A] T [C][G][A] TCGATCGATCGAT CGATCGAT CGATCGAT<br>0 -10 -9 -8 -7 -6 -5 -4 -3 -2 -1 1 2 3 4 5 6 7 8 910111213<br>-5 5’ 3’<br>Position relative to start codon<br>-14 -4 6 16 26 36 46 56<br>TSS Created with weblogo<br>RPS3<br>e f<br>Predicted mutation effect on translation Kozak disruption example<br>(Kozak  position -3 , A to others)<br>Reference allele (G)<br>0.02 P = 0.99 P < 2.0×10 [-16] P < 2.0×10 [-16] 0.5<br>0.01 0<br>Mutation effect (Ref:G - Alt:T)<br>0<br>0.00<br>-0.1<br>−0.01 44,004 kb 44,005 kb 44,006 kb 44,007 kb 44,008 kb 44,009 kb 44,010 kb<br>chr17<br>Control<br>−0.02<br>Kozak<br>NAGS<br>G-to-T mutation<br>A    G A    C A    T (Kozak disruption at -3)<br>Mutation type<br>g Predicted mutation effect on translation h Predicted mutation effect on translation i Luciferase validation j Luciferase validation<br>(Kozak  position -3 , C to others) (Kozak  position +4 , G to others) ( ZNF619 ) ( ATXN7L3B )<br>0.010 P = 2.4×10 [-5] P = 2.5×10 [-7] P = 0.16 0.02 P = 0.76 P < 2.0×10 [-16] P < 2.0×10 [-16] P = 3.3×10 [-9]<br>P = 4.2×10 [-5] P = 0.0051<br>0.01<br>0.005 0.2<br>20<br>0.00<br>0.000<br>−0.01<br>0.1<br>10<br>In silico<br>−0.005 prediction<br>−0.02 effect<br>+<br>Control Control -<br>Kozak Kozak<br>−0.010 −0.03 0.0 0<br>C    A C    G C    T G    A G    C G    T WT T    A WT A    C G    T<br>Mutation type Mutation type (Kozak -3) (Kozak -3) (Kozak +4)<br>(Binned) Region<br>Median Contribution Score<br>Bits<br>Predicted Ribo-seq<br>effect<br>Predicted<br>(translational initiation ramp)<br>Mutational effect on translation<br>(translational initiation ramp) (translational initiation ramp)<br>Mutational effect on translation Mutational effect on translation<br>Relative Luminescence (Firefly/Renilla) Relative Luminescence (Firefly/Renilla)<br>**----- End of picture text -----**<br>


bioRxiv preprint doi: https://doi.org/10.1101/2024.02.26.582217; this version posted March 1, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

## **Figure 3. Sequence contribution on translation prediction and** _**in silico**_ **mutagenesis effect estimation** 

- a) The overall sequence contribution score surrounding start codon (left) and stop codon (right) with all the genes aggregated. The strongest contributions are highlighted in yellow. 

- b) The absolute contribution scores of mRNA regions, including coding region, 5’ UTR, 3’ UTR, and intron. The boxplot is ordered by the median value. Pairwise p-values are calculated using Wilcoxon rank-sum test. 

- c) Example track showing the predicted Ribo-seq signal and the sequence contribution score along the _RPS3_ mRNA. The pooled sequence contribution score was calculated by aggregating the scores in bins of 128 bp. The contribution of the 5’ TOP sequence is zoomed in and visualized. 

- d) The Kozak consensus sequence. Positions -3 and +4, which are the two most important positions for strong translation initiation, are tested for _in silico_ mutagenesis effects. 

- e) The predicted effect on translation upon the _in silico_ mutagenesis from A to G (Kozak motif unaffected) and to C/T (Kozak motif disrupted) at Kozak position -3. P value was calculated using the Wilcoxon rank-sum test. 

- f) _NAGS_ gene as an example to show the _in silico_ mutagenesis effect on translation of the G-to-T mutation at position -3 of the Kozak sequence. 

- g) The predicted effect on translation upon the _in silico_ mutagenesis from C to A/G (gain of Kozak motif) and to T (Kozak motif unaffected) at Kozak position -3. P value was calculated using the Wilcoxon rank-sum test. 

- h) The predicted effect on translation upon the _in silico_ mutagenesis from G to A (Kozak motif unaffected) and to C/T (Kozak motif disrupted) at Kozak position +4. P value was calculated using the Wilcoxon rank-sum test. 

- i) Experimental verification of the mutagenesis effect based on the luciferase assay for the position -3 of Kozak sequence in _ZNF619_ gene. 

- j) Experimental verification of the mutagenesis effect based on the luciferase assay for the position -3 and +4 of Kozak sequence in _ATXN7L3B_ gene. The predicted positive and negative effects on translation are denoted in red and green, respectively. 

**==> picture [588 x 548] intentionally omitted <==**

**----- Start of picture text -----**<br>
Figure 4 bioRxiv preprint doi: https://doi.org/10.1101/2024.02.26.582217; this version posted March 1, 2024. The copyright holder for this preprint<br>(which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is<br>a made available under ab CC-BY-NC-ND 4.0 International licensec.<br>Evolutionary constraint across species Evolutionary constraint within human population Averaged translational effect size across all the<br>tested ClinVar disease variants<br>0.3 PhyloP 0.3 MAF Parkinson's Disease<br><0 P < 2e-16 <0.001 Neurodegeneration<br>0-5>5 P < 2e-16 0.001-0.05>0.05 P < 2e-16 P = 5.3e-14 Small vessel disease<br>Congenital heart disease<br>P < 2e-16 P < 2e-16 Neurodevelopmental disorder<br>0.2 0.2 P = 3.6e-13 P = 2.8e-4 Autism<br>Amyotrophic lateral sclerosis<br>Atrophy<br>Alzheimer Disease<br>Schizophrenia<br>0.1 0.1 Hypoplastic left heart syndrome<br>Cardiomyopathy<br>Cardiac arrhythmia<br>Conotruncal heart malformations<br>Heart failure<br>0.0 0.0 Progressive familial heart block<br>0 1.5<br>Variant type Variant type Scaled translation effect size<br>d Tissue-specific translation effect  g Number of genes harbouring translation i Translation-dependent ClinVar loci j eQTL p-value of the ClinVar variants<br>-dependent ClinVar variants are orthogonal to eQTL<br>Neurodevelopmental disorder Brain disorders Brain Heart<br>Signif. eQTL<br>brain Neurodevelopmentaldisorder 28 Brain N.S. Heart 2 40 40<br>30 40<br>neuron ALS 19 30 30<br>Parkinson's disease 13 30<br>macrophages 20<br>Neurode g eneration 9 20 20 20<br>heart<br>Autism 6 10 10 10<br>10<br>e 0.0 0.2 0.4 Alzheimer disease 3<br>Cardiomyopathy Small vessel disease 1 0 0 0 0<br>brain<br>Atrophy 1<br>neuron<br>Schizophrenia 1<br>macrophages 0 10 20<br>Number of genes<br>heart<br>h Heart disorders k Translation-dependent disease variants are mostly tissue-specific<br>f 0.0 0.2 0.4 Cardiomyopathy 46 Across 3,041 translation-dependent ClinVar variants<br>Amyotrophic lateral sclerosis Brain Is translation<br>brain Cardiac arrhythmia 5 Neuron -dependentYes<br>Congenital heart disease 3 Macrophage No<br>neuron Heart<br>macrophages Progressive familialheart syndromeHypoplastic left 3 NeuronBrain Predictedeffect<br>heart Conotruncal heartmalformationsheart block 11 MacrophageHeart 0.5≥1<br>0.0 0.2 0.4 0<br>0 10 20 30 40<br>Predicted translational effect  Number of genes Tissue-sharing loci (35%) Tissue-specific loci (65%)<br>3' UTR 5' UTR nonsynonymous synonymous 3' UTR 5' UTR nonsynonymoussynonymous brainneuronmacrophageheart<br>CerebellumFrontal Cortex BA9CortexHippocampusHypothalamusAtrial AppendageLeft Ventricle CerebellumFrontal Cortex BA9CortexHippocampusHypothalamusAtrial AppendageLeft Ventricle<br>Effect size of gnomAD variants Effect size of gnomAD variants<br>0.85<br>7.5e-10<br>1.2e-9 1.5e-6<br>2.9e-6<br>Number of variants<br>Log10(P-value) of eQTL<br><2.22e-16<br><2.22e-16<br><2.22e-16<br>0.083<br>8.9e-7<br>2e-5<br>**----- End of picture text -----**<br>


**==> picture [566 x 255] intentionally omitted <==**

**----- Start of picture text -----**<br>
l ALS-related variant: predicted mutation effect on translation of  SQSTM1 m AD-related variant: predicted mutation effect on translation of  PSEN1 Luciferase validation( PSEN1 )<br>Macrophage, predicted mutation effect score =  -1.04 P = 3.3x10 [-9]<br>2.5 Macrophage, predicted mutation effect score =  -0.32<br>Prediction<br>0 2.5 0.75<br>Prediction<br>0 Mutation 0<br>-0.25 effect 0 Mutation 0.50<br>Brain, predicted mutation effect score =  -0.98 -0.02 effect<br>2.5 chr14 73,150 kb 73,170 kb 73,190 kb 73,210 kb 0.25<br>0 Prediction<br>0 Mutation 0.00<br>-0.25 effect PSEN1 chr14:73,206,426:G>A WT G   A<br>(synonymous mutation) (chr14:73,206,426)<br>Neuron, predicted mutation effect score =  -0.47<br>2.5 n<br>0 Prediction Luciferase validation<br>0 Mutation AD-related variant: predicted mutation effect on translation of  PSEN2 ( PSEN2 )<br>-0.25 effect Macrophage, predicted mutation effect score =  -0.43 P = 0.2<br>Heart, predicted mutation effect score =  -0.33 2 3<br>Prediction<br>2.5 0<br>Prediction<br>00 Mutation -0.0250 Mutationeffect 2<br>effect<br>-0.25 179,810 kb 179,820 kb 179,830 kb chr1 226,875 kb 226,885 kb 226,895 kb 1<br>SQSTM1 PSEN2 0<br>chr5:179,824,018:C>T chr1:226,895,501:G>T WT G   T<br>(synonymous mutation) (synonymous mutation) (chr1:226,895,501)<br>Relative Luminescence<br>Relative Luminescence<br>**----- End of picture text -----**<br>


bioRxiv preprint doi: https://doi.org/10.1101/2024.02.26.582217; this version posted March 1, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

## **- Figure 4. Translatomer reveals translation dependent evolutionary constraints and interprets - underpinnings of genetic diseases in a context dependent manner** 

- a) Effect size of _in silico_ mutagenesis on translation across different ranges of phyloP score, which represents evolutionary constraint across species. The comparison is partitioned by the types of variants. P value was calculated using the Wilcoxon rank-sum test. 

- b) Effect size of _in silico_ mutagenesis on translation across different ranges of minor allele frequency, which represents evolutionary constraint within human population. The comparison is partitioned by the types of variants. P value was calculated using the Wilcoxon rank-sum test. 

- c) The mean effect size of _in silico_ mutagenesis on translation of the ClinVar variants tested for each disease in brain, neuron, macrophage and heart. 

- d) Violin plot showing the translational effect size of the ClinVar variants associated with neurodevelopmental disorder in the four contexts. P value was calculated using the Wilcoxon ranksum test. 

- e) Violin plot showing the translational effect size of the cardiomyopathy-associated ClinVar variants in the four contexts. P value was calculated using the Wilcoxon rank-sum test. 

- f) Violin plot showing the translational effect size of the ALS-associated ClinVar variants in the four contexts. P value was calculated using the Wilcoxon rank-sum test. 

- g) Number of genes harbouring translation-dependent ClinVar variants predicted by Translatomer in brain-related disorders. 

- h) Number of genes harbouring translation-dependent ClinVar variants predicted by Translatomer in heart-related disorders. 

- i) Number of significant (red) and non-significant (grey) GTEx eQTLs for the variants overlapped with the identified translation-dependent ClinVar variants in brain (left) and heart (right) tissues. 

- j) P-value of GTEx eQTLs for the variants overlapped with the identified translation-dependent ClinVar variants in brain (left) and heart (right) tissues. 

- k) ClinVar variants dependent on tissue-sharing and tissue-specific effects on translation regulation. The upper panel shows the translation-dependent disease loci defined by Translatomer, and the bottom panel shows the translational effect predicted by the _in silico_ mutagenesis. 

- l) Example tracks of the predicted effect of an ALS-related variant, chr5:179,824,018:C>T, on the translation of _SQSTM1_ gene in the contexts of macrophage, brain, neuron and heart. 

- m) Example tracks of the predicted effect of an AD-related variant, chr14:73,206,426:G>A, on the translation of _PSEN1_ gene in the contexts of macrophage (left), and the corresponding validation based on luciferase experiments (right). 

- n) Example tracks of the predicted effect of an AD-related variant, chr1:226,895,501:G>T, on the translation of _PSEN2_ gene in the contexts of macrophage (left), and the corresponding validation based on luciferase experiments (right). 

Figure S1 bioRxiv preprint doi: https://doi.org/10.1101/2024.02.26.582217; this version posted March 1, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. a c 

a **TransformerEncoderLayer** 

## **Hyper-parameter tuning for the full Translatomer model** 

|**TransformerEncoderLayer**<br>c<br>made<br>|**Hyper-parameter tuning for the full Translatomer model**<br>.<br>CC-BY-NC-ND 4.0 International license<br>available under a<br>|
|---|---|
|Multi-Head<br>Attention<br>Add & LayerNorm<br>FeedForward<br>Add & LayerNorm|**Batch size**<br>**PCC**<br>**Loss**<br>**Layers**<br>**Weight decay**<br>**Warmup steps**<br>**Learning rate**|
||1.00E-05<br>2000<br>0.05<br>4<br>32<br>0.763<br>0.052<br>1.50E-05<br>2000<br>0.05<br>8<br>32<br>0.755<br>0.054<br>1.00E-04<br>20000<br>0.05<br>8<br>32<br>0.782<br>0.049|
||1.50E-04<br>20000<br>0.05<br>8<br>32<br>0.778<br>0.053|
||2.00E-05<br>5000<br>0.05<br>8<br>32<br>0.780<br>0.049|
||2.00E-05<br>2000<br>0.05<br>8<br>32<br>0.784<br>0.048|
||1.00E-05<br>2000<br>0.05<br>8<br>32<br>0.780<br>0.049|
||1.00E-05<br>2000<br>0.05<br>12<br>32<br>0.784<br>0.048|
|||
|||



b 

Comparison of the key features between ribosome profiling prediction models 

|**Method**|**CDS sequence**|**UTR sequence**|**RNA-seq context**|**Prior knowledge**<br>**on codon**|**Contribution**<br>**scoring**|**Contribution**<br>**scoring**<br>**resolution**|
|---|---|---|---|---|---|---|
|iXnos|Included|Not included|Not used|Needed|Enabled|3 bp|
|RiboMIMO|Included|Not included|Not used|Needed|Enabled|3 bp|
|Translatomer|Included|Included|Used|No need|Enabled|Singlebase<br>-|



## d 

Model performance monitored by Pearson correlation coefficient 

**==> picture [280 x 182] intentionally omitted <==**

**----- Start of picture text -----**<br>
Gap filled by<br>0.8 sequence<br>information<br>(5.3%)<br>0.7<br>0.6<br>0.5<br>Training (RNA-seq + Gene sequence)<br>0.4 Validation (RNA-seq + Gene sequence)<br>Training (RNA-seq only)<br>Validation (RNA-seq only)<br>0.3<br>Chosen model:<br>Epoch = 38<br>0.2<br>0 10 20 30 40<br>Number of epochs<br>Pearson correlation coefficient<br>**----- End of picture text -----**<br>


## e 

Model performance monitored by mean-squared error loss 

**==> picture [237 x 182] intentionally omitted <==**

**----- Start of picture text -----**<br>
0.18<br>0.16 Training (RNA-seq + Gene sequence)<br>Validation (RNA-seq + Gene sequence)<br>0.14 Training (RNA-seq only)<br>Validation (RNA-seq only)<br>0.12<br>0.10<br>0.08<br>0.06<br>0.04<br>0 10 20 30 40<br>Number of epochs<br>MSE loss<br>**----- End of picture text -----**<br>


bioRxiv preprint doi: https://doi.org/10.1101/2024.02.26.582217; this version posted March 1, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

## **Extended Data Figure legends** 

## **Extended Data Figure 1. Features and performance of Translatomer model** 

- a) Sketch plot showing the architecture of the transformer layer used in this study. The full Translatomer model is shown in Figure 1a. 

- b) Comparison of the key features between Translatomer and other ribosome profiling prediction models. 

- c) Table showing the performance of different hyper-parameters tested during model construction using the datasets from 33 tissues and cell lines. 

- d) Pearson correlation coefficient (PCC) increases and converges as the number of training epoch increases. Multi-input and single-input models are in blue and red, respectively. Training accuracy is represented by a dotted line and validation accuracy is represented by a solid line. The accuracy difference between multi-input and single-input models is calculated based on the validation accuracy. 

- e) Mean-squared error loss decreases and converges upon the increase of training epochs. 

Figure S2 bioRxiv preprint doi: https://doi.org/10.1101/2024.02.26.582217; this version posted March 1, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is a made available under aPrediction for house-keeping gene (CC-BY-NC-ND 4.0 International license _ACTB_ in epithelial). 

a 

b 

**==> picture [440 x 589] intentionally omitted <==**

**----- Start of picture text -----**<br>
Observed ribosome profiling in epithelial<br>10<br>0<br>Predicted ribosome profiling in epithelial PCC = 0.91<br>10<br>0<br>Predicted ribosome profiling in hTERT-RPE1 (an epithelial cell-line) PCC = 0.89<br>10<br>0<br>Non-epithelial tissue/cell<br>Predicted ribosome profiling in prostate PCC = 0.90<br>10<br>0<br>Predicted ribosome profiling in rhabdomyosarcoma PCC = 0.88<br>10<br>0<br>chr7 5,527 kb 5,528 kb 5,529 kb 5,530 kb 5,531 kb<br>ACTB<br>epithelial tissue/cell<br>Observed RNA-seq in epithelial<br>10<br>0<br>Observed RNA-seq in hTERT-RPE1 PCC = 0.98<br>10<br>0<br>Non-epithelial tissue/cell<br>Observed RNA-seq in prostate PCC = 0.96<br>10<br>0<br>Observed RNA-seq in rhabdomyosarcoma PCC = 0.97<br>10<br>0<br>chr7 5,527 kb 5,528 kb 5,529 kb 5,530 kb 5,531 kb<br>ACTB<br>signal<br>Observed<br>signal<br>Predicted<br>signal<br>Predicted<br>signal<br>Predicted<br>signal<br>Predicted<br>signal<br>Observed<br>signal<br>Observed<br>signal<br>Observed<br>signal<br>Observed<br>**----- End of picture text -----**<br>


bioRxiv preprint doi: https://doi.org/10.1101/2024.02.26.582217; this version posted March 1, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

## **Extended Data Figure 2. Translatomer accurately predicts ribosome profiling signal for new data** 

- a) Observed and predicted ribosome profiling tracks in epithelial cells and non-epithelial cells for the _ACTB_ gene. The Pearson correlation coefficient against the observed ribosome profiling in epithelial is labeled at the top right. 

- b) Observed RNA-seq tracks of _ACTB_ in epithelial and non-epithelial cells. The Pearson correlation coefficient is calculated against the RNA-seq signal in epithelial and is labeled at the top right. 

Figure S3 bioRxiv preprint doi: https://doi.org/10.1101/2024.02.26.582217; this version posted March 1, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

## a 

**==> picture [557 x 677] intentionally omitted <==**

**----- Start of picture text -----**<br>
Predicted Ribo-seq<br>5<br>0<br>Sequence contribution score<br>0.001<br>0<br>-0.001<br>1e-4 Pooled sequence contribution score<br>2.5<br>0<br>chr3 39,407kb 39,408kb 39,409kb 39,410kb 39,411kb 39,412kb<br>RPSA<br>5’ TOP sequence<br>0.0002<br>0<br>-0.0002<br>-12 -2 8 18 28 38 48 58 68 78 88<br>TSS<br>RPSA<br>b c d<br>Predicted mutation effect on translation Predicted mutation effect on translation In silico mutation effect on:<br>(Kozak position -3, G to others) (Kozak position -3, T to others) translational initiation ramp vs coding region<br>0.02 P = 0.83 P < 2.0×10 [-16] P = 3.7×10 [-13] 0.010 P = 1.1×10 [-5] P = 4.6×10 [-5] P = 0.66 R = 0.55, P < 2.2×10 [-16]<br>2<br>0.01<br>0.005<br>1<br>0.00<br>0.000<br>0<br>−0.01<br>−0.005<br>-1<br>−0.02 Control Control<br>Kozak Kozak<br>−0.010<br>G    A G    C G    T T    A T    G T    C -0.2 0 0.2<br>Predicted mutational effect on translation<br>Mutation type Mutation type<br>(translational initiation ramp)<br>e f<br>Predicted mutation effect on translation Predicted mutation effect on translation Predicted mutation effect on translation<br>(Kozak position -3, G to others) (Kozak position -3, T to others) (Kozak position +4, G to others)<br>P = 0.52 P < 2.0×10 [-16] P = 2.7×10 [-11] P = 2.1×10 [-9] P = 1.4×10 [-8] P = 0.28 P = 0.19 P < 2.0×10 [-16] P < 2.0×10 [-16]<br>0.1 0.1 0.1<br>0.0 0.0 0.0<br>−0.1 −0.1 −0.1<br>Control Control Control<br>Kozak Kozak Kozak<br>G    A G    C G    T T    A T    G T    C G    A G    C G    T<br>Mutation type Mutation type Mutation type<br>Predicted<br>contribution score<br>(based on the whole CDS)<br>Mutational effect on translation (by translational initiation ramp) Mutational effect on translation (by translational initiation ramp)<br>Predicted mutational effect on translation<br>(by coding-region) (by coding-region) (by coding-region)<br>Mutational effect on translation Mutational effect on translation Mutational effect on translation<br>**----- End of picture text -----**<br>


bioRxiv preprint doi: https://doi.org/10.1101/2024.02.26.582217; this version posted March 1, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

## **Extended Data Figure 3. Validation of Translatomer based on** _**in silico**_ **mutagenesis of Kozak sequence** 

- a) Example track showing the predicted Ribo-seq signal and the sequence contribution score along the _RPSA_ mRNA. The pooled sequence contribution score was calculated by aggregating the scores in bins of 128 bp. The contribution of the 5’ TOP sequence is zoomed in and visualized. 

- b) The predicted effect on translation upon the _in silico_ mutagenesis from G to other nucleotides at position -3. P value is calculated using Wilcoxon rank-sum test. 

- c) The predicted effect on translation upon the _in silico_ mutagenesis from T to other nucleotides at position -3. 

- d) Scatter plot showing the correlation between the _in silico_ mutagenesis effects based on the translation initiation ramp (x-axis) versus the whole coding region (y-axis). The R and p-value of the correlation analysis were shown. 

- e) The predicted effect on translation upon the _in silico_ mutagenesis from G (left) and T (right) to other nucleotides at position -3. The effect was estimated based on the whole coding region. 

- f) The predicted effect on translation upon the _in silico_ mutagenesis from G to other nucleotides at position +4. The effect was estimated based on the whole coding region. 

**==> picture [580 x 810] intentionally omitted <==**

**----- Start of picture text -----**<br>
Figure S4 bioRxiv preprint doi: https://doi.org/10.1101/2024.02.26.582217; this version posted March 1, 2024. The copyright holder for this preprint<br>(which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is<br>made available under aCC-BY-NC-ND 4.0 International license.<br>a Evolutionary constraints across species b Evolutionary constraints within human population c Procedure for translation-dependent<br>disease variants identification<br>0.3 P < 2.2e−16 P < 2.2e−16<br>P < 2.2e−16 P < 2.2e−16 ClinVar variants: 9 brain-related<br>0.20 & 7 heart-related diseases<br>P < 2.2e−16 P < 2.2e−16<br>Remove nonsynonymous SNPs<br>0.2 0.15 NSNP = 8,885<br>N5’ UTR = 275 NCDS = 7,932 N3’ UTR = 678<br>0.10<br>0.1 In silico mutatagenesis in brain,<br>neuron, macrophage and heart<br>0.05<br>|Predicted effect|>0.24<br>0.0 0.00 N5’ UTR = 57 NCDS = 2,899 N3’ UTR = 85<br><0 0-5 >5 <0.001 0.001-0.05 >0.05<br>PhyloP Minor allele frequency Ncandidate = 3,041<br>d Translation-dependent ClinVar disease variants f Distribution of predicted mutation effect across gnomAD SNPs<br>(as background to define significant ClinVar variants)<br>Brain disorders 300K<br>Amyotrophic lateral sclerosis 341<br>Parkinson's Disease 113<br>200K<br>Neurodevelopmental disorder 52<br>Autism 40<br>100K<br>Alzheimer Disease 27 Threshold = 0.24<br>(>95%)<br>Neurodegeneration 22<br>Small vessel disease 2 0<br>0 0.25 0.50 0.75 1.00<br>Atrophy 1<br>Abs(mutation effect on translation)<br>Schizophrenia 1<br>0 50 100 150 350 g Proportion of translation-dependent variants<br>Number of disease variants<br>Atrophy 33.33% Translation-dependent<br>e Schizophrenia 7.14% Not significant<br>Heart disorders Small vessel disease 13.33%<br>Conotruncal heart malformations 5.56%<br>Cardiomyopathy 2236 Hypoplastic left heart syndrome 42.86%<br>Autism 34.78%<br>Cardiac arrhythmia 95 Alzheimer Disease 21.60%<br>Congenital heart disease 44.62%<br>Congenital heart disease 58 Progressive familial heart block 12.84%<br>Neurodevelopmental disorder 25.24%<br>Hypoplastic left heart syndrome 33 Neurodegeneration 9.65%<br>Cardiac arrhythmia 29.78%<br>Progressive familial heart block 19 Parkinson's Disease 18.62%<br>Conotruncal heart malformations 1 Amyotrophic lateral sclerosisCardiomyopathy 36.71% 37.58%<br>0 50 100 150 2210 2250 0 250 500 750 3700 3900 5750 5900<br>Number of disease variants Number of ClinVar variants tested<br>h ClinVar-overlapped eQTLs are i Number of translation-dependent  j Cardiomyopathy-related variant: mutation effect on translation of  LMNA<br>not the lead eQTLs ClinVar variants by tissue Heart, mutation effect score =  0.98<br>Prediction 2.5<br>Lead eQTL 1200 0<br>ClinVar-overlapped eQTL 1133<br>Mutation 0.05<br>60 INTS1 effect 0<br>Brain, mutation effect score =  0.42<br>Prediction 2.5<br>INTS1 800 0<br>40 Mutation 0.05<br>effect 0<br>418 Neuron, mutation effect score =  0.24<br>400 Prediction 2.5<br>20 0<br>PARK7 PARK7 235197 270 Mutation 0.05<br>150 97 76 59 153 63 111 effect 0<br>0 0 23 32 24 Macrophage, mutation effect score =  0.25<br>Prediction 2.5<br>macrophage 0<br>brain Mutation 0.05<br>effect 0<br>neuronheart chr1 156,090 kb 156,110 kb 156,130 kb<br>1500 750 0<br>Set Size LMNA<br>chr1:156,134,495:G>T<br>(synonymous mutation)<br>Atrial AppendageAtrial AppendageLeft VentricleLeft Ventricle<br>Effect size of gnomAD variants<br>Effect size of gnomAD variants<br>Frequency<br>(pvalue) of eQTL10 Intersection Size<br>-log<br>**----- End of picture text -----**<br>


bioRxiv preprint doi: https://doi.org/10.1101/2024.02.26.582217; this version posted March 1, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

## **Extended Data Figure 4. Evolutionary constraints interrogation and disease variants interpretation by Translatomer** 

- a) Effect size of _in silico_ mutagenesis on translation across different ranges of PhyloP score, which represents evolutionary constraint across species. P value was calculated using the Wilcoxon ranksum test. 

- b) Effect size of _in silico_ mutagenesis on translation across different ranges of minor allele frequency, which represents evolutionary constraint within human population. P value was calculated using the Wilcoxon rank-sum test. 

- c) Procedure for the identification of translation-dependent ClinVar variants based on _in silico_ mutagenesis. 

- d) Number of translation-dependent ClinVar variants identified by Translatomer in brain-related disorders. 

- e) Number of translation-dependent ClinVar variants identified by Translatomer in heart-related disorders. 

- f) Distribution of the absolute _in silico_ mutagenesis effect on translation across the gnomAD variants. A threshold of 0.24, which corresponds to the effect ranking at the top 5%, is selected to define the candidate variants that influence translation efficiency. 

- g) Number of ClinVar variants that are dependent (red) and independent (blue) of their impacts on translation. The percentage of the translation-dependent variants for each disease is labeled. 

- h) The translation-dependent ClinVar variants showing eQTL significance are not lead eQTL SNPs in the corresponding loci. 

- i) The number of translation-mediated variants identified for each disease curated by the ClinVar database. The sharing of the cell type/tissue contexts is shown at the bottom. 

- j) The example tracks of the chr1:156,134,495:G>T effects on the translation of _LMNA_ gene in the contexts of heart, brain, neuron and macrophage. 

