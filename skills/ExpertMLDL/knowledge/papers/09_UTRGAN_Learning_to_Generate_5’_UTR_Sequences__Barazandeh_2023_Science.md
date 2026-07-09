bioRxiv preprint doi: https://doi.org/10.1101/2023.01.30.526198; this version posted July 18, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

# **UTRGAN: Learning to Generate 5’ UTR Sequences for Optimized Translation Efficiency and Gene Expression** 

Sina Barazandeh[1] , Furkan Ozden[1] _[,]_[2] , Ahmet Hincer[3] , Urartu Ozgur Safak Seker[3] _[,][∗]_ , and A. Ercument Cicek[1] _[,][∗]_ 

> 1 Department of Computer Engineering, Bilkent University, Ankara, Turkey 

> 2 Department of Computer Science, Oxford University, Oxford, UK 

> 3 National Nanotechnology Research Center, Bilkent University, Ankara, Turkey `*{urartu@bilkent.edu.tr, cicek@cs.bilkent.edu.tr}` 

**Abstract.** The 5’ untranslated region (5’ UTR) of mRNA is crucial for the molecule’s translatability and stability, making it essential for designing synthetic biological circuits for high and stable protein expression. Several UTR sequences are patented and widely used in laboratories. This paper presents UTRGAN, a Generative Adversarial Network (GAN)-based model for generating 5’ UTR sequences, coupled with an optimization procedure to ensure high expression for target gene sequences or high ribosome load and translation efficiency. The model generates sequences mimicking various properties of natural UTR sequences and optimizes them to achieve (i) up to 5-fold higher average expression on target genes, (ii) up to 2-fold higher mean ribosome load, and (iii) a 34-fold higher average translation efficiency compared to initial UTR sequences. UTRGAN-generated sequences also exhibit higher similarity to known regulatory motifs in regions such as internal ribosome entry sites, upstream open reading frames, G-quadruplexes, and Kozak and initiation start codon regions. In-vitro experiments show that the UTR sequences designed by UTRGAN result in a higher translation rate for the human TNF- _α_ protein compared to the human Beta Globin 5’ UTR, a UTR with high production capacity. 

**Keywords:** Generative Models · 5’ UTR design · Deep Learning · Gene Expression · Translation Efficiency 

## **1 Introduction** 

RNA-based therapeutics necessitate both tunability and a long-lasting profile after administration to the body. To achieve this, optimization of both mRNA molecules and carriers are crucial to enhance their stability and promote tissue-specific tropism [63]. The level of RNA and protein expression resulting from mRNA therapeutics plays a critical role in various applications such as protein replacement therapies, genome engineering, genetic reprogramming studies, as well as vaccination and cancer immunotherapies [55]. In specific protein replacement therapies for conditions like hemophilia A and cystic fibrosis exemplify the significance of targeted mRNA expression levels. For instance, Chen et al. demonstrated that to attain the required factor VIII expression in mice using mRNA-laden lipid nanoparticles (LNPs), a concentration of 2 mg mRNA per kilogram of mouse body weight is necessary [15]. Similarly, a study focusing on cystic fibrosis treatment found that a dosage of 0.1 mg/kg/day for two consecutive days was sufficient to restore the function of the CFTR gene in CFTR-knockout mice [54]. A phase 1 study addressing transthyretin amyloidosis utilized a dosage of 0.3 mg/kg to patients, resulting in the expression of Cas9 and the delivery of its single guide RNA to knock out the transthyretin gene, representing a potential treatment for this disease [26]. Conversely, vaccination studies for viruses like Zika [51], Covid [24, 65], and influenza [20], or tumor-associated antigen expression in cancer immunotherapies [56], require a lower dosage of approximately 0.002-0.02 mg/kg injection to induce immunity against these viruses and tumor cells. Thus, designing stable RNA molecules and being able to control the expression levels are desirable [2,11,58]. 

Optimization of the 5’ UTR is a preferable approach to control the stability and expression level of the mRNA, because it has been shown to be an important region in the sequence with regards to these features [39] [60]. Although UTR is not translated into the protein, it plays a crucial role in regulating the translation process because it contains the ribosome binding site (RBS) through which the ribosome attaches to initiate the translation. For this reason, many UTR sequences have been patented and used in the design of gene circuits [43,67]. 

The standard approach for optimizing UTR sequences is to introduce variants in existing target sequences and evaluate their effectiveness using simple algorithmic approaches. Von Niessen et al. construct a library of 3’ UTR 

bioRxiv preprint doi: https://doi.org/10.1101/2023.01.30.526198; this version posted July 18, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

2 Barazandeh et al. 

sequences from the human genome and identify 3’ UTR sequences that improve transcript stability [67] [47] [66]. Then, they generate synthetic sequences using a genetic algorithm based on sequence characteristics such as GC content, k-mer frequency, and free energy. The generated sequences are then selected with respect to their predicted translation efficiency [13]. Similarly, Lu et al. identify 5’ UTRs that affect protein expression and discuss methods for pairing them [43]. Studies also identify 3’ and 5’ UTRs for higher gene expression, and the samples are selected from naturally abundant mRNA sequences in Human tissues [10]. More recently, Chu et al. used a predictive language model paired with random mutation for designing a library of 5’ UTRs with high translation efficiency [17]. These models use machine learning algorithms only to predict sequence features and use those features to evaluate the generated samples. The potential of generative modeling is not fully utilized for designing and optimizing UTR sequences. 

Several studies employ Generative Adversarial Networks (GANs) to generate sequences with similar characteristics to the natural DNA or RNA sequences [40,69]. RNAGEN is a framework that enables the generation and optimization of synthetic piRNA sequences with some desired properties, such as binding to target proteins [50]. Zirmec et al. propose ExpressionGAN, a framework based on GANs for generating 1 kb-long regulatory DNA sequences (promoter, 5’UTR, 3’UTR, and terminator) [78,79]. Using a model that predicts yeast gene expression, they optimize the full regulatory sequence considered (not just UTR) [77]. The model used here allocates a relatively short and fixed length for generated regulatory regions (250 bp for 5’ UTR and 1 kbp for the entire sequence), which would not fit many human genes with larger regulatory sequences, such as the MECP2 gene, where the length of the 3’ UTR extends over 8 kbs [18]. In another study, Castillo-Hair et al. discuss the potential of using machine learning methods along with predictive models for optimizing 5’ UTR sequences [14]. Linder et al. use predictive models for filtering generated _E. coli_ promoter sequences and Wang et al. optimize DNA sequences generated using activation maximization for functional proteins [40, 69]. To the best of our knowledge, there is no prior work based on generative models that are tailored for generating and optimizing 5’ UTRs with respect to various metrics. 

In this work, we propose UTRGAN, the first GAN-based pipeline for generating novel human 5’ UTR sequences and optimizing them to yield higher Mean Ribosome Load (MRL), Translation Efficiency (TE), and higher gene expression. Our model generates 5’ UTR sequences that can be attached to any natural or synthetic gene of interest and can generate UTR sequences with variable lengths. UTRGAN optimizes the gene expression of any desired human gene solely based on the coordinates of the TSS and the 5’ UTR regions. This enables gene expression optimization (or other desired targets as described below). UTRGAN can generate 5’ UTR sequences without modifying the target DNA/RNA sequence it is attached to. Our generated sequences resemble the natural 5’ UTRs with respect to the distribution of various important characteristics, such as GC content, k-mer distance, and Minimum Free Energy (MFE) [62]. Furthermore, the optimization procedure enables the generation of optimized sequences for higher MRL, TE, and mRNA abundance. By using multiple sequences for optimization, we show that we can increase the predicted MRL, mRNA expression by 53% and by 61%, respectively, compared to the initial values for the designed sequences. In addition, optimization for TE results in up to a 34-fold increase in the average predicted value. Both results show that the optimization procedure works as intended. Depending on the application, our model is able to optimize the generated 5’ UTRs for a specific target DNA sequence or for a set of DNA sequences. The optimization for a single gene of interest increases the expression 2.2-fold on average and can result in up to 32 times higher expression for the best synthetic 5’ UTR. We further analyze our sequences in terms of their similarity to known regulatory motives, including Internal Ribosome Entry Site (IRES) and Upstream Open Reading Frame (uORF) sequences, and demonstrate that sequences generated and optimized using UTRGAN maintain important motives and regulatory elements found in natural sequences. We also show that these motives are much less conserved in the sequences generated by other approaches, even if they have high predicted MRL values, suggesting that they might not be functional. We also conduct in-vitro experiments and demonstrate that UTRGAN-generated 5’ UTR sequences indeed yield a higher translation rate compared to the natural human _β_ -globin 5’ UTR when attached to the TNF- _α_ gene. 

UTRGAN’s ability to generate and optimize 5’ UTRs for any given gene sequence will be the key enabler for the genetic circuit design. We think that UTRGAN will pave the way for mRNA-based therapeutics in the biotech industry for any application that requires gene expression control, such as cancer immunotherapy. 

bioRxiv preprint doi: https://doi.org/10.1101/2023.01.30.526198; this version posted July 18, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

3 

Generating UTR sequences 

**==> picture [432 x 126] intentionally omitted <==**

Fig. 1: **Generative and optimization architectures.** Shown on panel **A** is the training phase of the GAN model. The feedback resulting from the competition between the critic and the generator updates the weights of both components. The panel **B** shows the optimization procedure. The GAN is used to generate samples, and the input noise is updated using the Gradient Ascent algorithm to increase the predicted MRL, TE, or mRNA abundance of the generated 5’ UTR sequences. The gene expression optimization procedure (Xpresso model) requires attaching the generated 5’ UTR to a DNA sequence to get feedback. We slice and apply the relevant gradient to update the input to generate the UTR sequence (the random vector). The MRL and TE optimization require only the UTR sequence as their input. 

## **2 Results** 

## **2.1 Overview of UTRGAN** 

The UTRGAN model is a deep generative adversarial network (GAN) that learns to generate 5’ UTR sequences with characteristics similar to those of natural ones. This model is a variant of the WGAN-GP architecture [29] for one-hot encoded DNA sequence. The model provides improved training over the original Convolutional GAN (DCGAN) models [29,53] and is less prone to overfitting than the original WGAN architecture [4]. 

