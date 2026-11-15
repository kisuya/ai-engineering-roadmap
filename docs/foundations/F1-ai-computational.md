# F1 AI & Computational Foundations

AI의 수학과 통계, 알고리즘과 모델 원리를 설명하고 계산한다.

주제 제목에서 설명과 실습으로, 원문 링크에서 참고 강의의 자료로 바로 이동할 수 있습니다.

## 세부 영역

- <a id="study-area-f1-1"></a>[Mathematics & Statistics](../topics/TECHNOLOGY_CATALOG.md#area-f1-1): 벡터와 미분, 확률과 통계, 최적화와 정보이론으로 AI의 계산과 불확실성을 다룬다.
- <a id="study-area-f1-2"></a>[Algorithms & Artificial Intelligence](../topics/TECHNOLOGY_CATALOG.md#area-f1-2): 자료구조와 알고리즘, 상태 공간 탐색, 논리와 확률적 추론을 다룬다.
- <a id="study-area-f1-3"></a>[Machine Learning & Neural Foundations](../topics/TECHNOLOGY_CATALOG.md#area-f1-3): Machine Learning과 신경망, 역전파와 Deep Learning, LLM의 기본 동작을 다룬다.
- <a id="study-area-f1-4"></a>[Numerical Methods](../topics/TECHNOLOGY_CATALOG.md#area-f1-4): 연속 과정과 미분방정식을 수치적으로 계산하고 근사 오차를 다룬다.

## 학습할 내용

Syllabus의 주제를 학습 항목으로 묶었습니다. 각 Step에서 공부할 개념을 보고 설명과 실습, 강의자료로 이어갈 수 있습니다.

1. [신경망과 역전파](#study-f1-neural)
2. [Language Model의 동작](#study-f1-language-models)

<a id="study-f1-neural"></a>

<a id="study-content-neural-foundations"></a>

### Step 1. 신경망과 역전파

행렬 연산과 미분을 신경망의 계산 및 파라미터 갱신으로 연결한다.

- <a id="topic-f1-neural-vectors"></a>[벡터와 행렬 연산, 벡터화](../topics/TECHNOLOGY_CATALOG.md#tech-calculus) / [Neural Networks & Backpropagation](../topics/TECHNOLOGY_CATALOG.md#tech-neural-networks)
- <a id="topic-f1-neural-backprop"></a>[계산 그래프와 Backpropagation](../topics/TECHNOLOGY_CATALOG.md#tech-calculus) / [Neural Networks & Backpropagation](../topics/TECHNOLOGY_CATALOG.md#tech-neural-networks)
- <a id="topic-f1-neural-gradients"></a>[RNN과 기울기 소실 문제](../topics/TECHNOLOGY_CATALOG.md#tech-deep-learning)
- <a id="topic-f1-neural-torch"></a>[PyTorch로 신경망 계산하기](../topics/TECHNOLOGY_CATALOG.md#tech-neural-networks)

**설명과 실습**: [역전파와 신경망 실험](../topics/README.md#content-neural-foundations)

**강의에서 볼 부분**

- [CS 224N 2026 겨울: Jan 13: Backpropagation and Neural Network Basics; Jan 16: PyTorch Tutorial Session](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/)
- [CS 224N 2026 겨울: Jan 15: Language Models and RNNs](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/)
- [CS 336 2026 봄: Lecture 2: PyTorch, FLOPs, memory, arithmetic intensity](https://cs336.stanford.edu/)

<a id="study-f1-language-models"></a>

<a id="study-content-llm-foundations"></a>

### Step 2. Language Model의 동작

문장 생성의 원리와 모델 활용의 범위를 살펴본다.

- <a id="topic-f1-language-models-next-token"></a>[Language Modeling과 다음 토큰 예측](../topics/TECHNOLOGY_CATALOG.md#tech-llm-fundamentals)
- <a id="topic-f1-language-models-pipeline"></a>[Pretraining과 Post-training의 역할](../topics/TECHNOLOGY_CATALOG.md#tech-llm-fundamentals)
- <a id="topic-f1-language-models-inference"></a>[추론 실행과 Test-time Compute](../topics/TECHNOLOGY_CATALOG.md#tech-llm-fundamentals)
- <a id="topic-f1-language-models-limits"></a>[Hallucination과 모델을 활용할 때의 한계](../topics/TECHNOLOGY_CATALOG.md#tech-llm-fundamentals)

**설명과 실습**: [LLM의 동작과 활용의 경계](../topics/README.md#content-llm-foundations)

**강의에서 볼 부분**

- [CS 224N 2026 겨울: Jan 15: Language Models and RNNs](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/)
- [CME 295 2026 가을: Lecture 2: Large Language Models](https://cme295.stanford.edu/syllabus/)
- [CS 329Z 2026 가을: Sep 28: LLMs for Builders](https://cs329z.stanford.edu/)
- [CS 329A 2025 가을: Sep 26: Test-time Compute Scaling](https://cs329a.stanford.edu/)
- [CS 224V 2026 가을: Oct 19: How to RAG without hallucination (WikiChat)](https://web.stanford.edu/class/cs224v/schedule.html)
- [MS&E 203 2026 가을: Week 1: Why AI Products Are Different](https://www.msande203.com/syllabus/)

Step 번호는 권장 정리 순서입니다. 직접 구현에 필요한 선수지식은 각 기술의 설명에서 따로 확인할 수 있습니다.

<a id="project-assessment"></a>

## 프로젝트 평가 기준

각 분야에서 확인할 학습 목표와 결과물입니다. 실제 서비스의 운영 조건은 적용 환경과 책임 범위에 맞춰 별도로 확인합니다.

| 확인할 항목 | 학습 수준 | 확인할 결과물 |
| --- | --- | --- |
| <a id="assessment-q1"></a>[품질과 회귀 검사](../tracks/T5-evaluation-trust.md#quality-assurance) | L2 | 추정 오차와 재현 계산 |
| <a id="assessment-q2"></a>[보안과 권한](../tracks/T5-evaluation-trust.md#engineering-q2) | L2 | 실험 입력, 코드의 접근 경계 |
| <a id="assessment-q3"></a>[관측과 복구](../tracks/T3-systems-inference.md#engineering-q3) | L2 | 실험 seed, 설정, 실행 기록 |
| <a id="assessment-q4"></a>[데이터의 출처와 관리](../tracks/T1-data-knowledge.md#engineering-q4) | L2 | 연습 데이터 출처와 이용 조건 |
| <a id="assessment-q5"></a>[비용과 자원](../tracks/T3-systems-inference.md#engineering-q5) | L2 | 실험 자원 예산 |
| <a id="assessment-q6"></a>[사람의 승인과 책임](../tracks/T4-applications-agents.md#engineering-q6) | L2 | 가정, 결론의 사람 검토 |

<details>
<summary>전체 기술 분류와 권장 학습 흐름, 통합 프로젝트</summary>

## 세부 영역

| 영역 | 다루는 내용 | 기술 |
| --- | --- | --- |
| [F1.1 Mathematics & Statistics](../topics/TECHNOLOGY_CATALOG.md#area-f1-1) | 벡터와 미분, 확률과 통계, 최적화와 정보이론으로 AI의 계산과 불확실성을 다룬다. | [Linear Algebra](../topics/TECHNOLOGY_CATALOG.md#tech-linear-algebra), [Multivariable Calculus](../topics/TECHNOLOGY_CATALOG.md#tech-calculus), [Probability](../topics/TECHNOLOGY_CATALOG.md#tech-probability), [Statistics & Inference](../topics/TECHNOLOGY_CATALOG.md#tech-statistics), [Optimization](../topics/TECHNOLOGY_CATALOG.md#tech-optimization), [Information Theory](../topics/TECHNOLOGY_CATALOG.md#tech-information-theory) |
| [F1.2 Algorithms & Artificial Intelligence](../topics/TECHNOLOGY_CATALOG.md#area-f1-2) | 자료구조와 알고리즘, 상태 공간 탐색, 논리와 확률적 추론을 다룬다. | [Algorithms & Data Structures](../topics/TECHNOLOGY_CATALOG.md#tech-algorithms), [Artificial Intelligence & Search](../topics/TECHNOLOGY_CATALOG.md#tech-ai-search), [Logic & Probabilistic Reasoning](../topics/TECHNOLOGY_CATALOG.md#tech-knowledge-logic) |
| [F1.3 Machine Learning & Neural Foundations](../topics/TECHNOLOGY_CATALOG.md#area-f1-3) | Machine Learning과 신경망, 역전파와 Deep Learning, LLM의 기본 동작을 다룬다. | [Machine Learning Fundamentals](../topics/TECHNOLOGY_CATALOG.md#tech-machine-learning), [Neural Networks & Backpropagation](../topics/TECHNOLOGY_CATALOG.md#tech-neural-networks), [Deep Learning Practice](../topics/TECHNOLOGY_CATALOG.md#tech-deep-learning), [LLM Fundamentals](../topics/TECHNOLOGY_CATALOG.md#tech-llm-fundamentals) |
| [F1.4 Numerical Methods](../topics/TECHNOLOGY_CATALOG.md#area-f1-4) | 연속 과정과 미분방정식을 수치적으로 계산하고 근사 오차를 다룬다. | [Numerical Methods & Differential Equations](../topics/TECHNOLOGY_CATALOG.md#tech-numerical-methods) |

위 묶음은 분류다. 실제 구현 선수지식은 각 기술의 설명에서 따로 확인한다.

## 학습 흐름

수학과 알고리즘으로 AI의 원리를 설명하고 작은 모델 실험을 해석한다.

다음은 권장 구성이다. 모든 단계를 모든 기술의 필수 선수조건으로 사용하지 않는다.

| 단계 | 주요 기술 | 학습 후 수행 |
| --- | --- | --- |
| 수학과 통계 | [Linear Algebra](../topics/TECHNOLOGY_CATALOG.md#tech-linear-algebra), [Multivariable Calculus](../topics/TECHNOLOGY_CATALOG.md#tech-calculus), [Probability](../topics/TECHNOLOGY_CATALOG.md#tech-probability), [Statistics & Inference](../topics/TECHNOLOGY_CATALOG.md#tech-statistics), [Optimization](../topics/TECHNOLOGY_CATALOG.md#tech-optimization) | 계산과 추정 결과를 검산하고 가정을 설명한다. |
| 알고리즘과 추론 | [Algorithms & Data Structures](../topics/TECHNOLOGY_CATALOG.md#tech-algorithms), [Artificial Intelligence & Search](../topics/TECHNOLOGY_CATALOG.md#tech-ai-search), [Logic & Probabilistic Reasoning](../topics/TECHNOLOGY_CATALOG.md#tech-knowledge-logic) | 문제를 정식화하고 탐색과 추론 방법을 비교한다. |
| ML과 신경망 | [Machine Learning Fundamentals](../topics/TECHNOLOGY_CATALOG.md#tech-machine-learning), [Neural Networks & Backpropagation](../topics/TECHNOLOGY_CATALOG.md#tech-neural-networks), [Deep Learning Practice](../topics/TECHNOLOGY_CATALOG.md#tech-deep-learning) | 작은 모델을 훈련하고 오류와 일반화를 분석한다. |
| 모델의 동작과 활용 | [LLM Fundamentals](../topics/TECHNOLOGY_CATALOG.md#tech-llm-fundamentals), [Model Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-model-evaluation) | 훈련과 추론을 구분하고 생성 결과와 모델 출력의 한계를 설명한다. |

## 개념과 실습

[역전파와 신경망 실험](../topics/README.md#content-neural-foundations), [LLM의 동작과 활용의 경계](../topics/README.md#content-llm-foundations)

## 통합 프로젝트

계산 노트와 작은 모델의 재현 가능한 실험

</details>


[이 파트의 전체 구성](../../README.md#foundations) / [전체 지도](../../README.md)
