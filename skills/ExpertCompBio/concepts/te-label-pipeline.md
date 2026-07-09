# Building a transcript-level TE label matrix (Genny's recipe)

This is the canonical pipeline for turning raw RNA-seq + Ribo-seq into a per-transcript Translational Efficiency matrix suitable for training the delta-te model.

## Inputs

- Matched RNA-seq and Ribo-seq from the same biological samples (ideally same library prep, same sequencer run).
- A consistent transcript annotation (recommend **GENCODE basic, primary assembly only**, single chosen release — pin the version!).
- Sample metadata with at least: sample ID, condition, replicate, library batch, sequencing date.

## Pipeline

### 1. Pre-process reads
- **RNA-seq:** trim adapters (fastp), QC (FastQC + MultiQC).
- **Ribo-seq:** trim adapters AND remove rRNA (bowtie2 against rRNA index), keep reads 26–34 nt (canonical RPF length range).

### 2. Quantify
- **RNA-seq:** Salmon `--gcBias --seqBias --validateMappings` against the transcript FASTA. Outputs transcript-level TPM and counts.
- **Ribo-seq:** **don't** use Salmon — RPFs are too short for reliable transcript-level deconvolution. Instead:
  - Align with STAR to the genome with the transcript GTF.
  - Use `riboWaltz`, `Plastid`, or `RiboMiner` to assign A-site offsets per read length.
  - Count P-site reads in the **CDS only** (exclude UTRs and uORF reads).
  - Aggregate to transcript-level, but **flag** transcripts whose dominant CDS reads come from a uORF.

### 3. Normalize
- **For TE definition:** `TE_t = log2( (RPF_CDS_t + α) / (RNA_t + α) )` per transcript per sample. α is a small pseudocount, typically 1.
- Apply **size factors separately** for RNA and RPF (DESeq2 size factors are fine *within each modality*).
- **Do not** apply a global size factor across modalities — that destroys the absolute relationship.
- For cross-sample comparisons, consider spike-ins (ERCC) if you have them.

### 4. QC the labels
- Per sample: distribution of `log2 TE` should be roughly bell-shaped centered near 0.
- Three-nucleotide periodicity in P-site counts (riboWaltz `psiteQC` plot). If absent, the Ribo-seq is junk.
- Read length distribution: should peak at 28–30 nt for canonical 80S footprints. A second peak at ~21 nt = 40S/initiation footprints, useful but different biology.
- Mappability: drop transcripts where < 20% of CDS positions are mappable.

### 5. Filter for delta-te training
- Drop transcripts with mean RPF count < N reads across samples (N depends on dataset depth; start with 32).
- Drop transcripts < 200 nt (too short for meaningful TE).
- Drop transcripts with no annotated CDS.
- For multi-isoform genes: keep all isoforms, but tag dominant isoform per sample so the model can learn isoform switching.

### 6. Output schema
A long-format Parquet file with columns:
```
transcript_id, gene_id, sample_id, cell_type, condition, replicate,
RPF_CDS_count, RNA_count, log2_TE, RPF_size_factor, RNA_size_factor,
uORF_flag, mappability_score
```
Plus a wide-format pivot for fast model loading.

## Common pitfalls Genny will catch

1. **Multi-mappers handled inconsistently** between RNA and RPF → fake TE differences for paralogs and pseudogene-bearing genes.
2. **uORF reads counted as CDS reads** → inflated TE for uORF-bearing transcripts.
3. **3′ bias from old library kits** → makes long transcripts look "less translated" when really they're under-quantified.
4. **Cross-sample comparisons without batch correction** → study-of-origin becomes the strongest predictor.
5. **Aggregating to gene level** → loses the isoform-specific UTR signal that's the entire point of delta-te.
