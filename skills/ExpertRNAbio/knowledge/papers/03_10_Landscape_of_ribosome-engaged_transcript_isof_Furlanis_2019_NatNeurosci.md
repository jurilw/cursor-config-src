ResouRce 

**https://doi.org/10.1038/s41593-019-0465-5** 

**==> picture [149 x 49] intentionally omitted <==**

# **Landscape of ribosome-engaged transcript isoforms reveals extensive neuronal-cell-classspecific alternative splicing programs** 

## **Elisabetta Furlanis[1,3] , Lisa Traunmüller[1,3] , Geoffrey Fucile[2] and Peter Scheiffele[1] *** 

**Nervous system function relies on complex assemblies of distinct neuronal cell types that have unique anatomical and functional properties instructed by molecular programs. Alternative splicing is a key mechanism for the expansion of molecular repertoires, and protein splice isoforms shape neuronal cell surface recognition and function. However, the logic of how alternative splicing programs are arrayed across neuronal cells types is poorly understood. We systematically mapped ribosome-associated transcript isoforms in genetically defined neuron types of the mouse forebrain. Our dataset provides an extensive resource of transcript diversity across major neuron classes. We find that neuronal transcript isoform profiles reliably distinguish even closely related classes of pyramidal cells and inhibitory interneurons in the mouse hippocampus and neocortex. These highly specific alternative splicing programs selectively control synaptic proteins and intrinsic neuronal properties. Thus, transcript diversification via alternative splicing is a central mechanism for the functional specification of neuronal cell types and circuits.** 

he mammalian brain contains hundreds of cell types with unique anatomical and functional properties. Cell type charTacteristics are fundamental underpinnings of neuronal circuit function and, ultimately, the control of behaviors. Many of the distinctive neuronal morphologies were recognized 100 years ago[1] . More recent studies have uncovered electrophysiological properties and characteristic gene expression profiles that are associated with specific neuron types[2][,][3] . Yet, we still lack comprehensive knowledge of how the multitude of neuronal properties is encoded by a limited number of genes. Evolutionary comparisons have revealed a significant increase in alternative splicing heterogeneity in more complex organisms. Within those, the nervous system exhibits the most extensive usage of alternative transcript isoforms[4][,][5] . Singlegene studies have provided evidence that individual protein variants generated through alternative splicing can exhibit unique isoformspecific functions[6][–][10] . However, in many molecular studies of neuronal connectivity and function, the identities of the splice isoforms that are endogenous to the cell type of interest are unknown. This is a significant bottleneck for interpretation of gain-of-function and loss-of-function studies. While loss of RNA-binding proteins (RBPs) that regulate alternative splicing and cell-type-specific knockouts exhibit severe impacts on neuronal function and synaptic transmission[11][–][16] , most of these proteins are commonly expressed in all neuronal cell types[17][–][20] . Thus, the general logic of how alternative splicing programs relate to brain complexity is poorly understood. 

Previous bulk-sequencing analyses contrasted neuronal and non-neuronal splicing regulation[21] . Developmental analyses of the mouse neocortex uncovered a series of temporally controlled coordinated splicing switches in brain tissues. These developmental switches were pan-neuronal and occurred across all neuronal populations[21][–][24] . Only very recently have studies begun to probe whether well-defined neuronal cell types rely on alternative splicing for the regulation of specific biological functions[16][,][20] . However, it remains debated as to what extent transcript isoforms detected by RNA-sequencing (RNA-seq) are indeed recruited for translation to 

produce protein isoforms[25][,][26] . To address these questions, we generated genome-wide maps of transcript isoforms that are recruited for translation in genetically defined neuronal cell populations. Our analysis identified hundreds of differentially regulated (DR) splicing events across distinct neuron types. Moreover, we demonstrate that cell-type-specific splice isoforms define neuronal cell populations and shape intrinsic properties and synaptic protein complexes. This dataset provides a rich resource for selecting endogenously expressed splice isoforms to be used in functional studies, for interpreting the impact of gene mutations on disease states and for the dissection of enhancers and promoters that drive cell-type-specific transcripts from alternative transcription start sites (TSSs). 

## **Results** 

**Deep mapping of actively translated transcript isoforms in cortical and hippocampal neuron populations.** To obtain a comprehensive map of transcript isoforms in the mouse forebrain, we conducted large-scale tagged-ribosomal affinity purification (RiboTRAP) of ribosome-associated mRNAs from genetically defined neurons (Fig. 1a). The endogenous ribosomal protein Rpl22 was conditionally tagged with hemagglutinin (HA) in glutamatergic neurons (using calcium/calmodulin-dependent protein kinase II (CaMKII)-cre for most neocortical pyramidal cells and sodium channel, nonvoltage-gated 1α (Scnn1a)-cre for spiny stellate and star pyramid layer 4 (L4) cells) and in GABAergic interneurons (with somatostatin (Sst)-cre, parvalbumin (Pvalb)-cre and vasointestinal peptide (Vip)-cre). Within the hippocampus, we further targeted cornu Ammonis 1 (CA1) neurons (CaMKII-cre), CA3 neurons (glutamate receptor, ionotropic, kainate 4 (Grik4)-cre) and Sst-positive interneurons (Sst-cre) (Fig. 1b; Supplementary Fig. 1). Using an optimized affinity-isolation protocol and strict quality control measures followed by deep RNA-seq (paired-end, read length of 100 base pairs, >100 million reads per biological replicate), we detected >12,000 genes per sample with full-length coverage across transcripts (Supplementary Figs. 2 and 3a) and low variance 

> 1Biozentrum, University of Basel, Basel, Switzerland. 2Center for Scientific Computing (sciCORE), University of Basel, Basel, Switzerland. 3These authors contributed equally: Elisabetta Furlanis, Lisa Traunmüller. *e-mail: peter.scheiffele@unibas.ch 

**NaTuRE NEuRoSciENcE** | VOL 22 | OCTOBER 2019 | 1709–1717 | www.nature.com/natureneuroscience 

**1709** 

ResouRce 

**NATure NeurOscieNce** 

**==> picture [508 x 343] intentionally omitted <==**

**----- Start of picture text -----**<br>
a b Neocortex Hippocampus<br>mRNA L1<br>AAAA AAAA Tissue lysis immuno-isolation L2/3 Sst Sst CA1 Sst s.o.<br>AAAA L4 Scnn1a PV Vip CA2 s.p.<br>AAAA Nucleus AAAA Ribosome-associated mRNA<br>HA HA HA Anti-HAbead L5 CaMKII<br>AAAA Mature mRNA<br>Pre-mRNA CA3 Sst DG<br>L6<br>c d<br>50<br>Neocortex<br>Grik4 Hippocampus<br>Sst<br>25 Camk2<br>Sst Pvalb<br>0<br>Camk2<br>−25<br>Scnn1a Vip<br>−50<br>4<br>−40 0 40 2<br>PC1 (40.5% of variance) 0−2<br>−4<br>Camk2 Sst Scnn1a Pvalb Vip<br>AAAA<br>AAAA<br>AAAA<br>AAAA<br>Grik4<br>AAAA AAAA<br>AAAA<br>CaMKII<br>PC2 (17.9% of variance)<br>Column  Z −score<br>AAAA<br>**----- End of picture text -----**<br>


**Fig. 1 | Extensive alternative exon usage defines classes of forebrain neurons. a** , Schematic representation of RiboTRAP pull-downs. HA-tagged ribosomes in the cytoplasm of genetically defined cell populations load fully mature mRNAs. Following whole tissue lysis, ribosome-associated mRNAs are immuno-isolated using anti-HA beads and subsequently purified. **b** , Cartoons representing neuronal cell populations isolated from mouse neocortex and hippocampus. DG, dentate gyrus; s.o., stratum oriens; s.r., stratum radiatum. **c** , Principal component analysis of genes expressed in each neocortical and hippocampal sample ( _n_ = 4 biologically independent samples). Variances explained by principal component 1 (PC1) and PC2 are indicated. Gene expression values were normalized by variance stabilizing transformation. **d** , Heatmap of SI values obtained from the exon analysis for each neocortical cell class (see Methods for details) of all 2,898 DR exons involved in alternative splicing events (log2(FC) ≥ 1 and ≤ –1, _P_ ≤ 0.01, unpaired Student’s _t_ -test. Base mean includes all neocortical samples). Alternative exon inclusion identifies subgroups of exons that define distinct neocortical populations. 

between biological replicates (Fig. 1c). The transcriptome analysis confirmed appropriate enrichment and de-enrichment of known and newly discovered markers. Widely expressed non-neuronal genes such as astrocyte markers were either not detected or showed low-level background in some of these isolates (Supplementary Figs. 1b, 3b–d and 4; Supplementary Table 1). Thus, this deep dataset enables a reliable dissection of transcript isoforms that are translated in specific cell types. 

**Alternative transcript repertoires define neuronal populations.** To map transcript repertoires across neuronal cell types, we quantified alternative isoforms using two complementary computational methods. First, we analyzed differential exon usage by quantifying reads mapping onto individual exons relative to the number of reads on constitutive exons derived from the same gene (constitutive exons are defined in the annotated transcript database FAST DB[27] , ‘Exon’ analysis; Supplementary Fig. 5, see Methods for details). Second, the differential usage of splicing patterns was assessed using exonic and junctional reads mapping to transcript isoforms annotated in FAST DB (‘Pattern’ analysis; Supplementary Fig. 5, see Methods for details). This quantitative mapping of alternative transcript isoforms uncovered hundreds of highly DR transcript 

