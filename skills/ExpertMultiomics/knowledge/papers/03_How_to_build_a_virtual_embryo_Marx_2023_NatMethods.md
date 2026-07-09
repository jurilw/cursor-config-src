## **How to Build the Virtual Cell with Artificial Intelligence: Priorities and Opportunities** 

Charlotte Bunne 1 _,_ 2 _,_ 3 _,_ 4 _,_ ∗, Yusuf Roohani 1 _,_ 3 _,_ 5∗, Yanay Rosen 1 _,_ 3 _,_ ∗, Ankit Gupta 3 _,_ 6, Xikun Zhang 1 _,_ 3 _,_ 7, Marcel Roed 1 _,_ 3, Theo Alexandrov[8] _[,]_[9] , Mohammed AlQuraishi[10] , Patricia Brennan[3] , Daniel B. Burkhardt[11] , Andrea Califano[10] _[,]_[12] _[,]_[13] , Jonah Cool[3] , Abby F. Dernburg[14] , Kirsty Ewing[3] , Emily B. Fox[1] _[,]_[15] _[,]_[16] , Matthias Haury[17] , Amy E. Herr[16] _[,]_[18] , Eric Horvitz[19] , Patrick D. Hsu[5] _[,]_[18] _[,]_[20] , Viren Jain[21] , Gregory R. Johnson[22] , Thomas Kalil[23] , David R. Kelley[24] , Shana O. Kelley[25] _[,]_[26] , Anna Kreshuk[27] , Tim Mitchison[28] , Stephani Otte[17] , Jay Shendure[29] _[,]_[30] _[,]_[31] _[,]_[32] , Nicholas J. Sofroniew[33] , Fabian Theis[34] _[,]_[35] _[,]_[36] , Christina V. Theodoris[37] _[,]_[38] , Srigokul Upadhyayula[14] _[,]_[16] _[,]_[39] , Marc Valer[3] , Bo Wang[40] _[,]_[41] , Eric Xing[42] _[,]_[43] , Serena Yeung-Levy[1] _[,]_[44] , Marinka Zitnik[45] _[,]_[46] _[,]_[47] , Theofanis Karaletsos 3 _,_ ‡, Aviv Regev 2 _,_ ‡, Emma Lundberg 3 _,_ 6 _,_ 7 _,_ 48 _,_ ‡, Jure Leskovec 1 _,_ 3 _,_ ‡, Stephen R. Quake 3 _,_ 7 _,_ 49 _,_ ‡ 

> ∗ These authors contributed equally. 

> ‡ Correspondence to: Theofanis Karaletsos, Aviv Regev, Emma Lundberg, Jure Leskovec, and Stephen R. Quake. 

> 1 Department of Computer Science, Stanford University, Stanford, CA, USA, 2 Genentech, South San Francisco, CA, USA, 3 Chan Zuckerberg Initiative, Redwood City, CA, USA,[4] School of Computer and Communication Sciences and School of Life Sciences, EPFL, Lausanne, Switzerland,[5] Arc Institute, Palo Alto, CA, USA,[6] KTH Royal Institute of Technology, Science for Life Laboratory, Department of Protein Science, Stockholm, Sweden,[7] Department of Bioengineering, Stanford University, Stanford, CA, USA,[8] Department of Pharmacology, University of California, San Diego, CA, USA,[9] Department of Bioengineering, University of California, San Diego, CA, USA,[10] Department of Systems Biology, Columbia University, New York, NY, USA,[11] Cellarity, Somerville, MA, USA,[12] Vagelos College of Physicians and Surgeons, Columbia University Irving Medical Center, New York, NY, USA,[13] Chan Zuckerberg Biohub New York, NY, USA,[14] Department of Molecular and Cell Biology, University of California, Berkeley, Berkeley, CA, USA,[15] Department of Statistics, Stanford University, Stanford, CA, USA,[16] Chan Zuckerberg Biohub San Francisco, CA, USA,[17] Chan Zuckerberg Institute for Advanced Biological Imaging, Redwood City, CA, USA,[18] Department of Bioengineering, University of California, Berkeley, CA, USA,[19] Microsoft Research, Redmond, WA, USA,[20] Center for Computational Biology, University of California, Berkeley, Berkeley, CA, USA,[21] Google Research, Mountain View, CA, USA,[22] NewLimit, San Francisco, CA, USA,[23] Schmidt Futures, USA,[24] Calico Life Sciences LLC, San Francisco, CA, USA,[25] Chan Zuckerberg Biohub Chicago, IL, USA,[26] Northwestern University, Evanston, IL, USA,[27] Cell Biology and Biophysics Unit, European Molecular Biology Laboratory, Heidelberg, Germany,[28] Department of Systems Biology, Harvard Medical School, Boston, MA, USA, 

> 29 Department of Genome Sciences, University of Washington, Seattle, WA, USA, 30 Brotman Baty Institute for Precision Medicine, Seattle, WA, USA,[31] Seattle Hub for Synthetic Biology, Seattle, WA, USA,[32] Howard Hughes Medical Institute, Seattle, WA, USA,[33] EvolutionaryScale, PBC, USA,[34] Institute of Computational Biology, Helmholtz Center Munich, Munich, Germany,[35] School of Computing, Information and Technology, Technical University of Munich, Munich, Germany,[36] TUM School of Life Sciences Weihenstephan, Technical University of Munich, Munich, Germany, 

> 37 Gladstone Institute of Cardiovascular Disease, Gladstone Institute of Data Science and Biotechnology, San Francisco, CA, USA, 38 Department of Pediatrics, University of California, San Francisco, CA, USA,[39] Molecular Biophysics and Integrated Bioimaging Division, Lawrence Berkeley National Laboratory, Berkeley, CA, USA,[40] Department of Computer Science, University of Toronto, Toronto, Ontario, Canada,[41] Vector Institute, Toronto, Ontario, Canada,[42] Carnegie Mellon University, School of Computer Science, Pittsburgh, PA, USA,[43] Mohamed Bin Zayed University of Artificial Intelligence, Abu Dhabi, United Arab Emirates,[44] Department of Biomedical Data Science, Stanford University, Stanford, CA, USA,[45] Department of Biomedical Informatics, Harvard Medical School, Boston, MA, USA,[46] Kempner Institute for the Study of Natural and Artificial Intelligence, Harvard University, Cambridge, MA, USA,[47] Broad Institute of MIT and Harvard, Cambridge, MA, USA,[48] Department of Pathology, Stanford University, Stanford, CA, USA,[49] Department of Applied Physics, Stanford University, Stanford, CA, USA. 

## **Abstract** 

The cell is arguably the most fundamental unit of life and is central to understanding biology. Accurate modeling of cells is important for this understanding as well as for determining the root causes of disease. Recent advances in artificial intelligence (AI), combined with the ability to generate large-scale experimental data, present novel opportunities to model cells. Here we propose a vision of leveraging advances in AI to construct virtual cells, high-fidelity simulations of cells and cellular systems under different conditions that are directly learned from biological data across measurements and scales. We discuss desired capabilities of such AI Virtual Cells, including generating universal representations of biological entities across scales, and facilitating interpretable _in silico_ experiments to predict and understand their behavior using Virtual Instruments. We further address the challenges, opportunities and requirements to realize this vision including data needs, evaluation strategies, and community standards and engagement to ensure biological accuracy and broad utility. We envision a future where AI Virtual Cells help identify new drug targets, predict cellular responses to perturbations, as well as scale hypothesis exploration. With open science collaborations across the biomedical ecosystem that includes academia, philanthropy, and the biopharma and AI industries, a comprehensive predictive understanding of cell mechanisms and interactions has come into reach. 

## **Main** 

The cell, the fundamental unit of life, is a wondrously intricate entity with properties and behaviors that challenge the limits of physical and computational modeling. Every cell is a dynamic and adaptive system in which complex behavior emerges from a myriad of molecular interactions. Some aspects are remarkably robust to perturbations, such as the elimination of genes or their replacement with homologs from different species. Other aspects are sensitive to even seemingly minor disruptions, such as a point mutation or an external factor that tip cells into dysfunction and disease. 

To understand a cell’s function, scientists have attempted to construct _virtual cell_ models to simulate, predict and steer cell behavior[1][,][2][,][3][,][4][,][5][,][6] . Building on this vision, we use the term _virtual cell_ to define a computational model that simulates the biological functions and interactions of a cell. Existing cell models are often rule-based and combine assumptions about the underlying biological mechanisms with parameters fit from observational data. They generally rely on explicitlydefined mathematical or computational approaches, 

1 

**==> picture [422 x 339] intentionally omitted <==**

**----- Start of picture text -----**<br>
a. Multi-modal measurements across  AI Virtual Cell   Universal<br>different scales of the cell Foundation Model Representations<br>genomic  e.g., A C T C A C T A C T  whole<br>cell information A G A C A T A T G A  genome  molecular UR<br>G C T G T  sequencing<br>information on  e.g., fluorescence<br>molecule localization microscopy cellular UR<br>phenotypic   e.g., multiplex  single-cell<br>information imaging RNA-seq<br>tissue spatial   e.g., spatial  multicellular UR<br>information transcriptomics<br>b. Capabilities and applications of the AI Virtual Cell c. Community and development<br>Reference   Continuous  Intrinsic  Extrinsic<br>Interaction<br>atlas dynamics perturbation perturbation<br>e.g.,<br>Interpretability<br>?<br>Privacy<br>cellular  ? ?<br>Evaluation<br>UR<br>Spatial   Novel cell state  In silico  Digital twin Collaboration<br>niches discovery experimentation<br>B<br>A ? 1. 2.<br>3. Responsibility<br>physical scales<br>**----- End of picture text -----**<br>


Figure 1: Capabilities of the AI Virtual Cell. a. The AI Virtual Cell provides a Universal Representation of a cell state that can be obtained across species and conditions, and generated from different data modalities across scales (molecular, cellular, multicellular). b. The AI Virtual Cell possesses capabilities to represent and predict cell biology. This universality allows the representation to act as a reference that can generalize to previously unobserved cell states, providing guidance for future data generation. Since the representation is shared across modalities, it also remains invariant to the specific data type used to generate it, serving as a virtual representation for unified analysis across modalities. The AI Virtual Cell also allows modeling the dynamics of cells as they transition between different states, whether naturally due to processes such as differentiation or due to genetic variation or artificially through engineered perturbations. Thus, the AI Virtual Cell enables _in silico_ experimentation that would otherwise be cost-prohibitive or impossible in a lab. c. The utility of the AI Virtual Cell depends on its interactions with humans at different levels. At the individual scientist level, it must be accessible through open licenses and the democratization of computing resources. Interpretability can be established through intermediary layers such as language models that allow the virtual cell to communicate its results effectively. At the scientific community level, evaluating the AI Virtual Cell should focus on core capabilities that move beyond narrow benchmarks. Community development will be crucial for ongoing improvements to the virtual cell that remain accessible. At the societal level, the AI Virtual Cell must ensure the privacy of its contents to protect sensitive data. 

such as differential equations[7][,][8][,][9][,][10][,][11] , stochastic simulations[12][,][13][,][14] or agent-based models[15][,][16] . They vary in complexity and cover different defined aspects of cell biology such as transcription[17] and translation[18] , cytoskeletal driven cell behavior[19][,][20] , biochemical networks[21] or metabolic flux[22][,][23] . The first whole-cell model was developed in 2012, representing all 482 genes and molecular functions known for an organism; the bacteria _Mycobacterium genitalium_[9] . Since this pioneering work, genome-wide models have been developed to represent other bacterial organisms, including _Escherichia coli_[23][,][9][,][24][,][25][,][26] . 

Despite their widespread use in modeling biological systems, approaches to date fall short of capturing many aspects of the operations of both bacteria and more complex systems, such as human cells: (1) Multiscale modeling: Cells operate on multiple scales across 

