# T4 Applications & Agents

출장비를 잘못 안내한 앱에서 오류를 찾고, 회의실을 예약하는 에이전트가 실제로 한 일을 확인한다.

<a id="학습할-내용"></a><a id="학습-목표"></a><a id="세부-영역"></a>

**답변을 검증하고 행동을 맡기기까지**

1. [T4.1 AI Application Engineering](T4-applications-agents/T4.1-ai-application-engineering.md)에서 API 응답의 형식과 인용, 금액을 검사한다. 세 검사를 모두 통과한 답이 틀릴 수도 있다.
2. [T4.2 Knowledge Applications](T4-applications-agents/T4.2-knowledge-applications.md)에서 검색 결과와 모델 입력을 대조해 개정 규정이 빠진 지점을 찾는다. 같은 방법으로 회의실을 몇 분 더 쓸 수 있는지 계산한다.
3. [T4.3 Agent Systems](T4-applications-agents/T4.3-agent-systems.md)에서 남은 시간 안에 빈방을 찾는다. 누가 예약을 승인할 수 있는지 확인하고, 도구가 보낸 응답과 캘린더의 결과를 대조한다.

**작업이 복잡해질 때**

- [T4.4 Long-Horizon Execution & Search](T4-applications-agents/T4.4-advanced-self-improving-agents.md)에서는 긴 작업을 나누고 중간 결과를 검증한다. 작업을 재개할 때 필요한 상태와 다음 세션에도 쓸 기억은 [T4.5 Agent State & Memory](T4-applications-agents/T4.5-agent-state-memory.md)에서 구분한다.
- [T4.6 Multi-Agent Systems](T4-applications-agents/T4.6-multi-agent-systems.md)에서는 다른 에이전트에게 일을 넘길 때 어떤 기록과 결정권이 넘어가는지 추적한다.
- [T4.7 Coding & Computer-Use Agents](T4-applications-agents/T4.7-coding-computer-use-agents.md)에서는 코드 편집과 화면 조작이 끝난 뒤 파일과 화면이 의도대로 바뀌었는지 확인한다.
- [T4.8 Agent Optimization](T4-applications-agents/T4.8-agent-optimization.md)에서는 지시문, 실행기, 모델 중 하나를 바꾸고 [T5.2에서 정한 기준](T5-evaluation-trust/T5.2-evaluation-engineering.md#booking-grader)으로 새 과업을 채점한다.

<a id="courses"></a><a id="cs-329z-engineering-ai-agents"></a><a id="관련-학습-과정"></a><a id="통합-프로젝트"></a>

## Stanford CS329Z Engineering AI Agents

2026년 가을 [주차별 강의와 제출 일정](../resources/courses/CS329Z-2026-autumn.md#schedule)에서 각 주의 주제와 공개된 슬라이드, 영상을 볼 수 있다.

- [HW1. 이메일 검색 에이전트 구현](../resources/courses/CS329Z-2026-autumn.md#hw1)
- [HW2. 에이전트를 시험할 과제와 채점기 설계](../resources/courses/CS329Z-2026-autumn.md#hw2)
- [학기 프로젝트. 자유 주제로 에이전트 설계와 평가](../resources/courses/CS329Z-2026-autumn.md#project). 두 과제와 병행한다.

<a id="technology-map"></a><a id="세부-기술-지도"></a>

<details>
<summary>세부 기술 지도와 구현 선수지식</summary>

![T4의 세부 영역과 소속 기술](../resources/maps/technology-map-t4.svg)

<a id="prerequisites"></a>

상자는 같은 영역의 기술을 묶는다. 위의 순서대로 실행 기록을 읽을 수 있다. 직접 구현할 때는 필요한 부품부터 준비한다.

- 문서를 한 번 검색해 답하려면 [T1.3 검색](T1-data-knowledge/T1.3-retrieval-knowledge.md#tech-information-retrieval)과 [T4.1 모델 호출](T4-applications-agents/T4.1-ai-application-engineering.md#tech-llm-api)이 필요하다.
- 재검색을 모델에 맡기려면 [T4.3 도구 호출](T4-applications-agents/T4.3-agent-systems.md#tech-tool-use)과 [T4.5 작업 상태](T4-applications-agents/T4.5-agent-state-memory.md#tech-agent-state)를 먼저 연결한다. [T4.3 실행 루프](T4-applications-agents/T4.3-agent-systems.md#tech-agent-harness)가 검색 결과와 남은 횟수를 관리하면 [T4.2 Agentic RAG](T4-applications-agents/T4.2-knowledge-applications.md#tech-agentic-rag)를 구현할 수 있다.

</details>

<a id="area-t4"></a>

## 세부 영역별 학습

아래 번호는 기술의 소속을 나타낸다. 예를 들어 HW1의 메일 도우미는 T4.2의 검색, T4.3의 도구 실행, T4.5의 메모리를 함께 사용한다.

<a id="study-area-t4-1"></a>

<a id="ai-application-engineering"></a>

### T4.1 AI Application Engineering

모델 API 호출과 응답 처리, 프롬프트와 문맥 구성, 구조화 출력을 다룬다.

<a id="study-t4-api"></a>

<a id="study-content-api-context"></a>

<a id="모델-응답-검증"></a>

#### 모델 API와 입출력

요청에 넣을 문맥과 응답에 필요한 필드를 정한다. 호출이 성공해도 답변이나 인용 ID가 빠질 수 있으므로, 답변을 표시하기 전에 필수 필드를 검사한다. 형식이 맞는 인용도 이번 요청에 보낸 문서 ID와 대조한다.

- <a id="topic-t4-api-api"></a>[LLM API 호출과 모델 응답](T4-applications-agents/T4.1-ai-application-engineering.md#tech-llm-api)
- <a id="topic-t4-api-sampling"></a>[Decoding Strategy와 생성 파라미터](T2-models-training/T2.1-model-architectures.md#lab-decoding)
- <a id="topic-t4-api-structured"></a>[Structured Output과 Constrained Decoding](T4-applications-agents/T4.1-ai-application-engineering.md#tech-structured-output)
- <a id="topic-t4-api-contract"></a>[앱의 입력, 모델 출력과 처리 경계](T4-applications-agents/T4.1-ai-application-engineering.md#tech-structured-output)
- [스트리밍이 끊겼을 때의 화면 상태와 재시도](T4-applications-agents/T4.1-ai-application-engineering.md#stream-interruption)

**로드맵 실습** [출장비 응답 네 건에서 형식, 출처와 금액 검사하기](T4-applications-agents/T4.1-ai-application-engineering.md#tech-structured-output)

**강의에서 볼 부분**

- [CS329Z 2026 가을, 9월 28일 LLMs for Builders](https://web.stanford.edu/class/cs329z/slides/lecture02.pdf)
- [MS&E 203 2026 가을 준비 모듈 2 APIs, Data, and Hosting (동등한 선수지식이 있으면 면제 가능)](https://www.msande203.com/syllabus/)
- [CS224V 2026 가을, 11월 4일 Minimizing hallucination in task-oriented agents (Genie Worksheet)](https://web.stanford.edu/class/cs224v/schedule.html)

<a id="study-t4-context"></a>

#### Prompt와 Context Engineering

지시, 예시, 검색한 문서와 실행 기록 가운데 이번 요청에 필요한 내용을 고른다. 입력이 길어지면 어떤 기록을 요약하고 어떤 근거를 원문으로 남길지 정한다.

- <a id="topic-t4-context-prompt"></a>[Prompt와 Few-shot Demonstration](T4-applications-agents/T4.1-ai-application-engineering.md#prompt-selection)
- <a id="topic-t4-context-context"></a>[입력 한도 안에서 근거 고르기](T4-applications-agents/T4.1-ai-application-engineering.md#prompt-selection)
- <a id="topic-t4-context-compaction"></a>[이전 대화 가리기와 요약하기](T4-applications-agents/T4.1-ai-application-engineering.md#context-compaction)
- <a id="topic-t4-context-skills"></a>[Skills와 Plugin으로 문맥과 절차 확장](T4-applications-agents/T4.1-ai-application-engineering.md#tech-prompt-context)

**로드맵 실습** [변경된 회의 일정과 출처를 남기고 문맥 줄이기](T4-applications-agents/T4.1-ai-application-engineering.md#context-compaction)

**강의에서 볼 부분**

- [CS224N 2026 겨울, 2월 3일 Efficient Adaptation (Prompting + PEFT)](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/)
- [CS329Z 2026 가을, 10월 21일 Optimization](https://web.stanford.edu/class/cs329z/slides/lecture09.pdf)
- [CS329Z 2026 가을, 9월 28일 LLMs for Builders](https://web.stanford.edu/class/cs329z/slides/lecture02.pdf)
- [CS329Z 2026 가을, 10월 12일 Agent Design Patterns & Scaffolds](https://web.stanford.edu/class/cs329z/slides/lecture06.pdf)
- [CME 295 2026 가을 6강 AI Agents](https://cme295.stanford.edu/syllabus/)

<a id="study-area-t4-2"></a>

<a id="knowledge-applications"></a>

### T4.2 Knowledge Applications

검색 결과에는 개정 규정이 있는데 도우미는 예전 한도를 답했다. [모델에 보낸 문서와 답변을 대조](T4-applications-agents/T4.2-knowledge-applications.md#content-rag)해 어느 단계에서 오류가 생겼는지 찾는다.

<a id="study-t4-rag"></a>

<a id="study-content-rag"></a>

<a id="rag의-검색-결과와-인용-대조"></a>

#### RAG와 지식 응용

- <a id="topic-t4-rag-pipeline"></a>[하이브리드 검색과 모델에 보낼 문서 선택](T4-applications-agents/T4.2-knowledge-applications.md#retrieved-context)
- <a id="topic-t4-rag-grounding"></a>[다섯 건의 실행 기록에서 검색 오류와 인용 오류 구별하기](T4-applications-agents/T4.2-knowledge-applications.md#lab-rag-traces)
- <a id="topic-t4-rag-agentic"></a>[Agentic RAG의 재검색과 종료 조건](T4-applications-agents/T4.2-knowledge-applications.md#tech-agentic-rag)
- <a id="topic-t4-rag-hybrid"></a>[표와 문서로 답변의 각 주장 검증하기](T4-applications-agents/T4.2-knowledge-applications.md#tech-knowledge-apps)

**독립 과제** [회의실 예약 답변 검토하기](T4-applications-agents/T4.2-knowledge-applications.md#lab-rag-room). [계약 문구 검토 실습](../applications/domains/legal.md#로드맵-실습--인용한-계약-문구로-답-검토하기)에서는 인용한 조항의 적용 범위와 예외를 따져 본다.

**강의에서 볼 부분**

- CS329Z 2026 가을 9월 30일 [RAG + Agents 슬라이드 (PDF)](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf), [전체 강의 일정](https://cs329z.stanford.edu/#schedule)
- [CS224V 2026 가을, 10월 19일 How to RAG without hallucination (WikiChat)](https://web.stanford.edu/class/cs224v/schedule.html)
- [CS224V 2026 가을, 11월 2일 Querying Hybrid Data (SUQL)](https://web.stanford.edu/class/cs224v/schedule.html)

<a id="study-area-t4-3"></a>

<a id="agent-systems"></a>

### T4.3 Agent Systems

T4.2에서 남은 이용 시간을 계산한 팀이 소회의실을 한 시간 더 예약하려고 한다. [예약 양식, LLM 워크플로, 에이전트](T4-applications-agents/T4.3-agent-systems.md#workflow-or-agent) 가운데 어떤 방식이면 충분할까?

<a id="study-t4-tools"></a>
<a id="study-content-tools-mcp"></a>
<a id="도구-실행과-메모리"></a>

#### Tool Use와 MCP

- <a id="topic-t4-tools-function-calling"></a>[빈방 조회와 예약 생성에 필요한 도구 이름, 인자와 반환값](T4-applications-agents/T4.3-agent-systems.md#tech-tool-use)
- <a id="topic-t4-tools-mcp"></a>[MCP 클라이언트의 도구 조회와 호출, 서버의 REST API 연동](T4-applications-agents/T4.3-agent-systems.md#tech-mcp)
- <a id="topic-t4-tools-selection"></a>[호출 제안 다섯 건에서 실행할 도구 고르기](T4-applications-agents/T4.3-agent-systems.md#lab-tool-calls)

<a id="study-t4-harness"></a>
<a id="study-content-harness"></a>

#### Agent Harness와 실행 제어

- <a id="topic-t4-harness-workflow"></a>[실행 루프에서 조회, 승인 대기, 예약과 결과 확인을 연결하는 법](T4-applications-agents/T4.3-agent-systems.md#content-harness)
- <a id="topic-t4-harness-frameworks"></a>[DSPy의 입출력 명세와 LangGraph의 상태 전이](T4-applications-agents/T4.3-agent-systems.md#tech-workflow-orchestration)
- <a id="topic-t4-harness-approval"></a>[사용자 권한, 승인과 거절, 조건이 바뀐 예약 처리](T4-applications-agents/T4.3-agent-systems.md#action-permissions)
- <a id="topic-t4-tools-failures"></a>[캘린더로 실행 결과 채점하기](T4-applications-agents/T4.3-agent-systems.md#execution-trace)와 [중단 후 복구](T4-applications-agents/T4.3-agent-systems.md#tech-agent-runtime)

#### Planning & Reasoning

- <a id="topic-t4-planning-planning"></a>[동시에 조회할 정보와 대체 시간 제안에 필요한 조건](T4-applications-agents/T4.3-agent-systems.md#tech-planning)
- <a id="topic-t4-harness-patterns"></a>[같은 예약 문제로 비교하는 ReAct, ReWOO, CodeAct와 Reflexion](T4-applications-agents/T4.3-agent-systems.md#agent-design-patterns)

**독립 과제** [구매 요청을 한 번만 제출하기](T4-applications-agents/T4.3-agent-systems.md#lab-purchase)

**강의와 과제** [CS329Z 도구 실행과 승인, CS146S MCP 서버 구현](T4-applications-agents/T4.3-agent-systems.md#stanford-강의에서-배우는-내용)에서 문제별 요구사항과 원문을 확인한다.

<a id="study-area-t4-4"></a>

<a id="advanced--self-improving-agents"></a>

<a id="t44-advanced--self-improving-agents"></a>

### T4.4 Long-Horizon Execution & Search

긴 과업을 중간 상태로 나눠 실행하고, 한 과업 안에서 검증 결과에 따라 다음 행동을 고른다. 중단된 작업을 직접 복구하는 데 필요한 상태 저장은 [T4.5 작업 상태](T4-applications-agents/T4.5-agent-state-memory.md#tech-agent-state)에서 배울 수 있다.

<a id="study-t4-planning"></a>

<a id="study-content-planning"></a>

<a id="장기-과업과-에이전트-개선"></a>

#### Planning과 장기 과업

여러 문서와 단계에 걸친 작업에서는 중간 결과와 남은 일을 기록한다. 근거가 바뀌었을 때 다시 수행할 단계와 최종 결과의 완료 조건을 정한다.

- <a id="topic-t4-planning-research"></a>[Agentic Data-driven Research](T4-applications-agents/T4.4-advanced-self-improving-agents.md#tech-long-horizon)
- <a id="topic-t4-planning-long-horizon"></a>[긴 문서의 스키마 구성과 정보 정합](T4-applications-agents/T4.4-advanced-self-improving-agents.md#content-planning)
- <a id="topic-t4-planning-completion"></a>[장기 과업의 완료 조건과 평가](T4-applications-agents/T4.4-advanced-self-improving-agents.md#tech-long-horizon)
- <a id="topic-t4-planning-search"></a>[Tree Search와 검증 결과에 따른 후보 선택](T4-applications-agents/T4.4-advanced-self-improving-agents.md#verifier-search)

**로드맵 실습** [Planning과 장기 과업](T4-applications-agents/T4.4-advanced-self-improving-agents.md#content-planning)

**강의에서 볼 부분**

- [CS224V 2026 가을, 10월 28일 Agentic Data-Driven Research (DataSTORM)](https://web.stanford.edu/class/cs224v/schedule.html)
- [CS224V 2026 가을, 11월 11일 SLIDERS 설계 50~65쪽](https://web.stanford.edu/class/cs224v/lectures_2026/I-sliders.pdf#page=50)
- [CS329A 2025 가을, 11월 17일 Agentic Evaluations & Long-Horizon Tasks](https://cs329a.stanford.edu/)

<a id="study-area-t4-5"></a>

### T4.5 Agent State & Memory

<a id="study-t4-memory"></a>

<a id="study-content-memory"></a>

#### 상태와 Agent Memory

중단된 작업에서 복원할 상태와 다음 대화까지 남길 기억을 나눈다. 두 사용자의 대화로 한 사람의 기억이 다른 사람의 응답에 섞이는지 확인한다.

- <a id="topic-t4-memory-state"></a>[대화 상태, Event Log와 Task State](T4-applications-agents/T4.5-agent-state-memory.md#tech-agent-state)
- <a id="topic-t4-memory-types"></a>[Working, Episodic, Semantic과 Procedural Memory](T4-applications-agents/T4.5-agent-state-memory.md#memory-types)
- <a id="topic-t4-memory-hierarchy"></a>[MemGPT와 계층형 Memory](T4-applications-agents/T4.5-agent-state-memory.md#tiered-memory)
- <a id="topic-t4-memory-maintenance"></a>[Skill Library, 기억 통합과 Memory Maintenance](T4-applications-agents/T4.5-agent-state-memory.md#memory-maintenance)
- <a id="topic-t4-memory-long-context"></a>[장기 과업의 문맥 관리와 외부 저장](T4-applications-agents/T4.5-agent-state-memory.md#tiered-memory)

**로드맵 실습** [에이전트 상태와 장기 메모리](T4-applications-agents/T4.5-agent-state-memory.md#content-memory)

**강의에서 볼 부분**

- [CS224V 2026 가을, 11월 4일 Minimizing hallucination in task-oriented agents (Genie Worksheet)](https://web.stanford.edu/class/cs224v/schedule.html)
- [CS329Z 2026 가을, 10월 12일 Agent Design Patterns & Scaffolds](https://web.stanford.edu/class/cs329z/slides/lecture06.pdf)
- [CS329Z 2026 가을, 10월 14일 Agent Memory Architectures](https://web.stanford.edu/class/cs329z/slides/lecture07.pdf)
- [CS329A 2025 가을, 11월 7일 Augmenting Agents with Memory](https://cs329a.stanford.edu/)
- [CS224V 2026 가을 11월 16일, Agent Context Management 슬라이드 50~54쪽](https://web.stanford.edu/class/cs224v/lectures_2026/I-context.pdf#page=50). 실행 기록, 에이전트가 쓴 메모, 추출한 사실을 비교한다. 62~66쪽에서는 저장한 내용을 다시 읽을 때 생기는 오류를 살펴본다.

<a id="topic-t4-optimization-personal"></a>**개인 에이전트와 사용자 모델** CS329Z 11주차 지정 읽기는 과거 행동으로 사용자 모델을 만드는 과정을 다룬다. 어떤 정보를 기억할지, 사용자 요청을 기다릴지 먼저 제안할지 함께 살펴본다. [사용자 모델과 선제적 제안](T4-applications-agents/T4.5-agent-state-memory.md#personal-agents)

<a id="study-area-t4-6"></a>

### T4.6 Multi-Agent Systems

<a id="study-t4-multi-agent"></a>

<a id="study-content-agent-frontiers"></a>

#### Multi-agent와 협업

한 에이전트가 하던 일을 둘로 나눠 본다. 다음 행동을 누가 결정하는지, 일을 넘길 때 어떤 기록과 권한이 필요한지 설계한다.

- <a id="topic-t4-multi-agent-selection"></a>[Single-agent와 Multi-agent의 선택](T4-applications-agents/T4.6-multi-agent-systems.md#team-structure)
- <a id="topic-t4-multi-agent-patterns"></a>[Orchestrator, Swarm과 Hybrid 구조](T4-applications-agents/T4.6-multi-agent-systems.md#team-structure)
- <a id="topic-t4-multi-agent-communication"></a>[Handoff, Message Board와 A2A](T4-applications-agents/T4.6-multi-agent-systems.md#handoff)
- <a id="topic-t4-multi-agent-coordination"></a>[Task Ledger, Shared Memory와 Worktree 격리](T4-applications-agents/T4.6-multi-agent-systems.md#coordination)
- <a id="topic-t4-multi-agent-failures"></a>[Multi-agent 시스템의 실패 유형](T4-applications-agents/T4.6-multi-agent-systems.md#coordination)

**로드맵 실습** [단일 실행과 협업 실행 비교](T4-applications-agents/T4.6-multi-agent-systems.md#content-agent-frontiers)

**강의에서 볼 부분**

- [CS329Z 2026 가을, 10월 19일 Multi-Agent Systems](https://web.stanford.edu/class/cs329z/slides/lecture08.pdf)

<a id="study-area-t4-7"></a>

### T4.7 Coding & Computer-Use Agents

<a id="study-t4-coding"></a>

<a id="coding-agent와-자기-개선"></a>

#### 코딩 에이전트의 실행 루프

코드를 찾아 수정하고 명령 출력과 테스트 결과를 읽는 과정을 살펴본다. [SWE-agent의 코드 탐색과 편집](T4-applications-agents/T4.7-coding-computer-use-agents.md#coding-loop)

- <a id="topic-t4-coding-architecture"></a>[Coding Agent의 도구와 실행 구조](T4-applications-agents/T4.7-coding-computer-use-agents.md#tech-coding-agents)

**로드맵 실습** [터미널 과업의 완료 확인](T4-applications-agents/T4.7-coding-computer-use-agents.md#terminal-tasks)

**강의에서 볼 부분**

- [CS329Z 2026 가을 11주차 지정 읽기, SWE-agent의 도구 설계 3절](https://arxiv.org/html/2405.15793v3#S3)
- [CS146S 2026 가을 강의계획 1주차 The Internals of Coding Agents](https://themodernsoftware.dev/)

<a id="topic-t4-coding-autonomy"></a>[화면 관측과 조작](T4-applications-agents/T4.7-coding-computer-use-agents.md#screen-actions)에서는 클릭 전후의 상태를 확인하고 예상과 달라졌을 때 멈출 조건을 정한다.

<a id="study-area-t4-8"></a>

### T4.8 Agent Optimization

여러 과업의 실행 기록으로 지시문, 가중치, 실행기를 조정하고 처음 보는 과업에서도 개선이 유지되는지 확인한다.

<a id="study-t4-optimization"></a>

<a id="study-content-self-improving"></a>

<a id="agent-optimization과-personal-agent"></a>

#### 피드백과 에이전트 최적화

한 과업 안에서 검증기로 다음 시도를 고르는 방법과 여러 과업에 걸쳐 지시문, 가중치, 실행기를 고치는 방법을 비교한다.

- <a id="topic-t4-coding-feedback"></a>[실행 결과와 Verifier를 이용한 피드백](T4-applications-agents/T4.4-advanced-self-improving-agents.md#verifier-search)
- <a id="topic-t4-coding-search"></a>[Search와 Test-time Compute를 통한 코드 개선](T4-applications-agents/T4.4-advanced-self-improving-agents.md#verifier-search)
- <a id="topic-t4-coding-evolution"></a>[Agent의 자동 설계와 Open-ended Evolution](T4-applications-agents/T4.8-agent-optimization.md#harness-improvement)
- <a id="topic-t4-optimization-prompts"></a>[MIPROv2와 GEPA의 지시문 탐색](T4-applications-agents/T4.8-agent-optimization.md#prompt-optimization)
- <a id="topic-t4-optimization-weights"></a>[Agent Rollout을 이용한 SFT, RL과 Distillation](T4-applications-agents/T4.8-agent-optimization.md#trajectory-training)
- <a id="topic-t4-optimization-choice"></a>[Prompt 최적화와 Weight 최적화의 선택](T4-applications-agents/T4.8-agent-optimization.md#tech-agent-optimization)

**로드맵 실습** [실행기 변경 전후 비교](T4-applications-agents/T4.8-agent-optimization.md#harness-improvement)

**강의에서 볼 부분**

- [CS329Z 2026 가을, 10월 21일 Optimization](https://web.stanford.edu/class/cs329z/slides/lecture09.pdf)
- [CS329A 2025 가을 강의 일정](https://cs329a.stanford.edu/)에서 다음 수업을 함께 읽을 수 있다.
  - 코드 검증과 피드백은 9월 29일 *Robust Verification*, 10월 3일 *Learning from feedback with tools/code*에서 다룬다.
  - 자기 개선은 10월 13일 *Open-Ended Evolution of Self-Improving Agents*, 10월 17일 *Self improvement with Search & Deep Research Agents*로 이어진다.
  - 응용 사례는 11월 3일 *Agentic Frameworks for Software Engineering*, 12월 1일 *Multimodal AI Agents in Robotics*에서 살펴본다.


<a id="study-flow"></a>

<a id="학습-흐름"></a>

## 로드맵 선택 실습

문서에서 근거를 찾는 앱에 도구와 승인 단계를 붙여 보는 연습이다. 아래 순서는 이 실습을 따라가는 한 가지 경로다.

| 권장 순서 | 연습할 내용 | 실습 자료 |
| --- | --- | --- |
| <a id="step-1"></a><a id="1-모델-api와-문맥"></a>1. 모델 API와 문맥 | 호출 계약과 출력 형식, 실패 처리를 구현한다. | [모델 API, 문맥과 구조화 출력](T4-applications-agents/T4.1-ai-application-engineering.md#content-api-context) |
| <a id="step-2"></a><a id="2-검색과-상태"></a>2. 검색과 상태 | 근거를 찾아 답하고, 다음 질문에서 이어 쓸 상태와 기억을 정한다. | [검색 근거와 RAG 응답](T4-applications-agents/T4.2-knowledge-applications.md#content-rag), [에이전트 상태와 장기 메모리](T4-applications-agents/T4.5-agent-state-memory.md#content-memory) |
| <a id="step-3"></a><a id="3-도구와-harness"></a>3. 도구와 실행 제어 | 도구 호출과 실행 루프, 중단과 재개를 구성한다. | [Tool Use와 MCP 연동](T4-applications-agents/T4.3-agent-systems.md#content-tools-mcp), [Agent Harness와 사람의 승인](T4-applications-agents/T4.3-agent-systems.md#content-harness) |
| <a id="step-4"></a><a id="4-사람의-개입과-평가"></a>4. 사람의 개입과 평가 | 승인과 거절을 구현하고 과업 성공과 실패를 반복 평가한다. | [도구 권한과 사람의 승인](T4-applications-agents/T4.3-agent-systems.md#action-permissions), [모델 평가, LLM Judge와 사람의 판정](T5-evaluation-trust/T5.2-evaluation-engineering.md#content-judging), [에이전트 평가와 실패 분석](T5-evaluation-trust/T5.2-evaluation-engineering.md#content-agent-evaluation), [신뢰도, 분포 변화와 지속 평가](T5-evaluation-trust/T5.1-measurement-science.md#content-reliability) |

<a id="이어서-공부할-주제"></a>

더 긴 과업으로 확장하려면 [계획과 중간 결과](T4-applications-agents/T4.4-advanced-self-improving-agents.md#content-planning), [코딩 에이전트의 자기 개선](T4-applications-agents/T4.8-agent-optimization.md#content-self-improving), [여러 에이전트의 협업](T4-applications-agents/T4.6-multi-agent-systems.md#content-agent-frontiers)을 참고한다. 업무에 적용할 때는 [T6의 프로토타입 실습](T6-product-transformation.md#finish-p3)에서 도입 전후의 효과를 비교한다.

<a id="필요한-기초"></a>

모델의 작동 원리는 [F1 AI와 계산의 기반](../foundations/F1-ai-computational.md), 도구 호출을 코드로 구현하고 테스트하는 방법은 [F2 소프트웨어 엔지니어링](../foundations/F2-software-engineering.md)에서 보충할 수 있다.

<a id="project-assessment"></a><a id="프로젝트-평가-기준"></a><a id="구현과-운영에서-함께-볼-내용"></a>

## 직접 만든 에이전트 점검하기

| 점검 항목 | 실행 결과에서 확인할 것 |
| --- | --- |
| <a id="assessment-q1"></a>품질 | 같은 평가 사례를 다시 실행해 어떤 작업이 성공했고 어디서 회귀가 생겼는지 비교한다. [T5 품질과 회귀 검사](T5-evaluation-trust.md#quality-assurance) |
| <a id="assessment-q2"></a>도구 권한 | 에이전트 자신의 권한과 사용자를 대신해 받은 권한(OBO)을 구분한다. 허용 범위를 벗어난 도구 요청이 실행 전에 차단되는지 확인한다. [T5 보안과 권한](T5-evaluation-trust.md#engineering-q2) |
| <a id="assessment-q3"></a><a id="engineering-q3"></a><a id="관측과-복구"></a>관측과 복구 | [Agent Runtime](T4-applications-agents/T4.3-agent-systems.md#tech-agent-runtime)의 실행 기록으로 중단된 작업을 재현한다. 재시도 후 같은 도구가 두 번 실행됐는지 확인한다. [T3 서비스 복구](T3-systems-inference.md#engineering-q3), [F2 장애 분석](../foundations/F2-software-engineering.md#engineering-q3) |
| <a id="assessment-q4"></a><a id="engineering-q4"></a><a id="데이터의-출처와-관리"></a>메모리 | 기억의 출처와 보존 기간을 기록한다. 사용자별로 검색하고 삭제한 내용이 다시 나타나는지 확인한다. [T1 데이터 관리](T1-data-knowledge.md#engineering-q4), [T5 데이터 검증](T5-evaluation-trust.md#engineering-q4) |
| <a id="assessment-q5"></a><a id="engineering-q5"></a><a id="비용과-자원"></a>비용과 자원 | 작업 한 건에 쓴 토큰, 도구 호출 횟수와 소요 시간을 기록해 예산과 비교한다. [T3 시스템 비용](T3-systems-inference.md#engineering-q5), [T6 제품 비용](T6-product-transformation.md#engineering-q5) |
| <a id="assessment-q6"></a><a id="engineering-q6"></a><a id="사람의-승인과-책임"></a>사람의 승인 | 승인을 거절하거나 취소한 뒤 실행이 멈추는지 확인한다. 사람이 이어받을 때 결정 이유와 담당자가 기록에 남아야 한다. [T6 업무 승인과 책임](T6-product-transformation.md#engineering-q6) |

<a id="stanford-강의와-syllabus"></a>

## 함께 읽을 Stanford 강의

| 강의 안내 | 학기 | 원문 |
| --- | --- | --- |
| <a id="cs-224n-natural-language-processing-with-deep-learning"></a>[CS224N Natural Language Processing with Deep Learning](../resources/courses/README.md#offering-stanford-cs224n-2026-winter) | 2026 겨울 | [강의계획](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/) |
| <a id="cs-336-language-modeling-from-scratch"></a>[CS336 Language Modeling from Scratch](../resources/courses/README.md#offering-stanford-cs336-2026-spring) | 2026 봄 | [강의계획](https://cs336.stanford.edu/) |
| <a id="cme-295-transformers-and-large-language-models"></a>[CME 295 Transformers and Large Language Models](../resources/courses/README.md#offering-stanford-cme295-2026-autumn) | 2026 가을 | [강의계획](https://cme295.stanford.edu/syllabus/) |
| <a id="cs-224v-agentic-ai"></a>[CS224V Agentic AI](../resources/courses/README.md#offering-stanford-cs224v-2026-autumn) | 2026 가을 | [강의계획](https://web.stanford.edu/class/cs224v/schedule.html) |
| <a id="cs-329a-self-improving-ai-agents"></a>[CS329A Self Improving AI Agents](../resources/courses/README.md#offering-stanford-cs329a-2025-autumn) | 2025 가을 | [강의계획](https://cs329a.stanford.edu/) |
| <a id="mse-203-building-and-evaluating-ai-products"></a>[MS&E 203 Building and Evaluating AI Products](../resources/courses/README.md#offering-stanford-mse203-2026-autumn) | 2026 가을 | [강의계획](https://www.msande203.com/syllabus/) |
| <a id="cs-146s-the-modern-software-developer"></a>[CS146S The Modern Software Developer](../resources/courses/README.md#offering-stanford-cs146s-2026-autumn) | 2026 가을 | [강의계획](https://themodernsoftware.dev/) |

<details>
<summary>다른 분야에서 함께 쓰는 기술</summary>

| 기술 | 소속 분야 |
| --- | --- |
| [Control & Dynamics](../applications/domains/robotics.md#tech-control-dynamics) | [D.robotics Robotics Preparation](../applications/domains/robotics.md#area-d-robotics) |
| [Authentication & OAuth Integration](../foundations/F2-software-engineering/F2.2-software-architecture-design.md#tech-oauth-identity) | [F2.2 Software Architecture & Design](../foundations/F2-software-engineering/F2.2-software-architecture-design.md#area-f2-2) |
| [Reusable Agent Skills](../foundations/F2-software-engineering/F2.4-ai-native-development.md#tech-agent-skills) | [F2.4 AI-Native Development](../foundations/F2-software-engineering/F2.4-ai-native-development.md#area-f2-4) |
| [LLM-as-a-Judge](T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-llm-judge) | [T5.2 Evaluation Engineering](T5-evaluation-trust/T5.2-evaluation-engineering.md#area-t5-2) |

</details>
