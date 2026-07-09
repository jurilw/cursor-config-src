# **LeWorldModel: Stable End-to-End Joint-Embedding Predictive Architecture from Pixels** 

**Lucas Maes** *[1] **Quentin Le Lidec** *[2] **Damien Scieur**[1,3] **Yann LeCun**[2] **Randall Balestriero**[4] 

1Mila & Université de Montréal 2New York University 3Samsung SAIL 4Brown University 

� `Website` � `Code` 

## **Abstract** 

Joint Embedding Predictive Architectures (JEPAs) offer a compelling framework for learning world models in compact latent spaces, yet existing methods remain fragile, relying on complex multi-term losses, exponential moving averages, pretrained encoders, or auxiliary supervision to avoid representation collapse. In this work, we introduce LeWorldModel (LeWM), the first JEPA that trains stably end-to-end from raw pixels using only two loss terms: a next-embedding prediction loss and a regularizer enforcing Gaussian-distributed latent embeddings. This reduces tunable loss hyperparameters from six to one compared to the only existing end-to-end alternative. With 15M parameters trainable on a single GPU in a few hours, LeWM plans up to 48 _×_ faster than foundation-model-based world models while remaining competitive across diverse 2D and 3D control tasks. Beyond control, we show that LeWM’s latent space encodes meaningful physical structure through probing of physical quantities. Surprise evaluation confirms that the model reliably detects physically implausible events. 

**==> picture [397 x 146] intentionally omitted <==**

**----- Start of picture text -----**<br>
at Predictor ẑt+1 SIGReg<br>MSE<br>zt SIGReg zt+1 SIGReg<br>Encoder Encoder<br>(a) Latent Embedding  (b) Optimize Normality test along<br>Distribution random univariate projections<br>ot ot+1<br>**----- End of picture text -----**<br>


Figure 1: **LeWorldModel Training Pipeline.** Given frame observations _**o**_ 1: _T_ and actions _**a**_ 1: _T_ , the encoder maps frames into low-dimensional latent representations _**z**_ 1: _T_ . The predictor models the environment dynamics by autoregressively predicting the next latent state _**z** t_ +1 from the current latent state _**z** t_ and action _**a** t_ . The encoder and predictor are jointly optimized using a mean-squared error (MSE) prediction loss. LeWM does not rely on any training heuristics, such as stop-gradient, exponential moving averages, or pre-trained representations. To prevent trivial collapse, the SIGReg regularization term enforces Gaussian-distributed latent embeddings, promoting feature diversity. More specifically, latent embeddings are projected onto multiple random directions, and a normality test is applied to each one-dimensional projection. Aggregating these statistics encourages the full embedding distribution to match an isotropic Gaussian. 

> * Equal contribution. Correspondence to `lucas.maes@mila.quebec` 

Preprint. 

**==> picture [397 x 131] intentionally omitted <==**

**----- Start of picture text -----**<br>
[PLDM] [DINO-WM] [Dreamer] [TD-MPC]<br>[-] 6 hyperparameters [-] Frozen Pre-trained [-] Task specific [-] Task specific<br>    Encoder<br>[-] Under-specified [-] State-based<br>    anti-collapse [-] Bounded by its [-] Image<br>    regularization pretraining knowledge     Reconstruction [-] Reward   Reconstruction<br>[LeWM] [LeWM] [LeWM] [LeWM]<br>[+] 1 hyperparameter [+] End-to-End [+] Task agnostic [+] Pixels Based<br>[+] Provable anti-   Learning [+] Reconstruction  [+] Reward-free<br>    collapse free<br>**----- End of picture text -----**<br>


Figure 2: **Characteristics of latent world model approaches.** Methods are grouped by training paradigm. _End-to-end_ methods (PLDM) learn both the encoder and predictor jointly from pixels without relying on pre-trained representations or heuristic tricks such as stop-gradient or exponential moving averages, but require many hyperparameters and lack formal collapse guarantees. _Foundation-based_ methods (DINO-WM) avoid collapse by freezing a pre-trained foundation vision encoder, forgoing end-to-end learning. _Task-specific_ methods (Dreamer, TD-MPC) require reward signals or privileged state access during training. LeWM addresses the limitations of each category: it is end-to-end, task-agnostic, pixel-based, reconstruction- and reward-free, and requires only a single hyperparameter with provable anti-collapse guarantees. 

## **1 Introduction** 

A central goal of artificial intelligence is to develop agents that acquire skills across diverse tasks and environments using a single, unified learning paradigm—one that operates directly from sensory inputs of its surroundings–without hand-engineered state representations or domain-specific calibration. Vision is ideally suited for this aim: cameras are inexpensive and scalable, and learning from pixels enables fully end-to-end training from raw sensory input to action [1]. World Models (WMs) are a powerful family of methods [2] that learn to predict the consequences of actions in the environment. When successful, WMs allows agents to plan and to improve themselves solely form their model of the world, i.e., in imagination space. This is particularly valuable in the offline setting, where agents must learn from fixed datasets without environment interaction—leveraging the model to generate synthetic experience and evaluate counterfactual action sequences [3, 4]. 

A recent popular approach for learning world models is the Joint Embedding Predictive Architecture (JEPA) [5]. Instead of attempting to model every aspect of the environment, JEPA focuses on capturing the most relevant features needed to predict future states. Concretely, JEPA learns to encode observations into a compact, low-dimensional latent space and models temporal dynamics by predicting the latent representation of future observations. 

However, despite their conceptual simplicity, existing JEPA methods are highly prone to collapse. In this failure mode, the model maps all inputs to nearly identical representations to trivially satisfy the temporal prediction objective leading to unusable representations. Preventing collapse is therefore one of the central challenges in training JEPA models. Many influential works have proposed methods to address this issue. Yet, these approaches typically rely on heuristic regularization, multi-objective loss functions, external sources of information, or architectural simplifications such as pre-trained encoders. In practice, these strategies often introduce additional instability or significantly increase training complexity. 

To overcome these limitations, we propose LeWorldModel (LeWM), the first method to learn a stable JEPA end-to-end from raw pixels without heuristic, principled, and simple (cf. Fig 2). Furthermore, LeWM can be trained on a single GPU, lowering the barrier to entry for research. We evaluate LeWM across a diverse set of manipulation, navigation, and locomotion tasks in both 2D and 3D environments. In addition, we probe its intuitive physical understanding through targeted probing and surprise-quantification evaluations in latent space. Overall, our key findings and contributions are: 

- We propose an end-to-end JEPA method for learning a latent world model from raw pixels on a single GPU. The method relies on a simple and stable two-term objective that remains robust across architectures and hyperparameter choices, while enabling efficient logarithmictime hyperparameter search. 

2 

**==> picture [386 x 170] intentionally omitted <==**

