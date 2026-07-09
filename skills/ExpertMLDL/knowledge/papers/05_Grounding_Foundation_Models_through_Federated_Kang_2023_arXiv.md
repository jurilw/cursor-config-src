**111** 

# **Grounding Foundation Models through Federated Transfer Learning: A General Framework** 

YAN KANG, WeBank, China 

TAO FAN, WeBank and Hong Kong University of Science and Technology, China HANLIN GU, WeBank, China 

XIAOJIN ZHANG, Huazhong University of Science and Technology, China LIXIN FAN, WeBank, China 

QIANG YANG, WeBank and Hong Kong University of Science and Technology, China 

Foundation Models (FMs) such as GPT-4 encoded with vast knowledge and powerful emergent abilities have achieved remarkable success in various natural language processing and computer vision tasks. Grounding FMs by adapting them to domain-specific tasks or augmenting them with domain-specific knowledge enables us to exploit the full potential of FMs. However, grounding FMs faces several challenges, stemming primarily from constrained computing resources, data privacy, model heterogeneity, and model ownership. Federated Transfer Learning (FTL), the combination of federated learning and transfer learning, provides promising solutions to address these challenges. Recently, the need for grounding FMs leveraging FTL, coined FTL-FM, has arisen strongly in both academia and industry. Motivated by the strong growth in FTL-FM research and the potential impact of FTL-FM on industrial applications, we propose an FTL-FM framework that formulates problems of grounding FMs in the federated learning setting, construct a detailed taxonomy based on the FTL-FM framework to categorize state-of-the-art FTL-FM works, and comprehensively overview FTL-FM works based on the proposed taxonomy. We also establish correspondence between FTL-FM and conventional phases of adapting FM so that FM practitioners can align their research works with FTL-FM. In addition, we overview advanced efficiency-improving and privacy-preserving techniques because efficiency and privacy are critical concerns in FTL-FM. Last, we discuss opportunities and future research directions of FTL-FM. 

Additional Key Words and Phrases: Federated Learning, Transfer Learning, Foundation Model, Privacy 

## **ACM Reference Format:** 

Yan Kang, Tao Fan, Hanlin Gu, Xiaojin Zhang, Lixin Fan, and Qiang Yang. 2018. Grounding Foundation Models through Federated Transfer Learning: A General Framework. _J. ACM_ 37, 4, Article 111 (August 2018), 54 pages. https://doi.org/10.1145/nnnnnnn.nnnnnnn 

## **1 INTRODUCTION** 

In recent years, the field of artificial intelligence (AI) has undergone a significant transformation with the advent of Foundation Models (FMs) [9]. Advanced FMs, such as GPT-4 [118], PaLM [28] and LLaMA [155] boasting billions of parameters, have drawn considerable attention due to their remarkable performance in various AI tasks ranging from natural language processing, content generation to more complex tasks such as planning and reasoning. 

Authors’ addresses: Yan Kang, yangkang@webank.com, WeBank, China; Tao Fan, tfanac@cse.ust.hk, WeBank and Hong Kong University of Science and Technology, China; Hanlin Gu, WeBank, China; Xiaojin Zhang, Huazhong University of Science and Technology, China; Lixin Fan, WeBank, China; Qiang Yang, WeBank and Hong Kong University of Science and Technology, China. 

Permission to make digital or hard copies of all or part of this work for personal or classroom use is granted without fee provided that copies are not made or distributed for profit or commercial advantage and that copies bear this notice and the full citation on the first page. Copyrights for components of this work owned by others than ACM must be honored. Abstracting with credit is permitted. To copy otherwise, or republish, to post on servers or to redistribute to lists, requires prior specific permission and/or a fee. Request permissions from permissions@acm.org. © 2018 Association for Computing Machinery. 0004-5411/2018/8-ART111 $15.00 https://doi.org/10.1145/nnnnnnn.nnnnnnn 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Yan and Tao, et al. 

111:2 

While FMs have shown great success in various natural language processing [71, 102, 118] and computer vision tasks [77, 132], FMs have limitations that prevent them from being adopted to domain-specific applications: (1) FMs typically are pre-trained on publicly available datasets and lack industry-level and domain-specific knowledge, implying the deficiency of applying FMs to applications of various industrialized domains. (2) FMs are trained only up to a certain point in time, and thus, their knowledge is often outdated, thereby making it challenging to apply FMs to scenarios that require real-time updating of knowledge, e.g., in Newspaper publications. To address these limitations and unlock the full potential of FMs in addressing complex domain-specific tasks, it is imperative to integrate FMs with domain-specific knowledge in a timely manner. 

Nevertheless, some powerful FMs are closed-source (e.g., GPT-4 and PaLM), and valuable domain knowledge is often distributed across different enterprises, organizations, or edge devices, stored in their local data warehouses, or encoded in private machine learning models. Consequently, grounding FMs requires transferring knowledge between FM providers and domain knowledge holders. We refer to the former as the "server" and the latter as the "client," as depicted in Figure 1. 

**==> picture [178 x 98] intentionally omitted <==**

Fig. 1. High-level illustration of knowledge transferring between a server hosting foundation model and a client with domain knowledge (in the form of domain models and data). 

The distributed nature of the foundation models and domain knowledge presents several challenges for grounding FMs: 

- **Constrained Resources** . FMs comprise a colossal amount of parameters and thus require massive amounts of computational resources to train, which prevents them from being deployed in companies or edge devices with constrained storage and computing resources. 

- **Data Privacy** . Clients with constrained computing resources (e.g., small-sized companies and edge devices) can send their data to the FM server (e.g., OpenAI) to fine-tune the FM for them. However, sharing private data with the FM server may compromise data privacy. 

- **Model Ownership** . The FM server can send the full FM model to clients for further finetuning. However, directly sharing private FMs threatens the ownership of the FMs. 

- **Model Heterogeneity** . The models held by the server and clients often have heterogeneous architectures and sizes. Thus, advanced knowledge transfer techniques are required to co-train models of all parties than the traditional FedAvg algorithm [111]. 

Federated Transfer Learning (FTL) provides promising solutions to address these obstacles for grounding FMs as it provides servers of FMs and clients of DMs with privacy and security defense tools [92], federated learning algorithms [111, 176], and transfer learning approaches [120] to collaboratively adapt FMs to domain-specific models or augment FMs with domain-specific knowledge. We coin the concept of grounding FMs through FTL techniques as **FTL-FM** . In recent years, a considerable amount of methods across the spectrum of FTL-FM have been proposed to ground FMs. Subsequently, several surveys and vision papers were proposed to overview these works, summarize application scenarios, and discuss potential challenges and solutions [21, 47, 98, 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Grounding Foundation Models through Federated Transfer Learning: A General Framework 

111:3 

201, 203]. However, these works either focus on specific techniques of customizing FMs without covering the technology landscape related to FTL-FM [47, 98, 201] or they focus on federated learning but lack a comprehensive review of related FTL-FM approaches [21, 203]. Moreover, these works lack a unified framework that encompasses and formulates existing FTL-FM approaches. 

This work fills these gaps by answering the following questions that are critical to ground foundation models when the foundation models and domain knowledge are distributed on different sites: (1) What are the typical settings in which foundation models interact with domain knowledge to ground foundation models? (2) What are the specific approaches for transferring knowledge across federated participants in grounding foundation models? (3) What are the privacy and efficiency considerations in federated transfer learning for grounding foundation models, and how are they addressed? 

To answer these critical questions, we first propose a general FTL-FM framework that formulates FTL-FM settings, corresponding objectives, representative knowledge transfer approaches, and privacy measurements. According to this FTL-FM framework, we break down the aforementioned questions into concrete research issues, based on which we elaborate on state-of-the-art FTL-FM works. The main contributions of this work include: 

- **A general FTL-FM framework of grounding FMs** . We first establish high-level correspondence between FTL-FM and conventional phases of adapting FM. We then propose an FTL-FM framework that formulates three settings and corresponding objectives of grounding FMs in federated learning (see Definition 3.1). A broad range of state-of-the-art FTL-FM works can be reduced to these FTL-FM formulations, which serve as the basis for our proposed taxonomy of FTL-FM works. 

- **A detailed taxonomy to categorize state-of-the-art FTL-FM works** . According to the FTL-FM framework, we raise five specific research issues, including what knowledge to transfer, how to transfer the knowledge, what the threat model is, what information to protect, and how to protect the information (see Section 4). Based on these research issues, we construct a taxonomy to categorize state-of-the-art FTL-FM works (see Table 2). The FTL-FM framework and the taxonomy can serve as guidance for future FTL-FM research. 

- **A systematic overview of state-of-the-art FTL-FM works** . We systematically review stateof-the-art FTL-FM works based on the proposed taxonomy. We also discuss the relationship between reviewed FTL-FM works and the formulations defined in the FTL-FM framework. In addition, we overview advanced efficiency-improving and privacy-preserving methods since efficiency and privacy are critical concerns of FTL-FM. In this paper, our main focus is to review FTL-FM works that encompass large language models (LLM) with sizes no smaller than BERTbase. Nevertheless, we also take into account representative FTL-FM works that are dedicated to other types of models, such as large vision and speech models. 

- **A discussion on future research directions.** Based on the comprehensive investigation of application scenarios, knowledge transfer methods, and privacy-preserving techniques adopted in existing FTL-FM works, we provide a detailed discussion of the open opportunities and future directions of FTL-FM research. 

The rest of the paper is organized as follows. Section 2 overviews related works. Section 3 defines a general framework of FTL-FM, including the formulations of three FTL-FM settings, general machine learning tasks, specific knowledge transfer approaches, and privacy leakage. Section 4 presents a taxonomy to categorize state-of-the-art FTL-FM works. Moving forward, Section 5, Section 6, and Section 7 comprehensively review state-of-the-art works of the three FTL-FM settings, respectively. Section 8 discusses privacy threats and protections during foundation model inference. Subsequently, Section 9 and Section 10 examine efficiency-improving and privacy-preserving 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Yan and Tao, et al. 

111:4 

methods, respectively. Section 11 discusses opportunities and future directions. Finally, Section 12 presents the concluding remarks for this work. The outline of the core sections of this work is pictorially illustrated in Figure 2. 

**==> picture [376 x 122] intentionally omitted <==**

Fig. 2. Outline of core sections of this work. 

## **2 RELATED WORK** 

In this section, we briefly review the existing survey and vision papers related to grounding foundation models (FMs). These papers either focused on techniques of compressing and customizing FMs without considering distributed scenarios of augmenting and adapting FMs [47, 98, 201], or broadly reviewed federated foundation models without formulating FTL-FM problems and comprehensively reviewing relevant FTL-FM works [21, 203]. 

Gou et al. [47] comprehensively reviewed knowledge distillation techniques, which aim to reduce a large teacher model to a small student model without jeopardizing model performance substantially, facilitating the deployment of distilled but powerful deep models to resource-constrained entities, e.g., mobile phones and edge devices. More specifically, they reviewed knowledge distillation techniques from a wide range of perspectives, including knowledge categories, training schemes, teacher-student architecture, distillation algorithms, performance comparison, and applications. Zhu et al. [201] comprehensively reviewed model compression techniques tailored to large language models (LLMs). They proposed a taxonomy of model compression methods for LLMs, including pruning, knowledge distillation quantization, and low-rank factorization. In addition, They exhaustively examined metrics and benchmarks for evaluating compressed LLMs. While LLMs achieved remarkable performance across various natural language processing and understanding tasks, they may hallucinate because, among other reasons, they lack domain-specific knowledge. Therefore, domain specification has become a pivotal research area for customizing LLMs. Ling et al. [98] proposed a systematic review, categorization, and taxonomy of LLM domain specification techniques, including external augmentation, prompt crafting, and model fine-tuning. 

General-purpose FMs typically lack domain knowledge. Enhancing FMs with industry-level or domain-specific knowledge requires a large amount of domain data that are often dispersed among multiple private entities (e.g., corporations). Chen et al. [21] proposed a concept of federated large language models (LLMs) and presented a framework for training LLMs in a federated manner. Technically, they focused on the federated learning scenarios in which each client owns a local LLM, and all clients collaboratively pre-train, fine-tune, or prompt engineer their LLMs. Zhuang et al. [203] provided an overview of the combination of FMs and FL. In addition to discussing the motivation, challenges, and opportunities of federated FMs, they reviewed the motivations, challenges, opportunities, and future directions of leveraging FMs to facilitate FL. 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Grounding Foundation Models through Federated Transfer Learning: A General Framework 

111:5 

## **3 FTL-FM FRAMEWORK** 

In this section, we propose a general framework of grounding foundation models (FMs) through federated transfer learning (FTL), which we term FTL-FM. Before delving into the formal definition of FTL-FM, we first establish the correspondence between phases of FTL-FM and those of adapting FMs and between FTL-FM and trustworthy federated learning. 

**==> picture [388 x 183] intentionally omitted <==**

Fig. 3. The correspondence between phases of FTL-FM and those of adapting FMs. We illustrate this correspondence with one server and one client. However, multiple clients can be involved in FTL-FM. 

Adapting an FM typically comprises three phases: pre-training, fine-tuning, and prompting. Pre-training aims to train an FM from scratch based on broad ranges of large-scale datasets so that the FM can be adaptable to a wide range of downstream tasks. Fine-tuning aims to train a pre-trained FM with specific goals. It can be instruction tuning that enables an FM to follow human instructions for solving specific tasks [119], alignment tuning that aligns an FM’s behaviors with human intentions and values [67], or domain-specific tuning that augments the FM with domain-specific knowledge. Prompting is to query an FM with prompts for solving various tasks. 

FTL-FM aims to adapt knowledge of the FM to enhance the client’s domain model (DM) or transfer knowledge from the client to augment the FM through federated transfer learning. FTL-FM also involves three phases: pre-training, federated transfer learning, and inference. Herein, we establish correspondence between the phases of FTL-FM and those of adapting an FM, as illustrated in Figure 3. This correspondence may help FM practitioners align their research works with FTL-FM. 

- Pre-training: The server and the client may pre-train their local models (i.e., FM and DM) using their respective local data. Note that the client’s DM can also be an FM. 

- Federated Transfer Learning (FTL): FTL involves two directions. (1) The server and the client collaboratively fine-tune the server’s FM based on the client’s domain-specific knowledge. (2) The server and the client collaboratively transfer and adapt general knowledge of the server’s FM to fine-tune the client’s DM. While conducting FTL, the server and the client may train or fine-tune their local models using their respective local data. 

Remark 1. _Because FTL-FM is typically based on foundation models that have already been pre-trained, this work focuses on the FTL phase that fine-tunes FMs and trains or fine-tunes DMs._ 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Yan and Tao, et al. 

111:6 

Remark 2. _The two knowledge transfer directions in FTL combined form a scenario where knowledge is transferred to optimize the server’s FM and the client’s DM simultaneously. This scenario is rarely explored in literature._ 

- Inference: Upon the completion of federated transfer learning, end users can query the FM of the server or the DM of the client to accomplish their specific tasks. Note that the client may need to collaborate with the server to complete the inference in some applications. 

**==> picture [376 x 143] intentionally omitted <==**

Fig. 4. The correspondence between FTL-FM and trustworthy federated learning. 

FTL-FM adheres to the principles of trustworthy federated learning (TFL) [72], as illustrated in Figure 4. To gain the trust of various stakeholders, such as FL participants, users, and regulators, an FTL-FM approach must simultaneously fulfill multiple objectives and optimize their trade-offs. Among these objectives, optimizing utility, efficiency, and privacy are the most critical ones to TFL. 

## **3.1 The Definition of FTL-FM Framework** 

We formally define the framework of grounding foundation models through federated transfer learning (FTL-FM) as follows. 

_Definition 3.1 (FTL-FM)._ Given a server with a dataset D _[𝑆]_ and a _foundation model_ (FM) WFM _[𝑆]_[as] well as _𝐾_ clients that each client _𝑘_ has a private dataset D _[𝐶][𝑘]_ and a domain model (DM) W _[𝐶][𝑘]_ . D _[𝑆]_ and W _[𝑆]_ can be either public or private. FTL-FM can be categorized into three settings, where each setting aims to achieve a federated transfer learning objective through the collaboration between the server and clients (illustrated in Figure 5): 

- **Setting 1 :** Optimize clients’ DMs W _[𝐶][𝑘] ,𝑘_ ∈{1 _, ..., 𝐾_ } by leveraging knowledge of D _[𝑆]_ and W _[𝑆]_ FM[. This setting can involve two stages, which are formulated as follows. Note that stage 1] 

- is not a prerequisite for stage 2. **Stage 1** : The server fine-tunes or compresses WFM _[𝑆]_[based on its data][ D] _[𝑆]_[while minimizing the] distance between distribution P _[𝑆]_ of D _[𝑆]_ and distribution P _[𝐶]_ of clients’ data and mitigating the private leakage _𝜖𝑝_ under a privacy constraint _𝜉_ : 

**==> picture [280 x 53] intentionally omitted <==**

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Grounding Foundation Models through Federated Transfer Learning: A General Framework 

111:7 

**==> picture [392 x 162] intentionally omitted <==**

Fig. 5. Illustration of the three settings formulated in the FTL-FM framework (see Definition 3.1). The objective of setting _○_ 1 is transferring and adapting knowledge of the server’s foundation model (FM) to clients’ domain models (DMs), the objective of setting _○_ 2 is leveraging clients’ domain-specific knowledge to enhance the server’s FM, and the objective of setting _○_ 3 is co-optimizing both the server’s FM and clients’ DMs. 

in which _ℓ[𝑆]_ (WFM _[𝑆]_[)][ is the expected loss over dataset][ D] _[𝑆]_[for fine-tuning or compressing][ W] FM _[𝑆]_[;] M is a distribution distance metric; _𝜆_ and _𝜂_ are preferences toward the distribution distance and private leakage, respectively. The resulting model W[�] FM _[𝑆]_[fine-tuned or compressed by] Eq.(1) is then used to facilitate clients to train their DMs through federated learning or local training. 

**Stage 2** : Transfer and adapt the knowledge of WFM _[𝑆]_[(or] W[�] FM _[𝑆]_[from][stage][1)][to][help][train] clients’ DMs for their specific tasks while mitigating the private leakage _𝜖𝑝_ under a privacy constraint _𝜉_ . 

**==> picture [340 x 62] intentionally omitted <==**

in which _ℓ[𝐶][𝑘]_ (WFM _[𝑆][,]_[ W] _[𝐶][𝑘]_[)][ is the expected loss over the dataset][ D] _[𝐶][𝑘]_[, aiming to transfer and] adapt the general knowledge and abilities of WFM _[𝑆]_[to client] _[ 𝑘]_[’s DM][ W] _[𝐶][𝑘]_[for a domain-specific] task; _𝑝[𝐶][𝑘]_ and _𝜂_ are preferences toward the loss of client _𝐶𝑘_ and privacy leakage, respectively. • **Setting 2 :** Optimize the server’s FM WFM _[𝑆]_[by leveraging clients’ domain-specific knowledge] of D _[𝐶][𝑘]_ and W _[𝐶][𝑘] ,𝑘_ ∈{1 _, ..., 𝐾_ } while mitigating the private leakage _𝜖𝑝_ under a privacy constraint _𝜉_ . The main objective is formulated as follows: 

**==> picture [370 x 78] intentionally omitted <==**

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Yan and Tao, et al. 

111:8 

in which _ℓ[𝐶][𝑘]_ (WFM _[𝑆][,]_[ W] _[𝐶][𝑘]_[)][is][the][expected][loss][over][the][dataset][D] _[𝐶][𝑘]_[,][aiming][to][transfer] domain-specific knowledge of W _[𝐶][𝑘]_ to enhance WFM _[𝑆]_[;] _[ ℓ][𝑆]_[(W] FM _[𝑆]_[)][is the loss over dataset][ D] _[𝑆]_[,] aiming to train WFM _[𝑆]_[for the server’s task;] _[ 𝑝][𝑆]_[,] _[ 𝑝][𝐶][𝑘]_[and] _[ 𝜂]_[are preferences toward the loss of] the server, loss of client _𝐶𝑘_ and privacy leakage, respectively. 

- **Setting 3 :** Co-optimize server’s FM W _[𝑆]_ and clients’ DMs W _[𝐶][𝑘] ,𝑘_ ∈{1 _, ..., 𝐾_ } by leveraging the knowledge of each other while mitigating the private leakage _𝜖𝑝_ under a privacy constraint _𝜉_ . The main objective is formulated as follows: 

**==> picture [383 x 79] intentionally omitted <==**

in which _ℓ[𝐶][𝑘]_ (WFM _[𝑆][,]_[ W] _[𝐶][𝑘]_[)][is][the][expected][loss][over][the][dataset][D] _[𝐶][𝑘]_[,][aiming][to][transfer] knowledge between server and clients to optimize WFM _[𝑆]_[and][ W] _[𝐶][𝑘]_[;] _[ ℓ][𝑆]_[(W] FM _[𝑆]_[)][is the loss over] dataset D _[𝑆]_ , aiming to train WFM _[𝑆]_[for the server’s task;] _[ 𝑝][𝑆]_[,] _[ 𝑝][𝐶][𝑘]_[and] _[ 𝜂]_[are preferences toward] the loss of the server, loss of client _𝐶𝑘_ and privacy leakage, respectively. 

During the federated transfer learning, the following requirements should be satisfied: (1) The private data and models of the server and clients should not be passed to each other in plain text; (2) the intermediate training and inference results passed among FL parties should be protected; (3) the efficiency of training and inference should be guaranteed. 

Remark 3. _Objectives of settings ○_ 1 _and ○_ 2 _aim to optimize clients’ DMs_ W _[𝐶][𝑘] ,𝑘_ = 1 _, . . . , 𝐾 and the server’s FM_ W _[𝑆] FM[, respectively. Toward this end, other models may be trained as part of the optimization] process. For instance, Objective ○_ 1 _may entail training_ W _FM[𝑆][, while objective][○]_[2] _[often involve training]_ W _[𝐶][𝑘] ,𝑘_ = 1 _, . . . , 𝐾. For the sake of clarity, these factors are not included in the formulation._ 

Remark 4. _A special case of the objective formulated in Eq.(4) is that the server provides no model and acts as an aggregation function. The DMs of clients_ 1 _, ..., 𝐾 are initialized with FMs. Thus, the co-optimizing FMs and DMs is reduced to horizontal federated learning [111, 152] where clients collaboratively train a global domain-specific foundation model_ W _FM[𝐺][.]_ 

**==> picture [313 x 62] intentionally omitted <==**

_However, since FMs are expensive to train or clients may initialize their DMs with different FMs, clients typically train a global proxy model or a global Parameter-Efficient Fine-Tuning (PEFT) module_ W _a[𝐺][(e.g., adapter and LoRA) by minimizing their local loss][ ℓ][𝐶][𝑘]_[(W] _a[𝐺][,]_[ W] _FM[𝐶][𝑘]_[)] _[ while keeping their local] FMs_ W _FM[𝐶][𝑘][frozen.]_ 

**==> picture [336 x 63] intentionally omitted <==**

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Grounding Foundation Models through Federated Transfer Learning: A General Framework 

111:9 

Remark 5. _While formulations (i.e., Eqs.(2),(3), (4), and (6)) are derived from horizontal federated learning, they can be generalized to vertical federated learning (VFL) [105, 176] by replacing the weighted average aggregation function with aggregation approaches dedicated to VFL scenarios._ 

Definition 3.1 defines a general FTL-FM framework that formulates three settings of grounding FMs through FTL. These formulations reconcile a broad range of machine learning tasks, knowledge transfer approaches, and privacy leakage measures. Next, we provide detailed formulations based on existing works to illustrate each aspect. 

## **3.2 Formulations of Machine Learning Tasks** 

Federated transfer learning can be applied to address any machine learning tasks. Herein, we provide auto-regressive Language Modeling (LM) [127], classification, and regression, which are widely adopted in real-world applications, as examples. 

**==> picture [384 x 118] intentionally omitted <==**

where _𝑀_ is the number of classes, D _[𝐶][𝑘]_ = { _𝑥𝑖,𝑦𝑖_ } _𝑖[𝑁]_ =1[is][the][dataset][of][client] _[ 𝑘]_[,][a][sentence] _[ 𝑥][𝑖]_[=] { _𝑥𝑖,_ 0 _,𝑥𝑖,_ 1 _, ...,𝑥𝑖,_ | _𝑥𝑖_ |−1}, and _𝑦𝑖_ is the ground truth label; _ℎ_ WFM _𝑆[,]_[W] _[𝐶𝑘]_[(·)][parameterized by][ W] FM _[𝑆]_[and] W _[𝐶][𝑘]_ denotes the general federated transfer learning procedure between the server and client _𝑘_ , and _𝑝𝑖_ is the prediction of _ℎ_ WFM _𝑆[,]_[W] _[𝐶𝑘]_[given] _[ 𝑥][𝑖]_[.] 

## **3.3 Formulations of Knowledge Transfer Approaches.** 

Various knowledge transfer approaches have been proposed to achieve each of the three objectives defined in the FTL-FM framework (see Definition 3.1). In this section, we review and formulate representative approaches. These formulations are summarized in Table 1. To better illustrate these formulations, we denote the FM hosted by the server as _𝑓_ WFM _𝑆_[(·)][parameterized by][W] FM _[𝑆]_[,] 

the DM owned by client _𝑘_ as _𝑔_ W _𝐶𝑘_ (·) parameterized by W _[𝐶][𝑘]_ , the data owned by the server as D _[𝑆]_ = { _𝑥[𝑆] ,𝑦[𝑆]_ }, and the data owned by client _𝑘_ as D _[𝑘]_ = { _𝑥[𝐶][𝑘] ,𝑦[𝐶][𝑘]_ }. 

**To achieve the objective of setting** _○_ **1** , a straightforward way is through domain adaptation: the server compresses the FM into a relatively smaller model that is adapted to the client’s task and sends the distilled model to the downstream client for further fine-tuning [113, 156, 181]. We formulate this approach as follows. 

**==> picture [374 x 45] intentionally omitted <==**

where _ℓ_ KD _[𝑆]_[is the knowledge distillation loss for distilling knowledge from the teacher model] _[𝑓]_[W] FM _[𝑆]_ to the student model _𝑓_ W[′] SM _[𝑆]_[, which is used to initialize downstream client] _[ 𝑘]_[’s domain model] _[ 𝑔]_[W] _[𝐶𝑘]_[;] _ℓ_ TA _[𝐶][𝑘]_[is the task loss to fine-tune local model] _[ 𝑔]_[W] _[𝐶𝑘]_[of client] _[ 𝑘]_[.] 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Yan and Tao, et al. 

