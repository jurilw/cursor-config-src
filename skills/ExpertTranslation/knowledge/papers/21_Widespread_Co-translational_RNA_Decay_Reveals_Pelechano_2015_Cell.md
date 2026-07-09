Article 

## Widespread Co-translational RNA Decay Reveals Ribosome Dynamics 

## Graphical Abstract 

**==> picture [286 x 287] intentionally omitted <==**

## Authors 

Vicent Pelechano, Wu Wei, Lars M. Steinmetz 

## Correspondence 

larsms@embl.de 

## In Brief 

Co-translational mRNA decay is widespread and produces an in vivo ribosomal footprint that can be used to obtain a drug-free measurement of ribosome dynamics and identify new codon-specific ribosomal pausing sites. 

## Highlights 

- d Co-translational RNA degradation produces an in vivo ribosomal footprint 

## Accession Numbers 

GSE63120 

- d Profiling mRNA degradation provides a measurement of ribosome dynamics 

- d Oxidative stress causes tRNA-specific translation pausing sites dependent on RNY1 

**==> picture [20 x 20] intentionally omitted <==**

Pelechano et al., 2015, Cell 161, 1400–1412 June 4, 2015 ª2015 Elsevier Inc. http://dx.doi.org/10.1016/j.cell.2015.05.008 

Article 

**==> picture [60 x 60] intentionally omitted <==**

## Widespread Co-translational RNA Decay Reveals Ribosome Dynamics 

Vicent Pelechano,[1][,][4] Wu Wei,[2][,][3][,][4] and Lars M. Steinmetz[1][,][2][,][3][,] * 

1European Molecular Biology Laboratory (EMBL), Genome Biology Unit, 69117 Heidelberg, Germany 

2Stanford Genome Technology Center, Stanford University, Palo Alto, CA 94304, USA 

3Department of Genetics, School of Medicine, Stanford University, Stanford, CA 94305, USA 4 

*Correspondence: larsms@embl.de http://dx.doi.org/10.1016/j.cell.2015.05.008 

## SUMMARY 

It is generally assumed that mRNAs undergoing translation are protected from decay. Here, we show that mRNAs are, in fact, co-translationally degraded. This is a widespread and conserved process affecting most genes, where 5[0] –3[0] transcript degradation follows the last translating ribosome, producing an in vivo ribosomal footprint. By sequencing the ends of 5[0] phosphorylated mRNA degradation intermediates, we obtain a genomewide drug-free measurement of ribosome dynamics. We identify general translation termination pauses in both normal and stress conditions. In addition, we describe novel codon-specific ribosomal pausing sites in response to oxidative stress that are dependent on the RNase Rny1. Our approach is simple and straightforward and does not require the use of translational inhibitors or in vitro RNA footprinting that can alter ribosome protection patterns. 

## INTRODUCTION 

For cells to change gene expression and adapt to new conditions, mRNAs need to be secluded from the translating pool or degraded through decay pathways. It is believed that mRNAs undergoing translation are protected from decay; recent evidence has shown, however, that the interplay between mRNA degradation and translation is likely more complex (Roy and Jacobson, 2013). Multiple lines of evidence suggest that elongating ribosomes limit mRNA decapping, a crucial first step in their degradation (Parker, 2012). In contrast, recent evidence from a handful of Saccharomyces cerevisiae mRNAs has shown that they can be decapped and undergo 5[0] –3[0] exonucleolytic decay while associated with ribosomes (Hu et al., 2009). To date, it remains unclear whether this constitutes co-translational degradation and what its genome-wide implications would be. 

The removal of mRNAs from the translating pool can either be transient, through sequestration in P-bodies or stress granules, or permanent, through degradation (Decker and Parker, 2012). Two general cytoplasmic mRNA degradation pathways exist: degradation of mRNA molecules from the 5[0] end by 5[0] –3[0] exonucleolytic decay (Hsu and Stevens, 1993; Muhlrad et al., 1994) 

and from the 3[0] end by 3[0] –5[0] exonucleolytic decay (Anderson and Parker, 1998). In addition, there are multiple specialized RNA degradation pathways for the elimination of faulty mRNAs, such as nonsense-mediated decay, no-go decay (endonucleolytic RNA cleavage), and non-stop decay (reviewed in Parker, 2012; Roy and Jacobson, 2013). Under normal conditions, shortening of the poly(A) tail, followed by decapping and subsequent 5[0] –3[0] exonucleolytic decay mediated by exonucleases like Xrn1, is the predominant mRNA degradation pathway (Parker, 2012). This sequence of steps gives rise to transient 5[0] monophosphorylated (P) mRNA degradation intermediates with a shortened but present poly(A) tail. These RNAs, which we refer to here as 5[0] P mRNA degradation intermediates, can be readily isolated from cells and analyzed to measure RNA decay activity in vivo. Here, we systematically analyzed all polyadenylated RNAs, each bearing different 5[0] ends, to obtain a characterization of RNA decay. 

Most poly(A) RNAs in cells had been assumed to be capped and to function as templates for translation. There are, however, other forms of RNA in cells that could be associated with ribosomes. Four populations of polyadenylated RNAs exist with different 5[0] ends: capped, triphosphorylated, monophosphorylated (5[0] P), and hydroxylated (5[0] OH). Triphosphorylated RNAs have not yet been subjected to a capping reaction; 5[0] P mRNAs are products of exo- or endo-nucleolytic cleavage, while 5[0] OH mRNAs arise mainly from chemical cleavage. All of these classes have been assumed to be absent or of extremely low abundance in cells, although genome-wide characterization of degradation intermediates has been largely lacking. Previous characterizations of RNA degradation focused on identifying mRNA endonucleolytic cleavage sites using mutants with defective 5[0] –3[0] RNA degradation in plants (Addo-Quaye et al., 2008; German et al., 2008; Gregory et al., 2008) and yeast (Harigaya and Parker, 2012). In addition, it had been assumed that 5[0] P mRNA degradation products that are present in wild-type samples arise from a random degradation process from which no biological information can be extracted. 

In comparison to decay, our understanding of translation is more advanced due to numerous studies of ribosomal occupancy on mRNAs. Genome-wide approaches, such as polyribosome fractionation followed by analysis of ribosome-bound mRNAs using microarrays (Arava et al., 2003) or sequencing (Ingolia et al., 2009), have yielded immense insights. Ribosome profiling (Ingolia et al., 2009), a method in which polyribosomes are purified and subjected to in vitro RNA digestion and 

**==> picture [20 x 20] intentionally omitted <==**

1400 Cell 161, 1400–1412, June 4, 2015 ª2015 Elsevier Inc. 

**==> picture [60 x 60] intentionally omitted <==**

high-throughput sequencing, has revealed ribosomal footprints genome-wide. This method has been applied from bacteria to humans to study stress response (Gerashchenko et al., 2012), cellular differentiation (Brar et al., 2012; Ingolia et al., 2011), and details of the translation process itself, such as ribosomal pausing (Li et al., 2012) and the rescue of stalled ribosomes (Guydosh and Green, 2014). Despite its potential to measure subcodon resolution ribosome protection, in vitro sample-processing steps limit its ability to accurately reveal in vivo dynamics of ribosomes. Translation inhibitors, such as cycloheximide (CHX), are utilized to arrest ribosomes and to freeze them in their positions during the extensive in vitro sample processing steps (e.g., RNA extraction, sucrose fractionation, and RNase I footprinting) (Ingolia et al., 2012). In the case of yeast, ribosome profiling has been attempted without the use of an inhibitor; but this does not solve the problems caused by in vitro handling, and ribosomes can also run off the mRNA if no inhibitor is present to freeze them in place (Lareau et al., 2014). For these reasons, rapid and complementary approaches to infer ribosome dynamics in vivo would be valuable. 

Here, to study mRNA turnover genome-wide, we developed 5[0] P sequencing (5PSeq), which identifies 5[0] P molecules that are a product of enzymatic decay in cells. This method turned out to also be effective for measuring ribosomal dynamics. By investigating the frequency distribution of 5[0] P positions of mRNA degradation intermediates in vivo, we discovered a characteristic three-nucleotide (3-nt) periodicity pattern in the coding region. Through extensive experimental testing, we show that this pattern is caused by general 5[0] –3[0] mRNA co-translational decay. We infer that the exonuclease XRN1 follows the last translating ribosome, producing a progressive in vivo footprint of its 5[0] position. By studying translation regulation in budding yeast upon oxidative stress, we reveal novel tRNA-specific ribosomal pause sites and delayed translational termination. Thus, our 5PSeq approach provides a rapid and complementary method to measure ribosome dynamics in vivo, avoiding artifacts caused by translation inhibitors. Finally, by applying it to Schizosaccharomyces pombe, we demonstrate that co-translational decay is conserved, and that our method can be generally applied to any RNA sample, including those previously isolated. 

## RESULTS 

## Quantifying mRNA Degradation Intermediates 

We identified transcripts that belong to three populations of polyadenylated RNAs in S. cerevisiae cells with different 5[0] ends: capped, 5[0] P, or 5[0] OH (Figure S1A). To characterize these RNAs, we selectively captured polyadenylated RNAs using oligo-dT reverse transcription coupled with modifications of oligo-capping (Pelechano et al., 2013, 2014). Specifically, (1) we identified 5[0] cap molecules by first dephosphorylating all 5[0] P degradation intermediates using calf intestinal phosphatase (CIP), rendering them unable to ligate in subsequent steps, followed by treatment with tobacco acid pyrophosphatase (TAP) to remove the cap. In this approach, only previously capped molecules present a 5[0] P that can undergo single-stranded RNA ligation (Figure 1A). (2) Separately, 5[0] P molecules were identified by directly performing an RNA ligation step. (3) To iden- 

tify the composite of both populations (5[0] cap and 5[0] P), the CIP treatment was omitted, and after TAP treatment, both previously 5[0] cap and 5[0] P molecules were subjected to ligation (Figures 1A and S1B). We also attempted to profile 5[0] OH mRNA molecules, which are chemical cleavage products, by treatment with a 5[0] P-specific 5[0] –3[0] exonuclease, followed by the phosphorylation of the remaining 5[0] OH molecules (Figure S1B). Due to the low abundance of such products in cells, 5[0] OH mRNA molecules were not detectable in our samples. 

In comparison to the composite of the 5[0] P and 5[0] cap populations, we estimated that 5[0] P degradation intermediates represent �12.4% of the cellular polyadenylated mRNA population. The ends of the 5[0] P mRNA molecules were heterogeneously and reproducibly distributed along gene bodies (Figures 1B and S1). To our surprise, although the distribution appeared random in the 5[0] and 3[0] UTRs, it was periodic within coding regions, with a clear 3- nt periodicity (Figures 1C and 1D). This immediately suggested that the translation process could be implicated. 

## The Frequency Distribution of 5[0] P mRNA Ends Implicates Translation 

To characterize this pattern further, we performed metagene analysis with respect to the open reading frames (ORFs). When aligning the 5[0] P reads based on the stop codons of all ORFs, we observed clear 3-nt periodicity, with a large accumulation 17 nt upstream of the stop codon (Figures 1D and 2A). To rule out that this pattern was due to any underlying RNA sequence bias, we performed control experiments in which randomly fragmented RNA samples were re-phosphorylated and subjected to 5PSeq (Figure S1B). As expected, no periodic, 3-nt pattern was observed in these controls (Figure 2A). Thus, sequence context does not explain the observed pattern. It is known that a ribosome occupies a 28- to 29-nt footprint on the mRNA, of which the 5[0] end position lies 15–16 nt upstream of the A site (Ingolia et al., 2009; Lareau et al., 2014). Therefore, the 17-nt peak upstream of the stop codon corresponds roughly to the size of the footprint that a ribosome occupies on the RNA when terminating translation at the stop codon (Ingolia et al., 2011). Therefore, we investigated whether ribosomes paused at the stop codon could be protecting mRNAs undergoing degradation and lead to the accumulation of 5[0] P mRNA degradation intermediates. 