**----- Start of picture text -----**<br>
Full Planning PushT (Fixed Flops) OGB-Cube (Fixed Flops)<br>100 100<br>40 80 80<br>30 60 60<br>47s 90<br>20 40 40 74<br>48<br>10 20 13 20<br>0.98s<br>0 0 0<br>LeWM DINO-WM LeWM DINO-WM LeWM DINO-WM<br>) )<br>Time (s)<br>Success Rate ( Success Rate (<br>**----- End of picture text -----**<br>


Figure 3: **Planning time and performance under fixed compute. Left:** Planning time comparison averaged over 50 runs. Encoding observations with _∼_ 200 _×_ fewer tokens than DINO-WM allows LeWM to achieve planning speeds comparable to PLDM while being up to _∼_ 50 _×_ faster than DINO-WM. **Center–Right:** Planning performance under the same computational budget (fixed FLOPs). LeWM significantly outperforms DINO-WM on Push-T (center) and OGBench-Cube (right). See App. D for planning setup details. 

- LeWM achieves strong control performance across diverse 2D and 3D tasks with a compact 15M-parameter model, surpassing existing end-to-end JEPA-based approach while remaining competitive with foundation-model-based world models at substantially lower cost, enabling planning up to 48 _×_ faster. 

- We evaluate physical understanding in the latent space through probing of physical quantities and a violation-of-expectation test for detecting unphysical trajectories. 

## **2 Related Work** 

**World Models** aim to learn predictive models of environment dynamics from data, enabling agents to reason about future states in imagination. A prominent class of WMs consists of _generative_ approaches that explicitly model environment dynamics in pixel space. These action-conditioned generative models act as learned simulators by producing future observations conditioned on past states and actions. Generative world models have been successfully applied to simulate existing game-like environments. For example, IRIS [3], DIAMOND [6], ∆-IRIS [7], OASIS [8], and DreamerV4 [4] model environments such as Minecraft, Counter-Strike, and Crafter, improving policy sample efficiency in reinforcement learning. Other methods generate entirely new interactive simulators, e.g., Genie [9] and HunyuanWorld [10], while learned simulators have also been applied to robot policy evaluation [11]. Importantly, many generative WMs assume access to datasets containing reward signals, enabling joint modeling of dynamics and value-relevant information for downstream reinforcement learning. In contrast, we focus on the reward-free setting, corresponding to the setup considered in the JEPA line of work, which aims at learning generic, task-agnostic world models from observational data without relying on reward supervision. 

**JEPA** is a framework for learning world models that predict the dynamic evolution of a system in a compact, low-dimensional latent space. Since their introduction by LeCun [5], JEPA methods have evolved considerably, differing mainly in their target tasks and in the strategies used to learn noncollapsing representations. One prominent line of work applies JEPA to self-supervised representation learning by predicting the latent embeddings of masked input patches. Examples include I-JEPA [12] for images, V-JEPA [13, 14] for videos, and Echo-JEPA and Brain-JEPA [15, 16] for medical data. These approaches typically employ an exponential moving average (EMA) of the target encoder together with stop-gradient (SG) updates to stabilize training and prevent representation collapse. However, the theoretical understanding of EMA and SG remains limited, as they do not in general correspond to the minimization of a well-defined objective [17]. A second line of work uses the JEPA recipe for action-conditioned latent world modeling. Some approaches rely on pretrained encoders to obtain representations [14, 18–20]. This avoids collapse but limits the expressivity of representation 

3 

**==> picture [397 x 96] intentionally omitted <==**

**----- Start of picture text -----**<br>
z1 Predictor ẑ2 Predictor … Predictor ẑH Cost zg<br>Encoder Encoder<br>a1 a2 … aH<br>solver<br>update actions<br>o1 og<br>**----- End of picture text -----**<br>


Figure 4: **LeWorldModel Latent Planning.** Given an initial observation _**o**_ 1 and a goal _**o** g_ , the world model learned in Fig. 2 performs planning in the LeWM latent space. The initial state embedding _**z**_ 1 and the goal embedding _**z** g_ are obtained from the encoder. The predictor then rolls out future latent states up to a horizon _H_ . A latent cost between the final predicted state and the goal embedding guides a solver to optimize the action sequence. This prediction–optimization loop is repeated until convergence to a good plan candidate. 

to the pretrained encoder used. In contrast, PLDM [21, 22] learns representations end-to-end using VICReg [23] with additional regularization terms, at the cost of known training instabilities and scalability limitations [24]. Several works further improve stability by incorporating auxiliary signals or architectural components, such as proprioceptive inputs or action decoders [18, 19]. In this work, we propose a stable method for training end-to-end JEPAs directly from raw pixels using a simple two-term loss: a predictive objective on future embeddings and a regularization objective that enforces Gaussian-distributed embeddings [25]. 

**Planning with Latent Dynamics.** World Models [26] pioneered learning policies directly from compact latent representations of high-dimensional observations. Some works leverage learned latent dynamics models to train policies using reinforcement learning [27–29, 4]. In these approaches, the generative world model acts as a simulator in which trajectories are rolled out in imagination, allowing policy optimization to occur largely in imagination in latent space. Once training is complete, the policy is executed directly, and the world model is no longer required at test time. 

More recent works instead perform planning directly in the latent space at test time using Model Predictive Control (MPC) [30–33, 18, 22]. In contrast to imagination-based policy learning, these methods use the world model online to predict the outcomes of candidate action sequences and iteratively optimize them during execution. The model therefore remains part of the control loop at runtime, enabling adaptive decision-making but increasing computational requirements. 

## **3 Method: LeWorldModel** 

In this section, we introduce LeWorldModel (LeWM). We first describe the streamlined training procedure used to learn the latent world model from offline data, including the dataset, model architecture, and training objective. We then explain how the learned model can be leveraged for decision making through latent planning using model predictive control (MPC). 

## **3.1 Learning the Latent World Model** 

**Offline Dataset.** We consider a fully offline and reward-free setting. LeWorldModel is trained solely from unannotated trajectories of observations and actions, without access to reward signals or task specifications. This setup aligns with the JEPA line of work [18, 14], which aims to learn generic, task-agnostic world models from observational data. Our objective is not to optimize behavior for a specific task, but to learn representations that capture environment dynamics and can later be controlled or adapted to a diverse set of tasks. 

The training data consists of trajectories of length _T_ composed of raw pixel observations _**o**_ 1: _T_ and associated actions _**a**_ 1: _T_ . Trajectories are collected offline from behavior policies with no optimality requirements; they may be pseudo-expert or exploratory, as long as they sufficiently cover the environment dynamics. Additional implementation details (batch size, resolution, and sub-trajectory construction) are provided in App. D. 

4 

**Model Architecture.** LeWM is built upon two components: an encoder and a predictor. The encoder maps a given frame observation _**o** t_ into a compact, low-dimensional latent representation _**z** t_ . The predictor models the environment dynamics in latent space by predicting the embedding of the next frame observation _**z**_ ˆ _t_ +1 given the latent embedding _**z** t_ and an action _**a** t_ . 

**==> picture [268 x 26] intentionally omitted <==**

The encoder is implemented as a Vision Transformer (ViT) [34]. Unless otherwise specified, we _∼_ use the tiny configuration ( 5M parameters) with a patch size of 14, 12 layers, 3 attention heads, and hidden dimensions of 192. The observation embedding _**z** t_ is constructed from the `[CLS]` token embedding of the last layer, followed by a projection step. The projection step maps the `[CLS]` token embedding into a new representation space using a 1-layer MLP with Batch Normalization [35]. This step is necessary because the final ViT layer applies a Layer Normalization [36], which prevents our anti-collapse objective from being optimized effectively. 

_∼_ The predictor is a transformer with 6 layers, 16 attention heads, and 10% dropout ( 10M parameters). Actions are incorporated into the predictor through Adaptive Layer Normalization (AdaLN) [37] applied at each layer. The AdaLN parameters are initialized to zero to stabilize training and ensure that action conditioning impacts the predictor training progressively. The predictor takes as input a history of _N_ frame representations and predicts the next frame representation auto-regressively with temporal causal masking to avoid looking at future embeddings. The predictor is also followed by a projector network with the same implementation as the one used for the encoder. All components of our world model are learned jointly using the loss described in the following paragraph. 

**Training Objective.** Our objective is to learn latent representations useful for predicting the future, i.e., modeling the environment dynamics. LeWorldModel training objective is the sum of two terms: a prediction loss and a regularization loss. The prediction loss _L_ pred (teacher-forcing) computes the error between the predicted embedding of consecutive time-steps: _L_ pred ≜ _∥_ _**z**_ ˆ _t_ +1 _−_ _**z** t_ +1 _∥_ 2[2] _[,]_ _**z**_ ˆ _t_ +1 = pred _ϕ_ ( _**z** t,_ _**a** t_ ) _._ (1) Through the prediction loss, the encoder is incentivized to learn a predictable representation for the predictor. 

However, this loss alone leads to representation collapse, yielding a trivial solution in which the encoder maps all inputs to a constant representation. To prevent this behavior, we introduce an anti-collapse regularization term that promotes feature diversity in the embedding space. Specifically, we adopt the Sketched-Isotropic-Gaussian Regularizer (SIGReg) [25] due to its simplicity, scalability, and stability. SIGReg encourages the latent embeddings to match an isotropic Gaussian target distribution. 

Let _**Z** ∈_ R _[N][×][B][×][d]_ denote the tensor of latent embeddings collected over the history length _N_ , the batch size _B_ , and where _d_ demotes the embedding dimension. Assessing normality directly in high-dimensional spaces is challenging, as most classical normality tests are designed for univariate data and do not scale reliably with dimensionality. SIGReg circumvents this limitation by projecting embeddings onto _M_ random unit-norm directions _**u**_[(] _[m]_[)] _∈_ S _[d][−]_[1] and optimizing the univariate Epps– Pulley [38] test statistic _T_ ( _·_ ) along the resulting one-dimensional projections _**h**_[(] _[m]_[)] = _**Zu**_[(] _[m]_[)] , as illustrated in Fig.1. By the Cramér–Wold theorem [39], matching all one-dimensional marginals is equivalent to matching the full joint distribution. 

**==> picture [267 x 29] intentionally omitted <==**

Additional details on SIGReg and the definition of the Epps–Pulley statistical test are provided in appendix A. 

The complete LeWM training objective is defined as: 

**==> picture [269 x 12] intentionally omitted <==**

5 

**Algorithm 1.** Pseudo-code for the training procedure of LeWorldModel. Pixel observations are encoded into latent embeddings, and a predictor estimates the dynamics by predicting the next-step embedding conditioned on actions. The model is optimized end-to-end using a next-embedding prediction loss together with a step-wise SIGReg regularization term to prevent representation collapse. 

`def LeWorldModel(obs,actions,lambd=0.1): """ obs: (B, T, C, H, W) raw pixels sequence actions: (B, T, A) action sequence lambd: (float) SIGReg loss weight """ emb = encoder(obs)` _`# (B, T, D)`_ `next[_] emb = predictor(emb,actions)` _`#(B, T, D) #` −−_ _`LeWorldModel training loss # next` −_ _`embedding prediction loss`_ `pred[_] loss = F.mse[_] loss(emb[:, 1:]` − `next[_] emb[:, :-1])` _`# step` −_ _`wise sigreg (anti` −_ _`collapse)`_ `sigreg[_] loss = mean(SIGReg(emb.transpose(0, 1)) return pred[_] loss + lambd * sigreg[_] loss` 

The method introduces only two training hyperparameters: the number of random projections _M_ used in SIGReg and the regularization weight _λ_ . Unless otherwise specified, we use _M_ = 1024 projections and _λ_ = 0 _._ 1. In practice, we observe that the number of projections has negligible impact on downstream performance (see Sec. 4 and App. G), making _λ_ the only effective hyperparameter to tune. This greatly simplifies hyperparameter selection, as _λ_ can be efficiently optimized using a simple bisection search with logarithmic complexity. We do not employ stop-gradient, exponential moving averages, or additional stabilization heuristics. Gradients are propagated through all components of the loss, and all parameters are optimized jointly in an end-to-end manner, resulting in a streamlined and easy-to-implement training procedure. The training logic is summarized in Alg. 1. 

## **3.2 Latent Planning** 

At inference time, we perform trajectory optimization in our world model latent space, as illustrated in Fig.4. Given an initial observation _**o**_ 1, we initialize a candidate action sequence randomly and iteratively rollout predicted latent states up to a planning horizon _H_ . The model predicts latent transitions according to 

_**z**_ ˆ _t_ +1 = pred _ϕ_ (ˆ _**z** t,_ _**a** t_ ) _,_ _**z**_ ˆ1 = enc _θ_ ( _**o**_ 1) _,_ 

Planning is performed by optimizing the action sequence to minimize a terminal latent goal-matching objective: 

**==> picture [283 x 13] intentionally omitted <==**

where _**z**_ ˆ _H_ is the predicted latent state at the end of the rollout and _**z** g_ is the latent embedding of the goal observation _**o** g_ . The world model parameters remain fixed during planning. This procedure corresponds to a finite-horizon optimal control problem: 

**==> picture [248 x 15] intentionally omitted <==**

which we solve using the Cross-Entropy Method (CEM) [40], a sampling method that iteratively selects the best plan and updates the parameters of the sampling distribution with the statistics of the best plans. The planning horizon _H_ trades off long-term lookahead against increased computational cost and model bias. In particular, auto-regressive rollouts accumulate prediction errors as the horizon grows, which can deteriorate the quality of the optimized action sequence. To mitigate this effect, 

6 

**==> picture [397 x 99] intentionally omitted <==**

Figure 5: Environments used for evaluation. **Left:** Push-T, a 2D manipulation task where the agent must push a block toward a target configuration, commonly used as a robotics benchmark. **Center (1):** OGBench-Cube, a visually richer 3D manipulation environment where a robotic arm interacts with a cube to reach a target position. **Center (2):** Two-Room, a simple 2D navigation environment where an agent moves between rooms to reach target positions. **Right:** Reacher, a task where a 2-joint arm needs to reach a target configuration in a 2D plane. All environments have a continuous action space. More details on environment and datasets are available in appendix E. 

we adopt a Model Predictive Control (MPC) strategy: only the first _K_ planned actions are executed before replanning from the updated observation. We provide more details on the planning strategy in appendix D. 

## **4 Latent Planning Performance** 

## **4.1 Planning evaluation setup** 

**Environments.** We evaluate LeWM on a diverse set of tasks, including navigation, motion planning and manipulation, in both two- and three-dimensional environments, all illustrated in Fig. 5. We provide more details on dataset generation and environments in App. E. 

**Baselines.** We compare the performance of LeWM against several baselines: DINO-WM and PLDM, two state-of-the-art JEPA-based methods; a goal-conditioned behavioral cloning policy (GCBC); and two goal-conditioned offline reinforcement learning algorithms, GCIVL and GCIQL. Among these baselines, PLDM is the closest to our setup, as it also learns a world model end-toend directly from pixel observations. However, it relies on a seven-term training objective derived from the VICReg criterion, which introduces training instability and increases the complexity of hyperparameter tuning. DINO-WM, in contrast, models dynamics using DINOv2 [41] as feature encoder to mitigate representation collapse, but its original formulation additionally incorporates other modalities, such as proprioceptive inputs; for a fair comparison, unless specified otherwise, we exclude proprioceptive information from DINO-WM. Additional implementation details for the baselines (App. C) and evaluation settings (App. F.1) are provided in the appendix. For each method, we keep the hyperparameters fixed across all environments. 

## **4.2 Towards Efficient Planning with WMs** 

We report planning performance in Fig. 6. LeWM improves over PLDM on the more challenging planning tasks, achieving an 18% higher success rate on PushT while remaining competitive with DINO-WM. Notably, on PushT, LeWM (pixels-only) surpasses DINO-WM, even when DINO-WM has access to additional proprioceptive information, demonstrating LeWM’s ability to capture underlying task-relevant quantities. Moreover, when comparing planning speedups (Fig. 3), LeWM achieves a 48× faster planning time, with the full planning completing in under one second while preserving competitive performance across tasks. This planning time is consistent across environments for a fixed planning setup, narrowing gap with real-time control. 

We report planning performance in Fig. 6. LeWM outperforms PLDM on the more challenging planning tasks, achieving an 18% higher success rate on PushT, while remaining competitive with DINO-WM. Notably, on PushT, LeWM (pixels-only) surpasses DINO-WM even when DINOWM has access to additional proprioceptive information, demonstrating LeWM’s ability to capture underlying task-relevant quantities. Interestingly, LeWM performs worse on the simplest environment, 

7 

**==> picture [396 x 97] intentionally omitted <==**

**----- Start of picture text -----**<br>
Two-Room Reacher Push-T OGBench-Cube<br>100 100 100 100<br>80 80 80 80<br>60 60 60 60<br>4020 87 100 97 100 100 100 100 4020 86 78 79 10 4020 96 92 78 74 75 33 4020 74 65 86 84 64 56 48<br>0 0 0 0 20 2 0<br>DINO-WM+propLeWM PLDMDINO-WMGCBCGCIQLGCIVLRandom LeWM PLDM DINO-WM Random DINO-WM+propLeWM PLDMDINO-WMGCBCGCIQLGCIVLRandom LeWMPLDMDINO-WMGCBCGCIQLGCIVLRandom<br>) ) ) )<br>Success Rate ( Success Rate ( Success Rate ( Success Rate (<br>**----- End of picture text -----**<br>


Figure 6: **Planning performance across environments.** Results are shown for _Two-Room_ (left), _Reacher_ (center 1), _PushT_ (center-2) and _OGBench-Cube_ (right). LeWM consistently outperforms PLDM and DINO-WM on Push-T and Reacher. On OGBench-Cube, DINO-WM slightly outperforms LeWM, possibly due to the higher visual complexity and the 3D nature of the environment, which makes encoder training more challenging. In the simpler Two-Room environment, PLDM and DINO-WM outperform LeWM, which may be explained by the SIGReg regularization encouraging a Gaussian distribution in a high-dimensional latent space, while the intrinsic dimensionality of the environment is much lower. 

Two-Room. A possible explanation is that the low diversity and low intrinsic dimensionality of this dataset make it difficult for the encoder to match the isotropic Gaussian prior enforced by SIGReg in a high-dimensional latent space, which may lead to a less structured latent representation. This highlights a potential limitation of the SIGReg regularization in very low-complexity environments. 

Moreover, when comparing planning speedups (Fig. 3), LeWM achieves a 48 _×_ faster planning time, with the full planning completing in under one second while preserving competitive performance across tasks. This planning time remains consistent across environments for a fixed planning setup, narrowing the gap toward real-time control. 

## **4.3 Towards Stable Training of World Models** 

**Ablations.** We perform ablations on several design choices of LeWM. First, we analyze the sensitivity of SIGReg to its internal parameters, namely the number of random projections and the number of integration knots. The performance is largely unaffected by these quantities, indicating that they do not require careful tuning. As a result, the regularization weight _λ_ remains the only effective hyperparameter. Since only a single hyperparameter needs to be tuned, grid search can be performed efficiently using a simple bisection strategy ( _O_ (log _n_ )), whereas PLDM requires search in polynomial time ( _O_ ( _n_[6] )). We also study the effect of the embedding dimensionality. While the representation dimension must be sufficiently large for the method to perform well, performance quickly saturates beyond a certain threshold, suggesting that the approach is robust to the precise choice of encoder capacity. Additionally, we examine the impact of the encoder architecture by replacing the default ViT encoder with a ResNet-18 backbone (Tab. 8). LeWM achieves competitive performance with both architectures, indicating that it is largely agnostic to the choice of vision encoder. Details on all ablations are available in App. G. 

**Training Curves.** We report the training loss curves on PushT for LeWM in Fig. 18 and PLDM in Fig. 19. The two-term objective of LeWM exhibits smooth and monotonic convergence: the prediction loss decreases steadily while the SIGReg regularization term drops sharply in the early phase of training before plateauing, indicating that the latent distribution quickly approaches the isotropic Gaussian target. In contrast, PLDM’s seven-term objective displays noisy and non-monotonic behavior across several of its loss components. These observations highlight a key advantage of LeWM: by reducing the training objective to only two well-behaved terms, the training becomes significantly more stable, removing the need to balance competing gradients from multiple regularizers. 

## **5 Quantifying Physical Understanding in LeWM** 

In this section, we evaluate the quality of the dynamics captured by LeWM’s latent space, either by learning to extract physical quantities from latent embeddings or by measuring the world model’s ability to detect changes in physics. 

8 

## **5.1 Physical Structure of the Latent Space** 

**Probing physical quantities.** As a first measure of physical understanding, we evaluate which physical quantities are recoverable from LeWM’s latent representations. We train both linear and non-linear probes to predict physical quantities of interest from a given embedding. Results on the Push-T environment are reported in Tab. 1. Our method consistently outperforms PLDM while remaining competitive with representations produced by large pretrained models such as DINOv2. We provide probing results on other environments in App. F.2. 

Table 1: **Physical latent probing results on Push-T.** LeWM consistently outperforms PLDM while remaining competitive with DINO-WM. The strong probing performance of DINO-WM on certain properties may stem from its foundation-model pretraining: the DINOv2 encoder is trained on two orders of magnitude more data ( _∼_ 124M images) spanning a far more diverse distribution, which likely allows it to capture some physical properties in its embeddings by default. 

|**Property**<br>**Model**|**Linear**<br>MSE _↓_<br>r _↑_|**MLP**<br>MSE _↓_<br>r _↑_|
|---|---|---|
|Agent Location<br>DINO-WM<br>PLDM<br>LeWM|1_._888_±_0_._500<br>**0**_._**977**<br>0_._090_±_0_._311<br>0_._955<br>**0**_._**052**_±_**0**_._**149**<br>0_._974|**0**_._**003**_±_**0**_._**022**<br>**0**_._**999**<br>0_._014_±_0_._119<br>0_._993<br>0_._004_±_0_._056<br>0_._998|
|Block Location<br>DINO-WM<br>PLDM<br>LeWM|**0**_._**006**_±_**0**_._**007**<br>**0**_._**997**<br>0_._122_±_0_._341<br>0_._938<br>0_._029_±_0_._073<br>0_._986|0_._002_±_0_._003<br>**0**_._**999**<br>0_._011_±_0_._066<br>0_._994<br>**0**_._**001**_±_**0**_._**006**<br>**0**_._**999**|
|Block Angle<br>DINO-WM<br>PLDM<br>LeWM|**0**_._**050**_±_**0**_._**101**<br>**0**_._**979**<br>0_._446_±_0_._625<br>0_._745<br>0_._187_±_0_._359<br>0_._902|**0**_._**009**_±_**0**_._**052**<br>**0**_._**995**<br>0_._056_±_0_._184<br>0_._972<br>0_._021_±_0_._139<br>0_._990|



**Decoding Latent Space.** To further assess the information captured in the latent representation, we report in Fig. 8 images produced by a decoder trained to reconstruct pixel observations from a single latent embedding (192 dim) during training. Although reconstruction is never used during training, the decoder is able to recover the visual scene from the learned representation, confirming that the low-dimensional and compact latent space retains sufficient information about the underlying physical state. Details on the decoder architecture are provided in App. D. **Visualizing Latent Space.** We further visualize the structure of the latent space using t-SNE. Fig. 9 provides a qualitative visualization of the latent space in the _PushT_ environment. The visualization suggests that the learned representation captures the spatial structure of the environment, preserving neighborhood relationships and relative positions in the latent space. 

**Temporal Latent Path Straightening.** Inspired by the temporal straightening hypothesis from neuroscience [42], we measure the cosine similarity between consecutive latent velocity vectors throughout training (Eq. 9). We find that LeWM’s latent trajectories become increasingly straight on PushT over training as a purely emergent phenomenon, without any explicit regularization encouraging this behavior, cf. Fig. 17. Remarkably, LeWM achieves higher temporal straightness than PLDM, despite PLDM employing a dedicated temporal smoothness regularization term. We detail our findings in App. H. 

## **5.2 Violation-of-expectation Framework** 

Another approach to quantifying physical understanding is the ability to detect violations of the learned world model. Inspired by the violation-of-expectation (VoE) paradigm used in developmental psychology and recently adopted in machine learning [43–45], this framework evaluates whether a model assigns higher surprise to events that contradict learned physical regularities. 

Following prior work, we quantify surprise by measuring the discrepancy between the model’s predicted future observations and the actual observed future. We evaluate this framework across three 

9 

**==> picture [397 x 259] intentionally omitted <==**

**----- Start of picture text -----**<br>
Context Input Open Loop Prediction<br>T = 0 5 10 15 20 25 30 35<br>Context Input Open Loop Prediction<br>T = 0 5 10 15 20 25 30 35<br>Real<br>Imagined<br>Real<br>Imagined<br>**----- End of picture text -----**<br>


Figure 7: **Predictor rollouts on PushT and OGBench-Cube.** We visualize decoded latent plans produced by LeWM given a context and an action sequence. Each rollout uses three image observations as context, which are encoded into latent representations. Conditioned on the action sequence, the predictor autoregressively generates future latent states in an open-loop manner. All predicted latents are decoded into images using a decoder that was not used during training. The resulting imagined rollouts closely match the real observations, demonstrating that the latent representation effectively captures the overall scene structure and essential environment dynamics. Some finer details, however, are not fully captured by LeWM; for instance, the angle of the end-effector in OGBench-Cube. Additional rollouts are provided in Fig. 11. 

environments: _TwoRoom_ , _PushT_ , and _OGBench Cube_ . For each environment, we introduce two types of perturbations. The first is a visual perturbation, where the color of an object changes abruptly during the trajectory. The second is a physical perturbation, where one or more objects are teleported to a random location, violating the expected physical continuity of the scene. Fig. 10 shows that LeWM consistently assigns higher surprise to frames containing physical violations compared to their unperturbed counterparts. We provide more details on VoE in App. F.3. 

## **6 Conclusion** 

This work introduced LeWorldModel (LeWM), a stable end-to-end method for learning latent world models of environments. LeWM is a Joint-Embedding Predictive Architecture that uses an encoder to map image observations into a latent space and a predictor that models temporal dynamics in the embedding space by predicting future embeddings conditioned on actions. Across a variety of continuous control environments and using only raw pixel inputs, LeWM outperforms previous approaches in data efficiency, planning time, training time, and stability while maintaining competitive final task performance. The stability and simplicity of training arise from explicitly encouraging latent embeddings to follow an isotropic Gaussian distribution to avoid collapse. Overall, LeWM provides a scalable alternative to existing latent world model methods, offering principled training dynamics alongside interpretable and emergent representation properties. 

**Limitations & Future Work.** Despite these promising results, several limitations highlight important research directions. First, planning with current latent world models remains restricted to short horizons. Hierarchical world modeling represents a promising direction to address long-horizon 

10 

**==> picture [397 x 235] intentionally omitted <==**

**----- Start of picture text -----**<br>
0 steps 10k steps 20k steps 40k steps 200k steps Ground truth<br>0 steps 30k steps 60k steps 100k steps 200k steps Ground truth<br>0 steps 10k steps 20k steps 40k steps 200k steps Ground truth<br>OGBench - Cube<br>TwoRoom<br>PushT<br>**----- End of picture text -----**<br>


Figure 8: **Decoder visualization during training.** As training progresses, the latent representation increasingly captures the information required to reconstruct the visual scene, even though no reconstruction loss is used during training. Early in training, the decoded images correspond to slow features, a phenomenon previously reported [21]. 

**==> picture [396 x 174] intentionally omitted <==**

**----- Start of picture text -----**<br>
PushT Physical State Grid 2D Projection (PushT Latent Space)<br>400<br>20<br>350<br>10<br>300<br>0<br>250<br>10<br>200<br>150 20<br>100 30<br>100 150 200 250 300 350 400 30 20 10 0 10 20 30<br>State Dim 1 Projected Dim 1<br>State Dim 2<br>Projected Dim 2<br>**----- End of picture text -----**<br>


Figure 9: **Visualization of the latent space** obtained with LeWM for the PushT environment. On the left, the grid of states is obtained by moving the agent and the block in the x-y plane. On the right, the embeddings of these states are visualized using a t-SNE. 

reasoning and planning. Second, our approach still relies on offline datasets with sufficient interaction coverage, which can be costly or difficult to collect. In particular, limited data diversity can affect the effectiveness of the SIGReg regularization in very simple environments with low intrinsic dimensionality, where matching the isotropic Gaussian prior in a high-dimensional latent space becomes challenging. Pre-training on large and diverse natural video datasets could provide strong representation priors and reduce reliance on domain-specific data. Finally, current end-to-end latent world models depend on action labels to predict future states, which can also be costly to obtain. A promising direction is to learn future action representations through inverse dynamics modeling, potentially reducing the need for explicit action annotations. 

11 

**==> picture [386 x 102] intentionally omitted <==**

**----- Start of picture text -----**<br>
TwoRoom - Surprise PushT - Surprise Cube - Surprise<br>20 agent teleport 20 state teleport cube teleport<br>agent color block color 15 cube color<br>15 no perturb. 15 no perturb. no perturb.<br>perturb. applied perturb. applied perturb. applied<br>10 10 10<br>5 5 5<br>0 0<br>0 20 40 60 80 0 20 40 60 80 0 10 20 30 40<br>Environment step Environment step Environment step<br>MSE (Prediction Error) MSE (Prediction Error) MSE (Prediction Error)<br>**----- End of picture text -----**<br>


Figure 10: **Violation-of-expectation evaluation across three environments.** Each plot shows the model’s surprise along three trajectories: an unperturbed reference trajectory, a visually perturbed trajectory where an object’s color changes abruptly, and a physically perturbed trajectory where one or more objects are teleported to a random position. The teleportation violates physical continuity and produces a pronounced spike in surprise, while the unperturbed trajectory maintains a low baseline. Surprise is significantly higher for teleportation perturbations across all three environments (paired t-test, _p <_ 0 _._ 01), whereas for the cube color perturbation the increase is weaker and not significant, indicating that the model is more sensitive to physical perturbations than to visual ones. From left to right, the environments are _TwoRoom_ , _PushT_ , and _OGBench Cube_ . 

## **References** 

- [1] Sergey Levine, Chelsea Finn, Trevor Darrell, and Pieter Abbeel. End-to-end training of deep visuomotor policies. _Journal of Machine Learning Research_ , 17(39):1–40, 2016. 

- [2] David Ha and Jürgen Schmidhuber. World models. _arXiv preprint arXiv:1803.10122_ , 2(3), 2018. 

- [3] Vincent Micheli, Eloi Alonso, and François Fleuret. Transformers are sample-efficient world models. In _The Eleventh International Conference on Learning Representations_ , 2023. URL `https://openreview.net/forum?id=vhFu1Acb0xb` . 

- [4] Danijar Hafner, Wilson Yan, and Timothy Lillicrap. Training agents inside of scalable world models, 2025. URL `https://arxiv.org/abs/2509.24527` . 

- [5] Yann LeCun. A path towards autonomous machine intelligence version 0.9. 2, 2022-06-27. _Open Review_ , 62(1):1–62, 2022. 

- [6] Eloi Alonso, Adam Jelley, Vincent Micheli, Anssi Kanervisto, Amos Storkey, Tim Pearce, and François Fleuret. Diffusion for world modeling: Visual details matter in atari. In _The Thirty-eighth Annual Conference on Neural Information Processing Systems_ , 2024. URL `https://openreview.net/forum?id=NadTwTODgC` . 

- [7] Vincent Micheli, Eloi Alonso, and François Fleuret. Efficient world models with contextaware tokenization. In _Forty-first International Conference on Machine Learning_ , 2024. URL `https://openreview.net/forum?id=BiWIERWBFX` . 

- [8] Decart, Julian Quevedo, Quinn McIntyre, Spruce Campbell, Xinlei Chen, and Robert Wachen. Oasis: A universe in a transformer. 2024. URL `https://oasis-model.github.io/` . 

- [9] Jake Bruce, Michael Dennis, Ashley Edwards, Jack Parker-Holder, Yuge Shi, Edward Hughes, Matthew Lai, Aditi Mavalankar, Richie Steigerwald, Chris Apps, Yusuf Aytar, Sarah Bechtle, Feryal Behbahani, Stephanie Chan, Nicolas Heess, Lucy Gonzalez, Simon Osindero, Sherjil Ozair, Scott Reed, Jingwei Zhang, Konrad Zolna, Jeff Clune, Nando de Freitas, Satinder Singh, and Tim Rocktäschel. Genie: Generative interactive environments, 2024. URL `https: //arxiv.org/abs/2402.15391` . 

- [10] Team HunyuanWorld. Hunyuanworld 1.0: Generating immersive, explorable, and interactive 3d worlds from words or pixels. _arXiv preprint_ , 2025. 

- [11] Julian Quevedo, Ansh Kumar Sharma, Yixiang Sun, Varad Suryavanshi, Percy Liang, and Sherry Yang. Worldgym: World model as an environment for policy evaluation, 2025. URL `https://arxiv.org/abs/2506.00613` . 

12 

- [12] Mahmoud Assran, Quentin Duval, Ishan Misra, Piotr Bojanowski, Pascal Vincent, Michael Rabbat, Yann LeCun, and Nicolas Ballas. Self-supervised learning from images with a jointembedding predictive architecture. In _Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition_ , pages 15619–15629, 2023. 

- [13] Adrien Bardes, Quentin Garrido, Jean Ponce, Xinlei Chen, Michael Rabbat, Yann LeCun, Mido Assran, and Nicolas Ballas. V-jepa: Latent video prediction for visual representation learning. 2023. 

- [14] Mido Assran, Adrien Bardes, David Fan, Quentin Garrido, Russell Howes, Matthew Muckley, Ammar Rizvi, Claire Roberts, Koustuv Sinha, Artem Zholus, et al. V-jepa 2: Self-supervised video models enable understanding, prediction and planning. _arXiv preprint arXiv:2506.09985_ , 2025. 

- [15] Zijian Dong, Li Ruilin, Yilei Wu, Thuan Tinh Nguyen, Joanna Su Xian Chong, Fang Ji, Nathanael Ren Jie Tong, Christopher Li Hsian Chen, and Juan Helen Zhou. Brain-JEPA: Brain dynamics foundation model with gradient positioning and spatiotemporal masking. In _The Thirty-eighth Annual Conference on Neural Information Processing Systems_ , 2024. URL `https://openreview.net/forum?id=gtU2eLSAmO` . 

- [16] Alif Munim, Adibvafa Fallahpour, Teodora Szasz, Ahmadreza Attarpour, River Jiang, Brana Sooriyakanthan, Maala Sooriyakanthan, Heather Whitney, Jeremy Slivnick, Barry Rubin, Wendy Tsang, and Bo Wang. Echojepa: A latent predictive foundation model for echocardiography, 2026. URL `https://arxiv.org/abs/2602.02603` . 

- [17] Jean Ponce, Basile Terver, Martial Hebert, and Michael Arbel. Dual perspectives on noncontrastive self-supervised learning. In _The Fourteenth International Conference on Learning Representations_ , 2026. URL `https://openreview.net/forum?id=f5MC1G6XhB` . 

- [18] Gaoyue Zhou, Hengkai Pan, Yann LeCun, and Lerrel Pinto. Dino-wm: World models on pre-trained visual features enable zero-shot planning. In _Proceedings of the 42nd International Conference on Machine Learning (ICML 2025)_ , 2025. 

- [19] Raktim Gautam Goswami, Prashanth Krishnamurthy, Yann LeCun, and Farshad Khorrami. Osvi-wm: One-shot visual imitation for unseen tasks using world-model-guided trajectory generation, 2025. URL `https://arxiv.org/abs/2505.20425` . 

- [20] Heejeong Nam, Quentin Le Lidec, Lucas Maes, Yann LeCun, and Randall Balestriero. Causaljepa: Learning world models through object-level latent interventions, 2026. URL `https: //arxiv.org/abs/2602.11389` . 

- [21] Vlad Sobal, Jyothir S V, Siddhartha Jalagam, Nicolas Carion, Kyunghyun Cho, and Yann LeCun. Joint embedding predictive architectures focus on slow features, 2022. URL `https: //arxiv.org/abs/2211.10831` . 

- [22] Vlad Sobal, Wancong Zhang, Kyunghyun Cho, Randall Balestriero, Tim G. J. Rudner, and Yann LeCun. Stress-testing offline reward-free reinforcement learning: A case for planning with latent dynamics models. In _7th Robot Learning Workshop: Towards Robots with Human-Level Abilities_ , 2025. URL `https://openreview.net/forum?id=jON7H6A9UU` . 

- [23] Adrien Bardes, Jean Ponce, and Yann LeCun. VICReg: Variance-invariance-covariance regularization for self-supervised learning. In _International Conference on Learning Representations_ , 2022. URL `https://openreview.net/forum?id=xm6YD62D1Ub` . 

- [24] Randall Balestriero and Yann LeCun. Contrastive and non-contrastive self-supervised learning recover global and local spectral embedding methods. _Advances in Neural Information Processing Systems_ , 35:26671–26685, 2022. 

- [25] Randall Balestriero and Yann LeCun. Lejepa: Provable and scalable self-supervised learning without the heuristics, 2025. URL `https://arxiv.org/abs/2511.08544` . 

- [26] David Ha and Jürgen Schmidhuber. Recurrent world models facilitate policy evolution. _Advances in neural information processing systems_ , 31, 2018. 

13 

- [27] Danijar Hafner, Timothy Lillicrap, Jimmy Ba, and Mohammad Norouzi. Dream to control: Learning behaviors by latent imagination. In _International Conference on Learning Representations_ , 2020. URL `https://openreview.net/forum?id=S1lOTC4tDS` . 

- [28] Danijar Hafner, Timothy Lillicrap, Mohammad Norouzi, and Jimmy Ba. Mastering atari with discrete world models. _arXiv preprint arXiv:2010.02193_ , 2020. 

- [29] Danijar Hafner, Jurgis Pasukonis, Jimmy Ba, and Timothy Lillicrap. Mastering diverse domains through world models. _arXiv preprint arXiv:2301.04104_ , 2023. 

- [30] J Testud, J Richalet, A Rault, and J Papon. Model predictive heuristic control: Applications to industial processes. _Automatica_ , 14(5):413–428, 1978. 

- [31] Nicklas Hansen, Xiaolong Wang, and Hao Su. Temporal difference learning for model predictive control. In _International Conference on Machine Learning (ICML)_ , 2022. 

- [32] Nicklas Hansen, Hao Su, and Xiaolong Wang. TD-MPC2: Scalable, robust world models for continuous control. In _The Twelfth International Conference on Learning Representations_ , 2024. URL `https://openreview.net/forum?id=Oxh5CstDJU` . 

- [33] Amir Bar, Gaoyue Zhou, Danny Tran, Trevor Darrell, and Yann LeCun. Navigation world models, 2025. URL `https://arxiv.org/abs/2412.03572` . 

- [34] Alexey Dosovitskiy. An image is worth 16x16 words: Transformers for image recognition at scale. _arXiv preprint arXiv:2010.11929_ , 2020. 

- [35] Sergey Ioffe and Christian Szegedy. Batch normalization: Accelerating deep network training by reducing internal covariate shift, 2015. URL `https://arxiv.org/abs/1502.03167` . 

- [36] Jimmy Lei Ba, Jamie Ryan Kiros, and Geoffrey E Hinton. Layer normalization. _arXiv preprint arXiv:1607.06450_ , 2016. 

- [37] William Peebles and Saining Xie. Scalable diffusion models with transformers. In _Proceedings of the IEEE/CVF international conference on computer vision_ , pages 4195–4205, 2023. 

- [38] Thomas W Epps and Lawrence B Pulley. A test for normality based on the empirical characteristic function. _Biometrika_ , 70(3):723–726, 1983. 

- [39] Harald Cramér and Herman Wold. Some theorems on distribution functions. _Journal of the London Mathematical Society_ , 1(4):290–294, 1936. 

- [40] Reuven Y Rubinstein and Dirk P Kroese. _The cross-entropy method: a unified approach to combinatorial optimization, Monte-Carlo simulation and machine learning_ . Springer Science & Business Media, 2004. 

- [41] Maxime Oquab, Timothée Darcet, Théo Moutakanni, Huy V. Vo, Marc Szafraniec, Vasil Khalidov, Pierre Fernandez, Daniel HAZIZA, Francisco Massa, Alaaeldin El-Nouby, Mido Assran, Nicolas Ballas, Wojciech Galuba, Russell Howes, Po-Yao Huang, Shang-Wen Li, Ishan Misra, Michael Rabbat, Vasu Sharma, Gabriel Synnaeve, Hu Xu, Herve Jegou, Julien Mairal, Patrick Labatut, Armand Joulin, and Piotr Bojanowski. DINOv2: Learning robust visual features without supervision. _Transactions on Machine Learning Research_ , 2024. ISSN 2835-8856. URL `https://openreview.net/forum?id=a68SUt6zFt` . Featured Certification. 

- [42] Olivier J Hénaff, Robbe LT Goris, and Eero P Simoncelli. Perceptual straightening of natural videos. _Nature neuroscience_ , 22(6):984–991, 2019. 

- [43] Francesco Margoni, Luca Surian, and Renée Baillargeon. The violation-of-expectation paradigm: A conceptual overview. _Psychological Review_ , 131(3):716, 2024. 

- [44] Quentin Garrido, Nicolas Ballas, Mahmoud Assran, Adrien Bardes, Laurent Najman, Michael Rabbat, Emmanuel Dupoux, and Yann LeCun. Intuitive physics understanding emerges from self-supervised pretraining on natural videos. _arXiv preprint arXiv:2502.11831_ , 2025. 

14 

- [45] Florian Bordes, Quentin Garrido, Justine T Kao, Adina Williams, Michael Rabbat, and Emmanuel Dupoux. Intphys 2: Benchmarking intuitive physics understanding in complex synthetic environments, 2025. URL `https://arxiv.org/abs/2506.09849` . 

- [46] Ilya Kostrikov, Ashvin Nair, and Sergey Levine. Offline reinforcement learning with implicit q-learning. _arXiv preprint arXiv:2110.06169_ , 2021. 

- [47] Seohong Park, Kevin Frans, Benjamin Eysenbach, and Sergey Levine. OGBench: Benchmarking offline goal-conditioned RL. In _The Thirteenth International Conference on Learning Representations_ , 2025. URL `https://openreview.net/forum?id=M992mjgKzI` . 

- [48] Dibya Ghosh, Abhishek Gupta, Ashwin Reddy, Justin Fu, Coline Devin, Benjamin Eysenbach, and Sergey Levine. Learning to reach goals via iterated supervised learning. _arXiv preprint arXiv:1912.06088_ , 2019. 

- [49] Randall Balestriero, Hugues Van Assel, Sami BuGhanem, and Lucas Maes. stable-pretrainingv1: Foundation model research made simple, 2025. URL `https://arxiv.org/abs/2511. 19484` . 

- [50] Lucas Maes, Quentin Le Lidec, Dan Haramati, Nassim Massaudi, Damien Scieur, Yann LeCun, and Randall Balestriero. stable-worldmodel-v1: Reproducible world modeling research and evaluation, 2026. URL `https://arxiv.org/abs/2602.08968` . 

- [51] Adam Paszke, Sam Gross, Francisco Massa, Adam Lerer, James Bradbury, Gregory Chanan, Trevor Killeen, Zeming Lin, Natalia Gimelshein, Luca Antiga, Alban Desmaison, Andreas Köpf, Edward Yang, Zach DeVito, Martin Raison, Alykhan Tejani, Sasank Chilamkurthy, Benoit Steiner, Lu Fang, Junjie Bai, and Soumith Chintala. Pytorch: An imperative style, high-performance deep learning library, 2019. URL `https://arxiv.org/abs/1912.01703` . 

- [52] Mark Towers, Ariel Kwiatkowski, Jordan Terry, John U Balis, Gianluca De Cola, Tristan Deleu, Manuel Goulão, Andreas Kallinteris, Markus Krimmel, Arjun KG, et al. Gymnasium: A standard interface for reinforcement learning environments. _arXiv preprint arXiv:2407.17032_ , 2024. 

- [53] Yuval Tassa, Yotam Doron, Alistair Muldal, Tom Erez, Yazhe Li, Diego de Las Casas, David Budden, Abbas Abdolmaleki, Josh Merel, Andrew Lefrancq, et al. Deepmind control suite. _arXiv preprint arXiv:1801.00690_ , 2018. 

- [54] Christian Internò, Robert Geirhos, Markus Olhofer, Sunny Liu, Barbara Hammer, and David Klindt. AI-generated video detection via perceptual straightening. In _The Thirty-ninth Annual Conference on Neural Information Processing Systems_ , 2025. URL `https://openreview. net/forum?id=LsmUgStXby` . 

- [55] Ying Wang, Oumayma Bounou, Gaoyue Zhou, Randall Balestriero, Tim GJ Rudner, Yann LeCun, and Mengye Ren. Temporal straightening for latent planning. _arXiv preprint arXiv:2603.12231_ , 2026. 

## **A SIGReg** 

SIGReg proposes to match the distribution of embeddings towards the isotropic Gaussian target distribution. Achieving that match in high-dimension is gracefully done by combining two statistical components (i) Cramer-Wold theorem, and (ii) the univariate Epps-Pulley test-statistic. In short, SIGReg first produces _M_ unit-norm directions _**u**_[(] _[m]_[)] and projects the embeddings _**Z**_ onto them as 

**==> picture [262 x 12] intentionally omitted <==**

where the directions are sampled uniformly on the hypersphere. Then, SIGReg performs univariate distribution matching as 

**==> picture [260 x 30] intentionally omitted <==**

15 

with _T_ the univariate Epps-Pulley test-statistic 

**==> picture [292 x 24] intentionally omitted <==**

where the empirical characteristic function (ECF) is defined as _ϕN_ ( _t_ ; _**h**_ ) = _N_ 1 � _Nn_ =1 _[e][it]_ _**[h]**[n]_[,] _[ w]_[ is a] weighting function, e.g., _w_ ( _t_ ) = _e[−]_ 2 _[t] λ_[2][2] . Lastly, because the target is an isotropic Gaussian in R _[D]_ , the univariate projection through _**u**_[(] _[m]_[)] makes the univariate target distribution _ϕ_ 0 the standard Gaussian _N_ (0 _,_ 1). By Cramér–Wold, matching all 1D marginals implies matching the joint distribution, i.e., in the asymptotic limit over _M_ we have the following weak convergence result SIGReg( _**Z**_ ) _→_ 0 _⇐⇒_ P _**Z** → N_ (0 _,_ _**I**_ ) _._ (Cramer-Wold) Practically, the integral in equation EP employs a quadrature scheme, e.g., trapezoid with _T_ nodes uniformly distributed in [0 _._ 2 _,_ 4]. 

SIGReg( _**Z**_ ) _→_ 0 _⇐⇒_ P _**Z** → N_ (0 _,_ _**I**_ ) _._ (Cramer-Wold) 

## **B Cross-Entropy Method** 

The _Cross-Entropy Method_ (CEM) [40] is a sampling-based (zero-order) optimization algorithm. Intuitively, CEM is an iterative sampling procedure that progressively refines a plan, defined as a sequence of actions, at each iteration. 

At every iteration, the algorithm samples a pool of candidate plans from a distribution, typically a Gaussian (with initial parameters _µ_ = **0** and _σ_ = **I** ). Next, each candidate plan is evaluated using the world model, and a cost is associated with it. The algorithm then selects the top _k_ plans with the lowest cost, referred to as _elites_ . These elites are used to compute statistics that update the parameters of the sampling distribution for the next iteration. Through this iterative process, the method explores the action space while gradually concentrating the sampling distribution around regions associated with lower costs. The final action plan is obtained from the mean of the sampling distribution at the last iteration. 

However, in non-convex settings, there is no guarantee that the solution to which CEM converges is a global optimum. Furthermore, CEM suffers from the curse of dimensionality and becomes increasingly difficult to apply when the action space is large. 

In our experiments, we use a CEM solver with 300 sampled action sequences per iteration and perform 30 optimization steps. At each step, the top 30 candidates are selected as elites to update the sampling distribution. We provide the algorithm pseudo-code in Alg. 2. 

**Algorithm 2** Cross-Entropy Method (CEM) for Action Sequence Optimization 

**Require:** World model _f_ , planning horizon _H_ , number of samples _N_ , number of elites _K_ , number of iterations _T_ 1: Initialize sampling distribution parameters _µ_ 0 = **0** , Σ0 = _I_ 2: **for** _t_ = 1 to _T_ **do** 3: Sample _N_ candidate action sequences _{a_[(] 1: _[i]_[)] _H[}] i[N]_ =1 _[∼N]_[(] _[µ][t][−]_[1] _[,]_[ Σ] _[t][−]_[1][)] 4: **for** _i_ = 1 to _N_ **do** 5: Roll out _a_[(] 1: _[i]_[)] _H_[in the world model] _[ f]_ 6: Compute cost _J_[(] _[i]_[)] 7: **end for** 8: Select the _K_ sequences with lowest cost (elites) 9: Update distribution parameters using elite set: 10: _µt ← K_[1] � _i∈E[a]_ 1:[(] _[i]_[)] _H_ 11: Σ _t ←_ Var _i∈E a_[(] 1: _[i]_[)] _H_ � � 12: **end for** 13: **return** best action sequence found or first action of _µT_ 

16 

## **C Baselines** 

## **C.1 DINO-WM** 

DINO world model (DINO-WM) focused on learning a predictor by leveraging DINOv2 frozen pre-trained representation to avoid collapse. Because not trained end-to-end, the loss simply is to minimize the predicted next-embedding with the ground trught next-state embedding produced by DINOv2. 

**==> picture [284 x 30] intentionally omitted <==**

We use the same setup as the original paper [18] (architecture, hyper-paremeters, etc..) 

## **C.2 PLDM** 

PLDM [22] proposed a method for learning an end-to-end joint-embedding predictive architecture (JEPA). To avoid collapse, their approach takes inspiration from the variance-invariance-covariance regularization (VICReg, [23]) with extra terms to take into account the temporality of the next state prediction. The PLDM objective is the following: 

**==> picture [358 x 11] intentionally omitted <==**

where, 

**==> picture [222 x 239] intentionally omitted <==**

**==> picture [144 x 30] intentionally omitted <==**

with _**z** t_[(] _[i]_[)] _∈_ R _[D]_ correspond to step _t ∈_ [ _T_ ] of trajectory _i ∈_ [ _B_ ] and _T_ is trajectory length and _B_ the batch size, and _**Z** t ∈_ R _[B][×][D]_ denote the matrix whose _i_ -th row is _**z** t_[(] _[i]_[)][, i.e.,] 

**==> picture [76 x 46] intentionally omitted <==**

17 

Let _**Z**_[¯] _t_ be the row-centered version of _**Z** t_ : 

**==> picture [92 x 21] intentionally omitted <==**

Then, for each time step _t_ and feature dimension _d_ , the variance across the batch is 

**==> picture [196 x 34] intentionally omitted <==**

and the covariance matrix across feature dimensions is 

**==> picture [146 x 21] intentionally omitted <==**

Similarly, for the temporal regularization, let _**Z**_[(] _[i]_[)] _∈_ R _[T][ ×][D]_ denote the matrix whose _t_ -th row is _**z** t_[(] _[i]_[)][,] and let _**Z**_[¯][(] _[i]_[)] be its row-centered version: 

**==> picture [110 x 21] intentionally omitted <==**

Then the variance across time is 

**==> picture [196 x 34] intentionally omitted <==**

and the temporal covariance matrix is 

**==> picture [176 x 21] intentionally omitted <==**

_**z**_ ˆ _t_[(] _[i]_[)] _∈_ R _[d]_ is the predicted embedding at step _t_ for traj _i_ using the predictor. _**a**_[(] _t[i]_[)] _∈_ R _[A]_ is the action associated to step _t_ and _**a**_ ˆ[(] _t[i]_[)] _∈_ R _[A]_ is the predicted action for the inverse dynamic model (IDM) idm( _**z** t,_ _**z** t_ +1). 

We select PLDM hyperparameters via a grid search over the loss coefficients. Since the overall objective includes six tunable weights ( _α_ , _β_ , _γ_ , _ζ_ , _ν_ , _µ_ ), an exhaustive search over all combinations is not tractable ( _O_ ( _n_[6] )). Moreover, the original PLDM study reports coefficients that were extensively tuned per environment and dataset, which limits their transferability. We start from the set of hyperparameters from the config provided in their open-source codebase. We motivate this choice by mentioning that no mention of the time-var and time-cov regularization term are mentionned in the original paper. We then perform a grid search for each initial loss coefficient over 256 configurations on Push-T and keep the one performing the best on a held-out set. We report the best hyperparameters found in Table 2. We kept these coefficients fixed for all training. 

|**Loss coeffcient**|**Initial value**|
|---|---|
|_α_|18.0|
|_β_|12|
|_γ_|0.2|
|_ζ_|0.7|
|_ν_|0.0|
|_µ_|0.0|



Table 2: Best coefficient found from grid search. 

## **C.3 GC-RL** 

To evaluate downstream control, we use goal-conditioned reinforcement learning (GC-RL) with offline training. In particular, we consider goal-conditioned variants of Implicit Q-Learning (IQL) and Implicit Value Learning (IVL). In both cases, observations and goals are encoded using DINOv2 patch embeddings, and policies are trained from offline datasets. Training proceeds in two phases: first learning a value function (and optionally a Q-function), followed by policy extraction via advantage-weighted regression. 

18 

**GCIQL** Implicit Q-Learning (IQL) [46] is an offline reinforcement learning algorithm that avoids querying out-of-distribution actions by learning a value function via expectile regression. In the goal-conditioned setting, the algorithm learns both a Q-function _Qψ_ ( _st, at, g_ ) and a value function _Vθ_ ( _st, g_ ) conditioned on a goal _g_ . 

The Q-function is trained with Bellman regression, bootstrapping from a target value network _Vθ_ ¯: 

**==> picture [302 x 19] intentionally omitted <==**

where _mt_ = 0 if _st_ = _g_ (terminal transition) and _mt_ = 1 otherwise. 

The value network is trained using expectile regression against targets from the target Q-network _Qψ_ ¯[:] 

**==> picture [216 x 14] intentionally omitted <==**

where the expectile loss is defined as 

**==> picture [114 x 12] intentionally omitted <==**

The total critic loss is given by 

**==> picture [78 x 11] intentionally omitted <==**

**GCIVL** Implicit Value Learning (IVL) [47] simplifies IQL by removing the Q-function and learning the value function directly through bootstrapped targets. The value network _Vθ_ ( _st, g_ ) is trained via expectile regression against a target network _Vθ_ ¯: 

**==> picture [264 x 14] intentionally omitted <==**

As in IQL, _L_[2] _τ_[denotes the asymmetric expectile loss and] _[ γ]_[is the discount factor.] 

**Policy extraction.** For both GCIQL and GCIVL, the policy _πθ_ ( _st, g_ ) is trained via advantageweighted regression (AWR). The policy objective is 

**==> picture [240 x 13] intentionally omitted <==**

where the advantage is computed as 

**==> picture [200 x 11] intentionally omitted <==**

and _β_ is an inverse temperature parameter controlling the strength of advantage weighting. 

## **C.4 GCBC** 

As a simple imitation learning baseline, we consider Goal-Conditioned Behavioral Cloning (GCBC) [48]. GCBC trains a goal-conditioned policy _πθ_ ( _st, g_ ) to reproduce expert actions given the current observation _st_ and a goal observation _g_ . In our implementation, both observations and goals are encoded using DINOv2 patch embeddings before being provided to the policy network. 

The policy is trained via supervised learning on an offline dataset _D_ of state-action-goal tuples. Specifically, the objective minimizes the mean squared error between the predicted action and the action taken in the dataset: 

**==> picture [176 x 13] intentionally omitted <==**

where _st_ denotes the observation embedding, _g_ the goal embedding, and _at_ the corresponding expert action. 

19 

## **D Implementation details** 

We apply a frame-skip of 5, grouping consecutive actions between frames into a single action block. This choice enables computationally efficient longer-horizon predictions while maintaining informative temporal transitions. We use a batch size of 128 with sub-trajectories of size 4 corresponding to 4 frames and 4 blocks of 5 actions. Each frame is 224 _×_ 224 pixels. All the training scripts were made with **stable-pretraining** [49]. 

**Encoder Architecture.** The encoder is a Vision Transformer Tiny (ViT-Tiny) model from the Hugging Face library, using a patch size of 14. 

**Predictor Architecture.** The predictor is implemented as a ViT-S backbone with learned positional embeddings and causal masking over the observation history. The history length is set to 3 for the _PushT_ and _OGBench-Cube_ environments, and to 1 for _TwoRoom_ . During planning, the predictor is used autoregressively to generate rollouts of future latent states. **Decoder (Visualization Only).** For visualization, we decode the `[CLS]` token embedding (192 dim) from the last encoder layer into an image using a lightweight transformer decoder. The `[CLS]` representation is first projected to a hidden dimension and used as the key and value in cross-attention. A fixed set of learnable query tokens, one for each patch of the target image, interacts with this global representation through several cross-attention layers with residual MLP blocks. For an image of size 224 _×_ 224 with patch size 16, this corresponds to _P_ = (224 _/_ 16)[2] = 196 learnable query tokens. The resulting patch embeddings are then linearly projected to 16 _×_ 16 _×_ 3 pixel patches and rearranged to produce a 224 _×_ 224 RGB image. This decoder is used only as a diagnostic tool to visualize what visual information is retained in the `[CLS]` representation. 

**Planning solver.** For planning, we use the Cross-Entropy Method (CEM). At each planning step, CEM samples 300 candidate action sequences and optimizes them for a maximum of 30 iterations in _PushT_ and 10 iterations in the other environments. At each iteration, the top 30 trajectories are retained to update the sampling distribution, and the initial sampling variance is set to 1. The planning horizon is set to 5 steps, which corresponds to 25 environment timesteps due to the use of a frame skip of 5. We employ a receding-horizon Model Predictive Control (MPC) scheme with a horizon of 5, meaning that the entire optimized action sequence is executed before replanning. This configuration follows the setup used in [18]. 

**Implementation and hardware.** All experiments are implemented using the `stable-worldmodel` [50] framework. Training relies on the `stable-pretraining` [49] library, while evaluation is performed using PyTorch [51] and Gymnasium [52]. Both training and planning were performed on a single NVIDIA L40S GPU. 

## **E Environment & Dataset** 

- a) **TwoRoom** is a simple continuous 2D navigation task introduced by Sobal et al. [22]. The environment consists of two rooms separated by a wall with a single door connecting them. The agent (represented as a red dot) must navigate from a random starting position in one room to a randomly sampled target location in the other room, which requires passing through the door. We collect 10,000 episodes with an average trajectory length of 92 steps. The data are generated using a simple noisy heuristic policy that first directs the agent toward the door along a straight-line path and then toward the target location once the agent has crossed into the other room. Each world model is trained on this dataset for 10 epochs. 

- b) **PushT** is a continuous 2D manipulation task in which an agent (represented as a blue dot) must push a T-shaped block to match a target configuration, with interactions restricted to pushing actions. We follow the same setup and dataset as Zhou et al. [18], which contains 20,000 expert episodes with an average length of 196 steps. However, we train each world model for only 10 epochs. Empirically, we observe that 10 epochs are sufficient to reach the best performance, matching the results reported in the DINO-WM paper. 

- c) **OGBench-Cube** is a continuous 3D robotic manipulation task in which a robotic arm with an end-effector must pick up a cube and place it at a target location. Originally introduced by 

20 

**==> picture [397 x 259] intentionally omitted <==**

**----- Start of picture text -----**<br>
Context Input Open Loop Prediction<br>T = 0 5 10 15 20 25 30 35<br>Context Input Open Loop Prediction<br>T = 0 5 10 15 20 25 30 35<br>Real<br>Imagined<br>Real<br>Imagined<br>**----- End of picture text -----**<br>


Figure 11: **Additional predictor rollouts on PushT (top) and OGBench-Cube (bottom).** Same setup as Fig. 7: three context frames are encoded into latent representations, and the predictor autoregressively generates future latent states conditioned on the action sequence. All predictions are decoded using a decoder not used during training. On PushT, the imagined trajectory closely tracks the real one, accurately capturing both agent and block motion. On OGBench-Cube, the model preserves the overall scene layout and cube displacement but loses finer details such as end-effector orientation at longer horizons, consistent with the lower probing accuracy on rotational quantities reported in Tab. 4. 

   - Park et al. [47], we consider only the single-cube variant. We collect 10,000 episodes, each consisting of 200 steps. The data are generated using the data-collection heuristic provided in the benchmark library. Each world model is trained on this dataset for 10 epochs. 

- d) **Reacher** is a continuous control environment from the DeepMind Control Suite [53]. The task consists of controlling a two-joint robotic arm to reach a target location in a 2D plane. Following the setup used in DINO-WM, we consider the variant where success is defined by the perfect alignment of the arm joints with the target configuration required to reach the goal position. We train each world model for 10 epochs on a dataset of 10,000 episodes, each with 200 steps. The data are collected using a Soft Actor-Critic policy. 

