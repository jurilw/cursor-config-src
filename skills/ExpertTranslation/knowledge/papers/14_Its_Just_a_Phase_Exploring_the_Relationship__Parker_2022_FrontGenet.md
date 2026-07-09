REVIEW published: 27 June 2022 doi: 10.3389/fgene.2022.931220 

**==> picture [28 x 29] intentionally omitted <==**

## It’s Just a Phase: Exploring the Relationship Between mRNA, Biomolecular Condensates, and Translational Control 

Dylan M. Parker[1][,][2][†‡] , Lindsay P. Winkenbach[1][†‡] and Erin Osborne Nishimura[1] *[‡] 

1Department of Biochemistry and Molecular Biology, Colorado State University, Fort Collins, CO, United States, 2Department of Biochemistry, University of Colorado, Boulder, CO, United States 

Edited by: Tohru Yoshihisa, University of Hyogo, Japan 

Reviewed by: Naoyuki Kataoka, The University of Tokyo, Japan Andrea Putnam, Johns Hopkins Medicine, United States 

*Correspondence: Erin Osborne Nishimura erin.nishimura@colostate.edu 

†ORCID: 

Dylan M. Parker orcid.org/0000-0002-4910-4113 

Lindsay P. Winkenbach orcid.org/0000-0002-1766-3260 Erin Osborne Nishimura orcid.org/0000-0002-4313-4573 

> ‡These authors have contributed equally to this work 

Specialty section: This article was submitted to RNA, 

a section of the journal Frontiers in Genetics Received: 28 April 2022 Accepted: 07 June 2022 Published: 27 June 2022 

Citation: 

Parker DM, Winkenbach LP and Osborne Nishimura E (2022) It’s Just a Phase: Exploring the Relationship Between mRNA, Biomolecular Condensates, and Translational Control. 

Front. Genet. 13:931220. doi: 10.3389/fgene.2022.931220 

Cells spatially organize their molecular components to carry out fundamental biological processes and guide proper development. The spatial organization of RNA within the cell can both promote and result from gene expression regulatory control. Recent studies have demonstrated diverse associations between RNA spatial patterning and translation regulatory control. One form of patterning, compartmentalization in biomolecular condensates, has been of particular interest. Generally, transcripts associated with cytoplasmic biomolecular condensates—such as germ granules, stress granules, and P-bodies—are linked with low translational status. However, recent studies have identified new biomolecular condensates with diverse roles associated with active translation. This review outlines RNA compartmentalization in various condensates that occur in association with repressed or active translational states, highlights recent findings in well-studied condensates, and explores novel condensate behaviors. 

Keywords: mRNA localization, translation regulation, biomolecular condensates, phase separation, germ granules, stress granules, P-bodies 

## 1 INTRODUCTION 

## 1.1 mRNAs can Concentrate in Biomolecular Condensates 

The spatial organization of cells has fascinated scientists since the advent of the microscope. Observations as early as the 1890s documented dyes concentrating within cytoplasmic aggregates of insect germ cells, structures now known as germ granules (Die, 1890; Voronina et al., 2011). Even as those structures remained mysterious, scientists found evidence of diverse patterns of mRNA accumulation in embryogenesis, neurobiology, and yeast mating-type switching (Rebagliati et al., 1985; Lehmann and Nüsslein-Volhard, 1986; Garner et al., 1988; Long et al., 1997). The mRNAs localized in those studies are now classic models of mRNA transport and localization. 

As dozens of large, micrometer-scale ribonucleoprotein (RNP) aggregates similar to those described in the germline—were characterized, focus returned to these mysterious germline granules. Seminal studies determined that germ granules and similar RNP structures are often phase-separated organelles, coined biomolecular condensates (Brangwynne et al., 2009; Kroschwald et al., 2015; Lin et al., 2015; Molliex et al., 2015; Nott et al., 2015). Biomolecular condensates are membraneless organelles that phase separate from the surrounding substrate when weak, multivalent interactions of their components create liquid-liquid, liquid-gel, or liquid-crystalline partitioning (Gifford et al., 1982; Wolf et al., 1999; Han et al., 2012; Li et al., 2012; Hubstenberger et al., 2013; Kroschwald et al., 2015; Olafson et al., 2015). This phase separation gives biomolecular condensates 

Frontiers in Genetics | www.frontiersin.org 

June 2022 | Volume 13 | Article 931220 

1 

Biomolecular Condensates and Translational Control 

Parker et al. 

unique physical traits. Molecules can typically exchange between the high concentration condensate and the surrounding low concentration environment, promoting dynamic biological processes (Nott et al., 2015). Due to the physical principles underlying phase separation, condensates can also rapidly buffer cellular concentrations of given components with little to no energetic penalty, adjusting their size to maintain a constant concentration of constituent components in the surroundings (Alberti et al., 2019). Condensation can even segregate components based on features such as electrostatic charge distributions, binding partners, molecular valency, and more (Brangwynne et al., 2009; Kroschwald et al., 2015; Lin et al., 2015; Molliex et al., 2015; Nott et al., 2015). Because condensates represent such a unique cellular environment, understanding their composition is of great interest. 

Biomolecular condensates typically contain RNA and protein. As RNA detection methods improved, so have observations of mRNA accumulated within condensates. Great efforts have been made to identify the components of condensates through unbiased and candidate-based screens as well as by isolating condensates (Jain et al., 2016; Hubstenberger et al., 2017; Khong et al., 2017; Youn et al., 2018; Lee et al., 2020a). However, the mere presence of proteins and RNA concentrating in large clusters is not sufficient to call them biomolecular condensates, as their phase-separated state must be verified through experimentation. These experiments typically test whether the RNA-protein aggregates behave as liquids or gels based on their periodic fusing or separation, are dissolvable under certain concentrations of solvents, and that their components mix freely with the surrounding environment (Alberti et al., 2019; Ganser and Myong, 2020). Importantly, the interpretation of these experiments takes careful consideration as other types of interactions can appear deceptively similar to phase separation (McSwiggen et al., 2019). For example, some diffraction-limited RNP foci can appear spherical, have similar recovery dynamics after photobleaching, and dissociate in the presence of aliphatic solvents all while undergoing standard monophasic molecular interactions (McSwiggen et al., 2019). Therefore, it is essential to rigorously determine whether RNP foci are biomolecular condensates using multiple carefully designed assays, as described by McSwiggen et al. (2019). Even once condensate behavior is established, determining the functional roles of condensates is challenging. 

## 1.2 The Functions of mRNA Condensation Remain Ambiguous 

In recent years, many biological fields have found biomolecular condensates in their systems resulting in diverse posited functional roles for these structures. Biomolecular condensates of the nucleus—the nucleolus, Cajal bodies, and nuclear speckles—are associated with coordination of ribosome assembly, RNA processing, enhancing gene expression, or still unresolved functions, respectively (Politz et al., 2006; Yao et al., 2019; Liao and Regev, 2020; Alexander et al., 2021; Courchaine et al., 2021). Those of the cytoplasm—P-bodies, stress granules, germ granules, and Balbiani bodies—are sites of mRNA 

metabolism, sequestration, regulatory control, or serve to bring mRNAs, proteins, and organelles together, respectively (Kedersha et al., 2005; Brangwynne et al., 2009; Voronina et al., 2011; Kroschwald et al., 2015; Boke et al., 2016; Protter and Parker, 2016). Beyond these well-studied condensates, additional novel condensates with diverse functional roles are being discovered rapidly (Section 3). 

Though experimental data can indicate the function of a biomolecular condensate, it is rare to find experimental evidence that definitively demonstrates condensation is essential for a proposed functional role. One reason for the challenge in definitively assigning functional consequences to condensation is the difficulty in separating the effects of their physical disruption from the perturbation of their components. Often, the elements that promote condensate formation are inseparable from elements proposed to perform functions within them. For instance, depletion of the stress granule proteins TIA-1 and TIAR-1 reduce stress granule formation under many conditions, which correlates with decreased cell viability after stress (Gilks et al., 2004; Eisinger-Mathason et al., 2008; Huelgas-Morales et al., 2016). However, it is difficult to delineate to what extent this is due to the loss of stress granules or loss of TIA-1/ TIAR-1 functions directly. Furthermore, condensate nucleation is typically promoted by multiple scaffolds making it difficult to confidently ablate the condensate (Gilks et al., 2004; Jain et al., 2016; Rao and Parker, 2017). Even in conditions where it can be reasonably determined that condensates are eliminated, it is possible that submicroscopic assemblies can form and perform the function ascribed to the condensate, as is the case with stress granules and P-bodies (Rao and Parker, 2017; Youn et al., 2018). These complications have made unambiguously determining the function of condensates a problematic but tantalizing goal. 

While it is tempting to hypothesize that RNA condensation always occurs for some purpose, in many instances it remains a formal possibility that condensation is a downstream consequence of gene regulatory processes. For example, mutations that perturb germ granule formation in C. elegans often lead to sterility; however, circumstances exist where fertility does not depend on germ granule formation (Gallo et al., 2010). This possibility is supported by a growing body of evidence demonstrating that RNA has a natural tendency to aggregate or phase separate, both in the presence and absence of protein (Tauber et al., 2020; Ripin and Parker, 2021). These findings have given rise to the hypothesis that the functions ascribed to condensates are evolutionary adaptations to the physical tendency of RNA to condense. 

The exact functions of RNA condensation itself continues to remain ambiguous, though a large and growing number of biomolecular condensates that concentrate RNA have been studied. A picture emerges that some biomolecular condensates are associated with lowly translated RNAs either sequestered due to their low translational status, sequestered for the purpose of repressing their translation, or a mix of both. In contrast, other biomolecular condensates are associated with active translation, sometimes for the purpose of pushing the 

Frontiers in Genetics | www.frontiersin.org 

June 2022 | Volume 13 | Article 931220 

2 

Biomolecular Condensates and Translational Control 

Parker et al. 

nascent protein towards a desired fate. This review will explore and contrast these two types of biomolecular condensates. 

## 2 STRESS GRANULES, P-BODIES, AND GERM GRANULES: BIOMOLECULAR CONDENSATES LINKED TO TRANSLATION REPRESSION 

## 2.1 Stress Granules, P-Bodies, and Germ Granules Function in RNA Metabolism 

The three major cytoplasmic biomolecular condensates that concentrate RNA and proteins are stress granules, P-bodies, and germ granules. 

Stress granules were first observed by microscopy and cell fractionation, being described as membraneless, phase-dense granules of heat shock proteins formed under stress, which dissipated upon recovery (Nover et al., 1983; Collier and Schlesinger, 1986; Collier et al., 1988). Over time, it was discovered that stress granules form under conditions that inhibit translation initiation throughout eukaryotes (Kedersha et al., 1999). Detailed characterizations found stress granule components vary with different stresses but generally contain stalled 48s pre-initiation complex-associated RNAs, translation regulatory RBPs, and various metabolic enzymes (Kedersha et al., 1999; Jain et al., 2016; Khong et al., 2017). One response to stress is a disruption of nucleocytoplasmic transport that occurs as stress granules sequester key transport components. Upon stress induction, mutants deficient in stress granule formation inappropriately continue nucleocytopasmic transport as well as increase in their abundance of stress-granule-associated RNAs. Yang et al. (2014); Zhang et al. (2018a). Ultimately, these behaviors suggest stress granules store and regulate temporarily translationally repressed mRNA (Protter and Parker, 2016; Youn et al., 2019; Riggs et al., 2020), leading to a “triage” model of stress granule function. The triage model suggests that stress induces coalescence of stress granule RNAs and proteins, leading to intra- and intermolecular remodeling, modification, transcription regulation, and in some instances, the passage of RNAs to the cellular decay machinery. Ultimately, this allows stress granules to reprogram cellular gene expression under duress, as evidenced by the decreased recovery of stress granule defective cells (Takahashi et al., 2013; Yang et al., 2014; Huelgas-Morales et al., 2016; Orrù et al., 2016). 

In contrast, Processing-bodies, or P-bodies (not to be confused with P granules), were first observed as fluorescent foci of the mouse 5′–3′ exonuclease, XRN-1 (Bashkirov et al., 1997). As further RNA decay factors, such as the decapping factors and Lsm proteins, were identified in foci, the hypothesis arose that P-bodies are discrete RNA decay factories (Ingelfinger et al., 2002; Fenger-Grøn et al., 2005). The simple model of P-bodies as sites of RNA decay was complicated by the discovery that decay may actually be slowed in P-bodies and can even occur normally in mutants where microscopic P-bodies are not formed (Eulalio et al., 2017; Hubstenberger et al., 2017; Wang et al., 2018). Moreover, the presence of miRNA-mediated translational 

