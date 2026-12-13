# AI Engineering Roadmap

<a id="ai-engineering"></a><a id="ai-education-roadmap"></a>

언어 모델 훈련부터 에이전트 평가까지, 한국어 예제로 원리를 익히고 Stanford 강의와 공개 노트북으로 실습합니다.

- **모델 개발**　[Transformer](#ai-models--training)가 다음 토큰을 예측하는 원리부터 [추론 서버](#ai-systems--inference)가 여러 요청을 처리하는 방식까지 배웁니다.
- **소프트웨어 개발**　[코딩 에이전트](#agentic-software-engineering)에 작업을 맡기고, 변경한 코드가 원래 명세를 지키는지 테스트와 리뷰로 확인합니다.
- **AI 서비스 개발**　[문서 검색과 도구 호출](#ai-applications--agents)을 연결하고, 잘못된 답변과 중복 실행의 원인을 [실행 기록](#ai-evaluation--improvement)에서 찾습니다.

[공통 기초](#ai-foundations)에서는 문제를 정의하고, [제품과 업무](#ai-product--transformation)에서는 사용자가 일을 마치는 데 든 시간과 비용을 비교합니다.

<a id="fields"></a><a id="전체-지도"></a>

<details>
<summary>전체 학습 지도　7개 분야, 36장, 186개 절</summary>

<picture>
  <source media="(max-width: 620px)" srcset="docs/resources/maps/book-mobile.svg">
  <img src="docs/resources/maps/book.svg" alt="기초에서 모델 설계와 추론, 소프트웨어 개발, AI 앱과 에이전트로 갈라집니다. 각 분야에서 평가한 결과를 제품과 업무 개선에 활용합니다.">
</picture>

</details>

<a id="parts"></a><a id="분야별-학습"></a><a id="foundations"></a><a id="f-공통-역량과-기반"></a><a id="1부-ai로-풀-문제와-판단"></a><a id="문제-정의와-판단"></a><a id="1부-문제-정의와-판단"></a><a id="f0-ai-문제-해결과-판단"></a><a id="f01-ai-이해"></a><a id="f03-ai와의-협업"></a><a id="1-prediction--generation"></a>

## AI Foundations

1장부터 4장까지는 AI에 맡길 일과 판단의 근거를, 5장부터 8장까지는 확률과 모델의 학습 원리를 다룹니다.

### [1장](docs/book/01-prediction-generation.md)　Prediction & Generation

워크숍 신청자가 100명이고 지난해 참석률은 75%였습니다. 초대장에 ‘선착순 75명’이라고 써도 될까요?

- **[1.1 예측과 문장 생성](docs/book/01-prediction-generation.md#s1-1)**　지난해 참석률로 인원을 추정하는 일과 언어 모델이 다음 토큰을 예측해 문장을 만드는 일을 비교합니다.
- **[1.2 오류와 불확실성](docs/book/01-prediction-generation.md#s1-2)**　원문과 어긋난 일정은 오류입니다. 견적서에 적히지 않은 녹화본 제공 여부는 어떻게 표시해야 할까요?
- **[1.3 작업 위임](docs/book/01-prediction-generation.md#s1-3)**　초안부터 검토와 수정까지 걸린 시간을 합산해 업체 추천과 문장 다듬기 중 어떤 일을 AI에 맡길지 정합니다.
- **[1.4 지시문 설계](docs/book/01-prediction-generation.md#s1-4)**　정원과 가격은 묻되 예약은 확정하지 않도록 AI가 참고할 자료와 허용할 행동을 적습니다.
- **[1.5 대안 비교](docs/book/01-prediction-generation.md#s1-5)**　일정과 정원을 충족하는 업체끼리 총액을 비교하고, 어떤 조건이 바뀌면 추천이 달라지는지 따집니다.

> [Stanford CME295 3강, 12~18쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf#page=12)　언어 모델이 사전훈련에서 어떤 토큰을 예측하는지 살펴봅니다.<br>
> [MS&E 203 실습지, 1쪽](https://www.msande203.com/assets/lecture-03/eval-workflow-card.pdf#page=1)　AI를 쓰기 전의 작업 방식과 잘못 판단했을 때의 비용을 적어 봅니다.<br>
> [종합 실습](docs/book/01-prediction-generation.md#q01)　60명이 신청했는데 도시락은 45인분만 주문해도 될까?

<a id="f02-문제-정의"></a><a id="t61-opportunity--discovery"></a><a id="2-problem-definition"></a>

### [2장](docs/book/02-problem-definition.md)　Problem Definition

회의실을 찾으려고 네 번이나 검색한 사용자에게 필요한 기능은 챗봇일까요, 인원 필터일까요?

- **[2.1 문제와 증상](docs/book/02-problem-definition.md#s2-1)**　검색 횟수가 같은 두 사람의 행동을 대조해 누가 어느 화면에서 어떤 어려움을 겪었는지 한 문장으로 씁니다.
- **[2.2 사용자 인터뷰](docs/book/02-problem-definition.md#s2-2)**　사용자가 사진을 캡처한 이유를 단정하지 않고, 그다음에 무엇을 했는지 묻는 후속 질문을 만듭니다.
- **[2.3 제약과 가정](docs/book/02-problem-definition.md#s2-3)**　여덟 명이 들어가야 한다는 조건과 사진에 호실을 적으면 찾기 쉬워진다는 가정을 구별합니다.
- **[2.4 AI 적용 판단](docs/book/02-problem-definition.md#s2-4)**　인원 필터만 있는 화면과 챗봇까지 있는 화면을 비교해 예약 시간을 줄인 기능을 가려냅니다.
- **[2.5 성공 기준](docs/book/02-problem-definition.md#s2-5)**　사용자가 고른 방과 실제로 예약된 방을 대조해 완료 알림이 떠도 실패로 봐야 할 경우를 정합니다.
- **[2.6 성과 지표](docs/book/02-problem-definition.md#s2-6)**　예약 완료율과 원하는 방을 예약한 비율을 각각 구하고 중도 이탈자를 분모에서 뺄 때 생기는 차이를 짚습니다.

> [Stanford CS193V 과제 4, Step Five](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/#step-five-define-a-concrete-problem)　인터뷰에서 관찰한 불편을 구체적인 문제로 좁힙니다.<br>
> [MS&E 203 2주차](https://www.msande203.com/syllabus/#week-2)　제품을 설계하기 전에 사용자와 작업 환경을 조사하는 수업입니다.<br>
> [종합 실습](docs/book/02-problem-definition.md#q02)　검색을 덜 했으니 예약이 쉬워진 걸까?

<a id="f04-근거-검증과-판단"></a><a id="3-evidence--verification"></a>

### [3장](docs/book/03-evidence-verification.md)　Evidence & Verification

AI가 계산한 회의실 대여료가 견적서 합계와 일치합니다. 설치비까지 포함된 금액인지는 어떻게 확인할까요?

- **[3.1 주장 분해](docs/book/03-evidence-verification.md#s3-1)**　업체 추천을 견적서에 적힌 사실, 직접 계산한 합계, 확인이 필요한 가정으로 나눕니다.
- **[3.2 원문 대조](docs/book/03-evidence-verification.md#s3-2)**　견적서의 소계와 비고를 함께 읽고, 인용한 금액에 설치비가 포함되는지 확인합니다.
- **[3.3 출처 충돌](docs/book/03-evidence-verification.md#s3-3)**　두 부서가 서로 다른 설치비를 알려 왔을 때 같은 예약에 같은 조건을 적용한 견적인지 확인합니다.
- **[3.4 채택과 보류](docs/book/03-evidence-verification.md#s3-4)**　확인한 금액으로 어디까지 보고할 수 있는지 정하고, 예약을 권하려면 어떤 답이 더 필요한지 적습니다.

> [FActScore, 그림 1](https://aclanthology.org/2023.emnlp-main.741.pdf#page=1)　긴 답을 개별 사실로 쪼개서 각 주장에 근거가 있는지 판정합니다.<br>
> [ALCE, 3.3절](https://aclanthology.org/2023.emnlp-main.398.pdf#page=4)　인용한 자료가 주장을 뒷받침하는지, 근거가 필요한 주장마다 인용이 있는지 구별합니다.<br>
> [종합 실습](docs/book/03-evidence-verification.md#q03)　정원 20명, 좌석 10개인 행사장에 12명이 모두 앉을 수 있을까?

<a id="f05-시스템-사고"></a><a id="f06-책임-있는-ai-활용"></a><a id="4-human-oversight"></a>

### [4장](docs/book/04-human-oversight.md)　Human Oversight

빈방을 찾고 예약을 확정한 뒤 대금을 결제하기까지, 어느 단계에서 사람의 승인을 받아야 할까요?

- **[4.1 정보 흐름](docs/book/04-human-oversight.md#s4-1)**　요청 번호와 예약 번호를 누가 언제 발급하는지 추적해 도우미가 예약 완료를 알릴 시점을 찾습니다.
- **[4.2 실패 조건](docs/book/04-human-oversight.md#s4-2)**　빈방 조회 도중과 결제 요청 직후에 연결이 끊겼을 때 재시도와 결과 조회 중 무엇을 먼저 할지 정합니다.
- **[4.3 승인 시점](docs/book/04-human-oversight.md#s4-3)**　승인받은 방이나 최종 금액이 바뀌면 변경 전후의 조건을 정리해 다시 승인을 요청합니다.
- **[4.4 예외 처리](docs/book/04-human-oversight.md#s4-4)**　일정이나 예산을 바꿀 권한이 누구에게 있는지 확인하고, 요청을 넘길 때 필요한 결정 사항을 정리합니다.
- **[4.5 개인정보 최소화](docs/book/04-human-oversight.md#s4-5)**　빈방을 찾을 때 필요한 인원수와 예약을 확정할 때 필요한 연락처를 나눠 단계별로 전송할 정보를 추립니다.
- **[4.6 AI 사용 공개와 책임](docs/book/04-human-oversight.md#s4-6)**　인계 메모에 AI가 추천한 내용, 담당자가 원문에서 확인한 사실, 실제로 실행한 일을 구분해 씁니다.
- **[4.7 결정의 영향](docs/book/04-human-oversight.md#s4-7)**　신청 링크를 늦게 받은 사람에게 선착순 배정이 미치는 영향을 살피고, 배정 전에 검토할 대안을 찾습니다.
- **[4.8 피드백 편향](docs/book/04-human-oversight.md#s4-8)**　출석부에서 빠진 대기자가 수요 예측에 미치는 영향을 짚고, 자동 처리 성공률과 전체 문의 해결률을 비교합니다.

> [Stanford CS329Z HW1, 문제 13](https://raw.githubusercontent.com/cs329z/assignment1-harness/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf#page=20)　어떤 도구 호출에 사용자 승인이 필요한지 구분합니다.<br>
> [Stripe의 네트워크 오류 처리](https://docs.stripe.com/error-low-level#network-errors)　응답을 받지 못한 요청을 다시 보낼 때 같은 작업이 두 번 처리되지 않는 원리를 읽습니다.<br>
> [종합 실습](docs/book/04-human-oversight.md#q04)　35만 원까지 승인받은 예약의 최종 결제액이 36만 원이라면?

<a id="tracks"></a><a id="t-전문-트랙"></a><a id="t1t6-분야별-자료"></a><a id="모델-개발"></a><a id="모델이-배우는-원리"></a><a id="2부-모델이-배우는-원리"></a><a id="f1-ai와-계산의-기반"></a><a id="f11-수학과-통계"></a><a id="5-probability--uncertainty"></a>

### [5장](docs/book/05-probability-uncertainty.md)　Probability & Uncertainty

불량품 열 개 중 아홉 개를 찾아내는 검사기가 울렸습니다. 이 제품이 불량일 확률도 90%일까요?

- **[5.1 조건부확률](docs/book/05-probability-uncertainty.md#s5-1)**　전체 질문 중 정답 비율과 짧은 질문 중 정답 비율을 구하고 두 계산의 분모를 비교합니다.
- **[5.2 베이즈 추론](docs/book/05-probability-uncertainty.md#s5-2)**　주머니마다 빨간 공의 비율이 다를 때, 뽑은 공이 빨갛다는 단서로 각 주머니에서 나왔을 확률을 구합니다.
- **[5.3 신뢰구간](docs/book/05-probability-uncertainty.md#s5-3)**　10문제 중 8개와 100문제 중 80개를 맞힌 결과의 Wilson 95% 신뢰구간을 비교합니다.
- **[5.4 교차엔트로피와 KL 발산](docs/book/05-probability-uncertainty.md#s5-4)**　정답 토큰의 확률로 손실을 구하고 두 예측 분포의 차이를 KL 발산으로 계산합니다.

> [Stanford CS229 확률 노트, 3.5절](https://cs229.stanford.edu/section/cs229-prob.pdf#page=8)　베이즈 규칙에서 조건을 바꿀 때 사전확률이 식에 어떻게 들어가는지 확인합니다.<br>
> [확인 문제](docs/book/05-probability-uncertainty.md#q05)　제품 1,000개의 검사 기록에서 불량 검출률과 경보의 정밀도 구하기

<a id="f15-통계적-학습과-모델-선택"></a><a id="6-statistical-learning"></a>

### [6장](docs/book/06-statistical-learning.md)　Statistical Learning

도착이 몇 분 늦어질지 예측하는 모델과 지연될 확률을 예측하는 모델은 같은 배송 기록을 다르게 읽습니다.

- **[6.1 벡터와 행렬](docs/book/06-statistical-learning.md#s6-1)**　여러 입력을 행으로 쌓은 행렬에 가중치 벡터를 곱해 각 입력의 예측 점수를 한 번에 구합니다.
- **[6.2 선형회귀와 로지스틱 회귀](docs/book/06-statistical-learning.md#s6-2)**　같은 배송 기록에서 지연 시간과 지연 여부를 따로 뽑아 두 모델의 예측값을 해석합니다.
- **[6.3 정규화와 모델 선택](docs/book/06-statistical-learning.md#s6-3)**　훈련 오차와 검증 오차로 정규화 강도를 고르고, 최종 평가까지 테스트셋을 따로 두는 이유를 살펴봅니다.
- **[6.4 결정 트리와 앙상블](docs/book/06-statistical-learning.md#s6-4)**　트리별 판정을 다수결로 합칠 때와 예측 확률을 평균 낼 때 결과가 달라지는 경우를 찾습니다.
- **[6.5 K-means와 PCA](docs/book/06-statistical-learning.md#s6-5)**　같은 점들을 K-means로 묶어 군집의 중심을 구하고, PCA가 찾는 분산이 가장 큰 방향과 비교합니다.

> [scikit-learn 교차 검증, 3.1절](https://scikit-learn.org/stable/modules/cross_validation.html)　검증셋에서 모델을 고르고 테스트셋은 마지막까지 따로 두는 이유를 예제로 살펴봅니다.<br>
> [확인 문제](docs/book/06-statistical-learning.md#q06)　훈련 오차가 더 큰 모델을 새 주문에 쓸 이유

<a id="f13-머신러닝과-신경망-기초"></a><a id="f13-신경망과-언어-모델"></a><a id="7-neural-networks--optimization"></a>

### [7장](docs/book/07-neural-networks-optimization.md)　Neural Networks & Optimization

신경망의 예측 오차를 줄이려면 가중치를 어느 방향으로 얼마나 바꿔야 할까요?

- **[7.1 텐서의 축](docs/book/07-neural-networks-optimization.md#s7-1)**　배치, 토큰, 특성 축을 구분하고 질의와 키를 내적한 Attention 점수 행렬의 모양을 구합니다.
- **[7.2 연쇄법칙](docs/book/07-neural-networks-optimization.md#s7-2)**　연산 단계마다 구한 미분값을 곱해 한 가중치의 작은 변화가 최종 손실에 얼마나 영향을 주는지 계산합니다.
- **[7.3 순전파와 역전파](docs/book/07-neural-networks-optimization.md#s7-3)**　ReLU를 거쳐 예측값과 손실을 구한 뒤, 역전파로 계산한 가중치의 기울기를 수치미분으로 검산합니다.
- **[7.4 유한차분](docs/book/07-neural-networks-optimization.md#s7-4)**　전진차분과 중앙차분이 쓰는 두 점의 위치를 비교하고, 보폭을 줄였을 때의 근사 오차를 구합니다.
- **[7.5 경사하강법](docs/book/07-neural-networks-optimization.md#s7-5)**　같은 기울기에 서로 다른 학습률을 적용해 한 번의 갱신으로 손실이 오히려 커지는 경우를 찾습니다.
- **[7.6 일반화](docs/book/07-neural-networks-optimization.md#s7-6)**　훈련 정확도가 계속 오를 때 검증 정확도에서 과적합의 징후를 읽고 남길 체크포인트를 고릅니다.
- **[7.7 안정적인 softmax](docs/book/07-neural-networks-optimization.md#s7-7)**　모든 로짓에서 최댓값을 빼면 확률은 유지하면서 지수 계산의 오버플로를 피하는 이유를 확인합니다.

> [Stanford CS224N 3강, 56~59쪽](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture03-neuralnets.pdf#page=56)　계산 그래프를 거슬러 올라가며 기울기를 구합니다.<br>
> [확인 문제](docs/book/07-neural-networks-optimization.md#q07)　손실의 기울기를 구해 학습률 0.1로 가중치 한 번 갱신하기

<a id="f12-알고리즘과-인공지능"></a><a id="8-search--decision-making"></a>

### [8장](docs/book/08-search-decision-making.md)　Search & Decision Making

목적지에 가장 빨리 도착하는 경로와 가장 큰 보상을 얻는 경로가 언제 달라지는지 살펴봅니다.

- **[8.1 자료구조와 탐색 비용](docs/book/08-search-decision-making.md#s8-1)**　그래프를 인접 목록으로 나타내고 큐에 정점을 넣을 때 방문을 표시해 중복 탐색을 줄입니다.
- **[8.2 너비 우선 탐색](docs/book/08-search-decision-making.md#s8-2)**　간선 비용이 같은 그래프에서 BFS의 방문 깊이로 최단 거리를 구하고 부모 기록으로 경로를 복원합니다.
- **[8.3 순차적 의사결정](docs/book/08-search-decision-making.md#s8-3)**　지금 받는 4점과 한 단계 뒤에 받는 8점의 현재 가치가 같아지는 할인 계수를 구합니다.

> [UC Berkeley CS188, 1.3.2절](https://inst.eecs.berkeley.edu/~cs188/textbook/search/uninformed.html)　너비 우선 탐색이 최적 경로를 보장하는 조건과 큐의 크기를 확인합니다.<br>
> [확인 문제](docs/book/08-search-decision-making.md#q08)　할인 계수에 따라 경로 선택이 뒤집힐까?

<a id="모델-설계와-훈련"></a><a id="3부-모델-설계와-훈련"></a><a id="t11-data-lifecycle--quality"></a><a id="9-training-data"></a>

## AI Models & Training

문장을 토큰으로 나누고 작은 언어 모델을 훈련합니다. 이미지와 음성에서는 입력과 훈련 목표가 어떻게 바뀔까요?

### [9장](docs/book/09-training-data.md)　Training Data

‘반납은 금요일’과 ‘반납은 월요일’을 중복으로 처리하면 기한 하나가 사라집니다. 어떤 차이를 보존해야 할까요?

- **[9.1 웹 문서 수집](docs/book/09-training-data.md#s9-1)**　웹페이지에서 메뉴와 본문을 분리하고, 같은 글이 여러 곳에 실려도 원래 출처를 추적할 수 있게 기록합니다.
- **[9.2 필터링과 중복 제거](docs/book/09-training-data.md#s9-2)**　품질 필터와 중복 제거를 차례로 적용해 출처별 문서 비중이 어떻게 달라지는지 확인합니다.
- **[9.3 평가셋 오염](docs/book/09-training-data.md#s9-3)**　조금 고친 문서나 같은 요청의 재시도가 훈련셋과 평가셋에 나뉘어 들어가지 않게 분할 단위를 정합니다.

> [CS336 A4](docs/resources/courses/CS336-2026-spring.md#a4)　[과제 원문 10~12쪽](https://raw.githubusercontent.com/stanford-cs336/assignment4-data/0555bea66369872d912652debf10b115ca0688c8/cs336_assignment4_data.pdf#page=10)　완전히 같은 문단과 일부만 바뀐 문서를 구별해 처리하는 과제입니다.<br>
> [확인 문제](docs/book/09-training-data.md#q09)　첫 문단만 바꾼 전재본이 평가셋에 들어간 경로 추적하기

<a id="t2-models--training"></a><a id="t21-model-architectures"></a><a id="10-language-models--transformers"></a>

### [10장](docs/book/10-language-models-transformers.md)　Language Models & Transformers

‘회의는’까지만 읽은 언어 모델은 어떤 계산을 거쳐 다음 토큰의 확률을 구할까요?

- **[10.1 토큰화와 BPE](docs/book/10-language-models-transformers.md#s10-1)**　이웃한 기호 중 자주 등장하는 쌍을 합쳐 어휘를 만들고, 병합 순서대로 문자열을 토큰 ID로 바꿉니다.
- **[10.2 임베딩](docs/book/10-language-models-transformers.md#s10-2)**　토큰 ID로 임베딩 행렬에서 벡터를 찾아 문장을 표현하고, 가까운 단어들이 어떤 의미를 공유하는지 봅니다.
- **[10.3 다음 토큰 예측](docs/book/10-language-models-transformers.md#s10-3)**　세 문장에서 ‘회의’ 뒤에 나온 단어를 세어 다음 토큰이 ‘시작’일 확률과 ‘연기’일 확률을 구합니다.
- **[10.4 Transformer와 인과 마스크](docs/book/10-language-models-transformers.md#s10-4)**　미래 토큰을 가린 뒤 마지막 토큰을 바꿔 앞선 Attention 출력이 같은지 확인합니다.
- **[10.5 Attention 구조와 MoE](docs/book/10-language-models-transformers.md#s10-5)**　MHA, GQA, MQA의 KV 캐시 크기를 비교하고 MoE의 활성 전문가 수로 연산량을 따집니다.
- **[10.6 디코딩](docs/book/10-language-models-transformers.md#s10-6)**　온도를 바꿔 토큰별 확률을 다시 계산하고, 같은 top-p 기준을 통과하는 후보가 어떻게 달라지는지 봅니다.
- **[10.7 문맥과 모델 파라미터](docs/book/10-language-models-transformers.md#s10-7)**　회의 일정을 질문에 넣어 답을 바꾸는 방법과 미세조정으로 가중치를 바꾸는 방법을 구별합니다.

> [Hands-On Large Language Models 3장 공개 노트북](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models/blob/main/chapter03/Chapter%203%20-%20Looking%20Inside%20LLMs.ipynb)　입력 토큰이 모델의 각 층을 지나는 과정을 코드로 따라갑니다.<br>
> [Natural Language Processing with Transformers, 개정판 3장](https://www.oreilly.com/library/view/natural-language-processing/9781098136789/)　Attention과 인코더를 구성하는 연산을 살펴봅니다.<br>
> [확인 문제](docs/book/10-language-models-transformers.md#q10)　네 토큰을 입력과 정답으로 나열하고 두 번째 위치에서 볼 수 있는 토큰 표시하기<br>
> [CS336 A1](docs/resources/courses/CS336-2026-spring.md#a1)　토크나이저 구현부터 Transformer 훈련까지

<a id="t22-pretraining--optimization"></a><a id="t23-adaptation--alignment"></a><a id="t23-fine-tuning--distillation"></a><a id="t25-alignment--reasoning"></a><a id="11-pretraining--alignment"></a>

### [11장](docs/book/11-pretraining-alignment.md)　Pretraining & Alignment

다음 토큰을 잘 예측하는 모델에 사용자의 지시를 따르고 풀이를 검증하는 능력을 어떻게 가르칠까요?

- **[11.1 사전훈련과 최적화](docs/book/11-pretraining-alignment.md#s11-1)**　다음 토큰에 대한 교차엔트로피를 구하고, 학습률을 달리해 가중치를 한 번 갱신한 뒤 손실을 비교합니다.
- **[11.2 배치와 토큰 예산](docs/book/11-pretraining-alignment.md#s11-2)**　시퀀스 길이, 배치 크기와 기울기 누적 횟수로 갱신 한 번에 쓰는 토큰 수와 전체 훈련 스텝을 계산합니다.
- **[11.3 Scaling Laws](docs/book/11-pretraining-alignment.md#s11-3)**　연산량이 같은 훈련 기록을 묶어 모델 크기와 토큰 수를 어떻게 배분할 때 손실이 낮아지는지 찾습니다.
- **[11.4 SFT와 LoRA](docs/book/11-pretraining-alignment.md#s11-4)**　SFT에서 손실을 계산할 토큰을 정하고, 전체 미세조정과 LoRA에 필요한 훈련 파라미터 수를 비교합니다.
- **[11.5 지식 증류](docs/book/11-pretraining-alignment.md#s11-5)**　교사가 오답에 준 확률까지 반영해 학생 모델의 두 예측 중 어느 쪽이 교사의 예측 분포에 가까운지 구합니다.
- **[11.6 RLHF와 DPO](docs/book/11-pretraining-alignment.md#s11-6)**　선호 쌍으로 보상 모델을 훈련한 뒤 PPO를 쓰는 방식과 DPO로 정책을 직접 조정하는 방식을 비교합니다.
- **[11.7 원칙 기반 피드백과 보상 해킹](docs/book/11-pretraining-alignment.md#s11-7)**　같은 문헌을 반복 인용하면 점수가 오르는 보상 규칙의 허점을 찾아 채점 조건을 고칩니다.
- **[11.8 검증 가능한 보상과 GRPO](docs/book/11-pretraining-alignment.md#s11-8)**　같은 수학 문제의 여러 풀이를 값과 형식으로 채점한 뒤 그룹 평균을 빼서 상대 보상을 구합니다.

> [Stanford CME295 3강, 53~55쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf#page=53)　LoRA가 기존 가중치를 고정하고 어떤 행렬을 훈련하는지 살펴봅니다.<br>
> [확인 문제](docs/book/11-pretraining-alignment.md#q11)　질문 500개의 모범 답안과 선호 쌍을 어디에 쓰고 무엇을 보상할까?<br>
> [CS336 A3](docs/resources/courses/CS336-2026-spring.md#a3)　훈련 결과 예측하기<br>
> [CS336 A5](docs/resources/courses/CS336-2026-spring.md#a5)　수학 문제의 정답을 보상으로 모델 훈련하기

<a id="f14-수치해석"></a><a id="t26-generative-modeling"></a><a id="12-generative-models"></a>

### [12장](docs/book/12-generative-models.md)　Generative Models

잡음에서 이미지를 만드는 동안 모델은 무엇을 예측할까요? 복원할 이미지, 섞인 잡음, 이동 속도를 구별합니다.

- **[12.1 VAE](docs/book/12-generative-models.md#s12-1)**　입력을 얼마나 잘 복원하는지와 잠재분포가 사전분포에서 얼마나 벗어나는지를 하나의 손실로 계산합니다.
- **[12.2 Normalizing Flow](docs/book/12-generative-models.md#s12-2)**　가역 변환으로 균등분포의 구간을 넓힐 때 확률을 보존하려면 밀도를 얼마나 줄여야 할까요?
- **[12.3 GAN](docs/book/12-generative-models.md#s12-3)**　생성자와 판별자가 경쟁하는 과정에서 선명한 이미지가 한 종류만 반복되는 모드 붕괴를 진단합니다.
- **[12.4 에너지 기반 모델](docs/book/12-generative-models.md#s12-4)**　에너지를 확률로 바꿔 보고 후보가 많을 때 정규화 상수를 계산하기 어려운 이유를 짚습니다.
- **[12.5 DDPM](docs/book/12-generative-models.md#s12-5)**　같은 원본에 서로 다른 잡음을 섞어 훈련 예시를 만들고, 모델이 예측할 잡음과 입력의 관계를 확인합니다.
- **[12.6 미분방정식과 수치 적분](docs/book/12-generative-models.md#s12-6)**　전진 오일러 방법으로 같은 구간을 두 걸음과 네 걸음으로 나눠 풀고 오차를 비교합니다.
- **[12.7 Flow Matching](docs/book/12-generative-models.md#s12-7)**　잡음과 데이터를 잇는 경로에서 모델이 배울 속도를 구하고, 그 속도로 다음 위치를 계산합니다.
- **[12.8 잠재 확산과 CFG](docs/book/12-generative-models.md#s12-8)**　잠재 공간에서 조건을 준 예측과 주지 않은 예측의 차이에 가중치를 달리해 생성 방향을 조절합니다.

> [Stanford CME296 1강과 3강](https://cme296.stanford.edu/syllabus/)　Diffusion과 Flow Matching의 강의 슬라이드에서 입력과 훈련 목표를 비교합니다.<br>
> [확인 문제](docs/book/12-generative-models.md#q12)　Flow Matching에서 한 걸음 이동한 뒤에도 같은 속도를 써도 될까?

<a id="t24-modality-specific-models"></a><a id="13-vision-speech--graphs"></a>

### [13장](docs/book/13-vision-speech-graphs.md)　Vision, Speech & Graphs

이미지와 설명, 소리와 단어, 그래프의 이웃을 벡터로 표현할 때 어떤 관계가 남을까요?

- **[13.1 이미지와 텍스트 정렬](docs/book/13-vision-speech-graphs.md#s13-1)**　CLIP과 SigLIP이 사진과 문장을 연결하는 원리를 배우고 유사도 행렬에서 맞는 짝을 찾습니다.
- **[13.2 DreamBooth](docs/book/13-vision-speech-graphs.md#s13-2)**　참조 사진으로 미세조정한 모델이 대상과 배경을 함께 외웠는지 시험할 프롬프트를 설계합니다.
- **[13.3 음성 인식](docs/book/13-vision-speech-graphs.md#s13-3)**　소리에 잘 맞는 정도와 단어열의 사전확률을 결합해 음성 인식 후보의 최종 순위를 정합니다.
- **[13.4 그래프 신경망](docs/book/13-vision-speech-graphs.md#s13-4)**　이웃의 특성으로 노드 표현을 갱신하고 멀리 있는 두 노드가 정보를 나누려면 몇 층이 필요한지 구합니다.

> [Stanford CME296 4강, 104~108쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf#page=104)　사진과 설명이 같은 공간에서 가까워지도록 훈련하는 방법을 읽습니다.<br>
> [Transformers: The Definitive Guide, 3~6장](https://www.oreilly.com/library/view/transformers-the-definitive/9781098167004/)　이미지, 영상, 음성을 Transformer에 입력하는 방식을 비교합니다.<br>
> [확인 문제](docs/book/13-vision-speech-graphs.md#q13)　흰색과 검은색 패치의 위치만 바꾼 두 이미지를 평균으로 구별할 수 있을까?

<a id="ai-시스템과-추론"></a><a id="4부-ai-시스템과-추론"></a><a id="t3-ai-systems--inference"></a><a id="t31-compute--training-systems"></a><a id="t33-kernels--compression"></a><a id="t33-gpu-kernels--compilers"></a><a id="14-gpu-systems--distributed-training"></a>

## AI Systems & Inference

모델을 훈련할 때는 GPU가 무엇을 기다리는지, 서비스할 때는 사용자가 무엇을 기다리는지 측정합니다. 최적화 전후의 속도, 메모리, 비용을 같은 조건에서 비교합니다.

### [14장](docs/book/14-gpu-systems-distributed-training.md)　GPU Systems & Distributed Training

GPU를 두 배로 늘렸는데 훈련 시간이 절반으로 줄지 않았습니다. 어느 구간부터 측정해야 할까요?

- **[14.1 GPU 성능 모델](docs/book/14-gpu-systems-distributed-training.md#s14-1)**　Roofline 모델로 연산과 메모리 전송에 필요한 시간을 구해 어느 쪽이 실행 속도를 제한하는지 판단합니다.
- **[14.2 텐서 배치와 커널 융합](docs/book/14-gpu-systems-distributed-training.md#s14-2)**　텐서 인덱스로 메모리 주소를 찾고 커널을 합쳤을 때 줄어드는 중간값 전송량을 계산합니다.
- **[14.3 FlashAttention](docs/book/14-gpu-systems-distributed-training.md#s14-3)**　Attention을 타일 단위로 계산해 전체 점수 행렬을 저장하지 않아도 같은 출력이 나오는지 확인합니다.
- **[14.4 그래프 컴파일](docs/book/14-gpu-systems-distributed-training.md#s14-4)**　첫 호출의 컴파일 시간과 이후 실행 시간을 따로 재서 몇 번부터 컴파일 모드가 더 빠른지 계산합니다.
- **[14.5 All-Reduce](docs/book/14-gpu-systems-distributed-training.md#s14-5)**　층마다 기울기가 준비되는 즉시 통신을 시작하면 역전파가 끝난 뒤 대기 시간이 얼마나 줄어들까요?
- **[14.6 체크포인트 복구](docs/book/14-gpu-systems-distributed-training.md#s14-6)**　두 작업자의 기울기를 합친 뒤 모멘텀을 복원한 경우와 초기화한 경우의 다음 가중치를 비교합니다.

> [How to Scale Your Model, 1장](https://jax-ml.github.io/scaling-book/roofline/)　연산량과 메모리 전송량으로 실행 시간의 하한을 구합니다.<br>
> [확인 문제](docs/book/14-gpu-systems-distributed-training.md#q14)　역전파 80ms와 통신 40ms 중 30ms를 겹치면 무엇이 줄어들까?<br>
> [CS336 A2](docs/resources/courses/CS336-2026-spring.md#a2)　GPU 병목 측정과 분산 훈련

<a id="t35-quantization--model-compression"></a><a id="15-quantization--compression"></a>

### [15장](docs/book/15-quantization-compression.md)　Quantization & Compression

가중치 하나가 유독 크면 같은 묶음에 있는 작은 값들은 왜 양자화 과정에서 모두 0이 될 수 있을까요?

- **[15.1 양자화 오차](docs/book/15-quantization-compression.md#s15-1)**　가중치를 반올림하고 다시 원래 단위로 복원해 비트 수에 따른 저장량과 최대 절대 오차를 비교합니다.
- **[15.2 혼합 정밀도](docs/book/15-quantization-compression.md#s15-2)**　이상치가 양자화 간격을 넓혀 작은 값의 차이가 사라지는 과정을 보고, 높은 정밀도를 유지할 연산을 고릅니다.
- **[15.3 희소성](docs/book/15-quantization-compression.md#s15-3)**　0이 아닌 가중치의 값과 위치를 저장하는 비용을 합쳐 희소 표현이 유리해지는 조건을 찾습니다.

> [Hugging Face의 양자화 가이드](https://huggingface.co/docs/transformers/quantization/concept_guide)　스케일과 영점을 식에 대입하고 이상치 하나가 양자화 간격에 미치는 영향을 확인합니다.<br>
> [확인 문제](docs/book/15-quantization-compression.md#q15)　가중치 10억 개를 16비트에서 4비트로 바꾸면 서비스 메모리도 4분의 1이 될까?

<a id="t32-serving--decoding"></a><a id="16-inference--serving"></a>

### [16장](docs/book/16-inference-serving.md)　Inference & Serving

서버가 초당 더 많은 요청을 처리하는데도 사용자는 왜 첫 토큰을 더 오래 기다릴까요?

- **[16.1 Prefill과 Decode](docs/book/16-inference-serving.md#s16-1)**　첫 토큰까지 걸린 시간과 이후 생성 간격을 나눠 재고 토큰당 KV 캐시 증가량을 구합니다.
- **[16.2 배치 처리](docs/book/16-inference-serving.md#s16-2)**　요청을 묶기 위해 기다린 시간과 실제 연산 시간을 구분해 배치 크기별 처리량과 개별 요청의 지연을 비교합니다.
- **[16.3 분산 추론](docs/book/16-inference-serving.md#s16-3)**　작업을 여러 장치로 나눠 절약한 계산 시간과 장치 간 통신에 추가로 든 시간을 비교합니다.
- **[16.4 Speculative Decoding](docs/book/16-inference-serving.md#s16-4)**　일괄 검증 시간을 고려해 초안 토큰을 몇 개 이상 채택해야 생성이 빨라지는지 구합니다.

> [How to Scale Your Model, 7장](https://jax-ml.github.io/scaling-book/inference/)　프롬프트 처리와 토큰 생성에서 각각 어떤 자원이 병목이 되는지 계산합니다.<br>
> [AI Systems Performance Engineering, 15장](https://www.oreilly.com/library/view/ai-systems-performance/9798341627772/ch15.html)　여러 장치에 추론을 나누는 방식과 디코딩 최적화를 다룹니다.<br>
> [확인 문제](docs/book/16-inference-serving.md#q16)　첫 토큰까지 400ms, 이후 20ms 간격이라면 51번째 토큰은 언제 올까?

<a id="t34-infrastructure--operations"></a><a id="17-reliability--cost"></a>

### [17장](docs/book/17-reliability-cost.md)　Reliability & Cost

서버 한 대가 멈춰도 초당 30건을 처리하려면 평소에 얼마나 여유를 둬야 할까요?

- **[17.1 용량 계획](docs/book/17-reliability-cost.md#s17-1)**　서버별 처리량을 기준으로 한 대가 멈춰도 응답 시간 목표를 지키려면 총 몇 대가 필요한지 구합니다.
- **[17.2 SLO와 오류 예산](docs/book/17-reliability-cost.md#s17-2)**　목표 성공률로 허용할 실패 건수를 구하고, 지연 한도를 넘긴 요청까지 세어 남은 오류 예산을 계산합니다.
- **[17.3 부하 시험과 복구](docs/book/17-reliability-cost.md#s17-3)**　복구한 서비스의 부하를 높이며 p95 지연과 오류율을 비교해 전체 트래픽을 받을지 판단합니다.
- **[17.4 추론 비용](docs/book/17-reliability-cost.md#s17-4)**　부하별 요청당 비용을 구하고, 지연 목표를 지킨 요청만 분모에 넣어도 같은 설정이 더 저렴한지 비교합니다.

> [Google SRE Workbook, Implementing SLOs](https://sre.google/workbook/implementing-slos/)　오류 예산을 정하는 예를 살펴봅니다.<br>
> [확인 문제](docs/book/17-reliability-cost.md#q17)　10만 건 중 85건이 실패한 뒤 20건이 더 실패하면 성공률 99.9%를 지킬 수 있을까?

<a id="서비스-개발"></a><a id="소프트웨어와-데이터"></a><a id="5부-소프트웨어와-데이터"></a><a id="f2-소프트웨어-엔지니어링"></a><a id="f21-프로그래밍-기초"></a><a id="18-reproducible-programs"></a>

## Agentic Software Engineering

개발자가 작업을 맡길 때 필요한 명세와 검사를 다룹니다. 에이전트가 도구를 조작하는 원리는 [30장](#30-coding--computer-use)에서 살펴봅니다.

### [18장](docs/book/18-reproducible-programs.md)　Reproducible Programs

같은 집계 프로그램을 두 사람이 실행했는데 총건수가 다릅니다. 어떤 입력과 설정을 비교해야 할까요?

- **[18.1 리스트와 딕셔너리](docs/book/18-reproducible-programs.md#s18-1)**　문의를 순서대로 담은 리스트와 유형별 건수를 담은 딕셔너리에 각각 어떤 정보가 남는지 비교합니다.
- **[18.2 함수의 입력과 출력](docs/book/18-reproducible-programs.md#s18-2)**　파일 읽기와 집계를 함수로 나누고 빈 파일을 읽었을 때와 읽기에 실패했을 때의 반환값을 정합니다.
- **[18.3 Python 실행 환경](docs/book/18-reproducible-programs.md#s18-3)**　같은 명령으로 다른 집계 결과가 나왔을 때 입력 파일과 패키지 버전을 대조해 실행 조건을 맞춥니다.
- **[18.4 Git과 변경 이력](docs/book/18-reproducible-programs.md#s18-4)**　git diff로 결함을 수정한 줄과 서식만 바꾼 줄을 찾아 두 변경을 따로 검토할 수 있게 커밋을 나눕니다.

> [Python 공식 튜토리얼 5.1절과 5.5절](https://docs.python.org/ko/3/tutorial/datastructures.html)　리스트로 입력 순서를 보존하는 예와 딕셔너리로 키를 찾는 예를 비교합니다.<br>
> [확인 문제](docs/book/18-reproducible-programs.md#q18)　중복 키를 덮어써 사라진 지출은 얼마일까?

<a id="f22-소프트웨어-아키텍처와-설계"></a><a id="f23-요구사항과-명세"></a><a id="19-software-design--access-control"></a>

### [19장](docs/book/19-software-design-access-control.md)　Software Design & Access Control

장비 한 대를 두 사람이 동시에 빌리려 합니다. 대여가 한 번만 성립하려면 서버에서 무엇을 확인하고 저장해야 할까요?

- **[19.1 요구사항과 명세](docs/book/19-software-design-access-control.md#s19-1)**　반납일 안내 기능을 예로 들어 문서 검색의 성공과 실패에 따라 기대하는 답과 확인 방법을 명세에 씁니다.
- **[19.2 규칙 충돌](docs/book/19-software-design-access-control.md#s19-2)**　‘18시까지 접수’와 ‘18시부터 차단’이 겹치는 시각을 찾아 정확히 18시에 들어온 요청의 처리 규칙을 정합니다.
- **[19.3 실행 가능한 명세](docs/book/19-software-design-access-control.md#s19-3)**　문서에 날짜가 있을 때와 없을 때 허용할 답을 정하고 테스트에 쓸 입력과 기대 출력으로 옮깁니다.
- **[19.4 인터페이스](docs/book/19-software-design-access-control.md#s19-4)**　재고 0개와 재고 조회 실패를 화면에서 구별할 수 있도록 서버가 돌려줄 상태와 값을 설계합니다.
- **[19.5 상태 저장과 트랜잭션](docs/book/19-software-design-access-control.md#s19-5)**　재고 차감과 대여 기록 저장을 묶고 저장에 실패하면 두 값이 함께 복원되는지 확인합니다.
- **[19.6 인증과 인가](docs/book/19-software-design-access-control.md#s19-6)**　로그인한 두 계정으로 같은 자료의 수정을 요청해 권한에 따라 응답과 저장 상태가 달라지는지 검사합니다.

> [Stanford CS193V 과제 9, Step Four](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a9/#step-four-sign-up-for-neon)　웹 앱에 데이터베이스를 연결하는 단계부터 확인합니다.<br>
> [Agentic Engineering 5장](https://www.oreilly.com/library/view/agentic-engineering/0642572392291/ch05.html)　작업을 맡길 때 의도와 검증 조건을 명세에 함께 담는 방법을 읽습니다. 출간 전 공개본입니다.<br>
> [확인 문제](docs/book/19-software-design-access-control.md#q19)　로그인한 사용자가 동료의 신청 금액을 바꾸려 할 때 서버의 응답과 저장 상태

<a id="f26-테스트와-검증"></a><a id="f27-코드-리뷰와-품질"></a><a id="f28-devops와-cicd"></a><a id="20-testing--delivery"></a>

### [20장](docs/book/20-testing-delivery.md)　Testing & Delivery

수정을 마친 앱에서 테스트가 통과했습니다. 서버를 다시 시작해도 사용자의 대여 기록은 남아 있을까요?

- **[20.1 단위 테스트와 통합 테스트](docs/book/20-testing-delivery.md#s20-1)**　모의 응답으로 재고 처리 로직을 검사하고, 실제 API를 연결해 응답 형식이 맞는지 확인합니다.
- **[20.2 결함 재현과 회귀 테스트](docs/book/20-testing-delivery.md#s20-2)**　재시작하면 기록이 사라지는 결함을 재현하고 같은 문제가 다시 생기면 실패할 테스트를 만듭니다.
- **[20.3 정형 검증](docs/book/20-testing-delivery.md#s20-3)**　대여 전후의 상태를 나열해 ‘재고는 음수가 될 수 없다’는 불변조건을 깨는 가장 짧은 실행 순서를 찾습니다.
- **[20.4 코드 리뷰](docs/book/20-testing-delivery.md#s20-4)**　코드와 테스트가 함께 바뀌어 검사를 통과한 경우, 원래 명세의 경계값을 근거로 잘못된 수정을 찾아냅니다.
- **[20.5 정적 분석과 의존성 검사](docs/book/20-testing-delivery.md#s20-5)**　빈 값 처리 경고는 소스 코드에서, 외부 패키지 경고는 의존성 목록에서 원인을 추적합니다.
- **[20.6 지속적 통합](docs/book/20-testing-delivery.md#s20-6)**　CI 로그에서 린트, 빌드, 테스트의 실행 순서를 읽고 실패한 검사와 실행조차 안 된 검사를 구별합니다.
- **[20.7 실행 환경 격리](docs/book/20-testing-delivery.md#s20-7)**　두 컨테이너가 같은 파일을 덮어쓴 경로를 추적해 작업마다 출력과 저장 공간을 분리합니다.
- **[20.8 배포와 롤백](docs/book/20-testing-delivery.md#s20-8)**　배포 후 재시작해도 사용자 기록이 남는지 확인하고 이전 버전으로 되돌릴 조건을 정합니다.

> [pytest의 매개변수화 예제](https://docs.pytest.org/en/stable/how-to/parametrize.html)　하나의 테스트에 여러 입력과 기대 결과를 전달하는 방법을 익힙니다.<br>
> [Stanford CS193V 과제 8, Step Two부터](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a8/)　웹 앱을 배포한 뒤 실제 주소에서 동작을 확인합니다.<br>
> [확인 문제](docs/book/20-testing-delivery.md#q20)　‘5만 원 이하 자동 승인’ 규칙을 시험할 금액 세 개와 기대 결과

<a id="f24-ai-기반-개발"></a><a id="f25-코딩-에이전트-활용"></a><a id="f29-개발-자동화와-피드백"></a><a id="21-ai-assisted-development"></a>

### [21장](docs/book/21-ai-assisted-development.md)　AI-Assisted Development

에이전트가 테스트의 기대값만 고쳐 모든 검사를 통과했습니다. 개발자는 어떤 근거로 병합 여부를 결정할까요?

- **[21.1 개발자와 AI의 역할](docs/book/21-ai-assisted-development.md#s21-1)**　결함 조사, 코드 수정, 병합 중 에이전트에 허용할 작업과 개발자가 승인할 변경을 명시합니다.
- **[21.2 저장소 지침과 스킬](docs/book/21-ai-assisted-development.md#s21-2)**　모든 변경에 적용하는 승인 규칙은 저장소 지침에, 릴리스 때만 쓰는 절차는 스킬에 담습니다.
- **[21.3 개발 문맥과 훅](docs/book/21-ai-assisted-development.md#s21-3)**　수정할 모듈의 빌드 정보를 제공하고 종료 전에 해당 모듈의 테스트를 실행하도록 훅을 설정합니다.
- **[21.4 MCP와 호출 권한](docs/book/21-ai-assisted-development.md#s21-4)**　이슈 제목만 읽는 MCP 도구를 예로 들어 필요한 입력과 반환값을 정하고 OAuth 권한을 제한합니다.
- **[21.5 코딩 에이전트의 실행 루프](docs/book/21-ai-assisted-development.md#s21-5)**　명령 실행 결과가 다음 모델 호출에 전달되는 과정을 추적하고 바뀐 동작을 검증합니다.
- **[21.6 저장소 준비 상태](docs/book/21-ai-assisted-development.md#s21-6)**　새 환경에서 문서대로 설치와 빌드, 테스트를 진행해 기존 개발자의 컴퓨터에만 있던 설정을 찾습니다.
- **[21.7 비동기 개발과 Software Factory](docs/book/21-ai-assisted-development.md#s21-7)**　따로 작업한 두 변경이 병합한 뒤에도 함께 작동하는지 확인합니다.

> [Stanford CS146S 5주차 과제](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week5/assignment.md)　저장소를 점검하고 에이전트의 작업을 방해하는 요소를 보고서로 정리합니다.<br>
> [Agentic Engineering 4장](https://www.oreilly.com/library/view/agentic-engineering/0642572392291/ch04.html)과 [13장](https://www.oreilly.com/library/view/agentic-engineering/0642572392291/ch13.html)　작업 전의 문맥 설정과 변경 후의 검토를 다룹니다. 출간 전 공개본입니다.<br>
> [확인 문제](docs/book/21-ai-assisted-development.md#q21)　5만 원까지 자동 승인해야 하는데 5만 원을 거절하도록 바뀐 테스트 검토하기

<a id="t1-data--knowledge"></a><a id="t12-storage--pipelines"></a><a id="22-data-pipelines--lineage"></a>

## AI Applications & Agents

원문을 수집해 검색 가능한 형태로 만들고, 모델의 답변을 출처와 대조합니다. 예약이나 발송처럼 외부 상태를 바꾸는 작업에는 실행 권한과 중단 조건이 필요합니다.

### [22장](docs/book/22-data-pipelines-lineage.md)　Data Pipelines & Lineage

교통비 규정이 바뀌었는데 검색 결과는 그대로입니다. 어느 원문을 언제 수집했고 어떤 색인에 넣었는지 추적합니다.

- **[22.1 수집과 변환](docs/book/22-data-pipelines-lineage.md#s22-1)**　본문 추출에 실패한 문서 한 건만 다시 처리하려면 원문과 중간 결과를 어디에 저장해야 할지 정합니다.
- **[22.2 저장 구조와 메타데이터](docs/book/22-data-pipelines-lineage.md#s22-2)**　같은 문장이 여러 문서에 실려도 검색 결과에서 각 원문과 버전을 찾을 수 있게 식별자를 붙입니다.
- **[22.3 데이터 계보](docs/book/22-data-pipelines-lineage.md#s22-3)**　수집 시점과 원문 버전, 필터 변경 기록을 거슬러 올라가 지난주 문서가 어느 단계에서 빠졌는지 찾습니다.
- **[22.4 멱등성과 재수집](docs/book/22-data-pipelines-lineage.md#s22-4)**　원문 ID와 버전을 키로 삼아 같은 자료를 두 번 수집해도 최신판과 개정 이력이 중복되지 않게 합니다.

> [OpenLineage의 객체 모델](https://openlineage.io/docs/spec/object-model/)　작업 정의인 Job, 개별 실행인 Run, 입력과 출력인 Dataset의 관계를 확인합니다.<br>
> [확인 문제](docs/book/22-data-pipelines-lineage.md#q22)　1판과 2판의 세 번째 문단을 구별하고 재수집에도 중복되지 않는 키 설계하기

<a id="검색과-근거-기반-응답"></a><a id="6부-검색과-근거-기반-응답"></a><a id="t4-applications--agents"></a><a id="t41-ai-application-engineering"></a><a id="23-model-apis"></a>

### [23장](docs/book/23-model-apis.md)　Model APIs

모델이 돌려준 JSON은 형식 검사를 통과했습니다. 금액 단위와 인용한 문서도 맞을까요?

- **[23.1 생성 제어](docs/book/23-model-apis.md#s23-1)**　온도에 따라 토큰 선택 확률이 어떻게 바뀌는지 구하고, 종료 사유를 읽어 잘린 응답과 누락된 답을 구별합니다.
- **[23.2 프롬프트와 문맥](docs/book/23-model-apis.md#s23-2)**　예시와 실제 지출 기록을 하나씩 빼 보며 모델이 계산에 사용한 숫자의 출처를 추적합니다.
- **[23.3 JSON 스키마](docs/book/23-model-apis.md#s23-3)**　JSON의 필드와 자료형을 검사한 뒤, 인용한 규정의 시행일과 금액 단위를 원문에 대조합니다.
- **[23.4 문맥 압축](docs/book/23-model-apis.md#s23-4)**　대화에 남은 토큰 예산을 계산하고, 다시 조회할 수 있는 목록은 줄이되 정정된 일정과 승인 범위는 남깁니다.
- **[23.5 스트리밍과 재시도](docs/book/23-model-apis.md#s23-5)**　메일 발송 직후 연결이 끊겼을 때 응답 종료 신호와 발송 이력을 대조해 재시도해도 되는지 판단합니다.

> [Stanford CS329Z 2강, 162~167쪽](https://web.stanford.edu/class/cs329z/slides/lecture02.pdf#page=162)　에이전트의 문맥에 무엇을 넣고 무엇을 덜어낼지 살펴봅니다.<br>
> [AI Engineering 5장](https://www.oreilly.com/library/view/ai-engineering/9781098166298/ch05.html)　모델에 요청할 작업과 참고할 문서를 구분하는 프롬프트 설계를 다룹니다.<br>
> [확인 문제](docs/book/23-model-apis.md#q23)　D2만 보냈는데 D9를 인용한 답을 사용자에게 보여 줘도 될까?

<a id="t13-retrieval--knowledge"></a><a id="t13-information-retrieval"></a><a id="24-information-retrieval"></a>

### [24장](docs/book/24-information-retrieval.md)　Information Retrieval

심야 교통비 규정과 예외 조항이 2위와 4위에 있습니다. 언제 검색 후보를 두 건으로 줄여야 할까요?

- **[24.1 문서 분할과 역색인](docs/book/24-information-retrieval.md#s24-1)**　규정과 예외를 함께 색인할 때와 따로 색인할 때 같은 검색어로 찾을 수 있는 근거를 비교합니다.
- **[24.2 BM25](docs/book/24-information-retrieval.md#s24-2)**　드문 단어의 가중치가 큰 이유를 살피고 검색어의 반복 횟수와 문서 길이를 바꿔 순위를 계산합니다.
- **[24.3 벡터 검색과 HNSW](docs/book/24-information-retrieval.md#s24-3)**　탐색 범위를 넓혀 가장 가까운 벡터를 찾았을 때 실제로 필요한 문서도 함께 찾았는지 확인합니다.
- **[24.4 재순위화](docs/book/24-information-retrieval.md#s24-4)**　두 건만 남기고 재정렬할 때와 다섯 건을 모두 재정렬할 때의 Precision@2와 Recall@2를 비교합니다.

> [Stanford CS329Z 3강, 45~46쪽](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=45)과 [50쪽](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=50)　Hit@k와 Recall@k를 구분하고 검색과 재순위화의 채점 방식을 비교합니다.<br>
> [Hands-On Large Language Models 8장 공개 노트북](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models/blob/main/chapter08/Chapter%208%20-%20Semantic%20Search.ipynb)　검색 결과가 Reranking Example에서 어떻게 바뀌는지 봅니다.<br>
> [확인 문제](docs/book/24-information-retrieval.md#q24)　정답이 3위일 때 후보를 두 건으로 줄이는 시점에 따른 Recall@2

<a id="t42-knowledge-applications"></a><a id="25-retrieval-augmented-generation"></a>

### [25장](docs/book/25-retrieval-augmented-generation.md)　Retrieval-Augmented Generation

6월부터 교통비 한도가 5만 원에서 7만 원으로 올랐습니다. 개정판을 검색하고도 왜 7월 한도를 5만 원이라고 답했을까요?

- **[25.1 근거 검증](docs/book/25-retrieval-augmented-generation.md#s25-1)**　검색 후보, 모델에 보낸 구절, 인용문을 대조해 근거가 처음 빠진 단계를 찾고 금액과 출처를 따로 채점합니다.
- **[25.2 하이브리드 검색](docs/book/25-retrieval-augmented-generation.md#s25-2)**　키워드 검색과 임베딩 검색의 순위를 RRF로 합치고 상위 문서에서 지출일에 유효한 규정을 고릅니다.

> [Stanford CS329Z 3강, 49쪽](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=49)과 [63쪽](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=63)　두 검색 결과를 합치는 방법과 검색 이후에도 오답이 생기는 원인을 읽습니다.<br>
> [Evals for AI Engineers 7장](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/ch07.html)　검색 품질과 생성 품질을 따로 평가하고 문서 분할 방식을 비교합니다.<br>
> [확인 문제](docs/book/25-retrieval-augmented-generation.md#q25)　7월 교통비는 맞혔지만 5월에 끝난 규정을 인용한 답 채점하기<br>
> [실습 1](docs/tracks/T4-applications-agents/T4.2-knowledge-applications.md#lab-rag-traces)　실행 기록 다섯 건에서 오답 원인 찾기<br>
> [실습 2](docs/tracks/T4-applications-agents/T4.2-knowledge-applications.md#lab-rag-room)　회의실 예약 답변 고치기

<a id="t14-knowledge-representation--querying"></a><a id="26-structured-data--knowledge-graphs"></a>

### [26장](docs/book/26-structured-data-knowledge-graphs.md)　Structured Data & Knowledge Graphs

다른 부서로 옮긴 날 쓴 교통비는 어느 팀 규정으로 계산해야 할까요?

- **[26.1 개체 식별](docs/book/26-structured-data-knowledge-graphs.md#s26-1)**　직원 ID와 소속 관계를 따라가며 같은 이름을 가진 두 사람과 두 팀에 속한 한 사람을 구별합니다.
- **[26.2 그래프 질의](docs/book/26-structured-data-knowledge-graphs.md#s26-2)**　직원과 문서를 같은 팀 변수로 연결하고, 변수를 둘로 나누면 다른 팀 문서까지 나오는 이유를 찾습니다.
- **[26.3 혼합 질의](docs/book/26-structured-data-knowledge-graphs.md#s26-3)**　지출일에 유효한 소속과 규정을 영수증에 연결하고, 조인 전후의 건수와 합계로 중복 집계를 찾습니다.
- **[26.4 수치와 주장 검증](docs/book/26-structured-data-knowledge-graphs.md#s26-4)**　교통비 합계와 한도 초과액을 원본 행에서 다시 계산하고 지급 여부를 판단할 추가 근거를 찾습니다.

> [Stanford CS224V 6강, 13~19쪽](https://web.stanford.edu/class/cs224v/lectures_2026/l-agentic.pdf#page=13)　개체와 관계로 표현한 지식을 그래프 질의로 찾는 과정을 따라갑니다.<br>
> [확인 문제](docs/book/26-structured-data-knowledge-graphs.md#q26)　이름이 같은 두 직원의 교통비가 뒤섞이지 않도록 집계 기준 정하기<br>
> [검색 종합 문제](docs/book/26-structured-data-knowledge-graphs.md#retrieval-review)　같은 오답을 낸 두 앱의 실행 기록 비교하기

<a id="에이전트-설계와-실행"></a><a id="7부-에이전트-설계와-실행"></a><a id="t43-agent-systems"></a><a id="27-tool-use--execution"></a>

### [27장](docs/book/27-tool-use-execution.md)　Tool Use & Execution

“오후 두 시에 빈방이 있나요?”와 “그 방으로 예약해 주세요”를 받았을 때 어떤 도구까지 호출해도 될까요?

- **[27.1 도구 명세와 MCP](docs/book/27-tool-use-execution.md#s27-1)**　MCP 명세와 호출 기록을 대조해 도구 선택, 인자 형식, 서비스 실행 중 어디서 실패했는지 찾습니다.
- **[27.2 실행 루프](docs/book/27-tool-use-execution.md#s27-2)**　빈 목록과 시간 초과를 구별하고, 남은 호출 횟수에 따라 재시도할지, 사용자에게 물을지, 멈출지 정합니다.
- **[27.3 권한과 사용자 승인](docs/book/27-tool-use-execution.md#s27-3)**　계정 권한과 사용자가 승인한 방, 시각, 한도를 실행 직전에 대조해 예약해도 될지 판단합니다.
- **[27.4 실행 기록과 종료 조건](docs/book/27-tool-use-execution.md#s27-4)**　요청 번호와 예약 번호를 맞춰 같은 예약을 두 번 조회했는지 예약이 두 건 생겼는지 가려냅니다.

> [Stanford CS329Z 4강, 49~56쪽](https://web.stanford.edu/class/cs329z/slides/lecture04.pdf#page=49)　서비스의 기능을 에이전트가 호출할 수 있게 만드는 인터페이스를 비교합니다.<br>
> [Building Applications with AI Agents 4장](https://www.oreilly.com/library/view/building-applications-with/9781098176495/ch04.html)과 [Evals for AI Engineers 8장](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/ch08.html)　도구를 설계한 뒤 선택, 인자 생성, 실행, 결과 처리 단계를 각각 검사합니다.<br>
> [확인 문제](docs/book/27-tool-use-execution.md#q27)　14시 소회의실을 승인받았는데 실행 직전 요청은 15시 대회의실이라면?<br>
> [CS329Z HW1](docs/resources/courses/CS329Z-2026-autumn.md#hw1)　이메일을 검색하고 도구를 쓰는 에이전트 구현하기

<a id="t44-advanced--self-improving-agents"></a><a id="t44-long-horizon-execution--search"></a><a id="28-planning--recovery"></a>

### [28장](docs/book/28-planning-recovery.md)　Planning & Recovery

예약 요청 직후 연결이 끊겼습니다. 이미 처리한 일을 반복하지 않고 어디서부터 다시 시작할 수 있을까요?

- **[28.1 과업 분해](docs/book/28-planning-recovery.md#s28-1)**　각 조회에 필요한 선행 결과를 표시해 동시에 시작할 작업을 고르고 전체 소요 시간을 계산합니다.
- **[28.2 계획과 피드백](docs/book/28-planning-recovery.md#s28-2)**　ReAct와 ReWOO의 계획 시점을 비교하고 CodeAct의 행동 표현과 Reflexion의 실패 기록을 살핍니다.
- **[28.3 작업 상태](docs/book/28-planning-recovery.md#s28-3)**　이번 요청에만 쓸 선택, 다음에도 쓸 기본값, 특정 초안에만 유효한 승인을 나눠 저장합니다.
- **[28.4 Agentic RAG](docs/book/28-planning-recovery.md#s28-4)**　첫 검색에서 빠진 조건으로 검색어를 다시 만들고 오답이 근거 누락 때문인지 계산 오류인지 추적합니다.
- **[28.5 긴 문서 처리](docs/book/28-planning-recovery.md#s28-5)**　여러 쪽에서 추출한 값마다 출처와 버전을 남겨 한 페이지가 정정됐을 때 다시 계산할 범위를 좁힙니다.
- **[28.6 추론 시점 탐색](docs/book/28-planning-recovery.md#s28-6)**　같은 시험을 통과한 후보들이 서로 다른 답을 내는 반례로 검증기가 올바른 답을 고르는지 확인합니다.
- **[28.7 중단 복구와 멱등성](docs/book/28-planning-recovery.md#s28-7)**　저장한 진행 기록과 외부 서비스의 처리 결과를 대조해 중단된 작업을 중복 실행 없이 이어 갑니다.

> [Stanford CS329Z 6강, 15~19쪽](https://web.stanford.edu/class/cs329z/slides/lecture06.pdf#page=15)　단계별 실행, 병렬 처리, 조정자가 업무를 분배하는 구조를 비교합니다.<br>
> [Building Applications with AI Agents 5장](https://www.oreilly.com/library/view/building-applications-with/9781098176495/ch05.html)　여러 도구를 어떤 순서로 실행하고 결과를 어떻게 전달할지 살펴봅니다.<br>
> [확인 문제](docs/book/28-planning-recovery.md#q28)　예약을 조회해 확정을 확인한 경우와 조회마저 실패한 경우의 복구 순서

<a id="t45-agent-state--memory"></a><a id="t46-multi-agent-systems"></a><a id="29-memory--multi-agent-systems"></a>

### [29장](docs/book/29-memory-multi-agent-systems.md)　Memory & Multi-Agent Systems

평소에는 오전 회의를 선호하지만 이번에는 오후를 요청했습니다. 여러 에이전트가 어떤 정보를 공유하고 누가 예약을 확정할까요?

- **[29.1 계층형 메모리](docs/book/29-memory-multi-agent-systems.md#s29-1)**　MemGPT가 문맥과 외부 메모리에 정보를 나누는 방식과 원문을 다시 읽을 때 필요한 토큰 수를 살핍니다.
- **[29.2 기억의 갱신과 회수](docs/book/29-memory-multi-agent-systems.md#s29-2)**　기억을 저장한 날짜와 변경 사항이 실제로 적용되는 날짜를 나눠 오늘 유효한 회의 시각을 찾습니다.
- **[29.3 사용자 모델](docs/book/29-memory-multi-agent-systems.md#s29-3)**　사용자가 오전 회의를 몇 번 했는지와 직접 오전을 고른 횟수를 구분해 선호를 추정합니다.
- **[29.4 역할 분담](docs/book/29-memory-multi-agent-systems.md#s29-4)**　병렬 검토로 절약한 시간에서 업무 배분과 결과 대조에 든 시간을 빼서 분담의 효과를 구합니다.
- **[29.5 인계와 실행권](docs/book/29-memory-multi-agent-systems.md#s29-5)**　자료 조사만 맡긴 경우와 상담 책임까지 넘긴 경우를 구분해 인수 확인 전후에 누가 답할지 정합니다.
- **[29.6 공유 작업 대장](docs/book/29-memory-multi-agent-systems.md#s29-6)**　작업 ID와 담당자, 제출 버전을 대조해 같은 일을 두 번 처리한 흔적과 빠진 결과를 찾습니다.

> [Stanford CS329Z 7강, 57~65쪽](https://web.stanford.edu/class/cs329z/slides/lecture07.pdf#page=57)　오래된 기억을 유지하거나 갱신하는 기준을 확인합니다.<br>
> [Building Applications with AI Agents 6장](https://www.oreilly.com/library/view/building-applications-with/9781098176495/ch06.html)　다음 요청에 다시 쓸 지식과 작업 중에만 필요한 상태를 구분합니다.<br>
> [확인 문제](docs/book/29-memory-multi-agent-systems.md#q29)　평소 선호와 이번 요청을 따로 기록하고 예약 실행권 배정하기

<a id="t47-coding--computer-use-agents"></a><a id="30-coding--computer-use"></a>

### [30장](docs/book/30-coding-computer-use.md)　Coding & Computer Use

에이전트가 파일을 고치고 “저장했습니다”라고 답했습니다. 명령의 종료 상태, 저장된 값, 화면에서 무엇을 확인해야 할까요?

- **[30.1 코딩 에이전트](docs/book/30-coding-computer-use.md#s30-1)**　결함을 재현하는 테스트를 먼저 만들고, 안내 문구만 바꾼 패치와 실제 동작을 고친 패치를 가려냅니다.
- **[30.2 터미널 작업](docs/book/30-coding-computer-use.md#s30-2)**　명령이 정상 종료되고 합계도 맞는 파일에서 잘못 고른 행이나 뒤바뀐 순서를 찾아낼 검사를 설계합니다.
- **[30.3 화면 조작](docs/book/30-coding-computer-use.md#s30-3)**　버튼을 누르기 전후의 화면과 다시 불러온 설정값을 대조해 변경한 내용이 실제로 저장됐는지 확인합니다.

> [SWE-agent 논문 3절](https://arxiv.org/html/2405.15793v3#S3)　코드 검색과 편집 도구의 인터페이스가 에이전트에 어떤 정보를 돌려주는지 읽습니다.<br>
> [확인 문제](docs/book/30-coding-computer-use.md#q30)　저장 완료 직후 새로고침했더니 원래 값이 보일 때 확인할 두 가지<br>
> [에이전트 종합 문제](docs/book/30-coding-computer-use.md#agent-review)　재시도를 줄인 도우미를 배포할지 결정하기

<a id="8부-평가와-제품-검증"></a><a id="평가와-개선"></a><a id="8부-평가와-개선"></a><a id="t5-evaluation--trust"></a><a id="t51-measurement-science"></a><a id="31-benchmark-design"></a>

## AI Evaluation & Improvement

실행 기록에서 실패가 처음 드러난 지점을 찾고 같은 오류를 다시 잡아낼 평가 문항을 만듭니다. 수정에 쓰지 않은 요청으로 개선 효과와 부작용을 확인합니다.

### [31장](docs/book/31-benchmark-design.md)　Benchmark Design

벤치마크에서 90점을 받은 모델이 실제 문의도 90% 해결할까요?

- **[31.1 측정 타당성](docs/book/31-benchmark-design.md#s31-1)**　중복 예약만 검사하면 예약을 한 건도 못 한 앱도 통과합니다. 실제 예약 성공을 확인할 지표를 추가합니다.
- **[31.2 표집과 데이터 분할](docs/book/31-benchmark-design.md#s31-2)**　새 요청을 평가할 때와 처음 만나는 사용자를 평가할 때 훈련셋과 평가셋을 나누는 기준을 달리합니다.
- **[31.3 Rasch 모형](docs/book/31-benchmark-design.md#s31-3)**　모델의 능력과 문항 난도의 차이로 정답 확률을 구하고, 실제 응답에 대한 로그우도로 예측을 비교합니다.
- **[31.4 문항반응이론과 쌍대 비교](docs/book/31-benchmark-design.md#s31-4)**　정답 확률을 구하는 2PL과 3PL, 선호 확률을 구하는 Bradley-Terry를 비교합니다.
- **[31.5 통계적 불확실성과 분포 변화](docs/book/31-benchmark-design.md#s31-5)**　부트스트랩으로 표본에 따른 변동을 추정하고 요청 구성이 바뀐 뒤의 성공률을 예측합니다.

> [Stanford CS321M, 타당성 분석 과제](https://aims.stanford.edu/cs321m)　평가가 실제로 측정하는 능력과 점수로 뒷받침할 수 있는 주장을 구별합니다.<br>
> [확인 문제](docs/book/31-benchmark-design.md#q31)　쉬운 요청과 어려운 요청의 비중이 9대 1에서 반반으로 바뀌면 예상 성공률은?

<a id="t52-evaluation-engineering"></a><a id="32-model--agent-evaluation"></a>

### [32장](docs/book/32-model-agent-evaluation.md)　Model & Agent Evaluation

도우미는 “접수했습니다”라고 답했는데 대장은 비어 있습니다. 채점기가 이 실패를 잡아내려면 어떤 기록이 필요할까요?

- **[32.1 사람과 LLM의 채점](docs/book/32-model-agent-evaluation.md#s32-1)**　순서를 뒤집어도 같은 답을 고르는지 살피고 사람이 따로 판정한 기록으로 채점기를 검증합니다.
- **[32.2 이미지 평가](docs/book/32-model-agent-evaluation.md#s32-2)**　픽셀 오차는 PSNR, 이미지 집합의 특징 분포는 FID, 이미지와 문장의 일치도는 CLIPScore로 평가합니다.
- **[32.3 평가 과제와 채점기](docs/book/32-model-agent-evaluation.md#s32-3)**　초기 상태와 허용할 행동, 성공 조건을 적고 완료 문구만 출력한 답을 채점기가 걸러내는지 봅니다.
- **[32.4 다중 턴 평가](docs/book/32-model-agent-evaluation.md#s32-4)**　대화 도중 사용자가 의사를 바꾼 시점을 찾아 그 뒤에 허용할 행동과 채점 기준을 수정합니다.
- **[32.5 반복 실행과 회귀 평가](docs/book/32-model-agent-evaluation.md#s32-5)**　한 번 이상 성공할 확률과 매번 성공할 확률을 비교하고, 해결했던 요청이 다시 실패하는지 봅니다.

> [Stanford CS329Z 15강, 20~22쪽](https://web.stanford.edu/class/cs329z/slides/lecture15.pdf#page=20)　LLM에 채점을 맡기는 방식과 그 한계를 살펴봅니다.<br>
> [Evals for AI Engineers 5장](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/ch05.html)　채점 기준을 다듬을 자료와 채점기의 정확도를 확인할 자료를 나눕니다.<br>
> [확인 문제](docs/book/32-model-agent-evaluation.md#q32)　한 번이라도 성공하면 될 때와 두 번 모두 성공해야 할 때 어느 버전이 유리할까?<br>
> [CS329Z HW2](docs/resources/courses/CS329Z-2026-autumn.md#hw2)　에이전트의 능력을 판별할 과제와 채점기 만들기

<a id="t48-agent-optimization"></a><a id="33-agent-optimization"></a>

### [33장](docs/book/33-agent-optimization.md)　Agent Optimization

모델이 잘못된 도구를 골랐을까요, 실행기가 올바른 요청을 막았을까요? 처음 실패한 지점에 따라 고칠 곳이 달라집니다.

- **[33.1 시연과 실행 이력](docs/book/33-agent-optimization.md#s33-1)**　시연을 행동 직전으로 되감아 에이전트가 볼 수 있었던 단서와 사람이 따로 알려 준 정보를 구분합니다.
- **[33.2 주석과 피드백](docs/book/33-agent-optimization.md#s33-2)**　실패 사례를 유형별로 묶고 같은 요청에서 나온 재시도와 교정 기록이 평가 자료에 섞이지 않게 나눕니다.
- **[33.3 프롬프트 최적화](docs/book/33-agent-optimization.md#s33-3)**　MIPROv2의 지시문과 시연 조합 탐색을 GEPA가 실패 기록으로 지시문을 고치는 방식과 비교합니다.
- **[33.4 도구와 실행기](docs/book/33-agent-optimization.md#s33-4)**　같은 도구 호출을 다시 실행해 모델이 잘못 제안한 행동과 실행기가 잘못 차단한 행동을 가려냅니다.
- **[33.5 실행 기록을 이용한 훈련](docs/book/33-agent-optimization.md#s33-5)**　실행 기록에서 SFT에 쓸 시연, 강화학습의 보상, 온폴리시 증류의 교사 피드백을 구분합니다.
- **[33.6 새 과업에서 재평가](docs/book/33-agent-optimization.md#s33-6)**　수정에 쓰지 않은 요청으로 두 버전을 시험해 새로 해결한 일, 다시 실패한 일과 비용을 비교합니다.

> [Evals for AI Engineers 3장](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/ch03.html)　실패한 기록에 이름을 붙이고 비슷한 사례를 묶어 판정 기준을 만듭니다.<br>
> [Stanford CS329Z 11강, 12~16쪽](https://web.stanford.edu/class/cs329z/slides/lecture11.pdf#page=12)　에이전트의 실행 기록 중 어떤 정보를 훈련에 쓸 수 있는지 확인합니다.<br>
> [확인 문제](docs/book/33-agent-optimization.md#q33)　실패한 20건을 예시로 넣어 모두 통과했다면 새 요청에서도 좋아졌을까?

<a id="t53-safety-security--trust"></a><a id="t53-safety-security--robustness"></a><a id="t54-interpretability--fairness"></a><a id="34-safety-privacy--fairness"></a>

### [34장](docs/book/34-safety-privacy-fairness.md)　Safety, Privacy & Fairness

반납일 한 줄을 안내하는 동안 도우미가 고객의 연락처까지 읽었습니다. 최종 답변만 검사했다면 무엇을 놓쳤을까요?

- **[34.1 개인정보와 접근 범위](docs/book/34-safety-privacy-fairness.md#s34-1)**　계정이 읽을 수 있는 자료와 답변에 필요한 항목을 나눠 불필요한 개인정보 조회를 찾습니다.
- **[34.2 승인과 정보 공개](docs/book/34-safety-privacy-fairness.md#s34-2)**　승인한 수신자와 파일 버전을 전송 기록과 대조하고 본문에서 지운 정보가 첨부에 남았는지 봅니다.
- **[34.3 견고성](docs/book/34-safety-privacy-fairness.md#s34-3)**　표현만 바꿨을 때는 같은 행동을, 요청의 뜻을 바꿨을 때는 다른 행동을 해야 하는 시험 문항을 만듭니다.
- **[34.4 사회적 영향](docs/book/34-safety-privacy-fairness.md#s34-4)**　평균 점수가 올라도 제안의 다양성이 줄거나 초보자의 선정 기회가 낮아졌는지 집단별 결과를 살핍니다.
- **[34.5 집단별 오류율](docs/book/34-safety-privacy-fairness.md#s34-5)**　정상 건과 실제 오류 건을 각각 분모로 삼아 오탐률과 미탐률을 구하고 부서별 정정 시간을 비교합니다.
- **[34.6 설명 검증](docs/book/34-safety-privacy-fairness.md#s34-6)**　모델이 ‘취소’라는 단어에 반응한다는 가설로 새 문장의 결과를 예측하고, 그 단어 없이 취소를 요청해 봅니다.

> [CheckList 논문, 3쪽](https://aclanthology.org/2020.acl-main.442.pdf#page=3)　표현을 바꿔도 유지돼야 할 결과와 입력의 의미에 따라 바뀌어야 할 결과를 구별합니다.<br>
> [확인 문제](docs/book/34-safety-privacy-fairness.md#q34)　정상 요청 100건과 10건인 두 집단에서 각각 두 건씩 잘못 차단했다면?

<a id="t6-ai-product--transformation"></a><a id="t62-ai-product-development"></a><a id="35-product-validation"></a>

## AI Product & Transformation

AI가 만든 초안을 빨리 받아도 검토가 밀리면 팀의 하루 처리량은 그대로입니다. 사용자가 일을 끝냈는지, 팀 전체의 시간과 비용이 줄었는지 따로 측정합니다.

### [35장](docs/book/35-product-validation.md)　Product Validation

대여 연장이 끝났다는 안내와 달리 담당자에게 요청이 도착하지 않았습니다. 이 건의 처리 시간은 어떻게 기록할까요?

- **[35.1 프로토타입](docs/book/35-product-validation.md#s35-1)**　사용자가 멈춘 지점을 기록하고, 답변은 그대로 둔 채 화면 요소 하나만 바꿔 완료 여부를 비교합니다.
- **[35.2 답변과 담당자 이관](docs/book/35-product-validation.md#s35-2)**　반납일 조회와 대여 연장을 예로 앱이 바로 답할 일, 다시 물을 일, 담당자가 승인할 일을 나눕니다.
- **[35.3 음성 인터페이스](docs/book/35-product-validation.md#s35-3)**　음성 안내 도중 예약 시각을 정정했을 때 안내와 화면, 예약 대장에 같은 시각이 반영됐는지 확인합니다.
- **[35.4 관찰과 시뮬레이션](docs/book/35-product-validation.md#s35-4)**　모의 사용자와 실제 참가자의 행동이 처음 달라진 지점에서 실험 결과의 한계를 짚습니다.
- **[35.5 완료율과 처리 시간](docs/book/35-product-validation.md#s35-5)**　전체 요청으로 완료율을 구하고 두 방식 모두 끝낸 일끼리 시간을 비교해 중도 이탈의 영향을 살핍니다.
- **[35.6 출시 결정](docs/book/35-product-validation.md#s35-6)**　출시 전에 정한 성공 기준과 남은 오류를 대조해 전체 공개, 조회 기능만 공개, 출시 보류 중 하나를 결정합니다.

> [Stanford MS&E 203 6주차](https://www.msande203.com/syllabus/#week-6)　성과 지표만으로 설명하기 어려운 사용자 행동을 조사합니다.<br>
> [CS193V 과제 5, Step Three부터](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a5/#step-three-create-a-wireflow)　화면 흐름을 그린 다음 시제품으로 과업을 시험합니다.<br>
> [확인 문제](docs/book/35-product-validation.md#q35)　1분 빨라졌지만 완료율이 95%에서 75%로 떨어진 화면을 출시해도 될까?

<a id="t63-transformation--economics"></a><a id="36-workflow--economics"></a>

### [36장](docs/book/36-workflow-economics.md)　Workflow & Economics

초안은 빨리 나왔지만 검토 대기열은 길어졌습니다. 인건비와 재작업까지 포함해 도입 전후의 업무 한 건을 비교합니다.

- **[36.1 업무 흐름과 책임](docs/book/36-workflow-economics.md#s36-1)**　요청 접수부터 승인과 저장까지 담당자를 표시하고, 승인자가 없을 때 누가 작업을 재개할지 정합니다.
- **[36.2 팀의 생산성](docs/book/36-workflow-economics.md#s36-2)**　초안 작성 시간과 검토 시간을 따로 바꿔 보며 어느 단계가 팀의 하루 처리량을 제한하는지 찾습니다.
- **[36.3 모델 라우팅](docs/book/36-workflow-economics.md#s36-3)**　저렴한 모델로 먼저 처리한 뒤 일부만 다른 모델에 다시 보낼 때, 추가 호출 횟수에 따른 총비용을 비교합니다.
- **[36.4 건당 처리 비용](docs/book/36-workflow-economics.md#s36-4)**　모델 추론 비용과 검토에 든 인건비, 월 고정비를 더해 업무 한 건을 마치는 데 드는 비용을 구합니다.
- **[36.5 손익분기점](docs/book/36-workflow-economics.md#s36-5)**　AI를 쓰는 문의의 비율과 재작업 비용을 반영해 월 고정비를 회수하려면 몇 건을 처리해야 하는지 계산합니다.

> [Stanford MS&E 203 팀 프로젝트](https://www.msande203.com/project/#charter)　Team charter에서 업무 분담과 책임에 관한 항목을 읽습니다.<br>
> [CS146S 9주차, 10~14쪽](https://docs.google.com/presentation/d/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/export/pdf#page=10)　자동화한 개발 과정의 처리 시간, 변경당 비용, 사람의 개입을 함께 살펴봅니다.<br>
> [확인 문제](docs/book/36-workflow-economics.md#q36)　월 고정비 30만 원에 건당 재작업비 200원이 추가되면 손익분기점은?<br>
> [출시 종합 문제](docs/book/36-workflow-economics.md#release-review)　대여 문의 도우미의 공개 범위 정하기

## 적용 분야

카메라로 불량품을 찾는다면 **제조**에서는 불량을 놓치는 비용을, **이미지**에서는 사진을 패치로 나눌 때 사라지는 정보를 살펴봅니다.

<a id="domains"></a><a id="도메인"></a>

### 도메인별 실습

- <a id="소프트웨어-개발"></a>[소프트웨어 개발](docs/applications/domains/software-engineering.md#원문에서-읽을-부분)　서버 재시작 후 기능 검증하기
- <a id="기업-업무"></a>[기업 업무](docs/applications/domains/enterprise-ai.md#로드맵-실습--구매-요청의-승인-단계-설계하기)　구매 요청과 발주 승인을 구분하기
- <a id="의료"></a>[의료](docs/applications/domains/healthcare.md#로드맵-실습--접수-시점에-쓸-수-있는-기록만-남기기)　진료 시점을 기준으로 데이터 누수 찾기
- <a id="과학-연구"></a>[과학 연구](docs/applications/domains/scientific-research.md#로드맵-실습--검색-실험의-결론-다시-쓰기)　검색 실험의 결론 다시 쓰기
- <a id="로보틱스"></a>[로보틱스](docs/applications/domains/robotics.md#로드맵-실습--격자-이동-기록에서-완료-판정하기)　이동 기록으로 목표 도달 여부 확인하기
- <a id="교육"></a>[교육](docs/applications/domains/education.md#로드맵-실습--피드백을-읽고-혼자-다시-집계하기)　피드백을 읽고 혼자 다시 집계하기
- <a id="금융"></a>[금융](docs/applications/domains/finance.md#로드맵-실습--매출-변화의-단위와-분모-확인하기)　재무 표와 본문에서 매출 증가율 검산하기
- <a id="법률"></a>[법률](docs/applications/domains/legal.md#로드맵-실습--인용한-계약-문구로-답-검토하기)　계약 조항의 적용 범위와 예외 확인하기
- <a id="제조"></a>[제조](docs/applications/domains/manufacturing.md#로드맵-실습--불량-누락과-정상-재검-사이의-임계값-고르기)　불량 누락과 재검 비용으로 임계값 고르기
- <a id="기타-산업"></a>[기타 산업](docs/applications/domains/other-industries.md#로드맵-실습--예약-변경-요청을-조회와-확정으로-나누기)　예약 변경 문의와 확정 요청 구분하기

<a id="modalities"></a><a id="모달리티"></a>

### 모달리티별 실습

- <a id="언어"></a>[언어](docs/applications/modalities/language.md#로드맵-실습--같은-문자열을-두-어휘로-나누기)　어휘를 바꿔 가며 토큰 수 비교하기
- <a id="이미지"></a>[이미지](docs/applications/modalities/vision.md#로드맵-실습--패치-평균이-같은-두-이미지-구별하기)　패치 평균이 같은 두 이미지 구별하기
- <a id="영상"></a>[영상](docs/applications/modalities/video.md#로드맵-실습--프레임-순서를-뒤집으면-무엇이-달라질까)　프레임 순서를 뒤집고 동작 비교하기
- <a id="음성"></a>[음성](docs/applications/modalities/audio.md#로드맵-실습--단어-오류율이-같은-전사-두-개-비교하기)　단어 오류율이 같은 두 전사문 비교하기
- <a id="멀티모달"></a>[멀티모달](docs/applications/modalities/multimodal.md#로드맵-실습--비슷한-오답-이미지를-더해-검색-시험하기)　닮은 이미지를 추가해 검색 평가하기
- <a id="그래프"></a>[그래프](docs/applications/modalities/graph.md#로드맵-실습--두-간선을-연결해-공정-찾기)　두 관계를 연결해 부품의 공정 찾기
- <a id="공간-데이터"></a>[공간 데이터](docs/applications/modalities/spatial.md#로드맵-실습--같은-픽셀에-투영되는-두-점-찾기)　같은 픽셀에 투영되는 두 점 찾기

## 주제별 수업 예시

[네 가지 수업안](docs/resources/courses/reading-plans.md)에 예제별 시간 배분과 연습 문제, 완료 기준을 담았습니다.

- [2시간](docs/resources/courses/reading-plans.md#rag)　근거를 찾고도 RAG가 틀리는 이유
- [하루](docs/resources/courses/reading-plans.md#model)　작은 언어 모델의 훈련 과정
- [사흘](docs/resources/courses/reading-plans.md#agents)　예약 에이전트의 도구 호출부터 실행 평가까지
- [90분 세미나](docs/resources/courses/reading-plans.md#seminar)　검색 성능이 좋아지면 답도 좋아질까?

<a id="참고-자료"></a><a id="학습-자료"></a><a id="stanford-강의-자료"></a><a id="learning-materials"></a><a id="pathways"></a><a id="역할별-과정"></a><a id="connections"></a><a id="트랙-사이의-연결"></a>

## 강의와 참고 자료

O’Reilly 도서는 공개 목차에서 해당 장을 찾을 수 있습니다. 전문을 읽으려면 구독이나 구매가 필요할 수 있습니다. 공개 노트북 중에는 모델을 내려받거나 API 키를 준비해야 하는 예제도 있습니다.

- **Stanford CS336**　언어 모델 훈련 (2026년 봄)　[주차별 강의](docs/resources/courses/CS336-2026-spring.md#schedule)와 [다섯 과제](docs/resources/courses/CS336-2026-spring.md#assignments)
- **Stanford CS329Z**　AI 에이전트 설계 (2026년 가을)　[주차별 강의](docs/resources/courses/CS329Z-2026-autumn.md#schedule), [HW1](docs/resources/courses/CS329Z-2026-autumn.md#hw1), [HW2](docs/resources/courses/CS329Z-2026-autumn.md#hw2)와 [학기 프로젝트](docs/resources/courses/CS329Z-2026-autumn.md#project)
- [Stanford 강의 13개](docs/resources/courses/README.md)　학기별 선수지식과 과제 원문
- [기술 색인](docs/resources/technology-catalog.md)과 [실습 색인](docs/resources/topics.md)　개념과 선수지식, 연습 문제
- [분야 간 연결도](docs/resources/maps/track-connections.svg)　데이터와 모델이 오가는 과정
