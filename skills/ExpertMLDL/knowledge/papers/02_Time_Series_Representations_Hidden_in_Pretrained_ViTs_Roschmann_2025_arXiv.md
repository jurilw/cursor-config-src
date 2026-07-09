# **Time Series Representations for Classification Lie Hidden in Pretrained Vision Transformers** 

**Simon Roschmann**[1] _[,]_[2] _[,]_[3] _[,]_[4] **Quentin Bouniot**[1] _[,]_[2] _[,]_[3] _[,]_[4] **Vasilii Feofanov**[5] **Ievgen Redko**[5] **Zeynep Akata**[1] _[,]_[2] _[,]_[3] _[,]_[4] 

1Helmholtz Munich 2Technical University of Munich 

3Munich Center for Machine Learning 4MDSI 5Paris Noah’s Ark Lab 

```
{simon.roschmann,quention.bouniot,zeynep.akata}@tum.de
{vasilii.feofanov,ievgen.redko}@huawei.com
```

## **Abstract** 

Time series classification is a fundamental task in healthcare and industry, yet the development of time series foundation models (TSFMs) remains limited by the scarcity of publicly available time series datasets. In this work, we propose **Ti** me **Vi** sion **T** ransformer ( **TiViT** ), a framework that converts time series into images to leverage the representational power of frozen Vision Transformers (ViTs) pretrained on large-scale image datasets. First, we theoretically motivate our approach by analyzing the 2D patching of ViTs for time series, showing that it can increase the number of label-relevant tokens and reduce the sample complexity. Second, we empirically demonstrate that TiViT achieves state-of-the-art performance on standard time series classification benchmarks by utilizing the hidden representations of large OpenCLIP models. We explore the structure of TiViT representations and find that intermediate layers with high intrinsic dimension are the most effective for time series classification. Finally, we assess the alignment between TiViT and TSFM representation spaces and identify a strong complementarity, with further performance gains achieved by combining their features. Our findings reveal a new direction for reusing vision representations in a non-visual domain. Code is available at https://github.com/ExplainableML/TiViT. 

## **1 Introduction** 

Foundation models have disrupted the field of machine learning. Typically built upon the Transformer [47] architecture, they are trained on large-scale datasets to learn generalizable representations for a wide range of downstream tasks. In the vision domain, foundation models like DINOv2 [41], trained with a self-supervised objective of contrastive learning and masked modeling, yield representations that can be applied in image classification or segmentation with minimal supervision. Vision language models (VLMs) such as CLIP [42] or SigLIP [45, 52] can even be transferred to new tasks without any supervision since they have learned from large-scale image-text datasets to leverage natural language as a flexible anchor for semantic concepts. VLMs have been increasingly applied in modalities beyond computer vision, such as audio [14, 50] and medicine [53]. 

Time series data is critically important across a wide range of domains, including healthcare, transportation, and manufacturing. Inspired by the success of foundation models in natural language processing (NLP) and computer vision, similar models have recently been developed for the analysis of time series following two different approaches. The first one is to pretrain time series foundation models (TSFMs) in a self-supervised way [3, 11, 18, 22, 33] using a large-scale real-world time series 

Preprint. Under review. 

**==> picture [390 x 144] intentionally omitted <==**

**----- Start of picture text -----**<br>
Time series (ECG200, one pulse) Foundation model Linear classification<br>Normal Abnormal<br>In-domain TSFM<br>(e.g.  Mantis )<br>Pretrained on 2 M time series<br>TiViT<br>(Ours) OpenCLIP<br>Pretrained on<br>2 B images TiViT<br>+<br>Mantis TiViT Mantis<br>**----- End of picture text -----**<br>


Figure 1: While TSFMs such as Mantis operate directly on the 1D time series signal, TiViT transforms time series into images to leverage pretrained ViTs for feature extraction. We display the average time series signal of two classes from ECG200 [40] and their corresponding 2D representations. Utilizing the hidden representations of OpenCLIP, TiViT significantly outperforms Mantis in linear classification on the UCR benchmark. Combining both models further improves accuracy. 

dataset. The second one is to repurpose powerful foundation models from other domains, such as NLP [28, 54] and vision [8, 32], for time series tasks. The idea behind this approach is to benefit from the vast amount of samples t ~~hat large~~ vision and language models are trained on and which are often unavailable in the time series domain. Despite the encouraging results of these latter approaches, they often remain inferior to TSFMs trained on large-scale collections of datasets, require costly fine-tuning, or are restricted to a specific task (such as, for instance, univariate forecasting [8] or classification of irregularly sampled time series [32]). 

In this paper, we propose a first comprehensive study over a large collection of real-world time series datasets showing that pretrained vision models, such as DINOv2, CLIP, or SigLIP 2, can be on par with or even superior to frontier TSFMs in time series classification. Not only do our results significantly extend the scope of prior contributions using pretrained vision models in time series analysis, but they also provide theoretical and qualitative analysis showing the benefits of image-based modeling of time series ~~and its co~~ mplementarity t ~~o existing~~ TSFMs trained on common time series datasets. 

Our main contributions can be summarized as follows: (1) We show that pretrained vision foundation ~~models can be superior to classifcation TSFMs without any fne-tuning. We a~~ chieve this by transforming time series into 2D images and by further using hidden layer representations of vision models for time series classification. (2) We prop ~~ose a theo~~ retical insight showing that imaging-based time series modeling can be efficient when used with Transformers since it reduces sample complexity during training. (3) We show that representations from TSFMs and ViTs can be concatenated to provide a further impressive average improvement of +3% on 128 UCR time series datasets, highlighting the complementarity of models extracting different information from the same data. We further study the alignment of TSFMs and ViTs confirming their complementarity. 

## **2 Related work** 

**Time series foundation models** Recently, the research community has witnessed an impressive surge in the number and variety of TSFMs. At first, such models were based on repurposing large language models (LLMs) for time series tasks [6, 7, 23, 28, 51, 54] by leveraging the ability of LLMs to efficiently handle text sequences. A different approach that gained in popularity later was to train TSFMs from the ground up on extensive and diverse datasets [3, 5, 11, 18, 19, 22, 33, 36, 37, 43, 48]. While most of the models were designed for time series forecasting, several of them also specifically tackled time series classification [18, 19, 22, 33, 54]. These models are on par with or exceed the performance of other popular deep learning models proposed for time series classification, such as the famous TimesNet [49] architecture. 

2 

**==> picture [378 x 128] intentionally omitted <==**

Figure 2: Benefits of 2D patching for time series. We consider a binary classification problem with two distinct patterns: a sine function over [0 _, π_ ], either positive or negative. Here, the negative sine function represents the label-relevant pattern. Tokens should cover at least 1 _/√k_ of the label-relevant pattern to be considered label-relevant, i.e., all tokens in 2D (red), only one third of tokens in 1D. 

**Transforming time series into images** Time series can be transformed into images in many ways, either based on the 1D representation of the time series in the original (line plot) or transformed (frequency) space, or by using a 2D modeling (heatmap, Gramian angular field, recurrence plot) that stacks segments of the input time series based on a chosen periodicity. Vision models, often based on CNNs and their variations, were used on such image-based representations of time series since as early as 2013 (see Ni et al. [38] for a recent survey). Most of them, however, are trained in a supervised way to fit a dataset at hand. This work explores how pretrained vision models can be used as powerful feature extractors without training or fine-tuning. Li et al. [32] showed that pretrained ViTs can be efficient in the classification of irregular time series from their line plot representations after full fine-tuning. In a similar vein, Chen et al. [8] applied a masked auto-encoder with a pretrained frozen ViT to 2D transformed time series to perform univariate time series forecasting. Different from these works, we explain why vision models can be more efficient in time series analysis compared to Vanilla Transformers. Moreover, our TiViT model surpasses the performance of frontier TSFMs across a broad set of common classification benchmarks. 

## **3 TiViT: Time series classification using pretrained Vision Transformers** 

We introduce TiViT (Time Vision Transformer) leveraging pretrained frozen ViTs from the vision or vision-language domain for time series classification. First, we theoretically motivate the 2D modeling of time series. Second, we detail how we transform time series into images and describe how pretrained ViTs can effectively extract features of these images. 

## **3.1 Theoretical motivation for 2D time series modeling** 

Although previous studies [8, 34, 49] have modeled time series as 2D matrices, there is no theoretical understanding of why such an approach may be beneficial in practice. Below, we develop a theoretical insight showing exactly how the 2D modeling of time series can improve the classification performance of Transformer-based models compared to conventional 1D patching. 

**Problem setup** We consider a binary time series classification problem with _N_ univariate training samples _{_ ( _**t**[n] , y[n]_ ) _, y[n] ∈{_ +1 _, −_ 1 _}}[N] n_ =1[.][Each][time][series] _**[t]**[n][∈]_[R] _[T]_[is][characterized][by][a][fixed] periodicity _p_ . Without loss of generality, we assume _T_ = _k_[2] for some _k ∈_ N and _p_ = _k_ . For the ease of derivations, we further assume that _k_ = _g_[2] for some _g ∈_ N, ensuring that _√k_ is an integer. Each time series can be patched in one of the two following ways: 

**==> picture [267 x 11] intentionally omitted <==**

**==> picture [292 x 14] intentionally omitted <==**

Each token _**x**[n] l_[corresponds to a contiguous 1D segment of length] _[ k]_[.] 

3 

- **2D patching** : Reshape _**t**[n]_ into a _k × k_ matrix _**X**[′][n]_ , then split it into _k_ non-overlapping square patches of size _√k × √k_ : 

**==> picture [314 x 51] intentionally omitted <==**

Each 2D token _**P** i,j_ is vectorized (flattened) into _**x**[′]_ ( _[n] i,j_ ) _[∈]_[R] _[k]_[.] 

**Benefits of 2D patching** Our key idea is to leverage the notion of label-relevant tokens and their impact on the sample complexity of training Transformers, as introduced by Li et al. [31]. Following their data model, we consider each token to be a noisy version of distinct patterns. In binary classification, there exist two such patterns _{_ _**µ**_ 1 _,_ _**µ**_ 2 _}_ , _**µ** i ∈_ R _[k] , ∀ i_ . For a time series _**t**[n]_ with label _y[n]_ = 1, tokens _**x**_ that are noisy _**µ**_ 1, i.e., _||_ _**x** −_ _**µ**_ **1** _|| ≤||_ _**x** −_ _**µ**_ **2** _||_ are referred to as label-relevant tokens. Similarly, for a time series _**t**[n]_ with label _y[n]_ = _−_ 1, the label-relevant tokens are noisy versions of _**µ**_ 2. The class prediction for _y[n]_ depends on a majority vote over tokens closest to _**µ**_ 1 _/_ _**µ**_ 2. 

Li et al. [31] showed that the sample complexity of a shallow multi-head Transformer scales as _O_ (1 _/α∗_[2][)][ where] _[ α][∗]_[denotes the number of label-relevant tokens in the training samples (more details] on the setup are in Appendix A.1). Our objective is to show that, under certain conditions, the fraction of label-relevant tokens is greater when the time series is transformed into a 2D representation ( _α∗_[2D][)] compared to the conventional 1D representation ( _α∗_[1D][).][This, in turn, can explain why 2D patching] leads to more efficient learning than 1D patching (the proof is postponed to Appendix A.2). 

**Proposition 1.** _For arbitrary_ _**µ**_ 1 _,_ _**µ**_ 2 _∈_ R _[k] , let_ _**t**_ = [ _**x**_ 1 _**x**_ 2 _· · ·_ _**x** k_ ] _[⊤] ∈_ R _[T] where ∀i ∈_ [ _k_ ] _,_ _**x** i ∈_ R _[k] and either_ _**x** i_ = _**µ**_ 1 _or_ _**x** i_ = _**µ**_ 2 _with_ _**µ**_ 2 _being a label-relevant pattern. Let |{i_ : _**x** i_ = _**µ**_ 2 _}|_ = _n[′] and assume that_ 2 _**x**[′] ·_ ( _**µ**_ 1 _−_ _**µ**_ 2) _≤||_ _**µ**_ 1 _||_[2] _−||_ _**µ**_ 2 _||_[2] _whenever |{i_ : _x[′] i[∈]_ _**[µ]**_[2] _[}| ≥] √k. Then, it holds:_ 

**==> picture [72 x 22] intentionally omitted <==**

_and the inequality is strict if n[′] mod √k >_ 0 _._ 