## **F Evaluation Details** 

## **F.1 Control** 

We evaluate LeWM on goal-conditioned control tasks in the three environments introduced previously. Control performance is measured using two parameters: the evaluation budget and the distance to the goal. The evaluation budget corresponds to the maximum number of actions the agent is allowed to execute in the environment. The goal distance determines how far in the future the goal state is sampled relative to the initial state. During evaluation, trajectories are sampled from the offline dataset. The initial state is chosen by randomly sampling a state from a trajectory in the dataset, while the goal state corresponds to a state occurring several timesteps later in the same trajectory. This ensures that the goal is reachable and consistent with the dataset dynamics. In _TwoRoom_ , the evaluation budget is set to 150 steps and the goal state is sampled 100 timesteps in the future. In _PushT_ , the evaluation budget is 50 steps and the goal is sampled 25 timesteps in the future. In _OGBench-Cube_ and _Reacher_ , the evaluation budget is 50 steps, and the goal is sampled 25 timesteps in the future. 

21 

## **F.2 Probing** 

We use probing to analyze the information contained in the learned latent representations across the three environments. Specifically, we train both linear and non-linear probes to predict physical quantities from the latent embeddings. Linear probes evaluate whether the information is linearly accessible in the latent space, while non-linear probes assess whether the information is present but potentially entangled. 