silencing machinery, cell signaling components, and nonsensemediated decay inhibitors within P-bodies has suggested a broader role in translation regulation and cellular metabolism (Hubstenberger et al., 2017; D’Lima et al., 2017). While their exact roles remain contested, the fact remains that P-bodies are associated with translational repression, mRNA metabolism, and mRNA decay (Toombs et al., 2017; Zhang et al., 2018b; Suen et al., 2020). 

Germ granules across the animal kingdom play widespread roles in RNA regulation. As one of the earliest observed membraneless organelles, the role of germ granules has been intently explored (Die, 1890). Seminal studies in Drosophila demonstrated that irradiation of the germ granule-containing posterior pole plasm abolishes germline development but can be rescued by injection of healthy pole plasm (Okada et al., 1974). In contrast, injection of germplasm at the anterior is sufficient to ectopically specify posterior structures in place of normal anterior structures (Illmensee and Mahowald, 1974). Further characterization demonstrated that germ granules play a role in defining the germline transcriptome through multiple mechanisms, including repression of the somatic transcriptional program, suppression of mutagenic transposable elements, and maintenance of germline-specific small RNA surveillance (Voronina et al., 2011). Together, these findings led to a model where germ granules promote germline specification in early development through the orchestration of a germline-specific transcriptome. Even so, demonstrating the functional roles of germ granules has remained challenging. Because germ granules are not strictly required for germ cell specification and due to the challenges in unambiguously demonstrating the modes of regulation occurring within germ granules, tractable model systems for the study of these condensates have proven indispensable. 

## 2.2 P Granules: A Model Condensate 

The P granules of Caenorhabditis elegans were among the first membraneless organelles recognized as phase-separated condensates (Brangwynne et al., 2009). P granules, the nematode germ granules, concentrate through the progenitor germ lineage contributing to gamete production and fertility in adults (Kawasaki et al., 2004; Batista et al., 2008; Spike et al., 2008). First observed through inadvertent cross-reactivity against a mouse secondary antibody, they were termed “P granules” for their progressive accumulation in the P (posterior) lineage culminating its development in the germline (Figure 1A) (Strome and Wood, 1982). Immediately after fertilization, P granules exist as free-floating and cytoplasmic but later amalgamate around the nucleus, where they extend the nuclear pore complex environment into the cytoplasm and branch into substructures hypothesized to contribute to RNA interference (Strome and Wood, 1982; Hird et al., 1996; Wan et al., 2018; Uebel et al., 2020). 

Because the function of P granules has been mysterious, researchers looked to their components for insight. P granules contain proteins associated with RNA binding, degradation, splicing, small RNA-mediated processing, and translational control (Barbee et al., 2002; Shimada et al., 2002; Ogura et al., 

Frontiers in Genetics | www.frontiersin.org 

June 2022 | Volume 13 | Article 931220 

3 

Biomolecular Condensates and Translational Control 

Parker et al. 

**==> picture [477 x 333] intentionally omitted <==**

FIGURE 1 | P granules are nematode germ granules. (A) C. elegans P granules successively concentrate in the posterior P cells that eventually giving rise to the germline. nos-2 mRNA is found in the cytoplasm of 2-cell stage embryos in a translationally repressed state. From the 4-cell stage to the 28-cell stage, nos-2 mRNA concentrates into P granules though many nos-2 mRNA molecules also reside in the cytoplasm. nos-2 mRNA in P cells is spared from the degradation seen in somatic cells accounting for its concentration down the P lineage. At the 28-cell stage, nos-2 mRNA emerges from P granules and is translated. chs-1 mRNA also accumulates in P granules in a manner similar to nos-2 but is rapidly degraded. (B) Three cytoplasmic biomolecular condensates—P granules (germ granules), P-bodies, and stress granules—share key components and have some overlapping functions. Some proteins are distinct to each condensate. The components here represent diverse organisms and are not exhaustive. 

2003; Kawasaki et al., 2004; Batista et al., 2008; Gallo et al., 2008; Spike et al., 2008). Additionally, many P granule proteins form multivalent interactions characteristic of condensate formation (Kawasaki et al., 2004; Chen et al., 2020; Aoki et al., 2021). P granules are comprised of at least two distinct phases: an internal liquid-like core characterized by the PGL and GLH proteins and an external, gel-like shell composed of the MEG proteins (Figure 1B). The MEG-phase appears to allow P granules to form a Pickering emulsion, a solid phase-stabilized emulsion, in the cytoplasm (Yang et al., 2017; Putnam et al., 2019; Folkmann et al., 2021). 

It was first appreciated that P granules contain specific mRNAs when hybridization experiments demonstrated P granule enrichment of polyA RNA and a paucity of rRNA (Seydoux and Fire, 1994; Pitt et al., 2000; Schisa et al., 2001). Initial efforts identified six mRNAs associated with P granules (Schisa et al., 2001). Of these, a homolog of Drosophila nanos, nos-2, emerged as a model transcript illustrating how P granules may function to sequester mRNA for germline-specific 

translation (Subramaniam and Seydoux, 1999; D’Agostino et al., 2006; Jadhav et al., 2008). 

## 2.3 The P Granule Transcriptome is Comprised of Translationally Quiescent Transcripts With Distinct Functional Categories 

The model P granule transcript nos-2 (nanos-2) accumulates in P granules early in embryogenesis (Subramaniam and Seydoux, 1999) when nos-2 is translationally repressed by a series of RNA binding protein (RBP) interactions with its 3′UTR (Figure 1A) (D’Agostino et al., 2006; Jadhav et al., 2008). Through its RBP partners, nos-2 becomes specifically enriched in the posterior (P) lineage as it concentrates within P granules (Subramaniam and Seydoux, 1999; D’Agostino et al., 2006; Jadhav et al., 2008). Once the primordial germ cell has been specified, nos-2 mRNA emerges from P granules coincident with relief of its translational repression, resulting in NOS-2 protein production exclusively 

Frontiers in Genetics | www.frontiersin.org 

June 2022 | Volume 13 | Article 931220 

4 

Biomolecular Condensates and Translational Control 

Parker et al. 

**==> picture [326 x 247] intentionally omitted <==**

FIGURE 2 | The C. elegans P granule transcriptome has been characterized. (A) Lee et al. identified 492 transcripts enriched in P granules using an individual ’ nucleotide resolution UV-crosslinking and precipitation (iCLIP) Lee et al. (2020a). (B) GO terms enriched in the C. elegans P granule transcriptome. We used Lee et al. s expanded list of 492 MEG-3-associated P granule transcripts to identify enriched categories using the GO: TermFinder (Boyle et al., 2004); Lee et al. (2020a). Transcripts with greater than 10 transcripts per million at any embryonic stage from a previous single-cell resolution RNA-seq study (Hashimshony et al., 2015) were used as a background gene set. The negative log10 of each p value is shown. 

in the germ lineage (Subramaniam and Seydoux, 1999; D’Agostino et al., 2006; Jadhav et al., 2008). For these reasons, the hypothesis emerged that RBPs usher nos-2 mRNA to P granules for the purpose of restricting its protein production in both space and time. 

Initially, it was unclear how representative nos-2 was of P granule transcripts generally (Lee et al., 2020a). However, Lee et al. recently succeeded in characterizing the P granule transcriptome using an iCLIP protocol to target the gel-phase protein, MEG-3::GFP (Figure 2A). This approach was more successful than earlier attempts targeting the liquid phase proteins that failed to enrich RNAs Lee et al. (2020a). 

Lee et al.’s expanded atlas of P granule transcripts afforded exploration of their characteristics. The 3′UTRs of messenger RNAs were enriched in the MEG-3 pull down consistent with findings that 3′UTRs are sufficient to direct mRNAs to P granules (Parker et al., 2020). To determine which types of genes associate with MEG-3, we performed gene ontology (GO) on the list of 492 P granule mRNAs identified in Lee et al. (Figure 2B). We found P granule mRNAs are associated with the terms: “P granules,” “germ cell development,” “mRNA binding,” and “negative regulation of translation.” Interestingly, “mitotic cell cycle,” “cytokinesis,” “microtubule organizing center,” and “chaperonin-containing T-complex” terms are also enriched in the P granule transcriptome. Translational repression of these mRNAs may play a role in timing the slow cell cycle of the P lineage leading to their sequestration in P granules (Yokota et al., 2001; Kipreos and van den Heuvel, 2019). P-body-related 

transcripts were also prevalent, illustrating the similarity between these RNP condensates (see below). 

Both Lee et al. and a complementary study by Parker et al. highlighted a key observation—mRNAs that concentrate in P granules are associated with low translational status. Comparing the P granule transcriptome with ribosome profiling data revealed that low ribosome occupancy transcripts enrich in P granules in a sequence-non-specific manner. In contrast, high ribosome occupancy transcripts were depleted from P granules (Lee et al., 2020a). 

Whether P granules function to concentrate, asymmetrically localize, surveil, or regulate the translation of their constituent RNAs, they can achieve this function while containing only a minority population of any transcript at any given time. While lowly translated mRNAs are enriched in P granules, only 21–75% of any transcript are within them at any given time (Lee et al., 2020a; Parker et al., 2020). Curiously, many P granule-localized transcripts decay and do not re-emerge for translation representing a complex regulatory control that is not understood. Nonetheless, these findings highlight a perennial question: are mRNA brought to P granules for the purpose of promoting translational repression, or does translational repression promote recruitment to P granules? 

## 2.4 Linking Translational Status to P Granules—Repression Leads the Way 

The hypothesis that transcripts are brought to P granules to establish translational repression is logical given the paucity of 

Frontiers in Genetics | www.frontiersin.org 

June 2022 | Volume 13 | Article 931220 

5 

Biomolecular Condensates and Translational Control 

Parker et al. 

ribosomes in P granules (Schisa et al., 2001). However, observations from stress granules suggest transcripts only maintain association with such condensates if their translational state is already low (Moon et al., 2019). 

Single-molecule observations illustrate several circumstances where nos-2 translation repression occurs independently of P granule accumulation, such as the 1-cell and 2-cell stages of development (Parker et al., 2020). Further, depletion of the RBP PIE-1 (Pharynx and Intestine in Excess) prevents nos-2 from accumulating in P granules while translation is repressed (Parker et al., 2020). Even when nos-2 accumulates in P granules, only a fraction of transcripts concentrate there while most remain repressed but dispersed in the cytoplasm (Parker et al., 2020). These findings illustrate that nos-2 translational repression is independent of P granule accumulation and may occur prior to it. At the transcriptome-wide scale, depletion of MEG-3 and -4 results in P granule dissolution but fails to increase ribosome occupancy of P granule transcripts (Lee et al., 2020a), illustrating that P granule accumulation is not generally required for translation repression. Finally, translation inhibition ectopically promotes recruitment of dispersed transcripts to P granules, implying mRNA accumulation within P granules results from translation regulatory control (Lee et al., 2020a; Parker et al., 2020). Together, these lines of evidence demonstrate that translational repression likely precedes and is sufficient to direct mRNAs to P granules, not the reverse. 

It is still possible that P granules reinforce or maintain translational repression after transcripts localize, but that is yet to be determined. This possibility is supported by the observation that ectopic, BoxB-driven recruitment of a translational reporter to P granules causes translational repression (Aoki et al., 2021) when the interaction occurs within adult gonads. 

P granules also regulate gene expression through two additional major mechanisms. First, P granules concentrate transcripts in the germ lineage (P lineage) during stages prior to zygotic genome activation when transcription is paused (Seydoux et al., 1996; Tenenhaus et al., 2001). Second, P granules coordinate RNA interference pathways as their disruption leads to aberrations in the pool of endo-siRNAs, progressive loss of RNAi, and transgenerational sterility (Dodson and Kennedy, 2019; Ouyang et al., 2019). Support for the organizational role for P granules comes from similar findings in Drosophila. In both C. elegans and Drosophila, translation repression precedes germ granule accumulation (Gavis and Lehmann, 1994; Rangan et al., 2009; Lee et al., 2020a; Parker et al., 2020), the concentration of components in the germplasm/germ granules is essential for germ cell development (Ephrussi et al., 1991; Kawasaki et al., 1998; Kawasaki et al., 2004; Kistler et al., 2018), and RNA interference components concentrate in germ granules (Huang et al., 2017; Zhang et al., 2018b; Shen et al., 2018). These roles are conserved in germ granules of other organisms, suggesting some germ granule functions are conserved (Voronina et al., 2011). 

## 2.5 Germ Granules Serve as Hubs of RNA Regulatory Activity Across Animals 

Though the specific names of germ granules, their individual components, and their posited functions are diverse across the animal kingdom, they share several features. 

