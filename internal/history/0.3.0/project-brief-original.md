# AI Engineering Roadmap
### AI Technology & Engineering Competency Mapping and Education Roadmap Design

## 1. 프로젝트 개요

### 프로젝트명
**AI Engineering Roadmap**

### 핵심 목표
AI 기술과 엔지니어링 역량을 체계적으로 구조화하고, 세계 주요 대학의 교육과정을 기술 역량에 매핑하여 전문적인 AI 교육과정을 설계할 수 있는 기반을 구축한다.

첫 번째 조사 대상은 **Stanford University의 AI 관련 전체 강의**이다.

Stanford 강의를 단순히 수집하거나 재구성하는 것이 아니라, 강의들을 분석해 AI 기술 체계를 구축하고 교육과정의 커버리지, 중복, 공백, 선수관계를 파악하는 것이 목적이다.

궁극적으로 다음을 가능하게 한다.

1. AI 기술과 엔지니어링 역량의 전체 구조 파악
2. 기술 간 선행 지식과 의존관계 파악
3. 각 대학 강의가 어떤 기술을 어느 수준까지 가르치는지 분석
4. 기존 교육과정의 커버리지 및 공백 분석
5. 직무·난이도·목표에 따른 학습 경로 설계
6. 교육과정의 신규 설계 및 기존 교육과정 개선
7. 기술 발전과 신규 강의에 따른 지속적 업데이트

최종적으로는 **AI 기술 역량 지도를 기반으로 교육과정을 설계하는 시스템**을 만드는 것이 목표다.

---

## 2. 프로젝트 핵심 개념

프로젝트는 네 가지 주요 개념으로 구성한다.

### 2.1 Technology Map
AI 기술의 체계적인 분류와 관계를 표현한다.

- 기술 분류 체계
- 상위·하위 기술
- 기술적 의존관계
- 관련 기술
- 기술의 발전 및 변화

### 2.2 AI Competency Map
기술을 이해하고 활용하기 위해 필요한 역량을 정의한다.

- 역량 정의
- 선수지식
- 숙련 수준
- 구현·평가·최적화 능력
- 직무별 요구 역량

### 2.3 Course Map
대학 강의를 기술 및 역량에 매핑한다.

- 강의별 교육 영역
- 세부 기술 커버리지
- 교육 깊이
- 실제 강의·과제·프로젝트 근거
- 강의 간 유사성 및 차이
- 개설 이력과 최신성

### 2.4 Education Roadmap Builder
기술 지도와 강의 매핑을 바탕으로 교육과정을 설계한다.

- 직무별 학습 경로
- 수준별 교육과정
- 교육시간과 난이도
- 선수과목 및 권장 학습 순서
- 실습·프로젝트 설계
- 역량 평가 기준
- 교육과정의 공백·중복 분석

이 네 개념은 독립적으로 관리하되 상호 연결되어야 한다.

---

# 3. AI 기술 역량 지도 기본 구조

현재 합의한 구조는 다음과 같다.

**2개 Foundation + 6개 Specialization Tracks + Cross-Cutting Requirements + Domain Specialization**

이 구조는 최초 설계를 위한 기준이며, 조사 결과 구조적 문제가 발견되면 근거를 제시하고 개선할 수 있다.

단, 강의를 쉽게 배치하기 위해 트랙을 무분별하게 늘려서는 안 된다.

## 3.1 Foundation

두 가지 기반 역량을 동등한 수준으로 구성한다.

### F1. AI & Computational Foundations

AI 기술을 이해하는 데 필요한 수학적·컴퓨터과학적 기반이다.

주요 기술 영역:

- Mathematics
- Linear Algebra
- Probability & Statistics
- Optimization
- Algorithms & Data Structures
- Artificial Intelligence
- Machine Learning
- Deep Learning
- Neural Networks
- LLM Fundamentals

주요 참고 강의 후보:
CS161, CS205L, CS221, CS229, CS230, CS228, CME295

### F2. Modern Software Engineering

AI 시대에 소프트웨어를 설계하고 개발하며 검증하는 능력이다.

**모든 AI 엔지니어가 갖춰야 할 핵심 기반 역량으로 취급한다.**

단순한 프로그래밍이나 Vibe Coding 교육이 아니다.

하위 영역:

- F2.1 Programming & Software Fundamentals
- F2.2 Software Architecture & Design
- F2.3 Requirements Engineering & Specification
- F2.4 AI-Native Development
- F2.5 Agent-Assisted Coding
- F2.6 Testing & Verification
- F2.7 Code Review & Quality Engineering
- F2.8 DevOps, CI/CD & Delivery
- F2.9 Software Factory & Engineering Loops

주요 참고 강의 후보:
CS106A, CS106B, CS190, CS295, CS146S, CS193V

특히 Stanford CS146S(The Modern Software Developer)를 주요 참고 대상으로 한다.

중요한 구분:

- F2는 Coding Agent를 **활용하여** 소프트웨어를 개발하는 역량이다.
- T4는 Coding Agent를 포함한 AI Agent 시스템을 **직접 설계하고 구현하는** 역량이다.

이 둘을 혼동하지 않는다.

F2는 선수지식이면서 전문 트랙의 실습 전반에 적용되는 지속적인 엔지니어링 방법론이다.

---

# 4. Six Specialization Tracks

## T1. Data & Knowledge

핵심 질문:
**AI에 필요한 데이터와 지식을 어떻게 구축하고 관리하는가?**

주요 기술:

- Data Engineering
- Data Collection & Processing
- Data Quality
- Data Curation & Deduplication
- Synthetic Data
- Data Pipelines
- Data Storage
- Information Retrieval
- Search & Ranking
- Vector Search
- Knowledge Representation
- Knowledge Graph
- Data Lineage

강의 후보:
CS145, CS245, CS246, CS276, CS525

T2에는 학습 데이터를 제공하고, T4에는 Retrieval·Knowledge 시스템을 제공한다.

## T2. Model & Learning

핵심 질문:
**AI 모델을 어떻게 설계하고 학습시키며 개선하는가?**

주요 기술:

- Neural Network Architectures
- Transformers & Attention
- Tokenization
- Embeddings
- Pretraining
- Training Optimization
- Scaling Laws
- Fine-tuning
- SFT / PEFT / LoRA
- RLHF / DPO
- Reinforcement Learning
- Generative Models
- Diffusion / Flow Matching
- Vision Models
- Speech Models
- Graph Neural Networks
- Model Alignment
- Model Adaptation

강의 후보:
CS224N, CS336, CME295, CME296, CS231N, CS236, CS234, CS224R, CS224W, CS224S, CS329H

언어·비전·음성 등 모달리티별 모델 기술은 하위 분류로 관리한다.

## T3. AI Systems & Inference

핵심 질문:
**AI 모델과 인프라를 어떻게 안정적이고 효율적으로 실행하는가?**

주요 기술:

- GPU Computing
- Parallel Computing
- Distributed Training Systems
- Distributed Inference
- Model Serving
- KV Cache
- Prefill / Decode
- Quantization
- Speculative Decoding
- GPU Kernels
- Triton
- AI Compilers
- Model Compression
- GPU Cluster Infrastructure
- Throughput / Latency Optimization
- Capacity Management
- Distributed Systems

강의 후보:
CS149, CS349E, CS349D, CS349F, EE269, MS&E319, CS244B

Training Infrastructure와 Inference Infrastructure를 세부 영역에서 구분한다.

## T4. Applications & Agents

핵심 질문:
**AI 모델을 활용해 실제 작업을 수행하는 애플리케이션과 에이전트를 어떻게 구현하는가?**

주요 기술:

- LLM API Integration
- Prompt & Context Engineering
- Structured Output
- RAG / Agentic RAG
- Tool Use
- MCP
- Agent Harness
- Agent Runtime
- Workflow Orchestration
- Agent State
- Agent Memory
- Multi-Agent Systems
- Planning & Reasoning
- Long-Horizon Tasks
- Coding Agents
- Computer-Use Agents
- Self-Improving Agents
- Agent Optimization
- Human-in-the-loop

강의 후보:
CS329Z, CS224V, CS329A, CS224G, CS329M, CS146S, CS88, MS&E103, EE292M

내부적으로 다음 네 계층을 구분한다.

1. AI Application Engineering
2. Knowledge Applications
3. Agent Systems
4. Advanced & Self-Improving Agents

단순한 LLM Application과 Autonomous Agent를 같은 개념으로 취급하지 않는다.