both time and space, from atomic to molecular to ce ~~l~~ lular and histological, with functional properties emerging through nonlinear transformation from one scale to another. (2) Diverse processes with massive numbers of interacting components: Cellular function encompasses numerous interacting processes, such as gene regulation, metabolic pathways and signal transduction. Each process involves a multitude of biomolecular species, in diverse and dynamic configurations and states. (3) Nonlinear dynamics: Most cellular processes are hig ~~h~~ ly nonlinear, such that small changes in inputs can lead to complex changes in outputs. Thus, despite progress in modeling specific cellular processes, these factors collectively pose a substantial roadblock to the construction of a virtual cell. 

Two exciting revolutions in science and technology— in AI and in ’omics—now enable the construction of 

2 

cell models learned directly from data. These parallel revolutions provide an unprecedented opportunity for an ambitious vision of an _AI Virtual Cell_ (AIVC), a multi-scale, multi-modal, large neural network-based model that can represent and simulate the behavior of molecules, cells and tissues across diverse states (Fig. 1). 

Experimentally, the exponential increase in the throughput of measurement technologies has led to the collection of large and growing reference datasets within and across different cell and tissue systems[27][,][28][,][29][,][30] , with data doubling every six months for the past several years[31] , along with the ability to couple these measurements with systematic perturbations[32][,][33][,][34][,][35] . 

Computationally, concurrent advances in AI have enhanced our ability to learn patterns and processes directly from data without needing explicit rules or human annotation[36][,][37][,][38] . Such modeling paradigms have been used successfully in the biomolecular realm, for example to predict three-dimensional molecular structure from sequence[39][,][40][,][41][,][42] and interactions between different molecular components[43][,][44][,][45][,][46][,][47][,][48] . Recent modeling methodologies in AI provide representation and inference tools that satisfy the trifecta of being predictive, generative and queryable, which are key utilities for biological research and understanding. By building on these properties, we argue that we now have the methods to develop a fully data-driven neural network-based representation of an AI Virtual Cell that can accelerate research in biomedicine by enabling fast-paced _in silico_ studies, as well as powerful bridges between computational methods and confirmatory wet-lab experimentation (Fig. 1). 

The creation of an AIVC will enable a new era of high-fidelity simulation in biology, in which cancer biologists model how specific mutations transition cells from healthy to malignant; developmental biologists forecast how developmental lineages evolve in response to perturbation in specific progenitor cells; microbiologists predict the effects of viral infection on not just the infected cell but also its host organism. AIVCs will empower experimentalists and theorists alike, by transforming the means by which hypotheses are generated and prioritized, and allowing biologists to span a dramatically expanded scope, better fitting the enormous scales of biology. Although the cellular models may not always directly identify mechanistic relationships, they can be viewed as tools for effectively narrowing the search space for mechanistic hypotheses, thereby accelerating the discovery of underlying factors behind cellular function. 

This Perspective article is based on extensive community discussions, including a workshop hosted by the Chan Zuckerberg Initiative, and aims to ignite the formation of a collaborative research agenda for a largescale, long-term initiative with a roadmap for developing, implementing, and deploying AI Virtual Cells. We describe a vision catalyzed by emerging advances in 

AI in cell biology and their application to constructing virtual representations of cells. We lay out priorities and opportunities across data generation, AI models, benchmarking, interpretation and ensuring biological veracity and safety (Box 1). By encouraging interdisciplinary collaborations in open science—spanning academia, philanthropy, and the biopharma and AI industries—we posit that a comprehensive understanding of cellular mechanisms is within reach. AI Virtual Cells have the potential to revolutionize the scientific process, lead to the understanding of novel biological principles and augment human intelligence to underpin future breakthroughs in programmable biology, drug discovery and personalized medicine (Box 2). 

## **AI Virtual Cells** 

Our view of an AI Virtual Cell is a learned simulator of cells and cellular systems under varying conditions and changing contexts, such as differentiation states, perturbations, disease states, stochastic fluctuations, and environmental conditions (Fig. 1). In this context, a virtual cell should integrate broad knowledge across cell biology. Virtual cells must work across biological scales, over time, and across data modalities, and should help reveal the programming language of cellular systems and provide an interface to use it for engineering purposes. 

In particular, an AI Virtual Cell needs to have capabilities that allows researchers to: (1) Create a universal representation of biological states across species, modalities, datasets and contexts, including cell types, developmental stages and external conditions; (2) Predict cellular function, behavior and dynamics, as well as uncovering the underlying mechanisms; (3) Perform _in silico_ experiments to generate and test new scientific hypotheses and guide data collection to efficiently expand the virtual cell’s abilities. 

Next, we elaborate on these key capabilities and discuss approaches for how to achieve them. 

## **Universal representations** 

An AIVC would map biological data to universal representational spaces (Fig. 1a), facilitating insights into shared states and serving as a comprehensive reference. These universal representations should integrate across three physical scales: molecular, cellular and multicellular, and accommodate contributions from any relevant modality and context (Fig. 1a). This integration will allow researchers to complement new data with existing information within the AIVC, leveraging its extensive biological knowledge to bridge gaps between different data. Such a comparison with prior data would provide a comprehensive context for every analysis. 

Importantly, the multilevel representation should generalize to new states not present within the data used to train the AIVC. Such an emergent capability 

3 

would unlock discoveries about biological states that have not been directly observed, or might not even occur in nature. For instance, the AIVC’s exposure to similar instances during training, like inflammatory states in macrophages, might enable it to predict previously unknown inflammatory states in microglia. Additionally, the AIVC should be able to predict novel states resulting from interventions (or, equivalently, interventions needed to achieve a novel specified state) offering a range of downstream applications in cell engineering and synthetic biology. 

## **Predicting cell behavior and understanding mechanisms** 

A defining function of an AIVC will be its ability to model cellular responses and dynamics. By training on a wide range of snapshots, time-resolved, non-interventional and interventional datasets collected across contexts and scales, the AIVC can develop an understanding of the molecular, cellular, and tissue dynamics that occur under natural or engineered signals. These signals include external and internal stresses or other factors like chemical (e.g., small molecules) or genetic (engineered or natural) perturbations and their combinations. An AIVC should be able to predict responses to perturbations that have not been previously tested in the lab, while also accounting for the specific features of the cellular context within which the perturbation is being tested. 

The AIVC should also have the capability to simulate the temporal evolution of alterations in cell states in response to both intrinsic or extrinsic factors, along with the resulting multicellular spatial arrangements. By modeling the transient nature of the overall cell state and the continuous flux in cellular conditions, the AIVC could uncover previously unstudied trajectories in diverse dynamic processes like development, maintenance of homeostasis, pathogenesis and disease progression. 

Another critical challenge is understanding the molecular mechanisms underpinning observed phenotypes and trajectories. The AIVC could propose potential causal factors behind phenotypes by simulating the effects of different interventions. Through its multiscale design, the AIVC should be able to extrapolate the basis of cellular function across scales, and link intracellular processes to phenotypes at the cell and tissue level. Thus, the AIVC opens new avenues for investigating mechanisms linked to diverse phenotypes and behaviors. 

Although uncovering a phenotype’s causal factors may not always be feasible through computation alone, the AIVC has the potential to reduce the space of possible hypotheses. Through simulating the effects of different interventions, the AIVC could propose potential causal factors behind phenotypes with corresponding degrees of uncertainty, allowing scientists to validate claims experimentally. 

## **In silico experimentation and guiding data generation** 

For real world utility, a defining function of an AIVC will be its ability to guide data generation and experiment design. An AIVC should be queryable with computational twins of today’s laboratory experiments, here called _Virtual Instuments_ . Virtual experiments could, for example, simulate experiments in a cell type that is challenging to cultivate _in vitro_ , or simulate expensive readouts from low-cost measurements, such as single cell transcriptomes from label free imaging[49] . Virtual experiments could also be used to screen a vast number of possible perturbagens, at a scale that would be impossible in the lab. Such capabilities are invaluable when considering the exponentially larger search space of combinatorial perturbations involving more than one perturbagen[50][,][51][,][52][,][53][,][54] . 

AIVCs will usher in a new paradigm of how computational systems are probed during the design of new biological experiments. In this framework, an AIVC would not only design experiments to validate specific scientific hypotheses, but also to enhance its own capabilities. Equipped with the ability to assign confidence values to its predictions, an AIVC could enable interactive querying to guide experimentalists to the most efficient path for generating additional data for finetuned improvement in low-confidence areas. Extended to an active and iterative lab-in-the-loop process, we envision efficient and focused expansion of the AIVC’s performance. Ultimately, the AIVC might even be able to identify key gaps in its own understanding of biology and propose the most efficient paths to bridge them[55][,][56][,][57][,][58] . 

## **Building the AIVC** 

We envision an AI Virtual Cell as a comprehensive AI framework composed of several interconnected foundation models that represent dynamic biological systems at increasingly complex levels of organization—from molecules to cells, tissues, and beyond. Our approach has two main components: (1) a universal multi-modal multi-scale biological state representation and (2) a set of virtual instruments, which are neural networks that manipulate or decode these representations. While there may be other approaches to building an AIVC, we believe this approach would provide a scaffold that can be scaled in a collaborative and open way. 

We use the term _Universal Representation_ (UR) to refer to an embedding produced by a multi-modal AIVC foundation model. An embedding is a learned numerical representation of data in a continuous vector space. The AIVC transforms high dimensional multiscale multi-modal biological data into embeddings that retain meaningful relationships and patterns. 

The AIVC can capture cell biology at three distinct physical scales by representing (1) molecules and 

4 

their structures found within individual cells, (2) individual cells, as spatial collections of those interacting molecules and structures, and (3) how individual cells interact with one another and the non-cellular environment in a tissue. Each of these scales is represented by a distinct UR, building on abstractions generated by the previous layer, thus linking the different scales. 

In the context of UR, _Virtual Instruments_ (VIs) are neural networks that take URs as input and produce a desired output. We describe two types of VIs: Decoder Virtual Instruments (or Decoders) that take a UR as an input and produce human-understandable output, for example, a cell type label or a synthetic microscope image; and, Manipulator Virtual Instruments (or Manipulators) which take a UR as an input and produce another UR as an output, for example, that of an altered cell state after perturbation. Since these instruments will operate over the same representations, they can be shared and reused across different use cases, experiments and datasets. Thus, we envision that any scientist will be able to build a Virtual Instrument on top of a Universal Representation and share it with the community. The building of VIs that closely resemble real instruments, like a microscope, has the potential to seed the development of instrument specific lab-in-the-loop systems. 

## **Building universal representation across physical scales** 

The AIVC would be a multi-scale foundation model that learns distinct representations of biological entities at each physical scale (Fig. 2c). These representations can be aggregated together and transformed to produce representations at the next higher physical scale. This recurring architectural motif can be applied from the level of individual molecules to the scale of entire tissues and organs granting the model consistency across biological scales (Fig. 2a). Each representation applies universally to that specific class of biological entities. This abstraction allows the virtual cell to seamlessly evolve and incorporate new data, from new modalities or from out-of-distribution sources, since it can all integrate within this general framework. 

In the following, we discuss design principles and data that could be used to construct each physical scale of the AIVC bottom-up. While many existing machine learning architectures could be applied directly to the task of learning functional representations of cellular components (Box 3), we additionally suggest the incorporation of biological inductive biases into the design of these representations, and further modeling innovations should drive the refinement and success of these models. 

**Molecular scale.** The first layer of the virtual cell represents individual molecular species (Fig. 2a,c). While there are many different classes of molecules present in 

a cell, a starting point for the AIVC will be to model the three types of molecules of the central dogma: DNA, RNA and proteins. These can all be represented as sequences of characters; nucleotides or amino acids[59][,][60][,][61][,][62][,][63][,][64][,][65][,][66][,][67] . Such sequence data are particularly well-suited for AI methods originally developed for natural language processing, like large language models (LLMs) (Box 3). Given the high-throughput measurement capabilities for DNA, RNA and protein sequences, there are substantial and growing amounts of training data available. This abundance of data, combined with simple objective functions (such as predicting masked letters in a sequence), provides the key ingredients for effectively training models to generate an initial molecular UR. Furthermore, a biological language model could be trained on all three modalities simultaneously, thus maximizing interoperability and training corpus size. Despite its inherent compatibility with transformers, specific considerations around masking and attention mechanisms must be addressed when applying these models to biological sequence data as opposed to natural language. 

