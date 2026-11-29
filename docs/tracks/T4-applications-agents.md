# T4 Applications & Agents

문서에서 근거를 찾아 답하는 앱을 만들고, 도구를 호출해 여러 단계의 일을 처리하는 에이전트로 확장한다.

<a id="학습할-내용"></a><a id="학습-목표"></a><a id="세부-영역"></a>

| 세부 영역 | 배우는 내용 |
| --- | --- |
| T4.1 AI Application Engineering | 모델 API에 보낼 지시와 문맥을 고르고, 앱에서 응답 형식을 검증한다. |
| T4.2 Knowledge Applications | RAG로 질문에 맞는 문서를 검색하고, 답변이 인용한 자료에서 근거를 확인한다. |
| T4.3 Agent Systems | 에이전트가 쓸 도구와 권한을 정하고, 실행 상태와 메모리를 관리한다. 여러 에이전트가 일을 나눌 때는 중간 결과를 어떻게 넘길지 설계한다. |
| T4.4 Advanced & Self-Improving Agents | 긴 과업을 나누고, 실행 기록과 테스트 결과를 바탕으로 계획이나 에이전트 구성을 개선한다. |

<a id="courses"></a><a id="cs-329z-engineering-ai-agents"></a><a id="관련-학습-과정"></a><a id="통합-프로젝트"></a>

## Stanford CS329Z Engineering AI Agents

