# Scaling laws (Atta's working notes)

## The canon
- **Kaplan et al. 2020** — first scaling laws for language models. Loss is a power law in compute, data, and parameters.
- **Hoffmann et al. 2022 (Chinchilla)** — corrected the data/parameter ratio. Compute-optimal models are smaller and trained on more tokens than Kaplan suggested. Roughly **20 tokens per parameter**.
- **DeepMind / Hoffmann follow-ups** — confirmed across modalities but with significant variation.
- **Mosaic / Cerebras / others** — derived their own laws for specific architectures and showed Chinchilla is not universal.

## Domain caveats for genomics
- The Chinchilla optimum was derived on web text. Genomic data is **lower entropy per token** (4 + specials vocab vs ~50k BPE tokens). This means the effective information per token is smaller, and the optimal token-per-parameter ratio is likely **higher** for genomic LMs.
- Empirical evidence from Evo, HyenaDNA: these models are clearly under-trained relative to their parameter counts by Chinchilla standards, and they still perform well — suggesting the scaling curves are flatter in this regime.
- For delta-te specifically: the **labelled** dataset (TE) is tiny relative to the **unlabelled** transcript pool. This is a self-supervised pretraining regime, not a supervised one. Scale the pretraining, fine-tune the head.

## Practical heuristics Atta uses
- **Effective batch size**: somewhere between 0.5M and 4M tokens for stable training of mid-size LMs. Use gradient accumulation if you can't fit it on hardware.
- **Learning rate**: AdamW with peak LR around 3e-4 to 6e-4 for Transformers; SSMs often want lower (1e-4).
- **Warmup**: 1–5% of total steps. Skimping here causes early loss spikes.
- **Cosine decay** to 10% of peak is the safe default; constant LR works if you're going to fine-tune anyway.
- **Weight decay**: 0.1 is the modern default for AdamW Transformers. Don't decay biases or norm parameters.
- **Gradient clipping**: 1.0 by global norm. Always.
- **Beta2**: 0.95 is more stable than 0.999 for large models. 0.999 is fine for small ones.
- **Mixed precision**: bf16 always. fp16 only when forced.

## When the loss curve is doing something weird

| Symptom | Likely cause | Try |
|---|---|---|
| Loss spike at start | LR too high / warmup too short | Increase warmup, lower peak LR |
| Loss plateau very early | Bad init or bad data | Re-check tokenization, init scale |
| Slow steady increase mid-training | Over-fitting on a small dataset | Increase dropout, more data, early stop |
| Sudden NaN | fp16 overflow / bad sample / unstable softmax | Switch to bf16, attention scaling, clip more aggressively |
| Loss decreases but downstream metric flat | Distribution mismatch / wrong objective | Re-examine pretraining data |
| Periodic loss spikes | Bad batch / cyclic LR / unstable optimizer state | Audit data loader, check for outliers |
