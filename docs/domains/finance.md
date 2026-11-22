# Finance

재무 표에 관한 답을 검토할 때는 숫자뿐 아니라 기간, 단위, 계산 근거가 맞아야 한다. 원문 셀과 계산식을 함께 남기면 답이 틀린 지점을 찾을 수 있다.

[전체 지도](../../README.md) / [도메인 목록](../../README.md#domains) / [모달리티 목록](../../README.md#modalities)

## 연결 트랙

| 트랙 | 이 분야에서 쓰는 기술 |
| --- | --- |
| [T1 Data & Knowledge](../tracks/T1-data-knowledge.md#study-t1-structured) | 연도, 항목, 단위로 표의 셀을 식별한다. |
| [T4 Applications & Agents](../tracks/T4-applications-agents.md#study-t4-rag) | 계산에 사용한 셀을 답변의 근거로 돌려준다. |
| [T5 Evaluation & Trust](../tracks/T5-evaluation-trust.md#study-t5-validity) | 숫자와 설명이 원자료와 일치하는지 따로 채점한다. |

## 원문에서 읽을 부분

- Stanford CS224N 2024 봄 학생 프로젝트의 그림 1에서 재무 표와 본문을 함께 읽어야 풀 수 있는 FinQA 문항을 본다. [학생 보고서, PDF 2쪽 그림 1](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1246/final-reports/256942674.pdf#page=2), [해당 학기 프로젝트 목록](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1246/project.html)
- Stanford CS224V 2026 가을 6강에서 행, 열, 키로 표의 값을 찾는 방법을 읽는다. [Lecture 6, PDF 4~5쪽](https://web.stanford.edu/class/cs224v/lectures_2026/l-agentic.pdf#page=4)

## 로드맵 실습 | 매출 변화의 단위와 분모 확인하기

| 항목 (백만원) | 2024년 | 2025년 |
| --- | ---: | ---: |
| 매출 | 80 | 100 |

1. 위 가상 표에 대한 두 답변 “매출이 2,000만원 늘었다”와 “매출이 20% 늘었다”를 각각 검산한다. 근거로 쓴 셀 두 개를 표시한다.
2. 증가액과 전년 대비 증가율을 따로 계산한다. 같은 표에서 2026년 이익률을 물으면 어느 기간의 어떤 항목이 더 필요한지 적는다.

**확인할 결과** 연도와 항목을 표시한 계산표. 증가액은 2,000만원, 전년 대비 증가율은 20/80 = 25%다. 2026년 이익률은 주어진 표로 계산할 수 없다.

표의 항목과 근거 문서를 ID로 연결하는 방법은 [Graph / Knowledge](../modalities/graph.md)에서 살펴본다.