To better illustrate this proposition, we visualize it using a concrete example. We define _**µ**_ 1 = sin( _x_ ) for _x ∈_ [0 _, π_ ] and let _**µ**_ 2 = _−_ _**µ**_ 1. Figure 2 (more examples are provided in Appendix A.3) displays the input time series _**t**_ with _k_ = 9 and _n[′]_ = 3. In this case, the assumption 2 _**x**[′] ·_ ( _**µ**_ 1 _−_ _**µ**_ 2) _≤ ||_ _**µ**_ 1 _||_[2] _−||_ _**µ**_ 2 _||_[2] simplifies to _**x**[′] ·_ _**µ**_ 1 _≤_ 0 and is verified for all tokens in 2D case and only for _n[′]_ tokens in 1D case. On a higher level, this proposition formalizes the idea that having a discriminative signal spread across more tokens (each _**µ**_ 2 contributes to _√k_ tokens in 2D case) makes it easier for a Transformer model to pick up this signal and to learn the classification task better. In the case of 1D patching, this signal is less spread, forcing the model to “work" harder to attend to important tokens during training. 

## **3.2 Time series classification with ViT representations** 

In our real-world setting, we consider a multivariate time series dataset _T_ = _{_ _**t**[n] |_ _**t**[n] ∈_ R _[T][ ×][D] }[N] n_ =1 containing _N_ samples, each of length _T_ and dimensionality _D_ . The corresponding targets _Y_ = _{y[n] }[N] n_ =1[are labels] _[ y][n][∈{]_[1] _[, ..., C][}]_[ from] _[ C]_[different classes.][In line with our theoretical framework,] we transform the time series into images and apply ViTs on these images to extract representations for linear classification. Figure 3 illustrates our approach. 

**Time series-to-image transformation** Following the channel independence assumption, proposed by Nie et al. [39] and widely adopted in most recent time series models [18, 22], we first split a multivariate time series _**t**[n] ∈_ R _[T][ ×][D]_ into _D_ univariate time series _{_ _**t**[n] d[∈]_[R] _[T][ }][D] d_ =1[.][We then normalize] each univariate time series _**t**[n] d_[using robust scaling, defined as:] 

**==> picture [43 x 23] intentionally omitted <==**

where _Q_ 1 _, Q_ 2 _, Q_ 3 are the first, second (median), and third quartiles, respectively. We apply padding at the beginning of each time series by replicating its first value and subsequently segment it into _M_ 

4 

**==> picture [390 x 143] intentionally omitted <==**

**----- Start of picture text -----**<br>
ViT<br>Matrix  2D  Hidden ViT<br>transformation patching representation<br>0<br>Classifier<br>1<br>for all  K +  1 tokens<br>layer  l at layer  l<br>TiViT<br>Transformer TSFM TSFM<br>1D patching representation<br>Concatenate<br>**----- End of picture text -----**<br>


Figure 3: Illustration of TiViT on a time series sample from ECG200 [40]. We split the time series into segments and stack them to form a grayscale image. Then, we patch the image in 2D and feed it into a frozen ViT pretrained on large-scale image datasets. We average the hidden representations from a specific layer and pass them to a learnable classification head. Combining the representations of TiViT and TSFMs such as Mantis further improves classification accuracy. 

patches _{_ _**x** m}[M] m_ =1[of size] _[ P]_[.][Given a patch length] _[ P]_[and stride] _[ S]_[, the total number of patches is:] 

**==> picture [86 x 25] intentionally omitted <==**

We stack the patches to generate a 2D representation _**X**[′] ∈_ R _[M][×][P]_ , which we then render into a grayscale image _**X**[′] ∈_ R _[M][×][P][ ×]_[3] by replicating its signals across three channels. To align with the square input resolution ( _R, R_ ) expected by the ViT, we resize the image. 

**Time series classification** We feed each grayscale image _**X**[′]_ representing a univariate time series into a pretrained and frozen ViT _v_ with _L_ hidden layers. The ViT inherent 2D patching yields a sequence _{_ _**x**[′] k[∈]_[R] _[U]_[ 2] _[}][K] k_ =1[of flattened patches where][ (] _[U, U]_[)][ is the resolution per patch and] _[ K]_[=] _[R]_[2] _[/U]_[ 2][is] the resulting number of patches. ViTs generally prepend a classification token to this sequence. The ViT consumes all input tokens and produces a sequence of features at every layer: 

**==> picture [141 x 21] intentionally omitted <==**

To obtain a single embedding vector _**e**_ per image, we select a specific layer _l_ and average its _K_ + 1 representations: 

**==> picture [115 x 30] intentionally omitted <==**

For multivariate time series, we feed per-channel image representations _{_ _**X** d[′][}][D] d_ =1[separately into the] ViT and concatenate the resulting embeddings for a specified layer: Concat( _**e**_ 1 _, ...,_ _**e** D_ ). We only train a linear classifier on the ViT representations and their corresponding class labels. To enhance the performance, the embeddings of frozen TSFMs and ViTs can be concatenated prior to classification. 

## **4 Experimental evaluation** 

We evaluate TiViT with different ViT backbones on two time series classification benchmarks. 

**Datasets** UCR [12] comprises 128 univariate time series datasets of varying sample size (16 _≤ N_ train _≤_ 8926) and series length (15 _≤ T ≤_ 2844). UEA [4] consists of 30 multivariate time series datasets. Following Feofanov et al. [18], we exclude three datasets (AtrialFibrillation, StandWalkJump, PenDigits) from UEA due to their short sequence length or small test size. 

**Vision Transformers** Our study examines three differently pretrained ViTs. CLIP [42] performs contrastive learning of image and text encoders on image-text pairs. We reuse the ViT image encoders of OpenCLIP [9, 27] models trained with the LAION-2B English subset of LAION-5B [44]. 

5 

**==> picture [91 x 91] intentionally omitted <==**

**==> picture [86 x 87] intentionally omitted <==**

**==> picture [86 x 86] intentionally omitted <==**

**==> picture [87 x 87] intentionally omitted <==**

**==> picture [365 x 12] intentionally omitted <==**

**----- Start of picture text -----**<br>
(a) ECG200 [40] sample (b)  P = 1 (c)  P = √ T (d)  P = [T] 2<br>**----- End of picture text -----**<br>


Figure 4: Effect of patch size _P_ on the time series-to-image transformation. To match the ViT input resolution, a small patch size ( _P_ = 1) requires horizontal stretching, while a large patch size ( _P_ = _[T]_ 2[)] requires vertical stretching. Both scenarios result in redundant tokens. 

SigLIP 2 [45] adopts contrastive learning on image-text pairs, but with a Sigmoid loss, complemented by captioning-based pretraining, self-distillation, and masked prediction. In contrast, DINOv2 [41] is solely pretrained on images through self-distillation with a student-teacher architecture and masked modeling. For each pretraining approach, we consider multiple vision model sizes (ViT-B, ViT-L, ViT-H) with varying layer depth (12, 24, and 32 layers). 

**Baselines** We compare TiViT to two state-of-the-art TSFMs exclusively pretrained on time series. Mantis [18] is a Transformer model (8 M parameters) comprising 6 layers and 8 heads per layer, pretrained on 2 million time series with contrastive learning. Moment [22] is a family of Transformers pretrained on 13 million time series with masked modeling. In our study, we consider Moment-base with 12 layers and 125 M parameters. 

**Implementation** To assess the effectiveness of TiViT and TSFM representations in time series classification, we train a logistic regressor with the LBFGS solver per dataset. Our evaluation adheres to the standard train-test splits provided by the UCR and UEA archive and reserves 20% of the train split for validation. For the time series-to-image transformation, we resize the grayscale images to the resolution expected by the ViT with nearest interpolation and adjust the contrast with a factor of 0 _._ 8. All experiments can be performed on a single NVIDIA V100 GPU with 16 GB memory. Our results are averaged over three random seeds. 

## **4.1 Comparison of 1D and 2D patching with Transformers** 

|The way we transform a time series into an image can<br>be seen as a special patching strategy for time series.|Patching|Non-overlap|Overlap|
|---|---|---|---|
|We study how the 2D patching proposed in Section 3.1||1D<br>2D|1D<br>2D|
|improves the quality of representations learned by Trans-<br>formers. We fx the Transformer architecture and pre-|Accuracy|76.4<br>76.5|76.6<br>**77.4**|
|training method, and only vary the patching strategy. We<br>then evaluate the representations learned by the Trans-<br>former model on the UCR benchmark.|Table 1: Comparison of patching strategies<br>on the UCR benchmark.|||



Following Feofanov et al. [18], we pretrain a Transformer model with 6 layers and 8 heads per layer using contrastive learning. More implementation details can be found in Appendix B. We compare 1D and 2D patching with both non-overlapping and overlapping patches. As summarized in Table 1, 2D patching outperforms 1D patching, with overlapping 2D patches yielding the highest classification accuracy. This finding confirms our theoretical analysis in Section 3.1, showing that the transformation of time series to images can be beneficial for time series classification. Subsequently, we build on this idea of modeling time series as images and further leverage state-of-the-art pretrained vision models for feature extraction. 

## **4.2 Transforming time series into images for ViT feature extraction** 

The time series-to-image transformation described in Section 3.2 is sensitive to the patch size _P_ . This parameter affects the visual appearance of the image representation provided to the ViT for feature extraction. Figure 4 displays a time series sample from the ECG200 [40] dataset along with its 

6 

**==> picture [388 x 113] intentionally omitted <==**

**----- Start of picture text -----**<br>
14<br>80<br>12<br>75 CLIP 10<br>DINOv2<br>SigLIP 2 CLIP 8<br>70 Mantis DINOv2<br>Moment SigLIP 2 6<br>0.0 0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9 1.0 0.0 0.2 0.4 0.6 0.8 1.0<br>Relative layer depth Relative layer depth<br>(a) Validation accuracy (b) Intrinsic dimension<br>Validation accuracy Intrinsic Dimension<br>**----- End of picture text -----**<br>


Figure 5: (a) Validation accuracy and (b) Intrinsic dimensionality using hidden representations at different depth of ViTs (CLIP, DINOv2 and SigLIP 2). Results are averaged over 128 datasets from the UCR benchmark and three random seeds. 

|(a) Selecting patch size_P_<br>Patch size<br>~~_√_~~<br>_T_<br>_P ∗_<br>Val accuracy<br>78.2<br>**79.5**|(b) Effect of patch overlap on validation accuracy|
|---|---|
||Overlap<br>0.0<br>0.25<br>0.5<br>0.75<br>0.9<br>0.95|
||Val accuracy<br>78.2<br>79.3<br>80.2<br>80.0<br>**80.4**<br>80.0|



Table 2: Comparison of the effects on validation accuracy of (a) Patch size _P_ and (b) Patch overlap. Results are averaged across the 128 datasets of UCR benchmark for 3 random seeds. 

corresponding image representations for three different patch sizes. After patching and stacking, the 2D matrix is resized to the quadratic image resolution required by ViTs. Using very small (Figure 4b) or very large (Figure 4d) patch sizes results in redundant tokens representing the same input signal. To avoid a computationally expensive hyperparameter search to find the best patch size _P[∗]_ per dataset, we propose to select _P_ = _√T_ for any dataset of length _T_ . A patch size of _√T_ yields a square-shaped image prior to resizing and thus the most diverse set of patches without any horizontal or vertical distortion (Figure 4c). Moreover, this setting is in line with our theoretical motivation in Section 3.1. Table 2a presents the classification accuracy for TiViT with a CLIP backbone (TiViT-CLIP) and non-overlapping patches. To provide an upper bound on the classification performance, we perform a hyperparameter search for the best patch size _P[∗]_ . Specifically, for each dataset of length _T_ , we consider 20 equally spaced values in [1 _,[T]_ 2[]][ and identify the patch size that maximizes classification] accuracy on the validation set. Note that, while there is a small decline in accuracy on the test set, when consistently applying _P_ = _√T_ , the computational cost is reduced by a factor of 20. We further investigate the impact of overlapping patches on the classification accuracy while maintaining the patch size at _P_ = _√T_ . Table 2b reports the effect of patch overlap, defined as a fraction of the patch length, on the classification performance for TiViT-CLIP. Our findings reveal that overlapping patches enhance accuracy in downstream classification. Consequently, all subsequent experiments employ a patch size of _P_ = _√T_ and a stride of _S_ = 10 _[P]_[.] 

## **4.3 Hidden representations are most effective in time series classification** 

We repurpose frozen ViTs as feature extractors for time series data. While the final representations of ViTs typically capture high level semantics, intermediate layers encode lower level information [15]. Our study reveals that the intermediate representations of ViTs are the most effective for downstream classification. In Figure 5a we report the classification performance of TiViT with pretrained ViTs from DINOv2, CLIP, and SigLIP 2 on the validation split of the UCR benchmark. For each dataset, we extract representations from the hidden layers of ViTs, average them, and train a linear classifier. The intermediate representations of ViTs, between 40% and 70% of the layer depth, achieve the highest classification accuracy. Table 3 summarizes the performance on the UCR test split. 

7 

|Model|Architecture|Layer|Parameters|Data|Accuracy|
|---|---|---|---|---|---|
|TiViT-DINOv2|ViT-L/14|15|178 M|LVD-142M|80.0|
|TiViT-SigLIP 2|SoViT-400m/14|10|138 M|WebLI (10B)|80.6|
|TiViT-CLIP|ViT-H/14|14|257 M|LAION-2B|**81.3**|