While language modeling approaches have been extensively studied for these core molecules and have proven successful for some of their chemical modifications[68] and various other molecules such as glycans, lipids and metabolites[69][,][70] , they may struggle with other molecular constituents of the cell. Such modeling difficulties might be exacerbated for data that is difficult to fit into a sequence, or very small molecules. Given that the primary building blocks of these entities are atoms, a neural network trained to model molecules at the atomic level[39][,][71] could be a more general choice for this layer. However, models with atomic resolution introduce a substantial computational burden and might be constrained by limited availability of training data. 

**Cellular scale.** The next level of abstraction models individual cell states (Fig. 2a,c). As cellular function is underpinned by the molecular interactions and signaling networks formed in a cell, a cellular UR can be built using representations of molecular and other (e.g., imaging) features describing the organization and abundance of molecular components. The key step here would be to integrate learned representations of molecules with their quantities, and appropriately abstracted locations and timestamps, to create a unified representation of the cell[72][,][73][,][74] . 

Data for the cellular UR consist of measurements mapped to a single cell level such as measurements of the transcriptome (scRNA-seq), chromatin accessibility (scATAC-seq), chromatin modification transcription factor binding, and proteome[75] . Imaging technologies measure cell morphology at subcellular resolution, often together with molecular information[76][,][77][,][78] . For example, fluorescence confocal microscopy can help resolve the subcellular location of the human proteome[79] . Live-cell imaging[80] enables the study of proteins in 

5 

**==> picture [469 x 256] intentionally omitted <==**

**----- Start of picture text -----**<br>
a.    Cellular building blocks, environments, … c.   … behavior, and dynamics.<br>Molecular scale Cellular scale Multicellular scale<br>replication tissue cell division<br>DNA responses to<br>transcription extrinsic<br>& intrinsic<br>target receptor perturbations<br>RNA<br>translation ligand molecular  cell cellular<br>protein interaction interaction cell  differentiation cell<br>metabolites migration<br>spatial organization<br>b.    Building the AI Virtual Cell through Universal Representations … d.   … and Virtual Instruments.<br>Molecular scale Cellular scale Multicellular scale e.g., for the cellular scale<br>C A T  DNA nucleus e.g., phenotypic readouts             from imaging and omics Modeling  spatial interactions and cell-cell communication. Manipulator  Virtual Instruments<br>A<br>…G  molecular Universal  cellular Universal  unperturbed  cell UR  e.g.,  chemical or              genetic perturbation<br>U C A  RNA Representation Representation perturbed  cell UR<br>A<br>multicellular<br>Universal<br>Representation cell UR e.g., changes in<br>GPRYTNLSYIGEMVRGQVFDV protein phenotype<br>EGAYGMVCSAY<br>DNVNKVRVAIKKISPFEHQTYC cell UR<br>QRTLREIKIL… Decoder Virtual Instruments<br>Physical cell<br>AI Virtual Cell<br>DNA language model<br>…<br>**----- End of picture text -----**<br>


Figure 2: Overview of the AI Virtual Cell. a. Similar to biological cells, b. the AI Virtual Cell models cell biology across different physical scales, including molecular, cellular, and multicellular. Along the physical dimension, the first scale models the state and interactions of individual molecules, such as those of the central dogma, as well as additional molecules like metabolites. Molecules can be represented as sequences or atomic structures. The next scale represents cells as collections of these molecules. For example, such cells contain a genetic sequence, RNA transcripts and some quantities of proteins. Molecules within cells have specific locations that may be related to their function. The final scale models the interactions between cells, how they communicate and form complex tissues. Each scale relies on Universal Representations that are learned from multi-modal data and are integrating URs from the previous scale. c. To capture the behavior and dynamics of physical cells, its components, or collections, d. the AI Virtual Cell comprises Virtual Instruments. On the cellular scale, for example, Manipulator VIs simulate how cell states change as cells divide, migrate, develop from progenitor states, or respond to perturbations through learned transitions in the URs. Decoder VIs allow to decode the cell UR, e.g., to understand phenotypic properties. 

living cells using time-lapse microscopy. Cryo-electron microscopy determines biomolecular structures at nearatomic resolution[81][,][82] . Super-resolution microscopy offers deeper insights into molecular processes through single-molecule imaging in living systems[83][,][84][,][85] . Complementing imaging approaches, mass spectrometry and proximity-dependent labeling can unveil proteinprotein associations and provide deeper insights into cell structure and signaling network rewiring[86][,][87] . 

From the model architecture perspective, vision transformers[88] or models leveraging convolutional neural networks (CNNs)[89][,][90] are widely applicable to biological images to model across multiple imaging channels capturing different biological features[91][,][92][,][93][,][94] , while being robust to distribution shift and batch variability[95] . Autoencoders and transformers have been successfully applied for learning representations for sequence-based data[96][,][97][,][73][,][98][,][99] . Using AI algorithms to integrate different data modalities collected with sequencing and imaging technologies creates a multi-view model of the cell that can be both dynamic and predictive[100][,][101][,][102] . 

As the AIVC model grows in complexity, it is crucial to also model cellular organelles and membraneless compartments[103] as units that play specific roles within the cell. Robustly capturing the functions of these units is vital to ensure accurate predictions, mechanistic interpretability and model generalizability. 

Given their prevalence, the cellular UR will initially rely on transcriptomics measurements, while imaging modalities will be key for continued modeling of cellular spatial organization and dynamics. 

**Multicellular scale.** At the third layer of abstraction, the AIVC models the organization of cells into a multicellular UR (Fig. 2a,c). This layer allows for the exploration of how cell-cell interactions, largely governed by spatial proximity, combine into tissues, organs and, ultimately, whole organisms. Multicellular interactions can be analyzed after tissue dissociation (such as in scRNA-seq)[104] or _in situ_ in a 2D section or 3D volume, where the tissue structure is preserved. Building the AIVC will require integration across available modalities that provide spatial insights, i.e., both spatial molecular profiling as well as non-molecular tissue imaging data. 

There are multiple methods to profile the spatial location of RNA[105] , and proteins[106] in cells, along with various imaging methods for select molecular species (e.g., immunohistochemistry), or with stains for tissue strucutre alone (e.g., haematoxylin and eosin (H&E)). Spatial molecular biology is currently a very active area of research and method development. While publicly available data are still limited, we foresee a rapid development in this domain providing multi-omic 2D and 

6 

3D datasets. A more generalized data generation effort together with open frameworks for spatial data[107] could greatly accelerate modeling at the multicellular scale. 

The relative organization of cells within a 2D tissue section and 3D tissue volume can be represented using a graph or point cloud. The multicellular UR can be derived from such data using graph-learning techniques such as graph neural networks (GNNs)[108] and equivariant neural networks (ENNs)[109] . For image-based data, convolutional neural networks or vision transformers can be applied (Box 3). 

## **Predicting cell behavior and understanding mechanism** 

Virtual instruments are the “tools” that operate on UR embeddings and perform various functions and tasks. By altering universal representations of molecules, cells and tissues, Manipulators can abstract complex dynamic processes (Fig. 2b) more simply as transitions between (distributions of) their representations (Fig. 2d). Similarly, Decoders can take an embedding of biological entities and predict one or more concrete properties, for example, physical structure, cell type/state, fitness, expression or drug response. 

The design of a wide array of Manipulators provides us with an unprecedented set of tools for modeling cell behavior and dynamics: Generative AI approaches such as diffusion models[110] or autoregressive transformers[111] , i.e., model architectures that capture heterogeneity and parameterize continuous time dynamics, can predict a future state or evolution of a cell or molecular state[71][,][112] (Box 3). Using integrated data from time-lapse imaging[80] , gene expression profiles[104][,][113][,][114] , and other modalities, Manipulators can allow inferring the phenotypic progression from stem cell to differentiated cell, while capturing the influence of both genetic factors and environmental conditions —through learned interpolations and extrapolations between multi-scale URs of different cell states. Similarly, they allow predicting the effect of treatments on patients, given a virtual representation of a patient’s molecular profile. 

Furthermore, variations in cellular URs can be linked to corresponding changes in molecular states or their spatial localization, influenced by downstream factors like genetic variants or functional changes in proteins that are represented in a lower scale of the AIVC. Leveraging the ability of Manipulators to model temporallyresolved molecular and cellular events, Decoders of the AIVC could potentially identify cellular components, molecular pathways, and their interactions that contribute to each prediction and process. As such, the multi-scale design of the AIVC may unveil mechanistic hypotheses of such processes. 

## **In silico experimentation and guiding data generation** 

Manipulator Virtual Instruments operating in the UR space could further enable the exploration of a broad range of hypotheses through _in silico_ experiments that virtually perturb a cell model. This might be achieved by predicting changes in the URs following a perturbation prompt (Fig. 2d)[50][,][53][,][54][,][52] . 

The design of Manipulators that predict transitions in the UR upon an _in silico_ input can build on conditional generative models: Deep learning architectures like conditional deep generative models[37] allow _generating_ the desired UR based on the property or context of interest (Box 3). Here, high-throughput perturbation screens —based on RNA-seq[104][,][32][,][115][,][33] , optical pooled screens (OPS)[34][,][49][,][116][,][117] , or other technologies— offer a rich resource through which the AIVC can be trained to predict these effects. By conditioning on specific perturbations—such as environmental changes, genetic mutations, or chemical treatments—the generative model might produce a new UR reflecting the predicted cellular response. This conditioning could be achieved through learned or pre-computed embeddings of the affected molecular targets. Chemical compounds, small molecules and metabolites could be embedded based on their chemical properties. Additionally, large language models trained on comprehensive scientific literature and biological databases, such as gene ontology or drug banks, could further provide a rich contextual background used for conditioning the generative model, e.g., through considering wide range of interactions and side effects. 

Virtual Instruments can be designed so that predictions are accompanied by estimates of model uncertainty[118][,][119] . Under a Bayesian formulation of its predictive function, the predictions made for cell perturbation outcomes could include an uncertainty score, either implicitly via inference, deep kernels[120][,][121] , or through explicit estimation of the full posterior over model parameters[122][,][123] . Some practical approaches utilize model ensembles[124] or conformal predictions[125] . By assigning specific confidence levels to its predictions, the AIVC can call methods for computing the expected value of additional data or approximations referred to in machine learning as active learning, to guide experimental data collection[55][,][56] for expanding its UR. Alternatively, methods for computing the expected value of information could be used to guide data generation with the goal of optimizing a desired biological property[119] . Lastly, through its ability to conduct _in silico_ experiments and suggest additional informative experiments, the AIVC could become an integrative part of lab-in-theloop schemes. This allows not only for a seamless experimental validation of its predictions, but also a sequence of experiments, predictions and generations of hypotheses that gradually improve our systematic understanding of molecular circuits that drive biological functions. 

7 

## **Data needs and requirements** 

A key consideration for the AIVC is which datasets and modalities must be collected to enable its effective construction. Unlike traditional experimental design, where data are generated to test specific scientific hypotheses, data collection for training the AIVC should be focused on ensuring the broad applicability and generalizability expected of the AIVC. To meet these ambitions, data would ideally span different domains and modalities, capture the heterogeneity and diversity of biological variability, and enable models to distinguish between technical (measurement) noise, stochastic biological variation and physiological differences. 

Data generation will require simultaneous exploration of temporal and physical scales, while allowing for system perturbations. Here, classical imaging technologies[126][,][127][,][128] , including live-cell, and newer structural imaging technologies like cryo-electron tomography and soft X-Ray tomography[129][,][81][,][130] , as well as novel spatial omics technologies[131][,][132][,][133] , offer opportunities to model biomolecules and functions across scales. Furthermore, biological processes span a vast range of timescales, from the fastest reactions happening in picoseconds, to a cell division happening in a day, tumor development occurring over years, and neurodegeneration over decades. The recent construction of universal cell atlases[134][,][128] may serve as a powerful resource for modeling cellular behavior over longer time scales, such as tissue formation. New approaches will be needed to build comparable data sets which capture the behavior of cells on shorter times scales, e.g., through methods such as live-cell imaging. Besides molecular measurements, an important aspect of data collection will lie in the measurement of biophysical and biochemical cellular properties to provide boundaries of physical and chemical realism to the AIVC. 

