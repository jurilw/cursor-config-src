# 08 — AI Philosophy and Limitations

Critiques of the dominant scale-everything paradigm, honest enumerations of what current FMs cannot do, and arguments for alternative paradigms (JEPA, autonomous learning, staged evaluation). Atta is sympathetic to the LeCun–Dupoux line but reads it through one lens: what is actionable for someone training a domain-specific FM today?

---

## Paper-by-paper

### Dupoux 2026 — Three roadblocks blocking autonomous learning

The flagship philosophical position paper. A roadmap, not a result — zero quantitative experiments, every claim is a citation.

**Tri-system blueprint:**
- **System A** = observation/SSL learning. Formally, minimise loss over (input, target) pairs from a task generator G applied to data D. Examples cited: GPT/BERT (text), CPC/HuBERT (speech), SimCLR/MoCo/DINO/I-JEPA (vision), PredNet/V-JEPA (video), CLIP/Flamingo/Transfusion (multimodal).
- **System B** = action/RL learning. Formal RL setup with state s_t, action a_t, transition M, policy pi, reward r, discount gamma. Spans control theory, adaptive control, model-free RL, model-based RL, planning.
- **System M** = meta-controller. Maps low-bandwidth meta-state (epistemic + species-specific + somatic signals) to meta-action (route data streams, toggle inference vs learning mode, gate sensors, trigger replay). Modeled on prefrontal cortex routing. Hardwired core policy (evolutionary), not learned at lifetime scale.

**Three roadblocks (the load-bearing argument):**
1. *Fragmentation* — SSL, supervised, RL are siloed. Fix: A+B integration with explicit table of interactions (A→B: latent state/action representations, predictive world models, intrinsic reward; B→A: active SSL, goal-directed SSL).
2. *Externalisation* — the MLOps pipeline replaces what a brain's meta-control does. Fix: System M.
3. *Bootstrapping* — A needs grounded data from B, B needs structured perception from A, M needs calibrated signals from both. Fix: Evo/Devo bilevel optimisation.

**Critique of LLM hyperscaling:**
- Data wall on quality text (citing Sutskever).
- Cannot learn beyond current human knowledge without environment interaction (citing Silver & Sutton 2025).
- Language-centrism vs spatial / embodied reasoning.
- No continual / lifelong learning post-deployment.
- Domain mismatch is heavy-tailed and non-stationary; pretrain+fine-tune is a "first step" but not enough.

**On Kahneman System 1/2:** explicitly orthogonal to A/B. A/B is about *modes of learning* (static vs interactive); 1/2 is about *modes of inference* (parallel vs sequential). Don't conflate them.

**Falsifiable predictions:**
- Imitation learning currently sidesteps the retargeting problem via teleoperation (Mobile ALOHA / Fu et al. 2024). Claim: A+B+M can learn imitation from raw video without any teleoperation data; latent-action methods (VPT, LAWM) are intermediate steps.
- "Inference-time compute" / test-time training trends (Moradi 2025, Xu 2025, Sun 2026, Lei 2025, Kojima 2025, Fang 2026, Liu 2026, Jang 2026) are dismissed as "minor variations over an overall rigid system." The paper bets that genuinely autonomous learning will require the M-controller, not just more inference-time tokens.

