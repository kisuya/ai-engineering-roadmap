# AI Education Roadmap

AI 엔지니어링은 모델이 데이터에서 배우는 원리와 그 모델로 서비스를 만드는 방법을 함께 다룹니다. 번역 서비스 하나에도 문장 쌍을 모으고, 모델을 훈련하고, 번역 품질과 응답 시간을 검증하는 일이 들어갑니다.

<a id="fields"></a><a id="전체-지도"></a>

![AI 엔지니어링 전체 지도. 공통 역량과 두 기반, 여섯 전문 트랙, 도메인과 모달리티](docs/resources/maps/learning-roadmap-594e6c1ea9ea.svg)

<a id="parts"></a><a id="분야별-학습"></a><a id="foundations"></a>

## F 공통 역량과 기반

**[F0 AI 문제 해결과 판단](docs/foundations/F0-ai-problem-solving.md)**<br>
풀 문제를 구체적으로 정하고, AI가 제안한 답을 근거와 대조합니다. 모든 트랙에서 쓰는 공통 역량입니다.

**[F1 AI와 계산의 기반](docs/foundations/F1-ai-computational.md)**<br>
벡터와 확률에서 출발해 모델이 예측을 만들고 오차를 줄이는 원리를 익힙니다.

**[F2 소프트웨어 엔지니어링](docs/foundations/F2-software-engineering.md)**<br>
요구사항을 명세로 옮기고 AI 도구와 함께 코드를 작성합니다. 테스트와 코드 리뷰로 변경 결과를 확인합니다.

<a id="tracks"></a><a id="learning-materials"></a><a id="pathways"></a><a id="역할별-과정"></a><a id="t1t6-분야별-자료"></a>

## T 전문 트랙

### [T1 Data & Knowledge](docs/tracks/T1-data-knowledge.md)

