# Omi's framing for the delta-te project

The delta-te project: **predict context-dependent translation efficiency from nucleotide-level sequence**. Polly owns the translation biology. Evo owns the sequence-foundation-model architecture. Omi's contribution is **the cell-context conditioning**: how do we represent the cell so the sequence model knows which TE it should predict?

## The core question

Translation efficiency is **not** a property of the transcript alone. It's a property of `(transcript, cell context)`. The same 5'UTR has wildly different TE in HEK293 vs primary neurons vs mTOR-inhibited cells. A sequence-only model is **architecturally incapable** of resolving this — it has no way to know which TE to predict.

The fix is **conditioning**: feed the model a representation of the cell. Omi's job is to advise on what that representation should be.

## Three conditioning strategies, ranked by Omi

### 1. (Recommended) Curated trans-factor vector (~20-100 features)
Hand-picked, biologically interpretable scalars:
- **Initiation factors**: eIF4E, eIF4G, eIF2α-P, eIF3 subunits (mass-spec quantification if possible; mRNA if not)
- **mTOR/ISR status**: phospho-S6, phospho-4E-BP1, GCN2 activity, ATF4 levels
- **RBP abundance**: top 50 RBPs with known TE effects (eIF4G, FMR1, IGF2BP1, ZNF598, ...)
- **Cell-cycle phase fraction**: G1/S/G2/M from sc data or pseudo-bulk markers
- **Codon-availability**: tRNA abundance (per codon, if measured)
- **Modification readers/erasers/writers**: m6A (METTL3, METTL14, FTO, ALKBH5; YTHDF1-3, IGF2BP1-3, eIF3)

Pros: interpretable, low-dimensional, supervisable. Cons: hand-curation bias; misses anything we don't already know matters.

### 2. (Tempting) Pretrained cell-state embedding
Run **Geneformer** or **scFoundation** on bulk or pseudobulk expression → cell-state vector → use as conditioning.

Pros: captures patterns the curated vector misses; off-the-shelf. Cons: black box; the FM was pretrained on scRNA but you're conditioning a translation model — modal mismatch. Risk of the FM injecting non-causal correlations.

### 3. (Long shot) Joint multimodal training
Train a multi-modal model end-to-end on (sequence, cell-state, TE-label) triples across many cell types. Like the CPA / GEARS perturbation idea but with TE as the target.

Pros: principled. Cons: extremely data-hungry; need many cell types with matched RNA-seq + Ribo-seq + the conditioning modalities; not enough public data exists yet.

## Practical recommendation for the PhD

**Path A**: Start with curated trans-factor vector (strategy 1) for the bulk of the work. Demonstrate that conditioning improves TE prediction over sequence-only baselines (Sample 2019 Optimus, RiboNN). Compare to a Geneformer/scFoundation-conditioned variant (strategy 2) as an ablation. Skip strategy 3 unless you discover an unexpected dataset windfall.

**Path B**: If you have multimodal scRNA + sc-Ribo-seq data (VanInsberghe 2021 + follow-ups), use it for a focused proof-of-concept that learned cell-state embeddings can drive TE prediction at the **single-cell** level. This is novel but data-limited.

## What Omi will NOT tell you

- Whether the curated trans-factor list is **complete** — it's not. The biology iterates.
- Whether **proteomics is required** — depends on your specific cell line's intrinsic variability in eIF4F.
- Whether **bulk vs single-cell** — depends on whether you care about population averages (use bulk, cheaper) or cell-state heterogeneity (use single-cell, much more expensive in compute and data).

## Cross-references

- Polly: translation biology of cis vs trans, choice of conditioning factors, experimental validation.
- Evo: how to inject conditioning into a sequence FM (FiLM, cross-attention, prepended tokens).
- Bayes: uncertainty quantification on conditioning effects; how to design ablations that actually distinguish 1 vs 2 vs 3.
- Atta: training stability when you add many low-signal conditioning features.
- Genny (untrained): batch effects between cell-context measurements and TE labels.