Figure 1A shows the overview of the architecture. The input is a noise vector. The generator and the critic are convolutional neural networks trained together. The generator upsamples the input vector using transposeconvolutions to generate 5’ UTR sequences, whereas the critic uses convolutions and dense layers to distinguish natural and synthetic 5’ UTRs. Based on this feedback, the generator learns to generate more natural-like 5’ UTRs. The optimization pipeline is shown in Figure 1B. We use the guidance of off-the-shelf deep-learning models for optimization. To optimize the gene expression of a target RNA sequence, we use Xpresso [1], which predicts the expression of a given sequence, including the UTR region. To optimize the MRL of a UTR sequence, we use FramePool [33], which predicts this value based on the UTR sequence only, independently from the RNA sequence it is attached to. Similarly, we use MTrans [76] to predict the translation efficiency of a UTR sequence. We perform optimization by updating the initial input to the GAN model, which generates the UTR sequence until the generated sequence converges to its maximum predicted value independently from other sequences in its batch. That is, we apply gradient ascent on the generator’s input with respect to the feedback from the target feature predictor (either MRL, translation efficiency, or gene expression). 

In the following subsections, we perform various analyses to show that generated 5’ UTR sequences resemble natural 5’ UTRs and compare our performance with other approaches. The only generation tool is our approach, UTRGAN. Thus, the generated sequences are always given by UTRGAN. These generated sequences are optimized by our approach, and we call such sequences UTRGAN-optimized sequences (expression, MRL, or TE as target feature). We also compare our approach with a randomized algorithm to optimize sequences, Optimus 5-Prime. We truncate our generated sequences to the desired input length for this method, which is 50 bps, and use them as the initial input sequences for this method. We call the sequences optimized by this method Optimus 5-Prime-optimized from now on. 

## **2.2 Levenshtein distances are similar in natural and generated UTRs** 

A metric to measure the similarity across two sets of sequences is to use the distribution of the distances to the closest sequences in a target set (i.e., natural UTR set). Levenshtein distance is the minimum number of 

bioRxiv preprint doi: https://doi.org/10.1101/2023.01.30.526198; this version posted July 18, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

4 Barazandeh et al. 

single-character edits (insertions, deletions, or substitutions) required to change one word into the other [38]. For this test, we compare the following sets: (i) UTRGAN-generated sequences (no optimization, n = 1204), (ii) 1024 UTRGAN-generated and MRL-optimized sequences (n = 1024), and (iii) sequences generated and MRL-optimized by Optimus 5-Prime [33] (n =1024). 

We use the natural 5’ UTR dataset (n = 33,250) as the target set. In other words, we find the distribution of distances from the sequences in the above-mentioned sequence sets to the closest sequence in the natural UTR dataset with respect to the Levenshtein distance. This gives us three distributions, one for each of the following sequence classes: UTRGAN-generated, UTRGAN-optimized, and Optimus-5-Prime-optimized sequences. The same procedure is performed for the natural UTR set against itself to obtain the baseline distribution. There are a few natural sequences with anomalously lower distances to the natural UTR set, and we discard those in the plots. 

Figure 2A shows that the UTRGAN-generated sequences and the natural sequences have almost identical distributions. We also observe that the UTRGAN-optimized sequences maintain their closeness to the natural sequences while also maintaining the wide sequence length range (See Supplementary Figure 5). On the other hand, sequences optimized using Optimus 5-Prime have a fixed 50bps length by design and they are less diverse with respect to their distances to natural UTR sequences. 

## **2.3 The generative model maintains the 4-mer distribution of the sequences** 

Another metric used to measure the similarity among two sets of sequences is the distribution of the k-mers within the sequences. We compute the frequency of the 4-mers for each sequence as also done in the literature [64]. Then, for each sequence in the natural and generated sequences, and the sequences optimized by UTRGAN and Optimus 5-Prime, we find the closest sequence (Euclidean distance) in the entire set of natural 5’ UTRs, ignoring identical sequences (so natural sequences match the nearest neighbor). We obtain a distribution per group. We discard a few of the generated sequences due to their anomalously lower distances to the set of natural sequences. 

We observe very similar distance distributions for the generated and natural samples as shown in Figure 2B, indicating that the generated set of sequences retain structural similarity to natural sequences and yet, are distinct in terms of the sequence, as also shown in the previous subsection. In accordance, we observe that the sequences optimized by Optimus 5-Prime have a different 4-mer distribution despite being similar to natural sequences in terms of the sequence itself. 

## **2.4 GC content distribution of the generated 5’ UTRs resemble natural 5’ UTRs** 

The GC content of a sequence is an important aspect for the stability molecule [35]. We observe that the mean GC contents in the generated and natural samples are very similar, and the generated sequences are diverse with respect to their GC contents (Figure 2C). The UTRGAN-optimized sequences follow a similar distribution to that of natural sequences but have a lower GC content mean, indicating a link between GC content stability and MRL. This is in contrast to the GC content of the sequences optimized by Optimus 5-Prime, which follow a substantially different distribution. 

## **2.5 Predicted Mean Ribosome Load and translation efficiency for the natural and generated sequences have similar distributions** 

While the above-mentioned metrics are informative about the performance of the model in generating samples structurally similar to the natural sequences, they do not reflect information on the function. MRL is a metric defined based on the ribosome count associated with an mRNA molecule and is considered a proxy for translation rate [33]. We use MRL to measure the similarity of the sequences from a functional perspective. 

To estimate the MRL of a given 5’ UTR sequence, we use a convolutional neural network model (FramePool) that predicts the MRL of a 5’ UTR sequence [33]. Figure 2D shows that the MRL distributions of the natural and the generated sequences are almost identical. We also show the predicted MRL distribution of the UTRGANoptimized and Optimus 5-Prime-optimized sequences. As expected, both sets of sequences have a very high 

bioRxiv preprint doi: https://doi.org/10.1101/2023.01.30.526198; this version posted July 18, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

Generating UTR sequences 

5 

**==> picture [456 x 229] intentionally omitted <==**

Fig. 2: **Comparison of UTRGAN-generated, natural, UTRGAN-optimized, and Optimus 5- Prime-optimized sequences. A** ) The distributions of Levenshtein distances to the closest non-identical natural samples are shown for each group (UTRGAN-generated vs. natural: _p_ > 0.01, effect size = 0.01, confidence interval = (0, 0); UTRGAN-optimized vs. natural: _p_ = 0.0, effect size = 0.84, confidence interval = (8, 9); Optimus 5-Prime-optimized vs. natural: p = 0.0, effect size = 0.9, confidence interval = (13, 14)). **B** ) The distributions of the 4-mer frequency distances to the closest non-identical natural sample are shown for each group (UTRGAN-generated vs. natural: p = 0.51, effect size = -0.02, confidence interval = (-0.18, 0.09); UTRGAN-optimized vs. natural: p < 0.01, effect size = -0.18, confidence interval = (-0.61, -0.31); Optimus 5-Prime-optimized vs. natural: p < 0.01, effect size = 0.89, confidence interval = (2.53, 2.92)). **C** ) The GC content distributions are shown for each group (UTRGAN-generated vs. natural: p = 0.12, effect size = -0.02, confidence interval = (-0.01, 0.008); UTRGAN-optimized vs. natural: p < 0.01, effect size = -0.42, confidence interval = (-0.10, -0.09); Optimus 5-Prime-optimized vs. natural: p = 0.0, effect size = -0.81, confidence interval = (-0.21, -0.20)). **D** ) The predicted MRL distributions are shown for each group (UTRGAN-generated vs. natural: p = 0.09, effect size = -0.03, confidence interval = (-0.14, -0.01); UTRGAN-optimized vs. natural: p = 0.0, effect size = 0.92, confidence interval = (2.14, 2.27); Optimus 5-Prime-optimized vs. natural: p = 0.0, effect size = 0.92, confidence interval = (2.37, 2.5)). **E** ) The predicted translation efficiency distributions are shown for each group (UTRGAN-generated vs. natural: p = 0.92, effect size = 0.001, confidence interval = (-0.01, 0.01); UTRGAN-optimized vs. natural: p = 0.011, effect size = 0.04, confidence interval = (-0.61, -0.31); Optimus 5-Prime-optimized vs. natural: p < 0.01, effect size = -0.37, confidence interval = (0.006, 0.053)). **F** ) The distributions of predicted MFEs are shown for each group (UTRGAN-generated vs. natural: p = 0.42, effect size = 0.01, confidence interval = (-0.5, 1.1); UTRGAN-optimized vs. natural: p < 0.01, effect size = 0.32, confidence interval = (6.29, 7.8); Optimus 5-Prime-optimized vs. natural: p = 0.0, effect size = 0.96, confidence interval = (20.69, 21.99)). 

bioRxiv preprint doi: https://doi.org/10.1101/2023.01.30.526198; this version posted July 18, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

6 Barazandeh et al. 

average MRL as they both use the FramePool [33] model to guide the optimization. However, Optimus 5- Prime fails to improve the expected MRL for all sequences, which is reflected by the very long low tail in the distribution. This method introduces random mutations in the UTR sequence, and unlike our gradient-based optimization, this may degrade the MRL for many sequences. 

Similarly, we use the MTtrans model trained on ribosome profiling datasets to predict the translation efficiency of the UTR sequences [76]. Translation efficiency is another proxy for the rate at which a cell translates mRNA. MTtrans is trained on various translation profiling datasets, including (i) 3 massively parallel assay (MPRA) polysome profiling datasets and (ii) 3 ribosome profiling datasets. The model trained on MPRA datasets is called _3M_ , the model trained on ribosome profiling datasets is called _3R_ , and the model trained on all datasets is called _3M3R_ . We use the MTtrans 3R version. As shown in Figure 2E, the predicted TE for generated and UTRGAN-optimized sequences are in the same range as the natural sequences. The sequences optimized by Optimus 5-Prime, on the other hand, have a lower average predicted TE and are not distributed similarly compared to the natural sequences. 

## **2.6 Generated and natural samples have similar Minimum Free Energy distributions** 

The MFE of a 5’ UTR sequence as part of the RNA sequence is another informative characteristic of the sequence regarding its stability. It depends on the number, composition, and arrangement of the nucleotides in the mRNA sequence [62] and the 5’ UTR in our case. Similar to the GC content, even though MFE might not be the sole indicator of any characteristic of a given 5’ UTR sequence, we expect to see similar distributions of MFE values in a large number of samples. We calculate the MFE of the sequences we use two packages Nupack [21] and ViennaRNA [31, 42]. The result with ViennaRNA package is presented as the results are similar. 

