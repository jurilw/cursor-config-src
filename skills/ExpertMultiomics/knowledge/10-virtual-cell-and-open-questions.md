# 10 — The virtual cell and open questions

## Executive summary

"Virtual cell" is a programmatic goal, not a present-day artefact. Omi's honest read of the 2023–2025 literature is that no general-purpose virtual cell exists: what does exist is a set of useful components — atlas-level cell embeddings, perturbation-response predictors, mechanistic kinetic models of single processes, and the first wave of multimodal foundation models — none of which, on their own, simulate a cell. Three camps frame the aspiration. The CZI-anchored AIVC roadmap [Bunne 2023] casts the virtual cell as a federation of foundation models providing Universal Representations across molecular, cellular and tissue scales, plumbed through Decoder and Manipulator Virtual Instruments. The multimodal-FM camp [Cui 2025] argues for a single unified transformer ingesting genomics, transcriptomics, proteomics and spatial data jointly, trained with cross-modal and conditional-generation objectives. The mechanistic camp inherits from Karr 2012's whole-cell *Mycoplasma genitalium* model and stays committed to physically-grounded ODE/agent-based simulation [Karr 2012; Thiele 2009; Stevens 2023; Maritan 2022; Ahn-Horst 2022]. The three camps are not opposed; they are stacked: data-driven cellular URs sit above mechanistic priors and below interpretable Manipulator VIs. Demonstrated capability today is narrow — embedding-space classification, OOD cell-type recovery [Palla 2025], in-silico perturbation [Littman 2025], multi-attribute generative conditioning [Palla 2025]. What is missing is the long tail: temporal dynamics that bridge picoseconds to decades [Bunne 2023], realistic cell–cell interactions, OOD generalisation under environmental and genetic distribution shift, causal (not just associational) perturbation prediction, multi-scale composition from atoms to tissues, and — repeatedly flagged as the *first* open question — how to build trust in such a model's competence and fidelity [Bunne 2023]. Delta-te is one slice of this programme: a sequence-to-translation-efficiency Manipulator VI in Bunne's vocabulary, restricted to one node of the central dogma, that nonetheless inherits every one of the open challenges below.

---

## 10.1 What "virtual cell" actually means — five camps

The phrase "virtual cell" is used inconsistently across 2023–2025. Five distinguishable camps emerge from the corpus; conflating them obscures what each program is actually claiming.

### Camp 1 — Atlas-embedding virtual cells

The minimum-viable interpretation: a virtual cell is the *learned embedding* of a real cell from a single-cell foundation model trained on a tens-of-millions-of-cells atlas. Geneformer, scGPT, UCE, scFoundation, TranscriptFormer, scLDM all qualify. The "virtual" part is that the embedding is differentiable and queryable; you can interpolate, conditionally generate, or perform retrieval. The "cell" part is honest only to the extent that the embedding space preserves biology — which §06 (cell-embeddings evaluation) shows is *contested* (e.g. Geneformer scIB Total = 0.515, scGPT HVG = 0.488 vs PCA 0.567–0.570 on Fetal Lung donor splits [Wang 2025]).

### Camp 2 — Perturbation-response virtual cells

A virtual cell is whatever model takes a (cell-state, intervention) pair and emits a counterfactual response. CPA, scGen, CellOT, CINEMA-OT, CellOracle, GEARS, scGPT-perturb, PRESAGE all fit. The Bunne roadmap explicitly frames this as the headline use-case of the AIVC programme [Bunne 2023]; Littman 2025 cites Bunne for exactly that framing [Littman 2025]. Here the open question — sharply posed by Ahlmann-Eltze 2024 [cited in Littman 2025, ref 30] — is whether deep-learning predictors actually beat linear baselines. Littman 2025's PRESAGE partially answers: yes, but **knowledge-source diversity matters more than architectural depth** — a 128-dim multi-source linear-then-attention pool outperforms scGPT, GEARS and scLAMBDA by 6–20% on effect-size prediction across Perturb-seq screens.

### Camp 3 — Mechanistic single-cell whole-cell models

The oldest camp, dating to Karr 2012's whole-cell *Mycoplasma genitalium* simulation — 28 ODE submodules covering all 482 genes [Karr 2012, *Cell* 150:389]. Extended to *E. coli* [Thiele 2009; Ahn-Horst 2022], to MD-simulated entire bacterial cells [Stevens 2023], and to structural whole-mycoplasma models [Maritan 2022]. Goldberg, Karlebach, Freddolino, Johnson, Georgouli are the names that recur [Cui 2025 ref-block]. These models are *physically grounded* — every parameter is a rate constant with units — but they (i) have not made the jump to mammalian cells, (ii) struggle with non-linear interactions, and (iii) require hand-curation of every submodule [Cui 2025]. The mechanistic camp's value to the data-driven camps is that it supplies the *constraints* (mass conservation, stoichiometry, thermodynamic feasibility) that pure embedding-based models routinely violate.

### Camp 4 — Multimodal foundation-model virtual cells

The 2025 ambition [Cui 2025]: one unified transformer trained jointly across DNA, RNA, protein and spatial modalities, with hybrid intra-/inter-modal attention (Cui 2025 Fig 3), modality-specific tokenisers, and task prompts that switch between intramodal reconstruction, cross-modal translation, conditional generation, and supervised heads (cell-type classification, GRN reconstruction, variant calling, perturbation response). Cui 2025 explicitly proposes this as the path to virtual cells, replacing per-task hypothesis-driven ML with a *data-centric workflow* in which the MFM learns the dynamics from data. scLDM [Palla 2025] is the cleanest 2025 concrete instance: a 270M-parameter transformer-VAE + latent diffusion model with Negative-Binomial decoder, classifier-free guidance over arbitrary attribute combinations, and demonstrated OOD evaluation on COVID-19 and Tabula Sapiens 2.0.

### Camp 5 — Digital-twin virtual cells (patient-specific)

