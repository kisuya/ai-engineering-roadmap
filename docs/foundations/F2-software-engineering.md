# F2 Modern Software Engineering

요구사항을 테스트할 수 있는 조건으로 바꾸고 AI 도구와 함께 코드를 수정한다. 변경을 검토할 때는 같은 입력으로 결함을 다시 일으키고, 수정 후의 동작을 테스트와 배포 기록으로 확인한다.

<a id="area-f2"></a>

## 세부 영역

- <a id="study-area-f2-1"></a>[Programming & Software Fundamentals](F2-software-engineering/F2.1-programming-software-fundamentals.md): 프로그래밍 언어와 실행 환경, 버전 관리와 협업의 기본을 다룬다.
- <a id="study-area-f2-2"></a>[Software Architecture & Design](F2-software-engineering/F2.2-software-architecture-design.md): 소프트웨어의 책임과 인터페이스, 상태와 저장, 인증과 권한 연동을 설계한다.
- <a id="study-area-f2-3"></a>[Requirements Engineering & Specification](F2-software-engineering/F2.3-requirements-engineering-specification.md): 사용자 요구와 제약을 명세하고 수용 조건을 실행 가능한 검사로 연결한다.
- <a id="study-area-f2-4"></a>[AI-Native Development](F2-software-engineering/F2.4-ai-native-development.md): 사람과 AI의 역할을 나눠 개발 절차를 구성하고 반복 절차를 재사용 가능한 형태로 만든다.
- <a id="study-area-f2-5"></a>[Agent-Assisted Coding](F2-software-engineering/F2.5-agent-assisted-coding.md): 기존 Coding Agent를 활용해 코드를 구현하고 프로젝트의 규약과 문맥을 제공한다.
- <a id="study-area-f2-6"></a>[Testing & Verification](F2-software-engineering/F2.6-testing-verification.md): 테스트와 형식적 방법으로 결함, 회귀와 요구 충족 여부를 검증한다.
- <a id="study-area-f2-7"></a>[Code Review & Quality Engineering](F2-software-engineering/F2.7-code-review-quality-engineering.md): 코드 리뷰와 정적 분석으로 변경의 정확성, 유지보수성과 보안을 검토한다.
- <a id="study-area-f2-8"></a>[DevOps, CI/CD & Delivery](F2-software-engineering/F2.8-devops-ci-cd-delivery.md): 빌드와 검사, 배포를 자동화하고 릴리스와 서비스 환경을 관리한다.
- <a id="study-area-f2-9"></a>[Software Factory & Engineering Loops](F2-software-engineering/F2.9-software-factory-engineering-loops.md): 명세와 구현, 검사와 피드백이 반복되는 개발 체계를 구성한다.

## 학습할 내용

요구사항을 명세하는 일부터 테스트와 배포까지, 개발 과정에서 함께 쓰는 기술을 묶었다.

<a id="study-f2-spec"></a>

<a id="study-content-specification"></a>

<a id="step-1-요구사항과-실행-가능한-명세"></a>

### 요구사항과 실행 가능한 명세

사용자의 요구를 구현과 검증에 사용할 명세로 바꾼다.