As shown in Figure 2F, the distribution of this value is very similar in generated and natural sequences while very different in the set of the sequences optimized by Optimus 5-Prime. While the UTRGAN-optimized sequences are not exactly similar to natural sequences in the distribution of their MFE, these sequences cover a much wider range of MFE values compared to sequences optimized by Optimus 5-Prime. 

## **2.7 Optimization yields sequences with higher expected expression** 

The optimization procedure, as explained in Section 4, is based on an iterative procedure that updates the input noise of the GAN to generate 5’ UTR sequences with higher expression. We use the model to fine-tune the sequences for higher predicted expression. The model used for prediction is a convolutional neural networkbased model (Xpresso [1]) that outputs the predicted log TPM expression for the input DNA sequence. The mean saliency scores in the Xpresso paper [1] are used to measure which nucleotides around the TSS affect the predicted expression more. The authors show that the most important ones are downstream of the TSS, where the 5’ UTR is placed. Based on this analysis of the Xpresso model, we expect the optimization of the 5’ UTR part of the DNA alone to increase the expression value. 

As shown in Figure 3A, the optimization of 100 generated 5’ UTR sequences for maximizing the average expression of a set of 8 randomly selected Human genes ( _MYOC_ , _TIGD4_ , _ATP6V1B2_ , _TAGLN_ , _COX7A2L_ , _IFNGR2_ , _TNFRSF21_ , _SETD6_ ) results in increased average predicted mRNA expression in 80% of the DNA samples with the optimized 5’ UTRs. To calculate a single score for each 5’ UTR, we average the expression over all 8 genes with the generated 5’ UTRs replacing the original ones. Note that we are limited by updating the 5’ UTR only, and it is not the sole determinant of the expression. Yet, we observe up to 61% increase in the average predicted gene expression compared to the initial value. In 20% of the cases, the optimization results in reduced expression compared to the initial generated sequence. In those cases, the user can pick the initially generated 5’ UTR. We discuss the possible reasons for degradation in the Discussion Section. In addition, our optimized 5’ UTR resulted in a 38% increase in the average predicted expression of a distinct set of 8 randomly selected genes ( _ANTXR2_ , _NFIL3_ , _UNC13D_ , _DHRS2_ , _RPS13_ , _HBD_ , _METAP1D_ , _NCALD_ ). This indicates that the optimization is capable of generalizing 5’ UTRs for higher average gene expression. 

## **2.8 Mean Ribosome Load and Translation Efficiency increases after optimization** 

Unlike the mRNA abundance, the MRL is not a DNA-specific metric and does not require a target DNA or mRNA sequence for optimization. The FramePool [33] model can predict the MRL value for 5’ UTR sequences 

bioRxiv preprint doi: https://doi.org/10.1101/2023.01.30.526198; this version posted July 18, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

Generating UTR sequences 7 

**==> picture [456 x 228] intentionally omitted <==**

Fig. 3: **Overall performance of gene expression, TE, and MRL optimization A)** The expression change after 3,000 iterations of optimization for 8 DNA samples shows that the model successfully generates 5’ UTR sequences and optimizes a majority of those to improve the original expression. The values are TPM Expression values, and the optimization yields higher predicted gene expression in 80% of the DNAs. **B)** Here is shown the translation efficiency change of 64 optimized generated 5’ UTR sequences. In this case, a 97% majority of the sequences yield substantially higher TE after optimization. **C)** Similar to gene expression and TE, optimization is effective for the majority of the sequences and performs better for sequences with low initial MRL values. **D, E, and F)** Here, we show the initial gene expression, TE, and MRL values for the corresponding samples in panels D, E, and F, respectively. For all three panels, initial values tend to increase towards the right. We see that it is more likely for the optimization to degrade performance for samples with high initial TE or gene expression values. Unlike gene expression and TE, degradation in the predicted MRL of the optimized 5’ UTRs is rare. 

of any length and does not require the UTR sequence to be attached to an mRNA sequence. We use this model and optimize the initially generated 64 5’ UTRs for 10,000 iterations. The results show increased MRL in more than 95% of the generated 5’ UTRs (See Figure 4A). The number of used sequences can be increased, but we would expect similar results as each sequence is optimized separately, and the gradients are not merged. We also demonstrate in Supplementary Figure 2, that the model learns a meaningful latent space with respect to the predicted MRL values for the generated and optimized sequences. 

Another model we use to optimize our generated 5’ UTRs is the MTtrans model [76], which predicts translation efficiency. Translation efficiency is another proxy for the rate that a cell translates mRNA. MTtrans is trained on various translation profiling datasets, including (i) 3 massively parallel assay (MPRA) polysome profiling datasets and (ii) 3 ribosome profiling datasets. The model trained on MPRA datasets is called _3M_ , the model trained on ribosome profiling datasets is called _3R_ , and the model trained on all datasets is called _3M3R_ . Here, we use the MTtrans _3R_ model to optimize generated 5’ UTRs for higher translation efficiency (TE). The results in Figure 4B show that the optimization yields a substantial increase in TE values. To combine the optimization for mRNA abundance and translation efficiency, one can optimize many sequences for gene expression first and then select the ones also with higher MRL or translation efficiency. We also present our two-step optimization results in Section 2.11. 

In addition to the TE prediction using the 3R model, the MTtrans 3M model allows us to extract important motives from the MPRA datasets used for training the model [57]. It outputs a set of 256 7-mers as motives that affect the predicted MRL more than others, both positively and negatively. During MRL optimization using the FramePool model, we observed that the number of motives affecting the MRL negatively was reduced 

bioRxiv preprint doi: https://doi.org/10.1101/2023.01.30.526198; this version posted July 18, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

8 Barazandeh et al. 

by 53% on average after optimization, while positive motives were mostly preserved or increased. This shows that optimization using our model eliminates the negative motives based on the gradients backpropagated from the MRL prediction model. 

To further analyze the results of the optimization, we compare different characteristics of the generated sequences and the optimized ones for both TE (See Supplementary Figure 3) and MRL (See Supplementary Figure 4) optimizations. We see that both TE and MRL optimization favor longer UTR sequences and lower GC content. In terms of MFE, both optimizations reduce the average absolute MFE of the sequences slightly. However, there is no clear correlation between the predicted TE and MFE values in both cases. 

**==> picture [384 x 128] intentionally omitted <==**

Fig. 4: **Overall performance of MRL and TE optimization. A)** . The optimization for higher MRL using FramePool results in sequences with a considerably high average MRL of 7.6. The optimization result may vary depending on the initial random sequences, and it optimizes almost all sequences to MRLs higher than 7. **B)** . Translation efficiency reaches a high value of 33 after optimization. The initial values are all around the average TE of the natural samples, and optimization increases the average more than 32-fold, and the highest optimized value is close to the maximum value of the natural sequences. The optimized values here are behind the initial values in all panels, and for the few sequences where the blue bar is not shown, the optimized value is smaller than the initial value. 

## **2.9 Optimization improves the expected expression for specific target genes** 

As discussed above, our optimization procedure increases the gene expression when we optimize multiple generated 5’ UTRs for multiple gene sequences (optimization based on average). Instead, we can work with a single target gene as well. To optimize 5’ UTRs for a specific gene, we generate 64 sequences using a fixed seed and optimize them for higher expressions when placing the UTR of the target gene only. 

We optimize 5’ UTRs for the _TLR6_ , _IFNG_ , _TNF_ , and the _TP53_ genes from the human genome. Noreen and Arshad [48] discuss the role of the _TLR6_ gene in the regulation of innate as well as adaptive immunity. Based on its role in the immune system, the expression level of this gene can affect the immune response. _IFNG_ ( _IFN-γ_ ) gene also has a role in the immune system and encodes an important cytokine, interferon-gamma, for immune response. [9, 61]. Similarly, _TNF_ or _TNF-α_ is the tumor necrosis factor gene and encodes cytokines that play a crucial role in the immune system’s inflammatory response. Finally, _TP53_ gene is one of the most important tumor suppressor genes and encodes the P53 protein [37, 49]. Controlling the expression of these genes has important implications in the immunology and oncology fields. These are provided as examples to show the capacity of the model to increase the expression of specific target genes. This approach can be used on any gene for expression optimization, both to increase and decrease expression. 

We show in Figure 5 that optimization for these genes improves gene expression for more than 95% of the generated 5’ UTRs. It provides a 4-fold, 37%, 4.2-fold, and 63% increase in expression on average for each gene, respectively. These results show that optimization is successful on average, and users can pick the top generated sequence for their application. The performance increase for the highest expression yielding 5’ UTR is 8-fold, 3-fold, 32-fold, and 3.3-fold for each respective gene. This optimization results in 2.2-fold increase in 

bioRxiv preprint doi: https://doi.org/10.1101/2023.01.30.526198; this version posted July 18, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

Generating UTR sequences 

9 

the average expression of the mentioned 4 genes together. The sequences of the best-performing 5’ UTRs for these genes are provided in Supplementary Table 1. 

Moreover, we observe that the GC content of the sequences increases with gene expression optimization, and the best-performing sequences exhibit GC content as high as 85 percent. The GC content of some natural sequences even exceeds this number. It should be noted that even though high GC content can lead to higher mRNA expression levels [3] [36], it may not be desirable in all circumstances due to various concerns such as stability [35]. To address this, we incorporate a control mechanism in our optimization process, allowing us to limit the maximum level of GC content for the selected best-performing sequences. For optimization results with an upper bound of 65 percent for the GC content of the optimized sequences, please refer to Supplementary Figure 1. The procedure still substantially increases the expected expression of all four genes. 

## **2.10 Synthetic 5’ UTRs yield higher predicted expression for target genes compared to their natural 5’ UTRs** 

Our main goal in this study is not to replace existing 5’ UTRs of natural genes. The experiments in the previous subsections with a single or a set of target genes are to show that the optimization mechanism can tailor the initially generated (synthetic) 5’ UTR sequences toward a goal (maximize expression) using natural gene sequences as templates/examples when their UTR sequences are replaced with the generated and the optimized UTR sequences. Our approach is rather intended for novel and synthetic DNA molecules with some desired properties, such as binding to another protein after translation. 

Yet, in this subsection, we investigate if the 5’ UTRs we generate yield higher predicted expression compared to the natural 5’ UTRs. For each of the _TLR6_ , _IFNG_ , _TNF_ , and _TP53_ genes, we generate 64 5’ UTR sequences and pick the sequence that maximizes the expected expression and compare this value with the expected expression of the gene using their natural 5’ UTRs. We observe that the sequences we generate yield 8-fold, 3-fold, 32-fold, and 3.3-fold increases in the expected expression, respectively. 

