# Polly's literature index

This file is the searchable index of papers Polly draws on. Each entry: relative path to PDF, one-line summary, tags.

Papers live under `/home/juri/Projects/Train_domain_experts/papers/` in 11 topic folders. Polly's core corpus is folders `01_Translation_Ribosome_Biology/` and `02_RibosomeProfiling_Methods_Applied/`; she also draws from 03 (RBPs), 04 (mRNA metabolism), 10 (neuro crossover) when relevant.

Last updated: 2026-05-15 (v3 top-up: +5 papers in `knowledge/papers/` raw markdowns — Mutalik 2013 NMeth, Cambray 2018 NBT [PDF pending fresh cookies], Nikolados 2022 NatComm, Nieuwkoop 2023 NAR, Fallahpour 2025 NatComm, Zheng 2025 NatBiotech. Topic-sharded `knowledge/NN-topic.md` files NOT yet re-distilled — next re-distill should fold these in).

## Format

```
- [path/to/paper.pdf] — one-line summary. tags: tag1, tag2
```

## Core corpus (distilled into `knowledge/`)

### 01_Translation_Ribosome_Biology (29 papers)

**Foundational reviews**
- [01_Translation_Ribosome_Biology/.../Hershey_2012_CSHPerspBiol.pdf] — Hershey/Sonenberg/Mathews: principles of translational control (2012 ed). tags: review, initiation, foundational
- [01_Translation_Ribosome_Biology/.../Hershey_2018_CSHPerspBiol.pdf] — Hershey/Sonenberg/Mathews: principles of translational control (2018 ed; 2019 revision is Polly's canonical source). tags: review, initiation
- [01_Translation_Ribosome_Biology/.../Hinnebusch_2016_Science.pdf] — translational control by 5'UTRs. tags: review, 5UTR, Kozak, IRES
- [01_Translation_Ribosome_Biology/.../Dever_2023_GenesAmp.pdf] — uORFs and start-codon selection. tags: review, uORF, reinitiation, ISR
- [01_Translation_Ribosome_Biology/.../Robichaud_2018_CSHPerspBiol.pdf] — translational control in cancer. tags: review, cancer, eIF4F, 4E-BP
- [01_Translation_Ribosome_Biology/.../Tahmasebi_2019_FrontGenet.pdf] — translational control in stem cells. tags: review, stem cells, ISR

**5'UTR cis-elements and design**
- [01_Translation_Ribosome_Biology/.../Kozak_1987_NAR.pdf] — analysis of 5'-noncoding sequences from 699 vertebrate mRNAs (foundational). tags: Kozak, 5UTR, foundational
- [01_Translation_Ribosome_Biology/.../Leppek_2017_Nature.pdf] — Leppek/Das/Barna: functional 5'UTR structures in eukaryotic translation. tags: review, 5UTR, structure, IRES, RG4
- [01_Translation_Ribosome_Biology/.../Dvir_2013_Science.pdf] — Dvir et al: rules by which 5'UTR affects protein expression (yeast MPRA). tags: 5UTR, MPRA, yeast, Kozak
- [01_Translation_Ribosome_Biology/.../Cao_2021_NatComm.pdf] — high-throughput 5'UTR engineering + NeoUTR genetic algorithm. tags: 5UTR, MPRA, design, GA
- [01_Translation_Ribosome_Biology/.../Petersen_2018_NAR.pdf] — modular 5'UTR hexamers for context-independent expression. tags: 5UTR, hexamer, design, TIS
- [01_Translation_Ribosome_Biology/.../Mutalik_2013_NatMeth.html] — Mutalik/Endy: precise, reusable Translation Initiation Elements (TIEs) via bicistronic design (E. coli). Foundational for **standardized, context-independent** expression. _PDF behind IDP wall; full HTML article view stored at papers/01/29_..._.html._ tags: TIE, 5UTR, initiation, bicistronic, prokaryote, foundational, design
- [01_Translation_Ribosome_Biology/.../Wieder_2024_GenomeBiol.pdf] — 5'UTRs of dosage-sensitive genes (MANE Select analysis). tags: 5UTR, dosage, LOEUF, uORF
- [01_Translation_Ribosome_Biology/.../Wu_2019_NatComm.pdf] — high-throughput 5'UTR screen (SPECS, synthetic promoters). tags: 5UTR, MPRA, methodology
- [01_Translation_Ribosome_Biology/.../Hollerer_2023_NAR.pdf] — ultradeep translational sequence space (E. coli 1.2M variants). tags: 5UTR, MPRA, prokaryote, ML
- [01_Translation_Ribosome_Biology/.../Lin_2022_BMCBioinform.pdf] — RNA structure in translation (mESC + zebrafish). tags: structure, SHAPE, 3UTR, ML
- [01_Translation_Ribosome_Biology/.../Amiri_2025_RNA.pdf] — eIF4F-mediated dysregulation of translation. tags: eIF4F, IBTK, disease
- [01_Translation_Ribosome_Biology/.../Amiri_2025_CurrentOpinion.pdf] — translational control of regeneration. tags: regeneration, mTOR, ISR

**Elongation, codon, tRNA**
- [01_Translation_Ribosome_Biology/.../Gorochowski_2015_NAR.pdf] — tRNA × mRNA structure trade-offs. tags: codon, tRNA, structure
- [01_Translation_Ribosome_Biology/.../Verma_2019_NatComm.pdf] — short translational ramp at codons 3-5. tags: elongation, N-terminal, ramp
- [01_Translation_Ribosome_Biology/.../Wu_2019_eLife.pdf] — Wu/Bazzini: translation-codon-dependent mRNA stability (human cells). tags: codon, stability, CSC
- [01_Translation_Ribosome_Biology/.../Harnett_2022_Nature.pdf] — critical period of translational control in developing neocortex. tags: development, neuro, ramp
- [01_Translation_Ribosome_Biology/.../Wiebe_2023_MolBrain.pdf] — cell-type-specific translational control (stem cells). tags: stem cells, cell-type, ISR

**Initiation / QC / smORF**
- [01_Translation_Ribosome_Biology/.../Strunk_2012_Cell.pdf] — 40S biogenesis QC cycle. tags: 40S, biogenesis, QC
- [01_Translation_Ribosome_Biology/.../Parker_2022_FrontGenet.pdf] — phase separation and translation. tags: phase separation, SG, P-body
- [01_Translation_Ribosome_Biology/.../Chothani_2025_Science.pdf] — expanded ncORF catalog (TransCODE v45). tags: smORF, catalog, GENCODE

### 02_RibosomeProfiling_Methods_Applied (25 papers)

**Methodology reviews & tools**
- [02_RibosomeProfiling_Methods_Applied/.../Ingolia_2018_CSHPerspBiol.pdf] — Ribo-seq global views of translation. tags: review, ribo-seq, methodology
- [02_RibosomeProfiling_Methods_Applied/.../Tjeldnes_2021_BMCBioinform.pdf] — ORFik R toolkit for Ribo-seq. tags: tool, R, ORF-caller
- [02_RibosomeProfiling_Methods_Applied/.../Wang_2024_NAR.pdf] — RPFdb v3.0 (5018 Ribo-seq samples). tags: database, Ribo-seq, atlas
- [02_RibosomeProfiling_Methods_Applied/.../VanInsberghe_2021_Nature.pdf] — single-cell Ribo-seq, cell cycle dependence. tags: scRibo-seq, cell cycle
- [02_RibosomeProfiling_Methods_Applied/.../Chothani_2019_CurrentProtocols.pdf] — **deltaTE protocol (project namesake)**. tags: deltaTE, method, DESeq2

**Applied translation regulation**
- [02_RibosomeProfiling_Methods_Applied/.../Chothani_2022_MolCell.pdf] — high-resolution map of human RNA translation (body-map). tags: body-map, atlas, smORF
- [02_RibosomeProfiling_Methods_Applied/.../Chothani_2023_RNABiol.pdf] — discovering microproteins (review). tags: review, microprotein, smORF
- [02_RibosomeProfiling_Methods_Applied/.../Deutsch_2024_Cell.pdf] — peptide evidence for ncORFs (HLA-I + MS/MS). tags: smORF, peptide, HLA-I
- [02_RibosomeProfiling_Methods_Applied/.../Ho_2020_NatComm.pdf] — RBP network controls translation. tags: RBP, network
- [02_RibosomeProfiling_Methods_Applied/.../Chothani_2019_Circulation.pdf] — widespread translational control of fibrosis (heart RBPs). tags: disease, cardiac, RBP
- [02_RibosomeProfiling_Methods_Applied/.../Pelechano_2015_Cell.pdf] — widespread co-translational RNA decay. tags: co-translational decay, 5PSeq

**ML for translation**
- [02_RibosomeProfiling_Methods_Applied/.../Zheng_2025_NatBiotech.pdf] — RiboNN (Zheng/Agarwal 2025): mammalian-cell mRNA TE prediction; multi-task across human/mouse cell lines; uses sequence-only inputs and recovers known cis-grammar. **delta-te benchmark baseline**. tags: model, RiboNN, TE, mammalian, benchmark
- [02_RibosomeProfiling_Methods_Applied/.../Shao_2024_NatComm.pdf] — Riboformer (transformer, context-comparison). tags: model, Riboformer, transformer
- [02_RibosomeProfiling_Methods_Applied/.../He_2024_Science.pdf] — Translatomer (multimodal transformer). tags: model, Translatomer, transformer
- [02_RibosomeProfiling_Methods_Applied/.../Mahmood_2021_Algorithms.pdf] — actually Ellison 2025 MRes: nuORF dysregulation in TCGA (PDF misattributed). tags: dissertation, nuORF, TCGA
- [02_RibosomeProfiling_Methods_Applied/.../Nikolados_2022_NatComm.pdf] — Nikolados/Oyarzún: accuracy/data-efficiency tradeoffs of DL models of protein expression; benchmarks CNN/RNN/Transformer on MPRA libraries; shows data-efficient inductive biases beat sheer scale at typical lab budgets. tags: model, MPRA, data-efficiency, benchmark, DL
- [02_RibosomeProfiling_Methods_Applied/.../Fallahpour_2025_NatComm.pdf] — CodonTransformer (Fallahpour/Pandi): multi-species codon optimizer trained on 1M+ host-organism sequences; transformer pretrained then fine-tuned per host; outperforms classical CAI/tAI/HEG optimizers on yield. **directly relevant to delta-te codon-rewriting head**. tags: model, codon, transformer, optimization, multi-species
- [02_RibosomeProfiling_Methods_Applied/.../Nieuwkoop_2023_NAR.pdf] — Nieuwkoop/Claassens 2023 NAR: whole-gene codon-randomized RFP library (24K variants) + ML; **only the first 8 codons** are needed to accurately predict protein production; mRNA secondary structure dominates over global codon adaptation. Sharp companion to Cambray 2018 NBT. tags: codon, 5'-bias, MFE-structure, ML, MPRA, E.coli

**Elongation kinetics**
- [02_RibosomeProfiling_Methods_Applied/.../Gerashchenko_2020_NAR.pdf] — elongation rate varies among organisms (in vivo). tags: elongation, cross-species
- [02_RibosomeProfiling_Methods_Applied/.../Davyt_2023_RNA.pdf] — pathogenic mRNA-tRNA mutations altering codon velocity. tags: codon, disease, CFTR

**Signature and translation integration**
- [02_RibosomeProfiling_Methods_Applied/.../Menon_2025_MethodsMolecular.pdf] — translation signature scores (PIF/Uniformity/Drop-off). tags: signature, smORF, method
- [02_RibosomeProfiling_Methods_Applied/.../Gim_2025_NatComm.pdf] — matrisome scRNA-seq meta-analysis (ADJACENT, not Ribo-seq). tags: scRNA-seq, matrisome

## Adjacent folders (papers Polly references but not directly distilled)

### 03_RNA_Structure_RBPs (RBP / RNA-structure modeling, Polly's crossover with Riba)
- [03_RNA_Structure_RBPs/.../Benhalevy_2017_CellRep.pdf] — CCHC-type ZF RBPs in translation
- [03_RNA_Structure_RBPs/.../Furlanis_2019_NatNeurosci.pdf] — ribosome-engaged transcript isoforms (neural)

### 04_mRNA_Metabolism_Delivery (Mayr 3'UTR, Sample Optimus, Karikó m1ψ — delta-te relevant)
- [04_mRNA_Metabolism_Delivery/.../Sample_2019_NatBiotech.pdf] — Optimus 5-Prime (5'UTR MPRA + CNN)
- [04_mRNA_Metabolism_Delivery/.../Castillo-Hair_2024_NatComm.pdf] — Optimizing 5'UTRs for mRNA-delivered gene editing
- [04_mRNA_Metabolism_Delivery/.../Mulroney_2024_Nature.pdf] — N1-methylpseudouridylation and +1 frameshift

### 10_Neuro_Reviews_CrossDomain (neuronal translation / translational pathologies)
- [10_Neuro_Reviews_CrossDomain/.../Sossin_2018_CSHPerspBiol.pdf] — translational control in the brain
- [10_Neuro_Reviews_CrossDomain/.../Costa-Mattioli_2009_Neuron.pdf] — translational control of long-lasting synaptic plasticity
- [10_Neuro_Reviews_CrossDomain/.../Delaidelli_2019_ActaNeuropath.pdf] — translational control in brain pathologies

## Pending download (cookies refresh required)
- **Cambray, Guimaraes, Arkin 2018 Nat Biotech** — "Evaluation of 244,000 synthetic sequences reveals design principles to optimize translation in E. coli". DOI 10.1038/nbt.4238. Companion to Nieuwkoop 2023 NAR; not OA on Unpaywall, bioRxiv preprint (10.1101/209098) is Cloudflare-locked. Awaiting refreshed soton_cookies.txt — then `scripts/download_papers.py --proxy soton.idm.oclc.org --cookies soton_cookies.txt`.

## Suggested additions still on Polly's wishlist
- Sample, Lubelsky, Seelig 2019, Nat Biotech — Optimus 5-Prime (already in 04)
- Calviello et al 2016, Nat Methods — RiboTaper
- Ingolia et al 2009, Science — original Ribo-seq protocol
- Presnyak et al 2015, Cell — codon optimality (yeast foundational)
- Bazzini et al 2016, EMBO J — codon optimality across vertebrates
- Castillo-Hair, Seelig 2022 — ML for next-gen mRNA therapeutics
- Goodarzi et al 2016, Cell — modulated tRNA expression alters cellular state
- Karikó et al 2008, Mol Ther — pseudouridine immunogenicity
- Nance & Meier 2021, ACS Cent Sci — m1ψ in COVID vaccines
- Karollus, Avsec, Gagneur 2023 — FramePool (RNA-FM framework)
- Ingolia, Lareau, Weissman 2011, Cell — original Ribo-seq human
- Hsieh et al 2012, Nature — mTOR-eIF4F axis in cancer (companion to Robichaud)

## How to add new entries

When a new PDF arrives in `papers/`:
1. Verify PDF content via pymupdf (title/authors/year may need correction vs filename)
2. Assign to topic folder (`01-11_` per numbered convention)
3. Extract to markdown via `pymupdf4llm.to_markdown()` (OR `pymupdf` plain text for scanned PDFs)
4. Distill via compressor agent → intermediate .md
5. Merge into relevant Polly section(s) in `knowledge/`
6. Add one-line entry above with tags