For each probe, we report the mean squared error (MSE) and the Pearson correlation coefficient between the predicted and ground-truth quantities. 

The probed variables differ across environments. In _TwoRoom_ , we probe the 2D position of the agent (Tab. 3). In _PushT_ , we probe both the state of the agent and the state of the block (Tab. 1). In _OGBench-Cube_ , we probe the position of the cube and the position of the robot end-effector (Tab. 4). 

Table 3: **Physical Latent Probing results on TwoRoom.** Although LeWM underperforms PLDM in downstream planning on this environment, it matches or outperforms PLDM across all probing metrics, and both methods substantially outperform DINO-WM on the linear probe. This suggests that the learned latent space captures the underlying physical state equally well and that the planning gap is not due to a less informative representation but rather to other factors such as the dynamics model or the planning procedure itself. 

|**Model**|**Agent Position**<br>Linear<br>MLP<br>MSE _↓_<br>r _↑_<br>MSE _↓_<br>r _↑_|**Agent Position**<br>Linear<br>MLP<br>MSE _↓_<br>r _↑_<br>MSE _↓_<br>r _↑_|
|---|---|---|
||Linear<br>MSE _↓_<br>r _↑_||
|DINO-WM<br>PLDM|0_._488_±_0_._451<br>0_._824<br>0_._008_±_0_._041<br>0_._996|0_._000_±_0_._000<br>0_._999<br>0_._000_±_0_._000<br>1_._000|
|LeWM|0_._008_±_0_._018<br>0_._996|0_._000_±_0_._000<br>1_._000|