## T5. Evaluation & Trust

핵심 질문:
**AI 시스템의 성능과 신뢰성을 어떻게 측정하고 검증하는가?**

주요 기술:

- Evaluation Methodology
- Benchmark Design
- Measurement Validity
- Statistical Reliability
- Model Evaluation
- Agent Evaluation
- LLM-as-Judge
- Human Evaluation
- Error Analysis
- Distribution Shift
- Robustness
- Interpretability
- Alignment & Safety
- Security Evaluation
- Privacy
- Fairness
- Red Teaming
- Continuous Evaluation

강의 후보:
CS321M, STATS357, CS329T, CS329H, CS221M, CS155, CS350S, CS256, CS338, CS152

T5는 전문적인 평가·신뢰성 기술을 연구하고 구현하는 트랙이다.

모든 트랙에 적용되는 공통 품질 요구사항(Q 영역)과 역할이 다르다.

## T6. AI Product & Transformation

핵심 질문:
**어떤 문제를 AI로 해결하고, 어떻게 실제 제품과 조직의 성과로 연결하는가?**

주요 영역:

- AI Opportunity Discovery
- Problem Definition
- User Research
- AI Product Design
- AI Product Engineering
- Prototyping
- AI-Native Product Development
- Human-AI Interaction
- Workflow Redesign
- Business Process Transformation
- AI Adoption
- Change Management
- AI Economics
- Product Evaluation
- ROI & Business Impact
- AI-Native Organizations

강의 후보:
MS&E203, MS&E219, MS&E103, MS&E184, MS&E275, CS177, CS139, CS329X

T6는 AI 기술의 활용과 비즈니스·조직 성과를 연결한다.

---

# 5. Cross-Cutting Engineering Requirements

모든 전문 트랙에 적용되는 공통 역량이다.

### Q1. Evaluation & Reliability
성능, 품질, 테스트, 회귀 검증, 평가 데이터, 품질 게이트

### Q2. Security & Identity
인증·인가, SSO, OAuth/OIDC, OBO, RBAC/ABAC, Agent Identity, Tool Permission, Prompt Injection 방어

### Q3. Observability & Operations
Tracing, Logging, Monitoring, SLO, 장애 대응, Retry, 복구, 버전 관리

### Q4. Data Governance
개인정보, Data Lineage, 접근 정책, 보존·삭제 정책, 감사, Memory Lifecycle

### Q5. AI Economics
Token Cost, GPU Cost, Unit Economics, Model Routing, 비용 최적화, ROI

### Q6. Human-AI Operations
Human Approval, Escalation, 책임 분담, 업무 프로세스 변경, 조직 운영

각 요구사항은 모든 트랙에 적용하지만 실제 교육 깊이는 트랙별로 다르게 설정한다.

예를 들어 T4의 보안은 Tool Permission, Agent Identity 등이 중요하고 T2에서는 학습 데이터 및 모델 자산 보호가 중요하다.

**Stanford 강의가 관련 내용을 일부 가르치는 경우에도 기업 실무 수준까지 충분히 커버한다고 가정하지 않는다.**

실제 강의 커버리지와 추가 보강이 필요한 역량을 별도로 기록한다.

---

# 6. Domain & Modality Specialization

트랙과 독립된 분류 축으로 관리한다.

### Modality
- Language / NLP
- Vision / Image
- Video
- Speech / Audio
- Multimodal
- Graph / Knowledge
- Spatial / Embodied

### Application Domain
- Software Engineering
- Enterprise AI / AX
- Healthcare
- Scientific Research
- Robotics
- Education
- Finance
- Legal
- Manufacturing
- 기타 산업

하나의 강의는 여러 모달리티와 도메인에 속할 수 있다.

예:

- CME296: T2 + Image/Video
- CS329Z: T4 + Enterprise/Software
- CS349E: T3 + LLM Serving
- MS&E203: T6 + AI Products
- Robotics 관련 강의: T2/T4와 별개로 Control·Dynamics 등 도메인 고유 선수지식이 필요

로보틱스, 의료처럼 자체적인 지식 체계가 있는 영역은 별도 선수관계를 표현한다.

---

# 7. 기술 의존관계 설계

기술 간 관계를 단순한 상하위 트리만으로 표현하지 않는다.

다음 관계를 구분한다.

