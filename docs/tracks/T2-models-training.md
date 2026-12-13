# T2 Models & Training

문장이 토큰과 벡터로 바뀌고 Transformer가 다음 토큰의 확률을 계산하는 과정을 다룬다. 사전훈련과 미세조정에서는 무엇을 바꿔 모델을 훈련하는지, 정렬에서는 어떤 피드백으로 모델의 응답을 바꾸는지 살펴본다. 이미지 생성과 멀티모달 모델은 별도의 갈래다.

[Stanford CS336 2026년 봄 강의](../resources/courses/CS336-2026-spring.md#schedule)에서는 [다섯 과제](../resources/courses/CS336-2026-spring.md#assignments)를 통해 토크나이저와 Transformer를 직접 구현하고, GPU 성능 측정부터 수학 문제를 푸는 모델의 훈련까지 실험한다.

<a id="학습-목표"></a>

<a id="area-t2"></a>

## 세부 영역

- <a id="study-area-t2-1"></a>[T2.1 Model Architectures](T2-models-training/T2.1-model-architectures.md): 입력의 토큰화와 임베딩, Attention과 Transformer, 신경망 구조를 다룬다.
- <a id="study-area-t2-2"></a>[T2.2 Pretraining & Optimization](T2-models-training/T2.2-pretraining-optimization.md): 모델의 사전훈련과 최적화, 데이터와 연산 규모에 따른 성능 변화를 다룬다.
- <a id="study-area-t2-3"></a>[T2.3 Fine-Tuning & Distillation](T2-models-training/T2.3-adaptation-alignment.md) 시연으로 모델을 미세조정하고 교사의 출력으로 학생 모델을 훈련한다.
- <a id="study-area-t2-4"></a>[T2.4 Modality-Specific Models](T2-models-training/T2.4-modality-specific-models.md) 이미지, 음성, 그래프의 구조에 따라 입력을 표현하고 여러 모달리티의 표현을 정렬한다.
- <a id="study-area-t2-5"></a>[T2.5 Alignment & Reasoning](T2-models-training/T2.5-alignment-reasoning.md) 선호 응답 쌍과 검증 가능한 보상을 사용해 모델의 행동을 바꾸고 보상의 허점을 검사한다.
- <a id="study-area-t2-6"></a>[T2.6 Generative Modeling](T2-models-training/T2.6-generative-modeling.md) VAE, Normalizing Flow, GAN, 에너지 기반 모델과 확산 모델의 훈련 목표를 비교하고 Flow Matching의 속도장을 따라 새 표본을 만든다.

<a id="technology-map"></a>
<a id="세부-기술-지도"></a>

<details>
<summary>세부 기술 지도</summary>

![T2의 세부 영역과 소속 기술](../resources/maps/technology-map-t2.svg)

<a id="prerequisites"></a>

상자는 같은 세부 영역에 속한 기술을 묶는다. 각 영역에서 기술별 선수지식을 확인할 수 있다.

</details>

## 학습할 내용

각 주제의 실습은 작은 예제로 직접 풀 수 있다. 훈련 코드와 데이터셋을 사용하는 과제는 해당 주제의 강의 원문에서 확인한다.

<a id="study-t2-representations"></a>

<a id="study-content-representations"></a>

<a id="step-1-토큰화와-임베딩"></a>

### 토큰화와 임베딩

BPE는 말뭉치에서 자주 이웃하는 토큰 쌍을 하나로 합친다. 토큰의 ID가 정해지면 임베딩 행렬에서 그 ID에 해당하는 행을 꺼낸다. [같은 문자열을 두 어휘로 토큰화](../applications/modalities/language.md)하면 어휘에 따라 토큰 수가 어떻게 달라지는지 확인할 수 있다.

**로드맵 실습** 세 단어로 병합표를 만들고, 새 단어를 ID로 바꿨다가 원문으로 복원한다. 병합된 토큰의 임베딩도 찾는다. [병합표에서 임베딩까지](T2-models-training/T2.1-model-architectures.md#lab-bpe)

**원문에서 읽을 부분** CS336 2026 봄 A1에서 BPE 학습, 인코딩과 디코딩, 임베딩 조회를 차례로 읽는다. [A1 PDF 9쪽 train_bpe, 11쪽 tokenizer, 18쪽 embedding](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf)

- <a id="topic-t2-representations-unicode"></a>[Unicode, UTF-8과 Byte-level Tokenization](T2-models-training/T2.1-model-architectures.md#tech-tokenization)
- <a id="topic-t2-representations-bpe"></a>[Subword Tokenization과 BPE](T2-models-training/T2.1-model-architectures.md#tech-tokenization)
- <a id="topic-t2-representations-vocabulary"></a>[Vocabulary, Token ID와 인코딩 및 디코딩](T2-models-training/T2.1-model-architectures.md#tech-tokenization)
- <a id="topic-t2-representations-word-vectors"></a>[Word2vec, GloVe와 Word Embedding](T2-models-training/T2.1-model-architectures.md#tech-embeddings)
- <a id="topic-t2-representations-multilingual"></a>[다국어 토큰화와 언어별 토큰 비용](T2-models-training/T2.1-model-architectures.md#tech-tokenization)

<details>
<summary>개념 설명과 관련 강의 일정</summary>

[토큰화와 임베딩](T2-models-training/T2.1-model-architectures.md#content-representations)

- [CS 336 2026 봄: Assignment 1 Sections 1–2: BPE, Unicode encodings, subword tokenization, PDF 1, 3, 4, 5, 6, 7, 8, 9쪽](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf)
- [CS 224N 2026 겨울: Jan 8: Word Vectors](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/)
- [CME 295 2026 가을: Lecture 1: Transformers](https://cme295.stanford.edu/syllabus/)
- [CS 224N 2026 겨울: Feb 19: Tokenization and Multilinguality](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/)

</details>

<a id="study-t2-transformer"></a>

<a id="study-content-transformer"></a>

<a id="step-2-attention과-transformer"></a>

### Attention과 Transformer

Causal self-attention은 각 위치에서 자신과 앞선 토큰의 value를 가중합한다. 뒤쪽 토큰을 바꿔 앞선 위치의 출력까지 달라진다면 마스크가 잘못된 것이다.

**로드맵 실습** 세 토큰의 attention을 손으로 계산하고, 마지막 value만 바꿔 앞의 두 출력이 그대로인지 검사한다. [미래 토큰을 가리는 마스크](T2-models-training/T2.1-model-architectures.md#lab-causal)

**원문에서 읽을 부분** CS336 2026 봄 A1에서 점수를 가중치로 바꾸는 softmax, 마스크를 적용하는 attention, 여러 head를 합치는 순서를 본다. [A1 PDF 24~26쪽, scaled_dot_product_attention부터 transformer_block까지](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf)

- <a id="topic-t2-transformer-attention"></a>[Attention Mechanism과 Transformer Architecture](T2-models-training/T2.1-model-architectures.md#tech-transformers)
- <a id="topic-t2-transformer-families"></a>[Transformer Model Family와 구조 선택](T2-models-training/T2.1-model-architectures.md#tech-model-architectures)
- <a id="topic-t2-transformer-heads"></a>[MHA, GQA, MQA의 KV 캐시 크기 비교](T2-models-training/T2.1-model-architectures.md#tech-model-architectures)
- <a id="topic-t2-transformer-positions"></a>[Position Embedding과 RoPE](T2-models-training/T2.1-model-architectures.md#tech-transformers)
- <a id="topic-t2-transformer-moe"></a>[Mixture of Experts의 전체 가중치와 토큰당 연산량](T2-models-training/T2.1-model-architectures.md#sparse-experts)

<details>
<summary>개념 설명과 관련 강의 일정</summary>

[Attention, Transformer와 모델 구조](T2-models-training/T2.1-model-architectures.md#content-transformer)

- [CME 295 2026 가을: Lecture 1: Transformers](https://cme295.stanford.edu/syllabus/)
- [CS 224N 2026 겨울: Jan 20: Transformers](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/)
- [CME 295 2026 가을: Lecture 2: Large Language Models](https://cme295.stanford.edu/syllabus/)
- [CS 336 2026 봄: Lectures 3–4: Architectures, hyperparameters, attention alternatives and mixture of experts](https://cs336.stanford.edu/)

</details>

<a id="study-t2-generation"></a>

<a id="study-content-llm-foundations"></a>

<a id="step-3-language-model의-생성-과정"></a>

### Language Model의 생성 과정

모델이 낸 logit을 temperature로 나눈 뒤 softmax를 취하면 다음 토큰의 분포가 달라진다. Top-p sampling은 확률이 큰 토큰부터 누적해 정해 둔 확률을 채우는 가장 작은 후보 집합을 쓴다.

**로드맵 실습** 두 토큰의 logit을 고정한 채 temperature만 바꾸고, 같은 top-p에서 어떤 토큰이 후보로 남는지 계산한다. [Temperature와 top-p로 다음 토큰 고르기](T2-models-training/T2.1-model-architectures.md#lab-decoding)

**원문에서 읽을 부분** CS336 2026 봄 A1에서 temperature에 따른 분포와 nucleus sampling을 설명하는 부분을 읽은 뒤 구현할 종료 조건을 본다. [A1 6절과 decoding 문제, PDF 37~38쪽](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf)

- <a id="topic-t2-generation-rnn"></a>[RNN Language Model과 Transformer 비교](T2-models-training/T2.1-model-architectures.md#tech-model-architectures)
- <a id="topic-t2-generation-sampling"></a>[Temperature와 Sampling Strategy](T2-models-training/T2.1-model-architectures.md#tech-transformers)
- <a id="topic-t2-generation-context"></a>[Context Length와 생성 제어](T2-models-training/T2.1-model-architectures.md#tech-model-architectures)
- <a id="topic-t2-generation-masked"></a>[Autoregressive Model과 Masked Language Model](T2-models-training/T2.1-model-architectures.md#tech-model-architectures)

<details>
<summary>개념 설명과 관련 강의 일정</summary>

[Attention, Transformer와 모델 구조](T2-models-training/T2.1-model-architectures.md#content-transformer), [LLM의 동작과 활용의 경계](../foundations/F1-ai-computational/F1.3-machine-learning-neural-foundations.md#content-llm-foundations)

- [CS 224N 2026 겨울: Jan 15: Language Models and RNNs](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/)
- [CME 295 2026 가을: Lecture 1: Transformers](https://cme295.stanford.edu/syllabus/)
- [CME 295 2026 가을: Lecture 2: Large Language Models](https://cme295.stanford.edu/syllabus/)
- [CS 329Z 2026 가을: Sep 28: LLMs for Builders](https://cs329z.stanford.edu/)
- [CS 224N 2026 겨울: Jan 27: Pretraining (Scaling, Systems, Data)](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/)

</details>

<a id="study-t2-pretraining"></a>

<a id="study-content-pretraining"></a>

<a id="step-4-사전훈련과-최적화"></a>

### 사전훈련과 최적화

사전훈련에서는 앞 문맥으로 다음 토큰을 예측하고 정답 토큰의 음의 로그 확률을 줄인다. 같은 훈련 예제에서도 학습률에 따라 가중치가 움직이는 폭과 검증 손실이 달라진다.

**로드맵 실습** 다음 토큰이 A였던 예제로 가중치를 한 번 갱신한다. 두 학습률에서 훈련 손실과 별도 검증셋의 손실을 비교한다. [한 번의 갱신과 검증 손실](T2-models-training/T2.2-pretraining-optimization.md#lab-training-step)

**원문에서 읽을 부분** CS336 2026 봄 A1에서 손실의 정의, optimizer가 갱신하는 상태, 훈련 루프에서 기록할 값을 본다. [A1 PDF 29쪽 cross_entropy, 32쪽 adamw, 36~37쪽 training_together](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf)

- <a id="topic-t2-pretraining-objective"></a>[Language Modeling 목적과 Cross-entropy Loss](T2-models-training/T2.2-pretraining-optimization.md#tech-pretraining)
- <a id="topic-t2-pretraining-optimizer"></a>[Optimizer와 훈련 Hyperparameter](T2-models-training/T2.2-pretraining-optimization.md#tech-training-optimization)
- <a id="topic-t2-pretraining-loop"></a>[훈련 Loop와 모델 상태 저장](T2-models-training/T2.2-pretraining-optimization.md#tech-pretraining)
- <a id="topic-t2-pretraining-lifecycle"></a>[Pretraining, Continued Training과 Curriculum](T2-models-training/T2.2-pretraining-optimization.md#tech-pretraining)

<details>
<summary>개념 설명과 관련 강의 일정</summary>

[사전훈련과 최적화 실험](T2-models-training/T2.2-pretraining-optimization.md#content-pretraining)

- [CS 336 2026 봄: Assignment 1, checkpointing과 training_together, PDF 36~37쪽](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf)
- [CS 336 2026 봄: Lectures 3–4: Architectures, hyperparameters, attention alternatives and mixture of experts](https://cs336.stanford.edu/)
- [CME 295 2026 가을: Lecture 3: LLM training](https://cme295.stanford.edu/syllabus/)
- [CME 296 2026 봄: Lecture 6: Model training](https://cme296.stanford.edu/syllabus/)

</details>

<a id="study-t2-scaling"></a>

<a id="study-content-scaling"></a>

<a id="step-5-scaling-laws와-자원-배분"></a>

### Scaling Laws와 자원 배분

모델 규모와 훈련 토큰 수를 함께 바꾸면 어느 쪽이 손실을 낮췄는지 해석하기 어렵다. IsoFLOPs 비교는 계산 예산을 고정하고 그 안에서 모델과 데이터에 얼마씩 배분할지 살핀다.

**로드맵 실습** 가상 실험 네 건을 연산 예산별로 묶고 각 예산에서 손실이 가장 낮은 모델을 고른다. [같은 연산 예산에서 모델 크기 고르기](T2-models-training/T2.2-pretraining-optimization.md#lab-isoflops)

**원문에서 읽을 부분** CS336 2026 봄 A3에서 합성 훈련 기록의 세 필드와 예산별 최솟값을 고르는 절차를 읽는다. 원 과제는 여러 예산에 곡선을 적합해 외삽한다. [A3 PDF 2~3쪽, chinchilla_isoflops](https://github.com/stanford-cs336/assignment3-scaling/blob/03e9372992e913061b9e78b5cfcb62ad8a87de35/cs336_assignment3_scaling.pdf)

- <a id="topic-t2-scaling-resources"></a>[FLOPs와 Memory 계산](T2-models-training/T2.2-pretraining-optimization.md#tech-scaling-laws)
- <a id="topic-t2-scaling-laws"></a>[Scaling Law의 적합과 성능 예측](T2-models-training/T2.2-pretraining-optimization.md#tech-scaling-laws)
- <a id="topic-t2-scaling-allocation"></a>[모델 크기, 데이터와 계산 예산의 선택](T2-models-training/T2.2-pretraining-optimization.md#tech-scaling-laws)

<details>
<summary>개념 설명과 관련 강의 일정</summary>

[Scaling Laws와 자원 배분 실험](T2-models-training/T2.2-pretraining-optimization.md#content-scaling)

- [CS 336 2026 봄: Lecture 2: PyTorch, FLOPs, memory, arithmetic intensity](https://cs336.stanford.edu/)
- [CS 336 2026 봄: Lectures 9 and 11: Scaling laws](https://cs336.stanford.edu/)

</details>

<a id="study-t2-finetuning"></a>

<a id="study-content-finetuning"></a>

<a id="step-6-미세조정과-peft"></a>

### 미세조정과 PEFT

SFT에서는 입력과 모범 답변으로 훈련 목표를 정한다. LoRA를 쓰면 기본 가중치는 고정하고 두 작은 행렬의 곱으로 가중치 변화량을 표현할 수 있다.

**로드맵 실습** 같은 SFT 예제에 대해 전체 가중치를 갱신할 때와 LoRA를 쓸 때 훈련할 파라미터 수를 비교한다. [SFT 예제와 LoRA 행렬 설계](T2-models-training/T2.3-adaptation-alignment.md#lab-lora)

**원문에서 읽을 부분** CME295 2026 가을 Lecture 3에서 SFT 데이터의 형식과 LoRA 갱신식, 어댑터 교체 그림을 읽는다. [SFT, PDF 42~43쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf#page=42), [LoRA, PDF 53~55쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf#page=53)

- <a id="topic-t2-finetuning-sft"></a>[Supervised Fine-Tuning과 Instruction Data](T2-models-training/T2.3-adaptation-alignment.md#tech-sft)
- <a id="topic-t2-finetuning-peft"></a>[Parameter-efficient Fine-Tuning](T2-models-training/T2.3-adaptation-alignment.md#tech-peft)
- <a id="topic-t2-finetuning-lora"></a>[LoRA와 효율적인 모델 적응](T2-models-training/T2.3-adaptation-alignment.md#tech-lora)
- <a id="topic-t2-finetuning-vision"></a>[DreamBooth와 이미지 모델의 미세조정](T2-models-training/T2.3-adaptation-alignment.md#dreambooth)

<details>
<summary>개념 설명과 관련 강의 일정</summary>

[미세조정, SFT와 PEFT](T2-models-training/T2.3-adaptation-alignment.md#content-finetuning)

- [CME 295 2026 가을: Lecture 3: LLM training](https://cme295.stanford.edu/syllabus/)
- [CS 224N 2026 겨울: Jan 29: Post-training (RLHF, SFT, DPO)](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/)
- [CS 224N 2026 겨울: Feb 3: Efficient Adaptation (Prompting + PEFT)](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/)
- [CME 296 2026 봄: Lecture 6: Model training](https://cme296.stanford.edu/syllabus/)

</details>

<a id="study-t2-alignment"></a>

<a id="study-content-preference-alignment"></a>

<a id="step-7-선호-데이터와-모델-정렬"></a>

### 선호 데이터와 모델 정렬

선호 데이터에는 같은 요청에 대한 두 답과 어느 쪽을 택했는지가 담긴다. DPO는 선택된 답의 상대적인 확률이 기준 모델에 비해 얼마나 높아졌는지를 훈련에 쓴다.

**로드맵 실습** 근거 문서에 맞는 답을 선택하고, 모델이 두 답에 부여하는 상대 확률이 바뀔 때 DPO 손실을 계산한다. [선호 쌍과 DPO 손실](T2-models-training/T2.5-alignment-reasoning.md#lab-preference)

**원문에서 읽을 부분** CME295 2026 가을 Lecture 3에서 선호 쌍을 만드는 예와 RLHF 절차, DPO 비교를 읽는다. CS336의 DPO 구현은 선택 보충 과제다. [Lecture 3, PDF 68~71쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf#page=68), [DPO 비교, PDF 87~88쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf#page=87), [CS336 2026 봄 A5 Supplement, PDF 16~17쪽 look_at_hh와 dpo_loss](https://github.com/stanford-cs336/assignment5-alignment/blob/c2734a26308710949fe13226960a1e8cece94b7e/cs336_spring2026_assignment5_supplement_safety_rlhf.pdf)

- <a id="topic-t2-alignment-rlhf"></a>[RLHF, Reward와 PPO](T2-models-training/T2.5-alignment-reasoning.md#tech-rlhf)
- <a id="topic-t2-alignment-dpo"></a>[선호 비교와 Direct Preference Optimization](T2-models-training/T2.5-alignment-reasoning.md#tech-dpo)
- <a id="topic-t2-alignment-constitution"></a>[Constitutional AI와 피드백 기반 정렬](T2-models-training/T2.5-alignment-reasoning.md#tech-model-alignment)
- <a id="topic-t2-alignment-hacking"></a>[Reward Hacking과 보상 최적화의 한계](T2-models-training/T2.5-alignment-reasoning.md#tech-model-alignment)

<details>
<summary>개념 설명과 관련 강의 일정</summary>

[선호 데이터와 모델 정렬](T2-models-training/T2.5-alignment-reasoning.md#content-preference-alignment)

- [CME 295 2026 가을: Lecture 4: Reinforcement learning with LLMs](https://cme295.stanford.edu/syllabus/)
- [CS 224N 2026 겨울: Jan 29: Post-training (RLHF, SFT, DPO)](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/)
- [CME 295 2026 가을: Lecture 3: LLM training](https://cme295.stanford.edu/syllabus/)
- [CS 329A 2025 가을: Oct 3: Learning from feedback with tools/code](https://cs329a.stanford.edu/)
- [STATS 357 2026 봄: Lectures 3–4: Selection bias, reward hacking, benchmark contamination](https://tijana-zrnic.github.io/stats357/)

</details>

<a id="study-t2-reasoning-distillation"></a>

<a id="study-content-verifiable-rewards"></a>

<a id="study-content-distillation"></a>

<a id="step-8-reasoning-rl과-지식-증류"></a>

### Reasoning RL과 지식 증류

RLVR에서는 답을 검사할 수 있는 규칙으로 보상을 만든다. GRPO는 한 요청에 대한 여러 응답의 보상을 비교한다. 증류에서는 교사가 제시한 출력이나 확률 분포가 학생의 훈련 신호가 된다.

**로드맵 실습** 같은 산술 문제의 응답 네 개에 보상을 매긴 뒤, 같은 정답을 교사에게서 배울 때에는 어떤 신호를 받을지 비교한다. [같은 요청 안에서 보상 비교하기](T2-models-training/T2.5-alignment-reasoning.md#lab-group-reward), [학생의 예측을 교사 분포와 비교하기](T2-models-training/T2.3-adaptation-alignment.md#lab-teacher-signal)

**원문에서 읽을 부분** CS336 2026 봄 A5에서 응답별 보상과 그룹 정규화를 읽는다. CME295에서는 학생이 생성한 문맥에 교사 분포를 붙이는 과정을 본다. [A5 PDF 16~18쪽, compute_rollout_rewards와 compute_group_normalized_rewards_grpo](https://github.com/stanford-cs336/assignment5-alignment/blob/c2734a26308710949fe13226960a1e8cece94b7e/cs336_spring2026_assignment5_alignment.pdf), [CME295 2026 가을 Lecture 3, PDF 126~129쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf#page=126)

- <a id="topic-t2-reasoning-distillation-reward"></a>[검증 가능한 Reward와 Policy Gradient](T2-models-training/T2.5-alignment-reasoning.md#tech-rlvr)
- <a id="topic-t2-reasoning-distillation-grpo"></a>[GRPO와 RLVR 기반 Reasoning](T2-models-training/T2.5-alignment-reasoning.md#tech-rlvr)
- <a id="topic-t2-reasoning-distillation-scaling-rl"></a>[Train-time Scaling과 Reasoning RL](T2-models-training/T2.5-alignment-reasoning.md#tech-rlvr)
- <a id="topic-t2-reasoning-distillation-distill"></a>[Teacher와 Student Model의 지식 증류](T2-models-training/T2.3-adaptation-alignment.md#tech-distillation)
- <a id="topic-t2-reasoning-distillation-opd"></a>[On-policy Distillation](T2-models-training/T2.3-adaptation-alignment.md#tech-distillation)

<details>
<summary>개념 설명과 관련 강의 일정</summary>

[검증 가능한 보상과 GRPO](T2-models-training/T2.5-alignment-reasoning.md#content-verifiable-rewards), [지식 증류와 학생 모델 평가](T2-models-training/T2.3-adaptation-alignment.md#content-distillation)

- [CS 336 2026 봄: Lecture 16: Post-training - RLVR](https://cs336.stanford.edu/)
- [CME 295 2026 가을: Lecture 4: Reinforcement learning with LLMs](https://cme295.stanford.edu/syllabus/)
- [CS 329A 2025 가을: Oct 10: Train Time Scaling/Scaling RL](https://cs329a.stanford.edu/)
- [CME 295 2026 가을: Lecture 3: LLM training](https://cme295.stanford.edu/syllabus/)
- [CME 296 2026 봄: Lecture 6: Model training](https://cme296.stanford.edu/syllabus/)

</details>

<a id="study-t2-diffusion"></a>

<a id="study-content-diffusion-flow"></a>

<a id="step-9-diffusion과-flow-matching"></a>

### Diffusion과 Flow Matching

Diffusion 모델은 잡음이 섞인 표본에서 역방향 생성에 필요한 정보를 추정한다. Flow Matching에서는 시간과 위치에 따른 속도장을 학습하고, 생성할 때 이 속도장을 따라 이동한다.

**로드맵 실습** 숫자 하나에 정해 둔 잡음을 섞고, 같은 두 끝점을 직선으로 이을 때의 중간 위치와 속도를 계산한다. [잡음과 속도장을 한 차원에서 비교하기](T2-models-training/T2.6-generative-modeling.md#lab-noise-flow)

**원문에서 읽을 부분** CME296 2026 봄에는 전방 잡음 과정과 속도장 그림이 있다. 텍스트로 확장하는 예는 CME295의 마스킹 과정에서 본다. [CME296 Lecture 1, PDF 49~53쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture1.pdf#page=49), [Lecture 3, PDF 19~20쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture3.pdf#page=19), [CME295 2026 가을 Lecture 8, PDF 43~52쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture8.pdf#page=43)

- <a id="topic-t2-diffusion-ddpm"></a>[DDPM, ELBO와 DDIM Sampling](T2-models-training/T2.6-generative-modeling.md#tech-diffusion)
- <a id="topic-t2-diffusion-score"></a>[Score Matching, Denoising과 SDE](T2-models-training/T2.6-generative-modeling.md#tech-diffusion)
- <a id="topic-t2-diffusion-flow"></a>[Conditional Flow Matching과 Rectified Flow](T2-models-training/T2.6-generative-modeling.md#tech-flow-matching)
- <a id="topic-t2-diffusion-guidance"></a>[Latent Diffusion과 Classifier-free Guidance](T2-models-training/T2.6-generative-modeling.md#tech-diffusion)
- <a id="topic-t2-diffusion-language"></a>[Continuous, Discrete와 Masked Diffusion LLM](T2-models-training/T2.6-generative-modeling.md#tech-diffusion)

<details>
<summary>개념 설명과 관련 강의 일정</summary>

[Diffusion과 Flow Matching](T2-models-training/T2.6-generative-modeling.md#content-diffusion-flow)

- [CME 296 2026 봄: Lecture 1: Diffusion](https://cme296.stanford.edu/syllabus/)
- [CME 296 2026 봄: Lecture 2: Score matching](https://cme296.stanford.edu/syllabus/)
- [CME 296 2026 봄: Lecture 3: Flow matching](https://cme296.stanford.edu/syllabus/)
- [CME 296 2026 봄: Lecture 4: Latent space and guidance](https://cme296.stanford.edu/syllabus/)
- [CME295 2026 가을 Lecture 8, Diffusion LLMs 강의자료](https://cme295.stanford.edu/slides/fall26-cme295-lecture8.pdf#page=43)

</details>

<a id="study-t2-vision"></a>

<a id="study-content-vision-multimodal"></a>

<a id="step-10-vision과-멀티모달-모델"></a>

### Vision과 멀티모달 모델

CLIP은 이미지와 텍스트를 같은 표현 공간에 놓고 서로 맞는 쌍의 유사도를 높인다. 이미지로 설명을 찾을 때는 유사도 행렬의 행을, 설명으로 이미지를 찾을 때는 열을 읽는다.

**로드맵 실습** 작은 유사도 행렬에서 이미지와 설명을 양방향으로 짝짓고, 설명 하나를 바꾸면 어느 쪽 검색에서 오류가 나는지 기록한다. [이미지와 설명의 짝 찾기](T2-models-training/T2.4-modality-specific-models.md#lab-image-text)

**원문에서 읽을 부분** CME296 2026 봄 Lecture 4에서 두 인코더의 투영과 CLIP 손실을 읽는다. Lecture 5에서는 이미지 생성 모델 DiT에 조건을 주입하는 구조를 비교한다. [Lecture 4, PDF 104~108쪽과 116\~118쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf#page=104), [Lecture 5, PDF 51쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture5.pdf#page=51)

- <a id="topic-t2-vision-contrastive"></a>[Contrastive Learning, CLIP과 SigLIP](T2-models-training/T2.4-modality-specific-models.md#tech-vision-models)
- <a id="topic-t2-vision-architectures"></a>[U-Net, DiT와 Multimodal DiT](T2-models-training/T2.4-modality-specific-models.md#tech-vision-models)
- <a id="topic-t2-vision-unified"></a>[언어와 이미지의 통합 모델 구조](T2-models-training/T2.4-modality-specific-models.md#tech-multimodal-models)
- <a id="topic-t2-vision-video"></a>[Image Generation에서 Video Generation으로 확장](T2-models-training/T2.4-modality-specific-models.md#tech-vision-models)
- <a id="topic-t2-vision-transcription"></a>[Vision-Language Model을 이용한 Transcription](T2-models-training/T2.4-modality-specific-models.md#tech-multimodal-models)

<details>
<summary>개념 설명과 관련 강의 일정</summary>

[Vision과 멀티모달 모델](T2-models-training/T2.4-modality-specific-models.md#content-vision-multimodal)

- [CME 296 2026 봄: Lecture 4: Latent space and guidance](https://cme296.stanford.edu/syllabus/)
- [CME 296 2026 봄: Lecture 5: Image generation architectures](https://cme296.stanford.edu/syllabus/)
- [CS 224N 2026 겨울: Mar 3: Multimodality](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/)
- [CS 336 2026 봄: Lecture 17: Alignment - multimodality](https://cs336.stanford.edu/)
- [CME 296 2026 봄: Lecture 8: Image-to-video and trending topics](https://cme296.stanford.edu/syllabus/)
- [CS 224V 2026 가을: Nov 9: VLMs for Transcription](https://web.stanford.edu/class/cs224v/schedule.html)

</details>


<a id="project-assessment"></a>

## 프로젝트 평가 기준

| 확인할 항목 | 프로젝트에서 확인할 결과물 |
| --- | --- |
| <a id="assessment-q1"></a>[품질과 회귀 검사](T5-evaluation-trust.md#quality-assurance) | 분할, 훈련, 회귀 검증 |
| <a id="assessment-q2"></a>[보안과 권한](T5-evaluation-trust.md#engineering-q2) | 훈련 데이터, 가중치 보호 |
| <a id="assessment-q3"></a>[관측과 복구](T3-systems-inference.md#engineering-q3) | 훈련 로그, checkpoint 복구 |
| <a id="assessment-q4"></a>[데이터의 출처와 관리](T1-data-knowledge.md#engineering-q4) | 데이터 권리, 혼합 이력 |
| <a id="assessment-q5"></a>[비용과 자원](T3-systems-inference.md#engineering-q5) | 훈련 FLOPs, GPU 예산 |
| <a id="assessment-q6"></a>[사람의 승인과 책임](T4-applications-agents.md#engineering-q6) | 훈련, 모델 공개 승인 |

<a id="courses"></a>

## Stanford 강의와 Syllabus

| 강의 안내 | 학기 | 원문 |
| --- | --- | --- |
| <a id="cs-224n-natural-language-processing-with-deep-learning"></a>[CS 224N: Natural Language Processing with Deep Learning](../resources/courses/README.md#offering-stanford-cs224n-2026-winter) | 2026 겨울 | [강의계획](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/) |
| <a id="cs-336-language-modeling-from-scratch"></a>[CS 336: Language Modeling from Scratch](../resources/courses/README.md#offering-stanford-cs336-2026-spring) | 2026 봄 | [강의계획](https://cs336.stanford.edu/) |
| <a id="cme-295-transformers-and-large-language-models"></a>[CME 295: Transformers and Large Language Models](../resources/courses/README.md#offering-stanford-cme295-2026-autumn) | 2026 가을 | [강의계획](https://cme295.stanford.edu/syllabus/) |
| <a id="cme-296-diffusion-and-large-vision-models"></a>[CME 296: Diffusion and Large Vision Models](../resources/courses/README.md#offering-stanford-cme296-2026-spring) | 2026 봄 | [강의계획](https://cme296.stanford.edu/syllabus/) |

<a id="study-flow"></a>

## 학습 흐름

| 권장 순서 | 연습할 내용 | 설명과 실습 |
| --- | --- | --- |
| <a id="step-1"></a><a id="1-표현과-모델-구조"></a>1. 표현과 모델 구조 | 입력 표현과 모델 구조를 구현해 동작을 확인한다. | [토큰화와 임베딩](T2-models-training/T2.1-model-architectures.md#content-representations), [Attention, Transformer와 모델 구조](T2-models-training/T2.1-model-architectures.md#content-transformer) |
| <a id="step-2"></a><a id="2-훈련과-최적화"></a>2. 훈련과 최적화 | 소규모 훈련을 재현하고 손실과 자원 사용을 분석한다. | [사전훈련과 최적화 실험](T2-models-training/T2.2-pretraining-optimization.md#content-pretraining), [Scaling Laws와 자원 배분 실험](T2-models-training/T2.2-pretraining-optimization.md#content-scaling) |
| <a id="step-3"></a><a id="3-적응과-alignment"></a>3. 적응과 alignment | 목표에 맞는 적응 방법을 선택하고 대조 실험한다. | [미세조정, SFT와 PEFT](T2-models-training/T2.3-adaptation-alignment.md#content-finetuning), [선호 데이터와 모델 정렬](T2-models-training/T2.5-alignment-reasoning.md#content-preference-alignment) |
| <a id="step-4"></a><a id="4-모달리티별-모델"></a>4. 모달리티별 모델 | 입력 유형과 과업에 맞는 모델군을 선택해 구조와 훈련 방법을 실험한다. | [Diffusion과 Flow Matching](T2-models-training/T2.6-generative-modeling.md#content-diffusion-flow), [Vision과 멀티모달 모델](T2-models-training/T2.4-modality-specific-models.md#content-vision-multimodal) |
| <a id="step-5"></a><a id="5-평가와-개선"></a>5. 평가와 개선 | baseline과 비교해 개선 효과와 한계를 설명한다. | [지식 증류와 학생 모델 평가](T2-models-training/T2.3-adaptation-alignment.md#content-distillation), [모델 평가, LLM Judge와 사람의 판정](T5-evaluation-trust/T5.2-evaluation-engineering.md#content-judging), [에이전트 평가와 실패 분석](T5-evaluation-trust/T5.2-evaluation-engineering.md#content-agent-evaluation) |

<a id="이어서-공부할-주제"></a>

**선택 심화** [검증 가능한 보상과 GRPO](T2-models-training/T2.5-alignment-reasoning.md#content-verifiable-rewards)

<a id="필요한-기초"></a>

기초를 보충하려면 [F1의 수학과 모델 원리](../foundations/F1-ai-computational.md)와 [F2의 소프트웨어 개발과 검증](../foundations/F2-software-engineering.md)에서 필요한 주제를 골라 보세요.

<a id="통합-프로젝트"></a>
<a id="관련-학습-과정"></a>

**통합 프로젝트** 훈련 코드와 baseline 비교, 오류 분석을 갖춘 모델 실험

**선택 실습** [CS336 과제 결과로 모델 실험 재현과 연구 가설 검증하기](../resources/courses/CS336-2026-spring.md#completion)

<details>
<summary>다른 분야에서 함께 쓰는 기술</summary>

| 기술 | 소속 분야 |
| --- | --- |
| [Control & Dynamics](../applications/domains/robotics.md#tech-control-dynamics) | [D.robotics Robotics Preparation](../applications/domains/robotics.md#area-d-robotics) |

</details>