111:10 

Table 1. An overview of formulations of representative federated knowledge transfer approaches. 

|Objective|Formulation of Specifc Federated Transfer<br>Learning Loss_ℓ𝐶𝑘_of each client_𝑘_|Knowledge Transfer<br>Approach|Representative<br>Work|
|---|---|---|---|
|Optimize<br>Domain Models<br>W_𝐶𝑘𝑘_=1_, . . . , 𝐾_|_ℓ𝐶𝑘_<br>TA (_𝑔_W_𝐶𝑘_(_𝑥𝐶𝑘_)_, 𝑦𝐶𝑘_) where<br>W_𝐶𝑘_=arg minW_𝑆_<br>SM _ℓ𝑆_<br>KD(_𝑓_′<br>W_𝑆_<br>SM<br>(_𝑥𝑆_)_, 𝑓_W_𝑆_<br>FM (_𝑥𝑆_))<br>+_𝜆_M(P_𝑆,_P_𝐶_)|domain adaptation|[59, 156]|
||_ℓ𝐶𝑘_<br>TA (_𝑓_W_𝑆_<br>FM ([_𝑥𝐶𝑘,𝑔_W_𝐶𝑘_(_𝑥𝐶𝑘_)])_, 𝑦𝐶𝑘_)<br>where W_𝐶𝑘_can be parameters of prompt generator<br>or discreteprompts.|federated<br>prompt optimization|[36, 93, 149]<br>[97, 143, 199]<br>[49]|
||_ℓ𝐶𝑘_<br>TA (_ℎ_W⋄<br>HE ◦_𝑓_W_𝑆_<br>BA ◦_𝑔_W_𝐶𝑘_<br>BO<br>(_𝑥𝐶𝑘_)_, 𝑦𝐶𝑘_)<br>where_ℎ_W⋄<br>HE_,_⋄∈{_𝑆,𝐶𝑘_}, _𝑓_W_𝑆_<br>BA, and_𝑔_W_𝐶𝑘_<br>BO<br>are the head,<br>backbone, and bottom models split from the FM _𝑓_W_𝑆_<br>FM.|federated<br>split learning|[92, 135, 197]<br>[153, 171]|
||_ℓ𝐶𝑘_<br>TA (_𝑔_W_𝐶𝑘_(_𝑥𝐶𝑘_)_, 𝑦𝐶𝑘_) +_ℓ𝐶𝑘_<br>KD (_𝑔_W_𝐶𝑘_(_𝑧𝐶𝑘_);_𝑧𝑆_)<br>where_𝑧𝑆_= _𝑓_W_𝑆_<br>FM (_𝑧𝐶𝑘_) and_𝑧𝐶𝑘_is data used by client_𝑘_<br>to extract knowledge from_𝑓_W_𝑆_<br>FM|federated<br>knowledge distillation|[55, 57, 62]|
|Optimize<br>Foundation Model<br>W_𝑆_<br>FM|_ℓ𝐶𝑘_<br>TA (_𝜙_W_𝑆𝑎_◦˜_𝑓_�<br>W_𝑆_<br>FM ◦_𝜓_W_𝑆_<br>_𝑏_(_𝑥𝐶𝑘_)_, 𝑦𝐶𝑘_)<br>where_𝜙_W_𝑆𝑎_and_𝜓_W_𝑆_<br>_𝑏_are adapters selected from _𝑓_W_𝑆_<br>FM,<br>and ˜_𝑓_�<br>W_𝑆_<br>FM is emulator compressed from _𝑓_W_𝑆_<br>FM.|federated<br>ofsite tuning|[43, 161, 169]<br>[30, 73]|
||_ℓ𝑆_<br>TA(_𝑓_W_𝑆_<br>FM (_𝑥𝑆_)_, 𝑦𝑆_) +_ℓ𝑆_<br>KD(_𝑓_W_𝑆_<br>FM (_𝑧𝑆_)_,𝑧𝐶𝑘_)<br>where_𝑧𝐶𝑘_=_𝑔_W_𝐶𝑘_(_𝑧𝑆_) and_𝑧𝑆_is data used by server_𝑆_<br>to extract knowledge from_𝑔_W_𝐶𝑘_<br>.|federated<br>knowledge distillation|[182]|
|Optimize W_𝑆_<br>FM<br>and<br>W_𝐶𝑘_,_𝑘_=1_, . . . , 𝐾_<br>(or W_𝐺_)|_ℓ𝐶𝑘_<br>TA (_𝑔_W⋄(_𝑥𝐶𝑘_)_, 𝑦𝐶𝑘_)<br>+_ℓ_FT(_𝑓_W_𝑆_<br>FM (_𝑥𝑎_)_, 𝑦𝑎_) +_ℓ_FT(_𝑔_W⋄(_𝑥𝑏_)_, 𝑦𝑏_)<br>where⋄∈{_𝐺,𝐶𝑘_}, {_𝑥𝑎, 𝑦𝑎_} and {_𝑥𝑏, 𝑦𝑏_} are fne-tuning<br>data, and their specifc forms are algorithm-dependent.<br>|federated<br>co-optimization|[33, 43]|
||_ℓ𝐶𝑘_<br>TA (_𝑔_W_𝐺_<br>FM (_𝑥𝐶𝑘_)_, 𝑦𝐶𝑘_)<br>where_𝑔_W_𝐺_<br>FM is the global domain-specifc foundation<br>model shared by all clients.|federated full-model<br>training or fne-tuning|[96, 164]|
||_ℓ𝐶𝑘_<br>TA (_𝜙_W_𝐺_<br>_𝑎_⊕_𝑔_W_𝐶𝑘_<br>FM<br>(_𝑥𝐶𝑘_)_, 𝑦𝐶𝑘_)<br>where_𝜙_W_𝐺_<br>_𝑎_is the global PEFT module shared by all clients,<br>and_𝑔_W_𝐶𝑘_<br>FM<br>is client_𝑘_’s FM and is frozen during training.|federated parameter-<br>efcient fne-tuning|[193, 194]<br>[14, 187]|



As a case in point, Wang et al. [156] proposed an approach that involves sampling data from a public dataset that closely resembles the distribution of private data owned by clients. These selected samples are utilized to distill an FM into an on-device language model. Then, clients employ these distilled models as initialization for subsequent federated training. Hou et al. [59] proposed a similar approach, but they fine-tune an FM for clients instead of distillation. 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

111:11 

Grounding Foundation Models through Federated Transfer Learning: A General Framework 

In addition to model transfer, the server can adapt the general knowledge of the FM to the clients’ domain models by transferring data-level and representation-level knowledge. Federated prompt tuning [97, 147], federated split learning [92, 153] and federated knowledge distillation [55] are three representative approaches. We formulate their objectives of transferring knowledge from the server’s FM to the client _𝑘_ ’s DM as follows: 

**==> picture [360 x 60] intentionally omitted <==**

_federated knowledge distillation:_ 

**==> picture [225 x 38] intentionally omitted <==**

where _ℎ_ WHE[⋄][,] _[𝑓]_[W] BA _[𝑆]_[, and] _[ 𝑔]_[W] BO _𝐶𝑘_[are the head, backbone, and bottom models split from the FM] _[ 𝑓]_[W] FM _[𝑆]_[,] respectively; [·, ·] stands for concatenation; _𝑓_ ◦ _𝑔_ is the function composition such that the outputs of the function _𝑔_ are fed into the function _𝑓_ ; _ℓ_ TA _[𝐶][𝑘]_[is the task loss for training client] _[ 𝑘]_[’s DM using] local data { _𝑥[𝐶][𝑘] ,𝑦[𝐶][𝑘]_ }; _ℓ_ KD _[𝐶][𝑘]_[is the knowledge distillation loss for distilling FM’s knowledge in the] form of _𝑧[𝑆]_ to client _𝑘_ ’s DM based on _𝑧[𝐶][𝑘]_ . The particular form of _𝑧[𝐶][𝑘]_ varies according to the specific application. It could potentially be representations or synthetic data generated by the local model of client _𝐶𝑘_ , or it may even be the local data of client _𝐶𝑘_ . 

Federated prompt optimization can be prompt generator optimization or discrete prompt optimization. For the former [36, 93, 97, 149], a client _𝑘_ trains its local prompt generator _𝑔_ W _𝐶𝑘_ based on its own local data and the responses made by _𝑓_ WFM _𝑆_[. For the latter [][49][,][ 143][,][ 199][], a client] _[ 𝑘]_[optimizes] discrete prompts with the guidance of the FM. In federated split learning [92, 135, 153, 171, 197], the FM _𝑓_ WFM _𝑆_[typically is split into a head model] _[ℎ]_[W] HE[⋄] _[,]_[⋄∈{] _[𝑆,𝐶][𝑘]_[}][, a backbone model] _[ 𝑓]_[W] BA _[𝑆]_[, and a bottom] model _𝑔_ WBO _𝐶𝑘_[. The backbone model is deployed on the server side, and the bottom model is deployed] on the client side, while the head model can be deployed on either side. The server and clients collaborate to train the dispersed FM. The core idea of federated knowledge distillation [55, 57, 62] is to train each client’s domain model _𝑔_ W _𝐶𝑘_ using knowledge _𝑧[𝑆]_ generated by the FM _𝑓_ WFM _𝑆_[and] optionally client’s local datasets D _[𝐶][𝑘]_ . 

**To achieve the objective of setting** _○_ **2** , federated offsite tuning [30, 43, 73, 161, 169] and federated knowledge distillation [182] are two representative approaches. We formulate their objectives as follows: 

**==> picture [322 x 22] intentionally omitted <==**

**==> picture [356 x 37] intentionally omitted <==**

where _𝜙_ W _𝑎𝑆_[and] _[ 𝜓]_[W] _𝑏[𝑆]_[are the two adapters selected from] _[𝑓]_[W] FM _[𝑆]_[, and] _[𝑓]_[˜] W[�] FM _[𝑆]_[is emulator compressed] from _𝑓_ WFM _𝑆_[;] _[ℓ]_ TA _[𝐶][𝑘]_[is][the][task][loss][for][training] _[ 𝜙]_[W] _𝑎[𝑆]_[and] _[ 𝜓]_[W] _𝑏[𝑆]_[with][the][help][of][emulator] _[𝑓]_[˜] W[�] FM _[𝑆]_[;] _[ℓ]_ TA _[𝑆]_ is the task loss for fine-tuning the server’s _𝑓_ WFM _𝑆_[using local data][ {] _[𝑥][𝑆][,𝑦][𝑆]_[}][;] _[ ℓ]_ KD _[𝑆]_[is the knowledge] distillation loss for fine-tuning _𝑓_ WFM _𝑆_[using representations] _[ 𝑧][𝐶][𝑘]_[generated by client] _[ 𝑘]_[’s local DM] _𝑔_ W _𝐶𝑘_ based on _𝑧[𝑆]_ . The particular form of _𝑧[𝑆]_ varies according to the specific application. It could 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Yan and Tao, et al. 

111:12 

potentially be representations or synthetic data generated by the model of the server _𝑆_ , or it may be the local data of the server _𝑆_ . 

In federated offsite tuning [30, 43, 161], the server first sends _𝜙_ W _𝑎𝑆_[,] _[ 𝜓]_[W] _𝑏[𝑆]_[, and] _[𝑓]_[˜] W[�] FM _[𝑆]_[to all clients] before training. Then, each client trains the adaptors˜ _𝜙_ W _𝑎𝑆_[and] _[ 𝜓]_[W] _𝑏[𝑆]_[with the help of the emulator] _𝑓_ W�FM _[𝑆]_[based][on][its][local][data.][Next,][all][clients][send][their][adaptors][back][to][the][server,][which][in] turn aggregates clients’ adaptors and plugs the aggregated adaptors back to the FM. In federated knowledge distillation [182], the _𝑓_ WFM _𝑆_[at the server is fine-tuned by the representations generated] by each client’s _𝑔_ W _𝐶𝑘_ . In both approaches, _𝑓_ WFM _𝑆_[can be optionally fine-tuned by the server’s local] data if available. 

**To achieve the objective of setting** _○_ **3** , the server’s FM and clients’ DMs are co-optimized through sharing knowledge of each other. This specific co-optimization objective of each client _𝑘_ can be formulated as follows. 

**==> picture [352 x 53] intentionally omitted <==**

where _𝑔_ W _𝐺_ is the global model shared by all clients when ⋄ is _𝐺_ , and _𝑔_ W _𝐶𝑘_ is the personalized model of client _𝑘_ when ⋄ is _𝐶𝑘_ ; _ℓ_ TA _[𝐶][𝑘]_[is the task loss for training client] _[ 𝑘]_[’s DM] _[ 𝑔]_[W][⋄] _[,]_[⋄∈{] _[𝐺,𝐶][𝑘]_[}] based on local data { _𝑥[𝐶][𝑘] ,𝑦[𝐶][𝑘]_ }; _ℓ_ FT is the loss for fine-tuning _𝑓_ WFM _𝑆_[and] _[ 𝑔]_[W][⋄][using][knowledge] in the form of { _𝑥[𝑎] ,𝑦[𝑎]_ } and { _𝑥[𝑏] ,𝑦[𝑏]_ }, respectively. The specific forms of { _𝑥[𝑎] ,𝑦[𝑎]_ } and { _𝑥[𝑏] ,𝑦[𝑏]_ } are algorithm-dependent. 

The federated co-optimization can be implemented in various forms. Fan et al. [43] proposed FedCoLLM [43] that accomplishes the co-optimization by distilling knowledge between the server’s FM _𝑓_ WFM _𝑆_[and the global DM] _[ 𝑔]_[W] _[𝐺]_[aggregated from client’s local DMs. In FedCoLLM,] _[ 𝑥][𝑎]_[=] _[ 𝑥][𝑏]_[=] _[ 𝑥][𝑆]_[,] _𝑦[𝑎]_ = _𝑔𝑊 𝐺_ ( _𝑥[𝑆]_ ), and _𝑦[𝑏]_ = _𝑓_ WFM _𝑆_[(] _[𝑥][𝑆]_[)][ where] _[ 𝑥][𝑆]_[is public data. Deng et al][. [33]][ proposed CrossLM that] accomplishes the co-optimization of _𝑓_ WFM _𝑆_[and] _[ 𝑔]_[W] _[𝐶𝑘][,𝑘]_[∈{][1] _[, . . . , 𝐾]_[}][ based on a synthetic dataset] generated by _𝑓_ WFM _𝑆_[. In CrossLM,] _[ 𝑦][𝑎]_[=] _[ 𝑦][𝑏]_[=] _[ 𝑦][𝑆]_[and] _[ 𝑥][𝑎]_[=] _[ 𝑥][𝑏]_[=] _[𝑓]_[W] FM _[𝑆]_[(F (] _[𝑦][𝑆]_[))][where] _[ 𝑦][𝑆]_[is the given] labels and F ( _𝑦[𝑆]_ ) is the corresponding label-descriptive prompts. 

A special case of objective _○_ 3 is that the server serves no FM while clients’ DMs are initialized with FMs, and client’s domain-specific FMs are trained with full model fine-tuning (see Eq.(5)) or parameter-efficient fine-tuning techniques (see Eq.(6)). We formulate the specific objectives of each client _𝑘_ as follows. 

**==> picture [360 x 21] intentionally omitted <==**

**==> picture [349 x 20] intentionally omitted <==**

where _𝑔_ WFM _𝐺_[is the global FM,] _[ 𝑔]_[W] FM _𝐶𝑘_[is the local FM of client] _[ 𝑘]_[, and] _[ 𝜙]_[W] _𝑎[𝐺]_[is the global PEFT module] parameterized by W _𝑎[𝐺]_[(e.g., adaptor and LoRA) and shared by all clients;][ ⊕][denotes an operator] that composes _𝑔_ WFM _𝐶𝑘_[with PEFT module] _[ 𝜙]_[W] _𝑎[𝐺]_[;] _[ ℓ]_ TA _[𝐶][𝑘]_[is the task loss for optimizing the global FM or] PEFT module _𝜙_ W _𝑎𝐺_[based on client] _[ 𝑘]_[’s local data] _[ 𝑥][𝐶][𝑘]_[and] _[ 𝑦][𝐶][𝑘]_[.] 

In federated full-model training or fine-tuning [96, 164], clients initialize their DMs with FMs having the same architecture and conduct knowledge transfer by sharing their full DMs with the server for aggregation. In federated parameter-efficient fine-tuning [14, 187, 193, 194], clients 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Grounding Foundation Models through Federated Transfer Learning: A General Framework 

111:13 

initialize their DMs with FMs that may have different architectures and conduct knowledge transfer by sharing partial or proxies of their DMs. 

## **3.4 Formulations of Privacy Leakage** 

The privacy leakage _𝜖𝑝_ measures the privacy loss incurred by a computation (e.g., deep learning) when certain privacy protection mechanisms are applied. It can be defined in various forms. Herein, we introduce Differential privacy leakage [1, 140] and Bayesian privacy leakage [190]. 

_Differential privacy leakage._ Let _𝜖𝑝[𝐶][𝑘]_ represent the privacy leakage of client _𝑘_ . Given a randomization mechanism M, neighboring databases D _[𝐶][𝑘] ,_ D[ˆ] _[𝐶][𝑘]_ of client _𝑘_ , the privacy leakage of the federated learning is defined as follows. 

**==> picture [308 x 30] intentionally omitted <==**

where _𝜖[𝐶][𝑘] 𝑝_[(] _[𝑜]_[)][ is the privacy leakage of outcome] _[ 𝑜]_[at client] _[ 𝑘]_[.] The _𝜖𝑝_ in formulation Eq.(16) quantifies the privacy loss that an individual faces when its data is included in a computation and establishes the correspondence between the maximum amount of privacy leakage and the level of privacy protection. A smaller value of _𝜖𝑝_ implies a stronger privacy guarantee. The exact relationship between the privacy leakage and the level of privacy protection may vary depending on the specific differentially private mechanism used. Different mechanisms have different privacy guarantees and may incur privacy leakage differently. The widely accepted differentially private mechanism in deep learning is DP-SGD [1]. 

Although DP-SGD is a commonly used protection mechanism, it has limitations. Firstly, DP-SGD and its variations [70, 137] generally do not consider the prior distributions of privacy data, thereby being prior-independent. Consequently, they are inadequate for modeling recent Bayesian privacy attacks, for example, DLG [200]. Secondly, differential privacy protects data privacy by introducing random noise during computation, and it fails to consider other protection mechanisms, such as sparsification. To mitigate these drawbacks, Zhang et al. [190] introduced Bayesian privacy leakage to federated learning. 

_Bayesian privacy leakage._ Let _𝜖𝑝[𝐶][𝑘]_ represent the privacy leakage of client _𝑘_ . The privacy leakage of the federated learning is defined as follows. 

**==> picture [290 x 30] intentionally omitted <==**

where P _[𝐶][𝑘] 𝐴_[and][ P] _𝑂[𝐶][𝑘]_[represent the attacker’s belief distribution about private data][ D] _[𝐶][𝑘]_[of client] _[ 𝑘]_ upon observing the protected information and without observing any information, respectively, and JS(·||·) denotes Jensen-Shannon divergence between two distributions [190]. Bayesian privacy leakage measures the variation between the adversary’s prior and posterior beliefs on private data. Based on Bayesian privacy leakage, Zhang et al. [190] provided lower bounds of _𝜖𝑝_ for three privacy-preserving mechanisms, including Randomization, Sparsification, and Homomorphic Encryption. 

## **4 FTL-FM TAXONOMY** 

We break down the general questions we raised in the introduction into the following five research issues: (1) What to transfer; (2) How to transfer; (3) What to protect; (4) How to protect; (5) How to attack. Based on the three FTL-FM settings and the five research issues, we construct a taxonomy to categorize state-of-the-art FTL-FM works, as shown in Table 2. 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Yan and Tao, et al. 

111:14 

- "What to Transfer (WT)" asks what kind of knowledge is transferred between participating parties of federated learning. Motivated by [120], we consider three kinds of knowledge that can be transferred between parties: _data-level knowledge_ , _representation-level knowledge_ , and _model-level knowledge_ . Specifically, _data-level knowledge_ refers to synthetic or original data from a dataset as well as prompts manually or automatically generated. _representation-level knowledge_ refers to intermediate training results such as representations, logits, and gradients. _model-level knowledge_ refers to model parameters. 

- "How to Transfer (HT)" asks about the specific transfer method leveraged by an FTL-LLM work. We provide five categories of transferring methods: _data transfer_ for transferring datalevel knowledge; _split learning_ and _representation transfer_ for transferring representationlevel knowledge; _homo-model transfer_ and _hetero-model transfer_ for transferring model-level knowledge. From Section 5 to Section 7, we will discuss the specific transfer method used by each FTL-FM work. 

- "What to Protect (WP)" asks what information is protected during knowledge transfer. We consider four kinds of information that can be protected during knowledge transfer: data (D _[𝑆]_ ) and model (W _[𝑆]_ ) of the server as well as data (D[C] ) and model (W[C] ) of a client. Particularly, we want to protect data privacy as well as model ownership and performance. 

- "How to Protect (HP)" asks about the specific protection method (e.g., differential privacy and secure aggregation) used to protect the target information. 

- "How to Attack (HA)" asks the way to attack the protected information. For conciseness, we present _semi-honest_ and _malicious_ attacks in the taxonomy for categorization. Semi-honest attackers follow federated learning training and inference protocols but may try to infer the private data of participating parties based on observed information, while malicious attackers may update intermediate training results or model architecture maliciously to extract private information or jeopardize the model performance of participating parties. 

The taxonomy (see Table 2) elucidates settings and technical details of state-of-the-art FTL-FM works. Note that Table 2 presents only FTL-FM works that consider all the research issues discussed aforementioned and focus on the _training_ phase[1] . 

From Table 2, we can see that most of the FTL-FM works focus on the setting of transferring and adapting knowledge of the FM to DMs (i.e., the first setting), and these works involve a wide range of knowledge transfer techniques, including data transfer, split learning, homo-model transfer, and hetero-model transfer. This is expected because adapting or customizing FMs to downstream domain-specific tasks is a pivotal research area. The setting of augmenting FMs with domainspecific knowledge (i.e., the second setting) is rarely studied, involving only offsite-tuning [169] and its federated learning counterparts [43]. The third setting focuses on investigating model transfer techniques to co-optimize FMs and DMs. 

From the perspective of data and model protection, most of the FTL-FM works (superscripted by ∗) focus on protecting data privacy under semi-honest attacks. Backdoor (superscripted by ‡), including both attack and defense, is also an active research area. While the model ownership protection (superscripted by †) is under-explored. 

Next, we will review FTL-FM works presented in Table 2 and other relevant works that fall within the spectrum of FTL-FM in Sections 5, 6, and 7, respectively. These methods can be reduced to the formulations defined under the FTL-FM framework (see Definition 3.1). We will indicate their corresponding relationships in the discussion. 

> 1We are aware that many FTL-FM works are dedicated to knowledge transfer techniques without explicitly protecting data privacy, model ownership, or defending against backdoor attacks. We will discuss these works in detail from Section 5 to Section 7 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

**==> picture [567 x 148] intentionally omitted <==**

|HA|WP<br>HT|Data<br>Transfer|Split<br>Learning|Repr<br>Transfer|Homo-<br>Model<br>Transfer|Hetero-<br>Model<br>Transfer|Data<br>Transfer|Split<br>Learning|Repr<br>Transfer|Homo-<br>Model<br>Transfer|Hetero-<br>Model<br>Transfer|Data<br>Transfer|Split<br>Learning|Repr<br>Transfer|Homo-<br>Model<br>Transfer|Hetero-<br>Model<br>Transfer|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Semi-Honest|D_𝑆_<br>(W_𝑆_)|PPDG<br>[18, 81]∗<br>[110, 185]∗|||DP<br>[6, 12, 138]∗,<br>MP [179]∗|DP<br>[113, 181]∗|||||CP [169]<br>[30, 43, 73]†||||||
||D_𝐶_<br>(W_𝐶_)||DP [92, 135]∗,<br>WPE [171]∗,<br>PTB [197]∗||PPDS<br>[59, 180]∗|DP [156]∗|||||SA [43, 161]∗||||DP [3, 5]∗,<br>FE [50]∗<br>HE [69]∗|DP<br>[172, 194]∗,<br>PEFT [193]∗,<br>SA [43]∗<br>TEE[64]∗†|
|Malicious|D_𝑆_<br>(W_𝑆_)||||||||||||||NC, DP<br>[178, 191]‡||
||D_𝐶_<br>(W_𝐶_)||||FP [134, 192]‡,<br>OWD [23, 112]‡,<br>MDP [168]‡|OWD [15]‡|||||||||DP [29]∗<br>[45, 131]∗<br>SCR [131]∗||
|Hetero-Model Transfer means the model transferred to other parties has a_diferent_ architecture from the original one; If multiple clients are involved, their model architectures are diferent.<br>∗signifes works defending against data privacy attacks.<br>†signifes works defending against model stealing attacks.<br>‡signifes works defending against backdoor attacks.<br>**Item to be protected:**<br>D_𝑆_: data of server<br>D_𝐶_: data of client<br>W_𝑆_: model of server<br>W_𝐶_: model of client<br>**Protection Methods:**<br>DP: Diferential Privacy<br>PPDG: Privacy-Preserving Data Generation<br>MP: Model Trained via Proxy Data<br>MDP: Masking-Diferential Prompting<br>TEE: Trusted Execution Environment<br>SA: Secure Aggregation<br>PPDS: Privacy-Preserving Data Selection<br>PEFT: Parameter-Efcient Fine-Tuning<br>HE: Homomorphic Encryption<br>NC: Norm Clipping<br>FE: Freezing Embeddings<br>PTB: Perturbation<br>CP: Compression<br>FP: Fine Pruning<br>WPE: Weight Permutation Equivalence<br>OWD: Outlier Word Detection<br>SCR: Scrubbing|||||||||||||||||



Table 2. Taxonomy of existing FTL-FM works. This taxonomy only presents works focusing on the _learning_ (e.g., training, fine-tuning, optimization) phase. 

Yan and Tao, et al. 

111:16 

## **5 FOUNDATION MODELS FOR ENHANCING DOMAIN MODELS** 