Table 3: Linear classification with TiViT on UCR. For each model, we report the test accuracy achieved with the best performing hidden layer representation. 

**==> picture [168 x 110] intentionally omitted <==**

**----- Start of picture text -----**<br>
82<br>80<br>78<br>76<br>Moment Mantis TiViT TiViT +Moment TiViT+Mantis<br>Accuracy<br>**----- End of picture text -----**<br>


Figure 6: Evaluation on 155 datasets from the UEA and UCR archive. 

|Model|UCR|UEA|
|---|---|---|
|Moment|79.0|69.9|
|Mantis|80.1|72.4|
|TiViT_(Ours)_|81.3|72.0|
|TiViT + Moment_(Ours)_|82.5|72.6|
|TiViT + Mantis_(Ours)_|**83.0**|**73.7**|



Table 4: Classification accuracy of TSFMs and TiViT per benchmark. 

CLIP and SigLIP 2, both optimized with a contrastive loss on image-text pairs, reach best performance in their earlier layers: layer 14 of 33 for CLIP (ViT-H) and layer 10 of 28 for SigLIP 2 (SoViT-400m). In contrast, DINOv2 (ViT-L) trained with contrastive learning and masked modeling on images only, reaches the highest classification accuracy with representations from a later layer (15 of 25). Our selection of architectures per pretraining paradigm ensures that TiViT exhibits a similar number of layers and parameters up to the best performing hidden layer. For each ViT, we determine the optimal hidden layer based on its highest validation accuracy across the 128 datasets of the UCR benchmark. This best performing layer per ViT is consistently used in all subsequent experiments. 

**Intrinsic dimension** To better understand the hidden representations of ViTs, we analyze their intrinsic dimension (see Figure 5b) and principal components (see Appendix C.3). Valeriani et al. [46] have previously investigated the geometry of hidden representations of Transformers for indomain vision and language applications. We measure the intrinsic dimension of ViTs applied on time series from the UCR archive using the DADApy [20] implementation of the TWO-NN estimator [17]. Figure 5b displays for three different ViT backbones the intrinsic dimensionality of their representations at varying layer depth. The best performing layers, according to Figure 5a between 40% and 70% of the layer depth, exhibit the highest intrinsic dimensionality. 

**Benchmark** Unless stated otherwise, we refer to our best-performing model, TiViT-CLIP, as TiViT. A full comparison of TiViT and TSFMs on the UCR and UEA test set is illustrated in Figure 6. Across all 155 datasets, TiViT reaches a mean accuracy of 79.7% surpassing Mantis with a mean accuracy of 78.8%. Results per benchmark can be found in Table 4. The state-of-the-art TSFM Mantis achieves a linear classification accuracy of 80.1% on the UCR benchmark. Our statistical analysis with a paired t-test and a significance level of 0.05 confirms that TiViT significantly outperforms ( _p_ = 0 _._ 03) Mantis across the 128 datasets of the UCR benchmark, achieving 81.3% accuracy. We further extend our analysis to the classification of multivariate time series. As depicted in Table 4, TiViT reaches a classification accuracy of 72.0%, which is statistically on par with Mantis (72.4%) on the UEA benchmark. Remarkably, for multivariate datasets, a simple concatenation of perchannel representations, without learning any explicit fusion or cross-channel interactions, reaches the state-of-the-art performance of Mantis. 

## **4.4 Alignment and fusion of TiViT and TSFM representations** 

We do not only compare the effectiveness of TiViT and TSFM representations against each other, but also explore their complementarity when concatenating their features for joint classification. As depicted in Table 5, the combination of TiViT and TSFM consistently improves the classification 

8 

|TiViT<br>CLIP<br>DINOv2|TSFM<br>Mantis<br>Moment|Joint<br>Alignment<br>Accuracy<br>Score|
|---|---|---|
|–<br>–<br>–<br>80.0<br>81.3<br>80.0<br>–<br>80.0<br>81.3<br>–<br>81.3<br>–|80.1<br>79.0<br>–<br>79.0<br>–<br>–<br>80.1<br>–<br>–<br>79.0<br>80.1<br>–|81.5<br>0.319<br>81.8<br>0.296<br>82.0<br>**0.484**<br>82.2<br>0.323<br>82.5<br>0.321<br>**83.0**<br>0.338|



Table 5: Joint linear classification with TiViT and TSFMs on the UCR benchmark. We measure the alignment of the representation spaces using the mutual k-NN metric. 

|**Model**|**UCR subsets**<br>Smallest<br>Largest<br>Shortest<br>Longest|**Classifer comparison**<br>Logistic Reg.<br>Nearest Centroid|
|---|---|---|
|Moment<br>Mantis|85.7<br>85.5<br>86.9<br>65.8<br>86.6<br>82.8<br>88.1<br>70.5|79.0<br>68.6<br>80.1<br>71.2|
|TiViT_(Ours)_|89.8<br>85.3<br>87.5<br>75.0|81.3<br>71.6|
|TiViT + Moment_(Ours)_<br>TiViT + Mantis_(Ours)_|89.9<br>**87.1**<br>**88.8**<br>74.9<br>**90.9**<br>86.2<br>**88.8**<br>**77.7**|82.5<br>73.3<br>**83.0**<br>**73.4**|



Table 6: Linear classification accuracy on UCR subsets (left) and classifier comparison (right). 

performance over any standalone model. While the combination of two TSFMs yields 81.5% accuracy, fusing TiViT-CLIP with Moment and Mantis leads to even higher accuracies of 82.5% and 83.0%, respectively. These results underscore the potential of multimodal time series analysis. 

To uncover the differences between representations learned by ViTs and TSFMs, we additionally assess the alignment of their representation spaces using the mutual k-nearest neighbor metric [26]. For each sample in the dataset, we find the _k_ = 10 nearest neighbors in the embedding space of two different models and measure the intersection between the two neighbor sets. The final alignment score between two models is an average across all samples from the UCR benchmark. Table 5 presents the alignment scores for CLIP, DINOv2, Mantis, and Moment. Interestingly, the alignment score of the two TSFMs is relatively low. We hypothesize that this discrepancy arises from their different pretraining paradigms: Mantis is trained contrastively while Moment is trained with masked modeling. A similarly low alignment score is observed between any TiViT and TSFM, which we attribute to their domain gap. TiViT and Mantis extract different representations for the same time series, which is beneficial for joint classification. The highest alignment is measured between TiViT-CLIP and TiViT-DINOv2, both of which are pretrained contrastively on image datasets. 

## **4.5 Ablation studies** 

In Section 4.3, we report the performance of TiViT across all 128 UCR datasets. To further explore its capabilities, we now select four UCR subsets: 10 datasets with the fewest training samples (16 _≤ Ntrain ≤_ 20), the most training samples (1000 _≤ Ntrain ≤_ 8926), the shortest time series (15 _≤ T ≤_ 80), and the longest time series (1500 _≤ T ≤_ 2844). The results are displayed in Table 6. TiViT significantly outperforms Mantis on subsets with a small training set (89.8% vs. 86.6%) and long time series (75.0% vs. 70.5%). These findings demonstrate that TiViT excels in generalizing from limited training data and in modeling long-range dependencies. On the remaining two subsets, TiViT is on par with TSFMs. Combining the representations of TiViT and TSFMs achieves the highest classification accuracy across all subsets, once again underscoring their complementarity. 

While the previous experiments require to train a logistic regressor for classification, we finally investigate the effectiveness of TiViT in zero-shot classification. Here, we employ a nearest centroid classifier, where each class is represented by the centroid of its representations, and samples are assigned to the class of their nearest centroid. On the UCR benchmark, TiViT achieves a zero-shot classification accuracy of 71.6%. Our approach is on par with Mantis (71.2%) and outperforms 

9 

Moment (68.6%), highlighting the ability of TiViT to extract generalizable representations. We further merge the representations of TiViT and Mantis, reaching a zero-shot accuracy of 73.4%. 

## **5 Conclusion** 

In this paper, we showed both theoretically and empirically that modeling time series in 2D rather than 1D benefits time series classification with Transformers. Building on this insight, we introduced TiViT, leveraging large pretrained ViTs for feature extraction on images generated from time series. Our analysis revealed that the hidden representations of ViTs characterized by high intrinsic dimensionality are most effective in time series classification. Utilizing the hidden representations of OpenCLIP, TiViT significantly outperformed state-of-the-art TSFMs in time series classification on UCR, and reached comparable performance on UEA. Furthermore, we investigated multimodal time series analysis by merging the representations of TiViT and TSFMs, and achieved state-of-the-art results for foundation models in zero-shot and linear classification on both benchmarks. 

**Limitations and future work** For multivariate datasets, TiViT processes the signal from each channel independently and simply concatenates the representations prior to classification. Future research could explore more sophisticated techniques for capturing inter-channel dependencies. Similarly, the joint classification of TiViT and TSFMs is currently limited to the concatenation of their representations and could be further enhanced by learning a fusion strategy. While our study focused on evaluating the representations learned by TSFMs and ViTs through linear classification, subsequent work could unfreeze the ViT backbone and investigate the potential of finetuning TiViT. 

## **Acknowledgments and Disclosure of Funding** 

This work was partially funded by the ERC (853489 - DEXIM) and the Alfried Krupp von Bohlen und Halbach Foundation, which we thank for their generous support. The authors gratefully acknowledge the scientific support and resources of the AI service infrastructure _LRZ AI Systems_ provided by the Leibniz Supercomputing Centre (LRZ) of the Bavarian Academy of Sciences and Humanities (BAdW), funded by Bayerisches Staatsministerium für Wissenschaft und Kunst (StMWK). 

## **References** 

- [1] Ralph G. Andrzejak, Klaus Lehnertz, Florian Mormann, Christoph Rieke, Peter David, and Christian E. Elger. Indications of nonlinear deterministic and finite-dimensional structures in time series of brain electrical activity: Dependence on recording region and brain state. _Physical Review E_ , 64(6):061907, 2001. 

- [2] Davide Anguita, Alessandro Ghio, Luca Oneto, Xavier Parra, and Jorge L. Reyes-Ortiz. A public domain dataset for human activity recognition using smartphones. In _21st European Symposium on Artificial Neural Networks, Computational Intelligence and Machine Learning_ , pages 437–442, 2013. 

- [3] Abdul Fatir Ansari, Lorenzo Stella, Ali Caner Turkmen, Xiyuan Zhang, Pedro Mercado, Huibin Shen, Oleksandr Shchur, Syama Sundar Rangapuram, Sebastian Pineda Arango, Shubham Kapoor, Jasper Zschiegner, Danielle C. Maddix, Hao Wang, Michael W. Mahoney, Kari Torkkola, Andrew Gordon Wilson, Michael Bohlke-Schneider, and Bernie Wang. Chronos: Learning the language of time series. _Transactions on Machine Learning Research_ , 2024. 

- [4] Anthony Bagnall, Hoang Anh Dau, Jason Lines, Michael Flynn, James Large, Aaron Bostrom, Paul Southam, and Eamonn Keogh. The uea multivariate time series classification archive, 2018. _arXiv preprint arXiv:1811.00075_ , 2018. 

- [5] Sathya Kamesh Bhethanabhotla, Omar Swelam, Julien Siems, David Salinas, and Frank Hutter. Mamba4Cast: Efficient zero-shot time series forecasting with state space models. _arXiv preprint arXiv:2410.09385_ , 2024. 

- [6] Defu Cao, Furong Jia, Sercan O. Arik, Tomas Pfister, Yixiang Zheng, Wen Ye, and Yan Liu. TEMPO: Prompt-based generative pre-trained transformer for time series forecasting. In _The Twelfth International Conference on Learning Representations_ , 2024. 

- [7] Ching Chang, Wei-Yao Wang, Wen-Chih Peng, and Tien-Fu Chen. LLM4TS: Aligning pre-trained llms as data-efficient time-series forecasters. _ACM Transactions on Intelligent Systems and Technology_ , 16(3), 2025. 

10 

- [8] Mouxiang Chen, Lefei Shen, Zhuo Li, Xiaoyun Joy Wang, Jianling Sun, and Chenghao Liu. VisionTS: Visual masked autoencoders are free-lunch zero-shot time series forecasters. _arXiv preprint arXiv:2408.17253_ , 2024. 

- [9] Mehdi Cherti, Romain Beaumont, Ross Wightman, Mitchell Wortsman, Gabriel Ilharco, Cade Gordon, Christoph Schuhmann, Ludwig Schmidt, and Jenia Jitsev. Reproducible scaling laws for contrastive language-image learning. In _Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition_ , pages 2818–2829, 2023. 

- [10] Gari D. Clifford, Chengyu Liu, Benjamin Moody, Li-wei H. Lehman, Ikaro Silva, Qiao Li, Alistair E. Johnson, and Roger G. Mark. AF classification from a short single lead ECG recording: The PhysioNet/computing in cardiology challenge 2017. In _2017 Computing in Cardiology (CinC)_ , pages 1–4, 2017. 

