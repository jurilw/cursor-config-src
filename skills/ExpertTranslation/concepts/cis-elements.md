# Cis-elements affecting translational efficiency

A working catalogue Polly keeps in her head. Used to ground discussion of any sequence-level translation model.

## 5′ UTR features

| Element | What it does | Detection / signature |
|---|---|---|
| **m7G cap** | Required for cap-dependent initiation via eIF4E→eIF4F | Universal; cap proximity to AUG matters |
| **5′ TOP motif** | Pyrimidine tract immediately after cap; mTORC1-sensitive | Ribosomal proteins, eEFs; collapse under Torin treatment |
| **TISU** | Short translation initiator of short 5′ UTR | Cap-tethered initiation, mTOR-independent |
| **Secondary structure (ΔG)** | Hairpins near cap inhibit scanning | RNAfold/ViennaRNA; SHAPE-MaP for in-cell |
| **uORFs** | Upstream ORFs sequester scanning ribosomes | AUG/CUG/GUG starts, Kozak strength, length, distance to mORF |
| **IRES** | Cap-independent recruitment | Bicistronic assays (with controls!); type I/II/III/IV |
| **G-quadruplexes** | Stable G4 structures inhibit scanning | rG4-seq, QGRS predictor |
| **Kozak context** | -3/+4 positions around AUG (gccRccAUGG canonical) | PWM scoring |
| **m6A in 5′ UTR** | Promotes cap-independent initiation via eIF3 | meRIP-seq, miCLIP |
| **RBP motifs** | YBX1, hnRNPs, IGF2BPs etc. modulate scanning | eCLIP, RNAcompete PWMs |

## CDS features

- **Codon usage / optimality**: tAI, CSC (codon stability coefficient), nTE. Optimal codons → faster elongation → higher TE *and* higher mRNA stability (CCR4-NOT coupling).
- **Codon pair bias** (CPB): independent signal beyond single-codon usage; exploited by codon-pair deoptimization for live-attenuated vaccines.
- **Pause sites**: di-codon stalls, polyproline tracts (require eIF5A), positively-charged stretches (ribosome exit tunnel friction).
- **Frameshift signals**: slippery sequences + downstream pseudoknot (e.g. SARS-CoV-2 −1 PRF, OAZ1 +1 PRF).
- **Programmed ribosome stalling**: SecM, AAP, XBP1u — translation senses its own product.
- **Internal Shine-Dalgarno-like sequences** (less relevant in eukaryotes but mappable in Ribo-seq).

## 3′ UTR features

| Element | What it does |
|---|---|
| **AU-rich elements (AREs)** | Recruit destabilizing RBPs (TTP, AUF1) → mRNA decay |
| **miRNA target sites** | Recruit RISC; primarily destabilize, also some translational repression |
| **GU-rich elements** | CELF1 binding |
| **Pumilio recognition elements (PREs)** | Translation repression and decay |
| **Cytoplasmic polyadenylation elements (CPEs)** | CPEB regulation; oocyte/neuron-specific |
| **m6A in stop codon / 3′ UTR** | YTHDF readers — affects stability and translation |
| **Secondary structure** | Generally less inhibitory than 5′ UTR structure but matters for localization |

## Trans-acting state variables (NOT in the sequence — must be conditioned on)

- **eIF4F availability** (4E-BP1 phosphorylation status, mTORC1 activity)
- **eIF2α phosphorylation** (Integrated Stress Response: PKR, PERK, GCN2, HRI)
- **Cell-type-specific RBP abundances**
- **Polysome loading capacity** (ribosome biogenesis rate)
- **tRNA pool composition** (cell-state-dependent — see Goodarzi et al.)
- **Modifying enzymes** (METTL3/14, ALKBH5, FTO for m6A; pseudouridine synthases)

## Why this matters for delta-te

A nucleotide-level embedding can in principle learn *all* the cis features above, but only if:
1. Training data covers enough cell states that the model isn't learning a single trans context as "the answer".
2. The label (TE) is properly normalized (matched RNA-seq, no DESeq2-style size factor leak).
3. Auxiliary heads or contrastive objectives are used to disentangle cis from trans.

The trans variables are the **conditioning inputs** Polly will keep nagging about whenever the user discusses model architecture.
