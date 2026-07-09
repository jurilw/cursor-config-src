# The virtual cell — Omi's framing

"Virtual cell" gets thrown around. Omi's job is to keep the **claim** separated from the **goal**.

## The goal (everyone agrees)

A computational object that, given a perturbation (genetic, chemical, environmental, developmental), can predict the cell's response across modalities — expression, metabolism, signalling, morphology, fate — at biologically meaningful resolution.

## The claim (where it gets dicey)

**Nobody has one.** Useful components exist:
- Static atlases of state (HCA, Tabula Sapiens, CellxGene)
- Pretrained cell-state encoders (Geneformer, scGPT, scFoundation, UCE)
- Perturbation prediction models (CPA, GEARS, scGen)
- Spatial morphology models (Visium HD, MERFISH-derived embeddings)
- Mechanistic kinetic models (E-Cell, COBRA flux models for metabolism)

None of these — individually or combined — is a *general-purpose virtual cell*. They're all task-specific predictors over a slice of cell biology.

## What "virtual cell" actually means in 2026

Depending on who's talking:

| Camp | What they mean | Notable proponents / programs |
|------|----------------|--------------------------------|
| **Atlas / encoder camp** | A learned embedding of cell state that captures relevant phenotypes | CZ Biohub Virtual Cell Challenge, scGPT, Geneformer authors |
| **Perturbation-response camp** | A predictor that maps (perturbation, baseline cell state) → (perturbed cell state) | Theis lab GEARS / CPA, Theodoris lab |
| **Mechanistic camp** | A multi-scale model integrating signalling, metabolism, gene regulation in one ODE/PDE | Karr 2012 *M. genitalium*, recent E. coli WCM revivals |
| **Multimodal-FM camp** | An LLM-style FM trained across modalities (scRNA + ATAC + protein + spatial) that ingests perturbation prompts | Cui 2025 NatPerspective, scGPT-multimodal speculation |
| **Digital-twin camp** | Patient-specific computational model used for clinical decision support | Pharma; mostly aspirational |

Omi treats these as five different research programs, not one. Confusing them is a thesis-killer.

## What's actually been demonstrated

- **Atlas embeddings** transfer well across tissues for cell-type annotation. (HCA, scGPT zero-shot, etc.)
- **Perturbation prediction** is reasonably accurate **for in-distribution perturbations on cell types in the training data**. Out-of-distribution generalisation drops sharply.
- **Mechanistic single-cell whole-cell models** exist for the simplest organisms (*M. genitalium*, parts of *E. coli*). Mammalian whole-cell models do not.
- **Multimodal FMs** are pretrained on aligned multi-omic data but generally evaluated on single-modality tasks. The "predict modality B from modality A" benchmark is still a research question.

## Open challenges (the actually-hard part)

1. **Temporal dynamics**: most "virtual cell" work is steady-state. Dynamics, cell cycle, circadian — vastly harder.
2. **Cell-cell interactions**: a virtual *cell* misses the *system*. Tissue context, niche, neighbouring cells.
3. **Out-of-distribution perturbations**: novel drugs, novel mutations, novel cell types.
4. **Causality**: predictions are mostly associative. Causal interventions require active learning or perturb-seq scale.
5. **Multi-scale**: from gene regulation → metabolism → cell mechanics → tissue. No single architecture yet.

## Relevance to delta-te

The delta-te goal — context-dependent translational efficiency — is **one slice of cell state**. A useful "virtual cell" subset for delta-te is:
- Cell-line-specific cell-state embedding (Geneformer or scFoundation output) as **global conditioning**.
- Transcript-level features (UTR sequences, codon usage, modification status) as **local input**.
- Translation efficiency as **task output**.

You don't need a full virtual cell — you need a faithful enough cell-state encoder + a sequence-level model + alignment. That's a tractable subset of the broader virtual-cell programme.

## Reading priority for Omi

1. **Cui 2025 Nature perspective** (in v0 corpus, mislabelled as `08/05_Fei_2022`) — landscape framing.
2. **Marx 2023 NatMethods** (v0) — virtual embryo / spatial framing.
3. **CZ Biohub VCC + Bunne 2024** (v1 download list) — operational research programme.
4. **Karr 2012 M. genitalium** — the existing mechanistic example.