Another important driver for the development of AI Virtual Cells will be multi-modal datasets. For example, datasets which bridge molecular and spatial scales, such as single cell transcriptomics data combined with histology to understand how cells interact and what molecular signatures underpin the formation of specialized spatial niches[135] . Further technological development is needed to collect multi-modal data that better captures the relationship between molecular signatures, cell behavior, cellular regulation and organization. 

While a core interest of virtual cell modeling will focus on human datasets for the purpose of understanding disease and aiding the development of novel therapeutics, human datasets are limited in our ability to perform controlled experimentation and perturbations _in vivo_ . Here, the field of 3D tissue biology, including culture systems such as organoids, is emerging as a tool to study the complexities of tissue architecture and function[136] in a 3D environment while allowing perturbations of the system. Another critical avenue to surpass this limitation will be to perform diverse, 

organism-wide profiles of species spanning evolutionary history, across perturbations and under various conditions[137][,][138][,][139][,][140][,][141] . 

Finally, a key aspect of biological data generation will be the exploration of combinatorial spaces: biological spaces are commonly high dimensional, and enumerating their variants is intractable in general, e.g., when considering all possible variants of a genome. Even for combinations of a small number of entities, exemplified in the case of enumerating pairs or sets of perturbations[58][,][115] , experimental design becomes exceedingly challenging. As combinatorial possibilities quickly expand well beyond what is practical experimentally, or even computationally, new methods for their exploration must be developed. 

## **How much data is needed to build the AI Virtual** 

**Cell?** The scale of raw biological data is undeniable, but so is the sheer nominal size of even one human cell system, making first principle estimates challenging. 

For instance, the Short Read Archive of biological sequence data holds over 14 petabytes of information[142] , which is more than one thousand times larger than the dataset used to train ChatGPT[143] . Large parts of this data may be redundant, or have diminishing returns if used for training, and the scaling laws for models’ performances must be investigated thoroughly. 

In addition to data size, data diversity is critical to ensure model quality[144] . Data from humans and model organisms like mice and _E. coli_ are unequally represented in sequence and literature databases, which when used for training, encode strong species biases[144] . Other biases, for example towards specific diseases or human ancestral populations could also reduce the impact of AIVC models[145] . As virtual cell efforts mature, the dialogue between the scientists who develop models, those who generate experimental data and funding organizations must be further intensified. 

## **Model evaluation** 

A more important question for the development of AI Virtual Cells may not be “How to build them?”, but rather “How to build trust in their competence and fidelity?” To this end, a comprehensive and adaptable benchmarking framework will be needed. Although various frameworks already exist for tackling specific biological questions (for example, protein structure prediction models[112] were developed in the context of the CASP evaluation framework), the AIVC will need to demonstrate generalizability across numerous biological contexts and downstream tasks. It must account for dynamic distributions that evolve due to environmental changes, infections, genetic variants and other such factors causing distribution shifts[146] . 

The evaluation of AI Virtual Cells should prioritize both generalizability as well as discovering new biology. 

8 

Generalizability measures how well the model performs in unseen contexts such as novel cell types and genetic backgrounds. It can be evaluated through a cross-modal reconstruction task, such as predicting gene expression given the morphology of a previously unseen cell or the next image in a sequence of microscopy images of cell state. Assessing generalizability builds confidence in the AIVC’s ability to capture core biological processes and understand how they vary across different contexts. Establishing such cross-modal benchmarks to link scales and modalities in cell biology is of imminent priority to the research community, as these tasks are both biologically useful and well-defined. 

Ultimately, AIVC models should be judged on their ability to unlock new ways of understanding biology. Such an evaluation will ensure that model development is aligned with biological relevance. The most useful initial accomplishments will likely be to generate valuable testable hypotheses. For this purpose, validation datasets that are related to phenotypes that are experimentally verifiable may be suitable, such as growth rate of cells, molecular profiles, disrupted protein-protein interactions, or transcription factor binding. 

As the capabilities of AI Virtual Cells improve, we must consider whether statistical measures of performance are adequate, or if interpretability and biological causality would be core requirements. 

## **Interpretability and interaction** 

One of the hallmarks of scientific discovery in biology has been the creation of mechanistic models of a phenomenon under observation. When creating virtual cells, we may have to forgo our ability to build fully mechanistic models, in favor of learning interactions that will generalize from data and predict beyond the observations. However, it is still desirable to strive towards increased interpretability. 

Every AIVC prediction could be substantiated with the corresponding multi-scale interactions that determine resulting states, e.g., understanding how a cellular subsystem or protein complex is disrupted in a diseased tissue can aid development of therapeutic interventions[147][,][148][,][149] . The modular structure of the AIVC will enable researchers to pinpoint specific genes, proteins, or molecular processes involved in each predicted behavior. Patterns in the wiring of large models can also be leveraged to uncover combinatorial biological interactions, such as those between proteins, which can be projected to interpretable spaces without restricting the generality of the original model. While many capabilities of the AIVC rely on predictive tasks, generating mechanistic hypotheses could provide experimental routes to understand and explore the AIVC’s predictions further, and will be vital for the adoption and use of AI Virtual Cells. 

Ultimately, it will be of key interest to build an interactive layer for the AIVC that enables researchers 

of varying expertise to grasp and utilize its predictions effectively. AI Agents, built using large language models, could serve as virtual research assistants, providing an intuitive interface for non-experts[150][,][151][,][57] . Leveraging their extensive knowledge of scientific literature, these language models can offer deeper insights into the predictions made by the AIVC. 

## **An open collaborative approach** 

Creating an AIVC requires tremendous investment, diverse backgrounds and many iterations, and can only be advanced by a concerted open science effort. As a scientific community, we must strive to ensure that both the development and usage of Virtual Cells are accessible and responsive to the entire scientific community. These efforts would greatly benefit from open data resources and data standards, a collaborative platform for cell modeling, and especially open benchmark datasets and common validation strategies to ensure their biological fidelity and real-world utility. Such a collaborative program could greatly accelerate progress across individual efforts and unify scientific research at a global scale, connecting myriad smaller-scale efforts. 

To achieve this, multiple key parameters need to be considered. First, we must ensure that AI Virtual Cells represent and benefit all of humanity, with open data that captures human ancestral and geographic diversity. Ensuring that such datasets reflect human diversity while safeguarding individuals’ privacy is a principal challenge. Second, as the size of AI Virtual Cell models increases, the cost of training, fine-tuning or using them as is will also grow. Investments in infrastructure and a platform for hosting these models will be critical to ensure accessibility and benefit to the broader scientific community. The platform should foster open and collaborative development of AI Virtual Cells, enabling active collaboration between biologists, clinicians and computer scientists. This platform should facilitate swift iterations between the lab and the modeling environment and offer opportunities to quickly test and benchmark new models. Third, synergistic collaboration amongst stakeholders is needed across the biomedical ecosystem including philanthropy, academia, biopharma and the AI industry. Pre-competitive collaborations can greatly accelerate our collective progress towards creating AI Virtual Cells. Besides the synchronization with data generators and other modeling efforts, collaboration with regulatory authorities and bioethics experts are crucial for benchmarking and establishing new norms that will expedite the deployment of AI Virtual Cells, while complying with legal requirements and setting standards for ethical issues for responsible use of virtual cells. 

This article is intended to serve as a primer for the formation of a collaborative research agenda and roadmap for a large-scale, long-term initiative for developing and implementing AI-powered Virtual Cells. If successful, such interactive AI Virtual Cell models, capa- 

9 

ble of simulating cellular biology, have the potential to fundamentally change how cell biology research is done. We foresee a future where AI Virtual Cell platforms function as open, interconnected hubs for collaborative development and broad deployment of cell models to researchers, but also as education hubs delivering training to researchers, as well as providing engagement activities for educators, patients and the public. 

## **Outlook and reasons for optimism** 

The genetics and genomics communities have created large reference datasets, such as the human genome project[28] , HapMap[152] , the Cancer Genome Atlas (TCGA)[153] , ENCODE[154] , the Genotype-Tissue Expression (GTEx) project[155] , the Human Protein Atlas (HPA)[156][,][79] , the Human Cell Atlas (HCA)[29] and a growing number of deeply phenotyped, population-scale biobank efforts[157] . Thanks to these projects, massive reference data are now available to train machine learning models. While these efforts will continue to grow, they also catalyze a new, parallel effort: creating a virtual simulation of cell biology, a new process for scientific inquiry. 

The result, the AI Virtual Cell has the potential to revolutionize the scientific process, leading to future breakthroughs in biomedical research, personalized medicine, drug discovery, cell engineering and programmable biology. Acting as a virtual laboratory, the AIVC could facilitate a seamless interface between data derived from _in silico_ experimentation and results from physical laboratories. As such we expect the AI Virtual Cell to contribute to a more unified view of biological processes, fostering alignment among scientists on how emergent properties in biology arise. 

By bridging the worlds of computer systems, modern generative AI and AI agents as well as biology, the AIVC could ultimately enable scientists to understand cells as information processing systems and build virtual depictions of life. As the AI Virtual Cell expands understanding of cellular and molecular systems, it will also increasingly allow us to program them and design novel synthetic ones. AI models have already been used to design new CRISPR enzymes[67] , functional proteins[158] , and even entire prokaryotic genomes[65] . The rapid progress in the precision of cell and genome engineering tools will accelerate this shift and different instantiations of the AIVC will compete in their ability to engineer new, functional biology capabilities as much as in their ability to represent and simulate biology[159] . 

Finally, we staunchly advocate the role for open science approaches, where the scientific community readily shares data, models, and benchmarks, where findings and insights are contextualized, and where a climate of perpetual improvement is fostered. We welcome and encourage all stakeholders across sectors and domains to engage in this endeavor. With a massive scientific undertaking and shared goals, open sharing of insights 

and the power of safe, ethical and reliable AI, we believe we are stepping into a new era of scientific exploration and understanding. The confluence of AI and biology, as encapsulated by AI Virtual Cells, signals signals a paradigm shift in biology and shines as a beacon of optimism for unraveling multiple mysteries of the cell. 

## **References** 

- [1] Slepchenko, B. M., Schaff, J. C., Macara, I. & Loew, L. M. Quantitative cell biology with the Virtual Cell. _Trends in Cell Biology_ 13 (2003). 

- [2] Johnson, G. T. _et al._ Building the next generation of virtual cells to understand cellular biology. _Biophysical Journal_ 122 (2023). 

- [3] Marx, V. How to build a virtual embryo. _Nature Methods_ 20 (2023). 

- [4] Goldberg, A. P. _et al._ Emerging whole-cell modeling principles and methods. _Current Opinion in Biotechnology_ 51 (2018). 

- [5] Georgouli, K., Yeom, J.-S., Blake, R. C. & Navid, A. Multi-scale models of whole cells: progress and challenges. _Frontiers in Cell and Developmental Biology_ 11 (2023). 

- [6] Marucci, L. _et al._ Computer-aided whole-cell design: Taking a holistic approach by integrating synthetic with systems biology. _Frontiers in bioengineering and biotechnology_ 8, 942 (2020). 

- [7] Alon, U. _An introduction to systems biology: design principles of biological circuits_ (Chapman and Hall/CRC, 2019). 

- [8] Lauffenburger, D. A. & Linderman, J. J. _Receptors: models for binding, trafficking, and signaling_ (Oxford University Press, USA, 1996). 

- [9] Karr, J. R. _et al._ A whole-cell computational model predicts phenotype from genotype. _Cell_ 150 (2012). 

- [10] Mangan, S. & Alon, U. Structure and function of the feedforward loop network motif. _Proceedings of the National Academy of Sciences_ 100 (2003). 

- [11] Sachs, K., Perez, O., Pe’er, D., Lauffenburger, D. A. & Nolan, G. P. Causal protein-signaling networks derived from multiparameter single-cell data. _Science_ 308 (2005). 