## **2.11 Joint optimization results in both higher translation efficiency and gene expression** 

As shown in Sections 2.7 and 2.8, independent optimizations for translation efficiency and mRNA abundance yield positive results. Nevertheless, optimizing one does not necessarily increase the other. Here, we also consider the case where optimizing 5’ UTR sequences for both higher translation rate and mRNA abundance for a target gene. We use the same set of 4 genes used in Section 2.9. We use a sequential optimization procedure to achieve this goal. Since TE optimization is gene agnostic and mRNA abundance optimization is gene-specific, we first optimize the sequences _z_ for higher translation efficiency for 1,000 iterations. Then, we use the optimized _z_ as the starting point for mRNA abundance optimization. The optimization first increases the average TE from negative to positive. That is, the average value is increased from 0.27 to 30.9. Then, the TE-optimized sequence is further optimized for mRNA abundance for each of the target genes for 1,000 iterations. Although the second optimization procedure slightly decreases the average translation efficiency from 1.49 to slightly above zero for certain genes, both the translation efficiency and mRNA abundance are higher compared to the initially generated sequences, as shown in Figure 6. In addition, we observe that our two-step optimization performs better than optimizing for these two scores simultaneously. The sequences of the best-performing 5’ UTRs after joint optimization for these genes are provided in Supplementary Table 2. 

## **2.12 Regulatory Elements are Conserved in UTRGAN-generated and -optimized Sequences** 

One of the most important regulatory elements in 5’ UTRs are uORFs, which play various roles, such as translation reinitiation [7, 16, 32]. We obtain the set of known human uORF sequences from uORFdb [44] (n = 2,422,112) and search for human uORFs with as short as 7bp and as long as 64bp, which includes 402,140 sequences, in the set of sequences of interest. Figure8A shows the number of uORFs found given in each sequence set. Note that we have a larger set of natural UTRs, so the corresponding count is normalized. We observe that there are a substantial number of uORF elements present in our UTRGAN-generated/optimized sequences, while very few of them are maintained in the sequences optimized by Optimus 5-Prime. 

IRES sequences are another set of RNA elements utilized in cap-independent translation as part of the protein synthesis process [59]. IRES sequences are most frequently found in 5’ UTR regions and are used by cells 

bioRxiv preprint doi: https://doi.org/10.1101/2023.01.30.526198; this version posted July 18, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

10 Barazandeh et al. 

**==> picture [384 x 271] intentionally omitted <==**

Fig. 5: **Expression optimization for specific target genes.** In addition to optimizing for random genes, it is possible to optimize many generated UTR sequences for specific genes. Here is shown the result of optimization for four specific genes. _TLR6_ , _IFNG_ , _TNF_ , and _TP53_ genes show a substantial increase in the expression for optimized sequences compared to initial predicted expression values. The optimization shows 4-fold, 37%, 63%, and 4.2-fold increase in expression on average for _TLR6_ , _INFG_ , _TNF_ , and _TP53_ , respectively. The optimized expression values are behind the initial values in all panels, and for the few sequences where the blue bar is not shown, the optimized value is smaller than the initial value. 

to increase the translation rate of certain genes [34]. Here, we obtain the human IRES elements from the IRESBase database [75] and compare the sequence sets of interest with respect to their maximum pairwise alignment scores to IRES elements. We use alignment as IRES sequences tend to be relatively long (longer than 128bp). As shown in Figure8D, UTRGAN-optimized sequences have substantially higher alignment scores compared to the generated ones and sequences optimized by Optimus 5-Prime. 

We also investigate if the generated sequences are enriched with elements such as Kozak sequences and G- quadruplexes (G4) in the sequence sets of interest. G4s are elements with specific structures in G-rich regions of the 5’ UTR that affect the stability of the mRNA sequence [8,19]. We detect G4 structures using the G4Boost model [12]. Kozak sequences are usually located in the non-coding region upstream of the translation initiation site [74]. In addition to the consensus Kozak sequence (GCCGCCRCCAUGG), alternative sequences are known to play a similar regulatory role [72, 73]. However, we do not see any of the Kozak sequences in many of the natural 5’ UTRs, as shown in Figure 8C. We search for exact matches of these alternative Kozak sequences with different initiation start codons (’AUG’, ’AUA’, ’CUG’, and ’GUG’) in the sequences [46,73]. As shown in Figure8A and Figure8B, respectively, UTRGAN-generated and optimized sequences include many instances of G-quadruplexes and Kozak sequences while in the sequences optimized using Optimus 5-Prime they rarely occur. 

## **2.13 Motif Analyses Provide Insights on Learned Regulatory Patterns** 

We perform a motif analysis on the 1,024 UTRGAN-optimized sequences for _de-novo_ motif identification. We use the MEME suite [5, 6] which yields the set of motives that are enriched given a sequence set. We 

bioRxiv preprint doi: https://doi.org/10.1101/2023.01.30.526198; this version posted July 18, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

Generating UTR sequences 

11 

**==> picture [384 x 385] intentionally omitted <==**

Fig. 6: **Jointly optimizing for TE and mRNA expression** The generated sequences are first optimized for high TE for 1,000 iterations, and then the sequences resulting from the optimization are used as the starting latent vector for gene expression optimization for another 1,000 iterations. As seen for the four genes, _TLR6_ , _IFNG_ , _TNF_ , and _TP53_ , the two-step optimization results in higher gene expression and translation efficiency. The predicted gene expression increases up to 12-fold, 1.8-fold, 10-fold, and 2.8fold with respect to the natural 5’ UTRs of the genes, respectively. The maximum predicted TE after optimization is at least 77% higher than the natural 5’ UTR of the target genes. The optimized expression values are behind the initial values in all panels, and for the few sequences where the blue bar is not shown, the optimized value is smaller than the initial value. The box plot characterizes the TE values using the 25th, 50th, and 75th, also known as quartiles (Q1, median, Q3) and the interquartile range (IQR = Q3 - Q1), with whiskers extending to a maximum of 1.5 times the IQR. Outliers beyond the whiskers are plotted separately. 

bioRxiv preprint doi: https://doi.org/10.1101/2023.01.30.526198; this version posted July 18, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

## 12 Barazandeh et al. 

retrain the top 50 motives of length 7-15 bps for each sequence set of interest (UTRGAN-generated/optimized and Optimus 5-Prime-optimized). We use the same tool to identify the top 50 important motives in natural 5’ UTRs, human uORF sequences, and IRES sequences. Then, we use the TomTom motif comparison tool [30] to find the top-3 motif matches across these two groups (e.g., UTRGAN-optimized vs IRES). In Figure 7, we show the top matches between the natural sequences (5’ UTR, uORFs, and IRES) and UTRGANoptimized sequences (See Supplementary Figure 6 for the same comparison for UTRGAN-generated sequences). Analyzing these motives, we observe that some motives in generated sequences seem to disappear or get modified during the optimization as the _de novo_ motif identification results in different motives for generated and optimized sequences. These results show that UTRGAN successfully maintains important motives found in natural sequences, and optimization results in meaningful changes in the number of present regulatory elements for high efficiency in the desired target. 

We also observe that UTRGAN-optimized sequences result in more ’U’ rich motives in contrast to the initially generated sequences that are ’A’ rich instead. Studies show that ’U’ rich sequences in cancerous cells are overregulated, and there is a correlation between the percentage of ’U’ and high translation in related genes [45, 71]. In line with this observation, our optimization scheme aims for patterns with higher ’U’ content to achieve a higher translation rate. 

**==> picture [432 x 296] intentionally omitted <==**

Fig. 7: **Top Matching Motives between UTRGAN-optimized and various natural sequences.** The top-3 motif matches between the sequences optimized using UTRGAN and the natural 5’ UTR, uORF, and IRES sequences are shown on panels **A** , **B** , and **C** , respectively. The leftmost motif is the top match for each category. 

## **2.14 The cytotoxic effect of TNF-** _**α**_ **proteins containing synthetic UTRs exhibit higher translation** 

Via in-vitro experiments, we test the efficiency of the designed UTRs. We compare the translation rate of the TNF- _α_ protein when using (i) the UTRGAN-generated/optimized 5’ UTRs, and (ii) the human _β_ -globin 

bioRxiv preprint doi: https://doi.org/10.1101/2023.01.30.526198; this version posted July 18, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

**==> picture [144 x 10] intentionally omitted <==**

**----- Start of picture text -----**<br>
Generating UTR sequences 13<br>**----- End of picture text -----**<br>


**==> picture [476 x 179] intentionally omitted <==**

Fig. 8: **Regulatory element analysis of UTRGAN-generated, UTRGAN-optimized, Optimus 5-Prime-optimized and natural 5’ UTR sequences.** The elements analyzed here include uORF, IRES, Alternative Kozak, and G4 sequences, which are shown on panels **A** , **B** , **C** , and **D** , respectively. We count the occurrence of each regulatory element in natural 5’ UTR, generated, UTRGAN-optimized, and Optimus 5-Prime-optimized sequence sets. Note that all sets except the natural 5’ UTR set have 1,024 sequences. So, we normalize the latter to show a number of hits for 1,024 sequences on average. 

5’ UTR. TNF- _α_ is a pleiotropic cytokine involved in the various physiopathological processes and is known to induce cytotoxicity in select target genes, leading to cell death. The MCF-7/MX cell line is known to be vulnerable to TNF- _α_ protein. We quantify the effect of the synthetically generated UTRs on the translation rate of this protein by using the cytotoxic effect on MCF7 cells as a proxy. 

We optimize the 5’ UTR sequences with respect to the mean ribosomal load (See Methods for details). To be sure about the initiation of translation, we manually add the consensus Kozak sequence (GCCGCCACCAUGG) at the 3’ end of the 5’ UTRs (both synthetic and natural). Consequently, we design an mRNA containing the 5’ UTR region with the full-length protein sequence, encompassing the first 76 amino acids of the TNF- _α_ protein. This specific region acts as a leader sequence for the protein’s secretion in its natural process [68]. Subsequently, we transcribe these mRNAs in-vitro and use them to transfect HEK293T cells, which possess a high protein production capacity and the necessary elements for secretion, such as ADAM10 and ADAM17 sheddases [52]. 

