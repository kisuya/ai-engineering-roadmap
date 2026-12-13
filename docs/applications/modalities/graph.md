# Graph / Knowledge

지식 그래프는 같은 이름을 가진 개체도 ID로 구별하고, 관계를 방향이 있는 간선으로 저장한다. 장비가 어느 공정에 쓰이는지 두 관계를 연결해 답해 본다.

## 연결 트랙

| 트랙 | 이 분야에서 쓰는 기술 |
| --- | --- |
| [T1 Data & Knowledge](../../tracks/T1-data-knowledge.md#study-t1-structured) | 개체 ID와 관계의 방향을 정하고 주어, 관계, 목적어를 기록한다. |
| [T4 Applications & Agents](../../tracks/T4-applications-agents.md#study-t4-tools) | 질의 도구가 반환한 개체와 경로를 답변 근거로 사용한다. |

## 원문에서 읽을 부분

Stanford CS224V 2026 가을 6강에서 관계형 표와 그래프의 차이를 읽는다. RDF 트리플과 음악가의 악기 및 소속 예제에서는 관계를 따라 어떤 질문에 답할 수 있는지 본다. [Lecture 6, PDF 4~5쪽](https://web.stanford.edu/class/cs224v/lectures_2026/l-agentic.pdf#page=4), [같은 강의 13~19쪽](https://web.stanford.edu/class/cs224v/lectures_2026/l-agentic.pdf#page=13)

## 로드맵 실습 | 두 간선을 연결해 공정 찾기

1. 세 간선을 기록한다. (부품 P, 장착됨, 장비 E1), (장비 E1, 사용됨, 공정 L1), (장비 E2, 사용됨, 공정 L2). E1과 E2의 표시명은 모두 “프레스”다.
2. “부품 P를 사용하는 공정은 어디인가?”에 답할 때 거친 ID와 간선을 적는다. 표시명으로 두 장비를 합쳤을 때 왜 잘못된 공정이 나타나는지 확인한다.

**확인할 결과** P에서 E1을 거쳐 L1에 이르는 두 간선. L2는 같은 이름의 다른 장비에 연결돼 있으므로 답에서 빠져야 한다.

장비와 공정 ID에 검사 결과를 연결하는 예로 확장하려면 [Manufacturing](../domains/manufacturing.md)의 검사표를 함께 본다.

<details>
<summary>관련 기술과 더 읽을 자료</summary>

## 기술 개요

- [Knowledge Representation](../../tracks/T1-data-knowledge/T1.4-knowledge-representation-querying.md#tech-knowledge-representation): 개체, 관계, 규칙으로 지식을 표현한다.
- [Knowledge Graphs](../../tracks/T1-data-knowledge/T1.4-knowledge-representation-querying.md#tech-knowledge-graphs): 관계형 지식 그래프를 구축하고 질의한다.
- [Graph Neural Networks](../../tracks/T2-models-training/T2.4-modality-specific-models.md#tech-graph-neural-networks): 그래프 구조 위에서 메시지 전달을 학습한다.

## 설명과 실습

- [구조 지식과 지식 그래프](../../tracks/T1-data-knowledge/T1.4-knowledge-representation-querying.md#content-knowledge-graphs): 개체와 관계를 명시적으로 표현하고 지식 애플리케이션에서 사용하는 방식을 살펴본다.

## 기술별 원문 자료

- Knowledge Graphs / CS 224V 2026 가을 / [Lecture 6: Graphs and Tables, PDF 2, 3, 4, 5쪽](https://web.stanford.edu/class/cs224v/lectures_2026/l-agentic.pdf)

</details>