One possibility is that the detected mRNA degradation intermediates originate from 5[0] –3[0] mRNA decay (Parker, 2012; Stevens and Maupin, 1987) that occurs co-translationally. The prevalence of the 3-nt periodicity pattern suggests that co-translational degradation could be a general process affecting much of the transcriptome. In this model, the mRNA degradation machinery (putatively, the 5[0] –3[0] exonuclease, Xrn1) could closely follow the last ribosome, producing a single-nucleotide-resolution in vivo footprint. We reasoned that this footprint could potentially provide information about ribosome dynamics and the translation status of the cell. To investigate the potential causative role of ribosomes in shaping 5[0] P degradation intermediates, we dissected the abundance and frequency distribution of 5[0] P molecules in multiple conditions, where the presence and position of both the ribosome and the 5[0] –3[0] exonucleolytic machineries have been perturbed. 

Cell 161, 1400–1412, June 4, 2015 ª2015 Elsevier Inc. 1401 

**==> picture [60 x 60] intentionally omitted <==**

**==> picture [419 x 309] intentionally omitted <==**

**----- Start of picture text -----**<br>
A<br>B<br>C D<br>**----- End of picture text -----**<br>


**==> picture [193 x 147] intentionally omitted <==**

**==> picture [6 x 6] intentionally omitted <==**

**==> picture [37 x 28] intentionally omitted <==**

**==> picture [136 x 5] intentionally omitted <==**

Figure 1. Genome-wide Distribution of 5[0] P Degradation Intermediates 

(A) Schematic diagram of 5[0] -specific sequencing methods that capture capped molecules, 5[0] P, or the composite of both populations. In the case of 5PSeq, only 5[0] P RNA (in green) is able to ligate to a DNA/RNA oligo containing a molecular bar code (in orange). 

(B) Genome tracks of 5[0] ends of capped (black), 5[0] P (red), or a composite of both capped and 5[0] P RNA molecules (blue). Coverage is expressed in reads per million (rpm); biological replicates are shown. 

(C) Discrete Fourier transformation of average 5PSeq reads across the ORF, 5[0] UTR, or 3[0] UTR. 

- (D) Histogram of 5PSeq reads at each nucleotide position surrounding the stop codon. The protected frame is highlighted in dark green. 

## Ribosome Occupancy Conditions 5[0] Ends of Degradation Intermediates 

To assess whether the observed pattern is due to in vivo ribosomal footprinting involving 5[0] –3[0] degradation, we performed 5PSeq in a strain in which the cytoplasmic 5[0] –3[0] RNA exonuclease Xrn1 is deleted. The 3-nt pattern is completely absent in an xrn1D strain, and there is a clear accumulation of 5[0] P mol- 

ecules mapping to the transcription start site at both the metagene and single-gene levels, resembling the distribution of 5[0] cap molecules (Figures 2A–2C and S2A). Thus, in the absence of Xrn1, mRNAs can be decapped but not trimmed; therefore, they do not produce an in vivo ribosomal footprint. 

We also inhibited ribosome elongation with CHX. As expected, a 5-min treatment with CHX increased the observed 

1402 Cell 161, 1400–1412, June 4, 2015 ª2015 Elsevier Inc. 

**==> picture [60 x 60] intentionally omitted <==**

3-nt periodicity pattern in the ribosome-protected frame (i.e., comparing 5[0] P reads in frame 1 with respect to frame 0 and 2; Figures 2B and 2D), as well as the amount of obtained 5PSeq library products. These data are consistent with CHX arresting translation elongation, blocking access of the 5[0] –3[0] RNA exonuclease, and increasing the accumulation of 5[0] –3[0] RNA co-translational degradation intermediates. 

To confirm that our 5PSeq-measured degradation intermediates are bound by ribosomes, we carried out polyribosomal sucrose fractionation and extracted both polysome and monosome fractions. We extracted RNA from these two ribosomebound fractions and applied 5PSeq to each. A clear 3-nt periodicity pattern was visible in these samples (Figures 2B and S2B). The observed peak profiles were very similar to the ones obtained from RNA extracted from whole cells after CHX treatment, which is required for polyribosomal sucrose fractionation (Figure 2D). These data confirm that 5PSeq-measured degradation intermediates are bound by ribosomes. 

Since our 5PSeq approach involved the enrichment of polyadenylated mRNA degradation intermediates, we assessed whether the subpopulation of degradation intermediates with at least partially remaining poly(A) tails after mRNA deadenylation was the only one preferentially co-translationally degraded. Thus, we repeated the same experiment, but performing an rRNA removal step instead of the poly(A) enrichment step, and obtained comparable results, reproducing a 3-nt periodicity pattern that was increased by CHX treatment (Figure S2C). Taking all this into account, the data suggest that a substantial fraction of the detected 5[0] P mRNA degradation intermediates, whether polyadenylated or not, originate from general co-translational 5[0] –3[0] mRNA degradation. 

CHX does not inhibit translation initiation or termination, and even in the case of translation elongation, it allows one complete translocation cycle before blocking the ribosome by binding to its E-site (Pestova and Hellen, 2003; SchneiderPoetsch et al., 2010). Thus, even if a ribosome pauses at the stop codon in vivo, treatment with CHX would not prevent the ribosome from running off the mRNA in vitro. Consequently, treatment with CHX reduces the 5PSeq peak 17 nt upstream of the stop codon both in our 5PSeq (Figures 2D and S2C) and in ribosome-profiling experiments (Gerashchenko et al., 2012) (Figure S2D). Notably, when ribosome profiling was attempted in the absence of CHX in mouse cells, the peak upstream of the stop codon was observed, suggesting that CHX treatment causes its disappearance (Ingolia et al., 2011). However, in recent yeast ribosome-profiling data without CHX addition (Guydosh and Green, 2014; Lareau et al., 2014), this peak was not seen, possibly due to differences during the in vitro sample-processing steps. 

We then analyzed the patterns surrounding the start codon. We observed a clear 3-nt pattern near the start codon after CHX treatment. However, when studying the protection pattern surrounding the start codon in a drug-free environment, we observed a very weak 3-nt periodicity pattern (Figures 2D and S2E). Instead, a distinct 3-nt pattern emerged only gradually over the course of �300 nt downstream from the start codon (blue line in Figures 2E, 2F, and S2G). This is likely because decapping is rate limiting and thus makes it difficult for the 

exonuclease to catch up with the ribosome near the translation start site. Consistent with this interpretation, when translation elongation is limited after oxidative stress or treatment with the histidine biosynthesis inhibitor 3-amino-1,2,4-triazole (3-AT) (discussed later), the 3-nt pattern emerges closer to the start codon (Figure 2E). This effect is more pronounced after CHX treatment, which completely blocks translation elongation, producing a pattern around the translation start codon almost identical to the one observed during ribosome profiling (Figures 2D and S2D). This suggests that the typical ribosome accumulation pattern observed in ribosome profiling around the start codon, both at the metagene (Figure 2D) and individual gene levels (Figure 2C), is mainly a secondary effect of the drug. These results are in agreement with the known ability of CHX to cause accumulation of ribosomes over the first few codons of an ORF. This is due to the inhibition of translation elongation by the drug in the presence of continuing initiation of new ribosomes onto the mRNA (Gerashchenko and Gladyshev, 2014; Ingolia et al., 2011). Therefore, alternative ribosome-profiling approaches omitting the addition of CHX prior to cell harvesting have been explored (Guydosh and Green, 2014; Lareau et al., 2014). These approaches greatly decrease the accumulation of ribosomes over the first few codons (Figure S2H); however, a pattern can still be observed at the start codon, suggesting that translation initiation may still occur in vitro during the extensive sample handling steps. 

5PSeq and ribosome-profiling measure two related but distinct pools of RNA molecules. 5PSeq measures mRNAs undergoing 5[0] –3[0] co-translational degradation in vivo, and ribosome profiling measures the ribosome-protected fragments from in vitro RNA digestion. Surprisingly, the addition of CHX produces a 5PSeq pattern remarkably similar to that obtained from ribosome profiling; however, small differences exist (Figures 2D and S2D). 5[0] P degradation intermediates, produced by in vivo ribosome footprinting by Xrn1, are displaced by 2 nt with respect to those produced by in vitro digestion performed with RNase I in ribosome profiling (Gerashchenko et al., 2012; Ingolia et al., 2009) (Figure 2F). This difference is likely explained by different accessibilities of the two enzymes, as well as by the fact that 5PSeq measures mRNA degradation products naturally produced in cellular environments, while in ribosome profiling, digestion occurs in a purified polyribosomal fraction, from which most cellular components have been eliminated. 

The clear 3-nt periodicity pattern surrounding the translation start site upon CHX treatment further confirms that the ribosome-protected frame determines the abundance of specific 5[0] P mRNA degradation intermediates. Additionally, it suggests that a brief treatment with a translation inhibitor, followed by 5[0] P sequencing, is sufficient to experimentally identify translation start sites. Collectively, we conclude that general co-translational degradation of mRNAs determines the 3-nt periodicity pattern among 5PSeq products and that these patterns enable inference of ribosome dynamics. 

## Changes in 5[0] P mRNA Degradation Intermediates Mimic Translational Regulation 

We investigated whether particular groups of genes are preferentially targeted by co-translational 5[0] –3[0] mRNA degradation. 

Cell 161, 1400–1412, June 4, 2015 ª2015 Elsevier Inc. 1403 

**==> picture [60 x 60] intentionally omitted <==**

**==> picture [418 x 612] intentionally omitted <==**

**----- Start of picture text -----**<br>
A B<br>C<br>5PSeq control<br>D<br>E F<br>**----- End of picture text -----**<br>


(legend on next page) 

1404 Cell 161, 1400–1412, June 4, 2015 ª2015 Elsevier Inc. 

**==> picture [60 x 60] intentionally omitted <==**

## **A** 

**==> picture [82 x 93] intentionally omitted <==**

**==> picture [8 x 8] intentionally omitted <==**

**----- Start of picture text -----**<br>
B<br>**----- End of picture text -----**<br>


**==> picture [149 x 151] intentionally omitted <==**

Figure 3. The Abundance of Co-translational mRNA Degradation Intermediates Reflects Translational Regulation 

(A) Histogram for codon protection index as a measure for co-translational degradation. Codon protection index was computed as the log2 ratio of the reads corresponding to the protected frame (f1) with respect to the average number of reads of the non-protected frames: (f0 + f2)/2. This ratio was computed for cells in rich media (blue), from CHXtreated samples (red) and randomly fragmented samples (dotted blue line). Only genes with at least 50 reads were considered for the analysis. neg., negative. 

(B) Scatterplot comparing the variation of abundance of 5PSeq reads in the body of the gene (x axis) with the variation of ribosome-profiling reads (y axis) (Gerashchenko et al., 2012) after 5-min treatment with 0.2 mM H2O2. Spearman correlation coefficient (cor.) is shown. 

We computed a codon protection index as a self-controlled measure of the degree of co-translational degradation for each gene (Figure 3A). This codon protection index reflects the strength of the 3-nt periodicity pattern (i.e., the difference between the ribosome-protected frame and other frames) independent of read number. We identified groups of genes with significantly deviant codon protection indices for both poly(A)enriched or rRNA-depleted samples (Figures S3A and S3B). Genes associated with translation (adjusted p < 4 , 10[�][19] ), have lower codon protection indices, suggesting that their degradation is less often associated with active translation (Figure S3A), while genes involved in transcription showed high degrees of co-translational degradation. 