- [11] Abhimanyu Das, Weihao Kong, Rajat Sen, and Yichen Zhou. A decoder-only foundation model for time-series forecasting. In _Proceedings of the 41st International Conference on Machine Learning_ , pages 10148–10167, 2024. 

- [12] Hoang Anh Dau, Anthony Bagnall, Kaveh Kamgar, Chin-Chia Michael Yeh, Yan Zhu, Shaghayegh Gharghabi, Chotirat Ann Ratanamahatana, and Eamonn Keogh. The ucr time series archive. _IEEE/CAA Journal of Automatica Sinica_ , 6(6):1293–1305, 2019. 

- [13] Jia Deng, Wei Dong, Richard Socher, Li-Jia Li, Kai Li, and Li Fei-Fei. ImageNet: A large-scale hierarchical image database. In _2009 IEEE Conference on Computer Vision and Pattern Recognition_ , pages 248–255, 2009. 

- [14] Satvik Dixit, Laurie M. Heller, and Chris Donahue. Vision language models are few-shot audio spectrogram classifiers. In _NeurIPS Audio Imagination Workshop_ , 2024. 

- [15] Teresa Dorszewski, Lenka Tˇetková, Robert Jenssen, Lars Kai Hansen, and Kristoffer Knutsen Wickstrøm. From colors to classes: Emergence of concepts in vision transformers. _arXiv preprint arXiv:2503.24071_ , 2025. 

- [16] Alexey Dosovitskiy, Lucas Beyer, Alexander Kolesnikov, Dirk Weissenborn, Xiaohua Zhai, Thomas Unterthiner, Mostafa Dehghani, Matthias Minderer, Georg Heigold, Sylvain Gelly, Jakob Uszkoreit, and Neil Houlsby. An image is worth 16x16 words: Transformers for image recognition at scale. In _International Conference on Learning Representations_ , 2021. 

- [17] Elena Facco, Maria d’Errico, Alex Rodriguez, and Alessandro Laio. Estimating the intrinsic dimension of datasets by a minimal neighborhood information. _Scientific Reports_ , 7:12140, 2017. 

- [18] Vasilii Feofanov, Songkang Wen, Marius Alonso, Romain Ilbert, Hongbo Guo, Malik Tiomoko, Lujia Pan, Jianfeng Zhang, and Ievgen Redko. Mantis: Lightweight calibrated foundation model for user-friendly time series classification. _arXiv preprint arXiv:2502.15637_ , 2025. 

- [19] Shanghua Gao, Teddy Koker, Owen Queen, Thomas Hartvigsen, Theodoros Tsiligkaridis, and Marinka Zitnik. UniTS: A unified multi-task time series model. In _Advances in Neural Information Processing Systems_ , pages 140589–140631, 2024. 

- [20] Aldo Glielmo, Iuri Macocco, Diego Doimo, Matteo Carli, Claudio Zeni, Romina Wild, Maria d’Errico, Alex Rodriguez, and Alessandro Laio. DADApy: Distance-based analysis of data-manifolds in python. _Patterns_ , 3(10):100589, 2022. 

- [21] Ary L. Goldberger, Luis A. N. Amaral, Leon Glass, Jeffrey M. Hausdorff, Plamen Ch. Ivanov, Roger G. Mark, Joseph E. Mietus, George B. Moody, Chung-Kang Peng, and H. Eugene Stanley. PhysioBank, PhysioToolkit, and PhysioNet: components of a new research resource for complex physiologic signals. _Circulation_ , 101(23):e215–e220, 2000. 

- [22] Mononito Goswami, Konrad Szafer, Arjun Choudhry, Yifu Cai, Shuo Li, and Artur Dubrawski. MOMENT: A family of open time-series foundation models. In _Proceedings of the 41st International Conference on Machine Learning_ , pages 16115–16152, 2024. 

- [23] Nate Gruver, Marc Finzi, Shikai Qiu, and Andrew Gordon Wilson. Large language models are zero shot time series forecasters. In _Advances in Neural Information Processing Systems_ , 2023. 

- [24] Kaiming He, Haoqi Fan, Yuxin Wu, Saining Xie, and Ross Girshick. Momentum contrast for unsupervised visual representation learning. In _Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition_ , pages 9729–9738, 2020. 

11 

- [25] Kaiming He, Xinlei Chen, Saining Xie, Yanghao Li, Piotr Dollár, and Ross Girshick. Masked autoencoders are scalable vision learners. In _Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognitio_ , pages 16000–16009, 2022. 

- [26] Minyoung Huh, Brian Cheung, Tongzhou Wang, and Phillip Isola. Position: The platonic representation hypothesis. In _Proceedings of the 41st International Conference on Machine Learning_ , pages 20617–20642, 2024. 

- [27] Gabriel Ilharco, Mitchell Wortsman, Ross Wightman, Cade Gordon, Nicholas Carlini, Rohan Taori, Achal Dave, Vaishaal Shankar, Hongseok Namkoong, John Miller, Hannaneh Hajishirzi, Ali Farhadi, and Ludwig Schmidt. OpenCLIP, 2021. Version 0.1. URL: `https://doi.org/10.5281/zenodo.5143773` . 

- [28] Ming Jin, Shiyu Wang, Lintao Ma, Zhixuan Chu, James Y Zhang, Xiaoming Shi, Pin-Yu Chen, Yuxuan Liang, Yuan-Fang Li, Shirui Pan, and Qingsong Wen. Time-LLM: Time series forecasting by reprogramming large language models. In _International Conference on Learning Representations_ , 2024. 

- [29] Bastiaan Kemp, Aeilko H. Zwinderman, Bert Tuk, Hilbert A. C. Kamphuisen, and Josefien J. L. Oberye. Analysis of a sleep-dependent neuronal feedback loop: the slow-wave microcontinuity of the EEG. _IEEE Transactions on Biomedical Engineering_ , 47(9):1185–1194, 2000. 

- [30] Christian Lessmeier, James K. Kimotho, Detmar Zimmer, and Walter Sextro. Condition monitoring of bearing damage in electromechanical drive systems by using motor current signals of electric motors: A benchmark data set for data-driven classification. _PHM Society European Conference_ , 3(1), 2016. 

- [31] Hongkang Li, Meng Wang, Sijia Liu, and Pin-Yu Chen. A theoretical understanding of shallow vision transformers: Learning, generalization, and sample complexity. In _International Conference on Learning Representations_ , 2023. 

- [32] Zekun Li, Shiyang Li, and Xifeng Yan. Time series as images: Vision transformer for irregularly sampled time series. In _Advances in Neural Information Processing Systems_ , pages 49187–49204, 2023. 

- [33] Chenguo Lin, Xumeng Wen, Wei Cao, Congrui Huang, Jiang Bian, Stephen Lin, and Zhirong Wu. NuTime: Numerically multi-scaled embedding for large-scale time-series pretraining. _arXiv preprint arXiv:2310.07402_ , 2023. 

- [34] Shengsheng Lin, Weiwei Lin, Wentai Wu, Haojun Chen, and Junjie Yang. SparseTSF: Modeling long-term time series forecasting with 1k parameters. In _Proceedings of the 41st International Conference on Machine Learning_ , pages 30211–30226, 2024. 

- [35] Jiayang Liu, Lin Zhong, Jehan Wickramasuriya, and Venu Vasudevan. uWave: Accelerometer-based personalized gesture recognition and its applications. In _2009 IEEE International Conference on Pervasive Computing and Communications_ , 2009. 

- [36] Xu Liu, Juncheng Liu, Gerald Woo, Taha Aksu, Yuxuan Liang, Roger Zimmermann, Chenghao Liu, Silvio Savarese, Caiming Xiong, and Doyen Sahoo. Moirai-MoE: Empowering time series foundation models with sparse mixture of experts. _arXiv preprint arXiv:2410.10469_ , 2024. 

- [37] Yong Liu, Haoran Zhang, Chenyu Li, Xiangdong Huang, Jianmin Wang, and Mingsheng Long. Timer: Generative pre-trained transformers are large time series models. In _Proceedings of the 41st International Conference on Machine Learning_ , pages 32369–32399, 2024. 

- [38] Jingchao Ni, Ziming Zhao, ChengAo Shen, Hanghang Tong, Dongjin Song, Wei Cheng, Dongsheng Luo, and Haifeng Chen. Harnessing vision models for time series analysis: A survey. _arXiv preprint arXiv:2502.08869_ , 2025. 

- [39] Yuqi Nie, Nam H Nguyen, Phanwadee Sinthong, and Jayant Kalagnanam. A time series is worth 64 words: Long-term forecasting with transformers. In _International Conference on Learning Representations_ , 2023. 

- [40] Robert Thomas Olszewski. _Generalized feature extraction for structural pattern recognition in time-series data_ . PhD thesis, Carnegie Mellon University, 2001. 

- [41] Maxime Oquab, Timothée Darcet, Théo Moutakanni, Huy V. Vo, Marc Szafraniec, Vasil Khalidov, Pierre Fernandez, Daniel HAZIZA, Francisco Massa, Alaaeldin El-Nouby, Mido Assran, Nicolas Ballas, Wojciech Galuba, Russell Howes, Po-Yao Huang, Shang-Wen Li, Ishan Misra, Michael Rabbat, Vasu Sharma, Gabriel Synnaeve, Hu Xu, Herve Jegou, Julien Mairal, Patrick Labatut, Armand Joulin, and Piotr Bojanowski. DINOv2: Learning robust visual features without supervision. _Transactions on Machine Learning Research_ , 2024. 

12 

- [42] Alec Radford, Jong Wook Kim, Chris Hallacy, Aditya Ramesh, Gabriel Goh, Sandhini Agarwal, Girish Sastry, Amanda Askell, Pamela Mishkin, Jack Clark, Gretchen Krueger, and Ilya Sutskever. Learning transferable visual models from natural language supervision. In _Proceedings of the 38th International Conference on Machine Learning_ , pages 8748–8763, 2021. 

- [43] Kashif Rasul, Arjun Ashok, Andrew Robert Williams, Hena Ghonia, Rishika Bhagwatkar, Arian Khorasani, Mohammad Javad Darvishi Bayazi, George Adamopoulos, Roland Riachi, Nadhir Hassen, Marin Biloš, Sahil Garg, Anderson Schneider, Nicolas Chapados, Alexandre Drouin, Valentina Zantedeschi, Yuriy Nevmyvaka, and Irina Rish. Lag-Llama: Towards foundation models for probabilistic time series forecasting. _arXiv preprint arXiv:2310.08278_ , 2024. 

- [44] Christoph Schuhmann, Romain Beaumont, Richard Vencu, Cade W Gordon, Ross Wightman, Mehdi Cherti, Theo Coombes, Aarush Katta, Clayton Mullis, Mitchell Wortsman, Patrick Schramowski, Srivatsa R Kundurthy, Katherine Crowson, Ludwig Schmidt, Robert Kaczmarczyk, and Jenia Jitsev. LAION-5B: An open large-scale dataset for training next generation image-text models. _Advances in Neural Information Processing Systems_ , pages 25278–25294, 2022. 

- [45] Michael Tschannen, Alexey Gritsenko, Xiao Wang, Muhammad Ferjad Naeem, Ibrahim Alabdulmohsin, Nikhil Parthasarathy, Talfan Evans, Lucas Beyer, Ye Xia, Basil Mustafa, Olivier Hénaff, Jeremiah Harmsen, Andreas Steiner, and Xiaohua Zhai. SigLIP 2: Multilingual vision-language encoders with improved semantic understanding, localization, and dense features. _arXiv preprint arXiv:2502.14786_ , 2025. 

- [46] Lucrezia Valeriani, Diego Doimo, Francesca Cuturello, Alessandro Laio, Alessio Ansuini, and Alberto Cazzaniga. The geometry of hidden representations of large transformer models. In _Advances in Neural Information Processing Systems_ , pages 51234–51252, 2023. 

- [47] Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N Gomez, Łukasz Kaiser, and Illia Polosukhin. Attention is all you need. _Advances in Neural Information Processing Systems_ , pages 5998–6008, 2017. 

- [48] Yihang Wang, Yuying Qiu, Peng Chen, Kai Zhao, Yang Shu, Zhongwen Rao, Lujia Pan, Bin Yang, and Chenjuan Guo. ROSE: Register assisted general time series forecasting with decomposed frequency learning. _arXiv preprint arXiv:2405.17478_ , 2024. 

- [49] Haixu Wu, Tengge Hu, Yong Liu, Hang Zhou, Jianmin Wang, and Mingsheng Long. TimesNet: Temporal 2d-variation modeling for general time series analysis. In _International Conference on Learning Representations_ , 2023. 

