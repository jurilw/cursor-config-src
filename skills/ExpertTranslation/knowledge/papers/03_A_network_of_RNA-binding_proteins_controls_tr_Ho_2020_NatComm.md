**==> picture [596 x 65] intentionally omitted <==**

## ARTICLE 

**==> picture [72 x 15] intentionally omitted <==**

> https://doi.org/10.1038/s41467-020-16504-1 **OPEN** 

## A network of RNA-binding proteins controls translation efficiency to activate anaerobic metabolism 

J. J. David Ho[1,2,3,7] , Nathan C. Balukoff 1,2,7, Phaedra R. Theodoridis1,2, Miling Wang1,2, Jonathan R. Krieger4,6, Jonathan H. Schatz 2,3 & Stephen Lee1,2,5✉ 

Protein expression evolves under greater evolutionary constraint than mRNA levels, and translation efficiency represents a primary determinant of protein levels during stimuli adaptation. This raises the question as to the translatome remodelers that titrate protein output from mRNA populations. Here, we uncover a network of RNA-binding proteins (RBPs) that enhances the translation efficiency of glycolytic proteins in cells responding to oxygen deprivation. A system-wide proteomic survey of translational engagement identifies a family of oxygen-regulated RBPs that functions as a switch of glycolytic intensity. Tandem mass tagpulse SILAC (TMT-pSILAC) and RNA sequencing reveals that each RBP controls a unique but overlapping portfolio of hypoxic responsive proteins. These RBPs collaborate with the hypoxic protein synthesis apparatus, operating as a translation efficiency checkpoint that integrates upstream mRNA signals to activate anaerobic metabolism. This system allows anoxiaresistant animals and mammalian cells to initiate anaerobic glycolysis and survive hypoxia. We suggest that an oxygen-sensitive RBP cluster controls anaerobic metabolism to confer hypoxia tolerance. 

> 1 Department of Biochemistry and Molecular Biology, Miller School of Medicine, University of Miami, Miami, FL 33136, USA. 2 Sylvester Comprehensive Cancer Center, Miller School of Medicine, University of Miami, Miami, FL 33136, USA.[3] Division of Hematology, Department of Medicine, Miller School of Medicine, University of Miami, Miami, FL 33136, USA.[4] The SickKids Proteomics, Analytics, Robotics & Chemical Biology Centre (SPARC Biocentre), The Hospital for Sick Children, Toronto, ON M5G 1X8, Canada.[5] Department of Urology, Miller School of Medicine, University of Miami, Miami 33136, USA. 

> 6Present address: Bioinformatics Solutions Inc., Waterloo, ON N2L 6J2, Canada. 7These authors contributed equally: J.J. David Ho, Nathan C. Balukoff. ✉email: stephenlee@med.miami.edu 

1 

NATURE COMMUNICATIONS | (2020) 11:2677 | https://doi.org/10.1038/s41467-020-16504-1 | www.nature.com/naturecommunications 

ARTICLE 

NATURE COMMUNICATIONS | https://doi.org/10.1038/s41467-020-16504-1 

lycolysis is an ancient, core metabolic pathway conserved in all living organisms[1][–][3] , and its activation by the Gabsence of oxygen is a central tenet of biology known as the Pasteur effect[4] . As a keystone of cellular energy production, anaerobic metabolism/glycolysis underlies hypoxia- and anoxiatolerance across kingdoms[5][–][7] , from simple prokaryotes to complex eukaryotes including humans and hypoxia-resistant organisms e.g. naked mole rats[8] and nematode worms[9] . Furthermore, hypoxia is a critical aspect of human health and disease[10][,][11] , where the inhibition of hypoxia-induced glycolysis compromises cellular survival[12] . Here, we address the fundamental question as to the conserved mechanisms that transduce oxygenic changes into glycolytic adaptations across the evolutionary spectrum. 

There has been a recent revitalization of efforts in deciphering translational regulatory mechanisms, especially given that translatome remodeling and translation efficiency modifications often equal or predominate over transcript level fluctuations in controlling protein output[13][–][17] . This phenomenon has been observed during evolution[18] , development[19] , differentiation[20][,][21] , cell-type specificity[22] , circadian regulation[23] , and stress adaptation[14][,][24][–][31] . This raises the question as to the identity of translatome remodelers that target different mRNA populations to bring about global, stimuli-induced translatome reprogramming[25][,][32] , especially in response to physiological stimuli e.g., hypoxia[33][–][35] . Recent work indicates that adaptive translatome remodeling is driven by specialized translation machineries[36][,][37] , such as the hypoxic cap-binding complex eIF4F[H] (consisting of eIF4E2[38] and eIF4G3)[25][,][39] , eIF4E3[40] , eIF3d[37] , DAP5[41][,][42] , and eIF5B[43] . Yet, general translation factors per se possess only limited capabilities to discriminate between mRNAs. Thus, we hypothesized the existence of stimuli-adaptive translatome remodelers that collaborate with protein synthesis machineries to control the translation efficiencies of specific mRNA populations. 

RBPs play a critical role in controlling various aspects of transcript fate and metabolism, including mRNA stability and translation efficiency[44] . In fact, RBP engineering represents a significant advancement in the development of programmable therapeutics involving synthetic RNA/translation-based circuits for a myriad of diseases[45][,][46] . The dynamic relationship between mRNAs and RBPs is extremely complex. Vital earlier studies demonstrated the existence and mechanisms of these relationships using model RBPs or mRNAs[47][–][50] . Studies that identify cellular repertoires of RBP/mRNA interactions, have been critical for the characterization of RBP identity[51][–][54] . Here, we introduce an unbiased system-wide investigation of RBP translational engagement using the MATRIX platform[43] , followed by global translatome analyses using TMT-pSILAC to determine the proteins and cellular pathways regulated by hypoxia-adaptive RBPs. 

In this study, we report an oxygen-sensitive cluster of RBPs that controls the translation efficiency of mRNAs encoding proteins that effect anaerobic metabolism. Disruption of this network renders mammalian cells and the anoxia-tolerant C. elegans sensitive to mild hypoxia by preventing anaerobic glycolysis. This RBP system collaborates with the recently characterized hypoxic translation machinery[25][,][39][,][43] , providing a potential explanation for the switch to anaerobic metabolism that confers hypoxia tolerance across species. 

## Results 

System-wide profile of oxygen-responsive translational RBPs. Here, we address the question as to how cellular pathways are regulated in response to stimuli via translatome remodeling. We focused on identifying translatome remodelers that select and modify the translatability of pre-existing and newly synthesized mRNAs, using the physiological stress of hypoxia as a model 

(Fig. 1a)[25][,][55][–][57] . RBPs control mRNA stability and translation efficiency, serving as critical rheostats of protein expression during stimuli responses[44] . We performed a global, impartial screen using our recently developed MATRIX (mass spectrometry analysis of active translation factors using ribosome density fractionation and isotopic labeling experiments) technology (Fig. 1b, Supplementary Fig. 1a)[43] to generate an oxygenresponsive, activity-based blueprint of RBP translational utilization (enabled by ribosome density fractionation) (Supplementary Fig. 1b). In general, polysome fractions contain factors and mRNAs undergoing intense, productive translation. In contrast, free fractions are relatively enriched for factors that are disengaged from active protein synthesis, while the 40/60/80/S monosome fractions allow for a more focused assessment of factors involved in translation initiation. Metabolic pulse-labeling with SILAC (pSILAC) enables the labeling and minimization of confounding signals from newly synthesized peptides. Specifically, pulse-labeling with heavy isotopes (R10K8) preferentially labels de novo synthesized peptides over existing translation machinery components (Supplementary Fig. 1a). Heavy SILAC signals are excluded from the downstream analysis to allow a clearer focus on the abundance of machinery components. In this study, we focused on the RBPs that displayed the largest degree of hypoxic activation in terms of translational engagement (primarily translation elongation) compared to cells maintained in normoxia. Using the ratio of polysome/free protein abundance as a primary readout and the ratio of polysome/monosome protein abundance as a secondary readout, results indicated that translational activities of PCBP1, PCBP2, HuR (ELAVL1), hnRNP A2/B1, and PTBP1 were prominently increased under hypoxic conditions (Fig. 1c, d), in contrast to others that exhibited no change (e.g., hnRNP A3, LARP1) or reduced (e.g., hnRNP C) translational engagement. The polysome/free ratio was used as the primary measure as it reflects translational involvement (i.e. intense, productive translation versus translationally inactive fractions). Factors engaged in monosomes could be interpreted as promoters of translation initiation. However, monosomes can also be enriched for nonsense-mediated decay protein factors and target transcripts[58] . Thus, to minimize potential confounding signals from monosome fractions, we used the polysome/monosome ratio as a secondary readout. We note that RBPs represent a sub-population of polysome-engaged proteins, which also includes proteins that interact indirectly with RNA. The ribosome density distribution of representative RBPs (bolded in Fig. 1c, d) were confirmed by immunoblots of ribosome density fractions (Fig. 1e, Supplementary Fig. 1c), and were not due to changes in steady-state protein levels (Supplementary Fig. 1d, e). This platform also confirmed our previous finding of RBM4 as a hypoxiaadaptive RBP[39] (Fig. 1c, d). Consistent with MATRIX analysis and immunoblot validations using ribosome density fractions which demonstrated enhanced hypoxic translational engagement, we observed a hypoxia-associated increase in cytoplasmic localization for PCBP1, hnRNP A2B1, and HuR (Supplementary Fig. 1f, g). Analysis of monosome/free abundances suggest that these RBPs are more heavily involved in translational elongation (Fig. 1c, d) compared to initiation (Supplementary Fig. 1h). We focused this current study on the five most highly activated RBPs by hypoxia from a population of confidently detected proteins, while future studies will examine other RBPs identified by MATRIX. These results led us to hypothesize that hypoxiaadaptive RBPs form a dynamic collaborative network to drive oxygen-responsive translational adaptations. 

O2-sensitive RBPs control hypoxic adaptation and survival. Confirming the biological relevance of this RBP network to 

2 NATURE COMMUNICATIONS | (2020) 11:2677 | https://doi.org/10.1038/s41467-020-16504-1 | www.nature.com/naturecommunications 

ARTICLE 

NATURE COMMUNICATIONS | https://doi.org/10.1038/s41467-020-16504-1 

**==> picture [490 x 573] intentionally omitted <==**

**----- Start of picture text -----**<br>
a b<br>c d<br>e f g<br>h<br>**----- End of picture text -----**<br>


hypoxic adaptation, we found that the individual silencing of these RBPs significantly attenuated the induction of classic hypoxia-inducible proteins e.g. NDRG1, GLUT1, and ALDOC (Fig. 1f, Supplementary Fig. 1i), each of which were regulated by several RBPs. This phenomenon was confirmed in additional human cell lines (Supplementary Fig. 2a, b). We point out that relatively small but reproducible magnitudes of change e.g., for ALDOC can be expected, as most mRNAs can be concurrently 

regulated by an array of RBPs that may exert collaborative or competing effects. Likewise, even though PCBP2 silencing did not appear to alter the steady-state protein levels of the three representative targets shown, this does not preclude its role in regulating other hypoxia-inducible proteins/pathways. Notably, cell death (Fig. 1g, Supplementary Fig. 2c, d) and cell viability (Supplementary Fig. 2e) measurements revealed a significantly greater effect of hypoxia-adaptive/oxygen-sensitive RBPs e.g. PCBP1, 

3 

NATURE COMMUNICATIONS | (2020) 11:2677 | https://doi.org/10.1038/s41467-020-16504-1 | www.nature.com/naturecommunications 

ARTICLE 

NATURE COMMUNICATIONS | https://doi.org/10.1038/s41467-020-16504-1 

Fig. 1 Oxygen-sensitive rewiring of RBP engagement in protein synthesis. a Model of hypoxia-induced translatome remodeling, highlighting the concept that translational reprogramming resulting in increased protein synthesis can occur independently of mRNA-level adaptations. Color scheme: red, normoxia; blue, hypoxia. b Schematic of MATRIX platform. Asset refers to proteins involved in translation, e.g., translation factors, ribosomal proteins, RBPs, etc. c Primary MATRIX readout of relative RBP translational engagement (ratio of polysome/free protein abundance) in hypoxic (1% O2, 24 h, blue) versus normoxic (21% O2, 24 h, red) U87MG. d Secondary MATRIX readout of relative RBP translational engagement (ratio of polysome/monosome protein abundance). Validated RBPs (e) are bolded. e Representative immunoblots of indicated RBPs in normoxic and hypoxic U87MG ribosome density fractions. RBPs whose translational activity is activated and repressed by hypoxia are highlighted in blue and red, respectively. Quantitation represents mean of three independent experiments (n = 3). f Representative immunoblots of U87MG treated with siRNAs (for 48 h prior to following experimentation) against hypoxia-adaptive RBPs. NS: non-silencing. Quantitation represents mean of four independent experiments (n = 4). g Cell death measurements by propidium iodide (PI) staining in U87MG treated with indicated siRNAs. Asterisk denotes statistical significance calculated using twosided Student’s t-tests compared to corresponding normoxic measurements. Exact p values: NS siRNA (p = 0.005), PCBP1 siRNA (p = 2.11e−06), HuR siRNA (p = 0.0006), and hnRNP A2/B1 siRNA (p = 2.08e−07). Data represent mean ± SEM (error bars) (n = 10 fields over three independent experiments). h Representative immunoblots of U87MG treated with siRNAs against non-hypoxia-activated RBPs. NS: non-silencing. Quantitation represents mean of three independent experiments (n = 3). Source data are provided as a Source data file. 

