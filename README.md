# AI Education Roadmap

AI의 기초부터 모델과 시스템 개발, 실제 업무 적용까지 필요한 기술을 한눈에 보고 공부할 수 있는 로드맵입니다.

<a id="learning-materials"></a>

- [역할별 과정](docs/pathways/README.md): 여러 트랙을 조합한 학습 흐름과 프로젝트
- [주제별 설명과 실습](docs/topics/README.md): 개념과 예제, 실습과 확인 기준
- [기술별 참고](docs/topics/TECHNOLOGY_CATALOG.md): 기술의 정의와 분류, 구현 선수지식과 참고 강의

<a id="fields"></a>

## 전체 지도

![AI 교육의 전체 구조: 두 기반, 여섯 전문 분야, 공통 품질 요건과 두 적용 축](docs/assets/learning-roadmap-88d475957df1.svg)

[지도 크게 보기](docs/assets/learning-roadmap-88d475957df1.svg)

<a id="connections"></a>

## 트랙 사이의 연결

![전문 트랙 사이의 자료와 기능 전달](docs/assets/track-connections.svg)

[연결 지도 크게 보기](docs/assets/track-connections.svg)

화살표는 자료와 기능이 전달되는 방향입니다. 수강 순서나 필수 선수관계를 뜻하지 않습니다. 모델 API와 검색 자료를 쓰는 앱은 사전훈련 구현 없이도 만들 수 있습니다.

<a id="parts"></a>

## 분야별 학습

<a id="foundations"></a>

### F 공통 역량과 기반

F0는 전반에 쓰이는 공통 역량이며, F1과 F2는 동등한 두 기반입니다.

- [F0 AI 문제 해결과 판단](docs/foundations/ai-problem-solving.md): 문제 정의, 근거 확인과 결과 검증
- [F1 AI와 계산의 기반](docs/foundations/ai-computational.md): 수학과 통계, 알고리즘과 모델 원리
- [F2 소프트웨어 엔지니어링](docs/foundations/software-engineering.md): 설계와 명세, AI 도구를 활용한 개발과 검증

<a id="pathways"></a>

<a id="tracks"></a>

### T 전문 트랙

- [T1 Data & Knowledge](docs/tracks/data-knowledge.md): 데이터 준비, 저장과 검색
- [T2 Models & Training](docs/tracks/models-training.md): 모델 구조, 사전훈련과 미세조정
- [T3 AI Systems & Inference](docs/tracks/systems-inference.md): 훈련 시스템, 추론 서빙과 성능 최적화
- [T4 Applications & Agents](docs/tracks/applications-agents.md): 모델 API, RAG, 도구와 에이전트
- [T5 Evaluation & Trust](docs/tracks/evaluation-trust.md): 평가 방법, 안전성과 보안 검증
- [T6 AI Product & Transformation](docs/tracks/product-transformation.md): 사용자 문제, 제품 개발과 업무 전환

<a id="quality"></a>

### Q 공통 품질 요건

각 분야의 구현과 운영에 적용하는 공통 기준입니다.

- [Q1 Evaluation & Reliability](docs/quality/evaluation-reliability.md): 성능과 품질 측정, 회귀 검사와 수용 기준
- [Q2 Security & Identity](docs/quality/security-identity.md): 신원과 권한, 비신뢰 입력과 도구 실행 경계
- [Q3 Observability & Operations](docs/quality/observability-operations.md): 실행 추적, 장애 대응과 재시도, 복구
- [Q4 Data Governance](docs/quality/data-governance.md): 데이터 원천과 접근, 보존과 삭제, 감사
- [Q5 AI Economics](docs/quality/ai-economics.md): 토큰과 GPU, 요청 비용 및 사업 가치
- [Q6 Human-AI Operations](docs/quality/human-ai-operations.md): 사람의 승인과 이관, 책임과 업무 변경

<a id="domains"></a>

### 도메인

AI를 적용하는 업무와 산업, 연구 환경입니다.

- [Software Engineering](docs/domains/software-engineering.md): AI를 활용한 소프트웨어 개발과 Coding Agent
- [Enterprise AI / AX](docs/domains/enterprise-ai.md): 기업의 AI 도입과 업무 및 조직 전환
- [Healthcare](docs/domains/healthcare.md): 의료 적용의 임상 맥락과 제약조건
- [Scientific Research](docs/domains/scientific-research.md): 과학 연구에서의 AI 활용 (학습 자료 미제공)
- [Robotics](docs/domains/robotics.md): 물리 시스템의 동역학과 제어
- [Education](docs/domains/education.md): 교육과 학습 지원에서의 AI 활용 (학습 자료 미제공)
- [Finance](docs/domains/finance.md): 금융 업무에서의 AI 활용 (학습 자료 미제공)
- [Legal](docs/domains/legal.md): 법률 업무에서의 AI 활용 (학습 자료 미제공)
- [Manufacturing](docs/domains/manufacturing.md): 제조 현장에서의 AI 활용 (학습 자료 미제공)
- [Other Industries](docs/domains/other-industries.md): 그 밖의 산업별 AI 적용 (학습 자료 미제공)

<a id="modalities"></a>

### 모달리티

AI가 다루는 데이터의 유형과 표현 방식입니다.

- [Language / NLP](docs/modalities/language.md): 텍스트와 언어의 표현 및 처리
- [Vision / Image](docs/modalities/vision.md): 이미지의 표현과 인식, 생성
- [Video](docs/modalities/video.md): 영상의 시간적 변화와 생성
- [Speech / Audio](docs/modalities/audio.md): 음성과 오디오의 표현 및 처리
- [Multimodal](docs/modalities/multimodal.md): 여러 데이터 유형의 결합과 정렬
- [Graph / Knowledge](docs/modalities/graph.md): 개체와 관계, 그래프 기반 지식 표현
- [Spatial / Embodied](docs/modalities/spatial.md): 공간과 물리 환경, 관측과 행동
