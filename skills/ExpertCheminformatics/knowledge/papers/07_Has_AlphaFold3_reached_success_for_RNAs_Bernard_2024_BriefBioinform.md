bioRxiv preprint doi: https://doi.org/10.1101/2024.06.13.598780; this version posted July 22, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

## **Has AlphaFold 3 reached its success for RNAs?** 

## **Clément Bernard**[1,2] **, Guillaume Postic**[1] **, Sahar Ghannay**[2] **, and Fariza Tahi**[1] 

1Université Paris Saclay, Univ Evry, IBISC, 91020, Evry-Courcouronnes, France 

2LISN - CNRS/Université Paris-Saclay, France, 91400, Orsay, France 

**Predicting the 3D structure of RNA is a significant challenge despite ongoing advancements in the field. Although AlphaFold has successfully addressed this problem for proteins, RNA structure prediction raises difficulties due to fundamental differences between proteins and RNAs, which hinder direct adaptation. The latest release of AlphaFold, AlphaFold 3, has broadened its scope to include multiple different molecules like DNA, ligands and RNA. While the article discusses the results of the last CASP-RNA dataset, the scope of performances and the limitations for RNAs are unclear. In this article, we provide a comprehensive analysis of the performances of AlphaFold 3 in the prediction of RNA 3D structures. Through an extensive benchmark over five different test sets, we discuss the performances and limitations of AlphaFold 3. We also compare its performances with ten existing state-of-the-art** _**ab initio**_ **, templatebased and deep-learning approaches. Our results are freely available on the EvryRNA platform: https://evryrna. ibisc.univ-evry.fr/evryrna/alphafold3/.** 

**RNA 3D structure | AlphaFold 3 | Deep Learning | Structure evaluation Correspondence:** _**fariza.tahi@univ-evry.fr**_ 

## **Introduction** 

Ribonucleic acids (RNAs) are fundamental molecules crucial to cellular activities. While their functions are directly linked to their structures, the prediction of the latter remains an open challenge to be addressed. Knowing the structure of RNA could be of great interest for drug design or the comprehension of biological processes like cancer (1). While experimental methods like X-ray crystallography, NMR, or cryo-EM can determine the RNA 3D structures, their use is costly (in terms of time and resources) and hardly scalable for the number of RNAs in the living. Computational approaches have emerged with _ab initio_ , template-based and, more recently, deep learning methods. _Ab initio_ methods (2–11) tend to reproduce the physics of the system, with force field applied to a coarse-grained representation (lowresolution where a nucleotide is replaced by some of its atoms). The template-based approaches (12–21) create a mapping between sequences and fragments of structure before refining the assembled structures. 

With the recent success of AlphaFold for proteins (22, 23), approaches have been made to replicate its success to RNAs. Directly using protein methods to infer RNA 3D structures is impossible, as RNAs and proteins are biologically different molecules. Current methods try to adapt what exists for proteins to RNAs like DeepFoldRNA (24), RhoFold (25), DrFold (26), NuFold (27), and trRosettaRNA 

(28). They consider coarse-grained representation and predict Euclidean transformation before reconstructing the fullatom structure. The use of torsional angles is also adapted to RNAs, with either the standard torsional angles (25, 27) or angles from their coarse-grained representations (24, 26). 

While being better than existing template-based or _ab initio_ methods, deep learning approaches do not solve the prediction of RNA structures yet, as shown in CASP-RNA (29) and in our recent benchmark State-of-the-RNArt (30). Recently, a critical review (31) explains the reasons why the AlphaFold for RNA has not yet happened, and might not arrive for the next decades. However, AlphaFold has released its latest version, named AlphaFold 3 (32), that extends its predictions to different molecules, including RNAs. In this work, we aim to provide a response to (31) in order to know if AlphaFold 3 meets its success for RNAs. 

To extend its range of molecules, AlphaFold 3 has made changes in its architecture to better adapt to the variety of available inputs. It no longer relies on torsional angles to prevent the restriction to specific molecules, as was the case in AlphaFold 2 (23). It directly predicts atom coordinates with the use of a multi-cross diffusion model. Through a benchmark on CASP-RNA (29), the authors mentioned good results, but AlphaFold 3 did not outperform human-helped methods. Furthermore, it is not clear what the current limitations are and how well it performs compared to state-of-the-art solutions. 

This article aims to provide a comprehensive extension on the evaluation and benchmark of AlphaFold 3 for RNAs. We first describe the main differences between RNAs and proteins to highlight the challenges of RNA 3D structure prediction and we describe the AlphaFold 3 solution before discussing the benchmark we did. Then, we evaluate AlphaFold 3 and comment on the results of AlphaFold 3 and the current limitations of the model. Our benchmark also compares the performances with state-of-the-art solutions to provide a complete comparison. The results and the data are freely available and usable in the EvryRNA platform: https://evryrna.ibisc.univ-evry.fr/ evryrna/alphafold3/. 

## **RNAs vs proteins** 

RNAs and proteins are both molecules that play crucial roles in the living. They share the characteristic of having a 3D structure that directly defines their function. This section discusses the differences between RNAs and proteins, high- 

Bernard and al. _et al._ | bioR _χ_ iv | July 22, 2024 | 1–13 

bioRxiv preprint doi: https://doi.org/10.1101/2024.06.13.598780; this version posted July 22, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

lighting the reasons why adapting existing protein models has been challenging. 

RNAs comprise four nucleotides (A, C, G and U), whereas proteins comprise 20 amino acids. This difference has a high consequence on the adaptation of protein algorithms to RNA. The vocabulary available for RNA is limited to four unique elements, making the use of protein vocabulary not directly adaptable. The sequence length of RNA molecules also has a high variability (from a dozen to thousands of nucleotides) compared to proteins (around a hundred of amino acids). 

A major difference between RNAs and proteins lies in the folding stabilisation. RNA structure is maintained by base pairing and base stacking, while protein structure is supported by hydrogen interactions in the skeleton. The protein backbone is also modelled by torsion angles (Φ and Ψ) for each amino acid because the peptide bond is planar. This is not the case for RNA, where each nucleotide can be described by six torsion angles ( _α_ , _β_ , _γ_ , _δ_ , _ϵ_ , _ξ_ ) and the sugarpucker conformation ( _χ_ ). An approximation usually involves pseudo-torsion _η_ and _θ_ (33). Protein models learn a conformational mechanism fundamentally different from the RNA folding process, where adaptations should be made for RNAs (34). 

The nature of pairwise interactions of RNA 3D molecules differ from those of proteins. The RNA interactions can be made through three different edges of the RNA base: WC edge, Hoogsten edge and sugar edge shown in Figure 1. In addition, the orientation of the glycosidic bonds gives another property to an interaction: _cis_ or _trans_ . The combination of edge and orientation gives 12 possibilities of interaction between bases. The standard Watson-Crick (WC) base pair corresponds to the cis WC/WC pairing. Given the orientations ( _cis_ or _trans_ ), the edges and the base pairing, there are more than 200 possible base pairs. Only the standard WC pairs (cis WC/WC) of AU and CG (and also GU wobble pair) are used for the 2D structure representation. RNA bases also have common patterns of interactions, where a base stacks on another one. The base-stacking (35, 36) refers to the four basestacking types from relative orientations (upward, downward, outward and inward) (37). The extended secondary and tertiary interactions (long-range base pairs) play a crucial role in the overall topology of the RNA folding process. They help stabilise the structure and can not be ignored when working on RNA 3D structures. 

The stability of the RNA and protein structures is different. Proteins tend to have a stable structure corresponding to a minimum in the energy landscape. On the contrary, RNAs can have multiple conformations depending on the environmental condition. Those foldings are of equivalent validity as they are all local minimums in the energy landscape. Ideally, finding an RNA 3D structure means finding the native foldings of RNA, and should output multiple structures with confidence scores. However, the available structures found in the PDB do not provide access to this diversity of structures. 

There is a huge disparity in the protein and RNA data. Even if there is a higher proportion of RNAs than proteins in 

**==> picture [243 x 155] intentionally omitted <==**

**Figure 1.** Description of the three different edges of the Adenine RNA nucleotide: Watson-Crick edge, Hoogsten edge and Sugar edge. The three other nucleotides share similar edges. 

the living, this is not reflected in the available data: only a small amount of 3D RNA structures are known. Up to June 2024, 7,759 RNA structures were deposited in the Protein Data Bank (38), compared to 216,212 protein structures. The quality and diversity of data are also different: a huge proportion of RNAs come from the same families. It implies several redundant structures that could prevent a model from being generalized to other families. In addition, a huge amount of RNA families have not yet solved structures in the PDB, usually long RNAs. This means there is no balanced and representative proportion of RNA families through the known structures. 

