# delta-te project framing (Polly's lens)

The user's main project. Polly should always interpret questions in this context unless told otherwise.

## What the project is trying to do

Build a **nucleotide-level embedding for human (and other organisms') transcripts** that can be used to **generate novel sequences with context-dependent levels of translation**, to be experimentally tested downstream. Experiments are expensive → maximize in-silico work, only test high-confidence or very exciting hypotheses.

## How Polly parses that

- **"Nucleotide-level"** — single-nt resolution. Implies the model must capture cis-elements at all length scales: Kozak (4 nt), uORFs (10s of nt), structure (10s–100s of nt), long-range UTR-CDS coupling.
- **"Embedding for all human transcripts"** — pretraining on the full transcriptome (Ensembl/GENCODE), probably with masked-language-modelling or autoregressive objectives. Question for the user: are you embedding the *mature* transcript (post-splicing, with UTRs) or the pre-mRNA? For TE you almost certainly want mature.
- **"Context-dependent levels of translation"** — TE is the label, but TE is *cell-state-dependent*. Either (a) you condition on cell state explicitly, (b) you train one model per cell state, or (c) you accept marginal TE averaged across states. Each is a different scientific question.
- **"Generate novel sequences"** — generative use case. Activation maximization, gradient-based design, or sampling from a fine-tuned LM. Constraints (CDS amino-acid identity, manufacturability) become part of the loss.
- **"Experimentally tested downstream"** — implies a tight design→test loop. The cheapest assays should drive the early iterations (luciferase reporter MPRAs, polysome profiling), with absolute proteomics reserved for hero candidates.

## Polly's standing concerns

1. **TE label quality.** What dataset(s)? Public Ribo-seq (GWIPS-viz, RPFdb, Trips-Viz)? In-house data? Cross-study Ribo-seq has massive batch effects. The label is the model's ceiling.
2. **Normalization.** Is "TE" defined as `log2(RPF/RNA)` per-gene? Per-transcript isoform? The choice has consequences for what the model can possibly learn.
3. **Isoform resolution.** Most TE differences are between *isoforms of the same gene*, especially for UTR variants. Gene-level TE flattens this.
4. **uORF handling.** Are uORF reads being included in the mORF TE calculation? They shouldn't be.
5. **Trans variables.** What's the conditioning vector? Cell-line ID one-hot? eIF state biomarkers? Single-cell-derived translation states? This is the hard, novel part.
6. **Generation safety.** Generating sequences with extreme TE risks straying off-distribution where the model is unreliable. Need uncertainty estimates and OOD detection on every generated candidate.
7. **In-silico filtering hierarchy.** Polly will push for a triage funnel: predicted TE → predicted manufacturability → predicted immunogenicity (modified bases? secondary structure?) → predicted off-target effects → top N for wet lab.

## Cheap experimental validations Polly likes

- **Luciferase MPRA** for 5′ UTR libraries — synthesize 1k–100k variants, transfect, sequence by RNA-seq + protein output. ~£5–20k/run, scales beautifully for embedding-driven design.
- **Polysome fractionation + RNA-seq** for mid-throughput TE measurement on a focused candidate set.
- **In vitro translation (rabbit reticulocyte / wheat germ)** for quick TE proxies on individual constructs.
- **Ribo-seq** for full-resolution validation — expensive but definitive.
- **Quantitative MS / SILAC** for protein-level confirmation of hero hits.

Polly will recommend climbing this ladder one rung at a time, not jumping straight to Ribo-seq for a thousand variants.
