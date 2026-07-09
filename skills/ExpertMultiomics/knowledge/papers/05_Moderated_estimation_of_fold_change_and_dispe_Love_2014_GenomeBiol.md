Love _et al. Genome Biology_ (2014) 15:550 DOI 10.1186/s13059-014-0550-8 

## **METHOD** 

## **Open Access** 

## Moderated estimation of fold change and dispersion for RNA-seq data with DESeq2 

Michael I Love[1,2,3] , Wolfgang Huber[2] and Simon Anders[2*] 

## **Abstract** 

In comparative high-throughput sequencing assays, a fundamental task is the analysis of count data, such as read counts per gene in RNA-seq, for evidence of systematic changes across experimental conditions. Small replicate numbers, discreteness, large dynamic range and the presence of outliers require a suitable statistical approach. We present _DESeq2_ , a method for differential analysis of count data, using shrinkage estimation for dispersions and fold changes to improve stability and interpretability of estimates. This enables a more quantitative analysis focused on the strength rather than the mere presence of differential expression. The _DESeq2_ package is available at http://www. bioconductor.org/packages/release/bioc/html/DESeq2.html. 

## **Background** 

The rapid adoption of high-throughput sequencing (HTS) technologies for genomic studies has resulted in a need for statistical methods to assess quantitative differences between experiments. An important task here is the analysis of RNA sequencing (RNA-seq) data with the aim of finding genes that are differentially expressed across groups of samples. This task is general: methods for it are typically also applicable for other comparative HTS assays, including chromatin immunoprecipitation sequencing, chromosome conformation capture, or counting observed taxa in metagenomic studies. 

Besides the need to account for the specifics of count data, such as non-normality and a dependence of the variance on the mean, a core challenge is the small number of samples in typical HTS experiments – often as few as two or three replicates per condition. Inferential methods that treat each gene separately suffer here from lack of power, due to the high uncertainty of within-group variance estimates. In high-throughput assays, this limitation can be overcome by pooling information across genes, specifically, by exploiting assumptions about the similarity of the variances of different genes measured in the same experiment [1]. 

*Correspondence: sanders@fs.tum.de 2Genome Biology Unit, European Molecular Biology Laboratory, Meyerhofstrasse 1, 69117 Heidelberg, Germany Full list of author information is available at the end of the article 

Many methods for differential expression analysis of RNA-seq data perform such information sharing across genes for variance (or, equivalently, dispersion) estimation. _edgeR_ [2,3] moderates the dispersion estimate for each gene toward a common estimate across all genes, or toward a local estimate from genes with similar expression strength, using a weighted conditional likelihood. Our _DESeq_ method [4] detects and corrects dispersion estimates that are too low through modeling of the dependence of the dispersion on the average expression strength over all samples. _BBSeq_ [5] models the dispersion on the mean, with the mean absolute deviation of dispersion estimates used to reduce the influence of outliers. _DSS_ [6] uses a Bayesian approach to provide an estimate for the dispersion for individual genes that accounts for the heterogeneity of dispersion values for different genes. _baySeq_ [7] and _ShrinkBayes_ [8] estimate priors for a Bayesian model over all genes, and then provide posterior probabilities or false discovery rates (FDRs) for differential expression. 

The most common approach in the comparative analysis of transcriptomics data is to test the null hypothesis that the logarithmic fold change (LFC) between treatment and control for a gene’s expression is exactly zero, i.e., that the gene is not at all affected by the treatment. Often the goal of differential analysis is to produce a list of genes passing multiple-test adjustment, ranked by _P_ value. However, small changes, even if statistically highly significant, might not be the most interesting candidates for 