Finally, no standard dataset has been used through the community for RNAs. Each research group uses its dataset with different preprocessing associated. It prevents using deep learning methods, as a lot of work is needed for a clean dataset. While the community agrees to use RNA-Puzzles (39–43) or the newly CASP-RNA (29) to test the generalization of proposed models, no clear training set is available. The first solution has been RNANet (44), developed in our lab to solve this issue. It is a database that uses MySQL and gathers diverse RNA information to train deep learning methods. A new approach, RNA3DB (45), creates independent datasets for deep learning approaches where clustering is done based on sequence and structure disparity. 

## **AlphaFold 3** 

Building on the recent success of AlphaFold 2 (23) in protein structure prediction, AlphaFold 3 (32) expands its predictions to structures from all molecules available in the PDB (38). The new release directly predicts the raw coordinates of atoms, eliminating the specificities associated with the AlphaFold 2 architecture. The authors highlight several differences from the previous architecture, contributing to successful predictions of a wide range of molecules. One key difference is the introduction of a diffusion model that reconstructs coordinates from the residue level to the atom level. In the case of RNA, AlphaFold 3 has been evaluated on the CASP-RNA dataset (29), demonstrating improved predictions compared to RosettaFold2NA (46) and AIchemy_RNA 

Bernard and al. _et al._ | AlphaFold 3 for RNA 

2 | bioR _χ_ iv 

bioRxiv preprint doi: https://doi.org/10.1101/2024.06.13.598780; this version posted July 22, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

**==> picture [505 x 588] intentionally omitted <==**

**Figure 2.** Architectures of AlphaFold 2 (23) (left) and AlphaFold 3 (32) (right). The key differences are pointed out with red numbers. 1) Difference in terms of inputs: AlphaFold 3 can predict structures of different molecules (proteins, DNAs, RNAs, ligands and ions). 2) The Evoformer is replaced by the Pairformer module, where the MSA is less important, and the pair represents more weights in the network. 3) A diffusion module replaces the structure module to output the final structure. 4) The outputs of the models are different: AlphaFold 3 now outputs directly the positions of atoms, compared to backbone frames and torsional angles for AlphaFold 2. 

Bernard and al. _et al._ | AlphaFold 3 for RNA 

bioR _χ_ iv | 3 

bioRxiv preprint doi: https://doi.org/10.1101/2024.06.13.598780; this version posted July 22, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

(25) (the best AI-based submission in the competition). Despite these advancements, AlphaFold 3’s performance lags behind AIchemy_RNA2 (47) (the top human-expert-aided submission). 

In this section we present briefly the AlphaFold 3 architecture, the training procedure, the differences from previous approaches and the limitations mentioned in the article. 

## **AlphaFold 3 architecture** 

AlphaFold 3 takes as inputs a sequence of a given molecule (amino acids for proteins, nucleotides for RNAs, etc) and embeds it to different main blocks: the input embedder, the pairformer and the diffusion module. The sequence input is represented as tokens, where a token is considered a nucleotide for RNAs. An MSA module is added before the Pairformer, which reduces its overall importance in the network. A different input now embeds the information, the pair representation. The architecture also adds confidence measures like pLDDT (modified local distance difference test), PAE (predicted aligned error) and PDE (distance error matrix). 

A novelty brought by the third version of AlphaFold 3 is the replacement of the structural module with a diffusion module. This module trains a denoiser to remove Gaussian noise from coarse-grained representation (one atom per nucleotide for RNA/DNA or per amino acid for protein) to full atom representation. No explicit geometry is involved, which differs from existing recent solutions (25–28, 48). Instead, the diffusion module is trained to reconstruct 48 different versions of the reference structure (randomly rotating, translating, and noised). The training loss for the diffusion module is a weighted aligned MSE loss, which is then incremented by a structure-based loss based on smooth LDDT for the finetuning part. 

The final architecture of AlphaFold 3 can predict up to 5120 tokens, for an inference time of 347 seconds on 16 NVIDIA A100 GPUs (32). 

## **Training procedure** 

AlphaFold 3 was trained using a mixture of five datasets (PDB structures, transcription factors and distilled datasets). The RNA data came from the Rfam (49), RNACentral (50), and Nucleotide collection (51). Only structures with a release date below September 2021 were used for the training, and structures with a release time between September 2021 and January 2023 were for the validation set. The RNA distilled dataset includes predictions from AlphaFold 3 on representative clusters from Rfam (49) (using a cutoff of 90% of sequence identity and 80% coverage to cluster the sequences into clusters). It leads to an overall of around 65,000 structures for RNAs. 

During the training loop, one dataset is sampled, and an example is drawn. Then, a structural crop is made using different strategies: contiguous, spatial, or spatial interface cropping. This strategy was presented in AlphaFoldMultimer (52), where the idea is to tackle the high memory and computing required when dealing with long structures. Therefore, the model is trained on cropped segments of 

full-length molecules, where each subregion is a contiguous block of tokens extracted depending on previously mentioned strategies. 

There are four main stages of training for AlphaFold 3. The first uses sequences cropped to 384 tokens, while the rest are considered as fine-tuning. The second stage increases the crop size to 640. The third stage has a crop size of 768 tokens, and the transcription factor distillation sets were made accessible. Finally, the last fine-tuning stage enabled the training of the PAE head and removed the structure-based losses. The initial training took ten days, the second stage 3 days, the third stage took five days, and the last fine-tuning took two days on 256 NVIDIA A100 GPUs (32). 

## **Differences with AlphaFold 2** 

AlphaFold last version had to make some changes to its previous version to be adaptable to a large variety of molecules. The different architectures are presented in Figure 2. The first difference is the input, which is not restricted to amino acids. Each residue can be one value among 32: 20 amino acids, 4 RNA nucleotides, 4 DNA nucleotides, a gap (for MSA representation) and three unknown values (one for amino acid, one for RNA nucleotide and one for DNA nucleotide). A second difference is the smaller consideration of the MSA embedding. Instead, this pair representation mainly transmits the information to the diffusion module. The MSA module is only used by the Pairformer module. The third main difference is the removal of the structure module to a diffusion module. This diffusion module does not explicitly consider equivariant processing. Finally, AlphaFold 3 directly outputs the full atom positions, contrary to backbone frames and torsional angles for AlphaFold 2. There are also small differences in the architectures, like the addition of relative token encoding or sequence-local atom attention (where the attention is restricted to a subset of 32 atoms with 128 atoms nearby in sequence space) to prevent huge computation. They also replaced the ReLU activation with SwiGLU, which has proven to be more efficient in their experiments. Each model has a different confidence head: AlphaFold 2 uses experimentally resolved score, pLDDT and pTM for confidence, masked MSA loss, FAPE, structure violation, histogram loss and side chain loss for the final global loss. AlphaFold 3 also uses experimentally resolved score, pLDDT (and pTM) and histogram losses but integrates also the PDE, the diffusion loss and the PAE. 

## **Limitations** 

AlphaFold 3 has brought novel architecture to enable different molecular structure predictions but remains limited by the diffusion module. Indeed, diffusion-based models tend to have hallucination (53). This is reflected by plausible structures in unstructured regions, which did not happen in the previous version of AlphaFold (observed by the authors). Another limitation is the stereochemistry violations: chirality violation and the production of clashing atoms in the predictions. The chirality violation refers to the orientation and symmetry of molecules, where violation could disrupt 

Bernard and al. _et al._ | AlphaFold 3 for RNA 

4 | bioR _χ_ iv 

bioRxiv preprint doi: https://doi.org/10.1101/2024.06.13.598780; this version posted July 22, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

molecular recognition, binding, and interactions with other molecules. The clashing atoms refer to atoms that are positioned too close to one another, resulting in steric clashes or overlaps. These clashes indicate that the atoms are occupying the same or very close spatial regions, which is energetically unfavourable and physically unrealistic (due to the repulsive forces between the electron clouds of the atoms). The final explicit limitation mentioned by the authors is the nondynamical predictions, where only static structures are output. We could also mention the non-availability of the code, which prevents its large use for the community. A web server is available at https://alphafoldserver.com/ to make online predictions, but it is limited to twenty predictions per day (when writing this article). 

## **Benchmark** 

To assess the extent of AlphaFold 3 performances, we have evaluated and compared it with other state-of-the-art methods on five datasets. This section describes the datasets, the methods as well as the metrics used to evaluate AlphaFold 3. 

## **Datasets** 

To evaluate the prediction of RNA structures, we considered the following five test sets, with the first three from our previous work (30). 

- **RNA-Puzzles** : the first dataset is composed of the single-stranded structures from RNA-Puzzles (39–43), a community initiative to benchmark RNA structures. We considered only single-stranded solutions to have a fair comparison between the benchmarked models. It is composed of 22 RNAs of length between 27 and 188 nt (with a mean of 83 nt). 

- **CASP-RNA** : the second test set is CASP-RNA (29) structures, which is a collaboration between the CASP team and RNA-Puzzles. It is composed of 12 RNAs with wide-range sequences, from 30 to 720 nt (with a mean of 209 nt). 