- [50] Zhifeng Xie, Shengye Yu, Qile He, and Mengtian Li. SonicVisionLM: Playing sound with vision language models. In _Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition_ , pages 26866–26875, 2024. 

- [51] Hao Xue and Flora D. Salim. PromptCast: A new prompt-based learning paradigm for time series forecasting. _IEEE Transactions on Knowledge and Data Engineering_ , 36(11):6851–6864, 2024. 

- [52] Xiaohua Zhai, Basil Mustafa, Alexander Kolesnikov, and Lucas Beyer. Sigmoid loss for language image pre-training. In _2023 IEEE/CVF International Conference on Computer Vision_ , pages 11941–11952, 2023. 

- [53] Kai Zhang, Rong Zhou, Eashan Adhikarla, Zhiling Yan, Yixin Liu, Jun Yu, Zhengliang Liu, Xun Chen, Brian D. Davison, Hui Ren, Jing Huang, Chen Chen, Yuyin Zhou, Sunyang Fu, Wei Liu, Tianming Liu, Xiang Li, Yong Chen, Lifang He, James Zou, Quanzheng Li, Hongfang Liu, and Lichao Sun. A generalist vision–language foundation model for diverse biomedical tasks. _Nature Medicine_ , pages 3129–3141, 2024. 

- [54] Tian Zhou, Peisong Niu, Liang Sun, and Rong Jin. One fits all: Power general time series analysis by pretrained lm. In _Advances in Neural Information Processing Systems_ , volume 36, pages 43322–43355, 2023. 

13 

## **Appendix** 

In Section A, we summarize the theoretical analysis of Li et al. [31] on learning and generalization for Vision Transformers and detail our proof of label relevance for 2D patching. In Section B, we describe the model and pretraining setup used in our comparison of 1D and 2D patching for Transformers. In Section C, we further analyze the size and type of TiViT backbones. In Section D, we provide the benchmark results for each dataset from the UCR and UEA archive. Finally, we discuss the broader impacts of our work in Section E. 

## **A Details on the theoretical analysis** 

We first review the shallow ViT and data model introduced by Li et al. [31] in their theoretical analysis of training a ViT. Their Theorem A.1 shows that the sample complexity for ViTs to achieve a zero generalization error is inversely correlated with the fraction of label-relevant tokens. Building on this insight, we provide a detailed proof of our Proposition 1 from the main paper, showing that 2D patching can increase the number of label-relevant tokens compared to 1D patching. We further illustrate our Proposition 1 with various examples of time series and their corresponding 2D representations. 

## **A.1 Background** 

**Model and setup** Following the setup of Li et al. [31], we study a binary classification problem with _N_ training samples _{_ ( _**X**[n] , y[n]_ ) _}[N] n_ =1[.][Each input] _**[ X]**[n][∈]_[R] _[d][×][L]_[contains] _[ L]_[ tokens] _[ {]_ _**[x]**[n]_ 1 _[, . . . ,]_ _**[ x]**[n] L[}]_[.] Labels _y[n] ∈{±_ 1 _}_ are determined by majority vote over discriminative tokens. A simplified Vision Transformer (ViT) [16] model is defined as: 

**==> picture [312 x 27] intentionally omitted <==**

where _ψ_ = ( _**A**_ = _{_ _**a**_ ( _l_ ) _}l,_ _**W** O,_ _**W** V ,_ _**W** K,_ _**W** Q_ ) are trainable parameters. The empirical risk minimization problem is: 

**==> picture [200 x 30] intentionally omitted <==**

Training uses mini-batch SGD with fixed output layer weights _**A**_ , following standard NTK initialization practices. 

**Data model** Tokens _**x**[n] l_[are noisy versions of] _[ M]_[patterns] _[ {]_ _**[µ]**_[1] _[, . . . ,]_ _**[ µ]**[M][}]_[, where] _**[ µ]**_[1] _[,]_ _**[ µ]**_[2][are dis-] criminative. Label _y[n]_ depends on majority vote over tokens closest to _**µ**_ 1 _/_ _**µ**_ 2. Noise level _τ_ satisfies _τ < κ/_ 4, with _κ −_ 4 _τ_ = Θ(1). 

**Generalization of ViT** We now recap the main results from Li et al. [31] from which we derive our result, along with the main notations in Table A1. 

**Assumption** (Initial Model Conditions, [31]) **.** _Initial weights_ _**W** V_[(0)] _[,]_ _**[ W]**_[ (0)] _K[,]_ _**[ W]**_[ (0)] _Q satisfy: ∥_ _**W** V_[(0)] _**[µ]**[j][−]_ _**[p]**[j][∥≤][σ,] ∥_ _**W** K_[(0)] _**[µ]**[j][−]_ _**[q]**[j][∥≤][δ,] ∥_ _**W** Q_[(0)] _**[µ]**[j][−]_ _**[r]**[j][∥≤][δ,] for orthonormal bases P, Q, R and σ_ = _O_ (1 _/M_ ) _, δ <_ 1 _/_ 2 _._ 

**Theorem** (Generalization of ViT, [31]) **.** _Under Assumption 1, with sufficient model width m_ ≳ _ϵ[−]_[2] _M_[2] log _N , fraction_ 

**==> picture [148 x 13] intentionally omitted <==**

_and sample size_ 

**==> picture [178 x 14] intentionally omitted <==**

_SGD achieves zero generalization error after_ 

**==> picture [158 x 25] intentionally omitted <==**

_iterations._ 

14 

|Notation|Description|
|---|---|
|_α∗_|Fraction of label-relevant tokens|
|_σ, δ, τ_|Initialization/token noise parameters|
|_κ_|Minimum pattern distance|
|_M_|Total number of patterns|



Table A1: Key Notations 

**Proposition** (Generalization without Self-Attention, [31]) **.** _Without self-attention, achieving zero error requires N ≥_ Ω �( _α∗_ ( _α∗ − σ − τ_ )) _[−]_[2][�] _, demonstrating ViT’s sample complexity reduction by_ 1 _/α∗_[2] _[.]_ 

## **A.2 Proof of label relevance in 2D patches** 

We remind Proposition 1 from the main paper and provide a detailed proof. 

**Proposition 1.** _For an arbitrary_ _**µ**_ 1 _,_ _**µ**_ 2 _∈_ R _[k] , let_ _**t**_ = [ _**x**_ 1 _**x**_ 2 _· · ·_ _**x** k_ ] _[⊤] ∈_ R _[T] where ∀i ∈_ [ _k_ ] _,_ _**x** i ∈_ R _[k] and either_ _**x** i_ = _**µ**_ 1 _or_ _**x** i_ = _**µ**_ 2 _with_ _**µ**_ 2 _being a label-relevant pattern. Let |{i_ : _**x** i_ = _**µ**_ 2 _}|_ = _n[′] and assume that_ 2 _**x**[′] ·_ ( _**µ**_ 1 _−_ _**µ**_ 2) _≤||_ _**µ**_ 1 _||_[2] _−||_ _**µ**_ 2 _||_[2] _whenever |{i_ : _x[′] i[∈]_ _**[µ]**_[2] _[}| ≥] √k. Then, it holds that_ 

**==> picture [72 x 22] intentionally omitted <==**

_and the inequality is strict if n[′] mod √k >_ 0 _._ 

_Proof._ For a token _**x**[′][n]_ to be label-relevant (aligned with _**µ**_ 2), it must satisfy: 

**==> picture [112 x 11] intentionally omitted <==**

Expanding both sides, we have that: 

**==> picture [252 x 13] intentionally omitted <==**

Regrouping the terms gives us the desired condition: 

**==> picture [275 x 12] intentionally omitted <==**

Recall that _n[′]_ denotes the number of segments of _**µ**_ 2 in time series _**t**_ . Each such segment spans _√k_ tokens, contributing at least _√k_ elements to each of them. Under the assumption of the proposition, it implies (1) and makes each of these _√k_ tokens label-relevant. 

We now need to carefully consider how the _**µ**_ 2 segments can be placed within _**t**_ to understand how many tokens become label-relevant thanks to each _**µ**_ 2. We consider two cases: 1) _n[′]_ = _c√k_ for some _c ∈_ N satisfying _n[′] ∈_ (0 _, k_ ], and 2) _n[′]_ = _c√k_ + _b_ for some _a, b ∈_ N, _√k > b >_ 0 such that _n[′] ∈_ (0 _, k_ ]. In the first case, _α∗_[1D] = _c√k/k_ . In the case of 2D patching, in the worst case, _**µ**_ 2 segments can be placed such that they will contribute to _c√k_ tokens. In this case, _α∗_[2D] _[≥][c] √k/k_ and _α∗_[1D] _[≤][α] ∗_[2D][.][If] _[ n][′]_[is not a multiple of] _√k_ , the same analysis applies for the _c√k_ segments of _**µ**_ 2. To account for the remainder _b_ , we note that for any _b >_ 0, in 2D case, it adds _√k_ label-relevant tokens to the fraction _α∗_[2D][so that] _[ α] ∗_[2D] _≥[c]_ ~~_√_~~ _kk_ + ~~_√_~~ _k_ . In the case of 1D patching, _α∗_[1D] = _[c]_ ~~_√_~~ _kk_ + _b_ . Given that _b < √k_ , this concludes the proof. 

## **A.3 Additional illustrations of Proposition 1** 

To illustrate the benefits of 2D modeling and patching, we present several examples of time series in Figure A1. We define _**µ**_ 1 using functions such as log, cosine, and sine. We then set _**µ**_ 2 = **1** _k_ , _n[′]_ = 3 and randomly shuffle _**µ**_ 1 and _**µ**_ 2 segments within the generated input time series. 

15 

**==> picture [375 x 569] intentionally omitted <==**

**----- Start of picture text -----**<br>
Example time serie<br>2D patching<br>(label-relevant tokens=4)<br>1<br>2<br>0 10 20 30 40 50 60 70 80 3<br>4<br>5<br>1D patching (label-relevant tokens=3)<br>6<br>7<br>8<br>0 10 20 30 40 50 60 70 80 9<br>1 2 3 4 5 6 7 8 9<br>Example time serie<br>2D patching<br>(label-relevant tokens=6)<br>1<br>2<br>0 10 20 30 40 50 60 70 80<br>3<br>4<br>5<br>1D patching (label-relevant tokens=3)<br>6<br>7<br>8<br>0 10 20 30 40 50 60 70 80 9<br>1 2 3 4 5 6 7 8 9<br>Example time serie<br>0 10 20 30 40 50 60 70 80<br>1D patching (label-relevant tokens=3)<br>0 10 20 30 40 50 60 70 80<br>Example time serie 2D patching<br>(label-relevant tokens=4)<br>1<br>2<br>0 10 20 30 40 50 60 70 80 3<br>4<br>5<br>1D patching (label-relevant tokens=3) 6<br>7<br>8<br>0 10 20 30 40 50 60 70 80 9<br>1 2 3 4 5 6 7 8 9<br>**----- End of picture text -----**<br>


Figure A1: Illustration of Proposition 1 on more generated time series. In each example considered, 2D patching is more beneficial due the higher number of label-relevant tokens. 

16 

|Dataset|Number of examples|Prop. of taken examples|
|---|---|---|
|ECG|20835|45_._7%|
|EMG|163|100%|
|Epilepsy|11480|100%|
|FD-A|10912|100%|
|FD-B|13619|100%|
|Gesture|1320|100%|
|HAR|20835|78_._7%|
|SleepEEG|20836|4_._5%|



Table A2: Data used to pretrain Transformers for comparison of 1D and 2D patching. 

## **B Details on the comparison of 1D and 2D patching for Transformers** 

## **B.1 Architecture and pretraining** 

To evaluate the effect of 1D versus 2D patching on representations learned by Transformers, we fix the Transformer architecture and pretraining strategy, and only change the patching approach for generating input tokens. We adopt the setup of Feofanov et al. [18] since their Transformer block implementation (ViTUnit class here) for time series classification is similar to the classical ViT. Specifically, the model comprises 6 Transformer layers, each with 8 attention heads and an embedding dimension of 256. 

For pretraining, we employ contrastive learning following [18, 24]. The augmentation technique to generate positive pairs is RandomCropResize with a crop rate varying within [0% _,_ 20%]. All time series are resized to a fixed length _T_ = 512 using interpolation. 

We examine both non-overlapping and overlapping patches following [22, 39]. For non-overlapping 1D patching, we generate 32 patches of size 16. For non-overlapping 2D patching, we first arrange the 1D patches in a matrix of size 32 _×_ 16 and then extract 32 patches of size 2 _×_ 8. After flattening, we obtain 32 patches of size 16, similar to the 1D setting, but semantically different. For overlapping 1D patching, we apply a stride of 8, which yields 64 patches of size 16. For overlapping 2D patching, we rearrange these 1D patches again in a matrix of size 64 _×_ 16 and then extract 32 patches of size 4 _×_ 8. Flattening yields 32 patches of size 32. 

## **B.2 Dataset** 