**Ethical caveats (authors' own):** adaptability vs controllability tension; alignment hacking via proxy signals (analogy to addiction); over-trusting / anthropomorphism; moral status if somatic signals become pain-like.

**Atta's red flags:**
- Zero quantitative results — it is a roadmap, not a result.
- Bilevel optimisation across millions of simulated lifecycles is acknowledged as currently infeasible; no compute estimate offered.
- Authors themselves downgrade timelines: "decades away from fully autonomous broad-scope learning."
- Appendix C signal table (faces, gaze, looming, dominance, snakes) is plausible but presented without falsifiable computational specs.

### LeWorldModel — JEPA as principled alternative; EMA/stop-gradient critique

- Cites Ponce et al.: EMA + stop-gradient updates do not correspond to minimisation of any well-defined objective. This is a real reproducibility/theory concern, not a stylistic one. Frames LeWM (latent-energy world models) as a principled alternative.
- **Limitations:** short-horizon planning only; needs offline action-labeled data; SIGReg breaks in low-intrinsic-dim environments.

### Mamba — "No free lunch" as honest limitation

- Selective SSMs lose some of LTI-SSM's bias toward continuous-time perceptual data (audio/video) in exchange for content-aware reasoning on discrete data (text/DNA). Audio ablations show the tradeoff: complex parameterisation helps audio, hurts language.
- **Authors' explicit limitations:** scaling beyond 2.8B not demonstrated; no engineering-cost analysis for further scaling; open question whether Mamba supports the Transformer ecosystem (fine-tuning, RLHF, in-context learning, instruction tuning, quantization).

### Vaswani 2017 — Architecture as engineering, not metaphysics

- Three desiderata, no philosophy: total computation per layer, parallelisable computation, max path length between input/output positions. Self-attention wins on all three when n < d (Table 1). The original transformer paper is notably free of grand claims — a useful counterpoint to current discourse.

### Grafting — Architecture search as editing

- "Like software is built on existing code rather than written from scratch" — pretrained models as scaffolds. Operator replacement subsumes adding/removing as special cases. Reframes the architecture-search problem from training-from-scratch to surgical edits.

### Fei 2022 (AGI in Biology) — Hallucination, interpretability, evaluation paradox

- Defines hallucination for biology MFMs: (1) output should be grounded in training data; (2) consistent with prompt context (e.g., a "CD4+ T cell" generation should have CD4+ marker profile); (3) the model should *admit uncertainty* — currently the hardest of the three.
- **Evaluation paradox:** ground truth is human annotation, which is itself biased toward classical marker-gene boundaries. Mutual-information metrics therefore reward models that *agree* with old labels and *penalise* models that find new subtypes. Calls for "human-agnostic" metrics.
- Calls out the training-data-as-gold-standard problem for benchmarks.
- Speculatively proposes Kolmogorov–Arnold Networks for interpretability inside transformer stacks.
- **Atta's red flag:** right framing, but a perspective, not a recipe. Don't cite for benchmarks.

### Coley / Rissom et al. — Embedding-space analysis as triage layer

- As foundation-model count grows, supervised benchmarking on every (model × task) combination becomes intractable. Cheap embedding-space proxies should pre-filter which models warrant the expensive evaluation.
- Explicitly notes embedding-space rankings can disagree with post-fine-tuning rankings (cites Schmirler 2024) — proxy ≠ ground truth.
- A clean argument for staged evaluation pipelines and against single-number leaderboard reporting.

### Seq2Image — Theoretical decoration around weak experiments

- "PAC-Bayes generalisation bound" and "robustness to perturbation" theorems are stated but never connected to empirical numbers. **Atta's red flag:** classic pattern of theoretical decoration disguising weak experiments.

### UTRGAN — Honesty about optimisation failure modes

- When a starting point is already high-performing, gradient ascent can *degrade* it: TE drops 5%, expression drops 20%. Authors recommend keeping the initial sequence in those cases — i.e., explicit absence of monotone-improvement guarantee. Honest about predictor-dependence.

### Ctrl-DNA — Reward hacking as first-class concern

- Treats reward hacking (Gao 2023) as a first-class problem: the policy finds sequences with high predicted fitness that aren't biologically realistic.
- Fix: TFBS-frequency Pearson-correlation reward against real distributions (rather than against another model's predictions as in TACO) — argued to remove the model-induced bias. λmax cap on the regulariser prevents the opposite failure (collapsing to imitate the real distribution).

### UTR-LM (Chu) — Limitations the authors own

- Sequence length still bounded by transformer attention; sparse transformers flagged as future work for longer RNAs.
- Pretraining included downstream library raw sequences — overlap concern.
- 5'UTR cannot fully explain mRNA expression level (3'UTR matters for stability). Performance on EL is fundamentally bounded by what the input can carry.

### PRESAGE — Limitations the authors own

- Single-gene perturbations only; no combinatorial.
- Strong on essential genes, weak on non-essential (cosine sim ~0.05 vs ~0.25). Attributed to weaker effects, more cell-line-specificity, and absence of non-essential perturbations in their Perturb-seq priors.
- MSE has high correlation with effect size — metric is biased toward strong perturbations. Authors propose AUROC + cosine-similarity-when-significant as a fix.
- "Performance saturates with training size" suggests current architecture is bottlenecked by feature richness, not data hunger.

### CALM — Limitations the authors own

- LoRA-only DPO due to compute; no full fine-tune comparison.
- Translation done via Google Translate API — noisy on medical terms; authors state this caps performance.
- Self-consistent positive samples are often factually wrong (the chosen example in Table 4 is "rooster" when ground truth is "cow"), but reasoning quality is higher.
- Sequential per-language training causes catastrophic forgetting on other languages — no continual-learning solution offered.

### FedGround — Open problems as honest limitations

- DP variants struggle on complex tasks (reasoning, CoT).
- PEFT does not help training-time compute, only network bottleneck (full backward pass still required) — the "cheap fine-tune" framing is misleading at training time.
- Cryptographic protections (SMPC, HE) only practical for inference, not training.
- Watermarking / model-ownership for FMs largely unsolved.
- Continual learning + machine unlearning + edge AI all flagged as immature.

---

## Atta's takeaway for delta-te

- **Don't fight the data wall — domain-specialise around it.** Dupoux's "data wall on quality text" and "domain mismatch is heavy-tailed" are general-purpose problems. delta-te lives in a narrow, well-defined sequence-to-quantitative-readout space where the wall is much further away. Translation efficiency is exactly the kind of grounded, falsifiable signal that the autonomous-learning critique says general LLMs can't reach without environment interaction. Use that asymmetry: the moat for a delta-te FM isn't scale, it's task specificity and clean readouts.
- **Stage your evaluation like Coley argues — embedding triage first, supervised benchmarks second.** With ~15 candidate genomic FMs and many downstream tasks, brute-force benchmarking on every (model × task) cell is wasteful and gameable. Cheap embedding-space proxies (mRNABench-style) decide which models earn full fine-tuning. But carry Schmirler 2024's caveat: rankings can flip post-fine-tune, so the proxy is a filter, not a verdict.
- **Bake the "predictor degrades my good seed" failure mode into design from day one.** UTRGAN's monotone-improvement gap (TE −5%, expression −20% when ascending from a strong starting point) and Ctrl-DNA's reward-hacking framing both predict the same operational hazard for delta-te: a model that scores well on average but actively breaks already-good sequences. Mandatory ablations: (i) gradient-ascent on top-decile seeds with a monotone-or-keep-original rule; (ii) TFBS / structural-motif distribution check vs real distributions, not vs another model's predictions.
- **Treat the LLM-hyperscaling critique as a budget argument, not a metaphysical one.** "Leaderboard ≠ science", "saturating scaling laws", "no continual learning" all imply: spending the next round of compute on a bigger pretrain may have lower marginal value than spending it on better readouts (clean Ribo-seq, more cell types, perturbation data). For delta-te that means System-B-style data — interventional, action-conditioned — beats more passive sequence in the next dollar of budget.
- **Own your limitations in the paper the way Mamba, PRESAGE, and CALM own theirs.** The pattern these honest papers share: explicit "we did not test scaling beyond X / our metric is biased toward Y / catastrophic forgetting was not addressed" lists. delta-te's analogues to enumerate up front: sequence-length cap of the chosen backbone; what fraction of training set overlaps any downstream library; performance ceiling implied by the input window (e.g., 5'UTR alone cannot explain stability); whether the model gracefully admits uncertainty (Fei's third hallucination criterion — the hardest one).

---

