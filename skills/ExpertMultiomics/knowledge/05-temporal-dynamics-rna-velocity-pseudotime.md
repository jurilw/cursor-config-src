# 05 — Temporal dynamics: RNA velocity, pseudotime, trajectory inference

## Executive summary

Most omics data is steady-state by construction — a single-cell suspension is fixed, the cells are lysed, and what comes out is a snapshot of mRNA (or ribosome occupancy, or protein) at one instant. But the biology Omi cares about — differentiation, cell-cycle progression, response to perturbation, translation-rate changes — lives at faster timescales than the readouts that sample it. RNA velocity, pseudotime, and trajectory inference are three families of methods that try to recover dynamics from static data: velocity reads kinetic signatures out of the spliced/unspliced ratio inside a single sample [Bergen 2021]; pseudotime orders cells along an inferred progression axis [VanInsberghe 2021; Gim 2025]; trajectory inference stitches the two into branching lineage trees. Each method makes stringent assumptions — constant kinetic rates, monotonic progression, no multi-process confounding — that fail with measurable frequency in real data. Omi's stance: every arrow on a velocity plot is a hypothesis under those assumptions, not a measurement; and the most interesting biological regimes (transcriptional bursts, cell-cycle/differentiation co-occurrence, terminal differentiation) are precisely where the assumptions break. For the delta-te project, the practical question is whether sc-Ribo + scRNA velocity can give *translation-rate* trajectories — a question we return to in §5.7.

---

## 5.1 The velocity equation

The RNA velocity framework rests on a per-gene kinetic ODE for the abundance of unspliced (`u`) and spliced (`s`) mRNA [Bergen 2021]:

```
du/dt = α(t) − β(t) u
ds/dt = β(t) u − γ(t) s
```

with `α(t)` the transcription rate, `β(t)` the splicing rate, and `γ(t)` the degradation rate. With initial conditions `s₀ = u₀ = 0` and constant rates, the analytical solution gives residuals whose **concavity** (for up-regulation) or **convexity** (for down-regulation) defines the kinetic signal. The **overall deviation from the equilibrium line** is

```
C = ∫ (residuals)
```

For a time-dependent transcription rate `α(t) = α(1 − e^{−λ_α t})`, the curvature becomes

```
C(λ_α) = C · [1 − βγ / ((β + λ_α)(γ + λ_α))]
```

From this expression three quantities of practical importance fall out [Bergen 2021, Box 1]:

1. `βγ / (γ + β)² · 1/(γβ)` — the **kinetic characteristic of statistical power** — "depends only on the unbiased rate parameters of splicing and degradation, ranging from 0 (straight line) to 1 (maximally pronounced curvature)."
2. `s_steady · u_steady` — the **detection power** — "important for practical settings as noise levels can be regarded as a function of expression levels."
3. "A gradual increase in synthesis rate through λ_α deflates the curvature pattern."

The characteristic timescale of the system is set by the splicing-degradation interplay, with `κ = βγ / (γ + β)²` controlling how much curvature the u/s phase-portrait carries.

> "statistical inference is limited to genes where splicing is faster or comparable to degradation, while a small ratio would yield straight lines rather than an interpretable curvature." [Bergen 2021]

The practical consequence is that **velocity can only be inferred for genes whose kinetics happen to live in the right regime**, and an unknown fraction of any transcriptome is silently uninformative.

### What positive and negative velocity actually mean

> "Positive velocity indicates a recent increase in unspliced transcripts (thus abundances being higher than expected in steady state) followed by upregulation in spliced transcripts. Conversely, negative velocity indicates down-regulation." [Bergen 2021]

This is a deviation-from-steady-state statement, not a derivative of observed spliced counts.

---

## 5.2 Stochastic vs deterministic vs dynamical estimation

There are two model families used to fit the ODE above [Bergen 2021]:

### Steady-state model (velocyto, La Manno 2018)

Velocity is the deviation of observed u/s ratio from an inferred steady-state ratio, estimated by linear regression on the lower/upper quantile cells. Two **central assumptions**:

- **common splicing rate across genes**;
- **presence of at least partial observation of steady-state expression levels in the sampled data**.

