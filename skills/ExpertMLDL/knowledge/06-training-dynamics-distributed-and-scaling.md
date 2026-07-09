# 06 — Training Dynamics, Distributed Training, and Scaling

Atta's reading focus: optimizer choice (AdamW/Lion/Sophia), schedule (warmup length, cosine vs linear vs WSD), batch size scaling and the LR-batch coupling, mixed precision (bf16 vs fp16, loss scaling), distributed strategies (DDP/FSDP/ZeRO/tensor-parallel), instabilities (loss spikes, dead neurons, NaNs), and what scaling laws actually predict for genomic-FM-sized models.

---

## Vaswani 2017 — the inherited Transformer optimizer/schedule recipe

- **Optimizer:** Adam with `β1=0.9, β2=0.98, ε=1e-9`. Note `β2=0.98`, *not* the more common `0.999` — this is the often-overlooked detail that became the inherited Transformer default.
- **Schedule:** `LR = d_model^-0.5 · min(step^-0.5, step·warmup_steps^-1.5)` — linear warmup followed by inverse-sqrt decay. `warmup_steps = 4000`.
- **Regularization:** residual dropout `0.1` applied to each sub-layer output (before residual + norm) and on the embedding+positional-encoding sums. Big model uses dropout `0.3` on EN-DE and `0.1` on EN-FR.
- **Scale:** translation paper, not an LM scaling study — but the β2=0.98 + warmup recipe propagated forward as the de facto Transformer default.
- **Atta's red flags:** no seed variance, no LR sweep — the schedule is inherited as a hard prior rather than empirically justified.

## Mamba — scaling laws on the Pile match Transformer++ at 125M–1.3B

- **Recipe:** GPT-3-style depth/width sizing; Chinchilla-optimal token counts. Baselines include vanilla Transformer (GPT-3 recipe), Transformer++ (PaLM/Llama recipe: rotary embeddings, SwiGLU MLP, RMSNorm, no linear bias, *higher LR*), Hyena, RWKV, RetNet, H3++.
- **Compute/Scale:** models from 125M → 1.3B at context 2048 and 8192. RWKV and RetNet are missing at 8K context due to OOM/inefficiency; Mamba uniquely fits.
- **Findings:** first attention-free model to match Transformer++ scaling. Gap *widens* with sequence length. Mamba-3B downstream zero-shot beats Pythia-7B average.
- **Atta's red flags:** stops at 2.8B params — no claims at 7B+. RWKV/RetNet 8K-context comparison is partial (OOM-dropped). Comparisons are param-matched, not FLOP-matched, across all baselines.
- **Relevance to delta-te:** since Mamba scales like Transformer++ on language, Transformer scaling-law extrapolations are usable to size delta-te runs even if we go SSM-flavoured.

## LeWorldModel — single-GPU, end-to-end, no heuristics

- **Compute/Scale:** 15M params, single (unspecified) GPU, "a few hours". Not a scaling-law claim — a *stability* claim: smooth monotonic loss curves (Fig 18) versus PLDM's noisy/non-monotonic 7-term objective (Fig 19).
- **Atta's red flags:** GPU type unspecified; no multi-seed convergence variance reported.

## Grafting — sub-2% pretraining-compute architecture editing

- **Compute/Scale:**
  - Stage 1 op-init: <30 min/op on 1× H100; all 28 layers can be run in parallel.
  - Stage 2 finetune: <10 hr (50K steps) or <24 hr (100K steps) on 8× H100 — that is **<2% of original DiT-XL/2 pretraining**.
  - PixArt-Σ grafting uses LoRA `r=64` to fit 16,384-token sequences in memory.
- **Atta's red flags:** the <2% claim is relative to original pretraining only — it does not include hyperparameter-search cost.

## TiViT — backbone-size scaling on UCR (frozen, linear probe)

