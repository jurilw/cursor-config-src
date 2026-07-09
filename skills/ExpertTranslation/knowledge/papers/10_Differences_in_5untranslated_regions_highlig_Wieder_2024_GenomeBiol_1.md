Wieder _et al. Genome Biology          (2024) 25:111_ https://doi.org/10.1186/s13059-024-03248-0 

Genome Biology 

## **Open Access** 

## **RESEARCH** 

**==> picture [29 x 29] intentionally omitted <==**

## Differences in 5’untranslated regions highlight the importance of translational regulation of dosage sensitive genes 

Nechama Wieder[1,2] , Elston N. D’Souza[1,2] , Alexandra C. Martin‑Geary[1,2] , Frederik H. Lassen[1,2] , Jonathan Talbot‑Martin[3] , Maria Fernandes[1,2] , Sonia P. Chothani[4] , Owen J. L. Rackham[4,5] , Sebastian Schafer[4] , Julie L. Aspden[6,7,8] , Daniel G. MacArthur[10,11,9] , Robert W. Davies[12,2] and Nicola Whiffin[1,2,9*] 

*Correspondence: nwhiffin@well.ox.ac.uk 

1 Big Data Institute, University of Oxford, Oxford, UK Full list of author information is available at the end of the article 

## **Abstract** 

**Background:** Untranslated regions (UTRs) are important mediators of post‑tran‑ scriptional regulation. The length of UTRs and the composition of regulatory ele‑ ments within them are known to vary substantially across genes, but little is known about the reasons for this variation in humans. Here, we set out to determine whether this variation, specifically in 5’UTRs, correlates with gene dosage sensitivity. 

**Results:** We investigate 5’UTR length, the number of alternative transcription start sites, the potential for alternative splicing, the number and type of upstream open reading frames (uORFs) and the propensity of 5’UTRs to form secondary structures. We explore how these elements vary by gene tolerance to loss‑of‑function (LoF; using the LOEUF metric), and in genes where changes in dosage are known to cause disease. We show that LOEUF correlates with 5’UTR length and complexity. Genes that are most intolerant to LoF have longer 5’UTRs, greater TSS diversity, and more upstream regula‑ tory elements than their LoF tolerant counterparts. We show that these differences are evident in disease gene‑sets, but not in recessive developmental disorder genes where LoF of a single allele is tolerated. 

**Conclusions:** Our results confirm the importance of post‑transcriptional regulation through 5’UTRs in tight regulation of mRNA and protein levels, particularly for genes where changes in dosage are deleterious and lead to disease. Finally, to support gene‑based investigation we release a web‑based browser tool, VuTR, that supports exploration of the composition of individual 5’UTRs and the impact of genetic variation within them. 

**Keywords:** 5’ untranslated regions, 5’UTR , Translational regulation, Upstream open reading frame, uORF, Dosage sensitivity, Loss‑of‑function 

**==> picture [28 x 28] intentionally omitted <==**

© The Author(s) 2024. **Open Access** This article is licensed under a Creative Commons Attribution 4.0 International License, which permits use, sharing, adaptation, distribution and reproduction in any medium or format, as long as you give appropriate credit to the original author(s) and the source, provide a link to the Creative Commons licence, and indicate if changes were made. The images or other third party material in this article are included in the article’s Creative Commons licence, unless indicated otherwise in a credit line to the mate‑ rial. If material is not included in the article’s Creative Commons licence and your intended use is not permitted by statutory regulation or exceeds the permitted use, you will need to obtain permission directly from the copyright holder. To view a copy of this licence, visit http:// creativecommons.org/licenses/by/4.0/. The Creative Commons Public Domain Dedication waiver (http://creativecommons.org/publicdo‑ main/zero/1.0/) applies to the data made available in this article, unless otherwise stated in a credit line to the data. 

Wieder _et al. Genome Biology          (2024) 25:111_ 

Page 2 of 16 

## **Background** 

Untranslated regions (UTRs) are the regions flanking the protein-coding sequence of genes that form part of the mRNA, but are not translated into protein. UTRs are important mediators of post-transcriptional regulation, controlling mRNA stability, cellular localisation and the rate of protein synthesis [1]. UTRs are known to vary substantially across genes, both in size, and in the composition of regulatory elements within them. These elements can be linear or structural and often mediate their effects through binding to various proteins and non-coding RNAs [2]. 

The length of 5’UTRs varies between genes and they can be over 2000 base pairs (bp) long [1]. 5’UTRs of genes where heterozygous loss-of-function (LoF) variants cause developmental disorders (DD) are longer and have more introns than all genes [3]. Alternative splicing within the UTRs occurs in transcripts of at least 13% of mammalian genes [4, 5], which may exert another level of post-transcriptional control. 

Upstream AUG (uAUG) codons are commonly observed within 5’UTRs [1]. uAUGs can be recognised by the scanning 43S ribosomal subunit and its associated initiation factors leading to the initiation of translation. The prospect of a uAUG initiating translation is dependent on several features such as local sequence context (with a stronger match to the Kozak consensus associated with higher levels of translation [6, 7]), position of uAUG within the 5’UTR, the existence of additional start codons further upstream [8], and presence of nearby secondary structures in the mRNA [9]. These features influence whether the 43S scans past a uAUG or initiates translation from it. uAUGs are conserved to a significantly greater degree than any other triplet in 5’UTRs [10] and there are fewer uAUGs present in the human genome than would be expected by chance [11]. 

Translation from a uAUG may have one of multiple effects (Fig. 1A). Upstream open reading frames (uORFs) are encoded when an uAUG has an in-frame stop codon within the 5’UTR. If there is no in-frame stop codon, an oORF (overlapping ORF) is formed, whose corresponding stop codon extends beyond the coding sequence (CDS) start. oORFs can either be in-frame with the CDS, resulting in an elongated transcript (N-terminal extension, NTE), or out-of-frame, terminating within the CDS [11–13]. Start-stops are uAUGs that are immediately followed by a stop codon, with no codons in between. Start-stops are thought to cause ribosome pausing without the energy-expensive peptide production of uORFs [14–16]. It is estimated that half of all protein-coding genes contain at least one uORF [13], and that they generally result in a decrease in translation of the downstream protein. Indeed, active uORF translation has been observed to reduce downstream translation by up to 80% [13]. Genes with uORFs have been demonstrated to have lower protein expression levels than genes without uORFs in multiple human tissues [17]. 

Ribosome profiling (Ribo-seq) is an experimental method for determining actively translated regions of the transcriptome, including uORFs [18, 19]. Ribo-seq has shown that near-cognate codons (i.e those that differ from AUG by only a single base, such as CUG and GUG) can also act as functional uORF initiation sites [18]. Considering these non-AUG start codons dramatically increases the number of potentially translated upstream start codons [20]. After translating a uORF, the ribosome may reassemble and translate the CDS. The efficiency of this ribosome reinitiation 

Wieder _et al. Genome Biology          (2024) 25:111_ 

Page 3 of 16 

**==> picture [361 x 240] intentionally omitted <==**

**Fig. 1** An overview of 5’UTR structure and features. **A** Illustration of the different types of uAUGs. **B** Descriptive statistics of annotated 5’UTRs across 18,764 MANE Select transcripts. The length, number of introns, and number and types of uAUGs range widely across genes. uORFs: upstream open reading frame; oORF: overlapping open reading frame; uAUG: upstream AUG (start codon) 

