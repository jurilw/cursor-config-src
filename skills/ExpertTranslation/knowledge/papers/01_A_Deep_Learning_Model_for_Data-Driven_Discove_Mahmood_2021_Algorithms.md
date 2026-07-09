Data-Driven Discovery of Functional Proteins from Novel Unannotated Open Reading Frames (nuORFs) in Cancer 

## Charlotte Louise Ellison 

MRes Big Data Biology 2025 

Supervisor: Owen Rackham Word Count: 9,714 

## Summary for the Layman 

Our DNA is made up of four bases and is approximately 3 billion bases long. Together, this makes up our genome. Some of this DNA codes for genes. The reference genome is the annotation of this DNA, such as whether a gene is protein-coding. In a protein-coding gene, we expect to find an open reading frame (ORF). ORFs encode protein sequences as a series of three base codons. This sequence begins with a start codon (ATG) and ends with a stop codon (eg. TAA). Initially, protein-coding genes were found by scanning the genome to find regions where the distance from a start codon to a stop codon was longer than would be expected by chance. By chance, three bases will be consecutive and look like a start or stop codon. This makes small ORFs (≤300 bases) hard to find by scanning the genome and consequently annotated as non-coding. 

A protein sequence is made up of amino acids (AAs). Proteins, called ribosomes, assemble these AAs in a particular order to make the protein sequence. Recent advancements in technology measures activity of ribosomes at genes. This is called Ribosome profiling (Ribo-Seq). Ribo-Seq has predicted smORFs that encode a functional protein, called smORF encoded peptides (SEPs). SEPs are not included in the reference genome. 

Functional proteins are essential to most biological processes. Changes in the amount of protein or their structure can cause disease, including cancer. It is critical that the reference genome has the correct annotations of genes that can encode proteins. Identifying these are crucial to understand disease and development of treatments. This dissertation aims to explore the role of SEPs in cancer and provide evidence that SEPs are functional proteins. 

cancers. Many have structures conserved across species and are specific to a cell type. This is suggestive that these SEPs have an important function that is necessary for survival. We found a new protein encoded by the previously annotated non-coding gene SNHG11 that presents on the surface of oesophageal (OES) tumours. 

2 

This provides evidence that many of these SEPs are functional and involved in cancer. This may provide foundations for further follow-up exploration and new potential antibody targets specific to cancer types, such as the protein encoded by SNHG11. 

## Abstract 

Small open reading frames (smORFs) encode small protein sequences (≤100 amino acids (AA)) that are typically found in regions of  RNAs previously thought to have no protein-coding potential (non-coding RNA) (1-4). Recent technological advancements have shown smORF translation into proteins, named smORF encoded peptides (SEPs) (5-7). The contribution of smORFs and their encoded SEPs have been identified as key biological components (8, 9). The dysregulation of biological processes contributes to cancer (10-12). We must outline the extent of SEP dysregulation to help understand mechanisms underpinning cancer and aid our capacity to intervene. This dissertation aims to identify SEP dysregulation in cancer and provide evidence of SEPs as functional proteins. 

ENSG00000229970, ENSG00000244675, LINC01614, and LINC02154) 4-fold consistently dysregulated across multiple cancer types displaying evolutionary conservation and cell-type specificity. Immunopeptidomics presents evidence of a new N-acetylated protein nine AA in length encoded by smORF small nucleolar RNA host gene 11 (SNHG11) presented on Major Histocompatibility Complex (MHC) molecules in oesophageal cancer (OES). 

Collectively, this analysis provides evidence for the existence of biologically relevant functional SEPs that are dysregulated across cancer types. Their pan-level dysregulation and selective tumour presentation on MHC molecules lay the foundations for further investigation of their roles in cancer pathology and potential as novel immunotherapy targets. 

## Contribution to the Field 

(smORFs) that have the capacity to encode peptides (SEPs) (5-7). Their structure, function, and extent of contributions to cancer remain largely unexplored. Investigating smORF dysregulation and their capacity as functional proteins, through evolutionary conservation and cell-type specificity, provides candidates for further investigation. Uncovering novel functional proteins across cancer types may expand the possibilities for cancer treatment. Providing immunopeptidomics evidence for these dysregulated SEPs presented on the tumour cell surface may permit future studies to investigate the clinical translation of SEPs as novel immunotherapy targets. 

4 

## **Table of Contents** 

_**Summary for the Layman ..................................................................................... 2 Abstract .............................................................................................................. 3 Contribution to the Field ...................................................................................... 4 List of Abbreviations ............................................................................................ 6 Introduction ........................................................................................................ 9**_ **Nucleic Acids, Proteins, and the Genetic Code ............................................................ 9** Nucleic Acids and Proteins ............................................................................................................. 9 Central Dogma and the Genetic Code ............................................................................................ 10 **Gene Expression ....................................................................................................... 11** Transcription ............................................................................................................................... 11 Translation ................................................................................................................................. 12 Transcriptional and Translational Regulation .................................................................................... 13 Regulation in Disease ................................................................................................................... 14 **Quantification of Gene Expression ............................................................................ 15** RNA-sequencing ......................................................................................................................... 15 Ribosome Profiling ....................................................................................................................... 16 **Reannotation of the Genome ..................................................................................... 16** Identification of Small Open Reading Frames (smORFs) ................................................................... 16 Functional Roles of smORFs and SmORF Encoded Peptides (SEPs) ................................................... 17 Detection of SEPs ........................................................................................................................ 17 **Research Contributions ............................................................................................ 18** _**Aims of the Project ............................................................................................ 21 Materials & Methods ......................................................................................... 22**_ **Data Processing ....................................................................................................... 22 DiGerential Gene Expression analysis ........................................................................ 22 Protein Exploration ..................................................................................................... 23** _**Results and Discussion ..................................................................................... 25**_ **DiGerential Gene Expression Analysis Uncover Dysregulated Novel Unannotated Open Reading Frames (nuORFs) Across Cancer Types ......................................................... 28** Transcriptome-wide Analysis ..................................................................................................... 28 Novel Unannotated Open Reading Frame (nuORF) Analysis ......................................................... 32 Eight nuORFs are Dysregulated on a Pan-Cancer Level ................................................................ 37 **Novel Unannotated Open Reading Frames (nuORFs) Hold Properties of a Functional Protein ..................................................................................................................... 38** NuORF Structure Cannot be Predicted by Current Algorithms ...................................................... 38 NuORFs are Evolutionarily Conserved Across Species ................................................................. 38 NuORFs Display Cell-Type Specificity ......................................................................................... 39 **Immunopeptidomics Reveals Evidence of smORF Encoded Peptides (SEPs) ............... 43** Presentation of SNHG11-encoded SEP by Major Histocompatibility Complex (MHC) Class I Molecules ................................................................................................................................. 43 Plot Counts Reveal Potential of SEPs as Novel Targets ................................................................. 45 _**Conclusion ....................................................................................................... 47**_ 

5 

_**Future work ....................................................................................................... 48 References ....................................................................................................... 50 Appendices ...................................................................................................... 66**_ **Data availability ........................................................................................................ 66 Supplementary Figures ............................................................................................. 66** 

## List of Abbreviations 

4E-BPs – 4E-binding proteins 

A-site – Aminoacyl site 

AA – Amino acid 

ACC – Adrenocortical Carcinoma 

Akt – Serine-threonine protein kinase Akt 

APCs – Antigen presenting cells 

ATI – Alternative translation initiation 

BLAST – Protein-protein Basic Local Alignment Search Tool 

BLCA – Bladder Urothelial Carcinoma 

BRCA – Breast Invasive Carcinoma 

CESC – Cervical Squamous Cell Carcinoma and Endocervical Adenocarcinoma 

CDK – Cyclin-dependent kinase 

CDS – Protein coding sequence 

CHOL – Cholangiocarcinoma 

COAD – Colon Adenocarcinoma 

COSMIC – Catalogue of Somatic Mutations in Cancer 

DAP5 – Death-associated protein 5 

DBLC – Lymphoid Neoplasm Diause Large B-cell Lymphoma 

DE – Diaerential expression 

DEG – Diaerential gene expression 

DEGs – Diaerentially expressed genes 

DNA – Deoxyribonucleic acid 

dORFs – Downstream ORFs 

6 

DRiPs – Defective ribosomal products EC – Elongation complex 

eIFs – Eukaryotic initiation factors 

eRF – Eukaryotic release factor ESCs – Embryonic stem cells ESCA – Esophageal Carcinoma ESCC – Esophageal squamous cell carcinoma Eμ – Immunoglobulin heavy chain intronic enhancer 

FDR – False discovery rate 

FRAT – Frequently rearranged in advanced T-cell lymphomas 

GBM – Glioblastoma Multiforme 

GSK-3β – Glycogen synthase kinase-3 beta 

GWAS – Genome-Wide Association Studies 

HNSC – Head and Neck Squamous Cell Carcinoma 

IRES – Internal ribosome entry site 

KICH – Kidney Chromophobe 

LINC01614 – Long intergenic non-coding RNA 01614 

lncRNA – Long non-coding RNA 

MAGE – Melanoma-associated antigen 

Met-tRNAiMet – Initiator methionyl-transfer RNA 

MHC – Major Histocompatibility Complex 

miRNA – MicroRNA 

MRLs – MAGE-RING ligases 

ncRNA – Non-coding RNA 

NF-kB – Nuclear factor-kappa B 

nuORFs – Novel unannotated ORFs 

OES – Oesophageal cancer 

ORF – Open reading frame 

P4HB – Prolyl 4-Hydroxylase Beta Polypeptide 

P13K – Phosphoinositide 3-kinase 

PCR – Polymerase chain reaction 

Piwi – P-element-induced wimpy testis 

7 

piRNA – Piwi-interacting RNA PIC – Preinitiation complex PIP3 – Phosphatidylinositol-3,4,5-triphosphate pMHC-I – Peptide-MHC Class I complex PTMs – Post-translational modifications Ribo-Seq – Ribosome profiling RING – Really interesting gene RNA – Ribonucleic acid RNA-Seq – RNA sequencing rRNA – Ribosomal RNA 

scRNA-Seq – Single-cell RNA sequencing SEPs – SmORF-encoded peptides smORFs – Small open reading frames SNHG11 – Small nucleolar RNA host gene 11 snRNA – Small nuclear RNA 

SNPs – Single nucleotide polymorphisms T-ALL – T-cell acute lymphoblastic leukaemia TAAs – Tumour-associated antigens TAL1 – TAL BHLH Transcription Factor 1 TCGA – The Cancer Genome Atlas program TF – Transcription factor 

TMB – Tumour mutational burden TME – Tumour microenvironment TRIM – Tripartite Motif tRNA – Transfer RNA TSAs – Tumour-specific antigens UCSC – University of California, Santa Cruz Genome Browser uORFs – Upstream ORFs UPR – Unfolded protein response UTRs – Untranslated regions 

8 

## Introduction 

Exploring changes in gene expression has advanced our understanding of human disease, identified potential diagnostic biomarkers, and identified novel therapeutic targets (13-16). Gene expression is the process of using information encoded in deoxyribonucleic acid (DNA) to generate a functional molecule (17). 

Transcription and translation are the fundamental steps in gene expression. Transcription generates ribonucleic acid (RNA) from template DNA. Translation is the process in which proteins are synthesised from RNA (18). Transcription has been extensively studied, with 2,642 PubMed papers including the keywords “ _transcriptional regulation_ ” published in 2024. In contrast, only 240 papers were published in the same year including the keywords “ _translational regulation_ ”. This notable discrepancy suggests translation and its regulation in human disease is relatively unexplored. 

indirectly measuring active translation taking place in previously annotated regions of the genome (19). This has led to the discovery of small open reading frames (smORFs) within non-coding RNAs (ncRNAs). SmORFs have been predicted to encode functional proteins, termed smORF-encoded peptides (SEPs) (5-7). 

## Nucleic Acids, Proteins, and the Genetic Code 

## Nucleic Acids and Proteins 

Nucleotides are the monomers of nucleic acids composed of a 5-carbon sugar, a nitrogenous base, and a phosphate group (20). Each nucleotide consists of one of the four nitrogenous bases. The nitrogenous bases are adenine, guanine, cytosine, and thymine in DNA, or uracil in RNA (21). RNA and DNA are nucleic acids composed of a ribose and deoxyribose sugar, respectively (20). DNA is a double-stranded polynucleotide chain (21). Its biological information is encoded in the specific order of nucleotides, referred to as the nucleotide sequence (22). 

9 

the phenotype based on the gene transcribed (18). As well as information transfer, RNA plays roles in biological processes such as gene regulation and protein assembly (23-26). Proteins, generated from the genetic information stored in RNA, are long chains of amino acid (AA) residues determined based on the nucleotide sequence (22). Proteins carry out important structural, functional, and signalling processes within the cell (27-31). 

## Central Dogma and the Genetic Code 

whereby DNA is transcribed into RNA, which is then translated into proteins (32, 33). Genes consist of nucleotide sequences, where the sequence determines the order of AAs within encoded proteins (18). The nucleotide sequence of a gene is processed into messenger RNA (mRNA), which carries the information required for protein synthesis (18). 

Early experiments by Crick demonstrated that the removal of one or two nucleotides caused a loss of protein function, whereas the insertion or deletion of three nucleotides often restored function (34). These findings established that mRNA is read in sequential, non-overlapping triplets of nucleotides, known as a codon. This grouping of nucleotides into codons defines a reading frame (35). Each codon in the reading frame translates into a specific AA, with 61 codons encoding the 20 standard AAs (36). This means the genetic code is degenerate, where multiple codons can encode the same AA (34). 

Protein synthesis typically begins at the canonical start codon “AUG” nucleotide triplet, which codes for methionine (36). However, non-canonical start codons, called non-AUG codons, play an important role in regulation of cellular processing. For example, “GUG” start codon initiates translation of death-associated protein 5 (DAP5). DAP5 is a homolog of the eukaryotic initiation factor (eIF) 4G, which regulates internal ribosome entry site (IRES)-mediated cap-independent translation of mRNAs involved in cellular survival and stress (37-39). Protein synthesis terminates once the stop codons “UGA”, “UAG”, or 

10 

“UAA” are reached (36, 40). A continuous stretch of nucleotides that begin with a start codon and ends with a stop codon is called an open reading frame (ORF) (41). An ORF has potential to be translated into a protein (42). 

For ORFs that are short (≤300 base pairs), it is more likely to see random combinations of start and stop codons by chance (43). Furthermore, short ORFs have a high number of non-AUG start codons (44). This makes it diaicult to distinguish random combinations of start and stop codons from short ORFs that are translated into proteins. As a result, ORFs that are short are often indistinguishable from noise (45). Dated studies suggest this noise is a result of random chance (46, 47). It follows that previous annotations of ORFs are limited to those that are long. This means ORFs under 300 base pairs have been annotated as non-coding, unless reason to suggest otherwise. Recent discoveries have overturned this assumption by identifying ORFs that are short, named smORFs, are transcribed and translated into a functional protein (5-7). 

## Gene Expression 

Modulation of gene expression is important in biological processes, such as development, cell diaerentiation, fate, and signalling (48-51). Aberrant gene expression can contribute to disease, including cancer (52-56). Gene expression is primarily driven by transcription and translation (57). Transcription is described as the conversion of DNA to RNA, whereas translation refers to the synthesis of proteins from RNA templates (18). 

## Transcription 

Transcription is the process of copying one strand of DNA into a complementary RNA sequence by RNA polymerase (18). RNA polymerase II synthesises mRNA from protein coding genes (58, 59). Initiation of transcription requires the formation of the preinitiation complex (PIC) at the promoter region upstream of an ORF. General transcription factors bind to the TATA box, a conserved DNA element in the promoter region (58). The transcription factor (TF) IIF, together with RNA polymerase II and additional  TFs, complete assembly of the PIC (58). The mediator complex facilitates this assembly of the 

11 

PIC and enables phosphorylation of the RNA polymerase II C-terminal domain by the cyclin-dependent kinase (CDK) 7, a subunit of TFIIH (60-62). The phosphorylation of RNA polymerase II activates elongation where RNA polymerase II, the DNA template, and premRNA form the elongation complex (EC) (63). Termination occurs when RNA polymerase pauses and the EC is destabilised, releasing the RNA transcript (64). 

## Translation 

During translation, mRNA acts as a template to synthesise protein sequences (65). The protein-coding region of mRNA, known as the protein coding sequence (CDS),  specifies the order of AAs within a protein (41). The 5’ and 3’ untranslated regions (UTRs), surrounding the CDS, are traditionally thought to have no protein-coding potential (6668). 

Translation occurs in three stages: initiation, elongation, and termination. Initiation begins when the 40S ribosomal subunit forms a 43S pre-initiation complex with the initiator methionyl-transfer RNA (Met-tRNAiMet), eIF2 bound to GTP, and other eIFs (6971). The pre-initiation complex associates with the 5’ end of the mRNA transcript and scans for the start codon “AUG” (65). When “AUG” is reached, eIF-5 induces eIF-2 bound GTP hydrolysis. This allows the 60S ribosomal subunit to bind to the 40S subunit, forming the 80S initiation complex (65). Elongation of the AA sequence occurs whereby each codon in the aminoacyl site (A-site) of the 40S ribosomal subunit is paired with its complementary anticodon on transfer RNA (tRNA) (72). TRNA is a non-coding RNA (ncRNA) that delivers the correct amino acid to the ribosome by pairing its anticodon to the corresponding codon on mRNA (72). The complex moves along the mRNA to extend the amino acid sequence following the same reading frame (73). Encountering a stop codon at the A-site terminates translation. Eukaryotic release factor (eRF)-1 and eRF-3 promote dissociation of the ribosomal subunits and the polypeptide chain is released (65, 74). 

Once translated, three-dimensional folding of the polypeptide chain occurs to form the functional protein. Protein folding follows the primary, secondary, tertiary, and 

12 

quaternary structure in cases (75). Folding can occur within the ribosome exit tunnel, cotranslationally, or post-translationally (76-79). 

## Transcriptional and Translational Regulation 

Transcription and translation are tightly regulated processes to modulate RNA and protein production in response to cellular stimuli or environmental change (80, 81). Transcriptional regulation determines the rate of mRNA synthesis for a given gene (82). Translation regulation alters the amount of protein encoded by the mRNA transcript (83). 

