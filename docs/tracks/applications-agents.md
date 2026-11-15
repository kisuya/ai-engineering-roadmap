# T4 Applications & Agents

모델과 데이터, 도구를 결합해 AI 애플리케이션과 에이전트를 구현한다.

[전체 학습 과정](../CURRICULUM.md#tracks) / [세부 영역과 기술](../topics/TECHNOLOGY_CATALOG.md#area-t4)

## 학습 목표

모델과 검색, 도구를 연결해 실제 작업을 수행하는 앱과 agent를 구현한다.

<a id="technology-map"></a>

## 세부 기술 지도

![T4의 세부 영역과 소속 기술](../assets/technology-map-t4.svg)

[기술 지도 크게 보기](../assets/technology-map-t4.svg)

큰 상자는 세부 영역, 작은 상자는 소속 기술이다. 위치와 묶음은 분류를 보여주며 학습 순서를 뜻하지 않는다. 크게 보기에서 기술 이름을 누르면 정의와 참고 자료를 읽을 수 있다.

<details>
<summary>세부 영역의 범위</summary>

| 세부 영역 | 배우는 내용 |
| --- | --- |
| [AI Application Engineering](../topics/TECHNOLOGY_CATALOG.md#area-t4-1) | 모델 API 호출과 응답 처리, 프롬프트와 문맥 구성, 구조화 출력을 다룬다. |
| [Knowledge Applications](../topics/TECHNOLOGY_CATALOG.md#area-t4-2) | 검색과 생성을 결합하고 구조 및 비구조 지식을 활용하는 애플리케이션을 만든다. |
| [Agent Systems](../topics/TECHNOLOGY_CATALOG.md#area-t4-3) | 도구 연동과 실행 제어, 상태와 메모리, 계획과 협업, 사람의 개입을 설계한다. |
| [Advanced & Self-Improving Agents](../topics/TECHNOLOGY_CATALOG.md#area-t4-4) | 장기 과업과 코드 및 컴퓨터 조작을 수행하는 에이전트, 자기 개선과 최적화를 다룬다. |

</details>

<a id="prerequisites"></a>

<details>
<summary>직접 구현에 필요한 선수관계</summary>

선택한 기술을 직접 구현하기 전에 확인할 지식과 최소 수준이다. 기술의 분류나 아래의 권장 학습 흐름과 구분한다. API를 활용하는 모듈의 준비 사항은 해당 모듈에서 확인한다.

| 직접 구현할 기술 | 먼저 확인할 선수지식 |
| --- | --- |
| [LLM API Integration](../topics/TECHNOLOGY_CATALOG.md#tech-llm-api) | [Programming & Python](../topics/TECHNOLOGY_CATALOG.md#tech-programming) (L2 원리 설명)<br>[Software Architecture & Design](../topics/TECHNOLOGY_CATALOG.md#tech-architecture) (L2 원리 설명) |
| [Structured Output](../topics/TECHNOLOGY_CATALOG.md#tech-structured-output) | [LLM API Integration](../topics/TECHNOLOGY_CATALOG.md#tech-llm-api) (L2 원리 설명) |
| [Prompt & Context Engineering](../topics/TECHNOLOGY_CATALOG.md#tech-prompt-context) | [LLM API Integration](../topics/TECHNOLOGY_CATALOG.md#tech-llm-api) (L2 원리 설명)<br>[LLM Fundamentals](../topics/TECHNOLOGY_CATALOG.md#tech-llm-fundamentals) (L2 원리 설명) |
| [Retrieval-Augmented Generation](../topics/TECHNOLOGY_CATALOG.md#tech-rag) | [LLM API Integration](../topics/TECHNOLOGY_CATALOG.md#tech-llm-api) (L2 원리 설명)<br>[Information Retrieval](../topics/TECHNOLOGY_CATALOG.md#tech-information-retrieval) (L2 원리 설명) |
| [Agentic RAG](../topics/TECHNOLOGY_CATALOG.md#tech-agentic-rag) | [Retrieval-Augmented Generation](../topics/TECHNOLOGY_CATALOG.md#tech-rag) (L2 원리 설명)<br>[Agent Harness](../topics/TECHNOLOGY_CATALOG.md#tech-agent-harness) (L2 원리 설명) |
| [Tool Use & Function Calling](../topics/TECHNOLOGY_CATALOG.md#tech-tool-use) | [LLM API Integration](../topics/TECHNOLOGY_CATALOG.md#tech-llm-api) (L2 원리 설명)<br>[Software Architecture & Design](../topics/TECHNOLOGY_CATALOG.md#tech-architecture) (L2 원리 설명) |
| [Model Context Protocol Integration](../topics/TECHNOLOGY_CATALOG.md#tech-mcp) | [Tool Use & Function Calling](../topics/TECHNOLOGY_CATALOG.md#tech-tool-use) (L2 원리 설명)<br>[Software Architecture & Design](../topics/TECHNOLOGY_CATALOG.md#tech-architecture) (L2 원리 설명) |
| [Agent State](../topics/TECHNOLOGY_CATALOG.md#tech-agent-state) | [State, Storage & Transactions](../topics/TECHNOLOGY_CATALOG.md#tech-state-storage) (L2 원리 설명) |
| [Agent Harness](../topics/TECHNOLOGY_CATALOG.md#tech-agent-harness) | [Tool Use & Function Calling](../topics/TECHNOLOGY_CATALOG.md#tech-tool-use) (L2 원리 설명)<br>[Agent State](../topics/TECHNOLOGY_CATALOG.md#tech-agent-state) (L2 원리 설명) |
| [Agent Runtime](../topics/TECHNOLOGY_CATALOG.md#tech-agent-runtime) | [Agent Harness](../topics/TECHNOLOGY_CATALOG.md#tech-agent-harness) (L2 원리 설명)<br>[Distributed Systems](../topics/TECHNOLOGY_CATALOG.md#tech-distributed-systems) (L2 원리 설명) |
| [Workflow Orchestration](../topics/TECHNOLOGY_CATALOG.md#tech-workflow-orchestration) | [State, Storage & Transactions](../topics/TECHNOLOGY_CATALOG.md#tech-state-storage) (L2 원리 설명)<br>[Software Architecture & Design](../topics/TECHNOLOGY_CATALOG.md#tech-architecture) (L2 원리 설명) |
| [Agent Memory](../topics/TECHNOLOGY_CATALOG.md#tech-agent-memory) | [Agent State](../topics/TECHNOLOGY_CATALOG.md#tech-agent-state) (L2 원리 설명)<br>[Information Retrieval](../topics/TECHNOLOGY_CATALOG.md#tech-information-retrieval) (L2 원리 설명)<br>[Data Storage & Modeling](../topics/TECHNOLOGY_CATALOG.md#tech-data-storage) (L2 원리 설명) |
| [Multi-Agent Systems](../topics/TECHNOLOGY_CATALOG.md#tech-multi-agent) | [Agent Harness](../topics/TECHNOLOGY_CATALOG.md#tech-agent-harness) (L2 원리 설명)<br>[Workflow Orchestration](../topics/TECHNOLOGY_CATALOG.md#tech-workflow-orchestration) (L2 원리 설명) |
| [Human-in-the-Loop Systems](../topics/TECHNOLOGY_CATALOG.md#tech-human-in-loop) | [Workflow Orchestration](../topics/TECHNOLOGY_CATALOG.md#tech-workflow-orchestration) (L2 원리 설명) |
| [Long-Horizon Agents](../topics/TECHNOLOGY_CATALOG.md#tech-long-horizon) | [Agent State](../topics/TECHNOLOGY_CATALOG.md#tech-agent-state) (L2 원리 설명)<br>[Agent Harness](../topics/TECHNOLOGY_CATALOG.md#tech-agent-harness) (L2 원리 설명) |
| [Coding Agent Engineering](../topics/TECHNOLOGY_CATALOG.md#tech-coding-agents) | [Agent Harness](../topics/TECHNOLOGY_CATALOG.md#tech-agent-harness) (L2 원리 설명)<br>[Testing & Verification](../topics/TECHNOLOGY_CATALOG.md#tech-software-testing) (L2 원리 설명) |
| [Computer-Use Agents](../topics/TECHNOLOGY_CATALOG.md#tech-computer-use) | [Agent Harness](../topics/TECHNOLOGY_CATALOG.md#tech-agent-harness) (L2 원리 설명) |
| [Self-Improving Agents](../topics/TECHNOLOGY_CATALOG.md#tech-self-improving-agents) | [Agent Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-agent-evaluation) (L2 원리 설명)<br>[Agent Optimization](../topics/TECHNOLOGY_CATALOG.md#tech-agent-optimization) (L2 원리 설명) |
| [Agent Optimization](../topics/TECHNOLOGY_CATALOG.md#tech-agent-optimization) | [Agent Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-agent-evaluation) (L2 원리 설명)<br>[Prompt & Context Engineering](../topics/TECHNOLOGY_CATALOG.md#tech-prompt-context) (L2 원리 설명) |

</details>

## 필요한 기초

[F1의 수학과 모델 원리](../foundations/ai-computational.md), [F2의 소프트웨어 개발과 검증](../foundations/software-engineering.md) 중 실습에 필요한 부분을 보충한다. 직접 구현에 필요한 선수지식은 각 기술의 설명에서, 모듈의 준비 사항은 역할별 과정에서 확인한다.

<a id="study-flow"></a>

## 학습 흐름

권장 학습 순서다. 모든 단계를 각 기술의 필수 선수조건으로 해석하지 않는다.

<a id="step-1"></a>

### 1. 모델 API와 문맥

호출 계약과 출력 형식, 실패 처리를 구현한다.

**주요 기술**: [LLM API Integration](../topics/TECHNOLOGY_CATALOG.md#tech-llm-api), [Prompt & Context Engineering](../topics/TECHNOLOGY_CATALOG.md#tech-prompt-context), [Structured Output](../topics/TECHNOLOGY_CATALOG.md#tech-structured-output)

**개념과 실습**

- [모델 API, 문맥과 구조화 출력](../topics/README.md#content-api-context)

<a id="step-2"></a>

### 2. 검색과 상태

근거를 찾아 답하고 실행 상태와 memory를 관리한다.

**주요 기술**: [Retrieval-Augmented Generation](../topics/TECHNOLOGY_CATALOG.md#tech-rag), [Agentic RAG](../topics/TECHNOLOGY_CATALOG.md#tech-agentic-rag), [Agent State](../topics/TECHNOLOGY_CATALOG.md#tech-agent-state), [Agent Memory](../topics/TECHNOLOGY_CATALOG.md#tech-agent-memory)

**구현 전에**: [Agentic RAG](../topics/TECHNOLOGY_CATALOG.md#tech-agentic-rag) 구현에는 [3단계](#step-3)에서 다루는 [Agent Harness](../topics/TECHNOLOGY_CATALOG.md#tech-agent-harness)의 L2 지식이 필요하다. 해당 설명을 먼저 확인한다.

**개념과 실습**

- [검색 근거와 RAG 응답](../topics/README.md#content-rag)
- [에이전트 상태와 장기 메모리](../topics/README.md#content-memory)

<a id="step-3"></a>

### 3. 도구와 harness

도구 호출과 실행 루프, 중단과 재개를 구성한다.

**주요 기술**: [Tool Use & Function Calling](../topics/TECHNOLOGY_CATALOG.md#tech-tool-use), [Model Context Protocol Integration](../topics/TECHNOLOGY_CATALOG.md#tech-mcp), [Agent Harness](../topics/TECHNOLOGY_CATALOG.md#tech-agent-harness), [Agent Runtime](../topics/TECHNOLOGY_CATALOG.md#tech-agent-runtime), [Workflow Orchestration](../topics/TECHNOLOGY_CATALOG.md#tech-workflow-orchestration)

**개념과 실습**

- [Tool Use와 MCP 연동](../topics/README.md#content-tools-mcp)
- [Agent Harness와 사람의 승인](../topics/README.md#content-harness)

<a id="step-4"></a>

### 4. 사람의 개입과 평가

승인과 취소를 구현하고 과업 성공과 실패를 반복 평가한다.

**주요 기술**: [Human-in-the-Loop Systems](../topics/TECHNOLOGY_CATALOG.md#tech-human-in-loop), [Agent Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-agent-evaluation), [LLM-as-a-Judge](../topics/TECHNOLOGY_CATALOG.md#tech-llm-judge), [Continuous Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-continuous-evaluation)

**개념과 실습**

- [Agent Harness와 사람의 승인](../topics/README.md#content-harness)
- [모델 평가, LLM Judge와 사람의 판정](../topics/README.md#content-judging)
- [에이전트 평가와 실패 분석](../topics/README.md#content-agent-evaluation)
- [신뢰도, 분포 변화와 지속 평가](../topics/README.md#content-reliability)

## 이어서 공부할 주제

**Advanced & Self-Improving Agents**

- [Planning과 장기 과업](../topics/README.md#content-planning)
- [Coding Agent 구현과 자기 개선](../topics/README.md#content-self-improving)
- [Multi-agent와 Agent Optimization](../topics/README.md#content-agent-frontiers)

## 통합 프로젝트

근거, 도구 권한, 실패 복구와 평가를 갖춘 agent

### 프로젝트에서 확인할 것

| 품질 요건 | 확인할 결과물 |
| --- | --- |
| [Q1 Evaluation & Reliability](../quality/requirements.md#requirement-q1) | 작업 성공, 실패, 회귀 eval |
| [Q2 Security & Identity](../quality/requirements.md#requirement-q2) | agent identity, 도구 scope, OBO 경계 |
| [Q3 Observability & Operations](../quality/requirements.md#requirement-q3) | trace, 재시도, 중단, replay |
| [Q4 Data Governance](../quality/requirements.md#requirement-q4) | memory 수명, 사용자별 접근, 삭제 |
| [Q5 AI Economics](../quality/requirements.md#requirement-q5) | 작업당 토큰, 도구, 시간 budget |
| [Q6 Human-AI Operations](../quality/requirements.md#requirement-q6) | 사람 승인, escalation, 취소 |

## 관련 학습 과정

| 과정 | 이 트랙과의 연결 |
| --- | --- |
| [Agent Engineer](../pathways/agent-engineer.md)<br>[여섯 모듈의 상세 안내](../pathways/agent-engineer.md) | 이 과정의 핵심 분야 |
| [Applied AI / AX](../pathways/applied-ai-ax.md) | 다른 트랙과 함께 사용하는 분야 |

[이 분야의 학습 주제](../topics/README.md#content-area-t4) / [도메인](../domains/README.md) / [모달리티](../modalities/README.md) / [다른 트랙 보기](README.md) / [전체 지도](../../README.md)
