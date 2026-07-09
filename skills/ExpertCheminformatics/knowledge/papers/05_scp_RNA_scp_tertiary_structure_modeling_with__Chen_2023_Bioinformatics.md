Received: 15 April 2023 Revised: 22 June 2023 Accepted: 8 August 2023 

DOI: 10.1002/prot.26574 

**==> picture [77 x 16] intentionally omitted <==**

## R E S E A R C H A R T I C L E 

## RNA tertiary structure modeling with BRiQ potential in CASP15 

## Ke Chen[1,2] | Yaoqi Zhou[3] | Sheng Wang[4] | Peng Xiong[1,2] 

1University of Science and Technology of China, Hefei, China 

2Suzhou Institute for Advanced Research, University of Science and Technology of China, Suzhou, China 

3Institute of Systems and Physical Biology, Shenzhen Bay Laboratory, Shenzhen, China 

4Shanghai Zelixir Biotech Co. Ltd, Shanghai, China 

## Correspondence 

Yaoqi Zhou, Institute of Systems and Physical Biology, Shenzhen Bay Laboratory, Guangming District, Shenzhen 518107, China. Email: zhouyq@szbl.ac.cn 

Sheng Wang, Shanghai Zelixir Biotech Co. Ltd, Shanghai 200212, China. Email: wangsheng@zelixir.com 

Peng Xiong, University of Science and Technology of China, Hefei 230026, China. Email: xiongxp@ustc.edu.cn 

## Abstract 

We describe the modeling method for RNA tertiary structures employed by team AIchemy_RNA2 in the 15th Critical Assessment of Structure Prediction (CASP15). The method consists of the following steps. Firstly, secondary structure information was derived from various manually-verified sources. With this information, the full length RNA was fragmented into structural modules. The structures of each module were predicted and then assembled into the full structure. To reduce the searching conformational space, an RNA structure was organized into an optimal base folding tree. And to further improve the sampling efficiency, the energy surface was smoothed at high temperatures during the Monte Carlo sampling to make it easier to move across the energy barrier. The statistical potential energy function BRiQ was employed during Monte Carlo energy optimization. 

## K E Y W O R D S 

RNA structure prediction, Statistical potential 

## Funding information 

National Key Research and Development Program of China(NO.2021YFF1200400); Shanghai Zelixir Biotech Co. Ltd; Shenzhen Science and Technology Program [KQTD20170330155106581]; the Major Program of Shenzhen Bay Laboratory S201101001 

## 1 | INTRODUCTION 

RNA is a special biological macromolecule that can both transfer genetic information and perform biological functions, including catalysis[1,2] and gene regulation.[2,3] These functions depend on the specific tertiary structure of RNA,[4,5] therefore, characterization of RNA structures is of crucial importance.[6] Among various methods serving for this purpose, computational modeling of RNA structures is developing into an important and rapidly-advancing field.[5,6] Similar to prediction of protein structures, a variety of approaches have been developed for predicting the RNA 3D structure,[7] including homology modeling,[8,9] fragment assembly,[10][–][16] and de novo prediction with coarse grained models[17][–][20] as well as deep learning methods,[21][–][26] following the success of AlphaFold2.[27] Since 2011, blind tests of RNA structure prediction were carried out in RNA- 

