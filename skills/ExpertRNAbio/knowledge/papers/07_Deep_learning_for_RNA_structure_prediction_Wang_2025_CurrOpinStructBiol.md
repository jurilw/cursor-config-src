Available online at www.sciencedirect.com 

**Current Opinion in Structural Biology** 

**==> picture [47 x 51] intentionally omitted <==**

## ScienceDirect 

## Deep learning for RNA structure prediction Jiuming Wang[a] , Yimin Fan[a] , Liang Hong, Zhihang Hu and Yu Li 

**==> picture [25 x 25] intentionally omitted <==**

Predicting RNA structures from sequences with computational approaches is of vital importance in RNA biology considering the high costs of experimental determination. AI methods have revolutionized this field in recent years, enabling RNA structure prediction with increasingly higher accuracy and efficiency. With an increase in the number of models proposed for this task, this review presents a timely summary of the applications of AI, particularly deep learning, in RNA structure prediction, highlighting their methodology advances as well as the challenges and opportunities for further work in this field. 

## Addresses 

Department of Computer Science and Engineering, The Chinese University of Hong Kong, Hong Kong SAR, China 

Corresponding author: Li, Yu (liyu@cse.cuhk.edu.hk) a These authors contributed equally. 

Current Opinion in Structural Biology 2025, 91:102991 

This review comes from a themed issue on Artificial Intelligence (AI) Methodologies in Structural Biology (2025) Edited by Chaok Seok and Pratyush Tiwary 

For complete overview of the section, please refer the article collection - Artificial Intelligence (AI) Methodologies in Structural Biology (2025) Available online 10 February 2025 https://doi.org/10.1016/j.sbi.2025.102991 

