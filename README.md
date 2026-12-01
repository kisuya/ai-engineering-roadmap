# AI Education Roadmap

모델의 원리와 소프트웨어 개발을 바탕으로 AI 엔지니어링의 여섯 분야를 공부합니다. 각 분야에서 학습 주제와 강의 원문을 볼 수 있습니다.

<a id="parts"></a><a id="분야별-학습"></a><a id="foundations"></a>

## F 공통 역량과 기반

- **[F0 AI 문제 해결과 판단](docs/foundations/F0-ai-problem-solving.md)** 어떤 문제를 AI에 맡길지 정하고, 답을 검증할 근거와 기준을 세웁니다.
- **[F1 AI와 계산의 기반](docs/foundations/F1-ai-computational.md)** 벡터, 확률, 미분을 바탕으로 모델의 예측과 훈련 원리를 익힙니다.
- **[F2 소프트웨어 엔지니어링](docs/foundations/F2-software-engineering.md)** 요구사항을 명세로 옮기고 AI 도구로 작성한 코드를 테스트하고 검토합니다.

<a id="tracks"></a><a id="learning-materials"></a><a id="pathways"></a><a id="역할별-과정"></a><a id="t1t6-분야별-자료"></a>

## T 전문 트랙

- <a id="t1-data--knowledge"></a>**[T1 Data & Knowledge](docs/tracks/T1-data-knowledge.md)** 훈련 데이터를 정제하고, 질문에 맞는 문서를 찾을 검색 색인을 만듭니다.
- <a id="t2-models--training"></a>**[T2 Models & Training](docs/tracks/T2-models-training.md)** Transformer를 구현하고, 사전훈련한 모델을 목적에 맞게 미세조정합니다.
- <a id="t3-ai-systems--inference"></a>**[T3 AI Systems & Inference](docs/tracks/T3-systems-inference.md)** 훈련 연산을 여러 GPU에 나누고 추론 서비스의 지연 시간과 메모리 사용량을 줄입니다.
- <a id="t4-applications--agents"></a>**[T4 Applications & Agents](docs/tracks/T4-applications-agents.md)** RAG로 근거를 찾아 답하는 앱과 도구를 호출해 작업을 수행하는 에이전트를 만듭니다.
- <a id="t5-evaluation--trust"></a>**[T5 Evaluation & Trust](docs/tracks/T5-evaluation-trust.md)** 평가 사례와 채점 기준을 설계하고 모델의 성능, 안전성, 실패 원인을 분석합니다.
- <a id="t6-ai-product--transformation"></a>**[T6 AI Product & Transformation](docs/tracks/T6-product-transformation.md)** 사용자 문제를 제품으로 풀고 도입 전후의 시간, 비용, 오류를 비교합니다.

<a id="fields"></a><a id="전체-지도"></a><a id="connections"></a><a id="트랙-사이의-연결"></a>

<details>
<summary>전체 지도와 트랙 사이의 연결</summary>

![공통 역량 F0, 나란한 두 기반 F1과 F2, 여섯 전문 트랙, 도메인과 모달리티](docs/resources/maps/learning-roadmap-594e6c1ea9ea.svg)

트랙은 각각 독립적으로 공부할 수 있습니다. 예를 들어 문서 검색 앱(T4)은 T1의 검색 색인과 T3의 추론 API를 사용합니다. 아래 화살표는 이렇게 트랙 사이에서 오가는 자료와 기능을 나타냅니다.

![훈련 데이터, 모델, 추론 API, 검색 자료, 평가 방법과 제품 요구가 트랙 사이에서 전달되는 방향](docs/resources/maps/track-connections.svg)

</details>

## 적용 분야

<a id="domains"></a><a id="도메인"></a>

**도메인**은 AI를 적용할 업무나 산업입니다.<br>
[소프트웨어 개발](docs/applications/domains/software-engineering.md), [기업 업무](docs/applications/domains/enterprise-ai.md), [의료](docs/applications/domains/healthcare.md), [과학 연구](docs/applications/domains/scientific-research.md), [로보틱스](docs/applications/domains/robotics.md), [교육](docs/applications/domains/education.md), [금융](docs/applications/domains/finance.md), [법률](docs/applications/domains/legal.md), [제조](docs/applications/domains/manufacturing.md), [기타 산업](docs/applications/domains/other-industries.md)

<a id="modalities"></a><a id="모달리티"></a>

**모달리티**는 모델이 다루는 데이터의 형태입니다.<br>
[언어](docs/applications/modalities/language.md), [이미지](docs/applications/modalities/vision.md), [영상](docs/applications/modalities/video.md), [음성](docs/applications/modalities/audio.md), [멀티모달](docs/applications/modalities/multimodal.md), [그래프](docs/applications/modalities/graph.md), [공간 데이터](docs/applications/modalities/spatial.md)

<a id="참고-자료"></a><a id="학습-자료"></a>

## Stanford 강의 자료

- **CS336 Language Modeling from Scratch** (2026년 봄) [주차별 강의](docs/resources/courses/CS336-2026-spring.md#schedule), [과제 A1~A5](docs/resources/courses/CS336-2026-spring.md#assignments)
- **CS329Z Engineering AI Agents** (2026년 가을) [주차별 강의](docs/resources/courses/CS329Z-2026-autumn.md#schedule), [HW1](docs/resources/courses/CS329Z-2026-autumn.md#hw1), [HW2](docs/resources/courses/CS329Z-2026-autumn.md#hw2), [학기 프로젝트](docs/resources/courses/CS329Z-2026-autumn.md#project)

[전체 강의의 실러버스와 과제 원문](docs/resources/courses/README.md)