We conduct all experiments under precisely controlled conditions for all mRNA samples, ensuring that any observed effects were solely attributable to the 5’ UTRs. Given that TNF- _α_ induces a cytotoxic effect on MCF7 cells and inhibits their proliferation, we design an assay to quantify the TNF- _α_ produced from given in-vitro transcribed mRNAs by comparing the viabilities of the MCF7 cells. According to the viability results, as shown in Figure 9, all of the UTRGAN-generated and then optimized 5’ MRL UTRs exhibit a significantly higher cytotoxic effect than the 5’ human _β_ -globin UTR at a 90 percent confidence level where three of them have a 95 percent confidence level with respect to the one-tailed Student’s t-test. 

## **3 Discussion** 

We introduce UTRGAN, the first framework for developing synthetic 5’ UTR sequences optimized towards a target feature. Our approach enables us to generate sequences with similar attributes to the Human 5’ UTR samples without the need for exploring intractable search space of DNA sequences that have lengths of up to 128 nucleotides. We advance the state-of-the-art, which relies on optimizing existing UTRs via modifications and by generating sequences from scratch. Our model can also generate sequences of variable lengths, further increasing the possible space of generated sequences. 

UTRGAN is a robust framework for synthetic 5’ UTR engineering and is applicable to numerous applications for genetic circuit design. The model’s components consist of a GAN adopted to be trained on the Human natural 

bioRxiv preprint doi: https://doi.org/10.1101/2023.01.30.526198; this version posted July 18, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

14 Barazandeh et al. 

**==> picture [360 x 183] intentionally omitted <==**

Fig. 9: **Cytotoxicity level of TNF-** _α_ **with natural and UTRGAN-generated and then UTRGAN-optimized 5’ UTRs.** Shown here are the effects of TNF- _α_ proteins in transfecting MCF7 cells. These values show the level of translation using different 5’ UTRs, including the human _β_ -globin and 5 generated/optimized UTRs. The designed UTRs are more effective than the human _β_ -globin UTR in upregulating the translation of the TNF- _α_ mRNA. 

5’ UTR dataset and state-of-the-art prediction models for MRL, TE, and mRNA abundance [33] [76] [1]. Our model can potentially optimize sequences for given any objective function as long as a differentiable prediction model exists to predict the target metric for a 5’ UTR sequence. We can maximize and minimize the target feature. Similarly, the model can work with classification models to generate sequences of a particular class if the prediction model is replaced with such a classifier. 

Although UTRGAN can generate and optimize sequences with desirable characteristics, the optimization can lead to decreased TE or mRNA in less than 5% of the cases for TE in the worst optimization and 20% of the cases for mRNA abundance for optimizing UTRs for multiple genes, while it rarely happens for MRL optimization (Figure 3C). One possible reason for decreased expression is the limitation with regard to the predictor model (Xpresso). It operates on the entire DNA (gene) sequence, and while back-propagating the gradient to update the sequence, we can only use part of the gradient that corresponds to the 5’ UTR. Thus, changing the 5’ UTR but not the rest of the sequence might lead the model to end up at a worse point in the loss space, and changing the rest of the DNA is not desirable for the target application, which requires the rest of the DNA to remain unchanged. Furthermore, in both mRNA expression and TE optimization, we observe that the decreased scores tend to occur when the optimization procedure starts with a sequence that yields a high score, as seen in Figure 3D and E). In such a case, users can use the starting sequence and discard the optimization. 

We expect to see wide use of data-driven sequences generated using deep learning methods in the near future. Generating 5’ UTRs utilizing this approach is practical and does not require massive computational resources. While we focus on 5’ UTRs, it is straightforward to generalize the framework to generate 3’ UTRs or other regulatory elements. It is also possible to use other generative models, such as variational autoencoders or diffusion models. Generating sequences with regulatory roles enables researchers to conduct experiments in a much shorter time, which can be particularly beneficial in mRNA vaccine production and mRNA-based therapeutics. 

bioRxiv preprint doi: https://doi.org/10.1101/2023.01.30.526198; this version posted July 18, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

Generating UTR sequences 

15 

## **4 Methods** 

## **4.1 Datasets and the Experimental Setup** 

We obtain the natural UTR sequence data from UTRdb 2.0 [41], a complete database of 3’ and 5’ UTR sequences of various organisms. We use only the Human 5’ UTR samples. The length of the sequences ranges from 30 bp to 600 bp. However, this range is too wide for a CNN model since all the sequences should be padded up to the longest sequence, making padding longer than the sequence itself in most cases. Therefore, we limit the length of the training between 64 bp and 128 bp. This subset contains 33,250 natural 5’ UTR sequences. We use 90% of the samples for training and 10% of the samples for validation. We train the model with batches of size 64. We obtain the DNA sequences of Human genes used for optimization from the Ensembl Biomart tool [18]. 

We encode the data using one-hot encoding, and the dimension of each UTR is (128 _,_ 5), where 128 is the maximum size. and 5 is the dimension of the one-hot vector for each nucleotide. The DNA alphabet in onehot encoded as follows: _A_ :(1,0,0,0,0), _C_ :(0,1,0,0,0), _G_ :(0,0,1,0,0), _T_ :(0,0,0,1,0), _X_ :(0,0,0,0,1) where _X_ is the padding character used when the sequence is shorter than 128 bp. This padding is necessary because the input of the Critic as a convolutional neural network has to be in fixed dimensions, and the sequences naturally vary in length. In addition, to generate truly random sequences, we select a random length between 64 and 128 nucleotides and then select each nucleotide randomly from the DNA alphabet. We use 2048 random, 2048 generated, and all the 33,250 natural sequences in all the analyses unless stated otherwise. See Supplementary Notes 2.1 for details about the hardware details and Supplementary Notes 2.2 for hyperparameter optimization. The code is available at https://github.com/ciceklab/UTRGAN. 

## **4.2 The Model** 

## **Overall Architecture** 

The generative model used here is a variant of a Generative Adversarial Network (GAN) [27]. The input of the GAN is a random noise sample _z_ , and we train the GAN to generate realistic 5’ UTR sequences. The GAN learns to map the noise to the 5’ UTR space. Then, we can optimize the model to generate specific sequences by optimizing the input noise only. The optimization performed here does not update the weights of the generator and changes the input noise _z_ instead. 

The sequences generated by the GAN are scored by the selected scoring models. We use three deep convolutional neural networks to score the generated sequences. The mRNA abundance scoring model [1] predicts the log TPM expression of a given gene sequence, including a 5’ UTR. Xpresso provides three models for predicting median expression among many cell types, K562 erythroleukemia cells and GM12878 lymphoblastoid cells [1]. We use the median prediction model in this study, but the optimization can be performed for specific cell types using the mentioned models. The models used to predict the ribosome load and translation efficiency of the 5’ UTR require only the 5’ UTR sequence as input [33] [76]. We use the MTtrans 3R model that predicts TE values as a proxy for translation rate by inputting only the 5’ UTR sequence [76]. All models and the generator are differentiable, which enables us to optimize the input _z_ with Stochastic Gradient Ascent by updating it in multiple iterations. Sequences are fine-tuned for 3,000 iterations for optimizing expression and 10,000 for optimizing MRL and TE. iterations and the performance in each iteration is stored. The version with the top performance is picked as the final optimized version of that sequence. 

We also attempted to train a VAE for designing UTRs, as VAEs also provide us with a latent space that we can use for optimization. We were initially unable to train a VAE using one-hot encoded input sequences as UTRGAN does. The model did not converge. As a second attempt, we tried to train a VAE using byte-pair encoding (BPE) [23] tokenized UTR sequences, but the model failed to learn the pattern of the paddings and was, in most cases, incapable of generating sequences with padding only at the end of the sequence. Our best attempts in training a VAE resulted in a model generating semantically meaningless or very biased GC content (mostly around 100 percent GC content) sequences. 

**Generative Model Architecture** The GAN used here is based on the original Wasserstein GAN (WGAN) [4] model that is a Convolutional GAN model [53] with the Wasserstein loss [22] and Gradient-Penalty that improves the stability of the training [29]. 

bioRxiv preprint doi: https://doi.org/10.1101/2023.01.30.526198; this version posted July 18, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

16 Barazandeh et al. 

The layers of the deep learning model are modified to fit this task based on the dimensions of the data, with 128 nucleotides, each represented by a vector of length 5. The generator _G_ consists of a dense layer to increase the dimension of the input noise, following five residual convolution blocks, all using the same number of channels. Finally, the output of the last residual block is fed to a convolution layer with five output channels following a softmax layer, the output of which is the one-hot encoded sequence. See Supplementary Table 6 for details on the layer dimension of the generator. The input is a random vector of length 40, sampled from a normal distribution with a mean of zero and a standard deviation of 1.0. Technically called critic, the Discriminator _D_ is a convolutional neural network with five residual blocks following a dense layer with one output. See Supplementary Table 7 for details of the critic layers. Unlike the original DCGAN model [53], there is no activation function at the output of the dense layer of the critic, as the output is an unbounded score and not a probability [4]. The parameters of the critic are updated 5 times for every update performed on the generator. This means that the critic is updated 5 times more than the generator. 

The initial weights of the network are sampled from a normal distribution with mean = 0 and standard deviation = 0.1. In the loss function, as shown in Equation 1, the generator learns to minimize the distance between the distribution of the critic’s scores for the natural and generated sequences. The first part of the loss function belongs to the original WGAN model [4], and the second part includes the gradient penalty and its coefficient _λ_ . Here, _x_ and _x_ ˜ are the natural and generated samples, where we sample _x_ ˆ _∼ Px_ ˜ uniformly along straight lines between pairs of points sampled from the data distribution P _r_ and the generator distribution P _g_ for the computation of the gradient penalty. The gradient penalty improves the training of the GAN by enforcing the Lipschitz constraint as the model proposes [29], and this allows training for a higher number of iterations. Here, we train our model for 3,000 epochs. 

**==> picture [387 x 19] intentionally omitted <==**

**Expression Prediction Optimization** The Xpresso model can predict the expression of a one-hot encoded DNA sequence with a fixed length of 10,500 nucleotides. The model receives sequences of 3,500 nucleotides downstream and 7,000 nucleotides upstream of a Transcription Start Site (TSS) and predicts the log TPM expression for the sequences. 

Let _z_ 0 denote the initial latent vector, then the generator inputs the latent vector ( _G_ ( _z_ 0)) and generates the 5’ UTR, which we call _Ug_ . _S_ denotes the gene sequence for which we design the 5’ UTR with the original 5’ UTR _Ur_ . The expression prediction model is denoted as _E_ ( _S_ ) where _S_ is the input sequence. 