has been observed to be dependent on the length of the uORF, its sequence, and the distance between the end of a uORF and start of the CDS [10, 21]. uORFs have been found to be depleted in the 100 bp region immediately upstream of the CDS, suggesting that uORFs close to the CDS are selected against as they are more repressive [22]. Recent Ribo-seq studies have suggested that uORF translation is generally positively regulated with translation of the CDS [18, 23, 24], however, this is at odds with uORFs that have been fully characterised [13, 17] and it is currently unclear if this reflects biology or is an artefact of Ribo-seq. 

Genes differ in their tolerance to increases and or decreases in expression levels, or dosage sensitivity. The Genome Aggregation Database (gnomAD) has classified proteincoding genes along a continuous spectrum that represents tolerance to inactivation, termed the “loss-of-function observed/expected upper bound fraction” (LOEUF) score [25]. Our previous work has shown that variants that create uAUGs or disrupt uORFs are under stronger negative selection in genes that are intolerant to loss-of-function [26]. Furthermore, these variants have been shown to cause haploinsufficient disease [3]. 

Whilst 5’UTRs are known to vary widely in length and composition between different genes, these differences have not been systematically assessed in genes with differing tolerance to changes in dosage. A better understanding of the make-up of 5’UTRs, and the genes for which translational regulation is most critical, is essential to interpreting the impact of genetic variation within these important regulatory elements. Here we systematically analyse 5’UTR regulatory features across and between deciles of LOEUF and in disease gene sets. Our results show that genes which are intolerant to LoF have more complex 5’UTRs that are enriched for cis-acting regulatory elements (including 

Wieder _et al. Genome Biology          (2024) 25:111_ 

Page 4 of 16 

uAUGs). This demonstrates the important role of 5’UTRs in tight regulation of protein levels, particularly for genes where changes in dosage are deleterious and lead to disease. 

## **Results** 

## **5’UTRs vary widely across human genes** 

We analysed 18,764 5’UTRs annotated by the MANE project (v1 MANE Select transcripts) [27]. Of note, 298 (1.6%) MANE Select transcripts do not have an annotated 5’UTR and were excluded. We calculated the overall length of each 5’UTR as well as the position of uAUGs, and introns. The length of 5’ UTRs varies widely between genes, ranging from 1-3,561bp. The number of uAUGs ranges from 0-64 per gene, with 42.5% of 5’UTRs having at least one uAUG (Fig. 1B). We further classified these uAUGs by effect, finding that 34.4%, 15.0%, and 5.0% of 5’UTRs contain at least one uORF, oORF, and start-stop element, respectively (Fig. 1B). 

In addition to annotating ‘predicted uORFs’ as all occurrences of canonical AUG triplets with an in-frame stop codon in each 5’UTR, we used a set of 5,052 functionally validated uORFs detected through ribosome profiling of six cell types and five tissues (‘Ribo-Seq uORFs’) [18]. 1,430 (28.3%) of the predicted uORFs are detected as translated in the Ribo-Seq uORFs dataset (Additional file 1: Fig. S1). In addition, the Ribo-Seq uORF set contains 2,288 additional uORFs that start at non-canonical (non-AUG) startcodons (45.3% of the Ribo-Seq uORFs). Overall, 20.9% of 5’UTRs contain one or more Ribo-Seq uORFs (range 1-11). 

## **Genes intolerant to loss of function have longer and more complex 5’UTRs** 

To investigate how 5’UTRs vary by gene sensitivity to decreases in dosage we used LOEUF scores to bin genes into deciles of intolerance to LoF. The lowest deciles represent the genes most intolerant to LoF and the higher deciles represent those most tolerant [25]. We assessed 5’UTR features across LOEUF deciles. For statistical tests, we compared the lowest and highest LOEUF quintiles. 

5’UTR length increases with decreased tolerance to LoF (Fig. 2A), with the 5’UTRs of genes in the lowest LOEUF quintile being significantly longer than those in the highest LOEUF quintile (mean length 269 bp vs 162 bp; Wilcoxon _P_ <1x10[-15] ). In other words, genes that are intolerant to LoF have significantly longer 5’UTRs. Given that LOEUF is correlated with CDS length, with shorter genes having less confident LOEUF estimates, we repeated this analysis after removing genes within the bottom 10% of CDS length. Our results remained significant (Additional file 1: Fig. S2A; Wilcoxon _P_ <1x10[-15] ). Further, we find that the proportion of the total mRNA that is annotated as 5’UTR is significantly greater for genes in the lowest LOEUF quintile compared to the highest quintile (Additional file 1: Fig. S2B; Wilcoxon Rank Sum, _P_ <1x10[-15] ) indicating that LoF intolerant genes have longer 5’UTRs even after accounting for the total length of the mRNA. 

Secondary structures within 5’UTRs are thought to cause inefficient ribosomal scanning [28]. The propensity of a sequence to form RNA secondary structures can be predicted from high GC content and low minimum free energy (MFE) of predicted secondary RNA structures [2, 29]. We used RNAfold [30] to compute the MFE prediction per 5’UTR. The most LoF intolerant genes had lower MFE (Fig. 2B: mean MFE=-115 vs -55, Wilcoxon _P_ <1x10[-15] ) and a higher GC content (Additional file 1: 

Wieder _et al. Genome Biology          (2024) 25:111_ 

Page 5 of 16 

**==> picture [341 x 324] intentionally omitted <==**

**Fig. 2** Genes intolerant to LoF have longer and more complex 5’UTRs. **A** 5’UTRs increase in length with decreasing tolerance to LoF (Wilcoxon _P_ <1x10[‑15] ). The average 5’UTR length across all genes (202 bp) is shown by a dotted line. The y‑axis was truncated at 1,500 bp (39 genes had 5’UTRs >1,500 bp). **B** The 5’UTRs of genes most intolerant to LoF have lower minimum free energy (MFE) scores, representing a higher propensity to fold and create structured mRNAs (Wilcoxon _P_ <1x10[‑15] ). The average MFE across all 5’UTRs is shown as a dotted line (‑78.8). The y‑axis was truncated at ‑1,000 (6 genes had MFE <‑1000). **C** The 5’UTRs of genes most intolerant to LoF are more conserved. Average PhyloP scores are plotted for 5’UTRs, uORF start codons, uORF stop codons and start‑stops. The dotted line denotes PhyloP=2. **D** Genes most intolerant to LoF are more likely to have uORFs (Chi‑square _P_ <1x10[‑15] ) and start‑stops (Chi‑square _P_ =8.5x10[‑05] ) than genes most tolerant to LoF. The average numbers of each uAUG type across all 5’UTRs are shown by dotted lines. uORF: upstream open reading frame; oORF; overlapping open reading frame. **E** Genes most intolerant to LoF were significantly more likely to have multiple associated CAGE peaks when compared to genes most tolerant to LoF (CAGE peak >1, 91.9% vs 72.4%, Chi‑square _P_ <1x10[‑15] ; CAGE peak ≥6, 44.6% vs 16.3%, Chi‑square _P_ <1x10[‑15] ). **F** Whilst Ribo‑seq uORFs in genes intolerant to LoF appear to more frequently have canonical start‑codons, this difference is not statistically significant (Chi‑square _P_ =0.18). All statistical tests compare the lowest and highest two LOEUF deciles 

Fig. S3A; mean=67.3% vs 59.9%; Wilcoxon _P_ <1x10[-15] ) than LoF tolerant genes, indicating a higher likelihood for these 5’UTRs to be structured. To demonstrate that this greater propensity to create secondary structures is over and above what would be expected given the increased length of LoF intolerant 5’UTRs (given that longer sequences have a greater propensity to create secondary structures), we repeated the analysis only on 5’UTRs between 100-300 bp in length. The results for both MFE and GC content remained significant (both Wilcoxon _P_ <1x10[-15] ). These results suggest that genes that are intolerant to LoF are more likely to have stable secondary structures within their 5’UTRs. 

