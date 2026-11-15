# F1 AI & Computational Foundations

AI의 수학과 통계, 알고리즘과 모델 원리를 설명하고 계산한다.

주제 제목에서 설명과 실습으로, 원문 링크에서 참고 강의의 자료로 바로 이동할 수 있습니다.

<a id="study-area-f1-1"></a>

## Mathematics & Statistics

벡터와 미분, 확률과 통계, 최적화와 정보이론으로 AI의 계산과 불확실성을 다룬다.

- [역전파와 신경망 실험](../topics/README.md#content-neural-foundations)

- [Linear Algebra](../topics/TECHNOLOGY_CATALOG.md#tech-linear-algebra)
- [Multivariable Calculus](../topics/TECHNOLOGY_CATALOG.md#tech-calculus)
- [Probability](../topics/TECHNOLOGY_CATALOG.md#tech-probability)
- [Statistics & Inference](../topics/TECHNOLOGY_CATALOG.md#tech-statistics)
- [Optimization](../topics/TECHNOLOGY_CATALOG.md#tech-optimization)
- [Information Theory](../topics/TECHNOLOGY_CATALOG.md#tech-information-theory)

<a id="study-area-f1-2"></a>

## Algorithms & Artificial Intelligence

자료구조와 알고리즘, 상태 공간 탐색, 논리와 확률적 추론을 다룬다.

- [Algorithms & Data Structures](../topics/TECHNOLOGY_CATALOG.md#tech-algorithms)
- [Artificial Intelligence & Search](../topics/TECHNOLOGY_CATALOG.md#tech-ai-search)
- [Logic & Probabilistic Reasoning](../topics/TECHNOLOGY_CATALOG.md#tech-knowledge-logic)

기술별 설명에서 정의와 연결된 자료를 확인할 수 있습니다.

<a id="study-area-f1-3"></a>

## Machine Learning & Neural Foundations

Machine Learning과 신경망, 역전파와 Deep Learning, LLM의 기본 동작을 다룬다.

<a id="study-content-neural-foundations"></a>

### [역전파와 신경망 실험](../topics/README.md#content-neural-foundations)

손실, 미분과 역전파를 작은 신경망 실험으로 연결한다.

- 원문 자료 예: [CS 224N 2026 겨울: A2 parts 1–3, PDF 1, 2, 4, 5, 7, 8쪽](https://web.stanford.edu/class/cs224n/assignments_w26/a2.pdf) (Multivariable Calculus, 원 강의 L2 원리 설명, 필수)

<a id="study-content-llm-foundations"></a>

### [LLM의 동작과 활용의 경계](../topics/README.md#content-llm-foundations)

토큰 예측과 문맥, 샘플링을 이해하고 모델 훈련과 API 활용을 구분한다.

- 원문 자료 예: [CME 295 2026 가을: Lecture 3: training and adaptation, PDF 11, 12, 42, 43, 53, 54, 55, 70, 71, 87, 88, 128, 129쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf) (LLM Fundamentals, 원 강의 L2 원리 설명, 필수)

[이 영역의 기술과 선수지식](../topics/TECHNOLOGY_CATALOG.md#area-f1-3)

<a id="study-area-f1-4"></a>

## Numerical Methods

연속 과정과 미분방정식을 수치적으로 계산하고 근사 오차를 다룬다.

- [Numerical Methods & Differential Equations](../topics/TECHNOLOGY_CATALOG.md#tech-numerical-methods)

기술별 설명에서 정의와 연결된 자료를 확인할 수 있습니다.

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

[분야별 품질 요건과 결과물](../quality/requirements.md)

[이 파트의 전체 구성](README.md) / [전체 학습 과정](../CURRICULUM.md) / [전체 지도](../../README.md)