To estimate the proportion of mRNA molecules that undergoes co-translational degradation (where Xrn1 speed is limited by ribosomes), we compared the codon protection index in the absence of ribosomes (assumed median = 0, random fragmented sample) with the codon protection index resulting from CHX treatment (which blocks ribosomes and thus enforces a maximal rate of co-translational degradation, median = 1.228; Figure 3A). Since the median codon protection index from 5PSeq is 0.536, this analysis suggests that at least 34% of 

degradation intermediates reflect co-translational degradation (Supplemental Experimental Procedures). 

Altogether, on an individual gene basis, co-translational degradation is not correlated with translation rate as measured by ribosome profiling (Gerashchenko et al., 2012) (Figures S3C and S3D) or by polyribosome fractionation followed by microarray hybridization (Arava et al., 2005) (Figures S3E–S3G). However, the change in translation rate between two conditions is captured in all three data types. For this analysis, we measured the change in 5[0] P mRNA intermediates normalized by the mRNA abundance in response to oxidative stress (5 min in 0.2 mM H2O2). We compared these data to those from the matching ribosome-profiling experiment (Gerashchenko et al., 2012) and found a reasonable correlation between both methods (Spearman correlation, 0.34; Figure 3B). This was striking, especially considering that 5PSeq captures the subpopulation of transcripts undergoing co-translational degradation, while ribosome profiling focuses on mature mRNAs. Although there are method-specific differences, shared gene categories can be identified as differentially regulated using both methods. Specifically, upon oxidative stress, genes related to ribosome biogenesis and translation increased their ribosome protection, and 

Figure 2. Ribosome Protection Shapes the Abundance of 5[0] P Degradation Intermediates 

(A) Metagene analysis displaying the abundance of 5[0] P reads relative to ORF stop codons for cells in rich media (5PSeq YPD, in blue), in a mutant for the 5[0] –3[0] RNA exonuclease (xrn1D, in pink), or after random fragmentation (5PSeq control, dotted light blue line). The blue peak at �17 nt corresponds to the protection of a putative termination-paused ribosome. Reads are represented in rpm (reads per million), and biological replicates are merged. (B) 3-nt periodicity pattern, displayed by histograms with the total number of reads overlapping each of the three frames along coding regions for 5PSeq in YPD (blue), random fragmentation (light blue), xrn1D strain (pink), and after CHX treatment for isolated monosomes (yellow), polyribosome fractions (green), or total RNA (in purple). 

(C) Genome tracks of 5[0] ends of 5[0] P molecules after CHX treatment (in red), standard growth in YPD for a wild-type strain (in blue) and for xrn1D (in purple). For comparison, a track displaying 5[0] cap molecules (in gray) and random fragmented 5[0] ends (in black) are shown. Coverage is expressed in reads per million (rpm). Horizontal bars represent regions significantly (false discovery rate [FDR] < 0.1) enriched (in red) for 5PSeq coverage, when comparing CHX treatment with standard YPD conditions. 

(D) Metagene analysis displaying the abundance of 5[0] P reads relative to ORF start and stop codons as in (A). 5[0] P reads after CHX treatment are shown in purple (5PSeq CHX). 

(E) Proportion of 5PSeq reads in the ribosome-protected frame (Frame 1 in B), shown as smoothed lines (smooth splines) for genes without introns and longer than 600 base pairs (bp). 5PSeq samples from cells grown in YPD (blue) after 5-min oxidative stress (red), 3-AT treatment (orange), CHX treatment (purple), or random fragmentation (light blue dashed line) are shown. The dotted black line shows the random expected frequency of 0.33. (F) Model for differential mRNA footprinting in 5PSeq compared to ribosome profiling. 

Cell 161, 1400–1412, June 4, 2015 ª2015 Elsevier Inc. 1405 

**==> picture [60 x 60] intentionally omitted <==**

genes related to budding and cell cycle decreased their ribosome protection (Figures S3H and S3I). 

At first glance, this observed increase in ribosome protection of translation-related genes could appear contradictory to previous reports, where transcription has been reported to be downregulated in response to stress (Gasch et al., 2000). However, it is important to note that both ribosome profiling and 5PSeq measure ribosome protection and not necessarily protein production. Previous reports have shown that brief H2O2 stress promotes polyribosome association but does not necessary lead to increased protein production (Shenton et al., 2006). Specifically, Shenton et al. (2006) showed that, in addition to the expected inhibition of translation initiation, short H2O2 stress causes a reduction in the rate of ribosomal run-off that is consistent with an inhibition of translation elongation or termination. Our results not only support these conclusions but also offer a new opportunity to identify where this putative translation elongation or termination regulation occurs (discussed later). Additionally, our results indicate that translational regulation affecting mRNAs rapidly impacts the subpopulation of mRNAs undergoing co-translational degradation (i.e., the ones measured by 5PSeq). Taken together, we conclude that changes in abundance of 5[0] P degradation intermediates inform us of upstream variation in ribosome occupancy and could potentially be used as a proxy for the study of translational regulation. 

## Inferring Ribosome Dynamics from 5[0] P mRNA Degradation Intermediates 

The main advantage of 5PSeq is that it allows the study of in vivo codon-specific ribosome protection patterns in a drug-free environment and without complex sample manipulation or in vitro RNA digestion. Our metagene analysis showed an accumulation of 5[0] P molecules corresponding to ribosomal pausing at the stop codon (i.e., UAA, UAG, and UGA) (Figures 2A and 4A). In addition, we found a clear pause site corresponding to the rare proline codon CCG and an arginine codon CGA that decreases translation efficiency due to wobble decoding (Letzring et al., 2010) (Figures 4A and 4B; Figure S4A). CHX treatment, which allows one complete translocation cycle before blocking the ribosome (Pestova and Hellen, 2003; Schneider-Poetsch et al., 2010), diffuses this CCG codon protection pattern (Figure S4B). Thus, CCG pausing cannot be detected with conventional ribosome profiling using CHX (Figure S4C). However, CCG pausing can be detected if CHX is omitted in ribosome-profiling experiments (Lareau et al., 2014) (Figure S4D). 

We also detected a sharp accumulation of 5[0] P molecules 4 nt downstream of the start codon in untreated wild-type and CHXtreated samples but not in negative controls (Figures 2D and S2E). Considering the ribosomal footprint, this position corresponds to the seventh amino acid. Thus, the 5[0] P accumulation signal suggests a generalized pause associated with the addition of the amino acid at this position. It is known that certain genes encode peptides containing arrest sequences that interact with the ribosome exit tunnel and arrest their own translation, often in an environmentally regulated manner (Ito and Chiba, 2013; Wilson and Beckmann, 2011). Our results identify a subtle but generalized pause specifically associated with peptides containing serine at the second position (a pattern given as MSxxxxx; E 

value, 3.3 , 10[�][148] analyzed by MEME) (Bailey et al., 2009; Figures 4C and S4E). 

To further confirm that 5PSeq can detect translational pause sites in vivo, we induced widespread accumulation of ribosomes at histidine codons by treating yeast with 3-AT (Guydosh and Green, 2014; Klopotowski and Wiater, 1965). We compared cells grown in minimal defined media (SD), minimal media without histidine (SD �His), and minimal media without histidine and treated with 3-AT (SD �His +3AT). We saw increased pausing at all histidine codons after histidine depletion (Figure 4D). Additionally, the pausing was so extreme that, especially with 3-AT treatment, peaks corresponding to two or even three ribosomes in close proximity to one another appeared upstream of histidine codons. These chains of sterically blocked ribosomes are in agreement with the disome particles recently detected by modified ribosome profiling, using the dom34D mutant involved in the dissociation of stalled ribosomes (Guydosh and Green, 2014), and have also been seen in response to amino acid starvation (Subramaniam et al., 2014). These findings also suggest that, for strongly translated genes, in vivo pausing by steric interference among ribosomes translating the same mRNAs could be common. 

## Oxidative Stress Causes tRNA-Specific Translation Pauses Dependent on the RNase Rny1p 

We then applied 5PSeq to address the question of how translational dynamics are altered by oxidative stress. Previous studies have found a slower rate of ribosomal runoff after oxidative stress, which is consistent with the inhibition of either translational elongation or termination (Shenton et al., 2006). How such regulation occurs is not known. After a 5-min H2O2 treatment, an accumulation of 5[0] P degradation intermediates appears �30 nt upstream of ribosomes paused at the stop codon (�50 and �47 nt relative to the stop codon) (Figure 5A). This accumulation suggests that, in response to oxidative stress, there is a generalized translational pause at termination, generating disomes. In addition to the pause at the stop codon, we identified clear ribosome elongation pausing sites at all aspartic acid codons (GAU and GAC) and at most serine codons (especially UCU, UCC, AGU and AGC) (Figures 5B–5D; Figure S5). These pauses are lost upon the addition of CHX, both for 5PSeq and for ribosome profiling (Figures 5C and S5A), suggesting that the generalized translational inhibition caused by CHX is sufficient to mask naturally occurring ribosome-pausing sites. This is consistent with reported difficulties in detecting ribosomal pausing via ribosome profiling (Tarrant and von der Haar, 2014). Additionally, the pausing observed for CGA and CCG codons in normal conditions (Figure 4A) is lost upon oxidative stress (Figure 5B). As the identified pauses do not affect all codons encoding each amino acid (e.g., UCG and UCA encoding for serine; Figures 5D and S5C), this process is likely regulated by the availability of charged tRNAs rather than by amino acid abundance. 

Previous reports have shown that, in response to oxidative stress, Rny1, a vacuolar RNase of the T(2) family, is released into the cytoplasm, and tRNAs are cleaved (Thompson et al., 2008; Thompson and Parker, 2009). Therefore, we repeated our 5PSeq experiment in an rny1D strain. In this mutant, the tRNA-specific pauses were lost (Figure 5E). This suggests that Rny1 (or the RNA fragments derived from its action; Thompson 

1406 Cell 161, 1400–1412, June 4, 2015 ª2015 Elsevier Inc. 

**==> picture [60 x 60] intentionally omitted <==**

**==> picture [415 x 336] intentionally omitted <==**

**----- Start of picture text -----**<br>
A B<br>UGA Pro: CCG 5PSeq YPD<br>UAA neg.control<br>UAG<br>17 nt<br>E P A<br>CCG AAAAAAAAA<br>CCG<br>CGA<br>0.0 0.1 0.2 0.3 0.4 −30 −20 −10 0 10<br>Average read count at −17 nt from codon Distance from Proline (nt)<br>5PSeq control<br>C 5PSeq CHX 7 [th]  amino acid pause D<br>1 2 3 4 5 6 7 8 Amino acid SD−His + 3AT His<br>SD−His<br>-17 nt<br>SD complete<br>-47 nt<br>4 60S<br>3 -77 nt 60S<br>2 60S 40S<br>10 M PLFNKQ [S] ATI K [S] ELKSI T EKSALKLK 40S 40S<br>MSxxxxxx<br>E-value 3.3·10 [-148]<br>Color Key<br>and Histogram<br>0 Value2 4 −80 −60 −40 −20 0<br>Distance from Histidine (nt)<br>Distance from start codon (nt)<br>0.8 3000<br>0.6<br>2000<br>0.4<br>5PSeq YPD<br>1000<br>0.2 Read count (rpm)<br>500<br>0.0 0<br>Average read count at −17 nt from codon<br>rpm 50000<br>bits 30000<br>1 2 3 4 5 6 7 8<br>Read count (rpm)<br>10000<br>Count 8000 0<br>−20 −17 −14 −11 −8 −5 −2 1 4 7 10<br>**----- End of picture text -----**<br>


Figure 4. 5PSeq Allows Exploration of Ribosome Dynamics at Codon Resolution 

(A) 5PSeq coverage 17 nt upstream of each codon (y axis) compared with the random fragmented sample (x axis). Stop codons (UGA, UAG, and UAA), CGA (arginine), and CCG (proline) present an increased pausing. The dashed line was estimated by comparing the average percentage of reads at frame 1 in all codons between 5PSeq and random fragmented control. 

(B) Metagene displaying the abundance of 5[0] P reads with respect to the rare proline codon (CCG) for cells in rich media (blue) and randomly fragmented samples (dotted blue line). The expected 5[0] endpoint protection (�17 nt) is indicated by a dotted red line. (C) Metagene representing both the average coverage (black line) and gene-specific coverage (blue heatmap) for cells grown after CHX treatment. Only genes with at least ten reads in the displayed regions were considered. Genes were sorted by the ratio of reads at 4 nt (red dotted line) to the reads corresponding to the surrounding ±2 codons. To identify specific peptide sequences, the first eight amino acids of the top 50% of genes were compared to the bottom half using MEME (Bailey et al., 2009). 

(D) Metagene displaying the abundance of 5[0] P reads with respect to histidine codons for 5PSeq of cells in synthetic defined media (SD, in black), SD media without histidine (in blue), and SD media without histidine treated with 3-AT (in red). At �17, �47, and �77 nt, dotted red lines corresponding to the expected 5[0] endpoints of protection by a ribosome, disome, or trisomes halted at the histidine codon are displayed. 

and Parker, 2009) is required for the observed novel ribosome pausing during stress. In addition, the fact that the rny1D strain presents a decreased physiological resistance to oxidative stress (Thompson et al., 2008) suggests that these codon-specific translation pauses are important for cellular adaptation to oxidative stress. To investigate whether tRNA-specific pauses are common in response to stress, we also analyzed 5PSeq data from cells in the stationary phase (i.e., saturated culture after 3 days of growth). In this condition, we did not observe codon-specific translational pauses (Figure S5B) but rather a massive accumulation of ribosomes paused at the stop codon (Figure 5F). This suggests that the mechanism used to limit translation in the stationary phase (i.e., long-term repression) follows a 

