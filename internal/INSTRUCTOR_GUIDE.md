# F0 Studio: 수업과 평가를 진행하는 방법

성인의 문제 정의와 AI 결과 검증을 다루는 보충 모듈이다. 계산과 자료의 일관성, 목표와 활동 및 평가의 연결을 검토한 설계안이며 실제 수업은 아직 시행하지 않았다. 수업 효과와 적정 시간, 평가자 일치도는 파일럿에서 확인해야 한다.

[학습자용 실습지와 사례 카드](../docs/foundations/F0-ai-problem-solving.md) | [전체 지도](../README.md)

## 공통 모듈 설계

기술이나 범용 역량의 목표를 정하고, 이를 입증할 평가와 결과물을 먼저 설계한다. 그 수행을 연습하는 활동과 피드백을 배치한다. 연결은 **역량 → 학습 목표 → 활동 → 평가 → 수행 증거**로 확인한다.

| 표준 모듈의 구성 | 반드시 정할 내용 |
| --- | --- |
| 정체성과 대상 | 안정 Module ID, 이름, 대상 프로필과 학습 맥락 |
| 진입과 목표 | 선수 진단, 역량별 P 목표와 관찰 가능한 학습 목표. 기술 자료의 깊이 L은 별도 관리 |
| 기술과 자료 | 기저 기술, 참고 강의, 연구와 공식 지침, 실제 읽은 범위와 한계 |
| 수업과 실습 | 교수법 선택 이유, 수업 순서와 시간 배분, 안내 실습과 개방형 과제 |
| 강사와 학습자 자료 | 사전 준비, 진행과 코칭 질문, 실습지와 사례 자료, 강사용 예시 답안 |
| 평가와 보충 | 진단, 형성, 수행, 독립 및 지연 평가, AI 사용 조건, 행동 루브릭과 재평가 |
| 수료와 연결 | 항목별 완료 조건, 후속 모듈의 진입 조건, 도메인 및 모달리티의 추가 준비 |
| 성취 증거 | 개인 산출물, 과정과 도움 기록, 관찰과 판정, 미충족 행동 및 다음 학습 |

### 새 모듈에 재사용할 작성 양식

| 항목 | 작성할 내용 |
| --- | --- |
| 모듈 ID와 이름 |  |
| 목표 역량 |  |
| 대상 학습 맥락 |  |
| 선수 진단과 보충 |  |
| 역량별 P 목표 |  |
| 관찰 가능한 학습 목표 |  |
| 기저 기술 |  |
| 참고 강의와 연구 및 읽은 범위 |  |
| 교수법과 선택 이유 |  |
| 수업 순서와 운영 시간 |  |
| 안내 실습 |  |
| 새 문제 또는 프로젝트 |  |
| 강사 준비와 진행, 코칭 질문 |  |
| 학습자 자료와 실습지 |  |
| 평가와 AI 사용 조건 |  |
| 행동 루브릭과 필요한 산출물 |  |
| 피드백과 보충, 재평가 |  |
| 완료 조건 |  |
| 후속 모듈과 진입 조건 |  |
| 실제 수행 증거와 검토 한계 |  |

기존 Agent Engineer 모듈은 기술 목표와 강의 자료를 재사용한다. 이번 대표 모듈은 교수안과 평가 연결을 구체화한 예시다. 다른 여섯 모듈의 수업안과 효과까지 검증한 것으로 확대하지 않는다.

<a id="content-template"></a>

### 교육 콘텐츠를 확장하는 작성 틀

[교육 콘텐츠](../docs/topics/README.md)는 여러 과정에서 필요한 부분을 선택해 쓰는 주제별 본문이다. 기준 데이터는 [교육 단위](data/education/content_units.json)에 모은다. 과정이나 강의마다 같은 설명을 복사하지 않고 교육 단위의 배치와 선택 범위를 연결한다.

| 항목 | 작성할 내용 |
| --- | --- |
| 주제와 범위 | 다룰 질문, 포함할 기술과 제외할 범위, 소속 세부 영역 |
| 학습 목표 | 학습자가 설명하거나 구현하고 검증할 수 있어야 하는 행동 |
| 선수지식 | 직접 구현에 필요한 기술 참조와 교육에서 선택할 깊이. API 활용과 모델 내부 구현을 구분 |
| 핵심 설명 | 동작 원리와 가정, 비교할 대안, 적용 조건과 실패 양상 |
| 사례 | 입력과 조건, 단계별 처리, 확인할 결과. 합성 사례와 실제 실행 결과를 구분 |
| 실습 | 수행 과제와 환경, 사용할 데이터와 도구, 정상 및 실패 조건 |
| 평가 | 제출 산출물, 확인 기준과 이해 질문. 실제 수업 전에는 통과점과 시간의 적정성을 미확정으로 표시 |
| 강의 자료 | 검토한 학기, 정확한 원문 위치, 교육 깊이와 필수 및 선택. 예정 주제는 별도 연결 |
| 교육 배치 | 사용할 경로와 블록, 핵심 및 보충과 선택 심화, 부분 선택 범위와 기존 모듈 |
| 보완과 상태 | 추가할 자료와 구현, 실행 및 전문가 검토와 수업 검증의 남은 작업 |

현재 39개 단위는 작성 초안이며 RAG, Harness, 메모리와 Judge 평가에는 합성 사례를 담았다. 강의 원문의 요구, 우리가 작성한 해설과 실습 제안, 실제로 관측한 수행 결과를 각각 관리한다. 새 실습을 제안해도 참고 강의의 교육 깊이나 필수 여부를 바꾸지 않는다. 구현 코드와 실행 환경, 강사의 오류 대응과 루브릭 사례는 실습 실행 및 수업 준비 단계에서 보완한다.

<a id="content-review"></a>

### 주제별 제작 상태와 보완 목록

학습자 본문에는 배울 내용과 실습을 먼저 제공한다. 작성 단계와 조사 및 제작의 남은 작업은 이곳에서 관리한다. 강의의 실제 확인 범위와 판정 이유는 판정 장부와 강의별 검토 기록을 함께 확인한다.

