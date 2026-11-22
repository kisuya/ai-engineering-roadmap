# T6 AI Product & Transformation

업무를 관찰해 누가 어떤 문제를 겪는지 정하고 프로토타입으로 가설을 시험한다. 처리 시간과 비용, 사용자가 다시 해야 하는 일을 함께 살펴보고 출시하거나 더 검증할 근거를 남긴다.

[전체 지도](../../README.md) / [세부 영역과 기술](../topics/TECHNOLOGY_CATALOG.md#area-t6) / [Stanford 강의와 Syllabus](#courses)

## 세부 영역

| 세부 영역 | 배우는 내용 | 학습 주제 |
| --- | --- | --- |
| <a id="study-area-t6-1"></a>[Opportunity & Discovery](../topics/TECHNOLOGY_CATALOG.md#area-t6-1) | AI 적용 기회를 찾고 사용자 조사로 문제의 범위와 성공 기준을 구체화한다. | [문제 발견과 AI 적합성](#study-t6-discovery) |
| <a id="study-area-t6-2"></a>[AI Product Development](../topics/TECHNOLOGY_CATALOG.md#area-t6-2) | AI 제품의 설계와 구현, 사람과 AI의 상호작용, 사용자 결과의 평가를 다룬다. | [프로토타입](#study-t6-prototype), [제품 효과와 실패](#study-t6-product-eval), [출시 판단](#study-t6-release) |
| <a id="study-area-t6-3"></a>[Transformation & Economics](../topics/TECHNOLOGY_CATALOG.md#area-t6-3) | 업무 흐름과 조직을 재설계하고 AI 도입과 변화 관리, 비용과 효과를 다룬다. | [업무 도입과 조직](#study-t6-adoption) |

## 학습할 내용

장비 대여 문의 사례로 사용자 문제를 정의하고, 기한 안내와 연장 검토를 구현한다. 이어서 처리 결과를 보고 파일럿을 열지, 업무를 누가 맡을지 판단한다.

<a id="study-t6-discovery"></a>

<a id="study-content-discovery"></a>

### Step 1. AI 문제 발견과 적용 판단

사용자가 하려던 일과 일이 막힌 순간을 인터뷰에서 찾는다. 규칙 조회만으로 풀리는 부분과 자유로운 표현을 해석해야 하는 부분을 나누면 AI를 시험해 볼 범위가 드러난다.

**로드맵 실습** 장비 대여자와 담당자의 가상 발언을 읽고, 확인된 불편과 아직 검증할 가설을 한 장에 정리한다. [대여 문의에서 검증할 문제 찾기](../topics/README.md#lab-discovery-brief)

**원문에서 읽을 부분** CS193V 과제는 인터뷰를 진행한 뒤 구체적인 문제를 정의하도록 한다. MS&E 203 Week 2에서는 Discovery Brief에 AI를 쓸 이유를 명시하도록 한다. [CS193V 2026 가을 A4, Steps 4~5 인터뷰와 문제 정의](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/#step-four-conduct-interviews), [MS&E 203 2026 가을 Week 2, Discovery Brief](https://www.msande203.com/syllabus/#week-2)

- <a id="topic-t6-discovery-fit"></a>[AI-fit과 확률적 시스템의 Trade-off](../topics/TECHNOLOGY_CATALOG.md#tech-opportunity-discovery)
- <a id="topic-t6-discovery-needs"></a>[사용자 인터뷰와 Jobs-to-be-done](../topics/TECHNOLOGY_CATALOG.md#tech-user-research)
- <a id="topic-t6-discovery-brief"></a>[Discovery Brief와 문제 정의](../topics/TECHNOLOGY_CATALOG.md#tech-problem-definition)

<details>
<summary>개념 설명과 관련 강의 일정</summary>

[문제 발견과 사용자 조사](../topics/README.md#content-discovery)

- [MS&E 203 2026 가을: Week 1: Why AI Products Are Different](https://www.msande203.com/syllabus/)
- [MS&E 203 2026 가을: Week 2: Product Discovery in the Age of AI](https://www.msande203.com/syllabus/)

</details>

<a id="study-t6-prototype"></a>

<a id="study-content-product"></a>

### Step 2. 제품 설계와 프로토타입

프로토타입에서는 사용자가 끝내야 할 작업 하나를 골라 입력부터 결과까지 연결한다. 규칙으로 만든 기준선이 있으면 모델을 추가했을 때 어느 단계가 달라졌는지 시험할 수 있다.

**로드맵 실습** 네 가지 대여 문의에 기대하는 결과를 정하고 Python으로 확인한다. 규정이 바뀌었을 때 함께 고쳐야 할 검사도 찾는다. [반납 기한 조회와 연장 검토 구현하기](../topics/README.md#lab-working-prototype)

**원문에서 읽을 부분** CS193V A5는 작업 하나의 화면 흐름을 그린 뒤 프로토타입을 만들고 사용자 테스트를 수행하는 과제다. MS&E 203 Week 4에서 제출하는 결과물은 작동하는 AI 제품 프로토타입이다. [CS193V 2026 가을 A5, Steps 3~6 화면 흐름과 사용자 테스트](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a5/#step-three-create-a-wireflow), [MS&E 203 2026 가을 Week 4, Deliverable](https://www.msande203.com/syllabus/#week-4)

- <a id="topic-t6-prototype-prototype"></a>[Working Prototype과 기술 선택](../topics/TECHNOLOGY_CATALOG.md#tech-product-engineering)
- <a id="topic-t6-prototype-levers"></a>[Prompt, Retrieval, Scaffolding과 Fine-tuning의 선택](../topics/TECHNOLOGY_CATALOG.md#tech-product-design)
- <a id="topic-t6-prototype-interaction"></a>[Human-AI Interaction과 정성적 사용자 경험](../topics/TECHNOLOGY_CATALOG.md#tech-human-ai-interaction)
- <a id="topic-t6-prototype-research"></a>[Diary Study와 Synthetic User의 한계](../topics/TECHNOLOGY_CATALOG.md#tech-user-research)

<details>
<summary>개념 설명과 관련 강의 일정</summary>

[프로토타입, 제품 효과와 출시 판단](../topics/README.md#content-product)

- [MS&E 203 2026 가을: Week 4: Improving the Product](https://www.msande203.com/syllabus/)
- [MS&E 203 2026 가을: Week 6: User Research Beyond the Metrics](https://www.msande203.com/syllabus/)

</details>

<a id="study-t6-product-eval"></a>

### Step 3. 제품 효과와 실패 사례

답이 빨리 나와도 사용자가 일을 끝냈는지는 별도로 확인해야 한다. 같은 과업을 기준선과 시제품에서 수행하고 완료 여부, 처리 시간, 실패의 영향을 함께 본다.

**로드맵 실습** 두 방식의 문의 처리 기록을 비교한다. 미완료 건까지 포함한 총시간과 양쪽 모두 성공한 과업의 처리 시간을 따로 해석한다. [시간 단축과 과업 완료를 따로 측정하기](../topics/README.md#lab-product-outcomes)

**원문에서 읽을 부분** MS&E 203의 수업용 평가 카드에서 사용자, 실패 비용, 기준선과 사례를 정하는 순서를 읽는다. Week 5에서는 여러 차례 대화한 끝에 사용자 과업이 완료됐는지 평가하는 방법을 다룬다. [MS&E 203 2026 가을 Eval Workflow Card, PDF 1~2쪽 항목 1~4](https://www.msande203.com/assets/lecture-03/eval-workflow-card.pdf#page=1), [같은 학기 Week 5, Multi-Turn Evaluation and Simulation](https://www.msande203.com/syllabus/#week-5)

- <a id="topic-t6-product-eval-dimensions"></a>[제품의 성공 기준과 Evaluation Dimension](../topics/TECHNOLOGY_CATALOG.md#tech-product-evaluation)
- <a id="topic-t6-product-eval-turns"></a>[전체 상호작용과 Simulated User 평가](../topics/TECHNOLOGY_CATALOG.md#tech-product-evaluation)
- <a id="topic-t6-product-eval-failure"></a>[AI 제품의 실패와 대응 사례](../topics/TECHNOLOGY_CATALOG.md#tech-product-evaluation)
- <a id="topic-t6-product-eval-multimodal"></a>[Voice, Turn-taking과 Cross-modal Grounding](../topics/TECHNOLOGY_CATALOG.md#tech-product-evaluation) (강의계획과 지정 읽기)

<details>
<summary>개념 설명과 관련 강의 일정</summary>

[프로토타입, 제품 효과와 출시 판단](../topics/README.md#content-product)

- [MS&E 203 2026 가을: Week 3: Evals Fundamentals](https://www.msande203.com/syllabus/)
- [MS&E 203 2026 가을: Week 5: Multi-Turn Evaluation and Simulation](https://www.msande203.com/syllabus/)
- [MS&E 203 2026 가을: Week 7: When AI Products Fail](https://www.msande203.com/syllabus/)
- [MS&E 203 2026 가을: Week 9: Voice and Multimodal](https://www.msande203.com/syllabus/) (강의계획과 지정 읽기)

</details>

<a id="study-t6-release"></a>

### Step 4. 책임 있는 제품과 출시 판단

성공 지표와 중단 조건을 시험 전에 정한다. 같은 결과를 보고도 평균 성과를 기준으로 내릴 결정과 한 건의 중대한 오류 때문에 내려야 할 결정이 다를 수 있다.

**로드맵 실습** 새 검증 표본에서 시간 기준과 승인 기준을 각각 적용해 파일럿 진행 여부를 결정하고 재시험 조건을 쓴다. [파일럿을 열지 보류할지 결정하기](../topics/README.md#lab-release-decision)

**원문에서 읽을 부분** MS&E 203의 공식 프로젝트에서 Gate 2는 작동 결과와 평가를, Gate 3는 출시 여부를 뒷받침하는 근거와 다음 계획을 요구한다. 실습의 수치와 파일럿 조건은 이 로드맵의 예시다. [MS&E 203 2026 가을 Project Gates, Gate 2와 Gate 3](https://www.msande203.com/project/#gates), [같은 학기 Week 8, Responsible AI](https://www.msande203.com/syllabus/#week-8)

- <a id="topic-t6-release-safety"></a>[위험한 동작, Secret 유출과 Agentic Safety](../topics/TECHNOLOGY_CATALOG.md#tech-product-design)
- <a id="topic-t6-release-review"></a>[Project Gate와 개선 근거 검토](../topics/TECHNOLOGY_CATALOG.md#tech-product-evaluation)
- <a id="topic-t6-release-ship"></a>[출시 또는 보류 판단과 다음 개선 계획](../topics/TECHNOLOGY_CATALOG.md#tech-product-evaluation) (Gate 3 과제 요건)

<details>
<summary>개념 설명과 관련 강의 일정</summary>

[프로토타입, 제품 효과와 출시 판단](../topics/README.md#content-product)

- [MS&E 203 2026 가을: Week 8: Responsible AI](https://www.msande203.com/syllabus/)
- [MS&E 203 2026 가을: Week 5: Multi-Turn Evaluation and Simulation](https://www.msande203.com/syllabus/)
- [MS&E 203 2026 가을: Week 10: Demo Day](https://www.msande203.com/syllabus/) (예정)

</details>

<a id="study-t6-adoption"></a>

### Step 5. AI-native 업무와 조직

도입 계획에는 AI가 맡는 작업, 사람이 승인하는 시점, 예외를 돌려보낼 담당자가 필요하다. 절약한 시간의 가치에서 검토 시간과 운영비를 반영해 어느 업무량에서 도입이 타당한지 판단한다.

**로드맵 실습** 승인 오류를 고친 뒤를 가정해 업무 절차를 그리고, 문의 건수가 달라졌을 때 예상 편익이 비용을 넘는 지점을 계산한다. [승인 절차와 문의 한 건의 비용 계산하기](../topics/README.md#lab-handoff-cost)

**원문에서 읽을 부분** CS146S의 소프트웨어 개발 사례에서 작업 명세, 사람의 개입, 실행 평가와 비용 지표를 읽는다. MS&E 203의 팀 헌장에서는 의사결정권과 담당자를 어떻게 합의하는지 확인한다. [CS146S 2026 가을 Week 9, The Software Factory PDF 10~14쪽](https://docs.google.com/presentation/d/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/export/pdf#page=10), [MS&E 203 2026 가을 Team Charter](https://www.msande203.com/project/#charter)

- <a id="topic-t6-adoption-workflows"></a>[Background Agent와 업무 흐름의 변화](../topics/TECHNOLOGY_CATALOG.md#tech-workflow-redesign)
- <a id="topic-t6-adoption-factory"></a>[Software Factory라는 운영 모델](../topics/TECHNOLOGY_CATALOG.md#tech-ai-native-org)
- <a id="topic-t6-adoption-adoption"></a>[AI-native Team과 조직 차원의 도입](../topics/TECHNOLOGY_CATALOG.md#tech-adoption-change) (12월 1일 주간 강의계획)
- <a id="topic-t6-adoption-cost"></a>[LLM Gateway, Model Routing과 비용 최적화](../topics/TECHNOLOGY_CATALOG.md#tech-ai-economics) (12월 1일 주간 강의계획)

<details>
<summary>개념 설명과 관련 강의 일정</summary>

[업무 도입, 승인과 비용](../topics/README.md#content-workflow-adoption)

- [CS 146S 2026 가을: Syllabus tab / Week 8: Background Agents](https://themodernsoftware.dev/)
- [CS 146S 2026 가을: Syllabus tab / Week 9: The Software Factory](https://themodernsoftware.dev/) (강의자료 공개)
- [CS 146S 2026 가을: Syllabus tab / Week 10: The AI-Native Team + The Future](https://themodernsoftware.dev/) (12월 1일 주간 강의계획)

</details>

위 순서는 실습을 따라가는 순서다. 개별 기술을 구현할 때 필요한 기초는 [기술별 선수지식](../topics/TECHNOLOGY_CATALOG.md#area-t6)에서 확인할 수 있다.

## 구현과 운영에서 함께 볼 내용

<a id="engineering-q5"></a>

### 비용과 자원

- [AI Economics & ROI](../topics/TECHNOLOGY_CATALOG.md#tech-ai-economics): 비용, 효익, 불확실성을 사업 의사결정에 연결한다.

**실습** [승인 절차와 문의 한 건의 비용 계산하기](../topics/README.md#lab-handoff-cost)

**함께 볼 내용**: [T3 AI Systems & Inference](T3-systems-inference.md#engineering-q5), [T4 Applications & Agents](T4-applications-agents.md#engineering-q5)

<a id="engineering-q6"></a>

### 사람의 승인과 책임

- [Workflow & Business Process Redesign](../topics/TECHNOLOGY_CATALOG.md#tech-workflow-redesign): AI를 포함하도록 조직의 작업 흐름을 바꾼다.
- [AI-Native Organizations](../topics/TECHNOLOGY_CATALOG.md#tech-ai-native-org): AI 역량을 중심으로 운영, 역할, 통제를 재설계한다.

**실습** [승인 누락과 파일럿 중단 조건 검토하기](../topics/README.md#lab-release-decision)

**함께 볼 내용**: [T4 Applications & Agents](T4-applications-agents.md#engineering-q6)

<a id="project-assessment"></a>

## 프로젝트 평가 기준

각 분야에서 확인할 학습 목표와 결과물입니다. 실제 서비스의 운영 조건은 적용 환경과 책임 범위에 맞춰 별도로 확인합니다.

| 확인할 항목 | 학습 수준 | 확인할 결과물 |
| --- | --- | --- |
| <a id="assessment-q1"></a>[품질과 회귀 검사](T5-evaluation-trust.md#quality-assurance) | L3 | 제품 성공, 실패, 출시 기준 |
| <a id="assessment-q2"></a>[보안과 권한](T5-evaluation-trust.md#engineering-q2) | L3 | 제품 동의, 역할별 접근 |
| <a id="assessment-q3"></a>[관측과 복구](T3-systems-inference.md#engineering-q3) | L3 | 제품 지표, 장애 대응 |
| <a id="assessment-q4"></a>[데이터의 출처와 관리](T1-data-knowledge.md#engineering-q4) | L3 | 고객 연구, 제품 데이터 정책 |
| <a id="assessment-q5"></a>[비용과 자원](#engineering-q5) | L3 | unit economics, ROI 가정 |
| <a id="assessment-q6"></a>[사람의 승인과 책임](#engineering-q6) | L3 | 프로세스 변경, 책임, adoption |

<a id="courses"></a>

## Stanford 강의와 Syllabus

이 분야에 연결된 강의와 읽을 부분입니다. 강의 이름에서 선수지식과 과제, 평가 및 자료 목록을 볼 수 있습니다. 아래 연결은 강의 전체를 필수로 수강해야 한다는 뜻은 아닙니다.

### [MS&E 203: Building and Evaluating AI Products](../courses/README.md#offering-stanford-mse203-2026-autumn)

2026 가을 / [Syllabus와 강의계획](https://www.msande203.com/syllabus/)

**함께 읽을 주제**: [문제 발견과 사용자 조사](../topics/README.md#content-discovery), [프로토타입, 제품 효과와 출시 판단](../topics/README.md#content-product)

**이 분야에서 볼 내용**: [AI Opportunity Discovery](../topics/TECHNOLOGY_CATALOG.md#tech-opportunity-discovery), [Problem Definition](../topics/TECHNOLOGY_CATALOG.md#tech-problem-definition), [User Research](../topics/TECHNOLOGY_CATALOG.md#tech-user-research), [AI Product Engineering & Prototyping](../topics/TECHNOLOGY_CATALOG.md#tech-product-engineering), [Product Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-product-evaluation)

### [CS 193V: Effective Vibecoding](../courses/README.md#offering-stanford-cs193v-2026-autumn)

2026 가을 / [Syllabus와 강의계획](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/syllabus)

**함께 읽을 주제**: [문제 발견과 사용자 조사](../topics/README.md#content-discovery)

**이 분야에서 볼 내용**: [Problem Definition](../topics/TECHNOLOGY_CATALOG.md#tech-problem-definition), [User Research](../topics/TECHNOLOGY_CATALOG.md#tech-user-research)

### [CS 146S: The Modern Software Developer](../courses/README.md#offering-stanford-cs146s-2026-autumn)

2026 가을 Week 9에서 에이전트에 배분하는 작업, 사람의 검토, 실행당 비용과 소요 시간을 살펴본다. [The Software Factory, PDF 10~14쪽](https://docs.google.com/presentation/d/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/export/pdf#page=10)

[업무 도입, 승인과 비용](../topics/README.md#content-workflow-adoption)

<details>
<summary>전체 기술 지도, 구현 선수지식과 권장 학습 흐름</summary>

## 학습 목표

사용자의 문제를 작동하는 제품과 업무 성과로 연결한다.

<a id="technology-map"></a>

## 세부 기술 지도

![T6의 세부 영역과 소속 기술](../assets/technology-map-t6.svg)

큰 상자는 세부 영역, 작은 상자는 소속 기술이다. 위치와 묶음은 분류를 보여주며 학습 순서를 뜻하지 않는다. 지도를 열어 기술 이름을 누르면 정의와 참고 자료를 읽을 수 있다.

<details>
<summary>세부 영역의 범위</summary>

| 세부 영역 | 배우는 내용 |
| --- | --- |
| [Opportunity & Discovery](../topics/TECHNOLOGY_CATALOG.md#area-t6-1) | AI 적용 기회를 찾고 사용자 조사로 문제의 범위와 성공 기준을 구체화한다. |
| [AI Product Development](../topics/TECHNOLOGY_CATALOG.md#area-t6-2) | AI 제품의 설계와 구현, 사람과 AI의 상호작용, 사용자 결과의 평가를 다룬다. |
| [Transformation & Economics](../topics/TECHNOLOGY_CATALOG.md#area-t6-3) | 업무 흐름과 조직을 재설계하고 AI 도입과 변화 관리, 비용과 효과를 다룬다. |

</details>

<a id="prerequisites"></a>

<details>
<summary>직접 구현에 필요한 선수관계</summary>

선택한 기술을 직접 구현하기 전에 확인할 지식과 최소 수준이다. 기술의 분류나 아래의 권장 학습 흐름과 구분한다. API를 활용하는 모듈의 준비 사항은 해당 모듈에서 확인한다.

| 직접 구현할 기술 | 먼저 확인할 선수지식 |
| --- | --- |
| [AI Product Engineering & Prototyping](../topics/TECHNOLOGY_CATALOG.md#tech-product-engineering) | [LLM API Integration](../topics/TECHNOLOGY_CATALOG.md#tech-llm-api) (L2 원리 설명)<br>[Requirements Engineering](../topics/TECHNOLOGY_CATALOG.md#tech-requirements) (L2 원리 설명) |
| [Product Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-product-evaluation) | [Problem Definition](../topics/TECHNOLOGY_CATALOG.md#tech-problem-definition) (L2 원리 설명)<br>[Evaluation Methodology](../topics/TECHNOLOGY_CATALOG.md#tech-evaluation-methodology) (L2 원리 설명) |
| [AI Economics & ROI](../topics/TECHNOLOGY_CATALOG.md#tech-ai-economics) | [Statistics & Inference](../topics/TECHNOLOGY_CATALOG.md#tech-statistics) (L2 원리 설명) |

</details>

## 필요한 기초

[F1의 수학과 모델 원리](../foundations/F1-ai-computational.md), [F2의 소프트웨어 개발과 검증](../foundations/F2-software-engineering.md) 중 실습에 필요한 부분을 보충한다. 직접 구현에 필요한 선수지식은 각 기술의 설명에서, 모듈의 준비 사항은 역할별 과정에서 확인한다.

<a id="study-flow"></a>

## 학습 흐름

권장 학습 순서다. 모든 단계를 각 기술의 필수 선수조건으로 해석하지 않는다.

<a id="step-1"></a>

### 1. 문제와 사용자

해결할 업무와 사용자, 성공 조건을 정한다.

**주요 기술**: [AI Opportunity Discovery](../topics/TECHNOLOGY_CATALOG.md#tech-opportunity-discovery), [Problem Definition](../topics/TECHNOLOGY_CATALOG.md#tech-problem-definition), [User Research](../topics/TECHNOLOGY_CATALOG.md#tech-user-research)

**개념과 실습**

- [문제 발견과 사용자 조사](../topics/README.md#content-discovery)

<a id="step-2"></a>

### 2. 제품과 prototype

사용자 흐름과 통제를 포함한 prototype을 만든다.

**주요 기술**: [AI Product Design](../topics/TECHNOLOGY_CATALOG.md#tech-product-design), [AI Product Engineering & Prototyping](../topics/TECHNOLOGY_CATALOG.md#tech-product-engineering), [Human-AI Interaction](../topics/TECHNOLOGY_CATALOG.md#tech-human-ai-interaction)

**개념과 실습**

- [프로토타입, 제품 효과와 출시 판단](../topics/README.md#content-product)

<a id="step-3"></a>

### 3. 효과와 경제성

과업 성과와 비용, 불확실성을 비교한다.

**주요 기술**: [Product Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-product-evaluation), [AI Economics & ROI](../topics/TECHNOLOGY_CATALOG.md#tech-ai-economics)

**개념과 실습**

- [프로토타입, 제품 효과와 출시 판단](../topics/README.md#content-product)

<a id="step-4"></a>

### 4. 업무와 도입

업무 절차와 책임을 바꾸고 도입 효과를 검토한다.

**주요 기술**: [Workflow & Business Process Redesign](../topics/TECHNOLOGY_CATALOG.md#tech-workflow-redesign), [AI Adoption & Change Management](../topics/TECHNOLOGY_CATALOG.md#tech-adoption-change), [AI-Native Organizations](../topics/TECHNOLOGY_CATALOG.md#tech-ai-native-org)

**개념과 실습**

- [업무 도입, 승인과 비용](../topics/README.md#content-workflow-adoption)

## 통합 프로젝트

사용자 검증과 효과 측정, 도입 계획을 갖춘 AI 제품

## 관련 학습 과정

| 과정 | 이 트랙과의 연결 |
| --- | --- |
| [Applied AI / AX](../pathways/applied-ai-ax.md) | 이 과정의 핵심 분야 |

</details>

[이 분야의 학습 주제](../topics/README.md#content-area-t6) / [도메인](../../README.md#domains) / [모달리티](../../README.md#modalities) / [다른 트랙 보기](../../README.md#tracks) / [전체 지도](../../README.md)