Failure modes when violated: heterogeneous subpopulations, no steady-state observed.

### Dynamical model (scVelo, Bergen 2020)

A likelihood-based fit that generalizes to transient systems by relaxing the steady-state assumption. It still assumes:

- a **deterministic, fully decoupled system of linear differential equations**;
- **constant kinetic rate parameters per gene**.

### Stochastic extensions

The natural next step is to fit a stochastic version of the same kinetics — bursting transcription with small-copy-number noise — and propagate per-cell uncertainty. Diffusion-based models (Haghverdi 2016) and Markov-chain transitions along expression manifolds (La Manno 2018; Bergen 2020; CellRank / Lange 2020 preprint) move the inference target from a deterministic *direction* per cell to a *distribution* of possible directions, which supports bifurcation analysis [Bergen 2021].

Omi's note: in practice the "scVelo flavours" are deterministic vs dynamical; *real* stochasticity is still an open research direction. The flag to watch is whether the projected arrow at a given cell is reported with any uncertainty — most pipelines do not propagate it.

---

## 5.3 Spliced/unspliced read assignment pitfalls

The velocity signal lives in the ratio of unspliced to spliced reads, which means it is exquisitely sensitive to how those two pools are *assigned* from raw alignments. The dominant pitfalls:

- **Intronic contamination.** "intronic reads are only noisy approximations of nascent transcription (Erhard et al, 2019) and approaches for improving this quantification would be helpful." [Bergen 2021]
- **Multimapping.** Reads that align to intron-exon boundaries or to multiple isoforms can be assigned to either pool depending on tool defaults, with no ground-truth label.
- **snRNA.** Single-nucleus protocols enrich for nascent (unspliced) transcripts by construction, distorting the u/s ratio relative to whole-cell scRNA-seq.

The downstream consequence is that the *same* dataset, processed through different aligners (velocyto vs kallisto|bustools vs alevin-fry vs STARsolo), can produce different velocity arrows. The model assumes the input ratio is biological; in practice a non-trivial fraction is bookkeeping.

### Multi-modal alternatives to intronic reads [Bergen 2021]

Several proposed extensions sidestep the intron problem entirely:

- **Metabolic labelling** — scSLAM-seq (Erhard 2019), sci-fate (Cao 2020), Battich 2020 — directly tags newly synthesized RNA with a chemical mark (4sU → T-to-C conversion) so newly transcribed vs older RNA can be distinguished without relying on splicing status.
- **Capped, polyadenylated, degraded transcript fragments** as alternative pools that mark RNA age.
- **Spatial subcellular compartments** (MERFISH; Xia 2019) — nuclear vs cytoplasmic localisation as a proxy for transcript age.
- **Chromatin potential** (Ma 2020) and chromatin accessibility as upstream priors on transcription rate.

> "Ultimately, velocity estimation relies on accurate quantification of abundances. Experiments indicate that intronic reads are only noisy approximations of nascent transcription (Erhard et al, 2019) and approaches for improving this quantification would be helpful." [Bergen 2021]

---

## 5.4 Pseudotime methods

Pseudotime infers a one-dimensional ordering of cells along an inferred progression axis, without needing the kinetic ODE machinery. The three methods Omi encounters in this corpus:

### Monocle3 [Gim 2025]

[Gim 2025] uses **Monocle3 v1.3.7** with default parameters on the human fetal cortex matrisome dataset, setting **vRG (ventricular radial glia) as root cell-type**. LGALS3⁺HOPX_high cells map to *later* pseudotime than vRG/oRG/tRG/IPC — consistent with a more mature, astrocytic-committed state. Monocle3 builds a UMAP-on-PCA graph and traces principal-graph branches; appropriate when there is a clear root and a tree-shaped lineage. Failure mode: it will *always* return a graph, even on data with no underlying continuum, so the choice of root and the interpretability of branches is on the analyst.

### Diffusion pseudotime (DPT — Haghverdi 2016)

Random-walk distance on a kNN graph; appropriate for branching, non-circular lineages with a clear start. The diffusion-based framing was later extended into Markov-chain RNA-velocity transitions (CellRank / Lange 2020 preprint) [Bergen 2021].

