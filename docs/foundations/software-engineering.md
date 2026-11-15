# F2 Modern Software Engineering

요구를 명세하고 AI 도구와 함께 소프트웨어를 설계하고 개발한 뒤 검증하고 운영한다.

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

[분야별 품질 요건과 결과물](../quality/requirements.md)

[이 파트의 전체 구성](README.md) / [전체 학습 과정](../CURRICULUM.md) / [전체 지도](../../README.md)