Transcription is tightly regulated by transcriptional activators or repressors that bind to enhancers, acting to stimulate or repress transcription of the gene (84). The enhancers are distant from the promoter. DNA looping allows these TFs to interact with the PIC at the promoter and modulate transcriptional activity (85). One of the widely studied enhancers is the immunoglobulin heavy chain intronic enhancer (Eμ) which controls the transcription of immunoglobulin genes in B lymphocytes (85-87). 

Conversely, translational regulation acts at the level of protein synthesis. There is global or mRNA-specific translational control, i.e., the underlying mechanisms of translational regulation can aaect all mRNAs or a selected number of mRNAs (88). Global control includes regulation of phosphorylation or availability of initiation factors (89). Phosphorylation of eIF2⍺ controls translation initiation by restricting the levels of active Met-tRNAiMet ternary complexes (90). Alternatively, translation can be regulated globally through 4E-binding proteins (4E-BPs). 4E-BPs compete with eIF4G for the binding site on eIF4E (91). This blocks the interaction of eIF4E with eIF4G needed for 40S ribosomal recruitment during initiation of translation (92). Regulation can also be driven by RNA located in untranslated regions in the transcript, specifically by microRNA (miRNA) (93). For example, miRNA-10a acts as an enhancer at the 5’ untranslated region of mRNA that encodes ribosomal proteins (94). 

miRNAs are one of many ncRNAs that are involved in gene regulation. Another ncRNA involved in regulation are the small nuclear RNAs (snRNA), typically involved in splicing 

13 

initiation by interaction with TFIIH (95). Another example is the snRNA 7SK, which acts to inhibit CDK9/cyclin T1 kinase. RNA polymerase II cannot be phosphorylated and leads to a reduction in transcription activity (96). Other ncRNAs, including P-element-induced wimpy testis (Piwi)-interacting RNA (piRNA), have been identified as key regulators of animal development (97). Sequencing of cDNA libraries lead to discovery of a branch of ncRNAs, named long non-coding RNA (lncRNA) (98). LncRNAs are involved in transcriptional control and regulation (99, 100). Historically, ncRNAs have been considered to have no protein-coding potential (1-4). 

## Regulation in Disease 

Disruption of transcriptional regulation can lead to disease. Aberrant enhancer activity has been implicated in diabetes, developmental disorders, autoimmune diseases, and cancer (101-105). For example, dysregulation of immunoglobulin enhancers can drive overexpression of T-cell acute lymphoblastic leukaemia (T-ALL)-associated TFs such as TAL1 (106). Although there is no clinically approved drug that directly inhibits TAL1, indirect strategies have been uncovered to supress aberrant TAL1 expression (107, 108). In addition, dysregulation of translation has been implicated in disease. For example, 4EBPs are involved in cognitive processing, with its dysregulation potentially contributing to autism spectrum disorder (109, 110). In context of miRNAs, a study identified the association of misregulated miR-196-a2, miR-146a, and miR-423 in type 2 diabetes (111). 

Dysregulation of gene regulation is prominent in diseases such as cancer. For example, 4E-BPs act as tumour suppressors to inhibit cell proliferation (112). It follows that dysregulation of 4E-BPs are associated with cancer (91, 113). Furthermore, many ncRNAs are implicated in cancer progression (114, 115). For example, the downregulation of miR-101, miR-584, and miR-27b-5p are associated with ovarian cancer progression (114). Correlation of piRNA-823 with tumour stage, diaerentiation, and lymph node metastasis highlight its potential as a diagnostic biomarker in colorectal cancer (116). The lncRNA ANRIL has been linked to cancer progression by mediating the repression of INK4b-ARF-INK4a locus (117, 118). This locus encodes tumour 

14 

suppressors (119). Misregulation of the locus may lead to abnormal silencing of tumour suppressors, contributing to cancer progression (120, 121). 

This highlights the importance of utilising methods to measure the change in gene expression at a transcriptional and translational level. This allows us to understand typical and aberrant regulation mechanisms that may contribute to diseases, such as cancer. This may provide new opportunities for therapeutic intervention. RNA sequencing (RNA-Seq) is a method commonly used to study the changes in gene expression. This quantifies the change in RNA transcripts across conditions (122, 123). 

## 

## RNA-sequencing 

RNA-Seq is a high-throughput method used to measure transcript abundance by sequencing fragments of RNA molecules in a given sample and time (122, 123). This has been the preferred method in the field of transcriptomics (124, 125). The general workflow involves RNA extraction and reverse transcription to complementary DNA (cDNA), ligation of sequence adaptors to the 5’ and 3′ of the fragmented cDNA, and library amplification by polymerase chain reaction (PCR). The sequencing library generated is loaded onto a flow cell surface. Each cDNA binds to complementary DNA sequences coating the flow cell surface, called oligos. Bridge amplification occurs whereby each fragment binds to a diaerent oligo, forming a bridge. This amplifies the fragments in distinct clusters. Next-generation sequencing is performed to determine the order of nucleotides in the genome. The newly identified sequence reads are aligned to a reference genome. The aligned sequences are counted to quantify the transcript abundance as a measure of transcription of each gene (126). This can also be performed at a single-cell level (scRNA-Seq) to identify the transcriptome of each individual cell (127). 

significant change in gene expression between two conditions (128, 129). This 

15 

observed by diaerential expression analysis are due to transcriptional regulation. Only a proportion of transcripts are translated into a protein. This means RNA abundance captured in RNA-Seq does not measure protein expression and is not a reflection of translation (41, 65). 

## 

Instead, Ribo-Seq was developed to address this limitation by quantifying RNA that is actively translated into a protein at a given time (19). The change in number of ribosomeprotected mRNA fragments between conditions provide an indirect estimate of protein expression for translated genes (130). Ribo-Seq has been increasingly used for quantification of protein translation (6, 43, 131). 

This method involves isolation of mRNA molecules bound to ribosomes, immobilisation of ribosomal complexes using cycloheximide, and digestion of unprotected RNA. Extraction of the expected size range, ligation of adaptors, and removal of ribosomal RNA (rRNA) contaminants are performed. Similarly to RNA-Seq, cDNA synthesis and sequencing are performed (132). Sequence reads are aligned to the reference genome. Typically, reads have a fixed 12 nucleotide oaset from the start of the ribosome protected fragment to the codon in the ribosomal peptidyl site that is being translated (133, 134). This oaset enables single nucleotide resolution of the codon position undergoing translation (6). This provides a more accurate measurement of protein synthesis and translational regulation than RNA-Seq alone. 

## Reannotation of the Genome 

## 

In recent years, studies have used Ribo-Seq to identify translated ORFs regardless of length. This has identified ORFs that translate sequences ≤100 amino acids in length, named small open reading frames (smORFs) (6, 43, 131). Many smORFs are in ncRNA, challenging previous annotations of ncRNA to have no protein-coding potential (1-4). For 

16 

example, smORFs can be found on annotated long non-coding RNAs, named novel unannotated open reading frames (nuORFs). Moreover, smORFs can be found at the 5’ or 3’ UTR of known protein coding genes, called upstream ORFs (uORFs), or downstream ORFs (dORFs) (6). UORFs and dORFs can act to regulate the translation of the known ORF (135, 136). 

## Functional Roles of smORFs and SmORF Encoded Peptides (SEPs) 

In addition to functioning as regulators, smORFs can encode functional proteins termed SEPs. These SEPs can act to regulate inflammation and DNA repair (5, 7). Dysregulation of smORFs and their encoded SEPs can drive molecular processes underlying disease pathology (9). For example, the lncRNA LINC00998 has been shown to encode the SEP SMIM30. SMIM30 acts to promote tumorigenesis in hepatocellular carcinoma by modulating cell proliferation and migration (8). This highlights the importance of identifying dysregulated smORFs that may encode SEPs. The exploration of SEPs may reveal mechanisms that drive disease pathology and identify new therapeutic targets. 

## Detection of SEPs 

The SEPs encoded by ncORFs are often unstable and rapidly degraded (137). As a result, SEPs may be less often detected in traditional whole-proteome mass spectrometry (138). However, their instability may facilitate eaicient antigen presentation. The defective ribosomal products (DRiPs) hypothesis describes that rapidly degraded peptides may be readily available for loading onto Major Histocompatibility Complex (MHC) class I molecules for antigen presentation (139, 140). 

molecules using mass spectrometry (141). This gives peaks of mass to charge ratios that can be matched to the human proteome databases for identification of peptides presented on the cell surface (141). MHC class I molecules bind peptides 8-11 AA long, forming a peptide-MHC Class I complex (pMHC-I) with the MHC heavy and light chains (142). Human MHC genes are highly polymorphic, with each individual carrying six MHC 

17 

class I alleles, each with a preferred peptide binding motif (143-145). This creates large diversity of bound peptides for each MHC class I molecule that can be presented to the immune system (146). It has been identified that SEPs are over-represented in MHC class I immunopeptidomics datasets compared to whole proteome mass spectrometry (147). This positions SEPs as a promising target for immune-based biomarker discovery and therapeutic targeting in diseases such as cancer. 

In cancer, a major challenge for the immune system is that the tumour is derived from host cells (148). Peptides presented by MHC class I molecules by antigen presenting cells (APCs) are generated via proteolysis of intracellular proteins and recognised by CD8+ T cells (149-151). This means that peptides presented on the tumour cell surface are of the self, and do not elicit a strong immune response (152). 

antigens (TSAs). TAAs are any protein that is over-expressed in tumours (153, 154). TSAs are proteins expressed by the tumour only and may arise from mutations (154). When TSAs are presented by MHC molecules and can elicit an immune response, they are _MAGE-_ termed neoantigens (155). The first human TSA identified was MZ2-E encoded by _1_ (156). MZ2-E was selectively presented by MHC class I molecules in melanoma cell lines and tumour tissue only (156, 157). In cancers, the total number of mutations found in the DNA of cancer cells, known as the tumour mutational burden (TMB), is often low and associated with reduced MHC class I expression (158, 159). As a result, TAAs are often preferred therapeutic targets (155). Following this, mining the MHC class I immunopeptidome may provide presence of SEPs that hold the same properties of TAAs. The presentation of SEPs by MHC molecules may provide potential novel targets for immunotherapies. 

## Research Contributions 

synthesis. Dysregulation of translation is implicated in disease such as cancer, cardiovascular diseases, and Parkinson’s disease (160-162). To understand disease 

18 

translated in the genome and what proteins they may encode. 

Ribo-Seq enables nucleotide-resolution mapping of active translation of the genome at a given time (19). However, there is large variability in Ribo-Seq sequencing depth, quality, and protocols (133, 163, 164). Consequently, the number of detected smORFs varies substantially between repositories (6, 165, 166). Furthermore, many ribosome profiling protocols are performed on cell lines (165-167). This limits the extent to which current Ribo-Seq findings can be applied to human physiology. These limitations make it diaicult to understand the true extent of actively translated smORFs on the human transcriptome, and their SEPs implicated in disease. 

To overcome these challenges in Ribo-Seq data use and availability, this dissertation sought to utilise the high-confidence SmORF Atlas compiled by Chothani and colleagues (6). This study was able to recover known smORFs MYMX, MOCCI, and SEHBP in the literature (5, 168, 169). Moreover, 79% coverage of codons within Ensembl-ORFs were reported (6). Among other smORF types, 1,652 novel unannotated ORFs (nuORFs) were identified to be actively translated on lncRNAs and likely encode functional SEPs, visualised in _Figure 1_ . The SmORF Atlas further includes high-confidence uORFs and dORFs (6). 

19 

**==> picture [452 x 221] intentionally omitted <==**

_**Figure 1. Categorisation of Small Open Reading Frames (smORFs).** The transcript is depicted by the black line. The yellow box represents the smORF. The blue box represents the known protein coding Ensembl open reading frame (ORF). SmORFs can be categorised based on their location in the transcript. ORFs upstream and downstream of known protein coding Ensembl-ORFs are named uORFs and dORFs. Novel unannotated ORFs, named nuORFs, are annotated on long non-coding RNAs (lncRNAs). 5,308 uORFs, 807 nuORFs, and 1,652 dORFs were identified by Ribosome profiling (Ribo-Seq) to be actively translated in healthy primary cells and tissues (6). Higher abundance of uORFs and dORFs may result from protein coding regions being more highly and consistently expressed across tissues and cell types compared to lncRNAs. LncRNAs have lower abundance, are less annotated, and highly specific to certain tissues making nuORFs harder to detect (6)._ 

Unlike uORFs and dORFs, nuORFs typically have one ORF per transcript, visualised in ( _Figure 1_ ). Assuming the nuORF identified by Ribo-Seq is the sole protein-coding region on that transcript, RNA-Seq data can be used to explore nuORF dysregulation in disease. This would overcome challenges associated with current publicly accessible Ribo-Seq data. This assumption cannot be made for uORFs and dORFs because they have multiple ORFs per transcript, visualised in ( _Figure 1_ ). This means any change in RNA-Seq abundance cannot be determined to be a result of the main ORF versus the smORF class by looking in RNA-Seq alone. 

Cancer was the focus of this smORF exploration given the breadth of evidence of gene expression dysregulation driving pathology (91, 106, 113, 114, 120, 121). The Cancer Genome Atlas program (TCGA) is the largest publicly accessible cancer resource.  TCGA oaers an open access high quality-controlled ~20,000 primary untreated tumours with a matched normal sample from the same patient across 33 cancer types. This has been used in many studies to explore gene expression in cancer (170-173). 

20 

large scale RNA-Seq cancer datasets from TCGA, the dysregulation of these nuORFs that likely encode SEPs in cancer can be explored. This approach aims to identify SEPs implicated in cancer that have been previously overlooked in the literature (1-4). This approach may identify proteins that may contribute to mechanisms driving cancer progression and identify potential novel immunotherapy SEP targets for cancer types. 

## Aims of the Project 

(nuORFs) from the small open reading frame (smORF) atlas generated by Ribosome profiling (Ribo-Seq) (6), to re-annotate The Cancer Genome Atlas program (TCGA) RNA sequencing data for actively translated regions within non-coding RNAs. This will quantify nuORF-encoded SEP dysregulation across cancer types. Following this, the peptide sequences of dysregulated nuORFs in cancer types will be searched for in immunopeptidomics datasets to provide evidence of SEPs that are presented by MHC molecules on the tumour cell surface.  This may identify new SEPs encoded by noncoding regions that may be implicated across cancers.  Collectively, these findings may provide a basis for investigating the contribution of smORFs and SEPs to cancer progression, and the clinical translation of SEP candidates as immunotherapy targets. 

21 

## Materials & Methods 

## Data Processing 

Data acquired was generated by the Cancer Genome Atlas Program (TCGA) Research Network: https://www.cancer.gov/tcga. TCGA RNA sequencing (RNA-Seq) data for Adrenocortical Carcinoma (ACC), Lymphoid Neoplasm Diause Large B-cell Lymphoma (DBLC), Bladder Urothelial Carcinoma (BLCA), Breast Invasive Carcinoma (BRCA), Cervical Squamous Cell Carcinoma and Endocervical Adenocarcinoma (CESC), Esophageal Carcinoma (ESCA), Cholangiocarcinoma (CHOL), Colon Adenocarcinoma (COAD), Glioblastoma Multiforme (GBM), Head and Neck Squamous Cell Carcinoma (HNSC), and Kidney Chromophobe (KICH) were considered for this study. Datasets with more than three available matched control samples were included in the study to ensure a minimum for diaerential gene expression analysis. Based on this criterion, ACC and DBLC were omitted. 

reference of the known high-confidence novel unannotated open reading frames (nuORFs) present in the human genome (6). This study performed Ribosome profiling (Ribo-Seq) of six human primary cell types and five human tissues (6). 

## Di@erential Gene Expression analysis 

All analyses were conducted in R (version 4.4.1) (174). Diaerential gene expression analysis was first performed on BLCA, BRCA, CESC, ESCA, CHOL, COAD, ESCA, GBM, HNSC, and KICH TCGA RNA-Seq datasets using DESeq2 (175). Filtering criteria was applied based on three parameters: removal of variants, matched to smORFs derived from the smORF atlas, include only smORFs in long non-coding RNAs (lncRNAs). Multiple gene variants were removed keeping only the gene variant with the lowest p- value. Volcano plot visualisation of diaerentially expressed genes and nuORFs were performed using ggplot2 (package version 3.5.2) (176). Plot counts of the diaerentially expressed nuORFs were visualised using DESeq2 (package version 1.44.0) (175). 

22 

## Protein Exploration 

Protein-protein Basic Local Alignment Search Tool (BLAST) was performed on the predicted nuORF-encoded peptide sequences generated from Ribo-Seq (6). Blasts were performed against standard databases Swiss-prot and non-redundant protein sequences using default parameters. Identification of conserved functional domains and structural similarities was performed using interPro (177), and AlphaFold (178). IUPred2A (179), NetSurfP-3.0 (180), and Chai discovery (181), were used to predict the structures of the predicted nuORF-encoded peptide sequences. 

peptides was determined using smorfpro.ddnetbio.com (accession date: 29/07/2025). The integrated HNSC dataset (182), was acquired from CELLxGENE (183). Single cell RNA-sequencing (scRNA-Seq) was used to determine cell type specificity of nuORF expression. ScRNA-Seq was performed using Seurat (version 5.1.0) (184). 

Immunopeptidomics data for oesophageal cancer (OES) was generated using OrbiTrap mass spectrometry. Data processing was performed using PEAKS Studio (version 2.0). Raw data was subject to _de novo_ sequencing. Generated peaks were searched against a concatenated FASTA file of nuORFs significantly dysregulated (padj < 0.05) in ESCA and the human reference proteome (UniProtKB/TrEMBL) (accession date: 15/07/2025) (185). Search parameters include methionine oxidation as a variable modification, and carbamidomethylation and acetylation as fixed modifications. Up to two variable modifications per peptide were allowed. Peptide matches to 1% false discovery rate (FDR) were considered. 

23 

**==> picture [452 x 498] intentionally omitted <==**

