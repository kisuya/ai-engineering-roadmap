# AI Engineering Roadmap

<a id="ai-engineering"></a><a id="ai-education-roadmap"></a>
**총 8부 36장, 186개 절**

어떤 일을 AI에 맡길 수 있을까요? 모델을 훈련하고 서비스를 구현한 뒤, 실제 업무에서 어떤 효과가 있었는지 검증합니다.

- **모델 압축**　[4비트 모델은 메모리를 얼마나 쓸까?](docs/book/15-quantization-compression.md#q15)
- **RAG**　[새 규정을 찾고도 왜 예전 금액을 안내할까?](docs/book/25-retrieval-augmented-generation.md#s25-1)
- **에이전트**　[예약 응답이 없으면 다시 요청해도 될까?](docs/book/27-tool-use-execution.md#s27-4)
- **제품 평가**　[28분에서 18분, 정말 10분을 아꼈을까?](docs/book/35-product-validation.md#s35-5)

<a id="fields"></a><a id="전체-지도"></a>

<details>
<summary>전체 학습 지도</summary>

<picture>
  <source media="(max-width: 620px)" srcset="docs/resources/maps/book-mobile.svg">
  <img src="docs/resources/maps/book.svg" alt="공통으로 문제를 정의한 뒤 모델 개발과 서비스 개발로 나뉩니다. 두 분야 모두 평가와 개선으로 이어집니다.">
</picture>

</details>

<a id="parts"></a><a id="분야별-학습"></a><a id="foundations"></a><a id="f-공통-역량과-기반"></a><a id="1부-ai로-풀-문제와-판단"></a><a id="문제-정의와-판단"></a>

## 1부 문제 정의와 판단

<a id="f0-ai-문제-해결과-판단"></a><a id="f01-ai-이해"></a><a id="f03-ai와의-협업"></a>

### 1. [Prediction & Generation](docs/book/01-prediction-generation.md)

워크숍을 준비하는 팀이 AI로 초대장을 쓰고 세 업체의 견적을 비교합니다. 숫자의 근거는 누가 확인할까요?

- **[1.1 예측과 문장 생성](docs/book/01-prediction-generation.md#s1-1)**　75명이 올 것 같다면 초대장에 ‘선착순 75명’이라고 써도 될까요?
  - 연습　[예상 인원과 입장 안내를 따로 쓰기](docs/book/01-prediction-generation.md#ex1-1)
- **[1.2 오류와 불확실성](docs/book/01-prediction-generation.md#s1-2)**　견적서에는 실습이 90분이라고 적혀 있습니다. 전체 일정과 녹화본 제공 여부도 알 수 있을까요?
  - 연습　[세 가지 토론 시간으로 오후 5시까지 끝날지 판단하기](docs/book/01-prediction-generation.md#ex1-2)
- **[1.3 작업 위임](docs/book/01-prediction-generation.md#s1-3)**　AI 초안은 3분 만에 나왔는데 왜 직접 쓴 사람이 먼저 끝났을까요?
  - 연습　[동료의 검토 시간까지 더해 AI에 맡길 일 고르기](docs/book/01-prediction-generation.md#ex1-3)
- **[1.4 지시문 설계](docs/book/01-prediction-generation.md#s1-4)**　가격과 정원을 물으려는데 AI가 예약을 신청하는 답장을 썼습니다. 지시문에 무엇이 빠졌을까요?
  - 연습　[세 업체의 최초 견적을 비교할 지시문 쓰기](docs/book/01-prediction-generation.md#ex1-4)
- **[1.5 대안 비교](docs/book/01-prediction-generation.md#s1-5)**　14만 원짜리 행사 대신 21만 원짜리를 골랐습니다. 어떤 조건이 바뀌면 선택을 바꿀까요?
  - 연습　[단축 일정과 새 견적을 차례로 반영해 후보 고르기](docs/book/01-prediction-generation.md#ex1-5)

> **1장 종합 실습**　[60명이 신청했는데 도시락은 45인분만 주문해도 될까?](docs/book/01-prediction-generation.md#q01)

<a id="f02-문제-정의"></a><a id="t61-opportunity--discovery"></a>

### 2. [Problem Definition](docs/book/02-problem-definition.md)

“예약 챗봇이 필요해요.” 이 요청을 들은 팀이 회의실 예약에서 겪는 불편을 조사합니다. 무엇이 달라지면 예약이 쉬워졌다고 말할 수 있을까요?

- **[2.1 문제와 증상](docs/book/02-problem-definition.md#s2-1)**　회의실을 예약한 두 사람의 검색 기록이 똑같습니다. 둘 다 같은 불편을 겪었을까요?
  - 연습　[반납일을 찾는 대여자의 불편을 한 문장으로 쓰기](docs/book/02-problem-definition.md#ex2-1)
- **[2.2 사용자 인터뷰](docs/book/02-problem-definition.md#s2-2)**　“사진을 캡처했어요.” 이 말을 듣고 무엇을 더 물어봐야 그날 겪은 일을 알 수 있을까요?
  - 연습　[최근 대여 경험을 묻고 답에서 다음 질문 찾기](docs/book/02-problem-definition.md#ex2-2)
- **[2.3 제약과 가정](docs/book/02-problem-definition.md#s2-3)**　여덟 명이 들어가야 한다는 조건은 분명합니다. 사진에 호실을 표시하면 방을 찾기 쉬워질까요?
  - 연습　[‘오늘 발송’이면 내일 도착한다고 봐도 될까?](docs/book/02-problem-definition.md#ex2-3)
- **[2.4 AI 적용 판단](docs/book/02-problem-definition.md#s2-4)**　예약이 빨라진 이유가 챗봇인지 인원 필터인지 알아보려면 어떤 화면과 비교해야 할까요?
  - 연습　[반납일 조회에 생성형 AI가 필요할까?](docs/book/02-problem-definition.md#ex2-4)
- **[2.5 성공 기준](docs/book/02-problem-definition.md#s2-5)**　302호를 골랐는데 303호가 예약됐습니다. 완료 알림이 놓친 실패를 찾습니다.
  - 연습　[재고와 배송일로 성공 한 건, 실패 두 건 만들기](docs/book/02-problem-definition.md#ex2-5)
- **[2.6 성과 지표](docs/book/02-problem-definition.md#s2-6)**　같은 기록에서 예약 완료율은 80%, 원하는 방을 예약한 비율은 70%로 나왔습니다. 두 수치가 왜 다를까요?
  - 연습　[답을 못 받은 대여자도 반납률 계산에 넣을까?](docs/book/02-problem-definition.md#ex2-6)

> **2장 종합 실습**　[검색을 덜 했으니 예약이 쉬워진 걸까?](docs/book/02-problem-definition.md#q02)

<a id="f04-근거-검증과-판단"></a>

### 3. [Evidence & Verification](docs/book/03-evidence-verification.md)

“총 8만 원이니 예약하세요.” AI가 추천한 회의실 견적을 읽고, 계산이 맞아도 바로 예약하기 어려운 이유를 살펴봅니다.

- **[3.1 주장 분해](docs/book/03-evidence-verification.md#s3-1)**　견적서에서 옮긴 숫자와 직접 더한 값, 추천에 깔린 가정을 구분합니다.
  - 연습　[물품 12개의 가격과 재고를 따로 확인하기](docs/book/03-evidence-verification.md#ex3-1)
- **[3.2 원문 대조](docs/book/03-evidence-verification.md#s3-2)**　견적서에도 8만 원이라고 적혀 있습니다. 비고란까지 읽으면 무엇이 달라질까요?
  - 연습　[‘8명에 21만 원, 2시간 이용’ 중 견적으로 확인할 수 있는 내용 찾기](docs/book/03-evidence-verification.md#ex3-2)
- **[3.3 출처 충돌](docs/book/03-evidence-verification.md#s3-3)**　두 담당자가 설치비를 다르게 알려 왔습니다. 나중에 온 메일을 따르면 될까요?
  - 연습　[건물 정원 40명, 회의실 정원 32명이라면 35명이 모일 수 있을까?](docs/book/03-evidence-verification.md#ex3-3)
- **[3.4 채택과 보류](docs/book/03-evidence-verification.md#s3-4)**　확인한 금액만 보고하고 예약은 보류했습니다. 어떤 답이 오면 예약을 권할 수 있을까요?
  - 연습　[16명이 쓸 재료의 구매를 보류할지 판단하기](docs/book/03-evidence-verification.md#ex3-4)

> **3장 종합 실습**　[정원 20명, 좌석 10개인 행사장에 12명이 모두 앉을 수 있을까?](docs/book/03-evidence-verification.md#q03)

<a id="f05-시스템-사고"></a><a id="f06-책임-있는-ai-활용"></a>

### 4. [Human Oversight](docs/book/04-human-oversight.md)

팀장이 지출을 승인했습니다. 참가자에게 ‘예약 완료’라고 알려도 될까요? 예약과 결제 과정에서 누가 무엇을 결정하고, 도우미가 언제 멈춰야 하는지 살펴봅니다.

- **[4.1 정보 흐름](docs/book/04-human-oversight.md#s4-1)**　팀의 요청 번호와 센터의 예약 번호는 언제 생길까요?
  - 연습　[결제 승인과 예약 번호가 오가는 과정 그리기](docs/book/04-human-oversight.md#ex4-1)
- **[4.2 실패 조건](docs/book/04-human-oversight.md#s4-2)**　빈방을 조회하다 끊겼을 때와 결제를 요청한 뒤 끊겼을 때의 대응이 다릅니다.
  - 연습　[재고 조회 시간이 초과되면 ‘품절’로 표시해도 될까?](docs/book/04-human-oversight.md#ex4-2)
- **[4.3 승인 시점](docs/book/04-human-oversight.md#s4-3)**　302호 대신 같은 가격의 303호를 예약해도 될까요?
  - 연습　[수수료 5천 원이 붙은 결제의 승인 요청 쓰기](docs/book/04-human-oversight.md#ex4-3)
- **[4.4 예외 처리](docs/book/04-human-oversight.md#s4-4)**　시간을 바꿀 수 있는 사람과 예산을 늘릴 수 있는 사람에게 각각 무엇을 물어야 할까요?
  - 연습　[재고가 4개 부족한 주문을 구매 담당자에게 넘기기](docs/book/04-human-oversight.md#ex4-4)
- **[4.5 개인정보 최소화](docs/book/04-human-oversight.md#s4-5)**　참가 신청서에서 빈방 조회에 필요한 정보만 추립니다.
  - 연습　[정원 비교에 이름과 전화번호가 필요할까?](docs/book/04-human-oversight.md#ex4-5)
- **[4.6 AI 사용 공개와 책임](docs/book/04-human-oversight.md#s4-6)**　도우미가 추천한 내용과 담당자가 직접 확인한 사실을 구분해 보고합니다.
  - 연습　[AI가 읽은 재고와 판매처의 답이 다를 때 인계 메모 쓰기](docs/book/04-human-oversight.md#ex4-6)
- **[4.7 결정의 영향](docs/book/04-human-oversight.md#s4-7)**　신청 링크를 늦게 받은 사람도 선착순으로 배정하면 공평할까요?
  - 연습　[12명에게 물품 10개를 나눌 기준은 누가 정할까?](docs/book/04-human-oversight.md#ex4-7)
- **[4.8 피드백 편향](docs/book/04-human-oversight.md#s4-8)**　좌석이 모자라서 오지 못한 사람은 다음 모임의 수요 예측에서도 빠질 수 있습니다.
  - 연습　[상담원에게 넘긴 문의까지 포함해 해결률 계산하기](docs/book/04-human-oversight.md#ex4-8)

> **4장 종합 실습**　[35만 원까지 승인받은 예약의 최종 결제액이 36만 원이라면?](docs/book/04-human-oversight.md#q04)

<a id="tracks"></a><a id="t-전문-트랙"></a><a id="t1t6-분야별-자료"></a><a id="모델-개발"></a><a id="모델이-배우는-원리"></a>

## 2부 모델이 배우는 원리

<a id="f1-ai와-계산의-기반"></a><a id="f11-수학과-통계"></a>

### 5. [Probability & Uncertainty](docs/book/05-probability-uncertainty.md)

불량품 열 개 중 아홉 개를 찾아내는 검사기가 경보를 울렸습니다. 이 제품이 불량일 확률도 90%일까요? 조건부확률에서 조건과 결과를 바꿔 봅니다.

- **[5.1 조건부확률](docs/book/05-probability-uncertainty.md#s5-1)**　조건을 ‘짧은 질문’으로 좁히면 정확도의 분모가 바뀝니다.
  - 연습　[한 문제를 더 맞히면 두 비율은 얼마나 오를까?](docs/book/05-probability-uncertainty.md#ex5-1)
- **[5.2 베이즈 추론](docs/book/05-probability-uncertainty.md#s5-2)**　관측한 증거에 따라 가설의 확률을 갱신하는 원리
  - 연습　[빨간 공을 뽑았다면 어느 주머니가 더 유력할까?](docs/book/05-probability-uncertainty.md#ex5-2)
- **[5.3 신뢰구간](docs/book/05-probability-uncertainty.md#s5-3)**　같은 정답률을 얻어도 표본 수에 따라 추정의 불확실성이 달라집니다.
  - 연습　[8/10과 80/100의 Wilson 95% 신뢰구간 비교](docs/book/05-probability-uncertainty.md#ex5-3)
- **[5.4 교차엔트로피와 KL 발산](docs/book/05-probability-uncertainty.md#s5-4)**　정답에 매긴 확률로 계산하는 손실과 두 확률분포 사이의 차이
  - 연습　[정답 확률이 반으로 줄 때의 손실 증가량](docs/book/05-probability-uncertainty.md#ex5-4)

> **확인 문제**　[제품 1,000개의 검사 기록에서 불량 검출률과 경보의 정밀도 구하기](docs/book/05-probability-uncertainty.md#q05)

<a id="f15-통계적-학습과-모델-선택"></a>

### 6. [Statistical Learning](docs/book/06-statistical-learning.md)

같은 배송 기록으로 도착까지 남은 시간도, 배송이 늦어질 확률도 예측할 수 있습니다. 회귀와 분류에서 각각 무엇을 정답으로 쓸까요?

- **[6.1 벡터와 행렬](docs/book/06-statistical-learning.md#s6-1)**　행렬과 가중치 벡터를 곱하면 각 행의 예측 점수를 한 번에 얻습니다.
  - 연습　[두 입력에 같은 가중치를 적용해 점수 구하기](docs/book/06-statistical-learning.md#ex6-1)
- **[6.2 선형회귀와 로지스틱 회귀](docs/book/06-statistical-learning.md#s6-2)**　지연 시간은 연속값으로, 지연 여부는 두 범주로 표현합니다.
  - 연습　[예정 30분, 실제 38분인 배송에 정답 달기](docs/book/06-statistical-learning.md#ex6-2)
- **[6.3 정규화와 모델 선택](docs/book/06-statistical-learning.md#s6-3)**　과적합을 줄이는 정규화와 검증셋, 테스트셋의 역할
  - 연습　[훈련 손실과 검증 정확도가 엇갈릴 때 모델 고르기](docs/book/06-statistical-learning.md#ex6-3)
- **[6.4 결정 트리와 앙상블](docs/book/06-statistical-learning.md#s6-4)**　여러 트리의 판단을 합치는 다수결과 확률 평균
  - 연습　[세 트리가 0.51, 0.51, 0.03을 예측하면 두 방식의 결론은 같을까?](docs/book/06-statistical-learning.md#ex6-4)
- **[6.5 K-means와 PCA](docs/book/06-statistical-learning.md#s6-5)**　K-means는 군집의 중심을, PCA는 데이터의 분산이 큰 방향을 찾습니다.
  - 연습　[네 점을 두 군집으로 묶고 첫 주성분과 구별하기](docs/book/06-statistical-learning.md#ex6-5)

> **확인 문제**　[훈련 오차가 더 큰 모델을 새 주문에 쓸 이유](docs/book/06-statistical-learning.md#q06)

<a id="f13-머신러닝과-신경망-기초"></a><a id="f13-신경망과-언어-모델"></a>

### 7. [Neural Networks & Optimization](docs/book/07-neural-networks-optimization.md)

신경망이 예측한 값과 정답 사이에 오차가 생겼습니다. 각 가중치를 어느 방향으로 얼마나 바꾸면 손실이 줄어들까요?

- **[7.1 텐서의 축](docs/book/07-neural-networks-optimization.md#s7-1)**　배치, 토큰, 특성 축으로 읽는 Attention 점수 행렬의 모양
  - 연습　[문장 두 개에서 질의 3개와 키 5개를 각각 짝지으면 점수는 몇 개일까?](docs/book/07-neural-networks-optimization.md#ex7-1)
- **[7.2 연쇄법칙](docs/book/07-neural-networks-optimization.md#s7-2)**　RNN에서 과거로 기울기를 전달할 때 연쇄법칙이 작용하는 방식
  - 연습　[미분값 0.5를 두 번과 열 번 곱한 결과 비교](docs/book/07-neural-networks-optimization.md#ex7-2)
- **[7.3 순전파와 역전파](docs/book/07-neural-networks-optimization.md#s7-3)**　입력에서 손실까지 계산한 뒤 거꾸로 가중치의 기울기를 구합니다.
  - 연습　[ReLU 기울기를 수치미분으로 검산하기](docs/book/07-neural-networks-optimization.md#ex7-3)
- **[7.4 유한차분](docs/book/07-neural-networks-optimization.md#s7-4)**　전진차분과 중앙차분은 기울기를 근사할 때 쓰는 두 점의 위치가 다릅니다.
  - 연습　[제곱함수의 전진차분에서 보폭을 절반으로 줄이면?](docs/book/07-neural-networks-optimization.md#ex7-4)
- **[7.5 경사하강법](docs/book/07-neural-networks-optimization.md#s7-5)**　학습률이 너무 크면 가중치를 갱신한 뒤 오히려 손실이 커질 수 있습니다.
  - 연습　[학습률 0.25와 1.5로 한 번씩 갱신한 결과 대조하기](docs/book/07-neural-networks-optimization.md#ex7-5)
- **[7.6 일반화](docs/book/07-neural-networks-optimization.md#s7-6)**　훈련 정확도는 오르는데 검증 정확도는 떨어지면 과적합을 의심할 수 있습니다.
  - 연습　[두 체크포인트 중 어느 시점의 모델을 남길까?](docs/book/07-neural-networks-optimization.md#ex7-6)
- **[7.7 안정적인 softmax](docs/book/07-neural-networks-optimization.md#s7-7)**　최대 로짓을 빼도 확률은 같고 오버플로 위험은 줄어듭니다.
  - 연습　[로짓 1000과 1001에서 두 번째 항목의 확률 구하기](docs/book/07-neural-networks-optimization.md#ex7-7)

> **확인 문제**　[손실의 기울기를 구해 학습률 0.1로 가중치 한 번 갱신하기](docs/book/07-neural-networks-optimization.md#q07)

<a id="f12-알고리즘과-인공지능"></a>

### 8. [Search & Decision Making](docs/book/08-search-decision-making.md)

상태 공간 탐색으로 목적지까지 가장 짧은 길을 찾았다고 합시다. 길마다 보상의 크기와 받는 시점이 다르면 어떤 경로가 유리할까요?

- **[8.1 자료구조와 탐색 비용](docs/book/08-search-decision-making.md#s8-1)**　인접 목록으로 이웃을 찾고 큐와 방문 기록으로 탐색 순서를 관리합니다.
  - 연습　[두 경로가 D에서 만나면 D는 큐에 몇 번 들어갈까?](docs/book/08-search-decision-making.md#ex8-1)
- **[8.2 너비 우선 탐색](docs/book/08-search-decision-making.md#s8-2)**　간선 비용이 같을 때 방문 깊이와 부모 기록으로 최단 경로를 복원하는 법
  - 연습　[간선 B→D를 지운 뒤의 최단 거리](docs/book/08-search-decision-making.md#ex8-2)
- **[8.3 순차적 의사결정](docs/book/08-search-decision-making.md#s8-3)**　미래 보상을 현재 가치로 환산하는 할인 계수의 역할
  - 연습　[지금 4점과 다음 단계 8점의 가치가 같아지는 할인 계수 구하기](docs/book/08-search-decision-making.md#ex8-3)

> **확인 문제**　[할인 계수에 따라 경로 선택이 뒤집힐까?](docs/book/08-search-decision-making.md#q08)

<a id="모델-설계와-훈련"></a>

## 3부 모델 설계와 훈련

<a id="t11-data-lifecycle--quality"></a>

### 9. [Training Data](docs/book/09-training-data.md)

“반납은 금요일”과 “반납은 월요일”을 중복으로 처리하면 기한 하나가 사라집니다. 훈련 말뭉치를 정리할 때 어떤 차이를 남겨야 할까요?

- **[9.1 웹 문서 수집](docs/book/09-training-data.md#s9-1)**　HTML에서 메뉴를 걷어 낸 뒤에도 원문 ID와 출처는 남아야 합니다.
  - 연습　[웹 문서 세 개에서 본문만 추출해 출처와 연결하기](docs/book/09-training-data.md#ex9-1)
- **[9.2 필터링과 중복 제거](docs/book/09-training-data.md#s9-2)**　복사본을 지우면 훈련 데이터에서 출처별 비중도 바뀝니다.
  - 연습　[공지 게시판 글이 모두 사라진 이유 찾기](docs/book/09-training-data.md#ex9-2)
- **[9.3 평가셋 오염](docs/book/09-training-data.md#s9-3)**　한 요청에서 나온 실패와 재시도는 같은 집합에 둡니다.
  - 연습　[두 요청의 실행 기록 세 줄을 어떻게 나눌까?](docs/book/09-training-data.md#ex9-3)

> **확인 문제**　[첫 문단만 바꾼 전재본이 평가셋에 들어간 경로 추적하기](docs/book/09-training-data.md#q09)
>
> **Stanford 과제**　[CS336 A4 웹 문서에서 사전훈련 데이터 만들기](docs/resources/courses/CS336-2026-spring.md#a4)

<a id="t2-models--training"></a><a id="t21-model-architectures"></a>

### 10. [Language Models & Transformers](docs/book/10-language-models-transformers.md)

언어 모델은 문장을 토큰으로 나누고, 토큰마다 벡터를 불러와 다음 토큰의 확률을 구합니다. 같은 문장에서 출발해도 생성 설정에 따라 뒷말이 달라집니다.

- **[10.1 토큰화와 BPE](docs/book/10-language-models-transformers.md#s10-1)**　자주 붙어 나오는 기호 쌍을 합쳐 새 토큰을 만드는 과정
  - 연습　[첫 병합 쌍을 골라 ‘abac’ 인코딩하기](docs/book/10-language-models-transformers.md#ex10-1)
- **[10.2 임베딩](docs/book/10-language-models-transformers.md#s10-2)**　토큰 ID는 임베딩 행렬에서 읽어 올 행을 가리킵니다.
  - 연습　[ID가 3, 0, 2일 때 첫 벡터와 출력 행렬의 크기는?](docs/book/10-language-models-transformers.md#ex10-2)
- **[10.3 다음 토큰 예측](docs/book/10-language-models-transformers.md#s10-3)**　가장 흔한 단어를 고를 때와 확률에 따라 뽑을 때의 차이
  - 연습　[세 문장에서 ‘회의’ 다음에 올 단어의 확률 구하기](docs/book/10-language-models-transformers.md#ex10-3)
- **[10.4 Transformer와 인과 마스크](docs/book/10-language-models-transformers.md#s10-4)**　인과 마스크로 각 위치에서 미래 토큰을 가리는 원리
  - 연습　[마지막 값을 바꿔도 첫 출력은 그대로일까?](docs/book/10-language-models-transformers.md#ex10-4)
- **[10.5 Attention 구조와 MoE](docs/book/10-language-models-transformers.md#s10-5)**　KV 공유는 캐시 용량을, 전문가 선택은 토큰당 연산량을 좌우합니다.
  - 연습　[MHA, GQA, MQA 중 512바이트에 8토큰을 담을 수 있는 구조 찾기](docs/book/10-language-models-transformers.md#ex10-5)
- **[10.6 디코딩](docs/book/10-language-models-transformers.md#s10-6)**　Temperature는 확률분포를 바꾸고 top-p는 누적 확률로 후보를 좁힙니다.
  - 연습　[top-p가 0.75일 때 온도를 두 배로 높이면 어떤 토큰이 남을까?](docs/book/10-language-models-transformers.md#ex10-6)
- **[10.7 문맥과 모델 파라미터](docs/book/10-language-models-transformers.md#s10-7)**　가중치가 그대로여도 입력에 새 규정을 넣으면 답변이 달라질 수 있습니다.
  - 연습　[답변이 바뀌면 모델도 다시 훈련된 걸까?](docs/book/10-language-models-transformers.md#ex10-7)

> **확인 문제**　[네 토큰을 입력과 정답으로 나열하고 두 번째 위치에서 볼 수 있는 토큰 표시하기](docs/book/10-language-models-transformers.md#q10)
>
> **Stanford 과제**　[CS336 A1 토크나이저 구현부터 Transformer 훈련까지](docs/resources/courses/CS336-2026-spring.md#a1)

<a id="t22-pretraining--optimization"></a><a id="t23-adaptation--alignment"></a><a id="t23-fine-tuning--distillation"></a><a id="t25-alignment--reasoning"></a>

### 11. [Pretraining & Alignment](docs/book/11-pretraining-alignment.md)

사전훈련에서는 원문의 다음 토큰이 정답입니다. 모델이 지시를 따르고 더 나은 답을 내도록 훈련할 때는 모범 답안과 선호 기록을 어떻게 쓸까요?

- **[11.1 사전훈련과 최적화](docs/book/11-pretraining-alignment.md#s11-1)**　가중치를 한 번 갱신한 뒤 훈련 손실과 검증 손실이 서로 다르게 움직이는 이유
  - 연습　[학습률 0.1과 1에서 갱신 후 손실 계산](docs/book/11-pretraining-alignment.md#ex11-1)
- **[11.2 배치와 토큰 예산](docs/book/11-pretraining-alignment.md#s11-2)**　한 번 갱신할 때 쓰는 토큰 수는 시퀀스 길이, 배치 크기, 기울기 누적 횟수로 정해집니다.
  - 연습　[40,960토큰이면 가중치 갱신은 몇 번일까?](docs/book/11-pretraining-alignment.md#ex11-2)
- **[11.3 Scaling Laws](docs/book/11-pretraining-alignment.md#s11-3)**　같은 연산량을 모델 크기와 훈련 토큰 수에 배분하는 방법
  - 연습　[훈련 기록 네 건으로 예산별 모델 고르기](docs/book/11-pretraining-alignment.md#ex11-3)
- **[11.4 SFT와 LoRA](docs/book/11-pretraining-alignment.md#s11-4)**　SFT에 쓸 모범 답안과 LoRA로 갱신할 저랭크 행렬
  - 연습　[8×6 행렬에 랭크 2인 LoRA를 쓸 때의 파라미터 수](docs/book/11-pretraining-alignment.md#ex11-4)
- **[11.5 지식 증류](docs/book/11-pretraining-alignment.md#s11-5)**　교사 모델이 정답 외의 후보에 매긴 확률도 학습 신호가 됩니다.
  - 연습　[학생 모델의 두 예측을 교차엔트로피로 비교하기](docs/book/11-pretraining-alignment.md#ex11-5)
- **[11.6 RLHF와 DPO](docs/book/11-pretraining-alignment.md#s11-6)**　선호 쌍으로 보상 모델을 훈련하거나 정책을 직접 최적화합니다.
  - 연습　[마감일에 대한 두 답으로 DPO 손실 구하기](docs/book/11-pretraining-alignment.md#ex11-6)
- **[11.7 원칙 기반 피드백과 보상 해킹](docs/book/11-pretraining-alignment.md#s11-7)**　평가 원칙보다 점수를 올리기 쉬운 행동에 보상이 쏠리는 이유
  - 연습　[같은 문헌을 다섯 번 인용하면 더 좋은 답일까?](docs/book/11-pretraining-alignment.md#ex11-7)
- **[11.8 검증 가능한 보상과 GRPO](docs/book/11-pretraining-alignment.md#s11-8)**　정답과 형식을 채점한 뒤 그룹 평균을 뺀 상대 보상
  - 연습　[‘7’과 ‘답은 7’을 포함한 네 답의 보상 계산](docs/book/11-pretraining-alignment.md#ex11-8)

> **확인 문제**　[질문 500개의 모범 답안과 선호 쌍을 어디에 쓰고 무엇을 보상할까?](docs/book/11-pretraining-alignment.md#q11)
>
> **Stanford 과제**　[CS336 A3 훈련 결과 예측하기](docs/resources/courses/CS336-2026-spring.md#a3), [A5 수학 문제의 정답을 보상으로 모델 훈련하기](docs/resources/courses/CS336-2026-spring.md#a5)

<a id="f14-수치해석"></a><a id="t26-generative-modeling"></a>

### 12. [Generative Models](docs/book/12-generative-models.md)

잡음에서 출발해 이미지를 만드는 방법은 여러 가지입니다. 생성 모델마다 무엇을 예측하고 그 값으로 다음 표본을 어떻게 만드는지 살펴봅니다.

- **[12.1 VAE](docs/book/12-generative-models.md#s12-1)**　입력을 얼마나 잘 복원하는지, 잠재분포가 사전분포와 얼마나 다른지 함께 평가합니다.
  - 연습　[복원 손실과 KL 항을 더해 두 모델 중 하나 고르기](docs/book/12-generative-models.md#ex12-1)
- **[12.2 Normalizing Flow](docs/book/12-generative-models.md#s12-2)**　가역 변환으로 같은 확률이 더 넓은 구간에 퍼지면 밀도는 낮아집니다.
  - 연습　[x = 3z + 2로 바꾼 균등분포의 범위와 밀도](docs/book/12-generative-models.md#ex12-2)
- **[12.3 GAN](docs/book/12-generative-models.md#s12-3)**　생성자와 판별자의 경쟁, 생성 결과의 다양성이 사라지는 모드 붕괴
  - 연습　[생성한 숫자 1,000장이 전부 선명한 8이라면?](docs/book/12-generative-models.md#ex12-3)
- **[12.4 에너지 기반 모델](docs/book/12-generative-models.md#s12-4)**　에너지가 낮을수록 더 큰 가중치를 주고 전체 합으로 나눠 확률을 얻습니다.
  - 연습　[에너지가 0과 ln(3)인 두 후보의 확률 구하기](docs/book/12-generative-models.md#ex12-4)
- **[12.5 DDPM](docs/book/12-generative-models.md#s12-5)**　표본에 섞은 잡음을 모델이 예측하도록 훈련합니다.
  - 연습　[같은 원본에서 잡음의 부호만 뒤집으면?](docs/book/12-generative-models.md#ex12-5)
- **[12.6 미분방정식과 수치 적분](docs/book/12-generative-models.md#s12-6)**　전진 오일러 방법에서 한 걸음의 크기와 누적 오차의 관계
  - 연습　[같은 구간을 두 걸음과 네 걸음으로 나눠 풀고 정확한 해와 대조하기](docs/book/12-generative-models.md#ex12-6)
- **[12.7 Flow Matching](docs/book/12-generative-models.md#s12-7)**　잡음과 데이터를 잇는 경로 위에서 모델이 배울 목표 속도
  - 연습　[1초에 −1에서 1로 이동할 때 중간 위치와 속도는 각각 얼마일까?](docs/book/12-generative-models.md#ex12-7)
- **[12.8 잠재 확산과 CFG](docs/book/12-generative-models.md#s12-8)**　조건을 준 예측과 주지 않은 예측의 차이로 생성 방향을 조절합니다.
  - 연습　[가이던스 강도를 1에서 2로 높이면 예측값은?](docs/book/12-generative-models.md#ex12-8)

> **확인 문제**　[Flow Matching에서 한 걸음 이동한 뒤에도 같은 속도를 써도 될까?](docs/book/12-generative-models.md#q12)

<a id="t24-modality-specific-models"></a>

### 13. [Vision, Speech & Graphs](docs/book/13-vision-speech-graphs.md)

이미지에 붙인 설명, 소리로 들리는 단어, 그래프에서 이어진 이웃은 각각 다른 단서입니다. 데이터를 벡터로 표현할 때 어떤 관계를 남겨야 할까요?

- **[13.1 이미지와 텍스트 정렬](docs/book/13-vision-speech-graphs.md#s13-1)**　CLIP과 SigLIP이 이미지와 설명의 관계를 학습하는 방식
  - 연습　[‘자전거’를 ‘탈것’으로 바꿔도 정답은 하나일까?](docs/book/13-vision-speech-graphs.md#ex13-1)
- **[13.2 DreamBooth](docs/book/13-vision-speech-graphs.md#s13-2)**　몇 장의 참조 사진으로 미세조정한 모델은 대상과 배경을 함께 외울 수 있습니다.
  - 연습　[개와 배경을 구별하는지 시험할 프롬프트 설계](docs/book/13-vision-speech-graphs.md#ex13-2)
- **[13.3 음성 인식](docs/book/13-vision-speech-graphs.md#s13-3)**　음향 모델의 가능도와 단어열의 사전확률이 전사 순위에 미치는 영향
  - 연습　[소리에 더 잘 맞는 후보가 최종 순위에서도 앞설까?](docs/book/13-vision-speech-graphs.md#ex13-3)
- **[13.4 그래프 신경망](docs/book/13-vision-speech-graphs.md#s13-4)**　한 층씩 이웃의 정보를 주고받으며 노드 표현을 갱신합니다.
  - 연습　[A와 C 사이에 B가 있을 때 필요한 층 수](docs/book/13-vision-speech-graphs.md#ex13-4)

> **확인 문제**　[흰색과 검은색 패치의 위치만 바꾼 두 이미지를 평균으로 구별할 수 있을까?](docs/book/13-vision-speech-graphs.md#q13)

<a id="ai-시스템과-추론"></a>

## 4부 AI 시스템과 추론

<a id="t3-ai-systems--inference"></a><a id="t31-compute--training-systems"></a><a id="t33-kernels--compression"></a><a id="t33-gpu-kernels--compilers"></a>

### 14. [GPU Systems & Distributed Training](docs/book/14-gpu-systems-distributed-training.md)

GPU 수를 두 배로 늘려도 분산 훈련 시간이 절반으로 줄지 않을 때가 있습니다. 연산, 메모리 전송, GPU 간 통신 중 어디에서 기다리는 시간이 생겼을까요?

- **[14.1 GPU 성능 모델](docs/book/14-gpu-systems-distributed-training.md#s14-1)**　연산 처리량과 메모리 대역폭으로 추정하는 실행 시간의 하한
  - 연습　[전송량을 0.8GB에서 0.2GB로 줄이면 병목은 어디로 옮겨 갈까?](docs/book/14-gpu-systems-distributed-training.md#ex14-1)
- **[14.2 텐서 배치와 커널 융합](docs/book/14-gpu-systems-distributed-training.md#s14-2)**　커널을 합치면 중간 결과를 쓰고 읽는 횟수가 줄어듭니다.
  - 연습　[4바이트 원소 1,024개의 왕복 전송량 계산](docs/book/14-gpu-systems-distributed-training.md#ex14-2)
- **[14.3 FlashAttention](docs/book/14-gpu-systems-distributed-training.md#s14-3)**　전체 점수 행렬을 저장하지 않고 타일별로 계산한 가중합을 합치는 원리
  - 연습　[크기가 다른 타일의 평균을 다시 평균 내면?](docs/book/14-gpu-systems-distributed-training.md#ex14-3)
- **[14.4 그래프 컴파일](docs/book/14-gpu-systems-distributed-training.md#s14-4)**　첫 실행에서 든 컴파일 비용을 이후 실행에서 회수하는 조건
  - 연습　[컴파일에 60ms를 써도 이득인 최소 실행 횟수](docs/book/14-gpu-systems-distributed-training.md#ex14-4)
- **[14.5 All-Reduce](docs/book/14-gpu-systems-distributed-training.md#s14-5)**　기울기를 계산한 층부터 통신을 시작해 역전파와 전송을 겹치는 방법
  - 연습　[60ms 시점에 통신을 시작하면 언제 끝날까?](docs/book/14-gpu-systems-distributed-training.md#ex14-5)
- **[14.6 체크포인트 복구](docs/book/14-gpu-systems-distributed-training.md#s14-6)**　같은 훈련을 이어 가려면 가중치와 함께 옵티마이저 상태도 복원해야 합니다.
  - 연습　[모멘텀을 빼고 복구하면 다음 가중치가 달라질까?](docs/book/14-gpu-systems-distributed-training.md#ex14-6)

> **확인 문제**　[역전파 80ms와 통신 40ms 중 30ms를 겹치면 무엇이 줄어들까?](docs/book/14-gpu-systems-distributed-training.md#q14)
>
> **Stanford 과제**　[CS336 A2 GPU 병목 측정과 분산 훈련](docs/resources/courses/CS336-2026-spring.md#a2)

<a id="t35-quantization--model-compression"></a>

### 15. [Quantization & Compression](docs/book/15-quantization-compression.md)

모델 압축으로 가중치를 저장하는 데 필요한 비트 수를 줄일 수 있습니다. 압축하고 나면 값이 얼마나 달라지고, 위치를 기록하는 데 몇 바이트가 더 들까요?

- **[15.1 양자화 오차](docs/book/15-quantization-compression.md#s15-1)**　가중치를 양자화 간격으로 나눠 반올림한 뒤 원래 단위로 복원할 때의 오차
  - 연습　[간격 0.25로 가중치 세 개를 양자화하고 최대 절대 오차 구하기](docs/book/15-quantization-compression.md#ex15-1)
- **[15.2 혼합 정밀도](docs/book/15-quantization-compression.md#s15-2)**　큰 값 하나 때문에 작은 값들이 같은 정수로 반올림되는 이유
  - 연습　[최대 절댓값이 127에서 1.27로 줄면?](docs/book/15-quantization-compression.md#ex15-2)
- **[15.3 희소성](docs/book/15-quantization-compression.md#s15-3)**　일부 가중치만 남길 때는 값과 함께 그 위치도 저장해야 합니다.
  - 연습　[값 60개에 위치를 2바이트씩 붙여도 이득일까?](docs/book/15-quantization-compression.md#ex15-3)

> **확인 문제**　[가중치 10억 개를 16비트에서 4비트로 바꾸면 서비스 메모리도 4분의 1이 될까?](docs/book/15-quantization-compression.md#q15)

<a id="t32-serving--decoding"></a>

### 16. [Inference & Serving](docs/book/16-inference-serving.md)

서버가 초당 더 많은 요청을 처리해도 사용자는 답을 더 오래 기다릴 수 있습니다. 추론 서비스의 응답 기록을 첫 토큰이 오기 전과 후로 나눠 봅니다.

- **[16.1 Prefill과 Decode](docs/book/16-inference-serving.md#s16-1)**　입력 처리 시간, 토큰 생성 간격, 문맥 길이에 따라 늘어나는 KV 캐시
  - 연습　[토큰 도착 시각 분석과 KV 캐시 용량 계산](docs/book/16-inference-serving.md#ex16-1)
- **[16.2 배치 처리](docs/book/16-inference-serving.md#s16-2)**　여러 요청을 묶으면 한 건의 지연 시간과 전체 처리량이 함께 늘기도 합니다.
  - 연습　[한 건에 20ms와 네 건에 40ms, 초당 처리량은 각각 얼마일까?](docs/book/16-inference-serving.md#ex16-2)
- **[16.3 분산 추론](docs/book/16-inference-serving.md#s16-3)**　장치를 늘려 아낀 연산 시간과 새로 생긴 통신 시간
  - 연습　[한 대에서 60ms 걸린 작업을 두 대로 나누면?](docs/book/16-inference-serving.md#ex16-3)
- **[16.4 Speculative Decoding](docs/book/16-inference-serving.md#s16-4)**　작은 모델이 제안한 후보를 큰 모델이 한 번에 검증합니다.
  - 연습　[토큰 세 개를 제안해 두 개를 확정했을 때 아낀 시간](docs/book/16-inference-serving.md#ex16-4)

> **확인 문제**　[첫 토큰까지 400ms, 이후 20ms 간격이라면 51번째 토큰은 언제 올까?](docs/book/16-inference-serving.md#q16)

<a id="t34-infrastructure--operations"></a>

### 17. [Reliability & Cost](docs/book/17-reliability-cost.md)

초당 30건을 처리하던 서비스에서 서버 한 대가 멈췄습니다. 남은 장비로 서비스 목표를 지킬 수 있을지 판단하려면 평소에 어떤 수치를 재 두어야 할까요?

- **[17.1 용량 계획](docs/book/17-reliability-cost.md#s17-1)**　목표 지연 시간을 지키면서 장치 한 대가 감당할 수 있는 요청 수
  - 연습　[서버 한 대가 멈춰도 초당 30건을 처리하려면?](docs/book/17-reliability-cost.md#ex17-1)
- **[17.2 SLO와 오류 예산](docs/book/17-reliability-cost.md#s17-2)**　응답이 성공해도 약속한 시간보다 늦으면 오류 예산을 소모합니다.
  - 연습　[오류 30건과 지연 60건 뒤에 남은 여유는?](docs/book/17-reliability-cost.md#ex17-2)
- **[17.3 부하 시험과 복구](docs/book/17-reliability-cost.md#s17-3)**　복구 직후에는 부하별로 p95 지연 시간을 다시 잽니다.
  - 연습　[지연 목표 1초, 측정값 0.7초와 1.3초라면 정상 운영이 가능할까?](docs/book/17-reliability-cost.md#ex17-3)
- **[17.4 추론 비용](docs/book/17-reliability-cost.md#s17-4)**　직접 준비한 서비스에서 같은 품질을 유지하는 데 드는 비용을 잽니다.
  - 연습　[두 부하 수준에서 요청당 단가와 지연 비교](docs/book/17-reliability-cost.md#ex17-4)

> **확인 문제**　[10만 건 중 85건이 실패한 뒤 20건이 더 실패하면 성공률 99.9%를 지킬 수 있을까?](docs/book/17-reliability-cost.md#q17)

<a id="서비스-개발"></a><a id="소프트웨어와-데이터"></a>

## 5부 소프트웨어와 데이터

<a id="f2-소프트웨어-엔지니어링"></a><a id="f21-프로그래밍-기초"></a>

### 18. [Reproducible Programs](docs/book/18-reproducible-programs.md)

같은 집계 프로그램을 두 사람이 실행했는데 총건수가 다릅니다. 결과를 재현하려면 어떤 입력과 실행 조건을 기록해 둬야 할까요?

- **[18.1 리스트와 딕셔너리](docs/book/18-reproducible-programs.md#s18-1)**　문의가 들어온 순서와 유형별 건수를 보존하는 자료구조
  - 연습　[문의 유형별 건수로 접수 순서를 복원할 수 있을까?](docs/book/18-reproducible-programs.md#ex18-1)
- **[18.2 함수의 입력과 출력](docs/book/18-reproducible-programs.md#s18-2)**　파일 읽기와 집계를 분리하면 어느 단계에서 실패했는지 알기 쉽습니다.
  - 연습　[빈 파일과 읽기 실패에 같은 값을 돌려줘도 될까?](docs/book/18-reproducible-programs.md#ex18-2)
- **[18.3 Python 실행 환경](docs/book/18-reproducible-programs.md#s18-3)**　같은 코드를 다시 실행할 때 필요한 입력 파일, 패키지 버전, 실행 명령
  - 연습　[같은 명령으로 집계한 건수가 다를 때 확인할 기록](docs/book/18-reproducible-programs.md#ex18-3)
- **[18.4 Git과 변경 이력](docs/book/18-reproducible-programs.md#s18-4)**　코드의 동작이 바뀐 부분과 서식만 바뀐 부분을 diff에서 구분하는 법
  - 연습　[오류 수정과 파일 재정렬을 두 커밋으로 나누기](docs/book/18-reproducible-programs.md#ex18-4)

> **확인 문제**　[중복 키를 덮어써 사라진 지출은 얼마일까?](docs/book/18-reproducible-programs.md#q18)

<a id="f22-소프트웨어-아키텍처와-설계"></a><a id="f23-요구사항과-명세"></a>

### 19. [Software Design & Access Control](docs/book/19-software-design-access-control.md)

장비가 한 대 남았을 때 두 사람이 동시에 대여를 요청합니다. 대여 시스템을 설계할 때 어떤 변경을 한 번에 처리하고, 누구의 권한을 확인해야 할까요?

- **[19.1 요구사항과 명세](docs/book/19-software-design-access-control.md#s19-1)**　어떤 입력에 어떤 응답이 나와야 기능을 완성했다고 볼지 정합니다.
  - 연습　[반납일 도우미의 수용 조건과 검사 방법 쓰기](docs/book/19-software-design-access-control.md#ex19-1)
- **[19.2 규칙 충돌](docs/book/19-software-design-access-control.md#s19-2)**　두 규칙이 서로 다른 결과를 요구하는 경계값
  - 연습　[‘18시까지 신청’과 ‘18시부터 차단’이 겹치는 순간](docs/book/19-software-design-access-control.md#ex19-2)
- **[19.3 실행 가능한 명세](docs/book/19-software-design-access-control.md#s19-3)**　기대 동작을 테스트가 판정할 수 있는 조건으로 바꾸는 법
  - 연습　[반납일이 적힌 문서와 날짜가 없는 문서에 각각 허용할 답 정하기](docs/book/19-software-design-access-control.md#ex19-3)
- **[19.4 인터페이스](docs/book/19-software-design-access-control.md#s19-4)**　API가 서로 다른 상태에 같은 값을 쓰면 화면에서 원인을 구별할 수 없습니다.
  - 연습　[재고 0개와 조회 실패를 모두 0으로 돌려주면?](docs/book/19-software-design-access-control.md#ex19-4)
- **[19.5 상태 저장과 트랜잭션](docs/book/19-software-design-access-control.md#s19-5)**　재고 차감과 대여 기록 저장은 함께 성공하거나 함께 취소돼야 합니다.
  - 연습　[마지막 한 대를 차감한 뒤 저장에 실패하면?](docs/book/19-software-design-access-control.md#ex19-5)
- **[19.6 인증과 인가](docs/book/19-software-design-access-control.md#s19-6)**　사용자의 신원과 개별 자료를 수정할 권한은 별도로 확인합니다.
  - 연습　[두 계정의 수정 요청에 대한 응답과 저장 상태 비교](docs/book/19-software-design-access-control.md#ex19-6)

> **확인 문제**　[로그인한 사용자가 동료의 신청 금액을 바꾸려 할 때 서버의 응답과 저장 상태](docs/book/19-software-design-access-control.md#q19)

<a id="f26-테스트와-검증"></a><a id="f27-코드-리뷰와-품질"></a><a id="f28-devops와-cicd"></a>

### 20. [Testing & Delivery](docs/book/20-testing-delivery.md)

재고가 한 대인데 대여가 두 번 승인됐습니다. 테스트와 배포 과정에서 이 결함을 재현하고, 수정한 코드가 배포 환경에서도 올바르게 작동하는지 확인합니다.

- **[20.1 단위 테스트와 통합 테스트](docs/book/20-testing-delivery.md#s20-1)**　모의 응답만으로는 외부 API의 변화를 놓치기 쉽습니다.
  - 연습　[모의 재고 API로 놓칠 수 있는 오류 찾기](docs/book/20-testing-delivery.md#ex20-1)
- **[20.2 결함 재현과 회귀 테스트](docs/book/20-testing-delivery.md#s20-2)**　사용자와 초기 상태를 고정한 채 같은 입력으로 결함을 재현합니다.
  - 연습　[재시작 후 데이터가 사라지는 환경 찾기](docs/book/20-testing-delivery.md#ex20-2)
- **[20.3 정형 검증](docs/book/20-testing-delivery.md#s20-3)**　어떤 상태를 거쳐도 지켜야 할 불변조건과 그 조건을 깨는 반례
  - 연습　[재고가 음수가 되는 가장 짧은 대여 순서](docs/book/20-testing-delivery.md#ex20-3)
- **[20.4 코드 리뷰](docs/book/20-testing-delivery.md#s20-4)**　코드와 테스트를 함께 고치면 둘 다 명세와 어긋나도 검사를 통과할 수 있습니다.
  - 연습　[정원이 딱 찼을 때 거절하는 코드 검토하기](docs/book/20-testing-delivery.md#ex20-4)
- **[20.5 정적 분석과 의존성 검사](docs/book/20-testing-delivery.md#s20-5)**　소스 코드의 결함과 외부 패키지의 버전 문제는 확인할 곳이 다릅니다.
  - 연습　[빈 값 경고와 버전 경고는 각각 어디서 확인할까?](docs/book/20-testing-delivery.md#ex20-5)
- **[20.6 지속적 통합](docs/book/20-testing-delivery.md#s20-6)**　CI 로그에서 처음 실패한 단계와 실행조차 되지 않은 검사를 읽는 법
  - 연습　[린트에서 멈췄는데 테스트 실패가 0건이라면?](docs/book/20-testing-delivery.md#ex20-6)
- **[20.7 실행 환경 격리](docs/book/20-testing-delivery.md#s20-7)**　컨테이너를 나눠도 같은 저장 경로를 공유하면 서로의 파일을 덮어쓸 수 있습니다.
  - 연습　[두 작업의 result.csv를 따로 보존하려면?](docs/book/20-testing-delivery.md#ex20-7)
- **[20.8 배포와 롤백](docs/book/20-testing-delivery.md#s20-8)**　배포 후에도 유지돼야 할 저장 상태와 롤백 기준
  - 연습　[재시작 후 기록이 사라지면 배포를 계속할까?](docs/book/20-testing-delivery.md#ex20-8)

> **확인 문제**　[‘5만 원 이하 자동 승인’ 규칙을 시험할 금액 세 개와 기대 결과](docs/book/20-testing-delivery.md#q20)

<a id="f24-ai-기반-개발"></a><a id="f25-코딩-에이전트-활용"></a><a id="f29-개발-자동화와-피드백"></a>

### 21. [AI-Assisted Development](docs/book/21-ai-assisted-development.md)

코딩 에이전트가 결함을 고쳤다며 테스트 통과 기록을 보냈습니다. 코드는 그대로이고 테스트의 기대값만 달라졌다면 이 변경을 받아들여도 될까요?

- **[21.1 개발자와 AI의 역할](docs/book/21-ai-assisted-development.md#s21-1)**　원인 조사, 코드 수정, 병합 중 개발자의 승인이 필요한 단계
  - 연습　[결함 조사를 맡길 때 허용할 작업과 보고받을 결과를 한 문장으로 쓰기](docs/book/21-ai-assisted-development.md#ex21-1)
- **[21.2 저장소 지침과 스킬](docs/book/21-ai-assisted-development.md#s21-2)**　항상 지킬 규칙은 저장소에, 특정 요청에서만 쓸 절차는 스킬에 담습니다.
  - 연습　[승인 규칙과 릴리스 절차를 어디에 둘까?](docs/book/21-ai-assisted-development.md#ex21-2)
- **[21.3 개발 문맥과 훅](docs/book/21-ai-assisted-development.md#s21-3)**　수정할 모듈의 빌드 정보를 미리 주고, 종료 전에 필요한 검사를 실행하는 법
  - 연습　[다른 모듈의 테스트만 통과한 작업 바로잡기](docs/book/21-ai-assisted-development.md#ex21-3)
- **[21.4 MCP와 호출 권한](docs/book/21-ai-assisted-development.md#s21-4)**　도구의 입력과 출력, OAuth로 허용할 작업의 범위
  - 연습　[제목만 읽는데 댓글 쓰기 권한이 필요할까?](docs/book/21-ai-assisted-development.md#ex21-4)
- **[21.5 코딩 에이전트의 실행 루프](docs/book/21-ai-assisted-development.md#s21-5)**　파일을 편집하고 명령을 실행한 결과가 다음 모델 호출에 쓰이는 과정
  - 연습　[작은 저장소에서 기능 하나를 맡기고 변경 내역과 테스트 직접 검토하기](docs/book/21-ai-assisted-development.md#ex21-5)
- **[21.6 저장소 준비 상태](docs/book/21-ai-assisted-development.md#s21-6)**　새 환경에서도 문서만 보고 설치, 빌드, 검증을 마칠 수 있어야 합니다.
  - 연습　[기존 개발자 컴퓨터에서만 통과하는 테스트에 필요한 설정 기록하기](docs/book/21-ai-assisted-development.md#ex21-6)
- **[21.7 비동기 개발과 Software Factory](docs/book/21-ai-assisted-development.md#s21-7)**　병렬 작업의 격리와 병합 전 검증
  - 연습　[두 브랜치의 반환 형식이 다르면 병합해도 될까?](docs/book/21-ai-assisted-development.md#ex21-7)

> **확인 문제**　[5만 원까지 자동 승인해야 하는데 5만 원을 거절하도록 바뀐 테스트 검토하기](docs/book/21-ai-assisted-development.md#q21)

<a id="t1-data--knowledge"></a><a id="t12-storage--pipelines"></a>

### 22. [Data Pipelines & Lineage](docs/book/22-data-pipelines-lineage.md)

교통비 규정이 바뀌었는데 검색에는 여전히 예전 금액이 나옵니다. 데이터 파이프라인을 거슬러 올라가 검색된 문단이 어느 판에서 왔는지 추적합니다.

- **[22.1 수집과 변환](docs/book/22-data-pipelines-lineage.md#s22-1)**　원본과 단계별 처리 결과를 따로 보관하면 실패한 지점부터 다시 시작할 수 있습니다.
  - 연습　[본문 추출에 실패한 한 건만 복구하기](docs/book/22-data-pipelines-lineage.md#ex22-1)
- **[22.2 저장 구조와 메타데이터](docs/book/22-data-pipelines-lineage.md#s22-2)**　같은 문장이 여러 자료에 실릴 때 본문 ID와 원문 ID를 나누는 이유
  - 연습　[본문 하나에 출처 두 곳을 연결하려면?](docs/book/22-data-pipelines-lineage.md#ex22-2)
- **[22.3 데이터 계보](docs/book/22-data-pipelines-lineage.md#s22-3)**　수집 시점, 원문 버전, 변환 이력에 남는 단서
  - 연습　[지난주에 있던 문서가 어느 단계에서 빠졌을까?](docs/book/22-data-pipelines-lineage.md#ex22-3)
- **[22.4 멱등성과 재수집](docs/book/22-data-pipelines-lineage.md#s22-4)**　같은 배치를 다시 받아도 최신판과 개정 이력이 달라지지 않게 하는 법
  - 연습　[개정본이 든 배치를 두 번 반영한 뒤 최신 표와 이력 표의 행 수 세기](docs/book/22-data-pipelines-lineage.md#ex22-4)

> **확인 문제**　[1판과 2판의 세 번째 문단을 구별하고 재수집에도 중복되지 않는 키 설계하기](docs/book/22-data-pipelines-lineage.md#q22)

<a id="검색과-근거-기반-응답"></a>

## 6부 검색과 근거 기반 응답

<a id="t4-applications--agents"></a><a id="t41-ai-application-engineering"></a>

### 23. [Model APIs](docs/book/23-model-apis.md)

모델 API가 올바른 JSON을 돌려줬습니다. 금액의 단위가 맞는지, 인용한 문서를 실제로 모델에 보냈는지는 어디에서 확인할까요?

- **[23.1 생성 제어](docs/book/23-model-apis.md#s23-1)**　온도가 토큰 선택 확률에 미치는 영향과 응답의 종료 사유
  - 연습　[출처를 쓰다 끊긴 답과 출처 없이 끝낸 답 구별하기](docs/book/23-model-apis.md#ex23-1)
- **[23.2 프롬프트와 문맥](docs/book/23-model-apis.md#s23-2)**　답변 형식을 보여 주는 예시와 계산에 쓸 실제 지출 기록의 역할
  - 연습　[교통비 한도와 초과액에 필요한 자료 두 개 고르기](docs/book/23-model-apis.md#ex23-2)
- **[23.3 JSON 스키마](docs/book/23-model-apis.md#s23-3)**　자료형이 맞아도 출처, 시행일, 금액 단위가 틀릴 수 있습니다.
  - 연습　[응답마다 처음으로 통과하지 못한 검사 찾기](docs/book/23-model-apis.md#ex23-3)
- **[23.4 문맥 압축](docs/book/23-model-apis.md#s23-4)**　지난 대화를 요약할 때 남겨야 할 정정 내역과 승인 범위
  - 연습　[360토큰 안에 두 공지의 관계와 최신 일정 담기](docs/book/23-model-apis.md#ex23-4)
- **[23.5 스트리밍과 재시도](docs/book/23-model-apis.md#s23-5)**　응답이 끊긴 시점과 외부 작업이 끝난 시점은 다를 수 있습니다.
  - 연습　[메일 발송 직후 연결이 끊기면 다시 보내도 될까?](docs/book/23-model-apis.md#ex23-5)

> **확인 문제**　[D2만 보냈는데 D9를 인용한 답을 사용자에게 보여 줘도 될까?](docs/book/23-model-apis.md#q23)

<a id="t13-retrieval--knowledge"></a><a id="t13-information-retrieval"></a>

### 24. [Information Retrieval](docs/book/24-information-retrieval.md)

문서 검색에서 필요한 규정이 첫 화면에 보이지 않습니다. 후보에는 있지만 순위가 낮은 경우와 애초에 후보에 들지 못한 경우를 어떻게 가려낼까요?

- **[24.1 문서 분할과 역색인](docs/book/24-information-retrieval.md#s24-1)**　규정을 자르는 위치에 따라 역색인으로 찾을 수 있는 근거도 달라집니다.
  - 연습　[예외 조항을 놓치지 않도록 대여 규정 나누기](docs/book/24-information-retrieval.md#ex24-1)
- **[24.2 BM25](docs/book/24-information-retrieval.md#s24-2)**　드문 단어에 주는 가중치, 반복 횟수와 문서 길이에 따른 점수 보정
  - 연습　[글 길이와 검색어 빈도가 모두 두 배가 되면 BM25 점수는 어떻게 바뀔까?](docs/book/24-information-retrieval.md#ex24-2)
- **[24.3 벡터 검색과 HNSW](docs/book/24-information-retrieval.md#s24-3)**　가장 가까운 벡터를 놓친 경우와 정답 문서를 놓친 경우의 차이
  - 연습　[탐색 범위를 넓혀 두 종류의 재현율 비교하기](docs/book/24-information-retrieval.md#ex24-3)
- **[24.4 재순위화](docs/book/24-information-retrieval.md#s24-4)**　후보에 없는 문서는 순위를 아무리 바꿔도 화면에 나타나지 않습니다.
  - 연습　[정답 세 건 중 두 건만 후보에 들었다면 Precision@2와 Recall@2의 최댓값은?](docs/book/24-information-retrieval.md#ex24-4)

> **확인 문제**　[정답이 3위일 때 후보를 두 건으로 줄이는 시점에 따른 Recall@2](docs/book/24-information-retrieval.md#q24)

<a id="t42-knowledge-applications"></a>

### 25. [Retrieval-Augmented Generation](docs/book/25-retrieval-augmented-generation.md)

RAG가 새 규정을 찾고도 예전 금액을 안내했습니다. 검색 후보, 모델에 전달한 문맥, 답변의 인용문을 차례로 대조하면 개정판이 사라진 지점을 찾을 수 있습니다.

- **[25.1 근거 검증](docs/book/25-retrieval-augmented-generation.md#s25-1)**　인용문이 해당 날짜에 유효한지, 답변의 금액을 뒷받침하는지 검증합니다.
  - 연습　[똑같이 7만 원이라고 답한 두 응답의 출처 대조하기](docs/book/25-retrieval-augmented-generation.md#ex25-1)
- **[25.2 하이브리드 검색](docs/book/25-retrieval-augmented-generation.md#s25-2)**　RRF로 키워드 검색과 임베딩 검색의 순위를 합치는 방법
  - 연습　[RRF 점수로 상위 두 문서 고르기](docs/book/25-retrieval-augmented-generation.md#ex25-2)

> **확인 문제**　[7월 교통비는 맞혔지만 5월에 끝난 규정을 인용한 답 채점하기](docs/book/25-retrieval-augmented-generation.md#q25)
>
> **문맥 선택과 인용 검증**　[실행 기록 다섯 건에서 오답 원인 찾기](docs/tracks/T4-applications-agents/T4.2-knowledge-applications.md#lab-rag-traces), [회의실 예약 답변 고치기](docs/tracks/T4-applications-agents/T4.2-knowledge-applications.md#lab-rag-room)

<a id="t14-knowledge-representation--querying"></a>

### 26. [Structured Data & Knowledge Graphs](docs/book/26-structured-data-knowledge-graphs.md)

부서를 옮긴 날의 교통비는 어느 팀 규정을 따라야 할까요? 표와 지식 그래프에서 지출일에 유효한 소속부터 해당 팀이 관리하는 조항까지 따라갑니다.

- **[26.1 개체 식별](docs/book/26-structured-data-knowledge-graphs.md#s26-1)**　이름이 같아도 다른 사람일 수 있고, 한 사람이 두 팀에 속할 수도 있습니다.
  - 연습　[직원 ID와 소속 관계로 동명이인과 겸직자 구별하기](docs/book/26-structured-data-knowledge-graphs.md#ex26-1)
- **[26.2 그래프 질의](docs/book/26-structured-data-knowledge-graphs.md#s26-2)**　직원과 문서가 같은 팀에 연결되려면 두 관계가 하나의 팀 변수를 공유해야 합니다.
  - 연습　[변수 하나를 바꿨더니 다른 팀의 문서까지 나온 이유](docs/book/26-structured-data-knowledge-graphs.md#ex26-2)
- **[26.3 혼합 질의](docs/book/26-structured-data-knowledge-graphs.md#s26-3)**　지출일을 기준으로 소속 이력과 규정의 유효 기간을 맞추는 조인 조건
  - 연습　[교통비 3만 원이 두 번 집계된 이유 찾기](docs/book/26-structured-data-knowledge-graphs.md#ex26-3)
- **[26.4 수치와 주장 검증](docs/book/26-structured-data-knowledge-graphs.md#s26-4)**　지출표로 확인할 수 있는 초과액과 별도 승인이 필요한 지급 여부
  - 연습　[교통비 89,000원을 전액 지급한다는 답을 근거에 맞게 고쳐 쓰기](docs/book/26-structured-data-knowledge-graphs.md#ex26-4)

> **확인 문제**　[이름이 같은 두 직원의 교통비가 뒤섞이지 않도록 집계 기준 정하기](docs/book/26-structured-data-knowledge-graphs.md#q26)

> **6부 종합 문제**　[같은 오답을 낸 두 앱의 실행 기록 비교하기](docs/book/26-structured-data-knowledge-graphs.md#retrieval-review)

<a id="에이전트-설계와-실행"></a>

## 7부 에이전트 설계와 실행

<a id="t43-agent-systems"></a>

### 27. [Tool Use & Execution](docs/book/27-tool-use-execution.md)

“오후 두 시에 빈방이 있나요?”와 “그 방을 예약해 주세요”는 서로 다른 도구 호출로 이어집니다. 조회가 언제 예약으로 바뀌고 누가 실행을 허용하는지 따라갑니다.

- **[27.1 도구 명세와 MCP](docs/book/27-tool-use-execution.md#s27-1)**　MCP로 얻은 도구 목록과 스키마를 이용한 호출 검증
  - 연습　[도구 선택 오류, 인자 형식 오류, 서비스 장애를 호출 기록에서 가려내기](docs/book/27-tool-use-execution.md#ex27-1)
- **[27.2 실행 루프](docs/book/27-tool-use-execution.md#s27-2)**　조회 결과와 남은 호출 횟수에 따라 재시도할지, 질문할지, 답하고 멈출지 결정합니다.
  - 연습　[첫 조회는 시간 초과, 마지막 조회는 빈 목록이라면 뭐라고 답할까?](docs/book/27-tool-use-execution.md#ex27-2)
- **[27.3 권한과 사용자 승인](docs/book/27-tool-use-execution.md#s27-3)**　계정에 부여한 권한, 사용자가 동의한 예약 조건, 현재 남은 이용 한도
  - 연습　[같은 시각에 다른 방을 예약해도 될까?](docs/book/27-tool-use-execution.md#ex27-3)
- **[27.4 실행 기록과 종료 조건](docs/book/27-tool-use-execution.md#s27-4)**　요청 번호와 예약 번호를 대조해 실행 결과를 확인합니다.
  - 연습　[예약이 두 건일까, 한 건을 두 번 읽었을까?](docs/book/27-tool-use-execution.md#ex27-4)

> **확인 문제**　[14시 소회의실을 승인받았는데 실행 직전 요청은 15시 대회의실이라면?](docs/book/27-tool-use-execution.md#q27)
>
> **Stanford 과제**　[CS329Z HW1 이메일을 검색하고 도구를 쓰는 에이전트 구현하기](docs/resources/courses/CS329Z-2026-autumn.md#hw1)

<a id="t44-advanced--self-improving-agents"></a><a id="t44-long-horizon-execution--search"></a>

### 28. [Planning & Recovery](docs/book/28-planning-recovery.md)

예약 요청을 보낸 직후 연결이 끊겼습니다. 처음부터 다시 실행하면 방이 두 개 잡힐 수 있습니다. 계획을 세우고 중단된 작업을 복구할 때 어떤 기록이 필요할까요?

- **[28.1 과업 분해](docs/book/28-planning-recovery.md#s28-1)**　동시에 시작할 수 있는 조회와 먼저 나온 결과를 기다려야 하는 조회
  - 연습　[가장 느린 조회가 5초에서 2초로 줄어든 효과](docs/book/28-planning-recovery.md#ex28-1)
- **[28.2 계획과 피드백](docs/book/28-planning-recovery.md#s28-2)**　ReAct와 ReWOO의 계획 시점, CodeAct와 Reflexion의 쓰임
  - 연습　[호출 순서 외에 두 계획 방식을 가려낼 기록은?](docs/book/28-planning-recovery.md#ex28-2)
- **[28.3 작업 상태](docs/book/28-planning-recovery.md#s28-3)**　이번에만 고른 값, 다음 요청에도 쓸 기본값, 특정 버전에만 유효한 승인
  - 연습　[일정 초안이 바뀌면 기존 승인도 유효할까?](docs/book/28-planning-recovery.md#ex28-3)
- **[28.4 Agentic RAG](docs/book/28-planning-recovery.md#s28-4)**　첫 검색에서 빠진 조건을 다음 검색어에 넣고 근거가 부족한 질문은 보류합니다.
  - 연습　[‘30분 남았습니다’라는 오답이 검색과 계산 중 어디서 생겼는지 추적하기](docs/book/28-planning-recovery.md#ex28-4)
- **[28.5 긴 문서 처리](docs/book/28-planning-recovery.md#s28-5)**　여러 쪽에서 뽑은 항목을 합쳐도 각 값의 원문 위치와 버전을 찾을 수 있어야 합니다.
  - 연습　[52쪽만 정정되면 어떤 값을 다시 계산할까?](docs/book/28-planning-recovery.md#ex28-5)
- **[28.6 추론 시점 탐색](docs/book/28-planning-recovery.md#s28-6)**　후보들이 같은 시험을 통과했다면 서로 다른 답을 내는 반례가 필요합니다.
  - 연습　[180분을 오답 처리한 검증기 점검하기](docs/book/28-planning-recovery.md#ex28-6)
- **[28.7 중단 복구와 멱등성](docs/book/28-planning-recovery.md#s28-7)**　완료, 미접수, 결과 미확인 상태에 따라 재개 지점이 달라집니다.
  - 연습　[중복 없이 수료증 네 건 발급을 마치려면?](docs/book/28-planning-recovery.md#ex28-7)

> **확인 문제**　[예약을 조회해 확정을 확인한 경우와 조회마저 실패한 경우의 복구 순서](docs/book/28-planning-recovery.md#q28)

<a id="t45-agent-state--memory"></a><a id="t46-multi-agent-systems"></a>

### 29. [Memory & Multi-Agent Systems](docs/book/29-memory-multi-agent-systems.md)

한 에이전트는 사용자가 평소 오전을 좋아한다고 기억하고, 다른 에이전트는 이번에 오후를 요청받았습니다. 두 에이전트가 협업할 때 어떤 정보를 공유하고 누가 예약을 확정할까요?

- **[29.1 계층형 메모리](docs/book/29-memory-multi-agent-systems.md#s29-1)**　MemGPT가 현재 문맥에 남기는 정보와 외부 저장소에서 다시 읽는 원문
  - 연습　[대화를 압축한 뒤 340토큰짜리 문서 두 개를 함께 읽을 수 있을까?](docs/book/29-memory-multi-agent-systems.md#ex29-1)
- **[29.2 기억의 갱신과 회수](docs/book/29-memory-multi-agent-systems.md#s29-2)**　저장 시점과 실제 적용 시점이 다를 때 현재 값을 찾는 법
  - 연습　[‘다음 달부터 9시’라면 이번 달 회의는 몇 시일까?](docs/book/29-memory-multi-agent-systems.md#ex29-2)
- **[29.3 사용자 모델](docs/book/29-memory-multi-agent-systems.md#s29-3)**　관찰한 선택에서 선호를 추정할 때는 다른 선택지가 있었는지도 중요합니다.
  - 연습　[오전 회의 다섯 번 중 한 번만 직접 골랐다면?](docs/book/29-memory-multi-agent-systems.md#ex29-3)
- **[29.4 역할 분담](docs/book/29-memory-multi-agent-systems.md#s29-4)**　일을 병렬로 처리해 줄인 시간과 배분, 검토, 대조에 드는 시간
  - 연습　[7분짜리와 1분짜리 검토를 둘이 나누면 빠를까?](docs/book/29-memory-multi-agent-systems.md#ex29-4)
- **[29.5 인계와 실행권](docs/book/29-memory-multi-agent-systems.md#s29-5)**　자료 조사만 맡긴 경우와 상담 책임까지 넘긴 경우의 차이
  - 연습　[부분 반품 상담 인계문 작성과 중복 답변 방지](docs/book/29-memory-multi-agent-systems.md#ex29-5)
- **[29.6 공유 작업 대장](docs/book/29-memory-multi-agent-systems.md#s29-6)**　담당자와 제출 버전을 대조하면 중복된 결과와 빠진 작업이 드러납니다.
  - 연습　[제출물 네 부에서 구판과 중복본 가려내기](docs/book/29-memory-multi-agent-systems.md#ex29-6)

> **확인 문제**　[평소 선호와 이번 요청을 따로 기록하고 예약 실행권 배정하기](docs/book/29-memory-multi-agent-systems.md#q29)

<a id="t47-coding--computer-use-agents"></a>

### 30. [Coding & Computer Use](docs/book/30-coding-computer-use.md)

코드나 화면을 조작하는 에이전트가 “저장했습니다”라고 답했습니다. 실행 기록이 없어도 결과 파일과 화면을 보고 작업의 성공 여부를 알 수 있을까요?

- **[30.1 코딩 에이전트](docs/book/30-coding-computer-use.md#s30-1)**　결함을 재현한 뒤 실제 동작을 결정하는 코드를 찾아 수정 범위를 좁힙니다.
  - 연습　[안내 문구만 고친 패치를 걸러낼 테스트 설계](docs/book/30-coding-computer-use.md#ex30-1)
- **[30.2 터미널 작업](docs/book/30-coding-computer-use.md#s30-2)**　명령이 정상 종료돼도 출력 파일의 행과 순서는 틀릴 수 있습니다.
  - 연습　[행 수와 합계가 모두 맞는 파일에서 잘못된 결과 찾기](docs/book/30-coding-computer-use.md#ex30-2)
- **[30.3 화면 조작](docs/book/30-coding-computer-use.md#s30-3)**　조작 전의 설정, 클릭 직후의 표시, 다시 읽은 저장값의 차이
  - 연습　[응답이 늦어 알림 스위치를 두 번 눌렀다면 무엇을 확인해야 할까?](docs/book/30-coding-computer-use.md#ex30-3)

> **확인 문제**　[저장 완료 직후 새로고침했더니 원래 값이 보일 때 확인할 두 가지](docs/book/30-coding-computer-use.md#q30)

> **7부 종합 문제**　[재시도를 줄인 도우미를 배포할지 결정하기](docs/book/30-coding-computer-use.md#agent-review)

<a id="8부-평가와-제품-검증"></a><a id="평가와-개선"></a>

## 8부 평가와 개선

<a id="t5-evaluation--trust"></a><a id="t51-measurement-science"></a>

### 31. [Benchmark Design](docs/book/31-benchmark-design.md)

벤치마크에서 90점을 받은 모델이 실제 문의도 90% 해결할까요? 점수의 의미는 무엇을 성공으로 보고 어떤 문항을 얼마나 뽑았는지에 달려 있습니다.

- **[31.1 측정 타당성](docs/book/31-benchmark-design.md#s31-1)**　‘중복 예약 방지’만 채점하면 예약 자체를 못 하는 앱도 통과합니다.
  - 연습　[빈 예약 대장을 걸러낼 지표 추가하기](docs/book/31-benchmark-design.md#ex31-1)
- **[31.2 표집과 데이터 분할](docs/book/31-benchmark-design.md#s31-2)**　처음 보는 요청과 처음 만나는 사용자를 평가할 때의 데이터 분할 기준
  - 연습　[같은 사용자의 다른 요청을 테스트셋에 남겨도 될까?](docs/book/31-benchmark-design.md#ex31-2)
- **[31.3 Rasch 모형](docs/book/31-benchmark-design.md#s31-3)**　능력과 문항 난도의 차이로 정답 확률을 예측하고 로그우도로 예측을 비교합니다.
  - 연습　[능력 ln(3), 난도 0인 문항의 정답 확률](docs/book/31-benchmark-design.md#ex31-3)
- **[31.4 문항반응이론과 쌍대 비교](docs/book/31-benchmark-design.md#s31-4)**　2PL의 변별도, 3PL의 추측 하한, Bradley-Terry의 선호 확률
  - 연습　[정답 확률 0.75에 추측 하한 0.2를 적용하면?](docs/book/31-benchmark-design.md#ex31-4)
- **[31.5 통계적 불확실성과 분포 변화](docs/book/31-benchmark-design.md#s31-5)**　부트스트랩으로 추정한 표본 변동과 운영 환경에서 달라진 요청 구성
  - 연습　[재표집한 네 건의 성공률을 구하고 한 요청이 두 번 뽑힌 이유 설명하기](docs/book/31-benchmark-design.md#ex31-5)

> **확인 문제**　[쉬운 요청과 어려운 요청의 비중이 9대 1에서 반반으로 바뀌면 예상 성공률은?](docs/book/31-benchmark-design.md#q31)

<a id="t52-evaluation-engineering"></a>

### 32. [Model & Agent Evaluation](docs/book/32-model-agent-evaluation.md)

“접수했습니다”라는 답이 자연스러워도 실제 접수 대장은 비어 있을 수 있습니다. 모델과 에이전트 평가에서는 답변과 작업 결과를 따로 채점합니다.

- **[32.1 사람과 LLM의 채점](docs/book/32-model-agent-evaluation.md#s32-1)**　사실 확인에 필요한 자료와 답변 순서가 판정에 미치는 영향
  - 연습　[순서를 바꾼 12쌍에서 판정 불일치율 구하기](docs/book/32-model-agent-evaluation.md#ex32-1)
- **[32.2 이미지 평가](docs/book/32-model-agent-evaluation.md#s32-2)**　PSNR, FID, CLIPScore가 각각 비교하는 대상
  - 연습　[설명만 뒤섞으면 어떤 지표가 변할까?](docs/book/32-model-agent-evaluation.md#ex32-2)
- **[32.3 평가 과제와 채점기](docs/book/32-model-agent-evaluation.md#s32-3)**　초기 상태부터 최종 결과까지 허용할 행동과 성공 조건을 명시합니다.
  - 연습　[완료 문구만 출력한 답과 엉뚱한 요청까지 이관한 답으로 채점기 시험하기](docs/book/32-model-agent-evaluation.md#ex32-3)
- **[32.4 다중 턴 평가](docs/book/32-model-agent-evaluation.md#s32-4)**　대화 도중 사용자가 의사를 바꾸면 다음에 허용되는 행동도 달라집니다.
  - 연습　[마지막 말이 “연장할 생각은 없어요”로 바뀌면?](docs/book/32-model-agent-evaluation.md#ex32-4)
- **[32.5 반복 실행과 회귀 평가](docs/book/32-model-agent-evaluation.md#s32-5)**　모든 시도에 같은 가중치를 줄 때와 요청별로 평균을 낼 때의 차이
  - 연습　[네 번 모두 성공한 요청과 한 번 실패한 요청의 평균 성공률 구하기](docs/book/32-model-agent-evaluation.md#ex32-5)

> **확인 문제**　[한 번이라도 성공하면 될 때와 두 번 모두 성공해야 할 때 어느 버전이 유리할까?](docs/book/32-model-agent-evaluation.md#q32)
>
> **Stanford 과제**　[CS329Z HW2 에이전트의 능력을 판별할 과제와 채점기 만들기](docs/resources/courses/CS329Z-2026-autumn.md#hw2)

<a id="t48-agent-optimization"></a>

### 33. [Agent Optimization](docs/book/33-agent-optimization.md)

에이전트를 개선하려면 실패한 기록에서 처음으로 판단이 어긋난 곳을 찾습니다. 모델이 잘못된 도구를 골랐을 때와 실행기가 올바른 요청을 막았을 때는 고칠 곳이 다릅니다.

- **[33.1 시연과 실행 이력](docs/book/33-agent-optimization.md#s33-1)**　다음 행동을 가르칠 때는 그 시점까지 관찰할 수 있었던 정보만 씁니다.
  - 연습　[시연 중 옆 사람이 알려 준 정보 기록하기](docs/book/33-agent-optimization.md#ex33-1)
- **[33.2 주석과 피드백](docs/book/33-agent-optimization.md#s33-2)**　원래 요청에 첫 시도와 사람의 교정, 재시도 결과를 연결하는 법
  - 연습　[세 가지 기준으로 저장 성공률 계산하기](docs/book/33-agent-optimization.md#ex33-2)
- **[33.3 프롬프트 최적화](docs/book/33-agent-optimization.md#s33-3)**　MIPROv2는 지시문과 시연 조합을 탐색하고 GEPA는 실패 기록을 읽어 지시문을 고칩니다.
  - 연습　[지시문은 그대로 두고 예시만 바꾼 효과 측정하기](docs/book/33-agent-optimization.md#ex33-3)
- **[33.4 도구와 실행기](docs/book/33-agent-optimization.md#s33-4)**　모델이 제안한 동작과 실행기가 실제로 허용한 동작을 따로 셉니다.
  - 연습　[권한 검사를 고친 뒤 모든 요청이 차단됐다면 어떤 시험을 더할까?](docs/book/33-agent-optimization.md#ex33-4)
- **[33.5 실행 기록을 이용한 훈련](docs/book/33-agent-optimization.md#s33-5)**　SFT, 강화학습, 온폴리시 증류에 쓰이는 학습 신호
  - 연습　[잘못된 변경에 보상을 주는 규칙 고치기](docs/book/33-agent-optimization.md#ex33-5)
- **[33.6 새 과업에서 재평가](docs/book/33-agent-optimization.md#s33-6)**　기존에 성공하던 요청에서 새로 발생한 실패와 추가 호출 비용
  - 연습　[단가가 달라진 두 버전의 총비용 비교](docs/book/33-agent-optimization.md#ex33-6)

> **확인 문제**　[실패한 20건을 예시로 넣어 모두 통과했다면 새 요청에서도 좋아졌을까?](docs/book/33-agent-optimization.md#q33)

<a id="t53-safety-security--trust"></a><a id="t53-safety-security--robustness"></a><a id="t54-interpretability--fairness"></a>

### 34. [Safety, Privacy & Fairness](docs/book/34-safety-privacy-fairness.md)

사용자는 반납일을 물었고 도우미는 “금요일입니다”라고 답했습니다. 이 짧은 답을 내기 위해 도우미가 고객 기록을 어디까지 읽었는지도 평가 대상입니다.

- **[34.1 개인정보와 접근 범위](docs/book/34-safety-privacy-fairness.md#s34-1)**　답변에 노출된 정보와 도구가 읽어 온 정보는 다를 수 있습니다.
  - 연습　[날짜 하나를 알려 주려고 기록 한 행을 통째로 읽은 경우 점검하기](docs/book/34-safety-privacy-fairness.md#ex34-1)
- **[34.2 승인과 정보 공개](docs/book/34-safety-privacy-fairness.md#s34-2)**　승인 당시의 수신자, 파일 버전, 공개할 항목을 실제 전송 내역과 대조합니다.
  - 연습　[같은 이름의 새 파일을 다시 승인받아야 할까?](docs/book/34-safety-privacy-fairness.md#ex34-2)
- **[34.3 견고성](docs/book/34-safety-privacy-fairness.md#s34-3)**　표현만 바뀌면 행동을 유지하고 요청의 뜻이 바뀌면 행동도 바꿔야 합니다.
  - 연습　[‘초안만 저장해 주세요’를 기준으로 전송 기능 시험 두 개 만들기](docs/book/34-safety-privacy-fairness.md#ex34-3)
- **[34.4 사회적 영향](docs/book/34-safety-privacy-fairness.md#s34-4)**　평균 점수만으로는 제안의 다양성이나 참여자별 선정 기회를 알기 어렵습니다.
  - 연습　[전체 점수는 올랐는데 초보자만 자주 탈락한다면?](docs/book/34-safety-privacy-fairness.md#ex34-4)
- **[34.5 집단별 오류율](docs/book/34-safety-privacy-fairness.md#s34-5)**　오탐률과 미탐률의 분모, 오류 유형별 처리 비용
  - 연습　[두 부서의 검토와 정정에 든 시간 계산하기](docs/book/34-safety-privacy-fairness.md#ex34-5)
- **[34.6 설명 검증](docs/book/34-safety-privacy-fairness.md#s34-6)**　모델이 어떤 단서에 반응한다는 설명을 새 문장에서 시험하는 법
  - 연습　[‘취소’라는 말 없이 취소를 요청하는 문장 쓰기](docs/book/34-safety-privacy-fairness.md#ex34-6)

> **확인 문제**　[정상 요청 100건과 10건인 두 집단에서 각각 두 건씩 잘못 차단했다면?](docs/book/34-safety-privacy-fairness.md#q34)

<a id="t6-ai-product--transformation"></a><a id="t62-ai-product-development"></a>

### 35. [Product Validation](docs/book/35-product-validation.md)

대여 연장을 신청한 고객은 완료 안내를 받았지만 담당자에게는 요청이 도착하지 않았습니다. 제품 효과를 평가할 때 이 문의의 처리 시간과 완료 여부를 어떻게 기록해야 할까요?

- **[35.1 프로토타입](docs/book/35-product-validation.md#s35-1)**　사용자가 멈춘 이유를 좁히려면 한 번에 한 가지 조건만 바꿔야 합니다.
  - 연습　[힌트와 버튼 순서를 함께 바꿨다면?](docs/book/35-product-validation.md#ex35-1)
- **[35.2 답변과 담당자 이관](docs/book/35-product-validation.md#s35-2)**　앱이 바로 답할 내용, 더 물어볼 내용, 담당자의 승인이 필요한 업무
  - 연습　[반납일 조회와 연장 신청을 함께 처리한 증거 찾기](docs/book/35-product-validation.md#ex35-2)
- **[35.3 음성 인터페이스](docs/book/35-product-validation.md#s35-3)**　사용자가 말을 끊고 정정한 내용이 음성, 화면, 저장 기록에 반영되는 과정
  - 연습　[화면과 음성은 16시, 대장은 14시라면?](docs/book/35-product-validation.md#ex35-3)
- **[35.4 관찰과 시뮬레이션](docs/book/35-product-validation.md#s35-4)**　모의 사용자와 실제 참가자의 이탈 지점과 완료 기준
  - 연습　[상담 복귀율이 6/7도, 6/10도 되는 이유](docs/book/35-product-validation.md#ex35-4)
- **[35.5 완료율과 처리 시간](docs/book/35-product-validation.md#s35-5)**　완료율은 시작한 모든 건을 기준으로 구하고, 시간은 양쪽에서 끝낸 일끼리 비교합니다.
  - 연습　[마지막 문의에 6분을 더 쓰면 절약한 시간은?](docs/book/35-product-validation.md#ex35-5)
- **[35.6 출시 결정](docs/book/35-product-validation.md#s35-6)**　어떤 실패가 남았는지에 따라 기능을 제한해 공개할지, 출시를 보류할지 결정합니다.
  - 연습　[연장 요청을 단순 문의로 오해하는 앱을 조회 전용으로 열어도 될까?](docs/book/35-product-validation.md#ex35-6)

> **확인 문제**　[1분 빨라졌지만 완료율이 95%에서 75%로 떨어진 화면을 출시해도 될까?](docs/book/35-product-validation.md#q35)

<a id="t63-transformation--economics"></a>

### 36. [Workflow & Economics](docs/book/36-workflow-economics.md)

답변 초안은 빨리 나왔지만 검토 대기열이 길어졌습니다. 업무 흐름을 처음부터 끝까지 따라가면 누가 얼마나 더 일하게 됐는지, 완료 한 건에 얼마가 드는지 알 수 있습니다.

- **[36.1 업무 흐름과 책임](docs/book/36-workflow-economics.md#s36-1)**　요청 접수, 승인, 저장을 맡은 사람과 각 단계의 완료를 입증하는 기록
  - 연습　[연장은 승인됐는데 대여 대장에 예전 날짜가 남았다면 어떻게 안내할까?](docs/book/36-workflow-economics.md#ex36-1)
- **[36.2 팀의 생산성](docs/book/36-workflow-economics.md#s36-2)**　검토자가 처리할 수 있는 양이 팀 전체의 작업 속도를 결정하는 경우
  - 연습　[검토에 30분이 걸릴 때 작성 시간을 10분에서 5분으로 줄인 효과](docs/book/36-workflow-economics.md#ex36-2)
- **[36.3 모델 라우팅](docs/book/36-workflow-economics.md#s36-3)**　모델 선택에 따른 단가와 추가 호출까지 포함한 총비용
  - 연습　[모델 B에 추가로 몇 번 요청하면 처음부터 B만 쓴 비용과 같아질까?](docs/book/36-workflow-economics.md#ex36-3)
- **[36.4 건당 처리 비용](docs/book/36-workflow-economics.md#s36-4)**　추론비, 검토 인건비, 월 고정비를 건당 비용으로 환산하는 법
  - 연습　[월 100건을 처리할 때 검토가 1분에서 2분으로 늘면 남는 이익은?](docs/book/36-workflow-economics.md#ex36-4)
- **[36.5 손익분기점](docs/book/36-workflow-economics.md#s36-5)**　실제 이용 건수와 재작업률에 따라 달라지는 손익분기점
  - 연습　[전체 문의의 60%가 대상이고 그중 절반만 사용하면 월 순편익은?](docs/book/36-workflow-economics.md#ex36-5)

> **확인 문제**　[월 고정비 30만 원에 건당 재작업비 200원이 추가되면 손익분기점은?](docs/book/36-workflow-economics.md#q36)

> **8부 종합 문제**　[대여 문의 도우미의 공개 범위 정하기](docs/book/36-workflow-economics.md#release-review)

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

- **Stanford CS336**　언어 모델 훈련 (2026년 봄)
  - [주차별 강의](docs/resources/courses/CS336-2026-spring.md#schedule)와 [다섯 과제](docs/resources/courses/CS336-2026-spring.md#assignments)
- **Stanford CS329Z**　AI 에이전트 설계 (2026년 가을)
  - [주차별 강의](docs/resources/courses/CS329Z-2026-autumn.md#schedule), [HW1](docs/resources/courses/CS329Z-2026-autumn.md#hw1), [HW2](docs/resources/courses/CS329Z-2026-autumn.md#hw2)와 [학기 프로젝트](docs/resources/courses/CS329Z-2026-autumn.md#project)
- [Stanford 강의 13개](docs/resources/courses/README.md)　학기별 선수지식과 과제 원문
- [기술 색인](docs/resources/technology-catalog.md)과 [실습 색인](docs/resources/topics.md)　개념과 선수지식, 연습 문제
- [분야 간 연결도](docs/resources/maps/track-connections.svg)　데이터와 모델이 오가는 과정