In this section, we overview FTL-FM methods that fall into setting _○_ 1 (see Definition 3.1), the objective of which is to transfer and adapt the knowledge of foundation models (FMs) to downstream clients’ domain models (DMs) for exploiting the power of FMs. To this end, the literature proposed a variety of methods involving data-level knowledge transfer, representation-level knowledge transfer, and model-level knowledge transfer. 

Table 3. **Summary of data-level knowledge transfer methods of setting** _○_ **1** . ⃝ denotes that a reference work intends to protect data or model against privacy attacks using certain protection presented in the "How To Protect" columns. DP: Differential Privacy; _𝑆_ FM: FM server; _𝑆_ Fed: federated server; _𝑋_ , _𝑌_ , _𝑌_[ˆ] , and _𝑃_ are input, ground truth response, response generated by server’s FM, and prompt, respectively. Fr.: From. 

|Transfer<br>Method<br>Category|Reference|What To Protect|What To Protect|What To Protect|What To Protect|Exchanged Information|Exchanged Information|How To Protect|How To Protect|
|---|---|---|---|---|---|---|---|---|---|
|||Server(s)||Client(s)||Server(s)<br>To Client(s)|Client(s)<br>To Server(s)|Server|Client|
|||D_𝑆_|W_𝑆_<br>FM|D_𝐶_|W_𝐶_|||||
|Prompt<br>Generator<br>Optimization|BBT [148, 149]<br>BlackVIP [117],|||||ˆ_𝑌_fromW_𝑆_<br>FM|_𝑋_+ soft_𝑃_|||
||BDPL [36]|||||ˆ_𝑌_fromW_𝑆_<br>FM|_𝑋_+ hard_𝑃_|||
||DSP [93]|||||Reward fromW_𝑆_<br>FM|_𝑋_+ hard_𝑃_|||
||Fed-BBPT [97]|||||Fr._𝑆_FM:<br>ˆ_𝑌_fromW_𝑆_<br>FM<br>Fr._𝑆_Fed: Global model|To_𝑆_FM: _𝑋_+ soft_𝑃_<br>To_𝑆_Fed: W_𝐶_|||
||FedBPT [147]|||||Fr._𝑆_FM:<br>ˆ_𝑌_fromW_𝑆_<br>FM<br>Fr._𝑆_Fed: Global distr. of_𝑃_|To_𝑆_FM: _𝑋_+ soft_𝑃_<br>To_𝑆_Fed: Local distr. of_𝑃_|||
||ZooPFL [107]|||||Fr._𝑆_FM:<br>ˆ_𝑌_fromW_𝑆_<br>FM<br>Fr._𝑆_Fed: Global encoder|To_𝑆_FM: Perturbed_𝑋_<br>To_𝑆_Fed: Local encoder|||
|Discrete<br>Prompt<br>Optimization|APE [199]<br>DLN [143]|||||ˆ_𝑌_fromW_𝑆_<br>FM|Queries to initialize,<br>evaluate, and generate_𝑃_|||
||EvoPrompt [58]|||||ˆ_𝑌_fromW_𝑆_<br>FM|Queries to crossover,<br>mutate, and evaluate_𝑃_|||
||PromptAgent [158]|||||ˆ_𝑌_fromW_𝑆_<br>FM|Queries to retrieve error<br>and generate error feedback;<br>Queries to update_𝑃_|||
|LLM-generated<br>Knowledge<br>Transfer|Fine-tune-CoT [57]<br>Prompting [109]<br>MT-COT [88]|||||Reasoning explanations<br>fromW_𝑆_<br>FM|_𝑋_+ hard_𝑃_|||
||D-SBS [62]|||||Rationals for ˆ_𝑌_fromW_𝑆_<br>FM|_𝑋_+ hard_𝑃_|||
||Sci-CoT [108]|||||Rationals for_𝑋_fromW_𝑆_<br>FM|_𝑋_+ hard_𝑃_|||
||PaD [202]|||||ReasoningPrograms fromW_𝑆_<br>FM|_𝑋_+ hard_𝑃_|||
||LaMini-LM [165]|||||Instructions fromW_𝑆_<br>FM|_𝑋_+ hard_𝑃_|||
|Synthetic Data<br>Transfer|[18, 81, 110, 185]|⃝||||Data generated via<br>DP-tunedW_𝑆_<br>FM||DP||



## **5.1 FM adapted to DMs through data-level knowledge transfer** 

The literature has explored mainly four categories of data-level knowledge transfer methods that adapt the knowledge of FMs to a client of a specific domain: (1) the client prompts tuning a closedsource FM (e.g., ChatGPT) by optimizing a local prompt generator based on its domain-specific data and predictions generated by the FM. (2) the client optimizes discrete prompts with the guidance of FMs. (3) the client fine-tunes its domain model with knowledge generated by FMs. (4) An FM server transfers data generated by general-purpose FMs or FMs augmented with industry-level knowledge (e.g., LawGPT [115], FinGPT [175], BloombergGPT [166], and Med-PaLM2 [139]) to 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Grounding Foundation Models through Federated Transfer Learning: A General Framework 

111:17 

**==> picture [376 x 232] intentionally omitted <==**

Fig. 6. Illustration of adapting knowledge of the server’s foundation model (FM) to clients’ domain models (DMs) through prompt generator tuning. (a) illustrates that a client can adapt the knowledge of the server’s FM to its local task via training a local prompt generator. (b) extends the scenario of (a) to multiple clients. (b) illustrates that each client trains a local prompt generator supervised by predictions of the FM, and these clients also leverage the FedAvg algorithm or its variants with the help of the federated server to train their local domain models. 

clients of specific domains. We summarize data-level knowledge transfer methods that fall into setting _○_ 1 in Table 3[2] and elaborate on these methods in this subsection. 

_5.1.1 Prompt Generator Optimization._ Alternatively, clients can adapt knowledge of the FM to their specific domains through federated prompt optimization. A typical setting of federated prompt optimization involves a client that learns a local prompt generator to generate prompts that can guide the FM toward the desired responses (illustrated in Figure 6(a)). 

BBT [149], BBTv2 [148], and BlackVIP [117] proposed that a client can customize a remote FM (e.g., RoBERTalarge [106], BARTlarge [84], and ViT-B [126]) by optimizing a domain-specific prompt generator based on its local data together with the predictions (e.g., logits) generated by the remote FM. BBT and BBTv2 employ a gradient-free method called CMA-ES (Covariance Matrix Adaptation Evolution Strategy) [52] to optimize the client’s local prompt generator, whereas BlackVIP leverages SPSA (Simultaneous Perturbation Stochastic Approximation) [144] to efficiently approximates the high-dimensional gradients, which then are used to optimize the prompt generator. BBT, BBTv2, and BlackVIP require the FM API to take continuous (i.e., soft) prompts as input, and thus, they cannot be applied to FM APIs that only accept discrete inputs. To eliminate this constraint, BDPL [36] and DSP [93] were proposed to learn a client side’s discrete (i.e., hard) prompt generator (DPG) for 

> 2While we consider an FTL-FM approach should incorporate certain protection mechanisms to protect data or models, we still review highly relevant works that prioritize the development of knowledge transfer methods without considering data or model protection and include them in the Table to ensure thoroughness. (same for Section 6 and Section 7). These methods leave "blank" in the "What To Protect" and "How To Protect" columns. 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Yan and Tao, et al. 

111:18 

customizing FM’s responses. BDPL adopts a variance-reduced policy gradient algorithm [198] to optimize the DPG, while DSP optimizes the DPG through supervised fine-tuning and reinforcement learning. BBT, BBTv2, BlackVIP, BDPL, and DSP involve only one client, and thus, they correspond to stage 2 of the first objective formulated in Eq.(2) with _𝐾_ = 1 _, 𝑝[𝐶]_[1] = 1, _𝜂_ = 0, the domain model W _[𝐶]_[1] is the client’s local prompt generator and the specific form of the loss _ℓ[𝐶]_[1] (WFM _[𝑆][,]_[ W] _[𝐶]_[1][;] _[𝑑]_[)][ is] formulated in Eq.(8). 

The aforementioned federated prompt tuning methods involve an FM server and only one client. Fed-BBPT [97] and FedBPT [147] extend the federated prompt tuning to multiple clients, the workflow of which is illustrated in Figure 6(b). More specifically, Fed-BBPT and FedBPT involve two servers: an FM server, denoted as _𝑆_ FM, and a federated server, denoted as _𝑆_ Fed. _𝑆_ FM hosts an FM to be prompted by clients, whereas _𝑆_ Fed is for federated tuning clients’ local prompt generators. In Fed-BBPT, each client leverages the Simultaneous Perturbation Stochastic Approximation [145] to train its prompt generators based on local data and predictions generated by the FM, and the federated server aggregates clients’ local prompt generators to form the global prompt generator. FedBPT differs from Fed-BBPT in that each client in FedBPT exploits CMA-ES to optimize the distribution of prompts generated by its prompt generator, and the server derives the global prompt generator by aggregating local distributions of clients’ prompts. Generally, Fed-BBPT and FedBPT adhere to the objective formulated in Eq.(2) with _𝐾 >_ 1, _𝜂_ = 0, the domain model W _[𝐶][𝑘]_ of each client _𝑘_ is a prompt generator and the specific loss of federated prompt tuning _ℓ[𝐶][𝑘]_ (WFM _[𝑆][,]_[ W] _[𝐶][𝑘]_[;] _[𝑑]_[)] between the FM server and a client _𝑘_ is formulated in Eq.(8). 

ZooPFL [107] adapts the knowledge of FM to downstream clients’ tasks by training a clientspecific embedding and a semantic re-mapping module for each client. More specifically, each client appends the client-specific embedding to the embedding generated by a pre-trained auto-encoder, which aims to make the client’s local input consistent with the FM. Clients also collaboratively fine-tune encoders of their auto-encoders through FedAVG [111] to share knowledge. The semantic re-mapping module aligns the logits output from the FM with the semantic space of clients’ local tasks. ZooPFL adheres to the objective formulated in Eq. (2) with _𝐾 >_ 1, _𝜂_ = 0. The domain model W _[𝐶𝑘]_ of each client _𝑘_ in ZooPFL is the client-specific embedding and semantic re-mapping module. 

_5.1.2 Discrete Prompt Optimization._ Another line of research on federated prompt tuning is federated discrete prompt optimization (FedDPO), in which the client aims to find the optimal discrete prompt that maximizes the performance of the queried FM WFM _[𝑆]_[towards a score function][ R][(e.g.,] accuracy) on certain validation data Dval. The objective of the FedDPO is a variant of Eq.(8). We write this objective as follows: 

**==> picture [271 x 17] intentionally omitted <==**

where _𝑋_ is the input, _𝑃_ is the prompt and [ _𝑋, 𝑃_ ] forms the query to the _𝑓_ WFM _𝑆_[hosted by a server.] 

Figure 7(a) provides a high-level illustration of FedDPO. Generally, the discrete prompt optimization procedure involves three steps: evaluate existing prompts, select prompts with the best scores, and generate candidate prompts. The three steps iterate until the algorithm converges. During the iteration, the client keeps querying the server’s FM and possibly an auxiliary local FM to guide its prompt optimization. Various methods have been proposed to implement Eq.(18). In particular, APE [199] adopts Iterative Monte Carlo Search to explore the prompt search space. During the optimization, APE queries a black-box FM (i.e., GPT-3) to score candidate prompts and generate new prompts. DLN [143] extended APE and proposed Stacked LLMs to guide the prompt optimization. EvoPrompt [49] utilizes evolutionary algorithms to optimize prompts and leverage a black-box FM (i.e., GPT-3.5) to perform evolutionary operators such as crossover and mutation in the Genetic Algorithm. PromptAgent [158] proposed an agent-based framework for optimizing 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Grounding Foundation Models through Federated Transfer Learning: A General Framework 

111:19 

**==> picture [392 x 225] intentionally omitted <==**

Fig. 7. Illustration of federated discrete prompt tuning, LLM-generated knowledge transfer, and synthetic data transfer. (a) illustrates that a client adapts the knowledge of the FM to its local task by querying the FM to guide the discrete prompt optimization. The client may also turn to a local FM to provide guidance. (b) illustrates that a client queries an LLM to generate emergent ability knowledge and leverages this knowledge to fine-tune its local domain model. (c) illustrates that the knowledge of FM is transferred to downstream clients via privacy-preserving synthetic data sharing. 

prompts, aiming to produce expert-level task prompts via strategic planning and reflecting with error feedback during the optimization. Specifically, PromptAgent applies Monte Carlo Tree Search to orchestrate the prompt optimization: given a current prompt, the agent first queries an FM (i.e., GPT-3.5) to collect errors from the task dataset; next, it queries an FM (i.e., GPT-4) to provide error feedback, and then updates the prompt according to the feedback and transits to the next iteration. 

While these federated prompt optimization methods (including prompt generator tuning and discrete prompt tuning) work well in adapting knowledge of FMs to clients’ domain-specific tasks, they put the privacy of clients’ local data at high risk since they send (soft or hard) prompts and input text directly to the FM server without any privacy protection. For applications where (training and inference) data contains sensitive and private information of users, privacy-preserving techniques such as DP-rewrite [65] should be applied to data transmitted between parties. 

_5.1.3 LLM-generated Knowledge Transfer._ Large-scale FMs (i.e., LLMs) have demonstrated remarkable abilities, coined as emergent abilities [163], which encompass multiple captivating aspects, such as In-Context Learning (ICL), Chain-of-Thought (CoT), and Instruction Following (IF). LLMgenerated Knowledge Distillation aims to efficiently fine-tune small LLMs for a client using knowledge generated by a powerful LLM. Figure 7(b) provides a high-level illustration of LLM-generated Knowledge Distillation. 

Fine-tune-CoT [57], CoT Prompting [109] and MT-COT [88] prompt an LLM (e.g., GPT-3 or PaLM) to generate reasoning explanations and leverage these reasoning explanations to fine-tune a student model (e.g., T5). Distilling Step-by-Step (D-SBS) [62] prompts an LLM (e.g., PaLM) to generate labels along with rationales that justify the labels. D-SBS then leverages these rationales to fine-tune a 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Yan and Tao, et al. 

111:20 

student model (e.g., T5). In addition to rationales, D-SBS also exploits labels of the fine-tuning dataset as additional guidance to fine-tune the student model. Sci-CoT [108] proposed a similar approach as D-SBS, but it conducts the distillation through two small models: The first small model (i.e., Flan-T5-small) is fine-tuned by rationales generated by an LLM (i.e., GPT-3.5), aiming to generate rationales for questions. Subsequently, the second model (i.e., Flan-T5-small) is fine-tuned by the rationales generated by the first model, aiming to answer questions. PaD [202] queries GPT-3.5 to obtain reasoning programs for input questions and leverages the reasoning programs to fine-tune student models. PaD also leverages self-distillation as an additional supervision term during finetuning. To facilitate the deployment of language models in resource-constrained environments, LaMini-LM [165] generates a large-scale offline distillation dataset comprising 2.58M instructions collected from various existing datasets and generated by ChatGPT (i.e., GPT-3.5), and fine-tune a collection of smaller language models (e.g., T5 and GPT2), which achieve comparable performance to Alpaca. 

These methods involve only one client. They adheres to the objective formulated in Eq.(2) with _𝐾_ = 1, _𝑝[𝐶]_[1] = 1, _𝑝[𝑆]_ = 0, and _𝜂_ = 0. The specific loss _ℓ[𝐶]_[1] (WFM _[𝑆][,]_[ W] _[𝐶]_[1][;] _[𝑑]_[)][of training the client 1’] domain model W _[𝐶]_[1] using local data and knowledge transferred from server’s WFM _[𝑆]_[is formulated] in Eq.(10). Currently, existing LLM-generated Knowledge Distillation methods primarily emphasize enhancing model performance and training efficiency, ignoring potential privacy concerns that may arise during the knowledge transfer process (as reported in Table 3). Nonetheless, privacy holds paramount importance in numerous real-life applications, particularly within the domains of finance and healthcare. Therefore, it is imperative to delve into the realm of privacy-preserving LLM-generated knowledge distillation, as it holds significant practical and research values. 

_5.1.4 Synthetic Data Transfer._ In some proprietary domains, such as the audit department in a bank, data resources are typically limited for deep learning tasks. One potential solution to address data scarcity is leveraging FMs pre-trained on a large corpus of domain-specific data to generate synthetic training and testing data (e.g., LawGPT [115]). However, domain-specific data (e.g., financial and legal data) typically contain sensitive and private information. Thus, directly releasing FMs trained on these data presents potential privacy issues because sensitive information encoded in FMs can possibly be recovered by adversaries. In order to share synthetic data generated by FMs without compromising the privacy of training data, privacy-preserving data generation methods have been proposed [18, 81, 110, 185]. Essentially, these methods first fine-tune a pretrained public FM using differential privacy (DP) on private domain data and then exploit the DP-tuned FM to generate new data, which can be distributed to downstream clients to augment their training data (illustrated in Figure 7(c)). These methods correspond to stage 1 of objective _○_ 1 formulated in Eq.(1) but with an additional step of generating data using fine-tuned FMs. 

## **5.2 FM adapted to DMs through representation-level knowledge transfer** 

Representation-level knowledge transfer (RLKT) refers to transferring and adapting knowledge of FMs to domain-specific models through passing representation-level knowledge, such as intermediate forward outputs and backward gradients, between FL participating parties. In literature, _split learning_ [105] and _representation transfer_ are two main categories of RLKT explored in the setting _○_ 1 of FTL-FM. We summarize the two categories of RLKT methods in Table 4 and elaborate on these methods in this subsection. 

In a two-party federated split learning setting involving a client and a server, the client typically owns a private dataset and a small portion of an FM, while the server owns the rest larger portion. The objective of FM-based split learning is to adapt the knowledge of FM to the client’s specific domain by fine-tuning the distributed FM using the client’s local data. The FM is often split into 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Grounding Foundation Models through Federated Transfer Learning: A General Framework 

111:21 

Table 4. **Summary of representation-level knowledge transfer methods of setting** _○_ **1** . ⃝ denotes that a reference work intends to protect data or models against privacy attacks using certain protection presented in the "How To Protect" columns. DP: Differential Privacy; PTB: Perturbation; WPE: Weight Permutation Equivalence; repr: Representation. 

|Transfer<br>Method<br>Category|Reference|What To Protect|What To Protect|What To Protect|What To Protect|Exchanged Information|Exchanged Information|How To Protect|How To Protect|
|---|---|---|---|---|---|---|---|---|---|
|||Server(s)||Client(s)||Server(s)<br>To Client(s)|Client(s)<br>To Server(s)|Server|Client|
|||D_𝑆_|W_𝑆_<br>FM|D_𝐶_|W_𝐶_|||||
|Split<br>Learning|TextObfuscator [197]|||⃝||Backwardgradient|Forward repr+_𝑌_||PTB|
||SAP [135]|||⃝||Prediction|Forward repr,<br>Backward gradient||PTB|
||RAPT [92]|||⃝||Prediction<br>Backward gradient|Forward Repr,<br>Backward gradient||DP|
||Shufed<br>Transformer [171]|||⃝||Forward Repr,<br>Backward gradient|Forward Repr,<br>Backward gradient||WPE|
||PrivateLoRA [159]|||||Forward Repr,<br>Backward gradient|Forward Repr,<br>Backward gradient|||
||FedBERT [153]|||||Forward Repr,<br>Backward gradient|Forward Repr,<br>Backward gradient|||
|Repr<br>Transfer|FedGKT [55]|||||Global logit|Repr + Logit|||



an FM backbone and multiple other smaller parts. The FM backbone is the most computationally expensive part and is typically deployed on a server with sufficient computing resources, while other parts can be deployed on either the client or server. The training procedure of distributed FM follows the conventional split learning procedure using stochastic gradient descent, but each portion of FM is trained by a different party (i.e., client and server). Figure 8 illustrates three two-party federated split learning settings studied in the literature. 

TextObfuscator [197], RAPT [92], and Shuffled Transformer [171] investigated the first two settings of two-party federated split learning, as illustrated in Figure 8(a) and Figure 8(b). In TextObfuscator [197], a RoBERTabase model [106] is divided into a large server model and a smaller client model. The client and server collaboratively train the two models following the split learning protocol. To protect privacy, the client perturbs the representations to be shared with the server with semantically similar alternatives based on clustering. However, the client in TextObfuscator sends labels directly to the server to compute the loss, thereby leaking the private label information. Figure 8(a) provides a high-level overview of the workflow of TextObfuscator. RAPT [92] deploys the head and bottom of an FM (i.e., BERTbase [35] or T5base [129]) on the client side while the FM backbone on the server side, and thus the client in RAPT retains both input texts and labels at local. Besides, RAPT leverages _𝑑 𝜒_ -privacy [19] to protect the client’s private data. Shuffled Transformer investigated the federated split learning setting similar to RAPT, but they focus on designing transformer-based networks (e.g., ViT) that are weight permutation equivalent (WPE). Such WPE networks can prevent the server from inferring the private data of the client without compromising model performance. Figure 8(b) overviews the workflow of RAPT and Shuffled Transformer. TextObfuscator, RAPT, and Shuffled Transformer [171] adhere to the objective formulated in Eq.(2) with _𝐾_ = 1 _, 𝑝[𝐶]_[1] = 1, and _𝜂 >_ 0. Their domain models W _[𝐶]_[1] are composed of an FM bottom and, optionally, an FM head. The specific loss of federated split learning _ℓ[𝐶]_[1] (WFM _[𝑆][,]_[ W] _[𝐶]_[1][;] _[𝑑]_[)][between the server and the client is] formulated in Eq.(9). 

SAP [135] takes a similar setting as TextObfuscator, but it adopts a different training strategy: the client model is frozen while the server model is being fine-tuned using LoRA. To protect its data 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Yan and Tao, et al. 

111:22 

**==> picture [376 x 219] intentionally omitted <==**

Fig. 8. Illustration of adapting knowledge of the server’s foundation model (FM) to the client’s domain model (DM) through federated split learning that involves one server and one client. The two-party federated split learning generally has three scenarios: (a) The FM is split into an FM backbone model and an FM bottom model. The FM backbone is deployed on the server, while the FM bottom model is deployed on the client; (b) The FM is split into an FM backbone model, an FM bottom model, and an FM head model. The FM backbone is deployed on the server, while the FM head and bottom models are deployed on the client; (c) The FM is split into an FM backbone model, an FM bottom model, multiple FM middle models, and an FM head model. The FM backbone is deployed on the server, while the FM head, middle, and bottom models are deployed on the client. 

privacy, the client applies _𝑑 𝜒_ -privacy [19] to obfuscate representation vectors before transmitting them to the server. Furthermore, SAP studied the impact of the FM’s split position on the privacypreserving capacity and the model performance of the SAP framework. It empirically demonstrated that as the number of layers in the bottom model increases, the utility diminishes while the privacypreserving capability strengthens, highlighting the existence of a trade-off between utility and privacy when partitioning the FM. SAP is a variant of the typical federated split learning we formulated in Eq.(9) as it conducts the FM adaptation through fine-tuning the model on the server side, as opposed to the client model. 

PrivateLoRA [159] explored the third setting of federated split learning, as illustrated in Figure 8(c). Inspired by LoRA, PrivateLoRA represents the update Δ _𝑊_ on each linear projection of query, key, or value in self-attention with three sequential low-rank matrices Δ _𝑊_ = _𝐴_ × _𝑀_ × _𝐵_ . Consequently, there are { _𝐴_ } _𝑖[𝐾]_ =1[,][ {] _[𝐵]_[}] _𝑖[𝐾]_ =1[, and][ {] _[𝑀]_[}] _𝑖[𝐾]_ =1[for] _[ 𝐾]_[target linear projections. PrivateLoRA deploys][ {] _[𝐴]_[}] _𝑖[𝐾]_ =1 and { _𝐵_ } _𝑖[𝐾]_ =1[on the server, whereas][ {] _[𝑀]_[}] _𝑖[𝐾]_ =1[on the client in addition to deploying the FM backbone] on the server and FM head and bottom models on the client. The _𝑘_ th FM middle model in Figure 8(c) corresponds to _𝑀𝑘_ . During training, { _𝐴_ } _𝑖[𝐾]_ =1[{] _[𝐵]_[}] _𝑖[𝐾]_ =1[, and the FM backbone are frozen, while] the { _𝑀_ } _𝑖[𝐾]_ =1[, FM head, and FM bottom models are optimized. The benefits of PrivateLoRA lie in] enhancing the performance of the distributed FM on the client’s local task while significantly diminishing communication overheads. 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Grounding Foundation Models through Federated Transfer Learning: A General Framework 

111:23 

**==> picture [368 x 216] intentionally omitted <==**

Fig. 9. Illustration of adapting knowledge of the server’s foundation model (FM) to clients’ domain models (DMs) through representation-level knowledge transfer. (a) illustrates that the knowledge of FM is adapted to clients’ DMs through federated split learning that involves multiple clients, while (b) through federated representation transfer. 

FedBERT [153] extends the federated split learning with one client to multiple clients, the workflow of which is illustrated in Figure 9(a). In FedBERT, a pre-specified FM (e.g., robertabase and GPT2 [128]) is split into three parts: FM backbone, FM head, and FM bottom. The FM backbone is deployed on the server, while the FM head and FM bottom are deployed on each client. Clients in FedBERT collaborate with the server to train the FM backbone and their corresponding FM bottoms and heads following conventional split learning protocol [105]. FedBERT adheres to the objective formulation Eq.(2) with _𝐾 >_ 1, and _𝜂_ = 0. The domain model W _[𝐶][𝑘]_ of each client _𝑘_ is composed of an FM head and an FM bottom, and the specific loss of federated split learning _ℓ[𝐶][𝑘]_ (WFM _[𝑆][,]_[ W] _[𝐶][𝑘]_[;] _[𝑑]_[)] between the server and a client _𝑘_ is formulated in Eq.(9). 

Federated split learning enables clients to adapt the knowledge of an FM to their domain-specific tasks while consuming only a small amount of computing resources (i.e., a client only needs to train a small portion of an FM). However, clients have to collaborate with the server to make inferences, which may not apply to scenarios where efficient online inference is critical. 

