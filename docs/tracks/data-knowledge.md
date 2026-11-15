# T1 Data & Knowledge

AI에 쓸 데이터를 수집하고 품질을 관리하며, 저장과 검색, 지식 표현을 설계한다.

[전체 학습 과정](../CURRICULUM.md#tracks) / [세부 영역과 기술](../topics/TECHNOLOGY_CATALOG.md#area-t1) / [Stanford 강의와 Syllabus](#courses)

주제 제목을 누르면 설명과 실습을 읽을 수 있습니다. 원문 자료의 수준과 필수 여부는 해당 강의를 기준으로 표시합니다.

<a id="study-area-t1-1"></a>

## Data Lifecycle & Quality

데이터를 수집하고 품질을 점검하며, 정제와 중복 제거, 합성 데이터 생성을 다룬다.

<a id="study-content-training-data"></a>

### [훈련 데이터의 수집과 파이프라인](../topics/README.md#content-training-data)

원시 데이터를 모델 훈련에 쓸 자료로 변환하고 선택과 중복 제거의 영향을 확인한다.

- 원문 자료 예: [CS 336 2026 봄: Assignment 4 v26.0.1, overview, PDF 1, 2쪽](https://github.com/stanford-cs336/assignment4-data/blob/0555bea66369872d912652debf10b115ca0688c8/cs336_assignment4_data.pdf) (Data Collection & Processing, 원 강의 L3 구현 요구, 필수)

[이 영역의 기술과 선수지식](../topics/TECHNOLOGY_CATALOG.md#area-t1-1)

<a id="study-area-t1-2"></a>

## Storage & Pipelines

데이터의 변환과 저장을 연결하고 저장 구조와 원천 및 변환 이력을 관리한다.

- [훈련 데이터의 수집과 파이프라인](../topics/README.md#content-training-data)

- [Data Engineering & Pipelines](../topics/TECHNOLOGY_CATALOG.md#tech-data-pipelines)
- [Data Storage & Modeling](../topics/TECHNOLOGY_CATALOG.md#tech-data-storage)
- [Data Lineage & Provenance](../topics/TECHNOLOGY_CATALOG.md#tech-data-lineage)

<a id="study-area-t1-3"></a>

## Retrieval & Knowledge

관련 자료의 검색과 순위화, 벡터 검색과 지식 표현, 지식 그래프를 다룬다.

<a id="study-content-retrieval-ranking"></a>

### [검색 인덱스와 순위화](../topics/README.md#content-retrieval-ranking)

질의에 맞는 자료를 찾고 검색 후보의 점수와 순서를 검증한다.

- 원문 자료 예: [CS 329Z 2026 가을: HW1 problems 3–4, PDF 8, 9, 10쪽](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) (Information Retrieval, 원 강의 L3 구현 요구, 필수)

<a id="study-content-knowledge-graphs"></a>

### [구조 지식과 지식 그래프](../topics/README.md#content-knowledge-graphs)

개체와 관계를 명시적으로 표현하고 지식 애플리케이션에서 사용하는 방식을 살펴본다.

- 원문 자료 예: [CS 224V 2026 가을: Lecture 6: Graphs and Tables, PDF 2, 3, 4, 5쪽](https://web.stanford.edu/class/cs224v/lectures_2026/l-agentic.pdf) (Knowledge Graphs, 원 강의 L2 원리 설명, 필수)

[이 영역의 기술과 선수지식](../topics/TECHNOLOGY_CATALOG.md#area-t1-3)

<a id="courses"></a>

## Stanford 강의와 Syllabus

이 분야에 연결된 강의와 읽을 부분입니다. 강의 이름에서 선수지식과 과제, 평가 및 자료 목록을 볼 수 있습니다. 아래 연결은 강의 전체를 필수로 수강해야 한다는 뜻은 아닙니다.

### [CS 336: Language Modeling from Scratch](../courses/README.md#offering-stanford-cs336-2026-spring)

2026 봄 / [Syllabus와 강의계획](https://cs336.stanford.edu/)

**함께 읽을 주제**: [훈련 데이터의 수집과 파이프라인](../topics/README.md#content-training-data)

**이 분야에서 볼 내용**: [Data Collection & Processing](../topics/TECHNOLOGY_CATALOG.md#tech-data-collection), [Data Curation & Filtering](../topics/TECHNOLOGY_CATALOG.md#tech-data-curation), [Deduplication](../topics/TECHNOLOGY_CATALOG.md#tech-deduplication), [Data Engineering & Pipelines](../topics/TECHNOLOGY_CATALOG.md#tech-data-pipelines)

### [CS 329Z: Engineering AI Agents](../courses/README.md#offering-stanford-cs329z-2026-autumn)

2026 가을 / [Syllabus와 강의계획](https://cs329z.stanford.edu/)

**함께 읽을 주제**: [검색 인덱스와 순위화](../topics/README.md#content-retrieval-ranking)

**이 분야에서 볼 내용**: [Information Retrieval](../topics/TECHNOLOGY_CATALOG.md#tech-information-retrieval), [Search Ranking & Reranking](../topics/TECHNOLOGY_CATALOG.md#tech-ranking)

### [CS 224V: Agentic AI](../courses/README.md#offering-stanford-cs224v-2026-autumn)

2026 가을 / [Syllabus와 강의계획](https://web.stanford.edu/class/cs224v/schedule.html)

**함께 읽을 주제**: [구조 지식과 지식 그래프](../topics/README.md#content-knowledge-graphs)

**이 분야에서 볼 내용**: [Knowledge Graphs](../topics/TECHNOLOGY_CATALOG.md#tech-knowledge-graphs)

<details>
<summary>전체 기술 지도, 구현 선수지식과 권장 학습 흐름</summary>

## 학습 목표

목적에 맞는 데이터를 구축하고 검색 가능한 지식으로 연결한다.

<a id="technology-map"></a>

## 세부 기술 지도

![T1의 세부 영역과 소속 기술](../assets/technology-map-t1.svg)

[기술 지도 크게 보기](../assets/technology-map-t1.svg)

큰 상자는 세부 영역, 작은 상자는 소속 기술이다. 위치와 묶음은 분류를 보여주며 학습 순서를 뜻하지 않는다. 크게 보기에서 기술 이름을 누르면 정의와 참고 자료를 읽을 수 있다.

<details>
<summary>세부 영역의 범위</summary>

| 세부 영역 | 배우는 내용 |
| --- | --- |
| [Data Lifecycle & Quality](../topics/TECHNOLOGY_CATALOG.md#area-t1-1) | 데이터를 수집하고 품질을 점검하며, 정제와 중복 제거, 합성 데이터 생성을 다룬다. |
| [Storage & Pipelines](../topics/TECHNOLOGY_CATALOG.md#area-t1-2) | 데이터의 변환과 저장을 연결하고 저장 구조와 원천 및 변환 이력을 관리한다. |
| [Retrieval & Knowledge](../topics/TECHNOLOGY_CATALOG.md#area-t1-3) | 관련 자료의 검색과 순위화, 벡터 검색과 지식 표현, 지식 그래프를 다룬다. |

</details>

<a id="prerequisites"></a>

<details>
<summary>직접 구현에 필요한 선수관계</summary>

선택한 기술을 직접 구현하기 전에 확인할 지식과 최소 수준이다. 기술의 분류나 아래의 권장 학습 흐름과 구분한다. API를 활용하는 모듈의 준비 사항은 해당 모듈에서 확인한다.

| 직접 구현할 기술 | 먼저 확인할 선수지식 |
| --- | --- |
| [Data Engineering & Pipelines](../topics/TECHNOLOGY_CATALOG.md#tech-data-pipelines) | [Data Collection & Processing](../topics/TECHNOLOGY_CATALOG.md#tech-data-collection) (L2 원리 설명)<br>[Programming & Python](../topics/TECHNOLOGY_CATALOG.md#tech-programming) (L2 원리 설명) |
| [Data Curation & Filtering](../topics/TECHNOLOGY_CATALOG.md#tech-data-curation) | [Data Quality](../topics/TECHNOLOGY_CATALOG.md#tech-data-quality) (L2 원리 설명) |
| [Deduplication](../topics/TECHNOLOGY_CATALOG.md#tech-deduplication) | [Algorithms & Data Structures](../topics/TECHNOLOGY_CATALOG.md#tech-algorithms) (L2 원리 설명) |
| [Data Lineage & Provenance](../topics/TECHNOLOGY_CATALOG.md#tech-data-lineage) | [Data Engineering & Pipelines](../topics/TECHNOLOGY_CATALOG.md#tech-data-pipelines) (L2 원리 설명) |
| [Information Retrieval](../topics/TECHNOLOGY_CATALOG.md#tech-information-retrieval) | [Algorithms & Data Structures](../topics/TECHNOLOGY_CATALOG.md#tech-algorithms) (L2 원리 설명) |
| [Search Ranking & Reranking](../topics/TECHNOLOGY_CATALOG.md#tech-ranking) | [Information Retrieval](../topics/TECHNOLOGY_CATALOG.md#tech-information-retrieval) (L2 원리 설명) |
| [Vector Search](../topics/TECHNOLOGY_CATALOG.md#tech-vector-search) | [Embeddings](../topics/TECHNOLOGY_CATALOG.md#tech-embeddings) (L2 원리 설명)<br>[Information Retrieval](../topics/TECHNOLOGY_CATALOG.md#tech-information-retrieval) (L2 원리 설명) |
| [Knowledge Graphs](../topics/TECHNOLOGY_CATALOG.md#tech-knowledge-graphs) | [Knowledge Representation](../topics/TECHNOLOGY_CATALOG.md#tech-knowledge-representation) (L2 원리 설명)<br>[Data Storage & Modeling](../topics/TECHNOLOGY_CATALOG.md#tech-data-storage) (L2 원리 설명) |

</details>

## 필요한 기초

[F1의 수학과 모델 원리](../foundations/ai-computational.md), [F2의 소프트웨어 개발과 검증](../foundations/software-engineering.md) 중 실습에 필요한 부분을 보충한다. 직접 구현에 필요한 선수지식은 각 기술의 설명에서, 모듈의 준비 사항은 역할별 과정에서 확인한다.

<a id="study-flow"></a>

## 학습 흐름

권장 학습 순서다. 모든 단계를 각 기술의 필수 선수조건으로 해석하지 않는다.

<a id="step-1"></a>

### 1. 데이터 수집과 품질

수집과 정제 기준을 정하고 품질을 검사한다.

**주요 기술**: [Data Collection & Processing](../topics/TECHNOLOGY_CATALOG.md#tech-data-collection), [Data Quality](../topics/TECHNOLOGY_CATALOG.md#tech-data-quality), [Data Curation & Filtering](../topics/TECHNOLOGY_CATALOG.md#tech-data-curation), [Deduplication](../topics/TECHNOLOGY_CATALOG.md#tech-deduplication)

**개념과 실습**

- [훈련 데이터의 수집과 파이프라인](../topics/README.md#content-training-data)

<a id="step-2"></a>

### 2. 저장과 pipeline

변환과 저장을 재현하고 원천부터 사용까지 추적한다.

**주요 기술**: [Data Storage & Modeling](../topics/TECHNOLOGY_CATALOG.md#tech-data-storage), [Data Engineering & Pipelines](../topics/TECHNOLOGY_CATALOG.md#tech-data-pipelines), [Data Lineage & Provenance](../topics/TECHNOLOGY_CATALOG.md#tech-data-lineage)

**개념과 실습**

- [훈련 데이터의 수집과 파이프라인](../topics/README.md#content-training-data)

<a id="step-3"></a>

### 3. 검색과 ranking

검색 후보와 순위를 구현하고 관련성을 비교한다.

**주요 기술**: [Information Retrieval](../topics/TECHNOLOGY_CATALOG.md#tech-information-retrieval), [Search Ranking & Reranking](../topics/TECHNOLOGY_CATALOG.md#tech-ranking), [Vector Search](../topics/TECHNOLOGY_CATALOG.md#tech-vector-search)

**개념과 실습**

- [검색 인덱스와 순위화](../topics/README.md#content-retrieval-ranking)

<a id="step-4"></a>

### 4. 지식 구조와 활용

문서와 구조화 지식을 질의 가능한 형태로 연결한다.

**주요 기술**: [Knowledge Representation](../topics/TECHNOLOGY_CATALOG.md#tech-knowledge-representation), [Knowledge Graphs](../topics/TECHNOLOGY_CATALOG.md#tech-knowledge-graphs), [Knowledge Applications](../topics/TECHNOLOGY_CATALOG.md#tech-knowledge-apps)

**개념과 실습**

- [구조 지식과 지식 그래프](../topics/README.md#content-knowledge-graphs)
- [검색 근거와 RAG 응답](../topics/README.md#content-rag)

## 통합 프로젝트

품질 검사와 검색 평가를 갖춘 지식 pipeline

### 프로젝트에서 확인할 것

| 품질 요건 | 확인할 결과물 |
| --- | --- |
| [Q1 Evaluation & Reliability](../quality/requirements.md#requirement-q1) | 품질, 검색 relevance 검사 |
| [Q2 Security & Identity](../quality/requirements.md#requirement-q2) | 저장, 검색 접근 정책 |
| [Q3 Observability & Operations](../quality/requirements.md#requirement-q3) | pipeline freshness, 재처리 |
| [Q4 Data Governance](../quality/requirements.md#requirement-q4) | lineage, 보존과 삭제, 동의 |
| [Q5 AI Economics](../quality/requirements.md#requirement-q5) | 저장, 처리, 검색 단가 |
| [Q6 Human-AI Operations](../quality/requirements.md#requirement-q6) | curation 검토, 에스컬레이션 |

## 관련 학습 과정

| 과정 | 이 트랙과의 연결 |
| --- | --- |
| [Agent Engineer](../pathways/agent-engineer.md)<br>[여섯 모듈의 상세 안내](../pathways/agent-engineer.md) | 다른 트랙과 함께 사용하는 분야 |
| [Model Engineer](../pathways/model-engineer.md) | 다른 트랙과 함께 사용하는 분야 |
| [AI Platform Engineer](../pathways/platform-engineer.md) | 다른 트랙과 함께 사용하는 분야 |
| [Applied AI / AX](../pathways/applied-ai-ax.md) | 다른 트랙과 함께 사용하는 분야 |

</details>

[이 분야의 학습 주제](../topics/README.md#content-area-t1) / [도메인](../domains/README.md) / [모달리티](../modalities/README.md) / [다른 트랙 보기](README.md) / [전체 지도](../../README.md)
