# AI Education Roadmap

AI의 기초부터 모델과 시스템 개발, 실제 업무 적용까지 필요한 기술을 한눈에 보고 공부할 수 있는 로드맵입니다.

[공통 역량과 기반](#foundations) / [전문 트랙](#tracks) / [도메인](#domains) / [모달리티](#modalities)

<a id="learning-materials"></a>

<a id="pathways"></a>

- [역할별 과정](docs/pathways/README.md): 여러 트랙을 조합한 학습 흐름과 프로젝트
- [주제별 설명과 실습](docs/topics/README.md): 개념과 예제, 실습과 확인 기준
- [기술별 참고](docs/topics/TECHNOLOGY_CATALOG.md): 기술의 정의와 분류, 구현 선수지식과 참고 강의
- [강의별 자료](docs/courses/README.md)에서 학기별 강의계획과 과제 원문을 볼 수 있습니다.

<a id="fields"></a>

## 전체 지도

![F0 공통 역량, F1과 F2의 두 기반, 여섯 전문 트랙, 도메인과 모달리티의 두 적용 축](docs/assets/learning-roadmap-594e6c1ea9ea.svg)

<a id="connections"></a>

## 트랙 사이의 연결

![전문 트랙 사이의 자료와 기능 전달](docs/assets/track-connections.svg)

화살표는 자료와 기능이 전달되는 방향입니다. 수강 순서나 필수 선수관계를 뜻하지 않습니다. 모델 API와 검색 자료를 쓰는 앱은 사전훈련 구현 없이도 만들 수 있습니다.

<a id="parts"></a>

## 분야별 학습

<a id="foundations"></a>

### F 공통 역량과 기반

F0는 전반에 쓰이는 공통 역량이며, F1과 F2는 동등한 두 기반입니다.

- [F0 AI 문제 해결과 판단](docs/foundations/F0-ai-problem-solving.md): 문제 정의, 근거 확인과 결과 검증
- [F1 AI와 계산의 기반](docs/foundations/F1-ai-computational.md): 수학과 통계, 알고리즘과 모델 원리
- [F2 소프트웨어 엔지니어링](docs/foundations/F2-software-engineering.md): 설계와 명세, AI 도구를 활용한 개발과 검증

<a id="tracks"></a>

### T 전문 트랙

- [T1 Data & Knowledge](docs/tracks/T1-data-knowledge.md): 데이터 준비, 저장과 검색
- [T2 Models & Training](docs/tracks/T2-models-training.md): 모델 구조, 사전훈련과 미세조정
- [T3 AI Systems & Inference](docs/tracks/T3-systems-inference.md): 훈련 시스템, 추론 서빙과 성능 최적화
- [T4 Applications & Agents](docs/tracks/T4-applications-agents.md): 모델 API, RAG, 도구와 에이전트
- [T5 Evaluation & Trust](docs/tracks/T5-evaluation-trust.md): 평가 설계, 테스트와 품질보증, 안전성과 보안 검증
- [T6 AI Product & Transformation](docs/tracks/T6-product-transformation.md): 사용자 문제, 제품 개발과 업무 전환

<a id="domains"></a>

### 도메인

AI를 적용하는 업무와 산업, 연구 환경입니다. 각 분야에서 어떤 트랙의 기술을 쓰는지 살펴보고, 실제 업무를 본뜬 과제를 연습합니다.

- [Software Engineering](docs/domains/software-engineering.md) 모델 호출 오류와 잘못된 문서 인용을 테스트로 찾아 수정한다.
- [Enterprise AI / AX](docs/domains/enterprise-ai.md) 승인과 예외 처리를 포함해 업무 시간이 얼마나 줄었는지 계산한다.
- [Healthcare](docs/domains/healthcare.md) 전자의무기록을 환자와 시점별로 나눠 평가 데이터의 누출을 찾는다.
- [Scientific Research](docs/domains/scientific-research.md) 실험 설정과 실행 기록으로 연구 보조 에이전트의 결론을 검토한다.
- [Robotics](docs/domains/robotics.md) 이동 기록에서 목표 도달과 경로 제약을 따로 판정한다.
- [Education](docs/domains/education.md) 직무 과제의 피드백을 채점하고 새 사례에서 독립 수행을 확인한다.
- [Finance](docs/domains/finance.md) 재무 표의 수치와 기간, 단위를 대조해 답변을 검산한다.
- [Legal](docs/domains/legal.md) 문서 버전과 예외 조항을 확인해 인용이 주장을 뒷받침하는지 판단한다.
- [Manufacturing](docs/domains/manufacturing.md) 외관 검사의 임계값에 따라 불량 누락과 정상 제품 재검을 비교한다.
- [Other Industries](docs/domains/other-industries.md) 숙박 예약 변경 사례를 다른 산업의 업무로 옮겨 본다.

<a id="modalities"></a>

### 모달리티

AI가 다루는 데이터의 유형과 표현 방식입니다. 같은 제조 검사라도 사진 속 결함의 위치는 이미지로, 장비와 공정의 연결은 그래프로 표현할 수 있습니다.

- [Language / NLP](docs/modalities/language.md) 같은 글을 서로 다른 어휘로 나눠 토큰 수와 문맥 길이를 비교한다.
- [Vision / Image](docs/modalities/vision.md) 픽셀을 패치로 나누고 이미지 안의 위치 정보를 확인한다.
- [Video](docs/modalities/video.md) 프레임 순서와 간격으로 움직임의 방향과 불연속을 찾는다.
- [Speech / Audio](docs/modalities/audio.md) 기준 전사와 인식 전사를 맞춰 단어 오류율과 의미 변화를 비교한다.
- [Multimodal](docs/modalities/multimodal.md) 이미지와 텍스트의 유사도에서 색이나 속성이 다른 오답을 찾는다.
- [Graph / Knowledge](docs/modalities/graph.md) 개체 ID와 간선의 방향을 보존해 두 단계의 관계를 조회한다.
- [Spatial / Embodied](docs/modalities/spatial.md) 카메라 좌표와 깊이로 3차원 점이 이미지에 나타나는 위치를 계산한다.
