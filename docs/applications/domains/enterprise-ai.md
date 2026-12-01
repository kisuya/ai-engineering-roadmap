# Enterprise AI / AX

반복 업무에 AI를 넣으면 초안 작성은 빨라져도 검토나 재작업은 늘 수 있다. 요청 한 건이 끝날 때까지 누가 무엇을 하는지 그리고, 기존 절차와 같은 기준으로 비교한다.

## 연결 트랙

| 트랙 | 이 분야에서 쓰는 기술 |
| --- | --- |
| [T6 AI Product & Transformation](../../tracks/T6-product-transformation.md#study-t6-adoption) | 승인권과 예외 처리 담당자를 정하고 건당 비용을 계산한다. |
| [T4 Applications & Agents](../../tracks/T4-applications-agents.md#study-t4-harness) | 초안 작성과 승인 후 실행을 다른 동작으로 나눈다. |
| [T5 Evaluation & Trust](../../tracks/T5-evaluation-trust.md#study-t5-agent-eval) | 담당자에게 실제로 이관됐는지 상태 기록으로 확인한다. |

## 원문에서 읽을 부분

Stanford MS&E 203 2026 가을 프로젝트에서는 팀의 결정권을 문서화하고, 작동하는 제품과 평가 결과로 출시 여부를 판단한다. [Team Charter](https://www.msande203.com/project/#charter), [Project Gates 2~3](https://www.msande203.com/project/#gates)

## 로드맵 실습 | 구매 요청의 승인 단계 설계하기

1. 가상 구매팀은 월 80건을 건당 10분에 처리한다. AI 도입 후에는 초안 검토에 건당 6분이 들고, 20건은 예외라서 각각 4분이 더 든다. 접수부터 확정까지 담당자를 표시하고 예외를 수동 대기열에 넣는다.
2. 한 달 총 작업 시간을 비교한다. 사람이 쓰던 800분은 560분이 된다. 승인 로그가 빠진 한 건을 발견했다면 절약 시간과 별도로 어떤 요청의 확정을 보류할지 기록한다.

**확인할 결과** 담당자와 승인 조건을 표시한 업무 흐름도, 월간 작업 시간표, 확정을 보류한 이유.

구매 문의를 음성으로 접수한다면 [Speech / Audio](../modalities/audio.md)에서 잘못 전사된 항목을 찾는 방법을 연습할 수 있다.

<details>
<summary>관련 기술과 더 읽을 자료</summary>

## 기술 개요

- [AI Adoption & Change Management](../../tracks/T6-product-transformation/T6.3-transformation-economics.md#tech-adoption-change): 도입, 훈련, 책임, 저항을 다룬다.
- [AI-Native Organizations](../../tracks/T6-product-transformation/T6.3-transformation-economics.md#tech-ai-native-org): AI 역량을 중심으로 운영, 역할, 통제를 재설계한다.

## Stanford 참고 강의

- [MS&E 203 Building and Evaluating AI Products](../../resources/courses/README.md#offering-stanford-mse203-2026-autumn) / 2026 가을 / [강의계획](https://www.msande203.com/syllabus/)

</details>