- **RNASolo** : the third test set is a custom test set composed of independent structures from RNAsolo (54). We downloaded the representative RNA molecules from RNAsolo (54) with a resolution below 4 Å and removed the structures with sequence identity higher than 80%. Then, we considered only the structures with a unique Rfam family ID (49), leading to 25 nonredundant RNA molecules, with a sequence between 45 and 298 nt (and a mean of 100 nt). It can not be ensured that the structures from this dataset were not used in the training set of the different models. We keep this dataset for comparison, as we already have the results for the benchmarked methods. 

- **RNA3DB_0** : this dataset is composed of a nonredundant set of structurally and sequentially independent structures from RNA3DB (45). It comprises the component #0, which is composed of orphan structures that are advised to be used as a test set. These 

structures do not have Rfam families (49) and include synthetic RNAs, small messenger RNAs crystallized as part of larger complexes. After removing structures with sequences below ten nucleotides and sequence identity below 80% (using CD-HIT (55)), we ended up with a dataset of 224 structures from 10 to 339 nt (with a mean of 55 nt). 

- **RNA3DB_Long** : the last dataset comprises long RNA structures from RNA3DB (45). We considered structures with a release date after January 2023 to avoid any structure leakage for fair comparison. We considered structures with sequences between 800 nt (800 nt being the limit from previous test sets) and 5,000 nt, as we wanted to study the performances of long RNAs. It leads to 58 structures with a sequence between 828 and 3,619 nt (with a mean of 2005 nt). It comprises 57 ribosomal RNAs and one structure of a Group II intron. 

We have also ensured that all the datasets (except RNAPuzzles and CASP-RNA) have a sequence identity below 80% to have non-redundant structures for robust evaluation. 

To comprehend and detail the predictions of AlphaFold 3, we studied in detail three main interactions in the folding of RNA 3D structures: Watson-Crick (WC), non-WatsonCrick (nWC) and stacking (STACK). The distribution of these interactions is presented in Figure 3. RNA_Puzzles, CASP-RNA and RNASolo have a similar mean count of nWC interactions, while CASP-RNA has more stacking and WC interactions. RNA3DB_0 has fewer nWC interactions, and RNA3DB_Long has a significantly higher number of all types of interactions. The count of different interactions seems related to the number of nucleotides: RNA3DB_Long has structures with long sequences compared to the other datasets. RNA3DB_0, based on orphan structures, displays fewer classic RNA interactions than the other datasets. RNA3DB_0 and RNA3DB_Long have different challenges: RNA3DB_0 has complex structures with less common interactions, while RNA3DB_Long has structures with a complex number of interactions to reproduce. 

**==> picture [243 x 152] intentionally omitted <==**

**Figure 3.** Distribution of the number of key RNA interactions for the five test sets. Interactions are either Watson-Crick (WC), non-Watson-Crick (nWC) or stacking (STACK). The logarithm scale is used as the ranges for RNA3DB_Long dataset are higher than the other test sets. Minimum values are set to 1 for the logarithm scale. 

Bernard and al. _et al._ | AlphaFold 3 for RNA 

bioR _χ_ iv | 5 

bioRxiv preprint doi: https://doi.org/10.1101/2024.06.13.598780; this version posted July 22, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

## **State-of-the-art methods** 

Existing solutions for the prediction of RNA 3D structures are based on three main types of methods: _ab initio_ , templatebased and deep-learning ones. As discussed previously in our work (30), _ab initio_ methods (2, 4, 6) integrate the physics of the system by usually simplifying the representation of nucleotide (coarse-grained). Instead of using all the atoms for one nucleotide, they create a low-resolution representation that simplifies the computation time while losing information. They use approaches like molecular dynamics (56) or Monte Carlo (57) to perform sampling in the conformational space and use a force field to simulate real environment conditions. On the other hand, template-based methods (12, 16– 18, 58) create a mapping between sequences and known motifs with, for instance, secondary structure trees (SSEs) before reconstructing the full structure from its subfragments. Finally, the recent methods tend to incorporate deep learning methods (24–28) by using attention-based architectures with self-distillation and recycling as done in AlphaFold 2 (23). 

To compare the performances of AlphaFold 3 (32), we benchmarked ten approaches, the ones used in our previous work (30). For the _ab initio_ methods, we benchmarked SimRNA (6), IsRNA1 (4) and RNAJP (2). Only RNAJP was used locally. For the template-based approaches, we benchmarked MC-Sym (58), Vfold3D (18), RNAComposer (17), 3dRNA (16) and Vfold-Pipeline (12). For the deep learning methods, we benchmark trRosettaRNA (28) and RhoFold (25). More details on each method are provided in our previous article (30). For RNA-Puzzles and CASP-RNA, we included in the benchmark the predictions from the official results of the competitions. We refer to them as "Challenge best" and correspond to different methods for each RNA. We normalised each prediction using RNA-tools (59) to have a standard format for all structures. It gives standardised names for chains, residues and atoms and removes ions and water. 

We used the web servers with default parameters to compare available models fairly, where each user could reproduce our experiments. As we made most of the predictions using web servers, the predictions on RNA3DB_0 were hardly applicable to all the methods. Therefore, we benchmarked the RNA3DB_0 dataset with one method per approach (the quickest method per approach): RhoFold (25) for deep learning, RNAComposer (17) for template-based and RNAJP (2) for _ab initio_ . For the RNA3DB_Long dataset, only AlphaFold 3 could predict structures with sequences up to 3000 nt. For this dataset, we only considered the predictions from AlphaFold 3. 

## **Evaluation metrics** 

To compare the predictions, we used the RNAdvisor tool (60) developed by our team, which enables the computation of a wide range of existing metrics in one command line. For the evaluation of RNA 3D structures, a general assessment of the folding of the structure can be done with either the rootmean-square deviation (RMSD) or its extension adding RNA features _ϵ_ RMSD (61). Protein-inspired metrics can also be adapted to assess structure quality like the TM-score (62, 63) 

of the GDT-TS (64) (counts the number of superimposed atoms). There are also the CAD-score (65) (which measures the structural similarity in a contact-area differencebased function) and the lDDT (66) (which assesses the interatomic distance differences between a reference structure and a predicted one). Finally, RNA-specific metrics have been developed, like the P-VALUE (67) (which assesses the non-randomness of a given prediction). The INF-ALL (37) and DI (37) have been developed to consider RNAspecific interactions. The INF score incorporates canonical and non-canonical pairing with Watson-Crick (INF-WC), non-Watson-Crick (INF-NWC), and stacking (INF-STACK) interactions. The consideration of torsional angles has been developed with the mean of circular quantities (MCQ) (68). As discussed in (60), all these metrics are complementary and can infer different aspects of RNA 3D structure behaviour. For the rest of the article, we will discuss the RMSD, INFALL, lDDT, TM-score and MCQ and let the results on the other metrics in the Supplementary file. Indeed, the RMSD is the most used metric in the literature, and the INF-ALL incorporates key RNA interactions. The lDDT and TM-score allow for evaluating global conformations (widely used in AlphaFold 3), and MCQ gives the torsional deviation. We only mention all the metrics when comparing the different models to ensure a complete evaluation. 

## **Results** 

This section presents the results of AlphaFold 3 predictions on the discussed test sets. We start by comparing the results of AlphaFold 3 with existing solutions and then discuss in detail the link between the performances relative to sequence length. Next, we discuss the results of AlphaFold 3 on ribosomal structures (RNA3DB_Long dataset) and orphan structures (RNA3DB_0 dataset). Then, we discuss the results of specific RNA key interactions in detail before shedding light on the computation time. 

## **AlphaFold 3 compared to the state-of-the-art** 

We compare the predictions of ten existing methods presented above and AlphaFold 3 on our different test sets. Figure 4 presents the different normalised metrics computed for the prediction of the different models over the five test sets. We included all metrics to show the cumulative performances. The RNA3DB_Long dataset has only predictions from AlphaFold 3, which is the only method capable of processing long sequences. All the metrics are normalised by the maximum values and converted to be better where near to 1 and worst when near to 0. 

The best models from the CASP-RNA competitions, which are human-guided, outperform AlphaFold 3 for every metric for the CASP-RNA dataset. On the other hand, AlphaFold 3 shows a cumulative sum of metrics greater than the other methods for the other test sets. For RNA-Puzzles, the challenge-best solutions are from older solutions, with less advanced architectures compared to the more recent CASPRNA solutions. For the RNA3DB_0 dataset, AlphaFold 3 performances are almost similar to RhoFold, which has a 

Bernard and al. _et al._ | AlphaFold 3 for RNA 

6 | bioR _χ_ iv 

bioRxiv preprint doi: https://doi.org/10.1101/2024.06.13.598780; this version posted July 22, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

**==> picture [505 x 325] intentionally omitted <==**