### Slingshot

Principal-curve fitting through cluster centroids in low-dim space; appropriate when clusters are already pre-defined and the question is the order they connect in.

### GrandPrix for periodic processes [VanInsberghe 2021]

For the **cell-cycle** specifically — which is *cyclic* not branching — [VanInsberghe 2021] uses **GrandPrix** (v0.1, refactored for TF 2.3.1 + gpflow 2.1.1) with a **periodic squared-exponential kernel** applied to normalized + z-score-transformed RPF counts and mKO2/mAG FUCCI fluorescence index data.

Initialization protocol:
- 30 cells randomly chosen, ordered through fluorescence space using the **Concorde travelling-salesman solver** (v03.12.19);
- each cell's distance along the optimal path recorded;
- repeated **500,000 times**;
- the median path distance per cell initializes GrandPrix's cell ordering.

This produces an 8-cluster trajectory through (G1 → G1 → G1 → G1/S → S/G2 → G2 → M → G0), which closely follows the FUCCI fluorescence (mKO2-CDT1, mAG-GMNN).

The cell-ordering inference revealed **1,853 significantly differentially translated genes** across cell-cycle phases. [VanInsberghe 2021]

### When to use which

| Method | Topology | Needs root? | Appropriate when |
|---|---|---|---|
| Monocle3 | tree / graph | yes | clear developmental branches (e.g. fetal cortex) |
| DPT | branching, non-cyclic | yes | smooth differentiation with branching points |
| Slingshot | linear / branching | optional | pre-defined clusters, want connections |
| GrandPrix (periodic kernel) | cyclic | no | cell cycle, circadian, any closed-loop process |

Omi's note: choose the method whose topology matches the biology *before* looking at the result. Forcing a tree-shaped method onto a cyclic process produces an artefact that looks like a linear progression.

### Recovering trajectories from static embeddings [Li 2017]

A separate but related point: SCRL applied to the **Petropoulos 2016** human pre-implantation embryo dataset (1,529 single cells across embryonic stages E3–E7 from 88 embryos) recovered cells **ordered by developmental time** in the 2D projection, despite no time information being given to the model. Cells labeled E4.late and E5.early were interpolated correctly between E4 and E5, demonstrating that a static joint embedding can recover a temporal trajectory when the underlying signal is a continuous progression [Li 2017]. **Continuous developmental trajectories** are mixed up in lower-quality projections (PCA, t-SNE, ZIFA — which collapse the time-ordering) but are recovered when the embedding fuses gene-gene priors with cell-cell similarity. This is *implicit* pseudotime, where the ordering falls out of the embedding rather than being inferred by a dedicated trajectory algorithm.

### Pseudotime + regulatory-network integration [Gim 2025]

**Integrated Regulatory Network Analysis (IReNA) for LGALS3** [Gim 2025] is a worked example of how pseudotime gets composed with motif evidence. Workflow:

1. Pull TF motif data from TRANSFAC.
2. Extract motif-binding TFs.
3. Order cells in pseudotime; per-gene smoothed expression.
4. K-means cluster pseudotime-ordered TF expression.
5. Pearson correlation between TF and LGALS3 expression with threshold **|r| > 0.6**.
6. motifmatchr v1.28.0 against GRCh38 to detect candidate TF binding sites in the **−1,000 to +500 bp** window around LGALS3 TSS.
7. Intersect correlation + motif evidence → 23 candidate TFs in groups of activators / inhibitors with shared pseudotime expression.

Bridging epigenetics: **ChIP/ATAC integrative analysis** [Gim 2025] used histone marks from ChIP-Atlas. LGALS3 promoter/TSS is in *open* chromatin in frontal cortex; *H3K27me3* is enriched in neural progenitors (primed, repressed state); *H3K27ac* in astrocytes (active transcription). This bridges scRNA expression dynamics with epigenetic licensing.

---

## 5.5 Multi-modal velocity

Pure spliced/unspliced velocity is the first generation. The conceptual extensions are toward incorporating other dynamic readouts [Bergen 2021, Fig. 4D]:

- **Protein dynamics.** Modelling protein abundance alongside RNA increases the kinetic characteristic from **0.5 → 0.8** assuming 5× protein half-life — i.e. doubling the effective curvature signal in the phase portrait. This makes velocity inferrable for genes where the RNA-only signal is too small.
- **ATAC + RNA.** Chromatin accessibility (Ma 2020) gives an upstream regulatory prior — chromatin opens *before* transcription rises, so accessibility is a forward-looking signal for `α(t)`.
- **Metabolic labelling.** scSLAM-seq (Erhard 2019), sci-fate (Cao 2020), Battich 2020 — direct labelling of new transcription bypasses the splicing-rate detour entirely.
- **Spatial subcellular compartments.** MERFISH-style segmentation of nuclear vs cytoplasmic transcripts (Xia 2019) gives a direct measurement of the unspliced→spliced→exported pipeline.
- **sc-Ribo extension to translation dynamics.** Single-cell ribosome profiling [VanInsberghe 2021] adds the next layer: not just whether mRNA is changing, but whether *ribosome occupancy* on that mRNA is changing. In principle this gives a translation-rate counterpart to RNA velocity — but the ODE needs to be re-derived for the translation pipeline (mRNA → ribosome-loaded mRNA → protein → degraded protein), and the spliced/unspliced trick has no direct analogue. See §5.7.

### Foundation-model perspective on temporal extensions

[Cui 2025] frames the same problem from the multi-modal foundation model (MFM) side: temporal-state mapping is a key MFM capability, with a `<t+1>` prompt token for longitudinal generation. References include vector-field methods [Qiu 2022 Cell] and metabolic-labelling timing methods. The argument is that MFMs can recapitulate developmental trees and disease progression as **continuous (not discrete) cell-state trajectories** — and three capabilities follow:

- **contextualize** — place a cell in the continuum;
- **compare** — across modalities / conditions;
- **complete** — fill in a missing modality given partial observation.

[Littman 2025] does not address temporal dynamics.

### AIVC perspective on time-scale plurality [Bunne 2023]

The AI Virtual Cell (AIVC) framing makes the timescale problem explicit. The AIVC must "simulate the temporal evolution of alterations in cell states in response to both intrinsic or extrinsic factors, along with the resulting multicellular spatial arrangements." By modelling "the transient nature of the overall cell state and the continuous flux in cellular conditions, the AIVC could uncover previously unstudied trajectories in diverse dynamic processes like development, maintenance of homeostasis, pathogenesis and disease progression."

Biological processes span timescales from **picoseconds (fastest reactions) → 1 day (cell division) → years (tumour development) → decades (neurodegeneration)**. Universal cell atlases serve longer timescales (tissue formation); live-cell imaging is needed for shorter timescales.

Specific architectures for continuous-time dynamics flagged by [Bunne 2023]:

- **diffusion models** (Ho 2020 DDPM; Somnath 2023 Aligned Diffusion Schrödinger Bridges; Pariset 2023 Unbalanced Diffusion Schrödinger Bridge);
- **flow matching** (Lipman 2023 ICLR);
- **autoregressive transformers with linear attention** (Katharopoulos 2020).

Combined with time-lapse imaging (McDole 2018 — in toto imaging of post-implantation mouse development at single-cell level), gene-expression profiles (Macosko 2015; Klein 2015 droplet barcoding; Qiu 2024 single-cell time-lapse of mouse prenatal development from gastrula to birth), Manipulators can infer phenotypic progression from stem cell to differentiated cell, capturing influence of both genetic factors and environmental conditions through learned interpolations/extrapolations.

### Multivariate / GRN-coupled extensions [Bergen 2021]

Beyond modality, the next axis is coupling. **Multivariate models for system dynamics** couple gene-gene regulation, modelling expression of targets as a nonlinear function of TF activity (e.g. Hill kinetics). Current GRN inference methods are limited (Pratapa 2020), but RNA velocity *adds* partial GRN-recovery power (Qiu 2020, scribe). Joint inference of velocity + GRN is the long-term goal.

---

## 5.6 Failure modes

Bergen 2021 documents four failure modes (Fig. 2 + Fig. 3) that should be checked against every velocity result.

### (A) Multiple kinetic regimes — Dentate Gyrus