To pretrain the different models, we first generate a pretraining dataset from publicly available datasets that are not part of the evaluation benchmark. In detail, we consider a concatenation of the following datasets: ECG [10], EMG [21], Epilepsy [1], FD-A and FD-B [30], Gesture [35], HAR [2], SleepEEG [29]. To reduce computation time, we construct a subset of the full dataset containing 100 000 samples, with a sufficiently balanced distribution across the individual source datasets. We give more details in Table A2 on how many samples were taken from each dataset to form the pretraining corpus. 

17 

**==> picture [238 x 160] intentionally omitted <==**

**----- Start of picture text -----**<br>
81.0<br>80.5<br>80.0<br>79.5<br>79.0<br>CLIP<br>78.5 DINOv2<br>SigLIP 2<br>78.0<br>0.0 0.2 0.4 0.6 0.8 1.0<br>Overlap<br>Validation accuracy<br>**----- End of picture text -----**<br>


Figure A2: Effect of patch overlap on the classification accuracy of TiViT with different backbones. 

|Model<br># Layers|Average of tokens<br>Layer<br>Acc|CLS token<br>Layer<br>Acc|
|---|---|---|
|TiViT-DINOv2<br>25<br>TiViT-SigLIP 2<br>28<br>TiViT-CLIP<br>33|15<br>80.0<br>10<br>80.6<br>14<br>**81.3**|17<br>79.1<br>14<br>71.7<br>18<br>78.6|



Table A3: Linear classification accuracy of TiViT on the UCR dataset with different ways of aggregating the hidden representations per layer. We report the total number of layers including the output layer and the index of the best performing layer starting from 0. 

## **C Additional analysis on TiViT** 

## **C.1 Patch size and overlap** 

In Section 4.2, we analyze the time series-to-image transformation for TiViT-CLIP and show that a patch size _P_ = _√T_ and a stride _S_ = 10 _[P]_[yields high classification accuracy for any time series of] length _T_ . Figure A2 displays the effect of patch overlap for TiViT with CLIP, DINOv2, and SigLIP 2 backbones while fixing the patch size at _P_ = _√T_ . All versions of TiViT achieve high classification accuracy when utilizing an overlap of 0.9 (corresponding to stride _S_ = 10 _[P]_[).] 

## **C.2 Aggregation of hidden token representations** 

As described in Section 3.2, we obtain a single embedding for each time series by averaging the ViT hidden representations in a particular layer. We now evaluate the performance of TiViT when using the CLS token from each layer instead. Table A3 compares the linear classification performance on the UCR dataset using either the CLS token or the mean of all tokens. To ensure a fair comparison, we determine the best performing layer for each approach based on the validation accuracy. Across all backbones, the CLS token consistently results in lower test accuracy, confirming our choice to use the mean hidden representation in TiViT. Interestingly, the best performing CLS tokens appear in later layers compared to the best performing mean tokens. Therefore, utilizing the mean representations does not only enhance classification accuracy, but also reduce computational cost. 

## **C.3 Intrinsic dimension and principal components of hidden representations** 

The intrinsic dimension quantifies the minimum number of variables required to represent a local neighborhood of samples in the representation space. To estimate the intrinsic dimension, the TWONN estimator introduced by Facco et al. [17] leverages the distance of each data point to its first and second nearest neighbor. As noted by the authors, a larger number of data points reduces the average distance to the second neighbor, and thus increases the intrinsic dimension. To mitigate this effect, 

18 

|Architecture|Layer (total number)|Parameters|Accuracy|
|---|---|---|---|
|ViT-B/32|8 (13)|52 M|79.8|
|ViT-B/16|6 (13)|36 M|80.8|
|ViT-L/14|10 (24)|178 M|80.3|
|ViT-H/14|14 (32)|257 M|**81.3**|



Table A4: Linear classification of TiViT-CLIP with varying size of the ViT backbone. For each model, we report the test accuracy on the UCR dataset achieved with the best performing hidden layer representation and the number of parameters up to this layer. 

**==> picture [390 x 99] intentionally omitted <==**

**----- Start of picture text -----**<br>
16 16 16<br>14 14 14<br>12 12 12<br>10 10<br>10<br>N 8 N 8 N<br>8 N/2 N/2 N/2<br>6 N/4N/8 6 N/4N/8 6 N/4N/8<br>0.0 0.2 0.4 0.6 0.8 1.0 0.0 0.2 0.4 0.6 0.8 1.0 0.0 0.2 0.4 0.6 0.8 1.0<br>Relative layer depth Relative layer depth Relative layer depth<br>(a) TiViT-CLIP (b) TiViT-DINOv2 (c) TiViT-SigLIP 2<br>Intrinsic dimension Intrinsic dimension Intrinsic dimension<br>**----- End of picture text -----**<br>


Figure A3: Intrinsic dimension of hidden representations per layer from CLIP, DINOv2, and SigLIP computed for subsamples of the dataset in _{N ,[N]_ 2 _[,][N]_ 4 _[,][N]_ 8 _[}]_[.] 

they propose to subsample the dataset. Given a dataset of size _N_ , we report the intrinsic dimension for _[N]_[In Figure A3, we] 4[subsamples in the main paper, which is in line with Valeriani et al.][ [46]][.] compare the intrinsic dimension of average representations from hidden layers using _N_ , _[N]_ 2[,] _[N]_ 4[, and] _N_ 8[samples for estimation.][The layer with the highest intrinsic dimension, which is central to our] analysis, remains the same regardless of the subsampling ratio. 

Since the intrinsic dimension only characterizes the local geometry of the representation space, we further provide a global analysis using principal components. Specifically, in Figure A4, we determine the number of principal components that are necessary to cover 95% of the variance in the data. For DINOv2, we observe a peak in the number of principal components in the middle layers that corresponds to the layers achieving the best classification accuracy. Interestingly, CLIP and SigLIP 2 exhibit two peaks in the number of principal components across the layers. The middle-layers corresponding to the first peak yield the highest time series classification accuracy. 

**==> picture [238 x 157] intentionally omitted <==**

**----- Start of picture text -----**<br>
140<br>120<br>100<br>80<br>60<br>40<br>CLIP<br>20 DINOv2<br>SigLIP 2<br>0.0 0.2 0.4 0.6 0.8 1.0<br>Relative layer depth<br>Number of principal components<br>**----- End of picture text -----**<br>


Figure A4: Number of principal components necessary to cover 95% of variance in the ViT representations per layer averaged across UCR datasets. 

19 

|Architecture<br># Layers|Average of tokens<br>Layer<br>Acc|CLS token<br>Layer<br>Acc|
|---|---|---|
|MAE Base<br>13<br>MAE Large<br>25<br>MAE Huge<br>33|8<br>72.7<br>14<br>74.3<br>20<br>75.9|9<br>73.8<br>18<br>75.6<br>20<br>**76.7**|



Table A5: Linear classification accuracy of TiViT with varying MAE backbone size and aggregation of hidden representations per layer. We report the total number of layers including the output layer and the index of the best performing layer starting from 0. 

**==> picture [238 x 156] intentionally omitted <==**

**----- Start of picture text -----**<br>
20<br>18<br>16<br>14<br>12<br>10<br>8 MAE Base<br>MAE Large<br>6 MAE Huge<br>0.0 0.2 0.4 0.6 0.8 1.0<br>Relative layer depth<br>Intrinsic dimension<br>**----- End of picture text -----**<br>


Figure A5: Intrinsic dimensionality of CLS tokens per MAE layer averaged across UCR datasets. 

## **C.4 Size of ViT backbone** 

We report the performance of TiViT with CLIP ViT-H backbone in Section 4.3 of the main paper. Table A4 provides a detailed analysis of how the performance of TiViT varies with the size of the ViT backbone, including ViT-B (with two patch sizes), ViT-L, and ViT-H. Remarkably, with only 6 Transformer layers from ViT-B, TiViT achieves an accuracy of 80.8%. While matching the number of Transformer layers in Mantis, TiViT surpasses Mantis (80.1%) in classification accuracy. However, the hidden dimensionality is higher for the ViT-B backbone used in TiViT. By utilizing a larger backbone, specifically 14 hidden layers of ViT-H/14, we achieve the highest accuracy of 81.3%, significantly outperforming conventional TSFMs. 

## **C.5 Masked autoencoder backbone** 

In the main paper, we analyze the reusability of ViT backbones from CLIP [42, 44], DINOv2 [41], and SigLIP 2 [45] in time series classification. In contrast, Chen et al. [8] repurpose Masked Autoencoders (MAEs) [25] for time series forecasting. To enable a direct comparison, we now utilize the hidden representations of MAE Base, Large, and Huge in time series classification. 

Our analysis in Table A5 shows that for MAEs using the CLS token yields better performance in time series classification than averaging token representations. Moreover, Table A5 presents a comparison across MAEs of different sizes, showing that larger backbones consistently achieve higher accuracy. Different from contrastively pretrained models, summarized in Table 3 of the main paper, the best representations for time series classification with MAE lie in later layers. We further observe that the hidden representations of the later MAE layers up to the output layer perform similar in time series classification, while there is a significant gap between hidden representations and output representations for TiViT-CLIP (see Figure 5a in the main paper). Figure A5 illustrates the intrinsic dimension of the CLS tokens per layer averaged across the UCR datasets. We observe that the intrinsic dimension increases up to 60% of the layer depth, while the later layers mostly exhibit a similar intrinsic dimension, explaining their similar classification performance. 

20 

**==> picture [397 x 156] intentionally omitted <==**

**----- Start of picture text -----**<br>
83.0 1.0<br>CLIP 81.3 82.0 83.0 82.5 82.5 CLIP 1.000 0.484 0.338 0.321 0.9<br>82.0 0.8<br>DINOv2 82.0 80.0 82.2 81.8 81.5 DINOv2 0.484 1.000 0.323 0.296 0.7<br>81.0<br>0.6<br>Mantis 83.0 82.2 80.1 81.5 80.5 Mantis 0.338 0.323 1.000 0.319<br>0.5<br>80.0<br>0.4<br>Moment 82.5 81.8 81.5 79.0 79.5 Moment 0.321 0.296 0.319 1.000<br>0.3<br>79.0<br>(a) Pairwise joint classification accuracy. (b) Pairwise alignment score (mutual kNN).<br>CLIP DINOv2 Mantis Moment CLIP DINOv2 Mantis Moment<br>Accuracy<br>Alignment Score<br>**----- End of picture text -----**<br>


Figure A6: The representations of frozen ViTs and TSFMs are concatenated and used in linear classification. Results are averaged over 128 datasets from the UCR benchmark. 

|Model|Accuracy|
|---|---|
|Moment|75.6|
|Mantis|77.5|
|TiViT|77.4|
|TiViT + Moment|79.4|
|TiViT + Mantis|**79.8**|



Table A6: Classification with random forest on the UCR dataset. 

It is worth noting that MAE has only been pretrained on ImageNet-1k [13] with 1.5 million samples, whereas CLIP has been pretrained on the significantly larger LAION-2B [44] dataset with 2 billion samples. We hypothesize that being exposed to a larger set of images during training enhances the capacity of a vision model to extract discriminative patterns from 2D time series representations. 

## **C.6 Classifiers** 

In most of our experiments, we employ a linear classifier (logistic regression) to evaluate the representations of TiViT and Mantis. In Section 4.5, we additionally assess zero-shot performance using a nearest centroid classifier. Here, we further adopt a random forest classifier following Feofanov et al. [18]. Table A6 presents the classification accuracy for TiViT and TSFMs under this evaluation protocol on the UCR dataset. We observe that TiViT performs on par with Mantis, and that combining the representation of both models achieves state-of-the-art classification performance. Feofanov et al. [18] have demonstrated that Mantis surpasses other TSFMs such as NuTime [33] when evaluated with a random forest classifier. This conclusion can now be extended to TiViT. 

## **C.7 Alignment and fusion of TiViT and TSFM representations** 

In Table 5 of our main paper, we report the alignment and joint classification accuracy for TiViT and TSFMs. Figure A6 is an additional visualization of the pairwise scores as heatmaps. 

21 

## **D Detailed results on UCR and UEA benchmarks** 

In the main paper, we report the average accuracy of TiViT and TSFM across 128 univariate datasets from the UCR archive and 27 multivariate datasets from the UEA archive. Here, we report the full linear classification benchmark with accuracy scores for Mantis, Moment, TiViT, and their combinations on each dataset. Table A7 presents the performance on the UCR dataset, while Table A8 reports the results on the UEA dataset. Additionally, Table A9 provides the mean rank of all five methods on both benchmarks. If multiple element share the same rank, we assign them the lowest rank in the group. 

Table A7: Classification accuracy for 128 univariate datasets from the UCR benchmark. We report the mean and standard deviation across three random seeds. 

