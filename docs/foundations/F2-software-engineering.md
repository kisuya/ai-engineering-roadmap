# F2 Modern Software Engineering

요구를 명세하고 AI 도구와 함께 소프트웨어를 설계하고 개발한 뒤 검증하고 운영한다.

각 영역에서 기술 개요와 연결된 학습 자료를 확인할 수 있습니다.

[오류를 재현하고 같은 코드로 T4 문서 도우미 만들기](../pathways/f2-t4-pilot.md)

## 세부 영역

- <a id="study-area-f2-1"></a>[Programming & Software Fundamentals](../topics/TECHNOLOGY_CATALOG.md#area-f2-1): 프로그래밍 언어와 실행 환경, 버전 관리와 협업의 기본을 다룬다.
- <a id="study-area-f2-2"></a>[Software Architecture & Design](../topics/TECHNOLOGY_CATALOG.md#area-f2-2): 소프트웨어의 책임과 인터페이스, 상태와 저장, 인증과 권한 연동을 설계한다.
- <a id="study-area-f2-3"></a>[Requirements Engineering & Specification](../topics/TECHNOLOGY_CATALOG.md#area-f2-3): 사용자 요구와 제약을 명세하고 수용 조건을 실행 가능한 검사로 연결한다.
- <a id="study-area-f2-4"></a>[AI-Native Development](../topics/TECHNOLOGY_CATALOG.md#area-f2-4): 사람과 AI의 역할을 나눠 개발 절차를 구성하고 반복 절차를 재사용 가능한 형태로 만든다.
- <a id="study-area-f2-5"></a>[Agent-Assisted Coding](../topics/TECHNOLOGY_CATALOG.md#area-f2-5): 기존 Coding Agent를 활용해 코드를 구현하고 프로젝트의 규약과 문맥을 제공한다.
- <a id="study-area-f2-6"></a>[Testing & Verification](../topics/TECHNOLOGY_CATALOG.md#area-f2-6): 테스트와 형식적 방법으로 결함, 회귀와 요구 충족 여부를 검증한다.
- <a id="study-area-f2-7"></a>[Code Review & Quality Engineering](../topics/TECHNOLOGY_CATALOG.md#area-f2-7): 코드 리뷰와 정적 분석으로 변경의 정확성, 유지보수성과 보안을 검토한다.
- <a id="study-area-f2-8"></a>[DevOps, CI/CD & Delivery](../topics/TECHNOLOGY_CATALOG.md#area-f2-8): 빌드와 검사, 배포를 자동화하고 릴리스와 서비스 환경을 관리한다.
- <a id="study-area-f2-9"></a>[Software Factory & Engineering Loops](../topics/TECHNOLOGY_CATALOG.md#area-f2-9): 명세와 구현, 검사와 피드백이 반복되는 개발 체계를 구성한다.

## 학습할 내용

Syllabus의 주제를 학습 항목으로 묶었습니다. 각 Step에서 공부할 개념을 보고 설명과 실습, 강의자료로 이어갈 수 있습니다.

1. [요구사항과 실행 가능한 명세](#study-f2-spec)
2. [Coding Agent와 개발 환경](#study-f2-coding-agent)
3. [개발 문맥과 재사용 절차](#study-f2-context)
4. [Agent가 작업할 수 있는 저장소](#study-f2-readiness)
5. [데이터 저장과 접근 제어](#study-f2-state-security)
6. [테스트와 배포 결과 검증](#study-f2-testing-delivery)
7. [비동기 개발과 Software Factory](#study-f2-background)

<a id="study-f2-spec"></a>

<a id="study-content-specification"></a>

### Step 1. 요구사항과 실행 가능한 명세

사용자의 요구를 구현과 검증에 사용할 명세로 바꾼다.

- <a id="topic-f2-spec-needs"></a>[사용자 인터뷰와 요구사항 구체화](../topics/TECHNOLOGY_CATALOG.md#tech-requirements)
- <a id="topic-f2-spec-specs"></a>[Spec-driven Development와 실행 가능한 명세](../topics/TECHNOLOGY_CATALOG.md#tech-executable-spec)
- <a id="topic-f2-spec-reppit"></a>[Research, Propose, Plan, Implement, Test](../topics/TECHNOLOGY_CATALOG.md#tech-requirements) / [AI-Native Development](../topics/TECHNOLOGY_CATALOG.md#tech-ai-native-workflow)
- <a id="topic-f2-spec-iteration"></a>[설계 초안과 반복 수정](../topics/TECHNOLOGY_CATALOG.md#tech-requirements)

**설명과 실습**: [요구사항과 AI 개발의 수용 조건](../topics/README.md#content-specification)

**강의에서 볼 부분**

- [CS 193V 2026 가을: Week 3: Asking for What You Want](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/syllabus)
- [CS 146S 2026 가을: Syllabus tab / Week 2: Advanced Context Engineering](https://themodernsoftware.dev/)

<a id="study-f2-coding-agent"></a>

<a id="study-content-coding-context"></a>

### Step 2. Coding Agent와 개발 환경

개발자가 Coding Agent의 동작과 도구를 이해하고 활용한다.

- <a id="topic-f2-coding-agent-loop"></a>[Coding Agent의 LLM 호출과 Agent Loop](../topics/TECHNOLOGY_CATALOG.md#tech-coding-agent-use)
- <a id="topic-f2-coding-agent-tools"></a>[Read, Write, Edit, Bash 도구](../topics/TECHNOLOGY_CATALOG.md#tech-coding-agent-use)
- <a id="topic-f2-coding-agent-prompts"></a>[System Prompt와 도구 정의 읽기](../topics/TECHNOLOGY_CATALOG.md#tech-agent-context-dev)
- <a id="topic-f2-coding-agent-cli"></a>[CLI와 Git를 사용하는 개발 흐름](../topics/TECHNOLOGY_CATALOG.md#tech-programming) / [Version Control & Collaboration](../topics/TECHNOLOGY_CATALOG.md#tech-version-control)

**설명과 실습**: [Coding Agent의 문맥과 재사용 절차](../topics/README.md#content-coding-context)

**강의에서 볼 부분**

- [CS 146S 2026 가을: Syllabus tab / Week 1: The Internals of Coding Agents](https://themodernsoftware.dev/)
- [CS 146S 2026 가을: Syllabus tab / Week 3: Agent Skills and CLI](https://themodernsoftware.dev/)
- [CS 193V 2026 가을: What Will We Cover? Weeks 1–2: Technical Foundations; lecture links Sep 24–Oct 1](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/syllabus)

<a id="study-f2-context"></a>

### Step 3. 개발 문맥과 재사용 절차

저장소의 문서와 명세, Skills로 Agent에 전달할 문맥을 구성한다.

- <a id="topic-f2-context-context"></a>[개발 작업을 위한 Prompt와 Context Engineering](../topics/TECHNOLOGY_CATALOG.md#tech-agent-context-dev)
- <a id="topic-f2-context-mcp"></a>[개발 환경에 MCP 도구 연결하기](../topics/TECHNOLOGY_CATALOG.md#tech-coding-agent-use)
- <a id="topic-f2-context-skills"></a>[SKILL.md와 Scripts로 절차 재사용하기](../topics/TECHNOLOGY_CATALOG.md#tech-agent-skills)
- <a id="topic-f2-context-rules"></a>[AGENTS.md, CLAUDE.md와 저장소 규칙](../topics/TECHNOLOGY_CATALOG.md#tech-agent-context-dev)
- <a id="topic-f2-context-hooks"></a>[Hooks로 Lint, Test와 Guardrail 연결하기](../topics/TECHNOLOGY_CATALOG.md#tech-agent-context-dev)

**설명과 실습**: [Coding Agent의 문맥과 재사용 절차](../topics/README.md#content-coding-context)

**강의에서 볼 부분**

- [CS 146S 2026 가을: Syllabus tab / Week 2: Advanced Context Engineering](https://themodernsoftware.dev/)
- [CS 146S 2026 가을: Syllabus tab / Week 3: Agent Skills and CLI](https://themodernsoftware.dev/)
- [CS 146S 2026 가을: Syllabus tab / Week 4: Customizing Your Agent and Repository](https://themodernsoftware.dev/)

<a id="study-f2-readiness"></a>

### Step 4. Agent가 작업할 수 있는 저장소

코드 구조와 문서, 검사 및 리뷰 흐름을 정리한다.

- <a id="topic-f2-readiness-readiness"></a>[저장소 구조와 문서, 테스트의 준비 상태](../topics/TECHNOLOGY_CATALOG.md#tech-agent-context-dev)
- <a id="topic-f2-readiness-audit"></a>[Agent Readiness 점검과 보완](../topics/TECHNOLOGY_CATALOG.md#tech-agent-context-dev)
- <a id="topic-f2-readiness-reviews"></a>[AI Code Review의 탐지 범위와 한계](../topics/TECHNOLOGY_CATALOG.md#tech-code-review)
- <a id="topic-f2-readiness-pr"></a>[팀의 Pull Request와 리뷰 규칙](../topics/TECHNOLOGY_CATALOG.md#tech-code-review) / [Version Control & Collaboration](../topics/TECHNOLOGY_CATALOG.md#tech-version-control)

**설명과 실습**: [Coding Agent의 문맥과 재사용 절차](../topics/README.md#content-coding-context)

**강의에서 볼 부분**

- [CS 146S 2026 가을: Syllabus tab / Week 5: Agent-Ready Codebases](https://themodernsoftware.dev/)
- [CS 146S 2026 가을: Syllabus tab / Week 6: Agentic Code Review](https://themodernsoftware.dev/)
- [CS 193V 2026 가을: Week 7: Working in a Team; issue tracking, pull requests and CI](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/syllabus)

<a id="study-f2-state-security"></a>

<a id="study-content-verification-delivery"></a>

### Step 5. 데이터 저장과 접근 제어

앱의 상태와 데이터, 계정과 비밀정보를 관리한다.

- <a id="topic-f2-state-security-storage"></a>[데이터 형식, 데이터베이스와 상태 저장](../topics/TECHNOLOGY_CATALOG.md#tech-state-storage)
- <a id="topic-f2-state-security-identity"></a>[사용자 인증과 계정 접근](../topics/TECHNOLOGY_CATALOG.md#tech-oauth-identity)
- <a id="topic-f2-state-security-secrets"></a>[API Key와 Secret 유출 방지](../topics/TECHNOLOGY_CATALOG.md#tech-static-analysis)
- <a id="topic-f2-state-security-triage"></a>[SAST, SCA와 취약점 분류 및 수정](../topics/TECHNOLOGY_CATALOG.md#tech-static-analysis)

**설명과 실습**: [상태, 보안과 배포 결과 검증](../topics/README.md#content-verification-delivery)

**강의에서 볼 부분**

- [CS 193V 2026 가을: Weeks 4–6: Data, API keys, web applications, deployment; lecture links Oct 13–27](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/syllabus)
- [CS 146S 2026 가을: Syllabus tab / Week 7: Security](https://themodernsoftware.dev/)

<a id="study-f2-testing-delivery"></a>

### Step 6. 테스트와 배포 결과 검증

실행 결과와 변경 내용을 확인하고 협업 및 배포에 연결한다.

- <a id="topic-f2-testing-delivery-tests"></a>[Software Testing과 재현 가능한 버그 보고](../topics/TECHNOLOGY_CATALOG.md#tech-software-testing)
- <a id="topic-f2-testing-delivery-deploy"></a>[Client/Server, Network와 Website Deployment](../topics/TECHNOLOGY_CATALOG.md#tech-delivery-operations)
- <a id="topic-f2-testing-delivery-ci"></a>[Issue, Pull Request와 Continuous Integration](../topics/TECHNOLOGY_CATALOG.md#tech-cicd) / [Version Control & Collaboration](../topics/TECHNOLOGY_CATALOG.md#tech-version-control)
- <a id="topic-f2-testing-delivery-isolation"></a>[Container와 VM을 통한 실행 격리](../topics/TECHNOLOGY_CATALOG.md#tech-delivery-operations)

**설명과 실습**: [상태, 보안과 배포 결과 검증](../topics/README.md#content-verification-delivery)

**강의에서 볼 부분**

- [CS 193V 2026 가을: What Will We Cover? Weeks 1–2: Technical Foundations; lecture links Sep 24–Oct 1](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/syllabus)
- [CS 193V 2026 가을: Weeks 4–6: Data, API keys, web applications, deployment; lecture links Oct 13–27](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/syllabus)
- [CS 193V 2026 가을: Week 7: Working in a Team; issue tracking, pull requests and CI](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/syllabus)
- [CS 193V 2026 가을: Week 8: Privacy and security; containers, VMs, Lethal Trifecta](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/syllabus)

<a id="study-f2-background"></a>

### Step 7. 비동기 개발과 Software Factory

개발 작업을 백그라운드 실행과 팀 운영으로 확장한다.

- <a id="topic-f2-background-async"></a>[비동기 실행과 Cloud-delegated Agent](../topics/TECHNOLOGY_CATALOG.md#tech-engineering-loops)
- <a id="topic-f2-background-fleets"></a>[병렬 Agent와 Issue-to-PR Pipeline](../topics/TECHNOLOGY_CATALOG.md#tech-engineering-loops)
- <a id="topic-f2-background-factory"></a>[Software Factory와 자기 개선 개발 시스템](../topics/TECHNOLOGY_CATALOG.md#tech-engineering-loops) (예정 강의 주제)
- <a id="topic-f2-background-team"></a>[MCP Portal, LLM Gateway와 AI-native Team](../topics/TECHNOLOGY_CATALOG.md#tech-ai-native-workflow) (예정 강의 주제)

**설명과 실습**: [Coding Agent의 문맥과 재사용 절차](../topics/README.md#content-coding-context)

**강의에서 볼 부분**

- [CS 146S 2026 가을: Syllabus tab / Week 8: Background Agents](https://themodernsoftware.dev/)
- [CS 146S 2026 가을: Syllabus tab / Week 9: The Software Factory](https://themodernsoftware.dev/) (예정)
- [CS 146S 2026 가을: Syllabus tab / Week 10: The AI-Native Team + The Future](https://themodernsoftware.dev/) (예정)

Step 번호는 권장 정리 순서입니다. 직접 구현에 필요한 선수지식은 각 기술의 설명에서 따로 확인할 수 있습니다.

## 구현과 운영에서 함께 볼 내용

<a id="engineering-q1"></a>

### 품질과 회귀 검사

- [Testing & Verification](../topics/TECHNOLOGY_CATALOG.md#tech-software-testing): 결함을 재현하고 요구 충족 여부와 회귀를 검증한다.

**설명과 실습**: [상태, 보안과 배포 결과 검증](../topics/README.md#content-verification-delivery)

**함께 볼 내용**: [T5 Evaluation & Trust](../tracks/T5-evaluation-trust.md#engineering-q1)

<a id="engineering-q2"></a>

### 보안과 권한

- [Authentication & OAuth Integration](../topics/TECHNOLOGY_CATALOG.md#tech-oauth-identity): 인증, 토큰, 권한 범위를 소프트웨어에 통합한다.

**설명과 실습**: [상태, 보안과 배포 결과 검증](../topics/README.md#content-verification-delivery)

**함께 볼 내용**: [T5 Evaluation & Trust](../tracks/T5-evaluation-trust.md#engineering-q2)

<a id="engineering-q3"></a>

### 관측과 복구

- [Release & Delivery Operations](../topics/TECHNOLOGY_CATALOG.md#tech-delivery-operations): 환경, 설정, 버전, 서비스 상태를 관리한다.

**설명과 실습**: [상태, 보안과 배포 결과 검증](../topics/README.md#content-verification-delivery)

**함께 볼 내용**: [T3 AI Systems & Inference](../tracks/T3-systems-inference.md#engineering-q3), [T4 Applications & Agents](../tracks/T4-applications-agents.md#engineering-q3)

<a id="project-assessment"></a>

## 프로젝트 평가 기준

각 분야에서 확인할 학습 목표와 결과물입니다. 실제 서비스의 운영 조건은 적용 환경과 책임 범위에 맞춰 별도로 확인합니다.

| 확인할 항목 | 학습 수준 | 확인할 결과물 |
| --- | --- | --- |
| <a id="assessment-q1"></a>[품질과 회귀 검사](#engineering-q1) | L3 | 수용, 회귀 검사 |
| <a id="assessment-q2"></a>[보안과 권한](#engineering-q2) | L3 | 인증, 권한, secret 관리 |
| <a id="assessment-q3"></a>[관측과 복구](#engineering-q3) | L3 | 배포 관측과 rollback |
| <a id="assessment-q4"></a>[데이터의 출처와 관리](../tracks/T1-data-knowledge.md#engineering-q4) | L3 | 개발 입력의 보존과 삭제 정책 |
| <a id="assessment-q5"></a>[비용과 자원](../tracks/T3-systems-inference.md#engineering-q5) | L3 | 개발, 운영 비용 추적 |
| <a id="assessment-q6"></a>[사람의 승인과 책임](../tracks/T4-applications-agents.md#engineering-q6) | L3 | PR 승인과 개발 책임 |

<details>
<summary>전체 기술 분류와 권장 학습 흐름, 통합 프로젝트</summary>

## 세부 영역

| 영역 | 다루는 내용 | 기술 |
| --- | --- | --- |
| [F2.1 Programming & Software Fundamentals](../topics/TECHNOLOGY_CATALOG.md#area-f2-1) | 프로그래밍 언어와 실행 환경, 버전 관리와 협업의 기본을 다룬다. | [Programming & Python](../topics/TECHNOLOGY_CATALOG.md#tech-programming), [Version Control & Collaboration](../topics/TECHNOLOGY_CATALOG.md#tech-version-control) |
| [F2.2 Software Architecture & Design](../topics/TECHNOLOGY_CATALOG.md#area-f2-2) | 소프트웨어의 책임과 인터페이스, 상태와 저장, 인증과 권한 연동을 설계한다. | [Software Architecture & Design](../topics/TECHNOLOGY_CATALOG.md#tech-architecture), [State, Storage & Transactions](../topics/TECHNOLOGY_CATALOG.md#tech-state-storage), [Authentication & OAuth Integration](../topics/TECHNOLOGY_CATALOG.md#tech-oauth-identity) |
| [F2.3 Requirements Engineering & Specification](../topics/TECHNOLOGY_CATALOG.md#area-f2-3) | 사용자 요구와 제약을 명세하고 수용 조건을 실행 가능한 검사로 연결한다. | [Requirements Engineering](../topics/TECHNOLOGY_CATALOG.md#tech-requirements), [Executable Specifications](../topics/TECHNOLOGY_CATALOG.md#tech-executable-spec) |
| [F2.4 AI-Native Development](../topics/TECHNOLOGY_CATALOG.md#area-f2-4) | 사람과 AI의 역할을 나눠 개발 절차를 구성하고 반복 절차를 재사용 가능한 형태로 만든다. | [AI-Native Development](../topics/TECHNOLOGY_CATALOG.md#tech-ai-native-workflow), [Reusable Agent Skills](../topics/TECHNOLOGY_CATALOG.md#tech-agent-skills) |
| [F2.5 Agent-Assisted Coding](../topics/TECHNOLOGY_CATALOG.md#area-f2-5) | 기존 Coding Agent를 활용해 코드를 구현하고 프로젝트의 규약과 문맥을 제공한다. | [Agent-Assisted Coding](../topics/TECHNOLOGY_CATALOG.md#tech-coding-agent-use), [Development Context & Repository Readiness](../topics/TECHNOLOGY_CATALOG.md#tech-agent-context-dev) |
| [F2.6 Testing & Verification](../topics/TECHNOLOGY_CATALOG.md#area-f2-6) | 테스트와 형식적 방법으로 결함, 회귀와 요구 충족 여부를 검증한다. | [Testing & Verification](../topics/TECHNOLOGY_CATALOG.md#tech-software-testing), [Formal Methods & Verification](../topics/TECHNOLOGY_CATALOG.md#tech-formal-verification) |
| [F2.7 Code Review & Quality Engineering](../topics/TECHNOLOGY_CATALOG.md#area-f2-7) | 코드 리뷰와 정적 분석으로 변경의 정확성, 유지보수성과 보안을 검토한다. | [Code Review & Quality Engineering](../topics/TECHNOLOGY_CATALOG.md#tech-code-review), [Static Analysis & Secure Coding](../topics/TECHNOLOGY_CATALOG.md#tech-static-analysis) |
| [F2.8 DevOps, CI/CD & Delivery](../topics/TECHNOLOGY_CATALOG.md#area-f2-8) | 빌드와 검사, 배포를 자동화하고 릴리스와 서비스 환경을 관리한다. | [DevOps & CI/CD](../topics/TECHNOLOGY_CATALOG.md#tech-cicd), [Release & Delivery Operations](../topics/TECHNOLOGY_CATALOG.md#tech-delivery-operations) |
| [F2.9 Software Factory & Engineering Loops](../topics/TECHNOLOGY_CATALOG.md#area-f2-9) | 명세와 구현, 검사와 피드백이 반복되는 개발 체계를 구성한다. | [Software Factory & Engineering Loops](../topics/TECHNOLOGY_CATALOG.md#tech-engineering-loops) |

위 묶음은 분류다. 실제 구현 선수지식은 각 기술의 설명에서 따로 확인한다.

## 학습 흐름

요구를 코드와 검사로 연결하고 AI 도구가 만든 변경도 직접 검증한다.

다음은 권장 구성이다. 모든 단계를 모든 기술의 필수 선수조건으로 사용하지 않는다.

| 단계 | 주요 기술 | 학습 후 수행 |
| --- | --- | --- |
| 프로그래밍과 협업 | [Programming & Python](../topics/TECHNOLOGY_CATALOG.md#tech-programming), [Version Control & Collaboration](../topics/TECHNOLOGY_CATALOG.md#tech-version-control), [State, Storage & Transactions](../topics/TECHNOLOGY_CATALOG.md#tech-state-storage) | 입출력과 상태를 다루는 코드를 작성하고 변경 이력을 관리한다. |
| 명세와 설계 | [Requirements Engineering](../topics/TECHNOLOGY_CATALOG.md#tech-requirements), [Executable Specifications](../topics/TECHNOLOGY_CATALOG.md#tech-executable-spec), [Software Architecture & Design](../topics/TECHNOLOGY_CATALOG.md#tech-architecture) | 요구를 수용 조건과 구성요소의 책임으로 나눈다. |
| AI 도구와 개발 | [AI-Native Development](../topics/TECHNOLOGY_CATALOG.md#tech-ai-native-workflow), [Agent-Assisted Coding](../topics/TECHNOLOGY_CATALOG.md#tech-coding-agent-use), [Development Context & Repository Readiness](../topics/TECHNOLOGY_CATALOG.md#tech-agent-context-dev), [Reusable Agent Skills](../topics/TECHNOLOGY_CATALOG.md#tech-agent-skills) | 작업 문맥과 검토 지점을 정해 AI 도구로 변경을 만든다. |
| 검사와 review | [Testing & Verification](../topics/TECHNOLOGY_CATALOG.md#tech-software-testing), [Code Review & Quality Engineering](../topics/TECHNOLOGY_CATALOG.md#tech-code-review), [Static Analysis & Secure Coding](../topics/TECHNOLOGY_CATALOG.md#tech-static-analysis) | 결함을 재현하고 변경의 정확성과 위험을 검토한다. |
| 배포와 개선 | [DevOps & CI/CD](../topics/TECHNOLOGY_CATALOG.md#tech-cicd), [Release & Delivery Operations](../topics/TECHNOLOGY_CATALOG.md#tech-delivery-operations), [Software Factory & Engineering Loops](../topics/TECHNOLOGY_CATALOG.md#tech-engineering-loops) | 배포와 rollback을 재현하고 검사 결과를 다음 변경에 반영한다. |

## 개념과 실습

[요구사항과 AI 개발의 수용 조건](../topics/README.md#content-specification), [Coding Agent의 문맥과 재사용 절차](../topics/README.md#content-coding-context), [상태, 보안과 배포 결과 검증](../topics/README.md#content-verification-delivery)

## 통합 프로젝트

명세, 코드, 테스트와 배포 기록을 갖춘 소프트웨어

</details>


[이 파트의 전체 구성](../../README.md#foundations) / [전체 지도](../../README.md)