Genes Tmsb10, Fam155a, Hn1, Ntrk2, Meg3, Syngr1 show **multiple trajectories / slopes** in u/s phase space governed by different rates across subpopulations. E.g. the endothelial subpopulation in Tmsb10 yields *positive* velocity estimates indicating upregulation — but only because of a distinct slope from the main granule lineage. Constant-rate model conflates them. [Bergen 2021]

### (B) Transcriptional boost in erythroid maturation — gastrulation + human bone marrow

Genes Smim1, Hba-x, Klf1, Hbb show a **boost in expression** (likely a change in transcription rate) during erythroid maturation. The boost **incorrectly yields negative velocity estimates indicating down-regulation** — direction flips. Observed in mouse gastrulation (Pijuan-Sala 2019, Barile 2021) and human bone marrow CD34+ (Setty 2019). [Bergen 2021]

### (C) Fully mature cell types — 68k PBMCs (Zheng 2017)

Terminal / mature cell types (CD19+ B, CD8+ Cyt T, CD4+/CD25 Treg, CD4+/CD45RO+ Mem T, NK, CD14+ Mono, Dendritic, naïve T) show **arbitrary erroneous projected directions** even though three top-likelihood genes (NKG7, IGHM, GNLY) have noisy phase portraits without transient states.

> "the unexpected projected directions are likely due to velocities being estimated independently of noise levels and uncertainty in estimates not being propagated into the projection. A simulation of mature cell types further supports the possibility of false projections that are not seen in the ground-truth vector field." [Bergen 2021]

### (D) Complex kinetics — CD34+ cord blood hematopoietic cells (HSC → MEP/GMP/ELP)

CD99 and CD44 show "**simultaneous up- and down-regulation during their transition from HSCs toward different fates**" — unresolvable by current models. RBPMS shows "misleading concavity patterns where we would have expected a convex curve, causing a direction reversal not only gene-specific but even in the projected arrows" — explained by time-dependent degradation rates and confirmed via simulation. [Bergen 2021]

### Time-variable rates reshape curvature (Bergen 2021, Fig. 3)

Simulations show: with `α(t) = α_end − (α_end − α_0) e^{−λ_α t}` etc.,

- **Slowly increasing α(t)** deflates curvature → decreases statistical power.
- **Slowly increasing β(t)** (splicing) inflates curvature; **slowly decreasing β(t)** flips curvature (convex instead of concave) → yields *negative* velocities incorrectly interpreted as down-regulation; in worst case, flips projected arrows.
- **Slowly decreasing γ(t)** (degradation) inflates curvature; **slowly increasing γ(t)** flips it. The impact of time-dependent γ is the inverse of time-dependent β.

> "Experimental approaches that started elucidating time-dependent mRNA turnover reveal frequent modulation of kinetic rates in time (Battich et al, 2020)." [Bergen 2021]

This is the **central mechanism** by which constant-rate models silently produce wrong arrows.

### Cycling cells, multi-lineage, ambient noise — the practical triad

Stitching these four modes together, the practical failures Omi watches for are:

- **Cycling cells.** Cell cycle is itself a fast cyclic dynamic; when superimposed on a slower differentiation trajectory it produces apparent "rotation" in the velocity field that has nothing to do with lineage progression.
- **Multilineage / branching.** Multiple subpopulations with different kinetic-rate constants share the same gene, so the constant-rate fit is wrong everywhere (failure mode A).
- **Ambient noise.** Empty droplets and ambient RNA bias both u and s pools, but not symmetrically — and the velocity is in the ratio.

> "projections can be distorted due to multiple dynamic processes that occur simultaneously in a specific regime, such as cell cycle and differentiation." [Bergen 2021]

This is the canonical "cell-cycle nuisance" warning. [VanInsberghe 2021] inverts the framing — cell cycle is *itself* a signal of interest, and snapshot RPF data unambiguously resolve cell-cycle phase from translation counts alone (no FUCCI markers needed) — but the inversion only works when you're explicitly modelling the cycle (GrandPrix periodic kernel) rather than fitting it as nuisance.

### Embedding-level distortions [Wang 2025]

