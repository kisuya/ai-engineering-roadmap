# T1 Data & Knowledge

문서를 수집하고 버전과 출처를 기록한 뒤, 질문에 맞는 문서를 찾는 검색 인덱스를 만든다. 검색 결과가 빗나가면 수집, 색인, 순위 계산 중 어디에서 문서가 빠졌는지 살핀다. 표나 그래프로 표현한 자료에서는 개체 사이의 관계를 따라 답을 찾는다.

<a id="학습-목표"></a>

<a id="area-t1"></a>

## 세부 영역

- <a id="study-area-t1-1"></a>[T1.1 Data Lifecycle & Quality](T1-data-knowledge/T1.1-data-lifecycle-quality.md): 데이터를 수집하고 품질을 점검하며, 정제와 중복 제거, 합성 데이터 생성을 다룬다.
- <a id="study-area-t1-2"></a>[T1.2 Storage & Pipelines](T1-data-knowledge/T1.2-storage-pipelines.md): 데이터의 변환과 저장을 연결하고 저장 구조와 원천 및 변환 이력을 관리한다.
- <a id="study-area-t1-3"></a>[T1.3 Information Retrieval](T1-data-knowledge/T1.3-retrieval-knowledge.md) 질문과 관련된 문서를 색인하고 후보의 순위를 매긴다.
- <a id="study-area-t1-4"></a>[T1.4 Knowledge Representation & Querying](T1-data-knowledge/T1.4-knowledge-representation-querying.md) 표와 그래프로 관계를 표현하고, 구조화된 조건과 원문의 서술을 함께 질의한다.

<a id="technology-map"></a>
<a id="세부-기술-지도"></a>

<details>
<summary>세부 기술 지도</summary>

![T1의 세부 영역과 소속 기술](../resources/maps/technology-map-t1.svg)

<a id="prerequisites"></a>

상자는 같은 세부 영역에 속한 기술을 묶는다. 각 영역에서 기술별 선수지식을 확인할 수 있다.

</details>

## 학습할 내용

<a id="study-t1-sources"></a>

<a id="study-content-training-data"></a>

<a id="step-1-데이터-수집과-파이프라인"></a>

### 데이터 수집과 파이프라인

HTML에서 본문을 추출할 때 원본 ID와 출처를 함께 남긴다. 그래야 변환 뒤에도 누락된 문단을 원문에서 다시 찾을 수 있다.

**로드맵 실습** 서로 다른 출처의 HTML 문서 세 건에서 본문을 추출한다. 원본 ID, 출처, 변환한 본문을 한 행에 적고, 본문이 같아진 두 행도 출처로 구분할 수 있는지 확인한다.