FedGKT [55] offers an alternative representation-level transfer approach that adapts the server’s large model to clients’ DMs. Although FedGKT used ResNet-110 as the server’s model, the same wisdom can apply to FMs. According to FedGKT, each DM and the FM are split into a top part and a bottom part. Upon receiving global logits, each client trains its DM based on its local data and global logits. Then, each client generates local representations and logits using its DM and sends them to the server. The server, in turn, trains its foundation top model using received local representations and logits. Next, the server sends global logits generated from the foundation top model to clients for the next round of training. The training process of FedGKT is illustrated in Figure 9(b). In general, FedGKT adheres to the objective formulated in Eq.(2) with _𝐾 >_ 1,[�] _𝑘[𝐾]_ =1 _[𝑝][𝐶][𝑘]_[=][ 1,] _[ 𝑝][𝑆][>]_[ 0,] 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Yan and Tao, et al. 

111:24 

and _𝜂_ = 0. The specific loss _ℓ[𝐶][𝑘]_ (WFM _[𝑆][,]_[ W] _[𝐶][𝑘]_[;] _[𝑑]_[)][of training client] _[ 𝑘]_[’s domain model][ W] _[𝐶][𝑘]_[using] local data and logits transferred from server’s WFM _[𝑆]_[is formulated in Eq.(10).] 

## **5.3 FM adapted to DMs through model-level knowledge transfer** 

Transferring knowledge from FMs in the form of models to downstream clients is an active research direction for grounding FMs. Model transferring methods can be reduced to the formulation of Eq.(1). We group model transferring methods into two categories. The first category is _homomodel transfer_ , which first minimizes loss _ℓ[𝑆]_ (WFM _[𝑆]_[)][by fine-tuning or pre-training the FM][ W] FM _[𝑆]_ and then transfers the resulting model W[�] FM _[𝑆]_[to downstream clients.] W[�] FM _[𝑆]_[has the same architecture] as the original FM WFM _[𝑆]_[(illustrated in Figure 10(a)). The second category is] _[ hetero-model transfer]_[,] which first minimizes loss _ℓ[𝑆]_ (WFM _[𝑆]_[)][ by compressing the FM][ W] FM _[𝑆]_[and then transfer the resulting] model W[�] SM _[𝑆]_[to][downstream][clients.] W[�] SM _[𝑆]_[has][a][different][architecture][as][the][original][FM][W] FM _[𝑆]_ (illustrated in Figure 10(b)). A model transferring method involves domain adaptation if _𝜆 >_ 0 and privacy protection if _𝜂 >_ 0. We summarize the two categories of model-level knowledge transfer methods in Table 5 and illustrate them in Figure 10(a) and Figure 10(b), respectively. In the following, we will elaborate on these methods of the two categories. 

Table 5. **Summary of model-level knowledge transfer methods of setting** _○_ **1** . ⃝ (⃝[‡] ) denotes that a reference work intends to protect data or model against privacy (backdoor) attacks using certain protection presented in the "How To Protect" columns. DP: Differential Privacy; MP: Model Trained via Proxy Data; PPDS: Privacy-Preserving Data Selection; OWD: Outlier Word Detection; MDP: Masking-Differential Prompting; FP: Fine Pruning. BD: Backdoored; FT: Fine-Tuned; PT: Pre-Trained; _𝑋_ , _𝑌_ , and _𝑃_ are input, ground truth response, and prompt, respectively. 

|Transfer<br>Method<br>Category|Reference|What To Protect|What To Protect|What To Protect|What To Protect|Exchanged Information|Exchanged Information|How To Protect|How To Protect|
|---|---|---|---|---|---|---|---|---|---|
|||Server(s)||Client(s)||Server(s)<br>To Client(s)|Client(s)<br>To Server(s)|Server|Client|
|||D_𝑆_|W_𝑆_<br>FM|D_𝐶_|W_𝐶_|||||
|Homo-<br>Model<br>Transfer|FreD [59]|||⃝||FTW_𝑆_<br>FM|Data statistics||PPDS|
||SPT [180]|||⃝||FTW_𝑆_<br>FM|Domain classier||PPDS|
||EW-Tune [6],<br>JFT [138]|⃝||||FTW_𝑆_<br>FM||DP||
||DP-BiTFiT [12]|⃝||||W_𝑆_<br>FM with FT bias||DP||
||Youssef et al. [179]|⃝||||PartiallyPTW_𝑆_<br>FM||MP||
||NeuBA [192],<br>POR [134]||||⃝‡|BDW_𝑆_<br>FM|||FP|
||BadPre [23]||||⃝‡|BDW_𝑆_<br>FM|||OWD|
||Notable [112]||||⃝‡|BDW_𝑆_<br>FM|||OWD|
||UOR [39]||||⃝‡|BDW_𝑆_<br>FM||||
||MDP [168]||||⃝‡|BDW_𝑆_<br>FM|||MDP|
|Hetero-<br>Model<br>Transfer|DP-Tune [181]|⃝||||Adapter ofW_𝑆_<br>FM||DP||
||DP-KD [113]|⃝||||DistilledW_𝑆_<br>FM||DP||
||DPIMP [113]|⃝||||CompressedW_𝑆_<br>FM||DP||
||Wanget al. [156]|||⃝||DistilledW_𝑆_<br>FM|W_𝐶_||DP|
||Yuan et al. [183]|||||PEFT-tunedW_𝑆_<br>FM||||
||GPT-FL [189]<br>Fenget al. [44]|||||Model trained on data<br>generated byW_𝑆_<br>FM||||
||BD-FMFL [90]|||||BD global model||||
||BadPrompt [15]||||⃝‡|BD prompt model|_𝑋_+_𝑌_+_𝑃_||FP|
||PPT [40]||||⃝‡|BD prompt model|_𝑋_+_𝑌_+_𝑃_|||



J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Grounding Foundation Models through Federated Transfer Learning: A General Framework 

111:25 

**==> picture [284 x 196] intentionally omitted <==**

Fig. 10. Illustration of transferring knowledge of the server’s foundation model (FM) to clients through model transfer. (a) illustrates the knowledge of FM is transferred to downstream clients through homo-model transfer, while (b) through hetero-model transfer. 

For homo-model transfer without adaptation, JFT [138] proposed a selective differential privacy approach to improve the utility of DP-tuned FMs (i.e., Roberta-base and GPT2-small), which can be released to downstream clients. More specifically, JFT first fine-tunes an FM with the redacted version of a private dataset and then fine-tunes the FM again with the original private data using an efficient DP-SGD [89]. DP-BiTFiT [12] aims to improve the efficiency of fine-tining LLMs with DP-SGD by training only bias terms in an FM. Youssef et al. [179] proposed a privacy-preserving approach to share an FM (i.e., BERTbase) pre-trained on a private dataset. More specifically, they proposed to protect the privacy of the private data by sharing only parts of the FM’s pretrained parameters with the rest parameters randomly initialized and releasing a proxy of the private data for downstream clients to fine-tune the FM for complementary knowledge transfer. 

For transferring homo-models adaptive to downstream clients’ data, Yu et al. [180] proposed a selective pre-training method (SPT) to pre-train an FM (e.g., BERTbase) based on training data selected by a domain classifier, which is differential-privately trained on the downstream client’s private data. Consequently, the client can perform better when initialized with the FM pretrained on adaptively selected data than on randomly selected data. FreD [59] was proposed to select the data used to fine-tune an FM (i.e., DistilGPT-2) for initializing models of clients. The data selection is performed based on the statistical information of clients’ private data that is collected leveraging a DP-based federated learning algorithm. In addition to adaptation by data selection, Yuan et al. [183] proposed to build a one-size-fits-all mobile foundation model termed M4 for diversified mobile AI tasks. Specifically, M4 is built on pre-trained and off-the-shelf FMs (e.g., LLaMA-7B) and exposes three learnable parts (e.g., LoRA) to be fine-tuned for downstream mobile AI tasks. Clients have the same task, say image captioning, can deploy the M4 model with learnable parameters trained on image captioning datasets. 

For hetero-model transfer without adaptation, DP-Tune [181] was proposed to differentialprivately fine-tune an additional small set of parameters on top of pre-trained FMs (e.g., GPT-2-XL) using a private dataset so that the fine-tuned new parameters can preserve the privacy of the 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Yan and Tao, et al. 

111:26 

private dataset when releasing to downstream tasks. Mireshghallah et al. [113] proposed privacypreserving knowledge distillation (DP-KD) and pruning (DPIMP) methods based on DP-SGD to compress a pre-trained FM (e.g., BERTbase) to a smaller model, which can meet the memory and latency requirements of specific downstream applications. 

For transferring hetero-models adaptive to downstream tasks, Wang et al. [156] proposed an approach that leverages public data and pre-trained FM (i.e., LaMDA [31]) to enhance downstream cross-device federated learning. More specifically, they first leverage their proposed distribution matching algorithm to sample public data closely resembling the distribution of FL clients’ private data, and then they use the sampled data to distill a pre-trained FM (i.e., LaMDA) into an on-device language model, which serves as an initialization for FL clients. GPT-FL [189] leverages FMs (i.e., Stable Diffusion [132], SpeechT5 [2], and AudioLDM [100]) to generate diversified synthetic data to train a downstream model, which is then distributed to FL clients for model initialization. 

## **5.4 Privacy and Backdoor Attacks** 

In the setting _○_ 1 , the server is the potential adversary, who can launch privacy attacks with the intention of inferring clients’ private information. The server can also carry out backdoor attacks to compromise the utility of clients’ domain models. 

Privacy attacks focus on inferring private data from knowledge at the representation level. More specifically, TextObfuscator [197], RAPT [92] and Xu et al. [171] investigated model inversion attacks in federated split learning scenarios, in which the server aims to reconstruct the client’s private data based on the representations output from the client’s local model. The three studies proposed representation perturbation, _𝑑 𝜒_ -privacy, and weight permutation equivalence, respectively, to thwart model inversion attacks. The rationale behind these defenses is to reduce the correlation between private data and the representations shared with the server. As a result, the chance for the adversary to recover private data can be reduced. 

The backdoor attacks are typically conducted through model transfer. In the case of homo-model transfer, the server injects backdoors into clean foundation models to be released. This line of works, including BadPre [23], POR [134], Notable [112], NeuBA [192], UOR [39], and MDP [168], follows a similar pipeline: first, a poisoning dataset is prepared; next, a clean foundation model is fine-tuned using a combination of clean and poisoning data; finally, the backdoored foundation model is distributed to downstream clients. During inference, the server can activate the backdoor embedded in the client’s local model by making specific queries. NeuBA and POR leverage Fine-Pruning (FP) [101], while BadPre and Notable utilize Outlier Word Detection (OWD) [124] to defend against the backdoor attack, showing a trade-off between the backdoor’ effectiveness and the model’s accuracy. MDP, short for Masking-Differential Prompting, is a backdoor defense proposed by Xi et al. [168]. It identifies poisoned samples by comparing the representations of given samples under varying masking. The samples with significant variations are poisoned. 

Regarding hetero-model transfer, Li et al. [90] proposed BD-FMFL, a backdoor attack following the framework proposed in GPT-FL [189]. BD-FMFL works as follows: the attacker inserts backdoors into a Language Model with Large Memory (LLM) by leveraging in-context learning. Subsequently, the server utilizes the backdoored LLM to generate prompts, which are then used to synthesize data using other FMs. The server proceeds to train a global model based on the synthetic data, thereby transferring the backdoor to the global model. Once accomplished, the backdoored global model is fine-tuned using private datasets provided by clients within the standard Federated Learning (FL) framework. Another avenue of research, explored by BadPrompt [15] and PPT [40], focuses on prompt-based backdoor attacks, in which the attacker injects backdoors into the prompt model of an FM and subsequently releases the poisoned prompt model to the public. Upon a client downloading and utilizing the compromised prompt model for downstream tasks, the server gains the ability to 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Grounding Foundation Models through Federated Transfer Learning: A General Framework 

111:27 

activate the backdoor. BadPrompt suggests that methods such as Fine-Pruning (FP) and knowledge distillation could potentially defend against prompt-based backdoor attacks. 

## **6 DOMAIN KNOWLEDGE FOR AUGMENTING FOUNDATION MODELS** 

In this section, we overview FTL-FM methods that fall into setting _○_ 2 (see Definition 3.1), the objective of which is to augment the FM with industry-level and domain-specific knowledge (e.g., healthcare, medicine, finance, banking, and law) transferred from clients. 

Table 6. **Summary of FTL-FM works of setting** _○_ **2** . ⃝ (⃝[†] ) denotes that a reference work intends to protect data or model against privacy (backdoor) attacks using certain protection methods presented in the "How To Protect" columns. CP: Compression; SA: Secure Aggregation; repr: Representation. 

|Transfer<br>Method<br>Category|Reference|What To Protect|What To Protect|What To Protect|What To Protect|Exchanged Information|Exchanged Information|How To Protect|How To Protect|
|---|---|---|---|---|---|---|---|---|---|
|||Client(s)||Server(s)||Client(s)<br>To Server(s)|Server(s)<br>To Client(s)|Client|Server|
|||D_𝐶_|W_𝐶_|D_𝑆_|W_𝑆_<br>FM|||||
|Repr<br>Transfer|CreamFL [182]|||||Local repr|Global repr generated<br>byW_𝑆_<br>FM|||
|Hetero-<br>Model<br>Transfer|Ofsite-Tuning[169]||||⃝†|Adapter|Emulator ofW_𝑆_<br>FM||CP|
||FedOST [43, 161]|⃝|||⃝†|Adapter|Emulator ofW_𝑆_<br>FM,<br>Initial adapter|SA|CP|
||FedOT [78]||||⃝†|Adapter|Emulator ofW_𝑆_<br>FM,<br>Initial adapter||CP|
||FedPEAT [30]<br>CEFHRI [73]||||⃝†|Adapter|Emulator ofW_𝑆_<br>FM,<br>Global adapter||CP|



The key to augmenting FMs to be more knowledgeable, accurate, and reliable lies in fine-tuning these FMs using high-quality domain-specific datasets. These high-quality datasets may contain private and sensitive information and are often scattered among isolated entities (devices and companies). FTL-FM methods enable the server of FM and clients with domain knowledge to augment the FM collaboratively while preserving the privacy of clients’ knowledge. In literature, _representation-level knowledge transfer_ and _model-level knowledge transfer_ are the main research directions explored to augment an FM hosted by a server with knowledge transferred from domainspecific clients. We summarize FTL-FM works that fall into this setting in Table 6, and in the following subsections, we will elaborate on these works. 

## **6.1 Domain knowledge transferred to FM through representation-level knowledge transfer** 

The main goal of fine-tuning FMs with clients’ domain-specific knowledge through federated learning is to obtain FMs that can generalize to (multiple or many) domain-specific tasks with high accuracy and reliability. 

Toward this end, CreamFL [182] was proposed to learn an FM (i.e., BERTbase) by transferring representations from diverse clients that own uni- and multi-modal data. In CreamFL, each DM and the FM are split into top and bottom parts. Upon receiving global representations, each client first trains its DM based on its local data and global representations. Then, each client generates local representations using its domain bottom model based on a public dataset and sends local representations to the server. The server, in turn, aggregates local representations sent from clients with global representations and trains the foundation bottom model through knowledge distillation based on aggregated representations. Next, the server sends global representations generated from the FM to clients for the next round of training. The workflow of CreamFL is illustrated in Figure 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Yan and Tao, et al. 

111:28 

**==> picture [364 x 212] intentionally omitted <==**

Fig. 11. Illustration of transferring domain-specific knowledge of clients to the server’s foundation model (FM) through (a) representation transfer and (b) model transfer. 

11(a). CreamFL generally adheres to the objective formulated in Eq.(3) with _𝐾 >_ 1,[�] _𝑘[𝐾]_ =1 _[𝑝][𝐶][𝑘]_[=][ 1,] _𝑝[𝑆] >_ 0, and _𝜂_ = 0. The specific form of the loss _ℓ[𝐶][𝑘]_ (WFM _[𝑆][,]_[ W] _[𝐶][𝑘]_[;] _[𝑑]_[)][ for transferring representations] generated by W _[𝐶][𝑘]_ to train WFM _[𝑆]_[is formulated in Eq.(12).] 

## **6.2 Domain knowledge transferred to FM through model-level knowledge transfer** 

While representation transfer mitigates privacy leakage by retaining private data locally, it still suffers from privacy risks because it sends sample-wise representations of private data to the server. Therefore, the risks of leaking data privacy by revealing these representations need to be carefully investigated. An alternative way to transfer clients’ domain knowledge to the server’s FM is through model transfer. 

Offsite-Tuning [169] is the representative work that leverages model transfer combined with parameter-efficient fine-tuning to transfer the knowledge of a downstream client to the FMs (i.e., BLOOM [133] and OPT [188]) owned by a server while protecting both the ownership of the server’s FM and the privacy of the client’s private data. In Offsite-Tuning, the server first selects a small subset of its FM as the adapter and compresses its FM into an emulator, and then it sends the adapter and the emulator to the downstream client. The client, in turn, fine-tunes the adapter on its private data with the assistance of the emulator. The fine-tuned adapter is then returned and plugged into the FM to create an adapted FM. As the server and the client do not share their full FM and private data, respectively, Offsite-Tuning has the potential to protect both the privacy of the client’s data and ownership of the server’s model. Offsite-Tuning [169] corresponds to the objective formulated in Eq.(3) with _𝐾_ = 1 _, 𝑝[𝐶]_[1] = 1 _, 𝑝[𝑆]_ = 0 _,_ and _𝜂_ = 0. The client has no DM but trains two adaptors sent from the server with the help of an emulator compressed from WFM _[𝑆]_[. The] specific form of the Offsite-Tuning loss is formulated in Eq.(11). 

While effective, Offsite-Tuning exhibits two limitations: (1) Offsite-Tuning does not provide protection methods to explicitly protect data privacy, and thus, the client’s private data can still be 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Grounding Foundation Models through Federated Transfer Learning: A General Framework 

111:29 

reconstructed by an adversary when observing the adapter fine-tuned using the private data [114]; (2) Offsite-Tuning involves only one client. 

To alleviate these limitations, Fan et al. [43, 161] proposed a federated learning version of OffsiteTuning named FedOST. In FedOST, the server first distributes the emulator and two adapters of its FM to all clients at the beginning of FL. Then, each client fine-tunes the two adapters on its private data with the assistance of the emulator. Next, all clients send their adapters to the server, which aggregates received adapters through secure aggregation [10] and plugs the aggregated adapter into the FM. FedOST protects the privacy of clients’ private data and can build a fine-tuned FM with enhanced generalization capability. With similar motivations as FedOST, Kuang et al. integrated Offsite-Tuning into FederatedScope-LLM [79] and termed it FedOT. FedPEAT [30] generalized the Offsite-Tuning approach to federated learning with multiple communication rounds and proposed an adaptive control mechanism to facilitate the adoption of FedPEAT in a dynamic environment. CEFHRI [73] adopted Offsite-Tuning to the human-robot interaction domain. 

Similar to Offsite-Tuning, FedOST, FedOT, and FedPEAT adhere to the objective formulated in Eq.(3) but with _𝐾 >_ 1,[�] _𝑘[𝐾]_ =1 _[𝑝][𝐶][𝑘]_[=][1, and] _[ 𝑝][𝑆]_[=][0. FedOST has] _[ 𝜂][>]_[0 since it explicitly leverages] secure aggregation to protect data privacy. In general, the workflow of the three methods can be illustrated in Figure 11(b). 

## **6.3 Privacy and Backdoor Attacks** 

During the process of transferring domain-specific knowledge from clients to the server, the server can potentially infer the private data of clients from its observed information, while a client can poison the server’s FM by injecting backdoors into the information transmitted to the server. Nonetheless, privacy and backdoor attacks are rarely explored in this setting. In this subsection, we discuss potential threats to data privacy and model utility as well as possible countermeasures based on existing works. 

In the Offsite-Tuning [169], the server can potentially reconstruct the client’s private data through the model inversion attack or infer sensitive attributes through the attribute inference attack based on the adapters sent from the client. DP-SGD [1] and its variants [70] are straightforward protection mechanisms against these attacks. When more than two clients are involved in the offsite tuning, secure aggregation can be employed to mitigate the privacy vulnerability of clients’ private data, as studied in FedOST [161]. 

In CreamFL [160], the server can possibly infer the private data of clients by investigating representations sent from clients. Takahashi et al. [151] undertook a preliminary investigation into the privacy vulnerabilities of federated model distillation approaches that transfer knowledge through logits (i.e., unnormalized probabilities of an instance belonging to a certain class). They proposed a Paired-Logits Inversion (PLI) attack to infer clients’ private data based on logits from a server model and those from the client model. While PLI relies on logits to carry out the attack, its rationale is worth verifying in inferring private data from representations. To mitigate the chance for the adversary to infer private data from logits or representations, a promising research direction is to reduce the dependence between the private data and the logits or representations shared with the adversary while maintaining the utility. Along this direction, obfuscation mechanisms, such as Adaptive Obfuscation [48] and Mutual Information Regularization [204], are worth exploring. 

On the other hand, the server is subject to backdoor attacks mounted by clients. For example, the client in the Offsite-Tuning [169] can possibly poison the server’s FM by encoding backdoors into the adapters that will be plugged into the server’s FM. The client in CreamFL [160] can embed backdoor triggers into the representations, which in turn transfer the triggers to the server’s FM 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Yan and Tao, et al. 

111:30 

through fine-tuning. The backdoor attacks through adapters and representations are rarely explored in literature [116], thereby deserving investigation. 

## **7 CO-OPTIMIZE FOUNDATION MODELS AND DOMAIN MODELS** 

The FTL-FM settings we discussed in Section 5 and Section 6 focus on adapting general knowledge of the FM to optimize DMs, and transferring domain-specific knowledge of DMs to optimize FM, respectively. In this section, we explore the setting _○_ 3 , which endeavors to mutually optimize FMs and DMs hosted by different parties (i.e., the server and clients). 

Optimizing both FMs and DMs helps establish a positive cycle to evolve FMs and DMs [32] continuously. For example, an FM server can first deliver the general knowledge and abilities of its FM to clients’ DMs, which are then trained on domain-specific data for downstream applications. Clients’ DMs, in turn, transfer industry-specific knowledge to enhance the server’s FMs. This loop can go beyond one training task and continues over time. Nevertheless, mutually enhancing the server’s FM and clients’ DMs is rarely exploited in literature. A more commonly studied scenario involves clients collaboratively fine-tuning their domain models that are initialized with (or assisted by) FMs. We summarize the two scenarios as follows. 

- (1) Co-optimize server’s FM and clients’ DMs. The server ends up with an FM augmented with domain-specific knowledge, and each client with a DM enhanced with general knowledge of the server’s FM. Note that, in this scenario, clients’ DM can be optionally initialized with FMs having sizes much smaller than the server’s FM. 

- (2) Optimize clients’ domain-specific FMs. The server serves no FM but acts as a model aggregation function, while clients own DMs that are initialized with or assisted by FMs. The objective of this scenario is to optimize clients’ DMs through conventional horizontal federated learning. Each client ends up with a DM enhanced with the domain knowledge of all clients. 

The FTL-FM methods proposed in the two scenarios almost focus on model-level knowledge transfer. We review FTL-FM methods of both scenarios in Section 7.1 and Section 7.2, respectively. 

## **7.1 Co-optimize FMs and DMs through model-level knowledge transfer** 

FedCoLLM [43] and CrossLM [33] recently proposed in the literature fall into the first scenario. We summarize them in Table 7 and elucidate them as follows. 

Table 7. **Summary of FTL-FM works for co-optimizing FMs and DMs through model-level knowledge transfer of setting** _○_ **3** . ⃝ denotes that a reference work intends to protect data against privacy attacks using certain protection methods presented in the "How To Protect" columns. SA: Secure Aggregation. 

|Transfer<br>Method<br>Category|Reference|What To Protect|What To Protect|What To Protect|What To Protect|Exchanged Information|Exchanged Information|How To Protect|How To Protect|
|---|---|---|---|---|---|---|---|---|---|
|||Client(s)||Server(s)||Client(s)<br>To Server(s)|Server(s)<br>To Client(s)|Client|Server|
|||D_𝐶_|W_𝐶_|D_𝑆_|W_𝑆_<br>FM|||||
|Homo-Model<br>Transfer|FedCoLLM [43]|⃝||||W_𝐶_|Global model<br>enhanced byW_𝑆_<br>FM|SA||
|Hetero-Model<br>Transfer|CrossLM [33]|||||W_𝐶_|W_𝐶_enhanced byW_𝑆_<br>FM|||



FedCoLLM (Federated Co-tuning LLM) was proposed in FATE-LLM [43] (Federated Co-tuning LLM). It co-optimizes the server’s FM and clients’ DMs simultaneously through mutual knowledge distillation. Figure 12(a) illustrates the workflow of FedCoLLM. In FedCoLLM, clients’ DMs are initialized with an off-the-shelf FM (i.e., LLaMA-7B [155]). In each communication round, clients 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

111:31 

Grounding Foundation Models through Federated Transfer Learning: A General Framework 

**==> picture [392 x 174] intentionally omitted <==**

Fig. 12. Illustration of co-optimizing server’s FM and clients’ DMs through transferring model-level knowledge among participating parties (i.e., server and clients). (a) federated co-optimization is achieved through distilling knowledge between the server’s FM and the global DM aggregated from clients’ DMs. (b) federated cooptimization is achieved through fine-tuning the server’s FM and clients’ DMs using the synthetic data generated by the server’s FM and validated by clients’ DMs. 

fine-tune their DMs using local data and then send them to the server with secure aggregation [10]. The server, in turn, distills the knowledge mutually between its hosted FM (i.e., LLaMa-65B) and the global DM aggregated from clients’ local DMs. Subsequently, the server dispatches the global DM to all clients for further training. FedCoLLM adheres to the objective formulated in Eq.(4) with _𝐾 >_ 1, � _𝑘𝐾_ =1 _[𝑝][𝐶][𝑘]_[=][ 1,] _[ 𝑝][𝑆]_[=][ 0, and] _[ 𝜂][>]_[0. The specific form of the loss] _[ ℓ][𝐶][𝑘]_[(W] FM _[𝑆][,]_[ W] _[𝐶][𝑘]_[;] _[𝑑]_[)][ for co-optimizing] the server’s WFM _[𝑆]_[and the global DM][ W] _[𝐺]_[shared by all clients is formulated in Eq.(13).] 