different strategy than the one used for the rapid translational repression exerted after oxidative stress. 

## Co-translational mRNA Degradation Is Evolutionarily Conserved 

To determine whether co-translational degradation is evolutionarily conserved, we performed 5PSeq in evolutionarily distant fission yeast (S. pombe). We observed the same 3-nt 5[0] P pattern, and it was enhanced by the addition of CHX (Figure 6). The observed pattern is subtler than in the case of S. cerevisiae. However, the fact that CHX treatment enhances and random fragmentation completely destroys the protection pattern, suggests that co-translational degradation 

Cell 161, 1400–1412, June 4, 2015 ª2015 Elsevier Inc. 1407 

**==> picture [60 x 60] intentionally omitted <==**

**==> picture [419 x 602] intentionally omitted <==**

**----- Start of picture text -----**<br>
A B<br>Distance from first base of stop codon (nt)<br>5PSeq YPD Paused after GAC<br>5PSeq YPD control5PSeq H2O2 -17 nt H2O2 stress GAU<br>5PSeq H2O2 control UCC<br>UCU<br>-47 nt<br>AGU<br>AGC CCG<br>CGA<br>−80 −60 −40 −2 0 0 20 Paused in exponentially<br>growing cells<br>E P A E P A<br>UAA AAAAAAAAA 0.0 0.1 0.2 0.3 0.4<br>~ 30 nt ~ 30 nt Average read count at −17 nt from codonin YPD (rpm)<br>C<br>Asp 5PSeq no stress5PSeq 5 min H2O2 Asp 5PSeq no stress5PSeq 5 min H2O2 Asp RR PP  no stress 5 min H2O2<br>5PSeq 5PSeq + CHX Ribosomal Profiling + CHX<br>−30 −20 −10 0 10 −30 −20 −10 0 10 −30 −20 −10 0 10<br>Distance from Aspartic acid (nt) Distance from Aspartic acid (nt) Distance from Aspartic acid (nt)<br>D<br>Ser: UCC 5PSeq no stress Ser: AGU 5PSeq no stress Ser: UCG<br>5PSeq 5 min H2O2 5PSeq 5 min H2O2<br>5PSeq no stress<br>tS(AGA) tS(GCU) tS(CGA) 5PSeq 5 min H2O2<br>−30 −20 −10 0 10 −30 −20 −10 0 10 −30 −20 −10 0 10<br>Distance from Serine (nt) Distance from Serine (nt) Distance from Serine (nt)<br>E F<br>Distance from first base of stop codon (nt)<br>5PSeq YPD<br>5PSeq control<br>5PSeq stationary phase<br>CGA CCG<br>GAT GAC<br>AGC<br>TCTTCC AGT<br>−100 −5 0 0<br>E P A E P A E P A E P A<br>UAA AAAAAAAAA<br>0.0 0.1 0.2 0.3 0.4 0.5 ~ 30 nt ~ 30 nt ~ 30 nt ~ 30 nt<br>Average read count at −17 nt from codon<br>in YPD (rpm) of<br>5000 0.4<br>0.3<br>3000<br>O (rpm)22 0.2<br>Read count (rpm)<br>1000 in H<br>0 0.1<br>Average read count at −17 nt from codon<br>0.0<br>50000<br>20000<br>30000<br>15000<br>30000<br>20000<br>10000<br>Read count (rpm) 10000 Read count (rpm) 10000 Read count (rpm) 5000<br>0 0 0<br>10000 7000 2500<br>2000<br>8000 5000<br>6000 1500<br>3000<br>4000 1000<br>Read count (rpm) Read count (rpm) Read count (rpm)<br>2000 500<br>1000<br>0 0 0<br>0.5<br>6000<br>0.4<br>4000<br>0.3<br>2000<br> (rpm) of 2 0.2 Read count (rpm)<br>O2<br>0<br>in H<br>0.1<br>Average read count at −17 nt from codon 0.0<br>**----- End of picture text -----**<br>


(legend on next page) 

1408 Cell 161, 1400–1412, June 4, 2015 ª2015 Elsevier Inc. 

**==> picture [60 x 60] intentionally omitted <==**

**==> picture [272 x 10] intentionally omitted <==**

**----- Start of picture text -----**<br>
A B<br>**----- End of picture text -----**<br>


**==> picture [150 x 186] intentionally omitted <==**

**==> picture [233 x 161] intentionally omitted <==**

Figure 6. Co-translational Degradation Is an Evolutionarily Conserved Process (A) Metagene displaying the abundance of 5[0] P reads with respect to stop codons for 5PSeq of cells in rich media (in blue), after 5- or 30-min treatment with CHX (in pink and magenta, respectively), or a randomly fragmented sample (dotted light blue line) for S. pombe; shown as in Figure 2. (B) Histograms showing the total number of reads in each reading frame within coding regions for 5PSeq YES (in blue), 5PSeq after 5- and 30-min CHX treatment (in pink and magenta, respectively), and randomly fragmented sample (in light blue) for S. pombe. 

is an evolutionarily conserved process. Thus, our method could be widely used to investigate ribosome dynamics in other species. 

To determine whether the preferential co-translational degradation of specific gene categories is also conserved, we analyzed codon protection indexes for S. pombe and compared them to our S. cerevisiae data. We found that translation-related genes have a low codon protection index in both species; therefore, their degradation is less often associated with active translation. Other categories related to cell division and vesicle transport tended to have a higher codon protection index in both species, implying that their RNA is more frequently cotranslationally degraded (Table S1). These data suggest that the preferential use of co-translational degradation for specific groups of genes is conserved throughout evolution. 

## DISCUSSION 

Here, we show that 5[0] P mRNA degradation intermediates are widespread and that co-translational 5[0] –3[0] decay is a general and conserved process that produces an in vivo ribosomal footprint. By measuring the relative abundance of 5[0] P mRNA degra- 

dation intermediates, we obtained a genome-wide drug-free measurement of ribosome dynamics, overcoming previous limitations caused by the use of translation inhibitors. 

The distribution of 5[0] P ends (Figure 2) indicates that there is a pronounced general pausing of ribosomes at stop codons and that this pattern is lost upon the addition of CHX (Figure 2). The accumulation of 5[0] –3[0] mRNA degradation intermediates corresponding to the products produced by stalling at the stop codon is consistent with previously unexplained accumulation of Xrn1, detected by RNA crosslinking (CRAC), at the same position (Figure S2I) (Tuck and Tollervey, 2013). 

It has been proposed that translation rates are lower at the 5[0] end than in the body of coding regions, leading to the relative accumulation of ribosomes toward the 5[0] end (Tuller et al., 2010, 2011). This hypothesis has been supported by results of ribosome profiling, which indicated a greater concentration of ribosomes in the 5[0] half of ORFs (Ingolia et al., 2009). Other studies have suggested, however, that such accumulation is caused by different factors, such as RNA secondary structure (Bentele et al., 2013; Yang et al., 2014), or confounding factors, such as the rapid initiation of short genes (Shah et al., 2013). Our results support neither hypothesis and rather suggest that the 

Figure 5. Drug-free Approach Allows the Exploration of New Ribosome Dynamics 

(A) Metagene displaying the abundance of 5[0] P reads with respect to stop codons for 5PSeq of cells in rich media (in blue) or after 5-min 0.2 mM H2O2 treatment (in pink). Randomly fragmened controls are shown in dashed lines. 

(B) 5PSeq coverage 17 nt upstream of each codon after H2O2 treatment (y axis) compared to exponentially growing cells (x axis), as in Figure 4A. Codons paused after stress are highlighted in pink, and codons paused in exponential growth are highlighted in green. Only amino acid coding codons are shown. 

(C) Metagene displaying the Asp-specific ribosome pausing after 5-min 0.2 mM H2O2 stress. The clear protection pattern is lost both by the CHX treatment or if analyzed by ribosome profiling (Gerashchenko et al., 2012). The expected 5[0] endpoint protection (�17 nt or �15 for ribosome profiling) is indicated by a dotted red line. 

(D) Upon oxidative stress (orange line), a clear pause can be observed at the codons UCC and AGU but not at UCG, as shown in (C). 

(E) Relative codon pausing after oxidative stress in an rny1D strain, as shown in Figure 5B. 

(F) Metagene displaying the abundance of 5[0] P reads with respect to stop codons in cells grown in rich media (indicated in blue and 5PSeq control indicated by a light blue dashed line) or in a saturated culture (5PSeq stationary phase, in red). 

Cell 161, 1400–1412, June 4, 2015 ª2015 Elsevier Inc. 1409 

**==> picture [60 x 60] intentionally omitted <==**

accumulation of paused ribosomes in the 5[0] region of genes is due to a secondary effect of the translation inhibitor used or due to continued ribosome initiation during sample handling (Figures 2C and S2). We show that, by decreasing translation elongation, as occurs with the use of translation inhibitors, the accumulation of 5[0] -located ribosomes increases. Additionally, we detected fewer ribosomes in the 5[0] region, which is consistent with faster, rather than slower, elongation at the beginning of genes (Figure 2E). As 5PSeq reveals the ribosome footprint of the last elongating ribosome, the relative depletion of ribosomes in the 5[0] region is also compatible with the requirement for a minimum distance between the cap and the last trailing ribosome for efficient decapping and Xrn1-dependent mRNA trimming. 

Our results show that the use of absolute values of experimentally measured ribosome protection data should be treated with caution. This is especially true when deriving kinetic models and when using translation inhibitors (Gerashchenko and Gladyshev, 2014; Ingolia et al., 2009). Even when ribosome profiling is performed in the absence of drugs, ribosomes can elongate for 50 codons during sample processing (Lareau et al., 2014). Nonetheless, CHX-treated samples are useful for identifying translation start codons and translation rates (Ingolia et al., 2011; Lee et al., 2012). 