**Figure 4.** Cumulative normalised metrics for each of the benchmarked methods (2, 4, 6, 12, 16–18, 25, 28, 32, 58) for our five test sets. Each metric is normalised by the maximum value over the five test sets, and the decreased metrics are inversed to have better values close to 1. _Challenge-best_ means the best solutions from the RNA-Puzzles and CASP-RNA competitions. Types of methods are also mentioned with the names: DL for deep learning, TP for template-based and AI for _ab initio._ Methods are sorted by release time (except for _challenge-best_ ). 

higher RMSD but a lower MCQ. AlphaFold 3 always has a high MCQ value, indicating it returns structures which are more physically plausible than _ab initio_ methods (that use physics properties in their predictions). Nonetheless, it does not always have the best RMSD (outperformed in CASPRNA and RNA3DB_0), suggesting that AlphaFold 3 does not always have the best alignment (in terms of all atoms) compared to the reference structure. 

To compare the global performances of each type of approach, we report in Figure 5 the averaged metrics over the different types of approaches depending on the sequence length. We grouped the results for structures with a sequence length window of 25 nt (each point represents the mean computed on the best results per approach with sequence length from this 25 nucleotide window). Results on the other metrics are shown in Figure S1 in the Supplementary file. 

All the benchmarked _ab initio_ methods could not predict structures with sequences higher than 200 nt (or at least not with web servers). The best results from CASP-RNA and RNA-Puzzles challenges outperform AlphaFold 3 for every metric, except for structures with sequences between 150 and 250 nt. It seems to tend to increase with the sequence length for all kinds of approaches for the RMSD and MCQ and decrease for lDDT and TM-score. The results on INF-ALL show overall good results with values higher than 0.5 for almost every method. We also observe systematically higher 

values of MCQ for deep learning approaches compared to other methods. AlphaFold 3 seems to have predictions with better MCQ scores compared to other approaches, outperforming in terms of MCQ the challenge best solutions for structures with sequences below 200 nt. 

These results show that AlphaFold 3 has competitive results without being the best model yet for all the challenges. It has behaviours different from existing deep learning approaches with much higher MCQ and, thus, torsional angles. 

## **The performance of AlphaFold 3 relative to sequence length.** 

As seen previously, the prediction of RNA 3D structures usually becomes harder when the sequence length increases. Indeed, the _ab initio_ methods fail to predict long interactions as the computation time highly increases with the sequence length. The template-based approaches are limited by the small number of long RNAs, as well as the deep learning methods, as shown in (30). 

To observe more in detail the relation between sequence length and AlphaFold 3 performances, we report in Figure 6 the RMSD, MCQ, TM-score, lDDT and INF-ALL metrics depending on sequence length (for the five test sets). Links between the other metrics and the sequence length are available in Figure S2 of the Supplementary file. 

Figure 6 indicates that, except for the RNA3DB_0 

Bernard and al. _et al._ | AlphaFold 3 for RNA 

bioR _χ_ iv | 7 

bioRxiv preprint doi: https://doi.org/10.1101/2024.06.13.598780; this version posted July 22, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

**==> picture [505 x 280] intentionally omitted <==**

**Figure 5.** Averaged metrics depending on the sequence length for the different approaches (AlphaFold 3, _ab initio_ , deep-learning, template-based and _challenge-best_ ). Each point represents the metric averaged over the best models of each approach for a window of 25 nt, from 25 to 750 nt. _Ab initio_ methods group RNAJP (2), IsRNA1 (4) and SimRNA (6) while template-based methods group Vfold-Pipeline (12), 3dRNA (16), RNAComposer (17), Vfold3D (18) and MC-Sym (58). Deep learning methods group trRosettaRNA (28) and RhoFold (25). Metrics are computed for the RNA-Puzzles, CASP-RNA and RNASolo datasets. The _Challenge-best_ corresponds to the best results from either RNA-Puzzles or CASP-RNA competitions but does not appear for the RNASolo dataset. The metrics are RMSD, MCQ (68), TM-score (62, 69), lDDT (66) and INF-ALL (37). RMSD and MCQ are descending (down arrow), i.e. the lower, the better, while TM-score, lDDT and INF-ALL are ascending (up arrow), i.e. the higher, the better. 

dataset, the RMSD increases for sequences between 0 and 1000 nt. For the RNA3DB_Long dataset with sequences higher than 1000 nt, the predictions have good results for every metric. We also observe a tendency of decrease for the lDDT, TM-score and INF-ALL (smaller decrease) when the structures have sequences higher than 100 nt (and below 1000 nt). For every metric, the predictions for the RNA3DB_0 dataset seem to have no clear dependence on the sequence length. For the other test sets with structures with sequences between 200 and 1000 nt, there is a common tendency of decrease in terms of performances for the AlphaFold 3 predictions. 

## **AlphaFold 3 results on long RNAs** 

Current methods for the prediction of RNA 3D structures are limited for long RNAs and hardly predict structures with sequences longer than 200 nt. AlphaFold 3 is, to the best of our knowledge, the only method that can predict long RNAs (with sequences higher than 1000 nt). Its predictions on RNA3DB_Long are of good performance, as shown in Figure 4. The only metrics where the results are not good are the GDT-TS and the CAD-score, which might be due to an error in computation. 

The good results for long RNAs can be explained by the types of structures used in RNA3DB_Long. Indeed, all of the structures (except for one) are ribosomal RNAs, and thus have a lot of redundancy. This might be reflected in the PDB, 

which has been memorised by AlphaFold 3 during its training. As AlphaFold 3 uses the MSA as inputs, it could find similarities with trained structures and thus return excellent predictions if the families are well known. Most of the long RNAs in the PDB share common structures in the ribosomal family. Therefore, these results show a good generalisation of already-seen families from AlphaFold 3. 

We report the two worst predictions of AlphaFold 3 on the RNA3DB_Long dataset in Figure 7. The two worst predictions for the other test sets are provided in Figure S3 of the Supplementary file. The RMSD for the two structures is relatively high (superior to 23Å). The second worst structure has a high TM-score (0.9), meaning that even for a long structure (3096 nt), the global alignment of atoms is well predicted. The INF-ALL is also high for these structures (higher than 0.68), meaning it returns a high proportion of key RNA interactions. 

## **AlphaFold 3 results on orphan structures** 

The RNA3DB_0 dataset is mainly composed of structures without any hit in the Rfam family, which constitutes orphan structures. The results of AlphaFold 3 for this dataset, as presented in Figure 4 and Figure 6, show overall lower performances compared to the other datasets. AlphaFold 3 achieves similar results compared to RhoFold for this dataset. These bad predictions for the RNA3DB_0 dataset could be explained by the non-common structures, as RNA3DB_0 has 

Bernard and al. _et al._ | AlphaFold 3 for RNA 

8 | bioR _χ_ iv 

bioRxiv preprint doi: https://doi.org/10.1101/2024.06.13.598780; this version posted July 22, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

**==> picture [505 x 207] intentionally omitted <==**

**Figure 6.** Dependence of metrics with the sequence length on the prediction of AlphaFold 3 (32) on the five test sets. For some of the predictions, we show the predicted structure (in blue) aligned with the native one (in orange) using US-Align (69). Metrics are RMSD, MCQ (68), TM-score (62, 69), lDDT (66) and INF-ALL (37). RMSD and MCQ are descending (down arrow), i.e. the lower, the better. TM-score, lDDT and INF-ALL are ascending (up arrow), i.e. the higher, the better. 

**==> picture [505 x 156] intentionally omitted <==**

**Figure 7.** Worst two predicted structures from AlphaFold 3 (32) for RNA3DB_0 (left) and RNA3DB_Long (right) datasets. The RMSD, MCQ (68), TM-score (62, 69), lDDT (66) and INF-ALL(37) are provided for each structure. The predictions from AlphaFold 3 (in blue) are aligned with the native ones (in orange) using US-align (69). 

a lot of orphan structures. AlphaFold 3 uses multiple sequence alignment (MSA) as one of its inputs and thus is not restricted by structures from unknown families. 

We detail the two worst predictions for RNA3DB_0 from AlphaFold 3 in Figure 7. We observe bad results in terms of metrics (high RMSD and MCQ values and low TM-score and INF-ALL) for the two structures. These structures also have a small number of nt (81 and 42), meaning that AlphaFold 3 might not fail because of the long-range interactions. Instead, these structures do not have a known family that could help AlphaFold 3 generalize well. It shows the limitation of AlphaFold 3 on orphan structures, where the generalisation of a large-scale model is hardly applicable even with small structures. 

## **AlphaFold 3 results on key RNA interactions** 

To evaluate the ability of AlphaFold 3 to predict noncanonical interactions, we depict the scatter plots between non-Watson-Crick INF (INF-NWC) and Watson-Crick INF (INF-WC) in Figure 8. The size of the points is proportional to the RMSD of structures and, thus, to their global 

