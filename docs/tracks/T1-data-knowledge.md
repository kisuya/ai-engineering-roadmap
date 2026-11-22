# T1 Data & Knowledge

문서를 수집하고 버전과 출처를 기록한 뒤, 질문에 맞는 문서를 찾는 검색 인덱스를 만든다. 검색 결과가 빗나가면 원문 수집, 색인, 순위 계산 중 어디에서 필요한 문서가 빠졌는지 살핀다.

[전체 지도](../../README.md) / [세부 영역과 기술](../topics/TECHNOLOGY_CATALOG.md#area-t1) / [Stanford 강의와 Syllabus](#courses)

## 세부 영역

- <a id="study-area-t1-1"></a>[Data Lifecycle & Quality](../topics/TECHNOLOGY_CATALOG.md#area-t1-1): 데이터를 수집하고 품질을 점검하며, 정제와 중복 제거, 합성 데이터 생성을 다룬다.
- <a id="study-area-t1-2"></a>[Storage & Pipelines](../topics/TECHNOLOGY_CATALOG.md#area-t1-2): 데이터의 변환과 저장을 연결하고 저장 구조와 원천 및 변환 이력을 관리한다.
- <a id="study-area-t1-3"></a>[Retrieval & Knowledge](../topics/TECHNOLOGY_CATALOG.md#area-t1-3): 관련 자료의 검색과 순위화, 벡터 검색과 지식 표현, 지식 그래프를 다룬다.

## 학습할 내용

아래 순서는 강의계획에서 확인한 주제를 묶은 학습 목차다. 구현할 때 필요한 선수지식은 [기술별 설명](../topics/TECHNOLOGY_CATALOG.md#area-t1)에서 확인할 수 있다.

1. [데이터 수집과 파이프라인](#study-t1-sources)
2. [데이터 품질과 구성](#study-t1-quality)
3. [Agent를 위한 데이터](#study-t1-agent-data)
4. [검색 인덱스와 순위화](#study-t1-search)
5. [구조 지식과 혼합 데이터](#study-t1-structured)

<a id="study-t1-sources"></a>

<a id="study-content-training-data"></a>

### Step 1. 데이터 수집과 파이프라인

HTML에서 본문을 추출할 때 원본 ID와 출처를 함께 남긴다. 그래야 변환 뒤에도 누락된 문단을 원문에서 다시 찾을 수 있다.

**로드맵 실습** 서로 다른 출처의 HTML 문서 세 건에서 본문을 추출한다. 원본 ID, 출처, 변환한 본문을 한 행에 적고, 본문이 같아진 두 행도 출처로 구분할 수 있는지 확인한다.

**원문에서 읽을 부분** CS336 2026 봄 A4에서 Common Crawl 레코드를 살펴보는 문제와 HTML을 본문으로 바꾸는 문제를 읽는다. [A4 PDF 3~4쪽, look_at_cc와 extract_text](https://github.com/stanford-cs336/assignment4-data/blob/0555bea66369872d912652debf10b115ca0688c8/cs336_assignment4_data.pdf)

- <a id="topic-t1-sources-sources"></a>[훈련 데이터의 출처와 데이터셋 선택](../topics/TECHNOLOGY_CATALOG.md#tech-data-collection)
- <a id="topic-t1-sources-crawl"></a>[Common Crawl에서 훈련용 데이터 만들기](../topics/TECHNOLOGY_CATALOG.md#tech-data-pipelines)
- <a id="topic-t1-sources-curation"></a>[여러 관점에서 지식 수집과 정리하기](../topics/TECHNOLOGY_CATALOG.md#tech-data-curation)
- <a id="topic-t1-sources-provenance"></a>[데이터 출처와 선택 기준 기록하기](../topics/TECHNOLOGY_CATALOG.md#tech-data-lineage)

[HTML 입력 세 건으로 변환하기](../topics/README.md#lab-training-data)

<details>
<summary>관련 강의 일정</summary>

- [CS 336 2026 봄: Lectures 13–14: Sources, datasets, filtering, deduplication, mixing, synthetic data](https://cs336.stanford.edu/)
- [CS 224V 2026 가을: Sep 28: Knowledge Curation (STORM / Co-STORM)](https://web.stanford.edu/class/cs224v/schedule.html)
- [CS 329Z 2026 가을: Nov 2: Data Selection & Quality](https://cs329z.stanford.edu/)

</details>

<a id="study-t1-quality"></a>

### Step 2. 데이터 품질과 구성

품질 필터는 정한 기준에 따라 문서를 남기고, 중복 제거는 반복되는 줄이나 유사한 문서를 찾는다. 필터 순서와 데이터 혼합 비율에 따라 최종 표본이 달라진다.

**로드맵 실습** 앞 단계의 세 문서에 탐색 메뉴만 있는 문서를 추가한다. 본문이 없는 문서와 본문이 중복된 문서를 다른 이유로 표시하고, 제거 전후에 어떤 출처가 얼마나 남았는지 센다.

**원문에서 읽을 부분** CS336 2026 봄 A4에서 품질 규칙, 줄 단위 중복, 문서 단위 근사 중복의 입력과 출력 단위를 비교한다. [A4 PDF 8쪽, 10~11쪽의 gopher_quality_filters, exact_deduplication, minhash_deduplication](https://github.com/stanford-cs336/assignment4-data/blob/0555bea66369872d912652debf10b115ca0688c8/cs336_assignment4_data.pdf)

- <a id="topic-t1-quality-filter"></a>[데이터 필터링과 품질 기준](../topics/TECHNOLOGY_CATALOG.md#tech-data-curation) / [Data Quality](../topics/TECHNOLOGY_CATALOG.md#tech-data-quality)
- <a id="topic-t1-quality-dedup"></a>[문서 중복 제거](../topics/TECHNOLOGY_CATALOG.md#tech-deduplication)
- <a id="topic-t1-quality-mix"></a>[데이터 혼합과 Synthetic Data](../topics/TECHNOLOGY_CATALOG.md#tech-synthetic-data)
- <a id="topic-t1-quality-selection"></a>[정보량에 따른 데이터 선택과 Annotation](../topics/TECHNOLOGY_CATALOG.md#tech-data-quality)

[빈 본문과 중복 문서 판별하기](../topics/README.md#lab-t1-quality)

<details>
<summary>관련 강의 일정</summary>

- [CS 336 2026 봄: Lectures 13–14: Sources, datasets, filtering, deduplication, mixing, synthetic data](https://cs336.stanford.edu/)
- [CS 329Z 2026 가을: Nov 2: Data Selection & Quality](https://cs329z.stanford.edu/)

</details>

<a id="study-t1-agent-data"></a>

### Step 3. Agent를 위한 데이터

실행 기록에는 요청, 에이전트 행동과 결과가 남는다. 사람이 보여준 올바른 행동은 시범 자료로, 실행 뒤 남긴 교정 의견은 피드백으로 쓸 수 있다.

**로드맵 실습** 요청 R1의 첫 시도와 재시도, 요청 R2의 실행을 세 행으로 적는다. 행동과 결과, 사람이 남긴 교정을 다른 열에 기록한다. R1로 동작을 개선한다면 재시도 기록도 같은 집합에 두고 R2를 평가용으로 남긴다. 분리 기준을 한 줄로 쓴다.

**원문에서 읽을 부분** CS329Z 2026 가을 10월 28일 강의에서 과업, 환경, 행동 이력의 차이와 사람이 남긴 시범을 본다. [Lecture 11, PDF 13~16쪽과 23쪽](https://web.stanford.edu/class/cs329z/slides/lecture11.pdf#page=13)

- <a id="topic-t1-agent-data-traces"></a>[Agent Trace, Demonstration과 Feedback](../topics/TECHNOLOGY_CATALOG.md#tech-data-collection)
- <a id="topic-t1-agent-data-purposes"></a>[최적화 데이터와 평가 데이터 구분](../topics/TECHNOLOGY_CATALOG.md#tech-data-curation)
- <a id="topic-t1-agent-data-flywheel"></a>[Human-Agent Interaction과 Data Flywheel](../topics/TECHNOLOGY_CATALOG.md#tech-data-pipelines)
- <a id="topic-t1-agent-data-annotation"></a>[AI-assisted Annotation과 Data Attribution](../topics/TECHNOLOGY_CATALOG.md#tech-data-quality)

[요청별 실행 기록과 평가 분할표 만들기](../topics/README.md#lab-t1-traces)

<details>
<summary>관련 강의 일정</summary>

- [CS 329Z 2026 가을: Oct 28: What Data Do Agents Need?](https://cs329z.stanford.edu/)
- [STATS 357 2026 봄: Lectures 13–14: Prediction-powered inference and AI-assisted annotation](https://tijana-zrnic.github.io/stats357/)
- [STATS 357 2026 봄: Lecture 15: Data attribution](https://tijana-zrnic.github.io/stats357/)

</details>

<a id="study-t1-search"></a>

<a id="study-content-retrieval-ranking"></a>

### Step 4. 검색 인덱스와 순위화

역색인은 단어에서 문서 ID를 찾고, BM25는 찾은 문서에 점수를 매겨 순서를 정한다. 정답 문서가 후보에서 빠졌는지, 후보에는 있지만 순위가 낮았는지를 따로 확인한다.

**로드맵 실습** 정답이 D1과 D2인 질문에서 상위 두 결과가 D3, D1일 때 Precision@2와 Recall@2를 계산한다. D2를 후보에서 제외한 경우와 D2의 순위만 낮춘 경우를 비교한다.

**원문에서 읽을 부분** CS329Z 2026 가을 A1에서 BM25 공식과 역색인의 입출력을 읽고, 다음 문제에서 검색 결과가 이메일 질의로 어떻게 넘어가는지 본다. [A1 PDF 8~10쪽, Problem 3 (bm25)와 Problem 4 (email_qa)](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf)

- <a id="topic-t1-search-chunking"></a>[Chunking, Contextual Retrieval과 RAPTOR](../topics/TECHNOLOGY_CATALOG.md#tech-information-retrieval)
- <a id="topic-t1-search-sparse"></a>[BM25와 Dense Passage Retrieval](../topics/TECHNOLOGY_CATALOG.md#tech-information-retrieval)
- <a id="topic-t1-search-vector"></a>[Vector Search와 HNSW 인덱스](../topics/TECHNOLOGY_CATALOG.md#tech-vector-search)
- <a id="topic-t1-search-ranking"></a>[Hybrid Search, Reranking과 ColBERT](../topics/TECHNOLOGY_CATALOG.md#tech-ranking)
- <a id="topic-t1-search-quality"></a>[검색 Recall과 Precision, 제약조건 검색](../topics/TECHNOLOGY_CATALOG.md#tech-information-retrieval)

[역색인과 검색 지표 검산하기](../topics/README.md#lab-retrieval-ranking)

<details>
<summary>관련 강의 일정</summary>

- [CS 329Z 2026 가을: Sep 30: Retrieval-Augmented Generation (RAG)](https://cs329z.stanford.edu/)
- [CS 224V 2026 가을: Oct 5 and 12: Accountable AI and Constraint Satisfaction Based Retrievers](https://web.stanford.edu/class/cs224v/schedule.html)

</details>

<a id="study-t1-structured"></a>

<a id="study-content-knowledge-graphs"></a>

### Step 5. 구조 지식과 혼합 데이터

개체와 관계를 조회하면 표나 그래프에 기록한 사실을 찾을 수 있다. 이용 조건처럼 문장에만 있는 정보는 원문도 함께 검색해야 한다.

**로드맵 실습** 직원, 팀, 문서를 ID로 연결한다. 먼저 직원이 속한 팀을 찾고, 그 팀의 규정에 적힌 신청 기한까지 답한다. 각 답에 사용한 관계와 원문 ID를 기록한 뒤 규정을 빼고 다시 질의한다.

**원문에서 읽을 부분** CS224V 2026 가을 10월 26일 강의에서 그래프와 표를 비교하고, 11월 2일 강의의 식당 예시에서 표의 속성과 후기 본문이 각각 어느 조건에 답하는지 본다. [그래프와 표, PDF 2~5쪽](https://web.stanford.edu/class/cs224v/lectures_2026/l-agentic.pdf#page=2), [혼합 데이터 질의, PDF 2~4쪽](https://web.stanford.edu/class/cs224v/lectures_2026/l-new-suql.pdf#page=2)

- <a id="topic-t1-structured-graphs"></a>[Knowledge Base와 Graph Query](../topics/TECHNOLOGY_CATALOG.md#tech-knowledge-graphs)
- <a id="topic-t1-structured-semantics"></a>[Semantic Parsing과 ReAct 기반 검색](../topics/TECHNOLOGY_CATALOG.md#tech-knowledge-representation)
- <a id="topic-t1-structured-constraints"></a>[SMT와 제약조건을 만족하는 검색](../topics/TECHNOLOGY_CATALOG.md#tech-knowledge-representation)
- <a id="topic-t1-structured-hybrid"></a>[자연어 검색과 SQL을 결합하는 SUQL](../topics/TECHNOLOGY_CATALOG.md#tech-knowledge-representation)
- <a id="topic-t1-structured-schema"></a>[자동 Schema 구성과 데이터 정합](../topics/TECHNOLOGY_CATALOG.md#tech-knowledge-representation)

[두 질의의 근거 경로 확인하기](../topics/README.md#lab-knowledge-graphs)

<details>
<summary>관련 강의 일정</summary>

- [CS 224V 2026 가을: Oct 26: ReAct Agents for Querying Knowledge Bases and Graphs](https://web.stanford.edu/class/cs224v/schedule.html)
- [CS 224V 2026 가을: Oct 5 and 12: Accountable AI and Constraint Satisfaction Based Retrievers](https://web.stanford.edu/class/cs224v/schedule.html)
- [CS 224V 2026 가을: Nov 2: Querying Hybrid Data (SUQL)](https://web.stanford.edu/class/cs224v/schedule.html)
- [CS 224V 2026 가을: Nov 11: Long-Context Long-Horizon Deep Researcher (SLIDERS)](https://web.stanford.edu/class/cs224v/schedule.html)

</details>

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