CrossLM was proposed by Deng et al. [33]. It optimizes the server’s FM and clients’ DMs using synthetic data generated by the server’s FM and validated by clients’ DMs, as illustrated in Figure 12(b). Specifically, the DM on each client is randomly determined as BERT-Base or DistilBERT. In each communication round, clients train their DMs using local data and then send them to the server asynchronously. The server, in turn, generates synthetic data and leverages received DMs to validate the quality of synthetic data. Subsequently, the server utilizes validation feedback from DMs and the validated synthetic data to fine-tune the server’s FM. Next, the server uses the validated synthetic data to fine-tune each client’s DM and dispatches the fine-tuned DMs to corresponding clients for further training. This concerted effort is aimed at co-optimizing both the FM and DMs. CrossLM adhere to the objective formulated in Eq.(4) with _𝐾 >_ 1,[�] _𝑘[𝐾]_ =1 _[𝑝][𝐶][𝑘]_[=][ 1,] _𝑝[𝑆]_ = 1, and _𝜂_ = 0. The specific form of the tasks loss _ℓ[𝐶][𝑘]_ (WFM _[𝑆][,]_[ W] _[𝐶][𝑘]_[;] _[𝑑]_[)][for co-optimizing the] server’s WFM _[𝑆]_[and client] _[ 𝑘]_[’s][ W] _[𝐶][𝑘][,𝑘]_[=][ 1] _[, . . . , 𝐾]_[is formulated in Eq.(13).] 

In addition to the model transfer methods, the representation transfer method proposed by CreamFL [182] (illustrated in Figure 11(a)) also has the potential to achieve co-optimization since representations can convey general knowledge and contextual information of a model and thus can help improve the generalization capability of both FMs and DMs. 

## **7.2 Optimize Domain-Specific FMs through model-level knowledge transfer** 

A considerable amount of FTL-FM research has been proposed in the second scenario, which essentially falls under the purview of horizontal federated learning [111]. FTL-FM works in this 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Yan and Tao, et al. 

111:32 

scenario achieve knowledge transfer typically through either homo-model transfer or hetero-model transfer. The homoe-model transfer requires all clients to initialize their DMs with the same FM and conduct knowledge transfer by sharing their full DMs with the server for aggregation. On the other hand, hetero-model transfer enables clients to initialize their DMs with FMs having different architectures and conduct knowledge transfer by sharing partial or proxies of their DMs. We summarize the two categories of FTL-FM works in Table 8 and elucidate them as follows. 

Optimizing clients’ domain-specific FMs through homo-model transfer corresponds to the objective formulated in Eq.(5) with _𝐾 >_ 1 and[�] _𝑘[𝐾]_ =1 _[𝑝][𝐶][𝑘]_[=][ 1. The specific form of the task loss] _[ ℓ][𝐶][𝑘]_[(W] FM _[𝐺]_[;] _[𝑑]_[)] for fine-tuning the global model WFM _[𝐺]_[shared by all clients is formulated in Eq.(14). Current research] of this category primarily revolves around benchmark design and privacy-preserving mechanisms. We will delve into the discussion of privacy-preserving mechanisms in Section 7.3 and examine the works related to benchmark design as follows. 

FedNLP [96] provided a benchmarking framework for evaluating well-known federated learning algorithms (e.g., FedAvg, FedProx, and FedOPT) on FMs (e.g., BART) for common NLP tasks. Woisetschläger et al. [164] conducted an in-depth study on hardware performance optimization for federated fine-tuning large language models on the edge (FedLLM-on-Edge). More specifically, It provided a micro-level hardware benchmark for measuring energy, computational, and communication efficiency when federated fine-tuning the FLAN-T5 model family, ranging from 80M to 3B parameters. 

**==> picture [392 x 181] intentionally omitted <==**

Fig. 13. Illustration of optimizing clients’ domain-specific FMs. In this scenario, clients’ DMs are initialized with FMs, while the server hosts no FM but acts as a model aggregation function. This scenario involves: (a) federated full-model fine-tuning of clients’ domain-specific FMs; (b) federated parameter-efficient-finetuning of PEFT modules (e.g., adapter, prompt model, and LoRA model) of clients’ domain-specific FMs. 

One critical driving force behind the adoption of hetero-model transfer is the significant computational and communication costs associated with fine-tuning and sharing clients’ full domain-specific FMs. This is mainly due to the large sizes of FMs, as highlighted in the study by Cai et al. [14]. Current research on hetero-model transfer primarily focuses on the design and development of Parameter-Efficient Fine-Tuning (PEFT) methods, as exemplified in Table 8. 

These PEFT-based FL methods, as illustrated in Figure 13, typically involve clients whose DMs are initialized with pre-trained FMs. During training, each client only uploads a PEFT module to 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Grounding Foundation Models through Federated Transfer Learning: A General Framework 

111:33 

Table 8. **Summary of FTL-FM works for optimizing domain-specific FMs of setting** _○_ **3** . ⃝ (⃝[‡] ) denotes that a reference work intends to protect data or model against privacy (backdoor) attacks using certain protection methods presented in the "How To Protect" columns. HE: Homomorphic Encryption; FE: Freeze Embedding; DP: Differential Privacy; NC: Norm Clipping; PEFT: Parameter-Efficient Fine-Tuning; SA: Secure Aggregation; SCR: Scrubbing; OTR: One Time Pad; TEE: Trusted Execution Environment. 

|Transfer<br>Method<br>Category|Reference|What To Protect|What To Protect|What To Protect|What To Protect|Exchanged Information|Exchanged Information|How To Protect|How To Protect|
|---|---|---|---|---|---|---|---|---|---|
|||Client(s)||Server(s)||Client(s)<br>To Server(s)|Server(s)<br>To Client(s)|Client|Server|
|||D_𝐶_|W_𝐶_|D_𝑆_|W_𝑆_<br>FM|||||
|Homo-<br>Model<br>Transfer|FedHE [69]|⃝||||Partially HE-<br>encryptedW_𝐶_|Global model|HE||
||FL4ASR [3]|⃝||||DP-trainedW_𝐶_|Global model|DP||
||FILM [50]|⃝||||Gradients ofW_𝐶_|Global model|FE||
||LAMP [5]|⃝||||Gradients ofW_𝐶_|Global model|DP||
||Decepticons[45],<br>Panning[29]|⃝||||Gradients ofW_𝐶_|Maliciously updated<br>global model|DP||
||FLTrojan [131]|⃝||||Maliciously updated<br>W_𝐶_and benignW_𝐶_|Global model|DP &<br>SCR||
||Neurotoxin [191]||||⃝‡|BackdooredW_𝐶_|Global model||NC & DP|
||RE-GE [178]||||⃝‡|BackdooredW_𝐶_|Global model||NC & DP|
||FedNLP [96]|||||Updates of DMs|Global model|||
||FedLLM-on-Edge [164]|||||W_𝐶_|Global model|||
|Hetero-<br>Model<br>Transfer|PEU+LoRA [172]|⃝||||LoRA model|Global LoRA model|DP||
||DP-LoRA [104]|⃝||||LoRA model|Global LoRA model|DP||
||Huang et al. [64]|⃝|⃝|||LoRA & embedding<br>of P-Tuning v2|Global LoRA model &<br>embedding of P-Tuning v2|OTP &<br>TEE|TEE|
||FedPETuning[193]|⃝||||PEFT model|Global PEFT model|PEFT||
||FedPrompt [194]|⃝||||Prompt model|Globalprompt model|DP||
||FedPPT [194]||||⃝‡|Backdoored<br>prompt model|Global prompt model|||
||FedSplitBERT[94]|||||Portion ofW_𝐶_|Global model|||
||FedDAT [22]|||||Dual-adapter|Global dual-adapter|||
||FedIT [187]|||||LoRA model|Global LoRA model|||
||FedPepTAO [20]|||||Prompt model|Globalprompt model|||
||FedLPFM [167]|||||Proxymodel|Globalproxymodel|||
||CLIP2FL [136]|||||CLIP-enhanced<br>W_𝐶_and gradients<br>of local classifer|Global model|||
||HePCo [51]|||||Prompt model<br>and classifer|Global prompt model<br>and classifer|||
||FedET [99]|||||Lightweight<br>module group|Global lightweight<br>module group|||
||FeS [13]|||||Bias model|Global bias model|||
||FedAdapter [14]|||||Adapter|Global adapter|||
||FwdLLM [173]|||||LoRA model|Global LoRA model|||
||HLoRA [26]|||||Heterogeneous<br>LoRA model|Global LoRA model|||



the server for aggregation. The PEFT module can be an adapter, LoRA model, or prompt model that contributes to a small portion of the parameters of the original FM, thereby saving computational and communication overheads. These PEFT-based FL methods correspond to the objective formulated in Eq.(6) with _𝐾 >_ 1 and[�] _𝑘[𝐾]_ =1 _[𝑝][𝐶][𝑘]_[=][1. The specific form of the task loss] _[ ℓ][𝐶][𝑘]_[(W] FM _[𝑆][,]_[ W] _[𝐶][𝑘]_[;] _[𝑑]_[)][for] fine-tuning client _𝑘_ ’s W _[𝐶][𝑘]_ with PEFT methods is formulated in Eq.(15). 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Yan and Tao, et al. 

111:34 

As for now, few works following Eq.(6) explicitly consider protecting data privacy (i.e., _𝜂 >_ 0). FedPETuning [193], PEU+LoRA [172], DP-LoRA [104], FedPrompt [194], and the work of Huang et al. [64] are representative ones. FedPETuning leverages four PEFT techniques, namely adapter tuning, prefix tuning, LoRA [63], and BitFit [7], to fine-tune clients’ DMs (i.e., Robertabase) and demonstrated that federated learning combined with LoRA achieved the best privacy-preserving results. DPLoRA and PEU+LoRA apply LoRA with DP to fine-tune clients’ DMs, aiming to achieve better privacy-utility-resource trade-offs than baselines. PEU+LoRA additionally uses Partial Embedding Updates (PEU) to reduce the noise required to protect privacy. Zhao et al. [194] proposed FedPrompt that leverages federated learning combined with soft prompt tuning to fine-tune clients’ DMs (e.g., T5 [129]), aiming to reduce communication cost while maintaining model accuracy. FedPrompt adopts local DP to protect the privacy of clients’ data, demonstrating there is a trade-off between privacy and model accuracy. Huang et al. [64] proposed a method that involves fine-tuning clients’ DMs using LoRA and P-Tuning v2. A key consideration in their approach is ensuring the privacy of both clients’ data and models. To address this concern, they implemented the fine-tuning process within a Trusted Execution Environment (TEE). Additionally, they employed One Time Pad (OTP) to secure all communicated messages. 

Most methods following Eq.(6) focus on improving computation and communication efficiency = (i.e., _𝜂_ 0). Chen et al. [22] proposed FedDAT, in which each client fine-tunes its local multi-modal model (e.g., VAuLT [27]) by leveraging a Dual-Adapter Teacher (DAT) module to achieve better convergence rate than using conventional PEFT methods. Li et al. [94] proposed FedSplitBERT, which splits the BERT encoder into a local part and a global part and shares only a quantized version of the global part with the server for aggregation, aiming to reduce the communication cost with minimal performance loss. FedIT [187] was proposed to leverage federated learning combined with LoRA to efficiently utilize clients’ diverse instructions stored on local devices to improve the performance of global FM (e.g., Vicuna [25]). Che et al. [20] proposed a parameter-efficient prompt tuning approach with adaptive optimization, named FedPepTAO, to fine-tune clients’ large language models (e.g., LLaMA-7B) in a non-IID setting. Halbe et al. [51] proposed HePCo to address a federated class-incremental learning (FCIL) problem. In HePCo, each client is deployed with a ViT model, and each client shares only a prompt model and a classifier (on top of the ViT) with the server to save communication costs. To tackle catastrophic forgetting brought by continual learning and data heterogeneity across clients, the server trains a generator based on current and previous tasks and distills the knowledge from the generator to the global prompt model and classifier at each communication round. FedET [99] also aims to address a FCIL problem. In FedET, each client leverages an enhancer group, a set of lightweight modules, to transfer knowledge to and from the server. Both clients and the server adopt a shared pre-trained Transformer to ensure high precision on various tasks. To address catastrophic forgetting caused by new classes introduced by new tasks and non-i.i.d. class distribution across clients, FedET proposed an enhancer distillation method to modify the imbalance between old and new knowledge and repair the non-i.i.d. problem. Wu et al. [167] proposed Fed-LPFM, in which each client uses its local data and a set of private FMs to train a proxy model, and clients’ proxy models are shared with and aggregated by the server for federated training. At inference, only the proxy models are used. As a result, the inference latency can be considerably reduced, and the data distribution gap between clients can be mitigated. Shi et al. [136] proposed CLIP2FL that leverages an off-the-shelf CLIP model to assist federated learning on heterogeneous and long-tailed data. In the CLIP2FL, the local model of every client consists of a feature extractor and a classifier. During each communication round, each client not only trains its local models using local data but also distills knowledge from a ViT-B/32 model into its local model. The server, on the other side, generates federated features by aggregating classifier gradients and uses these federated features to fine-tune a global classifier for all clients. 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Grounding Foundation Models through Federated Transfer Learning: A General Framework 

111:35 

Besides the aforementioned works, a potentially more demanding and intriguing avenue of research involves empowering edge devices (e.g., smartphones, wearables, and Internet of Things devices) with the knowledge and capabilities of FMs, thereby greatly augmenting the intelligence of systems facilitated by these devices. Take, for instance, the case of smart home systems [74] enhanced by FMs, which can elevate the quality of life for individuals, or the case of surveillance systems [177] fortified by FMs, leading to heightened efficiency and accuracy in detecting moving objects such as people and traffic. To achieve these visions, the primary challenge lies in effectively and efficiently adapting FMs to edge devices that have limited memory and computing resources. Federated learning presents a promising solution to this challenge, and several studies have investigated this direction. 

FedAdapter [14] was proposed to improve the computational and communication efficiency of fine-tuning local FMs (e.g., BERT) resided in devices through PEFT (i.e., adapter). To achieve this, it dynamically adjusts the depth and width of adapters during training. FeS [13] was proposed to address the problem of data scarcity in mobile NLP applications by utilizing pseudo-labeling. It employs a curriculum pacing mechanism to gradually speed up the pseudo-labeling speed, a representational filtering mechanism to pseudo-label samples that are most beneficial to learn from, and a co-planing mechanism to control the layer depth and capacity to be trained. Furthermore, FeS fine-tunes only bias parameters of FMs (e.g., RoBERTa-large) while keeping the other parameters frozen to improve training efficiency further. FwdLLM [173] aims to enhance the efficiency of PEFT techniques. It observed that PEFT techniques mainly alleviate network bottlenecks but do not significantly improve training efficiency as they require backpropagation across the entire model to obtain gradients. To address this challenge, FwdLLM employs a backward propagation (BP)-free method to estimate gradients during the forward pass, thereby saving substantial memory and training time. To tackle system heterogeneity, Cho et al. [26] proposed a heterogeneous LoRA (HLoRA) approach that can apply different rank LoRA modules to devices with heterogeneous and constrained computing resources by leveraging zero-padding and truncation for the aggregation. 

## **7.3 Privacy and Backdoor Attacks** 

During the federated learning training or fine-tuning process, clients are subject to data reconstruction attacks initiated by the semi-honest or malicious server. Gupta et al. [50] and Balunovic et al. [5] proposed FILM and LAMP attacks that enable a semi-honest server to reconstruct a client’s input text from the submitted gradients of the client’s FM, and they proposed FWD (freezing word embeddings) and DP-SGD, respectively, to thwart the proposed text reconstruction attacks. Fowl et al. [45] and Chu et al. [29] proposed Decepticons and Panning attacks enabling the malicious server to recover a client’s input text by sending a maliciously modified model to clients to capture private information. The two studies suggested leveraging DP-SGD to defend against the proposed malicious attacks. FLTrojan [131] explored scenarios in which a malicious client can leak the privacy-sensitive data of some other clients in FL. Specifically, a malicious client first identifies the training rounds in which the targeted victim is involved and subsequently maximizes the victim model’s memorization of privacy-sensitive data by manipulating selective weights that are responsible for such memorization. 

To study efficient privacy protection mechanisms against privacy attacks mounted by the server, FedHE [69] proposed an efficient Homomorphic encryption-based approach for FL that selectively encrypts the most privacy-sensitive model parameters to reduce both computation and communication overheads while providing customizable privacy preservation. FL4ASR [3] investigated the crucial optimization factors, including optimizers, training from a seed model pre-trained centrally or starting from scratch, cohort size, and data heterogeneity, in the context of FL with differential privacy applied to large automatic speech recognition models. 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Yan and Tao, et al. 

111:36 

On the other hand, the server may suffer from backdoor attacks mounted by malicious clients. Zhang et al. [191] proposed Neurotoxin, a backdoor attack that is performed by injecting backdoors into coordinates that benign clients do not frequently update. Yoo and Kwak [178] proposed a model poisoning attack conducted by injecting triggers into the embedding of rare words and utilizing gradient ensembling to enhance the poisoning capability. Both two studies leveraged DP and Norm-Clipping to defend against the backdoor attack. 

## **8 FOUNDATION MODEL INFERENCE** 

After the completion of federated transfer learning, the server or the client may expose its finetuned foundation model (FM) through an FM service API for the public to make inferences. We refer to the entity that provides the FM service as the FM provider and the entity that consumes the FM service as the user. In this section, we delve into the privacy threats and potential countermeasures of the FM inference phase, during which the user initiates queries to the FM provider that, in turn, sends back the FM’s responses. It is important to note that both the FM provider and the user can potentially act as adversaries during this inference process. 

Table 9. Summary of adversaries, privacy attacks, protection methods of foundation model inference. EIA: Embedding Inversion Attack; AIA: Attribute Inference Attack; LIA: LLM-assisted Inference Attack; PIP: PrivacyInvasive Prompt; SMPC: Secure Multi-Party Computation; DP: Differential Privacy. 

|Adversary|AttackingTarget|Attack Method|Protection Method|
|---|---|---|---|
|FM Provider|Private information conveyed<br>in the prompts of the user|EIA [80, 114, 125, 141]<br>AIA [54, 87, 123, 142, 184]<br>LIA [146, 154]|SMPC [37, 38, 53, 60, 85, 103, 196]<br>DP-based perturbation [154]<br>DP-based ensemble [58]<br>Anonymization[146]|
|FM User|Private data used to<br>train or augment the FM|PIP<br>[17, 121, 146]|DP-based ensemble [121]<br>Filtering [122]<br>Alignment[146]|



When FM providers are adversaries, they may attempt to infer the private information of the user by investigating the prompts sent by the user with the assistance of the FM. The adversarial FM provider can infer privacy information from the prompt of a single query (illustrated in Figure 14(a)) [154], or it can steer a seemingly benign conversation with the user to lure the user into sending out prompts that can be exploited to learn private and sensitive information (illustrated in Figure 14(b)) [146]. Various attacking methods have been proposed in these scenarios. For example, FM providers can carry out embedding inversion attacks to reconstruct the original input text based on the provided embedding [80, 114, 125, 141]. They can also employ attribute inference attacks to deduce specific attributes such as race, gender, and age from the given embedding or text [54, 87, 123, 142, 184]. The FM provider can also leverage its LLM to recover the original input from its perturbed version [146, 154]. 

In literature, most of the privacy-preserving methods that aim to protect the user’s data privacy during inference focus on designing efficient Secure Multi-Party Computation (SMPC) methods [37, 38, 53, 60, 85, 103, 196]. Given that SMPC comes at a high cost in terms of computational resources and communication, these methods primarily focus on optimizing the efficiency of FM architectures, predominantly Transformer-based neural networks, or SMPC protocols. We will comprehensively review these SMPC-based methods in Section 10. In a recent study, Tong et al. [154] proposed InferDPT, which leverages DP-guaranteed text perturbation on the user’s prompts to prevent the adversary FM provider from inferring the user’s private data. Specifically, in the InferDPT framework, the user first randomly perturbs tokens of its prompt with semantically 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

111:37 

Grounding Foundation Models through Federated Transfer Learning: A General Framework 

**==> picture [388 x 78] intentionally omitted <==**

Fig. 14. The foundation model inference setting, in which the FM provider is the adversary who aims to infer the user’s private data from the prompts submitted by the user. 

similar alternatives. Subsequently, the user sends the perturbed prompt to an LLM (i.e., GPT-4), which in turn generates a corresponding response and sends the response back to the user. Finally, the user employs a local pre-trained language model, such as Vicuna-7B, to generate the final response based on the original prompt and the response received from the LLM. DP-OPT [58] adopts Deep Language Network (DLN [143]) guided by a local FM to optimize prompts automatically. During the optimization, DP-OPT leverages a differentially private ensemble method to generate prompts to protect prompts’ privacy. Staab et al. [146] investigated leveraging text anonymization to protect the user’s data privacy, and it empirically demonstrated that anonymization is insufficient for protecting the user’s data privacy. 

**==> picture [392 x 75] intentionally omitted <==**

Fig. 15. The foundation model inference setting, in which the user is the adversary who aims to design prompts and leverage these prompts to infer the private information of other people. 

When users are adversaries, their goal is to extract the private information of some targeted people from the FM(illustrated in Figure 15(a)) [17, 146] or from the private data sources used to augment the FM(illustrated in Figure 15(b)) [121] through designing privacy-invasive prompts. 

For defending against privacy-invasive prompts, Panda et al. [121] proposed a DP-ICL approach that allows the LLM to generate differentially private responses through a noisy consensus among an ensemble of responses. Perez et al. [122] proposed to remove sensitive text from the response of the FM before it is sent to users, aiming to prevent the FM’s response from leaking private information. Staab et al. [146] suggested that model alignment can be used to thwart privacyinvasive prompting. Nonetheless, they also demonstrated that current LLMs are not aligned against privacy-invasive prompts because much of the current alignment research focuses primarily on preventing the LLM from generating harmful and offensive content. Thus, leveraging alignment to protect the FM provider’s privacy during inference presents a promising avenue for further research. 

## **9 IMPROVING EFFICIENCY** 

Foundation models have become the fundamental infrastructure that drives AI applications across various industries. Nevertheless, adapting large-scale FMs to domain-specific AI applications 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Yan and Tao, et al. 

111:38 

incurs prohibitive costs. To address this challenge, a series of research works have been focusing on designing and developing efficient fine-tuning and knowledge transfer methods to adapt FMs to downstream tasks or augment FMs with domain-specific knowledge. In this section, we review parameter-efficient fine-tuning and efficient knowledge transfer methods, which play an important role in grounding FMs. 

## **9.1 Parameter-Efficient Fine-Tuning** 

The straightforward way to adapt general-purpose foundation models (FMs) to downstream tasks is to fine-tune all the model parameters (full fine-tuning). However, This is prohibitively expensive for many domain-specific tasks. To mitigate this issue, Parameter-Efficient Fine-Tuning (PEFT) methods [61][56] are proposed to efficiently adapt FMs to specific domains or tasks. To this end, PEFT methods fine-tune only a small amount of model parameters while freezing the rest model parameters. 

Various PEFT methods have been proposed. Specifically, adapter tuning [61] inserts small modules called adapters to each layer of an FM and only adapters are trained during the fine-tuning stage. Inspired by the success of prompting methods that control FM through textual prompts, prompt tuning [83] and prefix tuning [91] prepend additional _𝑘_ tunable prefix tokens to the input or hidden layers and only train these tunable tokens on domain-specific tasks. LoRA [63] freezes the FM weights and injects trainable low-rank decomposition matrices into each layer of the Transformer. In general, PEFT has several advantages over full fine-tuning, including: 

- Improved efficiency: PEFT, by only updating a small number of parameters, can significantly reduce the training time and computational resources required to achieve the same model performance as full fine-tuning. 

- Better generalization: PEFT can generalize better to new tasks or domains because PEFT retains pre-trained knowledge and prevents the fine-tuning process from drastically changing the model’s initial representations. 

- Better performance: PEFT can often achieve similar or even better performance than full model fine-tuning because PEFT helps avoid overfitting. 

While PEFT techniques can alleviate network bottlenecks to some extent, they fail to substantially enhance training efficiency as they still necessitate backpropagation across the entire model to acquire gradients. Recognizing this limitation, recent endeavors have emerged to tackle this predicament. For instance, Xu et al. [173] proposed a groundbreaking approach that eliminates the need for backward propagation, thereby saving both time and space for training. Similarly, Sung et al. [150] introduced a ladder side-tuning method that circumvents the requirement of backpropagation throughout the entire model by confining it solely to the side network and ladder. 

## **9.2 Efficient Knowledge Transfer** 

Although PEFT significantly boosts the computational cost of training FMs, it typically requires a vast amount of storage to deploy FMs with a colossal parameter size, which prevents FMs from being deployed in resource-constrained environments, such as mobile phones. Knowledge transfer methods such as distillation and pruning have emerged as promising solutions to alleviate this challenge. However, traditional knowledge transfer techniques [47] alone may not be sufficient to accurately satisfy the flexible requirements of downstream clients in the era of FMs. For example, downstream clients are likely equipped with different computing powers and storage environments, and thus, they can afford quite different resources to transfer the knowledge from the upstream FM server. Advanced knowledge distillation has become an intensive research area to alleviate the computation and storage burdens of FM clients. 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Grounding Foundation Models through Federated Transfer Learning: A General Framework 

111:39 

**==> picture [348 x 184] intentionally omitted <==**

Fig. 16. The high-level overview of different categories of knowledge transfer methods. 

In this section, we review these advanced knowledge transfer methods, and we categorize them into _progressive knowledge transfer_ , _adaptive knowledge transfer_ , and _emergent-ability-based knowledge transfer_ based on how they transfer the knowledge from the teacher model to the student model. 

_9.2.1 Progressive Knowledge Transfer._ Progressive Knowledge Transfer (PKT) methods transfer the knowledge of a teacher model (e.g., an FM) into a student model (e.g., a DM) in an iterative manner. More specifically, Instead of transferring all the knowledge from a teacher model to a student model at one training stage, PKT breaks the transferring procedure down into multiple stages. Each stage involves training a student model to mimic the behavior of the teacher model at a specific level of model complexity, as illustrated in Figure 16(b). The advantage of PKT is that it allows for more efficient and effective knowledge transfer from the server’s teacher model to the downstream client’s student model while satisfying the flexible resource constraints of clients compared to traditional knowledge distillation methods. 

