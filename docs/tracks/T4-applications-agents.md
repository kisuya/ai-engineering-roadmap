# T4 Applications & Agents

문서에서 근거를 찾아 답하는 앱을 만들고, 도구를 호출해 여러 단계의 일을 처리하는 에이전트로 확장한다.

<a id="학습할-내용"></a><a id="학습-목표"></a><a id="세부-영역"></a>

| 세부 영역 | 배우는 내용 |
| --- | --- |
| [T4.1 AI Application Engineering](T4-applications-agents/T4.1-ai-application-engineering.md) | 모델 API에 보낼 지시와 문맥을 고르고, 앱에서 응답 형식을 검증한다. |
| [T4.2 Knowledge Applications](T4-applications-agents/T4.2-knowledge-applications.md) | RAG로 질문에 맞는 문서를 검색하고, 답변이 인용한 자료에서 근거를 확인한다. |
| [T4.3 Agent Systems](T4-applications-agents/T4.3-agent-systems.md) | 에이전트가 쓸 도구와 권한을 정하고, 실행 상태와 메모리를 관리한다. 여러 에이전트가 일을 나눌 때는 중간 결과를 어떻게 넘길지 설계한다. |
| [T4.4 Advanced & Self-Improving Agents](T4-applications-agents/T4.4-advanced-self-improving-agents.md) | 긴 과업을 나누고, 실행 기록과 테스트 결과를 바탕으로 계획이나 에이전트 구성을 개선한다. |

<a id="courses"></a><a id="cs-329z-engineering-ai-agents"></a><a id="관련-학습-과정"></a><a id="통합-프로젝트"></a>

## Stanford CS329Z Engineering AI Agents

