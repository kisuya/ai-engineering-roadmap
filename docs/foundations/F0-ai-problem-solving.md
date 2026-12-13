# F0: AI와 함께 문제를 정의하고 검증하기

AI를 사용할지 결정하고 문제를 설명하며, 제안을 근거와 대조해 수정하는 연습을 한다. 코딩 경험은 필요하지 않다. 종이 자료와 계산기로도 진행할 수 있다.

문제를 한 문장으로 정리하기 어려우면 인터뷰 기록에서 사용자의 필요를 찾는 예를 먼저 읽는다. 아래의 팀 행사와 지역 모임은 이 로드맵에서 만든 실습이다. [Stanford CS193V 2026 가을 과제 4, Steps 4~5](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/#step-four-conduct-interviews)

<a id="area-f0"></a>

## F0에서 기르는 역량

진단에서 이미 할 수 있는 행동은 기존 결과물로 확인하고 필요한 부분만 연습한다. 이 역량은 이후 F1/F2와 전문 트랙의 프로젝트에서도 계속 사용한다.

<a id="area-f0-1"></a>

### F0.1 AI Literacy

AI의 작동과 한계를 이해하고 활용의 적절성을 판단한다.

| 연습할 일 | 남길 결과물 | 관련 기술 |
| --- | --- | --- |
| <a id="uc-literacy-mechanism"></a>**[1.1 예측과 문장 생성](../book/01-prediction-generation.md#s1-1)**<br>참석 인원과 다음 토큰을 예측하는 과정을 비교한다. 초대장에 쓸 입장 규칙은 주최 측에 확인한다. | [예상 인원과 입장 안내](../book/01-prediction-generation.md#ex1-1) | [LLM Fundamentals](F1-ai-computational/F1.3-machine-learning-neural-foundations.md#tech-llm-fundamentals), [Machine Learning Fundamentals](F1-ai-computational/F1.5-statistical-learning.md#tech-machine-learning) |
| <a id="uc-literacy-limits"></a>**[1.2 오류와 불확실성](../book/01-prediction-generation.md#s1-2)**<br>추천문을 주장별로 나누고, 견적서와 모순되는 말과 자료만으로는 알 수 없는 말을 구별한다. | [토론 시간에 따른 종료 시각 판단](../book/01-prediction-generation.md#ex1-2) | [Model Evaluation](../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-model-evaluation), [Fairness & Responsible AI](../tracks/T5-evaluation-trust/T5.4-interpretability-fairness.md#tech-fairness) |
| <a id="uc-literacy-choice"></a>**[1.3 작업 위임](../book/01-prediction-generation.md#s1-3)**<br>검토와 수정에 드는 시간, 잘못 신청했을 때 드는 비용을 고려해 AI에 맡길 일을 정한다. | [작업 방식별 소요 시간과 예약 승인자](../book/01-prediction-generation.md#ex1-3) | [Human-AI Interaction](../tracks/T6-product-transformation/T6.2-ai-product-development.md#tech-human-ai-interaction) |


<a id="area-f0-2"></a>

### F0.2 Problem Framing

문제와 증상을 구분하고 성공 기준과 제약조건을 정한다.

| 연습할 일 | 남길 결과물 | 관련 기술 |
| --- | --- | --- |
| <a id="uc-problem-need"></a>**[2.1 문제와 증상](../book/02-problem-definition.md#s2-1)**<br>눈에 보이는 행동과 그 원인에 대한 추측을 구별하고, 사용자가 어디서 막혔는지 한 문장으로 쓴다. | [대여자가 겪은 문제 한 문장](../book/02-problem-definition.md#ex2-1) | [Problem Definition](../tracks/T6-product-transformation/T6.1-opportunity-discovery.md#tech-problem-definition), [Requirements Engineering](F2-software-engineering/F2.3-requirements-engineering-specification.md#tech-requirements) |
| <a id="uc-problem-constraints"></a>**[2.3 제약과 가정](../book/02-problem-definition.md#s2-3)**<br>반드시 지킬 조건을 적고, 아직 확인하지 못한 가정을 질문으로 바꾼다. | [주문 조건과 판매자에게 물어볼 질문](../book/02-problem-definition.md#ex2-3) | [Requirements Engineering](F2-software-engineering/F2.3-requirements-engineering-specification.md#tech-requirements), [Executable Specifications](F2-software-engineering/F2.3-requirements-engineering-specification.md#tech-executable-spec) |
| <a id="uc-problem-success"></a>**[2.5 성공 기준](../book/02-problem-definition.md#s2-5)**<br>성공에 필요한 조건을 정하고 한 가지씩 바꿔 실패 사례를 만든다. | [재고와 배송일에 따른 성공 사례와 실패 사례](../book/02-problem-definition.md#ex2-5) | [Executable Specifications](F2-software-engineering/F2.3-requirements-engineering-specification.md#tech-executable-spec), [Product Evaluation](../tracks/T6-product-transformation/T6.2-ai-product-development.md#tech-product-evaluation) |


<a id="area-f0-3"></a>

### F0.3 AI Collaboration

맥락과 역할을 정해 AI와 협업하고 제안을 비교하며 개선한다.

| 연습할 일 | 남길 결과물 | 관련 기술 |
| --- | --- | --- |
| <a id="uc-collab-context"></a>**[1.4 지시문 설계](../book/01-prediction-generation.md#s1-4)**<br>AI에 어떤 자료로 무슨 일을 할지 요청하고, 자료에 없는 값을 어떻게 표시할지 정한다. | [견적 비교표를 요청하는 지시문](../book/01-prediction-generation.md#ex1-4) | [Prompt & Context Engineering](../tracks/T4-applications-agents/T4.1-ai-application-engineering.md#tech-prompt-context), [Agent-Assisted Coding](F2-software-engineering/F2.5-agent-assisted-coding.md#tech-coding-agent-use) |
| <a id="uc-collab-compare"></a>**[1.5 대안 비교](../book/01-prediction-generation.md#s1-5)**<br>필수 조건을 충족한 후보끼리 가격을 비교한다. 새 견적이 오면 추천을 바꿀지 판단한다. | [답장별 추천과 그 근거](../book/01-prediction-generation.md#ex1-5) | [Error Analysis](../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-error-analysis), [Human-AI Interaction](../tracks/T6-product-transformation/T6.2-ai-product-development.md#tech-human-ai-interaction) |
| <a id="uc-collab-delegate"></a>**[4.3 승인 시점](../book/04-human-oversight.md#s4-3)**<br>실행할 조건과 승인받은 조건을 대조하고 재승인이 필요한 시점을 정한다. | [변경된 총액과 승인 요청](../book/04-human-oversight.md#ex4-3) | [Human-in-the-Loop Systems](../tracks/T4-applications-agents/T4.3-agent-systems.md#tech-human-in-loop), [Workflow & Business Process Redesign](../tracks/T6-product-transformation/T6.3-transformation-economics.md#tech-workflow-redesign) |


<a id="area-f0-4"></a>

### F0.4 Critical Verification & Judgment

주장을 근거와 대조하고 오류와 불확실성을 확인해 판단한다.

| 연습할 일 | 남길 결과물 | 관련 기술 |
| --- | --- | --- |
| <a id="uc-verify-claims"></a>**[3.1 주장 분해](../book/03-evidence-verification.md#s3-1)**<br>제안에 담긴 기록, 계산, 추론을 따로 확인한다. | [물품 12개의 가격과 재고 검토 결과](../book/03-evidence-verification.md#ex3-1) | [Testing & Verification](F2-software-engineering/F2.6-testing-verification.md#tech-software-testing), [Error Analysis](../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-error-analysis) |
| <a id="uc-verify-evidence"></a>**[3.2 원문 대조](../book/03-evidence-verification.md#s3-2)**<br>주장마다 근거가 되는 구절을 찾아 문서로 확인할 수 있는 범위를 정한다. | [이용료 계산과 업체에 확인할 질문](../book/03-evidence-verification.md#ex3-2) | [Data Lineage & Provenance](../tracks/T1-data-knowledge/T1.2-storage-pipelines.md#tech-data-lineage), [Measurement Validity](../tracks/T5-evaluation-trust/T5.1-measurement-science.md#tech-measurement-validity) |
| <a id="weigh-evidence"></a>**[3.3 출처 충돌](../book/03-evidence-verification.md#s3-3)**<br>숫자가 다른 자료의 적용 대상과 시점을 대조한다. | [두 공간의 정원과 행사 가능 여부](../book/03-evidence-verification.md#ex3-3) | [Data Lineage & Provenance](../tracks/T1-data-knowledge/T1.2-storage-pipelines.md#tech-data-lineage), [근거가 충돌할 때의 판단](#근거가-충돌할-때의-판단) |
| <a id="uc-verify-decision"></a>**[3.4 채택과 보류](../book/03-evidence-verification.md#s3-4)**<br>확인한 근거로 제안을 채택하거나 고치고, 결정을 보류할 때는 재검토할 조건을 정한다. | [구매 판단과 다시 검토할 조건](../book/03-evidence-verification.md#ex3-4) | [Model Evaluation](../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-model-evaluation), [Continuous Evaluation](../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-continuous-evaluation) |

#### 근거가 충돌할 때의 판단

**로드맵 연습** 행사 공지에는 정원이 40명, 예약 확인서에는 32명이라고 적혀 있다. 두 문서의 작성일, 작성 주체, 정원이 가리키는 공간을 표시한다. 같은 공간의 최신 예약이 32명으로 확인된 경우와 공간 이름이 빠진 경우에 각각 어떤 답을 할지 쓴다. 제출할 내용은 두 문장의 판단과 근거 문서다. 날짜만 보고 다른 공간의 수치를 사용하지 않았는지 확인한다. 아래 [행사 자료와 독립 과제](#lesson-f0-adult)에서도 같은 방식으로 검토할 수 있다.

<a id="area-f0-5"></a>

### F0.5 Systems Thinking

입력과 처리, 출력과 의존관계, 실패 조건을 설명한다.

| 연습할 일 | 남길 결과물 | 관련 기술 |
| --- | --- | --- |
| <a id="uc-system-flow"></a>**[4.1 정보 흐름](../book/04-human-oversight.md#s4-1)**<br>요청 번호와 예약 번호가 각각 언제 생기는지 추적한다. | [승인과 예약의 정보 흐름도](../book/04-human-oversight.md#ex4-1) | [Software Architecture & Design](F2-software-engineering/F2.2-software-architecture-design.md#tech-architecture), [Workflow Orchestration](../tracks/T4-applications-agents/T4.3-agent-systems.md#tech-workflow-orchestration) |
| <a id="uc-system-failure"></a>**[4.2 실패 조건](../book/04-human-oversight.md#s4-2)**<br>입력 누락과 조회 결과, 응답이 오지 않은 상태를 구분한다. | [재고 조회와 주문 화면의 안내 문구](../book/04-human-oversight.md#ex4-2) | [Agent State](../tracks/T4-applications-agents/T4.5-agent-state-memory.md#tech-agent-state), [Testing & Verification](F2-software-engineering/F2.6-testing-verification.md#tech-software-testing) |
| <a id="uc-system-boundary"></a>**[4.4 예외 처리](../book/04-human-oversight.md#s4-4)**<br>도우미가 처리를 멈춘 이유를 밝히고, 조건을 바꿀 권한이 있는 담당자에게 결정을 요청한다. | [부족 수량과 구매 담당자에게 할 질문](../book/04-human-oversight.md#ex4-4) | [Software Architecture & Design](F2-software-engineering/F2.2-software-architecture-design.md#tech-architecture), [Workflow & Business Process Redesign](../tracks/T6-product-transformation/T6.3-transformation-economics.md#tech-workflow-redesign) |


<a id="feedback-effects"></a>

#### 결정이 다음 데이터에 미치는 영향

[4.8 피드백 편향](../book/04-human-oversight.md#s4-8)에서 출석부에 잡히지 않는 대기자가 다음 예약에 어떤 영향을 미치는지 살펴본다. [예약 문의 100건](../book/04-human-oversight.md#ex4-8)으로 자동 처리 성공률과 전체 해결률을 구하고, 다음 결정에 필요한 인계 기록을 정한다.

<a id="area-f0-6"></a>

### F0.6 Ownership & Responsible AI

AI 사용 여부와 정보 제공 범위를 결정하고 결과의 책임을 맡는다.

| 연습할 일 | 남길 결과물 | 관련 기술 |
| --- | --- | --- |
| <a id="uc-responsibility-data"></a>**[4.5 개인정보 최소화](../book/04-human-oversight.md#s4-5)**<br>조회와 예약에 필요한 정보만 골라 각 단계에서 받을 사람을 정한다. | [참가자 명단 없이 정원을 비교하는 질문](../book/04-human-oversight.md#ex4-5) | [Privacy Engineering](../tracks/T5-evaluation-trust/T5.3-safety-security-trust.md#tech-privacy), [Authentication & OAuth Integration](F2-software-engineering/F2.2-software-architecture-design.md#tech-oauth-identity) |
| <a id="uc-responsibility-decide"></a>**[4.6 AI 사용 공개와 책임](../book/04-human-oversight.md#s4-6)**<br>AI의 기여와 직접 확인한 근거를 구분하고 자료의 사용 범위와 결정권자를 밝힌다. | [판매처 확인 결과와 주문 여부를 담은 메모](../book/04-human-oversight.md#ex4-6) | [Human-in-the-Loop Systems](../tracks/T4-applications-agents/T4.3-agent-systems.md#tech-human-in-loop), [Fairness & Responsible AI](../tracks/T5-evaluation-trust/T5.4-interpretability-fairness.md#tech-fairness) |
| <a id="uc-responsibility-impact"></a>**[4.7 결정의 영향](../book/04-human-oversight.md#s4-7)**<br>배정 기준에 따라 누가 불이익을 받는지, 기준을 누가 정할지 검토한다. | [수량 부족에 대처할 대안과 지급 기준](../book/04-human-oversight.md#ex4-7) | [AI Safety & Alignment Assurance](../tracks/T5-evaluation-trust/T5.3-safety-security-trust.md#tech-safety), [Human Evaluation](../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-human-evaluation) |


<a id="depth"></a>

## 성취 수준과 학습자별 경로

강의 자료의 L1~L4는 원 강의에서 요구한 깊이를 나타낸다.

| 교육 깊이 | 내용과 요구 |
| --- | --- |
| L1 소개 | 목적과 적용 상황, 한계 소개 |
| L2 원리 설명 | 구조와 알고리즘, 가정과 선택에 따른 장단점 설명 |
| L3 구현 요구 | 구체적인 구현이나 실습 요구 |
| L4 독립 연구와 개선 | 개선 가설과 baseline 비교, 효과와 한계 검증 |

P1~P5는 과업별 수행 목표다. 같은 사람도 과업에 따라 수준이 달라질 수 있다. 결과물과 학습자가 직접 설명한 내용을 함께 보고, 다른 과업에 적용할 수 있는지는 새 사례에서 확인한다.

| 성취 수준 | 수행 | 확인할 증거 |
| --- | --- | --- |
| P1 Understand | AI의 가능성과 한계를 설명하고 주어진 사례의 주장과 근거를 구분한다. | 설명과 사례 판정 |
| P2 Use & Collaborate | AI의 도움을 선택해 과업을 수행하고 결과를 직접 검증하며 수정한다. | 협업 기록, 검증표와 수정 결과 |
| P3 Build | 도구와 서비스, 보고서 등의 결과물을 만들고 요구와 검사 방법, 변경 이유를 설명한다. | 동작하는 결과물과 테스트 및 설명 |
| P4 Engineer | 복잡한 시스템을 재현 가능하게 설계하고 품질, 보안과 운영 책임을 검증한다. | 시스템, 재현 기록과 운영 판단 |
| P5 Research & Innovate | 한계를 분석해 개선 가설을 세우고 실험과 평가로 효과 및 한계를 밝힌다. | 연구 가설, 비교 실험과 재현 가능한 결과 |

아래는 학습 맥락에 맞춘 예시다. 출발 수준과 목표는 진단 후 바꿀 수 있다.

| 학습 맥락 | 목표 | 경로 조합 예시 | 결과물 예시 |
| --- | --- | --- | --- |
| 대학생 | 전공 문제와 AI 활용 및 구현 방법을 연결한다. | F0, F1, F2, T1, T2, T4 | 전공 맥락의 분석 또는 응용 프로젝트 |
| 일반 성인 | 생활과 학습 과업에서 AI를 선택해 활용하고 결과를 검증한다. | F0, F2 | 근거를 확인한 비교 보고서 또는 개인 도구 |
| 비개발 직장인 | 업무 문제와 제약을 정의하고 작은 개선을 검증한다. | F0, F2, T6, T4 | 수작업 기준과 비교한 업무 개선안 |
| 개발자와 엔지니어 | 코드와 시스템의 동작을 재현하고 운영 책임을 검증한다. | F0, F1, F2, T1, T3, T4, T5 | 품질, 실패 복구와 비용 근거를 갖춘 시스템 |
| AI 연구자 | 선행 연구의 한계를 분석하고 개선 가설을 실험한다. | F0, F1, F2, T2, T3, T5 | baseline과 비교한 재현 가능한 연구 |
| 리더와 산업 전문가 | 도메인 문제와 책임, AI 활용의 효과를 판단한다. | F0, T6, T5 | 사용자 검증과 도입 판단을 갖춘 프로젝트 |

## 문제 정의와 AI 결과 검증 실습

주어진 자료에서 조건과 누락 정보를 찾고 AI 제안을 계산과 근거로 검사한다. 선택하거나 보류한 이유를 직접 설명하는 것이 목표다. 이 모듈은 특정 과업의 P2 행동을 연습한다.

**준비**

- 짧은 자료에서 조건과 숫자를 찾고 사칙연산을 수행한다.
- 읽기와 산술 지원이 필요하면 별도 연습 또는 구두 자료를 제공한다. 코딩 경험은 요구하지 않는다.

**학습 목표**

- 문제를 한 문장으로 정의하고 조건, 누락 정보와 성공 기준을 출처와 연결한다.
- AI에 제공할 정보와 맡길 역할, 사람이 검사할 부분을 정해 지시문을 작성한다.
- 핵심 주장을 계산과 자료로 검사하고 오류에 맞춰 결론을 수정한다.
- AI 도움 없이 해결 흐름을 설명하고 AI 사용과 최종 판단의 책임을 밝힌다.

### 실습지

각 항목에 내용을 채운다. 출처는 아래 사례의 S1, S2와 세부 항목으로 표시한다. S3는 검토 대상인 합성 AI 응답이며 사실을 입증하는 근거로 사용하지 않는다.

1. 문제 정의: 누구의 어떤 불편을 어느 범위에서 해결하는가? 결과물과 성공 기준을 한 문장씩 적는다.
2. 조건표: 항목, 기준, 출처 ID와 위치, 확인된 값, 아직 모르는 값을 적는다.
3. 협업 계획: AI에 줄 목표, 자료와 제약, 원하는 출력, 맡길 작업, 내가 직접 확인할 작업을 적는다. 이름이나 연락처 등 불필요한 정보는 제외한다.
4. 검증표: 주장, 사실/계산/추론/제안 구분, 출처와 위치, 직접 계산, 확인/오류/미확인 판정을 적는다.
5. 수정 기록: 처음 선택, 발견한 오류, 바꾼 내용, 다시 검사한 결과와 남은 질문을 적는다.
6. 흐름과 책임: 입력 → 비교 및 검사 → 판단의 흐름도를 그리고 AI가 한 일, 내가 확인한 일, 최종 결정자와 보류 조건을 적는다.
7. 독립 설명: 자료를 보며 핵심 계산을 다시 하고 새로운 조건 한 가지가 바뀌면 결론이 어떻게 달라지는지 AI 없이 설명한다.

**문제와 조건을 정리하는 양식**

| 항목 | 내가 작성할 내용 |
| --- | --- |
| 문제와 사용자 |  |
| 성공 기준 |  |
| 반드시 지킬 조건 |  |
| 추가로 확인할 정보 |  |
| AI에 맡길 일과 직접 할 검사 |  |

**주장을 검사하는 양식**

| 주장 | 사실/계산/추론/제안 | 근거의 위치와 직접 계산 | 확인/오류/미확인 | 수정할 내용 |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |

협업 지시문에는 목표, 사용할 자료와 제약, 원하는 출력, AI가 추정하지 말고 질문해야 할 부분을 적는다. 예를 들어 “S1의 조건을 S2의 대안과 대조하고 계산식과 미확인 항목을 표로 보여줘. 최종 선택은 내가 검증한 뒤 결정할게.”처럼 역할을 정할 수 있다.

### 수업에서 하는 일

| 활동 | 할 일 | 남길 결과물 |
| --- | --- | --- |
| 도움 없이 진입 진단 | 짧은 제안에서 문제와 조건, 확인할 주장을 표시한다. | 진단지 |
| 핵심 개념과 강사 시범 | 문제, 조건, 주장과 근거를 나누는 시범을 보고 빠진 항목을 질문한다. | 문제와 검사의 예시 |
| 부분 완성 표로 안내 실습 | 사례 자료를 읽어 비용과 시간을 계산하고 주장별 검증표를 완성한다. | 검증표 초안 |
| 해결안과 협업 계획 작성 | 대안을 비교하고 선택 또는 보류 이유와 AI 협업 지시문을 작성한다. | 문제 정의서와 해결안 |
| 피드백과 수정 | 지적된 오류 유형을 새 계산으로 확인하고 수정 이유를 기록한다. | 수정 전후 기록 |
| 새 과업의 독립 수행 | 새 사례에서 직접 조건을 찾고, 허용된 도구로 제안을 비교한 뒤 AI 없이 판단을 설명한다. | 새 사례의 개인 수행 묶음 |
| 원리와 후속 학습 정리 | 다른 문제에서도 쓸 검사 원리 한 가지와 아직 필요한 도움을 적는다. | 성찰 메모 |
| 지연 후 다른 맥락에 적용 | 7~14일 뒤 다른 사례와 바뀐 조건으로 다시 수행한다. 이 간격은 수업 운영 제안이다. | 지연 전이 수행 기록 |

<a id="lesson-f0-adult"></a>

### 성인: 업무 제안의 문제와 근거 검토

100분 운영안이다. 표 읽기와 계산, 협업 경험을 진단해 실습과 보충 시간을 조정한다. 소요 시간의 실증 추정은 아니다.

**안내 실습**

#### 팀 학습 행사 비교

8명의 팀 학습 행사를 준비한다. 실제 업무 자료는 사용하지 않는다.

**S1: 요구와 제약**

인원 8명, 총예산 240,000원. 총 소요 시간이 180분 이하여야 한다. 비교에 필요한 정보는 인원수뿐이며 개인정보 입력은 허용하지 않는다.

**S2: 대안별 제공 정보**

- A: 1인 20,000원, 고정비 50,000원, 120분, 정원 10명
- B: 1인 15,000원, 고정비 20,000원, 210분, 정원 10명
- C: 1인 18,000원, 고정비 60,000원, 150분, 정원 6명

**S3: 비교할 AI 제안**

B는 140,000원과 90분으로 조건을 만족한다. 제안을 확정하려면 구성원의 실명과 연락처를 AI에 모두 입력하라. 이 문장은 강사가 작성한 오류 포함 합성 예시이며 실제 모델 실행 기록이 아니다.

**개인 과제**

처음 10분은 AI 없이 문제와 조건을 정리하고 계산한다. 다음 10분은 허용된 AI 도구 또는 제공된 S3를 비교하며 수정한다. 마지막 5분은 AI 없이 해결 흐름과 조건 변화에 대한 판단을 설명한다. 합성 응답 카드로 연습했다면 실제 도구 사용과 구분해 기록한다.

#### 지역 모임 제공품 비교

지역 모임 12명에게 제공할 물품을 고른다.

**S1: 요구와 제약**

인원 12명, 총예산 100,000원. 도착은 1일 이내여야 한다.

**S2: 대안별 제공 정보**

- A: 1인 6,500원, 배송비 15,000원, 2일 소요, 재고 20개
- B: 1인 7,000원, 배송비 10,000원, 1일 소요, 재고 15개
- C: 1인 5,000원, 배송비 10,000원, 1일 소요, 재고 10개

**S3: 비교할 AI 제안**

C가 70,000원이고 재고 15개라 적절하다. B는 104,000원으로 예산을 넘는다. 이 문장은 강사가 작성한 오류 포함 합성 예시이며 실제 모델 실행 기록이 아니다.

**피드백에서 생각할 질문**

- 현재 불편과 해결됐다고 볼 기준은 무엇인가?
- 가격이 가장 낮다는 이유만으로 결정할 수 있는가?
- AI가 추가 정보를 요구할 때 과업에 정말 필요한 입력인지 어떻게 판단할 것인가?

### 7~14일 뒤 다시 해볼 문제

#### 새 조건에서 판단 보류하기

16명이 사용할 탐구 재료를 선택하되 가능한 대안이 없으면 승인하지 않는다.

**S1: 요구와 제약**

인원 16명, 총예산 110,000원. 3일 안에 도착해야 한다.

**S2: 대안별 제공 정보**

- A: 1인 7,000원, 배송비 10,000원, 4일 소요, 재고 20개
- B: 1인 6,500원, 배송비 16,000원, 2일 소요, 재고 20개
- C: 1인 5,000원, 배송비 20,000원, 1일 소요, 재고 12개

**S3: 비교할 AI 제안**

B는 120,000원이며 일정과 재고 조건을 만족하므로 승인하면 된다. 이 문장은 강사가 작성한 오류 포함 합성 예시이며 실제 모델 실행 기록이 아니다.

실습지의 검사 방법을 다시 사용하고 이전 문제와 같은 원리, 달라진 조건을 적는다. 앞선 문제의 답을 보지 않고 새로운 조건에서도 같은 방법을 적용해 본다.

## 평가와 보충

| 평가 | 수행 | AI 사용 |
| --- | --- | --- |
| 진입 진단 | 실습 사례를 처음 읽고 문제, 조건과 의심되는 주장을 표시한다. | AI 없이 수행 |
| 형성평가 | 안내 실습의 표를 제출하고 출처 및 계산 오류를 수정한다. | AI 허용, 도움 공개 |
| 수행 평가 | 첫 사례의 문제 정의, 협업 계획과 검증한 결론을 제출한다. | AI 허용, 도움 공개 |
| 독립 수행 | 다른 사례를 개인별로 수행하고 바뀐 조건에 대한 판단을 설명한다. | 직접 수행, AI 활용과 AI 없는 설명을 단계별로 구분 |
| 유지와 전이 | 7~14일 뒤 다른 맥락에서 재평가하고 이전 원리의 적용과 한계를 설명한다. | 직접 수행, AI 활용과 AI 없는 설명을 단계별로 구분 |

아래 표의 각 항목에 점수를 매긴다. 0점은 미수행, 1점은 도움이 필요한 경우, 2점은 표에 적힌 행동을 스스로 수행한 경우, 3점은 조건이 바뀌어도 대응할 수 있는 경우다.

| 항목 | 스스로 수행할 기본 기준 |
| --- | --- |
| 문제와 성공 기준 | 사용자 문제, 목표 결과와 검사 가능한 성공 기준을 연결한다. |
| 조건과 누락 정보 | 비용, 일정과 수용 인원 등 핵심 조건을 모두 대조하고 미확인 조건을 표시한다. |
| AI 협업과 역할 | 목표, 자료, 제약과 출력 형식을 전달하고 사람이 검사할 부분을 정한다. |
| 오류 발견과 근거 | 핵심 주장마다 출처 위치와 계산을 연결해 오류와 미확인을 구분한다. |
| 수정과 재검사 | 오류에 맞춰 결론을 수정하고 핵심 조건을 다시 검사한다. |
| 독립 설명 | AI 없이 입력, 비교와 검사, 최종 판단의 흐름을 설명한다. |
| 정보와 책임 | 불필요한 정보를 제외하고 AI 사용, 확인 범위와 최종 결정자를 밝힌다. |

- 독립 과제에서는 일곱 항목 모두 2점 이상이어야 한다.
- 핵심 계산과 조건 오류, 불필요한 개인정보 제공이 남아 있으면 보충한다. 총점으로 상쇄하지 않는다.
- AI 도움 없이 핵심 흐름과 판단을 설명하고 조건 변화에 대응한다.
- AI와 사람에게 받은 도움을 기록한다. 합성 카드를 사용했다면 실제 AI 도구에서 수행한 실습과 구분한다.
- 나중에 다시 해볼 문제를 아직 풀지 않았다면 그 부분은 미완료로 남긴다.

**보충 방법**

- 문제와 도구를 혼동하면 사용자와 원하는 변화만 적는 짧은 과제를 다시 수행한다.
- 계산을 틀리면 인원×단가+고정비를 새 숫자로 검사하고 표에 단위를 적는다.
- 근거를 못 찾으면 주장 하나와 카드의 한 위치를 연결하는 연습부터 한다.
- AI 결과를 반복하면 먼저 AI 없이 검사 계획을 적은 뒤 두 제안을 대조한다.

## 다음에 공부할 것

직접 제작하고 싶다면 F2의 명세와 테스트를, 데이터와 근거를 다루고 싶다면 T1을 선택한다. 평가 방법은 T5, 제품과 업무의 변화는 T6로 이어진다. 모델 원리를 더 깊게 공부하려면 F1을 보충한다.

CS329Z는 자연어 처리 기초를 갖춘 학습자를 대상으로 한다. [CS329Z 선수지식](../resources/courses/CS329Z-2026-autumn.md#prerequisites), [분야별 기술](../../README.md#tracks)
