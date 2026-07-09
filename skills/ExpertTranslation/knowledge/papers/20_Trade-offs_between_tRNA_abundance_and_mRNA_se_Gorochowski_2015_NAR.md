_**3022–3032** Nucleic Acids Research, 2015, Vol. 43, No. 6 doi: 10.1093/nar/gkv199_ 

_Published online 12 March 2015_ 

# **Trade-offs between tRNA abundance and mRNA secondary structure support smoothing of translation elongation rate** 

## **Thomas E. Gorochowski[1,*] , Zoya Ignatova[2,3] , Roel A.L. Bovenberg[1] and Johannes A. Roubos[1]** 

1DSM Biotechnology Center, P.O. Box 1, 2600 MA Delft, The Netherlands, 2Department of Biochemistry, Institute of Biochemistry and Biology, University of Potsdam, 14476 Potsdam-Golm, Germany and[3] Biochemistry and Molecular Biology, Department of Chemistry, University of Hamburg, 20146 Hamburg, Germany 

Received December 11, 2014; Revised February 1, 2015; Accepted February 26, 2015 

## **ABSTRACT** 

**Translation of protein from mRNA is a complex multistep process that occurs at a non-uniform rate. Variability in ribosome speed along an mRNA enables refinement of the proteome and plays a critical role in protein biogenesis. Detailed single protein studies have found both tRNA abundance and mRNA secondary structure as key modulators of translation elongation rate, but recent genome-wide ribosome profiling experiments have not observed significant influence of either on translation efficiency. Here we provide evidence that this results from an inherent trade-off between these factors. We find codons pairing to high-abundance tRNAs are preferentially used in regions of high secondary structure content, while codons read by significantly less abundant tRNAs are located in lowly structured regions. By considering long stretches of high and low mRNA secondary structure in Saccharomyces cerevisiae and Escherichia coli and comparing them to randomizedgene models and experimental expression data, we were able to distinguish clear selective pressures and increased protein expression for specific codon choices. The trade-off between secondary structure and tRNA-concentration based codon choice allows for compensation of their independent effects on translation, helping to smooth overall translational speed and reducing the chance of potentially detrimental points of excessively slow or fast ribosome movement.** 

## **INTRODUCTION** 

Translation of mRNAs into protein is crucial for cell viability and function and proceeds at a non-uniform rate along transcripts (1). While much focus has been placed on the translation initiation step that is often rate limiting for endogenous genes (2,3), there is growing realization that the variable dynamics of translation elongation also play a crucial role in both fine-tuning expression levels and ensuring the correct folding of soluble proteins (4– 6). Shifts in translational resources such as tRNA concentration and charging, dramatically affect translational efficiency (7–9) and have been suggested as a clear biomarker in diseases such as breast cancer (10). Synonymous substitutions that have long been thought to be neutral for protein folding, are increasingly recognized as deleterious for protein biogenesis (11,12). Furthermore, synonymous codon usage strongly influences translational efficiency. Optimization of synonymous codon choice when designing recombinant genes, through minimization of rare codon use in the expression host, in many cases leads to significantly increased protein yields for mostly single-domain heterologous proteins (13,14). 

The rate of translation of a single codon is determined by the speed of delivery of the translationally competent tRNA (i.e. aminoacylated tRNA by its cognate aminoacyltRNA synthetase and complexed with the elongation factor in its GTP-bound form) to the A-site of the ribosome and subsequent decoding events that take place at the ribosome. These include tRNA accommodation, peptide bond formation and translocation (15). The decoding rates of single codons vary by a factor of two (16), with prolinedecoding codons being the slowest (17). However, these variations only marginally influence the elongation speed _in vivo_ (16,18). In contrast, tRNAs vary in their cellular concentrations by up to 10-fold (19). Hence, a key determinant of ribosomal speed during translation is the availabil- 

> *To whom correspondence should be addressed. Tel: +31 15 2793135; Fax: +31 15 2793771; Email: teg@mit.edu Present address: Thomas E. Gorochowski, Department of Biological Engineering, Massachusetts Institute of Technology, Cambridge, MA, USA. 