isoforms in neocortical and hippocampal cell populations (log2 fold-change (FC) in the splicing index (SI) of ≥1 or ≤ −1, _P_ ≤ 0.01). Independent experimental validations using semi-quantitative PCR with reverse transcription (RT–PCR) confirmed the accuracy of the computational pipeline (validation rate >90%; Supplementary Fig. 6). Therefore, this validated dataset represents a comprehensive resource for alternative transcripts in neuron populations of the major forebrain (Supplementary Tables 2 and 3; see also https:// scheiffele-splice.scicore.unibas.ch for a web-based look-up tool to query isoforms for individual genes). Divergent transcript isoforms may arise from both alternative splicing and alternative TSSs[28][,][29] . The Pattern analysis enabled us to separate transcript isoforms arising from these mechanistically different forms of transcript diversification. Remarkably, the exons DR by alternative splicing reliably segregated neuronal cell classes (Fig. 1d). Thus, Scnn1a-defined L4 cells are characterized by 310 exons included in 214 different genes. Similarly, the two medial ganglionic eminence (MGE)derived interneuron classes (Pvalb and Sst populations) are distinguished by 628 and 719 exons from 407 and 486 genes, respectively. Moreover, alternative transcript isoforms in the caudal ganglionic eminence (CGE)-derived Vip interneurons were distinct from Pvalb and Sst populations, with 609 exons differentially included 

**NaTuRE NEuRoSciENcE** | VOL 22 | OCTOBER 2019 | 1709–1717 | www.nature.com/natureneuroscience 

**1710** 

ResouRce 

**NATure NeurOscieNce** 

**==> picture [510 x 302] intentionally omitted <==**

**----- Start of picture text -----**<br>
a 100 c<br>80 Mutually exclusive exons Camk2 Scnn1a Sst Pvalb Vip Alternative TSS<br>Intron retention Alternative splicing<br>60 Cassette 35% 53% 57% 43% 31%<br>Complex<br>40 Alternative 5′ donor site<br>20 Alternative 3′ acceptor site 65% 47% 43% 57% 69%<br>ALE<br>0<br>b Alternative splicing d Alternative TSS<br>Dlgap2 Dlgap1<br>75 Camk2 390 Scnn1a<br>50 260<br>25 130<br>7550 Pvalb 420280 Pvalb<br>25 140<br>14822344 14824528 14827303 14829952 70424791 70506688 70532921 70593380<br>Genomic coordinate (chr. 8), + strand Genomic coordinate (chr. 17), + strand<br>e14 e15 e16 e3 e4 e5 e6 e7<br>Ncam1 Rapgef 5<br>150 Sst 84 Sst<br>100 56<br>50 28<br>90 120 CaMKII<br>60 Pvalb 80<br>30 40<br>49520210 49514523 49506592 49502130 117658278 117676333 117690860 117709346<br>Genomic coordinate (chr. 9), – strand Genomic coordinate (chr. 12), + strand<br>e18 e19 e20 e21 e22 e23 e11 e12 ae13  e13 e14<br>Camk2Scnn1a SstPvalb Vip<br>events (%)<br>Regulated splicing<br>FPKM FPKM<br>FPKM<br>FPKM<br>FPKM FPKM<br>FPKM FPKM<br>**----- End of picture text -----**<br>


**Fig. 2 | alternative splicing and alternative TSS usage drive transcript diversification in neocortical neurons. a** , Histogram representing the relative percentage of DR alternative splicing event types (log2(FC) ≥ 1, _P_ ≤ 0.01. Base mean includes all neocortical samples). The distinct pattern categories (mutually exclusive exon, cassette exon, intron retention, alternative 5′ and 3′ donor and acceptor sites, ALE and complex) are indicated. The total numbers of DR alternative splicing events are as follows: 261 for _Camk2_ , 165 for _Scnn1a_ , 85 for _Sst_ , 316 for _Pvalb_ and 373 for _Vip_ . Note that Vip interneurons show a higher number of intron retention events. Otherwise, overall, all neocortical populations show similar rates of splicing pattern types usage. **b** , Sashimi plots illustrating the read distribution and splice junctions of _Dlgap2_ and _Ncam1_ . One representative replicate for each cell population is shown. Genomic coordinates, chromosome (chr.) number, strand (+ or –) and exon (e) number are indicated underneath the plots. Coding regions are indicated as thicker boxes, while noncoding regions are indicated as thinner boxes. The alternative cassette exon 15 of _Dlgap2_ is preferentially included in CaMKIIpositive neurons, whereas it is excluded in Pvalb-positive interneurons. Conversely, _Ncam1_ shows differential usage of exon 19 or exon 23 as an ALE, even between two GABAergic populations, with Sst-positive cells preferentially using e23 compared to Pvalb-positive neurons. **c** , Pie charts indicating the relative percentage of alternative TSSs and alternative splicing of DR events (log2(FC) ≥ 1, _P_ ≤ 0.01. Base mean includes all neocortical samples) identified by the Pattern analysis (see Methods for details) in neocortical populations. The total numbers of DR events are as follows: 402 for _Camk2_ , 349 for _Scnn1a_ , 199 for _Sst_ , 557 for _Pvalb_ and 540 for _Vip_ . **d** , Example sashimi plots for alternative TSS usage in _Dlgap1_ and _Rapgef5_ . For _Dlgap1_ , transcripts preferentially start with exon 5 in Scnn1a-positive cells and with exon 3 in Pvalb-positive interneurons (note that coding region starts in exon 4). For _Rapgef5_ , Sst-positive and CaMKII-positive cells show differential usage of exon 11 or exon 13 as the first exon, with Sst preferentially including exon 13. 

in 407 genes. Overall, we did not observe a correlation of changes in splicing indices and gene expression level, which indicated that our analysis captures DR exons across a broad spectrum of transcript expression levels (Supplementary Fig. 7). In previous studies, microexons (defined as exons that are 3–27 nucleotides long) were shown to preferentially contribute to transcript diversification in the nervous system[30] . Among all exons that were DR across neuronal cell classes, we found that 3.8–5.3% were microexons. These percentages are slightly higher compared with the percentage of total microexons detected in the neocortex (2.8%; see Methods for details). Thus, differential alternative splicing across cell types is not only substantial for microexons but also for other types of splicing events. In summary, this analysis demonstrates that extensive alternative splicing regulation distinguishes major neuronal cell classes in the mouse neocortex. 

**Wide use of alternative TSSs across cortical neuron subclasses.** We quantified the frequency of distinct patterns underlying the DR splicing events in neocortical cell populations and found that they 

distributed over multiple categories (Fig. 2a; Supplementary Table 2). Usage of cassette exons was the most frequent DR alternative splicing event across cell populations (Fig. 2a,b, see _Dlgap2_ as an example). Interestingly, alternative last exons (ALEs), which can result in a modification of the 3′ untranslated regions (3′ UTR) of transcripts, represented ~20% of events (Fig. 2a,b, see _Ncam1_ as an example). This is notable considering that ALEs can impose celltype-specific protein expression as well as subcellular localization of mRNAs[10][,][31] . In addition to transcript diversification via alternative splicing, we found that across all neocortical cell classes, ~30–60% of DR transcript isoforms arose from alternative TSSs (Fig. 2c; Supplementary Table 2). This result implies that there is frequent action of cell-type-specific enhancers and promoters. An example for alternative TSS regulation is _Dlgap1_ , which encodes a major glutamatergic scaffolding protein. In neocortical Pvalb-positive cells, we identified an alternative TSS in exon 3 of _Dlgap1_ , which switches to exon 5 in the Scnn1a-positive L4 cells (Fig. 2d). This differential regulation results in transcripts that differ in the 5′ UTR and the amino-terminal amino acids (Fig. 2d, see _Rapgef5_ for an additional 

**NaTuRE NEuRoSciENcE** | VOL 22 | OCTOBER 2019 | 1709–1717 | www.nature.com/natureneuroscience 

**1711** 

ResouRce 

**NATure NeurOscieNce** 

**==> picture [510 x 314] intentionally omitted <==**

**----- Start of picture text -----**<br>
a Neocortex Hippocampus<br>L1 Sst 151 DRexons 856 DRexons<br>L2/3 SstSst CA1 SstSst<br>L4 Pvalb Vip Scnn1a s.o.<br>CaMKII 276 DRexons CA2 s.p.<br>L5<br>L6 CA3 SstSst DG<br>851 DR<br>exons<br>b Gria1 c Nrxn3 CaMKII Hc<br>459 Camk2 75<br>306 50<br>153 25<br>351 Grik4 90 Scnn1a<br>234 60<br>117 30<br>57289248 57298374 57309715 57317799 90168920 90181791 90199223 90204817<br>Genomic coordinate (chr. 11) + strand Genomic coordinate (chr. 12), + strand<br>e15 e16 e17 e18 e21 e22 e23<br>Bcan Fat1<br>42 24 Sst_Cx<br>28 Camk2 16<br>14 8<br>30 9 Sst_Hc<br>20 Grik4 6<br>10 3<br>87987531 87988817 87993105 87994332 45045031 45051073 45051488 45052256<br>Genomic coordinate (chr. 3), – strand Genomic coordinate (chr. 8), + strand<br>e7 e8 e9 e10 e11 e12 e13 e14 e25 e26 e27 e28 e29<br>253 DR<br>Grik4 exons<br>CaMKII<br>FPKM FPKM<br>FPKM FPKM<br>FPKM<br>FPKM<br>FPKM FPKM<br>**----- End of picture text -----**<br>


**Fig. 3 | alternative splicing programs distinguish closely related neuronal populations within the hippocampus and across brain regions. a** , Cartoon illustrating the schematic representation of neuronal classes in the neocortex and hippocampus. The numbers shown indicate DR exons (log2(FC) ≥ 1 and ≤ –1, _P_ ≤ 0.01) in pairwise comparisons between CaMKII-positive CA1 and Grik4-positive CA3 pyramidal neurons (253 exons from 177 genes), between CA1 or CA3 neurons versus Sst-positive hippocampal neurons (856 exons from 551 genes and 851 exons from 517 genes, respectively) and between neocortical and hippocampal Sst-positive interneurons (151 exons from 103 genes) or L4 versus CA1 pyramidal neurons (276 exons from 209 genes). Note that only exons involved in alternative splicing events are indicated. Hippocampal Sst-positive neurons show high diversity of alternative isoform expression compared to pyramidal cells. Also, closely related glutamatergic populations (CA1 versus CA3 and CA1 versus Scnn1a) exhibit highly differential exon usage. Meanwhile, Sst-positive neurons isolated from distinct anatomical brain regions (hippocampus versus neocortex) present fewer but still significant differences in alternative isoform expression. Note that this panel only displays select pairwise comparisons. Analysis for hippocampal Sst interneurons considered all Sst neurons without subregional distinction. **b** , **c** , Sashimi plots illustrating the read distribution and splice junctions of transcripts differentially spliced between CA1 and CA3 pyramidal neurons ( **b** ) or between related cell classes across distinct brain regions (Sst_ hippocampus (Hc) versus Sst_cortex (Cx), CA1 versus Scnn1a glutamatergic neurons ( **c** )). Genomic coordinates, chromosome number, strand and exon number are indicated underneath the plots. Coding regions are indicated as thicker boxes, while noncoding are indicated as thinner boxes. In **b** , CaMKIIpositive and Grik4-positive glutamatergic neurons show differential usage of the mutually exclusive exons 16 and 17 in _Gria1_ and the ALEs 8 and 14 in _Bcan_ . In **c** , _Nrxn3_ shows a differential rate of inclusion of cassette exon 22 in the hippocampal CA1 versus cortical Scnn1a-positive pyramidal neurons. Neocortical Sst-positive interneurons show preferential inclusion of cassette exons 26, 27 and 28 in _Fat1_ , while hippocampal Sst-positive cells exclude them. 

example). When comparing the segregation of differential TSSs and ALEs, we found that either of these types of events efficiently segregated neocortical excitatory and inhibitory cell classes, including MGE- and CGE-derived interneurons (Supplementary Fig. 8a and b, respectively; the exon numbers involved are indicated in the figure legend). Thus, our analysis demonstrates that both alternative splicing and alternative TSSs are major drivers of neuronal-celltype-specific transcript isoform expression in the mouse forebrain. 

**Divergent alternative splicing programs across closely related cells in different anatomical positions.** Hippocampal CA1 and CA3 pyramidal neurons exhibit certain unique functional properties and overall similar transcriptomes[32] . Thus, we explored whether there are differential splicing programs that are specific for these closely related glutamatergic cell classes. We identified hundreds of differentially expressed transcript isoforms arising from different 

patterns of alternative splicing, as well as alternative TSSs between CA1 and CA3 cell preparations (253 DR exons, log2(FC) ≥ 1 or ≤ −1, _P_ ≤ 0.01; Fig. 3a, Supplementary Fig. 9, Supplementary Table 3). These include key isoforms with well-characterized functional properties, such as the mutually exclusive exons that regulate flip/flop variants of the _Gria1_ AMPAR subunit[33] or ALEs in _BCAN_ , which control the expression of a secreted isoform of the protein Brevican implicated in neuronal adhesion[34] (Fig. 3b). Similarly, cortical L4 excitatory neurons and hippocampal CA1 pyramidal neurons exhibited 276 DR exons (Fig. 3a) and transcript isoforms derived from multiple patterns of alternative splicing (Fig. 3c, with _Nrxn3_ as an example; see also Supplementary Fig. 9 and Supplementary Table 4). These comparisons highlight the vastly divergent transcript isoform content between different classes of glutamatergic neurons, including closely related pyramidal cells from hippocampal subfields. By comparison, splicing programs were much more similar 

**NaTuRE NEuRoSciENcE** | VOL 22 | OCTOBER 2019 | 1709–1717 | www.nature.com/natureneuroscience 

**1712** 

ResouRce 

**NATure NeurOscieNce** 

between hippocampal versus neocortical Sst-positive interneurons (only 151 highly DR exons; see Fig. 3a,c for cassette exon regulation in _Fat1_ as an example, and Supplementary Fig. 9 and Supplementary Tables 4 and 5 for an overview of differentially expressed genes and alternatively regulated splicing events). In summary, we conclude that alternative splicing plays a major role in diversifying molecular repertoires at the level of neuronal subclasses and cell types within and across anatomical positions. 

**Identification of neuronal-subclass-specific splicing factors in neocortical and hippocampal cells.** Most neuronal RBPs studied thus far are pan-neuronally expressed. Given the extensive differential alternative transcript regulation in neuronal subclasses, we sought to identify RBPs that might regulate alternative splicing in a cell-type-specific manner. We generated a hand-curated list of 57 bona fide splicing regulators based on databases and previous publications and evaluated their expression across neuronal populations (Supplementary Table 6). As expected, several splicing factor transcripts exhibited broad expression, with little difference across neocortical and hippocampal cell classes (for example, _Hnrnpa2b1_ , _Hnrnpl_ and _Srrm1_ ; Fig. 4a, Supplementary Table 6). By contrast, other splicing factors showed highly selective expression, with some segregating between glutamatergic and GABAergic neuron groups and others highly enriched in certain neuron classes (Fig. 4a). For example, the _Rbm20_ transcript is preferentially expressed in Pvalb interneurons, while _Ptbp1_ is preferentially expressed in Vip interneurons and _Rbfox3_ (also called _NeuN_ ) is preferentially expressed in glutamatergic cells (Fig. 4a; Supplementary Table 6). Fluorescence in situ hybridizations for select RBPs confirmed the differential expression patterns extracted from RiboTRAP sequencing data (Supplementary Fig. 10; see Supplementary Table 6 for statistical analyses). To investigate whether some of the differentially expressed splicing factors represent candidates that drive cell-typespecific alternative splicing choices, we employed splice reporter assays in neuroblastoma 2A (N2A) cells (see Methods for details). We generated reporter constructs for exons that we found to be differentially included across neocortical neurons (alternative cassette exons in the neurotransmitter receptor-encoding transcripts _Gabrg2_ and _Grin1_ , and the voltage-gated potassium channel-encoding transcript _Kcnq2_ ; Fig. 4b). Co-expression in N2A cells of several RBPs (for example, hnRNP A1, hnRNP H1 and Ptbp3) did not shift splicing patterns in vitro. Conversely, co-expression of Ptbp1 (which is preferentially expressed in Vip interneurons; Fig. 4a,d) shifted the splicing of _Gabrg2_ and _Kcnq2_ reporters to the pattern observed for 

endogenous mRNAs in Vip interneurons (Fig. 4c). Similarly, Rbfox3 shifted the _Grin1_ reporter splicing to the pattern enriched in Scnn1a cells (which express high levels of _Rbfox3_ ) (Fig. 4c,d). Thus, these differentially expressed splicing regulators represent possible candidates for the modulation of the respective splicing events in vivo. In summary, this analysis identified candidate neuronal cell-class-specific splicing regulators for the differential regulation of transcripts. 

**Alternative splicing programs are highly dedicated to controlling synaptic interactions and neuronal architecture.** To probe which cellular properties are regulated by alternative splicing, we assessed the enrichment of Gene Ontology (GO) terms for transcripts regulated across all neocortical cell classes, hippocampal comparisons and across brain regions. Given that alternative first exons result from transcriptional regulation, we excluded them from this analysis. Remarkably, the differential alternative splicing regulation almost exclusively targeted transcripts that encode synaptic proteins and intrinsic neuronal properties. Enrichment of the top GO terms significant for genes that are DR by splicing was 2–4-fold higher compared with genes that were differentially expressed (Fig. 5a; see Supplementary Fig. 11a,b for enriched categories of differentially expressed genes and Supplementary Table 7 for all GO terms). Note that the enrichment of genes that encode synaptic proteins was not simply a consequence of such genes containing larger numbers of exons (Supplementary Fig. 11c). Specifically, the enriched GO terms map onto the following five key categories, which fundamentally shape synapse function and intrinsic neuronal properties: adhesion complexes (for example, _Cntn4_ , _Cntnap2_ , _Ncam1_ , _Nlgn1_ , _Nrxn3_ , _Nfasc_ , _Ptprs_ and _Robo2_ ) implicated in the formation and specification of neuronal synapses[35][–][37] ; voltage-gated calcium channels (for example, _Cacnb2_ , _Cacnab4_ , _Cacna1g_ and _Cacna1d_ ); presynaptic release machinery (for example, _Rims_ , _Synj1_ , _Stxbp1_ , _Syt17_ and _Unc13b_ ); postsynaptic neurotransmitter receptor complexes (for example, _Grm1_ , _Grm5_ , _Gria1_ , _Gria2_ and _Shisa9_ ); and associated scaffolding proteins (for example, _Camk2_ , _Dlgap1_ , _Rapgef4_ , _Shank3_ and _Tiam1_ ) (Fig. 5b). All of these genes encode key regulators of synaptic function and plasticity. Three further categories that were highly targeted by cell-type-specific alternative splicing are potassium channels, motor proteins and regulators of cytoskeletal rearrangements, all of which are elements that are central for the control of intrinsic neuronal properties (Fig. 5c). In particular, potassium channels are key determinants of neuronal excitability at the level of after-hyperpolarization following action potential firing ( _Kcnn2_ ), at the level of M-currents ( _Kcnq2_ ) or through calcium-dependent 

**Fig. 4 | Differential splicing factors expression for cell-class-specific splicing programs in mature neurons. a** , Gene expression heatmap of a hand-curated list of splicing factors in neocortical and hippocampal neuron classes. Subgroups of splicing factors with highly significant or modest changes in gene expression across cell populations can be identified. Overall, expression rates of splicing factors across forebrain neuron populations can segregate cells according to their neurotransmitter phenotype and their developmental origin (glutamatergic versus GABAergic, MGE-derived versus CGE-derived). For the complete list of enrichments and significance values for splicing factors across neocortical and hippocampal neurons, see Supplementary Table 6. **b** , Cartoon illustrating the design of splicing reporters for _Gabrg2_ , _Grin1_ and _Kcnq2_ (see Methods for details). **c** , RT–PCR for splicing reporters overexpressed in HEK293T cells, N2A cells and cultured cortical neurons, or in combination with overexpression of several splicing factors (indicated on the top of the gel) in N2A cells. Right: schematic representations of reporter exons amplified and cell types in which a given splicing pattern is enriched are indicated. For each sample, three PCR reactions were performed and band intensity was quantified. Representative images are shown. The histograms represent the percentage of inclusion (brown) or exclusion (light and dark gray) band intensity relative to the sum intensity of all bands. _n_ = 2–3 RT–PCR assays; single data points and s.e.m. are indicated. Circles represent the quantification of exclusion values for all reporters, while triangles, only for _Kcnq2_ , represent the quantification of the alternative acceptor (Alt. acc.) e14 (band (a) represents _Kcnq2_ isoform excluding e13; band (b) additionally presents the usage of the alternative acceptor site on e14). Uppermost histogram: expression of the _Gabrg2_ splicing reporter leads to differential exon inclusion in non-neuronal (HEK293T, excluding e9) versus neuronal (N2A or cortical neurons, 50% excluding e9) cells. Co-expression of Ptbp1 and, to lower extents, Ptbp2 and Slm1 (also known as Khdrbs2; enriched in Vip) lead to higher exclusion rates, a pattern significantly enriched in Vip neurons. Co-expression of Rbfox1, Rbfox2 and Rbfox3 slightly reduces exon exclusion rates, which is consistent with the splicing pattern observed in purifications of Scnn1a. Middle histogram: similar effects of the same splicing factors can be observed for the splicing pattern of exon 4 of _Grin1_ . Note that the amplification of _Grin1_ isoform including e4 generates a doublet band. Lower histogram: exon 13 of _Kcnq2_ splice reporter is preferentially included in N2A cells. Addition of Ptbp1 and Ptbp2 induces the additional alternative acceptor site usage found in Vip neurons. Overall, these experiments indicate a correlation between splicing factor expression and alternative isoform usage. **d** , Highest or lowest expression levels in different cortical populations for Ptbp1, Rbfox1, Rbfox3 and Slm1 are indicated by arrows. 

**NaTuRE NEuRoSciENcE** | VOL 22 | OCTOBER 2019 | 1709–1717 | www.nature.com/natureneuroscience 

**1713** 

ResouRce 

**NATure NeurOscieNce** 

regulation of A-currents ( _Kcnip1_ and _Kcnip4_ )[38] . Thus, neuronalcell-type-specific alternative splicing programs specifically encode intrinsic neuronal properties and synapse specification. 

## **Discussion** 

Previous studies have highlighted an expansion of splicing complexity across vertebrate species, with a particular increase in alternative 

**==> picture [5 x 5] intentionally omitted <==**

**----- Start of picture text -----**<br>
a<br>**----- End of picture text -----**<br>


**==> picture [412 x 602] intentionally omitted <==**

**----- Start of picture text -----**<br>
Hnrnpa2b1<br>Hnrnpm<br>Rbm6<br>U2af2<br>Sf1<br>Hnrnpu<br>Sfpq<br>Srsf4<br>Rbfox3<br>Celf1<br>Rbm5<br>Tia1<br>Ptbp3<br>Celf3<br>Celf5<br>Rbm10<br>Hnrnpl<br>Srsf9<br>Khdrbs3<br>Rbm4<br>Hnrnpf<br>Celf2<br>Hnrnpll<br>Cd2bp2<br>Rbfox1<br>Mbnl2<br>Celf4<br>Rbfox2<br>Ptbp2<br>Hnrnpc<br>Hnrnph1<br>Srsf6<br>Tra2a<br>3 Srsf7Tra2b<br>2 Khdrbs1Hnrnpa1<br>Rbmx<br>1 Srsf2Khdrbs2<br>Srsf1<br>0 Srsf3Srsf10<br>Nova2<br>–1 Rbm17Srsf12<br>–2 Elavl2Qk<br>Mbnl1<br>–3 Srrm2Tial1<br>Srrm1<br>Srsf5<br>Ptbp1<br>Nova1<br>Srrm4<br>Rbm20<br>Grik4 Camk2 _Hc Camk2 Scnn1a Sst Sst _Hc Pvalb Vip<br>MGE CGE<br>Glutamatergic<br>GABAergic<br>b<br>Gabrg2 RFP e8 e9 e10<br>Grin1 RFP e3 e4 e5<br>Kcnq2 RFP e12 e13 e14<br>c N2A d<br>Vip<br>Ptbp1<br>Pvalb<br>Gabrg2 e8 e9 e10 Scnn1a, Sst, PV<br>reporter e8 e10 CaMKII, Vip Rbfox3 Scnn1a<br>Pvalb<br>100 Including e9 (%) Scnn1a<br>Rbfox1<br>50 Excluding e9 (%) Vip<br>0 Vip<br>Slm1<br>Pvalb<br>Grin1 e3 e4 e5 Scnn1a, Sst, Pvalb<br>reporter e3 e5 CaMKII, Vip<br>100 Including e4 (%)<br>Excluding e4 (%)<br>50<br>0<br>Kcnq2 e12 e13 e14 CaMKII, Scnn1a<br>reporter e12 e14 (a) Sst, Pvalb<br>e12 e14 (b) Vip<br>100 Including e13 (%)<br>Excluding e13 (%) (a)<br>50<br>Alt. acc. e14 (%) (b)<br>0<br>HEK293TN2A hnRNP A1hnRNP H1Ptpb1 Ptpb2 Ptpb3 Rbfox1 Rbfox2 Rbfox3 Slm1 Corticalneurons<br>−score<br>Z<br>Row<br>Percentage<br>Percentage<br>Percentage<br>**----- End of picture text -----**<br>


**NaTuRE NEuRoSciENcE** | VOL 22 | OCTOBER 2019 | 1709–1717 | www.nature.com/natureneuroscience 

**1714** 

ResouRce 

**NATure NeurOscieNce** 

**==> picture [510 x 273] intentionally omitted <==**

**----- Start of picture text -----**<br>
a Neocortex Hippocampus Accross brain regions<br>Dendrite membrane 8 Excitatory synapse 5<br>Potassium channel complexPresynaptic membraneGlutamatergic synapseIon channel complexGABAergic synapseExcitatory synapseContractile fiberSarcomereMain axon 6 Basolateral plasma membraneActin-based cell projectionLeading edge membraneNeuromuscular junctionIon channel complexExtracellular matrixTerminal boutonContractile fiberDendritic spineSarcomere 86 Cluster of actin-based cell projectionsPresynaptic active zoneIon channel complexPhagocytic vesicleDendritic spine 43<br>Postsynaptic densityGrowth cone Glutamatergic synapsePostsynaptic density Presynaptic membrane<br>Cell cortexRuffle 4 Growth coneAxon Cell junction<br>Cell projection membranePostsynapse Potassium channel complexPostsynapse 4 Glutamatergic synapse 2<br>Actin cytoskeletonReceptor complexDendritic treeCell junctionPresynapsePerikaryonSynapseAxon 2 Cortical cytoskeletonGABAergic synapseCytoplasmic regionSecretory vesicleDendritic treeKinetochorePresynapseCell bodySynapse 2 Plasma membrane partPostsynaptic densityActin cytoskeletonMembrane raft 10<br>Nuclear speck Lamellipodium<br>Apical part of cell 0 Plasma membrane 0<br>Expression Splicing<br>Expression Splicing Expression Splicing<br>b c<br>Vesicle release machinery Presynapse Presynaptic calcium channels<br>Cadps2, Rims1,Slc30a, Snap25, Cacna1d, Cacnb2, Cacnab3,<br>Snap91, Stxbp1, Stx4a, Synj1, Cacnab4 Cytoskeleton<br>Syt17, Unc13b   Ablim1, Ablim2, Actn4, Add1,<br>Cdc42bpa,  Dcdc2a, Eps8,<br>Kptn, Macf1, Map2, Mapk8,<br>Adhesion molecules Nf2, Ptk2, Sept8<br>Cntn4, Ctnna2, Itga3, Ncam1, Potassium channels<br>Nlgn1, Nrxn1, Nrxn3, Nfasc,<br>Ptprd, Ptprs, Ptprz1, Robo2   Kcnc2, Kcnc3, Kcnip1,<br>Kcnip4, Kcnn2, Kcnq2<br>Neurotransmitter receptor<br>Scaffolding and signaling complexes complexes  Motors<br>Camk2, Ctnna2, Dlgap1, Dlgap2, Gria1, Gria2, Grm1, Grm5, Dnah9, Dync1i2, Myh14,<br>Dlgap4,Rapgef4, Shank3, Tiam1  Postsynapse Grin1,Gabrg2, Shisa9  Myl6, Myo1b, Myo18a<br> Cx  Cx  Cx  Cx<br>Camk2Scnn1a SstPvalb VipCamk2Scnn1a SstPvalb Vip Camk2  vs  Grik4Grik4  vs  Sst Sst  vs  Camk2Camk2  vs  Grik4Grik4  vs  SstSst  vs  Camk2 Camk2  Hc vs  Scnn1aSstCamk2  Hc vs  Sst  Hc vs  Scnn1aSst  Hc vs  Sst<br>Fold enrichment<br>Fold enrichment Fold enrichment<br>**----- End of picture text -----**<br>


**Fig. 5 | alternative splicing programs are highly dedicated to the control of synaptic interactions and neuronal architecture. a** , Heatmap representing the fold-enrichment of GO terms for transcripts regulated at the gene expression level or by alternative splicing identified by the Panther classification system (see Methods for details). Terms listed were selected based on the splicing analysis and had to be significant in at least one neocortical population, hippocampal comparison or comparison across brain regions. Corresponding values from analysis of differentially expressed genes are included on the left. Fields for the statistically significant enrichments (Fisher’s exact test with Benjamini–Hochberg FDR correction, _P_ ≤ 0.05) are highlighted by bold outlines. Overall, transcripts undergoing differential alternative splicing show higher fold-enrichments compared to differentially expressed genes. Splicing-dependent transcript isoforms in Vip interneurons present lower fold-enrichment, whereas Scnn1a and Pvalb exhibit higher fold-enrichment of GO categories. See Supplementary Table 7 for the raw output from the GO analysis. **b** , Cartoon illustrating the main categories of genes whose alternative splicing is DR between cell populations (log2(FC) ≥ 1 and ≤ –1, _P_ ≤ 0.01). Among the most enriched categories, we found genes encoding presynaptic proteins modulating calcium influx or vesicle fusion, presynaptic and postsynaptic adhesion molecules and postsynaptic scaffolding molecules. **c** , Cartoon illustrating examples of differentially expressed transcript isoforms encoding proteins that modulate intrinsic properties of neurons (for example, potassium channels, proteins involved in cytoskeletal remodeling and cellular transport along neurites). 

exon usage in the brain[4] . This increase in alternative splicing may relate to neuronal cell types and functions in multiple ways. Singlegene studies have illustrated stochastic splice isoform choices at the single-cell level[39][,][40] , but also reproducible splicing patterns linked to cell types[16][,][20][,][41][–][44] . Here, we demonstrated that complex alternative splicing programs define subclasses of cortical and hippocampal neuron types. Thus, the selection of cell-type-specific transcript variants is not an exceptional feature for individual protein families but a fundamental program of highly differentiated cell types in a complex organism. During embryonic development, the lineage decisions for interneuron and pyramidal cell differentiation are mainly driven by transcription factor codes[45][,][46] . We propose that cell-type-specific expression of RBPs imposes splicing-dependent regulation for the terminal differentiation of these neuron classes. Consistent with this notion, several of the candidate splicing specificity factors that we mapped here are already detected in interneurons at embryonic stages of development[46][,][47] . 

The RiboTrap approach used in our study facilitates the interrogation of splice isoforms with excellent coverage across the entire transcript. Low-level background contamination for some cell classes may influence detected splicing differences, particularly for widely expressed non-neuronal genes. However, the RiboTrap approach benefits from deep coverage of splice junctions and rare transcript isoforms that go undetected or cannot reliably be 

quantified from single-cell sequencing data. Moreover, mapping ribosome-associated mRNAs focuses the analysis on transcript isoforms that are recruited by the translational machinery. 

An unexpected finding in our study was the highly divergent usage of alternative TSSs across neuronal populations. This suggests prominent roles for cell-type-specific enhancers and promoters in generating transcript isoforms. We propose that this complex transcript regulation evolved not only to modify protein isoforms but also to afford unique spatiotemporal modulation of neuronal gene expression. Complex alternative splicing programs control diverse biological processes from chromatin and RNA regulators to ion homeostasis and mitochondrial function. Considering this broad range of splicing-regulated processes, it is remarkable that the neuronal-cell-type-specific splicing programs are selectively geared to the control of synaptic and intrinsic neuronal properties. Splice isoforms of neuronal receptors, ion channels, synaptic adhesion and scaffolding proteins exhibit fundamentally divergent functions[19][,][48] , and significant disruptions to splicing have been linked to neurodevelopmental disorders[30] . In humans, more than 90% of gene products are modified by alternative splicing. A major impediment to exploring the functional relevance of transcript isoforms in neuronal wiring has been the lack of knowledge of how splice isoforms are arrayed over neuronal cell types. Our comprehensive genome-wide analysis uncovers hundreds of cell-class-specific transcript isoforms 

**NaTuRE NEuRoSciENcE** | VOL 22 | OCTOBER 2019 | 1709–1717 | www.nature.com/natureneuroscience 

**1715** 

ResouRce 

**NATure NeurOscieNce** 

that encode key regulators of synaptic function and intrinsic neuronal properties. To maximize the accessibility of this large dataset and to simplify the identification of differentially expressed transcript isoforms, we have established a web-based SpliceCode database where users can retrieve differential isoform expression data for any gene of interest (https://scheiffele-splice.scicore.unibas.ch). In the future, targeted manipulation of cell-type-specific splicing events may open the door for a new class of therapeutic interventions in disease states. 

## **online content** 

Any methods, additional references, Nature Research reporting summaries, source data, statements of code and data availability and associated accession codes are available at https://doi.org/10.1038/ s41593-019-0465-5. 

Received: 15 November 2018; Accepted: 9 July 2019; Published online: 26 August 2019 

## **References** 

1. Ramon y Cajal, S. _Histology of the Nervous System of Man and Vertebrates_ (Oxford Univ. Press, 1995). 

2. Kepecs, A. & Fishell, G. Interneuron cell types are fit to function. _Nature_ **505** , 318–326 (2014). 

3. Zeng, H. & Sanes, J. R. Neuronal cell-type classification: challenges, 

   - opportunities and the path forward. _Nat. Rev. Neurosci._ **18** , 530–546 (2017). 

4. Barbosa-Morais, N. L., Irimia, M., Pan, Q. & Blencowe, B. J. The evolutionary landscape of alternative splicing in vertebrate species. _Science_ **338** , 1587–1594 (2012). 

5. Tapial, J. et al. An atlas of alternative splicing profiles and functional 

   - associations reveals new regulatory programs and genes that simultaneously express multiple major isoforms. _Genome Res._ **27** , 1759–1768 (2017). 

6. Aoto, J., Martinelli, D. C., Malenka, R. C., Tabuchi, K. & Südhof, T. C. Presynaptic neurexin-3 alternative splicing trans-synaptically controls 

   - postsynaptic AMPA receptor trafficking. _Cell_ **154** , 75–88 (2013). 

7. Traunmüller, L., Gomez, A. M., Nguyen, T.-M. & Scheiffele, P. Control of neuronal synapse specification by highly dedicated alternative splicing program. _Science_ **352** , 982–986 (2016). 

8. Beffert, U. et al. Modulation of synaptic plasticity and memory by Reelin involves differential splicing of the lipoprotein receptor Apoer2. _Neuron_ **47** , 567–579 (2005). 

9. Yap, K., Xiao, Y., Friedman, B. A., Je, H. S. & Makeyev, E. V. Polarizing the neuron through sustained co-expression of alternatively spliced isoforms. _Cell Rep._ **15** , 1316–1328 (2016). 

10. Taliaferro, J. M. et al. Distal alternative last exons localize mRNAs to neural projections. _Mol. Cell_ **61** , 821–833 (2016). 

11. Calarco, J. A. et al. Regulation of vertebrate nervous system alternative splicing and development by an SR-related protein. _Cell_ **138** , 898–910 (2009). 

12. Wang, E. T. et al. Transcriptome-wide regulation of pre-mRNA splicing and mRNA localization by muscleblind proteins. _Cell_ **150** , 710–724 (2012). 

13. Quesnel-Vallieres, M. et al. Misregulation of an activity-dependent splicing network as a common mechanism underlying autism spectrum disorders. _Mol. Cell_ **64** , 1023–1034 (2016). 

14. Vuong, C. K. et al. Rbfox1 regulates synaptic transmission through the inhibitory neuron-specific vSNARE Vamp1. _Neuron_ **98** , 127–141.e7 (2018). 

15. Lee, J. A. et al. Cytoplasmic Rbfox1 regulates the expression of synaptic and autism-related genes. _Neuron_ **89** , 113–128 (2016). 

16. Wamsley, B. et al. Rbfox1 mediates cell-type-specific splicing in cortical interneurons. _Neuron_ **100** , 846–859.e7 (2018). 

17. Zheng, S. & Black, D. L. Alternative pre-mRNA splicing in neurons: growing up and extending its reach. _Trends Genet._ **29** , 442–448 (2013). 

18. Darnell, R. B. RNA protein interaction in neurons. _Annu. Rev. Neurosci._ **36** , 243–270 (2013). 

19. Furlanis, E. & Scheiffele, P. Regulation of neuronal differentiation, function, and plasticity by alternative splicing. _Annu. Rev. Cell Dev. Biol._ **34** , 451–469 (2018). 

20. Saito, Y. et al. Differential NOVA2-mediated splicing in excitatory and inhibitory neurons regulates cortical development and cerebellar function. _Neuron_ **101** , 707–720.e5 (2019). 

21. Zhang, Y. et al. An RNA-sequencing transcriptome and splicing database of glia, neurons, and vascular cells of the cerebral cortex. _J. Neurosci._ **34** , 11929–11947 (2014). 

22. Weyn-Vanhentenryck, S. M. et al. Precise temporal regulation of alternative splicing during neural development. _Nat. Commun._ **9** , 2189 (2018). 

23. Zhang, X. et al. Cell-type-specific alternative splicing governs cell fate in the developing cerebral cortex. _Cell_ **166** , 1147–1162.e15 (2016). 

24. Zhang, M. et al. Axonogenesis is coordinated by neuron-specific alternative splicing programming and splicing regulator PTBP2. _Neuron_ **101** , 690–706. e10 (2019). 

25. Tress, M. L., Abascal, F. & Valencia, A. Alternative splicing may not be the key to proteome complexity. _Trends Biochem. Sci._ **42** , 98–110 (2017). 

26. Weatheritt, R. J., Sterne-Weiler, T. & Blencowe, B. J. The ribosomeengaged landscape of alternative splicing. _Nat. Struct. Mol. Biol._ **23** , 1117–1123 (2016). 

27. de la Grange, P., Dutertre, M., Correa, M. & Auboeuf, D. A new advance in alternative splicing databases: from catalogue to detailed analysis of regulation of expression and function of human alternative splicing variants. _BMC Bioinformatics_ **8** , 180 (2007). 

28. Pal, S. et al. Alternative transcription exceeds alternative splicing in generating the transcriptome diversity of cerebellar development. _Genome Res._ **21** , 1260–1272 (2011). 

29. Reyes, A. & Huber, W. Alternative start and termination sites of transcription drive most transcript isoform differences across human tissues. _Nucleic Acids Res._ **46** , 582–592 (2018). 

30. Irimia, M. et al. A highly conserved program of neuronal microexons is misregulated in autistic brains. _Cell_ **159** , 1511–1523 (2014). 

31. Tushev, G. et al. Alternative 3’ UTRs modify the localization, regulatory potential, stability, and plasticity of mRNAs in neuronal compartments. _Neuron_ **98** , 495–511.e6 (2018). 

32. Cembrowski, M. S. et al. Spatial gene-expression gradients underlie prominent heterogeneity of CA1 pyramidal neurons. _Neuron_ **89** , 351–368 (2016). 

33. Sommer, B. et al. Flip and flop: a cell-specific functional switch in glutamateoperated channels of the CNS. _Science_ **249** , 1580–1585 (1990). 

34. Brakebusch, C. et al. Brevican-deficient mice display impaired hippocampal CA1 long-term potentiation but show no obvious deficits in learning and memory. _Mol. Cell. Biol._ **22** , 7417–7427 (2002). 

35. Shen, K. & Scheiffele, P. Genetics and cell biology of building specific synaptic connectivity. _Annu. Rev. Neurosci._ **33** , 473–507 (2010). 

36. Takahashi, H. & Craig, A. M. Protein tyrosine phosphatases PTPdelta, PTPsigma, and LAR: presynaptic hubs for synapse organization. _Trends Neurosci._ **36** , 522–534 (2013). 

37. De Wit, J. & Ghosh, A. Specification of synaptic connectivity by cell surface interactions. _Nat. Rev. Neurosci._ **17** , 22–35 (2016). 

38. Coetzee, W. A. et al. Molecular diversity of K[+] channels. _Ann. NY Acad. Sci._ **868** , 233–285 (1999). 

39. Miura, S. K., Martins, A., Zhang, K. X., Graveley, B. R. & Zipursky, S. L. Probabilistic splicing of Dscam1 establishes identity at the level of single neurons. _Cell_ **155** , 1166–1177 (2013). 

40. Kise, Y. & Schmucker, D. Role of self-avoidance in neuronal wiring. _Curr. Opin. Neurobiol._ **23** , 983–989 (2013). 

41. Iijima, T., Iijima, Y., Witte, H. & Scheiffele, P. Neuronal cell type-specific alternative splicing is regulated by the KH domain protein SLM1. _J. Cell Biol._ **204** , 331–342 (2014). 

42. Nguyen, T. M. et al. An alternative splicing switch shapes neurexin repertoires in principal neurons versus interneurons in the mouse hippocampus. _eLife_ **5** , e22757 (2016). 

43. Schreiner, D. et al. Targeted combinatorial alternative splicing generates brain region-specific repertoires of neurexins. _Neuron_ **84** , 386–398 (2014). 

44. Fuccillo, M. V. et al. Single-cell mRNA profiling reveals cell-type-specific expression of neurexin isoforms. _Neuron_ **87** , 326–340 (2015). 

45. Mayer, C. et al. Developmental diversification of cortical inhibitory interneurons. _Nature_ **555** , 457–462 (2018). 

46. Mi, D. et al. Early emergence of cortical interneuron diversity in the mouse embryo. _Science_ **360** , 81–85 (2018). 

47. Lim, L. et al. Optimization of interneuron function by direct coupling of cell migration and axonal targeting. _Nat. Neurosci._ **21** , 920–931 (2018). 

48. Vuong, C. K., Black, D. L. & Zheng, S. The neurogenetics of alternative splicing. _Nat. Rev. Neurosci._ **17** , 265–281 (2016). 

## **acknowledgements** 

The authors are grateful to F. Doetsch, O. Mauger and L. Xiao for constructive comments on the manuscript, and to members of the Scheiffele Lab for discussions, in particular to T. M. Nguyen for setting up the protocol for RiboTRAP purifications and C. Bornmann for expert help with fluorescence in situ hybridizations. They are grateful to S. Hrvatin and M. E. Greenberg for sharing detailed data from single-cell sequencing studies for comparison with our dataset, and to B. Rico for sharing data at an early stage of this project. They thank P. de la Grange, N. Robil and A. Jolly at Genosplice for help with analyses, and F. Ambrosetti for occasional support with coding. Part of the calculations were performed at the sciCORE (http://scicore.unibas.ch/) scientific computing center at the University of Basel, with support by the SIB (Swiss Institute of Bioinformatics). 

**NaTuRE NEuRoSciENcE** | VOL 22 | OCTOBER 2019 | 1709–1717 | www.nature.com/natureneuroscience 

**1716** 

ResouRce 

## **NATure NeurOscieNce** 

Sequencing and library preparations were performed with support from the Life Science Training Facility and the Quantitative Genomics Facility Basel. L.T. was supported by a Fellowship from the Boehringer Ingelheim PhD Fonds and the Doris Dietschy Stiftung. This work was supported by funds to P.S. from the Swiss National Science Foundation, a European Research Council Advanced Grant (SPLICECODE), and the Kanton Basel-Stadt. 

## **author contributions** 

This work was jointly conceived by E.F., L.T. and P.S. All wet lab procedures were performed by E.F. and L.T., and data analyses were conducted by E.F., L.T. and G.F. Website design was performed by G.F., and the manuscript was jointly written by E.F., L.T. and P.S., with editing provided by G.F. 

## **competing interests** 

The authors declare no competing interests. 

## **additional information** 

**Supplementary information** is available for this paper at https://doi.org/10.1038/ s41593-019-0465-5. 

**Reprints and permissions information** is available at www.nature.com/reprints. **Correspondence and requests for materials** should be addressed to P.S. 

**Publisher’s note:** Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations. 

© The Author(s), under exclusive licence to Springer Nature America, Inc. 2019 

**NaTuRE NEuRoSciENcE** | VOL 22 | OCTOBER 2019 | 1709–1717 | www.nature.com/natureneuroscience 

**1717** 

ResouRce 

**NATure NeurOscieNce** 

## **Methods** 

**Mice.** All procedures involving animals were approved by and performed in accordance with the guidelines of the Kantonales Veterinäramt Basel-Stadt. Male and female mice were used in this study. 

_Rpl22-HA_ (RiboTag) mice[49] , _Pvalb-cre_ mice[50] , _Sst-cre_ mice[51] , _Camk2-cre_ mice[52] , _Grik4-cre_ mice[53] , _Vip-cre_ mice[51] and _Scnn1a-cre_ mice[54] were obtained from Jackson Laboratories (Jax stock numbers: 011029, 017320, 013044, 005359, 006474, 031628 and 009613, respectively). All lines were maintained on a C57BL6/J background. The specificity of cre-lines for recombination of the _Rpl22_ allele was confirmed by immunohistochemistry and matched previous reports in the literature. 

## **Immunohistochemistry and imaging.** Animals (males and females) 

from postnatal days 25–42 were transcardially perfused with fixative (4% paraformaldehyde in 100 mM phosphate buffer, pH 7.4). The brains were postfixed overnight in the same fixative at 4 °C. Coronal brain slices were cut between Bregma –1.43 and –2.15 (including the somatosensory cortex and the dorsal hippocampus) at 50 µm with a vibratome (Leica Microsystems VT1000). For immunohistochemistry, brain sections were kept in PBS before incubation for 1 h with blocking solution containing 0.05% Triton X-100 and 10% normal donkey serum. Slices were incubated with primary antibodies in blocking solution at 4 °C overnight and washed three times in PBS containing 0.05% Triton X-100, followed by incubation for 2 h at room temperature with a secondary antibody. Sections were washed three times in PBS before mounting onto microscope slides with Fluoromount-G (SouthernBiotech, 0100–01). The primary antibody used in this study was rat anti-HA (Roche, 11867431001; 1:1,000). The secondary antibody used was donkey anti-rat IgG-Cy3 (Jackson ImmunoResearch, 712–165–153; 1:1,000). Hoechst dye was co-applied with the primary antibody at a final concentration of 0.5 µg ml[–1] . Images for assessing the Rpl22-HA expression were acquired at room temperature on a Slidescanner AxioScan.Z1 (Zeiss) using a ×10 objective. Stacks of 24 µm in width (4-µm interval) were acquired and were then processed by doing maximum projection. Images were assembled using the software Fiji and Illustrator. 

**RNA isolation by RiboTRAP pull-downs.** For RiboTag purifications, a previously published procedure[55] for affinity purification of polysomes was modified as follows: neoortices and hippocampi from mice between postnatal days 25 and 28 (males and females) were dissected in ice-cold PBS. For _Camk2-cre_ and _Grik4-cre_ mice, given the later onset of cre-recombinase expression, hippocampi between postnatal days 39 and 42 were used. Moreover, control samples from animals negative for either Rpl22 or cre-recombinase were used to ensure specificity of the pull-down. For interneuron pull-downs, four hippocampi or cortical hemispheres (two animals per condition) were lysed in 1 ml or 14 ml (1:20 weight per volume), respectively, of homogenization buffer containing 100 mM KCl, 50 mM Tris-HCl pH 7.4, 12 mM MgCl2, 100 µg ml[–1] cycloheximide (Sigma-Aldrich), 1 mg ml[–1] heparin (Sigma-Aldrich), 1× complete mini, EDTA-free protease inhibitor cocktail (Roche), 200 units per ml RNasin plus inhibitor (Promega) and 1 mM dithiothreitol (DTT; Sigma-Aldrich). Excitatory neuron pull-downs were performed on single animals, and hippocampi or neocortices were homogenized in 0.5 ml or 7 ml, respectively, of homogenization buffer. The lysate was centrifuged at 2,000 × _g_ for 10 min. Igepal-CA630 (Sigma-Aldrich) was then added to the supernatant to a final concentration of 1%. After 5 min of incubation on ice, the lysate was centrifuged at 12,000 × _g_ for 10 min. Before incubation with beads, 1% of the supernatant was taken (input) and resuspended in 350 µl of RLT plus buffer from a RNeasy Plus Micro kit (Qiagen, 74034) supplemented with 2-mercaptoethanol (Sigma-Aldrich) as suggested by the manufacturer’s instructions. Anti-HA-coupled magnetic beads (Pierce, 88837) were added to the supernatant: 140 µl of beads for all neocortical samples, 20 µl for CaMKII-cre and Grik4-cre hippocampal samples, and 15 µl for Sst-cre hippocampal samples. Incubation was performed under gentle rotation at 4 °C for 3–4 h. After incubation, beads were quickly washed 3–4 times in washing buffer containing 300 mM KCl, 1% Igepal-CA630 (SigmaAldrich), 50 mM Tris-HCl pH 7,4, 12 mM MgCl2, 100 µg ml[–1] cycloheximide (Sigma-Aldrich) and 1 mM DTT (Sigma-Aldrich). Beads were than eluted in 350 µl of RLT plus buffer from the RNeasy Plus Micro kit (Qiagen) supplemented with 2-mercaptoethanol (Sigma-Aldrich). 

**RNA purification, quantification, quality check and quantitative RT–PCR.** RNA purification (for both input and immunoprecipitated RNA) was performed using a RNeasy Plus Micro kit (Qiagen) following the manufacturer’s instructions. RNA was quality checked on a Bioanalyzer instrument (Agilent Technologies) using a RNA 6000 Pico Chip (Agilent, 5067–1513). Only RNA samples with RNA integrity number (RIN) values higher than 7.5 were used for the subsequent steps. RNA concentration was quantified by fluorometry using a QuantiFluor RNA System (Promega, E3310). A total of 90 ng and 20 ng of RNA were reverse transcribed from neocortical and hippocampal samples, respectively, using random hexamers (Promega) and Superscript III Reverse Transcriptase (Invitrogen, 18080093). 

To determine the fold-enrichment of respective marker genes in immunoprecipitated RNA compared with input purifications, DNA oligonucleotides were used with FastStart Universal SYBR Green Master (Roche, 4913914001) and comparative CT method. Samples were considered to be specific 

if immunoprecipitated RNA exhibited correct de-enrichments or enrichments of respective marker genes and if RNA of control samples did not show any selectivity for marker genes. For each assay, two technical replicates were performed and the mean was calculated. The mRNA levels were normalized to _Gapdh_ mRNA. Quantitative RT–PCR assays were analyzed using the software StepOne. 

The assessment of fold-enrichments for RNA obtained from Vip-cre samples was performed using commercial Taqman probes from Applied Biosystems: _Vip_ (Mm00660234_m1), _vGat_ (Mm00494138_m1), _vGlut1_ (Mm00812886_m1) and _Gfap_ (Mm01253033_m1). 

The following DNA oligonucleotides were used with SYBR Green-based realtime PCR (name and sequence 5′→3′ are indicated): 

_Camk2_ -F: AGAAGTTCAATGCCAGGAG _Camk2_ -R: CAGAAGATTCCTTCACACCA _Gad67_ -F: GTACTTCCCAGAAGTGAAGAC _Gad67_ -R: GAATAGTGACTGTGTTCTGAGG _Gapdh_ -F: GCTTGTCATCAACGGGAAG _Gapdh_ -R: TTGTCATATTTCTCGTGGTTCA _Gfap_ -F: CTCGTGTGGATTTGGAGAG _Gfap_ -R: AGTTCTCGAACTTCCTCCT _Pvalb_ -F: CATTGAGGAGGATGAGCTG _Pvalb_ -R: AGTGGAGAATTCTTCAACCC _Pvrl3_ -F: TGACTGTGTTAGTTGAACCCA _Pvrl3_ -R: CTGCTACTGTCTCATTCCCT _Rgs14_ -F: ATGGATTTGGAGAATCCAGTG _Rgs14_ -R: TTCACTCATCTTTGCATCCG _Scnn1a_ -F: AAAGAGAAGCGGGAGTCAGC _Scnn1a_ -R: CGGTGAGTTGGAGACGTCAA _Sst_ -F: CGTCAGTTTCTGCAGAAGTC _Sst_ -R: AGTACTTGGCCAGTTCCTG _Tdo2_ -F: ATGAGTGGGTGCCCGTTTG _Tdo2_ -R: GGCTCTGTTTACACCAGTTTGAG _Vgat_ -F: CGTGACAAATGCCATTCAG _Vgat_ -R: AAGATGATGAGGAACAACCC _Vglut1_ -F: ACCCTGTTACGAAGTTTAACAC _Vglut1_ -R: CAGGTAGAAGGTCCAGCTG _Wsf1_ -F: CATCATTCCCACCAACCTG _Wsf1_ -R: TACTTCACCACCTTCTGGC 

**Library preparation and Illumina sequencing.** For all five neocortical and three hippocampal neuronal populations, four biological replicates with RIN > 7.5 were analyzed, resulting in a total of 32 individual samples. Library preparation for all samples was performed with 50 ng of RNA using a TruSeq PolyA+ Stranded mRNA Library Prep Kit High Throughput (Illumina, RS-122–2103). Libraries were quality checked on a Fragment Analyzer (Advanced Analytical) using a Standard Sensitivity NGS Fragment Analysis kit (Advanced Analytica, DNF473), which revealed excellent quality of the libraries (average concentration was 49 ± 14 nmol l[–1] and average library size was 329 ± 8 base pairs). The 32 samples were pooled to equal molarity, and the pool was quantified by PicoGreen Fluorometric measurement. The pool was adjusted to 10 pM for clustering on C-Bot (Illumina) and then sequenced Paired-End 101 bases using a HiSeq SBS kit v4 (Illumina, FC-401–4003) on a HiSeq 2500 system. Primary data analysis was performed using the Illumina RTA v.1.18.66.3 and bcl2fastq-v2.20.0.422. 

**Quality control and RNA-seq pre-processing.** The splicing analysis of RNA-seq data was performed in collaboration with the company GenoSplice technology (http://www.genosplice.com). Data quality, reads repartition (for example, for potential ribosomal contamination) and insert size estimation were performed using FastQC, Picard-Tools, Samtools and rseqc. Reads were mapped using STAR (v.2.4.0)[56] against the exons defined in the proprietary Mouse FAST DB v2016_1 database[27] , using a mismatch cut-off of two and discarding reads with ten or more alignments. The minimum chimeric segment length was 15. Read counts were summarized using featureCounts[57] in two stages. First, unique reads per exon were counted. In the second stage, multimapping reads were fractionally allocated to exons based on the distribution of unique counts of exons within a gene. Total counts were then calculated based on three constitutivity classes defined in FAST DB: class 2 includes exons present in more than 75% of annotated transcripts for a gene (“constitutive”); class 1 includes exons present in 50–75% of transcripts (“semi-constitutive”); and class 0 includes exons present in less than 50% of transcripts (“alternative”). Total counts per gene were summed from constitutivity class 2 exons if their fragments per kilobase of transcript per million mapped reads (FPKM) values exceeded 96% of the background FPKM based on intergenic regions. If counts from class 2 exons were insufficient to exceed the detection threshold, class 1 and eventually class 0 exon counts were included to reach the detection threshold. 

**Differential gene expression analysis.** The analysis of differential expression was conducted using DESeq2 (v.1.22.2)[58] . The input read count matrix was the same as that used for the splicing analysis. Neocortical samples were modeled as a group with a shared base mean, and each sample set was contrasted against all neocortical 

**NaTuRE NEuRoSciENcE** | www.nature.com/natureneuroscience 

ResouRce 

**NATure NeurOscieNce** 

samples. The hippocampal samples were contrasted in all pairwise combinations. A series of additional pairwise contrasts were conducted for comparisons across anatomical brain regions. Results for these contrasts using the Ward test and Benjamini–Hochberg for _P_ value adjustment as implemented in DESeq2 are compiled in an Excel workbook (Supplementary Table 1). For the principal component analysis, counts were normalized using the variance stabilizing transform as implemented in DESeq2. For heatmaps and the web app plots, the internal normalization factors of DESeq2 were used to normalize the counts. 

**Alternative splicing analysis.** Analysis at the splicing level was first performed taking into account reads mapping to exonic regions and to exon–exon junctions (exon analysis) to potentially detect new alternative events (that is, without taking into account known alternative events). When mapping to exon–exon junctions, reads were assigned to both exons and were therefore counted twice (the minimum number of nucleotides for a read to be considered mapped to an exon is seven). 

To consider an exon expressed, FPKM values for exons must be greater than 96% of the background FPKM value based on intergenic regions. Only exons expressed in at least three of the four biological replicates of each condition and in at least one of the compared experimental conditions were further analyzed. 

For an illustrative cartoon of the Exon analysis process, refer to Supplementary Fig. 5. Briefly, for every expressed exon from expressed genes, a SI (defined as the ratio between read density on the exon of interest (that is, the row number of reads on the exon/exon length in nucleotides) and read density on constitutive exons of the gene; “class 2”) was generated, as well as fold-change (log2(FC), calculated by comparing the SI value in one condition to the mean SI value in all conditions considered) and _P_ value (unpaired Student’s _t_ -test). Results were considered statistically significant for _P_ ≤ 0.01 and log2(FC) ≥ 1 or ≤ –1. 

Analysis at the splicing level was also performed by taking into account known splicing patterns (Pattern analysis) annotated in the FAST DB database[27] (that is, for each gene, all annotated splicing patterns were defined, and a SI was generated from the comparison of normalized read density on the alternative annotated patterns). For an illustrative cartoon of the Pattern analysis process, refer to Supplementary Fig. 5. All types of alternative events can be analyzed, including alternative TSSs, ALEs, cassette exon, mutually exclusive exons, alternative 5′ donor splice sites, alternative 3′ acceptor splice sites, intron retention, internal exon deletion and complex events (corresponding to a mix of several alternative event categories). In Supplementary Figs. 2 and 8, we merged intron retention and internal exon deletion events to one single category (“intron retention”). 

Pattern analysis was performed for every condition; log2(FC) of SI against all conditions considered and _P_ value (unpaired Student’s _t_ -test) were generated. Results were considered statistically significant for _P_ ≤ 0.01 and log2(FC) ≥ 1. 

FAST DB database includes annotations of 4,965 microexons (defined as exons that are 3–27 nucleotides long), out of the 268,827 total exons annotated (1.8%). In the neuronal populations analyzed, we identified 4,140 (in the neocortex) and 3,889 (in the hippocampus) microexons reaching the cut-off for detection (2.8% and 2.7%, respectively, of the total exons detected in these forebrain regions). Specifically, among the total DR exons within a neuronal class, we found 5.1% of microexons in _Camk2_ , 3.8% in _Scnn1a_ , 5.3% in _Sst_ and 4.7% in both _Pvalb_ and _Vip_ . 

**Validation of regulated alternative splicing events.** We used RT–PCR for experimental validation of DR splicing events detected by RNA-seq. The complementary DNA (cDNA) amounts and PCR cycle numbers were carefully titrated to ensure linear amplification range and to avoid signal saturation that would interfere with quantification. Standard PCR reactions were performed using 5× Firepol Master Mix (Solis BioDyne, 04-11-00125) and designed exon-flanking DNA oligonucleotides. PCR products were resolved by gel electrophoresis and images acquired on a Bio-Rad analyzer and processed in Fiji. Supplementary Fig. 12 shows uncropped gel images. The DNA oligonucleotides used for RT–PCR are listed below (name and sequence 5′→3′ are indicated): 

_Anks1b_ -exon 21-F: GCGATGCAAGGAGGAGAAGA _Anks1b_ -exon 23-R: GAGGTCGCAAGGTGATGGAA _Cadps_ -exon 18-F: CACGCCTATCTGAGTATGCCA _Cadps_ -exon 21-R: GTCTTCGAGCTTTTTGGCGG _Ctnna2_ -exon 17-F: CAAAGTGAAGGCCGAGGTTC _Ctnna2_ -exon 19-R: TTTTGGCTGCCTGGATGAGT _Cacna1d_ -exon 32-F: GAACATGGTCTTCACAGGGGT _Cacna1d_ -exon 33-R: CTGCCGATTACGATGAGGGA _Cacna1d_ -exon 32-F: ACATGGTCTTCACAGGGGTC _Cacna1d_ -exon 34-R: CAACGACGCTACCAACAACA _Nlgn1_ -exon 4-F: ACCATGGCACTTCCCAGATG _Nlgn1_ -exon 6-R: ACCTTCCATGTAAGAGCCGC _Stxbp1_ -exon 19-F: AGATGCGCTGTGCTTACGAA _Stxbp1_ -exon 21-R: ACCCTAAGCCTCCCCCATAG _Kcnq2_ -exon 9-F: CTAACCTCTCACGCACCGAC _Kcnq2_ -exon 11-R: CTCCAGCTGGTTCAGAGGTG _Cacna1d_ -exon 8-F: TGCGTTCTCAGGGAATGGAC _Cacna1d_ -exon 9-R: TGACAAAATACACCCAGGGCA _Cacna1d_ -exon 8-F: TGGCACGGAATGTAGGAGTG _Cacna1d_ -exon 10-R: ATACACCCATGGCCATTCCC 

_Gria1_ -exon 15-F: ACCGTCTGTGTTTGTTCGGA _Gria1_ -exon 16-R: TTTGTCCAAAAGCCCCTGCT _Gria1_ -exon 15-F: ACCGTCTGTGTTTGTTCGGA _Gria1_ -exon 17-R: TCCTTGCTTCCACATTCCCC _Shisa9_ -exon 5-F: AGCTCAACAAGTACGCCTCC _Shisa9_ -exon 7-R: TTGGTGCGAGACTTCTGTCC _Kcnq2_ -exon 12-F: CAGCCAGAGCCATCACCAAG _Kcnq2_ -exon 14-R: TCGGGCTGTCATCAAGACTC _Dlgap4_ -exon 10-F: CCTCCACGAACCACATCGAA _Dlgap4_ -exon 11-R: TGGGAACCGCTCCTTCTAGT _Dlgap4_ -exon 12-F: CCAGTCCATCGGGATTCAGG _Dlgap4_ -exon 13-R: AGGAACCAGTAGCCATCCCT 

**Fluorescence in situ hybridization.** Fluorescence in situ hybridization was performed via adapting a ViewRNA ISH Cell Assay kit (Invitrogen, QVC0001) for tissue sections. P25 wild-type mouse brains (C57BL/6J background) were snapfrozen in liquid nitrogen and 18-μm coronal sections were cut between Bregma –1.43 and –2.15 (including the somatosensory cortex and the dorsal hippocampus) on a cryostat. Sections were fixed at 4 °C overnight with 4% paraformaldehyde in 100 mM PBS pH 7.4. The procedure followed the manufacturer’s instructions, except for protease treatment, which was performed at a dilution of 1:100. 

Transcripts for splicing factors and cell-type-specific markers were detected using the following commercial probes (Invitrogen): Celf4 (VB1-3044679), Elavl2 (VB1-3030263), Ptpb3 (VB1-3047128), Rbfox3 (VB1-13443), CaMKIIα (VB43112005), Pvalb (VB4-19638), Rorb (VB4-3131885), Sst (VB4-3112424) and Vip (VB4-3112423). 

Images were acquired at room temperature with an upright LSM700 confocal microscope (Zeiss) using ×40 Apochromat objectives. Stacks of 10–13 µm in width (0.6-µm interval between stacks) were acquired from layer 2–3 (L2–3) of the primary somatosensory area (S1) for _Camk2_ -, _Sst_ - _, Pvalb_ - and _Vip_ -positive neocortical cells and from L4 of S1 for _Rorb_ -positive cells. For CA1- or CA3specific pyramidal cells, images were acquired from _Camk2_ -positive cells in CA1 and CA3 regions of the hippocampus, while for hippocampal _Sst_ -positive interneurons, images were taken from cells residing in the stratum oriens. Cell types were identified based on the presence of the corresponding marker transcript. A region of interest (ROI) was drawn to define the area of the cell and dots in the ROI were manually counted throughout the stacks. The number of dots in the ROI was then normalized to 100-μm[2] area. Images were assembled using Fiji and Illustrator. 

**Heatmaps and sashimi plots.** For clustering analysis of gene expression, normalized feature count values were used and data were scaled by row. For clustering analysis of SI values obtained from the Exon analysis, data were scaled by row and by column. Exons with NA values (not assigned; that is, when no reads mapped to constitutive parts of the gene) or Inf values (infinite; that is, when no reads mapped to the exon) were excluded to not be biased by very lowly expressed genes or exons. In all cases, distance was calculated using Pearson’s correlation, and the resulting distance matrix was clustered using Ward.D2. Heatmaps were generated in R using the heatmap.2 function of gplots package. Sashimi plots were generated using the software package MISO[59] . 

**Plasmids.** Splicing reporters for _Gabrg2_ , _Grin1_ and _Kcnq2_ were assembled from synthetic DNA fragments ordered as gBlocks (Integrated DNA Technologies). For _Grin1_ , an AT-rich intronic region that could not be synthesized was amplified from genomic mouse DNA using the following primers (name and sequence 5′→3′ are indicated): 

_Grin1_i4__ F: GTATATATGCATGGACGTGCACGC _Grin1_i4__ R: CTGTGGTATGAGCAGGAGCGTTAGC 

Reporters were composed of two flanking constitutive exons, the alternative exon (exon 9, 4 or 13 for _Gabrg2_ , _Grin1_ and _Kcnq2_ , respectively) and the first and last 500 or 300 nucleotides of intronic regions (which contains regulatory elements for a splicing reaction). A translational stop codon was included at the end of the last constitutive exons of _Grin1_ and _Kcnq2_ reporters. In the case of _Gabrg2_ , exon 10 represents the last exon. 

Chromosomal coordinates of splicing reporters are as follows: _Gabrg2_ : 41915784–41916489, 41913470–41914493, 41912319–41913091 _Grin1_ : 25312928–25313604, 25310375–25311905 _Kcnq2_ : 181096650–181096979, 181091939–181092592, 181088347–181088870 Splicing reporters were then cloned into pmRFP-c1 vector cutting with SacI and SalI. All reporter plasmids are available on request. 

The plasmids encoding splicing factors used are as follows: pCMV-Ptbp1-His, pCMV-Ptbp2-His, pCMV-Ptbp3-His, pCMV-hnRNPA1-YFP, pCMV-hnRNPH1YFP, pCS3-myc6-Rbfox1 (A016), pCS3-myc6-Rbfox2 (F011) and pCS3-myc6Rbfox3 (S). 

**Cell cultures and transfection.** Cortical neuron cultures were prepared from embryo day 16.5 mouse embryos. Neocortices were dissociated by the addition of papain (Worthington Biochemical, LK003176) for 30 min at 37 °C. A total of 250,000 cells per well were plated in 12-well plates and they were maintained in 

**NaTuRE NEuRoSciENcE** | www.nature.com/natureneuroscience 

**NATure NeurOscieNce** 

## ResouRce 

neurobasal medium (Gibco, 21103–049) containing 2% B27 supplement (Gibco, 17504–044), 1% GlutaMAX supplement (Gibco, 35050–038) and 1% penicillin– streptomycin (Sigma, P4333). At 7 days in vitro, cortical cultures were transfected with 400 ng per well of splicing reporters and Lipofectamine 3000 reagent (ThermoFisher Scientific, L3000008) diluted in opti-MEM medium (Gibco, 31985–062) using a 1:1.5 DNA/Lipofectamine ratio. 

A total of 20,000 neuroblastoma 2a (Neuro2a) or HEK293T cells (obtained from American Type Culture Collection) were plated in 96-well plates and were kept in DMEM (Sigma, D5796) supplemented with 10% FBS (Gibco, 10270106) and 1% penicillin–streptomycin at 37 °C. After 24 h, cells were transfected using FuGENE HD Transfection reagent (Promega, E2691) with 50 ng of splicing reporter DNA alone or in combination with 50 ng of splicing factor DNA. 

**RNA isolation, reverse transcription and RT–PCR.** After 24 h (for Neuro2a and HEK293T cells) or 48 h (for cortical neurons) post-transfection, cells were lysed with 100 μl or 600 μl, respectively, of RLT buffer from a RNeasy Plus Micro kit (Qiagen, 74034) supplemented with 2-mercaptoethanol (Sigma-Aldrich), and RNA was purified according to the manufacturer’s instructions. A total of 400 ng of RNA was reverse transcribed from all samples using random primers (Promega, C118A) and ImProm-II Reverse Transcriptase (Promega, A3802). 

For evaluation of differential reporter processing in different cells and conditions, cDNA amounts and PCR cycle numbers were carefully titrated to ensure linear amplification range. Standard PCR reactions were performed using 5× Firepol Master Mix (Solis BioDyne, 04–11–00125) and DNA oligonucleotides targeting the _RFP_ sequence (to avoid detection of endogenous transcripts) and the last flanking exons. 

The following DNA oligonucleotides were used for standard PCR (name and sequence 5′→3′ are indicated): 

necessary. Knowledge of experimental conditions was needed for proper execution of experiments. Therefore, investigators were not blinded during data collection and/or analysis. Appropriate statistical tests were chosen based on sample size. Due to “ _n_ ” in the analysis, normal distribution and equal variances of measures were not formally tested. Thus, individual data points or measures are presented in the manuscript, and data distribution was assumed to be normal. Sequencing analysis was performed on four animals per genotype exhibiting similar variances. _N_ numbers for in situ hybridizations and RT–PCR assays are indicated in the figures. _P_ value calculations were performed using Student’s _t_ -tests, Ward tests or oneway analysis of variance (ANOVA) with Tukey’s multiple comparison test. FDR calculations were performed using Benjamini–Hochberg correction. 

**Reporting Summary.** Further information on research design is available in the Nature Research Reporting Summary linked to this article. 

## **Data availability** 

Detailed analyzed data are included as supplementary material. Raw sequencing data were deposited at GEO (accession code: GSE133291). Differential gene expression and splicing data for individual genes are provided on the freely available SpliceCode website (https://scheiffele-splice.scicore.unibas.ch). All renewable reagents and detailed protocols will be made available upon request. 

## **code availability** 

Data analysis used standard software packages, which are cited in the Methods. The FastDB database for quantitative splicing analysis is a proprietary database accessible through Genosplice Technology (http://www.genosplice.com/). 

- _RFP__ F: AAGCTGGACATCACCTCCCA 

- _Gabrg2_e10__ R: ATGGTTGCTGATCTGGGACG _Grin1_e5__ R: ATCAGCAGAGCCGTCACATT 

_Kcnq2_e14__ R: TCGGGCTGTCATCAAGACTC 

**GO analysis.** Analysis of GO terms both for neocortical and hippocampal samples was performed using the statistical overrepresentation test[60] of the Panther classification system (Panther14.1, released 8 March 2019 and 17 April 2019), available on http://pantherdb.org. Genes showing significant differential expression (log2(FC) ≥ 0.6 and ≤ –0.6, _P_ ≤ 0.05; base mean for neocortex: all neocortical samples) and genes with significant alternative splicing events (log2(FC) ≥ 1 and ≤ –1; _P_ ≤ 0.01 from either Exon or Pattern analysis) were analyzed using the GO cellular component annotation dataset and Fisher’s exact test with Benjamini– Hochberg false discovery rate (FDR) correction for multiple testing. Alternative TSS events were excluded to analyze the functional role of alternative splicing programs only. To be considered significant, GO terms must have a minimum number of 10 genes, fold-enrichment ≥ 2 and FDR ≤ 0.05. As a background reference list, all genes expressed (see Methods for details of gene expression) in the neocortex for neocortical comparisons or in either cell class of the pairwise comparisons were used. Panther output lists GO terms in a hierarchical organization, enabling identification of super-categories, which were further analyzed. Moreover, only terms significant in at least one neocortical population, hippocampal comparison or across anatomical region were used for heatmap visualization. In Fig. 5a, corresponding fold-changes of the gene expression analysis were incorporated. Redundant term categories were excluded. 

**General statistical methods.** Sample sizes were chosen based on previous experiments and literature surveys. No statistical methods were used to predetermine sample sizes. Exclusion criteria used throughout this manuscript were predefined. There are detailed descriptions in the respective sections of the Methods. Group assignment was defined by genotype, thus, no randomization was 

## **References** 

49. Sanz, E. et al. Cell-type-specific isolation of ribosome-associated mRNA from complex tissues. _Proc. Natl Acad. Sci. USA_ **106** , 13939–13944 (2009). 

50. Hippenmeyer, S. et al. A developmental switch in the response of DRG neurons to ETS transcription factor signaling. _PLoS Biol._ **3** , e159 (2005). 

51. Taniguchi, H. et al. A resource of Cre driver lines for genetic targeting of GABAergic neurons in cerebral cortex. _Neuron_ **71** , 995–1013 (2011). 

52. Tsien, J. Z. et al. Subregion- and cell type-restricted gene knockout in mouse brain. _Cell_ **87** , 1317–1326 (1996). 

53. Nakazawa, K. et al. Hippocampal CA3 NMDA receptors are crucial for memory acquisition of one-time experience. _Neuron_ **38** , 305–315 (2003). 

54. Madisen, L. et al. A robust and high-throughput Cre reporting and characterization system for the whole mouse brain. _Nat. Neurosci._ **13** , 133–140 (2010). 

55. Heiman, M., Kulicke, R., Fenster, R. J., Greengard, P. & Heintz, N. Cell type-specific mRNA purification by translating ribosome affinity purification (TRAP). _Nat. Protoc._ **9** , 1282–1291 (2014). 

56. Dobin, A. et al. STAR: ultrafast universal RNA-seq aligner. _Bioinformatics_ **29** , 15–21 (2013). 

57. Liao, Y., Smyth, G. K. & Shi, W. featureCounts: an efficient general purpose program for assigning sequence reads to genomic features. _Bioinformatics_ **30** , 923–930 (2014). 

58. Love, M. I., Huber, W. & Anders, S. Moderated estimation of fold change and dispersion for RNA-seq data with DESeq2. _Genome Biol._ **15** , 550 (2014). 

59. Katz, Y., Wang, E. T., Airoldi, E. M. & Burge, C. B. Analysis and design of RNA sequencing experiments for identifying isoform regulation. _Nat. Methods_ **7** , 1009–1015 (2010). 

60. Mi, H., Muruganujan, A., Casagrande, J. T. & Thomas, P. D. Large-scale gene function analysis with the PANTHER classification system. _Nat. Protoc._ **8** , 1551–1566 (2013). 

**NaTuRE NEuRoSciENcE** | www.nature.com/natureneuroscience 

Corresponding author(s): Peter Scheiffele 

**==> picture [227 x 33] intentionally omitted <==**

## Reporting Summary 

Nature Research wishes to improve the reproducibility of the work that we publish. This form provides structure for consistency and transparency in reporting. For further information on Nature Research policies, see Authors & Referees and the Editorial Policy Checklist. 

## Statistical parameters 

When statistical analyses are reported, confirm that the following items are present in the relevant location (e.g. figure legend, table legend, main text, or Methods section). 

## n/a Confirmed 

The exact sample size ( _n_ ) for each experimental group/condition, given as a discrete number and unit of measurement 

An indication of whether measurements were taken from distinct samples or whether the same sample was measured repeatedly 

The statistical test(s) used AND whether they are one- or two-sided 

_Only common tests should be described solely by name; describe more complex techniques in the Methods section._ 

A description of all covariates tested 

A description of any assumptions or corrections, such as tests of normality and adjustment for multiple comparisons 

A full description of the statistics including central tendency (e.g. means) or other basic estimates (e.g. regression coefficient) AND variation (e.g. standard deviation) or associated estimates of uncertainty (e.g. confidence intervals) 

For null hypothesis testing, the test statistic (e.g. _F_ , _t_ , _r_ ) with confidence intervals, effect sizes, degrees of freedom and _P_ value noted _Give P values as exact values whenever suitable._ 

For Bayesian analysis, information on the choice of priors and Markov chain Monte Carlo settings 

For hierarchical and complex designs, identification of the appropriate level for tests and full reporting of outcomes 

Estimates of effect sizes (e.g. Cohen's _d_ , Pearson's _r_ ), indicating how they were calculated 

Clearly defined error bars 

_State explicitly what error bars represent (e.g. SD, SE, CI)_ 

_Our web collection on statistics for biologists may be useful._ 

## Software and code 

## Policy information about availability of computer code 

Data collection Image acquisition: Zeiss Efficient navigation (ZEN) 2010  (Zeiss) 

Data analysis Differential gene expression analysis: DESEq2 v1.22.2 (Love, 2014, Genome biology). 

Quantitative splicing analysis: FASTDB is a proprietary database accessible through Genosplice Technology (http://www.genosplice.com; FAST DB v2016_1 database; de la Grange, 2007, BMC Bioinformatics; S. Gandoura, 2013, Hepatol.; E.Wang, 2012, PLos One). Image analysis: Fiji, version 20.0-ev-69/1.52i 

For manuscripts utilizing custom algorithms or software that are central to the research but not yet described in published literature, software must be made available to editors/reviewers upon request. We strongly encourage code deposition in a community repository (e.g. GitHub). See the Nature Research guidelines for submitting code & software for further information. 

Data 

Policy information about availability of data 

All manuscripts must include a data availability statement. This statement should provide the following information, where applicable: 

- Accession codes, unique identifiers, or web links for publicly available datasets 

- A list of figures that have associated raw data 

- A description of any restrictions on data availability 

The raw data generated during the current study are available at the GEO repository (GSE133291). The analyzed data is included in the manuscript as supplementary material in excel format and is also provided at the SpliceCode web-site (https://scheiffele-splice.scicore.unibas.ch). Renewable reagents and detailed protocols will be made available upon request. 

## - Field specific reporting 

Please select the best fit for your research. If you are not sure, read the appropriate sections before making your selection. 

Life sciences Behavioural & social sciences Ecological, evolutionary & environmental sciences 

For a reference copy of the document with all sections, see nature.com/authors/policies/ReportingSummary-flat.pdf 

## Life sciences study design 

All studies must disclose on these points even when the disclosure is negative. 

Sample size Sample sizes were chosen based on previous experiments and literature surveys. No statistical methods were used to pre-determine sample sizes Data exclusions Exclusion criteria were pre-established. These included assessments of the quality of the RNA prior to deep-sequencing analysis (RNA integrity, appropriate enrichment of respective markers) and quality control of sequencing libraries. Replication Sequencing data has been validated by RT-PCR resulting in a validation rate > 90% (20 out of 22 splicing events tested) and In-situ hybridization, Supplementary Fig.6, Supplementary Fig.10 Randomization Group assignment was defined by genotype, thus, no randomization was necessary. Blinding Data collection and analysis were not performed blind to the conditions of the experiments. 

## Reporting for specific materials, systems and methods 

## Materials & experimental systems Methods 

n/a Involved in the study n/a Involved in the study Unique biological materials ChIP-seq Antibodies Flow cytometry Eukaryotic cell lines MRI-based neuroimaging Palaeontology Animals and other organisms Human research participants 

## Antibodies 

Antibodies used The antibody used in this study is a rat anti-HA antibody from Roche catalogue number #11867431001, clone 3F10 monoclonal, dilution 1:1000 

Validation The rat anti-HA antibody from Roche was tested for immuno-histochemistry on mouse brain sections which expressed an HA tag in defined subpopulations of cells and mouse brain sections from littermates devoid of the HA tag. Immuno-positive signals could only be detected in brain sections containing the HA tag. These quality controls are not displayed in the manuscript. The antibody was tested by the manufacturer using Western Blot and detection of recombinant HA protein. 

## Eukaryotic cell lines 

Policy information about cell lines Cell line source(s) ATCC (American Type Culture Collection) for HEK239T and Neuroblastoma 2a cell lines Authentication Cell lines from ATCC have been thoroughly tested and authenticated by the company. The identity of the cell lines was confirmed using morphology, karyotyping and PCR based approaches to rule out intra- and interspecies contamination Mycoplasma contamination Cell lines were checked for mycoplasma contamination by RT-PCR and tested negative for contamination. Commonly misidentified lines No commonly misidentified lines were used in this study (See ICLAC register) 

## Animals and other organisms 

Policy information about studies involving animals; ARRIVE guidelines recommended for reporting animal research 

Laboratory animals This study used laboratory mice which were maintained in C57Bl6/J background and obtained from Jackson Laboratories. Stock # 011029, 017320, 013044, 005359, 006474, 031628, 009613. Both male and female animals were used. The age ranged from p25 to p42 Wild animals This study did not involve wild animals Field-collected samples This study did not involve field-collected samples 