The role of germ granules as hubs of RNA regulatory activity and organization is universal (Chen et al., 2009; Huang et al., 2017; Toombs et al., 2017; Zhang et al., 2018b; Shen et al., 2018). Many of their proteins and RNAs are conserved, with germ granules from all species examined containing Vasa helicases, Argonautes, Xrn1, Nanos protein and RNA, and piRNAs, among others (Voronina et al., 2011). Germ granules also have a clear structural organization. They assemble around nucleating proteins and are typically near mitochondria (Mahowald, 1968; Pitt et al., 2000; Smith et al., 2016; Aoki et al., 2021). Once germ granules nucleate, constituent proteins oligomerize, and RNAs form homotypic clusters, which appear as distinct “domains” within germ granules by microscopy; however, the implications these germ granule domains have on gene regulation are incompletely understood (Trcek et al., 2015; Niepielko et al., 2018; Parker et al., 2020). 

Differences do appear to exist. Germ granule nucleating factors diverge quickly at the sequence level and are speciesspecific (Kulkarni and Extavour, 2017). Moreover, while Argonaute proteins are important for germ granule function, their reported roles differ. In C. elegans, the Argonaute PRG-1 is implicated in piRNA regulation and germ granule structure, whereas the Drosophila homolog, Aubergine, has an additional role in recruiting mRNA to germ granules through a piRNAdependent templating mechanism (Vourekas et al., 2016; Suen et al., 2020; Quarato et al., 2021). Notably, in Drosophila, some germ-granule-associated mRNAs are translationally repressed outside the granules and only become translated in association with the germplasm or germ granules (Gavis and Lehmann, 1994; Rangan et al., 2009). 

Further experimentation may reconcile some apparent differences across species. While germ granule nucleator sequences diverge rapidly over evolutionary time, their functions are conserved. In fact, germ granule nucleators from divergent species are functionally equivalent. When the Xenopus germ granule nucleator, Bucky Ball, is replaced with Drosophila Oskar, germ granules assemble, and germ cell specification occurs normally (Krishnakumar et al., 2018). This functional equivalence indicates that germ granule nucleators are interchangeable though their primary sequence is not conserved. Recent studies have demonstrated that germ granules in C. elegans are composed of spatially separated condensates with distinct functional roles, such as Z granules, mutator foci, and SIMR foci, among others (Wan et al., 2018; Ouyang et al., 2019; Manage et al., 2020; Uebel et al., 2020). RNA transit from P granules through these different P granule-associated condensates is correlated with distinct outcomes, including inheritance of small RNAs or regulation of exogenous RNAi (Wan et al., 2018; Ouyang et al., 2019; Manage et al., 2020; Uebel et al., 2020). Genetically perturbing the functional organization of P granule-associated condensates causes generational loss of P 

Frontiers in Genetics | www.frontiersin.org 

June 2022 | Volume 13 | Article 931220 

6 

Biomolecular Condensates and Translational Control 

Parker et al. 

granules and corresponding sterility (Suen et al., 2020). Similarly, when Drosophila Aubergine is lost, germ granules fail to form, resulting in sterility (Sahin et al., 2016). Notably, Aubergine forms a peripheral shell surrounding Tudor labeled germ granules analogous to the various condensates coating P granules (Vo et al., 2019). Thus, the generational loss of P granules when PRG1 association is lost may be due to a loss of piRNA templated recruitment of mRNA to P granules. 

Additionally, while C. elegans germ granules are associated with translational repression, some transcripts are known to translate only after a period of association with P granules is relieved. For instance, translational repression of nos-2 and Y51F10.2 occurs prior to and then during their association with germ granules (Lee et al., 2020a; Parker et al., 2020). They only undergo translation in later stages around the time when their association with P granules and components of the germ plasm ends. This is similar to the germplasm-associated activation of transcripts in Drosophila[89,90] . Further experiments will determine the degree of conservation among germ granule regulation and organization and which functions are truly distinct to specific animals. 

## 2.6 Germ Granules Share Features With Stress Granules and P-Bodies 

Beyond the shared roles germ granules play between animals, they also demonstrate similarity to two other cytoplasmic biomolecular condensates, stress granules, and P-bodies. 

Stress granules, P-bodies, and germ granules show similarities in their behaviors and compositions while maintaining unique functions (Figure 1B). These organelles are each condensates rich in RNA. Within these condensates, the concentration and conformation of RNAs modulates their formation and dissolution (Teixeira et al., 2005; Schwartz et al., 2013; Lin et al., 2015; Trcek et al., 2015; Saha et al., 2016). They also share protein components. For example, each condensate contains DEAD-box helicases, translation initiation factors, and Argonaute proteins (Gallo et al., 2008; Voronina et al., 2011; Jain et al., 2016; Hubstenberger et al., 2017) while also housing unique proteins that differentiate their functions, such as the PGL and MEG proteins (P granules), GW182 scaffolding protein (P-bodies), or small ribosomal subunits (stress granules) (Liu et al., 2005; Gallo et al., 2008; Buchan and Parker, 2009; Voronina et al., 2011; Seydoux, 2018; Youn et al., 2019; Riggs et al., 2020). 

No specific mRNA attribute is known to result in stress granule, P-body, or P granule compartmentalization, excluding a slight bias for longer RNAs (Hubstenberger et al., 2017; Khong et al., 2017; Lee et al., 2020a). These condensates seem only to share the property that they are composed of RNAs that must be post-transcriptionally regulated under various conditions (Chan and Slack, 2006; Batista et al., 2008; Wang and Reinke, 2008; Buchan and Parker, 2009; Protter and Parker, 2016). The primary unifying trait of these condensates is their association with predominantly lowly translated transcripts for either temporary storage or eventual decay (Aizer et al., 2014; Pitchiaya et al., 2019; Parker et al., 2020). 

Some transcripts may transfer between germ granules, stress granules, and P-bodies, further demonstrating their shared or coordinated functions in gene regulation (Buchan and Parker, 2009; Protter and Parker, 2016; Hondele et al., 2019). Experiments using purified proteins have demonstrated the directional transfer of transcripts from Dhh1 condensates to Ded1 condensates, the prototypical helicases of yeast P-bodies and stress granules, respectively (Hondele et al., 2019). Similarly, stress granule and germ granule components intermix in C. elegans normally and grow concurrently under stress (Gallo et al., 2008; Huelgas-Morales et al., 2016). Meanwhile, P-bodies are known to physically associate and partially overlap with both germ granules and stress granules (Kedersha et al., 2005; Gallo et al., 2008). 

Given that stress granules, P-bodies, and germ granules all share components, are associated with low translational output, and can interact and trade constituents, it is surprising that there is no clear model for their coordinated action within cells. Several fascinating questions stand in the way of a clear understanding of their interplay. What is the evolutionary history of these condensates? The existence of stress granules in chloroplast suggests that they may have arisen in prokaryotes (Uniacke and Zerges, 2008); however, it is unclear whether stress granules or P-bodies arose first. Further, while germ granules have significant overlap with stress granules, it is not known whether they were co-opted from stress granules as germ cells developed or if they evolved independently. How does each condensate affect the cellular environment? Considering each condensate contains signaling molecules capable of modulating the intracellular environment, it will be important to explore how each condensate component can impact the condensation, dissolution, composition, and interactions of itself and one another. What factors dictate which RNAs are associated with each condensate? A better understanding of the RBP interactions, post-transcriptional modifications, structures, and conditions distinguishing the RNAs present in each condensate will reveal whether shared RNAs are transferred in an organized, directional manner—suggesting tight regulation of RNA states within each condensate—or whether they are transferred in a stochastic manner—suggesting that their accumulation within condensates is predominantly a consequence of RNA states created through other cellular processes. 

## 3 BIOMOLECULAR CONDENSATES MEDIATE DIVERSE 

## POST-TRANSCRIPTIONAL FUNCTIONS ASSOCIATED WITH ACTIVE TRANSLATION 

## 3.1 mRNA can Undergo Translation Within Biomolecular Condensates 

Excluding a few exceptions, the emerging theme posits that mRNA within stress granules, P-bodies, and germ granules are of low translation status suggesting that the condensate environment may be refractory to active translation. However, recent discoveries are revealing that translation within these 

Frontiers in Genetics | www.frontiersin.org 

June 2022 | Volume 13 | Article 931220 

7 

Biomolecular Condensates and Translational Control 

Parker et al. 

**==> picture [362 x 502] intentionally omitted <==**

FIGURE 3 | Condensates are associated with diverse forms of post-transcriptional regulation. (A) Saccharomyces cerevisiae translation factor granules are polarized translation factory condensates associated with translation at regions of growth. When the SHE2 or SHE3 genes are removed from cells, these condensates no longer polarize in lab or wild isolate strains. (B) Core Fermentation (CoFe) granules in S. cerevisiae are translation factory condensates associated with the translation of glycolytic components under fermentative conditions. (C) TIS granules in human cell lines are mesh-like condensates interweaved with the ER. In these condensates, TIS11B associates with AU rich elements present in the long 3′UTR isoform of CD47 to facilitate interaction with its effector protein, SET, upon translation. This condensate-associated interaction promotes increased association of CD47 protein with the cell membrane. (D) In human cells, the PCNT RNA is actively transported towards the centromere while translating to facilitate rapid incorporation into transient pericentriolar condensates. These condensates support the organization of the pericentriolar material and microtubules to allow mitosis to occur normally. (E) Dynein axonemal particles (DynAPs) spatially organize dynein proteins within a condensate environment to promote their appropriate assembly in a “reaction crucible” mechanism. When the condensate environment is disrupted through depletion of Heatr2, Dynein complex assembly is disrupted, axonemal Dynein organization is perturbed, and cilial beating is decreased. (F) The ß-catenin destruction complex is a condensate which forms throughout the cell cycle to degrade the constitutively translated ß-catenin protein. Upon induction of Wnt signaling, the components of the destruction complex are modified causing the complex to disassemble and become sequestered at the plasma membrane. When the destruction complex is sequestered, nascent ß-catenin protein can translocate to the nucleus to perform its functions in Wnt signaling. 

Frontiers in Genetics | www.frontiersin.org 

June 2022 | Volume 13 | Article 931220 

8 

Biomolecular Condensates and Translational Control 

Parker et al. 

structures occurs and sometimes plays a regulatory role in gene expression. 

Indeed, even within stress granules themselves, we now know that some transcripts can be translated. Using the SunTag, an in vivo single-molecule translation reporter, Mateju et al. explored the effects of stress response on translation in G3BP1-labeled stress granules. Counter to previous observations demonstrating that transcripts are typically translationally inactive within stress granules[84] , they discovered that the stress response gene, ATF4, is readily translated within stress granules (Mateju et al. 2020). Although it remains true that many RNAs in stress granules fit the canonical model of stress granule association after translation repression, this discovery illustrates that condensates are permissive to diverse forms of post-transcriptional regulation. 

Among the novel biomolecular condensates associated with active translation are translation factories, locales within the cell where translating ribosomes congregate (Figures 3A,B) (Pizzinga et al., 2019; Morales-Polanco et al., 2021). Some novel condensates serve more nuanced functions, beyond the coordinated, local translational responses mediated by translation factories. These condensates can promote RNA/ protein effector interactions (TIS granules, Figure 3C) (Ma and Mayr, 2018), spatiotemporal regulation of organelle assembly (pericentriolar material and axonemal dynein foci/ dynein axonemal particles, Figures 3D,E) (Huizar et al., 2018; Sepulveda et al., 2018; Lee et al., 2020b; Fingerhut and Yamashita, 2020; Aprea et al., 2021), and even cell-cycle-dependent protein turnover (ß-catenin destruction complexes, Figure 3F) (Chouaib et al., 2020; Nong et al., 2021a). Here, each of these condensates is discussed as a series of short vignettes to highlight the growing breadth of biophysical behaviors and functional roles for biomolecular condensates. 

## 3.2 Translation-Associated “Translation Factory” Condensates 

Beyond the occasional translation of mRNA in stress granules, distinct translation-associated mRNA condensates have been reported (Figure 3). Observations have revealed the existence of ribosome-rich, actively translating puncta, or “translation factories,” (Dufourt et al., 2021) such as Glycolytic-bodies (G-bodies) or Core Fermentation (CoFe) granules and translation factor granules, among others (Huizar et al., 2018; Pizzinga et al., 2019; Lee et al., 2020b; Chouaib et al., 2020; Fingerhut and Yamashita, 2020; Fuller et al., 2020; Nong et al., 2021a; Aprea et al., 2021; Morales-Polanco et al., 2021). 

Early evidence suggests that many translation factories behave as biomolecular condensates to promote specific regulatory outcomes. In G-bodies, RNAs and intrinsically disordered regions of glycolytic enzymes are required to form gel-like condensates (Jin et al., 2017; Fuller et al., 2020). These RNPs display the hallmark behaviors of condensates: exchange with the surrounding cytoplasm and fusion of separate droplets (Fuller et al., 2020). In CoFe granules, the TRICK assay demonstrated that RNAs are translated in the granules while translation inhibition assays demonstrated active translation is required for glycolytic mRNAs to localize to CoFe granules (Halstead 

et al., 2016; Morales-Polanco et al., 2021) (Figure 3A). Ultimately, the organization of glycolytic enzymes in translation factory condensates increases the competitive fitness of yeast under hypoxic conditions compared to cells without the condensate organization (Fuller et al., 2020). Notably, CoFe granules have also been observed in HeLa cells, suggesting this may be a conserved mechanism for regulating glycolysis pathways (Morales-Polanco et al., 2021). 