- [12] Zopf, C., Quinn, K., Zeidman, J. & Maheshri, N. Cellcycle dependence of transcription dominates noise in gene expression. _PLoS computational biology_ 9 (2013). 

- [13] Eling, N., Morgan, M. D. & Marioni, J. C. Challenges in measuring and understanding biological noise. _Nature Reviews Genetics_ 20 (2019). 

- [14] To, T.-L. & Maheshri, N. Noise can induce bimodality in positive transcriptional feedback loops without bistability. _Science_ 327 (2010). 

- [15] Hellweger, F. L., Clegg, R. J., Clark, J. R., Plugge, C. M. & Kreft, J.-U. Advancing microbial sciences by individualbased modelling. _Nature Reviews Microbiology_ 14 (2016). 

- [16] Gorochowski, T. E. Agent-based modelling in synthetic biology. _Essays in biochemistry_ 60 (2016). 

- [17] Woodcock, D. J. _et al._ A hierarchical model of transcriptional dynamics allows robust estimation of transcription rates in populations of single cells with variable gene copy number. _Bioinformatics_ 29, 1519–1525 (2013). 

10 

- [18] Thiele, I., Jamshidi, N., Fleming, R. & Palsson, B. Genomescale reconstruction of escherichia coli transcriptional and translational machinery: a knowledge base, its mathematical formulation, and its functional characterization. _PLoS Comput. Biol_ 5, 1000312 (2009). 

- [19] Odell, G. M. & Foe, V. E. An agent-based model contrasts opposite effects of dynamic and stable microtubules on cleavage furrow positioning. _The Journal of Cell Biology_ 183, 471–483 (2008). 

- [20] Popov, K., Komianos, J. & Papoian, G. A. MEDYAN: mechanochemical simulations of contraction and polarity alignment in actomyosin networks. _PLoS Computational Biology_ 12, e1004877 (2016). 

- [21] Burke, P. E. P., Campos, C. B. d. L., Costa, L. d. F. & Quiles, M. G. A biochemical network modeling of a whole-cell. _Scientific Reports_ 10, 13303 (2020). 

- [22] Li, G., Liu, L., Du, W. & Cao, H. Local flux coordination and global gene expression regulation in metabolic modeling. _Nature Communications_ 14, 5700 (2023). 

- [23] Fang, X., Lloyd, C. J. & Palsson, B. O. Reconstructing organisms in silico: Genome-scale models and their emerging applications. _Nature Reviews Microbiology_ 18, 731–743 (2020). 

- [24] Stevens, J. A. _et al._ Molecular dynamics simulation of an entire cell. _Frontiers in hemistry_ 11, 1106495 (2023). 

- [25] Maritan, M. _et al._ Building structural models of a whole mycoplasma cell. _Journal of Molecular Biology_ 434, 167351 (2022). 

- [26] Ahn-Horst, T. A., Mille, L. S., Sun, G., Morrison, J. H. & Covert, M. W. An expanded whole-cell model of e. coli links cellular physiology with mechanisms of growth rate control. _NPJ Systems Biology and Applications_ 8, 30 (2022). 

- [27] Collins, F. S. _et al._ New goals for the us human genome project: 1998-2003. _Science_ 282 (1998). 

- [28] Venter, J. C. _et al._ The sequence of the human genome. _Science_ 291 (2001). 

- [29] Regev, A. _et al._ The Human Cell Atlas. _eLife_ 6 (2017). 

- [30] Biology, C. S.-C. _et al._ Cz cellxgene discover: A singlecell data platform for scalable exploration, analysis and modeling of aggregated data. _bioRxiv_ (2023). 

- [31] Heimberg, G. _et al._ Scalable querying of human cell atlases via a foundational model reveals commonalities across fibrosis-associated macrophages. _bioRxiv_ (2023). 

- [32] Dixit, A. _et al._ Perturb-Seq: dissecting molecular circuits with scalable single-cell RNA profiling of pooled genetic screens. _Cell_ 167 (2016). 

- [33] Srivatsan, S. R. _et al._ Massively multiplex chemical transcriptomics at single-cell resolution. _Science_ 367 (2020). 

- [34] Feldman, D. _et al._ Pooled genetic perturbation screens with image-based phenotypes. _Nature Protocols_ 17 (2022). 

- [35] Bock, C. _et al._ High-content CRISPR screening. _Nature Reviews Methods Primers_ 2 (2022). 

- [36] Vaswani, A. _et al._ Attention Is All You Need. In _Advances in Neural Information Processing Systems (NeurIPS)_ (2017). 

- [37] Rombach, R., Blattmann, A., Lorenz, D., Esser, P. & Ommer, B. High-Resolution Image Synthesis with Latent Diffusion Models. In _IEEE Conference on Computer Vision and Pattern Recognition (CVPR)_ , 10684–10695 (2022). 

- [38] Brown, T. _et al._ Language Models are Few-Shot Learners. In _Advances in Neural Information Processing Systems (NeurIPS)_ (2020). 

- [39] Jumper, J. _et al._ Highly accurate protein structure prediction with AlphaFold. _Nature_ 596 (2021). 

- [40] Baek, M. _et al._ Accurate prediction of protein structures and interactions using a three-track neural network. _Science_ 373 (2021). 

- [41] Lin, Z. _et al._ Evolutionary-scale prediction of atomic-level protein structure with a language model. _Science_ 379 (2023). 

- [42] Townshend, R. J. _et al._ Geometric deep learning of RNA structure. _Science_ 373 (2021). 

- [43] Gomes, J., Ramsundar, B., Feinberg, E. N. & Pande, V. S. Atomic convolutional networks for predicting protein-ligand binding affinity. _arXiv preprint arXiv:1703.10603_ (2017). 

- [44] Alipanahi, B., Delong, A., Weirauch, M. T. & Frey, B. J. Predicting the sequence specificities of DNA-and RNAbinding proteins by deep learning. _Nature Biotechnology_ 33 (2015). 

- [45] Gainza, P. _et al._ Deciphering interaction fingerprints from protein molecular surfaces using geometric deep learning. _Nature Methods_ 17 (2020). 

- [46] Cunningham, J. M., Koytiger, G., Sorger, P. K. & AlQuraishi, M. Biophysical prediction of protein–peptide interactions and signaling networks using machine learning. _Nature Methods_ 17 (2020). 

- [47] Torng, W. & Altman, R. B. High precision protein functional site detection using 3d convolutional neural networks. _Bioinformatics_ 35 (2019). 

- [48] Corso, G., Stärk, H., Jing, B., Barzilay, R. & Jaakkola, T. S. DiffDock: Diffusion Steps, Twists, and Turns for Molecular Docking. In _International Conference on Learning Representations (ICLR)_ (2023). 

- [49] Kudo, T. _et al._ Multiplexed, image-based pooled screens in primary cells and tissues with perturbview. _Nature Biotechnology_ 1–10 (2024). 

- [50] Roohani, Y., Huang, K. & Leskovec, J. Predicting transcriptional outcomes of novel multigene perturbations with GEARS. _Nature Biotechnology_ (2023). 

- [51] Bunne, C. _et al._ Learning single-cell perturbation responses using neural optimal transport. _Nature Methods_ 20 (2023). 

- [52] Lotfollahi, M. _et al._ Predicting cellular responses to complex perturbations in high-throughput screens. _Molecular systems biology_ 19 (2023). 

- [53] Bunne, C., Krause, A. & Cuturi, M. Supervised Training of Conditional Monge Maps. In _Advances in Neural Information Processing Systems (NeurIPS)_ , vol. 36 (2022). 

- [54] Bereket, M. & Karaletsos, T. Modelling Cellular Perturbations with the Sparse Additive Mechanism Shift Variational Autoencoder. _Advances in Neural Information Processing Systems (NeurIPS)_ (2023). 

- [55] Huang, K. _et al._ Sequential Optimal Experimental Design of Perturbation Screens Guided by Multi-modal Priors. _Machine Learning in Computational Biology; Proceedings of Machine Learning Research_ (2023). 

- [56] Hie, B., Bryson, B. D. & Berger, B. Leveraging uncertainty in machine learning accelerates biological discovery and design. _Cell Systems_ 11 (2020). 

11 

- [57] Roohani, Y. H., Vora, J., Huang, Q., Liang, P. & Leskovec, J. Biodiscoveryagent: An ai agent for designing genetic perturbation experiments. In _ICLR Workshop on Machine Learning for Genomics Explorations_ (2024). 

- [58] Cleary, B. & Regev, A. The necessity and power of random, under-sampled experiments in biology. _arXiv preprint arXiv:2012.12961_ (2020). 

- [59] Ji, Y., Zhou, Z., Liu, H. & Davuluri, R. V. DNABERT: pre-trained Bidirectional Encoder Representations from Transformers model for DNA-language in genome. _Bioinformatics_ 37 (2021). 

- [60] Rives, A. _et al._ Biological structure and function emerge from scaling unsupervised learning to 250 million protein sequences. _Proceedings of the National Academy of Sciences_ 118 (2021). 

- [61] Brandes, N., Ofer, D., Peleg, Y., Rappoport, N. & Linial, M. ProteinBERT: a universal deep-learning model of protein sequence and function. _Bioinformatics_ 38 (2022). 

- [62] Celaj, A. _et al._ An RNA foundation model enables discovery of disease mechanisms and candidate therapeutics. _bioRxiv_ (2023). 

- [63] Dalla-Torre, H. _et al._ The nucleotide transformer: building and evaluating robust foundation models for human genomics. _bioRxiv_ (2023). 

- [64] Nguyen, E. _et al._ HyenaDNA: Long-Range Genomic Sequence Modeling at Single Nucleotide Resolution. In _Advances in Neural Information Processing Systems (NeurIPS)_ (2024). 

- [65] Nguyen, E. _et al._ Sequence modeling and design from molecular to genome scale with Evo. _bioRxiv_ (2024). 

- [66] Hayes, T. _et al._ Simulating 500 million years of evolution with a language model. _bioRxiv_ (2024). 

- [67] Ruffolo, J. A. _et al._ Design of highly functional genome editors by modeling the universe of CRISPR-cas sequences. _bioRxiv_ (2024). 

- [68] Peng, Z., Schussheim, B. & Chatterjee, P. PTM-Mamba: A PTM-Aware Protein Language Model with Bidirectional Gated Mamba Blocks. _bioRxiv_ (2024). 

- [69] Dai, B., Mattox, D. E. & Bailey-Kellogg, C. Attention please: modeling global and local context in glycan structure-function relationships. _bioRxiv_ (2021). 

- [70] Yu, T. _et al._ LipidBERT: A Lipid Language Model Pretrained on METiS de novo Lipid Library. _arXiv preprint arXiv:2408.06150_ (2024). 

- [71] Krishna, R. _et al._ Generalized biomolecular modeling and design with RoseTTAFold All-Atom. _Science_ 384 (2024). 

- [72] Rosen, Y. _et al._ Toward universal cell embeddings: integrating single-cell RNA-seq datasets across species with SATURN. _Nature Methods_ (2024). 

- [73] Rosen, Y. _et al._ Universal Cell Embeddings: A Foundation Model for Cell Biology. _bioRxiv_ (2023). 

- [74] Chen, Y. & Zou, J. GenePT: A Simple But Effective Foundation Model for Genes and Cells Built From ChatGPT. _bioRxiv_ (2024). 

- [75] Mahdessian, D. _et al._ Spatiotemporal dissection of the cell cycle with single-cell proteogenomics. _Nature_ 590 (2021). 

- [76] Chandrasekaran, S. N. _et al._ Three million images and morphological profiles of cells treated with matched chemical and genetic perturbations. _Nature Methods_ (2024). 

- [77] Carlson, R. J., Leiken, M. D., Guna, A., Hacohen, N. & Blainey, P. C. A genome-wide optical pooled screen reveals regulators of cellular antiviral responses. _Proceedings of the National Academy of Sciences_ 120 (2023). 

- [78] Feldman, D. _et al._ Pooled genetic perturbation screens with image-based phenotypes. _Nature Protocols_ 17, 476–512 (2022). 