2026년 가을 [주차별 강의와 제출 일정](../resources/courses/CS329Z-2026-autumn.md#schedule)에서 각 주의 주제와 공개된 슬라이드, 영상을 볼 수 있다.

- [HW1. 이메일 검색 에이전트 구현](../resources/courses/CS329Z-2026-autumn.md#hw1)
- [HW2. 에이전트를 시험할 과제와 채점기 설계](../resources/courses/CS329Z-2026-autumn.md#hw2)
- [학기 프로젝트. 자유 주제로 에이전트 설계와 평가](../resources/courses/CS329Z-2026-autumn.md#project). 두 과제와 병행한다.

<a id="technology-map"></a><a id="세부-기술-지도"></a>

<details>
<summary>세부 기술 지도와 구현 선수지식</summary>

![T4의 네 세부 영역과 소속 기술](../resources/maps/technology-map-t4.svg)

<a id="prerequisites"></a>

지도에서 상자는 같은 영역의 기술을 묶는다. 구현에 필요한 선수지식은 기술마다 다르다. 예를 들어 Agentic RAG에서 검색 결과를 보고 재검색 여부를 결정하려면 [에이전트의 실행 루프](T4-applications-agents/T4.3-agent-systems.md#tech-agent-harness)를 알아야 한다.

</details>

<a id="area-t4"></a>

## 세부 영역별 학습

<a id="study-area-t4-1"></a>

### AI Application Engineering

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

**로드맵 실습** [모델 API, 문맥과 구조화 출력](T4-applications-agents/T4.1-ai-application-engineering.md#content-api-context)

**강의에서 볼 부분**

- [CS329Z 2026 가을, 9월 28일 LLMs for Builders](https://web.stanford.edu/class/cs329z/slides/lecture02.pdf)
- [MS&E 203 2026 가을 준비 모듈 2 APIs, Data, and Hosting (동등한 선수지식이 있으면 면제 가능)](https://www.msande203.com/syllabus/)
- [CS224V 2026 가을, 11월 4일 Minimizing hallucination in task-oriented agents (Genie Worksheet)](https://web.stanford.edu/class/cs224v/schedule.html)

<a id="study-t4-context"></a>

#### Prompt와 Context Engineering

지시, 예시, 검색한 문서와 실행 기록 가운데 이번 요청에 필요한 내용을 고른다. 입력이 길어지면 어떤 기록을 요약하고 어떤 근거를 원문으로 남길지 정한다.

- <a id="topic-t4-context-prompt"></a>[Prompt와 Few-shot Demonstration](T4-applications-agents/T4.1-ai-application-engineering.md#tech-prompt-context)
- <a id="topic-t4-context-context"></a>[Context Length와 Context Engineering](T4-applications-agents/T4.1-ai-application-engineering.md#tech-prompt-context)
- <a id="topic-t4-context-compaction"></a>[Context Compaction, Masking과 Isolation](T4-applications-agents/T4.1-ai-application-engineering.md#tech-prompt-context)
- <a id="topic-t4-context-skills"></a>[Skills와 Plugin으로 문맥과 절차 확장](T4-applications-agents/T4.1-ai-application-engineering.md#tech-prompt-context)

**로드맵 실습** [모델 API, 문맥과 구조화 출력](T4-applications-agents/T4.1-ai-application-engineering.md#content-api-context)

**강의에서 볼 부분**

- [CS224N 2026 겨울, 2월 3일 Efficient Adaptation (Prompting + PEFT)](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/)
- [CS329Z 2026 가을, 10월 21일 Optimization](https://web.stanford.edu/class/cs329z/slides/lecture09.pdf)
- [CS329Z 2026 가을, 9월 28일 LLMs for Builders](https://web.stanford.edu/class/cs329z/slides/lecture02.pdf)
- [CS329Z 2026 가을, 10월 12일 Agent Design Patterns & Scaffolds](https://web.stanford.edu/class/cs329z/slides/lecture06.pdf)
- [CME 295 2026 가을 6강 AI Agents](https://cme295.stanford.edu/syllabus/)

<a id="study-area-t4-2"></a>

### Knowledge Applications

검색과 생성을 결합하고 구조 및 비구조 지식을 활용하는 애플리케이션을 만든다.

<a id="study-t4-rag"></a>

<a id="study-content-rag"></a>

<a id="rag의-검색-결과와-인용-대조"></a>

#### RAG와 지식 응용

질문에 맞는 문서를 고르고, 답변에 적힌 인용이 실제로 모델에 보낸 문서에 있는지 확인한다. 검색에서 문서를 놓친 경우와 모델이 문서를 잘못 인용한 경우를 실행 기록으로 구별한다. [계약 문구 검토 실습](../applications/domains/legal.md)에서는 답변이 인용한 조항의 버전과 예외 조건을 대조한다.

- <a id="topic-t4-rag-pipeline"></a>[검색, 생성과 검증을 연결하는 RAG Pipeline](T4-applications-agents/T4.2-knowledge-applications.md#tech-rag)
- <a id="topic-t4-rag-grounding"></a>[출처에 근거한 응답과 Hallucination 점검](T4-applications-agents/T4.2-knowledge-applications.md#tech-rag)
- <a id="topic-t4-rag-agentic"></a>[Self-RAG와 검색을 수행하는 Agent](T4-applications-agents/T4.2-knowledge-applications.md#tech-agentic-rag)
- <a id="topic-t4-rag-hybrid"></a>[구조 및 비구조 지식을 사용하는 앱](T4-applications-agents/T4.2-knowledge-applications.md#tech-knowledge-apps)

[검색 근거와 RAG 응답](T4-applications-agents/T4.2-knowledge-applications.md#content-rag)에서 날짜가 다른 규정을 비교한다. 직접 실행하려면 [문서 도우미 실습의 시작 코드](../resources/document_qa/README.md)로 [검색 방식에 따른 응답과 인용](../resources/document_qa/README.md#compare-context)을 비교한다.

**강의에서 볼 부분**

- CS329Z 2026 가을 9월 30일 [RAG + Agents 슬라이드 (PDF)](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf), [전체 강의 일정](https://cs329z.stanford.edu/#schedule)
- [CS224V 2026 가을, 10월 19일 How to RAG without hallucination (WikiChat)](https://web.stanford.edu/class/cs224v/schedule.html)
- [CS224V 2026 가을, 11월 2일 Querying Hybrid Data (SUQL)](https://web.stanford.edu/class/cs224v/schedule.html)

<a id="study-area-t4-3"></a>

### Agent Systems

도구 연동과 실행 제어, 상태와 메모리, 계획과 협업, 사람의 개입을 설계한다.

<a id="study-t4-tools"></a>

<a id="study-content-tools-mcp"></a>

<a id="도구-실행과-메모리"></a>

#### Tool Use와 MCP

모델이 제안한 도구 이름과 인자를 스키마에 대조하고, 현재 사용자가 그 도구를 호출할 권한이 있는지 확인한다.

- <a id="topic-t4-tools-function-calling"></a>[Tool Definition, REST와 Function Calling](T4-applications-agents/T4.3-agent-systems.md#tech-tool-use)
- <a id="topic-t4-tools-mcp"></a>[MCP의 Server, Client, Tool과 Transport](T4-applications-agents/T4.3-agent-systems.md#tech-mcp)
- <a id="topic-t4-tools-selection"></a>[여러 API 중 도구를 선택하는 방법](T4-applications-agents/T4.3-agent-systems.md#tech-tool-use)
- <a id="topic-t4-tools-failures"></a>[Tool Use의 실패 유형과 평가](T4-applications-agents/T4.3-agent-systems.md#tech-tool-use)

**로드맵 실습** [Tool Use와 MCP 연동](T4-applications-agents/T4.3-agent-systems.md#content-tools-mcp)

**강의에서 볼 부분**

- [CS329Z 2026 가을, 10월 5일 Tool Use & Function Calling](https://web.stanford.edu/class/cs329z/slides/lecture04.pdf)
- [CS146S 2026 가을 강의계획 2주차 Advanced Context Engineering](https://themodernsoftware.dev/)

<a id="study-t4-harness"></a>

<a id="study-content-harness"></a>

#### Agent Harness와 실행 제어

도구 호출을 실행 루프에 연결한다. 승인이 필요한 작업을 보류하고, 요청이 거절되면 실행을 멈추는 과정을 따라간다.

- <a id="topic-t4-harness-workflow"></a>[Workflow와 Agent, Agent Loop](T4-applications-agents/T4.3-agent-systems.md#tech-agent-harness)
- <a id="topic-t4-harness-patterns"></a>[ReAct, Reflexion, CodeAct와 ReWOO](T4-applications-agents/T4.3-agent-systems.md#tech-agent-harness)
- <a id="topic-t4-harness-frameworks"></a>[DSPy, LangGraph와 Durable Orchestration](T4-applications-agents/T4.3-agent-systems.md#tech-workflow-orchestration)
- <a id="topic-t4-harness-approval"></a>[Human-in-the-Loop와 승인 경계](T4-applications-agents/T4.3-agent-systems.md#tech-human-in-loop)

**로드맵 실습** [Agent Harness와 사람의 승인](T4-applications-agents/T4.3-agent-systems.md#content-harness)

**강의에서 볼 부분**

- [CS329Z 2026 가을, 10월 12일 Agent Design Patterns & Scaffolds](https://web.stanford.edu/class/cs329z/slides/lecture06.pdf)
- [CS146S 2026 가을 강의계획 1주차 The Internals of Coding Agents](https://themodernsoftware.dev/)
- [CS329Z 2026 가을, 10월 7일 Frameworks & Orchestration](https://web.stanford.edu/class/cs329z/slides/lecture05.pdf)
- [CS329Z 2026 가을 17강, Agent Safety & Guardrails 슬라이드 55쪽](https://web.stanford.edu/class/cs329z/slides/lecture17.pdf#page=55). 도구의 실행 권한을 분리하는 예를 본다.
- [CS329Z 2026 가을 HW1 13~14번, PDF 20~22쪽](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf)

<a id="study-t4-memory"></a>

<a id="study-content-memory"></a>

#### 상태와 Agent Memory

중단된 작업에서 복원할 상태와 다음 대화까지 남길 기억을 나눈다. 두 사용자의 대화로 한 사람의 기억이 다른 사람의 응답에 섞이는지 확인한다.

- <a id="topic-t4-memory-state"></a>[대화 상태, Event Log와 Task State](T4-applications-agents/T4.3-agent-systems.md#tech-agent-state)
- <a id="topic-t4-memory-types"></a>[Working, Episodic, Semantic과 Procedural Memory](T4-applications-agents/T4.3-agent-systems.md#tech-agent-memory)
- <a id="topic-t4-memory-hierarchy"></a>[MemGPT와 계층형 Memory](T4-applications-agents/T4.3-agent-systems.md#tech-agent-memory)
- <a id="topic-t4-memory-maintenance"></a>[Skill Library, 기억 통합과 Memory Maintenance](T4-applications-agents/T4.3-agent-systems.md#tech-agent-memory)
- <a id="topic-t4-memory-long-context"></a>[장기 과업의 문맥 관리와 외부 저장](T4-applications-agents/T4.3-agent-systems.md#tech-agent-memory)

**로드맵 실습** [에이전트 상태와 장기 메모리](T4-applications-agents/T4.3-agent-systems.md#content-memory)

**강의에서 볼 부분**

- [CS224V 2026 가을, 11월 4일 Minimizing hallucination in task-oriented agents (Genie Worksheet)](https://web.stanford.edu/class/cs224v/schedule.html)
- [CS329Z 2026 가을, 10월 12일 Agent Design Patterns & Scaffolds](https://web.stanford.edu/class/cs329z/slides/lecture06.pdf)
- [CS329Z 2026 가을, 10월 14일 Agent Memory Architectures](https://web.stanford.edu/class/cs329z/slides/lecture07.pdf)
- [CS329A 2025 가을, 11월 7일 Augmenting Agents with Memory](https://cs329a.stanford.edu/)
- [CS224V 2026 가을 11월 16일, Agent Context Management 슬라이드 50~54쪽](https://web.stanford.edu/class/cs224v/lectures_2026/I-context.pdf#page=50). 실행 기록, 에이전트가 쓴 메모, 추출한 사실을 비교한다. 62~66쪽에서는 저장한 내용을 다시 읽을 때 생기는 오류를 살펴본다.

#### Planning & Reasoning

하나의 목표를 하위 작업으로 나누고 다음에 실행할 행동을 고른다. 여러 후보 계획이 있을 때 어떤 기준으로 탐색을 계속하거나 멈출지 살펴본다.

- <a id="topic-t4-planning-planning"></a>[Multi-step Reasoning과 작업 분해](T4-applications-agents/T4.3-agent-systems.md#tech-planning)
- <a id="topic-t4-planning-search"></a>[Tree Search와 계획 및 실행의 결합](T4-applications-agents/T4.3-agent-systems.md#tech-planning)

**로드맵 실습** [Planning과 장기 과업](T4-applications-agents/T4.4-advanced-self-improving-agents.md#content-planning)

**강의에서 볼 부분**

- [CS329A 2025 가을, 10월 6일 Multi-step Reasoning/Planning](https://cs329a.stanford.edu/)

<a id="study-t4-multi-agent"></a>

<a id="study-content-agent-frontiers"></a>

#### Multi-agent와 협업

한 에이전트가 하던 일을 둘로 나눠 본다. 다음 행동을 누가 결정하는지, 일을 넘길 때 어떤 기록과 권한이 필요한지 설계한다.

- <a id="topic-t4-multi-agent-selection"></a>[Single-agent와 Multi-agent의 선택](T4-applications-agents/T4.3-agent-systems.md#tech-multi-agent)
- <a id="topic-t4-multi-agent-patterns"></a>[Orchestrator, Swarm과 Hybrid 구조](T4-applications-agents/T4.3-agent-systems.md#tech-multi-agent)
- <a id="topic-t4-multi-agent-communication"></a>[Handoff, Message Board와 A2A](T4-applications-agents/T4.3-agent-systems.md#tech-multi-agent)
- <a id="topic-t4-multi-agent-coordination"></a>[Task Ledger, Shared Memory와 Worktree 격리](T4-applications-agents/T4.3-agent-systems.md#tech-multi-agent)
- <a id="topic-t4-multi-agent-failures"></a>[Multi-agent 시스템의 실패 유형](T4-applications-agents/T4.3-agent-systems.md#tech-multi-agent)

**로드맵 실습** [Multi-agent와 Agent Optimization](T4-applications-agents/T4.3-agent-systems.md#content-agent-frontiers)

**강의에서 볼 부분**

- [CS329Z 2026 가을, 10월 19일 Multi-Agent Systems](https://web.stanford.edu/class/cs329z/slides/lecture08.pdf)

<a id="study-area-t4-4"></a>

### Advanced & Self-Improving Agents

장기 과업과 코드 및 컴퓨터 조작을 수행하는 에이전트, 자기 개선과 최적화를 다룬다.

<a id="study-t4-planning"></a>

<a id="study-content-planning"></a>

<a id="장기-과업과-에이전트-개선"></a>

#### Planning과 장기 과업

여러 문서와 단계에 걸친 작업에서는 중간 결과와 남은 일을 기록한다. 근거가 바뀌었을 때 다시 수행할 단계와 최종 결과의 완료 조건을 정한다.

- <a id="topic-t4-planning-research"></a>[Agentic Data-driven Research](T4-applications-agents/T4.4-advanced-self-improving-agents.md#tech-long-horizon)
- <a id="topic-t4-planning-long-horizon"></a>[긴 문서의 Schema 구성과 정보 정합](T4-applications-agents/T4.4-advanced-self-improving-agents.md#tech-long-horizon)
- <a id="topic-t4-planning-completion"></a>[장기 과업의 완료 조건과 평가](T4-applications-agents/T4.4-advanced-self-improving-agents.md#tech-long-horizon)

**로드맵 실습** [Planning과 장기 과업](T4-applications-agents/T4.4-advanced-self-improving-agents.md#content-planning)

**강의에서 볼 부분**

- [CS224V 2026 가을, 10월 28일 Agentic Data-Driven Research (DataSTORM)](https://web.stanford.edu/class/cs224v/schedule.html)
- [CS224V 2026 가을, 11월 11일 Long-Context Long-Horizon Deep Researcher (SLIDERS)](https://web.stanford.edu/class/cs224v/schedule.html)
- [CS329A 2025 가을, 11월 17일 Agentic Evaluations & Long-Horizon Tasks](https://cs329a.stanford.edu/)

<a id="study-t4-coding"></a>

<a id="study-content-self-improving"></a>

#### Coding Agent와 자기 개선

코딩 에이전트가 테스트 결과를 읽고 코드를 수정하는 과정을 살펴본다. 프롬프트나 도구 구성까지 바꾼 경우에는 개선에 쓰지 않은 문제로 효과를 확인한다.

- <a id="topic-t4-coding-architecture"></a>[Coding Agent의 도구와 실행 구조](T4-applications-agents/T4.4-advanced-self-improving-agents.md#tech-coding-agents)
- <a id="topic-t4-coding-feedback"></a>[실행 결과와 Verifier를 이용한 피드백](T4-applications-agents/T4.4-advanced-self-improving-agents.md#tech-self-improving-agents)
- <a id="topic-t4-coding-search"></a>[Search와 Test-time Compute를 통한 코드 개선](T4-applications-agents/T4.4-advanced-self-improving-agents.md#tech-coding-agents)
- <a id="topic-t4-coding-evolution"></a>[Agent의 자동 설계와 Open-ended Evolution](T4-applications-agents/T4.4-advanced-self-improving-agents.md#tech-self-improving-agents)
- <a id="topic-t4-coding-autonomy"></a>[멀티모달 Agent와 자율 시스템의 응용](T4-applications-agents/T4.4-advanced-self-improving-agents.md#tech-self-improving-agents)

**로드맵 실습** [Coding Agent 구현과 자기 개선](T4-applications-agents/T4.4-advanced-self-improving-agents.md#content-self-improving)

**강의에서 볼 부분**

- [CS146S 2026 가을 강의계획 1주차 The Internals of Coding Agents](https://themodernsoftware.dev/)
- [CS329A 2025 가을 강의 일정](https://cs329a.stanford.edu/)에서 다음 수업을 함께 읽을 수 있다.
  - 코드 검증과 피드백은 9월 29일 *Robust Verification*, 10월 3일 *Learning from feedback with tools/code*에서 다룬다.
  - 자기 개선은 10월 13일 *Open-Ended Evolution of Self-Improving Agents*, 10월 17일 *Self improvement with Search & Deep Research Agents*로 이어진다.
  - 응용 사례는 11월 3일 *Agentic Frameworks for Software Engineering*, 12월 1일 *Multimodal AI Agents in Robotics*에서 살펴본다.

<a id="study-t4-optimization"></a>

#### Agent Optimization과 Personal Agent

프롬프트와 도구 구성을 바꾸는 방법, 실행 기록으로 모델 가중치를 훈련하는 방법을 비교한다. 개인 에이전트에서는 사용자의 상황에 따라 다음 행동을 고르는 문제를 다룬다.

- <a id="topic-t4-optimization-prompts"></a>[MIPROv2, OPRO, TextGrad와 GEPA](T4-applications-agents/T4.4-advanced-self-improving-agents.md#tech-agent-optimization)
- <a id="topic-t4-optimization-weights"></a>[Agent Rollout을 이용한 SFT, RL과 Distillation](T4-applications-agents/T4.4-advanced-self-improving-agents.md#tech-agent-optimization)
- <a id="topic-t4-optimization-choice"></a>[Prompt 최적화와 Weight 최적화의 선택](T4-applications-agents/T4.4-advanced-self-improving-agents.md#tech-agent-optimization)
- <a id="topic-t4-optimization-personal"></a>[Proactive Agent, User Model과 Next Action Prediction](T4-applications-agents/T4.4-advanced-self-improving-agents.md#tech-agent-optimization) (예정 강의 주제)

**로드맵 실습** [Multi-agent와 Agent Optimization](T4-applications-agents/T4.3-agent-systems.md#content-agent-frontiers)

**강의에서 볼 부분**

- [CS329Z 2026 가을, 10월 21일 Optimization](https://web.stanford.edu/class/cs329z/slides/lecture09.pdf)
- [CS329Z 2026 가을, 12월 2일 Personal Agents](https://cs329z.stanford.edu/#schedule) (예정)

화면을 읽고 UI를 직접 조작하는 에이전트의 관측과 행동은 [Computer-Use Agents](T4-applications-agents/T4.4-advanced-self-improving-agents.md#tech-computer-use)에서 살펴본다.

<a id="study-flow"></a>

<a id="학습-흐름"></a>

## 로드맵 선택 실습

문서에서 근거를 찾는 앱에 도구와 승인 단계를 붙여 보는 연습이다. 아래 순서는 이 실습을 따라가는 한 가지 경로다.

| 권장 순서 | 연습할 내용 | 실습 자료 |
| --- | --- | --- |
| <a id="step-1"></a><a id="1-모델-api와-문맥"></a>1. 모델 API와 문맥 | 호출 계약과 출력 형식, 실패 처리를 구현한다. | [모델 API, 문맥과 구조화 출력](T4-applications-agents/T4.1-ai-application-engineering.md#content-api-context) |
| <a id="step-2"></a><a id="2-검색과-상태"></a>2. 검색과 상태 | 근거를 찾아 답하고, 다음 질문에서 이어 쓸 상태와 기억을 정한다. | [검색 근거와 RAG 응답](T4-applications-agents/T4.2-knowledge-applications.md#content-rag), [에이전트 상태와 장기 메모리](T4-applications-agents/T4.3-agent-systems.md#content-memory) |
| <a id="step-3"></a><a id="3-도구와-harness"></a>3. 도구와 실행 제어 | 도구 호출과 실행 루프, 중단과 재개를 구성한다. | [Tool Use와 MCP 연동](T4-applications-agents/T4.3-agent-systems.md#content-tools-mcp), [Agent Harness와 사람의 승인](T4-applications-agents/T4.3-agent-systems.md#content-harness) |
| <a id="step-4"></a><a id="4-사람의-개입과-평가"></a>4. 사람의 개입과 평가 | 승인과 취소를 구현하고 과업 성공과 실패를 반복 평가한다. | [Agent Harness와 사람의 승인](T4-applications-agents/T4.3-agent-systems.md#content-harness), [모델 평가, LLM Judge와 사람의 판정](T5-evaluation-trust/T5.2-evaluation-engineering.md#content-judging), [에이전트 평가와 실패 분석](T5-evaluation-trust/T5.2-evaluation-engineering.md#content-agent-evaluation), [신뢰도, 분포 변화와 지속 평가](T5-evaluation-trust/T5.1-measurement-science.md#content-reliability) |

<a id="이어서-공부할-주제"></a>

더 긴 과업으로 확장하려면 [계획과 중간 결과](T4-applications-agents/T4.4-advanced-self-improving-agents.md#content-planning), [코딩 에이전트의 자기 개선](T4-applications-agents/T4.4-advanced-self-improving-agents.md#content-self-improving), [여러 에이전트의 협업](T4-applications-agents/T4.3-agent-systems.md#content-agent-frontiers)을 참고한다. 업무에 적용할 때는 [T6의 프로토타입 실습](T6-product-transformation.md#finish-p3)에서 도입 전후의 효과를 비교한다.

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