**원문에서 읽을 부분** CS336 2026 봄 A4에서 Common Crawl 레코드를 살펴보는 문제와 HTML을 본문으로 바꾸는 문제를 읽는다. [A4 PDF 3~4쪽, look_at_cc와 extract_text](https://github.com/stanford-cs336/assignment4-data/blob/0555bea66369872d912652debf10b115ca0688c8/cs336_assignment4_data.pdf)

- <a id="topic-t1-sources-sources"></a>[훈련 데이터의 출처와 데이터셋 선택](T1-data-knowledge/T1.1-data-lifecycle-quality.md#tech-data-collection)
- <a id="topic-t1-sources-crawl"></a>[Common Crawl에서 훈련용 데이터 만들기](T1-data-knowledge/T1.2-storage-pipelines.md#tech-data-pipelines)
- <a id="topic-t1-sources-curation"></a>[여러 관점에서 지식 수집과 정리하기](T1-data-knowledge/T1.1-data-lifecycle-quality.md#tech-data-curation)
- <a id="topic-t1-sources-provenance"></a>[데이터 출처와 선택 기준 기록하기](T1-data-knowledge/T1.2-storage-pipelines.md#tech-data-lineage)

[HTML 입력 세 건으로 변환하기](T1-data-knowledge/T1.1-data-lifecycle-quality.md#lab-training-data)

<details>
<summary>관련 강의 일정</summary>

- [CS 336 2026 봄: Lectures 13–14: Sources, datasets, filtering, deduplication, mixing, synthetic data](https://cs336.stanford.edu/)
- [CS 224V 2026 가을: Sep 28: Knowledge Curation (STORM / Co-STORM)](https://web.stanford.edu/class/cs224v/schedule.html)
- [CS 329Z 2026 가을: Nov 2: Data Selection & Quality](https://cs329z.stanford.edu/)

</details>

<a id="study-t1-quality"></a>

<a id="step-2-데이터-품질과-구성"></a>

### 데이터 품질과 구성

품질 필터는 정한 기준에 따라 문서를 남기고, 중복 제거는 반복되는 줄이나 유사한 문서를 찾는다. 필터 순서와 데이터 혼합 비율에 따라 최종 표본이 달라진다.

**로드맵 실습** 앞 단계의 세 문서에 탐색 메뉴만 있는 문서를 추가한다. 본문이 없는 문서와 본문이 중복된 문서를 다른 이유로 표시하고, 제거 전후에 어떤 출처가 얼마나 남았는지 센다.

**원문에서 읽을 부분** CS336 2026 봄 A4에서 품질 규칙, 줄 단위 중복, 문서 단위 근사 중복의 입력과 출력 단위를 비교한다. [A4 PDF 8쪽, 10~11쪽의 gopher_quality_filters, exact_deduplication, minhash_deduplication](https://github.com/stanford-cs336/assignment4-data/blob/0555bea66369872d912652debf10b115ca0688c8/cs336_assignment4_data.pdf)

- <a id="topic-t1-quality-filter"></a>[데이터 필터링과 품질 기준](T1-data-knowledge/T1.1-data-lifecycle-quality.md#tech-data-curation) / [Data Quality](T1-data-knowledge/T1.1-data-lifecycle-quality.md#tech-data-quality)
- <a id="topic-t1-quality-dedup"></a>[문서 중복 제거](T1-data-knowledge/T1.1-data-lifecycle-quality.md#tech-deduplication)
- <a id="topic-t1-quality-mix"></a>[출처별 혼합 비율 계산](T1-data-knowledge/T1.1-data-lifecycle-quality.md#corpus-composition), [합성 데이터의 생성과 품질 검사](T1-data-knowledge/T1.1-data-lifecycle-quality.md#tech-synthetic-data)
- <a id="topic-t1-quality-selection"></a>[정보량에 따른 데이터 선택과 Annotation](T1-data-knowledge/T1.1-data-lifecycle-quality.md#tech-data-quality)

[빈 본문과 중복 문서 판별하기](T1-data-knowledge/T1.1-data-lifecycle-quality.md#lab-t1-quality)

<details>
<summary>관련 강의 일정</summary>

- [CS 336 2026 봄: Lectures 13–14: Sources, datasets, filtering, deduplication, mixing, synthetic data](https://cs336.stanford.edu/)
- [CS 329Z 2026 가을: Nov 2: Data Selection & Quality](https://cs329z.stanford.edu/)

</details>

<a id="study-t1-agent-data"></a>

<a id="step-3-agent를-위한-데이터"></a>

### Agent를 위한 데이터

실행 기록에는 요청, 에이전트 행동과 결과가 남는다. 사람이 보여준 올바른 행동은 시범 자료로, 실행 뒤 남긴 교정 의견은 피드백으로 쓸 수 있다.

**로드맵 실습** 요청 R1의 첫 시도와 재시도, 요청 R2의 실행을 세 행으로 적는다. 행동과 결과, 사람이 남긴 교정을 다른 열에 기록한다. R1로 동작을 개선한다면 재시도 기록도 같은 집합에 두고 R2를 평가용으로 남긴다. 분리 기준을 한 줄로 쓴다.

**원문에서 읽을 부분** CS329Z 2026 가을 10월 28일 강의에서 과업, 환경, 행동 이력의 차이와 사람이 남긴 시범을 본다. [Lecture 11, PDF 13~16쪽과 23쪽](https://web.stanford.edu/class/cs329z/slides/lecture11.pdf#page=13)

- <a id="topic-t1-agent-data-traces"></a>[Agent Trace, Demonstration과 Feedback](T1-data-knowledge/T1.1-data-lifecycle-quality.md#tech-data-collection)
- <a id="topic-t1-agent-data-purposes"></a>[최적화 데이터와 평가 데이터 구분](T1-data-knowledge/T1.1-data-lifecycle-quality.md#tech-data-curation)
- <a id="topic-t1-agent-data-flywheel"></a>[Human-Agent Interaction과 Data Flywheel](T1-data-knowledge/T1.2-storage-pipelines.md#tech-data-pipelines)
- <a id="topic-t1-agent-data-annotation"></a>[AI-assisted Annotation과 Data Attribution](T1-data-knowledge/T1.1-data-lifecycle-quality.md#tech-data-quality)

[요청별 실행 기록과 평가 분할표 만들기](T1-data-knowledge/T1.1-data-lifecycle-quality.md#lab-t1-traces)

<details>
<summary>관련 강의 일정</summary>

- [CS 329Z 2026 가을: Oct 28: What Data Do Agents Need?](https://cs329z.stanford.edu/)
- [STATS 357 2026 봄: Lectures 13–14: Prediction-powered inference and AI-assisted annotation](https://tijana-zrnic.github.io/stats357/)
- [STATS 357 2026 봄: Lecture 15: Data attribution](https://tijana-zrnic.github.io/stats357/)

</details>

<a id="study-t1-search"></a>

<a id="study-content-retrieval-ranking"></a>

<a id="step-4-검색-인덱스와-순위화"></a>

### 검색 인덱스와 순위화

역색인은 단어에서 문서 ID를 찾고, BM25는 찾은 문서에 점수를 매겨 순서를 정한다. 정답 문서가 후보에서 빠졌는지, 후보에는 있지만 순위가 낮았는지를 따로 확인한다.

**로드맵 실습** 정답이 D1과 D2인 질문에서 상위 두 결과가 D3, D1일 때 Precision@2와 Recall@2를 계산한다. D2를 후보에서 제외한 경우와 D2의 순위만 낮춘 경우를 비교한다.

**원문에서 읽을 부분** CS329Z 2026 가을 A1에서 BM25 공식과 역색인의 입출력을 읽고, 다음 문제에서 검색 결과가 이메일 질의로 어떻게 넘어가는지 본다. [A1 PDF 8~10쪽, Problem 3 (bm25)와 Problem 4 (email_qa)](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf)

- <a id="topic-t1-search-chunking"></a>[Chunking, Contextual Retrieval과 RAPTOR](T1-data-knowledge/T1.3-retrieval-knowledge.md#tech-information-retrieval)
- <a id="topic-t1-search-sparse"></a>[BM25와 Dense Passage Retrieval](T1-data-knowledge/T1.3-retrieval-knowledge.md#tech-information-retrieval)
- <a id="topic-t1-search-vector"></a>[Vector Search와 HNSW 인덱스](T1-data-knowledge/T1.3-retrieval-knowledge.md#tech-vector-search)
- <a id="topic-t1-search-ranking"></a>[Hybrid Search, Reranking과 ColBERT](T1-data-knowledge/T1.3-retrieval-knowledge.md#tech-ranking)
- <a id="topic-t1-search-quality"></a>[검색 Recall과 Precision, 제약조건 검색](T1-data-knowledge/T1.3-retrieval-knowledge.md#tech-information-retrieval)

[역색인과 검색 지표 검산하기](T1-data-knowledge/T1.3-retrieval-knowledge.md#lab-retrieval-ranking)

<details>
<summary>관련 강의 일정</summary>

- [CS 329Z 2026 가을: Sep 30: Retrieval-Augmented Generation (RAG)](https://cs329z.stanford.edu/)
- [CS 224V 2026 가을: Oct 5 and 12: Accountable AI and Constraint Satisfaction Based Retrievers](https://web.stanford.edu/class/cs224v/schedule.html)

</details>

<a id="study-t1-structured"></a>

<a id="study-content-knowledge-graphs"></a>

<a id="step-5-구조-지식과-혼합-데이터"></a>

### 구조 지식과 혼합 데이터

개체와 관계를 조회하면 표나 그래프에 기록한 사실을 찾을 수 있다. [공정 그래프 실습](../applications/modalities/graph.md)에서는 부품이 어느 장비에 장착됐는지 찾은 뒤 그 장비가 쓰이는 공정을 확인한다. 이용 조건처럼 문장에만 있는 정보는 원문도 함께 검색해야 한다.

**로드맵 실습** 직원, 팀, 문서를 ID로 연결한다. 먼저 직원이 속한 팀을 찾고, 그 팀의 규정에 적힌 신청 기한까지 답한다. 각 답에 사용한 관계와 원문 ID를 기록한 뒤 규정을 빼고 다시 질의한다.

**원문에서 읽을 부분** CS224V 2026 가을 10월 26일 강의에서 그래프와 표를 비교하고, 11월 2일 강의의 식당 예시에서 표의 속성과 후기 본문이 각각 어느 조건에 답하는지 본다. [그래프와 표, PDF 2~5쪽](https://web.stanford.edu/class/cs224v/lectures_2026/l-agentic.pdf#page=2), [혼합 데이터 질의, PDF 2~4쪽](https://web.stanford.edu/class/cs224v/lectures_2026/l-new-suql.pdf#page=2)

- <a id="topic-t1-structured-graphs"></a>[Knowledge Base와 Graph Query](T1-data-knowledge/T1.4-knowledge-representation-querying.md#tech-knowledge-graphs)
- <a id="topic-t1-structured-semantics"></a>[Semantic Parsing과 ReAct 기반 검색](T1-data-knowledge/T1.4-knowledge-representation-querying.md#tech-knowledge-representation)
- <a id="topic-t1-structured-constraints"></a>[SMT와 제약조건을 만족하는 검색](T1-data-knowledge/T1.4-knowledge-representation-querying.md#tech-knowledge-representation)
- <a id="topic-t1-structured-hybrid"></a>[자연어 검색과 SQL을 결합하는 SUQL](T1-data-knowledge/T1.4-knowledge-representation-querying.md#tech-knowledge-representation)
- <a id="topic-t1-structured-schema"></a>[자동 Schema 구성과 데이터 정합](T1-data-knowledge/T1.4-knowledge-representation-querying.md#tech-knowledge-representation)

[두 질의의 근거 경로 확인하기](T1-data-knowledge/T1.4-knowledge-representation-querying.md#lab-knowledge-graphs)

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

- [Data Lineage & Provenance](T1-data-knowledge/T1.2-storage-pipelines.md#tech-data-lineage): 원천부터 변환을 거쳐 사용까지 데이터 이력을 추적한다.

**함께 볼 내용**: [T5 Evaluation & Trust](T5-evaluation-trust.md#engineering-q4), [T4 Applications & Agents](T4-applications-agents.md#engineering-q4)

<a id="project-assessment"></a>

## 프로젝트 평가 기준

| 확인할 항목 | 프로젝트에서 확인할 결과물 |
| --- | --- |
| <a id="assessment-q1"></a>[품질과 회귀 검사](T5-evaluation-trust.md#quality-assurance) | 품질, 검색 relevance 검사 |
| <a id="assessment-q2"></a>[보안과 권한](T5-evaluation-trust.md#engineering-q2) | 저장, 검색 접근 정책 |
| <a id="assessment-q3"></a>[관측과 복구](T3-systems-inference.md#engineering-q3) | pipeline freshness, 재처리 |
| <a id="assessment-q4"></a>[데이터의 출처와 관리](#engineering-q4) | lineage, 보존과 삭제, 동의 |
| <a id="assessment-q5"></a>[비용과 자원](T3-systems-inference.md#engineering-q5) | 저장, 처리, 검색 단가 |
| <a id="assessment-q6"></a>[사람의 승인과 책임](T4-applications-agents.md#engineering-q6) | curation 검토, 에스컬레이션 |

<a id="courses"></a>

## Stanford 강의와 Syllabus

| 강의 안내 | 학기 | 원문 |
| --- | --- | --- |
| <a id="cs-336-language-modeling-from-scratch"></a>[CS 336: Language Modeling from Scratch](../resources/courses/README.md#offering-stanford-cs336-2026-spring) | 2026 봄 | [강의계획](https://cs336.stanford.edu/) |
| <a id="cs-329z-engineering-ai-agents"></a>[CS 329Z: Engineering AI Agents](../resources/courses/README.md#offering-stanford-cs329z-2026-autumn) | 2026 가을 | [강의계획](https://cs329z.stanford.edu/) |
| <a id="cs-224v-agentic-ai"></a>[CS 224V: Agentic AI](../resources/courses/README.md#offering-stanford-cs224v-2026-autumn) | 2026 가을 | [강의계획](https://web.stanford.edu/class/cs224v/schedule.html) |

<a id="study-flow"></a>

## 학습 흐름

| 권장 순서 | 연습할 내용 | 설명과 실습 |
| --- | --- | --- |
| <a id="step-1"></a><a id="1-데이터-수집과-품질"></a>1. 데이터 수집과 품질 | 수집과 정제 기준을 정하고 품질을 검사한다. | [훈련 데이터의 수집과 파이프라인](T1-data-knowledge/T1.1-data-lifecycle-quality.md#content-training-data) |
| <a id="step-2"></a><a id="2-저장과-pipeline"></a>2. 저장과 pipeline | 변환과 저장을 재현하고 원천부터 사용까지 추적한다. | [훈련 데이터의 수집과 파이프라인](T1-data-knowledge/T1.1-data-lifecycle-quality.md#content-training-data) |
| <a id="step-3"></a><a id="3-검색과-ranking"></a>3. 검색과 ranking | 검색 후보와 순위를 구현하고 관련성을 비교한다. | [검색 인덱스와 순위화](T1-data-knowledge/T1.3-retrieval-knowledge.md#content-retrieval-ranking) |
| <a id="step-4"></a><a id="4-지식-구조와-활용"></a>4. 지식 구조와 활용 | 문서와 구조화 지식을 질의 가능한 형태로 연결한다. | [구조 지식과 지식 그래프](T1-data-knowledge/T1.4-knowledge-representation-querying.md#content-knowledge-graphs), [검색 근거와 RAG 응답](T4-applications-agents/T4.2-knowledge-applications.md#content-rag) |

<a id="필요한-기초"></a>

기초를 보충하려면 [F1의 수학과 모델 원리](../foundations/F1-ai-computational.md)와 [F2의 소프트웨어 개발과 검증](../foundations/F2-software-engineering.md)에서 필요한 주제를 골라 보세요.

<a id="통합-프로젝트"></a>
<a id="관련-학습-과정"></a>

**통합 프로젝트** 품질 검사와 검색 평가를 갖춘 지식 pipeline

CS329Z에서는 [HW1에서 이메일 검색기](../resources/courses/CS329Z-2026-autumn.md#hw1)를 만들고, CS336에서는 [A4에서 사전훈련 데이터](../resources/courses/CS336-2026-spring.md#a4)를 정제한다.

<details>
<summary>다른 분야에서 함께 쓰는 기술</summary>

| 기술 | 소속 분야 |
| --- | --- |
| [Retrieval-Augmented Generation](T4-applications-agents/T4.2-knowledge-applications.md#tech-rag) | [T4.2 Knowledge Applications](T4-applications-agents/T4.2-knowledge-applications.md#area-t4-2) |
| [Agent Memory](T4-applications-agents/T4.5-agent-state-memory.md#tech-agent-memory) | [T4.5 Agent State & Memory](T4-applications-agents/T4.5-agent-state-memory.md#area-t4-5) |

</details>
