# Evo's literature index

Searchable index of papers Evo draws on. Each entry: relative path to PDF, one-line summary, tags.

Papers live under `/home/juri/Projects/Train_domain_experts/papers/`. Evo's core corpus is folders `05_ML_DNA_Genome_Foundation/` and `06_ML_RNA_Sequence_Representation/`. She also references 08 (ML multimodal integration) and 11 (general CS/AI) when cross-domain architecture questions come up.

Last updated: 2026-04-24 (v1 distillation, 28 source papers).

## Format
```
- [path/to/paper.pdf] — one-line summary. tags: tag1, tag2
```

## Core corpus (distilled into `knowledge/`)

### 05_ML_DNA_Genome_Foundation (10 papers)
- [05/Avsec_2025_bioRxiv] — AlphaGenome (DeepMind): supervised multi-task, 1 Mb context, per-nt res, SOTA 22/24 tracks, 24/26 VEP. tags: dna, supervised, variant-effect, u-net
- [05/Medvedev_2025_bioRxiv] — BioToken/BioFM: biologically-informed tokenization, 265M beats Evo 2-7B on annotation. tags: tokenization, bio-informed
- [05/Yang_2024_AdvSci] — 3UTRBERT: 3'UTR-specialized DL. tags: 3utr, regulation, dl
- [05/Ji_2021_Bioinformatics] — **DNABERT**: BERT, 6-mer overlapping. tags: dna, foundation, bert, k-mer
- [05/Brixi_2025_bioRxiv] — **Evo 2** (Arc Institute): 40B StripedHyena-2, 1M ctx, AR generative. tags: dna, generative, ssm
- [05/Eapen_2025_RNA] — Genomic Tokenizer (BPE on lung-cancer variants). tags: tokenization, bpe
- [05/Nguyen_2023_arXiv] — **HyenaDNA**: Hyena SSM, 1M ctx, 1.6M params > NT 2.5B on 12/18. tags: dna, ssm, long-context, single-nt
- [05/Chen_2023_Nature] — genomicBERT: lightweight BERT. tags: dna, bert, lightweight
- [05/Bai_2024_AdvancesNeural] — MxDNA / Adaptive tokenizer. **Finding: single-nt is strongest rule-based scheme.** tags: tokenization, ablation
- [05/Vecchio_2025_bioRxiv] — PatchDNA: PhyloP-guided patching + nt-decoder, ~20× compression. tags: tokenization, patch, conservation

### 06_ML_RNA_Sequence_Representation (18 papers)

**General RNA FMs**
- [06/Zou_2024_Nature] — **AIDO.RNA** (GenBio AI): 1.6B ncRNA, discrete diffusion, TE r²=0.71. tags: rna, diffusion, generative, sota-te
- [06/Chen_2022_Science] — **RNA-FM** (Chen 2022): interpretable RNA FM, original. tags: rna, foundation, bert
- [06/Penić_2025_NatComm] — **RiNALMo**: 650M general-purpose, TE r²=0.69, top inter-family SS F1. tags: rna, general-purpose
- [06/Tahmid_2024_arXiv] — **BiRNA-BERT**: dual NUC+BPE, ALiBi, 117M. tags: rna, dual-tokenizer, alibi
- [06/Wang_2024_NatMachIntell] — Multi-purpose RNA LM / RNAErnie: motif-aware multi-level masking. tags: rna, motif

**mRNA-specific**
- [06/Liu_2023_Nature] — **HELM**: codon-hierarchical cross-entropy (HXE loss). tags: mrna, codon, hxe
- [06/Wood_2025_arXiv] — **Helix-mRNA**: hybrid Mamba-2 + attn, 5.19M, 12,288 nt ctx. tags: mrna, hybrid, long-context
- [06/Xiong_2025_NatComm] — **mRNABERT**: ALiBi + dual nt/codon + protein-CL, **TE Spearman 0.814 SOTA**. tags: mrna, alibi, sota-te
- [06/Shi_2025_Science] — **mRNABench**: curated benchmark, frozen-probe + homology-aware splits. tags: benchmark
- [06/Yin_2024_Science] — **ERNIE-RNA**: hand-coded base-pair attention bias in layer 1. tags: rna, structure-prior

**Structure / modification**
- [06/Nguyen_2025_Science] — OmniGenome (Yang et al): dual Str2Seq + Seq2Str, 74/100 EternaV2. tags: rna, structure, generative
- [06/Wang_2024_RNABiol] — MRM-BERT: modification predictor, +0.17-0.23 AUC Am/m1A/AtoI. tags: rna, modification

**Generation & design**
- [06/Zhang_2025_Science] — NTv3: MDLM + adaLN + CFG for cell-type-conditioned enhancer design. tags: generation, diffusion, cfg
- [06/Xiao_2024_arXiv] — RNA-GPT: multimodal chat (hallucination risk — NOT for design). tags: rna, chat
- [06/Zhang_2024_Science] — RNAGenesis: continuous latent + AR decoder, gradient guidance + latent beam. tags: rna, generative, latent
- [06/Boshar_2025_Cell] — Boshar: "genomic prediction and design require models that understand" (anti-pure-AR). tags: design, position

**Moved from 05 during audit (RNA content)**
- [06/Shang_2024_Science] — Character-level RNA tokenizations (Morales-Pastor). **RNA scaling law D_opt ∝ C^0.77.** tags: tokenization, scaling-law

### 08_ML_Multimodal_Integration (peripheral)
- [08/Chu_2024_NatMachIntell] — UTR-LM: 5'UTR LM, TE r²=0.64. tags: rna, utr, foundation
- [08/Chen_2025_arXiv] — Ctrl-DNA: controllable cell-type-specific regulatory design. tags: dna, generation, control

### 11_General_CS_AI_Methods (architecture primitives)
- [11/Vaswani_2017_NeurIPS] — Attention Is All You Need. tags: architecture, transformer, foundational
- [11/Gu_2023_arXiv] — Mamba: selective SSM. tags: architecture, ssm
- [11/Rissom_2024_BriefBioinform] — Decoding PLMs via embedding-space analysis. tags: plm, interpretability

## Suggested additions (not yet in corpus)
- GPN / GPN-MSA — Benegas et al 2023/2024 PNAS
- Caduceus — Schiff et al 2024 (bidirectional Mamba for DNA)
- GENA-LM — Fishman et al 2023
- Saluki — Agarwal & Kelley 2022 (half-life)
- Optimus 5-Prime — Sample et al 2019 Nat Biotech
- Enformer — Avsec et al 2021 Nat Methods (AlphaGenome predecessor)
- Borzoi — Linder et al 2024 (Enformer successor)
- Chinchilla — Hoffmann et al 2022 (compute-optimal scaling)
- Orthrus — referenced in mRNABench as top small-model performer (10M params, MLM+CL)

## How to add new entries
1. Verify PDF content via pymupdf metadata
2. Assign to topic folder
3. Extract to markdown via `pymupdf4llm.to_markdown()` (fallback to plain `pymupdf` for scans)
4. Distill via compressor agent → intermediate .md
5. Merge into relevant Evo section(s) in `knowledge/`
6. Add one-line entry above with tags