- [79] Thul, P. J. _et al._ A subcellular map of the human proteome. _Science_ 356 (2017). 

- [80] McDole, K. _et al._ In toto imaging and reconstruction of post-implantation mouse development at the single-cell level. _Cell_ 175 (2018). 

- [81] Nogales, E. & Mahamid, J. Bridging structural and cell biology with cryo-electron microscopy. _Nature_ 628 (2024). 

- [82] Bauda, E. _et al._ Ultrastructure of macromolecular assemblies contributing to bacterial spore resistance revealed by in situ cryo-electron tomography. _Nature Communications_ 15 (2024). 

- [83] Lelek, M. _et al._ Single-molecule localization microscopy. _Nature Reviews Methods Primers_ 1 (2021). 

- [84] Möckl, L. & Moerner, W. Super-resolution microscopy with single molecules in biology and beyond–essentials, current trends, and future challenges. _Journal of the American Chemical Society_ 142 (2020). 

- [85] Deniz, A. A., Mukhopadhyay, S. & Lemke, E. A. Singlemolecule biophysics: at the interface of biology, physics and chemistry. _Journal of the Royal Society Interface_ 5 (2008). 

- [86] Cesnik, A. _et al._ Mapping the Multiscale Proteomic Organization of Cellular and Disease Phenotypes. _Annual Review of Biomedical Data Science_ 7 (2024). 

- [87] Qin, Y. _et al._ A multi-scale map of cell structure fusing protein images and interactions. _Nature_ 600 (2021). 

- [88] Dosovitskiy, A. _et al._ An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale. _arXiv preprint arXiv: 2010.11929_ (2020). 

- [89] Fukushima, K. Neocognitron: a self organizing neural network model for a mechanism of pattern recognition unaffected by shift in position. _Biological Cybernetics_ 36 (1980). 

- [90] LeCun, Y. & Yoshua, B. Convolutional networks for images, speech, and time series. _The Handbook of Brain Theory and Neural Networks_ 3361 (1995). 

- [91] Moshkov, N. _et al._ Learning representations for imagebased profiling of perturbations. _Nature Communications_ 15 (2024). 

- [92] Bao, Y., Sivanandan, S. & Karaletsos, T. Channel vision transformers: An image is worth c x 16 x 16 words. In _The Twelfth International Conference on Learning Representations_ (2024). 

- [93] Le, T. _et al._ Analysis of the human protein atlas weakly supervised single-cell classification competition. _Nature Methods_ 19 (2022). 

- [94] Kraus, O. _et al._ Masked Autoencoders for Microscopy are Scalable Learners of Cellular Biology. In _IEEE Conference on Computer Vision and Pattern Recognition (CVPR)_ (2024). 

- [95] Bao, Y. & Karaletsos, T. Contextual vision transformers for robust representation learning. _arXiv preprint arXiv:2305.19402_ (2023). 

12 

- [96] Lopez, R., Regier, J., Cole, M. B., Jordan, M. I. & Yosef, N. Deep generative modeling for single-cell transcriptomics. _Nature Methods_ 15 (2018). 

- [97] Eraslan, G., Avsec, Ž., Gagneur, J. & Theis, F. J. Deep learning: new computational modelling techniques for genomics. _Nature Reviews Genetics_ 20 (2019). 

- [98] Cui, H. _et al._ scGPT: toward building a foundation model for single-cell multi-omics using generative AI. _Nature Methods_ (2024). 

- [99] Theodoris, C. V. _et al._ Transfer learning enables predictions in network biology. _Nature_ 618, 616–624 (2023). 

- [100] Comiter, C. _et al._ Inference of single cell profiles from histology stains with the Single-Cell omics from Histology Analysis Framework (SCHAF). _bioRxiv_ (2023). 

- [101] Kobayashi-Kirschvink, K. J. _et al._ Prediction of single-cell RNA expression profiles in live cells by Raman microscopy with Raman2RNA. _Nature Biotechnology_ (2024). 

- [102] Ryu, J., Lopez, R., Bunne, C. & Regev, A. Cross-modality Matching and Prediction of Perturbation Responses with Labeled Gromov-Wasserstein Optimal Transport. _Machine Learning in Computational Biology; Proceedings of Machine Learning Research_ (2024). 

- [103] Saar, K. L. _et al._ Protein Condensate Atlas from predictive models of heteromolecular condensate composition. _Nature Communications_ 15, 5418 (2024). 

- [104] Macosko, E. Z. _et al._ Highly parallel genome-wide expression profiling of individual cells using nanoliter droplets. _Cell_ 161 (2015). 

- [105] Ståhl, P. L. _et al._ Visualization and analysis of gene expression in tissue sections by spatial transcriptomics. _Science_ 353 (2016). 

- [106] Lundberg, E. & Borner, G. H. H. Spatial proteomics: a powerful discovery tool for cell biology. _Nature Reviews Molecular Cell Biology_ 20, 285–302 (2019). 

- [107] Marconato, L. _et al._ SpatialData: an open and universal data framework for spatial omics. _Nature Methods_ 1–5 (2024). 

- [108] Scarselli, F., Gori, M., Tsoi, A. C., Hagenbuchner, M. & Monfardini, G. The graph neural network model. _IEEE Transactions on Neural Networks_ 20, 61–80 (2008). 

- [109] Satorras, V. G., Hoogeboom, E. & Welling, M. E(n) Equivariant Graph Neural Networks. In _International Conference on Machine Learning (ICML)_ (2021). 

- [110] Somnath, V. R. _et al._ Aligned Diffusion Schrödinger Bridges. In _Conference on Uncertainty in Artificial Intelligence (UAI)_ (2023). 

- [111] Katharopoulos, A., Vyas, A., Pappas, N. & Fleuret, F. Fast Autoregressive Transformers with Linear Attention. In _International Conference on Machine Learning (ICML)_ (2020). 

- [112] Abramson, J. _et al._ Accurate structure prediction of biomolecular interactions with AlphaFold 3. _Nature_ 630, 493–500 (2024). 

- [113] Klein, A. M. _et al._ Droplet barcoding for single-cell transcriptomics applied to embryonic stem cells. _Cell_ 161, 1187–1201 (2015). 

- [114] Qiu, C. _et al._ A single-cell time-lapse of mouse prenatal development from gastrula to birth. _Nature_ (2024). 

- [115] Norman, T. M. _et al._ Exploring genetic interaction manifolds constructed from rich single-cell phenotypes. _Science_ 365 (2019). 

- [116] Lawson, M. J. _et al._ In situ genotyping of a pooled strain library after characterizing complex phenotypes. _Molecular Systems Biology_ 13, 947 (2017). 

- [117] Lawson, M. & Elf, J. Imaging-based screens of poolsynthesized cell libraries. _Nature Methods_ 18, 358–365 (2021). 

- [118] Mitra, E. D. & Hlavacek, W. S. Parameter estimation and uncertainty quantification for systems biology models. _Current Opinion in Systems Biology_ 18 (2019). 

- [119] Papamarkou, T. _et al._ Position: Bayesian Deep Learning is Needed in the Age of Large-Scale AI. In _International Conference on Machine Learning (ICML)_ (2024). 

- [120] D’Angelo, F., Fortuin, V. & Wenzel, F. On stein variational neural network ensembles. _arXiv preprint arXiv:2106.10760_ (2021). 

- [121] Ober, S. W., Rasmussen, C. E. & van der Wilk, M. The promises and pitfalls of deep kernel learning. In _Conference on Uncertainty in Artificial Intelligence (UAI)_ , 1206–1216 (2021). 

- [122] Karaletsos, T. & Bui, T. D. Hierarchical gaussian process priors for bayesian neural network weights. _Advances in Neural Information Processing Systems_ 33 (2020). 

- [123] Kapoor, S., Maddox, W. J., Izmailov, P. & Wilson, A. G. On uncertainty, tempering, and data augmentation in bayesian classification. _Advances in Neural Information Processing Systems_ 35, 18211–18225 (2022). 

- [124] Lakshminarayanan, B., Pritzel, A. & Blundell, C. Simple and scalable predictive uncertainty estimation using deep ensembles. _Advances in neural information processing systems_ 30 (2017). 

- [125] Angelopoulos, A. N. & Bates, S. A gentle introduction to conformal prediction and distribution-free uncertainty quantification. _arXiv preprint arXiv:2107.07511_ (2021). 

- [126] Thul, P. J. _et al._ A subcellular map of the human proteome. _Science_ 356 (2017). 

- [127] Cho, N. H. _et al._ OpenCell: Endogenous tagging for the cartography of human cellular organization. _Science_ 375, eabi6983 (2022). 

- [128] Uhlén, M. Proteomics. Tissue-based map of the human proteome. _Science_ 347, 1260419 (2015). 

- [129] Berger, C. _et al._ Cryo-electron tomography on focused ion beam lamellae transforms structural cell biology. _Nature Methods_ 20, 499–511 (2023). 

- [130] Loconte, V. _et al._ Soft X-ray tomograms provide a structural basis for whole-cell modeling. _The FASEB Journal_ 37, e22681 (2023). 

- [131] Moffitt, J. R., Lundberg, E. & Heyn, H. The emerging landscape of spatial profiling technologies. _Nature Reviews Genetics_ 23, 741–759 (2022). 

- [132] Vandereyken, K., Sifrim, A., Thienpont, B. & Voet, T. Methods and applications for single-cell and spatial multiomics. _Nature Reviews Genetics_ 24, 494–515 (2023). 

- [133] Palla, G., Fischer, D. S., Regev, A. & Theis, F. J. Spatial components of molecular tissue biology. _Nature Biotechnology_ 40, 308–318 (2022). 

- [134] Consortium*, T. S. _et al._ The tabula sapiens: A multipleorgan, single-cell transcriptomic atlas of humans. _Science_ 376, eabl4896 (2022). 

13 

- [135] He, B. _et al._ Integrating spatial gene expression and breast tumour morphology via deep learning. _Nature Biomedical Engineering_ 4, 827–834 (2020). 

- [136] Bock, C. _et al._ The Organoid Cell Atlas. _Nature Biotechnology_ 39 (2021). 

- [137] Schaum, N. _et al._ Single-cell transcriptomics of 20 mouse organs creates a tabula muris: The tabula muris consortium. _Nature_ 562, 367 (2018). 

- [138] Consortium, T. T. M. _et al._ Tabula Microcebus: A transcriptomic cell atlas of mouse lemur, an emerging primate model organism. _bioRxiv_ (2021). 

- [139] Lu, T.-C. _et al._ Aging Fly Cell Atlas identifies exhaustive aging features at cellular resolution. _Science_ 380, eadg0934 (2023). 

- [140] Li, H. _et al._ Fly Cell Atlas: A single-nucleus transcriptomic atlas of the adult fruit fly. _Science_ 375, eabk2432 (2022). 

- [141] Lange, M. _et al._ Zebrahub - Multimodal Zebrafish Developmental Atlas Reveals the State Transition Dynamics of Late Vertebrate Pluripotent Axial Progenitors. _bioRxiv_ (2023). 

- [142] Katz, K. _et al._ The Sequence Read Archive: a decade more of explosive growth. _Nucleic Acids Research_ 50, D387–D390 (2022). 

- [143] Achiam, J. _et al._ GPT-4 Technical Report. _arXiv preprint arXiv:2303.08774_ (2023). 

- [144] Ding, F. & Steinhardt, J. N. Protein language models are biased by unequal sequence sampling across the tree of life. _bioRxiv_ (2024). 

- [145] Liao, W.-W. _et al._ A draft human pangenome reference. _Nature_ 617, 312–324 (2023). 

- [146] Liu, J. _et al._ Towards out-of-distribution generalization: A survey. _arXiv preprint arXiv:2108.13624_ (2021). 

- [147] Zheng, F. _et al._ Interpretation of cancer mutations using a multiscale map of protein systems. _Science_ 374 (2021). 

- [148] Ma, J. _et al._ Using deep learning to model the hierarchical structure and function of a cell. _Nature Methods_ 15, 290–298 (2018). 

- [149] Yu, M. K. _et al._ Visible machine learning for biomedicine. _Cell_ 173, 1562–1565 (2018). 