## **F.3 Violation-of-expectation** 

We evaluate physical understanding using the violation-of-expectation (VoE) framework across three environments. In each environment, we generate three types of trajectories: an unperturbed reference trajectory, a trajectory containing a visual perturbation, and a trajectory containing a physical perturbation. Visual perturbations correspond to abrupt color changes of an object, while physical perturbations correspond to teleporting objects to random positions, thereby violating physical continuity. Examples of trajectories are shown in Figure 12. 

**TwoRoom.** In the _TwoRoom_ environment, the agent is controlled by an expert policy that navigates toward a goal position. We generate three trajectories: (1) an unperturbed trajectory, (2) a trajectory where the color of the agent changes midway through the episode, and (3) a trajectory where the agent is teleported to a random position at the same timestep. The resulting surprise signals for PLDM and DINO-WM are shown in the left panels of Figures 13 and 14, respectively. 

**PushT.** In the _PushT_ environment, the agent is controlled by a random policy biased toward interacting with the block. As before, we construct three trajectories: (1) an unperturbed trajectory, (2) a trajectory where the color of the block changes abruptly during the episode, and (3) a trajectory where both the agent and the block are teleported to random positions at the perturbation timestep. The corresponding surprise signals for PLDM and DINO-WM are shown in the center panels of Figures 13 and 14. 