1. **is_a / part_of**: 기술의 분류·구성 관계
2. **requires**: 필수 선수지식
3. **recommended_before**: 권장 학습 순서
4. **related_to**: 관련 기술
5. **enables**: 다른 기술 구현에 기여하는 관계
6. **applies_to**: 다른 영역에 기술이 적용되는 관계
7. **improves**: 평가·피드백을 통한 개선 관계

기술적 의존관계와 교육적 선수과목 관계는 동일하지 않다.

예를 들어:

- LLM 사전학습은 Transformer, Optimization, Data Pipeline 지식에 의존한다.
- API 기반 Agent 개발에 LLM 사전학습 구현 능력은 필수가 아니다.
- Agent Memory는 상태관리·저장·검색·평가와 연결된다.
- Evaluation은 개발 마지막 단계가 아니라 모든 과정에 적용된다.
- 실행 결과는 데이터·모델·에이전트·제품 개선으로 돌아오는 피드백 루프를 형성한다.

순환적인 피드백 관계를 기술 학습의 필수 선후수 관계와 혼동하지 않는다.

---

# 8. Stanford 강의 전수조사

Stanford 관련 강의를 최대한 폭넓게 조사한다.

조사 대상 학과:

- Computer Science (CS)
- Computational and Mathematical Engineering (CME)
- Electrical Engineering (EE)
- Statistics (STATS)
- Management Science & Engineering (MS&E)
- Biomedical Data Science (BMDS)
- Mechanical Engineering (ME)
- Aeronautics & Astronautics (AA)
- Stanford Law, Medicine 등 AI 관련 학과

### 조사 원칙

공식 출처를 최우선으로 한다.

1. Stanford Bulletin / ExploreCourses
2. Stanford 공식 Course Website
3. Syllabus
4. Lecture Schedule
5. Lecture Slides / Videos
6. Assignments / Projects
7. 공식 교수·연구실 자료

수집한 각 강의에서 다음을 확인한다.

- Course Code
- 공식 강의명
- 개설 학과
- 교수자
- 학점
- 개설 학기
- 최신 개설 여부
- 과거 개설 이력
- 선수과목
- 학습 목표
- 주차별 강의 주제
- 과제 및 프로젝트
- 공개 자료 URL

강의를 운영 상태에 따라 구분한다.

- 현재 개설
- 향후 개설 예정
- 최근 반복 개설
- 비정기 개설
- 과거 개설
- 개설 정보 미확인

교차 개설(Cross-listing)은 중복 계산하지 않되, 모든 강의 코드를 보존한다.

**중요: 이전 대화에서 나열된 Stanford 강의들은 검증 완료된 마스터 데이터가 아니라 조사 후보군이다.**

강의 번호, 명칭, 개설 상태, 교차 개설 여부와 커버리지는 반드시 공식 출처로 재확인한다.

확인되지 않은 내용은 추정으로 표기하거나 미확인 상태로 남긴다.

---

# 9. 강의별 기술 커버리지 매핑

Course와 Technology는 다대다 관계다.

한 강의가 여러 기술을 가르칠 수 있으며, 한 기술을 여러 강의가 서로 다른 수준으로 가르칠 수 있다.

### 교육 깊이

- L1. Awareness: 기술 소개 및 개념 이해
- L2. Understanding: 원리·알고리즘·아키텍처 설명
- L3. Implementation: 직접 구현·실습·프로젝트
- L4. Research / Optimization: 독립적인 연구, 개선, 성능 최적화

레벨은 강의계획서의 키워드 등장 여부만으로 결정하지 않는다.

예:

- Lecture에서 소개됨 → L1 또는 L2
- 과제에서 직접 구현 → L3
- 독립적인 개선과 실증적 성능 검증 → L4

실제 과제와 강의자료의 근거가 없으면 높은 레벨을 부여하지 않는다.

### 커버리지 데이터 예시

Course: CS329Z

Technology: Agent Memory

Primary Track: T4

Related Track: T1, T5

Depth: 실제 강의자료와 과제로 검증

Evidence:
- Lecture URL
- Lecture Week
- Assignment URL
- 설명 및 근거

이 정보를 바탕으로 다음을 분석한다.