HuR, and hnRNP A2/B1 on hypoxic cellular survival compared to normoxic conditions. These effects on cell viability measured after 72 h of hypoxic treatment were also observed at 24 h of hypoxic treatment (Supplementary Fig. 2f, g). Supporting the specificity of these effects by hypoxia-adaptive RBPs, RBPs not activated by hypoxia (e.g., hnRNP A3, LARP1) did not display differential effects on cell death or viability in response to oxygenic changes (Fig. 1g, Supplementary Fig. 2c–e, g), or affect the expression of hypoxia-inducible targets (Fig. 1h, Supplementary Fig. 2h). Corroborating the siRNA-mediated silencing experiments, treatment with the HuR-inhibitor CMLD-2[59] attenuated NDRG1 and GLUT1 induction in multiple human cell lines and mouse embryonic fibroblasts (Supplementary Fig. 2i, j). Taken together, these findings establish the adaptive significance of hypoxia-adaptive RBPs. 

Hypoxia-adaptive RBPs control translatome reprogramming. Next, we analyzed the global RBP-dependent translatomes (protein outputs) using tandem mass tag-pulse SILAC (TMT-pSILAC) and mass spectrometry (MS) for each of the top five hypoxia-adaptive RBPs under hypoxic and normoxic conditions, as well as the non-hypoxia-activated RBP LARP1 as a control (Fig. 2a, Supplementary Fig. 3a, b). Systemic translatome reorganization is a cornerstone of hypoxic adaptation, with ~30% of the cellular mRNA population exhibiting hypoxia-enhanced translation efficiency and protein output (i.e., Class III members)[25] . Our current analysis recapitulated this phenomenon, identifying 492 hypoxia-inducible (Class III) proteins (Fig. 2b). Of these, ~10% (51 proteins) corresponded to documented HIF transcriptional targets whose mRNA production is augmented under hypoxic conditions (Fig. 2c). Given differences in treatment conditions, cell type differences, and experimental approach, there is currently no firm consensus on the number of HIF targets. As such, we note that there may be additional, yet unidentified/unconfirmed HIF targets in the Class III population. Notably, protein production of the majority (84%) of these targets are dependent on one or more hypoxia-adaptive RBPs (Fig. 2c, Supplementary Table 1), whereby the silencing of one or more RBPs led to a decrease in the synthesis of these proteins. Expanding upon this analysis, results indicated that 72% of the entire hypoxia-inducible protein population, many of which do not exhibit significant hypoxia-induced changes in mRNA levels[25] , are dependent on the top five hypoxia-adaptive RBPs for efficient protein synthesis (Fig. 2d). Advantages of TMT-pSILAC multiplexing include the reduction of inter-run variability and enhanced precision, quantitative power, and the ability to identify significant regulations[60][,][61] . A minor caveat of such quantitative multiplexing is a relatively compressed range of sensitivity[62] . As such, we validated our omic regulatory threshold (0.15x 

difference) using targeted measurements of steady-state protein expression (Fig. 2e, Supplementary Fig. 3c). The relative effect of each RBP on protein output was qualitatively reproduced by translatomic and steady-state proteomic observations (Fig. 1f, Supplementary Fig. 1i, 2e, Supplementary Fig. 3c, d). In addition, analysis revealed strong concordance and coefficients of determination between protein output and steady-state protein levels (Supplementary Fig. 3e,f), supporting translational regulation as a contributor to overall changes in protein levels during cellular stress responses, in addition to other potential adaptations e.g., steady-state mRNA level changes. Further analyses showed that the majority of proteins downregulated by the silencing of HuR, hnRNP A2/B1, and PCBP1 belonged to the hypoxia-inducible Class III category (Fig. 2f). In contrast, this was not observed for non-hypoxia-activated RBPs e.g., LARP1 (Fig. 2f). We note that even though TMT-pSILAC measures changes in protein synthesis/output, we acknowledge the potential contributions of protein degradation toward changes in overall steady-state protein expression. The enrichment of hypoxia-inducible proteins in the RBP-dependent target population compared to overall hypoxic protein production (Fig. 2b) supports the selectivity of hypoxiaactivated RBPs for hypoxia-adaptive proteins. In support of synergy between RBPs, we observed a greater effect of hnRNP A2/B1 and PTBP1 double-silencing on steady-state NDRG1 protein expression (Fig. 2g, Supplementary Fig. 3g). Together, these findings establish hypoxic translatome remodeling as a major function of oxygen-sensitive RBPs. 

Anaerobic glycolysis is controlled by hypoxia-adaptive RBPs. TMT-pSILAC and pathway analyses revealed that upon exposure to hypoxia, hnRNP A2/B1, and PCBP1 are re-tasked to activate anaerobic glycolysis (Fig. 3a, b, Supplementary Fig. 4a, b). A closer examination of TMT-pSILAC results indicated that a number of glycolytic effectors are regulated by hypoxia-adaptive RBPs (Fig. 3c, Supplementary Fig. 4c). In particular, PCBP1 and hnRNP A2/B1 regulated eight and six glycolytic proteins, respectively, which are well-established hypoxia-inducible proteins (Fig. 3c, d)[63][–][66] . Analysis of CLIP datasets[67][–][70] provided evidence that hypoxia-activated RBPs can engage in direct interactions with the mRNAs of glycolytic effectors (Supplementary Table 2), confirming their established roles as RNAbinding proteins[47][–][54] . In contrast, non-hypoxia-activated RBPs e.g., LARP1 affected only two glycolytic enzymes (Supplementary Fig. 4c). Validating the functional relevance of these findings, individual and combined silencing of PCBP1, hnRNP A2/B1, or HuR significantly reduced glucose uptake (Fig. 3e) and lactate production (Fig. 3f) specifically under hypoxic, but not normoxic conditions (Fig. 3e, f). This effect was confirmed under prolonged hypoxic conditions (72 h), which was performed to allow cells to 

4 

NATURE COMMUNICATIONS | (2020) 11:2677 | https://doi.org/10.1038/s41467-020-16504-1 | www.nature.com/naturecommunications 

ARTICLE 

NATURE COMMUNICATIONS | https://doi.org/10.1038/s41467-020-16504-1 

## **a** 

**==> picture [367 x 318] intentionally omitted <==**

**----- Start of picture text -----**<br>
b c e<br>d<br>g<br>f<br>**----- End of picture text -----**<br>


**==> picture [96 x 271] intentionally omitted <==**

Fig. 2 Translatome (protein output) remodeling by hypoxia-adaptive RBPs. a Schematic of TMT-pSILAC translatome analysis strategy. Color scheme: red, normoxia; blue, hypoxia. b Hypoxic translatome (protein output) remodeling. Class III: hypoxia-enriched proteins (at least 15% increase protein output under hypoxic conditions); Class II: oxygen-neutral proteins (no change in protein output); Class I: normoxia-enriched proteins (at least 15% decrease in protein output under hypoxic conditions). c Classical HIF/transcriptionally induced targets represent ~10% of all Class III proteins. Left panel: of these, 86% are regulated by the top five hypoxia-adaptive RBPs identified by MATRIX. Right panel: percentage and number of proteins regulated by each RBP. d Left panel: the majority (72%) of all Class III, hypoxia-inducible proteins are regulated by the top five hypoxia-adaptive RBPs identified by MATRIX. Right panel: percentage and number of proteins regulated by each RBP. e Representative immunoblots of U87MG treated with siRNAs (for 48 h prior to following experimentation) against hypoxia-adaptive RBPs. NS: non-silencing. Quantitation represents mean of three independent experiments (n = 3). f Classification of proteins downregulated at the production level by knockdowns of indicated RBPs. p values represent Chi-Square tests for significant proportional differences compared to overall hypoxic translatome remodeling (presented in b). g Representative immunoblots of U87MG treated with siRNAs against one or two hypoxia-adaptive RBPs. NS: non-silencing. Quantitation represents mean of three independent experiments (n = 3). Source data are provided as a Source data file. 

5 

NATURE COMMUNICATIONS | (2020) 11:2677 | https://doi.org/10.1038/s41467-020-16504-1 | www.nature.com/naturecommunications 

ARTICLE 

NATURE COMMUNICATIONS | https://doi.org/10.1038/s41467-020-16504-1 

**==> picture [486 x 484] intentionally omitted <==**

**----- Start of picture text -----**<br>
a c<br>b<br>d e<br>f<br>**----- End of picture text -----**<br>


Fig. 3 Oxygen-dependent reconfiguration of RBP-regulated cellular networks. a Hypoxia-induced rewiring of RBP-regulated processes by Gene Ontology (GO) pathway enrichment analysis. b GO analysis of representative enriched biological processes for downregulated proteins when indicated RBPs are silenced. c Protein output regulation of each glycolytic effector by the hypoxia-adaptive RBPs PCBP1, hnRNP A2/B1, and HuR, as determined by TMTpSILAC (three independent experiments pooled into a single sample for measurement). Orange dotted line represents the MS regulatory threshold, validated empirically at the steady-state protein level by immunoblot, and at the translation efficiency level by qRT-PCR of ribosome density fractions. d Left panel: protein expression of glycolytic effectors are induced under hypoxic conditions (confirmed by TMT-pSILAC). Synergistic regulation of glycolytic proteins (right panel) by hypoxia-adaptive RBPs (middle panel) as determined by TMT-pSILAC analysis. Measurements of e glucose uptake and f lactate production in U87MG treated with indicated siRNAs (for 48 h prior to following experimentation). Color scheme: red, normoxia; blue, hypoxia. NS: non-silencing. Asterisk denotes statistical significance calculated using two-sided Student’s t-tests compared to NS control. Exact p values e: PCBP1 siRNA (p = 0.04), hnRNP A2/B1 siRNA (p = 0.04), PCBP1 + hnRNPA2/B1 siRNA (p = 0.02), eIF5B siRNA (p = 0.02). Exact p values f: PCBP1 siRNA (p = 0.01), hnRNP A2/B1 siRNA (p = 0.03), PCBP1 + hnRNPA2/B1 siRNA (p = 0.02), HuR siRNA: (p = 0.03), eIF5B siRNA (p = 0.04). Data represent mean ± SEM (error bars) of three independent experiments. Source data are provided as a Source data file. 

6 

NATURE COMMUNICATIONS | (2020) 11:2677 | https://doi.org/10.1038/s41467-020-16504-1 | www.nature.com/naturecommunications 

ARTICLE 

NATURE COMMUNICATIONS | https://doi.org/10.1038/s41467-020-16504-1 

acclimatize and reach a new metabolic steady-state (Supplementary Fig. 4d, e). Induction of glycolytic effector protein levels are comparable between 24 and 72 h of hypoxic treatment (Supplementary Fig. 4f, g). Knockdown of the translation factor eIF5B was included as a positive control (Fig. 3e, f, Supplementary Fig. 4d, e), as we recently demonstrated its requirement for hypoxic glycolytic activation[43] . As an additional control for specificity, the non-hypoxia-activated RBP hnRNP A3 did not affect anaerobic glycolysis (Fig. 3e, f, Supplementary Fig. 4d, e). Together, these findings suggest an oxygen-regulated switch in RBP-dependent processes, and demonstrate the role of hypoxiaadaptive RBPs in activating anaerobic glycolysis. 

Hypoxic RBPs control glycolytic mRNA translation efficiency. RBPs have well-established roles in regulating mRNA translation efficiency and stability, two intricately linked aspects of mRNA metabolism that affect protein output[44][,][47][–][49] . We defined translation efficiency as the ratio of mRNA abundance in polysome fractions (intense protein synthesis) to mRNA abundance in free/ monosome fractions (no/little protein synthesis)[25][,][43] . Steady-state mRNA expression is defined as the aggregate abundance across all fractions[25][,][43] . To elucidate the relative effects of hypoxic RBPs on target translational intensity versus RNA levels, we first established that targets of hypoxia-activated RBPs are predominantly regulated at the translational level in response to oxygen deficiency (Fig. 4a, Supplementary Fig. 5a–c). This finding confirms our recent report that increased translation efficiency is a primary mechanism by which hypoxia-inducible (i.e., Class III) proteins accumulate[25] , and suggested that hypoxic RBPs regulate protein output at least in part through translation efficiency modifications. Testing this hypothesis, we performed an RNomic analysis of global translation efficiency and RNA level modifications in response to RBP depletion during hypoxia, using HuR as a prototypical model since it regulates the largest proportion of Class III proteins (Fig. 2d, Supplementary Fig. 5d, e). First, ribosome density profiling revealed that hypoxic HuR silencing resulted in a general reduction in translation efficiency, as demonstrated by a decrease in the proportion (area under the curve) of polysomes (≥5 ribosomes; high-intensity protein synthesis) compared to non-silencing control (Supplementary Fig. 5f). RNomic analysis indicated that overall, HuR depletion affected ~three times as many mRNAs at the translation efficiency level (3435) compared to RNA level changes (1323) (based on a two-fold difference threshold) (Fig. 4b). In particular, HuR regulates a prominent population of transcripts at the translation efficiency, but not RNA level (2745), which was ~four times the number of targets affected at the RNA, but not translation efficiency level (633) (Fig. 4b). We also observed that the average magnitude of translation efficiency decrease was higher than that of RNA level reductions, especially for those transcripts downregulated at the translation efficiency level by HuR silencing (64% decrease at the translation efficiency level versus 11% at the RNA level) (Fig. 4b). Translational regulation by HuR often depends on its interactions with AU-rich elements (AREs) on the 3′-UTRs of target mRNAs[71][–][73] . As expected, bioinformatic analysis confirmed an overall enrichment of AREs in the 3′-UTRs of mRNAs regulated by HuR (translational and mRNA expression) compared to the total mRNA population in our system (Supplementary Fig. 5g). In particular, translationally repressed targets of HuR (up-regulated by HuR knockdown) exhibited a ~two-fold enrichment of an established mRNA-destabilizing ARE motif[74] compared to translationally enhanced targets of HuR (Supplementary Fig. 5g). 

