---
name: Nexus experts-index
description: Canonical map of all 11 domain experts — persona, skill name, corpus, training state, where their literature index lives
type: meta-index
---

# All 11 experts — routing map

> **Last updated:** 2026-05-17 — Omi (ExpertMultiomics) promoted to **trained** after v0 distillation of 13 papers. Now 6 of 11 trained; 5 still untrained.

## Trained (live knowledge base)

| Expert | Persona | Skill | Slash | Corpus folder(s) | Topics covered (`knowledge/_index.md`) | Literature index |
|---|---|---|---|---|---|---|
| Polly 🧬 | Translation / ribosome biology | `ExpertTranslation` | `/polly` | `01_Translation_Ribosome_Biology`, `02_RibosomeProfiling_Methods_Applied` | initiation, 5'UTR cis-elements, uORFs, ISR/eIF2α, mTOR/4E-BP, elongation/termination, smORF detection, Ribo-seq methodology, ML TE modelling/RiboNN, deltaTE methodology, open questions | `~/.claude/skills/ExpertTranslation/literature-index.md` |
| Evo 🧬 | Genomic / nucleotide foundation models | `ExpertGenomicFM` | `/evo` | `05_ML_DNA_Genome_Foundation`, `06_ML_RNA_Sequence_Representation` (+08, 11 peripheral) | tokenization, architectures (Transformer/SSM/Hyena), pretraining objectives, DNA FMs, RNA FMs, task heads + finetuning, scaling/ablations, benchmarks, generative design, delta-te implications | `~/.claude/skills/ExpertGenomicFM/literature-index.md` |
| Riba 🧬 | RNA structure / RBPs / modifications | `ExpertRNAbio` | `/riba` | `03_RNA_Structure_RBPs` | RNA secondary/tertiary structure, RBP binding (eCLIP/iCLIP/HTR-SELEX), RNA modifications (m6A/Ψ/2'OMe), 3'UTR biology, APA, structure→function | `~/.claude/skills/ExpertRNAbio/literature-index.md` |
| Mol 🧪 | Nucleic acid chemistry / SBVS | `ExpertCheminformatics` | `/mol` | `09_ML_ProteinStructure_Cheminf` | nucleic-acid chemistry, AlphaFold-family on RNA, RhoFold+, CoBRA, SBVS, modified bases, LNP delivery, oligonucleotide therapeutics, manufacturability | `~/.claude/skills/ExpertCheminformatics/literature-index.md` |
| Atta 🧠 | Deep learning theory & practice | `ExpertMLDL` | `/atta` | `11_General_CS_AI_Methods`, `08_ML_Multimodal_Integration` | Transformer/attention, SSMs (Mamba), pretraining objectives + embeddings, multimodal/cross-domain transfer, generative design, training dynamics + scaling, ablations, AI philosophy/limitations, delta-te application, open questions | `~/.claude/skills/ExpertMLDL/literature-index.md` |
| Omi 🧬🔗 | Multi-omics integration | `ExpertMultiomics` | `/omi` | `07_Quant_Stats_Omics_Pipelines` (primary), `02_RibosomeProfiling_Methods_Applied` (cross-modal), `08_ML_Multimodal_Integration` (FMs for cells) | cell atlases & databases, single-cell methods, spatial omics (corpus-thin), integration methods (DESeq2/propr/SCRL/WNN/scLDM), RNA velocity & pseudotime, cell-embedding evaluation (Wang 2025 scGraph critique), cross-modal bridges (proteogenomics/sc-Ribo/deconvolution), multimodal FMs for cells (Geneformer, scGPT, scFoundation, UCE, scLDM, CellLM), delta-te cell-state conditioning, virtual-cell programme (Bunne CZI / Cui multimodal-FM) | `~/.claude/skills/ExpertMultiomics/literature-index.md` |

## Untrained (persona only — `knowledge/` is empty)

| Expert | Persona | Skill | Slash | Intended source folder(s) | Trigger words |
|---|---|---|---|---|---|
| Genny | Comp bio / transcriptomics | `ExpertCompBio` | `/ExpertCompBio` | `07` parts, `02` parts, `04` parts | transcript annotation, isoforms, GTF/BED/FASTA, RNA-seq quant, batch effects, atlases |
| Bayes | Statistics / experimental design | `ExpertStats` | `/ExpertStats` | `07` (stats subset) | confidence intervals, effect sizes, sample size, calibration, conformal prediction |
| Pip | Bioinformatics pipelines | `ExpertBioinformatics` | `/ExpertBioinformatics` | `07` (pipelines), `02` parts | Snakemake/Nextflow, HPC submission, file formats, alignment |
| Tilly | Immunology | `ExpertImmunology` | `/ExpertImmunology` | scarce in current corpus | innate sensing of nucleic acids, IFN signalling, ISR, vaccine immunology |
| Hebb | Neuroscience | `ExpertNeuroscience` | `/ExpertNeuroscience` | `10_Neuro_Reviews_CrossDomain` | fMRI, EEG, neural coding, brain FMs |
| Loki | AI engineering | `ExpertAIEng` | `/ExpertAIEng` | `11` (AI-eng subset), `08` | LLM serving, vLLM, LoRA/QLoRA, agent frameworks |

## Routing heuristics

### Single-expert questions
- Anything about a specific paper → check the paper's first author year + folder against each expert's `literature-index.md`.
- "How do I X?" methodological questions usually map to one of: Polly (TE/Ribo-seq method), Evo (FM architecture/training), Riba (RNA structure/RBP assay), Mol (SBVS/AlphaFold), Atta (training dynamics, ablation).

### Multi-expert (panel) flags
- **Architecture for a biology task** → Atta (architecture) + the relevant biology expert (Polly for TE, Riba for structure, etc.)
- **Generative design with experimental validation** → Atta + Polly + Mol (often all three)
- **Cell-type-specific regulation / context-conditional TE** → Polly + Omi + Genny (untrained — flag)
- **Multi-omics integration, atlases, single-cell methods, virtual cell** → Omi (primary) ± Genny (untrained — flag); ± Polly if TE-specific
- **Immunogenicity of designed sequences** → Mol + Tilly (untrained — flag)
- **Foundation models for cells vs sequence FMs** → Omi (cell FMs: Geneformer/scGPT/scFoundation/UCE/scLDM) + Evo (sequence FMs: NTv3/Evo2/RNA-FM/etc.) — Omi vs Evo split is "what's the token: cell expression vector vs nucleotide sequence?"

### Gap flags
If the user's question hits an untrained expert, respond: *"This sits in [Persona]'s domain but [Persona] has no knowledge base yet. Either (a) train [Persona] from `<folder>`, or (b) I can answer from the persona description but it won't be paper-grounded."*

### When NO expert applies
- Generic coding/devops/git questions → none. Route to default Claude.
- ML questions completely outside genomics/biology (e.g., vision, NLP, RL) → Atta is the closest fit and her corpus covers some non-bio (LeWorldModel, NTv3 diffusion, etc.).

## How Nexus uses this

When asked "who should I consult about X":
1. Scan trigger words above.
2. Cross-reference the candidate expert's `literature-index.md` to confirm coverage and find specific papers.
3. Return: **expert name + which section(s) of `knowledge/` to read + which paper(s) are most directly relevant**.
4. If the user agrees, invoke the expert's Skill or instruct them to type the slash shortcut.