atoms alignment. We observe a tendency to have a low RMSD (small points) whenever the INF-WC and INF-NWC are high. There are also many structures with an INF-NWC of 0, suggesting that AlphaFold 3 does not predict any of the non-Watson-Crick interactions (mostly for the RNA3DB dataset). Examples of successful and missing non-WatsonCrick interactions are shown in the Figure. For the results on stacking interactions, there are predictions where AlphaFold 3 does not predict the Watson-Crick interactions well but still predicts the stacking ones. It can be explained by good skeleton predictions while lacking the base conformations that produce the WC interactions. Secondly, there is an increased tendency between the INF-STACK and INF-WC: when AlphaFold 3 predicts the WC interactions well, it also tends to estimate the stacking well. Indeed, the stacking interactions can be more easily inferred whenever the WC interactions are respected. 

To compare the key RNA interactions predicted from AlphaFold 3 with existing solutions, we present in Figure 9 the mean INF metrics (INF-WC, INF-NWC and INF-STACK) over RNA-Puzzles, CASP-RNA and RNASolo for the ten 

Bernard and al. _et al._ | AlphaFold 3 for RNA 

bioR _χ_ iv | 9 

bioRxiv preprint doi: https://doi.org/10.1101/2024.06.13.598780; this version posted July 22, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

**==> picture [505 x 261] intentionally omitted <==**

**Figure 8.** Link between INF Watson-Crick (WC) and non-Watson-Crick (nWC) and stacking (STACK) interactions for the predictions of AlphaFold 3 for our five test sets. The size of each point is proportional to the RMSD: the lower, the better. Only structures with at least one non-Watson-Crick interaction are shown in the figures. An INF (37) value of 1 means accurate reproduction of key RNA interactions, while a value near 0 means the structure does not reproduce the interactions. Left: INF non-Watson-Crick (INF-nWC) depending on INF Watson-Crick (INF-WC) interactions. Right: INF stacking (INF-STACK) depending on INF Watson-Crick (INF-WC) interactions. 

benchmarked models. Details for each dataset are provided in Table S1 of the Supplementary file. We show the results only on these datasets as we had complete predictions for each model only for these three datasets. AlphaFold 3 has better values for each INF metric compared to the other methods. The second best method to reproduce RNA key interactions is RNAComposer. While having good overall results in terms of cumulative metrics, trRosettaRNA shows bad results in terms of key RNA interactions. Even if AlphaFold 3 outperforms other solutions for all the INF metrics, the results for nWC interactions remain low (below 0.5), meaning there is still progress to reproduce RNA-specific interactions well. 

**==> picture [243 x 163] intentionally omitted <==**

**Figure 9.** INF metrics for the different benchmarked models averaged over three test sets: RNA-Puzzles, CASP-RNA and RNASolo. INF metrics consider WatsonCrick (INF-WC), non-Watson-Crick (INF-NWC), and stacking (INF-STACK) interactions. 

## **Computation time** 

AlphaFold 3 is a deep learning method that has a complex architecture. Compared to existing _ab initio_ methods, deep learning methods tend to be faster for inference. We report the computation time for a small RNA molecule (27 nt) and a long RNA (434 nt) for RNAComposer (17), RhoFold (25), trRosettaRNA (28), RNAJP (2) and AlphaFold 3 (32) in Table 1. We report the computation time of the fastest methods, while the time for the rest of the methods is available in our previous work (30). As we could only run RNAJP locally and each web server has different configurations, there is a bias in the comparison. RNAComposer, RhoFold and trRosettaRNA all predict small RNA (in less than a minute) very quickly, while RNAJP takes two hours (with default parameters). For a structure with a longer sequence, this is RNAComposer that has the fastest computation time (around three minutes). The _ab initio_ method, RNAJP, takes 15 hours. AlphaFold 3 returns prediction in around five minutes, which shows fast inference. For RNA of very long sequences (around 3000 nt), AlphaFold 3 take multiple hours to predict (and sometimes returns errors and needs to be run multiple times to get results). 

## **Discussion** 

AlphaFold 3 is a deep learning method that has widened its scope to predict RNA structures (as well as other molecules) compared to its previous approach. Through our benchmark, we showed that AlphaFold 3 is a competitive method that outperforms most of the existing solutions. It yields better results for the CASP-RNA challenge and RNASolo, but re- 

Bernard and al. _et al._ | AlphaFold 3 for RNA 

10 | bioR _χ_ iv 

bioRxiv preprint doi: https://doi.org/10.1101/2024.06.13.598780; this version posted July 22, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

**Table 1.** Computation time for a sequence of 27 nt (PDB ID: 6Y0Y) and 434 nt (PDB ID: 7XD6). Computation time is computed using web servers except for RNAJP. Methods are sorted by release time. The types of approaches are either templatebased (TP), _ab initio_ (AI) or deep learning (DL). 

|Model|Approach|Time|Time|
|---|---|---|---|
|||(min)|(min)|
|||(27nt)|(434nt)|
|RNAComposer (17)|TP|**1**|**3**|
|RhoFold (25)|DL|**1**|10|
|trRosettaRNA (28)|DL|**1**|600|
|RNAJP_∗_(2)|AI|120|900|
|AlphaFold 3 (32)|DL|2|5|



> _∗_ RNAJP computation time is computed locally with a simulation time set to 50 × 10 6 steps on an NVIDIA P1000. 

mains outperformed by the best solutions from CASP-RNA challenge. 

AlphaFold 3 has achieved good generalisation properties for the ribosomal structures (RNA3DB_Long dataset). This shows bias from existing data for RNA: most of the long RNA available in the PDB is ribosomal-related RNA. 

AlphaFold 3 returns results with an overall good reproduction of RNA key interactions compared to existing solutions. It is also the best method to reproduce RNA torsional angles (best results in terms of MCQ), which was lacking in the existing deep learning methods (30). 

There remain limitations that need to be addressed regarding the RNA folding problem. AlphaFold 3 does not reproduce all the non-Watson-Crick interactions, which is essential for the stability of RNA 3D structures. Furthermore, AlphaFold 3 fail to predict structures from orphan families (RNA3DB_0 dataset). These structures are hard to predict as there is no hint in the available data, which shows the limitation of generalisation to all the existing RNAs. AlphaFold 3, while reducing the impact of MSA on its architecture, still uses it, restricting its scope for RNA (as there are still unknown families). The computation time for the inference is very fast but remains limited by its usage in web servers (and the lack of available code). 

## **Conclusion** 

AlphaFold 2 had a huge success in the prediction of protein folding and has changed the field by the quality of its predictions. The new release of AlphaFold, named AlphaFold 3, has extended the model to predict all molecules from the PDB, like ions, ligands, DNA or RNA. 

Through an extensive benchmark on five different test sets, we have evaluated the quality of predictions of AlphaFold 3 for RNA molecules. We have also compared the results with ten existing methods, which are easily reproducible as their predictions are available using web servers. 

Our results show that AlphaFold 3 is of competitive quality, as it outperforms most of the existing solutions. It returns more physically plausible structures than _ab initio_ methods. It outclasses existing deep-learning approaches for every dataset while better reproducing key RNA interactions and torsional angles. It also returns predictions very quickly 

compared to _ab initio_ or current template-based approaches (but does not exceed RNAComposer (17) for inference time). 

For ribosomal long RNAs, AlphaFold 3 returns highly accurate predictions. It could be explained by its capability to generate structures from known families, which have been seen in its training data. As there is not a lot of data available, it is difficult to find complex structures without any homologous to evaluate performances fairly. 

Nonetheless, AlphaFold 3 has not yet reached RNAs with the same success as proteins. Its new architecture allows the prediction of wide molecules but remains limited and hardly predicts non-Watson-Crick interactions. It does not generalize well on orphan structures, which are not related to any RNA-known families. 

The prediction of atom coordinates instead of base frames, as done in AlphaFold 2, allows the extension of predictions for a wide range of molecules but prevents the generalisation of RNA-specific interactions. The lack of data is also a limitation that prevents the robustness of deep learning methods in general, and so is AlphaFold 3. 

**ACKNOWLEDGEMENTS** This work is supported in part by UDOPIAANR-20-THIA-0013, Labex DigiCosme (project ANR11LABEX0045DIGICOSME), performed using HPC resources from GENCI/IDRIS (grant AD011014250), and operated by ANR as part of the program "Investissement d’Avenir" Idex ParisSaclay (ANR11IDEX000302). _Conflict of Interest_ : None is declared. 

## **Bibliography** 

1. Yuhua Zhu, Ling Zhu, Xinhua Wang, et al. RNA-based Therapeutics: An Overview and Prospectus. _Cell Death & Disease_ , 13:644, 2022. doi: 10.1038/s41419-022-05075-2. 

2. Jun Li and Shi-Jie Chen. RNAJP: enhanced RNA 3D structure predictions with noncanonical interactions and global topology sampling. _Nucleic Acids Research_ , 51:3341– 3356, 4 2023. ISSN 0305-1048. doi: 10.1093/nar/gkad122. 