Next, we performed targeted validations of translation efficiency regulation for each glycolysis effector. Specifically, 

qRT-PCR measurements confirmed potent RBP-dependent effects on the translation efficiencies of glycolysis proteins (Fig. 4c, Supplementary Fig. 5h), as well as VEGFA, a well-established post-transcriptional target of HuR we employed as a control (Supplementary Fig. 5i)[48][,][75] . Notably, RBP-dependent changes in translation efficiency closely matched protein level measurements by TMT-pSILAC, representing a more accurate predictor and prominent contributor to protein output compared to steadystate RNA level alterations (Fig. 4c, Supplementary Fig. 5j, k). Furthermore, we demonstrated the independence of RBPmediated translation efficiency adaptation from mRNA level fluctuations using actinomycin D treatment, which suppressed mRNA induction yet did not affect RBP-mediated protein inductions (Fig. 4d, Supplementary Fig. 5l, m). These results suggest that RBPs function as a downstream checkpoint of protein output for both existing and newly synthesized mRNAs. Together, these findings demonstrate that while hypoxia-adaptive RBPs regulate protein output synergistically via both translation efficiency and transcript level changes, translation efficiency regulation can represent the predominant mechanism of translatome remodeling. 

Hypoxic RBPs collaborate with hypoxic translation machinery. As gatekeepers of mRNA translation efficiency (Fig. 4), RBPs cooperate closely with the translational apparatus to regulate protein production[76][,][77] . For instance, RBM4[39] , which was independently confirmed by MATRIX (Fig. 1c), assembles with the hypoxic protein synthesis machinery. We recently discovered that the ancient translation factor eIF5B functions as a hypoxic surrogate of eIF2, enabling initiator methionine-tRNA (mettRNAi[Met] ) delivery during oxygen deficiency[43] . Notably, central carbon metabolism, including anaerobic glycolysis, was identified as a prominent dependent of hypoxic eIF5B activity. This explains the dramatic decrease in glycolytic intensity in hypoxic, eIF5B-deficient cells (Fig. 3e, f, Supplementary Fig. 4d. e). Consistent with these findings, we confirmed that hypoxia-activated RBPs e.g., PCBP1 and HuR associate with elements of the hypoxic protein synthesis machinery, including eIF5B and the hypoxic cap-binding protein eIF4E2 (Fig. 5a, left and middle panels). In contrast, such interactions were not observed for non-hypoxiaactivated RBPs e.g., LARP1 (Fig. 5a, right panel). The hypoxic translational apparatus contains hypoxia-inducible factor 2α (HIF-2α) as an oxygen-sensing activator[39][,][78] . In line with this, HIF-2α, but not the closely related isoform HIF-1α, coimmunoprecipitated with hypoxic RBPs HuR and PCBP1 (Fig. 5a). Reciprocal pull-down experiments confirmed the association between HIF-2α (but not HIF-1α) and hypoxia-activated RBPs PCBP1, hnRNP A2/B1, HuR, and PTBP1 (Supplementary Fig. 6a, b). Providing further support for the specificity of these relationships, non-hypoxia-activated RBPs hnRNP A3 and LARP1 did not co-immunoprecipitate with HIF-2α (Supplementary Fig. 6a). Furthermore, RNomics analyses (Supplementary Fig. 6c, d) revealed that HIF-2α exerted a prominent global effect on hypoxic translational intensity (Supplementary Fig. 6e, f) and mRNA translation efficiency (Fig. 5b), with a relatively minor effect on steady-state mRNA levels (Fig. 5c). In contrast, HIF-1α demonstrated a much lower effect on global protein synthesis (Supplementary Fig. 6e, g) and translation efficiency (Fig. 5d), while exhibiting a similar effect on mRNA levels (Fig. 5e). In line with its role in protein synthesis, HIF-2α, but not HIF-1α, was abundantly cytoplasmic (Supplementary Fig. 6h) and associated with hypoxic translating ribosomes (Supplementary Fig. 6i). HIF2α depletion reduces the association of hypoxic RBPs with translating ribosomes (Fig. 5f, Supplementary Fig. 6j), at least in part by diminishing their ability to assemble with hypoxic 

7 

NATURE COMMUNICATIONS | (2020) 11:2677 | https://doi.org/10.1038/s41467-020-16504-1 | www.nature.com/naturecommunications 

ARTICLE 

NATURE COMMUNICATIONS | https://doi.org/10.1038/s41467-020-16504-1 

**==> picture [430 x 237] intentionally omitted <==**

**----- Start of picture text -----**<br>
a b<br>c<br>d<br>**----- End of picture text -----**<br>


**==> picture [57 x 152] intentionally omitted <==**

**==> picture [141 x 122] intentionally omitted <==**

**==> picture [133 x 82] intentionally omitted <==**

Fig. 4 Hypoxia-adaptive RBPs promote glycolytic induction through translation efficiency. a Mechanism of hypoxic induction for RBP-dependent translatomes. Global analysis of hypoxia-induced translational versus RNA-level changes in U87MG using RNA sequencing of ribosome density fractions for HuR-, hnRNP A2/B1-, and PCBP1-dependent targets. Color scheme: red, Class I proteins, normoxia-enriched; blue, Class III proteins, hypoxia-enriched. b Global analysis of HuR-dependent changes in mRNA translation efficiency and steady-state expression in U87MG using RNA sequencing of ribosome density fractions following siRNA-mediated HuR-silencing. c Hypoxic translation efficiency regulation of glycolytic effectors by the hypoxia-adaptive RBPs PCBP1, hnRNP A2/B1, and HuR, as determined by qRT-PCR of ribosome density fractions. Asterisk denotes statistical significance calculated using twosided Student’s t-tests compared to non-silencing control. Exact p values: PCBP1 siRNA: GLUT1 (p = 0.02), GPI (p = 0.03), ALDOA (p = 0.001), ALDOC (p = 0.02), GAPDH (p = 0.007), PGK (p = 0.03), PGAM1 (p = 0.004), ENO1 (p = 0.047); hnRNP A2/B1 siRNA: GLUT1 (p = 0.007), HK2 (p = 0.004), PFKP (p = 0.04), ALDOA (p = 0.04), ALDOC (p = 0.048), GAPDH (p = 0.05), PGK (p = 0.03), ENO2 (p = 6.79e−05); HuR siRNA: GLUT1 (p = 0.04), HK2 (p = 0.04), ALDOC (p = 0.001), PKM (p = 0.0008). Data represent mean ± SEM (error bars) of three independent experiments (n = 3). Red box: observed decrease in protein output as determined by TMT-pSILAC. d Representative immunoblots of normoxic and hypoxic (6 h) U87MG treated with actinomycin D (+) or vehicle DMSO (−). NS: non-silencing. Quantitation represents mean of three independent experiments (n = 3). Source data are provided as a Source data file. 

translation factors e.g., eIF5B (Fig. 5g). We note that the effect of HIF-2α on hypoxic protein synthesis is independent of its transcriptional activity (Fig. 5h, Supplementary Fig. 6k), as previously reported[25][,][39] . Data from this study (RBP, HIF-2α analyses) and recently reported eIF5B and eIF4F[H] results[35][,][46][,][50] reveals a model of functional synergy between the hypoxia-adaptive RBP network and the hypoxic translation machinery in controlling the mRNA translation efficiencies of glycolytic enzymes and effectors (Fig. 5i). 

Conservation of glycolytic control by oxygen-sensitive RBPs. The glycolytic pathway is evolutionarily ancient; it is conserved in all living organisms, and likely evolved under anaerobic conditions in the last universal common ancestor[1][–][3][,][79][–][81] . Thus, we asked whether these oxygen-sensitive RBPs are conserved in their role of 

controlling glycolysis, especially in hypoxia-tolerant and/or resistant species e.g., C. elegans[9][,][82][,][83] . Protein co-evolution is an indicator of positive selection pressure to maintain interactions between proteins involved in key biological processes[84] . An algorithm (termed normalized phylogenetic profile) was recently established by the Ruvkun and Tabach laboratories to assess protein co-evolution by measuring sequence similarity while taking into account evolutionary distance[85][–][87] . Using this algorithm via the PhyloGene server[85] , we found evidence for protein coevolution between the oxygen-sensitive RBPs HuR and hnRNP A2/B1 (Pearson correlation of 0.93, Z-score of 8.4) (Fig. 6a, Supplementary Fig. 7a). Analysis of published protein interactome datasets, including the use of the BioGRID database that contains annotated protein interactions across 66 organisms[88][–][90] , revealed conserved interactions between oxygen-sensitive RBPs, e.g., 

8 NATURE COMMUNICATIONS | (2020) 11:2677 | https://doi.org/10.1038/s41467-020-16504-1 | www.nature.com/naturecommunications 

ARTICLE 

NATURE COMMUNICATIONS | https://doi.org/10.1038/s41467-020-16504-1 

**==> picture [485 x 344] intentionally omitted <==**

**----- Start of picture text -----**<br>
a b d<br>c e<br>h i<br>f g<br>**----- End of picture text -----**<br>


Fig. 5 Oxygen-sensitive RBPs collaborate with the hypoxic protein synthesis machinery. a Representative immunoblots of HuR, PCBP1 (hypoxiaadaptive, blue), and LARP1 (non-hypoxia-activated, black) co-immunoprecipitations in U87MG. Three independent experiments (n = 3) were performed with similar results. Global RNA sequencing analysis of (b, c) HIF-2α- and (d, e) HIF-1α-dependent changes in (b, d) translation efficiency (TE) and (c, e) steady-state mRNA levels. f Representative immunoblots of hypoxia-adaptive RBPs in hypoxic U87MG ribosome density fractions with and without HIF-2α siRNA-mediated knockdown (for 48 h prior to following experimentation). Color scheme: red, normoxia; blue, hypoxia. Three independent experiments (n = 3) were performed with similar results. g Representative immunoblots of HuR co-immunoprecipitations with and without HIF-2α siRNA-mediated knockdown in U87MG. Three independent experiments (n = 3) were performed with similar results. h Representative immunoblots of U87MG treated with indicated siRNAs. Puromycin incorporation was used as a measure of global translational intensity. NS: non-silencing. Quantitation represents mean of three independent experiments (n = 3). i Empirically derived model of functional integration between hypoxia-adaptive RBPs and elements of the hypoxic protein synthesis machinery. Source data are provided as a Source data file. 

PCBP1/PCBP2, PCBP1/PTBP1, hnRNP A2/B1/HuR, and HuR/ PCBP2 across species (Fig. 6b). Notably, C. elegans deletion mutants of hnRNP A2/B1 (H28G03.1)[91][,][92] and HuR (exc-7) homologs (Supplementary Fig. 7b, c) demonstrated significantly reduced functional abilities to produce lactate and ATP under both 1% O2 (Fig. 6c, d) and 0.1% O2 (Fig. 6e, f) hypoxic conditions compared to their wild-type counterparts, recapitulating our observations in human cell lines (Fig. 3e, f). We prioritized 0.1% O2 for further C. elegans experiments because of the higher hypoxia tolerance of C. elegans, which naturally lives in hypoxic soil environments. In particular, 0.1% O2 elicits a robust hypoxia response, and has been used in multiple studies to examine hypoxic adaptation in C. elegans[93][–][96] . It has also been suggested to be in the range where oxygen concentration becomes significantly limiting for aerobic respiration in C. elegans[95] . Mechanistically, we confirmed decreased translation efficiencies of glycolytic effectors in these RBP mutants under hypoxic conditions (Fig. 6g) consistent with our mammalian observations (Fig. 4e). In contrast, total steady-state mRNA levels of glycolytic effectors remained unchanged in mutant strains versus their wild-type counterparts (Supplementary Fig. 7d), reminiscent of our mammalian 

