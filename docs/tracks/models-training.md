# T2 Models & Training

모델 구조와 훈련 방법을 설계하고, 사전훈련과 미세조정, 정렬로 성능과 행동을 개선한다.

[전체 학습 과정](../CURRICULUM.md#tracks) / [세부 영역과 기술](../topics/TECHNOLOGY_CATALOG.md#area-t2)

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

[이 분야의 학습 주제](../topics/README.md#content-area-t2) / [도메인](../domains/README.md) / [모달리티](../modalities/README.md) / [다른 트랙 보기](README.md) / [전체 지도](../../README.md)