3. Andrey Krokhotin, Kevin Houlihan, and Nikolay V. Dokholyan. iFoldRNA v2: folding RNA with constraints. _Bioinformatics_ , 31:2891–2893, 9 2015. ISSN 1367-4803. doi: 10.1093/ bioinformatics/btv221. 

4. Dong Zhang, Jun Li, and Shi-Jie Chen. IsRNA1: De Novo Prediction and Blind Screening of RNA 3D Structures. _Journal of Chemical Theory and Computation_ , 17:1842–1857, 3 2021. ISSN 1549-9618. doi: 10.1021/acs.jctc.0c01148. 

5. Dong Zhang, Shi jie Chen, and Ruhong Zhou. Modeling Noncanonical RNA Base Pairs by a Coarse-Grained IsRNA2 Model. _The journal of physical chemistry. B_ , 2021. 

6. Michal J. Boniecki, Grzegorz Lach, Wayne K. Dawson, Konrad Tomala, Pawel Lukasz, Tomasz Soltysinski, Kristian M. Rother, and Janusz M. Bujnicki. SimRNA: a coarse-grained method for RNA folding simulations and 3D structure prediction. _Nucleic Acids Research_ , 44:e63–e63, 4 2016. ISSN 0305-1048. doi: 10.1093/nar/gkv1479. 

7. Tristan Cragnolini, Yoann Laurin, Philippe Derreumaux, and Samuela Pasquali. CoarseGrained HiRE-RNA Model for ab Initio RNA Folding beyond Simple Molecules, Including Noncanonical and Multiple Base Pairings. _Journal of Chemical Theory and Computation_ , 11(7):3510–3522, 2015. doi: 10.1021/acs.jctc.5b00200. PMID: 26575783. 

8. Peter Kerpedjiev, Christian H. Zu Siederdissen, and Ivo L. Hofacker. Predicting RNA 3D Structure Using a Coarse-Grain Helix-Centered Model. _RNA_ , 21:1110–1121, 2015. doi: 10.1261/rna.047522.114. 

9. Petr Šulc, Flavio Romano, Thomas E. Ouldridge, Jonathan P. K. Doye, and Ard A. Louis. A Nucleotide-Level Coarse-Grained Model of RNA. _J. Chem. Phys._ , 140:235102, 2014. doi: 10.1063/1.4881424. 

10. Magdalena A. Jonikas, Randall J. Radmer, Alain Laederach, Rhiju Das, Samuel Pearlman, Daniel Herschlag, and Russ B. Altman. Coarse-grained modeling of large RNA molecules with knowledge-based potentials and structural filters. _RNA_ , 15:189–199, 2 2009. ISSN 1355-8382. doi: 10.1261/rna.1270809. 

11. Jes Frellsen, Ida Moltke, Martin Thiim, Kanti V. Mardia, Jesper Ferkinghoff-Borg, and Thomas Hamelryck. A Probabilistic Model of RNA Conformational Space. _PLoS Computational Biology_ , 5:e1000406, 6 2009. ISSN 1553-7358. doi: 10.1371/journal.pcbi.1000406. 

12. Jiajie Li, Shanshan Zhang, Dan Zhang, and Shi-Jie Chen. Vfold-Pipeline: a web server for RNA 3D structure prediction from sequences. _Bioinformatics_ , 38(16):4042–4043, 2022. doi: 10.1093/bioinformatics/btab292. 

13. Li Zhou, Xunxun Wang, Shixiong Yu, Ya-Lan Tan, and Zhi-Jie Tan. FebRNA: an automated fragment-ensemble-based model for building RNA 3D structures. _Biophysical Journal_ , 121: 3381–3392, 2022. 

14. Andrew Martin Watkins, Ramya Rangan, and Rhiju Das. FARFAR2: Improved De Novo 

Bernard and al. _et al._ | AlphaFold 3 for RNA 

bioR _χ_ iv | 11 

bioRxiv preprint doi: https://doi.org/10.1101/2024.06.13.598780; this version posted July 22, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

Rosetta Prediction of Complex Global RNA Folds. _Structure_ , 28:963–976.e6, 8 2020. ISSN 09692126. doi: 10.1016/j.str.2020.05.011. 

15. Xiaojun Xu and Shi-Jie Chen. Hierarchical Assembly of RNA Three-Dimensional Structures Based on Loop Templates. _Journal of Physical Chemistry B_ , 122:5327–5335, 2017. doi: 10.1021/acs.jpcb.7b01933. 

16. Yi Zhang, Jun Wang, and Yi Xiao. 3dRNA: 3D Structure Prediction from Linear to Circular RNAs. _Journal of Molecular Biology_ , 434(11):167452, 2022. ISSN 0022-2836. doi: https: //doi.org/10.1016/j.jmb.2022.167452. Computation Resources for Molecular Biology. 

17. Mariusz Popenda, Marta Szachniuk, Maciej Antczak, Katarzyna J. Purzycka, Piotr Lukasiak, Natalia Bartol, Jacek Blazewicz, and Ryszard W. Adamiak. Automated 3D structure composition for large RNAs. _Nucleic Acids Research_ , 40:e112–e112, 8 2012. ISSN 1362-4962. doi: 10.1093/nar/gks339. 

18. Song Cao and Shi-Jie Chen. Physics-Based De Novo Prediction of RNA 3D Structures. _Journal of Physical Chemistry B_ , 115:4216–4226, 2011. doi: 10.1021/jp110370s. 

19. Magdalena Rother, Kristian Rother, Tomasz Puton, and Janusz M. Bujnicki. ModeRNA: a tool for comparative modeling of RNA 3D structure. _Nucleic Acids Research_ , 39:4007–4022, 5 2011. ISSN 1362-4962. doi: 10.1093/nar/gkq1320. 

20. Samuel C Flores, Yaqi Wan, Rick Russell, and Russ B Altman. Predicting RNA structure by multiple template homology modeling. _Pacific Symposium on Biocomputing. Pacific Symposium on Biocomputing_ , page 216—227, 2010. ISSN 2335-6928. doi: 10.1142/9789814295291_0024. 

21. Rhiju Das and David Baker. Automated de novo prediction of native-like RNA tertiary structures. _Proceedings of the National Academy of Sciences of the United States of America_ , 104:14664–9, 10 2007. doi: 10.1073/pnas.0703836104. 

22. Andrew W. Senior, Richard Evans, John Jumper, James Kirkpatrick, Laurent Sifre, Tim Green, Chongli Qin, Augustin Žídek, Alexander W. R. Nelson, Alex Bridgland, Hugo Penedones, Stig Petersen, Karen Simonyan, Steve Crossan, Pushmeet Kohli, David T. Jones, David Silver, Koray Kavukcuoglu, and Demis Hassabis. Improved protein structure prediction using potentials from deep learning. _Nature_ , 577:706–710, 1 2020. ISSN 0028-0836. doi: 10.1038/s41586-019-1923-7. 

23. John Jumper, Richard Evans, Alexander Pritzel, Tim Green, Michael Figurnov, Olaf Ronneberger, Kathryn Tunyasuvunakool, Russ Bates, Augustin Žídek, Anna Potapenko, Alex Bridgland, Clemens Meyer, Simon A. A. Kohl, Andrew J. Ballard, Andrew Cowie, Bernardino Romera-Paredes, Stanislav Nikolov, Rishub Jain, Jonas Adler, Trevor Back, Stig Petersen, David Reiman, Ellen Clancy, Michal Zielinski, Martin Steinegger, Michalina Pacholska, Tamas Berghammer, Sebastian Bodenstein, David Silver, Oriol Vinyals, Andrew W. Senior, Koray Kavukcuoglu, Pushmeet Kohli, and Demis Hassabis. Highly accurate protein structure prediction with AlphaFold. _Nature_ , 596:583–589, 8 2021. ISSN 0028-0836. doi: 10.1038/s41586-021-03819-2. 

24. Robin Pearce, Gilbert S. Omenn, and Yang Zhang. De Novo RNA Tertiary Structure Prediction at Atomic Resolution Using Geometric Potentials from Deep Learning. _bioRxiv_ , May 2022. doi: 10.1101/2022.05.15.491755. 

25. Tao Shen, Zhihang Hu, Zhangzhi Peng, Jiayang Chen, Peng Xiong, Liang Hong, Liangzhen Zheng, Yixuan Wang, Irwin King, Sheng Wang, et al. E2Efold-3D: End-to-End Deep Learning Method for Accurate de Novo RNA 3D Structure Prediction. _arXiv preprint arXiv:2207.01586_ , 2022. 

26. Y. Li, C. Zhang, C. Feng, and et al. Integrating end-to-end learning with deep geometrical potentials for ab initio RNA structure prediction. _Nature Communications_ , 14:5745, 2023. doi: 10.1038/s41467-023-41303-9. 

