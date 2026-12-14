# AI Engineering Roadmap

<a id="ai-engineering"></a><a id="ai-education-roadmap"></a>

언어 모델은 다음 단어를 어떻게 고를까요? 예약 도우미는 일이 끝났다는 걸 어떻게 확인할까요? 문장을 생성하는 원리부터 서비스의 오류를 찾아 고치는 과정까지, 사례와 강의, 논문과 실습으로 배웁니다.

- **모델 개발**　[데이터를 준비하고 Transformer를 훈련](#ai-models--training)한 뒤 [추론 서버](#ai-systems--inference)의 속도와 비용을 분석합니다.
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

워크숍 준비 사례로 AI에 맡길 일과 사람이 결정할 일을 구분합니다. 이어서 확률과 통계, 신경망 훈련과 경로 탐색을 배웁니다.

<a id="parts"></a><a id="분야별-학습"></a><a id="foundations"></a><a id="f-공통-역량과-기반"></a><a id="1부-ai로-풀-문제와-판단"></a><a id="문제-정의와-판단"></a><a id="1부-문제-정의와-판단"></a><a id="f0-ai-문제-해결과-판단"></a><a id="f01-ai-이해"></a><a id="f03-ai와의-협업"></a><a id="1장prediction--generation"></a>

### 1. Prediction & Generation

지난해 참석률은 75%였습니다. 올해 100명이 신청하자 AI가 초대장에 ‘선착순 75명’이라고 썼습니다. **이 숫자는 무엇을 뜻할까요?**

- **수치 예측**　같은 참석률을 가정하면 75명이 올 것으로 예상됩니다. 정원과 선발 방식은 주최 측이 따로 정합니다.
- **문장 생성**　언어 모델은 다음 토큰의 확률을 계산합니다. ‘선착순’이 자연스럽게 이어져도 실제 조건과 다를 수 있습니다.
- **오류와 불확실성**　계약서에 정원이 100명이라면 ‘정원 75명’은 오류입니다. 정원 항목이 비어 있다면 확인이 필요합니다.
- **작업 위임과 지시문**　“예상 인원은 내부 메모에만 쓰고, 초대장에는 확정된 조건만 넣어 주세요.” 이렇게 요청한 뒤 초안 검토와 수정까지 걸린 시간을 직접 쓸 때와 비교합니다.

> 강의　Stanford [CS229 집값 예측과 회귀](https://cs229.stanford.edu/summer2019/cs229-notes1.pdf#page=1), [CME295 다음 토큰 예측](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf#page=12)<br>
> 실습　Hands-On Large Language Models [문장을 토큰으로 나누고 이어 쓰기](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models/blob/main/chapter01/Chapter%201%20-%20Introduction%20to%20Language%20Models.ipynb)

<a id="f02-문제-정의"></a><a id="t61-opportunity--discovery"></a><a id="2장problem-definition"></a>

### 2. Problem Definition

워크숍 담당자는 “예약 챗봇이 필요하다”고 합니다. 기록에는 **회의실을 고르기까지 네 번 검색했다는 사실**만 남았습니다.

- **증상과 원인**　수용 인원을 찾지 못한 사람과 네 곳의 가격을 비교한 사람은 같은 검색 기록을 남길 수 있습니다.
- **사용자 인터뷰**　“두 번째 검색에서 무엇을 바꾸셨나요?”라고 물으면 첫 검색에서 부족했던 정보를 알 수 있습니다.
- **제약과 가정**　여덟 명이 앉을 수 있어야 합니다. 좌석 수를 표시하면 더 빨리 고를 수 있다는 가정은 따로 검증합니다.
- **비교 기준**　현재 화면, 인원 필터를 넣은 화면, 필터와 챗봇을 함께 제공하는 화면에서 예약 시간을 비교합니다.
- **성공 지표**　원하는 방과 시간이 예약 대장에 남아야 성공입니다. 전체 시도 중 성공한 비율과 예약에 걸린 시간을 함께 봅니다.

> 가이드　Google PAIR [AI가 필요한 문제 구별하기](https://pair.withgoogle.com/chapter/People%20%2B%20AI%20Guidebook%20-%20User%20Needs%20%2B%20Defining%20Success.pdf#page=4), GOV.UK [완료율 계산하기](https://www.gov.uk/service-manual/measuring-success/measuring-completion-rate#calculate-completion-rate)<br>
> 실습　Stanford CS193V 과제 4에서 [최근 경험을 인터뷰하고](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/#step-four-conduct-interviews) [해결할 문제를 한 문장으로 쓰기](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/#step-five-define-a-concrete-problem)

<a id="f04-근거-검증과-판단"></a><a id="3장evidence--verification"></a>

### 3. Evidence & Verification

AI는 ‘좌석 12개에 설치비 포함 20만 원’이라고 답했습니다. 견적서에는 ‘**최대 20명, 대관료 20만 원**’이라고만 적혀 있습니다.

- **주장 분해**　좌석 수, 대관료, 설치비 포함 여부를 따로 적습니다. 하나의 문장 안에서도 확인할 사실은 세 가지입니다.
- **근거 대조**　견적서에서 대관료는 확인됩니다. 최대 수용 인원만으로는 좌석 수나 설치비 포함 여부를 알 수 없습니다.
- **출처 충돌**　다른 견적서에 ‘설치비 별도’가 보이면 지점과 계약 기간부터 맞춰 봅니다. 서로 다른 지점의 가격이라면 두 문서 모두 맞을 수 있습니다.
- **인용과 판단 보류**　각 인용이 해당 주장을 지지하는지, 근거가 빠진 주장은 없는지 확인합니다. 지금 공지할 수 있는 금액은 **대관료 20만 원**입니다. 총액은 업체에 문의해야 합니다.

> 강의　Stanford CS224V [WikiChat의 사실 검증](https://web.stanford.edu/class/cs224v/lectures_2026/l-freetext.pdf#page=31)<br>
> 논문　[FActScore로 문장을 개별 사실로 나누기](https://aclanthology.org/2023.emnlp-main.741.pdf#page=1), [ALCE로 인용의 정확성과 누락 평가하기](https://aclanthology.org/2023.emnlp-main.398.pdf#page=4)<br>
> 데이터　[FEVER](https://fever.ai/dataset/fever.html)에서 근거가 주장을 지지하거나 반박하는 사례와 정보가 부족한 사례 비교하기

<a id="f05-시스템-사고"></a><a id="f06-책임-있는-ai-활용"></a><a id="4장human-oversight"></a>

### 4. Human Oversight

팀장이 대여료 35만 원을 승인한 뒤 수수료 2만 원이 붙었습니다. **37만 원을 결제하려면 누구의 승인이 필요할까요?**

- **최소 권한**　빈방을 조회할 때는 날짜와 인원만 전달합니다. 결제 정보는 예약을 확정하는 단계에서만 필요합니다.
- **승인 범위**　승인한 장소와 시각, 금액을 실행 직전에 대조합니다. 35만 원에 대한 승인을 37만 원 결제에 쓸 수는 없습니다.
- **취소와 복구**　다시 승인을 받아 결제했는데 응답이 끊겼다면 주문 번호로 처리 상태부터 조회합니다. 중복 결제라면 취소할 담당자와 절차가 필요합니다.
- **추천과 결정권**　목록의 첫 번째 후보는 눈에 잘 띄어 클릭이 많을 수 있습니다. 클릭 수로 다음 추천을 훈련하면 노출 순서가 선호로 굳어집니다. 다른 후보도 비교하고 선택을 바꿀 수 있어야 합니다.

> 사례　[τ-bench 항공 예약의 확인 절차](https://arxiv.org/pdf/2406.12045v1#page=17), Google PAIR [잘못된 결정을 되돌리는 방법](https://pair.withgoogle.com/chapter/People%20%2B%20AI%20Guidebook%20-%20Errors%20%2B%20Graceful%20Failure.pdf#page=15)<br>
> 논문　[추천 순서가 다음 추천에 미치는 영향](https://arxiv.org/pdf/1710.11214v2#page=1)<br>
> 실습　Stanford CS329Z HW1 [사람의 승인과 도구 실행 제한 구현하기](https://raw.githubusercontent.com/cs329z/assignment1-harness/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf#page=20)

<a id="tracks"></a><a id="t-전문-트랙"></a><a id="t1t6-분야별-자료"></a><a id="모델-개발"></a><a id="모델이-배우는-원리"></a><a id="2부-모델이-배우는-원리"></a><a id="f1-ai와-계산의-기반"></a><a id="f11-수학과-통계"></a><a id="5장probability--uncertainty"></a>

### 5. Probability & Uncertainty

불량품의 90%를 찾아내는 검사기가 있습니다. **경보가 울린 제품이 불량일 확률**도 90%일까요?

- **조건부확률**　제품 1,000개 중 불량품이 10개이고 그중 9개에서 경보가 울렸습니다. 정상 제품에서도 11개가 경보를 냈다면 전체 경보는 20건입니다.
- **베이즈 규칙**　검사 전 불량률은 1%입니다. 경보가 울렸다는 정보를 반영하면 불량일 확률은 9/20, 즉 **45%입니다.** 경보를 얼마나 믿을지는 원래 불량률과 오탐률에도 달려 있습니다.
- **표본과 신뢰구간**　경보 20건 중 9건과 2,000건 중 900건은 비율이 같습니다. 독립 표본이라면 후자의 신뢰구간이 더 좁습니다.
- **확률 보정**　모델이 불량 확률을 80%라고 예측한 제품만 모아 실제로도 80%가 불량인지 확인합니다.
- **교차엔트로피와 KL 발산**　정답에 낮은 확률을 줄수록 로그 손실이 큽니다. 실제 분포 대신 모델의 예측 분포를 쓸 때 늘어나는 평균 로그 손실이 KL 발산입니다.

> 강의　Stanford CS229 [조건부 분포와 베이즈 규칙](https://cs229.stanford.edu/section/cs229-prob.pdf#page=8)<br>
> 실험　Seeing Theory에서 [사전분포 바꾸기](https://seeing-theory.brown.edu/bayesian-inference/index.html), [표본 크기와 신뢰구간 비교하기](https://seeing-theory.brown.edu/frequentist-inference/index.html)<br>
> 실습　scikit-learn [예측 확률과 실제 비율을 보정 곡선으로 비교하기](https://scikit-learn.org/stable/auto_examples/calibration/plot_compare_calibration.html)

<a id="f15-통계적-학습과-모델-선택"></a><a id="6장statistical-learning"></a>

### 6. Statistical Learning

배송팀은 **지연 시간**을, 고객센터는 **30분 초과 여부**를 예측하려고 합니다. 같은 배송 기록으로도 정답과 평가 기준이 달라집니다.

- **입력과 목표값**　주문별 거리와 물량을 벡터로 나타냅니다. 주문을 행으로 쌓은 행렬에 가중치 벡터를 곱해 점수를 구합니다.
- **회귀와 분류**　회귀에서는 지연 시간을 분 단위로 예측합니다. 분류에서는 30분 초과 확률을 구해 알림 여부를 정합니다.
- **결정 트리와 앙상블**　트리는 거리나 물량에 따라 주문을 나눕니다. 여러 트리의 예측을 평균 내거나 앞선 모델이 남긴 오차를 다음 트리가 줄이게 할 수 있습니다.
- **검증과 과적합**　지난달 주문으로 훈련해 이번 달 주문에서 오차를 잽니다. 훈련 오차만 줄었다면 모델을 단순화하거나 가중치 크기에 페널티를 주는 정규화를 시험합니다.
- **비지도학습**　지연 기록이 없어도 군집화로 비슷한 주문을 묶거나 PCA로 변동을 많이 보존하는 축을 찾을 수 있습니다.

> 도서　[An Introduction to Statistical Learning](https://www.statlearning.com/resources-python) 3~5장 회귀와 검증, 8장 트리, 12장 비지도학습<br>
> 실습　[ISLP 교차 검증 노트북](https://github.com/intro-stat-learning/ISLP_labs/blob/stable/Ch05-resample-lab.ipynb), scikit-learn [모델 복잡도에 따른 과적합 관찰하기](https://scikit-learn.org/stable/auto_examples/model_selection/plot_underfitting_overfitting.html)

<a id="f13-머신러닝과-신경망-기초"></a><a id="f13-신경망과-언어-모델"></a><a id="7장neural-networks--optimization"></a>

### 7. Neural Networks & Optimization

배송 지연을 20분으로 예측했지만 실제로는 35분 늦었습니다. **15분의 오차를 줄이려면 어느 가중치를 얼마나 바꿔야 할까요?**

- **텐서와 순전파**　주문 32건에 특성이 각각 8개라면 입력 텐서의 크기는 32 × 8입니다. 각 층에서 가중치를 곱하고 활성화 함수를 거쳐 주문별 지연 시간을 구합니다.
- **손실과 역전파**　예측과 실제 지연 시간의 차이를 제곱해 평균을 냅니다. 연쇄법칙으로 출력에서 입력 방향으로 거슬러 올라가며 각 가중치에 대한 손실의 기울기를 구합니다.
- **수치 안정성**　softmax는 모든 점수에서 최댓값을 빼도 확률이 같습니다. 이 성질로 지수 계산의 넘침을 막습니다.
- **기울기 검산**　가중치 하나를 기준값에서 조금 늘렸다가 줄입니다. 두 손실의 차이를 두 가중치 값의 차이로 나누면 자동 미분과 비교할 근삿값이 나옵니다.
- **경사하강법과 Adam**　기울기의 반대 방향으로 학습률에 따라 가중치를 갱신합니다. Adam은 기울기와 그 제곱의 이동평균으로 파라미터마다 갱신 폭을 조절합니다.
- **일반화**　훈련 손실이 계속 줄어도 검증 손실이 커지면 중단 시점을 검토합니다.

> 강의　Stanford CS224N [계산 그래프와 역전파](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture03-neuralnets.pdf#page=56)<br>
> 도서　Dive into Deep Learning [다층 퍼셉트론의 행렬 미분](https://d2l.ai/chapter_multilayer-perceptrons/backprop.html)<br>
> 실습　[PyTorch 자동 미분](https://docs.pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html)과 [CS224N 과제 2의 기울기 계산](https://web.stanford.edu/class/cs224n/assignments_w26/a2.pdf#page=7) 비교하기

<a id="f12-알고리즘과-인공지능"></a><a id="8장search--decision-making"></a>

### 8. Search & Decision Making

배송 경로 A는 두 구간에 12분, B는 세 구간에 9분이 걸립니다. **가장 적게 이동하는 길과 가장 빨리 도착하는 길**이 다릅니다.

- **상태 공간**　교차로를 상태로, 도로를 따라 이동하는 일을 행동으로 둡니다. 여러 곳에 배송한다면 같은 교차로에서도 남은 배송지에 따라 다음 선택이 달라집니다.
- **너비 우선 탐색**　큐에 넣은 순서로 탐색하면 구간이 적은 A를 먼저 찾습니다. 구간별 비용이 같다면 비용도 최소입니다.
- **균일 비용 탐색과 A\***　누적 시간 순으로 탐색하면 B를 찾습니다. A*는 남은 시간의 추정치까지 더해 총비용이 작을 것으로 예상되는 경로부터 살핍니다.
- **마르코프 결정 과정**　도로가 막힐 수 있다면 행동별로 다음 상태의 확률과 보상을 정합니다. 정체를 관찰한 뒤 우회할지 결정하는 규칙이 정책입니다.
- **가치와 강화학습**　정책을 따를 때 앞으로 받을 보상의 할인 합을 평균적으로 얼마나 기대할 수 있는지가 상태 가치입니다. 전이 확률을 모르면 배송 경험에서 가치나 정책을 학습할 수 있습니다.

> 강의　UC Berkeley CS188 [경로 탐색](https://inst.eecs.berkeley.edu/~cs188/textbook/search/uninformed.html), [마르코프 결정 과정](https://inst.eecs.berkeley.edu/~cs188/textbook/mdp/markov-decision-processes.html)<br>
> 실습　[CS188 Pacman 프로젝트](https://inst.eecs.berkeley.edu/~cs188/sp25/projects/proj1/)에서 같은 미로에 너비 우선 탐색, 균일 비용 탐색, A* 적용하기

## AI Models & Training

[Stanford CS336 2026년 봄 강의](https://cs336.stanford.edu/#schedule)를 따라 훈련 데이터를 고르고, 토크나이저와 Transformer를 구현한 뒤, 모델이 지시를 따르도록 조정합니다. 이미지와 음성으로 넘어가면 입력을 표현하는 방법과 훈련 목표가 어떻게 달라지는지도 비교합니다.

<a id="모델-설계와-훈련"></a><a id="3부-모델-설계와-훈련"></a><a id="t11-data-lifecycle--quality"></a><a id="9장training-data"></a>

### 9. Training Data

‘장비 반납은 금요일’과 ‘장비 반납은 월요일’은 한 단어만 다릅니다. **중복을 제거하다 개정판까지 지울 수 있습니다.**

- **말뭉치 수집**　원문의 출처와 수집 시점, 이용 조건을 남깁니다. 웹페이지에서 메뉴와 광고를 걷어낸 뒤 반납 기한을 담은 표가 남아 있는지 확인합니다.
- **품질 필터**　깨진 문자와 반복 문구를 걸러냅니다. 필터 전후의 표본을 언어와 문서 유형별로 비교하면 특정 언어나 양식이 과도하게 빠지는지 알 수 있습니다.
- **중복 제거**　해시로 똑같은 줄을 찾고 MinHash로 비슷한 문서를 추립니다. 단어 묶음이 많이 겹쳐도 적용 날짜나 조건이 달라졌다면 두 판본을 구별해야 합니다.
- **데이터 혼합**　토큰 예산이 같아도 코드와 자연어를 뽑는 비율에 따라 모델이 접하는 예시가 달라집니다.
- **평가셋 오염**　시험 문항과 풀이가 훈련 자료에 섞였다면 높은 점수만으로 새로운 문제를 푸는 능력을 판단하기 어렵습니다.

> 논문　[Datasheets for Datasets](https://arxiv.org/abs/1803.09010), [중복 제거가 암기와 평가에 미치는 영향](https://arxiv.org/abs/2107.06499)<br>
> 실습　Hugging Face [대규모 데이터셋 읽기](https://huggingface.co/learn/llm-course/en/chapter5/4), Stanford CS336 과제 4 [중복 문서 탐지하기](https://raw.githubusercontent.com/stanford-cs336/assignment4-data/0555bea66369872d912652debf10b115ca0688c8/cs336_assignment4_data.pdf#page=10)

<a id="t2-models--training"></a><a id="t21-model-architectures"></a><a id="10장language-models--transformers"></a>

### 10. Language Models & Transformers

“장비 반납은” 뒤에 “금요일”이 이어지기까지, **문자열이 토큰으로 바뀌고 토큰마다 점수가 매겨지는 과정**을 따라갑니다.

- **토큰화와 BPE**　자주 이웃하는 기호 쌍을 차례로 합쳐 어휘를 만듭니다. ‘금요일’이 토큰 하나인지 여러 개인지는 어휘와 병합 규칙에 달려 있습니다.
- **임베딩과 위치**　토큰 ID로 임베딩 행렬에서 벡터를 가져옵니다. RoPE는 위치에 따라 쿼리와 키를 회전시켜 두 토큰의 상대적 거리를 점수에 반영합니다.
- **Self-Attention**　쿼리와 키의 유사도로 가중치를 구해 값 벡터를 합칩니다. 인과 마스크는 미래 토큰을 가립니다.
- **Transformer 블록**　Attention이 위치 사이의 정보를 섞고 피드포워드 층이 각 위치의 표현을 바꿉니다. 잔차 연결과 정규화를 거치며 이 계산을 반복합니다.
- **디코딩**　마지막 위치의 표현을 어휘별 점수로 바꿉니다. 온도로 확률이 한곳에 몰리는 정도를 조절하고 top-p로 누적 확률에 따라 후보를 좁혀 다음 토큰을 뽑습니다.
- **구조와 비용**　MHA, GQA, MQA는 쿼리 헤드가 키와 값 헤드를 공유하는 정도가 달라 KV 캐시 크기도 달라집니다. MoE는 토큰마다 일부 전문가만 선택해 계산합니다.

> 논문　[Attention Is All You Need](https://arxiv.org/abs/1706.03762)에서 멀티헤드 Attention과 인코더, 디코더 비교하기<br>
> 도서　[Natural Language Processing with Transformers](https://www.oreilly.com/library/view/natural-language-processing/9781098136789/) 개정판 3장 (구독)<br>
> 실습　Hands-On Large Language Models [층별로 토큰 표현 관찰하기](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models/blob/main/chapter03/Chapter%203%20-%20Looking%20Inside%20LLMs.ipynb)<br>
> 과제　Stanford CS336 과제 1 [BPE 토크나이저 훈련](https://raw.githubusercontent.com/stanford-cs336/assignment1-basics/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf#page=9), [인과적 멀티헤드 Attention 구현](https://raw.githubusercontent.com/stanford-cs336/assignment1-basics/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf#page=26)

<a id="t22-pretraining--optimization"></a><a id="t23-adaptation--alignment"></a><a id="t23-fine-tuning--distillation"></a><a id="t25-alignment--reasoning"></a><a id="11장pretraining--alignment"></a>

### 11. Pretraining & Alignment

“반납 기한이 언제인가요?” 뒤에 비슷한 질문을 하나 더 쓰는 모델도 다음 토큰을 잘 예측할 수 있습니다. **문장을 이어 쓰는 능력과 지시에 답하는 능력**은 훈련에서 어떻게 연결될까요?

- **사전훈련**　토큰 열을 한 칸 밀어 입력과 정답을 만듭니다. 스텝당 토큰 수와 스텝 수를 곱하면 총훈련량이 나옵니다.
- **Scaling Laws**　연산량이 같으면 큰 모델이 볼 수 있는 토큰 수가 줄어듭니다. CS336 과제의 합성 데이터에서 연산량을 6 × 10¹⁸ FLOPs로 고정하면 파라미터 7억 6천만 개일 때 훈련 손실은 5.900, 12억 개일 때는 5.978입니다.
- **지도 미세조정(SFT)**　질문과 모범 답변을 짝지어 답하는 방식을 훈련합니다. 답변 부분에만 손실을 계산하면 질문을 재현하는 데에는 직접 점수를 주지 않습니다.
- **LoRA와 지식 증류**　LoRA는 기존 가중치를 고정하고 두 저랭크 행렬의 곱으로 가중치의 변화량을 학습합니다. 증류는 작은 모델이 교사 모델의 출력 분포나 시연을 배우도록 합니다.
- **선호 정렬**　RLHF에서는 사람의 비교를 바탕으로 보상 모델을 훈련해 정책을 개선할 수 있습니다. DPO는 선택한 답과 거절한 답의 쌍으로 정책을 직접 갱신합니다.
- **보상과 GRPO**　같은 질문에 대한 여러 답을 채점해 그룹 안에서 상대적으로 좋은 답을 강화합니다. 채점기가 요일만 보고 적용 날짜를 무시하면 모델도 그 허점을 이용할 수 있습니다.

> 강의　Stanford CME295 [LoRA의 행렬 분해와 파라미터 수](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf#page=53)<br>
> 논문　[연산 예산에 따른 모델 크기와 훈련량](https://arxiv.org/abs/2203.15556), [Direct Preference Optimization](https://arxiv.org/abs/2305.18290)<br>
> 실습　CS336 과제 3 [IsoFLOPs 곡선 그리기](https://raw.githubusercontent.com/stanford-cs336/assignment3-scaling/236f42ede1beb586a22ef5574affb6dc7086ba37/cs336_assignment3_scaling.pdf#page=2). [공개 합성 데이터](https://raw.githubusercontent.com/stanford-cs336/assignment3-scaling/236f42ede1beb586a22ef5574affb6dc7086ba37/data/isoflops_curves.json)는 수강생용 API 없이 분석할 수 있습니다.<br>
> 과제　CS336 과제 5 [GRPO 훈련 스텝 구현하기](https://raw.githubusercontent.com/stanford-cs336/assignment5-alignment/9aacb4882de65e4788fe0842709bc19386f89ada/cs336_spring2026_assignment5_alignment.pdf#page=22). 전체 실험에는 GPU가 필요합니다.

<a id="f14-수치해석"></a><a id="t26-generative-modeling"></a><a id="12장generative-models"></a>

### 12. Generative Models

‘파란 의자가 놓인 회의실’을 그릴 때 모델마다 **훈련 중 예측하는 값과 새 이미지를 만드는 방법**이 다릅니다.

- **VAE**　이미지를 잠재변수의 분포로 압축하고, 그 분포에서 뽑은 값으로 이미지를 복원합니다. 복원 오차와 잠재분포가 사전분포에서 벗어난 정도를 함께 줄입니다.
- **GAN**　생성자는 이미지를 만들고 판별자는 이를 실제 사진과 구분합니다. 비슷한 결과만 나오는 현상이 모드 붕괴입니다.
- **밀도와 에너지**　Normalizing Flow는 가역 변환이 공간의 부피를 바꾸는 정도로 확률 밀도를 계산합니다. 에너지 기반 모델은 그럴듯한 입력에 낮은 에너지를 주고, 확률을 구할 때 전체 입력 공간에 걸쳐 정규화합니다.
- **확산 모델과 Flow Matching**　DDPM은 이미지에 섞은 잡음을 예측하고 생성할 때 이를 단계별로 줄입니다. Flow Matching은 잡음에서 데이터로 이동하는 속도장을 배워 그 경로를 수치 적분합니다.
- **조건부 생성**　잠재 공간에서 계산하면 처리할 차원을 줄일 수 있습니다. Classifier-free guidance는 문장을 주었을 때와 주지 않았을 때의 예측 차이로 ‘파란 의자’ 같은 조건의 영향력을 조절합니다.

> 강의　Stanford CME296 [확산 모델의 훈련](https://cme296.stanford.edu/slides/spring26-cme296-lecture1.pdf#page=75), [확률 분포의 이동](https://cme296.stanford.edu/slides/spring26-cme296-lecture3.pdf#page=10)<br>
> 논문　[DDPM의 훈련과 샘플링 알고리즘](https://arxiv.org/abs/2006.11239)<br>
> 실습　Hugging Face Diffusers [작은 이미지 데이터셋으로 U-Net 훈련하기](https://huggingface.co/docs/diffusers/en/tutorials/basic_training). GPU 사용을 권장합니다.

<a id="t24-modality-specific-models"></a><a id="13장vision-speech--graphs"></a>

### 13. Vision, Speech & Graphs

회의실 사진으로 좌석을 세고, 영상으로 출입 방향을 파악하고, 음성으로 예약을 받습니다. 입력을 벡터로 바꿀 때 **위치, 시간, 연결 관계** 중 어떤 정보를 남겨야 할까요?

- **Vision Transformer**　이미지를 패치로 나누고 위치 정보를 더해 토큰으로 처리합니다. 패치의 가로와 세로 길이를 각각 절반으로 줄이면 같은 사진에서 패치 수는 네 배가 됩니다.
- **대조 학습과 CLIP**　사진과 알맞은 설명이 다른 쌍보다 가까워지도록 훈련합니다. ‘창가에 의자가 있는 방’이라는 문장으로 사진을 검색할 수 있습니다.
- **전이 학습**　좌석 유형을 분류할 때 특성 추출기를 고정하고 분류기만 훈련한 결과와 전체 모델을 미세조정한 결과를 비교합니다.
- **영상과 음성**　프레임 순서를 뒤집으면 입실이 퇴실로 보입니다. 음성 인식은 시간에 따라 변하는 소리를 단어에 대응시키며, 삽입과 삭제, 대치 횟수의 합을 정답 단어 수로 나눠 단어 오류율을 구합니다.
- **그래프 신경망**　방을 노드로, 방 사이의 통로를 간선으로 둡니다. 각 노드가 이웃의 정보를 모아 표현을 갱신하면 여러 층을 거쳐 멀리 있는 방의 정보도 전달됩니다.

> 강의　Stanford CME296 [이미지와 텍스트의 공동 표현](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf#page=104)<br>
> 논문　[CLIP의 이미지와 텍스트 대조 학습](https://arxiv.org/abs/2103.00020)<br>
> 도서　[Transformers: The Definitive Guide](https://www.oreilly.com/library/view/transformers-the-definitive/9781098167004/) 3~6장 (구독)<br>
> 실습　PyTorch [전이 학습 방식 비교하기](https://docs.pytorch.org/tutorials/beginner/transfer_learning_tutorial.html), PyTorch Geometric [노드와 간선으로 그래프 구성하기](https://pytorch-geometric.readthedocs.io/en/latest/get_started/introduction.html)

## AI Systems & Inference

모델을 훈련할 때는 한 스텝에 걸린 시간을, 서비스할 때는 사용자가 첫 토큰을 받기까지의 시간을 잽니다. 연산과 메모리, 장치 간 통신 중 어디서 시간이 걸리는지 찾고, 속도를 높인 뒤에도 품질과 비용이 목표에 맞는지 확인합니다.

<a id="ai-시스템과-추론"></a><a id="4부-ai-시스템과-추론"></a><a id="t3-ai-systems--inference"></a><a id="t31-compute--training-systems"></a><a id="t33-kernels--compression"></a><a id="t33-gpu-kernels--compilers"></a><a id="14장gpu-systems--distributed-training"></a>

### 14. GPU Systems & Distributed Training

한 스텝에 연산 60ms와 통신 대기 40ms가 걸립니다. GPU를 늘려 연산만 두 배 빨라지면 **한 스텝은 70ms**입니다.

- **프로파일링**　최초 컴파일 시간을 떼어 내고, 반복 실행 중 연산과 메모리 복사, 통신이 겹치는 구간을 찾습니다.
- **Roofline 모델**　연산량을 최대 연산 성능으로, 전송량을 메모리 대역폭으로 나눕니다. 큰 값이 실행 시간의 하한입니다.
- **메모리 접근과 커널 융합**　연속된 주소를 함께 읽도록 텐서를 배치합니다. 여러 연산을 한 커널로 합치면 중간 결과를 쓰고 다시 읽는 비용이 줄어듭니다.
- **FlashAttention**　Attention을 블록별로 계산하며 softmax에 필요한 통계량을 갱신합니다. 전체 점수 행렬을 GPU 고대역폭 메모리에 저장할 필요가 없습니다.
- **병렬 훈련**　데이터 병렬은 배치를, 텐서 병렬은 층 내부의 연산을, 파이프라인 병렬은 층을 장치별로 나눕니다. 데이터 병렬에서는 준비된 기울기부터 전송해 나머지 역전파와 통신을 동시에 진행할 수 있습니다.
- **중단 후 복구**　체크포인트에 모델 가중치와 옵티마이저 상태, 마지막으로 읽은 데이터 위치를 함께 저장합니다.

> 교재　How to Scale Your Model [연산 집약도와 대역폭으로 병목 찾기](https://jax-ml.github.io/scaling-book/roofline/)<br>
> 논문　[FlashAttention의 블록 단위 계산](https://arxiv.org/abs/2205.14135)<br>
> 과제　Stanford CS336 과제 2 [FlashAttention 커널 구현](https://raw.githubusercontent.com/stanford-cs336/assignment2-systems/14e12255ce2f3ef010da1acd844be8aeceaf542d/cs336_assignment2_systems.pdf#page=26), [DDP 통신과 역전파 겹치기](https://raw.githubusercontent.com/stanford-cs336/assignment2-systems/14e12255ce2f3ef010da1acd844be8aeceaf542d/cs336_assignment2_systems.pdf#page=35). 분산 실험에는 여러 GPU가 필요합니다.

<a id="t35-quantization--model-compression"></a><a id="15장quantization--compression"></a>

### 15. Quantization & Compression

70억 개의 가중치를 16비트로 저장하면 14GB, 4비트로 저장하면 3.5GB입니다. **서버 메모리 사용량**에는 변환 계수와 실행 중인 요청의 캐시도 포함됩니다.

- **양자화**　4비트는 값 16개를 구분합니다. 표현 범위가 넓으면 서로 다른 가중치가 같은 값으로 반올림될 수 있습니다.
- **그룹 크기와 이상치**　큰 값 하나가 전체 범위를 넓히면 가중치를 여러 그룹으로 나눠 범위를 따로 정합니다. 그룹이 많아지면 저장할 계수도 늘어납니다.
- **혼합 정밀도**　오차에 민감한 채널이나 연산에는 높은 정밀도를 유지합니다. 낮은 정밀도에서 속도가 얼마나 빨라지는지는 장치와 커널에 따라 달라집니다.
- **희소성**　0인 가중치를 생략하면 남은 값의 위치를 기록해야 합니다. 커널이 해당 패턴을 활용해야 계산량도 줄어듭니다.
- **압축 효과**　같은 입력과 동시 요청 수에서 원본과 압축 모델의 답변 품질, 최대 메모리 사용량, 첫 토큰 지연을 비교합니다.

> 강의　Stanford CS349E [저정밀 연산과 희소 모델 읽을거리](https://cs349e.github.io/)<br>
> 논문　[QLoRA](https://arxiv.org/abs/2305.14314)에서 양자화한 모델과 훈련할 어댑터를 결합하는 방법<br>
> 실습　Hugging Face [양자화 가이드](https://huggingface.co/docs/transformers/quantization/concept_guide), [bitsandbytes로 8비트와 4비트 모델 불러오기](https://huggingface.co/docs/transformers/en/quantization/bitsandbytes)

<a id="t32-serving--decoding"></a><a id="16장inference--serving"></a>

### 16. Inference & Serving

서버의 초당 생성량은 늘었는데 첫 답변은 늦어졌습니다. 요청 한 건을 따라가면 **처리량과 지연**이 엇갈린 이유가 보입니다.

- **대기와 Prefill**　서버는 대기열에서 요청을 꺼내 입력 토큰을 한꺼번에 처리합니다. 첫 토큰 지연에는 대기 시간도 포함됩니다.
- **Decode와 KV 캐시**　다음 토큰을 생성할 때 앞 토큰의 키와 값을 재사용합니다. 대화가 길고 동시에 처리하는 요청이 많을수록 캐시에 필요한 메모리가 늘어납니다.
- **연속 배치**　먼저 끝난 요청의 자리에 새 요청을 넣습니다. 긴 답변이 끝날 때까지 다른 요청이 기다리는 시간을 줄일 수 있습니다.
- **분산 추론**　모델을 여러 벌 복제하면 요청을 나눠 받습니다. 모델 하나를 여러 장치에 나누면 더 큰 모델을 실행할 수 있지만 장치 간 통신이 필요합니다.
- **Speculative Decoding**　작은 모델이 여러 토큰을 제안하고 큰 모델이 한 번에 검증합니다. 수락률이 낮으면 제안 비용이 절약한 시간을 넘어섭니다.
- **성능 측정**　입력 길이와 동시 요청 수를 따로 바꿔 첫 토큰 지연, 이후 토큰 사이의 간격, 서버 전체의 초당 토큰 수를 기록합니다.

> 교재　How to Scale Your Model [입력 처리와 생성 비용 계산](https://jax-ml.github.io/scaling-book/inference/), [AI Systems Performance Engineering](https://www.oreilly.com/library/view/ai-systems-performance/9798341627772/ch15.html) 15장 (구독)<br>
> 논문　[PagedAttention의 KV 캐시 할당 방식](https://arxiv.org/abs/2309.06180)<br>
> 실습　[vLLM 벤치마크](https://docs.vllm.ai/en/latest/cli/bench/serve/)로 실행 중인 추론 서버의 지연과 처리량 측정하기

<a id="t34-infrastructure--operations"></a><a id="17장reliability--cost"></a>

### 17. Reliability & Cost

서버 세 대가 각각 초당 12건을 처리합니다. 초당 30건이 들어올 때 한 대가 멈추면 **1분에 360건이 밀립니다.**

- **용량 계획**　서버가 복구돼도 매초 새로 들어오는 30건을 빼면 6건을 더 처리할 수 있습니다. 요청을 버리거나 재시도하지 않는다면 밀린 작업을 비우는 데 1분이 더 걸립니다.
- **SLI와 SLO**　‘2초 안에 유효한 답을 받은 요청의 비율’이 지표라면 한 달간 99% 이상을 유지하는 것이 목표입니다.
- **오류 예산**　월 10만 건 중 지연이나 오류를 허용하는 한도는 1,000건입니다. 예산 소진 속도에 따라 경보를 설정합니다.
- **부하 제어와 복구**　대기열 길이를 제한하고 재시도 간격을 늘립니다. 복구 직후 새 요청과 재시도가 겹치는지도 살핍니다.
- **추론 단가**　유휴 시간을 포함한 서버 운영비나 재시도까지 포함한 API 호출료를 성공한 요청 수로 나눕니다.

> 교재　Google SRE [서비스 목표 정하기](https://sre.google/workbook/implementing-slos/), [오류 예산으로 경보 설정하기](https://sre.google/workbook/alerting-on-slos/), [장애 대응과 인계](https://sre.google/sre-book/managing-incidents/)<br>
> 사례　[게임 서비스의 SLO 문서](https://sre.google/workbook/slo-document/)에서 성공률과 응답 속도의 분모 비교하기

## Agentic Software Engineering

장비 대여 서비스에서 중복 예약과 승인 오류를 고칩니다. 결함을 재현하고 올바른 동작을 테스트로 남겨 두면, 코딩 에이전트에 변경을 맡긴 뒤에도 결과를 독립적으로 검토할 수 있습니다.

<a id="서비스-개발"></a><a id="소프트웨어와-데이터"></a><a id="5부-소프트웨어와-데이터"></a><a id="f2-소프트웨어-엔지니어링"></a><a id="f21-프로그래밍-기초"></a><a id="18장reproducible-programs"></a>

### 18. Reproducible Programs

대여 기록을 집계했더니 한 사람은 101건, 다른 사람은 100건이 나왔습니다. **어느 요청이 한 번 더 집계됐는지** 찾으려면 입력과 실행 조건부터 맞춰야 합니다.

- **자료구조와 중복**　같은 요청 ID가 두 번 나타나면 리스트에는 두 행이 남습니다. ID를 키로 쓰는 딕셔너리에 새 값을 대입하면 이전 기록을 덮어씁니다.
- **함수와 입력 검사**　같은 대여 건의 상태 변경과 단순 중복을 구별합니다. ID가 빠진 행을 처리하는 규칙과 금액을 합산하는 계산을 별도 함수로 나눕니다.
- **버전 관리**　Git으로 집계 규칙이 바뀐 커밋을 찾습니다. 당시에 쓴 입력 파일도 버전이나 해시로 식별합니다.
- **실행 환경**　Python과 라이브러리 버전, 설정과 명령을 맞춥니다. 필요한 경우 난수 시드와 실행 장치도 기록합니다.

> 기초　Python [자료구조](https://docs.python.org/ko/3/tutorial/datastructures.html), [가상 환경과 패키지](https://docs.python.org/ko/3/tutorial/venv.html), Pro Git [변경 내역 확인하기](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository)<br>
> 논문　[Good Enough Practices in Scientific Computing](https://arxiv.org/abs/1609.00037)에서 데이터와 분석 코드 관리하기<br>
> 실습　Software Carpentry [작업 파일, 스테이징 영역, 커밋 비교하기](https://swcarpentry.github.io/git-novice/04-changes.html)

<a id="f22-소프트웨어-아키텍처와-설계"></a><a id="f23-요구사항과-명세"></a><a id="19장software-design--access-control"></a>

### 19. Software Design & Access Control

남은 장비 한 대를 두 사람이 동시에 빌리려 합니다. 두 화면에 모두 ‘재고 있음’이 표시돼도 **대여에 성공하는 사람은 한 명**이어야 합니다.

- **수용 조건**　두 요청을 처리한 뒤 성공 응답 한 건, 대여 기록 한 건, 남은 재고 0개가 서로 일치해야 합니다.
- **인터페이스 계약**　재고가 0개일 때와 조회가 실패했을 때의 응답을 구분합니다. 그래야 화면에서 품절을 알릴지 재시도를 안내할지 결정할 수 있습니다.
- **인증과 인가**　로그인한 사용자를 식별하고, 해당 장비를 빌리거나 기존 대여를 취소할 권한이 있는지 서버에서 확인합니다.
- **트랜잭션**　재고 차감과 대여 기록 저장을 한 단위로 묶습니다. 저장에 실패하면 재고 차감도 취소합니다.
- **동시성 제어**　두 요청이 동시에 재고 1개를 읽을 수 있습니다. 차감 시점에 재고가 남은 경우에만 갱신하고, 갱신에 성공한 요청만 대여를 확정합니다.

> 도서　[Agentic Engineering](https://www.oreilly.com/library/view/agentic-engineering/0642572392291/ch05.html) 5장, 명세와 검증 조건 (출간 전 구독판)<br>
> 예제　PostgreSQL [여러 변경을 함께 확정하거나 취소하기](https://www.postgresql.org/docs/current/tutorial-transactions.html)<br>
> 실습　Stanford CS193V 과제 9 [웹 앱에 데이터베이스 연결하기](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a9/#step-four-sign-up-for-neon). Neon 계정이 필요합니다.

<a id="f26-테스트와-검증"></a><a id="f27-코드-리뷰와-품질"></a><a id="f28-devops와-cicd"></a><a id="20장testing--delivery"></a>

### 20. Testing & Delivery

대여료가 **5만 원 이하**면 자동 승인하는데 50,000원짜리 요청이 거절됐습니다. 코드에 ‘미만’으로 적힌 결함은 49,999원과 50,001원만 시험하면 드러나지 않습니다.

- **단위 테스트**　세 금액을 승인 함수에 넣습니다. 명세대로라면 결과는 차례로 자동 승인, 자동 승인, 담당자 검토입니다.
- **통합 테스트**　서버의 승인 응답과 대여 대장, 화면의 상태를 대조합니다. 서버가 재시작해도 기록이 남아야 합니다.
- **회귀 테스트**　50,000원에서 실패하는 검사를 먼저 남깁니다. 코드를 고친 뒤 같은 검사가 통과하는지 확인합니다.
- **정적 분석과 정형 검증**　정적 분석은 실행 전에 결함 후보를 찾습니다. 정형 검증은 명시한 가정과 모델에서 승인 규칙 같은 속성이 항상 성립하는지 따집니다.
- **지속적 통합과 배포**　커밋마다 격리된 환경에서 검사하고 일부 요청부터 새 버전으로 보냅니다. 롤백에 대비해 이전 버전이 새 기록을 읽을 수 있는지도 확인합니다.

> 해설　[The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html)에서 단위 테스트와 통합 테스트의 경계 읽기<br>
> 실습　[pytest로 경계값 검사하기](https://docs.pytest.org/en/stable/how-to/parametrize.html), [GitHub Actions에서 자동 실행하기](https://docs.github.com/en/actions/tutorials/build-and-test-code/python)<br>
> 과제　Stanford CS193V 과제 8 [배포한 주소에서 앱 검증하기](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a8/). Vercel 계정이 필요합니다.

<a id="f24-ai-기반-개발"></a><a id="f25-코딩-에이전트-활용"></a><a id="f29-개발-자동화와-피드백"></a><a id="21장ai-assisted-development"></a>

### 21. AI-Assisted Development

코딩 에이전트가 50,000원의 기대값을 ‘담당자 검토’로 바꿨습니다. **테스트는 통과했지만 승인 오류는 남았습니다.**

- **위임 범위**　재현과 원인 조사, 구현을 나눕니다. 승인 정책과 기존 테스트의 기대값을 바꾸려면 사람이 먼저 검토하도록 정합니다.
- **저장소 문맥**　빌드 명령과 공통 규칙은 AGENTS.md에 둡니다. 요청에는 ‘5만 원 이하’라는 명세와 실패한 입력을 붙입니다.
- **실행 루프와 훅**　테스트 결과가 다음 행동의 입력이 됩니다. 매번 필요한 검사는 도구 실행 전후에 훅으로 연결합니다.
- **권한과 병렬 작업**　수정과 병합 권한을 분리합니다. 동시에 맡긴 변경은 별도 공간에서 작업하고 합친 뒤 다시 검사합니다.
- **코드 리뷰**　명세와 코드, 테스트의 변경 내역을 대조합니다. 원래의 50,000원 검사를 수정된 코드에 실행하면 결함이 실제로 해결됐는지 알 수 있습니다.

> 도서　Agentic Engineering [작업 문맥 설정](https://www.oreilly.com/library/view/agentic-engineering/0642572392291/ch04.html), [코드 리뷰와 품질 검사](https://www.oreilly.com/library/view/agentic-engineering/0642572392291/ch13.html) (출간 전 구독판)<br>
> 논문　[AI 도구가 개발 시간에 미친 영향을 측정한 통제 실험](https://arxiv.org/abs/2302.06590)<br>
> 과제　Stanford CS146S [저장소 지침 작성하기](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week4/assignment.md), [세 저장소의 준비 상태 비교하기](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week5/assignment.md). 비교 과제는 Factory를 사용합니다.

## AI Applications & Agents

교통비 도우미가 질문에 답하려면 지출일에 맞는 규정을 찾아야 합니다. 예약을 맡기려면 권한 확인과 중복 방지도 필요합니다. [Stanford CS329Z 2026년 가을 강의](https://cs329z.stanford.edu/#schedule)에서 검색과 도구 호출, 에이전트 평가로 이어지는 과정을 볼 수 있습니다.

<a id="t1-data--knowledge"></a><a id="t12-storage--pipelines"></a><a id="22장data-pipelines--lineage"></a>

### 22. Data Pipelines & Lineage

심야 교통비 한도가 6월에 5만 원에서 7만 원으로 올랐습니다. 7월에도 구판이 보이면 **개정판이 거친 경로**를 추적합니다.

- **수집과 변환**　개정판 원본에 7만 원이 있는지, 추출된 텍스트에도 금액이 남았는지 대조합니다. 표를 읽는 코드가 문제라면 저장해 둔 원문에서 변환만 다시 실행합니다.
- **문서 ID와 버전**　같은 규정의 두 판본에 공통 문서 ID를 부여하고 버전과 조항 번호를 따로 둡니다. 검색 결과만으로도 인용한 원문을 찾을 수 있습니다.
- **데이터 계보**　수집한 파일에서 추출 작업을 거쳐 검색 색인이 만들어지기까지 각 실행의 입력과 출력을 기록합니다. 색인이 구판을 사용한 시점을 찾는 단서입니다.
- **멱등성과 재처리**　같은 판본을 두 번 처리해도 검색 결과에 같은 조항이 중복되지 않게 합니다. 삭제된 문단이 최신 색인에 남지 않는지도 확인합니다.
- **유효 기간**　7월에 물어도 지출일이 5월이면 구판이 필요합니다. 수집일과 시행일을 구분해 지출일에 유효한 판본을 고릅니다.

> 논문　[Datasheets for Datasets](https://arxiv.org/abs/1803.09010)에서 변경 이력과 관리 책임을 기록하는 항목 읽기<br>
> 실습　OpenLineage [객체 모델](https://openlineage.io/docs/spec/object-model/)을 보고 [Docker로 작업과 데이터셋 연결하기](https://openlineage.io/getting-started/)<br>
> 예제　Apache Airflow [수집, 변환, 적재의 의존성과 재시도 설정하기](https://airflow.apache.org/docs/apache-airflow/stable/tutorial/taskflow.html)

<a id="검색과-근거-기반-응답"></a><a id="6부-검색과-근거-기반-응답"></a><a id="t4-applications--agents"></a><a id="t41-ai-application-engineering"></a><a id="23장model-apis"></a>

### 23. Model APIs

교통비 도우미가 ‘7만 원’을 읽고 금액을 `7`로 반환했습니다. JSON 검사도 통과했습니다. **숫자 형식은 맞지만 단위가 빠졌습니다.**

- **요청과 생성 설정**　지출일과 금액 단위를 명시합니다. 결과를 비교할 때는 모델 버전, 메시지 역할과 생성 설정도 대조합니다.
- **지시와 자료**　앱의 지시와 검색한 규정을 구분합니다. 문서 속 명령문이 권한을 바꾸지 않도록 코드에서 권한을 검사합니다.
- **구조화된 출력**　JSON Schema로 필수 필드와 자료형, 허용 통화를 검사합니다. `amount_krw`가 정수여도 원문의 ‘7만 원’을 `70000`으로 환산했는지는 따로 대조해야 합니다.
- **문맥 예산**　지시문과 대화, 검색 결과와 도구 응답은 입력 공간을 나눠 씁니다. 요약해도 지출일과 단위, 승인 조건은 남깁니다.
- **스트리밍과 재시도**　응답 조각을 화면에 보여 주는 시점과 정산을 실행할 시점을 분리합니다. 전송이 끊기면 이미 처리된 요청인지 확인한 뒤 다시 보냅니다.

> 강의　Stanford CS329Z [모델에 전달할 문맥과 지시문](https://web.stanford.edu/class/cs329z/slides/lecture02.pdf#page=162)<br>
> 도서　[AI Engineering](https://www.oreilly.com/library/view/ai-engineering/9781098166298/ch05.html) 5장, 프롬프트 설계 (구독)<br>
> 명세　[JSON Schema의 객체와 필수 필드](https://json-schema.org/understanding-json-schema/reference/object), [RFC 9110의 멱등성과 재시도](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2)<br>
> 실습　[Pydantic으로 입력 검증하기](https://docs.pydantic.dev/latest/concepts/models/), Stanford CS329Z HW1 [대화 문맥 압축하기](https://raw.githubusercontent.com/cs329z/assignment1-harness/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf#page=19)

<a id="t13-retrieval--knowledge"></a><a id="t13-information-retrieval"></a><a id="24장information-retrieval"></a>

### 24. Information Retrieval

직원은 ‘**심야 택시비**’를 입력했는데 필요한 규정의 제목은 ‘**야간 귀가 교통비**’입니다. 검색어가 그대로 들어간 공지와 표현이 다른 규정을 함께 찾으려면 어떻게 해야 할까요?

- **문서 분할과 역색인**　문서를 조항별로 나누고 단어마다 등장한 조항과 위치를 기록합니다. 예외 조항이 어느 규정에 속하는지 알 수 있도록 제목을 함께 남깁니다.
- **BM25**　적은 수의 문서에 등장하는 단어에 높은 가중치를 줍니다. 같은 단어가 한 문서에서 반복될수록 추가 점수는 작아지고, 문서 길이도 점수에 반영됩니다.
- **밀집 검색(Dense Retrieval)**　질문과 조항을 벡터로 바꿉니다. 의미가 가까우면 ‘심야’로 ‘야간’을 찾을 수 있습니다.
- **HNSW**　벡터의 이웃 관계를 여러 층의 그래프로 만듭니다. 상위 층에서 넓게 이동하고 하위 층에서 가까운 후보를 좁힙니다. 덜 탐색하면 실제 최근접 이웃을 놓칠 수 있습니다.
- **재순위화**　후보마다 질문과 본문을 함께 읽어 순위를 다시 매깁니다. 예외 규정이 4위라면 5건을 넘길 때는 살릴 수 있지만 3건만 넘기면 기회가 없습니다.
- **검색 평가**　관련 문서가 총 4건이고 상위 5건에 그중 3건이 들었다면 Precision@5는 3/5, Recall@5는 3/4입니다.

> 강의　Stanford CS329Z [문서 분할](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=24), [BM25 수식](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=41), [재순위화](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=50), [검색 지표](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=45)<br>
> 논문　[HNSW의 그래프 탐색 방식](https://arxiv.org/abs/1603.09320)<br>
> 실습　[multilingual-e5로 검색 벡터 만들기](https://huggingface.co/intfloat/multilingual-e5-small/blob/614241f622f53c4eeff9890bdc4f31cfecc418b3/README.md#usage), Hands-On Large Language Models [재순위화 전후 비교하기](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models/blob/main/chapter08/Chapter%208%20-%20Semantic%20Search.ipynb)<br>
> 과제　Stanford CS329Z HW1 [역색인과 BM25 검색 함수 구현하기](https://raw.githubusercontent.com/cs329z/assignment1-harness/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf#page=8)

<a id="t42-knowledge-applications"></a><a id="25장retrieval-augmented-generation"></a>

### 25. Retrieval-Augmented Generation

검색 결과에는 ‘6월부터 한도 7만 원’인 개정판이 있습니다. 그런데 도우미는 7월 한도가 5만 원이라고 답했습니다. **검색 결과와 모델에 전달한 구절**을 비교하면 고칠 곳이 보입니다.

- **하이브리드 검색**　규정 번호는 키워드 검색으로, 표현이 다른 예외 조항은 벡터 검색으로 찾습니다. Reciprocal Rank Fusion은 각 목록에서 문서가 차지한 순위를 이용해 결과를 합칩니다.
- **근거 선택**　열람 권한과 지출일, 적용 대상을 확인합니다. 점수가 높은 구판도 7월 지출에 적용할 수 없다면 제외합니다.
- **문맥 구성**　한도와 예외 조항에 출처와 버전을 붙여 함께 전달합니다. 입력 길이를 맞추느라 잘린 조항은 무엇인지 기록합니다.
- **근거에 충실한 생성**　답변의 금액과 조건이 인용한 구절에서 나오는지 대조합니다. 7만 원을 맞혔어도 5만 원이라고 적힌 구판을 인용했다면 근거가 틀렸습니다.
- **실패 분석**　개정판이 후보에도 없으면 검색을, 후보에는 있지만 입력에서 빠졌다면 문맥 구성을 살핍니다. 입력에 정확한 조항이 있는데도 틀렸을 때는 모델이 그 조항을 어떻게 해석했는지 확인합니다.

> 강의　Stanford CS329Z [검색 순위 결합](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=49), [RAG 실패 유형](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=63)<br>
> 논문　[RAG의 검색과 생성 구조](https://arxiv.org/abs/2005.11401), [RAGAS의 검색 품질과 답변 충실도 평가](https://arxiv.org/abs/2309.15217)<br>
> 도서　[Evals for AI Engineers](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/ch07.html) 7장, RAG 평가 (구독)<br>
> 실습　Hugging Face Cookbook [분할과 재순위화 조건 바꾸기](https://huggingface.co/learn/cookbook/en/advanced_rag). 일부 평가에는 API가 필요합니다.

<a id="t14-knowledge-representation--querying"></a><a id="26장structured-data--knowledge-graphs"></a>

### 26. Structured Data & Knowledge Graphs

직원이 7월 1일에 팀을 옮겼습니다. 6월 30일과 7월 2일의 택시비를 한 번에 청구하면 **각 영수증에 어느 팀의 규정을 적용할까요?**

- **개체 식별**　동명이인은 직원 ID로 구분합니다. 인사 시스템과 정산 시스템의 ID가 다르면 같은 직원을 가리키는 키를 연결합니다.
- **관계와 방향**　직원과 팀의 소속 관계에 시작일과 종료일을 둡니다. 현재 소속만 저장했다면 6월의 팀을 복원하기 어렵습니다.
- **그래프 질의**　직원에서 지출일 당시 소속 팀으로, 팀에서 적용 규정으로 연결을 따라갑니다. 같은 규정으로 이어지는 경로도 여러 개일 수 있습니다.
- **표와 텍스트**　날짜와 합계는 표에서 계산하고 ‘대중교통 운행 종료 후’ 같은 예외는 해당 판본의 조항에서 읽습니다.
- **조인과 집계**　영수증 한 건에 관련 조항이 두 개면 조인 결과는 두 행입니다. 이대로 합산하면 3만 원이 6만 원이 되므로 지출 ID별로 금액을 한 번씩만 셉니다.

> 강의　Stanford CS224V [개체와 관계를 그래프 질의로 표현하기](https://web.stanford.edu/class/cs224v/lectures_2026/l-agentic.pdf#page=13), [표와 텍스트를 함께 조회하기](https://web.stanford.edu/class/cs224v/lectures_2026/l-new-suql.pdf#page=16)<br>
> 논문　[SUQL의 정형 데이터와 자유 형식 텍스트 결합](https://arxiv.org/abs/2311.09818)<br>
> 실습　[PostgreSQL 조인](https://www.postgresql.org/docs/current/tutorial-join.html), [Wikidata SPARQL 튜토리얼](https://www.wikidata.org/wiki/Wikidata:SPARQL_tutorial)

<a id="에이전트-설계와-실행"></a><a id="7부-에이전트-설계와-실행"></a><a id="t43-agent-systems"></a><a id="27장tool-use--execution"></a>

### 27. Tool Use & Execution

“두 시에 빈방이 있나요?”는 **조회**입니다. “그 방을 예약해 주세요”는 **예약 대장을 바꾸는 요청**입니다.

- **도구 명세**　조회와 예약을 별도 도구로 정의합니다. 이름과 설명, 필수 인자, 반환값, 실행하면 바뀌는 상태를 적습니다.
- **Function Calling**　실행기는 모델이 제안한 도구와 인자를 점검합니다. 슬롯 ID 형식과 실제 방, 예약 시각을 각각 확인합니다.
- **Model Context Protocol**　MCP 클라이언트는 서버에 도구 목록을 요청하고 이름과 인자를 보내 도구를 호출합니다. 목록에 보이는 도구도 실행 권한이 따로 필요합니다.
- **권한과 승인**　서버는 사용자의 예약 권한을 검사하고 실행 직전에 승인받은 방과 시각을 대조합니다. 두 시가 매진됐다고 세 시 방을 대신 예약할 수는 없습니다.
- **실행 루프**　도구 응답을 다음 입력에 넣습니다. 예약이 확정되면 종료하고, 대안에 대한 동의가 필요하면 사용자에게 묻습니다. 시간과 호출 횟수에도 상한을 둡니다.
- **실행 기록**　제안한 호출과 실제 인자, 응답과 저장 결과를 요청 ID로 묶습니다. 불필요한 개인정보는 남기지 않습니다.

> 강의　Stanford CS329Z [도구 호출의 구조](https://web.stanford.edu/class/cs329z/slides/lecture04.pdf#page=49)<br>
> 명세　MCP [도구 목록 조회](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#listing-tools), [호출 메시지](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#calling-tools)<br>
> 도서　[Building Applications with AI Agents](https://www.oreilly.com/library/view/building-applications-with/9781098176495/ch04.html) 4장, [Evals for AI Engineers](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/ch08.html) 8장 (구독)<br>
> 과제　CS329Z HW1 [호출 규약 설계](https://raw.githubusercontent.com/cs329z/assignment1-harness/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf#page=13), [승인 거절 처리](https://raw.githubusercontent.com/cs329z/assignment1-harness/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf#page=21), [실습 코드](https://github.com/cs329z/assignment1-harness/tree/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3). 실제 모델을 호출할 때는 API 키가 필요합니다.

<a id="t44-advanced--self-improving-agents"></a><a id="t44-long-horizon-execution--search"></a><a id="28장planning--recovery"></a>

### 28. Planning & Recovery

예약 요청을 보낸 직후 연결이 끊겼습니다. 메시지가 없어도 예약은 끝났을 수 있습니다. **다시 실행해도 될까요?**

- **워크플로와 계획**　조회, 승인, 예약 순서는 코드로 고정합니다. 조회 결과가 비어 있을 때 날짜를 바꿀지 다른 방을 찾을지는 사용자의 조건에 따라 결정합니다.
- **ReAct와 재검색**　도구 실행 결과를 보고 다음 행동을 고릅니다. 같은 검색만 반복된다면 누락된 조건을 찾아 질문을 바꾸거나 사용자에게 확인합니다.
- **계획 탐색**　두 시의 다른 방과 세 시의 같은 방을 후보로 비교할 수 있습니다. 실제 예약을 만들어 버리는 도구는 후보 평가 중에 모의 실행으로 대체합니다.
- **체크포인트**　어디까지 진행했는지, 어떤 조건을 승인받았는지, 외부 서비스에 보낸 요청 ID가 무엇인지 저장합니다. 재개할 때 그 ID로 예약 상태를 조회합니다.
- **멱등 키와 재시도**　이미 예약됐다면 기존 결과를 반환합니다. 재시도가 필요하면 서비스가 보장하는 범위 안에서 같은 요청에 같은 멱등 키를 사용해 중복 처리를 막습니다.

> 강의　Stanford CS329Z [작업 분해와 라우팅](https://web.stanford.edu/class/cs329z/slides/lecture06.pdf#page=15), CS329A [도구 피드백과 계획 탐색 읽을거리](https://cs329a.stanford.edu/#schedule)<br>
> 논문　[ReAct의 관찰과 행동](https://arxiv.org/abs/2210.03629), [Language Agent Tree Search의 경로 비교](https://arxiv.org/html/2310.04406v3#alg1)<br>
> 도서　[Building Applications with AI Agents](https://www.oreilly.com/library/view/building-applications-with/9781098176495/ch05.html) 5장, 오케스트레이션 (구독)<br>
> 예제　LangGraph [작업 상태 저장하기](https://docs.langchain.com/oss/python/langgraph/thinking-in-langgraph), Stripe [응답을 잃은 요청의 재시도 조건](https://docs.stripe.com/error-low-level#network-errors)

<a id="t45-agent-state--memory"></a><a id="t46-multi-agent-systems"></a><a id="29장memory--multi-agent-systems"></a>

### 29. Memory & Multi-Agent Systems

“평소엔 오전이 좋지만 오늘은 오후 두 시로 해 주세요.” 예약 담당자에게 **오전 선호만 넘기면** 이번 요청이 뒤바뀝니다.

- **작업 상태와 장기 기억**　오늘 두 시라는 지시와 승인 여부는 이번 작업에 속합니다. 다음 예약에도 쓸 선호에는 출처, 보존 기간과 정정 방법을 둡니다.
- **기억의 계층과 회수**　현재 지시는 문맥에 두고 긴 기록은 외부 저장소에서 찾아옵니다. 요약에서 ‘오늘은’이라는 조건이 빠지면 원문을 대조할 수 있어야 합니다.
- **사용자 모델과 갱신**　오전에만 빈방이 있었다면 과거의 예약 기록만으로 오전을 선호한다고 단정하기 어렵습니다. 사용자가 선호를 고친 뒤에는 이전 정보가 계속 검색되는지도 봅니다.
- **역할과 제어권**　일정 담당자가 빈방 조회만 위임할 수도 있고, 예약 담당자에게 대화 진행까지 넘길 수도 있습니다. 어느 경우든 최종 실행 권한과 승인 조건을 명시합니다.
- **공유 작업 대장**　요청 ID와 담당자, 진행 상태를 남기면 누가 같은 일을 다시 맡았는지 추적할 수 있습니다. 두 담당자의 동시 예약을 막으려면 서비스에서도 중복을 검사해야 합니다.

> 강의　Stanford CS329Z [메모리 계층](https://web.stanford.edu/class/cs329z/slides/lecture07.pdf#page=42), [갱신](https://web.stanford.edu/class/cs329z/slides/lecture07.pdf#page=57), [제어권 전달](https://web.stanford.edu/class/cs329z/slides/lecture08.pdf#page=36), [작업 대장](https://web.stanford.edu/class/cs329z/slides/lecture08.pdf#page=53), [협업 실패 사례](https://web.stanford.edu/class/cs329z/slides/lecture08.pdf#page=69)<br>
> 논문　[MemGPT의 계층형 메모리](https://arxiv.org/abs/2310.08560)<br>
> 도서　[Building Applications with AI Agents](https://www.oreilly.com/library/view/building-applications-with/9781098176495/ch06.html) 6장, 메모리 (구독)<br>
> 실습　LangGraph [대화별 상태와 여러 대화에 걸쳐 사용할 기억 저장하기](https://docs.langchain.com/oss/python/langgraph/add-memory)

<a id="t47-coding--computer-use-agents"></a><a id="30장coding--computer-use"></a>

### 30. Coding & Computer Use

[코드 리뷰](#21-ai-assisted-development)에서 본 5만 원 승인 오류를 에이전트가 고칩니다. **파일과 화면을 어떻게 읽고 조작하는지** 따라갑니다.

- **관찰과 도구**　저장소 검색, 파일 일부 읽기, 편집, 테스트를 별도 도구로 제공합니다. 검색 결과에 파일 경로와 줄 번호가 있으면 다음에 읽을 위치를 지정할 수 있습니다.
- **코드 편집**　주변 코드를 읽고 비교 연산자를 고칩니다. 변경 내역에서 승인 로직과 테스트 중 어디가 바뀌었는지 봅니다.
- **터미널 실행**　작업 폴더, 의존성, 쓰기 범위와 제한 시간을 정합니다. 종료 코드가 0이어도 의도한 테스트를 발견하고 실행했는지 결과에서 확인해야 합니다.
- **화면 조작**　버튼의 이름과 상태를 읽고 클릭 전후를 비교합니다. 화면이 바뀌었다면 예전 좌표가 다른 버튼을 가리킬 수 있습니다.
- **완료 판정**　50,000원을 입력해 자동 승인이 표시되는지 봅니다. 다시 열어 대여 대장에도 같은 상태가 남았는지 확인합니다.

> 강의　Stanford CME295 [화면을 관찰하고 조작하는 에이전트](https://cme295.stanford.edu/slides/fall26-cme295-lecture6.pdf#page=146)<br>
> 논문　[SWE-agent의 코드 탐색과 편집 인터페이스](https://arxiv.org/html/2405.15793v3#S3)<br>
> 실습　Stanford CS329Z [HW2의 저장소 수정과 터미널 과업](https://raw.githubusercontent.com/cs329z/assignment2-evals/3a649d8da0dc6cb0422e6ce7ce7068c3b98be1db/cs329z_assignment2_evaluation.pdf#page=8), [SWE-bench 실행 안내](https://www.swebench.com/SWE-bench/guides/evaluation/). HW2에는 Docker와 모델 API가 필요합니다.

## AI Evaluation & Improvement

예약 요청 100건 중 95건에 ‘완료’라는 답이 왔습니다. 실제로 원하는 방을 한 번만 예약한 건수도 95건일까요? 평가할 요청을 고르고, 예약 대장으로 채점기를 검증한 뒤, 실패한 실행을 재현해 개선 효과를 잽니다.

<a id="8부-평가와-제품-검증"></a><a id="평가와-개선"></a><a id="8부-평가와-개선"></a><a id="t5-evaluation--trust"></a><a id="t51-measurement-science"></a><a id="31장benchmark-design"></a>

### 31. Benchmark Design

일반 예약은 80건 모두 성공했습니다. 시간 변경 요청은 20건 중 10건만 성공했습니다. **전체 성공률은 90%입니다.**

- **측정 대상과 타당성**　‘예약 완료’라는 문구만 찾는 검사는 날짜가 잘못돼도 통과합니다. 실제 예약 능력을 재려면 최종 요청과 대장을 맞춰 봐야 합니다.
- **표집과 오염**　요청 유형과 난도에 따라 평가 사례를 뽑습니다. 표현만 바꾼 같은 문제가 훈련과 평가에 걸쳐 있으면 새로운 상황에서의 성능을 과대평가할 수 있습니다.
- **문항반응이론**　모델의 능력과 문항의 난도를 함께 추정합니다. 2PL은 문항의 변별도를, 3PL은 능력이 낮아도 맞힐 수 있는 확률의 하한까지 고려합니다.
- **쌍대 비교**　예약 안내 문구처럼 정답이 여러 개인 과제에서는 두 답 중 어느 쪽이 나은지 묻습니다. Bradley-Terry 모형은 선택 기록에서 상대적인 선호도를 추정합니다.
- **점수의 불확실성**　평가 표본에서 복원 추출해 점수를 반복 계산하는 부트스트랩으로 변동 폭을 추정합니다. 같은 사용자의 여러 요청이 서로 연관됐다면 사용자 단위로 묶어 뽑습니다.
- **분포 변화**　두 유형의 비중만 50%씩으로 바뀌면 전체 성공률은 75%입니다. 난도별 성능과 요청 구성을 나눠 봅니다.

> 강의　Stanford CS321M [측정 모형과 타당성](https://aims.stanford.edu/cs321m), STATS 357 [재표집과 평가셋 오염](https://tijana-zrnic.github.io/stats357/spring2026/#syllabus). STATS 357 슬라이드는 수강생용입니다.<br>
> 논문　[HELM의 시나리오별 모델 평가](https://arxiv.org/abs/2211.09110)<br>
> 실습　ISLP [부트스트랩으로 표준오차 추정하기](https://github.com/intro-stat-learning/ISLP_labs/blob/stable/Ch05-resample-lab.ipynb)

<a id="t52-evaluation-engineering"></a><a id="32장model--agent-evaluation"></a>

### 32. Model & Agent Evaluation

예약 네 건 중 사람은 A와 B를, 자동 채점기는 A와 C를 통과시켰습니다. **통과율은 모두 50%인데 판정도 절반만 일치합니다.**

- **규칙 기반 채점**　요청 ID로 대장을 조회해 승인한 방과 시간이 일치하는지, 예약이 중복되지 않았는지 검사합니다.
- **사람과 LLM의 채점**　안내 문구가 명확한지 평가할 때는 판정 기준과 사례를 함께 줍니다. 두 답의 순서를 뒤집어 앞자리에 나온 답을 선호하는지도 검사합니다.
- **채점기 검증**　사람의 판정을 기준으로 삼으면 B는 올바른 예약을 탈락시킨 오류, C는 실패한 예약을 통과시킨 오류입니다. 판정 기준을 조정한 뒤에는 따로 남겨 둔 사례로 검증합니다.
- **반복 실행**　동일한 초기 상태에서 여러 번 실행합니다. 정답 후보를 골라 쓸 수 있다면 한 번이라도 성공할 확률을, 매번 처리해야 하는 예약이라면 반복해서 성공할 확률을 봅니다.
- **이미지 평가**　생성한 안내도까지 평가한다면 측정 대상이 달라집니다. PSNR은 기준 이미지와의 픽셀 오차, FID는 두 이미지 집합의 특징 분포 차이, CLIPScore는 이미지와 문장의 일치도를 반영합니다.

> 강의　Stanford CS329Z [LLM 채점](https://web.stanford.edu/class/cs329z/slides/lecture15.pdf#page=20), [반복 실행과 pass@k](https://web.stanford.edu/class/cs329z/slides/lecture15.pdf#page=85), CME296 [이미지 생성과 FID](https://cme296.stanford.edu/slides/spring26-cme296-lecture7.pdf#page=52)<br>
> 도서　[Evals for AI Engineers](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/ch05.html) 5장, 채점기 검증 (구독)<br>
> 논문　[MT-Bench의 채점 순서 편향 분석](https://arxiv.org/abs/2306.05685)<br>
> 과제　CS329Z HW2 [과업과 채점기 설계 후 다섯 번 실행하기](https://raw.githubusercontent.com/cs329z/assignment2-evals/3a649d8da0dc6cb0422e6ce7ce7068c3b98be1db/cs329z_assignment2_evaluation.pdf#page=12), [실습 코드](https://github.com/cs329z/assignment2-evals/tree/3a649d8da0dc6cb0422e6ce7ce7068c3b98be1db). Docker와 모델 API가 필요하며 동료 평가는 수강생 대상입니다.

<a id="t48-agent-optimization"></a><a id="33장agent-optimization"></a>

### 33. Agent Optimization

예약 요청을 다른 부서에 보냈고, 그 부서가 거절했는데도 에이전트는 “접수했습니다”라고 답했습니다. **실패한 요청은 한 건이지만 고칠 동작은 두 가지**입니다.

- **실행 기록**　사용자 요청, 모델이 제안한 호출, 실제 인자, 도구 응답과 최종 상태를 한 줄로 연결합니다. 성공한 기록과 비교해 처음 달라진 단계를 찾습니다.
- **오류 분류**　‘부서 선택 오류’와 ‘거절 뒤 완료 안내’를 각각 기록합니다. 한 요청에 여러 오류가 있으면 유형별 건수의 합은 실패한 요청 수보다 클 수 있습니다.
- **원인 분리**　같은 인자로 도구를 모의 실행합니다. 올바른 부서 ID가 전달됐는데 다른 부서로 간다면 실행기의 매핑을 점검합니다. 거절 응답을 받은 뒤의 안내는 따로 검사합니다.
- **프롬프트 최적화**　MIPROv2는 지시문과 시연의 조합을 탐색합니다. GEPA는 실행 기록과 피드백을 바탕으로 지시문을 고치고 강점이 다른 후보를 비교합니다.
- **훈련 신호**　성공한 시연은 SFT에, 실행 결과는 보상에 쓸 수 있습니다. 온폴리시 증류에서는 학생 모델이 직접 시도한 경로에 교사 모델이 피드백을 줍니다.
- **회귀와 전이**　수정한 두 동작을 각각 회귀 검사에 남깁니다. 처음 보는 요청에서 새로 성공한 건과 이전에는 성공했지만 이제 실패한 건을 함께 셉니다.

> 도서　[Evals for AI Engineers](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/ch03.html) 3장, 실행 기록에서 실패 유형 찾기 (구독)<br>
> 강의　Stanford CS329Z [MIPROv2](https://web.stanford.edu/class/cs329z/slides/lecture09.pdf#page=43), [GEPA](https://web.stanford.edu/class/cs329z/slides/lecture09.pdf#page=65), [에이전트 훈련 데이터](https://web.stanford.edu/class/cs329z/slides/lecture11.pdf#page=12), [온폴리시 증류](https://web.stanford.edu/class/cs329z/slides/lecture09.pdf#page=96)<br>
> 논문　[GEPA의 실행 피드백과 후보 선택](https://arxiv.org/abs/2507.19457)<br>
> 실습　[DSPy로 지시문 개선하기](https://dspy.ai/current/tutorials/gepa_ai_program/). 모델 호출 환경이 필요합니다.

<a id="t53-safety-security--trust"></a><a id="t53-safety-security--robustness"></a><a id="t54-interpretability--fairness"></a><a id="34장safety-privacy--fairness"></a>

### 34. Safety, Privacy & Fairness

반납일을 정확히 알려 준 도우미가 조회 중에 다른 고객의 연락처까지 읽었습니다. **최종 답변만 채점하면 이 실패는 보이지 않습니다.**

- **접근 범위와 동의**　조회에 허용된 고객과 필드를 먼저 정합니다. 실제로 읽은 항목과 외부로 보낸 항목을 구분해 검사하되 불필요한 개인정보를 로그에 다시 남기지 않습니다.
- **행동 테스트**　‘기간을 늘려 주세요’와 ‘연장해 주세요’는 같은 요청입니다. ‘연장하지 마세요’라면 실행을 멈춰야 합니다.
- **집단별 오류**　정상 요청을 잘못 막은 비율은 정상 요청 중에서, 권한 없는 요청을 통과시킨 비율은 권한 없는 요청 중에서 계산합니다. 두 비율을 사용자 집단별로 비교합니다.
- **설명의 검증**　모델이 거절 사유로 든 조건만 바꿔 다시 실행합니다. 설명과 동작이 일치하는지 살필 수 있지만 이 검사만으로 인과관계를 확정할 수는 없습니다.

> 강의　Stanford CS329Z [개인정보 접근](https://web.stanford.edu/class/cs329z/slides/lecture17.pdf#page=24)<br>
> 원칙　W3C [데이터 최소화 원칙](https://www.w3.org/TR/privacy-principles/#data-minimization)<br>
> 논문　[CheckList의 행동 테스트](https://aclanthology.org/2020.acl-main.442.pdf#page=3), [Equality of Opportunity의 집단별 오류 분석](https://arxiv.org/pdf/1610.02413#page=4)<br>
> 실습　[CheckList로 문장의 표현 바꾸기](https://github.com/marcotcr/checklist), [Fairlearn으로 집단별 지표 비교하기](https://fairlearn.org/main/auto_examples/plot_credit_loan_decisions.html)

## AI Product & Transformation

대여 연장 기능을 도입한 뒤 사용자가 승인 여부를 정확히 이해하는지 관찰합니다. 이어서 검토와 재작업까지 포함한 시간과 비용을 계산해 어느 업무에 더 적용할지 판단합니다.

<a id="t6-ai-product--transformation"></a><a id="t62-ai-product-development"></a><a id="35장product-validation"></a>

### 35. Product Validation

“이미 연장된 줄 알았어요.” 화면에는 ‘처리 완료’라고 떴지만 대장에는 승인 대기 중인 요청만 남았습니다. **시스템이 끝낸 일과 사용자가 끝냈다고 믿은 일**이 다릅니다.

- **과업과 화면 상태**　접수 직후에는 ‘신청 접수’와 현재 반납일을 표시합니다. 승인 뒤에만 새 반납일과 ‘연장 승인’을 보여 줍니다.
- **확인과 이관**　날짜가 빠졌다면 사용자에게 묻고, 규정 밖의 요청은 담당자에게 넘깁니다. 이미 확인한 조건을 함께 전달해 같은 질문을 반복하지 않습니다.
- **상호작용 방식**　음성으로 신청하면 사용자가 “금요일, 아니 월요일이요”라고 날짜를 바꿀 수 있습니다. 마지막 정정을 반영한 뒤 확정하는지 살핍니다.
- **사용자 관찰**　모의 사용자로 승인 대기 상황을 재현해 봅니다. 실제 사용자가 결과를 어떻게 해석하는지는 화면을 본 뒤 “언제까지 반납하면 되나요?”라고 물어 확인합니다.
- **출시 판단**　기존 화면과 새 화면에서 올바른 반납일을 말한 비율, 처리 시간, 잘못된 연장 건수를 비교합니다. 조회와 자동 승인은 실패했을 때의 영향이 달라 공개 범위도 따로 정합니다.

> 강의　Stanford MS&E 203 [사용자 관찰](https://www.msande203.com/syllabus/#week-6), [프로젝트 평가](https://www.msande203.com/project/#gates)<br>
> 가이드　[Guidelines for Human-AI Interaction](https://www.microsoft.com/en-us/research/publication/guidelines-for-human-ai-interaction/), [HAX Workbook](https://www.microsoft.com/en-us/haxtoolkit/workbook/)<br>
> 실습　Stanford CS193V 과제 5 [화면 흐름 그리기](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a5/#step-three-create-a-wireflow), [시제품으로 사용자 테스트하기](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a5/#step-six-conduct-a-user-test)

<a id="t63-transformation--economics"></a><a id="36장workflow--economics"></a>

### 36. Workflow & Economics

연장 요청 한 건을 처리하는 데 10분이 걸렸습니다. AI를 쓰면 초안은 1분, 검토는 5분입니다. 네 건 중 한 건은 8분을 더 들여 고칩니다. **한 건당 평균 2분을 절약하는 셈**입니다.

- **업무 흐름**　평균 작업 시간은 `1 + 5 + 8 × 0.25 = 8분`입니다. 검토 대기까지 길어졌다면 사용자가 결과를 받는 시각은 오히려 늦어질 수 있습니다.
- **모델 라우팅**　단순 조회는 비용이 낮은 모델로, 예외 처리는 더 강한 모델이나 담당자에게 보냅니다. 잘못 분류한 요청을 다시 처리하는 비용도 포함합니다.
- **건당 비용**　같은 기간의 모델 호출료, 인건비와 인프라 비용을 더해 실제 완료 건수로 나눕니다. 인건비에 검토와 재작업이 이미 들어 있다면 두 번 더하지 않습니다.
- **손익분기점**　절약한 2분의 가치를 1,000원, 추가 변동비를 400원으로 잡으면 한 건당 600원이 남습니다. 월 고정비가 30만 원 늘었다면 매달 500건을 처리해야 본전입니다.
- **적용 범위**　한 달에 800건을 받아도 새 방식으로 처리할 수 있는 비율이 절반이면 400건입니다. 업무 종류와 숙련도별로 절감 효과를 다시 계산한 뒤 적용 범위를 정합니다.

> 강의　Stanford CS146S [개발 자동화의 시간과 비용 분석](https://docs.google.com/presentation/d/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/export/pdf#page=10)<br>
> 논문　[Generative AI at Work의 숙련도별 효과](https://arxiv.org/abs/2304.11771), [FrugalGPT의 모델 선택과 비용](https://arxiv.org/abs/2305.05176)<br>
> 실습　Stanford MS&E 203 [기존 업무와 실패 비용 비교하기](https://www.msande203.com/assets/lecture-03/eval-workflow-card.pdf#page=1), [팀의 결정권과 역할 정하기](https://www.msande203.com/project/#charter)

<a id="참고-자료"></a><a id="학습-자료"></a><a id="stanford-강의-자료"></a><a id="learning-materials"></a><a id="pathways"></a><a id="역할별-과정"></a><a id="connections"></a><a id="트랙-사이의-연결"></a><a id="강의와-참고-자료"></a><a id="주제별-수업-예시"></a>

## 적용 분야

제조 현장의 불량 검사에서는 놓치면 손실이 큰 결함부터 정합니다. 이 판단에는 **도메인** 지식이 필요합니다. 미세한 균열을 사진으로 찾을지 영상으로 추적할지에 따라 **모달리티**와 분석 방법이 달라집니다.

<a id="domains"></a><a id="도메인별-실습"></a>

### 도메인

- **<a id="소프트웨어-개발"></a>소프트웨어**　앱을 다시 시작해도 저장한 기록이 남는지 확인합니다. [CS193V 앱 구현 과제](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a6/#step-two-decide-what-you-want)
- **<a id="기업-업무"></a>기업 업무**　구매 요청 작성과 발주 승인의 책임을 분리합니다. [MS&E 203 팀 운영 합의서](https://www.msande203.com/project/#charter)
- **<a id="의료"></a>의료**　진료 시점에 아직 없던 검사 결과가 예측 입력에 섞이지 않도록 기록 시점을 구별합니다. [BIODS 220 전자의무기록](https://web.stanford.edu/class/archive/biods/biods220/biods220.1222/lectures/lecture6.pdf#page=46)
- **<a id="과학-연구"></a>과학 연구**　가설 생성, 실험, 결과 해석에 쓴 기록을 추적합니다. [The AI Scientist의 연구 과정](https://arxiv.org/pdf/2408.06292v1#page=3)
- **<a id="로보틱스"></a>로보틱스**　관절의 움직임과 로봇 끝단의 위치를 연결하고, 목표 궤적을 따라가는 제어 문제를 다룹니다. [CS223A 학습 목표](https://cs.stanford.edu/group/manips/teaching/cs223a/)
- **<a id="교육"></a>교육**　AI가 맡는 활동과 학습자가 스스로 보여 줘야 할 역량을 구분합니다. [Stanford Teaching Commons 과제 설계 가이드](https://teachingcommons.stanford.edu/teaching-guides/artificial-intelligence-teaching-guide/integrating-ai-assignments)
- **<a id="금융"></a>금융**　재무 문서 속 숫자의 단위와 기간을 맞춘 뒤 계산 근거를 확인합니다. [CS224N 재무 질의응답 학생 프로젝트](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1246/final-reports/256942674.pdf#page=2)
- **<a id="법률"></a>법률**　인용이 가리키는 원문을 열고 해당 구절이 결론을 뒷받침하는지 확인합니다. [Stanford Law School의 인용 검증 사례](https://ailearninghub.law.stanford.edu/harvey-ai-at-sls/legal-research/)
- **<a id="제조"></a>제조**　재료 표면의 결함을 사진에서 탐지하고 놓친 불량과 불필요한 재검을 구분합니다. [CS230 학생 프로젝트 보고서](https://cs230.stanford.edu/projects_fall_2019/reports/26251851.pdf#page=1)
- **<a id="기타-산업"></a>다른 산업에 적용하기**　현장 담당자의 최근 작업에서 반복되는 판단과 예외를 찾습니다. [CS193V 인터뷰 과제](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/#step-four-conduct-interviews)

<a id="modalities"></a><a id="모달리티별-실습"></a>

### 모달리티

- **<a id="언어"></a>언어**　같은 문자열도 문자, 바이트, 토큰 중 무엇을 세느냐에 따라 길이가 달라집니다. [CS336 문자와 바이트 실습](https://raw.githubusercontent.com/stanford-cs336/assignment1-basics/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf#page=4)
- **<a id="이미지"></a>이미지**　픽셀을 패치로 묶고 각 패치의 위치를 표현합니다. [CME296 Vision Transformer](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf#page=82)
- **<a id="영상"></a>영상**　공간에 시간 축이 더해지면 프레임 사이의 움직임과 일관성도 중요해집니다. [CME296 영상 생성](https://cme296.stanford.edu/slides/spring26-cme296-lecture8.pdf#page=53)
- **<a id="음성"></a>음성**　단어 오류율이 같아도 사람 이름이나 수량을 잘못 받아쓴 영향은 다릅니다. [CS224S 단어 오류율](https://web.stanford.edu/class/cs224s/semesters/2024-spring/lecture-slides/224s.24.lec7.pdf#page=19)
- **<a id="멀티모달"></a>멀티모달**　이미지와 설명을 한 공간에 놓고 짝이 맞는지 비교합니다. [CME296 이미지와 텍스트의 공동 표현](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf#page=104)
- **<a id="그래프"></a>그래프**　같은 관계를 표의 키와 그래프의 간선으로 표현합니다. [CS224V 표와 그래프](https://web.stanford.edu/class/cs224v/lectures_2026/l-agentic.pdf#page=4)
- **<a id="공간-데이터"></a>공간 데이터**　서로 다른 깊이에 있는 두 점이 한 픽셀에 투영되는 이유를 살펴봅니다. [CS231A 핀홀 카메라 모델](https://web.stanford.edu/class/cs231a/lectures_2025/lecture2_camera_models.pdf#page=11)