A separate failure mode lives at the embedding stage, before any trajectory algorithm runs. In the Fetal Lung Atlas analysis [Wang 2025], the original He 2022 study (Cell 185:4841 — *A human fetal lung cell atlas uncovers proximal-distal gradients of differentiation and key regulators of epithelial fates*) identified multiple subtypes of fibroblasts, each distinguished by different marker genes and spatial locations.

- The **original embedding preserves a continuum** between fibroblast subtypes (Fig. 1d, left); **Islander fully separates them into distinct islands** (Fig. 1d, right).
- Islander also disrupted the **developmental continuum** clearly observed in the original He 2022 study (Fig. 1f, left) but obscured by Islander (Fig. 1f, right). Color = developmental week, ranging from week 5 to week 20.
- Implication: "scGraph provides deeper insight into the preservation of continuous cell state transitions, lineage hierarchies and rare subpopulations that may be masked by overcorrections among batches." [Wang 2025]

The general principle: over-aggressive batch correction can flatten a developmental continuum into islands, making the downstream trajectory analysis impossible regardless of which method is used. The remedy is to choose embeddings whose evaluation explicitly preserves continuity, not just cluster separation. (See §02 on batch correction; §03 on spatial preservation.)

### Outstanding directions [Bergen 2021]

Four conceptual extensions are proposed (Fig. 4):

- **(A) Extended kinetic models** — state-dependent / time-dependent rates → require additional constraints (pseudotime prior, optimal-transport with marginal constraints in time-course measurements [Schiebinger 2019], or regularization).
- **(B) Stochastic, cell-specific models** — incorporate bursting transcription, small-copy-number noise, epigenetic priming. Diffusion-based models (Haghverdi 2016) and Markov-chain transitions along expression manifolds (La Manno 2018, Bergen 2020, CellRank/Lange 2020 preprint). Predicted benefit: move from a deterministic direction to a *distribution* of possible directions per cell, supporting bifurcation analysis.
- **(C) Multivariate models for system dynamics** — couple gene-gene regulation. Expression of targets modelled as nonlinear function of TF activity (e.g. Hill kinetics). Joint inference of velocity + GRN is the long-term goal.
- **(D) Multi-modal omics models** — beyond exonic/intronic (see §5.5).

---

## 5.7 What's needed for *translation* dynamics — the delta-te tie-in

The delta-te project is, at its core, a translation-dynamics question: given the mRNA pool of a cell, what is the *rate* at which each mRNA is being translated, and how does that rate change with state? RNA velocity offers a partial template, and the gaps tell us what's missing.

### The template and the gap

- RNA velocity reads kinetic state from the spliced/unspliced ratio at a single timepoint. The trick works because splicing happens fast enough that the ratio is a forward-looking signal on `α(t)`.
- For *translation*, the analogous signal would be the ratio of **ribosome-loaded mRNA to free mRNA**, or equivalently the ratio of **ribosome-protected fragments (RPFs) to total mRNA**.
- sc-Ribo [VanInsberghe 2021] gives RPFs at single-cell resolution. scRNA-seq gives total mRNA at single-cell resolution. The two can in principle be paired (same cell or paired clones) to give a per-cell translation-efficiency snapshot.

### What sc-Ribo + scRNA velocity could give

A translation-rate trajectory: for each gene, fit a kinetic ODE analogous to Bergen 2021's

```
dr/dt = β_translation(t) · m − γ_protein(t) · r
```

where `r` is ribosome occupancy and `m` is mRNA abundance, with `β_translation` the initiation rate and `γ_protein` the protein degradation (which is hard to observe in current sc-protocols and represents the binding constraint).

### The hard problems specific to translation dynamics