The clinical translation of the AIVC programme: a virtual cell instantiated against an individual patient's molecular profile, periodically updated, used for prediction of evolving health conditions and therapeutic outcome [Katsoulakis 2024 *NPJ Digital Med*; Rajewsky 2020 *Nature* — "LifeTime and improving European healthcare through cell-based interceptive medicine"; Alix-Panabières & Pantel 2021 liquid-biopsy review]. Bunne 2023 explicitly invokes this in Box 2 [Bunne 2023]:

> "Periodic updates to each patient's AIVC instance enable monitoring of evolving health conditions, prediction of upcoming adverse events and potential therapeutic outcomes."

Digital twins are the most aspirational camp; they presuppose all the prior camps work, *plus* longitudinal multi-modal patient data, *plus* a regulatory pathway, *plus* a privacy infrastructure that does not yet exist.

The five camps overlap. A useful virtual cell ultimately needs to be all five at once: an atlas-trained embedding (Camp 1) that predicts perturbation response (Camp 2) on top of mechanistically-constrained dynamics (Camp 3), integrating multiple modalities (Camp 4), instantiable against a specific patient (Camp 5). No 2025 system achieves more than two simultaneously.

---

## 10.2 Bunne 2023 AIVC roadmap

The Chan Zuckerberg-anchored roadmap [Bunne 2023] is the most explicit articulation of the virtual-cell programme to date. Its core definition:

> "Our view of an AI Virtual Cell is a learned simulator of cells and cellular systems under varying conditions and changing contexts, such as differentiation states, perturbations, disease states, stochastic fluctuations, and environmental conditions." [Bunne 2023]

The AIVC must deliver three capabilities:

1. **Universal representations** of biological states across species, modalities, datasets and contexts — cell types, developmental stages, external conditions.
2. **Prediction** of cellular function, behaviour and dynamics, with mechanistic readout where possible.
3. ***In silico* experimentation** — generation and testing of hypotheses, with active-learning loops to guide subsequent data collection.

Architecturally, an AIVC is *not* a single monolithic model. It is a federation of foundation models representing dynamic biological systems at increasingly complex scales, with Decoder Virtual Instruments (Decoder VIs) extracting labels or images and Manipulator Virtual Instruments (Manipulator VIs) producing perturbed-state predictions on top of cellular Universal Representations. The vocabulary is load-bearing: every cell-FM is a candidate UR; every conditional head — including delta-te — is a candidate VI.

### Three roadblocks Bunne 2023 calls out

1. **Multi-scale modelling.** Atomic → molecular → cellular → histological, with non-linear cross-scale transformations. A virtual cell that cannot relate a single nucleotide variant to a tissue-level phenotype has failed at the scope it claims.
2. **Diverse processes with massive interacting components.** Gene regulation, metabolism, signal transduction, splicing, translation, trafficking — each with its own state and each coupled.
3. **Non-linear dynamics.** Small input changes lead to large output changes; biological systems are routinely poised at criticality.

### Five open questions raised explicitly

Bunne 2023's paper is unusually frank about what it does *not* know:

> "A more important question for the development of AI Virtual Cells may not be 'How to build them?', but rather 'How to build trust in their competence and fidelity?'" [Bunne 2023]

The five open questions, in Bunne's own framing:

1. **Trust / evaluation.** Need a comprehensive, adaptable benchmarking framework. The AIVC must demonstrate generalisability across many biological contexts and downstream tasks, and handle distribution shifts — environmental changes, infections, genetic variants. Wang 2025's Islander result (§06) is the immediate empirical reminder of how easy it is to game current benchmarks.
2. **Data sufficiency.** "SRA has >14 PB; ChatGPT trained on ≪0.014 PB; redundancy + diminishing returns unclear; scaling laws must be investigated thoroughly" [Bunne 2023]. There is no answered question of how much data an AIVC needs.
3. **Interpretability vs predictive power.** "We may have to forgo our ability to build fully mechanistic models" but should aim for *substantiated multi-scale interactions* — i.e. probe-able even if not closed-form. AI agents on top of LLMs are proposed as virtual research assistants that bridge user queries to model internals.
4. **Data biases.** Species (human/mouse/*E. coli* dominate), disease (well-studied conditions dominate), ancestral-population biases [Liao 2023 draft human pangenome reference]. A virtual cell trained on these data will *encode* these biases.
5. **Combinatorial-space intractability.** Bunne 2023 is explicit: "biological spaces are commonly high dimensional, and enumerating their variants is intractable in general… As combinatorial possibilities quickly expand well beyond what is practical experimentally, or even computationally, new methods for their exploration must be developed." [Bunne 2023]. This is the strongest argument in the paper for active-learning loops with biologists-in-the-loop and self-driving labs.

### Data needs Bunne 2023 explicitly lists as missing

- Live-cell imaging + cryo-electron tomography + soft X-ray tomography bridging picoseconds → decades.
- Multi-modal datasets bridging molecular and spatial scales (scRNA-seq + histology).
- 3D tissue culture and organoid data permitting controllable perturbation.
- Combinatorial perturbation spaces [Norman 2019; Cleary & Regev 2020 — "The necessity and power of random, under-sampled experiments in biology"].
- Organism-wide profiles across evolutionary history.
- Biophysical/biochemical measurements supplying physical-realism boundaries.

> "Unlike traditional experimental design, where data are generated to test specific scientific hypotheses, data collection for training the AIVC should be focused on ensuring the broad applicability and generalizability expected of the AIVC." [Bunne 2023]

> "Data would ideally span different domains and modalities, capture the heterogeneity and diversity of biological variability, and enable models to distinguish between technical (measurement) noise, stochastic biological variation and physiological differences." [Bunne 2023]

> "It must account for dynamic distributions that evolve due to environmental changes, infections, genetic variants and other such factors causing distribution shifts." [Bunne 2023]

> "The evaluation of AI Virtual Cells should prioritize both generalizability as well as discovering new biology." [Bunne 2023]

### Aspirational vignettes (Bunne 2023 Box 2)

- **Cell engineering / phenotypic drug discovery / cell-based therapeutics:** virtual phenotypic screens, cell-therapy frontier [Mason 2011; Fischbach 2013; Bashor 2022], engineered β-cell replacement for type-1 diabetes.
- **Spatial biology to fight cancer:** tumour-microenvironment niches, pan-cancer markers, precision oncology [Schwartzberg 2017], proteoform diversity [Aebersold 2018].
- **Diagnostic virtual cells / digital twins** — Camp 5 above.
- **Hypothesis-generating framework** — shift from validating hypotheses to *exploring* vast hypothesis spaces *in silico* with active-learning closures.

### Open-collaborative-platform requirements

Bunne 2023 lays out three platform-level constraints that any community virtual-cell programme must satisfy:

1. The AIVC must represent and benefit all of humanity — open data capturing human ancestral and geographic diversity, while safeguarding individuals' privacy.
2. Training, fine-tuning and usage costs grow with model size; infrastructure and a hosting platform are critical for accessibility. The platform must foster open collaborative development, enable biologist–clinician–computer-scientist collaboration, facilitate swift iteration between lab and modelling environment, and offer testing/benchmarking.
3. Synergistic collaboration across philanthropy, academia, biopharma and AI industry. Pre-competitive collaborations accelerate progress; regulatory authorities and bioethics experts must be involved.

### Closing posture

> "The confluence of AI and biology, as encapsulated by AI Virtual Cells, signals a paradigm shift in biology and shines as a beacon of optimism for unraveling multiple mysteries of the cell." [Bunne 2023]

The roadmap is a *spec*, not an implementation. Its strength is that it forces the field to name what is missing rather than retrofit the term to whatever the current model does.

---

## 10.3 Cui 2025 — multimodal-FM virtual cell vision

The Cui 2025 *Nature* perspective ("Towards multimodal foundation models in molecular cell biology"; first-author Haotian Cui, Toronto/Vector; senior corresponding Theis + Wang) is the most architecturally specific virtual-cell proposal of 2025 [Cui 2025]. The pitch is one unified transformer that supersedes the per-process ODE submodules of the mechanistic camp and the unimodal scRNA FMs of Camp 1.

### Architectural commitments

Cui 2025 commits to a concrete architectural template (Fig 3):

- **Multimodal input.** Genomics (DNA), transcriptomics (mRNA), proteomics (peptide), and spatial coordinates fed through modality-specific tokenisers — nucleotide tokens, gene tokens, protein tokens, "other" tokens.
- **Unified transformer with multilevel attention.** A hybrid attention block stacked *N*× with intramodal attention (within-modality, dense Q/K/V) and intermodal attention (across modalities, sparse-or-dense as the task allows).
- **Self-supervised + supervised tasks.** Intramodal masking, cross-modal generation, cell-type classification, GRN reconstruction, variant calling, perturbation-response prediction — all shared through the same transformer trunk via task prompts.
- **Training tasks in a unified token-generation framework** (Fig 4a):
  - Reconstruct missing tokens (DNA → DNA, masked-LM style).
  - Longitudinal generation (mRNA(t) → mRNA(t+1)).
  - Cross-modal generation (mRNA → protein).
  - Conditional generation (knockout + mRNA → post-perturbation mRNA).

**[Caption]** *Fig 1 [Cui 2025] — Multimodal analytical technologies and their applications.* (a) Various analytical technologies (single-cell sequencing, microfluidics, spatial profiling, mass spec) provide data at single-cell resolution + spatial. (b) Data spans the central dogma — scRNA-seq, scATAC-seq, CITE-seq, Perturb-seq with sgRNAs, methylation. (c) Applications to reconstruct cellular dynamics: continuum of cellular states (differentiation, ageing, disease, development), dynamic gene interactions (Pol II → mRNA), in silico perturbation.

**[Caption]** *Fig 2 [Cui 2025] — Diverse data context in pretraining + lab-in-the-loop.* (a) MFMs trained across diverse contexts allow inference of unseen functions and gene relations. (b) Active learning loop: model proposes experiment → wet lab runs → outcome updates training data → MFM updated.

**[Caption]** *Fig 3 [Cui 2025] — Computational components of MFMs.* (a) Multimodal input (genomics, transcriptomics, proteomics, spatial) → unified tokenizer (nucleotide tokens, gene tokens, protein tokens, other) → multilevel attention → self-supervised + supervised tasks (intramodal / cross-modal / cell-type classification / GRN reconstruction / variant calling / perturbation response). (b) Hybrid attention block stacked *N*×: intramodal attention (between tokens of same modality) + intermodal attention (across modalities), with multihead-attention variants. Dense squares = attention computed; dashed = no attention.

**[Caption]** *Fig 4 [Cui 2025] — Potential training tasks and challenges.* (a) Training tasks in unified token-generation framework: reconstruct missing tokens (DNA → DNA), longitudinal generation (mRNA(t) → mRNA(t+1)), cross-modal generation (mRNA → protein), conditional generation (knockout + mRNA → post-perturbation mRNA). Controlled by modality specification + task prompts. (b) Challenges: (data + compute) need for diverse multi-omics, parallel compute, accessibility; (open science + ethics) public access, capabilities/limitations statements, privacy; (rigorous evaluation) diverse benchmarks, open leaderboards; (interpretability + hallucination) interpreting deep nets, grounding in training data, admitting uncertainty.

### Five obstacles to multimodal pretraining

Cui 2025 organises its open-challenges discussion into four explicit clusters (data+compute, evaluation, interpretability+hallucination, open-science+ethics) but the actually-blocking obstacles at the multimodal pretraining level decompose into five:

1. **Paired multi-omics scarcity.** Datasets with multiple modalities measured on the *same* cells are rare; CITE-seq (mRNA + ~100 surface proteins), 10x Multiome (mRNA + ATAC), Perturb-seq (mRNA + sgRNA identity) are the workhorses, but DNA + RNA + protein + spatial across the same cells is essentially absent. Cui 2025 proposes **synthetic data** as a complement; cross-species data also helps.
2. **Compute cost limits accessibility.** Cui 2025 cites LoRA [Hu 2021] and adapter-transformer [Pfeiffer 2020] as low-resource fine-tuning techniques; electricity reporting [Debus 2023] is endorsed as good practice.
3. **Evaluation paradox.** Human cell-type annotations (derived from marker genes) are themselves unfaithful gold standards. An MFM that *discovers new biology* is penalised by alignment-with-annotation metrics. Cui 2025: need "objective, human-agnostic" metrics. Open leaderboards (OpenProblems.bio, DREAM challenges) are the proposed venue.
4. **Interpretability + hallucination.** Black-box; explaining why a gene is predicted upregulated is hard. **Kolmogorov–Arnold networks** [Liu 2024] are proposed as a candidate for symbolic-function extraction integrated with transformers. Three factuality requirements are explicitly stipulated for an MFM:
   1. Output grounded in training data.
   2. Output consistent with context (e.g. a generated CD4⁺ T cell must carry a CD4⁺ T-cell signature).
   3. The model admits uncertainty when unsure.
   Uncertainty-quantification levers: SelfCheckGPT [Manakul 2023]; "do LLMs know what they don't know" [Yin 2023]; fine-tuning for factuality [Tian 2023].
5. **Open-science + ethics.** Foundation Model Transparency Index [Bommasani 2023, arXiv 2310.12941]; privacy safeguards for patient data; inclusive datasets across populations; clinical validation before patient care; hallucination-aware target-recommendation systems.

### The eight-question Cui-2025 open questions list

Synthesised across Cui 2025's discussion (Fig 4b challenges + in-text expansions):

1. How do we acquire / synthesise paired multi-omics datasets at scale, given that DNA + RNA + protein + spatial on the *same* cells is currently almost impossible?
2. How do we make MFM pretraining accessible — what fraction of the open community can train a 100M+-parameter cell FM?
3. How do we evaluate an MFM whose *value* lies in discovering biology its evaluation labels do not yet contain?
4. How do we interpret an MFM's prediction — what is the equivalent of attention rollout / saliency for a hybrid intra-/inter-modal transformer ingesting multimodal tokens?
5. How do we ground MFM outputs in training data — i.e. defend against hallucinated cells, hallucinated genes, hallucinated perturbations?
6. How do we make MFMs admit uncertainty rather than confidently outputting a number?
7. How do we make MFM development open and inclusive while safeguarding patient-level privacy?
8. What is the right interface between an MFM and a wet-lab active-learning loop (Cui 2025 Fig 2b — model proposes experiment → wet lab runs → outcome updates training data → MFM updated)?

The list above includes question 8 explicitly because the active-learning loop is what closes the gap between *predictive* MFMs (which can be wrong forever as long as they sound plausible) and *useful* virtual cells (which must converge toward biological reality through wet-lab feedback).

### Companion citations Cui 2025 leans on for virtual-cell framing

- **Karr 2012 / Karlebach 2008 / Goldberg 2018 / Johnson 2023 / Karr 2015 / Freddolino 2012 / Georgouli 2023** — mechanistic whole-cell heritage [Cui 2025 ref-block].
- **Bunne 2024 *Cell* 187:7045** — the Cell-journal version of the AIVC roadmap; Cui 2025 cites it as the landmark virtual-cell paper [Cui 2025], and Littman 2025 cites the same paper for the same framing of predictive-perturbation as the headline VC use case.
- **In-silico perturbation methods catalogued by Cui 2025:** scGen [Lotfollahi 2019, *Nat Methods* 16:715], CPA [Lotfollahi 2023, *Mol Syst Biol*], chemCPA [Hetzel 2022], CellOT [Bunne 2023, *Nat Methods* 20:1759 — neural OT], CINEMA-OT [Dong 2023, *Nat Methods* 20:1769 — causal OT], CellOracle [Kamimoto 2023, *Nature* 614:742], GEARS [Roohani 2024], scGPT, Geneformer, scBERT, biolord [Piran 2024, *Nat Biotechnol* 42:1678 — disentanglement], xTrimoscFoundation-α [Hao 2024, *Nat Methods* 21:1481], CellFlow [Klein 2025, flow matching], TF atlas [Joung 2023, *Cell* 186:209], TxPert [Wenkel 2025], Salt & Peper [Gaudelet 2024], Prophet [Ji 2024], scGenePT [Istrate 2024], scLAMBDA [Wang 2024], GenePert [Chen & Zou 2024], LPM [Miladinovic 2025].

---

## 10.4 Mechanistic single-cell whole-cell models — the heritage

The mechanistic camp is older than the FM-driven camps by an order of magnitude in publication years and several orders in cumulative compute.

- **First whole-cell model: Karr 2012, *Cell* 150:389.** 28 ODE submodules covering all 482 genes of *Mycoplasma genitalium*. Each submodule (DNA replication, transcription, translation, metabolism, …) has its own rate constants, parameter-fit to dedicated experiments.
- **Genome-wide *E. coli* models.** Thiele 2009 reconstructed the full *E. coli* metabolic network; Ahn-Horst 2022 expanded into a whole-cell *E. coli* model.
- **Stevens 2023 — full molecular-dynamics simulation of an entire cell.** Bacterial scale; uses ground-truth structures + force fields.
- **Maritan 2022 — structural models of an entire mycoplasma cell.** Brings cryo-ET-derived structures into the whole-cell modelling stack.
- **Goldberg, Karlebach, Freddolino, Johnson, Georgouli (refs in Cui 2025 ref-block).** Continuing methodological work on mechanistic submodule design, parameter identifiability, and integration.

The mechanistic camp's central limitations [Bunne 2023; Cui 2025]:

1. **Scale.** No mammalian whole-cell mechanistic model exists. The combinatorial parameter space (~20,000 genes, hundreds of pathways, thousands of metabolites) is prohibitive.
2. **Non-linear dynamics.** ODE submodules assume rate laws that break down under crowding, allostery and emergent network behaviour.
3. **Tissue and state diversity.** A mechanistic model is, by construction, specified for *one* cell at *one* state. Generalising across cell types and states would require re-fitting all parameters.

The mechanistic camp's enduring value to the data-driven camps is its commitment to *physical realism*: rate constants have units, mass is conserved, thermodynamics is enforced. Bunne 2023 explicitly calls for "biophysical/biochemical measurements to provide physical-realism boundaries" on AIVC predictions, and the mechanistic literature is the body that supplies those boundaries.

---

## 10.5 What's actually been demonstrated vs what's still missing

A blunt accounting. The leftmost column is what the 2023–2025 literature can support today; the right is what it cannot.

| Capability | Demonstrated? | Best evidence | Gap to virtual cell |
|---|---|---|---|
| Cell-type classification across atlases | Yes | scIB Total ≈ 0.5–0.7; PCA 0.567–0.570; Geneformer 0.515 [Wang 2025] | Embeddings are fragile (Islander); zero-shot transfer brittle |
| OOD cell-type recovery | Partially | scLDM-VAE-Census trained on Human Census, tested on Tabula Sapiens 2.0 + COVID-19 — competitive F1 vs TranscriptFormer [Palla 2025] | OOD = unseen *datasets* of same modality, not unseen *organisms / disease states* |
| Conditional generation under (cell type × perturbation) | Yes (in-distribution) | scLDM generates held-out (CD4 Naive × IL-9), (CD4 Naive × LT-α1β2), (HepG2 × PPP6C), (HepG2 × ZDHHC7) [Palla 2025] | Held-out combinations seen in marginals; truly unseen perturbations remain hard |
| In-silico genome-wide perturbation prediction | Yes (linear baseline competitive) | PRESAGE — 128-dim multi-source linear-then-attention pool beats scGPT/GEARS/scLAMBDA by 6–20% on Perturb-seq [Littman 2025] | Single-gene KOs only; combinatorial (pair / drug × gene) unsolved [Gaudelet 2024; Klein 2025] |
| Perturbation effect direction (cosine) | Yes for essential genes | PRESAGE phenocopy recall@10 across K562 essential screens [Littman 2025] | Non-essential genes: weak effects, cell-line-specific, no priors |
| Temporal dynamics within a cell | Partially | RNA velocity (La Manno 2018 → Bergen 2020/2021); pseudotime trajectories | 7 open questions still listed by Bergen 2021 (§10.6); time-variable kinetic rates not solved |
| Single-cell translation efficiency | Partially | scRibo-seq [VanInsberghe 2021] — 3,276-cell RPE-1 FUCCI demonstrates cell-cycle resolved codon-level pausing | Single-nucleus velocity assumptions unverified; scaling to thousands of cells × thousands of conditions open |
| Multimodal pretraining | Early stage | scGPT multimodal variants; scLDM exchangeable across modalities; Cui 2025 specifies but does not deliver | DNA + RNA + protein + spatial on same cells effectively absent |
| Cross-modal generation (mRNA → protein) | Aspirational | Cui 2025 Fig 4a proposes; no general implementation | Requires paired data at scale |
| Spatial / tissue-level virtual cells | Camp-specific (Gim 2025 fetal cortex) | Gim 2025 — queryable in-silico map (GW8–26) of 953 matrisome genes across three temporal windows | Transcriptome-only; missing PTMs / spatial proteomics; one tissue [Gim 2025] |
| Patient-specific digital twin | No | Bunne 2023 Box 2 aspirational vignette [Katsoulakis 2024; Rajewsky 2020] | Requires all prior rows to work, *plus* longitudinal patient data |
| Mechanistic mammalian whole cell | No | None | Karr 2012 stopped at *Mycoplasma*; mammalian scale prohibitive |
| Causal (vs associational) perturbation prediction | No | CINEMA-OT [Dong 2023] — causal OT framing; no general solution | Counterfactual identifiability under unobserved confounding open |
| Combinatorial perturbation prediction | No | Salt & Peper [Gaudelet 2024], CellFlow [Klein 2025] sketch | Combinatorial space intractable [Bunne 2023] |
| Uncertainty quantification on cell-FM outputs | Partial | SelfCheckGPT [Manakul 2023]; Yin 2023; Tian 2023 are LLM-only | Cell-FM uncertainty calibration largely unexamined |
| Trust / fidelity benchmark suite | No | scIB, scGraph, OpenProblems, DREAM — all partial | Bunne 2023's "comprehensive, adaptable benchmarking framework" not yet built |

The honest summary: virtual-cell components exist; a virtual cell does not.

---

## 10.6 Open challenges

Six families of open problems recur across the corpus. Each is on the critical path between today's components and a meaningful virtual cell.

### Temporal dynamics

RNA velocity [Bergen 2021] supplies the most explicit list of unsolved problems within the temporal-dynamics camp. As of May 2026, the seven open questions are:

1. **State-variable and time-variable kinetic rates** — how to identify them from snapshot-only data, given that the standard velocity formulation assumes constant α/β/γ. Pseudotime priors or optimal-transport constraints are required.
2. **Stochastic / non-deterministic RNA velocity** — a distribution over directions per cell, supporting bifurcation analysis rather than a single arrow.
3. **Joint inference of velocity + gene-regulatory network** — currently fully decoupled.
4. **Robust two-modality batch correction** for velocity — open.
5. **Intronic-read accuracy improvements** — "intronic reads are only noisy approximations of nascent transcription" [Bergen 2021].
6. **Single-nucleus velocity** — assumptions of constant degradation and constant nuclear export not verified.
7. **Gene-selection / projection bias** — joint latent representations + factor models to disentangle cell-cycle from differentiation in projected vector fields.

The core RNA velocity ODE (Bergen 2021, Box 1) makes the difficulty explicit:

```
du/dt = α(t) − β(t) u
ds/dt = β(t) u − γ(t) s
```

with the curvature signal defined by `κ = β γ / (γ + β)²` and detection power scaling as `s_steady · u_steady` — i.e. parameter identifiability collapses when rates vary in time or when expression is low [Bergen 2021]. Any virtual cell that claims temporal dynamics inherits this identifiability problem.

**[Caption]** *Bergen 2021, Fig 4 — Conceptual future directions.* (A) Modulations of transcription, splicing, and degradation rates by more complex mechanisms (transcriptional bursts, alternative splicing, mRNA-stability regulation) imply extended kinetic models with time- and state-variable rates. (B) Stochastic variability may be leveraged to capture bursting, improve parameter identifiability and reveal heterogeneity in kinetic rates informative for cell-fate decisions. (C) The model can be extended to describe regulatory interactions along transitions, not just the transitions themselves. (D) Other molecular moieties — protein, metabolically-labelled mRNA, cytoplasmic mRNA, chromatin state — can be incorporated; the statistical signal is determined by the ratio of decay rates of the two modalities.

### Cell–cell interactions

The cell-FM literature treats single cells as i.i.d. samples. Real tissues are not i.i.d.; cell–cell interactions are mediated by ligand–receptor signalling, contact-dependent juxtacrine signalling, secreted morphogen gradients, and tissue-mechanical forces. Spatial-omics modalities (Visium, MERFISH, Stereo-seq, CosMx — covered in §03) supply the data; the modelling stack is immature. CellPhoneDB-style ligand-receptor scoring, NicheNet-style downstream-target inference, and recent graph-neural-network approaches all exist but no general framework treats a cell's embedding as conditioned on its neighbours. A virtual cell of an *isolated* cell is a contradiction in terms.

### Out-of-distribution perturbations

Demonstrated capability is in-distribution: held-out (cell type × perturbation) combinations seen in the marginals, evaluated on the joint. Truly out-of-distribution perturbations — drugs not in the training set, gene targets without a single training example, novel disease states — remain hard. PRESAGE [Littman 2025] addresses this partly by mapping perturbations into a knowledge-source embedding space where unseen perturbations land near related seen perturbations, but the failure mode for non-essential genes (weak effects, cell-line-specific, no priors) remains [Littman 2025]. The loss function itself is implicated: MSE biases toward large-effect perturbations; alternative losses (e.g. effect-size-normalised, direction-only, or contrastive over perturbation pairs) may help [Littman 2025].

### Causality

Most current cell-FMs are correlational. A virtual cell that predicts a counterfactual ("what would this hepatocyte's expression be if PPP6C were knocked out?") needs causal structure. CINEMA-OT [Dong 2023] frames this as causal optimal transport; CellOracle [Kamimoto 2023] uses GRN priors. Neither solves the general identifiability problem under unobserved confounding. Bunne 2023's open-question framing ("how to build trust in their competence and fidelity") becomes a question about causal validity once the perturbation use-case is in play.

### Multi-scale composition

Bunne 2023's first roadblock — atomic → molecular → cellular → histological — remains unaddressed. AlphaFold gives us atomic-resolution protein structure; ESM/RoseTTAFold extend to function; cell FMs give us cellular-state embeddings; spatial omics gives us tissue-level context. No 2025 system *composes* these scales. The non-linear cross-scale transformations Bunne 2023 calls out (e.g. how a missense variant at the atomic scale propagates to tissue-level phenotype) require a chain of conditional models with calibrated uncertainty at each link — not a single end-to-end model.

### Trust, calibration, evaluation

Across every camp, the loudest open problem is the one Bunne 2023 names first:

> "A more important question for the development of AI Virtual Cells may not be 'How to build them?', but rather 'How to build trust in their competence and fidelity?'" [Bunne 2023]

Operationally: comprehensive benchmarking [Wang 2025], objective-human-agnostic metrics [Cui 2025], factuality grounding [Cui 2025], uncertainty admission [Manakul 2023; Yin 2023; Tian 2023], reproducible effect-size shrinkage [Love 2014], and explicit calibration against domain experts. The §06 evaluation rubric (scIB + scGraph + perturbation recovery) is the right starting point for this layer, but it is *only* a starting point.

### Compositional and statistical hazards inherited from upstream

A virtual cell is only as good as its training data; the integration-stats literature [Quinn 2017; Li 2017; Love 2014] supplies the running list of hazards that propagate up the stack:

- **Spurious associations.** Count-compositional data violate the positive-real assumption of CoDA at low counts; a virtual cell trained on naively-normalised counts will reproduce and amplify these artefacts [Quinn 2017].
- **Zero handling.** propr defaults to multiplicative replacement with 1; the authors call this an open research problem [Quinn 2017]. How a cell-FM treats zeros (mask token? imputation? zero-inflated likelihood?) is consequential and largely unexamined.
- **Proportionality hypothesis testing.** Heteroscedastic variance invalidates Fisher z-transformation; no canonical FDR for proportionality networks exists [Quinn 2017].
- **Embedding evaluation brittleness.** Classification accuracy depends on training proportion; few-shot evaluation reveals robustness differences high-proportion evaluation misses; WB-ratio assumes discrete clusters when real biology may be continuous [Li 2017].
- **Pathway-prior incompleteness.** IntPath and analogous knowledge bases cover only a subset of genes; the completeness problem propagates [Li 2017].
- **Implausible null hypotheses.** Due to high interconnectedness, the standard `H₀: LFC = 0` is, strictly speaking, wrong for most genes [Love 2014]. Threshold testing (`|β| ≤ θ`) brings statistical significance into line with biological significance — a direction multi-omics integration must follow.
- **Reproducibility of effect sizes.** Even with shrinkage, half-split reproducibility of top-100 LFCs in well-powered datasets is ~81%, not 100% [Love 2014]; any virtual cell built from such estimates inherits the residual 19% variance as real-biology-mistaken-for-noise.

### Open questions specific to cross-modal extension

[George 2023] and [Deutsch 2024] surface a few cross-modal open questions that route directly into the virtual-cell programme:

- Manual curation cannot keep pace with publication rate; automated INSDC-format (ENA/SRA/DDBJ) → MAGE-TAB conversion via ENA-API scripts and community-submitted ontology-mapped MAGE-TAB are proposed but not yet operational [George 2023].
- Single-cell proteomics still requires specialised instrumentation → low penetration. Tissue-based absolute quantification via large-scale TMT + LFQ [Wang 2023 *Proteomics*] is the present compromise.
- DDA → DIA transition in proteomics is ongoing; missing-value handling improving; methods for representing DDA TMT-labelled data as baseline data only recently developed [Wang 2023 *Proteomics*].
- Is a *peptide-detected protein* the same biological entity as a *protein-coding gene*? GENCODE's pragmatic answer is "not necessarily" — protein detection ≠ inferred biological function [Deutsch 2024]. For virtual cells / TE modelling: a TE model can predict translation without committing to functionality.
- How should HLA-I-only ncORF evidence be incorporated into reference annotation given its biomedical relevance for cancer immunotherapy / autoimmunity / Mendelian disease [Deutsch 2024]?
- How to integrate transcriptome with proteome + glycome + spatial proteomics for ECM-rich tissues where PTMs dominate function [Gim 2025]?
- When do classical methods (pseudobulk DESeq2, NetMHCpan, motif matchers) outperform foundation-model embeddings? Empirically: when the question is interpretable, the gene set is bounded (e.g. matrisome = 1,027), and donor *n* is small.

### Cross-modal validation pattern that should be adopted

A pattern recurs across the corpus when claims are reference-grade rather than exploratory:

- **Discovery** in modality A (Ribo-seq translation events; scRNA cell-type-specific genes).
- **Orthogonal validation** in modality B (immunopeptidomics; immunofluorescence at protein level).
- **Mechanistic anchoring** via modality C (ChIP-Atlas / IReNA epigenetics; NetMHCpan / evolutionary conservation).
- **Manual curation** as the final gate when stakes are reference-grade annotation.

The Deutsch-style Tier system [Deutsch 2024] is, at heart, a calibrated cross-modal confidence schema — and exactly the kind of schema that should wrap any virtual-cell output that claims context-dependent prediction. Delta-te outputs included.

---

## 10.7 Where the delta-te project fits in the virtual-cell programme

Delta-te is a Manipulator Virtual Instrument in Bunne 2023's vocabulary [Bunne 2023]: it consumes a Universal Representation (a transcript-sequence embedding from an RNA-level FM like RNA-FM / UTR-LM / Saluki, optionally a cellular UR for context conditioning per §09) and emits a context-dependent TE prediction. It is one node in the central-dogma graph that a virtual cell would need to evaluate to predict protein abundance from genome sequence.

**Scope honesty.** Delta-te is *not* a virtual cell. It predicts one biological output (TE) over one biological input (mRNA sequence), conditioned on one auxiliary input (cell-state vector). It does not simulate transcription, splicing, transport, degradation, post-translational modification, secretion, or any cell-level process beyond the ribosome's occupancy of the CDS. Calling delta-te a virtual cell would be a category error.

**Where delta-te fits well.** The TE node is a natural Manipulator VI because:

1. **Bunne's spec is met.** Delta-te takes (cellular UR, molecular UR) as input and emits a perturbed-state prediction (the *post-conditioning* TE). This is the exact UR + VI architecture Bunne 2023 endorses.
2. **The data are available.** Bulk and single-cell Ribo-seq supply ground-truth labels [VanInsberghe 2021 + the cited Ribo-seq corpora in §07]. Bulk RNA-seq supplies cell-state context [George 2023]. scRibo-seq supplies cell-resolved ground truth at the codon-occupancy level [VanInsberghe 2021].
3. **The cis-trans split is empirically forced.** §09 lays out why a pure-sequence model cannot represent cell-cycle-dependent or stress-dependent TE; the cell-context vector is structurally necessary.
4. **The evaluation rubric is well-defined.** §06 supplies scIB + scGraph + perturbation-recovery for the cell-state arm; sequence-FM evaluation (held-out genes, held-out organisms, held-out perturbations) supplies the sequence arm. Mean-centred cosine [Littman 2025] is the right contrastive metric for the differential / delta-TE objective.

**Where delta-te inherits virtual-cell open problems wholesale.**

- **Combinatorial perturbation space.** A predicted TE for an unseen (sequence, cell-state) pair is exactly the OOD combinatorial-perturbation problem Bunne 2023 flags as intractable [Bunne 2023].
- **Causality.** A *useful* delta-te output is a counterfactual: "this sequence would translate at *this* efficiency *if* the cell were in *that* state." That is a causal claim; it inherits CINEMA-OT-style identifiability concerns [Dong 2023].
- **Trust and fidelity.** Bunne 2023's lead open question applies unchanged. A delta-te prediction must come with a calibrated uncertainty estimate, must admit when it does not know, must be grounded in training data, and must be defensible against the "deep models lose to linear baselines" critique [Ahlmann-Eltze 2024 / Littman 2025].
- **Cross-modal extension.** The long-arc target is mRNA → protein abundance, which requires composing delta-te with degradation models, translation-rate models, and stability models. Bergen 2021's framework generalises to (mRNA, RPF) modality pairs; the "translational velocity" extension is a natural next step.
- **Multimodal pretraining hazards.** Every Cui 2025 obstacle — paired-data scarcity, compute, evaluation paradox, interpretability, ethics — applies to a delta-te-style Manipulator VI as soon as it is trained jointly with a cellular UR.

**Concrete delta-te modelling implications synthesised from this section.**

1. **Use scRibo-seq as ground truth** where cell-resolved TE matters [VanInsberghe 2021].
2. **Condition TE on (sequence, cell-state context).** Cell-cycle phase is a confirmed effect-modifier (1.5× on GAA pausing) and should be in `c` [VanInsberghe 2021].
3. **Codon-context matters at local-window resolution.** Adjacent identical codons drive pausing (e.g. tandem CGC in H3C2) [VanInsberghe 2021].
4. **Cell-state can be inferred jointly.** RPF-per-CDS counts alone identify 8 cell-cycle clusters [VanInsberghe 2021] → in unsupervised tissue contexts, the model can infer cell state and TE jointly without explicit FUCCI markers.
5. **scLDM-style exchangeable VAEs are the right scaffold for the cellular UR side.** Drop-zero embedding handles ~10k unique reads/cell sparsity; permutation-invariance over the gene set is the right inductive bias; Negative-Binomial decoder appropriately models overdispersion [Palla 2025].
6. **Classifier-free guidance over (cell type, perturbation, cell-cycle phase) is the right conditioning architecture** [Palla 2025] — directly applicable to a delta-te-aware generative cell model.
7. **Cross-modal velocity is the long-run target.** A "translational velocity" model — relating ribosome footprint counts to their transcript-count predecessors — is the natural generalisation Bergen 2021 sketches.
8. **Manipulator VI framing per Bunne.** Delta-te should be reported and evaluated as a Manipulator VI on top of a cellular UR + a molecular UR, not as a standalone sequence-to-scalar map.

**Concretely, delta-te should not over-claim.** It is one slice of cell state — the translation slice — and it is a useful slice precisely because it is bounded. The honest framing in any delta-te paper is: "a context-conditioned predictor of translation efficiency, intended as a building block of a virtual cell, evaluated against the §06 rubric, with the cell-context arm sourced per §09 and the cross-modal failure modes per §07."

---

## Cross-references

- **§06 — Cell embeddings and evaluation metrics.** The trust/fidelity open question (§10.6) is operationalised by the scIB + scGraph + perturbation-recovery rubric and the Islander warning [Wang 2025]; any virtual-cell or virtual-cell-component claim is empty without §06's evaluation stack.
- **§08 — Multimodal foundation models for cells.** Camps 1 and 4 of §10.1 *are* the FM family tree of §08; the architectural decisions there (tokenisation, modality coverage, discriminative vs generative) determine which open problems of §10.6 a given system inherits.
- **§09 — Application to delta-te: multi-omics conditioning for context-dependent TE.** §10.7's positioning of delta-te as a Manipulator VI directly continues §09's three-strategy conditioning architecture (curated trans-factor vector / pretrained cell-state embedding / joint multimodal training).
- **§05 — Temporal dynamics, RNA velocity, pseudotime.** The seven Bergen 2021 open questions surfaced in §10.6 are detailed there; the kinetic ODE machinery is the spine of any temporal virtual-cell claim.
- **§07 — Cross-modal bridges: translatomics, proteogenomics.** The Tier-system cross-modal validation pattern of §10.6 is developed there, and is the right wrapper for delta-te predictions when they touch protein-level claims.

---

## Citation index

Primary: `[Bunne 2023]` AIVC roadmap; `[Cui 2025]` *Nature* 640:623–633 MFM perspective; `[Palla 2025]` scLDM; `[Littman 2025]` PRESAGE *Science*; `[Wang 2025]` Islander/scIB/scGraph; `[George 2023]` Expression Atlas/SCEA; `[VanInsberghe 2021]` scRibo-seq *Nature*; `[Bergen 2021]` RNA velocity *Mol Syst Biol*; `[Karr 2012]` first whole-cell *Cell* 150:389. Secondary: `[Thiele 2009]`, `[Stevens 2023]`, `[Maritan 2022]`, `[Ahn-Horst 2022]` mechanistic heritage; `[Liao 2023]` pangenome; `[Quinn 2017]` propr; `[Li 2017]` SCRL; `[Love 2014]` DESeq2; `[Norman 2019]`, `[Cleary & Regev 2020]` combinatorial perturbation; `[Liu 2024]` KAN; `[Manakul 2023]`, `[Yin 2023]`, `[Tian 2023]` LLM uncertainty; `[Bommasani 2023]` FM Transparency Index; `[Hu 2021]` LoRA; `[Pfeiffer 2020]` adapter-transformer; `[Debus 2023]` electricity reporting; `[Dong 2023]` CINEMA-OT; `[Kamimoto 2023]` CellOracle; `[Roohani 2024]` GEARS; `[Lotfollahi 2019, 2023]` scGen/CPA; `[Hetzel 2022]` chemCPA; `[Piran 2024]` biolord; `[Hao 2024]` xTrimoscFoundation-α; `[Klein 2025]` CellFlow; `[Joung 2023]` TF atlas; `[Wenkel 2025]` TxPert; `[Gaudelet 2024]` Salt & Peper; `[Ji 2024]` Prophet; `[Istrate 2024]` scGenePT; `[Wang 2024]` scLAMBDA; `[Chen & Zou 2024]` GenePert; `[Miladinovic 2025]` LPM; `[Katsoulakis 2024]`, `[Rajewsky 2020]`, `[Alix-Panabières & Pantel 2021]` digital-twin framing; `[Mason 2011]`, `[Fischbach 2013]`, `[Bashor 2022]` cell-therapy; `[Schwartzberg 2017]`, `[Aebersold 2018]` precision oncology; `[Deutsch 2024]` GENCODE protein-detection; `[Gim 2025]` fetal-cortex matrisome atlas; `[Wang 2023 *Proteomics*]` DDA TMT.