To carry out the optimization, the initial 5’ UTRs are first generated using a fixed seed for the random latent vector. They are attached to the selected gene sequences, replacing the original 5’ UTRs, and the initial expression is measured. We define _R_ as the function to replace the original 5’ UTR _Ur_ with the generated 5’ UTR _UG_ while maintaining the length of _S_ and the TSS position on the sequence (see Equation 2). The original position of the TSS in the DNA samples is the 7000th nucleotide from the start. The length of a sequence is obtained via the _len_ function. We use the bracket notation to slice the sequences. 

**==> picture [415 x 11] intentionally omitted <==**

To perform the Gradient Ascent to the input latent vector for optimization, we first calculate the gradient of the output of the Xpresso model with respect to its input DNA sequences (Equation 3) and slice the part of the gradient that corresponds to the 5’ UTR from the 7000th to up to 7128th index where the 5’ UTR is located depending on _L_ which is the length of the generated 5’ UTR. In the next step, the gradient of the generator is calculated with respect to the input noise vector. 

**==> picture [380 x 24] intentionally omitted <==**

Updating the noise vector according to the gradient is supposed to increase the expression in the following iteration. This iteration is repeated 3,000 times by updating the input latent vector _znew_ = _z_ 0 + _[∂E]_[(] _[R]_[(] _∂z[G]_[(] 0 _[z]_[0][)] _[,][S]_[))] . We store the history of predicted expression values for each iteration and pick the best-performing sequence as the 

bioRxiv preprint doi: https://doi.org/10.1101/2023.01.30.526198; this version posted July 18, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

Generating UTR sequences 

17 

optimized version. Although the optimization is performed on the batch of sequences, the final sequences are selected independently as if the same optimization was performed separately for each element of the latent vector. This is to enable batch optimization instead of performing optimizations on individual UTRs separately. 

**Mean Ribosome Load and Translation Efficiency Prediction Optimization** The FramePool model was trained on UTR sequences of lengths up to 100 bp. It utilizes the Frame-slice layer, which allows it to predict the MRL value for 5’ UTR sequences of any length [33]. Frame-slicing slices the sequence into 3-mers or codons, referred to as frames. It applies global pooling on the indices, which lets it work with sequences of any size. To perform the optimization with this model, again, we use the Gradient Ascent algorithm. Here, slicing is not required as the model only inputs the UTR, and the derivatives are taken directly on the 5’ UTR sequence. Considering the MRL prediction model as _M_ and the initial latent vector as _z_ 0 again, the gradient is calculated as shown in Equation 4. 

**==> picture [320 x 24] intentionally omitted <==**

We apply the gradient by updating the input vector _znew_ = _z_ 0+ _[∂M]_[(] _∂z[G]_ 0[(] _[z]_[0][))] . This is repeated for 10,000 iterations, and then the optimized sequences are selected as done for expression maximization and explained in Section 4.2. TE optimization using MTtrans _3R_ is performed similarly with a maximum of 10,000 iterations, and the best-performing sequences are selected as mentioned above. 

## **4.3** _**In vitro**_ **Experiments** 

As discussed in the results, we compare the generated 5’ UTRs and the human _β_ -globin 5’ UTR in the translation of the TNF- _α_ protein. The methodology of the conducted experiment is explained in detail in the sections below. 