- 기술별 가장 깊은 강의
- 여러 강의의 중복 교육 내용
- 강의가 가르치지 않는 기술
- 분야별 학습 경로
- 교육시간 대비 기대 역량
- 필수 실습 및 평가 과제

---

# 10. Education Roadmap 설계

최종적으로 기술 지도와 강의 커버리지를 활용해 교육과정을 생성한다.

### 기본 교육 구조

Foundation → Specialization → Common Requirements → Domain Capstone

다만 모든 과정을 일직선으로 학습해야 한다는 의미는 아니다.

각 트랙은 독립적으로 학습할 수 있고 필요에 따라 다른 트랙의 모듈을 가져온다.

### 예시 교육과정

- Model Engineer
- AI Systems / Inference Engineer
- Data & Knowledge Engineer
- Agent Engineer
- AI Evaluation / Safety Engineer
- AI Product Builder
- AX / AI Transformation Leader

각 교육과정은 다음을 갖는다.

1. 목표 직무 또는 역할
2. 교육 대상과 선수 수준
3. 필수 역량
4. 권장 역량
5. 기술별 학습 순서
6. 참고 Stanford 강의
7. 필요한 강의 모듈
8. 실습 및 프로젝트
9. 평가 기준
10. 최종 Capstone
11. 예상 교육시간
12. 수료 시 기대 역량

교육시간은 근거 없이 확정하지 않는다.

---

# 11. 프로젝트 데이터 구조

최소한 다음 개체를 분리한다.

### Courses
강의 기본 정보와 개설 이력

### Course Offerings
특정 학기의 실제 강의 운영 정보

### Technologies
AI 기술 온톨로지

### Competencies
기술별 요구 역량과 숙련 수준

### Course Coverage
강의와 기술 간 커버리지 관계

### Dependencies
기술 간 선후수 및 의존관계

### Domains & Modalities
응용 분야와 데이터 유형

### Evidence
공식 자료, 링크, 확인 일자, 관련 주차 및 과제

### Learning Pathways
학습 목표별 역량 경로

### Curriculum Modules
실제 교육과정의 단위 모듈

### Gaps
기존 교육과정으로 충분히 학습할 수 없는 기술 역량

각 데이터는 고유 ID를 부여하고 변경 이력을 관리한다.

기술 이름이 바뀌거나 새로운 강의가 생겨도 기존 관계를 최대한 유지할 수 있어야 한다.

---

# 12. 프로젝트 진행 단계

## Phase 1. Framework & Ontology

가장 먼저 구조를 설계한다.

- 2개 Foundation 상세화
- 6개 트랙 세부 기술 분해
- Q1~Q6 정의
- Domain / Modality 분류
- 기술 의존관계 정의
- 교육 깊이 평가 기준 정의
- 데이터 스키마 설계

산출물:
- Competency Framework
- Technology Ontology
- Dependency Map
- Data Model

## Phase 2. Stanford Course Research

공식 출처 기반 강의 조사

- 전체 강의 인벤토리 구축
- 강의 개설 이력 검증
- 강의별 공식 자료 수집
- 교차 개설 중복 제거
- 기술별 강의 후보 연결

먼저 핵심 앵커 강의를 정밀 조사한다.

CS224N, CS336, CME295, CME296, CS349E, CS329Z, CS224V, CS329A, CS321M, STATS357, MS&E203, CS146S, CS193V

이후 전체 관련 강의로 확장한다.

## Phase 3. Course Coverage Mapping

- Lecture 단위 기술 매핑
- Assignment / Project 기반 깊이 평가
- 핵심·보조 커버리지 구분
- 강의별·기술별 커버리지 생성
- 교육 공백과 중복 분석

## Phase 4. Visualization

데이터가 충분히 검증된 후 시각화한다.

필수 시각화 후보:

1. 전체 AI Technology Map
2. 6개 트랙별 세부 기술 지도
3. 기술 의존관계 그래프
4. Stanford Course Coverage Matrix
5. Course Detail Map
6. 교육과정별 커버리지 및 공백 분석
7. Education Roadmap

단순한 정적 다이어그램이 아니라 실제 데이터와 연결된 탐색형 시각화를 지향한다.

## Phase 5. Education Roadmap Builder

- 대상 역할과 수준 선택
- 목표 역량 선택
- 필요한 기술 추출
- 선수관계 분석
- 강의 및 교육 모듈 추천
- 커리큘럼 초안 생성
- 교육 공백과 중복 점검