We have shown that co-translational mRNA degradation is a general and conserved process affecting all genes. Only highly translated genes, and especially genes associated with translation, are less often co-translationally degraded (Figure S3). Changes in the abundance of 5[0] P degradation intermediates undergoing co-translational degradation between two conditions parallel the changes observed for the translation of 5[0] cap mRNA molecules (Figure 3B). Thus, 5PSeq can be used as a complementary approach to the study of changes in ribosome association, especially in cases where it is not possible to apply methods such as ribosome profiling (Ingolia et al., 2009), or polyribosome fractionation (Arava et al., 2003). 

The main advantage of 5PSeq is that it allows the determination of the position of the last translating ribosomes on multiple mRNAs from the same gene and thereby provides a drug-free measurement of their movements. We have detected ribosome accumulation at rare codons that could not be detected by previous methods (Figures 4A, 4B, and S4). We have also shown the existence of a generalized translational elongation pause at the seventh amino acid (Figures 4C and S4E), which is consistent with an interaction of the nascent peptide with the ribosome exit tunnel (Ito and Chiba, 2013; Wilson and Beckmann, 2011). Recently, the existence of a sequence-independent post-initiation pause at the fifth amino acid has been reported (Han et al., 2014). The authors suggested that this pause results from the interaction of the nascent peptide with the ribosome exit tunnel (i.e., RPL4). They also suggested that this constitutes a general pause required to ensure elongation commitment. When analyzing ribosome-profiling data, we detected a similar pause at the fourth and fifth codon positions (Figure S2D); however, with 5PSeq, the pause is even clearer and is displaced downstream by two codons (Figures 2D and S2E). Analyzing the seventh amino acid pause, we discovered that peptides containing a serine at the second position are more likely to induce this 

transient translational halt. Further research will be necessary to understand the structural cause of this pause and its biological significance. 

We have identified codon- and terminator-specific ribosome pauses, which likely explain the transient accumulation of translationally inactive polyribosome fractions (Shenton et al., 2006). Since we observed that alternative codons for the same amino acid are differentially regulated, this process is likely controlled at the level of charged tRNA availability rather than at the level of amino acid abundance (Figures 5 and S5). The fast response that we detected (i.e., 5 min) is too rapid to be explained by changes in tRNA synthesis, as tRNAs have a half-life in the range of hours (Rudra and Warner, 2004). Our data show that Rny1, a vacuolar RNase of the T(2) family, is required for the tRNA-specific ribosomal pausing that we found upon oxidative stress. Further research will be necessary to determine whether Rny1, or the RNA fragments derived from its action, causes these translational pauses. The existence of tRNA-specific pauses shows that codons encoding for the same amino acid can be independently regulated. Synonymous codons, therefore, offer different evolutionary advantages, especially for adaptation to changing environments. Independently of that, the existence of a fast translational response highlights the need for methods such as 5PSeq that allow rapid kinetic experiments without the need for in vitro incubation steps. Finally, we have demonstrated the applicability of 5PSeq for the study of ribosome dynamics in other organisms, such as S. pombe (Figure 6). This highlights evolutionary conservation of co-translational degradation. Further research is needed to study to what degree this process is conserved in higher eukaryotes. 

Notably, the prevalence of the 5[0] P co-translational degradation intermediates that we observed here could have implications, even for previous studies. For example, cellularly abundant 5[0] P molecules are likely contaminants in most genome-wide measurements of RNA secondary structure that include a single-stranded RNA ligation step (Ding et al., 2014; Kertesz et al., 2010). Studies using PARS (Kertesz et al., 2010) or structureseq (Ding et al., 2014) have described analogous 3-nt periodicity patterns (reviewed in Mortimer et al., 2014) but interpreted them to reflect RNA secondary structure. However, in these studies, the authors did not consider the possibility that 5[0] P molecules with a defined biological origin (not random) could be present in the samples. This would be especially relevant in regions with less prominent structure and where potential 5[0] P contamination could lead to erroneous attribution of structural readouts, such as the 3-nt pattern of 5[0] P ends caused by ribosome protection. To disentangle the effects of RNA structure from those of ribosome protection, these approaches (reviewed in Mortimer et al., 2014) might benefit from a pretreatment with a 5[0] P-specific exonuclease prior to sample treatment or library construction. 

Here, we presented a rapid and straightforward approach to study ribosome dynamics in vivo by measuring natural mRNA degradation intermediates. This approach can be applied to different organisms and to any previously isolated RNA samples. By examining ribosome dynamics, we can uncover new layers of translational regulation, distinguish those acting at the level of translation termination or elongation through specific codons, 

1410 Cell 161, 1400–1412, June 4, 2015 ª2015 Elsevier Inc. 

**==> picture [60 x 60] intentionally omitted <==**

and improve the understanding of how complex biological systems respond to external stimuli. 

## EXPERIMENTAL PROCEDURES 

## Growth Conditions and Sample Preparation 

Saccharomyces cerevisiae strains BY4741 (MATa his3D1 leu2D0 met15D0 ura3D0), xrn1D (xrn1D::kanMX4, BY4741 background), and rny1D (rny1D:: kanMX4, BY4741 background) were grown using YPD or Complete Synthetic Media (CSM). Schizosaccharomyces pombe (h�) was grown using YES media. All samples were collected by centrifugation and frozen in liquid N2. Total RNA was isolated by the standard phenol extraction, and DNA was removed by DNase I treatment. For CHX treatment, CHX was added to 0.1 mg/ml final and incubated either 5 or 30 min. For 3-AT treatment, we used strain S96 (MATa lys5D gal2D, S288c background) grown in CSM-His. For polyribosome fractionation, CHX-treated samples were separated using a 10%–50% sucrose gradient. 

## Preparation of Sequencing Libraries 

For the construction of 5[0] -specific sequencing libraries, we used 10 mg of DNA-free total RNA for the 5[0] cap libraries and 50–100 mg for the 5[0] P libraries (5PSeq). To select the 5[0] modification of interest, we performed different treatments on the initial sample (schematized in Figure S1A). After the initial library-specific treatment, all protocols converged in the same RNA ligation step and downstream library construction. For 5PSeq, samples were directly subjected to RNA ligation. Poly(A)-enriched (or rRNA depleted) RNA was fragmented and reverse transcribed using random hexamers. cDNA molecules containing the 5[0] ligated oligo was captured with Streptavidin beads and used to generate Illumina-compatible sequencing libraries. Detailed information is provided in the Supplemental Experimental Procedures. 

## Sequence Analysis 