observations (Supplementary Fig. 5h). Furthermore, we observed that while these RBP mutant strains were indistinguishable from their wild-type counterparts in terms of survival under standard growth conditions (Fig. 6h, left panel), the mortality of exc-7 and H28G03.1 mutant C. elegans was markedly increased compared to their wild-type counterparts under hypoxic (0.1% O2) conditions (Fig. 6h, right panels). This in essence recapitulated our observations in mammalian cells (Fig. 1g, Supplementary Fig. 2c–g). As controls, C. elegans mutants for other C. elegans RBP paralogs either exhibited larval arrest under basal growth conditions (e.g., hrp-1 strains VC406 and VC659, indicating additional basal/ developmental functions, thereby precluding further analysis), or did not exhibit the same effect under hypoxic conditions e.g., sqd1 mutant strain VC1106 (Supplementary Fig. 7e). Consistent with these findings, and perhaps reflecting their decreased capacity to produce energy/fully activate glycolysis, exc-7 mutants, but not wild-type controls, were reproducibly, albeit slightly, smaller (statistically significant difference of ~50 μm) under hypoxic conditions compared to their normoxic counterparts (Supplementary Fig. 7f). Taken together, these results suggest that oxygensensitive RBPs identified by MATRIX in mammalian cells have 

9 

NATURE COMMUNICATIONS | (2020) 11:2677 | https://doi.org/10.1038/s41467-020-16504-1 | www.nature.com/naturecommunications 

ARTICLE 

NATURE COMMUNICATIONS | https://doi.org/10.1038/s41467-020-16504-1 

**==> picture [479 x 406] intentionally omitted <==**

**----- Start of picture text -----**<br>
a b<br>Z<br>c d e f<br>g h<br>**----- End of picture text -----**<br>


Fig. 6 The oxygen-sensitive RBP network regulates hypoxia sensitivity across species. a Protein sequence similarity of hypoxia-activated RBPs across species. High protein sequence similarity (compared to the human homolog, first column) is indicated by dark blue coloring, and low protein similarity by light blue/white coloring (see legend on bottom right corner of panel). Analysis using the normalized phylogenetic profiling algorithm identified evidence suggesting co-evolution between HuR and hnRNP A2/B1 (Pearson r = 0.93, z score = 8.41). b Analysis of published RBP interactome data using the BioGRID bioinformatics resource reveals conserved protein interactions (indicated in green) between hypoxia-adaptive RBPs. An interaction is considered conserved if observed in human, mouse, fly, nematode, and at least one plant species. Measurements of c, e lactate and d, f ATP production in C. elegans subjected to c, d 1% O2 or e, f 0.1% O2. Color scheme: red, normoxia; blue, hypoxia. Data represent mean of triplicate measurements from a representative experiment. Three independent experiments (n = 3) were performed with similar results. g Translation efficiencies of glycolytic effectors in hypoxic (0.1% O2) C. elegans that contain wild-type (N2) or mutant homologs of HuR (exc-7, strain NJ683) or hnRNP A2/B1 (H28G03.1, strain VC3835), as determined by qRT-PCR of ribosome density fractions. Asterisk denotes statistical significance calculated using two-sided Student’s t-tests compared to wild-type control. Exact p values: NJ683: fgt-1 (p = 0.02), hxk-2 (p = 0.04), gpi-1 (p = 0.02), pfk-1.1 (p = 0.03), aldo-1 (p = 0.002); VC3835: fgt-1 (p = 0.03), hxk-2 (p = 0.04), gpi-1 (p = 0.003), aldo-1 (p = 0.009), gpd-1 (p = 0.02), enol-1 (p = 0.004). Data represent mean ± SEM (error bars) of three independent experiments (n = 3). h Measurements of normoxic and hypoxic (0.1% O2) death for adult (day 1 at the start of treatment) C. elegans that contain wild-type (N2) or mutant homologs of HuR (strains NJ683 and VC176) or hnRNP A2/B1 (strain VC3835). Statistical significance was calculated using two-sided Student’s t-tests compared to wild-type control. Exact p values are indicated in the figure. Data represent mean ± SEM (error bars) of four independent experiments (n = 4; total number of worms for N2, NJ683, VC176, VC3835: 927, 860, 753, 731, respectively). Source data are provided as a Source data file. 

been conserved across species to regulate anaerobic metabolism and maintain hypoxic survival of anoxia-resistant animals (Fig. 7). 

## Discussion 

In the mid-19th Century, Louis Pasteur discovered that oxygen was a potent inhibitor of the glycolytic pathway. Here, we 

uncover a rate-limiting mechanism that explains the relationship between oxygen tension and the intensity of energy production by glycolysis. Using an unbiased MATRIX platform, we identified a cluster of oxygen-regulated RBP translatome remodelers that reprioritize the translation efficiencies of substantial mRNA populations as part of the hypoxic response. We show that these RBPs titrate proteins involved in glucose metabolism as a 

10 

NATURE COMMUNICATIONS | (2020) 11:2677 | https://doi.org/10.1038/s41467-020-16504-1 | www.nature.com/naturecommunications 

ARTICLE 

NATURE COMMUNICATIONS | https://doi.org/10.1038/s41467-020-16504-1 

**==> picture [241 x 241] intentionally omitted <==**

Fig. 7 A network of RBPs activates anaerobic glycolysis through translation efficiency. An abstract representation of hypoxia-activated RBPs that activate anaerobic metabolism through mRNA translation efficiency of glycolytic proteins. This system enables hypoxic tolerance across species. 

function of oxygen tension. These oxygen-regulated RBPs are essential for energy production by anaerobic glycolysis and viability in hypoxic mammalian cells as well as in anoxia-tolerant animals e.g., C. elegans. Phylogenetic analysis showed that oxygen-responsive RBPs are highly conserved in metazoans. Likewise, the oxygen-sensing HIF pathway and the hypoxic protein synthesis machinery are also conserved amongst multicellular organisms[43][,][97] . 

We propose the following model that integrates this study with previous findings: Hypoxia-adaptive RBPs operate as downstream gatekeepers of the HIF/hypoxic transcriptional response[11][,][98] , increasing translation efficiencies of mRNAs encoding proteins of anaerobic metabolism by collaborating with the hypoxic translation machinery[25][,][39][,][43] . Depletion of hypoxia-adaptive RBPs prevents the induction of glycolytic effectors, effectively reducing the rate of glycolysis during hypoxia. We note that this working model does not preclude the participation of other translation pathways that may be operative in hypoxic cells, including eIF4Edependent[99] and cap-independent mechanisms e.g. IRES and CITE[100][–][102] . We also note that our current analyses are focused primarily on the involvement of RBPs in translation elongation (by virtue of polysomal engagement), and to a lesser degree translation initiation (monosomal engagement). Future studies will be required to examine the role of these and other RBPs in regulating other aspects of RNA metabolism e.g., splicing, nuclear-cytoplasmic export, and RNA degradation/stability. The RBP network that controls the ancient pathway of anaerobic glycolysis appears to be conserved, as its inactivation renders anoxia-resistant organisms (e.g., C. elegans) sensitive to hypoxia due to inhibited anaerobic glycolysis. 

The evidence suggests that the regulation of mRNA translation efficiency by oxygen-sensitive RBPs dictate glycolytic protein levels and intensity, rather than simple fluctuations in mRNA level per se. The observation that a primordial pathway is controlled by a translational regulatory mechanism highlights the emerging paradigm that translational adaptations can sometimes 

supersede transcript-level changes[13][,][14] . We acknowledge, however, that under different biological conditions, other mechanisms of gene regulation may play an equal or more prominent role in determining steady-state protein levels, e.g., transcription-level changes[103] and protein degradation/stability[104][,][105] . Nonetheless, from a broader perspective, our data may explain, at least in part, how protein levels are subject to stronger evolutionary pressure than mRNA levels[18][,][106] . While these RBPs control protein output via both translation efficiency and mRNA level modifications, our unbiased and targeted analyses suggest that the former appears to be the dominant mechanism, at least for certain RBP/mRNA interactions. It is possible that other RBPs may regulate translation predominantly through mRNA stability, and/or other aspects of mRNA processing e.g., splicing[107][,][108] . This study focused on the top five candidate RBPs from a confidently detected population identified by MATRIX that together control more than 70% of hypoxic protein induction. Nonetheless, we recognize the likely involvements other RBPs in hypoxic protein synthesis. For instance, the previously characterized RBM4 in hypoxic translation of growth factor receptors ranked 10[th] in terms of hypoxic activation by MATRIX. Future studies will assess the roles of other oxygen-sensitive RBPs identified by MATRIX in hypoxic adaptation. We are cognizant of the hypomorphic nature of siRNA-based experiments and its potential influence on data interpretation, especially when multiple knockdowns are performed. In addition, we acknowledge that MATRIX may have missed lower abundance proteins/RBPs, which is an inherent caveat of data-dependent acquisition mass spectrometry. Finally, it is most likely that the full activation of anaerobic glycolysis (and other hypoxic response pathways) rely on the synergistic efforts of mRNA level inductions (e.g., by HIF) and translational augmentation by hypoxia-adaptive RBP networks. 

Our current findings contribute to the growing body of evidence that underscores the critical role of RBPs in regulating cellular metabolism and hypoxic responses[47][–][50][,][109][–][116] . Complementing the classical approach of examining specific RBP–mRNA interactions, our study demonstrates the advantage of employing unbiased high throughput screens to identify stimuli/stress-sensitive RBPs based on biological activity. This systems-level approach allowed us to uncover a system of oxygenresponsive RBPs that facilitates the activation of anaerobic glycolysis/the Pasteur effect. Although the RBPs examined in this study are broadly expressed across cell types and tissues, we acknowledge the possibility that there may be cell type-dependent variations to this regulatory system. 

Taken together, our evidence suggests that the activation of anaerobic metabolism is regulated by a conserved oxygenresponsive RBP network that controls the mRNA translation efficiencies of glycolytic proteins. It is likely that cells activate stimuli-adaptive RBP networks to control protein synthesis via translation efficiency to activate fundamental adaptive pathways in response to physiological stimuli. The challenge now will be to identify translation efficiency/translatome remodelers in the myriad fields of research that have been dominated by models of transcriptional regulation. 

## Methods 