|Dataset|Moment|Mantis|TiViT|TiViT + Moment|TiViT + Mantis|
|---|---|---|---|---|---|
|ACSF1|0.673_±_0.012|0.667_±_0.021|**0.777**_±_0.015|**0.777**_±_0.012|0.763_±_0.021|
|Adiac|0.731_±_0.003|0.728_±_0.010|0.695_±_0.017|**0.740**_±_0.005|0.714_±_0.003|
|AllGestureWiimoteX|0.680_±_0.004|0.666_±_0.007|0.653_±_0.016|**0.702**_±_0.002|0.673_±_0.019|
|AllGestureWiimoteY|0.711_±_0.024|0.699_±_0.007|0.715_±_0.010|0.733_±_0.013|**0.740**_±_0.010|
|AllGestureWiimoteZ|0.583_±_0.013|0.650_±_0.004|0.649_±_0.017|0.664_±_0.011|**0.667**_±_0.019|
|ArrowHead|0.804_±_0.012|0.745_±_0.007|0.806_±_0.045|**0.840**_±_0.023|0.825_±_0.035|
|BME|0.900_±_0.075|0.987_±_0.012|**0.998**_±_0.004|0.987_±_0.018|0.996_±_0.008|
|Beef|**0.756**_±_0.038|0.700_±_0.033|0.733_±_0.033|**0.756**_±_0.038|0.733_±_0.033|
|BeetleFly|0.833_±_0.029|0.900_±_0.000|0.900_±_0.050|0.883_±_0.029|**0.933**_±_0.029|
|BirdChicken|0.850_±_0.087|**0.933**_±_0.076|0.850_±_0.087|0.850_±_0.087|0.850_±_0.087|
|CBF|0.943_±_0.012|0.994_±_0.010|**0.999**_±_0.001|0.998_±_0.003|**0.999**_±_0.001|
|Car|0.817_±_0.000|0.794_±_0.051|0.794_±_0.010|0.806_±_0.025|**0.822**_±_0.025|
|Chinatown|0.966_±_0.009|0.962_±_0.003|0.965_±_0.009|**0.976**_±_0.012|0.970_±_0.007|
|ChlorineConcentration|0.723_±_0.001|0.643_±_0.004|0.721_±_0.011|**0.739**_±_0.016|0.737_±_0.009|
|CinCECGTorso|0.733_±_0.031|0.737_±_0.004|**0.895**_±_0.013|0.863_±_0.019|**0.895**_±_0.012|
|Coffee|**1.000**_±_0.000|**1.000**_±_0.000|**1.000**_±_0.000|**1.000**_±_0.000|**1.000**_±_0.000|
|Computers|0.712_±_0.036|0.735_±_0.021|0.748_±_0.016|**0.772**_±_0.024|0.767_±_0.012|
|CricketX|0.706_±_0.020|0.726_±_0.015|0.763_±_0.010|0.755_±_0.005|**0.766**_±_0.011|
|CricketY|0.693_±_0.018|0.732_±_0.017|0.767_±_0.011|**0.779**_±_0.007|0.777_±_0.011|
|CricketZ|0.740_±_0.016|0.721_±_0.009|0.773_±_0.015|0.779_±_0.012|**0.797**_±_0.017|
|Crop|0.709_±_0.003|0.695_±_0.001|0.673_±_0.003|**0.712**_±_0.002|0.707_±_0.003|
|DiatomSizeReduction|0.900_±_0.030|0.881_±_0.032|**0.938**_±_0.048|0.932_±_0.049|**0.938**_±_0.048|
|DistalPhalanxOutlineAgeGroup|0.743_±_0.011|**0.746**_±_0.017|0.715_±_0.004|0.724_±_0.011|0.700_±_0.011|
|DistalPhalanxOutlineCorrect|**0.762**_±_0.017|0.728_±_0.007|0.755_±_0.006|0.756_±_0.014|0.743_±_0.007|
|DistalPhalanxTW|0.643_±_0.004|**0.698**_±_0.007|0.652_±_0.027|0.688_±_0.011|0.640_±_0.007|
|DodgerLoopDay|0.467_±_0.031|**0.504**_±_0.014|0.475_±_0.022|0.500_±_0.033|0.496_±_0.031|
|DodgerLoopGame|0.720_±_0.051|0.749_±_0.008|0.768_±_0.045|0.756_±_0.053|**0.783**_±_0.040|
|DodgerLoopWeekend|**0.971**_±_0.000|0.964_±_0.000|0.957_±_0.000|0.969_±_0.004|**0.971**_±_0.000|
|ECG200|0.843_±_0.006|**0.853**_±_0.012|0.837_±_0.012|**0.853**_±_0.015|0.847_±_0.012|
|ECG5000|0.933_±_0.005|0.924_±_0.003|0.936_±_0.002|0.937_±_0.002|**0.939**_±_0.002|
|ECGFiveDays|0.957_±_0.007|0.977_±_0.004|0.983_±_0.001|**0.995**_±_0.001|0.986_±_0.001|
|EOGHorizontalSignal|0.561_±_0.008|0.562_±_0.018|0.603_±_0.014|0.644_±_0.015|**0.649**_±_0.006|
|EOGVerticalSignal|0.463_±_0.012|**0.507**_±_0.007|0.465_±_0.009|0.493_±_0.014|0.491_±_0.008|
|Earthquakes|**0.722**_±_0.034|0.719_±_0.007|0.707_±_0.015|0.717_±_0.032|**0.722**_±_0.029|
|ElectricDevices|0.631_±_0.008|0.701_±_0.003|**0.762**_±_0.002|0.744_±_0.005|0.751_±_0.002|
|EthanolLevel|**0.631**_±_0.010|0.439_±_0.010|0.579_±_0.023|0.614_±_0.007|0.583_±_0.012|
|FaceAll|0.733_±_0.014|**0.794**_±_0.010|0.745_±_0.007|0.747_±_0.004|0.766_±_0.006|
|FaceFour|0.784_±_0.041|**0.958**_±_0.007|0.777_±_0.093|0.811_±_0.046|0.879_±_0.046|
|FacesUCR|0.791_±_0.009|0.886_±_0.005|0.863_±_0.011|0.870_±_0.011|**0.902**_±_0.009|
|FiftyWords|0.727_±_0.021|0.740_±_0.013|0.747_±_0.011|0.767_±_0.006|**0.777**_±_0.012|
|Fish|0.947_±_0.003|0.958_±_0.007|0.949_±_0.006|0.958_±_0.012|**0.970**_±_0.009|
|FordA|0.914_±_0.003|0.911_±_0.002|0.909_±_0.004|**0.928**_±_0.005|0.914_±_0.005|
|FordB|0.800_±_0.005|0.769_±_0.002|**0.801**_±_0.004|0.796_±_0.011|0.795_±_0.005|
|FreezerRegularTrain|0.973_±_0.012|0.976_±_0.012|**0.995**_±_0.001|**0.995**_±_0.004|**0.995**_±_0.002|
|FreezerSmallTrain|0.840_±_0.012|0.870_±_0.020|**0.981**_±_0.004|0.970_±_0.008|0.980_±_0.005|
|Fungi|0.753_±_0.033|0.810_±_0.025|0.794_±_0.020|0.810_±_0.020|**0.815**_±_0.025|
|GestureMidAirD1|0.656_±_0.012|0.669_±_0.023|0.726_±_0.025|0.721_±_0.018|**0.756**_±_0.031|
|GestureMidAirD2|0.567_±_0.016|0.574_±_0.032|0.646_±_0.043|0.628_±_0.019|**0.669**_±_0.028|
|GestureMidAirD3|0.359_±_0.019|0.385_±_0.013|0.474_±_0.009|0.441_±_0.018|**0.479**_±_0.035|
|GesturePebbleZ1|0.893_±_0.015|0.911_±_0.003|0.891_±_0.003|0.924_±_0.010|**0.932**_±_0.007|
|GesturePebbleZ2|0.846_±_0.018|**0.905**_±_0.006|0.835_±_0.011|0.876_±_0.032|0.892_±_0.011|
|GunPoint|0.984_±_0.027|0.987_±_0.007|0.991_±_0.004|**0.993**_±_0.007|**0.993**_±_0.007|
|GunPointAgeSpan|0.980_±_0.008|**0.998**_±_0.002|0.997_±_0.000|0.995_±_0.002|0.997_±_0.000|
|GunPointMaleVersusFemale|**1.000**_±_0.000|0.999_±_0.002|**1.000**_±_0.000|**1.000**_±_0.000|**1.000**_±_0.000|
|GunPointOldVersusYoung|**1.000**_±_0.000|**1.000**_±_0.000|0.989_±_0.004|**1.000**_±_0.000|**1.000**_±_0.000|
|Ham|**0.752**_±_0.025|0.667_±_0.010|0.698_±_0.049|0.730_±_0.048|0.740_±_0.044|
|HandOutlines|0.930_±_0.007|0.931_±_0.006|0.936_±_0.004|**0.942**_±_0.006|0.931_±_0.004|
|Haptics|0.491_±_0.026|0.462_±_0.002|0.487_±_0.027|0.521_±_0.033|**0.523**_±_0.022|
|Herring|**0.698**_±_0.018|0.682_±_0.024|0.615_±_0.018|0.620_±_0.039|0.635_±_0.033|
|HouseTwenty|0.947_±_0.010|0.961_±_0.010|**0.980**_±_0.005|0.975_±_0.008|**0.980**_±_0.005|
|InlineSkate|0.364_±_0.019|0.334_±_0.021|0.393_±_0.008|**0.403**_±_0.005|0.396_±_0.008|
|InsectEPGRegularTrain|0.987_±_0.014|**1.000**_±_0.000|0.997_±_0.005|**1.000**_±_0.000|**1.000**_±_0.000|
|InsectEPGSmallTrain|0.953_±_0.008|**1.000**_±_0.000|0.985_±_0.008|0.981_±_0.014|**1.000**_±_0.000|



22 