**OGBench-Cube.** In the _OGBench-Cube_ environment, the agent follows an expert policy that picks up the cube and places it at a target position. We again consider three trajectories: (1) an unperturbed trajectory, (2) a trajectory where the cube’s color changes during the episode, and (3) a trajectory where the cube is teleported to a random position midway through the trajectory. The resulting surprise signals for PLDM and DINO-WM are shown in the right panels of Figures 13 and 14. 

22 

**==> picture [396 x 40] intentionally omitted <==**

**==> picture [396 x 40] intentionally omitted <==**

**==> picture [396 x 40] intentionally omitted <==**

**==> picture [396 x 40] intentionally omitted <==**

**==> picture [396 x 40] intentionally omitted <==**

**==> picture [396 x 40] intentionally omitted <==**

**==> picture [396 x 40] intentionally omitted <==**

**==> picture [396 x 40] intentionally omitted <==**

**==> picture [396 x 40] intentionally omitted <==**

Figure 12: **Example of trajectories used for the Violation of Expectation experiments** (Sec. 5.2). For each environment, the first row corresponds to the unperturbed trajectory, the second row corresponds to a trajectory where a visual perturbation occurs and the third row displays trajectories where the state of the system is randomly reset in the middle of the trajectory. The frame where the perturbation occurs is highlighted in red. 