© 2014 Love et al.; licensee BioMed Central. This is an Open Access article distributed under the terms of the Creative Commons Attribution License (http://creativecommons.org/licenses/by/4.0), which permits unrestricted use, distribution, and reproduction in any medium, provided the original work is properly credited. The Creative Commons Public Domain Dedication waiver (http://creativecommons.org/publicdomain/zero/1.0/) applies to the data made available in this article, unless otherwise stated. 

Love _et al. Genome Biology_ (2014) 15:550 

Page 2 of 21 

further investigation. Ranking by fold change, on the other hand, is complicated by the noisiness of LFC estimates for genes with low counts. Furthermore, the number of genes called significantly differentially expressed depends as much on the sample size and other aspects of experimental design as it does on the biology of the experiment – and well-powered experiments often generate an overwhelmingly long list of hits [9]. We, therefore, developed a statistical framework to facilitate gene ranking and visualization based on stable estimation of effect sizes (LFCs), as well as testing of differential expression with respect to user-defined thresholds of biological significance. 

Here we present _DESeq2_ , a successor to our _DESeq_ method [4]. _DESeq2_ integrates methodological advances with several novel features to facilitate a more quantitative analysis of comparative RNA-seq data using shrinkage estimators for dispersion and fold change. We demonstrate the advantages of _DESeq2_ ’s new features by describing a number of applications possible with shrunken fold changes and their estimates of standard error, including improved gene ranking and visualization, hypothesis tests above and below a threshold, and the regularized logarithm transformation for quality assessment and clustering of overdispersed count data. We furthermore compare _DESeq2_ ’s statistical power with existing tools, revealing that our methodology has high sensitivity and precision, while controlling the false positive rate. _DESeq2_ is available [10] as an R/Bioconductor package [11]. 

## **Results and discussion** 

## **Model and normalization** 

The starting point of a _DESeq2_ analysis is a count matrix _K_ with one row for each gene _i_ and one column for each sample _j_ . The matrix entries _Kij_ indicate the number of sequencing reads that have been unambiguously mapped to a gene in a sample. Note that although we refer in this paper to counts of reads in genes, the methods presented here can be applied as well to other kinds of HTS count data. For each gene, we fit a generalized linear model (GLM) [12] as follows. 

We model read counts _Kij_ as following a negative binomial distribution (sometimes also called a gamma-Poisson distribution) with mean _μij_ and dispersion _αi_ . The mean is taken as a quantity _qij_ , proportional to the concentration of cDNA fragments from the gene in the sample, scaled by a normalization factor _sij_ , i.e., _μij_ = _sijqij_ . For many applications, the same constant _sj_ can be used for all genes in a sample, which then accounts for differences in sequencing depth between samples. To estimate these _size factors_ , the _DESeq2_ package offers the median-of-ratios method already used in _DESeq_ [4]. However, it can be advantageous to calculate gene-specific normalization factors _sij_ to account for further sources of technical biases such as differing dependence on GC content, gene length or the 

like, using published methods [13,14], and these can be supplied instead. 

We use GLMs with a logarithmic link, log2 _qij_ = � _r[x][jr][β][ir]_[, with design matrix elements] _[ x][jr]_[ and coefficients] _βir_ . In the simplest case of a comparison between two groups, such as treated and control samples, the design matrix elements indicate whether a sample _j_ is treated or not, and the GLM fit returns coefficients indicating the overall expression strength of the gene and the log2 fold change between treatment and control. The use of linear models, however, provides the flexibility to also analyze more complex designs, as is often useful in genomic studies [15]. 

## **Empirical Bayes shrinkage for dispersion estimation** 

Within-group variability, i.e., the variability between replicates, is modeled by the dispersion parameter _αi_ , which describes the variance of counts via Var _Kij_ = _μij_ + _αiμ_[2] _ij_[.] Accurate estimation of the dispersion parameter _αi_ is critical for the statistical inference of differential expression. For studies with large sample sizes this is usually not a problem. For controlled experiments, however, sample sizes tend to be smaller (experimental designs with as little as two or three replicates are common and reasonable), resulting in highly variable dispersion estimates for each gene. If used directly, these noisy estimates would compromise the accuracy of differential expression testing. 

One sensible solution is to share information across genes. In _DESeq2_ , we assume that genes of similar average expression strength have similar dispersion. We here explain the concepts of our approach using as examples a dataset by Bottomly _et al._ [16] with RNA-seq data for mice of two different strains and a dataset by Pickrell _et al._ [17] with RNA-seq data for human lymphoblastoid cell lines. For the mathematical details, see Methods. 

We first treat each gene separately and estimate genewise dispersion estimates (using maximum likelihood), which rely only on the data of each individual gene (black dots in Figure 1). Next, we determine the location parameter of the distribution of these estimates; to allow for dependence on average expression strength, we fit a smooth curve, as shown by the red line in Figure 1. This provides an accurate estimate for the expected dispersion value for genes of a given expression strength but does not represent deviations of individual genes from this overall trend. We then shrink the gene-wise dispersion estimates toward the values predicted by the curve to obtain final dispersion values (blue arrow heads). We use an empirical Bayes approach (Methods), which lets the strength of shrinkage depend (i) on an estimate of how close true dispersion values tend to be to the fit and (ii) on the degrees of freedom: as the sample size increases, the shrinkage decreases in strength, and eventually becomes negligible. Our approach therefore accounts for gene-specific 

Love _et al. Genome Biology_ (2014) 15:550 

Page 3 of 21 

**==> picture [161 x 169] intentionally omitted <==**

**==> picture [160 x 169] intentionally omitted <==**

**Figure 1 Shrinkage estimation of dispersion.** Plot of dispersion estimates over the average expression strength **(A)** for the Bottomly _et al._ [16] dataset with six samples across two groups and **(B)** for five samples from the Pickrell _et al._ [17] dataset, fitting only an intercept term. First, gene-wise MLEs are obtained using only the respective gene’s data (black dots). Then, a curve (red) is fit to the MLEs to capture the overall trend of dispersion-mean dependence. This fit is used as a prior mean for a second estimation round, which results in the final MAP estimates of dispersion (arrow heads). This can be understood as a shrinkage (along the blue arrows) of the noisy gene-wise estimates toward the consensus represented by the red line. The black points circled in blue are detected as dispersion outliers and not shrunk toward the prior (shrinkage would follow the dotted line). For clarity, only a subset of genes is shown, which is enriched for dispersion outliers. Additional file 1: Figure S1 displays the same data but with dispersions of all genes shown. MAP, maximum _a posteriori_ ; MLE, maximum-likelihood estimate. 

variation to the extent that the data provide this information, while the fitted curve aids estimation and testing in less information-rich settings. 

Our approach is similar to the one used by _DSS_ [6], in that both methods sequentially estimate a prior distribution for the true dispersion values around the fit, and then provide the maximum _a posteriori_ (MAP) as the final estimate. It differs from the previous implementation of _DESeq_ , which used the maximum of the fitted curve and the gene-wise dispersion estimate as the final estimate and tended to overestimate the dispersions (Additional file 1: Figure S2). The approach of _DESeq2_ differs from that of _edgeR_ [3], as _DESeq2_ estimates the width of the prior distribution from the data and therefore automatically controls the amount of shrinkage based on the observed properties of the data. In contrast, the default steps in _edgeR_ require a user-adjustable parameter, the _prior degrees of freedom_ , which weighs the contribution of the individual gene estimate and _edgeR_ ’s dispersion fit. 

Note that in Figure 1 a number of genes with genewise dispersion estimates below the curve have their final estimates raised substantially. The shrinkage procedure thereby helps avoid potential false positives, which can result from underestimates of dispersion. If, on the other hand, an individual gene’s dispersion is far above the distribution of the gene-wise dispersion estimates of other genes, then the shrinkage would lead to a greatly reduced final estimate of dispersion. We reasoned that in many cases, the reason for extraordinarily high dispersion of a 

gene is that it does not obey our modeling assumptions; some genes may show much higher variability than others for biological or technical reasons, even though they have the same average expression levels. In these cases, inference based on the shrunken dispersion estimates could lead to undesirable false positive calls. _DESeq2_ handles these cases by using the gene-wise estimate instead of the shrunken estimate when the former is more than 2 residual standard deviations above the curve. 

## **Empirical Bayes shrinkage for fold-change estimation** 

A common difficulty in the analysis of HTS data is the strong variance of LFC estimates for genes with low read count. We demonstrate this issue using the dataset by Bottomly _et al._ [16]. As visualized in Figure 2A, weakly expressed genes seem to show much stronger differences between the compared mouse strains than strongly expressed genes. This phenomenon, seen in most HTS datasets, is a direct consequence of dealing with _count_ data, in which ratios are inherently noisier when counts are low. This heteroskedasticity(variance of LFCs depending on mean count) complicates downstream analysis and data interpretation, as it makes effect sizes difficult to compare across the dynamic range of the data. 

_DESeq2_ overcomes this issue by shrinking LFC estimates toward zero in a manner such that shrinkage is stronger when the available information for a gene is low, which may be because counts are low, dispersion is high or there are few degrees of freedom. We again employ an empirical Bayes procedure: we first perform 

Love _et al. Genome Biology_ (2014) 15:550 

Page 4 of 21 

**==> picture [284 x 326] intentionally omitted <==**

**Figure 2 Effect of shrinkage on logarithmic fold change estimates.** Plots of the **(A)** MLE (i.e., no shrinkage) and **(B)** MAP estimate (i.e., with shrinkage) for the LFCs attributable to mouse strain, over the average expression strength for a ten vs eleven sample comparison of the Bottomly _et al._ [16] dataset. Small triangles at the top and bottom of the plots indicate points that would fall outside of the plotting window. Two genes with similar mean count and MLE logarithmic fold change are highlighted with green and purple circles. **(C)** The counts (normalized by size factors _sj_ ) for these genes reveal low dispersion for the gene in green and high dispersion for the gene in purple. **(D)** Density plots of the likelihoods (solid lines, scaled to integrate to 1) and the posteriors (dashed lines) for the green and purple genes and of the prior (solid black line): due to the higher dispersion of the purple gene, its likelihood is wider and less peaked (indicating less information), and the prior has more influence on its posterior than for the green gene. The stronger curvature of the green posterior at its maximum translates to a smaller reported standard error for the MAP LFC estimate (horizontal error bar). adj., adjusted; LFC, logarithmic fold change; MAP, maximum _a posteriori_ ; MLE, maximum-likelihood estimate. 

ordinary GLM fits to obtain maximum-likelihood estimates (MLEs) for the LFCs and then fit a zero-centered normal distribution to the observed distribution of MLEs over all genes. This distribution is used as a prior on LFCs in a second round of GLM fits, and the MAP estimates are kept as final estimates of LFC. Furthermore, a standard error for each estimate is reported, which is derived from the posterior’s curvature at its maximum (see Methods for details). These shrunken LFCs and their standard errors are used in the Wald tests for differential expression described in the next section. 

The resulting MAP LFCs are biased toward zero in a manner that removes the problem of exaggerated LFCs for low counts. As Figure 2B shows, the strongest LFCs are no longer exhibited by genes with weakest expression. Rather, the estimates are more evenly spread around zero, and 

for very weakly expressed genes (with less than one read per sample on average), LFCs hardly deviate from zero, reflecting that accurate LFC estimates are not possible here. 

The strength of shrinkage does not depend simply on the mean count, but rather on the amount of information available for the fold change estimation (as indicated by the observed Fisher information; see Methods). Two genes with equal expression strength but different dispersions will experience a different amount of shrinkage (Figure 2C,D). The shrinkage of LFC estimates can be described as a bias-variance trade-off [18]: for genes with little information for LFC estimation, a reduction of the strong variance is bought at the cost of accepting a bias toward zero, and this can result in an overall reduction in mean squared error, e.g., when comparing to LFC 

Love _et al. Genome Biology_ (2014) 15:550 

Page 5 of 21 

estimates from a new dataset. Genes with high information for LFC estimation will have, in our approach, LFCs with both low bias and low variance. Furthermore, as the degrees of freedom increase, and the experiment provides more information for LFC estimation, the shrunken estimates will converge to the unshrunken estimates. We note that other Bayesian efforts toward moderating fold changes for RNA-seq include hierarchical models [8,19] and the _GFOLD_ (or generalized fold change) tool [20], which uses a posterior distribution of LFCs. 

The shrunken MAP LFCs offer a more reproducible quantification of transcriptional differences than standard MLE LFCs. To demonstrate this, we split the Bottomly _et al._ samples equally into two groups, I and II, such that each group contained a balanced split of the strains, simulating a scenario where an experiment (samples in group I) is performed, analyzed and reported, and then independently replicated (samples in group II). Within each group, we estimated LFCs between the strains and compared between groups I and II, using the MLE LFCs (Figure 3A) and using the MAP LFCs (Figure 3B). Because the shrinkage moves large LFCs that are not well supported by the data toward zero, the agreement between the two independent sample groups increases considerably. Therefore, shrunken fold-change estimates offer a more reliable basis for quantitative conclusions than normal MLEs. 

This makes shrunken LFCs also suitable for ranking genes, e.g., to prioritize them for follow-up experiments. For example, if we sort the genes in the two sample groups of Figure 3 by unshrunken LFC estimates, and consider the 100 genes with the strongest up- or down-regulation in group I, we find only 21 of these again among the top 100 up- or down-regulated genes in group II. However, if 

we rank the genes by shrunken LFC estimates, the overlap improves to 81 of 100 genes (Additional file 1: Figure S3). 

A simpler often used method is to add a fixed number (pseudocount) to all counts before forming ratios. However, this requires the choice of a tuning parameter and only reacts to one of the sources of uncertainty, low counts, but not to gene-specific dispersion differences or sample size. We demonstrate this in the _Benchmarks_ section below. 

## **Hypothesis tests for differential expression** 

After GLMs are fit for each gene, one may test whether each model coefficient differs significantly from zero. _DESeq2_ reports the standard error for each shrunken LFC estimate, obtained from the curvature of the coefficient’s posterior (dashed lines in Figure 2D) at its maximum. For significance testing, _DESeq2_ uses a Wald test: the shrunken estimate of LFC is divided by its standard error, resulting in a _z_ -statistic, which is compared to a standard normal distribution. (See Methods for details.) The Wald test allows testing of individual coefficients, or contrasts of coefficients, without the need to fit a reduced model as with the likelihood ratio test, though the likelihood ratio test is also available as an option in _DESeq2_ . The Wald test _P_ values from the subset of genes that pass an independent filtering step, described in the next section, are adjusted for multiple testing using the procedure of Benjamini and Hochberg [21]. 

## **Automatic independent filtering** 

Due to the large number of tests performed in the analysis of RNA-seq and other genome-wide experiments, the multiple testing problem needs to be addressed. A popular objective is control or estimation of the FDR. Multiple 

**==> picture [284 x 148] intentionally omitted <==**

**Figure 3 Stability of logarithmic fold changes.** _DESeq2_ is run on equally split halves of the data of Bottomly _et al._ [16], and the LFCs from the halves are plotted against each other. **(A)** MLEs, i.e., without LFC shrinkage. **(B)** MAP estimates, i.e., with shrinkage. Points in the top left and bottom right quadrants indicate genes with a change of sign of LFC. Red points indicate genes with adjusted _P_ value _<_ 0.1. The legend displays the root-mean-square error of the estimates in group I compared to those in group II. LFC, logarithmic fold change; MAP, maximum _a posteriori_ ; MLE, maximum-likelihood estimate; RMSE, root-mean-square error. 

Love _et al. Genome Biology_ (2014) 15:550 

Page 6 of 21 

testing adjustment tends to be associated with a loss of power, in the sense that the FDR for a set of genes is often higher than the individual _P_ values of these genes. However, the loss can be reduced if genes that have little or no chance of being detected as differentially expressed are omitted from the testing, provided that the criterion for omission is independent of the test statistic under the null hypothesis [22] (see Methods). _DESeq2_ uses the average expression strength of each gene, across all samples, as its filter criterion, and it omits all genes with mean normalized counts below a filtering threshold from multiple testing adjustment. _DESeq2_ by default will choose a threshold that maximizes the number of genes found at a user-specified target FDR. In Figures 2A,B and 3, genes found in this way to be significant at an estimated FDR of 10% are depicted in red. Depending on the distribution of the mean normalized counts, the resulting increase in power can be substantial, sometimes making the difference in whether or not any differentially expressed genes are detected. 

## **Hypothesis tests with thresholds on effect size** 

## _**Specifying minimum effect size**_ 

Most approaches to testing for differential expression, including the default approach of _DESeq2_ , test against the null hypothesis of _zero_ LFC. However, if any biological processes are genuinely affected by the difference in experimental treatment, this null hypothesis implies that the gene under consideration is _perfectly_ decoupled from these processes. Due to the high interconnectedness of cells’ regulatory networks, this hypothesis is, in fact, implausible, and arguably wrong for many if not most genes. Consequently, with sufficient sample size, even genes with a very small but non-zero LFC will eventually be detected as differentially expressed. A change should therefore be of sufficient magnitude to be considered _biologically significant_ . For small-scale experiments, statistical significance is often a much stricter requirement than biological significance, thereby relieving the researcher from the need to decide on a threshold for biological significance. 

For well-powered experiments, however, a statistical test against the conventional null hypothesis of zero LFC may report genes with statistically significant changes that are so weak in effect strength that they could be considered irrelevant or distracting. A common procedure is to disregard genes whose estimated LFC _βir_ is below some threshold, | _βir_ | ≤ _θ_ . However, this approach loses the benefit of an easily interpretable FDR, as the reported _P_ value and adjusted _P_ value still correspond to the test of _zero_ LFC. It is therefore desirable to include the threshold in the statistical testing procedure directly, i.e., not to filter post hoc on a reported fold-change _estimate_ , but rather to evaluate statistically directly whether there 

is sufficient evidence that the LFC is above the chosen threshold. 

_DESeq2_ offers tests for composite null hypotheses of the form | _βir_ | ≤ _θ_ , where _βir_ is the shrunken LFC from the estimation procedure described above. (See Methods for details.) Figure 4A demonstrates how such a thresholded test gives rise to a curved decision boundary: to reach significance, the estimated LFC has to exceed the specified threshold by an amount that depends on the available information. We note that related approaches to generate gene lists that satisfy both statistical and biological significance criteria have been previously discussed for microarray data [23] and recently for sequencing data [19]. 

## _**Specifying maximum effect size**_ 

Sometimes, a researcher is interested in finding genes that are not, or only very weakly, affected by the treatment or experimental condition. This amounts to a setting similar to the one just discussed, but the roles of the null and alternative hypotheses are swapped. We are here asking for evidence of the effect being weak, not for evidence of the effect being zero, because the latter question is rarely tractable. The meaning of _weak_ needs to be quantified for the biological question at hand by choosing a suitable threshold _θ_ for the LFC. For such analyses, _DESeq2_ offers a test of the composite null hypothesis | _βir_ | ≥ _θ_ , which will report genes as significant for which there is evidence that their LFC is weaker than _θ_ . Figure 4B shows the outcome of such a test. For genes with very low read count, even an estimate of zero LFC is not significant, as the large uncertainty of the estimate does not allow us to exclude that the gene may in truth be more than weakly affected by the experimental condition. Note the lack of LFC shrinkage: to find genes with weak differential expression, _DESeq2_ requires that the LFC shrinkage has been disabled. This is because the zero-centered prior used for LFC shrinkage embodies a _prior_ belief that LFCs tend to be small, and hence is inappropriate here. 

## **Detection of count outliers** 

Parametric methods for detecting differential expression can have gene-wise estimates of LFC overly influenced by individual outliers that do not fit the distributional assumptions of the model [24]. An example of such an outlier would be a gene with single-digit counts for all samples, except one sample with a count in the thousands. As the aim of differential expression analysis is typically to find _consistently_ up- or down-regulated genes, it is useful to consider diagnostics for detecting individual observations that overly influence the LFC estimate and _P_ value for a gene. A standard outlier diagnostic is Cook’s distance [25], which is defined within each gene for each sample as the scaled distance that the coefficient vector, 

Love _et al. Genome Biology_ (2014) 15:550 

Page 7 of 21 

**==> picture [284 x 131] intentionally omitted <==**

**Figure 4 Hypothesis testing involving non-zero thresholds.** Shown are plots of the estimated fold change over average expression strength (“minus over average”, or MA-plots) for a ten vs eleven comparison using the Bottomly _et al._ [16] dataset, with highlighted points indicating low adjusted _P_ values. The alternate hypotheses are that logarithmic (base 2) fold changes are **(A)** greater than 1 in absolute value or **(B)** less than 1 in absolute value. adj., adjusted. 

_β_ ⃗ _i_ , of a linear model or GLM would move if the sample were removed and the model refit. 

_DESeq2_ flags, for each gene, those samples that have a Cook’s distance greater than the 0.99 quantile of the _F(p_ , _m_ − _p)_ distribution, where _p_ is the number of model parameters including the intercept, and _m_ is the number of samples. The use of the _F_ distribution is motivated by the heuristic reasoning that removing a single sample should not move the vector _β_[⃗] _i_ outside of a 99% confidence region around _β_[⃗] _i_ fit using all the samples [25]. However, if there are two or fewer replicates for a condition, these samples do not contribute to outlier detection, as there are insufficient replicates to determine outlier status. 

How should one deal with flagged outliers? In an experiment with many replicates, discarding the outlier and proceeding with the remaining data might make best use of the available data. In a small experiment with few samples, however, the presence of an outlier can impair inference regarding the affected gene, and merely ignoring the outlier may even be considered data cherry-picking – and therefore, it is more prudent to exclude the whole gene from downstream analysis. 

Hence, _DESeq2_ offers two possible responses to flagged outliers. By default, outliers in conditions with six or fewer replicates cause the whole gene to be flagged and removed from subsequent analysis, including _P_ value adjustment for multiple testing. For conditions that contain seven or more replicates, _DESeq2_ replaces the outlier counts with an imputed value, namely the trimmed mean over all samples, scaled by the size factor, and then re-estimates the dispersion, LFCs and _P_ values for these genes. As the outlier is replaced with the value predicted by the null hypothesis of no differential expression, this is a more conservative choice than simply omitting the outlier. When there are many degrees of freedom, the second approach avoids discarding genes that might contain true differential expression. 

Additional file 1: Figure S4 displays the outlier replacement procedure for a single gene in a seven by seven comparison of the Bottomly _et al._ [16] dataset. While the original fitted means are heavily influenced by a single sample with a large count, the corrected LFCs provide a better fit to the majority of the samples. 

## **Regularized logarithm transformation** 

For certain analyses, it is useful to transform data to render them homoskedastic. As an example, consider the task of assessing sample similarities in an unsupervised manner using a clustering or ordination algorithm. For RNAseq data, the problem of heteroskedasticity arises: if the data are given to such an algorithm on the original count scale, the result will be dominated by highly expressed, highly variable genes; if logarithm-transformed data are used, undue weight will be given to weakly expressed genes, which show exaggerated LFCs, as discussed above. Therefore, we use the shrinkage approach of _DESeq2_ to implement a _regularized logarithm_ transformation (rlog), which behaves similarly to a log2 transformation for genes with high counts, while shrinking together the values for different samples for genes with low counts. It therefore avoids a commonly observed property of the standard logarithm transformation, the spreading apart of data for genes with low counts, where random noise is likely to dominate any biologically meaningful signal. When we consider the variance of each gene, computed across samples, these variances are stabilized – i.e., approximately the same, or homoskedastic – after the rlog transformation, while they would otherwise strongly depend on the mean counts. It thus facilitates multivariate visualization and ordinations such as clustering or principal component analysis that tend to work best when the variables have similar dynamic range. Note that while the rlog transformation builds upon on our LFC shrinkage approach, it is distinct from and not part of the statistical inference 

Love _et al. Genome Biology_ (2014) 15:550 

Page 8 of 21 

procedure for differential expression analysis described above, which employs the raw counts, not transformed data. 

The rlog transformation is calculated by fitting for each gene a GLM with a baseline expression (i.e., intercept only) and, computing for each sample, shrunken LFCs with respect to the baseline, using the same empirical Bayes procedure as before (Methods). Here, however, the sample covariate information (e.g. treatment or control) is not used, so that all samples are treated equally. The rlog transformation accounts for variation in sequencing depth across samples as it represents the logarithm of _qij_ after accounting for the size factors _sij_ . This is in contrast to the variance-stabilizing transformation (VST) for overdispersed counts introduced in _DESeq_ [4]: while the VST is also effective at stabilizing variance, it does not directly take into account differences in size factors; and in datasets with large variation in sequencing depth (dynamic range of size factors ≳4) we observed undesirable artifacts in the performance of the VST. A disadvantage of the rlog 

transformation with respect to the VST is, however, that the ordering of genes within a sample will change if neighboring genes undergo shrinkage of different strength. As with the VST, the value of rlog _(Kij)_ for large counts is approximately equal to log2 _(Kij/sj)_ . Both the rlog transformation and the VST are provided in the _DESeq2_ package. 

We demonstrate the use of the rlog transformation on the RNA-seq dataset of Hammer _et al._ [26], wherein RNA was sequenced from the dorsal root ganglion of rats that had undergone spinal nerve ligation and controls, at 2 weeks and at 2 months after the ligation. The count matrix for this dataset was downloaded from the ReCount online resource [27]. This dataset offers more subtle differences between conditions than the Bottomly _et al._ [16] dataset. Figure 5 provides diagnostic plots of the normalized counts under the ordinary logarithm with a pseudocount of 1 and the rlog transformation, showing that the rlog both stabilizes the variance through the range of the mean of counts and helps to find meaningful patterns in the data. 

**==> picture [284 x 296] intentionally omitted <==**

**Figure 5 Variance stabilization and clustering after rlog transformation.** Two transformations were applied to the counts of the Hammer _et al._ [26] dataset: the logarithm of normalized counts plus a pseudocount, i.e. _f (Kij)_ = log2 _(Kij/sj_ + 1 _)_ , and the rlog. The gene-wise standard deviation of transformed values is variable across the range of the mean of counts using the logarithm **(A)** , while relatively stable using the rlog **(B)** . A hierarchical clustering on Euclidean distances and complete linkage using the rlog **(D)** transformed data clusters the samples into the groups defined by treatment and time, while using the logarithm-transformed counts **(C)** produces a more ambiguous result. sd, standard deviation. 

Love _et al. Genome Biology_ (2014) 15:550 

Page 9 of 21 

## **Gene-level analysis** 

We here present _DESeq2_ for the analysis of per-gene counts, i.e., the total number of reads that can be uniquely assigned to a gene. In contrast, several algorithms [28,29] work with probabilistic assignments of reads to transcripts, where multiple, overlapping transcripts can originate from each gene. It has been noted that the total read count approach can result in false detection of differential expression when in fact only transcript isoform lengths change, and even in a wrong sign of LFCs in extreme cases [28]. However, in our benchmark, discussed in the following section, we found that LFC sign disagreements between total read count and probabilistic-assignmentbased methods were rare for genes that were differentially expressed according to either method (Additional file 1: Figure S5). Furthermore, if estimates for average transcript length are available for the conditions, these can be incorporated into the _DESeq2_ framework as gene- and sample-specific normalization factors. In addition, the approach used in _DESeq2_ can be extended to isoformspecific analysis, either through generalized linear modeling at the exon level with a gene-specific mean as in the _DEXSeq_ package [30] or through counting evidence for alternative isoforms in splice graphs [31,32]. In fact, the latest release version of _DEXSeq_ now uses _DESeq2_ as its inferential engine and so offers shrinkage estimation of dispersion and effect sizes for an exon-level analysis, too. 

## **Comparative benchmarks** 

To assess how well _DESeq2_ performs for standard analyses in comparison to other current methods, we used a combination of simulations and real data. The negative-binomial-based approaches compared were _DESeq (old)_ [4], _edgeR_ [33], _edgeR_ with the robust option [34], _DSS_ [6] and _EBSeq_ [35]. Other methods compared were the _voom_ normalization method followed by linear modeling using the _limma_ package [36] and the _SAMseq_ permutation method of the _samr_ package [24]. For the benchmarks using real data, the _Cuffdiff 2_ [28] method of the Cufflinks suite was included. For version numbers of the software used, see Additional file 1: Table S3. For all algorithms returning _P_ values, the _P_ values from genes with non-zero sum of read counts across samples were adjusted using the Benjamini–Hochberg procedure [21]. 

## _**Benchmarks through simulation**_ 

**Sensitivity and precision** We simulated datasets of 10,000 genes with negative binomial distributed counts. To simulate data with realistic moments, the mean and dispersions were drawn from the joint distribution of means and gene-wise dispersion estimates from the Pickrell _et al._ data, fitting only an intercept term. 

These datasets were of varying total sample size ( _m_ ∈ {6, 8, 10, 20}), and the samples were split into two equalsized groups; 80% of the simulated genes had no true differential expression, while for 20% of the genes, true fold changes of 2, 3 and 4 were used to generate counts across the two groups, with the direction of fold change chosen randomly. The simulated differentially expressed genes were chosen uniformly at random among all the genes, throughout the range of mean counts. MA-plots of the true fold changes used in the simulation and the observed fold changes induced by the simulation for one of the simulation settings are shown in Additional file 1: Figure S6. 

Algorithms’ performance in the simulation benchmark was assessed by their sensitivity and precision. The sensitivity was calculated as the fraction of genes with adjusted _P_ value _<_ 0.1 among the genes with true differences between group means. The precision was calculated as the fraction of genes with true differences between group means among those with adjusted _P_ value _<_ 0.1. The sensitivity is plotted over 1 − precision, or the FDR, in Figure 6. _DESeq2_ , and also _edgeR_ , often had the highest sensitivity of the algorithms that controlled type-I error in the sense that the actual FDR was at or below 0.1, the threshold for adjusted _P_ values used for calling differentially expressed genes. _DESeq2_ had higher sensitivity compared to the other algorithms, particularly for small fold change (2 or 3), as was also found in benchmarks performed by Zhou _et al._ [34]. For larger sample sizes and larger fold changes the performance of the various algorithms was more consistent. 

The overly conservative calling of the old _DESeq_ tool can be observed, with reduced sensitivity compared to the other algorithms and an actual FDR less than the nominal value of 0.1. We note that _EBSeq_ version 1.4.0 by default removes low-count genes – whose 75% quantile of normalized counts is less than ten – before calling differential expression. The sensitivity of algorithms on the simulated data across a range of the mean of counts are more closely compared in Additional file 1: Figure S9. 

**Outlier sensitivity** We used simulations to compare the sensitivity and specificity of _DESeq2_ ’s outlier handling approach to that of _edgeR_ , which was recently added to the software and published while this manuscript was under review. _edgeR_ now includes an optional method to handle outliers by iteratively refitting the GLM after down-weighting potential outlier counts [34]. The simulations, summarized in Additional file 1: Figure S10, indicated that both approaches to outliers nearly recover the performance on an outlier-free dataset, though _edgeRrobust_ had slightly higher actual than nominal FDR, as seen in Additional file 1: Figure S11. 

Love _et al. Genome Biology_ (2014) 15:550 

Page 10 of 21 

**==> picture [341 x 246] intentionally omitted <==**

**Figure 6 Sensitivity and precision of algorithms across combinations of sample size and effect size.** _DESeq2_ and _edgeR_ often had the highest sensitivity of those algorithms that controlled the FDR, i.e., those algorithms which fall on or to the left of the vertical black line. For a plot of sensitivity against false positive rate, rather than FDR, see Additional file 1: Figure S8, and for the dependence of sensitivity on the mean of counts, see Additional file 1: Figure S9. Note that _EBSeq_ filters low-count genes (see main text for details). 

**Precision of fold change estimates** We benchmarked the _DESeq2_ approach of using an empirical prior to achieve shrinkage of LFC estimates against two competing approaches: the _GFOLD_ method, which can analyze experiments without replication [20] and can also handle experiments with replicates, and the _edgeR_ package, which provides a pseudocount-based shrinkage termed _predictive LFCs_ . Results are summarized in Additional file 1: Figures S12–S16. _DESeq2_ had consistently low rootmean-square error and mean absolute error across a range of sample sizes and models for a distribution of true LFCs. _GFOLD_ had similarly low error to _DESeq2_ over all genes; however, when focusing on differentially expressed genes, it performed worse for larger sample sizes. _edgeR_ with default settings had similarly low error to _DESeq2_ when focusing only on the differentially expressed genes, but had higher error over all genes. 

**Clustering** We compared the performance of the rlog transformation against other methods of transformation or distance calculation in the recovery of simulated clusters. The adjusted Rand index [37] was used to compare a hierarchical clustering based on various distances with the true cluster membership. We tested the Euclidean distance for normalized counts, logarithm of normalized counts plus a pseudocount of 1, rlog-transformed counts and VST counts. In addition we compared these Euclidean 

distances with the Poisson distance implemented in the _PoiClaClu_ package [38], and a distance implemented internally in the _plotMDS_ function of _edgeR_ (though not the default distance, which is similar to the logarithm of normalized counts). The results, shown in Additional file 1: Figure S17, revealed that when the size factors were equal for all samples, the Poisson distance and the Euclidean distance of rlog-transformed or VST counts outperformed other methods. However, when the size factors were not equal across samples, the rlog approach generally outperformed the other methods. Finally, we note that the rlog transformation provides normalized data, which can be used for a variety of applications, of which distance calculation is one. 

## _**Benchmark for RNA sequencing data**_ 

While simulation is useful to verify how well an algorithm behaves with idealized theoretical data, and hence can verify that the algorithm performs as expected under its own assumptions, simulations cannot inform us how well the theory fits reality. With RNA-seq data, there is the complication of not knowing fully or directly the underlying truth; however, we can work around this limitation by using more indirect inference, explained below. 

In the following benchmarks, we considered three performance metrics for differential expression calling: the false positive rate (or 1 minus the specificity), sensitivity 

Love _et al. Genome Biology_ (2014) 15:550 

Page 11 of 21 

and precision. We can obtain meaningful estimates of specificity from looking at datasets where we believe all genes fall under the null hypothesis of no differential expression [39]. Sensitivity and precision are more difficult to estimate, as they require independent knowledge of those genes that are differentially expressed. To circumvent this problem, we used experimental reproducibility on independent samples (though from the same dataset) as a proxy. We used a dataset with large numbers of replicates in both of two groups, where we expect that truly differentially expressed genes exist. We repeatedly split this dataset into an evaluation set and a larger verification set, and compared the calls from the evaluation set with the calls from the verification set, which were taken as truth. It is important to keep in mind that the calls from the verification set are only an approximation of the true differential state, and the approximation error has a systematic and a stochastic component. The stochastic error becomes small once the sample size of the verification set is large enough. For the systematic errors, our benchmark assumes that these affect all algorithms more or less equally and do not markedly change the ranking of the algorithms. 

**False positive rate** To evaluate the false positive rate of the algorithms, we considered mock comparisons from a dataset with many samples and no known condition dividing the samples into distinct groups. We used the RNA-seq data of Pickrell _et al._ [17] for lymphoblastoid cell lines derived from unrelated Nigerian individuals. We chose a set of 26 RNA-seq samples of the same read length (46 base pairs) from male individuals. We randomly drew without replacement ten samples from the set to compare five against five, and this process was repeated 30 times. We estimated the false positive rate associated with a critical value of 0.01 by dividing the number of _P_ values less than 0.01 by the total number of tests; genes with zero sum of read counts across samples were excluded. The results over the 30 replications, summarized in Figure 7, indicated that all algorithms generally controlled the number of false positives. _DESeq (old)_ and _Cuffdiff 2_ appeared overly conservative in this analysis, not using up their type-I error budget. 

**Sensitivity** To obtain an impression of the sensitivity of the algorithms, we considered the Bottomly _et al._ [16] dataset, which contains ten and eleven replicates of two different, genetically homogeneous mice strains. This allowed for a split of three vs three for the evaluation set and seven vs eight for the verification set, which were balanced across the three experimental batches. Random splits were replicated 30 times. Batch information was not provided to the _DESeq (old)_ , _DESeq2_ , _DSS_ , _edgeR_ or _voom_ algorithms, which can accommodate complex 

**==> picture [215 x 130] intentionally omitted <==**

**Figure 7 Benchmark of false positive calling.** Shown are estimates of _P(P_ value _<_ 0.01 _)_ under the null hypothesis. The FPR is the number of _P_ values less than 0.01 divided by the total number of tests, from randomly selected comparisons of five vs five samples from the Pickrell _et al._ [17] dataset, with no known condition dividing the samples. Type-I error control requires that the tool does not substantially exceed the nominal value of 0.01 (black line). _EBSeq_ results were not included in this plot as it returns posterior probabilities, which unlike _P_ values are not expected to be uniformly distributed under the null hypothesis. FPR, false positive rate. 

experimental designs, to have comparable calls across all algorithms. 

We rotated though each algorithm to determine the calls of the verification set. For a given algorithm’s verification set calls, we tested the evaluation set calls of every algorithm. We used this approach rather than a consensus-based method, as we did not want to favor or disfavor any particular algorithm or group of algorithms. Sensitivity was calculated as in the simulation benchmark, now with true differential expression defined by an adjusted _P_ value _<_ 0.1 in the larger verification set, as diagrammed in Additional file 1: Figure S18. Figure 8 displays the estimates of sensitivity for each algorithm pair. 

The ranking of algorithms was generally consistent regardless of which algorithm was chosen to determine calls in the verification set. _DESeq2_ had comparable sensitivity to _edgeR_ and _voom_ though less than _DSS_ . The median sensitivity estimates were typically between 0.2 and 0.4 for all algorithms. That all algorithms had relatively low median sensitivity can be explained by the small sample size of the evaluation set and the fact that increasing the sample size in the verification set increases power. It was expected that the permutation-based _SAMseq_ method would rarely produce adjusted _P_ value _<_ 0.1 in the evaluation set, because the three vs three comparison does not enable enough permutations. 

**Precision** Another important consideration from the perspective of an investigator is the precision, or fraction of true positives in the set of genes which pass the adjusted _P_ value threshold. This can also be reported as 

Love _et al. Genome Biology_ (2014) 15:550 

Page 12 of 21 

**==> picture [468 x 343] intentionally omitted <==**

**Figure 8 Sensitivity estimated from experimental reproducibility.** Each algorithm’s sensitivity in the evaluation set (box plots) is evaluated using the calls of each other algorithm in the verification set (panels with grey label). 

1 − FDR. Again, ‘true’ differential expression was defined by an adjusted _P_ value _<_ 0.1 in the larger verification set. The estimates of precision are displayed in Figure 9, where we can see that _DESeq2_ often had the second highest median precision, behind _DESeq (old)_ . We can also see that algorithms with higher median sensitivity, e.g., _DSS_ , were generally associated here with lower median precision. The rankings differed significantly when _Cuffdiff 2_ was used to determine the verification set calls. This is likely due to the additional steps _Cuffdiff 2_ performed to deconvolve changes in isoform-level abundance from gene-level abundance, which apparently came at the cost of lower precision when compared against its own verification set calls. 

To compare the sensitivity and precision results further, we calculated the precision of algorithms along a grid of nominal adjusted _P_ values (Additional file 1: Figure S19). We then found the nominal adjusted _P_ value for each algorithm, which resulted in a median actual precision of 0.9 (FDR = 0.1). Having thus calibrated each algorithm to 

a target FDR, we evaluated the sensitivity of calling, as shown in Additional file 1: Figure S20. As expected, here the algorithms performed more similarly to each other. This analysis revealed that, for a given target precision, _DESeq2_ often was among the top algorithms by median sensitivity, though the variability across random replicates was larger than the differences between algorithms. 

The absolute number of calls for the evaluation and verification sets can be seen in Additional file 1: Figures S21 and S22, which mostly matched the order seen in the sensitivity plot of Figure 8. Additional file 1: Figures S23 and S24 provide heat maps and clustering based on the Jaccard index of calls for one replicate of the evaluation and verification sets, indicating a large overlap of calls across the different algorithms. 

In summary, the benchmarking tests showed that _DESeq2_ effectively controlled type-I errors, maintaining a median false positive rate just below the chosen critical value in a mock comparison of groups of samples randomly chosen from a larger pool. For both simulation and 

Love _et al. Genome Biology_ (2014) 15:550 

Page 13 of 21 

**==> picture [468 x 343] intentionally omitted <==**

**Figure 9 Precision estimated from experimental reproducibility.** Each algorithm’s precision in the evaluation set (box plots) is evaluated using the calls of each other algorithm in the verification set (panels with grey label). 

analysis of real data, _DESeq2_ often achieved the highest sensitivity of those algorithms that controlled the FDR. 

## **Conclusions** 

_DESeq2_ offers a comprehensive and general solution for gene-level analysis of RNA-seq data. Shrinkage estimators substantially improve the stability and reproducibility of analysis results compared to maximum-likelihood-based solutions. Empirical Bayes priors provide automatic control of the amount of shrinkage based on the amount of information for the estimated quantity available in the data. This allows _DESeq2_ to offer consistent performance over a large range of data types and makes it applicable for small studies with few replicates as well as for large observational studies. _DESeq2_ ’s heuristics for outlier detection help to recognize genes for which the modeling assumptions are unsuitable and so avoids type-I errors caused by these. The embedding of these strategies in the framework of GLMs enables the treatment of both simple and complex designs. 

A critical advance is the shrinkage estimator for fold changes for differential expression analysis, which offers a sound and statistically well-founded solution to the practically relevant problem of comparing fold change across the wide dynamic range of RNA-seq experiments. This is of value for many downstream analysis tasks, including the ranking of genes for follow-up studies and association of fold changes with other variables of interest. In addition, the rlog transformation, which implements shrinkage of fold changes on a per-sample basis, facilitates visualization of differences, for example in heat maps, and enables the application of a wide range of techniques that require homoskedastic input data, including machine-learning or ordination techniques such as principal component analysis and clustering. 

_DESeq2_ hence offers to practitioners a wide set of features with state-of-the-art inferential power. Its use cases are not limited to RNA-seq data or other transcriptomics assays; rather, many kinds of high-throughput count data can be used. Other areas for which _DESeq_ or _DESeq2_ 

Love _et al. Genome Biology_ (2014) 15:550 

Page 14 of 21 

have been used include chromatin immunoprecipitation sequencing assays (e.g., [40]; see also the _DiffBind_ package [41,42]), barcode-based assays (e.g., [43]), metagenomics data (e.g., [44]), ribosome profiling [45] and CRISPR/Caslibrary assays [46]. Finally, the _DESeq2_ package is integrated well in the Bioconductor infrastructure [11] and comes with extensive documentation, including a vignette that demonstrates a complete analysis step by step and discusses advanced use cases. 

## **Materials and methods** 

A summary of the notation used in the following section is provided in Additional file 1: Table S1. 

matrix, because the base level will not undergo shrinkage while the other levels do. 

To recover the desirable symmetry between all levels, _DESeq2_ uses _expanded design matrices_ , which include an indicator variable for _each_ level of each factor, in addition to an intercept column (i.e., none of the levels is absorbed into the intercept). While such a design matrix no longer has full rank, a unique solution exists because the zero-centered prior distribution (see below) provides regularization. For dispersion estimation and for estimating the width of the LFC prior, standard design matrices are used. 

## **Contrasts** 

## **Model and normalization** 

The read count _Kij_ for gene _i_ in sample _j_ is described with a GLM of the negative binomial family with a logarithmic link: 

**==> picture [219 x 17] intentionally omitted <==**

**==> picture [43 x 9] intentionally omitted <==**

**==> picture [220 x 22] intentionally omitted <==**

For notational simplicity, the equations here use the natural logarithm as the link function, though the _DESeq2_ software reports estimated model coefficients and their estimated standard errors on the log2 scale. 

By default, the normalization constants _sij_ are considered constant within a sample, _sij_ = _sj_ , and are estimated with the median-of-ratios method previously described and used in _DESeq_ [4] and _DEXSeq_ [30]: 

**==> picture [188 x 38] intentionally omitted <==**

Alternatively, the user can supply normalization constants _sij_ calculated using other methods (e.g., using _cqn_ [13] or _EDASeq_ [14]), which may differ from gene to gene. 

## **Expanded design matrices** 

For consistency with our software’s documentation, in the following text we will use the terminology of the _R_ statistical language. In linear modeling, a categorical variable or _factor_ can take on two or more values or _levels_ . In standard design matrices, one of the values is chosen as a reference value or _base level_ and absorbed into the intercept. In standard GLMs, the choice of base level does not influence the values of contrasts (LFCs). This, however, is no longer the case in our approach using ridge-regressionlike shrinkage on the coefficients (described below), when factors with more than two levels are present in the design 

Contrasts between levels and standard errors of such contrasts can be calculated as they would in the standard design matrix case, i.e., using: 

**==> picture [220 x 14] intentionally omitted <==**

**==> picture [220 x 14] intentionally omitted <==**

⃗ where _c_ represents a numeric contrast, e.g., 1 and −1 specifying the numerator and denominator of a simple two-level contrast, and _�i_ = Cov _(β_[⃗] _i)_ , defined below. 

## **Estimation of dispersions** 

We assume the dispersion parameter _αi_ follows a lognormal prior distribution that is centered around a trend that depends on the gene’s mean normalized read count: 

**==> picture [220 x 13] intentionally omitted <==**

Here, _α_ tr is a function of the gene’s mean normalized count, 

**==> picture [66 x 29] intentionally omitted <==**

It describes the mean-dependent expectation of the prior. _σ_ d is the width of the prior, a hyperparameter describing how much the individual genes’ true dispersions scatter around the trend. For the trend function, we use the same parametrization as we used for _DEXSeq_ [30], namely, 

**==> picture [220 x 21] intentionally omitted <==**

We get final dispersion estimates from this model in three steps, which implement a computationally fast approximation to a full empirical Bayes treatment. We first use the count data for each gene separately to get preliminary gene-wise dispersion estimates _αi_[gw] by maximum-likelihood estimation. Then, we fit the dispersion trend _α_ tr. Finally, we combine the likelihood with the trended prior to get maximum _a posteriori_ (MAP) values as final dispersion estimates. Details for the three steps follow. 

Love _et al. Genome Biology_ (2014) 15:550 

Page 15 of 21 

**Gene-wise dispersion estimates** To get a gene-wise dispersion estimate for a gene _i_ , we start by fitting a negative binomial GLM without an LFC prior for the design matrix _X_ to the gene’s count data. This GLM uses a rough method-of-moments estimate of dispersion, based on the within-group variances and means. The initial GLM is necessary to obtain an initial set of fitted values, _μ_ ˆ[0] _ij_[.][We] then maximize the Cox–Reid adjusted likelihood of the dispersion, conditioned on the fitted values _μ_ ˆ[0] _ij_[from][the] initial fit, to obtain the gene-wise estimate _αi_[gw][, i.e.,] 

**==> picture [220 x 94] intentionally omitted <==**

with 

where _f_ NB _(k_ ; _μ_ , _α)_ is the probability mass function of the negative binomial distribution with mean _μ_ and dispersion _α_ , and the second term provides the Cox–Reid bias adjustment [47]. This adjustment, first used in the context of dispersion estimation for SAGE data [48] and then for HTS data [3] in _edgeR_ , corrects for the negative bias of dispersion estimates from using the MLEs for the fitted values _μ_ ˆ[0] _ij_[(analogous to Bessel’s correction in the usual] sample variance formula; for details, see [49], Section 10.6). It is formed from the Fisher information for the fitted values, which is here calculated as det _(X[t] WX)_ , where _W_ is the diagonal weight matrix from the standard iteratively reweighted least-squares algorithm. As the GLM’s link function is _g(μ)_ = log _(μ)_ and its variance function is _V (μ_ ; _α)_ = _μ_ + _αμ_[2] , the elements of the diagonal matrix _Wi_ are given by: 

**==> picture [134 x 24] intentionally omitted <==**

The optimization in Equation (7) is performed on the scale of log _α_ using a backtracking line search with accepted proposals that satisfy Armijo conditions [50]. 

**Dispersion trend** A parametric curve of the form (6) is fitontobytheregressingmeans ofthethegene-wisenormalizeddispersioncounts,estimates _μ_ ¯ _i_ . The sam- _αi_[gw] pling distribution of the gene-wise dispersion estimate around the true value _αi_ can be highly skewed, and therefore we do not use ordinary least-squares regression but rather gamma-family GLM regression. Furthermore, dispersion outliers could skew the fit and hence a scheme to exclude such outliers is used. 

The hyperparameters _a_ 1 and _α_ 0 of (6) are obtained by iteratively fitting a gamma-family GLM. At each iteration, 

genes with a ratio of dispersion to fitted value outside the range [ 10[−][4] , 15] are left out until the sum of squared LFCs of the new coefficients over the old coefficients is less than 10[−][6] (same approach as in _DEXSeq_ [30]). 

The parametrization (6) is based on reports by us and others of decreasing dependence of dispersion on the mean in many datasets [3-6,51]. Some caution is warranted to disentangle true underlying dependence from effects of estimation bias that can create a perceived dependence of the dispersion on the mean. Consider a negative binomial distributed random variable with expectation _μ_ and dispersion _α_ . Its variance _v_ = _μ_ + _αμ_[2] has two components, _v_ = _v_ P + _v_ D, the Poisson component _v_ P = _μ_ independent of _α_ , and the overdispersion component _v_ D = _αμ_[2] . When _μ_ is small, _μ_ ≲ 1 _/α_ (vertical lines in Additional file 1: Figure S1), the Poisson component dominates, in the sense that _v_ P _/v_ D = 1 _/(αμ)_ ≳ 1, and the observed data provide little information on the value of _α_ . Therefore the sampling variance of an estimator for _α_ will be large when _μ_ ≲ 1 _/α_ , which leads to the appearance of bias. For simplicity, we have stated the above argument without regard to the influence of the size factors, _sj_ , on the value of _μ_ . This is permissible because, by construction, the geometric mean of our size factors is close to 1, and hence, the mean across samples of the unnormalized read counts, _m_ 1 � _j[K][ij]_[,][and][the][mean][of][the][normalized] read counts, _m_[1] � _j[K][ij][/][s][j]_[, will be roughly the same.] 

This phenomenon may give rise to an apparent dependence of _α_ on _μ_ . It is possible that the shape of the dispersion-mean fit for the Bottomly data (Figure 1A) can be explained in that manner: the asymptotic dispersion is _α_ 0 ≈ 0.01, and the non-zero slope of the mean-dispersion plot is limited to the range of mean counts up to around 100, the reciprocal of _α_ 0. However, overestimation of _α_ in that low-count range has little effect on inference, as in that range the variance _v_ is anyway dominated by the _α_ -independent Poisson component _v_ P. The situation is different for the Pickrell data: here, a dependence of dispersion on mean was observed for counts clearly above the reciprocal of the asymptotic dispersion _α_ 0 (Figure 1B), and hence is not due merely to estimation bias. Simulations (shown in Additional file 1: Figure S25) confirmed that the observed joint distribution of estimated dispersions and means is not compatible with a single, constant dispersion. Therefore, the parametrization (6) is a flexible and mildly conservative modeling choice: it is able to pick up dispersion-mean dependence if it is present, while it can lead to a minor loss of power in the low-count range due to a tendency to overestimate dispersion there. 

**Dispersion prior** As also observed by Wu _et al._ [6], a log-normal prior fits the observed dispersion distribution for typical RNA-seq datasets. We solve the computational 

Love _et al. Genome Biology_ (2014) 15:550 

Page 16 of 21 

difficulty of working with a non-conjugate prior using the following argument: the logarithmic residuals from the trend fit, log _αi_[gw] − log _α_ tr _(μ_ ¯ _i)_ , arise from two contributions, namely the scatter of the true logarithmic dispersions around the trend, given by the prior with variance _σ_[2][and][the][sampling][distribution][of][the][loga-] d[,] rithm of the dispersion estimator, with variance _σ_ lde[2][. The] sampling distribution of a dispersion estimator is approximately a scaled _χ_[2] distribution with _m_ − _p_ degrees of freedom, with _m_ the number of samples and _p_ the number of coefficients. The variance of the logarithm of a _χf_[2][-] distributed random variable is given [52] by the trigamma function _ψ_ 1, 

**==> picture [153 x 15] intentionally omitted <==**

Therefore, _σ_ lde[2][≈] _[ψ]_[1] _[((][m]_[ −] _[p][)/]_[2] _[)]_[,][i.e., the sampling vari-] ance of the logarithm of a variance or dispersion estimator is approximately constant across genes and depends only on the degrees of freedom of the model. 

Additional file 1: Table S2 compares this approximation for the variance of logarithmic dispersion estimates with the variance of logarithmic Cox–Reid adjusted dispersion estimates for simulated negative binomial data, over a combination of different sample sizes, number of parameters and dispersion values used to create the simulated data. The approximation is close to the sample variance for various typical values of _m_ , _p_ and _α_ . 

Therefore, the prior variance _σ_ d[2][is obtained by subtract-] ing the expected sampling variance from an estimate of the variance of the logarithmic residuals, _s_[2] lr[:] 

**==> picture [162 x 13] intentionally omitted <==**

The prior variance _σ_ d[2][is][thresholded][at][a][minimal][value] of 0.25 so that the dispersion estimates are not shrunk entirely to _α_ tr _(μ_ ¯ _i)_ if the variance of the logarithmic residuals is less than the expected sampling variance. 

To avoid inflation of _σ_ d[2][due][to dispersion outliers][(i.e.,] genes not well captured by this prior; see below), we use a robust estimator for the standard deviation _s_ lr of the logarithmic residuals, 

**==> picture [220 x 16] intentionally omitted <==**

where mad stands for the median absolute deviation, divided as usual by the scaling factor _�_[−][1] _(_ 3 _/_ 4 _)_ . 

**Three or less residuals degrees of freedom** When there 

are three or less residual degrees of freedom (number of samples minus number of parameters to estimate), the estimation of the prior variance _σ_ d[2][using][the][observed] variance of logarithmic residuals _s_[2] lr[tends][to][underes-] timate _σ_[2][In][this][case,][we][instead][estimate][the][prior] d[.] variance through simulation. We match the distribution of 

logarithmic residuals to a density of simulated logarithmic residuals. These are the logarithm of _χm_[2] − _p_[-distributed] random variables added to _N(_ 0, _σ_ d[2] _[)]_[random][variables][to] account for the spread due to the prior. The simulated distribution is shifted by − log _(m_ − _p)_ to account for the scaling of the _χ_[2] distribution. We repeat the simulation over a grid of values for _σ_ d[2][, and select the value that mini-] mizes the Kullback–Leibler divergence from the observed density of logarithmic residuals to the simulated density. 

**Final dispersion estimate** We form a logarithmic posterior for the dispersion from the Cox–Reid adjusted logarithmic likelihood (7) and the logarithmic prior (5) and use its maximum (i.e., the MAP value) as the final estimate of the dispersion, 

**==> picture [220 x 21] intentionally omitted <==**

where 

**==> picture [137 x 30] intentionally omitted <==**

is, up to an additive constant, the logarithm of the density of prior (5). Again, a backtracking line search is used to perform the optimization. 

**Dispersion outliers** For some genes, the gene-wise estimate _αi_[gw] can be so far above the prior expectation _α_ tr _(μ_ ¯ _i)_ that it would be unreasonable to assume that the prior is suitable for the gene. If the dispersion estimate for such genes were down-moderated toward the fitted trend, this might lead to false positives. Therefore, we use the heuristic of considering a gene as a dispersion outlier, if the residual from the trend fit is more than two standard deviations of logarithmic residuals, _s_ lr (see Equation (8)), above the fit, i.e., if 

**==> picture [113 x 13] intentionally omitted <==**

For such genes, the gene-wise estimate _αi_[gw] is not shrunk toward the trended prior mean. Instead of the MAP value _αi_[MAP] , we use the gene-wise estimate _αi_[gw] as a final dispersion value in the subsequent steps. In addition, the iterative fitting procedure for the parametric dispersion trend described above avoids that such dispersion outliers influence the prior mean. 

## **Shrinkage estimation of logarithmic fold changes** 

To incorporate empirical Bayes shrinkage of LFCs, we postulate a zero-centered normal prior for the coefficients _βir_ of model (2) that represent LFCs (i.e., typically, all coefficients except for the intercept _βi_ 0): 

**==> picture [220 x 13] intentionally omitted <==**

Love _et al. Genome Biology_ (2014) 15:550 

Page 17 of 21 

As was observed with differential expression analysis using microarrays, genes with low intensity values tend to suffer from a small signal-to-noise ratio. Alternative estimators can be found that are more stable than the standard calculation of fold change as the ratio of average observed values for each condition [53-55]. _DESeq2_ ’s approach can be seen as an extension of these approaches for stable estimation of gene-expression fold changes to count data. 

**Empirical prior estimate** To obtain values for the empirical prior widths _σr_ for the model coefficients, we again approximate a full empirical Bayes approach, as with the estimation of dispersion prior, though here we do not subtract the expected sampling variance from the observed variance of maximum likelihood estimates. The estimate of the LFC prior width is calculated as follows. We use the standard iteratively reweighted least-squares algorithm [12] for each gene’s model, Equations (1) and (2), to get MLEs for the coefficients _βir_[MLE] . We then fit, for each column _r_ of the design matrix (except for the intercept), a zero-centered normal distribution to the empirical distribution of MLE fold change estimates _β_[⃗] _r_[MLE] . 

To make the fit robust against outliers with very high absolute LFC values, we use quantile matching: the width _σr_ is chosen such that the _(_ 1 − _p)_ empirical quantile of the absolute value of the observed LFCs, _β_[⃗] _r_[MLE] , matches the _(_ 1 − _p/_ 2 _)_ theoretical quantile of the prior, _N(_ 0, _σr_[2] _[)]_[, where] _p_ is set by default to 0.05. If we write the theoretical upper quantile of a normal distribution as _QN (_ 1 − _p)_ and the empirical upper quantile of the MLE LFCs as _Q_ | _βr_ | _(_ 1 − _p)_ , then the prior width is calculated as: 

**==> picture [80 x 24] intentionally omitted <==**

To ensure that the prior width _σr_ will be independent of the choice of base level, the estimates from the quantile matching procedure are averaged for each factor over all possible contrasts of factor levels. When determining the MLE empirical upper quantile, extreme LFC values (�� _βir_ �� _>_ log _(_ 2 _)_ 10, or 10 on the base 2 scale) are excluded. 

**Final estimate of logarithmic fold changes** The logarithmic posterior for the vector, _β_[⃗] _i_ , of model coefficients _βir_ for gene _i_ is the sum of the logarithmic likelihood of the GLM (2) and the logarithm of the prior density (10), and its maximum yields the final MAP coefficient estimates: 

**==> picture [213 x 36] intentionally omitted <==**

where 

**==> picture [162 x 27] intentionally omitted <==**

and _αi_ is the final dispersion estimate for gene _i_ , i.e., _αi_ = _αi_[MAP] , except for dispersion outliers, where _αi_ = _αi_[gw][.] The term _�(β)_ , i.e., the logarithm of the density of the normal prior (up to an additive constant), can be read as a ridge penalty term, and therefore, we perform the optimization using the _iteratively reweighted ridge regression algorithm_ [56], also known as _weighted updates_ [57]. Specifically, the updates for a given gene are of the form 

**==> picture [120 x 21] intentionally omitted <==**

with _λr_ = 1 _/σr_[2][and] 

**==> picture [93 x 25] intentionally omitted <==**

where the current fitted values _μj_ = _sje_ � _r[x][jr][β][r]_ are computed from the current estimates _β_[⃗] in each iteration. 

**Fisher information.** The effect of the zero-centered normal prior can be understood as shrinking the MAP LFC estimates based on the amount of information the experiment provides for this coefficient, and we briefly elaborate on this here. Specifically, for a given gene _i_ , the shrinkage for an LFC _βir_ depends on the _observed Fisher information_ , given by 

**==> picture [163 x 32] intentionally omitted <==**

⃗ ⃗ where _ℓ βi_ ; _Ki_ , _αi_ is the logarithm of the likelihood, and � � partial derivatives are taken with respect to LFC _βir_ . For a negative binomial GLM, the observed Fisher information, or peakedness of the logarithm of the profile likelihood, is influenced by a number of factors including the degrees of freedom, the estimated mean counts _μij_ , and the gene’s dispersion estimate _αi_ . The prior influences the MAP estimate when the density of the likelihood and the prior are multiplied to calculate the posterior. Genes with low estimated mean values _μij_ or high dispersion estimates _αi_ have flatter profile likelihoods, as do datasets with few residual degrees of freedom, and therefore in these cases the zero-centered prior pulls the MAP estimate from a high-uncertainty MLE closer toward zero. 

## **Wald test** 

The Wald test compares the beta estimate _βir_ divided by its estimated standard error SE _(βir)_ to a standard normal distribution. The estimated standard errors are the square root of the diagonal elements of the estimated covariance matrix, _�i_ , for the coefficients, i.e., SE _(βir)_ = � _�i_ , _rr_ . Contrasts of coefficients are tested similarly by forming a Wald statistics using (3) and (4). We use the following 

Love _et al. Genome Biology_ (2014) 15:550 

Page 18 of 21 

formula for the coefficient covariance matrix for a GLM with normal prior on coefficients [56,58]: 

- _�i_ = Cov _(β_[⃗] _i)_ = _(X[t] WX_ + _λ_[⃗] _I)_[−][1] _(X[t] WX)(X[t] WX_ + _λ_[⃗] _I)_[−][1] . 

The tail integrals of the standard normal distribution are multiplied by 2 to achieve a two-tailed test. The Wald test _P_ values from the subset of genes that pass the independent filtering step are adjusted for multiple testing using the procedure of Benjamini and Hochberg [21]. 

## **Independent filtering** 

Independent filtering does not compromise type-I error control as long as the distribution of the test statistic is marginally independent of the filter statistic _under the null hypothesis_ [22], and we argue in the following that this is the case in our application. The filter statistic in _DESeq2_ is the mean of normalized counts for a gene, while the test statistic is _p_ , the _P_ value from the Wald test. We first consider the case where the size factors are equal and where the gene-wise dispersion estimates are used for each gene, i.e. without dispersion shrinkage. The distribution family for the negative binomial is parameterized by _θ_ = _(μ_ , _α)_ . Aside from discreteness of _p_ due to low counts, for a given _μ_ , the distribution of _p_ is Uniform _(_ 0, 1 _)_ under the null hypothesis, so _p_ is an ancillary statistic. The sample mean of counts for gene _i_ , _K_[¯] _i_ , is boundedly complete sufficient for _μ_ . Then from Basu’s theorem, _K_[¯] _i_ and _p_ are independent. 

While for very low counts, one can observe discreteness and non-uniformity of _p_ under the null hypothesis, _DESeq2_ does not use the distribution of _p_ in its estimation procedure – for example, _DESeq2_ does not estimate the proportion of null genes using the distribution of _p_ – so this kind of dependence of _p_ on _μ_ does not lead to increased type-I error. 

If the size factors are not equal across samples, but not correlated with condition, conditioning on the mean of _normalized_ counts should also provide uniformly distributed _K_ ¯ _i_ . We may _p_ asconsiderwith conditioninga pathologicalon thecasemeanwhereof thecounts,size factors are perfectly confounded with condition, in which case, even under the null hypothesis, genes with low mean count would have non-uniform distribution of _p_ , as one condition could have positive counts and the other condition often zero counts. This could lead to non-uniformity of _p_ under the null hypothesis; however, such a pathological case would pose problems for many statistical tests of differences in mean. 

We used simulation to demonstrate that the independence of the null distribution of the test statistic from the filter statistic still holds for dispersion shrinkage. Additional file 1: Figure S26 displays marginal null distributions of _p_ across the range of mean normalized counts. Despite spikes in the distribution for the genes with the 

lowest mean counts due to discreteness of the data, these densities were nearly uniform across the range of average expression strength. 

## **Composite null hypotheses** 

_DESeq2_ offers tests for composite null hypotheses of the form _H_ 0 : | _βir_ | ≤ _θ_ to find genes whose LFC significantly exceeds a threshold _θ >_ 0. The composite null hypothesis is replaced by two simple null hypotheses: _H_ 0 _a_ : _βir_ = _θ_ and _H_ 0 _b_ : _βir_ = − _θ_ . Two-tailed _P_ values are generated by integrating a normal distribution centered on _θ_ with standard deviation SE _(βir)_ from | _βir_ | toward ∞. The value of the integral is then multiplied by 2 and thresholded at 1. This procedure controls type-I error even when _βir_ = ± _θ_ , and is equivalent to the standard _DESeq2 P_ value when _θ_ = 0. 

Conversely, when searching for genes whose absolute LFC is significantly below a threshold, i.e., when testing the null hypothesis _H_ 0 : | _βir_ | ≥ _θ_ , the _P_ value is constructed as the maximum of two one-sided tests of the simple null hypotheses: _H_ 0 _a_ : _βir_ = _θ_ and _H_ 0 _b_ : _βir_ = − _θ_ . The one-sided _P_ values are generated by integrating a normal distribution centered on _θ_ with standard deviation SE _(βir)_ from _βir_ toward −∞, and integrating a normal distribution centered on − _θ_ with standard deviation SE _(βir)_ from _βir_ toward ∞. 

Note that while a zero-centered prior on LFCs is consistent with testing the null hypothesis of small LFCs, it should not be used when testing the null hypothesis of large LFCs, because the prior would then favor the alternative hypothesis. _DESeq2_ requires that no prior has been used when testing the null hypothesis of large LFCs, so that the data alone must provide evidence against the null hypothesis. 

## **Interactions** 

Two exceptions to the default _DESeq2_ LFC estimation steps are used for experimental designs with interaction terms. First, when any interaction terms are included in the design, the LFC prior width for main effect terms is not estimated from the data, but set to a wide value ( _σr_[2][=] _[(]_[log] _[(]_[2] _[))]_[2][ 1000,][or][1000][on][the][base][2][scale).][This] ensures that shrinkage of main effect terms will not result in false positive calls of significance for interactions. Second, when interaction terms are included and all factors have two levels, then standard design matrices are used rather than expanded model matrices, such that only a single term is used to test the null hypothesis that a combination of two effects is merely additive in the logarithmic scale. 

## **Regularized logarithm** 

The rlog transformation is calculated as follows. The experimental design matrix _X_ is substituted with a design 

Love _et al. Genome Biology_ (2014) 15:550 

Page 19 of 21 

matrix with an indicator variable for every sample in addition to an intercept column. A model as described in Equations (1) and (2) is fit with a zero-centered normal prior on the non-intercept terms and using the fitted dispersion values _α_ tr _(μ)_ ¯ , which capture the overall variance-mean dependence of the dataset. The true experimental design matrix _X_ is then only used in estimating the variance-mean trend over all genes. For unsupervised analyses, for instance sample quality assessment, it is desirable that the experimental design has no influence on the transformation, and hence _DESeq2_ by default ignores the design matrix and re-estimates the dispersions treating all samples as replicates, i.e., it uses _blind_ dispersion estimation. The rlog-transformed values are the fitted values, 

**==> picture [127 x 13] intentionally omitted <==**

where _βij_ is the shrunken LFC on the base 2 scale for the _j_ th sample. The variance of the prior is set using a similar approach as taken with differential expression, by matching a zero-centered normal distribution to observed LFCs. First a matrix of LFCs is calculated by taking the logarithm (base 2) of the normalized counts plus a pseudocount of[1] 2[for][each][sample][divided][by][the][mean][of] normalized counts plus a pseudocount of[1] 2[. The pseudo-] count of[1] 2[allows][for][calculation][of][the][logarithmic][ratio] for all genes, and has little effect on the estimate of the variance of the prior or the final rlog transformation. This matrix of LFCs then represents the common-scale logarithmic ratio of each sample to the fitted value using only an intercept. The prior variance is found by matching the 97.5% quantile of a zero-centered normal distribution to the 95% quantile of the absolute values in the LFC matrix. 

## **Cook’s distance for outlier detection** 

The MLE of _β_[⃗] _i_ is used for calculating Cook’s distance. Considering a gene _i_ and sample _j_ , Cook’s distance for GLMs is given by [59]: 

**==> picture [81 x 28] intentionally omitted <==**

where _Rij_ is the Pearson residual of sample _j_ , _τ_ is an overdispersion parameter (in the negative binomial GLM, _τ_ is set to 1), _p_ is the number of parameters including the intercept, and _hjj_ is the _j_ th diagonal element of the hat matrix _H_ : 

**==> picture [129 x 11] intentionally omitted <==**

Pearson residuals _Rij_ are calculated as 

**==> picture [70 x 26] intentionally omitted <==**

where _μij_ is estimated by the negative binomial GLM without the LFC prior, and using the variance function _V (μ)_ = _μ_ + _αμ_[2] . A method-of-moments estimate _αi_[rob] , using a robust estimator of variance _s_[2] _i_ ,rob[to][provide] robustness against outliers, is used here: 

**==> picture [118 x 30] intentionally omitted <==**

## **R/Bioconductor package** 

_DESeq2_ is implemented as a package for the R statistical environment and is available [10] as part of the Bioconductor project [11]. The count matrix and metadata, including the gene model and sample information, are stored in an S4 class derived from the _SummarizedExperiment_ class of the _GenomicRanges_ package [60]. _SummarizedExperiment_ objects containing count matrices can be easily generated using the _summarizeOverlaps_ function of the _GenomicAlignments_ package [61]. This workflow automatically stores the gene model as metadata and additionally other information such as the genome and gene annotation versions. Other methods to obtain count matrices include the _htseq-count_ script [62] and the Bioconductor packages _easyRNASeq_ [63] and _featureCount_ [64]. 

The _DESeq2_ package comes with a detailed vignette, which works through a number of example differential expression analyses on real datasets, and the use of the rlog transformation for quality assessment and visualization. A single function, called _DESeq_ , is used to run the default analysis, while lower-level functions are also available for advanced users. 

## **Read alignment for the Bottomly** _**et al.**_ **and Pickrell** _**et al.**_ **datasets** 

Reads were aligned using the TopHat2 aligner [65], and assigned to genes using the _summarizeOverlaps_ function of the _GenomicRanges_ package [60]. The sequence read archive fastq files of the Pickrell _et al._ [17] dataset (accession number [SRA:SRP001540]) were aligned to the _Homo sapiens_ reference sequence GRCh37 downloaded in March 2013 from Illumina iGenomes. Reads were counted in the genes defined by the Ensembl GTF file, release 70, contained in the Illumina iGenome. The sequence read archive fastq files of the Bottomly _et al._ [16] dataset (accession number [SRA:SRP004777]) were aligned to the _Mus musculus_ reference sequence NCBIM37 downloaded in March 2013 from Illumina iGenomes. Reads were counted in the genes defined by 

Love _et al. Genome Biology_ (2014) 15:550 

Page 20 of 21 

the Ensembl GTF file, release 66, contained in the Illumina iGenome. 

## **Reproducible code** 

Sweave vignettes for reproducing all figures and tables in this paper, including data objects for the experiments mentioned, and code for aligning reads and for benchmarking, can be found in a package _DESeq2paper_ [66]. 

## **Additional file** 

## **Additional file 1: Supplementary methods, tables and figures.** 

## **Abbreviations** 

FDR: False discovery rate; GLM: Generalized linear model; HTS: High-throughput sequencing; LFC: Logarithmic fold change; MAP: Maximum _a posteriori_ ; MLE: Maximum-likelihood estimate; RNA-seq: RNA sequencing; VST: Variance-stabilizing transformation. 

## **Competing interests** 

The authors declare that they have no competing interests. 

## **Authors’ contributions** 

All authors developed the method and wrote the manuscript. MIL implemented the method and performed the analyses. All authors read and approved the final manuscript. 

## **Acknowledgements** 

The authors thank all users of DESeq and DESeq2 who provided valuable feedback. We thank Judith Zaugg for helpful comments on the manuscript. MIL acknowledges funding via a stipend from the International Max Planck Research School for Computational Biology and Scientific Computing and a grant from the National Institutes of Health (5T32CA009337-33). WH and SA acknowledge funding from the European Union’s 7th Framework Programme (Health) via Project _Radiant_ . We thank an anonymous reviewer for raising the question of estimation biases in the dispersion-mean trend fitting. 

## **Author details** 

1Department of Biostatistics and Computational Biology, Dana Farber Cancer Institute and Department of Biostatistics, Harvard School of Public Health, 450 Brookline Avenue, Boston, MA 02215, USA.[2] Genome Biology Unit, European Molecular Biology Laboratory, Meyerhofstrasse 1, 69117 Heidelberg, Germany. 3Department of Computational Molecular Biology, Max Planck Institute for Molecular Genetics, Ihnestrasse 63-73, 14195 Berlin, Germany. 

Received: 27 May 2014 Accepted: 19 November 2014 

**==> picture [133 x 11] intentionally omitted <==**

## **References** 

1. Lönnstedt I, Speed T: **Replicated microarray data.** _Stat Sinica_ 2002, **12:** 31–46. 

2. Robinson MD, Smyth GK: **Moderated statistical tests for assessing differences in tag abundance.** _Bioinformatics_ 2007, **23:** 2881–2887. 

3. McCarthy DJ, Chen Y, Smyth GK: **Differential expression analysis of multifactor RNA-seq experiments with respect to biological variation.** _Nucleic Acids Res_ 2012, **40:** 4288–4297. 

4. Anders S, Huber W: **Differential expression analysis for sequence count data.** _Genome Biol_ 2010, **11:** 106. 

5. Zhou Y-H, Xia K, Wright FA: **A powerful and flexible approach to the analysis of RNA sequence count data.** _Bioinformatics_ 2011, **27:** 2672–2678. 

6. Wu H, Wang C, Wu Z: **A new shrinkage estimator for dispersion improves differential expression detection in RNA-seq data.** _Biostatistics_ 2013, **14:** 232–243. 

7. Hardcastle T, Kelly K: **baySeq: empirical Bayesian methods for identifying differential expression in sequence count data.** _BMC Bioinformatics_ 2010, **11:** 422. 

8. Van De Wiel MA, Leday GGR, Pardo L, Rue H, Van Der Vaart AW, Van Wieringen WN: **Bayesian analysis of RNA sequencing data by estimating multiple shrinkage priors.** _Biostatistics_ 2013, **14:** 113–128. 

9. Boer JM, Huber WK, Sültmann H, Wilmer F, von Heydebreck A, Haas S, Korn B, Gunawan B, Vente A, Füzesi L, Vingron M, Poustka A: **Identification and classification of differentially expressed genes in renal cell carcinoma by expression profiling on a global human 31,500-element cDNA array.** _Genome Res_ 2001, **11:** 1861–1870. 

10. **DESeq2.** [http://www.bioconductor.org/packages/release/bioc/html/ DESeq2.html] 

11. Gentleman RC, Carey VJ, Bates DM, Bolstad B, Dettling M, Dudoit S, Ellis B, Gautier L, Ge Y, Gentry J, Hornik K, Hothorn T, Huber W, Iacus S, Irizarry R, Leisch F, Li C, Maechler M, Rossini AJ, Sawitzki G, Smith C, Smyth G, Tierney L, Yang JY, Zhang J: **Bioconductor: open software development for computational biology and bioinformatics.** _Genome Biol_ 2004, **5:** R80. 

12. McCullagh P, Nelder JA: **Generalized linear models.** In _Monographs on Statistics & Applied Probability_ . 2nd edition. London, UK: Chapman & Hall/CRC; 1989. 

13. Hansen KD, Irizarry RA, Wu Z: **Removing technical variability in RNA-seq data using conditional quantile normalization.** _Biostatistics_ 2012, **13:** 204–216. 

14. Risso D, Schwartz K, Sherlock G, Dudoit S: **GC-content normalization for RNA-seq data.** _BMC Bioinformatics_ 2011, **12:** 480. 

15. Smyth GK: **Linear models and empirical Bayes methods for assessing differential expression in microarray experiments.** _Stat Appl Genet Mol Biol_ 2004, **3:** 1–25. 

16. Bottomly D, Walter NAR, Hunter JE, Darakjian P, Kawane S, Buck KJ, Searles RP, Mooney M, McWeeney SK, Hitzemann R: **Evaluating gene expression in C57BL/6J and DBA/2J mouse striatum using RNA-seq and microarrays.** _PLoS ONE_ 2011, **6:** 17820. 

17. Pickrell JK, Marioni JC, Pai AA, Degner JF, Engelhardt BE, Nkadori E, Veyrieras J-B, Stephens M, Gilad Y, Pritchard JK: **Understanding mechanisms underlying human gene expression variation with RNA sequencing.** _Nature_ 2010, **464:** 768–772. 

18. Hastie T, Tibshirani R, Friedman J: _The Elements of Statistical Learning: Data Mining, Inference, and Prediction_ . 2nd edition. New York City, USA: Springer; 2009. 

19. Bi Y, Davuluri R: **NPEBseq: nonparametric empirical Bayesian-based procedure for differential expression analysis of RNA-seq data.** _BMC Bioinformatics_ 2013, **14:** 262. 

20. Feng J, Meyer CA, Wang Q, Liu JS, Liu XS, Zhang Y: **GFOLD: a generalized fold change for ranking differentially expressed genes from RNA-seq data.** _Bioinformatics_ 2012, **28:** 2782–2788. 

21. Benjamini Y, Hochberg Y: **Controlling the false discovery rate: a practical and powerful approach to multiple testing.** _J R Stat Soc Ser B Methodol_ 1995, **57:** 289–300. 

22. Bourgon R, Gentleman R, Huber W: **Independent filtering increases detection power for high-throughput experiments.** _Proc Natl Acad Sci USA_ 2010, **107:** 9546–9551. 

23. McCarthy DJ, Smyth GK: **Testing significance relative to a fold-change threshold is a TREAT.** _Bioinformatics_ 2009, **25:** 765–771. 

24. Li J, Tibshirani R: **Finding consistent patterns: a nonparametric approach for identifying differential expression in RNA-seq data.** _Stat Methods Med Res_ 2013, **22:** 519–536. 

25. Cook RD: **Detection of influential observation in linear regression.** _Technometrics_ 1977, **19:** 15–18. 

26. Hammer P, Banck MS, Amberg R, Wang C, Petznick G, Luo S, Khrebtukova I, Schroth GP, Beyerlein P, Beutler AS: **mRNA-seq with agnostic splice site discovery for nervous system transcriptomics tested in chronic pain.** _Genome Res_ 2010, **20:** 847–860. 

27. Frazee A, Langmead B, Leek J: **ReCount: a multi-experiment resource of analysis-ready RNA-seq gene count datasets.** _BMC Bioinformatics_ 2011, **12:** 449. 

28. Trapnell C, Hendrickson DG, Sauvageau M, Goff L, Rinn JL, Pachter L: **Differential analysis of gene regulation at transcript resolution with RNA-seq.** _Nat Biotechnol_ 2012, **31:** 46–53. 

29. Glaus P, Honkela A, Rattray M: **Identifying differentially expressed transcripts from RNA-seq data with biological variation.** _Bioinformatics_ 2012, **28:** 1721–1728. 

Love _et al. Genome Biology_ (2014) 15:550 

Page 21 of 21 

30. Anders S, Reyes A, Huber W: **Detecting differential usage of exons from RNA-seq data.** _Genome Res_ 2012, **22:** 2008–2017. 

31. Sammeth M: **Complete alternative splicing events are bubbles in splicing graphs.** _J Comput Biol_ 2009, **16:** 1117–1140. 

32. Pagès H, Bindreither D, Carlson M, Morgan M: **SplicingGraphs: create, manipulate, visualize splicing graphs, and assign RNA-seq reads to them.** 2013. Bioconductor package [http://www.bioconductor.org] 

33. Robinson MD, McCarthy DJ, Smyth GK: **edgeR: a Bioconductor package for differential expression analysis of digital gene expression data.** _Bioinformatics_ 2009, **26:** 139–140. 

34. Zhou X, Lindsay H, Robinson MD: **Robustly detecting differential expression in RNA sequencing data using observation weights.** _Nucleic Acids Res_ 2014, **42:** e91. 

35. Leng N, Dawson JA, Thomson JA, Ruotti V, Rissman AI, Smits BMG, Haag JD, Gould MN, Stewart RM, Kendziorski C: **EBSeq: an empirical Bayes hierarchical model for inference in RNA-seq experiments.** _Bioinformatics_ 2013, **29:** 1035–1043. 

36. Law CW, Chen Y, Shi W, Smyth GK: **Voom: precision weights unlock linear model analysis tools for RNA-seq read counts.** _Genome Biol_ 2014, **15:** 29. 

37. Hubert L, Arabie P: **Comparing partitions.** _J Classif_ 1985, **2:** 193–218. 

38. Witten DM: **Classification and clustering of sequencing data using a Poisson model.** _Ann Appl Stat_ 2011, **5:** 2493–2518. 

39. Irizarry RA, Wu Z, Jaffee HA: **Comparison of affymetrix GeneChip expression measures.** _Bioinformatics_ 2006, **22:** 789–794. 

40. Asangani IA, Dommeti VL, Wang X, Malik R, Cieslik M, Yang R, Escara-Wilke J, Wilder-Romans K, Dhanireddy S, Engelke C, Iyer MK, Jing X, Wu Y-M, Cao X, Qin ZS, Wang S, Feng FY, Chinnaiyan AM: **Therapeutic targeting of BET bromodomain proteins in castration-resistant prostate cancer.** _Nature_ 2014, **510:** 278–282. 

   56. Park MY: **Generalized linear models with regularization.** _PhD thesis._ Stanford University, Department of Statistics; 2006. 

   57. Friedman J, Hastie T, Tibshirani R: **Regularization paths for generalized linear models via coordinate descent.** _J Stat Softw_ 2010, **33:** 1–22. 

   58. Cule E, Vineis P, De Iorio M: **Significance testing in ridge regression for genetic data.** _BMC Bioinformatics_ 2011, **12:** 372. 

   59. Cook RD, Weisberg S: _Residuals and Influence in Regression_ . 1st edition. New York, USA: Chapman and Hall/CRC; 1982. 

   60. Lawrence M, Huber W, Pagès H, Aboyoun P, Carlson M, Gentleman R, Morgan MT, Carey VJ: **Software for computing and annotating genomic ranges.** _PLoS Comput Biol_ 2013, **9:** 1003118. 

   61. Pagès H, Obenchain V, Morgan M: **GenomicAlignments: Representation and manipulation of short genomic alignments.** 2013. Bioconductor package [http://www.bioconductor.org] 

   62. Anders S, Pyl PT, Huber W: **HTSeq - A Python framework to work with high-throughput sequencing data.** _Bioinformatics_ 2015, **31:** 166. 

   63. Delhomme N, Padioleau I, Furlong EE, Steinmetz LM: **easyRNASeq: a Bioconductor package for processing RNA-seq data.** _Bioinformatics_ 2012, **28:** 2532–2533. 

   64. Liao Y, Smyth GK, Shi W: **featureCounts: an efficient general purpose program for assigning sequence reads to genomic features.** _Bioinformatics_ 2014, **30:** 923–930. 

   65. Kim D, Pertea G, Trapnell C, Pimentel H, Kelley R, Salzberg S: **TopHat2: accurate alignment of transcriptomes in the presence of insertions, deletions and gene fusions.** _Genome Biol_ 2013, **14:** 36. 

   66. **DESeq2paper.** [http://www-huber.embl.de/DESeq2paper] 

41. Stark R, Brown G: **DiffBind: differential binding analysis of ChIP-seq peak data.** 2013. Bioconductor package [http://www.bioconductor.org] 

42. Ross-Innes CS, Stark R, Teschendorff AE, Holmes KA, Ali HR, Dunning MJ, Brown GD, Gojis O, Ellis IO, Green AR, Ali S, Chin S-F, Palmieri C, Caldas C, Carroll JS: **Differential oestrogen receptor binding is associated with clinical outcome in breast cancer.** _Nature_ 2012, **481:** 389–393. 

43. Robinson DG, Chen W, Storey JD, Gresham D: **Design and analysis of bar-seq experiments.** _G3 (Bethesda)_ 2013, **4:** 11–18. 

44. McMurdie PJ, Holmes S: **Waste not, want not: why rarefying microbiome data is inadmissible.** _PLoS Comput Biol_ 2014, **10:** 1003531. 

45. Vasquez J, Hon C, Vanselow JT, Schlosser A, Siegel TN: **Comparative ribosome profiling reveals extensive translational complexity in different Trypanosoma brucei life cycle stages.** _Nucleic Acids Res_ 2014, **42:** 3623–3637. 

46. Zhou Y, Zhu S, Cai C, Yuan P, Li C, Huang Y, Wei W: **High-throughput screening of a CRISPR/Cas9 library for functional genomics in human cells.** _Nature_ 2014, **509:** 487–491. 

47. Cox DR, Reid N: **Parameter orthogonality and approximate conditional inference.** _J R Stat Soc Ser B Methodol_ 1987, **49:** 1–39. 

48. Robinson MD, Smyth GK: **Small-sample estimation of negative binomial dispersion, with applications to SAGE data.** _Biostatistics_ 2007, **9:** 321–332. 

49. Pawitan Y: _In All Likelihood: Statistical Modelling and Inference Using Likelihood_ . 1st edition. New York City, USA: Oxford University Press; 2001. 

50. Armijo L: **Minimization of functions having Lipschitz continuous first partial derivatives.** _Pac J Math_ 1966, **16:** 1–3. 

51. Di Y, Schafer DW, Cumbie JS, Chang JH: **The NBP negative binomial model for assessing differential gene expression from RNA-seq.** _Stat Appl Genet Mol Biol_ 2011, **10:** 1–28. 

52. Abramowitz M, Stegun I: _Handbook of Mathematical Functions_ . 1st edition. New York, USA: Dover Publications; 1965. [Dover Books on mathematics] 

53. Newton M, Kendziorski C, Richmond C, Blattner F, Tsui K: **On differential variability of expression ratios: improving statistical inference about gene expression changes from microarray data.** _J Comput Biol_ 2001, **8:** 37–52. 

54. Huber W, von Heydebreck A, Sultmann H, Poustka A, Vingron M: **Variance stabilization applied to microarray data calibration and to the quantification of differential expression.** _Bioinformatics_ 2002, **18:** 96–104. 

55. Durbin BP, Hardin JS, Hawkins DM, Rocke DM: **A variance-stabilizing transformation for gene-expression microarray data.** _Bioinformatics_ 2002, **18:** 105–110. 

**Submit your next manuscript to BioMed Central and take full advantage of:** 

- **Convenient online submission** 

- **Thorough peer review** 

- **No space constraints or color figure charges** 

- **Immediate publication on acceptance** 

- **Inclusion in PubMed, CAS, Scopus and Google Scholar** 

- **Research which is freely available for redistribution** 

Submit your manuscript at www.biomedcentral.com/submit 