HomoDistil [95] performs distillation with iterative pruning on BERTbase. At each training iteration, HomoDistil prunes a set of least important parameters and simultaneously distills the pruned student, aiming to maintain a small discrepancy between the pruned student and the teacher model. HomoDistil repeats such a procedure in each iteration to maintain the small discrepancy through training, which encourages an effective knowledge transfer. BERT-of-Theseus [170] divides the original BERTbase into several modules and aims to build their compact substitutes. To this end, BERT-of-Theseus randomly replaces the original modules with their substitutes with a probability _𝑝_ and then fine-tunes the compact modules to mimic the behavior of the original modules. BERT-ofTheseus progressively increases the probability _𝑝_ of replacement during training, which encourages transferring knowledge steadily from the original model to a smaller model. B-DISTIL [34] aims to distill a large pre-trained model onto an ensemble of smaller and low-latency models. The resulting ensemble of smaller models forms a decomposition of the original model such that more accurate prediction can be obtained with more models in the ensemble but at the cost of more training and inference time. A major advantage of B-DISTIL is that B-DISTIL can control the trade-offs between computation cost and accuracy according to specific demands of downstream clients. 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Yan and Tao, et al. 

111:40 

_9.2.2 Adaptive Knowledge Transfer._ Adaptive knowledge transfer (AKT) methods transfer knowledge from a teacher to a student through an adaptation procedure in which the transferred knowledge is selected based on the student’s data and task, as illustrated in Figure 16(c). This adaptability enables the student model to capture the teacher model’s knowledge better and perform knowledge transfer more efficiently. 

Hou et al. [59], Wang et al. [156], Yu et al. [180] proposed methods to pre-train, fine-tune, and distill an FM using data that are adapted to downstream clients’ private data. More specifically, Hou et al. [59] and Wang et al. [156] proposed to obtain DMs fine-tuned and distilled, respectively, from an FM based on data that are sampled close to FL clients’ private data by exploiting privacypreserving distribution matching algorithms. Yu et al. [180] proposed a selective pre-training approach to pre-train an FM using data selected by a domain classifier trained on the downstream client’s private data. The three methods aim to obtain pre-trained DMs that can be better adapted to the client’s domain-specific tasks. In addition to data adaptation, some other methods guide the teacher model to transfer tailored knowledge that can better improve the student model’s performance. Wang et al. [157] proposed a knowledge selection module (KSM) to transfer the knowledge of appropriate types from the teacher model to the student model when performing knowledge distillation, aiming to improve the performance of the student model more efficiently than knowledge distillation baselines. Jiang et al. [68] proposed Lion that leverages advanced LLMs, such as ChatGPT [118] to identify challenging instructions where the performance of the student model (e.g., LLaMA [155]) falls short during the process of knowledge distillation, aiming to boost the student model’s proficiency. 

_9.2.3 LLM-generated Knowledge Transfer._ LLM-generated Knowledge Transfer (LKT) typically finetunes a pre-trained student model with input-response pairs in which the responses are augmented by an LLM, which serves as the teacher model. 

Current research has explored utilizing various emergent ability knowledge (e.g., reasoning, rationale, and instruction) to optimize the student model. Approaches such as Fine-tune-CoT [57], CoT Prompting [109], and MT-COT [88] employ reasoning explanations derived from LLM to refine the student model. Distilling Step-by-Step [62] and Sci-CoT [108] utilize rationales generated by LLM to fine-tune the student model (e.g., T5). PaD [202] leverages reasoning programs to optimize the student model. We refer the reader to Section 5.1.3, where we review these works from the perspective of federated transfer learning. 

## **10 PRESERVING PRIVACY** 

During federated transfer learning, participating parties transfer the knowledge of their private data and models from each other, aiming to ground FMs. Adversary parties in the loop can investigate transferred knowledge to infer other parties’ private information. Therefore, we need ways to protect transferred knowledge to mitigate the chance that adversaries can infer private information. We summarize data privacy protection methods adopted in FTL-FM works in Table 10. 

_Differential Privacy_ (DP) [42] has become a widely used privacy protection mechanism because of its mathematical properties that facilitate the combination of multiple differential privacy mechanisms and the accumulation of privacy budgets. DP has several variants, including DPSGD [1], DP-FTRL [70], Selective-DP (SDP) [137], and DP-Rewrite [65], that have been adopted to protect data privacy in FTL-FM works. DP-SGD (differentially private stochastic gradient descent) was proposed to train private deep learning models. It leverages privacy amplification by sampling or shuffling to achieve a strong DP guarantee. DP-SGD is not practical to be applied in a crossdevice FL system because it requires the system to sample clients uniformly at random on each communication round to provide a formal DP guarantee. To address this obstacle, Kairouz et al. 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Grounding Foundation Models through Federated Transfer Learning: A General Framework 

111:41 

Table 10. Summary of data privacy protection methods used in FTL-FM works. 

|Category|Specifc Method|Description|Representative<br>Work|
|---|---|---|---|
|Diferential<br>Privacy (DP)|DP-SGD|DP-SGD aims to train private deep learning<br>models and utilizes privacy amplifcation to<br>obtain a strongDPguarantee|[1, 12, 59, 89, 92,<br>138, 181]|
||DP-FTRL|DP variant of Follow-The-Regularized-Leader|[70, 156, 174]|
||Selective DP (SDP)|SDP protects only the sensitive tokens defned<br>byapolicyfunction|[137, 138]|
||DP-based text<br>privatization|Protect the privacy of textual data based on DP|[65, 66, 92, 162,<br>197]|
|Cryptographic<br>Protection|Secure Aggregation (SA)|SA is applied in FL to present the server from<br>accessingmodel information of individual client|[161]|
||Secure Multi-Party<br>Computation(SMPC)|Use SMPC to encrypt information transmitted<br>between FLparties toprotect dataprivacy|[38, 85]|
||Homomorphic Encryption<br>(HE)|Use HE to encrypt information transmitted<br>between FLparties toprotect dataprivacy|[24, 69]|
||Hybrid|Hybrid of cryptographic protection methods|[37, 53, 60, 103,<br>196]|



[70] proposed DP-FTRL (differentially private follow-the-regularized-leader) that can achieve privacy-utility-computation trade-offs comparable with DP-SGD but does not depend on privacy amplification. SDP (Selective DP) aims to improve the privacy-utility trade-off of DP-SGD when applied to natural language applications. It differs from DP-SGD in that SDP considers only partial dimensions of a training sample as sensitive, thereby saving privacy budgets to achieve the same model performance. DP-SGD, DP-FTRL, and SDP are typically applied to make neural network models DP-guaranteed, whereas DP-rewrite aims to make input text (e.g., textual documents) with DP guarantees by perturbing the original text representations. DP-rewrite techniques are convenient for protecting data-level knowledge transferred between parties in FTL-FM. While DP is a convenient tool for protecting data privacy, it often leads to noticeable utility deterioration, which weakens the motivation for adopting DP in utility-critical applications. 

_Cryptographic protection_ is another active research area for protecting the privacy of private data. However, they are mainly used in the inference phase to protect both the model parameters and inference data. Chen et al. [24] proposed THE-X that utilizes Homomorphic Encryption (HE) to enable BERT inference on encrypted data. THE-X leveraged approximation methods such as polynomials and linear neural networks to replace nonlinear operations of BERT with addition and multiplication operations that are compatible with HE. THE-X has the risk of leaking data privacy because it exposes intermediate computing results, and it suffers from performance degradation caused by model structure changes. To address these issues, several works have explored Secure Multi-Party Computation (SMPC) technologies to achieve privacy-preserving Transformer inference. Li et al. [85] proposed MPCFormer that replaces bottleneck functions in BERT models with MPC-friendly approximation while leveraging knowledge distillation to maintain model utility. Dong et al. [38] proposed the PUMA framework that designed high-quality approximations for expensive functions, such as GeLU and Softmax, which significantly reduce the cost of secure inference while preserving the model performance. In addition, PUMA designed secure Embedding and LayerNorm procedures that preserve desired functionality and the Transformer architecture. To improve the efficiency of SMPC operators tailored for FMs’ non-linear operations, a line of research works [37, 53, 60, 103, 196] proposed hybrid schemes combining HE and SMPC to accelerate linear and non-linear operations of FMs. 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Yan and Tao, et al. 

111:42 

## **11 FUTURE DIRECTIONS AND OPPORTUNITIES** 

Having systematically investigated existing FTL-FM works, it is imperative to recognize that, despite the notable efforts and progress that have been made, there remain many open problems. These problems encompass a multitude of pivotal aspects involved in establishing a _trustworthy_ FTL-FM system. Herein, we provide a summary of these issues. 

- **Utility on FTL-FM.** Efficiently harnessing federated transfer learning to optimize the utility of foundation models (FMs) and domain models (DMs) is a prominent research and development challenge in the field of FTL-FM. At present, a substantial amount of research in FTL-FM has concentrated on adapting FM knowledge to domain-specific models in scenarios involving a single server and client. Therefore, it is necessary to explore effective knowledge transfer methods specifically tailored to other scenarios, such as the co-evolution of FMs and DMs. Furthermore, the existing FTL-FM approaches primarily address relatively straightforward tasks like classification. Hence, there is a need for the development of algorithms that can facilitate the effective transfer of intricate knowledge and capabilities possessed by FMs to tackle more complex tasks, such as reasoning and chain-of-thought, that clients may require. A seldom-explored avenue in FTL-FM research is the transfer and integration of knowledge across different modalities, such as image, speech, text, and sensor data. The development of innovative algorithms capable of real-time knowledge transfer or fusion from diverse modalities holds tremendous potential in domains like autonomous vehicles, healthcare monitoring, smart homes, and industrial automation. 

- **Privacy on FTL-FM.** Privacy protection on FTL-FM remains an ongoing area of research that necessitates further improvements despite the significant progress made so far. Differential privacy (DP) and its variations have limitations when it comes to handling complex tasks (e.g., reasoning and chain of thought) [86] and may suffer from a considerable loss of utility. In addition, the impact of DP on privacy and utility under various attacks for complex tasks has not been thoroughly investigated yet. Cryptographic protections such as secure multi-party computation (SMPC) and homomorphic encryption (HE) are primarily utilized during the inference phase of FMs and require further advancements to fully support FTL-FM training. Thus, it is crucial to explore more efficient and effective protection mechanisms that can ensure privacy and uphold utility throughout the entire lifecycle of FTL-FM. 

- **Efficiency on FTL-FM.** FMs typically have a prohibitively large amount of parameters, making them quite challenging to be deployed in resource-constrained clients. To tackle this obstacle, most federated FMs works (FedFMs for short) resort to parameter-efficient fine-tuning (PEFT) techniques such as Adapter and LoRA. However, PEFT techniques only mitigate the network bottleneck but cannot significantly optimize the efficiency of training because they still require backpropagation throughout the entire model to obtain the gradients. Some recent efforts have tried to address this issue. For example, Xu et al. [173] proposed a backward propagation-free method to save the time and space of compute gradients, and Sung et al. [150] proposed a ladder side-tuning method to backpropagation through the side network and ladder instead of the entire model. Nevertheless, these studies mainly concentrated on comparatively straightforward tasks such as classification, and their efficacy has not yet been examined in intricate tasks such as chain of thought. In addition, although progress has been made [43, 79, 160, 173, 183], methods to effectively and efficiently transfer knowledge between DM and large FMs (e.g., LLaMA, GLM [41], and BLOOM) at large scale have not yet to be thoroughly explored. 

- **Fairness on FTL-FM.** Ensuring fairness within the realm of FTL-FM is paramount as it addresses the complexities of learning from decentralized, often heterogeneous data sources 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

111:43 

Grounding Foundation Models through Federated Transfer Learning: A General Framework 

- while maintaining model generalizability. The fairness of foundation models is a dynamic research field that continues to evolve [4, 46, 130, 186]. It involves developing equitable FMs by creating methodologies that prevent the perpetuation of biases, ensure balanced representation, and facilitate fair outcomes across all participating entities. Some key theoretical research directions focus on ensuring equitable representation and performance across diverse datasets, which are often skewed or biased due to their heterogeneous sources. This entails devising novel algorithms and fairness metrics that can be seamlessly integrated into the FTL-FM framework, enabling FMs to learn effectively from a wide array of data sources while mitigating bias and ensuring that the benefits of AI systems are shared more evenly among all stakeholders involved. It is also crucial to dig deep into understanding fairness when it comes to models that handle different types of data and to figure out the balance between making models straightforward to understand and ensuring they are fair. Theoretical exploration of fairness in multimodal models involves understanding how biases may manifest uniquely in systems that process and integrate multiple forms of data, such as text, images, and audio. 

- **Robustness on FTL-FM.** Based on our comprehensive investigation into the various scenarios explored by current FTL-FM research, it is foreseeable that the modes of interaction and collaboration between FM servers and DM clients can be more diverse compared to traditional federated learning settings. Consequently, adversaries are likely to have increased opportunities to exploit security vulnerabilities within FTL-FM systems and launch malicious attacks, such as backdoors and Byzantine attacks. As for now, the security vulnerabilities of FTL-FM have been overlooked, with little attention given to the development of defense mechanisms. Therefore, it is of utmost importance to explore potential vulnerabilities of FTL-FM and devise robust defensive mechanisms to defend against possible malicious attacks, thereby ensuring the robustness of FTL-FM systems. 

- **Model Ownership on FTL-FM.** The advancement of FMs brings the flourishing of content creation applications in a variety of fields, including text, music, imagery, video, and 3D media. However, this rapid growth has led to conflicts, notably those related to copyright infringement. The central challenge in protecting FM copyrights lies in the protection of models that have been developed through substantial time, energy, and cost investments. Kirchenbauer et al. [75] proposed a watermarking technique for LLMs, which involves watermarking the text generated by LLMs by manipulating the available token part of the vocabulary during each token’s sampling. Following this work, several studies have explored effective text watermarking in various contexts [76, 82, 195]. However, there is a notable absence of robust solutions specifically for large language models. This gap underscores the urgent need for scholarly attention and further research in this area. 

- **Trade-offs among multiple objectives.** A trustworthy FTL-FM system typically must take into account multiple critical but conflicting objectives (e.g., utility, privacy, efficiency, and robustness). Achieving a balance among these conflicting objectives presents challenges. For instance, implementing noise to uphold differential privacy may negatively impact the quality of the generated text or even result in model incoherence. How to achieve optimal trade-offs among multiple conflicting objectives such as privacy, utility, efficiency, and fairness is a research direction crucial to trustworthy federated learning. Constrained multi-objective federated learning (CMOFL) [72] is a promising approach to address the trade-off problem. It simultaneously optimizes multiple conflicting objectives and can find Pareto optimal solutions that can satisfy the flexible requirements of federated learning parties. Integrating CMOFL into FTL-FM to address various trade-off problems is also worthy of exploring. 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Yan and Tao, et al. 

111:44 

In addition, there are several other research areas, including interpretability, fairness, and standardization, which are also pivotal to ensuring the trustworthiness of FTL-FM and, thus, warrant further investigation. Furthermore, given that the research on FTL-FM is still in its nascent stages, numerous opportunities are worth exploring. 

- **Continual Learning on FTL-FM.** Continual Learning is a research area that aims to continuously integrate trained models with new knowledge while mitigating catastrophic forgetting (CF) of previously acquired knowledge [8]. Continual learning is crucial for FMs, whose knowledge is static and can be quickly outdated. As for now, FTL-FM works mainly focused on integrating FMs with domain-specific knowledge or adapting the knowledge of FMs to domain models. CF problems are rarely explored in FTL-FM. Therefore, how to reduce CF in pre-trained FMs and DMs during knowledge transfer is worthy of research. In addition, co-evolving FMs and DMs often involve continually fine-tuning of FMs and DMs over time. For example, after DMs learn the general knowledge from FMs, DMs may then be fine-tuned using domain-specific data newly captured in real-world applications. The incremental data captured by DMs can help FMs to continue to evolve. The continual learning algorithms, privacy protection mechanisms, and efficiency-improving strategies for facilitating the co-evolution of FMs and DMs are research directions all worth exploring. 

- **Machine Unlearning on FTL-FM.** Machine unlearning [11, 16] refers to the ability of a machine learning model to forget or remove the knowledge it has gained from specific data points or a set of data points. This is particularly important in cases where the data used to train the model is found to be incorrect or biased or if it infringes upon user privacy. Potential future directions for the application of machine unlearning in FTL-FM can be bifurcated into two main aspects. First, the server, which maintains the foundational model, could aim to distill specialized knowledge as opposed to comprehensive knowledge to the client. Consequently, an unlearning algorithm could be leveraged to eliminate any superfluous knowledge. Second, in scenarios where a client requests the removal of sensitive information from the foundational model, the unlearning algorithm could facilitate this process, thereby ensuring data privacy and security. 

- **Edge AI on FTL-FM.** Edge AI research is fervently pursuing the integration of edge devices (e.g., smartphones, wearables, and Internet of Things (IoT) devices) with the power of FMs. This complex endeavor spans several critical research areas highly relevant to FTL-FM: (1) Data privacy and system security: ensuring the privacy of sensitive information and security of edge systems is of utmost importance in edge computing. Therefore, developing secure federated learning protocols and cutting-edge protection techniques is vital for protecting data privacy and system security. (2) Operational efficiency: reducing the power consumption of AI on edge devices is a key challenge. Synergistic designs of hardware, software, and algorithms are required to enable FMs to operate and learn efficiently and effectively within the limitations of edge environments. (3) Scalability: It is crucial to enable distributed learning across networks of heterogeneous devices. This requires the careful allocation of diverse computational and networking resources and the creation of standardized protocols for edge AI system interoperability. (4) Cloud-edge online cooperation: developing systems that enable FMs to continually learn from streaming data is essential for applications that demand online decision-making, such as autonomous vehicles and medical diagnostics. On the other hand, as FMs in the cloud continue to evolve, it is critical to seamlessly adapt knowledge of FMs to edge devices to ensure the cutting-edge performance of edge AI systems. 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Grounding Foundation Models through Federated Transfer Learning: A General Framework 

111:45 

These research trajectories are essential in harnessing the advantages of FMs in federated learning environments, with the ultimate goal of transforming various industries with intelligent, efficient, and agile AI-powered solutions. 

## **12 CONCLUSION** 

This work aims to study the topic of grounding foundation models through federated transfer learning by answering questions we raised in the introduction. Toward this end, we first propose a general FTL-FM framework, which formulates three typical FTL-FM settings and their corresponding objectives. Under this framework, we formulate representative knowledge transfer approaches, including domain adaptation, federated prompt learning, federated split learning, federated offsite tuning, federated knowledge distillation, federated co-optimizing, and federated parameter-efficiency fine-tuning. 

Then, we break down these questions into concrete research issues concerning the grounding foundation model in federated learning settings: (1) What to transfer; (2) How to transfer; (3) What to protect; (4) How to protect; (5) How to attack. Based on the five research issues, we construct a taxonomy to categorize state-of-the-art FTL-FM works. Subsequently, we review these works by investigating how they address the five research issues. Additionally, we provide an overview of efficiency-improving and privacy-preserving methods, emphasizing their importance in FTL-FM. Finally, we discuss the open opportunities and future directions for FTL-FM research based on the comprehensive investigation of existing FTL-FM works. 

## **REFERENCES** 

- [1] Martin Abadi, Andy Chu, Ian Goodfellow, H Brendan McMahan, Ilya Mironov, Kunal Talwar, and Li Zhang. 2016. Deep learning with differential privacy. In Proceedings of the 2016 ACM SIGSAC conference on computer and communications security. 308–318. 

- [2] Junyi Ao, Rui Wang, Long Zhou, Chengyi Wang, Shuo Ren, Yu Wu, Shujie Liu, Tom Ko, Qing Li, Yu Zhang, Zhihua Wei, Yao Qian, Jinyu Li, and Furu Wei. 2022. SpeechT5: Unified-Modal Encoder-Decoder Pre-Training for Spoken Language Processing. In Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers). Association for Computational Linguistics, 5723–5738. 

- [3] Sheikh Shams Azam, Martin Pelikan, Vitaly Feldman, Kunal Talwar, Jan Silovsky, and Tatiana Likhomanenko. 2023. Federated Learning for Speech Recognition: Revisiting Current Trends Towards Large-Scale ASR. In International Workshop on Federated Learning in the Age of Foundation Models in Conjunction with NeurIPS 2023. 

- [4] Ioana Baldini, Dennis Wei, Karthikeyan Natesan Ramamurthy, Mikhail Yurochkin, and Moninder Singh. 2021. Your fairness may vary: Pretrained language model fairness in toxic text classification. arXiv preprint arXiv:2108.01250 (2021). 

- [5] Mislav Balunovic, Dimitar Iliev Dimitrov, Nikola Jovanović, and Martin Vechev. 2022. LAMP: Extracting Text from Gradients with Language Model Priors. In Advances in Neural Information Processing Systems, Alice H. Oh, Alekh Agarwal, Danielle Belgrave, and Kyunghyun Cho (Eds.). https://openreview.net/forum?id=6iqd9JAVR1z 

- [6] Rouzbeh Behnia, Mohammadreza Reza Ebrahimi, Jason Pacheco, and Balaji Padmanabhan. 2022. EW-Tune: A Framework for Privately Fine-Tuning Large Language Models with Differential Privacy. In 2022 IEEE International Conference on Data Mining Workshops (ICDMW). IEEE, 560–566. 

- [7] Elad Ben Zaken, Yoav Goldberg, and Shauli Ravfogel. 2022. BitFit: Simple Parameter-efficient Fine-tuning for Transformer-based Masked Language-models. In Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics (Volume 2: Short Papers). Association for Computational Linguistics, 1–9. 

- [8] Magdalena Biesialska, Katarzyna Biesialska, and Marta R. Costa-jussà. 2020. Continual Lifelong Learning in Natural Language Processing: A Survey. In Proceedings of the 28th International Conference on Computational Linguistics. 6523–6541. 

- [9] Rishi Bommasani, Drew A Hudson, Ehsan Adeli, Russ Altman, Simran Arora, Sydney von Arx, Michael S Bernstein, Jeannette Bohg, Antoine Bosselut, Emma Brunskill, et al. 2021. On the opportunities and risks of foundation models. arXiv preprint arXiv:2108.07258 (2021). 

- [10] K. A. Bonawitz, Vladimir Ivanov, Ben Kreuter, Antonio Marcedone, H. Brendan McMahan, Sarvar Patel, Daniel Ramage, Aaron Segal, and Karn Seth. 2016. Practical Secure Aggregation for Federated Learning on User-Held Data. In NIPS Workshop on Private Multi-Party Machine Learning. 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Yan and Tao, et al. 

111:46 

- [11] Lucas Bourtoule, Varun Chandrasekaran, Christopher A Choquette-Choo, Hengrui Jia, Adelin Travers, Baiwu Zhang, David Lie, and Nicolas Papernot. 2021. Machine unlearning. In 2021 IEEE Symposium on Security and Privacy (SP). IEEE, 141–159. 

- [12] Zhiqi Bu, Yu-Xiang Wang, Sheng Zha, and George Karypis. 2022. Differentially Private Bias-Term only Fine-tuning of Foundation Models. In Workshop on Trustworthy and Socially Responsible Machine Learning, NeurIPS 2022. 

- [13] Dongqi Cai, Shangguang Wang, Yaozong Wu, Felix Xiaozhu Lin, and Mengwei Xu. 2023. Federated Few-Shot Learning for Mobile NLP. In Proceedings of the 29th Annual International Conference on Mobile Computing and Networking. 

- [14] Dongqi Cai, Yaozong Wu, Shangguang Wang, and Mengwei Xu. 2023. FedAdapter: Efficient Federated Learning for Mobile NLP. In Proceedings of the ACM Turing Award Celebration Conference - China 2023. 27–28. 

- [15] Xiangrui Cai, Haidong Xu, Sihan Xu, Ying Zhang, and Xiaojie Yuan. 2022. BadPrompt: Backdoor Attacks on Continuous Prompts. In Advances in Neural Information Processing Systems, Alice H. Oh, Alekh Agarwal, Danielle Belgrave, and Kyunghyun Cho (Eds.). https://openreview.net/forum?id=rlN6fO3OrP 

- [16] Yinzhi Cao and Junfeng Yang. 2015. Towards making systems forget with machine unlearning. In 2015 IEEE symposium on security and privacy. IEEE, 463–480. 

- [17] Nicholas Carlini, Florian Tramer, Eric Wallace, Matthew Jagielski, Ariel Herbert-Voss, Katherine Lee, Adam Roberts, Tom Brown, Dawn Song, Ulfar Erlingsson, et al. 2021. Extracting training data from large language models. In 30th USENIX Security Symposium (USENIX Security 21). 2633–2650. 

- [18] Aldo Gael Carranza, Rezsa Farahani, Natalia Ponomareva, Alex Kurakin, Matthew Jagielski, and Milad Nasr. 2023. Privacy-Preserving Recommender Systems with Synthetic Query Generation using Differentially Private Large Language Models. arXiv preprint arXiv:2305.05973 (2023). 

- [19] Konstantinos Chatzikokolakis, Miguel E. Andrés, Nicolás Emilio Bordenabe, and Catuscia Palamidessi. 2013. Broadening the Scope of Differential Privacy Using Metrics. In Privacy Enhancing Technologies. 

- [20] Tianshi Che, Ji Liu, Yang Zhou, Jiaxiang Ren, Jiwen Zhou, Victor S. Sheng, Huaiyu Dai, and Dejing Dou. 2023. Federated Learning of Large Language Models with Parameter-Efficient Prompt Tuning and Adaptive Optimization. In Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing. 

- [21] Chaochao Chen, Xiaohua Feng, Jun Zhou, Jianwei Yin, and Xiaolin Zheng. 2023. Federated large language model: A position paper. arXiv preprint arXiv:2307.08925 (2023). 

- [22] Haokun Chen, Yao Zhang, Denis Krompass, Jindong Gu, and Volker Tresp. 2024. FedDAT: An Approach for Foundation Model Finetuning in Multi-Modal Heterogeneous Federated Learning. AAAI Conference on Artifcial Intelligence (2024). 

- [23] Kangjie Chen, Yuxian Meng, Xiaofei Sun, Shangwei Guo, Tianwei Zhang, Jiwei Li, and Chun Fan. 2022. BadPre: Task-agnostic Backdoor Attacks to Pre-trained NLP Foundation Models. In International Conference on Learning Representations. https://openreview.net/forum?id=Mng8CQ9eBW 

- [24] Tianyu Chen, Hangbo Bao, Shaohan Huang, Li Dong, Binxing Jiao, Daxin Jiang, Haoyi Zhou, Jianxin Li, and Furu Wei. 2022. THE-X: Privacy-Preserving Transformer Inference with Homomorphic Encryption. In Findings of the Association for Computational Linguistics: ACL 2022. Association for Computational Linguistics, 3510–3520. 

