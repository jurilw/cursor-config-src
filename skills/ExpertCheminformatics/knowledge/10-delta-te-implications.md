# 10 — Delta-te Implications

This section covers Mol's chemistry/structure-based recommendations for delta-te. Part 10 of 10.

## AlphaFold-family predictions in the delta-te pipeline

- Protein-side (for RBPs, if needed): use AlphaFold2 — Apache 2.0, open weights, pLDDT reliable, production-ready (Jumper2021).
- AF3 only if ligand/RNA complex co-folding is required; be aware commercial use is blocked (server-only tier) (Abramson2024).
- RNA single-chain: prefer RhoFold+ over AF3 — ~0.14 s inference, no MSA search, outperforms AF3 on RNA-Puzzles, CASP15 natural targets, and new-PDB set (Shen2024).
- RhoFold+ additionally exports RNA-FM embeddings (23.7M-sequence RNA LM) directly usable as nucleotide-level features for delta-te (Shen2024, Chen2022).
- RNA-FM standalone is a candidate for delta-te TE embedding initialization — 12-layer transformer, 23.7M RNA seqs pretraining (Chen2022).
- Long RNA (>800 nt, full mRNA): only AF3 is capable today, but reliability is limited to ribosomal-family homologs (Abramson2024, Bernard2024).
- For non-ribosomal 5'/3' UTR structure, no production-grade single-shot predictor exists — hybridize AF-family with 2° structure tools (RNAfold, ContraFold, UFold) + fragment assembly.
- Orphan/synthetic RNA (delta-te's design regime): all current predictors fail — structural validation of generated sequences requires experimental probing (SHAPE, DMS) or slow physics-based methods (SimRNA, RNAJP) (Bernard2024).
- AF single-state limitation: will miss induced-fit pocket expansions and alternate conformations; consider AF-Cluster, AF2-SS, or ligand-co-folding (AF3, Chai-1) when large conformational change is expected (DiazHolguin2024).

## CoBRA as off-target-pocket screener on generated sequences

- CoBRA is sequence-only → plug-compatible with any delta-te generated RNA; no structure-prediction step needed. Chain limit ≤161 nt fits UTRs and most cis-elements (CoBRApaper).
- Use CoBRA as a "cryptic ligand-pocket" screen on generated mRNA UTR variants — flag sequences whose 5'/3' UTR encodes predicted small-molecule binding sites (potential off-target drug interactions or unintended riboswitch behavior).
- Use CoBRA to validate designed aptamers / engineered riboswitch UTRs — does the sequence actually encode a pocket for the intended ligand? Default to RiNALMo+BCE (M3) for generalizability.
- Avoid CoBRA for metal-binding site design (accuracy 0.2–0.65) — use MetalionRNA or structure-aware methods instead.
- Avoid CoBRA for inter-chain / RNA-dimer binding interfaces — input is single chain only.
- Caveat: CoBRA positives are dominated by structured ncRNA classes; false-positive rate on plain mRNA UTRs is unknown.
- UTR-pretrained LMs (UTRLM) underperformed on binding-site prediction — do NOT conflate "UTR LM" (good for TE) with "structural RNA LM" (good for pockets).

## Validation workflow — AF-first drug-discovery template (TAAR1)

- If delta-te designs protein-binding modules (targeted LNP-displayed ligand, small-molecule-responsive protein switch), adopt the DiazHolguin2024 pipeline:
  1. Generate 1000 AF2 models at default settings.
  2. Retrospectively enrich with known actives + DUD-E decoys; score LogAUC and EF1%.
  3. Pick top-percentile ensemble of 5 models.
  4. Dock ≥1M compounds with DOCK3.7; cluster; visually inspect top 2000.
  5. Purchase ~30 compounds; set 50%+ experimental hit rate as success bar.
- Target-selection rules: (a) known actives available (enrichment-guided model picking), (b) buried pocket (aminergic GPCR-like), (c) pocket residues at AF pLDDT >90 (DiazHolguin2024).

## Production-vs-research tier for each tool

- AF2 — production: open (Apache), open weights, commercial OK, minute-scale (Jumper2021).
- AF3 — research/server tier: non-commercial weights, server-only early release, ~5 min; best for long ribosomal RNA + ligand/RNA complexes only (Abramson2024).
- RhoFold+ — production for RNA single-chain: open code + weights, <1 s, best single-chain accuracy (Shen2024).
- RNA-FM — production-usable for embeddings (Chen2022).
- AIchemy_RNA2 / BRiQ — research only: partial code, human-in-loop, hours per target; best CASP15 with expert assistance.
- trRosettaRNA — academic/server, minute-scale, mid-tier accuracy.
- RoseTTAFold2NA — academic, minute-scale, mid-tier; handles complexes.
- SimRNA / RNAJP — academic, hours–days, poor on long RNA.
- CoBRA (RiNALMo+BCE, M3) — research-grade screener; sequence-only, single-chain ≤161 nt.

## Licensing / commercial-use constraints

- AF3: server-only at launch; weights released under non-commercial license → cannot be embedded in a commercial delta-te product pipeline (Abramson2024).
- AF2: Apache 2.0, full commercial use OK (Jumper2021).
- RhoFold+: open code + weights; verify MIT/Apache terms in repo before shipping (Shen2024).
- RNA-FM: open, usable for commercial embedding features (Chen2022).
- AIchemy_RNA2 / trRosettaRNA / RoseTTAFold2NA / SimRNA / RNAJP: academic-only or partial — not deployable in a production pipeline.

## Uncertainty flagging for generated sequences

- Use pLDDT / pTM as first-line confidence; RhoFold+ pLDDT vs r.m.s.d. R² = 0.607 — calibrated enough for flagging (Shen2024).
- MSA sparsity is a known failure mode; RNA-FM embeddings partially rescue MSA-poor targets but Bernard2024 argues MSA-dependence is a fundamental blocker for orphan/designed RNA — delta-te sequences should be flagged as high-uncertainty by default.
- CoBRA trails structure-aware methods on strict structure-split benchmarks (AUROC 0.605–0.657 vs 0.671–0.776) — sequence-LM embeddings may not suffice when delta-te sequences fall outside RiNALMo/ERNIE-RNA training distribution (both ncRNA-heavy); add calibration / conformal prediction for novel synthetic UTRs.
- AF single-conformation bias: flag predictions for targets with known conformational plasticity (DiazHolguin2024 missed Ralmitaront-like cavities).
- Reproducibility caveat: AF3 server outputs are not identical to local runs; downstream metrics may shift when weights are released — version-pin any AF3-derived features (Bernard2024).

## Transfer lessons from protein → RNA (informs delta-te design choices)

- Self-distillation (AF2 Uniclust30 → 350k pseudo-labels) is mandatory when labels are sparse; RhoFold+ applies it (Jumper2021, Shen2024).
- Language-model pretraining on unlabelled sequences (RNA-FM on 23.7M seqs) compensates for MSA sparsity on orphan/designed RNA (Chen2022).
- Triangle-inequality constraints in pair representations generalize from protein to RNA (Shen2024).
- Confidence-head calibration (pLDDT/pTM) transfers cleanly.
- What does NOT transfer: rigid backbone frames — RNA has 6 torsions + sugar pucker, motivating AF3's diffusion + direct atom-coord approach (Abramson2024).
- Corpus scale and diversity matter more than architecture depth: RiNALMo / RNA-FM / ERNIE-RNA (>20M ncRNA seqs) dominate; small-corpus RNABERT loses to UTR models.

## Open questions / conflicts to track

- AF3 vs RhoFold+ ranking: Bernard2024 ranks AF3 "best overall"; Shen2024 shows RhoFold+ beats AF3 by ~2.2 Å on new-PDB and ~3.4 Å on CASP15 single-chain — resolution depends on test-set composition (ribosomal-heavy vs diverse single-chain).
- Does CoBRA generalize to non-natural delta-te-designed RNA? Unknown. What is its false-positive rate on scrambled UTRs (specificity floor)? Unknown.
- Can CoBRA + structure-aware methods be ensembled for best-of-both delta-te validation?
- AF-based SBVS: pLDDT threshold below which the workflow fails is unknown (>90 in pocket works; lower untested) (DiazHolguin2024).
- Are AF3 or Chai-1 (ligand-co-folded) a strict improvement over AF2 + ensemble-docking for orphan targets? Not answered.
- DiazHolguin2024 (60% prospective hit rate) contradicts the Karelina2023 / Zhang2023 / DiazRovira2023 / Scardino2023 consensus that "AF is not suitable for SBVS" — prospective evidence overrides retrospective pessimism at least for TAAR1.
- CoBRA (sequence-only) beats structure-aware ZeSTa on average but loses on TE18 and on RNABind structure-split — the "winner" depends on eval protocol.
