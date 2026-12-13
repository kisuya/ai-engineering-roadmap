# AI Engineering Roadmap

<a id="ai-engineering"></a><a id="ai-education-roadmap"></a>
**언어 모델 훈련부터 RAG, 에이전트 설계와 평가까지**<br>
36개 주제를 예제와 연습 문제로 익힙니다.

> **모델 압축**　[4비트 모델은 메모리를 얼마나 쓸까?](docs/book/04-systems.md#q15)<br>
> **RAG**　[새 규정을 찾고도 왜 예전 금액을 안내할까?](docs/book/06-retrieval/25-1-grounding.md)<br>
> **에이전트**　[예약 응답이 없으면 다시 요청해도 될까?](docs/book/07-agents/27-4-trace.md)<br>
> **제품 평가**　[28분에서 18분, 정말 10분을 아꼈을까?](docs/book/08-evaluation/35-5-completion.md)

<a id="fields"></a><a id="전체-지도"></a>

<details>
<summary>전체 학습 지도</summary>

<picture>
  <source media="(max-width: 620px)" srcset="docs/resources/maps/book-mobile.svg">
  <img src="docs/resources/maps/book.svg" alt="공통으로 문제를 정의한 뒤 모델 개발과 서비스 개발로 나뉩니다. 두 분야 모두 평가와 개선으로 이어집니다.">
</picture>

</details>

<a id="parts"></a><a id="분야별-학습"></a><a id="foundations"></a><a id="f-공통-역량과-기반"></a><a id="1부-ai로-풀-문제와-판단"></a>

## 문제 정의와 판단

모델을 직접 훈련하든 기존 모델로 서비스를 만들든, 먼저 AI에 맡길 일과 성공 기준을 정합니다.

1. <a id="f0-ai-문제-해결과-판단"></a><a id="f01-ai-이해"></a><a id="f03-ai와의-협업"></a>[예측과 생성](docs/book/01-problems.md#ch01)　참석 인원을 예측하고 안내문 쓰기
2. <a id="f02-문제-정의"></a><a id="t61-opportunity--discovery"></a>[문제 정의](docs/book/01-problems.md#ch02)　사용자가 겪는 문제와 성공 기준 찾기
3. <a id="f04-근거-검증과-판단"></a>[근거 검증](docs/book/01-problems.md#ch03)　안내문과 견적서로 답변 확인하기
4. <a id="f05-시스템-사고"></a><a id="f06-책임-있는-ai-활용"></a>[자동화와 승인](docs/book/01-problems.md#ch04)　사람의 승인이 필요한 시점 정하기

<a id="tracks"></a><a id="t-전문-트랙"></a><a id="t1t6-분야별-자료"></a>

## 모델 개발

<a id="2부-모델이-배우는-원리"></a>

### 모델이 배우는 원리

5. <a id="f1-ai와-계산의-기반"></a><a id="f11-수학과-통계"></a>[확률과 불확실성](docs/book/02-learning.md#ch05)　조건부 확률, 표본과 신뢰구간
6. <a id="f15-통계적-학습과-모델-선택"></a>[회귀와 분류](docs/book/02-learning.md#ch06)　정규화, 모델 선택과 일반화
7. <a id="f13-머신러닝과-신경망-기초"></a><a id="f13-신경망과-언어-모델"></a>[신경망과 최적화](docs/book/02-learning.md#ch07)　순전파, 역전파와 경사하강법
8. <a id="f12-알고리즘과-인공지능"></a>[탐색과 의사결정](docs/book/02-learning.md#ch08)　상태 공간, 최단 경로와 보상

<a id="3부-모델-설계와-훈련"></a>

### 모델 설계와 훈련

9. <a id="t11-data-lifecycle--quality"></a>[훈련 데이터](docs/book/03-models.md#ch09)　말뭉치 정제, 중복 제거와 평가셋 오염
10. <a id="t2-models--training"></a><a id="t21-model-architectures"></a>[언어 모델 구조](docs/book/03-models.md#ch10)　토큰화, 임베딩과 Transformer
11. <a id="t22-pretraining--optimization"></a><a id="t23-adaptation--alignment"></a><a id="t23-fine-tuning--distillation"></a><a id="t25-alignment--reasoning"></a>[훈련과 모델 적응](docs/book/03-models.md#ch11)　사전훈련, 미세조정과 선호 학습
12. <a id="f14-수치해석"></a><a id="t26-generative-modeling"></a>[생성 모델](docs/book/03-models.md#ch12)　확산 모델, Flow Matching과 샘플링
13. <a id="t24-modality-specific-models"></a>[데이터 표현](docs/book/03-models.md#ch13)　이미지, 음성과 그래프

<a id="4부-ai-시스템과-추론"></a>

### AI 시스템과 추론

14. <a id="t3-ai-systems--inference"></a><a id="t31-compute--training-systems"></a><a id="t33-kernels--compression"></a><a id="t33-gpu-kernels--compilers"></a>[GPU와 분산 훈련](docs/book/04-systems.md#ch14)　연산, 메모리와 통신 병목
15. <a id="t35-quantization--model-compression"></a>[모델 압축](docs/book/04-systems.md#ch15)　양자화, 희소성과 출력 오차
16. <a id="t32-serving--decoding"></a>[추론 서빙](docs/book/04-systems.md#ch16)　토큰 생성, 배치 처리와 KV 캐시
17. <a id="t34-infrastructure--operations"></a>[서비스 운영](docs/book/04-systems.md#ch17)　용량 계획, 장애 복구와 비용

## 서비스 개발

<a id="5부-소프트웨어와-데이터"></a>

### 소프트웨어와 데이터

18. <a id="f2-소프트웨어-엔지니어링"></a><a id="f21-프로그래밍-기초"></a>[재현 가능한 프로그램](docs/book/05-software.md#ch18)　Python, 실행 환경과 Git
19. <a id="f22-소프트웨어-아키텍처와-설계"></a><a id="f23-요구사항과-명세"></a>[소프트웨어 설계](docs/book/05-software.md#ch19)　요구사항, 인터페이스와 접근 권한
20. <a id="f26-테스트와-검증"></a><a id="f27-코드-리뷰와-품질"></a><a id="f28-devops와-cicd"></a>[검증과 배포](docs/book/05-software.md#ch20)　테스트, 코드 리뷰와 롤백
21. <a id="f24-ai-기반-개발"></a><a id="f25-코딩-에이전트-활용"></a><a id="f29-개발-자동화와-피드백"></a>[AI와 함께 개발하기](docs/book/05-software.md#ch21)　작업 범위와 코드 리뷰
22. <a id="t1-data--knowledge"></a><a id="t12-storage--pipelines"></a>[데이터 파이프라인](docs/book/05-software.md#ch22)　품질 검사와 버전 추적

<a id="6부-검색과-근거-기반-응답"></a>

### 검색과 근거 기반 응답

23. <a id="t4-applications--agents"></a><a id="t41-ai-application-engineering"></a>[모델 API](docs/book/06-retrieval.md#ch23)　구조화된 출력, 응답 검증과 문맥 관리
24. <a id="t13-retrieval--knowledge"></a><a id="t13-information-retrieval"></a>[문서 검색](docs/book/06-retrieval.md#ch24)　역색인, [BM25](docs/book/06-retrieval/24-2-bm25.md), 벡터 검색과 재순위화
25. <a id="t42-knowledge-applications"></a>[RAG](docs/book/06-retrieval.md#ch25)　하이브리드 검색, 문서 선택과 인용 검증
26. <a id="t14-knowledge-representation--querying"></a>[구조화된 데이터](docs/book/06-retrieval.md#ch26)　표와 지식 그래프를 연결하는 질의

<a id="7부-에이전트-설계와-실행"></a>

### 에이전트 설계와 실행

27. <a id="t43-agent-systems"></a>[도구 호출](docs/book/07-agents.md#ch27)　실행 루프, 권한과 사용자 승인
28. <a id="t44-advanced--self-improving-agents"></a><a id="t44-long-horizon-execution--search"></a>[계획과 복구](docs/book/07-agents.md#ch28)　과업 분해, 재검색과 중단 후 재개
29. <a id="t45-agent-state--memory"></a><a id="t46-multi-agent-systems"></a>[메모리와 협업](docs/book/07-agents.md#ch29)　실행 상태, 장기 기억과 역할 분담
30. <a id="t47-coding--computer-use-agents"></a>[코딩과 컴퓨터 사용](docs/book/07-agents.md#ch30)　코드 수정과 화면 조작 검증

<a id="8부-평가와-제품-검증"></a>

## 평가와 개선

에이전트가 “예약했습니다”라고 답했다면 캘린더에도 예약이 정확히 한 건 남았을까요?

31. <a id="t5-evaluation--trust"></a><a id="t51-measurement-science"></a>[벤치마크 설계](docs/book/08-evaluation.md#ch31)　측정 대상, 표본과 통계적 신뢰도
32. <a id="t52-evaluation-engineering"></a>[답변과 실행 평가](docs/book/08-evaluation.md#ch32)　채점 기준, 반복 실행과 회귀 평가
33. <a id="t48-agent-optimization"></a>[에이전트 개선](docs/book/08-evaluation.md#ch33)　실행 기록 분석과 프롬프트 최적화
34. <a id="t53-safety-security--trust"></a><a id="t53-safety-security--robustness"></a><a id="t54-interpretability--fairness"></a>[안전성과 공정성](docs/book/08-evaluation.md#ch34)　개인정보 보호와 집단별 오류 분석
35. <a id="t6-ai-product--transformation"></a><a id="t62-ai-product-development"></a>[제품 검증](docs/book/08-evaluation.md#ch35)　프로토타입, 사용자 관찰과 과업 완료율
36. <a id="t63-transformation--economics"></a>[운영 비용](docs/book/08-evaluation.md#ch36)　업무 재설계, 모델 라우팅과 손익분기점

## 적용 분야

카메라로 불량품을 찾는다면 **제조**에서는 불량을 놓치는 비용을, **이미지**에서는 사진을 패치로 나눌 때 사라지는 정보를 살펴봅니다.

<a id="domains"></a><a id="도메인"></a>

### 도메인별 실습

- <a id="소프트웨어-개발"></a>**소프트웨어 개발**　[서버 재시작 후 기능 검증하기](docs/applications/domains/software-engineering.md#원문에서-읽을-부분)
- <a id="기업-업무"></a>**기업 업무**　[구매 요청과 발주 승인을 구분하기](docs/applications/domains/enterprise-ai.md#로드맵-실습--구매-요청의-승인-단계-설계하기)
- <a id="의료"></a>**의료**　[진료 시점을 기준으로 데이터 누수 찾기](docs/applications/domains/healthcare.md#로드맵-실습--접수-시점에-쓸-수-있는-기록만-남기기)
- <a id="과학-연구"></a>**과학 연구**　[검색 실험의 결론 다시 쓰기](docs/applications/domains/scientific-research.md#로드맵-실습--검색-실험의-결론-다시-쓰기)
- <a id="로보틱스"></a>**로보틱스**　[이동 기록으로 목표 도달 여부 확인하기](docs/applications/domains/robotics.md#로드맵-실습--격자-이동-기록에서-완료-판정하기)
- <a id="교육"></a>**교육**　[피드백을 읽고 혼자 다시 집계하기](docs/applications/domains/education.md#로드맵-실습--피드백을-읽고-혼자-다시-집계하기)
- <a id="금융"></a>**금융**　[재무 표와 본문에서 매출 증가율 검산하기](docs/applications/domains/finance.md#로드맵-실습--매출-변화의-단위와-분모-확인하기)
- <a id="법률"></a>**법률**　[계약 조항의 적용 범위와 예외 확인하기](docs/applications/domains/legal.md#로드맵-실습--인용한-계약-문구로-답-검토하기)
- <a id="제조"></a>**제조**　[불량 누락과 재검 비용으로 임계값 고르기](docs/applications/domains/manufacturing.md#로드맵-실습--불량-누락과-정상-재검-사이의-임계값-고르기)
- <a id="기타-산업"></a>**기타 산업**　[예약 변경 문의와 확정 요청 구분하기](docs/applications/domains/other-industries.md#로드맵-실습--예약-변경-요청을-조회와-확정으로-나누기)

<a id="modalities"></a><a id="모달리티"></a>

### 모달리티별 실습

- <a id="언어"></a>**언어**　[어휘를 바꿔 가며 토큰 수 비교하기](docs/applications/modalities/language.md#로드맵-실습--같은-문자열을-두-어휘로-나누기)
- <a id="이미지"></a>**이미지**　[패치 평균이 같은 두 이미지 구별하기](docs/applications/modalities/vision.md#로드맵-실습--패치-평균이-같은-두-이미지-구별하기)
- <a id="영상"></a>**영상**　[프레임 순서를 뒤집고 동작 비교하기](docs/applications/modalities/video.md#로드맵-실습--프레임-순서를-뒤집으면-무엇이-달라질까)
- <a id="음성"></a>**음성**　[단어 오류율이 같은 두 전사문 비교하기](docs/applications/modalities/audio.md#로드맵-실습--단어-오류율이-같은-전사-두-개-비교하기)
- <a id="멀티모달"></a>**멀티모달**　[닮은 이미지를 추가해 검색 평가하기](docs/applications/modalities/multimodal.md#로드맵-실습--비슷한-오답-이미지를-더해-검색-시험하기)
- <a id="그래프"></a>**그래프**　[두 관계를 연결해 부품의 공정 찾기](docs/applications/modalities/graph.md#로드맵-실습--두-간선을-연결해-공정-찾기)
- <a id="공간-데이터"></a>**공간 데이터**　[같은 픽셀에 투영되는 두 점 찾기](docs/applications/modalities/spatial.md#로드맵-실습--같은-픽셀에-투영되는-두-점-찾기)

## 주제별 수업 예시

[네 가지 수업안](docs/resources/courses/reading-plans.md)에 예제별 시간 배분과 연습 문제, 완료 기준을 담았습니다.

- **2시간**　[근거를 찾고도 RAG가 틀리는 이유](docs/resources/courses/reading-plans.md#rag)
- **하루**　[작은 언어 모델의 훈련 과정](docs/resources/courses/reading-plans.md#model)
- **사흘**　[예약 에이전트의 도구 호출부터 실행 평가까지](docs/resources/courses/reading-plans.md#agents)
- **90분 세미나**　[검색 성능이 좋아지면 답도 좋아질까?](docs/resources/courses/reading-plans.md#seminar)

<a id="참고-자료"></a><a id="학습-자료"></a><a id="stanford-강의-자료"></a><a id="learning-materials"></a><a id="pathways"></a><a id="역할별-과정"></a><a id="connections"></a><a id="트랙-사이의-연결"></a>

## 강의와 참고 자료

- **Stanford CS336**　언어 모델 훈련 (2026년 봄)<br>
  [주차별 강의](docs/resources/courses/CS336-2026-spring.md#schedule)와 [다섯 과제](docs/resources/courses/CS336-2026-spring.md#assignments)
- **Stanford CS329Z**　AI 에이전트 설계 (2026년 가을)<br>
  [주차별 강의](docs/resources/courses/CS329Z-2026-autumn.md#schedule), [HW1](docs/resources/courses/CS329Z-2026-autumn.md#hw1), [HW2](docs/resources/courses/CS329Z-2026-autumn.md#hw2)와 [학기 프로젝트](docs/resources/courses/CS329Z-2026-autumn.md#project)
- [Stanford 강의 13개](docs/resources/courses/README.md)　학기별 선수지식과 과제 원문
- [기술 색인](docs/resources/technology-catalog.md)과 [실습 색인](docs/resources/topics.md)　개념과 선수지식, 연습 문제
- [분야 간 연결도](docs/resources/maps/track-connections.svg)　데이터와 모델이 오가는 과정