Similarly, translation factor RNAs translate in translation factories in yeast (Pizzinga et al., 2019) (Figure 3B). These translation factories, termed translation factor granules, are a heterogeneous composition of initiation, elongation, and termination factor RNAs, which polarize towards the budding daughter cell under normal growth conditions. Supporting condensate behavior, these translation factories disperse upon treatment with aliphatic alcohol and fuse with P-bodies upon glucose deprivation. As with G-bodies/CoFe granules, translation factor granules contain actively translating RNAs as confirmed by TRICK (Halstead et al., 2016). When the polarization of translation factor granules is disrupted, as with impairment of the transport factors She2p or She3p, yeast strains fail to undergo filamentous growth. This demonstrates a role for these translation factories in regulating cell polarization and competitive fitness in the wild. 

The organization of RNAs into translation factory condensates appears thematic in its capacity to promote competitive fitness and promote cellular viability. Translation-associated condensates are also being implicated in the misregulation of translation. Recent data has provocatively suggested that solid-like amyloid condensates may facilitate stress-response-induced translation in the nucleus to preserve cell viability (Theodoridis et al., 2021). While more comprehensive screening is needed to define the breadth and functions of translation factory-associated RNAs, their regulation is interesting nonetheless. Understanding what coordinates the spatial organization of mRNAs and their relationship to the translation state within these condensates will provide a deeper understanding of the mechanisms regulating gene expression. 

## 3.3 TIS Granule Condensates Mediate Protein-Effector Interactions 

The ER is associated with the local translation of secreted or membrane proteins (Walter and Blobel, 1981; Walter and Johnson, 1994; Ast et al., 2013). Recent discoveries have added complexity to this model, however. A novel ER-associated condensate called the TIS granule facilitates local translation and protein-effector assembly adjacent to the ER (Ma and Mayr, 2018; Ma et al., 2021). 

TIS granules appear as an extraluminal, space-filling condensate interleaved with the ER containing the RBP TIS11B and its RNA targets. TIS granules form a mesh-like rather than spherical structure and can only undergo partial fusion events suggesting they behave as a gel-like condensate (Ma et al., 2021). Even so, these structures behave with liquid-like dynamics, demonstrating rapid recovery of TIS11B fluorescence after photobleaching. This paradoxical behavior is mediated through extensive RNA-RNA interactions. By forming RNA interaction networks, TIS granules retain RNA while allowing 

Frontiers in Genetics | www.frontiersin.org 

June 2022 | Volume 13 | Article 931220 

9 

Biomolecular Condensates and Translational Control 

Parker et al. 

interacting proteins such as TIS11B to dynamically flux through the condensate environment (Ma et al., 2021). 

Within TIS granules, TIS11B binds the transcript CD47 at AU-rich elements present only in the longer of two alternativelyspliced 3′UTR isoforms resulting in its localization to the TIGER (TIs Granule ER) domain. This distinct environment promotes CD47 protein interaction with the effector protein, SET, in a splice-variant-specific manner. The extended mesh-like structure of TIS granules may provide an expanded surface area for these interactions to occur (Ma and Mayr, 2018). Ultimately, this condensate-mediated complex formation promotes increased membrane localization of the CD47 protein compared to protein translated from the short, non-TIS granule localized CD47 isoform. The TIS granule demonstrates how transcript localization in condensates can mediate specific protein-protein interactions and fate directed by untranslated mRNA elements. 

## 3.4 Local Translation of PCNT RNA Correlates Rapid Condensate-Like Growth of the Pericentriolar Material 

Post-transcriptional regulation in condensates can transcend the protein-effector interactions observed in TIS granules and support the organization of entire organelles. One example is the cotranslational localization of PCNT mRNA to the pericentriolar material (PCM). 

At the onset of mitosis, the PCNT protein promotes condensation of PCM surrounding the centrosome (Woodruff et al., 2017; Sepulveda et al., 2018). This condensation is in part organized by localization of PCNT mRNA to centrosomes in a translation- and dynein-dependent manner during centrosome maturation (Sepulveda et al., 2018). PCNT mRNA localization combats the kinetic challenge of transporting and synthesizing this large protein (3336 amino acids in humans) to direct PCM and centrosome formation during the short period of early mitosis. 

Upon localization, PCNT protein forms dynamic pericentriolar granules. Supporting their condensate behavior, these granules are sensitive to aliphatic alcohols in vivo. Additionally, the N-terminal low complexity region of the protein displays rapid recovery after photobleaching, has a distinct phase boundary, and granules can coalesce and deform (Jiang et al., 2021). The PCNT condensates can then recruit other PCM components and ultimately promote microtubule nucleation. Over a short time, the PCM appears to “mature” into more solid-like structures, posited to withstand the extensive forces of mitosis (Woodruff et al., 2015; Woodruff et al., 2017). This dynamic but transient condensate behavior of PCNT granules in organizing the PCM illustrates that biomolecular condensates can support the formation of entire organelles over brief periods. 

## 3.5 Assembly of Axonemal Dynein Within Condensates is Required for Cilial Beating 

Dynein complexes comprising the primary minus-end-directed microtubule motor are essential for the normal movement of cilia. Axonemal dynein foci, otherwise known as Dynein 

Axonemal Particles (DynAPs), are essential for assembling these dynein complexes (Huizar et al., 2018; Lee et al., 2020b; Fingerhut and Yamashita, 2020; Aprea et al., 2021). DynAPs spatially organize inner and outer dynein arm components and their partners to promote proper assembly and subsequent axonemal distribution of dynein complexes in Xenopus multiciliated cells. 

These granules demonstrate standard condensate behaviors. DynAPs components recover rapidly from photobleaching, readily undergo fission and fusion, and even share some, but not all, components with stress granules (Huizar et al., 2018). The condensate behavior of DynAPs supports the assembly of axonemal dynein complexes through a “reaction crucible” mechanism. Dynein components are maintained stably within the DynAPs, while dynein axonemal assembly factors and other chaperones can flux through the condensate to promote functional complex organization (Huizar et al., 2018). When the condensates are made less mobile by depletion of the DynAP protein Heatr2, ciliary beating decreases, suggesting that the dynamic exchange of assembly factors in DynAPs is essential for proper dynein complex assembly (Huizar et al., 2018). In turn, loss of axonemal dynein causes defects in ciliary beating, cell motility, and in some instances, sterility (Fingerhut and Yamashita, 2020; Aprea et al., 2021). These defects demonstrate the importance of condensates in promoting proper complex assembly, preventing inappropriate interactions between complexes, and the ultimate function of organelles and the cell. 

## 3.6 The ß-Catenin Destruction Complex 

One particularly striking form of condensate-mediated posttranscriptional regulation is the ß-catenin “destruction complex.” The destruction complex is a condensate formed through the multivalent interaction of Axin and APC proteins (Nong et al., 2021a). In vivo Axin has been shown to have condensate behavior as evidenced by its fusion and recovery after photobleaching, while further support comes from its salt sensitivity and concentration-dependent phase-separation (Nong et al., 2021b). 

The striking aspect of the destruction complex is that ß- catenin mRNA perpetually translates throughout the cell cycle within the destruction complex, but the ß-catenin protein is rapidly degraded in these condensates. Within the destruction complex, ß-catenin phosphorylation by Axin-recruited kinases promotes subsequent proteasomal degradation. However, upon the activation of Wnt signaling, destruction complex proteins are recruited to the cell membrane (Chouaib et al., 2020). The sequestration of destruction complex components dissolves the condensate (Chouaib et al., 2020). At this point, ß-catenin safely transits to the nucleus to perform its signaling functions. This constant cycle of protein synthesis and degradation allows for the rapid and specific response required for functional Wnt signaling as the cell cycle progresses while preventing the dominantnegative effects that occur in the presence of constitutive ß- catenin protein (Nong et al., 2021a). This complex regulation demonstrates how concentrating transcripts within condensates can overcome kinetic challenges to meet the needs of the cell. 

Frontiers in Genetics | www.frontiersin.org 

June 2022 | Volume 13 | Article 931220 

10 

Biomolecular Condensates and Translational Control 

Parker et al. 

Overall, cytoplasmic biomolecular condensates represent dynamic environments. Germ granules, stress granules, and P bodies are enriched for translationally inactive transcripts, but newly discovered roles for condensates in post-transcriptional regulation adds complexity to these models with many examples of condensates that form in association with active translation or for the purpose of regulating translational outcomes. Even condensates long thought to house translationally repressed RNAs, such as stress granules, can host the translation of a subset of their constituents. As a result, the functional purpose of organizing RNA and protein into biomolecular condensates is an active field of research with many remaining questions. 

## 4 CONCLUSION 

Though the exact functions of many biomolecular condensates remain elusive, the fact remains: mRNA localization, transcript function, and translational control are intimately linked to these phase-separated organelles. It is advantageous to translate proteins when and where they are required and to maintain translational repression when translation would be hazardous to cell viability. It is increasingly apparent that mRNA accumulation within biomolecular condensates is integral to this regulation. 

Many unanswered questions remain. A key challenge will be to determine where RNA condensation itself is essential. In some classic examples, such as the germ granule RNAs in Drosophila, localization is clearly important in development as loss of germ granules causes severe morphogenic phenotypes and lethality (Voronina et al., 2011). However, the functional effects of removing any particular transcript from a condensate are challenging to study. Disruption of condensates can result in the misregulation of the entire organelle. Even when experimenting with one transcript, the localization and translation regulatory elements are often difficult or impossible to separate, causing pleiotropic effects when inducing their mislocalization (D’Agostino et al., 2006; Jadhav et al., 2008; Parker et al., 2020; Paquin et al., 2007; Chartrand et al., 2002; Hüttelmaier et al., 2005). Thus, it is uncertain whether RNA condensation is a causative, redundant, reinforcing, or symptomatic effect of regulatory control in many instances. 

Another challenge is understanding the relationships between the cytoplasmic RNP condensates such as stress granules, P-bodies, and germ granules given that many of their protein and RNA components overlap (Figure 1B). Do they share an evolutionary origin? Do they communicate with one another? Are there pathways that transfer mRNAs from condensate to condensate? How do these largely repressive condensates relate to translation-associated condensates like translation factories? Increased application of in vivo imaging will reveal which mRNAs are true long-term residents of condensates, which are merely migrating through them, and how this correlates with their translational regulation. 

Additionally, it will be interesting to continue exploring the structural role of RNA itself in mediating phase separation. Several studies have demonstrated that mRNA can scaffold 

condensates, such as RPS28B, which recruits its own protein to scaffold P-bodies, and the Ashbya gossypia mRNAs CLN3, BNI1, and SPA2 that assist in determining the specificity of Whi3 droplets (Langdon et al., 2018a; Fernandes and Buchan, 2020). Incredibly, some mRNA sequences appear to have intrinsic localization cues. The BglG mRNA in E. coli may localize to cell membranes through a PolyU tract, which can interact electrostatically with membranes in vitro (Nevo-Dinur et al., 2011; Kamat et al., 2015). Furthermore, some RNAs form homotypic clusters in vivo or self-segregate in vitro (Little et al., 2015; Trcek et al., 2015; Langdon et al., 2018b; Tauber et al., 2020). Understanding the fundamental physics of RNA interactions with cellular components will inevitably provide insight into how condensates form, their internal dynamics, and their ultimate functional effects. 

Though a complete understanding of condensates remains unclear, their defects can result in pronounced phenotypes and human disease. Defects in mouse germ granule components impair spermatogenesis (Lehtiniemi and Kotaja, 2018). In Drosophila and Xenopus, defects in germ granules prevent germline development, while in C. elegans, loss of P granules causes germline transcriptomic changes and can result in immediate, temperature-sensitive, or multi-generational progressive sterility (Kawasaki et al., 1998; Wang and Reinke, 2008; Dodson and Kennedy, 2019; Ouyang et al., 2019). Stress granules regulate nucleocytoplasmic transport, which misfunctions in amyotrophic lateral sclerosis (ALS) and frontotemporal dementia (FTD) (Fan and Leung, 2016; Zhang et al., 2018a). These transport defects are rescued by perturbing stress granule components (Zhang et al., 2018a). Neurological disorders are also associated with P-body dysregulation as mutations in the DDX6 helicase prevent proper assembly of P-bodies and ultimately result in intellectual disability in humans (Balak et al., 2019). Further, mutants for the P-body proteins DCP-1 and DCP-2 exhibit phenotypes in patterntriggered immunity resulting in pathogen susceptibility (Yu et al., 2019). 