학습 데이터를 정제하고 문서를 색인합니다. 같은 질문에도 검색 방법에 따라 어떤 문서가 먼저 나오는지 비교합니다.<br>
[검색 인덱스와 순위화 실습](docs/tracks/T1-data-knowledge/T1.3-retrieval-knowledge.md#content-retrieval-ranking)

### [T2 Models & Training](docs/tracks/T2-models-training.md)

토크나이저와 Transformer를 구현합니다. 작은 언어 모델을 훈련하며 사전훈련과 미세조정의 차이를 익힙니다.<br>
[CS336 주차별 강의](docs/resources/courses/CS336-2026-spring.md#schedule), [과제 A1~A5](docs/resources/courses/CS336-2026-spring.md#assignments)

### [T3 AI Systems & Inference](docs/tracks/T3-systems-inference.md)

훈련 연산을 여러 GPU에 나누고, 추론 요청이 몰릴 때 응답 속도와 메모리 사용량이 어떻게 달라지는지 측정합니다.<br>
[추론 서비스 부하 측정과 장애 복구 실습](docs/tracks/T3-systems-inference.md#serving-lab)

### [T4 Applications & Agents](docs/tracks/T4-applications-agents.md)

RAG로 답변의 근거를 찾고, 도구를 호출해 여러 단계의 일을 처리하는 에이전트를 만듭니다.<br>
[CS329Z 주차별 강의](docs/resources/courses/CS329Z-2026-autumn.md#schedule), [HW1](docs/resources/courses/CS329Z-2026-autumn.md#hw1), [HW2](docs/resources/courses/CS329Z-2026-autumn.md#hw2), [학기 프로젝트](docs/resources/courses/CS329Z-2026-autumn.md#project)

### [T5 Evaluation & Trust](docs/tracks/T5-evaluation-trust.md)

좋은 답의 조건을 정하고 평가 사례와 채점 기준을 설계합니다. 모델을 바꿀 때마다 품질과 안전성을 검사하고 실패 원인을 분석합니다.<br>
[에이전트 평가와 실패 분석 실습](docs/tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#content-agent-evaluation)

### [T6 AI Product & Transformation](docs/tracks/T6-product-transformation.md)

사용자의 업무를 관찰해 AI가 도울 부분을 찾습니다. 프로토타입을 기존 작업 방식과 비교해 시간과 비용, 오류가 얼마나 달라졌는지 판단합니다.<br>
[AI 도구의 업무 효과 비교와 프로토타입 검증 실습](docs/tracks/T6-product-transformation.md#applied-ai-lab)

<a id="connections"></a>

### 트랙 사이의 연결

문서 도우미를 만들 때 T4의 앱은 T1의 검색 색인과 T3의 추론 API를 사용합니다. 각 트랙은 독립적으로 공부할 수 있고, 화살표는 트랙 사이에 자료와 기능이 전달되는 방향을 나타냅니다.

![여섯 전문 트랙 사이에서 오가는 훈련 데이터, 검색 자료, 모델, 추론 API, 평가 방법과 제품 요구](docs/resources/maps/track-connections.svg)

## 적용 분야

하나의 문제를 **어디에 AI를 쓰는가**와 **어떤 데이터를 다루는가**라는 두 관점에서 볼 수 있습니다. 예를 들어 제조 현장의 외관 검사는 도메인으로 보면 제조업이고, 모달리티로 보면 이미지입니다.

<a id="domains"></a>

### 도메인

- 소프트웨어 개발에서 [모델 호출과 문서 인용 오류 재현하기](docs/applications/domains/software-engineering.md)
- 기업 업무에서 [승인과 예외 처리까지 포함한 업무 시간 계산하기](docs/applications/domains/enterprise-ai.md)
- 의료 기록을 [환자와 시점별로 나눠 데이터 누출 찾기](docs/applications/domains/healthcare.md)
- 과학 연구에서 [실험 기록으로 에이전트의 결론 검토하기](docs/applications/domains/scientific-research.md)
- 로봇의 [목표 도달 여부와 이동 경로 점검하기](docs/applications/domains/robotics.md)
- 직무 교육에서 [피드백을 받은 뒤 새 과제를 혼자 풀 수 있는지 확인하기](docs/applications/domains/education.md)
- 금융 문서의 [수치와 기간, 단위로 답변 검산하기](docs/applications/domains/finance.md)
- 법률 문서의 [버전과 예외 조항을 대조해 인용 검토하기](docs/applications/domains/legal.md)
- 제조 검사에서 [임계값에 따른 불량 누락과 재검 비교하기](docs/applications/domains/manufacturing.md)
- 다른 산업에 [숙박 예약 변경 사례 적용하기](docs/applications/domains/other-industries.md)

<a id="modalities"></a>

### 모달리티

- 텍스트를 [두 어휘로 나눠 토큰 수 비교하기](docs/applications/modalities/language.md)
- 이미지를 [패치로 나누고 위치 확인하기](docs/applications/modalities/vision.md)
- 영상의 [프레임 순서와 간격으로 움직임 읽기](docs/applications/modalities/video.md)
- 음성 인식 결과에서 [단어 오류율과 의미 변화 비교하기](docs/applications/modalities/audio.md)
- 멀티모달 모델에서 [이미지와 설명 문장이 어긋난 사례 찾기](docs/applications/modalities/multimodal.md)
- 그래프에서 [간선의 방향을 따라 연결된 개체 찾기](docs/applications/modalities/graph.md)
- 공간 데이터에서 [3차원 점이 이미지에 나타나는 위치 계산하기](docs/applications/modalities/spatial.md)

<a id="참고-자료"></a>

## 학습 자료

각 분야에서 세부 영역을 열면 개념과 실습, 기술별 선수지식을 함께 볼 수 있습니다. 과목별로 읽으려면 [Stanford 강의별 실러버스와 과제 원문](docs/resources/courses/README.md)을 참고하세요.