- **Method:** identical recipe; vary the CLIP backbone size.
- **Findings:** ViT-B (6 layers used) → 80.8% (already beats Mantis' 80.1). ViT-L → ~80–81%. ViT-H/14 (14 layers used) → 81.3%. Scaling helps, modestly, when frozen.
- **Caveat:** hidden dim differs across backbones — not a clean scaling law.

## UTR-LM (Chu et al.) — modest distributed setup, two clusters

- **Compute:** 4× V100-16GB on AWS + 4× P100-32GB on Stanford Sherlock. Wall-clock cap 2 days, 200-epoch cap on a 214k-sequence corpus.
- **What is *not* reported:** batch size, LR, warmup, scheduler, gradient accumulation, FSDP/DDP discussion, mixed-precision details, loss curves, seed variance, convergence check.
- **Atta's red flag:** this is the archetype of a reproducibility-unfriendly setup. The 200-epoch cap on 214k sequences strongly suggests under-training relative to ESM-class budgets. If we replicate, every missing knob has to be chosen independently.

## PRESAGE — explicit training-set-size scaling content

- **Findings:** performance saturates fast on essential-genes datasets — most gains within 20% of the full training set, then a long shallow tail. On the K562 genome-scale dataset (~10k perturbations), 40% sample is already near saturation. PRESAGE's effect-size AUROC at 80% training matches a 20-cells-per-perturbation shallow Perturb-seq screen; response-direction matches 10-cells-per-perturbation.
- **Inference:** sparse perturbation data across many systems beats exhaustive profiling of one system.
- **Relevance to delta-te:** broad-but-shallow ribo-seq across many cell lines is more valuable than deep ribo-seq in one cell line — a concrete data-collection prior.

## CALM — LoRA DPO setup (compute-limited)

- **Hyperparams:** LR `5e-6` (DPO) / `5e-5` (SFT), 3 epochs, cosine scheduler, warmup ratio `0.1` (DPO) / `0` (SFT), per-device batch=1, val_size=0.06, `pref_beta=0.1`, `pref_loss=sigmoid`. LoRA `rank=8`, `alpha=16`, target modules `{q_proj, v_proj}`. Optimizer Adam.
- **Inference settings:** `temperature=1`, `top_p=0.9`, `max_new_tokens=512`, eval batch=4.
- **Hardware:** A100-SXM-80GB.
- **Atta's red flags:** per-device batch=1 with no gradient accumulation reported — *effective* batch is unclear. Authors explicitly say they "could not perform full-parameter fine-tuning"; the alignment claim is therefore LoRA-only and compute-limited.

## Ctrl-DNA — single-A100 fine-tune; not a scaling study

- **Compute/Scale:** A100 40GB, 1–2 h per run, 100 epochs.
- **Stability tricks:**
  - (a) replay buffer mixed with on-policy → smoother batch-normalized advantages.
  - (b) `λi` clipped to `[0,1]` to avoid blow-up.
  - (c) main-objective coefficient `α0 = min(1, m − Σλi)` to keep target-reward gradient signal from being overwhelmed when constraints saturate.
  - (d) no value model — avoids the sparse-reward value-bootstrapping pathology PPO-Lag shows in their baselines.

## UTRGAN — single GAN train, 3000 epochs; latent ascent 3000–10000 iters

- **Stability:** WGAN-GP over plain WGAN — Lipschitz constraint via gradient penalty. Critic updated 5× per generator step (standard WGAN recipe). 5-channel softmax output to handle the padding token cleanly.

## FedGround — taxonomy of federated training recipes for FMs

- **Settings:**
  1. Server has FM, transfers knowledge down to client DMs (most-studied case).
  2. Clients with domain knowledge augment server's FM (rare; only Offsite-Tuning family + CreamFL).
  3. Co-optimise FM and DMs (FedCoLLM, CrossLM).
- **Knowledge-transfer mechanisms (the "training algorithm" axis):**
  - Federated full fine-tuning (FedAvg, FedProx, FedOPT) — communication-prohibitive at FM scale.
  - Federated PEFT: adapter, prefix-tuning, soft-prompt tuning, LoRA, BitFit, P-Tuning v2 — clients ship only the PEFT module.
  - Federated split learning: split FM into head/backbone/bottom; SAP shows the trade-off where a deeper bottom on the client improves privacy but hurts utility.
  - Federated knowledge distillation (FedGKT, CreamFL): exchange logits/representations.
  - Offsite-Tuning / FedOST: server sends a compressed *emulator* + two adapters; clients tune adapters with the emulator's help; aggregated adapters get re-plugged into the original FM.
  - Federated prompt optimisation (BBT, BBTv2, BlackVIP, BDPL, DSP, Fed-BBPT, FedBPT, ZooPFL): gradient-free (CMA-ES) or stochastic-approximation (SPSA) methods to optimise prompts against a black-box FM API.
- **Hyperparams (third-party citations):** the survey itself reports none. Cites Wang et al. for distillation-from-LaMDA-into-on-device-LM; Yuan et al.'s M4 mobile model on LLaMA-7B with three learnable LoRA-style parts; LaMini-LM = 2.58M-instruction dataset distilled from GPT-3.5 to fine-tune T5/GPT-2-class students.
- **Memory/compute notes:** FwdLLM uses backprop-free forward-pass gradient estimation to cut memory. Ladder side-tuning (Sung et al.) avoids backprop through the trunk. HLoRA uses heterogeneous LoRA ranks per device with zero-padding/truncation at aggregation.
- **Comparative findings:**
  - FedPETuning: under FL on RoBERTa-base, LoRA gives the best privacy-preserving result among adapter/prefix/LoRA/BitFit.
  - SAP: utility ↓, privacy ↑ as more of the split is pushed to the client.
  - FedAdapter dynamically grows adapter depth/width during training (online architecture search).
  - HePCo and FedET tackle federated class-incremental learning with prompt+classifier sharing and enhancer distillation respectively, to mitigate catastrophic forgetting under non-IID clients.
- **Atta's red flags:**
  - Almost no seed-variance reporting across the cited work.
  - Most claims are single-task (often classification); the survey itself flags that PEFT efficiency claims are *not* validated on chain-of-thought / reasoning tasks.
  - No standard benchmark; FedNLP is the only attempt and covers only BART-class on classic NLP.
  - Privacy mechanisms (DP-SGD, DP-FTRL, SDP) trade utility for privacy with no shared utility-budget convention — cross-paper comparison is apples-to-oranges.

## Dupoux 2026 — bilevel evolutionary/developmental optimisation

- **Method:** components A, B, M jointly optimised via a bilevel scheme:
  - **Inner (developmental):** `A0, B0, M = Init(phi_t)`; iterate `A_{i+1}, B_{i+1} = Update(M, A_i, B_i, Env)`. `M` is fixed within a lifecycle.
  - **Outer (evolutionary):** update `phi` by optimising a hand-crafted fitness `L` over a full lifecycle. Fitness and environments are the only hand-crafted parts.
- **Compute/Scale:** explicit warning that the outer loop is *one* data point per lifecycle, so optimising `phi` requires **millions of simulated lifecycles**, each themselves multi-million-step. Cites Lorraine et al. 2020, Real et al. 2019, Metz et al. 2021 for severe bilevel-at-scale scalability issues.
- **Atta's red flags:** no simulator named, no scaling-law estimate, no compute budget — purely a roadmap. The "evolutionary curriculum" gradually increasing environment diversity is hand-waved as the fix to the chicken-egg-rooster bootstrap problem.

---

## Atta's takeaway for delta-te

- **Optimizer + schedule starting point.** Use AdamW (β1=0.9, β2=0.95–0.98 — Vaswani's β2=0.98 quirk is cheap insurance against late-training instability; the modern Llama/PaLM convention of 0.95 is also defensible). Cosine decay with linear warmup of ~2k–4k steps; if we expect to extend training, switch to WSD (warmup-stable-decay) so we can keep training without re-tuning the floor. Reserve Lion/Sophia for an ablation, not the main run — none of the surveyed recipes here justify them at delta-te scale.
- **Use Transformer++ scaling laws even for SSM/hybrid backbones.** Mamba demonstrates Chinchilla-style scaling matches Transformer++ at 125M–1.3B with the gap *widening* at long context — so we can size delta-te runs against published Chinchilla curves regardless of whether we choose attention, Mamba, or a hybrid. Do not extrapolate above 3B without a fresh ablation; Mamba's evidence stops at 2.8B.
- **Avoid the UTR-LM/CALM failure mode.** Both papers are compute-limited and reproducibility-unfriendly: no batch size, no warmup, per-device-batch=1 LoRA in CALM's case. For delta-te we must (i) fix and report effective batch (per-device × grad-accum × DP world size), (ii) report LR, warmup, scheduler, and seed variance, (iii) do at least a small LR sweep at the target scale rather than inheriting Vaswani 2017 blindly, and (iv) save loss curves with enough granularity to see spikes.
- **Distributed strategy.** Default to bf16 + FSDP (full-shard) for any delta-te run that does not fit in single-GPU memory; fall back to DDP only if the model is small enough that FSDP's communication overhead dominates. Reserve fp16 + loss scaling only if the hardware lacks bf16 — mixing fp16 with long-context genomic sequences is where loss spikes and NaNs concentrate. Tensor-parallel only enters above ~7B; we are not there. PEFT/LoRA is the right tool for finetuning *into* delta-te downstream tasks, not for the pretraining itself (CALM's experience confirms this).
- **Data-scaling prior from PRESAGE.** Saturation within 20–40% of training data on perturbation tasks tells us the marginal value of *new cell lines / new conditions* beats the marginal value of deeper sampling within one condition. Budget delta-te's pretraining corpus accordingly: prioritise breadth of ribo-seq contexts over depth in any single one.

---

**Contradictions & loose ends**

- **β2 convention.** Vaswani 2017 uses β2=0.98 as the inherited default; modern Transformer++ (Mamba's PaLM/Llama baseline) uses β2=0.95 with a "higher LR". Not a hard contradiction — they are different recipes — but if we copy "the Transformer default" we should pick *which* default and justify it.
- **"Single GPU is enough" claims.** LeWorldModel (15M, "a few hours, single GPU") and Ctrl-DNA (A100 40GB, 1–2 h, 100 epochs) both make stability claims at a scale far below delta-te's likely target. Their stability tricks (smooth loss curves, replay buffer, λ-clipping) are useful, but their compute envelopes are not transferable evidence about delta-te-scale dynamics.
- **PEFT efficiency.** FedGround flags that PEFT efficiency claims are *not* validated on reasoning tasks; CALM uses LoRA r=8 for DPO and admits it is compute-forced. The literature here is consistent in *what it has not proven*, not contradictory — but it means we cannot lean on PEFT as a replacement for full-parameter pretraining.