- [150] Gao, S. _et al._ Empowering Biomedical Discovery with AI Agents. _arXiv preprint arXiv:2404.02831_ (2024). 

- [151] Ouyang, L. _et al._ Training language models to follow instructions with human feedback. _Advances in neural information processing systems_ 35 (2022). 

- [152] Gibbs, R. A. _et al._ The international HapMap project. _Nature_ (2003). 

- [153] Weinstein, J. N. _et al._ The cancer genome atlas pan-cancer analysis project. _Nature Genetics_ 45 (2013). 

- [154] Consortium, E. P. An integrated encyclopedia of DNA elements in the human genome. _Nature_ 489 (2012). 

- [155] Consortium, G. The Genotype-Tissue Expression (GTEx) project. _Nature Genetics_ 45 (2013). 

- [156] Pontén, F., Jirström, K. & Uhlen, M. The Human Protein Atlas–a tool for pathology. _The Journal of Pathology_ 216 (2008). 

- [157] Downey, P. & Peakman, T. C. Design and implementation of a high-throughput biological sample processing facility using modern manufacturing principles. _International Journal of Epidemiology_ 37 Suppl 1 (2008). 

- [158] Madani, A. _et al._ Large language models generate functional protein sequences across diverse families. _Nature Biotechnology_ 41 (2023). 

- [159] Khalil, A. S. & Collins, J. J. Synthetic biology: applications come of age. _Nature Reviews Genetics_ 11 (2010). 

- [160] Nelson, M. R. _et al._ The support of human genetic evidence for approved drug indications. _Nature genetics_ 47 (2015). 

- [161] Mason, C., Brindley, D. A., Culme-Seymour, E. J. & Davie, N. L. Cell therapy industry: billion dollar global business with unlimited potential. _Regenerative medicine_ 6 (2011). 

- [162] Fischbach, M. A., Bluestone, J. A. & Lim, W. A. Cellbased therapeutics: the next pillar of medicine. _Science Translational Medicine_ 5 (2013). 

- [163] Bashor, C. J., Hilton, I. B., Bandukwala, H., Smith, D. M. & Veiseh, O. Engineering the next generation of cell-based therapeutics. _Nature Reviews Drug Discovery_ 21 (2022). 

- [164] Jia, Q., Wang, A., Yuan, Y., Zhu, B. & Long, H. Heterogeneity of the tumor immune microenvironment and its clinical relevance. _Experimental Hematology & Oncology_ 11 (2022). 

- [165] Melssen, M. M., Sheybani, N. D., Leick, K. M. & Slingluff, C. L. Barriers to immune cell infiltration in tumors. _Journal for ImmunoTherapy of Cancer_ 11 (2023). 

- [166] Chow, A., Perica, K., Klebanoff, C. A. & Wolchok, J. D. Clinical implications of t cell exhaustion for cancer immunotherapy. _Nature Reviews Clinical Oncology_ 19 (2022). 

- [167] de Visser, K. E. & Joyce, J. A. The evolving tumor microenvironment: From cancer initiation to metastatic outgrowth. _Cancer Cell_ 41 (2023). 

- [168] Kinker, G. S. _et al._ Pan-cancer single-cell RNA-seq identifies recurring programs of cellular heterogeneity. _Nature Genetics_ 52 (2020). 

- [169] Barkley, D. _et al._ Cancer cell states recur across tumor types and form specific interactions with the tumor microenvironment. _Nature Genetics_ 54 (2022). 

- [170] Schwartzberg, L., Kim, E. S., Liu, D. & Schrag, D. Precision oncology: who, how, what, when, and when not? In _American Society of Clinical Oncology Educational Book. American Society of Clinical Oncology. Annual Meeting_ , vol. 37, 160–169 (2017). 

- [171] Aebersold, R. _et al._ How many human proteoforms are there? _Nature Chemical Biology_ 14 (2018). 

- [172] Katsoulakis, E. _et al._ Digital twins for health: a scoping review. _NPJ Digital Medicine_ 7, 77 (2024). 

- [173] Rajewsky, N. _et al._ Lifetime and improving european healthcare through cell-based interceptive medicine. _Nature_ 587 (2020). 

- [174] Alix-Panabières, C. & Pantel, K. Liquid biopsy: from discovery to clinical application. _Cancer discovery_ 11 (2021). 

- [175] Raue, A. _et al._ Lessons learned from quantitative dynamical modeling in systems biology. _PloS one_ 8 (2013). 

- [176] Covert, M. W., Knight, E. M., Reed, J. L., Herrgard, M. J. & Palsson, B. O. Integrating high-throughput and computational data elucidates bacterial networks. _Nature_ 429 (2004). 

14 

- [177] Vaishnav, E. D. _et al._ The evolution, evolvability and engineering of gene regulatory DNA. _Nature_ 603 (2022). 

- [178] Gómez-de Mariscal, E. _et al._ DeepImageJ: A user-friendly environment to run deep learning models in ImageJ. _Nature Methods_ 18 (2021). 

- [179] Chen, R. J. _et al._ Towards a general-purpose foundation model for computational pathology. _Nature Medicine_ 30 (2024). 

- [180] Moen, E. _et al._ Deep learning for cellular image analysis. _Nature Methods_ 16 (2019). 

- [181] Avsec, v. _et al._ Base-resolution models of transcriptionfactor binding reveal soft motif syntax. _Nature Genetics_ 53 (2021). 

- [182] Ho, J., Jain, A. & Abbeel, P. Denoising diffusion probabilistic models. _Advances in Neural Information Processing Systems_ (2020). 

- [183] Lipman, Y., Chen, R. T., Ben-Hamu, H., Nickel, M. & Le, M. Flow Matching for Generative Modeling. In _International Conference on Learning Representations (ICLR)_ (2023). 

- [184] Pariset, M., Hsieh, Y.-P., Bunne, C., Krause, A. & De Bortoli, V. Unbalanced Diffusion Schrödinger Bridge. _arXiv preprint arXiv:2306.09099_ (2023). 

- [185] Cao, Y. & Shen, Y. Energy-based graph convolutional networks for scoring protein docking models. _Proteins_ (2020). 

- [186] Brbić, M. _et al._ Annotation of spatially resolved single-cell data with STELLAR. _Nature Methods_ 19 (2022). 

- [187] Wu, Z. _et al._ Graph deep learning for the characterization of tumour microenvironments from spatial protein profiles in tissue specimens. _Nature Biomedical Engineering_ 6 (2022). 

- [188] Hamilton, W., Ying, Z. & Leskovec, J. Inductive Representation Learning on Large Graphs. _Advances in Neural Information Processing Systems (NeurIPS)_ 30 (2017). 

15 

## **Acknowledgements** 

We thank Rok Sosič, Charilaos Kanatsoulis, Lata Nair, Kexin Huang, Hanchen Wang, Minkai Xu, Michael Bereket, Romain Lopez, Takamasa Kudo, Ayush Agrawal, Arnuv Tandon, Mika Jain, Michihiro Yasunaga, Tim Jing, Michael Moor, George Crowley, Maria Brbić, Andrew Tolopko, Ivana Jelic, Ana-Maria Istrate, Sara Simmonds, Maximilian Lombardo, Pablo Garcia-Nieto, Mike Lin, Noorsher Ahmed, Orit Rozenblatt-Rosen, Gita Mahmoudabadi, Zoe Piran, Adam Gayoso and Anshul Kundaje for discussions. J.L. was supported by NSF under Nos. OAC-1835598 (CINES), CCF-1918940 (Expeditions), DMS-2327709 (IHBEM); Stanford Data Applications Initiative, Wu Tsai Neurosciences Institute, Stanford Institute for Human-Centered AI, Chan Zuckerberg Initiative, Amazon, Genentech, GSK, Hitachi, SAP, and UCB. E.L. was supported by Schmidt Futures, the Bridge2AI Program (NIH Common Fund; OT2 OD032742), the Cancer Cell Map Initiative (NCI Center for Cancer Systems Biology; U54 CA274502), the Wallenberg Foundation (2021.0346), Stanford Institute for Human-Centered AI, Chan Zuckerberg Initiative, and Param Hansa Philanthropies. 

## **Competing interests** 

C.B. and A. R. are employees of Genentech, a member of the Roche Group. A.R. has equity in Roche. A.R. was a co-founder and equity holder of Celsius Therapeutics, and is an equity holder in Immunitas. Until July 31, 2020 A.R. was an S.A.B. member of ThermoFisher Scientific, Syros Pharmaceuticals, Neogene Therapeutics and Asimov. A.R. is a named inventor on multiple filed patents related to single cell and spatial genomics, including for scRNA-seq, spatial transcriptomics, Perturb-Seq, compressed experiments, and PerturbView. E.L. is an advisor for the Chan-Zuckerberg Initiative Foundation. N.J.S. is an employee of EvolutionaryScale, PBC. 

16 

**Box 1: Grand challenges for building the AI Virtual Cell.** 

**Outlining capabilities and designing evaluation frameworks.** The burgeoning number of foundation models in biology perform a subset of the capabilities of virtual cells outlined in this Perspective. Given the diversity of these approaches, it is important to define what the core capabilities of AIVCs should be and how those capabilities can be evaluated. For every capability, proper metrics must be designed and comprehensive evaluation data be collected. Models’ capabilities should be assessed both on general performance as well as on their ability to answer specific biological questions. It is imperative to continuously improve benchmarking strategies along with AIVC models and ensure that they align with biologically meaningful objectives. As the field develops better alignment on these questions, collaborative opportunities will arise and the speed at which virtual cells can be generated will accelerate. 

**Establishing self-consistency across varying contexts with different architectures.** Biology is tremendously complex: it operates across different scales, in different contexts and is measured with different modalities. AIVC models must be self consistent across all of these axes. Models should propagate function across physical scales— interactions between molecules should have consistent effects when measuring binding affinity, gene expression, cell-cell communication or tissue organization. As physical and dynamic scales increase in scope and size, additional context, for example species, cell type, tissue, disease status etc, should fine-tune predictions made at smaller resolutions, while also accounting for stochasticity. Model predictions should also be agnostic to their input and output modalities. The same entity, profiled with different technologies, should have the same internal representation in an AIVC. To properly model such complex behaviors, many machine learning approaches should be explored and their merits carefully judged. 

**Balancing interpretability and biological utility.** A consistent trend in the application of deep learning methods to biology, accelerated by the rise of large foundation models, has been the implicit trade-off between models’ performance gains and their increasingly uninterpretable ’black-box’ natures. AIVC models will ultimately be judged on their ability to expand our understanding of biology, either by providing novel insights to biological processes or by accelerating the scientific process. To achieve this goal, AIVC models must make highly accurate and well-calibrated predictions that simulate biology, and the trade-off between actionabilty and interpretability will have to be balanced. Actionable model outputs are those of high utility to design affordable and efficient validation experiments and are key for initial real-world use. Various approaches exist for explaining model predictions, including causal modeling, sparse featurization and counterfactual reasoning, and this is a highly active research area. Building intuitive interfaces that facilitate the study and interpretation of AIVCs via other models, such as AI research agents will further increase downstream utility. 

**Constructing a framework for collaborative cell modeling.** The successful development of AI Virtual Cells will require collaboration across disciplines. We foresee a future where AI Virtual Cell platforms function as open, interconnected hubs for collaborative development and broad deployment of cell models to researchers, and as education hubs delivering training to researchers, as well as providing engagement activities for educators, patients, and the public. Thus, investments in infrastructure fostering open and collaborative development of AI Virtual Cells should be of high priority. 

**Ensuring AI Virtual Cells benefit all and promote ethical and responsible use.** Generating large open datasets that reflect human diversity—datasets integral for training AIVC models—poses a substantial challenge. Developers will have to use the utmost care to ensure these datasets are used ethically and transparently while building AIVCs and develop strategies to mitigate risks of model contamination with falsified data. Early adopters of AIVCs will have a key role in promoting and demonstrating responsible use of these models. Furthermore, the development of chat-based interfaces could be crucial in democratizing access to AIVCs. Close collaboration with ethics and regulatory experts from the outset is paramount for establishing new norms that will facilitate the responsible use of AI Virtual Cells. 