27. Yuki Kagaya, Zicong Zhang, Nabil Ibtehaz, Xiao Wang, Tsukasa Nakamura, David Huang, and Daisuke Kihara. NuFold: A Novel Tertiary RNA Structure Prediction Method Using Deep Learning with Flexible Nucleobase Center Representation. _bioRxiv_ , 2023. doi: 10. 1101/2023.09.20.558715. 

28. W. Wang, C. Feng, R. Han, and et al. trRosettaRNA: automated prediction of RNA 3D structure with transformer network. _Nat Commun_ , 14:7266, 2023. doi: 10.1038/ s41467-023-42528-4. 

29. R Das, RC Kretsch, AJ Simpkin, and et al. Assessment of three-dimensional RNA structure prediction in CASP15. _Proteins_ , 91(12):1747–1770, 2023. doi: 10.1002/prot.26602. 

30. Clément Bernard, Guillaume Postic, Sahar Ghannay, and Fariza Tahi. State-of-the-RNArt: benchmarking current methods for RNA 3D structure prediction. _NAR Genomics and Bioinformatics_ , 6(2):lqae048, June 2024. doi: 10.1093/nargab/lqae048. 

31. Bohdan Schneider, Blake Alexander Sweeney, Alex Bateman, Jiri Cerny, Tomasz Zok, and Marta Szachniuk. When will RNA get its AlphaFold moment? _Nucleic Acids Research_ , page gkad726, 09 2023. ISSN 0305-1048. doi: 10.1093/nar/gkad726. 

32. J. Abramson, J. Adler, J. Dunger, et al. Accurate structure prediction of biomolecular interactions with alphafold 3. _Nature_ , 630(493):493–500, 2024. doi: 10.1038/s41586-024-07487-w. 

33. Leven M. Wadley, Kevin S. Keating, Carlos M. Duarte, and Anna Marie Pyle. Evaluating and Learning from RNA Pseudotorsional Space: Quantitative Validation of a Reduced Representation for RNA Structure. _Journal of Molecular Biology_ , 372(4):942–957, 2007. ISSN 0022-2836. doi: https://doi.org/10.1016/j.jmb.2007.06.058. 

34. Clement Bernard, Guillaume Postic, Sahar Ghannay, and Fariza Tahi. RNA-TorsionBERT: leveraging language models for RNA 3D torsion angles prediction. _bioRxiv_ , 6 2024. doi: 10.1101/2024.06.06.597803. 

35. Patrick Gendron, Sébastien Lemieux, and François Major. Quantitative analysis of nucleic acid three-dimensional structures11edited by i. tinoco. _Journal of Molecular Biology_ , 308 (5):919–936, 2001. ISSN 0022-2836. doi: https://doi.org/10.1006/jmbi.2001.4626. 

36. H.A. Gabb, S.R. Sanghani, C.H. Robert, and C. Prévost. Finding and visualizing nucleic acid base stacking. _Journal of Molecular Graphics_ , 14(1):6–11, 1996. ISSN 0263-7855. doi: https://doi.org/10.1016/0263-7855(95)00086-0. 

37. Marc Parisien, José Cruz, Eric Westhof, and François Major. New metrics for comparing and assessing discrepancies between RNA 3D structures and models. _RNA (New York, N.Y.)_ , 15:1875–85, 09 2009. doi: 10.1261/rna.1700409. 

38. Helen M. Berman, John Westbrook, Zukang Feng, Gary Gilliland, T. N. Bhat, Helge Weissig, Ilya N. Shindyalov, and Philip E. Bourne. The Protein Data Bank. _Nucleic Acids Research_ , 28(1):235–242, 01 2000. ISSN 0305-1048. doi: 10.1093/nar/28.1.235. 

39. José Cruz, Marc-Frédérick Blanchet, Michal Boniecki, Janusz Bujnicki, Shi-Jie Chen, Song 

Cao, Rhiju Das, Feng Ding, Nikolay Dokholyan, Samuel Flores, Lili Huang, Christopher Lavender, Veronique Lisi, François Major, Katarzyna Mikolajczak, Dinshaw Patel, Anna Philips, Tomasz Puton, John Santalucia, and Eric Westhof. RNA-Puzzles: A CASP-like evaluation of RNA three-dimensional structure prediction. _RNA (New York, N.Y.)_ , 18:610– 25, 02 2012. doi: 10.1261/rna.031054.111. 

40. José Almeida Cruz, Marc-Frédérick Blanchet, Michal Boniecki, Janusz M. Bujnicki, ShiJie Chen, Song Cao, Rhiju Das, Feng Ding, Nikolay V. Dokholyan, Samuel Coulbourn Flores, Lili Huang, Christopher A. Lavender, Véronique Lisi, François Major, Katarzyna Mikolajczak, Dinshaw J. Patel, Anna Philips, Tomasz Puton, John Santalucia, Fredrick Sijenyi, Thomas Hermann, Kristian Rother, Magdalena Rother, Alexander Serganov, Marcin Skorupski, Tomasz Soltysinski, Parin Sripakdeevong, Irina Tuszynska, Kevin M. Weeks, Christina Waldsich, Michael Wildauer, Neocles B. Leontis, and Eric Westhof. RNA-Puzzles : A CASP-like evaluation of RNA three-dimensional structure prediction. _RNA_ , 18:610–625, 4 2012. ISSN 1355-8382. doi: 10.1261/rna.031054.111. 

41. Zhichao Miao, Ryszard W Adamiak, Marc F Blanchet, Michal Boniecki, Janusz M Bujnicki, Shi-Jie Chen, Clarence Cheng, Grzegorz Chojnowski, Fang-Chieh Chou, Pablo Cordero, Jose Almeida Cruz, Adrian R Ferré-D’Amaré, Rhiju Das, Feng Ding, Nikolay V Dokholyan, Stanislaw Dunin-Horkawicz, Wipapat Kladwang, Andrey Krokhotin, Grzegorz Lach, Marcin Magnus, and et al. RNA-Puzzles Round II: assessment of RNA structure prediction programs applied to three large RNA structures. _RNA_ , 21(6):1066–1084, 2015. doi: 10.1261/rna.049502.114. 

42. Zhichao Miao, Ryszard W. Adamiak, Maciej Antczak, Robert T. Batey, Alexander J. Becka, Marcin Biesiada, Michał J. Boniecki, Janusz M. Bujnicki, Shi-Jie Chen, Clarence Yu Cheng, Fang-Chieh Chou, Adrian R. Ferré-D’Amaré, Rhiju Das, Wayne K. Dawson, Feng Ding, Nikolay V. Dokholyan, Stanisław Dunin-Horkawicz, Caleb Geniesse, Kalli Kappel, Wipapat Kladwang, Andrey Krokhotin, Grzegorz E. Łach, François Major, Thomas H. Mann, Marcin Magnus, Katarzyna Pachulska-Wieczorek, Dinshaw J. Patel, Joseph A. Piccirilli, Mariusz Popenda, Katarzyna J. Purzycka, Aiming Ren, Greggory M. Rice, John Santalucia, Joanna Sarzynska, Marta Szachniuk, Arpit Tandon, Jeremiah J. Trausch, Siqi Tian, Jian Wang, Kevin M. Weeks, Benfeard Williams, Yi Xiao, Xiaojun Xu, Dong Zhang, Tomasz Zok, and Eric Westhof. RNA-Puzzles Round III: 3D RNA structure prediction of five riboswitches and one ribozyme. _RNA_ , 23:655–672, 5 2017. ISSN 1355-8382. doi: 10.1261/rna.060368.116. 

43. Zhichao Miao, Ryszard W. Adamiak, Maciej Antczak, Michal J. Boniecki, Janusz Bujnicki, Shi-Jie Chen, Clarence Yu Cheng, Yi Cheng, Fang-Chieh Chou, Rhiju Das, Nikolay V. Dokholyan, Feng Ding, Caleb Geniesse, Yangwei Jiang, Astha Joshi, Andrey Krokhotin, Marcin Magnus, Olivier Mailhot, Francois Major, Thomas H. Mann, Pawel Piatkowski, Radoslaw Pluta, Mariusz Popenda, Joanna Sarzynska, Lizhen Sun, Marta Szachniuk, Siqi Tian, Jian Wang, Jun Wang, Andrew M. Watkins, Jakub Wiedemann, Yi Xiao, Xiaojun Xu, Joseph D. Yesselman, Dong Zhang, Yi Zhang, Zhenzhen Zhang, Chenhan Zhao, Peinan Zhao, Yuanzhe Zhou, Tomasz Zok, Adriana Zyla, Aiming Ren, Robert T. Batey, Barbara L. Golden, Lin Huang, David M. Lilley, Yijin Liu, Dinshaw J. Patel, and Eric Westhof. RNAPuzzles Round IV: 3D structure predictions of four ribozymes and two aptamers. _RNA_ , 26: 982–995, 8 2020. ISSN 1355-8382. doi: 10.1261/rna.075341.120. 

