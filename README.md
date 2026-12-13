# AI Engineering

<a id="ai-engineering-roadmap"></a><a id="ai-education-roadmap"></a>

작은 언어 모델의 훈련부터 문서 검색, 에이전트 설계와 평가까지 다루는 AI 엔지니어링 교과서입니다.

> **새 규정을 찾고도 왜 예전 금액을 알려 줄까요?**<br>
> [24장](docs/book/06-retrieval.md#ch24)에서 출장비 규정의 검색 순위를 계산합니다.<br>
> [25장](docs/book/06-retrieval.md#ch25)에서 모델이 실제로 읽은 문서를 확인합니다.

<a id="fields"></a><a id="전체-지도"></a>

<p align="center">
<picture>
  <source media="(max-width: 620px)" srcset="docs/resources/maps/book-mobile.svg">
  <img src="docs/resources/maps/book.svg" alt="1부에서 문제를 정의합니다. 모델을 다루는 2부 원리, 3부 훈련, 4부 추론과 서비스를 만드는 5부 소프트웨어, 6부 검색, 7부 에이전트가 8부 평가와 제품 검증으로 이어집니다.">
</picture>
</p>

**[수업 예시](docs/resources/courses/reading-plans.md)**<br>
[RAG 2시간](docs/resources/courses/reading-plans.md#rag), [언어 모델 1일](docs/resources/courses/reading-plans.md#model), [에이전트 3일](docs/resources/courses/reading-plans.md#agents), [검색 세미나](docs/resources/courses/reading-plans.md#seminar)

<a id="parts"></a><a id="분야별-학습"></a><a id="foundations"></a><a id="f-공통-역량과-기반"></a>

## 1부 AI로 풀 문제와 판단

- <a id="f0-ai-문제-해결과-판단"></a><a id="f01-ai-이해"></a><a id="f03-ai와의-협업"></a>[1장 예측과 생성, AI에 맡길 일](docs/book/01-problems.md#ch01)
- <a id="f02-문제-정의"></a><a id="t61-opportunity--discovery"></a>[2장 사용자의 문제와 성공 기준](docs/book/01-problems.md#ch02)
- <a id="f04-근거-검증과-판단"></a>[3장 주장과 근거의 대조](docs/book/01-problems.md#ch03)
- <a id="f05-시스템-사고"></a><a id="f06-책임-있는-ai-활용"></a>[4장 자동화의 경계와 결정권](docs/book/01-problems.md#ch04)

## 2부 모델이 배우는 원리

- <a id="f1-ai와-계산의-기반"></a><a id="f11-수학과-통계"></a>[5장 확률, 관측과 불확실성](docs/book/02-learning.md#ch05)
- <a id="f15-통계적-학습과-모델-선택"></a>[6장 회귀, 분류와 모델 선택](docs/book/02-learning.md#ch06)
- <a id="f13-머신러닝과-신경망-기초"></a><a id="f13-신경망과-언어-모델"></a>[7장 신경망의 계산과 최적화](docs/book/02-learning.md#ch07)
- <a id="f12-알고리즘과-인공지능"></a>[8장 탐색과 순차적 의사결정](docs/book/02-learning.md#ch08)

<a id="tracks"></a><a id="t-전문-트랙"></a><a id="t1t6-분야별-자료"></a>

## 3부 모델 설계와 훈련

- <a id="t11-data-lifecycle--quality"></a>[9장 훈련 말뭉치와 평가셋 오염](docs/book/03-models.md#ch09)
- <a id="t2-models--training"></a><a id="t21-model-architectures"></a>[10장 토큰에서 Transformer까지](docs/book/03-models.md#ch10)
- <a id="t22-pretraining--optimization"></a><a id="t23-adaptation--alignment"></a><a id="t23-fine-tuning--distillation"></a><a id="t25-alignment--reasoning"></a>[11장 사전훈련, 미세조정과 선호 학습](docs/book/03-models.md#ch11)
- <a id="f14-수치해석"></a><a id="t26-generative-modeling"></a>[12장 생성 모델과 샘플링](docs/book/03-models.md#ch12)
- <a id="t24-modality-specific-models"></a>[13장 이미지, 음성과 그래프의 표현](docs/book/03-models.md#ch13)

**Stanford CS336**　2026년 봄 [주차별 강의](docs/resources/courses/CS336-2026-spring.md#schedule)와 [다섯 과제](docs/resources/courses/CS336-2026-spring.md#assignments)

## 4부 AI 시스템과 추론

- <a id="t3-ai-systems--inference"></a><a id="t31-compute--training-systems"></a><a id="t33-kernels--compression"></a><a id="t33-gpu-kernels--compilers"></a>[14장 GPU 병목과 분산 훈련](docs/book/04-systems.md#ch14)
- <a id="t35-quantization--model-compression"></a>[15장 양자화와 모델 압축](docs/book/04-systems.md#ch15)
- <a id="t32-serving--decoding"></a>[16장 토큰 생성과 추론 서빙](docs/book/04-systems.md#ch16)
- <a id="t34-infrastructure--operations"></a>[17장 용량 계획, 장애 복구와 비용](docs/book/04-systems.md#ch17)

## 5부 소프트웨어와 데이터

- <a id="f2-소프트웨어-엔지니어링"></a><a id="f21-프로그래밍-기초"></a>[18장 재현 가능한 프로그램](docs/book/05-software.md#ch18)
- <a id="f22-소프트웨어-아키텍처와-설계"></a><a id="f23-요구사항과-명세"></a>[19장 요구사항, 인터페이스와 권한](docs/book/05-software.md#ch19)
- <a id="f26-테스트와-검증"></a><a id="f27-코드-리뷰와-품질"></a><a id="f28-devops와-cicd"></a>[20장 테스트, 코드 리뷰와 배포](docs/book/05-software.md#ch20)
- <a id="f24-ai-기반-개발"></a><a id="f25-코딩-에이전트-활용"></a><a id="f29-개발-자동화와-피드백"></a>[21장 AI와 함께 개발하기](docs/book/05-software.md#ch21)
- <a id="t1-data--knowledge"></a><a id="t12-storage--pipelines"></a>[22장 데이터 파이프라인과 버전 추적](docs/book/05-software.md#ch22)

## 6부 검색과 근거 기반 응답

- <a id="t4-applications--agents"></a><a id="t41-ai-application-engineering"></a>[23장 모델 API와 응답 검증](docs/book/06-retrieval.md#ch23)
- <a id="t13-retrieval--knowledge"></a><a id="t13-information-retrieval"></a>[24장 문서 색인과 검색 순위](docs/book/06-retrieval.md#ch24)
- <a id="t42-knowledge-applications"></a>[25장 RAG에서 오답의 원인 찾기](docs/book/06-retrieval.md#ch25)
- <a id="t14-knowledge-representation--querying"></a>[26장 표와 지식 그래프를 함께 읽는 질의](docs/book/06-retrieval.md#ch26)

## 7부 에이전트 설계와 실행

- <a id="t43-agent-systems"></a>[27장 도구 호출, 실행 루프와 승인](docs/book/07-agents.md#ch27)
- <a id="t44-advanced--self-improving-agents"></a><a id="t44-long-horizon-execution--search"></a>[28장 계획, 재검색과 중단 복구](docs/book/07-agents.md#ch28)
- <a id="t45-agent-state--memory"></a><a id="t46-multi-agent-systems"></a>[29장 기억과 여러 에이전트의 협업](docs/book/07-agents.md#ch29)
- <a id="t47-coding--computer-use-agents"></a>[30장 코드와 화면을 다루는 에이전트](docs/book/07-agents.md#ch30)

**Stanford CS329Z**　2026년 가을 [주차별 강의](docs/resources/courses/CS329Z-2026-autumn.md#schedule), [HW1](docs/resources/courses/CS329Z-2026-autumn.md#hw1), [HW2](docs/resources/courses/CS329Z-2026-autumn.md#hw2)와 [학기 프로젝트](docs/resources/courses/CS329Z-2026-autumn.md#project)

## 8부 평가와 제품 검증

- <a id="t5-evaluation--trust"></a><a id="t51-measurement-science"></a>[31장 측정 대상과 벤치마크](docs/book/08-evaluation.md#ch31)
- <a id="t52-evaluation-engineering"></a>[32장 생성 결과와 에이전트의 성공 판정](docs/book/08-evaluation.md#ch32)
- <a id="t48-agent-optimization"></a>[33장 실행 기록으로 에이전트 개선하기](docs/book/08-evaluation.md#ch33)
- <a id="t53-safety-security--trust"></a><a id="t53-safety-security--robustness"></a><a id="t54-interpretability--fairness"></a>[34장 개인정보, 안전성과 공정성](docs/book/08-evaluation.md#ch34)
- <a id="t6-ai-product--transformation"></a><a id="t62-ai-product-development"></a>[35장 프로토타입과 사용자 검증](docs/book/08-evaluation.md#ch35)
- <a id="t63-transformation--economics"></a>[36장 업무 재설계와 운영 경제성](docs/book/08-evaluation.md#ch36)

## 적용 분야

카메라로 불량품을 찾을 때 **도메인**은 제조이고 **모달리티**는 이미지입니다. [제조 실습](docs/applications/domains/manufacturing.md#로드맵-실습--불량-누락과-정상-재검-사이의-임계값-고르기)에서는 불량을 놓치는 비용과 재검 비용을 비교하고, [이미지 실습](docs/applications/modalities/vision.md#로드맵-실습--패치-평균이-같은-두-이미지-구별하기)에서는 사진을 패치로 나눌 때 어떤 정보가 사라지는지 확인합니다.

<a id="domains"></a>

<details>
<summary><a id="도메인"></a><strong>도메인</strong>　기업 업무, 의료, 제조 등 현장의 문제와 판단 기준</summary>

#### 소프트웨어 개발

- **[AI가 만든 기능의 동작 검증](docs/applications/domains/software-engineering.md#원문에서-읽을-부분)** 기대 동작을 먼저 정하고 기능을 구현한 뒤 서버를 다시 띄워 결과를 검사합니다. [CS193V A6, Steps 2~5](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a6/#step-two-decide-what-you-want)

#### 기업 업무

- **[구매 승인과 예외 처리](docs/applications/domains/enterprise-ai.md#로드맵-실습--구매-요청의-승인-단계-설계하기)** 구매 요청에서 AI의 추천, 담당자의 승인, 실제 발주를 구분합니다. 중복 요청이 들어와도 두 번 발주되지 않도록 승인 기록을 설계합니다. [MS&E 203 팀 프로젝트 지침](https://www.msande203.com/project/#charter)

#### 의료

- **[시점에 따른 의료 데이터 누수](docs/applications/domains/healthcare.md#로드맵-실습--접수-시점에-쓸-수-있는-기록만-남기기)** 시간순으로 쌓인 진료 기록에서 접수 당시 볼 수 있었던 항목을 고릅니다. 나중에 나온 검사 결과가 모델 입력에 섞이는 오류를 찾습니다. [BIODS 220 6강 46~51쪽](https://web.stanford.edu/class/archive/biods/biods220/biods220.1222/lectures/lecture6.pdf#page=46)

#### 과학 연구

- **[실험 설계와 연구 결론](docs/applications/domains/scientific-research.md#로드맵-실습--검색-실험의-결론-다시-쓰기)** 아이디어, 실험, 보고서 사이에서 어떤 근거가 필요한지 살펴봅니다. 검색 실험의 대조 조건과 표본을 검토해 관측한 범위 안에서 결론을 씁니다. [CS329A 7강 지정 논문 그림 1](https://arxiv.org/pdf/2408.06292v1#page=3)

#### 로보틱스

- **[상태, 행동과 성공 판정](docs/applications/domains/robotics.md#로드맵-실습--격자-이동-기록에서-완료-판정하기)** 격자 이동 기록에서 초기 위치와 행동을 재구성하고, 목표에 도착한 경우와 도중에 중단된 경우를 구분합니다. [CS329Z 13강 34~37쪽](https://web.stanford.edu/class/cs329z/slides/lecture13.pdf#page=34)

#### 교육

- **[피드백과 독립 수행](docs/applications/domains/education.md#로드맵-실습--피드백을-읽고-혼자-다시-집계하기)** 채점 기준으로 AI의 피드백을 검토하고 도움 없이 새 과제를 풀었을 때도 같은 오류가 반복되는지 비교합니다. [Stanford Teaching Commons 피드백 가이드](https://teachingcommons.stanford.edu/teaching-guides/artificial-intelligence-teaching-guide/integrating-ai-assignments)

#### 금융

- **[재무 표와 본문을 함께 읽기](docs/applications/domains/finance.md#로드맵-실습--매출-변화의-단위와-분모-확인하기)** 매출 변화의 기간과 통화 단위를 찾고 증가율의 분모를 재계산합니다. 표만으로 의미가 불분명한 수치는 본문의 설명과 대조합니다. [CS224N 2024년 봄 학생 프로젝트 그림 1](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1246/final-reports/256942674.pdf#page=2)

#### 법률

- **[인용과 적용 범위 검증](docs/applications/domains/legal.md#로드맵-실습--인용한-계약-문구로-답-검토하기)** 가상 계약에서 답의 근거가 되는 조항과 예외를 찾습니다. 출처가 존재하는지, 그 문구가 주장을 실제로 뒷받침하는지를 따로 확인합니다. [Stanford Law School 검증 절차 5단원](https://ailearninghub.law.stanford.edu/harvey-ai-at-sls/legal-research/)

#### 제조

- **[불량 분류와 검사 임계값](docs/applications/domains/manufacturing.md#로드맵-실습--불량-누락과-정상-재검-사이의-임계값-고르기)** 재료가 바뀌면 분류기의 성능이 유지되는지 살펴봅니다. 임계값을 움직여 불량을 놓치는 비용과 정상 제품을 재검하는 비용을 비교합니다. [CS230 2019년 가을 학생 프로젝트 1~2쪽](https://cs230.stanford.edu/projects_fall_2019/reports/26251851.pdf#page=1)

#### 기타 산업

- **[예약 조회와 변경 확정](docs/applications/domains/other-industries.md#로드맵-실습--예약-변경-요청을-조회와-확정으로-나누기)** 변경 가능 여부를 알려 주는 행동과 실제 예약을 바꾸는 행동을 구분하고, 확정 전에 필요한 정보와 승인을 정합니다. [CS193V A4, 사용자 인터뷰와 문제 정의](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/#step-four-conduct-interviews)

</details>

<a id="modalities"></a>

<details>
<summary><a id="모달리티"></a><strong>모달리티</strong>　언어, 이미지, 음성, 그래프 등 데이터의 표현과 처리</summary>

#### 언어

- **[바이트, 어휘와 토큰 길이](docs/applications/modalities/language.md#로드맵-실습--같은-문자열을-두-어휘로-나누기)** 같은 문자열을 두 어휘로 인코딩해 토큰 수와 원문 복원 결과를 비교합니다. [CS336 A1 2.2~2.4절](https://raw.githubusercontent.com/stanford-cs336/assignment1-basics/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf#page=4)

#### 이미지

- **[패치 임베딩과 위치 정보](docs/applications/modalities/vision.md#로드맵-실습--패치-평균이-같은-두-이미지-구별하기)** 픽셀을 패치로 나눠 벡터로 만들고, 평균이 같아도 위치와 무늬가 다른 두 이미지에서 어떤 정보가 사라지는지 살펴봅니다. [CME296 4강 82~89쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf#page=82)

#### 영상

- **[시간 순서와 프레임 일관성](docs/applications/modalities/video.md#로드맵-실습--프레임-순서를-뒤집으면-무엇이-달라질까)** 같은 프레임을 거꾸로 재생해도 프레임별 점수가 같을 수 있습니다. 동작의 방향과 순서를 구분하는 기준을 정합니다. [CME296 8강 53~58쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture8.pdf#page=53)

#### 음성

- **[단어 오류율과 의미 보존](docs/applications/modalities/audio.md#로드맵-실습--단어-오류율이-같은-전사-두-개-비교하기)** 기준 전사와 인식 결과를 정렬해 대치, 삭제, 삽입을 셉니다. 단어 오류율이 같은 두 전사에서 중요한 정보가 보존됐는지 확인합니다. [CS224S 7강 19~20쪽](https://web.stanford.edu/class/cs224s/semesters/2024-spring/lecture-slides/224s.24.lec7.pdf#page=19)

#### 멀티모달

- **[이미지와 텍스트의 대조학습](docs/applications/modalities/multimodal.md#로드맵-실습--비슷한-오답-이미지를-더해-검색-시험하기)** CLIP이 이미지와 문장을 같은 공간에 투영하는 과정을 읽고, 비슷한 오답 이미지를 후보에 추가해 검색 순위가 달라지는지 확인합니다. [CME296 4강 104~106쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf#page=104)

#### 그래프

- **[관계 표현과 경로 질의](docs/applications/modalities/graph.md#로드맵-실습--두-간선을-연결해-공정-찾기)** 사실을 주어, 관계, 목적어로 표현합니다. 부품과 장비, 장비와 공정의 두 관계를 연결해 표 한 줄에 없는 답을 찾습니다. [CS224V 6강 4~5쪽](https://web.stanford.edu/class/cs224v/lectures_2026/l-agentic.pdf#page=4)

#### 공간 데이터

- **[핀홀 카메라와 깊이](docs/applications/modalities/spatial.md#로드맵-실습--같은-픽셀에-투영되는-두-점-찾기)** 3차원 점을 이미지 평면에 투영합니다. 깊이가 다른 두 점이 같은 픽셀에 나타나는 예로 한 장의 이미지에서 복원할 수 있는 정보를 따져 봅니다. [CS231A 2강 11~12쪽](https://web.stanford.edu/class/cs231a/lectures_2025/lecture2_camera_models.pdf#page=11)

</details>

<a id="참고-자료"></a><a id="학습-자료"></a><a id="stanford-강의-자료"></a><a id="learning-materials"></a><a id="pathways"></a><a id="역할별-과정"></a><a id="connections"></a><a id="트랙-사이의-연결"></a>

## 강의와 참고 자료

- [Stanford 강의 13개](docs/resources/courses/README.md)에서 학기별 선수지식과 원 과제를 확인합니다.
- [기술 색인](docs/resources/technology-catalog.md)에서 정의와 구현에 필요한 지식을, [실습 색인](docs/resources/topics.md)에서 예제와 과제를 찾습니다.
- [분야 간 연결도](docs/resources/maps/track-connections.svg)는 데이터와 모델이 서비스에 전달되는 과정을 보여 줍니다.
