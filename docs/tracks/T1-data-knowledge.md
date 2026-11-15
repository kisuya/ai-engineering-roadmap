# T1 Data & Knowledge

AI에 쓸 데이터를 수집하고 품질을 관리하며, 저장과 검색, 지식 표현을 설계한다.

[전체 지도](../../README.md) / [세부 영역과 기술](../topics/TECHNOLOGY_CATALOG.md#area-t1) / [Stanford 강의와 Syllabus](#courses)

주제 제목을 누르면 설명과 실습을 읽을 수 있습니다. 원문 자료의 수준과 필수 여부는 해당 강의를 기준으로 표시합니다.

## 세부 영역

- <a id="study-area-t1-1"></a>[Data Lifecycle & Quality](../topics/TECHNOLOGY_CATALOG.md#area-t1-1): 데이터를 수집하고 품질을 점검하며, 정제와 중복 제거, 합성 데이터 생성을 다룬다.
- <a id="study-area-t1-2"></a>[Storage & Pipelines](../topics/TECHNOLOGY_CATALOG.md#area-t1-2): 데이터의 변환과 저장을 연결하고 저장 구조와 원천 및 변환 이력을 관리한다.
- <a id="study-area-t1-3"></a>[Retrieval & Knowledge](../topics/TECHNOLOGY_CATALOG.md#area-t1-3): 관련 자료의 검색과 순위화, 벡터 검색과 지식 표현, 지식 그래프를 다룬다.

## 학습할 내용

Syllabus의 주제를 학습 항목으로 묶었습니다. 각 Step에서 공부할 개념을 보고 설명과 실습, 강의자료로 이어갈 수 있습니다.

1. [데이터 수집과 파이프라인](#study-t1-sources)
2. [데이터 품질과 구성](#study-t1-quality)
3. [Agent를 위한 데이터](#study-t1-agent-data)
4. [검색 인덱스와 순위화](#study-t1-search)
5. [구조 지식과 혼합 데이터](#study-t1-structured)

<a id="study-t1-sources"></a>

<a id="study-content-training-data"></a>

### Step 1. 데이터 수집과 파이프라인

원시 자료를 모델과 앱에서 쓸 데이터로 바꾼다.

- <a id="topic-t1-sources-sources"></a>[훈련 데이터의 출처와 데이터셋 선택](../topics/TECHNOLOGY_CATALOG.md#tech-data-collection)
- <a id="topic-t1-sources-crawl"></a>[Common Crawl에서 훈련용 데이터 만들기](../topics/TECHNOLOGY_CATALOG.md#tech-data-pipelines)
- <a id="topic-t1-sources-curation"></a>[여러 관점에서 지식 수집과 정리하기](../topics/TECHNOLOGY_CATALOG.md#tech-data-curation)
- <a id="topic-t1-sources-provenance"></a>[데이터 출처와 선택 기준 기록하기](../topics/TECHNOLOGY_CATALOG.md#tech-data-lineage)

**설명과 실습**: [훈련 데이터의 수집과 파이프라인](../topics/README.md#content-training-data)

**강의에서 볼 부분**

- [CS 336 2026 봄: Lectures 13–14: Sources, datasets, filtering, deduplication, mixing, synthetic data](https://cs336.stanford.edu/)
- [CS 224V 2026 가을: Sep 28: Knowledge Curation (STORM / Co-STORM)](https://web.stanford.edu/class/cs224v/schedule.html)
- [CS 329Z 2026 가을: Nov 2: Data Selection & Quality](https://cs329z.stanford.edu/)

<a id="study-t1-quality"></a>

### Step 2. 데이터 품질과 구성

필터링과 중복 제거, 혼합 및 합성 데이터의 용도를 구분한다.

- <a id="topic-t1-quality-filter"></a>[데이터 필터링과 품질 기준](../topics/TECHNOLOGY_CATALOG.md#tech-data-curation) / [Data Quality](../topics/TECHNOLOGY_CATALOG.md#tech-data-quality)
- <a id="topic-t1-quality-dedup"></a>[문서 중복 제거](../topics/TECHNOLOGY_CATALOG.md#tech-deduplication)
- <a id="topic-t1-quality-mix"></a>[데이터 혼합과 Synthetic Data](../topics/TECHNOLOGY_CATALOG.md#tech-synthetic-data)
- <a id="topic-t1-quality-selection"></a>[정보량에 따른 데이터 선택과 Annotation](../topics/TECHNOLOGY_CATALOG.md#tech-data-quality)

**설명과 실습**: [훈련 데이터의 수집과 파이프라인](../topics/README.md#content-training-data)

**강의에서 볼 부분**

- [CS 336 2026 봄: Lectures 13–14: Sources, datasets, filtering, deduplication, mixing, synthetic data](https://cs336.stanford.edu/)
- [CS 329Z 2026 가을: Nov 2: Data Selection & Quality](https://cs329z.stanford.edu/)

<a id="study-t1-agent-data"></a>

### Step 3. Agent를 위한 데이터

실행 과정과 사람의 피드백을 학습 및 평가 데이터로 정리한다.

- <a id="topic-t1-agent-data-traces"></a>[Agent Trace, Demonstration과 Feedback](../topics/TECHNOLOGY_CATALOG.md#tech-data-collection)
- <a id="topic-t1-agent-data-purposes"></a>[최적화 데이터와 평가 데이터 구분](../topics/TECHNOLOGY_CATALOG.md#tech-data-curation)
- <a id="topic-t1-agent-data-flywheel"></a>[Human-Agent Interaction과 Data Flywheel](../topics/TECHNOLOGY_CATALOG.md#tech-data-pipelines)
- <a id="topic-t1-agent-data-annotation"></a>[AI-assisted Annotation과 Data Attribution](../topics/TECHNOLOGY_CATALOG.md#tech-data-quality)

**설명과 실습**: [훈련 데이터의 수집과 파이프라인](../topics/README.md#content-training-data)

**강의에서 볼 부분**

- [CS 329Z 2026 가을: Oct 28: What Data Do Agents Need?](https://cs329z.stanford.edu/)
- [STATS 357 2026 봄: Lectures 13–14: Prediction-powered inference and AI-assisted annotation](https://tijana-zrnic.github.io/stats357/)
- [STATS 357 2026 봄: Lecture 15: Data attribution](https://tijana-zrnic.github.io/stats357/)

<a id="study-t1-search"></a>

<a id="study-content-retrieval-ranking"></a>

### Step 4. 검색 인덱스와 순위화

자료를 찾는 표현과 검색 방식, 후보 정렬을 공부한다.

- <a id="topic-t1-search-chunking"></a>[Chunking, Contextual Retrieval과 RAPTOR](../topics/TECHNOLOGY_CATALOG.md#tech-information-retrieval)
- <a id="topic-t1-search-sparse"></a>[BM25와 Dense Passage Retrieval](../topics/TECHNOLOGY_CATALOG.md#tech-information-retrieval)
- <a id="topic-t1-search-vector"></a>[Vector Search와 HNSW 인덱스](../topics/TECHNOLOGY_CATALOG.md#tech-vector-search)
- <a id="topic-t1-search-ranking"></a>[Hybrid Search, Reranking과 ColBERT](../topics/TECHNOLOGY_CATALOG.md#tech-ranking)
- <a id="topic-t1-search-quality"></a>[검색 Recall과 Precision, 제약조건 검색](../topics/TECHNOLOGY_CATALOG.md#tech-information-retrieval)

**설명과 실습**: [검색 인덱스와 순위화](../topics/README.md#content-retrieval-ranking)

**강의에서 볼 부분**

- [CS 329Z 2026 가을: Sep 30: Retrieval-Augmented Generation (RAG)](https://cs329z.stanford.edu/)
- [CS 224V 2026 가을: Oct 5 and 12: Accountable AI and Constraint Satisfaction Based Retrievers](https://web.stanford.edu/class/cs224v/schedule.html)

<a id="study-t1-structured"></a>

<a id="study-content-knowledge-graphs"></a>

### Step 5. 구조 지식과 혼합 데이터

지식 그래프와 제약조건, 구조 및 비구조 자료를 연결한다.

- <a id="topic-t1-structured-graphs"></a>[Knowledge Base와 Graph Query](../topics/TECHNOLOGY_CATALOG.md#tech-knowledge-graphs)
- <a id="topic-t1-structured-semantics"></a>[Semantic Parsing과 ReAct 기반 검색](../topics/TECHNOLOGY_CATALOG.md#tech-knowledge-representation)
- <a id="topic-t1-structured-constraints"></a>[SMT와 제약조건을 만족하는 검색](../topics/TECHNOLOGY_CATALOG.md#tech-knowledge-representation)
- <a id="topic-t1-structured-hybrid"></a>[자연어 검색과 SQL을 결합하는 SUQL](../topics/TECHNOLOGY_CATALOG.md#tech-knowledge-representation)
- <a id="topic-t1-structured-schema"></a>[자동 Schema 구성과 데이터 정합](../topics/TECHNOLOGY_CATALOG.md#tech-knowledge-representation)

**설명과 실습**: [구조 지식과 지식 그래프](../topics/README.md#content-knowledge-graphs)

**강의에서 볼 부분**

- [CS 224V 2026 가을: Oct 26: ReAct Agents for Querying Knowledge Bases and Graphs](https://web.stanford.edu/class/cs224v/schedule.html)
- [CS 224V 2026 가을: Oct 5 and 12: Accountable AI and Constraint Satisfaction Based Retrievers](https://web.stanford.edu/class/cs224v/schedule.html)
- [CS 224V 2026 가을: Nov 2: Querying Hybrid Data (SUQL)](https://web.stanford.edu/class/cs224v/schedule.html)
- [CS 224V 2026 가을: Nov 11: Long-Context Long-Horizon Deep Researcher (SLIDERS)](https://web.stanford.edu/class/cs224v/schedule.html)

Step 번호는 권장 정리 순서입니다. 직접 구현에 필요한 선수지식은 각 기술의 설명에서 따로 확인할 수 있습니다.

## 구현과 운영에서 함께 볼 내용

<a id="engineering-q4"></a>

### 데이터의 출처와 관리

- [Data Lineage & Provenance](../topics/TECHNOLOGY_CATALOG.md#tech-data-lineage): 원천부터 변환을 거쳐 사용까지 데이터 이력을 추적한다.

**함께 볼 내용**: [T5 Evaluation & Trust](T5-evaluation-trust.md#engineering-q4), [T4 Applications & Agents](T4-applications-agents.md#engineering-q4)

<a id="project-assessment"></a>

## 프로젝트 평가 기준

각 분야에서 확인할 학습 목표와 결과물입니다. 실제 서비스의 운영 조건은 적용 환경과 책임 범위에 맞춰 별도로 확인합니다.

| 확인할 항목 | 학습 수준 | 확인할 결과물 |
| --- | --- | --- |
| <a id="assessment-q1"></a>[품질과 회귀 검사](T5-evaluation-trust.md#quality-assurance) | L3 | 품질, 검색 relevance 검사 |
| <a id="assessment-q2"></a>[보안과 권한](T5-evaluation-trust.md#engineering-q2) | L3 | 저장, 검색 접근 정책 |
| <a id="assessment-q3"></a>[관측과 복구](T3-systems-inference.md#engineering-q3) | L3 | pipeline freshness, 재처리 |
| <a id="assessment-q4"></a>[데이터의 출처와 관리](#engineering-q4) | L3 | lineage, 보존과 삭제, 동의 |
| <a id="assessment-q5"></a>[비용과 자원](T3-systems-inference.md#engineering-q5) | L3 | 저장, 처리, 검색 단가 |
| <a id="assessment-q6"></a>[사람의 승인과 책임](T4-applications-agents.md#engineering-q6) | L3 | curation 검토, 에스컬레이션 |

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

큰 상자는 세부 영역, 작은 상자는 소속 기술이다. 위치와 묶음은 분류를 보여주며 학습 순서를 뜻하지 않는다. 지도를 열어 기술 이름을 누르면 정의와 참고 자료를 읽을 수 있다.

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

[F1의 수학과 모델 원리](../foundations/F1-ai-computational.md), [F2의 소프트웨어 개발과 검증](../foundations/F2-software-engineering.md) 중 실습에 필요한 부분을 보충한다. 직접 구현에 필요한 선수지식은 각 기술의 설명에서, 모듈의 준비 사항은 역할별 과정에서 확인한다.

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

## 관련 학습 과정

| 과정 | 이 트랙과의 연결 |
| --- | --- |
| [Agent Engineer](../pathways/agent-engineer.md)<br>[여섯 모듈의 상세 안내](../pathways/agent-engineer.md) | 다른 트랙과 함께 사용하는 분야 |
| [Model Engineer](../pathways/model-engineer.md) | 다른 트랙과 함께 사용하는 분야 |
| [AI Platform Engineer](../pathways/platform-engineer.md) | 다른 트랙과 함께 사용하는 분야 |
| [Applied AI / AX](../pathways/applied-ai-ax.md) | 다른 트랙과 함께 사용하는 분야 |

</details>

[이 분야의 학습 주제](../topics/README.md#content-area-t1) / [도메인](../../README.md#domains) / [모달리티](../../README.md#modalities) / [다른 트랙 보기](../../README.md#tracks) / [전체 지도](../../README.md)