**Understanding the value of different data types to prioritize large-scale data generation.** A fundamental question for the collaborative development of AIVCs is which data and modalities should be collected to enable generalization across biological contexts and scales. These data will need to encompass the breadth of biology in different species, domains and modalities, representing the heterogeneity of life, while maintaining depth sufficient to distinguish true signals from noise. A key aspect of data generation will be the simultaneous measurement of temporal and physical scales, while also allowing perturbations of the system. 

17 

## **Box 2: Vignettes.** 

## **Cell engineering to enable phenotypic drug discovery and cell-based therapeutics** 

**==> picture [190 x 51] intentionally omitted <==**

**----- Start of picture text -----**<br>
e.g., chemical drugs<br>or AI Virtual Cell<br>genetic perturbations<br>**----- End of picture text -----**<br>


One challenge in developing successful therapies is the difficulty in incorporating the full underlying genetic, molecular and cellular basis of disease during drug discovery and development[160] . These context-specific underpinnings are not fully specified, and often vary between human patients and model systems used in pre-clinical studies. By integrating biological data from various sources relevant to specific disease contexts, the AIVC could generate an environment for testing different therapeutic inter- 

ventions _in silico_ , and identify approaches for engineering cells to reverse disease phenotypes, while accounting for the effects of varying both treatments and patient profiles. By representing the overall disease phenotype specific to patient populations (rather than one specific biochemical target at a time), the AIVC can enable virtual phenotypic screens. Even though _in silico_ experiments may not always be fully accurate, by prioritizing virtual hits with higher chances of success, the AIVC can lower experimentation costs and ~~ac~~ celerate the process. 

The AIVC has potential to push the cell therapy frontier. With growing evidence affirming the efficacy and safety of cell-based therapies for rare diseases and cancer[161][,][162][,][163] , the AIVC can improve systematization and precision to cell engineering. For example, virtual cell-based engineering could enable targeted modifications to pancreatic beta cells to create individualized beta cell replacement therapies for Type 1 diabetes. By simulating the biological phenotype of individual patients, _in silico_ experiments within the AIVC could identify interventions that help drive the differentiation of beta cells from progenitors, cloak them from the immune system, and maintain their function, with the ultimate goal of either transplanting these engineered cells into patients or engineering them _in situ_ . 

## **Unlocking the power of spatial biology t** ~~**o**~~ **fight cancer** 

Spatial structures in cancer, specifically within the tumor microenvironment (TME) are critical drivers of cancer progression, AI Virtual Cell and can drive resistance to the immune system and limit drug efficacy[164] . Malignant cells within a tumor can engage in active immune evasion, by either blocking immune infiltration[165] , evading immune recognition, or dampening immune cell function[166] . spatial Thus, immune resistance must be understood in the spatial contumor heterogeneity and microenvironment transcriptomics text of the cellular neighborhood in order to identify the specific cell states and gene signatures involved. While next-generation spatial profiling methods enable researchers to experimentally investigate the heterogeneity of the TME[167] , an AIVC could extend these analyses to a universal, pan-cancer framework, which can be personalized to individual patients. Using an AIVC model, cancer researchers should be able to identify TME niches shared across multiple cancer types from many patients. Identifying pan-cancer markers can drive cancer treatment both by highlighting new targets, but also by identifying existing treatments that can be ~~ap~~ plied to new cancer types[168][,][169] . In this setting, the AIVC would help identify the interactions associated with TME cell states, and would search for similar states from any disease where existing treatments exist. 

Finally, the AIVC could grea ~~tl~~ y advance precision oncology[170] . Given that the AIVC will capture intrinsic variation, the genetic diversity of individual patient’s cancers will be represented in any analyses. While the AIVC would already accurately qualify the change in the expression of genes, tumor sequencing data would allow it to model the change of function of those genes, for example through l ~~os~~ s of function, change in post-translational modifications, or rewiring of protein-protein interactions and signaling networks[171] . 

## **Diagn** ~~**osti**~~ **c virtual cell models for individual patients** 

**==> picture [190 x 67] intentionally omitted <==**

**----- Start of picture text -----**<br>
digital<br>patient tissue sample AI Virtual Cell twin<br>plasma<br>RBCs/WBCs<br>**----- End of picture text -----**<br>


The AIVC could introduce a new approach to diagnostics that incorporates a personalized AI Virtual Cell (or a digital twin[172] ) to track a patient’s health and suggest suitable interventions. The AIVC would create a detailed representation of each patient’s cells by incorporating specific patient data, such as genetic sequences, single-cell profiles from blood, and tissue pathology images, along with additional clinical information from their health records. Periodic updates to each patient’s AIVC instance enable monitoring of evolving health conditions, prediction of upcoming adverse events and potential therapeutic outcomes. 

18 

Through additional updates from less costly assays, this virtual patient model could be progressively refined and made more robust[173] . For example, transcriptomic or genetic liquid biopsies can reveal significant and diverse characteristics of a patient from a single test and could greatly aid in the diagnosis of a broad spectrum of conditions[174] . Through the virtual cell’s implicit and structured representation of universal cell types and states, one can envision the creation of patient models of inaccessible cell types, such as beta cells in the pancreas or neurons in the brain, generated after sampling accessible cell types suc ~~h as~~ blood or skin. 

## **A hypothesis-generating framework for scientific research** 

Traditionally, the biological research community has relied on computational models for analyzing data from past experiments AI Virtual Cell analysis based on an existing hypothesis[175][,][176] . The virtual cell could hypothesis switch the paradigm by computationally exploring a vast array of design of new possible hypotheses through _in silico_ experimentation. It could experiments identify the most informative experiments for addressing specific biological questions, shifting the role of computational models from merely validating hypotheses or processing observations experimentation without a particular goal to generating specific sets of hypotheses to pursue. 

This shift could greatly enhance the scientific discovery process: Instead of conducting a single experiment followed by an in-depth analysis, scientists can engage in a dynamic iterative interaction with the virtual cell. With each new piece of data, they can refine their understanding of the biological system and consult the virtual cell to identify what additional experimental data could be valuable. Ultimately, we may be able to perform active learning with biologists in the loop and construct self-driving labs for efficient and unbiased generation of virtual cells. 

19 

## **Box 3: AI techniques for building the AI Virtual Cell.** 

The AI Virtual Cell will connect a number of diverse neural network architectures. While these architectures may not have been purpose-built for biological applications, they have each demonstrated success when matched with specific biological modalities and inductive biases. In many cases, these architectures may be exchangeable, and one must weigh their individual trade-offs in accuracy, speed, and generalizability. Beyond, the community is actively developing AI architectures tailored to the characteristics of (large) biological datasets. 

## **Transformers** 

A transformer neural network[36] is comprised of multiple transformer layers, tokenized each taking a series of tokens (discrete pieces of information such as words, input RNA molecules, or gene representations) as input—initial tokens for the self-attention first layer and outputs from the preceding layer for subsequent ones. Within C A each layer, tokens use self-attention to integrate context from other tokens, T enhancing their own representations, which are then processed through a G A feed forward network. This architecture, which fundamentally requires only a collection of tokens, adapts well across various applications and use cases. … The collection of tokens passed to a transformer does not have any ordering transformer blocks by default. Additionally, the self attention mechanism, the core of the success of the transformer, can be taken as a strong biological inductive bias. For instance, in representing cells through their RNA molecules detected via scRNA-seq, each RNA molecule, represented as a token, interacts with others, modeling gene interactions through self-attention[36] . Customizing input tokens with numerical representations of genes further allows the integration of diverse biological data scales, from individual genes to whole cells[73][,][98][,][74] . 

Additionally, introducing positional encodings to tokens enables transformers to process sequences, such as natural language[36] or biological sequences like DNA[59][,][63][,][177] , by incorporating sequence-specific dependencies. This approach is crucial in applications like masked language modeling, where the model predicts missing tokens in sequences, enhancing its understanding of contextual relationships within data. Innovations continue to refine transformers, increasing their capacity to handle longer sequences and improving efficiency, with advancements like state-space models enabling the generation of extensive DNA sequences[64][,][65] . 

## **Convolutional neural networks** 

A convolutional neural network is a deep learning model primarily used for analyzing images[89][,][90] . It consists of multiple layers that automatically and adaptively learn spatial hierarchies of features through backpropagation. This learning is facilitated by convolutional layers that apply filters to local patches of input data, pooling layers that reduce dimensionality, and fully connected layers that interpret the features extracted to make decisions. 

**==> picture [131 x 75] intentionally omitted <==**

**----- Start of picture text -----**<br>
feature maps<br>…<br>image<br>…<br>convolutions subsampling<br>**----- End of picture text -----**<br>


… imageIn datathe fielddue toof theirbiology,abilityCNNsto detecthave complexproven invaluablepatterns andfor structures,tasks involvingsuch convolutions subsampling as microscope images of cells and tissues. Here, CNNs play a critical role in multiplex imaging[178] , where multiple targets within a single sample are labeled and visualized simultaneously. This technique is particularly useful in studying the complex interactions of different molecules or cell types within a heterogeneous tissue environment[93] . Another notable application is in the analysis of H&E stained tissue sections, commonly used in clinical pathology[179] . Lastly, in live-cell imaging, CNNs are employed to track dynamic changes within cells or even single-molecules over time, providing insights into cell migration, responses to treatment or the movement and interaction of individual molecules within cells, revealing crucial biological processes at a molecular level[180] . 

Beyond their traditional use in image processing, CNNs can also be applied to model sequence data, such as DNA sequences, where they identify patterns and features that are predictive of biological functions[181] . Despite their extensive utility, CNNs are increasingly being supplemented or replaced by vision transformer models[88] , which leverage self-attention mechanisms to process entire images in parallel. These models can often achieve higher accuracy on tasks where understanding the global context within the image is crucial. 

20 

## **Diffusion models** 

Diffusion models are a class of generative deep learning models that have recently gained attention for their ability to generate high-quality, diverse samples across drift _f_ various domains[182] . They operate by gradually transforming a distribution of random noise into a structured output (e.g., images, text, cellular states, etc.) through a process that mimics a physical diffusion process. Building up on diffusion diffusion model architectures, approaches such as flow matching methods can path also model the distributional evolution over time[183] , making them especially powerful in biological applications where dynamic changes and temporal progression are critical. Flow matching methods thus capture and generate sequences time of data that reflect continuous transformations, such as the developmental stages of cells over time and space or the response of biological systems to treatments[110][,][184] . The ability of diffusion and flow matching models to learn and replicate complex distributions, combined with the temporal and spatial modeling capabilities of flow matching methods, makes them particularly suited for tasks that involve high-dimensional, intricate data structures typical of biological systems. 

## **Graph neural networks** 

Graph neural networks are a set of architectures that can model graphical node data[108] . Graphs, sets of nodes connected by edges, are useful representations for many kinds of biological data. When modeling a biological system, a GNN could be a good choice if a graph structure represents some core inductive bias. For example, a protein structure[185] can be thought of as a graph where residues are nodes, and their bonds are edges. Cells in a tissue form a graph: each cell is a node, and the cells it is physically proximal to, are connected edge by edges[186][,][187] . In both cases, the graph represents how nodes are physically message proximal to each other. For spatially organized cells, the graph represents how passing they may pass chemical signals between one another. features 

GNNs can be used to make predictions about individual nodes, edges or the graph as a whole[188] . For simplicity, in the following, we describe a node-based GNN. At each layer, a node updates its representation using a neural network, which can take in that node’s current representation, in addition to the representations of the node’s neighbors, which are connected by an edge. By stacking GNN layers, a node can receive ’messages‘ from neighboring nodes at increasing distances, ’hops‘, from it. Nodes and edges can both be initialized with different features, which control their final representation and what messages they pass to their neighbors. For example, a GNN trained on spatial transcriptomic data could take node features to be the virtual cell representation of each cell’s gene expression. The GNN would then update those representations to include context about each cell’s neighbors, helping to identify spatial interactions and niches[187] . 

21 