puzzles (https://www.rnapuzzles.org) to evaluate the capabilities and limitations of current methods. The test was introduced to 15th Community Wide Experiment on the Critical Assessment of Techniques for Protein Structure Prediction (CASP15, https://predictioncenter.org/casp15) for the first time and received unprecedented attention. 

Our team (AIchemy_RNA2) took part in the RNA 3D structure prediction experiment in CASP15 with the best performance according to the sum Z-score. We followed a classic energy-based strategy to predict RNA structure, whose performance depends on the accuracy of the energy potential, and the effectiveness of conformational sampling. In our previous work, we proposed a Backbone Rotameric and Quantum mechanical energy scaled base-base knowledge-based potential (BRiQ) for RNA structure refinement.[28] Unlike other mostly coarse-grained statistical potentials, the BRiQ potential is a full-atom 

wileyonlinelibrary.com/journal/prot 

© 2023 Wiley Periodicals LLC. 1771 

Proteins. 2023;91:1771–1778. 

1772 

CHEN ET AL. 

potential that includes all bonded and non-bonded interactions. In addition, unlike a traditional pairwise all-atom molecular force field such as AMBER[29] equipped with analytic formula, the BRiQ potential is high dimensional in discrete numerical representations. To optimize this statistical potential, we developed a base folding tree algorithm to sample the RNA structural space. A number of strategies were employed to reduce the conformational space and increase the efficiency of sampling. The most important strategy can be described as divide and conquer: RNA structure modules were predicted first and then assembled into the full model for refinement. For some targets, the restraints derived from homology models were used. The overall 

pipeline is not yet fully automatic. Manual intervention is necessary in most cases. 

## 2 | METHODS 

## 2.1 | Overview of the pipeline 

In CASP15, we participated in the RNA tertiary structure category with group ID AIchemy_RNA2. The overview of the prediction pipeline is shown in Figure 1. Starting from the target sequence, we first 

**==> picture [330 x 514] intentionally omitted <==**

FIGURE 1 The schematic diagram of the RNA tertiary structure modeling pipeline. 

1773 

CHEN ET AL. 

performed a Needleman–Wunsch algorithm which align the sequence against the PDB database to detect homology structure. Then, we attempted various strategies to obtain the secondary structure of the target sequence, including homology analysis, literature search and our own energy-based secondary structure prediction program. With reliable secondary structure information, tertiary structure modules were identified by human intuition and predicted using RNA-BRiQ programs. For each structure module, we generated thousands of decoy models. These models were clustered using a density-based clustering algorithm. Representative models were selected for the assembling procedure. Finally, the overall structures were optimized using the RNABRiQ program and five models for each target were selected. 

## 2.2 | Representation of an RNA molecule 

– and phosphate. The base is considered as a rigid body consisting of 8 11 non-hydrogen atoms. The position of base atoms is described by a local frame (csres) defined by atom C1[0] , N9, and C4 for adenine and guanine or C1[0] , N1, and C2 for cytosine and uracil. The ribose contains 8 atoms: O2[0] , O3[0] , and C5[0] plus 5 atoms in the sugar ring. The coordinates in the local frame csres of the base were clustered into 1500 conformers, namely ribose rotamers. Thus, the positions of ribose atoms could be described by the local frame cs1 and the ribose rotamer type. It is worth mentioning that our RNA residue model is a little different from the PDB format. In PDB format, the phosphate group is linked to O5[0] atom, one needs three dihedral angles (C5[0] - O5[0] -P-O3[0] , C4[0] -C5[0] -O5[0] -P, O4[0] -C4[0] -C5[0] -O5[0] or α, β, γ) to determine its position, while in our model, the phosphate group of the residue is linked to O3[0] atom, only two dihedral angles (C2[0] -C3[0] -O3[0] -P, C3[0] -O3[0] - P-O5[0] or ε, ζ) are required to place the phosphate group (Figure 2B). 

In our method, an RNA molecule is represented at two levels, the structure module level and the residue level. The structure module could be known as the smallest unit of RNA folding, which appears in different RNA structures recurrently and maintain similar conformation. For example, many common structure modules were contained in CASP15 RNA targets, like four-way junctions, UUCG-tetra loop, G-quadruplex and kissing loop (Figure 2A). 

At residue level, unlike other coarse-grained methods for RNA structure modeling, BRiQ utilizes a full-atom representation, except for hydrogen atoms which are treated as a part of the neighboring heavy atoms. Each residue is composed of three groups: base, ribose, 

## 2.3 | BRiQ potential and structure sampling 

We employed the BRiQ potential to guide ab initio modeling of structure modules and to refine the assembled full model. The BRiQ potential includes the following interactions: bonded interactions, base pairing and base stacking, hydrogen bonds between backbone oxygen atoms, polar interactions between base and backbone oxygen atoms, and steric clashes between all atoms. 

Bonded interactions for base, ribose, and phosphate groups were described differently. The base is considered as a rigid body thus, its 

**==> picture [451 x 249] intentionally omitted <==**

FIGURE 2 RNA structure module and RNA residue. (A) Four examples of RNA structure modules: (1) Four-way junction,[30] (2) UUCG tetra loop,[31] (3) G-quadruplex,[32] and (4) kissing loop.[33] (B) The difference between RNA residue models between PDB format and BRiQ format: (1) In PDB format, the phosphate group is linked to O5[0] atom, one needs three dihedral angles (α, β, and γ) to determine its position. (2) In BRiQ format, the phosphate group is linked to O3' atom, we only need two dihedral angles (ε, ζ) to control its position, thus loop closure becomes easier. 

1774 

CHEN ET AL. 

bonded interaction is ignored. The ribose is represented by rotamers, whose energies are proportional to �log(rot). For the phosphate group, the energy includes a special form of the dihedral angle energy, which takes into account the coupling between the adjacent three dihedral angles. Base pairing and base stacking energies are described as 6D statistical energies with well depths rescaled according to quantum mechanical calculations. Other polar interactions are described by 3D or 4D statistical terms. There is also an energy term for steric clashes (without attractive terms in the van der Waals energy). 

To make it easier to move across an energy barrier, we have smoothed the energy landscape. In conformational sampling, the highest energy barrier originates from bond breaking and steric clashes. We employed two strategies to reduce the barrier. First, we replaced the high energy region for chain breaking and steric clashes by a linear extension. During simulated annealing, we imposed weak penalties for bond breaking and steric clashes at high temperature and strong penalties at low temperature. This parameter changes make a more efficient sampling of conformational space. 

The BRiQ potential is coupled with a nucleobase-centric tree (NuTree) algorithm for conformational sampling, in which each node denotes a residue and each edge represents the relative position between two local frames of the base, or a SE(3) transformation. The edges in the NuTree connecting Watson–Crick pairs, non-Watson–Crick pairs, sequential stacking neighbors, sequential free neighbors, 1–3 nonsequential stacking neighbors and others were considered as different edge types. Each edge type corresponds to a specific SE(3) transformation space with different size. The space size for sequential free neighbors is much larger than that for Watson–Crick pairs and for sequential stacking neighbors. There is no unique method for constructing a NuTree. In CASP15, many NuTrees were constructed manually to minimize the conformational space. After the NuTree construction, we use Monte Carlo method to sample the conformational space. The sampling involves node and edge sampling. Node sampling allows either a random selection of ribose rotamers or a small adjustment of the base coordinate system. Node sampling do not change the positions of other nodes. Edge sampling changes the relative position of two connecting nodes by a minor adjustment from the old orientation or by selecting an orientation from a specific set according to the edge type. The position of all child nodes may be changed by edge sampling. 

Furthermore, we have two types of constraints: those acting on the nodes and those acting on the edges. These constraints were applied to fix the structure modules generated from homologous templates (if any), for example the G-quadruplex in R1126 and R1136, and the helical regions in large RNA molecules to increase sampling efficiency, for example, R1138. 

## 2.4 | Homology template detection 

– Firstly, we adopt the Needleman Wunsch algorithm to search the target sequence against the PDB sequence library. For target R1107 and R1108, we find a hit PDB: 4PR6[34] with sequence identity of 62.3%, which was employed as the structure template. For target R1116, 

template PDB: 7LYG[35] can match to 30 nucleotides on 5[0] end and 37 nucleotides on 3' end. As a result, we only predicted the central regions. For target R1117, we employed template PDB: 3FU2[36] with a sequence identity of 50% and consistent secondary structure. For synthetic RNAs, we found no templates but detected ligand binding modules. Target R1126 contains a 1TU binding module, whose template is PDB: 4KZD.[32] Target R1136 contains a 1TU binding module and a J93 binding module, whose templates are PDB: 4KZD[32] and PDB: 7EOP.[37] Finally, the template for protein–RNA complex R1189 and R1190 is PDB: 2MF0.[38] The ligand name helped us to locate the correct ligand binding module of R1136. 

## 2.5 | Secondary structure determination 

In order to achieve best modeling performance, we made our best effort to employ correct and complete secondary structure as input. For target R1107, R1108, R1116, R1117, R1189, and R1190, secondary structure information could be derived from their corresponding templates. For synthetic RNAs, UUCG tetra loops were utilized at the end of the helixes, which became a cue to infer the secondary structure. The complete secondary structure of these synthetic RNAs were predicted by optimizing a simplified BRiQ energy, the related article is in preparation. For target R1149, R1156, and the middle region of R1116, the secondary structures came from the literature,[39][–][41] which reported chemical probing results. 

## 2.6 | Structure module assignment and prediction 

We employed a simple strategy to assign modules according to the secondary structure. First, we cut all helixes from the middle, and second, we reduced the length of remaining helixes on each segment to two base pairs. Thus, an RNA structure was turned into several structure modules connected by helixes. For some special cases, ligand binding modules in targets R1126 and R1136 were identified from the corresponding template, and kissing loops in targets R1126 and R1138 were identified manually. Using the RNA-BRiQ program, we generated about 2000 models for each structure module and then selected top 20% low energy models, which were then clustered by k-means algorithm. Here, we employ one example to illustrate the details of module structure modeling. 

The most frequent module in CASP15 is the four-way junction module, which appears in target R1126, R1128, R1136, R1138, R1149, and R1156. It is a recurrent structure module in native structures and is a key unit for constructing synthetic RNAs. The sequences of this module vary in different targets, but they have the same secondary structure and similar 3D structures. Before the start of Monte Carlo sampling, a NuTree is constructed first. The topology of NuTree is not unique, and different NuTrees tend to sample different structural spaces. For example, in Figure 3, we constructed two different NuTrees for the four way junction module. For each NuTree, we generated 2000 decoy models. These models can be grouped into 

CHEN ET AL. 

1775 

**==> picture [398 x 349] intentionally omitted <==**

FIGURE 3 An example of assignment and prediction of the four-way junction module. (A) The example sequence and secondary structure of the module. (B) The topologies of two different NuTrees, NuTreeA, and NuTreeB for the same sequence. (C) The representative conformations of the four clusters modeled from the NuTrees. These clusters are named after their numbering. (D) The population percentage of each cluster modeled from NuTreeA and NuTreeB, respectively. 

four clusters, models generated by NuTreeA tend to fold into conformation 1 and models generated by NuTreeB tend to fold into conformation 3. For other more complex modules (e.g., the kissing loop in target R1136 and R1138), we construct the NuTree manually. Proper NuTrees are critical for improving sampling efficiency. 

## 2.7 | Structure module assembling and refinement 

The time complexity of our sampling algorithm is O(n[3] ). It takes about 20 min to generate a structure model with 50 nucleotides, the computing time rises to about 3 h when the sequence length increases to 100 nucleotides. Besides, the alternative conformational space of longer RNA sequence is much larger, we have to generate much more decoy models. Therefore, we split the complete molecule into structure modules, predicted the structure of modules and performed assembling. The boundaries of the modules are in the helix region. Thus, we made the assembling by aligning the local frame of the residues in helix. When the structure module has multiple conformations, such as the four states of the four way junction discussed above, we iterated over 

all possible combinations and generated different starting models for final refinement. For those large RNAs with multiple structure modules, the assembly process is hierarchical, small modules assembled to large fragments and large fragments assembled to the complete model. 

We employed the BRiQ program for final refinement of the assembled structures. In addition to the standard refinement protocol, we included additional constraints to reduce the searching space. There were two types of constraints, those acting on the nodes to fix node positions and those acting on the edges to fix relative orientations. In target R1107, R1108, and R1116, the regions that match the structure templates were fixed. In target R1117, R1126, and R1136, the ligand binding modules were fixed. 

## 3 | RESULTS AND DISCUSSION 

## 3.1 | Overall ranking 

When we ranked the performance of different methods based on combined Z-scores, our method is in the leading position. Among the 

1776 

CHEN ET AL. 

12 RNA targets in CASP15, 6 targets (R1107, R1108, R1126, R1128, R1136, and R1138) were ranked first based on the rootmean-squared distance (RMSD). Two additional targets R1117 and R1156 were only slightly worse than the best models from Chen's group and GeneSilico, respectively. We capture the correct topology of target R1149, but RMSD was a little higher than other groups. Targets R1189 and R1190 were protein–RNA complexes. All models were beyond 15 Å RMSD and, thus, the performance ranking for these two targets is not suitable. We did not perform well on targets R1116 as discussed below. 

## 3.2 | Model accuracy 

Here, we go through all targets to review what went right and what went wrong. 

For target R1107 and R1108, the X-ray crystal structures of these two RNAs are homo-dimers, with two monomers connected by four base pairs at position 23–26. Our prediction did not restore the correct dimer state, base 22C and base 37G formed a wrong base pair, causing the conformation of this hairpin loop to deviate from the natural state. The structure template for these two targets is a monomer (PDB: 4PR6), and the wrong base pair was inferred from this template. 

For target R1116, there was a large deviation between our predicted model and the X-ray crystal structure, the deviation came from the difference between alternative conformations of the four-way junction module. By the time we made this prediction, we had not 

realized that structure sampling results could be dominated by the NuTree topology. As a result, the default NuTree led us to the wrong conformation. 

For target R1117, the model we predicted is very close to the natural structure, with an RMSD of 2.27 Å, but one base (the cytosine at position 12) was not correctly predicted. In the native structure, the 12C forms a hydrogen bond to O6 atom of guanine at position 3, while in our predicted model, the 12C formed a hydrogen bond to the ribose O2[0] atom of position 29. This error caused our predicted model to be slightly worse than that of Chen's group. In structure template of this target, there is a chain break between position 11 and 12, we rebuild the loop from position 11 to 14 with neighbor bases fixed, and the position of 12C is more close to the structure template. The BRiQ energy of our predicted model is a bit lower than the native model, due to the contribution of base stacking between 12C and 13A in predicted model. 

For the four synthetic RNAs, there was no obvious error in our predictions. The RMSDs between predicted models and native structures were ranged from 4.3 to 8.7 Å. Our prediction accuracy was much higher than those of all other groups. 

For target R1149 and R1156, the topologies were determined by the four-way junction module. This time we constructed different kinds of NuTrees manually, and tested all combinations of module conformations. Our energy function could not tell the difference between these decoys, but at least one of them match to the native structure well with an RMSD of 10.5 and 7.6 Å. 

Currently, our program cannot handle the complex structure of protein and RNA, target R1189 and R1190 were modeled poorly. We 

**==> picture [342 x 311] intentionally omitted <==**

FIGURE 4 Comparison of native structure and our predicted model, the native structure was shown in cyan or on the left, predicted model was shown in magenta or on the right. (A) Target R1107,[42] the hairpin loop related to dimerization was not predicted well. (B) Target R1116,[43] the topology of fourway junction was wrong. (C) Target R1117,[44] the orientation of cytosine at position 12 was wrong in our predicted model. (D) Target R1128,[45] this target was well predicted. 

CHEN ET AL. 

1777 

made the modeling in the absence of protein with the conformation of the protein binding motif fixed (Figure 4). 

2. Serganov A, Patel DJ. Ribozymes, riboswitches and beyond: regulation of gene expression without proteins. Nat Rev Genet. 2007;8: 776-790. 

3. Rinn JL, Chang HY. Genome regulation by long noncoding RNAs. Annu Rev Biochem. 2012;81:145-166. 

## 4 | CONCLUSIONS 

In this work, we have described our pipeline to model the RNA tertiary structures in CASP15. The performance of the pipeline relies on (i) the reduction of conformational space brought by the hierarchical modeling framework and proper NuTrees built for structure modules, so that it was possible to reach a correct topology in limited time; (ii) the high accuracy of the BRiQ potential, which provided advantage especially when target topologies were predicted well by multiple groups. However, both structure sampling and energy functions need to be improved. Structure sampling with different NuTrees tend to reach different conformational spaces, perhaps sampling multiple NuTrees can make RNA structure sampling more adequate. The BRiQ energy function in some cases cannot distinguish near-native conformation from other conformations and needs further improvement. Moreover, the pipeline has not been fully automated that human intuition still plays an important role throughout the pipeline. Additionally, the BRiQ potential is currently inadequate for modeling of protein– RNA complexes. These shortages are awaiting further compliments and we still have a long way to pave for a universal high-resolution modeling method for RNA tertiary structures. 

## AUTHOR CONTRIBUTIONS 

Ke Chen: Writing – original draft; data curation; investigation. Yaoqi Zhou: Writing – review and editing; supervision. Sheng Wang: Project administration. Peng Xiong: Conceptualization; methodology; writing – original draft; writing – review and editing. 

## ACKNOWLEDGMENTS 

We would like to thank Limin Sheng, Liangzhen Zheng, Minzhi Lin for the support to the project. Yaoqi Zhou gratefully acknowledges that the High Performance Computing Cluster at Shenzhen Bay Laboratory was involved in completing this research. He also would like to thank the support of National Key Research and Development Program of China (No. 2021YFF1200400) and the Major Program of Shenzhen Bay Laboratory S201101001, and Shenzhen Science and Technology Program [KQTD20170330155106581]. 

## CONFLICT OF INTEREST STATEMENT 

The authors declare no competing interests. 

## PEER REVIEW 

The peer review history for this article is available at https://www. webofscience.com/api/gateway/wos/peer-review/10.1002/prot.26574. 

## REFERENCES 

1. Pyle AM. Ribozymes: a distinct class of metalloenzymes. Science. 1993;261:709-714. 

4. Ganser LR, Kelly ML, Herschlag D, Al-Hashimi HM. The roles of structural dynamics in the cellular functions of RNAs. Nat Rev Mol Cell Biol. 2019;20:474-489. 

5. Xu B, Zhu Y, Cao C, et al. Recent advances in RNA structurome. Sci China Life Sci. 2022;65:1285-1324. 

6. Zhang J. Advances and opportunities in RNA structure experimental determination and computational modeling. Nat Methods. 2022;15: 1193-1207. 

7. Somarowthu S. Progress and current challenges in modeling large RNAs. J Mol Biol. 2016;428:736-747. 

8. Rother M, Rother K, Puton T, Bujnicki JM. ModeRNA: a tool for comparative modeling of RNA 3D structure. Nucleic Acids Res. 2011;39: 4007-4022. 

9. Watkins AM, Rangan R, Das R. Chapter nine – using Rosetta for RNA homology modeling. In: Hargrove AE, ed. Methods in Enzymology. Vol 623. Academic Press; 2019:177-207. 

10. Das R, Baker D. Automated de novo prediction of native-like RNA tertiary structures. Proc Natl Acad Sci. 2007;104:14664-14669. 

11. Das R, Karanicolas J, Baker D. Atomic accuracy in predicting and designing noncanonical RNA structure. Nat Methods. 2010;7: 291-294. 

12. Watkins AM, Das R. FARFAR2: improved de novo Rosetta prediction of complex global RNA folds. Structure. 2020;28(8):963-e6. 

13. Popenda M, Szachniuk M, Antczak M, et al. Automated 3D structure composition for large RNAs. Nucleic Acids Res. 2012;40:e112. 

14. Zhao Y, Huang Y, Gong Z, Wang Y, Man J, Xiao Y. Automated and fast building of three-dimensional RNA structures. Sci Rep. 2012;2:734. 

15. Zhang Y, Wang J, Xiao Y. 3dRNA: building RNA 3D structure with improved template library. Comput Struct Biotechnol J. 2020;18:24162423. 

16. Parisien M, Major F. The MC-fold and MC-Sym pipeline infers RNA structure from sequence data. Nature. 2008;452:51-55. 

17. Xu X, Zhao P, Chen S-J. Vfold: a web server for RNA structure and folding thermodynamics prediction. PloS One. 2014;9:e107504. 

18. Boniecki MJ, Lach G, Dawson WK, et al. SimRNA: a coarse-grained method for RNA folding simulations and 3D structure prediction. Nucleic Acids Res. 2016;44:e63. 

19. Sharma S, Ding F, Dokholyan NV. iFoldRNA: three-dimensional RNA structure prediction and folding. Bioinformatics. 2008;24:1951-1952. 

20. Jonikas MA, Radmer RJ, Laederach A, et al. Coarse-grained modeling of large RNA molecules with knowledge-based potentials and structural filters. RNA. 2009;15:189-199. 

21. Townshend RJL, Eismann S, Watkins AM, et al. Geometric deep learning of RNA structure. Science. 2021;373:1047-1051. 

22. Feng C, Wang W, Han R, et al. Accurate de novo prediction of RNA 3D structure with transformer network. bioRxiv. 2022. doi:10.1101/ 2022.10.24.513506 

23. Pearce R, Omenn GS, Zhang Y. De novo RNA tertiary structure prediction at atomic resolution using geometric potentials from deep learning. bioRxiv. 2022. doi:10.1101/2022.05.15.491755 

24. Baek M, McHugh R, Anishchenko I, Baker D, DiMaio F. Accurate prediction of nucleic acid and protein-nucleic acid complexes using RoseTTAFoldNA. bioRxiv. 2022. doi:10.1101/2022.09.09.507333 

25. Li Y, Zhang C, Feng C, Freddolino PL, Zhang Y. Integrating end-to-end learning with deep geometrical potentials for ab initio RNA structure prediction. bioRxiv. 2022. doi:10.1101/2022.12.30.522296 

26. Shen T, Hu Z, Peng Z, et al. E2Efold-3D: end-to-end deep learning method for accurate de novo RNA 3D structure prediction. arXiv. 2022. doi:10.48550/arXiv.2207.01586 

1778 

CHEN ET AL. 

27. Jumper J, Evans R, Pritzel A, et al. Highly accurate protein structure prediction with AlphaFold. Nature. 2021;596:583-589. 

28. Xiong P, Wu R, Zhan J, Zhou Y. Pairing a high-resolution statistical potential with a nucleobase-centric sampling algorithm for improving RNA model refinement. Nat Commun. 2021;12:2777. 

29. Case DA, Cheatham TE, Darden T, et al. The Amber biomolecular simulation programs. J Comput Chem. 2005;26:1668-1688. 

30. Hohng S, Wilson TJ, Tan E, Clegg RM, Lilley DMJ, Ha T. Conformational flexibility of four-way junctions in RNA. J Mol Biol. 2004;336: 69-79. 

31. Cheong C, Cheong H-K. RNA structure: tetraloops. Encyclopedia of Life Sciences. John Wiley & Sons, Ltd; 2010. doi:10.1002/ 9780470015902.a0003135.pub2 

32. Huang H, Suslov NB, Li NS, et al. A G-quadruplex-containing RNA activates fluorescence in a GFP-like fluorophore. Nat Chem Biol. 2014;10:686-691. 

33. Liu D, Geary CW, Chen G, et al. Branched kissing loops for the construction of diverse RNA homooligomeric nanostructures. Nat Chem. 2020;12:249-259. 

34. Kapral GJ, Jain S, Noeske J, Doudna JA, Richardson DC, Richardson JS. New tools provide a second look at HDV ribozyme structure, dynamics and cleavage. Nucleic Acids Res. 2014;42:1283312846. 

35. Lee E, Bujalowski PJ, Teramoto T, et al. Structures of flavivirus RNA promoters suggest two binding modes with NS5 polymerase. Nat Commun. 2021;12:2530. 

36. Klein DJ, Edwards TE, Ferré-D'Amaré AR. Cocrystal structure of a class I preQ1 riboswitch reveals a pseudoknot recognizing an essential hypermodified nucleobase. Nat Struct Mol Biol. 2009;16: 343-344. 

37. Huang K, Chen X, Li C, et al. Structure-based investigation of fluorogenic pepper aptamer. Nat Chem Biol. 2021;17:1289-1295. 

38. Duss O, Michel E, Yulikov M, Schubert M, Jeschke G, Allain FHT. Structural basis of the non-coding RNA RsmZ acting as a protein sponge. Nature. 2014;509:588-592. 

39. Barton DJ, O'Donnell BJ, Flanegan JB. 5[0] cloverleaf in poliovirus RNA is a cis-acting replication element required for negative-strand synthesis. EMBO J. 2001;20:1439-1448. 

40. Miao Z, Tidu A, Eriani G, Martin F. Secondary structure of the SARSCoV-2 5[0] -UTR. RNA Biol. 2021;18:447-456. 

41. Chen S-C, Olsthoorn RCL. Group-specific structural features of the 5[0] -proximal sequences of coronavirus genomic RNAs. Virology. 2010; 401:29-41. 

42. Przytula-Mally AI, Engilberge S, Johannsen S, Olieric V, Masquida B, Sigel RKO. Anticodon-like loop-mediated dimerization in the crystal structures of HDV-like CPEB3 ribozymes. bioRxiv. 2023. doi:10. 1101/2022.09.22.508989 

43. Gottipati K, McNeme SC, Tipo J, White MA, Choi KH. Structural basis for cloverleaf RNA-initiated viral genome replication. Nucleic Acids Res. 2023;gkad618. doi:10.1093/nar/gkad618 

44. Schroeder GM, Akinyemi O, Malik J, et al. A riboswitch separated from its ribosome-binding site still regulates translation. Nucleic Acids Res. 2023;51:2464-2484. 

45. Sampedro Vallina N, McRae EKS, Geary C, Andersen ES. An RNA paranemic crossover triangle as a 3D module for cotranscriptional nanoassembly. Small. 2023;19:e2204651. 

How to cite this article: Chen K, Zhou Y, Wang S, Xiong P. RNA tertiary structure modeling with BRiQ potential in CASP15. Proteins. 2023;91(12):1771‐1778. doi:10.1002/prot. 26574 