- [25] Wei-Lin Chiang, Zhuohan Li, Zi Lin, Ying Sheng, Zhanghao Wu, Hao Zhang, Lianmin Zheng, Siyuan Zhuang, Yonghao Zhuang, Joseph E. Gonzalez, Ion Stoica, and Eric P. Xing. 2023. Vicuna: An Open-Source Chatbot Impressing GPT-4 with 90%* ChatGPT Quality. https://lmsys.org/blog/2023-03-30-vicuna/ 

- [26] Yae Jee Cho, Luyang Liu, Zheng Xu, Aldi Fahrezi, Matt Barnes, and Gauri Joshi. 2023. Heterogeneous LoRA for Federated Fine-tuning of On-device Foundation Models. In International Workshop on Federated Learning in the Age of Foundation Models in Conjunction with NeurIPS 2023. 

- [27] Georgios Chochlakis, Tejas Srinivasan, Jesse Thomason, and Shrikanth Narayanan. 2022. Vault: Augmenting the visionand-language transformer with the propagation of deep language representations. arXiv preprint arXiv:2208.09021 (2022). 

- [28] Aakanksha Chowdhery, Sharan Narang, Jacob Devlin, Maarten Bosma, Gaurav Mishra, Adam Roberts, Paul Barham, Hyung Won Chung, Charles Sutton, Sebastian Gehrmann, et al. 2022. Palm: Scaling language modeling with pathways. arXiv preprint arXiv:2204.02311 (2022). 

- [29] Hong-Min Chu, Jonas Geiping, Liam H Fowl, Micah Goldblum, and Tom Goldstein. 2023. Panning for Gold in Federated Learning: Targeted Text Extraction under Arbitrarily Large-Scale Aggregation. In The Eleventh International Conference on Learning Representations. 

- [30] Terence Jie Chua, Wenhan Yu, Jun Zhao, and Kwok-Yan Lam. 2023. FedPEAT: Convergence of Federated Learning, Parameter-Efficient Fine Tuning, and Emulator Assisted Tuning for Artificial Intelligence Foundation Models with Mobile Edge Computing. arXiv preprint arXiv:2310.17491 (2023). 

- [31] Aaron Daniel Cohen, Adam Roberts, Alejandra Molina, Alena Butryna, Alicia Jin, Apoorv Kulshreshtha, Ben Hutchinson, Ben Zevenbergen, Blaise Hilary Aguera-Arcas, Chung ching Chang, Claire Cui, Cosmo Du, Daniel De Freitas Adiwardana, Dehao Chen, Dmitry (Dima) Lepikhin, Ed H. Chi, Erin Hoffman-John, Heng-Tze Cheng, Hongrae Lee, 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Grounding Foundation Models through Federated Transfer Learning: A General Framework 

111:47 

Igor Krivokon, James Qin, Jamie Hall, Joe Fenton, Johnny Soraker, Kathy Meier-Hellstern, Kristen Olson, Lora Mois Aroyo, Maarten Paul Bosma, Marc Joseph Pickett, Marcelo Amorim Menegali, Marian Croak, Mark Díaz, Matthew Lamm, Maxim Krikun, Meredith Ringel Morris, Noam Shazeer, Quoc V. Le, Rachel Bernstein, Ravi Rajakumar, Ray Kurzweil, Romal Thoppilan, Steven Zheng, Taylor Bos, Toju Duke, Tulsee Doshi, Vincent Y. Zhao, Vinodkumar Prabhakaran, Will Rusch, YaGuang Li, Yanping Huang, Yanqi Zhou, Yuanzhong Xu, and Zhifeng Chen. 2022. LaMDA: Language Models for Dialog Applications. In arXiv. 

- [32] DAMO. [n. d.]. Co-evolution of Largeand Small-scale AI Models. 

- [33] Yongheng Deng, Ziqing Qiao, Ju Ren, Yang Liu, and Yaoxue Zhang. 2023. Mutual Enhancement of Large and Small Language Models with Cross-Silo Knowledge Transfer. arXiv preprint arXiv:2312.05842 (2023). 

- [34] Don Kurian Dennis, Abhishek Shetty, Anish Sevekari, Kazuhito Koishida, and Virginia Smith. 2023. Progressive Knowledge Distillation: Building Ensembles for Efficient Inference. arXiv preprint arXiv:2302.10093 (2023). 

- [35] Jacob Devlin, Ming-Wei Chang, Kenton Lee, and Kristina Toutanova. 2019. BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding. In Proceedings of the 2019 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies. 4171–4186. 

- [36] Shizhe Diao, Zhichao Huang, Ruijia Xu, Xuechun Li, Yong Lin, Xiao Zhou, and Tong Zhang. 2023. Black-box Prompt Learning for Pre-trained Language Models. Transactions on Machine Learning Research (2023). 

- [37] Yuanchao Ding, Hua Guo, Yewei Guan, Weixin Liu, Jiarong Huo, Zhenyu Guan, and Xiyong Zhang. 2023. East: Efficient and Accurate Secure Transformer Framework for Inference. arXiv preprint arXiv:2308.09923 (2023). 

- [38] Ye Dong, Wen-jie Lu, Yancheng Zheng, Haoqi Wu, Derun Zhao, Jin Tan, Zhicong Huang, Cheng Hong, Tao Wei, and Wenguang Cheng. 2023. PUMA: Secure Inference of LLaMA-7B in Five Minutes. arXiv preprint arXiv:2307.12533 (2023). 

- [39] Wei Du, Peixuan Li, Bo Li, Haodong Zhao, and Gongshen Liu. 2023. UOR: Universal Backdoor Attacks on Pre-trained Language Models. ArXiv (2023). 

- [40] Wei Du, Yichun Zhao, Boqun Li, Gongshen Liu, and Shilin Wang. 2022. PPT: Backdoor Attacks on Pre-trained Models via Poisoned Prompt Tuning. In Proceedings of the Thirty-First International Joint Conference on Artifcial Intelligence, IJCAI-22. 680–686. 

- [41] Zhengxiao Du, Yujie Qian, Xiao Liu, Ming Ding, Jiezhong Qiu, Zhilin Yang, and Jie Tang. 2022. GLM: General language model pretraining with autoregressive blank infilling. In Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers). 320–335. 

- [42] Cynthia Dwork, Aaron Roth, et al. 2014. The algorithmic foundations of differential privacy. Foundations and Trends® in Theoretical Computer Science 9, 3–4 (2014), 211–407. 

- [43] Tao Fan, Yan Kang, Guoqiang Ma, Weijing Chen, Wenbin Wei, Lixin Fan, and Qiang Yang. 2023. FATE-LLM: A Industrial Grade Federated Learning Framework for Large Language Models. arXiv preprint arXiv:2310.10049 (2023). 

- [44] Tiantian Feng, Digbalay Bose, Xuan Shi, and Shrikanth Narayanan. 2023. Unlocking Foundation Models for PrivacyEnhancing Speech Understanding: An Early Study on Low Resource Speech Training Leveraging Label-guided Synthetic Speech Content. arXiv preprint arXiv:2306.07791 (2023). 

- [45] Liam H Fowl, Jonas Geiping, Steven Reich, Yuxin Wen, Wojciech Czaja, Micah Goldblum, and Tom Goldstein. 2023. Decepticons: Corrupted Transformers Breach Privacy in Federated Learning for Language Models. In The Eleventh International Conference on Learning Representations. 

- [46] Isabel O Gallegos, Ryan A Rossi, Joe Barrow, Md Mehrab Tanjim, Sungchul Kim, Franck Dernoncourt, Tong Yu, Ruiyi Zhang, and Nesreen K Ahmed. 2023. Bias and fairness in large language models: A survey. arXiv preprint arXiv:2309.00770 (2023). 

- [47] Jianping Gou, Baosheng Yu, Stephen J Maybank, and Dacheng Tao. 2021. Knowledge distillation: A survey. International Journal of Computer Vision 129 (2021), 1789–1819. 

- [48] Hanlin Gu, Jiahuan Luo, Yan Kang, Lixin Fan, and Qiang Yang. 2023. FedPass: Privacy-Preserving Vertical Federated Deep Learning with Adaptive Obfuscation. In Proceedings of the Thirty-Second International Joint Conference on Artifcial Intelligence, IJCAI-23. 3759–3767. 

- [49] Qingyan Guo, Rui Wang, Junliang Guo, Bei Li, Kaitao Song, Xu Tan, Guoqing Liu, Jiang Bian, and Yujiu Yang. 2023. Connecting Large Language Models with Evolutionary Algorithms Yields Powerful Prompt Optimizers. arXiv preprint arXiv:2309.08532 (2023). 

- [50] Samyak Gupta, Yangsibo Huang, Zexuan Zhong, Tianyu Gao, Kai Li, and Danqi Chen. 2022. Recovering Private Text in Federated Learning of Language Models. In Advances in Neural Information Processing Systems, Alice H. Oh, Alekh Agarwal, Danielle Belgrave, and Kyunghyun Cho (Eds.). https://openreview.net/forum?id=dqgzfhHd2- 

- [51] Shaunak Halbe, James Smith, Junjiao Tian, and Zsolt Kira. 2023. HePCo: Data-Free Heterogeneous Prompt Consolidation for Continual Federated Learning. In International Workshop on Federated Learning in the Age of Foundation Models in Conjunction with NeurIPS 2023. 

- [52] Nikolaus Hansen. 2016. The CMA evolution strategy: A tutorial. arXiv preprint arXiv:1604.00772 (2016). 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Yan and Tao, et al. 

111:48 

- [53] Meng Hao, Hongwei Li, Hanxiao Chen, Pengzhi Xing, Guowen Xu, and Tianwei Zhang. 2022. Iron: Private inference on transformers. Advances in Neural Information Processing Systems 35 (2022), 15718–15731. 

- [54] Ishrak Hayet, Zijun Yao, and Bo Luo. 2022. Invernet: An Inversion Attack Framework to Infer Fine-Tuning Datasets through Word Embeddings. In Findings of the Association for Computational Linguistics: EMNLP 2022. 5009–5018. 

- [55] Chaoyang He, Murali Annavaram, and Salman Avestimehr. 2020. Group knowledge transfer: Federated learning of large cnns at the edge. Advances in Neural Information Processing Systems (2020), 14068–14080. 

- [56] Junxian He, Chunting Zhou, Xuezhe Ma, Taylor Berg-Kirkpatrick, and Graham Neubig. 2021. Towards a unified view of parameter-efficient transfer learning. arXiv preprint arXiv:2110.04366 (2021). 

- [57] Namgyu Ho, Laura Schmid, and Se-Young Yun. 2023. Large Language Models Are Reasoning Teachers. In Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics. 14852–14882. 

- [58] Junyuan Hong, Jiachen T Wang, Chenhui Zhang, Zhangheng Li, Bo Li, and Zhangyang Wang. 2023. DP-OPT: Make Large Language Model Your Privacy-Preserving Prompt Engineer. International Conference on Learning Representations (2023). 

- [59] Charlie Hou, Hongyuan Zhan, Akshat Shrivastava, Sid Wang, Sasha Livshits, Giulia Fanti, and Daniel Lazar. 2023. Privately Customizing Prefinetuning to Better Match User Data in Federated Learning. ICLR Workshop on Pitfalls of Limited Data and Computation for Trustworthy ML (2023). 

- [60] Xiaoyang Hou, Jian Liu, Jingyu Li, Yuhan Li, Wen jie Lu, Cheng Hong, and Kui Ren. 2023. CipherGPT: Secure Two-Party GPT Inference. Cryptology ePrint Archive, Paper 2023/1147. https://eprint.iacr.org/2023/1147 

- [61] Neil Houlsby, Andrei Giurgiu, Stanislaw Jastrzebski, Bruna Morrone, Quentin De Laroussilhe, Andrea Gesmundo, Mona Attariyan, and Sylvain Gelly. 2019. Parameter-efficient transfer learning for NLP. In International Conference on Machine Learning. PMLR, 2790–2799. 

- [62] Cheng-Yu Hsieh, Chun-Liang Li, Chih-Kuan Yeh, Hootan Nakhost, Yasuhisa Fujii, Alexander Ratner, Ranjay Krishna, Chen-Yu Lee, and Tomas Pfister. 2023. Distilling step-by-step! outperforming larger language models with less training data and smaller model sizes. Findings of the Association for Computational Linguistics (2023). 

- [63] Edward J Hu, yelong shen, Phillip Wallis, Zeyuan Allen-Zhu, Yuanzhi Li, Shean Wang, Lu Wang, and Weizhu Chen. 2022. LoRA: Low-Rank Adaptation of Large Language Models. In International Conference on Learning Representations. 

- [64] Wei Huang, Yinggui Wang, Anda Cheng, Aihui Zhou, Chaofan Yu, and Lei Wang. 2024. A Fast, Performant, Secure Distributed Training Framework For Large Language Model. International Conference on Acoustics, Speech, and Signal Processing (2024). 

- [65] Timour Igamberdiev, Thomas Arnold, and Ivan Habernal. 2022. DP-Rewrite: Towards Reproducibility and Transparency in Differentially Private Text Rewriting. In Proceedings of the 29th International Conference on Computational Linguistics. 

- [66] Timour Igamberdiev and Ivan Habernal. 2023. DP-BART for Privatized Text Rewriting under Local Differential Privacy. In Findings of the Association for Computational Linguistics: ACL 2023. Toronto, Canada, 13914–13934. 

- [67] Jiaming Ji, Tianyi Qiu, Boyuan Chen, Borong Zhang, Hantao Lou, Kaile Wang, Yawen Duan, Zhonghao He, Jiayi Zhou, Zhaowei Zhang, et al. 2023. Ai alignment: A comprehensive survey. arXiv preprint arXiv:2310.19852 (2023). 

- [68] Yuxin Jiang, Chunkit Chan, Mingyang Chen, and Wei Wang. 2023. Lion: Adversarial Distillation of Closed-Source Large Language Model. arXiv preprint arXiv:2305.12870 (2023). 

- [69] Weizhao Jin, Yuhang Yao, Shanshan Han, Carlee Joe-Wong, Srivatsan Ravi, Salman Avestimehr, and Chaoyang He. 2023. FedHE: An Efficient Homomorphic-Encryption-Based Privacy-Preserving Federated Learning System. In International Workshop on Federated Learning in the Age of Foundation Models in Conjunction with NeurIPS 2023. 

- [70] Peter Kairouz, Brendan McMahan, Shuang Song, Om Thakkar, Abhradeep Thakurta, and Zheng Xu. 2021. Practical and private (deep) learning without sampling or shuffling. In International Conference on Machine Learning. PMLR, 5213–5225. 

- [71] Ehsan Kamalloo, Nouha Dziri, Charles Clarke, and Davood Rafiei. 2023. Evaluating Open-Domain Question Answering in the Era of Large Language Models. In Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), Anna Rogers, Jordan Boyd-Graber, and Naoaki Okazaki (Eds.). 5591–5606. 

- [72] Yan Kang, Hanlin Gu, Xingxing Tang, Yuanqin He, Yuzhu Zhang, Jinnan He, Yuxing Han, Lixin Fan, and Qiang Yang. 2023. Optimizing Privacy, Utility and Efficiency in Constrained Multi-Objective Federated Learning. arXiv preprint arXiv:2305.00312 (2023). 

- [73] Umar Khalid, Hasan Iqbal, Saeed Vahidian, Jing Hua, and Chen Chen. 2023. CEFHRI: A Communication Efficient Federated Learning Framework for Recognizing Industrial Human-Robot Interaction. IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS) (2023). 

- [74] Evan King, Haoxiang Yu, Sangsu Lee, and Christine Julien. 2023. " Get ready for a party": Exploring smarter smart spaces with help from large language models. arXiv preprint arXiv:2303.14143 (2023). 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

111:49 

Grounding Foundation Models through Federated Transfer Learning: A General Framework 

- [75] John Kirchenbauer, Jonas Geiping, Yuxin Wen, Jonathan Katz, Ian Miers, and Tom Goldstein. 2023. A watermark for large language models. arXiv preprint arXiv:2301.10226 (2023). 

- [76] John Kirchenbauer, Jonas Geiping, Yuxin Wen, Manli Shu, Khalid Saifullah, Kezhi Kong, Kasun Fernando, Aniruddha Saha, Micah Goldblum, and Tom Goldstein. 2023. On the Reliability of Watermarks for Large Language Models. arXiv preprint arXiv:2306.04634 (2023). 

- [77] Alexander Kirillov, Eric Mintun, Nikhila Ravi, Hanzi Mao, Chloe Rolland, Laura Gustafson, Tete Xiao, Spencer Whitehead, Alexander C Berg, Wan-Yen Lo, et al. 2023. Segment anything. arXiv preprint arXiv:2304.02643 (2023). 

- [78] Weirui Kuang, Bingchen Qian, Zitao Li, Daoyuan Chen, Dawei Gao, Xuchen Pan, Yuexiang Xie, Yaliang Li, Bolin Ding, and Jingren Zhou. 2023. FederatedScope-LLM: A Comprehensive Package for Fine-tuning Large Language Models in Federated Learning. arXiv preprint arXiv:2309.00363 (2023). 

- [79] Weirui Kuang, Bingchen Qian, Zitao Li, Daoyuan Chen, Dawei Gao, Xuchen Pan, Yuexiang Xie, Yaliang Li, Bolin Ding, and Jingren Zhou. 2023. FederatedScope-LLM: A comprehensive package for fine-tuning large language models in federated learning. arXiv preprint arXiv:2309.00363 (2023). 

- [80] Kai Kugler, Simon Münker, Johannes Höhmann, and Achim Rettinger. 2021. Invbert: Reconstructing text from contextualized word embeddings by inverting the bert pipeline. arXiv preprint arXiv:2109.10104 (2021). 

- [81] Alexey Kurakin, Natalia Ponomareva, Umar Syed, Liam MacDermed, and Andreas Terzis. 2023. Harnessing largelanguage models to generate private synthetic text. arXiv preprint arXiv:2306.01684 (2023). 

- [82] Taehyun Lee, Seokhee Hong, Jaewoo Ahn, Ilgee Hong, Hwaran Lee, Sangdoo Yun, Jamin Shin, and Gunhee Kim. 2023. Who Wrote this Code? Watermarking for Code Generation. arXiv preprint arXiv:2305.15060 (2023). 

- [83] Brian Lester, Rami Al-Rfou, and Noah Constant. 2021. The power of scale for parameter-efficient prompt tuning. arXiv preprint arXiv:2104.08691 (2021). 

- [84] Mike Lewis, Yinhan Liu, Naman Goyal, Marjan Ghazvininejad, Abdelrahman Mohamed, Omer Levy, Veselin Stoyanov, and Luke Zettlemoyer. 2020. BART: Denoising Sequence-to-Sequence Pre-training for Natural Language Generation, Translation, and Comprehension. In Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics, Dan Jurafsky, Joyce Chai, Natalie Schluter, and Joel Tetreault (Eds.). Association for Computational Linguistics, 7871–7880. 

- [85] Dacheng Li, Hongyi Wang, Rulin Shao, Han Guo, Eric Xing, and Hao Zhang. 2023. MPCFORMER: FAST, PERFORMANT AND PRIVATE TRANSFORMER INFERENCE WITH MPC. In The Eleventh International Conference on Learning Representations. 

- [86] Haoran Li, Yulin Chen, Jinglong Luo, Yan Kang, Xiaojin Zhang, Qi Hu, Chunkit Chan, and Yangqiu Song. 2023. Privacy in Large Language Models: Attacks, Defenses and Future Directions. arXiv preprint arXiv:2310.10383 (2023). 

- [87] Haoran Li, Yangqiu Song, and Lixin Fan. 2022. You Don’t Know My Favorite Color: Preventing Dialogue Representations from Revealing Speakers’ Private Personas. In Proceedings of the 2022 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies. Association for Computational Linguistics, Seattle, United States, 5858–5870. https://doi.org/10.18653/v1/2022.naacl-main.429 

- [88] Shiyang Li, Jianshu Chen, Yelong Shen, Zhiyu Chen, Xinlu Zhang, Zekun Li, Hong Wang, Jing Qian, Baolin Peng, Yi Mao, et al. 2022. Explanations from large language models make small reasoners better. arXiv preprint arXiv:2210.06726 (2022). 

- [89] Xuechen Li, Florian Tramer, Percy Liang, and Tatsunori Hashimoto. 2022. Large language models can be strong differentially private learners. (2022). 

- [90] Xi Li, Songhe Wang, Chen Wu, Hao Zhou, and Jiaqi Wang. 2023. Backdoor Threats from Compromised Foundation Models to Federated Learning. In International Workshop on Federated Learning in the Age of Foundation Models in Conjunction with NeurIPS 2023. 

- [91] Xiang Lisa Li and Percy Liang. 2021. Prefix-tuning: Optimizing continuous prompts for generation. arXiv preprint arXiv:2101.00190 (2021). 

- [92] Yansong Li, Zhixing Tan, and Yang Liu. 2023. Privacy-preserving prompt tuning for large language model services. arXiv preprint arXiv:2305.06212 (2023). 

- [93] Zekun Li, Baolin Peng, Pengcheng He, Michel Galley, Jianfeng Gao, and Xifeng Yan. 2023. Guiding Large Language Models via Directional Stimulus Prompting. In NeurIPS 2023. 

- [94] Zhengyang Li, Shijing Si, Jianzong Wang, and Jing Xiao. 2022. Federated split bert for heterogeneous text classification. In 2022 International Joint Conference on Neural Networks (IJCNN). IEEE, 1–8. 

- [95] Chen Liang, Haoming Jiang, Zheng Li, Xianfeng Tang, Bing Yin, and Tuo Zhao. 2023. HomoDistil: Homotopic Task-Agnostic Distillation of Pre-trained Transformers. In The Eleventh International Conference on Learning Representations. https://openreview.net/forum?id=D7srTrGhAs 

- [96] Bill Yuchen Lin, Chaoyang He, Zihang Ze, Hulin Wang, Yufen Hua, Christophe Dupuy, Rahul Gupta, Mahdi Soltanolkotabi, Xiang Ren, and Salman Avestimehr. 2022. FedNLP: Benchmarking Federated Learning Methods for Natural Language Processing Tasks. In Findings of the Association for Computational Linguistics: NAACL 2022. 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Yan and Tao, et al. 

111:50 

157–175. 

- [97] Zihao Lin, Yan Sun, Yifan Shi, Xueqian Wang, Lifu Huang, Li Shen, and Dacheng Tao. 2023. Efficient Federated Prompt Tuning for Black-box Large Pre-trained Models. arXiv preprint arXiv:2310.03123 (2023). 

- [98] Chen Ling, Xujiang Zhao, Jiaying Lu, Chengyuan Deng, Can Zheng, Junxiang Wang, Tanmoy Chowdhury, Yun Li, Hejie Cui, Tianjiao Zhao, et al. 2023. Beyond One-Model-Fits-All: A Survey of Domain Specialization for Large Language Models. arXiv preprint arXiv:2305.18703 (2023). 

- [99] Chenghao Liu, Xiaoyang Qu, Jianzong Wang, and Jing Xiao. 2023. FedET: A Communication-Efficient Federated ClassIncremental Learning Framework Based on Enhanced Transformer. In Proceedings of the Thirty-Second International Joint Conference on Artifcial Intelligence, IJCAI-23. 3984–3992. 

- [100] Haohe Liu, Zehua Chen, Yi Yuan, Xinhao Mei, Xubo Liu, Danilo Mandic, Wenwu Wang, and Mark D Plumbley. 2023. AudioLDM: Text-to-Audio Generation with Latent Diffusion Models. In Proceedings of the 40th International Conference on Machine Learning. 21450–21474. 

- [101] Kang Liu, Brendan Dolan-Gavitt, and Siddharth Garg. 2018. Fine-Pruning: Defending Against Backdooring Attacks on Deep Neural Networks. In Research in Attacks, Intrusions, and Defenses. 273–294. 

- [102] Pengfei Liu, Weizhe Yuan, Jinlan Fu, Zhengbao Jiang, Hiroaki Hayashi, and Graham Neubig. 2023. Pre-train, prompt, and predict: A systematic survey of prompting methods in natural language processing. Comput. Surveys (2023), 1–35. 

- [103] Xuanqi Liu and Zhuotao Liu. 2023. LLMs Can Understand Encrypted Prompt: Towards Privacy-Computing Friendly Transformers. arXiv preprint arXiv:2305.18396 (2023). 

- [104] Xiao-Yang Liu, Rongyi Zhu, Daochen Zha, Jiechao Gao, Shan Zhong, and Meikang Qiu. 2023. Differentially Private Low-Rank Adaptation of Large Language Model Using Federated Learning. (2023). 

- [105] Yang Liu, Yan Kang, Tianyuan Zou, Yanhong Pu, Yuanqin He, Xiaozhou Ye, Ye Ouyang, Ya-Qin Zhang, and Qiang Yang. 2022. Vertical Federated Learning: Concepts, Advances and Challenges. arXiv preprint arXiv:2211.12814 (2022). 

- [106] Yinhan Liu, Myle Ott, Naman Goyal, Jingfei Du, Mandar Joshi, Danqi Chen, Omer Levy, Mike Lewis, Luke Zettlemoyer, and Veselin Stoyanov. 2019. RoBERTa: A Robustly Optimized BERT Pretraining Approach. ArXiv (2019). 

- [107] Wang Lu, Hao Yu, Jindong Wang, Damien Teney, Haohan Wang, Yiqiang Chen, Qiang Yang, Xing Xie, and Xiangyang Ji. 2023. ZooPFL: Exploring Black-box Foundation Models for Personalized Federated Learning. arXiv preprint arXiv:2310.05143 (2023). 

- [108] Yuhan Ma, Haiqi Jiang, and Chenyou Fan. 2023. Sci-CoT: Leveraging Large Language Models for Enhanced Knowledge Distillation in Small Models for Scientific QA. arXiv preprint arXiv:2308.04679 (2023). 

- [109] Lucie Charlotte Magister, Jonathan Mallinson, Jakub Adamek, Eric Malmi, and Aliaksei Severyn. 2023. Teaching Small Language Models to Reason. In Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 2: Short Papers). Toronto, Canada, 1773–1781. 

