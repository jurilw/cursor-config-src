# 01 — Structure-Based Drug Discovery Paradigm

This section covers the structure-based drug discovery paradigm and how AI-driven methods fit in. Part 1 of 10.

## Why structure matters — and why it's scarce

- Experimental structure determination is the bottleneck of classical SBDD: ~100k unique protein structures solved vs billions of known sequences (Jumper2021).
- RNA structural coverage is far worse: RNA-only entries <1.0% of ~214k PDB entries as of Dec 2023; RNA-complexes 2.1% (Shen2024). As of Jun 2024, 7,759 RNA vs 216,212 protein structures in PDB (Bernard2024).
- Druggable proteins occupy only ~10–14% of the ~1–3% of the human genome that codes protein; ~80–90% of proteins classed undruggable — motivating expansion into RNA targets (Jang2026).
- >85% of the human genome is transcribed but only ~3% codes protein, opening a vast non-coding RNA druggable-target space (Shen2024).
- GPCRs alone are targets of >34% of FDA-approved drugs — still the single most productive structural class (DiazHolguin2024).

## Classical SBDD pipeline (pre-DL)

- Target structure sourced from X-ray crystallography, NMR, or cryo-EM; when unavailable, a homology model is built from a sequence-similar template (Jumper2021).
- Binding pocket identified on the holo or apo structure; for receptors with known ligands, a co-crystal defines the site directly (DiazHolguin2024).
- **Virtual screening (VS)**: in silico triage of compound libraries against the target before any wet-lab purchase.
  - **Structure-based virtual screening (SBVS)**: docks 3D ligands into a 3D pocket using a physics-flavoured scoring function.
  - **High-throughput virtual screening (HTVS)**: SBVS scaled to millions–billions of compounds with fast/approximate scoring.
- **Docking** produces a **binding pose** (ligand 3D placement in the pocket) and a **score** (predicted affinity/complementarity) (DiazHolguin2024).
- **Scoring function** decomposes interaction energy — e.g. DOCK3.7 = electrostatic + vdW protein–ligand + ligand desolvation penalty; partial charges from AMBER united-atom; grids built via QNIFFT, CHEMGRID, SOLVMAP (DiazHolguin2024).
- Hit-to-lead / lead optimisation: iterative medicinal chemistry driven by co-crystals, SAR, and free-energy perturbation — still largely physics- and chemist-driven, not DL-driven.

## AI-augmented SBDD workflow

- Modern pipeline stages (DiazHolguin2024; Shen2024):
  1. **Structure prediction** — AlphaFold / RoseTTAFold / RNA-folders generate receptor model when no experimental structure exists.
  2. **Pocket prediction** — geometric or DL tools locate druggable sites, including **cryptic pockets** that only open in certain conformations.
  3. **Virtual screening** — SBVS or DL-based scoring ranks ultra-large libraries (10^7–10^9).
  4. **Experimental validation** — purchase ~top-30 diverse compounds, assay for binding/activity.
- Concrete AI-first SBVS protocol on an orphan GPCR (DiazHolguin2024):
  - Generate 1000 homology models + 1000 AlphaFold models of the receptor.
  - Retrospective ligand enrichment against known actives + property-matched decoys; pick top-5 models by 98th-percentile LogAUC.
  - Dock ~16 M fragment-like ZINC compounds (MW <250 Da, LogP <3.5) with DOCK3.7.
  - Rank by best-of-5 score across the ensemble; apply PAINS and novelty filters; ECFP4 Tanimoto=0.5 clustering → 2000 top clusters.
  - Visual inspection → ~30 compounds purchased and tested.
- **Ensemble docking**: running SBVS across multiple static receptor models partially recovers receptor flexibility even though each individual dock treats the receptor as rigid (DiazHolguin2024).
- Key SBVS performance metrics: **LogAUC** (log-adjusted ROC area), **EF1%** (enrichment factor in top 1%), and **hit rate** (% of purchased compounds showing measurable activity) (DiazHolguin2024).

## DL's role in the paradigm shift

- Structure prediction is no longer research-grade — it is a routine tool for molecular replacement, cryo-EM map interpretation, and RNA-targeted drug discovery (Jumper2021; Shen2024).
- DL intermediaries become mandatory as multi-omic and structural data complexity outpaces human comprehension (Ouyang2023).
- RNA is being reframed as a druggable class: dynamic conformations and transient ligand-binding pockets open a small-molecule design space inaccessible to protein-only pipelines (Shen2024).

## When AI-first SBDD works — and when it doesn't

- **Works well**:
  - Novel / orphan targets without experimental structure (orphan GPCRs, non-model-organism proteins) — AlphaFold + ensemble SBVS has delivered nanomolar hits (DiazHolguin2024).
  - Early-stage hit discovery where "is this pocket druggable?" and "is this ligand plausible?" are the binary questions.
  - Expanding into previously undruggable or structurally under-characterised classes, notably RNA (Shen2024; Jang2026).
- **Works poorly**:
  - Ultra-selective lead optimisation where sub-Å pose accuracy and <1 kcal/mol affinity differences matter — predicted structures rarely reach co-crystal fidelity.
  - Targets dominated by induced-fit / cryptic pockets not sampled by a single static predicted model.
  - Programs already rich in experimental co-crystals — classical FEP-driven medchem still outperforms DL rescoring in that regime.