**==> picture [386 x 102] intentionally omitted <==**

**----- Start of picture text -----**<br>
TwoRoom - Surprise PushT - Surprise Cube - Surprise<br>agent teleport 20 state teleport 20 cube teleport<br>20 agent color block color cube color<br>no perturb. no perturb. no perturb.<br>perturb. applied 15 perturb. applied 15 perturb. applied<br>10 10 10<br>5 5<br>0<br>0 20 40 60 80 0 20 40 60 80 0 10 20 30 40<br>Environment step Environment step Environment step<br>MSE (Prediction Error) MSE (Prediction Error) MSE (Prediction Error)<br>**----- End of picture text -----**<br>


Figure 13: **Violation-of-expectation evaluation with PLDM.** From left to right: _TwoRoom_ , _PushT_ , and _OGBench-Cube_ . Surprise is plotted over time for unperturbed, visually perturbed, and physically perturbed trajectories. In _TwoRoom_ and _PushT_ , the model assigns significantly higher surprise to both visual and physical perturbations. In _OGBench-Cube_ , the increase in surprise is weaker and not consistently significant. 

23 

Table 4: **Physical latent probing results on OGBench-Cube.** LeWM matches or outperforms PLDM on most properties and achieves the best results on positional quantities such as block position and end-effector position. DINO-WM retains a clear advantage on dynamic and rotational properties (joint velocity, end-effector yaw), likely because such quantities benefit from the richer visual priors learned during large-scale pretraining. All three methods struggle to recover block orientation (quaternion and yaw), suggesting that fine-grained rotational information remains difficult to encode in compact latent spaces regardless of the training strategy. 

|**Property**<br>**Model**|**Linear**<br>MSE _↓_<br>r _↑_|**MLP**<br>MSE _↓_<br>r _↑_|
|---|---|---|
|Joint Position<br>DINO-WM<br>PLDM<br>LeWM|0_._960_±_1_._150<br>0_._808<br>0_._372_±_1_._172<br>0_._695<br>0_._352_±_1_._173<br>0_._706|0_._200_±_0_._967<br>0_._870<br>0_._340_±_1_._164<br>0_._728<br>0_._330_±_1_._157<br>0_._742|
|Joint Velocity<br>DINO-WM<br>PLDM<br>LeWM|0_._792_±_0_._748<br>0_._763<br>1_._016_±_0_._905<br>0_._115<br>1_._021_±_0_._902<br>0_._095|0_._263_±_0_._683<br>0_._852<br>0_._661_±_0_._830<br>0_._536<br>0_._818_±_0_._899<br>0_._386|
|End-Effector Position<br>DINO-WM<br>PLDM<br>LeWM|0_._024_±_0_._010<br>0_._996<br>0_._052_±_0_._073<br>0_._974<br>0_._018_±_0_._025<br>0_._991|0_._004_±_0_._003<br>0_._999<br>0_._013_±_0_._029<br>0_._993<br>0_._003_±_0_._004<br>0_._998|
|End-Effector Yaw<br>DINO-WM<br>PLDM<br>LeWM|3_._317_±_1_._016<br>0_._828<br>0_._996_±_0_._165<br>0_._056<br>0_._980_±_0_._295<br>0_._124|0_._167_±_0_._168<br>0_._917<br>0_._985_±_0_._207<br>0_._117<br>0_._952_±_0_._369<br>0_._213|
|Gripper<br>DINO-WM<br>PLDM<br>LeWM|0_._114_±_0_._095<br>0_._943<br>0_._234_±_0_._169<br>0_._876<br>0_._121_±_0_._111<br>0_._938|0_._038_±_0_._060<br>0_._982<br>0_._066_±_0_._111<br>0_._967<br>0_._048_±_0_._079<br>0_._976|
|Block Position<br>DINO-WM<br>PLDM<br>LeWM|0_._085_±_0_._029<br>0_._991<br>0_._031_±_0_._023<br>0_._985<br>0_._007_±_0_._010<br>0_._997|0_._007_±_0_._007<br>0_._998<br>0_._003_±_0_._004<br>0_._999<br>0_._002_±_0_._003<br>0_._999|
|Block Quaternion<br>DINO-WM<br>PLDM<br>LeWM|1_._596_±_10_._457<br>0_._257<br>1_._021_±_12_._600<br>0_._066<br>1_._019_±_12_._596<br>0_._087|0_._769_±_8_._046<br>0_._411<br>0_._989_±_12_._140<br>0_._218<br>0_._963_±_11_._450<br>0_._224|
|Block Yaw<br>DINO-WM<br>PLDM<br>LeWM|4_._223_±_2_._530<br>0_._176<br>0_._996_±_0_._088<br>0_._061<br>0_._996_±_0_._094<br>0_._062|0_._916_±_0_._278<br>0_._304<br>0_._989_±_0_._140<br>0_._106<br>0_._973_±_0_._199<br>0_._164|
|**Overall**<br>DINO-WM<br>PLDM<br>LeWM|1_._162_±_1_._579<br>0_._725<br>0_._611_±_1_._875<br>0_._464<br>0_._592_±_1_._874<br>0_._477|0_._290_±_1_._202<br>0_._799<br>0_._503_±_1_._809<br>0_._600<br>0_._525_±_1_._714<br>0_._584|



## **G Ablations.** 

**Training variance.** To assess the stability of training, we retrain the model using multiple random seeds. As shown in Tab. 5, the resulting performance exhibits consistently high success rates with low variance across runs, indicating that the training procedure is stable and reproducible. 

**Embedding dimensions.** We study the impact of the embedding dimensionality on performance. As shown in Fig. 15, performance drops when the embedding dimension falls below a certain threshold (around 184), while increasing the dimension beyond this value yields diminishing returns and leads to performance saturation. **Number of projections in SIGReg.** We study the impact of the number of projections used in SIGReg. As shown in Fig. 15, varying the number of projections has little effect on performance in downstream control tasks. This suggests that the method is largely insensitive to this hyperparameter, 

24 

**==> picture [362 x 97] intentionally omitted <==**

