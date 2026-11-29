# AI Education Roadmap

이 로드맵은 데이터 준비와 모델 훈련부터 서비스 운영과 업무 적용까지 AI 엔지니어링을 여섯 분야로 나누어 다룹니다. [T2 Models & Training](docs/tracks/T2-models-training.md)에서는 작은 언어 모델을 직접 훈련하고, [T4 Applications & Agents](docs/tracks/T4-applications-agents.md)에서는 문서를 검색하고 도구를 호출하는 에이전트를 만듭니다.

<a id="fields"></a>

## 전체 지도

![F0 공통 역량, F1과 F2의 두 기반, 여섯 전문 트랙, 도메인과 모달리티의 두 적용 축](docs/resources/maps/learning-roadmap-594e6c1ea9ea.svg)

<a id="connections"></a>

## 트랙 사이의 연결

![전문 트랙 사이의 자료와 기능 전달](docs/resources/maps/track-connections.svg)

각 트랙은 따로 공부할 수 있습니다. 화살표는 자료와 기능이 전달되는 방향입니다. 예를 들어 T4에서 문서 도우미를 만들 때 T1의 검색 결과와 T3의 추론 API를 함께 쓸 수 있습니다.

<a id="parts"></a>
<a id="분야별-학습"></a>
<a id="foundations"></a>

## F 공통 역량과 기반

F0는 모든 분야에서 쓰는 공통 역량입니다. F1과 F2는 각각 모델의 원리와 소프트웨어 개발을 다루는 두 기반입니다.

- [F0 AI 문제 해결과 판단](docs/foundations/F0-ai-problem-solving.md): 문제 정의, 근거 확인과 결과 검증
- [F1 AI와 계산의 기반](docs/foundations/F1-ai-computational.md): 수학과 통계, 알고리즘과 모델 원리
- [F2 소프트웨어 엔지니어링](docs/foundations/F2-software-engineering.md): 설계와 명세, AI 도구를 활용한 개발과 검증

<a id="tracks"></a>
<a id="learning-materials"></a>
<a id="pathways"></a>
<a id="역할별-과정"></a>
<a id="t1t6-분야별-자료"></a>

## T 전문 트랙

| 트랙 | 배우는 내용 | 강의와 실습 |
| --- | --- | --- |
| [T1 Data & Knowledge](docs/tracks/T1-data-knowledge.md) | 데이터 정제, 문서 색인과 검색 | [검색 인덱스와 순위화](docs/resources/topics.md#content-retrieval-ranking) |
| [T2 Models & Training](docs/tracks/T2-models-training.md) | 모델 구조, 사전훈련과 미세조정 | CS336 [주차별 강의](docs/resources/courses/CS336-2026-spring.md#schedule), [다섯 과제](docs/resources/courses/CS336-2026-spring.md#assignments) |
| [T3 AI Systems & Inference](docs/tracks/T3-systems-inference.md) | 분산 훈련, 추론 서빙과 성능 최적화 | [추론 서비스 부하 측정과 장애 복구](docs/tracks/T3-systems-inference.md#serving-lab) |
| [T4 Applications & Agents](docs/tracks/T4-applications-agents.md) | 모델 API, RAG, 도구 호출과 에이전트 | CS329Z [주차별 강의](docs/resources/courses/CS329Z-2026-autumn.md#schedule), [HW1](docs/resources/courses/CS329Z-2026-autumn.md#hw1), [HW2](docs/resources/courses/CS329Z-2026-autumn.md#hw2), [학기 프로젝트](docs/resources/courses/CS329Z-2026-autumn.md#project) |
| [T5 Evaluation & Trust](docs/tracks/T5-evaluation-trust.md) | 평가 설계, 품질보증, 안전성과 보안 검증 | [에이전트 평가와 실패 분석](docs/resources/topics.md#content-agent-evaluation) |
| [T6 AI Product & Transformation](docs/tracks/T6-product-transformation.md) | 사용자 문제, 제품 개발과 업무 전환 | [AI 도구의 업무 효과 비교와 프로토타입 검증](docs/tracks/T6-product-transformation.md#applied-ai-lab) |

## 적용 분야

<a id="domains"></a>

### 도메인

AI를 적용하는 업무와 산업, 연구 환경에 따라 실습을 모았습니다.

- [Software Engineering](docs/applications/domains/software-engineering.md) 모델 호출 오류와 잘못된 문서 인용을 테스트로 찾아 수정한다.
- [Enterprise AI / AX](docs/applications/domains/enterprise-ai.md) 승인과 예외 처리를 포함해 업무 시간이 얼마나 줄었는지 계산한다.
- [Healthcare](docs/applications/domains/healthcare.md) 전자의무기록을 환자와 시점별로 나눠 평가 데이터의 누출을 찾는다.
- [Scientific Research](docs/applications/domains/scientific-research.md) 실험 설정과 실행 기록으로 연구 보조 에이전트의 결론을 검토한다.
- [Robotics](docs/applications/domains/robotics.md) 이동 기록에서 목표 도달과 경로 제약을 따로 판정한다.
- [Education](docs/applications/domains/education.md) 직무 과제의 피드백을 채점하고 새 사례에서 독립 수행을 확인한다.
- [Finance](docs/applications/domains/finance.md) 재무 표의 수치와 기간, 단위를 대조해 답변을 검산한다.
- [Legal](docs/applications/domains/legal.md) 문서 버전과 예외 조항을 확인해 인용이 주장을 뒷받침하는지 판단한다.
- [Manufacturing](docs/applications/domains/manufacturing.md) 외관 검사의 임계값에 따라 불량 누락과 정상 제품 재검을 비교한다.
- [Other Industries](docs/applications/domains/other-industries.md) 숙박 예약 변경 사례를 다른 산업의 업무로 옮겨 본다.

<a id="modalities"></a>

### 모달리티

AI가 다루는 데이터의 유형과 표현 방식입니다. 같은 제조 검사라도 사진 속 결함의 위치는 이미지로, 장비와 공정의 연결은 그래프로 표현할 수 있습니다.

- [Language / NLP](docs/applications/modalities/language.md) 같은 글을 서로 다른 어휘로 나눠 토큰 수와 문맥 길이를 비교한다.
- [Vision / Image](docs/applications/modalities/vision.md) 픽셀을 패치로 나누고 이미지 안의 위치 정보를 확인한다.
- [Video](docs/applications/modalities/video.md) 프레임 순서와 간격으로 움직임의 방향과 불연속을 찾는다.
- [Speech / Audio](docs/applications/modalities/audio.md) 기준 전사와 인식 전사를 맞춰 단어 오류율과 의미 변화를 비교한다.
- [Multimodal](docs/applications/modalities/multimodal.md) 이미지와 텍스트의 유사도에서 색이나 속성이 다른 오답을 찾는다.
- [Graph / Knowledge](docs/applications/modalities/graph.md) 개체 ID와 간선의 방향을 보존해 두 단계의 관계를 조회한다.
- [Spatial / Embodied](docs/applications/modalities/spatial.md) 카메라 좌표와 깊이로 3차원 점이 이미지에 나타나는 위치를 계산한다.

<a id="참고-자료"></a>

## 학습 자료

- [주제별 설명과 실습](docs/resources/topics.md)
- [기술별 정의와 구현 선수지식](docs/resources/technology-catalog.md)
- [강의별 실러버스와 과제 원문](docs/resources/courses/README.md)