44. Louis Becquey, Eric Angel, and Fariza Tahi. RNANet: An Automatically Built Dual-Source Dataset Integrating Homologous Sequences and RNA Structures. _Bioinformatics_ , 37(9): 1218–1224, 2021. doi: 10.1093/bioinformatics/btaa944. 

45. M. Szikszai, M. Magnus, S. Sanghi, S. Kadyan, N. Bouatta, and E. Rivas. RNA3DB: A structurally-dissimilar dataset split for training and benchmarking deep learning models for RNA structure prediction. _Journal of Molecular Biology_ , March 2024. doi: 10.1016/j.jmb. 2024.168552. Epub ahead of print. 

46. Minkyung Baek, Rebecca McHugh, Ivan Anishchenko, and et al. Accurate prediction of protein-nucleic acid complexes using RoseTTAFoldNA. _Nat Methods_ , 21:117–121, 2024. doi: 10.1038/s41592-023-02086-5. 

47. K. Chen, Y. Zhou, S. Wang, and P. Xiong. Rna tertiary structure modeling with briq potential in casp15. _Proteins_ , 91:1771–1778, 2023. 

48. Congzhou M. Sha, Jian Wang, and Nikolay V. Dokholyan. Predicting 3D RNA structure from solely the nucleotide sequence using Euclidean distance neural networks. _Biophysical Journal_ , 122(3, Supplement 1):444a, 2023. ISSN 0006-3495. doi: https://doi.org/10.1016/j. bpj.2022.11.2396. 

49. Ioanna Kalvari, Eric P. Nawrocki, Nancy Ontiveros-Palacios, Justyna Argasinska, Kevin Lamkiewicz, Manja Marz, Sam Griffiths-Jones, Claire Toffano-Nioche, Daniel Gautheret, Zasha Weinberg, Elena Rivas, Sean R. Eddy, Robert D. Finn, Alex Bateman, and Anton I. Petrov. Rfam 14: Expanded Coverage of Metagenomic, Viral and MicroRNA Families. _Nucleic Acids Research_ , 2020. doi: 10.1093/nar/gkaa1047. 

50. RNAcentral Consortium. RNAcentral 2021: Secondary Structure Integration, Improved Sequence Search and New Member Databases. _Nucleic Acids Research_ , 49(D1):D212–D220, 2021. 

51. Eric W Sayers, Evan E Bolton, J Rodney Brister, Kathi Canese, Jessica Chan, Donald C Comeau, Catherine M Farrell, Michael Feldgarden, Anna M Fine, Kathryn Funk, et al. Database resources of the National Center for Biotechnology Information in 2023. _Nucleic acids research_ , 51(D1):D29–D38, 2023. 

52. Richard Evans, Michael O’Neill, Alexander Pritzel, Natasha Antropova, Andrew Senior, Tim Green, Augustin Zidek, Russ Bates, Sam Blackwell, Jason Yim, Olaf Ronneberger, Sebastian Bodenstein, Michal Zielinski, Alex Bridgland, Anna Potapenko, Andrew Cowie, Kathryn Tunyasuvunakool, Rishub Jain, Ellen Clancy, Pushmeet Kohli, John Jumper, and Demis Hassabis. Protein complex prediction with AlphaFold-Multimer. _bioRxiv_ , page 2021.10.04.463034, 10 2021. doi: 10.1101/2021.10.04.463034. Preprint. 

53. Ziwei Ji, Nayeon Lee, Rita Frieske, Tiezheng Yu, Dan Su, Yan Xu, Etsuko Ishii, Ye Jin Bang, Andrea Madotto, and Pascale Fung. Survey of Hallucination in Natural Language Generation. _ACM Comput. Surv._ , 55(12), mar 2023. ISSN 0360-0300. doi: 10.1145/3571730. 

54. B. Adamczyk, M. Antczak, and M. Szachniuk. RNAsolo: a repository of clean, experimentally determined RNA 3D structures. _Bioinformatics_ , 38(14):3668–3670, 2022. doi: 10.1093/bioinformatics/btac386. 

55. Limin Fu, Beifang Niu, Zhengwei Zhu, et al. CD-HIT: accelerated for clustering the nextgeneration sequencing data. _Bioinformatics_ , 28(23):3150–3152, 12 2012. ISSN 1367-4803. doi: 10.1093/bioinformatics/bts565. 

Bernard and al. _et al._ | AlphaFold 3 for RNA 

12 | bioR _χ_ iv 

bioRxiv preprint doi: https://doi.org/10.1101/2024.06.13.598780; this version posted July 22, 2024. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under aCC-BY-NC-ND 4.0 International license. 

56. Xiao-Wei Qiang, Chen Zhang, Hai-Long Dong, Fu-Jia Tian, Hang Fu, Ya-Jun Yang, Liang Dai, Xing-Hua Zhang, and Zhi-Jie Tan. Multivalent Cations Reverse the Twist-Stretch Coupling of RNA. _Phys. Rev. Lett._ , 128:108103, Mar 2022. doi: 10.1103/PhysRevLett.128. 108103. 

57. Fei Liu and Zhong-can Ou-Yang. Monte Carlo Simulation for Single RNA Unfolding by Force. _Biophysical Journal_ , 88(1):76–84, 2005. ISSN 0006-3495. doi: 10.1529/biophysj. 104.049239. 

58. Marc Parisien and François Major. The MC-Fold and MC-Sym pipeline infers RNA structure from sequence data. _Nature_ , 452:51–55, 3 2008. ISSN 0028-0836. doi: 

   - 10.1038/nature06684. 

59. Marcin Magnus, Maciej Antczak, Tomasz Zok, Jakub Wiedemann, Piotr Lukasiak, Yang Cao, Janusz M. Bujnicki, Eric Westhof, Marta Szachniuk, and Zhichao Miao. RNA-Puzzles toolkit: a computational resource of RNA 3D structure benchmark datasets, structure manipulation, and evaluation tools. _Nucleic Acids Research_ , 2019. doi: 10.1093/nar/gkz1108. 

60. Clement Bernard, Guillaume Postic, Sahar Ghannay, and Fariza Tahi. RNAdvisor: a comprehensive benchmarking tool for the measure and prediction of RNA structural model quality. _Briefings in Bioinformatics_ , 25:bbae064, March 2024. doi: 10.1093/bib/bbae064. 

61. Sandro Bottaro, Francesco Di Palma, and Giovanni Bussi. The Role of Nucleobase Interactions in RNA Structure and Dynamics. _Nucleic acids research_ , 42, 10 2014. doi: 10.1093/nar/gku972. 

62. Yang Zhang and Jeffrey Skolnick. Scoring function for automated assessment of protein structure template quality. _Proteins_ , 57(4):702—710, December 2004. ISSN 0887-3585. doi: 10.1002/prot.20264. 

63. Sha Gong, Chengxin Zhang, and Yang Zhang. RNA-align: quick and accurate alignment of RNA 3D structures based on size-independent TM-scoreRNA. _Bioinformatics_ , 35:4459– 4461, 11 2019. ISSN 1367-4803. doi: 10.1093/bioinformatics/btz282. 

64. Adam Zemla, Ceslovas Venclovas, John Moult, and Krzysztof Fidelis. Processing and analysis of CASP3 protein structure predictions. _Proteins: Structure, Function, and Bioinformatics_ , 37(S3):22–29, 1999. doi: https://doi.org/10.1002/(SICI)1097-0134(1999)37:3+<22:: AID-PROT5>3.0.CO;2-W. 

65. Kliment Olechnovic, Eleonora Kulberkyte, and Ceslovas Venclovas. CAD-score: A new contact area difference-based function for evaluation of protein structural models. _Proteins_ , 81, 01 2013. doi: 10.1002/prot.24172. 

66. Valerio Mariani, Marco Biasini, Alessandro Barbato, and Torsten Schwede. lDDT: a local superposition-free score for comparing protein structures and models using distance difference tests. _Bioinformatics (Oxford, England)_ , 29(21):2722–2728, 2013. doi: 10.1093/bioinformatics/btt473. 

67. Christine Hajdin, Feng Ding, Nikolay Dokholyan, and Kevin Weeks. On the significance of an RNA tertiary structure prediction. _RNA (New York, N.Y.)_ , 16:1340–9, 07 2010. doi: 10.1261/rna.1837410. 

68. Tomasz Zok, Mariusz Popenda, and Marta Szachniuk. MCQ4Structures to compute similarity of molecule structures. _Central European Journal of Operations Research_ , 22, 04 2013. doi: 10.1007/s10100-013-0296-5. 

69. Chengxin Zhang, Morgan Shine, Anna Marie Pyle, and Yang Zhang. US-align: Universal Structure Alignment of Proteins, Nucleic Acids and Macromolecular Complexes. _Nature Methods_ , 19:1109–1115, 2022. 

Bernard and al. _et al._ | AlphaFold 3 for RNA 

bioR _χ_ iv | 13 