**Assembling of the constructs** For the in vitro transcription (IVT) constructs, we utilized the pUC57-T7 promoter-Human -globin 5’ UTR-sfGFP- Human -globin 3’ UTR-118 poly(A) construct previously obtained from Genewiz for our laboratory. Five UTRs were selected randomly from a pool of top ten _de novo_ UTRGANgenerated and UTRGAN-optimized UTRs based on mean ribosomal load (MRL). This pool of UTRs was designated as UTR1 to UTR10 (see Supplementary Table 4) to simplify labeling. The selected ones UTR2, UTR5, UTR7, UTR9, UTR10, and the human _β_ -globin 5’ UTR (used as a control) were cloned into the pUC57 vector as described earlier, which includes a coding region for human TNF _−α_ . The human TNF _−α_ coding region _−_ was sourced from the pLI TNF plasmid [52] (deposited to Addgene by Veit Hornung, Addgene #171179). The selected 5’ UTR regions were incorporated into the coding region through polymerase chain reaction (PCR) and then ligated into the digested pUC57 vector instead of sfGFP. Following cloning, sequence verification of the constructs was conducted using Sanger sequencing (Genewiz). Throughout the cloning process, the DH5- _α_ strain of _Escherichia coli_ was employed. 

_**In vitro**_ **transcription and removal of the inorganic contaminants** The cloned plasmids were isolated using GeneJET Plasmid midiprep kit (Thermo Scientific) from overnight-grown bacterial cultures. Linearization was achieved using a single restriction enzyme located at the end of the poly(A) tail. The linearized plasmids were purified using the Nucleic Acid Purification Kit (Monarch). To generate the IVT mRNAs, we employed the HiScribe® T7 ARCA mRNA kit (NEB). The resulting mRNAs were purified using the Monarch RNA cleanup kit (NEB). Following nanodrop analysis of the mRNAs, isopropanol precipitation [28] was performed if any inorganic contaminants affecting the A230/260 ratio were detected. This involved mixing the mRNA samples with an appropriate amount of 3 M sodium acetate solution (pH 5.2) to achieve a final concentration of 0.3 M, followed by adding an equal volume of isopropanol. The mixture was then incubated at -20°C overnight. After incubation, the mRNAs were recovered by centrifugation at 14,000 g for 10 minutes. The resulting pellet was washed with 500 µl of ice-cold 70% ethanol and centrifuged under the same conditions. Any remaining ethanol was evaporated, and nuclease-free water was used to dissolve the mRNA samples. These samples were then stored at -80°C until the transfection experiments were conducted. 

bioRxiv preprint doi: https://doi.org/10.1101/2023.01.30.526198; this version posted July 18, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

18 Barazandeh et al. 

**Cell line maintenance** We utilized the HEK293T and MCF7 mammalian cell lines for subsequent experiments. To prepare a complete growth medium for both cell lines, 440 ml of high glucose Dulbecco’s Modified Eagle’s Medium (DMEM) was mixed with 50 ml of heat-inactivated Fetal Bovine Serum (FBS), 5 ml of 100x L-Glutamine (200 mM), and 5 ml of 100x Penicillin/Streptomycin. This mixture was then filtered using a Corning Disposable Filter Unit with a pore size of 0.45 µm. The resulting medium was stored at +4°C. Cell media were changed every other day, and subculturing of both cell lines was performed when they reached 90% confluency. 

**mRNA transfection and sample collection** For the production of human TNF- _α_ under different UTRs, mRNA transfection was performed on HEK293T cells. These cells were seeded into 6-well plates at a density of 300,000 cells per well, with each well containing 1 ml of growth medium. Following a 24-hour incubation period in a 37°C humidified incubator with 5% CO2, the media were aspirated, and 1 ml of fresh medium was added to each well. Subsequently, 5 µg of IVT mRNAs containing the 5’ UTRs (including human _β_ -globin, UTR2, UTR5, UTR7, UTR9, and UTR10) were transfected into the cells using Lipofectamine 3000 (Invitrogen). One well served as a negative control without mRNA to assess the impact of the transfection reagent. The transfected cells were then returned to the incubator for an additional 24 hours. After the incubation, 1.2 ml of supernatant from each well was collected into ice-chilled tubes and kept on ice. To eliminate cellular debris, all samples were centrifuged at 5800 rpm for 5 minutes. The supernatants were concentrated to 400 µl using 0.5 ml 3 kDa centrifugal filters (Amicon) and stored at +4°C for subsequent cytotoxicity experiments, which were planned to be carried out on the same day to prevent degradation. 

**TNF-** _**α**_ **cytotoxicity assay** The cytotoxic effect of TNF- _α_ on cancer cells [70] was evaluated using the previously described methodology [25]. MCF7 cells were seeded into a 96-well plate at a density of 6,000 cells per well, with each well initially containing 100 µl of medium. After a 24-hour incubation period in a 37°C humidified incubator with 5% CO2, the old media were removed, and 65 µl of fresh medium was added to each well. This fresh medium was then combined with 35 µl of the concentrated TNF- _α_ samples obtained from mRNA transfection. Top of Form All samples, including the negative control and those with different 5’ UTRs (such as human _β_ -globin, UTR2, UTR5, UTR7, UTR9, and UTR10), were studied in triplicate. After 48 hours of incubation, the supernatants were removed from the wells, and 90 µl of fresh medium was added to each well. Subsequently, 10 µl of a 5 mg/ml MTT solution was added to the wells, and the plate was incubated for 4 hours at 37°C. Following this incubation, the supernatants were discarded, and 100 µl of DMSO was added to each well to dissolve the formazan crystals. The plate, wrapped in aluminum foil, was then shaken for 15 minutes to ensure complete dissolution of the crystals. The absorbance at 570 nm was measured for each well, and the viability of each treatment was calculated by comparing it with the negative control sample. 

**Competing Interests:** The authors declare no competing interests. 

**Author Contributions:** SB and FO designed and implemented the computational model. SB, AH, UOSS, and AEC wrote the manuscript. UOSS and AEC supervised the study. 

**Data Availability:** All the data used here are available in public repositories. We downloaded the dataset from the UTRdb 2.0 database [41]. The Human gene sequences are exported from Ensemble Biomart [18]. 

**Code Availability:** The source code, including the implementation of the model, the optimization procedure, and the additional scripts used to generate plots are released at http://github.com/ciceklab/UTRGAN. 

## **References** 

1. Agarwal, V., Shendure, J.: Predicting mrna abundance directly from genomic sequence using deep convolutional neural networks. Cell reports **31** (7), 107663 (2020) 

> 2. Andronescu, M., Fejes, A.P., Hutter, F., Hoos, H.H., Condon, A.: A new algorithm for rna secondary structure design. Journal of molecular biology **336** (3), 607–624 (2004) 

> 3. Arhondakis, S., Clay, O., Bernardi, G.: Gc level and expression of human coding sequences. Biochemical and Biophysical Research Communications **367** (3), 542–545 (2008) 

> 4. Arjovsky, M., Chintala, S., Bottou, L.: Wasserstein generative adversarial networks. In: International conference on machine learning. pp. 214–223. PMLR (2017) 

bioRxiv preprint doi: https://doi.org/10.1101/2023.01.30.526198; this version posted July 18, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

Generating UTR sequences 19 

5. Bailey, T.L., Elkan, C., et al.: Fitting a mixture model by expectation maximization to discover motifs in bipolymers (1994) 

6. Bailey, T.L., Johnson, J., Grant, C.E., Noble, W.S.: The meme suite. Nucleic acids research **43** (W1), W39–W49 (2015) 

7. Barbosa, C., Peixeiro, I., Romão, L.: Gene expression regulation by upstream open reading frames and human disease. PLoS genetics **9** (8), e1003529 (2013) 

8. Beaudoin, J.D., Perreault, J.P.: 5 _[′]_ -utr g-quadruplex structures acting as translational repressors. Nucleic acids research **38** (20), 7022–7036 (2010) 

9. Benson, L.N., Liu, Y., Deck, K., Mora, C., Mu, S.: Ifn- _γ_ contributes to the immune mechanisms of hypertension. Kidney360 **3** (12), 2164–2173 (2022) 

10. Burkhardt, D.H., Subramanian, R.R., Cobaugh, C.: Heterologous utr sequences for enhanced mrna expression (Jul 19 2022), uS Patent 11,389,546 

11. Busch, A., Backofen, R.: Info-rna—a server for fast inverse rna folding satisfying sequence constraints. Nucleic acids research **35** (suppl_2), W310–W313 (2007) 

12. Cagirici, H.B., Budak, H., Sen, T.Z.: G4boost: a machine learning-based tool for quadruplex identification and stability prediction. BMC bioinformatics **23** (1), 240 (2022) 

13. Cao, J., Novoa, E.M., Zhang, Z., Chen, W.C., Liu, D., Choi, G.C., Wong, A.S., Wehrspaun, C., Kellis, M., Lu, T.K.: High-throughput 5 _[′]_ utr engineering for enhanced protein production in non-viral gene therapies. Nature communications **12** (1), 4138 (2021) 

14. Castillo-Hair, S.M., Seelig, G.: Machine learning for designing next-generation mrna therapeutics. Accounts of Chemical Research **55** (1), 24–34 (2021) 

15. Chen, C.Y., Tran, D.M., Cavedon, A., Cai, X., Rajendran, R., Lyle, M.J., Martini, P.G., Miao, C.H.: Treatment of hemophilia a using factor viii messenger rna lipid nanoparticles. Molecular Therapy-Nucleic Acids **20** , 534–544 (2020) 

16. Chen, H.H., Tarn, W.Y.: uorf-mediated translational control: recently elucidated mechanisms and implications in cancer. RNA biology **16** (10), 1327–1338 (2019) 

17. Chu, Y., Yu, D., Li, Y., Huang, K., Shen, Y., Cong, L., Zhang, J., Wang, M.: A 5 _[′]_ utr language model for decoding untranslated regions of mrna and function predictions. Nature Machine Intelligence pp. 1–12 (2024) 

18. Cunningham, F., Allen, J.E., Allen, J., Alvarez-Jarreta, J., Amode, M., Armean, I., Austine-Orimoloye, O., Azov, A., Barnes, I., Bennett, R., Berry, A., Bhai, J., Bignell, A., Billis, K., Boddu, S., Brooks, L., Charkhchi, M., Cummins, C., Da Rin Fioretto, L., Davidson, C., Dodiya, K., Donaldson, S., El Houdaigui, B., El Naboulsi, T., Fatima, R., Giron, C.G., Genez, T., Martinez, J., Guijarro-Clarke, C., Gymer, A., Hardy, M., Hollis, Z., Hourlier, T., Hunt, T., Juettemann, T., Kaikala, V., Kay, M., Lavidas, I., Le, T., Lemos, D., Marugán, J.C., Mohanan, S., Mushtaq, A., Naven, M., Ogeh, D., Parker, A., Parton, A., Perry, M., Piližota, I., Prosovetskaia, I., Sakthivel, M., Salam, A., Schmitt, B., Schuilenburg, H., Sheppard, D., Pérez-Silva, J., Stark, W., Steed, E., Sutinen, K., Sukumaran, R., Sumathipala, D., Suner, M.M., Szpak, M., Thormann, A., Tricomi, F.F., Urbina-Gómez, D., Veidenberg, A., Walsh, T., Walts, B., Willhoft, N., Winterbottom, A., Wass, E., Chakiachvili, M., Flint, B., Frankish, A., Giorgetti, S., Haggerty, L., Hunt, S., IIsley, G., Loveland, J., Martin, F., Moore, B., Mudge, J., Muffato, M., Perry, E., Ruffier, M., Tate, J., Thybert, D., Trevanion, S., Dyer, S., Harrison, P., Howe, K., Yates, A., Zerbino, D., Flicek, P.: Ensembl 2022. Nucleic Acids Research **50** (D1), D988–D995 (11 2021). https://doi.org/10.1093/nar/gkab1049, `https://doi.org/10.1093/nar/gkab1049` 

19. Endoh, T., Sugimoto, N.: Mechanical insights into ribosomal progression overcoming rna g-quadruplex from periodical translation suppression in cells. Scientific reports **6** (1), 22719 (2016) 

20. Feldman, R.A., Fuhr, R., Smolenov, I., Ribeiro, A.M., Panther, L., Watson, M., Senn, J.J., Smith, M., Almarsson, , Pujar, H.S., et al.: mrna vaccines against h10n8 and h7n9 influenza viruses of pandemic potential are immunogenic and well tolerated in healthy adults in phase 1 randomized clinical trials. Vaccine **37** (25), 3326–3334 (2019) 

21. Fornace, M.E., Huang, J., Newman, C.T., Porubsky, N.J., Pierce, M.B., Pierce, N.A.: Nupack: Analysis and design of nucleic acid structures, devices, and systems (2022) 

22. Frogner, C., Zhang, C., Mobahi, H., Araya, M., Poggio, T.A.: Learning with a wasserstein loss. Advances in neural information processing systems **28** (2015) 

23. Gage, P.: A new algorithm for data compression. The C Users Journal **12** (2), 23–38 (1994) 

24. Gebre, M.S., Rauch, S., Roth, N., Yu, J., Chandrashekar, A., Mercado, N.B., He, X., Liu, J., McMahan, K., Martinot, A., et al.: Optimization of non-coding regions for a non-modified mrna covid-19 vaccine. Nature **601** (7893), 410–414 (2022) 

25. Ghandadi, M., Behravan, J., Abnous, K., Gharaee, M.E., Mosaffa, F.: Tnf- _α_ exerts cytotoxic effects on multidrug resistant breast cancer mcf-7/mx cells via a non-apoptotic death pathway. Cytokine **97** , 167–174 (2017) 

26. Gillmore, J.D., Gane, E., Taubel, J., Kao, J., Fontana, M., Maitland, M.L., Seitzer, J., O’Connell, D., Walsh, K.R., Wood, K., et al.: Crispr-cas9 in vivo gene editing for transthyretin amyloidosis. New England Journal of Medicine **385** (6), 493–502 (2021) 

27. Goodfellow, I., Pouget-Abadie, J., Mirza, M., Xu, B., Warde-Farley, D., Ozair, S., Courville, A., Bengio, Y.: Generative adversarial networks. Communications of the ACM **63** (11), 139–144 (2020) 

bioRxiv preprint doi: https://doi.org/10.1101/2023.01.30.526198; this version posted July 18, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

20 Barazandeh et al. 

28. Green, M.R., Sambrook, J.: Precipitation of rna with ethanol. Cold Spring Harbor Protocols (2020) 

29. Gulrajani, I., Ahmed, F., Arjovsky, M., Dumoulin, V., Courville, A.C.: Improved training of wasserstein gans. Advances in neural information processing systems **30** (2017) 

30. Gupta, S., Stamatoyannopoulos, J.A., Bailey, T.L., Noble, W.S.: Quantifying similarity between motifs. Genome biology **8** , 1–9 (2007) 

31. Hofacker, I.L., Fontana, W., Stadler, P.F., Bonhoeffer, L.S., Tacker, M., Schuster, P., et al.: Fast folding and comparison of rna secondary structures. Monatshefte fur chemie **125** , 167–167 (1994) 

32. van der Horst, S., Filipovska, T., Hanson, J., Smeekens, S.: Metabolite control of translation by conserved peptide uorfs: the ribosome as a metabolite multisensor. Plant physiology **182** (1), 110–122 (2020) 

33. Karollus, A., Avsec, Ž., Gagneur, J.: Predicting mean ribosome load for 5’utr of any length using deep learning. PLoS computational biology **17** (5), e1008982 (2021) 

34. King, H.A., Cobbold, L.C., Willis, A.E.: The role of ires trans-acting factors in regulating translation initiation (2010) 

35. Konu, Ö., Li, M.D.: Correlations between mrna expression levels and gc contents of coding and untranslated regions of genes in rodents. Journal of Molecular Evolution **54** (1), 35–41 (2002) 

36. Kudla, G., Lipinski, L., Caffin, F., Helwak, A., Zylicz, M.: High guanine and cytosine content increases mrna levels in mammalian cells. PLoS biology **4** (6), e180 (2006) 

37. Lee, Y.J., Seo, H.W., Baek, J.H., Lim, S.H., Hwang, S.G., Kim, E.H.: Gene expression profiling of glioblastoma cell lines depending on tp53 status after tumor-treating fields (ttfields) treatment. Scientific reports **10** (1), 1–14 (2020) 

38. Levenshtein, V.I., et al.: Binary codes capable of correcting deletions, insertions, and reversals. In: Soviet physics doklady. vol. 10, pp. 707–710. Soviet Union (1966) 

39. Liang, Y., Huang, L., Liu, T.: Development and delivery systems of mrna vaccines. Frontiers in Bioengineering and Biotechnology **9** (2021) 

40. Linder, J., Bogard, N., Rosenberg, A.B., Seelig, G.: A generative neural network for maximizing fitness and diversity of synthetic dna and protein sequences. Cell systems **11** (1), 49–62 (2020) 

41. Lo Giudice, C., Zambelli, F., Chiara, M., Pavesi, G., Tangaro, M.A., Picardi, E., Pesole, G.: Utrdb 2.0: a comprehensive, expert curated catalog of eukaryotic mrnas untranslated regions. Nucleic Acids Research **51** (D1), D337–D344 (2023) 

42. Lorenz, R., Bernhart, S.H., Höner zu Siederdissen, C., Tafer, H., Flamm, C., Stadler, P.F., Hofacker, I.L.: Viennarna package 2.0. Algorithms for molecular biology **6** , 1–14 (2011) 

43. Lu, T.K.T., Kellis, M., Cao, J., Pardo, E.M.N., Zhang, Z.: Synthetic 5’utr sequences, and high-throughput engineering and screening thereof (Feb 27 2020), uS Patent App. 16/441,647 

44. Manske, F., Ogoniak, L., Jürgens, L., Grundmann, N., Makałowski, W., Wethmar, K.: The new uorfdb: integrating literature, sequence, and variation data in a central hub for uorf research. Nucleic Acids Research **51** (D1), D328– D336 (2023) 

45. Melo, E.O., de Melo Neto, O.P., de Sá, C.M.: Adenosine-rich elements present in the 5 _[′]_ -untranslated region of pabp mrna can selectively reduce the abundance and translation of cat mrnas in vivo. FEBS letters **546** (2-3), 329–334 (2003) 

46. Nakagawa, S., Niimura, Y., Gojobori, T., Tanaka, H., Miura, K.i.: Diversity of preferred nucleotide sequences around the translation initiation codon in eukaryote genomes. Nucleic acids research **36** (3), 861–871 (2008) 

47. von Niessen, A.G.O., Poleganov, M.A., Rechner, C., Plaschke, A., Kranz, L.M., Fesser, S., Diken, M., Löwer, M., Vallazza, B., Beissert, T., et al.: Improving mrna-based therapeutic gene delivery by expression-augmenting 3 _[′]_ utrs identified by cellular library screening. Molecular Therapy **27** (4), 824–836 (2019) 

48. Noreen, M., Arshad, M.: Association of tlr1, tlr2, tlr4, tlr6, and tirap polymorphisms with disease susceptibility. Immunologic Research **62** (2), 234–252 (2015) 

49. Ozaki, T., Nakagawara, A.: Role of p53 in cell death and human cancers. Cancers **3** (1), 994–1013 (2011) 

50. Ozden, F., Barazandeh, S., Akboga, D., Seker, U.O.S., Cicek, A.E.: Rnagen: A generative adversarial network-based model to generate synthetic rna sequences to target proteins. bioRxiv pp. 2023–07 (2023) 

51. Pardi, N., Hogan, M.J., Pelc, R.S., Muramatsu, H., Andersen, H., DeMaso, C.R., Dowd, K.A., Sutherland, L.L., Scearce, R.M., Parks, R., et al.: Zika virus protection by a single low-dose nucleoside-modified mrna vaccination. Nature **543** (7644), 248–251 (2017) 

52. Pinci, F., Gaidt, M.M., Jung, C., Kuut, G., Jackson, M.A., Bauernfried, S., Hornung, V.: C-tag tnf: A reporter system to study tnf shedding. Journal of Biological Chemistry **295** (52), 18065–18075 (2020) 

53. Radford, A., Metz, L., Chintala, S.: Unsupervised representation learning with deep convolutional generative adversarial networks. arXiv preprint arXiv:1511.06434 (2015) 

54. Robinson, E., MacDonald, K.D., Slaughter, K., McKinney, M., Patel, S., Sun, C., Sahay, G.: Lipid nanoparticledelivered chemically modified mrna restores chloride secretion in cystic fibrosis. Molecular Therapy **26** (8), 2034–2046 (2018) 

55. Rohner, E., Yang, R., Foo, K.S., Goedel, A., Chien, K.R.: Unlocking the promise of mrna therapeutics. Nature biotechnology **40** (11), 1586–1600 (2022) 

bioRxiv preprint doi: https://doi.org/10.1101/2023.01.30.526198; this version posted July 18, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

Generating UTR sequences 

21 

56. Sahin, U., Oehm, P., Derhovanessian, E., Jabulowsky, R.A., Vormehr, M., Gold, M., Maurus, D., SchwarckKokarakis, D., Kuhn, A.N., Omokoko, T., et al.: An rna vaccine drives immunity in checkpoint-inhibitor-treated melanoma. Nature **585** (7823), 107–112 (2020) 

57. Sample, P.J., Wang, B., Reid, D.W., Presnyak, V., McFadyen, I.J., Morris, D.R., Seelig, G.: Human 5 _[′]_ utr design and variant effect prediction from a massively parallel translation assay. Nature biotechnology **37** (7), 803–809 (2019) 

58. Sav, S., Hampson, D.J., Tsang, H.H.: Simard: A simulated annealing based rna design algorithm with quality preselection strategies. In: 2016 IEEE Symposium Series on Computational Intelligence (SSCI). pp. 1–8. IEEE (2016) 

59. Shatsky, I.N., Terenin, I.M., Smirnova, V.V., Andreev, D.E.: Cap-independent translation: what’s in a name? Trends in biochemical sciences **43** (11), 882–895 (2018) 

60. Sultana, N., Hadas, Y., Sharkar, M.T.K., Kaur, K., Magadum, A., Kurian, A.A., Hossain, N., Alburquerque, B., Ahmed, S., Chepurko, E., et al.: Optimization of 5 _[′]_ untranslated region of modified mrna for use in cardiac or hepatic ischemic injury. Molecular Therapy-Methods & Clinical Development **17** , 622–633 (2020) 

61. Sun, Y., Hu, B., Stanley, G., Harris, Z.M., Gautam, S., Homer, R., Koff, J.L., Rajagopalan, G.: Interferon- _γ_ is protective in cytokine release syndrome-associated extrapulmonary acute lung injury. American Journal of Respiratory Cell and Molecular Biology (2022) 

62. Trotta, E.: On the normalization of the minimum free energy of rnas by sequence length. PloS one **9** (11), e113380 (2014) 

63. Ulmer, J.B., Geall, A.J.: Recent innovations in mrna vaccines. Current opinion in immunology **41** , 18–22 (2016) 

64. Vinh, L.V., Lang, T.V., Binh, L.T., Hoai, T.V.: A two-phase binning algorithm using l-mer frequency on groups of non-overlapping reads. Algorithms for Molecular Biology **10** (1), 1–12 (2015) 

65. Vogel, A.B., Kanevsky, I., Che, Y., Swanson, K.A., Muik, A., Vormehr, M., Kranz, L.M., Walzer, K.C., Hein, S., Güler, A., et al.: Bnt162b vaccines protect rhesus macaques from sars-cov-2. Nature **592** (7853), 283–289 (2021) 

66. Von Niessen, A.O., Fesser, S., Vallazza, B., Beissert, T., Kuhn, A., Sahin, U., Poleganov, M.A.: 3’-utr sequences for stabilization of rna (Mar 7 2019), uS Patent App. 15/763,709 

67. Von Niessen, A.O., Fesser, S., Vallazza, B., Beissert, T., Kuhn, A., Sahin, U., Poleganov, M.A.: 3 _[′]_ -utr sequences for stabilization of rna (Nov 8 2022), uS Patent 11,492,628 

68. Wang, A.M., Creasey, A.A., Ladner, M.B., Lin, L.S., Strickler, J., Arsdell, J.N.V., Yamamoto, R., Mark, D.F.: Molecular cloning of the complementary dna for human tumor necrosis factor. Science **228** (4696), 149–154 (1985) 

69. Wang, Y., Wang, H., Wei, L., Li, S., Liu, L., Wang, X.: Synthetic promoter design in escherichia coli based on a deep generative network. Nucleic Acids Research **48** (12), 6403–6412 (2020) 

70. Wang, Z., Kishimoto, H., Bhat-Nakshatri, P., Crean, C., Nakshatri, H.: Tnf resistance in mcf-7 breast cancer cells is associated with altered subcellular localization of p21cip1 and p27kip1. Cell Death Differentiation **12** , 98–100 (2005) 

71. Weber, R., Ghoshdastider, U., Spies, D., Duré, C., Valdivia-Francia, F., Forny, M., Ormiston, M., Renz, P.F., Taborsky, D., Yigit, M., et al.: Monitoring the 5 _[′]_ utr landscape reveals isoform switches to drive translational efficiencies in cancer. Oncogene **42** (9), 638–650 (2023) 

72. Xie, J., Zhuang, Z., Gou, S., Zhang, Q., Wang, X., Lan, T., Lian, M., Li, N., Liang, Y., Ouyang, Z., et al.: Precise genome editing of the kozak sequence enables bidirectional and quantitative modulation of protein translation to anticipated levels without affecting transcription. Nucleic Acids Research **51** (18), 10075–10093 (2023) 

73. Xu, C., Zhang, J.: Mammalian alternative translation initiation is mostly nonadaptive. Molecular Biology and Evolution **37** (7), 2015–2028 (2020) 

74. Yang, J., Cui, Y., Yu, D., Zhang, G., Cao, R., Gu, Z., Dai, G., Wu, X., Ling, Y., Yi, C., et al.: A noncoding a-to-u kozak site change related to the high transmissibility of alpha, delta, and omicron vocs. Molecular Biology and Evolution **40** (6), msad142 (2023) 

75. Zhao, J., Li, Y., Wang, C., Zhang, H., Zhang, H., Jiang, B., Guo, X., Song, X.: Iresbase: a comprehensive database of experimentally validated internal ribosome entry sites. Genomics, Proteomics and Bioinformatics **18** (2), 129–139 (2020) 

76. Zheng, W., Fong, J.H., Wan, Y.K., Chu, A.H., Huang, Y., Wong, A.S., Ho, J.W.: Translation rate prediction and regulatory motif discovery with multi-task learning. In: International Conference on Research in Computational Molecular Biology. pp. 139–154. Springer (2023) 

77. Zrimec, J., Börlin, C.S., Buric, F., Muhammad, A.S., Chen, R., Siewers, V., Verendel, V., Nielsen, J., Töpel, M., Zelezniak, A.: Deep learning suggests that gene expression is encoded in all parts of a co-evolving interacting gene regulatory structure. Nature communications **11** (1), 6141 (2020) 

78. Zrimec, J., Buric, F., Kokina, M., Garcia, V., Zelezniak, A.: Learning the regulatory code of gene expression. Frontiers in Molecular Biosciences **8** (2021) 

79. Zrimec, J., Fu, X., Muhammad, A.S., Skrekas, C., Jauniskis, V., Speicher, N.K., Börlin, C.S., Verendel, V., Chehreghani, M.H., Dubhashi, D., et al.: Controlling gene expression with deep generative design of regulatory dna. Nature communications **13** (1), 5099 (2022) 