- [110] Justus Mattern, Zhijing Jin, Benjamin Weggenmann, Bernhard Schoelkopf, and Mrinmaya Sachan. 2022. Differentially Private Language Models for Secure Data Sharing. In Proceedings of the 2022 Conference on Empirical Methods in Natural Language Processing. 

- [111] Brendan McMahan, Eider Moore, Daniel Ramage, Seth Hampson, and Blaise Aguera y Arcas. 2017. Communicationefficient learning of deep networks from decentralized data. In Artifcial intelligence and statistics. PMLR, 1273–1282. 

- [112] Kai Mei, Zheng Li, Zhenting Wang, Yang Zhang, and Shiqing Ma. [n. d.]. NOTABLE: Transferable Backdoor Attacks Against Prompt-based NLP Models. 

- [113] FatemehSadat Mireshghallah, Arturs Backurs, Huseyin A. Inan, Lukas Wutschitz, and Janardhan Kulkarni. 2022. Differentially Private Model Compression. In Advances in Neural Information Processing Systems. 29468–29483. 

- [114] John X Morris, Volodymyr Kuleshov, Vitaly Shmatikov, and Alexander M Rush. 2023. Text embeddings reveal (almost) as much as text. Empirical Methods in Natural Language Processing ((EMNLP)) (2023). 

- [115] Ha-Thanh Nguyen. 2023. A Brief Report on LawGPT 1.0: A Virtual Legal Assistant Based on GPT-3. arXiv preprint arXiv:2302.05729 (2023). 

- [116] Thuy Dung Nguyen, Tuan Nguyen, Phi Le Nguyen, Hieu H Pham, Khoa D Doan, and Kok-Seng Wong. 2024. Backdoor attacks and defenses in federated learning: Survey, challenges and future research directions. Engineering Applications of Artifcial Intelligence (2024), 107166. 

- [117] Changdae Oh, Hyeji Hwang, Hee-young Lee, YongTaek Lim, Geunyoung Jung, Jiyoung Jung, Hosik Choi, and Kyungwoo Song. 2023. BlackVIP: Black-Box Visual Prompting for Robust Transfer Learning. In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition. 24224–24235. 

- [118] OpenAI. 2023. GPT-4 Technical Report. arXiv:2303.08774 [cs.CL] 

- [119] Long Ouyang, Jeffrey Wu, Xu Jiang, Diogo Almeida, Carroll Wainwright, Pamela Mishkin, Chong Zhang, Sandhini Agarwal, Katarina Slama, Alex Ray, et al. 2022. Training language models to follow instructions with human feedback. Advances in Neural Information Processing Systems 35 (2022), 27730–27744. 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

111:51 

Grounding Foundation Models through Federated Transfer Learning: A General Framework 

- [120] Sinno Jialin Pan and Qiang Yang. 2010. A Survey on Transfer Learning. IEEE Transactions on Knowledge and Data Engineering (2010), 1345–1359. 

- [121] Ashwinee Panda, Tong Wu, Jiachen T Wang, and Prateek Mittal. 2023. Differentially Private In-Context Learning. arXiv preprint arXiv:2305.01639 (2023). 

- [122] Ethan Perez, Saffron Huang, Francis Song, Trevor Cai, Roman Ring, John Aslanides, Amelia Glaese, Nat McAleese, and Geoffrey Irving. 2022. Red Teaming Language Models with Language Models. In Proceedings of the 2022 Conference on Empirical Methods in Natural Language Processing, Yoav Goldberg, Zornitsa Kozareva, and Yue Zhang (Eds.). 3419–3448. 

- [123] Richard Plant, Dimitra Gkatzia, and Valerio Giuffrida. 2021. CAPE: Context-Aware Private Embeddings for Private Language Learning. In Proceedings of the 2021 Conference on Empirical Methods in Natural Language Processing. 7970–7978. 

- [124] Fanchao Qi, Yangyi Chen, Mukai Li, Yuan Yao, Zhiyuan Liu, and Maosong Sun. [n. d.]. ONION: A Simple and Effective Defense Against Textual Backdoor Attacks. 

- [125] Chen Qu, Weize Kong, Liu Yang, Mingyang Zhang, Michael Bendersky, and Marc Najork. 2021. Natural language understanding with privacy-preserving bert. In Proceedings of the 30th ACM International Conference on Information & Knowledge Management. 1488–1497. 

- [126] Alec Radford, Jong Wook Kim, Chris Hallacy, Aditya Ramesh, Gabriel Goh, Sandhini Agarwal, Girish Sastry, Amanda Askell, Pamela Mishkin, Jack Clark, et al. 2021. Learning transferable visual models from natural language supervision. In International conference on machine learning. 8748–8763. 

- [127] Alec Radford, Karthik Narasimhan, Tim Salimans, Ilya Sutskever, et al. 2018. Improving language understanding by generative pre-training. (2018). 

- [128] Alec Radford, Jeff Wu, Rewon Child, David Luan, Dario Amodei, and Ilya Sutskever. 2019. Language Models are Unsupervised Multitask Learners. (2019). 

- [129] Colin Raffel, Noam Shazeer, Adam Roberts, Katherine Lee, Sharan Narang, Michael Matena, Yanqi Zhou, Wei Li, and Peter J. Liu. 2020. Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer. The Journal of Machine Learning Research (2020). 

- [130] Krithika Ramesh, Sunayana Sitaram, and Monojit Choudhury. 2023. Fairness in language models beyond English: Gaps and challenges. arXiv preprint arXiv:2302.12578 (2023). 

- [131] Md Rafi Ur Rashid, Vishnu Asutosh Dasu, Kang Gu, Najrin Sultana, and Shagufta Mehnaz. 2023. FLTrojan: Privacy Leakage Attacks against Federated Language Models Through Selective Weight Tampering. arXiv:2310.16152 

- [132] Robin Rombach, Andreas Blattmann, Dominik Lorenz, Patrick Esser, and Björn Ommer. 2022. High-resolution image synthesis with latent diffusion models. In Proceedings of the IEEE/CVF conference on computer vision and pattern recognition. 10684–10695. 

- [133] Teven Le Scao, Angela Fan, Christopher Akiki, Ellie Pavlick, Suzana Ilić, Daniel Hesslow, Roman Castagné, Alexandra Sasha Luccioni, François Yvon, Matthias Gallé, et al. 2022. Bloom: A 176b-parameter open-access multilingual language model. arXiv preprint arXiv:2211.05100 (2022). 

- [134] Lujia Shen, Shouling Ji, Xuhong Zhang, Jinfeng Li, Jing Chen, Jie Shi, Chengfang Fang, Jianwei Yin, and Ting Wang. 2021. Backdoor Pre-Trained Models Can Transfer to All. In Proceedings of the 2021 ACM SIGSAC Conference on Computer and Communications Security. 3141–3158. 

- [135] Xicong Shen, Yang Liu, Huiqi Liu, Jue Hong, Bing Duan, Zirui Huang, Yunlong Mao, Ye Wu, and Di Wu. 2023. A Split-and-Privatize Framework for Large Language Model Fine-Tuning. 

- [136] Jiangming Shi, Shanshan Zheng, Xiangbo Yin, Yang Lu, Yuan Xie, and Yanyun Qu. 2024. CLIP-guided Federated Learning on Heterogeneous and Long-Tailed Data. AAAI Conference on Artifcial Intelligence (2024). 

- [137] Weiyan Shi, Aiqi Cui, Evan Li, Ruoxi Jia, and Zhou Yu. 2022. Selective Differential Privacy for Language Modeling. In Proceedings of the 2022 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies. Association for Computational Linguistics, 2848–2859. 

- [138] Weiyan Shi, Ryan Shea, Si Chen, Chiyuan Zhang, Ruoxi Jia, and Zhou Yu. 2022. Just Fine-tune Twice: Selective Differential Privacy for Large Language Models. In Proceedings of the 2022 Conference on Empirical Methods in Natural Language Processing. 6327–6340. 

- [139] Karan Singhal, Tao Tu, Juraj Gottweis, Rory Sayres, Ellery Wulczyn, Le Hou, Kevin Clark, Stephen Pfohl, Heather Cole-Lewis, Darlene Neal, et al. 2023. Towards expert-level medical question answering with large language models. arXiv preprint arXiv:2305.09617 (2023). 

- [140] David Sommer, Sebastian Meiser, and Esfandiar Mohammadi. 2018. Privacy loss classes: The central limit theorem in differential privacy. Cryptology ePrint Archive (2018). 

- [141] Congzheng Song and Ananth Raghunathan. 2020. Information Leakage in Embedding Models. In Proceedings of the 2020 ACM SIGSAC Conference on Computer and Communications Security. 377–390. 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Yan and Tao, et al. 

111:52 

- [142] Congzheng Song and Vitaly Shmatikov. 2019. Overlearning reveals sensitive attributes. arXiv preprint arXiv:1905.11742 (2019). 

- [143] Alessandro Sordoni, Xingdi Yuan, Marc-Alexandre Côté, Matheus Pereira, Adam Trischler, Ziang Xiao, Arian Hosseini, Friederike Niedtner, and Nicolas Le Roux. 2023. Joint Prompt Optimization of Stacked LLMs using Variational Inference. In Thirty-seventh Conference on Neural Information Processing Systems. 

- [144] J.C. Spall. 1992. Multivariate stochastic approximation using a simultaneous perturbation gradient approximation. IEEE Trans. Automat. Control 37, 3 (1992), 332–341. 

- [145] James C. Spall. 1997. A one-measurement form of simultaneous perturbation stochastic approximation. Automatica (1997), 109–112. 

- [146] Robin Staab, Mark Vero, Mislav Balunović, and Martin Vechev. 2024. Beyond Memorization: Violating Privacy via Inference with Large Language Models. In The Twelfth International Conference on Learning Representations. 

- [147] Jingwei Sun, Ziyue Xu, Hongxu Yin, Dong Yang, Daguang Xu, Yiran Chen, and Holger R Roth. 2023. FedBPT: Efficient Federated Black-box Prompt Tuning for Large Language Models. arXiv preprint arXiv:2310.01467 (2023). 

- [148] Tianxiang Sun, Zhengfu He, Hong Qian, Yunhua Zhou, Xuanjing Huang, and Xipeng Qiu. 2022. BBTv2: Towards a Gradient-Free Future with Large Language Models. In Proceedings of the 2022 Conference on Empirical Methods in Natural Language Processing. Association for Computational Linguistics, Abu Dhabi, United Arab Emirates. 

- [149] Tianxiang Sun, Yunfan Shao, Hong Qian, Xuanjing Huang, and Xipeng Qiu. 2022. Black-Box Tuning for LanguageModel-as-a-Service. In Proceedings of ICML. 

- [150] Yi-Lin Sung, Jaemin Cho, and Mohit Bansal. 2022. Lst: Ladder side-tuning for parameter and memory efficient transfer learning. Advances in Neural Information Processing Systems (2022), 12991–13005. 

- [151] Hideaki Takahashi, Jingjing Liu, and Yang Liu. 2023. Breaching FedMD: Image Recovery via Paired-Logits Inversion Attack. In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition. 12198–12207. 

- [152] Alysa Ziying Tan, Han Yu, Lizhen Cui, and Qiang Yang. 2022. Towards personalized federated learning. IEEE Transactions on Neural Networks and Learning Systems (2022). 

- [153] Yuanyishu Tian, Yao Wan, Lingjuan Lyu, Dezhong Yao, Hai Jin, and Lichao Sun. 2022. FedBERT: When Federated Learning Meets Pre-Training. ACM Trans. Intell. Syst. Technol. (2022). 

- [154] Meng Tong, Kejiang Chen, Yuang Qi, Jie Zhang, Weiming Zhang, and Nenghai Yu. 2023. InferDPT: Privacy-preserving inference for black-box large language model. arXiv preprint arXiv:2310.12214 (2023). 

- [155] Hugo Touvron, Thibaut Lavril, Gautier Izacard, Xavier Martinet, Marie-Anne Lachaux, Timothée Lacroix, Baptiste Rozière, Naman Goyal, Eric Hambro, Faisal Azhar, et al. 2023. Llama: Open and efficient foundation language models. arXiv preprint arXiv:2302.13971 (2023). 

- [156] Boxin Wang, Yibo Jacky Zhang, Yuan Cao, Bo Li, H Brendan McMahan, Sewoong Oh, Zheng Xu, and Manzil Zaheer. 2023. Can Public Large Language Models Help Private Cross-device Federated Learning? Workshop on Challenges in Deployable Generative AI at International Conference on Machine Learning (ICML) (2023). 

- [157] Chenglong Wang, Yi Lu, Yongyu Mu, Yimin Hu, Tong Xiao, and Jingbo Zhu. 2022. Improved Knowledge Distillation for Pre-trained Language Models via Knowledge Selection. In Findings of the Association for Computational Linguistics: EMNLP 2022. 6232–6244. 

- [158] Xinyuan Wang, Chenxi Li, Zhen Wang, Fan Bai, Haotian Luo, Jiayou Zhang, Nebojsa Jojic, Eric P Xing, and Zhiting Hu. 2023. Promptagent: Strategic planning with language models enables expert-level prompt optimization. The Twelfth International Conference on Learning Representations (2023). 

- [159] Yiming Wang, Yu Lin, Xiaodong Zeng, and Guannan Zhang. 2023. PrivateLoRA For Efficient Privacy Preserving LLM. arXiv preprint arXiv:2311.14030 (2023). 

- [160] Zhecan Wang, Noel Codella, Yen-Chun Chen, Luowei Zhou, Xiyang Dai, Bin Xiao, Jianwei Yang, Haoxuan You, Kai-Wei Chang, Shih-fu Chang, et al. 2022. Multimodal adaptive distillation for leveraging unimodal encoders for vision-language tasks. arXiv preprint arXiv:2204.10496 (2022). 

- [161] WeBank. [n. d.]. Ofsite-tuning with Federated Learning. https://github.com/FederatedAI/FATE-LLM/blob/main/ doc/tutorial/offsite_tuning/README.md 

- [162] Benjamin Weggenmann, Valentin Rublack, Michael Andrejczuk, Justus Mattern, and Florian Kerschbaum. 2022. DPVAE: Human-Readable Text Anonymization for Online Reviews with Differentially Private Variational Autoencoders. In Proceedings of the ACM Web Conference 2022. Association for Computing Machinery, 721–731. 

- [163] Jason Wei, Yi Tay, Rishi Bommasani, Colin Raffel, Barret Zoph, Sebastian Borgeaud, Dani Yogatama, Maarten Bosma, Denny Zhou, Donald Metzler, Ed H. Chi, Tatsunori Hashimoto, Oriol Vinyals, Percy Liang, Jeff Dean, and William Fedus. 2022. Emergent Abilities of Large Language Models. Transactions on Machine Learning Research (2022). 

- [164] Herbert Woisetschläger, Alexander Isenko, Shiqiang Wang, Ruben Mayer, and Hans-Arno Jacobsen. 2023. Federated Fine-Tuning of LLMs on the Very Edge: The Good, the Bad, the Ugly. arXiv preprint arXiv:2310.03150 (2023). 

- [165] Minghao Wu, Abdul Waheed, Chiyu Zhang, Muhammad Abdul-Mageed, and Alham Fikri Aji. 2023. Lamini-lm: A diverse herd of distilled models from large-scale instructions. arXiv preprint arXiv:2304.14402 (2023). 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

111:53 

Grounding Foundation Models through Federated Transfer Learning: A General Framework 

- [166] Shijie Wu, Ozan Irsoy, Steven Lu, Vadim Dabravolski, Mark Dredze, Sebastian Gehrmann, Prabhanjan Kambadur, David Rosenberg, and Gideon Mann. 2023. Bloomberggpt: A large language model for finance. arXiv preprint arXiv:2303.17564 (2023). 

- [167] Xidong Wu, Wan-Yi Lin, Devin Willmott, Filipe Condessa, Yufei Huang, Zhenzhen Li, and Madan Ganesh. 2023. Leveraging Foundation Models to Improve Lightweight Clients in Federated Learning. In International Workshop on Federated Learning in the Age of Foundation Models in Conjunction with NeurIPS 2023. 

- [168] Zhaohan Xi, Tianyu Du, Changjiang Li, Ren Pang, Shouling Ji, Jinghui Chen, Fenglong Ma, and Ting Wang. 2023. Defending pre-trained language models as few-shot learners against backdoor attacks. (2023). 

- [169] Guangxuan Xiao, Ji Lin, and Song Han. 2023. Offsite-tuning: Transfer learning without full model. arXiv preprint arXiv:2302.04870 (2023). 

- [170] Canwen Xu, Wangchunshu Zhou, Tao Ge, Furu Wei, and Ming Zhou. 2020. BERT-of-Theseus: Compressing BERT by Progressive Module Replacing. In Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP). 7859–7869. 

- [171] Hengyuan Xu, Liyao Xiang, Hangyu Ye, Dixi Yao, Pengzhi Chu, and Baochun Li. 2023. Shuffled Transformer for Privacy-Preserving Split Learning. arXiv preprint arXiv:2304.07735 (2023). 

- [172] Mingbin Xu, Congzheng Song, Ye Tian, Neha Agrawal, Filip Granqvist, Rogier van Dalen, Xiao Zhang, Arturo Argueta, Shiyi Han, Yaqiao Deng, Leo Liu, Anmol Walia, and Alex Jin. 2023. Training Large-Vocabulary Neural Language Models by Private Federated Learning for Resource-Constrained Devices. In 2023 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP). 

- [173] Mengwei Xu, Yaozong Wu, Dongqi Cai, Xiang Li, and Shangguang Wang. 2023. Federated fine-tuning of billion-sized language models across mobile devices. arXiv preprint arXiv:2308.13894 (2023). 

- [174] Zheng Xu, Yanxiang Zhang, Galen Andrew, Christopher Choquette, Peter Kairouz, Brendan Mcmahan, Jesse Rosenstock, and Yuanbo Zhang. 2023. Federated Learning of Gboard Language Models with Differential Privacy. In Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 5: Industry Track). Association for Computational Linguistics, 629–639. 

- [175] Hongyang Yang, Xiao-Yang Liu, and Christina Dan Wang. 2023. FinGPT: Open-Source Financial Large Language Models. FinLLM Symposium at IJCAI 2023 (2023). 

- [176] Qiang Yang, Yang Liu, Yong Cheng, Yan Kang, Tianjian Chen, and Han Yu. 2019. Federated learning. Synthesis Lectures on Artifcial Intelligence and Machine Learning 13, 3 (2019), 1–207. 

- [177] Shuochao Yao, Yifan Hao, Yiran Zhao, Ailing Piao, Huajie Shao, Dongxin Liu, Shengzhong Liu, Shaohan Hu, Dulanga Weerakoon, Kasthuri Jayarajah, et al. 2019. Eugene: Towards deep intelligence as a service. In 2019 IEEE 39th International Conference on Distributed Computing Systems (ICDCS). 1630–1640. 

- [178] Ki Yoon Yoo and Nojun Kwak. 2022. Backdoor Attacks in Federated Learning by Rare Embeddings and Gradient Ensembling. In Proceedings of the 2022 Conference on Empirical Methods in Natural Language Processing. 72–88. 

- [179] Paul Youssef, Jörg Schlötterer, and Christin Seifert. 2023. Privacy-Preserving Knowledge Transfer through Partial Parameter Sharing. In Proceedings of the 5th Clinical Natural Language Processing Workshop. 19–23. 

- [180] Da Yu, Sivakanth Gopi, Janardhan Kulkarni, Zinan Lin, Saurabh Naik, Tomasz Lukasz Religa, Jian Yin, and Huishuai Zhang. 2023. Selective Pre-training for Private Fine-tuning. arXiv preprint arXiv:2305.13865 (2023). 

- [181] Da Yu, Saurabh Naik, Arturs Backurs, Sivakanth Gopi, Huseyin A Inan, Gautam Kamath, Janardhan Kulkarni, Yin Tat Lee, Andre Manoel, Lukas Wutschitz, Sergey Yekhanin, and Huishuai Zhang. 2022. Differentially Private Fine-tuning of Language Models. In International Conference on Learning Representations. 

- [182] Qiying Yu, Yang Liu, Yimu Wang, Ke Xu, and Jingjing Liu. 2023. Multimodal Federated Learning via Contrastive Representation Ensemble. International Conference on Learning Representations (2023). 

- [183] Jinliang Yuan, Chen Yang, Dongqi Cai, Shihe Wang, Xin Yuan, Zeling Zhang, Xiang Li, Dingge Zhang, Hanzi Mei, Xianqing Jia, et al. 2023. Rethinking Mobile AI Ecosystem in the LLM Era. arXiv preprint arXiv:2308.14363 (2023). 

- [184] Xiang Yue, Minxin Du, Tianhao Wang, Yaliang Li, Huan Sun, and Sherman S. M. Chow. 2021. Differential Privacy for Text Analytics via Natural Text Sanitization. In Findings of the Association for Computational Linguistics: ACL-IJCNLP 2021, Chengqing Zong, Fei Xia, Wenjie Li, and Roberto Navigli (Eds.). 3853–3866. 

- [185] Xiang Yue, Huseyin Inan, Xuechen Li, Girish Kumar, Julia McAnallen, Hoda Shajari, Huan Sun, David Levitan, and Robert Sim. 2023. Synthetic Text Generation with Differential Privacy: A Simple and Practical Recipe. In Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers). 

- [186] Jizhi Zhang, Keqin Bao, Yang Zhang, Wenjie Wang, Fuli Feng, and Xiangnan He. 2023. Is chatgpt fair for recommendation? evaluating fairness in large language model recommendation. arXiv preprint arXiv:2305.07609 (2023). 

- [187] Jianyi Zhang, Saeed Vahidian, Martin Kuo, Chunyuan Li, Ruiyi Zhang, Guoyin Wang, and Yiran Chen. 2023. Towards Building the Federated GPT: Federated Instruction Tuning. arXiv preprint arXiv:2305.05644 (2023). 

- [188] Susan Zhang, Stephen Roller, Naman Goyal, Mikel Artetxe, Moya Chen, Shuohui Chen, Christopher Dewan, Mona Diab, Xian Li, Xi Victoria Lin, et al. 2022. Opt: Open pre-trained transformer language models. arXiv preprint 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

Yan and Tao, et al. 

111:54 

arXiv:2205.01068 (2022). 

- [189] Tuo Zhang, Tiantian Feng, Samiul Alam, Mi Zhang, Shrikanth S Narayanan, and Salman Avestimehr. 2023. GPT-FL: Generative pre-trained model-assisted federated learning. arXiv preprint arXiv:2306.02210 (2023). 

- [190] Xiaojin Zhang, Hanlin Gu, Lixin Fan, Kai Chen, and Qiang Yang. 2022. No Free Lunch Theorem for Security and Utility in Federated Learning. ACM Trans. Intell. Syst. Technol. (2022). 

- [191] Zhengming Zhang, Ashwinee Panda, Linyue Song, Yaoqing Yang, Michael Mahoney, Prateek Mittal, Ramchandran Kannan, and Joseph Gonzalez. 2022. Neurotoxin: Durable backdoors in federated learning. In International Conference on Machine Learning. PMLR, 26429–26446. 

- [192] Zhengyan Zhang, Guangxuan Xiao, Yongwei Li, Tian Lv, Fanchao Qi, Yasheng Wang, Xin Jiang, Zhiyuan Liu, and Maosong Sun. 2021. Red Alarm for Pre-trained Models: Universal Vulnerability to Neuron-level Backdoor Attacks. Machine Intelligence Research (2021), 180–193. 

- [193] Zhuo Zhang, Yuanhang Yang, Yong Dai, Qifan Wang, Yue Yu, Lizhen Qu, and Zenglin Xu. 2023. FedPETuning: When Federated Learning Meets the Parameter-Efficient Tuning Methods of Pre-trained Language Models. In Findings of the Association for Computational Linguistics: ACL 2023. 9963–9977. 

- [194] Haodong Zhao, Wei Du, Fangqi Li, Peixuan Li, and Gongshen Liu. 2023. FedPrompt: Communication-Efficient and Privacy-Preserving Prompt Tuning in Federated Learning. In ICASSP 2023 - 2023 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP). 1–5. 

- [195] Xuandong Zhao, Prabhanjan Ananth, Lei Li, and Yu-Xiang Wang. 2023. Provable robust watermarking for ai-generated text. arXiv preprint arXiv:2306.17439 (2023). 

- [196] Mengxin Zheng, Qian Lou, and Lei Jiang. 2023. Primer: Fast Private Transformer Inference on Encrypted Data. arXiv preprint arXiv:2303.13679 (2023). 

- [197] Xin Zhou, Yi Lu, Ruotian Ma, Tao Gui, Yuran Wang, Yong Ding, Yibo Zhang, Qi Zhang, and Xuanjing Huang. 2023. TextObfuscator: Making Pre-trained Language Model a Privacy Protector via Obfuscating Word Representations. In Findings of the Association for Computational Linguistics: ACL 2023. 5459–5473. 

- [198] Xiao Zhou, WEIZHONG ZHANG, Zonghao Chen, SHIZHE DIAO, and Tong Zhang. 2021. Efficient Neural Network Training via Forward and Backward Propagation Sparsification. In Advances in Neural Information Processing Systems. 

- [199] Yongchao Zhou, Andrei Ioan Muresanu, Ziwen Han, Keiran Paster, Silviu Pitis, Harris Chan, and Jimmy Ba. 2023. Large Language Models are Human-Level Prompt Engineers. In The Eleventh International Conference on Learning Representations. 

- [200] Ligeng Zhu and Song Han. 2020. Deep leakage from gradients. In Federated Learning. Springer, 17–31. 

- [201] Xunyu Zhu, Jian Li, Yong Liu, Can Ma, and Weiping Wang. 2023. A survey on model compression for large language models. arXiv preprint arXiv:2308.07633 (2023). 

- [202] Xuekai Zhu, Biqing Qi, Kaiyan Zhang, Xingwei Long, and Bowen Zhou. 2023. PaD: Program-aided Distillation Specializes Large Models in Reasoning. arXiv preprint arXiv:2305.13888 (2023). 

- [203] Weiming Zhuang, Chen Chen, and Lingjuan Lyu. 2023. When foundation model meets federated learning: Motivations, challenges, and future directions. arXiv preprint arXiv:2306.15546 (2023). 

- [204] Tianyuan Zou, Yang Liu, and Ya-Qin Zhang. 2023. Mutual Information Regularization for Vertical Federated Learning. arXiv preprint arXiv:2301.01142 (2023). 

J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018. 