0959-440X/© 2025 The Authors. Published by Elsevier Ltd. This is an open access article under the CC BY-NC-ND license (http:// creativecommons.org/licenses/by-nc-nd/4.0/). 

## Keywords 

RNA structure prediction, Deep learning, Artificial intelligence. 

## Introduction 

RNAs’ role in a wide range of biological processes, such as transcription regulation and cell signaling, is deeply related to their structures [1]. RNA molecules, represented by their nucleotide sequences (1D), first fold into secondary (2D) structures through base interactions, which then organize into complex functional tertiary (3D) conformations. Various approaches have been developed to experimentally determine RNA structures, such as X-ray crystallography, nuclear magnetic resonance (NMR), cryogenic electron microscopy (cryo-EM) for the tertiary structures, and chemical probing experiments [2] for the secondary structures. 

Considering the high costs and resolution limits of experimental methods, computational models have arisen as a promising alternative to determine RNA structures from sequences at scale. However, RNA structure prediction has been a challenging topic. In the early approaches, RNA structures are determined by templated-based modeling, relying mostly on known homologous structures [3]. A complementary approach is conformation sampling with physics- or knowledgebased energy constraints, which could be performed with dynamic programming [4], Monte Carlo sampling [5], fragment assembly [6], and molecular dynamic simulation [7], followed by the sampled structures being filtered with decoy selection methods [8]. Recently, inspired by the success of artificial intelligence (AI), especially deep learning, in many similar biological tasks like protein folding [9], various deep learning methods have been developed to model RNA folding. Some works aim to evaluate the quality of candidate structures folded by others [10], while the majority of methods focus on generating RNA structures directly from sequences. 

This review aims to present a timely and comprehensive overview of the recent advances in deep learning methods for RNA structure prediction (Fig. 1b). We first introduce the datasets driving these AI models, followed by summarizing the cutting-edge approaches for predicting both secondary and tertiary structures. Lastly, we discuss the frontier opportunities as well as challenges that lie ahead for AI-based RNA structure prediction methods. For additional technical details and progress on experimental approaches for structure determination, we recommend the respective method papers and some other recent review articles [11,12]. 

## Structure datasets driving the machine learning-based RNA folding models 

The development of machine learning-based RNA structure prediction methods heavily relies on the availability of high-quality datasets for training and evaluation at all 1D, 2D, and 3D levels (Table 1). Community-wide competitions, including Critical Assessment of Structure Prediction (CASP) [13] and RNA-Puzzles [14], provide new RNA targets for blind tests, but they are typically limited in their sizes. 

Current Opinion in Structural Biology 2025, 91:102991 

www.sciencedirect.com 

2 Artificial Intelligence (AI) Methodologies in Structural Biology (2025) 

Figure 1 

**==> picture [72 x 60] intentionally omitted <==**

**==> picture [227 x 156] intentionally omitted <==**

**==> picture [313 x 104] intentionally omitted <==**

**==> picture [84 x 75] intentionally omitted <==**

**==> picture [84 x 75] intentionally omitted <==**

**==> picture [84 x 75] intentionally omitted <==**

**==> picture [84 x 75] intentionally omitted <==**

**==> picture [84 x 75] intentionally omitted <==**

**==> picture [56 x 100] intentionally omitted <==**

**==> picture [278 x 26] intentionally omitted <==**

**==> picture [139 x 26] intentionally omitted <==**

**==> picture [94 x 70] intentionally omitted <==**

**==> picture [56 x 57] intentionally omitted <==**

**==> picture [29 x 84] intentionally omitted <==**

**==> picture [57 x 57] intentionally omitted <==**

**==> picture [28 x 84] intentionally omitted <==**

**==> picture [51 x 76] intentionally omitted <==**

**==> picture [57 x 28] intentionally omitted <==**

**==> picture [56 x 28] intentionally omitted <==**

**==> picture [94 x 24] intentionally omitted <==**

**==> picture [82 x 5] intentionally omitted <==**

**----- Start of picture text -----**<br>
Current Opinion in Structural Biology<br>**----- End of picture text -----**<br>


Overview of the progress of deep learning for RNA structure prediction. (a). Pipelines and datasets of recent AI methods for RNA structure prediction. Shorthand ss stands for secondary structure. (b). Timeline of progress in RNA structure prediction including AI methods and representative traditional methods. (c). Examples (with PDB IDs) of some challenging structures for AI-based RNA structure prediction methods. 

Protein Data Bank (PDB) [15] currently contains the most experimentally determined RNA structures, which are commonly used for training both 2D and 3D structure prediction models. Recently, curated datasets, such 

as RNAsolo series [16], and RNA3DB [17], have been introduced, containing cleaned and clustered RNA structures from PDB and the related BGSU representative set [18], enabling more rigorous and reproducible 

Current Opinion in Structural Biology 2025, 91:102991 

www.sciencedirect.com 

Deep Learning for RNA Structure Prediction Wang et al. 3 

Table 1 

Datasets and resources used by recent AI methods for RNA secondary (2D) and tertiary (3D) structure prediction as of 2024–11-27. Size refers to the number of structures in the datasets, with the numbers in the parentheses indicating the number of representative samples. Structure source refers to whether the structures in the datasets are obtained with experimental approaches, comparative analysis, computational prediction, or a mixed approach; we also mark in the parenthesis whether this database is derived from another. Purpose refers to whether the datasets are mainly used for training or testing in practice by the AI-based methods for RNA structure prediction in the literature. Redundancy removal criteria refers to any control measure to remove redundant structures during data curation, such as sequence similarity (seq sim) and structure similarity (structure sim) controls. 

|Table 1||
|---|---|
|||
|||
|Datasets and resources used by recent AI methods for RNA secondary (2D) and tertiary (3D) structure prediction as of 2024–11-27.Size<br>refers to the number of structures in the datasets, with the numbers in the parentheses indicating the number of representative samples.<br>Structure source refers to whether the structures in the datasets are obtained with experimental approaches, comparative analysis,<br>computational prediction, or a mixed approach; we also mark in the parenthesis whether this database is derived from another.Purpose<br>refers to whether the datasets are mainly used for training or testing in practice by the AI-based methods for RNA structure prediction in<br>the literature.Redundancy removal criteriarefers to any control measure to remove redundant structures during data curation, such as<br>sequence similarity (seq sim) and structure similarity (structure sim) controls.||
|||
|||
|||
|||
|||
|||
|||
|||
|Name<br>Type<br>Size<br>Last updated<br>Structure source<br>Purpose<br>Redundancy<br>removal criteria||
|RNAcentral<br>1D<br>35,400,760<br>2024<br>–<br>train<br>–<br>nt<br>1D<br>~96,000,000<br>2024<br>–<br>train<br>–<br>RNAStrAlign<br>2D<br>30,451<br>2017<br>mostly comparative analysis<br>train/test<br>–<br>bpRNA-1m<br>2D<br>102,318<br>2018<br>mostly comparative analysis<br>train/test<br>seq sim<br>bpRNA-new<br>2D<br>5,401<br>2021<br>mostly comparative analysis<br>(from Rfam)<br>train/test<br>seq sim<br>ArchiveII<br>2D<br>3,975<br>2022<br>mostly comparative analysis<br>test<br>–<br>Rfam<br>2D<br>20,322,187<br>(4,178 families)<br>2024<br>mostly comparative analysis<br>train/test<br>–<br>CASP15<br>3D<br>13<br>2022<br>experimental<br>test<br>–<br>RNA-Puzzles<br>3D<br>42<br>2023<br>experimental<br>test<br>–<br>PDB<br>3D<br>23,021<br>2024<br>experimental<br>train/test<br>–<br>BGSU representative<br>set<br>3D<br>18,580<br>2024<br>experimental (from PDB)<br>train/test<br>seq sim,<br>structure sim<br>RNAsolo<br>3D<br>16,208<br>(3,622 classes)<br>2024<br>experimental (from BGSU)<br>train/test<br>–<br>RNAsolo2<br>3D<br>16,171<br>(3,475 classes)<br>2024<br>experimental (from BGSU)<br>train/test<br>–<br>RNA3DB<br>3D<br>1,720<br>(118 components)<br>2024<br>experimental (from PDB)<br>train/test<br>seq sim,<br>structure sim<br>CASP16<br>3D<br>70<br>2024<br>experimental<br>test<br>–||
|||
|||



benchmarking. For 2D structures, besides extracting secondary base pairing from experimentally determined 3D structures, there are also datasets like RNAStrAlign [19], ArchiveII [20], bpRNA-1m [21], and bpRNA-new [22] that are annotated mainly based on comparative modeling. 

Currently, the amount of experimentally determined RNA 3D structures is still limited compared with that for proteins. As a countermeasure to data scarcity, many methods [23e27] have adopted a self-distillation set, where the model trained with experimentally determined structures is used to predict structures from large sequence databases like bpRNA-1m [21], and highconfidence predictions are used to augment the training data. Some methods [24,28e32] have also incorporated RNA language models pre-trained on largescale sequence-only databases without structure information [33,34] as an enhancement (Table 1). However, as the field advances, there is a growing need for larger and more diverse high-quality RNA structure datasets, which could be a potential limiting factor for the development of machine learning-based structure 

prediction models, especially for those deep learning methods with high model capacity. 

## Advances in deep learning methods for RNA structure prediction 

## Predicting RNA secondary structures with deep learning 

Current secondary structure prediction models typically predict the contact probabilities or folding scores with a deep learning module, then further optimize them for the final structure (Table 2). Due to the 2D image-like structure of contact maps, most methods (e.g. refs. [22,35e37]) adopt convolutional neural networks (CNNs) to predict the sparse RNA structures. To further improve the structure prediction accuracy, there has been a growing trend of integrating CNNs with transformer-based pre-trained RNA language models in the prediction modules, such as RNA-FM [29] and RNAErnie [38]. After the deep learning modules predict the contacts, methods generally apply either a simple probability threshold [36,39,40] or various optimization algorithms like dynamic programming [22,38,41,42] and minimum-cost flow [28,32] to 

Current Opinion in Structural Biology 2025, 91:102991 

www.sciencedirect.com 

4 Artificial Intelligence (AI) Methodologies in Structural Biology (2025) 

## Table 2 

Summary of AI methods in RNA secondary structure prediction. The model can receive sequence (seq), MSA, or initially processed pairing information (pair), and output either contact probability (contact prob) or folding scores. Post-processing records the method for converting the AI model output to the final secondary structure, where cutoff represents directly applying a threshold to the contact probability or distance map; DP represents applying dynamic programming optimization. For the Loss column, CE stands for crossentropy loss; SSVM stands for structured support vector machine; diffusion refers to the standard diffusion loss [43]. Model size is measured by the number of parameters. 

|Table 2||
|---|---|
|||
|||
|Summary of AI methods in RNA secondary structure prediction. The model can receive sequence (seq), MSA, or initially processed<br>pairing information (pair), and output either contact probability (contact prob) or folding scores.Post-processingrecords the method for<br>converting the AI model output to the final secondary structure, where cutoff represents directly applying a threshold to the contact<br>probability or distance map; DP represents applying dynamic programming optimization. For the Loss column, CE stands for cross-<br>entropy loss; SSVM stands for structured support vector machine; diffusion refers to the standard diffusion loss [43]. Model size is<br>measured by the number of parameters.||
|||
|||
|||
|||
|||
|||
|||
|Name<br>AI model input<br>AI model output<br>Prediction module<br>Post-processing<br>Loss<br>Model size||
|SPOT-RNA [35]<br>seq<br>contact prob<br>CNN + LSTM<br>cutoff<br>CE<br>106<br>DMfold [41]<br>seq<br>contact prob<br>LSTM + FCN<br>DP<br>CE<br>106<br>CDPfold [42]<br>seq, pair<br>contact prob<br>CNN<br>DP<br>CE<br>105<br>E2Efold [36]<br>seq<br>contact prob<br>Transfomer + CNN<br>cutoff<br>geometry constraint<br>105<br>MXfold2 [22]<br>seq<br>folding scores<br>LSTM + CNN<br>DP<br>SSVM<br>105<br>SPOT-RNA2 [44]<br>seq, MSA<br>contact prob<br>CNN<br>cutoff<br>CE<br>106<br>UFold [37]<br>seq, pair<br>contact prob<br>CNN<br>constrained optimization<br>CE<br>106<br>GCNfold [39]<br>seq<br>contact prob<br>GCN + CNN<br>cutoff<br>CE<br>106<br>Sincfold [40]<br>seq<br>contact prob<br>CNN<br>cutoff<br>CE, [1 loss<br>106<br>KnotFold [28]<br>seq<br>contact prob<br>Transfomer + FCN<br>min-cost flow<br>CE<br>106<br>RNA-FM [29]<br>seq<br>contact prob<br>Transfomer + CNN<br>cutoff<br>CE<br>107<br>RNA-MSM [30]<br>seq, MSA<br>contact prob<br>Transfomer + CNN<br>cutoff<br>CE<br>107<br>UNI-RNA [31]<br>seq<br>contact prob<br>Transfomer + CNN<br>cutoff<br>CE<br>108<br>RNAErnie [38]<br>seq<br>folding scores<br>Transfomer + CNN<br>DP<br>CE<br>107<br>RNA-km [32]<br>seq<br>contact prob<br>Transfomer + FCN<br>min-cost flow<br>CE<br>108<br>RNADiffFold [43]<br>seq<br>contact prob<br>Transformer + diffusion<br>cutoff<br>diffusion<br>107||
|||
|||



produce the contact map representation of the 2D structure. 

## Predicting structure distance and geometries with deep learning 

RNAs’ nucleotide pairwise distances and 3D spatial geometries, such as orientations, are important constraints for their 3D structures. Traditional optimization methods have been well established for modeling RNA structures using the energy function derived from those features. Consequently, many deep learning methods have been proposed to predict those distance and geometry features for RNA structure modeling. 

Here, these 2D distance and 3D geometries can be inferred with a deep learning model, and 3D backbones can then be solved using them as constraints (Table 3). For instance, DeepFoldRNA [27] first predicts the distance maps and geometries like torsions and orientations with transformers; then it converts those geometries into energy potentials and adopts L-BFGS to optimize backbone torsion angles for constructing the final structure. Similarly, trRosettaRNA [25] also predicts geometries and generates full-atom coordinates based on them. Another method, DRFold [45], uses two deep 

learning networks to predict geometry and local frames and then optimizes their combined energy potential for the final structure. Despite their focus on distance and geometry prediction, these methods generally adopt feature processing modules similar to AlphaFold2 [9]. Additionally, while not differentiable end-to-end, predicting distance and geometries allows for the incorporation of physics-based constraints and prior knowledge about RNA structure, leading to more physically realistic and biologically plausible predictions. 

## Optimizing RNA 3D structures end-to-end 

Many current RNA 3D structure prediction methods, including the RhoFold series [23,24] and RoseTTAFold (RF) series [46,47], model RNA folding as inspired by AlphaFold2 [9]. In contrast to modeling the distance and geometry constraints, these methods output torsion-based parametrization of the structure with fully differentiable end-to-end pipelines (Table 3). These modern methods typically use sophisticated architectures like graph neural networks and attention layers for feature processing. Additionally, these models are invariant to rotation and translation by considering the equivariance of RNA 3D structures in their structure modules. 

Current Opinion in Structural Biology 2025, 91:102991 

www.sciencedirect.com 

## Table 3 

Recent AI methods for RNA 3D folding. AI input and AI output refer to the direct input and output of the AI model, where seq represents sequence and ss represents secondary structure. Structure module refers to the model that outputs the final structure representation; IPA stands for invariant point attention. In the Post-processing column, Reconstruction refers to building full-atom structures from backbone frames and torsions; relaxation refers to the use of molecular dynamics optimization. Loss records the type of objective functions used by the methods on RNA data, where 1D refers to sequence-level objectives such as MSA recovery loss, 2D refers to secondary structure-related objectives such as distance and base pairing, 3D refers to tertiary structure-related objectives such as 3D structure alignment, measured by frame-aligned point error (FAPE) [9] or mean square error (MSE) [26], and various orientation angles, and Confidence refers to other objectives related to confidence estimation, including predicted local distance difference test (pLDDT) scores, pairwise atom–atom aligned error (PAE), predicted distance error (PDE), and if the atom is experimentally resolved in the training data (resolved) [26]. Of note, some methods like RFNA [46] do not apply certain loss terms when modeling RNA structures. CASP15-RNA RMSD shows the average RMSD with standard deviations shown in the parenthesis for each method when applied on six CASP15 natural single-chain RNA targets; methods without inference code or currently does not support single-chain RNA prediction are marked as empty; results were retrieved from CASP15 official data [13] and more recent papers’ benchmarks [24,25]. Complex modeling records whether the method is capable of predicting RNA complex structures. 

|Table3|Table3||
|---|---|---|
||||
||||
|Recent AI methods for RNA 3D folding. AI input and AI output refer to the direct input and output of the AI model, where seq represents sequence and ss represents secondary<br>structure.Structure modulerefers to the model that outputs the final structure representation;IPAstands for invariant point attention. In thePost-processingcolumn,Reconstruction<br>refers to building full-atom structures from backbone frames and torsions;relaxationrefers to the use of molecular dynamics optimization.Lossrecords the type of objective func-<br>tions used by the methods on RNA data, where1Drefers to sequence-level objectives such as MSA recovery loss,2Drefers to secondary structure-related objectives such as dis-<br>tance and base pairing,3Drefers to tertiary structure-related objectives such as 3D structure alignment, measured by frame-aligned point error (FAPE) [9] or mean square error (MSE)<br>[26], and various orientation angles, and Confdence refers to other objectives related to confidence estimation, including predicted local distance difference test (pLDDT) scores,<br>pairwise atom–atom aligned error (PAE), predicted distance error (PDE), and if the atom is experimentally resolved in the training data (resolved) [26]. Of note, some methods like<br>RFNA [46] do not apply certain loss terms when modeling RNA structures.CASP15-RNA RMSDshows the average RMSD with standard deviations shown in the parenthesis for each<br>method when applied on six CASP15 natural single-chain RNA targets; methods without inference code or currently does not support single-chain RNA prediction are marked as<br>empty; results were retrieved from CASP15 official data [13] and more recent papers’benchmarks [24,25].Complex modelingrecords whether the method is capable of predicting<br>RNA complex structures.|||
||||
||||
||||
||||
||||
||||
||||
||||
||||
||||
||||
||||
|Name<br>End-to-end Model<br>size<br>AI model input<br>Structure<br>module<br>AI model output<br>Post-<br>processing|Loss<br>CASP15-<br>RNA RMSD<br>(Å)<br>Complex<br>modeling<br>1D<br>2D<br>3D<br>Confidence||
|E2Efold-3D<br>(RhoFold) [23]<br>Yes<br>108<br>seq, MSA<br>IPA<br>backbone<br>frame, torsion<br>reconstruction,<br>relaxation<br>DeepFoldRNA<br>[27]<br>No<br>107<br>seq, MSA, ss<br>–<br>3D geometry<br>L-BFGS<br>DRFold [45]<br>No<br>107<br>seq, ss<br>IPA<br>backbone<br>coord.<br>Arena,<br>relaxation<br>trRosettaRNA<br>[25]<br>No<br>107<br>seq, MSA, ss<br>–<br>distance, base<br>pairing, 3D<br>geometry<br>pyRosetta<br>RoseTTAFold-<br>NA [46]<br>Yes<br>107<br>seq, MSA<br>SE(3)-Transformer backbone<br>frame, torsion<br>reconstruction<br>RoseTTAFold<br>All-Atom [47]<br>Yes<br>107<br>seq<br>SE(3)-Transformer backbone<br>frame, torsion<br>reconstruction<br>AlphaFold3 [26]<br>Yes<br>108<br>seq<br>diffusion<br>full atom coord. –<br>RhoFold+ [24]<br>Yes<br>108<br>seq, MSA<br>IPA<br>backbone<br>frame, torsion<br>reconstruction,<br>relaxation|MSA<br>recovery<br>distance, base<br>pair<br>FAPE, clash<br>violation<br>pLDDT<br>8.62 ± 5.53<br>No<br>MSA<br>recovery<br>–<br>FAPE, planar<br>angles<br>–<br>9.25 ± 4.96<br>No<br>–<br>distance<br>FAPE, torsion<br>angles<br>–<br>13.70 ± 6.90<br>No<br>–<br>distance, base<br>pair<br>planar angles,<br>torsion angles<br>–<br>11.85 ± 5.58<br>No<br>–<br>–<br>FAPE, planar<br>angles, bond<br>geometry<br>pLDDT<br>15.41 ± 7.82<br>Yes<br>–<br>–<br>FAPE, planar<br>angles, bond<br>geometry<br>pLDDT<br>–<br>Yes<br>–<br>distance<br>Structure<br>alignment,<br>bond length<br>pLDDT, PAE,<br>PDE,<br>resolved<br>11.03 ± 7.25<br>Yes<br>MSA<br>recovery<br>distance, base<br>pair<br>FAPE, clash<br>violation<br>pLDDT<br>7.74 ± 5.23<br>No||
||||
||||



6 Artificial Intelligence (AI) Methodologies in Structural Biology (2025) 

E2Efold-3D (RhoFold) [23] was the first to use a similar architecture as AlphaFold2 [9] and ranked the best among deep learning methods in the CASP15 competition [13,26], proving the effectiveness of transferring the AlphaFold2 model architecture to RNA structure prediction. Notably, it performs well on natural RNA targets, but current deep learning methods, including RhoFold, typically have a reduced performance on artificial RNAs. In addition to the sequence and multiple sequence alignment (MSA) input, RhoFold also incorporates a large language model that enhances the representation and implicitly augments the training dataset. Its successor, RhoFoldþ [24], further improves the prediction by enabling clustering and sampling from the input MSAs to allow for potentially multiconformational predictions of the same query sequence. 

RoseTTAFoldNA (RFNA) [46] adopts a relatively different approach to the RhoFold series [23,24], following their previous work on protein folding [48]. While the RhoFold series uses a two-track architecture that operates on the extracted 1D and 2D features, RFNA enhances it to three tracks by simultaneously updating representations at 1D, 2D, and 3D levels, which are then integrated with an SE(3)-Transformer to predict the final 3D structure (Fig. 1a). RoseTTAFold All-Atom (RFAA) [47] inherits this three-track model and further includes the prediction of ions and small molecules. Yet, in terms of model architecture, it is essentially the same as RFNA. 

Recently, AlphaFold3 [26] has extended its predecessor work [9] in protein folding to predict the structures of all biomolecules. Compared with AlphaFold2, one of the key innovations in AlphaFold3 is to directly model the positions of all atoms while discarding the equivariance structural module employed by most of the other endto-end models today. 

## Diffusion models for predicting RNA structures 

AlphaFold3 [26] implements the aforementioned direct modeling of all atoms with a diffusion model. Diffusion models, which have shown remarkable performance in generating high-quality images and audio, are generative models trained to model a data distribution by learning a denoising process. In the context of RNA folding, the diffusion model characterizes the RNA conformation distribution at atomic level. As a result, AlphaFold3 directly outputs full-atom positions, eliminating the need for the equivariant frame prediction plus sidechain reconstruction procedure that has been widely adopted by other methods. Moreover, as the model captures RNA’s structure distribution, this framework is able to generate diverse and realistic samples, potentially enabling the prediction of multiple conformations and dynamic behavior of RNA molecules. For secondary structures, RNADiffFold [43] adopts the standard 

diffusion scheme conditioned on the sequence information and embeddings from an RNA language model [29]. As the diffusion framework has been first applied to RNA structure modeling, its performance on challenging targets like non-canonical base pairing, pseudoknots, and complexes could potentially be limited. We anticipate further exploration of diffusion models in more future works on RNA structure prediction. 

## Enhancing RNA structure prediction with additional information 

## Incorporating evolutionary information for structure prediction 

Evolutionary information derived from MSAs has been shown to significantly improve the accuracy of RNA structure prediction. Recent methods like RhoFold [23] and RhoFoldþ [24], DeepFoldRNA [27], and trRosettaRNA [25] incorporate MSAs as additional inputs to their deep learning models. These raw MSAs are typically generated using tools like rMSA [49] from large RNA sequence databases like Rfam [50] and RNAcentral [33], then processed through clustering, ranking, stacking, and encoding steps. The encoded MSAs provide valuable co-evolutionary information that helps the models better capture longerange interactions and conserved structural motifs. 

MSAs have also been used to improve RNA secondary structure prediction. For instance, SPOT-RNA2 [44] extends the original SPOT-RNA [35] by incorporating MSA-derived features such as position-specific scoring matrix (PSSM) and direct coupling analysis (DCA) alongside the sequence information. These additional evolutionary features have been shown to enhance the prediction accuracy, particularly for sequences with deep alignments. Another example is RNA-MSM [30], which employs a transformer-based language model pretrained on MSAs to generate rich sequence embeddings. These embeddings are then used as inputs to a convolutional neural network for predicting basepairing probabilities. 

Compared with methods that rely solely on single sequences, the incorporation of MSAs can provide valuable additional information for the prediction of the RNA structure. However, quickly generating highquality MSAs remains a challenge, particularly for novel or divergent RNA sequences. Many of the current state-of-the-art 3D structure prediction methods, such as RhoFoldþ [24] and RFNA [46], were inspired by AlphaFold2 [9], which heavily relies on MSA representation and processing. The more recent AlphaFold3 [26], however, significantly reduces the role of MSAs and combines their processing with other features like pair representation. This shift in approach may be attributed to the lack of rich alignments for many RNA sequences and the need to process a wider range of 

Current Opinion in Structural Biology 2025, 91:102991 

www.sciencedirect.com 

Deep Learning for RNA Structure Prediction Wang et al. 7 

biomolecules like ligands without MSAs. Nonetheless, despite the reduced emphasis, AlphaFold3 still leverages MSA information to achieve high-accuracy predictions. Based on current empirical evidence, MSAs remain important for RNA structure modeling, and it is not yet fully clear whether AlphaFold3 can maintain comparable accuracy without substantial MSA input. We anticipate future methods could further investigate the relationship between models’ performance and their dependency on MSAs, as well as explore novel ways to integrate evolutionary information while predicting RNA complex structures. 

## Large language models for structure prediction 

As ESMFold first demonstrated the biological large language model’s success in modeling protein structures [51], RNA language models have also been increasingly developed and applied for structure generation. For RNA secondary structures, methods like RNA-FM [29] and RNA-MSM [30] have demonstrated the power of integrating such large language models with conventional deep learning modules like CNNs. Typically, these models are first pre-trained on large-scale unlabeled sequence datasets and then fine-tuned alongside the prediction modules for the structure prediction objective. Notably, although RNA-FM was pre-trained on non-coding RNAs while RNA-MSM was on MSA data, they can both generate informative sequence embeddings that can be further processed by downstream modules like CNNs or be used for conditional generation in diffusion frameworks [43]. 

Meanwhile, pre-trained models have also been used for 3D structure prediction. RhoFold [23] and RhoFoldþ [24] both adopt the RNA foundation model, RNA-FM [29], to implicitly augment the scarce RNA 3D structure training data. This approach has led to significant improvements in structure prediction accuracy, particularly for sequences with limited homology, complementing the shallow MSAs. In contrast to secondary structure prediction, the RNA-FM model here is not fine-tuned together with the rest of the network, possibly due to the limitations of computational resources. Future work could further enhance the incorporation of language models like RNA-FM into the structure prediction pipeline, improving the folding accuracy especially for novel RNAs. As the field progresses, we anticipate that RNA language models will play an increasingly important role in both secondary and tertiary structure prediction. 

## Frontiers in AI-based RNA structure prediction 

## Predicting RNA complex structures 

Current state-of-the-art AI methods for RNA structure prediction primarily focus on folding individual RNA 

sequences. However, RNA molecules frequently form complexes with other macro-biomolecules, ligands, and ions, which can alter the RNAs’ isolated conformations. The inclusion of RNAeprotein, RNAenucleic acid, and RNAeligand complexes in the recent CASP16 competition also highlights the necessity for AI approaches that can predict the structures of RNAcontaining complexes. 

Building upon the success of single-sequence structure prediction methods, several recent works have begun exploring the computational modeling of RNA complex structures. The RF series, including RFNA [46] and RFAA [47], have demonstrated the capability of predicting the structures of RNA-protein complexes. RFNA extends the protein-centric three-track RF architecture [48] to handle RNA components by also incorporating relevant RNA-specific features, while RFAA further involves small molecule inputs to the three-track model, enabling the prediction of ligandinvolving compound structures. 

AlphaFold3 [26] is also capable of generating structures for a diverse range of biomolecules, including RNA, protein, and ligands. Its diffusion module generates the full-atom structures of different compounds together conditioned on the input and processed representations of each component. Future research could build upon these efforts to further improve the prediction performance on RNA complexes and develop more comprehensive frameworks to predict the structure of a wider range of biomolecules beyond RNA. 

## RNA structure prediction for de novo RNA design 

RNA structure prediction and structure-based RNA design (i.e., inverse folding) are complementary reverse processes. Accurately predicting the structures of RNA molecules from their sequences can enable the rational design of many functional RNA devices, such as RNA aptamers, small interfering RNAs (siRNAs), and guide RNAs. In the most straightforward case, accurate predictions of 3D structures can be leveraged to enhance the training dataset for structure-based RNA design models, as several recent design methods [52,53] have adopted the RhoFold series [23,24] for data augmentation. 

Deep learning methods for structure prediction can also guide the rational design of those functional RNAs by controlling the sampling process from the structure space. For example, diffusion models offer an iterative sampling framework where a pre-trained, accurate structure prediction method can constrain sequence sampling, enabling the joint optimization of both sequence and structure to design protein-binding RNAs [54]. 

Current Opinion in Structural Biology 2025, 91:102991 

www.sciencedirect.com 

8 Artificial Intelligence (AI) Methodologies in Structural Biology (2025) 

In addition, accurate AI-based structure prediction methods can be used to facilitate the development of design methods. For instance, in protein engineering, RFdiffusion All-Atom [47] has been proposed based on the RFAA structure generation model [47] to design functional proteins as small molecule binders, which could potentially inspire the development of similar RNA-centric design frameworks by adapting and reversing the current RNA structure prediction models. 

Despite the rapid advance of deep learning methods for RNA structure prediction, novel and artificially designed sequences remain a challenging type of targets for current AI-based methods to predict, limiting their applicability for de novo design efforts. Moreover, experimental verification of these structure-based designs remains a crucial step [52,55]. As a result, future works could further enhance the generalizability of the structure prediction models and enable iterative design refinement, therefore unlocking the full potential of structure-based RNA design and accelerating the development of RNA therapeutics. 

## Challenges of current AI methods for RNA structure prediction 

## Generalizability 

As AI models for RNA structure prediction aim to approach experimental accuracy, generalizability remains a significant challenge for these methods, as they are prone to overfitting the training data, which can limit their ability to accurately predict structures for novel sequences. Additionally, compared with protein structure modeling, the scarce availability of RNA 3D structures also reduces the robustness of their prediction models. Below we highlight some of the generalization aspects that are challenging current RNA structure prediction models. 

## Sequence and structure identity 

Sequence and structure identity is the most general requirement for generalizability. Such capability can be evaluated by applying multiple sequence or structure identity cutoffs to control the level of similarity between the datasets, demonstrating the model’s performance change with respect to different similarity thresholds as low as 50 % identity in some works [24]. 

## Target release time 

Target release time is another perspective on generalizability, which evaluates the model’s performance on structures that are experimentally resolved after the training is complete. This can be achieved by joining community-wide challenges like CASP or conducting a train-test split based on the release time of the target structures. Despite their small data sizes, this approach can ensure that the model has not seen these structures 

during training, delivering a rigorous evaluation of its generalizability. 

## Family and type 

As RNAs can be categorized into families and types, some models have been tested for the ability to generalize to new families or types by holding out certain RNA families or types during training for testing purposes. This can be an important perspective as the majority of the PDB dataset consists of riboswitches, rRNAs, and tRNAs, leading to many models underperforming on other small but important families, such as introns and CRISPR RNAs, compromising the model’s robustness. 

## Sequence length 

Furthermore, evaluating how the performance of AI methods correlates with the query sequence length can provide insights into their generalization capabilities. As it is more challenging to experimentally determine the structures of longer RNA sequences, there has also been an imbalance of the sequence length distribution, leading to weaker performance on long sequences. Additionally, the model’s processing of long targets could also be affected by the computation resources available, whose demand grows quickly with increasing sequence length and could be a limiting factor to the performance. 

## Challenging structures 

Compared with proteins, RNA structures can display more complex topologies, which challenge the computational modeling of them at both 2D and 3D levels. 

## Challenging substructures 

At substructure level, two representative and commonly studied examples are G-quadruplexes, which involve non-canonical base pairing, base stacking, and interaction with ions, and pseudoknots, which form non-nested base pairings (Fig. 1c). The models can be assessed on those challenging substructures in terms of both global accuracy of samples containing these motifs and local accuracy of the specific regions using metrics like local distance difference test (LDDT). 

## Artificial RNAs 

The accurate prediction of artificial RNAs has proven to be even more challenging due to their possible novel structure motifs different from training data or lack of MSA. In the CASP15 competition, while many AI-based methods performed well on natural RNA targets, their accuracy for artificial ones remained significantly lower than human experts (Fig. 1c). 

## RNA complexes and conformational flexibility 

As discussed, RNAs frequently form complexes, which requires modeling different molecules’ individual 

Current Opinion in Structural Biology 2025, 91:102991 

www.sciencedirect.com 

Deep Learning for RNA Structure Prediction Wang et al. 9 

folding mechanisms as well as their full interaction dynamics, making it inherently more challenging than modeling single sequences alone. Moreover, certain RNAs, like riboswitches, can transition between multiple conformational states in response to environmental changes (Fig. 1c). While recent diffusion-based methods like AlphaFold3 [26] offer opportunities by learning the conformational distribution, current AI methods still struggle to effectively model this inherent flexibility. 

Essentially, RNA’s complex and flexible conformations require the models to search through a more extensive conformational space more efficiently, so more robust models could be developed to address this problem with additional information, such as secondary structure constraints, and more carefully designed modules to process these inputs. Additionally, expanding the training datasets to include a greater diversity of complex RNA structures and artificial sequences may help improve the generalization capabilities of AI-based methods in handling these challenging cases. 

## Conclusion 

AI methods have demonstrated remarkable accuracy and efficiency in both secondary and tertiary structure prediction and have been gradually approaching experimental accuracy. The integration of evolutionary information, large language models, and diffusion-based generative models into the prediction pipeline has further extended the capabilities of current RNA structure prediction methods. While challenges remain, with continually evolving model architectures and increasingly available data, AI-based RNA structure prediction methods will not only accelerate our understanding of RNA biology but also open up new opportunities for rational RNA design, paving the way for novel RNA therapeutics development and biotechnology applications. 

## Declaration of competing interest 

The authors declare no of interest. 

## Acknowledgements 

This work was supported by the Chinese University of Hong Kong (CUHK; award numbers 4937025, 4937026, 5501517, 5501329, 8601603, 8601663 and SHIAE BMEp1-24 to Y.L.) and the Research Grants Council of the Hong Kong Special Administrative Region, China (Hong Kong SAR; project no. CUHK 24204023 to Y.L.). Additional support was provided by the Innovation and Technology Commission of the Hong Kong SAR, China (project numbers GHP/065/21SZ and ITS/247/23FP to Y.L.). J.W. was supported by a Hong Kong PhD Fellowship (award no. PF22-73180) from the Research Grants Council of the Hong Kong SAR and an IdeaBooster Fund (project no. IDBF24ENG06) from CUHK. 

## Data availability 

No data was used for the research described in the article. 

## References 

Papers of particular interest, published within the period of review, have been highlighted as: 

* of special interest * * of outstanding interest 

|1.|Cooper TA, Wan L, Dreyfuss G: RNA and disease. Cell 2009,|
|---|---|
||136:777–793.|



2. Wilkinson KA, Merino EJ, Weeks KM: Selective 2[0] -hydroxyl acylation analyzed by primer extension (SHAPE): quantitative RNA structure analysis at single nucleotide resolution. Nat Protoc 2006, 1:1610–1616. 

3. Rother M, et al.: ModeRNA: a tool for comparative modeling of RNA 3D structure. Nucleic Acids Res 2011, 39:4007–4022. 

4. Zuker M, Stiegler P: Optimal computer folding of large RNA sequences using thermodynamics and auxiliary information. Nucleic Acids Res 1981, 9:133–148. 

5. Boniecki MJ, Lach G, Dawson WK, Tomala K, Lukasz P, Soltysinski T, Rother KM, Bujnicki JM: SimRNA: a coarsegrained method for RNA folding simulations and 3D structure prediction. Nucleic Acids Res 2016 Apr 20, 44:e63. 

6. Parisien M, Major F: The MC-Fold and MC-Sym pipeline infers RNA structure from sequence data. Nature 2008, 452:51–55. 

7. Jonikas MA, et al.: Coarse-grained modeling of large RNA molecules with knowledge-based potentials and structural filters. RNA 2009, 15:189–199. 

8. Bernauer J, et al.: Fully differentiable coarse-grained and allatom knowledge-based potentials for RNA structure evaluation. RNA 2011, 17:1066–1075. 

9. Jumper J, et al.: Highly accurate protein structure prediction with AlphaFold. Nature 2021, 596:583–589. 

10. Townshend RJ, et al.: Geometric deep learning of RNA structure. Science 2021, 373:1047–1051. 

11. Zhang J, et al.: Advances and opportunities in RNA structure experimental determination and computational modeling. Nat Methods 2022, 19:1193–1207. 

12. Zhang S, Li J, Chen S-J: Machine learning in RNA structure prediction: advances and challenges. Biophys J 2024, 123: 2647–2657. 

13. Das R, et al.: Assessment of three-dimensional RNA structure prediction in CASP15. Proteins: structure. Function, and Bioinformatics 2023, 91:1747–1770. 

14. Miao Z, et al.: RNA-Puzzles Round IV: 3D structure predictions of four ribozymes and two aptamers. RNA 2020, 26:982–995. 

15. Berman HM, et al.: The protein data bank. Acta Crystallogr Sect D Biol Crystallogr 2002, 58:899–907. 

- 16* . Adamczykof cleanedB,PDB-derivedAntczak M, SzachniukRNA 3D structuresM: RNAsolo:. Bioinformaticsa repository 2022, 38:3668–3670. 

RNAsolo is a curated dataset containing over 16,000 (as of 2024–1127) cleaned and clustered RNA structures derived from the Protein Data Bank (PDB), serving as a resource for reproducible training and rigorous evaluatation of AI models for RNA structure prediction. 

17. Szikszai M, et al.: RNA3DB: a structurally-dissimilar dataset split for training and benchmarking deep learning models for RNA structure prediction. J Mol Biol 2024, 436:168552. 

18. Leontis N, Westhof E: RNA 3D structure analysis and prediction (nucleic acids and molecular biology). Berlin Heidelberg: pringerVerlag; 2012. 

19. Tan Z, et al.: TurboFold II: RNA structural alignment and secondary structure prediction informed by multiple homologs. Nucleic Acids Res 2017, 45:11570–11581. 

Current Opinion in Structural Biology 2025, 91:102991 

www.sciencedirect.com 

10 Artificial Intelligence (AI) Methodologies in Structural Biology (2025) 

20. Sloma MF, Mathews DH: Exact calculation of loop formation probability identifies folding motifs in RNA secondary structures. RNA 2016, 22:1808–1818. 

21. Danaee P, et al.: bpRNA: large-scale automated annotation and analysis of RNA secondary structure. Nucleic Acids Res 2018, 46:5381–5394. 

22. Sato K, Akiyama M, Sakakibara Y: RNA secondary structure prediction using deep learning with thermodynamic integration. Nat Commun 2021, 12:941. 

23. Shen T, et al.: E2Efold-3D: end-to-end deep learning method for accurate de novo RNA 3D structure prediction. arXiv preprint arXiv:2207.01586 2022. 

24. Shen T, et al.: Accurate RNA 3D structure prediction using a * * language model-based deep learning approach. Nat Methods 2024:1–12. 

RhoFold+ extends the capabilities of RhoFold by enabling clustering anddictionssamplingof thefromsameinputqueryMSAssequence,to allowimprovingfor multi-conformationalupon RhoFold’spre-accuracy. The model has also been used for the effort of facilitating the structure-based rational design of novel RNA aptamers. 

- 25* . Wang W, et al.: trRosettaRNA: automated prediction of RNA 3D structure with transformer network. Nat Commun 2023, 14: 7266. 

This work models the distance and geometries of RNA 3D structures with a deep neural network and then uses energy minization techniques to solve for the final strcuture, which is a different approach to end-to-end models. 

26. Abramson J, et al.: Accurate structure prediction of biomole* * cular interactions with AlphaFold 3. Nature 2024, 630: 493–500. 

AlphaFold3 is a method that extends the work of its predecessor, AlphaFold2, to predict the structures of various biomolecules, including protein, DNA, RNA, small molecules, and ions. Notably, it incorporates a diffusion model to directly output full-atom structures instead of the previously commonly used backbone frame and torsion parameterization. 

27. Pearce R, Omenn GS, Zhang Y: De novo RNA tertiary structure prediction at atomic resolution using geometric potentials from deep learning. bioRxiv 2022. 2022.05. 15.491755. 

28. Gong T, Ju F, Bu D: Accurate prediction of RNA secondary structure including pseudoknots through solving minimumcost flow with learned potentials. Commun Biol 2024, 7:297. 

29. Chen J, et al.: Interpretable RNA foundation model from un* * annotated data for highly accurate RNA structure and function predictions. arXiv preprint arXiv:2204.00300 2022. 

This is the first method that utilizes large language model pre-trained on massive RNA sequences to improve the performance of RNA structure prediction. It has been used for enhancing both 2D and 3D structure prediction. 

30. Zhang Y, et al.: Multiple sequence alignment-based RNA language model and its application to structural inference. Nucleic Acids Res 2024, 52:e3. e3. 

31. Wang X, et al.: UNI-RNA: universal pre-trained models revolutionize RNA research. bioRxiv 2023:2023. 07. 11.548588. 

32. Gong T, Bu D: Language models enable zero-shot prediction of RNA secondary structures including pseudoknots. bioRxiv 2024:2024. 01. 27.577533. 

33. RNAcentral: a hub of information for non-coding RNA sequences. Nucleic Acids Res 2019, 47:D221–D229. 

34. Federhen S: The NCBI taxonomy database. Nucleic Acids Res 2012, 40:D136–D143. 

35. Singh J, et al.: RNA secondary structure prediction using an ensemble of two-dimensional deep neural networks and transfer learning. Nat Commun 2019, 10:5407. 

36. Chen X, et al.: RNA secondary structure prediction by learning unrolled algorithms. arXiv preprint arXiv:2002.05810 2020. 

37. Fu L, et al.: UFold: fast and accurate RNA secondary structure prediction with deep learning. Nucleic Acids Res 2022, 50:e14. e14. 

- 38* . Wang N, et al.: Multi-purpose RNA language modelling with motif-aware pretraining and type-guided fine-tuning. Nat Mach Intell 2024:1–10. 

This paper uses an RNA language model as the backbone module to predict contact probabilities andutilizes dynamic programming algorithms as the post-processing step to optimize for the final secondary structure. 

39. Yang E, et al.: GCNfold: a novel lightweight model with valid extractors for RNA secondary structure prediction. Comput Biol Med 2023, 164, 107246. 

40. Bugnon LA, et al.: sincFold: end-to-end learning of short-and long-range interactions in RNA secondary structure. Briefings Bioinf 2024, 25. 

41. Wang L, et al.: DMfold: a novel method to predict RNA secondary structure with pseudoknots based on deep learning and improved base pair maximization principle. Front Genet 2019, 10:143. 

42. Zhang H, et al.: A new method of RNA secondary structure prediction based on convolutional neural network and dynamic programming. Front Genet 2019, 10:467. 

43. Wang Z, et al.: RNADiffFold: generative RNA secondary structure prediction using discrete diffusion models. bioRxiv 2024:2024. 05. 28.596177. 

44. Singh J, et al.: Improved RNA secondary structure and tertiary base-pairing prediction using evolutionary profile, mutational coupling and two-dimensional transfer learning. Bioinformatics 2021, 37:2589–2600. 

45. Li Y, et al.: Integrating end-to-end learning with deep geometrical potentials for ab initio RNA structure prediction. Nat Commun 2023, 14:5745. 

46. Baek M, et al.: Accurate prediction of protein–nucleic acid * * complexes using RoseTTAFoldNA. Nat Methods 2024, 21: 117–121. 

- This paper extends the two-track structure from other AlphaFold2insipired methods and proposes a three-track model architecture for protein-RNA complex structure prediction. This model has also been incorporated in designing protein-binding RNAs. 47. Krishna R, et al.: Generalized biomolecular modeling and design with RoseTTAFold All-Atom. Science 2024, 384: eadl2528. 

- 48. Baek M, et al.: Accurate prediction of protein structures and interactions using a three-track neural network. Science 2021, 373:871–876. 

- 49. Zhang C, Zhang Y, Pyle AM: rMSA: a sequence search and alignment algorithm to improve RNA structure modeling. J Mol Biol 2023, 435, 167904. 

- 50. Kalvari I, et al.: Rfam 14: expanded coverage of metagenomic, viral and microRNA families. Nucleic Acids Res 2021, 49: D192–D200. 

- 51. Lin Z, et al.: Evolutionary-scale prediction of atomic-level protein structure with a language model. Science 2023, 379: 1123–1130. 

- 52* . Wong F, et al.: Deep generative design of RNA aptamers using structural predictions. Nature Computational Science 2024: 1–11. 

|52<br>*<br>.|Wong F,et al.:Deep generative design of RNA aptamers using<br>structural predictions. Nature Computational Science 2024:<br>1–11.|
|---|---|
|This|work focuses on designing RNA aptamers based on 3D structure|
|with|experimental verification. Notably, it uses RhoFold models’ pre-|
|dictions to augment its structure dataset, which is one straightforward||
|way|for structure prediction models to be applied for design efforts.|
|53.|Huang H, et al.: RiboDiffusion: tertiary structure-based RNA|
||inverse folding with generative diffusion models. Bioinfor-|
||matics 2024, 40(Supplement_1):i347–i356.|
|54.|Nori D, Jin W:RNAFlow: RNA structure & sequence design via|
||inverse folding-based flow matching. arXiv preprint arXiv:|
||2405.18768 2024.|
|55.|Sumi S, Hamada M, Saito H: Deep generative design of RNA|
||family sequences. Nat Methods 2024, 21:435–443.|



Current Opinion in Structural Biology 2025, 91:102991 

www.sciencedirect.com 