_DiSerential gene expression was performed on nine cancer types based upon data generated by the Cancer Genome Atlas Program (TCGA) Research Network: https://www.cancer.gov/tcga. Cancer types include Bladder Urothelial Carcinoma (BLCA), Breast Invasive Carcinoma (BRCA), Cervical Squamous Cell Carcinoma and Endocervical Adenocarcinoma (CESC), Esophageal Carcinoma (ESCA), Cholangiocarcinoma (CHOL), Colon Adenocarcinoma (COAD), Glioblastoma Multiforme (GBM), Head and Neck Squamous Cell Carcinoma (HNSC), and Kidney Chromophobe (KICH). SmORFs from the SmORF Atlas were downloaded, (6). Filtered diSerentially expressed genes kept only diSerentially expressed smORFs within long non-coding RNAs (lncRNAs), named novel unannotated open reading frames (nuORFs). Immunopeptidomics data were searched against all diSerentially expressed nuORFs. A threshold of 4-fold consistent dysregulation in six or more cancers was applied to diSerentially expressed nuORFs. Single Cell RNA sequencing (sc-RNA-Seq) analysis was performed on HNSC for evidence of LINC01614 cell type specificity based upon previous literature (182). Created with BioRender.com._ 

24 

## Results and Discussion 

Emerging literature has uncovered small open reading frames (smORFs) within noncoding regions using Ribosome profiling (Ribo-Seq) methods (6, 165, 166, 186-188). SmORFs have been shown to have important roles in inflammatory regulation and DNA repair (5-7). Their dysregulation has been implicated in cancer (8, 105, 117, 118, 189). SmORFs have been found to encode functional peptides, named smORF encoded peptides (SEPs) (6). 

Eaorts have been made to develop smORF repositories but largely vary in numbers of smORFs identified (6, 165, 166). This is likely a result of non-standardised Ribo-Seq methodology, producing data that varies in sequencing depth and quality (133, 163, 164). Consequently, the extent of smORF dysregulation and their resulting SEPs that may contribute to diseases like cancer are unknown. 

To address this, RNA-Seq data sourced from The Cancer Genome Atlas Program (TCGA) was used to identify dysregulation of smORFs within long non-coding RNAs (lncRNAs), named novel unannotated open reading frames (nuORFs). The nuORF list was utilised from a high-confidence SmORF Atlas generated in a previous study (6). By leveraging TCGA and the SmORF Atlas, this dissertation aims to oaer new insight into SEPs that may contribute to cancer progression. This may provide novel proteins for further investigation and potential candidates for antibody targets. 

Using TCGA, nine cancers (Bladder Urothelial Carcinoma (BLCA), Breast Invasive Carcinoma (BRCA), Cervical Squamous Cell Carcinoma and Endocervical Adenocarcinoma (CESC), Esophageal Carcinoma (ESCA), Cholangiocarcinoma (CHOL), Colon Adenocarcinoma (COAD), Glioblastoma Multiforme (GBM), Head and Neck Squamous Cell Carcinoma (HNSC), and Kidney Chromophobe (KICH)) that met the threshold for diaerential gene expression were analysed. Diaerentially expressed genes were filtered for the 1,798 nuORFs from the high-confidence smORF Atlas (6). A list of 535 dysregulated nuORFs were subset for those significantly dysregulated in one or more cancer types. Of these, 293 nuORFs were consistently dysregulated (padj < 0.05) in a 

25 

direction in four or more cancer types. Further exploration reveals eight of these smORFs are 4-fold consistently dysregulated in a direction in six or more cancer types. These were investigated further. 

To evaluate the ability of the pan-cancer dysregulated smORFs to encode proteins, smORFs were searched for evolutionary conservation of the peptide sequence across species, their cell type specificity, and ability to form structures. This showed evidence of the named nuORF, LINC01614, likely to encode a functional protein with specificity to fibroblasts. To find robust evidence for SEPs involved in cancer, all dysregulated nuORFs specific to ESCA were searched against oesophageal cancer (OES) immunopeptidomics data. This identified a new SEP, encoded by SNHG11 (ENSG00000174365), likely presented by MHC class I molecules on the OES tumour surface. Together, this data shows that nuORF- encoded SEPs are dysregulated across cancer types and are likely functional. These SEPs are likely involved in cancer progression and, in cases, presented on the tumour cell surface. This provides a foundation for future investigation of the clinical translation of SEPs as immunotherapy targets, and their involvement in cancer pathology. 

It is important to note limitations of using RNA-Seq data to infer changes in translation of nuORFs. This dissertation assumes that, because a nuORF transcript contains only a single annotated open reading frame (ORF), the dysregulation of the encoded SEP can be reflected in RNA-Seq data. This is to avoid challenges associated with Ribo-Seq. However, the presence of the singular ORF on the transcript does not exclude other mechanisms that may synthesise proteins. For example, out-of-frame alternative translation initiation (ATI) can occur in eukaryotes. ATI allows specific initiation codons located in diaerent reading frames to initiate translation and synthesis of a protein (190). This is used to increase the coding potential of a given transcript. Consequently, any nuORF-encoded SEP predicted in Ribo-Seq cannot always be directly inferred from RNASeq data. Any dysregulation observed at the RNA-Seq level does not always reflect the change in protein expression of the particular nuORF. This must be considered when interpreting findings from RNA-Seq analyses in the context of nuORF dysregulation. 

26 

