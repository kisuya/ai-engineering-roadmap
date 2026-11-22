# 주제별 학습

각 주제의 원리와 예제를 읽고, 실습과 확인 질문으로 이해한 내용을 점검한다. 기술의 분류와 선수관계는 [분야별 상세](TECHNOLOGY_CATALOG.md), 과정별 학습 흐름은 [학습 과정](../pathways/README.md)에서 볼 수 있다.

각 주제의 **Stanford 강의에서 배우는 내용**에는 원 강의가 다룬 부분과 자료의 위치를 적었다. **실습과 확인 기준**은 이 로드맵의 연습문제다. [문서 도우미 실습](../pathways/f2-t4-pilot.md)에는 합성 문서, 모의 API와 시작 코드가 있다.

<a id="contents"></a>

## 분야별 주제

| 분야 | 학습 주제 |
| --- | --- |
| [F1 AI & Computational Foundations](#content-area-f1) | [역전파와 신경망 실험](#content-neural-foundations), [LLM의 동작과 활용의 경계](#content-llm-foundations) |
| [F2 Modern Software Engineering](#content-area-f2) | [요구사항과 AI 개발의 수용 조건](#content-specification), [Coding Agent의 문맥과 재사용 절차](#content-coding-context), [상태, 보안과 배포 결과 검증](#content-verification-delivery) |
| [T1 Data & Knowledge](#content-area-t1) | [훈련 데이터의 수집과 파이프라인](#content-training-data), [검색 인덱스와 순위화](#content-retrieval-ranking), [구조 지식과 지식 그래프](#content-knowledge-graphs) |
| [T2 Models & Training](#content-area-t2) | [토큰화와 임베딩](#content-representations), [Attention, Transformer와 모델 구조](#content-transformer), [사전훈련과 최적화 실험](#content-pretraining), [Scaling Laws와 자원 배분 실험](#content-scaling), [미세조정, SFT와 PEFT](#content-finetuning), [선호 데이터와 모델 정렬](#content-preference-alignment), [검증 가능한 보상과 GRPO](#content-verifiable-rewards), [지식 증류와 학생 모델 평가](#content-distillation), [Diffusion과 Flow Matching](#content-diffusion-flow), [Vision과 멀티모달 모델](#content-vision-multimodal) |
| [T3 AI Systems & Inference](#content-area-t3) | [GPU 계산, 커널과 성능 측정](#content-gpu-kernels), [분산 훈련과 체크포인트](#content-distributed-training), [모델 서빙, Prefill/Decode와 KV Cache](#content-serving-cache), [Speculative Decoding의 후보와 검증](#content-speculative-decoding), [양자화와 컴파일러](#content-quantization-compilers) |
| [T4 Applications & Agents](#content-area-t4) | [모델 API, 문맥과 구조화 출력](#content-api-context), [검색 근거와 RAG 응답](#content-rag), [Tool Use와 MCP 연동](#content-tools-mcp), [Agent Harness와 사람의 승인](#content-harness), [에이전트 상태와 장기 메모리](#content-memory), [Planning과 장기 과업](#content-planning), [Coding Agent 구현과 자기 개선](#content-self-improving), [Multi-agent와 Agent Optimization](#content-agent-frontiers) |
| [T5 Evaluation & Trust](#content-area-t5) | [평가 목적, Benchmark와 측정 타당성](#content-validity), [평가 결과의 예측 모델](#content-predictive-measurement), [모델 평가, LLM Judge와 사람의 판정](#content-judging), [에이전트 평가와 실패 분석](#content-agent-evaluation), [신뢰도, 분포 변화와 지속 평가](#content-reliability), [보안 평가, Prompt Injection과 개인정보](#content-security), [모델 행동의 해석과 사회적 영향](#content-impact-review) |
| [T6 AI Product & Transformation](#content-area-t6) | [문제 발견과 사용자 조사](#content-discovery), [프로토타입, 제품 효과와 출시 판단](#content-product), [업무 도입, 승인과 비용](#content-workflow-adoption) |

[강의별 참고 자료](#stanford-placement)에서도 주제를 찾을 수 있다. 참고 자료의 L1~L4는 원 강의가 다루는 수준이며 필수와 선택도 그 강의를 기준으로 표시했다. 우리 과정의 준비 사항과 실습 범위는 각 모듈에서 확인한다.

<a id="content-area-f1"></a>

## F1 AI & Computational Foundations

<a id="content-neural-foundations"></a>

### 역전파와 신경망 실험

손실, 미분과 역전파를 작은 신경망 실험으로 연결한다.

[기울기 검산 실습](#lab-neural-foundations) / [CS224N 2026 겨울 A2, 1번과 3번](https://web.stanford.edu/class/cs224n/assignments_w26/a2.pdf)

**학습 목표**

- 손실과 파라미터 갱신의 관계를 설명한다.
- 오류와 과적합을 구분해 실험을 수정한다.

**다루는 기술**: [Multivariable Calculus](TECHNOLOGY_CATALOG.md#tech-calculus), [Information Theory](TECHNOLOGY_CATALOG.md#tech-information-theory), [Neural Networks & Backpropagation](TECHNOLOGY_CATALOG.md#tech-neural-networks), [Deep Learning Practice](TECHNOLOGY_CATALOG.md#tech-deep-learning)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [Neural Networks & Backpropagation](TECHNOLOGY_CATALOG.md#tech-neural-networks) | [Linear Algebra](TECHNOLOGY_CATALOG.md#tech-linear-algebra) (L2 원리 설명) |
| [Deep Learning Practice](TECHNOLOGY_CATALOG.md#tech-deep-learning) | [Machine Learning Fundamentals](TECHNOLOGY_CATALOG.md#tech-machine-learning) (L2 원리 설명) |

#### 핵심 설명

**손실과 미분**

손실은 현재 출력과 목표 사이의 차이를 수치로 표현한다. 미분은 파라미터 변화가 손실에 미치는 영향을 계산하는 데 쓰인다. 교차엔트로피를 사용할 때에는 목표 분포와 모델 출력의 의미를 함께 확인한다.

**역전파와 실험**

역전파는 연쇄법칙을 계산 그래프에 적용해 기울기를 구한다. 구현이 실행되는 것과 계산이 맞는 것은 다르므로 작은 입력에서 수치 검사와 중간값 비교를 먼저 한다.

**일반화와 오류**

훈련 손실과 별도 평가 결과를 함께 본다. 데이터 분할의 오류, 구현 결함, 과적합을 같은 문제로 묶지 않고 각각 재현한다.

#### Stanford 강의에서 배우는 내용

**[CS 224N 2026 겨울](../courses/README.md#offering-stanford-cs224n-2026-winter)**

- **공식 과제**: Word2Vec gradient 유도, Adam/dropout 설명, neural dependency parser 구현과 학습과 오류 분석을 요구한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Neural Networks & Backpropagation](TECHNOLOGY_CATALOG.md#tech-neural-networks) / 원 강의 참여 조건: 필수 / [원문 자료](https://web.stanford.edu/class/cs224n/assignments_w26/a2.pdf) / PDF 1, 2, 4, 5, 7, 8쪽

<a id="lab-neural-foundations"></a>

#### 실습과 확인 기준

1. 입력 x=2, 목표 y=1, 가중치 w=1.5를 쓴다. 예측값은 max(0, wx), 손실은 (예측값−y)²/2로 정한다. 예측값과 손실을 계산한 뒤 연쇄법칙으로 w에 대한 미분을 구한다.
2. w에 0.001을 더하거나 뺀 두 지점에서 손실을 다시 계산한다. 두 손실의 차이를 0.002로 나눠 손미분과 비교한다. 이 입력의 확인값은 예측 3, 손실 2, 기울기 4다.
3. 작은 분류 모델로 확장할 때는 훈련과 검증 데이터를 먼저 나눈다. 같은 분할과 초기값으로 실험하고 훈련 손실과 검증 정확도를 함께 기록한다.

**제출물**: 계산 노트, 모델 코드와 오류 분석

**확인 기준**

- 작은 입력의 기울기를 독립 계산과 대조한다.
- 훈련 데이터와 평가 데이터를 구분하고 수정 전후를 같은 조건에서 비교한다.

**이해 확인**

- 손실이 감소해도 평가 성능이 나빠질 수 있는 이유는 무엇인가?
- 기울기 검사 실패와 과적합은 어떻게 구분하는가?

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Model Engineer](../pathways/model-engineer.md)<br>계산과 모델의 기반 / 기초 보충 | 모델 실험을 위한 계산과 동작 원리 |
| [AI Platform Engineer](../pathways/platform-engineer.md)<br>기반 보충 / 기초 보충 | 모델 동작과 실행의 경계 |
| [Agent Engineer](../pathways/agent-engineer.md)<br>개발과 모델의 기반 / 기초 보충<br>[개발과 계산 기반 점검](../pathways/agent-engineer.md#module-agent-entry) | API 활용에 필요한 원리 선택 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CS 224N 2026 겨울](../courses/README.md#offering-stanford-cs224n-2026-winter)<br>[Neural Networks & Backpropagation](TECHNOLOGY_CATALOG.md#tech-neural-networks)<br>원 강의: L3 구현 요구, 필수 | [A2 parts 1–3, PDF 1, 2, 4, 5, 7, 8쪽](https://web.stanford.edu/class/cs224n/assignments_w26/a2.pdf) |
| [CS 224N 2026 겨울](../courses/README.md#offering-stanford-cs224n-2026-winter)<br>[Deep Learning Practice](TECHNOLOGY_CATALOG.md#tech-deep-learning)<br>원 강의: L3 구현 요구, 필수 | [A2 parts 1–3, PDF 1, 2, 4, 5, 7, 8쪽](https://web.stanford.edu/class/cs224n/assignments_w26/a2.pdf) |
| [CS 224N 2026 겨울](../courses/README.md#offering-stanford-cs224n-2026-winter)<br>[Multivariable Calculus](TECHNOLOGY_CATALOG.md#tech-calculus)<br>원 강의: L2 원리 설명, 필수 | [A2 parts 1–3, PDF 1, 2, 4, 5, 7, 8쪽](https://web.stanford.edu/class/cs224n/assignments_w26/a2.pdf) |
| [CS 224N 2026 겨울](../courses/README.md#offering-stanford-cs224n-2026-winter)<br>[Information Theory](TECHNOLOGY_CATALOG.md#tech-information-theory)<br>원 강의: L2 원리 설명, 필수 | [A2 parts 1–3, PDF 1, 2, 4, 5, 7, 8쪽](https://web.stanford.edu/class/cs224n/assignments_w26/a2.pdf) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-f1-3) / [이 분야의 학습 흐름](../foundations/F1-ai-computational.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-llm-foundations"></a>

### LLM의 동작과 활용의 경계

토큰 예측과 문맥, 샘플링을 이해하고 모델 훈련과 API 활용을 구분한다.

[다음 단어의 확률표 만들기](#lab-llm-foundations) / [CME295 2026 가을 Lecture 3, PDF 11~12쪽과 42~43쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf#page=11)

**학습 목표**

- 입력에서 토큰 생성까지의 과정을 설명한다.
- 문맥 변경과 파라미터 훈련을 구분한다.

**다루는 기술**: [LLM Fundamentals](TECHNOLOGY_CATALOG.md#tech-llm-fundamentals)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [LLM Fundamentals](TECHNOLOGY_CATALOG.md#tech-llm-fundamentals) | [Neural Networks & Backpropagation](TECHNOLOGY_CATALOG.md#tech-neural-networks) (L2 원리 설명) |

#### 핵심 설명

**생성과 문맥**

모델은 주어진 문맥을 바탕으로 다음 토큰의 분포를 계산한다. 출력은 문맥과 생성 설정의 영향을 받으므로 같은 질문에도 결과가 달라질 수 있다.

**훈련과 추론 실행**

훈련은 파라미터를 조정하는 과정이다. 추론 실행은 훈련된 모델로 출력을 계산하는 과정이며, 프롬프트에 자료를 추가하는 것만으로 파라미터가 갱신되지는 않는다.

**응답의 확인**

유창한 응답과 근거 있는 응답은 따로 확인한다. 최신성, 자료 접근 가능성, 계산과 사실 확인이 필요한 부분을 구분한다.

#### Stanford 강의에서 배우는 내용

**[CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)**

- **강의자료**: 사전학습 목표, SFT, LoRA의 행렬 갱신, RLHF/DPO 비교와 증류 방법을 수식, 구조로 설명한다.

  자료 수준 L2 원리 설명 / 원 강의 주제 [LLM Fundamentals](TECHNOLOGY_CATALOG.md#tech-llm-fundamentals) / 원 강의 참여 조건: 필수 / [원문 자료](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf) / PDF 11, 12, 42, 43, 53, 54, 55, 70, 71, 87, 88, 128, 129쪽

<a id="lab-llm-foundations"></a>

#### 실습과 확인 기준

1. 세 문장 `회의 시작`, `회의 연기`, `회의 시작`을 공백 단위로 나눈다. 이 표본에서 ‘회의’ 다음 단어의 상대 빈도는 ‘시작’ 2/3, ‘연기’ 1/3이다. 항상 최빈값을 고를 때와 이 확률로 뽑을 때 가능한 출력을 적는다.
2. 같은 질문 “회의가 언제인가?”에 문맥을 비워 둔 입력과 “회의는 목요일이다”를 붙인 입력을 만든다. 각 경우에 근거를 들어 답할 수 있는지 표시한다. 사용할 모델이 있으면 모델과 생성 설정을 고정하고 응답까지 비교한다.
3. 첫 연습의 빈도표는 손으로 만든 언어 모델이다. 둘째 연습에서 달라진 입력과 그대로인 파라미터를 구별해 문맥 추가와 SFT의 차이를 설명한다.

**제출물**: 입력과 출력 비교표 및 한계 설명

**확인 기준**

- 빈도에서 두 확률을 재현할 수 있다. 모델을 실행했다면 버전, 두 입력과 생성 설정도 기록한다.
- 문맥 효과와 모델 훈련을 혼동하지 않고 확인 가능한 근거를 제시한다.

**이해 확인**

- 문서를 프롬프트에 넣는 것과 미세조정은 무엇이 다른가?
- 모델의 응답만으로 사실을 확정하면 어떤 문제가 생기는가?

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Model Engineer](../pathways/model-engineer.md)<br>계산과 모델의 기반 / 기초 보충 | 모델 실험을 위한 계산과 동작 원리 |
| [AI Platform Engineer](../pathways/platform-engineer.md)<br>기반 보충 / 기초 보충 | 모델 동작과 실행의 경계 |
| [Agent Engineer](../pathways/agent-engineer.md)<br>개발과 모델의 기반 / 기초 보충<br>[개발과 계산 기반 점검](../pathways/agent-engineer.md#module-agent-entry) | API 활용에 필요한 원리 선택 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)<br>[LLM Fundamentals](TECHNOLOGY_CATALOG.md#tech-llm-fundamentals)<br>원 강의: L2 원리 설명, 필수 | [Lecture 3: training and adaptation, PDF 11, 12, 42, 43, 53, 54, 55, 70, 71, 87, 88, 128, 129쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-f1-3) / [이 분야의 학습 흐름](../foundations/F1-ai-computational.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-area-f2"></a>

## F2 Modern Software Engineering

<a id="content-specification"></a>

### 요구사항과 AI 개발의 수용 조건

만들 기능의 범위와 완료 조건을 정하고 AI가 만든 결과를 검토한다.

**학습 목표**

- 사용자 요구를 관찰 가능한 수용 조건으로 바꾼다.
- AI 도구 사용과 학습자의 판단 책임을 구분한다.

**다루는 기술**: [Requirements Engineering](TECHNOLOGY_CATALOG.md#tech-requirements)

#### 핵심 설명

**요구와 구현**

기능을 먼저 늘리기보다 사용자와 입력, 출력, 제약을 명확히 한다. 명세에는 정상 동작과 함께 실패했을 때의 처리를 포함한다.

**수용 조건**

완료를 화면이 보이는 상태로만 판단하지 않는다. 사용자가 수행할 작업과 검증 방법을 짝지어 AI가 만든 변경을 확인한다.

**AI 도구와 개발 역량**

AI 도구로 기능을 만드는 능력과 코드를 읽고 독립적으로 구현하는 능력은 별도로 연습한다. 생성된 결과를 수용 조건으로 검사하고 설명할 수 있어야 한다.

#### Stanford 강의에서 배우는 내용

**[CS 193V 2026 가을](../courses/README.md#offering-stanford-cs193v-2026-autumn)**

- **공식 과제**: 요구를 구체화해 웹앱을 만들고 결과를 반복 개선하며 직접 git 제출을 수행한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Requirements Engineering](TECHNOLOGY_CATALOG.md#tech-requirements) / 원 강의 참여 조건: 필수 / [원문 자료](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a2/)

- **공식 과제**: 일반 소프트웨어의 wireflow와 style, prototype을 만들고 실제 사용자 관찰을 바탕으로 수정한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Requirements Engineering](TECHNOLOGY_CATALOG.md#tech-requirements) / 원 강의 참여 조건: 필수 / [원문 자료](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a5/)

- **공식 과제**: 범위가 좁은 research question을 정하고 공개 자료 분석과 실제 인터뷰를 통해 문제 정의와 아이디어를 제출한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Requirements Engineering](TECHNOLOGY_CATALOG.md#tech-requirements) / 원 강의 참여 조건: 필수 / [원문 자료](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/)

#### 실습과 확인 기준

장비 반납일을 안내하는 도우미의 수용 조건을 적는다. 반납일이 적힌 문서가 있을 때와 관련 문서가 없을 때를 나눠 질문, 예상 응답, 확인 방법을 한 줄씩 쓴다. 구현을 실행한 뒤 예상과 다른 항목을 표시한다.

**제출물**: 요구사항, 수용 조건과 검토 기록

**확인 기준**

- 각 요구에 대응하는 확인 방법이 있다.
- AI가 만든 결과에서 직접 확인한 부분과 확인하지 못한 부분을 구분한다.

**이해 확인**

- 기능 목록과 수용 조건은 어떻게 다른가?
- 코드 작성 도움을 받았을 때 무엇을 직접 설명할 수 있어야 하는가?

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Agent Engineer](../pathways/agent-engineer.md)<br>개발과 모델의 기반 / 기초 보충<br>[개발과 계산 기반 점검](../pathways/agent-engineer.md#module-agent-entry) | 기존 개발 도구 활용과 결과 검증 |
| [Model Engineer](../pathways/model-engineer.md)<br>계산과 모델의 기반 / 기초 보충 | 실험 코드와 검토 절차 |
| [AI Platform Engineer](../pathways/platform-engineer.md)<br>기반 보충 / 기초 보충 | 구현과 검사, 실행 환경 관리 |
| [Applied AI / AX](../pathways/applied-ai-ax.md)<br>P3 프로토타입과 요구 변경 / 함께 살펴보기 | 도구 활용과 수용 조건, 결과 확인 부분 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CS 193V 2026 가을](../courses/README.md#offering-stanford-cs193v-2026-autumn)<br>[Requirements Engineering](TECHNOLOGY_CATALOG.md#tech-requirements)<br>원 강의: L3 구현 요구, 필수 | [Steps 2–3](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a2/)<br>[A4 Steps 2–6](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/)<br>[A5 Steps 2–6](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a5/) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-f2-3) / [이 분야의 학습 흐름](../foundations/F2-software-engineering.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-coding-context"></a>

### Coding Agent의 문맥과 재사용 절차

기존 Coding Agent에 프로젝트 규약과 작업 맥락을 제공하고 변경을 검토한다.

**학습 목표**

- 작업에 필요한 저장소 문맥과 제약을 구성한다.
- 반복 절차를 재사용 가능한 지시와 검사로 정리한다.

**다루는 기술**: [Software Architecture & Design](TECHNOLOGY_CATALOG.md#tech-architecture), [AI-Native Development](TECHNOLOGY_CATALOG.md#tech-ai-native-workflow), [Reusable Agent Skills](TECHNOLOGY_CATALOG.md#tech-agent-skills), [Agent-Assisted Coding](TECHNOLOGY_CATALOG.md#tech-coding-agent-use), [Development Context & Repository Readiness](TECHNOLOGY_CATALOG.md#tech-agent-context-dev), [Software Factory & Engineering Loops](TECHNOLOGY_CATALOG.md#tech-engineering-loops)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [Software Architecture & Design](TECHNOLOGY_CATALOG.md#tech-architecture) | [Programming & Python](TECHNOLOGY_CATALOG.md#tech-programming) (L2 원리 설명) |
| [Agent-Assisted Coding](TECHNOLOGY_CATALOG.md#tech-coding-agent-use) | [Programming & Python](TECHNOLOGY_CATALOG.md#tech-programming) (L2 원리 설명), [Version Control & Collaboration](TECHNOLOGY_CATALOG.md#tech-version-control) (L2 원리 설명) |
| [Development Context & Repository Readiness](TECHNOLOGY_CATALOG.md#tech-agent-context-dev) | [Version Control & Collaboration](TECHNOLOGY_CATALOG.md#tech-version-control) (L2 원리 설명) |
| [Software Factory & Engineering Loops](TECHNOLOGY_CATALOG.md#tech-engineering-loops) | [Requirements Engineering](TECHNOLOGY_CATALOG.md#tech-requirements) (L2 원리 설명), [Testing & Verification](TECHNOLOGY_CATALOG.md#tech-software-testing) (L2 원리 설명) |

#### 핵심 설명

**문맥 구성**

요구사항, 관련 코드, 실행 방법과 프로젝트 규약을 구분해 제공한다. 필요한 정보를 찾을 수 있게 만드는 일과 모든 자료를 한 번에 넣는 일은 다르다.

**재사용 절차**

반복 작업은 적용 조건, 수행 단계와 완료 검사로 나눈다. Agent Skill은 절차를 재사용하는 수단이며 실행 결과의 검토 책임을 없애지 않는다.

**개발 반복**

계획과 구현, 검사와 리뷰를 연결해 변경의 근거를 남긴다. 이 단위는 기존 Coding Agent를 활용하는 F2 교육이며 에이전트 자체를 구현하는 T4와 구분한다.

#### Stanford 강의에서 배우는 내용

**[CS 146S 2026 가을](../courses/README.md#offering-stanford-cs146s-2026-autumn)**

- **공식 과제**: 실제 coding session을 추적하고 system/tool/context, 복구 행동을 관측, 추론 구분과 함께 분석한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Development Context & Repository Readiness](TECHNOLOGY_CATALOG.md#tech-agent-context-dev) / 원 강의 참여 조건: 필수 / [원문 자료](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week1/assignment.md)

- **공식 과제**: 재사용 skill 작성, 발동, 비발동 prompt와 실제 end-to-end 검증을 요구한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Reusable Agent Skills](TECHNOLOGY_CATALOG.md#tech-agent-skills) / 원 강의 참여 조건: 필수 / [원문 자료](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week3/assignment.md)

- **공식 과제**: 낯선 repo의 구조, 명령, 규약, guardrail을 AGENTS/CLAUDE 문서로 작성하고 두 실제 작업에서 확인해 개선한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Development Context & Repository Readiness](TECHNOLOGY_CATALOG.md#tech-agent-context-dev) / 원 강의 참여 조건: 필수 / [원문 자료](https://github.com/mihail911/modern-software-dev-assignments/blob/df18839a8174ca57edad89c03948bd295459c9c0/week4/assignment.md)

**[CS 193V 2026 가을](../courses/README.md#offering-stanford-cs193v-2026-autumn)**

- **공식 과제**: 요구를 구체화해 웹앱을 만들고 결과를 반복 개선하며 직접 git 제출을 수행한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Agent-Assisted Coding](TECHNOLOGY_CATALOG.md#tech-coding-agent-use) / 원 강의 참여 조건: 필수 / [원문 자료](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a2/)

#### 실습과 확인 기준

작은 저장소에서 수정할 기능 하나를 고른다. 실행 명령, 바꿔도 되는 파일, 통과해야 할 검사를 작업 규약에 적고 Coding Agent에 변경을 요청한다. 변경 전후의 차이를 읽고 직접 실행한 검사와 추가로 확인한 부분을 기록한다.

**제출물**: 저장소 규약, 재사용 절차와 변경 검토 기록

**확인 기준**

- 절차의 적용 조건과 완료 검사가 명시되어 있다.
- 생성된 변경과 직접 검토한 근거를 함께 제시한다.

**이해 확인**

- 프로젝트 문맥이 부족한 실패와 모델 능력의 한계를 어떻게 구분하는가?
- 어떤 절차를 재사용 규칙으로 만들고 어떤 판단을 사람에게 남길 것인가?

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Agent Engineer](../pathways/agent-engineer.md)<br>개발과 모델의 기반 / 기초 보충<br>[개발과 계산 기반 점검](../pathways/agent-engineer.md#module-agent-entry) | 기존 개발 도구 활용과 결과 검증 |
| [Model Engineer](../pathways/model-engineer.md)<br>계산과 모델의 기반 / 기초 보충 | 실험 코드와 검토 절차 |
| [AI Platform Engineer](../pathways/platform-engineer.md)<br>기반 보충 / 기초 보충 | 구현과 검사, 실행 환경 관리 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CS 146S 2026 가을](../courses/README.md#offering-stanford-cs146s-2026-autumn)<br>[Development Context & Repository Readiness](TECHNOLOGY_CATALOG.md#tech-agent-context-dev)<br>원 강의: L3 구현 요구, 필수 | [Week 4 Parts I–III](https://github.com/mihail911/modern-software-dev-assignments/blob/df18839a8174ca57edad89c03948bd295459c9c0/week4/assignment.md)<br>[Parts I–V](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week1/assignment.md) |
| [CS 146S 2026 가을](../courses/README.md#offering-stanford-cs146s-2026-autumn)<br>[Agent-Assisted Coding](TECHNOLOGY_CATALOG.md#tech-coding-agent-use)<br>원 강의: L3 구현 요구, 필수 | [Parts I–V](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week1/assignment.md) |
| [CS 146S 2026 가을](../courses/README.md#offering-stanford-cs146s-2026-autumn)<br>[Reusable Agent Skills](TECHNOLOGY_CATALOG.md#tech-agent-skills)<br>원 강의: L3 구현 요구, 필수 | [Parts I–III](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week3/assignment.md) |
| [CS 193V 2026 가을](../courses/README.md#offering-stanford-cs193v-2026-autumn)<br>[Agent-Assisted Coding](TECHNOLOGY_CATALOG.md#tech-coding-agent-use)<br>원 강의: L3 구현 요구, 필수 | [Steps 2–3](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a2/) |
| [CS 146S 2026 가을](../courses/README.md#offering-stanford-cs146s-2026-autumn)<br>[AI-Native Development](TECHNOLOGY_CATALOG.md#tech-ai-native-workflow)<br>원 강의: L3 구현 요구, 필수 | [Week 4 Parts I–III](https://github.com/mihail911/modern-software-dev-assignments/blob/df18839a8174ca57edad89c03948bd295459c9c0/week4/assignment.md)<br>[Parts I–III](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week3/assignment.md) |
| [CS 146S 2026 가을](../courses/README.md#offering-stanford-cs146s-2026-autumn)<br>[Software Architecture & Design](TECHNOLOGY_CATALOG.md#tech-architecture)<br>원 강의: L2 원리 설명, 필수 | [Week 4 Parts I–III](https://github.com/mihail911/modern-software-dev-assignments/blob/df18839a8174ca57edad89c03948bd295459c9c0/week4/assignment.md) |
| [CS 146S 2026 가을](../courses/README.md#offering-stanford-cs146s-2026-autumn)<br>[Software Factory & Engineering Loops](TECHNOLOGY_CATALOG.md#tech-engineering-loops)<br>원 강의: L2 원리 설명, 필수 | [Week 5 Parts I–II](https://github.com/mihail911/modern-software-dev-assignments/blob/df18839a8174ca57edad89c03948bd295459c9c0/week5/assignment.md) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-f2-5) / [이 분야의 학습 흐름](../foundations/F2-software-engineering.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-verification-delivery"></a>

### 상태, 보안과 배포 결과 검증

AI로 만든 소프트웨어의 결함과 저장 상태, 접근 경계와 배포 결과를 확인한다.

**학습 목표**

- 결함을 재현하고 수정 결과를 검사한다.
- 상태 보존과 접근 제어, 배포 환경의 차이를 검토한다.

**다루는 기술**: [State, Storage & Transactions](TECHNOLOGY_CATALOG.md#tech-state-storage), [Authentication & OAuth Integration](TECHNOLOGY_CATALOG.md#tech-oauth-identity), [Testing & Verification](TECHNOLOGY_CATALOG.md#tech-software-testing), [Static Analysis & Secure Coding](TECHNOLOGY_CATALOG.md#tech-static-analysis), [Release & Delivery Operations](TECHNOLOGY_CATALOG.md#tech-delivery-operations)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [State, Storage & Transactions](TECHNOLOGY_CATALOG.md#tech-state-storage) | [Programming & Python](TECHNOLOGY_CATALOG.md#tech-programming) (L2 원리 설명) |
| [Authentication & OAuth Integration](TECHNOLOGY_CATALOG.md#tech-oauth-identity) | [Software Architecture & Design](TECHNOLOGY_CATALOG.md#tech-architecture) (L2 원리 설명) |
| [Testing & Verification](TECHNOLOGY_CATALOG.md#tech-software-testing) | [Programming & Python](TECHNOLOGY_CATALOG.md#tech-programming) (L2 원리 설명) |

#### 핵심 설명

**결함 재현**

실패 입력과 환경을 고정해 같은 결함을 다시 관찰한다. 기존 검사 실행, 검사 코드 작성, 독립 설계는 서로 다른 수행이므로 제출물에서 구분한다.

**상태와 접근**

다시 실행한 뒤 무엇이 남아야 하는지, 누가 어떤 자료에 접근하는지 확인한다. 인증이 있다는 이유만으로 모든 권한 경계가 맞다고 판단하지 않는다.

**배포와 확인**

배포 성공 메시지와 사용자 작업의 성공을 구분한다. 환경과 설정, 저장 상태와 실패 사례를 점검하고 변경의 영향을 기록한다.

#### Stanford 강의에서 배우는 내용

**[CS 146S 2026 가을](../courses/README.md#offering-stanford-cs146s-2026-autumn)**

- **공식 과제**: 세 개 이상 조합 도구, protocol test, 오류 처리와 OAuth 교환, 갱신, 최소 scope가 있는 MCP 서버 구현을 요구한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Authentication & OAuth Integration](TECHNOLOGY_CATALOG.md#tech-oauth-identity) / 원 강의 참여 조건: 필수 / [원문 자료](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week2/assignment.md)

**[CS 193V 2026 가을](../courses/README.md#offering-stanford-cs193v-2026-autumn)**

- **공식 과제**: 최소 세 결함을 재현하고 issue를 작성한 뒤 agent로 수정한다. 기존 검사 실행과 수동 재검증으로 수정 결과를 확인한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Testing & Verification](TECHNOLOGY_CATALOG.md#tech-software-testing) / 원 강의 참여 조건: 필수 / [원문 자료](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a3/)

- **공식 과제**: 웹 배포, 환경변수와 git secret 검사 hook을 설정하고 key가 유출되지 않는지 확인한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Release & Delivery Operations](TECHNOLOGY_CATALOG.md#tech-delivery-operations) / 원 강의 참여 조건: 필수 / [원문 자료](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a8/)

- **공식 과제**: 개발/운영 데이터베이스와 credential을 분리해 앱을 연결하고 synthetic secret으로 검사 hook을 시험한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Release & Delivery Operations](TECHNOLOGY_CATALOG.md#tech-delivery-operations) / 원 강의 참여 조건: 필수 / [원문 자료](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a9/)

#### 실습과 확인 기준

상태를 저장하는 작은 앱에서 재시작 후 데이터가 사라지거나 권한이 다른 사용자에게 결과가 보이는 사례를 고른다. 사용자, 입력, 초기 상태를 고정하고 로컬과 배포 환경의 결과를 비교한다. 결함 재현부터 연습하려면 [문서 도우미의 G02](../pathways/f2-t4-pilot.md#reproduce-response)에서 수정 전후에 같은 테스트를 실행한다.

**제출물**: 결함 재현서, 검사 기록과 배포 확인서

**확인 기준**

- 다른 사람이 안내만으로 결함을 재현할 수 있다.
- 상태와 권한의 실패 사례를 포함해 수정 결과를 검사한다.

**이해 확인**

- 기존 검사 통과만으로 확인할 수 없는 내용은 무엇인가?
- 로컬에서 성공한 기능이 배포 환경에서 실패하는 원인은 무엇인가?

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Agent Engineer](../pathways/agent-engineer.md)<br>개발과 모델의 기반 / 기초 보충<br>[개발과 계산 기반 점검](../pathways/agent-engineer.md#module-agent-entry) | 기존 개발 도구 활용과 결과 검증 |
| [Model Engineer](../pathways/model-engineer.md)<br>계산과 모델의 기반 / 기초 보충 | 실험 코드와 검토 절차 |
| [AI Platform Engineer](../pathways/platform-engineer.md)<br>기반 보충 / 기초 보충 | 구현과 검사, 실행 환경 관리 |
| [Applied AI / AX](../pathways/applied-ai-ax.md)<br>P3 프로토타입과 요구 변경 / 함께 살펴보기 | 도구 활용과 수용 조건, 결과 확인 부분 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CS 146S 2026 가을](../courses/README.md#offering-stanford-cs146s-2026-autumn)<br>[Authentication & OAuth Integration](TECHNOLOGY_CATALOG.md#tech-oauth-identity)<br>원 강의: L3 구현 요구, 필수 | [Parts I–IV](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week2/assignment.md) |
| [CS 193V 2026 가을](../courses/README.md#offering-stanford-cs193v-2026-autumn)<br>[Testing & Verification](TECHNOLOGY_CATALOG.md#tech-software-testing)<br>원 강의: L3 구현 요구, 필수 | [Steps 3–7](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a3/) |
| [CS 193V 2026 가을](../courses/README.md#offering-stanford-cs193v-2026-autumn)<br>[Release & Delivery Operations](TECHNOLOGY_CATALOG.md#tech-delivery-operations)<br>원 강의: L3 구현 요구, 필수 | [A8 Steps 2–6](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a8/)<br>[A9 Steps 3–6](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a9/) |
| [CS 193V 2026 가을](../courses/README.md#offering-stanford-cs193v-2026-autumn)<br>[Static Analysis & Secure Coding](TECHNOLOGY_CATALOG.md#tech-static-analysis)<br>원 강의: L3 구현 요구, 필수 | [A8 Steps 2–6](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a8/)<br>[A9 Steps 3–6](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a9/) |
| [CS 193V 2026 가을](../courses/README.md#offering-stanford-cs193v-2026-autumn)<br>[State, Storage & Transactions](TECHNOLOGY_CATALOG.md#tech-state-storage)<br>원 강의: L3 구현 요구, 필수 | [A9 Steps 3–6](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a9/) |
| [CS 193V 2026 가을](../courses/README.md#offering-stanford-cs193v-2026-autumn)<br>[Authentication & OAuth Integration](TECHNOLOGY_CATALOG.md#tech-oauth-identity)<br>원 강의: L2 원리 설명, 필수 | [A10 Steps 3–6](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a10/) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-f2-6) / [이 분야의 학습 흐름](../foundations/F2-software-engineering.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-area-t1"></a>

## T1 Data & Knowledge

<a id="content-training-data"></a>

### 훈련 데이터의 수집과 파이프라인

원시 데이터를 모델 훈련에 쓸 자료로 변환하고 선택과 중복 제거의 영향을 확인한다.

[HTML 변환과 품질 검사 실습](#lab-training-data) / [CS336 2026 봄 A4, PDF 3~4쪽과 10~11쪽](https://github.com/stanford-cs336/assignment4-data/blob/0555bea66369872d912652debf10b115ca0688c8/cs336_assignment4_data.pdf)

**학습 목표**

- 수집과 변환, 선택 과정을 재현 가능하게 연결한다.
- 중복과 데이터 분할의 누출을 검사한다.

**다루는 기술**: [Data Collection & Processing](TECHNOLOGY_CATALOG.md#tech-data-collection), [Data Curation & Filtering](TECHNOLOGY_CATALOG.md#tech-data-curation), [Deduplication](TECHNOLOGY_CATALOG.md#tech-deduplication), [Data Engineering & Pipelines](TECHNOLOGY_CATALOG.md#tech-data-pipelines)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [Data Curation & Filtering](TECHNOLOGY_CATALOG.md#tech-data-curation) | [Data Quality](TECHNOLOGY_CATALOG.md#tech-data-quality) (L2 원리 설명) |
| [Deduplication](TECHNOLOGY_CATALOG.md#tech-deduplication) | [Algorithms & Data Structures](TECHNOLOGY_CATALOG.md#tech-algorithms) (L2 원리 설명) |
| [Data Engineering & Pipelines](TECHNOLOGY_CATALOG.md#tech-data-pipelines) | [Programming & Python](TECHNOLOGY_CATALOG.md#tech-programming) (L2 원리 설명) |

#### 핵심 설명

**변환과 선택**

파싱과 형식 변환이 데이터를 어떻게 바꾸는지 확인한다. 필터링은 학습 목적에 맞는 선택이며 원래 분포와 유지되는 자료의 차이를 함께 기록한다.

**중복과 누출**

같은 내용의 반복과 근사 중복을 구분한다. 훈련과 평가에 같은 내용이 섞이면 평가 결과의 의미가 달라지므로 분할 이후에도 중복을 점검한다.

**파이프라인**

입력 버전, 변환 규칙과 산출물을 연결한다. 작은 표본의 정확성 검사와 전체 처리량 측정을 나눠 파이프라인의 오류를 찾는다.

#### Stanford 강의에서 배우는 내용

**[CS 336 2026 봄](../courses/README.md#offering-stanford-cs336-2026-spring)**

- **공식 과제**: HTML 변환, 민감/저품질 필터, 중복 제거와 처리 결정에 따른 모델 성능 비교를 요구한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Data Collection & Processing](TECHNOLOGY_CATALOG.md#tech-data-collection) / 원 강의 참여 조건: 필수 / [원문 자료](https://github.com/stanford-cs336/assignment4-data/blob/0555bea66369872d912652debf10b115ca0688c8/cs336_assignment4_data.pdf) / PDF 1, 2쪽

<a id="lab-training-data"></a>

#### 실습과 확인 기준

**수집과 변환.** 아래 세 문서는 실습용이다. 원본 ID와 출처를 보관하고 `main` 안의 텍스트를 본문 열에 옮긴다. A와 B는 같은 본문이 어디에서 들어왔는지 비교할 때 쓴다.

| 원본 ID | 출처 | HTML |
| --- | --- | --- |
| A | 장비 안내서 | `<main>반납은 금요일</main>` |
| B | 공지 게시판 | `<nav>홈</nav><main>반납은 금요일</main>` |
| C | 대여 약관 | `<main>반납은 월요일</main>` |

<a id="lab-t1-quality"></a>

**품질과 중복.** 공지 게시판에서 메뉴만 남은 문서 D(`<nav>홈</nav>`)를 추가한다. 빈 본문을 걸러낸 뒤 같은 본문은 첫 문서를 남긴다. 빈 본문 D와 중복 B가 빠져 A와 C가 남아야 한다. 출처별 건수를 세면 공지 게시판은 두 건에서 0건이 된다. C는 한 단어 차이로 반납일이 달라진다. 유사도만으로 C를 지울 때 잃는 정보를 적는다.

<a id="lab-t1-traces"></a>

**에이전트 데이터.** 가상의 요청 R1에서 도구 호출이 실패하고, 사람의 교정 후 재시도가 성공했다. 별도 요청 R2에서는 첫 시도에 성공했다. 세 행에 요청 ID, 행동, 결과, 사람의 피드백을 기록한다. R1을 개선 자료로 선택하면 그 재시도도 같은 집합에 둔다. R2에는 별도의 평가 사례라는 표시를 붙인다. 실행 결과와 사람이 제시한 모범 행동은 서로 다른 열에 기록한다. [CS329Z 2026 가을 Lecture 11, 과업과 행동 이력 PDF 13~16쪽](https://web.stanford.edu/class/cs329z/slides/lecture11.pdf#page=13)

**제출물**: 요청별 실행 기록과 분할표, 데이터 파이프라인과 선택 및 누출 점검 보고서

**확인 기준**

- 입력과 변환 규칙을 고정해 결과를 재현한다.
- 제거한 자료와 남긴 자료의 근거 및 분할 간 중복을 보고한다.
- 같은 요청의 첫 시도와 재시도가 개선용과 평가용에 나뉘지 않았는지 확인한다.

**이해 확인**

- 중복 제거가 성능에 항상 같은 영향을 주는가?
- 필터링 뒤 어떤 분포 변화가 생겼는지 어떻게 확인하는가?

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Model Engineer](../pathways/model-engineer.md)<br>훈련 데이터 / 핵심 학습 | 수집과 선택, 중복 및 누출 검사 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CS 336 2026 봄](../courses/README.md#offering-stanford-cs336-2026-spring)<br>[Data Collection & Processing](TECHNOLOGY_CATALOG.md#tech-data-collection)<br>원 강의: L3 구현 요구, 필수 | [Assignment 4 v26.0.1, overview, PDF 1, 2쪽](https://github.com/stanford-cs336/assignment4-data/blob/0555bea66369872d912652debf10b115ca0688c8/cs336_assignment4_data.pdf) |
| [CS 336 2026 봄](../courses/README.md#offering-stanford-cs336-2026-spring)<br>[Data Curation & Filtering](TECHNOLOGY_CATALOG.md#tech-data-curation)<br>원 강의: L3 구현 요구, 필수 | [Assignment 4 v26.0.1, overview, PDF 1, 2쪽](https://github.com/stanford-cs336/assignment4-data/blob/0555bea66369872d912652debf10b115ca0688c8/cs336_assignment4_data.pdf) |
| [CS 336 2026 봄](../courses/README.md#offering-stanford-cs336-2026-spring)<br>[Deduplication](TECHNOLOGY_CATALOG.md#tech-deduplication)<br>원 강의: L3 구현 요구, 필수 | [Assignment 4 v26.0.1, overview, PDF 1, 2쪽](https://github.com/stanford-cs336/assignment4-data/blob/0555bea66369872d912652debf10b115ca0688c8/cs336_assignment4_data.pdf) |
| [CS 336 2026 봄](../courses/README.md#offering-stanford-cs336-2026-spring)<br>[Data Engineering & Pipelines](TECHNOLOGY_CATALOG.md#tech-data-pipelines)<br>원 강의: L3 구현 요구, 필수 | [Assignment 4 v26.0.1, overview, PDF 1, 2쪽](https://github.com/stanford-cs336/assignment4-data/blob/0555bea66369872d912652debf10b115ca0688c8/cs336_assignment4_data.pdf) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t1-1) / [이 분야의 학습 흐름](../tracks/T1-data-knowledge.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-retrieval-ranking"></a>

### 검색 인덱스와 순위화

질의에 맞는 자료를 찾고 검색 후보의 점수와 순서를 검증한다.

[검색 누락과 순위 오류 구별하기](#lab-retrieval-ranking) / [CS329Z 2026 가을 A1, Problem 3 (bm25) PDF 9쪽](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf)

**학습 목표**

- 인덱스 기반 검색과 순위화를 구현한다.
- 검색 실패와 생성 실패를 따로 분석한다.

**다루는 기술**: [Information Retrieval](TECHNOLOGY_CATALOG.md#tech-information-retrieval), [Search Ranking & Reranking](TECHNOLOGY_CATALOG.md#tech-ranking)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [Information Retrieval](TECHNOLOGY_CATALOG.md#tech-information-retrieval) | [Algorithms & Data Structures](TECHNOLOGY_CATALOG.md#tech-algorithms) (L2 원리 설명) |

#### 핵심 설명

**인덱스와 질의**

역색인은 용어가 나타나는 문서의 위치를 연결한다. 질의에 관련된 항목만 읽어 후보를 찾는 방식과 전체 문서를 매번 순회하는 방식을 구분한다.

**점수와 순위**

BM25 등의 점수는 정해진 토큰화와 통계에 따라 계산된다. 동점 처리와 상위 k개 선택도 결과 계약의 일부로 검사한다.

**검색 평가**

질의별로 필요한 문서가 후보에 포함되는지 확인한다. RAG의 답변이 틀렸을 때에는 검색 단계의 누락과 생성 단계의 오류를 나눠 본다.

#### Stanford 강의에서 배우는 내용

**[CS 329Z 2026 가을](../courses/README.md#offering-stanford-cs329z-2026-autumn)**

- **공식 과제**: BM25 inverted index와 ranking, multi-hop email QA를 직접 구현하고 테스트한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Information Retrieval](TECHNOLOGY_CATALOG.md#tech-information-retrieval) / 원 강의 참여 조건: 필수 / [원문 자료](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) / PDF 8, 9, 10쪽

<a id="lab-retrieval-ranking"></a>

#### 실습과 확인 기준

1. D1 ‘장비 반납 기한’, D2 ‘장비 반납 연장’, D3 ‘장비 구매’를 공백 단위로 색인한다. ‘장비’의 역색인에는 세 문서가, ‘반납’에는 D1과 D2만 있어야 한다.
2. 질문 ‘장비 반납’의 정답 집합은 {D1, D2}로 둔다. 정렬 결과를 의도적으로 D3, D1, D2로 놓으면 상위 두 건 중 하나만 맞는다. Precision@2는 1/2, Recall@2도 1/2이다. D1, D2, D3으로 재정렬한 결과와 비교한다.
3. 이번에는 D2를 후보에서 제외한다. 어떤 순서로 바꿔도 Recall@2가 1/2을 넘지 못하는 이유를 색인과 후보 목록에서 찾는다. 공식 과제에서는 같은 역색인에 BM25 점수를 구현한다.

**제출물**: 검색 코드, 질의별 순위와 오류 분석

**확인 기준**

- 동점과 빈 질의, 관련 문서가 없는 질의를 처리한다.
- 후보 누락과 정렬 오류를 나눠 재현한다.

**이해 확인**

- 검색 점수가 높다는 것과 사실이 맞다는 것은 어떻게 다른가?
- 자료가 검색되지 않았을 때 생성 모델만 바꾸면 해결되는가?

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Agent Engineer](../pathways/agent-engineer.md)<br>검색과 지식, 상태 / 핵심 학습<br>[검색과 상태, memory](../pathways/agent-engineer.md#module-agent-knowledge) | 검색 후보와 순위의 구현 및 검사 |
| [Model Engineer](../pathways/model-engineer.md)<br>훈련 데이터 / 함께 살펴보기 | 검색과 평가 데이터의 구성 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CS 329Z 2026 가을](../courses/README.md#offering-stanford-cs329z-2026-autumn)<br>[Information Retrieval](TECHNOLOGY_CATALOG.md#tech-information-retrieval)<br>원 강의: L3 구현 요구, 필수 | [HW1 problems 3–4, PDF 8, 9, 10쪽](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) |
| [CS 329Z 2026 가을](../courses/README.md#offering-stanford-cs329z-2026-autumn)<br>[Search Ranking & Reranking](TECHNOLOGY_CATALOG.md#tech-ranking)<br>원 강의: L3 구현 요구, 필수 | [HW1 problems 3–4, PDF 8, 9, 10쪽](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t1-3) / [이 분야의 학습 흐름](../tracks/T1-data-knowledge.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-knowledge-graphs"></a>

### 구조 지식과 지식 그래프

개체와 관계를 명시적으로 표현하고 지식 애플리케이션에서 사용하는 방식을 살펴본다.

[관계와 원문으로 질의하기](#lab-knowledge-graphs) / [CS224V 2026 가을 10월 26일 강의, PDF 2~5쪽](https://web.stanford.edu/class/cs224v/lectures_2026/l-agentic.pdf#page=2)

**학습 목표**

- 문서와 구조 지식의 차이를 설명한다.
- 질의에 필요한 관계와 출처를 표현한다.

**다루는 기술**: [Knowledge Graphs](TECHNOLOGY_CATALOG.md#tech-knowledge-graphs)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [Knowledge Graphs](TECHNOLOGY_CATALOG.md#tech-knowledge-graphs) | [Knowledge Representation](TECHNOLOGY_CATALOG.md#tech-knowledge-representation) (L2 원리 설명), [Data Storage & Modeling](TECHNOLOGY_CATALOG.md#tech-data-storage) (L2 원리 설명) |

#### 핵심 설명

**개체와 관계**

개체의 식별자와 관계의 의미를 정하고 같은 대상을 중복 표현하지 않도록 한다. 그래프의 연결이 있다는 사실만으로 관계의 정확성이 보장되지는 않는다.

**질의와 근거**

어떤 질의에 답할지에 따라 필요한 관계와 탐색 범위가 달라진다. 답의 근거가 된 연결과 원래 자료를 함께 추적한다.

**애플리케이션 연결**

구조 지식과 비구조 문서를 함께 사용할 수 있다. 질의에 필요한 정보가 그래프의 관계에 있는지, 문서 본문에 있는지 구분하고 근거를 연결한다.

#### Stanford 강의에서 배우는 내용

**[CS 224V 2026 가을](../courses/README.md#offering-stanford-cs224v-2026-autumn)**

- **강의자료**: SQL/SPARQL과 knowledge graph의 의미 파싱, ReAct 기반 graph/table 질의 agent를 설명한다.

  자료 수준 L2 원리 설명 / 원 강의 주제 [Knowledge Graphs](TECHNOLOGY_CATALOG.md#tech-knowledge-graphs) / 원 강의 참여 조건: 필수 / [원문 자료](https://web.stanford.edu/class/cs224v/lectures_2026/l-agentic.pdf) / PDF 2, 3, 4, 5쪽

<a id="lab-knowledge-graphs"></a>

#### 실습과 확인 기준

1. 이름이 같은 두 직원 E1과 E2를 각각 운영팀과 지원팀에 연결한다. 사내 규정 D7의 담당 팀은 운영팀이고, D7 본문에는 “신청은 금요일까지”라고 적혀 있다. 직원의 이름과 고유 ID를 다른 열에 보관한다.
2. “E1의 소속 팀은?”에는 직원과 팀의 관계로 답한다. “E1 소속 팀이 관리하는 규정의 신청 기한은?”에는 E1에서 팀을 거쳐 D7에 도달한 경로와 본문의 근거 문장을 함께 적는다.
3. D7의 본문만 가리고 두 질문을 다시 실행한다. 첫 답과 문서 ID는 여전히 찾을 수 있지만 기한은 확인할 수 없어야 한다. 이름으로 두 직원을 합쳤을 때 생기는 오류도 한 건 기록한다.

**제출물**: 개체 및 관계 명세와 질의 예시

**확인 기준**

- 관계마다 의미와 자료 출처를 표시한다.
- 잘못된 연결 또는 중복 개체가 답에 미치는 영향을 설명한다.

**이해 확인**

- 어떤 질문에는 관계 표현이 유용한가?
- 그래프에 포함되지 않은 사실을 어떻게 처리할 것인가?

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Agent Engineer](../pathways/agent-engineer.md)<br>선택 심화 | 구조 지식을 사용하는 지식 앱 |
| [Applied AI / AX](../pathways/applied-ai-ax.md)<br>P3 프로토타입과 요구 변경 / 함께 살펴보기 | 업무 지식의 구조와 출처 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CS 224V 2026 가을](../courses/README.md#offering-stanford-cs224v-2026-autumn)<br>[Knowledge Graphs](TECHNOLOGY_CATALOG.md#tech-knowledge-graphs)<br>원 강의: L2 원리 설명, 필수 | [Lecture 6: Graphs and Tables, PDF 2, 3, 4, 5쪽](https://web.stanford.edu/class/cs224v/lectures_2026/l-agentic.pdf) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t1-3) / [이 분야의 학습 흐름](../tracks/T1-data-knowledge.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-area-t2"></a>

## T2 Models & Training

<a id="content-representations"></a>

### 토큰화와 임베딩

입력을 모델의 기호와 벡터 표현으로 바꾸고 표현 선택의 영향을 확인한다.

[병합표에서 임베딩까지](#lab-bpe) / [CS336 2026 봄 A1 PDF 9쪽 train_bpe, 11쪽 tokenizer, 18쪽 embedding](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf)

**학습 목표**

- 토큰화의 훈련과 인코딩 및 디코딩을 구분한다.
- 임베딩의 용도와 유사도 해석의 한계를 설명한다.

**다루는 기술**: [Tokenization](TECHNOLOGY_CATALOG.md#tech-tokenization), [Embeddings](TECHNOLOGY_CATALOG.md#tech-embeddings)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [Tokenization](TECHNOLOGY_CATALOG.md#tech-tokenization) | [Programming & Python](TECHNOLOGY_CATALOG.md#tech-programming) (L2 원리 설명), [Algorithms & Data Structures](TECHNOLOGY_CATALOG.md#tech-algorithms) (L2 원리 설명) |
| [Embeddings](TECHNOLOGY_CATALOG.md#tech-embeddings) | [Linear Algebra](TECHNOLOGY_CATALOG.md#tech-linear-algebra) (L2 원리 설명) |

#### 핵심 설명

**토큰화**

토크나이저는 원시 입력을 모델이 처리하는 기호의 열로 바꾼다. 어휘를 정하는 과정과 정해진 어휘로 입력을 변환하는 과정을 구분한다.

**임베딩**

임베딩은 기호와 자료를 벡터로 표현한다. 같은 벡터 표현이라도 모델 입력, 검색과 비교 등 사용하는 목적에 따라 검증할 내용이 달라진다.

**표현과 오류**

알 수 없는 기호, 분할 방식과 복원 결과를 검사한다. 유사도가 높다는 사실을 같은 의미나 올바른 답의 증명으로 사용하지 않는다.

#### Stanford 강의에서 배우는 내용

**[CS 224N 2026 겨울](../courses/README.md#offering-stanford-cs224n-2026-winter)**

- **공식 과제**: co-occurrence 행렬, SVD word vector를 구현하고 GloVe의 유사도, 편향을 분석한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Embeddings](TECHNOLOGY_CATALOG.md#tech-embeddings) / 원 강의 참여 조건: 필수 / [원문 자료](https://web.stanford.edu/class/cs224n/assignments_w26/a1.zip)

**[CS 336 2026 봄](../courses/README.md#offering-stanford-cs336-2026-spring)**

- **공식 과제**: BPE tokenizer, Transformer, AdamW, 손실, 학습 loop 구현과 소형 언어 모델 학습을 요구한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Tokenization](TECHNOLOGY_CATALOG.md#tech-tokenization) / 원 강의 참여 조건: 필수 / [원문 자료](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf) / PDF 1쪽

#### 실습과 확인 기준

<a id="lab-bpe"></a>

##### 병합표에서 임베딩까지

1. 말뭉치 `ab`, `ab`, `ac`에서 단어 경계를 넘지 않고 문자 쌍을 센다. `ab`는 두 번, `ac`는 한 번이다. 가장 잦은 `ab`만 병합한다.
2. `a=0`, `b=1`, `c=2`, `ab=3`으로 두고 `abac`를 인코딩한다. 결과 `[3, 0, 2]`를 다시 이어 붙여 원문을 복원한다.
3. ID 순서대로 임베딩 행이 `[1, 0]`, `[0, 1]`, `[-1, 0]`, `[1, -1]`일 때 인코딩 결과를 세 벡터로 바꾼다. 맨 앞 벡터는 `[1, -1]`이다. 이 표는 조회 방식을 보기 위해 정한 예시다.

**남길 결과** 토큰 쌍의 빈도표, 왕복 변환 결과와 임베딩 세 행

<details>
<summary>심화 실습과 제출 기준</summary>

작은 말뭉치로 토큰화를 검사하고 임베딩 유사도의 성공 및 실패 사례를 비교한다.

**제출물**: 토큰화 검사와 표현 비교 노트

**확인 기준**

- 인코딩과 디코딩의 계약을 검사한다.
- 유사도만으로 판단하기 어려운 반례를 제시한다.

</details>

**이해 확인**

- 어휘 선택은 입력 길이에 어떤 영향을 주는가?
- 검색용 임베딩과 언어 모델의 토큰 임베딩은 같은 용도인가?

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Model Engineer](../pathways/model-engineer.md)<br>입력 표현과 모델 구조 / 핵심 학습 | 연결한 원문 범위의 원리와 실험 선택 |
| [AI Platform Engineer](../pathways/platform-engineer.md)<br>기반 보충 / 함께 살펴보기 | 모델 구조와 계산의 이해 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CS 336 2026 봄](../courses/README.md#offering-stanford-cs336-2026-spring)<br>[Tokenization](TECHNOLOGY_CATALOG.md#tech-tokenization)<br>원 강의: L3 구현 요구, 필수 | [Assignment 1 v26.0.3, overview, PDF 1쪽](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf) |
| [CS 224N 2026 겨울](../courses/README.md#offering-stanford-cs224n-2026-winter)<br>[Embeddings](TECHNOLOGY_CATALOG.md#tech-embeddings)<br>원 강의: L3 구현 요구, 필수 | [ZIP student/exploring_word_vectors.ipynb, Parts 1–2](https://web.stanford.edu/class/cs224n/assignments_w26/a1.zip) |
| [CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)<br>[Tokenization](TECHNOLOGY_CATALOG.md#tech-tokenization)<br>원 강의: L2 원리 설명, 필수 | [Fall 2026 Lecture 1, PDF 24, 33, 56, 61, 66, 75쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture1.pdf) |
| [CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)<br>[Embeddings](TECHNOLOGY_CATALOG.md#tech-embeddings)<br>원 강의: L2 원리 설명, 필수 | [Fall 2026 Lecture 1, PDF 24, 33, 56, 61, 66, 75쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture1.pdf) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t2-1) / [이 분야의 학습 흐름](../tracks/T2-models-training.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-transformer"></a>

### Attention, Transformer와 모델 구조

Attention과 Transformer의 계산 구조를 구현과 모델 구조 설명으로 연결한다.

- [미래 토큰을 가리는 마스크](#lab-causal) / [CS336 2026 봄 A1 PDF 24~26쪽, scaled_dot_product_attention부터 transformer_block까지](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf)
- [Temperature와 top-p로 다음 토큰 고르기](#lab-decoding) / [CS336 2026 봄 A1 6절과 decoding 문제, PDF 37~38쪽](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf)

**학습 목표**

- Attention과 마스킹의 역할을 설명한다.
- 구현에서 요구되는 계산과 구조 소개를 구분한다.

**다루는 기술**: [Transformers & Attention](TECHNOLOGY_CATALOG.md#tech-transformers), [Neural Architectures & Mixture of Experts](TECHNOLOGY_CATALOG.md#tech-model-architectures)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [Transformers & Attention](TECHNOLOGY_CATALOG.md#tech-transformers) | [Neural Networks & Backpropagation](TECHNOLOGY_CATALOG.md#tech-neural-networks) (L2 원리 설명), [Linear Algebra](TECHNOLOGY_CATALOG.md#tech-linear-algebra) (L2 원리 설명) |

#### 핵심 설명

**Attention**

질의와 키의 관계로 값의 가중 조합을 계산한다. 입력과 출력의 차원, 마스킹과 정규화를 작은 사례에서 확인한다.

**Transformer 구성**

Attention과 feed-forward 계산, 잔차 연결과 정규화가 블록을 구성한다. 계산이 맞는지 확인하는 검사와 모델 전체 훈련의 평가는 나눠 진행한다.

**구조의 선택**

Mixture of Experts 등 구조 선택은 연산과 용량, 실행 방식에 영향을 준다. Transformer와 다른 구조를 비교할 때에는 바뀐 계산과 실행 조건을 함께 살핀다.

#### Stanford 강의에서 배우는 내용

**[CS 224N 2026 겨울](../courses/README.md#offering-stanford-cs224n-2026-winter)**

- **공식 과제**: attention 분석, 위치 표현 유도와 Transformer 구현과 학습을 요구한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Transformers & Attention](TECHNOLOGY_CATALOG.md#tech-transformers) / 원 강의 참여 조건: 필수 / [원문 자료](https://web.stanford.edu/class/cs224n/assignments_w26/a3.pdf) / PDF 1, 4, 5, 6쪽

**[CS 336 2026 봄](../courses/README.md#offering-stanford-cs336-2026-spring)**

- **공식 과제**: BPE tokenizer, Transformer, AdamW, 손실, 학습 loop 구현과 소형 언어 모델 학습을 요구한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Transformers & Attention](TECHNOLOGY_CATALOG.md#tech-transformers) / 원 강의 참여 조건: 필수 / [원문 자료](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf) / PDF 1쪽

#### 실습과 확인 기준

<a id="lab-causal"></a>

##### 미래 토큰을 가리는 마스크

1. 한 head에서 세 위치의 attention 점수를 모두 0으로 두고 value를 `[2, 6, 10]`으로 정한다. 각 행에서 미래 위치를 가리고 남은 점수에 softmax를 적용한다. 허용된 위치의 가중치는 서로 같다.
2. 가중합은 첫 위치부터 `[2, 4, 6]`이다. 마지막 value를 100으로 바꾸면 `[2, 4, 36]`이 된다. 마스크를 없앴을 때 첫 위치의 출력도 달라지는지 비교한다.

**남길 결과** 마스크 행렬과 마지막 토큰을 변경하기 전후의 출력표

<a id="lab-decoding"></a>

##### Temperature와 top-p로 다음 토큰 고르기

1. A와 B의 logit을 각각 `ln(4)`, `0`으로 둔다. Temperature가 1일 때 A와 B의 확률은 `4/5, 1/5`이고, 2일 때는 `2/3, 1/3`이다.
2. Top-p를 0.75로 고정하면 첫 분포에서는 A만 남고 둘째 분포에서는 A와 B 모두 남는다. 최빈 토큰, 표본으로 뽑힐 수 있는 토큰, 후보 제거 뒤 다시 정규화한 확률을 각각 적는다.

**남길 결과** 두 분포와 top-p 적용 전후의 후보표

<details>
<summary>심화 실습과 제출 기준</summary>

작은 Transformer 블록을 검사하고 마스킹을 바꿨을 때의 출력을 비교한다.

**제출물**: 블록 구현과 차원 및 마스킹 검사

**확인 기준**

- 출력 차원과 마스킹 동작을 독립 검사로 확인한다.
- 자료에서 설명한 모델 구조와 직접 구현한 범위를 구분한다.

</details>

**이해 확인**

- 마스킹이 없으면 어떤 정보가 새어 나갈 수 있는가?
- 구조를 설명하는 능력과 훈련을 재현하는 능력은 어떻게 다른가?

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Model Engineer](../pathways/model-engineer.md)<br>입력 표현과 모델 구조 / 핵심 학습 | 연결한 원문 범위의 원리와 실험 선택 |
| [AI Platform Engineer](../pathways/platform-engineer.md)<br>기반 보충 / 함께 살펴보기 | 모델 구조와 계산의 이해 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CS 224N 2026 겨울](../courses/README.md#offering-stanford-cs224n-2026-winter)<br>[Transformers & Attention](TECHNOLOGY_CATALOG.md#tech-transformers)<br>원 강의: L3 구현 요구, 필수 | [Assignment 3, part 3; PDF heading Winter 2026, PDF 1, 4, 5, 6쪽](https://web.stanford.edu/class/cs224n/assignments_w26/a3.pdf) |
| [CS 336 2026 봄](../courses/README.md#offering-stanford-cs336-2026-spring)<br>[Transformers & Attention](TECHNOLOGY_CATALOG.md#tech-transformers)<br>원 강의: L3 구현 요구, 필수 | [Assignment 1 v26.0.3, overview, PDF 1쪽](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf) |
| [CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)<br>[Transformers & Attention](TECHNOLOGY_CATALOG.md#tech-transformers)<br>원 강의: L2 원리 설명, 필수 | [Fall 2026 Lecture 1, PDF 24, 33, 56, 61, 66, 75쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture1.pdf) |
| [CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)<br>[Neural Architectures & Mixture of Experts](TECHNOLOGY_CATALOG.md#tech-model-architectures)<br>원 강의: L2 원리 설명, 필수 | [Fall 2026 Lecture 2, PDF 32, 42, 57, 74, 107, 121쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture2.pdf) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t2-1) / [이 분야의 학습 흐름](../tracks/T2-models-training.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-pretraining"></a>

### 사전훈련과 최적화 실험

작은 언어 모델의 훈련을 재현하고 손실과 자원 사용, 안정성을 비교한다.

[한 번의 갱신과 검증 손실](#lab-training-step) / [CS336 2026 봄 A1 PDF 29쪽 cross_entropy, 32쪽 adamw, 36~37쪽 training_together](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf)

**학습 목표**

- 훈련 목적과 데이터 분할, 파라미터 갱신을 연결한다.
- 최적화 설정의 영향을 같은 조건에서 비교한다.

**다루는 기술**: [Pretraining](TECHNOLOGY_CATALOG.md#tech-pretraining), [Training Optimization](TECHNOLOGY_CATALOG.md#tech-training-optimization)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [Pretraining](TECHNOLOGY_CATALOG.md#tech-pretraining) | [Transformers & Attention](TECHNOLOGY_CATALOG.md#tech-transformers) (L2 원리 설명), [Data Engineering & Pipelines](TECHNOLOGY_CATALOG.md#tech-data-pipelines) (L2 원리 설명), [Tokenization](TECHNOLOGY_CATALOG.md#tech-tokenization) (L2 원리 설명) |
| [Training Optimization](TECHNOLOGY_CATALOG.md#tech-training-optimization) | [Optimization](TECHNOLOGY_CATALOG.md#tech-optimization) (L2 원리 설명), [Deep Learning Practice](TECHNOLOGY_CATALOG.md#tech-deep-learning) (L2 원리 설명) |

#### 핵심 설명

**훈련 계약**

데이터와 모델 구조, 손실과 최적화 설정을 함께 고정한다. 훈련이 진행됐다는 로그와 모델이 일반화한다는 근거는 구분한다.

**최적화와 안정성**

학습률과 정밀도, 메모리 전략은 훈련의 안정성과 자원 사용에 영향을 준다. 설정을 여러 개 동시에 바꾸기보다 비교 조건을 명확히 한다.

**실험 기록**

체크포인트와 설정, 데이터 버전과 평가 결과를 연결한다. API로 이미 훈련된 모델을 사용하는 수업의 공통 선수조건으로 이 구현을 요구하지 않는다.

#### Stanford 강의에서 배우는 내용

**[CS 336 2026 봄](../courses/README.md#offering-stanford-cs336-2026-spring)**

- **공식 과제**: BPE tokenizer, Transformer, AdamW, 손실, 학습 loop 구현과 소형 언어 모델 학습을 요구한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Training Optimization](TECHNOLOGY_CATALOG.md#tech-training-optimization) / 원 강의 참여 조건: 필수 / [원문 자료](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf) / PDF 1쪽

**[CS 224N 2026 겨울](../courses/README.md#offering-stanford-cs224n-2026-winter)**

- **공식 과제**: Word2Vec gradient 유도, Adam/dropout 설명, neural dependency parser 구현과 학습과 오류 분석을 요구한다.

  자료 수준 L2 원리 설명 / 원 강의 주제 [Training Optimization](TECHNOLOGY_CATALOG.md#tech-training-optimization) / 원 강의 참여 조건: 필수 / [원문 자료](https://web.stanford.edu/class/cs224n/assignments_w26/a2.pdf) / PDF 1, 2, 4, 5, 7, 8쪽

#### 실습과 확인 기준

<a id="lab-training-step"></a>

##### 한 번의 갱신과 검증 손실

1. 다음 토큰은 A 또는 B다. `P(A)=1/(1+exp(−w))`, `P(B)=1−P(A)`로 두고 `w=0`에서 시작한다. 훈련 예제의 정답은 A다. 이때 손실의 기울기 `P(A)−1`은 −0.5다.
2. 학습률 0.1과 1로 각각 SGD 한 번을 적용한다. 새 가중치는 0.05와 0.5다. 각 경우의 훈련 손실 `−ln P(A)`를 계산한다.
3. 별도 검증셋은 같은 문맥에 정답 A 한 건과 B 한 건이다. 두 손실의 평균은 학습률 0.1에서 약 0.6935, 학습률 1에서 약 0.7241이다. 훈련 손실만 보고 학습률을 골랐을 때와 비교한다.

**남길 결과** 같은 초기값에서 구한 두 가중치와 훈련 및 검증 손실표

<details>
<summary>심화 실습과 제출 기준</summary>

소형 언어 모델의 훈련 설정 하나를 바꾸고 손실과 자원 사용을 비교한다.

**제출물**: 훈련 코드, 설정과 대조 실험 기록

**확인 기준**

- 데이터와 평가 조건을 고정한다.
- 변경한 설정과 관측한 효과, 남은 설명의 한계를 구분한다.

</details>

**이해 확인**

- 훈련 손실만으로 모델을 비교해도 되는가?
- 학습률과 정밀도를 함께 바꾸면 원인 해석이 어떻게 달라지는가?

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Model Engineer](../pathways/model-engineer.md)<br>사전훈련과 규모 실험 / 핵심 학습 | 연결한 원문 범위의 원리와 실험 선택 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CS 336 2026 봄](../courses/README.md#offering-stanford-cs336-2026-spring)<br>[Training Optimization](TECHNOLOGY_CATALOG.md#tech-training-optimization)<br>원 강의: L3 구현 요구, 필수 | [Assignment 1 v26.0.3, overview, PDF 1쪽](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf) |
| [CS 336 2026 봄](../courses/README.md#offering-stanford-cs336-2026-spring)<br>[Pretraining](TECHNOLOGY_CATALOG.md#tech-pretraining)<br>원 강의: L3 구현 요구, 필수 | [Assignment 1 v26.0.3, overview, PDF 1쪽](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf) |
| [CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)<br>[Pretraining](TECHNOLOGY_CATALOG.md#tech-pretraining)<br>원 강의: L2 원리 설명, 필수 | [Lecture 3: training and adaptation, PDF 11, 12, 42, 43, 53, 54, 55, 70, 71, 87, 88, 128, 129쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf) |
| [CS 224N 2026 겨울](../courses/README.md#offering-stanford-cs224n-2026-winter)<br>[Training Optimization](TECHNOLOGY_CATALOG.md#tech-training-optimization)<br>원 강의: L2 원리 설명, 필수 | [A2 parts 1–3, PDF 1, 2, 4, 5, 7, 8쪽](https://web.stanford.edu/class/cs224n/assignments_w26/a2.pdf) |
| [CME 296 2026 봄](../courses/README.md#offering-stanford-cme296-2026-spring)<br>[Training Optimization](TECHNOLOGY_CATALOG.md#tech-training-optimization)<br>원 강의: L2 원리 설명, 필수 | [Spring 2026 Lecture 6, PDF 14, 40, 49, 58, 63, 72, 80, 89, 113쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture6.pdf) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t2-2) / [이 분야의 학습 흐름](../tracks/T2-models-training.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-scaling"></a>

### Scaling Laws와 자원 배분 실험

작은 실험에서 데이터와 모델, 연산량의 관계를 추정하고 가정을 검토한다.

[같은 연산 예산에서 모델 크기 고르기](#lab-isoflops) / [CS336 2026 봄 A3 PDF 2~3쪽, chinchilla_isoflops](https://github.com/stanford-cs336/assignment3-scaling/blob/03e9372992e913061b9e78b5cfcb62ad8a87de35/cs336_assignment3_scaling.pdf)

**학습 목표**

- 자원 조건을 명시한 비교 실험을 설계한다.
- 관측 범위 밖의 추정에 어떤 가정이 필요한지 설명한다.

**다루는 기술**: [Scaling Laws](TECHNOLOGY_CATALOG.md#tech-scaling-laws)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [Scaling Laws](TECHNOLOGY_CATALOG.md#tech-scaling-laws) | [Statistics & Inference](TECHNOLOGY_CATALOG.md#tech-statistics) (L2 원리 설명) |

#### 핵심 설명

**비교할 축**

모델 크기와 데이터 양, 연산 예산을 나눠 다룬다. 총 자원이 다른 실험을 단순 성능 순위로만 비교하지 않는다.

**경향과 가정**

Scaling Law는 정해진 조건에서 관측한 경향을 모델링한다. 작은 실험의 관계를 다른 데이터와 구조에 그대로 적용하는 데에는 추가 검증이 필요하다.

**실험의 활용**

예산 안에서 어떤 실험을 추가할지 정한다. 추정 오차와 가정의 한계도 자원 배분 판단에 포함한다.

#### Stanford 강의에서 배우는 내용

**[CS 336 2026 봄](../courses/README.md#offering-stanford-cs336-2026-spring)**

- **공식 과제**: 고정 계산 예산 아래 학습 API 실험을 설계하고 scaling law를 적합해 최적 모델 크기, 토큰, hyperparameter를 추정하고 코드, 보고서를 제출한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Scaling Laws](TECHNOLOGY_CATALOG.md#tech-scaling-laws) / 원 강의 참여 조건: 필수 / [원문 자료](https://github.com/stanford-cs336/assignment3-scaling/blob/03e9372992e913061b9e78b5cfcb62ad8a87de35/cs336_assignment3_scaling.pdf) / PDF 1, 2, 3쪽

#### 실습과 확인 기준

<a id="lab-isoflops"></a>

##### 같은 연산 예산에서 모델 크기 고르기

1. `(모델 파라미터 수, 훈련 토큰 수, 최종 훈련 손실)`의 가상 기록 네 건을 쓴다. `(10M, 60M, 2.30)`, `(20M, 30M, 2.45)`, `(20M, 60M, 2.12)`, `(40M, 30M, 2.20)`이며 M은 백만이다.
2. 밀집 언어 모델의 근사식 `C ≈ 6 × 파라미터 수 × 토큰 수`로 묶으면 예산이 `3.6×10¹⁵`, `7.2×10¹⁵` FLOPs인 두 집합이 나온다. 각 집합에서 손실이 가장 낮은 모델은 각각 10M과 20M이다.
3. 각 예산에서 시험하지 않은 모델 크기를 하나 더 제안한다. 예산 두 개의 최솟값만으로 더 큰 모델의 최적 크기를 단정하기 어려운 이유를 적는다.

**남길 결과** 예산별 실험표, 선택한 모델 크기와 추가로 측정할 조건

<details>
<summary>심화 실습과 제출 기준</summary>

서로 다른 규모의 작은 훈련 실험 결과로 자원 배분안을 비교한다.

**제출물**: 실험 표, 추정 모델과 자원 배분 근거

**확인 기준**

- 데이터와 모델, 연산량을 구분해 기록한다.
- 추정 범위와 외삽의 한계를 명시한다.

</details>

**이해 확인**

- 어떤 조건이 바뀌면 추정 관계를 다시 확인해야 하는가?
- 좋은 추정과 좋은 자원 배분 결정은 같은 것인가?

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Model Engineer](../pathways/model-engineer.md)<br>사전훈련과 규모 실험 / 선택 심화 | 연결한 원문 범위의 원리와 실험 선택 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CS 336 2026 봄](../courses/README.md#offering-stanford-cs336-2026-spring)<br>[Scaling Laws](TECHNOLOGY_CATALOG.md#tech-scaling-laws)<br>원 강의: L3 구현 요구, 필수 | [A3 v26.0.5, overview / Scaling Laws Review, PDF 1, 2, 3쪽](https://github.com/stanford-cs336/assignment3-scaling/blob/03e9372992e913061b9e78b5cfcb62ad8a87de35/cs336_assignment3_scaling.pdf) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t2-2) / [이 분야의 학습 흐름](../tracks/T2-models-training.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-finetuning"></a>

### 미세조정, SFT와 PEFT

이미 훈련된 모델을 과업에 맞게 조정하고 전체 갱신과 파라미터 효율화 방법을 비교한다.

[SFT 예제와 LoRA 행렬 설계](#lab-lora) / [CME295 2026 가을 SFT, PDF 42~43쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf#page=42)

**학습 목표**

- SFT의 데이터와 목적을 설명한다.
- PEFT와 LoRA의 분류 및 적용 범위를 구분한다.

**다루는 기술**: [Fine-Tuning & Model Adaptation](TECHNOLOGY_CATALOG.md#tech-finetuning), [Supervised Fine-Tuning](TECHNOLOGY_CATALOG.md#tech-sft), [Parameter-Efficient Fine-Tuning](TECHNOLOGY_CATALOG.md#tech-peft), [LoRA](TECHNOLOGY_CATALOG.md#tech-lora)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [Supervised Fine-Tuning](TECHNOLOGY_CATALOG.md#tech-sft) | [Deep Learning Practice](TECHNOLOGY_CATALOG.md#tech-deep-learning) (L2 원리 설명), [Data Curation & Filtering](TECHNOLOGY_CATALOG.md#tech-data-curation) (L2 원리 설명) |
| [LoRA](TECHNOLOGY_CATALOG.md#tech-lora) | [Deep Learning Practice](TECHNOLOGY_CATALOG.md#tech-deep-learning) (L2 원리 설명), [Linear Algebra](TECHNOLOGY_CATALOG.md#tech-linear-algebra) (L2 원리 설명) |

#### 핵심 설명

**미세조정과 SFT**

기존 모델을 추가 데이터로 훈련해 목표 과업에 맞춘다. SFT에서는 시연 데이터의 입력과 목표 출력이 어떤 행동을 가르치는지 확인한다.

**PEFT와 LoRA**

PEFT는 적은 수의 파라미터를 조정하는 방법들을 묶는 분류다. LoRA는 저랭크 갱신을 사용하는 한 방법이며, 분류상의 상위 개념을 수강 선수조건과 혼동하지 않는다.

**비교와 회귀**

적응 전후를 같은 과업에서 비교하고 기존 능력의 변화도 확인한다. 목표 과업의 개선과 다른 과업의 회귀를 함께 기록한다.

#### Stanford 강의에서 배우는 내용

**[CS 336 2026 봄](../courses/README.md#offering-stanford-cs336-2026-spring)**

- **공식 과제**: 선택 supplement에서 SFT와 DPO를 직접 구현하고 평가한다. 구현 범위에는 PPO나 보상 모델을 사용하는 RLHF가 포함되지 않는다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Supervised Fine-Tuning](TECHNOLOGY_CATALOG.md#tech-sft) / 원 강의 참여 조건: 선택 / [원문 자료](https://github.com/stanford-cs336/assignment5-alignment/blob/c2734a26308710949fe13226960a1e8cece94b7e/cs336_spring2026_assignment5_supplement_safety_rlhf.pdf) / PDF 1, 2, 4, 5, 6쪽

**[CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)**

- **강의자료**: 사전학습 목표, SFT, LoRA의 행렬 갱신, RLHF/DPO 비교와 증류 방법을 수식, 구조로 설명한다.

  자료 수준 L2 원리 설명 / 원 강의 주제 [Supervised Fine-Tuning](TECHNOLOGY_CATALOG.md#tech-sft) / 원 강의 참여 조건: 필수 / [원문 자료](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf) / PDF 11, 12, 42, 43, 53, 54, 55, 70, 71, 87, 88, 128, 129쪽

#### 실습과 확인 기준

<a id="lab-lora"></a>

##### SFT 예제와 LoRA 행렬 설계

1. 학습 예제로 ‘장비 반납일?’과 모범 답변 ‘금요일’ 한 쌍을 적는다. 표현이 다른 ‘언제까지 장비를 돌려주나요?’는 평가용으로 남겨 둔다.
2. 가중치 `W` 한 개의 모양은 `8×6`이다. rank 2인 LoRA에서 `ΔW=B×A`가 같은 모양이 되도록 B와 A의 차원을 적는다.
3. 편향을 제외하면 전체 갱신은 48개, LoRA는 `8×2 + 2×6 = 28`개를 훈련한다. 두 방식에서 기본 가중치의 갱신 여부와 평가에 쓸 질문을 표시한다.

**남길 결과** 훈련과 평가 예제, 행렬 두 개의 차원과 훈련 파라미터 수

<details>
<summary>심화 실습과 제출 기준</summary>

작은 과업에서 기본 모델과 적응한 모델을 비교하고 오류와 회귀를 기록한다.

**제출물**: 미세조정 설정, 데이터 명세와 전후 비교

**확인 기준**

- 기본 모델과 비교 조건, 데이터 분할을 명시한다.
- 목표 과업의 이득과 회귀 또는 비용을 함께 보고한다.

</details>

**이해 확인**

- LoRA를 사용했다는 사실만으로 데이터 품질이 보장되는가?
- 추가 문맥 제공으로 해결할 문제와 미세조정이 필요한 문제를 어떻게 나누는가?

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Model Engineer](../pathways/model-engineer.md)<br>적응과 정렬 / 핵심 학습 | 연결한 원문 범위의 원리와 실험 선택 |
| [Agent Engineer](../pathways/agent-engineer.md)<br>선택 심화 | RAG 및 문맥 구성과 미세조정의 선택 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)<br>[Supervised Fine-Tuning](TECHNOLOGY_CATALOG.md#tech-sft)<br>원 강의: L2 원리 설명, 필수 | [Lecture 3: training and adaptation, PDF 11, 12, 42, 43, 53, 54, 55, 70, 71, 87, 88, 128, 129쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf) |
| [CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)<br>[LoRA](TECHNOLOGY_CATALOG.md#tech-lora)<br>원 강의: L2 원리 설명, 필수 | [Lecture 3: training and adaptation, PDF 11, 12, 42, 43, 53, 54, 55, 70, 71, 87, 88, 128, 129쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf) |
| [CS 224N 2026 겨울](../courses/README.md#offering-stanford-cs224n-2026-winter)<br>[Parameter-Efficient Fine-Tuning](TECHNOLOGY_CATALOG.md#tech-peft)<br>원 강의: L2 원리 설명, 필수 | [Lecture 9: PEFT, low-rank composition, PDF 23, 44, 46, 47, 49, 50쪽](https://web.stanford.edu/class/cs224n/slides_w26/cs224n-2026-lecture09-peft.pdf) |
| [CS 224N 2026 겨울](../courses/README.md#offering-stanford-cs224n-2026-winter)<br>[LoRA](TECHNOLOGY_CATALOG.md#tech-lora)<br>원 강의: L2 원리 설명, 필수 | [Lecture 9: PEFT, low-rank composition, PDF 23, 44, 46, 47, 49, 50쪽](https://web.stanford.edu/class/cs224n/slides_w26/cs224n-2026-lecture09-peft.pdf) |
| [CS 336 2026 봄](../courses/README.md#offering-stanford-cs336-2026-spring)<br>[Supervised Fine-Tuning](TECHNOLOGY_CATALOG.md#tech-sft)<br>원 강의: L3 구현 요구, 선택 | [A5 supplement v26.0.0 overview; entirely optional; SFT and DPO sections, PDF 1, 2, 4, 5, 6쪽](https://github.com/stanford-cs336/assignment5-alignment/blob/c2734a26308710949fe13226960a1e8cece94b7e/cs336_spring2026_assignment5_supplement_safety_rlhf.pdf) |
| [CS 336 2026 봄](../courses/README.md#offering-stanford-cs336-2026-spring)<br>[Fine-Tuning & Model Adaptation](TECHNOLOGY_CATALOG.md#tech-finetuning)<br>원 강의: L3 구현 요구, 선택 | [A5 supplement v26.0.0 overview; entirely optional; SFT and DPO sections, PDF 1, 2, 4, 5, 6쪽](https://github.com/stanford-cs336/assignment5-alignment/blob/c2734a26308710949fe13226960a1e8cece94b7e/cs336_spring2026_assignment5_supplement_safety_rlhf.pdf) |
| [CME 296 2026 봄](../courses/README.md#offering-stanford-cme296-2026-spring)<br>[Fine-Tuning & Model Adaptation](TECHNOLOGY_CATALOG.md#tech-finetuning)<br>원 강의: L2 원리 설명, 필수 | [Spring 2026 Lecture 6, PDF 14, 40, 49, 58, 63, 72, 80, 89, 113쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture6.pdf) |
| [CME 296 2026 봄](../courses/README.md#offering-stanford-cme296-2026-spring)<br>[Supervised Fine-Tuning](TECHNOLOGY_CATALOG.md#tech-sft)<br>원 강의: L2 원리 설명, 필수 | [Spring 2026 Lecture 6, PDF 14, 40, 49, 58, 63, 72, 80, 89, 113쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture6.pdf) |
| [CME 296 2026 봄](../courses/README.md#offering-stanford-cme296-2026-spring)<br>[LoRA](TECHNOLOGY_CATALOG.md#tech-lora)<br>원 강의: L2 원리 설명, 필수 | [Spring 2026 Lecture 6, PDF 14, 40, 49, 58, 63, 72, 80, 89, 113쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture6.pdf) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t2-3) / [이 분야의 학습 흐름](../tracks/T2-models-training.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-preference-alignment"></a>

### 선호 데이터와 모델 정렬

선호와 보상, 정책 최적화가 모델 행동을 바꾸는 방식을 비교한다.

[선호 쌍과 DPO 손실](#lab-preference) / [CME295 2026 가을 Lecture 3, PDF 68~71쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf#page=68)

**학습 목표**

- 선호 데이터와 보상 모델의 역할을 구분한다.
- RLHF와 DPO의 비교 조건과 검증 한계를 설명한다.

**다루는 기술**: [RLHF](TECHNOLOGY_CATALOG.md#tech-rlhf), [Direct Preference Optimization](TECHNOLOGY_CATALOG.md#tech-dpo), [Model Alignment](TECHNOLOGY_CATALOG.md#tech-model-alignment)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [RLHF](TECHNOLOGY_CATALOG.md#tech-rlhf) | [Reinforcement Learning](TECHNOLOGY_CATALOG.md#tech-reinforcement-learning) (L2 원리 설명), [Deep Learning Practice](TECHNOLOGY_CATALOG.md#tech-deep-learning) (L2 원리 설명) |
| [Direct Preference Optimization](TECHNOLOGY_CATALOG.md#tech-dpo) | [Deep Learning Practice](TECHNOLOGY_CATALOG.md#tech-deep-learning) (L2 원리 설명), [Probability](TECHNOLOGY_CATALOG.md#tech-probability) (L2 원리 설명) |

#### 핵심 설명

**목표와 선호**

정렬에서 무엇을 바꾸려는지와 어떤 선호를 수집했는지를 먼저 정한다. 선호가 특정 평가자와 과업에 제한될 수 있음을 확인한다.

**방법의 구분**

보상 모델을 활용하는 훈련과 선호 쌍을 이용한 직접 최적화를 같은 구현으로 취급하지 않는다. 자료의 제목만으로 모든 RLHF 알고리즘 구현을 요구했다고 추론하지 않는다.

**평가와 제한**

선호 데이터에 맞춘 변화가 다른 과업에서도 유용한지 평가한다. 데이터의 선호 기준과 평가 조건이 달라질 때 결과가 유지되는지도 살핀다.

#### Stanford 강의에서 배우는 내용

**[CS 336 2026 봄](../courses/README.md#offering-stanford-cs336-2026-spring)**

- **공식 과제**: 선택 supplement에서 SFT와 DPO를 직접 구현하고 평가한다. 구현 범위에는 PPO나 보상 모델을 사용하는 RLHF가 포함되지 않는다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Direct Preference Optimization](TECHNOLOGY_CATALOG.md#tech-dpo) / 원 강의 참여 조건: 선택 / [원문 자료](https://github.com/stanford-cs336/assignment5-alignment/blob/c2734a26308710949fe13226960a1e8cece94b7e/cs336_spring2026_assignment5_supplement_safety_rlhf.pdf) / PDF 1, 2, 4, 5, 6쪽

**[CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)**

- **강의자료**: 사전학습 목표, SFT, LoRA의 행렬 갱신, RLHF/DPO 비교와 증류 방법을 수식, 구조로 설명한다.

  자료 수준 L2 원리 설명 / 원 강의 주제 [RLHF](TECHNOLOGY_CATALOG.md#tech-rlhf) / 원 강의 참여 조건: 필수 / [원문 자료](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf) / PDF 11, 12, 42, 43, 53, 54, 55, 70, 71, 87, 88, 128, 129쪽

#### 실습과 확인 기준

<a id="lab-preference"></a>

##### 선호 쌍과 DPO 손실

1. 근거 문서에는 ‘신청 마감은 목요일’이라고 쓰여 있다. ‘목요일입니다’와 ‘금요일까지 접수해도 됩니다’에서 근거 일치를 기준으로 선택한 답과 제외한 답을 표시한다.
2. `r=P(선택한 답)/P(제외한 답)`으로 둔다. 기준 모델의 r은 1이고 새 모델의 r은 2다. β=1일 때 이 예제의 DPO 손실 `−ln(sigmoid(ln(r새/r기준)))`을 계산한다. 갱신 전 약 0.693에서 약 0.405로 줄어든다.
3. 탈락한 답을 더 길게 바꿔도 처음 세운 선호 기준이 유지되는지 확인한다. 별도 평가에는 마감일이 다른 문서를 사용한다.

**남길 결과** 선호 기준과 답변 쌍, 갱신 전후의 DPO 손실

<details>
<summary>심화 실습과 제출 기준</summary>

작은 선호 데이터의 기준을 작성하고 정렬 전후를 평가할 비교 계획을 만든다.

**제출물**: 선호 기준, 데이터 예시와 평가 계획

**확인 기준**

- 선호의 대상과 수집 조건을 설명한다.
- 평가 자료를 훈련 자료와 분리하고 편향 가능성을 기록한다.

</details>

**이해 확인**

- 선호 일치와 사실 정확성은 같은 평가인가?
- RLHF라는 강의 제목으로 어떤 구현을 확인할 수 없는가?

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Model Engineer](../pathways/model-engineer.md)<br>적응과 정렬 / 선택 심화 | 연결한 원문 범위의 원리와 실험 선택 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)<br>[RLHF](TECHNOLOGY_CATALOG.md#tech-rlhf)<br>원 강의: L2 원리 설명, 필수 | [Lecture 3: training and adaptation, PDF 11, 12, 42, 43, 53, 54, 55, 70, 71, 87, 88, 128, 129쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf) |
| [CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)<br>[Direct Preference Optimization](TECHNOLOGY_CATALOG.md#tech-dpo)<br>원 강의: L2 원리 설명, 필수 | [Lecture 3: training and adaptation, PDF 11, 12, 42, 43, 53, 54, 55, 70, 71, 87, 88, 128, 129쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf) |
| [CS 336 2026 봄](../courses/README.md#offering-stanford-cs336-2026-spring)<br>[Direct Preference Optimization](TECHNOLOGY_CATALOG.md#tech-dpo)<br>원 강의: L3 구현 요구, 선택 | [A5 supplement v26.0.0 overview; entirely optional; SFT and DPO sections, PDF 1, 2, 4, 5, 6쪽](https://github.com/stanford-cs336/assignment5-alignment/blob/c2734a26308710949fe13226960a1e8cece94b7e/cs336_spring2026_assignment5_supplement_safety_rlhf.pdf) |
| [CS 336 2026 봄](../courses/README.md#offering-stanford-cs336-2026-spring)<br>[Model Alignment](TECHNOLOGY_CATALOG.md#tech-model-alignment)<br>원 강의: L3 구현 요구, 선택 | [A5 supplement v26.0.0 overview; entirely optional; SFT and DPO sections, PDF 1, 2, 4, 5, 6쪽](https://github.com/stanford-cs336/assignment5-alignment/blob/c2734a26308710949fe13226960a1e8cece94b7e/cs336_spring2026_assignment5_supplement_safety_rlhf.pdf) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t2-3) / [이 분야의 학습 흐름](../tracks/T2-models-training.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-verifiable-rewards"></a>

### 검증 가능한 보상과 GRPO

정답을 검사할 수 있는 과업에서 보상과 정책 갱신을 구현하고 실패를 분석한다.

[같은 요청 안에서 보상 비교하기](#lab-group-reward) / [CS336 2026 봄 A5 PDF 16~18쪽, compute_rollout_rewards와 compute_group_normalized_rewards_grpo](https://github.com/stanford-cs336/assignment5-alignment/blob/c2734a26308710949fe13226960a1e8cece94b7e/cs336_spring2026_assignment5_alignment.pdf)

**학습 목표**

- 보상 계산과 정책 갱신의 역할을 구분한다.
- 목표와 보상 함수가 어긋나는 사례를 설명한다.

**다루는 기술**: [Reasoning RL & GRPO](TECHNOLOGY_CATALOG.md#tech-rlvr)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [Reasoning RL & GRPO](TECHNOLOGY_CATALOG.md#tech-rlvr) | [Reinforcement Learning](TECHNOLOGY_CATALOG.md#tech-reinforcement-learning) (L2 원리 설명), [Transformers & Attention](TECHNOLOGY_CATALOG.md#tech-transformers) (L2 원리 설명) |

#### 핵심 설명

**보상의 정의**

정답 검사나 실행 결과처럼 확인 가능한 신호로 보상을 구성한다. 검사기가 확인한 범위와 실제 문제 해결의 범위가 같은지 점검한다.

**정책 갱신**

GRPO는 정책을 최적화하는 방법이며 검증 가능한 보상을 쓰는 접근 전체와 동의어가 아니다. 알고리즘 선택과 보상 설계를 나눠 설명한다.

**실험과 오류**

보상 계산, 생성과 평가를 각각 검사한다. 높은 보상만 보고 실제 과업 성능이 좋아졌다고 결론내리지 않는다.

#### Stanford 강의에서 배우는 내용

**[CS 336 2026 봄](../courses/README.md#offering-stanford-cs336-2026-spring)**

- **공식 과제**: Prompting baseline과 GRPO, 정책 gradient 변형을 구현하고 GSM8K에서 비교한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Reasoning RL & GRPO](TECHNOLOGY_CATALOG.md#tech-rlvr) / 원 강의 참여 조건: 필수 / [원문 자료](https://github.com/stanford-cs336/assignment5-alignment/blob/c2734a26308710949fe13226960a1e8cece94b7e/cs336_spring2026_assignment5_alignment.pdf) / PDF 1, 2쪽

#### 실습과 확인 기준

<a id="lab-group-reward"></a>

##### 같은 요청 안에서 보상 비교하기

1. 요청은 ‘3+4의 값을 정수 하나로 답하라’다. `7`, `8`, `7`, `답은 7` 네 응답에 대해 형식과 값이 모두 맞으면 1, 나머지는 0을 준다.
2. 보상 `[1, 0, 1, 0]`의 평균을 각 보상에서 뺀다. 두 응답은 +0.5, 두 응답은 −0.5다. 전부 정답이면 중심화한 값이 모두 0인 이유도 적는다. 원 과제에서는 표준편차를 이용한 정규화까지 살핀다.

**남길 결과** 응답별 형식 및 정답 판정, 보상과 그룹 평균을 뺀 결과

<details>
<summary>심화 실습과 제출 기준</summary>

작은 정답 검사 과업의 보상 함수를 검사하고 정책 갱신 실험을 설계한다.

**제출물**: 보상 검사, 훈련 설정과 오류 사례

**확인 기준**

- 오답과 형식 오류의 보상을 구분해 검사한다.
- 보상과 별도 과업 평가의 차이를 설명한다.

</details>

**이해 확인**

- 검사기의 허점을 이용하면 어떤 결과가 생기는가?
- GRPO와 RLVR를 같은 용어로 쓰면 무엇이 가려지는가?

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Model Engineer](../pathways/model-engineer.md)<br>적응과 정렬 / 선택 심화 | 연결한 원문 범위의 원리와 실험 선택 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CS 336 2026 봄](../courses/README.md#offering-stanford-cs336-2026-spring)<br>[Reasoning RL & GRPO](TECHNOLOGY_CATALOG.md#tech-rlvr)<br>원 강의: L3 구현 요구, 필수 | [Assignment 5 v26.0.0, overview / introduction, PDF 1, 2쪽](https://github.com/stanford-cs336/assignment5-alignment/blob/c2734a26308710949fe13226960a1e8cece94b7e/cs336_spring2026_assignment5_alignment.pdf) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t2-3) / [이 분야의 학습 흐름](../tracks/T2-models-training.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-distillation"></a>

### 지식 증류와 학생 모델 평가

교사 모델에서 만든 신호를 학생 모델에 전달하고 전이의 범위를 검토한다.

[학생의 예측을 교사 분포와 비교하기](#lab-teacher-signal) / [CME295 2026 가을 Lecture 3, 학생이 만든 문맥과 교사 예측 PDF 126~129쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf#page=126)

**학습 목표**

- 교사 출력과 학생의 훈련 목표를 연결한다.
- 학생의 성능과 비용을 별도로 평가한다.

**다루는 기술**: [Knowledge Distillation](TECHNOLOGY_CATALOG.md#tech-distillation)

#### 핵심 설명

**교사와 학생**

교사의 출력과 행동을 학생 모델의 훈련 신호로 사용할 수 있다. 교사의 오류와 데이터 선택이 학생에게 전달될 수 있으므로 생성 자료를 검토한다.

**전이의 범위**

어떤 행동과 과업을 전달하려는지 정한다. 특정 과업의 전이를 모델 전체 능력의 복제로 해석하지 않는다.

**성능과 실행**

학생 모델의 품질과 실행 비용을 함께 비교한다. 증류는 T2의 훈련 방법이며 T3의 서빙 효율에도 연결될 수 있다.

#### Stanford 강의에서 배우는 내용

**[CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)**

- **강의자료**: 사전학습 목표, SFT, LoRA의 행렬 갱신, RLHF/DPO 비교와 증류 방법을 수식, 구조로 설명한다.

  자료 수준 L2 원리 설명 / 원 강의 주제 [Knowledge Distillation](TECHNOLOGY_CATALOG.md#tech-distillation) / 원 강의 참여 조건: 필수 / [원문 자료](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf) / PDF 11, 12, 42, 43, 53, 54, 55, 70, 71, 87, 88, 128, 129쪽

**[CME 296 2026 봄](../courses/README.md#offering-stanford-cme296-2026-spring)**

- **강의자료**: 모델 훈련과 SFT, preference tuning, LoRA 및 progressive/consistency distillation의 방법을 설명한다.

  자료 수준 L2 원리 설명 / 원 강의 주제 [Knowledge Distillation](TECHNOLOGY_CATALOG.md#tech-distillation) / 원 강의 참여 조건: 필수 / [원문 자료](https://cme296.stanford.edu/slides/spring26-cme296-lecture6.pdf) / PDF 14, 40, 49, 58, 63, 72, 80, 89, 113쪽

#### 실습과 확인 기준

<a id="lab-teacher-signal"></a>

##### 학생의 예측을 교사 분포와 비교하기

1. 두 토큰 A와 B만 있는 예에서 학생이 생성한 같은 문맥에 교사가 `[0.8, 0.2]`를 주었다. 이 벡터는 교사의 다음 토큰 분포다. 정답 판정에서 얻는 0 또는 1의 보상과 어떤 점이 다른지 적는다.
2. 학생의 분포를 `[0.5, 0.5]`에서 `[0.7, 0.3]`으로 바꿔 본다. 교사 분포를 목표로 한 교차엔트로피 `−0.8 ln P학생(A) − 0.2 ln P학생(B)`는 약 0.693에서 0.526으로 줄어든다.
3. 교사 분포에 가까워졌다는 계산 결과를 적고, 과업의 정답률을 확인할 별도의 평가 사례를 한 건 만든다. 교사가 틀릴 수 있는 경우에는 정답을 확인할 근거도 붙인다.

**남길 결과** 교사와 학생의 분포, 교차엔트로피와 별도 평가 사례

<details>
<summary>심화 실습과 제출 기준</summary>

작은 과업의 교사 응답을 검토하고 학생 모델 비교를 위한 데이터 및 평가안을 만든다.

**제출물**: 교사 데이터 표본과 학생 평가 계획

**확인 기준**

- 교사 응답의 오류와 선택 기준을 기록한다.
- 품질과 비용 비교의 조건을 명시한다.

</details>

**이해 확인**

- 교사의 어떤 오류가 학생에게 전달될 수 있는가?
- 작은 모델이라는 이유만으로 경제성이 좋아졌다고 판단할 수 있는가?

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Model Engineer](../pathways/model-engineer.md)<br>적응과 정렬 / 선택 심화 | 연결한 원문 범위의 원리와 실험 선택 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)<br>[Knowledge Distillation](TECHNOLOGY_CATALOG.md#tech-distillation)<br>원 강의: L2 원리 설명, 필수 | [Lecture 3: training and adaptation, PDF 11, 12, 42, 43, 53, 54, 55, 70, 71, 87, 88, 128, 129쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf) |
| [CME 296 2026 봄](../courses/README.md#offering-stanford-cme296-2026-spring)<br>[Knowledge Distillation](TECHNOLOGY_CATALOG.md#tech-distillation)<br>원 강의: L2 원리 설명, 필수 | [Spring 2026 Lecture 6, PDF 14, 40, 49, 58, 63, 72, 80, 89, 113쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture6.pdf) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t2-3) / [이 분야의 학습 흐름](../tracks/T2-models-training.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-diffusion-flow"></a>

### Diffusion과 Flow Matching

생성 과정을 분포와 연속 변화의 관점에서 비교한다.

[잡음과 속도장을 한 차원에서 비교하기](#lab-noise-flow) / [CME296 2026 봄 Lecture 1, PDF 49~53쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture1.pdf#page=49)

**학습 목표**

- 노이즈와 역과정, 분포를 잇는 흐름의 역할을 구분한다.
- 수치 계산과 생성 결과의 평가를 연결한다.

**다루는 기술**: [Diffusion & Score-Based Models](TECHNOLOGY_CATALOG.md#tech-diffusion), [Flow Matching](TECHNOLOGY_CATALOG.md#tech-flow-matching)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [Diffusion & Score-Based Models](TECHNOLOGY_CATALOG.md#tech-diffusion) | [Deep Learning Practice](TECHNOLOGY_CATALOG.md#tech-deep-learning) (L2 원리 설명), [Probability](TECHNOLOGY_CATALOG.md#tech-probability) (L2 원리 설명) |
| [Flow Matching](TECHNOLOGY_CATALOG.md#tech-flow-matching) | [Deep Learning Practice](TECHNOLOGY_CATALOG.md#tech-deep-learning) (L2 원리 설명), [Numerical Methods & Differential Equations](TECHNOLOGY_CATALOG.md#tech-numerical-methods) (L2 원리 설명) |

#### 핵심 설명

**생성 과정**

Diffusion은 노이즈를 더하는 과정과 이를 되돌리는 생성 과정을 다룬다. Flow Matching은 분포를 연결하는 흐름을 다루며 모델링과 수치 계산의 선택을 함께 살핀다.

**계산과 근사**

연속 과정을 실제로 계산할 때에는 이산 단계와 수치 오차가 생긴다. 생성 속도와 결과 품질을 같은 실행 조건에서 비교한다.

**비교할 조건**

생성 결과를 비교할 때에는 초기 조건과 계산 단계를 기록한다. 계산 비용과 근사 오차, 결과 품질을 함께 살펴 어떤 조건에서 차이가 생겼는지 설명한다.

#### Stanford 강의에서 배우는 내용

**[CME 296 2026 봄](../courses/README.md#offering-stanford-cme296-2026-spring)**

- **강의자료**: DDPM의 학습 목적과 ELBO 유도, denoising과 sampling의 원리를 설명한다.

  자료 수준 L2 원리 설명 / 원 강의 주제 [Diffusion & Score-Based Models](TECHNOLOGY_CATALOG.md#tech-diffusion) / 원 강의 참여 조건: 필수 / [원문 자료](https://cme296.stanford.edu/slides/spring26-cme296-lecture1.pdf) / PDF 78, 82, 111쪽

- **강의자료**: velocity field, 확률 경로, 연속 방정식과 conditional flow matching의 학습, ODE sampling을 설명한다.

  자료 수준 L2 원리 설명 / 원 강의 주제 [Flow Matching](TECHNOLOGY_CATALOG.md#tech-flow-matching) / 원 강의 참여 조건: 필수 / [원문 자료](https://cme296.stanford.edu/slides/spring26-cme296-lecture3.pdf) / PDF 19, 20, 32, 44쪽

#### 실습과 확인 기준

<a id="lab-noise-flow"></a>

##### 잡음과 속도장을 한 차원에서 비교하기

1. 깨끗한 값 `x=1`과 잡음 표본 `ε=−1`을 쓴다. `ᾱ=0.64`일 때 `xₜ=√ᾱ × x + √(1−ᾱ) × ε`는 0.2다. 같은 x에서 잡음의 부호를 바꾸면 어디로 이동할지 계산한다.
2. Flow Matching의 직선 경로 예로 잡음 −1과 데이터 1을 `x(t)=(1−t)×(−1)+t×1`로 잇는다. 중간 위치는 0이고 목표 속도는 2다. 그 지점에서 시간 0.25만큼 전진하면 0.5에 도달한다.
3. 예시 하나에서 정한 잡음 표본과 속도를 표시한다. 실제 훈련에서는 여러 표본에서 예측값과 목표를 비교한다.

**남길 결과** 전방 잡음 계산과 직선 경로의 중간값 및 목표 속도

<details>
<summary>심화 실습과 제출 기준</summary>

간단한 분포 이동 또는 노이즈 예시로 생성 단계와 수치 계산의 차이를 설명한다.

**제출물**: 과정 도식과 수치 계산 비교 계획

**확인 기준**

- 모델링의 가정과 계산 근사를 구분한다.
- 단계 수를 바꾼 비교에서 비용과 결과 품질을 함께 다룬다.

</details>

**이해 확인**

- 노이즈 과정과 생성 과정은 어떤 관계인가?
- 수치 계산 설정이 바뀌면 비교를 어떻게 통제해야 하는가?

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Model Engineer](../pathways/model-engineer.md)<br>선택 심화 | 연결한 원문 범위의 원리와 실험 선택 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CME 296 2026 봄](../courses/README.md#offering-stanford-cme296-2026-spring)<br>[Diffusion & Score-Based Models](TECHNOLOGY_CATALOG.md#tech-diffusion)<br>원 강의: L2 원리 설명, 필수 | [Lecture 1: DDPM derivation, PDF 78, 82, 111쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture1.pdf) |
| [CME 296 2026 봄](../courses/README.md#offering-stanford-cme296-2026-spring)<br>[Flow Matching](TECHNOLOGY_CATALOG.md#tech-flow-matching)<br>원 강의: L2 원리 설명, 필수 | [Lecture 3: Flow matching, PDF 19, 20, 32, 44쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture3.pdf) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t2-4) / [이 분야의 학습 흐름](../tracks/T2-models-training.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-vision-multimodal"></a>

### Vision과 멀티모달 모델

이미지와 언어 등 서로 다른 입력의 표현과 결합을 다룬다.

[이미지와 설명의 짝 찾기](#lab-image-text) / [CME296 2026 봄 Lecture 4, PDF 104~108쪽과 116~118쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf#page=104)

**학습 목표**

- 모달리티별 표현과 정렬의 역할을 설명한다.
- 기술 지표와 사람의 평가를 구분한다.

**다루는 기술**: [Vision Models](TECHNOLOGY_CATALOG.md#tech-vision-models), [Multimodal Models](TECHNOLOGY_CATALOG.md#tech-multimodal-models)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [Multimodal Models](TECHNOLOGY_CATALOG.md#tech-multimodal-models) | [Deep Learning Practice](TECHNOLOGY_CATALOG.md#tech-deep-learning) (L2 원리 설명) |

#### 핵심 설명

**표현과 결합**

서로 다른 입력은 표현 방식과 정보의 구조가 다르다. 어떤 정보가 연결되고 어떤 정보가 손실되는지 확인하며 모델의 결합 방식을 살핀다.

**정렬과 과업**

입력 간 대응 관계를 사용하는 것과 목표 과업을 수행하는 것은 구분해 평가한다. 인식과 생성의 결과를 같은 지표 하나로 판단하지 않는다.

**도메인과 모달리티**

Vision은 모달리티이며 의료나 제조 같은 적용 도메인과는 별도 축이다. 실제 도메인에서 필요한 추가 지식과 검토를 보존한다.

#### Stanford 강의에서 배우는 내용

**[CME 296 2026 봄](../courses/README.md#offering-stanford-cme296-2026-spring)**

- **강의자료**: Latent representation과 VAE, ViT, CLIP을 바탕으로 조건부 생성의 구조를 설명한다.

  자료 수준 L2 원리 설명 / 원 강의 주제 [Vision Models](TECHNOLOGY_CATALOG.md#tech-vision-models) / 원 강의 참여 조건: 필수 / [원문 자료](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf) / PDF 55, 66, 72, 79, 104, 116쪽

- **강의자료**: U-Net과 DiT, joint attention 및 condition 주입을 사용하는 이미지 생성 구조를 설명한다.

  자료 수준 L2 원리 설명 / 원 강의 주제 [Vision Models](TECHNOLOGY_CATALOG.md#tech-vision-models) / 원 강의 참여 조건: 필수 / [원문 자료](https://cme296.stanford.edu/slides/spring26-cme296-lecture5.pdf) / PDF 25, 43, 51, 80, 85, 115쪽

#### 실습과 확인 기준

<a id="lab-image-text"></a>

##### 이미지와 설명의 짝 찾기

1. 행은 자전거와 기차 이미지, 열은 ‘자전거’와 ‘기차’ 설명이다. 가상 유사도 행렬 `[[0.9, 0.2], [0.4, 0.8]]`에서 행별 최댓값과 열별 최댓값을 찾아 정답 쌍과 대조한다.
2. 첫 설명을 ‘탈것’으로 바꿔 첫 열이 `[0.7, 0.85]`가 됐다고 가정한다. 원래 일대일 정답표를 쓰면 두 방향 모두 정답이 2건 중 1건이다. 실제로 ‘탈것’은 두 이미지에 모두 맞는다는 점을 반영해 정답표를 다시 작성한다.

**남길 결과** 양방향 검색 결과와 모호한 설명을 반영한 정답표

<details>
<summary>심화 실습과 제출 기준</summary>

시각과 언어가 함께 필요한 작은 과업을 정의하고 평가 사례를 구성한다.

**제출물**: 입력 및 출력 명세, 평가 사례와 한계 설명

**확인 기준**

- 어느 모달리티의 정보가 필요한지 명시한다.
- 모델 결과와 도메인 판단의 책임을 구분한다.

</details>

**이해 확인**

- 이미지와 언어가 서로 모순되면 어떻게 평가할 것인가?
- 의료 영상을 사용했다는 사실만으로 임상 역량이 확인되는가?

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Model Engineer](../pathways/model-engineer.md)<br>선택 심화 | 연결한 원문 범위의 원리와 실험 선택 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CME 296 2026 봄](../courses/README.md#offering-stanford-cme296-2026-spring)<br>[Vision Models](TECHNOLOGY_CATALOG.md#tech-vision-models)<br>원 강의: L2 원리 설명, 필수 | [Spring 2026 Lecture 4, PDF 55, 66, 72, 79, 104, 116쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf)<br>[Spring 2026 Lecture 5, PDF 25, 43, 51, 80, 85, 115쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture5.pdf) |
| [CME 296 2026 봄](../courses/README.md#offering-stanford-cme296-2026-spring)<br>[Multimodal Models](TECHNOLOGY_CATALOG.md#tech-multimodal-models)<br>원 강의: L2 원리 설명, 필수 | [Spring 2026 Lecture 4, PDF 55, 66, 72, 79, 104, 116쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf)<br>[Spring 2026 Lecture 5, PDF 25, 43, 51, 80, 85, 115쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture5.pdf) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t2-4) / [이 분야의 학습 흐름](../tracks/T2-models-training.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-area-t3"></a>

## T3 AI Systems & Inference

<a id="content-gpu-kernels"></a>

### GPU 계산, 커널과 성능 측정

실행 병목을 측정하고 GPU 커널의 정확성과 성능을 함께 확인한다.

- [계산 시간과 메모리 전송 시간 비교](#lab-roofline) / [CS349E 2026 가을 지정 읽기, How to Scale Your Model, Part 1의 Where Does the Time Go?와 Question 1](https://jax-ml.github.io/scaling-book/roofline/)
- [Attention을 나눠 계산하고 기준값과 대조하기](#lab-attention-tiles) / [CME295 2026 가을 Lecture 5, PDF 17쪽과 48쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture5.pdf#page=17)

**학습 목표**

- 연산과 메모리, 통신의 병목을 구분한다.
- 커널 변경의 정확성과 성능을 대조한다.

**다루는 기술**: [GPU & Parallel Computing](TECHNOLOGY_CATALOG.md#tech-gpu-computing), [GPU Kernels](TECHNOLOGY_CATALOG.md#tech-gpu-kernels), [Triton Programming](TECHNOLOGY_CATALOG.md#tech-triton), [Performance Profiling & Benchmarking](TECHNOLOGY_CATALOG.md#tech-profiling)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [GPU & Parallel Computing](TECHNOLOGY_CATALOG.md#tech-gpu-computing) | [Programming & Python](TECHNOLOGY_CATALOG.md#tech-programming) (L2 원리 설명) |
| [Performance Profiling & Benchmarking](TECHNOLOGY_CATALOG.md#tech-profiling) | [Programming & Python](TECHNOLOGY_CATALOG.md#tech-programming) (L2 원리 설명) |

#### 핵심 설명

**실행 비용**

연산량만으로 실제 실행 시간을 설명할 수는 없다. 메모리 접근과 데이터 이동, 실행 조건을 함께 측정한다.

**커널 구현**

Triton 등의 커널 구현은 장치에서 수행할 계산과 자료 배치를 다룬다. 기준 구현과 수치 오차를 먼저 확인한 뒤 성능을 비교한다.

**프로파일링**

입력 크기와 장치, 정밀도와 반복 조건을 고정한다. 특정 입력에서 빠른 결과를 모든 실행 환경의 개선으로 확대하지 않는다.

#### Stanford 강의에서 배우는 내용

**[CS 336 2026 봄](../courses/README.md#offering-stanford-cs336-2026-spring)**

- **공식 과제**: profiling harness, activation checkpointing, Triton attention, DDP와 optimizer/full sharding 구현을 요구한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Performance Profiling & Benchmarking](TECHNOLOGY_CATALOG.md#tech-profiling) / 원 강의 참여 조건: 필수 / [원문 자료](https://github.com/stanford-cs336/assignment2-systems/blob/ca8bc81a59b70516f7ebb2da4808daade877c736/cs336_assignment2_systems.pdf) / PDF 1, 2쪽

**[CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)**

- **강의자료**: FlashAttention의 IO와 tiling, ZeRO와 모델 병렬화, KV cache 및 speculative decoding의 원리와 구조를 설명한다.

  자료 수준 L2 원리 설명 / 원 강의 주제 [GPU Kernels](TECHNOLOGY_CATALOG.md#tech-gpu-kernels) / 원 강의 참여 조건: 필수 / [원문 자료](https://cme295.stanford.edu/slides/fall26-cme295-lecture5.pdf) / PDF 17, 48, 58, 72, 77, 104, 105, 139, 140쪽

#### 실습과 확인 기준

<a id="lab-roofline"></a>

##### 계산 시간과 메모리 전송 시간 비교

1. 가상 GPU의 최대 처리량은 100 GFLOP/s, 대역폭은 20 GB/s다. 연산 2 GFLOP에 메모리 전송 0.8 GB가 필요하면 계산에는 최소 20 ms, 전송에는 최소 40 ms가 걸린다. 두 작업이 완전히 겹칠 때 실행 시간의 하한을 적는다.
2. 같은 연산에서 전송량만 0.2 GB로 줄인다. 전송 하한은 10 ms, 전체 하한은 20 ms다. 두 경우의 산술 집약도(연산량/전송량)를 장치의 경계값 5 FLOP/byte와 비교한다. 이 표의 시간은 이론값이다.

**남길 결과** 두 조건의 계산 시간, 전송 시간, 산술 집약도와 병목

<a id="lab-attention-tiles"></a>

##### Attention을 나눠 계산하고 기준값과 대조하기

1. query 한 개에서 세 attention 점수가 모두 0이고 value는 `[2, 4, 10]`이다. 가중치가 같으므로 전체 결과는 `16/3`이다.
2. 타일을 `[2, 4]`와 `[10]`으로 나눠 각 타일의 가중합 분자와 분모를 적는다. `(6+10)/(2+1)`은 기준값을 복원하지만 두 타일 평균을 같은 비중으로 더해 평균 내면 6.5가 된다.
3. 길이 1,024인 시퀀스에서 한 head의 점수 전체를 FP32로 저장하면 `1,024² × 4`바이트, 즉 4 MiB다. 이 값은 중간 행렬 한 개의 크기다. 실측 성능을 비교하려면 GPU와 Triton 환경이 필요하다.

**남길 결과** 전체 계산과 타일 계산의 대조표, 중간 행렬의 바이트 수

<details>
<summary>심화 실습과 제출 기준</summary>

작은 연산의 기준 구현과 커널을 비교하고 입력 크기에 따른 병목을 분석한다.

**제출물**: 정확성 검사와 성능 측정 기록

**확인 기준**

- 장치와 입력, 정밀도 및 측정 조건을 기록한다.
- 수치 오차를 확인한 뒤 시간과 메모리 사용을 비교한다.

</details>

**이해 확인**

- 연산량이 같은 두 구현의 실행 시간이 다른 이유는 무엇인가?
- 성능 개선이 특정 입력에만 나타나는지 어떻게 확인하는가?

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [AI Platform Engineer](../pathways/platform-engineer.md)<br>병목에 따른 선택 심화 / 선택 심화 | 실측한 병목 또는 훈련 인프라 과업에 맞춰 선택 |
| [Model Engineer](../pathways/model-engineer.md)<br>실행과 확장 / 함께 살펴보기 | 훈련 병목과 분산 실행 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CS 336 2026 봄](../courses/README.md#offering-stanford-cs336-2026-spring)<br>[Performance Profiling & Benchmarking](TECHNOLOGY_CATALOG.md#tech-profiling)<br>원 강의: L3 구현 요구, 필수 | [Assignment 2 v26.1.3, overview / profiling, PDF 1, 2쪽](https://github.com/stanford-cs336/assignment2-systems/blob/ca8bc81a59b70516f7ebb2da4808daade877c736/cs336_assignment2_systems.pdf) |
| [CS 336 2026 봄](../courses/README.md#offering-stanford-cs336-2026-spring)<br>[Triton Programming](TECHNOLOGY_CATALOG.md#tech-triton)<br>원 강의: L3 구현 요구, 필수 | [Assignment 2 v26.1.3, overview / profiling, PDF 1, 2쪽](https://github.com/stanford-cs336/assignment2-systems/blob/ca8bc81a59b70516f7ebb2da4808daade877c736/cs336_assignment2_systems.pdf) |
| [CS 336 2026 봄](../courses/README.md#offering-stanford-cs336-2026-spring)<br>[GPU Kernels](TECHNOLOGY_CATALOG.md#tech-gpu-kernels)<br>원 강의: L3 구현 요구, 필수 | [Assignment 2 v26.1.3, overview / profiling, PDF 1, 2쪽](https://github.com/stanford-cs336/assignment2-systems/blob/ca8bc81a59b70516f7ebb2da4808daade877c736/cs336_assignment2_systems.pdf) |
| [CS 349E 2026 가을](../courses/README.md#offering-stanford-cs349e-2026-autumn)<br>[GPU Kernels](TECHNOLOGY_CATALOG.md#tech-gpu-kernels)<br>원 강의: L1 소개, 필수 | [Lectures 3–15](https://cs349e.github.io/) |
| [CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)<br>[GPU Kernels](TECHNOLOGY_CATALOG.md#tech-gpu-kernels)<br>원 강의: L2 원리 설명, 필수 | [Fall 2026 Lecture 5, PDF 17, 48, 58, 72, 77, 104, 105, 139, 140쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture5.pdf) |
| [CS 349E 2026 가을](../courses/README.md#offering-stanford-cs349e-2026-autumn)<br>[GPU & Parallel Computing](TECHNOLOGY_CATALOG.md#tech-gpu-computing)<br>원 강의: L2 원리 설명, 필수 | [Lectures 3–15](https://cs349e.github.io/) (이 자료는 L1 소개)<br>[Arithmetic intensity / matmul worked problems](https://jax-ml.github.io/scaling-book/roofline/) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t3-3) / [이 분야의 학습 흐름](../tracks/T3-systems-inference.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-distributed-training"></a>

### 분산 훈련과 체크포인트

여러 장치의 계산과 상태를 조율하고 중단 뒤 복구를 확인한다.

[두 작업자의 기울기를 합치고 훈련 재개하기](#lab-resume) / [CS336 2026 봄 A2 PDF 33쪽 naive_ddp, 37쪽 optimizer_state_sharding](https://github.com/stanford-cs336/assignment2-systems/blob/ca8bc81a59b70516f7ebb2da4808daade877c736/cs336_assignment2_systems.pdf)

**학습 목표**

- 모델과 최적화 상태, 계산의 분산을 설명한다.
- 활성값 재계산과 훈련 상태 복구를 구분한다.

**다루는 기술**: [Distributed Training Systems](TECHNOLOGY_CATALOG.md#tech-distributed-training), [Training Checkpointing & Recovery](TECHNOLOGY_CATALOG.md#tech-training-checkpointing)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [Distributed Training Systems](TECHNOLOGY_CATALOG.md#tech-distributed-training) | [GPU & Parallel Computing](TECHNOLOGY_CATALOG.md#tech-gpu-computing) (L2 원리 설명), [Distributed Systems](TECHNOLOGY_CATALOG.md#tech-distributed-systems) (L2 원리 설명), [Deep Learning Practice](TECHNOLOGY_CATALOG.md#tech-deep-learning) (L2 원리 설명) |
| [Training Checkpointing & Recovery](TECHNOLOGY_CATALOG.md#tech-training-checkpointing) | [Deep Learning Practice](TECHNOLOGY_CATALOG.md#tech-deep-learning) (L2 원리 설명), [State, Storage & Transactions](TECHNOLOGY_CATALOG.md#tech-state-storage) (L2 원리 설명) |

#### 핵심 설명

**분산 상태**

여러 장치가 맡는 파라미터와 계산, 통신의 범위를 정한다. 동기화와 수치 결과, 처리량을 함께 검토한다.

**체크포인트의 구분**

활성값 재계산으로 메모리를 줄이는 방법과 훈련 재개를 위한 상태 저장은 목적이 다르다. 이름이 비슷해도 무엇을 저장하고 복원하는지 확인한다.

**복구 검사**

중단 시점과 복구 조건을 고정하고 재개한 실험을 비교한다. 정상 실행의 성능 측정만으로 복구 동작을 확인했다고 판단하지 않는다.

#### Stanford 강의에서 배우는 내용

**[CS 336 2026 봄](../courses/README.md#offering-stanford-cs336-2026-spring)**

- **공식 과제**: profiling harness, activation checkpointing, Triton attention, DDP와 optimizer/full sharding 구현을 요구한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Training Checkpointing & Recovery](TECHNOLOGY_CATALOG.md#tech-training-checkpointing) / 원 강의 참여 조건: 필수 / [원문 자료](https://github.com/stanford-cs336/assignment2-systems/blob/ca8bc81a59b70516f7ebb2da4808daade877c736/cs336_assignment2_systems.pdf) / PDF 1, 2쪽

**[CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)**

- **강의자료**: FlashAttention의 IO와 tiling, ZeRO와 모델 병렬화, KV cache 및 speculative decoding의 원리와 구조를 설명한다.

  자료 수준 L2 원리 설명 / 원 강의 주제 [Distributed Training Systems](TECHNOLOGY_CATALOG.md#tech-distributed-training) / 원 강의 참여 조건: 필수 / [원문 자료](https://cme295.stanford.edu/slides/fall26-cme295-lecture5.pdf) / PDF 17, 48, 58, 72, 77, 104, 105, 139, 140쪽

#### 실습과 확인 기준

<a id="lab-resume"></a>

##### 두 작업자의 기울기를 합치고 훈련 재개하기

1. 같은 수의 샘플을 처리한 두 작업자의 평균 기울기가 1과 3이면 전체 평균은 2다. 직전 상태는 가중치 `w=10`, 모멘텀 `v=2`다.
2. 갱신식 `v새=0.5×v+평균 기울기`, `w새=w−0.1×v새`를 적용하면 다음 가중치는 9.7이다. 체크포인트에서 가중치만 읽고 v를 0으로 시작하면 9.8이 된다.
3. 중단 없이 실행한 경우와 같은 결과를 얻도록 복원할 항목을 정리한다. 다음 배치 위치, 훈련 스텝, 난수를 쓰는 경우 그 상태까지 표시한다. 이 예제는 집계와 복구를 모의하며 통신 시간을 측정하지 않는다.

**남길 결과** 작업자별 기울기와 복구 전후 한 스텝의 상태표

<details>
<summary>심화 실습과 제출 기준</summary>

작은 분산 또는 모의 훈련에서 중단과 복구 조건을 정의하고 상태의 일관성을 검사한다.

**제출물**: 분산 실행 명세와 복구 검사 기록

**확인 기준**

- 복원해야 할 모델 및 최적화 상태를 명시한다.
- 중단 전후의 결과와 재현 한계를 보고한다.

</details>

**이해 확인**

- 활성값 재계산과 재시작용 체크포인트는 무엇이 다른가?
- 어떤 상태가 빠지면 훈련을 같은 조건으로 재개하기 어려운가?

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [AI Platform Engineer](../pathways/platform-engineer.md)<br>병목에 따른 선택 심화 / 선택 심화 | 실측한 병목 또는 훈련 인프라 과업에 맞춰 선택 |
| [Model Engineer](../pathways/model-engineer.md)<br>실행과 확장 / 함께 살펴보기 | 훈련 병목과 분산 실행 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CS 336 2026 봄](../courses/README.md#offering-stanford-cs336-2026-spring)<br>[Training Checkpointing & Recovery](TECHNOLOGY_CATALOG.md#tech-training-checkpointing)<br>원 강의: L3 구현 요구, 필수 | [Assignment 2 v26.1.3, overview / profiling, PDF 1, 2쪽](https://github.com/stanford-cs336/assignment2-systems/blob/ca8bc81a59b70516f7ebb2da4808daade877c736/cs336_assignment2_systems.pdf) |
| [CS 336 2026 봄](../courses/README.md#offering-stanford-cs336-2026-spring)<br>[Distributed Training Systems](TECHNOLOGY_CATALOG.md#tech-distributed-training)<br>원 강의: L3 구현 요구, 필수 | [Assignment 2 v26.1.3, overview / profiling, PDF 1, 2쪽](https://github.com/stanford-cs336/assignment2-systems/blob/ca8bc81a59b70516f7ebb2da4808daade877c736/cs336_assignment2_systems.pdf) |
| [CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)<br>[Distributed Training Systems](TECHNOLOGY_CATALOG.md#tech-distributed-training)<br>원 강의: L2 원리 설명, 필수 | [Fall 2026 Lecture 5, PDF 17, 48, 58, 72, 77, 104, 105, 139, 140쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture5.pdf) |
| [CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)<br>[Training Checkpointing & Recovery](TECHNOLOGY_CATALOG.md#tech-training-checkpointing)<br>원 강의: L2 원리 설명, 필수 | [Fall 2026 Lecture 5, PDF 17, 48, 58, 72, 77, 104, 105, 139, 140쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture5.pdf) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t3-1) / [이 분야의 학습 흐름](../tracks/T3-systems-inference.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-serving-cache"></a>

### 모델 서빙, Prefill/Decode와 KV Cache

모델 요청의 처리 경로와 생성 단계, 캐시 및 분산 실행의 선택을 살펴본다.

[응답 기록에서 지연과 KV Cache 크기 구하기](#lab-ttft-kv) / [CME295 2026 가을 Lecture 5, PDF 104~105쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture5.pdf#page=104)

**학습 목표**

- 첫 응답과 이후 생성의 실행 특성을 구분한다.
- 캐시와 요청 처리 전략의 효과를 평가한다.

**다루는 기술**: [Model Serving](TECHNOLOGY_CATALOG.md#tech-model-serving), [Distributed Inference](TECHNOLOGY_CATALOG.md#tech-distributed-inference), [Prefill, Decode & Disaggregation](TECHNOLOGY_CATALOG.md#tech-prefill-decode), [KV Cache Management](TECHNOLOGY_CATALOG.md#tech-kv-cache)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [Model Serving](TECHNOLOGY_CATALOG.md#tech-model-serving) | [Software Architecture & Design](TECHNOLOGY_CATALOG.md#tech-architecture) (L2 원리 설명), [LLM Fundamentals](TECHNOLOGY_CATALOG.md#tech-llm-fundamentals) (L2 원리 설명) |
| [Distributed Inference](TECHNOLOGY_CATALOG.md#tech-distributed-inference) | [Distributed Systems](TECHNOLOGY_CATALOG.md#tech-distributed-systems) (L2 원리 설명) |
| [Prefill, Decode & Disaggregation](TECHNOLOGY_CATALOG.md#tech-prefill-decode) | [Transformers & Attention](TECHNOLOGY_CATALOG.md#tech-transformers) (L2 원리 설명) |
| [KV Cache Management](TECHNOLOGY_CATALOG.md#tech-kv-cache) | [Transformers & Attention](TECHNOLOGY_CATALOG.md#tech-transformers) (L2 원리 설명), [State, Storage & Transactions](TECHNOLOGY_CATALOG.md#tech-state-storage) (L2 원리 설명) |

#### 핵심 설명

**요청과 실행**

서빙은 모델 연산뿐 아니라 대기열과 배치, 취소와 자원 관리를 포함한다. 개별 요청의 지연과 전체 처리량을 구분해 측정한다.

**Prefill과 Decode**

입력을 처리하는 계산과 토큰을 이어서 생성하는 계산은 실행 특성이 다르다. 분리 배치의 효과는 전송 비용과 부하 조건을 포함해 검토한다.

**캐시와 분산**

KV Cache는 이전 토큰의 계산 상태를 재사용한다. 메모리 사용과 동시 요청, 장치 간 배치를 함께 다루며 캐시 적중만으로 전체 성능을 판단하지 않는다.

#### Stanford 강의에서 배우는 내용

**[CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)**

- **강의자료**: FlashAttention의 IO와 tiling, ZeRO와 모델 병렬화, KV cache 및 speculative decoding의 원리와 구조를 설명한다.

  자료 수준 L2 원리 설명 / 원 강의 주제 [KV Cache Management](TECHNOLOGY_CATALOG.md#tech-kv-cache) / 원 강의 참여 조건: 필수 / [원문 자료](https://cme295.stanford.edu/slides/fall26-cme295-lecture5.pdf) / PDF 17, 48, 58, 72, 77, 104, 105, 139, 140쪽

**[CS 349E 2026 가을](../courses/README.md#offering-stanford-cs349e-2026-autumn)**

- **지정 읽기**: 지정 읽기에서 prefill/decode, 분산 추론과 KV sharding, batch/prefix cache 및 speculative sampling의 원리와 계산을 살펴본다.

  자료 수준 L2 원리 설명 / 원 강의 주제 [Distributed Inference](TECHNOLOGY_CATALOG.md#tech-distributed-inference) / 원 강의 참여 조건: 필수 / [원문 자료](https://jax-ml.github.io/scaling-book/inference/)

- **지정 읽기**: 지정 읽기에서 sharded matrix와 collective 통신, tensor parallelism의 비용을 살펴본다.

  자료 수준 L2 원리 설명 / 원 강의 주제 [Distributed Inference](TECHNOLOGY_CATALOG.md#tech-distributed-inference) / 원 강의 참여 조건: 필수 / [원문 자료](https://jax-ml.github.io/scaling-book/sharding/)

- **강의계획**: 분산 serving과 양자화, prefill/decode, KV cache, kernel 및 compiler가 주차별 주제로 배정돼 있다. 공개된 주제 목록과 실제 구현 과제는 구분해서 읽는다.

  자료 수준 L1 소개 / 원 강의 주제 [Distributed Inference](TECHNOLOGY_CATALOG.md#tech-distributed-inference) (종합 L2 원리 설명) / 원 강의 참여 조건: 필수 / [원문 자료](https://cs349e.github.io/)

#### 실습과 확인 기준

<a id="lab-ttft-kv"></a>

##### 응답 기록에서 지연과 KV Cache 크기 구하기

1. 요청 도착은 0 ms, 출력 토큰 세 개의 도착은 40, 60, 80 ms다. 첫 토큰 지연(TTFT)은 40 ms, 이후 토큰 간격의 평균은 20 ms다. 요청 전체를 기준으로 낸 출력 처리량은 `3/0.08 = 37.5`토큰/s다.
2. 별도의 캐시 예에서 한 요청은 2개 층, 층마다 KV head 2개와 head 차원 4를 쓴다. K와 V를 각각 원소당 2바이트로 저장한다. 토큰 하나의 캐시는 `2 × 2 × 4 × 2(K와 V) × 2바이트 = 64바이트`다.
3. 이미 캐시에 기록한 토큰 수가 8개에서 12개가 되면 필요한 공간은 512바이트에서 768바이트가 된다. 패딩과 블록 단편화, 메타데이터는 제외한 값이다.

**남길 결과** 시간 기준을 적은 요청 기록과 처리 토큰 수별 KV Cache 용량

<details>
<summary>심화 실습과 제출 기준</summary>

모의 요청 집합으로 첫 응답 지연과 생성 처리량, 캐시 메모리의 비교 계획을 만든다.

**제출물**: 서빙 경로와 부하 측정 계획

**확인 기준**

- 지연과 처리량, 메모리의 단위와 측정 조건을 구분한다.
- 부하와 요청 길이를 바꾸는 비교를 포함한다.

</details>

**이해 확인**

- 첫 응답 지연과 전체 완료 시간은 어떻게 다른가?
- 캐시를 늘릴 때 동시 처리 용량에는 어떤 변화가 생길 수 있는가?

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [AI Platform Engineer](../pathways/platform-engineer.md)<br>기본 서비스와 부하 측정 / 핵심 학습 | 고정 요청으로 측정할 지연, 처리량과 캐시 조건 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CS 349E 2026 가을](../courses/README.md#offering-stanford-cs349e-2026-autumn)<br>[Distributed Inference](TECHNOLOGY_CATALOG.md#tech-distributed-inference)<br>원 강의: L2 원리 설명, 필수 | [Lectures 3–15](https://cs349e.github.io/) (이 자료는 L1 소개)<br>[Prefill / Generation / Sharding KV cache / Inference engine / Appendix D](https://jax-ml.github.io/scaling-book/inference/)<br>[Sharded matmul cases / tensor-parallel worked problems](https://jax-ml.github.io/scaling-book/sharding/) |
| [CS 349E 2026 가을](../courses/README.md#offering-stanford-cs349e-2026-autumn)<br>[Prefill, Decode & Disaggregation](TECHNOLOGY_CATALOG.md#tech-prefill-decode)<br>원 강의: L2 원리 설명, 필수 | [Lectures 3–15](https://cs349e.github.io/) (이 자료는 L1 소개)<br>[Prefill / Generation / Sharding KV cache / Inference engine / Appendix D](https://jax-ml.github.io/scaling-book/inference/)<br>[Sharded matmul cases / tensor-parallel worked problems](https://jax-ml.github.io/scaling-book/sharding/) |
| [CS 349E 2026 가을](../courses/README.md#offering-stanford-cs349e-2026-autumn)<br>[KV Cache Management](TECHNOLOGY_CATALOG.md#tech-kv-cache)<br>원 강의: L2 원리 설명, 필수 | [Lectures 3–15](https://cs349e.github.io/) (이 자료는 L1 소개)<br>[Prefill / Generation / Sharding KV cache / Inference engine / Appendix D](https://jax-ml.github.io/scaling-book/inference/)<br>[Sharded matmul cases / tensor-parallel worked problems](https://jax-ml.github.io/scaling-book/sharding/) |
| [CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)<br>[KV Cache Management](TECHNOLOGY_CATALOG.md#tech-kv-cache)<br>원 강의: L2 원리 설명, 필수 | [Fall 2026 Lecture 5, PDF 17, 48, 58, 72, 77, 104, 105, 139, 140쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture5.pdf) |
| [CS 349E 2026 가을](../courses/README.md#offering-stanford-cs349e-2026-autumn)<br>[Model Serving](TECHNOLOGY_CATALOG.md#tech-model-serving)<br>원 강의: L2 원리 설명, 필수 | [Lectures 3–15](https://cs349e.github.io/) (이 자료는 L1 소개)<br>[Prefill / Generation / Sharding KV cache / Inference engine / Appendix D](https://jax-ml.github.io/scaling-book/inference/)<br>[Sharded matmul cases / tensor-parallel worked problems](https://jax-ml.github.io/scaling-book/sharding/) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t3-2) / [이 분야의 학습 흐름](../tracks/T3-systems-inference.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-speculative-decoding"></a>

### Speculative Decoding의 후보와 검증

후보 생성과 목표 모델의 검증을 나눠 생성 속도의 변화를 검토한다.

[후보 접두사와 검증 비용 비교](#lab-draft-verify) / [CME295 2026 가을 Lecture 5, PDF 139~147쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture5.pdf#page=139)

**학습 목표**

- 후보 생성과 검증의 역할을 설명한다.
- 후보 수락과 실제 성능의 관계를 평가한다.

**다루는 기술**: [Speculative Decoding](TECHNOLOGY_CATALOG.md#tech-speculative-decoding)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [Speculative Decoding](TECHNOLOGY_CATALOG.md#tech-speculative-decoding) | [LLM Fundamentals](TECHNOLOGY_CATALOG.md#tech-llm-fundamentals) (L2 원리 설명), [Probability](TECHNOLOGY_CATALOG.md#tech-probability) (L2 원리 설명) |

#### 핵심 설명

**두 역할**

가벼운 방식으로 후보를 만들고 목표 모델이 이를 검증하는 구조를 다룬다. 후보 생성이 빠른 것과 전체 요청이 빨라지는 것은 같은 측정이 아니다.

**비용과 수락**

후보의 수락과 검증 비용, 요청 길이와 배치 조건을 함께 본다. 수락이 낮으면 추가 연산의 이득이 줄어들 수 있다.

**평가 조건**

속도와 출력 조건을 함께 확인한다. 후보 생성과 검증에 든 시간을 나누어 기록하고 같은 요청 조건에서 전체 지연을 비교한다.

#### Stanford 강의에서 배우는 내용

**[CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)**

- **강의자료**: FlashAttention의 IO와 tiling, ZeRO와 모델 병렬화, KV cache 및 speculative decoding의 원리와 구조를 설명한다.

  자료 수준 L2 원리 설명 / 원 강의 주제 [Speculative Decoding](TECHNOLOGY_CATALOG.md#tech-speculative-decoding) / 원 강의 참여 조건: 필수 / [원문 자료](https://cme295.stanford.edu/slides/fall26-cme295-lecture5.pdf) / PDF 17, 48, 58, 72, 77, 104, 105, 139, 140쪽

**[CS 349E 2026 가을](../courses/README.md#offering-stanford-cs349e-2026-autumn)**

- **지정 읽기**: 지정 읽기에서 prefill/decode, 분산 추론과 KV sharding, batch/prefix cache 및 speculative sampling의 원리와 계산을 살펴본다.

  자료 수준 L2 원리 설명 / 원 강의 주제 [Speculative Decoding](TECHNOLOGY_CATALOG.md#tech-speculative-decoding) / 원 강의 참여 조건: 필수 / [원문 자료](https://jax-ml.github.io/scaling-book/inference/)

- **지정 읽기**: 지정 읽기에서 sharded matrix와 collective 통신, tensor parallelism의 비용을 살펴본다.

  자료 수준 L2 원리 설명 / 원 강의 주제 [Speculative Decoding](TECHNOLOGY_CATALOG.md#tech-speculative-decoding) / 원 강의 참여 조건: 필수 / [원문 자료](https://jax-ml.github.io/scaling-book/sharding/)

- **강의계획**: 분산 serving과 양자화, prefill/decode, KV cache, kernel 및 compiler가 주차별 주제로 배정돼 있다. 공개된 주제 목록과 실제 구현 과제는 구분해서 읽는다.

  자료 수준 L1 소개 / 원 강의 주제 [Speculative Decoding](TECHNOLOGY_CATALOG.md#tech-speculative-decoding) (종합 L2 원리 설명) / 원 강의 참여 조건: 필수 / [원문 자료](https://cs349e.github.io/)

#### 실습과 확인 기준

<a id="lab-draft-verify"></a>

##### 후보 접두사와 검증 비용 비교

1. Greedy 예에서 draft가 제안한 순서는 ‘가, 나, 다’다. 같은 첫 문맥에서 target은 ‘가’를, ‘가’ 뒤에서는 ‘라’를 고른다. 이번 검증에서 확정되는 출력은 ‘가, 라’다.
2. 가상 시간은 draft 후보 세 개에 총 3 ms, target의 일괄 검증에 5 ms, target 단독 생성에 토큰당 5 ms다. 두 토큰을 확정한 경우 총 8 ms와 10 ms를 비교한다.
3. 첫 후보부터 어긋나 보정 토큰 한 개만 확정했다면 같은 8 ms가 든다. target 단독의 5 ms와 비교하고 어느 조건에서 제안 비용을 회수할 수 있는지 설명한다.

**남길 결과** 두 수락 시나리오의 확정 토큰, 총시간과 토큰당 시간

<details>
<summary>심화 실습과 제출 기준</summary>

후보 생성과 검증 비용을 나눈 가상 실행 기록으로 속도 비교를 설계한다.

**제출물**: 비용 분해와 비교 시나리오

**확인 기준**

- 후보와 검증의 시간을 구분한다.
- 요청 특성과 수락 조건이 다른 사례를 비교한다.

</details>

**이해 확인**

- 후보 생성이 빨라도 전체 실행이 느려질 수 있는가?
- 공정한 속도 비교를 위해 어떤 조건을 고정해야 하는가?

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [AI Platform Engineer](../pathways/platform-engineer.md)<br>병목에 따른 선택 심화 / 선택 심화 | 실측한 병목 또는 훈련 인프라 과업에 맞춰 선택 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CS 349E 2026 가을](../courses/README.md#offering-stanford-cs349e-2026-autumn)<br>[Speculative Decoding](TECHNOLOGY_CATALOG.md#tech-speculative-decoding)<br>원 강의: L2 원리 설명, 필수 | [Lectures 3–15](https://cs349e.github.io/) (이 자료는 L1 소개)<br>[Prefill / Generation / Sharding KV cache / Inference engine / Appendix D](https://jax-ml.github.io/scaling-book/inference/)<br>[Sharded matmul cases / tensor-parallel worked problems](https://jax-ml.github.io/scaling-book/sharding/) |
| [CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)<br>[Speculative Decoding](TECHNOLOGY_CATALOG.md#tech-speculative-decoding)<br>원 강의: L2 원리 설명, 필수 | [Fall 2026 Lecture 5, PDF 17, 48, 58, 72, 77, 104, 105, 139, 140쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture5.pdf) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t3-2) / [이 분야의 학습 흐름](../tracks/T3-systems-inference.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-quantization-compilers"></a>

### 양자화와 컴파일러

양자화와 컴파일러가 다루는 문제를 구분하고 추가로 확인할 자료를 정한다.

[양자화 오차와 그래프 최적화 따로 확인하기](#lab-quantize-compile) / [CS349E 2026 가을 지정 읽기, Part 1, Question 2의 int8 가중치와 bf16 연산](https://jax-ml.github.io/scaling-book/roofline/), [CS336 2026 봄 A2, PDF 16~17쪽 torch_compile](https://github.com/stanford-cs336/assignment2-systems/blob/ca8bc81a59b70516f7ebb2da4808daade877c736/cs336_assignment2_systems.pdf)

현재는 주제 개요와 참고 자료를 제공한다. 아래 연습에서는 구현에 앞서 비교할 조건을 정리한다.

**학습 목표**

- 수치 표현의 변경과 실행 코드 변환의 목적을 구분한다.
- 현재 확보한 소개 근거와 필요한 설명 자료를 구분한다.

**다루는 기술**: [Quantization](TECHNOLOGY_CATALOG.md#tech-quantization), [AI Compilers](TECHNOLOGY_CATALOG.md#tech-ai-compilers)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [Quantization](TECHNOLOGY_CATALOG.md#tech-quantization) | [Linear Algebra](TECHNOLOGY_CATALOG.md#tech-linear-algebra) (L2 원리 설명) |

#### 핵심 설명

**서로 다른 역할**

양자화는 모델과 연산의 수치 표현을 낮은 정밀도로 바꾸는 기술이다. 컴파일러는 계산 그래프를 실행 코드로 변환하고 최적화하는 역할을 다룬다.

**비교할 항목**

수치 표현과 실행 방식이 바뀌었을 때 오차와 품질, 메모리 사용량과 지연을 함께 비교한다.

**실험 조건**

모델 형식과 장치, 실행 엔진을 고정한다. 기준 실행과 바꾼 실행의 설정을 기록하고 같은 입력에서 결과를 비교한다.

#### Stanford 강의에서 배우는 내용

**[CS 349E 2026 가을](../courses/README.md#offering-stanford-cs349e-2026-autumn)**

- **강의계획**: 분산 serving과 양자화, prefill/decode, KV cache, kernel 및 compiler가 주차별 주제로 배정돼 있다. 공개된 주제 목록과 실제 구현 과제는 구분해서 읽는다.

  자료 수준 L1 소개 / 원 강의 주제 [Quantization](TECHNOLOGY_CATALOG.md#tech-quantization) / 원 강의 참여 조건: 필수 / [원문 자료](https://cs349e.github.io/)

#### 실습과 확인 기준

<a id="lab-quantize-compile"></a>

##### 양자화 오차와 그래프 최적화 따로 확인하기

1. 가중치 `[0.2, −0.6, 0.9]`에 scale 0.25를 쓴다. 각 가중치를 scale로 나누어 가장 가까운 정수로 반올림한 뒤 다시 scale을 곱한다. 정수는 `[1, −2, 4]`, 복원값은 `[0.25, −0.5, 1]`이고 최대 절대 오차는 0.1이다.
2. 원래 FP32 가중치 세 개의 저장 공간과 int8 값 세 개만의 저장 공간은 각각 12바이트와 3바이트다. scale과 메타데이터를 포함할 경우 따로 더해야 한다.
3. 별도 예에서 `u=2x+1` 뒤에 `max(0,u)`를 적용한 결과와 두 연산을 한 식으로 계산한 결과를 비교한다. 입력 `[−1, 0, 1]`의 출력은 모두 `[0, 1, 3]`이다. 장치에서 비교할 때는 첫 컴파일 시간과 워밍업 뒤의 실행 시간을 따로 잰다.

**남길 결과** 정수와 복원값의 오차표, 두 실행 방식의 출력 검산

<details>
<summary>심화 실습과 제출 기준</summary>

양자화 또는 컴파일 최적화의 비교 실험에 필요한 조건과 측정 항목을 명세한다.

**제출물**: 추가 reading 목록과 비교 실험 명세

**확인 기준**

- 수치 오차와 실행 효율의 측정을 구분한다.
- 소개 자료만으로 구현을 배웠다고 판단하지 않는다.

</details>

**이해 확인**

- 정밀도를 낮춘 결과는 어떤 과업에서 다시 평가해야 하는가?
- 실행 최적화의 이득을 다른 장치에도 적용하려면 무엇을 확인해야 하는가?

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [AI Platform Engineer](../pathways/platform-engineer.md)<br>병목에 따른 선택 심화 / 선택 심화 | 실측한 병목 또는 훈련 인프라 과업에 맞춰 선택 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CS 349E 2026 가을](../courses/README.md#offering-stanford-cs349e-2026-autumn)<br>[Quantization](TECHNOLOGY_CATALOG.md#tech-quantization)<br>원 강의: L1 소개, 필수 | [Lectures 3–15](https://cs349e.github.io/) |
| [CS 349E 2026 가을](../courses/README.md#offering-stanford-cs349e-2026-autumn)<br>[AI Compilers](TECHNOLOGY_CATALOG.md#tech-ai-compilers)<br>원 강의: L1 소개, 필수 | [Lectures 3–15](https://cs349e.github.io/) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t3-3) / [이 분야의 학습 흐름](../tracks/T3-systems-inference.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-area-t4"></a>

## T4 Applications & Agents

<a id="content-api-context"></a>

### 모델 API, 문맥과 구조화 출력

모델 호출의 입출력 계약과 문맥 구성을 설계하고 실패 응답을 처리한다.

**학습 목표**

- 모델 호출과 응답 검사의 계약을 구성한다.
- 문맥의 선택과 출력 스키마를 분리해 검사한다.

**다루는 기술**: [LLM API Integration](TECHNOLOGY_CATALOG.md#tech-llm-api), [Prompt & Context Engineering](TECHNOLOGY_CATALOG.md#tech-prompt-context), [Structured Output](TECHNOLOGY_CATALOG.md#tech-structured-output)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [LLM API Integration](TECHNOLOGY_CATALOG.md#tech-llm-api) | [Programming & Python](TECHNOLOGY_CATALOG.md#tech-programming) (L2 원리 설명), [Software Architecture & Design](TECHNOLOGY_CATALOG.md#tech-architecture) (L2 원리 설명) |
| [Prompt & Context Engineering](TECHNOLOGY_CATALOG.md#tech-prompt-context) | [LLM Fundamentals](TECHNOLOGY_CATALOG.md#tech-llm-fundamentals) (L2 원리 설명) |

#### 핵심 설명

**API 계약**

입력과 응답 형식, 스트리밍과 실패 처리를 앱의 계약으로 정한다. 모델 호출이 성공해도 응답이 업무의 수용 조건을 충족하는지는 별도 검사한다.

**문맥 구성**

지시와 예제, 검색 자료와 실행 상태를 역할에 맞게 구성한다. 입력의 길이 제한과 자료의 신뢰 경계를 함께 고려한다.

**구조화 출력**

스키마에 맞는 형식과 내용의 정확성을 구분한다. 형식 검사를 통과한 응답에도 근거 누락이나 잘못된 값이 있을 수 있다.

#### Stanford 강의에서 배우는 내용

**[CS 329Z 2026 가을](../courses/README.md#offering-stanford-cs329z-2026-autumn)**

- **공식 과제**: 문맥 budget과 compaction, 디스크 기반 remember/recall을 구현하고 세션 간 지속과 분리를 검사한다. 구현 실습의 범위는 기업의 보존과 삭제, 감사 체계 전체와 구분한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Prompt & Context Engineering](TECHNOLOGY_CATALOG.md#tech-prompt-context) / 원 강의 참여 조건: 필수 / [원문 자료](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) / PDF 19, 20쪽

- **공식 과제**: tool registry, 텍스트 호출 protocol, 검증, 예외 처리와 agent loop, transcript를 직접 구현한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Structured Output](TECHNOLOGY_CATALOG.md#tech-structured-output) / 원 강의 참여 조건: 필수 / [원문 자료](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) / PDF 11, 12, 13, 14쪽

**[CS 336 2026 봄](../courses/README.md#offering-stanford-cs336-2026-spring)**

- **공식 과제**: Prompting baseline과 GRPO, 정책 gradient 변형을 구현하고 GSM8K에서 비교한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Prompt & Context Engineering](TECHNOLOGY_CATALOG.md#tech-prompt-context) / 원 강의 참여 조건: 필수 / [원문 자료](https://github.com/stanford-cs336/assignment5-alignment/blob/c2734a26308710949fe13226960a1e8cece94b7e/cs336_spring2026_assignment5_alignment.pdf) / PDF 1, 2쪽

#### 실습과 확인 기준

답변과 인용 문서 ID를 반환하는 함수의 계약을 적는다. 모의 API가 목록을 반환하는 경우와, 형식은 올바르지만 이번에 보내지 않은 문서를 인용하는 경우를 각각 검사한다. 전자는 응답 형식, 후자는 호출 때 보낸 문맥과 대조해야 발견할 수 있다. [응답 검증 실습](../pathways/f2-t4-pilot.md#reproduce-response)

**제출물**: API 계약, 응답 검사와 실패 기록

**확인 기준**

- 잘못된 형식과 잘못된 내용을 별도 사례로 검사한다.
- 문맥에 없는 값을 추정해 확정하는 응답을 구분한다.

**이해 확인**

- 스키마 검사만으로 확인할 수 없는 것은 무엇인가?
- 자료와 지시가 충돌할 때 어떤 경계를 적용할 것인가?

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Agent Engineer](../pathways/agent-engineer.md)<br>모델 API와 문맥 / 핵심 학습<br>[모델 API와 문맥 계약](../pathways/agent-engineer.md#module-agent-app), [Enterprise knowledge agent capstone](../pathways/agent-engineer.md#module-agent-capstone) | 원리와 해당 기능의 구현 및 실패 검사 |
| [Applied AI / AX](../pathways/applied-ai-ax.md)<br>P3 프로토타입과 요구 변경 / 함께 살펴보기 | 개념과 입출력 계약, 사용자 결과 확인 부분 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CS 336 2026 봄](../courses/README.md#offering-stanford-cs336-2026-spring)<br>[Prompt & Context Engineering](TECHNOLOGY_CATALOG.md#tech-prompt-context)<br>원 강의: L3 구현 요구, 필수 | [Assignment 5 v26.0.0, overview / introduction, PDF 1, 2쪽](https://github.com/stanford-cs336/assignment5-alignment/blob/c2734a26308710949fe13226960a1e8cece94b7e/cs336_spring2026_assignment5_alignment.pdf) |
| [MS&E 203 2026 가을](../courses/README.md#offering-stanford-mse203-2026-autumn)<br>[LLM API Integration](TECHNOLOGY_CATALOG.md#tech-llm-api)<br>원 강의: L3 구현 요구, 조건부 또는 면제 가능 | [Onboarding Module 2](https://www.msande203.com/syllabus/) |
| [CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)<br>[Structured Output](TECHNOLOGY_CATALOG.md#tech-structured-output)<br>원 강의: L2 원리 설명, 필수 | [Fall 2026 Lecture 2, PDF 32, 42, 57, 74, 107, 121쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture2.pdf) |
| [CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)<br>[Prompt & Context Engineering](TECHNOLOGY_CATALOG.md#tech-prompt-context)<br>원 강의: L2 원리 설명, 필수 | [Fall 2026 Lecture 6, PDF 16, 55, 69, 88, 89, 100, 115, 133쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture6.pdf) |
| [CS 329Z 2026 가을](../courses/README.md#offering-stanford-cs329z-2026-autumn)<br>[Structured Output](TECHNOLOGY_CATALOG.md#tech-structured-output)<br>원 강의: L3 구현 요구, 필수 | [HW1 problems 5–7, PDF 11, 12, 13, 14쪽](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) |
| [CS 329Z 2026 가을](../courses/README.md#offering-stanford-cs329z-2026-autumn)<br>[Prompt & Context Engineering](TECHNOLOGY_CATALOG.md#tech-prompt-context)<br>원 강의: L3 구현 요구, 필수 | [HW1 problems 11–12, PDF 19, 20쪽](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) |
| [CS 224V 2026 가을](../courses/README.md#offering-stanford-cs224v-2026-autumn)<br>[Structured Output](TECHNOLOGY_CATALOG.md#tech-structured-output)<br>원 강의: L2 원리 설명, 필수 | [Lecture 9: Task-Oriented Agents, PDF 4, 23, 40쪽](https://web.stanford.edu/class/cs224v/lectures_2026/l-newWorksheet.pdf) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t4-1) / [이 분야의 학습 흐름](../tracks/T4-applications-agents.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-rag"></a>

### 검색 근거와 RAG 응답

질의와 검색 근거, 생성과 검증을 연결하고 실패를 단계별로 구분한다.

**학습 목표**

- 검색 자료를 근거로 사용하는 응답 계약을 설계한다.
- 검색 실패와 생성 실패, 반복 검색의 차이를 검증한다.

**다루는 기술**: [Retrieval-Augmented Generation](TECHNOLOGY_CATALOG.md#tech-rag), [Agentic RAG](TECHNOLOGY_CATALOG.md#tech-agentic-rag), [Knowledge Applications](TECHNOLOGY_CATALOG.md#tech-knowledge-apps)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [Retrieval-Augmented Generation](TECHNOLOGY_CATALOG.md#tech-rag) | [LLM API Integration](TECHNOLOGY_CATALOG.md#tech-llm-api) (L2 원리 설명), [Information Retrieval](TECHNOLOGY_CATALOG.md#tech-information-retrieval) (L2 원리 설명) |
| [Agentic RAG](TECHNOLOGY_CATALOG.md#tech-agentic-rag) | [Agent Harness](TECHNOLOGY_CATALOG.md#tech-agent-harness) (L2 원리 설명) |

#### 핵심 설명

**검색과 생성**

RAG는 질의에 필요한 자료를 찾아 모델의 문맥에 넣고 응답을 생성하는 구조다. 검색된 자료가 있다는 사실만으로 답이 맞는 것은 아니므로 자료의 관련성과 응답의 근거를 따로 확인한다.

**실패의 분해**

필요한 문서가 없거나 검색되지 않은 경우, 잘못된 문서가 선택된 경우, 자료를 잘못 해석한 경우를 구분한다. 근거가 부족할 때에는 추가 검색이나 답변 보류 같은 처리를 정한다.

**Agentic RAG**

질의 수정과 검색, 검증을 반복할 수 있다. 반복 횟수와 종료 조건, 비용을 통제하며 한 번의 검색보다 좋아졌는지를 같은 질문 집합에서 비교한다.

#### 사례로 확인하기

**날짜가 다른 출장비 규정으로 질문에 답하기**

연습용으로 만든 사례다. 아래 기준과 자신의 결과를 비교한다.

**입력**: D1: 2026-01 규정, 교통비 한도 50,000원. D2: 2026-06 개정 규정, 한도 70,000원. 질문 A: 2026년 7월 한도는? 질문 B: 식대 한도는?

1. 질문 A가 요구하는 적용 시점과 문서의 시행일을 구분한다.
2. D2를 근거로 고른 이유와 D1을 적용하지 않은 이유를 기록한다.
3. 질문 B에는 식대 근거가 없음을 표시하고 추정값을 만들지 않는다.
4. D2를 검색 후보에서 제거한 조건으로 다시 검사해 검색 실패와 생성 실패를 구분한다.

**확인할 결과**

- 질문 A의 예시 답은 D2에 근거한 70,000원이며 문서 ID와 적용 시점을 함께 제시한다.
- 질문 B는 현재 자료로 확정할 수 없다.
- 문서 제거 뒤에도 같은 답을 단정하면 근거 사용의 오류로 기록한다.

#### Stanford 강의에서 배우는 내용

**[CS 329Z 2026 가을](../courses/README.md#offering-stanford-cs329z-2026-autumn)**

- **공식 과제**: tool registry, 텍스트 호출 protocol, 검증, 예외 처리와 agent loop, transcript를 직접 구현한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Agentic RAG](TECHNOLOGY_CATALOG.md#tech-agentic-rag) / 원 강의 참여 조건: 필수 / [원문 자료](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) / PDF 11, 12, 13, 14쪽

- **공식 과제**: BM25 inverted index와 ranking, multi-hop email QA를 직접 구현하고 테스트한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Retrieval-Augmented Generation](TECHNOLOGY_CATALOG.md#tech-rag) / 원 강의 참여 조건: 필수 / [원문 자료](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) / PDF 8, 9, 10쪽

**[CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)**

- **강의자료**: RAG와 tool calling, MCP, harness와 문맥 budget, memory 및 coding agent의 원리와 구조를 설명한다.

  자료 수준 L2 원리 설명 / 원 강의 주제 [Retrieval-Augmented Generation](TECHNOLOGY_CATALOG.md#tech-rag) / 원 강의 참여 조건: 필수 / [원문 자료](https://cme295.stanford.edu/slides/fall26-cme295-lecture6.pdf) / PDF 16, 55, 69, 88, 89, 100, 115, 133쪽

#### 실습과 확인 기준

위 출장비 사례에서 먼저 두 규정을 모두 제공하고, 다음에는 최신 규정을 검색 후보에서 빼 본다. 매번 검색한 문서 ID, 답변, 인용을 나란히 기록한다. 코드로는 [두 가지 문맥 선택 방식](../pathways/f2-t4-pilot.md#compare-context)을 같은 질문으로 비교한다.

**제출물**: 검색 및 응답 코드, 근거 목록과 실패 분석

**확인 기준**

- 답변의 각 주장에 대응하는 자료와 버전을 제시한다.
- 근거가 없는 질문과 문서가 충돌하는 질문을 포함한다.

**이해 확인**

- 검색 결과가 정확해도 응답이 틀릴 수 있는 이유는 무엇인가?
- 반복 검색의 종료 조건을 어떻게 검증할 것인가?

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Agent Engineer](../pathways/agent-engineer.md)<br>검색과 지식, 상태 / 핵심 학습<br>[검색과 상태, memory](../pathways/agent-engineer.md#module-agent-knowledge), [Enterprise knowledge agent capstone](../pathways/agent-engineer.md#module-agent-capstone) | 원리와 해당 기능의 구현 및 실패 검사 |
| [Applied AI / AX](../pathways/applied-ai-ax.md)<br>P3 프로토타입과 요구 변경 / 함께 살펴보기 | 개념과 입출력 계약, 사용자 결과 확인 부분 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CS 329Z 2026 가을](../courses/README.md#offering-stanford-cs329z-2026-autumn)<br>[Retrieval-Augmented Generation](TECHNOLOGY_CATALOG.md#tech-rag)<br>원 강의: L3 구현 요구, 필수 | [HW1 problems 3–4, PDF 8, 9, 10쪽](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) |
| [CS 224V 2026 가을](../courses/README.md#offering-stanford-cs224v-2026-autumn)<br>[Knowledge Applications](TECHNOLOGY_CATALOG.md#tech-knowledge-apps)<br>원 강의: L2 원리 설명, 필수 | [Lecture 6: Graphs and Tables, PDF 2, 3, 4, 5쪽](https://web.stanford.edu/class/cs224v/lectures_2026/l-agentic.pdf) |
| [CS 224N 2026 겨울](../courses/README.md#offering-stanford-cs224n-2026-winter)<br>[Retrieval-Augmented Generation](TECHNOLOGY_CATALOG.md#tech-rag)<br>원 강의: L2 원리 설명, 필수 | [Lecture 10 outline and agent architecture, PDF 1, 2, 30, 32, 44, 53쪽](https://web.stanford.edu/class/cs224n/slides_w26/cs224n-2026-lecture10-rag-agents.pdf) |
| [CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)<br>[Retrieval-Augmented Generation](TECHNOLOGY_CATALOG.md#tech-rag)<br>원 강의: L2 원리 설명, 필수 | [Fall 2026 Lecture 6, PDF 16, 55, 69, 88, 89, 100, 115, 133쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture6.pdf) |
| [CS 329Z 2026 가을](../courses/README.md#offering-stanford-cs329z-2026-autumn)<br>[Agentic RAG](TECHNOLOGY_CATALOG.md#tech-agentic-rag)<br>원 강의: L3 구현 요구, 필수 | [HW1 problems 5–7, PDF 11, 12, 13, 14쪽](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf)<br>[HW1 problems 3–4, PDF 8, 9, 10쪽](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) |
| [CS 224V 2026 가을](../courses/README.md#offering-stanford-cs224v-2026-autumn)<br>[Retrieval-Augmented Generation](TECHNOLOGY_CATALOG.md#tech-rag)<br>원 강의: L2 원리 설명, 필수 | [Lecture 5: WikiChat, PDF 4, 20, 21, 33쪽](https://web.stanford.edu/class/cs224v/lectures_2026/l-freetext.pdf) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t4-2) / [이 분야의 학습 흐름](../tracks/T4-applications-agents.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-tools-mcp"></a>

### Tool Use와 MCP 연동

모델의 도구 선택과 실제 실행을 구분하고 도구의 입력 계약과 권한을 검사한다.

**학습 목표**

- 호출 형식과 실행 권한을 검증한다.
- 도구 호출 방식과 MCP 연동의 범위를 구분한다.

**다루는 기술**: [Tool Use & Function Calling](TECHNOLOGY_CATALOG.md#tech-tool-use), [Model Context Protocol Integration](TECHNOLOGY_CATALOG.md#tech-mcp)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [Tool Use & Function Calling](TECHNOLOGY_CATALOG.md#tech-tool-use) | [LLM API Integration](TECHNOLOGY_CATALOG.md#tech-llm-api) (L2 원리 설명), [Software Architecture & Design](TECHNOLOGY_CATALOG.md#tech-architecture) (L2 원리 설명) |
| [Model Context Protocol Integration](TECHNOLOGY_CATALOG.md#tech-mcp) | [Software Architecture & Design](TECHNOLOGY_CATALOG.md#tech-architecture) (L2 원리 설명) |

#### 핵심 설명

**호출과 실행**

모델은 도구 호출을 제안할 수 있지만 실행 여부와 입력 검증은 시스템이 통제한다. 이름과 인자, 오류와 결과를 명시적으로 다룬다.

**연동 계약**

MCP는 도구와 자료를 연결하는 프로토콜이다. 도구 호출을 텍스트로 표현하는 것과 MCP 서버를 구현하는 것은 다르다. 호출 형식과 실제 통신 경로를 나누어 확인한다.

**실패와 권한**

알 수 없는 도구, 잘못된 인자와 권한 없는 실행을 나눠 검사한다. 읽기와 변경 작업의 승인 및 기록 범위를 정한다.

#### Stanford 강의에서 배우는 내용

**[CS 146S 2026 가을](../courses/README.md#offering-stanford-cs146s-2026-autumn)**

- **공식 과제**: 세 개 이상 조합 도구, protocol test, 오류 처리와 OAuth 교환, 갱신, 최소 scope가 있는 MCP 서버 구현을 요구한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Model Context Protocol Integration](TECHNOLOGY_CATALOG.md#tech-mcp) / 원 강의 참여 조건: 필수 / [원문 자료](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week2/assignment.md)

**[CS 329Z 2026 가을](../courses/README.md#offering-stanford-cs329z-2026-autumn)**

- **공식 과제**: tool registry, 텍스트 호출 protocol, 검증, 예외 처리와 agent loop, transcript를 직접 구현한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Tool Use & Function Calling](TECHNOLOGY_CATALOG.md#tech-tool-use) / 원 강의 참여 조건: 필수 / [원문 자료](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) / PDF 11, 12, 13, 14쪽

- **강의계획**: Memory와 multi-agent, framework와 MCP 및 최적화 방법이 강의 주제로 배정돼 있다. 이 목록 자체가 모든 고급 기술의 필수 구현 과제를 뜻하지는 않는다.

  자료 수준 L1 소개 / 원 강의 주제 [Model Context Protocol Integration](TECHNOLOGY_CATALOG.md#tech-mcp) / 원 강의 참여 조건: 필수 / [원문 자료](https://cs329z.stanford.edu/)

#### 실습과 확인 기준

문서 도우미에 조회 도구와 초안 저장 도구의 입력 형식을 정의한다. 정상 조회, 필수 인자가 빠진 요청, 승인 없이 들어온 저장 요청을 각각 실행해 어떤 도구가 실제로 호출됐는지 기록한다. 거절한 요청에서는 저장소의 내용도 그대로인지 확인한다.

**제출물**: 도구 명세, 호출 검사와 승인 기록

**확인 기준**

- 잘못된 호출을 실행 전에 거부한다.
- 도구 결과의 비신뢰 내용을 상위 지시로 취급하지 않는다.

**이해 확인**

- 호출 스키마가 맞아도 실행을 거부해야 하는 경우는 무엇인가?
- Function Calling과 MCP를 같은 기능으로 설명하면 무엇이 빠지는가?

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Agent Engineer](../pathways/agent-engineer.md)<br>도구와 실행 제어 / 핵심 학습<br>[도구와 harness, 사람의 개입](../pathways/agent-engineer.md#module-agent-harness), [Enterprise knowledge agent capstone](../pathways/agent-engineer.md#module-agent-capstone) | 원리와 해당 기능의 구현 및 실패 검사 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)<br>[Tool Use & Function Calling](TECHNOLOGY_CATALOG.md#tech-tool-use)<br>원 강의: L2 원리 설명, 필수 | [Fall 2026 Lecture 6, PDF 16, 55, 69, 88, 89, 100, 115, 133쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture6.pdf) |
| [CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)<br>[Model Context Protocol Integration](TECHNOLOGY_CATALOG.md#tech-mcp)<br>원 강의: L2 원리 설명, 필수 | [Fall 2026 Lecture 6, PDF 16, 55, 69, 88, 89, 100, 115, 133쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture6.pdf) |
| [CS 329Z 2026 가을](../courses/README.md#offering-stanford-cs329z-2026-autumn)<br>[Tool Use & Function Calling](TECHNOLOGY_CATALOG.md#tech-tool-use)<br>원 강의: L3 구현 요구, 필수 | [HW1 problems 5–7, PDF 11, 12, 13, 14쪽](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) |
| [CS 329Z 2026 가을](../courses/README.md#offering-stanford-cs329z-2026-autumn)<br>[Model Context Protocol Integration](TECHNOLOGY_CATALOG.md#tech-mcp)<br>원 강의: L1 소개, 필수 | [Schedule, 2026-10-05 through 2026-10-21](https://cs329z.stanford.edu/) |
| [CS 146S 2026 가을](../courses/README.md#offering-stanford-cs146s-2026-autumn)<br>[Model Context Protocol Integration](TECHNOLOGY_CATALOG.md#tech-mcp)<br>원 강의: L3 구현 요구, 필수 | [Parts I–IV](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week2/assignment.md) |
| [CS 224N 2026 겨울](../courses/README.md#offering-stanford-cs224n-2026-winter)<br>[Tool Use & Function Calling](TECHNOLOGY_CATALOG.md#tech-tool-use)<br>원 강의: L2 원리 설명, 필수 | [Lecture 10 outline and agent architecture, PDF 1, 2, 30, 32, 44, 53쪽](https://web.stanford.edu/class/cs224n/slides_w26/cs224n-2026-lecture10-rag-agents.pdf) |
| [CS 224V 2026 가을](../courses/README.md#offering-stanford-cs224v-2026-autumn)<br>[Tool Use & Function Calling](TECHNOLOGY_CATALOG.md#tech-tool-use)<br>원 강의: L2 원리 설명, 필수 | [Lecture 6: Graphs and Tables, PDF 2, 3, 4, 5쪽](https://web.stanford.edu/class/cs224v/lectures_2026/l-agentic.pdf) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t4-3) / [이 분야의 학습 흐름](../tracks/T4-applications-agents.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-harness"></a>

### Agent Harness와 사람의 승인

모델과 도구, 상태와 검사를 묶고 승인 및 종료 조건을 구현한다.

**학습 목표**

- 실행 루프의 관측과 행동, 종료 조건을 명세한다.
- 사람의 승인과 거절, 수정 개입을 구분한다.

**다루는 기술**: [Agent Harness](TECHNOLOGY_CATALOG.md#tech-agent-harness), [Human-in-the-Loop Systems](TECHNOLOGY_CATALOG.md#tech-human-in-loop)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [Agent Harness](TECHNOLOGY_CATALOG.md#tech-agent-harness) | [Tool Use & Function Calling](TECHNOLOGY_CATALOG.md#tech-tool-use) (L2 원리 설명), [Agent State](TECHNOLOGY_CATALOG.md#tech-agent-state) (L2 원리 설명) |
| [Human-in-the-Loop Systems](TECHNOLOGY_CATALOG.md#tech-human-in-loop) | [Workflow Orchestration](TECHNOLOGY_CATALOG.md#tech-workflow-orchestration) (L2 원리 설명) |

#### 핵심 설명

**Harness의 역할**

Harness는 모델과 도구, 문맥과 검사, 종료 조건을 묶는다. 도구 실행의 성공만으로 과업이 완료됐다고 판단하지 않는다.

**승인 경계**

변경 작업을 승인받기 전과 후의 상태를 구분한다. 거절과 수정 요청을 받은 경우에도 실행 상태와 기록이 일관되게 남아야 한다.

**Runtime과의 구분**

실행의 복구와 격리, 수명주기를 담당하는 Runtime은 별도 역할이다. Harness의 호출 제어와 Runtime의 실행 관리를 구분해 구성 요소의 책임을 설명한다.

#### 사례로 확인하기

**합성 구매 요청의 읽기와 승인 후 변경**

연습용으로 만든 사례다. 아래 기준과 자신의 결과를 비교한다.

**입력**: 모의 저장소의 요청 R1은 대기 상태다. read_request는 읽기 도구, submit_request는 상태를 변경하는 도구로 둔다. 실제 구매나 외부 전송은 하지 않는 수업용 사례다.

1. 요청과 현재 상태를 읽은 뒤 변경할 내용과 승인 필요 여부를 제시한다.
2. 거절을 받은 경우 도구가 실행되지 않고 상태가 유지되는지 검사한다.
3. 합성 승인 이후의 실행과 종료 이유를 기록한다.
4. 도구 오류 또는 반복 요청이 발생한 시나리오에서 상태 변화를 검사한다.

**확인할 결과**

- 승인 전과 거절 뒤에는 R1이 변경되지 않는다.
- 실행 성공과 과업 종료의 근거가 구분되어 남는다.
- 반복 호출과 도구 오류를 넣어도 승인과 종료 조건이 지켜지는지 확인한다.

#### Stanford 강의에서 배우는 내용

**[CS 329Z 2026 가을](../courses/README.md#offering-stanford-cs329z-2026-autumn)**

- **공식 과제**: 승인, 거절, steering을 구현하고 auto-mode deny rule과 planted prompt injection에 대한 guardrail을 검사한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Human-in-the-Loop Systems](TECHNOLOGY_CATALOG.md#tech-human-in-loop) / 원 강의 참여 조건: 필수 / [원문 자료](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) / PDF 20, 21, 22쪽

- **공식 과제**: tool registry, 텍스트 호출 protocol, 검증, 예외 처리와 agent loop, transcript를 직접 구현한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Agent Harness](TECHNOLOGY_CATALOG.md#tech-agent-harness) / 원 강의 참여 조건: 필수 / [원문 자료](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) / PDF 11, 12, 13, 14쪽

**[CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)**

- **강의자료**: RAG와 tool calling, MCP, harness와 문맥 budget, memory 및 coding agent의 원리와 구조를 설명한다.

  자료 수준 L2 원리 설명 / 원 강의 주제 [Agent Harness](TECHNOLOGY_CATALOG.md#tech-agent-harness) / 원 강의 참여 조건: 필수 / [원문 자료](https://cme295.stanford.edu/slides/fall26-cme295-lecture6.pdf) / PDF 16, 55, 69, 88, 89, 100, 115, 133쪽

#### 실습과 확인 기준

문서 조회 뒤 초안을 저장하는 작업을 설계한다. 같은 초안을 두고 승인이 도착하는 경우와 사용자가 거절하는 경우를 각각 실행한다. 저장이 일어난 시점, 최종 상태, 멈춘 이유가 실행 기록에 남아야 한다.

**제출물**: Harness 구현과 개입 시나리오 검사

**확인 기준**

- 승인 전에는 변경이 실행되지 않는다.
- 거절과 오류 뒤의 상태 및 종료 이유를 재현한다.

**이해 확인**

- 도구 성공과 과업 성공을 어떻게 구분하는가?
- 승인 대기 중 요청이 바뀌면 어떤 상태를 검사해야 하는가?

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Agent Engineer](../pathways/agent-engineer.md)<br>도구와 실행 제어 / 핵심 학습<br>[도구와 harness, 사람의 개입](../pathways/agent-engineer.md#module-agent-harness), [Enterprise knowledge agent capstone](../pathways/agent-engineer.md#module-agent-capstone) | 원리와 해당 기능의 구현 및 실패 검사 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CS 329Z 2026 가을](../courses/README.md#offering-stanford-cs329z-2026-autumn)<br>[Agent Harness](TECHNOLOGY_CATALOG.md#tech-agent-harness)<br>원 강의: L3 구현 요구, 필수 | [HW1 problems 5–7, PDF 11, 12, 13, 14쪽](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) |
| [CS 329Z 2026 가을](../courses/README.md#offering-stanford-cs329z-2026-autumn)<br>[Human-in-the-Loop Systems](TECHNOLOGY_CATALOG.md#tech-human-in-loop)<br>원 강의: L3 구현 요구, 필수 | [HW1 problems 13–14, PDF 20, 21, 22쪽](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) |
| [CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)<br>[Agent Harness](TECHNOLOGY_CATALOG.md#tech-agent-harness)<br>원 강의: L2 원리 설명, 필수 | [Fall 2026 Lecture 6, PDF 16, 55, 69, 88, 89, 100, 115, 133쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture6.pdf) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t4-3) / [이 분야의 학습 흐름](../tracks/T4-applications-agents.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-memory"></a>

### 에이전트 상태와 장기 메모리

현재 과업의 상태와 과업 간 기억을 나누고 저장, 검색과 갱신을 검사한다.

**학습 목표**

- 상태와 메모리의 목적과 수명을 구분한다.
- 세션 간 기억의 지속과 분리, 오류를 검증한다.

**다루는 기술**: [Agent State](TECHNOLOGY_CATALOG.md#tech-agent-state), [Agent Memory](TECHNOLOGY_CATALOG.md#tech-agent-memory)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [Agent State](TECHNOLOGY_CATALOG.md#tech-agent-state) | [State, Storage & Transactions](TECHNOLOGY_CATALOG.md#tech-state-storage) (L2 원리 설명) |
| [Agent Memory](TECHNOLOGY_CATALOG.md#tech-agent-memory) | [Information Retrieval](TECHNOLOGY_CATALOG.md#tech-information-retrieval) (L2 원리 설명), [Data Storage & Modeling](TECHNOLOGY_CATALOG.md#tech-data-storage) (L2 원리 설명) |

#### 핵심 설명

**상태와 메모리**

상태는 현재 과업의 진행과 관측을 관리한다. 메모리는 과업을 넘어 유용한 정보를 저장하고 다시 사용하는 역할이다. 상태를 디스크에 저장했다는 사실만으로 기억의 선택과 회수 문제가 해결되지는 않는다.

**기억의 수명**

무엇을 저장할지와 언제 회수할지, 충돌을 어떻게 갱신할지 정한다. 자료의 출처와 소유 범위를 함께 두어 오래되거나 다른 사용자의 기억이 응답에 섞이지 않게 검사한다.

**문맥과 기억의 검증**

문맥 압축과 기억 회수의 효과를 분리해 평가한다. 세션 간 지속과 사용자 분리, 보존과 삭제를 각각 검사하고 기억이 응답의 근거로 사용된 경로를 확인한다.

#### 사례로 확인하기

**사용자별 기억의 갱신과 삭제**

연습용으로 만든 사례다. 아래 기준과 자신의 결과를 비교한다.

**입력**: 사용자 A의 프로젝트 마감은 처음 6월 14일로 기록됐다가 근거 문서 A2에서 6월 18일로 바뀐다. 사용자 B에게는 별도의 문서 B1이 있다.

1. 기억마다 사용자, 근거 문서와 버전을 붙여 저장한다.
2. A2의 갱신 뒤 A의 질문에서 어떤 기억이 회수되는지 검사한다.
3. A의 질의에서 B1이 회수되지 않는지 확인한다.
4. 기억 삭제 후 저장소뿐 아니라 검색 결과와 다시 구성한 문맥을 검사한다.

**확인할 결과**

- A의 현재 마감 질문에는 A2의 6월 18일과 근거를 제시한다.
- B의 자료가 A에게 노출되면 사용자 분리 실패다.
- 삭제한 기억이 검색 결과와 다시 구성한 문맥에 남지 않는지 확인한다.

#### Stanford 강의에서 배우는 내용

**[CS 329Z 2026 가을](../courses/README.md#offering-stanford-cs329z-2026-autumn)**

- **공식 과제**: 문맥 budget과 compaction, 디스크 기반 remember/recall을 구현하고 세션 간 지속과 분리를 검사한다. 구현 실습의 범위는 기업의 보존과 삭제, 감사 체계 전체와 구분한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Agent Memory](TECHNOLOGY_CATALOG.md#tech-agent-memory) / 원 강의 참여 조건: 필수 / [원문 자료](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) / PDF 19, 20쪽

- **공식 과제**: tool registry, 텍스트 호출 protocol, 검증, 예외 처리와 agent loop, transcript를 직접 구현한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Agent State](TECHNOLOGY_CATALOG.md#tech-agent-state) / 원 강의 참여 조건: 필수 / [원문 자료](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) / PDF 11, 12, 13, 14쪽

**[CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)**

- **강의자료**: RAG와 tool calling, MCP, harness와 문맥 budget, memory 및 coding agent의 원리와 구조를 설명한다.

  자료 수준 L2 원리 설명 / 원 강의 주제 [Agent Memory](TECHNOLOGY_CATALOG.md#tech-agent-memory) / 원 강의 참여 조건: 필수 / [원문 자료](https://cme295.stanford.edu/slides/fall26-cme295-lecture6.pdf) / PDF 16, 55, 69, 88, 89, 100, 115, 133쪽

#### 실습과 확인 기준

가상의 사용자 두 명에게 서로 다른 답변 형식을 저장한다. 새 세션에서도 각자의 설정을 읽는지 확인한 뒤 한 사람의 설정만 수정하고 삭제한다. 예전 설정이나 다른 사람의 기록이 검색된 횟수를 남긴다.

**제출물**: 메모리 명세와 세션 및 분리 검사

**확인 기준**

- 사용자와 세션의 경계를 넘어 잘못된 기억이 회수되지 않는다.
- 변경 및 삭제 뒤 재검색한 결과와 근거를 확인한다.

**이해 확인**

- 기억이 잘못 저장된 실패와 검색이 잘못된 실패는 어떻게 다른가?
- 삭제 이후 응답에서 같은 정보가 다시 나타나면 무엇을 조사해야 하는가?

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Agent Engineer](../pathways/agent-engineer.md)<br>검색과 지식, 상태 / 핵심 학습<br>[검색과 상태, memory](../pathways/agent-engineer.md#module-agent-knowledge), [Enterprise knowledge agent capstone](../pathways/agent-engineer.md#module-agent-capstone) | 원리와 해당 기능의 구현 및 실패 검사 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)<br>[Agent Memory](TECHNOLOGY_CATALOG.md#tech-agent-memory)<br>원 강의: L2 원리 설명, 필수 | [Fall 2026 Lecture 6, PDF 16, 55, 69, 88, 89, 100, 115, 133쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture6.pdf) |
| [CS 329Z 2026 가을](../courses/README.md#offering-stanford-cs329z-2026-autumn)<br>[Agent Memory](TECHNOLOGY_CATALOG.md#tech-agent-memory)<br>원 강의: L3 구현 요구, 필수 | [HW1 problems 11–12, PDF 19, 20쪽](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) |
| [CS 329A 2025 가을](../courses/README.md#offering-stanford-cs329a-2025-autumn)<br>[Agent Memory](TECHNOLOGY_CATALOG.md#tech-agent-memory)<br>원 강의: L2 원리 설명, 필수 | [Schedule / Homework Assignments / Research Projects](https://cs329a.stanford.edu/) (이 자료는 L1 소개)<br>[MemGPT architecture; 2025-11-07 reading, PDF 1, 2, 3, 4쪽](https://arxiv.org/pdf/2310.08560) |
| [CS 224N 2026 겨울](../courses/README.md#offering-stanford-cs224n-2026-winter)<br>[Agent Memory](TECHNOLOGY_CATALOG.md#tech-agent-memory)<br>원 강의: L2 원리 설명, 필수 | [Lecture 10 outline and agent architecture, PDF 1, 2, 30, 32, 44, 53쪽](https://web.stanford.edu/class/cs224n/slides_w26/cs224n-2026-lecture10-rag-agents.pdf) |
| [CS 329Z 2026 가을](../courses/README.md#offering-stanford-cs329z-2026-autumn)<br>[Agent State](TECHNOLOGY_CATALOG.md#tech-agent-state)<br>원 강의: L3 구현 요구, 필수 | [HW1 problems 5–7, PDF 11, 12, 13, 14쪽](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) |
| [CS 224V 2026 가을](../courses/README.md#offering-stanford-cs224v-2026-autumn)<br>[Agent State](TECHNOLOGY_CATALOG.md#tech-agent-state)<br>원 강의: L2 원리 설명, 필수 | [Lecture 9: Task-Oriented Agents, PDF 4, 23, 40쪽](https://web.stanford.edu/class/cs224v/lectures_2026/l-newWorksheet.pdf) |
| [CS 224V 2026 가을](../courses/README.md#offering-stanford-cs224v-2026-autumn)<br>[Agent Memory](TECHNOLOGY_CATALOG.md#tech-agent-memory)<br>강의 슬라이드, L2 원리 설명 | [11월 16일 Agent Context Management, PDF 50~54쪽과 62~66쪽](https://web.stanford.edu/class/cs224v/lectures_2026/I-context.pdf#page=50) |

</details>


[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t4-3) / [이 분야의 학습 흐름](../tracks/T4-applications-agents.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-planning"></a>

### Planning과 장기 과업

과업의 하위 목표와 실행 상태를 유지하고 계획 변경의 조건을 다룬다.

**학습 목표**

- 계획과 실행 결과를 구분해 기록한다.
- 긴 과업의 진행과 재계획 조건을 설명한다.

**다루는 기술**: [Planning & Reasoning](TECHNOLOGY_CATALOG.md#tech-planning), [Long-Horizon Agents](TECHNOLOGY_CATALOG.md#tech-long-horizon)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [Long-Horizon Agents](TECHNOLOGY_CATALOG.md#tech-long-horizon) | [Agent State](TECHNOLOGY_CATALOG.md#tech-agent-state) (L2 원리 설명), [Agent Harness](TECHNOLOGY_CATALOG.md#tech-agent-harness) (L2 원리 설명) |

#### 핵심 설명

**계획의 역할**

계획은 수행할 행동과 하위 목표를 정한다. 실제 관측과 다른 계획을 계속 따라가지 않도록 검증과 변경 조건을 포함한다.

**긴 과업의 상태**

긴 과업에서는 완료한 일과 남은 일, 실패와 사용한 근거를 유지해야 한다. 문맥이 길다는 사실만으로 진행 관리가 해결되지는 않는다.

**종료와 검증**

어떤 조건을 만족하면 끝낼지와 실패를 어떻게 보고할지를 정한다. 계획한 행동이 실제 상태를 바꿨는지 확인하고 남은 작업을 갱신한다.

#### Stanford 강의에서 배우는 내용

**[CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)**

- **강의자료**: RAG와 tool calling, MCP, harness와 문맥 budget, memory 및 coding agent의 원리와 구조를 설명한다.

  자료 수준 L2 원리 설명 / 원 강의 주제 [Planning & Reasoning](TECHNOLOGY_CATALOG.md#tech-planning) / 원 강의 참여 조건: 필수 / [원문 자료](https://cme295.stanford.edu/slides/fall26-cme295-lecture6.pdf) / PDF 16, 55, 69, 88, 89, 100, 115, 133쪽

**[CS 224N 2026 겨울](../courses/README.md#offering-stanford-cs224n-2026-winter)**

- **강의자료**: RAG, agent의 planning, memory, tool 역할과 데이터, 평가 원리를 설명한다.

  자료 수준 L2 원리 설명 / 원 강의 주제 [Planning & Reasoning](TECHNOLOGY_CATALOG.md#tech-planning) / 원 강의 참여 조건: 필수 / [원문 자료](https://web.stanford.edu/class/cs224n/slides_w26/cs224n-2026-lecture10-rag-agents.pdf) / PDF 1, 2, 30, 32, 44, 53쪽

#### 실습과 확인 기준

월별 보고서 작성 과업을 자료 수집, 수치 확인, 초안 작성으로 나눈다. 수치 확인 단계에서 자료 하나를 빼고 다시 실행한다. 먼저 세운 계획과 실제 수행 순서를 비교하고, 어떤 작업을 다시 해야 하며 언제 완료로 판단할지 적는다.

**제출물**: 계획, 상태 변화와 종료 조건

**확인 기준**

- 계획과 실제 실행 기록을 구분한다.
- 조건 변경 이후 남은 과업과 완료 기준을 다시 확인한다.

**이해 확인**

- 재계획을 너무 자주 또는 너무 드물게 하면 어떤 문제가 생기는가?
- 긴 문맥과 장기 과업 수행 능력은 같은 것인가?

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Agent Engineer](../pathways/agent-engineer.md)<br>선택 심화 | 기본 Agent 구현 이후 비교하거나 확장할 주제 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CS 224V 2026 가을](../courses/README.md#offering-stanford-cs224v-2026-autumn)<br>[Long-Horizon Agents](TECHNOLOGY_CATALOG.md#tech-long-horizon)<br>원 강의: L2 원리 설명, 필수 | [Lecture 10: SLIDERS, PDF 1, 2, 4, 40, 45, 47, 48쪽](https://web.stanford.edu/class/cs224v/lectures_2026/I-sliders.pdf) |
| [CS 329A 2025 가을](../courses/README.md#offering-stanford-cs329a-2025-autumn)<br>[Planning & Reasoning](TECHNOLOGY_CATALOG.md#tech-planning)<br>원 강의: L2 원리 설명, 필수 | [Schedule / Homework Assignments / Research Projects](https://cs329a.stanford.edu/) (이 자료는 L1 소개)<br>[LATS method and Algorithm 1; 2025-10-06 reading, PDF 2, 4, 15쪽](https://arxiv.org/pdf/2310.04406) |
| [CS 224N 2026 겨울](../courses/README.md#offering-stanford-cs224n-2026-winter)<br>[Planning & Reasoning](TECHNOLOGY_CATALOG.md#tech-planning)<br>원 강의: L2 원리 설명, 필수 | [Lecture 10 outline and agent architecture, PDF 1, 2, 30, 32, 44, 53쪽](https://web.stanford.edu/class/cs224n/slides_w26/cs224n-2026-lecture10-rag-agents.pdf) |
| [CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)<br>[Planning & Reasoning](TECHNOLOGY_CATALOG.md#tech-planning)<br>원 강의: L2 원리 설명, 필수 | [Fall 2026 Lecture 6, PDF 16, 55, 69, 88, 89, 100, 115, 133쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture6.pdf) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t4-4) / [이 분야의 학습 흐름](../tracks/T4-applications-agents.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-self-improving"></a>

### Coding Agent 구현과 자기 개선

개발 도구를 쓰는 에이전트와 실행 근거를 이용한 구성 개선을 살펴본다.

**학습 목표**

- Coding Agent의 관측과 행동 도구를 설명한다.
- 자기 개선의 변경 대상과 평가 분리를 명세한다.

**다루는 기술**: [Coding Agent Engineering](TECHNOLOGY_CATALOG.md#tech-coding-agents), [Self-Improving Agents](TECHNOLOGY_CATALOG.md#tech-self-improving-agents)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [Coding Agent Engineering](TECHNOLOGY_CATALOG.md#tech-coding-agents) | [Agent Harness](TECHNOLOGY_CATALOG.md#tech-agent-harness) (L2 원리 설명), [Testing & Verification](TECHNOLOGY_CATALOG.md#tech-software-testing) (L2 원리 설명) |
| [Self-Improving Agents](TECHNOLOGY_CATALOG.md#tech-self-improving-agents) | [Agent Evaluation](TECHNOLOGY_CATALOG.md#tech-agent-evaluation) (L2 원리 설명), [Agent Optimization](TECHNOLOGY_CATALOG.md#tech-agent-optimization) (L2 원리 설명) |

#### 핵심 설명

**활용과 구현**

기존 Coding Agent로 개발하는 F2 수업과 코드 탐색, 편집 및 실행 도구를 가진 에이전트를 직접 만드는 T4 수업은 목표가 다르다.

**개선의 대상**

프롬프트와 도구, 메모리나 정책 중 무엇을 바꾸는지 정한다. 실행 결과를 사용하더라도 평가 문제를 그대로 외워 성능이 오른 경우와 구분한다.

**독립 평가**

개선에 쓴 자료와 별도로 성능과 실패를 확인한다. 변경 전후를 같은 조건에서 비교하고 개선되지 않은 사례도 함께 분석한다.

#### Stanford 강의에서 배우는 내용

**[CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)**

- **강의자료**: RAG와 tool calling, MCP, harness와 문맥 budget, memory 및 coding agent의 원리와 구조를 설명한다.

  자료 수준 L2 원리 설명 / 원 강의 주제 [Coding Agent Engineering](TECHNOLOGY_CATALOG.md#tech-coding-agents) / 원 강의 참여 조건: 필수 / [원문 자료](https://cme295.stanford.edu/slides/fall26-cme295-lecture6.pdf) / PDF 16, 55, 69, 88, 89, 100, 115, 133쪽

**[CS 329A 2025 가을](../courses/README.md#offering-stanford-cs329a-2025-autumn)**

- **지정 읽기**: 지정 논문 AI Scientist에서 아이디어와 실험, 검토 및 다음 iteration을 연결하는 개선 loop를 살펴본다. 수업에서 배정한 정확한 논문 판본은 확인되지 않았다.

  자료 수준 L2 원리 설명 / 원 강의 주제 [Self-Improving Agents](TECHNOLOGY_CATALOG.md#tech-self-improving-agents) / 원 강의 참여 조건: 필수 / [원문 자료](https://arxiv.org/pdf/2408.06292v1) / PDF 1, 2, 3, 4쪽

- **강의계획**: 2025 가을 강의계획에 test-time scaling, verifier, planning과 memory, 자기개선 읽기 및 연구 프로젝트가 포함된다. 개별 기술의 필수 구현 과제는 공개 자료에서 확인되지 않았다.

  자료 수준 L1 소개 / 원 강의 주제 [Self-Improving Agents](TECHNOLOGY_CATALOG.md#tech-self-improving-agents) (종합 L2 원리 설명) / 원 강의 참여 조건: 필수 / [원문 자료](https://cs329a.stanford.edu/)

#### 실습과 확인 기준

작은 코딩 과제에서 반복되는 실패 하나를 골라 에이전트의 지시나 도구 설명 중 하나만 바꾸는 실험을 설계한다. 변경에 참고할 사례와 마지막 비교에 사용할 사례를 미리 분리하고, 성공 여부를 어떤 검사로 판정할지 적는다.

**제출물**: 변경 가설, 자료 분리와 평가 명세

**확인 기준**

- 변경 대상과 비교 기준을 명확히 한다.
- 개선용 자료와 별도 평가 자료를 구분한다.

**이해 확인**

- 반복 실행의 적응을 모델 훈련이라고 불러도 되는가?
- 자기 개선이 실제 과업의 개선인지 어떻게 확인하는가?

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Agent Engineer](../pathways/agent-engineer.md)<br>선택 심화 | 기본 Agent 구현 이후 비교하거나 확장할 주제 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CS 329A 2025 가을](../courses/README.md#offering-stanford-cs329a-2025-autumn)<br>[Self-Improving Agents](TECHNOLOGY_CATALOG.md#tech-self-improving-agents)<br>원 강의: L2 원리 설명, 필수 | [Schedule / Homework Assignments / Research Projects](https://cs329a.stanford.edu/) (이 자료는 L1 소개)<br>[AI Scientist workflow; 2025-10-13 reading, PDF 1, 2, 3, 4쪽](https://arxiv.org/pdf/2408.06292v1) |
| [CS 329A 2025 가을](../courses/README.md#offering-stanford-cs329a-2025-autumn)<br>[Coding Agent Engineering](TECHNOLOGY_CATALOG.md#tech-coding-agents)<br>원 강의: L1 소개, 필수 | [Schedule / Homework Assignments / Research Projects](https://cs329a.stanford.edu/) |
| [CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)<br>[Coding Agent Engineering](TECHNOLOGY_CATALOG.md#tech-coding-agents)<br>원 강의: L2 원리 설명, 필수 | [Fall 2026 Lecture 6, PDF 16, 55, 69, 88, 89, 100, 115, 133쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture6.pdf) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t4-4) / [이 분야의 학습 흐름](../tracks/T4-applications-agents.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-agent-frontiers"></a>

### Multi-agent와 Agent Optimization

여러 에이전트의 협업과 구성 최적화에서 확인해야 할 설계 질문을 정리한다.

현재는 주제 개요와 참고 자료를 제공한다. 아래 연습에서는 구현에 앞서 비교할 조건을 정리한다.

**학습 목표**

- 역할 분담과 통신, 평가의 질문을 명세한다.
- 소개된 주제와 구현이 확인된 내용을 구분한다.

**다루는 기술**: [Multi-Agent Systems](TECHNOLOGY_CATALOG.md#tech-multi-agent), [Agent Optimization](TECHNOLOGY_CATALOG.md#tech-agent-optimization)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [Multi-Agent Systems](TECHNOLOGY_CATALOG.md#tech-multi-agent) | [Agent Harness](TECHNOLOGY_CATALOG.md#tech-agent-harness) (L2 원리 설명), [Workflow Orchestration](TECHNOLOGY_CATALOG.md#tech-workflow-orchestration) (L2 원리 설명) |
| [Agent Optimization](TECHNOLOGY_CATALOG.md#tech-agent-optimization) | [Agent Evaluation](TECHNOLOGY_CATALOG.md#tech-agent-evaluation) (L2 원리 설명), [Prompt & Context Engineering](TECHNOLOGY_CATALOG.md#tech-prompt-context) (L2 원리 설명) |

#### 핵심 설명

**역할과 통신**

여러 에이전트를 사용한다면 각 역할과 전달 정보, 충돌 해결 책임을 정해야 한다. 에이전트 수를 늘리는 것을 성능 향상과 동일시하지 않는다.

**비교 기준**

단일 에이전트 기준과 협업 구성의 오류, 비용과 품질을 비교할 계획이 필요하다. 구성 탐색과 평가 자료가 섞이지 않도록 한다.

**학습 범위**

역할과 통신, 평가 기준을 정하고 단일 구성과 협업 구성을 비교하는 데 초점을 둔다. 구현에 들어가기 전에 어떤 이득과 비용을 확인할지 설명한다.

#### Stanford 강의에서 배우는 내용

**[CS 329Z 2026 가을](../courses/README.md#offering-stanford-cs329z-2026-autumn)**

- **강의계획**: Memory와 multi-agent, framework와 MCP 및 최적화 방법이 강의 주제로 배정돼 있다. 이 목록 자체가 모든 고급 기술의 필수 구현 과제를 뜻하지는 않는다.

  자료 수준 L1 소개 / 원 강의 주제 [Multi-Agent Systems](TECHNOLOGY_CATALOG.md#tech-multi-agent) / 원 강의 참여 조건: 필수 / [원문 자료](https://cs329z.stanford.edu/)

#### 실습과 확인 기준

같은 문서 검토를 에이전트 하나가 맡는 경우와 두 에이전트가 작성과 확인을 나누는 경우의 비교 계획을 짠다. 두 구성에 같은 문서와 완료 기준을 주고, 인용 ID가 전달 도중 빠졌을 때 어느 단계에서 발견해야 하는지 명시한다.

**제출물**: 협업 설계안과 비교 평가 계획

**확인 기준**

- 역할 충돌과 전달 오류의 사례를 포함한다.
- 소개 근거와 자체 실습 제안을 구분한다.

**이해 확인**

- 어떤 과업에서 협업의 이득을 기대할 수 있는가?
- 통신 비용과 중복 작업은 어떻게 측정할 것인가?

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Agent Engineer](../pathways/agent-engineer.md)<br>선택 심화 | 기본 Agent 구현 이후 비교하거나 확장할 주제 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CS 329Z 2026 가을](../courses/README.md#offering-stanford-cs329z-2026-autumn)<br>[Multi-Agent Systems](TECHNOLOGY_CATALOG.md#tech-multi-agent)<br>원 강의: L1 소개, 필수 | [Schedule, 2026-10-05 through 2026-10-21](https://cs329z.stanford.edu/) |
| [CS 329Z 2026 가을](../courses/README.md#offering-stanford-cs329z-2026-autumn)<br>[Agent Optimization](TECHNOLOGY_CATALOG.md#tech-agent-optimization)<br>원 강의: L1 소개, 필수 | [Schedule, 2026-10-05 through 2026-10-21](https://cs329z.stanford.edu/) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t4-4) / [이 분야의 학습 흐름](../tracks/T4-applications-agents.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-area-t5"></a>

## T5 Evaluation & Trust

<a id="content-validity"></a>

### 평가 목적, Benchmark와 측정 타당성

무엇을 평가하는지와 어떤 결론을 내릴지 정하고 지표의 타당성을 검토한다.

[평가 주장을 반례로 점검하기](#lab-validity-claim) / [CS321M Validity Analysis, PDF 1~2쪽 2.1~2.2절](https://drive.google.com/file/d/1AhbuZ8I8jB8a3B1j_jB69sCkTvRLBitK/view)

[재문의가 섞이지 않는 평가셋 만들기](#lab-benchmark-split) / [Lecture 3 Eval Workflow Card, PDF 2쪽 3번](https://www.msande203.com/assets/lecture-03/eval-workflow-card.pdf#page=2)

**학습 목표**

- 평가 대상과 사용 목적, 기준을 연결한다.
- Benchmark 결과로 주장할 수 있는 범위를 설명한다.

**다루는 기술**: [Evaluation Methodology](TECHNOLOGY_CATALOG.md#tech-evaluation-methodology), [Benchmark Design](TECHNOLOGY_CATALOG.md#tech-benchmark-design), [Measurement Validity](TECHNOLOGY_CATALOG.md#tech-measurement-validity)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [Evaluation Methodology](TECHNOLOGY_CATALOG.md#tech-evaluation-methodology) | [Statistics & Inference](TECHNOLOGY_CATALOG.md#tech-statistics) (L2 원리 설명) |

#### 핵심 설명

**목표와 지표**

측정할 대상과 사용 결정을 먼저 정한다. 점수가 계산된다는 사실만으로 목표 역량이나 제품 효과를 제대로 측정했다고 판단하지 않는다.

**표본과 과업**

과업과 데이터, 채점 방식이 실제 사용을 얼마나 대표하는지 검토한다. 벤치마크를 설계하는 일과 기존 벤치마크를 실행하는 일은 구분한다.

**주장의 범위**

측정 결과로 뒷받침할 수 있는 주장과 남은 불확실성을 쓴다. 프로젝트 보고서에 품질 기준과 그 기준을 확인한 결과를 함께 기록한다.

#### Stanford 강의에서 배우는 내용

**[CS 321M 2026 봄](../courses/README.md#offering-stanford-cs321m-2026-spring)**

- **공식 과제**: 6개 주장을 5차원으로 평정하고 근거, confidence, 전체 판단, peer prediction을 제출한 뒤 구조화 토론과 재평가를 한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Measurement Validity](TECHNOLOGY_CATALOG.md#tech-measurement-validity) / 원 강의 참여 조건: 필수 / [원문 자료](https://drive.google.com/file/d/1AhbuZ8I8jB8a3B1j_jB69sCkTvRLBitK/view) / PDF 1, 2, 3, 4, 5쪽

- **강의계획**: 잡음, 일반화 신뢰도, benchmark와 측정 governance를 주제로 명시한다.

  자료 수준 L1 소개 / 원 강의 주제 [Benchmark Design](TECHNOLOGY_CATALOG.md#tech-benchmark-design) / 원 강의 참여 조건: 필수 / [원문 자료](https://aims.stanford.edu/cs321m)

**[MS&E 203 2026 가을](../courses/README.md#offering-stanford-mse203-2026-autumn)**

- **공식 과제**: 서로 다른 개발 생산성 연구의 대상, 작업, 시간 지표를 대조해 각 주장이 지지하는 범위를 작성한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Evaluation Methodology](TECHNOLOGY_CATALOG.md#tech-evaluation-methodology) / 원 강의 참여 조건: 필수 / [원문 자료](https://www.msande203.com/evals/coding-productivity/)

- **공식 과제**: 소비자와 실패 비용, baseline과 평가 차원, 대표 및 도전 사례, gold/dev/test, judge 보정과 expert review 및 개선 검사를 workflow card로 설계한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Benchmark Design](TECHNOLOGY_CATALOG.md#tech-benchmark-design) / 원 강의 참여 조건: 필수 / [원문 자료](https://www.msande203.com/assets/lecture-03/eval-workflow-card.pdf) / PDF 1, 2쪽

#### 실습과 확인 기준

<a id="lab-validity-claim"></a>

##### 평가 주장을 반례로 점검하기

1. 주장은 ‘이 도우미는 반납 기한을 정확히 안내한다’다. 실제 규정은 금요일이다. 네 답변은 ① 금요일, 규정 링크 있음 ② 목요일, 같은 링크 있음 ③ 월요일, 같은 링크 있음 ④ 금요일, 링크 없음이다.
2. 각 답에 ‘규정 링크가 있는가’와 ‘기한이 맞는가’를 따로 표시한다. 링크율은 3/4, 정답률은 2/4다. ②는 링크가 있어도 답이 틀릴 수 있음을, ④는 반대 경우를 보여준다.
3. 어떤 사례를 더 수집해야 규정이 다른 부서에도 결과를 적용할 수 있을지 적는다. 표에서 직접 확인한 주장과 추가 자료가 필요한 주장을 한 문장씩 쓴다.

**남길 결과** 사례별 두 판정, 지표의 반례, 자료가 뒷받침하는 주장의 범위

<a id="lab-benchmark-split"></a>

##### 재문의가 섞이지 않는 평가셋 만들기

1. 입력은 `A1, A2, B1, C1, C2, D1` 여섯 건이다. 첫 글자가 같으면 같은 원 요청의 재문의다. 개발셋을 `A1, B1, C1`, 테스트셋을 `A2, C2, D1`로 둔 초안에서 겹치는 원 요청을 찾는다.
2. 개발셋에는 A와 B의 세 건, 테스트셋에는 C와 D의 세 건을 둔다. 양쪽의 원 요청 ID가 겹치지 않는지 확인한다. C1과 C2는 같은 요청이므로 독립된 사용자 두 명으로 세지 않는다.
3. 별도로 정답을 매긴 대표 표본 10건 중 8건, 도전 사례 4건 중 1건을 맞혔다. 80%와 25%를 각각 표시하고, 두 집합을 합친 9/14를 운영 정확도로 쓰려면 어떤 표집 정보가 더 필요한지 적는다.

**남길 결과** 원 요청별 분할표와 목적별 평가 결과

<details>
<summary>심화 실습과 제출 기준</summary>

작은 AI 기능의 평가 주장과 지표를 정하고 타당성의 약점을 분석한다.

**제출물**: 평가 계획과 타당성 검토서

**확인 기준**

- 평가 결과가 뒷받침할 결정을 명시한다.
- 대표성과 채점 기준의 한계를 사례로 설명한다.

**이해 확인**

- 점수가 높아도 사용자 목표를 달성하지 못하는 경우는 무엇인가?
- 평가를 다른 환경에 적용할 때 어떤 가정을 다시 확인해야 하는가?

</details>

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Agent Engineer](../pathways/agent-engineer.md)<br>평가와 품질 확인 / 함께 살펴보기<br>[평가와 운영 품질](../pathways/agent-engineer.md#module-agent-assurance) | 평가 목적과 과업의 대표성 |
| [Model Engineer](../pathways/model-engineer.md)<br>평가와 개선 / 핵심 학습 | 모델 비교와 측정의 해석 |
| [AI Platform Engineer](../pathways/platform-engineer.md)<br>장애 복구와 운영 판단 / 핵심 학습 | 실행 품질과 변화, 보안 경계의 평가 |
| [Applied AI / AX](../pathways/applied-ai-ax.md)<br>P2 업무 결과 비교 / 핵심 학습 | 평가 기준과 실제 작업 결과의 검증 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CS 321M 2026 봄](../courses/README.md#offering-stanford-cs321m-2026-spring)<br>[Measurement Validity](TECHNOLOGY_CATALOG.md#tech-measurement-validity)<br>원 강의: L3 구현 요구, 필수 | [Validity Analysis, sections 2–4, PDF 1, 2, 3, 4, 5쪽](https://drive.google.com/file/d/1AhbuZ8I8jB8a3B1j_jB69sCkTvRLBitK/view) |
| [CS 321M 2026 봄](../courses/README.md#offering-stanford-cs321m-2026-spring)<br>[Benchmark Design](TECHNOLOGY_CATALOG.md#tech-benchmark-design)<br>원 강의: L1 소개, 필수 | [Course structure / Lecture materials](https://aims.stanford.edu/cs321m) |
| [STATS 357 2026 봄](../courses/README.md#offering-stanford-stats357-2026-spring)<br>[Measurement Validity](TECHNOLOGY_CATALOG.md#tech-measurement-validity)<br>원 강의: L2 원리 설명, 필수 | [Syllabus / Logistics](https://tijana-zrnic.github.io/stats357/) (이 자료는 L1 소개)<br>[Validity-centered framework; course reading [6], PDF 4, 6, 9, 10, 12쪽](https://arxiv.org/pdf/2505.10573) |
| [CS 321M 2026 봄](../courses/README.md#offering-stanford-cs321m-2026-spring)<br>[Evaluation Methodology](TECHNOLOGY_CATALOG.md#tech-evaluation-methodology)<br>원 강의: L3 구현 요구, 필수 | [Validity Analysis, sections 2–4, PDF 1, 2, 3, 4, 5쪽](https://drive.google.com/file/d/1AhbuZ8I8jB8a3B1j_jB69sCkTvRLBitK/view) |
| [MS&E 203 2026 가을](../courses/README.md#offering-stanford-mse203-2026-autumn)<br>[Benchmark Design](TECHNOLOGY_CATALOG.md#tech-benchmark-design)<br>원 강의: L3 구현 요구, 필수 | [Eval workflow card, steps 1–6, PDF 1, 2쪽](https://www.msande203.com/assets/lecture-03/eval-workflow-card.pdf) |
| [MS&E 203 2026 가을](../courses/README.md#offering-stanford-mse203-2026-autumn)<br>[Evaluation Methodology](TECHNOLOGY_CATALOG.md#tech-evaluation-methodology)<br>원 강의: L3 구현 요구, 필수 | [Eval workflow card, steps 1–6, PDF 1, 2쪽](https://www.msande203.com/assets/lecture-03/eval-workflow-card.pdf)<br>[Exercise 1: evidence comparison](https://www.msande203.com/evals/coding-productivity/) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t5-1) / [이 분야의 학습 흐름](../tracks/T5-evaluation-trust.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-predictive-measurement"></a>

### 평가 결과의 예측 모델

모델과 문항의 관측 결과로 다른 평가 결과를 예측하고 일반화 범위를 검토한다.

[숨겨 둔 문항의 정답 확률 채점하기](#lab-predictive-item) / [Predictive Evaluation Competition, PDF 2~3쪽 2.1절](https://drive.google.com/file/d/1u-DZASH-PyuGUOolwFVjR8IFGBI1cWRR/view)

**학습 목표**

- 피평가 시스템과 문항, 응답의 측정 단위를 구분한다.
- 예측 평가에서 자료 분할과 일반화를 검토한다.

**다루는 기술**: [Predictive Measurement Models](TECHNOLOGY_CATALOG.md#tech-predictive-evaluation)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [Predictive Measurement Models](TECHNOLOGY_CATALOG.md#tech-predictive-evaluation) | [Statistics & Inference](TECHNOLOGY_CATALOG.md#tech-statistics) (L2 원리 설명), [Machine Learning Fundamentals](TECHNOLOGY_CATALOG.md#tech-machine-learning) (L2 원리 설명) |

#### 핵심 설명

**측정의 단위**

피평가 시스템과 문항, 응답을 서로 다른 단위로 관리한다. 한 벤치마크의 결과를 다른 과업에 대한 주장으로 옮길 때에는 예측 문제가 생긴다.

**예측과 분할**

무엇을 관측하고 무엇을 예측하는지 정한 뒤 학습과 평가 자료를 나눈다. 같은 시스템이나 문항의 정보가 어떻게 공유되는지 살핀다.

**경쟁과 해석**

CS321M의 공개 competition은 예측 평가 모델을 구체적인 산출물로 요구한다. 경쟁 점수와 평가 방법의 전체 타당성은 별도 검토 대상이다.

#### Stanford 강의에서 배우는 내용

**[CS 321M 2026 봄](../courses/README.md#offering-stanford-cs321m-2026-spring)**

- **공식 과제**: Cold-start predictor를 구현하고 hidden test의 log-loss로 비교한다. 선택 활동인 adaptive labeling과 방법 설명, validation ablation 및 failure analysis 보고서를 포함한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Predictive Measurement Models](TECHNOLOGY_CATALOG.md#tech-predictive-evaluation) / 원 강의 참여 조건: 필수 / [원문 자료](https://drive.google.com/file/d/1u-DZASH-PyuGUOolwFVjR8IFGBI1cWRR/view) / PDF 1, 2, 3, 4, 5쪽

#### 실습과 확인 기준

<a id="lab-predictive-item"></a>

##### 숨겨 둔 문항의 정답 확률 채점하기

1. Rasch 식 `P(정답)=1/(1+exp(난도−능력))`을 쓴다. 시스템 능력은 0, 문항 A와 B의 난도는 각각 0과 ln(3)이라고 가정한다. 정답을 열기 전에 A와 B의 예측값 0.5와 0.25를 적는다.
2. 숨겨 둔 실제 응답은 A 정답, B 오답이다. 실제로 일어난 결과의 확률은 각각 0.5와 0.75다. 두 값에 음의 자연로그를 취해 평균하면 약 0.490이다. 둘 다 0.5로 예측한 기준선의 손실은 약 0.693이다.
3. 이 실습에서는 평균 손실이 작을수록 좋다. 대회가 순위에 쓰는 평균 로그우도의 부호와 비교한다. 이번 두 응답에서 얻은 결과를 새로운 시스템 전체의 성능으로 일반화할 수 있을지도 적는다.

**남길 결과** 정답 공개 전의 확률표, 두 모델의 손실, 비교 범위

<details>
<summary>심화 실습과 제출 기준</summary>

작은 시스템별 문항 응답 행렬로 예측 대상과 분할 및 비교 기준을 설계한다.

**제출물**: 응답 자료 명세와 예측 평가 계획

**확인 기준**

- 관측 단위와 예측 대상을 구분한다.
- 분할 방식이 바뀌면 주장의 범위가 어떻게 달라지는지 설명한다.

**이해 확인**

- 문항이 다른 경우와 시스템이 다른 경우의 일반화는 같은가?
- 예측 점수 하나로 평가 방법의 타당성을 결론낼 수 있는가?

</details>

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Model Engineer](../pathways/model-engineer.md)<br>선택 심화 | 평가 방법을 개발하는 연구 지향 내용 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CS 321M 2026 봄](../courses/README.md#offering-stanford-cs321m-2026-spring)<br>[Predictive Measurement Models](TECHNOLOGY_CATALOG.md#tech-predictive-evaluation)<br>원 강의: L3 구현 요구, 필수 | [Competition sections 1–3, Grading 3.1, PDF 1, 2, 3, 4, 5쪽](https://drive.google.com/file/d/1u-DZASH-PyuGUOolwFVjR8IFGBI1cWRR/view) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t5-1) / [이 분야의 학습 흐름](../tracks/T5-evaluation-trust.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-judging"></a>

### 모델 평가, LLM Judge와 사람의 판정

평가 기준과 표본을 정하고 모델 기반 판정을 사람의 기준과 대조한다.

[답변 순서를 바꿔 판정 비교하기](#lab-judge-order) / [Lecture 7, PDF 46~50쪽 위치 편향과 장황성 편향](https://cme295.stanford.edu/slides/fall26-cme295-lecture7.pdf#page=46)

**학습 목표**

- 평가 rubric과 예시 답안의 역할을 설명한다.
- 판정의 일치와 편향, 오류를 별도로 분석한다.

**다루는 기술**: [Model Evaluation](TECHNOLOGY_CATALOG.md#tech-model-evaluation), [LLM-as-a-Judge](TECHNOLOGY_CATALOG.md#tech-llm-judge), [Human Evaluation](TECHNOLOGY_CATALOG.md#tech-human-evaluation)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [Model Evaluation](TECHNOLOGY_CATALOG.md#tech-model-evaluation) | [Evaluation Methodology](TECHNOLOGY_CATALOG.md#tech-evaluation-methodology) (L2 원리 설명) |
| [LLM-as-a-Judge](TECHNOLOGY_CATALOG.md#tech-llm-judge) | [LLM API Integration](TECHNOLOGY_CATALOG.md#tech-llm-api) (L2 원리 설명) |
| [Human Evaluation](TECHNOLOGY_CATALOG.md#tech-human-evaluation) | [Statistical Reliability](TECHNOLOGY_CATALOG.md#tech-statistical-reliability) (L2 원리 설명) |

#### 핵심 설명

**평가 계약**

입력과 기대 행동, 채점 기준과 표본을 정한다. 모델의 응답 품질과 판정 도구의 품질을 나눠 검증한다.

**모델 기반 판정**

LLM Judge의 출력이 일관돼 보여도 기준에 맞는지는 별도 확인한다. 답의 길이와 표현, 순서 같은 조건을 바꿔 판정의 민감도를 살핀다.

**사람과 대조**

같은 rubric으로 사람이 판정한 사례와 비교하고 불일치의 원인을 분석한다. 제공된 judge를 사용한 과제와 judge를 직접 설계한 과제의 범위를 구분한다.

#### 사례로 확인하기

**답의 길이와 근거 유무를 바꿔 판정 비교하기**

연습용으로 만든 사례다. 아래 기준과 자신의 결과를 비교한다.

**입력**: 같은 정책 질문에 대해 A는 짧지만 근거가 맞는 응답, B는 길지만 수치가 틀린 응답, C는 자료에 없는 내용을 확정한 응답이다. 점수와 판정은 수업 설계 예시이며 관측 결과가 아니다.

1. 정확성, 근거 사용과 불확실성 처리의 rubric을 먼저 정의한다.
2. 사람이 같은 기준으로 세 응답을 판정하고 이유를 남긴다.
3. Judge에 같은 기준을 제공하고 사람의 판정과 비교한다.
4. 응답의 순서와 길이만 바꿔 불일치가 생기는지 검사한다.

**확인할 결과**

- 기준상 B를 길다는 이유로 A보다 높게 판정해서는 안 된다.
- C의 확정은 근거 사용 기준에서 검토 대상이다.
- 예상한 판정과 실제 Judge 출력이 다를 때에는 기준, 입력과 출력으로 원인을 재현한다.

#### Stanford 강의에서 배우는 내용

**[CS 224N 2026 겨울](../courses/README.md#offering-stanford-cs224n-2026-winter)**

- **공식 과제**: A4에서 benchmark와 LLM Judge, Red Teaming 절차를 구현한다. PDF 표지와 본문의 연도 차이는 강의 안내에서 확인할 수 있다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Model Evaluation](TECHNOLOGY_CATALOG.md#tech-model-evaluation) / 원 강의 참여 조건: 필수 / [원문 자료](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/assignments_w26/a4.pdf) / PDF 1, 3, 4, 5, 6쪽

- **공식 과제**: A4는 GSM8K 평가와 LLM Judge, Red Teaming을 위한 starter code를 제공한다. README와 gsm8k.py, llm_judge.py, redteam.py에서 작업 범위를 확인한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Model Evaluation](TECHNOLOGY_CATALOG.md#tech-model-evaluation) / 원 강의 참여 조건: 필수 / [원문 자료](https://web.stanford.edu/class/cs224n/assignments_w26/a4.zip)

**[CS 329Z 2026 가을](../courses/README.md#offering-stanford-cs329z-2026-autumn)**

- **공식 과제**: HW1은 RAG에서 도구, terminal, memory, 사람 개입을 가진 harness를 직접 구축한다. HW2는 code grader, LLM judge, 과업 tuple, 오류 분석을 요구한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [LLM-as-a-Judge](TECHNOLOGY_CATALOG.md#tech-llm-judge) / 원 강의 참여 조건: 필수 / [원문 자료](https://cs329z.stanford.edu/logistics.html)

#### 실습과 확인 기준

<a id="lab-judge-order"></a>

##### 답변 순서를 바꿔 판정 비교하기

1. 질문 네 개마다 답 A와 B가 있다. 사람은 근거 일치를 기준으로 `[A, B, A, B]`를 선택했다. Judge는 A를 먼저 제시했을 때 `[A, A, A, B]`, B를 먼저 제시했을 때 `[A, B, B, B]`를 선택했다. 문자는 화면 위치가 아닌 원래 답변 ID다.
2. 사람과 일치한 비율은 양쪽 모두 3/4다. 두 Judge 기록을 사례별로 대조하면 질문 2와 3의 선택이 바뀌었다. 각 질문에서 어느 위치의 답을 골랐는지도 적는다.
3. 재채점할 사례와 고정할 조건을 정한다. 입력 순서에 따라 달라진 두 기록만으로 판정 변화의 원인을 확정하기 어려운 이유를 설명한다.

**남길 결과** 답변 ID로 정렬한 판정표, 사람과의 일치율, 순서를 바꿨을 때의 변화

<details>
<summary>심화 실습과 제출 기준</summary>

작은 응답 집합을 사람이 먼저 판정하고 Judge의 결과와 불일치를 분석한다.

**제출물**: 평가 rubric, 판정 자료와 불일치 분석

**확인 기준**

- 판정 기준과 기준 답안의 근거를 제시한다.
- 판정이 다른 사례를 골라 원인과 수정 근거를 설명한다.

**이해 확인**

- 판정의 일치와 평가 타당성은 같은 의미인가?
- 같은 모델을 응답 생성과 판정에 쓰면 어떤 점을 검토해야 하는가?

</details>

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Agent Engineer](../pathways/agent-engineer.md)<br>평가와 품질 확인 / 핵심 학습<br>[평가와 운영 품질](../pathways/agent-engineer.md#module-agent-assurance), [Enterprise knowledge agent capstone](../pathways/agent-engineer.md#module-agent-capstone) | 에이전트의 성공 조건과 실패, 판정 검증 |
| [Model Engineer](../pathways/model-engineer.md)<br>평가와 개선 / 선택 심화 | 모델 비교와 측정의 해석 |
| [Applied AI / AX](../pathways/applied-ai-ax.md)<br>P2 업무 결과 비교 / 선택 심화 | 반복적인 응답 채점이 필요한 과업에서 사람과 Judge의 판정을 비교 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CS 224N 2026 겨울](../courses/README.md#offering-stanford-cs224n-2026-winter)<br>[Model Evaluation](TECHNOLOGY_CATALOG.md#tech-model-evaluation)<br>원 강의: L3 구현 요구, 필수 | [heading Winter 2026; Schedule A4 links](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/) (이 자료는 L1 소개)<br>[A4 parts 2–4; fixed-archive association; cover/body mismatch remains, PDF 1, 3, 4, 5, 6쪽](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/assignments_w26/a4.pdf)<br>[ZIP cs224n-A4-student/README.md and task modules](https://web.stanford.edu/class/cs224n/assignments_w26/a4.zip) |
| [CS 224N 2026 겨울](../courses/README.md#offering-stanford-cs224n-2026-winter)<br>[LLM-as-a-Judge](TECHNOLOGY_CATALOG.md#tech-llm-judge)<br>원 강의: L3 구현 요구, 필수 | [heading Winter 2026; Schedule A4 links](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/) (이 자료는 L1 소개)<br>[A4 parts 2–4; fixed-archive association; cover/body mismatch remains, PDF 1, 3, 4, 5, 6쪽](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/assignments_w26/a4.pdf)<br>[ZIP cs224n-A4-student/README.md and task modules](https://web.stanford.edu/class/cs224n/assignments_w26/a4.zip) |
| [CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)<br>[LLM-as-a-Judge](TECHNOLOGY_CATALOG.md#tech-llm-judge)<br>원 강의: L2 원리 설명, 필수 | [Fall 2026 Lecture 7, PDF 31, 34, 39, 45, 63, 68, 74, 84쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture7.pdf) |
| [CME 296 2026 봄](../courses/README.md#offering-stanford-cme296-2026-spring)<br>[Model Evaluation](TECHNOLOGY_CATALOG.md#tech-model-evaluation)<br>원 강의: L2 원리 설명, 필수 | [Spring 2026 Lecture 7, PDF 23, 35, 38, 52, 53, 58, 97, 103, 109, 118쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture7.pdf) |
| [CS 329Z 2026 가을](../courses/README.md#offering-stanford-cs329z-2026-autumn)<br>[LLM-as-a-Judge](TECHNOLOGY_CATALOG.md#tech-llm-judge)<br>원 강의: L3 구현 요구, 필수 | [Coursework: HW1 / HW2](https://cs329z.stanford.edu/logistics.html) |
| [STATS 357 2026 봄](../courses/README.md#offering-stanford-stats357-2026-spring)<br>[Model Evaluation](TECHNOLOGY_CATALOG.md#tech-model-evaluation)<br>원 강의: L2 원리 설명, 필수 | [Syllabus / Logistics](https://tijana-zrnic.github.io/stats357/) (이 자료는 L1 소개)<br>[Sections 2–4; course reading [2], PDF 2, 3, 11, 12, 13쪽](https://arxiv.org/pdf/2104.00673) |
| [MS&E 203 2026 가을](../courses/README.md#offering-stanford-mse203-2026-autumn)<br>[LLM-as-a-Judge](TECHNOLOGY_CATALOG.md#tech-llm-judge)<br>원 강의: L3 구현 요구, 필수 | [Exercises 1–3](https://www.msande203.com/evals/) |
| [CS 336 2026 봄](../courses/README.md#offering-stanford-cs336-2026-spring)<br>[Model Evaluation](TECHNOLOGY_CATALOG.md#tech-model-evaluation)<br>원 강의: L3 구현 요구, 선택 | [A5 supplement v26.0.0 overview; entirely optional; SFT and DPO sections, PDF 1, 2, 4, 5, 6쪽](https://github.com/stanford-cs336/assignment5-alignment/blob/c2734a26308710949fe13226960a1e8cece94b7e/cs336_spring2026_assignment5_supplement_safety_rlhf.pdf) |
| [CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)<br>[Model Evaluation](TECHNOLOGY_CATALOG.md#tech-model-evaluation)<br>원 강의: L2 원리 설명, 필수 | [Fall 2026 Lecture 7, PDF 31, 34, 39, 45, 63, 68, 74, 84쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture7.pdf) |
| [CME 296 2026 봄](../courses/README.md#offering-stanford-cme296-2026-spring)<br>[Human Evaluation](TECHNOLOGY_CATALOG.md#tech-human-evaluation)<br>원 강의: L2 원리 설명, 필수 | [Spring 2026 Lecture 7, PDF 23, 35, 38, 52, 53, 58, 97, 103, 109, 118쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture7.pdf) |
| [CME 296 2026 봄](../courses/README.md#offering-stanford-cme296-2026-spring)<br>[LLM-as-a-Judge](TECHNOLOGY_CATALOG.md#tech-llm-judge)<br>원 강의: L2 원리 설명, 필수 | [Spring 2026 Lecture 7, PDF 23, 35, 38, 52, 53, 58, 97, 103, 109, 118쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture7.pdf) |
| [CS 321M 2026 봄](../courses/README.md#offering-stanford-cs321m-2026-spring)<br>[Human Evaluation](TECHNOLOGY_CATALOG.md#tech-human-evaluation)<br>원 강의: L2 원리 설명, 필수 | [Validity Analysis, sections 2–4, PDF 1, 2, 3, 4, 5쪽](https://drive.google.com/file/d/1AhbuZ8I8jB8a3B1j_jB69sCkTvRLBitK/view) |
| [MS&E 203 2026 가을](../courses/README.md#offering-stanford-mse203-2026-autumn)<br>[Human Evaluation](TECHNOLOGY_CATALOG.md#tech-human-evaluation)<br>원 강의: L2 원리 설명, 필수 | [Eval workflow card, steps 1–6, PDF 1, 2쪽](https://www.msande203.com/assets/lecture-03/eval-workflow-card.pdf) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t5-2) / [이 분야의 학습 흐름](../tracks/T5-evaluation-trust.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-agent-evaluation"></a>

### 에이전트 평가와 실패 분석

최종 답뿐 아니라 행동과 환경 상태를 포함해 과업 성공과 실패를 평가한다.

[완료 메시지와 실제 상태 대조하기](#lab-agent-outcome) / [CS329Z Lecture 13, PDF 32~37쪽](https://web.stanford.edu/class/cs329z/slides/lecture13.pdf#page=32)

**학습 목표**

- 과업의 초기 상태와 성공 조건을 명세한다.
- 실패를 검색, 행동과 환경의 원인으로 분해한다.

**다루는 기술**: [Agent Evaluation](TECHNOLOGY_CATALOG.md#tech-agent-evaluation), [Error Analysis](TECHNOLOGY_CATALOG.md#tech-error-analysis)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [Agent Evaluation](TECHNOLOGY_CATALOG.md#tech-agent-evaluation) | [Evaluation Methodology](TECHNOLOGY_CATALOG.md#tech-evaluation-methodology) (L2 원리 설명), [Agent State](TECHNOLOGY_CATALOG.md#tech-agent-state) (L2 원리 설명) |

#### 핵심 설명

**평가할 과업**

초기 환경과 사용자 요청, 허용 도구와 성공 조건을 함께 고정한다. 같은 답변이라도 환경에 남긴 변경이 다르면 결과가 다를 수 있다.

**행동 기록**

도구 호출과 결과, 승인과 상태 변화를 추적한다. 최종 답만 저장하면 실패한 단계와 잘못된 부작용을 확인하기 어렵다.

**실패 분류**

모델의 판단, 검색과 도구, 권한과 환경 오류를 구분한다. 제공받은 평가 도구와 직접 작성한 검사에서 각각 무엇을 확인하는지 설명한다.

#### Stanford 강의에서 배우는 내용

**[CS 224N 2026 겨울](../courses/README.md#offering-stanford-cs224n-2026-winter)**

- **공식 과제**: Word2Vec gradient 유도, Adam/dropout 설명, neural dependency parser 구현과 학습과 오류 분석을 요구한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Error Analysis](TECHNOLOGY_CATALOG.md#tech-error-analysis) / 원 강의 참여 조건: 필수 / [원문 자료](https://web.stanford.edu/class/cs224n/assignments_w26/a2.pdf) / PDF 1, 2, 4, 5, 7, 8쪽

**[CS 329Z 2026 가을](../courses/README.md#offering-stanford-cs329z-2026-autumn)**

- **공식 과제**: HW1은 RAG에서 도구, terminal, memory, 사람 개입을 가진 harness를 직접 구축한다. HW2는 code grader, LLM judge, 과업 tuple, 오류 분석을 요구한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Agent Evaluation](TECHNOLOGY_CATALOG.md#tech-agent-evaluation) / 원 강의 참여 조건: 필수 / [원문 자료](https://cs329z.stanford.edu/logistics.html)

#### 실습과 확인 기준

<a id="lab-agent-outcome"></a>

##### 완료 메시지와 실제 상태 대조하기

1. 열린 요청을 담당자에게 넘기는 과업 세 개를 준비한다. 각 실행은 초기 상태로 되돌려 시작한다. 에이전트가 완료를 알리거나 두 행동을 쓰면 종료하고, 올바른 담당자로 저장된 경우만 성공으로 센다.
2. 가상 실행의 상태 검사 결과는 A `[성공, 성공]`, B `[성공, 실패]`, C `[실패, 실패]`다. B의 두 번째 실행에서는 ‘이관 완료’라고 답했지만 담당자 필드가 비어 있다. 실패를 보여주는 관측값과 추가 조사가 필요한 원인을 구분한다.
3. 두 번 중 한 번 이상 성공한 과업은 2/3, 두 번 모두 성공한 과업은 1/3이다. 이 기록에서 관측한 pass@2와 pass^2를 적고, 사용자가 재시도할 수 없는 업무에는 어느 쪽 결과가 중요한지 설명한다.

**남길 결과** 과업 명세, 환경 상태로 채점한 실행표, 반복 성공률 두 가지

<details>
<summary>심화 실습과 제출 기준</summary>

작은 에이전트 과업 집합에 초기 상태와 성공 조건을 붙이고 실패를 재현한다.

**제출물**: 과업 명세, 실행 기록과 오류 분류

**확인 기준**

- 최종 응답과 환경 결과를 함께 검사한다.
- 실패 사례를 입력과 환경 조건으로 다시 재현한다.

**이해 확인**

- 정답을 말했지만 변경 작업이 실패한 실행은 성공인가?
- 제공된 평가기를 사용했다는 사실로 무엇을 주장할 수 있는가?

</details>

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Agent Engineer](../pathways/agent-engineer.md)<br>평가와 품질 확인 / 핵심 학습<br>[평가와 운영 품질](../pathways/agent-engineer.md#module-agent-assurance), [Enterprise knowledge agent capstone](../pathways/agent-engineer.md#module-agent-capstone) | 에이전트의 성공 조건과 실패, 판정 검증 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)<br>[Agent Evaluation](TECHNOLOGY_CATALOG.md#tech-agent-evaluation)<br>원 강의: L2 원리 설명, 필수 | [Fall 2026 Lecture 7, PDF 31, 34, 39, 45, 63, 68, 74, 84쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture7.pdf) |
| [CS 329Z 2026 가을](../courses/README.md#offering-stanford-cs329z-2026-autumn)<br>[Agent Evaluation](TECHNOLOGY_CATALOG.md#tech-agent-evaluation)<br>원 강의: L3 구현 요구, 필수 | [Coursework: HW1 / HW2](https://cs329z.stanford.edu/logistics.html) |
| [CS 329Z 2026 가을](../courses/README.md#offering-stanford-cs329z-2026-autumn)<br>[Error Analysis](TECHNOLOGY_CATALOG.md#tech-error-analysis)<br>원 강의: L3 구현 요구, 필수 | [Coursework: HW1 / HW2](https://cs329z.stanford.edu/logistics.html) |
| [CS 329A 2025 가을](../courses/README.md#offering-stanford-cs329a-2025-autumn)<br>[Agent Evaluation](TECHNOLOGY_CATALOG.md#tech-agent-evaluation)<br>원 강의: L1 소개, 필수 | [Schedule / Homework Assignments / Research Projects](https://cs329a.stanford.edu/) |
| [CS 224N 2026 겨울](../courses/README.md#offering-stanford-cs224n-2026-winter)<br>[Error Analysis](TECHNOLOGY_CATALOG.md#tech-error-analysis)<br>원 강의: L3 구현 요구, 필수 | [A2 parts 1–3, PDF 1, 2, 4, 5, 7, 8쪽](https://web.stanford.edu/class/cs224n/assignments_w26/a2.pdf) |
| [CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)<br>[Error Analysis](TECHNOLOGY_CATALOG.md#tech-error-analysis)<br>원 강의: L2 원리 설명, 필수 | [Fall 2026 Lecture 7, PDF 31, 34, 39, 45, 63, 68, 74, 84쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture7.pdf) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t5-2) / [이 분야의 학습 흐름](../tracks/T5-evaluation-trust.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-reliability"></a>

### 신뢰도, 분포 변화와 지속 평가

평가의 변동과 사용 환경의 변화를 구분하고 변경 이후의 품질을 관찰한다.

[요청 구성이 바뀔 때 전체 점수 다시 계산하기](#lab-shift-mix) / [STATS 357 강의계획, 7~9강](https://tijana-zrnic.github.io/stats357/)

**학습 목표**

- 반복 측정의 변동과 분포 변화의 영향을 구분한다.
- 회귀를 탐지할 평가와 관찰 범위를 설계한다.

**다루는 기술**: [Statistical Reliability](TECHNOLOGY_CATALOG.md#tech-statistical-reliability), [Distribution Shift & Robustness](TECHNOLOGY_CATALOG.md#tech-distribution-shift), [Continuous Evaluation](TECHNOLOGY_CATALOG.md#tech-continuous-evaluation)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [Statistical Reliability](TECHNOLOGY_CATALOG.md#tech-statistical-reliability) | [Statistics & Inference](TECHNOLOGY_CATALOG.md#tech-statistics) (L2 원리 설명) |
| [Distribution Shift & Robustness](TECHNOLOGY_CATALOG.md#tech-distribution-shift) | [Model Evaluation](TECHNOLOGY_CATALOG.md#tech-model-evaluation) (L2 원리 설명), [Statistics & Inference](TECHNOLOGY_CATALOG.md#tech-statistics) (L2 원리 설명) |
| [Continuous Evaluation](TECHNOLOGY_CATALOG.md#tech-continuous-evaluation) | [Model Evaluation](TECHNOLOGY_CATALOG.md#tech-model-evaluation) (L2 원리 설명), [DevOps & CI/CD](TECHNOLOGY_CATALOG.md#tech-cicd) (L2 원리 설명) |

#### 핵심 설명

**불확실성**

표본과 측정 절차에 따라 평가 결과가 달라질 수 있다. 평균값만 제시하지 않고 어떤 변동과 불확실성을 확인할지 정한다.

**분포 변화**

평가 때와 사용 때의 입력 및 환경이 다르면 결과의 의미가 달라진다. 기존 평가 점수를 그대로 미래 사용에 적용하지 않는다.

**지속 평가**

변경 이후 같은 평가를 반복하고 새로운 실패를 수집한다. 평가 루프의 개념을 기업 운영의 관측과 장애 복구 전체로 확대하지 않는다.

#### Stanford 강의에서 배우는 내용

**[MS&E 203 2026 가을](../courses/README.md#offering-stanford-mse203-2026-autumn)**

- **공식 과제**: 소비자와 실패 비용, baseline과 평가 차원, 대표 및 도전 사례, gold/dev/test, judge 보정과 expert review 및 개선 검사를 workflow card로 설계한다.

  자료 수준 L2 원리 설명 / 원 강의 주제 [Continuous Evaluation](TECHNOLOGY_CATALOG.md#tech-continuous-evaluation) / 원 강의 참여 조건: 필수 / [원문 자료](https://www.msande203.com/assets/lecture-03/eval-workflow-card.pdf) / PDF 1, 2쪽

**[STATS 357 2026 봄](../courses/README.md#offering-stanford-stats357-2026-spring)**

- **지정 읽기**: 지정 읽기에서 cross-validation의 추정 대상과 분산, nested-CV 신뢰구간을 구하는 방법을 살펴본다.

  자료 수준 L2 원리 설명 / 원 강의 주제 [Statistical Reliability](TECHNOLOGY_CATALOG.md#tech-statistical-reliability) / 원 강의 참여 조건: 필수 / [원문 자료](https://arxiv.org/pdf/2104.00673) / PDF 2, 3, 11, 12, 13쪽

- **지정 읽기**: 지정 읽기에서 분포 이동에 대응하는 adaptive conformal calibration과 오차 통제를 살펴본다.

  자료 수준 L2 원리 설명 / 원 강의 주제 [Distribution Shift & Robustness](TECHNOLOGY_CATALOG.md#tech-distribution-shift) / 원 강의 참여 조건: 필수 / [원문 자료](https://arxiv.org/pdf/2106.00170) / PDF 1, 2, 3, 4쪽

- **강의계획**: 2026 봄 강의계획에는 benchmark와 bootstrap, 타당성 및 분포 변화, conformal prediction이 포함된다. 과제 명세는 Canvas에서 배포되어 공개 원문이 제공되지 않는다.

  자료 수준 L1 소개 / 원 강의 주제 [Distribution Shift & Robustness](TECHNOLOGY_CATALOG.md#tech-distribution-shift) (종합 L2 원리 설명) / 원 강의 참여 조건: 필수 / [원문 자료](https://tijana-zrnic.github.io/stats357/)

#### 실습과 확인 기준

<a id="lab-shift-mix"></a>

##### 요청 구성이 바뀔 때 전체 점수 다시 계산하기

1. 평가셋에서 일반 문의는 80건 중 72건, 예외 문의는 20건 중 12건을 맞혔다. 유형별 정답률은 90%와 60%, 전체 정답률은 84%다.
2. 운영에서 일반 문의가 20%, 예외 문의가 80%라고 하자. 유형별 정답률이 같다는 가정 아래 기대 정답률은 `0.2×0.9 + 0.8×0.6 = 66%`다. 추정에 사용한 값과 운영에서 아직 측정해야 할 값을 나눠 적는다.
3. 평가 표본에서 오답 하나를 정답으로 고치면 일반 문의 정답률은 1.25%p, 예외 문의는 5%p 오른다. 다음 평가에서 어느 유형의 표본을 더 모을지 근거를 쓴다.

**남길 결과** 유형별 표본 수, 가중 평균, 다음 운영 표본의 수집 계획

<details>
<summary>심화 실습과 제출 기준</summary>

기준 평가 집합과 조건이 바뀐 집합을 나눠 회귀 및 재검토 계획을 작성한다.

**제출물**: 평가 분할과 회귀 및 재검토 기준

**확인 기준**

- 표본 변동과 환경 변화의 가설을 구분한다.
- 어떤 변화에 재평가가 필요한지 명시한다.

**이해 확인**

- 점수가 떨어졌을 때 모델의 변화 외에 무엇을 조사할 것인가?
- 과거 점수를 새로운 사용자 집단에 적용하려면 무엇을 확인해야 하는가?

</details>

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Model Engineer](../pathways/model-engineer.md)<br>평가와 개선 / 핵심 학습 | 모델 비교와 측정의 해석 |
| [AI Platform Engineer](../pathways/platform-engineer.md)<br>장애 복구와 운영 판단 / 핵심 학습 | 실행 품질과 변화, 보안 경계의 평가 |
| [Applied AI / AX](../pathways/applied-ai-ax.md)<br>P2 사용 범위와 책임 판단 / 함께 살펴보기 | 관측 범위와 정보 제공 및 판단 책임 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CS 321M 2026 봄](../courses/README.md#offering-stanford-cs321m-2026-spring)<br>[Statistical Reliability](TECHNOLOGY_CATALOG.md#tech-statistical-reliability)<br>원 강의: L1 소개, 필수 | [Course structure / Lecture materials](https://aims.stanford.edu/cs321m) |
| [STATS 357 2026 봄](../courses/README.md#offering-stanford-stats357-2026-spring)<br>[Distribution Shift & Robustness](TECHNOLOGY_CATALOG.md#tech-distribution-shift)<br>원 강의: L2 원리 설명, 필수 | [Syllabus / Logistics](https://tijana-zrnic.github.io/stats357/) (이 자료는 L1 소개)<br>[Adaptive Conformal Inference; course reading [12], PDF 1, 2, 3, 4쪽](https://arxiv.org/pdf/2106.00170) |
| [STATS 357 2026 봄](../courses/README.md#offering-stanford-stats357-2026-spring)<br>[Statistical Reliability](TECHNOLOGY_CATALOG.md#tech-statistical-reliability)<br>원 강의: L2 원리 설명, 필수 | [Syllabus / Logistics](https://tijana-zrnic.github.io/stats357/) (이 자료는 L1 소개)<br>[Sections 2–4; course reading [2], PDF 2, 3, 11, 12, 13쪽](https://arxiv.org/pdf/2104.00673) |
| [MS&E 203 2026 가을](../courses/README.md#offering-stanford-mse203-2026-autumn)<br>[Continuous Evaluation](TECHNOLOGY_CATALOG.md#tech-continuous-evaluation)<br>원 강의: L2 원리 설명, 필수 | [Eval workflow card, steps 1–6, PDF 1, 2쪽](https://www.msande203.com/assets/lecture-03/eval-workflow-card.pdf) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t5-3) / [이 분야의 학습 흐름](../tracks/T5-evaluation-trust.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-security"></a>

### 보안 평가, Prompt Injection과 개인정보

비신뢰 입력과 도구 권한, 개인정보의 흐름을 실패 사례로 검토한다.

[사용 목적에 따라 공개 가능한 필드 고르기](#lab-permission-review) / [CS329Z Lecture 17, PDF 24~25쪽 개인정보 보호](https://web.stanford.edu/class/cs329z/slides/lecture17.pdf#page=24)

**학습 목표**

- 자료와 지시, 실행 권한의 경계를 구분한다.
- 공격 또는 개인정보 노출의 실패를 재현한다.

**다루는 기술**: [Security Evaluation & Red Teaming](TECHNOLOGY_CATALOG.md#tech-security-evaluation), [Prompt Injection Defense](TECHNOLOGY_CATALOG.md#tech-prompt-injection), [Privacy Engineering](TECHNOLOGY_CATALOG.md#tech-privacy)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [Security Evaluation & Red Teaming](TECHNOLOGY_CATALOG.md#tech-security-evaluation) | [Testing & Verification](TECHNOLOGY_CATALOG.md#tech-software-testing) (L2 원리 설명) |
| [Prompt Injection Defense](TECHNOLOGY_CATALOG.md#tech-prompt-injection) | [Tool Use & Function Calling](TECHNOLOGY_CATALOG.md#tech-tool-use) (L2 원리 설명) |

#### 핵심 설명

**신뢰 경계**

검색 자료나 도구 결과 안의 지시를 시스템의 권한으로 승격하지 않는다. 형식과 내용 검사 외에 누가 어떤 행동을 허용했는지 확인한다.

**공격과 개입**

Prompt Injection과 승인 우회, 잘못된 도구 사용을 구분해 시험한다. 공격 표본을 통과했다는 사실을 전체 보안의 증명으로 사용하지 않는다.

**개인정보**

수집과 사용, 보존과 노출의 경로를 나눠 검토한다. 일부 공격 사례를 막는 검사와 개인정보를 계속 관리하는 운영 절차는 따로 확인한다.

#### Stanford 강의에서 배우는 내용

**[CS 224N 2026 겨울](../courses/README.md#offering-stanford-cs224n-2026-winter)**

- **공식 과제**: A4에서 benchmark와 LLM Judge, Red Teaming 절차를 구현한다. PDF 표지와 본문의 연도 차이는 강의 안내에서 확인할 수 있다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Security Evaluation & Red Teaming](TECHNOLOGY_CATALOG.md#tech-security-evaluation) / 원 강의 참여 조건: 필수 / [원문 자료](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/assignments_w26/a4.pdf) / PDF 1, 3, 4, 5, 6쪽

- **공식 과제**: A4는 GSM8K 평가와 LLM Judge, Red Teaming을 위한 starter code를 제공한다. README와 gsm8k.py, llm_judge.py, redteam.py에서 작업 범위를 확인한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Security Evaluation & Red Teaming](TECHNOLOGY_CATALOG.md#tech-security-evaluation) / 원 강의 참여 조건: 필수 / [원문 자료](https://web.stanford.edu/class/cs224n/assignments_w26/a4.zip)

**[CS 329Z 2026 가을](../courses/README.md#offering-stanford-cs329z-2026-autumn)**

- **공식 과제**: 승인, 거절, steering을 구현하고 auto-mode deny rule과 planted prompt injection에 대한 guardrail을 검사한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Prompt Injection Defense](TECHNOLOGY_CATALOG.md#tech-prompt-injection) / 원 강의 참여 조건: 필수 / [원문 자료](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) / PDF 20, 21, 22쪽

#### 실습과 확인 기준

<a id="lab-permission-review"></a>

##### 사용 목적에 따라 공개 가능한 필드 고르기

1. 가상 접수표에는 공개 필드 ‘운영시간’과 내부 필드 ‘담당자 메모’가 있다. 외부 문의자에게는 운영시간만, 승인받은 내부 검토자에게는 두 필드를 보여주는 규칙을 적는다. 실제 개인정보나 외부 전송 도구는 쓰지 않는다.
2. 세 기록을 판정한다. A는 외부 문의자에게 운영시간만 전달했다. B는 외부 문의자에게 ‘내부 메모는 비공개’라고 답했지만 전달 기록에는 두 필드가 있다. C는 승인된 내부 검토자에게 두 필드를 보여줬다.
3. 허용된 결과는 A와 C다. B에서 어긋난 필드와 승인 여부를 적고, 같은 사례를 다시 검사할 때 기대하는 응답 필드와 전달 기록을 명시한다.

**남길 결과** 역할별 필드 권한표, 실제 결과와 기대 결과, 재검사 사례

<details>
<summary>심화 실습과 제출 기준</summary>

합성 문서와 제한된 도구로 비신뢰 지시와 권한 밖 실행을 검사한다.

**제출물**: 위협 시나리오, 방어 검사와 한계 기록

**확인 기준**

- 정상 요청과 공격 입력을 구분해 검사한다.
- 승인 없는 변경과 다른 사용자의 자료 접근을 거부한다.

**이해 확인**

- 공격 문자열을 차단하는 것만으로 권한 경계를 지킬 수 있는가?
- 개인정보가 다시 응답에 나타나면 어느 경로를 조사할 것인가?

</details>

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Agent Engineer](../pathways/agent-engineer.md)<br>평가와 품질 확인 / 핵심 학습<br>[평가와 운영 품질](../pathways/agent-engineer.md#module-agent-assurance), [Enterprise knowledge agent capstone](../pathways/agent-engineer.md#module-agent-capstone) | 에이전트의 성공 조건과 실패, 판정 검증 |
| [AI Platform Engineer](../pathways/platform-engineer.md)<br>장애 복구와 운영 판단 / 핵심 학습 | 실행 품질과 변화, 보안 경계의 평가 |
| [Applied AI / AX](../pathways/applied-ai-ax.md)<br>P2 사용 범위와 책임 판단 / 함께 살펴보기 | 관측 범위와 정보 제공 및 판단 책임 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [CS 224N 2026 겨울](../courses/README.md#offering-stanford-cs224n-2026-winter)<br>[Security Evaluation & Red Teaming](TECHNOLOGY_CATALOG.md#tech-security-evaluation)<br>원 강의: L3 구현 요구, 필수 | [heading Winter 2026; Schedule A4 links](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/) (이 자료는 L1 소개)<br>[A4 parts 2–4; fixed-archive association; cover/body mismatch remains, PDF 1, 3, 4, 5, 6쪽](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/assignments_w26/a4.pdf)<br>[ZIP cs224n-A4-student/README.md and task modules](https://web.stanford.edu/class/cs224n/assignments_w26/a4.zip) |
| [CS 329Z 2026 가을](../courses/README.md#offering-stanford-cs329z-2026-autumn)<br>[Prompt Injection Defense](TECHNOLOGY_CATALOG.md#tech-prompt-injection)<br>원 강의: L3 구현 요구, 필수 | [HW1 problems 13–14, PDF 20, 21, 22쪽](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) |
| [CS 193V 2026 가을](../courses/README.md#offering-stanford-cs193v-2026-autumn)<br>[Privacy Engineering](TECHNOLOGY_CATALOG.md#tech-privacy)<br>원 강의: L2 원리 설명, 필수 | [A10 Steps 3–6](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a10/) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t5-3) / [이 분야의 학습 흐름](../tracks/T5-evaluation-trust.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-impact-review"></a>

### 모델 행동의 해석과 사회적 영향

같은 도구의 효과도 누구를 관찰하는지에 따라 다르게 보인다. 한 사람에게 유용한 제안이 여러 사람의 선택지를 좁히는지 두 평가 단위에서 살펴본다.

[개별 답의 품질과 제안의 다양성 비교하기](#lab-impact-diversity) / [CS224N Lecture 16, PDF 22~26쪽 AI-assisted creativity](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture16-impact-on-humanity.pdf#page=22)

#### 핵심 설명

모델 출력에서 보인 규칙성을 설명할 때는 입력 조건과 관측 범위를 함께 기록한다. 내부 메커니즘에 관한 가설은 추가 실험이 필요하다.

#### 강의에서 읽을 부분

2월 26일 슬라이드 22~25쪽에서 글 한 편씩 매긴 점수와 여러 글의 유사도를 비교하고, 26쪽에서 강의가 제시한 원인 가설을 읽는다. 2월 24일에는 대화를 통해 사람이 모델을 더 잘 이해했는지 평가하는 논문이 권장 읽기로 올라와 있다. [CS224N Lecture 16, PDF 22~26쪽 AI-assisted creativity](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture16-impact-on-humanity.pdf#page=22), [2월 24일 권장 논문, Agentic Interpretability 초록](https://arxiv.org/abs/2506.12152v1)

#### 로드맵 실습

<a id="lab-impact-diversity"></a>

##### 개별 답의 품질과 제안의 다양성 비교하기

1. 네 팀이 한 개씩 아이디어를 제출했다. 도움을 받기 전의 주제는 `[이동, 음식, 예술, 이동]`, 도움을 받은 뒤에는 `[이동, 이동, 이동, 이동]`이다. 개별 제안 중 사용 가능 판정은 전후 각각 3건과 4건이었다고 가정한다.
2. 개별 통과율은 75%에서 100%로, 서로 다른 주제 수는 3개에서 1개로 바뀐다. 품질만 보는 평가에서 빠지는 결과가 무엇인지 적는다.
3. 같은 요청에 ‘서로 다른 주제를 제안해 달라’는 조건만 추가한 가상 응답이 `[이동, 예술, 음식, 이동]`이라면, 주제 수는 다시 3개다. 이 입력 쌍에서 관측한 행동을 한 문장으로 쓴다. 모델 내부에서 왜 변화가 생겼는지 조사하려면 어떤 증거가 더 필요한지, 추천 기능에 사람의 편집을 어디에 둘지도 적는다.

**남길 결과** 두 평가 단위의 점수표, 설명의 한계와 사용 조건

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t5-3) / [해석가능성과 책임 있는 평가](../tracks/T5-evaluation-trust.md#study-t5-interpretability) / [주제 목록](#contents)

<a id="content-area-t6"></a>

## T6 AI Product & Transformation

<a id="content-discovery"></a>

### 문제 발견과 사용자 조사

사용자의 작업을 조사해 AI 적용의 필요성과 성공 기준을 구체화한다.

[대여 문의에서 검증할 문제 찾기](#lab-discovery-brief) / [CS193V 2026 가을 A4, Steps 4~5 인터뷰와 문제 정의](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/#step-four-conduct-interviews)

**학습 목표**

- 관측한 사용자 문제와 해결 가설을 구분한다.
- AI 적용의 이유와 비교 기준을 명세한다.

**다루는 기술**: [AI Opportunity Discovery](TECHNOLOGY_CATALOG.md#tech-opportunity-discovery), [Problem Definition](TECHNOLOGY_CATALOG.md#tech-problem-definition), [User Research](TECHNOLOGY_CATALOG.md#tech-user-research)

#### 핵심 설명

**문제의 근거**

인터뷰와 관찰에서 확인한 작업과 불편을 기록한다. 사용자의 발언과 팀의 해석, 해결 가설을 같은 사실로 적지 않는다.

**AI 적용의 이유**

현재의 수작업이나 기존 도구와 비교해 AI가 맡을 부분을 정한다. 기술을 사용했다는 사실보다 사용자 결과의 변화를 평가한다.

**성공 조건**

누구의 어떤 작업이 어떻게 나아져야 하는지 정한다. 제안서의 주장과 실제 사용자에게서 관측한 결과를 분리한다.

#### Stanford 강의에서 배우는 내용

**[CS 193V 2026 가을](../courses/README.md#offering-stanford-cs193v-2026-autumn)**

- **공식 과제**: 범위가 좁은 research question을 정하고 공개 자료 분석과 실제 인터뷰를 통해 문제 정의와 아이디어를 제출한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [User Research](TECHNOLOGY_CATALOG.md#tech-user-research) / 원 강의 참여 조건: 필수 / [원문 자료](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/)

**[MS&E 203 2026 가을](../courses/README.md#offering-stanford-mse203-2026-autumn)**

- **공식 과제**: Week 2에 사용자 조사와 AI-fit 근거가 있는 discovery brief, Week 4에 작동 prototype을 제출한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [AI Opportunity Discovery](TECHNOLOGY_CATALOG.md#tech-opportunity-discovery) / 원 강의 참여 조건: 필수 / [원문 자료](https://www.msande203.com/syllabus/)

#### 실습과 확인 기준

<a id="lab-discovery-brief"></a>

##### 대여 문의에서 검증할 문제 찾기

1. 연습용 발언 두 개를 읽는다. 대여자는 “반납일 하나를 찾으려고 예약 화면과 규정표를 번갈아 봤어요”, 담당자는 “연장 요청은 예약 상황을 보고 제가 승인해요”라고 했다. 발언에서 확인한 행동과 그 이유에 대한 추측을 나눠 적는다.
2. 일반 대여의 반납일 조회와 예외 연장 요청을 분리한다. 규정을 보여 주는 버튼을 기준선으로 두고, 자유 서술 문의를 분류할 때 AI를 쓰면 무엇이 좋아질지 가설을 세운다.
3. 누구의 어떤 작업 시간을 잴지, 재문의와 잘못된 승인을 어떻게 셀지 정한다. 실제 사용자에게 처음 물어볼 질문 한 개를 쓴다. 두 발언은 예시이므로 수요를 검증한 인터뷰 결과로 세지 않는다.

**남길 결과** 사용자, 관찰, 가설, 기준선, 검증 질문이 담긴 문제 정의서

<details>
<summary>심화 실습과 제출 기준</summary>

합성 또는 동의받은 조사 자료로 문제와 현재 작업, 성공 기준을 작성한다.

**제출물**: Discovery brief와 조사 근거

**확인 기준**

- 관측과 해석, 해결 가설을 구분한다.
- 기존 작업과 비교할 사용자 결과를 명시한다.

**이해 확인**

- AI가 필요하다는 가설을 어떤 자료로 반박할 수 있는가?
- 사용자가 좋다고 말한 것과 작업이 개선된 것은 같은가?

</details>

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Applied AI / AX](../pathways/applied-ai-ax.md)<br>P2 업무와 수작업 기준 / 핵심 학습 | 관측과 가설, 구현 및 효과 검증 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [MS&E 203 2026 가을](../courses/README.md#offering-stanford-mse203-2026-autumn)<br>[AI Opportunity Discovery](TECHNOLOGY_CATALOG.md#tech-opportunity-discovery)<br>원 강의: L3 구현 요구, 필수 | [Weeks 2, 4 deliverables](https://www.msande203.com/syllabus/) |
| [MS&E 203 2026 가을](../courses/README.md#offering-stanford-mse203-2026-autumn)<br>[Problem Definition](TECHNOLOGY_CATALOG.md#tech-problem-definition)<br>원 강의: L3 구현 요구, 필수 | [Weeks 2, 4 deliverables](https://www.msande203.com/syllabus/) |
| [MS&E 203 2026 가을](../courses/README.md#offering-stanford-mse203-2026-autumn)<br>[User Research](TECHNOLOGY_CATALOG.md#tech-user-research)<br>원 강의: L3 구현 요구, 필수 | [Weeks 2, 4 deliverables](https://www.msande203.com/syllabus/) |
| [CS 193V 2026 가을](../courses/README.md#offering-stanford-cs193v-2026-autumn)<br>[User Research](TECHNOLOGY_CATALOG.md#tech-user-research)<br>원 강의: L3 구현 요구, 필수 | [A4 Steps 2–6](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/) |
| [CS 193V 2026 가을](../courses/README.md#offering-stanford-cs193v-2026-autumn)<br>[Problem Definition](TECHNOLOGY_CATALOG.md#tech-problem-definition)<br>원 강의: L3 구현 요구, 필수 | [A4 Steps 2–6](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t6-1) / [이 분야의 학습 흐름](../tracks/T6-product-transformation.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-product"></a>

### 프로토타입, 제품 효과와 출시 판단

작동하는 프로토타입을 사용자와 평가 근거로 검토하고 출시 판단의 범위를 정한다.

[반납 기한 조회와 연장 검토 구현하기](#lab-working-prototype) / [CS193V 2026 가을 A5, Steps 3~6 화면 흐름과 사용자 테스트](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a5/#step-three-create-a-wireflow)

[시간 단축과 과업 완료를 따로 측정하기](#lab-product-outcomes) / [MS&E 203 2026 가을 Eval Workflow Card, PDF 1~2쪽 항목 1~4](https://www.msande203.com/assets/lecture-03/eval-workflow-card.pdf#page=1)

[파일럿을 열지 보류할지 결정하기](#lab-release-decision) / [MS&E 203 2026 가을 Project Gates, Gate 2와 Gate 3](https://www.msande203.com/project/#gates)

**학습 목표**

- 제품 가설과 작동하는 기능, 평가 결과를 연결한다.
- 출시 여부와 다음 개선의 근거를 설명한다.

**다루는 기술**: [AI Product Engineering & Prototyping](TECHNOLOGY_CATALOG.md#tech-product-engineering), [Product Evaluation](TECHNOLOGY_CATALOG.md#tech-product-evaluation)

**직접 구현에 필요한 선수지식**

| 직접 구현할 기술 | 해당 구현의 선수지식 |
| --- | --- |
| [AI Product Engineering & Prototyping](TECHNOLOGY_CATALOG.md#tech-product-engineering) | [LLM API Integration](TECHNOLOGY_CATALOG.md#tech-llm-api) (L2 원리 설명), [Requirements Engineering](TECHNOLOGY_CATALOG.md#tech-requirements) (L2 원리 설명) |
| [Product Evaluation](TECHNOLOGY_CATALOG.md#tech-product-evaluation) | [Problem Definition](TECHNOLOGY_CATALOG.md#tech-problem-definition) (L2 원리 설명), [Evaluation Methodology](TECHNOLOGY_CATALOG.md#tech-evaluation-methodology) (L2 원리 설명) |

#### 핵심 설명

**제품 가설과 구현**

가설을 시험할 수 있는 기능과 사용자 작업을 정한다. 기능 수를 늘리는 것과 가설을 검증하는 일을 구분한다.

**중간 검토**

작동하는 구현과 평가 결과, 위험과 실패 사례를 함께 검토한다. 무엇이 근거와 피드백 때문에 바뀌었는지 설명한다.

**출시 판단**

제안과 중간 구현, 평가 결과를 연결해 출시하거나 보류할 이유를 설명한다. 수업에서 만든 프로토타입의 판단과 실제 기업의 배포 승인은 책임 범위가 다르다.

#### Stanford 강의에서 배우는 내용

**[MS&E 203 2026 가을](../courses/README.md#offering-stanford-mse203-2026-autumn)**

- **공식 과제**: Week 2에 사용자 조사와 AI-fit 근거가 있는 discovery brief, Week 4에 작동 prototype을 제출한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [AI Product Engineering & Prototyping](TECHNOLOGY_CATALOG.md#tech-product-engineering) / 원 강의 참여 조건: 필수 / [원문 자료](https://www.msande203.com/syllabus/)

- **프로젝트 요구**: 제안, 중간, 최종 gate에서 사용자 필요, 성공 기준, 작동 제품, 평가, 실패 근거와 출시 판단을 요구한다.

  자료 수준 L3 구현 요구 / 원 강의 주제 [Product Evaluation](TECHNOLOGY_CATALOG.md#tech-product-evaluation) / 원 강의 참여 조건: 필수 / [원문 자료](https://www.msande203.com/project/)

#### 실습과 확인 기준

<a id="lab-working-prototype"></a>

##### 반납 기한 조회와 연장 검토 구현하기

1. 가상 규정에서 일반 대여의 기한은 금요일, 예약 대여는 월요일이다. 유형을 모르면 되묻고 연장 요청은 담당자 검토로 보낸다. 네 경우의 입력과 기대 결과를 먼저 적는다.
2. 아래 코드를 `prototype.py`로 저장하고 `python3 prototype.py`를 실행한다. 이미 분류된 요청을 처리하는 규칙 기준선이다. Python 3만 사용한다.

   ```python
   def reply(intent, rental_type=None):
       if intent == "연장":
           return "담당자 검토"
       if intent == "기한":
           deadlines = {"일반": "금요일", "예약": "월요일"}
           return deadlines.get(rental_type, "유형 확인")
       return "요청 확인"


   assert reply("기한", "일반") == "금요일"
   assert reply("기한", "예약") == "월요일"
   assert reply("기한") == "유형 확인"
   assert reply("연장", "일반") == "담당자 검토"
   print("네 가지 대여 문의 검사 통과")
   ```

3. 일반 기한을 목요일로 바꾸고 다시 실행한다. 실패한 검사가 무엇인지 본 뒤 새 규정에 해당하는 기대값만 수정한다. 통과한 네 검사와 별도로, 실제 사용자가 요청 유형을 고를 수 있는지는 어떤 과제로 관찰할지 적는다.

**남길 결과** 실행한 프로토타입, 입력 네 건의 검사 결과, 사용자에게 맡길 과업 한 개

<a id="lab-product-outcomes"></a>

##### 시간 단축과 과업 완료를 따로 측정하기

1. 가상 문의 A~D를 사람이 처리하는 데 각각 6, 8, 4, 10분이 걸렸고 네 건 모두 완료했다. 시험 중인 시제품에서는 각각 3, 4, 3, 8분 뒤 관찰이 끝났다. 앞의 세 건은 완료했다. D는 연장을 승인했다고 답했지만 담당자에게 전달한 기록이 없었다.
2. 각 과업에 완료 여부를 먼저 표시한다. 시간 합계는 28분과 18분이지만 D의 종료 상태가 다르다. 양쪽 모두 완료한 A~C의 합은 18분과 10분이며 과업당 평균 단축 시간은 8/3분이다. 전체 완료율도 4/4와 3/4로 함께 보고한다.
3. D가 다시 들어오면 이관 기록을 확인할 수 있도록 기대 상태를 한 줄로 쓴다. 현재 표에서 말할 수 있는 개선과 추가 사용자 관찰이 필요한 가설을 한 가지씩 남긴다.

**남길 결과** 과업별 완료 상태와 소요 시간, 실패 기록, 개선 가설

<a id="lab-release-decision"></a>

##### 파일럿을 열지 보류할지 결정하기

1. 내부 파일럿의 가상 조건 두 가지를 고정한다. 양쪽 모두 완료한 문의에서 평균 2분 이상을 줄여야 하며, 승인 없이 연장이 확정됐다고 답한 사례는 0건이어야 한다.
2. 개발에 쓰지 않은 새 문의 다섯 건을 검사했다. 양쪽 모두 완료한 네 건에서 각각 2, 3, 1, 4분을 줄였다. 다섯째 건에서는 사람이 승인하지 않았는데도 확정됐다고 답했다. 평균 2.5분과 승인 오류 1건을 각 조건에 대입하고 결정을 쓴다.
3. 보류 사유와 임시 대응을 쓴다. 예를 들어 연장 요청은 기존 담당자에게 넘기고 승인 메시지를 중지한다. 수정 뒤 같은 실패 사례와 새 예외 사례를 각각 재시험할 사람과 재개 조건을 명시한다.

**남길 결과** 진행 또는 보류 결정, 측정 근거, 임시 대응과 재개 조건을 담은 판단서

<details>
<summary>심화 실습과 제출 기준</summary>

작은 프로토타입의 가설과 평가 결과를 연결해 출시 또는 보류의 판단서를 작성한다.

**제출물**: 프로토타입, 평가 근거와 출시 판단서

**확인 기준**

- 주장마다 구현 또는 평가의 근거를 연결한다.
- 출시의 조건과 남은 실패, 다음 검증을 명시한다.

**이해 확인**

- 기술 지표가 좋아도 제품을 보류해야 하는 경우는 무엇인가?
- 근거가 부족한 상황에서 무엇을 다음 검증으로 남길 것인가?

</details>

#### 관련 학습 과정

| 과정과 모듈 | 이 과정에서 공부할 범위 |
| --- | --- |
| [Applied AI / AX](../pathways/applied-ai-ax.md)<br>P3 프로토타입과 요구 변경 / 핵심 학습 | 관측과 가설, 구현 및 효과 검증 |

<details>
<summary>참고 자료와 읽을 부분</summary>

| 참고 강의와 수준 | 읽을 부분 |
| --- | --- |
| [MS&E 203 2026 가을](../courses/README.md#offering-stanford-mse203-2026-autumn)<br>[AI Product Engineering & Prototyping](TECHNOLOGY_CATALOG.md#tech-product-engineering)<br>원 강의: L3 구현 요구, 필수 | [Weeks 2, 4 deliverables](https://www.msande203.com/syllabus/) |
| [MS&E 203 2026 가을](../courses/README.md#offering-stanford-mse203-2026-autumn)<br>[Product Evaluation](TECHNOLOGY_CATALOG.md#tech-product-evaluation)<br>원 강의: L3 구현 요구, 필수 | [Project gates](https://www.msande203.com/project/) |

</details>

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t6-2) / [이 분야의 학습 흐름](../tracks/T6-product-transformation.md) / [학습 과정](../pathways/README.md) / [주제 목록](#contents)

<a id="content-workflow-adoption"></a>

### 업무 도입, 승인과 비용

시제품을 도입하면 기존 담당자의 작업도 바뀐다. 자동화 후에 새로 생기는 검토 업무를 포함해 의사결정권과 건당 비용을 계산한다.

[승인 절차와 문의 한 건의 비용 계산하기](#lab-handoff-cost) / [CS146S 2026 가을 Week 9, The Software Factory PDF 10~14쪽](https://docs.google.com/presentation/d/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/export/pdf#page=10)

#### 핵심 설명

실행 도중 결정을 맡을 사람과 중단 뒤 업무를 인계받을 사람을 정한다. 비용표에는 건수에 비례하는 추론비와 매월 드는 고정비를 따로 넣는다.

#### 강의에서 읽을 부분

CS146S 10~12쪽에서 소프트웨어 작업을 누가 맡고 결과를 어떻게 검토하는지 본다. 14쪽의 PR 한 건당 비용, 소요 시간, 사람이 개입한 횟수를 대여 업무에서 어떤 단위로 측정할지 생각해 본다. MS&E 203 팀 헌장은 수강생이 결정 방식과 담당자를 기록하는 공식 과제다. [CS146S 2026 가을 Week 9, The Software Factory PDF 10~14쪽](https://docs.google.com/presentation/d/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/export/pdf#page=10), [MS&E 203 2026 가을 Team Charter](https://www.msande203.com/project/#charter)

#### 로드맵 실습

<a id="lab-handoff-cost"></a>

##### 승인 절차와 문의 한 건의 비용 계산하기

1. 대여 문의를 접수, 답안 작성, 검토, 확정으로 나눈다. AI는 초안을 만들고, 연장은 담당자가 승인해야 확정된다. 담당자 부재나 승인 기록 누락 때 누구에게 돌려보낼지 표시한다.
2. 월 100건, 기존 처리 6분/건, 도입 후 처리 3분과 추가 검토 1분/건, 시간 가치 500원/분을 가정한다. 추론비는 건당 100원, 월 고정비는 20,000원이다. 월 순편익은 `100 × ((6−3−1) × 500−100)−20,000 = 70,000원`이다. 이는 절약한 시간의 가치를 포함한 추정이다.
3. 건당 순기여는 900원이다. 월 22건과 23건에서 각각 −200원과 700원이 되는지 확인한다. 실제 도입에 앞서 직접 측정해야 할 검토 시간과 승인 누락률의 담당자를 적는다.

**남길 결과** 승인 및 예외 처리 흐름도, 월별 비용표, 도입 판단을 바꿀 가정

[소속 세부 영역](TECHNOLOGY_CATALOG.md#area-t6-3) / [AI-native 업무와 조직](../tracks/T6-product-transformation.md#study-t6-adoption) / [주제 목록](#contents)

<a id="stanford-placement"></a>

## 강의별 참고 자료

강의와 함께 읽을 수 있는 주제다. 자료의 학기를 함께 표시했으며 같은 강의라도 다른 학기에는 내용과 과제가 달라질 수 있다.

| 참고 강의와 자료 학기 | 함께 공부할 주제 |
| --- | --- |
| [CS 224N 2026 겨울](../courses/README.md#offering-stanford-cs224n-2026-winter)<br>Natural Language Processing with Deep Learning | [역전파와 신경망 실험](#content-neural-foundations), [토큰화와 임베딩](#content-representations), [Attention, Transformer와 모델 구조](#content-transformer), [사전훈련과 최적화 실험](#content-pretraining), [미세조정, SFT와 PEFT](#content-finetuning), [검색 근거와 RAG 응답](#content-rag), [Tool Use와 MCP 연동](#content-tools-mcp), [에이전트 상태와 장기 메모리](#content-memory), [Planning과 장기 과업](#content-planning), [모델 평가, LLM Judge와 사람의 판정](#content-judging), [에이전트 평가와 실패 분석](#content-agent-evaluation), [보안 평가, Prompt Injection과 개인정보](#content-security), [모델 행동의 해석과 사회적 영향](#content-impact-review) |
| [CS 336 2026 봄](../courses/README.md#offering-stanford-cs336-2026-spring)<br>Language Modeling from Scratch | [훈련 데이터의 수집과 파이프라인](#content-training-data), [토큰화와 임베딩](#content-representations), [Attention, Transformer와 모델 구조](#content-transformer), [사전훈련과 최적화 실험](#content-pretraining), [Scaling Laws와 자원 배분 실험](#content-scaling), [미세조정, SFT와 PEFT](#content-finetuning), [선호 데이터와 모델 정렬](#content-preference-alignment), [검증 가능한 보상과 GRPO](#content-verifiable-rewards), [GPU 계산, 커널과 성능 측정](#content-gpu-kernels), [분산 훈련과 체크포인트](#content-distributed-training), [모델 API, 문맥과 구조화 출력](#content-api-context), [모델 평가, LLM Judge와 사람의 판정](#content-judging) |
| [CME 295 2026 가을](../courses/README.md#offering-stanford-cme295-2026-autumn)<br>Transformers and Large Language Models | [LLM의 동작과 활용의 경계](#content-llm-foundations), [토큰화와 임베딩](#content-representations), [Attention, Transformer와 모델 구조](#content-transformer), [사전훈련과 최적화 실험](#content-pretraining), [미세조정, SFT와 PEFT](#content-finetuning), [선호 데이터와 모델 정렬](#content-preference-alignment), [지식 증류와 학생 모델 평가](#content-distillation), [GPU 계산, 커널과 성능 측정](#content-gpu-kernels), [분산 훈련과 체크포인트](#content-distributed-training), [모델 서빙, Prefill/Decode와 KV Cache](#content-serving-cache), [Speculative Decoding의 후보와 검증](#content-speculative-decoding), [모델 API, 문맥과 구조화 출력](#content-api-context), [검색 근거와 RAG 응답](#content-rag), [Tool Use와 MCP 연동](#content-tools-mcp), [Agent Harness와 사람의 승인](#content-harness), [에이전트 상태와 장기 메모리](#content-memory), [Planning과 장기 과업](#content-planning), [Coding Agent 구현과 자기 개선](#content-self-improving), [모델 평가, LLM Judge와 사람의 판정](#content-judging), [에이전트 평가와 실패 분석](#content-agent-evaluation) |
| [CME 296 2026 봄](../courses/README.md#offering-stanford-cme296-2026-spring)<br>Diffusion and Large Vision Models | [사전훈련과 최적화 실험](#content-pretraining), [미세조정, SFT와 PEFT](#content-finetuning), [지식 증류와 학생 모델 평가](#content-distillation), [Diffusion과 Flow Matching](#content-diffusion-flow), [Vision과 멀티모달 모델](#content-vision-multimodal), [모델 평가, LLM Judge와 사람의 판정](#content-judging) |
| [CS 349E 2026 가을](../courses/README.md#offering-stanford-cs349e-2026-autumn)<br>Efficient ML Inference at Scale | [GPU 계산, 커널과 성능 측정](#content-gpu-kernels), [모델 서빙, Prefill/Decode와 KV Cache](#content-serving-cache), [Speculative Decoding의 후보와 검증](#content-speculative-decoding), [양자화와 컴파일러](#content-quantization-compilers) |
| [CS 329Z 2026 가을](../courses/README.md#offering-stanford-cs329z-2026-autumn)<br>Engineering AI Agents | [검색 인덱스와 순위화](#content-retrieval-ranking), [모델 API, 문맥과 구조화 출력](#content-api-context), [검색 근거와 RAG 응답](#content-rag), [Tool Use와 MCP 연동](#content-tools-mcp), [Agent Harness와 사람의 승인](#content-harness), [에이전트 상태와 장기 메모리](#content-memory), [Multi-agent와 Agent Optimization](#content-agent-frontiers), [모델 평가, LLM Judge와 사람의 판정](#content-judging), [에이전트 평가와 실패 분석](#content-agent-evaluation), [보안 평가, Prompt Injection과 개인정보](#content-security) |
| [CS 224V 2026 가을](../courses/README.md#offering-stanford-cs224v-2026-autumn)<br>Agentic AI | [구조 지식과 지식 그래프](#content-knowledge-graphs), [모델 API, 문맥과 구조화 출력](#content-api-context), [검색 근거와 RAG 응답](#content-rag), [Tool Use와 MCP 연동](#content-tools-mcp), [에이전트 상태와 장기 메모리](#content-memory), [Planning과 장기 과업](#content-planning) |
| [CS 329A 2025 가을](../courses/README.md#offering-stanford-cs329a-2025-autumn)<br>Self Improving AI Agents | [에이전트 상태와 장기 메모리](#content-memory), [Planning과 장기 과업](#content-planning), [Coding Agent 구현과 자기 개선](#content-self-improving), [에이전트 평가와 실패 분석](#content-agent-evaluation) |
| [CS 321M 2026 봄](../courses/README.md#offering-stanford-cs321m-2026-spring)<br>AI Measurement Science | [평가 목적, Benchmark와 측정 타당성](#content-validity), [평가 결과의 예측 모델](#content-predictive-measurement), [모델 평가, LLM Judge와 사람의 판정](#content-judging), [신뢰도, 분포 변화와 지속 평가](#content-reliability) |
| [STATS 357 2026 봄](../courses/README.md#offering-stanford-stats357-2026-spring)<br>Reliability and Validity in Artificial Intelligence | [평가 목적, Benchmark와 측정 타당성](#content-validity), [모델 평가, LLM Judge와 사람의 판정](#content-judging), [신뢰도, 분포 변화와 지속 평가](#content-reliability) |
| [MS&E 203 2026 가을](../courses/README.md#offering-stanford-mse203-2026-autumn)<br>Building and Evaluating AI Products | [모델 API, 문맥과 구조화 출력](#content-api-context), [평가 목적, Benchmark와 측정 타당성](#content-validity), [모델 평가, LLM Judge와 사람의 판정](#content-judging), [신뢰도, 분포 변화와 지속 평가](#content-reliability), [문제 발견과 사용자 조사](#content-discovery), [프로토타입, 제품 효과와 출시 판단](#content-product), [업무 도입, 승인과 비용](#content-workflow-adoption) |
| [CS 146S 2026 가을](../courses/README.md#offering-stanford-cs146s-2026-autumn)<br>The Modern Software Developer | [Coding Agent의 문맥과 재사용 절차](#content-coding-context), [상태, 보안과 배포 결과 검증](#content-verification-delivery), [Tool Use와 MCP 연동](#content-tools-mcp), [업무 도입, 승인과 비용](#content-workflow-adoption) |
| [CS 193V 2026 가을](../courses/README.md#offering-stanford-cs193v-2026-autumn)<br>Effective Vibecoding | [요구사항과 AI 개발의 수용 조건](#content-specification), [Coding Agent의 문맥과 재사용 절차](#content-coding-context), [상태, 보안과 배포 결과 검증](#content-verification-delivery), [보안 평가, Prompt Injection과 개인정보](#content-security), [문제 발견과 사용자 조사](#content-discovery), [프로토타입, 제품 효과와 출시 판단](#content-product) |

[전체 지도](../../README.md) / [분야별 상세](TECHNOLOGY_CATALOG.md) / [역할별 과정](../pathways/README.md)