---

# 13. 개발 및 조사 원칙

1. **조사와 검증이 구현보다 우선이다.**
2. AI 기술의 실제 구조를 설명하는 온톨로지를 만든다.
3. 특정 대학의 강의 구성에 종속된 기술 분류를 만들지 않는다.
4. 대학 강의 정보와 자체 분석·제안을 명확히 구분한다.
5. 검증되지 않은 정보를 확정 사실처럼 저장하지 않는다.
6. 기술 분류, 역량, 강의, 학습 경로는 독립적인 데이터로 관리한다.
7. 근거 자료를 추적할 수 있어야 한다.
8. 실제 자료의 수준에 따라 검증 신뢰도를 표시한다.
9. 새로운 AI 기술과 강의를 확장할 수 있도록 설계한다.
10. 초기에는 복잡한 대시보드보다 데이터와 관계 모델의 완성도를 우선한다.
11. 사용자가 검토하고 수정할 수 있도록 결정 사항과 미해결 쟁점을 기록한다.
12. Stanford 외의 MIT, CMU, Berkeley 등으로 확장할 수 있는 구조로 설계한다.

---

# 14. 권장 프로젝트 구조

```text
AI-Engineering-Roadmap/
├── AGENTS.md
├── README.md
│
├── docs/
│   ├── PROJECT_CONTEXT.md
│   ├── COMPETENCY_FRAMEWORK.md
│   ├── TECHNOLOGY_ONTOLOGY.md
│   ├── RESEARCH_METHODOLOGY.md
│   ├── COURSE_MAPPING_RULES.md
│   ├── ROADMAP_DESIGN.md
│   └── DECISIONS.md
│
├── data/
│   ├── technologies/
│   ├── competencies/
│   ├── dependencies/
│   ├── courses/
│   ├── coverage/
│   ├── domains/
│   └── roadmaps/
│
├── evidence/
│   └── stanford/
│
├── reports/
│   ├── course-inventory/
│   ├── coverage-analysis/
│   └── gap-analysis/
│
└── app/
```

AGENTS.md에는 프로젝트 목적, 검증 기준, 데이터 변경 원칙, 조사 작업 규칙 등을 기록한다.

핵심 결정 사항과 조사 진행 상태가 Codex 세션 간에도 유지되도록 한다.

---

# 15. Codex의 첫 번째 작업

지금 당장 전체 애플리케이션을 개발하지 않는다.

먼저 다음 작업을 수행한다.

1. 프로젝트 디렉터리와 기본 문서 구조를 생성한다.
2. 프로젝트 목표와 확정된 설계 원칙을 문서화한다.
3. F1/F2 및 T1~T6의 세부 기술 온톨로지 초안을 만든다.
4. Q1~Q6 및 도메인 분류를 연결한다.
5. 기술 의존관계와 학습 선후수 관계를 모델링한다.
6. Course / Technology / Coverage / Evidence 데이터 스키마를 설계한다.
7. Stanford 핵심 앵커 강의의 공식 정보를 검증한다.
8. 강의별 실제 기술 커버리지를 매핑한다.
9. 초기 커버리지 매트릭스와 의존관계 지도를 생성한다.
10. 검증 결과, 미확인 항목, 구조 개선 필요 사항을 보고한다.

첫 번째 마일스톤의 완료 조건:

- 기술 분류의 상호 관계가 설명될 것
- 공식 출처가 있는 핵심 강의 인벤토리가 존재할 것
- 최소한 대표 강의들은 실제 강의 근거를 통해 기술에 연결될 것
- 강의명만 나열하는 것이 아니라 커버리지 수준을 구분할 것
- 미확인 사실과 설계 가설을 명확하게 분리할 것
- 이후 강의를 추가할 수 있는 데이터 구조를 확보할 것

**우선은 Phase 1을 완성하고, Phase 2의 핵심 강의 검증까지 진행하라. 구조적으로 중요한 결정과 검증되지 않은 가정은 별도로 보고하라.**

프로젝트의 최종 지향점은 다음과 같다.

> AI 기술을 이해하는 지도에서 출발해, 무엇을 어떤 순서로 어느 수준까지 학습해야 하는지 결정할 수 있는 Education Roadmap을 만든다.