Wieder _et al. Genome Biology          (2024) 25:111_ 

Page 6 of 16 

The 5’UTRs of LoF intolerant genes are more highly conserved than LoF tolerant genes, shown by significantly higher PhyloP scores [31] (Fig. 2C; T-test _P_ <1x10[-15] ). This is even more pronounced when looking specifically at start and stop codons of predicted uORFs and start-stop elements (Fig. 2C; T-test all _P_ <1x10[-15] ). We saw a similar pattern with Combined Annotation-Dependant Depletion (CADD) scores [32] of variant deleteriousness for all possible single nucleotide substitutions at each position, with CADD scores increasing with decreased LoF tolerance (Additional file 1: Fig. S3C). 

We next assessed the proportion of genes in each LOEUF decile with different categories of uAUGs. Genes most intolerant to LoF more frequently contain uORFs and start-stops than LoF tolerant genes (Fig. 2D; 46.2% vs 27.8%; _P_ <1x10[-15] , and 6.8% vs 4.5%; _P_ =8.5x10[-05] for uORFs and start-stops respectively). This is true both using predicted uORFs and the uORFs detected by Ribo-Seq (Additional file 1: Fig. S4A) and remains true when correcting for different gene expression levels which can impact detection of uORFs in Ribo-seq data (Additional file 1: Fig. S5). However, we would expect there to be more uAUGs in these genes as they have longer 5’UTRs. To account for this difference in 5’UTR length across deciles, we computed the number of uAUGs per base pair (bp). The 5’UTRs of the most LoF intolerant genes have significantly fewer uAUGs per bp compared to the most tolerant genes (Additional file 1: Fig. S3D; mean=0.009 uAUG per bp vs 0.013 uAUG per bp; Chi-square _P_ <1x10[-15] ), suggesting that uAUGs are selectively depleted from these genes. To ensure that an overall depletion of uAUGs across 5’UTRs is not confounded by sequence composition (i.e. differences in GC content) we shuffled all MANE 5’UTR sequences 1000 times while maintaining di-nucleotide composition. AUGs were significantly more depleted than would be expected by chance (Additional file 1: Fig. S6). Despite this overall depletion, 52.1% of LoF intolerant genes (bottom quintile of LOEUF) contain at least one uAUG, suggesting that they may play an important role in translational regulation of these genes. 

To determine whether the likelihood of uORF translation, and hence strength of repression of downstream CDS translation, differed between LOEUF deciles we compared the start contexts of predicted uORFs to a dataset of experimentally measured translational efficiencies (TE), quantified across a range of cell lines [6]. We saw no significant difference in TE of uAUGs across deciles (Additional file 1: Fig. S4B, Wilcoxon _P_ =0.6), nor a significant enrichment of canonical over non-canonical start site usage of the Ribo-Seq uORFs (Fig. 2F; Chi-square, _P_ =0.18). 

Whilst we have used the MANE Select transcript set to limit our above analysis to a single, representative transcript per gene, alternative transcription start site (TSS) usage is a major contributor to transcript isoform diversity and gene regulation [33]. Cap Analysis of Gene Expression (CAGE) tags the 5’ ends of mRNA transcripts, allowing us to analyse alternative TSS usage. To observe the diversity of 5’UTRs across the LOEUF spectrum, we used CAGE data from the FANTOM consortium [34]. Genes most intolerant to LoF were significantly more likely to have multiple associated CAGE peaks when compared to genes most tolerant to LoF (Fig. 2E; CAGE peak >1, 91.9% vs 72.4%, Chi-square _P_ <1x10[-15] ; CAGE peak ≥6, 44.6% vs 16.3%, Chi-square _P_ <1x10[-15] ). As this analysis may be confounded by gene expression levels, with more highly expressed genes having more associated CAGE peaks, we repeated this analysis splitting genes into four quartiles of mean expression across tissues in GTEx. The result remained significant in 

Wieder _et al. Genome Biology          (2024) 25:111_ 

Page 7 of 16 

all four quartiles (Additional file 1: Fig. S7; all Chi-square, _P_ <8x10[-11] ). Assessing alternative splicing possibilities, we found no significant difference in the proportion of genes that have 5’UTR introns across LEOUF deciles (Additional file 1: Fig. S3B, Chi-square _P_ =0.19). 

Finally, we hypothesised that the uORFs in LoF intolerant genes might be optimised to promote efficient uORF translation and re-initiation at the CDS start-codon. We assessed codon optimality (tAI scores) of the Ribo-Seq uORFs, but found no significant differences between deciles (Additional file 1: Fig. S8A; Wilcoxon _P_ =0.17). We observed a very small, but significant difference in average uORF length across deciles (means 52.5 bp vs 59.1 bp, Wilcoxon _P_ =4.9x10[-06] ), but only when considering the predicted uORF and not the Ribo-Seq set (Additional file 1: Fig. S8B, 8C; Wilcoxon _P_ =0.9). We also observed that the stop codons of the uORFs closest to the CDS start are significantly further upstream of the CDS start in more LoF intolerant genes (Additional file 1: Fig. S8D; means 99 bp vs 77 bp, Wilcoxon _P_ =1.3x10[-04] ). In other words, these genes have a greater potential re-initiation distance. 

## **Translational regulation through 5’UTRs is important for genes involved in disease** 

Given the increased complexity of 5’UTRs observed in LoF intolerant genes, we were interested to see whether these results were relevant to 5’UTRs of genes where disruption of tight regulatory control may lead to disease. We investigated 5’UTR features in genes within which predicted LoF variants have been reported to cause developmental disorders (DD) and cancer, as well as a wider set of dosage sensitive (DS) genes [35–37]. For DD genes, we compared dominant and recessive genes, given the former are more likely to be highly dosage sensitive. For cancer, we analysed tumour suppressor genes (TSGs) and oncogenes separately (Onc). Finally, for DS genes we compared haploinsufficient (HS) and triplosensitive (TS) genes. For all statistical tests we compared the disease gene group against all MANE Select 5’UTRs with that specific disease group removed. 

