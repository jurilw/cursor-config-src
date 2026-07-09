# Nucleotide foundation model zoo (Evo's working notes)

Snapshot of the major nucleotide / RNA foundation models, their design choices, and what they're actually good for. Pre-2026 cutoff.

| Model | Year | Modality | Tokenizer | Architecture | Context | Objective | Notable for |
|---|---|---|---|---|---|---|---|
| **DNABERT** | 2021 | DNA | k-mer (k=3..6) | BERT | 512 tokens | MLM | First widely-used DNA LM; limited context |
| **DNABERT-2** | 2023 | DNA | BPE | BERT | 2 kb | MLM | Drop k-mers; more efficient |
| **Nucleotide Transformer** | 2023 | DNA | 6-mer | BERT-style | ~6 kb | MLM | InstaDeep; multi-species pretraining |
| **HyenaDNA** | 2023 | DNA | single-nt | Hyena (SSM) | up to 1M | AR | Long-context champion; single-nt resolution |
| **Caduceus** | 2024 | DNA | single-nt | bi-directional Mamba | long | MLM-ish | RC-equivariant by construction |
| **GENA-LM** | 2023 | DNA | BPE | BERT/Linformer | long | MLM | AIRI; sparse attention variants |
| **GPN** | 2023 | DNA (plant→general) | single-nt | conv | medium | MLM | Strong variant effect prediction |
| **Evo** | 2024 | DNA (prokaryote-heavy) | single-nt | StripedHyena | 131k | AR | Generative; whole-genome scale |
| **Evo 2** | 2025 | DNA (all domains of life) | single-nt | StripedHyena 2 | 1M | AR | First 'all life' generative DNA LM |
| **AlphaGenome** | 2025 | DNA | single-nt | hybrid | very long | multi-task supervised | DeepMind; predicts many functional tracks |
| **RNA-FM** | 2022 | RNA | single-nt | BERT | 1024 | MLM | First RNA-only FM; pretrained on ncRNA |
| **RiNALMo** | 2024 | RNA | single-nt | BERT | longer | MLM | Improved RNA-FM |
| **UTR-LM** | 2024 | mRNA UTRs | single-nt | BERT | UTR-length | MLM | UTR-specific; relevant to TE |
| **5UTR-Optimus / Optimus5P** | 2019 | 5′ UTR | one-hot | CNN | ~50 nt | supervised | MPRA-trained; classic baseline |
| **Saluki** | 2022 | mRNA | conv+BiLSTM | conv+BiLSTM | full mRNA | supervised on half-life | TE-adjacent |

## What Evo recommends for delta-te

The delta-te goal — **nucleotide-level embedding for the full transcript with context-dependent TE** — has specific constraints:

1. **Single-nt resolution required.** Rules out k-mer / BPE tokenizers.
2. **Long context required.** A typical mRNA is 1–10 kb, some 100 kb. Rules out vanilla BERT-512.
3. **Bidirectional preferred** (TE depends on UTR + CDS + 3' UTR jointly). Rules out vanilla AR Transformers unless you do prefix-LM tricks.
4. **Should support generation** for the design phase. Rules out pure MLM unless you fine-tune for generation later.

**Candidate base architectures (in order of fit):**
1. **Caduceus** (bidirectional Mamba, single-nt, long context) — strongest fit for the embedding role.
2. **HyenaDNA** fine-tuned with a mRNA corpus — long context, single-nt, generative.
3. **RiNALMo / UTR-LM** as a starting point if you want a smaller, RNA-pretrained base to fine-tune.
4. **Train your own** mRNA-specific model on GENCODE transcripts with span-corruption (UL2) — gives you both bidirectional embedding *and* generation. This is the most ambitious but cleanest option.

**Hybrid recommendation:** start by extracting embeddings from a frozen Caduceus or HyenaDNA model and training a small TE head on top. Use this as a baseline. In parallel, plan a from-scratch transcript-only LM with span corruption as the v2 model. Compare.

See `concepts/delta-te-architecture.md` for the deeper trade-off discussion.