By understanding the components and mechanisms cells use to organize RNA and regulate local translation we can begin to better design experiments. In the lab, developing nuanced genetic tools to control the temporal availability of proteins in living cells could provide new tunable or inducible expression systems. Further, identifying cis-acting elements sufficient for sequestration of transcripts away from their usual destination will allow for dissecting the functions of RNA localization in vivo. An improved understanding will also lead to advances in the treatments of human diseases. In medicine, understanding the mechanisms underlying misregulation of condensates implicated in neurological disorders can impact human health by supporting the search for treatments. Perhaps more importantly, it may reveal the underlying genetics and environmental conditions that contribute to the progression of these diseases allowing for more preventative measures to be taken. 

As this field matures, insights will continue to emerge. The theme that multiple modes of mRNA regulation can occur concurrently within condensates is likely to continue. The interrelatedness between mRNA localization, translation 

Frontiers in Genetics | www.frontiersin.org 

June 2022 | Volume 13 | Article 931220 

11 

Biomolecular Condensates and Translational Control 

Parker et al. 

regulation, decay, and small RNA-mediated regulation will continue to come into focus. Discoveries of highly specialized biomolecular condensates are likely to accelerate as we determine how the biophysical properties of these structures impact the biochemistry of mRNA regulatory control. Finally, the linkages between coordinated translational control at each distinct level of translation initiation, elongation, termination, and recycling are all likely to be important. The field is rich for potential discoveries as mRNA condensation and translation regulatory control emerge from a niche field, studied in a few systems, to a generalizable feature of cell biology. 

## AUTHOR CONTRIBUTIONS 

All authors listed have made a substantial, direct, and intellectual contribution to the work and approved it for publication. 

## REFERENCES 

- Aizer, A., Kalo, A., Kafri, P., Shraga, A., Ben-Yishay, R., Jacob, A., et al. (2014). Quantifying mRNA Targeting to P-Bodies in Living Human Cells Reveals Their Dual Role in mRNA Decay and Storage. J. Cell Sci. 127, 4443–4456. doi:10.1242/ jcs.152975 

- Alberti, S., Gladfelter, A., and Mittag, T. (2019). Considerations and Challenges in Studying Liquid-Liquid Phase Separation and Biomolecular Condensates. Cell 176, 419–434. doi:10.1016/j.cell.2018.12.035 

- Alexander, K. A., Coté, A., Nguyen, S. C., Zhang, L., Gholamalamdari, O., AgudeloGarcia, P., et al. (2021). p53 Mediates Target Gene Association with Nuclear Speckles for Amplified RNA Expression. Mol. Cell 81, 1666e6–1681. doi:10. 1016/j.molcel.2021.03.006 

- Aoki, S. T., Lynch, T. R., Crittenden, S. L., Bingman, C. A., Wickens, M., and Kimble, J. (2021). C. elegans Germ Granules Require Both Assembly and Localized Regulators for mRNA Repression. Nat. Commun. 12, 996. doi:10. 1038/s41467-021-21278-1 

- Aprea, I., Raidt, J., Höben, I. M., Loges, N. T., Nöthe-Menchen, T., Pennekamp, P., et al. (2021). Defects in the Cytoplasmic Assembly of Axonemal Dynein Arms Cause Morphological Abnormalities and Dysmotility in Sperm Cells Leading to Male Infertility. Plos Genet. 17, e1009306. doi:10.1371/journal.pgen.1009306 

- Ast, T., Cohen, G., and Schuldiner, M. (2013). A Network of Cytosolic Factors Targets SRP-independent Proteins to the Endoplasmic Reticulum. Cell 152, 1134–1145. doi:10.1016/j.cell.2013.02.003 

- Balak, C., Benard, M., Schaefer, E., Iqbal, S., Ramsey, K., Ernoult-Lange, M., et al. (2019). Rare De Novo Missense Variants in RNA Helicase DDX6 Cause Intellectual Disability and Dysmorphic Features and Lead to P-Body Defects and RNA Dysregulation. Am. J. Hum. Genet. 105, 509–525. doi:10.1016/j.ajhg.2019.07.010 

- Barbee, S. A., Lublin, A. L., and Evans, T. C. (2002). A Novel Function for the Sm Proteins in Germ Granule Localization during C. elegans Embryogenesis. Curr. Biol. 12, 1502–1506. doi:10.1016/s0960-9822(02)01111-9 

- Bashkirov, V. I., Scherthan, H., Solinger, J. A., Buerstedde, J.-M., and Heyer, W.-D. (1997). A Mouse Cytoplasmic Exoribonuclease (mXRN1p) with Preference for G4 Tetraplex Substrates. J. Cell Biol. 136, 761–773. doi:10.1083/jcb.136.4.761 

- Batista, P. J., Ruby, J. G., Claycomb, J. M., Chiang, R., Fahlgren, N., Kasschau, K. D., et al. (2008). PRG-1 and 21U-RNAs Interact to Form the piRNA Complex Required for Fertility in C. elegans. Mol. Cell 31, 67–78. doi:10.1016/j.molcel. 2008.06.002 

- Boke, E., Ruer, M., Wühr, M., Coughlin, M., Lemaitre, R., Gygi, S. P., et al. (2016). Amyloid-like Self-Assembly of a Cellular Compartment. Cell 166, 637–650. doi:10.1016/j.cell.2016.06.051 

- Boyle, E. I., Weng, S., Gollub, J., Jin, H., Botstein, D., Cherry, J. M., et al. (2004). GO: TermFinder--open Source Software for Accessing Gene Ontology Information and Finding Significantly Enriched Gene Ontology Terms Associated with a 

## FUNDING 

All investigators were supported by National Institutes of Health, National Institute for General Medicine Sciences, Maximizing Investigators’ Research Award (R35 GM124877). EN was supported by an NSF CAREER Award (MCB, 2143849). LW and DP were supported by the NSF GAUSSI Training Grant (DGE-1450032). 

## ACKNOWLEDGMENTS 

We apologize to authors whose papers were not included because of space restraints. We would like to express our appreciation to Geraldine Seydoux, Matt Taliaferro, Marc Nishimura, Jessica Hill, and Robert Williams for productive conversations and constructive suggestions into this document. Some figures were generated with the use of BioRender. 

List of Genes. Bioinformatics 20, 3710–3715. doi:10.1093/bioinformatics/ bth456 

- Brangwynne, C. P., Eckmann, C. R., Courson, D. S., Rybarska, A., Hoege, C., Gharakhani, J., et al. (2009). Germline P Granules Are Liquid Droplets that Localize by Controlled Dissolution/Condensation. Science 324, 1729–1732. doi:10.1126/science.1172046 

- Buchan, J. R., and Parker, R. (2009). Eukaryotic Stress Granules: The Ins and Outs of Translation. Mol. Cell 36, 932–941. doi:10.1016/j.molcel.2009.11.020 

- Chan, S.-P., and Slack, F. J. (2006). microRNA-Mediated Silencing inside P Bodies. RNA Biol. 3, 97–100. doi:10.4161/rna.3.3.3499 

- Chartrand, P., Meng, X. H., Huttelmaier, S., Donato, D., and Singer, R. H. (2002). Asymmetric Sorting of Ash1p in Yeast Results from Inhibition of Translation by Localization Elements in the mRNA. Mol. Cell 10, 1319–1330. doi:10.1016/ s1097-2765(02)00694-9 

- Chen, C., Jin, J., James, D. A., Adams-Cioaba, M. A., Park, J. G., Guo, Y., et al. (2009). Mouse Piwi Interactome Identifies Binding Mechanism of Tdrkh Tudor Domain to Arginine Methylated Miwi. Proc. Natl. Acad. Sci. U.S.A. 106, 20336–20341. doi:10.1073/pnas.0911640106 

- Chen, W., Hu, Y., Lang, C. F., Brown, J. S., Schwabach, S., Song, X., et al. (2020). The Dynamics of P Granule Liquid Droplets Are Regulated by the Caenorhabditis elegans Germline RNA Helicase GLH-1 via its ATP Hydrolysis Cycle. Genetics 215, 421–434. doi:10.1534/genetics.120.303052 

- Chouaib, R., Safieddine, A., Pichon, X., Imbert, A., Kwon, O. S., Samacoits, A., et al. (2020). A Dual Protein-mRNA Localization Screen Reveals Compartmentalized Translation and Widespread Co-translational RNA Targeting. Dev. Cell 54, 773–791. e5. doi:10.1016/j.devcel.2020.07.010 

- Collier, N. C., Heuser, J., Levy, M. A., and Schlesinger, M. J. (1988). Ultrastructural and Biochemical Analysis of the Stress Granule in Chicken Embryo Fibroblasts. J. Cell Biol. 106, 1131–1139. doi:10.1083/jcb.106.4.1131 

- Collier, N. C., and Schlesinger, M. J. (1986). The Dynamic State of Heat Shock Proteins in Chicken Embryo Fibroblasts. J. Cell Biol. 103, 1495–1507. doi:10. 1083/jcb.103.4.1495 

- Courchaine, E. M., Barentine, A. E. S., Straube, K., Lee, D.-R., Bewersdorf, J., and Neugebauer, K. M. (2021). DMA-tudor Interaction Modules Control the Specificity of In Vivo Condensates. Cell 184, 3612e17–3625. doi:10.1016/j. cell.2021.05.008 

- D’Agostino, I., Merritt, C., Chen, P. L., Seydoux, G., and Subramaniam, K. (2006). Translational Repression Restricts Expression of the C. elegans Nanos Homolog NOS-2 to the Embryonic Germline. Dev. Biol. 292, 244–252. doi:10.1016/j. ydbio.2005.11.046 

- Die, R. (1890). Entwicklung Der Geschlechtsorgane Und Des Darmes Bei Chiromomus. Bd. Z furr WZ 50. 

- D’Lima, N. G., Ma, J., Winkler, L., Chu, Q., Loh, K. H., Corpuz, E. O., et al. (2017). A Human Microprotein that Interacts with the mRNA Decapping Complex. Nat. Chem. Biol. 13, 174–180. doi:10.1038/nchembio.2249 

Frontiers in Genetics | www.frontiersin.org 

June 2022 | Volume 13 | Article 931220 

12 

Biomolecular Condensates and Translational Control 

Parker et al. 

- Dodson, A. E., and Kennedy, S. (2019). Germ Granules Coordinate RNA-Based Epigenetic Inheritance Pathways. Dev. Cell 50, 704e4–715. doi:10.1016/j.devcel. 2019.07.025 

- Dufourt, J., Bellec, M., Trullo, A., Dejean, M., De Rossi, S., Favard, C., et al. (2021). Imaging Translation Dynamics in Live Embryos Reveals Spatial Heterogeneities. Science 372, 840–844. doi:10.1126/science.abc3483 

- Eisinger-Mathason, T. S. K., Andrade, J., Groehler, A. L., Clark, D. E., MuratoreSchroeder, T. L., Pasic, L., et al. (2008). Codependent Functions of RSK2 and the Apoptosis-Promoting Factor TIA-1 in Stress Granule Assembly and Cell Survival. Mol. Cell 31, 722–736. doi:10.1016/j.molcel.2008.06.025 

- Ephrussi, A., Dickinson, L. K., and Lehmann, R. (1991). Oskar Organizes the Germ Plasm and Directs Localization of the Posterior Determinant Nanos. Cell 66, 37–50. doi:10.1016/0092-8674(91)90137-n 

- Eulalio, A., Behm-Ansmant, I., Schweizer, D., and Izaurralde, E. (2017). P-body Formation Is a Consequence, Not the Cause, of RNA-Mediated Gene Silencing. Mol. Cell Biol. 27, 3970–3981. doi:10.1128/mcb.00128-07 

- Fan, A. C., and Leung, A. K. L. (2016). RNA Granules and Diseases: A Case Study of Stress Granules in ALS and FTLD. Adv. Exp. Med. Biol. 907, 263–296. doi:10. 1007/978-3-319-29073-7_11 

- Fenger-Grøn, M., Fillman, C., Norrild, B., and Lykke-Andersen, J. (2005). Multiple Processing Body Factors and the ARE Binding Protein TTP Activate mRNA Decapping. Mol. Cell 20, 905–915. doi:10.1016/j.molcel.2005.10.031 

- Fernandes, N., and Buchan, J. R. (2020). RPS28B mRNA Acts as a Scaffold Promoting Cis-Translational Interaction of Proteins Driving P-Body Assembly. Nucleic Acids Res. 48, 6265–6279. doi:10.1093/nar/gkaa352 

- Fingerhut, J. M., and Yamashita, Y. M. (2020). mRNA Localization Mediates Maturation of Cytoplasmic Cilia in Drosophila Spermatogenesis. J. Cell Biol. 219. doi:10.1083/jcb.202003084 