Whilst 5’UTRs average 202 bp in length, disease gene 5’UTRs are significantly longer (Fig. 3A; DD dominant: 369 bp, Wilcoxon _P_ <1x10[-15] ; Onc: 260 bp, Wilcoxon _P_ =1.5x10[-05] ; TSG: 254 bp, Wilcoxon _P_ =2.9x10[-04] ; HS: 279 bp, Wilcoxon _P_ <1x10[-15] ; TS: 253 bp, Wilcoxon _P_ <1x10[-15] ). A significantly higher number of disease gene 5’UTRs contain uORFs than the average of 34.4% across all genes (Fig. 3C; DD dominant: 57.9%, Chi-square _P_ <1x10[-15] ; TSG=49.4%, Chi-square _P_ =6.5x10[-05] ; HS=45.7%, Chi-square _P_ <1x10[-15] ; TS=40.7%, Chi-square _P_ =1.4x10[-07] ), although the difference is not-significant for the oncogene gene set (43.1%, Chi-square _P_ =0.07). Start-stop elements are only significantly enriched in HS genes (7.1% vs 5.0%; Chi-square _P_ =3.1x10[-08] ), however, given the small number of genes that contain start-stops, we are likely underpowered to detect a significant enrichment in our smaller gene sets. 

Disease gene 5’UTRs are also significantly more conserved when compared to all genes (Fig. 3B; DD dominant: T-test _P_ <1x10[-15] ; Onc: T-test _P_ =9x10[-06] ; TSG: T-test _P_ =4.3x10[-08] ; HS: T-test _P_ <1x10[-15] ; TS: T-test _P_ <1x10[-15] ). We did not observe a significant difference in the number of 5’UTR introns between disease gene sets and all genes (Additional file 1: Fig. S9; DD dominant: Chi-square _P_ =0.07; Onc: Chi-square _P_ =0.09, TSG: Chi-square _P_ =0.15; HS: Chi-square _P_ =0.18; TS Chi-square _P_ =0.39). 

Wieder _et al. Genome Biology          (2024) 25:111_ 

Page 8 of 16 

**==> picture [341 x 121] intentionally omitted <==**

**Fig. 3** Comparison of 5’UTRs across disease genes sets. **A** The 5’UTRs of disease genes are significantly longer (Wilcoxon: DD dominant: _P_ <1x10[‑15] ; Onc: _P_ =1.5x10[‑05] ; TSG: _P_ =2.9x10[‑04] ; HS: _P_ <1x10[‑15] ; TS: _P_ <1x10[‑15] ) with the exception of DD recessive genes which are significantly shorter (Wilcoxon _P_ =2.7x10[‑08] ), when compared to the average across all genes. The median 5’UTR length for all genes (136 bp) is shown by the dotted black line. The x‑axis was truncated at 2,000 bp (22 genes had 5’UTRs >2,000 bp). **B** Disease gene 5’UTRs are significantly more conserved (T‑test: DD dominant: _P_ <1x10[‑15] ; Onc: _P_ =9x10[‑06] ; TSG: _P_ =4.3x10[‑08] ; HS: _P_ <1x10[‑15] ; TS: _P_ <1x10[‑15] ) except DD recessive genes which are significantly less conserved (T‑test: _P_ =4.9x10[‑08] ), compared to all genes. The dotted black line is the median PhyloP score for all genes (0.28). **C** Disease genes significantly more often contain uORFs (Chi‑square: DD dominant: 57.9%, _P_ <1x10[‑15] ; TSG=49.4%, _P_ =6.5x10[‑05] ; HS=45.7%, _P_ <1x10[‑15] ; TS=40.7%, _P_ =1.4x10[‑07] ), when compared to all 5’UTRs. Start‑stops are only significantly enriched in HS genes ( _P_ =3.1x10[‑08] ). The dotted lines mark the percentage of all genes with each uAUG type 

We observed a marked distinction between DD dominant and recessive gene 5’UTRs. When compared to the average across all genes, the 5’UTRs of DD recessive genes were significantly shorter (Fig. 3A; mean=169 bp, Wilcoxon _P_ =2.7x10[-08] ), have significantly fewer 5’UTR introns (Additional file 1: Fig. S9; Chi-square _P_ =4.7x10[-06] ), are significantly less conserved (Fig. 3B; PhyloP, T-test _P_ =4.9x10[-08] ), and also have fewer uORFs and start-stops (Fig. 3C; Chi-square _P_ =2.7x10[-06] (uORFs); Chi-square _P_ =1.3x10[-04] (startstops)). The lower complexity of the 5’UTRs of this recessive gene set likely reflects their insensitivity to changes in dosage. The observation that these 5’UTRs are significantly different to the all gene average likely reflects the fact that the all gene set contains many genes that are sensitive to dosage changes. To account for this, we tested DD recessive genes against genes in the middle two LEOUF deciles; we see no significant difference in 5’UTR length (mean 169 vs 177 bp, Wilcoxon _P_ =0.04), the number of uORFs (Chisquare _P_ =0.66), or mean PhyloP scores (T-test _P_ =0.1). We do still observe significantly fewer introns in DD recessive genes (Chi-square _P_ =8.2x10[-05] ). 

## **Visualising 5’UTRs with VuTR** 