of the predicted SEPs. As of June 2025, UniProt release, there are 718 PTMs reported by UniProt (http://www.uniprot.org/docs/ptmlist.txt). PTMs have been shown to modulate a protein structure, stability, and function contributing to cancer pathology (191, 192). To fully understand the cancer dynamics and the possible contributions of these predicted SEPs in the context of cancer, their post-translational modifications must be explored. 

disproportionate number of control and tumour samples. Tumour samples are readily available due to routine biopsies, resulting in a greater number of tumour samples compared to controls when performing diaerential gene expression analysis. While DESeq2 considers sampling bias between conditions, skewed results may occur. Nevertheless, any dysregulation of nuORFs predicted to encode SEPs in cancer remains valuable for further investigation. These findings ultimately contribute to the current limited understanding of nuORF protein-coding capabilities and their potential implications in cancer biology. 

27 

Di@erential Gene Expression Analysis Uncover Dysregulated Novel Unannotated Open Reading Frames (nuORFs) Across Cancer Types 

Transcriptome-wide Analysis 

**==> picture [452 x 340] intentionally omitted <==**

_**Figure 3. Volcano Plot of Genes DiHerentially Expressed in Breast Invasive Carcinoma (BRCA).** X axis shows the Log2 fold change. Y axis shows the -Log10(Padj). The top 15 (highest -Log10(Padj) significant (padj < 0.05) DiSerentially expressed genes (DEGs) are labelled. Blue represents downregulated DEGs (log2 fold change < 0), and red represents upregulated DEGs (log2 fold change > 0) expression in BRCA compared to matched normal samples. Grey dashed line represents significance threshold (padj < 0.05, absolute value of log2 fold change > 1). Plotted using R (version 4.4.1) (174). Based upon data generated by the Cancer Genome Atlas Program (TCGA) Research Network: https://www.cancer.gov/tcga._ 

28 

**==> picture [452 x 339] intentionally omitted <==**

_**Figure 4. Volcano Plot of Genes DiHerentially Expressed in Esophageal Carcinoma (ESCA).** X axis shows the Log2 fold change. Y axis shows the -Log10(Padj). The top 15 (highest -Log10(Padj) significant (padj < 0.05) DiSerentially expressed genes (DEGs) are labelled. Blue represents downregulated DEGs (log2 fold change < 0), and red represents upregulated DEGs (log2 fold change > 0) expression in ESCA compared to matched normal samples. Grey dashed line represents significance threshold (padj < 0.05, absolute value of log2 fold change > 1). Plotted using R (version 4.4.1) (174). Based upon data generated by the Cancer Genome Atlas Program (TCGA) Research Network: https://www.cancer.gov/tcga._ 

29 

|TCGA Cancer Type|Upregulated DEGs<br>(padj < 0.05, absolute value<br>of log2 fold change > 1)|Downregulated DEGs<br>(padj < 0.05, absolute value<br>of log2 fold change > 1)|
|---|---|---|
|BRCA,_Figure 3_|8,187|4,096|
|ESCA,_Figure 4_|4,271|3,483|
|BLCA,_Figure S1_|6,019|3,483|
|CESC,_Figure S2_|3,893|2,325|
|CHOL,_Figure S3_|6,739|4,420|
|COAD,_Figure S4_|11,168|4,145|
|GBM,_Figure S5_|6,990|6,018|
|HNSC,_Figure S6_|6,716|3,927|
|KICH,_Figure S7_|5,880|7,338|



_**(DEGs) Across Cancer Types.** 0.05 significance level (padj < 0.05).  Upregulated and downregulated DEGs at absolute value of log2 fold change > 1. Based upon data generated by the Cancer Genome Atlas Program (TCGA) Research Network: https://www.cancer.gov/tcga. Cancer types include Bladder Urothelial Carcinoma (BLCA), Breast Invasive Carcinoma (BRCA), Cervical Squamous Cell Carcinoma and Endocervical Adenocarcinoma (CESC), Esophageal Carcinoma (ESCA), Cholangiocarcinoma (CHOL), Colon Adenocarcinoma (COAD), Glioblastoma Multiforme (GBM), Head and Neck Squamous Cell Carcinoma (HNSC), and Kidney Chromophobe (KICH)._ 

protein-coding genes, using TCGA data of the nine cancer types. The top 15 significantly upregulated and downregulated diaerentially expressed genes (DEGs) were labelled in each volcano plot. In BRCA, 8,187 upregulated and 4,096 downregulated DEGs were identified (padj < 0.05, absolute value of log2 fold change > 1) ( _Figure 3_ ). ESCA showed 4,271 upregulated and 3,483 downregulated DEGs ( _Figure 4_ ). A comprehensive list showing the number of DEGs (padj < 0.05, absolute value of log2 fold change > 1) across the nine cancers is presented in _Table 1_ . 

Initial analysis recovered several genes previously reported in the literature to be involved in cancer progression, validating the robustness of our approach. In BRCA ( _Figure 3_ ), COL10A1, CST1, and IBSP were significantly upregulated. COL10A1 promotes tumour progression by regulating Prolyl 4-Hydroxylase Beta Polypeptide (P4HB), which drives cell 

30 

proliferation, migration, and invasion (193). CST1 also enhances BRCA cell proliferation (194). IBSP facilitates metastasis via tumour cell adhesion to the bone tissue (195). 

upregulated across multiple cancers. Notably, the melanoma-associated antigen (MAGE) gene family was enriched in ESCA ( _Figure 4),_ and BRCA _(Figure 3)_ , as well as HNSC ( _Figure S6_ ), COAD ( _Figure S4_ ), and CESC ( _Figure S2_ ). Type I MAGE genes, including MAGE-A, MAGE-B, and MAGE-C are known cancer-testis antigens with established roles in tumourigenesis (196). Our findings align with previous studies reporting  MAGE-A overexpression in ESCA ( _Figure 4_ ), HNSC ( _Figure S6_ ), and BRCA ( _Figure 3_ ) (197-199). Specifically, MAGE-A4 shows high expression in esophageal squamous cell carcinoma (ESCC) tissues, consistent with our ESCA results ( _Figure 4_ ) (200, 201). Moreover, MAGEA3 showed upregulation in BRCA ( _Figure 3_ ), CESC ( _Figure S2_ ), and COAD ( _Figure S4_ Over-expression of MAGE-A3 has been demonstrated to enhance tumour cell proliferation in thyroid cancer xenograft models (202). 

Mechanistically, MAGE proteins assemble with E3 RING ubiquitin ligases to form MAGEreally interesting gene (RING) ligases (MRLs), which regulate protein ubiquitination and degradation (203). Among these are the Tripartite Motif (TRIM) protein family (204). Significant upregulation of MAGE-A2 and MAGE-A3 was observed across several cancer types ( _Figures 3, 4, S2, S4, and S6_ ). These proteins interact with TRIM28 and bind to MDM2, leading to repression of p53 expression and activity (203, 205). p53 functions as a tumour suppressor controlling cell cycle arrest, DNA repair, and apoptosis (206, 207). The disruption of p53 contributes to cancer development (208, 209). 

31 

Novel Unannotated Open Reading Frame (nuORF) Analysis 

**==> picture [452 x 362] intentionally omitted <==**

_**Figure 5. Volcano Plot of DiHerentially Expressed Novel Unannotated Open Reading Frames in Breast Invasive Carcinoma (BRCA).** X axis shows the Log2 fold change. Y axis shows the -Log10(Padj). The top 15 (highest -Log10(Padj) significant (padj < 0.05) DiSerentially expressed genes (DEGs) are labelled. Blue represents downregulated DEGs (log2 fold change < 0), and red represents upregulated DEGs (log2 fold change > 0) expression in BRCA compared to matched normal samples. Grey dashed line represents significance threshold (padj < 0.05, absolute value of log2 fold change > 1). Plotted using R (version 4.4.1) (174). Based upon data generated by the Cancer Genome Atlas Program (TCGA) Research Network: https://www.cancer.gov/tcga._ 

32 

**==> picture [452 x 339] intentionally omitted <==**

_**Figure 6. Volcano Plot of DiHerentially Expressed Novel Unannotated Open Reading Frames in Esophageal Carcinoma (ESCA).** X axis shows the Log2 fold change. Y axis shows the -Log10(Padj). The top 15 (highest -Log10(Padj) significant (padj < 0.05) DiSerentially expressed genes (DEGs) are labelled. Blue represents downregulated DEGs (log2 fold change < 0), and red represents upregulated DEGs (log2 fold change > 0) expression in BRCA compared to matched normal samples. Grey dashed line represents significance threshold (padj < 0.05, absolute value of log2 fold change > 1). Plotted using R (version 4.4.1) (174). Based upon data generated by the Cancer Genome Atlas Program (TCGA) Research Network: https://www.cancer.gov/tcga._ 

33 

**==> picture [452 x 255] intentionally omitted <==**

_**Consistently Dysregulated Across Number of Cancer Types. [A]** showing the number of significant diSerentially expressed nuORFs (padj < 0.05) consistently dysregulated in a direction (y axis) in each number of cancer types (x axis). 535 nuORFs were significantly dysregulated (padj < 0.05) in a direction in one or more cancer types. 535 nuORFs were significantly dysregulated (padj < 0.05) in a direction in one or more cancer types, 531 in two or more, 493 in three or more, 415 in four or more, 308 in five or more, 202 in six or more, 91 in seven or more, 34 in eight or more, and 5 all nine cancer types._ _**[B]** displaying a heatmap visualisation of significant DE nuORFs (padj < 0.05) consistently 4-fold dysregulated in a direction in 6 or more cancer types. NuORFs represented as gene symbols where available. Legend represents the gradient of fold change for each nuORF, showing nuORFs upregulated (red) and downregulated (blue) for each cancer type. Cancer types include Bladder Urothelial Carcinoma (BLCA), Breast Invasive Carcinoma (BRCA), Cervical Squamous Cell Carcinoma and Endocervical Adenocarcinoma (CESC), Esophageal Carcinoma (ESCA), Cholangiocarcinoma (CHOL), Colon Adenocarcinoma (COAD), Glioblastoma Multiforme (GBM), Head and Neck Squamous Cell Carcinoma (HNSC), and Kidney Chromophobe (KICH). Based upon data generated by the Cancer Genome Atlas Program (TCGA) Research Network: https://www.cancer.gov/tcga._ 

34 

|**Cancer Type**|**Number of DEGs (padj <**<br>**0.05)**|**Number of Di>erentially**<br>**Expressed NuORFs (padj**<br>**< 0.05)**|
|---|---|---|
|BLCA|14,952|329|
|BRCA|29,025|535|
|CESC|6,695|142|
|ESCA|11,667|254|
|CHOL|14,416|321|
|COAD|25,876|457|
|GBM|15,832|279|
|HNSC|21,216|420|
|KICH|21,585|448|



_**Table 2. Tabular Summary of DiHerentially Expressed Genes (DEGs) for Each Cancer Type.** DEGs to 95% significance level. DEGs filtered for high-confidence novel unannotated open reading frames (nuORFs), generated from the SmORF Atlas (6). Based upon data generated by the Cancer Genome Atlas Program (TCGA) Research Network: https://www.cancer.gov/tcga. Cancer types include Bladder Urothelial Carcinoma (BLCA), Breast Invasive Carcinoma (BRCA), Cervical Squamous Cell Carcinoma and Endocervical Adenocarcinoma (CESC), Esophageal Carcinoma (ESCA), Cholangiocarcinoma (CHOL), Colon Adenocarcinoma (COAD), Glioblastoma Multiforme (GBM), Head and Neck Squamous Cell Carcinoma (HNSC), and Kidney Chromophobe (KICH)._ 

Following the initial transcriptome-wide diaerential gene expression analysis, the same methodology was applied to only nuORFs, smORFs located on long non-coding RNAs (lncRNAs). Several nuORFs displayed similar expression patterns in volcano plots to known cancer-associated genes. This suggests the nuORFs likely share similar functional characteristics and play an important role in cancer progression. To investigate this, DEGs were filtered to include the nuORFs reported in the SmORF Atlas (6). Using this approach, 535 dysregulated nuORFs were identified in BRCA ( _Figures 5_ ) and 254 in ESCA ( _Figure 6_ ). 1.84% of DEGs in BRCA, and 2.18% in ESCA are predicted to encode proteins (6) ( _Table 2_ ). 

Long intergenic non-coding RNA 01614 (LINC01614) nuORF was seen to be highly upregulated in BRCA ( _Figure 5_ ), and ESCA ( _Figure 6_ ). As of September 2025, LINC01614 

35 

remains annotated as non-protein-coding (210). However, Ribo-Seq evidence suggests that LINC01614 likely encodes a smORF-encoded peptide (SEP) (6). 

LINC01614 over-expression has been widely reported across multiple cancer types, including lung cancer, BRCA, and glioma (211-214). Functional studies demonstrate that LINC01614 knockdown suppresses proliferation and migration in ESCA, although its molecular mechanisms remain unclear (215). Validating the existence of the overexpressed LINC01614-encoded SEP in ESCA, seen in _Figure 6_ , may reveal a novel mechanism driving tumour proliferation and migration. 

_LINC01614 Contributes to the Collagen-Associated Tumour Microenvironment_ 

Recent literature describes the association of LINC01614 with several cancer-associated responses and pathways including the collagen-associated process (216). This correlates with the high expression of COL10A1 observed in BRCA, visualised in _Figure 3_ . Collagen is a major component of the tumour microenvironment (TME) and supports cancer progression (217). Further studies relate LINC01614 expression to tumourinfiltrating immune cells, including macrophages, neutrophils, and CD4+ memory T cells (216). This raises the question of whether the predicted SEP encoded by LINC01614 contributes to the immunosuppressive TME. 

_LINC01614 is Involved in the P13K-Akt Signalling Pathway_ 

LINC01614 expression has been linked to the P13K-Akt signalling pathway, where catalysis of phosphatidylinositol-3,4,5-triphosphate (PIP3) by phosphoinositide 3-kinase (P13K) activates serine-threonine protein kinase Akt (Akt) to promote cell survival, proliferation, and growth (215, 216, 218). Dysregulation of P13K-Akt signalling is a large contributor to tumourigenesis (219-221). Consistent with this, high LINC01614 expression correlates with poor survival outcomes in cancers (216). It is plausible that the LINC01614-encoded SEP could have a functional role in modulating this pathway and contribute to cancer progression, highlighting the importance of further investigation of the SEP. 

36 

_LINC01614 is Involved in WNT/β-catenin Signalling Pathway_ 

In pancreatic cancer, LINC01614 knockdowns reduced Wnt and β-catenin protein levels (222). This suggests LINC01614 regulates the WNT/β-catenin signalling pathway. Using RNA pulldown/co-immunoprecipitation, LINC01614 was shown to prevent the interaction of glycogen synthase kinase-3 beta (GSK-3β) with AXIN1, resulting in β- catenin stabilisation and enhanced cell migration and invasion (223). However, it is unclear whether this eaect arises from the RNA scaaold or the protein encoded by the nuORF identified in Ribo-Seq (6). Future studies using peptide-specific antibodies in pulldown assays will be essential to confirm the role of the predicted LINC01614-encoded SEP. Similar mechanisms have been described for frequently rearranged in advanced T- cell lymphomas (FRAT)/GBP proteins, resulting in β-catenin accumulation and activation of genes that promote tumour progression (224). Given that the dysregulation of the WNT/β-catenin signalling pathway is consistent across cancer types (225-229), nuORFs were next examined on a pan-cancer level to provide further insight. This allowed prioritisation of candidates likely to encode proteins for further investigation. 

## Eight nuORFs are Dysregulated on a Pan-Cancer Level 

When visualising diaerentially expressed nuORFs across cancer types, eight highconfidence nuORFs, previously annotated as non-coding, were 4-fold significantly (padj < 0.05) dysregulated in a direction across six or more cancer types ( _Figure 7_ ). This includes downregulation (log2 fold change < 0) of ADAMTS9-AS2, LINC02884, and LOC101926956, and upregulation (log2 fold change > 0) of LINC02321, ENSG00000229970, ENSG00000244675, LINC01614, and LINC02154 ( _Figure 7B_ ). Notably, LINC01614 shows significant over-expression across BLCA, BRCA, COAD, ESCA, GBM, and HNSC ( _Figure 7B_ ), and is one of the most significant upregulated nuORFs in BRCA and ESCA ( _Figures 5 and 6, respectively)_ . Ribo-Seq evidence shows that all eight of these pan-cancer dysregulated nuORFs encode SEPs (6). It is essential to provide evidence for the ability of these nuORFs to encode functional proteins. These may interact with the proteome to induce tumour progression on a pan-cancer level. 

37 

## Novel Unannotated Open Reading Frames (nuORFs) Hold Properties of a Functional Protein 

## NuORF Structure Cannot be Predicted by Current Algorithms 

_Figure 7_ ), their evolutionary conservation, cell-type specificity, and structure was investigated to assess their potential as functional proteins. These analyses aimed to prioritise candidate nuORFs likely to have biological relevance for guiding future studies. 

To explore potential of SEPs as functional proteins, the nuORF encoded peptide sequences predicted by Ribo-Seq (6), were analysed using InterPro (177), and AlphaFold (178). Results did not yield any conserved functional domains or structural similarities. Similarly, sequence-based predictions using IUPred2A (179), NetSurfP-3.0 (180), and Chai discovery (181) did not yield any structures. 

This outcome was expected due to the short nature of nuORFs encoded proteins. The minimum amino acid (AA) sequence length of SEPs are two (6). This falls below the minimum threshold for structure prediction algorithms. For example, AlphaFold requires a minimum of 16 AA, while IUPred2A requires 30 AA sequence (230, 231). As a result, the absence does not reject biological functionality and instead identifies the current limitations of modelling SEPs due to their length. 

## NuORFs are Evolutionarily Conserved Across Species 

To assess the potential of SEPs holding functions of biological importance, the evolutionary conservation of nuORFs dysregulated at a pan-cancer level was analysed using Protein-protein Basic Local Alignment Search Tool (BLAST). No results were yielded. Instead, analyses using smorfpro.ddnetbio.com was performed. This uses Clustral Omega for multiple sequence alignment and evolutionary distance calculations (232). 

38 

Several nuORFs demonstrated high conservation across chimpanzee, including ADAMTS9-AS2 (98.36%), ENSG00000229970 (93.94%), ENSG00000244675 (85.71%), LINC01614 (98.31%), LINC02321 (100%), and LINC02154 (100%). In contrast, other nuORFs exhibited lower conservation more distantly related species, such as LINC02884 ( 30.30% in rat, and 16.22% in mouse) and ENSG00000244675 (14.29% in rat). In addition to their strong conservation across chimpanzee, with LINC01614 displaying 34.15% conservation in mouse, and LOC101926956 displaying 16.67% conservation in rat and 50% in mouse. 

Protein functional sites are typically more conserved than non-functional regions (233236). It is possible that their conservation across closely related species to humans results from purifying selection (237). This selects against deleterious mutations in this region that would otherwise disrupt its function by changing the proteins stability and shape (235, 238, 239). The observed high conservation of nuORFs such as ADAMTS9AS2, ENSG00000229970, ENSG00000244675, LINC01614, LINC02321, and LINC02154 strongly suggests that the SEP sequences preserved across species are likely functional and hold biological importance (237).  For example, cytochrome c is highly conserved due to its essential role in the electron transport chain and apoptosis (240, 241). The evolutionary conservation of these eight dysregulated nuORFs supports the hypothesis that they encode functional SEPs that may be implicated in cancer progression. 

## 

rely on unique transcriptional and translational profiles to carry out its specific function (242). To investigate this property in nuORFs dysregulated at a pan-cancer level ( _Figure 7_ ), cell-type specific translation was assessed using smorfpro.ddnetbio.com. This tool integrates publicly available RNA-Seq and Ribo-Seq datasets. 

This revealed that LINC01614, ENSG00000244675, and LINC02154 exhibited Ribo-seq expression specificity in fibroblasts. LINC02321 showed Ribo-seq expression specific to embryonic stem cells (ESCs), while ADAMTS9-AS2 was specific to the kidney. In contrast, 

39 

available data for LOC101926956, LINC02884, and ENSG00000229970 did not indicate clear specificity to a cell type. 

These results, combined with evolutionary conservation insight, are suggestive that the predicted proteins encoded by LINC01614, ENSG00000244675, LINC02154, LINC02321, ADAMTS9-AS2, ENSG00000244675, LINC01614, and LINC02321 have important cell-type specific functions (242). Cell-type specificity is a characteristic of proteins that are functional, supporting the likelihood that the SEPs identified in Ribo-Seq have biologically meaningful roles. 

processes that could drive tumour progression across multiple cancers ( _Figure 7_ ). For example, LINC02321 exhibits ESC-specific expression. ESCs rely on epigenetic changes such as histone modifications and DNA methylation for diaerentiation (243). Aberrant epigenetic alterations can give rise to cancer stem cells (191). They can also lead to the misregulation of genes and proteins involved in signalling pathways, contributing to tumourigenesis (244). Based on these findings, it is plausible that LINC02321 and its encoded SEP are likely misregulated in ESCs and may play a role in the pathogenesis of multiple cancer types ( _Figure 7_ ). 

LINC02154 suggests their potential roles in cancer-associated fibroblasts (CAFs) (182). LncRNAs, such as microRNA (miR)-500a-5p and miR-181d-5p have been found to enhance tumour growth via CAF-derived exosomes in BRCA (245, 246). In a similar way, LINC01614 packaged in CAF-derived exosomes has been seen to promote glutamine uptake via activation of the nuclear factor-kappa B (NF-kB) signalling pathway to promote tumour growth (247). 

nuORFs may contribute to the mechanism of CAFs. The dysregulation of these nuORFs and their putative SEPs remain largely overlooked in the literature, warranting further investigation. 

40 

_Single Cell RNA-Sequencing (scRNA-Seq) Analysis_ 

**==> picture [447 x 452] intentionally omitted <==**

_**Figure 8. UMAP Clustering of Cell Types from integrated Head and Neck Squamous Cell Carcinoma (HNSC) Single Cell RNA-Sequencing (scRNA-Seq) Dataset.  [A]** Displays 15 clusters coloured by cell type._ _**[B]** Displays expression of LINC01614 in the integrated HNSC dataset (182). Gradient of blue depicts the expression level of LINC01614 within cell type clusters, circled in red._ 

greater detail, single-cell RNA sequencing (scRNA-Seq) analysis was performed using an integrated HNSC dataset (182), and processed the data with Seurat (version 5.1.0) (184). 

41 

Unlike RNA-Seq, which measures the overall gene expression of cells within a sample, scRNA-Seq quantifies gene expression at a single-cell resolution, enabling identification of individual cell populations in which a given nuORF is dysregulated. Cell types are annotated based on established gene biomarkers associated with each cell type most highly variable within each cluster, visualised in _Figure 8A_ . Clustering analysis confirmed that LINC01614 expression is selectively enriched within a subtype of fibroblasts ( _Figure 8B_ ). This is likely clustering of CAFs within fibroblasts, specifically inflammatory CAFs (182). 

It is important to highlight lncRNAs are often highly selectively expressed and under tight transcriptional control (249). This could explain why LINC01614 is detected in a small subset of cells within the fibroblast cluster.  Regardless, _Figure 8B_ shows the selective expression of LINC01614 within a subclass of fibroblasts. This supports previous literature relating LINC01614 to CAFs and validates our earlier cell-type specificity analysis using smorfpro.ddnetbio.com. 

These results raise a question of whether LINC01614 expression is upregulated in existing CAF populations, or whether CAFs characterised by high expression of LINC01614 only exist in disease contexts. Given the role of CAFs in the TME and promoting tumourigenesis (250), the specificity of LINC01614 and its encoded SEP highlights a potential link between their dysregulation and cancer progression driven by CAFs. 

Together, the consistent dysregulation of these eight nuORFs across multiple cancer types, their conservation, cell-type specificity, and Ribo-Seq translation evidence (6), strongly support their functional relevance and emphasises the need for experimental validation. 

42 

## Immunopeptidomics Reveals Evidence of smORF Encoded Peptides (SEPs) 

To investigate whether dysregulated novel unannotated open reading frames (nuORFs) encode smORF encoded peptides (SEPs) presented in cancer, all nuORFs significantly upregulated (padj < 0.05, log2 fold change > 0) in Esophageal Carcinoma (ESCA) were searched against oesophageal cancer (OES) immunopeptidomics data. During the search, methionine oxidation was included as a variable modification to account for spontaneous oxidation events that commonly occur during sample preparation (251). Carbamidomethylation of cysteine residues and N-terminal acetylation were set as fixed modifications. Carbamidomethylation prevents cysteine residues from becoming oxidised and subsequent disulfide bond formation, therefore stabilising the peptide structure and improving identification accuracy (252). Up to two variable modifications per peptide were allowed to ensure inclusion of natural occurring modifications while maintaining confidence in identification of peptides. Peptide matches to 1% false discovery rate (FDR) were considered. This identified a high-confidence nine amino acid (AA) length SEP (-10lgP = 33.79, FDR = 0.1), encoded by small nucleolar RNA host gene 11 (SNHG11) (ENSG00000174365). The SNHG11-encoded SEP exhibited N-terminal acetylation. Although current annotations classify SNHG11 as non-coding (253), the detection of the translated protein in immunopeptidomics data suggests SNHG11 encoded a protein. 

Presentation of SNHG11-encoded SEP by Major Histocompatibility Complex (MHC) Class I Molecules 

Major Histocompatibility Complex (MHC) class I molecules predominantly present intracellular peptides ranging from 8-10 amino acids (AAs) in length (150). The identification of a nine AA SNHG11-encoded SEP is consistent with canonical MHC class I presentation, suggesting that this peptide is processed and presented on the tumour cell surface in OES. 

43 

Furthermore, SNHG11-encoded SEP displayed N-terminal acetylation. N-terminal acetylation is one of the most common post-translational modifications (PTMs) of eukaryotic proteins (254-256), occurring in 80 % of the human proteome (257). N- terminal acetylation influences protein stability, protein-protein interactions, and can generate acetylated proteins that are preferentially presented by MHC class I (258, 259). These findings support the existence and function of the over-expression SNHG11encoded SEP in ESCA, implicating its potential role in tumour cell surface associated processes in OES. 

The over-expression of SNHG11 has been previously associated with lung and gastric cancer progression through activation of the WNT/β-catenin signalling pathway (260, 261). Wnt proteins are located on the cell surface (262). The SNHG11-encoded SEP presented by MHC molecules may potentially interact with the components of this pathway in cancer.  Future studies may investigate the contribution of the protein encoded by SNHG11 in this signalling network to influence the stability of β-catenin or activity of GSK-3β. This provides a basis to explore the mechanistic insights into how SNHG11 may contribute to tumourigenesis. 

Further research of SNHG11 shows is located on chromosome 20: 38,446,34338,450,943 (263). The Genome-Wide Association Studies (GWAS) Catalog currently reports no single nucleotide polymorphisms (SNPs) associated with cancer at this locus (264). SNHG11 is not listed in the Catalogue of Somatic Mutations in Cancer (COSMIC) (265). This shows the role of SNHG11 in cancer remains unclear. 

The University of California, Santa Cruz Genome Browser (UCSC) shows SNHG11 locus hosts the small nucleolar RNAs SNORA71E and SNORA60 (266), consistent with its annotation as a snRNA host gene. The detection of the translated, post-translationally modified SEP encoded by SNHG11 strongly suggests its function as a snoRNA host and a source of functional proteins. 

Currently, role of the SNHG11-encoded SEP in cancer is unknown. The integration of findings regarding its dysregulation, Ribo-Seq predictions, and direct 

44 

immunopeptidomics evidence highlights SNGH11 as a novel candidate for future experimental validation. 

The presentation of SNHG11 SEP on MHC molecules observed in immunopeptidomics leads to investigation of whether this could be a tumour-associated antigen (TAA). TAAs are proteins that are preferentially expressed on tumour cells and are potential targets for immunotherapy (267). To avoid oa-target immune responses, a TAA must be selectively expressed in tumours and lowly expressed in normal tissue (155). 

Plot Counts Reveal Potential of SEPs as Novel Targets 

**==> picture [450 x 326] intentionally omitted <==**

_**Figure 9. Plot Count Visualisation of SNHG11 Expression in Normal and Esophageal Carcinoma (ESCA) Tumour Samples.** X axis represented the normalised counts, and y axis as the normal and tumour samples. Data sourced from the Cancer Genome Atlas Program (TCGA) Research Network: https://www.cancer.gov/tcga. Generated using DESeq2 (package version 1.44.0) (175)._ 

To investigate whether SNHG11 shows tumour-selective expression, plot counts were generated to compare its expression in tumour and matched normal samples across 

45 

cancer types. In ESCA, SNHG11 was selectively over-expressed in tumour samples in comparison to matched normal samples, seen in _Figure 9_ . Similar tumour-specific overexpression patterns were observed for significantly upregulated pan-cancer novel unannotated open reading frames (nuORFs) (padj < 0.05, log2 fold change > 0), including LINC02321 ( _Figure S8_ ), ENSG00000229970 ( _Figure S9_ ), ENSG00000244675 ( _Figure S10_ LINC01614 ( _Figure S11_ ), and LINC02154 ( _Figure S12_ ). The strong, consistent dysregulation in the tumour samples across multiple cancers suggest that the genes may present pan-cancer tumour-associated antigen (TAA) candidates. 

them favourable immunotherapy targets (153, 154, 268). Some TAAs are highly conserved across various cancer types (155, 269). This supports the consideration of the pancancer nuORFs, including LINC02321, ENSG00000229970, ENSG00000244675, LINC01614, and LINC02154, as TAAs. 

peptide (SEP) presented on MHC molecules SNHG11 highlights an unexplored coding potential for SNGH11 and suggests an overlooked role in oesophageal (OES) cancer pathology. These results, combined with the over-expression of multiple nuORFs across cancers, indicate that SEPs predicted by Ribosome profiling (Ribo-Seq) are likely to include functional proteins that may contribute to tumourigenesis. 

It is necessary to further understand the roles and functions of these SEPs and determine how their dysregulation may contribute to cancer progression. A deeper understanding of the extent of proteins involved in key biological processes is crucial for uncovering their impact on tumourigenesis. The identification and characterisation of these SEPs may uncover novel mechanisms driving cancer development and therapeutic targets, such as those for immunotherapies. 

46 

## Conclusion 

reading frames (nuORFs) from the small open reading frame (smORF) atlas and The Cancer Genome Atlas program (TCGA) RNA sequencing data to identify actively translated nuORFs that are dysregulated across Bladder Urothelial Carcinoma (BLCA), Breast Invasive Carcinoma (BRCA), Cervical Squamous Cell Carcinoma and Endocervical Adenocarcinoma (CESC), Esophageal Carcinoma (ESCA), Cholangiocarcinoma (CHOL), Colon Adenocarcinoma (COAD), Glioblastoma Multiforme (GBM), Head and Neck Squamous Cell Carcinoma (HNSC), and Kidney Chromophobe (KICH). Candidate nuORFs of significance were explored for evidence of functionality and presentation on Major Histocompatibility Complex (MHC) molecules. This aimed to establish a basis for future investigations into the functional roles of these proteins in cancer. 

Diaerential gene expression analysis recovered DEGs known in the literature to promote cancer pathology, including Type I MAGE genes, COL10A1, CST1, and IBSP. Filtering for only diaerentially expressed nuORFs identified candidates, including LINC01614, that displayed similar patterns of dysregulation to these known DEGs suggestive of their potential involvement in cancer progression. Notably, six nuORFs ADAMTS9-AS2, ENSG00000229970, ENSG00000244675, LINC01614, LINC02321, and LINC02154 nuORFs were found 4-fold consistently dysregulated across six out of nine cancer types (padj < 0.05) and exhibited both evolutionary conservation and cell-type specific translation.  These findings provide strong evidence that these nuORFs likely encode SEPs that have an important function. Furthermore, immunopeptidomics mining identified a novel MHC presented protein encoded by SNHG11 and, alongside the pancancer nuORFs, displayed selective expression to tumour samples. 

This dissertation provides compelling evidence that nuORFs represent an overlooked source of functional proteins that may contribute to cancer development and progression. The discovery of the SNHG11-encoded protein highlights the potential of identifying novel tumour-associated antigens (TAAs). This investigation of small open 

47 

reading frame (smORF)-encoded peptides (SEPs) open avenues for follow up investigation into their functional roles, contribution in cancer pathology, and development of novel pan-cancer immunotherapy targets. 

## Future work 

This study relied exclusively on The Cancer Genome Atlas program (TCGA) RNA sequencing (RNA-Seq) data. This limited the ability to directly confirm active translation of novel unannotated open reading frames (nuORFs). Future research should incorporate Ribosome-profiling (Ribo-Seq) data to distinguish whether dysregulation originates from the nuORF, the main open reading frame (ORF), or the upstream and downstream ORFs (uORFs and dORFs, respectively). Integrating paired RNA-Seq and Ribo-Seq analyses would enable a more accurate understanding of which ORFs drive cancer-associated protein expression changes. Performance of integrated analyses on a single cancer type, for example BRCA, across bulk RNA-Seq, Ribo-Seq, single cell RNA-sequencing (scRNA) and immunopeptidomics datasets would provide robust, cancer-specific evidence confirming that predicted SEPs are actively translated and presented on the tumour cell surface. Further investigation could employ spatial transcriptomics and immunopeptidomics to map nuORF- encoded SEP expression to specific tumour types and test whether these present on specific niches in the tumour microenvironment. 

Follow up studies should aim to mine larger immunopeptidomics datasets across cancer types to increase the likelihood of small open reading frame (smORF)-encoded peptide (SEP) detection. Tumours with a low tumour mutational burden (TMB) often exhibit reduced MHC class I expression (159), explaining why only SNHG11-encoded SEP was detected in the current immunopeptidomics data. The larger scope may detect presence of SEPs for further exploration as immunotherapy targets. 

their roles in cancer. Co-immunoprecipitation studies could be performed to investigate the protein-protein interactions involving the SNHG11- encoded SEP to help understand 

48 

the involvement in molecular pathways, such as the WNT/β-catenin signalling pathway. Future work may include investigation of the antigenicity, toxicity, and SNGH11-encoded protein’s ability to be modified (270). Confirmation that resistance will not develop using methods such as peptide–MHC stability assays will aid the clinical translation of SEP identification (271). 

regulation in cancer and the oncogenic capacity of their encoded SEPs. However, lowly dysregulated nuORFs may still be of importance. Their encoded SEPs may misfold and have an impact on cancer pathology (272-275). The unfolded protein response (UPR) is constitutively activated in cancers to support tumourigenesis (276, 277). This highlights the importance of future studies comprehensively exploring the role of all SEPs in cancer, and how their structure, function, and expression levels may become compromised across cancer types. This will aid the understanding of mechanisms underpinning cancer and uncover novel biomarkers and therapeutic targets across cancer types. 

49 

## References 

1. Mattick JS, Makunin IV. Non-coding RNA. Human Molecular Genetics. 2006;15(suppl_1):R17-R29. 

2. Eddy SR. Non-coding RNA genes and the modern RNA world. Nat Rev Genet. 2001;2(12):919-29. 

3. provides evidence that large noncoding RNAs do not encode proteins. Cell. 2013;154(1):240-51. 

4. Good DJ. Non-Coding RNAs in Human Health and Diseases. Genes (Basel). 2023;14(7). 

5. Lee CQE, Kerouanton B, Chothani S, Zhang S, Chen Y, Mantri CK, et al. Coding and non-coding roles of MOCCI (C15ORF48) coordinate to regulate host inflammation and immunity. Nature Communications. 2021;12(1):2130. 

6. Chothani SP, Adami E, Widjaja AA, Langley SR, Viswanathan S, Pua CJ, et al. A high-resolution map of human RNA translation. Molecular Cell. 2022;82(15):288599.e8. 

7. Slavoa SA, Heo J, Budnik BA, Hanakahi LA, Saghatelian A. A Human Short Open Reading Frame (sORF)-encoded Polypeptide That Stimulates DNA End Joining *. Journal of Biological Chemistry. 2014;289(16):10950-7. 

8. Pang Y, Liu Z, Han H, Wang B, Li W, Mao C, Liu S. Peptide SMIM30 promotes HCC development by inducing SRC/YES1 membrane anchoring and MAPK pathway activation. Journal of Hepatology. 2020;73(5):1155-69. 

9. Lee Tong I, Young Richard A. Transcriptional Regulation and Its Misregulation in Disease. Cell. 2013;152(6):1237-51. 

10. Sever R, Brugge JS. Signal transduction in cancer. Cold Spring Harb Perspect Med. 2015;5(4). 

11. Damiescu R, Eaerth T, Dawood M. Dysregulation of diaerent modes of programmed cell death by epigenetic modifications and their role in cancer. Cancer Letters. 2024;584:216623. 

12. Jia W, Yuan J, Li S, Cheng B. The role of dysregulated mRNA translation machinery in cancer pathogenesis and therapeutic value of ribosome-inactivating proteins. Biochimica et Biophysica Acta (BBA) - Reviews on Cancer. 2023;1878(6):189018. 

13. expressed in Alzheimer’s disease and construction of a hub gene-based diagnostic model. Scientific Reports. 2023;13(1):6817. 

14. Dang X, Teng Z, Yang Y, Li W, Liu J, Hui L, et al. Gene-level analysis reveals the genetic aetiology and therapeutic targets of schizophrenia. Nature Human Behaviour. 2025;9(3):609-24. 

15. Pei S, Liu J, Wang Z, Fan Y, Meng S, Huang X, et al. Genetic analysis of diagnostic and therapeutic potential for ferroptosis in postoperative sepsis. International Immunopharmacology. 2025;147:114042. 

16. Hei C, Li X, Wang R, Peng J, Liu P, Dong X, et al. Machine learning analysis of gene expression profiles of pyroptosis-related diaerentially expressed genes in ischemic stroke revealed potential targets for drug repurposing. Scientific Reports. 2025;15(1):7035. 

50 

17. National Center for Biotechnology Information. Gene Expression 2017 [Available from: https://www.ncbi.nlm.nih.gov/probe/docs/applexpression/. 

18. Alberts B, Johnson A, Lewis J, Raa M, Roberts K, Walter P. From DNA to RNA. Molecular Biology of the Cell. 4th ed. New York: Garland Science; 2002. 

19. Ingolia NT, Ghaemmaghami S, Newman JRS, Weissman JS. Genome-Wide Analysis in Vivo of Translation with Nucleotide Resolution Using Ribosome Profiling. Science. 2009;324(5924):218-23. 

20. Minchin S, Lodge J. Understanding biochemistry: structure and function of nucleic acids. Essays Biochem. 2019;63(4):433-56. 

21. Watson JD, Crick FHC. Molecular Structure of Nucleic Acids: A Structure for Deoxyribose Nucleic Acid. Nature. 1953;171(4356):737-8. 

22. Alberts B, Johnson A, Lewis J, Raa M, Roberts K, Walter P. The Structure and Function of DNA.  Molecular Biology of the Cell. 4th ed. New York: Garland Science; 2002. 

23. Statello L, Guo C-J, Chen L-L, Huarte M. Gene regulation by long non-coding RNAs and its biological functions. Nature Reviews Molecular Cell Biology. 2021;22(2):96-118. 

24. Kaikkonen MU, Lam MT, Glass CK. Non-coding RNAs as regulators of gene expression and epigenetics. Cardiovasc Res. 2011;90(3):430-40. 

25. Chen K, Wang X, Wei B, Sun R, Wu C, Yang H-j. LncRNA SNHG6 promotes glycolysis reprogramming in hepatocellular carcinoma by stabilizing the BOP1 protein. Animal Cells and Systems. 2022;26(6):369-79. 

26. Poltronieri P. Regulatory RNAs: role as scaaolds assembling protein complexes and their epigenetic deregulation. Explor Target Antitumor Ther. 2024;5(4):841-76. 

27. Shoulders MD, Raines RT. Collagen structure and stability. Annu Rev Biochem. 2009;78:929-58. 

28. Agarwal PK. Enzymes: An integrated view of structure, dynamics and function. Microb Cell Fact. 2006;5:2. 

29. Chavan T, Maduke M, Swartz K. Protein ligands for studying ion channel proteins. J Gen Physiol. 2017;149(4):407-11. 

30. Transduction and Targeted Therapy. 2017;2(1):17023. 

31. Harris SL, Levine AJ. The p53 pathway: positive and negative feedback loops. Oncogene. 2005;24(17):2899-908. 

32. Crick FH. On protein synthesis. Symp Soc Exp Biol. 1958;12:138-63. 

33. Crick F. Central dogma of molecular biology. Nature. 1970;227(5258):561-3. 34. Crick FH, Barnett L, Brenner S, Watts-Tobin RJ. General nature of the genetic code for proteins. Nature. 1961;192:1227-32. 

35. Clark DP, Pazdernik NJ. Chapter 13 - Protein Synthesis. In: Clark DP, Pazdernik NJ, editors. Molecular Biology (Second Edition). Boston: Academic Press; 2013. p. 369416. 

36. Ray PD, Fry RC. Chapter 2 - The Cell: The Fundamental Unit in Systems Biology. In: Fry RC, editor. Systems Biology in Toxicology and Environmental Health. Boston: Academic Press; 2015. p. 11-42. 

37. Liberman N, Gandin V, Svitkin YV, David M, Virgili G, Jaramillo M, et al. DAP5 associates with eIF2β and eIF4AI to promote Internal Ribosome Entry Site driven translation. Nucleic Acids Research. 2015;43(7):3764-75. 

51 

38. Marash L, Liberman N, Henis-Korenblit S, Sivan G, Reem E, Elroy-Stein O, Kimchi A. DAP5 Promotes Cap-Independent Translation of Bcl-2 and CDK1 to Facilitate Cell Survival during Mitosis. Molecular Cell. 2008;30(4):447-59. 

39. Lewis SM, Cerquozzi S, Graber TE, Ungureanu NH, Andrews M, Holcik M. The eIF4G homolog DAP5/p97 supports the translation of select mRNAs during endoplasmic reticulum stress. Nucleic Acids Research. 2007;36(1):168-78. 

40. Clark DP, Pazdernik NJ, McGehee MR. Chapter 26 - Mutations and Repair. In: Clark DP, Pazdernik NJ, McGehee MR, editors. Molecular Biology (Third Edition): Academic Cell; 2019. p. 832-79. 

41. 2025 [updated 14 August 2025. Available from: https://www.uniprot.org/help/cds_protein_defnition. 42. Clark DP, Pazdernik NJ, McGehee MR. Chapter 11 - Transcription of Genes. In: Clark DP, Pazdernik NJ, McGehee MR, editors. Molecular Biology (Third Edition): Academic Cell; 2019. p. 332-61. 

43. Leong AZ-X, Lee PY, Mohtar MA, Syafruddin SE, Pung Y-F, Low TY. Short open reading frames (sORFs) and microproteins: an update on their identification and validation measures. Journal of Biomedical Science. 2022;29(1):19. 

44. Cao X, Slavoa SA. Non-AUG start codons: Expanding and regulating the small and alternative ORFeome. Experimental Cell Research. 2020;391(1):111973. 

45. Jain N, Richter F, Adzhubei I, Sharp AJ, Gelb BD. Small open reading frames: a comparative genetics approach to validation. BMC Genomics. 2023;24(1):226. 

46. Basrai MA, Hieter P, Boeke JD. Small open reading frames: beautiful needles in the haystack. Genome Res. 1997;7(8):768-71. 

47. Ochman H. Distinguishing the ORFs from the ELFs: short bacterial genes and the annotation of genomes. Trends Genet. 2002;18(7):335-7. 

48. Kalmar T, Lim C, Hayward P, Muñoz-Descalzo S, Nichols J, Garcia-Ojalvo J, Martinez Arias A. Regulated fluctuations in nanog expression mediate cell fate decisions in embryonic stem cells. PLoS Biol. 2009;7(7):e1000149. 

49. Boller S, Grosschedl R. The regulatory network of B-cell diaerentiation: a focused view of early B-cell factor 1 function. Immunol Rev. 2014;261(1):102-15. 

50. Zhou B, Lin W, Long Y, Yang Y, Zhang H, Wu K, Chu Q. Notch signaling pathway: architecture, disease, and therapeutics. Signal Transduction and Targeted Therapy. 2022;7(1):95. 

51. Jeong Y, El-Jaick K, Roessler E, Muenke M, Epstein DJ. A functional screen for sonic hedgehog regulatory elements across a 1 Mb interval identifies long-range ventral forebrain enhancers. Development. 2006;133(4):761-72. 

52. Wetmore C. Sonic hedgehog in normal and neoplastic proliferation: insight gained from human tumors and animal models. Curr Opin Genet Dev. 2003;13(1):34-42. 53. Gongal PA, French CR, Waskiewicz AJ. Aberrant forebrain signaling during early development underlies the generation of holoprosencephaly and coloboma. Biochimica et Biophysica Acta (BBA) - Molecular Basis of Disease. 2011;1812(3):390401. 

54. Gu D, Schlotman KE, Xie J. Deciphering the role of hedgehog signaling in pancreatic cancer. The Journal of Biomedical Research. 2016;30(5):353-60. 

55. Aster JC, Pear WS, Blacklow SC. The Varied Roles of Notch in Cancer. Annu Rev Pathol. 2017;12:245-75. 

52 

56. Rodrigo JP, Villaronga MÁ, Menéndez ST, Hermida-Prado F, Quer M, Vilaseca I, et al. A Novel Role For Nanog As An Early Cancer Risk Marker In Patients With Laryngeal Precancerous Lesions. Scientific Reports. 2017;7(1):11110. 

57. Ramírez-Clavijo S, Montoya-Ortíz G. Gene expression and regulation. In: JM A, Y S, A R-V, editors. Autoimmunity: From Bench to Bedside. Bogota (Colombia): El Rosario University Press; 2013. 

58. Cooper GM. Eukaryotic RNA Polymerases and General Transcription Factors. The Cell: A Molecular Approach. 2nd ed. Sunderland, MA: Sinauer Associates; 2000. 59. Kornberg RD. The molecular basis of eukaryotic transcription. Proceedings of the National Academy of Sciences. 2007;104(32):12955-61. 

60. Maalouf CA, Alberti A, Soutourina J. Mediator complex in transcription regulation and DNA repair: Relevance for human diseases. DNA Repair. 2024;141:103714. 

61. Mayer A, Lidschreiber M, Siebert M, Leike K, Söding J, Cramer P. Uniform transitions of the general RNA polymerase II transcription complex. Nature Structural & Molecular Biology. 2010;17(10):1272-8. 

62. Glover-Cutter K, Larochelle S, Erickson B, Zhang C, Shokat K, Fisher RP, Bentley DL. TFIIH-Associated Cdk7 Kinase Functions in Phosphorylation of C-Terminal Domain Ser7 Residues, Promoter-Proximal Pausing, and Termination by RNA Polymerase II. Molecular and Cellular Biology. 2009;29(20):5455-64. 

63. Xie J, Libri D, Porrua O. Mechanisms of eukaryotic transcription termination at a glance. Journal of Cell Science. 2023;136(1). 

64. Porrua O, Boudvillain M, Libri D. Transcription Termination: Variations on Common Themes. Trends in Genetics. 2016;32(8):508-22. 

65. Cooper GM. Translation of mRNA.  The Cell: A Molecular Approach. 2nd ed. Sunderland, MA: Sinauer Associates; 2000. 

66. Wieder N, D'Souza EN, Martin-Geary AC, Lassen FH, Talbot-Martin J, Fernandes M, et al. Diaerences in 5'untranslated regions highlight the importance of translational regulation of dosage sensitive genes. Genome Biol. 2024;25(1):111. 

67. Barrett LW, Fletcher S, Wilton SD. Regulation of eukaryotic gene expression by the untranslated gene regions and other non-coding elements. Cell Mol Life Sci. 2012;69(21):3613-34. 

68. Spurna Z, Capkova P, Srovnal J, Duchoslavova J, Punova L, Aleksijevic D, Vrtel R. Clinical impact of variants in non-coding regions of SHOX – Current knowledge. Gene. 2022;818:146238. 

69. Alberini CM, Klann E. Chapter 5 - Regulation of Neuronal Gene Expression and Protein Synthesis. In: Byrne JH, Heidelberger R, Waxham MN, editors. From Molecules to Networks (Third Edition). Boston: Academic Press; 2014. p. 149-74. 

70. Hashem Y, des Georges A, Dhote V, Langlois R, Liao HY, Grassucci RA, et al. Structure of the mammalian ribosomal 43S preinitiation complex bound to the scanning factor DHX29. Cell. 2013;153(5):1108-19. 

71. Pisareva VP, Pisarev AV. eIF5 and eIF5B together stimulate 48S initiation complex formation during ribosomal scanning. Nucleic Acids Research. 2014;42(19):12052-69. 72. Suzuki T. The expanding world of tRNA modifications and their disease relevance. Nat Rev Mol Cell Biol. 2021;22(6):375-92. 

73. Alberts B, Johnson A, Lewis J, Raa M, Roberts K, Walter P. From RNA to Protein. Molecular Biology of the Cell. 4th ed. New York: Garland Science; 2002. 

53 

74. regulation of pluripotency in human stem cells. Cell Research. 2014;24(2):143-60. 75. Rehman I, Botelho S. Biochemistry, Tertiary Protein Structure.  StatPearls [Internet]. Treasure Island, FL: StatPearls Publishing; 2025. 

76. Nilsson Ola B, Hedman R, Marino J, Wickles S, Bischoa L, Johansson M, et al. Cotranslational Protein Folding inside the Ribosome Exit Tunnel. Cell Reports. 2015;12(10):1533-40. 

77. Samatova E, Komar AA, Rodnina MV. How the ribosome shapes cotranslational protein folding. Current Opinion in Structural Biology. 2024;84:102740. 

78. of Codon Translation Rates on Cotranslational Protein Folding. Accounts of Chemical Research. 2014;47(5):1536-44. 

79. Ellgaard L, McCaul N, Chatsisvili A, Braakman I. Co- and Post-Translational Protein Folding in the ER. Traaic. 2016;17(6):615-38. 

80. Leung AK, Sharp PA. MicroRNA functions in stress responses. Mol Cell. 2010;40(2):205-15. 

81. Li B, Zeis P, Zhang Y, Alekseenko A, Fürst E, Sanchez YP, et al. Diaerential regulation of mRNA stability modulates transcriptional memory and facilitates environmental adaptation. Nat Commun. 2023;14(1):910. 

82. Marguerat S, Lawler K, Brazma A, Bähler J. Contributions of transcription and mRNA decay to gene expression dynamics of fission yeast in response to oxidative stress. RNA Biol. 2014;11(6):702-14. 

83. Doroudgar S, Hofmann C, Boileau E, Malone B, Riechert E, Gorska AA, et al. Monitoring Cell-Type-Specific Gene Expression Using Ribosome Profiling In Vivo During Cardiac Hemodynamic Stress. Circ Res. 2019;125(4):431-48. 

84. Gilbert SF. Diaerential Gene Transcription.  Developmental Biology. 6th ed. Sunderland, MA: Sinauer Associates; 2000. 

85. Clark DP, Pazdernik NJ, McGehee MR. Chapter 17 - Regulation of Transcription in Eukaryotes. In: Clark DP, Pazdernik NJ, McGehee MR, editors. Molecular Biology (Third Edition): Academic Cell; 2019. p. 560-80. 

86. located downstream of the joining region in immunoglobulin heavy chain genes. Cell. 1983;33(3):729-40. 

87. Pinaud E, Marquet M, Fiancette R, Péron S, Vincent-Fabert C, Denizot Y, Cogné M. Chapter 2 - The IgH Locus 3′ Regulatory Region: Pulling the Strings from Behind. In: Alt FW, Austen KF, Honj T, Melchers F, Uhr JW, Unanue ER, editors. Advances in Immunology. 110: Academic Press; 2011. p. 27-70. 

88. Lackner DH, Bähler J. Translational control of gene expression from transcripts to transcriptomes. Int Rev Cell Mol Biol. 2008;271:199-251. 

89. Gebauer F, Hentze MW. Molecular mechanisms of translational control. Nature Reviews Molecular Cell Biology. 2004;5(10):827-35. 

90. Jennings MD, Kershaw CJ, Adomavicius T, Pavitt GD. Fail-safe control of translation initiation by dissociation of eIF2α phosphorylated ternary complexes. eLife. 2017;6:e24542. 

91. Martineau Y, Azar R, Bousquet C, Pyronnet S. Anti-oncogenic potential of the eIF4E-binding proteins. Oncogene. 2013;32(6):671-7. 

54 

92. Richter JD, Sonenberg N. Regulation of cap-dependent translation by eIF4E inhibitory proteins. Nature. 2005;433(7025):477-80. 

93. Wilczynska A, Bushell M. The complexity of miRNA-mediated repression. Cell Death & Diaerentiation. 2015;22(1):22-33. 

94. Ørom UA, Nielsen FC, Lund AH. MicroRNA-10a binds the 5'UTR of ribosomal protein mRNAs and enhances their translation. Mol Cell. 2008;30(4):460-71. 

95. Kwek KY, Murphy S, Furger A, Thomas B, O'Gorman W, Kimura H, et al. U1 snRNA associates with TFIIH and regulates transcriptional initiation. Nat Struct Biol. 2002;9(11):800-5. 

96. Yang Z, Zhu Q, Luo K, Zhou Q. The 7SK small nuclear RNA inhibits the CDK9/cyclin T1 kinase to control transcription. Nature. 2001;414(6861):317-22. 

97. Stefani G, Slack FJ. Small non-coding RNAs in animal development. Nat Rev Mol Cell Biol. 2008;9(3):219-30. 

98. Okazaki Y, Furuno M, Kasukawa T, Adachi J, Bono H, Kondo S, et al. Analysis of the mouse transcriptome based on functional annotation of 60,770 full-length cDNAs. Nature. 2002;420(6915):563-73. 

99. Guttman M, Amit I, Garber M, French C, Lin MF, Feldser D, et al. Chromatin signature reveals over a thousand highly conserved large non-coding RNAs in mammals. Nature. 2009;458(7235):223-7. 

100. Wilusz JE, Sunwoo H, Spector DL. Long noncoding RNAs: functional surprises from the RNA world. Genes Dev. 2009;23(13):1494-504. 

101. Maestro MA, Cardalda C, Boj SF, Luco RF, Servitja JM, Ferrer J. Distinct Roles of HNF1 Β , HNF1 α , and HNF4 α in Regulating Pancreas Development, Β -Cell Function and Growth. In: Scharfmann R, Shield JPH, editors. Development of the Pancreas and Neonatal Diabetes: 1st ESPE Advanced Seminar in Developmental Endocrinology, Paris, May 2007. 12: S.Karger AG; 2007. p. 0. 

102. Sozańska N, Krupnik V, Greb-Markiewicz B, Ożyhar A, Tarczewska A. An attempt to explain what intrinsically disordered TCF4 does in its spare time when PTHS-related mutations prevent it from doing its job. Cell Commun Signal. 2025;23(1):258. 

103. Aaltonen J, Björses P, Perheentupa J, Horelli–Kuitunen N, Palotie A, Peltonen L, et al. An autoimmune disease, APECED, caused by mutations in a novel gene featuring two PHD-type zinc-finger domains. Nature Genetics. 1997;17(4):399-403. 

104. Horn S, Figl A, Rachakonda PS, Fischer C, Sucker A, Gast A, et al. _TERT_ Promoter Mutations in Familial and Sporadic Melanoma. Science. 2013;339(6122):959-61. 105. Lubbe SJ, Pittman AM, Olver B, Lloyd A, Vijayakrishnan J, Naranjo S, et al. The 14q22.2 colorectal cancer variant rs4444235 shows cis-acting regulation of BMP4. Oncogene. 2012;31(33):3777-84. 

106. Noura M, Matsuo H, Yasuda T, Tsuzuki S, Kiyoi H, Hayakawa F. Suppression of super-enhancer-driven TAL1 expression by KLF4 in T-cell acute lymphoblastic leukemia. Oncogene. 2024;43(6):447-56. 

107. Noura M, Yasuda T, Tsuzuki S, Matsuo H, Kiyoi H, Hayakawa F. Suppression of Super-Enhancer-Driven TAL1 Expression By KLF4 in T-Cell Acute Lymphoblastic Leukemia. Blood. 2023;142:1405. 

108. Lim FQ, Chan AS, Yokomori R, Huang XZ, Theardy MS, Yeoh AEJ, et al. Targeting dual oncogenic machineries driven by TAL1 and PI3K-AKT pathways in T-cell acute lymphoblastic leukemia. Haematologica. 2023;108(2):367-81. 

55 

109. Gkogkas CG, Khoutorsky A, Ran I, Rampakakis E, Nevarko T, Weatherill DB, et al. Autism-related deficits via dysregulated eIF4E-dependent translational control. Nature. 2013;493(7432):371-7. 

110. Banko JL, Poulin F, Hou L, DeMaria CT, Sonenberg N, Klann E. The translation repressor 4E-BP2 is critical for eIF4F complex formation, synaptic plasticity, and memory in the hippocampus. J Neurosci. 2005;25(42):9581-90. 

111. Khan MS, Rahman B, Haq TU, Jalil F, Khan BM, Maodaa SN, et al. Deciphering the Variants Located in the MIR196A2, MIR146A, and MIR423 with Type-2 Diabetes Mellitus in Pakistani Population. Genes. 2021;12(5):664. 

112. Petroulakis E, Parsyan A, Dowling RJO, LeBacquer O, Martineau Y, Bidinosti M, et al. p53-Dependent Translational Control of Senescence and Transformation via 4E-BPs. Cancer Cell. 2009;16(5):439-46. 

113. Boussemart L, Malka-Mahieu H, Girault I, Allard D, Hemmingsson O, Tomasic G, et al. eIF4F is a nexus of resistance to anti-BRAF and anti-MEK cancer therapies. Nature. 2014;513(7516):105-9. 

114. Davies M, Davey MG, Miller N. The Potential of MicroRNAs as Clinical Biomarkers to Aid Ovarian Cancer Diagnosis and Treatment. Genes. 2022;13(11):2054. 

115. Setlai BP, Hull R, Reis RM, Agbor C, Ambele MA, Mulaudzi TV, Dlamini Z. MicroRNA Interrelated Epithelial Mesenchymal Transition (EMT) in Glioblastoma. Genes. 2022;13(2):244. 

116. Sabbah NA, Abdalla WM, Mawla WA, AbdAlMonem N, Gharib AF, Abdul-Saboor A, et al. piRNA-823 Is a Unique Potential Diagnostic Non-Invasive Biomarker in Colorectal Cancer Patients. Genes (Basel). 2021;12(4). 

117. Aguilo F, Zhou M-M, Walsh MJ. Long Noncoding RNA, Polycomb, and the Ghosts Haunting INK4b-ARF-INK4a Expression. Cancer Research. 2011;71(16):5365-9. 

118. Popov N, Gil J. Epigenetic regulation of the INK4b-ARF-INK4a locus. Epigenetics. 2010;5(8):685-90. 

119. Gil J, Peters G. Regulation of the INK4b-ARF-INK4a tumour suppressor locus: all for one or one for all. Nat Rev Mol Cell Biol. 2006;7(9):667-77. 120. Kotake Y, Nakagawa T, Kitagawa K, Suzuki S, Liu N, Kitagawa M, Xiong Y. Long non-coding RNA ANRIL is required for the PRC2 recruitment to and silencing of p15INK4B tumor suppressor gene. Oncogene. 2011;30(16):1956-62. 

121. Yap KL, Li S, Muñoz-Cabello AM, Raguz S, Zeng L, Mujtaba S, et al. Molecular Interplay of the Noncoding RNA _ANRIL_ and Methylated Histone H3 Lysine 27 by Polycomb CBX7 in Transcriptional Silencing of _INK4a_ . Molecular Cell. 2010;38(5):66274. 

122. Nagalakshmi U, Wang Z, Waern K, Shou C, Raha D, Gerstein M, Snyder M. The transcriptional landscape of the yeast genome defined by RNA sequencing. Science. 2008;320(5881):1344-9. 123. Shendure J, Ji H. Next-generation DNA sequencing. Nat Biotechnol. 2008;26(10):1135-45. 

124. Wang Z, Gerstein M, Snyder M. RNA-Seq: a revolutionary tool for transcriptomics. Nat Rev Genet. 2009;10(1):57-63. 

125. Roy NC, Altermann E, Park ZA, McNabb WC. A comparison of analog and NextGeneration transcriptomic tools for mammalian studies. Briefings in Functional Genomics. 2011;10(3):135-50. 

56 

126. Finotello F, Di Camillo B. Measuring diaerential gene expression with RNA-seq: challenges and strategies for data analysis. Brief Funct Genomics. 2015;14(2):130-42. 127. Tang F, Barbacioru C, Wang Y, Nordman E, Lee C, Xu N, et al. mRNA-Seq wholetranscriptome analysis of a single cell. Nat Methods. 2009;6(5):377-82. 128. Abdolahi F, Shahraki A, Sheervalilou R, Mortazavi SS. Identification of diaerentially expressed genes associated with the pathogenesis of gastric cancer by bioinformatics analysis. BMC Medical Genomics. 2023;16(1):311. 

129. Jokelainen O, Rintala TJ, Fortino V, Pasonen-Seppänen S, Sironen R, Nykopp TK. Diaerential expression analysis identifies a prognostically significant extracellular matrix–enriched gene signature in hyaluronan-positive clear cell renal cell carcinoma. Scientific Reports. 2024;14(1):10626. 

130. Blevins WR, Tavella T, Moro SG, Blasco-Moreno B, Closa-Mosquera A, Díez J, et al. Extensive post-transcriptional buaering of gene expression in the response to severe oxidative stress in baker’s yeast. Scientific Reports. 2019;9(1):11005. 

131. Saghatelian A, Couso JP. Discovery and characterization of smORF-encoded bioactive polypeptides. Nature Chemical Biology. 2015;11(12):909-16. 

132. Mglincy NJ, Ingolia NT. Transcriptome-wide measurement of translation by ribosome profiling. Methods. 2017;126:112-29. 

133. Hsu PY, Calviello L, Wu H-YL, Li F-W, Rothfels CJ, Ohler U, Benfey PN. Superresolution ribosome profiling reveals unannotated translation events in _Arabidopsis_ . Proceedings of the National Academy of Sciences. 2016;113(45):E7126-E35. 134. Heyer Erin E, Moore Melissa J. Redefining the Translational Status of 80S Monosomes. Cell. 2016;164(4):757-69. 

135. Zhong Z, Li Y, Sun Q, Chen D. Tiny but mighty: Diverse functions of uORFs that regulate gene expression. Computational and Structural Biotechnology Journal. 2024;23:3771-9. 

136. Wu Q, Wright M, Gogol MM, Bradford WD, Zhang N, Bazzini AA. Translation of small downstream ORFs enhances translation of canonical main open reading frames. Embo j. 2020;39(17):e104763. 

137. Ruiz Cuevas MV, Hardy MP, Hollý J, Bonneil É, Durette C, Courcelles M, et al. Most non-canonical proteins uniquely populate the proteome or immunopeptidome. Cell Rep. 2021;34(10):108815. 

138. Calviello L, Mukherjee N, Wyler E, Zauber H, Hirsekorn A, Selbach M, et al. Detecting actively translated open reading frames in ribosome profiling data. Nat Methods. 2016;13(2):165-70. 

139. Rock KL, Farfán-Arribas DJ, Colbert JD, Goldberg AL. Re-examining class-I presentation and the DRiP hypothesis. Trends Immunol. 2014;35(4):144-52. 140. Yewdell JW, Antón LC, Bennink JR. Defective ribosomal products (DRiPs): a major source of antigenic peptides for MHC class I molecules? J Immunol. 1996;157(5):18236. 

141. Hunt DF, Henderson RA, Shabanowitz J, Sakaguchi K, Michel H, Sevilir N, et al. Characterization of peptides bound to the class I MHC molecule HLA-A2.1 by mass spectrometry. Science. 1992;255(5049):1261-3. 

142. Hwang L-Y, Lieu PT, Peterson PA, Yang Y. Functional regulation of immunoproteasomes and transporter associated with antigen processing. Immunologic Research. 2001;24(3):245-72. 

57 

143. Janeway CAJ, Travers P, Walport M, Shlomchik M. The major histocompatibility complex and its functions.  Immunobiology: The Immune System in Health and Disease. 5th ed. New York: Garland Science; 2001. 

144. Lee K-H, Chang Y-C, Chen T-F, Juan H-F, Tsai H-K, Chen C-Y. Connecting MHC-Ibinding motifs with HLA alleles via deep learning. Communications Biology. 2021;4(1):1194. 

145. Sidney J, Assarsson E, Moore C, Ngo S, Pinilla C, Sette A, Peters B. Quantitative peptide binding motifs for 19 human and mouse MHC class I molecules derived using positional scanning combinatorial peptide libraries. Immunome Res. 2008;4:2. 

146. Alberts B, Johnson A, Lewis J, Raa M, Roberts K, Walter P. T Cells and MHC Proteins.  Molecular Biology of the Cell. 4th ed. New York: Garland Science; 2002. 147. Ouspenskaia T, Law T, Clauser KR, Klaeger S, Sarkizova S, Aguet F, et al. Unannotated proteins expand the MHC-I-restricted immunopeptidome in cancer. Nat Biotechnol. 2022;40(2):209-17. 

148. Rycaj K, Tang DG. Cell-of-Origin of Cancer versus Cancer Stem Cells: Assays and Interpretations. Cancer Res. 2015;75(19):4003-11. 

149. Leone P, Shin E-C, Perosa F, Vacca A, Dammacco F, Racanelli V. MHC Class I Antigen Processing and Presenting Machinery: Organization, Function, and Defects in Tumor Cells. JNCI: Journal of the National Cancer Institute. 2013;105(16):1172-87. 150. Rock KL, Reits E, Neefjes J. Present Yourself! By MHC Class I and MHC Class II Molecules. Trends Immunol. 2016;37(11):724-37. 

151. Ahrends T, Spanjaard A, Pilzecker B, Bąbała N, Bovens A, Xiao Y, et al. CD4(+) T Cell Help Confers a Cytotoxic T Cell Eaector Program Including Coinhibitory Receptor Downregulation and Increased Tissue Invasiveness. Immunity. 2017;47(5):848-61.e5. 152. Elizondo R, Bright J, Byrne J, Bright R. Analysis of the CD8+ IL-10+ T cell response elicited by vaccination with the oncogenic tumor-self protein D52. Human Vaccines & Immunotherapeutics. 2019;16:1-11. 

153. Categories of Tumor Antigens. In: Kufe DW, Pollock RE, Weichselbaum RR, Bast RC, Gansler TS, Holland JF, Frei E, editors. Holland-Frei Cancer Medicine. 6th ed. Hamilton, ON: BC Decker; 2003. 

154. Feola S, Chiaro J, Martins B, Cerullo V. Uncovering the Tumor Antigen Landscape: What to Know about the Discovery Process. Cancers (Basel). 2020;12(6). 

155. of immunopeptidomics. Essays in Biochemistry. 2023;67(6):957-65. 

156. van der Bruggen P, Traversari C, Chomez P, Lurquin C, De Plaen E, Van den Eynde B, et al. A gene encoding an antigen recognized by cytolytic T lymphocytes on a human melanoma. Science. 1991;254(5038):1643-7. 

157. Traversari C, van der Bruggen P, Luescher IF, Lurquin C, Chomez P, Van Pel A, et al. A nonapeptide encoded by human gene MAGE-1 is recognized on HLA-A1 by cytolytic T lymphocytes directed against tumor antigen MZ2-E. J Exp Med. 1992;176(5):1453-7. 

158. Jardim DL, Goodman A, de Melo Gagliato D, Kurzrock R. The Challenges of Tumor Mutational Burden as an Immunotherapy Biomarker. Cancer Cell. 2021;39(2):154-73. 159. Beauchemin L, Slifker M, Rossell D, Font-Burgada J. Characterizing MHC-I Genotype Predictive Power for Oncogenic Mutation Probability in Cancer Patients. In: Tomar N, editor. Immunoinformatics. New York, NY: Springer US; 2020. p. 185-98. 

58 

160. Song P, Yang F, Jin H, Wang X. The regulation of protein translation and its implications for cancer. Signal Transduct Target Ther. 2021;6(1):68. 

161. Ghosh A, Shcherbik N. Eaects of Oxidative Stress on Protein Translation: Implications for Cardiovascular Diseases. Int J Mol Sci. 2020;21(8). 

162. Taymans JM, Nkiliza A, Chartier-Harlin MC. Deregulation of protein translation control, a potential game-changing hypothesis for Parkinson's disease pathogenesis. Trends Mol Med. 2015;21(8):466-72. 

163. Aspden JL, Eyre-Walker YC, Phillips RJ, Amin U, Mumtaz MAS, Brocard M, Couso J-P. Extensive translation of small Open Reading Frames revealed by Poly-Ribo-Seq. eLife. 2014;3:e03528. 

164. Juntawong P, Girke T, Bazin J, Bailey-Serres J. Translational dynamics revealed by genome-wide profiling of ribosome footprints in <i>Arabidopsis</i>. Proceedings of the National Academy of Sciences. 2014;111(1):E203-E12. 

165. Olexiouk V, Van Criekinge W, Menschaert G. An update on sORFs.org: a repository of small ORFs identified by ribosome profiling. Nucleic Acids Research. 2017;46(D1):D497-D502. 

166. Hao Y, Zhang L, Niu Y, Cai T, Luo J, He S, et al. SmProt: a database of small proteins encoded by annotated coding and non-coding RNA loci. Briefings in Bioinformatics. 2017;19(4):636-43. 

167. Liu Y, Mi Y, Mueller T, Kreibich S, Williams EG, Van Drogen A, et al. Multi-omic measurements of heterogeneity in HeLa cells across laboratories. Nature Biotechnology. 2019;37(3):314-22. 

168. Zhang Q, Vashisht AA, O’Rourke J, Corbel SY, Moran R, Romero A, et al. The microprotein Minion controls cell fusion and muscle formation. Nature Communications. 2017;8(1):15664. 

169. Koh M, Ahmad I, Ko Y, Zhang Y, Martinez TF, Diedrich JK, et al. A short ORFencoded transcriptional regulator. Proceedings of the National Academy of Sciences. 2021;118(4):e2021943118. 

170. Tang G, Liu X, Cho M, Li Y, Tran D-H, Wang X. Pan-cancer discovery of somatic mutations from RNA sequencing data. Communications Biology. 2024;7(1):619. 171. Hong JH, Ouh YT, Jeong S, Oh Y, Cho HW, Lee JK, et al. Integrative analysis of DNA methylation, RNA sequencing, and genomic variants in the cancer genome atlas (TCGA) to predict endometrial cancer recurrence. Frontiers in Genetics. 2025;Volume 16 - 2025. 

172. Peng L, Bian XW, Li DK, Xu C, Wang GM, Xia QY, Xiong Q. Large-scale RNA-Seq Transcriptome Analysis of 4043 Cancers and 548 Normal Tissue Controls across 12 TCGA Cancer Types. Scientific Reports. 2015;5(1):13413. 

173. Ouyang Y, Huang J, Wang Y, Tang F, Hu Z, Zeng Z, Zhang S. Bioinformatic analysis of RNA-seq data from TCGA database reveals prognostic significance of immunerelated genes in colon cancer. Medicine (Baltimore). 2022;101(31):e29962. 

174. R Core Team. R: A Language and Environment for Statistical Computing. Vienna, Austria: R Foundation for Statistical Computing; 2024. 

175. Love MI, Huber W, Anders S. Moderated estimation of fold change and dispersion for RNA-seq data with DESeq2. Genome Biol. 2014;15(12):550. 

176. Wickham H. ggplot2: Elegant Graphics for Data Analysis: Springer-Verlag New York; 2016. 

59 

177. Blum M, Andreeva A, Florentino Laise C, Chuguransky Sara R, Grego T, Hobbs E, et al. InterPro: the protein sequence classification resource in 2025. Nucleic Acids Research. 2024;53(D1):D444-D56. 

178. Jumper J, Evans R, Pritzel A, Green T, Figurnov M, Ronneberger O, et al. Highly accurate protein structure prediction with AlphaFold. Nature. 2021;596(7873):583-9. 179. Mészáros B, Erdős G, Dosztányi Z. IUPred2A: context-dependent prediction of protein disorder as a function of redox state and protein binding. Nucleic Acids Research. 2018;46(W1):W329-W37. 

180. Høie MH, Kiehl EN, Petersen B, Nielsen M, Winther O, Nielsen H, et al. NetSurfP3.0: accurate and fast prediction of protein structural features by protein language models and deep learning. Nucleic Acids Research. 2022;50(W1):W510-W5. 181. team CD, Boitreaud J, Dent J, McPartlon M, Meier J, Reis V, et al. Chai-1: Decoding the molecular interactions of life. bioRxiv. 2024:2024.10.10.615955. 182. Jenkins BH, Tracy I, Rodrigues MFSD, Smith MJL, Martinez BR, Edmond M, et al. Single cell and spatial analysis of immune-hot and immune-cold tumours identifies fibroblast subtypes associated with distinct immunological niches and positive immunotherapy response. Molecular Cancer. 2025;24(1):3. 

183. Program CS-CB, Abdulla S, Aevermann B, Assis P, Badajoz S, Bell SM, et al. CZ CELL×GENE Discover: A single-cell data platform for scalable exploration, analysis and modeling of aggregated data. bioRxiv. 2023:2023.10.30.563174. 

184. Hao Y, Stuart T, Kowalski MH, Choudhary S, Hoaman P, Hartman A, et al. Dictionary learning for integrative, multimodal and scalable single-cell analysis. Nature Biotechnology. 2024;42(2):293-304. 

185. Consortium TU. UniProt: the Universal Protein Knowledgebase in 2025. Nucleic Acids Research. 2024;53(D1):D609-D17. 

186. frames. Nature Reviews Molecular Cell Biology. 2017;18(9):575-89. 

187. Makarewich CA, Olson EN. Mining for Micropeptides. Trends in Cell Biology. 2017;27(9):685-96. 

188. Ruiz-Orera J, Messeguer X, Subirana JA, Alba MM. Long non-coding RNAs as a source of new peptides. eLife. 2014;3:e03523. 

189. Jiang Y, Shen H, Liu Xa, Dai J, Jin G, Qin Z, et al. Genetic Variants at 1p11.2 and Breast Cancer Risk: A Two-Stage Study in Chinese Women. PLOS ONE. 2011;6(6):e21563. 

190. Vanderperre B, Lucier JF, Roucou X. HAltORF: a database of predicted out-offrame alternative open reading frames in human. Database (Oxford). 2012;2012:bas025. 

191. Toh TB, Lim JJ, Chow EK-H. Epigenetics in cancer stem cells. Molecular Cancer. 2017;16(1):29. 

192. Pan S, Chen R. Pathological implication of protein post-translational modifications in cancer. Mol Aspects Med. 2022;86:101097. 

193. Yang W, Wu X, Zhou F. Collagen Type X Alpha 1 (COL10A1) Contributes to Cell Proliferation, Migration, and Invasion by Targeting Prolyl 4-Hydroxylase Beta Polypeptide (P4HB) in Breast Cancer. Med Sci Monit. 2021;27:e928919. 

194. Dai DN, Li Y, Chen B, Du Y, Li SB, Lu SX, et al. Elevated expression of CST1 promotes breast cancer progression and predicts a poor prognosis. J Mol Med (Berl). 2017;95(8):873-86. 

60 

195. Ding W, Lv D, Wang M, Pei D. IBSP Promotes Breast Cancer Bone Metastasis and Proliferation via BMP-SMAD Signaling Pathway. Cancer Rep (Hoboken). 2024;7(8):e2153. 

196. Chomez P, De Backer O, Bertrand M, De Plaen E, Boon T, Lucas S. An overview of the MAGE gene family with the identification of all human members of the family. Cancer Res. 2001;61(14):5544-51. 

197. of MAGEA antigens as causal players in the development of tamoxifen-resistant breast cancer. Oncogene. 2014;33(37):4579-88. 

198. Chen X, Cai S, Wang L, Zhang X, Li W, Cao X. Analysis of the function of MAGE-A in esophageal carcinoma by bioinformatics. Medicine (Baltimore). 2019;98(21):e15774. 199. Laban S, Atanackovic D, Luetkens T, Knecht R, Busch C-J, Freytag M, et al. Simultaneous cytoplasmic and nuclear protein expression of melanoma antigen-A family and NY-ESO-1 cancer-testis antigens represents an independent marker for poor survival in head and neck cancer. International Journal of Cancer. 2014;135(5):1142-52. 200. Sani SA, Forghanifard MM, Sharifi N, Bidokhti MH, Bagherpoor AJ, Abbaszadegan MR. Investigation of melanoma-associated antigen A4 cancer/testis antigen clinical relevance in esophageal squamous cell carcinoma. Journal of Cancer Research and Therapeutics. 2018;14(5):1059-64. 

201. Tang W, Liu Z, Yang T, Wang H, Cao X. Upregulation of MAGEA4 correlates with poor prognosis in patients with early stage of esophageal squamous cell carcinoma. OncoTargets and Therapy. 2016;9:4289–93. 

202. Liu W, Cheng S, Asa SL, Ezzat S. The Melanoma-Associated Antigen A3 Mediates Fibronectin-Controlled Cancer Progression and Metastasis. Cancer Research. 2008;68(19):8104-12. 

203. Doyle JM, Gao J, Wang J, Yang M, Potts PR. MAGE-RING Protein Complexes Comprise a Family of E3 Ubiquitin Ligases. Molecular Cell. 2010;39(6):963-74. 204. Stevens RV, Esposito D, Rittinger K. Characterisation of class VI TRIM RING domains: linking RING activity to C-terminal domain identity. Life Sci Alliance. 2019;2(3). 

205. Wang C, Ivanov A, Chen L, Fredericks WJ, Seto E, Rauscher FJ, 3rd, Chen J. MDM2 interaction with nuclear corepressor KAP1 contributes to p53 inactivation. Embo j. 2005;24(18):3279-90. 

206. Hernández Borrero LJ, El-Deiry WS. Tumor suppressor p53: Biology, signaling pathways, and therapeutic targeting. Biochimica et Biophysica Acta (BBA) - Reviews on Cancer. 2021;1876(1):188556. 

207. Shomali N, Kamrani A, Heris JA, Shahabi P, Nasiri H, Sadeghvand S, et al. Dysregulation of P53 in breast cancer: Causative factors and treatment strategies. Pathology - Research and Practice. 2023;247:154539. 

208. Levine AJ. The many faces of p53: Something for everyone. Journal of Molecular Cell Biology. 2019;11(7):524-30. 

209. Donehower LA, Soussi T, Korkut A, Liu Y, Schultz A, Cardenas M, et al. Integrated Analysis of TP53 Gene and Pathway Alterations in The Cancer Genome Atlas. Cell Reports. 2019;28(5):1370-84.e5. 

210. National Center for Biotechnology Information. LINC01614 long intergenic nonprotein coding RNA 1614 [Homo sapiens]: NCBI Gene; 2025 [updated 5 September 2025. Available from: https://www.ncbi.nlm.nih.gov/gene/105373869. 

61 

211. White NM, Cabanski CR, Silva-Fisher JM, Dang HX, Govindan R, Maher CA. Transcriptome sequencing reveals altered long intergenic non-coding RNAs in lung cancer. Genome Biology. 2014;15(8):429. 

212. Sun Y, Ling C. Analysis of the long non-coding RNA LINC01614 in non-small cell lung cancer. Medicine. 2019;98(30). 

213. Vishnubalaji R, Shaath H, Elkord E, Alajez NM. Long non-coding RNA (lncRNA) transcriptional landscape in breast cancer identifies LINC01614 as non-favorable prognostic biomarker regulated by TGFβ and focal adhesion kinase (FAK) signaling. Cell Death Discovery. 2019;5(1):109. 

214. Wang H, Wu J, Guo W. SP1-Mediated Upregulation of lncRNA LINC01614 Functions a ceRNA for miR-383 to Facilitate Glioma Progression Through Regulation of ADAM12. Onco Targets Ther. 2020;13:4305-18. 

215. Yan S, Xu J, Liu B, Ma L, Tan H, Fang C. Integrative bioinformatics analysis identifies LINC01614 as a potential prognostic signature in esophageal cancer. Transl Cancer Res. 2021;10(4):1804-12. 

216. Wei L, Yun C, Junchi C, Jincao Y, Mei S, Meiying Y, Yajun Q. Long Noncoding RNA LINC01614 is a Diagnostic and Prognostic Marker for Breast Cancer. Discovery Medicine. 2023;35(174):19-27. 

217. Xu S, Xu H, Wang W, Li S, Li H, Li T, et al. The role of collagen in cancer: from bench to bedside. Journal of Translational Medicine. 2019;17(1):309. 

218. Luo J, Manning BD, Cantley LC. Targeting the PI3K-Akt pathway in human cancer: Rationale and promise. Cancer Cell. 2003;4(4):257-62. 

219. Gao N, Zhang Z, Jiang B-H, Shi X. Role of PI3K/AKT/mTOR signaling in the cell cycle progression of human prostate cancer. Biochemical and Biophysical Research Communications. 2003;310(4):1124-32. 

220. Arteaga CL. Clinical Development of Phosphatidylinositol-3 Kinase Pathway Inhibitors. In: Rommel C, Vanhaesebroeck B, Vogt PK, editors. Phosphoinositide 3- kinase in Health and Disease: Volume 2. Berlin, Heidelberg: Springer Berlin Heidelberg; 2011. p. 189-208. 

221. Vara JÁF, Casado E, de Castro J, Cejas P, Belda-Iniesta C, González-Barón M. PI3K/Akt signalling pathway and cancer. Cancer Treatment Reviews. 2004;30(2):193204. 

222. Chen T, Shi K, Sun S. LINC01614 activated by SP1 promoted malignant behavior of triple-negative breast cancer cells via the WNT/b-Catenin signaling pathway. Rev Invest Clin. 2024;76(4):185-94. 

223. Chen L-J, Wu L, Wang W, Zhai L-L, Xiang F, Li W-B, Tang Z-G. Long non-coding - RNA 01614 hyperactivates WNT/β catenin signaling to promote pancreatic cancer - progression by suppressing GSK 3β. Int J Oncol. 2022;61(4):116. 

224. Shang S, Hua F, Hu ZW. The regulation of β-catenin activity and function in cancer: therapeutic opportunities. Oncotarget. 2017;8(20):33972-89. 

225. White BD, Chien AJ, Dawson DW. Dysregulation of Wnt/β-Catenin Signaling in Gastrointestinal Cancers. Gastroenterology. 2012;142(2):219-32. 

226. Khramtsov AI, Khramtsova GF, Tretiakova M, Huo D, Olopade OI, Goss KH. Wnt/β-Catenin Pathway Activation Is Enriched in Basal-Like Breast Cancers and Predicts Poor Outcome. The American Journal of Pathology. 2010;176(6):2911-20. 

62 

227. Tao J, Calvisi DF, Ranganathan S, Cigliano A, Zhou L, Singh S, et al. Activation of β-Catenin and Yap1 in Human Hepatoblastoma and Induction of Hepatocarcinogenesis in Mice. Gastroenterology. 2014;147(3):690-701. 

228. Kobayashi M, Honma T, Matsuda Y, Suzuki Y, Narisawa R, Ajioka Y, Asakura H. Nuclear translocation of beta-catenin in colorectal cancer. British Journal of Cancer. 2000;82(10):1689-93. 

229. Damsky William E, Curley David P, Santhanakrishnan M, Rosenbaum Lara E, Platt James T, Gould Rothberg Bonnie E, et al. β-Catenin Signaling Controls Metastasis in Braf-Activated Pten-Deficient Melanomas. Cancer Cell. 2011;20(6):741-54. 

230. European Bioinformatics Institute E-E. AlphaFold Protein Structure Database: Frequently Asked Questions: EMBL-EBI; 2025 [Available from: https://alphafold.ebi.ac.uk/faq. 

231. Mészáros B, Erdős G, Dosztányi Z. IUPred2A: How to use: ELTE — Institute of Enzymology; 2025 [Available from: https://iupred2a.elte.hu/help_new. 

232. Capra JA, Singh M. Predicting functionally important residues from sequence conservation. Bioinformatics. 2007;23(15):1875-82. 

233. Atas H, Tuncbag N, Doğan T. Phylogenetic and Other Conservation-Based Approaches to Predict Protein Functional Sites. In: Gore M, Jagtap UB, editors. Computational Drug Discovery and Design. New York, NY: Springer New York; 2018. p. 51-69. 

234. Ponting CP. Biological function in the twilight zone of sequence conservation. BMC Biology. 2017;15(1):71. 

235. Chakrabarti S, Lanczycki CJ. Analysis and prediction of functionally important sites in proteins. Protein Sci. 2007;16(1):4-13. 

236. Pils B, Copley RR, Schultz J. Variation in structural location and amino acid conservation of functional sites in protein domain families. BMC Bioinformatics. 2005;6(1):210. 

237. Cvijović I, Good BH, Desai MM. The Eaect of Strong Purifying Selection on Genetic Diversity. Genetics. 2018;209(4):1235-78. 

238. Echave J, Spielman SJ, Wilke CO. Causes of evolutionary rate variation among protein sites. Nat Rev Genet. 2016;17(2):109-21. 

239. Nei M. New York Chichester, West Sussex: Columbia University Press; 1987. 

240. Zaidi S, Hassan MI, Islam A, Ahmad F. The role of key residues in structure, function, and stability of cytochrome-c. Cell Mol Life Sci. 2014;71(2):229-55. 

241. Mozaaari S, Abdollahi M. Chapter 3 - Mitochondrial contribution to cell death. In: Pourahmad J, Rezaei M, editors. Mitochondrial Metabolism: Academic Press; 2021. p. 

49-60. 

242. Journal of Proteome Research. 2011;10(4):1893-903. 

243. development. Nature. 2007;447(7143):425-32. 

244. Pathak A, Tomar S, Pathak S. Epigenetics and Cancer: A Comprehensive Review. Asian Pacific Journal of Cancer Biology (apjcb). 2023;8(1):75-9. 

245. Chen B, Sang Y, Song X, Zhang D, Wang L, Zhao W, et al. Exosomal miR-500a-5p derived from cancer-associated fibroblasts promotes breast cancer cell proliferation and metastasis through targeting USP28. Theranostics. 2021;11(8):3932-47. 

63 

246. Wang H, Wei H, Wang J, Li L, Chen A, Li Z. MicroRNA-181d-5p-Containing Exosomes Derived from CAFs Promote EMT by Regulating CDX2/HOXA5 in Breast Cancer. Molecular Therapy - Nucleic Acids. 2020;19:654-67. 247. Liu T, Han C, Fang P, Ma Z, Wang X, Chen H, et al. Cancer-associated fibroblastspecific lncRNA LINC01614 enhances glutamine uptake in lung adenocarcinoma. J Hematol Oncol. 2022;15(1):141. 

248. Tian X, Hu D, Wang N, Zhang L, Wang X. LINC01614 is a promising diagnostic and prognostic marker in HNSC linked to the tumor microenvironment and oncogenic function. Front Genet. 2024;15:1337525. 

249. Wang KC, Chang HY. Molecular mechanisms of long noncoding RNAs. Mol Cell. 2011;43(6):904-14. 

250. Wang X, Zhou Y, Wang Y, Yang J, Li Z, Liu F, et al. Overcoming cancer treatment resistance: Unraveling the role of cancer-associated fibroblasts. Journal of the National Cancer Center. 2025;5(3):237-51. 

251. Bettinger JQ, Welle KA, Hryhorenko JR, Ghaemmaghami S. Quantitative Analysis of in Vivo Methionine Oxidation of the Human Proteome. J Proteome Res. 2020;19(2):624-33. 

252. Rombouts I, Lagrain B, Brunnbauer M, Delcour JA, Koehler P. Improved identification of wheat gluten proteins through alkylation of cysteine residues and peptide-based mass spectrometry. Scientific Reports. 2013;3(1):2279. 

253. Information; NCfB. SNHG11 small nucleolar RNA host gene 11 [Homo sapiens (human)] 2025 [updated 5 September 2025. Available from: 

https://www.ncbi.nlm.nih.gov/gene/128439. 254. Aksnes H, Ree R, Arnesen T. Co-translational, Post-translational, and Noncatalytic Roles of N-Terminal Acetyltransferases. Molecular Cell. 2019;73(6):1097-114. 255. Arnesen T, Van Damme P, Polevoda B, Helsens K, Evjenth R, Colaert N, et al. Proteomics analyses reveal the evolutionary conservation and divergence of N-terminal acetyltransferases from yeast and humans. Proceedings of the National Academy of Sciences. 2009;106(20):8157-62. 

256. Narita T, Weinert BT, Choudhary C. Functions and mechanisms of non-histone protein acetylation. Nature Reviews Molecular Cell Biology. 2019;20(3):156-74. 

257. Aksnes H, Drazic A, Marie M, Arnesen T. First Things First: Vital Protein Marks by N-Terminal Acetyltransferases. Trends in Biochemical Sciences. 2016;41(9):746-60. 

258. Ree R, Varland S, Arnesen T. Spotlight on protein N-terminal acetylation. Exp Mol Med. 2018;50(7):1-13. 

259. Sun M, Liu J, Qi J, Tefsen B, Shi Y, Yan J, Gao GF. Nα-Terminal Acetylation for T Cell Recognition: Molecular Basis of MHC Class I–Restricted Nα-Acetylpeptide Presentation. The Journal of Immunology. 2014;192(12):5509-19. 

260. Liu S, Yang N, Wang L, Wei B, Chen J, Gao Y. lncRNA SNHG11 promotes lung cancer cell proliferation and migration via activation of Wnt/β-catenin signaling pathway. J Cell Physiol. 2020;235(10):7541-53. 

261. Wu Q, Ma J, Wei J, Meng W, Wang Y, Shi M. lncRNA SNHG11 Promotes Gastric Cancer Progression by Activating the Wnt/β-Catenin Pathway and Oncogenic Autophagy. Molecular Therapy. 2021;29(3):1258-78. 

262. Liu J, Xiao Q, Xiao J, Niu C, Li Y, Zhang X, et al. Wnt/β-catenin signalling: function, biological mechanisms, and therapeutic opportunities. Signal Transduct Target Ther. 2022;7(1):3. 

64 

263. Dyer SC, Austine-Orimoloye O, Azov AG, Barba M, Barnes I, Barrera-Enriquez VP, et al. Ensembl 2025. Nucleic Acids Research. 2024;53(D1):D948-D57. 264. Cerezo M, Sollis E, Ji Y, Lewis E, Abid A, Bircan Karatuğ O, et al. The NHGRI-EBI GWAS Catalog: standards for reusability, sustainability and diversity. Nucleic Acids Research. 2024;53(D1):D998-D1005. 

265. Sondka Z, Dhir NB, Carvalho-Silva D, Jupe S, Madhumita, McLaren K, et al. COSMIC: a curated database of somatic variants and clinical data for cancer. Nucleic Acids Research. 2023;52(D1):D1210-D7. 

266. Perez G, Barber GP, Benet-Pages A, Casper J, Clawson H, Diekhans M, et al. The UCSC Genome Browser database: 2025 update. Nucleic Acids Res. 2025;53(D1):D1243-d9. 

267. Thelen M, Keller D, Lehmann J, Wennhold K, Weitz H, Bauer E, et al. Immune responses against shared antigens are common in esophago-gastric cancer and can be enhanced using CD40-activated B cells. J Immunother Cancer. 2022;10(12). 

268. Tagliamonte M, Cavalluzzo B, Mauriello A, Ragone C, Buonaguro FM, Tornesello ML, Buonaguro L. Molecular mimicry and cancer vaccine development. Molecular Cancer. 2023;22(1):75. 

269. Ruzzi F, Riccardo F, Conti L, Tarone L, Semprini MS, Bolli E, et al. Cancer vaccines: Target antigens, vaccine platforms and preclinical models. Molecular Aspects of Medicine. 2025;101:101324. 

270. Gokhale AS, Satyanarayanajois S. Peptides and peptidomimetics as immunomodulators. Immunotherapy. 2014;6(6):755-74. 

271. Jappe EC, Garde C, Ramarathinam SH, Passantino E, Illing PT, Mifsud NA, et al. Thermostability profiling of MHC-bound peptides: a new dimension in immunopeptidomics and aid for immunotherapy design. Nat Commun. 2020;11(1):6305. 

272. Scriven P, Coulson S, Haines R, Balasubramanian S, Cross S, Wyld L. Activation and clinical significance of the unfolded protein response in breast cancer. Br J Cancer. 2009;101(10):1692-8. 

273. Uramoto H, Sugio K, Oyama T, Nakata S, Ono K, Yoshimastu T, et al. Expression of endoplasmic reticulum molecular chaperone Grp78 in human lung cancer and its clinical significance. Lung Cancer. 2005;49(1):55-62. 

274. Jan CH, Williams CC, Weissman JS. Principles of ER cotranslational translocation revealed by proximity-specific ribosome profiling. Science. 2014;346(6210):1257521. 

275. Nagaraj NS, Singh OV, Merchant NB. Proteomics: a strategy to understand the novel targets in protein misfolding and cancer therapy. Expert Rev Proteomics. 2010;7(4):613-23. 

276. Schröder M. Endoplasmic reticulum stress responses. Cellular and Molecular Life Sciences. 2008;65(6):862-94. 

277. Ghemrawi R, Kremesh S, Mousa WK, Khair M. The Role of ER Stress and the Unfolded Protein Response in Cancer. Cancer Genomics Proteomics. 2025;22(3):36381. 

65 

## Appendices 

## Data availability 

Single cell RNA Sequencing (scRNA-Seq) data used in this dissertation is available at CELLxGENE (https://cellxgene.cziscience.com/collections/3c34e6f1-6827-47dd-8e199edcd461893f). RNA sequencing (RNA-Seq) data used in this dissertation is available at The Cancer Genome Atlas Program (TCGA) Research Network: https://portal.gdc.cancer.gov/. R scripts used in this dissertation are available on GitHub (https://github.com/cle1g21/smORFs). 

## Supplementary Figures 

**==> picture [452 x 340] intentionally omitted <==**

_**Figure S1. Volcano Plot of Genes DiHerentially Expressed in Bladder Urothelial Carcinoma (BLCA).** X axis shows the Log2 fold change. Y axis shows the -Log10(Padj). The top 15 (highest -Log10(Padj) significant (padj < 0.05) DiSerentially expressed genes (DEGs) are labelled. Blue represents downregulated DEGs (log2 fold change < 0), and red represents upregulated DEGs (log2 fold change > 0) expression in BLCA compared to matched normal samples. Grey dashed line represents significance threshold (padj < 0.05, absolute value of log2 fold change > 1). Plotted using R (version 4.4.1, (174)). Based upon data generated by the Cancer Genome Atlas Program (TCGA) Research Network: https://www.cancer.gov/tcga._ 

66 

**==> picture [452 x 340] intentionally omitted <==**

_**Figure S2. Volcano Plot of Genes DiHerentially Expressed in Cervical Squamous Cell Carcinoma and Endocervical Adenocarcinoma (CESC).** X axis shows the Log2 fold change. Y axis shows the -Log10(Padj). The top 15 (highest -Log10(Padj) significant (padj < 0.05) DiSerentially expressed genes (DEGs) are labelled. Blue represents downregulated DEGs (log2 fold change < 0), and red represents upregulated DEGs (log2 fold change > 0) expression in CESC compared to matched normal samples. Grey dashed line represents significance threshold (padj < 0.05, absolute value of log2 fold change > 1). Plotted using R (version 4.4.1, (174)). Based upon data generated by the Cancer Genome Atlas Program (TCGA) Research Network: https://www.cancer.gov/tcga._ 

67 

**==> picture [452 x 339] intentionally omitted <==**

_**Figure S3. Volcano Plot of Genes DiHerentially Expressed in Cholangiocarcinoma (CHOL).** X axis shows the Log2 fold change. Y axis shows the -Log10(Padj). The top 15 (highest -Log10(Padj) significant (padj < 0.05) DiSerentially expressed genes (DEGs) are labelled. Blue represents downregulated DEGs (log2 fold change < 0), and red represents upregulated DEGs (log2 fold change > 0) expression in CHOL compared to matched normal samples. Grey dashed line represents significance threshold (padj < 0.05, absolute value of log2 fold change > 1). Plotted using R (version 4.4.1, (174)). Based upon data generated by the Cancer Genome Atlas Program (TCGA) Research Network: https://www.cancer.gov/tcga._ 

68 

**==> picture [452 x 339] intentionally omitted <==**

_**Figure S4. Volcano Plot of Genes DiHerentially Expressed in Colon Adenocarcinoma (COAD).** X axis shows the Log2 fold change. Y axis shows the -Log10(Padj). The top 15 (highest -Log10(Padj) significant (padj < 0.05) DiSerentially expressed genes (DEGs) are labelled. Blue represents downregulated DEGs (log2 fold change < 0), and red represents upregulated DEGs (log2 fold change > 0) expression in COAD compared to matched normal samples. Grey dashed line represents significance threshold (padj < 0.05, absolute value of log2 fold change > 1). Plotted using R (version 4.4.1, (174)). Based upon data generated by the Cancer Genome Atlas Program (TCGA) Research Network: https://www.cancer.gov/tcga._ 

69 

**==> picture [452 x 339] intentionally omitted <==**

_**Figure S5. Volcano Plot of Genes DiHerentially Expressed in Glioblastoma Multiforme (GBM).** X axis shows the Log2 fold change. Y axis shows the -Log10(Padj). The top 15 (highest -Log10(Padj) significant (padj < 0.05) DiSerentially expressed genes (DEGs) are labelled. Blue represents downregulated DEGs (log2 fold change < 0), and red represents upregulated DEGs (log2 fold change > 0) expression in GBM compared to matched normal samples. Grey dashed line represents significance threshold (padj < 0.05, absolute value of log2 fold change > 1). Plotted using R (version 4.4.1, (174)). Based upon data generated by the Cancer Genome Atlas Program (TCGA) Research Network: https://www.cancer.gov/tcga._ 

70 

**==> picture [452 x 339] intentionally omitted <==**

_**Figure S6. Volcano Plot of Genes DiHerentially Expressed in Head and Neck Squamous Cell Carcinoma (HNSC).** X axis shows the Log2 fold change. Y axis shows the -Log10(Padj). The top 15 (highest -Log10(Padj) significant (padj < 0.05) DiSerentially expressed genes (DEGs) are labelled. Blue represents downregulated DEGs (log2 fold change < 0), and red represents upregulated DEGs (log2 fold change > 0) expression in HNSC compared to matched normal samples. Grey dashed line represents significance threshold (padj < 0.05, absolute value of log2 fold change > 1). Plotted using R (version 4.4.1, (174)). Based upon data generated by the Cancer Genome Atlas Program (TCGA) Research Network: https://www.cancer.gov/tcga._ 

71 

**==> picture [452 x 339] intentionally omitted <==**

_**Figure S7. Volcano Plot of Genes DiHerentially Expressed in Kidney Chromophobe (KICH).** X axis shows the Log2 fold change. Y axis shows the -Log10(Padj). The top 15 (highest -Log10(Padj) significant (padj < 0.05) DiSerentially expressed genes (DEGs) are labelled. Blue represents downregulated DEGs (log2 fold change < 0), and red represents upregulated DEGs (log2 fold change > 0) expression in KICH compared to matched normal samples. Grey dashed line represents significance threshold (padj < 0.05, absolute value of log2 fold change > 1). Plotted using R (version 4.4.1, (174)). Based upon data generated by the Cancer Genome Atlas Program (TCGA) Research Network: https://www.cancer.gov/tcga._ 

72 

**==> picture [389 x 576] intentionally omitted <==**

_**Figure S8. Plot Count Visualisation of LINC02321 Expression Across Cancer Types.** X axis represented the normalised counts, and y axis as the normal and tumour samples. Data sourced from the Cancer Genome Atlas Program (TCGA) Research Network: https://www.cancer.gov/tcga. Cancer types include Bladder Urothelial Carcinoma (BLCA), Breast Invasive Carcinoma (BRCA), Cervical Squamous Cell Carcinoma and Endocervical Adenocarcinoma (CESC), Esophageal Carcinoma (ESCA), Cholangiocarcinoma (CHOL), Colon Adenocarcinoma (COAD), Glioblastoma Multiforme (GBM), Head and Neck Squamous Cell Carcinoma (HNSC), and Kidney Chromophobe (KICH). Generated using DESeq2 (package version 1.44.0, (175))._ 

73 

**==> picture [389 x 575] intentionally omitted <==**

_**Figure S9. Plot Count Visualisation of LINC02321 Expression Across Cancer Types.** X axis represented the normalised counts, and y axis as the normal and tumour samples. Data sourced from the Cancer Genome Atlas Program (TCGA) Research Network: https://www.cancer.gov/tcga. Cancer types include Bladder Urothelial Carcinoma (BLCA), Breast Invasive Carcinoma (BRCA), Cervical Squamous Cell Carcinoma and Endocervical Adenocarcinoma (CESC), Esophageal Carcinoma (ESCA), Cholangiocarcinoma (CHOL), Colon Adenocarcinoma (COAD), Glioblastoma Multiforme (GBM), Head and Neck Squamous Cell Carcinoma (HNSC), and Kidney Chromophobe (KICH). Generated using DESeq2 (package version 1.44.0, (175))._ 

74 

**==> picture [389 x 575] intentionally omitted <==**

_**Figure S10. Plot Count Visualisation of ENSG00000244675 Expression Across Cancer Types.** X axis represented the normalised counts, and y axis as the normal and tumour samples. Data sourced from the Cancer Genome Atlas Program (TCGA) Research Network: https://www.cancer.gov/tcga. Cancer types include Bladder Urothelial Carcinoma (BLCA), Breast Invasive Carcinoma (BRCA), Cervical Squamous Cell Carcinoma and Endocervical Adenocarcinoma (CESC), Esophageal Carcinoma (ESCA), Cholangiocarcinoma (CHOL), Colon Adenocarcinoma (COAD), Glioblastoma Multiforme (GBM), Head and Neck Squamous Cell Carcinoma (HNSC), and Kidney Chromophobe (KICH). Generated using DESeq2 (package version 1.44.0, (175))._ 

75 

**==> picture [390 x 575] intentionally omitted <==**

_**Figure S11. Plot Count Visualisation of LINC01614 Expression Across Cancer Types.** X axis represented the normalised counts, and y axis as the normal and tumour samples. Data sourced from the Cancer Genome Atlas Program (TCGA) Research Network: https://www.cancer.gov/tcga. Cancer types include Bladder Urothelial Carcinoma (BLCA), Breast Invasive Carcinoma (BRCA), Cervical Squamous Cell Carcinoma and Endocervical Adenocarcinoma (CESC), Esophageal Carcinoma (ESCA), Cholangiocarcinoma (CHOL), Colon Adenocarcinoma (COAD), Glioblastoma Multiforme (GBM), Head and Neck Squamous Cell Carcinoma (HNSC), and Kidney Chromophobe (KICH). Generated using DESeq2 (package version 1.44.0, (175))._ 

76 

**==> picture [389 x 574] intentionally omitted <==**

_**Figure S12. Plot Count Visualisation of LINC02154 Expression Across Cancer Types.** X axis represented the normalised counts, and y axis as the normal and tumour samples. Data sourced from the Cancer Genome Atlas Program (TCGA) Research Network: https://www.cancer.gov/tcga. Cancer types include Bladder Urothelial Carcinoma (BLCA), Breast Invasive Carcinoma (BRCA), Cervical Squamous Cell Carcinoma and Endocervical Adenocarcinoma (CESC), Esophageal Carcinoma (ESCA), Cholangiocarcinoma (CHOL), Colon Adenocarcinoma (COAD), Glioblastoma Multiforme (GBM), Head and Neck Squamous Cell Carcinoma (HNSC), and Kidney Chromophobe (KICH). Generated using DESeq2 (package version 1.44.0, (175))._ 

77 

