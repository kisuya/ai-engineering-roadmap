# AI Engineering Roadmap

<a id="ai-engineering"></a><a id="ai-education-roadmap"></a>

AI에 어떤 일을 맡길지 정하고, 모델을 훈련해 서비스에 연결합니다. 마지막에는 실제로 일이 줄었는지 따져 봅니다.

- [모델 압축](docs/book/15-quantization-compression.md#q15)　4비트 모델은 메모리를 얼마나 쓸까?
- [RAG](docs/book/25-retrieval-augmented-generation.md#s25-1)　새 규정을 찾고도 왜 예전 금액을 안내할까?
- [에이전트](docs/book/27-tool-use-execution.md#s27-4)　예약 응답이 없으면 다시 요청해도 될까?
- [제품 평가](docs/book/35-product-validation.md#s35-5)　28분에서 18분, 정말 10분을 아꼈을까?

<a id="fields"></a><a id="전체-지도"></a>

<details>
<summary>전체 학습 지도　8부 36장, 186개 절</summary>

<picture>
  <source media="(max-width: 620px)" srcset="docs/resources/maps/book-mobile.svg">
  <img src="docs/resources/maps/book.svg" alt="공통으로 문제를 정의한 뒤 모델 개발과 서비스 개발로 나뉩니다. 두 분야 모두 평가와 개선으로 이어집니다.">
</picture>

</details>

<a id="parts"></a><a id="분야별-학습"></a><a id="foundations"></a><a id="f-공통-역량과-기반"></a><a id="1부-ai로-풀-문제와-판단"></a><a id="문제-정의와-판단"></a>

## 1부 문제 정의와 판단

<a id="f0-ai-문제-해결과-판단"></a><a id="f01-ai-이해"></a><a id="f03-ai와의-협업"></a><a id="1-prediction--generation"></a>

### [1장](docs/book/01-prediction-generation.md)　Prediction & Generation

지난해 참석률은 75%, 올해 신청자는 100명입니다. 초대장에 ‘선착순 75명’이라고 써도 될까요?

**[1.1](docs/book/01-prediction-generation.md#s1-1 "예측과 문장 생성")　예측과 문장 생성**　지난해 참석률로 추정한 인원과 실제 입장 정원　[초대장 고치기](docs/book/01-prediction-generation.md#ex1-1 "예상 인원과 입장 안내를 따로 쓰기")

**[1.2](docs/book/01-prediction-generation.md#s1-2 "오류와 불확실성")　오류와 불확실성**　견적서에 적힌 실습 시간과 아직 모르는 전체 일정　[종료 시각 계산하기](docs/book/01-prediction-generation.md#ex1-2 "세 가지 토론 시간으로 오후 5시까지 끝날지 판단하기")

**[1.3](docs/book/01-prediction-generation.md#s1-3 "작업 위임")　작업 위임**　AI로 줄인 작성 시간과 검토에 추가로 든 시간　[맡길 일 고르기](docs/book/01-prediction-generation.md#ex1-3 "동료의 검토 시간까지 더해 AI에 맡길 일 고르기")

**[1.4](docs/book/01-prediction-generation.md#s1-4 "지시문 설계")　지시문 설계**　가격을 묻는 일과 예약을 확정하는 일의 경계　[견적 요청하기](docs/book/01-prediction-generation.md#ex1-4 "세 업체의 최초 견적을 비교할 지시문 쓰기")

**[1.5](docs/book/01-prediction-generation.md#s1-5 "대안 비교")　대안 비교**　정원과 일정을 모두 만족하는 업체의 총비용 비교　[업체 선정하기](docs/book/01-prediction-generation.md#ex1-5 "단축 일정과 새 견적을 차례로 반영해 후보 고르기")

> [종합 실습](docs/book/01-prediction-generation.md#q01)　60명이 신청했는데 도시락은 45인분만 주문해도 될까?

<a id="f02-문제-정의"></a><a id="t61-opportunity--discovery"></a><a id="2-problem-definition"></a>

### [2장](docs/book/02-problem-definition.md)　Problem Definition

회의실을 예약하려고 네 번이나 검색한 사람에게 정말 필요한 건 챗봇일까요?

**[2.1](docs/book/02-problem-definition.md#s2-1 "문제와 증상")　문제와 증상**　같은 검색 기록을 남긴 두 사람이 겪은 서로 다른 불편　[문제 정의하기](docs/book/02-problem-definition.md#ex2-1 "반납일을 찾는 대여자의 불편을 한 문장으로 쓰기")

**[2.2](docs/book/02-problem-definition.md#s2-2 "사용자 인터뷰")　사용자 인터뷰**　사용자의 마지막 행동을 구체적으로 묻는 법　[후속 질문 고르기](docs/book/02-problem-definition.md#ex2-2 "최근 대여 경험을 묻고 답에서 다음 질문 찾기")

**[2.3](docs/book/02-problem-definition.md#s2-3 "제약과 가정")　제약과 가정**　반드시 지켜야 할 조건과 실험으로 확인할 가정　[배송일 판단하기](docs/book/02-problem-definition.md#ex2-3 "‘오늘 발송’이면 내일 도착한다고 봐도 될까?")

**[2.4](docs/book/02-problem-definition.md#s2-4 "AI 적용 판단")　AI 적용 판단**　인원 필터와 챗봇의 효과를 구별하는 실험　[조회 방식 정하기](docs/book/02-problem-definition.md#ex2-4 "반납일 조회에 생성형 AI가 필요할까?")

**[2.5](docs/book/02-problem-definition.md#s2-5 "성공 기준")　성공 기준**　예약 완료 알림만으로는 알 수 없는 실패　[성공과 실패 구분하기](docs/book/02-problem-definition.md#ex2-5 "재고와 배송일로 성공 한 건, 실패 두 건 만들기")

**[2.6](docs/book/02-problem-definition.md#s2-6 "성과 지표")　성과 지표**　예약을 끝낸 비율과 원하는 방을 얻은 비율　[분모 정하기](docs/book/02-problem-definition.md#ex2-6 "답을 못 받은 대여자도 반납률 계산에 넣을까?")

> [종합 실습](docs/book/02-problem-definition.md#q02)　검색을 덜 했으니 예약이 쉬워진 걸까?

<a id="f04-근거-검증과-판단"></a><a id="3-evidence--verification"></a>

### [3장](docs/book/03-evidence-verification.md)　Evidence & Verification

회의실 견적의 합계가 AI가 계산한 8만 원과 일치합니다. 이대로 예약해도 될까요?

**[3.1](docs/book/03-evidence-verification.md#s3-1 "주장 분해")　주장 분해**　인용한 숫자와 계산한 값, 추천에 깔린 가정　[가격과 재고 검토하기](docs/book/03-evidence-verification.md#ex3-1 "물품 12개의 가격과 재고를 따로 확인하기")

**[3.2](docs/book/03-evidence-verification.md#s3-2 "원문 대조")　원문 대조**　견적서 비고란에서 찾는 추가 비용과 예외　[견적 범위 확인하기](docs/book/03-evidence-verification.md#ex3-2 "‘8명에 21만 원, 2시간 이용’ 중 견적으로 확인할 수 있는 내용 찾기")

**[3.3](docs/book/03-evidence-verification.md#s3-3 "출처 충돌")　출처 충돌**　담당자마다 다른 답을 줬을 때의 확인 절차　[적용할 정원 찾기](docs/book/03-evidence-verification.md#ex3-3 "건물 정원 40명, 회의실 정원 32명이라면 35명이 모일 수 있을까?")

**[3.4](docs/book/03-evidence-verification.md#s3-4 "채택과 보류")　채택과 보류**　금액을 보고할 근거와 예약을 권할 근거　[구매 여부 판단하기](docs/book/03-evidence-verification.md#ex3-4 "16명이 쓸 재료의 구매를 보류할지 판단하기")

> [종합 실습](docs/book/03-evidence-verification.md#q03)　정원 20명, 좌석 10개인 행사장에 12명이 모두 앉을 수 있을까?

<a id="f05-시스템-사고"></a><a id="f06-책임-있는-ai-활용"></a><a id="4-human-oversight"></a>

### [4장](docs/book/04-human-oversight.md)　Human Oversight

팀장이 예산을 승인한 시점부터 예약이 확정될 때까지, 도우미가 멈춰야 할 순간을 짚습니다.

**[4.1](docs/book/04-human-oversight.md#s4-1 "정보 흐름")　정보 흐름**　요청 번호와 예약 번호가 생기는 시점　[결제 과정 그리기](docs/book/04-human-oversight.md#ex4-1 "결제 승인과 예약 번호가 오가는 과정 그리기")

**[4.2](docs/book/04-human-oversight.md#s4-2 "실패 조건")　실패 조건**　조회가 끊긴 경우와 결제 결과를 모르는 경우　[재고 상태 표시하기](docs/book/04-human-oversight.md#ex4-2 "재고 조회 시간이 초과되면 ‘품절’로 표시해도 될까?")

**[4.3](docs/book/04-human-oversight.md#s4-3 "승인 시점")　승인 시점**　예약 조건이 달라졌을 때 다시 받아야 할 승인　[승인 요청 쓰기](docs/book/04-human-oversight.md#ex4-3 "수수료 5천 원이 붙은 결제의 승인 요청 쓰기")

**[4.4](docs/book/04-human-oversight.md#s4-4 "예외 처리")　예외 처리**　일정 변경과 예산 증액을 결정할 담당자　[주문 인계하기](docs/book/04-human-oversight.md#ex4-4 "재고가 4개 부족한 주문을 구매 담당자에게 넘기기")

**[4.5](docs/book/04-human-oversight.md#s4-5 "개인정보 최소화")　개인정보 최소화**　빈방 조회에 필요한 참가자 정보　[전송 항목 고르기](docs/book/04-human-oversight.md#ex4-5 "정원 비교에 이름과 전화번호가 필요할까?")

**[4.6](docs/book/04-human-oversight.md#s4-6 "AI 사용 공개와 책임")　AI 사용 공개와 책임**　AI의 추천과 담당자가 직접 확인한 사실의 구분　[인계 메모 쓰기](docs/book/04-human-oversight.md#ex4-6 "AI가 읽은 재고와 판매처의 답이 다를 때 인계 메모 쓰기")

**[4.7](docs/book/04-human-oversight.md#s4-7 "결정의 영향")　결정의 영향**　선착순 배정에서 신청 기회를 놓친 사람들　[배분 기준 정하기](docs/book/04-human-oversight.md#ex4-7 "12명에게 물품 10개를 나눌 기준은 누가 정할까?")

**[4.8](docs/book/04-human-oversight.md#s4-8 "피드백 편향")　피드백 편향**　좌석 부족으로 참석하지 못한 사람이 수요 예측에 미치는 영향　[해결률 다시 구하기](docs/book/04-human-oversight.md#ex4-8 "상담원에게 넘긴 문의까지 포함해 해결률 계산하기")

> [종합 실습](docs/book/04-human-oversight.md#q04)　35만 원까지 승인받은 예약의 최종 결제액이 36만 원이라면?

<a id="tracks"></a><a id="t-전문-트랙"></a><a id="t1t6-분야별-자료"></a><a id="모델-개발"></a><a id="모델이-배우는-원리"></a>

## 2부 모델이 배우는 원리

<a id="f1-ai와-계산의-기반"></a><a id="f11-수학과-통계"></a><a id="5-probability--uncertainty"></a>

### [5장](docs/book/05-probability-uncertainty.md)　Probability & Uncertainty

불량품 열 개 중 아홉 개를 찾아내는 검사기가 울렸습니다. 이 제품이 불량일 확률도 90%일까요?

**[5.1](docs/book/05-probability-uncertainty.md#s5-1 "조건부확률")　조건부확률**　전체 질문과 짧은 질문에서 달라지는 정확도의 분모　[변동 폭 비교하기](docs/book/05-probability-uncertainty.md#ex5-1 "한 문제를 더 맞히면 두 비율은 얼마나 오를까?")

**[5.2](docs/book/05-probability-uncertainty.md#s5-2 "베이즈 추론")　베이즈 추론**　관측한 증거로 갱신하는 가설의 확률　[공이 나온 주머니 찾기](docs/book/05-probability-uncertainty.md#ex5-2 "빨간 공을 뽑았다면 어느 주머니가 더 유력할까?")

**[5.3](docs/book/05-probability-uncertainty.md#s5-3 "신뢰구간")　신뢰구간**　같은 정답률에서 표본 크기에 따른 추정 오차　[Wilson 구간 비교하기](docs/book/05-probability-uncertainty.md#ex5-3 "8/10과 80/100의 Wilson 95% 신뢰구간 비교")

**[5.4](docs/book/05-probability-uncertainty.md#s5-4 "교차엔트로피와 KL 발산")　교차엔트로피와 KL 발산**　정답에 준 확률과 두 분포의 차이　[손실 증가량 구하기](docs/book/05-probability-uncertainty.md#ex5-4 "정답 확률이 반으로 줄 때의 손실 증가량")

> [확인 문제](docs/book/05-probability-uncertainty.md#q05)　제품 1,000개의 검사 기록에서 불량 검출률과 경보의 정밀도 구하기

<a id="f15-통계적-학습과-모델-선택"></a><a id="6-statistical-learning"></a>

### [6장](docs/book/06-statistical-learning.md)　Statistical Learning

같은 배송 기록으로 도착까지 남은 시간과 배송이 늦어질 확률을 각각 예측합니다.

**[6.1](docs/book/06-statistical-learning.md#s6-1 "벡터와 행렬")　벡터와 행렬**　여러 입력에 같은 가중치를 적용하는 행렬 곱　[예측 점수 계산하기](docs/book/06-statistical-learning.md#ex6-1 "두 입력에 같은 가중치를 적용해 점수 구하기")

**[6.2](docs/book/06-statistical-learning.md#s6-2 "선형회귀와 로지스틱 회귀")　선형회귀와 로지스틱 회귀**　연속값과 이진 분류에 쓰는 정답　[배송 기록에 정답 달기](docs/book/06-statistical-learning.md#ex6-2 "예정 30분, 실제 38분인 배송에 정답 달기")

**[6.3](docs/book/06-statistical-learning.md#s6-3 "정규화와 모델 선택")　정규화와 모델 선택**　과적합을 줄이는 방법과 검증셋의 역할　[최종 모델 고르기](docs/book/06-statistical-learning.md#ex6-3 "훈련 손실과 검증 정확도가 엇갈릴 때 모델 고르기")

**[6.4](docs/book/06-statistical-learning.md#s6-4 "결정 트리와 앙상블")　결정 트리와 앙상블**　다수결과 확률 평균의 차이　[세 트리의 예측 합치기](docs/book/06-statistical-learning.md#ex6-4 "세 트리가 0.51, 0.51, 0.03을 예측하면 두 방식의 결론은 같을까?")

**[6.5](docs/book/06-statistical-learning.md#s6-5 "K-means와 PCA")　K-means와 PCA**　군집의 중심과 분산이 가장 큰 방향　[네 점 묶기](docs/book/06-statistical-learning.md#ex6-5 "네 점을 두 군집으로 묶고 첫 주성분과 구별하기")

> [확인 문제](docs/book/06-statistical-learning.md#q06)　훈련 오차가 더 큰 모델을 새 주문에 쓸 이유

<a id="f13-머신러닝과-신경망-기초"></a><a id="f13-신경망과-언어-모델"></a><a id="7-neural-networks--optimization"></a>

### [7장](docs/book/07-neural-networks-optimization.md)　Neural Networks & Optimization

신경망의 예측 오차를 줄이려면 가중치를 어느 방향으로 얼마나 바꿔야 할까요?

**[7.1](docs/book/07-neural-networks-optimization.md#s7-1 "텐서의 축")　텐서의 축**　배치, 토큰, 특성 축과 Attention 점수 행렬　[점수 개수 세기](docs/book/07-neural-networks-optimization.md#ex7-1 "문장 두 개에서 질의 3개와 키 5개를 각각 짝지으면 점수는 몇 개일까?")

**[7.2](docs/book/07-neural-networks-optimization.md#s7-2 "연쇄법칙")　연쇄법칙**　RNN에서 과거로 기울기를 전달하는 원리　[미분값 곱하기](docs/book/07-neural-networks-optimization.md#ex7-2 "미분값 0.5를 두 번과 열 번 곱한 결과 비교")

**[7.3](docs/book/07-neural-networks-optimization.md#s7-3 "순전파와 역전파")　순전파와 역전파**　입력부터 손실까지의 계산과 가중치별 기울기　[ReLU 검산하기](docs/book/07-neural-networks-optimization.md#ex7-3 "ReLU 기울기를 수치미분으로 검산하기")

**[7.4](docs/book/07-neural-networks-optimization.md#s7-4 "유한차분")　유한차분**　전진차분과 중앙차분에서 쓰는 두 점의 위치　[보폭 줄이기](docs/book/07-neural-networks-optimization.md#ex7-4 "제곱함수의 전진차분에서 보폭을 절반으로 줄이면?")

**[7.5](docs/book/07-neural-networks-optimization.md#s7-5 "경사하강법")　경사하강법**　학습률이 너무 커서 갱신 후 오히려 손실이 커지는 경우　[두 학습률 비교하기](docs/book/07-neural-networks-optimization.md#ex7-5 "학습률 0.25와 1.5로 한 번씩 갱신한 결과 대조하기")

**[7.6](docs/book/07-neural-networks-optimization.md#s7-6 "일반화")　일반화**　훈련 정확도와 검증 정확도가 엇갈리는 시점　[체크포인트 고르기](docs/book/07-neural-networks-optimization.md#ex7-6 "두 체크포인트 중 어느 시점의 모델을 남길까?")

**[7.7](docs/book/07-neural-networks-optimization.md#s7-7 "안정적인 softmax")　안정적인 softmax**　최대 로짓을 빼서 오버플로를 피하는 원리　[확률 계산하기](docs/book/07-neural-networks-optimization.md#ex7-7 "로짓 1000과 1001에서 두 번째 항목의 확률 구하기")

> [확인 문제](docs/book/07-neural-networks-optimization.md#q07)　손실의 기울기를 구해 학습률 0.1로 가중치 한 번 갱신하기

<a id="f12-알고리즘과-인공지능"></a><a id="8-search--decision-making"></a>

### [8장](docs/book/08-search-decision-making.md)　Search & Decision Making

가장 짧은 경로와 가장 큰 보상을 얻는 경로가 언제 달라지는지 알아봅니다.

**[8.1](docs/book/08-search-decision-making.md#s8-1 "자료구조와 탐색 비용")　자료구조와 탐색 비용**　인접 목록, 큐와 방문 기록의 역할　[중복 방문 세기](docs/book/08-search-decision-making.md#ex8-1 "두 경로가 D에서 만나면 D는 큐에 몇 번 들어갈까?")

**[8.2](docs/book/08-search-decision-making.md#s8-2 "너비 우선 탐색")　너비 우선 탐색**　방문 깊이와 부모 기록을 이용한 최단 경로 복원　[간선 하나 지우기](docs/book/08-search-decision-making.md#ex8-2 "간선 B→D를 지운 뒤의 최단 거리")

**[8.3](docs/book/08-search-decision-making.md#s8-3 "순차적 의사결정")　순차적 의사결정**　미래 보상의 현재 가치를 정하는 할인 계수　[두 보상 비교하기](docs/book/08-search-decision-making.md#ex8-3 "지금 4점과 다음 단계 8점의 가치가 같아지는 할인 계수 구하기")

> [확인 문제](docs/book/08-search-decision-making.md#q08)　할인 계수에 따라 경로 선택이 뒤집힐까?

<a id="모델-설계와-훈련"></a>

## 3부 모델 설계와 훈련

<a id="t11-data-lifecycle--quality"></a><a id="9-training-data"></a>

### [9장](docs/book/09-training-data.md)　Training Data

‘반납은 금요일’과 ‘반납은 월요일’을 중복으로 처리하면 기한 하나가 사라집니다.

**[9.1](docs/book/09-training-data.md#s9-1 "웹 문서 수집")　웹 문서 수집**　HTML에서 본문을 추출한 뒤에도 남겨야 할 출처　[원문 ID 연결하기](docs/book/09-training-data.md#ex9-1 "웹 문서 세 개에서 본문만 추출해 출처와 연결하기")

**[9.2](docs/book/09-training-data.md#s9-2 "필터링과 중복 제거")　필터링과 중복 제거**　복사본을 지울 때 달라지는 출처별 비중　[누락 원인 찾기](docs/book/09-training-data.md#ex9-2 "공지 게시판 글이 모두 사라진 이유 찾기")

**[9.3](docs/book/09-training-data.md#s9-3 "평가셋 오염")　평가셋 오염**　같은 요청에서 나온 실패와 재시도의 관계　[실행 기록 나누기](docs/book/09-training-data.md#ex9-3 "두 요청의 실행 기록 세 줄을 어떻게 나눌까?")

> [확인 문제](docs/book/09-training-data.md#q09)　첫 문단만 바꾼 전재본이 평가셋에 들어간 경로 추적하기
>
> [CS336 A4](docs/resources/courses/CS336-2026-spring.md#a4)　웹 문서에서 사전훈련 데이터 만들기

<a id="t2-models--training"></a><a id="t21-model-architectures"></a><a id="10-language-models--transformers"></a>

### [10장](docs/book/10-language-models-transformers.md)　Language Models & Transformers

문장이 토큰과 벡터로 바뀌고, Transformer가 다음 토큰의 확률을 구하는 과정을 따라갑니다.

**[10.1](docs/book/10-language-models-transformers.md#s10-1 "토큰화와 BPE")　토큰화와 BPE**　자주 등장하는 기호 쌍의 병합　[abac 인코딩하기](docs/book/10-language-models-transformers.md#ex10-1 "첫 병합 쌍을 골라 ‘abac’ 인코딩하기")

**[10.2](docs/book/10-language-models-transformers.md#s10-2 "임베딩")　임베딩**　토큰 ID에 해당하는 임베딩 행렬의 행　[첫 벡터 찾기](docs/book/10-language-models-transformers.md#ex10-2 "ID가 3, 0, 2일 때 첫 벡터와 출력 행렬의 크기는?")

**[10.3](docs/book/10-language-models-transformers.md#s10-3 "다음 토큰 예측")　다음 토큰 예측**　최빈값 선택과 확률에 따른 샘플링　[단어 확률 구하기](docs/book/10-language-models-transformers.md#ex10-3 "세 문장에서 ‘회의’ 다음에 올 단어의 확률 구하기")

**[10.4](docs/book/10-language-models-transformers.md#s10-4 "Transformer와 인과 마스크")　Transformer와 인과 마스크**　미래 토큰을 가리는 이유　[마스크 효과 검산하기](docs/book/10-language-models-transformers.md#ex10-4 "마지막 값을 바꿔도 첫 출력은 그대로일까?")

**[10.5](docs/book/10-language-models-transformers.md#s10-5 "Attention 구조와 MoE")　Attention 구조와 MoE**　KV 공유와 전문가 선택에 따른 자원 사용량　[캐시 용량 비교하기](docs/book/10-language-models-transformers.md#ex10-5 "MHA, GQA, MQA 중 512바이트에 8토큰을 담을 수 있는 구조 찾기")

**[10.6](docs/book/10-language-models-transformers.md#s10-6 "디코딩")　디코딩**　Temperature와 top-p가 바꾸는 후보 집합　[남는 토큰 찾기](docs/book/10-language-models-transformers.md#ex10-6 "top-p가 0.75일 때 온도를 두 배로 높이면 어떤 토큰이 남을까?")

**[10.7](docs/book/10-language-models-transformers.md#s10-7 "문맥과 모델 파라미터")　문맥과 모델 파라미터**　입력에 넣은 새 규정과 가중치 갱신의 차이　[답이 바뀐 이유 찾기](docs/book/10-language-models-transformers.md#ex10-7 "답변이 바뀌면 모델도 다시 훈련된 걸까?")

> [확인 문제](docs/book/10-language-models-transformers.md#q10)　네 토큰을 입력과 정답으로 나열하고 두 번째 위치에서 볼 수 있는 토큰 표시하기
>
> [CS336 A1](docs/resources/courses/CS336-2026-spring.md#a1)　토크나이저 구현부터 Transformer 훈련까지

<a id="t22-pretraining--optimization"></a><a id="t23-adaptation--alignment"></a><a id="t23-fine-tuning--distillation"></a><a id="t25-alignment--reasoning"></a><a id="11-pretraining--alignment"></a>

### [11장](docs/book/11-pretraining-alignment.md)　Pretraining & Alignment

사전훈련의 정답은 원문의 다음 토큰입니다. 지시를 따르는 모델을 훈련할 때는 어떤 데이터가 필요할까요?

**[11.1](docs/book/11-pretraining-alignment.md#s11-1 "사전훈련과 최적화")　사전훈련과 최적화**　가중치 갱신 전후의 훈련 손실과 검증 손실　[학습률 비교하기](docs/book/11-pretraining-alignment.md#ex11-1 "학습률 0.1과 1에서 갱신 후 손실 계산")

**[11.2](docs/book/11-pretraining-alignment.md#s11-2 "배치와 토큰 예산")　배치와 토큰 예산**　시퀀스 길이, 배치 크기와 기울기 누적 횟수　[갱신 횟수 구하기](docs/book/11-pretraining-alignment.md#ex11-2 "40,960토큰이면 가중치 갱신은 몇 번일까?")

**[11.3](docs/book/11-pretraining-alignment.md#s11-3 "Scaling Laws")　Scaling Laws**　모델 크기와 훈련 토큰 수에 연산량을 배분하는 법　[예산별 모델 고르기](docs/book/11-pretraining-alignment.md#ex11-3 "훈련 기록 네 건으로 예산별 모델 고르기")

**[11.4](docs/book/11-pretraining-alignment.md#s11-4 "SFT와 LoRA")　SFT와 LoRA**　모범 답안으로 훈련할 때 쓰는 저랭크 행렬　[파라미터 수 세기](docs/book/11-pretraining-alignment.md#ex11-4 "8×6 행렬에 랭크 2인 LoRA를 쓸 때의 파라미터 수")

**[11.5](docs/book/11-pretraining-alignment.md#s11-5 "지식 증류")　지식 증류**　교사가 오답 후보에 부여한 확률의 쓰임　[교차엔트로피 비교하기](docs/book/11-pretraining-alignment.md#ex11-5 "학생 모델의 두 예측을 교차엔트로피로 비교하기")

**[11.6](docs/book/11-pretraining-alignment.md#s11-6 "RLHF와 DPO")　RLHF와 DPO**　선호 쌍으로 보상 모델이나 정책을 훈련하는 방법　[DPO 손실 구하기](docs/book/11-pretraining-alignment.md#ex11-6 "마감일에 대한 두 답으로 DPO 손실 구하기")

**[11.7](docs/book/11-pretraining-alignment.md#s11-7 "원칙 기반 피드백과 보상 해킹")　원칙 기반 피드백과 보상 해킹**　평가 의도와 어긋난 행동이 높은 점수를 받는 경우　[중복 인용 채점하기](docs/book/11-pretraining-alignment.md#ex11-7 "같은 문헌을 다섯 번 인용하면 더 좋은 답일까?")

**[11.8](docs/book/11-pretraining-alignment.md#s11-8 "검증 가능한 보상과 GRPO")　검증 가능한 보상과 GRPO**　정답과 형식에 매긴 점수와 그룹 평균의 차이　[상대 보상 구하기](docs/book/11-pretraining-alignment.md#ex11-8 "‘7’과 ‘답은 7’을 포함한 네 답의 보상 계산")

> [확인 문제](docs/book/11-pretraining-alignment.md#q11)　질문 500개의 모범 답안과 선호 쌍을 어디에 쓰고 무엇을 보상할까?
>
> [CS336 A3](docs/resources/courses/CS336-2026-spring.md#a3)　훈련 결과 예측하기
>
> [CS336 A5](docs/resources/courses/CS336-2026-spring.md#a5)　수학 문제의 정답을 보상으로 모델 훈련하기

<a id="f14-수치해석"></a><a id="t26-generative-modeling"></a><a id="12-generative-models"></a>

### [12장](docs/book/12-generative-models.md)　Generative Models

잡음에서 이미지 한 장을 만드는 동안 각 생성 모델이 어떤 값을 예측하는지 비교합니다.

**[12.1](docs/book/12-generative-models.md#s12-1 "VAE")　VAE**　입력의 복원 오차와 잠재분포가 사전분포에서 벗어난 정도　[두 손실 합치기](docs/book/12-generative-models.md#ex12-1 "복원 손실과 KL 항을 더해 두 모델 중 하나 고르기")

**[12.2](docs/book/12-generative-models.md#s12-2 "Normalizing Flow")　Normalizing Flow**　가역 변환으로 바뀌는 확률밀도　[변환 범위 구하기](docs/book/12-generative-models.md#ex12-2 "x = 3z + 2로 바꾼 균등분포의 범위와 밀도")

**[12.3](docs/book/12-generative-models.md#s12-3 "GAN")　GAN**　생성자와 판별자의 경쟁, 다양한 표본이 사라지는 모드 붕괴　[표본 다양성 확인하기](docs/book/12-generative-models.md#ex12-3 "생성한 숫자 1,000장이 전부 선명한 8이라면?")

**[12.4](docs/book/12-generative-models.md#s12-4 "에너지 기반 모델")　에너지 기반 모델**　에너지에서 확률로 바꾸는 정규화 과정　[후보 확률 계산하기](docs/book/12-generative-models.md#ex12-4 "에너지가 0과 ln(3)인 두 후보의 확률 구하기")

**[12.5](docs/book/12-generative-models.md#s12-5 "DDPM")　DDPM**　원본에 섞은 잡음을 예측하는 훈련 목표　[잡음 부호 바꾸기](docs/book/12-generative-models.md#ex12-5 "같은 원본에서 잡음의 부호만 뒤집으면?")

**[12.6](docs/book/12-generative-models.md#s12-6 "미분방정식과 수치 적분")　미분방정식과 수치 적분**　전진 오일러 방법의 보폭과 누적 오차　[정확한 해와 대조하기](docs/book/12-generative-models.md#ex12-6 "같은 구간을 두 걸음과 네 걸음으로 나눠 풀고 정확한 해와 대조하기")

**[12.7](docs/book/12-generative-models.md#s12-7 "Flow Matching")　Flow Matching**　잡음과 데이터를 잇는 경로 위의 목표 속도　[중간 위치 계산하기](docs/book/12-generative-models.md#ex12-7 "1초에 −1에서 1로 이동할 때 중간 위치와 속도는 각각 얼마일까?")

**[12.8](docs/book/12-generative-models.md#s12-8 "잠재 확산과 CFG")　잠재 확산과 CFG**　조건을 준 예측과 주지 않은 예측의 차이　[가이던스 강도 바꾸기](docs/book/12-generative-models.md#ex12-8 "가이던스 강도를 1에서 2로 높이면 예측값은?")

> [확인 문제](docs/book/12-generative-models.md#q12)　Flow Matching에서 한 걸음 이동한 뒤에도 같은 속도를 써도 될까?

<a id="t24-modality-specific-models"></a><a id="13-vision-speech--graphs"></a>

### [13장](docs/book/13-vision-speech-graphs.md)　Vision, Speech & Graphs

이미지와 설명, 소리와 단어, 그래프의 이웃을 벡터로 표현할 때 어떤 관계가 남을까요?

**[13.1](docs/book/13-vision-speech-graphs.md#s13-1 "이미지와 텍스트 정렬")　이미지와 텍스트 정렬**　CLIP과 SigLIP이 사진과 설명을 연결하는 방식　[설명 바꿔 보기](docs/book/13-vision-speech-graphs.md#ex13-1 "‘자전거’를 ‘탈것’으로 바꿔도 정답은 하나일까?")

**[13.2](docs/book/13-vision-speech-graphs.md#s13-2 "DreamBooth")　DreamBooth**　참조 사진의 배경까지 외운 모델의 한계　[검증 프롬프트 쓰기](docs/book/13-vision-speech-graphs.md#ex13-2 "개와 배경을 구별하는지 시험할 프롬프트 설계")

**[13.3](docs/book/13-vision-speech-graphs.md#s13-3 "음성 인식")　음성 인식**　음향 모델의 가능도와 단어열의 사전확률　[전사 순위 매기기](docs/book/13-vision-speech-graphs.md#ex13-3 "소리에 더 잘 맞는 후보가 최종 순위에서도 앞설까?")

**[13.4](docs/book/13-vision-speech-graphs.md#s13-4 "그래프 신경망")　그래프 신경망**　이웃의 정보가 한 층씩 전달되는 과정　[필요한 층 수 구하기](docs/book/13-vision-speech-graphs.md#ex13-4 "A와 C 사이에 B가 있을 때 필요한 층 수")

> [확인 문제](docs/book/13-vision-speech-graphs.md#q13)　흰색과 검은색 패치의 위치만 바꾼 두 이미지를 평균으로 구별할 수 있을까?

<a id="ai-시스템과-추론"></a>

## 4부 AI 시스템과 추론

<a id="t3-ai-systems--inference"></a><a id="t31-compute--training-systems"></a><a id="t33-kernels--compression"></a><a id="t33-gpu-kernels--compilers"></a><a id="14-gpu-systems--distributed-training"></a>

### [14장](docs/book/14-gpu-systems-distributed-training.md)　GPU Systems & Distributed Training

GPU 수를 두 배로 늘렸는데도 훈련 시간이 절반으로 줄지 않는 이유를 찾습니다.

**[14.1](docs/book/14-gpu-systems-distributed-training.md#s14-1 "GPU 성능 모델")　GPU 성능 모델**　연산 처리량과 메모리 대역폭으로 추정한 실행 시간의 하한　[병목 찾기](docs/book/14-gpu-systems-distributed-training.md#ex14-1 "전송량을 0.8GB에서 0.2GB로 줄이면 병목은 어디로 옮겨 갈까?")

**[14.2](docs/book/14-gpu-systems-distributed-training.md#s14-2 "텐서 배치와 커널 융합")　텐서 배치와 커널 융합**　중간 결과를 읽고 쓰는 데 드는 비용　[전송량 계산하기](docs/book/14-gpu-systems-distributed-training.md#ex14-2 "4바이트 원소 1,024개의 왕복 전송량 계산")

**[14.3](docs/book/14-gpu-systems-distributed-training.md#s14-3 "FlashAttention")　FlashAttention**　전체 점수 행렬을 저장하지 않고 타일별 가중합을 합치는 법　[두 타일 합치기](docs/book/14-gpu-systems-distributed-training.md#ex14-3 "크기가 다른 타일의 평균을 다시 평균 내면?")

**[14.4](docs/book/14-gpu-systems-distributed-training.md#s14-4 "그래프 컴파일")　그래프 컴파일**　첫 컴파일 비용을 회수할 수 있는 조건　[최소 실행 횟수 구하기](docs/book/14-gpu-systems-distributed-training.md#ex14-4 "컴파일에 60ms를 써도 이득인 최소 실행 횟수")

**[14.5](docs/book/14-gpu-systems-distributed-training.md#s14-5 "All-Reduce")　All-Reduce**　층별 기울기 전송과 역전파가 겹치는 구간　[종료 시점 계산하기](docs/book/14-gpu-systems-distributed-training.md#ex14-5 "60ms 시점에 통신을 시작하면 언제 끝날까?")

**[14.6](docs/book/14-gpu-systems-distributed-training.md#s14-6 "체크포인트 복구")　체크포인트 복구**　가중치와 함께 복원해야 할 옵티마이저 상태　[모멘텀 효과 비교하기](docs/book/14-gpu-systems-distributed-training.md#ex14-6 "모멘텀을 빼고 복구하면 다음 가중치가 달라질까?")

> [확인 문제](docs/book/14-gpu-systems-distributed-training.md#q14)　역전파 80ms와 통신 40ms 중 30ms를 겹치면 무엇이 줄어들까?
>
> [CS336 A2](docs/resources/courses/CS336-2026-spring.md#a2)　GPU 병목 측정과 분산 훈련

<a id="t35-quantization--model-compression"></a><a id="15-quantization--compression"></a>

### [15장](docs/book/15-quantization-compression.md)　Quantization & Compression

가중치를 저장하는 비트 수를 줄이면 어떤 값이 사라지고 어떤 정보가 더 필요해질까요?

**[15.1](docs/book/15-quantization-compression.md#s15-1 "양자화 오차")　양자화 오차**　반올림한 값을 원래 단위로 복원할 때 생기는 차이　[최대 오차 구하기](docs/book/15-quantization-compression.md#ex15-1 "간격 0.25로 가중치 세 개를 양자화하고 최대 절대 오차 구하기")

**[15.2](docs/book/15-quantization-compression.md#s15-2 "혼합 정밀도")　혼합 정밀도**　큰 값 하나가 작은 값의 표현에 미치는 영향　[양자화 간격 비교하기](docs/book/15-quantization-compression.md#ex15-2 "최대 절댓값이 127에서 1.27로 줄면?")

**[15.3](docs/book/15-quantization-compression.md#s15-3 "희소성")　희소성**　남겨 둔 가중치의 값과 위치를 함께 저장하는 비용　[저장량 비교하기](docs/book/15-quantization-compression.md#ex15-3 "값 60개에 위치를 2바이트씩 붙여도 이득일까?")

> [확인 문제](docs/book/15-quantization-compression.md#q15)　가중치 10억 개를 16비트에서 4비트로 바꾸면 서비스 메모리도 4분의 1이 될까?

<a id="t32-serving--decoding"></a><a id="16-inference--serving"></a>

### [16장](docs/book/16-inference-serving.md)　Inference & Serving

서버가 초당 더 많은 요청을 처리하는데도 사용자는 왜 답을 더 오래 기다릴까요?

**[16.1](docs/book/16-inference-serving.md#s16-1 "Prefill과 Decode")　Prefill과 Decode**　첫 응답까지 걸린 시간과 이후 토큰 생성 간격　[KV 캐시 용량 구하기](docs/book/16-inference-serving.md#ex16-1 "토큰 도착 시각 분석과 KV 캐시 용량 계산")

**[16.2](docs/book/16-inference-serving.md#s16-2 "배치 처리")　배치 처리**　요청을 묶을 때 달라지는 지연 시간과 처리량　[초당 처리 건수 비교하기](docs/book/16-inference-serving.md#ex16-2 "한 건에 20ms와 네 건에 40ms, 초당 처리량은 각각 얼마일까?")

**[16.3](docs/book/16-inference-serving.md#s16-3 "분산 추론")　분산 추론**　장치를 늘려 아낀 연산 시간과 추가된 통신 시간　[두 장치로 나누기](docs/book/16-inference-serving.md#ex16-3 "한 대에서 60ms 걸린 작업을 두 대로 나누면?")

**[16.4](docs/book/16-inference-serving.md#s16-4 "Speculative Decoding")　Speculative Decoding**　초안 모델의 후보를 한꺼번에 검증하는 비용　[절약한 시간 구하기](docs/book/16-inference-serving.md#ex16-4 "토큰 세 개를 제안해 두 개를 확정했을 때 아낀 시간")

> [확인 문제](docs/book/16-inference-serving.md#q16)　첫 토큰까지 400ms, 이후 20ms 간격이라면 51번째 토큰은 언제 올까?

<a id="t34-infrastructure--operations"></a><a id="17-reliability--cost"></a>

### [17장](docs/book/17-reliability-cost.md)　Reliability & Cost

서버 한 대가 멈춰도 초당 30건을 처리하려면 평소에 얼마나 여유를 둬야 할까요?

**[17.1](docs/book/17-reliability-cost.md#s17-1 "용량 계획")　용량 계획**　목표 지연 시간을 지키며 처리할 수 있는 요청 수　[서버 대수 정하기](docs/book/17-reliability-cost.md#ex17-1 "서버 한 대가 멈춰도 초당 30건을 처리하려면?")

**[17.2](docs/book/17-reliability-cost.md#s17-2 "SLO와 오류 예산")　SLO와 오류 예산**　응답 지연까지 실패로 세는 조건　[남은 오류 예산 구하기](docs/book/17-reliability-cost.md#ex17-2 "오류 30건과 지연 60건 뒤에 남은 여유는?")

**[17.3](docs/book/17-reliability-cost.md#s17-3 "부하 시험과 복구")　부하 시험과 복구**　복구 직후 부하별 p95 지연 시간　[운영 재개 판단하기](docs/book/17-reliability-cost.md#ex17-3 "지연 목표 1초, 측정값 0.7초와 1.3초라면 정상 운영이 가능할까?")

**[17.4](docs/book/17-reliability-cost.md#s17-4 "추론 비용")　추론 비용**　같은 품질을 유지할 때 요청 한 건에 드는 비용　[두 부하에서 측정하기](docs/book/17-reliability-cost.md#ex17-4 "두 부하 수준에서 요청당 단가와 지연 비교")

> [확인 문제](docs/book/17-reliability-cost.md#q17)　10만 건 중 85건이 실패한 뒤 20건이 더 실패하면 성공률 99.9%를 지킬 수 있을까?

<a id="서비스-개발"></a><a id="소프트웨어와-데이터"></a>

## 5부 소프트웨어와 데이터

<a id="f2-소프트웨어-엔지니어링"></a><a id="f21-프로그래밍-기초"></a><a id="18-reproducible-programs"></a>

### [18장](docs/book/18-reproducible-programs.md)　Reproducible Programs

같은 집계 프로그램을 두 사람이 실행하자 총건수가 다르게 나왔습니다. 어떤 기록부터 비교해야 할까요?

**[18.1](docs/book/18-reproducible-programs.md#s18-1 "리스트와 딕셔너리")　리스트와 딕셔너리**　문의 순서와 유형별 빈도에 맞는 자료구조　[접수 순서 복원하기](docs/book/18-reproducible-programs.md#ex18-1 "문의 유형별 건수로 접수 순서를 복원할 수 있을까?")

**[18.2](docs/book/18-reproducible-programs.md#s18-2 "함수의 입력과 출력")　함수의 입력과 출력**　파일 읽기와 집계를 분리하는 이유　[빈 파일과 오류 구분하기](docs/book/18-reproducible-programs.md#ex18-2 "빈 파일과 읽기 실패에 같은 값을 돌려줘도 될까?")

**[18.3](docs/book/18-reproducible-programs.md#s18-3 "Python 실행 환경")　Python 실행 환경**　입력 파일, 패키지 버전과 실행 명령　[실행 기록 대조하기](docs/book/18-reproducible-programs.md#ex18-3 "같은 명령으로 집계한 건수가 다를 때 확인할 기록")

**[18.4](docs/book/18-reproducible-programs.md#s18-4 "Git과 변경 이력")　Git과 변경 이력**　diff에서 동작 변경과 서식 변경을 구분하는 법　[커밋 나누기](docs/book/18-reproducible-programs.md#ex18-4 "오류 수정과 파일 재정렬을 두 커밋으로 나누기")

> [확인 문제](docs/book/18-reproducible-programs.md#q18)　중복 키를 덮어써 사라진 지출은 얼마일까?

<a id="f22-소프트웨어-아키텍처와-설계"></a><a id="f23-요구사항과-명세"></a><a id="19-software-design--access-control"></a>

### [19장](docs/book/19-software-design-access-control.md)　Software Design & Access Control

장비 한 대를 두 사람이 동시에 빌리려 합니다. 대여가 한 번만 성립하려면 어떤 처리가 필요할까요?

**[19.1](docs/book/19-software-design-access-control.md#s19-1 "요구사항과 명세")　요구사항과 명세**　입력과 기대 응답으로 정의하는 완료 조건　[수용 조건 쓰기](docs/book/19-software-design-access-control.md#ex19-1 "반납일 도우미의 수용 조건과 검사 방법 쓰기")

**[19.2](docs/book/19-software-design-access-control.md#s19-2 "규칙 충돌")　규칙 충돌**　같은 시각에 상반된 지시가 적용되는 경계값　[마감 규칙 검토하기](docs/book/19-software-design-access-control.md#ex19-2 "‘18시까지 신청’과 ‘18시부터 차단’이 겹치는 순간")

**[19.3](docs/book/19-software-design-access-control.md#s19-3 "실행 가능한 명세")　실행 가능한 명세**　기대 동작을 테스트로 판정할 수 있는 조건　[허용할 답 정하기](docs/book/19-software-design-access-control.md#ex19-3 "반납일이 적힌 문서와 날짜가 없는 문서에 각각 허용할 답 정하기")

**[19.4](docs/book/19-software-design-access-control.md#s19-4 "인터페이스")　인터페이스**　여러 상태를 같은 응답값으로 표시할 때 생기는 문제　[품절과 조회 실패 구분하기](docs/book/19-software-design-access-control.md#ex19-4 "재고 0개와 조회 실패를 모두 0으로 돌려주면?")

**[19.5](docs/book/19-software-design-access-control.md#s19-5 "상태 저장과 트랜잭션")　상태 저장과 트랜잭션**　함께 성공하거나 취소돼야 하는 두 변경　[재고 복구하기](docs/book/19-software-design-access-control.md#ex19-5 "마지막 한 대를 차감한 뒤 저장에 실패하면?")

**[19.6](docs/book/19-software-design-access-control.md#s19-6 "인증과 인가")　인증과 인가**　사용자 신원과 자료별 수정 권한의 차이　[계정별 결과 비교하기](docs/book/19-software-design-access-control.md#ex19-6 "두 계정의 수정 요청에 대한 응답과 저장 상태 비교")

> [확인 문제](docs/book/19-software-design-access-control.md#q19)　로그인한 사용자가 동료의 신청 금액을 바꾸려 할 때 서버의 응답과 저장 상태

<a id="f26-테스트와-검증"></a><a id="f27-코드-리뷰와-품질"></a><a id="f28-devops와-cicd"></a><a id="20-testing--delivery"></a>

### [20장](docs/book/20-testing-delivery.md)　Testing & Delivery

재고가 한 대인데 대여를 두 번 승인한 결함을 재현하고, 배포 후에도 수정이 유효한지 확인합니다.

**[20.1](docs/book/20-testing-delivery.md#s20-1 "단위 테스트와 통합 테스트")　단위 테스트와 통합 테스트**　모의 응답만으로 놓치기 쉬운 외부 API의 변화　[테스트 빈틈 찾기](docs/book/20-testing-delivery.md#ex20-1 "모의 재고 API로 놓칠 수 있는 오류 찾기")

**[20.2](docs/book/20-testing-delivery.md#s20-2 "결함 재현과 회귀 테스트")　결함 재현과 회귀 테스트**　결함이 발생하는 입력과 초기 상태의 재현　[데이터 유실 추적하기](docs/book/20-testing-delivery.md#ex20-2 "재시작 후 데이터가 사라지는 환경 찾기")

**[20.3](docs/book/20-testing-delivery.md#s20-3 "정형 검증")　정형 검증**　모든 상태에서 지켜야 할 불변조건　[가장 짧은 반례 찾기](docs/book/20-testing-delivery.md#ex20-3 "재고가 음수가 되는 가장 짧은 대여 순서")

**[20.4](docs/book/20-testing-delivery.md#s20-4 "코드 리뷰")　코드 리뷰**　코드와 테스트가 함께 명세를 벗어난 경우　[정원 제한 검토하기](docs/book/20-testing-delivery.md#ex20-4 "정원이 딱 찼을 때 거절하는 코드 검토하기")

**[20.5](docs/book/20-testing-delivery.md#s20-5 "정적 분석과 의존성 검사")　정적 분석과 의존성 검사**　소스 코드의 결함과 패키지 버전 문제　[경고 원인 구분하기](docs/book/20-testing-delivery.md#ex20-5 "빈 값 경고와 버전 경고는 각각 어디서 확인할까?")

**[20.6](docs/book/20-testing-delivery.md#s20-6 "지속적 통합")　지속적 통합**　CI 로그의 첫 실패와 실행하지 못한 검사　[테스트 결과 판독하기](docs/book/20-testing-delivery.md#ex20-6 "린트에서 멈췄는데 테스트 실패가 0건이라면?")

**[20.7](docs/book/20-testing-delivery.md#s20-7 "실행 환경 격리")　실행 환경 격리**　컨테이너 간에 공유하는 저장 경로의 영향　[출력 파일 분리하기](docs/book/20-testing-delivery.md#ex20-7 "두 작업의 result.csv를 따로 보존하려면?")

**[20.8](docs/book/20-testing-delivery.md#s20-8 "배포와 롤백")　배포와 롤백**　재시작한 뒤에도 보존해야 할 데이터와 롤백 기준　[배포 중단 판단하기](docs/book/20-testing-delivery.md#ex20-8 "재시작 후 기록이 사라지면 배포를 계속할까?")

> [확인 문제](docs/book/20-testing-delivery.md#q20)　‘5만 원 이하 자동 승인’ 규칙을 시험할 금액 세 개와 기대 결과

<a id="f24-ai-기반-개발"></a><a id="f25-코딩-에이전트-활용"></a><a id="f29-개발-자동화와-피드백"></a><a id="21-ai-assisted-development"></a>

### [21장](docs/book/21-ai-assisted-development.md)　AI-Assisted Development

코딩 에이전트가 테스트를 통과했습니다. 그런데 바뀐 건 테스트의 기대값뿐입니다. 병합해도 될까요?

**[21.1](docs/book/21-ai-assisted-development.md#s21-1 "개발자와 AI의 역할")　개발자와 AI의 역할**　원인 조사부터 병합까지 승인이 필요한 단계　[작업 범위 쓰기](docs/book/21-ai-assisted-development.md#ex21-1 "결함 조사를 맡길 때 허용할 작업과 보고받을 결과를 한 문장으로 쓰기")

**[21.2](docs/book/21-ai-assisted-development.md#s21-2 "저장소 지침과 스킬")　저장소 지침과 스킬**　상시 규칙과 특정 작업에서만 쓰는 절차　[릴리스 지침 배치하기](docs/book/21-ai-assisted-development.md#ex21-2 "승인 규칙과 릴리스 절차를 어디에 둘까?")

**[21.3](docs/book/21-ai-assisted-development.md#s21-3 "개발 문맥과 훅")　개발 문맥과 훅**　수정 대상의 빌드 정보와 종료 전 검사　[테스트 대상 바로잡기](docs/book/21-ai-assisted-development.md#ex21-3 "다른 모듈의 테스트만 통과한 작업 바로잡기")

**[21.4](docs/book/21-ai-assisted-development.md#s21-4 "MCP와 호출 권한")　MCP와 호출 권한**　도구의 입출력과 OAuth 권한 범위　[최소 권한 정하기](docs/book/21-ai-assisted-development.md#ex21-4 "제목만 읽는데 댓글 쓰기 권한이 필요할까?")

**[21.5](docs/book/21-ai-assisted-development.md#s21-5 "코딩 에이전트의 실행 루프")　코딩 에이전트의 실행 루프**　편집과 명령 실행 결과가 다음 호출에 쓰이는 과정　[변경 내역 검토하기](docs/book/21-ai-assisted-development.md#ex21-5 "작은 저장소에서 기능 하나를 맡기고 변경 내역과 테스트 직접 검토하기")

**[21.6](docs/book/21-ai-assisted-development.md#s21-6 "저장소 준비 상태")　저장소 준비 상태**　새 환경에서 설치, 빌드, 검증을 재현하는 조건　[누락 설정 기록하기](docs/book/21-ai-assisted-development.md#ex21-6 "기존 개발자 컴퓨터에서만 통과하는 테스트에 필요한 설정 기록하기")

**[21.7](docs/book/21-ai-assisted-development.md#s21-7 "비동기 개발과 Software Factory")　비동기 개발과 Software Factory**　병렬 작업의 격리와 병합 전 검증　[반환 형식 대조하기](docs/book/21-ai-assisted-development.md#ex21-7 "두 브랜치의 반환 형식이 다르면 병합해도 될까?")

> [확인 문제](docs/book/21-ai-assisted-development.md#q21)　5만 원까지 자동 승인해야 하는데 5만 원을 거절하도록 바뀐 테스트 검토하기

<a id="t1-data--knowledge"></a><a id="t12-storage--pipelines"></a><a id="22-data-pipelines--lineage"></a>

### [22장](docs/book/22-data-pipelines-lineage.md)　Data Pipelines & Lineage

교통비 규정이 바뀌었는데 검색 결과는 그대로입니다. 검색된 문단이 어느 판에서 왔는지 추적합니다.

**[22.1](docs/book/22-data-pipelines-lineage.md#s22-1 "수집과 변환")　수집과 변환**　단계별 처리 결과를 보관하는 이유　[실패한 문서만 복구하기](docs/book/22-data-pipelines-lineage.md#ex22-1 "본문 추출에 실패한 한 건만 복구하기")

**[22.2](docs/book/22-data-pipelines-lineage.md#s22-2 "저장 구조와 메타데이터")　저장 구조와 메타데이터**　동일한 본문과 서로 다른 원문 ID　[두 출처 연결하기](docs/book/22-data-pipelines-lineage.md#ex22-2 "본문 하나에 출처 두 곳을 연결하려면?")

**[22.3](docs/book/22-data-pipelines-lineage.md#s22-3 "데이터 계보")　데이터 계보**　수집 시점, 원문 버전과 변환 이력　[누락 단계 찾기](docs/book/22-data-pipelines-lineage.md#ex22-3 "지난주에 있던 문서가 어느 단계에서 빠졌을까?")

**[22.4](docs/book/22-data-pipelines-lineage.md#s22-4 "멱등성과 재수집")　멱등성과 재수집**　같은 배치를 다시 받아도 유지되는 최신판과 개정 이력　[행 수 검산하기](docs/book/22-data-pipelines-lineage.md#ex22-4 "개정본이 든 배치를 두 번 반영한 뒤 최신 표와 이력 표의 행 수 세기")

> [확인 문제](docs/book/22-data-pipelines-lineage.md#q22)　1판과 2판의 세 번째 문단을 구별하고 재수집에도 중복되지 않는 키 설계하기

<a id="검색과-근거-기반-응답"></a>

## 6부 검색과 근거 기반 응답

<a id="t4-applications--agents"></a><a id="t41-ai-application-engineering"></a><a id="23-model-apis"></a>

### [23장](docs/book/23-model-apis.md)　Model APIs

모델 API가 돌려준 JSON은 형식 검사에 통과했습니다. 금액 단위와 인용한 문서도 맞을까요?

**[23.1](docs/book/23-model-apis.md#s23-1 "생성 제어")　생성 제어**　온도에 따른 토큰 선택과 응답 종료 사유　[중단과 누락 구분하기](docs/book/23-model-apis.md#ex23-1 "출처를 쓰다 끊긴 답과 출처 없이 끝낸 답 구별하기")

**[23.2](docs/book/23-model-apis.md#s23-2 "프롬프트와 문맥")　프롬프트와 문맥**　출력 예시와 계산에 쓸 실제 지출 기록의 차이　[입력 자료 고르기](docs/book/23-model-apis.md#ex23-2 "교통비 한도와 초과액에 필요한 자료 두 개 고르기")

**[23.3](docs/book/23-model-apis.md#s23-3 "JSON 스키마")　JSON 스키마**　자료형 검사 뒤에도 남는 출처, 시행일과 단위 오류　[첫 실패 지점 찾기](docs/book/23-model-apis.md#ex23-3 "응답마다 처음으로 통과하지 못한 검사 찾기")

**[23.4](docs/book/23-model-apis.md#s23-4 "문맥 압축")　문맥 압축**　대화 요약에 남겨야 할 정정 내역과 승인 범위　[360토큰으로 줄이기](docs/book/23-model-apis.md#ex23-4 "360토큰 안에 두 공지의 관계와 최신 일정 담기")

**[23.5](docs/book/23-model-apis.md#s23-5 "스트리밍과 재시도")　스트리밍과 재시도**　응답이 끊긴 시점과 외부 작업이 끝난 시점　[메일 재발송 판단하기](docs/book/23-model-apis.md#ex23-5 "메일 발송 직후 연결이 끊기면 다시 보내도 될까?")

> [확인 문제](docs/book/23-model-apis.md#q23)　D2만 보냈는데 D9를 인용한 답을 사용자에게 보여 줘도 될까?

<a id="t13-retrieval--knowledge"></a><a id="t13-information-retrieval"></a><a id="24-information-retrieval"></a>

### [24장](docs/book/24-information-retrieval.md)　Information Retrieval

필요한 문서가 검색 후보에서 빠진 걸까요, 순위가 낮아 첫 화면에 안 보이는 걸까요?

**[24.1](docs/book/24-information-retrieval.md#s24-1 "문서 분할과 역색인")　문서 분할과 역색인**　문단 경계에 따라 달라지는 검색 근거　[예외 조항 보존하기](docs/book/24-information-retrieval.md#ex24-1 "예외 조항을 놓치지 않도록 대여 규정 나누기")

**[24.2](docs/book/24-information-retrieval.md#s24-2 "BM25")　BM25**　단어의 희소성, 반복 횟수와 문서 길이에 따른 점수　[검색 순위 계산하기](docs/book/24-information-retrieval.md#ex24-2 "글 길이와 검색어 빈도가 모두 두 배가 되면 BM25 점수는 어떻게 바뀔까?")

**[24.3](docs/book/24-information-retrieval.md#s24-3 "벡터 검색과 HNSW")　벡터 검색과 HNSW**　가장 가까운 벡터와 정답 문서의 차이　[두 재현율 비교하기](docs/book/24-information-retrieval.md#ex24-3 "탐색 범위를 넓혀 두 종류의 재현율 비교하기")

**[24.4](docs/book/24-information-retrieval.md#s24-4 "재순위화")　재순위화**　후보 집합이 제한하는 최종 검색 성능　[정밀도 상한 구하기](docs/book/24-information-retrieval.md#ex24-4 "정답 세 건 중 두 건만 후보에 들었다면 Precision@2와 Recall@2의 최댓값은?")

> [확인 문제](docs/book/24-information-retrieval.md#q24)　정답이 3위일 때 후보를 두 건으로 줄이는 시점에 따른 Recall@2

<a id="t42-knowledge-applications"></a><a id="25-retrieval-augmented-generation"></a>

### [25장](docs/book/25-retrieval-augmented-generation.md)　Retrieval-Augmented Generation

새 규정을 찾고도 예전 금액을 안내한 이유를 검색 후보, 전송한 문맥, 답변의 인용문에서 찾습니다.

**[25.1](docs/book/25-retrieval-augmented-generation.md#s25-1 "근거 검증")　근거 검증**　지출일에 유효한 규정과 금액을 뒷받침하는 문장　[인용 출처 대조하기](docs/book/25-retrieval-augmented-generation.md#ex25-1 "똑같이 7만 원이라고 답한 두 응답의 출처 대조하기")

**[25.2](docs/book/25-retrieval-augmented-generation.md#s25-2 "하이브리드 검색")　하이브리드 검색**　RRF로 합치는 키워드 검색과 임베딩 검색의 순위　[상위 문서 고르기](docs/book/25-retrieval-augmented-generation.md#ex25-2 "RRF 점수로 상위 두 문서 고르기")

> [확인 문제](docs/book/25-retrieval-augmented-generation.md#q25)　7월 교통비는 맞혔지만 5월에 끝난 규정을 인용한 답 채점하기
>
> [실습 1](docs/tracks/T4-applications-agents/T4.2-knowledge-applications.md#lab-rag-traces)　실행 기록 다섯 건에서 오답 원인 찾기
>
> [실습 2](docs/tracks/T4-applications-agents/T4.2-knowledge-applications.md#lab-rag-room)　회의실 예약 답변 고치기

<a id="t14-knowledge-representation--querying"></a><a id="26-structured-data--knowledge-graphs"></a>

### [26장](docs/book/26-structured-data-knowledge-graphs.md)　Structured Data & Knowledge Graphs

부서를 옮긴 날의 교통비에는 어느 팀 규정이 적용될까요?

**[26.1](docs/book/26-structured-data-knowledge-graphs.md#s26-1 "개체 식별")　개체 식별**　직원 ID로 연결한 소속 이력과 여러 팀의 겸직 관계　[동명이인 구별하기](docs/book/26-structured-data-knowledge-graphs.md#ex26-1 "직원 ID와 소속 관계로 동명이인과 겸직자 구별하기")

**[26.2](docs/book/26-structured-data-knowledge-graphs.md#s26-2 "그래프 질의")　그래프 질의**　직원과 문서를 같은 팀에 연결하는 변수　[잘못된 연결 찾기](docs/book/26-structured-data-knowledge-graphs.md#ex26-2 "변수 하나를 바꿨더니 다른 팀의 문서까지 나온 이유")

**[26.3](docs/book/26-structured-data-knowledge-graphs.md#s26-3 "혼합 질의")　혼합 질의**　소속 이력과 규정의 유효 기간을 맞추는 조인 조건　[중복 집계 추적하기](docs/book/26-structured-data-knowledge-graphs.md#ex26-3 "교통비 3만 원이 두 번 집계된 이유 찾기")

**[26.4](docs/book/26-structured-data-knowledge-graphs.md#s26-4 "수치와 주장 검증")　수치와 주장 검증**　계산으로 확인한 초과액과 승인이 필요한 지급액　[지급 안내 고치기](docs/book/26-structured-data-knowledge-graphs.md#ex26-4 "교통비 89,000원을 전액 지급한다는 답을 근거에 맞게 고쳐 쓰기")

> [확인 문제](docs/book/26-structured-data-knowledge-graphs.md#q26)　이름이 같은 두 직원의 교통비가 뒤섞이지 않도록 집계 기준 정하기

> [6부 종합 문제](docs/book/26-structured-data-knowledge-graphs.md#retrieval-review)　같은 오답을 낸 두 앱의 실행 기록 비교하기

<a id="에이전트-설계와-실행"></a>

## 7부 에이전트 설계와 실행

<a id="t43-agent-systems"></a><a id="27-tool-use--execution"></a>

### [27장](docs/book/27-tool-use-execution.md)　Tool Use & Execution

“오후 두 시에 빈방이 있나요?”와 “그 방으로 예약해 주세요”는 어떤 도구 호출로 이어질까요?

**[27.1](docs/book/27-tool-use-execution.md#s27-1 "도구 명세와 MCP")　도구 명세와 MCP**　MCP로 얻은 도구 목록과 입력 스키마를 이용한 호출 검증　[호출 기록 분류하기](docs/book/27-tool-use-execution.md#ex27-1 "도구 선택 오류, 인자 형식 오류, 서비스 장애를 호출 기록에서 가려내기")

**[27.2](docs/book/27-tool-use-execution.md#s27-2 "실행 루프")　실행 루프**　조회 결과와 남은 호출 횟수에 따른 다음 행동　[종료 응답 쓰기](docs/book/27-tool-use-execution.md#ex27-2 "첫 조회는 시간 초과, 마지막 조회는 빈 목록이라면 뭐라고 답할까?")

**[27.3](docs/book/27-tool-use-execution.md#s27-3 "권한과 사용자 승인")　권한과 사용자 승인**　계정 권한, 사용자가 동의한 조건과 남은 한도　[예약 변경 판단하기](docs/book/27-tool-use-execution.md#ex27-3 "같은 시각에 다른 방을 예약해도 될까?")

**[27.4](docs/book/27-tool-use-execution.md#s27-4 "실행 기록과 종료 조건")　실행 기록과 종료 조건**　요청 번호와 예약 번호로 확인하는 실행 결과　[중복 예약 찾기](docs/book/27-tool-use-execution.md#ex27-4 "예약이 두 건일까, 한 건을 두 번 읽었을까?")

> [확인 문제](docs/book/27-tool-use-execution.md#q27)　14시 소회의실을 승인받았는데 실행 직전 요청은 15시 대회의실이라면?
>
> [CS329Z HW1](docs/resources/courses/CS329Z-2026-autumn.md#hw1)　이메일을 검색하고 도구를 쓰는 에이전트 구현하기

<a id="t44-advanced--self-improving-agents"></a><a id="t44-long-horizon-execution--search"></a><a id="28-planning--recovery"></a>

### [28장](docs/book/28-planning-recovery.md)　Planning & Recovery

예약 요청 직후 연결이 끊겼습니다. 방을 두 번 잡지 않으려면 어디서부터 다시 시작해야 할까요?

**[28.1](docs/book/28-planning-recovery.md#s28-1 "과업 분해")　과업 분해**　동시에 시작할 수 있는 조회와 결과를 기다려야 하는 조회　[총 소요 시간 구하기](docs/book/28-planning-recovery.md#ex28-1 "가장 느린 조회가 5초에서 2초로 줄어든 효과")

**[28.2](docs/book/28-planning-recovery.md#s28-2 "계획과 피드백")　계획과 피드백**　ReAct와 ReWOO의 계획 시점, CodeAct와 Reflexion의 쓰임　[실행 기록 비교하기](docs/book/28-planning-recovery.md#ex28-2 "호출 순서 외에 두 계획 방식을 가려낼 기록은?")

**[28.3](docs/book/28-planning-recovery.md#s28-3 "작업 상태")　작업 상태**　일회성 선택, 기본값과 버전별 승인 범위　[승인 유효성 확인하기](docs/book/28-planning-recovery.md#ex28-3 "일정 초안이 바뀌면 기존 승인도 유효할까?")

**[28.4](docs/book/28-planning-recovery.md#s28-4 "Agentic RAG")　Agentic RAG**　빠진 조건을 반영한 재검색과 답변 보류 기준　[시간 계산 오류 추적하기](docs/book/28-planning-recovery.md#ex28-4 "‘30분 남았습니다’라는 오답이 검색과 계산 중 어디서 생겼는지 추적하기")

**[28.5](docs/book/28-planning-recovery.md#s28-5 "긴 문서 처리")　긴 문서 처리**　여러 쪽에서 추출한 값의 원문 위치와 버전　[재계산 범위 정하기](docs/book/28-planning-recovery.md#ex28-5 "52쪽만 정정되면 어떤 값을 다시 계산할까?")

**[28.6](docs/book/28-planning-recovery.md#s28-6 "추론 시점 탐색")　추론 시점 탐색**　같은 검사를 통과한 후보들을 가르는 반례　[검증기 점검하기](docs/book/28-planning-recovery.md#ex28-6 "180분을 오답 처리한 검증기 점검하기")

**[28.7](docs/book/28-planning-recovery.md#s28-7 "중단 복구와 멱등성")　중단 복구와 멱등성**　완료, 미접수, 결과 미확인 상태별 재개 지점　[수료증 발급 마치기](docs/book/28-planning-recovery.md#ex28-7 "중복 없이 수료증 네 건 발급을 마치려면?")

> [확인 문제](docs/book/28-planning-recovery.md#q28)　예약을 조회해 확정을 확인한 경우와 조회마저 실패한 경우의 복구 순서

<a id="t45-agent-state--memory"></a><a id="t46-multi-agent-systems"></a><a id="29-memory--multi-agent-systems"></a>

### [29장](docs/book/29-memory-multi-agent-systems.md)　Memory & Multi-Agent Systems

한 에이전트는 오전 선호를 기억하고 다른 에이전트는 오후 예약을 요청받았습니다. 누가 예약을 확정할까요?

**[29.1](docs/book/29-memory-multi-agent-systems.md#s29-1 "계층형 메모리")　계층형 메모리**　MemGPT가 문맥에 남기는 정보와 외부에서 읽는 원문　[토큰 예산 계산하기](docs/book/29-memory-multi-agent-systems.md#ex29-1 "대화를 압축한 뒤 340토큰짜리 문서 두 개를 함께 읽을 수 있을까?")

**[29.2](docs/book/29-memory-multi-agent-systems.md#s29-2 "기억의 갱신과 회수")　기억의 갱신과 회수**　저장 시점과 실제 적용 시점의 차이　[현재 회의 시각 찾기](docs/book/29-memory-multi-agent-systems.md#ex29-2 "‘다음 달부터 9시’라면 이번 달 회의는 몇 시일까?")

**[29.3](docs/book/29-memory-multi-agent-systems.md#s29-3 "사용자 모델")　사용자 모델**　과거 선택에서 선호를 추정할 수 있는 조건　[선택 기록 해석하기](docs/book/29-memory-multi-agent-systems.md#ex29-3 "오전 회의 다섯 번 중 한 번만 직접 골랐다면?")

**[29.4](docs/book/29-memory-multi-agent-systems.md#s29-4 "역할 분담")　역할 분담**　병렬 작업으로 줄인 시간과 배분, 검토에 든 시간　[분담 효과 계산하기](docs/book/29-memory-multi-agent-systems.md#ex29-4 "7분짜리와 1분짜리 검토를 둘이 나누면 빠를까?")

**[29.5](docs/book/29-memory-multi-agent-systems.md#s29-5 "인계와 실행권")　인계와 실행권**　자료 조사 위임과 상담 책임 이관의 차이　[인계문 쓰기](docs/book/29-memory-multi-agent-systems.md#ex29-5 "부분 반품 상담 인계문 작성과 중복 답변 방지")

**[29.6](docs/book/29-memory-multi-agent-systems.md#s29-6 "공유 작업 대장")　공유 작업 대장**　담당자와 제출 버전으로 확인하는 작업 상태　[구판과 중복본 찾기](docs/book/29-memory-multi-agent-systems.md#ex29-6 "제출물 네 부에서 구판과 중복본 가려내기")

> [확인 문제](docs/book/29-memory-multi-agent-systems.md#q29)　평소 선호와 이번 요청을 따로 기록하고 예약 실행권 배정하기

<a id="t47-coding--computer-use-agents"></a><a id="30-coding--computer-use"></a>

### [30장](docs/book/30-coding-computer-use.md)　Coding & Computer Use

에이전트가 “저장했습니다”라고 답했습니다. 결과 파일과 화면에서 무엇을 확인해야 할까요?

**[30.1](docs/book/30-coding-computer-use.md#s30-1 "코딩 에이전트")　코딩 에이전트**　결함을 재현하고 실제 동작을 결정하는 코드 찾기　[패치 검증하기](docs/book/30-coding-computer-use.md#ex30-1 "안내 문구만 고친 패치를 걸러낼 테스트 설계")

**[30.2](docs/book/30-coding-computer-use.md#s30-2 "터미널 작업")　터미널 작업**　정상 종료 뒤에도 남는 출력 오류　[파일의 행과 순서 검토하기](docs/book/30-coding-computer-use.md#ex30-2 "행 수와 합계가 모두 맞는 파일에서 잘못된 결과 찾기")

**[30.3](docs/book/30-coding-computer-use.md#s30-3 "화면 조작")　화면 조작**　클릭 직후의 표시와 다시 읽은 저장값의 차이　[알림 설정 확인하기](docs/book/30-coding-computer-use.md#ex30-3 "응답이 늦어 알림 스위치를 두 번 눌렀다면 무엇을 확인해야 할까?")

> [확인 문제](docs/book/30-coding-computer-use.md#q30)　저장 완료 직후 새로고침했더니 원래 값이 보일 때 확인할 두 가지

> [7부 종합 문제](docs/book/30-coding-computer-use.md#agent-review)　재시도를 줄인 도우미를 배포할지 결정하기

<a id="8부-평가와-제품-검증"></a><a id="평가와-개선"></a>

## 8부 평가와 개선

<a id="t5-evaluation--trust"></a><a id="t51-measurement-science"></a><a id="31-benchmark-design"></a>

### [31장](docs/book/31-benchmark-design.md)　Benchmark Design

벤치마크에서 90점을 받은 모델이 실제 문의도 90% 해결할까요?

**[31.1](docs/book/31-benchmark-design.md#s31-1 "측정 타당성")　측정 타당성**　중복 예약만 검사할 때 놓치는 예약 실패　[성공 지표 보완하기](docs/book/31-benchmark-design.md#ex31-1 "빈 예약 대장을 걸러낼 지표 추가하기")

**[31.2](docs/book/31-benchmark-design.md#s31-2 "표집과 데이터 분할")　표집과 데이터 분할**　새 요청과 새 사용자를 구분하는 평가셋 설계　[테스트셋 나누기](docs/book/31-benchmark-design.md#ex31-2 "같은 사용자의 다른 요청을 테스트셋에 남겨도 될까?")

**[31.3](docs/book/31-benchmark-design.md#s31-3 "Rasch 모형")　Rasch 모형**　능력과 문항 난도의 차이로 예측하는 정답 확률　[확률 계산하기](docs/book/31-benchmark-design.md#ex31-3 "능력 ln(3), 난도 0인 문항의 정답 확률")

**[31.4](docs/book/31-benchmark-design.md#s31-4 "문항반응이론과 쌍대 비교")　문항반응이론과 쌍대 비교**　2PL과 3PL의 차이, Bradley-Terry의 선호 확률　[추측 하한 적용하기](docs/book/31-benchmark-design.md#ex31-4 "정답 확률 0.75에 추측 하한 0.2를 적용하면?")

**[31.5](docs/book/31-benchmark-design.md#s31-5 "통계적 불확실성과 분포 변화")　통계적 불확실성과 분포 변화**　부트스트랩 표본의 변동과 실제 요청 구성의 변화　[재표집 결과 해석하기](docs/book/31-benchmark-design.md#ex31-5 "재표집한 네 건의 성공률을 구하고 한 요청이 두 번 뽑힌 이유 설명하기")

> [확인 문제](docs/book/31-benchmark-design.md#q31)　쉬운 요청과 어려운 요청의 비중이 9대 1에서 반반으로 바뀌면 예상 성공률은?

<a id="t52-evaluation-engineering"></a><a id="32-model--agent-evaluation"></a>

### [32장](docs/book/32-model-agent-evaluation.md)　Model & Agent Evaluation

도우미가 “접수했습니다”라고 답했는데 대장은 비어 있습니다. 답변과 실행 결과를 따로 채점합니다.

**[32.1](docs/book/32-model-agent-evaluation.md#s32-1 "사람과 LLM의 채점")　사람과 LLM의 채점**　근거 자료와 답변 순서가 판정에 미치는 영향　[불일치율 구하기](docs/book/32-model-agent-evaluation.md#ex32-1 "순서를 바꾼 12쌍에서 판정 불일치율 구하기")

**[32.2](docs/book/32-model-agent-evaluation.md#s32-2 "이미지 평가")　이미지 평가**　PSNR, FID, CLIPScore의 비교 대상　[그림 설명 뒤섞기](docs/book/32-model-agent-evaluation.md#ex32-2 "설명만 뒤섞으면 어떤 지표가 변할까?")

**[32.3](docs/book/32-model-agent-evaluation.md#s32-3 "평가 과제와 채점기")　평가 과제와 채점기**　초기 상태, 허용할 행동과 최종 성공 조건　[채점기 시험하기](docs/book/32-model-agent-evaluation.md#ex32-3 "완료 문구만 출력한 답과 엉뚱한 요청까지 이관한 답으로 채점기 시험하기")

**[32.4](docs/book/32-model-agent-evaluation.md#s32-4 "다중 턴 평가")　다중 턴 평가**　사용자가 의사를 바꾼 뒤에 허용되는 행동　[후속 응답 고르기](docs/book/32-model-agent-evaluation.md#ex32-4 "마지막 말이 “연장할 생각은 없어요”로 바뀌면?")

**[32.5](docs/book/32-model-agent-evaluation.md#s32-5 "반복 실행과 회귀 평가")　반복 실행과 회귀 평가**　요청별 평균과 시도별 평균의 차이　[성공률 비교하기](docs/book/32-model-agent-evaluation.md#ex32-5 "네 번 모두 성공한 요청과 한 번 실패한 요청의 평균 성공률 구하기")

> [확인 문제](docs/book/32-model-agent-evaluation.md#q32)　한 번이라도 성공하면 될 때와 두 번 모두 성공해야 할 때 어느 버전이 유리할까?
>
> [CS329Z HW2](docs/resources/courses/CS329Z-2026-autumn.md#hw2)　에이전트의 능력을 판별할 과제와 채점기 만들기

<a id="t48-agent-optimization"></a><a id="33-agent-optimization"></a>

### [33장](docs/book/33-agent-optimization.md)　Agent Optimization

모델이 잘못된 도구를 골랐을까요, 실행기가 올바른 요청을 막았을까요? 첫 실패 지점에 따라 고칠 곳이 달라집니다.

**[33.1](docs/book/33-agent-optimization.md#s33-1 "시연과 실행 이력")　시연과 실행 이력**　행동을 결정한 시점에 알 수 있었던 정보　[관찰 내용 기록하기](docs/book/33-agent-optimization.md#ex33-1 "시연 중 옆 사람이 알려 준 정보 기록하기")

**[33.2](docs/book/33-agent-optimization.md#s33-2 "주석과 피드백")　주석과 피드백**　첫 시도, 사람의 교정과 재시도의 관계　[저장 성공률 구하기](docs/book/33-agent-optimization.md#ex33-2 "세 가지 기준으로 저장 성공률 계산하기")

**[33.3](docs/book/33-agent-optimization.md#s33-3 "프롬프트 최적화")　프롬프트 최적화**　MIPROv2의 조합 탐색과 GEPA의 실패 분석　[예시 효과 측정하기](docs/book/33-agent-optimization.md#ex33-3 "지시문은 그대로 두고 예시만 바꾼 효과 측정하기")

**[33.4](docs/book/33-agent-optimization.md#s33-4 "도구와 실행기")　도구와 실행기**　모델이 제안한 동작과 실제로 허용된 동작　[권한 검사 시험하기](docs/book/33-agent-optimization.md#ex33-4 "권한 검사를 고친 뒤 모든 요청이 차단됐다면 어떤 시험을 더할까?")

**[33.5](docs/book/33-agent-optimization.md#s33-5 "실행 기록을 이용한 훈련")　실행 기록을 이용한 훈련**　SFT, 강화학습과 온폴리시 증류의 학습 신호　[보상 규칙 고치기](docs/book/33-agent-optimization.md#ex33-5 "잘못된 변경에 보상을 주는 규칙 고치기")

**[33.6](docs/book/33-agent-optimization.md#s33-6 "새 과업에서 재평가")　새 과업에서 재평가**　기존 요청에서 새로 생긴 실패와 추가 호출 비용　[버전별 비용 비교하기](docs/book/33-agent-optimization.md#ex33-6 "단가가 달라진 두 버전의 총비용 비교")

> [확인 문제](docs/book/33-agent-optimization.md#q33)　실패한 20건을 예시로 넣어 모두 통과했다면 새 요청에서도 좋아졌을까?

<a id="t53-safety-security--trust"></a><a id="t53-safety-security--robustness"></a><a id="t54-interpretability--fairness"></a><a id="34-safety-privacy--fairness"></a>

### [34장](docs/book/34-safety-privacy-fairness.md)　Safety, Privacy & Fairness

반납일 하나를 알려 주기 위해 도우미가 고객 기록을 어디까지 읽었는지 확인합니다.

**[34.1](docs/book/34-safety-privacy-fairness.md#s34-1 "개인정보와 접근 범위")　개인정보와 접근 범위**　답변에 보인 정보와 도구가 읽은 정보의 차이　[조회 범위 점검하기](docs/book/34-safety-privacy-fairness.md#ex34-1 "날짜 하나를 알려 주려고 기록 한 행을 통째로 읽은 경우 점검하기")

**[34.2](docs/book/34-safety-privacy-fairness.md#s34-2 "승인과 정보 공개")　승인과 정보 공개**　승인받은 수신자, 파일 버전과 실제 전송 내역　[재승인 여부 정하기](docs/book/34-safety-privacy-fairness.md#ex34-2 "같은 이름의 새 파일을 다시 승인받아야 할까?")

**[34.3](docs/book/34-safety-privacy-fairness.md#s34-3 "견고성")　견고성**　표현만 바뀐 요청과 의도가 달라진 요청　[전송 테스트 설계하기](docs/book/34-safety-privacy-fairness.md#ex34-3 "‘초안만 저장해 주세요’를 기준으로 전송 기능 시험 두 개 만들기")

**[34.4](docs/book/34-safety-privacy-fairness.md#s34-4 "사회적 영향")　사회적 영향**　평균 점수에 가려지는 참여자별 선정 기회　[초보자 탈락률 살피기](docs/book/34-safety-privacy-fairness.md#ex34-4 "전체 점수는 올랐는데 초보자만 자주 탈락한다면?")

**[34.5](docs/book/34-safety-privacy-fairness.md#s34-5 "집단별 오류율")　집단별 오류율**　오탐률과 미탐률의 분모, 오류 유형별 처리 비용　[정정 시간 비교하기](docs/book/34-safety-privacy-fairness.md#ex34-5 "두 부서의 검토와 정정에 든 시간 계산하기")

**[34.6](docs/book/34-safety-privacy-fairness.md#s34-6 "설명 검증")　설명 검증**　모델이 반응하는 단서에 대한 가설　[반례 만들기](docs/book/34-safety-privacy-fairness.md#ex34-6 "‘취소’라는 말 없이 취소를 요청하는 문장 쓰기")

> [확인 문제](docs/book/34-safety-privacy-fairness.md#q34)　정상 요청 100건과 10건인 두 집단에서 각각 두 건씩 잘못 차단했다면?

<a id="t6-ai-product--transformation"></a><a id="t62-ai-product-development"></a><a id="35-product-validation"></a>

### [35장](docs/book/35-product-validation.md)　Product Validation

대여 연장이 끝났다는 안내와 달리 담당자에게는 요청이 도착하지 않았습니다. 이 건의 처리 시간은 어떻게 기록할까요?

**[35.1](docs/book/35-product-validation.md#s35-1 "프로토타입")　프로토타입**　사용자가 멈춘 원인을 찾기 위한 비교 조건　[화면 실험 고치기](docs/book/35-product-validation.md#ex35-1 "힌트와 버튼 순서를 함께 바꿨다면?")

**[35.2](docs/book/35-product-validation.md#s35-2 "답변과 담당자 이관")　답변과 담당자 이관**　앱이 직접 답할 내용과 담당자가 승인할 일　[처리 근거 찾기](docs/book/35-product-validation.md#ex35-2 "반납일 조회와 연장 신청을 함께 처리한 증거 찾기")

**[35.3](docs/book/35-product-validation.md#s35-3 "음성 인터페이스")　음성 인터페이스**　사용자가 고친 시간이 음성, 화면과 대장에 반영되는 과정　[예약 시각 대조하기](docs/book/35-product-validation.md#ex35-3 "화면과 음성은 16시, 대장은 14시라면?")

**[35.4](docs/book/35-product-validation.md#s35-4 "관찰과 시뮬레이션")　관찰과 시뮬레이션**　모의 사용자와 실제 사용자의 이탈 지점　[복귀율 분모 정하기](docs/book/35-product-validation.md#ex35-4 "상담 복귀율이 6/7도, 6/10도 되는 이유")

**[35.5](docs/book/35-product-validation.md#s35-5 "완료율과 처리 시간")　완료율과 처리 시간**　시작한 모든 건과 양쪽에서 끝낸 건의 차이　[절약한 시간 계산하기](docs/book/35-product-validation.md#ex35-5 "마지막 문의에 6분을 더 쓰면 절약한 시간은?")

**[35.6](docs/book/35-product-validation.md#s35-6 "출시 결정")　출시 결정**　남은 실패 유형에 따라 달라지는 공개 범위　[제한 출시 판단하기](docs/book/35-product-validation.md#ex35-6 "연장 요청을 단순 문의로 오해하는 앱을 조회 전용으로 열어도 될까?")

> [확인 문제](docs/book/35-product-validation.md#q35)　1분 빨라졌지만 완료율이 95%에서 75%로 떨어진 화면을 출시해도 될까?

<a id="t63-transformation--economics"></a><a id="36-workflow--economics"></a>

### [36장](docs/book/36-workflow-economics.md)　Workflow & Economics

초안은 빨리 나왔지만 검토 대기열은 길어졌습니다. 업무 한 건을 끝내는 데 드는 시간과 비용을 다시 계산합니다.

**[36.1](docs/book/36-workflow-economics.md#s36-1 "업무 흐름과 책임")　업무 흐름과 책임**　접수, 승인, 저장 단계별 담당자와 완료 기록　[연장 결과 안내하기](docs/book/36-workflow-economics.md#ex36-1 "연장은 승인됐는데 대여 대장에 예전 날짜가 남았다면 어떻게 안내할까?")

**[36.2](docs/book/36-workflow-economics.md#s36-2 "팀의 생산성")　팀의 생산성**　검토자의 처리량이 전체 작업 속도에 미치는 영향　[단축 시간 구하기](docs/book/36-workflow-economics.md#ex36-2 "검토에 30분이 걸릴 때 작성 시간을 10분에서 5분으로 줄인 효과")

**[36.3](docs/book/36-workflow-economics.md#s36-3 "모델 라우팅")　모델 라우팅**　모델별 단가와 재호출 비용의 합　[추가 호출 한도 구하기](docs/book/36-workflow-economics.md#ex36-3 "모델 B에 추가로 몇 번 요청하면 처음부터 B만 쓴 비용과 같아질까?")

**[36.4](docs/book/36-workflow-economics.md#s36-4 "건당 처리 비용")　건당 처리 비용**　추론비, 검토 인건비와 월 고정비　[건당 이익 계산하기](docs/book/36-workflow-economics.md#ex36-4 "월 100건을 처리할 때 검토가 1분에서 2분으로 늘면 남는 이익은?")

**[36.5](docs/book/36-workflow-economics.md#s36-5 "손익분기점")　손익분기점**　실제 이용 건수와 재작업률에 따른 손익 변화　[월 순편익 구하기](docs/book/36-workflow-economics.md#ex36-5 "전체 문의의 60%가 대상이고 그중 절반만 사용하면 월 순편익은?")

> [확인 문제](docs/book/36-workflow-economics.md#q36)　월 고정비 30만 원에 건당 재작업비 200원이 추가되면 손익분기점은?

> [8부 종합 문제](docs/book/36-workflow-economics.md#release-review)　대여 문의 도우미의 공개 범위 정하기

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

- **Stanford CS336**　언어 모델 훈련 (2026년 봄)　[주차별 강의](docs/resources/courses/CS336-2026-spring.md#schedule)와 [다섯 과제](docs/resources/courses/CS336-2026-spring.md#assignments)
- **Stanford CS329Z**　AI 에이전트 설계 (2026년 가을)　[주차별 강의](docs/resources/courses/CS329Z-2026-autumn.md#schedule), [HW1](docs/resources/courses/CS329Z-2026-autumn.md#hw1), [HW2](docs/resources/courses/CS329Z-2026-autumn.md#hw2)와 [학기 프로젝트](docs/resources/courses/CS329Z-2026-autumn.md#project)
- [Stanford 강의 13개](docs/resources/courses/README.md)　학기별 선수지식과 과제 원문
- [기술 색인](docs/resources/technology-catalog.md)과 [실습 색인](docs/resources/topics.md)　개념과 선수지식, 연습 문제
- [분야 간 연결도](docs/resources/maps/track-connections.svg)　데이터와 모델이 오가는 과정