> ⃝C The Author(s) 2015. Published by Oxford University Press on behalf of Nucleic Acids Research. This is an Open Access article distributed under the terms of the Creative Commons Attribution License (http: _//_ creativecommons.org _/_ licenses _/_ by _/_ 4.0 _/_ ), which permits unrestricted reuse, distribution, and reproduction in any medium, provided the original work is properly cited. 

_Nucleic Acids Research, 2015, Vol. 43, No. 6_ _**3023**_ 

**==> picture [239 x 259] intentionally omitted <==**

**Figure 1.** Trade-offs between mRNA secondary structure and tRNA abundance can potentially smoothen overall elongation rate. ( **a** ) mRNA secondary structure and cognate aa-tRNA abundance each affect elongation speed. ( **b** ) By trading-off the negative effect of one factor with the positive effect of the other, a more constant elongation rate can be maintained along a transcript, reducing the chance of excessively slow or fast regions. 

ity and delivery of the charged cognate tRNAs to the ribosome (8,9,20). Codons pairing to high-abundance tRNAs are translated faster than codons read by low-abundance tRNAs. Models capturing this relationship successfully predict points of slow translation where ribosomes potentially pause, and have been validated using single protein studies (4,21). Clustering of slow-translating codons do not solely represent potential sites to attenuate ribosome progression along mRNA. The significant role of biophysical interactions between the ribosome, Shine-Dalgarno like sequence motifs (22), mRNA secondary structure (23–25) and the charge of the nascent amino acid chain (26) can also slow down the elongating ribosomes. A fundamental limitation of all these studies is that the potential aspects influencing translational speed are considered in isolation, neglecting the possibility of multiple factors acting in a coordinated manner (Figure 1). Surprisingly, although detailed single protein experiments have shown the significant influence of each of these factors, recent _in vivo_ genome-wide ribosome profiling studies found neither in isolation as a good general predictor of ribosome speed (26–28), suggesting a competing effect between these factors. Thus, investigating each factor independently will not yield coherent results. Only integration of all contributing factors will yield a comprehensive picture of the control of the elongation process. 

In this work we investigate the relationship between tRNA abundance (4,8,9) and mRNA secondary structure on the speed of translation elongation (Figure 1a). By assessing the tRNA abundance of codons in strongly and 

weakly structured regions of mRNAs, we find a clear relationship that suggests these factors act in an opposing manner on translational speed, potentially canceling out their individual effects. We reveal that this feature holds across both prokaryotes ( _Escherichia coli_ ) and lower eukaryotes ( _Saccharomyces cerevisiae_ ) with differing codon biases, also suggesting that the relationship is likely exploited by many organisms. Moreover, using randomized genome models and experimental expression data from a synonymous codon variant gene library, we illustrate selection for this feature and the beneficial effect of this trade-off on gene expression. 

Together these findings highlight that while studying features influencing translation elongation in isolation is essential to gain clear mechanistic understanding, when considering such processes at a genome-wide scale and in the context of living cells, contributions of all potential factors must be integrated to gain a comprehensive understanding of their coordinated actions. 

## **MATERIALS AND METHODS** 

## **Sequence data and filtering** 

We applied the described methods to all coding sequences of _E. coli_ K-12 (GenBank accession number: NC 000913.2) and _S. cerevisiae_ (GenBank accession number: GCF ~~0~~ 00146045.1). Nucleotide sequences encoding untranslated RNAs were excluded from the analysis. To ensure that other features related to translation initiation and termination did not influence our results (29,30), the first and last 51 bp (17 codons) of all coding regions were removed before analysis. Highly expressed genes for _E. coli_ ( _N_ = 255) were taken from the Highly Expressed Genes Database (HEG-DB) (31). 

## **mRNA secondary structure** 

Experimentally determined secondary structure for mRNAs in _S. cerevisae_ were taken from a recent study (32). _E. coli_ mRNA secondary structure was predicted computationally by calculating the minimum free energy of a 101 bp centered sliding window using the Vienna RNAfold software (33). Unless otherwise stated, a minimum 20 bp of consecutive high (PARS score _>_ 0 for experimental data or predicted local free energy _<_ −35 kcal _/_ mol) or low (PARS score ≤ 0 for experimental data or predicted local free energy _>_ −20 kcal _/_ mol) secondary structure was required for that region to be included in the analysis. 

## **Estimating translation elongation speeds** 

To predict the local translational speed at each codon along a transcript, we employed the same method as Zhang _et al._ (4,21), making use of previously developed computational tools (7). This approach assumes that translation elongation is limited by diffusion of a cognate aa-tRNA to the ribosome. Thus, the instantaneous speed of a codon is proportional to the concentration of the cognate aa-tRNA pool. To account for potential local effects, for example clusters of slow codons having a greater effect on translation in that 

_**3024** Nucleic Acids Research, 2015, Vol. 43, No. 6_ 

**==> picture [237 x 171] intentionally omitted <==**

**----- Start of picture text -----**<br>
S. cerevisiae E. coli<br>N =2628 N =2250<br>N =13490 N =2677<br>**----- End of picture text -----**<br>


**Figure 2.** Distributions of predicted codon translation times for protein coding regions of mRNAs in the _Saccharomyces cerevisiae_ and _Escherichia coli_ genomes. Upper plots (red) show regions with high mRNA secondary structure and lower plots (blue) regions with low mRNA secondary structure. All analyzed sequences had a minimal region length of 20 bp. Green vertical lines and the value in top right corner denote the median value for the distribution. The shifts in codon translation times are statistically significant in both cases, see Table 1 for details. 

region, instantaneous speeds were smoothed using a sliding window of 27 nt, which corresponds to the approximate footprint of the ribosome (21). Predicted codon speeds were taken from two studies: Reuveni _et al._ for _S. cerevisiae_ (34) and Zhang _et al._ for _E. coli_ (4). Full details of the exact translation times can be found in Supplementary Table S1. 

## **Comparison of codon translation time distributions** 

Distributions of codon translation times for both _S. cerevisiae_ and _E. coli_ where found to not be Gaussian in shape (Figure 2; Table 1). Therefore, to avoid potential biasing of summary statistics, median values were used to capture general translation times and non-parametric statistical tests (e.g. Mann–Whitney) were applied for comparisons between distributions. 

## **Functional enrichment analysis** 

Functional enrichment was performed using the AmiGO term enrichment tool (35). All protein coding sequences from _S. cerevisiae_ were chosen as the background set for comparison and default values were used for the analysis: ‘use IAEs in calculation’ = yes, ‘maximum _P_ -value’ = 0.01, ‘minimum number of gene products’ = 2. 

## **Gene sequence randomizations** 

Two randomization methods were used to destroy potential biases in synonymous codon choice and position within individual genes, (i) synonymous codon shuffling: all synonymous codons within a gene were randomly shuffled to generate genomes in which codon usage and the amino acid sequence _/_ ordering were maintained for each gene, but the synonymous codon ordering was lost and (ii) amino 

acid shuffling: each codon position within a gene was shuffled uniformly at random to generate genomes with the same codon bias for each gene, but with different amino acid sequence. For each of these methods 100 randomized genomes were generated and secondary structure and tRNA abundance profiles produced as described above. These formed the null-model distributions used for comparison to assess selective pressures related to synonymous codon choice and amino acid ordering. 

## **Expression data for** _**�**_ **29 DNA polymerase synonymous codon gene library** 

To assess how differences in the relationship between codon choice and mRNA secondary structure affected translation, we used absolute expression data from a library of _�_ 29 DNA polymerase synonymous codon variants (36). In total, this contained 39 gene variants of which 30 exhibited measurable expression. Hence, only these 30 variants were included in our analysis to avoid other factors that may have led to lack of expression. In addition, mRNA secondary structure for these variants was predicted using the same method as described above. 

## **RESULTS** 

## **Fast-translated codons are enriched in regions with high secondary structure propensity** 

To assess whether potential trade-offs are made between tRNA abundance and mRNA secondary structure, we first focused on _S. cerevisiae_ for which experimental _in vivo_ mRNA secondary structure measurements are available (32). We selected regions with consecutively high and low mRNA secondary structure by considering the PARS score at each nucleotide (threshold of _>_ 0 for high and ≤0 for low secondary structure) and compared the average translation time per codon based purely on tRNA abundance taken from Reuveni _et al._ (34). We chose regions with a minimal length (initially 20 bp) as single nucleotides in isolation, even those with high propensity to be involved in secondary structure, cannot slow down ribosomes. This ensured that any localized effects that may manifest away from the codon being considered would still be captured during the analysis and enabled us to focus on regions where such effects would have most influence. In addition, to reduce other confounding effects due to initiation and termination, such as codon bias to reduce mRNA secondary structure and facilitate translation initiation (3,30), we further excluded the first and last 51 bp of all protein coding regions. 

Comparison of the estimated codon translation times (based on tRNA abundance) for regions of high and low secondary structure showed a significant difference ( _P <_ 2.9 × 10[−][11] , Mann–Whitney test; Figure 2; Table 1). For regions with high structure we observed a bias toward codons with higher tRNA abundance and therefore shorter translation times. In contrast, regions with low secondary structure tend to be enriched in codons with low-abundance tRNAs resulting in longer translation times. This is also clearly evident in many gene traces that show an anti-correlation between these two features (Figure 3). 

_Nucleic Acids Research, 2015, Vol. 43, No. 6_ _**3025**_ 

**Table 1.** Codon translation times for protein coding regions of high and low mRNA secondary structure across the _S. cerevisiae_ and _E.coli_ genomes 

|Regions<br>Organism<br>_Rl_<br>High<br>Low<br>Hig|Median time (a.u.)<br>h<br>Low<br>_�t_<br>_P_|
|---|---|
|_S. cerevisiae_<br>30<br>111<br>1237<br>44.<br>20<br>2628<br>13 490<br>42.<br>10<br>11 253<br>42 011<br>42.<br>_E. coli_<br>30<br>1403<br>1709<br>68.<br>20<br>2250<br>2677<br>67.<br>10<br>4613<br>4994<br>66.|5 (30.5, 57.4)<br>57.8 (45.9, 78.3)<br>13.3<br>2.9×10−11<br>4 (30.0, 64.2)<br>53.5 (43.1, 78.7)<br>11.1<br>2.9×10−102<br>1 (30.0, 67.7)<br>50.2 (35.9, 73.6)<br>8.1<br>1.1×10−137<br>1 (59.5, 83.0)<br>89.8 (75.2, 159.1)<br>21.7<br>1.1×10−105<br>8 (58.1, 83.1)<br>86.7 (71.6, 115.3)<br>18.9<br>1.4×10−127<br>6 (54.4, 83.3)<br>82.9 (66.0, 107.2)<br>16.3<br>8.7×10−166|



_Rl_ denotes the minimum region length in base pairs and _�t_ the time difference between the median codon translation times in regions of high and low mRNA secondary structure. Median times are shown with their interquartile range in parenthesis. _P_ -values are calculated using a non-parametric Mann– Whitney test _._ 

**==> picture [469 x 86] intentionally omitted <==**

**----- Start of picture text -----**<br>
aceB<br>Codon<br>Elongation Time (a.u.)<br>**----- End of picture text -----**<br>


**==> picture [17 x 74] intentionally omitted <==**

**----- Start of picture text -----**<br>
Secondary Structure  Propensity (kcal/mol)<br>**----- End of picture text -----**<br>


**Figure 3.** Elongation speed and secondary structure propensity are anti-correlated as exemplified by the _aceB_ gene in _Escherichia coli_ . Codon elongation times are calculated using the method of Zhang _et al._ (4). Light gray vertical bars represent the individual codon elongations times and the red line the smoothed translational profile. Dips correspond to regions of slow translation. The dotted horizontal line represents a threshold under which translational pausing is thought to occur (4). mRNA secondary structure predicted using Vienna RNAFold is shown by the blue line. Lower values correspond to stronger secondary structure. The first and last 17 codons are removed from our analysis (dark shaded regions). 

To ensure that this relationship was not limited to _S. cerevisiae_ , we performed similar analyses with _E. coli_ . This prokaryote exhibits a very different codon bias, enabling us to assess the generality of this relationship. Experimental mRNA secondary structure data is not yet available, thus local mRNA secondary structure profiles were predicted using the Vienna RNAFold software (33), which has shown a good resemblance of fit to _in vivo_ data (37). Similar to _S. cerevisiae_ , we observed the same clear relationship between tRNA abundance and mRNA secondary structure (Figure 3; Table 1). 

An interesting difference between the two organisms was the shape of the codon translation time distributions for high and low structured regions (Figure 2). The _S. cerevisiae_ data shows a highly right-skewed distribution with a large number of regions with slow translation times. This difference may be due to the greater diversity in the tRNA modifications, particularly in the anticodon loop, which would lead to a broader range of potential codon translation times that are not captured by our fixed estimates calculated from tRNA abundance. This skew is greatly reduced for _E. coli_ with the distributions displaying a more normal Gaussian shape (Figure 2). The precise reason for this difference is unclear, however, it may relate to the smoothing applied to the _E. coli_ data during computation of local secondary structure. 

Another clear difference between the distributions for each organism was the total number of high and low structured regions (Figure 2; Table 1). _E. coli_ displayed a similar number of high and low structured regions, whereas _S. cerevisiae_ had much lower numbers of high structured regions in comparison to low structured regions. A poten- 

tial reason for this difference is the G _/_ C content for each genome. Analysis of all coding regions revealed G _/_ C content of 40.1% for _S. cerevisiae_ and 52.6% for _E. coli_ . As G _/_ C residues have a greater chance of forming secondary structures, the reduced number of highly structured regions in _S. cerevisiae_ is likely due to this sequence bias. 

In addition to these general differences, we found that the _S. cerevisiae_ distribution for low structured regions displayed a weak bimodal shape. To better understand whether the low structured regions with particularly long translation times had some functional significance, we carried out GO enrichment analysis (Supplementary Table S2). This gene group was significantly enriched in GO terms related to membrane and transporter roles. This is interesting because translational elongation dynamics can play an important role in protein biogenesis including folding of local structural elements and membrane insertion (38) and translocation (39). 

Next, we reasoned that in longer stretches with higher secondary structure propensity codons pairing to highabundance tRNAs might be selected to counteract the effect of the secondary structure. To test this hypothesis, we repeated the previous analysis for both organisms over a range of minimal region length cut-offs from 10 to 30 bp. Comparing the difference in average predicted codon translation time between the high and low structured regions we again observed significant differences ( _P <_ 8.54 × 10[−][15] , Mann–Whitney test) and a clear enrichment of fast translated codons as the minimal region length cut-off increased (Table 1). For _S. cerevisiae_ this resulted in a 64% and for _E. coli_ , a 33% increase in the median translation times when comparing region cut-off lengths of 10–30 bp. While the 

_**3026** Nucleic Acids Research, 2015, Vol. 43, No. 6_ 

large spread of the underlying distributions (Table 1) means that these changes are unlikely to be statistically significant, in both organisms the general trends support the idea that selection will act more strongly on regions with higher secondary structure propensity, which in turn requires much greater differences in tRNA abundance to counter act it. 

To test whether other gene features might influence the observed trade-offs, regions were binned into sets based on the genes in which they were found and similar comparisons of codon translation times for high and low structured regions performed. First, we considered highly expressed genes as more likely candidates for increased selection for efficient translation. Again we found a presence of a significant trade-off ( _P_ = 1.04 × 10[−][7] , Mann–Whitney test), with an overall shift to shorter average codon translation times in regions with low and high secondary structure propensity due to a strong bias toward more abundant synonymous codons (Supplementary Figure S1–S2). This accounts for highly expressed genes showing increased usage of tRNAs with high availability, which in our model will lead to reduced translation times. 

Second, we analyzed the potential influence of gene length by partitioning genes into short ( _<_ 500 bp), medium (500–1500 bp) and long ( _>_ 1500 bp) lengths. Notably, we observed significant trade-offs in all categories, but no clear relationship between gene length and codon translation time for high and low structured regions (Supplementary Figure S3). 

Finally we assessed the amino acid composition of high and low structured regions (Supplementary Figure S4). We found a slight enrichment of some amino acids in high or low structured regions. Alanine was commonly found in high structured regions and lysine, asparagine, phenylalanine and isoleucine in low structured regions across both organisms. This may be partially due to the sequences of the codons encoding each amino acid. For example, amino acids found in high-structured regions are coded for by codons that are G _/_ C rich, while amino acids found in lowstructured regions are coded for by A _/_ T rich codons (Figure 4). 

## **Codon bias differ between highly and lowly structured mRNA regions** 

To better understand the specific codon choice in regions of high and low mRNA secondary structure we separately analyzed these groups and compared synonymous codon usage for each amino acid (Figure 4). Note that codons for each amino acid have been ordered from left to right in accordance to their tRNA abundance, i.e. with fast (left) to slow (right) predicted translation times. 

Similar to our previous analysis, we detected a clear bias toward codons with shorter translation times (higher tRNA abundance) in the highly structured regions. This bias is less prominent or lost for the low structure regions. In many cases for the experimental structural data of _S. cerevisiae_ , amino acids coded by a pair of synonymous codons, e.g. phenylalanine (F), histidine (H), lysine (K), asparagine (N) and tyrosine (Y), showed complementary ratios. More interestingly, the biases we see in many cases are proportional to the predicted translation time and therefore tRNA abun- 

dance. This is evident for the majority of amino acids with many synonymous codons, e.g. alanine (A), arginine (R), serine (S), threonine (T) and valine (V) for _S. cerevisiae_ , and glycine (G) and leucine (L) for _E. coli_ . 

Codon choice and mRNA secondary structure are not completely separable factors with changes to one potentially influencing the other. The G _/_ C composition of a codon influence its propensity to form a secondary structure. We observed a tendency for highly structured regions to be enriched with codons of higher G _/_ C content. However, this relationship does not hold in all cases. For example, the most abundant codon found in highly structured regions for _S. cerevisiae_ is GCT, even though codons GCC and GCG that code for the same alanine amino acid could potentially be used. 

Notably, there were also several codons that displayed unusual characteristics. The GGC glycine codon in _S. cerevisiae_ exhibited very low usage across both high and low structured regions even though it is read by major tRNA and is thus predicted to have very high translation rate. This may be due to the large number of modifications that _S. cerevisiae_ makes to tRNAs which may result in the actual translation time for this codon being much slower than that predicted from its tRNA abundance (40). Furthermore, we observed preferences for faster translating codons in lowstructured regions for other amino acids. Specifically, in _S. cerevisiae_ for glutamic acid (E) and glutamine (Q) and in _E. coli_ for aspartic acid (D), glutamic acid (E), phenylalanine (F) and lysine (K). While at a first glance this appears to go against our hypothesis of trade-offs helping to smooth translational speed, it is important to note that the sequence as a whole and not a single codon determine the propensity for a codon to be involved in secondary structures and that in many cases these may not be sufficiently large to interfere with translation. Of the amino acids highlighted above, all are encoded by two synonymous codons and are preferably located in low structured regions due to their A _/_ T content, specifically at the third position. 

## **Genome randomizations show selection for trade-offs between mRNA structure and tRNA abundance** 

The biases we observed in codon usage across regions of high and low secondary structure, could merely be the result of specific codons having a greater propensity to form strong structural motifs. Thus, next we generated randomized genomes using two different approaches and assessed whether similar trade-offs in tRNA abundance and mRNA secondary structure were still present (for more details on the randomization see ‘Materials and Methods’ section). By maintaining the codon usage in each individual gene, but randomizing the order within each sequence, we will assess whether the observed trade-offs naturally arise from the codon composition of the genome. The first randomization method shuffled the synonymous codon usage within each gene thereby keeping the amino acid sequence intact. The second randomization method shuffled all the codons in each gene, resulting in a changed amino acid and codon order, while the codon usage is maintained. Because the secondary structure of these randomized genomes will differ from the original, we computed their secondary struc- 

_Nucleic Acids Research, 2015, Vol. 43, No. 6_ _**3027**_ 

**==> picture [503 x 398] intentionally omitted <==**

**----- Start of picture text -----**<br>
S. cerevisiae<br>E. coli<br>Codon 1 Codon 2 Codon 3<br>Fast Slow<br>Codon 1 Codon 2 Codon 3<br>Fast Slow<br>**----- End of picture text -----**<br>


**Figure 4.** Codon usage for protein coding regions of mRNAs with high and low mRNA secondary structure across the _Saccharomyces cerevisiae_ and _Escherichia coli_ genomes. Separate plots are displayed for each amino acid, with upper plots (red) showing regions with high mRNA secondary structure and lower plots (blue) regions with low mRNA secondary structure. Each plot displays the normalized usage of each codon for the associated amino acid on a scale from 0 to 0.08 and codons are sorted from left to right in terms of predicted translational times, see Supplementary Table S1 (stop codons are excluded), fastest (left) to slowest (right). Notice a clear bias toward faster codons in regions with high secondary structure that is not always related to G _/_ C content in the second and third positions (e.g. in _S. cerevisiae_ see the CCA codon for proline and GAA codon for glutamic acid, both of which display a strong bias in highly structured regions even though other synonymous codons with greater G _/_ C content exist they are, however, predicted to be the fastest translated). Horizontal grid lines are positioned at intervals of 0.01. Number in top left corner of each plot denotes the percentage of individual codons shown in the plot in relation to the total number of codons contained within the total associated low or high mRNA secondary structure regions. For example in _E. coli_ , codons coding for alanine in low secondary structure regions correspond to 6.6% of all codons in low structured regions, while the same codons in high secondary structure regions correspond to 13.7% of all codons in high structured regions. 

ture using Vienna software package (33), see ‘Materials and Methods’ section. Comparisons were only made to the _E. coli_ dataset in order to use a uniform approach when assessing the secondary structure landscape of mRNAs between the original gene set and the randomized counterpart. 

We found that both randomization methods generated genomes with significantly reduced trade-offs between tRNA abundance and mRNA secondary structure (Figure 5; _P_ = 3.9 × 10[−][18] in both cases, one-sample Wilcoxon test). Thus, the trade-offs cannot naturally arise from the codon bias present in the host suggesting that selection has operated to maintain this feature. A further interesting outcome of this analysis were the significant differences between the 

randomization methods themselves. Specifically, upon synonymous codon shuffling the trade-off was reduced in comparison to the amino acid shuffling method ( _P_ = 3.2 × 10[−][32] , Mann–Whitney test). This suggests that synonymous codon choice and the amino acid sequence play a significant role in ensuring such a trade-off is present and offers two mechanisms by which such a trade-off can be developed and maintained. 

_**3028** Nucleic Acids Research, 2015, Vol. 43, No. 6_ 

**==> picture [239 x 111] intentionally omitted <==**

**----- Start of picture text -----**<br>
-12.55 -9.94 Syn codon shuffled<br>Amino acid shuffled<br>E. coli<br>genome<br>-13.95<br>**----- End of picture text -----**<br>


**Figure 5.** A strong selection pressure operates on the _Escherichia coli_ genome to select for trade-offs between tRNA abundance and mRNA secondary structure. Time difference is calculated as the difference of the median predicted codon translation time between high and low structured regions. Greater negative values are evidence that these factors trade-off their contributions to smoothen translational speed. The time difference for _E. coli_ is marked on the axis. The clear separation between both distributions and the native _E. coli_ genome is significant in all cases. 

## **Trade-offs between tRNA abundance and mRNA structure improves gene expression** 

The selective pressures we observed suggest that the tradeoffs made between tRNA abundance and mRNA secondary structure may play an important functional role. To explore this in the context of protein expression, we analyzed an existing experimental data in which 30 synonymous codon variants of a _�_ 29 DNA polymerase gene were synthesized and expressed under a strong promoter in _E. coli_ (36). Each of these gene variants produced an identical protein product. However, the varying synonymous codon usage led to changes in the translation elongation dynamics due to differing tRNA abundance and propensity of each codon to participate in secondary structure along the transcripts. Applying the same approach, we compared the predicted local mRNA secondary structure with the tRNA abundance for codons in high and low structured regions for each gene independently. We reasoned that, if such tradeoffs help smoothen translational speed and enable more efficient protein expression, we expect that greater deviations in tRNA abundance between high and low structured regions will lead to higher protein yields. 

Thus, we next calculated the time difference between the median codon translation time in high and low structured regions. Greater negative values mean that highly structured regions exhibited an increased bias toward faster translated codons (greater tRNA abundance), while low structured regions showed increased bias toward slower translated codons (lower tRNA abundance), implying that these factors trade-off their contributions to smooth overall translational speed. We found a significant negative correlation between the predicted time difference in codon translation times and the experimentally measured absolute protein expression (Figure 6; _R_ = −0.5908, _P_ = 0.0005), suggesting that smoothing of translation rate along a transcript plays an important role in improving protein expression. 

For all gene variants the same promoter and ribosome binding site (RBS) was used for expression to minimize potential contextual effects that can influence transcription or translation. However, interactions between the RBS and the 

**==> picture [230 x 235] intentionally omitted <==**

**Figure 6.** Synonymous codon choice in a synthetic gene effects expression level. Time difference is calculated as in Figure 5 as the difference in predicted codon translation time between high and low structured regions. Greater negative values correspond to stronger trade-offs between tRNA abundance and mRNA secondary structure which exhibits a significant negative correlation ( _R_ = −0.5908, _P_ = 0.0005) with the absolute protein expression. The red line represents a linear least squares regression fit ( _a_ = −0.0869); points are colored (red = low, green = high) and labeled in relation to the codon adaptation index (CAI) of each variant. 

start of the coding sequence can significantly alter translation initiation rates (2,3). To assess whether the increased expression we observed was due to such interactions we used the RBS Calculator (2) to predict translation initiation rates. This analysis revealed no relationship between the predicted initiation rate and the protein expression level, suggesting that the effects we observe are solely due to translation elongation in the coding region. This finding is supported by recent work showing that translation initiation contributes minimally (∼1%) to expression variability of endogenous genes, compared to a much larger contribution (12%) for factors related to translation elongation (41). Furthermore, only in cases where secondary structure between the RBS and the start of a gene are high (rare for endogenous genes) (3), such interactions significantly influence expression (36). 

We also investigated whether other measures of translational efficiency might explain the relationship we observed. The codon adaptation index (CAI) is a common measure often used to predict the efficiency of translation of each gene in the context of a particular host (42,43). It considers the codon usage in a set of highly expressed endogenous genes and compares this to the codon usage in the gene of interest. Values range from 0 to 1, with 1 representing a gene with perfect adaptation to the hosts’ codon usage pattern with predicted high expression, while 0 represents a poorly adapted gene with predicted low expression. By overlaying the CAI values on top of our existing results (see point color in Figure 6), it can be seen that while there is no clear 

_Nucleic Acids Research, 2015, Vol. 43, No. 6_ _**3029**_ 

trend between CAI and protein expression (36). However, we found that those variants with greatest expression tend to have the lower CAI values. Because CAI values are based purely on codon usages and considers an average across the entire gene, the measure is unable to account for potential local contextual effects that might affect a codons suitability and translation speed (44). 

## **DISCUSSION** 

Genome-scale analysis shows that a clear relationship between tRNA abundance and local mRNA secondary structure is maintained through codon choice across both _E. coli_ and _S. cerevisiae_ genomes. We find that regions of high secondary structure contain codons read by high-abundance tRNAs, while regions of low secondary structure contain codons pairing to tRNAs with lower abundance. Given that each of these factors in isolation significantly influences the speed of translation elongation (23,24), the relationship we observe suggests that a trade-off between their beneficial and detrimental effects smooths overall translation rate. 

The rate of elongation of a single codon is a sum of several discrete processes, each of which depends on the specific codon identity and each differently contributing to the overall speed of decoding. These include: (i) processes outside the ribosome, e.g. aminoacylation of tRNAs by the cognate aminoacyl-tRNA synthetases, complex formation with elongation factor and delivery by diffusion to the ribosome (45) and (ii) decoding processes at the ribosome, e.g. sampling and accommodation of the correct tRNA, peptide bond formation and translocation from the A- to P-site (15). Detailed kinetic data from elaborated _in vitro_ experiments show that among the 20 proteinogenic amino acids, the amino acid proline is incorporated into the nascent chain 3–6 times slower than the other 19 amino acids (17,46). The cyclic sterics of proline affects translation rates at the peptidyl transfer step (17) and proline has been associated with slow translation in ribosome profiling experiments (28). New developments in ribosome profiling that produce unbiased data on the position of ribosome fragments without using antibiotics to stall elongating ribosomes, suggest rather marginal differences in the residence time of the ribosome at different codons _in vivo_ (16,18). In general, the residence time of the ribosome at different codons when they are in the A-site differs by a factor of ∼2, with GC-rich codons decoded at the slowest rate (16). Furthermore, some slow translated regions, e.g. codons at the 5[′] end of the coding sequence or in the proximity of Shine-Dalgarno-like sequences in prokaryotes, suggest that other factors unrelated to the codon identity can slow translation (18,22). Overall, the influence of the cellular tRNA concentration on elongation of the single codons is the highest (16,20). Notably, proline codons, which are also GC-rich are among the slowly translated ones, but only consecutive proline codons cause ribosomal delays similar to the rare codon-specific delays (16). The latter are much rarer in the genomes and may only influence the elongation speed of specific transcripts. Thus, at global scale the active tRNA concentration (i.e. aminoacyl-tRNA) is a good approximation of the ribosome residence time and consequently the rate of elongation of each codon _in vivo_ ; other 

discrete steps at the ribosome have rather a marginal effect on the overall speed. 

The reduction of excessively fast or slow translation rates along an mRNA would be beneficial to increase the rate of protein synthesis. Regions of excessively slow translational speed can lead to the formation of bottlenecks and cause ribosome collisions and potential queuing or pausing that may in turn trigger stress responses that prematurely recycle stalled ribosomes (47–49). Such problems have been highlighted in models designed to optimize expression rates, with non-uniform translational speed leading to an increased chance of ribosome collisions that reduce overall expression (50). However, these models have not considered the impact of the mRNA secondary structure in modulating the local translational speed. By assessing the observed trade-off in a library of synonymous codon variants, we find a significant trend whereby expression is maximized when a strong trade-off is present. 

A less intuitive aspect of the benefit provided by a smoothed translation rate is why an increased translational speed in regions of low secondary structure is not beneficial to protein yield. From a purely translation-based perspective, an increased rate of elongation should directly improve efficiency. It is therefore puzzling why selection for less abundant tRNAs in this case would help. This confusion can be addressed by considering mRNA degradation. Recent experimental studies have shown that ribosomes stabilize mRNAs by shielding it from degradation (51,52) and models that incorporate dynamic shielding of mRNAs during co-transcriptional translation more accurately capture the observed _in vivo_ decay characteristics (53). Thus, while transcripts with codons with high tRNA abundance and low mRNA structure would be most efficiently translated; the higher translation rate correlates with a lower ribosome density, which in turn increases the mRNA susceptibility to degradation. Optimal protein production will therefore arise from a complex trade-off between the many different processes at work during protein biogenesis and maximization of a single attribute may not always lead to a predictable or desired outcome. 

The non-random nature of mRNA sequences has long been appreciated, with studies of randomized and shuffled genomes and mRNAs showing selection for a variety of features, e.g. the amino acid composition of proteins (54), mRNA secondary structure (55) (although this has been contested (56)) and synonymous codon choice across organisms (42,43) and within transcripts coding for genes with differing functions (57–59). Non-random preferences are also present in the use of codon pairs across genomes (60), potentially due to the large differences that are observed experimentally in their decoding speeds due to the specific codons found up and downstream––referred to ‘codon context’ (44). Moreover, many of these biases are not uniform across mRNAs, but localized to specific regions that influence the correct folding of the cognate protein, facilitate translation initiation due to reduced secondary structure at the start of a transcript (30,59), have correlated ordering of synonymous codons to ensure efficient recycling of tRNAs (61) and pause ribosomes through the formation of strong secondary structures to aid in the accurate decoding of codons at functionally critical points (62). 

_**3030** Nucleic Acids Research, 2015, Vol. 43, No. 6_ 

Our results highlight that the separated analysis of the impact of factors that alter translational speed, can miss potentially important relationships that are maintained between several factors at once. The ability for tRNA abundance and local mRNA secondary structure to trade-off their detrimental and beneficial influences on elongation rate means that their individual role cannot be disentangled. Only when viewed in the context of the entire process and with an understanding of their potential individual effects can we deliver valid interpretations of the data. For this reason, our results may help to resolve a puzzling finding from a genome-wide study of translation rate in _E. coli_ , where studying the effect of many different modulators of translational speed in isolation showed only amino acid charge of the translated codon as having a measurable effect on translational speed (26). Furthermore, the connection we find suggests that many of the isolated relationships between factors such as secondary structure or synonymous codon choice and the non-random biases embedded within mRNA sequences, may be strengthened when considered in unison. For example, the role of these combined aspects on pausing sites for co-translational folding has yet to be analyzed, with our results suggesting that a pause may be better characterized by a combined negative effect on translational speed, not only their individual contribution. 

Related to this, our work may also offer some insight into results from recent efforts in synthetic biology to perform large-scale synonymous re-coding of genomes. Lajoie _et al._ showed that it was possible to extensively recode using synonymous codons, 42 highly expressed genes in _E. coli_ (63). Although reduced fitness (growth) was generally observed, the cells often remained viable. However, there were several cases in which specific synonymous codon substitutions had a significant impact, resulting in unpredictable responses. The relationship we have presented here may help to explain these complex failure modes as mRNA secondary structure and tRNA abundance can act either synergistically or antagonistically. For example, high secondary structure coupled with low tRNA abundance could lead to amplified pausing of ribosomes. For highly expressed genes this could lead to a severe sequestering of ribosomes that in extreme conditions could hinder the expression of other endogenous genes required for maintenance and growth. Validation of this hypothesis will be the focus of future work. 

Optimization of gene sequences is important for improving the yield of protein products. To date most methods have relied on optimization of global transcript features such as reduced secondary structure across the entire transcript or optimal codon selection (13,14,36,43). However, such approaches often fail highlighting the need to address the coordinated impact of different factors on translation speed to improve expression. More recently, attempts have been made to model the translational process in greater detail, accounting for the influence of local effects along a transcript (50). However, these are still often limited to focusing on a single determinant of translational speed such as tRNA abundance or ordering constraints on the synonymous codons used (61). Our work suggests a potential extension to these models such that optimization is performed based on the influences of two factors with the aim of smoothing the overall translation rate, not maximizing 

it. Moreover, it provides a rational and universal tool for tuning expression of genes where certain secondary structures in the mRNA are unavoidable due to constraints on the amino acid sequence. 

Although under normal conditions concentrations of charged tRNAs remain fairly constant, it has been shown experimentally that tRNA abundance can vary for differing growth rates (64) and amino acid starvation conditions (65). It is thought that such changes in availability may play a role in maintaining efficient protein synthesis by matching the varying demands placed on particular tRNA pools due to fluctuations in transcript levels (66) or by enabling a tuning of gene expression based on their functional role during a stress response (7,57,58). Furthermore, there is growing evidence that the dynamic modification of tRNAs can also impact translation elongation speed of cognate codons to efficiently tune their dynamics or potentially be the cause of disease (67). Although such regulation of translation was outside the scope of this study, it provides an interesting future direction. 

In summary, this study provides the first evidence of a strong synergistic link between separate factors influencing translation in prokaryotic and eukaryotic organisms. This suggests that tRNA abundance and mRNA secondary structure together impose an important constraint on codon choice in many organisms. As our knowledge of how such mechanisms influence translation develops, piecing together how these are integrated to control various aspects of this process will form an integral part in fully understanding how cells use such modulators to refine their proteomes and will offer new methods for optimizing protein expression. 

## **SUPPLEMENTARY DATA** 

Supplementary Data are available at NAR Online. 

## **ACKNOWLEDGEMENTS** 

We thank the BioIT group at the DSM Biotechnology Center in Delft and the Ignatova lab at the University of Potsdam for their help and insightful discussions during this work. We specifically thank Alexander Leow (University of Potsdam) and Celine Sin (MPI-MP, Potsdam) for advice regarding analysis methods and Sibylle Wohlgemuth (ETH Z¨urich) for assistance developing the translational speed profiling tools. 

## **FUNDING** 

European Commission funded Marie-Curie Actions Initial Training Network for Integrated Cellular Homeostasis (NICHE) project 289384. Funding for open access charge: DSM. 

_Conflict of interest statement._ None declared. 

## **REFERENCES** 

1. Pedersen,S. (1984) Escherichia coli ribosomes translate _in vivo_ with variable rate. _EMBO J._ , **3** , 2895–2898. 

2. Salis,H.M., Mirsky,E.A. and Voigt,C.A. (2009) Automated design of synthetic ribosome binding sites to control protein expression. _Nat. Biotechnol._ , **27** , 946–950. 

_Nucleic Acids Research, 2015, Vol. 43, No. 6_ _**3031**_ 

3. Kudla,G., Murray,A.W., Tollervey,D. and Plotkin,J.B. (2009) 

- Coding-sequence determinants of gene expression in _Escherichia coli_ . _Science_ , **324** , 255–258. 

4. Zhang,G., Hubalewska,M. and Ignatova,Z. (2009) Transient ribosomal attenuation coordinates protein synthesis and co-translational folding. _Nat. Struct. Mol. Biol._ , **16** , 274–280. 

5. Fedyunin,I., Lehnhardt,L., B¨ohmer,N., Kaufmann,P., Zhang,G. and Ignatova,Z. (2012) tRNA concentration fine tunes protein solubility. _FEBS Lett._ , **586** , 3336–3340. 

6. Rosano,G.L. and Ceccarelli,E.A. (2009) Rare codon content affects the solubility of recombinant proteins in a codon bias-adjusted _Escherichia coli_ strain. _Microb. Cell Fact._ , **8** , 41. 

7. Wohlgemuth,S.E., Gorochowski,T.E. and Roubos,J.A. (2013) Translational sensitivity of the _Escherichia coli_ genome to fluctuating tRNA availability. _Nucleic Acids Res._ , **41** , 8021–8033. 

8. Varenne,S., Buc,J., Lloubes,R. and Lazdunski,C. (1984) Translation is a non-uniform process. Effect of tRNA availability on the rate of elongation of nascent polypeptide chains. _J. Mol. Biol._ , **180** , 549–576. 

9. Sorensen,M.A., Kurland,C.G. and Pedersen,S. (1989) Codon usage determines translation rate in _Escherichia coli_ . _J. Mol. Biol._ , **207** , 365–377. 

10. Pavon-Eternod,M., Gomes,S., Geslain,R., Dai,Q., Rosner,M.R. and Pan,T. (2009) tRNA over-expression in breast cancer and functional consequences. _Nucleic Acids Res._ , **37** , 7268–7280. 

11. Plotkin,J.B. and Kudla,G. (2011) Synonymous but not the same: the causes and consequences of codon bias. _Nat. Rev. Genet._ , **12** , 32–42. 

12. Sauna,Z.E. and Kimchi-Sarfaty,C. (2011) Understanding the contribution of synonymous mutations to human disease. _Nat. Rev. Genet._ , **12** , 683–691. 

13. Zhou,Z., Schnake,P., Xiao,L. and Lal,A.A. (2004) Enhanced expression of a recombinant malaria candidate vaccine in _Escherichia coli_ by codon optimization. _Protein Expr. Purif._ , **34** , 87–94. 

14. Burgess-Browna,N.A., Sharmab,S., Sobotta,F., Loenarza,C., Oppermanna,U. and Gileadi,O. (2008) Codon optimization can improve expression of human genes in _Escherichia coli_ : A multi-gene study. _Protein Expr. Purif._ , **59** , 94–201. 

15. Wohlgemuth,I., Pohl,C., Mittelstaet,J., Konevega,A.L. and Rodnina,M.V. (2011) Evolutionary optimization of speed and accuracy of decoding on the ribosome. _Philos. Trans. R. Soc. Lond. B Biol. Sci._ , **366** , 2979–2986. 

16. Gardin,J., Yeasmin,R., Yurovsky,A., Cai,Y., Skiena,S. and Futcher,B. (2014) Measurement of average decoding rates of the 61 sense codons _in vivo_ . _Elife_ , **3** , e03735. 

17. Pavlov,M.Y., Watts,R.E., Tan,Z., Cornish,V.W., Ehrenberg,M. and Forster,A.C. (2009) Slow peptide bond formation by proline and other N-alkylamino acids in translation. _Proc. Natl. Acad. Sci. U.S.A._ , **106** , 50–54. 

18. Pop,C., Rouskin,S., Ingolia,N.T., Han,L., Phizicky,E.M., Weissman,J.S. and Koller,D. (2014) Causal signals between codon bias, mRNA structure, and the efficiency of translation and elongation. _Mol. Syst. Biol._ , **10** , 770. 

19. Ikemura,T. (1985) Codon usage and tRNA content in unicellular and multicellular organisms. _Mol. Biol. Evol._ , **2** , 13–34. 

20. Dana,A. and Tuller,T. (2014) The effect of tRNA levels on decoding times of mRNA codons. _Nucleic Acids Res._ , **42** , 9171–9181. 

21. Zhang,G. and Ignatova,Z. (2009) Generic algorithm to predict the speed of translational elongation: implications for protein biogenesis. _PLoS One_ , **4** , e5036. 

22. Li,G.-W., Oh,E. and Weissman,J.S. (2012) The anti-Shine-Dalgarno sequence drives translational pausing and codon choice in bacteria. _Nature_ , **484** , 538–541. 

23. Wen,J.-D., Lancaster,L., Hodges,C., Zeri,A.-C., Yoshimura,S.H., Noller,H.F., Bustamante,C. and Tinoco,I. (2008) Following translation by single ribosomes one codon at a time. _Nature_ , **452** , 598–603. 

24. Chen,C., Zhang,H., Broitman,S.L., Reiche,M., Farrell,I., Cooperman,B.S. and Goldman,Y.E. (2013) Dynamics of translation by single ribosomes through mRNA secondary structures. _Nat. Struct. Mol. Biol._ , **20** , 582–588. 

25. Mao,Y., Liu,H., Liu,Y. and Shiheng,T. (2014) Deciphering the rules by which dynamics of mRNA secondary structure affect translation efficiency in _Saccharomyces cerevisiae_ . _Nucleic Acids Res._ , **42** , 4813–4822. 

26. Charneski,C.A. and Hurst,L.D. (2013) Positively charged residues are the major determinants of ribosomal velocity. _PLoS Biol._ , **11** , e1001508. 

27. Rouskin,S., Zubradt,M., Washietl,S., Kellis,M. and Weissman,J.S. (2014) Genome-wide probing of RNA structure reveals active unfolding of mRNA structures _in vivo_ . _Nature_ , **505** , 701–705. 

28. Ingolia,N.T., Ghaemmaghami,S., Newman,R.S. and Weissman,J.S. (2009) Genome-wide analysis _in vivo_ of translation with nucleotide resolution using ribosome profiling. _Science_ , **324** , 218–223. 

29. Tuller,T., Carmi,A., Vestsigian,K., Navon,S., Dorfan,Y., Zaborske,J., Pan,T., Dahan,O., Furman,I. and Pilpel,Y. (2010) An evolutionarily conserved mechanism for controlling the efficiency of protein translation. _Cell_ , **141** , 344–354. 

30. Bentele,K., Saffert,P., Rauscher,R., Ignatova,Z. and Bl¨uthgen,N. (2013) Efficient translation initiation dictates codon usage at gene start. _Mol. Syst. Biol._ , **9** , 675. 

31. Puigb`o,P., Romeu,A. and Garcia-Vallv´e,S. (2008) HEG-DB: a database of predicted highly expressed genes in prokaryotic complete genomes under translational selection. _Nucleic Acids Res._ , **36** , D524–D527. 

32. Kertesz,M., Wan,Y., Mazor,E., Rinn,J.L., Nutter,R.C., Chang,H.Y. and Segal,E. (2010) Genome-wide measurement of RNA secondary structure in yeast. _Nature_ , **467** , 103–107. 

33. Gruber,A.R., Lorenz,R., Bernhart,S.H., Neub¨ock,R. and Hofacker,I.L. (2008) The Vienna RNA Websuite. _Nucleic Acids Res._ , **36** , W70–W74. 

34. Reuveni,S., Meilijson,I., Kupiec,M., Ruppin,E. and Tuller,T. (2011) Genome-scale analysis of translation elongation with a ribosome flow model. _PLoS Comput. Biol._ , **7** , e1002127. 

35. Carbon,S., Ireland,A., Mungall,C.J., Shu,S.Q., Marshall,B., Lewis,S. and the AmiGO Hub and the Web Presence Working Group (2009) AmiGO: online access to ontology and annotation data. _Bioinformatics_ , **25** , 288–289. 

36. Welch,M., Govindarajan,S., Ness,J.E., Villalobos,A., Gurney,A., Minshull,J. and Gustafsson,C. (2009) Design parameters to control synthetic gene expression in _Escherichia coli_ . _PLoS One_ , **4** , e7002. 

37. Ding,Y., Tang,Y., Kwok,C.T., Zhang,Y., Bevilacqua,P.C. and Assmann,S.M. (2014) _In vivo_ genome-wide profiling of RNA secondary structure reveals novel regulatory features. _Nature_ , **505** , 696–700. 

38. Zhang,G. and Ignatova,Z. (2011) Folding at the birth of the nascent chain: coordinating translation with co-translational folding. _Curr. Opin. Struct. Biol._ , **21** , 25–31. 

39. Pechmann,S., Chartron,J.W. and Frydman,J. (2014) Local slowdown of translation by nonoptimal codons promotes nascent-chain recognition by SRP _in vivo_ . _Nat. Struct. Mol. Biol._ , **21** , 1100–1105. 

40. Jackman,J.E. and Alfonzo,J.D. (2013) Transfer RNA modifications: nature’s combinatorial chemistry playground. _Wiley Interdiscip. Rev. RNA_ , **4** , 35–48. 

41. Guimaraes,J.C., Rocha,M. and Arkin,A.P. (2014) Transcript level and sequence determinants of protein abundance and noise in _Escherichia coli_ . _Nucleic Acids Res._ , **42** , 4791–4799. 

42. Sharp,P.M. and Li,W.H. (1987) The Codon Adaptation Index––a measure of directional synonymous codon usage bias, and its potential applications. _Nucleic Acids Res._ , **15** , 1281–1295. 

43. Carbone,A., Zinovyev,A. and K´ep`es,F. (2003) Codon adaptation index as a measure of dominating codon bias. _Bioinformatics_ , **19** , 2005–2015. 

44. Chevance,F.F.V., Guyon,S.L. and Hughes,K.T. (2014) The effects of codon context on _in vivo_ translation speed. _PLoS Genet._ , **10** , e1004392. 

45. Zhang,G., Fedyunin,I., Miekley,O., Valleriani,A., Moura,A. and Ignatova,Z. (2010) Global and local depletion of ternary complex limits translational elongation. _Nucleic Acids Res._ , **38** , 4778–4787. 

46. Johansson,M., Ieong,K.W., Trobro,S., Strazewski,P., Aqvist,J.,[˚] Pavlov,M.Y. and Ehrenberg,M. (2011) pH-sensitivity of the ribosomal peptidyl transfer reaction dependent on the identity of the A-site aminoacyl-tRNA. _Proc. Natl. Acad. Sci. U.S.A._ , **108** , 79–84. 

47. Karzai,A.W., Roche,E.D. and Sauer,R.T. (2000) The SsrASmpB system for protein tagging, directed degradation and ribosome rescue. _Nat. Struct. Mol. Biol._ , **7** , 449–455. 

48. Moore,S.D. and Sauer,R.T. (2005) Ribosome rescue: tmRNA tagging activity and capacity in _Escherichia coli_ . _Mol. Microbiol._ , **58** , 456–466. 

_**3032** Nucleic Acids Research, 2015, Vol. 43, No. 6_ 

49. Buchan,J.R. and Stansfield,I. (2007) Halting a cellular production line: responses to ribosomal pausing during translation. _Biol. Cell_ , **99** , 475–487. 

50. Racle,J., Overney,J. and Hatzimanikatis,V. (2012) A computational framework for the design of optimal protein synthesis. _Biotechnol. Bioeng._ , **109** , 2127–2133. 

51. Edri,S. and Tuller,T. (2014) Quantifying the effect of ribosomal density on mRNA stability. _PLoS One_ , **9** , e102308. 

52. Pedersen,M., Nissen,S., Mitarai,N., Svenningsen,S.L., Sneppen,K. and Pedersen,S. (2011) The functional half-life of an mRNA depends on the ribosome spacing in an early coding region. _J. Mol. Biol._ , **407** , 35–44. 

53. Deneke,C., Lipowsky,R. and Valleriani,A. (2013) Effect of ribosome shielding on mRNA stability. _Phys. Biol._ , **10** , 046008. 

54. Singer,G.A.C. and Hickey,D.A. (2000) Nucleotide bias causes a genome wide bias in the amino acid composition of proteins. _Mol. Biol. Evol._ , **17** , 1581–1588. 

55. Seffens,W. and Digby,D. (1999) mRNAs have greater negative folding free energies than shuffled or codon choice randomized sequences. _Nucleic Acids Res._ , **27** , 1578–1584. 

56. Workman,C. and Krogh,C. (1999) No evidence that mRNAs have lower folding free energies than random sequences with the same dinucleotide distribution. _Nucleic Acids Res._ , **27** , 4816–4822. 

57. Ciandrini,L., Stansfield,I. and Romano,M.C. (2013) Ribosome traffic on mRNAs maps to gene ontology: genome-wide quantification of translation initiation rates and polysome size regulation. _PLoS Comput. Biol._ , **9** , e1002866. 

58. Najafabadi,H.S., Goodarzi,H. and Salavati,R. (2009) Universal function-specificity of codon usage. _Nucleic Acids Res._ , **37** , 7014–7023. 

59. Karlin,S., Mr´azek,J. and Campbell,A.M. (1998) Codon usages in different gene classes of the _Escherichia coli_ genome. _Mol. Microbiol._ , **29** , 1341–1355. 

60. Moura,G.R., Pinheiro,M., Freitas,A., Oliveira,J.L., Frommlet,J.C., Carreto,L., Soares,A.R., Bezerra,A.R. and Santos,M.A.S. (2011) Species-specific codon context rules unveil non-neutrality effects of synonymous mutations. _PLoS One_ , **6** , e26817. 

61. Cannarozzi,G., Schraudolph,N.N., Faty,M., von Rohr,P., Friberg,M.T., Roth,A.C., Gonnet,P., Gonnet,G. and Barral,Y. (2010) A role for codon order in translation dynamics. _Cell_ , **141** , 355–367. 

62. Yang,J.-R., Chen,X. and Zhang,J. (2014) Codon-by-codon modulation of translational speed and accuracy via mRNA folding. _PLoS Biol._ , **12** , e1001910. 

63. Lajoie,M.J., Kosuri,S., Mosberg,J.A., Gregg,C.J., Zhang,D. and Church,G.M. (2013) Probing the limits of genetic recoding in essential genes. _Science_ , **342** , 361–363. 

64. Dong,H., Nilsson,L. and Kurland,G.C. (1996) Co-variation of tRNA abundance and codon usage in _Escherichia coli_ at different growth rates. _J. Mol. Biol._ , **260** , 649–663. 

65. Dittmar,K.A., Sorensen,M.A., Elf,J., Ehrenberg,M. and Pan,T. (2005) Selective charging of tRNA isoacceptors induced by amino-acid starvation. _EMBO Rep._ , **6** , 151–157. 

66. Gingold,H., Dahan,O. and Pilpel,Y. (2012) Dynamic changes in translational efficiency are deduced from codon usage of the transcriptome. _Nucleic Acids Res._ , **40** , 10053–10063. 

67. Kirchner,S. and Ignatova,Z. (2015) Emerging roles of tRNA in adaptive translation, signalling dynamics and disease. _Nat. Rev. Genet._ , **16** , 98–112. 