- **No "unspliced" trick.** The reason scRNA velocity works is that the splicing reaction is *internal* to the cell and observable in standard reads. The translation reaction does not leave a comparable fingerprint in a single sequencing channel — RPFs and mRNA come from different libraries.
- **Cell-cycle confound is the *signal*, not the nuisance.** [VanInsberghe 2021] showed 1,853 differentially translated genes across cell-cycle phases — exactly the regime where Bergen 2021 warns about distortion. The right framing is periodic-kernel pseudotime (GrandPrix-style), not branching trajectory inference.
- **Multimodal velocity is the natural fit.** [Bergen 2021] explicitly lists protein dynamics as raising the kinetic characteristic from 0.5 → 0.8 with 5× protein half-life. A sc-Ribo + scRNA + sc-protein pipeline would, in principle, give a much higher-curvature signal than RNA-only velocity — but the data is not yet available at scale.
- **MFM framing.** [Cui 2025]'s contextualize/compare/complete loop fits naturally: contextualise a cell in the translation-state continuum, compare to a perturbed condition, complete a missing modality (e.g. predict ribosome occupancy from scRNA alone, conditioned on context).

### What we'd want to build for delta-te

- A periodic-kernel pseudotime (cell cycle) layer on the sc-Ribo data, following [VanInsberghe 2021] (GrandPrix + FUCCI initialization).
- A per-gene translation-velocity model that treats `m` (mRNA) and `r` (RPFs) as the two-pool analogue of unspliced/spliced — with all of Bergen 2021's caveats imported wholesale.
- An explicit check, per gene, of whether `β_translation` and `γ_protein` are in the regime where the curvature signal is detectable (the `s_steady · u_steady` analogue from §5.1).
- A cross-modality sanity check against metabolic labelling (scSLAM-seq, sci-fate) where available.

The honest bottom line: translation dynamics from snapshot data is, at best, in the position scRNA velocity was in 2018 — a conceptual sketch with severe failure modes. The delta-te project's contribution should be to characterise *where* the assumptions hold, not to ship arrow plots and call it done.

### Temporal regulation in real data — fetal cortex matrisome as a worked example

A useful concrete example of temporal modelling without RNA velocity comes from [Gim 2025]. **Temporal partitioning into three developmental windows** is aligned to known cortical-development transitions:

- **Late first trimester: GW 8–12** — progenitor expansion.
- **Early second trimester: GW 13–19** — peak neurogenesis, oRG/tRG emergence, neuronal migration, early gliogenesis, cortical lamination.
- **Late second trimester: GW 20–26** — early gliogenesis, structural maturation.

Pseudobulk by `(donor × trimester)` → DESeq2 → DEGs.

**Temporal regulation finding.** All cell types show more *increasing* than *decreasing* matrisome genes over development. Non-neuronal lineages are the most positively-trending:

- **OPCs: 25 / 31 (80.6 %)** temporally regulated matrisome genes are *increasing*.
- **Endothelial: 17 / 20 (85.0 %)** temporally increasing.
- Endothelial temporally-up genes include COL4A6, PRELP, PCOLCE, NID1 — all vascular-basement-membrane assembly.

**Temporal markers per cell type (verbatim, top examples from Fig 4a).**

- NSC: ↑ TNC, LGALS3, TIMP3; ↓ FBLN1.
- IPC: ↑ MDK, CLEC11A, MEGF8; ↓ INHBB, CLEC2D, PLXNB1.
- Imm.GExN: ↓ S100A13, NCAN, PXDN; ↑ CCBE1, HCFC2, CTSF.
- M.GExN: ↑ MDK, SERPINE2, CBLN2; ↓ CRISPLD1, SEMA6A, SDC2.
- Unspecific neuron: ↑ CXCL12, SPARC, SFRP1; ↓ PRSS12, MFAP1, LTBP3.
- GABA IN: ↑ BCAN, C1QTNF3; ↓ CSTB, LGALS1, IGF1.
- Astrocyte: ↑ GPC1, NPNT, TGFB2, VEGFB; ↓ CLEC11A, CSPG5, S100B.
- OPC: ↑ CTSB, C1QB; ↓ NCAN, ANXA1, SPON2.
- Microglia: ↑ SPP1, LOXL1; ↓ NID1, NID2.
- Endothelial: ↑ WNT7B, NTN4, COL4A6; ↓ GPC3, SERPINH1, ADAMTS2.

**Temporal NDD risk-gene finding.** Many NDD-risk matrisome genes are predominantly enriched in *early-second trimester* across cell types. **NRG3 is enriched across *all* cell types in early-second trimester** — aligns with its roles in glial cell growth, excitatory synapse development, and neural plasticity (Zhang 1997; Muller 2018).