Cell culture and reagents. Human and mouse cell lines used in this study i.e., U87MG (Cat # HTB-14), PC3 (Cat # CRL-1435), A549 (Cat # CCL-185), HCT116 (Cat # CCL-247), and NIH/3T3 (Cat # CRL-1658) were purchased from the American Type Culture Collection (ATCC) and propagated in DMEM (HyClone) with 10 % FBS (Omega Scientific) and 1% penicillin-streptomycin (HyClone). Cells were maintained at 37 °C in a 5% CO2 humidified incubator. Cells were subjected to hypoxia (1% O2, 24 h, unless otherwise stated) at 37 °C in a 5% CO2, N2balanced, humidified H35 HypOxystation (HypOxygen). CMLD-2 (Millipore Sigma) was used at final concentration of 25 μM for the last 24 h of treatment. Actinomycin D (Millipore Sigma) was used at final concentration of 1 μg/ml with 

11 

NATURE COMMUNICATIONS | (2020) 11:2677 | https://doi.org/10.1038/s41467-020-16504-1 | www.nature.com/naturecommunications 

ARTICLE 

NATURE COMMUNICATIONS | https://doi.org/10.1038/s41467-020-16504-1 

10 min pre-treatment before hypoxic or normoxic exposure. We note the possibility of off-target effects on observations made from drug treatment studies. 

C. elegans culture and treatment. C. elegans strains were purchased from the Caenorhabditis Genetics Center (CGC), which is funded by NIH Office of Research Infrastructure Programs (P40 OD010440). Strains were maintained under standard conditions at 20 °C. N2 Bristol worms were utilized as the wild-type background. The following mutations and chromosome rearrangements were used: VC3835: H28G03.1(gk3802); NJ683: exc-7(rh252); VC176: exc-7(ok370); VC1106: sqd-1 (ok1582). Hypoxic conditions were achieved and maintained in a humidified hypoxic chamber at 20 °C (Whitley DG250, Don Whitley Scientific) supplied with 0.1% or 1.0% O2 from dedicated tanks (5% CO2, N2-balanced, Airgas). Worms were synchronized by bleaching, and exposed to 0.1% O2 for 24 h starting as day 1 adults (lactate and ATP production measurements, translation efficiency and mRNA level measurements, and viability experiments), 1% O2 for 24 h starting as day 1 adults (lactate and ATP production experiments), and 1% O2 for 48 h starting as L1 larvae (body length measurements). Study protocols were approved by the University of Miami Institutional Animal Care & Use Committee. 

Pulse SILAC (pSILAC). Cells were grown in light (R0K0) SILAC media (AthenaES) for 7 days and pulsed with heavy (R10K8) SILAC media (AthenaES) for 4 h (MATRIX) or 16 h (TMT-pSILAC) following treatment. 

Ribosome density fractionation. Polyribosome fractionations were performed based on our published protocols[43] . Briefly, cells were treated with 0.1 mg/ml of cycloheximide for the last 10 min of treatment, followed by ice-cold washes with PBS[−][/][−] containing cycloheximide (0.1 mg/ml). Cells were then lysed in polysome lysis buffer (0.3 M NaCl, 15 mM MgCl2.6H2O, 15 mM Tris-HCl pH 7.4, 1% Triton X-100, 0.1 mg/ml cycloheximide, 100 units/ml RNase inhibitor). Following centrifugation (twice at 10,000 × g for 5 min at 4 °C) to remove cellular debris, samples were loaded based on equal total RNA onto a 10–50% sucrose gradient, and subjected to ultracentrifugation (187,813 × g for 1.5 h at 4 °C) using a SW 41 Ti rotor (Beckman Coulter). Samples were then fractionated into 1 ml fractions and collected using the BR-188 density gradient fractionation system (Brandel). Total RNA was isolated from each fraction by phenol-chloroform extraction and ethanol precipitation following proteinase K treatment. Total protein was isolated by TCA precipitation (20% final TCA concentration) followed by three ice-cold acetone washes. Three independent experiments were pooled into a single sample for MATRIX MS analysis. 

MS Analysis for MATRIX. Samples were resuspended in 100 μL of 50 mM NH4HCO3 (pH 8.3), 8 M Urea, and DTT was added to reduce cysteines at a final concentration of 10 mM. Cysteines were reduced at 60 °C for 1 h. Sample was cooled to room temperature and iodoacetamide was added to a final volume of 20 mM. Samples were incubated at room temperature in the dark for 30 min. Samples were then acetone precipitated overnight, and protein precipitates were centrifuged at 23,000 × g for 15 min. Precipitates were resuspended in 50 μL of NH4HCO3 (pH 8.3), and MS grade Trypsin/LysC (Promega) was added to a final protease:protein ratio of 1:50 and samples were digested overnight at 37 °C. Samples were lyophilized and resuspended in 0.1% trifluoroacetic acid (TFA). Peptides were fractionatedfollowing the manufacturerusing the Pierce High’s instructions. Each sample was fractionated into 8 highpH Reverse Phase Peptide Fractionation Kit (Pierce), pH fractions. 

Fractionated peptides were lyophilized, and lyophilized peptide mixtures were dissolved in 0.1% formic acid and loaded onto a 75 μm × 2 cm PepMap 100 EasySpray pre-column filled with 3 μm C18 beads (Thermo Fisher Scientific) followed by an in-line 75 μm × 50 cm PepMap RSLC EASY-Spray column filled with 2 μm C18 beads (Thermo Fisher Scientific) at a pressure of 700 BAR. Peptides were eluted over 120–240 min at a rate of 250 nl/min using a 0–35% acetonitrile gradient in 0.1% formic acid. For ribosome density fractionated samples, free fractions were eluted over 120 min each, while 40/60/80S and polysome fractions were eluted over 180 each. Peptides were introduced by nanoelectrospray into an LTQ-Orbitrap Elite hybrid mass spectrometer (Thermo-Fisher) outfitted with a nanospray source and EASY- nLC split-free nano-LC system (Thermo Fisher Scientific). The instrument method consisted of one MS full scan (400–1500 m/z) in the Orbitrap mass analyzer, an automatic gain control target of 1e6 with a maximum ion injection of 200 ms, one microscan, and a resolution of 240,000. Ten datadependent MS/MS scans were performed in the linear ion trap using the ten most intense ions at a normalized collision energy of 35. The MS and MS/MS scans were obtained in parallel fashion. In MS/MS mode automatic gain control targets were 1e5 with a maximum ion injection time of 50 ms. A minimum ion intensity of 5000 was required to trigger an MS/MS spectrum. Dynamic exclusion was applied using a maximum exclusion list of 500 with one repeat count with a repeat duration of 30 s and exclusion duration of 15 s. 

Raw MS files acquired from the mass spectrometer were processed using PEAKS software (Bioinformatics Solutions Inc.). Data was loaded into the software program and data from each fraction was refined to merge scans within 2 min and 10.0 ppm. Spectra with PEAKS filter scores <0.5 were excluded. De novo sequencing and database searching was done using a precursor mass cutoff of 10.0 

ppm and a fragment mass tolerance of 0.6 Da. Carbidomethylation of cysteine (+57.02 Da) residues was selected as a fixed modification while variable modifications included 13C6-15N2 SILAC on K (8.01 Da), 13C6-15N4 SILAC on R (10.02), Oxidation of M (15.99). Label-free quantification was performed in PEAKS using SILAC labels. 

Protein factors engaged in intense protein synthesis localize to the polysome (high ribosome density) fractions, while those present in the ribosome-free fraction are essentially disengaged from translation. As such, we used the ratio of protein abundance in the polysome to free fractions as our primary readout for translational engagement[43] . The ratio of polysomal to monosomal (40S/60S/80S) protein abundance was used as a secondary readout for translational intensity. 

MS Analysis for TMT-pSILAC. Three independent experiments for each RBP knockdown were pooled into a single sample and subjected to TMT-pSILAC MS analysis. MS sample preparation and runs were performed by the SPARC Biocentre, The Hospital for Sick Children (Toronto, Canada). Samples were reduced, alkylated, digested, and TMT labeled using the TMT10plexSet (ThermoFisher Scientific, #90110) according to the manufacturer™ Isobaric Label Reagent’s directions. Labeled peptides from all samples were combined and lyophilized. Peptides were then resuspended in 20 μl of ddH2O and subjected to high pH reversed-phase HPLC fractionation using a Waters XBridge C18 column. A 90 min gradient using buffer A (ddH2O, adjusted to pH 10 with ammonium hydroxide) and buffer B (80% acetonitrile, adjusted to pH 10 with ammonium hydroxide) was run as follows: 0–3 min 1–12% B; 3–60 min 12–30% B; 60–65 min 30–60% B; 65–70 min 60–99% B, 70–75 min 99–1% B, 75–90 min 1% B. Ultra violet (UV) absorbance was measured throughout the gradient at 214 nm and 280 nm using a Waters 2489 UV/ Visible detector. Fractions were collected from the beginning of the gradient in 1.2 min intervals for 60 fractions. 

For TMT-pSILAC of oxygen-sensitive RBPs, each of the 60 high pH fractions Evotipwere lyophilized,C18 trap columnresuspended(Evosepin 0.1%Biosystems,trifluoroaceticDenmark)acid,asandper loadedmanufactureronto an’s instructions. Samples were injected into an Orbitrap Fusion[TM] Lumos[TM] Tribrid[TM] Mass Spectrometer (ThermoFisher Scientific) using an Evosep One LC instrument (Evosep Biosystems). The standard pre-set method of 60 samples per day was used. Peptides were introduced by nano-electrospray into the mass spectrometer. Data was acquired using the MultiNotch MS3 acquisition with synchronous precursor selection (SPS) with a cycle time of 2 s. MS1 acquisition was performed with a scan range of 550 m/z–1800 m/z with resolution set to 120,000, maximum injection time of 50 ms and AGC target set to 4e5. Isolation for MS2 scans was performed in the quadrupole, with an isolation window of 0.7. MS2 scans were done in the linear ion trap with a maximum injection time of 50 ms and a normalized collision energy of 35%. For MS3 scans, HCD was used, with a collision energy of 65% and scans were measured in the orbitrap with a resolution of 50,000, a scan range of 100 m/z–500 m/z, an AGC Target of 3e4, and a maximum injection time of 50 ms. Dynamic exclusion was applied using a maximum exclusion list of 500 with one repeat count with an exclusion duration of 45 s. 

For TMT-pSILAC of LARP1, fractionated samples were concatenated from 60 samples to 15 samples by mixing early, middle, and late fractions together. Samples were analyzed on an Orbitrap Fusion[TM] Lumos[TM] Tribrid[TM] Mass Spectrometer (ThermoFisher Scientific) outfitted with a nanospray and Evosep One LC system (Evosep). Lyophilized peptide mixtures were dissolved in 0.1% formic acid and loaded onto a C18 Evotip (Evosep). Samples were eluted and loaded onto a 15-C18 analytical column (100 μm ID, 3 μm beads) by Easy nLC1200 LC system (Thermo Scientific). A linear gradient of 0–42% Buffer A (0.1% Formic Acid in water) to Buffer B (80% acetonitrile, 0.1% formic acid) was used with a 90 min run time. Data was acquired using the MultiNotch MS3 acquisition with synchronous precursor selection (SPS) with a cycle time of 5 s. MS1 acquisition was performed with a scan range of 550 m/z –1800 m/z with resolution set to 120,000, maximum injection time of 50 ms and AGC target set to 4e5. Isolation for MS2 scans was performed in the quadrupole, with an isolation window of 0.6. MS2 scans were done in the linear ion trap with a maximum injection time of 50 ms and a normalized collision energy of 35%. For MS3 scans, HCD was used, with a collision energy of 65% and scans were measured in the orbitrap with a resolution of 50,000, a scan range of 100 m/z–500 m/z, an AGC Target of 3e4, and a maximum injection time of 50 ms. Dynamic exclusion was applied using a maximum exclusion list of 500 with one repeat count with an exclusion duration of 20 s. 

For MS data analysis, raw files were processed using Proteome Discoverer 2.2 (Thermo Fisher Scientific). The MS data were searched against the Human Uniprot Database (downloaded April 10 2017) consisting of only reviewed entries using the Sequest HT and MS Amanda 2.0 search engines. For both search algorithms, the parent and fragment mass tolerances were set to 10 ppm and 0.6 Da, respectively. Methionine oxidation was considered as a variable modification, as was N-terminal acetylation at the protein terminus. Static modifications of TMT at the peptide N- terminus, and carbidomethylation of cysteines were also considered. When looking for all heavy labeled proteins, fixed modifications of Heavy TMT (237.177 Da) on Lysine and Heavy 13C(6)15N(4) label on arginine were set. For all identifications, TMT and Heavy TMT were considered as dynamic modifications on lysine residues, as were heavy arginine. In each case, 2 missed cleavages were allowed. A 

12 

NATURE COMMUNICATIONS | (2020) 11:2677 | https://doi.org/10.1038/s41467-020-16504-1 | www.nature.com/naturecommunications 

ARTICLE 

NATURE COMMUNICATIONS | https://doi.org/10.1038/s41467-020-16504-1 

search was also performed with fixed modification of carbamidomethylation and variable modifications of TMT, oxidation and carbamylation to assess the extent of carbamylation. With 0.1% FDR at the peptide level, and including PTMs with a minimum ion intensity of >= 5%, 0.48% of TMT-tagged PSMs were identified with a carbamylation modification. Search engine results were also processed through Percolator with q-values set to 0.01 for strict and 0.05 for relaxed. TMT reporter ions were quantified using the Proteome Discoverer 2.2 reporter ions quantifier node with an integration tolerance of 20 ppm, on the MS order of MS3. 

Translatome remodeling analysis was performed based on fold difference in protein abundance in each RBP-silenced sample compared to the average of all samples in a given condition (normoxia or hypoxia). A fold difference of at least 15% was considered biologically significant, based on targeted immunoblot validations of various proteins covering a broad range of TMT determined fold changes, and given that TMT-based measurements can be relatively compressed in range compared to other methods[62] . 

Immunoblot. SDS-PAGE was performed on Bolt[TM] 4–12% Bis-Tris Plus pre-made gels (ThermoFisher Scientific) using the Mini Gel Tank system (ThermoFisher Scientific), and transferred to 0.2 μm Immuno-Blot[®] PVDF membranes (Bio-Rad) manufacturerusing the Bolt’[TM] s protocols.Mini Blot Module (ThermoFisher ScientiChemiluminescent signals were fidevelopedc), all according to theusing SuperSignal[TM] West Pico PLUS chemiluminescent substrate (ThermoFisher Scientific), and captured on an Amersham Imager 600 (GE Healthcare Life Sciences). The auto capture function was used, whereby the machine performs a short pre-exposure to determine the optimal exposure time that yields the highest possible signal in the linear range of the camera below saturation. Densitometry was performed on nonsaturated signals/images using ImageJ (NIH). Fold changes were normalized to β- actin loading controls. Antibodies: PCBP1 (Cell Signaling, #8534S; 1:1000 dilution); PCBP2 (Abnova, #H00005094; 1:1000 dilution); HuR (Cell Signaling, #12582S; 1:1000 dilution); hnRNP A2/B1 (2A2) (Proteintech, #14183-1-AP; 1:1000 dilution); PTBP1 (Cell Signaling, #8776 S; 1:1000 dilution); LARP1 (Bethyl Laboratories, #A302-087A; 1:1000 dilution); hnRNP A3 (Proteintech, #25142-1-AP; 1:1000 dilution); hnRNP C (Santa Cruz Biotechnology, #sc-32308; 1:1000 dilution); NDRG1 (Abcam, #ab37897; 1:2000 dilution); GLUT1 (Novus Biologicals, # NB110-39113; 1:1000 dilution); ALDOC (Proteintech, #14884-1-AP; 1:1000 dilution); F3 (Abcam, #ab104513; 1:1000 dilution); PAI-1 (Proteintech, #13801-1-AP; 1:1000 dilution); HIF-1α (Novus Biologicals, #NB100-105; 1:1000 dilution); HIF-2α (Novus Biologicals, #NB100-122; 1:1000 dilution); HIF-1β (Novus Biologicals, #NB100-110; 1:1000 dilution); puromycin (3RH11) (Kerafast, #EQ0001; 1:1000 dilution); eIF5B (Santa Cruz Biotechnology, #393564; 1:1000 dilution); β-actin (C4) (Santa Cruz Biotechnology, #sc-47778; 1:5000 dilution); Rabbit IgG isotype control (Novus Biologicals, #NB810-56910; 5 μg per immunoprecipitation reaction); Goat anti-rabbit IgG secondary, HRP-conjugated (Novus Biologicals, #NB7160; 1:10000 dilution for immunoblot); Goat anti-mouse IgG secondary, HRP-conjugated (Proteintech, #SA00001-1; 1:10000 dilution for immunoblot); Donkey anti-goat IgG secondary, HRP-conjugated (Novus Biologicals, #NB7357; 1:10000 dilution for immunoblot). 

RNA interference. Target-specific pools of four independent small interfering RNA (siRNA) species (siGENOME SMARTpool, Dharmacon) were transfected according to the manufacturer’s protocols at a final concentration of 50 nM using Effectene (Qiagen) for 48 h before treatments so as to ensure effective target knockdown prior to experimentation. 

Propidium iodide (PI) and fluorescein diacetate (FDA) staining. Live cells were incubated with 2.5 μg/ml each of PI and FDA for 30 min at 37 °C and washed twice with media before imaging by fluorescence microscopy (Keyence, BZ-X800). Fixed cells were incubated with 10 μg/ml Hoechst 33342 (ThermoFisher Scientific) for 30 min at 37 °C and washed twice with PBS (−/−) before imaging by fluorescence microscopy. Cell were counted based on the number of Hoechst-stained nuclei per field. 

Subcellular fractionation. Subcellular fractionation was performed according to the published protocol of using 0.1% NP-40 (Calbiochem) to separate cytosolic and nuclear fractions[117] . Briefly, cells were washed twice with ice-cold PBS in the presence of protease inhibitors (ThermoFisher Scientific, #78430), and then lysed with 0.1% NP-40. After trituration, an aliquot of the lysate was removed (wholecell lysate) immediately, mixed with 4X Laemmli buffer, and stored on ice. Following centrifugation (pulse-spin for 10 s) of the remaining cell lysate, an aliquot of the supernatant was removed (cytoplasmic fraction), mixed with 4X Laemmli buffer, boiled, and stored at −80 °C. Nuclei pellet was resuspended with 0.1% NP40, centrifuged to remove supernatant, and resuspended in 4X Laemmli buffer. Nuclei pellet and whole-cell lysate were then sonicated (20 kHz, 2 pulses, 8 s each), and stored at −80 °C. 

Glucose uptake, lactate production, and cell viability. Measurements of glucose uptake and lactate production were performed in 96-well cell culture plates using therespectively,Glucose Uptake-Gloaccording to[TM] the(Promega)manufacturerand ’Lactate-Glos protocols.[TM] These(Promega)assays wereassays, 

multiplexed with cell viability measurements from the same starting cell lysates using the CellTiter-Glo 2.0 assay (Promega), according to the manufacturer’s protocols. 

Gene ontology (GO) enrichment analysis. GO enrichment analysis was performed using the online Database for Annotation, Visualization and Integrated Discovery (DAVID) bioinformatics resource (v6.8)[118] . 

Co-immunoprecipitation. HA-HIF-1α and HA-HIF-2α plasmids (in pcDNA3 backbone) were gifts from William Kaelin (Addgene plasmid # 18949 and # 18950, respectively)[119] . Plasmids were transfected for 24 h using Effectene (Qiagen) before treatment and co-immunoprecipitation (co-IP). HA-HIF-1α and HA-HIF-2α coIPsFisherwereScientiperformedfic) accordingusing theto Piercethe manufacturer™ HA-Tag Magnetic’s recommendations.IP/Co-IP KitHuR(Thermo-co-IPs wereScientiperformedfic) according to the manufacturerusing the Pierce™ Classic’s recommendations. 5Magnetic IP/Co-IP Kit μg of HuR-speci(ThermoFisherfic antibody (Cell Signaling, #12582S) or rabbit IgG isotype control (Novus Biologicals, #NB810-56910) and 1 mg of total protein lysate were used for each reaction. 

RNA sequencing analysis. Normoxic and hypoxic translatome RNA sequencing analysis was performed by Exiqon (Denmark). Equal volumes of relevant ribosome density fractionated fractions were combined to yield the free, 40/60/80S, and polysome samples, respectively. Library preparation was done using TruSeq® Stranded mRNA Sample preparation kit (Illumina inc). The starting material (100 ng) of total RNA was mRNA enriched using the oligo-dT bead system. The isolated mRNA was subsequently fragmented using enzymatic fragmentation. Then first-strand synthesis and second-strand synthesis were performed and the double-stranded cDNA was purified (AMPure XP, Beckman Coulter). The cDNA was end repaired, 3′ adenylated and Illumina sequencing adapters ligated onto the fragments ends, and the library was purified (AMPure XP). The mRNA stranded libraries were pre-amplified with PCR and purified (AMPure XP). The libraries size distribution was validated and quality inspected on a Bioanalyzer high sensitivity DNA chip (Agilent Technologies). High quality libraries were quantified using qPCR, the concentration normalized and the samples pooled according to the project specification (number of reads). The library pool(s) were re-quantified with qPCR and optimal concentration of the library pool used to generate the clusters on the surface of a flow cell before sequencing (single-end, 50 bp runs at a depth of ≥30 million reads) on Nextseq500/High Output sequencing kit (51 cycles according to the manufacturer instructions (Illumina Inc). 

For HuR, HIF-1α, and HIF-2α silencing experiments: equal volumes of relevant ribosome density fractionated fractions were combined to yield the free, 40/60/80S, and polysome samples, respectively. Poly(A) RNA selection, library preparation, and RNA sequencing were performed by the Sylvester Comprehensive Cancer Center Oncogenomics Core Facility, using the KAPA Stranded mRNA-Seq Kit (KAPA Biosystems) and NextSeq 500 High Output Kit v2 (Illumina). Paired-end (2 × 75 bp) sequencing runs at a depth of ≥50 million reads were performed on the libraries using the NextSeq 500 system (Illumina). Reads were quality-checked using the Cutadapt software[120] . Passed reads were aligned to the human genome (GRCh38 assembly) using the Spliced Transcripts Alignment to a Reference (STAR) software with default parameters[121] . Cufflinks analysis was performed to determine FPKM values for reference annotated genes[122] . 

To analyze the effects of RBPs, TE was defined as the ratio of FPKM in polysome fractions to that in free/monosome fractions. Steady-state RNA level was defined as the aggregate FPKM across all fractions. ΔTE and ΔRNA were defined as the ratio of TE and RNA levels, respectively, in RBP-silenced sample to nonsilencing (NS) control sample. A two-fold difference was considered biologically significant for RBP-mediated effects. 

qRT-PCR. First-strand cDNA synthesis was performed using the High-Capacity cDNA Reverse Transcription Kit (Thermo Fisher Scientific), according to the manufacturer’s protocols. qRT-PCR was performed using the PowerUp[TM] SYBR[®] Green Master Mix (Thermo Fisher Scientific) and a StepOnePlus[TM] Real-Time PCR System (Thermo Fisher Scientific). Relative changes in expression were calculated using the comparative Ct (ΔΔCt) method. 18S rRNA was measured as an internal control for changes in RNA levels. Primer sequences are available upon request. 

Primer sequences. Human targets: GLUT1 (Forward 5′-TGGCCGTGGGAGGA GCAGTG-3′; Reverse 5′-GCGGTGGACCCATGTCTGGTTG-3′), HK2 (Forward 5′-CCCCTGCCACCAGACTAAAC-3′; Reverse 5′-CAAAGTCCCCTCTCCTC TGG-3′), GPI (Forward 5′-CGCCCAACCAACTCTATTGTG-3′; Reverse 5′-TCC ACTCCCCACTGGTCAAAG-3′), PFKP (Forward 5′-ACCAACCTGTGTGTGA TCGG-3′; Reverse 5′-TATCGATCTGGCCGTTCCTG-3′), ALDOA (Forward 5′GGTGCAGCTCCCGGAC-3′; Reverse 5′-TGAAGACGATGGCAGGGATG-3′), ALDOC (Forward 5′-TCACGTAGCTCTGCGACATC-3′; Reverse 5′-CATGGTG ACAGCTCCCTGTG-3′), GAPDH (Forward 5′-CTGCACCACCAACTGCTT-3′; Reverse 5′-GTCTTCTGGGTGGCAGTG-3′), PGK (Forward 5′-GTGCCCATGCC TGACAAGTAC-3′; Reverse 5′-TGGGCCTACACAGTCCTTCAAG-3′), PGAM1 (Forward 5′-CCGGGGCATTGTCAAGCATCT-3′; Reverse 5′-AGTCGGCAGGTT 

13 

NATURE COMMUNICATIONS | (2020) 11:2677 | https://doi.org/10.1038/s41467-020-16504-1 | www.nature.com/naturecommunications 

ARTICLE 

NATURE COMMUNICATIONS | https://doi.org/10.1038/s41467-020-16504-1 

CAGCTCCATGA-3′), ENO1 (Forward 5′-TGGCTGGCAACTCTGAAGTCAT C-3′; Reverse 5′-TGCACCGACTGGGAGGATCAT-3′), ENO2 (Forward 5′-CAT GCGACTAGGTGCAGAGG-3′; Reverse 5′-AGCTCCAAGGCTTCACTGTT-3′), PKM (Forward 5′-CTGTGGCTGGACTACAAGAAC-3′; Reverse 5′-CCTCCGTC ACCAGGAAGTC-3′), NDRG1 (5′-GCAGGCGCCTACATCCTAACT-3′); Reverse 5′-GCTTGGGTCCATCCTGAGATCTT-3′); VEGFA (Forward 5′-GCAGACCAA AGAAAGATAGACCAAG-3′; Reverse 5′-CGCCTCGGCTTGTCACAT-3′), 18S (Forward 5′-AGGAATTGACGGAAGGGCAC-3′; Reverse 5′-GGACATCTAAGG GCATCACA-3′). 

C. elegans targets: fgt-1 (Forward 5′-CTGCAGGAGGTCCAGTCAAG-3′; Reverse 5′-TGATAAGCCCTCCTGGAGCA-3′), hxk-2 (Forward 5′-TATGAA GCTGGCGGTCACTG-3′; Reverse 5′-TAATCCTCCGTAGCGTTGGC-3′), gpi-1 (Forward 5′-TGCTCGGCTACCTTTCTGAC-3′; Reverse 5′-CAGAGACATGG CTTTTTCGGTG-3′), pfk-1.1 (Forward 5′-AAGTCAGCCCATACTGCGAC-3′; Reverse 5′-GCCATCCACCATTGCTCTGA-3′), aldo-1 (Forward 5′-TGAGCCA GAGATCCTCCCAG-3′; Reverse 5′-CCCTCGAGGAAGACGTGATG-3′), gpd-1 (Forward 5′-AAGAAGGTAGTCAAGGCCGC-3′; Reverse 5′-TTGTCGTACCAA GAGACGAGC-3′), enol-1 (Forward 5′-TCTGTCTGGACAAAGGATGCC-3′; Reverse 5′-AAGCTCCAGATGGAACTGCG-3′). VC3835 genotyping primers (Forward 5′-CTCGGAAGATGGGGGGGAAG-3′; Reverse 5′-GGAGCAAGGTG AGATGAC-3′). 

Global protein synthesis measurement. Global protein synthesis was measured by puromycin (ThermoFisher Scientific) incorporation (1 μg/ml final concentration for 20 min), followed by protein extraction using RIPA buffer (ThermoFisher Scientific) and immunoblot analysis with an anti-puromycin antibody (3RH11) (Kerafast, #EQ0001). 

Immunocytochemistry. Cells grown on glass coverslips were fixed with 4% formaldehyde (in PBS) for 10 min, washed with PBS, and solubilized with 0.5% triton (in PBS) for 10 min. Cells were blocked for 30 min in 5% FBS (in PBS), and incubated for 1 hr at 37 °C in primary antibody (Novus Biologicals, #NB100-122 (HIF-2α), #AF1935 (HIF-1α); 1:100 in 5% FBS). Cells were then washed and incubated for 1 h at 37 °C in secondary antibody (ThermoFisher, #A-11008, #A11055; 1:500 dilution in 5% FBS). Cells were washed 3× for 10 min each with PBS. DAPI stain (1/10,000) was added during the second wash. Coverslips were mounted with Fluoromount (Millipore Sigma) and images were taken on a fluorescent microscope (Keyence BZ-X800). 

Statistical analysis. All experiments were performed at least three independent times, unless otherwise stated. Quantitation of microscopy-based data was performed on at least 10 representative images. Statistical analyses performed are indicated in relevant figure legends. Statistical significance was defined as p < 0.05. For Gene Ontology analyses (performed using the DAVID online bioinformatic resource[118] ), false discovery rate was controlled by the Benjamini–Hochberg procedure to produce p values adjusted for multiple comparisons. 

Reporting summary. Further information on research design is available in the Nature Research Reporting Summary linked to this article. 

## Data availability 

The data that support this study are available from the corresponding author upon reasonable request. Mass spectrometry datasets are available via the ProteomeXchange accessions: PXD011979, PXD006799. MS data were searched against the Human Uniprot Database (https://www.uniprot.org). RNA sequencing datasets are available via the NCBI GEO accessions: GSE128541, GSE128547, GSE128555. The source data underlying Figs. 1c–h, 2b–e, 2g, 3e, 3f, 4a, 4d, 5a, 5f–h, 6c–g, and Supplementary Figs. 1c, 1e, 1g, 1i, 2b, 2e–h, 3c, 3g, 4d, 4e, 4g, 5l, 5m, 6j, 6k, 7d are provided as a Source data file. 

Received: 20 May 2019; Accepted: 30 April 2020; 

**==> picture [133 x 12] intentionally omitted <==**

## References 

1. DeBerardinis, R. J. & Thompson, C. B. Cellular metabolism and disease: what do metabolic outliers teach us? Cell 148, 1132–1144 (2012). 

2. Muller, M. et al. Biochemistry and evolution of anaerobic energy metabolism in eukaryotes. Microbiol Mol. Biol. Rev. 76, 444–495 (2012). 

3. Fothergill-Gilmore, L. A. & Michels, P. A. Evolution of glycolysis. Prog. Biophys. Mol. Biol. 59, 105–235 (1993). 

4. Racker, E. History of the Pasteur effect and its pathobiology. Mol. Cell Biochem. 5, 17–23 (1974). 

5. Hochachka, P. W., Buck, L. T., Doll, C. J. & Land, S. C. Unifying theory of hypoxia tolerance: molecular/metabolic defense and rescue mechanisms for surviving oxygen lack. Proc. Natl Acad. Sci. USA 93, 9493–9498 (1996). 

6. Ramirez, J. M., Folkow, L. P. & Blix, A. S. Hypoxia tolerance in mammals and birds: from the wilderness to the clinic. Annu Rev. Physiol. 69, 113–143 (2007). 

7. Stams, A. J. & Plugge, C. M. Electron transfer in syntrophic communities of anaerobic bacteria and archaea. Nat. Rev. Microbiol. 7, 568–577 (2009). 

8. Park, T. J. et al. Fructose-driven glycolysis supports anoxia resistance in the naked mole-rat. Science 356, 307–311 (2017). 

9. Powell-Coffman, J. A. Hypoxia signaling and resistance in C. elegans. Trends Endocrinol. Metab. 21, 435–440 (2010). 

10. Semenza, G. L. Oxygen sensing, homeostasis, and disease. N. Engl. J. Med 365, 537–547 (2011). 

11. Semenza, G. L. Oxygen sensing, hypoxia-inducible factors, and disease pathophysiology. Annu Rev. Pathol. 9, 47–71 (2014). 

12. Li, B. et al. Fructose-1,6-bisphosphatase opposes renal carcinoma progression. Nature 513, 251–255 (2014). 

13. Liu, Y., Beyer, A. & Aebersold, R. On the Dependency of Cellular Protein Levels on mRNA Abundance. Cell 165, 535–550 (2016). 

14. Rendleman, J. et al. New insights into the cellular temporal response to proteostatic stress. Elife 7, e39054 (2018). 

15. Schwanhausser, B. et al. Global quantification of mammalian gene expression control. Nature 473, 337–342 (2011). 

16. Vogel, C. et al. Sequence signatures and mRNA concentration can explain two-thirds of protein abundance variation in a human cell line. Mol. Syst. Biol. 6, 400 (2010). 

17. Vogel, C. & Marcotte, E. M. Insights into the regulation of protein abundance from proteomic and transcriptomic analyses. Nat. Rev. Genet. 13, 227–232 (2012). 

18. Khan, Z. et al. Primate transcript and protein expression levels evolve under compensatory selection pressures. Science 342, 1100–1104 (2013). 

19. Kronja, I. et al. Widespread changes in the posttranscriptional landscape at the Drosophila oocyte-to-embryo transition. Cell Rep. 7, 1495–1508 (2014). 

20. Lu, R. et al. Systems-level dynamic analyses of fate change in murine embryonic stem cells. Nature 462, 358–362 (2009). 

21. Kristensen, A. R., Gsponer, J. & Foster, L. J. Protein synthesis rate is the predominant regulator of protein expression during differentiation. Mol. Syst. Biol. 9, 689 (2013). 

22. Floor, S. N. & Doudna, J. A. Tunable protein synthesis by transcript isoforms in human cells. Elife 5, e10921 (2016). 

23. Huang, Y., Ainsley, J. A., Reijmers, L. G. & Jackson, F. R. Translational profiling of clock cells reveals circadianly synchronized protein synthesis. PLoS Biol. 11, e1001703 (2013). 

24. Robinson, M. M. et al. Enhanced protein translation underlies improved metabolic and physical adaptations to different exercise training modes in young and old humans. Cell Metab. 25, 581–592 (2017). 

25. Ho, J. J. D. et al. Systemic reprogramming of translation efficiencies on oxygen stimulus. Cell Rep. 14, 1293–1300 (2016). 

26. Hsieh, A. C. et al. The translational landscape of mTOR signalling steers cancer initiation and metastasis. Nature 485, 55–61 (2012). 

27. Larsson, O. et al. Distinct perturbation of the translatome by the antidiabetic drug metformin. Proc. Natl Acad. Sci. USA 109, 8977–8982 (2012). 

28. Thoreen, C. C. et al. A unifying model for mTORC1-mediated regulation of mRNA translation. Nature 485, 109–113 (2012). 

29. Teo, G., Vogel, C., Ghosh, D., Kim, S. & Choi, H. PECA: a novel statistical tool for deconvoluting time-dependent gene expression regulation. J. Proteome Res. 13, 29–37 (2014). 

30. Vogel, C., Silva, G. M. & Marcotte, E. M. Protein expression regulation under oxidative stress. Mol. Cell Proteomics 10, M111.009217 (2011). 

31. Cheng, Z. et al. Differential dynamics of the mammalian mRNA and protein expression response to misfolding stress. Mol. Syst. Biol. 12, 855 (2016). 

32. Al-Bassam, M. M. et al. Optimization of carbon and energy utilization through differential translational efficiency. Nat. Commun. 9, 4474 (2018). 

33. Chee, N. T., Lohse, I. & Brothers, S. P. mRNA-to-protein translation in hypoxia. Mol. Cancer 18, 49 (2019). 

34. van den Beucken, T., Koritzinsky, M. & Wouters, B. G. Translational control of gene expression during hypoxia. Cancer Biol. Ther. 5, 749–755 (2006). 

35. Wouters, B. G. et al. Control of the hypoxic response through regulation of mRNA translation. Semin Cell Dev. Biol. 16, 487–501 (2005). 

36. Genuth, N. R. & Barna, M. Heterogeneity and specialized functions of translation machinery: from genes to organisms. Nat Rev Genet. 19, 431–452 (2018). 

37. Ho, J. J. D. & Lee, S. A cap for every occasion: alternative eIF4F complexes. Trends Biochem Sci. 41, 821–823 (2016). 

38. Jeong, S. J. et al. A threonyl-tRNA synthetase-mediated translation initiation machinery. Nat. Commun. 10, 1357 (2019). 

39. Uniacke, J. et al. An oxygen-regulated switch in the protein synthesis machinery. Nature 486, 126–129 (2012). 

40. Landon, A. L. et al. MNKs act as a regulatory switch for eIF4E1 and eIF4E3 driven mRNA translation in DLBCL. Nat. Commun. 5, 5413 (2014). 

14 

NATURE COMMUNICATIONS | (2020) 11:2677 | https://doi.org/10.1038/s41467-020-16504-1 | www.nature.com/naturecommunications 

ARTICLE 

NATURE COMMUNICATIONS | https://doi.org/10.1038/s41467-020-16504-1 

41. de la Parra, C. et al. A widespread alternate form of cap-dependent mRNA translation initiation. Nat. Commun. 9, 3068 (2018). 

42. Bryant, J. D. et al. Regulation of hypoxia-inducible factor 1alpha during hypoxia by DAP5-induced translation of PHD2. Mol. Cell Biol. 38, e00647-17 (2018). 

43. Ho, J. J. D. et al. Oxygen-sensitive remodeling of central carbon metabolism by archaic eIF5B. Cell Rep. 22, 17–26 (2018). 

44. Hentze, M. W., Castello, A., Schwarzl, T. & Preiss, T. A brave new world of RNA-binding proteins. Nat. Rev. Mol. Cell Biol. 19, 327–341 (2018). 

45. Cella, F., Wroblewska, L., Weiss, R. & Siciliano, V. Engineering proteinprotein devices for multilayered regulation of mRNA translation using orthogonal proteases in mammalian cells. Nat. Commun. 9, 4392 (2018). 

46. Kitada, T., DiAndreth, B., Teague, B. & Weiss, R. Programming gene and engineered-cell therapies with synthetic biology. Science 359, eaad1067 (2018). 

47. Galban, S. et al. RNA-binding proteins HuR and PTB promote the translation of hypoxia-inducible factor 1alpha. Mol. Cell Biol. 28, 93–107 (2008). 

48. Levy, N. S., Chung, S., Furneaux, H. & Levy, A. P. Hypoxic stabilization of vascular endothelial growth factor mRNA by the RNA-binding protein HuR. J. Biol. Chem. 273, 6417–6423 (1998). 

49. Chaudhury, A. et al. TGF-beta-mediated phosphorylation of hnRNP E1 induces EMT via transcript-selective translational induction of Dab2 and ILEI. Nat. Cell Biol. 12, 286–293 (2010). 

50. Hussey, G. S. et al. Establishment of a TGFbeta-induced post-transcriptional EMT gene signature. PLoS ONE 7, e52624 (2012). 

51. Brannan, K. W. et al. SONAR discovers RNA-binding proteins from analysis of large-scale protein-protein interactomes. Mol. Cell 64, 282–293 (2016). 

52. Huang, R., Han, M., Meng, L. & Chen, X. Transcriptome-wide discovery of coding and noncoding RNA-binding proteins. Proc. Natl Acad. Sci. USA 115, E3879–E3887 (2018). 

53. McMahon, A. C. et al. TRIBE: hijacking an RNA-Editing enzyme to identify cell-specific targets of RNA-binding proteins. Cell 165, 742–753 (2016). 

54. Caudron-Herger, M. et al. R-DeeP: proteome-wide and quantitative identification of RNA-dependent proteins by density gradient ultracentrifugation. Mol. Cell 75, 184–199.e10 (2019). 

55. Slavov, N., Semrau, S., Airoldi, E., Budnik, B. & van Oudenaarden, A. Differential stoichiometry among core ribosomal proteins. Cell Rep. 13, 865–873 (2015). 

56. Shi, Z. et al. Heterogeneous ribosomes preferentially translate distinct subpools of mRNAs genome-wide. Mol. Cell 67, 71–83 e77 (2017). 

57. Simsek, D. et al. The mammalian ribo-interactome reveals ribosome functional diversity and heterogeneity. Cell 169, 1051–1065 e1018 (2017). 

58. Heyer, E. E. & Moore, M. J. Redefining the translational status of 80S monosomes. Cell 164, 757–769 (2016). 

59. Wu, X. et al. Identification and validation of novel small molecule disruptors of HuR-mRNA interaction. ACS Chem. Biol. 10, 1476–1484 (2015). 

60. Rauniyar, N. & Yates, J. R. III Isobaric labeling-based relative quantification in shotgun proteomics. J. Proteome Res 13, 5293–5309 (2014). 

61. Hogrebe, A. et al. Benchmarking common quantification strategies for largescale phosphoproteomics. Nat. Commun. 9, 1045 (2018). 

62. Wenger, C. D. et al. Gas-phase purification enables accurate, multiplexed proteome quantification with isobaric tagging. Nat. Methods 8, 933–935 (2011). 

63. Semenza, G. L., Roth, P. H., Fang, H. M. & Wang, G. L. Transcriptional regulation of genes encoding glycolytic enzymes by hypoxia-inducible factor 1. J. Biol. Chem. 269, 23757–23763 (1994). 

64. Semenza, G. L. et al. Hypoxia response elements in the aldolase A, enolase 1, and lactate dehydrogenase A gene promoters contain essential binding sites for hypoxia-inducible factor 1. J. Biol. Chem. 271, 32529–32537 (1996). 

65. Lum, J. J. et al. The transcription factor HIF-1alpha plays a critical role in the growth factor-dependent regulation of both aerobic and anaerobic glycolysis. Genes Dev. 21, 1037–1049 (2007). 

66. Kim, J. W., Tchernyshyov, I., Semenza, G. L. & Dang, C. V. HIF-1-mediated expression of pyruvate dehydrogenase kinase: a metabolic switch required for cellular adaptation to hypoxia. Cell Metab. 3, 177–185 (2006). 

67. Li, J. H., Liu, S., Zhou, H., Qu, L. H. & Yang, J. H. starBase v2.0: decoding miRNA-ceRNA, miRNA-ncRNA and protein-RNA interaction networks from large-scale CLIP-Seq data. Nucleic Acids Res. 42, D92–D97 (2014). 

68. Martinez, F. J. et al. Protein-RNA networks regulated by normal and ALSassociated mutant HNRNPA2B1 in the nervous system. Neuron 92, 780–795 (2016). 

69. Consortium, E. P. An integrated encyclopedia of DNA elements in the human genome. Nature 489, 57–74 (2012). 

70. Friedersdorf, M. B. & Keene, J. D. Advancing the functional utility of PARCLIP by quantifying background binding to mRNAs and lncRNAs. Genome Biol. 15, R2 (2014). 

71. Chen, C. Y. & Shyu, A. B. AU-rich elements: characterization and importance in mRNA degradation. Trends Biochem Sci. 20, 465–470 (1995). 

72. Bakheet, T., Frevel, M., Williams, B. R., Greer, W. & Khabar, K. S. ARED: human AU-rich element-containing mRNA database reveals an unexpectedly 

diverse functional repertoire of encoded proteins. Nucleic Acids Res. 29, 246–254 (2001). 

73. Barreau, C., Paillard, L. & Osborne, H. B. AU-rich elements and associated factors: are there unifying principles? Nucleic Acids Res. 33, 7138–7150 (2005). 

74. Zubiaga, A. M., Belasco, J. G. & Greenberg, M. E. The nonamer UUAUUUAUU is the key AU-rich sequence motif that mediates mRNA degradation. Mol. Cell Biol. 15, 2219–2230 (1995). 

75. Chang, S. H. et al. Antagonistic function of the RNA-binding protein HuR and miR-200b in post-transcriptional regulation of vascular endothelial growth factor-A expression and angiogenesis. J. Biol. Chem. 288, 4908–4921 (2013). 

76. Hussey, G. S. et al. Identification of an mRNP complex regulating tumorigenesis at the translational elongation step. Mol. Cell 41, 419–431 (2011). 

77. Safaee, N. et al. Interdomain allostery promotes assembly of the poly(A) mRNA complex with PABP and eIF4G. Mol. Cell 48, 375–386 (2012). 

78. Franovic, A. et al. Translational up-regulation of the EGFR by tumor hypoxia provides a nonmutational explanation for its overexpression in human cancer. Proc. Natl Acad. Sci. USA 104, 13092–13097 (2007). 

79. Koonin, E. V. Comparative genomics, minimal gene-sets and the last universal common ancestor. Nat. Rev. Microbiol. 1, 127–136 (2003). 

80. Peregrin-Alvarez, J. M., Tsoka, S. & Ouzounis, C. A. The phylogenetic extent of metabolic enzymes and pathways. Genome Res. 13, 422–427 (2003). 

81. Weiss, M. C. et al. The physiology and habitat of the last universal common ancestor. Nat. Microbiol 1, 16116 (2016). 

82. Jang, S. et al. Glycolytic enzymes localize to synapses under energy stress to support synaptic function. Neuron 90, 278–291 (2016). 

83. Paul, R. J., Gohla, J., Foll, R. & Schneckenburger, H. Metabolic adaptations to environmental changes in Caenorhabditis elegans. Comp. Biochem Physiol. B Biochem Mol. Biol. 127, 469–479 (2000). 

84. Fraser, H. B., Hirsh, A. E., Wall, D. P. & Eisen, M. B. Coevolution of gene expression among interacting proteins. Proc. Natl Acad. Sci. USA 101, 9033–9038 (2004). 

85. Sadreyev, I. R., Ji, F., Cohen, E., Ruvkun, G. & Tabach, Y. PhyloGene server for identification and visualization of co-evolving proteins using normalized phylogenetic profiles. Nucleic Acids Res. 43, W154–W159 (2015). 

86. Tabach, Y. et al. Identification of small RNA pathway genes using patterns of phylogenetic conservation and divergence. Nature 493, 694–698 (2013). 

87. Tabach, Y. et al. Human disease locus discovery and mapping to molecular pathways through phylogenetic profiling. Mol. Syst. Biol. 9, 692 (2013). 

88. Chatr-Aryamontri, A. et al. The BioGRID interaction database: 2017 update. Nucleic Acids Res. 45, D369–D379 (2017). 

89. Havugimana, P. C. et al. A census of human soluble protein complexes. Cell 150, 1068–1081 (2012). 

90. Wan, C. et al. Panorama of ancient metazoan macromolecular complexes. Nature 525, 339–344 (2015). 

91. Au, V. et al. CRISPR/Cas9 methodology for the generation of knockout deletions in Caenorhabditis elegans. G3 (Bethesda) 9, 135–144 (2019). 

92. Norris, A. D., Kim, H. M., Colaiacovo, M. P. & Calarco, J. A. Efficient genome editing in caenorhabditis elegans with a toolkit of dual-marker selection cassettes. Genetics 201, 449–458 (2015). 

93. Van Voorhies, W. A. & Ward, S. Broad oxygen tolerance in the nematode Caenorhabditis elegans. J. Exp. Biol. 203, 2467–2478 (2000). 

94. Scott, B. A., Avidan, M. S. & Crowder, C. M. Regulation of hypoxic death in C. elegans by the insulin/IGF receptor homolog DAF-2. Science 296, 2388–2391 (2002). 

95. Nystul, T. G. & Roth, M. B. Carbon monoxide-induced suspended animation protects against hypoxic damage in Caenorhabditis elegans. Proc. Natl Acad. Sci. USA 101, 9133–9136 (2004). 

96. Shen, C., Nettleton, D., Jiang, M., Kim, S. K. & Powell-Coffman, J. A. Roles of the HIF-1 hypoxia-inducible factor during hypoxia response in Caenorhabditis elegans. J. Biol. Chem. 280, 20580–20588 (2005). 

97. Taylor, C. T. & McElwain, J. C. Ancient atmospheres and the evolution of oxygen sensing via the hypoxia-inducible factor in metazoans. Physiol. (Bethesda) 25, 272–279 (2010). 

98. Schodel, J. et al. High-resolution genome-wide mapping of HIF-binding sites by ChIP-seq. Blood 117, e207–e217 (2011). 

99. Yi, T., Papadopoulos, E., Hagner, P. R. & Wagner, G. Hypoxia-inducible factor-1alpha (HIF-1alpha) promotes cap-dependent translation of selective mRNAs through up-regulating initiation factor eIF4E1 in breast cancer cells under hypoxia conditions. J. Biol. Chem. 288, 18732–18742 (2013). 

100. Braunstein, S. et al. A hypoxia-controlled cap-dependent to cap-independent translation switch in breast cancer. Mol. Cell 28, 501–512 (2007). 

101. Shatsky, I. N., Terenin, I. M., Smirnova, V. V. & Andreev, D. E. Capindependent translation: what’s in a name? Trends Biochem Sci. 43, 882–895 (2018). 

102. Weingarten-Gabbay, S. et al. Comparative genetics. Systematic discovery of cap-independent translation sequences in human and viral genomes. Science 351, aad4939 (2016). 

15 

NATURE COMMUNICATIONS | (2020) 11:2677 | https://doi.org/10.1038/s41467-020-16504-1 | www.nature.com/naturecommunications 

ARTICLE 

NATURE COMMUNICATIONS | https://doi.org/10.1038/s41467-020-16504-1 

103. Jovanovic, M. et al. Immunogenetics. Dynamic profiling of the protein life cycle in response to pathogens. Science 347, 1259038 (2015). 

104. McShane, E. et al. Kinetic Analysis of Protein Stability Reveals Age-Dependent Degradation. Cell 167, 803–815 e821 (2016). 

105. Dephoure, N. et al. Quantitative proteomic analysis reveals posttranslational responses to aneuploidy in yeast. Elife 3, e03023 (2014). 

106. Vogel, C. Evolution. Protein expression under pressure. Science 342, 1052–1053 (2013). 

107. Porter, J. F., Vavassori, S. & Covey, L. R. A polypyrimidine tract-binding protein-dependent pathway of mRNA stability initiates with CpG activation of primary B cells. J. Immunol. 181, 3336–3345 (2008). 

108. Vuong, J. K. et al. PTBP1 and PTBP2 Serve Both Specific and Redundant Functions in Neuronal Pre-mRNA Splicing. Cell Rep. 17, 2766–2775 (2016). 

109. Blanco, F. F. et al. The mRNA-binding protein HuR promotes hypoxiainduced chemoresistance through posttranscriptional regulation of the protooncogene PIM1 in pancreatic cancer cells. Oncogene 35, 2529–2541 (2016). 

110. Masuda, K., Abdelmohsen, K. & Gorospe, M. RNA-binding proteins implicated in the hypoxic response. J. Cell Mol. Med 13, 2759–2769 (2009). 

111. Nandal, A. et al. Activation of the HIF prolyl hydroxylase by the iron chaperones PCBP1 and PCBP2. Cell Metab. 14, 647–657 (2011). 

112. Zhu, Y., Sun, Y., Mao, X. O., Jin, K. L. & Greenberg, D. A. Expression of poly (C)-binding proteins is differentially regulated by hypoxia and ischemia in cortical neurons. Neuroscience 110, 191–198 (2002). 

113. Burkhart, R. A. et al. HuR is a post-transcriptional regulator of core metabolic enzymes in pancreatic cancer. RNA Biol. 10, 1312–1323 (2013). 

114. Brandi, J. et al. The antioxidant uncoupling protein 2 stimulates hnRNPA2/ B1, GLUT1 and PKM2 expression and sensitizes pancreas cancer cells to glycolysis inhibition. Free Radic. Biol. Med. 101, 305–316 (2016). 

115. Garayoa, M., Man, Y. G., Martinez, A., Cuttitta, F. & Mulshine, J. L. Downregulation of hnRNP A2/B1 expression in tumor cells under prolonged hypoxia. Am. J. Respir. Cell Mol. Biol. 28, 80–85 (2003). 

116. Kasim, M. et al. Shutdown of achaete-scute homolog-1 expression by heterogeneous nuclear ribonucleoprotein (hnRNP)-A2/B1 in hypoxia. J. Biol. Chem. 289, 26973–26988 (2014). 

117. Nabbi, A. & Riabowol, K. Rapid Isolation of Nuclei from Cells In Vitro. Cold Spring Harb. Protoc. 2015, 769–772 (2015). 

118. Huang da, W., Sherman, B. T. & Lempicki, R. A. Systematic and integrative analysis of large gene lists using DAVID bioinformatics resources. Nat. Protoc. 4, 44–57 (2009). 

119. Kondo, K., Klco, J., Nakamura, E., Lechpammer, M. & Kaelin, W. G. Jr Inhibition of HIF is necessary for tumor suppression by the von HippelLindau protein. Cancer Cell 1, 237–246 (2002). 

120. Martin, M. Cutadapt removes adapter sequences from high-throughput sequencing reads. EMBnet. J. 17, 10–12 (2011). 

121. Dobin, A. et al. STAR: ultrafast universal RNA-seq aligner. Bioinformatics 29, 15–21 (2013). 

122. Trapnell, C. et al. Differential gene and transcript expression analysis of RNAseq experiments with TopHat and Cufflinks. Nat. Protoc. 7, 562–578 (2012). 

## Acknowledgements 

S.L. is funded by grants from the NIH (NIGMS, R01GM115342; NCI, R01CA200676) and the Sylvester Comprehensive Cancer Center (SCCC). J.H.S. is funded by the SCCC. J.J.D.H. is the recipient of a Canadian Institutes of Health Research (CIHR) Postdoctoral Fellowship. N.C.B. is the recipient of a NIH F30 Predoctoral Fellowship. We thank Siôn Ll. Williams and the SCCC Oncogenomics Core Facility for RNAsequencing services. 

## Author contributions 

J.J.D.H., N.C.B., and S.L. conceptualized the study and designed the experiments. J.J.D.H., N.C.B., P.R.T., M.W., and J.R.K. performed experiments. J.J.D.H., N.C.B., J.H.S., and S.L. analyzed the data and wrote the paper. 

## Competing interests 

The authors declare no competing interests. 

## Additional information 

Supplementary information is available for this paper at https://doi.org/10.1038/s41467020-16504-1. 

Correspondence and requests for materials should be addressed to S.L. 

Peer review information Nature Communications thanks Arun Wiita, Kathryn Lilley and the other, anonymous, reviewer(s) for their contribution to the peer review of this work. 

Reprints and permission information is available at http://www.nature.com/reprints 

Publisher’s note Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations. 

Open Access This article is licensed under a Creative Commons Attribution 4.0 International License, which permits use, sharing, adaptation, distribution and reproduction in any medium or format, as long as you give appropriate credit to the original author(s) and the source, provide a link to the Creative Commons license, and indicate if changes were made. The images or other third party material in this article are included in the article’s Creative Commons license, unless indicated otherwise in a credit line to the material. If material is not included in the article’s Creative Commons license and your intended use is not permitted by statutory regulation or exceeds the permitted use, you will need to obtain permission directly from the copyright holder. To view a copy of this license, visit http://creativecommons.org/ licenses/by/4.0/. 

© The Author(s) 2020 

16 

NATURE COMMUNICATIONS | (2020) 11:2677 | https://doi.org/10.1038/s41467-020-16504-1 | www.nature.com/naturecommunications 

