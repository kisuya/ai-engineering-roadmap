# F1 AI & Computational Foundations

벡터 연산과 확률에서 출발해 모델이 예측을 만들고 오차로부터 파라미터를 조정하는 과정을 익힌다. 탐색 문제에서는 상태와 행동을 정의하고 후보를 비교해 해를 찾는다.

<a id="학습할-내용"></a>

## 세부 영역

- [Mathematics & Statistics](#study-area-f1-1)에서 벡터 연산, 손실, 조건부확률을 계산한다.
- [Algorithms & Artificial Intelligence](#study-area-f1-2)에서 그래프의 최단 경로를 찾고 관측에 따라 판단을 갱신한다.
- [Machine Learning & Neural Foundations](#study-area-f1-3)에서 역전파를 검산하고 다음 토큰의 확률을 해석한다.
- [Numerical Methods](#study-area-f1-4)에서 시간 간격을 줄여 근사 오차를 비교한다.

<a id="study-area-f1-1"></a>

### Mathematics & Statistics

벡터와 미분, 확률과 통계, 최적화와 정보이론으로 AI의 계산과 불확실성을 다룬다.

#### 벡터, 손실과 최적화

입력의 각 특성에 가중치를 곱해 예측 점수를 만든다. 정답에 낮은 확률을 줄수록 교차엔트로피 손실이 커지고, 기울기는 가중치를 조금 바꿨을 때 손실이 어떻게 변하는지 알려준다.

**로드맵 실습** 입력 두 행 `[1, 2]`, `[0, 3]`에 가중치 `[2, -1]`을 곱한다. 행별 내적으로 구한 두 점수 `0, -3`이 행렬 곱 결과와 같은지 확인한다. 정답에 부여한 확률이 0.8에서 0.4로 줄면 손실 `−ln(p)`가 얼마나 증가하는지도 계산한다. 두 손실의 차이는 ln(2), 약 0.693이다.

**원문에서 읽을 부분** CS224N 2026 겨울에서 입력과 가중치의 모양, 교차엔트로피, 가중치 갱신식을 순서대로 본다. [Lecture 3, PDF 12~14쪽과 18~20쪽](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture03-neuralnets.pdf#page=12)

#### 확률과 표본 통계

조건을 정하면 비율의 분모가 달라진다. 작은 표본에서는 한 건의 관측만 달라져도 같은 모델의 정확도가 다르게 보인다.

**로드맵 실습** 전체 10건 중 7건, 이 중 짧은 질문 4건 중 2건을 맞혔다. 전체 정확도와 짧은 질문의 정확도를 각각 구한다. 짧은 질문에서 틀린 한 건을 맞혔을 때 두 비율을 다시 계산한다. 전체에서는 10%p, 짧은 질문에서는 25%p가 오르는 이유를 분모로 설명한다.

**원문에서 읽을 부분** Stanford CS229의 확률 복습 노트에서 조건부확률의 분모가 무엇인지 확인한다. [보충 읽기, 1.1절과 3.4절](https://cs229.stanford.edu/section/cs229-prob.pdf#page=2)

**관련 기술**

- <a id="topic-f1-neural-vectors"></a>[벡터와 행렬 연산, 벡터화](../topics/TECHNOLOGY_CATALOG.md#tech-linear-algebra) / [Neural Networks & Backpropagation](../topics/TECHNOLOGY_CATALOG.md#tech-neural-networks)
- [Multivariable Calculus](../topics/TECHNOLOGY_CATALOG.md#tech-calculus): 미분과 연쇄법칙으로 변화율을 계산한다.
- [Probability](../topics/TECHNOLOGY_CATALOG.md#tech-probability): 불확실성을 분포, 조건부 확률, 기댓값으로 표현한다.
- [Statistics & Inference](../topics/TECHNOLOGY_CATALOG.md#tech-statistics): 표본으로부터 모집단에 대한 불확실성을 추론한다.
- [Optimization](../topics/TECHNOLOGY_CATALOG.md#tech-optimization): 목적함수와 제약 아래 해를 탐색한다.
- [Information Theory](../topics/TECHNOLOGY_CATALOG.md#tech-information-theory): 엔트로피, 교차엔트로피, KL로 정보와 분포 차이를 표현한다.

<a id="study-area-f1-2"></a>

### Algorithms & Artificial Intelligence

자료구조와 알고리즘, 상태 공간 탐색, 논리와 확률적 추론을 다룬다.

#### 너비 우선 탐색(BFS)

BFS는 출발점에서 간선 하나로 닿는 정점부터 방문한다. 간선 비용이 같으면 목표 정점을 처음 발견한 깊이가 최단 거리다.

**로드맵 실습** 방향 간선 A→B, A→C, B→D, C→E, E→D를 그린다. A에서 시작해 깊이별 방문 집합과 부모를 기록하고 D까지의 경로를 복원한다. B→D를 지우면 최단 거리가 2에서 3으로 바뀌는지 확인한다.

**원문에서 읽을 부분** 인접 리스트에서 이웃을 찾는 법과 부모를 이용해 경로를 복원하는 법을 읽는다. [MIT 6.006 2020 봄 보충 강의노트, Lecture 9 PDF 3~4쪽](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/196a95604877d326c6586e60477b59d4_MIT6_006S20_lec9.pdf#page=3)

#### 관측에 따른 추론

논리적 제약으로 불가능한 후보를 제외할 수 있다. 관측 뒤에도 여러 후보가 남으면 각 후보에서 그 관측이 얼마나 자주 일어나는지 비교한다.

**로드맵 실습** 빨간 공만 든 주머니와 빨강과 파랑이 반씩 든 주머니 중 하나를 같은 확률로 고른다. 파란 공을 뽑으면 어느 주머니를 제외할 수 있는가? 빨간 공을 뽑았다면 두 주머니에서 그 결과가 나올 확률을 표로 적는다. 빨간 공을 본 뒤 첫 주머니일 확률은 2/3이다.

**원문에서 읽을 부분** 조건부확률의 두 방향을 바꾸는 식에 주머니를 고를 확률과 각 주머니에서 빨간 공이 나올 확률을 대입한다. [Stanford CS229 보충 노트, PDF 8쪽 3.5절 Bayes의 규칙](https://cs229.stanford.edu/section/cs229-prob.pdf#page=8)

**관련 기술**

- [Algorithms & Data Structures](../topics/TECHNOLOGY_CATALOG.md#tech-algorithms): 효율적인 자료구조와 절차를 선택한다.
- [Artificial Intelligence & Search](../topics/TECHNOLOGY_CATALOG.md#tech-ai-search): 상태, 목표, 탐색, 의사결정으로 AI 문제를 정식화한다.
- [Logic & Probabilistic Reasoning](../topics/TECHNOLOGY_CATALOG.md#tech-knowledge-logic): 논리 제약과 확률적 추론의 기본을 이해한다.

<a id="study-area-f1-3"></a>

### Machine Learning & Neural Foundations

Machine Learning과 신경망, 역전파와 Deep Learning, LLM의 기본 동작을 다룬다.

<a id="study-f1-neural"></a>

<a id="study-content-neural-foundations"></a>

#### 신경망과 역전파

순전파 때 계산한 중간값을 이용해 손실의 기울기를 뒤에서부터 구한다. RNN에서는 같은 가중치를 여러 시점에 재사용하므로 먼 과거의 입력에서 온 기울기가 작아질 수 있다.

**로드맵 실습** ReLU 하나의 손실을 손으로 미분한 뒤 수치미분이나 PyTorch 자동미분과 대조한다. 매 시점의 미분값이 0.5라면 이를 두 번 곱할 때와 열 번 곱할 때의 차이도 계산한다. [입력과 검산값](../topics/README.md#lab-neural-foundations)

**원문에서 읽을 부분** 계산 그래프의 순전파와 역전파를 먼저 보고, 같은 연쇄법칙을 시간축에 적용한 그림을 읽는다. [CS224N 2026 겨울 Lecture 3, PDF 56~59쪽](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture03-neuralnets.pdf#page=56), [Lecture 4, PDF 41~46쪽](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture04-rnnlm.pdf#page=41)

- <a id="topic-f1-neural-backprop"></a>[계산 그래프와 Backpropagation](../topics/TECHNOLOGY_CATALOG.md#tech-neural-networks) / [Multivariable Calculus](../topics/TECHNOLOGY_CATALOG.md#tech-calculus)
- <a id="topic-f1-neural-gradients"></a>[RNN과 기울기 소실 문제](../topics/TECHNOLOGY_CATALOG.md#tech-deep-learning)
- <a id="topic-f1-neural-torch"></a>[PyTorch로 신경망 계산하기](../topics/TECHNOLOGY_CATALOG.md#tech-neural-networks)

<details>
<summary>관련 강의 일정</summary>

- [CS 224N 2026 겨울: Jan 13: Backpropagation and Neural Network Basics; Jan 16: PyTorch Tutorial Session](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/)
- [CS 224N 2026 겨울: Jan 15: Language Models and RNNs](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/)
- [CS 336 2026 봄: Lecture 2: PyTorch, FLOPs, memory, arithmetic intensity](https://cs336.stanford.edu/)

</details>

<a id="study-f1-language-models"></a>

<a id="study-content-llm-foundations"></a>

#### Language Model의 동작

문맥이 달라지면 모델이 다음 토큰에 부여하는 확률도 달라진다. 사전훈련과 SFT는 파라미터를 갱신한다. 추론할 때 예시를 추가하거나 후보 답변을 여러 개 생성하는 방식은 입력이나 계산량을 바꾼다.

**로드맵 실습** 같은 앞말 뒤에 나온 단어 세 개로 다음 단어의 확률표를 만든다. 가장 높은 확률의 단어를 고를 때와 분포에서 표본을 뽑을 때 가능한 결과를 비교한다. [예시 문장과 확인 질문](../topics/README.md#lab-llm-foundations)

**원문에서 읽을 부분** 다음 토큰 예측을 사전훈련 목표로 쓰는 장면과 입력 및 모범 답변 쌍으로 SFT를 하는 장면을 비교한다. [CME295 2026 가을 Lecture 3, PDF 11~12쪽과 42~43쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf#page=11)

- <a id="topic-f1-language-models-next-token"></a>[Language Modeling과 다음 토큰 예측](../topics/TECHNOLOGY_CATALOG.md#tech-llm-fundamentals)
- <a id="topic-f1-language-models-pipeline"></a>[Pretraining과 Post-training의 역할](../topics/TECHNOLOGY_CATALOG.md#tech-llm-fundamentals)
- <a id="topic-f1-language-models-inference"></a>[추론 실행과 Test-time Compute](../topics/TECHNOLOGY_CATALOG.md#tech-llm-fundamentals)
- <a id="topic-f1-language-models-limits"></a>[Hallucination과 모델을 활용할 때의 한계](../topics/TECHNOLOGY_CATALOG.md#tech-llm-fundamentals)

<details>
<summary>관련 강의 일정</summary>

- [CS 224N 2026 겨울: Jan 15: Language Models and RNNs](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/)
- [CME 295 2026 가을: Lecture 2: Large Language Models](https://cme295.stanford.edu/syllabus/)
- [CS 329Z 2026 가을: Sep 28: LLMs for Builders](https://cs329z.stanford.edu/)
- [CS 329A 2025 가을: Sep 26: Test-time Compute Scaling](https://cs329a.stanford.edu/)
- [CS 224V 2026 가을: Oct 19: How to RAG without hallucination (WikiChat)](https://web.stanford.edu/class/cs224v/schedule.html)
- [MS&E 203 2026 가을: Week 1: Why AI Products Are Different](https://www.msande203.com/syllabus/)

</details>

#### 훈련 결과와 일반화

훈련에 쓰지 않은 예제에서 예측을 평가한다. 검증 데이터로 모델을 선택하고, 선택이 끝나면 테스트 데이터에서 성능을 확인한다. [Machine Learning Fundamentals](../topics/TECHNOLOGY_CATALOG.md#tech-machine-learning)

**로드맵 실습** 같은 검증 사례 10개에서 모델 A는 8개, B는 7개를 맞혔다. 훈련 손실은 B가 더 낮다. 검증 정확도를 기준으로 모델을 선택하고, 최종 테스트셋을 언제 사용할지 한 줄로 적는다.

**원문에서 읽을 부분** 의존 구문 분석기가 각 단어의 지배소를 맞혔는지 측정하는 지표 UAS를 읽는다. 과제는 검증셋의 최고 UAS와 테스트셋에서 얻은 UAS를 보고하도록 한다. [CS224N 2026 겨울 A2, 3번 PDF 7~8쪽](https://web.stanford.edu/class/cs224n/assignments_w26/a2.pdf#page=7)

<a id="study-area-f1-4"></a>

### Numerical Methods

연속 과정과 미분방정식을 수치적으로 계산하고 근사 오차를 다룬다.

#### 미분방정식의 수치 근사

전진 오일러 방법은 현재 위치의 기울기로 한 걸음 뒤의 값을 예측한다. 걸음의 크기를 바꿔 오차를 비교한다. [Numerical Methods & Differential Equations](../topics/TECHNOLOGY_CATALOG.md#tech-numerical-methods)

**로드맵 실습** 초기값 y(0)=1인 방정식 y′=−y를 전진 오일러 방법으로 푼다. 매번 현재 값에 (−y)×h를 더해 t=1까지 진행한다. 간격 h가 0.5와 0.25일 때 각각 0.25와 약 0.3164가 나온다. 정확한 값 exp(−1)과의 절대 오차가 어느 쪽에서 작은지 기록한다.

**원문에서 읽을 부분** 접선 기울기로 다음 지점의 값을 추정하는 그림과 반복 계산식을 읽는다. [MIT 18.03SC 2011 가을 보충 노트, Euler’s Method PDF 1~3쪽](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/28e86f0df95d073b990667eb2aae49bc_MIT18_03SCF11_s3_1text.pdf#page=1)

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

<a id="세부-영역-1"></a>

## 세부 영역별 기술 목록

| 영역 | 기술 |
| --- | --- |
| [F1.1 Mathematics & Statistics](../topics/TECHNOLOGY_CATALOG.md#area-f1-1) | [Linear Algebra](../topics/TECHNOLOGY_CATALOG.md#tech-linear-algebra), [Multivariable Calculus](../topics/TECHNOLOGY_CATALOG.md#tech-calculus), [Probability](../topics/TECHNOLOGY_CATALOG.md#tech-probability), [Statistics & Inference](../topics/TECHNOLOGY_CATALOG.md#tech-statistics), [Optimization](../topics/TECHNOLOGY_CATALOG.md#tech-optimization), [Information Theory](../topics/TECHNOLOGY_CATALOG.md#tech-information-theory) |
| [F1.2 Algorithms & Artificial Intelligence](../topics/TECHNOLOGY_CATALOG.md#area-f1-2) | [Algorithms & Data Structures](../topics/TECHNOLOGY_CATALOG.md#tech-algorithms), [Artificial Intelligence & Search](../topics/TECHNOLOGY_CATALOG.md#tech-ai-search), [Logic & Probabilistic Reasoning](../topics/TECHNOLOGY_CATALOG.md#tech-knowledge-logic) |
| [F1.3 Machine Learning & Neural Foundations](../topics/TECHNOLOGY_CATALOG.md#area-f1-3) | [Machine Learning Fundamentals](../topics/TECHNOLOGY_CATALOG.md#tech-machine-learning), [Neural Networks & Backpropagation](../topics/TECHNOLOGY_CATALOG.md#tech-neural-networks), [Deep Learning Practice](../topics/TECHNOLOGY_CATALOG.md#tech-deep-learning), [LLM Fundamentals](../topics/TECHNOLOGY_CATALOG.md#tech-llm-fundamentals) |
| [F1.4 Numerical Methods](../topics/TECHNOLOGY_CATALOG.md#area-f1-4) | [Numerical Methods & Differential Equations](../topics/TECHNOLOGY_CATALOG.md#tech-numerical-methods) |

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