Sequencing read analysis was performed using R and Bioconductor (http:// www.bioconductor.org/). 5[0] ends of reads passing quality filtering were collapsed to unique molecules (based on random barcodes) for further analysis. Detailed information is provided in the Supplemental Experimental Procedures, in Tables S1, S2, S3, S4, and S5, and at http://steinmetzlab.embl.de/ 5PSeq/. 

## ACCESSION NUMBERS 

The accession number for the sequencing data reported in this paper is GEO: GSE63120. 

## SUPPLEMENTAL INFORMATION 

Supplemental Information includes Supplemental Experimental Procedures, five figures, and five tables and can be found with this article online at http:// dx.doi.org/10.1016/j.cell.2015.05.008. 

## AUTHOR CONTRIBUTIONS 

V.P., W.W., and L.M.S. conceived the project. V.P. developed the methods and performed the experiments. W.W. and V.P. performed the analysis. V.P., W.W., and L.M.S. wrote the manuscript. V.P. and W.W. contributed equally to the study. 

## ACKNOWLEDGMENTS 

We thank the L.M.S. laboratory for helpful discussions and critical comments on the manuscript. We thank P. Jacob for technical assistance, and we thank M. Petitt, A. Jones, and R. Aiyar for help with editing the manuscript. This study was technically supported by the EMBL Genomics Core Facility. This study was financially supported by the NIH (grants R01 GM068717 and P01 HG000205), Deutsche Forschungsgemeinschaft 

(1422/3-1), and a European Research Council Advanced Investigator Grant (AdG-294542) to L.M.S. 

Received: November 19, 2014 Revised: March 25, 2015 Accepted: April 20, 2015 Published: June 4, 2015 

## REFERENCES 

Addo-Quaye, C., Eshoo, T.W., Bartel, D.P., and Axtell, M.J. (2008). Endogenous siRNA and miRNA targets identified by sequencing of the Arabidopsis degradome. Curr. Biol. 18, 758–762. 

Anderson, J.S., and Parker, R.P. (1998). The 3[0] to 5[0] degradation of yeast mRNAs is a general mechanism for mRNA turnover that requires the SKI2 DEVH box protein and 3[0] to 5[0] exonucleases of the exosome complex. EMBO J. 17, 1497–1506. 

Arava, Y., Wang, Y., Storey, J.D., Liu, C.L., Brown, P.O., and Herschlag, D. (2003). Genome-wide analysis of mRNA translation profiles in Saccharomyces cerevisiae. Proc. Natl. Acad. Sci. USA 100, 3889–3894. 

Arava, Y., Boas, F.E., Brown, P.O., and Herschlag, D. (2005). Dissecting eukaryotic translation and its control by ribosome density mapping. Nucleic Acids Res. 33, 2421–2432. 

Bailey, T.L., Boden, M., Buske, F.A., Frith, M., Grant, C.E., Clementi, L., Ren, J., Li, W.W., and Noble, W.S. (2009). MEME SUITE: tools for motif discovery and searching. Nucleic Acids Res. 37, W202–W208. 

Bentele, K., Saffert, P., Rauscher, R., Ignatova, Z., and Blu¨ thgen, N. (2013). Efficient translation initiation dictates codon usage at gene start. Mol. Syst. Biol. 9, 675. 

Brar, G.A., Yassour, M., Friedman, N., Regev, A., Ingolia, N.T., and Weissman, J.S. (2012). High-resolution view of the yeast meiotic program revealed by ribosome profiling. Science 335, 552–557. 

Decker, C.J., and Parker, R. (2012). P-bodies and stress granules: possible roles in the control of translation and mRNA degradation. Cold Spring Harb. Perspect. Biol. 4, a012286. 

Ding, Y., Tang, Y., Kwok, C.K., Zhang, Y., Bevilacqua, P.C., and Assmann, S.M. (2014). In vivo genome-wide profiling of RNA secondary structure reveals novel regulatory features. Nature 505, 696–700. 

Gasch, A.P., Spellman, P.T., Kao, C.M., Carmel-Harel, O., Eisen, M.B., Storz, G., Botstein, D., and Brown, P.O. (2000). Genomic expression programs in the response of yeast cells to environmental changes. Mol. Biol. Cell 11, 4241– 4257. 

Gerashchenko, M.V., and Gladyshev, V.N. (2014). Translation inhibitors cause abnormalities in ribosome profiling experiments. Nucleic Acids Res. 42, e134. 

Gerashchenko, M.V., Lobanov, A.V., and Gladyshev, V.N. (2012). Genomewide ribosome profiling reveals complex translational regulation in response to oxidative stress. Proc. Natl. Acad. Sci. USA 109, 17394–17399. 

German, M.A., Pillay, M., Jeong, D.H., Hetawal, A., Luo, S., Janardhanan, P., Kannan, V., Rymarquis, L.A., Nobuta, K., German, R., et al. (2008). Global identification of microRNA-target RNA pairs by parallel analysis of RNA ends. Nat. Biotechnol. 26, 941–946. 

Gregory, B.D., O’Malley, R.C., Lister, R., Urich, M.A., Tonti-Filippini, J., Chen, H., Millar, A.H., and Ecker, J.R. (2008). A link between RNA metabolism and silencing affecting Arabidopsis development. Dev. Cell 14, 854–866. 

Guydosh, N.R., and Green, R. (2014). Dom34 rescues ribosomes in 3[0] untranslated regions. Cell 156, 950–962. 

Han, Y., Gao, X., Liu, B., Wan, J., Zhang, X., and Qian, S.B. (2014). Ribosome profiling reveals sequence-independent post-initiation pausing as a signature of translation. Cell Res. 24, 842–851. 

Harigaya, Y., and Parker, R. (2012). Global analysis of mRNA decay intermediates in Saccharomyces cerevisiae. Proc. Natl. Acad. Sci. USA 109, 11764– 11769. 

Cell 161, 1400–1412, June 4, 2015 ª2015 Elsevier Inc. 1411 

**==> picture [60 x 60] intentionally omitted <==**

Hsu, C.L., and Stevens, A. (1993). Yeast cells lacking 5[0] —>3[0] exoribonuclease 1 contain mRNA species that are poly(A) deficient and partially lack the 5[0] cap structure. Mol. Cell. Biol. 13, 4826–4835. 

Hu, W., Sweet, T.J., Chamnongpol, S., Baker, K.E., and Coller, J. (2009). Co-translational mRNA decay in Saccharomyces cerevisiae. Nature 461, 225–229. 

Ingolia, N.T., Ghaemmaghami, S., Newman, J.R., and Weissman, J.S. (2009). Genome-wide analysis in vivo of translation with nucleotide resolution using ribosome profiling. Science 324, 218–223. 

Ingolia, N.T., Lareau, L.F., and Weissman, J.S. (2011). Ribosome profiling of mouse embryonic stem cells reveals the complexity and dynamics of mammalian proteomes. Cell 147, 789–802. 

Ingolia, N.T., Brar, G.A., Rouskin, S., McGeachy, A.M., and Weissman, J.S. (2012). The ribosome profiling strategy for monitoring translation in vivo by deep sequencing of ribosome-protected mRNA fragments. Nat. Protoc. 7, 1534–1550. 

Ito, K., and Chiba, S. (2013). Arrest peptides: cis-acting modulators of translation. Annu. Rev. Biochem. 82, 171–202. 

Kertesz, M., Wan, Y., Mazor, E., Rinn, J.L., Nutter, R.C., Chang, H.Y., and Segal, E. (2010). Genome-wide measurement of RNA secondary structure in yeast. Nature 467, 103–107. 

Klopotowski, T., and Wiater, A. (1965). Synergism of aminotriazole and phosphate on the inhibition of yeast imidazole glycerol phosphate dehydratase. Arch. Biochem. Biophys. 112, 562–566. 

Lareau, L.F., Hite, D.H., Hogan, G.J., and Brown, P.O. (2014). Distinct stages of the translation elongation cycle revealed by sequencing ribosome-protected mRNA fragments. eLife 3, e01257. 

Lee, S., Liu, B., Lee, S., Huang, S.X., Shen, B., and Qian, S.B. (2012). Global mapping of translation initiation sites in mammalian cells at single-nucleotide resolution. Proc. Natl. Acad. Sci. USA 109, E2424–E2432. 

Letzring, D.P., Dean, K.M., and Grayhack, E.J. (2010). Control of translation efficiency in yeast by codon-anticodon interactions. RNA 16, 2516–2528. 

Li, G.W., Oh, E., and Weissman, J.S. (2012). The anti-Shine-Dalgarno sequence drives translational pausing and codon choice in bacteria. Nature 484, 538–541. 

Mortimer, S.A., Kidwell, M.A., and Doudna, J.A. (2014). Insights into RNA structure and function from genome-wide studies. Nat. Rev. Genet. 15, 469–479. 

Muhlrad, D., Decker, C.J., and Parker, R. (1994). Deadenylation of the unstable mRNA encoded by the yeast MFA2 gene leads to decapping followed by 5[0] — >3[0] digestion of the transcript. Genes Dev. 8, 855–866. 

Parker, R. (2012). RNA degradation in Saccharomyces cerevisae. Genetics 191, 671–702. 

Pelechano, V., Wei, W., and Steinmetz, L.M. (2013). Extensive transcriptional heterogeneity revealed by isoform profiling. Nature 497, 127–131. 

Pelechano, V., Wei, W., Jakob, P., and Steinmetz, L.M. (2014). Genome-wide identification of transcript start and end sites by transcript isoform sequencing. Nat. Protoc. 9, 1740–1759. 

Pestova, T.V., and Hellen, C.U. (2003). Translation elongation after assembly of ribosomes on the Cricket paralysis virus internal ribosomal entry site without initiation factors or initiator tRNA. Genes Dev. 17, 181–186. 

Roy, B., and Jacobson, A. (2013). The intimate relationships of mRNA decay and translation. Trends Genet. 29, 691–699. 

Rudra, D., and Warner, J.R. (2004). What better measure than ribosome synthesis? Genes Dev. 18, 2431–2436. 

Schneider-Poetsch, T., Ju, J., Eyler, D.E., Dang, Y., Bhat, S., Merrick, W.C., Green, R., Shen, B., and Liu, J.O. (2010). Inhibition of eukaryotic translation elongation by cycloheximide and lactimidomycin. Nat. Chem. Biol. 6, 209–217. 

Shah, P., Ding, Y., Niemczyk, M., Kudla, G., and Plotkin, J.B. (2013). Ratelimiting steps in yeast protein translation. Cell 153, 1589–1601. 

Shenton, D., Smirnova, J.B., Selley, J.N., Carroll, K., Hubbard, S.J., Pavitt, G.D., Ashe, M.P., and Grant, C.M. (2006). Global translational responses to oxidative stress impact upon multiple levels of protein synthesis. J. Biol. Chem. 281, 29011–29021. 

Stevens, A., and Maupin, M.K. (1987). A 5[0] ——3[0] exoribonuclease of Saccharomyces cerevisiae: size and novel substrate specificity. Arch. Biochem. Biophys. 252, 339–347. 

Subramaniam, A.R., Zid, B.M., and O’Shea, E.K. (2014). An integrated approach reveals regulatory controls on bacterial translation elongation. Cell 159, 1200–1211. 

Tarrant, D., and von der Haar, T. (2014). Synonymous codons, ribosome speed, and eukaryotic gene expression regulation. Cell. Mol. Life Sci. 71, 4195–4206. 

Thompson, D.M., and Parker, R. (2009). The RNase Rny1p cleaves tRNAs and promotes cell death during oxidative stress in Saccharomyces cerevisiae. J. Cell Biol. 185, 43–50. 

Thompson, D.M., Lu, C., Green, P.J., and Parker, R. (2008). tRNA cleavage is a conserved response to oxidative stress in eukaryotes. RNA 14, 2095–2103. 

Tuck, A.C., and Tollervey, D. (2013). A transcriptome-wide atlas of RNP composition reveals diverse classes of mRNAs and lncRNAs. Cell 154, 996– 1009. 

Tuller, T., Carmi, A., Vestsigian, K., Navon, S., Dorfan, Y., Zaborske, J., Pan, T., Dahan, O., Furman, I., and Pilpel, Y. (2010). An evolutionarily conserved mechanism for controlling the efficiency of protein translation. Cell 141, 344–354. 

Tuller, T., Veksler-Lublinsky, I., Gazit, N., Kupiec, M., Ruppin, E., and Ziv-Ukelson, M. (2011). Composite effects of gene determinants on the translation speed and density of ribosomes. Genome Biol. 12, R110. 

Wilson, D.N., and Beckmann, R. (2011). The ribosomal tunnel as a functional environment for nascent polypeptide folding and translational stalling. Curr. Opin. Struct. Biol. 21, 274–282. 

Yang, J.R., Chen, X., and Zhang, J. (2014). Codon-by-codon modulation of translational speed and accuracy via mRNA folding. PLoS Biol. 12, e1001910. 

1412 Cell 161, 1400–1412, June 4, 2015 ª2015 Elsevier Inc. 

## Supplemental Figures 

**==> picture [60 x 60] intentionally omitted <==**

**==> picture [490 x 364] intentionally omitted <==**

Figure S1. Schematic of the Different Sequencing Strategies Used and Their Reproducibility, Related to Figure 1 

(A) Schematic of RNA 5[0] chemical structure. 

(B) Schematic of the different sequencing strategies used. 

(C) Correlation between the numbers of reads with identical 5[0] P positions across the genome in biological replicates 1 and 2. 

(D) Correlation between the numbers of 5PSeq reads for in vivo present 5[0] P degradation intermediates and the in vitro fragmented samples (negative control, as measure of gene expression). 

(E) Correlation between the numbers of 5PSeq reads for in vitro fragmented samples (negative control) with standard RNA-Seq data (Wilkening et al., 2013). 

Cell 161, 1400–1412, June 4, 2015 ª2015 Elsevier Inc. S1 

**==> picture [60 x 60] intentionally omitted <==**

**==> picture [279 x 620] intentionally omitted <==**

(legend on next page) 

S2 Cell 161, 1400–1412, June 4, 2015 ª2015 Elsevier Inc. 

**==> picture [60 x 60] intentionally omitted <==**

## Figure S2. Ribosome Pausing Shapes 5[0] P RNA Molecule Abundance, Related to Figure 2 

(A) Metagene displaying the abundance of 5[0] P reads relative to the start codon for 5PSeq of cells in rich media (5PSeq YPD, in blue), for the 5[0] -3[0] RNA exonuclease mutant xrn1D (in purple) and for capped molecules (in gray). xrn1D abundance distribution mimics 5[0] cap molecule distribution, as expected after 5[0] decapping activity in the absence of the 5[0] -3[0] exonuclease. 

(B) Metagene displaying the abundance of 5[0] P reads relative to the ORF start codon for sucrose-fractioned monosomes (in yellow) or polyribosomes (in green). (C) Metagene analysis displaying the abundance of 5[0] P reads relative to ORF start and stop codons for cells in rich media (5PSeq YPD, in blue) or after CHX treatment (5PSeq CHX, in purple) using an rRNA depletion approach instead of a poly(A) enrichment. 

(D) Metagene displaying the abundance of ribosome protection data (Gerashchenko et al., 2012) relative to the ORF start and stop codon (purple line). Control RNA library for ribosome profiling is shown as a dotted orange line. 

(E) Metagene displaying the abundance of 5[0] P reads relative to the ORF start codon for 5PSeq of cells in rich media (5PSeq YPD, in blue) or a random fragmented sample (5PSeq neg. control, dotted light blue line). A clear peak at the 4[th] nucleotide is observed (corresponding to a ribosome paused at the 7[th] amino acid addition). 

(F) Analysis of periodicity in open reading frames for non-ribosome protected frame 0. As in Figure 2E. 

(G) Analysis of periodicity in open reading frames for non-ribosome protected frame 2. As in Figure 2E. 

(H) Metagene displaying the abundance of ribosome protection data (Lareau et al., 2014) relative to the ORF start codon with CHX added in vivo (purple line) or omitting CHX treatment (blue line). 

(I) Metagene displaying the abundance of 5[0] P reads relative to the stop codon for 5PSeq of cells in rich media (5PSeq YPD, in blue), compared with Xrn1 RNA crosslinking data (Xrn1 CRAC, in red) (Tuck and Tollervey, 2013). A secondary accumulation of Xrn1 can be detected upstream of the stop codon in agreement with the accumulation of 5[0] P degradation intermediates. 

(J) Metagene displaying the abundance of 5[0] P reads relative to ORF stop codons for different numbers of unique identified molecules. Due to rRNA contamination and PCR duplicates, only around 10% of the total sequencing library reads represent unique identified molecules. 

Cell 161, 1400–1412, June 4, 2015 ª2015 Elsevier Inc. S3 

**==> picture [60 x 60] intentionally omitted <==**

**==> picture [413 x 621] intentionally omitted <==**

(legend on next page) 

S4 Cell 161, 1400–1412, June 4, 2015 ª2015 Elsevier Inc. 

**==> picture [60 x 60] intentionally omitted <==**

Figure S3. Genome-wide Extension of Co-translational mRNA Degradation, Related to Figure 3 

(A) Significant GOs associated with high co-translational degradation (high codon protection index, orange) or low co-translational degradation (in purple) in standard growing conditions using our standard poly(A) enrichment approach. Gene set enrichment analysis was performed with Babelomics (Medina et al., 2010). (B) Significant GOs associated with high or low co-translational degradation using the alternative rRNA depletion approach. As in (A). (C) Scatter plot comparing the codon protection index with translation efficiency measured by ribosome profiling (Gerashchenko et al., 2012). Spearman correlation is shown. (D) Box plot of ribosome occupancy measured by ribosome profiling (Gerashchenko et al., 2012) in respect to the degree of codon protection index; low (lower 25% genes), medium (25%–75%), or high (top 25% genes). Significance of differences between low and high groups is measured by two-sided Wilcoxon-MannWhitney test. (E) Scatter plot comparing the codon protection index with ribosome occupancy measured by polyribosome fractionation (Arava et al., 2005). (F) Scatterplot comparing the codon protection index measured in a random fragmented sample (negative control) with respect to ribosome occupancy measured by polyribosome fractionation (Arava et al., 2005). 

(G) Box plot of ribosome occupancy measured by polyribosome fractionation (Arava et al., 2005) in respect to the degree of codon protection index; low (lower 25% genes), medium (25%–75%), or high (top 25% genes). Significance of differences between low and high groups is measured by two-sided Wilcoxon-MannWhitney test. 

(H) Significant biological process GOs associated to the variation of abundance in normalized 5PSeq reads in the body of the gene after 5 min H2O2 0.2 mM treatment. 

(I) Significant biological process GOs associated with the variation of abundance of ribosome protection in the body of the gene after 5 min H2O2 0.2 mM treatment (Gerashchenko et al., 2012). 

Cell 161, 1400–1412, June 4, 2015 ª2015 Elsevier Inc. S5 

**==> picture [60 x 60] intentionally omitted <==**

**==> picture [323 x 442] intentionally omitted <==**

**----- Start of picture text -----**<br>
A B<br>Pro: CCG 5PSeq CHX<br>neg.control<br>CCG<br>CGA<br>−30 −20 −10 0 10<br>0.0 0.1 0.2 0.3 0.4 Distance from Proline (nt)<br>Average read count at −17 nt from codon<br>C in YPD (rpm) with 5PSeq control (polyA enrichement) D<br>(Lareau  et al.  2014)<br>Pro: CCG Ribosome Profiling Pro: CCG Ribo−Seq without CHX<br>neg. control Ribo−Seq CHX<br>−30 −20 −10 0 10 −30 −20 −10 0 10<br>Distance from Proline (nt)<br>Distance from Proline (nt)<br>E 5PSeq YPD 7 [th]  aminoacid pause<br>1 2 3 4 5 6 7 8 Amino acid<br>4<br>3<br>2<br>10 M LKQ [S] GAI EKDGVTYI EPLRKSAVTYI ERHNKDQSGAVTI EPRHN [K] DSGAVT I PLKDQSGATYWI LFRNKDQSGAVTW<br>MSxxxxLx<br>E-value 1.1·10 [-20]<br>Color Key<br>and Histogram<br>1 Value3 5<br>Distance from start codon (nt)<br>0.4<br>3000<br>0.3<br>2000<br>0.2<br>0.1 1000<br>Read count (rpm)<br>500<br>in YPD (rpm) with rRNA depletion<br>Average read count at −17 nt from codon 0.0 0<br>1200<br>1000 2000<br>800<br>600<br>1000<br>400<br>Read count (rpm) Read count (rpm)<br>500<br>200<br>0 0<br>rpm<br>bits<br>1 2 3 4 5 6 7 8<br>Count 1500<br>−20 −17 −14 −11 −8 −5 −2 1 4 7 10<br>**----- End of picture text -----**<br>


Figure S4. Codon-Specific Ribosome Pauses in Standard Growth Conditions, Related to Figure 4 

(A) Relative codon pausing in exponentially growing cells, revealed by comparing 5PSeq coverage 17 nt upstream of each codon using the rRNA depletion approach (y axis) with the random fragmented sample (x axis). 

(B) Metagene displaying the abundance of 5[0] P reads in respect to the Proline (CCG) codons for 5PSeq of cells in rich media after CHX treatment (5PSeq CHX, in red) and a random fragmented sample (5PSeq neg. control, dotted blue line). At �17, a dotted red line corresponding to the expected protection of a ribosome paused at the Proline codon is displayed. 

(C) Metagene displaying the abundance of ribosome profiling reads in respect to the Proline (CCG) codons for cells in rich media (in black) (Gerashchenko et al., 2012). Control RNA library for ribosome profiling is shown as a dotted black line. At �15, a dotted red line corresponding to the expected protection of a ribosome paused at the Proline codon is displayed. 

(D) Metagene displaying the abundance of ribosome profiling reads in respect to the Proline (CCG) codons for cells in rich media without CHX treatment (in blue) or with CHX treatment (dashed light blue line) (Lareau et al., 2014). At �15, a dotted red line corresponding to the expected protection of a ribosome paused at the Proline codon is displayed. 

(E) Metagene representing both the average coverage (black line) and gene-specific coverage (blue heatmap) for cells grown in standard rich media. Only genes with at least 10 reads in the displayed regions were considered. Genes were sorted by the ratio of reads at position 4 nt (red dotted line) in respect to the reads corresponding to the surrounding ± 2 codons. To identify specific peptide sequences, the first 8 amino acids of the top 50% genes were compared in respect to the bottom half using MEME (Bailey et al., 2009). 

S6 Cell 161, 1400–1412, June 4, 2015 ª2015 Elsevier Inc. 

**==> picture [60 x 60] intentionally omitted <==**

**==> picture [490 x 511] intentionally omitted <==**

Figure S5. Codon-Specific Ribosome Pauses upon Oxidative Stress Treatment, Related to Figure 5 (A) No relative codon pausing after oxidative stress is revealed by comparing 5PSeq coverage 17 nt upstream of each codon after H2O2 treatment (y axis) to exponentially growing cells (x axis) with CHX treatments. The line was estimated by comparing the average percentage of reads at frame 1 in all codons between two conditions as shown in Figure 4A. (B) No relative codon pausing for cells in stationary phase is revealed by comparing 5PSeq coverage 17 nt upstream of each codon in stationary phase (y axis) to exponentially growing cells (x axis). The line was estimated by comparing the average percentage of reads at frame 1 in all codons between two conditions as shown in Figure 4A. 

(C) Metagene displaying the tRNA-specific pausing of ribosomes after 5 min H2O2 0.2mM treatment. In response to oxidative stress (orange line), a clear pause can be seen at the codons GAC, GAU, UCU, and AGC but not at UCA. 

Cell 161, 1400–1412, June 4, 2015 ª2015 Elsevier Inc. S7 

## **Cell, Volume 161 Supplemental Information** 

**Widespread Co-translational RNA Decay Reveals Ribosome Dynamics** 

Vicent Pelechano, Wu Wei, and Lars M. Steinmetz 

## **Supplemental Experimental Procedures** 

## **Growth Conditions and Sample Preparation** 

_Saccharomyces cerevisiae_ strains BY4741 (MATa _his3∆1 leu2∆0 met15∆0 ura3∆0_ ), _xrn1∆_ ( _xrn1∆_ ::kanMX4, BY4741 background ) or _rny1∆_ ( _rny1∆_ ::kanMX4, BY4741 background) were grown to mid-log phase (OD600~1) using YPD (1% yeast extract, 2% peptone, 2% glucose) or Complete Synthetic Media (CSM).  To reach stationary phase, _S. cerevisiae_ strains were grown during 65h in YPD. 

For cycloheximide (CHX) treatment, CHX was added to 0.1mg/mL final and incubated 5 min at 30ºC. For _S. pombe_ we analyzed an additional time point where we incubated the cells during 30 min with CHX. When combining CHX treatment with H2O2 stress, samples were transferred to watery ice at the specified stress time points and incubated for an extra 5 min at 4ºC in the presence of 0.1mg/mL CHX. 

For 3-amino-1,2,4-triazole (3-AT) treatment S96 strain (MATa _lys5∆ gal2∆_ , S288c background) was grown in CSM-His to mid-log phase (OD600~1). Cells were diluted to OD600~0.15 in either CSM-His (control) or CSM-His + 100mM 3-AT (treated) and harvested at OD600~0.5. 

For polyribosome fractionation, yeast cells were incubated for 5 min with CHX at 0.1mg/mL and then broken with glass beads using a FastPrep machine in presence of lysis buffer (20 mM TrisHCl pH 8, 140 mM KCl, 5 mM MgCl2, 0.5 mM DTT, 100µg/mL CHX, and 500µg/mL heparin and supplemented with EDTA-free Complete protease inhibitor). Fractions were separated by ultracentrifugation (2h 40min at 88244 g) using a 10-50% sucrose gradient. RNA concentration was estimated by measuring Abs at 254 nm. 

_Schizosaccharomyces pombe_ (h-) was grown at 30ºC to mid-log phase (OD600~1) using YES media (0.5% yeast extract, 3% glucose, supplemented with 225 mg/l of adenine, histidine, leucine, uracil and lysine hydrochloride). All yeast samples were collected by centrifugation and frozen in liquid N2. Total RNA was isolated by the standard hot phenol method and DNA was removed by DNase I treatment 

## **Preparation of Sequencing Libraries** 

For the construction of 5’-specific sequencing libraries we used 10 µg of DNA-free total RNA 

for the 5’cap libraries and 50-100 µg for the 5’P libraries (5PSeq). As an internal control, we added polyadenylated in vitro transcripts (ATCC 87482, 87483 and 87484, modified to have 5’cap, 5’PPP or 5’P ends, respectively) and _S. pombe_ RNA. To select the 5’ modification of interest different treatments were performed on the initial RNA sample (schematized in Figure S1A). After the initial library-specific treatment, all protocols converged in the same RNA ligation step and downstream library construction. 

For 5’P sequencing (5PSeq), samples were directly subjected to RNA ligation. 

For 5’cap sequencing, the 5’ ends of the non-capped RNA molecules were dephosphorylated by treatment with 30 units of calf intestinal alkaline phosphatase (CIP, NEB) for 30 min at 37ºC in the presence of RNase inhibitor (RNasin +, Promega). The RNA was purified by a double phenol extraction and ethanol precipitation. Caps were removed by a 1 hour incubation at 37ºC with 5 units of tobacco acid pyrophosphatase (TAP, Epicentre) in the presence of RNase inhibitor. The samples were phenol:chloroform extracted, ethanol precipitated and subjected to RNA ligation. 

For sequencing of both 5’cap and 5’P molecules, caps were removed by a 1 hour incubation at 37ºC with 5 units of tobacco acid pyrophosphatase (TAP, Epicentre) in the presence of RNase inhibitor. The samples were phenol:chloroform purified, ethanol precipitated, and subjected to RNA ligation. 

To generate a negative control of 5’P molecules, RNA samples were chemically fragmented by incubation at 80ºC for 5 min in the presence of RNA fragmentation buffer (40 mM Tris-acetate, pH 8.1, 100 mM KOAc, 30 mM MgOAc). Fragmented 5’OH sites were then phosphorylated by treatment with 5 units of T4 polynucleotide kinase (T4 PNK, NEB) for 1 hour at 37ºC in the presence of RNase inhibitor (RNasin +, Promega). The samples were phenol:chloroform purified, ethanol precipitated, and subjected to RNA ligation 

For 5’OH sequencing, the 5’P molecules were degraded by treatment with 1 unit of Terminator Exonuclease (Epicentre) for 1 hour at 30ºC in the presence of RNase inhibitor (RNasin +, Promega). The RNA was purified by a phenol:chloroform extraction and ethanol precipitation. 5’OH molecules were then phosphorylated by treatment with 5 units of T4 polynucleotide kinase (T4 PNK, NEB) for 1 hour at 37ºC in the presence of RNase inhibitor (RNasin +, Promega). The samples were phenol:chloroform purified and ethanol precipitated and subjected to RNA ligation 

Starting with the ligation step, we used the same protocol for the subsequent processing and sequencing of RNA sets (5’cap, 5’P and 5’OH specific sequencing). The treated RNA samples were incubated overnight at 16ºC with 20 units of T4 RNA ligase 1 (NEB) in the presence of 10 mM DNA/RNA rP5_RND oligo (Table S2). RNA integrity was measured using an RNA Bioanalyzer and then polyA purified using Oligotex (Quiagen), according to the manufacturer’s instructions. PolyA-enriched RNA was fragmented at 80ºC for 5 min in the presence of RNA fragmentation buffer (40 mM Tris-acetate, pH 8.1, 100 mM KOAc, 30 mM MgOAc). For the ribosomal depleted samples (5µg total RNA), polyA purification was substituted by treatment with Ribo-Zero Magnetic Gold Kit (Epicentre). RNA was reverse transcribed with Superscript II (Life Technologies) and primed with random hexamers. The retrotranscription reaction was incubated for 10 minutes at 25ºC, 5 minutes at 42ºC and heat inactivated for 15 minutes at 72ºC. Second strand cDNA synthesis was performed by a single PCR cycle (1 min at 98ºC; 2 min at 50ºC and 15 at 72ºC) using Phusion High-Fidelity PCR Master Mix with HF Buffer (NEB) and priming with BioNotI-P5-PET (Table S2). From this point onwards, libraries were generated as described previously (Wilkening et al., 2013). Briefly, double-stranded cDNA was first purified using HighPrep beads (Magbio) and then bound to Dynabeads M-280 Streptavidin beads (Life Technologies) according to the manufacturer’s instructions. Bound DNA molecules were successively washed and subjected to ends repair, A addition and adaptor ligation using Nebnext DNA Library Prep Master Mix (NEB). 0.5µL of common adapter (2.5µM) was ligated to each sample. The common adapter was prepared by annealing P7MPX_linker_for and P7MPX_linker_rev (Table S2). Beads were washed and subjected to PCR amplification (30s 96ºC; 15-18 cycles (30s 96ºC; 30s 65ºC; 30s 72ºC); 5min 72ºC) using Phusion High-Fidelity PCR Master Mix with HF Buffer (NEB) and 0.1µM final of PE1.0 and the appropriate PE2_MTX (Table S2). Samples were size selected using 0.6x-0.9x (v/v) HighPrep beads (Magbio) to 300-500 bp. Libraries were sequenced using either an Illumina HiSeq 2000 or a MiSeq. Required sequencing depth was estimated as shown in Figure S2J. 

## **Sequence Analysis** 

Sequencing read analysis was performed using R and Bioconductor (http://www.bioconductor.org/). Random barcodes were extracted for each read and added to the read name line. Reads were then mapped to a merged genome ( _S. cerevisiae_ genome (SGD R641-1; sacCer3), _S. pombe_ ASM294v2.20 (downloaded from pombase.org; 

http://www.pombase.org/) and IVT sequences) using the Novoalign V3.02.05 (http://www.novocraft.com) with default settings. Reads with multiple alignments, mapping quality <30, or carrying soft-clipped bases on the 5’ end were excluded from downstream analysis. The 5' ends of reads passing quality filtering were extracted and the total numbers of reads per genome location were calculated. Furthermore, to control for PCR amplification the total unique number of reads (or unique molecules, based on random barcode sequences) per genome location were calculated and used for further analysis. Reads per million (rpm) for each genomic location were calculated using the number of unique molecules. 

To compute the nucleotide periodicity (Figure 1C, Discrete Fourier transform) the periodogram function from the GeneCycle package (http://www.bioconductor.org/) was applied with default parameters to the last 200 nt of the ORFs or the 5’UTR, or the 200 first of the 3’UTRs. To get the metagene plots, we carried out normalization and aggregation steps as follows: The value of 5’ P mRNA ends in each biological sample was normalized by taking the mean of the values of all biological replicates. Then 5’P ends were aligned relative to the stop codon (or any specific codon) of all ORFs and the sum of 5’P ends was determined at each position. Depending on the plots, we either plotted the sum or the mean value (normalized by the number of ORFs) against the distance from the respective codon. 

The codon protection index was defined as the log2 ratio of the number of reads corresponding to the protected frame (f1) to the average number of reads of the non-protected frames ((f0+f2)/2). This protection ratio was computed for both 5PSeq samples and randomly fragmented samples. Gene Ontology enrichment analysis was performed with topGO using Fisher's exact test and the elim algorithm (Alexa A and Rahnenfuhrer J (2010) R package version 2.16.0.). To compute the fraction of detected 5’ molecules originating from co-translational degradation, we first transformed the values to natural scale. Then we interpolated the codon protection index measured in normal conditions (2[0.536] =1.45) between the one corresponding to random fragmentation (2[0] =1, assuming 0% of co-translational degradation) and the one after CHX treatment (2[1.228] =2.342, assuming 100% of co-translational degradation). Additional information and genome track files can be found at http://steinmetzlab.embl.de/5PSeq/ and at GEO under the accession (GSE63120). 

## **Supplementary References** 

Medina, I., Carbonell, J., Pulido, L., Madeira, S.C., Goetz, S., Conesa, A., Tarraga, J., PascualMontano, A., Nogales-Cadenas, R., Santoyo, J. _, et al._ (2010). Babelomics: an integrative platform for the analysis of transcriptomics, proteomics and genomic data with advanced functional profiling. Nucleic acids research _38_ , W210-213. 

Wilkening, S., Pelechano, V., Jarvelin, A.I., Tekkedil, M.M., Anders, S., Benes, V., and Steinmetz, L.M. (2013). An efficient method for genome-wide polyadenylation site mapping and RNA quantification. Nucleic acids research _41_ , e65. 

## **Table S2. Oligonucleotides Used in This Study, Related to Figure 1** 

|**Name**|**sequence**|
|---|---|
|rP5_RND|CTTTCCCTACACGACGCTCTTCCGATrCrUrNrNrNrNrNrNrNrN|
|BioNotI‐P5‐PET|[Btn]TATAGCGGCCGCAATGATACGGCGACCACCGAGATCTACACTCTTTCCCTACACGACGCTCTTCCGATCT|
|P7MPX_linker_for|GTGACTGGAGTTCAGACGTGTGCTCTTCCGATC*T|
|P7MPX_linker_rev|[Phos]GATCGGAAGAGCACACGTCTGAACTCCAGTCAC[AmC7]|
|PE1.0#|ATGATACGGCGACCACCGAGATCTACACTCTTTCCCTACACGACGCTCTTCCGATC*T|
|PE2_MPX_01|CAAGCAGAAGACGGCATACGAGATCGTGATGTGACTGGAGTTCAGACGTGTGCTCTTCCGATC*T|
|PE2_MPX_02|CAAGCAGAAGACGGCATACGAGATACATCGGTGACTGGAGTTCAGACGTGTGCTCTTCCGATC*T|
|PE2_MPX_03|CAAGCAGAAGACGGCATACGAGATGCCTAAGTGACTGGAGTTCAGACGTGTGCTCTTCCGATC*T|
|PE2_MPX_04|CAAGCAGAAGACGGCATACGAGATTGGTCAGTGACTGGAGTTCAGACGTGTGCTCTTCCGATC*T|
|PE2_MPX_05|CAAGCAGAAGACGGCATACGAGATCACTGTGTGACTGGAGTTCAGACGTGTGCTCTTCCGATC*T|
|PE2_MPX_06|CAAGCAGAAGACGGCATACGAGATATTGGCGTGACTGGAGTTCAGACGTGTGCTCTTCCGATC*T|
|PE2_MPX_07|CAAGCAGAAGACGGCATACGAGATGATCTGGTGACTGGAGTTCAGACGTGTGCTCTTCCGATC*T|
|PE2_MPX_08|CAAGCAGAAGACGGCATACGAGATTCAAGTGTGACTGGAGTTCAGACGTGTGCTCTTCCGATC*T|
|PE2_MPX_09|CAAGCAGAAGACGGCATACGAGATCTGATCGTGACTGGAGTTCAGACGTGTGCTCTTCCGATC*T|
|PE2_MPX_10|CAAGCAGAAGACGGCATACGAGATAAGCTAGTGACTGGAGTTCAGACGTGTGCTCTTCCGATC*T|
|PE2_MPX_11|CAAGCAGAAGACGGCATACGAGATGTAGCCGTGACTGGAGTTCAGACGTGTGCTCTTCCGATC*T|
|PE2_MPX_12|CAAGCAGAAGACGGCATACGAGATTACAAGGTGACTGGAGTTCAGACGTGTGCTCTTCCGATC*T|



[Phos] refers to 5’ Phosphorylation; [Btn] refers to 5’ Biotine; [AmC7] refers to 3'Amine C7; bases precede by “r” refer to ribonucleotides; * refers to S-linkage between the two bases. Barcodes are identified in red. Sequences are represented in 5’ to 3’orientation.[ #] Oligonucleotide sequences © 2006-2015 Illumina, Inc. All rights reserved. 

## **Table S3. Samples Analyzed in This Study, Related to Figure 2** 

|**Name**|**Species**|**Strain**|**Condition**|**Biological**<br>**replicates**|**Protocol**|
|---|---|---|---|---|---|
|by_mono_p|_S.cerevisiae_|BY4741|monosomes|2|5PSeq|
|by_poly_p|_S.cerevisiae_|BY4741|polysomes|1|5PSeq|
|by_YPD_p|_S.cerevisiae_|BY4741|YPD|2|5PSeq|
|by_H2O2_p|_S.cerevisiae_|BY4741|5 min H2O2|2|5PSeq|
|by_chx_p|_S.cerevisiae_|BY4741|5 min CHX|2|5PSeq|
|by_sd_p|_S.cerevisiae_|BY4741|SD media|2|5PSeq|
|xrn_ypd_p|_S.cerevisiae_|xrn1∆|YPD|2|5PSeq|
|by_YPD_f|_S.cerevisiae_|BY4741|YPD|2|Random fragmented|
|by_H2O2_f|_S.cerevisiae_|BY4741|5 min H2O2|2|Random fragmented|
|by_chxt0_p|_S.cerevisiae_|BY4741|CHX at 4ºC|2|5PSeq|
|by_H2chxt5_p|_S.cerevisiae_|BY4741|5 min H2O2+ CHX at 4ºC|2|5PSeq|
|by_H2chxt30_p|_S.cerevisiae_|BY4741|30 min H2O2+ CHX at 4ºC|2|5PSeq|
|S96_sdh_p|_S.cerevisiae_|S96|SD‐His|2|5PSeq|
|S96_3AT_p|_S.cerevisiae_|S96|SD‐His+3AT|1|5PSeq|
|by_stat_p|_S.cerevisiae_|BY4741|Stationary phase|2|5PSeq|
|rny1_ypd_p|_S.cerevisiae_|rny1∆|ypd|2|5PSeq|
|rny1_H2O2_p|_S.cerevisiae_|rny1∆|5 min H2O2|2|5PSeq|
|by_ypd_i|_S.cerevisiae_|BY4741|YPD|2|5Pseq rRNA depleted|
|by_chx_i|_S.cerevisiae_|BY4741|5 min CHX|2|5Pseq rRNA depleted|
|pomb_pho|_S.pombe_|h ‐|YES|1|5PSeq|
|pomb_fra|_S.pombe_|h ‐|YES|1|Random fragmented|
|pomb_chx|_S.pombe_|h ‐|5 min CHX|2|5PSeq|
|pomb_chxN|_S.pombe_|h ‐|30 min CHX|2|5PSeq|
|pomb_fraN|_S.pombe_|h ‐|30 min CHX|2|Random fragmented|



