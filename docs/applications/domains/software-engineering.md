# Software Engineering

AI가 바꾼 코드가 요구사항을 만족하는지 테스트로 확인한다. 개발 중에는 AI 도구가 제안한 변경을 검토하고, 제품 안에서는 에이전트가 선택한 행동과 실행 결과를 검사한다.

## 연결 트랙

| 트랙 | 이 분야에서 쓰는 기술 |
| --- | --- |
| [T4 Applications & Agents](../../tracks/T4-applications-agents.md#study-t4-rag) | 검색한 문서와 답변에 쓰인 인용을 대조한다. |
| [T5 Evaluation & Trust](../../tracks/T5-evaluation-trust.md#study-t5-agent-eval) | 사용자에게 보인 답과 내부에 기록한 성공 여부를 대조한다. |

코드를 고치고 테스트하는 연습은 [F2 Modern Software Engineering](../../foundations/F2-software-engineering.md#study-f2-testing-delivery)에서 시작할 수 있다.

## 원문에서 읽을 부분

Stanford CS193V 2026 가을 A6은 필요한 기능을 정하고 구현한 뒤 서버를 다시 띄워 결과를 확인하는 과제다. [A6, Steps 2~5](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a6/#step-two-decide-what-you-want)

<details>
<summary>관련 기술과 더 읽을 자료</summary>

## 기술 개요

- [Agent-Assisted Coding](../../foundations/F2-software-engineering/F2.5-agent-assisted-coding.md#tech-coding-agent-use): 기존 Coding Agent를 사용해 구현하고 수정한다.
- [Coding Agent Engineering](../../tracks/T4-applications-agents/T4.4-advanced-self-improving-agents.md#tech-coding-agents): 코드 탐색, 편집, 실행, 검증 도구를 가진 agent를 구현한다.

## 설명과 실습

- [Coding Agent의 문맥과 재사용 절차](../../foundations/F2-software-engineering/F2.5-agent-assisted-coding.md#content-coding-context): 기존 Coding Agent에 프로젝트 규약과 작업 맥락을 제공하고 변경을 검토한다.
- [Coding Agent 구현과 자기 개선](../../tracks/T4-applications-agents/T4.4-advanced-self-improving-agents.md#content-self-improving): 개발 도구를 쓰는 에이전트와 실행 근거를 이용한 구성 개선을 살펴본다.

## 기술별 원문 자료

- Coding Agent Engineering / CME 295 2026 가을 / [Fall 2026 Lecture 6, PDF 16, 55, 69, 88, 89, 100, 115, 133쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture6.pdf)
- Agent-Assisted Coding / CS 146S 2026 가을 / [Parts I–V](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week1/assignment.md)

## Stanford 참고 강의

- [CS 329A Self Improving AI Agents](../../resources/courses/README.md#offering-stanford-cs329a-2025-autumn) / 2025 가을 / [강의계획](https://cs329a.stanford.edu/)

  Course Overview 2~3문단에서 STEM 연구 보조, 로봇과 코딩을 응용 사례로 든다. 프로젝트 주제는 학생이 정한다.

- [CS 146S The Modern Software Developer](../../resources/courses/README.md#offering-stanford-cs146s-2026-autumn) / 2026 가을 / [강의계획](https://themodernsoftware.dev/)

- [CS 193V Effective Vibecoding](../../resources/courses/README.md#offering-stanford-cs193v-2026-autumn) / 2026 가을 / [강의계획](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/syllabus)

</details>