Here, we have presented an overview of 5’UTRs across different gene sets, however, there is still considerable variability within each set. To support investigation of individual gene 5’UTRs, their regulatory features, and genetic variation within them, we have created an interactive web-based tool, VuTR (pronounced view TR; https:// vutr. rared iseas egeno mics. org/). For a query gene symbol or MANE transcript ID, VuTR displays the sequence of the 5’UTR, statistics including the length and number of uAUGs, and the distribution of both predicted and Ribo-Seq uORFs within the 5’UTR. Further, VuTR uses annotations from UTRannotator [38] to display variants in gnomAD [25] and ClinVar [39] that create uAUGs or disrupt predicted uORFs. Figure 4 shows the output for _NF1_ . 

Wieder _et al. Genome Biology          (2024) 25:111_ 

Page 9 of 16 

**==> picture [341 x 232] intentionally omitted <==**

**Fig. 4** VuTR: an interactive web‑based tool. **A** A screenshot from VuTR showing the _NF1_ gene. The top section displays summary gene details and links to other tools and databases. The following section, titled ‘5’UTR Architecture’, shows the gene’s native 5’UTR exon structure, predicted uAUG elements, and Ribo‑Seq uORFs. _NF1_ features two predicted uORFs, both with a strong Kozak consensus strength (shown by the yellow colour), the longer 45 bp uORF is also found in the Ribo‑Seq dataset. Variants observed in gnomAD and ClinVar are displayed in separate tracks. Each variant that creates a uORF or disrupts a predicted uORF is shown on a separate row. Here, a variant that disrupts the start of the longer predicted uORF, which is also found in the Ribo‑Seq data (uAUG‑lost; 17‑31094995‑T‑G) is observed in gnomAD. Four ClinVar variants create out‑of‑frame ORFs (oORFs) by either disrupting the stop codon of the two native uORFs (uSTOP‑lost; 17‑31095037‑A‑T, 17‑31095037‑A‑G, 17‑31095038‑G‑C) or by creating a new oORF through a uAUG‑gained variant (17‑31095038‑G‑A). **B** An example of a popup that appears when a uORF / oORF is selected, giving context specific details regarding its sequence, Kozak consensus strength, and a histogram of how its predicted translational efficiency [(6)] compares to all other uORFs / oORFs within MANE 5’ UTR sequences. **C** An example of a popup that appears when a ClinVar variant is selected. This example shows the uAUG‑creating variant, 17‑31095038‑G‑A. The popup displays the variant details, information from ClinVar, and the variant annotation from UTRannotator [38]. uORF: upstream open reading frame 

## **Discussion** 

Here, we characterised the features of 5’UTRs across all human genes to understand the natural variability in these regions. We further investigated the differences in 5’UTR composition across deciles of tolerance to LoF and between sets of disease genes. Our findings show that genes sensitive to LoF have significantly different 5’UTRs; they are longer, more conserved, have higher propensity to be structured, and contain more uORFs, than genes that are tolerant to LoF. 

The increase in length and complexity of the 5’UTRs of dosage sensitive genes points to the importance of post-transcriptional/translational regulation in controlling the levels of encoded proteins. This is further supported by the stark difference we observed between DD dominant and DD recessive genes, where recessive genes that are not sensitive to changes in dosage have shorter 5’UTRs with less complexity. We observe increased length and complexity across both haploinsufficient and triplosensitive gene sets, although we acknowledge that there is considerable overlap between these sets. 

Wieder _et al. Genome Biology          (2024) 25:111_ 

Page 10 of 16 

This work aimed to provide a general picture of the variation in 5’UTR complexity, but it has several limitations. We only analysed a single transcript per gene; we used the highly curated MANE Select transcript set, which likely reflects the most clinically relevant transcript per gene. We acknowledge there are other relevant transcripts that we have not included. To mitigate not accounting for complexity at the level of alternative 5’UTR isoforms we used CAGE data to determine the number of TSS’s per gene, however, this only assess differences in TSS usage and not alternative splicing within 5’UTRs derived from the same TSS. 

We used two different uORF sets throughout this work, a predicted set derived from every AUG within each 5’UTR, and an experimental set from Ribo-Seq [18]. Our predicted uORF set likely contains many uORFs that are not translated. Conversely, due to necessary stringent filtering, and tissue and temporal specificity of uORFs, there are likely many uORFs that are translated, but that are not captured in the Ribo-seq data we included. Other work has also shown preferential uORF usage under stress conditions [40, 41]. Our predicted uORF set is also only based on canonical start sites, whereas 45.3% of the Ribo-seq uORFs use non-canonical start sites. Therefore, there are likely many more potentially translated uORFs which are excluded from our predicted uORF set. Despite these limitations, our results are consistent across both the predicted and experimental uORF sets. 

Here we have focussed on uORFs as _cis_ regulators of translation, however, there is evidence from mass spectrometry that some uORFs encode a detectable peptide product (SEPs; smORF encoded peptides) [42]. Other work has demonstrated that some SEPs may have a biological function [43]. Further work needs to be done to find and curate these and to understand their role. 

We limited this work to analysis of 5’UTRs, however, these are only a fraction of the overall mRNA transcript. The wider mRNA length and composition plays an important role in transcript stability and secondary structure. Further work is needed to jointly analyse 5’UTR and 3’UTR elements. Notably, 3’UTRs can also contain small translated regions (termed downstream ORFs, or dORFs). Hence, it may be more accurate to term 5’ and 3’ UTRs as ‘mRNA leaders’ and ‘mRNA trailers’, respectively, rather than using the term ‘untranslated’ [44]. 

We have analysed broad trends in 5’UTRs across gene categories, but there remains considerable variety within each category. For example, whilst the 5’UTRs of LoF intolerant genes tend to be much longer than average, some LoF intolerant and known dosage sensitive disease genes have very short 5’UTRs. For example the 5’UTR of _FOXF1_ , a haploinsufficient DD gene which is in the 2nd LEOUF decile, is only 43 bp long. LoF variants in _FOXF1_ are a known cause of alveolar capillary dysplasia with misalignment of pulmonary veins. This variability may limit attempts to use the 5’UTR features to predict gene dosage sensitivity and points to a much more complex regulatory landscape. We have created the open-source web-tool VuTR to enable investigation of 5’UTRs of specific genes. 

Here, we have assessed how 5’UTRs vary by gene tolerance to LoF. Overall, our work supports the important role of 5’UTRs in tightly regulating protein levels, particularly in genes that are sensitive to changes in dosage. This increased knowledge of 5’UTR diversity will aid interpretation of genetic variants in 5’UTRs for a role in disease. 

Wieder _et al. Genome Biology          (2024) 25:111_ 

Page 11 of 16 

## **Methods** 

## **Defining and annotating a high‑confidence set of 5’UTRs** 

We used MANE Select transcripts from v1.0 of the MANE resource [27] to define a single 5’UTR per gene. Of 19,062 MANE Select transcripts, 18,764 had annotated 5’UTRs. Notably, CAGE data from the FANTOM5 project was used by MANE to inform 5’UTR definition. 

5’UTR length was calculated as the total length of all exons for each 5’UTR. 

The GC content of each 5’UTR was calculated by dividing the number of G and C bases by the length of the 5’UTR. 

5’UTR bases were further annotated with per-base vertebrate PhyloP scores ( phyloP100way) retrieved in R using the GenomicScores package. Separate means were calculated for each gene across (1) all 5’UTR bases, (2) all uORF start and stop codons within the 5’UTR, and (3) all bases of start-stops within the 5’UTR. Combined Annotation Dependant Depletion (CADD) v1.6 scores were extracted using the CADD version 2.2.0 release files and tabix (HTSlib v1.9: foss/2018b) to filter MANE 5’UTR coordinates and means were calculated as for PhyloP scores. 

## **Identifying and classifying uAUGs** 

We identified all ATGs in the sequence of each 5’UTR as upstream AUGs (uAUGs). Each uAUG was then annotated as one of the following categories: 

1. As a start-stop, if the uAUG was immediately followed by a stop codon. 

2. As a uORF if there was an in-frame stop codon (TAA, TAG, TGA) within the 5’UTR. Where multiple uAUGs were in-frame to the same stop codon, all were considered as separate uORFs. Each uORF was therefore annotated as from the uAUG to the first in frame stop codon (i.e. a start-stop uORF definition). 

3. As an oORF if there was no in-frame stop codon within the 5’UTR. These were further subdivided into out-of-frame oORFs if the uAUG was not in-frame with the CDS, or in-frame n-terminal extensions (NTEs) if the uAUG was in-frame to the CDS. 

Translational efficiencies (TE) of uAUGs were determined using work by Noderer et al., 2014 [6] by matching to the surrounding sequence context. They used fluorescence-activated cell sorting and high-throughput DNA sequencing (FACS-seq) to determine efficiency of start codon recognition for all possible translation initiation sites using AUG start codons, across a variety of cell lines. 

Where the uAUG TE sequence was not complete as too close to the start of the 5’UTR, these uAUGs were excluded from this analysis. 

## **Defining a set of uORFs with experimental evidence** 

Ribo-seq data from Chothani et al. [18] was downloaded from https:// smorfs. ddnet bio. com/ and filtered to include only uORFs. 

To determine the codon optimality of Ribo-Seq uORFs, we used previous work based on tAI (tRNA adaptive indices) in HeLa cells [45]. This scores each codon as “optimal” or 

Wieder _et al. Genome Biology          (2024) 25:111_ 

Page 12 of 16 

“not-optimal”. Each codon in a Ribo-seq uORF was translated into whether it was optimal (noted as 1) or not (noted as 0). Adding these numeric codons, we then divided by the total number of codons for each uORF to get a total optimality score; with higher scores being more optimal. 

## **Categorising 5’UTRs into deciles of LoF tolerance** 

LOEUF scores were downloaded from gnomAD (v2.1.1). We filtered to the canonical transcript and where genes had multiple LEOUF scores we kept the transcript with the higher score. They were then binned into deciles. We then matched each gene to the MANE set based on Ensembl stable gene id’s. 

## **Identifying disease‑gene sets** 

Developmental disorder genes were downloaded (18 February 2021) from the Development Disorder Genotype-Phenotype Database (DDG2P). DDG2P is a curated list of genes reported to be associated with developmental disorders, compiled by clinicians as part of the Deciphering Developmental Disorders (DDD) study [35]. We restricted our analysis to genes with ‘confirmed’ or ‘probable’ roles in developmental disorders (i.e. removing any genes with limited evidence of disease association) and that are reported to cause disease via a loss-of-function disease mechanism. 

The COSMIC Cancer Gene Census [37] was downloaded 22nd February 2021. COSMIC is an expert curated description of the genes driving human cancer that is used as a standard in cancer genetics. We restricted our analysis to genes where nonsense, frameshift and missense mutation types are known to be involved in cancer (i.e. removing genes only associated with large structural changes) and then filtered to oncogene or TSG only as cancer gene type. 

Dosage sensitive genes (haploinsufficient and triplosensitive) gene sets were taken from the work by Collins et al. [36]. Rare copy-number variants (rCNVs) include deletions and duplications that occur infrequently and confer substantial risk for disease. This study quantified the properties of haploinsufficiency (deletion intolerance) and triplosensitivity (duplication intolerance) by analysing rCNVs from nearly one million individuals to construct a genome-wide catalogue of dosage sensitivity across 54 disorders. Using this, they also designed a machine learning model to predict probabilities of dosage sensitivity, which identified 2,987 haploinsufficient and 1,559 triplosensitive genes. 

## **Calculating minimum free folding energies of 5’UTRs** 

The Vienna RNA package was downloaded 28 July 2022 (https:// www. tbi. univie. ac. at/ RNA/ index. html) and used the RNAFold v2.5.1 program on 5’UTR full exon sequences to predict the minimum free energy secondary structure. 

## **Assessing transcription start site (TSS) diversity** 

Data downloaded from FANTOM5 “CAGE peak based annotation table of robust CAGE peaks for human samples” (30 November 2022). We used CAGE peaks which uniquely associate to a gene. CAGE data only included HGNC id’s so these were used to match with MANE genes. 

Wieder _et al. Genome Biology          (2024) 25:111_ 

Page 13 of 16 

## **Accounting of differences in gene expression** 

We used gene expression data from GTEx (Genotype-Tissue Expression project) RNAseq based analysis file from GTEx called “Median gene-level TPM by tissue” (23 October 2023) [46]. GTEx collects and analyses gene expression levels from a wide range of tissue samples. We took a mean gene expression per gene across all tissues (measured in TPM - transcript per million). We split the data into 4 quartiles (Q1Q4), ranging from low expression to high expression. 

## **5’UTR Codon Shuffle** 

We shuffled all MANE 5’UTR sequences 1000 times while maintaining di-nucleotide composition using the uShuffle package [47]. Counting the occurrence of each codon, we calculated the average codon count per gene (codon count/1000) to generate an “expected” codon count per 5’UTR. In the unshuffled mane 5’UTR sequences we counted the occurrence of each codon to generate the “observed” codon count per 5’UTR. Per gene, we generated an o/e by dividing the observed codon counts by the expected. Once we had an o/e per gene, we calculated the mean o/e for each codon across all 5’UTRs. 

## **Creating an interactive web‑based 5’UTR visualisation tool** 

VuTR’s front end uses the AdminLTE (https:// admin lte. io/) template. Its main gene page utilises the FeatureViewer (http:// calip ho- sib. github. io) to visually display tracks for genes, variants and any native, or altered ORFs. ChartJS (http:// Chart JS. org/) is used for plotting web charts. The backend of VuTR was built using Flask as a web framework and Flask-SQLAlchemy as an object-relational mapping tool to connect with SQLite3 databases. The application was wrapped within a Docker  python:3.9.7slim-buster base image and served using nginx/1.18.0 reverse-proxy on Ubuntu 22.04.1. VuTR is available at http:// VuTR. rared iseas egeno mics. org/ and is released under the GPL version 2 licence. The code is available at https:// github. com/ Compu tatio nal- Rare- Disea se- Genom ics- WHG/ VuTR where a list of additional packages can be found. 

VuTR uses MANE v1.0 transcripts. Genes were matched to LOEUF scores and with ClinGen Haplo- and Triplosensitive data from https:// ftp. clini calge nome. org/ ClinG en_ gene_ curat ion_ list_ GRCh38. tsv. Predicted ORFs were annotated with their Kozak consensus sequences, lengths and locations. We then matched each ORF with its translational efficiency dataset from Noderer et al., 2014 [6]. All datasets were linked using their stable Ensembl gene identifiers where available and then ingested into an SQLite3 database. 

Additionally, a separate variant-specific SQLite database was produced. Here using the MANE v1.0 cDNA sequences, a set of all possible single nucleotide variants, and small indels (up to 3 bp in length) were generated within 5’ UTR exons. We then annotated these variants with their variant effect using the Ensembl Variant Effect Predictor Version 103 with the UTR annotator plugin [38, 48]. Additionally, this set was flagged if any variants also appeared in gnomAD v3.1.1 and within ClinVar Weekly release. 

Wieder _et al. Genome Biology          (2024) 25:111_ 

Page 14 of 16 

## **Statistical tests** 

To account for multiple testing we calculated a study-wide _P_ -value threshold of 6.5x10[-4] using a Bonferroni correction based on 77 statistical tests. All _P_ -values less than  1x10[-15] are reported as _P_ <1x10[-15] . 

## **Supplementary Information** 

The online version contains supplementary material available at https:// doi. org/ 10. 1186/ s13059‑ 024‑ 03248‑0. 

**Additional file 1: Supplementary Figures. Additional file 2: Supplementary Tables. Additional file 3.** Peer review history. 

## **Acknowledgements** 

None. 

## **Review history** 

The review history is available as Additional file 3. 

## **Peer review information** 

Tim Sands was the primary editor of this article and managed its editorial process and peer review in collaboration with the rest of the editorial team. 

## **Authors’ contributions** 

Analyses were led by NWieder with contributions from END, ACM‑G, FHL, JT‑M and MF. SPC, OJLR and SS contributed data. JLA, DGM, and RWD critically evaluated the work and provided feedback. The project was conceived and super‑ vised by NWhiffin. All authors read and approved the final manuscript. 

## **Funding** 

NWhiffin is supported by a Sir Henry Dale Fellowship jointly funded by the Wellcome Trust and the Royal Society (220134/Z/20/Z ). The research was supported by grant funding from the Rosetrees Trust (PGL19‑2/10025) and the Wellcome Trust Core Award Grant Number 203141/Z/16/Z with additional support from the NIHR Oxford BRC. The views expressed are those of the author(s) and not necessarily those of the NHS, the NIHR or the Department of Health. F.H.L is supported by the Wellcome Trust and Medical Sciences Doctoral Training Centre at the University of Oxford. S.C. is sup‑ ported by the Khoo Foundation. 

## **Availability of data and materials** 

The datasets analysed are available in the Computational Rare Disease Genomics Github (https:// github. com/ Compu tatio nal‑ Rare‑ Disea se‑ Genom ics‑ WHG/5‑ UTR_ chara cteri sation)  [49] and Zenodo (https:// zenodo. org/ doi/https:// doi. org/ 10. 5281/ zenodo. 10938 831)  [50]. 

The code utilized in this study is made available under the GNU General Public License, which grants users the freedom to run, study, modify, and distribute the code. However, it restricts the code from being distributed under proprietary licenses. 

## **Declarations** 

**Ethics approval and consent to participate** Not applicable 

## **Consent for publication** 

Not applicable 

## **Competing interests** 

DGM is a paid advisor to GlaxoSmithKline, Insitro, Variant Bio and Overtone Therapeutics, and has received research sup‑ port from AbbVie, Astellas, Biogen, BioMarin, Eisai, Google, Merck, Microsoft, Pfizer, and Sanofi‑Genzyme. None of these activities are related to the work presented here. All other authors declare no conflicts of interest. 

## **Author details** 

1 Big Data Institute, University of Oxford, Oxford, UK. 2 Wellcome Centre for Human Genetics, University of Oxford, Oxford, UK.[3] Imperial College London, London, UK.[4] Program in Cardiovascular and Metabolic Disorders, Duke‑National University of Singapore, Singapore 169857, Singapore.[5] School of Biological Sciences, University of Southampton, South‑ ampton, UK.[6] School of Molecular and Cellular Biology, Faculty of Biological Sciences, University of Leeds, Leeds LS2 9JT, United Kingdom.[7] LeedsOmics, University of Leeds, Leeds LS2 9JT, United Kingdom.[8] Astbury Centre of Structural Molecular Biology, University of Leeds, Leeds LS2 9JT, United Kingdom.[9] Program in Medical and Population Genetics, Broad Institute of MIT and Harvard, Cambridge, MA, USA.[10] Centre for Population Genomics, Garvan Institute of Medical Research, and UNSW Sydney, Sydney, NSW, Australia.[11] Centre for Population Genomics, Murdoch Children’s Research Institute, Melbourne, VIC, Australia.[12] Department of Statistics, University of Oxford, Oxford, UK. 

Wieder _et al. Genome Biology          (2024) 25:111_ 

Page 15 of 16 

Received: 17 May 2023   Accepted: 15 April 2024 

**==> picture [133 x 12] intentionally omitted <==**

## **References** 

1. Pesole G, Mignone F, Gissi C, Grillo G, Licciulli F, Liuni S. Structural and functional features of eukaryotic mRNA untranslated regions. Gene. 2001;276(1):73–81. 

2. Hinnebusch AG, Ivanov IP, Sonenberg N. Translational control by 5’‑untranslated regions of eukaryotic mRNAs. Sci‑ ence. 2016;352(6292):1413–6. 

3. Wright CF, Quaife NM, Ramos‑Hernández L, Danecek P, Ferla MP, Samocha KE, et al. Non‑coding region variants upstream of MEF2C cause severe developmental disorder through three distinct loss‑of‑function mechanisms. Am J Hum Genet. 2021;108(6):1083–94. 

4. Carninci P, Kasukawa T, Katayama S, Gough J, et al. The Transcriptional Landscape of the Mammalian Genome. Sci‑ ence. 2005;309(5740):1559–63. 

5. Eden E, Brunak S. Analysis and recognition of 5 ′ UTR intron splice sites in human pre‑mRNA. Nucleic Acids Res. 2004;32(3):1131–42. 

6. Noderer WL, Flockhart RJ, Bhaduri A, Diaz de Arce AJ, Zhang J, Khavari PA, et al. Quantitative analysis of mammalian translation initiation sites by FACS‑seq. Mol Syst Biol. 2014;10(8):748. 

7. Kozak M. An analysis of 5’‑noncoding sequences from 699 vertebrate messenger RNAs. Nucleic Acids Res. 1987;15(20):8125–48. 

8. Michel AM, Andreev DE, Baranov PV. Computational approach for calculating the probability of eukaryotic transla‑ tion initiation from ribo‑seq data that takes into account leaky scanning. BMC Bioinformatics. 2014;15(1):380. 

9. Morris DR, Geballe AP. Upstream open reading frames as regulators of mRNA translation. Mol Cell Biol. 2000;20(23):8635–42. 

10. Dever TE. Gene‑specific regulation by general translation factors. Cell. 2002;108(4):545–56. 11. Zhang H, Wang Y, Wu X, Tang X, Wu C, Lu J. Determinants of genome‑wide distribution and evolution of uORFs in eukaryotes. Nat Commun. 2021;12(1):1076. 

12. Iacono M, Mignone F, Pesole G. uAUG and uORFs in human and rodent 5 ′ untranslated mRNAs. Gene. 2005;11(349):97–105. 

13. Calvo SE, Pagliarini DJ, Mootha VK. Upstream open reading frames cause widespread reduction of protein expres‑ sion and are polymorphic among humans. Proc Natl Acad Sci U S A. 2009;106(18):7507–12. 

14. Tanaka M, Sotta N, Yamazumi Y, Yamashita Y, Miwa K, Murota K, et al. The minimum open reading frame, AUG‑Stop, induces boron‑dependent ribosome stalling and mRNA degradation. Plant Cell. 2016;28(11):2830–49. 

15. Rendleman J, Mohammad MP, Pressler M, Maity S, Hronová V, Gao Z, et al. Regulatory start‑stop elements in 5’ untranslated regions pervasively modulate translatio. bioRxiv; 2021. Cited 2022 Jul 24. 2021.07.26.453809. Available from: https://www.biorxiv.org/content/https:// doi. org/ 10. 1101/ 2021. 07. 26. 45380 9v1 

16. Schleich S, Acevedo JM, Clemm von Hohenberg K, Teleman AA. Identification of transcripts with short stuORFs as targets for DENR•MCTS1‑dependent translation in human cells. Sci Rep. 2017;7(1):3722. 

17. Ye Y, Liang Y, Yu Q, Hu L, Li H, Zhang Z, et al. Analysis of human upstream open reading frames and impact on gene expression. Hum Genet. 2015;134(6):605–12. 

18. Chothani SP, Adami E, Widjaja AA, Langley SR, Viswanathan S, Pua CJ, et al. A high‑resolution map of human RNA translation. Molecular Cell. 2022;0(0). Cited 2022 Jul 25. Available from: https:// www. cell. com/ molec ular‑ cell/ abstr act/ S1097‑ 2765(22) 00606‑2 

19. Fritsch C, Herrmann A, Nothnagel M, Szafranski K, Huse K, Schumann F, et al. Genome‑wide search for novel human uORFs and N‑terminal protein extensions using ribosomal footprinting. Genome Res. 2012;22(11):2208–18. 

20. Andreev DE, Loughran G, Fedorova AD, Mikhaylova MS, Shatsky IN, Baranov PV. Non‑AUG translation initiation in mammals. Genome Biol. 2022;23(1):111. 

21. Kozak M. Pushing the limits of the scanning mechanism for initiation of translation. Gene. 2002;299(1):1–34. 22. Chew GL, Pauli A, Schier AF. Conservation of uORF repressiveness and sequence features in mouse, human and zebrafish. Nat Commun. 2016;7(1):11663. 

23. van Heesch S, Witte F, Schneider‑Lunitz V, Schulz JF, Adami E, Faber AB, et al. The translational landscape of the human heart. Cell. 2019;178(1):242‑260.e29. 

24. Duffy EE, Finander B, Choi G, Carter AC, Pritisanac I, Alam A, et al. Developmental dynamics of RNA translation in the human brain. Nat Neurosci. 2022;25(10):1353–65. 

25. Karczewski KJ, Francioli LC, Tiao G, Cummings BB, Alföldi J, Wang Q, et al. The mutational constraint spectrum quan‑ tified from variation in 141,456 humans. Nature. 2020;581(7809):434–43. 

26. Whiffin N, Karczewski KJ, Zhang X, Chothani S, Smith MJ, Evans DG, et al. Characterising the loss‑of‑function impact of 5’ untranslated region variants in 15,708 individuals. Nat Commun. 2020;11(1):2523. 

27. Morales J, Pujar S, Loveland JE, Astashyn A, Bennett R, Berry A, et al. A joint NCBI and EMBL‑EBI transcript set for clini‑ cal genomics and research. Nature. 2022;604(7905):310–5. 

28. Pelletier J, Sonenberg N. Insertion mutagenesis to increase secondary structure within the 5 ′ noncoding region of a eukaryotic mRNA reduces translational efficiency. Cell. 1985;40(3):515–26. 

29. Taliaferro JM, Lambert NJ, Sudmant PH, Dominguez D, Merkin JJ, Alexis MS, et al. RNA sequence context effects measured in vitro predict in vivo protein binding and regulation. Mol Cell. 2016;64(2):294–306. 

30. Gruber AR, Lorenz R, Bernhart SH, Neuböck R, Hofacker IL. The Vienna RNA Websuite. Nucleic Acids Res. 2008;36(suppl_2):W70–4. 

31. Pollard KS, Hubisz MJ, Rosenbloom KR, Siepel A. Detection of nonneutral substitution rates on mammalian phylog‑ enies. Genome Res. 2010;20(1):110–21. 

Wieder _et al. Genome Biology          (2024) 25:111_ 

Page 16 of 16 

32. Rentzsch P, Witten D, Cooper GM, Shendure J, Kircher M. CADD: predicting the deleteriousness of variants through‑ out the human genome. Nucleic Acids Res. 2019;47(D1):D886‑94. 

33. Policastro RA, Zentner GE. Global approaches for profiling transcription initiation. Cell Rep Methods. 2021;1(5):100081. 

34. Forrest ARR, Kawaji H, Rehli M, Kenneth Baillie J, de Hoon MJL, Haberle V, et al. A promoter‑level mammalian expres‑ sion atlas. Nature. 2014;507(7493):462–70. 

35. McRae JF, Clayton S, Fitzgerald TW, Kaplanis J, Prigmore E, Rajan D, et al. Prevalence and architecture of de novo mutations in developmental disorders. Nature. 2017;542(7642):433–8. 

36. Collins RL, Glessner JT, Porcu E, Lepamets M, Brandon R, Lauricella C, et al. A cross‑disorder dosage sensitivity map of the human genome. Cell. 2022;185(16):3041‑3055.e25. 

37. Sondka Z, Bamford S, Cole CG, Ward SA, Dunham I, Forbes SA. The COSMIC Cancer Gene Census: describing genetic dysfunction across all human cancers. Nat Rev Cancer. 2018;18(11):696–705. 

38. Zhang X, Wakeling M, Ware J, Whiffin N. Annotating high‑impact 5 ′ untranslated region variants with the UTRan‑ notator. Bioinformatics. 2021;37(8):1171–3. 

39. Landrum MJ, Lee JM, Benson M, Brown GR, Chao C, Chitipiralla S, et al. ClinVar: improving access to variant interpre‑ tations and supporting evidence. Nucleic Acids Res. 2018;46(D1):D1062‑7. 

40. Rosenstiel P, Huse K, Franke A, Hampe J, Reichwald K, Platzer C, et al. Functional characterization of two novel 5’ untranslated exons reveals a complex regulation of NOD2 protein expression. BMC Genomics. 2007;8(1):472. 

41. Capell A, Fellerer K, Haass C. Progranulin transcripts with short and long 5’ untranslated regions (UTRs) are differen‑ tially expressed via posttranscriptional and translational repression. J Biol Chem. 2014;289(37):25879–89. 

42. Renz PF, Valdivia‑Francia F, Sendoel A. Some like it translated: small ORFs in the 5 ′ UTR. Exp Cell Res. 2020;396(1):112229. 

43. McGillivray P, Ault R, Pawashe M, Kitchen R, Balasubramanian S, Gerstein M. A comprehensive catalog of predicted functional upstream open reading frames in humans. Nucleic Acids Res. 2018;46(7):3326–38. 

44. Tierney JAS, Świrski M, Tjeldnes H, Mudge JM, Kufel J, Whiffin N, et al. Ribosome Decision Graphs for the Representa‑ tion of Eukaryotic RNA Translation Complexity. bioRxiv; 2023. 2023.11.10.566564. Cited 2023 Dec 20. Available from: https://www.biorxiv.org/content/https:// doi. org/ 10. 1101/ 2023. 11. 10. 56656 4v1 

45. Forrest ME, Pinkard O, Martin S, Sweet TJ, Hanson G, Coller J. Codon and amino acid content are associated with mRNA stability in mammalian cells. PLoS One. 2020;15(2):e0228730. 

46. Lonsdale J, Thomas J, Salvatore M, Phillips R, Lo E, Shad S, et al. The Genotype‑Tissue Expression (GTEx) project. Nat Genet. 2013;45(6):580–5. 

47. Jiang M, Anderson J, Gillespie J, Mayne M. uShuffle: a useful tool for shuffling biological sequences while preserving the k‑let counts. BMC Bioinformatics. 2008;11(9):192. 

48. McLaren W, Gil L, Hunt SE, Riat HS, Ritchie GRS, Thormann A, et al. The Ensembl Variant Effect Predictor. Genome Biol. 2016;17(1):122. 

49. Wieder, N; D’Souza , E.N.; Martin‑Geary, A.C; Lassen, F.H.; Talbot‑Martin, J; Fernandes, M; Chothani, S.P.; Rackham, O.J.L.; Schafer, S; Aspden, J.L; MacArthur, D.G.; Davies, R.W. and Whiffin, N. 5‑UTR characterisation. GitHub. https:// github. com/ Compu tatio nal‑ Rare‑ Disea se‑ Genom ics‑ WHG/5‑ UTR_ chara cteri sation. 2023 

50. Wieder, N; D’Souza , E.N.; Martin‑Geary, A.C; Lassen, F.H.; Talbot‑Martin, J; Fernandes, M; Chothani, S.P.; Rackham, O.J.L.; Schafer, S; Aspden, J.L; MacArthur, D.G.; Davies, R.W. and Whiffin, N. Differences in 5’untranslated regions highlight the importance of translational regulation of dosage sensitive genes. Zenodo, https:// zenodo. org/ doi/ 10. 5281/ zenodo. 10938 831. 2024. 

## **Publisher’s Note** 

Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations. 