2026년 가을 [주차별 강의와 제출 일정](../resources/courses/CS329Z-2026-autumn.md#schedule)에서 각 주의 슬라이드와 공개 영상을 열 수 있다.

- [HW1. 이메일 검색 에이전트 구현](../resources/courses/CS329Z-2026-autumn.md#hw1)
- [HW2. 에이전트를 시험할 과제와 채점기 설계](../resources/courses/CS329Z-2026-autumn.md#hw2)
- [학기 프로젝트. 자유 주제로 에이전트 설계와 평가](../resources/courses/CS329Z-2026-autumn.md#project). 두 과제와 병행한다.

<a id="study-flow"></a><a id="학습-흐름"></a>

## 로드맵 선택 실습

<a id="study-area-t4-1"></a><a id="study-t4-api"></a><a id="study-content-api-context"></a><a id="step-1"></a><a id="1-모델-api와-문맥"></a>
<a id="topic-t4-api-api"></a><a id="topic-t4-api-sampling"></a><a id="topic-t4-api-structured"></a><a id="topic-t4-api-contract"></a>
<a id="study-t4-context"></a><a id="topic-t4-context-prompt"></a><a id="topic-t4-context-context"></a><a id="topic-t4-context-compaction"></a><a id="topic-t4-context-skills"></a>

### 모델 응답 검증

모델에 지시와 근거 문서를 보내고, 답변과 인용 ID를 받는다고 가정한다. 예상한 형식과 다른 응답은 앱에서 거를 수 있다. 형식은 맞지만 보내지 않은 문서를 인용했다면, 이번 호출에 넣은 문서 ID와 대조해야 오류를 찾을 수 있다. [모델 API와 구조화 출력 실습](../resources/topics.md#content-api-context)

<a id="study-area-t4-2"></a><a id="study-t4-rag"></a><a id="study-content-rag"></a><a id="step-2"></a><a id="2-검색과-상태"></a>
<a id="topic-t4-rag-pipeline"></a><a id="topic-t4-rag-grounding"></a><a id="topic-t4-rag-agentic"></a><a id="topic-t4-rag-hybrid"></a>

### RAG의 검색 결과와 인용 대조

같은 질문에 첫 번째 문서를 보낼 때와 검색으로 고른 문서를 보낼 때의 답을 비교한다. 필요한 자료가 검색에서 빠졌는지, 검색은 성공했는데 답변이 엉뚱한 자료를 인용했는지 실행 기록에서 찾는다. [문서 도우미 실습과 시작 코드](../resources/document_qa/README.md)

CS329Z 2주차 강의는 문서를 검색하고 후보의 순위를 다시 매긴 뒤 모델에 전달하는 과정을 다룬다. [RAG + Agents 슬라이드 (PDF)](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf), [공식 강의 일정](https://cs329z.stanford.edu/#schedule)

<a id="study-area-t4-3"></a><a id="study-t4-tools"></a><a id="study-content-tools-mcp"></a><a id="step-3"></a><a id="3-도구와-harness"></a>
<a id="topic-t4-tools-function-calling"></a><a id="topic-t4-tools-mcp"></a><a id="topic-t4-tools-selection"></a><a id="topic-t4-tools-failures"></a>

### 도구 실행과 메모리

- <a id="study-t4-harness"></a><a id="study-content-harness"></a><a id="topic-t4-harness-workflow"></a><a id="topic-t4-harness-patterns"></a><a id="topic-t4-harness-frameworks"></a><a id="topic-t4-harness-approval"></a>모델이 제안한 도구 호출의 인자와 권한을 검사한다. 사람의 승인이 필요한 요청은 실행을 보류하고, 거절되면 멈추게 한다. [Tool Use와 MCP](../resources/topics.md#content-tools-mcp), [Agent Harness와 승인 실습](../resources/topics.md#content-harness)
- <a id="study-t4-memory"></a><a id="study-content-memory"></a><a id="topic-t4-memory-state"></a><a id="topic-t4-memory-types"></a><a id="topic-t4-memory-hierarchy"></a><a id="topic-t4-memory-maintenance"></a><a id="topic-t4-memory-long-context"></a>작업을 다시 시작할 때 복원할 상태와 다음 대화에도 남길 기억을 구분한다. 다른 사용자의 기억이 검색되는 사례를 검사한다. [상태와 장기 메모리 실습](../resources/topics.md#content-memory)
- <a id="topic-t4-planning-planning"></a><a id="topic-t4-planning-search"></a><a id="study-t4-multi-agent"></a><a id="study-content-agent-frontiers"></a><a id="topic-t4-multi-agent-selection"></a><a id="topic-t4-multi-agent-patterns"></a><a id="topic-t4-multi-agent-communication"></a><a id="topic-t4-multi-agent-coordination"></a><a id="topic-t4-multi-agent-failures"></a>한 에이전트가 처리하던 일을 둘로 나눌 때 누가 다음 행동을 결정하고 어떤 상태를 넘겨야 하는지 적는다. [Multi-agent 설계 연습](../resources/topics.md#content-agent-frontiers)

<a id="study-area-t4-4"></a><a id="이어서-공부할-주제"></a><a id="study-t4-planning"></a><a id="study-content-planning"></a>
<a id="topic-t4-planning-research"></a><a id="topic-t4-planning-long-horizon"></a><a id="topic-t4-planning-completion"></a>

### 장기 과업과 에이전트 개선

중간 결과가 바뀌면 계획의 어느 단계부터 다시 실행할지 정한다. [장기 과업 실습](../resources/topics.md#content-planning)

<a id="study-t4-coding"></a><a id="study-content-self-improving"></a><a id="topic-t4-coding-architecture"></a><a id="topic-t4-coding-feedback"></a><a id="topic-t4-coding-search"></a><a id="topic-t4-coding-evolution"></a><a id="topic-t4-coding-autonomy"></a>
<a id="study-t4-optimization"></a><a id="topic-t4-optimization-prompts"></a><a id="topic-t4-optimization-weights"></a><a id="topic-t4-optimization-choice"></a><a id="topic-t4-optimization-personal"></a>

코딩 에이전트가 테스트 결과를 보고 코드를 다시 수정하는 과정을 살핀다. 에이전트 자체의 프롬프트나 도구 구성을 바꿨다면 별도의 평가 사례로 개선 효과를 확인한다. [Coding Agent와 자기 개선](../resources/topics.md#content-self-improving)

<a id="technology-map"></a><a id="세부-기술-지도"></a>

<details>
<summary>세부 기술 지도와 구현 선수지식</summary>

![T4의 네 세부 영역과 소속 기술](../resources/maps/technology-map-t4.svg)

<a id="prerequisites"></a><a id="필요한-기초"></a>

지도에서 상자는 같은 영역의 기술을 묶는다. 구현에 필요한 선수지식은 기술마다 다르다. 예를 들어 Agentic RAG에서는 검색 결과를 보고 다시 검색할지 결정하므로 에이전트의 실행 루프를 알아야 한다. [T4 기술별 정의와 선수지식](../resources/technology-catalog.md#area-t4)

</details>

<a id="project-assessment"></a><a id="step-4"></a><a id="4-사람의-개입과-평가"></a>

## 직접 만든 에이전트 점검하기

| 점검 항목 | 실행 결과에서 확인할 것 |
| --- | --- |
| <a id="assessment-q1"></a>품질 | 같은 평가 사례를 다시 실행해 이전에 성공한 작업이 여전히 성공하는지 비교한다. [T5 품질과 회귀 검사](T5-evaluation-trust.md#quality-assurance) |
| <a id="assessment-q2"></a>도구 권한 | 사용자에게 허용되지 않은 도구 요청이 실행 전에 차단되는지 확인한다. [T5 보안과 권한](T5-evaluation-trust.md#engineering-q2) |
| <a id="assessment-q3"></a><a id="engineering-q3"></a>복구 | 중단 지점과 재시도 기록을 보고 같은 작업이 두 번 실행됐는지 확인한다. |
| <a id="assessment-q4"></a><a id="engineering-q4"></a>메모리 | 사용자별 기억을 따로 검색하고, 삭제한 내용이 다시 나타나는지 확인한다. |
| <a id="assessment-q5"></a><a id="engineering-q5"></a>비용 | 작업 한 건에 쓴 토큰, 도구 호출 횟수와 소요 시간을 기록한다. |
| <a id="assessment-q6"></a><a id="engineering-q6"></a>사람의 승인 | 승인을 거절하거나 취소했을 때 실행이 멈추고 이유가 기록되는지 확인한다. |

<a id="cs-224n-natural-language-processing-with-deep-learning"></a><a id="cs-336-language-modeling-from-scratch"></a><a id="cme-295-transformers-and-large-language-models"></a><a id="cs-224v-agentic-ai"></a><a id="cs-329a-self-improving-ai-agents"></a><a id="mse-203-building-and-evaluating-ai-products"></a><a id="cs-146s-the-modern-software-developer"></a>

다른 강의에서 같은 주제를 찾아볼 때는 [Stanford 과목별 실러버스와 과제](../resources/courses/README.md)를 참고한다.