- <a id="topic-f2-spec-needs"></a>[사용자 인터뷰와 요구사항 구체화](F2-software-engineering/F2.3-requirements-engineering-specification.md#tech-requirements)
- <a id="topic-f2-spec-specs"></a>[Spec-driven Development와 실행 가능한 명세](F2-software-engineering/F2.3-requirements-engineering-specification.md#tech-executable-spec)
- <a id="topic-f2-spec-reppit"></a>[Research, Propose, Plan, Implement, Test](F2-software-engineering/F2.3-requirements-engineering-specification.md#tech-requirements) / [AI-Native Development](F2-software-engineering/F2.4-ai-native-development.md#tech-ai-native-workflow)
- <a id="topic-f2-spec-iteration"></a>[설계 초안과 반복 수정](F2-software-engineering/F2.3-requirements-engineering-specification.md#tech-requirements)

**설명과 실습**: [요구사항과 AI 개발의 수용 조건](F2-software-engineering/F2.3-requirements-engineering-specification.md#content-specification)

**강의에서 볼 부분**

- [CS 193V 2026 가을: Week 3: Asking for What You Want](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/syllabus)
- [CS 146S 2026 가을: Syllabus tab / Week 2: Advanced Context Engineering](https://themodernsoftware.dev/)

<a id="study-f2-coding-agent"></a>

<a id="study-content-coding-context"></a>

<a id="step-2-coding-agent와-개발-환경"></a>

### Coding Agent와 개발 환경

개발자가 Coding Agent의 동작과 도구를 이해하고 활용한다.

- <a id="topic-f2-coding-agent-loop"></a>[Coding Agent의 LLM 호출과 Agent Loop](F2-software-engineering/F2.5-agent-assisted-coding.md#tech-coding-agent-use)
- <a id="topic-f2-coding-agent-tools"></a>[Read, Write, Edit, Bash 도구](F2-software-engineering/F2.5-agent-assisted-coding.md#tech-coding-agent-use)
- <a id="topic-f2-coding-agent-prompts"></a>[System Prompt와 도구 정의 읽기](F2-software-engineering/F2.5-agent-assisted-coding.md#tech-agent-context-dev)
- <a id="topic-f2-coding-agent-cli"></a>[CLI와 Git를 사용하는 개발 흐름](F2-software-engineering/F2.1-programming-software-fundamentals.md#tech-programming) / [Version Control & Collaboration](F2-software-engineering/F2.1-programming-software-fundamentals.md#tech-version-control)

**설명과 실습**: [Coding Agent의 문맥과 재사용 절차](F2-software-engineering/F2.5-agent-assisted-coding.md#content-coding-context)

**강의에서 볼 부분**

- [CS 146S 2026 가을: Syllabus tab / Week 1: The Internals of Coding Agents](https://themodernsoftware.dev/)
- [CS 146S 2026 가을: Syllabus tab / Week 3: Agent Skills and CLI](https://themodernsoftware.dev/)
- [CS 193V 2026 가을: What Will We Cover? Weeks 1–2: Technical Foundations; lecture links Sep 24–Oct 1](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/syllabus)

<a id="study-f2-context"></a>

<a id="step-3-개발-문맥과-재사용-절차"></a>

### 개발 문맥과 재사용 절차

저장소의 문서와 명세, Skills로 Agent에 전달할 문맥을 구성한다.

- <a id="topic-f2-context-context"></a>[개발 작업을 위한 Prompt와 Context Engineering](F2-software-engineering/F2.5-agent-assisted-coding.md#tech-agent-context-dev)
- <a id="topic-f2-context-mcp"></a>[개발 환경에 MCP 도구 연결하기](F2-software-engineering/F2.5-agent-assisted-coding.md#tech-coding-agent-use)
- <a id="topic-f2-context-skills"></a>[SKILL.md와 Scripts로 절차 재사용하기](F2-software-engineering/F2.4-ai-native-development.md#tech-agent-skills)
- <a id="topic-f2-context-rules"></a>[AGENTS.md, CLAUDE.md와 저장소 규칙](F2-software-engineering/F2.5-agent-assisted-coding.md#tech-agent-context-dev)
- <a id="topic-f2-context-hooks"></a>[Hooks로 Lint, Test와 Guardrail 연결하기](F2-software-engineering/F2.5-agent-assisted-coding.md#tech-agent-context-dev)

**설명과 실습**: [Coding Agent의 문맥과 재사용 절차](F2-software-engineering/F2.5-agent-assisted-coding.md#content-coding-context)

**강의에서 볼 부분**

- [CS 146S 2026 가을: Syllabus tab / Week 2: Advanced Context Engineering](https://themodernsoftware.dev/)
- [CS 146S 2026 가을: Syllabus tab / Week 3: Agent Skills and CLI](https://themodernsoftware.dev/)
- [CS 146S 2026 가을: Syllabus tab / Week 4: Customizing Your Agent and Repository](https://themodernsoftware.dev/)

<a id="study-f2-readiness"></a>

<a id="step-4-agent가-작업할-수-있는-저장소"></a>

### Agent가 작업할 수 있는 저장소

코드 구조와 문서, 검사 및 리뷰 흐름을 정리한다.

- <a id="topic-f2-readiness-readiness"></a>[저장소 구조와 문서, 테스트의 준비 상태](F2-software-engineering/F2.5-agent-assisted-coding.md#tech-agent-context-dev)
- <a id="topic-f2-readiness-audit"></a>[Agent Readiness 점검과 보완](F2-software-engineering/F2.5-agent-assisted-coding.md#tech-agent-context-dev)
- <a id="topic-f2-readiness-reviews"></a>[AI Code Review의 탐지 범위와 한계](F2-software-engineering/F2.7-code-review-quality-engineering.md#tech-code-review)
- <a id="topic-f2-readiness-pr"></a>[팀의 Pull Request와 리뷰 규칙](F2-software-engineering/F2.7-code-review-quality-engineering.md#tech-code-review) / [Version Control & Collaboration](F2-software-engineering/F2.1-programming-software-fundamentals.md#tech-version-control)

**설명과 실습**: [Coding Agent의 문맥과 재사용 절차](F2-software-engineering/F2.5-agent-assisted-coding.md#content-coding-context)

**강의에서 볼 부분**

- [CS 146S 2026 가을: Syllabus tab / Week 5: Agent-Ready Codebases](https://themodernsoftware.dev/)
- [CS 146S 2026 가을: Syllabus tab / Week 6: Agentic Code Review](https://themodernsoftware.dev/)
- [CS 193V 2026 가을: Week 7: Working in a Team; issue tracking, pull requests and CI](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/syllabus)

<a id="study-f2-state-security"></a>

<a id="study-content-verification-delivery"></a>

<a id="step-5-데이터-저장과-접근-제어"></a>

### 데이터 저장과 접근 제어

앱의 상태와 데이터, 계정과 비밀정보를 관리한다.

- <a id="topic-f2-state-security-storage"></a>[데이터 형식, 데이터베이스와 상태 저장](F2-software-engineering/F2.2-software-architecture-design.md#tech-state-storage)
- <a id="topic-f2-state-security-identity"></a>[사용자 인증과 계정 접근](F2-software-engineering/F2.2-software-architecture-design.md#tech-oauth-identity)
- <a id="topic-f2-state-security-secrets"></a>[API Key와 Secret 유출 방지](F2-software-engineering/F2.7-code-review-quality-engineering.md#tech-static-analysis)
- <a id="topic-f2-state-security-triage"></a>[SAST, SCA와 취약점 분류 및 수정](F2-software-engineering/F2.7-code-review-quality-engineering.md#tech-static-analysis)

**설명과 실습**: [상태, 보안과 배포 결과 검증](F2-software-engineering/F2.6-testing-verification.md#content-verification-delivery)

**강의에서 볼 부분**

- [CS 193V 2026 가을: Weeks 4–6: Data, API keys, web applications, deployment; lecture links Oct 13–27](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/syllabus)
- [CS 146S 2026 가을: Syllabus tab / Week 7: Security](https://themodernsoftware.dev/)

<a id="study-f2-testing-delivery"></a>

<a id="step-6-테스트와-배포-결과-검증"></a>

### 테스트와 배포 결과 검증

실행 결과와 변경 내용을 확인하고 협업 및 배포에 연결한다.

- <a id="topic-f2-testing-delivery-tests"></a>[Software Testing과 재현 가능한 버그 보고](F2-software-engineering/F2.6-testing-verification.md#tech-software-testing)
- <a id="topic-f2-testing-delivery-deploy"></a>[Client/Server, Network와 Website Deployment](F2-software-engineering/F2.8-devops-ci-cd-delivery.md#tech-delivery-operations)
- <a id="topic-f2-testing-delivery-ci"></a>[Issue, Pull Request와 Continuous Integration](F2-software-engineering/F2.8-devops-ci-cd-delivery.md#tech-cicd) / [Version Control & Collaboration](F2-software-engineering/F2.1-programming-software-fundamentals.md#tech-version-control)
- <a id="topic-f2-testing-delivery-isolation"></a>[Container와 VM을 통한 실행 격리](F2-software-engineering/F2.8-devops-ci-cd-delivery.md#tech-delivery-operations)

**설명과 실습**: [상태, 보안과 배포 결과 검증](F2-software-engineering/F2.6-testing-verification.md#content-verification-delivery)

[G02 결함 재현 실습](../resources/document_qa/README.md#reproduce-response)에서는 모의 API가 잘못된 형식으로 응답해도 앱이 성공을 기록하는 오류를 고친다. 같은 입력의 수정 전후 결과와 직접 작성한 회귀 테스트를 남긴다.

**강의에서 볼 부분**

- [CS 193V 2026 가을: What Will We Cover? Weeks 1–2: Technical Foundations; lecture links Sep 24–Oct 1](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/syllabus)
- [CS 193V 2026 가을: Weeks 4–6: Data, API keys, web applications, deployment; lecture links Oct 13–27](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/syllabus)
- [CS 193V 2026 가을: Week 7: Working in a Team; issue tracking, pull requests and CI](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/syllabus)
- [CS 193V 2026 가을: Week 8: Privacy and security; containers, VMs, Lethal Trifecta](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/syllabus)

<a id="study-f2-background"></a>

<a id="step-7-비동기-개발과-software-factory"></a>

### 비동기 개발과 Software Factory

개발 작업을 백그라운드 실행과 팀 운영으로 확장한다.

- <a id="topic-f2-background-async"></a>[비동기 실행과 Cloud-delegated Agent](F2-software-engineering/F2.9-software-factory-engineering-loops.md#tech-engineering-loops)
- <a id="topic-f2-background-fleets"></a>[병렬 Agent와 Issue-to-PR Pipeline](F2-software-engineering/F2.9-software-factory-engineering-loops.md#tech-engineering-loops)
- <a id="topic-f2-background-factory"></a>[Software Factory의 작업 명세와 사람의 역할](F2-software-engineering/F2.9-software-factory-engineering-loops.md#tech-engineering-loops)
- <a id="topic-f2-background-team"></a>[MCP Portal, LLM Gateway와 AI-native Team](F2-software-engineering/F2.4-ai-native-development.md#tech-ai-native-workflow) (예정 강의 주제)

**설명과 실습**: [Coding Agent의 문맥과 재사용 절차](F2-software-engineering/F2.5-agent-assisted-coding.md#content-coding-context)

**강의에서 볼 부분**

- [CS 146S 2026 가을: Syllabus tab / Week 8: Background Agents](https://themodernsoftware.dev/)
- [CS146S 2026 가을 9주차, Software Factory 슬라이드 10~14쪽](https://docs.google.com/presentation/d/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/export/pdf#page=10). 사람이 작업을 명세하고 결과를 평가하는 지점을 본다.
- [CS 146S 2026 가을: Syllabus tab / Week 10: The AI-Native Team + The Future](https://themodernsoftware.dev/) (예정)

Step 번호는 권장 정리 순서입니다. 직접 구현에 필요한 선수지식은 각 기술의 설명에서 따로 확인할 수 있습니다.

## 구현과 운영에서 함께 볼 내용

<a id="engineering-q1"></a>

### 품질과 회귀 검사

- [Testing & Verification](F2-software-engineering/F2.6-testing-verification.md#tech-software-testing): 결함을 재현하고 요구 충족 여부와 회귀를 검증한다.

**설명과 실습**: [상태, 보안과 배포 결과 검증](F2-software-engineering/F2.6-testing-verification.md#content-verification-delivery)

**함께 볼 내용**: [T5 Evaluation & Trust](../tracks/T5-evaluation-trust.md#engineering-q1)

<a id="engineering-q2"></a>

### 보안과 권한

- [Authentication & OAuth Integration](F2-software-engineering/F2.2-software-architecture-design.md#tech-oauth-identity): 인증, 토큰, 권한 범위를 소프트웨어에 통합한다.

**설명과 실습**: [상태, 보안과 배포 결과 검증](F2-software-engineering/F2.6-testing-verification.md#content-verification-delivery)

**함께 볼 내용**: [T5 Evaluation & Trust](../tracks/T5-evaluation-trust.md#engineering-q2)

<a id="engineering-q3"></a>

### 관측과 복구

- [Release & Delivery Operations](F2-software-engineering/F2.8-devops-ci-cd-delivery.md#tech-delivery-operations): 환경, 설정, 버전, 서비스 상태를 관리한다.

**설명과 실습**: [상태, 보안과 배포 결과 검증](F2-software-engineering/F2.6-testing-verification.md#content-verification-delivery)

**함께 볼 내용**: [T3 AI Systems & Inference](../tracks/T3-systems-inference.md#engineering-q3), [T4 Applications & Agents](../tracks/T4-applications-agents.md#engineering-q3)

<a id="project-assessment"></a>

## 프로젝트 평가 기준

| 확인할 항목 | 프로젝트에서 확인할 결과물 |
| --- | --- |
| <a id="assessment-q1"></a>[품질과 회귀 검사](#engineering-q1) | 수용, 회귀 검사 |
| <a id="assessment-q2"></a>[보안과 권한](#engineering-q2) | 인증, 권한, secret 관리 |
| <a id="assessment-q3"></a>[관측과 복구](#engineering-q3) | 배포 관측과 rollback |
| <a id="assessment-q4"></a>[데이터의 출처와 관리](../tracks/T1-data-knowledge.md#engineering-q4) | 개발 입력의 보존과 삭제 정책 |
| <a id="assessment-q5"></a>[비용과 자원](../tracks/T3-systems-inference.md#engineering-q5) | 개발, 운영 비용 추적 |
| <a id="assessment-q6"></a>[사람의 승인과 책임](../tracks/T4-applications-agents.md#engineering-q6) | PR 승인과 개발 책임 |

<a id="세부-영역-1"></a>
<a id="세부-영역별-기술-목록"></a>

## 학습 흐름

| 권장 순서 | 연습할 내용 |
| --- | --- |
| 프로그래밍과 협업 | 입출력과 상태를 다루는 코드를 작성하고 변경 이력을 관리한다. |
| 명세와 설계 | 요구를 수용 조건과 구성요소의 책임으로 나눈다. |
| AI 도구와 개발 | 작업 문맥과 검토 지점을 정해 AI 도구로 변경을 만든다. |
| 검사와 review | 결함을 재현하고 변경의 정확성과 위험을 검토한다. |
| 배포와 개선 | 배포와 rollback을 재현하고 검사 결과를 다음 변경에 반영한다. |

<a id="개념과-실습"></a>

**설명과 실습** [요구사항과 AI 개발의 수용 조건](F2-software-engineering/F2.3-requirements-engineering-specification.md#content-specification), [Coding Agent의 문맥과 재사용 절차](F2-software-engineering/F2.5-agent-assisted-coding.md#content-coding-context), [상태, 보안과 배포 결과 검증](F2-software-engineering/F2.6-testing-verification.md#content-verification-delivery)

<a id="통합-프로젝트"></a>

**통합 프로젝트** 명세, 코드, 테스트와 배포 기록을 갖춘 소프트웨어

<details>
<summary>다른 분야에서 함께 쓰는 기술</summary>

| 기술 | 소속 분야 |
| --- | --- |
| [Prompt & Context Engineering](../tracks/T4-applications-agents/T4.1-ai-application-engineering.md#tech-prompt-context) | [T4.1 AI Application Engineering](../tracks/T4-applications-agents/T4.1-ai-application-engineering.md#area-t4-1) |
| [Model Context Protocol Integration](../tracks/T4-applications-agents/T4.3-agent-systems.md#tech-mcp) | [T4.3 Agent Systems](../tracks/T4-applications-agents/T4.3-agent-systems.md#area-t4-3) |

</details>