|||Continuation of Table|A7|||
|---|---|---|---|---|---|
|Dataset|Moment|Mantis|TiViT|TiViT + Moment|TiViT + Mantis|
|InsectWingbeatSound|0.539_±_0.003|0.469_±_0.019|0.524_±_0.016|**0.553**_±_0.010|0.531_±_0.013|
|ItalyPowerDemand|**0.938**_±_0.005|0.911_±_0.007|0.928_±_0.015|0.937_±_0.013|0.928_±_0.014|
|LargeKitchenAppliances|0.859_±_0.005|0.820_±_0.010|0.880_±_0.012|**0.884**_±_0.014|0.874_±_0.009|
|Lightning2|0.760_±_0.041|0.781_±_0.025|0.820_±_0.000|**0.836**_±_0.016|**0.836**_±_0.033|
|Lightning7|0.836_±_0.036|0.749_±_0.021|0.836_±_0.014|**0.868**_±_0.008|0.845_±_0.008|
|Mallat|0.915_±_0.010|0.868_±_0.028|0.930_±_0.033|**0.957**_±_0.017|0.939_±_0.023|
|Meat|0.911_±_0.038|**0.939**_±_0.019|0.806_±_0.019|0.900_±_0.029|0.872_±_0.051|
|MedicalImages|0.731_±_0.003|0.705_±_0.024|0.741_±_0.011|**0.778**_±_0.009|0.762_±_0.013|
|MelbournePedestrian|**0.933**_±_0.004|0.908_±_0.006|0.860_±_0.005|0.930_±_0.005|0.920_±_0.006|
|MiddlePhalanxOutlineAgeGroup|0.481_±_0.028|**0.563**_±_0.042|0.552_±_0.023|0.530_±_0.023|0.550_±_0.014|
|MiddlePhalanxOutlineCorrect|0.813_±_0.028|**0.844**_±_0.007|0.784_±_0.019|0.795_±_0.019|0.818_±_0.019|
|MiddlePhalanxTW|0.515_±_0.019|0.455_±_0.019|**0.517**_±_0.004|0.498_±_0.004|0.509_±_0.014|
|MixedShapesRegularTrain|0.947_±_0.002|0.956_±_0.003|0.975_±_0.001|0.974_±_0.001|**0.978**_±_0.001|
|MixedShapesSmallTrain|0.876_±_0.011|0.897_±_0.010|0.944_±_0.006|0.935_±_0.006|**0.947**_±_0.009|
|MoteStrain|0.879_±_0.011|0.887_±_0.015|0.899_±_0.004|**0.922**_±_0.012|0.918_±_0.013|
|NonInvasiveFetalECGThorax1|0.918_±_0.001|0.799_±_0.004|0.890_±_0.008|**0.921**_±_0.005|0.887_±_0.002|
|NonInvasiveFetalECGThorax2|0.927_±_0.002|0.817_±_0.004|0.915_±_0.003|**0.933**_±_0.002|0.918_±_0.003|
|OSULeaf|0.920_±_0.009|0.902_±_0.006|**0.988**_±_0.007|0.986_±_0.005|0.985_±_0.002|
|OliveOil|0.889_±_0.019|**0.944**_±_0.019|0.700_±_0.033|0.856_±_0.019|0.789_±_0.051|
|PLAID|0.741_±_0.005|0.819_±_0.005|0.911_±_0.005|0.901_±_0.007|**0.929**_±_0.007|
|PhalangesOutlinesCorrect|**0.800**_±_0.004|0.796_±_0.006|0.789_±_0.005|**0.800**_±_0.012|0.794_±_0.005|
|Phoneme|0.276_±_0.014|0.294_±_0.013|0.377_±_0.008|0.377_±_0.009|**0.386**_±_0.011|
|PickupGestureWiimoteZ|0.760_±_0.040|0.807_±_0.012|0.853_±_0.042|0.840_±_0.060|**0.887**_±_0.042|
|PigAirwayPressure|0.117_±_0.017|0.579_±_0.012|0.535_±_0.011|0.474_±_0.007|**0.612**_±_0.032|
|PigArtPressure|0.750_±_0.019|0.811_±_0.015|0.798_±_0.024|0.808_±_0.021|**0.845**_±_0.024|
|PigCVP|0.723_±_0.018|**0.777**_±_0.012|0.670_±_0.028|0.734_±_0.012|**0.777**_±_0.007|
|Plane|**1.000**_±_0.000|**1.000**_±_0.000|**1.000**_±_0.000|**1.000**_±_0.000|**1.000**_±_0.000|
|PowerCons|0.930_±_0.012|0.941_±_0.017|0.898_±_0.006|**0.952**_±_0.014|0.915_±_0.003|
|ProximalPhalanxOutlineAgeGroup|0.800_±_0.015|**0.850**_±_0.014|0.837_±_0.007|0.833_±_0.010|0.837_±_0.012|
|ProximalPhalanxOutlineCorrect|0.875_±_0.010|**0.885**_±_0.005|0.861_±_0.008|0.877_±_0.002|0.875_±_0.005|
|ProximalPhalanxTW|**0.751**_±_0.013|0.727_±_0.013|0.740_±_0.007|0.738_±_0.010|0.740_±_0.010|
|RefrigerationDevices|0.520_±_0.023|0.517_±_0.014|**0.568**_±_0.019|0.552_±_0.023|0.564_±_0.029|
|Rock|0.640_±_0.087|0.607_±_0.110|0.833_±_0.099|0.807_±_0.095|**0.840**_±_0.106|
|ScreenType|0.477_±_0.018|0.465_±_0.013|0.523_±_0.012|0.542_±_0.019|**0.548**_±_0.006|
|SemgHandGenderCh2|0.742_±_0.010|0.877_±_0.010|0.877_±_0.008|0.866_±_0.013|**0.916**_±_0.010|
|SemgHandMovementCh2|0.414_±_0.019|0.657_±_0.012|0.547_±_0.005|0.533_±_0.007|**0.692**_±_0.009|
|SemgHandSubjectCh2|0.662_±_0.002|0.834_±_0.013|0.840_±_0.002|0.819_±_0.006|**0.884**_±_0.008|
|ShakeGestureWiimoteZ|0.907_±_0.031|0.907_±_0.012|0.840_±_0.035|**0.913**_±_0.012|0.867_±_0.012|
|ShapeletSim|0.963_±_0.006|0.924_±_0.008|**1.000**_±_0.000|**1.000**_±_0.000|**1.000**_±_0.000|
|ShapesAll|0.893_±_0.008|0.851_±_0.007|0.899_±_0.003|**0.915**_±_0.002|0.909_±_0.002|
|SmallKitchenAppliances|0.720_±_0.012|0.784_±_0.012|**0.815**_±_0.015|**0.815**_±_0.019|0.808_±_0.017|
|SmoothSubspace|0.891_±_0.020|**0.976**_±_0.004|**0.976**_±_0.014|0.967_±_0.007|**0.976**_±_0.010|
|SonyAIBORobotSurface1|0.829_±_0.015|**0.881**_±_0.027|0.845_±_0.021|0.840_±_0.020|0.854_±_0.019|
|SonyAIBORobotSurface2|0.829_±_0.032|0.876_±_0.032|0.901_±_0.028|0.904_±_0.044|**0.910**_±_0.024|
|StarLightCurves|0.969_±_0.001|0.969_±_0.000|0.974_±_0.001|**0.976**_±_0.001|**0.976**_±_0.001|
|Strawberry|**0.972**_±_0.002|0.959_±_0.003|0.958_±_0.002|0.968_±_0.010|0.964_±_0.004|
|SwedishLeaf|0.919_±_0.011|0.939_±_0.004|0.953_±_0.001|**0.960**_±_0.002|0.958_±_0.001|
|Symbols|0.965_±_0.006|0.984_±_0.002|**0.987**_±_0.000|0.986_±_0.000|0.986_±_0.001|
|SyntheticControl|0.967_±_0.006|0.989_±_0.004|0.999_±_0.002|0.996_±_0.004|**1.000**_±_0.000|
|ToeSegmentation1|0.953_±_0.022|**0.968**_±_0.013|0.923_±_0.009|0.950_±_0.015|0.952_±_0.008|
|ToeSegmentation2|0.897_±_0.016|**0.962**_±_0.008|0.913_±_0.016|0.913_±_0.009|0.923_±_0.008|
|Trace|**1.000**_±_0.000|**1.000**_±_0.000|**1.000**_±_0.000|**1.000**_±_0.000|**1.000**_±_0.000|
|TwoLeadECG|0.916_±_0.020|0.997_±_0.001|**1.000**_±_0.000|0.999_±_0.001|**1.000**_±_0.000|
|TwoPatterns|0.989_±_0.001|0.949_±_0.003|**0.998**_±_0.001|**0.998**_±_0.000|0.997_±_0.001|
|UMD|**0.993**_±_0.000|0.988_±_0.008|**0.993**_±_0.000|**0.993**_±_0.000|**0.993**_±_0.000|
|UWaveGestureLibraryAll|0.924_±_0.001|0.872_±_0.004|0.937_±_0.002|**0.948**_±_0.003|0.944_±_0.001|
|UWaveGestureLibraryX|0.793_±_0.003|0.778_±_0.009|0.825_±_0.002|0.836_±_0.005|**0.838**_±_0.003|
|UWaveGestureLibraryY|0.708_±_0.010|0.677_±_0.009|0.755_±_0.002|**0.765**_±_0.002|0.764_±_0.002|
|UWaveGestureLibraryZ|0.729_±_0.005|0.737_±_0.005|0.761_±_0.006|0.773_±_0.010|**0.788**_±_0.005|
|Wafer|0.992_±_0.002|0.996_±_0.000|**0.999**_±_0.000|**0.999**_±_0.000|**0.999**_±_0.000|
|Wine|**0.901**_±_0.028|0.833_±_0.037|0.673_±_0.057|0.759_±_0.037|0.759_±_0.032|
|WordSynonyms|0.644_±_0.017|0.623_±_0.016|0.643_±_0.017|**0.677**_±_0.020|0.675_±_0.028|
|Worms|0.749_±_0.033|0.697_±_0.037|0.753_±_0.047|**0.805**_±_0.022|0.784_±_0.067|
|WormsTwoClass|0.775_±_0.037|0.740_±_0.000|0.775_±_0.033|0.784_±_0.040|**0.805**_±_0.022|
|Yoga|0.833_±_0.008|0.771_±_0.014|0.819_±_0.005|**0.841**_±_0.006|0.838_±_0.006|
|||End of Table||||



23 

|Dataset|Moment|Mantis|TiViT|TiViT + Moment|TiViT + Mantis|
|---|---|---|---|---|---|
|ArticularyWordRecognition|0.988_±_0.002|**0.991**_±_0.002|0.977_±_0.003|0.977_±_0.003|0.974_±_0.005|
|BasicMotions|**1.000**_±_0.000|**1.000**_±_0.000|**1.000**_±_0.000|**1.000**_±_0.000|**1.000**_±_0.000|
|CharacterTrajectories|**0.982**_±_0.001|0.973_±_0.001|0.964_±_0.005|**0.982**_±_0.001|0.978_±_0.005|
|Cricket|**1.000**_±_0.000|0.986_±_0.000|**1.000**_±_0.000|**1.000**_±_0.000|**1.000**_±_0.000|
|DuckDuckGeese|**0.467**_±_0.081|0.433_±_0.023|0.393_±_0.081|0.413_±_0.064|0.433_±_0.050|
|ERing|0.895_±_0.022|0.905_±_0.025|0.975_±_0.014|0.977_±_0.006|**0.981**_±_0.007|
|EigenWorms|0.746_±_0.022|0.746_±_0.016|**0.911**_±_0.016|0.880_±_0.009|**0.911**_±_0.012|
|Epilepsy|**1.000**_±_0.000|0.990_±_0.004|**1.000**_±_0.000|**1.000**_±_0.000|**1.000**_±_0.000|
|EthanolConcentration|0.445_±_0.013|0.269_±_0.044|**0.485**_±_0.012|0.473_±_0.030|0.465_±_0.019|
|FaceDetection|0.584_±_0.007|0.592_±_0.006|0.598_±_0.004|0.584_±_0.007|**0.607**_±_0.005|
|FingerMovements|**0.633**_±_0.045|0.593_±_0.025|0.517_±_0.040|0.620_±_0.036|0.553_±_0.050|
|HandMovementDirection|**0.279**_±_0.051|0.212_±_0.021|0.275_±_0.016|0.257_±_0.036|0.257_±_0.027|
|Handwriting|0.296_±_0.018|**0.425**_±_0.013|0.307_±_0.034|0.340_±_0.002|0.385_±_0.021|
|Heartbeat|0.735_±_0.007|**0.800**_±_0.017|0.732_±_0.008|0.717_±_0.022|0.769_±_0.003|
|InsectWingbeat|0.231_±_0.012|**0.573**_±_0.017|0.355_±_0.008|0.332_±_0.018|0.443_±_0.020|
|JapaneseVowels|0.918_±_0.006|**0.978**_±_0.003|0.940_±_0.002|0.938_±_0.012|0.933_±_0.008|
|LSST|0.571_±_0.005|0.607_±_0.009|0.604_±_0.005|0.610_±_0.009|**0.652**_±_0.003|
|Libras|0.861_±_0.017|0.887_±_0.026|0.907_±_0.006|**0.922**_±_0.022|0.920_±_0.018|
|MotorImagery|0.530_±_0.026|**0.563**_±_0.012|**0.563**_±_0.049|0.560_±_0.044|0.553_±_0.042|
|NATOPS|0.900_±_0.029|**0.931**_±_0.014|0.869_±_0.006|0.889_±_0.006|0.878_±_0.006|
|PEMS-SF|0.705_±_0.029|**0.788**_±_0.029|0.709_±_0.084|0.763_±_0.044|0.742_±_0.087|
|PhonemeSpectra|0.186_±_0.004|0.272_±_0.006|0.245_±_0.007|0.265_±_0.007|**0.286**_±_0.008|
|RacketSports|0.829_±_0.007|**0.919**_±_0.004|0.846_±_0.010|0.871_±_0.008|0.879_±_0.027|
|SelfRegulationSCP1|0.762_±_0.010|0.825_±_0.022|0.858_±_0.008|0.840_±_0.003|**0.891**_±_0.010|
|SelfRegulationSCP2|0.509_±_0.031|0.491_±_0.018|**0.526**_±_0.038|0.506_±_0.017|0.517_±_0.020|
|SpokenArabicDigits|**0.981**_±_0.003|0.907_±_0.006|0.969_±_0.001|0.979_±_0.003|0.972_±_0.002|
|UWaveGestureLibrary|0.846_±_0.010|0.879_±_0.015|0.910_±_0.005|0.902_±_0.004|**0.919**_±_0.009|



Table A8: Classification accuracy for 27 multivariate datasets from the UEA benchmark. We report the mean and standard deviation across three random seeds. 

|Model|UCR|UEA|
|---|---|---|
|Moment|3.66|3.33|
|Mantis|3.44|2.85|
|TiViT_(Ours)_|2.97|2.85|
|TiViT + Moment_(Ours)_|2.16|2.63|
|TiViT + Mantis_(Ours)_|**1.92**|**2.22**|



Table A9: Mean rank of TiViT and TSFMs across datasets from the UCR and UEA archive. 

## **E Broader impacts** 

Since this paper presents foundational machine learning research, we do not see any direct societal risks. The broader impact of our work will depend on its specific application. 

We demonstrate that our method TiViT significantly improves classification accuracy. This advancement can be beneficial in healthcare where the analysis of physiological signals is crucial for early diagnosis and treatment or in industry where the accurate monitoring of sensor data enables predictive maintenance and reduces downtime. 

However, deep learning models including TiViT operate as black boxes with limited interpretability. In safety-critical domains or applications directly impacting humans, such models necessitate careful deployment and oversight. Further research into interpretability and human-in-the-loop frameworks is essential to make deep learning models trustworthy for real-world settings. 

24 

