# T3 AI Systems & Inference

모델의 훈련과 추론을 실행하는 시스템을 구축하고, 성능과 자원 사용, 운영 안정성을 개선한다.

[전체 학습 과정](../CURRICULUM.md#tracks) / [세부 영역과 기술](../topics/TECHNOLOGY_CATALOG.md#area-t3) / [Stanford 강의와 Syllabus](#courses)

주제 제목을 누르면 설명과 실습을 읽을 수 있습니다. 원문 자료의 수준과 필수 여부는 해당 강의를 기준으로 표시합니다.

<a id="study-area-t3-1"></a>

## Compute & Training Systems

GPU 병렬 계산과 분산 시스템, 분산 훈련과 훈련 상태 복구를 다룬다.

<a id="study-content-distributed-training"></a>

### [분산 훈련과 체크포인트](../topics/README.md#content-distributed-training)

여러 장치의 계산과 상태를 조율하고 중단 뒤 복구를 확인한다.

- 원문 자료 예: [CS 336 2026 봄: Assignment 2 v26.1.3, overview / profiling, PDF 1, 2쪽](https://github.com/stanford-cs336/assignment2-systems/blob/ca8bc81a59b70516f7ebb2da4808daade877c736/cs336_assignment2_systems.pdf) (Distributed Training Systems, 원 강의 L3 구현 요구, 필수)

[이 영역의 기술과 선수지식](../topics/TECHNOLOGY_CATALOG.md#area-t3-1)

<a id="study-area-t3-2"></a>

## Serving & Decoding

모델 요청 처리와 분산 추론, 토큰 생성과 캐시, 디코딩 실행을 다룬다.

<a id="study-content-serving-cache"></a>

### [모델 서빙, Prefill/Decode와 KV Cache](../topics/README.md#content-serving-cache)

모델 요청의 처리 경로와 생성 단계, 캐시 및 분산 실행의 선택을 살펴본다.

- 원문 자료 예: [CS 349E 2026 가을: Lectures 3–15](https://cs349e.github.io/); [CS 349E 2026 가을: Prefill / Generation / Sharding KV cache / Inference engine / Appendix D](https://jax-ml.github.io/scaling-book/inference/); [CS 349E 2026 가을: Sharded matmul cases / tensor-parallel worked problems](https://jax-ml.github.io/scaling-book/sharding/) (Model Serving, 원 강의 L2 원리 설명, 필수)

<a id="study-content-speculative-decoding"></a>

### [Speculative Decoding의 후보와 검증](../topics/README.md#content-speculative-decoding)

후보 생성과 목표 모델의 검증을 나눠 생성 속도의 변화를 검토한다.

- 원문 자료 예: [CS 349E 2026 가을: Lectures 3–15](https://cs349e.github.io/); [CS 349E 2026 가을: Prefill / Generation / Sharding KV cache / Inference engine / Appendix D](https://jax-ml.github.io/scaling-book/inference/); [CS 349E 2026 가을: Sharded matmul cases / tensor-parallel worked problems](https://jax-ml.github.io/scaling-book/sharding/) (Speculative Decoding, 원 강의 L2 원리 설명, 필수)

[이 영역의 기술과 선수지식](../topics/TECHNOLOGY_CATALOG.md#area-t3-2)

<a id="study-area-t3-3"></a>

## Kernels & Compression

모델과 연산의 압축, GPU 커널과 컴파일러, 성능 측정과 최적화를 다룬다.

<a id="study-content-gpu-kernels"></a>

### [GPU 계산, 커널과 성능 측정](../topics/README.md#content-gpu-kernels)

실행 병목을 측정하고 GPU 커널의 정확성과 성능을 함께 확인한다.

- 원문 자료 예: [CS 349E 2026 가을: Lectures 3–15](https://cs349e.github.io/); [CS 349E 2026 가을: Arithmetic intensity / matmul worked problems](https://jax-ml.github.io/scaling-book/roofline/) (GPU & Parallel Computing, 원 강의 L2 원리 설명, 필수)

<a id="study-content-quantization-compilers"></a>

### [양자화와 컴파일러](../topics/README.md#content-quantization-compilers)

양자화와 컴파일러가 다루는 문제를 구분하고 추가로 확인할 자료를 정한다.

주제 개요와 참고 자료를 제공합니다.

- 원문 자료 예: [CS 349E 2026 가을: Lectures 3–15](https://cs349e.github.io/) (Quantization, 원 강의 L1 소개, 필수)

[이 영역의 기술과 선수지식](../topics/TECHNOLOGY_CATALOG.md#area-t3-3)

<a id="study-area-t3-4"></a>

## Infrastructure & Operations

GPU 클러스터와 처리 용량을 관리하고 서비스 목표와 추론 비용을 다룬다.

- [GPU Cluster Infrastructure](../topics/TECHNOLOGY_CATALOG.md#tech-gpu-clusters)
- [Capacity & SLO Management](../topics/TECHNOLOGY_CATALOG.md#tech-capacity-management)
- [Inference Cost Optimization](../topics/TECHNOLOGY_CATALOG.md#tech-inference-economics)

기술별 설명에서 정의와 연결된 자료를 확인할 수 있습니다.

<a id="courses"></a>

## Stanford 강의와 Syllabus

이 분야에 연결된 강의와 읽을 부분입니다. 강의 이름에서 선수지식과 과제, 평가 및 자료 목록을 볼 수 있습니다. 아래 연결은 강의 전체를 필수로 수강해야 한다는 뜻은 아닙니다.

### [CS 336: Language Modeling from Scratch](../courses/README.md#offering-stanford-cs336-2026-spring)

2026 봄 / [Syllabus와 강의계획](https://cs336.stanford.edu/)

**함께 읽을 주제**: [GPU 계산, 커널과 성능 측정](../topics/README.md#content-gpu-kernels), [분산 훈련과 체크포인트](../topics/README.md#content-distributed-training)

**이 분야에서 볼 내용**: [Distributed Training Systems](../topics/TECHNOLOGY_CATALOG.md#tech-distributed-training), [Training Checkpointing & Recovery](../topics/TECHNOLOGY_CATALOG.md#tech-training-checkpointing), [GPU Kernels](../topics/TECHNOLOGY_CATALOG.md#tech-gpu-kernels), [Triton Programming](../topics/TECHNOLOGY_CATALOG.md#tech-triton), [Performance Profiling & Benchmarking](../topics/TECHNOLOGY_CATALOG.md#tech-profiling)

### [CME 295: Transformers and Large Language Models](../courses/README.md#offering-stanford-cme295-2026-autumn)

2026 가을 / [Syllabus와 강의계획](https://cme295.stanford.edu/syllabus/)

**함께 읽을 주제**: [GPU 계산, 커널과 성능 측정](../topics/README.md#content-gpu-kernels), [분산 훈련과 체크포인트](../topics/README.md#content-distributed-training), [모델 서빙, Prefill/Decode와 KV Cache](../topics/README.md#content-serving-cache), [Speculative Decoding의 후보와 검증](../topics/README.md#content-speculative-decoding)

**이 분야에서 볼 내용**: [Distributed Training Systems](../topics/TECHNOLOGY_CATALOG.md#tech-distributed-training), [Training Checkpointing & Recovery](../topics/TECHNOLOGY_CATALOG.md#tech-training-checkpointing), [KV Cache Management](../topics/TECHNOLOGY_CATALOG.md#tech-kv-cache), [Speculative Decoding](../topics/TECHNOLOGY_CATALOG.md#tech-speculative-decoding), [GPU Kernels](../topics/TECHNOLOGY_CATALOG.md#tech-gpu-kernels)

### [CS 349E: Efficient ML Inference at Scale](../courses/README.md#offering-stanford-cs349e-2026-autumn)

2026 가을 / [Syllabus와 강의계획](https://cs349e.github.io/)

**함께 읽을 주제**: [GPU 계산, 커널과 성능 측정](../topics/README.md#content-gpu-kernels), [모델 서빙, Prefill/Decode와 KV Cache](../topics/README.md#content-serving-cache), [Speculative Decoding의 후보와 검증](../topics/README.md#content-speculative-decoding), [양자화와 컴파일러](../topics/README.md#content-quantization-compilers)

**이 분야에서 볼 내용**: [GPU & Parallel Computing](../topics/TECHNOLOGY_CATALOG.md#tech-gpu-computing), [Model Serving](../topics/TECHNOLOGY_CATALOG.md#tech-model-serving), [Distributed Inference](../topics/TECHNOLOGY_CATALOG.md#tech-distributed-inference), [Prefill, Decode & Disaggregation](../topics/TECHNOLOGY_CATALOG.md#tech-prefill-decode), [KV Cache Management](../topics/TECHNOLOGY_CATALOG.md#tech-kv-cache), [Speculative Decoding](../topics/TECHNOLOGY_CATALOG.md#tech-speculative-decoding), [Quantization](../topics/TECHNOLOGY_CATALOG.md#tech-quantization), [GPU Kernels](../topics/TECHNOLOGY_CATALOG.md#tech-gpu-kernels), [AI Compilers](../topics/TECHNOLOGY_CATALOG.md#tech-ai-compilers)

<details>
<summary>전체 기술 지도, 구현 선수지식과 권장 학습 흐름</summary>

## 학습 목표

모델의 실행 병목을 측정하고 품질, 지연, 처리량과 비용을 함께 개선한다.

<a id="technology-map"></a>

## 세부 기술 지도

![T3의 세부 영역과 소속 기술](../assets/technology-map-t3.svg)

[기술 지도 크게 보기](../assets/technology-map-t3.svg)

큰 상자는 세부 영역, 작은 상자는 소속 기술이다. 위치와 묶음은 분류를 보여주며 학습 순서를 뜻하지 않는다. 크게 보기에서 기술 이름을 누르면 정의와 참고 자료를 읽을 수 있다.

<details>
<summary>세부 영역의 범위</summary>

| 세부 영역 | 배우는 내용 |
| --- | --- |
| [Compute & Training Systems](../topics/TECHNOLOGY_CATALOG.md#area-t3-1) | GPU 병렬 계산과 분산 시스템, 분산 훈련과 훈련 상태 복구를 다룬다. |
| [Serving & Decoding](../topics/TECHNOLOGY_CATALOG.md#area-t3-2) | 모델 요청 처리와 분산 추론, 토큰 생성과 캐시, 디코딩 실행을 다룬다. |
| [Kernels & Compression](../topics/TECHNOLOGY_CATALOG.md#area-t3-3) | 모델과 연산의 압축, GPU 커널과 컴파일러, 성능 측정과 최적화를 다룬다. |
| [Infrastructure & Operations](../topics/TECHNOLOGY_CATALOG.md#area-t3-4) | GPU 클러스터와 처리 용량을 관리하고 서비스 목표와 추론 비용을 다룬다. |

</details>

<a id="prerequisites"></a>

<details>
<summary>직접 구현에 필요한 선수관계</summary>

선택한 기술을 직접 구현하기 전에 확인할 지식과 최소 수준이다. 기술의 분류나 아래의 권장 학습 흐름과 구분한다. API를 활용하는 모듈의 준비 사항은 해당 모듈에서 확인한다.

| 직접 구현할 기술 | 먼저 확인할 선수지식 |
| --- | --- |
| [GPU & Parallel Computing](../topics/TECHNOLOGY_CATALOG.md#tech-gpu-computing) | [Programming & Python](../topics/TECHNOLOGY_CATALOG.md#tech-programming) (L2 원리 설명) |
| [Distributed Training Systems](../topics/TECHNOLOGY_CATALOG.md#tech-distributed-training) | [GPU & Parallel Computing](../topics/TECHNOLOGY_CATALOG.md#tech-gpu-computing) (L2 원리 설명)<br>[Distributed Systems](../topics/TECHNOLOGY_CATALOG.md#tech-distributed-systems) (L2 원리 설명)<br>[Deep Learning Practice](../topics/TECHNOLOGY_CATALOG.md#tech-deep-learning) (L2 원리 설명) |
| [Training Checkpointing & Recovery](../topics/TECHNOLOGY_CATALOG.md#tech-training-checkpointing) | [Deep Learning Practice](../topics/TECHNOLOGY_CATALOG.md#tech-deep-learning) (L2 원리 설명)<br>[State, Storage & Transactions](../topics/TECHNOLOGY_CATALOG.md#tech-state-storage) (L2 원리 설명) |
| [Distributed Systems](../topics/TECHNOLOGY_CATALOG.md#tech-distributed-systems) | [Software Architecture & Design](../topics/TECHNOLOGY_CATALOG.md#tech-architecture) (L2 원리 설명)<br>[State, Storage & Transactions](../topics/TECHNOLOGY_CATALOG.md#tech-state-storage) (L2 원리 설명) |
| [Model Serving](../topics/TECHNOLOGY_CATALOG.md#tech-model-serving) | [Software Architecture & Design](../topics/TECHNOLOGY_CATALOG.md#tech-architecture) (L2 원리 설명)<br>[LLM Fundamentals](../topics/TECHNOLOGY_CATALOG.md#tech-llm-fundamentals) (L2 원리 설명) |
| [Distributed Inference](../topics/TECHNOLOGY_CATALOG.md#tech-distributed-inference) | [Model Serving](../topics/TECHNOLOGY_CATALOG.md#tech-model-serving) (L2 원리 설명)<br>[Distributed Systems](../topics/TECHNOLOGY_CATALOG.md#tech-distributed-systems) (L2 원리 설명) |
| [Prefill, Decode & Disaggregation](../topics/TECHNOLOGY_CATALOG.md#tech-prefill-decode) | [Model Serving](../topics/TECHNOLOGY_CATALOG.md#tech-model-serving) (L2 원리 설명)<br>[Transformers & Attention](../topics/TECHNOLOGY_CATALOG.md#tech-transformers) (L2 원리 설명) |
| [KV Cache Management](../topics/TECHNOLOGY_CATALOG.md#tech-kv-cache) | [Transformers & Attention](../topics/TECHNOLOGY_CATALOG.md#tech-transformers) (L2 원리 설명)<br>[State, Storage & Transactions](../topics/TECHNOLOGY_CATALOG.md#tech-state-storage) (L2 원리 설명) |
| [Speculative Decoding](../topics/TECHNOLOGY_CATALOG.md#tech-speculative-decoding) | [LLM Fundamentals](../topics/TECHNOLOGY_CATALOG.md#tech-llm-fundamentals) (L2 원리 설명)<br>[Probability](../topics/TECHNOLOGY_CATALOG.md#tech-probability) (L2 원리 설명) |
| [Quantization](../topics/TECHNOLOGY_CATALOG.md#tech-quantization) | [Linear Algebra](../topics/TECHNOLOGY_CATALOG.md#tech-linear-algebra) (L2 원리 설명) |
| [GPU Kernels](../topics/TECHNOLOGY_CATALOG.md#tech-gpu-kernels) | [GPU & Parallel Computing](../topics/TECHNOLOGY_CATALOG.md#tech-gpu-computing) (L2 원리 설명) |
| [Triton Programming](../topics/TECHNOLOGY_CATALOG.md#tech-triton) | [GPU Kernels](../topics/TECHNOLOGY_CATALOG.md#tech-gpu-kernels) (L2 원리 설명) |
| [Performance Profiling & Benchmarking](../topics/TECHNOLOGY_CATALOG.md#tech-profiling) | [Programming & Python](../topics/TECHNOLOGY_CATALOG.md#tech-programming) (L2 원리 설명) |

</details>

## 필요한 기초

[F1의 수학과 모델 원리](../foundations/ai-computational.md), [F2의 소프트웨어 개발과 검증](../foundations/software-engineering.md) 중 실습에 필요한 부분을 보충한다. 직접 구현에 필요한 선수지식은 각 기술의 설명에서, 모듈의 준비 사항은 역할별 과정에서 확인한다.

<a id="study-flow"></a>

## 학습 흐름

권장 학습 순서다. 모든 단계를 각 기술의 필수 선수조건으로 해석하지 않는다.

<a id="step-1"></a>

### 1. 계산과 실행 구조

연산과 메모리, 통신이 실행에 미치는 영향을 측정한다.

**주요 기술**: [GPU & Parallel Computing](../topics/TECHNOLOGY_CATALOG.md#tech-gpu-computing), [Distributed Systems](../topics/TECHNOLOGY_CATALOG.md#tech-distributed-systems), [Distributed Training Systems](../topics/TECHNOLOGY_CATALOG.md#tech-distributed-training)

**개념과 실습**

- [GPU 계산, 커널과 성능 측정](../topics/README.md#content-gpu-kernels)
- [분산 훈련과 체크포인트](../topics/README.md#content-distributed-training)

<a id="step-2"></a>

### 2. serving과 측정

요청을 처리하는 경로를 구성하고 병목을 찾는다.

**주요 기술**: [Model Serving](../topics/TECHNOLOGY_CATALOG.md#tech-model-serving), [Prefill, Decode & Disaggregation](../topics/TECHNOLOGY_CATALOG.md#tech-prefill-decode), [KV Cache Management](../topics/TECHNOLOGY_CATALOG.md#tech-kv-cache), [Performance Profiling & Benchmarking](../topics/TECHNOLOGY_CATALOG.md#tech-profiling)

**개념과 실습**

- [GPU 계산, 커널과 성능 측정](../topics/README.md#content-gpu-kernels)
- [모델 서빙, Prefill/Decode와 KV Cache](../topics/README.md#content-serving-cache)

<a id="step-3"></a>

### 3. 추론 최적화

품질을 확인하며 실행 전략을 바꾸고 성능을 비교한다.

**주요 기술**: [Quantization](../topics/TECHNOLOGY_CATALOG.md#tech-quantization), [Speculative Decoding](../topics/TECHNOLOGY_CATALOG.md#tech-speculative-decoding), [GPU Kernels](../topics/TECHNOLOGY_CATALOG.md#tech-gpu-kernels), [Triton Programming](../topics/TECHNOLOGY_CATALOG.md#tech-triton)

**개념과 실습**

- [GPU 계산, 커널과 성능 측정](../topics/README.md#content-gpu-kernels)
- [Speculative Decoding의 후보와 검증](../topics/README.md#content-speculative-decoding)
- [양자화와 컴파일러](../topics/README.md#content-quantization-compilers)

<a id="step-4"></a>

### 4. 확장과 운영

부하와 자원 조건에 맞춰 용량과 비용을 계획한다.

**주요 기술**: [Distributed Inference](../topics/TECHNOLOGY_CATALOG.md#tech-distributed-inference), [GPU Cluster Infrastructure](../topics/TECHNOLOGY_CATALOG.md#tech-gpu-clusters), [Capacity & SLO Management](../topics/TECHNOLOGY_CATALOG.md#tech-capacity-management), [Inference Cost Optimization](../topics/TECHNOLOGY_CATALOG.md#tech-inference-economics)

**개념과 실습**

- [모델 서빙, Prefill/Decode와 KV Cache](../topics/README.md#content-serving-cache)

## 통합 프로젝트

품질과 성능, 비용을 비교한 모델 실행 시스템

### 프로젝트에서 확인할 것

| 품질 요건 | 확인할 결과물 |
| --- | --- |
| [Q1 Evaluation & Reliability](../quality/requirements.md#requirement-q1) | 정확성, 부하, tail latency 검사 |
| [Q2 Security & Identity](../quality/requirements.md#requirement-q2) | tenant, 장치, serving 격리 |
| [Q3 Observability & Operations](../quality/requirements.md#requirement-q3) | SLO, profile, 장애 복구 |
| [Q4 Data Governance](../quality/requirements.md#requirement-q4) | 요청, cache 보존과 삭제 |
| [Q5 AI Economics](../quality/requirements.md#requirement-q5) | GPU, 요청당 원가 |
| [Q6 Human-AI Operations](../quality/requirements.md#requirement-q6) | incident 책임, 운영 이관 |

## 관련 학습 과정

| 과정 | 이 트랙과의 연결 |
| --- | --- |
| [Model Engineer](../pathways/model-engineer.md) | 다른 트랙과 함께 사용하는 분야 |
| [AI Platform Engineer](../pathways/platform-engineer.md) | 이 과정의 핵심 분야 |

</details>

[이 분야의 학습 주제](../topics/README.md#content-area-t3) / [도메인](../domains/README.md) / [모달리티](../modalities/README.md) / [다른 트랙 보기](README.md) / [전체 지도](../../README.md)