- Folkmann, A. W., Putnam, A., Lee, C. F., and Seydoux, G. (2021). Regulation of Biomolecular Condensates by Interfacial Protein Clusters. Science 373, 1218–1224. doi:10.1126/science.abg7071 

- Fuller, G. G., Han, T., Freeberg, M. A., Moresco, J. J., Ghanbari Niaki, A., Roach, N. P., et al. (2020). RNA Promotes Phase Separation of Glycolysis Enzymes into Yeast G Bodies in Hypoxia. Elife 9, e48480. doi:10.7554/eLife.48480 

- Gallo, C. M., Munro, E., Rasoloson, D., Merritt, C., and Seydoux, G. (2008). Processing Bodies and Germ Granules Are Distinct RNA Granules that Interact in C. elegans Embryos. Dev. Biol. 323, 76–87. doi:10.1016/j.ydbio.2008.07.008 

- Gallo, C. M., Wang, J. T., Motegi, F., and Seydoux, G. (2010). Cytoplasmic Partitioning of P Granule Components Is Not Required to Specify the Germline in C. elegans. Science 330, 1685–1689. doi:10.1126/science.1193697 

- Ganser, L. R., and Myong, S. (2020). Methods to Study Phase-Separated Condensates and the Underlying Molecular Interactions. Trends Biochem. Sci. 45, 1004–1005. doi:10.1016/j.tibs.2020.05.011 

- Garner, C. C., Tucker, R. P., and Matus, A. (1988). Selective Localization of Messenger RNA for Cytoskeletal Protein MAP2 in Dendrites. Nature 336, 674–677. doi:10.1038/336674a0 

- Gavis, E. R., and Lehmann, R. (1994). Translational Regulation of Nanos by RNA Localization. Nature 369, 315–318. doi:10.1038/369315a0 

- Gifford, D. J., Greenwood, J. S., and Bewley, J. D. (1982). Deposition of Matrix and Crystalloid Storage Proteins during Protein Body Development in the Endosperm of Ricinus communis L. Cv. Hale Seeds. Plant Physiol. 69, 1471–1478. doi:10.1104/pp.69.6.1471 

- Gilks, N., Kedersha, N., Ayodele, M., Shen, L., Stoecklin, G., Dember, L. M., et al. (2004). Stress Granule Assembly Is Mediated by Prion-like Aggregation of TIA1. MBoC 15, 5383–5398. doi:10.1091/mbc.e04-08-0715 

- Halstead, J. M., Wilbertz, J. H., Wippich, F., Lionnet, T., Ephrussi, A., and Chao, J. A. (2016). Trick. Methods Enzymol. 572, 123–157. doi:10.1016/bs.mie.2016. 02.027 

- Han, T. W., Kato, M., Xie, S., Wu, L. C., Mirzaei, H., Pei, J., et al. (2012). Cell-free Formation of RNA Granules: Bound RNAs Identify Features and Components of Cellular Assemblies. Cell 149, 768–779. doi:10.1016/j.cell.2012.04.016 

- Hashimshony, T., Feder, M., Levin, M., Hall, B. K., and Yanai, I. (2015). Spatiotemporal Transcriptomics Reveals the Evolutionary History of the Endoderm Germ Layer. Nature 519, 219–222. doi:10.1038/nature13996 

- Hird, S. N., Paulsen, J. E., and Strome, S. (1996). Segregation of Germ Granules in Living Caenorhabditis elegans Embryos: Cell-type-specific Mechanisms for Cytoplasmic Localisation. Dev. Camb Engl. 122, 1303–1312. doi:10.1242/dev. 122.4.1303 

- Hondele, M., Sachdev, R., Heinrich, S., Wang, J., Vallotton, P., Fontoura, B. M. A., et al. (2019). DEAD-box ATPases Are Global Regulators of Phase-Separated Organelles. Nature 573, 144–148. doi:10.1038/s41586-019-1502-y 

- Huang, X., Fejes Tóth, K., and Aravin, A. A. (2017). piRNA Biogenesis in Drosophila melanogaster. Trends Genet. 33, 882–894. doi:10.1016/j.tig.2017. 09.002 

- Hubstenberger, A., Courel, M., Bénard, M., Souquere, S., Ernoult-Lange, M., Chouaib, R., et al. (2017). P-body Purification Reveals the Condensation of Repressed mRNA Regulons. Mol. Cell 68, 144e5–157. doi:10.1016/j.molcel. 2017.09.003 

- Hubstenberger, A., Noble, S. L., Cameron, C., and Evans, T. C. (2013). Translation Repressors, an RNA Helicase, and Developmental Cues Control RNP Phase Transitions during Early Development. Dev. Cell 27, 161–173. doi:10.1016/j. devcel.2013.09.024 

- Huelgas-Morales, G., Silva-García, C. G., Salinas, L. S., Greenstein, D., and Navarro, R. E. (2016). The Stress Granule RNA-Binding Protein TIAR-1 Protects Female Germ Cells from Heat Shock in Caenorhabditis elegans. G3 Genes Genomes Genet. 6, 1031–1047. doi:10.1534/g3.115.026815 

- Huizar, R. L., Lee, C., Boulgakov, A. A., Horani, A., Tu, F., Marcotte, E. M., et al. (2018). A Liquid-like Organelle at the Root of Motile Ciliopathy. Elife 7, e38497. doi:10.7554/eLife.38497 

- Hüttelmaier, S., Zenklusen, D., Lederer, M., Dictenberg, J., Lorenz, M., Meng, X., et al. (2005). Spatial Regulation of β-actin Translation by Src-dependent Phosphorylation of ZBP1. Nature 438, 512–515. doi:10.1038/nature04115 

- Illmensee, K., and Mahowald, A. P. (1974). Transplantation of Posterior Polar Plasm in Drosophila . Induction of Germ Cells at the Anterior Pole of the Egg. Proc. Natl. Acad. Sci. U.S.A. 71, 1016–1020. doi:10.1073/pnas.71.4.1016 

- Ingelfinger, D., Arndt-Jovin, D. J., Lührmann, R., and Achsel, T. (2002). The Human LSm1-7 Proteins Colocalize with the mRNA-Degrading Enzymes Dcp1/2 and Xrnl in Distinct Cytoplasmic Foci. RNA 8, 1489–1501. 

- Jadhav, S., Rana, M., and Subramaniam, K. (2008). Multiple Maternal Proteins Coordinate to Restrict the Translation of C. elegans Nanos-2 to Primordial Germ Cells. Development 135, 1803–1812. doi:10.1242/dev.013656 

- Jain, S., Wheeler, J. R., Walters, R. W., Agrawal, A., Barsic, A., and Parker, R. (2016). ATPase-Modulated Stress Granules Contain a Diverse Proteome and Substructure. Cell 164, 487–498. doi:10.1016/j.cell.2015.12.038 

- Jiang, X., Ho, D. B. T., Mahe, K., Mia, J., Sepulveda, G., Antkowiak, M., et al. (2021). Condensation of Pericentrin Proteins in Human Cells Illuminates Phase Separation in Centrosome Assembly. J. Cell Sci. 134. doi:10.1242/jcs.258897 

- Jin, M., Fuller, G. G., Han, T., Yao, Y., Alessi, A. F., Freeberg, M. A., et al. (2017). Glycolytic Enzymes Coalesce in G Bodies under Hypoxic Stress. Cell Rep. 20, 895–908. doi:10.1016/j.celrep.2017.06.082 

- Kamat, N. P., Tobé, S., Hill, I. T., and Szostak, J. W. (2015). Electrostatic Localization of RNA to Protocell Membranes by Cationic Hydrophobic Peptides. Angew. Chem. Int. Ed. 54, 11735–11739. doi:10.1002/anie.201505742 

- Kawasaki, I., Amiri, A., Fan, Y., Meyer, N., Dunkelbarger, S., Motohashi, T., et al. (2004). The PGL Family Proteins Associate with Germ Granules and Function Redundantly in Caenorhabditis elegans Germline Development. Genetics 167, 645–661. doi:10.1534/genetics.103.023093 

- Kawasaki, I., Shim, Y.-H., Kirchner, J., Kaminker, J., Wood, W. B., and Strome, S. (1998). PGL-1, a Predicted RNA-Binding Component of Germ Granules, Is Essential for Fertility in C. elegans. Cell 94, 635–645. doi:10.1016/s00928674(00)81605-0 

- Kedersha, N. L., Gupta, M., Li, W., Miller, I., and Anderson, P. (1999). RNAbinding Proteins Tia-1 and Tiar Link the Phosphorylation of Eif-2α to the Assembly of Mammalian Stress Granules. J. Cell Biol. 147, 1431–1442. doi:10. 1083/jcb.147.7.1431 

- Kedersha, N., Stoecklin, G., Ayodele, M., Yacono, P., Lykke-Andersen, J., Fritzler, M. J., et al. (2005). Stress Granules and Processing Bodies Are Dynamically Linked Sites of mRNP Remodeling. J. Cell Biol. 169, 871–884. doi:10.1083/jcb. 200502088 

- Khong, A., Matheny, T., Jain, S., Mitchell, S. F., Wheeler, J. R., and Parker, R. (2017). The Stress Granule Transcriptome Reveals Principles of mRNA Accumulation in Stress Granules. Mol. Cell 68, 808e5–820. doi:10.1016/j. molcel.2017.10.015 

- Kipreos, E. T., and van den Heuvel, S. (2019). Developmental Control of the Cell Cycle: Insights from Caenorhabditis elegans. Genetics 211, 797–829. doi:10. 1534/genetics.118.301643 

Frontiers in Genetics | www.frontiersin.org 

June 2022 | Volume 13 | Article 931220 

13 

Biomolecular Condensates and Translational Control 

Parker et al. 

- Kistler, K. E., Trcek, T., Hurd, T. R., Chen, R., Liang, F. X., Sall, J., et al. (2018). Phase Transitioned Nuclear Oskar Promotes Cell Division of Drosophila Primordial Germ Cells. Elife 7, e37949. doi:10.7554/eLife.37949 

- Krishnakumar, P., Riemer, S., Perera, R., Lingner, T., Goloborodko, A., Khalifa, H., et al. (2018). Functional Equivalence of Germ Plasm Organizers. Plos Genet. 14, e1007696. doi:10.1371/journal.pgen.1007696 

- Kroschwald, S., Maharana, S., Mateju, D., Malinovska, L., Nüske, E., Poser, I., et al. (2015). Promiscuous Interactions and Protein Disaggregases Determine the Material State of Stress-Inducible RNP Granules. Elife 4, e06807. doi:10.7554/ eLife.06807 

- Kulkarni, A., and Extavour, C. G. (2017). Convergent Evolution of Germ Granule Nucleators: A Hypothesis. Stem Cell Res. 24, 188–194. doi:10.1016/j.scr.2017. 07.018 

- Langdon, E. M., Qiu, Y., Ghanbari Niaki, A., McLaughlin, G. A., Weidmann, C. A., Gerbich, T. M., et al. (2018). MRNA Structure Determines Specificity of a polyQ-Driven Phase Separation. Science 360, 922–927. doi:10.1126/science. aar7432 

- Langdon, E. M., Qiu, Y., Ghanbari Niaki, A., McLaughlin, G. A., Weidmann, C. A., Gerbich, T. M., et al. (2018). mRNA Structure Determines Specificity of a polyQ-Driven Phase Separation. Science 360, 922927–927. doi:10.1126/science. aar7432 

- Lee, C., Cox, R. M., Papoulas, O., Horani, A., Drew, K., Devitt, C. C., et al. (2020b). Functional Partitioning of a Liquid-like Organelle during Assembly of Axonemal Dyneins. Elife 9, e58662. doi:10.7554/eLife.58662 

- Lee, C. S., Putnam, A., Lu, T., He, S., Ouyang, J. P. T., and Seydoux, G. (2020a). Recruitment of mRNAs to P Granules by Condensation with IntrinsicallyDisordered Proteins. Elife 9, 1–31. doi:10.7554/eLife.52896 

- Lehmann, R., and Nüsslein-Volhard, C. (1986). Abdominal Segmentation, Pole Cell Formation, and Embryonic Polarity Require the Localized Activity of Oskar, a Maternal Gene in drosophila. Cell 47, 141–152. doi:10.1016/00928674(86)90375-2 

- Lehtiniemi, T., and Kotaja, N. (2018). Germ Granule-Mediated RNA Regulation in Male Germ Cells. Reproduction 155, R77–R91. doi:10.1530/rep-17-0356 

- Li, P., Banjade, S., Cheng, H.-C., Kim, S., Chen, B., Guo, L., et al. (2012). Phase Transitions in the Assembly of Multivalent Signalling Proteins. Nature 483, 336–340. doi:10.1038/nature10879 

- Liao, S. E., and Regev, O. (2020). Splicing at the Phase-Separated Nuclear Speckle Interface: a Model. Nucleic Acids Res. 49, gkaa1209. doi:10.1093/ nar/gkaa1209 

