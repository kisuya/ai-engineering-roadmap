# T2 Models & Training

모델 구조와 훈련 방법을 설계하고, 사전훈련과 미세조정, 정렬로 성능과 행동을 개선한다.

[전체 학습 과정](../CURRICULUM.md#tracks) / [세부 영역과 기술](../topics/TECHNOLOGY_CATALOG.md#area-t2) / [Stanford 강의와 Syllabus](#courses)

주제 제목을 누르면 설명과 실습을 읽을 수 있습니다. 원문 자료의 수준과 필수 여부는 해당 강의를 기준으로 표시합니다.

<a id="study-area-t2-1"></a>

## Model Architectures

입력의 토큰화와 임베딩, Attention과 Transformer, 신경망 구조를 다룬다.

<a id="study-content-representations"></a>

### [토큰화와 임베딩](../topics/README.md#content-representations)

입력을 모델의 기호와 벡터 표현으로 바꾸고 표현 선택의 영향을 확인한다.

- 원문 자료 예: [CS 336 2026 봄: Assignment 1 v26.0.3, overview, PDF 1쪽](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf) (Tokenization, 원 강의 L3 구현 요구, 필수)

<a id="study-content-transformer"></a>

### [Attention, Transformer와 모델 구조](../topics/README.md#content-transformer)

Attention과 Transformer의 계산 구조를 구현과 모델 구조 설명으로 연결한다.

- 원문 자료 예: [CS 224N 2026 겨울: Assignment 3, part 3; PDF heading Winter 2026, PDF 1, 4, 5, 6쪽](https://web.stanford.edu/class/cs224n/assignments_w26/a3.pdf) (Transformers & Attention, 원 강의 L3 구현 요구, 필수)

[이 영역의 기술과 선수지식](../topics/TECHNOLOGY_CATALOG.md#area-t2-1)

<a id="study-area-t2-2"></a>

## Pretraining & Optimization

모델의 사전훈련과 최적화, 데이터와 연산 규모에 따른 성능 변화를 다룬다.

<a id="study-content-pretraining"></a>

### [사전훈련과 최적화 실험](../topics/README.md#content-pretraining)

작은 언어 모델의 훈련을 재현하고 손실과 자원 사용, 안정성을 비교한다.

- 원문 자료 예: [CS 336 2026 봄: Assignment 1 v26.0.3, overview, PDF 1쪽](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf) (Pretraining, 원 강의 L3 구현 요구, 필수)

<a id="study-content-scaling"></a>

### [Scaling Laws와 자원 배분 실험](../topics/README.md#content-scaling)

작은 실험에서 데이터와 모델, 연산량의 관계를 추정하고 가정을 검토한다.

- 원문 자료 예: [CS 336 2026 봄: A3 v26.0.5, overview / Scaling Laws Review, PDF 1, 2, 3쪽](https://github.com/stanford-cs336/assignment3-scaling/blob/03e9372992e913061b9e78b5cfcb62ad8a87de35/cs336_assignment3_scaling.pdf) (Scaling Laws, 원 강의 L3 구현 요구, 필수)

[이 영역의 기술과 선수지식](../topics/TECHNOLOGY_CATALOG.md#area-t2-2)

<a id="study-area-t2-3"></a>

## Adaptation & Alignment

미세조정과 파라미터 효율화, 강화학습과 선호 최적화, 증류와 모델 정렬을 다룬다.

<a id="study-content-finetuning"></a>

### [미세조정, SFT와 PEFT](../topics/README.md#content-finetuning)

이미 훈련된 모델을 과업에 맞게 조정하고 전체 갱신과 파라미터 효율화 방법을 비교한다.

- 원문 자료 예: [CME 296 2026 봄: Spring 2026 Lecture 6, PDF 14, 40, 49, 58, 63, 72, 80, 89, 113쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture6.pdf) (Fine-Tuning & Model Adaptation, 원 강의 L2 원리 설명, 필수)

<a id="study-content-preference-alignment"></a>

### [선호 데이터와 모델 정렬](../topics/README.md#content-preference-alignment)

선호와 보상, 정책 최적화가 모델 행동을 바꾸는 방식을 비교한다.

- 원문 자료 예: [CME 295 2026 가을: Lecture 3: training and adaptation, PDF 11, 12, 42, 43, 53, 54, 55, 70, 71, 87, 88, 128, 129쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf) (RLHF, 원 강의 L2 원리 설명, 필수)

<a id="study-content-verifiable-rewards"></a>

### [검증 가능한 보상과 GRPO](../topics/README.md#content-verifiable-rewards)

정답을 검사할 수 있는 과업에서 보상과 정책 갱신을 구현하고 실패를 분석한다.

- 원문 자료 예: [CS 336 2026 봄: Assignment 5 v26.0.0, overview / introduction, PDF 1, 2쪽](https://github.com/stanford-cs336/assignment5-alignment/blob/c2734a26308710949fe13226960a1e8cece94b7e/cs336_spring2026_assignment5_alignment.pdf) (Reasoning RL & GRPO, 원 강의 L3 구현 요구, 필수)

<a id="study-content-distillation"></a>

### [지식 증류와 학생 모델 평가](../topics/README.md#content-distillation)

교사 모델에서 만든 신호를 학생 모델에 전달하고 전이의 범위를 검토한다.

- 원문 자료 예: [CME 295 2026 가을: Lecture 3: training and adaptation, PDF 11, 12, 42, 43, 53, 54, 55, 70, 71, 87, 88, 128, 129쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf) (Knowledge Distillation, 원 강의 L2 원리 설명, 필수)

[이 영역의 기술과 선수지식](../topics/TECHNOLOGY_CATALOG.md#area-t2-3)

<a id="study-area-t2-4"></a>

## Modality-Specific Models

이미지와 음성, 그래프와 복합 입력을 다루는 모델 및 생성 모델군을 다룬다.

<a id="study-content-diffusion-flow"></a>

### [Diffusion과 Flow Matching](../topics/README.md#content-diffusion-flow)

생성 과정을 분포와 연속 변화의 관점에서 비교한다.

- 원문 자료 예: [CME 296 2026 봄: Lecture 1: DDPM derivation, PDF 78, 82, 111쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture1.pdf) (Diffusion & Score-Based Models, 원 강의 L2 원리 설명, 필수)

<a id="study-content-vision-multimodal"></a>

### [Vision과 멀티모달 모델](../topics/README.md#content-vision-multimodal)

이미지와 언어 등 서로 다른 입력의 표현과 결합을 다룬다.

- 원문 자료 예: [CME 296 2026 봄: Spring 2026 Lecture 4, PDF 55, 66, 72, 79, 104, 116쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf); [CME 296 2026 봄: Spring 2026 Lecture 5, PDF 25, 43, 51, 80, 85, 115쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture5.pdf) (Vision Models, 원 강의 L2 원리 설명, 필수)

[이 영역의 기술과 선수지식](../topics/TECHNOLOGY_CATALOG.md#area-t2-4)

<a id="courses"></a>

## Stanford 강의와 Syllabus

이 분야에 연결된 강의와 읽을 부분입니다. 강의 이름에서 선수지식과 과제, 평가 및 자료 목록을 볼 수 있습니다. 아래 연결은 강의 전체를 필수로 수강해야 한다는 뜻은 아닙니다.

### [CS 224N: Natural Language Processing with Deep Learning](../courses/README.md#offering-stanford-cs224n-2026-winter)

2026 겨울 / [Syllabus와 강의계획](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/)

**함께 읽을 주제**: [토큰화와 임베딩](../topics/README.md#content-representations), [Attention, Transformer와 모델 구조](../topics/README.md#content-transformer), [사전훈련과 최적화 실험](../topics/README.md#content-pretraining), [미세조정, SFT와 PEFT](../topics/README.md#content-finetuning)

**이 분야에서 볼 내용**: [Embeddings](../topics/TECHNOLOGY_CATALOG.md#tech-embeddings), [Transformers & Attention](../topics/TECHNOLOGY_CATALOG.md#tech-transformers), [Training Optimization](../topics/TECHNOLOGY_CATALOG.md#tech-training-optimization), [Parameter-Efficient Fine-Tuning](../topics/TECHNOLOGY_CATALOG.md#tech-peft), [LoRA](../topics/TECHNOLOGY_CATALOG.md#tech-lora)

### [CS 336: Language Modeling from Scratch](../courses/README.md#offering-stanford-cs336-2026-spring)

2026 봄 / [Syllabus와 강의계획](https://cs336.stanford.edu/)

**함께 읽을 주제**: [토큰화와 임베딩](../topics/README.md#content-representations), [Attention, Transformer와 모델 구조](../topics/README.md#content-transformer), [사전훈련과 최적화 실험](../topics/README.md#content-pretraining), [Scaling Laws와 자원 배분 실험](../topics/README.md#content-scaling), [미세조정, SFT와 PEFT](../topics/README.md#content-finetuning), [선호 데이터와 모델 정렬](../topics/README.md#content-preference-alignment), [검증 가능한 보상과 GRPO](../topics/README.md#content-verifiable-rewards)

**이 분야에서 볼 내용**: [Tokenization](../topics/TECHNOLOGY_CATALOG.md#tech-tokenization), [Transformers & Attention](../topics/TECHNOLOGY_CATALOG.md#tech-transformers), [Pretraining](../topics/TECHNOLOGY_CATALOG.md#tech-pretraining), [Training Optimization](../topics/TECHNOLOGY_CATALOG.md#tech-training-optimization), [Scaling Laws](../topics/TECHNOLOGY_CATALOG.md#tech-scaling-laws), [Fine-Tuning & Model Adaptation](../topics/TECHNOLOGY_CATALOG.md#tech-finetuning), [Supervised Fine-Tuning](../topics/TECHNOLOGY_CATALOG.md#tech-sft), [Direct Preference Optimization](../topics/TECHNOLOGY_CATALOG.md#tech-dpo), [Reasoning RL & GRPO](../topics/TECHNOLOGY_CATALOG.md#tech-rlvr), [Model Alignment](../topics/TECHNOLOGY_CATALOG.md#tech-model-alignment)

### [CME 295: Transformers and Large Language Models](../courses/README.md#offering-stanford-cme295-2026-autumn)

2026 가을 / [Syllabus와 강의계획](https://cme295.stanford.edu/syllabus/)

**함께 읽을 주제**: [토큰화와 임베딩](../topics/README.md#content-representations), [Attention, Transformer와 모델 구조](../topics/README.md#content-transformer), [사전훈련과 최적화 실험](../topics/README.md#content-pretraining), [미세조정, SFT와 PEFT](../topics/README.md#content-finetuning), [선호 데이터와 모델 정렬](../topics/README.md#content-preference-alignment), [지식 증류와 학생 모델 평가](../topics/README.md#content-distillation)

**이 분야에서 볼 내용**: [Tokenization](../topics/TECHNOLOGY_CATALOG.md#tech-tokenization), [Embeddings](../topics/TECHNOLOGY_CATALOG.md#tech-embeddings), [Transformers & Attention](../topics/TECHNOLOGY_CATALOG.md#tech-transformers), [Neural Architectures & Mixture of Experts](../topics/TECHNOLOGY_CATALOG.md#tech-model-architectures), [Pretraining](../topics/TECHNOLOGY_CATALOG.md#tech-pretraining), [Supervised Fine-Tuning](../topics/TECHNOLOGY_CATALOG.md#tech-sft), [LoRA](../topics/TECHNOLOGY_CATALOG.md#tech-lora), [RLHF](../topics/TECHNOLOGY_CATALOG.md#tech-rlhf), [Direct Preference Optimization](../topics/TECHNOLOGY_CATALOG.md#tech-dpo), [Knowledge Distillation](../topics/TECHNOLOGY_CATALOG.md#tech-distillation)

### [CME 296: Diffusion and Large Vision Models](../courses/README.md#offering-stanford-cme296-2026-spring)

2026 봄 / [Syllabus와 강의계획](https://cme296.stanford.edu/syllabus/)

**함께 읽을 주제**: [사전훈련과 최적화 실험](../topics/README.md#content-pretraining), [미세조정, SFT와 PEFT](../topics/README.md#content-finetuning), [지식 증류와 학생 모델 평가](../topics/README.md#content-distillation), [Diffusion과 Flow Matching](../topics/README.md#content-diffusion-flow), [Vision과 멀티모달 모델](../topics/README.md#content-vision-multimodal)

**이 분야에서 볼 내용**: [Training Optimization](../topics/TECHNOLOGY_CATALOG.md#tech-training-optimization), [Fine-Tuning & Model Adaptation](../topics/TECHNOLOGY_CATALOG.md#tech-finetuning), [Supervised Fine-Tuning](../topics/TECHNOLOGY_CATALOG.md#tech-sft), [LoRA](../topics/TECHNOLOGY_CATALOG.md#tech-lora), [Knowledge Distillation](../topics/TECHNOLOGY_CATALOG.md#tech-distillation), [Diffusion & Score-Based Models](../topics/TECHNOLOGY_CATALOG.md#tech-diffusion), [Flow Matching](../topics/TECHNOLOGY_CATALOG.md#tech-flow-matching), [Vision Models](../topics/TECHNOLOGY_CATALOG.md#tech-vision-models), [Multimodal Models](../topics/TECHNOLOGY_CATALOG.md#tech-multimodal-models)

<details>
<summary>전체 기술 지도, 구현 선수지식과 권장 학습 흐름</summary>

## 학습 목표

모델을 구현하고 훈련과 적응 방법의 효과를 실험으로 비교한다.

<a id="technology-map"></a>

## 세부 기술 지도

![T2의 세부 영역과 소속 기술](../assets/technology-map-t2.svg)

[기술 지도 크게 보기](../assets/technology-map-t2.svg)

큰 상자는 세부 영역, 작은 상자는 소속 기술이다. 위치와 묶음은 분류를 보여주며 학습 순서를 뜻하지 않는다. 크게 보기에서 기술 이름을 누르면 정의와 참고 자료를 읽을 수 있다.

<details>
<summary>세부 영역의 범위</summary>

| 세부 영역 | 배우는 내용 |
| --- | --- |
| [Model Architectures](../topics/TECHNOLOGY_CATALOG.md#area-t2-1) | 입력의 토큰화와 임베딩, Attention과 Transformer, 신경망 구조를 다룬다. |
| [Pretraining & Optimization](../topics/TECHNOLOGY_CATALOG.md#area-t2-2) | 모델의 사전훈련과 최적화, 데이터와 연산 규모에 따른 성능 변화를 다룬다. |
| [Adaptation & Alignment](../topics/TECHNOLOGY_CATALOG.md#area-t2-3) | 미세조정과 파라미터 효율화, 강화학습과 선호 최적화, 증류와 모델 정렬을 다룬다. |
| [Modality-Specific Models](../topics/TECHNOLOGY_CATALOG.md#area-t2-4) | 이미지와 음성, 그래프와 복합 입력을 다루는 모델 및 생성 모델군을 다룬다. |

</details>

<a id="prerequisites"></a>

<details>
<summary>직접 구현에 필요한 선수관계</summary>

선택한 기술을 직접 구현하기 전에 확인할 지식과 최소 수준이다. 기술의 분류나 아래의 권장 학습 흐름과 구분한다. API를 활용하는 모듈의 준비 사항은 해당 모듈에서 확인한다.

| 직접 구현할 기술 | 먼저 확인할 선수지식 |
| --- | --- |
| [Tokenization](../topics/TECHNOLOGY_CATALOG.md#tech-tokenization) | [Programming & Python](../topics/TECHNOLOGY_CATALOG.md#tech-programming) (L2 원리 설명)<br>[Algorithms & Data Structures](../topics/TECHNOLOGY_CATALOG.md#tech-algorithms) (L2 원리 설명) |
| [Embeddings](../topics/TECHNOLOGY_CATALOG.md#tech-embeddings) | [Linear Algebra](../topics/TECHNOLOGY_CATALOG.md#tech-linear-algebra) (L2 원리 설명) |
| [Transformers & Attention](../topics/TECHNOLOGY_CATALOG.md#tech-transformers) | [Neural Networks & Backpropagation](../topics/TECHNOLOGY_CATALOG.md#tech-neural-networks) (L2 원리 설명)<br>[Linear Algebra](../topics/TECHNOLOGY_CATALOG.md#tech-linear-algebra) (L2 원리 설명) |
| [Training Optimization](../topics/TECHNOLOGY_CATALOG.md#tech-training-optimization) | [Optimization](../topics/TECHNOLOGY_CATALOG.md#tech-optimization) (L2 원리 설명)<br>[Deep Learning Practice](../topics/TECHNOLOGY_CATALOG.md#tech-deep-learning) (L2 원리 설명) |
| [Pretraining](../topics/TECHNOLOGY_CATALOG.md#tech-pretraining) | [Transformers & Attention](../topics/TECHNOLOGY_CATALOG.md#tech-transformers) (L2 원리 설명)<br>[Training Optimization](../topics/TECHNOLOGY_CATALOG.md#tech-training-optimization) (L2 원리 설명)<br>[Data Engineering & Pipelines](../topics/TECHNOLOGY_CATALOG.md#tech-data-pipelines) (L2 원리 설명)<br>[Tokenization](../topics/TECHNOLOGY_CATALOG.md#tech-tokenization) (L2 원리 설명) |
| [Scaling Laws](../topics/TECHNOLOGY_CATALOG.md#tech-scaling-laws) | [Statistics & Inference](../topics/TECHNOLOGY_CATALOG.md#tech-statistics) (L2 원리 설명) |
| [Supervised Fine-Tuning](../topics/TECHNOLOGY_CATALOG.md#tech-sft) | [Deep Learning Practice](../topics/TECHNOLOGY_CATALOG.md#tech-deep-learning) (L2 원리 설명)<br>[Data Curation & Filtering](../topics/TECHNOLOGY_CATALOG.md#tech-data-curation) (L2 원리 설명) |
| [LoRA](../topics/TECHNOLOGY_CATALOG.md#tech-lora) | [Deep Learning Practice](../topics/TECHNOLOGY_CATALOG.md#tech-deep-learning) (L2 원리 설명)<br>[Linear Algebra](../topics/TECHNOLOGY_CATALOG.md#tech-linear-algebra) (L2 원리 설명) |
| [Reinforcement Learning](../topics/TECHNOLOGY_CATALOG.md#tech-reinforcement-learning) | [Probability](../topics/TECHNOLOGY_CATALOG.md#tech-probability) (L2 원리 설명)<br>[Optimization](../topics/TECHNOLOGY_CATALOG.md#tech-optimization) (L2 원리 설명) |
| [RLHF](../topics/TECHNOLOGY_CATALOG.md#tech-rlhf) | [Reinforcement Learning](../topics/TECHNOLOGY_CATALOG.md#tech-reinforcement-learning) (L2 원리 설명)<br>[Deep Learning Practice](../topics/TECHNOLOGY_CATALOG.md#tech-deep-learning) (L2 원리 설명) |
| [Direct Preference Optimization](../topics/TECHNOLOGY_CATALOG.md#tech-dpo) | [Deep Learning Practice](../topics/TECHNOLOGY_CATALOG.md#tech-deep-learning) (L2 원리 설명)<br>[Probability](../topics/TECHNOLOGY_CATALOG.md#tech-probability) (L2 원리 설명) |
| [Reasoning RL & GRPO](../topics/TECHNOLOGY_CATALOG.md#tech-rlvr) | [Reinforcement Learning](../topics/TECHNOLOGY_CATALOG.md#tech-reinforcement-learning) (L2 원리 설명)<br>[Transformers & Attention](../topics/TECHNOLOGY_CATALOG.md#tech-transformers) (L2 원리 설명) |
| [Diffusion & Score-Based Models](../topics/TECHNOLOGY_CATALOG.md#tech-diffusion) | [Deep Learning Practice](../topics/TECHNOLOGY_CATALOG.md#tech-deep-learning) (L2 원리 설명)<br>[Probability](../topics/TECHNOLOGY_CATALOG.md#tech-probability) (L2 원리 설명) |
| [Flow Matching](../topics/TECHNOLOGY_CATALOG.md#tech-flow-matching) | [Deep Learning Practice](../topics/TECHNOLOGY_CATALOG.md#tech-deep-learning) (L2 원리 설명)<br>[Numerical Methods & Differential Equations](../topics/TECHNOLOGY_CATALOG.md#tech-numerical-methods) (L2 원리 설명) |
| [Graph Neural Networks](../topics/TECHNOLOGY_CATALOG.md#tech-graph-neural-networks) | [Neural Networks & Backpropagation](../topics/TECHNOLOGY_CATALOG.md#tech-neural-networks) (L2 원리 설명)<br>[Algorithms & Data Structures](../topics/TECHNOLOGY_CATALOG.md#tech-algorithms) (L2 원리 설명) |
| [Multimodal Models](../topics/TECHNOLOGY_CATALOG.md#tech-multimodal-models) | [Deep Learning Practice](../topics/TECHNOLOGY_CATALOG.md#tech-deep-learning) (L2 원리 설명) |

</details>

## 필요한 기초

[F1의 수학과 모델 원리](../foundations/ai-computational.md), [F2의 소프트웨어 개발과 검증](../foundations/software-engineering.md) 중 실습에 필요한 부분을 보충한다. 직접 구현에 필요한 선수지식은 각 기술의 설명에서, 모듈의 준비 사항은 역할별 과정에서 확인한다.

<a id="study-flow"></a>

## 학습 흐름

권장 학습 순서다. 모든 단계를 각 기술의 필수 선수조건으로 해석하지 않는다.

<a id="step-1"></a>

### 1. 표현과 모델 구조

입력 표현과 모델 구조를 구현해 동작을 확인한다.

**주요 기술**: [Tokenization](../topics/TECHNOLOGY_CATALOG.md#tech-tokenization), [Embeddings](../topics/TECHNOLOGY_CATALOG.md#tech-embeddings), [Transformers & Attention](../topics/TECHNOLOGY_CATALOG.md#tech-transformers), [Neural Architectures & Mixture of Experts](../topics/TECHNOLOGY_CATALOG.md#tech-model-architectures)

**개념과 실습**

- [토큰화와 임베딩](../topics/README.md#content-representations)
- [Attention, Transformer와 모델 구조](../topics/README.md#content-transformer)

<a id="step-2"></a>

### 2. 훈련과 최적화

소규모 훈련을 재현하고 손실과 자원 사용을 분석한다.

**주요 기술**: [Pretraining](../topics/TECHNOLOGY_CATALOG.md#tech-pretraining), [Training Optimization](../topics/TECHNOLOGY_CATALOG.md#tech-training-optimization), [Scaling Laws](../topics/TECHNOLOGY_CATALOG.md#tech-scaling-laws)

**개념과 실습**

- [사전훈련과 최적화 실험](../topics/README.md#content-pretraining)
- [Scaling Laws와 자원 배분 실험](../topics/README.md#content-scaling)

<a id="step-3"></a>

### 3. 적응과 alignment

목표에 맞는 적응 방법을 선택하고 대조 실험한다.

**주요 기술**: [Fine-Tuning & Model Adaptation](../topics/TECHNOLOGY_CATALOG.md#tech-finetuning), [Supervised Fine-Tuning](../topics/TECHNOLOGY_CATALOG.md#tech-sft), [Parameter-Efficient Fine-Tuning](../topics/TECHNOLOGY_CATALOG.md#tech-peft), [LoRA](../topics/TECHNOLOGY_CATALOG.md#tech-lora), [Direct Preference Optimization](../topics/TECHNOLOGY_CATALOG.md#tech-dpo), [Model Alignment](../topics/TECHNOLOGY_CATALOG.md#tech-model-alignment), [Reinforcement Learning](../topics/TECHNOLOGY_CATALOG.md#tech-reinforcement-learning), [RLHF](../topics/TECHNOLOGY_CATALOG.md#tech-rlhf)

**개념과 실습**

- [미세조정, SFT와 PEFT](../topics/README.md#content-finetuning)
- [선호 데이터와 모델 정렬](../topics/README.md#content-preference-alignment)

<a id="step-4"></a>

### 4. 모달리티별 모델

입력 유형과 과업에 맞는 모델군을 선택해 구조와 훈련 방법을 실험한다.

**주요 기술**: [Vision Models](../topics/TECHNOLOGY_CATALOG.md#tech-vision-models), [Speech & Audio Models](../topics/TECHNOLOGY_CATALOG.md#tech-speech-models), [Graph Neural Networks](../topics/TECHNOLOGY_CATALOG.md#tech-graph-neural-networks), [Multimodal Models](../topics/TECHNOLOGY_CATALOG.md#tech-multimodal-models), [Generative Models](../topics/TECHNOLOGY_CATALOG.md#tech-generative-models), [Diffusion & Score-Based Models](../topics/TECHNOLOGY_CATALOG.md#tech-diffusion), [Flow Matching](../topics/TECHNOLOGY_CATALOG.md#tech-flow-matching)

**개념과 실습**

- [Diffusion과 Flow Matching](../topics/README.md#content-diffusion-flow)
- [Vision과 멀티모달 모델](../topics/README.md#content-vision-multimodal)

<a id="step-5"></a>

### 5. 평가와 개선

baseline과 비교해 개선 효과와 한계를 설명한다.

**주요 기술**: [Model Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-model-evaluation), [Error Analysis](../topics/TECHNOLOGY_CATALOG.md#tech-error-analysis), [Knowledge Distillation](../topics/TECHNOLOGY_CATALOG.md#tech-distillation)

**개념과 실습**

- [지식 증류와 학생 모델 평가](../topics/README.md#content-distillation)
- [모델 평가, LLM Judge와 사람의 판정](../topics/README.md#content-judging)
- [에이전트 평가와 실패 분석](../topics/README.md#content-agent-evaluation)

## 이어서 공부할 주제

**Adaptation & Alignment**

- [검증 가능한 보상과 GRPO](../topics/README.md#content-verifiable-rewards)

## 통합 프로젝트

훈련 코드와 baseline 비교, 오류 분석을 갖춘 모델 실험

### 프로젝트에서 확인할 것

| 품질 요건 | 확인할 결과물 |
| --- | --- |
| [Q1 Evaluation & Reliability](../quality/requirements.md#requirement-q1) | 분할, 훈련, 회귀 검증 |
| [Q2 Security & Identity](../quality/requirements.md#requirement-q2) | 훈련 데이터, 가중치 보호 |
| [Q3 Observability & Operations](../quality/requirements.md#requirement-q3) | 훈련 로그, checkpoint 복구 |
| [Q4 Data Governance](../quality/requirements.md#requirement-q4) | 데이터 권리, 혼합 이력 |
| [Q5 AI Economics](../quality/requirements.md#requirement-q5) | 훈련 FLOPs, GPU 예산 |
| [Q6 Human-AI Operations](../quality/requirements.md#requirement-q6) | 훈련, 모델 공개 승인 |

## 관련 학습 과정

| 과정 | 이 트랙과의 연결 |
| --- | --- |
| [Model Engineer](../pathways/model-engineer.md) | 이 과정의 핵심 분야 |

</details>

[이 분야의 학습 주제](../topics/README.md#content-area-t2) / [도메인](../domains/README.md) / [모달리티](../modalities/README.md) / [다른 트랙 보기](README.md) / [전체 지도](../../README.md)
