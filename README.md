# AI Engineering Roadmap

<a id="ai-engineering"></a><a id="ai-education-roadmap"></a>

언어 모델의 훈련부터 검색과 도구 호출, 에이전트 평가까지 한국어 사례와 공개 강의, 논문, 코드로 공부합니다.

- **모델 개발**　[훈련 데이터와 Transformer](#ai-models--training)에서 시작해 [추론 서버](#ai-systems--inference)의 속도와 비용을 결정하는 요인을 살펴봅니다.
- **소프트웨어 개발**　[코딩 에이전트](#agentic-software-engineering)에 변경을 맡기고 명세와 테스트를 기준으로 코드를 검토합니다.
- **AI 서비스 개발**　[검색과 도구 호출](#ai-applications--agents)을 연결한 뒤 [실행 기록](#ai-evaluation--improvement)에서 오답과 중복 처리의 원인을 찾습니다.

[공통 기초](#ai-foundations)에서는 어떤 문제를 AI에 맡길지 판단하고, [제품과 업무](#ai-product--transformation)에서는 도입 전후의 시간과 비용을 비교합니다.

<a id="fields"></a><a id="전체-지도"></a>

<details>
<summary>전체 학습 지도　7개 분야, 36개 주제</summary>

<picture>
  <source media="(max-width: 620px)" srcset="docs/resources/maps/book-mobile.svg">
  <img src="docs/resources/maps/book.svg" alt="공통 기초에서 모델 개발과 추론, 소프트웨어 개발, AI 앱과 에이전트로 나뉩니다. 세 분야는 평가와 개선, 제품과 업무 적용으로 이어집니다.">
</picture>

</details>

## AI Foundations

워크숍 준비를 예로 들어 AI에 맡길 일과 판단 기준을 정하고, 확률과 모델의 학습 원리를 살펴봅니다.

<a id="parts"></a><a id="분야별-학습"></a><a id="foundations"></a><a id="f-공통-역량과-기반"></a><a id="1부-ai로-풀-문제와-판단"></a><a id="문제-정의와-판단"></a><a id="1부-문제-정의와-판단"></a><a id="f0-ai-문제-해결과-판단"></a><a id="f01-ai-이해"></a><a id="f03-ai와의-협업"></a><a id="1장prediction--generation"></a>

### 1. Prediction & Generation

지난해 참석률은 75%였습니다. 올해 100명이 신청했다면 초대장에 ‘선착순 75명’이라고 써도 될까요?

- **예측**　지난해와 같은 비율로 참석한다면 예상 인원은 75명입니다. 이 추정치로 행사 정원이 정해지지는 않습니다.
- **문장 생성**　언어 모델은 문맥에서 다음 토큰의 확률을 구합니다. ‘선착순’이 자연스럽게 이어져도 실제 조건과 다를 수 있습니다.
- **오류와 불확실성**　견적서의 90분을 60분으로 옮기면 오류입니다. 녹화본 제공 여부가 빠졌다면 확인이 필요합니다.
- **작업 위임**　AI 초안을 검토하고 숫자를 고치는 시간까지 더해 직접 작성할 때와 비교합니다.
- **지시문 설계**　‘정원과 가격을 문의하되 예약은 확정하지 마세요’처럼 필요한 정보와 허용할 행동을 적습니다.

**Resources**

- [Stanford CS229 지도학습 노트, 1~2쪽](https://cs229.stanford.edu/summer2019/cs229-notes1.pdf#page=1)　집값 예측 사례에서 입력과 예측할 값 구분하기
- [Stanford CME295 3강, 12~18쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf#page=12)　언어 모델이 다음 토큰을 예측하는 훈련 과정
- [Hands-On Large Language Models 1장 노트북](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models/blob/main/chapter01/Chapter%201%20-%20Introduction%20to%20Language%20Models.ipynb)　토크나이저와 언어 모델을 불러와 텍스트 생성하기

<a id="f02-문제-정의"></a><a id="t61-opportunity--discovery"></a><a id="2장problem-definition"></a>

### 2. Problem Definition

회의실 예약에 검색이 네 번 필요했다는 기록만으로는 적당한 방을 찾지 못했는지, 여러 후보를 비교했는지 알기 어렵습니다.

- **증상과 원인**　검색 횟수는 관찰한 사실입니다. 수용 인원이 잘 보이지 않았다는 설명은 검증할 가설입니다.
- **사용자 인터뷰**　최근 예약 한 건을 떠올리게 하고 어떤 화면에서 무엇을 보고 이전 단계로 돌아갔는지 묻습니다.
- **제약과 가정**　여덟 명이 앉을 수 있어야 한다는 조건과, 빈자리를 지도에 표시하면 예약이 빨라질 것이라는 가정을 구별합니다.
- **비교 기준**　현재 화면과 인원 필터를 추가한 화면, 챗봇을 넣은 화면에서 같은 방을 찾는 데 걸린 시간을 비교합니다.
- **성공 기준과 지표**　원하는 방과 시간이 대장에 기록돼야 성공입니다. 전체 예약 시도 중 이 조건을 충족한 비율을 구합니다.

**Resources**

- [Stanford CS193V 과제 4, Step Four](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/#step-four-conduct-interviews)와 [Step Five](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/#step-five-define-a-concrete-problem)　인터뷰 기록을 구체적인 문제로 좁히기
- [Google People + AI Guidebook, 4~5쪽](https://pair.withgoogle.com/chapter/People%20%2B%20AI%20Guidebook%20-%20User%20Needs%20%2B%20Defining%20Success.pdf#page=4)　AI를 적용할 때 추가로 얻는 가치 판단하기
- [GOV.UK 서비스 매뉴얼, Calculate completion rate](https://www.gov.uk/service-manual/measuring-success/measuring-completion-rate#calculate-completion-rate)　완료율의 분모와 분자 정하기

<a id="f04-근거-검증과-판단"></a><a id="3장evidence--verification"></a>

### 3. Evidence & Verification

“12명이 앉을 수 있고 설치비를 포함해 20만 원입니다.” 좌석 수, 비용, 포함 항목의 근거는 각각 어디에 있을까요?

- **주장 분해**　참과 거짓을 독립적으로 판정할 수 있는 크기로 문장을 나눕니다. 금액이 맞아도 설치비 포함 여부는 틀릴 수 있습니다.
- **근거 대조**　수용 인원 20명이라는 문구는 좌석 12개를 보장하지 않습니다. 인용한 구절에서 결론이 따라오는지 확인합니다.
- **출처 충돌**　두 견적서의 발행일, 적용 기간, 대상 지점을 비교합니다. 최신 문서라도 다른 지점의 가격일 수 있습니다.
- **인용의 정확성과 범위**　붙인 인용이 주장을 지지하는지, 근거가 필요한 주장에 빠짐없이 인용을 붙였는지 따로 봅니다.
- **판단 보류**　근거가 서로 모순될 때와 근거 자체가 없을 때를 구별해야 추가로 요청할 자료가 분명해집니다.

**Resources**

- [Stanford CS224V, WikiChat 31~33쪽](https://web.stanford.edu/class/cs224v/lectures_2026/l-freetext.pdf#page=31)　대화의 사실성을 검사할 때 필요한 기준
- [FActScore, 그림 1](https://aclanthology.org/2023.emnlp-main.741.pdf#page=1)　긴 답변을 개별 사실로 나누는 예
- [ALCE, 3.3절](https://aclanthology.org/2023.emnlp-main.398.pdf#page=4)　인용이 정확한지, 필요한 인용이 빠졌는지 평가하는 방법
- [FEVER 공개 데이터](https://fever.ai/dataset/fever.html)　주장을 지지하는 근거, 반박하는 근거, 정보가 부족한 사례 비교하기

<a id="f05-시스템-사고"></a><a id="f06-책임-있는-ai-활용"></a><a id="4장human-oversight"></a>

### 4. Human Oversight

팀장은 35만 원을 승인했는데 결제 직전에 수수료가 붙었습니다. 예약 시스템은 언제 다시 승인을 받아야 할까요?

- **정보와 권한**　빈방 조회에는 날짜와 인원이 필요합니다. 결제에만 필요한 카드 정보까지 조회 도구에 전달할 이유는 없습니다.
- **승인 범위**　사람이 확인한 대상, 금액, 시각을 실제 실행할 요청과 대조합니다. 승인 이후 조건이 바뀌면 새 요청으로 취급합니다.
- **예외와 복구**　응답이 끊겨도 결제는 끝났을 수 있습니다. 같은 주문 번호의 처리 상태를 조회해야 중복 결제를 피할 수 있습니다.
- **결정권과 책임**　사용자가 AI의 제안을 알아보고 고치거나 거절할 수 있게 합니다. 잘못된 결정의 취소 권한과 담당자도 정합니다.
- **피드백 편향**　맨 위의 방은 클릭될 기회가 많습니다. 클릭 수로 다음 추천을 훈련하면 노출 순서가 선호로 굳어질 수 있습니다.

**Resources**

- [τ-bench, 17~18쪽 항공 예약 규칙](https://arxiv.org/pdf/2406.12045v1#page=17)　예약을 변경하기 전에 사용자에게 확인할 항목
- [Stanford CS329Z HW1, 문제 13과 14](https://raw.githubusercontent.com/cs329z/assignment1-harness/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf#page=20)　사람의 승인과 도구 실행 제한을 구현하는 과제
- [Google People + AI Guidebook, 오류 복구 15쪽](https://pair.withgoogle.com/chapter/People%20%2B%20AI%20Guidebook%20-%20Errors%20%2B%20Graceful%20Failure.pdf#page=15)　실패한 사용자가 다시 진행할 수 있는 선택지
- [Chaney 외, 그림 1](https://arxiv.org/pdf/1710.11214v2#page=1)　추천과 관찰 데이터가 서로 영향을 주는 과정

<a id="tracks"></a><a id="t-전문-트랙"></a><a id="t1t6-분야별-자료"></a><a id="모델-개발"></a><a id="모델이-배우는-원리"></a><a id="2부-모델이-배우는-원리"></a><a id="f1-ai와-계산의-기반"></a><a id="f11-수학과-통계"></a><a id="5장probability--uncertainty"></a>

### 5. Probability & Uncertainty

불량품의 90%를 찾아내는 검사기가 울렸습니다. 이 제품이 불량일 확률도 90%일까요?

- **조건부확률**　불량품 중 경보가 울린 비율과 경보가 울린 제품 중 불량품의 비율은 분모가 다릅니다.
- **베이즈 규칙**　검사 전 불량률에 검사 결과가 제공하는 정보를 반영해 불량일 확률을 갱신합니다.
- **표본과 신뢰구간**　10건 중 8건과 100건 중 80건은 정확도가 같습니다. 표본이 작을수록 보통 신뢰구간이 넓습니다.
- **확률 보정**　모델이 성공 확률을 80%라고 예측한 사례를 모아 실제 성공 비율이 그에 가까운지 확인합니다.
- **교차엔트로피와 KL 발산**　정답에 낮은 확률을 줄수록 로그 손실은 커집니다. 실제 분포와 예측 분포 사이에서 추가로 드는 평균 로그 손실이 KL 발산입니다.

**Resources**

- [Stanford CS229 확률 노트, 3.4~3.5절](https://cs229.stanford.edu/section/cs229-prob.pdf#page=8)　조건부 분포에서 베이즈 규칙 유도하기
- [Seeing Theory, Bayesian Inference](https://seeing-theory.brown.edu/bayesian-inference/index.html)와 [Frequentist Inference](https://seeing-theory.brown.edu/frequentist-inference/index.html)　사전분포와 표본 크기를 바꿔 보는 시뮬레이션
- [scikit-learn, Calibration Curves](https://scikit-learn.org/stable/auto_examples/calibration/plot_compare_calibration.html)　모델별 예측 확률과 실제 비율을 그래프로 비교하기

<a id="f15-통계적-학습과-모델-선택"></a><a id="6장statistical-learning"></a>

### 6. Statistical Learning

‘몇 분 늦을까’와 ‘30분 넘게 늦을까’는 같은 배송 기록으로 풀 수 있지만 정답의 형태와 오차를 재는 방법이 다릅니다.

- **벡터와 행렬**　주문 한 건을 행에, 거리와 물량을 열에 둡니다. 이 행렬에 가중치 벡터를 곱하면 주문별 점수가 나옵니다.
- **회귀와 분류**　회귀는 지연 시간처럼 연속적인 값을 추정합니다. 분류 모델은 지연 여부를 판단할 점수나 확률을 냅니다.
- **과적합과 정규화**　복잡한 모델은 훈련 자료의 우연한 패턴까지 맞출 수 있습니다. 가중치의 크기에 페널티를 줄 때 검증 오차가 줄어드는지 살핍니다.
- **검증 데이터 분할**　새 주문에 쓸 모델이라면 과거로 훈련하고 미래로 검증합니다. 같은 고객의 기록이 양쪽에 있어도 되는지는 목표에 따라 달라집니다.
- **결정 트리와 앙상블**　트리는 조건을 따라 데이터를 나눕니다. 여러 트리의 예측을 평균 내거나 앞선 모델이 남긴 오차를 다음 트리가 줄일 수 있습니다.
- **군집화와 차원 축소**　군집화는 비슷한 주문을 묶고, PCA는 데이터의 변동을 많이 보존하는 축을 찾습니다.

**Resources**

- [An Introduction to Statistical Learning, Python 자료](https://www.statlearning.com/resources-python)　3~5장 회귀와 검증, 8장 트리, 12장 비지도학습
- [ISLP 5장 노트북](https://github.com/intro-stat-learning/ISLP_labs/blob/stable/Ch05-resample-lab.ipynb)　검증셋과 교차 검증으로 예측 오차 추정하기
- [scikit-learn, Underfitting vs. Overfitting](https://scikit-learn.org/stable/auto_examples/model_selection/plot_underfitting_overfitting.html)　다항식의 차수에 따라 달라지는 훈련 곡선과 검증 오차

<a id="f13-머신러닝과-신경망-기초"></a><a id="f13-신경망과-언어-모델"></a><a id="7장neural-networks--optimization"></a>

### 7. Neural Networks & Optimization

신경망을 훈련하는 한 스텝은 예측을 만들고, 오차가 어느 가중치에 얼마나 민감한지 구한 뒤, 그 값으로 가중치를 갱신하는 과정입니다.

- **텐서와 순전파**　문장 묶음을 배치, 토큰 위치, 특성 축으로 표현하고 각 층을 거치면서 어떤 축이 바뀌는지 추적합니다.
- **역전파**　출력에서 입력 방향으로 계산 그래프를 따라가며 연쇄법칙으로 각 파라미터에 대한 손실의 기울기를 구합니다.
- **기울기 검산**　가중치 하나를 조금씩 늘리고 줄였을 때 생기는 손실 차이로 자동 미분 결과를 점검할 수 있습니다.
- **경사하강법과 Adam**　학습률은 한 번에 이동할 폭을 정합니다. Adam은 최근 기울기와 그 제곱의 이동평균을 이용해 파라미터별 갱신량을 조절합니다.
- **일반화**　훈련 손실은 줄어도 검증 손실이 커질 수 있습니다. 두 곡선을 함께 보고 훈련을 멈출 시점과 정규화 강도를 정합니다.
- **수치 안정성**　softmax에서 모든 점수에 최댓값을 빼면 확률은 그대로 유지하면서 지수 계산의 넘침을 줄일 수 있습니다.

**Resources**

- [Stanford CS224N 3강, 56~59쪽](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture03-neuralnets.pdf#page=56)　계산 그래프를 거슬러 올라가는 역전파
- [Dive into Deep Learning, Backpropagation](https://d2l.ai/chapter_multilayer-perceptrons/backprop.html)　다층 퍼셉트론의 행렬 미분과 미니배치 검산
- [PyTorch autograd 튜토리얼](https://docs.pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html)과 [CS224N 과제 2, 7쪽](https://web.stanford.edu/class/cs224n/assignments_w26/a2.pdf#page=7)　자동 미분 결과와 직접 유도한 기울기 비교하기

<a id="f12-알고리즘과-인공지능"></a><a id="8장search--decision-making"></a>

### 8. Search & Decision Making

목적지까지 가장 짧은 길을 찾는 문제에 도로가 막힐 확률을 더하면, 상황에 따라 다음 행동을 바꾸는 정책이 필요해집니다.

- **상태 공간**　다음 행동에 영향을 주는 위치와 방문 이력 등을 상태에 담습니다. 같은 상태를 거듭 탐색하면 비용이 늘어납니다.
- **너비 우선 탐색**　큐에 먼저 들어온 상태부터 확장합니다. 이동 비용이 모두 같다면 가장 적은 이동으로 도달하는 경로를 찾습니다.
- **균일 비용 탐색과 A\***　균일 비용 탐색은 지금까지 쓴 비용을, A*는 여기에 남은 비용의 추정치를 더한 값을 우선순위로 씁니다.
- **마르코프 결정 과정**　행동에 따라 다음 상태가 달라질 확률과 보상을 정합니다. 경로 하나를 미리 정하기 어려울 때는 상태별 행동을 고르는 정책을 구합니다.
- **가치와 강화학습**　가치는 앞으로 받을 보상의 할인 합에 대한 기댓값입니다. 환경의 전이 확률을 모를 때는 경험에서 가치나 정책을 학습할 수 있습니다.

**Resources**

- [UC Berkeley CS188, 탐색](https://inst.eecs.berkeley.edu/~cs188/textbook/search/uninformed.html)과 [마르코프 결정 과정](https://inst.eecs.berkeley.edu/~cs188/textbook/mdp/markov-decision-processes.html)　탐색 비용과 누적 보상 계산하기
- [CS188 Pacman 프로젝트 1, Q2~Q4](https://inst.eecs.berkeley.edu/~cs188/sp25/projects/proj1/)　같은 미로에서 너비 우선 탐색, 균일 비용 탐색, A* 구현하기

## AI Models & Training

같은 문장도 훈련 데이터에 넣으면 가중치가 바뀌고, 프롬프트에 넣으면 그 요청의 응답에 영향을 줍니다. [Stanford CS336 2026년 봄 강의](https://cs336.stanford.edu/#schedule)에서는 토크나이저부터 모델 훈련과 정렬까지 직접 구현합니다.

<a id="모델-설계와-훈련"></a><a id="3부-모델-설계와-훈련"></a><a id="t11-data-lifecycle--quality"></a><a id="9장training-data"></a>

### 9. Training Data

‘장비 반납은 금요일’과 ‘장비 반납은 월요일’을 중복으로 처리하면 가장 중요한 정보인 요일 하나가 사라집니다.

- **말뭉치 수집**　출처와 수집 시점, 이용 조건을 기록합니다. 메뉴와 광고를 걷어낸 뒤 본문 속 표와 코드가 남았는지 확인합니다.
- **품질 필터**　깨진 문자나 반복 문구가 많은 문서를 걸러냅니다. 특정 언어나 문체가 과도하게 빠지는지는 필터 전후의 표본을 비교해야 알 수 있습니다.
- **중복 제거**　같은 줄은 해시로 찾습니다. 유사 문서는 MinHash로 후보를 좁힌 뒤 연속된 단어 묶음이 얼마나 겹치는지 봅니다.
- **데이터 혼합**　코드와 자연어를 어떤 비율로 뽑느냐에 따라 같은 토큰 예산에서도 모델이 접하는 예시가 달라집니다.
- **평가셋 오염**　시험 문항이나 풀이가 훈련 자료에 섞이면 높은 점수가 새로운 문제를 푸는 능력에서 나왔는지 판단하기 어렵습니다.

**Resources**

- [Datasheets for Datasets](https://arxiv.org/abs/1803.09010)　데이터의 출처, 구성, 용도와 한계를 기록하는 질문들
- [Deduplicating Training Data Makes Language Models Better](https://arxiv.org/abs/2107.06499)　중복 제거가 암기와 평가에 미치는 영향
- [Stanford CS336 과제 4, 10~12쪽](https://raw.githubusercontent.com/stanford-cs336/assignment4-data/0555bea66369872d912652debf10b115ca0688c8/cs336_assignment4_data.pdf#page=10)　줄 단위 중복 제거와 유사 문서 탐지 구현하기
- [Hugging Face LLM Course, 5장 4절](https://huggingface.co/learn/llm-course/en/chapter5/4)　메모리 매핑과 스트리밍으로 큰 데이터셋 읽기

<a id="t2-models--training"></a><a id="t21-model-architectures"></a><a id="10장language-models--transformers"></a>

### 10. Language Models & Transformers

‘회의는 금요일에’ 다음에 올 말을 예측할 때 글자가 모델에 입력되고 후보 토큰의 점수가 나오기까지 어떤 계산을 거칠까요?

- **토큰화와 BPE**　자주 이웃하는 기호 쌍을 합쳐 어휘를 만듭니다. 어휘와 병합 규칙에 따라 같은 문장의 토큰 수가 달라집니다.
- **임베딩과 위치 정보**　토큰 ID로 임베딩 행렬에서 벡터를 가져옵니다. RoPE는 위치에 따라 쿼리와 키를 회전시켜 상대적인 거리가 계산에 반영되게 합니다.
- **Self-Attention**　각 위치의 쿼리와 다른 위치의 키로 가중치를 계산하고, 그 비율로 값 벡터를 합칩니다. 인과 마스크는 미래 토큰을 참조하지 못하게 합니다.
- **Transformer 블록**　Attention이 위치 사이의 정보를 섞고 피드포워드 층이 각 위치의 표현을 변환합니다. 잔차 연결과 정규화가 여러 층을 잇습니다.
- **MHA, GQA, MQA**　여러 쿼리 헤드가 키와 값 헤드를 얼마나 공유하는지에 따라 KV 캐시의 크기가 달라집니다.
- **Mixture of Experts**　라우터가 토큰마다 일부 전문가를 고릅니다. 모델 전체의 파라미터 수와 한 토큰을 처리할 때 사용하는 파라미터 수를 구별합니다.
- **다음 토큰 예측과 디코딩**　마지막 위치의 점수를 확률로 바꿉니다. 온도는 확률 분포의 집중도를, top-p는 샘플링에 남길 후보의 범위를 조절합니다.

**Resources**

- [Attention Is All You Need, 3절](https://arxiv.org/abs/1706.03762)　원 논문의 인코더와 디코더 구조, 멀티헤드 Attention
- [Natural Language Processing with Transformers, 개정판 3장](https://www.oreilly.com/library/view/natural-language-processing/9781098136789/) (구독)　인코더를 구성하는 연산
- [Hands-On Large Language Models 3장 노트북](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models/blob/main/chapter03/Chapter%203%20-%20Looking%20Inside%20LLMs.ipynb)　훈련된 모델 내부에서 토큰의 표현이 바뀌는 과정 관찰하기
- Stanford CS336 과제 1　[BPE 토크나이저 훈련 9쪽](https://raw.githubusercontent.com/stanford-cs336/assignment1-basics/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf#page=9), [인과적 멀티헤드 Attention 구현 26쪽](https://raw.githubusercontent.com/stanford-cs336/assignment1-basics/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf#page=26)

<a id="t22-pretraining--optimization"></a><a id="t23-adaptation--alignment"></a><a id="t23-fine-tuning--distillation"></a><a id="t25-alignment--reasoning"></a><a id="11장pretraining--alignment"></a>

### 11. Pretraining & Alignment

문장의 다음 토큰을 잘 맞히는 모델도 질문에 답하는 대신 비슷한 질문을 이어 쓸 수 있습니다. 지시를 따르는 답변, 선호하는 답변, 검증을 통과한 답변은 훈련에 서로 다른 정보를 제공합니다.

- **사전훈련**　토큰 열을 한 칸 옮겨 입력과 정답을 만듭니다. 스텝당 토큰 수가 일정하면 스텝 수를 곱해 총훈련량을 구합니다.
- **Scaling Laws**　연산 예산이 같을 때 큰 모델을 짧게 훈련한 결과와 작은 모델을 오래 훈련한 결과를 비교합니다. 작은 실험에서 적합한 곡선으로 다음 실험을 설계합니다.
- **지도 미세조정(SFT)**　지시와 모범 답변을 짝지어 원하는 행동을 가르칩니다. 답변에만 손실을 적용할지도 정합니다.
- **LoRA**　기존 가중치를 고정한 채 작은 행렬 두 개로 변화량을 훈련합니다. 랭크가 높아지면 파라미터가 늘어납니다.
- **지식 증류**　작은 모델이 교사 모델의 출력 분포나 시연을 따라가도록 훈련합니다. 정답 하나만 줄 때와 달리 다른 후보의 상대적인 가능성도 전할 수 있습니다.
- **선호 정렬**　RLHF에서는 사람의 비교로 보상 모델을 훈련한 뒤 정책을 개선할 수 있습니다. DPO는 선호한 답과 거절한 답의 쌍으로 정책을 직접 갱신합니다.
- **검증 가능한 보상과 GRPO**　한 문제의 여러 풀이에 점수를 매기고 그룹 안에서 상대적으로 좋은 풀이를 강화합니다. 채점기가 풀이의 오류를 놓치면 모델이 그 허점을 학습할 수 있습니다.

**Resources**

- [Training Compute-Optimal Large Language Models](https://arxiv.org/abs/2203.15556)와 [CS336 과제 3, 2쪽](https://raw.githubusercontent.com/stanford-cs336/assignment3-scaling/236f42ede1beb586a22ef5574affb6dc7086ba37/cs336_assignment3_scaling.pdf#page=2)　같은 연산량에서 크기와 훈련량 비교
- [CS336 과제 3 실험 데이터](https://raw.githubusercontent.com/stanford-cs336/assignment3-scaling/236f42ede1beb586a22ef5574affb6dc7086ba37/data/isoflops_curves.json)　수강생용 API 없이 같은 연산 예산에서 파라미터 수에 따른 손실 곡선 그리기
- [Stanford CME295 3강, 53~55쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf#page=53)　LoRA의 행렬 분해와 파라미터 수
- [Direct Preference Optimization, 4절](https://arxiv.org/abs/2305.18290)　선호 쌍을 이용한 손실 함수
- [Stanford CS336 과제 5, 22쪽](https://raw.githubusercontent.com/stanford-cs336/assignment5-alignment/9aacb4882de65e4788fe0842709bc19386f89ada/cs336_spring2026_assignment5_alignment.pdf#page=22)　GRPO의 훈련 스텝 구현하기. 전체 실험에는 GPU가 필요합니다.

<a id="f14-수치해석"></a><a id="t26-generative-modeling"></a><a id="12장generative-models"></a>

### 12. Generative Models

이미지 생성 모델은 단순한 분포에서 뽑은 값을 이미지로 바꿉니다. 모델마다 학습하는 대상이 복원에 필요한 표현, 두 분포 사이의 변환, 잡음 또는 이동 속도로 달라집니다.

- **Variational Autoencoder**　입력을 잠재변수의 분포로 압축하고 표본을 뽑아 복원합니다. 복원 오차와 잠재분포를 사전분포에 가깝게 유지하는 항을 함께 최적화합니다.
- **Normalizing Flow**　가역 변환을 쌓고, 각 변환이 공간의 부피를 얼마나 바꿨는지 계산해 데이터의 확률 밀도를 구합니다.
- **GAN**　생성자는 표본을 만들고 판별자는 실제 표본과 구분합니다. 결과가 몇 가지 형태에 몰리는 현상이 모드 붕괴입니다.
- **에너지 기반 모델**　가능성이 높은 입력에 낮은 에너지를 줍니다. 확률을 구하려면 가능한 입력 전체에 걸쳐 정규화해야 합니다.
- **확산 모델**　DDPM은 이미지에 섞인 잡음을 예측하도록 훈련합니다. 생성할 때는 잡음에서 시작해 단계별로 잡음을 줄입니다.
- **Flow Matching**　잡음에서 데이터로 이동하는 경로의 속도를 학습합니다. 생성할 때는 속도장을 따라 수치 적분하며, 스텝 수가 계산량과 근사 오차에 영향을 줍니다.
- **조건부 생성**　잠재 공간에서 이미지를 생성하면 처리할 차원을 줄일 수 있습니다. Classifier-free guidance는 조건이 있을 때와 없을 때의 예측 차이로 지시의 영향력을 조절합니다.

**Resources**

- [Stanford CME296 1강, 75~90쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture1.pdf#page=75)과 [3강, 10~29쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture3.pdf#page=10)　확산 모델의 훈련과 확률 분포의 이동
- [Denoising Diffusion Probabilistic Models, 알고리즘 1과 2](https://arxiv.org/abs/2006.11239)　훈련과 샘플링 절차 비교하기
- [Hugging Face Diffusers, Train a diffusion model](https://huggingface.co/docs/diffusers/en/tutorials/basic_training)　작은 이미지 데이터셋으로 U-Net 훈련하기. GPU 환경을 권장합니다.

<a id="t24-modality-specific-models"></a><a id="13장vision-speech--graphs"></a>

### 13. Vision, Speech & Graphs

이미지는 패치의 위치가, 음성은 시간의 흐름이, 그래프는 이웃과의 연결이 중요합니다. 입력을 벡터로 바꿀 때 어떤 관계를 보존할지가 첫 번째 설계 문제입니다.

- **Vision Transformer**　이미지를 패치로 나누고 위치 정보를 더해 토큰 열로 처리합니다. 패치를 작게 만들면 세밀한 정보를 볼 수 있지만 토큰 수가 늘어납니다.
- **대조 학습과 CLIP**　이미지와 알맞은 설명이 다른 쌍보다 가까워지도록 훈련합니다. 텍스트로 이미지를 검색할 때 쓰입니다.
- **전이 학습**　특성 추출기를 고정하고 분류기만 훈련할 때와 전체 가중치를 미세조정할 때 필요한 데이터와 계산량을 비교합니다.
- **영상**　프레임 순서를 뒤집으면 문을 여는 동작과 닫는 동작이 바뀝니다. 시간 순서가 동작을 구별하는 단서입니다.
- **음성 인식**　시간에 따라 변하는 음향 특성을 텍스트에 대응시킵니다. 단어 오류율은 삽입, 삭제, 대치 횟수의 합을 기준 문장의 단어 수로 나눈 값입니다.
- **그래프 신경망**　각 노드가 이웃의 메시지를 모아 자신의 표현을 갱신합니다. 층이 깊어지면 더 먼 이웃의 정보도 전해집니다.

**Resources**

- [Stanford CME296 4강, 104~108쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf#page=104)과 [CLIP 논문, 그림 1](https://arxiv.org/abs/2103.00020)　이미지와 텍스트를 같은 공간에 놓는 방법
- [Transformers: The Definitive Guide, 3~6장](https://www.oreilly.com/library/view/transformers-the-definitive/9781098167004/) (구독)　이미지, 영상, 음성을 Transformer에 입력하는 방식
- [PyTorch 전이 학습 튜토리얼](https://docs.pytorch.org/tutorials/beginner/transfer_learning_tutorial.html)　전체 미세조정과 특성 추출기 고정 비교하기
- [PyTorch Geometric 입문 예제](https://pytorch-geometric.readthedocs.io/en/latest/get_started/introduction.html)　노드 특성과 간선 목록으로 그래프 구성하기

## AI Systems & Inference

훈련에서는 GPU가 데이터를 기다리는 시간을, 서비스에서는 사용자가 답을 기다리는 시간을 줄여야 합니다. 같은 모델에서도 병목이 생기는 위치는 요청 길이와 동시 사용자 수에 따라 달라집니다.

<a id="ai-시스템과-추론"></a><a id="4부-ai-시스템과-추론"></a><a id="t3-ai-systems--inference"></a><a id="t31-compute--training-systems"></a><a id="t33-kernels--compression"></a><a id="t33-gpu-kernels--compilers"></a><a id="14장gpu-systems--distributed-training"></a>

### 14. GPU Systems & Distributed Training

GPU를 두 배로 늘려도 스텝마다 모든 장치가 통신을 기다린다면 훈련 시간은 절반으로 줄지 않습니다.

- **Roofline 모델**　연산량을 연산 성능으로 나눈 시간과 전송량을 메모리 대역폭으로 나눈 시간 중 큰 쪽이 실행 시간의 하한입니다.
- **텐서 배치와 커널 융합**　메모리에서 이웃한 값에 연속으로 접근하고 여러 연산을 한 커널로 합치면 중간 결과를 쓰고 읽는 횟수를 줄일 수 있습니다.
- **FlashAttention**　Attention을 블록 단위로 계산하면서 softmax에 필요한 통계량을 갱신합니다. 전체 점수 행렬을 GPU의 고대역폭 메모리에 저장하는 비용을 줄입니다.
- **컴파일과 프로파일링**　처음에 드는 컴파일 시간과 반복 실행 시간을 분리합니다. 프로파일러에서 연산, 메모리 복사, 통신이 차지하는 구간을 찾습니다.
- **병렬 훈련**　데이터 병렬은 배치를 나눠 기울기를 모으고, 텐서 병렬은 한 층의 계산을 나눕니다. 파이프라인 병렬은 서로 다른 층을 여러 장치에 배치합니다.
- **통신과 복구**　기울기가 준비된 부분부터 통신하면 남은 역전파와 겹칠 수 있습니다. 중단 후 훈련을 이어가려면 가중치 외에 옵티마이저 상태와 데이터 위치도 저장해야 합니다.

**Resources**

- [How to Scale Your Model, 1장](https://jax-ml.github.io/scaling-book/roofline/)　연산 집약도와 대역폭으로 GPU 병목 계산하기
- [FlashAttention, 알고리즘 1](https://arxiv.org/abs/2205.14135)　타일 단위 계산과 메모리 접근
- Stanford CS336 과제 2　[FlashAttention 커널 26쪽](https://raw.githubusercontent.com/stanford-cs336/assignment2-systems/14e12255ce2f3ef010da1acd844be8aeceaf542d/cs336_assignment2_systems.pdf#page=26), [DDP 통신과 역전파 35쪽](https://raw.githubusercontent.com/stanford-cs336/assignment2-systems/14e12255ce2f3ef010da1acd844be8aeceaf542d/cs336_assignment2_systems.pdf#page=35). 분산 실험에는 여러 GPU가 필요합니다.

<a id="t35-quantization--model-compression"></a><a id="15장quantization--compression"></a>

### 15. Quantization & Compression

가중치를 16비트에서 4비트로 바꾸면 값 자체를 저장하는 공간은 4분의 1로 줄어듭니다. 추론 서버에는 변환에 쓸 계수와 실행 중인 요청의 캐시도 남습니다.

- **양자화**　실수 구간을 제한된 수의 값에 대응시킵니다. 간격이 넓으면 서로 다른 작은 가중치가 같은 값으로 반올림됩니다.
- **그룹 크기와 이상치**　큰 값 하나가 전체 구간을 넓힐 수 있습니다. 그룹을 작게 나누면 각 범위에 맞게 간격을 정할 수 있지만 저장해야 할 계수도 늘어납니다.
- **혼합 정밀도**　오차에 민감한 연산이나 일부 채널만 높은 정밀도로 계산합니다. 어떤 연산을 낮은 정밀도로 처리할 수 있는지는 하드웨어에 따라 다릅니다.
- **희소성**　0이 된 가중치를 생략하는 대신 남은 값의 위치를 저장합니다. 실제로 빨라지려면 커널이 그 희소 패턴을 활용해야 합니다.
- **압축 효과**　같은 입력으로 품질, 최대 메모리, 첫 토큰 지연을 비교합니다. 작은 파일이 항상 더 빨리 실행되지는 않습니다.

**Resources**

- [Stanford CS349E, 3강 읽을거리](https://cs349e.github.io/)　저정밀 연산과 희소 모델의 정확도
- [Hugging Face 양자화 가이드](https://huggingface.co/docs/transformers/quantization/concept_guide)와 [bitsandbytes 예제](https://huggingface.co/docs/transformers/en/quantization/bitsandbytes)　지원 장치에서 8비트와 4비트로 모델 불러오기
- [QLoRA, 3절](https://arxiv.org/abs/2305.14314)　양자화한 기본 모델에 훈련 가능한 어댑터를 결합하는 방식

<a id="t32-serving--decoding"></a><a id="16장inference--serving"></a>

### 16. Inference & Serving

한꺼번에 처리하는 요청을 늘리면 초당 생성하는 토큰 수가 늘어도 첫 답변은 늦어질 수 있습니다. 사용자가 체감하는 지연을 이해하려면 요청 한 건이 서버에서 거치는 단계를 나눠 봐야 합니다.

- **Prefill과 Decode**　입력 토큰은 한꺼번에 처리할 수 있지만 생성할 토큰은 앞에서 뽑은 결과에 의존합니다. 긴 입력과 긴 출력이 서로 다른 부하를 만듭니다.
- **KV 캐시**　앞 토큰의 키와 값을 저장해 다음 토큰을 만들 때 재사용합니다. 활성 요청 수와 문맥 길이가 늘어나면 캐시가 메모리의 큰 부분을 차지합니다.
- **연속 배치**　생성이 끝난 요청을 빼고 빈자리에 새 요청을 넣으면 가장 긴 답변이 끝날 때까지 기다릴 필요가 없습니다.
- **분산 추론**　모델 복제는 여러 요청을 나눠 처리하고, 모델 분할은 한 장치에 들어가지 않는 모델을 실행할 수 있게 합니다. 분할하면 장치 간 통신이 추가됩니다.
- **Speculative Decoding**　작은 모델이 뒤따를 토큰 여러 개를 제안하고 큰 모델이 한 번에 검증합니다. 수락률이 낮으면 제안 비용이 절약한 시간을 넘어섭니다.
- **지연과 처리량**　첫 토큰까지의 시간, 이후 토큰 사이의 간격, 서버 전체의 초당 토큰 수를 따로 기록합니다.

**Resources**

- [How to Scale Your Model, 7장](https://jax-ml.github.io/scaling-book/inference/)　입력 처리와 생성 단계의 비용 계산하기
- [PagedAttention, 4절](https://arxiv.org/abs/2309.06180)　KV 캐시를 블록 단위로 할당하는 원리
- [AI Systems Performance Engineering, 15장](https://www.oreilly.com/library/view/ai-systems-performance/9798341627772/ch15.html) (구독)　분산 추론과 디코딩 최적화
- [vLLM 벤치마크 예제](https://docs.vllm.ai/en/latest/cli/bench/serve/)　실행 중인 추론 서버에서 입력 길이와 동시 요청 수를 바꿔 측정하기

<a id="t34-infrastructure--operations"></a><a id="17장reliability--cost"></a>

### 17. Reliability & Cost

서버 세 대가 각각 초당 12건을 처리합니다. 장애로 한 대가 빠지면 초당 30건이 들어오는 동안 매초 여섯 건씩 대기열에 쌓입니다.

- **용량 계획**　평균 요청 수와 피크 시간의 요청 수를 구분하고 장애가 난 상태에서도 감당할 수 있는 부하를 계산합니다.
- **SLI와 SLO**　‘2초 안에 유효한 답을 받은 요청의 비율’은 서비스 지표입니다. 이 비율을 한 달 동안 99% 이상으로 유지하겠다는 약속이 목표입니다.
- **오류 예산**　목표가 99%이고 대상 요청이 10만 건이면 허용하는 실패는 1,000건입니다. 예산 소진 속도로 경보 시점을 정합니다.
- **부하 제어와 복구**　대기열 길이를 제한하고 재시도 간격을 늘립니다. 복구 직후 밀린 요청이 다시 장애를 일으키는지도 봅니다.
- **추론 단가**　유휴 시간을 포함한 서버 운영비나 재시도까지 포함한 API 호출료를 성공한 요청 수로 나눕니다.

**Resources**

- [The Site Reliability Workbook, Implementing SLOs](https://sre.google/workbook/implementing-slos/)　사용자 경험을 측정 가능한 서비스 목표로 바꾸는 사례
- [게임 서비스의 SLO 예시](https://sre.google/workbook/slo-document/)　요청의 성공률과 응답 속도를 어떤 기준으로 계산하는지 비교하기
- [Alerting on SLOs](https://sre.google/workbook/alerting-on-slos/)　오류 예산 소진 속도에 따른 경보 계산과 설정 예제
- [Site Reliability Engineering, Managing Incidents](https://sre.google/sre-book/managing-incidents/)　복구 중 의사결정과 작업 인계

## Agentic Software Engineering

코딩 에이전트가 고친 코드를 검토하려면 수정 전 동작을 재현할 수 있어야 합니다. 주문 집계와 대여 서비스를 예로 들어 명세 작성부터 테스트와 배포까지 살펴봅니다.

<a id="서비스-개발"></a><a id="소프트웨어와-데이터"></a><a id="5부-소프트웨어와-데이터"></a><a id="f2-소프트웨어-엔지니어링"></a><a id="f21-프로그래밍-기초"></a><a id="18장reproducible-programs"></a>

### 18. Reproducible Programs

두 사람이 같은 주문 집계 프로그램을 실행했는데 결과가 한 건 다릅니다. 코드가 같더라도 입력 파일, 중복 처리 규칙, 라이브러리 버전이 다를 수 있습니다.

- **자료구조**　리스트는 순서와 중복을 보존합니다. 딕셔너리에서 같은 주문 번호에 새 값을 대입하면 이전 값이 바뀝니다.
- **함수와 입력 검사**　입력 검증과 금액 계산을 분리하고, 필수 값이 빠졌을 때 거절할지 기본값을 쓸지 정합니다.
- **실행 환경**　Python과 라이브러리 버전, 설정, 명령을 기록합니다. 난수 시드와 실행 장치도 결과에 영향을 줄 수 있습니다.
- **버전 관리**　Git의 diff로 바뀐 줄을 찾고 커밋으로 특정 시점의 코드를 복원합니다. 데이터 파일의 버전이나 해시가 있어야 실행에 쓴 입력도 대조할 수 있습니다.

**Resources**

- [Python 튜토리얼 5장](https://docs.python.org/ko/3/tutorial/datastructures.html)과 [12장](https://docs.python.org/ko/3/tutorial/venv.html)　리스트와 딕셔너리, 가상 환경과 패키지 관리
- [Pro Git 2.2절](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository)과 [Software Carpentry 실습](https://swcarpentry.github.io/git-novice/04-changes.html)　작업 파일, 스테이징 영역, 커밋 사이의 차이 확인하기
- [Good Enough Practices in Scientific Computing](https://arxiv.org/abs/1609.00037)　데이터와 분석 코드를 함께 관리하는 원칙

<a id="f22-소프트웨어-아키텍처와-설계"></a><a id="f23-요구사항과-명세"></a><a id="19장software-design--access-control"></a>

### 19. Software Design & Access Control

마지막 한 대를 두 사람이 동시에 빌리려 합니다. 두 화면에서 모두 ‘재고 있음’을 봤더라도 대여 기록은 한 건만 남아야 합니다.

- **요구사항과 수용 조건**　‘중복 예약을 막는다’를 ‘같은 장비와 시간대에 요청 두 건이 들어오면 한 건만 성공한다’처럼 관찰할 수 있는 조건으로 바꿉니다.
- **인터페이스 계약**　‘재고 0개’와 ‘조회 실패’를 모두 숫자 0으로 보내면 화면에서는 두 상황을 구별할 수 없습니다.
- **트랜잭션**　재고 차감과 대여 기록 생성을 한 단위로 묶습니다. 기록 저장이 실패하면 재고 차감도 취소돼야 합니다.
- **동시성 제어**　요청이 겹칠 때 두 요청이 같은 재고를 쓰지 못하도록 조건부 갱신, 잠금 또는 고유 제약을 적절히 사용합니다.
- **인증과 인가**　로그인으로 사용자를 식별한 뒤, 서버에서 그 사용자가 해당 장비의 대여 기록을 수정할 수 있는지 확인합니다.

**Resources**

- [Agentic Engineering 5장](https://www.oreilly.com/library/view/agentic-engineering/0642572392291/ch05.html) (구독)　에이전트에 전달할 명세와 검증 조건을 작성하는 방법. 출간 전 공개본입니다.
- [PostgreSQL 튜토리얼, Transactions](https://www.postgresql.org/docs/current/tutorial-transactions.html)　여러 변경을 함께 확정하거나 취소하는 SQL 예제
- [Stanford CS193V 과제 9, Step Four](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a9/#step-four-sign-up-for-neon)　웹 앱에 데이터베이스 연결하기. 원 과제는 Neon 계정을 사용합니다.

<a id="f26-테스트와-검증"></a><a id="f27-코드-리뷰와-품질"></a><a id="f28-devops와-cicd"></a><a id="20장testing--delivery"></a>

### 20. Testing & Delivery

‘5만 원 이하 자동 승인’을 ‘5만 원 미만’으로 구현한 결함은 정확히 50,000원을 넣었을 때 드러납니다.

- **단위 테스트**　계산 함수에 경계값을 넣고 예상 결과와 비교합니다. 같은 검사에 입력과 기대값을 여러 쌍으로 전달할 수 있습니다.
- **통합 테스트**　승인 응답과 대장, 화면의 상태가 일치하는지 대조합니다. 서버를 재시작해도 기록은 남아 있어야 합니다.
- **회귀 테스트**　결함을 드러내는 입력을 먼저 확보합니다. 같은 테스트가 수정 전에는 실패하고 수정 후에는 통과하는지 봅니다.
- **정적 분석과 정형 검증**　정적 분석은 실행 전에 코드의 결함 후보를 찾습니다. 정형 검증은 명시한 가정과 모델 아래에서 특정 속성이 항상 성립하는지 따집니다.
- **지속적 통합**　코드가 바뀔 때마다 격리된 환경에서 빌드와 테스트를 실행합니다. 의존성 변경도 검토 대상에 포함합니다.
- **배포와 롤백**　일부 요청에 먼저 새 버전을 적용하고 오류율과 지연을 비교합니다. 데이터 구조가 바뀌었다면 이전 버전이 새 기록을 읽을 수 있는지도 확인합니다.

**Resources**

- [The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html)　단위 테스트와 통합 테스트의 경계
- [pytest 매개변수화 예제](https://docs.pytest.org/en/stable/how-to/parametrize.html)와 [GitHub Actions Python 튜토리얼](https://docs.github.com/en/actions/tutorials/build-and-test-code/python)　경계값 검사를 커밋마다 실행하기
- [Stanford CS193V 과제 8, Step Two부터](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a8/)　배포한 주소에서 앱 검증하기. Vercel 계정이 필요합니다.

<a id="f24-ai-기반-개발"></a><a id="f25-코딩-에이전트-활용"></a><a id="f29-개발-자동화와-피드백"></a><a id="21장ai-assisted-development"></a>

### 21. AI-Assisted Development

에이전트가 5만 원을 거절하는 코드에 맞춰 테스트의 기대값을 바꿨습니다. 검사는 통과했지만 결함은 그대로입니다.

- **위임 범위**　재현, 원인 조사, 구현, 병합을 나누고 에이전트가 수정할 수 있는 파일과 사람이 결정할 변경을 정합니다.
- **저장소 문맥**　빌드 명령과 공통 규칙은 AGENTS.md처럼 프로젝트에서 공유하는 지침에 둡니다. 배포처럼 특정 작업에만 쓰는 절차는 필요할 때 불러옵니다.
- **실행 루프와 훅**　모델이 파일을 읽고 수정하면 테스트 결과가 다음 행동의 입력이 됩니다. 정해진 명령을 매번 실행해야 한다면 도구의 실행 전후에 훅을 연결합니다.
- **도구 접근 범위**　이슈를 읽는 권한과 코드를 병합하는 권한을 분리하고 에이전트에는 업무에 필요한 권한만 부여합니다.
- **코드 리뷰**　명세와 코드, 테스트의 변경 내역을 대조합니다. 에이전트가 손대지 않은 테스트로 수정 결과를 확인합니다.
- **비동기 개발**　동시에 맡긴 작업은 별도 공간에서 진행합니다. 변경 사항을 합친 뒤 충돌이나 회귀가 생겼는지 검사합니다.

**Resources**

- [Agentic Engineering 4장](https://www.oreilly.com/library/view/agentic-engineering/0642572392291/ch04.html)과 [13장](https://www.oreilly.com/library/view/agentic-engineering/0642572392291/ch13.html) (구독)　작업 전의 문맥 설정과 작업 후의 코드 리뷰
- [Stanford CS146S 4주차 과제](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week4/assignment.md)　낯선 저장소를 조사해 에이전트용 지침 작성하기
- [CS146S 5주차 과제](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week5/assignment.md)　세 저장소의 준비 상태 비교하기. 원 과제는 Factory 도구를 사용합니다.
- [The Impact of AI on Developer Productivity](https://arxiv.org/abs/2302.06590)　통제 실험에서 개발 시간을 측정한 방법과 실험 과업의 범위

## AI Applications & Agents

교통비 규정을 찾아 설명하는 앱에서 출발해 사용자의 승인을 받고 예약을 바꾸는 에이전트까지 살펴봅니다. [Stanford CS329Z 2026년 가을 강의](https://cs329z.stanford.edu/#schedule)에서는 검색과 도구 호출을 구현한 뒤 에이전트의 행동을 평가합니다.

<a id="t1-data--knowledge"></a><a id="t12-storage--pipelines"></a><a id="22장data-pipelines--lineage"></a>

### 22. Data Pipelines & Lineage

교통비 규정이 개정됐는데도 검색창에는 지난달 한도가 나옵니다. 수집기가 새 파일을 놓쳤는지, 색인에 옛 문단이 남았는지 추적하려면 문서가 거친 단계마다 기록이 필요합니다.

- **수집과 변환**　원문을 가져오는 작업과 본문을 추출하는 작업을 분리합니다. 표를 읽는 코드가 잘못됐을 때 원문을 다시 받지 않고 변환부터 재실행할 수 있습니다.
- **문서 식별자와 버전**　같은 규정을 가리키는 문서 ID, 개정판을 가리키는 버전, 그 안의 구절을 가리키는 위치를 함께 저장합니다.
- **데이터 계보**　어떤 작업이 언제 어떤 입력을 읽어 어느 색인을 만들었는지 연결합니다. 잘못된 원문 한 건에서 영향을 받은 검색 결과까지 추적할 수 있습니다.
- **멱등성과 재처리**　같은 버전을 두 번 수집해도 한 번 처리했을 때와 같은 결과가 남아야 합니다. 개정판에서 사라진 문단을 색인에서 제거하는 규칙도 필요합니다.
- **최신성과 유효 기간**　수집일과 규정의 시행일은 다릅니다. 지난달 지출에 답하려면 당시 유효했던 판본이 필요합니다.

**Resources**

- [Datasheets for Datasets, 데이터 관리 항목](https://arxiv.org/abs/1803.09010)　변경과 유지보수에 관해 남겨야 할 정보
- [OpenLineage 객체 모델](https://openlineage.io/docs/spec/object-model/)과 [Getting Started](https://openlineage.io/getting-started/)　Docker로 Marquez를 띄우고 작업, 실행, 데이터셋 연결하기
- [Apache Airflow TaskFlow 튜토리얼](https://airflow.apache.org/docs/apache-airflow/stable/tutorial/taskflow.html)　수집, 변환, 적재 작업의 의존성과 재시도 설정하기

<a id="검색과-근거-기반-응답"></a><a id="6부-검색과-근거-기반-응답"></a><a id="t4-applications--agents"></a><a id="t41-ai-application-engineering"></a><a id="23장model-apis"></a>

### 23. Model APIs

모델 응답이 JSON 형식이고 금액 필드가 숫자여도, 7만 원을 7원으로 해석했다면 비용 정산에 쓸 수 없습니다.

- **요청과 생성 설정**　메시지의 역할, 모델 버전, 출력 길이와 샘플링 설정을 기록합니다. 입력이나 설정이 달라진 두 호출의 차이를 추적하는 단서입니다.
- **지시와 참고 자료**　수행할 작업과 참고용 문서를 구분합니다. 문서 안에 포함된 명령문이 앱의 실행 권한을 바꾸지 않도록 권한은 코드에서 검사합니다.
- **구조화된 출력**　JSON Schema로 필수 필드와 자료형, 허용값을 검사합니다. 금액 단위와 계산 결과는 원문에 대조합니다.
- **문맥 예산**　시스템 지시, 대화, 검색 결과, 도구 응답이 입력 공간을 나눠 씁니다. 대화를 요약할 때도 적용 날짜, 단위, 승인 조건은 원문과 대조할 수 있게 남깁니다.
- **스트리밍과 재시도**　도착한 조각은 완성된 응답의 일부입니다. 중간에 끊긴 JSON으로 결제를 실행하거나 이미 처리된 요청을 다시 보내지 않도록 상태를 구분합니다.

**Resources**

- [Stanford CS329Z 2강, 162~167쪽](https://web.stanford.edu/class/cs329z/slides/lecture02.pdf#page=162)과 [AI Engineering 5장](https://www.oreilly.com/library/view/ai-engineering/9781098166298/ch05.html) (구독)　모델이 볼 정보와 지시문 설계
- [JSON Schema, Object](https://json-schema.org/understanding-json-schema/reference/object)와 [Pydantic 모델 예제](https://docs.pydantic.dev/latest/concepts/models/)　필수 필드와 잘못된 입력 처리하기
- [Stanford CS329Z HW1, 문제 11](https://raw.githubusercontent.com/cs329z/assignment1-harness/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf#page=19)　대화가 길어져도 입력 예산을 지키는 문맥 압축 구현하기
- [RFC 9110, 9.2.2절](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2)　네트워크 오류 뒤에 요청을 다시 보내도 되는 조건

<a id="t13-retrieval--knowledge"></a><a id="t13-information-retrieval"></a><a id="24장information-retrieval"></a>

### 24. Information Retrieval

‘심야 택시비’를 검색하면 ‘택시비’가 여러 번 나오는 공지와 ‘야간 귀가 교통비’라는 제목의 예외 규정이 함께 필요할 수 있습니다. 두 문서를 찾는 단서는 서로 다릅니다.

- **문서 분할**　규정과 예외를 따로 자르면 적용 조건을 놓칠 수 있습니다. 검색한 구절에 제목이나 앞 문단을 함께 붙여 봅니다.
- **역색인**　각 단어가 나온 문서와 위치를 목록으로 만듭니다. 검색어에 해당하는 목록만 읽어 후보를 찾을 수 있습니다.
- **BM25**　드문 단어에 높은 가중치를 주고, 한 문서에서 같은 단어가 반복될수록 추가 점수는 작아집니다. 긴 문서에 단어가 더 자주 나오는 효과도 보정합니다.
- **밀집 검색(Dense Retrieval)**　질문과 문서를 각각 벡터로 표현합니다. ‘심야’와 ‘야간’처럼 표현이 달라도 벡터가 가까우면 후보에 들 수 있습니다.
- **HNSW**　이웃을 연결한 그래프의 상위 층에서 먼 거리를 건너뛰고 하위 층에서 가까운 후보를 좁힙니다. 탐색 범위를 줄이면 실제 최근접 이웃을 놓칠 수 있습니다.
- **재순위화**　먼저 찾은 후보를 질문과 함께 읽어 관련성을 다시 매깁니다. 후보를 두 건으로 자른 뒤에는 원래 4위였던 예외 규정을 되살릴 수 없습니다.
- **검색 평가**　상위 k건에서 관련 문서가 차지하는 비율은 Precision@k, 전체 관련 문서 중 찾아낸 비율은 Recall@k입니다.

**Resources**

- Stanford CS329Z 3강　[문서 분할 24쪽](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=24), [BM25 수식 41쪽](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=41), [검색 지표 45~46쪽](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=45), [재순위화 50쪽](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=50)
- [Stanford CS329Z HW1, 4.3절](https://raw.githubusercontent.com/cs329z/assignment1-harness/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf#page=8)　역색인과 BM25 검색 함수 구현하기
- [HNSW 논문](https://arxiv.org/abs/1603.09320)과 [multilingual-e5-small 예제](https://huggingface.co/intfloat/multilingual-e5-small/blob/614241f622f53c4eeff9890bdc4f31cfecc418b3/README.md#usage)　벡터를 탐색하는 구조와 검색용 벡터를 만드는 코드
- [Hands-On Large Language Models 8장 노트북](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models/blob/main/chapter08/Chapter%208%20-%20Semantic%20Search.ipynb)　Dense Retrieval과 Reranking의 상위 결과 비교하기

<a id="t42-knowledge-applications"></a><a id="25장retrieval-augmented-generation"></a>

### 25. Retrieval-Augmented Generation

교통비 한도가 6월부터 5만 원에서 7만 원으로 올랐습니다. 개정판이 검색 결과에 있는데 7월 한도를 5만 원이라고 답했다면, 모델에 실제로 전달된 구절부터 확인합니다.

- **하이브리드 검색**　키워드 검색은 정확한 규정 번호에, 벡터 검색은 비슷한 표현에 강합니다. Reciprocal Rank Fusion은 각 목록에서 문서가 차지한 순위를 이용해 두 결과를 합칩니다.
- **근거 선택**　검색 점수가 높은 후보 중에서도 질문의 날짜, 대상, 접근 권한에 맞는 구절만 남깁니다. 오래된 판본이 개정판과 함께 들어가지 않았는지 살핍니다.
- **문맥 구성**　한도와 예외 조항을 함께 보내고 각 구절에 출처와 버전을 붙입니다. 입력 길이 제한 때문에 어느 구절이 빠졌는지 남겨야 오류를 재현할 수 있습니다.
- **근거에 충실한 생성**　답변의 금액과 적용 조건을 인용한 구절에 대조합니다. 결론이 우연히 맞아도 만료된 규정을 인용했다면 근거에는 문제가 있습니다.
- **실패 분석**　정답 문서가 후보에 있었는지, 모델 입력에 남았는지, 답이 근거를 따랐는지 나눠 보면 고칠 단계가 드러납니다.

**Resources**

- [RAG 논문, 그림 1](https://arxiv.org/abs/2005.11401)　검색한 문서를 생성 모델에 전달하는 구조
- Stanford CS329Z 3강　[순위 결합 49쪽](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=49), [RAG 실패 유형 63쪽](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=63)
- [Evals for AI Engineers 7장](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/ch07.html) (구독), [RAGAS 논문](https://arxiv.org/abs/2309.15217)　검색 품질과 답변의 근거 충실도를 나눠 평가하는 방법
- [Hugging Face Cookbook, Advanced RAG](https://huggingface.co/learn/cookbook/en/advanced_rag)　분할과 재순위화 실험. 모델과 일부 평가용 API가 필요합니다.

<a id="t14-knowledge-representation--querying"></a><a id="26장structured-data--knowledge-graphs"></a>

### 26. Structured Data & Knowledge Graphs

부서를 옮긴 날 쓴 교통비에는 어느 팀의 규정이 적용될까요? 인사 이력과 규정 원문을 함께 읽어야 합니다.

- **개체 식별**　동명이인을 구별하려면 직원 ID가 필요합니다. 서로 다른 시스템이 같은 직원에게 부여한 ID도 연결해야 합니다.
- **관계와 방향**　직원과 팀의 소속 관계에 시작일과 종료일을 붙입니다. 현재 팀만 저장하면 과거의 소속을 찾기 어렵습니다.
- **그래프 질의**　직원에서 소속 팀으로, 팀에서 적용 규정으로 연결을 따라갑니다. 같은 결과에 이르는 경로가 여러 개일 수 있습니다.
- **정형 데이터와 텍스트**　날짜와 합계는 표에서 계산하고, ‘대중교통 운행 종료 후’ 같은 예외는 문서에서 확인합니다.
- **집계 검증**　영수증과 규정을 조인한 뒤 지출 ID별 행 수를 셉니다. 한 건에 조항 두 개가 대응하면 금액도 두 번 더해질 수 있습니다.

**Resources**

- [Stanford CS224V 6강, 13~19쪽](https://web.stanford.edu/class/cs224v/lectures_2026/l-agentic.pdf#page=13)　개체와 관계를 그래프 질의로 표현하기
- [SUQL 논문](https://arxiv.org/abs/2311.09818)과 [Stanford 강의자료 16쪽](https://web.stanford.edu/class/cs224v/lectures_2026/l-new-suql.pdf#page=16)　SQL에서 표와 자유 형식 텍스트를 함께 조회하는 원리
- [PostgreSQL 조인 예제](https://www.postgresql.org/docs/current/tutorial-join.html)와 [Wikidata SPARQL 튜토리얼](https://www.wikidata.org/wiki/Wikidata:SPARQL_tutorial)　표의 행과 그래프의 관계를 각각 연결하기

<a id="에이전트-설계와-실행"></a><a id="7부-에이전트-설계와-실행"></a><a id="t43-agent-systems"></a><a id="27장tool-use--execution"></a>

### 27. Tool Use & Execution

“두 시에 빈방이 있나요?”는 조회 요청입니다. “그 방을 예약해 주세요”는 외부 상태를 바꾸는 요청입니다. 도구를 고르는 모델과 그 행동을 허용하는 프로그램이 맡은 일이 다릅니다.

- **도구 명세**　도구의 이름, 수행하는 일, 필수 인자, 반환값과 부작용을 정합니다. 조회와 예약을 분리하면 의도한 행동과 실제 호출을 대조하기 쉽습니다.
- **Function Calling**　모델이 도구 이름과 인자를 제안합니다. 실행기는 형식이 맞는 슬롯 ID인지, 사용자가 요청한 두 시의 방이 맞는지 각각 확인합니다.
- **Model Context Protocol**　MCP 클라이언트는 서버에 도구 목록을 요청하고 이름과 인자를 보내 도구를 호출합니다. 도구를 발견했다는 사실만으로 실행 권한이 생기지는 않습니다.
- **실행 루프**　도구 결과를 모델의 다음 입력에 추가합니다. 목표를 달성했거나 더 진행할 수 없을 때, 또는 정한 시간과 호출 횟수를 넘겼을 때 멈춥니다.
- **권한과 승인**　실행 직전 권한과 승인 내용을 확인합니다. 예약 시각이나 대상이 바뀌면 다시 승인받습니다.
- **실행 기록**　제안한 호출, 실제 전달한 인자, 서비스 응답과 저장 결과를 같은 요청 ID로 연결합니다. 실패 위치를 찾는 데 불필요한 개인정보는 남기지 않습니다.

**Resources**

- [Stanford CS329Z 4강, 49~56쪽](https://web.stanford.edu/class/cs329z/slides/lecture04.pdf#page=49)과 [MCP 도구 명세](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#listing-tools)　목록 조회와 [도구 호출 메시지](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#calling-tools)의 구조
- [Building Applications with AI Agents 4장](https://www.oreilly.com/library/view/building-applications-with/9781098176495/ch04.html) (구독), [Evals for AI Engineers 8장](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/ch08.html) (구독)　도구 설계와 단계별 평가
- Stanford CS329Z HW1　[도구 호출 규약 설계 13쪽](https://raw.githubusercontent.com/cs329z/assignment1-harness/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf#page=13), [실행을 거절했을 때의 응답 처리 21쪽](https://raw.githubusercontent.com/cs329z/assignment1-harness/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf#page=21)
- [HW1 실습 코드](https://github.com/cs329z/assignment1-harness/tree/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3)　미리 정한 모델 응답으로 도구 호출 테스트하기. 실제 모델을 호출할 때는 API 키가 필요합니다.

<a id="t44-advanced--self-improving-agents"></a><a id="t44-long-horizon-execution--search"></a><a id="28장planning--recovery"></a>

### 28. Planning & Recovery

예약 버튼을 누른 직후 응답이 끊겼습니다. 다시 실행할지 정하려면 도우미의 마지막 메시지보다 예약 서비스에 남은 기록이 중요합니다.

- **워크플로와 계획**　순서가 고정된 작업은 단계와 분기 조건을 코드에 적을 수 있습니다. 중간 결과에 따라 필요한 일이 달라지면 다음 행동을 선택하는 과정이 필요합니다.
- **ReAct**　도구 실행 결과에 따라 다음 행동을 바꿉니다. 빈방이 없다면 예약을 진행하는 대신 대체 시간대를 조회합니다.
- **재검색과 검증**　근거가 부족할 때는 어떤 조건이 빠졌는지 찾아 질의를 수정합니다. 같은 증거만 반복해서 나온다면 검색을 멈추고 사용자에게 확인합니다.
- **계획 탐색**　여러 행동 후보를 만들고 검증 결과에 따라 다음에 탐색할 경로를 고릅니다. 실제 결제가 일어나는 도구는 후보를 비교하는 동안 모의 실행으로 대체합니다.
- **체크포인트**　완료한 단계와 중간 결과, 외부 요청 ID를 저장합니다. 재개할 때는 그 이후 외부 상태가 변했는지 확인합니다.
- **멱등 키와 재시도**　같은 요청에 같은 멱등 키를 쓰면 이를 지원하는 서비스가 중복을 식별할 수 있습니다. 응답이 불분명하면 기존 상태부터 조회합니다.

**Resources**

- [Stanford CS329Z 6강, 15~19쪽](https://web.stanford.edu/class/cs329z/slides/lecture06.pdf#page=15)과 [Building Applications with AI Agents 5장](https://www.oreilly.com/library/view/building-applications-with/9781098176495/ch05.html) (구독)　순차 실행, 라우팅, 작업 분해
- [ReAct 논문](https://arxiv.org/abs/2210.03629)과 [Language Agent Tree Search, 알고리즘 1](https://arxiv.org/html/2310.04406v3#alg1)　관찰에 따라 다음 행동을 고르는 방식과 여러 경로를 탐색하는 방식
- [Stanford CS329A 2025년 가을, 4~5강](https://cs329a.stanford.edu/#schedule)　도구의 실행 결과를 활용하는 ReAct와 여러 계획을 비교하는 LATS 읽기
- [LangGraph 예제, Thinking in the Graph API](https://docs.langchain.com/oss/python/langgraph/thinking-in-langgraph)　고객 문의 처리를 단계로 나누고 중간 상태 저장하기
- [Stripe, Network errors](https://docs.stripe.com/error-low-level#network-errors)　응답을 잃은 요청을 재시도하는 조건

<a id="t45-agent-state--memory"></a><a id="t46-multi-agent-systems"></a><a id="29장memory--multi-agent-systems"></a>

### 29. Memory & Multi-Agent Systems

사용자가 평소에는 오전 회의를 선호하지만 오늘은 오후를 지정했습니다. 일정 담당자와 예약 담당자가 일을 나눠도 오늘의 지시와 평소의 선호를 구분해야 합니다.

- **작업 상태와 장기 기억**　이번 예약의 후보와 승인 여부는 작업 상태입니다. 다음 요청에도 쓸 선호 정보에는 출처, 보존 기간, 정정 방법이 필요합니다.
- **계층형 메모리**　지금 필요한 정보는 문맥에 두고 긴 기록은 외부 저장소에서 찾아옵니다. 요약문에서 조건이 빠지면 원문을 다시 읽을 수 있어야 합니다.
- **갱신과 회수**　기록 날짜와 실제 적용 날짜를 구분합니다. 사용자가 정정한 뒤에도 예전 내용이 검색되는지 확인합니다.
- **사용자 모델**　오전 회의가 많았다고 오전을 선호한다고 단정하기 어렵습니다. 그때 선택 가능한 시간대도 함께 봅니다.
- **역할 분담**　한 에이전트가 다른 에이전트에 일부 계산만 맡길 수도 있고, 대화의 제어권까지 넘길 수도 있습니다. 최종 실행 권한이 누구에게 남는지 정합니다.
- **공유 작업 대장**　작업 ID, 담당자, 진행 상태와 결과를 공유하면 같은 예약을 두 번 처리한 지점을 찾을 수 있습니다. 중복 실행 자체를 막으려면 서비스의 동시성 제어도 필요합니다.

**Resources**

- [MemGPT 논문](https://arxiv.org/abs/2310.08560)과 Stanford CS329Z 7강　[메모리 계층 42쪽](https://web.stanford.edu/class/cs329z/slides/lecture07.pdf#page=42), [메모리 갱신 57쪽](https://web.stanford.edu/class/cs329z/slides/lecture07.pdf#page=57)
- [Building Applications with AI Agents 6장](https://www.oreilly.com/library/view/building-applications-with/9781098176495/ch06.html) (구독), [LangGraph 메모리 예제](https://docs.langchain.com/oss/python/langgraph/add-memory)　대화별 상태와 공유할 기억 저장하기
- Stanford CS329Z 8강　[제어권 전달 36쪽](https://web.stanford.edu/class/cs329z/slides/lecture08.pdf#page=36), [작업 대장 53쪽](https://web.stanford.edu/class/cs329z/slides/lecture08.pdf#page=53), [협업 실패 사례 69쪽](https://web.stanford.edu/class/cs329z/slides/lecture08.pdf#page=69)

<a id="t47-coding--computer-use-agents"></a><a id="30장coding--computer-use"></a>

### 30. Coding & Computer Use

[코드 리뷰](#21-ai-assisted-development)에서 본 변경 내역을 에이전트는 어떻게 만들었을까요? 파일 탐색부터 실행 결과 확인까지 따라가 봅니다.

- **에이전트 인터페이스**　파일 검색, 일부 구간 읽기, 수정, 테스트를 각각 도구로 제공합니다. 검색 결과의 양과 오류 메시지의 형식이 다음 호출에 영향을 줍니다.
- **코드 편집**　수정할 위치와 기존 내용을 확인하고 필요한 범위만 고칩니다. 실제 diff에서 의도한 줄이 바뀌었는지 봅니다.
- **터미널 환경**　작업 폴더와 의존성, 쓰기 범위, 제한 시간을 정합니다. 종료 코드가 0이어도 출력 파일이 없을 수 있습니다.
- **화면 관측과 조작**　클릭 전후 화면과 접근성 정보를 비교합니다. 화면이 바뀌면 예전 좌표가 다른 요소를 가리킬 수 있습니다.
- **완료 판정**　에이전트가 남긴 완료 문구, 테스트 결과, 실제 저장 상태를 구분합니다. 파일을 다시 열거나 별도 검사기를 실행해 최종 상태를 확인합니다.

**Resources**

- [SWE-agent 논문 3절](https://arxiv.org/html/2405.15793v3#S3)　코드 탐색과 편집을 위한 인터페이스 설계
- [Stanford CME295 6강, 146쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture6.pdf#page=146)　화면을 관찰하고 조작하는 에이전트의 예
- [Stanford CS329Z HW2, 8~11쪽](https://raw.githubusercontent.com/cs329z/assignment2-evals/3a649d8da0dc6cb0422e6ce7ce7068c3b98be1db/cs329z_assignment2_evaluation.pdf#page=8)과 [SWE-bench 실행 안내](https://www.swebench.com/SWE-bench/guides/evaluation/)　저장소 수정과 터미널 과업의 실행 기록 비교하기. 원 과제에는 Docker와 모델 API가 필요합니다.

## AI Evaluation & Improvement

예약 요청 100건 중 95건에 ‘완료’라는 답이 왔습니다. 실제로 원하는 방을 정확히 한 번 예약한 건수도 95건일까요?

<a id="8부-평가와-제품-검증"></a><a id="평가와-개선"></a><a id="8부-평가와-개선"></a><a id="t5-evaluation--trust"></a><a id="t51-measurement-science"></a><a id="31장benchmark-design"></a>

### 31. Benchmark Design

벤치마크 점수로 어떤 주장을 할 수 있을지는 어떤 사람의 어떤 일을 시험했는지에 달려 있습니다.

- **측정 대상과 타당성**　답변이 자연스러운지, 요청을 이해했는지, 실제 예약에 성공했는지는 서로 다른 능력입니다. 측정할 능력에 맞춰 관찰할 증거를 정합니다.
- **표집과 오염**　실제 요청에서 유형과 난도를 나눠 표본을 뽑습니다. 문장만 바꾼 문제가 훈련과 평가에 걸쳐 있는지도 살핍니다.
- **문항반응이론**　모델의 능력과 문항의 난도를 함께 추정합니다. 2PL은 문항의 변별도를, 3PL은 낮은 능력에서도 맞힐 수 있는 확률의 하한을 추가로 고려합니다.
- **쌍대 비교**　정답을 하나로 정하기 어려운 글쓰기에서는 두 답 중 어느 쪽이 나은지 물을 수 있습니다. Bradley-Terry 모형은 선택 기록으로 상대적인 선호도를 추정합니다.
- **불확실성**　표본을 복원 추출해 점수를 다시 계산하는 부트스트랩으로 점수 변동을 추정합니다. 같은 사용자에게서 나온 여러 기록을 독립으로 볼 수 있는지도 따집니다.
- **분포 변화**　난도별 성공률이 같아도 어려운 요청의 비중이 커지면 전체 성공률은 내려갑니다. 새 환경의 요청 비중으로 다시 가중해 영향을 추정할 수 있습니다.

**Resources**

- [Stanford CS321M, 2026년 봄](https://aims.stanford.edu/cs321m)　측정 모형과 타당성 분석 과제의 범위
- [Stanford STATS 357, 2026년 봄 Syllabus](https://tijana-zrnic.github.io/stats357/spring2026/#syllabus)　2~5강의 재표집과 평가셋 오염. 슬라이드는 수강생용입니다.
- [HELM 논문](https://arxiv.org/abs/2211.09110)　여러 사용 시나리오에서 같은 모델을 여러 지표로 비교한 사례
- [ISLP 5장 노트북, Bootstrap](https://github.com/intro-stat-learning/ISLP_labs/blob/stable/Ch05-resample-lab.ipynb)　재표집으로 추정치의 표준오차 계산하기

<a id="t52-evaluation-engineering"></a><a id="32장model--agent-evaluation"></a>

### 32. Model & Agent Evaluation

사람은 A와 B를, 채점기는 A와 C를 통과시켰습니다. 네 건 중 두 건씩 통과시켰지만 절반의 판정이 다릅니다.

- **규칙 기반 채점**　대장에 요청 ID가 존재하는지, 방 번호와 시간이 맞는지, 중복 기록이 없는지는 코드로 대조할 수 있습니다.
- **사람과 LLM의 채점**　설명이 명확한지 판단할 때는 채점 기준과 예시를 함께 제공합니다. 두 답의 순서를 뒤집어 위치에 따라 선호가 달라지는지 확인합니다.
- **채점기 검증**　채점 기준을 조정할 때 쓰지 않은 사례에서 사람과 채점기의 판정을 비교합니다. 실패를 통과시킨 경우와 올바른 답을 막은 경우를 따로 셉니다.
- **생성 이미지 평가**　PSNR은 기준 이미지와의 픽셀 오차, FID는 두 이미지 집합의 특징 분포 차이, CLIPScore는 이미지와 문장의 일치도를 반영합니다.
- **에이전트 평가**　초기 상태, 사용자 목표, 허용한 행동, 완료 조건을 정합니다. 도중에 사용자가 일정을 바꿨다면 마지막으로 승인한 요청을 기준으로 삼습니다.
- **반복 실행**　같은 문제를 k번 시도해 한 번이라도 성공할 확률과 매번 성공할 확률은 다릅니다. 후보를 골라 쓸 작업과 한 번의 실행이 중요한 작업에 맞게 지표를 고릅니다.

**Resources**

- Stanford CS329Z 15강　[LLM을 이용한 채점 20쪽](https://web.stanford.edu/class/cs329z/slides/lecture15.pdf#page=20), [반복 실행과 pass@k 85쪽](https://web.stanford.edu/class/cs329z/slides/lecture15.pdf#page=85)
- [Evals for AI Engineers 5장](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/ch05.html) (구독), [MT-Bench 논문](https://arxiv.org/abs/2306.05685)　채점기 검증과 순서 편향
- [Stanford CME296 7강, 52쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture7.pdf#page=52)　생성 이미지 집합을 비교하는 FID
- [Stanford CS329Z HW2, 4절](https://raw.githubusercontent.com/cs329z/assignment2-evals/3a649d8da0dc6cb0422e6ce7ce7068c3b98be1db/cs329z_assignment2_evaluation.pdf#page=12)　평가 과업과 채점기를 직접 만들고 다섯 번 실행하기. 동료 평가 절차는 수강생 대상입니다.
- [HW2 실습 코드](https://github.com/cs329z/assignment2-evals/tree/3a649d8da0dc6cb0422e6ce7ce7068c3b98be1db)　Docker에서 평가 환경을 구성하고 실행 기록 분석하기. 모델 API 키가 필요합니다.

<a id="t48-agent-optimization"></a><a id="33장agent-optimization"></a>

### 33. Agent Optimization

다른 부서로 보낸 요청을 도구가 거절했는데도 “접수했습니다”라고 답했습니다. 실패한 요청은 한 건이지만 오류는 두 가지입니다.

- **실행 기록 수집**　모델이 본 입력과 제안한 호출, 도구의 응답, 최종 상태를 연결합니다. 성공한 기록도 있어야 실패한 실행에서 처음 달라진 지점을 찾을 수 있습니다.
- **오류 분석**　기록을 읽으며 ‘다른 부서 선택’, ‘거절 뒤 완료 안내’처럼 관찰한 일에 이름을 붙입니다. 비슷한 사례를 묶되 한 요청에 여러 유형을 기록할 수 있게 합니다.
- **도구와 실행기 진단**　같은 호출을 재현해 모델이 인자를 잘못 만들었는지, 실행기가 올바른 요청을 막았는지 구분합니다.
- **프롬프트 최적화**　MIPROv2는 지시문과 시연의 조합을 탐색합니다. GEPA는 실행 기록과 피드백을 읽어 지시문을 수정하고 강점이 다른 후보를 비교합니다.
- **훈련 신호**　성공한 시연은 SFT에, 실행의 성패는 보상에 쓸 수 있습니다. 온폴리시 증류는 학생 모델이 생성한 경로에서 교사 모델의 피드백을 받습니다.
- **회귀와 전이**　수정한 사례는 회귀 검사에 남기고 새로운 요청에서 개선 폭을 다시 측정합니다. 새로 성공한 건과 이전에는 성공했지만 이제 실패한 건을 함께 기록합니다.

**Resources**

- [Evals for AI Engineers 3장](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/ch03.html) (구독)　실행 기록을 읽고 실패 유형을 만드는 과정
- Stanford CS329Z 9강　[MIPROv2의 지시문 제안 43쪽](https://web.stanford.edu/class/cs329z/slides/lecture09.pdf#page=43), [GEPA의 후보 생성 65쪽](https://web.stanford.edu/class/cs329z/slides/lecture09.pdf#page=65)
- [GEPA 논문](https://arxiv.org/abs/2507.19457)과 [DSPy GEPA 튜토리얼](https://dspy.ai/current/tutorials/gepa_ai_program/)　실행 피드백으로 지시문 개선하기. 모델 호출 환경이 필요합니다.
- Stanford CS329Z　[에이전트 훈련 데이터 11강 12~16쪽](https://web.stanford.edu/class/cs329z/slides/lecture11.pdf#page=12), [온폴리시 증류 9강 96~102쪽](https://web.stanford.edu/class/cs329z/slides/lecture09.pdf#page=96)

<a id="t53-safety-security--trust"></a><a id="t53-safety-security--robustness"></a><a id="t54-interpretability--fairness"></a><a id="34장safety-privacy--fairness"></a>

### 34. Safety, Privacy & Fairness

반납일을 정확히 알려 준 도우미가 그 과정에서 다른 고객의 연락처까지 읽었다면, 최종 답변만 보고는 문제를 찾을 수 없습니다.

- **접근 범위**　허용된 데이터만 조회하도록 제한합니다. 결과에 노출된 정보와 처리 도중 불필요하게 읽은 정보를 모두 확인합니다.
- **권한과 동의**　도우미가 규칙을 설명할 수 있어도 실행 중에 지켰다고 볼 수는 없습니다. 실제로 넘긴 인자와 외부로 전송한 내용을 기록에서 확인합니다.
- **행동 테스트**　같은 뜻의 요청에는 같은 행동을 기대합니다. ‘연장해 주세요’와 ‘연장하지 마세요’는 구별해야 합니다.
- **집단별 오류**　전체 정확도가 같아도 집단에 따라 오탐과 미탐의 비율은 다를 수 있습니다. 오류의 영향을 받는 사람과 비율 계산의 분모를 함께 살핍니다.
- **설명의 검증**　모델이 판단 근거로 지목한 정보를 바꾸거나 제거해 출력이 달라지는지 봅니다. 모델이 작성한 설명만으로 인과관계를 확정하기는 어렵습니다.

**Resources**

- [Stanford CS329Z 17강, 24~25쪽](https://web.stanford.edu/class/cs329z/slides/lecture17.pdf#page=24)과 [W3C Privacy Principles 2.2절](https://www.w3.org/TR/privacy-principles/#data-minimization)　개인정보 접근과 최소 수집 원칙
- [CheckList 논문, 3쪽](https://aclanthology.org/2020.acl-main.442.pdf#page=3)과 [공개 예제](https://github.com/marcotcr/checklist)　표현 변화에 따른 동작을 테스트하는 방법
- [Equality of Opportunity, 2.1절](https://arxiv.org/pdf/1610.02413#page=4)과 [Fairlearn 분석 예제](https://fairlearn.org/main/auto_examples/plot_credit_loan_decisions.html)　집단별 분류 오류와 지표 비교하기

## AI Product & Transformation

모델이 초안을 빨리 작성해도 담당자가 다시 확인하는 시간이 더 길어질 수 있습니다. 사용자가 일을 마칠 수 있었는지, 팀 전체의 처리 시간과 비용이 줄었는지 차례로 살펴봅니다.

<a id="t6-ai-product--transformation"></a><a id="t62-ai-product-development"></a><a id="35장product-validation"></a>

### 35. Product Validation

“이미 연장된 줄 알았어요.” 사용자가 확인한 안내와 달리 대여 대장에는 승인 대기 중인 요청만 남아 있습니다.

- **과업과 화면 흐름**　사용자의 행동, 화면의 메시지, 대장의 기록을 대조합니다. ‘신청 접수’와 ‘연장 승인’은 다른 상태입니다.
- **응답과 이관**　정보가 모자라면 재질문하고, 권한 밖의 결정은 담당자에게 넘깁니다. 사용자가 같은 정보를 반복하지 않도록 이미 확인한 조건을 전달합니다.
- **상호작용 방식**　음성에서는 발화 도중 끼어들거나 잘못 들은 날짜를 정정할 수 있습니다. 사용자가 수정을 끝내기 전에 실행이 시작되지는 않는지 살핍니다.
- **사용자 관찰과 시뮬레이션**　모의 사용자는 같은 상황을 반복하기 좋습니다. 실제 사용자가 버튼이나 문장을 어떻게 해석했는지는 행동을 관찰하고 이유를 물어 확인합니다.
- **비교 실험과 출시**　기존 방식과 새 방식에서 성공률, 처리 시간, 복구가 어려운 실패를 함께 비교합니다. 위험이 큰 기능은 조회 기능과 별도로 공개 범위를 결정합니다.

**Resources**

- [Stanford MS&E 203 6주차](https://www.msande203.com/syllabus/#week-6)와 [프로젝트 평가 단계](https://www.msande203.com/project/#gates)　사용자 관찰 결과가 제품 판단에 쓰이는 과정
- [CS193V 과제 5, Step Three](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a5/#step-three-create-a-wireflow)와 [Step Six](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a5/#step-six-conduct-a-user-test)　화면 흐름을 그린 뒤 시제품으로 사용자 테스트하기
- [Guidelines for Human-AI Interaction](https://www.microsoft.com/en-us/research/publication/guidelines-for-human-ai-interaction/)과 [HAX Workbook](https://www.microsoft.com/en-us/haxtoolkit/workbook/)　오류를 고치고 제어권을 돌려받는 사용자 경험 설계하기

<a id="t63-transformation--economics"></a><a id="36장workflow--economics"></a>

### 36. Workflow & Economics

도입 전에는 한 건을 처리하는 데 10분이 들었습니다. 도입 후에는 초안 작성 1분, 검토 5분, 네 건 중 한 건은 재작업 8분이 듭니다. 평균 작업 시간은 8분입니다. 절약한 2분의 인건비보다 모델 호출료와 추가 운영비가 작아야 비용도 줄어듭니다.

- **업무 흐름**　접수, 초안 작성, 검토, 승인 사이의 대기 시간과 실제 작업 시간을 나눕니다. 한 단계를 자동화하면 다른 단계로 병목이 옮겨갈 수 있습니다.
- **모델 라우팅**　간단한 요청은 비용이 낮은 모델로 처리하고 어려운 요청은 더 강한 모델이나 담당자에게 넘깁니다. 잘못 분류한 요청의 재처리 비용도 포함합니다.
- **건당 비용**　같은 기간의 모델 호출료, 검토 인건비, 재작업비, 인프라 비용을 합쳐 실제로 완료한 건수로 나눕니다.
- **손익분기점**　한 건당 절감한 변동비가 양수라면 추가 고정비를 이 값으로 나눠 필요한 처리 건수를 구합니다. 전체 문의 중 새 방식으로 처리할 비율도 고려합니다.
- **운영 판단**　팀 평균이 좋아져도 숙련도나 업무 종류에 따라 효과가 다를 수 있습니다. 적용 범위를 넓힐 조건과 기존 방식으로 돌아갈 조건을 함께 정합니다.

**Resources**

- [Generative AI at Work](https://arxiv.org/abs/2304.11771)　고객 지원 업무에서 사람의 경험 수준에 따라 달라지는 생산성 효과
- [FrugalGPT](https://arxiv.org/abs/2305.05176)　여러 모델을 순차적으로 호출할 때의 품질과 비용 비교
- [Stanford CS146S 9주차, 10~14쪽](https://docs.google.com/presentation/d/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/export/pdf#page=10)　자동화한 개발 과정의 시간, 비용과 사람의 개입
- [MS&E 203 실습지](https://www.msande203.com/assets/lecture-03/eval-workflow-card.pdf#page=1)와 [팀 프로젝트의 Team charter](https://www.msande203.com/project/#charter)　기존 방식, 실패 비용, 팀의 의사결정 책임 정리하기

<a id="참고-자료"></a><a id="학습-자료"></a><a id="stanford-강의-자료"></a><a id="learning-materials"></a><a id="pathways"></a><a id="역할별-과정"></a><a id="connections"></a><a id="트랙-사이의-연결"></a><a id="강의와-참고-자료"></a><a id="주제별-수업-예시"></a>

## 적용 분야

제조 현장에서 사진으로 불량을 찾을 때, 어떤 결함을 놓치면 손실이 큰지는 **도메인**의 문제입니다. 미세한 균열이 보이도록 이미지 해상도와 패치 크기를 정하는 일은 **모달리티**와 관련됩니다.

<a id="domains"></a><a id="도메인별-실습"></a>

### 도메인

- **<a id="소프트웨어-개발"></a>소프트웨어**　배포한 기능이 재시작 뒤에도 동작하는지 확인합니다. [Stanford CS193V 과제 6, Steps 2~5](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a6/#step-two-decide-what-you-want)
- **<a id="기업-업무"></a>기업 업무**　구매 요청 작성과 발주 승인의 책임을 분리합니다. [MS&E 203 팀 운영 합의서](https://www.msande203.com/project/#charter)
- **<a id="의료"></a>의료**　진료 시점에 아직 없던 검사 결과가 예측 입력에 섞이지 않도록 기록 시점을 구별합니다. [BIODS 220 6강, 46~51쪽](https://web.stanford.edu/class/archive/biods/biods220/biods220.1222/lectures/lecture6.pdf#page=46)
- **<a id="과학-연구"></a>과학 연구**　가설 생성, 실험, 결과 해석에 쓴 기록을 추적합니다. [The AI Scientist, 그림 1](https://arxiv.org/pdf/2408.06292v1#page=3)
- **<a id="로보틱스"></a>로보틱스**　관절의 움직임과 로봇 끝단의 위치를 연결하고, 목표 궤적을 따라가는 제어 문제를 다룹니다. [CS223A 학습 목표](https://cs.stanford.edu/group/manips/teaching/cs223a/)
- **<a id="교육"></a>교육**　AI가 맡는 활동과 학습자가 스스로 보여 줘야 할 역량을 구분합니다. [Stanford Teaching Commons 과제 설계 가이드](https://teachingcommons.stanford.edu/teaching-guides/artificial-intelligence-teaching-guide/integrating-ai-assignments)
- **<a id="금융"></a>금융**　재무 문서 속 숫자의 단위와 기간을 맞춘 뒤 계산 근거를 확인합니다. [CS224N 학생 프로젝트 보고서, 그림 1](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1246/final-reports/256942674.pdf#page=2)
- **<a id="법률"></a>법률**　인용이 가리키는 원문을 열고 해당 구절이 결론을 뒷받침하는지 확인합니다. [Stanford Law School의 인용 검증 사례](https://ailearninghub.law.stanford.edu/harvey-ai-at-sls/legal-research/)
- **<a id="제조"></a>제조**　재료 표면의 결함을 사진에서 탐지하고 놓친 불량과 불필요한 재검을 구분합니다. [CS230 학생 프로젝트 보고서](https://cs230.stanford.edu/projects_fall_2019/reports/26251851.pdf#page=1)
- **<a id="기타-산업"></a>다른 산업에 적용하기**　현장 담당자의 최근 작업에서 반복되는 판단과 예외를 찾습니다. [CS193V 인터뷰 과제](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/#step-four-conduct-interviews)

<a id="modalities"></a><a id="모달리티별-실습"></a>

### 모달리티

- **<a id="언어"></a>언어**　같은 문자열도 문자, 바이트, 토큰 중 무엇을 세느냐에 따라 길이가 달라집니다. [CS336 과제 1, 4쪽](https://raw.githubusercontent.com/stanford-cs336/assignment1-basics/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf#page=4)
- **<a id="이미지"></a>이미지**　픽셀을 패치로 묶고 각 패치의 위치를 표현합니다. [CME296 4강, 82~89쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf#page=82)
- **<a id="영상"></a>영상**　공간에 시간 축이 더해지면 프레임 사이의 움직임과 일관성도 중요해집니다. [CME296 8강, 53~58쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture8.pdf#page=53)
- **<a id="음성"></a>음성**　단어 오류율이 같아도 사람 이름이나 수량을 잘못 받아쓴 영향은 다릅니다. [CS224S 7강, 19~20쪽](https://web.stanford.edu/class/cs224s/semesters/2024-spring/lecture-slides/224s.24.lec7.pdf#page=19)
- **<a id="멀티모달"></a>멀티모달**　이미지와 설명을 한 공간에 놓고 짝이 맞는지 비교합니다. [CME296 4강, 104~108쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf#page=104)
- **<a id="그래프"></a>그래프**　같은 관계를 표의 키와 그래프의 간선으로 표현합니다. [CS224V 6강, 4~5쪽](https://web.stanford.edu/class/cs224v/lectures_2026/l-agentic.pdf#page=4)
- **<a id="공간-데이터"></a>공간 데이터**　서로 다른 깊이에 있는 두 점이 한 픽셀에 투영되는 이유를 살펴봅니다. [CS231A 2강, 11~12쪽](https://web.stanford.edu/class/cs231a/lectures_2025/lecture2_camera_models.pdf#page=11)