- Lin, Y., Protter, D. S. W., Rosen, M. K., and Parker, R. (2015). Formation and Maturation of Phase-Separated Liquid Droplets by RNA-Binding Proteins. Mol. Cell 60, 208–219. doi:10.1016/j.molcel.2015.08.018 

- Little, S. C., Sinsimer, K. S., Lee, J. J., Wieschaus, E. F., and Gavis, E. R. (2015). Independent and Coordinate Trafficking of Single Drosophila Germ Plasm mRNAs. Nat. Cell Biol. 17, 558–568. doi:10.1038/ncb3143 

- Liu, J., Valencia-Sanchez, M. A., Hannon, G. J., and Parker, R. (2005). MicroRNAdependent Localization of Targeted mRNAs to Mammalian P-Bodies. Nat. Cell Biol. 7, 719–723. doi:10.1038/ncb1274 

- Long, R. M., Singer, R. H., Meng, X., Gonzalez, I., Nasmyth, K., and Jansen, R.P. (1997). Mating Type Switching in Yeast Controlled by Asymmetric Localization of ASH1 mRNA. Science 277, 383–387. doi:10.1126/science. 277.5324.383 

- Ma, W., Zheng, G., Xie, W., and Mayr, C. (2021). In Vivo reconstitution Finds Multivalent RNA-RNA Interactions as Drivers of Mesh-like Condensates. Elife 10, e64252. doi:10.7554/eLife.64252 

- Ma, W., and Mayr, C. (2018). A Membraneless Organelle Associated with the Endoplasmic Reticulum Enables 3′UTR-Mediated Protein-Protein Interactions. Cell 175, 1492–1506. e19. doi:10.1016/j.cell.2018.10.007 

- Mahowald, A. P. (1968). Polar Granules ofDrosophila. II. Ultrastructural Changes during Early Embryogenesis. J. Exp. Zool. 167, 237–261. doi:10.1002/jez. 1401670211 

- Manage, K. I., Rogers, A. K., Wallis, D. C., Uebel, C. J., Anderson, D. C., Nguyen, D. A. H., et al. (2020). A Tudor Domain Protein, SIMR-1, Promotes siRNA Production at piRNA-Targeted mRNAs in C. elegans. Elife 9, e56731. doi:10. 7554/eLife.56731 

- Mateju, D., Eichenberger, B., Voigt, F., Eglinger, J., Roth, G., and Chao, J. A. (2020). Single-Molecule Imaging Reveals Translation of mRNAs Localized to Stress Granules. Cell 183, 1801–1812. e13. doi:10.1016/j.cell.2020.11.010 

- McSwiggen, D. T., Mir, M., Darzacq, X., and Tjian, R. (2019). Evaluating Phase Separation in Live Cells: Diagnosis, Caveats, and Functional Consequences. Genes Dev. 33, 1619–1634. doi:10.1101/gad.331520.119 

- Molliex, A., Temirov, J., Lee, J., Coughlin, M., Kanagaraj, A. P., Kim, H. J., et al. (2015). Phase Separation by Low Complexity Domains Promotes Stress Granule Assembly and Drives Pathological Fibrillization. Cell 163, 123–133. doi:10.1016/j.cell.2015.09.015 

- Moon, S. L., Morisaki, T., Khong, A., Lyon, K., Parker, R., and Stasevich, T. J. (2019). Multicolour Single-Molecule Tracking of mRNA Interactions with RNP Granules. Nat. Cell Biol. 21, 162–168. doi:10.1038/s41556-018-0263-4 

- Morales-Polanco, F., Bates, C., Lui, J., Casson, J., Solari, C. A., Pizzinga, M., et al. (2021). Core Fermentation (CoFe) Granules Focus Coordinated Glycolytic mRNA Localization and Translation to Fuel Glucose Fermentation. Iscience 24, 102069. doi:10.1016/j.isci.2021.102069 

- Nevo-Dinur, K., Nussbaum-Shochat, A., Ben-Yehuda, S., and Amster-Choder, O. (2011). Translation-independent Localization of mRNA in E. coli. Science 331, 1081–1084. doi:10.1126/science.1195691 

- Niepielko, M. G., Eagle, W. V. I., and Gavis, E. R. (2018). Stochastic Seeding Coupled with mRNA Self-Recruitment Generates Heterogeneous Drosophila Germ Granules. Curr. Biol. 28, 1872e3–1881. doi:10.1016/j.cub.2018.04.037 

- Nong, J., Kang, K., Shi, Q., Zhu, X., Tao, Q., and Chen, Y. G. (2021). Phase Separation of Axin Organizes the β-catenin Destruction Complex. J. Cell Biol. 220, e202012112. doi:10.1083/jcb.202012112 

- Nong, J., Kang, K., Shi, Q., Zhu, X., Tao, Q., and Chen, Y. G. (2021). Phase Separation of Axin Organizes the β-catenin Destruction Complex. J. Cell Biol. 220, e202012112. doi:10.1083/jcb.202012112 

- Nott, T. J., Petsalaki, E., Farber, P., Jervis, D., Fussner, E., Plochowietz, A., et al. (2015). Phase Transition of a Disordered Nuage Protein Generates Environmentally Responsive Membraneless Organelles. Mol. Cell 57, 936–947. doi:10.1016/j.molcel.2015.01.013 

- Nover, L., Scharf, K. D., and Neumann, D. (1983). Formation of Cytoplasmic Heat Shock Granules in Tomato Cell Cultures and Leaves. Mol. Cell Biol. 3, 1648–1655. doi:10.1128/mcb.3.9.1648-1655.1983 

- Ogura, K.-i., Kishimoto, N., Mitani, S., Gengyo-Ando, K., and Kohara, Y. (2003). Translational Control of Maternal Glp-1 mRNA by POS-1 and its Interacting Protein SPN-4 in Caenorhabditis elegans. Development 130, 2495–2503. doi:10. 1242/dev.00469 

- Okada, M., Kleinman, I. A., and Schneiderman, H. A. (1974). Restoration of Fertility in Sterilized Drosophila Eggs by Transplantation of Polar Cytoplasm. Dev. Biol. 37, 43–54. doi:10.1016/0012-1606(74)90168-7 

- Olafson, K. N., Ketchum, M. A., Rimer, J. D., and Vekilov, P. G. (2015). Mechanisms of Hematin Crystallization and Inhibition by the Antimalarial Drug Chloroquine. Proc. Natl. Acad. Sci. U.S.A. 112, 4946–4951. doi:10.1073/ pnas.1501023112 

- Orrù, S., Coni, P., Floris, A., Littera, R., Carcassi, C., Sogos, V., et al. (2016). Reduced Stress Granule Formation and Cell Death in Fibroblasts with the A382T Mutation of TARDBP Gene: Evidence for Loss of TDP-43 Nuclear Function. Hum. Mol. Genet. 25, ddw276. doi:10.1093/hmg/ddw276 

- Ouyang, J. P. T., Folkmann, A., Bernard, L., Lee, C.-Y., Seroussi, U., Charlesworth, A. G., et al. (2019). P Granules Protect RNA Interference Genes from Silencing by piRNAs. Dev. Cell 50, 716–728. e6. doi:10.1016/j.devcel.2019.07.026 

- Paquin, N., Ménade, M., Poirier, G., Donato, D., Drouet, E., and Chartrand, P. (2007). Local Activation of Yeast ASH1 mRNA Translation through Phosphorylation of Khd1p by the Casein Kinase Yck1p. Mol. Cell 26, 795–809. doi:10.1016/j.molcel.2007.05.016 

- Parker, D. M., Winkenbach, L. P., Boyson, S., Saxton, M. N., Daidone, C., AlMazaydeh, Z. A., et al. (2020). mRNA Localization Is Linked to Translation Regulation in the Caenorhabditis elegans Germ Lineage. Development 147, dev186817. doi:10.1242/dev.186817 

- Pitchiaya, S., Mourao, M. D. A., Jalihal, A. P., Xiao, L., Jiang, X., Chinnaiyan, A. M., et al. (2019). Dynamic Recruitment of Single RNAs to Processing Bodies Depends on RNA Functionality. Mol. Cell 74, 521e6–533. doi:10.1016/j. molcel.2019.03.001 

- Pitt, J. N., Schisa, J. A., and Priess, J. R. (2000). P Granules in the Germ Cells of Caenorhabditis elegans Adults Are Associated with Clusters of Nuclear Pores and Contain RNA. Dev. Biol. 219, 315–333. doi:10.1006/dbio.2000.9607 

- Pizzinga, M., Bates, C., Lui, J., Forte, G., Morales-Polanco, F., Linney, E., et al. (2019). Translation Factor mRNA Granules Direct Protein Synthetic Capacity 

Frontiers in Genetics | www.frontiersin.org 

June 2022 | Volume 13 | Article 931220 

14 

Biomolecular Condensates and Translational Control 

Parker et al. 

- to Regions of Polarized Growth. J. Cell Biol. 218, 1564–1581. doi:10.1083/jcb. 201704019 

- Politz, J. C. R., Tuft, R. A., Prasanth, K. V., Baudendistel, N., Fogarty, K. E., Lifshitz, L. M., et al. (2006). Rapid, Diffusional Shuttling of Poly(A) RNA between Nuclear Speckles and the Nucleoplasm. MBoC 17, 1239–1249. doi:10.1091/ mbc.e05-10-0952 

- Protter, D. S. W., and Parker, R. (2016). Principles and Properties of Stress Granules. Trends Cell Biol. 26, 668–679. doi:10.1016/j.tcb.2016.05.004 

- Putnam, A., Cassani, M., Smith, J., and Seydoux, G. (2019). A Gel Phase Promotes Condensation of Liquid P Granules in Caenorhabditis elegans Embryos. Nat. Struct. Mol. Biol. 26, 220–226. doi:10.1038/s41594-019-0193-2 

- Quarato, P., Singh, M., Cornes, E., Li, B., Bourdon, L., Mueller, F., et al. (2021). Germline Inherited Small RNAs Facilitate the Clearance of Untranslated Maternal mRNAs in C. elegans Embryos. Nat. Commun. 12, 1441. doi:10. 1038/s41467-021-21691-6 

- Rangan, P., DeGennaro, M., Jaime-Bustamante, K., Coux, R. X., Martinho, R. G., and Lehmann, R. (2009). Temporal and Spatial Control of Germ-Plasm RNAs. Curr. Biol. 19, 72–77. doi:10.1016/j.cub.2008.11.066 

- Rao, B. S., and Parker, R. (2017). Numerous Interactions Act Redundantly to Assemble a Tunable Size of P Bodies in Saccharomyces cerevisiae. Proc. Natl. Acad. Sci. U. S. A. 114, E9569–E9578. doi:10.1073/pnas.1712396114 

- Rebagliati, M. R., Weeks, D. L., Harvey, R. P., and Melton, D. A. (1985). Identification and Cloning of Localized Maternal RNAs from xenopus Eggs. Cell 42, 769–777. doi:10.1016/0092-8674(85)90273-9 

- Riggs, C. L., Kedersha, N., Ivanov, P., and Anderson, P. (2020). Mammalian Stress Granules and P Bodies at a Glance. J. Cell Sci. 133, jcs242487. doi:10.1242/jcs. 242487 

- Ripin, N., and Parker, R. (2021). Are Stress Granules the RNA Analogs of Misfolded Protein Aggregates? Rna 28, 67–75. doi:10.1261/rna.079000.121 

- Saha, S., Weber, C. A., Nousch, M., Adame-Arana, O., Hoege, C., Hein, M. Y., et al. (2016). Polar Positioning of Phase-Separated Liquid Compartments in Cells Regulated by an mRNA Competition Mechanism. Cell 166, 1572e16–1584. doi:10.1016/j.cell.2016.08.006 

- Sahin, H. B., Karatas, O. F., Specchia, V., Tommaso, S. D., Diebold, C., Bozzetti, M. P., et al. (2016). Novel Mutants of the Aubergine Gene. Fly 10, 81–90. doi:10. 1080/19336934.2016.1174355 

- Schisa, J. A., Pitt, J. N., and Priess, J. R. (2001). Analysis of RNA Associated with P Granules in Germ Cells of C. elegans Adults. Development 128, 1287–1298. doi:10.1242/dev.128.8.1287 

- Schwartz, J. C., Wang, X., Podell, E. R., and Cech, T. R. (2013). RNA Seeds HigherOrder Assembly of FUS Protein. Cell Rep. 5, 918–925. doi:10.1016/j.celrep.2013. 11.017 

- Sepulveda, G., Antkowiak, M., Brust-Mascher, I., Mahe, K., Ou, T., Castro, N. M., et al. (2018). Co-translational Protein Targeting Facilitates Centrosomal Recruitment of PCNT during Centrosome Maturation in Vertebrates. Elife 7, e34959. doi:10.7554/eLife.34959 

