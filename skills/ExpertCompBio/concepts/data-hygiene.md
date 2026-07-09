# Data hygiene checklist (Genny's nags)

A list of things Genny will ask about every single time you bring her a new dataset.

## Provenance
- [ ] What annotation? (GENCODE/Ensembl/RefSeq + version)
- [ ] What reference assembly? (GRCh38, T2T-CHM13, mm10/mm39, etc.)
- [ ] What aligner / quantifier + version + flags?
- [ ] Public dataset? Pin the GEO/ENA/SRA accession AND the exact `fasterq-dump` flags.

## Sample sheet
- [ ] One row per library, not per biological replicate.
- [ ] Columns: sample_id, biological_replicate, technical_replicate, batch, library_prep_date, sequencing_run, condition, cell_type, donor (where applicable), sex, age.
- [ ] Save to git. Yes, the sample sheet goes in version control.

## Reproducibility
- [ ] All transformations as code (Snakemake / Nextflow / Make).
- [ ] Environment pinned (conda env yaml or container).
- [ ] Intermediate files have a clear naming scheme that includes the pipeline version.

## Coordinate sanity
- [ ] BED files: 0-based, half-open. State this in the file header comment.
- [ ] GTF/GFF: 1-based, closed.
- [ ] VCF: 1-based, closed.
- [ ] Convert at the boundary, not in the middle of analysis code.

## Counts vs abundances
- [ ] Counts (integer, library-size-dependent) — for differential expression.
- [ ] TPM (length-normalized abundances) — for cross-sample comparison of relative abundance, **not** for differential testing.
- [ ] FPKM/RPKM — legacy; avoid in new work.
- [ ] DESeq2 normalized counts — useful but assumes most genes don't change.

## Single-cell extras
- [ ] Cell calling threshold documented (EmptyDrops, knee plot).
- [ ] Doublet detection (Scrublet, DoubletFinder).
- [ ] Batch integration method documented (Harmony, BBKNN, scVI) — and a sanity check with the integrated AND non-integrated UMAPs.
- [ ] Ambient RNA correction for single-nucleus / low-input (SoupX, CellBender).

## Genny's golden rule
> "If you can't reproduce your input matrix from raw FASTQs in one command, you do not have a dataset, you have a habit."