**No explicit RNA velocity** in [Gim 2025] — they use Monocle3 pseudotime instead. This is the practical pattern: when the developmental window is wide enough that biological time labels exist (gestational week), pseudotime is rarely the limiting step; trimester-binned pseudobulk + DESeq2 is sufficient and avoids all of Bergen 2021's velocity caveats.

**[Caption]** Fig 4 [Gim 2025]: Temporal dynamic signatures of matrisome genes in each cell type during cortical development. (a) Temporal expression patterns across cell types — each data point is one donor; best-fit line shows trend; top 10 increasing (red) and decreasing (blue) matrisome genes plotted, three most significant labelled per cell type across the three windows. (b) Bar graph of differentially expressed matrisome genes per cell type × developmental period (log2FC > 1, adj p < 0.05). (c) Heatmap of up to top 5 temporally-marker matrisome genes per period in astrocyte / GExN / NSC, plus GO enrichment of early-second-trimester markers against matrisome-gene background. DESeq2 negative-binomial GLM, two-sided Wald, BH FDR; effect = log2FC with 95 % Wald CIs.

**GO enrichment of early-second trimester matrisome markers (Fig 4c).**

- Astrocyte: cell morphogenesis (FBN2, FRAS1, ADAMTSL1, GPC5), axon development (NRG1, NRG3, FGF14).
- M.GExN: same morphogenesis + axon-development GO terms.
- NSC: axon development, neuronal migration and maturation (NRG3, ADAMTS17, NELL1, KY, PXDNL).

Across these GO categories: enriched terms include plasma-membrane-bounded cell projection morphogenesis, neuron projection morphogenesis, cell morphogenesis involved in neuron differentiation, axonogenesis, semaphorin-plexin signaling, ECM structural constituent.

**Tier-of-NDD-risk genes by cell type [Gim 2025 Fig 8].** tRG, astrocytes, OPCs, and endothelial cells show the highest numbers of matrisome marker genes associated with NDDs. ID exhibits the highest number of enriched matrisome marker genes across all cell types, with a particularly strong representation in endothelial cells. ASD-associated matrisome markers are predominantly enriched in non-neural cells. **SPP1** (ID risk) is microglia-specific (regulates structural integrity during brain development; Lawrence 2024). **COL4A1** (ID/EP/CP/neonatal haemorrhage risk) is endothelial-specific (Crouch 2022, fetal vascular development).

**[Caption]** Fig 8 [Gim 2025]: Cell type and temporally specific expression of matrisome genes associated with NDDs. (a) Bar graphs of number of matrisome marker genes per cell type associated with each NDD. (b) Volcano plot of differentially-expressed matrisome genes in microglia and endothelial cells; top 5 up and down NDD-associated matrisome genes labelled. (c) Heatmap of up to top 5 NDD-associated matrisome genes per cell type. (d) Heatmap of up to top 5 NDD-associated matrisome genes across the three developmental periods in all cell types. DESeq2 negative-binomial GLM, two-sided Wald, BH FDR.

---

## Cross-references

- **§02 — Single-cell methodologies and limits.** The static-snapshot framing, dropout, and embedding quality issues that velocity and pseudotime inherit. See particularly the SCRL / Petropoulos 2016 recovery of developmental time from a static embedding [Li 2017], and the snapshot-limitation quote from [Bergen 2021] that motivates everything in this section.
- **§07 — Foundation models for cells.** The MFM framing of contextualize / compare / complete [Cui 2025], and the `<t+1>` token for longitudinal generation, all sit downstream of the trajectory-inference problem set up here. The AIVC timescale taxonomy [Bunne 2023] also belongs to that section in its broader programme statement.
- **§09 — Delta-te integration.** This is where §5.7 cashes out: the sc-Ribo + scRNA velocity sketch for translation-rate trajectories needs to be specified as a concrete pipeline (preprocessing, periodic-kernel pseudotime, two-pool ODE fit, multi-modal sanity checks against metabolic labelling). The translation-velocity ODE is conceptually parallel to Bergen 2021's, but the assumption checks have to be re-derived gene-by-gene.
