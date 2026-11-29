# T4 Applications & Agents

모델에 지시와 자료를 전달하는 앱을 만들고, 검색 결과로 답의 근거를 확인한다. 도구를 실행하는 에이전트에서는 어떤 작업을 허용할지, 진행 상태를 어디에 저장할지, 언제 멈출지도 설계한다.

[Stanford CS329Z 2026년 가을 강의](../resources/courses/CS329Z-2026-autumn.md#schedule)에서는 [HW1](../resources/courses/CS329Z-2026-autumn.md#hw1)에서 이메일을 검색하는 에이전트를 만들고, [HW2](../resources/courses/CS329Z-2026-autumn.md#hw2)에서 에이전트의 능력을 평가할 과제를 설계한다. 두 과제와 함께 [자유 주제 프로젝트](../resources/courses/CS329Z-2026-autumn.md#project)를 진행한다.

<a id="학습할-내용"></a>

<a id="학습-목표"></a>

## 세부 영역

- [AI Application Engineering](#study-area-t4-1)에서 모델에 전달할 문맥과 응답 형식을 정한다.
- [Knowledge Applications](#study-area-t4-2)에서 질문에 맞는 자료를 검색하고 답변의 근거를 확인한다.
- [Agent Systems](#study-area-t4-3)에서 도구 호출과 실행 상태, 사람의 승인을 연결한다.
- [Advanced & Self-Improving Agents](#study-area-t4-4)에서 장기 과업을 나누고 실행 기록을 바탕으로 에이전트를 개선한다.

<a id="technology-map"></a>
<a id="세부-기술-지도"></a>

<details>
<summary>세부 기술 지도</summary>

![T4의 세부 영역과 소속 기술](../resources/maps/technology-map-t4.svg)

<a id="prerequisites"></a>

상자는 같은 분야에 속한 기술을 묶습니다. 각 기술의 정의와 구현에 필요한 선수지식은 [기술별 설명](../resources/technology-catalog.md#area-t4)에서 확인할 수 있습니다.

</details>

<a id="study-area-t4-1"></a>

### AI Application Engineering

모델 API 호출과 응답 처리, 프롬프트와 문맥 구성, 구조화 출력을 다룬다.

<a id="study-t4-api"></a>

<a id="study-content-api-context"></a>

#### 모델 API와 입출력

요청에 넣을 문맥과 응답에 필요한 필드를 정한다. 호출이 성공해도 답변이나 인용 ID가 빠질 수 있으므로, 응답을 사용하기 전에 앱에서 무엇을 검사할지 정한다.

- <a id="topic-t4-api-api"></a>[LLM API 호출과 모델 응답](../resources/technology-catalog.md#tech-llm-api)
- <a id="topic-t4-api-sampling"></a>[Decoding Strategy와 생성 파라미터](../resources/topics.md#lab-decoding)
- <a id="topic-t4-api-structured"></a>[Structured Output과 Constrained Decoding](../resources/technology-catalog.md#tech-structured-output)
- <a id="topic-t4-api-contract"></a>[앱의 입력, 모델 출력과 처리 경계](../resources/technology-catalog.md#tech-structured-output)

**설명과 실습**: [모델 API, 문맥과 구조화 출력](../resources/topics.md#content-api-context)

**강의에서 볼 부분**

- [CS 329Z 2026 가을: Sep 28: LLMs for Builders](https://cs329z.stanford.edu/)
- [MS&E 203 2026 가을: Onboarding Module 2: APIs, Data, and Hosting (equivalent background permits exemption)](https://www.msande203.com/syllabus/)
- [CS 224V 2026 가을: Nov 4: Minimizing hallucination in task-oriented agents (Genie Worksheet)](https://web.stanford.edu/class/cs224v/schedule.html)

<a id="study-t4-context"></a>

#### Prompt와 Context Engineering

모델에 전달할 지시와 자료, 실행 문맥을 설계한다.

- <a id="topic-t4-context-prompt"></a>[Prompt와 Few-shot Demonstration](../resources/technology-catalog.md#tech-prompt-context)
- <a id="topic-t4-context-context"></a>[Context Length와 Context Engineering](../resources/technology-catalog.md#tech-prompt-context)
- <a id="topic-t4-context-compaction"></a>[Context Compaction, Masking과 Isolation](../resources/technology-catalog.md#tech-prompt-context)
- <a id="topic-t4-context-skills"></a>[Skills와 Plugin으로 문맥과 절차 확장](../resources/technology-catalog.md#tech-prompt-context)

**설명과 실습**: [모델 API, 문맥과 구조화 출력](../resources/topics.md#content-api-context)

**강의에서 볼 부분**

- [CS 224N 2026 겨울: Feb 3: Efficient Adaptation (Prompting + PEFT)](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/)
- [CS 329Z 2026 가을: Oct 21: Optimization](https://cs329z.stanford.edu/)
- [CS 329Z 2026 가을: Sep 28: LLMs for Builders](https://cs329z.stanford.edu/)
- [CS 329Z 2026 가을: Oct 12: Agent Design Patterns & Scaffolds](https://cs329z.stanford.edu/)
- [CME 295 2026 가을: Lecture 6: AI Agents](https://cme295.stanford.edu/syllabus/)


<a id="study-area-t4-2"></a>

### Knowledge Applications

검색과 생성을 결합하고 구조 및 비구조 지식을 활용하는 애플리케이션을 만든다.

<a id="study-t4-rag"></a>

<a id="study-content-rag"></a>

#### RAG와 지식 응용

질문에 맞는 문서를 고르고, 답변에 적힌 인용이 실제로 모델에 보낸 문서에 있는지 확인한다. 검색에서 문서를 놓친 경우와 모델이 문서를 잘못 인용한 경우를 실행 기록으로 구별한다. [계약 문구 검토 실습](../applications/domains/legal.md)에서는 답변이 인용한 조항의 버전과 예외 조건을 대조한다.

- <a id="topic-t4-rag-pipeline"></a>[검색, 생성과 검증을 연결하는 RAG Pipeline](../resources/technology-catalog.md#tech-rag)
- <a id="topic-t4-rag-grounding"></a>[출처에 근거한 응답과 Hallucination 점검](../resources/technology-catalog.md#tech-rag)
- <a id="topic-t4-rag-agentic"></a>[Self-RAG와 검색을 수행하는 Agent](../resources/technology-catalog.md#tech-agentic-rag)
- <a id="topic-t4-rag-hybrid"></a>[구조 및 비구조 지식을 사용하는 앱](../resources/technology-catalog.md#tech-knowledge-apps)

[검색 근거와 RAG 응답](../resources/topics.md#content-rag)에서 날짜가 다른 규정을 비교한다. [문서 도우미 실습](../resources/document_qa/README.md#compare-context)에서는 검색 결과와 실제 인용을 코드로 확인한다.

**강의에서 볼 부분**

- CS329Z 2026 가을 9월 30일 [RAG + Agents 슬라이드 (PDF)](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf) / [전체 강의 일정](https://cs329z.stanford.edu/#schedule)
- [CS 224V 2026 가을: Oct 19: How to RAG without hallucination (WikiChat)](https://web.stanford.edu/class/cs224v/schedule.html)
- [CS 224V 2026 가을: Nov 2: Querying Hybrid Data (SUQL)](https://web.stanford.edu/class/cs224v/schedule.html)


<a id="study-area-t4-3"></a>

### Agent Systems

도구 연동과 실행 제어, 상태와 메모리, 계획과 협업, 사람의 개입을 설계한다.

<a id="study-t4-tools"></a>

<a id="study-content-tools-mcp"></a>

#### Tool Use와 MCP

모델의 도구 선택과 실제 실행을 연결한다.

- <a id="topic-t4-tools-function-calling"></a>[Tool Definition, REST와 Function Calling](../resources/technology-catalog.md#tech-tool-use)
- <a id="topic-t4-tools-mcp"></a>[MCP의 Server, Client, Tool과 Transport](../resources/technology-catalog.md#tech-mcp)
- <a id="topic-t4-tools-selection"></a>[여러 API 중 도구를 선택하는 방법](../resources/technology-catalog.md#tech-tool-use)
- <a id="topic-t4-tools-failures"></a>[Tool Use의 실패 유형과 평가](../resources/technology-catalog.md#tech-tool-use)

**설명과 실습**: [Tool Use와 MCP 연동](../resources/topics.md#content-tools-mcp)

**강의에서 볼 부분**

- [CS 329Z 2026 가을: Oct 5: Tool Use & Function Calling](https://cs329z.stanford.edu/)
- [CS 146S 2026 가을: Syllabus tab / Week 2: Advanced Context Engineering](https://themodernsoftware.dev/)

<a id="study-t4-harness"></a>

<a id="study-content-harness"></a>

#### Agent Harness와 실행 제어

호출과 도구, 상태를 묶고 실행 경계를 정한다.

- <a id="topic-t4-harness-workflow"></a>[Workflow와 Agent, Agent Loop](../resources/technology-catalog.md#tech-agent-harness)
- <a id="topic-t4-harness-patterns"></a>[ReAct, Reflexion, CodeAct와 ReWOO](../resources/technology-catalog.md#tech-agent-harness)
- <a id="topic-t4-harness-frameworks"></a>[DSPy, LangGraph와 Durable Orchestration](../resources/technology-catalog.md#tech-workflow-orchestration)
- <a id="topic-t4-harness-approval"></a>[Human-in-the-Loop와 승인 경계](../resources/technology-catalog.md#tech-human-in-loop)

**설명과 실습**: [Agent Harness와 사람의 승인](../resources/topics.md#content-harness)

**강의에서 볼 부분**

- [CS 329Z 2026 가을: Oct 12: Agent Design Patterns & Scaffolds](https://cs329z.stanford.edu/)
- [CS 146S 2026 가을: Syllabus tab / Week 1: The Internals of Coding Agents](https://themodernsoftware.dev/)
- [CS 329Z 2026 가을: Oct 7: Frameworks & Orchestration](https://cs329z.stanford.edu/)
- [CS329Z 2026 가을 17강, Agent Safety & Guardrails 슬라이드 55쪽](https://web.stanford.edu/class/cs329z/slides/lecture17.pdf#page=55). 도구의 실행 권한을 분리하는 예를 본다.
- [CS 329Z 2026 가을: HW1 problems 13–14, PDF 20, 21, 22쪽](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf)

<a id="study-t4-memory"></a>

<a id="study-content-memory"></a>

#### 상태와 Agent Memory

현재 작업의 상태와 장기적으로 남길 기억을 나눈다.

- <a id="topic-t4-memory-state"></a>[대화 상태, Event Log와 Task State](../resources/technology-catalog.md#tech-agent-state)
- <a id="topic-t4-memory-types"></a>[Working, Episodic, Semantic과 Procedural Memory](../resources/technology-catalog.md#tech-agent-memory)
- <a id="topic-t4-memory-hierarchy"></a>[MemGPT와 계층형 Memory](../resources/technology-catalog.md#tech-agent-memory)
- <a id="topic-t4-memory-maintenance"></a>[Skill Library, 기억 통합과 Memory Maintenance](../resources/technology-catalog.md#tech-agent-memory)
- <a id="topic-t4-memory-long-context"></a>[장기 과업의 문맥 관리와 외부 저장](../resources/technology-catalog.md#tech-agent-memory)

**설명과 실습**: [에이전트 상태와 장기 메모리](../resources/topics.md#content-memory)

**강의에서 볼 부분**

- [CS 224V 2026 가을: Nov 4: Minimizing hallucination in task-oriented agents (Genie Worksheet)](https://web.stanford.edu/class/cs224v/schedule.html)
- [CS 329Z 2026 가을: Oct 12: Agent Design Patterns & Scaffolds](https://cs329z.stanford.edu/)
- [CS 329Z 2026 가을: Oct 14: Agent Memory Architectures](https://cs329z.stanford.edu/)
- [CS 329A 2025 가을: Nov 7: Augmenting Agents with Memory](https://cs329a.stanford.edu/)
- [CS224V 2026 가을 11월 16일, Agent Context Management 슬라이드 50~54쪽](https://web.stanford.edu/class/cs224v/lectures_2026/I-context.pdf#page=50). 실행 기록, 에이전트가 쓴 메모, 추출한 사실을 비교한다. 62~66쪽에서는 저장한 내용을 다시 읽을 때 생기는 오류를 살펴본다.

#### Planning & Reasoning

하나의 목표를 하위 작업으로 나누고 다음에 실행할 행동을 고른다. 여러 후보 계획이 있을 때 어떤 기준으로 탐색을 계속하거나 멈출지 살펴본다.

- <a id="topic-t4-planning-planning"></a>[Multi-step Reasoning과 작업 분해](../resources/technology-catalog.md#tech-planning)
- <a id="topic-t4-planning-search"></a>[Tree Search와 계획 및 실행의 결합](../resources/technology-catalog.md#tech-planning)

**설명과 실습**: [Planning과 장기 과업](../resources/topics.md#content-planning)

**강의에서 볼 부분**

- [CS 329A 2025 가을: Oct 6: Multi-step Reasoning/Planning](https://cs329a.stanford.edu/)

<a id="study-t4-multi-agent"></a>

<a id="study-content-agent-frontiers"></a>

#### Multi-agent와 협업

여러 Agent의 역할과 통신, 작업 공간을 구성한다.

- <a id="topic-t4-multi-agent-selection"></a>[Single-agent와 Multi-agent의 선택](../resources/technology-catalog.md#tech-multi-agent)
- <a id="topic-t4-multi-agent-patterns"></a>[Orchestrator, Swarm과 Hybrid 구조](../resources/technology-catalog.md#tech-multi-agent)
- <a id="topic-t4-multi-agent-communication"></a>[Handoff, Message Board와 A2A](../resources/technology-catalog.md#tech-multi-agent)
- <a id="topic-t4-multi-agent-coordination"></a>[Task Ledger, Shared Memory와 Worktree 격리](../resources/technology-catalog.md#tech-multi-agent)
- <a id="topic-t4-multi-agent-failures"></a>[Multi-agent 시스템의 실패 유형](../resources/technology-catalog.md#tech-multi-agent)

**설명과 실습**: [Multi-agent와 Agent Optimization](../resources/topics.md#content-agent-frontiers)

**강의에서 볼 부분**

- [CS 329Z 2026 가을: Oct 19: Multi-Agent Systems](https://cs329z.stanford.edu/)

**기술 개요**

- [Agent Runtime](../resources/technology-catalog.md#tech-agent-runtime): 에이전트의 실행, 복구, 격리, 수명주기를 관리한다.


<a id="study-area-t4-4"></a>

### Advanced & Self-Improving Agents

장기 과업과 코드 및 컴퓨터 조작을 수행하는 에이전트, 자기 개선과 최적화를 다룬다.

<a id="study-t4-planning"></a>

<a id="study-content-planning"></a>

#### Planning과 장기 과업

여러 문서와 단계에 걸친 작업에서는 중간 결과와 남은 일을 기록한다. 근거가 바뀌었을 때 다시 수행할 단계와 최종 결과의 완료 조건을 정한다.

- <a id="topic-t4-planning-research"></a>[Agentic Data-driven Research](../resources/technology-catalog.md#tech-long-horizon)
- <a id="topic-t4-planning-long-horizon"></a>[긴 문서의 Schema 구성과 정보 정합](../resources/technology-catalog.md#tech-long-horizon)
- <a id="topic-t4-planning-completion"></a>[장기 과업의 완료 조건과 평가](../resources/technology-catalog.md#tech-long-horizon)

**설명과 실습**: [Planning과 장기 과업](../resources/topics.md#content-planning)

**강의에서 볼 부분**

- [CS 224V 2026 가을: Oct 28: Agentic Data-Driven Research (DataSTORM)](https://web.stanford.edu/class/cs224v/schedule.html)
- [CS 224V 2026 가을: Nov 11: Long-Context Long-Horizon Deep Researcher (SLIDERS)](https://web.stanford.edu/class/cs224v/schedule.html)
- [CS 329A 2025 가을: Nov 17: Agentic Evaluations & Long-Horizon Tasks](https://cs329a.stanford.edu/)

<a id="study-t4-coding"></a>

<a id="study-content-self-improving"></a>

#### Coding Agent와 자기 개선

코드를 다루는 Agent의 구조와 개선 방법을 공부한다.

- <a id="topic-t4-coding-architecture"></a>[Coding Agent의 도구와 실행 구조](../resources/technology-catalog.md#tech-coding-agents)
- <a id="topic-t4-coding-feedback"></a>[실행 결과와 Verifier를 이용한 피드백](../resources/technology-catalog.md#tech-self-improving-agents)
- <a id="topic-t4-coding-search"></a>[Search와 Test-time Compute를 통한 코드 개선](../resources/technology-catalog.md#tech-coding-agents)
- <a id="topic-t4-coding-evolution"></a>[Agent의 자동 설계와 Open-ended Evolution](../resources/technology-catalog.md#tech-self-improving-agents)
- <a id="topic-t4-coding-autonomy"></a>[멀티모달 Agent와 자율 시스템의 응용](../resources/technology-catalog.md#tech-self-improving-agents)

**설명과 실습**: [Coding Agent 구현과 자기 개선](../resources/topics.md#content-self-improving)

**강의에서 볼 부분**

- [CS 146S 2026 가을: Syllabus tab / Week 1: The Internals of Coding Agents](https://themodernsoftware.dev/)
- [CS 329A 2025 가을: Nov 3: Agentic Frameworks for Software Engineering](https://cs329a.stanford.edu/)
- [CS 329A 2025 가을: Sep 29: Robust Verification](https://cs329a.stanford.edu/)
- [CS 329A 2025 가을: Oct 3: Learning from feedback with tools/code](https://cs329a.stanford.edu/)
- [CS 329A 2025 가을: Oct 17: Self improvement with Search & Deep Research Agents](https://cs329a.stanford.edu/)
- [CS 329A 2025 가을: Oct 13: Open-Ended Evolution of Self-Improving Agents](https://cs329a.stanford.edu/)
- [CS 329A 2025 가을: Dec 1: Multimodal AI Agents in Robotics](https://cs329a.stanford.edu/)

<a id="study-t4-optimization"></a>

#### Agent Optimization과 Personal Agent

문맥과 파라미터의 최적화를 나누고 Agent의 역할을 확장한다.

- <a id="topic-t4-optimization-prompts"></a>[MIPROv2, OPRO, TextGrad와 GEPA](../resources/technology-catalog.md#tech-agent-optimization)
- <a id="topic-t4-optimization-weights"></a>[Agent Rollout을 이용한 SFT, RL과 Distillation](../resources/technology-catalog.md#tech-agent-optimization)
- <a id="topic-t4-optimization-choice"></a>[Prompt 최적화와 Weight 최적화의 선택](../resources/technology-catalog.md#tech-agent-optimization)
- <a id="topic-t4-optimization-personal"></a>[Proactive Agent, User Model과 Next Action Prediction](../resources/technology-catalog.md#tech-agent-optimization) (예정 강의 주제)

**설명과 실습**: [Multi-agent와 Agent Optimization](../resources/topics.md#content-agent-frontiers)

**강의에서 볼 부분**

- [CS 329Z 2026 가을: Oct 21: Optimization](https://cs329z.stanford.edu/)
- [CS 329Z 2026 가을: Dec 2: Personal Agents](https://cs329z.stanford.edu/) (예정)

**기술 개요**

- [Computer-Use Agents](../resources/technology-catalog.md#tech-computer-use): 시각 정보와 UI 관측을 행동으로 연결한다.

## 구현과 운영에서 함께 볼 내용

<a id="engineering-q3"></a>

### 관측과 복구

- [Agent Runtime](../resources/technology-catalog.md#tech-agent-runtime): 에이전트의 실행, 복구, 격리, 수명주기를 관리한다.

**함께 볼 내용**: [T3 AI Systems & Inference](T3-systems-inference.md#engineering-q3), [F2 Modern Software Engineering](../foundations/F2-software-engineering.md#engineering-q3)

<a id="engineering-q4"></a>

### 데이터의 출처와 관리

- [Agent Memory](../resources/technology-catalog.md#tech-agent-memory): 과업 간 유용한 정보를 저장하고 필요할 때 회수하거나 갱신한다.

**설명과 실습**: [에이전트 상태와 장기 메모리](../resources/topics.md#content-memory)

**함께 볼 내용**: [T1 Data & Knowledge](T1-data-knowledge.md#engineering-q4), [T5 Evaluation & Trust](T5-evaluation-trust.md#engineering-q4)

<a id="engineering-q5"></a>

### 비용과 자원

- [Agent Optimization](../resources/technology-catalog.md#tech-agent-optimization): prompt, 도구, harness, 정책의 조합을 개선한다.

**설명과 실습**: [Multi-agent와 Agent Optimization](../resources/topics.md#content-agent-frontiers)

**함께 볼 내용**: [T3 AI Systems & Inference](T3-systems-inference.md#engineering-q5), [T6 AI Product & Transformation](T6-product-transformation.md#engineering-q5)

<a id="engineering-q6"></a>

### 사람의 승인과 책임

- [Human-in-the-Loop Systems](../resources/technology-catalog.md#tech-human-in-loop): 사람의 승인, 수정, 이관을 실행에 포함한다.

**설명과 실습**: [Agent Harness와 사람의 승인](../resources/topics.md#content-harness)

**함께 볼 내용**: [T6 AI Product & Transformation](T6-product-transformation.md#engineering-q6)

<a id="project-assessment"></a>

## 프로젝트 평가 기준

| 확인할 항목 | 프로젝트에서 확인할 결과물 |
| --- | --- |
| <a id="assessment-q1"></a>[품질과 회귀 검사](T5-evaluation-trust.md#quality-assurance) | 작업 성공, 실패, 회귀 eval |
| <a id="assessment-q2"></a>[보안과 권한](T5-evaluation-trust.md#engineering-q2) | agent identity, 도구 scope, OBO 경계 |
| <a id="assessment-q3"></a>[관측과 복구](#engineering-q3) | trace, 재시도, 중단, replay |
| <a id="assessment-q4"></a>[데이터의 출처와 관리](#engineering-q4) | memory 수명, 사용자별 접근, 삭제 |
| <a id="assessment-q5"></a>[비용과 자원](#engineering-q5) | 작업당 토큰, 도구, 시간 budget |
| <a id="assessment-q6"></a>[사람의 승인과 책임](#engineering-q6) | 사람 승인, escalation, 취소 |

<a id="courses"></a>

## Stanford 강의와 Syllabus

| 강의 안내 | 학기 | 원문 |
| --- | --- | --- |
| <a id="cs-224n-natural-language-processing-with-deep-learning"></a>[CS 224N: Natural Language Processing with Deep Learning](../resources/courses/README.md#offering-stanford-cs224n-2026-winter) | 2026 겨울 | [강의계획](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/) |
| <a id="cs-336-language-modeling-from-scratch"></a>[CS 336: Language Modeling from Scratch](../resources/courses/README.md#offering-stanford-cs336-2026-spring) | 2026 봄 | [강의계획](https://cs336.stanford.edu/) |
| <a id="cme-295-transformers-and-large-language-models"></a>[CME 295: Transformers and Large Language Models](../resources/courses/README.md#offering-stanford-cme295-2026-autumn) | 2026 가을 | [강의계획](https://cme295.stanford.edu/syllabus/) |
| <a id="cs-329z-engineering-ai-agents"></a>[CS 329Z: Engineering AI Agents](../resources/courses/README.md#offering-stanford-cs329z-2026-autumn) | 2026 가을 | [강의계획](https://cs329z.stanford.edu/) |
| <a id="cs-224v-agentic-ai"></a>[CS 224V: Agentic AI](../resources/courses/README.md#offering-stanford-cs224v-2026-autumn) | 2026 가을 | [강의계획](https://web.stanford.edu/class/cs224v/schedule.html) |
| <a id="cs-329a-self-improving-ai-agents"></a>[CS 329A: Self Improving AI Agents](../resources/courses/README.md#offering-stanford-cs329a-2025-autumn) | 2025 가을 | [강의계획](https://cs329a.stanford.edu/) |
| <a id="mse-203-building-and-evaluating-ai-products"></a>[MS&E 203: Building and Evaluating AI Products](../resources/courses/README.md#offering-stanford-mse203-2026-autumn) | 2026 가을 | [강의계획](https://www.msande203.com/syllabus/) |
| <a id="cs-146s-the-modern-software-developer"></a>[CS 146S: The Modern Software Developer](../resources/courses/README.md#offering-stanford-cs146s-2026-autumn) | 2026 가을 | [강의계획](https://themodernsoftware.dev/) |

<a id="study-flow"></a>

## 학습 흐름

| 권장 순서 | 연습할 내용 | 설명과 실습 |
| --- | --- | --- |
| <a id="step-1"></a><a id="1-모델-api와-문맥"></a>1. 모델 API와 문맥 | 호출 계약과 출력 형식, 실패 처리를 구현한다. | [모델 API, 문맥과 구조화 출력](../resources/topics.md#content-api-context) |
| <a id="step-2"></a><a id="2-검색과-상태"></a>2. 검색과 상태 | 근거를 찾아 답하고 실행 상태와 memory를 관리한다. | [검색 근거와 RAG 응답](../resources/topics.md#content-rag), [에이전트 상태와 장기 메모리](../resources/topics.md#content-memory) |
| <a id="step-3"></a><a id="3-도구와-harness"></a>3. 도구와 harness | 도구 호출과 실행 루프, 중단과 재개를 구성한다. | [Tool Use와 MCP 연동](../resources/topics.md#content-tools-mcp), [Agent Harness와 사람의 승인](../resources/topics.md#content-harness) |
| <a id="step-4"></a><a id="4-사람의-개입과-평가"></a>4. 사람의 개입과 평가 | 승인과 취소를 구현하고 과업 성공과 실패를 반복 평가한다. | [Agent Harness와 사람의 승인](../resources/topics.md#content-harness), [모델 평가, LLM Judge와 사람의 판정](../resources/topics.md#content-judging), [에이전트 평가와 실패 분석](../resources/topics.md#content-agent-evaluation), [신뢰도, 분포 변화와 지속 평가](../resources/topics.md#content-reliability) |

Agentic RAG를 직접 구현하려면 [Agent Harness](../resources/technology-catalog.md#tech-agent-harness)의 실행 루프를 설명할 수 있어야 합니다. [도구와 harness](#step-3)

<a id="이어서-공부할-주제"></a>

**선택 심화** [Planning과 장기 과업](../resources/topics.md#content-planning), [Coding Agent 구현과 자기 개선](../resources/topics.md#content-self-improving), [Multi-agent와 Agent Optimization](../resources/topics.md#content-agent-frontiers)

<a id="필요한-기초"></a>

기초를 보충하려면 [F1의 수학과 모델 원리](../foundations/F1-ai-computational.md)와 [F2의 소프트웨어 개발과 검증](../foundations/F2-software-engineering.md)에서 필요한 주제를 골라 보세요.

<a id="통합-프로젝트"></a>
<a id="관련-학습-과정"></a>

**통합 프로젝트** 근거, 도구 권한, 실패 복구와 평가를 갖춘 agent

**관련 프로젝트** [CS329Z 에이전트 설계와 평가](../resources/courses/CS329Z-2026-autumn.md#project) / [T6 업무 프로토타입으로 변경 효과 검증하기](T6-product-transformation.md#finish-p3)