**----- Start of picture text -----**<br>
TwoRoom - Surprise PushT - Surprise Cube - Surprise<br>400 agent teleport 400 state teleport 300 cube teleport<br>agent color block color cube color<br>no perturb. no perturb. no perturb.<br>300 perturb. applied 300 perturb. applied 250 perturb. applied<br>200 200<br>200<br>0 20 40 60 80 0 20 40 60 80 0 10 20 30 40<br>Environment step Environment step Environment step<br>MSE (Prediction Error) MSE (Prediction Error) MSE (Prediction Error)<br>**----- End of picture text -----**<br>


Figure 14: **Violation-of-expectation evaluation with DINO-WM.** From left to right: _TwoRoom_ , _PushT_ , and _OGBench-Cube_ . Surprise is plotted over time for unperturbed, visually perturbed, and physically perturbed trajectories. While the model detects both perturbations in _TwoRoom_ and _PushT_ , surprise does not increase significantly for either perturbation in _OGBench-Cube_ . 

**==> picture [386 x 94] intentionally omitted <==**

**----- Start of picture text -----**<br>
Push-T Push-T Push-T<br>100 100 100<br>95<br>80 90<br>90<br>60<br>80<br>PLDM 85<br>LeWM LeWM LeWM<br>40<br>80 70<br>8 24 96 192 384 64 256 512 1024 4 8 12 17 32<br>Embedding Dimension # Projections (SIGReg) # Integration Knots (SIGReg)<br>) ) )<br>Success Rate ( Success Rate ( Success Rate (<br>**----- End of picture text -----**<br>


Figure 15: **Ablation studies of key design choices in LeWM. Left:** effect of the embedding dimension; performance improves with larger embeddings but quickly saturates beyond a certain threshold. **Center:** effect of the number of random projections used in SIGReg; performance remains stable, indicating that this parameter is not critical. **Right:** effect of the number of integration knots used to compute the SIGReg loss; results are similarly insensitive to this parameter. 

and therefore it does not require careful tuning. In practice, this leaves _λ_ as the only effective hyperparameter to optimize. 

**Weight of SIGReg regularization.** We analyze the effect of the SIGReg regularization weight _λ_ . As shown in Fig.16, the method achieves high performance across a wide range of values for _λ_ . In particular, for _λ ∈_ [0 _._ 01 _,_ 0 _._ 2], the success rate remains above 80%. This indicates that the approach is robust to the choice of this parameter. Moreover, since _λ_ is the only effective hyperparameter, it can be tuned efficiently, for instance via a simple bisection search. 

**==> picture [199 x 146] intentionally omitted <==**

**----- Start of picture text -----**<br>
Push-T<br>100<br>80<br>60<br>LeWM<br>40<br> (SIGReg)<br>0.01 0.05 0.09 0.095 0.1 0.2 0.5<br>)<br>Success Rate (<br>**----- End of picture text -----**<br>


Figure 16: **Effect of the SIGReg regularization weight** _λ_ **on Push-T planning performance.** Success rate remains above 80% across a wide range of values ( _λ ∈_ [0 _._ 01 _,_ 0 _._ 2]), peaking near _λ_ = 0 _._ 09. Performance degrades sharply only at _λ_ = 0 _._ 5, where the regularizer dominates the prediction loss and hinders dynamics modeling. Since _λ_ is the only effective hyperparameter of LeWM, the SIGReg loss coefficient is easy to tune via a simple bisection search. 

25 

Table 5: **Training Variance.** We report the mean success rate across three training seeds and the corresponding variance, evaluated over the same set of 50 trajectories on Push-T. The goal configuration is reachable within 25 steps, and we allow a planning budget of 50 steps. PLDM exhibits higher variance compared to DINO-WM and LeWM. 

|**Model**|**Push-T** (SR _↑_)|
|---|---|
|DINO-WM|92_._0_±_1_._63|
|PLDM|78_._0_±_5_._0|
|LeWM (ours)|**96****_._0**_±_**2****_._83**|



Table 6: Effect of the predictor size on planning performance in the Push-T environment. We report the success rate (SR). The ViT-S predictor achieves the best performance. 

|**pred. **|**size**|**Push-T** (SR _↑_)|
|---|---|---|
|tiny||80_._67_±_6_._54|
|small||**96****_._0**_±_**2****_._83**|
|base||86_._7_±_3_._06|



**Predictor Size.** We analyze the effect of the predictor size on performance. As shown in Tab. 6, the best results are obtained with a ViT-S predictor. Reducing the predictor to a ViT-T model leads to a drop in performance, while increasing the size to ViT-B does not provide additional gains and slightly degrades performance. This suggests that ViT-S offers the best trade-off between model capacity and optimization stability for this task. 

**Decoder.** We study the impact of adding a reconstruction loss during training. As shown in Tab. 7, incorporating a decoder and a reconstruction objective does not improve downstream control performance. In fact, performance slightly decreases compared to the model trained without a decoder. This suggests that the JEPA training objective already captures the information necessary for planning, while the reconstruction loss may encourage the model to encode additional visual details that are not relevant for control. 

**Architecture.** We study the impact of encoder architecture on LeWM performance by replacing the ViT encoder with a ResNet-18 backbone. As shown in Tab. 8, LeWM achieves competitive performance with both architectures, suggesting that it is agnostic to the choice of vision encoder used during training, though ViT retains a modest advantage. 

**Predictor Dropout.** We analyze the effect of applying dropout in the predictor during training. As shown in Tab. 9, introducing a small amount of dropout significantly improves downstream control performance. In particular, a dropout rate of 0 _._ 1 achieves the highest success rate, while both lower and higher values lead to worse performance. This suggests that moderate dropout helps regularize the predictor and improves generalization, whereas excessive dropout degrades the quality of the learned dynamics. 

## **H Temporal Latent Path Straightening.** 

The temporal straightening hypothesis, introduced by Hénaff et al. [42], posits that we represent complex temporal dynamics as smooth, approximately straight trajectories in our representation 

Table 7: Effect of adding a reconstruction loss during training. We report the success rate (SR) on the Push-T planning task. The model trained without the decoder loss achieves higher performance. 

||**Push-T** (SR _↑_)|
|---|---|
|LeWM w/o decoder loss|**96****_._0**_±_**2****_._83**|
|LeWM with decoder loss|86_._0_±_7_._54|



26 

Table 8: **Encoder Architecture Effect.** We report the success rate (SR) on the Push-T planning task. LeWM achieves competitive performance across encoder architectures, with ViT holding a slight edge. 

||**Push-T**(SR_↑_)|
|---|---|
|LeWM ViT|**96****_._0**_±_**2****_._83**|
|LeWM ResNet-18|94_._0_±_3_._27|



Table 9: Effect of predictor dropout during training on Push-T planning performance. We report the success rate (SR). A small amount of dropout ( _p_ = 0 _._ 1) yields the best results. 

|= 0_._1)|yields the best result|
|---|---|
|_p_|**Push-T** (SR _↑_)|
|0_._0|78_±_6_._54|
|0_._1|**96****_._0**_±_**2****_._83**|
|0_._2|85_._33_±_5_._74|
|0_._5|66_._67_±_4_._11|



spaces. This principle has since found applications beyond neuroscience: Internò et al. [54] leverage temporal straightness measured from DINOv2 features to discriminate AI-generated videos from real ones, demonstrating that this geometric property carries a meaningful signal about the nature of the underlying dynamics, and Wang et al. [55] shows it can be beneficial for planning. 

During training on PushT, we record, for curiosity, the temporal straightness of LeWM’s latent trajectories. Given a sequence of latent embeddings **z** 1: _T ∈_ R _[B][×][T][ ×][D]_ , we define the temporal velocity vectors as **v** _t_ = **z** _t_ +1 _−_ **z** _t_ . The path straightening measure is defined as the mean pairwise cosine similarity between consecutive velocities: 

**==> picture [290 x 31] intentionally omitted <==**

A value of _S_ straight close to 1 indicates that consecutive velocities are nearly collinear, meaning the latent trajectory approaches a straight line. Interestingly, we observe that temporal straightening emerges naturally over the course of training without any training term explicitly encouraging it (Fig. 17). 

We hypothesize that this emerges because SIGReg is applied independently at each time step but not across the temporal dimension, leaving the temporal structure unconstrained. This allows the encoder to converge toward a form of _temporal collapse_ , where successive embeddings evolve along increasingly linear paths. Rather than being detrimental, this implicit bias appears to benefit downstream performance, as shown in Fig. 6. Notably, LeWM achieves higher temporal straightness than PLDM despite having no explicit regularizer encouraging it, whereas PLDM employs a regularizer on consecutive latent states that directly promotes temporal smoothness. 

## **I Training Curves** 

We visualize several training curves comparing the optimization dynamics of LeWM (Fig. 18) and PLDM (Fig. 19). In contrast to PLDM, whose objective contains multiple regularization terms, LeWM uses a single regularization term in addition to the prediction loss, making the training dynamics easier to interpret and analyze. 

27 

**==> picture [199 x 147] intentionally omitted <==**

**----- Start of picture text -----**<br>
Temporal Straightening<br>0.6<br>0.4<br>0.2<br>PLDM<br>LeWM<br>0.0<br>0 50000 100000 150000<br>Num Steps<br>Mean Cos. Sim.<br>**----- End of picture text -----**<br>


Figure 17: **Temporal Latent Straightening on Push-T.** Mean cosine similarity between consecutive latent velocity vectors (Eq. 9) over training. Higher values indicate straighter latent trajectories. PLDM explicitly encourages temporal regularity through a dedicated temporal smoothness loss ( _L_ time-sim), yet LeWM achieves substantially straighter latent paths as a purely emergent phenomenon, without any temporal regularization term in its objective. 

**==> picture [397 x 145] intentionally omitted <==**

**----- Start of picture text -----**<br>
Prediction Loss SIGReg Loss<br>40<br>0.2<br>30<br>20<br>0.1<br>10<br>0.0 0<br>0 50000 100000 150000 0 50000 100000 150000<br>Num Steps Num Steps<br>Loss Loss<br>**----- End of picture text -----**<br>


Figure 18: **Push-T Training curves for LeWM.** 

28 

**==> picture [397 x 558] intentionally omitted <==**

**----- Start of picture text -----**<br>
Prediction Loss IDM Loss<br>0.25<br>1.4<br>0.20<br>1.3<br>0.15<br>1.2<br>0.10<br>1.1<br>0.05<br>1.0<br>0.00<br>0 50000 100000 150000 0 50000 100000 150000<br>Num Steps Num Steps<br>Std Reg Cov Reg<br>0.08<br>0.6<br>0.06<br>0.4<br>0.04<br>0.2 0.02<br>0.0 0.00<br>0 50000 100000 150000 0 50000 100000 150000<br>Num Steps Num Steps<br>Std Reg (Temp) Cov Reg (Temp)<br>0.8 2.0<br>0.7<br>1.5<br>0.6<br>1.0<br>0.5<br>0.4 0.5<br>0.3<br>0.0<br>0 50000 100000 150000 0 50000 100000 150000<br>Num Steps Num Steps<br>Temporal Smoothness<br>0.7<br>0.6<br>0.5<br>0.4<br>0.3<br>0.2<br>0.1<br>0 50000 100000 150000<br>Num Steps<br>Loss Loss<br>Loss Loss<br>Loss Loss<br>Loss<br>**----- End of picture text -----**<br>


Figure 19: **Push-T Training curves for PLDM.** 

29 