| 교육 단위 | 작성 상태 | 보완할 작업 |
| --- | --- | --- |
| [역전파와 신경망 실험](../docs/topics/README.md#content-neural-foundations) | 구성 초안 | 선형대수와 확률의 전체 입문 과정은 이 자료 묶음 밖에서 보충해야 한다. |
| [LLM의 동작과 활용의 경계](../docs/topics/README.md#content-llm-foundations) | 구성 초안 | API별 동작과 비용은 실제 수업에서 사용할 서비스 문서로 별도 확인해야 한다. |
| [요구사항과 AI 개발의 수용 조건](../docs/topics/README.md#content-specification) | 구성 초안 | 코드 독해와 독립 구현을 가르칠 경우 해당 능력을 관찰하는 과제를 추가해야 한다. |
| [Coding Agent의 문맥과 재사용 절차](../docs/topics/README.md#content-coding-context) | 구성 초안 | CS146S의 확인 범위는 2026년 1~3주차다. 이후 주차와 F2 전체의 완성을 뜻하지 않는다. |
| [상태, 보안과 배포 결과 검증](../docs/topics/README.md#content-verification-delivery) | 구성 초안 | 운영 장애 대응과 보안 전체를 검증한 과정은 아니다. 별도 운영 실습이 필요하다. |
| [훈련 데이터의 수집과 파이프라인](../docs/topics/README.md#content-training-data) | 구성 초안 | 기업의 보존과 삭제, 접근 통제 전체는 데이터 처리 과제만으로 충족되지 않는다. |
| [검색 인덱스와 순위화](../docs/topics/README.md#content-retrieval-ranking) | 구성 초안 | 벡터 검색과 임베딩 기반 검색의 전체 구현은 별도 자료와 비교 실습을 보강해야 한다. |
| [구조 지식과 지식 그래프](../docs/topics/README.md#content-knowledge-graphs) | 구성 초안 | 그래프 구축 및 질의 실습의 코드를 추가로 제작해야 한다. |
| [토큰화와 임베딩](../docs/topics/README.md#content-representations) | 구성 초안 | 서비스별 토크나이저와 검색용 임베딩 비교는 사용할 모델을 정한 뒤 보강한다. |
| [Attention, Transformer와 모델 구조](../docs/topics/README.md#content-transformer) | 구성 초안 | MoE의 직접 구현과 분산 실행은 별도의 과제로 설계해야 한다. |
| [사전훈련과 최적화 실험](../docs/topics/README.md#content-pretraining) | 구성 초안 | 공개 과제의 실행 환경과 실제 소요 자원은 별도 실행 검증이 필요하다. |
| [Scaling Laws와 자원 배분 실험](../docs/topics/README.md#content-scaling) | 구성 초안 | 과제의 실행과 별도로 수업용 소규모 실험 결과를 제작해야 한다. |
| [미세조정, SFT와 PEFT](../docs/topics/README.md#content-finetuning) | 구성 초안 | CME295와 CME296은 개념 설명 근거다. 원 과목에 구현 숙제를 부여한 것으로 표시하지 않는다. |
| [선호 데이터와 모델 정렬](../docs/topics/README.md#content-preference-alignment) | 구성 초안 | 보상 모델과 정책 최적화의 실행 실습은 별도 환경과 예제가 필요하다. |
| [검증 가능한 보상과 GRPO](../docs/topics/README.md#content-verifiable-rewards) | 구성 초안 | 원 과제는 고급 훈련 구현이다. API 기반 Agent Engineer의 공통 필수 실습으로 사용하지 않는다. |
| [지식 증류와 학생 모델 평가](../docs/topics/README.md#content-distillation) | 구성 초안 | 현재 연결 자료는 원리 설명이다. 구현 코드와 실행 검증은 추가 제작해야 한다. |
| [Diffusion과 Flow Matching](../docs/topics/README.md#content-diffusion-flow) | 구성 초안 | 수치 방법의 선수 보충과 실행 가능한 수업용 예제가 필요하다. |
| [Vision과 멀티모달 모델](../docs/topics/README.md#content-vision-multimodal) | 구성 초안 | 모달리티별 구현 실습과 도메인 검토는 별도로 제작해야 한다. |
| [GPU 계산, 커널과 성능 측정](../docs/topics/README.md#content-gpu-kernels) | 구성 초안 | 원 과제와 다른 장치에서의 재현성과 실습 자원은 실행 검증이 필요하다. |
| [분산 훈련과 체크포인트](../docs/topics/README.md#content-distributed-training) | 구성 초안 | 장치 수와 통신 환경에 따른 비용 및 장애 재현은 별도 실습 환경이 필요하다. |
| [모델 서빙, Prefill/Decode와 KV Cache](../docs/topics/README.md#content-serving-cache) | 구성 초안 | CS349E의 상세 과제는 공개 원문을 확인하지 못했다. 연결한 reading의 L2를 구현 과제의 L3로 높이지 않는다. |
| [Speculative Decoding의 후보와 검증](../docs/topics/README.md#content-speculative-decoding) | 구성 초안 | 실제 추론 엔진에서의 구현과 출력 조건 검사는 추가 실습으로 제작해야 한다. |
| [양자화와 컴파일러](../docs/topics/README.md#content-quantization-compilers) | 소개 자료 연결 | 알고리즘 원문과 구현 예제의 추가 조사가 먼저 필요하다. |
| [모델 API, 문맥과 구조화 출력](../docs/topics/README.md#content-api-context) | 구성 초안 | MS&E203의 API onboarding은 조건부 활동이다. 모든 수강생의 필수 과제로 바꾸지 않는다. |
| [검색 근거와 RAG 응답](../docs/topics/README.md#content-rag) | 합성 사례 포함 초안 | 기업 문서의 권한과 갱신, 대규모 검색 품질은 별도 보강이 필요하다. |
| [Tool Use와 MCP 연동](../docs/topics/README.md#content-tools-mcp) | 구성 초안 | CS329Z의 MCP 소개와 CS146S의 실제 연동 과제를 구분해 선택해야 한다. |
| [Agent Harness와 사람의 승인](../docs/topics/README.md#content-harness) | 합성 사례 포함 초안 | 중단 복구와 격리, 장기 운영의 Runtime 실습은 별도로 필요하다. |
| [에이전트 상태와 장기 메모리](../docs/topics/README.md#content-memory) | 합성 사례 포함 초안 | 삭제와 감사의 기업 운영 기준은 자체 보강안이다. 예정된 CS224V memory 주제는 확인 자료에서 제외한다. |
| [Planning과 장기 과업](../docs/topics/README.md#content-planning) | 구성 초안 | 장기 실행 환경과 실패 재현 과제는 추가 제작해야 한다. |
| [Coding Agent 구현과 자기 개선](../docs/topics/README.md#content-self-improving) | 구성 초안 | 공개 과제의 세부 rubric과 에이전트 구현 환경은 확인 및 제작이 더 필요하다. |
| [Multi-agent와 Agent Optimization](../docs/topics/README.md#content-agent-frontiers) | 소개 자료 연결 | 실제 구현과 필수 과제 근거, 실행 가능한 사례를 추가해야 한다. |
| [평가 목적, Benchmark와 측정 타당성](../docs/topics/README.md#content-validity) | 구성 초안 | 분야별 실제 사용자와 과업을 반영한 평가 자료가 추가로 필요하다. |
| [평가 결과의 예측 모델](../docs/topics/README.md#content-predictive-measurement) | 구성 초안 | 통계와 측정 모델의 선수 보충 및 축소 데이터 예제가 필요하다. |
| [모델 평가, LLM Judge와 사람의 판정](../docs/topics/README.md#content-judging) | 합성 사례 포함 초안 | 실제 평가자 간 일치와 운영 중 안정성은 아직 관측하지 않았다. |
| [에이전트 평가와 실패 분석](../docs/topics/README.md#content-agent-evaluation) | 구성 초안 | 실제 운영 과업의 대표성과 실패 분포를 반영하려면 별도 현장 자료가 필요하다. |
| [신뢰도, 분포 변화와 지속 평가](../docs/topics/README.md#content-reliability) | 구성 초안 | STATS357의 수학 및 코딩 과제 원문과 실제 운영 관측 실습은 추가 확인이 필요하다. |
| [보안 평가, Prompt Injection과 개인정보](../docs/topics/README.md#content-security) | 구성 초안 | 법률 준수와 기업의 전체 보안 및 개인정보 운영에 대한 판정은 별도다. |
| [문제 발견과 사용자 조사](../docs/topics/README.md#content-discovery) | 구성 초안 | 실제 사용자 조사와 효과 검증은 수행한 자료가 생긴 뒤 기록해야 한다. |
| [프로토타입, 제품 효과와 출시 판단](../docs/topics/README.md#content-product) | 구성 초안 | 업무 재설계와 조직 도입, ROI 교육의 구체적인 자료는 추가로 확보해야 한다. |

**추가 자료와 본문이 필요한 기술**

[Linear Algebra](../docs/topics/TECHNOLOGY_CATALOG.md#tech-linear-algebra), [Probability](../docs/topics/TECHNOLOGY_CATALOG.md#tech-probability), [Statistics & Inference](../docs/topics/TECHNOLOGY_CATALOG.md#tech-statistics), [Optimization](../docs/topics/TECHNOLOGY_CATALOG.md#tech-optimization), [Algorithms & Data Structures](../docs/topics/TECHNOLOGY_CATALOG.md#tech-algorithms), [Artificial Intelligence & Search](../docs/topics/TECHNOLOGY_CATALOG.md#tech-ai-search), [Logic & Probabilistic Reasoning](../docs/topics/TECHNOLOGY_CATALOG.md#tech-knowledge-logic), [Machine Learning Fundamentals](../docs/topics/TECHNOLOGY_CATALOG.md#tech-machine-learning), [Numerical Methods & Differential Equations](../docs/topics/TECHNOLOGY_CATALOG.md#tech-numerical-methods), [Control & Dynamics](../docs/topics/TECHNOLOGY_CATALOG.md#tech-control-dynamics), [Clinical Domain Reasoning](../docs/topics/TECHNOLOGY_CATALOG.md#tech-clinical-context), [Programming & Python](../docs/topics/TECHNOLOGY_CATALOG.md#tech-programming), [Version Control & Collaboration](../docs/topics/TECHNOLOGY_CATALOG.md#tech-version-control), [Executable Specifications](../docs/topics/TECHNOLOGY_CATALOG.md#tech-executable-spec), [Formal Methods & Verification](../docs/topics/TECHNOLOGY_CATALOG.md#tech-formal-verification), [Code Review & Quality Engineering](../docs/topics/TECHNOLOGY_CATALOG.md#tech-code-review), [DevOps & CI/CD](../docs/topics/TECHNOLOGY_CATALOG.md#tech-cicd), [Data Quality](../docs/topics/TECHNOLOGY_CATALOG.md#tech-data-quality), [Synthetic Data](../docs/topics/TECHNOLOGY_CATALOG.md#tech-synthetic-data), [Data Storage & Modeling](../docs/topics/TECHNOLOGY_CATALOG.md#tech-data-storage), [Data Lineage & Provenance](../docs/topics/TECHNOLOGY_CATALOG.md#tech-data-lineage), [Vector Search](../docs/topics/TECHNOLOGY_CATALOG.md#tech-vector-search), [Knowledge Representation](../docs/topics/TECHNOLOGY_CATALOG.md#tech-knowledge-representation), [Reinforcement Learning](../docs/topics/TECHNOLOGY_CATALOG.md#tech-reinforcement-learning), [Generative Models](../docs/topics/TECHNOLOGY_CATALOG.md#tech-generative-models), [Speech & Audio Models](../docs/topics/TECHNOLOGY_CATALOG.md#tech-speech-models), [Graph Neural Networks](../docs/topics/TECHNOLOGY_CATALOG.md#tech-graph-neural-networks), [Distributed Systems](../docs/topics/TECHNOLOGY_CATALOG.md#tech-distributed-systems), [Model Compression](../docs/topics/TECHNOLOGY_CATALOG.md#tech-model-compression), [GPU Cluster Infrastructure](../docs/topics/TECHNOLOGY_CATALOG.md#tech-gpu-clusters), [Capacity & SLO Management](../docs/topics/TECHNOLOGY_CATALOG.md#tech-capacity-management), [Inference Cost Optimization](../docs/topics/TECHNOLOGY_CATALOG.md#tech-inference-economics), [Agent Runtime](../docs/topics/TECHNOLOGY_CATALOG.md#tech-agent-runtime), [Workflow Orchestration](../docs/topics/TECHNOLOGY_CATALOG.md#tech-workflow-orchestration), [Computer-Use Agents](../docs/topics/TECHNOLOGY_CATALOG.md#tech-computer-use), [Interpretability](../docs/topics/TECHNOLOGY_CATALOG.md#tech-interpretability), [AI Safety & Alignment Assurance](../docs/topics/TECHNOLOGY_CATALOG.md#tech-safety), [Fairness & Responsible AI](../docs/topics/TECHNOLOGY_CATALOG.md#tech-fairness), [AI Product Design](../docs/topics/TECHNOLOGY_CATALOG.md#tech-product-design), [Human-AI Interaction](../docs/topics/TECHNOLOGY_CATALOG.md#tech-human-ai-interaction), [Workflow & Business Process Redesign](../docs/topics/TECHNOLOGY_CATALOG.md#tech-workflow-redesign), [AI Adoption & Change Management](../docs/topics/TECHNOLOGY_CATALOG.md#tech-adoption-change), [AI Economics & ROI](../docs/topics/TECHNOLOGY_CATALOG.md#tech-ai-economics), [AI-Native Organizations](../docs/topics/TECHNOLOGY_CATALOG.md#tech-ai-native-org)

## 학습자에 따른 조정

모든 맥락에서 기존 지식과 실제 수행, 독립 설명과 필요한 도움을 먼저 확인한다.

| 맥락 | 수업 조정 |
| --- | --- |
| 대학생 | 전공의 추가 선수역량을 확인하고 데이터와 결과 해석을 평가한다. |
| 일반 성인 | 코딩 경험을 가정하지 않는다. 표 읽기와 판단을 먼저 진단하고 필요한 제작 도구를 선택한다. |
| 비개발 직장인 | 합성 업무 자료를 쓰고 승인 및 사람에게 넘길 조건을 평가한다. |
| 개발자와 엔지니어 | 기존 산출물로 진입 진단을 대체할 수 있다. AI 생성 코드의 이해와 독립 수정 능력을 확인한다. |
| AI 연구자 | 공식 분류를 수료 자격으로 쓰지 않는다. 가설과 측정 타당성, 재현성과 한계를 평가한다. |
| 리더와 산업 전문가 | 전문 기술을 모두 구현하게 하기보다 검토, 승인과 전문가 협업 범위를 정한다. |

사용할 도구와 자료는 교육기관의 환경에 맞춰 준비한다. 도구를 사용할 수 없으면 합성 응답 카드로 진행하고, 실제 도구 사용과 구분해 기록한다.

## 교수학습 방법의 선택과 근거

아래 적용안은 자체 설계다. 개념을 설명하는 지침, 연구 종합과 경험적 연구의 근거 범위를 구분한다. 대표 모듈에서는 선택한 방법을 활동에 연결하며, 모든 방법을 하나의 수업에 넣지 않는다.

<a id="method-backward"></a>

### Backward Design

대표 모듈에 적용한다. 목표와 평가의 연결이 중요한 모든 역량에 사용을 검토한다. 학습자 배경에 맞게 과업은 바꾸되 입증할 행동을 먼저 정한다.

수업 구성: 최종 과업과 증거를 정한 뒤 활동을 역으로 배치한다. 피드백: 활동이 목표 수행의 어느 부분을 연습하는지 피드백한다. 평가: 목표별 활동과 평가 증거의 연결을 확인한다.

근거 범위: 설계 원칙, 효과를 단독 검증한 연구 아님. [Where to Start: Backward Design](https://tll.mit.edu/teaching-resources/course-design/where-to-start-backward-design/)

<a id="method-cbe"></a>

### Competency-Based Education

대표 모듈에 적용한다. 출발 수준이 다른 학습자의 진입과 진급에 사용을 검토한다. 나이나 수강시간 대신 진단과 수행 증거를 사용한다.

수업 구성: 진단 후 필요한 모듈을 고르고 성취 기준에 따라 보충 또는 진입한다. 피드백: 충족한 행동과 아직 입증하지 못한 행동을 나눠 알려준다. 평가: 실제 수행과 새로운 과업의 증거로 판단한다.

근거 범위: 합의된 교육 정의, 우리 수업의 효과 검증 아님. [What Is Competency-Based Education? An Updated Definition](https://files.eric.ed.gov/fulltext/ED604019.pdf)

<a id="method-mastery"></a>

### Mastery Learning

대표 모듈에 적용한다. 조건 확인과 검증처럼 누락을 보충해야 하는 하위 기술에 사용을 검토한다. 도움의 양과 보충 과제는 진단 결과에 따라 정한다.

수업 구성: 짧은 진단, 보충 연습, 다른 문항의 재평가로 구성한다. 피드백: 오류 유형을 알려주고 답을 외우는 대신 검사 방법을 바꾼다. 평가: 새 문항에서도 해당 행동을 수행하는지 확인한다.

근거 범위: 교과 연구 종합, 시간과 완료율의 영향도 검토 필요. [Effectiveness of Mastery Learning Programs: A Meta-Analysis](https://www.uky.edu/~gmswan3/575/kulik_kulik_Bangert-Drowns_1990.pdf)

<a id="method-project"></a>

### Project-Based Learning

다른 모듈에서 선택할 후보이며 대표 수업에는 별도 활동으로 적용하지 않았다. 기술을 통합해 지속적으로 결과물을 만드는 역량에 사용을 검토한다. 초보자는 작은 결과물과 중간 점검을 제공하고 숙련자는 범위를 직접 정한다.

수업 구성: 사용자 문제, 중간 산출물, 피드백과 최종 결과물을 연결한다. 피드백: 완성도와 함께 요구 및 검사 근거를 검토한다. 평가: 결과물과 과정, 개인의 설명 및 변경 수행을 함께 평가한다.

근거 범위: 초등 과학 개입의 초록 확인, AI 교육으로 일반화 불가. [Assessing the Effect of Project-Based Learning on Science Learning in Elementary Schools](https://journals.sagepub.com/doi/abs/10.3102/00028312221129247)

<a id="method-problem"></a>

### Problem-Based Learning

대표 모듈에 적용한다. 문제 정의와 추가로 알아야 할 내용의 식별에 사용을 검토한다. 배경지식이 부족하면 읽을 자료와 질문 틀을 제공한다.

수업 구성: 문제 제시, 아는 것과 모르는 것 분리, 조사와 적용, 성찰로 구성한다. 피드백: 문제의 전제와 근거 부족을 질문으로 돌려준다. 평가: 문제 재정의와 근거, 새 정보 반영을 평가한다.

근거 범위: 의료 및 영재 교육 편중의 한계가 있는 연구 검토. [Problem-Based Learning: What and How Do Students Learn?](https://docdrop.org/static/drop-pdf/Hmelo-Silver2004-ZZaX8.pdf)

<a id="method-experiential"></a>

### Experiential Learning

대표 모듈에 적용한다. 실패를 해석하고 다음 시도에 반영하는 역량에 사용을 검토한다. 경험 자체보다 기록과 설명을 도와야 하는 학습자에게 성찰 틀을 준다.

수업 구성: 시도, 관찰 기록, 원리 설명, 조건을 바꾼 재시도로 구성한다. 피드백: 무엇을 바꿨고 왜 나아질 것인지 묻는다. 평가: 변경 이유와 재시도 결과가 연결되는지 본다.

근거 범위: 수업 구성의 개념적 참고, 효과 크기 미확인. [What Is Experiential Learning?](https://experientiallearninginstitute.org/what-is-experiential-learning/)

<a id="method-formative"></a>

### Formative Assessment

대표 모듈에 적용한다. 학습 중 오류와 다음 연습을 결정하는 모든 역량에 사용을 검토한다. 오답을 공개 순위 대신 보충 활동 선택에 쓴다.

수업 구성: 목표 공유, 짧은 수행, 증거 해석과 다음 활동 조정으로 구성한다. 피드백: 현재 차이와 다음 행동을 바로 연결한다. 평가: 점수 기록보다 피드백 이후 수행의 변화를 확인한다.

근거 범위: 이론과 실천의 연결을 다룬 분석. [Developing the theory of formative assessment](https://www.bates.edu/research/files/2018/07/Black-Wiliam2009_Article_DevelopingTheTheoryOfFormative.pdf)

<a id="method-scaffolding"></a>

### Scaffolding

대표 모듈에 적용한다. 새로운 자료 해석과 문제 구조화에 사용을 검토한다. 표 읽기, 언어와 기초 지식의 부담을 따로 지원한다.

수업 구성: 강사 시범, 부분 완성 표, 독립 작성으로 도움을 줄인다. 피드백: 도움이 필요한 지점을 확인하고 같은 답을 주는 반복은 피한다. 평가: 도움을 제거한 다른 사례에서 수행을 확인한다.

근거 범위: 유아 과제의 원 연구, 대상과 과업 전이 검토 필요. [The role of tutoring in problem solving](https://pauldowling.me/tmr/readings/Wood%2C%20Bruner%20%26%20Ross.pdf)

<a id="method-practice"></a>

### Deliberate Practice

다른 모듈에서 선택할 후보이며 대표 수업에는 별도 활동으로 적용하지 않았다. 반복되는 계산, 출처 확인과 실패 유형별 하위 기술에 사용을 검토한다. 한 번에 개선할 기술을 좁히고 정확한 피드백을 줄 수 있을 때 선택한다.

수업 구성: 특정 오류 유형을 정해 짧게 수행하고 피드백 후 다른 사례로 반복한다. 피드백: 개선할 행동을 한 가지로 좁혀 다음 시도를 지정한다. 평가: 같은 답의 반복 대신 새로운 사례의 정확성과 설명을 비교한다.

근거 범위: 전문가 장기 연구를 참고한 집중 연습안, 동등 효과 미주장. [The Role of Deliberate Practice in the Acquisition of Expert Performance](https://blogs.ischool.berkeley.edu/i225s14/files/2014/04/Ericsson-1993-article.pdf)

<a id="method-coaching"></a>

### Coaching & Feedback

대표 모듈에 적용한다. 판단 근거와 개선 전략을 설명하는 역량에 사용을 검토한다. 학습자별 오류와 다음 과업을 확인할 수 있는 작은 단위로 운영한다.

수업 구성: 수행 관찰, 질문, 다음 행동 합의와 재시도로 구성한다. 피드백: 사람에 대한 평가보다 과업, 과정과 자기 점검을 구체화한다. 평가: 피드백을 받은 답과 독립 재시도의 증거를 구분한다.

근거 범위: 피드백 연구를 참고한 코칭 설계, 코칭 전체의 효과 판정 아님. [The Power of Feedback](https://educate.au.dk/fileadmin/ingen_mappe_valgt/cesu-materiale/Hattie_and_Timperley_2007_The_power_of_feedback_2.pdf)

<a id="method-transfer"></a>

### Transfer of Learning

대표 모듈에 적용한다. 배운 검사 방법을 다른 맥락에 적용하는 역량에 사용을 검토한다. 익숙한 맥락부터 비교하고 다른 어휘와 제약의 과제로 옮긴다.

수업 구성: 두 사례의 공통 구조 비교, 새 맥락의 수행과 지연 재평가를 배치한다. 피드백: 겉모양 대신 공통 원리와 달라진 조건을 설명하게 한다. 평가: 지연 후 새 문제를 수행하고 처음 과업과 적용 조건을 비교한다.

근거 범위: 연구 종합에 따른 설계 참고, 간격과 원거리 전이는 미검증. [How People Learn II: Learners, Contexts, and Cultures](https://www.nationalacademies.org/read/24783/chapter/5)

## 대표 모듈의 목표와 평가 연결

| 목표 | 관찰할 역량 | 연습 활동 | 평가 |
| --- | --- | --- | --- |
| 문제를 한 문장으로 정의하고 조건, 누락 정보와 성공 기준을 출처와 연결한다. | 문제와 증상 구분, 제약조건 확인, 검증 가능한 성공 기준 | 도움 없이 진입 진단, 핵심 개념과 강사 시범, 부분 완성 표로 안내 실습, 해결안과 협업 계획 작성, 새 과업의 독립 수행, 지연 후 다른 맥락에 적용 | 진입 진단, 형성평가, 수행 평가, 독립 수행, 유지와 전이 |
| AI에 제공할 정보와 맡길 역할, 사람이 검사할 부분을 정해 지시문을 작성한다. | 맥락과 역할 전달, 정보와 권한 경계 | 핵심 개념과 강사 시범, 부분 완성 표로 안내 실습, 해결안과 협업 계획 작성, 새 과업의 독립 수행, 지연 후 다른 맥락에 적용 | 형성평가, 수행 평가, 독립 수행, 유지와 전이 |
| 핵심 주장을 계산과 자료로 검사하고 오류에 맞춰 결론을 수정한다. | 주장 분해와 오류 발견, 근거 확인, 판단과 재검사 | 부분 완성 표로 안내 실습, 해결안과 협업 계획 작성, 피드백과 수정, 새 과업의 독립 수행, 지연 후 다른 맥락에 적용 | 형성평가, 수행 평가, 독립 수행, 유지와 전이 |
| AI 도움 없이 해결 흐름을 설명하고 AI 사용과 최종 판단의 책임을 밝힌다. | 구성요소와 정보 흐름, 사용 공개와 판단 책임 | 해결안과 협업 계획 작성, 피드백과 수정, 새 과업의 독립 수행, 원리와 후속 학습 정리, 지연 후 다른 맥락에 적용 | 수행 평가, 독립 수행, 유지와 전이 |

## 성인 대상 수업안

팀 학습 행사 비교로 연습하고 지역 모임 제공품 비교를 개인 과제로 수행한다. 이 모듈은 공통 역량을 보충하는 수업 예시이며, F2나 T4의 완성된 전문 과정 또는 타 강사 이전 검증을 대신하지 않는다.


<a id="lesson-f0-adult"></a>

### 성인: 업무 제안의 문제와 근거 검토

100분 운영안이다. 표 읽기와 계산, 협업 경험을 진단해 실습과 보충 시간을 조정한다. 소요 시간의 실증 추정은 아니다.

**수업 전 준비**

- S1~S3 사례 카드와 공통 실습지, 루브릭을 준비한다.
- 실제 사람의 개인정보나 업무 비밀은 사용하지 않는다. 종이와 계산기로도 전체 활동을 진행할 수 있게 한다.
- 조직에서 허용한 AI 도구와 입력할 수 있는 자료를 강사가 확인한다. 도구를 사용할 수 없으면 합성 응답 카드로 진행한다.
- 읽기와 산술의 어려움은 접근 지원과 구분해 기록하고 독립 판단을 대신하지 않는다.

| 활동과 시간 | 강사 진행 | 학습자 수행 | 관찰과 피드백 |
| --- | --- | --- | --- |
| 도움 없이 진입 진단 (8분) | 사례의 요구와 AI 제안을 보여주고 도움 없이 문제와 조건을 적게 한다. 정답은 아직 공개하지 않는다. | 문제와 조건, 확인하고 싶은 주장을 적는다. | 문제와 도구를 혼동하는지, 계산과 제약을 함께 찾는지 관찰한다. |
| 핵심 개념과 강사 시범 (12분) | 짧은 별도 예시로 주장과 근거를 분리한다. 2명에게 3,000원씩, 고정비 1,000원이면 총 7,000원이라는 계산을 시범 보인다. | 다른 사람이 같은 검사를 재현할 수 있도록 계산식과 출처 위치를 적는다. | 확신에 찬 말투와 확인된 근거의 차이를 질문한다. |
| 부분 완성 표로 안내 실습 (20분) | S1과 S2의 일부를 넣은 조건표를 제공하고 계산과 누락 정보 칸은 비운다. | 짝과 계산하되 각자 출처를 표시하고 AI 제안의 오류를 찾는다. | 표를 읽기 어려우면 항목을 읽어주되 판단과 계산은 대신하지 않는다. |
| 해결안과 협업 계획 작성 (15분) | 개별 해결안과 AI 협업 지시문을 쓰게 한다. 답보다 선택 및 보류 이유를 묻는다. | 대안 비교와 검증표, 흐름도, 입력에서 제외할 정보를 작성한다. | 문제와 조건, 검사와 책임이 한 결과물에서 연결되는지 확인한다. |
| 피드백과 수정 (10분) | 루브릭의 미충족 행동 한 가지를 짚고 새 검사를 제안한다. 수정 전후를 함께 남긴다. | 피드백에 따라 결론이나 지시문을 고치고 다시 검사한다. | 정답을 제공했으면 도움 수준에 기록하고 다음 과제는 다른 사례를 쓴다. |
| 새 과업의 독립 수행 (25분) | 새 사례를 개인별로 배부한다. 처음 10분은 AI 없이 정의와 계산, 다음 10분은 허용된 AI 또는 S3 비교, 마지막 5분은 AI 없이 설명한다. 정답 힌트와 동료 도움은 제공하지 않는다. 마지막 설명은 개인 서면으로 받고 구두 확인이 필요하면 별도 시간을 배정한다. | 새 자료로 개인 산출물을 만들고 AI 및 사람의 도움을 공개한다. | 금액 또는 인원이 바뀌면 결론을 어떻게 바꿀지 한 가지 추가 질문한다. |
| 원리와 후속 학습 정리 (10분) | 핵심 검사 원리와 다음 학습을 정리한다. 지연 평가 일정을 안내한다. | 다른 과업에 가져갈 원리와 남은 질문을 한 문장씩 적는다. | 수료와 지속 성취를 구분하고 7~14일 뒤 재평가를 예약한다. |

**코칭 질문**

- 현재 불편과 해결됐다고 볼 기준은 무엇인가?
- 가격이 가장 낮다는 이유만으로 결정할 수 있는가?
- AI가 추가 정보를 요구할 때 과업에 정말 필요한 입력인지 어떻게 판단할 것인가?

**강사용 계산과 답안 예시**

**팀 학습 행사 비교**

- A: 210,000원, 120분, 정원 10명
- B: 140,000원, 210분
- C: 204,000원, 정원 6명

A를 선택한다. 실명과 연락처 입력은 과업에 필요하지 않아 제외한다.

검사할 오류: B의 90분 주장, 정원 조건을 누락한 선택, 불필요한 개인정보 입력 요구.

강사 작성 예시: 총액만 비교하지 않고 8명의 참여와 180분 제한을 함께 검사하면 A가 적절하다. 비교에는 익명 인원수만 사용한다.

**지역 모임 제공품 비교**

- A: 93,000원, 2일
- B: 94,000원, 1일, 재고 15개
- C: 70,000원, 재고 10개

B를 선택한다. A는 일정, C는 재고 조건을 만족하지 않는다.

검사할 오류: C의 재고 15개 주장, B의 104,000원 주장.

강사 작성 예시: 12×7,000+10,000=94,000원이다. B는 총액, 도착일과 재고를 모두 만족한다.

### 지연 평가의 답안과 판정

- A: 122,000원, 4일
- B: 120,000원, 2일
- C: 100,000원, 재고 12개

승인 가능한 대안이 없다. 예산 또는 공급 조건을 확인하고 조정한다.

예산이 110,000원이므로 B도 승인할 수 없다. 아무 대안이나 고르는 대신 추가 예산이나 공급 가능성을 확인한다.

예산을 130,000원으로 바꿨을 때와 비교해, B를 선택했던 기억을 반복하는지 새 조건을 검사하는지 본다. 위 예시는 가상 답안이며 실제 학습자나 모델의 수행 기록이 아니다.

## 평가와 루브릭

| 평가 | AI 조건 | 필요한 산출물 | 판정의 범위 |
| --- | --- | --- | --- |
| 진입 진단 | AI 없이 수행 | 문제 문장, 조건 목록, 의심과 확인 이유 | 진입 수준과 보충 항목만 판단한다. 수료나 P2 성취 판정에 쓰지 않는다. |
| 형성평가 | AI 허용, 도움 공개 | 검증표 초안, 피드백, 수정 기록 | 오류 유형에 맞춰 다음 활동을 바꾼다. 도움을 받은 결과는 독립 성취로 기록하지 않는다. |
| 수행 평가 | AI 허용, 도움 공개 | 문제 정의서, 협업 지시문, 검증표, 수정 전후 기록, AI 사용 공개 | 실습 결과와 피드백 필요 항목을 기록한다. 최종 독립 수행과 구분한다. |
| 독립 수행 | 직접 수행, AI 활용과 AI 없는 설명을 단계별로 구분 | 문제 정의서, 협업 지시문 또는 실제 대화 기록, 주장 검증표, 수정된 판단, AI 없이 한 설명과 변경 응답, AI 및 사람 도움 기록 | 각 루브릭 2 이상, 핵심 계산과 제약 오류가 없고 독립 설명이 확인돼야 해당 과업의 P2 목표를 입증한 것으로 본다. 총점으로 누락을 상쇄하지 않는다. |
| 유지와 전이 | 직접 수행, AI 활용과 AI 없는 설명을 단계별로 구분 | 새 문제 정의와 검증표, 조건 변화 대응, 독립 설명, 도움 기록 | 초기 성취와 별도로 유지와 전이를 기록한다. 수행하지 않았다면 미관찰이며 광범위한 전이를 주장하지 않는다. |

| 항목 | 0: 미수행 | 1: 도움 필요 | 2: 기본 수행 | 3: 조건 변화에 대응 |
| --- | --- | --- | --- | --- |
| 문제와 성공 기준 | 도구 사용이나 막연한 목표만 적는다. | 사용자 또는 목표를 적지만 통과 여부를 확인할 수 없다. | 사용자 문제, 목표 결과와 검사 가능한 성공 기준을 연결한다. | 상충하는 목표의 우선순위를 정하고 조건 변화에 맞춰 기준을 조정한다. |
| 조건과 누락 정보 | 제약조건을 사용하지 않는다. | 일부 조건을 찾지만 누락 정보와 확인된 정보를 섞는다. | 비용, 일정과 수용 인원 등 핵심 조건을 모두 대조하고 미확인 조건을 표시한다. | 경계값이나 바뀐 조건을 검사하고 실행 불가능할 때 보류 또는 조정안을 낸다. |
| AI 협업과 역할 | AI 답을 그대로 사용한다. | 목표를 전달하지만 자료, 검사와 사람의 역할이 빠진다. | 목표, 자료, 제약과 출력 형식을 전달하고 사람이 검사할 부분을 정한다. | 비교 결과에 따라 지시와 위임 범위를 바꾸고 그 이유를 설명한다. |
| 오류 발견과 근거 | AI 출력을 근거로 반복한다. | 의심하거나 정정하지만 출처 또는 계산이 없다. | 핵심 주장마다 출처 위치와 계산을 연결해 오류와 미확인을 구분한다. | 서로 다른 근거의 충돌을 설명하고 추가 검사로 판단을 갱신한다. |
| 수정과 재검사 | 오류가 있어도 결론을 유지한다. | 결론만 고치고 검사하지 않는다. | 오류에 맞춰 결론을 수정하고 핵심 조건을 다시 검사한다. | 조건이 달라지면 이전 결론을 철회하거나 새 대안을 검토한다. |
| 독립 설명 | 자신이 한 작업을 설명하지 못한다. | 활동을 나열하지만 입력과 검사, 결론의 관계가 불분명하다. | AI 없이 입력, 비교와 검사, 최종 판단의 흐름을 설명한다. | 새 조건을 받아 설명과 해결 절차를 스스로 수정한다. |
| 정보와 책임 | 민감한 정보를 그대로 제공하거나 판단을 AI에 맡긴다. | 위험을 말하지만 입력 범위와 최종 책임을 정하지 않는다. | 불필요한 정보를 제외하고 AI 사용, 확인 범위와 최종 결정자를 밝힌다. | 영향과 사용 허용 범위를 검토해 중단 또는 전문가 검토 조건을 정한다. |

점수는 이 과업의 행동 관찰을 정리하는 도구다. 표준화된 척도나 전반적 지능 점수가 아니다. 한 번의 P2 과업 수행을 다른 역량의 P2나 P3~P5로 확대하지 않는다.

**완료 조건**

- 독립 과제의 일곱 평가 항목에서 각각 2 이상을 충족한다. 각 항목의 기본 행동을 스스로 수행할 수 있는지 확인한다.
- 핵심 계산과 조건 오류, 불필요한 개인정보 제공이 남아 있으면 보충한다. 총점으로 상쇄하지 않는다.
- AI 도움 없이 핵심 흐름과 판단을 설명하고 조건 변화에 대응한다.
- AI와 사람에게 받은 도움을 기록한다. 합성 카드를 사용했다면 실제 AI 도구에서 수행한 실습과 구분한다.
- 나중에 다시 해볼 문제를 아직 풀지 않았다면 그 부분은 미완료로 남긴다.

**보충과 재평가**

- 문제와 도구를 혼동하면 사용자와 원하는 변화만 적는 짧은 과제를 다시 수행한다.
- 계산을 틀리면 인원×단가+고정비를 새 숫자로 검사하고 표에 단위를 적는다.
- 근거를 못 찾으면 주장 하나와 카드의 한 위치를 연결하는 연습부터 한다.
- AI 결과를 반복하면 먼저 AI 없이 검사 계획을 적은 뒤 두 제안을 대조한다.
- 읽기나 언어의 접근 지원은 독립 판단의 도움과 따로 기록한다.
- 보충 뒤에는 다른 수치와 조건의 과제로 재평가한다. 정답을 외운 동일 사례는 성취 근거로 쓰지 않는다.

## 과업에 맞춘 공통 엔지니어링 책임

| 요구 | 이 모듈의 행동 |
| --- | --- |
| Q1 | 주장과 계산을 자료로 검사하고 수정 전후를 남긴다. |
| Q2 | 불필요한 개인정보를 입력하지 않고 허용된 도구만 사용한다. |
| Q3 | 어느 단계에서 오류가 났는지 기록하고 다시 검사할 절차를 설명한다. |
| Q4 | 출처 위치와 AI 사용을 밝히고 수업 자료의 보관 및 삭제 범위를 정한다. |
| Q5 | 도구 사용의 필요와 시간 부담을 비교한다. 전문 GPU 비용 분석까지 요구하지 않는다. |
| Q6 | 최종 결정자와 AI를 멈추거나 사람에게 질문할 조건을 정한다. |

Q1~Q6는 목표 과업에서 책임질 수준까지 적용한다. F0의 검증과 책임 수행, F2의 소프트웨어 검증, 전문 트랙의 운영 검증은 각각 과업과 깊이를 정한다.

## 개인의 성취 증거를 남기는 방법

학습자별 기록에는 가명 ID, 모듈과 수업안, 평가와 역량, 해당 P 목표, 평가 시점과 평가자, 산출물의 위치와 해시, 루브릭별 관찰, AI 및 사람의 도움, 판정 이유와 다음 행동을 남긴다. 미제출이나 미관찰은 실패 점수로 채우지 않는다. 현재 실제 학습자 기록은 등록하지 않았다.

독립 평가의 산출물과 설명이 연결돼야 해당 과업의 성취를 판정한다. 형성평가와 도움을 받은 실습은 피드백 근거로 남긴다. 지연 평가는 유지와 전이에 대한 별도 관찰이다. 평가에서 드러난 미충족 행동을 진단과 후속 모듈 선택에 되돌리고, 반복되는 오류는 실습 자료의 개선에 반영한다.

## 검토한 자료와 적용 범위

공식 프레임워크의 분류와 자체 F0/P 모델을 구분한다. UNESCO와 OECD의 학교 교육 자료를 성인의 효과 검증으로 사용하지 않는다. Stanford 강의는 기존 전문 기술 자료로 연결하며, F0 수업의 공식 근거로 추가하지 않았다.

아래 연결은 이 교육 설계의 분석이며 공식 동등성이나 인증을 뜻하지 않는다.

| 참고 체계 | 원문의 구성 개념 | 연결 분야 | 자체 적용안 |
| --- | --- | --- | --- |
| [AI competency framework for students](https://www.unesco.org/en/articles/ai-competency-framework-students) | 인간 중심 사고와 AI 윤리 | F0.4, F0.6 | 검증과 인간의 판단, 사용 책임의 활동을 설계한다. |
| [AI competency framework for students](https://www.unesco.org/en/articles/ai-competency-framework-students) | AI 기술과 응용 | F0.1, F1 | 작동과 한계를 설명하고 목표에 따라 계산과 모델 원리를 보충한다. |
| [AI competency framework for students](https://www.unesco.org/en/articles/ai-competency-framework-students) | AI 시스템 설계 | F0.2, F0.5, T4 | 문제와 정보 흐름을 구조화하고 필요한 제작 모듈로 연결한다. |
| [AI competency framework for teachers](https://www.unesco.org/en/articles/ai-competency-framework-teachers) | 인간 중심 사고와 윤리 | F0.6 | 강사가 도구와 정보를 선택하고 학습자의 주도권과 책임을 보호한다. |
| [AI competency framework for teachers](https://www.unesco.org/en/articles/ai-competency-framework-teachers) | AI 교수법과 전문 학습 | F0 | 강사 준비와 수업 조정, 피드백과 자체 수업 검토의 참고로 쓴다. |
| [Empowering Learners for the Age of AI](https://www.oecd.org/content/dam/oecd/en/publications/reports/2026/06/empowering-learners-for-the-age-of-ai_2f8315e7/65cd27d4-en.pdf) | AI와의 상호작용 | F0.1, F0.4, F0.6 | 출력의 채택과 수정, 거절을 근거와 책임에 연결한다. |
| [Empowering Learners for the Age of AI](https://www.oecd.org/content/dam/oecd/en/publications/reports/2026/06/empowering-learners-for-the-age-of-ai_2f8315e7/65cd27d4-en.pdf) | AI를 활용한 창작 | F0.3, F2 | 협업과 수정, 필요한 도구의 제작을 조합한다. |
| [Empowering Learners for the Age of AI](https://www.oecd.org/content/dam/oecd/en/publications/reports/2026/06/empowering-learners-for-the-age-of-ai_2f8315e7/65cd27d4-en.pdf) | AI의 사용과 위임 관리 | F0.2, F0.3, F0.5, F0.6 | 문제 분해와 역할, 검사와 중단 조건을 정한다. |
| [Empowering Learners for the Age of AI](https://www.oecd.org/content/dam/oecd/en/publications/reports/2026/06/empowering-learners-for-the-age-of-ai_2f8315e7/65cd27d4-en.pdf) | AI 시스템의 이해와 개선 | F0.5, F1, T4, T5 | 정보 흐름과 시스템의 목적, 평가 기준을 목표에 맞게 연결한다. |
| [Guide to the Software Engineering Body of Knowledge v4.0a](https://ieeecs-media.computer.org/media/education/swebok/swebok-v4.pdf) | 요구와 설계, 테스트와 품질 | F2 | 기술 역량을 소프트웨어 전문 지식과 연결한다. 해당 지식 체계 자체를 학습자 성취로 인정하지 않는다. |

<a id="edu-ref-unesco-students"></a>

**[AI competency framework for students](https://www.unesco.org/en/articles/ai-competency-framework-students)**

UNESCO / Miao, Shiohira and Lao, 2024. 확인 범위: official_summary; 12개 역량, 네 영역과 Understand, Apply, Create 수준.

출처 확인: UNESCO 공식 발행 페이지에서 학생용 제목과 저자, 2024년 발행 및 수준 구분을 확인했다.

인간 중심 사고와 윤리, 기술 활용과 시스템 설계를 범용 역량의 참고로 삼는다.

적용 한계: 학교 교육의 공식 참고 체계다. F0 여섯 영역과 P1~P5는 자체 설계이며 공식 대응이나 성인 대상 효과 검증이 아니다.

<a id="edu-ref-unesco-teachers"></a>

**[AI competency framework for teachers](https://www.unesco.org/en/articles/ai-competency-framework-teachers)**

UNESCO / Miao and Cukurova, 2024. 확인 범위: official_summary; 15개 역량, 다섯 영역과 Acquire, Deepen, Create 수준.

출처 확인: UNESCO 공식 발행 페이지에서 교사용 제목과 저자, 2024년 발행 및 수준 구분을 확인했다.

교사의 AI 교수법과 전문 학습, 인간의 주도권을 강사 준비와 피드백 설계에 참고한다.

적용 한계: 학생용과 대상 및 수준 명칭이 다르다. 교사 자격 인증이나 본 수업의 효과를 검증한 자료가 아니다.

<a id="edu-ref-oecd-2026"></a>

**[Empowering Learners for the Age of AI](https://www.oecd.org/content/dam/oecd/en/publications/reports/2026/06/empowering-learners-for-the-age-of-ai_2f8315e7/65cd27d4-en.pdf)**

OECD / European Union, 2026. 확인 범위: selected_sections; PDF 10쪽의 영역 설명, PDF 27쪽의 Learner Expectations와 Figure 5. PDF 페이지는 1부터 시작한다..

출처 확인: OECD 공식 도메인의 2026 PDF 표지와 저작권 페이지, 학습자 기대 및 영역 도식을 확인했다.

AI 사용, 창작, 관리와 시스템 개선을 구분하고 진입 진단에 따라 학습 활동을 조절한다.

적용 한계: 초중등 교육 체계다. P1~P5나 성인 수업안을 공식 수준으로 환산하지 않는다.

<a id="edu-ref-backward"></a>

**[Where to Start: Backward Design](https://tll.mit.edu/teaching-resources/course-design/where-to-start-backward-design/)**

MIT Teaching + Learning Lab, 발행연도 미기재. 확인 범위: selected_sections; Backward design, Defining intended learning outcomes, Assessment.

출처 확인: MIT Teaching + Learning Lab이 직접 제공하는 수업 설계 지침이다. 원 이론의 인과 효과 연구로 취급하지 않는다.

목표 수행과 그 증거를 먼저 정한 뒤 학습 활동을 설계하는 순서를 참고한다.

적용 한계: 기관의 수업 설계 지침이다. 이 순서만으로 교육 효과가 보장된다는 인과 근거는 아니다.

<a id="edu-ref-cbe"></a>

**[What Is Competency-Based Education? An Updated Definition](https://files.eric.ed.gov/fulltext/ED604019.pdf)**

Levine and Patrick / Aurora Institute, 2019. 확인 범위: selected_sections; PDF 5, 6쪽의 해당 개념 및 문단. 개정 정의와 해설.

출처 확인: ERIC에 공개된 Aurora Institute 원 보고서의 제목과 Levine 및 Patrick 저자, 2019 정의를 대조했다.

학습시간보다 입증한 수행을 진급 판단에 사용하고 필요한 보충 기회를 설계한다.

적용 한계: 미국 K-12의 합의 정의다. 본 모듈이나 모든 연령의 효과를 검증한 실험이 아니다.

<a id="edu-ref-mastery"></a>

**[Effectiveness of Mastery Learning Programs: A Meta-Analysis](https://www.uky.edu/~gmswan3/575/kulik_kulik_Bangert-Drowns_1990.pdf)**

Kulik, Kulik and Bangert-Drowns, 1990. 확인 범위: selected_sections; PDF 1, 2쪽의 해당 개념 및 문단. 초록과 도입의 단위 평가 및 보충 설명.

출처 확인: Kentucky 대학 도메인의 원 논문 사본에서 저자, Review of Educational Research 60(2), 1990 및 DOI 10.3102/00346543060002265를 확인했다.

단위 진단과 보충 및 재평가를 고려할 근거가 있다. 절차와 맥락에 따라 효과와 소요 시간이 달랐다.

적용 한계: 과거 교과 연구의 종합이다. AI 문제 해결 교육의 효과, 필요한 반복 횟수나 통과점을 정해주지 않는다.

<a id="edu-ref-project"></a>

**[Assessing the Effect of Project-Based Learning on Science Learning in Elementary Schools](https://journals.sagepub.com/doi/abs/10.3102/00028312221129247)**

Krajcik and colleagues, 2023. 확인 범위: abstract_only; 출판사 Abstract; online 2022-11-02, issue 2023-02.

출처 확인: 출판사 SAGE에서 논문 제목과 저자, DOI 10.3102/00028312221129247 및 2022 online / 2023 issue를 확인했다. 본문은 제한돼 초록만 사용했다.

미국 초등 과학의 교육과정, 자료와 교사 지원을 묶은 개입을 무작위 군집 시험으로 평가했다.

적용 한계: 초록만 확인했다. 결과를 AI 수업이나 프로젝트 방식 자체의 보편적 효과로 확대하지 않는다.

<a id="edu-ref-problem"></a>

**[Problem-Based Learning: What and How Do Students Learn?](https://docdrop.org/static/drop-pdf/Hmelo-Silver2004-ZZaX8.pdf)**

Hmelo-Silver, 2004. 확인 범위: selected_sections; PDF 2쪽의 해당 개념 및 문단. PBL and Other Experiential Approaches 및 Discussion.

출처 확인: 외부 보관 사본의 표지에서 Hmelo-Silver, Educational Psychology Review 16(3), 2004, 235~266쪽을 확인했다. 호스트를 저자 기관으로 간주하지 않는다.

복잡한 문제, 스스로 찾을 학습 과제, 적용과 성찰을 연결하는 수업 구조를 참고한다.

적용 한계: 논문은 연구가 의료와 영재 교육에 치우친 한계도 지적한다. 초보자에게 안내 없는 문제만 제공할 근거로 쓰지 않는다.

<a id="edu-ref-experiential"></a>

**[What Is Experiential Learning?](https://experientiallearninginstitute.org/what-is-experiential-learning/)**

Institute for Experiential Learning, 발행연도 미기재. 확인 범위: selected_sections; Experiential Learning Cycle: 경험, 성찰, 개념화와 재시도.

출처 확인: 해당 Institute가 직접 제공하는 방법 설명이다. 원 저자 실험 논문이나 효과 연구로 취급하지 않는다.

실패 경험을 기록하고 원인을 설명한 뒤 조건을 바꿔 다시 시도하는 활동을 설계한다.

적용 한계: 방법 설명 자료다. 학습 유형 진단이나 개인별 고정 학습 스타일, 효과 보장을 도입하지 않는다.

<a id="edu-ref-formative"></a>

**[Developing the theory of formative assessment](https://www.bates.edu/research/files/2018/07/Black-Wiliam2009_Article_DevelopingTheTheoryOfFormative.pdf)**

Black and Wiliam, 2009. 확인 범위: selected_sections; PDF 5, 4쪽의 해당 개념 및 문단. 형성평가 정의 및 five key strategies.

출처 확인: Bates 보관 사본의 표지에서 Black 및 Wiliam, 2009, DOI 10.1007/s11092-008-9068-5를 확인했다.

수행 증거를 해석해 다음 학습 행동을 바꾸는 형성평가와 성공 기준 공유를 참고한다.

적용 한계: 이론과 연구를 연결한 분석이다. 퀴즈의 횟수만 늘리거나 점수를 매기는 것을 동일한 실천으로 보지 않는다.

<a id="edu-ref-scaffolding"></a>

**[The role of tutoring in problem solving](https://pauldowling.me/tmr/readings/Wood%2C%20Bruner%20%26%20Ross.pdf)**

Wood, Bruner and Ross, 1976. 확인 범위: selected_sections; PDF 2, 11쪽의 해당 개념 및 문단. 도입의 scaffolding 설명과 Recruitment 이후 튜터 기능.

출처 확인: 외부 보관 사본의 표지에서 Wood, Bruner 및 Ross, Journal of Child Psychology and Psychiatry 17, 1976, 89~100쪽을 확인했다.

학습자가 혼자 수행하기 어려운 부분의 지원을 조절하고 수행을 관찰하는 개념을 참고한다.

적용 한계: 유아의 블록 과제 관찰이다. 성인의 AI 과업에 같은 효과가 난다고 단정하지 않는다.

<a id="edu-ref-practice"></a>

**[The Role of Deliberate Practice in the Acquisition of Expert Performance](https://blogs.ischool.berkeley.edu/i225s14/files/2014/04/Ericsson-1993-article.pdf)**

Ericsson, Krampe and Tesch-Romer, 1993. 확인 범위: selected_sections; PDF 11, 1쪽의 해당 개념 및 문단. framework 도입 및 Study 1의 음악가 비교.

출처 확인: Berkeley 대학 수업 도메인의 사본에서 Ericsson, Krampe 및 Tesch-Romer, Psychological Review 100(3), 1993, 363~406쪽을 확인했다.

개선할 하위 기술을 좁히고 피드백을 받으며 집중 연습하는 발상을 참고한다.

적용 한계: 전문가와 장기간 연습에 관한 연구다. 짧은 반복 실습을 전문가 수준의 deliberate practice 검증으로 부르지 않는다.

<a id="edu-ref-feedback"></a>

**[The Power of Feedback](https://educate.au.dk/fileadmin/ingen_mappe_valgt/cesu-materiale/Hattie_and_Timperley_2007_The_power_of_feedback_2.pdf)**

Hattie and Timperley, 2007. 확인 범위: selected_sections; PDF 7, 11쪽의 해당 개념 및 문단. 피드백의 세 질문과 The Focus of Feedback.

출처 확인: Aarhus 대학 도메인의 사본에서 Hattie 및 Timperley, Review of Educational Research 77(1), 2007 및 DOI 10.3102/003465430298487를 확인했다.

목표와 현재 수행의 차이, 다음 행동을 과업과 과정의 수준에서 구체적으로 알려준다.

적용 한계: 피드백의 유형과 맥락에 따라 결과가 달랐다. 칭찬이나 모든 코칭의 효과를 일괄 보장하지 않는다.

<a id="edu-ref-transfer"></a>

**[How People Learn II: Learners, Contexts, and Cultures](https://www.nationalacademies.org/read/24783/chapter/5)**

National Academies of Sciences, Engineering, and Medicine, 2018. 확인 범위: selected_sections; Chapter 3, Integrating Types of Learning.

출처 확인: National Academies 공식 온라인 원문에서 2018 보고서 Chapter 3와 DOI 10.17226/24783을 확인했다.

기억과 전이에 필요한 경험을 구분하고 사례 비교와 성찰, 다른 맥락의 적용을 고려한다.

적용 한계: 위원회의 연구 종합이다. 이 모듈의 지연 평가 간격이나 다른 모든 과업으로의 전이를 입증하지 않는다.

<a id="edu-ref-swebok"></a>

**[Guide to the Software Engineering Body of Knowledge v4.0a](https://ieeecs-media.computer.org/media/education/swebok/swebok-v4.pdf)**

IEEE Computer Society / Washizaki, editor, 2026. 확인 범위: selected_sections; PDF 1, 6쪽의 해당 개념 및 문단. 표지와 Introduction 및 목차의 Knowledge Areas.

출처 확인: IEEE Computer Society 공식 PDF의 표지가 v4.0a, Released August 2026으로 표시돼 해당 version을 기록했다. 검색 결과의 과거 version 표기와 섞지 않는다.

요구, 설계, 테스트와 품질 등 F2의 역량과 소프트웨어 전문 지식을 연결하는 참고다.

적용 한계: 지식 체계와 수업 설계, 학습자의 독립 성취는 다르다. 과거 Stanford 수업의 근거로 소급하지 않는다.

## 수업 검토와 남은 확인

- 자료의 계산과 요구, 목표에서 활동 및 평가까지의 연결은 문서와 자동 검사로 확인한다.
- 강사와 실제 학습자를 대상으로 수업을 시행하지 않았다. 효과, 적정 시간, 평가자 일치도와 장기 전이는 아직 확인하지 않았다.
- 위 예시는 강사가 작성한 가상 답안이다. 실제 학습자의 결과나 실제 모델의 실행 로그가 아니다.

첫 시행에서는 활동별 실제 시간, 요청한 도움, 독립 과제의 오류와 지연 수행을 수집한다. 강사 두 명이 같은 익명 산출물을 독립 채점해 기준의 차이를 검토하고 수정한다. 단순 전후 변화와 수업의 인과 효과는 구분한다.