- Seydoux, G., and Fire, A. (1994). Soma-germline Asymmetry in the Distributions of Embryonic RNAs in Caenorhabditis elegans. Dev. Camb Engl. 120, 2823–2834. doi:10.1242/dev.120.10.2823 

- Seydoux, G., Mello, C. C., Pettitt, J., Wood, W. B., Priess, J. R., and Fire, A. (1996). Repression of Gene Expression in the Embryonic Germ Lineage of C. elegans. Nature 382, 713–716. doi:10.1038/382713a0 

- Seydoux, G. (2018). The P Granules of C. elegans: A Genetic Model for the Study of RNA-Protein Condensates. J. Mol. Biol. 430, 4702–4710. doi:10.1016/j.jmb. 2018.08.007 

- Shen, E.-Z., Chen, H., Ozturk, A. R., Tu, S., Shirayama, M., Tang, W., et al. (2018). Identification of piRNA Binding Sites Reveals the Argonaute Regulatory Landscape of the C. elegans Germline. Cell 172, 937e18–951. doi:10.1016/j. cell.2018.02.002 

- Shimada, M., Kawahara, H., and Doi, H. (2002). Novel Family of CCCH-type ZincFinger Proteins, MOE-1, -2 and -3, Participates inC. Elegansoocyte Maturation. Genes cells. 7, 933–947. doi:10.1046/j.1365-2443.2002.00570.x 

- Smith, J., Calidas, D., Schmidt, H., Lu, T., Rasoloson, D., and Seydoux, G. (2016). Spatial Patterning of P Granules by RNA-Induced Phase Separation of the Intrinsically-Disordered Protein MEG-3. Elife 5, 1–18. doi:10.7554/eLife.21337 

- Spike, C., Meyer, N., Racen, E., Orsborn, A., Kirchner, J., Kuznicki, K., et al. (2008). Genetic Analysis of the Caenorhabditis elegans GLH Family of P-Granule Proteins. Genetics 178, 1973–1987. doi:10.1534/genetics.107.083469 

- Strome, S., and Wood, W. B. (1982). Immunofluorescence Visualization of Germline-specific Cytoplasmic Granules in Embryos, Larvae, and Adults of Caenorhabditis elegans. Proc. Natl. Acad. Sci. U.S.A. 79, 1558–1562. doi:10. 1073/pnas.79.5.1558 

- Subramaniam, K., and Seydoux, G. (1999). nos-1 and Nos-2, Two Genes Related to Drosophila Nanos, Regulate Primordial Germ Cell Development and Survival in Caenorhabditis elegans. Dev. Camb Engl. 126, 4861–4871. doi:10.1242/dev. 126.21.4861 

- Suen, K. M., Braukmann, F., Butler, R., Bensaddek, D., Akay, A., Lin, C.-C., et al. (2020). DEPS-1 Is Required for piRNA-dependent Silencing and PIWI Condensate Organisation in Caenorhabditis elegans. Nat. Commun. 11, 4242. doi:10.1038/s41467-020-18089-1 

- Takahashi, M., Higuchi, M., Matsuki, H., Yoshita, M., Ohsawa, T., Oie, M., et al. (2013). Stress Granules Inhibit Apoptosis by Reducing Reactive Oxygen Species Production. Mol. Cell Biol. 33, 815–829. doi:10.1128/mcb.00763-12 

- Tauber, D., Tauber, G., Khong, A., Van Treeck, B., Pelletier, J., and Parker, R. (2020). Modulation of RNA Condensation by the DEAD-Box Protein eIF4A. Cell 180, 411e16–426. doi:10.1016/j.cell.2019.12.031 

- Teixeira, D., Sheth, U., Valencia-Sanchez, M. A., Brengues, M., and Parker, R. (2005). Processing Bodies Require RNA for Assembly and Contain Nontranslating mRNAs. Rna 11, 371–382. doi:10.1261/rna.7258505 

- Tenenhaus, C., Subramaniam, K., Dunn, M. A., and Seydoux, G. (2001). PIE-1 Is a Bifunctional Protein that Regulates Maternal and Zygotic Gene Expression in the Embryonic Germ Line of Caenorhabditis elegans. Genes Dev. 15, 1031–1040. doi:10.1101/gad.876201 

- Theodoridis, P. R., Bokros, M., Marijan, D., Balukoff, N. C., Wang, D., Kirk, C. C., et al. (2021). Local Translation in Nuclear Condensate Amyloid Bodies. Proc. Natl. Acad. Sci. 118, e2014457118. doi:10.1073/pnas.2014457118 

- Toombs, J. A., Sytnikova, Y. A., Chirn, G.-w., Ang, I., Lau, N. C., and Blower, M. D. (2017). Xenopus Piwi Proteins Interact with a Broad Proportion of the Oocyte Transcriptome. Rna 23, 504–520. doi:10.1261/rna.058859.116 

- Trcek, T., Grosch, M., York, A., Shroff, H., Lionnet, T., and Lehmann, R. (2015). Drosophila Germ Granules Are Structured and Contain Homotypic mRNA Clusters. Nat. Commun. 6, 7962. doi:10.1038/ncomms8962 

- Uebel, C. J., Agbede, D., Wallis, D. C., and Phillips, C. M. (2020). Mutator Foci Are Regulated by Developmental Stage, RNA, and the Germline Cell Cycle in Caenorhabditis elegans. G3 (Bethesda) 10, 3719–3728. doi:10.1534/g3.120. 401514 

- Uniacke, J., and Zerges, W. (2008). Stress Induces the Assembly of RNA Granules in the Chloroplast of Chlamydomonas Reinhardtii. J. Cell Biol. 182, 641–646. doi:10.1083/jcb.200805125 

- Vo, H. D. L., Wahiduzzaman, Tindell, S. J., Zheng, J., Gao, M., and Arkov, A. L. (2019). Protein Components of Ribonucleoprotein Granules from Drosophila Germ Cells Oligomerize and Show Distinct Spatial Organization during Germline Development. Sci. Rep. 9, 19190. doi:10.1038/s41598-019-55747-x 

- Voronina, E., Seydoux, G., Sassone-Corsi, P., and Nagamori, I. (2011). RNA Granules in Germ Cells. Cold Spring Harb. Perspect. Biol. 3, a002774. doi:10.1101/cshperspect.a002774 

- Vourekas, A., Alexiou, P., Vrettos, N., Maragkakis, M., and Mourelatos, Z. (2016). Sequence-dependent but Not Sequence-specific piRNA Adhesion Traps mRNAs to the Germ Plasm. Nature 531, 390–394. doi:10.1038/ nature17150 

- Walter, P., and Blobel, G. (1981). Translocation of Proteins across the Endoplasmic Reticulum III. Signal Recognition Protein (SRP) Causes Signal Sequence-dependent and Site-specific Arrest of Chain Elongation that Is Released by Microsomal Membranes. J. Cell Biol. 91, 557–561. doi:10.1083/jcb.91.2.557 

- Walter, P., and Johnson, A. E. (1994). Signal Sequence Recognition and Protein Targeting to the Endoplasmic Reticulum Membrane. Annu. Rev. Cell. Biol. 10, 87–119. doi:10.1146/annurev.cb.10.110194.000511 

- Wan, G., Fields, B. D., Spracklin, G., Shukla, A., Phillips, C. M., and Kennedy, S. (2018). Spatiotemporal Regulation of Liquid-like Condensates in Epigenetic Inheritance. Nature 557, 679–683. doi:10.1038/s41586-018-0132-0 

- Wang, C., Schmich, F., Srivatsa, S., Weidner, J., Beerenwinkel, N., and Spang, A. (2018). Context-dependent Deposition and Regulation of mRNAs in P-Bodies. Elife 7, e29815. doi:10.7554/eLife.29815 

- Wang, G., and Reinke, V. (2008). A C. elegans Piwi, PRG-1, Regulates 21U-RNAs during Spermatogenesis. Curr. Biol. 18, 861–867. doi:10.1016/j.cub.2008.05.009 

Frontiers in Genetics | www.frontiersin.org 

June 2022 | Volume 13 | Article 931220 

15 

Biomolecular Condensates and Translational Control 

Parker et al. 

- Wolf, S. G., Frenkiel, D., Arad, T., Finkel, S. E., Kolter, R., and Minsky, A. (1999). DNA Protection by Stress-Induced Biocrystallization. Nature 400, 83–85. doi:10.1038/21918 

- Woodruff, J. B., Ferreira Gomes, B., Widlund, P. O., Mahamid, J., Honigmann, A., and Hyman, A. A. (2017). The Centrosome Is a Selective Condensate that Nucleates Microtubules by Concentrating Tubulin. Cell 169, 1066–1077. doi:10. 1016/j.cell.2017.05.028 

- Woodruff, J. B., Wueseke, O., Viscardi, V., Mahamid, J., Ochoa, S. D., Bunkenborg, J., et al. (2015). Regulated Assembly of a Supramolecular Centrosome Scaffold In Vitro. Science 348, 808–812. doi:10.1126/science.aaa3923 

- Yang, X., Shen, Y., Garre, E., Hao, X., Krumlinde, D., Cvijović, M., et al. (2014). Stress Granule-Defective Mutants Deregulate Stress Responsive Transcripts. Plos Genet. 10, e1004763. doi:10.1371/journal.pgen.1004763 

- Yang, Y., Fang, Z., Chen, X., Zhang, W., Xie, Y., Chen, Y., et al. (2017). An Overview of Pickering Emulsions: Solid-Particle Materials, Classification, Morphology, and Applications. Front. Pharmacol. 8, 287. doi:10.3389/fphar. 2017.00287 

- Yao, R.-W., Xu, G., Wang, Y., Shan, L., Luan, P.-F., Wang, Y., et al. (2019). Nascent Pre-rRNA Sorting via Phase Separation Drives the Assembly of Dense Fibrillar Components in the Human Nucleolus. Mol. Cell 76, 767e11–783. doi:10.1016/j. molcel.2019.08.014 

- Yokota, S.-i., Yanagi, H., Yura, T., and Kubota, H. (2001). Cytosolic ChaperoninContaining T-Complex Polypeptide 1 Changes the Content of a Particular Subunit Species Concomitant with Substrate Binding and Folding Activities during the Cell Cycle. Eur. J. Biochem. 268, 4664–4673. doi:10.1046/j.14321327.2001.02393.x 

- Youn, J.-Y., Dunham, W. H., Hong, S. J., Knight, J. D. R., Bashkurov, M., Chen, G. I., et al. (2018). High-Density Proximity Mapping Reveals the Subcellular Organization of mRNA-Associated Granules and Bodies. Mol. Cell 69, 517e11–532. doi:10.1016/j.molcel.2017.12.020 

- Youn, J.-Y., Dyakov, B. J. A., Zhang, J., Knight, J. D. R., Vernon, R. M., FormanKay, J. D., et al. (2019). Properties of Stress Granule and P-Body Proteomes. Mol. Cell 76, 286–294. doi:10.1016/j.molcel.2019.09.014 

- Yu, X., Li, B., Jang, G.-J., Jiang, S., Jiang, D., Jang, J.-C., et al. (2019). Orchestration of Processing Body Dynamics and mRNA Decay in Arabidopsis Immunity. Cell Rep. 28, 2194e6–2205. doi:10.1016/j.celrep.2019.07.054 

- Zhang, D., Tu, S., Stubna, M., Wu, W.-S., Huang, W.-C., Weng, Z., et al. (2018). The piRNA Targeting Rules and the Resistance to piRNA Silencing in Endogenous Genes. Science 359, 587–592. doi:10.1126/science.aao2840 

- Zhang, K., Daigle, J. G., Cunningham, K. M., Coyne, A. N., Ruan, K., Grima, J. C., et al. (2018). Stress Granule Assembly Disrupts Nucleocytoplasmic Transport. Cell 173, 958–971. e17. doi:10.1016/j.cell.2018.03.025 

Conflict of Interest: The authors declare that the research was conducted in the absence of any commercial or financial relationships that could be construed as a potential conflict of interest. 

Publisher’s Note: All claims expressed in this article are solely those of the authors and do not necessarily represent those of their affiliated organizations, or those of the publisher, the editors and the reviewers. Any product that may be evaluated in this article, or claim that may be made by its manufacturer, is not guaranteed or endorsed by the publisher. 

Copyright © 2022 Parker, Winkenbach and Osborne Nishimura. This is an openaccess article distributed under the terms of the Creative Commons Attribution License (CC BY). The use, distribution or reproduction in other forums is permitted, provided the original author(s) and the copyright owner(s) are credited and that the original publication in this journal is cited, in accordance with accepted academic practice. No use, distribution or reproduction is permitted which does not comply with these terms. 

Frontiers in Genetics | www.frontiersin.org 

June 2022 | Volume 13 | Article 931220 

16 

