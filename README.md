# AI Engineering Roadmap

<a id="ai-engineering"></a><a id="ai-education-roadmap"></a><a id="fields"></a><a id="전체-지도"></a><a id="pathways"></a><a id="역할별-과정"></a><a id="connections"></a><a id="트랙-사이의-연결"></a><a id="직무별-학습-경로와-첫-실습"></a><a id="분야별-학습-지도"></a>

**1. 공통 기초**<br>
[AI Literacy & Judgment](#ai-literacy--judgment) 문제 정의와 근거 확인<br>
[Programming Foundations](#programming-foundations) Python, Git, SQL<br>
[Mathematics & Machine Learning](#mathematics--machine-learning) 확률과 예측

**2. 전문 분야**

- **모델과 시스템** 신경망 → Transformer<br>
  [LLM Engineering](#llm-engineering) 데이터 정제와 사전 훈련<br>
  [LLM Adaptation](#llm-adaptation) 프롬프트와 미세조정<br>
  [AI Systems & Inference](#ai-systems--inference) 분산 훈련과 추론
- **앱과 에이전트** Python → 모델 API<br>
  [LLM Applications](#llm-applications) 문서 검색과 답변 생성<br>
  [Agent Engineering](#agent-engineering) 도구 호출과 실행 제어
- **소프트웨어 개발** Git, 테스트 → 코딩 에이전트<br>
  [Modern Software Development](#modern-software-development) 코드 리뷰

**3. 평가와 제품 적용**<br>
[AI Evaluation & Improvement](#ai-evaluation--improvement) 성능과 오류 분석<br>
[AI Product & Transformation](#ai-product--transformation) 업무 효과와 비용

**4. 응용 분야**<br>
[Generative & Multimodal Models](#generative--multimodal-models) 영상과 음성<br>
[도메인](#도메인) 산업과 업무　[모달리티](#모달리티) 데이터 형태

**5. 강의와 도서**<br>
[Stanford 강좌 비교](#stanford-강좌-비교)　[강좌별 자료](#stanford-강좌)　[공개 강의](#공개-강의)<br>
[도서와 교재](#도서와-공개-교재)　[논문과 기술 문서](#논문과-기술-문서)　[로드맵](#다른-로드맵과-읽을거리)

<a id="공통-기초"></a>

## 1. 공통 기초

<a id="ai-foundations"></a>

### AI Literacy & Judgment

AI가 예상한 참석 인원을 초대장에 그대로 써도 될까요? 예측한 값과 확정한 사실을 구별한 뒤, [원문에서 확인할 내용](#evidence--verification)과 [사람이 승인할 일](#human-oversight)을 나눕니다.

<a id="1-prediction--generation"></a><a id="parts"></a><a id="분야별-학습"></a><a id="foundations"></a><a id="f-공통-역량과-기반"></a><a id="1부-ai로-풀-문제와-판단"></a><a id="문제-정의와-판단"></a><a id="1부-문제-정의와-판단"></a><a id="f0-ai-문제-해결과-판단"></a><a id="f01-ai-이해"></a><a id="f03-ai와의-협업"></a><a id="1장prediction--generation"></a><a id="54-prediction--generation"></a>

#### Prediction & Generation

지난해 신청자의 75%가 행사에 왔습니다. 올해 100명이 신청하자 AI가 초대장에 ‘**선착순 75명**’이라고 썼습니다. 지난해 수치로 어디까지 알 수 있을까요?

- **Numerical Prediction** 지난해와 참석률이 같다면 예상 인원은 `100 × 0.75 = 75명`입니다. 이 계산으로 행사장의 정원이나 입장 순서를 알 수는 없습니다.
- **Text Generation** 언어 모델은 글을 [토큰](#tokenization--embeddings)이라는 조각으로 읽고 다음 조각의 확률을 구합니다. ‘선착순’이 초대장에 어울려도 실제 입장 규칙과 다를 수 있습니다.
- **Error & Uncertainty** 계약서에 정원이 100명이라면 ‘정원 75명’은 틀립니다. 정원 항목이 비었다면 맞는지 판단할 근거가 부족합니다.
- **Task Delegation** “예상 인원은 준비팀 메모에만 쓰고, 초대장에는 확정된 조건만 넣어 주세요.” 초안을 맡길 때도 누가 무엇을 대조할지 정해 둡니다.

> **강의** CME295 [다음 토큰을 예측하는 원리](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf#page=12)<br>
> **노트북** Hands-On Large Language Models [토큰 생성 과정](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models/blob/main/chapter01/Chapter%201%20-%20Introduction%20to%20Language%20Models.ipynb)

<a id="2-problem-definition"></a><a id="f02-문제-정의"></a><a id="t61-opportunity--discovery"></a><a id="2장problem-definition"></a><a id="55-problem-definition"></a>

#### Problem Definition

쇼핑몰에서 운동화를 사기 전 평균 네 번 검색한다는 기록을 보고 팀이 챗봇을 제안했습니다. 검색을 반복하는 이유부터 알아봅니다.

- **Symptoms & Root Causes** 같은 신발의 재고를 찾느라 네 번 검색한 사람과 네 가지 신발을 비교한 사람은 기록만으로 구분하기 어렵습니다.
- **User Interviews** “두 번째 검색에서 어떤 단어를 바꾸셨나요?”라고 물으면 첫 결과에서 무엇이 부족했는지 알 수 있습니다.
- **Constraints & Assumptions** 고객이 살 신발은 260 mm여야 합니다. 검색 결과에 사이즈별 재고를 표시하면 더 빨리 고를 수 있으리라는 가정은 검증이 필요합니다.
- **Baseline Comparison** 기존 화면과 사이즈 필터를 넣은 화면을 먼저 비교합니다. 여기에 챗봇을 더한 화면도 시험하면 필터와 챗봇의 효과를 나눠 측정할 수 있습니다.
- **Success Metrics** 검색을 시작한 고객 중 원하는 사이즈의 재고를 찾은 비율을 잽니다. 검색 횟수만 줄었다면 고객이 일찍 포기했을 수도 있습니다.

> **가이드** Google PAIR [AI가 필요한 문제와 성공 기준](https://pair.withgoogle.com/chapter/People%20%2B%20AI%20Guidebook%20-%20User%20Needs%20%2B%20Defining%20Success.pdf#page=4)<br>
> **과제** CS193V [사용자 인터뷰](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/#step-four-conduct-interviews), [조사 결과로 문제 정의하기](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/#step-five-define-a-concrete-problem)<br>
> **해설** GOV.UK [사용자 과업의 완료율 계산](https://www.gov.uk/service-manual/measuring-success/measuring-completion-rate#calculate-completion-rate)

<a id="3-evidence--verification"></a><a id="f04-근거-검증과-판단"></a><a id="3장evidence--verification"></a><a id="56-evidence--verification"></a>

#### Evidence & Verification

AI가 신제품 발표문을 요약했습니다. **“배터리는 20시간 지속되며 충전기가 포함됩니다.”** 원문에는 ‘동영상 재생 시 최대 20시간’이라고 적혀 있습니다.

- **Claim Decomposition** 배터리 지속 시간, 측정 조건, 충전기 포함 여부를 각각 확인할 수 있는 주장으로 나눕니다.
- **Evidence Verification** ‘최대 20시간’은 특정 조건에서 얻은 값입니다. 모든 사용자가 20시간 쓸 수 있다는 결론까지 뒷받침하지는 않습니다.
- **Conflicting Sources** 리뷰에서 측정한 시간이 14시간이라면 우선 모델명, 화면 밝기와 실행한 작업을 맞춰 봅니다.
- **Citation & Abstention** 재생 시간은 조건과 출처를 붙여 답합니다. 구성품 목록이 없다면 충전기 포함 여부는 확인할 수 없다고 밝힙니다.

> **강의** CS224V [WikiChat의 사실 검증 과정](https://web.stanford.edu/class/cs224v/lectures_2026/l-freetext.pdf#page=31)<br>
> **논문** [FActScore의 주장 분해](https://aclanthology.org/2023.emnlp-main.741.pdf#page=1), [ALCE의 인용 평가](https://aclanthology.org/2023.emnlp-main.398.pdf#page=4)

<a id="4-human-oversight"></a><a id="f05-시스템-사고"></a><a id="f06-책임-있는-ai-활용"></a><a id="4장human-oversight"></a><a id="57-human-oversight"></a>

#### Human Oversight

항공편 변경 수수료 3만 원을 승인했는데 결제 직전 운임 차액 2만 원이 붙었습니다. 예약 도우미가 그대로 결제해도 될까요?

- **Data Minimization** 항공편을 검색할 때는 출발지, 도착지와 날짜만 보냅니다. 카드 정보는 이 단계에 필요하지 않습니다.
- **Position Bias & Feedback Loops** 목록의 첫 항공편은 눈에 잘 띄어 클릭이 많습니다. 이 기록을 그대로 선호로 해석하면 다음 추천에서도 같은 편이 유리해집니다.
- **Approval Scope** 사용자가 승인한 항공편과 총액을 결제 직전에 대조합니다. 총액이 5만 원으로 바뀌었다면 새 조건을 보여 주고 다시 동의를 받습니다.
- **Failure Recovery** 결제 응답이 끊겨도 카드 승인은 끝났을 수 있습니다. 거래 번호로 상태를 확인한 뒤 [재시도와 중복 방지](#planning--recovery) 절차를 따릅니다.

> **논문** τ-bench [항공 예약을 변경하기 전 사용자 동의 확인](https://arxiv.org/pdf/2406.12045v1#page=17)<br>
> **원칙** W3C [데이터 최소화](https://www.w3.org/TR/privacy-principles/#data-minimization)<br>
> **연구 사례** [추천 결과가 다음 훈련 데이터에 미치는 영향](https://arxiv.org/pdf/1710.11214v2#page=1)

### Programming Foundations

동영상 재생 기록 101줄이 조회 수 101회를 뜻할까요? Python으로 중복을 찾고 SQL로 영상별 재생 건수를 셉니다. Git에 남긴 집계 규칙으로 같은 결과를 다시 낼 수 있는지도 확인합니다.

<a id="5-python--data-structures"></a><a id="58-python--data-structures"></a>

#### Python & Data Structures

재생 기록은 101줄인데 요청 번호는 100개입니다. 어떤 번호가 두 번 등장했는지 찾으려면 무엇을 저장해야 할까요?

- **Data Types & Conditionals** 재생 시간 `"30"`은 문자열입니다. 숫자로 바꿔 더하되 값이 빠진 경우와 실제 0초인 경우를 구분합니다.
- **Loops & Data Structures** 리스트에서 한 줄씩 읽을 때마다 딕셔너리에서 해당 번호의 횟수를 1씩 늘립니다. 서로 다른 번호의 수만 궁금하다면 집합으로 충분합니다.
- **Functions** 한 줄을 읽어 값을 검사하는 함수와 횟수를 세는 함수를 분리합니다. [모델 API의 응답](#model-apis)을 읽을 때도 필수 항목이 빠졌는지 먼저 확인합니다.

> **강의** Harvard CS50P [첫 프로그램의 입력과 출력](https://cs50.harvard.edu/python/notes/0/#creating-code-with-python)<br>
> **자습서** Python [조건문, 반복문과 함수](https://docs.python.org/ko/3/tutorial/controlflow.html), [리스트, 집합과 딕셔너리](https://docs.python.org/ko/3/tutorial/datastructures.html)

<a id="6-reproducible-programs"></a><a id="서비스-개발"></a><a id="소프트웨어와-데이터"></a><a id="5부-소프트웨어와-데이터"></a><a id="f2-소프트웨어-엔지니어링"></a><a id="f21-프로그래밍-기초"></a><a id="18장reproducible-programs"></a><a id="18-reproducible-programs"></a><a id="59-reproducible-programs"></a>

#### Reproducible Programs

같은 날의 조회 수가 내 컴퓨터에서는 98건, 동료의 컴퓨터에서는 100건입니다. 코드와 데이터 중 무엇이 달라졌을까요?

- **Virtual Environments** 프로젝트마다 가상 환경을 만들고 Python과 패키지 버전을 맞춥니다. 자정 무렵의 로그가 어느 날짜로 집계되는지 시간대 설정도 확인합니다.
- **Git** 작업 중인 변경, 다음 커밋에 넣은 변경, 마지막 커밋을 구별합니다. 집계 규칙을 바꾼 커밋 전후로 같은 로그를 돌려 봅니다. [코딩 에이전트가 고친 코드](#coding-agent-harnesses)도 이렇게 비교할 수 있습니다.
- **Data Versioning** 밤늦게 도착한 이벤트 두 건이 원본 파일에 추가됐을 수도 있습니다. 입력 파일의 버전이나 해시를 코드의 커밋과 함께 기록합니다.

> **자습서** Python [가상 환경과 패키지 관리](https://docs.python.org/ko/3/tutorial/venv.html)<br>
> **교재** Pro Git [파일 상태와 변경 내역 확인](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository)<br>
> **논문** [재현 가능한 연구 코드의 조건](https://arxiv.org/abs/1609.00037)

<a id="data-engineer"></a><a id="7-tabular-data--data-quality"></a><a id="60-tabular-data--data-quality"></a>

#### Tabular Data & Data Quality

같은 번호로 ‘재생 시작’과 ‘재생 종료’가 한 줄씩 남았습니다. 번호가 같다고 한 줄을 지우면 재생 시간을 구할 수 없습니다.

- **Data Granularity** 한 행이 재생 한 건을 뜻하는지, 재생 중 발생한 이벤트 하나를 뜻하는지에 따라 행을 구별할 키가 달라집니다.
- **Missing Values & Duplicates** 종료 시각이 없으면 재생 중인지 기록이 누락됐는지 확인합니다. 같은 이벤트가 재전송됐는지는 이벤트 ID로 판별합니다.
- **Aggregation** 영상별로 서로 다른 재생 ID를 세면 재생 수가 나옵니다. 시청자 수는 같은 사람이 여러 번 보더라도 한 명으로 셉니다.
- **SQL Joins** 영상 목록에 재생 기록을 `LEFT JOIN`하면 조회 수가 0인 영상도 남습니다. 영상별로 묶었을 때 이 행의 `COUNT(*)`는 1이지만 `COUNT(play_id)`는 0입니다.

> **강의** CS145 [조인할 때 행이 늘어나는 이유](https://cs145.web.app/Module1-SQL/joins.html)<br>
> **예제** SQLBolt [외부 조인과 누락된 값](https://sqlbolt.com/lesson/select_queries_with_outer_joins), [그룹별 집계](https://sqlbolt.com/lesson/select_queries_with_aggregates)<br>
> **문서** pandas [중복 행 처리](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.drop_duplicates.html), [그룹별 집계](https://pandas.pydata.org/docs/getting_started/intro_tutorials/06_calculate_statistics.html#aggregating-statistics-grouped-by-category)

<a id="ml-engineer"></a><a id="811예측과-검증"></a>

### Mathematics & Machine Learning

주문 한 건은 벡터로, 배송이 늦을 가능성은 확률로 표현합니다. 신경망으로 배송을 예측할 때와 [언어 모델을 훈련](#llm-engineering)할 때 모두 [역전파](#neural-networks--backpropagation)로 기울기를 계산하고 [경사하강법](#derivatives--optimization)으로 오차를 줄일 수 있습니다. 경로를 고르는 문제는 [탐색](#state-space-search)과 [강화학습](#reinforcement-learning)으로 이어집니다.

<a id="6164예측과-검증"></a><a id="8-linear-algebra--numpy"></a><a id="tracks"></a><a id="t-전문-트랙"></a><a id="t1t6-분야별-자료"></a><a id="모델-개발"></a><a id="모델이-배우는-원리"></a><a id="2부-모델이-배우는-원리"></a><a id="f1-ai와-계산의-기반"></a><a id="f11-수학과-통계"></a><a id="61-linear-algebra--numpy"></a>

#### Linear Algebra & NumPy

카페 주문 32건의 금액을 한 번에 구하려고 합니다. 2천 원짜리 커피 세 잔과 5천 원짜리 샌드위치 두 개를 주문했다면 얼마일까요?

- **Vectors & Dot Products** 주문 수량을 벡터 `[3, 2]`로, 단가를 천 원 단위로 `[2, 5]`로 쓰면 내적은 `3 × 2 + 2 × 5 = 16`입니다. 주문 금액은 16,000원입니다.
- **Matrix Multiplication** 주문을 한 행씩 쌓은 행렬 `(32, 2)`에 단가를 담은 열벡터 `(2, 1)`을 곱하면 주문별 금액 `(32, 1)`이 나옵니다.
- **Broadcasting** 계산한 금액 `(32, 1)`에서 결제 기록 `(32,)`을 빼면 NumPy는 모든 주문 쌍의 차이 `(32, 32)`를 계산합니다. 같은 주문끼리만 비교하려면 두 배열의 모양을 맞춥니다.

> **교재** Dive into Deep Learning [벡터의 내적과 행렬 곱](https://d2l.ai/chapter_preliminaries/linear-algebra.html)<br>
> **문서** NumPy [배열의 축, 차원과 크기](https://numpy.org/doc/stable/user/absolute_beginners.html#array-attributes)

<a id="9-probability--uncertainty"></a><a id="5장probability--uncertainty"></a><a id="5-probability--uncertainty"></a><a id="62-probability--uncertainty"></a>

#### Probability & Uncertainty

배송 지연의 90%를 찾아내는 경보가 있습니다. **경보를 받은 주문 중 90%가 늦는다는 뜻일까요?**

- **Conditional Probability** 주문 1,000건 중 10건이 늦었고 그중 9건에 경보가 울렸습니다. 늦은 주문만 놓고 보면 경보가 울린 비율은 `9/10`입니다.
- **Bayes’ Rule** 정시 배송에서도 경보가 11번 울렸습니다. 이번에는 경보가 울린 20건이 분모입니다. 경보가 울렸을 때 실제로 늦을 확률은 `9 / (9 + 11) = 45%`입니다.
- **Expectation & Variance** 절반은 정시에 오고 절반은 20분 늦는다면 평균 지연은 10분입니다. 매번 10분 늦는 경우와 평균은 같지만, 매번 똑같이 늦을 때만 분산이 0입니다.
- **Sampling & Confidence Intervals** 경보 20건 중 9건과 2,000건 중 900건은 비율이 같습니다. 같은 방식으로 독립 표본을 뽑았다면 후자의 95% 신뢰구간이 더 좁습니다.
- **Probability Calibration** 지연 확률을 80%로 예측한 주문 100건 중 60건만 늦었다면 이 표본에서는 위험을 높게 예측한 셈입니다. 다른 확률 구간에서도 예측과 실제 비율을 대조합니다.

> **교재** CS109 [조건에 따라 달라지는 표본 공간](https://chrispiech.github.io/probabilityForComputerScientists/en/part1/cond_prob/)<br>
> **시각화** Seeing Theory [베이즈 추론](https://seeing-theory.brown.edu/bayesian-inference/index.html), [표본과 신뢰구간](https://seeing-theory.brown.edu/frequentist-inference/index.html)<br>
> **예제** scikit-learn [예측 확률의 보정](https://scikit-learn.org/stable/auto_examples/calibration/plot_compare_calibration.html)

<a id="10-statistical-learning"></a><a id="f15-통계적-학습과-모델-선택"></a><a id="6장statistical-learning"></a><a id="6-statistical-learning"></a><a id="63-statistical-learning"></a>

#### Statistical Learning

배송팀은 **지연 시간**을, 고객센터는 **30분 초과 여부**를 예측하려고 합니다. 같은 배송 기록으로도 정답과 평가 기준이 달라집니다.

- **Features & Targets** 주문 시점에 아는 거리와 물량은 입력 특성이고 실제 지연 시간은 목표값입니다. 예측 당시 알 수 없는 배송 완료 시각을 입력에 넣으면 데이터 누수가 생깁니다.
- **Regression & Classification** 선형 회귀는 거리와 물량의 가중합에 상수를 더해 지연 시간을 예측합니다. 로지스틱 회귀는 가중합에 시그모이드 함수를 적용해 30분을 넘길 확률을 구합니다.
- **Decision Trees & Ensembles** 트리는 ‘거리 10 km 이상’ 같은 조건으로 주문을 나눕니다. 여러 트리의 예측을 평균 내거나 앞선 모델이 남긴 오차를 다음 트리가 줄이게 할 수 있습니다.
- **Unsupervised Learning** 실제 지연 시간을 몰라도 배송지와 주문 시각이 비슷한 주문끼리 묶을 수 있습니다. 주성분 분석으로는 데이터의 분산이 큰 방향을 찾습니다.

> **교재** An Introduction to Statistical Learning [회귀와 분류의 Python 자료](https://www.statlearning.com/resources-python)<br>
> **문서** scikit-learn [모델 훈련과 예측](https://scikit-learn.org/stable/getting_started.html#fitting-and-predicting-estimator-basics)

<a id="11-model-validation"></a><a id="64-model-validation"></a>

#### Model Validation

전체 주문의 1%만 늦는다면 항상 ‘정시 도착’이라고 해도 정확도는 99%입니다. 이 모델은 늦는 주문을 한 건도 찾아내지 못합니다.

- **Baselines & Metrics** 항상 정시라고 답하는 모델을 기준선으로 삼습니다. [앞서 본 경보](#probability--uncertainty)는 경보 20건 중 9건이 맞았고(정밀도 45%), 늦은 주문 10건 중 9건을 찾아냈습니다(재현율 90%).
- **Train/Validation/Test Split** 4월 자료로 훈련하고 5월 자료로 설정을 고릅니다. 6월 자료는 최종 평가에만 씁니다. 이렇게 해야 미래 주문의 정보를 미리 볼 수 없습니다.
- **Decision Thresholds** 경보 기준을 높이자 경보 횟수는 20건에서 10건으로, 오탐은 11건에서 3건으로 줄었습니다. 놓친 지연은 1건에서 3건으로 늘었습니다. 불필요한 경보 8건을 줄인 이익과 지연 2건을 더 놓친 손실을 비교합니다.
- **Overfitting & Regularization** 훈련 오차만 줄어들면 모델 복잡도를 낮추거나 가중치 크기에 페널티를 줍니다. 같은 검증 표본에서 기준선과 비교합니다.
- **Cross-Validation** 표본을 여러 번 나눠 결과가 얼마나 흔들리는지 봅니다. 같은 고객의 기록을 묶어야 하는지, 시점별로 나눠야 하는지는 실제 예측 시나리오에 달려 있습니다.

> **강의** Google 머신러닝 단기집중과정 [분류 임곗값](https://developers.google.com/machine-learning/crash-course/classification/thresholding?hl=ko#effect_of_threshold_on_true_and_false_positives_and_negatives), [정밀도와 재현율](https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall?hl=ko)<br>
> **예제** scikit-learn [과소적합과 과적합 비교](https://scikit-learn.org/stable/auto_examples/model_selection/plot_underfitting_overfitting.html)<br>
> **노트북** ISLP [교차 검증과 재표집](https://github.com/intro-stat-learning/ISLP_labs/blob/stable/Ch05-resample-lab.ipynb)

<a id="6567신경망-훈련"></a><a id="1214신경망-훈련"></a><a id="12-derivatives--optimization"></a><a id="65-derivatives--optimization"></a>

#### Derivatives & Optimization

길이 2분인 영상을 변환하는 데 1분이 걸렸습니다. 영상 1분당 변환 시간을 `w`분으로 잡으면 예측값은 `2w`입니다. 지금은 `w = 1.5`라서 실제보다 2분 길게 예측합니다.

- **Loss Function** 오차를 제곱하고 계산을 편하게 하려고 2로 나누면 손실은 `(2w − 1)² / 2`입니다. 현재 손실은 2입니다.
- **Gradient** 가중치를 아주 조금 바꿀 때 손실이 어느 방향으로 얼마나 빠르게 변하는지 나타냅니다. 기울기가 양수라면 가중치를 조금 줄이는 쪽에서 손실이 작아집니다.
- **Chain Rule** 예측값에 대한 손실의 미분 `2w − 1`에 가중치에 대한 예측값의 미분 2를 곱합니다. `w = 1.5`에서 기울기는 `2 × (3 − 1) = 4`입니다.
- **Gradient Descent** 학습률을 0.1로 두면 새 가중치는 `1.5 − 0.1 × 4 = 1.1`입니다. 예측은 2.2분, 손실은 0.72로 줄어듭니다.
- **Gradient Checking** `w`를 1.501과 1.499로 바꿔 계산한 손실의 차이를 0.002로 나눕니다. 기울기 4가 나오는지 확인하면 미분 코드를 검산할 수 있습니다.

> **교재** Dive into Deep Learning [미분과 연쇄법칙](https://d2l.ai/chapter_preliminaries/calculus.html)<br>
> **강의 노트** CS231n [수치 미분으로 기울기 검산하기](https://cs231n.github.io/neural-networks-3/#gradcheck)

<a id="13-neural-networks--backpropagation"></a><a id="f13-머신러닝과-신경망-기초"></a><a id="f13-신경망과-언어-모델"></a><a id="7장neural-networks--optimization"></a><a id="7-neural-networks--optimization"></a><a id="66-neural-networks--backpropagation"></a>

#### Neural Networks & Backpropagation

서버가 동시에 처리할 수 있는 요청 수를 넘으면 대기 시간이 급격히 늘어납니다. [선형 회귀](#statistical-learning)로 표현하기 어려운 이런 관계를 신경망은 어떻게 나타낼까요?

- **Forward Pass** 선형층에서 입력의 가중합에 편향을 더합니다. 여기에 활성화 함수 `ReLU(x) = max(0, x)`를 적용하면 특정 지점부터 값이 증가하는 꺾인 선을 만들 수 있습니다.
- **Softmax & Cross-Entropy** Softmax는 정상 응답과 시간 초과에 매긴 점수를 확률로 바꿉니다. 실제로 시간이 초과됐다면 시간 초과에 준 확률 `p`가 0.9일 때보다 0.1일 때 손실 `−log p`가 큽니다.
- **Backpropagation** 출력에서 시작해 각 층의 가중치가 손실에 미친 영향을 거꾸로 계산합니다. 이때 [연쇄법칙](#derivatives--optimization)으로 앞 층까지 기울기를 전달합니다.

> **강의** CS224N [계산 그래프와 역전파](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture03-neuralnets.pdf#page=56)<br>
> **교재** Dive into Deep Learning [Softmax 회귀](https://d2l.ai/chapter_linear-classification/softmax-regression.html), [순전파와 역전파](https://d2l.ai/chapter_multilayer-perceptrons/backprop.html)

<a id="14-pytorch-training-loops"></a><a id="67-pytorch-training-loops"></a>

#### PyTorch Training Loops

요청 64건을 32건씩 두 번에 나눠 훈련했더니 두 번째 갱신에 첫 번째 묶음의 기울기까지 반영됐습니다. PyTorch가 어떤 값을 누적했을까요?

- **Tensors & Mini-Batches** 텐서는 숫자를 여러 축으로 배열한 자료구조입니다. 요청 32건에 입력 길이와 대기열 크기를 기록했다면 입력 텐서의 모양은 [행렬 곱](#linear-algebra--numpy)에서 본 `(32, 2)`입니다.
- **Automatic Differentiation** 손실을 구하고 `loss.backward()`를 호출하면 [역전파](#neural-networks--backpropagation)로 계산한 기울기가 누적됩니다. 묶음마다 따로 갱신하려면 다음 계산 전에 `optimizer.zero_grad()`로 비웁니다.
- **Optimizer Step** `optimizer.step()`이 파라미터를 갱신합니다. Adam은 기울기와 기울기 제곱의 이동평균을 다음 단계에도 보존해 갱신 폭을 조절합니다.
- **Validation** `model.eval()`로 평가 모드를 설정하고 `torch.no_grad()`로 기울기 기록을 끕니다. 훈련 손실과 [검증 손실](#model-validation)의 차이가 벌어지는지 봅니다.

> **예제** PyTorch [텐서 연산](https://docs.pytorch.org/tutorials/beginner/basics/tensorqs_tutorial.html#operations-on-tensors), [자동 미분](https://docs.pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html), [훈련과 검증 루프](https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html#optimization-loop)<br>
> **문서** MLflow [실험별 설정과 성능 기록](https://mlflow.org/docs/latest/ml/tracking/quickstart/)

<a id="6869경로-탐색과-의사결정"></a><a id="1516경로-탐색과-의사결정-선택"></a><a id="15-state-space-search"></a><a id="f12-알고리즘과-인공지능"></a><a id="8장search--decision-making"></a><a id="8-search--decision-making"></a><a id="68-state-space-search"></a>

#### State-Space Search

경로 A는 두 구간에 12분, B는 세 구간에 9분이 걸립니다. 길을 고를 때 구간 수를 줄일지, 이동 시간을 줄일지에 따라 탐색 방법이 달라집니다.

- **State Space** 교차로를 상태로, 도로를 따라 이동하는 일을 행동으로 둡니다. 여러 곳에 배송한다면 같은 교차로에서도 남은 배송지에 따라 다음 선택이 달라집니다.
- **Breadth-First Search (BFS)** 아직 방문하지 않은 지점을 큐에 넣고, 먼저 들어온 지점부터 꺼냅니다. 출발점에서 가까운 층부터 살피므로 구간 수가 적은 A를 찾습니다.
- **Uniform-Cost Search** 지금까지 걸린 시간이 가장 짧은 경로부터 확장합니다. 구간 비용이 음수가 아닐 때 가장 빨리 도착하는 B를 찾습니다.
- **A\* Search** 지금까지의 시간에 목적지까지 남은 시간의 추정치를 더합니다. 직선 거리를 가능한 최고 속도로 나눈 값처럼 남은 비용의 하한을 이용해 탐색 범위를 줄일 수 있습니다.

> **교재** UC Berkeley CS188 [너비 우선 탐색과 균일 비용 탐색](https://inst.eecs.berkeley.edu/~cs188/textbook/search/uninformed.html), [휴리스틱과 A* 탐색](https://inst.eecs.berkeley.edu/~cs188/textbook/search/informed.html)<br>
> **과제** CS161 [너비 우선 탐색과 깊이 우선 탐색 비교](https://stanford-cs161.github.io/winter2026/assets/files/HW5.pdf#page=2)

<a id="16-reinforcement-learning"></a><a id="69-reinforcement-learning"></a>

#### Reinforcement Learning

같은 길도 교통 상황에 따라 소요 시간이 달라집니다. 지금 우회하면 다음 배송에 어떤 영향이 있을까요?

- **Markov Decision Process (MDP)** 현재 위치와 정체 상황을 상태로, 직진과 우회를 행동으로 둡니다. 각 행동을 택했을 때 다음 상태로 갈 확률과 보상이 달라집니다.
- **Policy & Value** 정책은 상태에 따라 행동을 고르는 규칙입니다. 이동 시간에 음수 부호를 붙여 보상을 주면, 빨리 도착하는 정책일수록 누적 보상의 기댓값이 큽니다.
- **Exploration vs. Exploitation** 익숙한 지름길과 아직 통행 기록이 적은 길 사이에서 선택합니다. 새 길을 시도하면 당장은 늦어도 더 나은 경로를 발견할 수 있습니다.
- **Q-Learning** 같은 교차로에서 우회했을 때의 가치를 실제 보상과 다음 지점에서 기대할 수 있는 최선의 가치로 갱신합니다.

언어 모델에서는 다음 토큰을 고르는 일을 행동으로 볼 수 있습니다. [선호 데이터](#preference-alignment)로 좋은 답을 구분하거나 [정답 검증기](#reinforcement-learning-with-verifiable-rewards)로 완성된 답에 점수를 줍니다.

> **교재** UC Berkeley CS188 [마르코프 결정 과정](https://inst.eecs.berkeley.edu/~cs188/textbook/mdp/markov-decision-processes.html), [보상으로 정책을 학습하는 원리](https://inst.eecs.berkeley.edu/~cs188/textbook/rl/rl.html)<br>
> **과제** CS221 [MountainCar의 Q-learning](https://stanford-cs221.github.io/autumn2026/assignments/hw4_mountaincar/index.html#4a)

<a id="전문-분야"></a>

## 2. 전문 분야

<a id="모델-훈련과-추론-시스템"></a><a id="ai-models--training"></a><a id="research-engineer"></a><a id="1720언어-모델-구현"></a>

### LLM Engineering

“고양이 꼬리가 상자 밖으로” 다음에는 어떤 말이 올까요? 대규모 언어 모델(Large Language Model, LLM)은 토큰을 벡터로 바꾸고 [행렬 곱](#linear-algebra--numpy)으로 문맥을 계산합니다. 훈련할 때는 [역전파](#neural-networks--backpropagation)로 기울기를 구해 가중치를 조정합니다.

<a id="18-tokenization--embeddings"></a><a id="t2-models--training"></a><a id="t21-model-architectures"></a><a id="10장language-models--transformers"></a><a id="10-language-models--transformers"></a><a id="1-tokenization--embeddings"></a>

#### Tokenization & Embeddings

‘고양이가’는 한 어절입니다. 모델에도 한 번에 들어갈까요? 토크나이저의 어휘에 따라 ‘고양이’와 ‘가’처럼 여러 토큰으로 나뉠 수 있습니다.

- **Byte Pair Encoding (BPE)** 훈련 문장에서 자주 붙어 나오는 기호 쌍을 하나로 합칩니다. 이렇게 만든 어휘와 병합 규칙으로 새 문장을 나눕니다.
- **Token IDs & Embeddings** 토큰 ID는 어휘 목록의 번호입니다. 임베딩 행렬에서 그 번호에 해당하는 행을 읽으면 토큰의 벡터를 얻습니다. 번호가 이웃해도 뜻까지 비슷하지는 않습니다.
- **Sequence Length & Padding** 20개 토큰을 각각 128차원 벡터로 바꾸면 모양은 `(20, 128)`입니다. 길이가 다른 문장을 한 배치로 묶을 때는 빈자리를 채우고 마스크로 표시합니다.

> **강의** CS336 [바이트와 토큰화](https://cs336.stanford.edu/lectures/?trace=lecture_01), [수강 요건과 다섯 과제](#course-cs336)<br>
> **강의** Hugging Face [문장을 토큰 ID로 변환하기](https://huggingface.co/learn/llm-course/en/chapter2/4#encoding)<br>
> **과제** CS224N [Word2Vec의 단어 벡터와 손실 함수](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/assignments_w26/a2.pdf)

<a id="19-transformers--decoding"></a><a id="2-transformers--decoding"></a>

#### Transformers & Decoding

“고양이가 상자에 들어갔다. 상자가 작아서 꼬리가 밖으로”에 이어질 말을 예측할 때, 첫 문장의 ‘고양이’와 ‘상자’는 마지막 위치의 [토큰 벡터](#tokenization--embeddings)에 어떤 영향을 줄까요?

- **Self-Attention** 각 토큰에서 쿼리(Query), 키(Key), 값(Value)을 만듭니다. 마지막 위치의 쿼리와 각 위치의 키로 내적을 구하고 키 차원의 제곱근으로 나눕니다. [Softmax](#neural-networks--backpropagation)로 이 점수들을 가중치로 바꿔 각 위치의 값을 가중합합니다.
- **Causal Masking** 다음 토큰을 예측할 때는 softmax를 적용하기 전에 미래 위치를 가립니다. 훈련할 때 문장 전체를 한 번에 넣어도 ‘꼬리가’ 위치에서는 뒤에 오는 ‘밖으로’를 볼 수 없습니다.
- **Positional Encoding** ‘상자’라는 낱말의 뜻만으로는 문장 속 위치를 알 수 없습니다. Rotary Position Embedding(RoPE)은 각 위치에 맞춰 쿼리와 키를 회전시킵니다. 두 벡터의 내적에 상대적인 위치가 반영됩니다.
- **Multi-Head Attention (MHA)** 여러 헤드가 서로 다른 가중치로 문맥을 계산합니다. 각 헤드의 출력을 이어 붙이고 선형 변환으로 합칩니다.
- **Transformer Block** Attention은 여러 위치의 정보를 섞고, 피드포워드 층은 각 위치의 표현을 바꿉니다. 잔차 연결은 이전 표현을 더해 보존하고 정규화는 값의 크기를 조절합니다.
- **Decoding** 마지막 위치의 벡터를 어휘별 점수로 바꿉니다. 온도(temperature)를 낮추면 확률이 높은 후보에 더 쏠립니다. Top-p 샘플링은 확률이 큰 순서로 누적합이 p 이상이 될 때까지 후보를 모아 그 안에서 토큰 하나를 뽑습니다.

> **강의** CS224N [Self-Attention의 쿼리, 키와 값](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture05-transformers.pdf#page=42), [선수 지식과 GPT 과제](#course-cs224n)<br>
> **시각화** [Transformer Explainer에서 문장을 바꿔 헤드별 가중치와 다음 토큰의 확률 비교하기](https://poloclub.github.io/transformer-explainer/)<br>
> **강의** CS336 [Transformer 블록의 구조](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_03.pdf)<br>
> **문서** Hugging Face Transformers [디코딩 전략에 따른 토큰 선택](https://huggingface.co/docs/transformers/en/generation_strategies#basic-decoding-methods)<br>
> **논문** [Attention Is All You Need의 다중 헤드 구조](https://arxiv.org/abs/1706.03762), [RoFormer의 위치 표현](https://arxiv.org/abs/2104.09864)

<a id="17-training-data"></a><a id="모델-설계와-훈련"></a><a id="3부-모델-설계와-훈련"></a><a id="t11-data-lifecycle--quality"></a><a id="9장training-data"></a><a id="9-training-data"></a><a id="3-training-data"></a>

#### Training Data

뉴스 기사 1만 건을 모았는데 같은 보도자료를 옮긴 기사가 2천 건입니다. 중복을 없애면서 숫자 하나만 바로잡은 정정 기사도 남기려면 어떤 정보가 필요할까요?

- **Corpus Collection** 출처와 수집 시점, 이용 조건을 기록합니다. 웹페이지에서 광고와 메뉴를 걷어낸 뒤 제목, 본문, 정정 내역이 남았는지 확인합니다.
- **Quality Filtering** 깨진 문자와 반복 문구를 걸러냅니다. 필터 전후의 표본을 언어와 문서 유형별로 비교하면 특정 언어나 양식이 과도하게 빠지는지 알 수 있습니다.
- **Deduplication** 해시로 같은 본문을 찾고 MinHash로 단어 묶음이 많이 겹치는 문서를 추립니다. 정정 기사처럼 숫자 하나가 달라져도 의미가 바뀔 수 있습니다.
- **Data Mixtures** 뉴스, 대화, 코드를 어떤 비율로 뽑을지 정합니다. 문서 수가 같은 두 묶음도 평균 길이가 다르면 훈련에 쓰는 토큰 수가 다릅니다.
- **Benchmark Contamination** [평가 문항](#benchmark-design)과 풀이가 훈련 자료에 섞였다면 높은 점수만으로 새로운 문제를 푸는 능력을 판단하기 어렵습니다.

> **강의** CS336 [데이터 출처](https://cs336.stanford.edu/lectures/?trace=lecture_13), [품질 필터와 데이터 혼합](https://cs336.stanford.edu/lectures/?trace=lecture_14)<br>
> **논문** [Datasheets for Datasets](https://arxiv.org/abs/1803.09010), [훈련 데이터의 중복 제거 효과](https://arxiv.org/abs/2107.06499)

<a id="20-pretraining--scaling-laws"></a><a id="t22-pretraining--optimization"></a><a id="11장pretraining--alignment"></a><a id="11-pretraining--alignment"></a><a id="4-pretraining--scaling-laws"></a>

#### Pretraining & Scaling Laws

[훈련 데이터](#training-data)를 준비하고 나면 모델 크기와 훈련에 쓸 토큰 수를 정합니다. 같은 연산량으로 작은 모델에 더 많은 문장을 보여 줄 때와 큰 모델에 적은 문장을 보여 줄 때, 어느 쪽이 다음 토큰을 더 잘 맞힐까요?

- **Next-Token Prediction** 토큰열이 `[A, B, C, D]`라면 입력은 `[A, B, C]`, 정답은 `[B, C, D]`입니다. [훈련 루프](#pytorch-training-loops)에서 매 위치의 정답 토큰에 대한 손실을 줄입니다.
- **Cross-Entropy & Perplexity** 정답 토큰에 낮은 확률을 줄수록 손실이 큽니다. 자연로그로 구한 평균 손실에 지수 함수를 적용한 값이 perplexity입니다. 같은 토크나이저로 같은 검증 데이터를 처리한 결과끼리 비교합니다.
- **Token Budget** 8,192토큰씩 100번과 16,384토큰씩 50번은 총 819,200토큰으로 같습니다. 배치마다 한 번 갱신하면 전자의 파라미터 갱신 횟수는 두 배입니다.
- **Scaling Laws** 모델 크기와 훈련 토큰 수에 따라 손실이 어떻게 달라지는지 추정합니다. CS336 과제의 합성 데이터에서 연산량을 6 × 10¹⁸회(FLOPs)로 고정했을 때, 파라미터가 약 7.6억 개인 모델의 손실은 5.90, 12억 개인 모델은 5.98이었습니다.

> **강의** CS336 [모델 크기와 훈련량의 관계](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_09.pdf), [훈련 연산량 추정](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_11.pdf)<br>
> **논문** [Chinchilla의 모델 크기와 훈련 토큰 배분](https://arxiv.org/abs/2203.15556)<br>
> **데이터** CS336 [같은 연산 예산에서 모델 크기별 손실 비교하기](https://github.com/stanford-cs336/assignment3-scaling/blob/236f42ede1beb586a22ef5574affb6dc7086ba37/data/isoflops_curves.json)

<a id="2123기존-모델-개선"></a>

### LLM Adaptation

오류 보고서를 [기존 모델](#pretraining--scaling-laws)로 분류할 때, 담당 팀 명단이 바뀔 때마다 모델을 다시 훈련해야 할까요? 최신 명단과 분류 예시는 [프롬프트](#prompt--context-engineering)에 넣을 수 있습니다. 예시를 줘도 같은 실수가 반복되면 [미세조정](#fine-tuning--lora)을 검토합니다.

<a id="40-prompt--context-engineering"></a><a id="5-prompt--context-engineering"></a>

#### Prompt & Context Engineering

“결제 후 화면이 멈춰요.” 결제 승인이 실패했을 수도 있고, 승인 후 앱이 멈췄을 수도 있습니다. 모델이 담당 팀을 추측하지 않게 하려면 어떤 정보를 줘야 할까요?

- **Instructions & Context** 지시문에 ‘승인 기록이 없으면 담당 팀을 정하지 말고 거래 번호를 요청한다’는 규칙을 씁니다. 오류 보고서와 [검색한 담당 팀 명단](#retrieval-augmented-generation)은 판단에 쓸 자료로 구분합니다.
- **In-Context Learning** 승인이 거절된 사례와 승인 후 앱이 멈춘 사례를 입력에 함께 넣습니다. 모델은 가중치를 바꾸지 않고도 두 예시를 바탕으로 새 보고서를 분류할 수 있습니다.
- **Context Window** 모델이 한 번에 처리할 토큰 수에는 한도가 있습니다. 긴 로그를 줄일 때도 승인 시각과 오류 코드를 남겨야 두 경우를 구별할 수 있습니다.

> **강의** CS224N [예시를 통한 문맥 학습](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture07-pretraining.pdf#page=46), [프롬프트와 미세조정의 차이](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture09-peft.pdf#page=23)<br>
> **강의** CS224G [시스템 지시문과 문맥 구성](https://web.stanford.edu/class/cs224g/lectures/CS%20224G%202026%20Lecture%205%20-%20Context%20Engineering.pdf#page=12)<br>
> **해설** Anthropic [지시문에 예시를 넣는 방법](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#use-examples-effectively)

<a id="21-fine-tuning--lora"></a><a id="t23-adaptation--alignment"></a><a id="t23-fine-tuning--distillation"></a><a id="6-fine-tuning--lora"></a>

#### Fine-Tuning & LoRA

예시를 매번 넣지 않아도 모델이 ‘현상, 재현 절차, 기대 결과’ 순으로 보고서를 정리하게 하려면 어떻게 훈련할까요? [훈련 루프](#pytorch-training-loops)에서 손실을 계산할 위치와 갱신할 가중치를 따로 정합니다.

- **Supervised Fine-Tuning (SFT)** 원문과 잘 정리된 보고서를 한 쌍으로 줍니다. 답변 토큰에만 손실을 계산하면 입력을 그대로 재현하는 일에는 점수를 매기지 않습니다.
- **Low-Rank Adaptation (LoRA)** 원래 가중치를 고정하고 두 작은 행렬의 곱으로 변화량을 표현합니다. 1,024 × 1,024 행렬 하나에 랭크 8을 쓰면 훈련할 값은 1,024 × 8 + 8 × 1,024 = 16,384개입니다.
- **Held-Out Evaluation** 훈련에 쓰지 않은 보고서로 항목 순서와 사실 일치를 따로 채점합니다. 세 칸을 모두 채워도 원문에 없던 재현 절차를 지어냈다면 사실 일치에서 감점합니다.

> **강의** CME295 [LoRA의 행렬 분해와 파라미터 수](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf#page=53)<br>
> **문서** Hugging Face [SFT 데이터 형식](https://huggingface.co/docs/trl/en/sft_trainer#expected-dataset-type-and-format), [LoRA 설정](https://huggingface.co/docs/peft/en/quicktour#peft-configuration-and-model)<br>
> **논문** [LoRA로 훈련할 파라미터 줄이기](https://arxiv.org/abs/2106.09685), [양자화한 모델을 미세조정하는 QLoRA](https://arxiv.org/abs/2305.14314)

<a id="22-preference-alignment"></a><a id="t25-alignment--reasoning"></a><a id="7-preference-alignment"></a>

#### Preference Alignment

코드 리뷰에 “이 줄을 수정하세요”와 “빈 배열이면 첫 원소를 읽을 수 없습니다”라는 의견이 달렸습니다. 검토자가 두 번째를 골랐을 때 그 판단을 어떻게 반영할까요?

- **Preference Pairs** 같은 코드에 대해 선택한 답과 선택하지 않은 답을 짝짓습니다. 긴 답만 계속 선택하면 모델이 구체적인 설명보다 길이를 선호하게 될 수 있습니다.
- **Reinforcement Learning from Human Feedback (RLHF)** 대표적인 방식은 선호 쌍으로 보상 모델을 훈련하고, 보상이 높은 답을 더 자주 내도록 [정책](#reinforcement-learning)을 조정하는 것입니다.
- **Direct Preference Optimization (DPO)** 별도의 보상 모델 없이 선호 쌍으로 훈련합니다. 두 답이 나올 확률의 비를 기준 모델과 비교해 선택한 답이 상대적으로 더 자주 나오도록 조정합니다.

> **강의** CS224N [선호 데이터와 정책 갱신](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture08-posttraining.pdf#page=35)<br>
> **논문** [DPO의 목적함수와 선호 쌍](https://arxiv.org/abs/2305.18290)<br>
> **문서** Hugging Face TRL [선호 응답과 비교 응답의 데이터 형식](https://huggingface.co/docs/trl/en/dpo_trainer#expected-dataset-type-and-format)

<a id="23-reinforcement-learning-with-verifiable-rewards"></a><a id="8-reinforcement-learning-with-verifiable-rewards"></a>

#### Reinforcement Learning with Verifiable Rewards

초당 2 MB씩 8초 동안 전송하면 총 몇 MB일까요? ‘16 MB’와 ‘16 GB’의 숫자는 같습니다. 검증기가 무엇을 확인하느냐에 따라 모델이 받는 보상이 달라집니다.

- **Verifiable Rewards** 검증기로 답의 정오를 가려 그 결과를 [강화학습](#reinforcement-learning)의 보상으로 쓰는 방법을 RLVR이라고 합니다. 여기서는 용량을 같은 단위로 바꿔 비교해야 합니다.
- **Group Relative Policy Optimization (GRPO)** 같은 문제에 답을 여러 번 생성하고 그룹 안에서 점수를 비교합니다. 여덟 답 중 둘만 맞혔다면 평균보다 높은 점수를 받은 두 답을 더 자주 생성하도록 훈련합니다.
- **Reward Variance** 숫자만 채점해서 여덟 답 모두 1점을 받으면 각 점수에서 평균을 뺀 값은 전부 0입니다. 모델은 이 보상으로 단위 오류를 구별하는 법을 배울 수 없습니다.
- **Best-of-N** 같은 검증기를 추론할 때 쓸 수도 있습니다. 모델은 그대로 두고 후보 N개 중 점수가 가장 높은 답을 고릅니다. 정답 후보가 없었는지, 검증기가 정답을 놓쳤는지 나눠 봅니다.

> **강의** CS336 [검증 가능한 보상으로 모델 훈련하기](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_16.pdf)<br>
> **문서** Hugging Face TRL [GRPO의 그룹 내 상대적 보상 계산](https://huggingface.co/docs/trl/en/grpo_trainer#computing-the-advantage)<br>
> **강의** CS224N [Best-of-N의 답변 선택](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture13-reasoning-part2.pdf#page=57)

<a id="ai-platform-engineer"></a>

### AI Systems & Inference

GPU를 늘리면 훈련도 빨라지고 첫 답변도 더 빨리 나올까요? [분산 훈련](#distributed-training)에서는 [역전파로 구한 기울기](#pytorch-training-loops)를 여러 장치에서 합치는 비용이 중요합니다. [추론 서버](#inference--serving)를 이해하려면 [Attention과 토큰 생성](#transformers--decoding)의 원리부터 알면 됩니다.

<a id="910훈련-가속"></a><a id="2930훈련-가속"></a><a id="2930훈련-가속-선택"></a><a id="29-gpu-performance"></a><a id="ai-시스템과-추론"></a><a id="4부-ai-시스템과-추론"></a><a id="t3-ai-systems--inference"></a><a id="t31-compute--training-systems"></a><a id="t33-kernels--compression"></a><a id="t33-gpu-kernels--compilers"></a><a id="14장gpu-systems--distributed-training"></a><a id="14-gpu-systems--distributed-training"></a><a id="9-gpu-performance"></a>

#### GPU Performance

훈련 한 단계에 연산 60 ms와 통신 대기 40 ms가 차례로 걸립니다. 그래픽 처리 장치(GPU)의 연산 속도만 두 배로 높이면 100 ms가 70 ms로 줄어듭니다. 나머지 시간을 줄이려면 어디를 봐야 할까요?

- **Profiling** 처음 한 번 드는 컴파일 시간을 분리하고, 반복 실행 중 연산과 메모리 복사, 통신이 겹치는 구간을 찾습니다.
- **Roofline Model** 총연산량을 최대 연산 성능으로, 옮길 데이터양을 메모리 대역폭으로 나눕니다. 연산과 전송을 완전히 겹쳐도 둘 중 더 오래 걸리는 시간보다 빨리 끝낼 수 없습니다.
- **Memory Access & Kernel Fusion** 이웃한 스레드가 연속된 주소를 읽도록 텐서를 배치합니다. 여러 연산을 한 커널로 합치면 중간 결과를 메모리에 썼다가 다시 읽는 횟수를 줄일 수 있습니다.
- **FlashAttention** 입력을 작은 블록으로 나누고 누적값을 갱신하면서 Attention을 계산합니다. 토큰 수의 제곱에 비례하는 점수 행렬 전체를 GPU의 고대역폭 메모리에 저장할 필요가 없습니다.

> **교재** How to Scale Your Model [Roofline 모델로 연산과 메모리 병목 구분하기](https://jax-ml.github.io/scaling-book/roofline/)<br>
> **강의** CS336 [GPU와 TPU](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_05.pdf), [GPU 커널과 Triton](https://cs336.stanford.edu/lectures/?trace=lecture_06)<br>
> **논문** [FlashAttention의 메모리 접근 방식](https://arxiv.org/abs/2205.14135)

<a id="30-distributed-training"></a><a id="10-distributed-training"></a>

#### Distributed Training

GPU 두 대가 각각 이미지 32장씩 처리했습니다. 두 장치의 가중치를 한 대에서 64장을 처리했을 때처럼 갱신하려면 각자 계산한 기울기를 어떻게 합쳐야 할까요?

- **Data Parallelism** 각 장치에 같은 모델을 복제합니다. 이미지별 손실을 32장씩 평균 냈다면 두 기울기의 평균이 64장 전체의 평균 기울기입니다. PyTorch의 DistributedDataParallel(DDP)은 역전파 도중에 준비된 기울기부터 동기화합니다.
- **Tensor Parallelism** 큰 행렬 곱 하나에 필요한 메모리가 GPU 한 대의 용량을 넘으면 행이나 열을 나눠 여러 장치에서 동시에 계산합니다.
- **Pipeline Parallelism** 연속된 층을 묶어 장치별로 맡깁니다. 뒷 장치가 첫 묶음을 처리하는 동안 앞 장치는 다음 입력 묶음을 받습니다.
- **Checkpointing & Recovery** 중간에 멈춰도 이어서 훈련할 수 있도록 모델 가중치와 옵티마이저 상태, 마지막으로 읽은 데이터 위치를 함께 저장합니다.

> **강의** CS336 [병렬 훈련과 장치 간 통신](https://cs336.stanford.edu/lectures/?trace=lecture_07), [데이터 병렬화와 텐서 병렬화](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_08.pdf)<br>
> **예제** PyTorch [DistributedDataParallel의 동작 방식](https://docs.pytorch.org/tutorials/intermediate/ddp_tutorial.html#basic-use-case)

<a id="1114모델-압축과-추론-서비스"></a><a id="3134모델-압축과-추론-서비스"></a><a id="31-quantization--compression"></a><a id="t35-quantization--model-compression"></a><a id="15장quantization--compression"></a><a id="15-quantization--compression"></a><a id="11-quantization--compression"></a>

#### Quantization & Compression

메모리 8 GB인 기기에 가중치가 70억 개인 모델을 올릴 수 있을까요? 가중치만 계산하면 16비트일 때 14 GB, 4비트일 때 3.5 GB입니다. 실제로는 변환 계수와 [생성 중에 쓰는 캐시](#inference--serving)도 들어갈 공간이 필요합니다.

- **Quantization** 4비트는 값 16개를 구분합니다. 표현 범위가 넓으면 서로 다른 가중치가 같은 값으로 반올림될 수 있습니다.
- **Group Size & Outliers** 큰 값 하나가 전체 범위를 넓히면 가중치를 여러 그룹으로 나눠 범위를 따로 정합니다. 그룹이 많아지면 저장할 계수도 늘어납니다.
- **Mixed Precision** 오차에 민감한 채널이나 연산에는 높은 정밀도를 유지합니다. 낮은 정밀도에서 속도가 얼마나 빨라지는지는 장치와 커널에 따라 달라집니다.
- **Sparsity** 0인 가중치를 생략하면 남은 값의 위치를 기록해야 합니다. 커널이 해당 패턴을 활용해야 계산량도 줄어듭니다.
- **Knowledge Distillation** 교사 모델의 출력 분포나 시연을 작은 모델의 훈련에 씁니다. 같은 크기의 학생 모델을 정답만으로 훈련했을 때와 비교해 증류의 효과를 확인합니다.
- **Compression Trade-offs** 같은 입력과 동시 요청 수에서 원본과 압축 모델의 답변 품질, 최대 메모리 사용량, 첫 토큰이 나올 때까지 걸리는 시간을 비교합니다.

> **문서** Hugging Face Transformers [양자화의 원리](https://huggingface.co/docs/transformers/quantization/concept_guide), [bitsandbytes의 저정밀도 연산](https://huggingface.co/docs/transformers/en/quantization/bitsandbytes)<br>
> **강의** CS224N [지식 증류를 이용한 모델 압축](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture10-rag-agents.pdf#page=9)<br>
> **예제** PyTorch [교사 모델과 학생 모델의 출력 비교](https://docs.pytorch.org/tutorials/beginner/knowledge_distillation_tutorial.html#knowledge-distillation-run)

<a id="32-inference--serving"></a><a id="t32-serving--decoding"></a><a id="16장inference--serving"></a><a id="16-inference--serving"></a><a id="12-inference--serving"></a>

#### Inference & Serving

코드 자동 완성 서버가 초당 생성하는 토큰은 늘었는데 개발자는 첫 제안을 더 오래 기다립니다. 요청이 들어온 순간부터 화면에 글자가 뜰 때까지 시간을 나눠 봅시다.

- **Queueing & Prefill** 요청이 대기열에서 기다린 뒤 모델이 입력을 한꺼번에 처리합니다. 짧은 함수만 보낼 때와 파일 전체를 보낼 때는 읽어야 할 토큰 수가 다릅니다.
- **Decoding & Key-Value Cache** 앞 토큰의 키와 값을 메모리(KV 캐시)에 저장해 두면 다음 토큰을 생성할 때 다시 계산할 필요가 없습니다. 긴 문맥을 쓰는 요청이 많을수록 캐시가 커집니다.
- **Grouped-Query Attention (GQA)** 일반적인 [Multi-Head Attention](#transformers--decoding)은 헤드마다 키와 값을 따로 둡니다. GQA는 여러 쿼리 헤드가 키와 값을 그룹별로 공유합니다. 모든 쿼리 헤드가 한 쌍을 공유하는 방식은 Multi-Query Attention(MQA)입니다.
- **Mixture of Experts (MoE)** 토큰마다 전문가 네트워크 일부만 골라 계산합니다. 모든 전문가를 쓰는 경우보다 연산량이 줄어도 전체 가중치를 저장할 공간은 필요합니다.
- **Time to First Token (TTFT)** 요청을 보낸 뒤 첫 토큰을 받을 때까지 걸리는 시간입니다. 대기열이 길거나 입력이 크면 첫 제안이 늦어집니다.
- **Inter-Token Latency (ITL)** 이후 토큰이 도착하는 간격입니다. 첫 단어가 빨리 나타나도 이 간격이 길면 한 줄이 완성될 때까지 오래 걸립니다.

> **강의** CS336 [입력 처리와 토큰 생성](https://cs336.stanford.edu/lectures/?trace=lecture_10)<br>
> **교재** How to Scale Your Model [추론 시간과 메모리 사용량 계산](https://jax-ml.github.io/scaling-book/inference/)<br>
> **논문** [GQA에서 키와 값을 공유하는 방식](https://arxiv.org/abs/2305.13245)<br>
> **문서** vLLM [추론 서버 설정](https://docs.vllm.ai/en/latest/getting_started/quickstart/#online-serving), [요청 부하와 지연 시간 측정](https://docs.vllm.ai/en/latest/cli/bench/serve/)

<a id="33-inference-optimization"></a><a id="13-inference-optimization"></a>

#### Inference Optimization

자동 완성은 토큰 10개면 끝나는데 같은 서버에서 코드 해설은 1,000개를 생성합니다. 다음 제안은 해설이 끝날 때까지 기다려야 할까요?

- **Continuous Batching** 토큰을 생성하는 도중에도 먼저 끝난 요청의 자리에 새 요청을 넣습니다. 짧은 제안이 긴 해설 뒤에서 기다리는 시간을 줄입니다.
- **PagedAttention** 요청마다 최대 길이만큼 메모리를 미리 잡는 대신 [KV 캐시](#inference--serving)를 블록 단위로 배정합니다. 물리적으로 떨어진 블록도 한 요청의 문맥으로 읽을 수 있습니다.
- **Distributed Inference** 모델을 여러 벌 복제하면 요청을 나눠 받습니다. 모델 하나를 여러 장치에 나누면 더 큰 모델을 실행할 수 있지만 장치 간 통신이 필요합니다.
- **Speculative Decoding** 작은 모델이 여러 토큰을 제안하고 큰 모델이 한 번에 검증합니다. 큰 모델이 제안을 자주 거절하면 오히려 시간이 더 걸릴 수 있습니다.

> **논문** [PagedAttention의 KV 캐시 관리](https://arxiv.org/abs/2309.06180), [Speculative Decoding의 제안과 검증](https://arxiv.org/abs/2211.17192)<br>
> **프로젝트** CS349D [연속 배치와 텐서 병렬화를 결합한 추론 엔진 설계안 (잠정)](https://web.stanford.edu/class/cs349d/#coursework)<br>
> **예제 코드** AI Systems Performance Engineering [여러 서버의 추론과 요청 라우팅](https://github.com/cfregly/ai-performance-engineering#chapter-15-multi-node-inference-parallelism-and-routing)

<a id="34-reliability--cost"></a><a id="t34-infrastructure--operations"></a><a id="17장reliability--cost"></a><a id="17-reliability--cost"></a><a id="14-reliability--cost"></a>

#### Reliability & Cost

자막 번역 서버 세 대가 각각 초당 12건을 처리합니다. 초당 30건이 들어올 때 한 대가 1분간 멈추면 (30 − 24) × 60 = 360건이 밀립니다.

- **Capacity Planning** 서버가 복구되면 새 요청을 처리하고도 초당 6건의 여유가 남습니다. 재시도나 취소가 없다면 밀린 360건을 비우는 데 1분이 더 걸립니다.
- **Service Level Indicator (SLI)** ‘요청한 뒤 2초 안에 유효한 자막을 받은 비율’처럼 사용자가 체감하는 품질을 수치로 나타냅니다.
- **Service Level Objective (SLO)** 이 비율을 한 달간 99% 이상으로 유지하겠다는 목표를 세웁니다.
- **Error Budget** 월 10만 건 중 늦거나 실패해도 목표를 지킬 수 있는 한도는 1,000건입니다. 이 한도가 얼마나 빨리 줄어드는지 보고 경보를 설정합니다.
- **Overload Control & Recovery** 대기열 길이를 제한하고 재시도 간격을 늘립니다. 복구 직후 새 요청과 재시도가 겹치는지도 살핍니다.
- **Model Rollback** 새 버전이 정상 요청을 거절하면 이전 모델과 입력 형식으로 되돌립니다. 같은 요청이 다시 성공하는지, 전체 오류율도 회복됐는지 확인합니다.
- **Power & Energy** 평균 4 kW로 3시간 가동하면 12 kWh를 씁니다. 최대 전력이 낮아도 작업이 오래 걸리면 에너지를 더 쓸 수 있습니다.
- **Cost per Successful Request** 유휴 시간까지 포함한 운영비를 제때 번역한 자막 수로 나눕니다. [제품의 수익성](#economics--rollout)을 따질 때는 여기에 검수 비용도 더합니다.

> **교재** Google SRE [서비스 수준 목표](https://sre.google/workbook/implementing-slos/), [경보 조건](https://sre.google/workbook/alerting-on-slos/), [장애 대응](https://sre.google/sre-book/managing-incidents/)<br>
> **문서** MLflow [배포할 모델 버전과 별칭 관리](https://mlflow.org/docs/latest/ml/model-registry/workflow/#deploy-and-organize-models-with-aliases-and-tags)<br>
> **과제** MS&E 319 [훈련과 서비스 기간의 총연산량 계산](https://web.stanford.edu/class/msande319/assignments/assignment-1.pdf#page=2)

<a id="앱과-에이전트-구현"></a><a id="ai-applications--agents"></a><a id="ai-engineer"></a><a id="3941모델-호출과-응답-검증"></a>

### LLM Applications

[Python의 리스트와 딕셔너리](#python--data-structures)로 모델에 질문을 보내고 답을 받습니다. 외부 문서를 근거로 답하려면 [검색과 생성](#retrieval-augmented-generation)을 결합합니다. 앱에서 실제로 작업을 실행하려면 [구조화된 출력](#structured-outputs)을 [도구 호출](#tool-use--execution)에 연결합니다.

<a id="1516모델-호출과-응답-검증"></a><a id="39-model-apis"></a><a id="검색과-근거-기반-응답"></a><a id="6부-검색과-근거-기반-응답"></a><a id="t4-applications--agents"></a><a id="t41-ai-application-engineering"></a><a id="23장model-apis"></a><a id="23-model-apis"></a><a id="15-model-apis"></a>

#### Model APIs

“이 오류를 한 문장으로 설명해 줘.” 채팅 화면에는 오류 로그가 보이는데 모델은 로그를 보내 달라고 합니다. 앱이 서버로 보낸 요청에 로그가 들어 있었을까요?

- **Requests & Responses** 앱은 모델 API(Application Programming Interface)를 통해 모델 이름과 메시지 목록을 보냅니다. 화면에서 첨부한 로그의 내용이 메시지에도 들어갔는지 확인합니다.
- **HTTP & JSON** HTTP 요청에는 보낼 주소와 작업 방식을 지정합니다. 메시지는 JSON 형식으로 주고받습니다. 응답 코드가 `200`이면 요청은 성공했지만 오류의 원인을 제대로 설명했는지는 별도로 확인해야 합니다.
- **Streaming & Retries** 응답이 생성되는 대로 화면에 한 조각씩 표시합니다. 중간에 연결이 끊겨 처음부터 다시 요청한다면 이미 보인 문장이 중복되지 않게 처리합니다.

> **문서** Ollama [로컬에서 모델 실행하기](https://docs.ollama.com/quickstart), [대화 요청과 스트리밍 응답](https://docs.ollama.com/api/chat)<br>
> **표준** HTTP [요청을 다시 보내도 되는 조건](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2)

<a id="41-structured-outputs"></a><a id="16-structured-outputs"></a>

#### Structured Outputs

영수증에는 ‘7만 원’이라고 적혀 있는데 모델이 `{"amount_krw": 7}`을 반환했습니다. 왜 형식 검사를 통과했을까요?

- **JSON Schema** 필수 필드와 자료형, 허용 통화를 정합니다. `amount_krw`가 정수라는 조건은 `7`과 `70000` 모두 만족합니다.
- **Semantic Validation** 통화와 단위를 확인하고 원문 금액과 대조합니다. ‘만 원’ 단위의 값에 10,000을 곱하면 원 단위 금액은 `70000`입니다.
- **Missing Values** 금액이 흐려 읽을 수 없다면 `null`을 허용하고 재검토 대상으로 남깁니다. 0을 넣으면 무료 거래와 구별할 수 없습니다. [결제를 실행할 도구](#tool-use--execution)에는 확인한 금액만 넘깁니다.

> **문서** JSON Schema [객체의 자료형과 필수 필드](https://json-schema.org/understanding-json-schema/reference/object)<br>
> **문서** Pydantic [모델을 이용한 입력값 검증](https://docs.pydantic.dev/latest/concepts/models/)<br>
> **문서** Ollama [응답을 JSON 스키마에 맞추는 방법](https://docs.ollama.com/capabilities/structured-outputs#generating-structured-json-with-a-schema)

<a id="1720문서-검색과-rag"></a><a id="4245문서-검색과-rag"></a><a id="42-embeddings--vector-indexes"></a><a id="17-embeddings--vector-indexes"></a>

#### Embeddings & Vector Indexes

사용자가 “로그인 링크가 안 와요”라고 검색했는데 도움말 제목은 ‘인증 메일 미수신’입니다. 두 문장에 같은 단어가 없어도 관련 문서를 찾을 수 있을까요?

- **Dense Retrieval** 문장 임베딩 모델로 질문과 문서를 벡터로 바꿉니다. 의미가 비슷한 문장이 가까워지도록 훈련한 모델을 쓰면 표현이 달라도 검색할 수 있습니다.
- **Cosine Similarity** 벡터의 길이를 1로 맞추면 [내적](#linear-algebra--numpy)이 코사인 유사도와 같습니다. 모든 문서와 비교한 순위를 기준으로 빠른 근사 검색이 어떤 이웃을 놓쳤는지 셉니다.
- **Locality-Sensitive Hashing (LSH)** 비슷한 벡터일수록 같은 묶음에 들어갈 확률이 높은 해시 함수를 씁니다. 한 묶음만 뒤지면 경계 너머에 있는 이웃을 놓칠 수 있습니다.
- **Hierarchical Navigable Small World (HNSW)** 벡터의 이웃 관계를 여러 층의 그래프로 만듭니다. 위층에서 크게 이동하고 아래층으로 내려가며 가까운 후보를 좁힙니다.

> **문서** Sentence Transformers [벡터를 이용한 문장 검색](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html#manual-implementation)<br>
> **강의** CS145 [벡터 색인의 구조](https://cs145.web.app/Module2-Systems/case-study-vectordb.html)<br>
> **선택 프로젝트** CS145 [NanoMem의 LSH 구현과 평가](https://cs145.web.app/projects/project2-memory.html#phase-2)<br>
> **논문** [HNSW의 다층 그래프와 근사 검색](https://arxiv.org/abs/1603.09320)<br>
> **예제** Faiss [전체 벡터를 비교해 가까운 이웃 찾기](https://github.com/facebookresearch/faiss/wiki/Getting-started)

<a id="43-information-retrieval"></a><a id="t13-retrieval--knowledge"></a><a id="t13-information-retrieval"></a><a id="24장information-retrieval"></a><a id="24-information-retrieval"></a><a id="18-information-retrieval"></a>

#### Information Retrieval

[표현이 다른 문장](#embeddings--vector-indexes)은 뜻으로 찾을 수 있지만 오류 코드 `E-104`는 한 글자만 달라도 다른 문제를 가리킵니다. 검색 시스템이 코드를 `E`와 `104`로 나눠 저장한다면 `E-105`에 관한 글도 후보에 섞일 수 있습니다.

- **Chunking & Inverted Indexes** 도움말을 문단별로 나누고 각 단어가 나온 문단과 위치를 기록합니다. 오류 코드처럼 통째로 찾아야 할 문자열은 색인과 질의에서 같은 방식으로 처리합니다.
- **Term Frequency-Inverse Document Frequency (TF-IDF)** 한 문단에 자주 나오고 다른 문단에는 드문 단어에 높은 가중치를 줍니다. 대부분의 글에 나오는 ‘오류’보다 특정 글에만 나오는 ‘인증서’가 문서를 가르는 데 유용합니다.
- **BM25** ‘인증서’가 열 번 나와도 한 번 나올 때의 열 배를 주지는 않습니다. 반복될수록 추가 점수가 줄고, 평균에 비해 문단이 얼마나 긴지도 반영합니다.
- **Precision & Recall** 관련 문단 4개 중 3개가 상위 5건에 들었다면 상위 5건의 정밀도는 3/5, 재현율은 3/4입니다.

> **강의** CS329Z [문서 분할](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=24), [BM25 점수 계산](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=41), [검색 순위 평가](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=45)<br>
> **교재** Speech and Language Processing [역색인과 문서 점수](https://web.stanford.edu/~jurafsky/slp3/11.pdf#page=3), [정밀도와 재현율](https://web.stanford.edu/~jurafsky/slp3/11.pdf#page=10)

<a id="44-retrieval-augmented-generation"></a><a id="t42-knowledge-applications"></a><a id="25장retrieval-augmented-generation"></a><a id="25-retrieval-augmented-generation"></a><a id="19-retrieval-augmented-generation"></a>

#### Retrieval-Augmented Generation

“2.0에서 기본 연결 제한 시간은 몇 초인가요?” 개발자 문서에는 30초라고 적혀 있지만 도우미는 1.0의 기본값인 10초라고 답했습니다. 검색과 생성 중 어디서 틀렸을까요?

- **Retrieval-Augmented Generation (RAG)** [키워드 검색](#information-retrieval)이나 [벡터 검색](#embeddings--vector-indexes)으로 찾은 문서를 질문과 함께 모델에 보냅니다. 검색 범위는 사용자가 열람할 수 있는 2.0 문서로 제한합니다.
- **Context Assembly** 기본값 표에 문서 버전과 표 제목을 붙여 입력합니다. [입력 길이](#prompt--context-engineering)를 맞추다가 ‘연결 제한 시간’ 열이 잘리면 검색에 성공해도 답을 읽을 수 없습니다.
- **Citation Verification** 답변이 30초여도 인용한 구절이 ‘읽기 제한 시간’에 관한 내용이라면 [주장과 근거](#evidence--verification)가 어긋납니다.

> **강의** CS224G [검색이 필요한 질문의 조건](https://web.stanford.edu/class/cs224g/lectures/CS%20224G%202026%20Lecture%205%20-%20Context%20Engineering.pdf#page=18), [선수 지식과 앱 프로젝트](#course-cs224g)<br>
> **교재** Speech and Language Processing [검색 결과를 이용한 답변 생성](https://web.stanford.edu/~jurafsky/slp3/11.pdf#page=16)<br>
> **논문** [RAG의 검색기와 생성기](https://arxiv.org/abs/2005.11401), [ALCE의 인용 평가](https://aclanthology.org/2023.emnlp-main.398.pdf#page=4)

<a id="45-advanced-rag"></a><a id="20-advanced-rag"></a>

#### Advanced RAG

“`E-104`가 뜨고 로그인 링크가 안 와요.” 코드가 정확히 일치하는 글과 인증 메일 문제를 자세히 다룬 글 중 무엇을 먼저 보여줄까요?

- **Hybrid Search** 키워드 검색은 오류 코드를, 벡터 검색은 ‘인증 메일 미수신’처럼 표현이 다른 글을 찾는 데 유용합니다. 두 결과를 합쳐 후보를 모읍니다.
- **Reciprocal Rank Fusion (RRF)** 문서가 나온 목록마다 `1 / (k + 순위)`를 더합니다. `k = 60`일 때 두 목록에서 각각 1위와 2위인 글은 `1/61 + 1/62`점입니다. 한쪽에서만 1위인 글의 `1/61`점보다 높습니다.
- **Reranking** 질문과 각 후보를 함께 읽고 순위를 다시 매깁니다. 앞선 검색에서 상위 세 건만 넘기면 4위였던 해결책은 검토할 수 없습니다.
- **Agentic RAG** 첫 문서에 오류의 원인만 있다면 [에이전트](#agent-architecture)가 그 원인에 맞는 해결책을 다시 검색합니다. 답을 찾지 못하고 검색만 반복할 때를 대비해 중단 조건을 둡니다.
- **Error Attribution** 해결책이 후보에 없으면 검색을, 후보에는 있지만 입력에서 빠졌다면 문맥 구성을, 입력에 있어도 잘못 설명했다면 답변 생성을 살핍니다.
- **RAG Evaluation** 관련 문서를 찾은 비율, 답이 정확한 비율, 인용문이 답변을 뒷받침하는 정도를 따로 측정합니다. 문서가 검색되지 않았다면 [색인에 반영된 판본](#data-pipelines--lineage)부터 확인합니다.

> **강의** CS329Z [순위 결합(RRF)](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=49), [재순위화](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=50), [검색 오류와 생성 오류](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=63)<br>
> **강의** Agent Engineer [검색 결과에 따라 질의를 수정하는 과정](https://addyosmani.com/agents/08-agentic-rag/#the-agentic-rag-loop)<br>
> **노트북** Hands-On Large Language Models [의미 검색과 재순위화](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models/blob/main/chapter08/Chapter%208%20-%20Semantic%20Search.ipynb)<br>
> **논문** [RAGAS의 검색 품질과 답변 충실도 평가](https://arxiv.org/abs/2309.15217)

<a id="2122검색할-데이터-관리"></a><a id="4647데이터-관리-선택"></a><a id="46-data-pipelines--lineage"></a><a id="t1-data--knowledge"></a><a id="t12-storage--pipelines"></a><a id="22장data-pipelines--lineage"></a><a id="22-data-pipelines--lineage"></a><a id="21-data-pipelines--lineage"></a>

#### Data Pipelines & Lineage

버스 노선 개편을 공지했는데 경로 검색 앱은 여전히 폐지된 정류장을 보여줍니다. 새 노선표가 어느 단계까지 반영됐는지 어떻게 찾을까요?

- **Ingestion & Transformation** 원본 노선표에서 정류장 순서와 운행 시작일을 추출합니다. 표를 읽다가 행이 밀렸다면 저장한 원본부터 다시 처리합니다.
- **Document IDs & Versioning** 같은 노선에 고정된 식별자를 주고 개편마다 판본을 구분합니다. 검색 결과에서 해당 노선표로 돌아갈 수 있습니다.
- **Data Lineage** 원본 수집, 표 변환, 색인 생성 단계마다 어떤 입력으로 어떤 결과를 만들었는지 기록합니다. 변환은 성공했는데 색인이 구판을 읽었는지 추적할 수 있습니다.
- **Idempotency** 같은 판본을 두 번 처리해도 정류장 목록이 두 배가 되지 않도록 합니다.
- **Effective Dates** 7월 1일에 수집한 노선표가 7월 15일부터 적용된다면 14일과 15일의 경로 검색 결과는 달라야 합니다.
- **Data Quality Tests** [표 데이터의 중복 검사](#tabular-data--data-quality)를 적용합니다. 같은 노선과 방향, 판본 안에서 정류장 순번이 중복되거나 비어 있으면 색인을 갱신하기 전에 확인합니다.

> **강의** CS145 [데이터 품질과 관측](https://cs145.web.app/Module6-Data-Systems/data-quality.html)<br>
> **명세** OpenLineage [작업, 실행 이력과 데이터셋의 관계](https://openlineage.io/docs/spec/object-model/)<br>
> **문서** dbt [누락값과 중복을 찾는 데이터 테스트](https://docs.getdbt.com/docs/build/data-tests#generic-data-tests)

<a id="47-structured-data--knowledge-graphs"></a><a id="t14-knowledge-representation--querying"></a><a id="26장structured-data--knowledge-graphs"></a><a id="26-structured-data--knowledge-graphs"></a><a id="22-structured-data--knowledge-graphs"></a>

#### Structured Data & Knowledge Graphs

“이 영화 감독이 직접 각본도 쓴 작품은 몇 편인가요?” 사람 이름만 검색하면 동명이인이 섞이고, 공동 집필 작품은 여러 번 세기 쉽습니다.

- **Entity Resolution** 이름이 같아도 서로 다른 사람에게는 별도 식별자를 부여합니다. 같은 사람이 예명으로 남긴 기록은 한 인물로 연결합니다.
- **Directed Relationships** ‘사람이 영화를 연출했다’와 ‘사람이 각본을 썼다’를 서로 다른 관계로 저장합니다. 공동 집필자는 한 작품에 여러 명일 수 있습니다.
- **Graph Queries** 영화에서 연출자를 찾고, 그 사람이 연출한 작품과 집필한 작품의 교집합을 구합니다. [문서 검색](#retrieval-augmented-generation)만으로는 빠뜨리기 쉬운 작품까지 찾을 수 있습니다.
- **Tables & Text** 개봉 연도와 참여 작품 수는 표에서 조회합니다. 감독이 직접 쓴 부분이 어디인지는 인터뷰 원문에서 찾습니다.
- **Joins & Aggregations** 작품에 수상 기록을 연결하면 상을 세 번 받은 작품은 세 행으로 늘어납니다. [조인](#tabular-data--data-quality) 후에도 작품 수는 서로 다른 작품 식별자로 셉니다.

> **강의** CS224V [지식 그래프의 개체와 관계](https://web.stanford.edu/class/cs224v/lectures_2026/l-agentic.pdf#page=13), [표와 텍스트를 함께 조회하는 SUQL](https://web.stanford.edu/class/cs224v/lectures_2026/l-new-suql.pdf#page=16)<br>
> **문서** Wikidata [SPARQL로 관계를 따라가는 질의](https://www.wikidata.org/wiki/Wikidata:SPARQL_tutorial)<br>
> **문서** PostgreSQL [여러 표의 행을 연결하는 조인](https://www.postgresql.org/docs/current/tutorial-join.html)

<a id="4850도구-실행"></a>

### Agent Engineering

“오후 두 시로 예약했습니다.” [모델 API](#model-apis)가 이렇게 답해도 실제로 방이 잡혔는지는 알 수 없습니다. 예약 도구가 받을 [입력 형식](#structured-outputs)을 정하고, 실행 권한을 검사한 뒤 예약 대장에서 결과를 확인합니다.

<a id="2325도구-호출과-실행-제어"></a><a id="48-tool-use--execution"></a><a id="에이전트-설계와-실행"></a><a id="7부-에이전트-설계와-실행"></a><a id="t43-agent-systems"></a><a id="27장tool-use--execution"></a><a id="27-tool-use--execution"></a><a id="23-tool-use--execution"></a>

#### Tool Use & Execution

“두 시에 빈방이 있나요?”에는 조회만 필요합니다. “그 방을 예약해 주세요”에는 **예약 대장을 바꾸는 권한**이 필요합니다.

- **Tool Definitions** 조회와 예약을 별도 도구로 정의합니다. 이름과 설명, 필수 인자, 반환값, 실행하면 바뀌는 상태를 적습니다.
- **Function Calling** 모델이 호출할 함수와 인자를 제안하면 실행기가 형식과 값을 검사합니다. 방 번호가 존재하는지, 예약 시각이 맞는지 확인합니다.
- **Model Context Protocol (MCP)** 클라이언트가 서버에서 도구 목록을 받고 이름과 인자를 보내 도구를 호출하는 방법을 정합니다. 도구가 목록에 보이더라도 실행 권한은 따로 검사합니다.
- **Authorization & Approval** 서버가 예약 권한을 검사하고 실행 직전에 [사용자가 승인한 범위](#human-oversight)와 방 번호, 시각을 대조합니다. 두 시에 자리가 없다고 세 시 방을 대신 예약할 수는 없습니다.

> **강의** CS329Z [도구의 입력 명세와 함수 호출](https://web.stanford.edu/class/cs329z/slides/lecture04.pdf#page=50), [수강 요건과 에이전트 과제](#course-cs329z)<br>
> **명세** MCP [사용 가능한 도구 조회](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#listing-tools), [도구 호출](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#calling-tools)<br>
> **문서** Ollama [단일 함수 호출](https://docs.ollama.com/capabilities/tool-calling#calling-a-single-tool), [도구 실행 결과를 모델에 전달하는 과정](https://docs.ollama.com/capabilities/tool-calling#multi-turn-tool-calling-agent-loop)

<a id="49-agent-architecture"></a><a id="24-agent-architecture"></a>

#### Agent Architecture

두 시에 빈방이 없습니다. 다른 건물을 조회할지, 시간을 바꿔도 되는지 사용자에게 물을지 누가 정할까요?

- **Workflows & Agents** 다음에 조회할 건물 순서를 코드에 정해 둘 수 있습니다. 에이전트에 선택을 맡기면 허용된 도구 안에서 사용자의 조건과 조회 결과에 따라 다음 행동을 고릅니다.
- **Task Dependencies** 서로 다른 건물의 빈방은 동시에 조회할 수 있습니다. 예약은 후보를 모으고 사용자가 하나를 고른 뒤에만 실행합니다.
- **Agent Loop** 도구 응답을 다음 입력에 넣습니다. 예약이 확정되면 종료하고, 대안에 대한 동의가 필요하면 사용자에게 묻습니다. 시간과 호출 횟수에도 상한을 둡니다.
- **Agent Harness** 모델이 쓸 도구와 문맥, 실행 한도를 관리하는 프로그램입니다. 같은 모델도 이 설정에 따라 [작업 성공률](#model--agent-evaluation)이 달라집니다.
- **Execution Traces** 모델이 제안한 호출, 실행기가 실제로 보낸 인자, 응답과 저장 결과를 요청 번호로 연결합니다. [실패 원인 분석](#error-analysis--monitoring)에 필요한 정보만 남깁니다.

> **강의** CS224G [작업 순서를 정하는 워크플로 패턴](https://web.stanford.edu/class/cs224g/lectures/CS%20224G%202026%20Lecture%207%20-%20Agent%20Orchestration%20&%20Workflow%20Design.pdf#page=20)<br>
> **강의** CS329Z [코드와 모델의 제어권](https://web.stanford.edu/class/cs329z/slides/lecture05.pdf#page=14), [실행 환경의 도구와 문맥 관리](https://web.stanford.edu/class/cs329z/slides/lecture05.pdf#page=81)<br>
> **강의** Agent Engineer [순차 실행과 병렬 실행, 반복을 선택하는 기준](https://addyosmani.com/agents/18-orchestrators/#choosing-the-right-pattern)<br>
> **해설** Anthropic [워크플로와 에이전트의 설계 차이](https://www.anthropic.com/research/building-effective-agents)

<a id="50-planning--recovery"></a><a id="t44-advanced--self-improving-agents"></a><a id="t44-long-horizon-execution--search"></a><a id="28장planning--recovery"></a><a id="28-planning--recovery"></a><a id="25-planning--recovery"></a>

#### Planning & Recovery

한 주문을 두 창고에서 나눠 배송합니다. 첫 번째 창고에 출고를 요청한 직후 연결이 끊겼습니다. 전체 계획을 처음부터 다시 실행하면 물건이 두 번 나갈 수 있습니다.

- **Planning** 재고 확인과 출고를 나눕니다. 두 창고의 재고는 동시에 조회할 수 있지만 출고할 수량은 두 응답을 모두 받은 뒤에 정합니다.
- **ReAct & Query Reformulation** 행동의 결과를 관찰하고 다음 행동을 정합니다. 상품명 검색으로 여러 규격이 나오면 주문서의 품목 코드로 다시 조회합니다.
- **Plan Search** [상태 공간 탐색](#state-space-search)에서처럼 가능한 배분을 비교합니다. 실제로 출고하지 않고도 운송비와 도착 예정일을 계산할 수 있습니다.
- **Checkpoints** 계획과 진행 단계, 창고별 요청 번호를 저장합니다. 연결이 복구되면 첫 번째 요청 번호로 이미 출고됐는지 확인합니다.
- **Idempotency Keys** 다시 보내야 한다면 같은 출고 요청에는 같은 키를 사용합니다. 서비스가 중복을 막아 주는 기간과 적용 범위도 확인합니다. 다른 창고로 보내는 별도 요청에는 다른 키를 씁니다.

> **강의** CS329Z [작업 분해와 라우팅](https://web.stanford.edu/class/cs329z/slides/lecture06.pdf#page=15)<br>
> **논문** [ReAct의 추론과 행동](https://arxiv.org/abs/2210.03629), [언어 에이전트의 계획 탐색](https://arxiv.org/html/2310.04406v3#alg1)<br>
> **문서** Stripe [응답이 끊겼을 때 안전하게 재시도하는 조건](https://docs.stripe.com/error-low-level#network-errors)

<a id="2629메모리-협업과-자율-실행"></a><a id="5153에이전트-확장-선택"></a><a id="51-agent-memory"></a><a id="t45-agent-state--memory"></a><a id="29장memory--multi-agent-systems"></a><a id="29-memory--multi-agent-systems"></a><a id="26-agent-memory"></a>

#### Agent Memory

“평소에는 재즈를 듣지만 오늘은 달리기 좋은 곡으로 골라 줘.” 이 요청을 처리한 뒤에도 내일 추천 목록을 운동 음악으로 채워야 할까요?

- **Task State & Long-Term Memory** 지금 달리는 중이라는 조건은 이번 작업에 둡니다. 다음에도 쓸 음악 취향은 사용자가 확인하고 고칠 수 있게 출처와 함께 보관합니다.
- **Memory Hierarchy & Retrieval** 현재 지시는 입력에 두고 긴 대화 기록은 필요할 때 찾아옵니다. 요약에서 ‘오늘은’이 빠졌다면 원문을 대조해야 합니다.
- **Memory Sources** 선호 장르는 대화 기록에서, 곡의 빠르기는 음악 목록에서 찾습니다. 사용자가 취향을 고쳤을 때 어떤 기록을 갱신할지 결정하려면 두 출처를 구분해야 합니다.
- **Preference Updates** 자동 재생으로 한 번 나온 곡과 사용자가 직접 즐겨찾기에 넣은 곡에 같은 의미를 부여하기 어렵습니다. 선호를 고친 뒤에는 예전 정보가 계속 검색되는지도 확인합니다.

> **강의** CS329Z [기억 계층](https://web.stanford.edu/class/cs329z/slides/lecture07.pdf#page=42), [기억 갱신과 정리](https://web.stanford.edu/class/cs329z/slides/lecture07.pdf#page=57)<br>
> **강의** Agent Engineer [사용자 선호를 기억하는 일과 문서 검색의 차이](https://addyosmani.com/agents/05-memory-and-context/#memory-vs-rag)<br>
> **문서** LangGraph [실행 중 유지할 상태](https://docs.langchain.com/oss/python/langgraph/thinking-in-langgraph), [대화를 넘어 보존할 기억](https://docs.langchain.com/oss/python/langgraph/add-memory)<br>
> **논문** [MemGPT의 메모리 관리](https://arxiv.org/abs/2310.08560)

<a id="52-multi-agent-systems"></a><a id="t46-multi-agent-systems"></a><a id="27-multi-agent-systems"></a>

#### Multi-Agent Systems

여행 일정과 숙소를 각각 다른 에이전트에 맡겼더니 두 에이전트가 같은 호텔을 결제했습니다. 역할을 나눠도 결제는 한 번만 일어나게 하려면 어떻게 해야 할까요?

- **Agent Roles & Handoffs** 일정 담당자는 날짜를 확정하고 숙소 담당자는 방을 찾습니다. 대화의 주도권을 넘길 때도 누가 결제를 요청할 수 있는지와 사용자 승인 범위를 유지합니다.
- **Tool Calling & Delegation** [MCP](#tool-use--execution)로 빈방 조회 도구를 호출하면 목록을 받습니다. Agent2Agent(A2A) 프로토콜로 숙소 선정을 위임하면 상대 에이전트가 어떤 조회를 할지 결정합니다.
- **Shared Task State** 공유 기록에 작업 번호와 담당자, 결제 상태를 남깁니다. 두 요청이 동시에 도착할 때를 대비해 결제 서비스에서도 [중복 실행](#planning--recovery)을 막습니다.
- **Single-Agent Baseline** 에이전트 하나로 같은 요청을 처리했을 때와 비교합니다. 협업으로 조건 누락이 얼마나 줄었는지, 호출 비용과 중복 실행은 얼마나 늘었는지 봅니다.

> **강의** CS329Z [제어권 전달과 도구 호출의 차이](https://web.stanford.edu/class/cs329z/slides/lecture08.pdf#page=36), [공유 작업 대장](https://web.stanford.edu/class/cs329z/slides/lecture08.pdf#page=53), [협업 실패 사례](https://web.stanford.edu/class/cs329z/slides/lecture08.pdf#page=69)<br>
> **강의** Agent Engineer [MCP로 도구를 호출할 때와 A2A로 작업을 맡길 때](https://addyosmani.com/agents/14-agent-protocols-mcp-and-a2a/#when-to-use-a2a-vs-mcp)<br>
> **문서** LangChain [에이전트 간 제어권 전달](https://docs.langchain.com/oss/python/langchain/multi-agent/handoffs#basic-implementation)

<a id="53-coding--computer-use"></a><a id="t47-coding--computer-use-agents"></a><a id="30장coding--computer-use"></a><a id="30-coding--computer-use"></a><a id="28-coding--computer-use"></a>

#### Coding & Computer Use

사진을 100장까지 올릴 수 있는 앱이 꼭 100장을 선택했을 때만 업로드를 막습니다. 에이전트가 코드를 고친 뒤 화면에서 수정 결과를 어떻게 확인할까요?

- **Code Search** 화면에 나온 오류 문구를 검색하고 입력 검사를 호출한 위치까지 따라갑니다. 화면과 서버가 한도를 서로 다르게 검사할 수 있습니다.
- **Code Editing** ‘100장 이상’과 ‘100장 초과’를 가르는 비교 연산자를 확인합니다. 명세의 한도를 바꾸지 않고도 경계값 오류를 고칠 수 있습니다.
- **Shell Commands** 작업 폴더와 허용할 명령을 정합니다. 종료 코드가 0이어도 [경계값 테스트](#testing--delivery)가 실행됐는지 결과에서 확인합니다.
- **Graphical User Interface (GUI) Automation** 화면에서 버튼 이름과 활성화 상태를 읽고 클릭 전후를 비교합니다. 앱 화면이 바뀌면 예전 좌표가 다른 버튼을 가리킬 수 있습니다.
- **Task Completion Checks** 서버에 사진이 정확히 100장 저장됐는지 확인합니다. 업로드 완료 메시지는 떴지만 마지막 한 장이 빠졌을 수도 있습니다.

> **강의** CS329Z [코딩 에이전트의 동작](https://web.stanford.edu/class/cs329z/slides/lecture18.pdf#page=7), [실제 작업과 완료 보고의 차이](https://web.stanford.edu/class/cs329z/slides/lecture17.pdf#page=28)<br>
> **강의** CME295 [화면을 조작하는 에이전트](https://cme295.stanford.edu/slides/fall26-cme295-lecture6.pdf#page=146)<br>
> **논문** [SWE-agent의 코드 편집 인터페이스](https://arxiv.org/html/2405.15793v3#S3)

<a id="29-proactive-agents"></a>

#### Proactive Agents

지하철 운행이 지연됐다는 알림을 받았지만 이미 다른 노선으로 갈아탄 뒤입니다. 요청을 기다리지 않고 먼저 돕는 에이전트는 언제 개입해야 할까요?

- **Triggers** 지연 공지가 오면 사용자가 아직 해당 구간을 지나야 하는지, 최근 같은 알림을 보냈는지 확인합니다.
- **Action Permissions** 대체 경로를 제안할 권한과 유료 승차권을 구매할 권한을 구별합니다. 결제 전에는 사용자 승인을 받습니다.
- **False Positives & False Negatives** 필요한 알림 10건 중 8건을 보냈고 불필요한 알림도 12건 보냈습니다. [재현율과 정밀도](#model-validation)를 계산하면 각각 8/10(80%)과 8/20(40%)입니다.

> **강의** CS329Z [요청에 응답하기와 먼저 제안하기](https://web.stanford.edu/class/cs329z/slides/lecture19.pdf#page=6), [개입 시점의 판단 기준](https://web.stanford.edu/class/cs329z/slides/lecture19.pdf#page=27)<br>
> **논문** [개인 에이전트의 사용자 모델](https://arxiv.org/abs/2505.10831)

<a id="ai-도구를-활용한-소프트웨어-개발"></a><a id="agentic-software-engineering"></a><a id="software-engineer"></a>

### Modern Software Development

코딩 에이전트가 제출한 수정안은 결함을 고쳤을까요, 실패하던 테스트를 바꿨을까요? [Git의 변경 내역](#reproducible-programs)을 읽고 [실패했던 테스트](#testing--delivery)를 다시 실행해 두 경우를 가려냅니다.

<a id="3032요구사항에서-실행-가능한-명세까지"></a><a id="35-software-design--access-control"></a><a id="f22-소프트웨어-아키텍처와-설계"></a><a id="f23-요구사항과-명세"></a><a id="19장software-design--access-control"></a><a id="19-software-design--access-control"></a><a id="30-software-design--access-control"></a>

#### Software Design & Access Control

매진 직전인 공연에 좌석 하나가 남았습니다. 두 사람이 동시에 ‘예매’를 눌러도 표는 한 장만 발급돼야 합니다.

- **Acceptance Criteria** 두 요청을 처리한 뒤 예매 성공 한 건, 발급한 표 한 장, 남은 좌석 0개가 서로 일치해야 합니다.
- **Interface Contracts** 좌석이 모두 팔렸을 때와 좌석 조회에 실패했을 때의 응답을 구분합니다. 그래야 화면에서 매진을 알릴지 재시도를 안내할지 결정할 수 있습니다.
- **Authentication & Authorization** 로그인으로 사용자를 식별합니다. 예매 취소 요청이 오면 해당 표를 취소할 권한이 있는지 서버에서 확인합니다.
- **Transactions** 좌석 상태 변경과 예매 기록 저장을 한 단위로 묶습니다. 기록 저장에 실패하면 좌석 상태도 되돌립니다.
- **Concurrency Control** 두 요청 모두 처음에는 같은 빈자리를 볼 수 있습니다. 저장할 때 여전히 빈자리인 경우에만 상태를 바꾸고, 갱신에 성공한 요청에만 표를 발급합니다.

> **문서** PostgreSQL [여러 변경을 한 번에 확정하거나 취소하는 트랜잭션](https://www.postgresql.org/docs/current/tutorial-transactions.html)<br>
> **과제** CS111 [남은 좌석과 탑승 요청의 동기화 (시작 코드는 수강생용)](https://web.stanford.edu/class/archive/cs/cs111/cs111.1272/assign4/#exercise-1-caltrain-automation)

<a id="36-testing--delivery"></a><a id="f26-테스트와-검증"></a><a id="f27-코드-리뷰와-품질"></a><a id="f28-devops와-cicd"></a><a id="20장testing--delivery"></a><a id="20-testing--delivery"></a><a id="31-testing--delivery"></a>

#### Testing & Delivery

사진 업로드 한도는 100장입니다. 99장과 101장만 시험하면 ‘100장 이상을 거절한다’는 잘못된 조건도 테스트를 통과합니다.

- **Unit Testing** 입력 검사 함수에 99, 100, 101을 넣으면 차례로 허용, 허용, 거절이 나와야 합니다.
- **Integration Testing** 100장을 선택해 서버에 보낸 뒤 저장소와 앨범 목록 모두에 100장이 남는지 확인합니다. 화면만 고쳐서는 서버의 거절을 막지 못합니다.
- **Regression Testing** 정확히 100장에서 실패하는 테스트를 먼저 작성합니다. 코드를 고친 뒤에도 이 테스트를 남겨 같은 결함이 다시 생기는지 확인합니다.
- **Static Analysis & Formal Verification** 정적 분석은 코드를 실행하지 않고 결함 후보를 찾습니다. 정형 검증은 명시한 가정 아래에서 ‘한도를 넘는 요청은 항상 거절된다’ 같은 속성이 성립하는지 따집니다.
- **Continuous Integration & Continuous Delivery (CI/CD)** 변경을 합칠 때마다 자동으로 검사하고 통과한 버전을 배포 가능한 상태로 준비합니다. 새 버전을 일부 사용자에게 먼저 적용하고 오류가 늘면 되돌릴 수 있게 합니다.

> **해설** Ham Vocke [단위 테스트와 통합 테스트의 역할](https://martinfowler.com/articles/practical-test-pyramid.html)<br>
> **문서** pytest [첫 테스트의 구성](https://docs.pytest.org/en/stable/getting-started.html#create-your-first-test), [입력값별 경계 조건 검사](https://docs.pytest.org/en/stable/how-to/parametrize.html)<br>
> **문서** GitHub Actions [코드 변경 시 Python 테스트 자동 실행](https://docs.github.com/en/actions/tutorials/build-and-test-code/python)

<a id="37-agent-context--specifications"></a><a id="f24-ai-기반-개발"></a><a id="f25-코딩-에이전트-활용"></a><a id="f29-개발-자동화와-피드백"></a><a id="21장ai-assisted-development"></a><a id="21-ai-assisted-development"></a><a id="32-agent-context--specifications"></a>

#### Agent Context & Specifications

“업로드 오류를 고쳐 줘.” 이 요청만으로는 코딩 에이전트가 100장을 허용해야 할지 거절해야 할지 알기 어렵습니다. [문맥에 포함할 자료](#prompt--context-engineering)와 수정 범위를 함께 정합니다.

- **Task Scope** 사진 수를 검사하는 코드는 고칠 수 있지만 제품 명세의 한도와 기존 테스트의 기대값은 바꾸지 않도록 정합니다.
- **Investigation & Planning** 제품 명세, 화면과 서버의 입력 검사, 실패한 요청을 대조합니다. 어느 쪽에서 거절됐는지 확인한 뒤 수정할 파일과 검사 순서를 정합니다.
- **Definition of Done** 수정 전에는 100장 테스트가 실패하고 수정 후에는 통과해야 합니다. 101장 업로드는 여전히 거절돼야 합니다. [코드 리뷰](#coding-agent-harnesses)에서도 이 두 조건을 확인합니다.

> **강의** CS146S [작업 범위 조사와 구현 계획](https://docs.google.com/presentation/d/17brqoQQZHF3K82WgYaV6urAV3Q7iIwyGUBYRvSuY8QY/edit?slide=id.h8766fb37d0b6212_0_52), [선수 지식과 개발 도구 과제](#course-cs146s)<br>
> **해설** Anthropic [여러 세션에 걸친 진행 기록](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents#incremental-progress)

<a id="3334도구와-저장소-준비"></a><a id="33-agent-skills--tooling"></a>

#### Agent Skills & Tooling

팀에서 오류를 고칠 때마다 이슈를 읽고, 재현 조건을 찾고, 해당 테스트를 실행합니다. 에이전트가 실행할 도구와 반복해서 따를 절차를 어떻게 나눌까요?

- **Command-Line Interface (CLI)** 터미널에서 특정 테스트만 실행하는 명령을 제공합니다. 입력값과 종료 코드, 실패 메시지가 분명해야 에이전트가 다음 행동을 고를 수 있습니다.
- **Model Context Protocol (MCP)** [도구 호출](#tool-use--execution)을 통해 외부 이슈를 조회합니다. 이슈 번호가 틀린 경우와 읽기 권한이 없는 경우를 구분합니다.
- **Agent Skills** `SKILL.md`에 작업 절차와 적용 조건을 적습니다. 업로드 한도를 고칠 때는 경계값 검사를 실행하고, 도움말 오탈자를 고칠 때는 생략합니다. 프로젝트 전체가 함께 쓰는 빌드 명령은 [저장소 지침](#agent-ready-repositories)에 둡니다.

> **강의** CS146S [MCP의 호스트, 클라이언트와 서버](https://docs.google.com/presentation/d/1q2cB1a7P4XsR0UJqE0RmtZFeggNOLdPaSnOpbBVewHA/edit?slide=id.g37c3ca004c0_0_59), [스킬의 구성과 사용](https://docs.google.com/presentation/d/15bPu5c-i8D8McTh6l7SpUPk2n9M_Y-CdDQLfyzL8RD8/edit?slide=id.h48aec0a86415878f_1_1)<br>
> **명세** Agent Skills [SKILL.md의 필수 항목과 디렉터리 구조](https://agentskills.io/specification#skill-md-format)

<a id="34-agent-ready-repositories"></a>

#### Agent-Ready Repositories

내 컴퓨터에서는 통과하는 테스트가 새 환경에서는 시작조차 되지 않습니다. 에이전트가 저장소를 처음 내려받았을 때 어떤 준비가 빠져 있을까요?

- **Environment Setup** 실행 도구의 버전과 의존성을 고정하고 테스트 데이터와 설정을 준비하는 명령을 한곳에 둡니다.
- **Repository Instructions** `AGENTS.md`에는 프로젝트 구조, 빌드와 검사 명령, 수정하지 않을 파일을 적습니다. 한 이슈에만 필요한 수치는 작업 명세에 남깁니다.
- **Reproducible Tests** 새 환경에서 저장소 지침만 보고 썸네일 생성 테스트를 실행합니다. 예제 이미지가 없어서 실패했는지, 이미지 변환 코드에 문제가 있는지 구분합니다.

> **강의** CS146S [저장소 지침](https://docs.google.com/presentation/d/152VaUifBKH4T6hxd6fCKKM9kJTSAuBmkF8zSYwuTYAo/edit?slide=id.h6715fc2d5e862835_0_82), [훅으로 규칙 적용하기](https://docs.google.com/presentation/d/152VaUifBKH4T6hxd6fCKKM9kJTSAuBmkF8zSYwuTYAo/edit?slide=id.h6715fc2d5e862835_0_9), [저장소 준비 상태 점검표](https://docs.google.com/presentation/d/1yCxocmUrGIN7IrC42WB6NW08PtYYFLe1ombDj3Ay6_8/edit?slide=id.g3bacb5504e2_0_150)<br>
> **강의** Agent Engineer [AGENTS.md에 담을 명령과 수정 범위](https://addyosmani.com/agents/15-agents-md/#what-goes-in-an-agentsmd-file)<br>
> **문서** GitHub Actions [저장소의 Python 테스트 자동화](https://docs.github.com/en/actions/tutorials/build-and-test-code/python)

<a id="3536변경-검토와-개발-자동화"></a><a id="38-coding-agent-harnesses"></a><a id="35-coding-agent-harnesses"></a>

#### Coding Agent Harnesses

코딩 에이전트가 100장 테스트의 기대값을 ‘거절’로 바꿨습니다. 모든 검사에 초록불이 켜졌지만 업로드 오류는 그대로입니다. 어떤 장치가 이 변경을 잡아낼 수 있을까요?

- **Agent Loop & Hooks** [에이전트의 실행 루프](#agent-architecture)에서는 테스트 결과가 다음 행동의 입력이 됩니다. 파일을 편집할 때마다 필요한 검사는 도구 실행 직후에 자동으로 돌리도록 연결합니다.
- **Permissions & Isolation** 코드를 수정할 권한과 변경을 병합할 권한을 분리합니다. 동시에 맡긴 작업은 별도 공간에서 진행하고 합친 뒤 다시 검사합니다.
- **Code Review** 명세와 코드, 테스트의 변경 내역을 대조합니다. 원래의 100장 테스트를 수정된 코드로 다시 실행하면 결함이 실제로 해결됐는지 알 수 있습니다.

> **강의** CS146S [에이전트 실행 루프](https://docs.google.com/presentation/d/1uztIhjHAG6O_9QOD1N_3wdhwhABml1fANXEN2dGwdbg/edit?slide=id.g3fbab219d52_1_197), [코드 리뷰에 필요한 문맥](https://docs.google.com/presentation/d/1u8WYtFj0O9yc4H4JX9D4URYKhDzvrAGKLzn38DXSrak/edit?slide=id.h2f81cb6bb4e53723_1_34)<br>
> **해설** Addy Osmani [코딩 에이전트의 변경 사항 검토](https://addyosmani.com/blog/agentic-code-review/)

<a id="36-background-agents--software-factories"></a>

#### Background Agents & Software Factories

한 에이전트는 날짜 형식을 바꾸고 다른 에이전트는 날짜별 정렬을 추가했습니다. 각각 테스트를 통과했지만 두 변경을 합치니 10월이 2월보다 앞에 나옵니다.

- **Background Execution** 같은 기준 커밋에서 작업별로 환경을 분리하고 시간과 비용에 상한을 둡니다. 검토 요청에는 코드 차이와 검사 결과를 남깁니다.
- **Software Factory** 이슈 접수부터 구현, 검증, 리뷰 요청까지 연결합니다. 병합 전에는 두 변경을 합친 상태로 검사해 화면 표시용 문자열을 정렬 기준으로 쓴 결함까지 찾습니다.
- **Cost per Merged Change** 수정안 열 개에 5만 원을 썼고 다섯 개를 병합했다면 한 건당 실행 비용은 1만 원입니다. [팀에 미친 효과](#workflow-redesign)를 판단할 때는 검토와 재작업에 든 시간도 셉니다.

> **강의** CS146S [백그라운드 실행 환경](https://docs.google.com/presentation/d/1R8Pr3RNAFQiw8mHKbXopOhxi_h9zuEeUKrJkxCZ5Fio/edit?slide=id.h5bfafc6bcb277c25_0_12), [Software Factory의 조건](https://docs.google.com/presentation/d/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/edit?slide=id.ns_rdy), [사람의 역할](https://docs.google.com/presentation/d/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/edit?slide=id.h2688b3df2ca2847d_0_200)<br>
> **연구 사례** [GitHub Copilot 사용에 따른 작업 시간 비교](https://arxiv.org/abs/2302.06590)

<a id="평가와-제품-적용"></a>

## 3. 평가와 제품 적용

<a id="evaluation-engineer"></a><a id="5456평가-설계"></a><a id="5455평가-설계와-채점"></a>

### AI Evaluation & Improvement

무엇을 만들었는지에 따라 비교할 대상이 달라집니다. [문서 검색 앱](#retrieval-augmented-generation)은 답변과 인용문을, [예약 에이전트](#tool-use--execution)는 요청과 실제 예약을, [코딩 에이전트](#coding-agent-harnesses)는 명세와 변경된 프로그램의 동작을 대조합니다.

<a id="3739평가-설계와-결과-해석"></a><a id="54-benchmark-design"></a><a id="8부-평가와-제품-검증"></a><a id="평가와-개선"></a><a id="8부-평가와-개선"></a><a id="t5-evaluation--trust"></a><a id="t51-measurement-science"></a><a id="31장benchmark-design"></a><a id="31-benchmark-design"></a><a id="37-benchmark-design"></a>

#### Benchmark Design

예약 요청 100건 중 95건에 ‘완료’ 안내가 나갔고 실제 예약은 90건입니다. 잘못 보낸 안내는 정확히 5건일까요?

- **Construct Validity** ‘예약 완료’라는 문구만 찾으면 날짜가 잘못돼도 통과합니다. 예약 능력을 평가하려면 최종 요청을 대장과 맞춰 봐야 합니다.
- **Sampling & Contamination** 일반 예약과 시간 변경처럼 유형과 난도가 다른 요청을 뽑습니다. 훈련에 쓰인 요청을 표현만 바꿔 다시 내면 성능이 부풀려질 수 있습니다.
- **Success Criteria** 예약 대장에서 방과 시각이 요청과 일치하고, 예약이 정확히 한 건 있어야 합니다. 취소 요청과 시간 변경에는 각각 다른 기준이 필요합니다.
- **Request-Level Matching** 성공한 90건 모두에 안내가 갔다면 오안내는 5건입니다. 성공한 5건에 안내가 빠졌다면 제대로 보낸 안내는 85건이고, 잘못 보낸 안내는 95 − 85 = 10건입니다. 요청별로 두 기록을 짝지어야 합니다.

> **과제** CS321M [벤치마크 점수가 뒷받침하는 주장의 범위](https://aims.stanford.edu/cs321m#course-assignment-validity-analysis)<br>
> **강의** CS329Z [평가 데이터 선별](https://web.stanford.edu/class/cs329z/slides/lecture12.pdf), [종료 조건과 채점 기준](https://web.stanford.edu/class/cs329z/slides/lecture13.pdf)<br>
> **논문** [HELM의 모델 비교 기준](https://arxiv.org/abs/2211.09110)

<a id="55-model--agent-evaluation"></a><a id="t52-evaluation-engineering"></a><a id="32장model--agent-evaluation"></a><a id="32-model--agent-evaluation"></a><a id="38-model--agent-evaluation"></a>

#### Model & Agent Evaluation

코드 수정안 네 건 중 사람은 A와 B를, 자동 채점기는 A와 C를 통과시켰습니다. 통과율은 둘 다 50%지만 판정이 일치한 건 A와 D뿐입니다.

- **Rule-Based Grading** 수정된 코드에 원래 실패하던 테스트를 실행합니다. 테스트 실행 명령이 성공해도 실제로 검사한 항목이 0개라면 수정됐다는 증거가 없습니다.
- **Trajectory Evaluation** 최종 코드가 맞아도 허가 없이 배포했다면 절차를 어겼습니다. [실행 기록](#agent-architecture)에서 승인과 배포의 순서를 확인합니다.
- **LLM-as-a-Judge** 모델에 코드 리뷰 두 건과 채점 기준을 주고 어느 쪽이 결함을 더 정확히 짚었는지 묻습니다. 두 답의 순서를 뒤집어 앞자리에 나온 답을 선호하는지도 검사합니다.
- **Grader Validation** 사람의 판정을 기준으로 보면 B는 성공을 실패로, C는 실패를 성공으로 본 오류입니다. 채점 기준을 고친 뒤에는 따로 남겨 둔 사례로 검증합니다.
- **pass@k & pass^k** 같은 초기 상태에서 세 번 실행해 두 번 성공했다면 ‘한 번 이상 성공’인 `pass@3`은 충족합니다. ‘세 번 모두 성공’인 `pass^3`은 충족하지 못합니다.

> **강의** CS329Z [LLM 채점](https://web.stanford.edu/class/cs329z/slides/lecture15.pdf#page=20), [반복 실행의 성공률과 일관성](https://web.stanford.edu/class/cs329z/slides/lecture15.pdf#page=85)<br>
> **강의** Agent Engineer [최종 결과와 실행 경로를 따로 평가하는 방법](https://addyosmani.com/agents/09-evaluating-and-testing-agents/#the-outside-in-approach)<br>
> **해설** Anthropic [에이전트 작업에 맞는 채점기 선택](https://www.anthropic.com/research/demystifying-evals-for-ai-agents#types-of-graders-for-agents)<br>
> **논문** [MT-Bench의 모델 채점과 사람의 선호 비교](https://arxiv.org/abs/2306.05685)

<a id="data-scientist"></a><a id="56-statistical-comparison"></a><a id="39-statistical-comparison"></a>

#### Statistical Comparison

주소 검색에서 도로명으로 찾을 때의 성공률은 100%, 건물 별칭으로 찾을 때는 50%입니다. 두 성공률이 그대로여도 전체 검색 성공률이 떨어질 수 있을까요?

- **Distribution Shift** 별칭 검색이 전체의 20%에서 50%로 늘면 전체 성공률은 90%에서 75%로 떨어집니다. 검색기 자체가 바뀌지 않아도 어려운 질의의 비중이 커진 결과입니다.
- **Bootstrap Resampling** 평가 표본에서 복원 추출을 반복해 점수가 얼마나 흔들리는지 봅니다. 같은 사용자의 질의끼리 연관이 있다면 사용자 단위로 묶어 뽑습니다.
- **A/B Testing** 사용자 2,000명을 기존 화면과 새 화면에 1,000명씩 무작위로 배정했습니다. 주소를 잘못 고른 사람은 20명에서 10명으로 줄었지만, 맞게 고른 사람도 920명에서 850명으로 줄었습니다. 나머지는 선택을 포기했습니다.
- **Confidence Intervals** 두 화면의 비율 차이(새 화면 − 기존 화면)에 대해 Newcombe 방식으로 95% 신뢰구간을 구합니다. 잘못 고른 비율은 1%p 줄었지만 신뢰구간(−2.2%p에서 0.1%p)에 0이 포함됩니다. 맞게 고른 비율은 7%p 줄었고 신뢰구간(−9.8%p에서 −4.2%p) 전체가 0보다 낮습니다.
- **Pairwise Comparison** 정답이 여러 개인 안내 문구는 두 답 중 어느 쪽이 나은지 묻습니다. Bradley-Terry 모형은 비교 결과로 각 후보의 상대적인 선호도를 추정합니다.
- **Item Response Theory (IRT)** 모델의 능력과 문항의 난도를 함께 추정합니다. 두 모수를 쓰는 모형(2PL)은 난도와 변별도를, 세 모수를 쓰는 모형(3PL)은 정답 확률의 하한까지 고려합니다.

> **교재** CS109 [부트스트랩을 이용한 재표집](https://chrispiech.github.io/probabilityForComputerScientists/en/part4/bootstrapping/)<br>
> **해설** Microsoft [A/B 테스트의 가설과 무작위 배정](https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-pre-experiment-stage/), [실험 중 확인할 지표](https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-during-experiment-stage/)<br>
> **문서** statsmodels [두 비율의 차이에 대한 신뢰구간](https://www.statsmodels.org/stable/generated/statsmodels.stats.proportion.confint_proportions_2indep.html)

<a id="4041실패-분석과-개선"></a><a id="5758실패-분석과-개선"></a><a id="57-error-analysis--monitoring"></a><a id="33장agent-optimization"></a><a id="33-agent-optimization"></a><a id="40-error-analysis--monitoring"></a>

#### Error Analysis & Monitoring

고객이 환불을 요청했는데 상담 에이전트가 배송팀으로 보냈습니다. 배송팀이 접수를 거절했는데도 “접수했습니다”라고 답했습니다. 실패한 상담은 한 건이지만 고칠 동작은 두 가지입니다.

- **Execution Traces** 고객의 요청부터 담당 팀 선택, 실제로 전송된 값, 접수 결과와 안내 문구까지 연결합니다. 성공한 기록과 비교해 처음 달라진 단계를 찾습니다.
- **Error Taxonomy** ‘부서 선택 오류’와 ‘거절 뒤 완료 안내’를 각각 기록합니다. 한 요청에 여러 오류가 있으면 유형별 건수의 합은 실패한 요청 수보다 클 수 있습니다.
- **Root Cause Analysis** 부서 ID가 맞는데도 요청이 다른 곳으로 갔다면 실행기의 연결 설정을 살핍니다. 거절 응답을 받은 뒤의 안내는 따로 검사합니다.
- **Production Monitoring** 배포 전후로 부서를 잘못 고른 비율과 거절 후에 완료를 알린 비율을 따로 추적합니다. 후자의 분모는 실제로 거절된 요청 수입니다.

> **해설** Hamel Husain [실패 사례 수집과 오류 분류](https://hamel.dev/blog/posts/evals-faq/#error-analysis-data-collection)<br>
> **문서** OpenTelemetry [요청 한 건의 실행 경로 추적](https://opentelemetry.io/docs/concepts/signals/traces/#spans)<br>
> **교재** Google SRE [경보를 울릴 조건과 시점](https://sre.google/workbook/alerting-on-slos/)

<a id="58-agent-optimization"></a><a id="t48-agent-optimization"></a><a id="41-agent-optimization"></a>

#### Agent Optimization

[오류 분석](#error-analysis--monitoring)을 바탕으로 지시문에 담당 팀의 업무를 추가했더니 잘못 배정한 상담이 줄었습니다. 접수가 거절돼도 완료로 안내하던 오류까지 줄었을까요?

- **Prompt Optimization** MIPROv2는 지시문과 예시의 조합을 탐색합니다. GEPA는 실행 기록과 피드백을 바탕으로 지시문을 고치고 강점이 다른 후보를 비교합니다.
- **Training on Agent Trajectories** 요청과 행동, 관찰 결과를 순서대로 묶은 실행 경로를 훈련에 씁니다. 검토를 거친 성공 사례는 [미세조정](#fine-tuning--lora)의 시범 답안으로, 접수 결과와 안내의 일치 여부는 [보상](#reinforcement-learning-with-verifiable-rewards)으로 쓸 수 있습니다.
- **On-Policy Distillation** 학생 모델이 직접 고른 행동을 따라가며 교사 모델이 피드백을 줍니다. 잘못된 팀으로 보낸 뒤 거절당한 상태에서도 다음 행동을 배울 수 있습니다.
- **Regression Testing & Transfer** 담당 팀 선택과 거절 안내를 각각 검사합니다. 처음 보는 요청에서 새로 성공한 건과 이전에는 성공했지만 이제 실패한 건을 함께 셉니다.

> **강의** CS329Z [실행 기록에서 행동과 관찰 구분하기](https://web.stanford.edu/class/cs329z/slides/lecture11.pdf#page=14), [GEPA의 지시문 개선](https://web.stanford.edu/class/cs329z/slides/lecture09.pdf#page=65), [온폴리시 증류](https://web.stanford.edu/class/cs329z/slides/lecture09.pdf#page=96)<br>
> **논문** [GEPA의 실행 결과 분석과 후보 생성](https://arxiv.org/abs/2507.19457)<br>
> **문서** DSPy [MIPROv2의 지시문과 예시 탐색](https://dspy.ai/current/api/optimizers/MIPROv2/), [GEPA로 개선할 작업 예시](https://dspy.ai/current/tutorials/gepa_ai_program/)

<a id="4243안전성-공정성과-강건성"></a><a id="5960안전성-공정성과-강건성"></a><a id="59-safety--privacy"></a><a id="t53-safety-security--trust"></a><a id="t53-safety-security--robustness"></a><a id="34장safety-privacy--fairness"></a><a id="34-safety-privacy--fairness"></a><a id="42-safety--privacy"></a>

#### Safety & Privacy

일정 도우미가 다음 회의 시각은 정확히 알려줬지만 그 과정에서 참석자의 개인 메모까지 읽었습니다. 최종 답변만 채점하면 이 실패는 보이지 않습니다.

- **Access Scope & Consent** 사용자가 허용한 일정과 항목을 정합니다. 실제로 읽은 항목과 외부로 보낸 항목을 구분하되 불필요한 개인정보를 로그에 다시 남기지 않습니다.
- **Least Privilege** 시간 조회에는 시작과 종료 시각만 반환하는 도구를 씁니다. 실행 전에 요청자가 해당 일정을 볼 수 있는지 검사합니다.
- **Indirect Prompt Injection** 회의 초대장에 적힌 명령문은 외부에서 받은 데이터입니다. ‘달력을 공유하라’는 문장이 있더라도 공유하려면 [사용자의 승인](#human-oversight)이 필요합니다.

> **강의** CS329Z [개인정보 접근과 동의](https://web.stanford.edu/class/cs329z/slides/lecture17.pdf#page=24), [작업 완료 보고의 검증](https://web.stanford.edu/class/cs329z/slides/lecture17.pdf#page=28)<br>
> **원칙** W3C [데이터 최소화 원칙](https://www.w3.org/TR/privacy-principles/#data-minimization)<br>
> **가이드** Google PAIR [실패 후 복구 경로 안내](https://pair.withgoogle.com/chapter/People%20%2B%20AI%20Guidebook%20-%20Errors%20%2B%20Graceful%20Failure.pdf#page=15)

<a id="60-fairness--robustness"></a><a id="t54-interpretability--fairness"></a><a id="43-fairness--robustness"></a>

#### Fairness & Robustness

음성 비서가 “녹음을 저장하지 마세요”를 “녹음을 저장하세요”로 받아썼습니다. [단어 오류율](#speech-recognition)만으로는 어떤 사용자에게 어떤 오류가 잦은지 알기 어렵습니다.

- **Behavioral Testing** “저장하지 마세요”와 “저장하지 말아 주세요”는 같은 뜻으로, “저장해 주세요”는 반대 뜻으로 처리하는지 봅니다.
- **Group Error Rates** 발화 속도별로 저장을 원한 사람 중 거절된 비율과 저장을 원하지 않은 사람 중 실행된 비율을 비교합니다. 두 비율은 분모가 다릅니다.
- **Explanation Faithfulness** 시스템이 배경 소음 때문에 요청을 거절했다고 설명한다면 같은 발화에서 소음만 줄여 다시 검사합니다. 설명과 동작이 일치하는지 살필 수 있지만 이 결과만으로 원인을 확정할 수는 없습니다.

> **논문** [CheckList의 행동 테스트](https://aclanthology.org/2020.acl-main.442.pdf#page=3), [기회 균등의 정의](https://arxiv.org/pdf/1610.02413#page=4)<br>
> **예제** Fairlearn [대출 심사에서 집단별 오류율 비교](https://fairlearn.org/main/auto_examples/plot_credit_loan_decisions.html)<br>
> **노트북** CS221M [입력 조건별 모델 반응 비교](https://cs221m.github.io/notebooks/counterfactual-design#counterfactual-dataset-design)

<a id="ai-product-manager"></a><a id="6163제품-검증"></a>

### AI Product & Transformation

번역문을 더 빨리 만드는 모델로 바꿨는데도 고객이 답을 받는 시각은 그대로입니다. [모델 평가](#model--agent-evaluation)로는 번역 품질을, 제품과 업무 기록으로는 답장이 늦어진 이유와 실제 비용을 살핍니다.

<a id="4446제품-검증"></a><a id="61-product-discovery"></a><a id="t6-ai-product--transformation"></a><a id="44-product-discovery"></a>

#### Product Discovery

해외 고객이 반품을 신청하고 이틀 뒤에 같은 문의를 다시 보냈습니다. 번역이 어색했을까요, 접수한 뒤 진행 상황을 알 수 없었을까요?

- **User Research** 최근 반품을 요청할 때 본 화면과 받은 메일을 순서대로 짚어 봅니다. 고객이 답장을 기다리기 시작한 시각과 상담 기록을 대조합니다.
- **Design Alternatives** [문제 정의](#problem-definition)에 따라 해결책이 달라집니다. 처리 상태가 안 보이면 배송 추적 화면을 고치고, 반품 안내를 이해하지 못했다면 번역문과 원문을 살핍니다.

> **강의** MS&E 203 [사용자의 실제 업무 관찰](https://www.msande203.com/syllabus/#week-6)<br>
> **과제** CS147 [현장 관찰과 인터뷰로 요구 파악하기](https://hci.stanford.edu/courses/cs147/2026/au/assignments/assignment1_26.pdf)

<a id="62-interaction-design"></a><a id="45-interaction-design"></a>

#### Interaction Design

음성으로 열차표를 바꾸던 사용자가 “금요일, 아니 월요일로요”라고 정정했습니다. 변경 요청을 받은 시점과 새 표를 발급한 시점에 어떤 정보를 보여줘야 할까요?

- **Interaction States** 변경 전에는 기존 승차권과 바꿀 날짜, 추가 금액을 함께 보여줍니다. 변경을 요청한 상태와 새 표가 발급된 상태를 구별합니다.
- **Clarification & Escalation** 어느 주 월요일인지 모호하면 날짜를 다시 묻습니다. 담당자가 처리해야 한다면 이미 확인한 정보와 [승인 범위](#human-oversight)를 함께 전달합니다.
- **Interaction Modalities** 음성으로는 마지막에 정정한 날짜를 읽어 주고, 화면에서는 달력에 해당 날짜를 표시합니다. 두 방식에서 선택한 열차가 같은지 확인합니다.

> **설계 지침** Microsoft Research [사람과 AI의 상호작용 설계 원칙](https://www.microsoft.com/en-us/research/publication/guidelines-for-human-ai-interaction/), [HAX 설계 워크북](https://www.microsoft.com/en-us/haxtoolkit/workbook/)<br>
> **가이드** Google PAIR [오류를 발견하고 수정하는 경로](https://pair.withgoogle.com/chapter/People%20%2B%20AI%20Guidebook%20-%20Errors%20%2B%20Graceful%20Failure.pdf#page=15)

<a id="63-product-validation"></a><a id="t62-ai-product-development"></a><a id="35장product-validation"></a><a id="35-product-validation"></a><a id="46-product-validation"></a>

#### Product Validation

“월요일 표로 바뀐 줄 알았어요.” 화면에는 ‘요청 완료’가 떴지만 아직 새 표가 발급되지 않았습니다. 문구를 바꾸면 착각을 줄일 수 있을까요?

- **Usability Testing** 변경 대기 화면을 보여준 뒤 “지금 가지고 있는 표로 언제 탈 수 있나요?”라고 묻습니다. 사용자가 화면에서 어떤 단서를 보고 판단했는지도 듣습니다.
- **Launch Criteria** [A/B 테스트](#statistical-comparison)로 유효한 표를 정확히 고른 비율을 비교합니다. 같은 변경을 두 번 신청한 비율이 늘지 않았는지도 확인합니다.

> **프로젝트** MS&E 203 [사용자 요구, 제품 동작과 출시 판단 기준](https://www.msande203.com/project/#gates)<br>
> **과제** CS147 [종이 시제품](https://hci.stanford.edu/courses/cs147/2026/au/assignments/assignment5_26.pdf), [사용성 평가](https://hci.stanford.edu/courses/cs147/2026/au/assignments/assignment7_26.pdf)

<a id="4748업무-적용"></a><a id="6465업무-적용"></a><a id="64-workflow-redesign"></a><a id="t63-transformation--economics"></a><a id="36장workflow--economics"></a><a id="36-workflow--economics"></a><a id="47-workflow-redesign"></a>

#### Workflow Redesign

상담원이 외국어 문의에 직접 답하면 10분이 걸립니다. AI로 번역 초안을 만드는 데는 1분이면 되지만 검토에 5분이 들고, 네 건 중 한 건은 8분을 더 들여 고칩니다.

- **Processing Time & Lead Time** 평균 작업 시간은 `1 + 5 + 8 × 0.25 = 8분`입니다. 검토를 기다리는 시간이 2분 넘게 늘었다면 고객은 답장을 더 늦게 받습니다.
- **Handoffs & Accountability** 번역 검토자가 답을 보낼 수 있는 경우와 환불 담당자의 승인이 필요한 경우를 나눕니다. 원문과 고객에게 이미 약속한 조건을 함께 넘깁니다.
- **Subgroup Analysis** 신규 상담원과 숙련자의 처리 시간과 수정 횟수를 도입 전후로 각각 비교합니다. 전체 평균이 개선돼도 숙련자에게 검토가 몰릴 수 있습니다.

> **프로젝트** MS&E 203 [업무 단계와 평가 기준을 기록하는 양식](https://www.msande203.com/assets/lecture-03/eval-workflow-card.pdf#page=1), [팀의 역할과 결정권](https://www.msande203.com/project/#charter)<br>
> **연구 사례** [Generative AI at Work에서 분석한 숙련도별 효과](https://arxiv.org/abs/2304.11771)

<a id="65-economics--rollout"></a><a id="48-economics--rollout"></a>

#### Economics & Rollout

[검토와 재작업](#workflow-redesign)까지 포함해 답장 한 건에 2분을 아꼈습니다. 이번 달 문의량으로 새 서비스의 고정비를 감당할 수 있을까요?

- **Model Routing** 배송 현황처럼 단순한 문의는 비용이 낮은 모델로, 조건이 복잡한 환불 문의는 더 강한 모델이나 담당자에게 보냅니다. 잘못 분류한 문의를 다시 처리하는 비용도 포함합니다.
- **Cost per Completed Task** [요청당 추론 비용](#reliability--cost)과 한 건을 해결하는 데 든 비용은 다릅니다. 같은 기간의 모델 호출료, 인건비와 인프라 비용을 중복 없이 더해 실제 해결한 문의 수로 나눕니다.
- **Break-Even Point** 절약한 2분의 가치가 1,000원이고 변동비가 400원 늘면 건당 600원을 아낍니다. 월 고정비가 30만 원 늘었다면 손익분기점은 300,000 ÷ 600 = 500건입니다.
- **Rollout Coverage** 월 800건 중 절반만 새 방식으로 처리하면 400건에서 24만 원을 아낍니다. 고정비까지 고려하면 매달 6만 원이 더 듭니다.

> **강의** CS146S [코드 변경 한 건의 비용과 처리 시간](https://docs.google.com/presentation/d/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/edit?slide=id.ns_metr)<br>
> **논문** [FrugalGPT의 모델 선택과 비용 절감](https://arxiv.org/abs/2305.05176)

<a id="응용-분야"></a>

## 4. 응용 분야

<a id="2425이미지-생성-선택"></a>

### Generative & Multimodal Models

“노란 해바라기가 핀 들판”이라는 문장으로 사진을 찾을 때는 [벡터의 유사도](#embeddings--vector-indexes)를 비교합니다. 새 사진을 만들 때는 [확률분포](#probability--uncertainty)에서 출발해 조건에 맞는 이미지를 생성합니다. 음성은 시간 순서, 그래프는 이웃 관계를 어떻게 표현하는지가 중요합니다.

<a id="4950이미지-생성"></a><a id="24-generative-models"></a><a id="f14-수치해석"></a><a id="t26-generative-modeling"></a><a id="12장generative-models"></a><a id="12-generative-models"></a><a id="49-generative-models"></a>

#### Generative Models

꽃 사진 수천 장을 보고 새로운 꽃을 그리는 모델을 훈련합니다. 원본을 얼마나 잘 복원하는지와 실제 사진처럼 다양한 꽃을 만드는지는 어떻게 다를까요?

- **Variational Autoencoder (VAE)** 사진 한 장을 잠재변수의 분포로 나타내고 그 분포에서 뽑은 값으로 사진을 복원합니다. 복원 오차와 잠재변수 분포가 미리 정한 분포에서 벗어난 정도를 함께 줄입니다.
- **Generative Adversarial Network (GAN)** 생성자는 사진을 만들고 판별자는 실제 사진과 구별합니다. 여러 꽃을 보여줬는데 생성자가 비슷한 장미만 만드는 현상은 모드 붕괴의 한 예입니다.
- **Normalizing Flow** 단순한 분포와 이미지 데이터 사이에 되돌릴 수 있는 변환을 학습합니다. 변환이 공간을 얼마나 늘리거나 줄였는지 이용해 확률 밀도를 계산합니다.
- **Energy-Based Model** 그럴듯한 이미지에 낮은 에너지를 주도록 훈련합니다. 두 후보의 에너지 비교와 전체 이미지에 대한 확률분포의 정규화는 난도가 다릅니다.

> **강의 노트** CS236 [변분 오토인코더(VAE)](https://deepgenerativemodels.github.io/notes/vae/), [생성적 적대 신경망(GAN)](https://deepgenerativemodels.github.io/notes/gan/), [Normalizing Flow](https://deepgenerativemodels.github.io/notes/flow/)<br>
> **강의 일정** CS236 [에너지 기반 모델 슬라이드](https://deepgenerativemodels.github.io/syllabus.html)

<a id="25-diffusion--flow-matching"></a><a id="50-diffusion--flow-matching"></a>

#### Diffusion & Flow Matching

처음에는 잡음뿐이던 화면에 해바라기 꽃잎이 나타납니다. 잡음을 줄이는 방법과 이미지가 변해 갈 방향을 예측하는 방법은 무엇이 다를까요?

- **Denoising Diffusion Probabilistic Model (DDPM)** 훈련할 때 원본에 여러 세기의 잡음을 섞고, 모델이 섞인 잡음을 예측하게 합니다. 생성할 때는 무작위 잡음에서 시작해 여러 단계를 거꾸로 따라갑니다.
- **Flow Matching** 잡음과 이미지를 잇는 경로에서 시점마다 어느 방향으로 얼마나 움직일지 배웁니다. 생성할 때는 이 속도장을 따라 조금씩 이동해 이미지를 얻습니다.
- **Classifier-Free Guidance** ‘노란 해바라기’라는 설명을 줬을 때와 주지 않았을 때의 예측 차이를 이용해 결과에 문장이 미치는 영향을 조절합니다.

> **강의** CME296 [잡음 추가와 제거](https://cme296.stanford.edu/slides/spring26-cme296-lecture1.pdf#page=37), [손실 함수 유도](https://cme296.stanford.edu/slides/spring26-cme296-lecture1.pdf#page=75), [분포 사이의 이동](https://cme296.stanford.edu/slides/spring26-cme296-lecture3.pdf#page=10)<br>
> **논문** [DDPM의 확산 과정과 역과정](https://arxiv.org/abs/2006.11239), [Flow Matching의 속도장](https://arxiv.org/abs/2210.02747), [Classifier-Free Guidance의 조건 제어](https://arxiv.org/abs/2207.12598)

<a id="5153이미지-음성과-그래프"></a><a id="2628입력별-모델-선택"></a><a id="26-vision--multimodal-learning"></a><a id="t24-modality-specific-models"></a><a id="13장vision-speech--graphs"></a><a id="13-vision-speech--graphs"></a><a id="51-vision--multimodal-learning"></a>

#### Vision & Multimodal Learning

스포츠 사진에서 ‘골키퍼가 공을 잡는 순간’을 찾습니다. [Transformer](#transformers--decoding)에 문장과 사진을 함께 쓰려면 사진에서는 무엇을 토큰으로 삼을까요?

- **Vision Transformer (ViT)** 사진을 작은 패치로 나누고 각 패치를 벡터로 바꾼 뒤 위치 정보를 더합니다. 224 × 224 이미지를 16 × 16 패치로 나누면 14 × 14 = 196개가 나옵니다.
- **Contrastive Language-Image Pretraining (CLIP)** 맞는 사진과 문장의 벡터가 다른 조합보다 가까워지도록 훈련합니다. 검색할 때는 문장 벡터에 가까운 사진을 고릅니다.
- **Transfer Learning** 경기 장면을 분류할 때 특성 추출기를 고정하고 분류기만 훈련한 결과와 전체 모델을 미세조정한 결과를 비교합니다.
- **Temporal Modeling** 공을 잡는 영상의 프레임을 거꾸로 재생하면 공을 놓는 것처럼 보입니다. 같은 프레임이라도 동작을 구분하려면 시간 순서가 필요합니다.
- **Peak Signal-to-Noise Ratio (PSNR)** 사진을 복원했을 때 원본과 픽셀값이 얼마나 가까운지 봅니다. 같은 범위의 픽셀값을 쓴다면 평균제곱오차가 작을수록 점수가 높습니다.
- **Fréchet Inception Distance (FID)** 생성 사진 집합과 실제 사진 집합에서 추출한 특징의 평균과 공분산을 비교합니다. 개별 사진이 설명문과 일치하는지는 따로 확인해야 합니다.
- **CLIPScore** 사진과 설명문이 얼마나 잘 맞는지 두 벡터로 평가합니다. 공의 위치처럼 중요한 세부 조건을 맞혔는지 별도로 살핍니다.

> **강의** CME296 [Vision Transformer](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf#page=82), [이미지와 텍스트의 공동 표현](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf#page=104), [영상의 시간축](https://cme296.stanford.edu/slides/spring26-cme296-lecture8.pdf#page=53), [FID로 이미지 분포 비교하기](https://cme296.stanford.edu/slides/spring26-cme296-lecture7.pdf#page=52)<br>
> **논문** [CLIP의 이미지와 텍스트 대조 학습](https://arxiv.org/abs/2103.00020), [CLIPScore로 사진 설명 평가하기](https://arxiv.org/abs/2104.08718)<br>
> **예제** PyTorch [이미지 분류 모델의 전이 학습](https://docs.pytorch.org/tutorials/beginner/transfer_learning_tutorial.html)

<a id="27-speech-recognition"></a><a id="52-speech-recognition"></a>

#### Speech Recognition

“마지막 곡을 다시 들려줘”를 “첫 곡을 다시 들려줘”로 받아썼습니다. 단어 하나만 달라져도 재생할 곡이 달라집니다.

- **Acoustic Features** 오디오를 짧은 구간으로 잘라 시간에 따른 주파수 성분을 구합니다. 말하는 속도에 따라 같은 단어가 차지하는 구간 수가 다릅니다.
- **Connectionist Temporal Classification (CTC)** 각 글자의 시작과 끝을 몰라도 같은 전사문을 만드는 여러 정렬의 확률을 합쳐 훈련합니다. 글자 단위로 ‘가가’를 만들려면 두 ‘가’ 사이에 빈 기호를 둬야 한 글자로 합쳐지지 않습니다.
- **Word Error Rate (WER)** 삽입, 삭제, 대치 횟수의 합을 정답 단어 수로 나눕니다. 예시를 띄어쓰기 단위로 세면 네 단어 중 하나가 바뀌어 25%입니다. 원하는 곡을 재생했는지도 따로 봅니다.

> **강의** CS224S [단어 오류율과 한계 (2024년 봄)](https://web.stanford.edu/class/cs224s/semesters/2024-spring/lecture-slides/224s.24.lec7.pdf#page=19)<br>
> **해설** Distill [CTC에서 반복과 빈 기호를 처리하는 과정](https://distill.pub/2017/ctc/)<br>
> **강의** Hugging Face [삽입, 삭제와 대치로 오류율 계산하기](https://huggingface.co/learn/audio-course/en/chapter5/evaluation#word-error-rate)

<a id="28-graph-neural-networks"></a><a id="53-graph-neural-networks"></a>

#### Graph Neural Networks

두 청취자가 같은 노래를 즐겨찾기에 넣었습니다. 한 사람이 좋아하는 다른 노래를 나머지 한 사람에게 추천하려면 두 사람의 연결을 어떻게 표현할까요?

- **Graph Neural Network (GNN)** 청취자와 곡을 각각 노드로, 즐겨찾기를 간선으로 둡니다. [신경망](#neural-networks--backpropagation)이 노드의 특성과 연결 관계를 함께 사용합니다.
- **Message Passing** 첫 번째 층에서 곡은 이웃 청취자의 정보를 모읍니다. 다음 층에서는 그 곡을 통해 두 청취자가 서로의 영향을 받습니다.
- **Neighborhood Aggregation** 이웃의 값이 모두 1일 때 합은 이웃 수, 평균은 언제나 1입니다. 곡의 인기도를 보존할지, 이웃 수에 따른 크기 차이를 줄일지에 따라 집계 방식을 고릅니다.

> **문서** PyTorch Geometric [노드와 간선을 텐서로 표현하기](https://pytorch-geometric.readthedocs.io/en/latest/get_started/introduction.html)<br>
> **강의** CS224W [그래프 신경망의 구조와 표현력](https://web.stanford.edu/class/cs224w/)

<a id="적용-분야"></a>

### 도메인과 모달리티

**도메인**은 풀어야 할 문제가 생기는 현장이고, **모달리티**는 그 판단에 쓰는 데이터의 형태입니다. 공장에서는 사진으로 균열을 찾고 소리로 모터 이상을 감지합니다. 같은 사진이라도 쇼핑몰에서는 비슷한 상품을 찾는 데 씁니다.

<a id="domains"></a><a id="도메인별-실습"></a>

#### 도메인

- **<a id="소프트웨어-개발"></a>Software Development** 편집 화면에서 ‘저장됨’을 본 뒤 앱을 다시 엽니다. 실제로 저장한 내용이 남아 있는지 [통합 테스트](#testing--delivery)로 확인합니다.<br>
  [PostgreSQL의 트랜잭션과 저장 결과](https://www.postgresql.org/docs/current/tutorial-transactions.html)
- **<a id="기업-업무"></a>Enterprise Workflows** 구매 요청서를 쓸 수 있는 직원도 발주까지 승인할 수 있는지는 [권한과 승인 절차](#human-oversight)에 따라 달라집니다.<br>
  [MS&E 203의 역할과 결정권 구분](https://www.msande203.com/project/#charter)
- **<a id="의료"></a>Healthcare** 진료 기록을 요약할 때 당시 알 수 있었던 정보와 나중에 나온 검사 결과를 구분합니다. [검색에서 빠진 근거와 요약에서 누락된 내용](#advanced-rag)도 따로 셉니다.<br>
  [CS277 진료 기록의 시간 정보](https://web.stanford.edu/class/cs277/winter2026/assets/lectures/L16.pdf#page=15), [의료 문서 요약 평가](https://web.stanford.edu/class/cs277/winter2026/assets/lectures/L5.pdf#page=16)
- **<a id="과학-연구"></a>Scientific Research** 실험 결과가 바뀌었다면 [데이터와 코드의 버전](#reproducible-programs), 실험 조건, 관측값을 연결해 어느 변화를 재현할 수 있는지 확인합니다.<br>
  [The AI Scientist의 가설 생성과 실험 과정](https://arxiv.org/pdf/2408.06292v1#page=3)
- **<a id="로보틱스"></a>Robotics** 로봇 팔의 관절 각도와 회전 속도로 집게의 위치와 이동 속도를 계산합니다. 목표 궤적과 센서로 측정한 실제 궤적을 비교합니다.<br>
  [CS223A 로봇의 운동과 제어 (과제는 수강생용)](https://cs.stanford.edu/group/manips/teaching/cs223a/)
- **<a id="교육"></a>Education** AI가 제안한 풀이가 맞아도 학습자가 원리를 이해했는지는 별개입니다. [평가 기준](#benchmark-design)에 풀이의 가정을 스스로 설명하는 능력을 포함합니다.<br>
  [Stanford의 AI 활용 과제 설계](https://teachingcommons.stanford.edu/teaching-guides/artificial-intelligence-teaching-guide/integrating-ai-assignments)
- **<a id="금융"></a>Finance** 두 회사의 매출을 비교하려면 연간 실적과 분기 실적을 구분하고 [원문 표의 금액 단위](#structured-outputs)를 먼저 맞춰야 합니다.<br>
  [CS224N 학생 프로젝트의 재무 질의응답 (2024년 봄)](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1246/final-reports/256942674.pdf#page=2)
- **<a id="법률"></a>Law** 인용한 판례가 실제로 존재하는지와 [해당 구절이 주장을 뒷받침하는지](#evidence--verification)를 따로 살핍니다.<br>
  [Stanford Law School의 Harvey 활용 법률 조사 안내](https://ailearninghub.law.stanford.edu/harvey-ai-at-sls/legal-research/)
- **<a id="제조"></a>Manufacturing** 검사 기준을 바꾸면 놓친 균열과 재검사하는 정상 부품의 수가 함께 달라집니다. [분류 임곗값](#model-validation)마다 두 비용을 비교합니다.<br>
  [CS230 학생 프로젝트의 제조 결함 탐지 (2019년 가을)](https://cs230.stanford.edu/projects_fall_2019/reports/26251851.pdf#page=1)
- **<a id="기타-산업"></a>Field Operations** 현장 점검표를 자동화할 때는 센서 값만으로 판정할 항목과 담당자가 현장에서 직접 볼 예외를 [업무 단계별](#workflow-redesign)로 구분합니다.<br>
  [MS&E 203의 업무 단계별 평가 양식](https://www.msande203.com/assets/lecture-03/eval-workflow-card.pdf#page=1)

<a id="modalities"></a><a id="모달리티별-실습"></a>

#### 모달리티

- **<a id="언어"></a>Text** ‘서울’은 한글 두 글자입니다. UTF-8로는 6바이트이고 [토큰 수](#tokenization--embeddings)는 토크나이저마다 다를 수 있습니다.<br>
  [CS336 바이트와 토큰화](https://cs336.stanford.edu/lectures/?trace=lecture_01)
- **<a id="이미지"></a>Images** 사진을 [패치](#vision--multimodal-learning)로 나눕니다. 같은 사진에서 패치의 가로와 세로를 절반씩 줄이면 패치 수는 네 배가 됩니다.<br>
  [CME296 이미지 패치와 Vision Transformer](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf#page=82)
- **<a id="영상"></a>Video** 컵을 집는 동작과 내려놓는 동작은 비슷한 장면으로 구성됩니다. 프레임 순서를 유지해야 움직임의 방향을 구별할 수 있습니다.<br>
  [CME296 영상에서 시간축을 표현하는 방법](https://cme296.stanford.edu/slides/spring26-cme296-lecture8.pdf#page=53)
- **<a id="음성"></a>Speech** ‘두 개 주세요’에서 ‘두’를 ‘열’로 바꾸거나 ‘주세요’를 빠뜨리면 [단어 오류율](#speech-recognition)은 같습니다. 하지만 ‘두’를 ‘열’로 잘못 알아들었을 때만 주문 수량이 바뀝니다.<br>
  [CS224S 단어 오류율의 한계 (2024년 봄)](https://web.stanford.edu/class/cs224s/semesters/2024-spring/lecture-slides/224s.24.lec7.pdf#page=19)
- **<a id="멀티모달"></a>Multimodal Data** ‘파란 자전거’라는 문장과 상품 사진을 [같은 벡터 공간](#vision--multimodal-learning)에 놓고 가까운 사진을 찾습니다.<br>
  [CLIP의 이미지와 텍스트 대조 학습](https://arxiv.org/abs/2103.00020)
- **<a id="그래프"></a>Graphs** 논문을 노드로, 인용을 방향이 있는 간선으로 나타냅니다. [이웃의 정보](#graph-neural-networks)를 모을 때 앞선 연구를 볼지 후속 연구를 볼지에 따라 방향이 달라집니다.<br>
  [PyTorch Geometric의 노드와 간선 표현](https://pytorch-geometric.readthedocs.io/en/latest/get_started/introduction.html)
- **<a id="공간-데이터"></a>Spatial Data** 위치와 방향을 아는 두 카메라에서 같은 물체의 한 점을 찾습니다. 각 카메라에서 그 점을 향한 두 시선을 이용해 깊이를 추정합니다.<br>
  [CS231A 카메라의 투영 원리](https://web.stanford.edu/class/cs231a/lectures_2025/lecture2_camera_models.pdf#page=11), [두 시점의 삼각측량 과제](https://web.stanford.edu/class/cs231a/hw_2025_spring/ps2.pdf#page=6)

<a id="강의와-도서"></a>

## 5. 강의와 도서

<a id="llm에서-소프트웨어까지"></a><a id="같은-기술을-다루는-stanford-강의와-과제"></a><a id="기술별-stanford-강의와-과제"></a>

### Stanford 강좌 비교

같은 [Transformer](#transformers--decoding)도 강좌에 따라 다루는 범위가 다릅니다. CS224N에서는 문맥을 계산하는 원리를 익히고, CS336에서는 모델과 훈련 시스템을 직접 구현합니다. 이미 훈련된 모델에 도구를 연결하고 실행 결과를 평가하는 과정은 CS329Z에서 다룹니다.

| 기술 | 강좌별 범위 |
| --- | --- |
| [AI 활용과 판단](#ai-literacy--judgment) | **[CS193T](#course-cs193t)** 입력 자료 선별, 사람과 모델의 채점 결과 비교 |
| [프로그래밍](#programming-foundations) | **[CS106A](#course-cs106a)** Python 딕셔너리로 연도별 순위 조회<br>**[CS106B](#course-cs106b)** 단어별 문서 집합으로 검색 엔진 구현 |
| [확률과 예측](#mathematics--machine-learning) | **[CS109](#course-cs109)** 조건부확률과 표본 분포<br>**[CS129](#course-cs129)** 회귀, 혼동 행렬과 역전파 계산 |
| [Transformer](#transformers--decoding) | **[CS224N](#course-cs224n)** 소형 GPT 모듈 일부 구현<br>**[CS336](#course-cs336)** Attention부터 옵티마이저와 훈련 루프까지 구현<br>**[CS312](#course-cs312)** 같은 토큰 수로 Transformer와 순환 신경망(RNN)의 손실 비교 |
| [모델 조정](#llm-adaptation) | **[CS224N](#course-cs224n)** 입력 예시와 미세조정의 차이<br>**[CS329X](#course-cs329x)** 이메일 개인화에 프롬프트와 세 가지 훈련 방식 적용<br>**[CS336](#course-cs336)** 수학 문제에서 GRPO와 정답 풀이만 쓰는 훈련(RFT) 비교 |
| [훈련과 추론](#ai-systems--inference) | **[CS336](#course-cs336)** 역전파와 GPU 통신을 겹치는 분산 훈련 구현<br>**[CS349D](#course-cs349d)** 연속 배치와 캐시를 결합한 추론 엔진 설계안<br>**[CS349E](#course-cs349e)** 입력 처리와 생성 분리, 텐서 병렬화 과제 목록 |
| [연산 비용](#pretraining--scaling-laws) | **[CS336](#course-cs336)** 같은 연산 예산에서 손실이 가장 작은 모델 크기 추정<br>**[MS&E 319](#course-mse319)** 서비스 기간의 추론까지 포함한 총연산량 계산 |
| [문서 검색](#information-retrieval) | **[CS124](#course-cs124)** TF-IDF와 벡터 검색 비교<br>**[CS329Z](#course-cs329z)** 역색인과 BM25로 이메일 검색 구현<br>**[CS145](#course-cs145)** 키워드와 벡터 검색 순위 결합 및 성능 측정 (선택 프로젝트) |
| [RAG](#retrieval-augmented-generation) | **[CS224G](#course-cs224g)** 검색이 필요한 질문의 구분<br>**[CS329Z](#course-cs329z)** 두 이메일의 단서를 연결한 답변 생성<br>**[CS224V](#course-cs224v)** 검색 누락과 추론 오류 분석 |
| [에이전트](#agent-architecture) | **[CS224G](#course-cs224g)** 코드가 순서를 정하는 워크플로 사례<br>**[CS329Z](#course-cs329z)** 모델이 도구를 고르는 실행 루프와 사용자 승인 구현 |
| [AI 활용 개발](#modern-software-development) | **[CS193V](#course-cs193v)** 웹 앱 배포와 API 키 관리<br>**[CS146S](#course-cs146s)** 코딩 에이전트의 실행 기록 분석과 작업 비용 절감 |
| [평가](#ai-evaluation--improvement) | **[CS329Z](#course-cs329z)** 작업 성공을 판정하는 채점기 구현<br>**[CS321M](#course-cs321m)** 벤치마크가 측정하는 능력과 한계 분석 |
| [제품 검증](#product-validation) | **[CS147](#course-cs147)** 관찰과 인터뷰로 사용자 요구 파악<br>**[CS224G](#course-cs224g)** 작동하는 앱 시연과 코드 제출<br>**[MS&E 203](#course-mse203)** 실패 사례와 비용에 근거한 출시 판단 |
| [이미지 생성](#diffusion--flow-matching) | **[CME296](#course-cme296)** 확산 모델이 잡음을 더하고 제거하는 원리<br>**[CS231n](#course-cs231n)** DDPM으로 이미지 생성 |

<a id="학습-자료"></a><a id="learning-materials"></a><a id="강의와-참고-자료"></a><a id="참고-자료"></a><a id="강의와-원문"></a><a id="주제별-수업-예시"></a><a id="stanford-강의-자료"></a><a id="stanford-강의자료와-과제-원문"></a>

### Stanford 강좌

#### 모델의 원리와 훈련

<a id="course-cme295"></a>**[CME295 Transformers and Large Language Models](https://cme295.stanford.edu/)** 2026년 가을<br>
Transformer의 원리에서 미세조정, 에이전트, 평가까지 다루는 강의입니다. 별도 과제는 없습니다.

> **개요** [Transformer에서 에이전트와 평가까지](https://cme295.stanford.edu/syllabus)<br>
> **강의** [다음 토큰 예측](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf#page=12), [LoRA](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf#page=53), [화면 조작](https://cme295.stanford.edu/slides/fall26-cme295-lecture6.pdf#page=146)<br>
> **관련 주제** [Transformer](#transformers--decoding), [LoRA](#fine-tuning--lora), [화면 조작](#coding--computer-use), [예측과 생성](#prediction--generation)

<a id="course-cs224n"></a>**[CS224N Natural Language Processing with Deep Learning](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/)** 2026년 겨울<br>
Word2Vec과 Self-Attention을 수식으로 풀고 소형 GPT의 일부를 구현해 훈련합니다.<br>
**선수 지식** Python으로 코드를 작성하고 미적분, [선형대수](#linear-algebra--numpy), [확률과 통계](#probability--uncertainty)를 이해해야 합니다. 머신러닝을 미리 배울 필요는 없지만 [손실 함수와 경사하강법](#derivatives--optimization)을 알면 수식을 따라가기 쉽습니다.

> **강의** [역전파](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture03-neuralnets.pdf#page=56), [Self-Attention](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture05-transformers.pdf#page=42), [In-Context Learning](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture07-pretraining.pdf#page=46), [프롬프트와 미세조정](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture09-peft.pdf#page=23), [LoRA](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture09-peft.pdf#page=46), [RLHF](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture08-posttraining.pdf#page=35), [지식 증류](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture10-rag-agents.pdf#page=9)<br>
> **응용** [검색 성능과 답변 정확도](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture10-rag-agents.pdf#page=24), [추론 시 연산량과 답 선택](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture13-reasoning-part2.pdf#page=57)<br>
> **과제** [Word2Vec](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/assignments_w26/a2.pdf), [softmax의 기울기](https://web.stanford.edu/class/cs224n/assignments_w26/a2.pdf#page=2), [과제 3 전체](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/assignments_w26/a3.pdf), [GPT 구현](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/assignments_w26/a3.pdf#page=5), [시작 코드 ZIP](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/assignments_w26/a3.zip)<br>
> **관련 주제** [임베딩](#tokenization--embeddings), [Attention](#transformers--decoding), [미세조정](#fine-tuning--lora), [RAG](#retrieval-augmented-generation)

<a id="course-cs336"></a>**[CS336 Language Modeling from Scratch](https://cs336.stanford.edu/)** 2026년 봄<br>
토크나이저와 Transformer를 구현하고 분산 훈련, 데이터 정제와 GRPO를 실험합니다.<br>
**선수 지식** Python과 PyTorch로 [신경망 훈련 루프](#pytorch-training-loops)를 직접 작성할 수 있어야 합니다. 미적분, 선형대수, 확률과 통계 외에 메모리 계층 등 컴퓨터 시스템 기초도 필요합니다.

> **강의** [수강 요건](https://cs336.stanford.edu/#content), [강의 일정](https://cs336.stanford.edu/#schedule), [강의 영상](https://www.youtube.com/playlist?list=PLoROMvodv4rMqXOcazWaTUHhq-yembLCV), [Dan Fu 초청 강연](https://www.youtube.com/watch?v=9EEm4iMAF5s), [다섯 과제와 연산 환경](https://cs336.stanford.edu/#coursework)<br>
> **모델** [토큰화](https://cs336.stanford.edu/lectures/?trace=lecture_01), [텐서와 연산량](https://cs336.stanford.edu/lectures/?trace=lecture_02), [Transformer](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_03.pdf), [MoE](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_04.pdf)<br>
> **시스템** [GPU와 TPU](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_05.pdf), [Triton](https://cs336.stanford.edu/lectures/?trace=lecture_06), [병렬 훈련](https://cs336.stanford.edu/lectures/?trace=lecture_07), [데이터와 텐서 분할](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_08.pdf)<br>
> **연산 예산** [Scaling Laws](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_09.pdf), [추론](https://cs336.stanford.edu/lectures/?trace=lecture_10), [훈련 규모 추정](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_11.pdf), [모델 평가](https://cs336.stanford.edu/lectures/?trace=lecture_12)<br>
> **훈련** [데이터 출처](https://cs336.stanford.edu/lectures/?trace=lecture_13), [정제와 혼합](https://cs336.stanford.edu/lectures/?trace=lecture_14), [SFT와 RLHF](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_15.pdf), [검증 가능한 보상](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_16.pdf), [멀티모달 정렬](https://cs336.stanford.edu/lectures/?trace=lecture_17)
>
> **과제 1** [BPE와 인과적 Attention](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf), [코드와 테스트](https://github.com/stanford-cs336/assignment1-basics/tree/a158843b20107949f1a8d7df1b05cd33b9166712)<br>
> **과제 2** [FlashAttention과 분산 훈련](https://github.com/stanford-cs336/assignment2-systems/blob/14e12255ce2f3ef010da1acd844be8aeceaf542d/cs336_assignment2_systems.pdf), [코드와 테스트](https://github.com/stanford-cs336/assignment2-systems/tree/14e12255ce2f3ef010da1acd844be8aeceaf542d)<br>
> **과제 3** [IsoFLOPs](https://github.com/stanford-cs336/assignment3-scaling/blob/236f42ede1beb586a22ef5574affb6dc7086ba37/cs336_assignment3_scaling.pdf), [합성 데이터](https://github.com/stanford-cs336/assignment3-scaling/blob/236f42ede1beb586a22ef5574affb6dc7086ba37/data/isoflops_curves.json), [코드](https://github.com/stanford-cs336/assignment3-scaling/tree/236f42ede1beb586a22ef5574affb6dc7086ba37), [수강생용 API 없이 보는 방법](https://github.com/stanford-cs336/assignment3-scaling/blob/236f42ede1beb586a22ef5574affb6dc7086ba37/README.md#for-non-students)<br>
> **과제 4** [중복 문서 제거와 검증 손실](https://github.com/stanford-cs336/assignment4-data/blob/0555bea66369872d912652debf10b115ca0688c8/cs336_assignment4_data.pdf), [코드와 테스트](https://github.com/stanford-cs336/assignment4-data/tree/0555bea66369872d912652debf10b115ca0688c8)<br>
> **과제 5** [GRPO와 RFT](https://github.com/stanford-cs336/assignment5-alignment/blob/9aacb4882de65e4788fe0842709bc19386f89ada/cs336_spring2026_assignment5_alignment.pdf), [코드와 테스트](https://github.com/stanford-cs336/assignment5-alignment/tree/9aacb4882de65e4788fe0842709bc19386f89ada), [선택 보충편 SFT와 DPO](https://github.com/stanford-cs336/assignment5-alignment/blob/9aacb4882de65e4788fe0842709bc19386f89ada/cs336_spring2026_assignment5_supplement_safety_rlhf.pdf)<br>
> **실행 환경** 작은 입력은 CPU로도 결과를 확인할 수 있습니다. 커널과 훈련 성능을 측정하려면 GPU가 필요합니다.<br>
> **관련 주제** [토큰화](#tokenization--embeddings), [모델 구조](#transformers--decoding), [데이터](#training-data), [훈련 예산](#pretraining--scaling-laws), [사후 훈련](#reinforcement-learning-with-verifiable-rewards), [GPU 성능](#gpu-performance), [분산 훈련](#distributed-training)

<a id="course-cs525"></a>**[CS525 Training Data for AI](https://ludwigschmidt.github.io/cs525-winter2026-website/)** 2026년 겨울<br>
프로젝트에서 훈련 데이터의 출처와 선별 기준을 정하고 데이터셋의 품질을 평가합니다.

> **읽을거리** [사전 훈련 자료 선별](https://ludwigschmidt.github.io/cs525-winter2026-website/#lec06), [지시문, 선호 쌍, 합성 데이터](https://ludwigschmidt.github.io/cs525-winter2026-website/#lec08), [개인 또는 팀 프로젝트](https://ludwigschmidt.github.io/cs525-winter2026-website/#project)<br>
> **관련 주제** [훈련 데이터](#training-data), [선호 학습](#preference-alignment)

<a id="course-cs312"></a>**[CS312 Deep Learning Alchemy](https://deep-learning-alchemy.github.io/)** 2026년 가을<br>
학습률과 구조에 따른 훈련 손실의 차이, 로봇의 보상과 실제 움직임을 분석합니다.

> **비교 실험** [훈련량에 맞는 학습률](https://deep-learning-alchemy.github.io/assets/assignments/a2_hyperparameter_scaling.pdf), [Transformer와 RNN의 손실](https://deep-learning-alchemy.github.io/assets/assignments/a4_architecture1.pdf), [보상과 실제 전진 거리](https://deep-learning-alchemy.github.io/assets/assignments/a7_exotic_rl.pdf)<br>
> **훈련 환경** 언어 모델을 다시 훈련하려면 GPU를 권장합니다. 수업에서 과제 자체는 채점하지 않습니다.<br>
> **관련 주제** [모델 구조](#transformers--decoding), [최적화](#derivatives--optimization)

<a id="course-cs25"></a>**[CS25 Transformers United V6](https://web.stanford.edu/class/cs25/)** 2026년 봄<br>
대규모 Transformer 훈련과 에이전트 연구를 다룬 초청 세미나입니다.

> **세미나** [공개 강연과 이전 학기 영상](https://web.stanford.edu/class/cs25/recordings/)<br>
> **관련 주제** [스케일링](#pretraining--scaling-laws), [도구 호출](#tool-use--execution)

#### 선호와 보상으로 모델 조정하기

<a id="course-cs329h"></a>**[CS329H Machine Learning from Human Preferences](https://web.stanford.edu/class/cs329h/)** 2026년 가을<br>
사람의 선호를 어떻게 측정할지 설계하고 분석 결과를 연구 논문으로 정리합니다.

> **연구** [분석 계획과 연구 결과](https://web.stanford.edu/class/cs329h/#project)<br>
> **관련 주제** [선호 학습](#preference-alignment), [통계적 비교](#statistical-comparison)

<a id="course-cs234"></a>**[CS234 Reinforcement Learning](https://web.stanford.edu/class/cs234/)** 2026년 겨울<br>
가치 반복과 정책 반복을 구현합니다. 두 경로의 선호 정보로 보상 모델을 훈련하고 DPO 손실을 계산합니다.

> **과제** [가치 반복과 정책 반복](https://web.stanford.edu/class/cs234/assignments/a1/CS234_A1_Questions.pdf#page=7), [보상 모델 훈련](https://web.stanford.edu/class/cs234/assignments/a3/hw3_questions.pdf#page=3), [DPO 손실](https://web.stanford.edu/class/cs234/assignments/a3/hw3_questions.pdf#page=5)<br>
> **관련 주제** [선호 학습](#preference-alignment), [강화학습](#reinforcement-learning)

<a id="course-cs224r"></a>**[CS224R Deep Reinforcement Learning](https://cs224r.stanford.edu/)** 2026년 봄<br>
시범 동작을 모방하는 정책과 DAgger를 구현합니다. 선택 프로젝트에서는 SFT, IPO, RLOO를 비교합니다.

> **과제** [시범 동작 모방과 DAgger](https://cs224r.stanford.edu/material/hw1/CS224R_2026_Homework_1.pdf#page=6), [기본 프로젝트 Countdown (GPU 필요)](https://cs224r.stanford.edu/material/CS224R_Default_Project_Guidelines.pdf#page=7)<br>
> **관련 주제** [보상 설계](#reinforcement-learning-with-verifiable-rewards), [강화학습](#reinforcement-learning)

<a id="course-cs329x"></a>**[CS329X Human-Centered LLMs](https://web.stanford.edu/class/cs329x/index.html)** 2026년 가을<br>
사용자의 문체에 맞춰 이메일을 쓸 때 프롬프트, 합성 데이터 SFT, RLAIF, DITTO의 차이를 실험합니다.

> **과제** [개인화 방식을 비교하는 과제 2](https://github.com/SALT-NLP/cs329x_hw2)<br>
> **실행 환경** Tinker API가 필요합니다. 수업용 크레딧은 수강생에게 제공됩니다.<br>
> **관련 주제** [프롬프트](#prompt--context-engineering), [미세조정](#fine-tuning--lora), [선호 학습](#preference-alignment)

<a id="course-cs238"></a>**[CS238 Decision Making under Uncertainty](https://aa228.stanford.edu/)** 2026년 가을<br>
새 행동을 시험할 수 없는 환경에서 과거의 상태, 행동, 보상 기록으로 정책을 구합니다.

> **과제** [오프라인 강화학습 과제](https://aa228.stanford.edu/project-2/)<br>
> **관련 주제** [강화학습](#reinforcement-learning)

<a id="시스템과-소프트웨어"></a>

#### 추론 시스템과 하드웨어

<a id="course-mse319"></a>**[MS&E 319 Efficient Generative Language Models](https://web.stanford.edu/class/msande319/)** 2026년 가을<br>
총연산량을 줄이는 모델 크기와 메모리 한도에 맞는 양자화 비트 수를 계산합니다.

> **계산** [훈련과 추론의 총연산량](https://web.stanford.edu/class/msande319/assignments/assignment-1.pdf#page=2), [양자화 비트 배분](https://web.stanford.edu/class/msande319/assignments/assignment-2.pdf#page=4)<br>
> **관련 주제** [양자화](#quantization--compression), [운영 비용](#reliability--cost)

<a id="course-cs349d"></a>**[CS349D AI Inference Infrastructure](https://web.stanford.edu/class/cs349d/)** 2026년 봄<br>
소형 추론 엔진에 텐서 병렬화, 연속 배치, PagedAttention을 결합하는 설계입니다. 세부 단계는 잠정안입니다.

> **잠정안** [소형 추론 엔진 설계안](https://web.stanford.edu/class/cs349d/#coursework)<br>
> **관련 주제** [추론 서버](#inference--serving), [캐시와 배치](#inference-optimization)

<a id="course-cs349e"></a>**[CS349E Efficient ML Inference at Scale](https://cs349e.github.io/)** 2026년 가을<br>
과제 목록에는 입력 처리와 생성의 분리, 텐서 병렬화와 커널 작성이 나옵니다.

> **목록** [추론과 병렬화 과제 4개](https://cs349e.github.io/course_info.html)<br>
> **공개 범위** 세부 문제는 수강생용 Ed에서 배포합니다.<br>
> **관련 주제** [GPU 성능](#gpu-performance), [추론 서버](#inference--serving)

<a id="course-cs153"></a>**[CS153 Frontier Systems](https://cs153.stanford.edu/)** 2026년 봄<br>
훈련 클러스터와 추론 서비스의 칩, 전력, 클라우드 비용을 읽기 자료로 비교합니다.

> **읽을거리** [컴퓨팅 인프라와 에너지](https://docs.google.com/document/d/1FzHEHXFNx_aG7ooLFLJcAatoxLsvrKYoBP3H1C-Q6-w/edit)<br>
> **관련 주제** [운영 비용](#reliability--cost), [도입 비용](#economics--rollout)

#### 검색과 데이터 시스템

<a id="course-cs124"></a>**[CS124 From Languages to Information](https://web.stanford.edu/class/cs124/)** 2026년 겨울<br>
역색인과 TF-IDF 순위 함수를 구현하고 영화 추천과 웹 검색 도구를 에이전트에 연결합니다.

> **원문** [문장 분류](https://github.com/cs124/pa2-logistic-regression), [TF-IDF와 벡터 검색](https://github.com/cs124/labs/blob/main/Lab3_InformationRetrieval.md), [과제 3 역색인](https://github.com/cs124/pa3-information-retrieval), [과제 7 추천과 검색](https://github.com/cs124/pa7-agent)<br>
> **API 비용** 과제 7의 실제 호출에는 Together와 SerpAPI 키가 필요하며 비용이 들 수 있습니다.<br>
> **관련 주제** [키워드 검색](#information-retrieval), [도구 호출](#tool-use--execution)

<a id="course-cs145"></a>**[CS145 Modern Data Systems](https://cs145.stanford.edu/)** 2026년 가을<br>
프로젝트에서는 두 검색 순위를 결합하거나, 문서와 표를 연결해 질의에 답합니다.

> **강의** [강의와 과제](https://cs145.web.app/schedule-fa26.html), [표 연결](https://cs145.web.app/Module1-SQL/joins.html), [SQL 분석](https://cs145.web.app/projects/project1.html), [벡터 색인](https://cs145.web.app/Module2-Systems/case-study-vectordb.html), [데이터 품질](https://cs145.web.app/Module6-Data-Systems/data-quality.html)<br>
> **검색** [NanoMem](https://cs145.web.app/projects/project2-memory.html#setup), [BM25](https://cs145.web.app/projects/project2-memory.html#phase-1), [LSH](https://cs145.web.app/projects/project2-memory.html#phase-2), [순위 결합](https://cs145.web.app/projects/project2-memory.html#phase-3), [정확도와 속도](https://cs145.web.app/projects/project2-memory.html#phase-4)<br>
> **문서와 표** [NanoQuery](https://cs145.web.app/projects/project2-science.html), [문서와 표의 행 연결](https://cs145.web.app/projects/project2-science.html#document-mapping)<br>
> **프로젝트 선택** 프로젝트 2는 두 과제 중 하나를 고릅니다. NanoMem의 작은 데이터는 CPU로 처리할 수 있고 NanoQuery는 Spark, BigQuery와 Google 계정이 필요합니다.<br>
> **관련 주제** [벡터 검색](#embeddings--vector-indexes), [키워드 검색](#information-retrieval), [순위 결합](#advanced-rag), [데이터 이력](#data-pipelines--lineage), [표와 문서](#structured-data--knowledge-graphs)

<a id="course-cs246"></a>**[CS246 Mining Massive Data Sets](https://web.stanford.edu/class/cs246/)** 2026년 겨울<br>
근사 검색과 전수 검색의 속도와 오차를 비교하고 PageRank와 HITS를 구현합니다.

> **과제** [과제 1 근사 검색 (ZIP)](https://web.stanford.edu/class/cs246/homework/hw1-bundle.zip), [과제 3 PageRank와 HITS (ZIP)](https://web.stanford.edu/class/cs246/homework/hw3-bundle.zip)<br>
> **실행 환경** 일부 문제는 Spark를 사용합니다.<br>
> **관련 주제** [벡터 검색](#embeddings--vector-indexes), [그래프](#graph-neural-networks)

<a id="에이전트와-평가"></a>

#### AI 앱, 에이전트와 평가

<a id="course-cs224g"></a>**[CS224G Building & Scaling LLM Applications](https://web.stanford.edu/class/cs224g/)** 2026년 겨울<br>
검색과 워크플로 설계 사례를 살펴보고 팀 프로젝트에서 작동하는 앱을 시연합니다.<br>
**선수 지식** Python 프로그래밍 능력과 [머신러닝 기초](#statistical-learning), PyTorch 같은 프레임워크를 써 본 경험이 필요합니다. [모델 API](#model-apis) 사용 경험은 권장 사항입니다. LLM 앱 개발 경험이 충분하면 담당 교수의 허가로 수강할 수도 있습니다.

> **강의** [문맥 설계와 검색](https://web.stanford.edu/class/cs224g/schedule.html), [문맥 구성](https://web.stanford.edu/class/cs224g/lectures/CS%20224G%202026%20Lecture%205%20-%20Context%20Engineering.pdf#page=12), [검색 여부 판단](https://web.stanford.edu/class/cs224g/lectures/CS%20224G%202026%20Lecture%205%20-%20Context%20Engineering.pdf#page=18), [워크플로 패턴](https://web.stanford.edu/class/cs224g/lectures/CS%20224G%202026%20Lecture%207%20-%20Agent%20Orchestration%20&%20Workflow%20Design.pdf#page=20)<br>
> **프로젝트** [팀 프로젝트](https://web.stanford.edu/class/cs224g/projects.html), [SQL 에이전트 오류 복구 (Python 3.12, 유료 API)](https://github.com/LeonieFreisinger/pydanticai-base-agent#modelretry-in-action)<br>
> **관련 주제** [문맥 설계](#prompt--context-engineering), [RAG](#retrieval-augmented-generation), [제품 검증](#product-validation)

<a id="course-cs329z"></a>**[CS329Z Engineering AI Agents](https://cs329z.stanford.edu/)** 2026년 가을<br>
이메일을 검색하고 도구를 고르는 에이전트와 채점기를 만들고 학기 프로젝트를 병행합니다.<br>
**선수 지식** [CS224N](#course-cs224n), CS224U, [CS224V](#course-cs224v), [CS336](#course-cs336) 중 한 과목을 이수했거나 그에 준하는 자연어 처리 지식이 있어야 합니다.

> **개요** [수강 요건](https://cs329z.stanford.edu/logistics.html#logistics), [강의 일정](https://cs329z.stanford.edu/#schedule), [The LLM Stack](https://web.stanford.edu/class/cs329z/slides/lecture02.pdf#page=2), [실행 흐름과 제어권](https://web.stanford.edu/class/cs329z/slides/lecture05.pdf#page=14)<br>
> **도구** [에이전트와 워크플로](https://web.stanford.edu/class/cs329z/slides/lecture01.pdf), [문맥과 지시문](https://web.stanford.edu/class/cs329z/slides/lecture02.pdf#page=162), [함수 호출](https://web.stanford.edu/class/cs329z/slides/lecture04.pdf#page=50), [작업 분해](https://web.stanford.edu/class/cs329z/slides/lecture06.pdf#page=15), [DSPy와 LangGraph](https://web.stanford.edu/class/cs329z/slides/lecture05.pdf)<br>
> **검색** [문서 분할](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=24), [BM25](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=41), [검색 지표](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=45), [순위 결합](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=49), [재순위화](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=50), [RAG 실패](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=63)<br>
> **기억과 협업** [메모리 계층](https://web.stanford.edu/class/cs329z/slides/lecture07.pdf#page=42), [기억 갱신](https://web.stanford.edu/class/cs329z/slides/lecture07.pdf#page=57), [제어권 전달](https://web.stanford.edu/class/cs329z/slides/lecture08.pdf#page=36), [작업 대장](https://web.stanford.edu/class/cs329z/slides/lecture08.pdf#page=53), [실패 사례](https://web.stanford.edu/class/cs329z/slides/lecture08.pdf#page=69)
>
> **실행 기록과 도구** [도구와 문맥 관리](https://web.stanford.edu/class/cs329z/slides/lecture05.pdf#page=81), [코딩 도구의 효과 비교](https://web.stanford.edu/class/cs329z/slides/lecture18.pdf#page=62), [실행 경로](https://web.stanford.edu/class/cs329z/slides/lecture11.pdf#page=14), [과적합과 전이](https://web.stanford.edu/class/cs329z/slides/lecture11.pdf#page=69)<br>
> **행동 개선** [MIPROv2](https://web.stanford.edu/class/cs329z/slides/lecture09.pdf#page=43), [GEPA](https://web.stanford.edu/class/cs329z/slides/lecture09.pdf#page=65), [훈련 데이터](https://web.stanford.edu/class/cs329z/slides/lecture11.pdf#page=12), [온폴리시 증류](https://web.stanford.edu/class/cs329z/slides/lecture09.pdf#page=96)<br>
> **평가** [Terminal-Bench](https://web.stanford.edu/class/cs329z/slides/lecture10.pdf), [평가 데이터 선별](https://web.stanford.edu/class/cs329z/slides/lecture12.pdf), [종료 조건과 채점 기준](https://web.stanford.edu/class/cs329z/slides/lecture13.pdf), [LLM 채점](https://web.stanford.edu/class/cs329z/slides/lecture15.pdf#page=20), [반복 실행](https://web.stanford.edu/class/cs329z/slides/lecture15.pdf#page=85)<br>
> **안전과 자율성** [개인정보 접근](https://web.stanford.edu/class/cs329z/slides/lecture17.pdf#page=24), [완료 보고 검증](https://web.stanford.edu/class/cs329z/slides/lecture17.pdf#page=28), [선제적 에이전트](https://web.stanford.edu/class/cs329z/slides/lecture19.pdf#page=6), [개입 시점](https://web.stanford.edu/class/cs329z/slides/lecture19.pdf#page=27)<br>
> **코딩과 사례** [코딩 에이전트](https://web.stanford.edu/class/cs329z/slides/lecture18.pdf#page=7), [Andrew Ng 대담](https://youtu.be/aDHf1r6ZZRA), [SWE-bench 강연](https://youtu.be/heiGKFgvJvk), [SWE-agent의 인터페이스](https://arxiv.org/html/2405.15793v3#S3), [개인 에이전트의 사용자 모델](https://arxiv.org/abs/2505.10831)
>
> **HW1** [이메일 검색과 도구 호출](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf), [기본 테스트](https://github.com/cs329z/assignment1-harness/tree/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3), [HW1 코드](https://github.com/cs329z/assignment1-harness)<br>
> **HW2** [평가할 과업과 채점기 설계](https://github.com/cs329z/assignment2-evals/blob/3a649d8da0dc6cb0422e6ce7ce7068c3b98be1db/cs329z_assignment2_evaluation.pdf), [Harbor 예제](https://github.com/cs329z/assignment2-evals/tree/3a649d8da0dc6cb0422e6ce7ce7068c3b98be1db), [HW2 코드](https://github.com/cs329z/assignment2-evals)<br>
> **프로젝트** [학기 프로젝트 요구사항과 평가](https://cs329z.stanford.edu/project.html)<br>
> **실행 환경** HW1 기본 테스트에는 Python 3.11 이상과 uv를, HW2에는 Docker를 씁니다. 모델을 호출할 때는 API 키와 사용료가 필요할 수 있습니다.<br>
> **관련 주제** [문서 검색](#information-retrieval), [도구 호출](#tool-use--execution), [에이전트 실행 루프](#agent-architecture), [실행 복구](#planning--recovery), [에이전트 메모리](#agent-memory), [선제적 행동](#proactive-agents), [에이전트 평가](#model--agent-evaluation)

<a id="course-cs224v"></a>**[CS224V Agentic AI](https://web.stanford.edu/class/cs224v/)** 2026년 가을<br>
검색 누락과 추론 오류를 구분합니다. ReAct를 구현하고 저장된 응답이 제약을 지켰는지 분석합니다.

> **강의** [강의 목록](https://web.stanford.edu/class/cs224v/schedule.html), [WikiChat](https://web.stanford.edu/class/cs224v/lectures_2026/l-freetext.pdf#page=31), [표와 그래프](https://web.stanford.edu/class/cs224v/lectures_2026/l-agentic.pdf#page=4), [지식 그래프](https://web.stanford.edu/class/cs224v/lectures_2026/l-agentic.pdf#page=13), [표와 텍스트 질의](https://web.stanford.edu/class/cs224v/lectures_2026/l-new-suql.pdf#page=16)<br>
> **과제** [문헌 조사 과제](https://web.stanford.edu/class/cs224v/cs224v_2026_hw1.pdf), [검색 누락과 추론 오류](https://web.stanford.edu/class/cs224v/cs224v_2026_hw1.pdf#page=2), [과제 2 ReAct와 제약 검증](https://web.stanford.edu/class/cs224v/cs224v_2026_hw2.pdf)<br>
> **실행 환경** 과제 2 전반부에서 모델을 호출하려면 API 키가 필요합니다.<br>
> **관련 주제** [RAG](#retrieval-augmented-generation), [에이전트 실행 루프](#agent-architecture), [오류 분석](#error-analysis--monitoring)

<a id="course-cs329t"></a>**[CS329T Trustworthy Machine Learning](https://web.stanford.edu/class/cs329t/)** 2025년 가을<br>
여러 에이전트를 연결하고 목표, 계획, 행동의 일치도를 측정합니다.

> **평가** [목표, 계획, 행동의 일치도](https://web.stanford.edu/class/cs329t/homeworks/CS329T_HW1_Fall2025.pdf)<br>
> **실행 환경** LangGraph와 TruLens 예제에는 Tavily와 OpenAI API가 필요합니다.<br>
> **관련 주제** [멀티 에이전트](#multi-agent-systems), [에이전트 평가](#model--agent-evaluation)

<a id="course-cs329a"></a>**[CS329A Self-Improving AI Agents](https://cs329a.stanford.edu/)** 2025년 가을<br>
실패 경험과 도구의 피드백이 다음 계획을 어떻게 바꾸는지 연구합니다.

> **읽을거리** [계획 탐색과 피드백](https://cs329a.stanford.edu/#schedule)<br>
> **관련 주제** [에이전트 메모리](#agent-memory), [에이전트 개선](#agent-optimization)

#### AI를 활용한 소프트웨어 개발

<a id="course-cs193v"></a>**[CS193V Effective Vibecoding](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/)** 2026년 가을<br>
사용자 인터뷰부터 웹 앱 설계, 데이터베이스 연결과 배포까지 다룹니다.

> **강의** [CS106A 수준의 프로그래밍](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/syllabus#prerequisites), [사용자 조사](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/), [웹 앱 배포](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a8/), [데이터베이스 연결](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a9/)<br>
> **설계** [인터뷰](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/#step-four-conduct-interviews), [문제 정의](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/#step-five-define-a-concrete-problem), [화면 흐름](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a5/#step-three-create-a-wireflow), [사용자 테스트](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a5/#step-six-conduct-a-user-test)<br>
> **구현** [앱 구현](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a6/#step-two-decide-what-you-want), [데이터베이스 연결 절차](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a9/#step-four-sign-up-for-neon)<br>
> **배포 환경** 시작 저장소와 수업용 API 키는 수강생용입니다. 배포에는 Vercel과 Neon 계정이 필요합니다.<br>
> **관련 주제** [테스트와 배포](#testing--delivery), [사용자 조사](#product-discovery), [문제 정의](#problem-definition)

<a id="course-cs146s"></a>**[CS146S The Modern Software Developer](https://themodernsoftware.dev/)** 2026년 가을<br>
코딩 에이전트의 실행 기록으로 작업 비용을 비교하고 MCP 서버와 스킬을 만듭니다.<br>
**선수 지식** [CS111](#course-cs111)과 [CS161](#course-cs161) 수준의 프로그래밍 경험이 필요합니다. [CS221](#course-cs221)이나 [CS229](#course-cs229) 수준의 AI 지식은 권장 사항입니다.

> **강의** [실행 루프](https://docs.google.com/presentation/d/1uztIhjHAG6O_9QOD1N_3wdhwhABml1fANXEN2dGwdbg/edit?slide=id.g3fbab219d52_1_197), [명세와 구현 계획](https://docs.google.com/presentation/d/17brqoQQZHF3K82WgYaV6urAV3Q7iIwyGUBYRvSuY8QY/edit?slide=id.h8766fb37d0b6212_0_52), [MCP](https://docs.google.com/presentation/d/1q2cB1a7P4XsR0UJqE0RmtZFeggNOLdPaSnOpbBVewHA/edit?slide=id.g37c3ca004c0_0_59), [스킬](https://docs.google.com/presentation/d/15bPu5c-i8D8McTh6l7SpUPk2n9M_Y-CdDQLfyzL8RD8/edit?slide=id.h48aec0a86415878f_1_1), [SKILL.md 명세](https://agentskills.io/specification#skill-md-format)<br>
> **저장소** [저장소 지침](https://docs.google.com/presentation/d/152VaUifBKH4T6hxd6fCKKM9kJTSAuBmkF8zSYwuTYAo/edit?slide=id.h6715fc2d5e862835_0_82), [훅](https://docs.google.com/presentation/d/152VaUifBKH4T6hxd6fCKKM9kJTSAuBmkF8zSYwuTYAo/edit?slide=id.h6715fc2d5e862835_0_9), [준비 상태 점검표](https://docs.google.com/presentation/d/1yCxocmUrGIN7IrC42WB6NW08PtYYFLe1ombDj3Ay6_8/edit?slide=id.g3bacb5504e2_0_150), [코드 리뷰](https://docs.google.com/presentation/d/1u8WYtFj0O9yc4H4JX9D4URYKhDzvrAGKLzn38DXSrak/edit?slide=id.h2f81cb6bb4e53723_1_34)<br>
> **자동화** [백그라운드 실행](https://docs.google.com/presentation/d/1R8Pr3RNAFQiw8mHKbXopOhxi_h9zuEeUKrJkxCZ5Fio/edit?slide=id.h5bfafc6bcb277c25_0_12), [Software Factory의 조건](https://docs.google.com/presentation/d/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/edit?slide=id.ns_rdy), [사람의 역할](https://docs.google.com/presentation/d/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/edit?slide=id.h2688b3df2ca2847d_0_200), [개발 비용과 처리 시간](https://docs.google.com/presentation/d/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/edit?slide=id.ns_metr), [개발 비용 강의 PDF](https://docs.google.com/presentation/d/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/export/pdf#page=14)
>
> **개발 도구** [과제 환경 설정](https://github.com/mihail911/modern-software-dev-assignments#repo-setup), [작업 기록 분석](https://github.com/mihail911/modern-software-dev-assignments/blob/f4f9d18834e1cd2f6d011c8931cf2ad50bcb0079/week1/assignment.md), [MCP 서버](https://github.com/mihail911/modern-software-dev-assignments/blob/f4f9d18834e1cd2f6d011c8931cf2ad50bcb0079/week2/assignment.md), [스킬](https://github.com/mihail911/modern-software-dev-assignments/blob/f4f9d18834e1cd2f6d011c8931cf2ad50bcb0079/week3/assignment.md)<br>
> **저장소 관리와 비용 분석** [저장소 지침 작성](https://github.com/mihail911/modern-software-dev-assignments/blob/df18839a8174ca57edad89c03948bd295459c9c0/week4/assignment.md), [세 저장소 비교](https://github.com/mihail911/modern-software-dev-assignments/blob/df18839a8174ca57edad89c03948bd295459c9c0/week5/assignment.md), [장애 해결 비용 최적화](https://github.com/mihail911/modern-software-dev-assignments/blob/f4f9d18834e1cd2f6d011c8931cf2ad50bcb0079/week6/assignment.md)<br>
> **실행 환경** 과제에 따라 Claude Code, OAuth 설정, Droid CLI가 필요하며 모델 호출 비용이 들 수 있습니다.<br>
> **관련 주제** [작업 명세](#agent-context--specifications), [개발 도구](#agent-skills--tooling), [저장소 설정](#agent-ready-repositories), [코드 리뷰](#coding-agent-harnesses), [자동화와 비용](#background-agents--software-factories)

<a id="course-cs329m"></a>**[CS329M Machine Programming](https://sites.google.com/view/gottschlich/mp-stanford-cs-329m)** 2026년 가을<br>
코드 생성과 자동화의 한계를 다룬 논문을 읽고 연구 질문과 검증 방법을 제안합니다.

> **관련 주제** [코딩 에이전트](#coding--computer-use), [개발 자동화](#background-agents--software-factories)

#### 평가 설계와 신뢰성

<a id="course-cs321m"></a>**[CS321M AI Measurement Science](https://aims.stanford.edu/cs321m)** 2026년 봄<br>
벤치마크로 뒷받침할 수 있는 주장을 구별하고 모델이 새 문항에 정답을 낼지 추정합니다.

> **과제** [벤치마크에 관한 여섯 가지 주장](https://aims.stanford.edu/cs321m#course-assignment-validity-analysis), [새 문항의 결과 예측](https://aims.stanford.edu/cs321m#course-assignment-predictive-evaluation-competition)<br>
> **관련 주제** [평가셋](#benchmark-design), [통계적 비교](#statistical-comparison)

<a id="course-stats357"></a>**[STATS 357 Reliability and Validity in Artificial Intelligence](https://tijana-zrnic.github.io/stats357/spring2026/)** 2026년 봄<br>
재표집, 평가셋 오염, 분포 변화가 모델 비교에 미치는 영향을 다룹니다.

> **읽을거리** [교차 검증과 평가셋 오염](https://tijana-zrnic.github.io/stats357/spring2026/#syllabus)<br>
> **공개 범위** 슬라이드와 문제지는 수강생에게만 공개됩니다.<br>
> **관련 주제** [통계적 비교](#statistical-comparison), [분포 변화](#fairness--robustness)

<a id="course-cs120"></a>**[CS120 Introduction to AI Safety](https://stanford-cs120.github.io/fall2026/)** 2026년 가을<br>
프로젝트 제안서에 검증할 안전성 주장과 필요한 증거, 해석의 한계를 밝힙니다.

> **프로젝트** [안전성 검증 제안서](https://stanford-cs120.github.io/fall2026/assignments/CS120_Project_Proposal_Rubric_Fall_2026.pdf)<br>
> **관련 주제** [안전성](#safety--privacy), [강건성](#fairness--robustness)

<a id="course-cs221m"></a>**[CS221M Mechanistic Interpretability](https://cs221m.github.io/)** 2026년 봄<br>
모델 내부의 표현을 읽고 입력 조건을 바꿔 어떤 정보가 판단에 쓰였는지 실험합니다.

> **노트북** [모델의 내부 표현](https://cs221m.github.io/notebooks/probes), [입력 조건 변경](https://cs221m.github.io/notebooks/counterfactual-design#counterfactual-dataset-design)<br>
> **관련 주제** [오류 분석](#error-analysis--monitoring), [내부 표현](#neural-networks--backpropagation)

#### 제품 설계와 효과 검증

<a id="course-cs147"></a>**[CS147 Introduction to Human-Computer Interaction](https://hci.stanford.edu/courses/cs147/2026/au/index.html)** 2026년 가을<br>
사용자 요구를 종이 시제품에 반영하고 사용성을 평가합니다.

> **설계** [사용자 관찰](https://hci.stanford.edu/courses/cs147/2026/au/assignments/assignment1_26.pdf), [종이 시제품](https://hci.stanford.edu/courses/cs147/2026/au/assignments/assignment5_26.pdf), [사용성](https://hci.stanford.edu/courses/cs147/2026/au/assignments/assignment7_26.pdf), [강의 일정](https://hci.stanford.edu/courses/cs147/2026/au/calendar.html)<br>
> **관련 주제** [사용자 조사](#product-discovery), [인터페이스](#interaction-design)

<a id="course-mse203"></a>**[MS&E 203 Building and Evaluating AI Products and Agents](https://www.msande203.com/)** 2026년 가을<br>
사용자 요구와 제품 동작을 검증하고 실패 사례와 비용을 근거로 출시 여부를 판단합니다.

> **제품 검증** [사용자 요구, 제품 동작, 출시 판단](https://www.msande203.com/project/#gates), [사용자 관찰](https://www.msande203.com/syllabus/#week-6), [팀 운영과 결정권](https://www.msande203.com/project/#charter), [업무 비교표](https://www.msande203.com/assets/lecture-03/eval-workflow-card.pdf#page=1)<br>
> **관련 주제** [제품 검증](#product-validation), [업무 흐름](#workflow-redesign), [출시 판단](#economics--rollout)

<a id="course-cs328"></a>**[CS328 Foundations of Causal Machine Learning](https://stanford-msande328.github.io/winter26/)** 2026년 겨울<br>
교란 요인이 있을 때 관찰 자료로 인과 효과를 추정하는 방법을 연구합니다.

> **논문** [처치 효과와 교란 요인](https://stanford-msande328.github.io/winter26/calendar/)<br>
> **관련 주제** [통계적 비교](#statistical-comparison), [효과 검증](#product-validation)

#### 생성 모델과 응용 분야

<a id="course-cme296"></a>**[CME296 Diffusion and Large Vision Models](https://cme296.stanford.edu/)** 2026년 봄<br>
확산 모델과 이미지, 영상 생성의 원리를 다루는 강의입니다. 별도 과제는 없습니다.

> **강의** [확산 모델과 영상 생성](https://cme296.stanford.edu/syllabus), [잡음 추가와 제거](https://cme296.stanford.edu/slides/spring26-cme296-lecture1.pdf#page=37), [손실 함수 유도](https://cme296.stanford.edu/slides/spring26-cme296-lecture1.pdf#page=75)<br>
> **과정** [훈련](https://cme296.stanford.edu/slides/spring26-cme296-lecture1.pdf#page=86), [생성](https://cme296.stanford.edu/slides/spring26-cme296-lecture1.pdf#page=92), [분포의 이동](https://cme296.stanford.edu/slides/spring26-cme296-lecture3.pdf#page=10)<br>
> **이미지와 영상** [ViT](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf#page=82), [이미지와 텍스트](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf#page=104), [영상 생성](https://cme296.stanford.edu/slides/spring26-cme296-lecture8.pdf#page=53), [FID](https://cme296.stanford.edu/slides/spring26-cme296-lecture7.pdf#page=52)<br>
> **관련 주제** [확산 모델](#diffusion--flow-matching), [컴퓨터 비전](#vision--multimodal-learning)

<a id="course-cs231n"></a>**[CS231n Deep Learning for Computer Vision](https://cs231n.stanford.edu/)** 2026년 봄<br>
이미지 분류기와 설명문 생성 모델을 만들고 DDPM, CLIP, DINO를 구현합니다.

> **과제** [이미지 분류기](https://cs231n.github.io/assignments2026/assignment2/#q4-pytorch-on-cifar-10), [이미지 설명 생성 모델](https://cs231n.github.io/assignments2026/assignment3/#q1-image-captioning-with-transformers), [DDPM](https://cs231n.github.io/assignments2026/assignment3/#q3-denoising-diffusion-probabilistic-models), [CLIP과 DINO](https://cs231n.github.io/assignments2026/assignment3/#q4-clip-and-dino)<br>
> **실행 환경** Colab을 사용하며 모델 훈련에는 GPU를 권장합니다.<br>
> **관련 주제** [확산 모델](#diffusion--flow-matching), [컴퓨터 비전](#vision--multimodal-learning)

<a id="course-cs224w"></a>**[CS224W Machine Learning with Graphs](https://web.stanford.edu/class/cs224w/)** 2026년 가을<br>
그래프 Transformer에서 토큰, 위치와 연결을 표현합니다.

> **설계** [그래프 Transformer](https://web.stanford.edu/class/cs224w/homework/CS224W_Aut2627_HW3.pdf)<br>
> **관련 주제** [그래프 신경망](#graph-neural-networks)

<a id="course-cs223a"></a>**[CS223A Introduction to Robotics](https://cs.stanford.edu/group/manips/teaching/cs223a/)** 2026년 겨울<br>
로봇의 운동과 궤적, 제어를 다룹니다. 과제는 수강생용입니다.

> **관련 주제** [로보틱스](#로보틱스)

<a id="course-cs123"></a>**[CS123 A Hands-On Introduction to Building AI-Enabled Robots](https://cs123-stanford.readthedocs.io/en/latest/index.html)** 2026년 가을<br>
가상 환경에서 보행 정책을 훈련하고 음성 명령으로 보행 도구를 고릅니다.

> **로보틱스** [보행 정책 훈련](https://cs123-stanford.readthedocs.io/en/latest/schedule/labs/fall-26/lab-4.html#step-3-from-scratch-part-i-velocity-tracking), [음성 명령과 도구 선택](https://cs123-stanford.readthedocs.io/en/latest/schedule/labs/fall-26/lab-6.html#how-gemini-pupper-works)<br>
> **실행 환경** Colab GPU와 W&B 계정을 씁니다. 실물 검증에는 Pupper 로봇과 Gemini API 키가 필요합니다.<br>
> **관련 주제** [도구 호출](#tool-use--execution), [강화학습](#reinforcement-learning), [로보틱스](#로보틱스)

<a id="course-cs224s"></a>**[CS224S Spoken Language Processing](https://web.stanford.edu/class/cs224s/)** 2025년 봄<br>
CTC 손실과 문자 단위 음성 인식기를 구현합니다. 단어 오류율 자료는 2024년 봄 강의에서 가져왔습니다.

> **음성** [문자 단위 음성 인식기](https://web.stanford.edu/class/cs224s/semesters/2025-spring/assignments/a3), [단어 오류율 (2024년 봄)](https://web.stanford.edu/class/cs224s/semesters/2024-spring/lecture-slides/224s.24.lec7.pdf#page=19), [2024년 봄 강의](https://web.stanford.edu/class/cs224s/semesters/2024-spring/)<br>
> **관련 주제** [음성 인식](#speech-recognition)

<a id="course-cs231a"></a>**[CS231A Computer Vision](https://web.stanford.edu/class/cs231a/)** 2025년 봄<br>
카메라를 보정하고 두 사진의 대응점으로 3차원 위치를 구합니다.

> **강의** [강의와 과제](https://web.stanford.edu/class/cs231a/syllabus.html), [카메라 보정](https://web.stanford.edu/class/cs231a/hw_2025_spring/ps1.pdf#page=2), [삼각측량](https://web.stanford.edu/class/cs231a/hw_2025_spring/ps2.pdf#page=6), [핀홀 카메라 모델](https://web.stanford.edu/class/cs231a/lectures_2025/lecture2_camera_models.pdf#page=11)<br>
> **관련 주제** [컴퓨터 비전](#vision--multimodal-learning), [공간 데이터](#공간-데이터)

<a id="course-cs236"></a>**[CS236 Deep Generative Models](https://deepgenerativemodels.github.io/)** 2023년 가을<br>
생성 모델을 새 데이터에 적용하거나 훈련과 추론 방식을 개선하는 연구를 진행합니다.

> **강의 노트** [생성 모델의 원리](https://deepgenerativemodels.github.io/syllabus.html), [프로젝트](https://deepgenerativemodels.github.io/project.html), [VAE](https://deepgenerativemodels.github.io/notes/vae/), [GAN](https://deepgenerativemodels.github.io/notes/gan/), [Normalizing Flow](https://deepgenerativemodels.github.io/notes/flow/)<br>
> **관련 주제** [생성 모델](#generative-models)

<a id="course-cs277"></a>**[CS277 Foundation Models for Healthcare](https://web.stanford.edu/class/cs277/winter2026/)** 2026년 겨울<br>
진료 기록의 시점과 문서 요약을 다룹니다. 팀별로 평가 지표와 사례를 분석합니다.

> **의료 기록** [의료 문서 요약 평가](https://web.stanford.edu/class/cs277/winter2026/assets/lectures/L5.pdf#page=16), [진료 기록의 시간 정보](https://web.stanford.edu/class/cs277/winter2026/assets/lectures/L16.pdf#page=15), [프로젝트](https://web.stanford.edu/class/cs277/winter2026/project/#project-report-due-mar-18-2026-1159-pm)<br>
> **관련 주제** [에이전트 평가](#model--agent-evaluation), [의료](#의료)

<a id="course-biods220"></a>**[BIODS 220 Artificial Intelligence in Healthcare](https://web.stanford.edu/class/archive/biods/biods220/biods220.1222/)** 2021년 가을<br>
측정값과 진료 문서 임베딩으로 예측하는 법을 다룹니다.

> **과제** [전자의무기록 과제](https://web.stanford.edu/class/archive/biods/biods220/biods220.1222/assignment2.html)<br>
> **실행 환경** MIMIC-III 접근 권한과 GCP 환경이 필요합니다.<br>
> **관련 주제** [표 데이터](#tabular-data--data-quality), [의료](#의료)

**학생 프로젝트 사례**

- **Finance & Manufacturing** [CS224N 재무 질의응답](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1246/final-reports/256942674.pdf#page=2), [2024년 봄 강의](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1246/), [CS230 제조 결함 탐지 (2019년 가을)](https://cs230.stanford.edu/projects_fall_2019/reports/26251851.pdf#page=1)

#### 공통 기초와 문제 해결

<a id="course-cs193t"></a>**[CS193T Thinking with AI](https://web.stanford.edu/class/archive/cs/cs193t/cs193t.1272/)** 2026년 가을<br>
코딩 에이전트의 입력과 수정안을 검토하고 사람과 LLM의 판정을 비교합니다.

> **검증** [입력 자료 선별](https://web.stanford.edu/class/archive/cs/cs193t/cs193t.1272/assignments/3-managing-sources/#part-2-ai-tool-work), [코딩 에이전트의 결과](https://web.stanford.edu/class/archive/cs/cs193t/cs193t.1272/assignments/6-coding-agents/#part-2-individual-ai-tool-work), [LLM 채점기](https://web.stanford.edu/class/archive/cs/cs193t/cs193t.1272/assignments/7-evals/#group-activity-1--eval-arena)<br>
> **참여 조건** Eval Arena는 수업 참여 코드가 필요합니다.<br>
> **관련 주제** [근거 확인](#evidence--verification), [사람의 결정권](#human-oversight)

<a id="course-cs106a"></a>**[CS106A Programming Methodology](https://web.stanford.edu/class/archive/cs/cs106a/cs106a.1272/)** 2026년 가을<br>
파일에서 이름과 연도별 순위를 읽고 중첩 딕셔너리로 조회하는 프로그램을 작성합니다.

> **과제** [이름과 연도별 순위 조회](https://web.stanford.edu/class/archive/cs/cs106a/cs106a.1272/handouts_w2021/homework-6a-babynames.html)<br>
> **관련 주제** [Python](#python--data-structures)

<a id="course-cs109"></a>**[CS109 Introduction to Probability for Computer Scientists](https://web.stanford.edu/class/archive/cs/cs109/cs109.1272/)** 2026년 가을<br>
조건부확률, 추정, 표본 분포를 강의와 공개 교재의 계산 예제로 다룹니다.

> **확률** [조건부확률과 표본 분포](https://web.stanford.edu/class/archive/cs/cs109/cs109.1272/schedule.html)<br>
> **접근 조건** 교재는 공개되어 있고 강의 과제는 Stanford 로그인이 필요합니다.<br>
> **관련 주제** [통계적 비교](#statistical-comparison), [확률](#probability--uncertainty)

<a id="course-cs129"></a>**[CS129 Applied Machine Learning](https://web.stanford.edu/class/cs129/)** 2026년 겨울<br>
회귀, 분류, 신경망과 군집화의 원리를 익히고 혼동 행렬, 편향과 분산, 역전파를 계산합니다.

> **문제** [문제 세트](https://web.stanford.edu/class/cs129/syllabus), [선형 회귀](https://web.stanford.edu/class/cs129/pset_2026/HW1_2026.pdf), [로지스틱 회귀](https://web.stanford.edu/class/cs129/pset_2026/HW1_2026.pdf#page=7), [혼동 행렬](https://web.stanford.edu/class/cs129/pset_2026/HW1_2026.pdf#page=9)<br>
> **분석** [편향과 분산](https://web.stanford.edu/class/cs129/pset_2026/HW2_2026.pdf#page=4), [역전파](https://web.stanford.edu/class/cs129/pset_2026/HW2_2026.pdf#page=6), [군집 평가](https://web.stanford.edu/class/cs129/pset_2026/PSET3_2026.pdf#page=5)<br>
> **수강 등록** Coursera 강의는 등록이 필요합니다.<br>
> **관련 주제** [회귀와 분류](#statistical-learning), [모델 검증](#model-validation), [역전파](#neural-networks--backpropagation)

<a id="course-cs229"></a>**[CS229 Machine Learning](https://cs229.stanford.edu/)** 2026년 여름<br>
지도학습과 비지도학습의 수학을 다룹니다. 공개 선형 회귀 노트는 2019년 여름 자료입니다.

> **강의 노트** [조건부확률](https://cs229.stanford.edu/section/cs229-prob.pdf#page=8), [선형 회귀 (2019년 여름)](https://cs229.stanford.edu/summer2019/cs229-notes1.pdf#page=1)<br>
> **접근 조건** 일부 수강 자료는 접근이 제한됩니다.<br>
> **관련 주제** [확률](#probability--uncertainty), [통계학습](#statistical-learning)

<a id="course-cs230"></a>**[CS230 Deep Learning](https://cs230.stanford.edu/)** 2026년 가을<br>
신경망을 훈련하고 오류를 분석합니다. 프로젝트에서 기준 모델과의 비교 결과를 보고합니다.

> **강의** [신경망 훈련과 오류 분석](https://cs230.stanford.edu/syllabus/), [프로젝트](https://cs230.stanford.edu/project/#project-deliverables)<br>
> **관련 주제** [모델 검증](#model-validation), [훈련 루프](#pytorch-training-loops)

<a id="course-cs221"></a>**[CS221 Artificial Intelligence: Principles and Techniques](https://stanford-cs221.github.io/autumn2026/)** 2026년 가을<br>
경유지 조건을 만족하는 최단 경로, A* 탐색과 MountainCar의 Q-learning을 구현합니다.

> **과제** [경유지 제약이 있는 최단 경로](https://stanford-cs221.github.io/autumn2026/assignments/hw3_route/index.html#3a), [A* 탐색](https://stanford-cs221.github.io/autumn2026/assignments/hw3_route/index.html#4a), [MountainCar의 Q-learning](https://stanford-cs221.github.io/autumn2026/assignments/hw4_mountaincar/index.html#4a)<br>
> **관련 주제** [경로 탐색](#state-space-search), [강화학습](#reinforcement-learning)

#### 알고리즘과 컴퓨터 시스템

<a id="course-cs103"></a>**[CS103 Mathematical Foundations of Computing](https://web.stanford.edu/class/archive/cs/cs103/cs103.1272/)** 2026년 가을<br>
문장의 논리 구조를 표현하고 C++ 조건식이 원래 의미를 보존하는지 검토합니다.

> **문제** [논리식과 C++ 조건문](https://web.stanford.edu/class/archive/cs/cs103/cs103.1272/psets/ps2/part1-logical-expression#problem-three-executable-logic)<br>
> **관련 주제** [작업 명세](#agent-context--specifications)

<a id="course-cs106b"></a>**[CS106B Programming Abstractions](https://web.stanford.edu/class/archive/cs/cs106b/cs106b.1272/)** 2026년 가을<br>
단어마다 문서 집합을 저장하고 집합 연산으로 질의를 처리하는 검색 엔진을 만듭니다.

> **과제** [작은 검색 엔진](https://web.stanford.edu/class/archive/cs/cs106b/cs106b.1272/assignments/2-adt-searchengine#3-create-inverted-index-in-buildindex), [시작 코드와 환경 (C++, Qt Creator)](https://web.stanford.edu/class/archive/cs/cs106b/cs106b.1272/assignments/2-adt/#getting-started)<br>
> **관련 주제** [역색인](#information-retrieval), [자료구조](#python--data-structures)

<a id="course-cs161"></a>**[CS161 Design and Analysis of Algorithms](https://stanford-cs161.github.io/winter2026/)** 2026년 겨울<br>
알고리즘의 실행 시간 상한을 구하고 너비 우선 탐색과 깊이 우선 탐색의 방문 순서를 비교합니다.

> **알고리즘** [실행 시간의 상한](https://stanford-cs161.github.io/winter2026/assets/files/HW1.pdf#page=2), [너비 우선, 깊이 우선 탐색](https://stanford-cs161.github.io/winter2026/assets/files/HW5.pdf#page=2)<br>
> **관련 주제** [자료구조](#python--data-structures), [경로 탐색](#state-space-search)

<a id="course-cs107"></a>**[CS107 Computer Organization & Systems](https://web.stanford.edu/class/archive/cs/cs107/cs107.1272/)** 2026년 가을<br>
비어 있는 메모리 블록을 찾아 재사용하는 힙 할당기를 구현합니다.

> **과제** [힙 할당기 (시작 코드는 수강생용)](https://web.stanford.edu/class/archive/cs/cs107/cs107.1272/assign6/#implementing-your-own-allocators)<br>
> **관련 주제** [GPU 메모리](#gpu-performance), [추론 최적화](#inference-optimization)

<a id="course-cs111"></a>**[CS111 Operating Systems Principles](https://web.stanford.edu/class/archive/cs/cs111/cs111.1272/)** 2026년 가을<br>
여러 승객이 동시에 마지막 좌석을 요청하는 상황을 잠금과 조건 변수로 처리합니다.

> **과제** [열차의 잔여 좌석과 탑승 동기화 (시작 코드는 수강생용)](https://web.stanford.edu/class/archive/cs/cs111/cs111.1272/assign4/#exercise-1-caltrain-automation)<br>
> **관련 주제** [동시성 제어](#software-design--access-control)

<a id="course-cs149"></a>**[CS149 Parallel Computing](https://gfxcourses.stanford.edu/cs149/fall25/)** 2025년 가을<br>
CPU 병렬화, CUDA 렌더링, 합성곱과 풀링 커널 융합을 구현하고 성능을 측정합니다.

> **과제** [CPU 병렬화 (ISPC)](https://github.com/stanford-cs149/asst1), [CUDA 렌더링 (NVIDIA GPU)](https://github.com/stanford-cs149/asst3), [커널 융합 (AWS Trainium2)](https://github.com/stanford-cs149/asst4-trainium2)<br>
> **관련 주제** [GPU 성능](#gpu-performance), [병렬 처리](#distributed-training)

<a id="다른-공개-강의와-실습-과정"></a>

### 공개 강의

- [Harvard CS50P](https://cs50.harvard.edu/python/) Python 입출력과 제어 흐름<br>
  [첫 프로그램과 입출력](https://cs50.harvard.edu/python/notes/0/#creating-code-with-python)
- [SQLBolt](https://sqlbolt.com/) SQL 조회, 조인과 집계<br>
  [SELECT](https://sqlbolt.com/lesson/select_queries_introduction), [표 연결](https://sqlbolt.com/lesson/select_queries_with_joins), [외부 조인](https://sqlbolt.com/lesson/select_queries_with_outer_joins), [그룹별 집계](https://sqlbolt.com/lesson/select_queries_with_aggregates)
- [Google Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course?hl=ko) 분류, 임곗값과 성능 지표<br>
  [분류 임곗값 실험](https://developers.google.com/machine-learning/crash-course/classification/thresholding?hl=ko#effect_of_threshold_on_true_and_false_positives_and_negatives), [정밀도와 재현율](https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall?hl=ko)
- [MIT 6.006 Introduction to Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/) 그래프 탐색과 알고리즘
- [MIT 18.03SC Differential Equations](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/) 미분방정식
- [UC Berkeley CS188](https://inst.eecs.berkeley.edu/~cs188/sp25/) 상태 공간 탐색과 의사결정<br>
  [Pacman 프로젝트](https://inst.eecs.berkeley.edu/~cs188/sp25/projects/proj1/)
- [Hugging Face LLM Course](https://huggingface.co/learn/llm-course/en/chapter1/1) 토큰화, 데이터 처리와 모델 훈련
- [Microsoft Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) 생성형 AI 앱 개발
- [Agent Engineer](https://addyosmani.com/agents/) Addy Osmani의 에이전트 설계와 구현 강의 [GitHub 원문](https://github.com/addyosmani/agent-engineer)<br>
  [Agentic RAG](https://addyosmani.com/agents/08-agentic-rag/#the-agentic-rag-loop), [실행 방식 선택](https://addyosmani.com/agents/18-orchestrators/#choosing-the-right-pattern), [기억과 검색](https://addyosmani.com/agents/05-memory-and-context/#memory-vs-rag), [MCP와 A2A](https://addyosmani.com/agents/14-agent-protocols-mcp-and-a2a/#when-to-use-a2a-vs-mcp), [AGENTS.md 작성](https://addyosmani.com/agents/15-agents-md/#what-goes-in-an-agentsmd-file), [결과와 과정 평가](https://addyosmani.com/agents/09-evaluating-and-testing-agents/#the-outside-in-approach)

### 도서와 공개 교재

#### 무료로 읽는 교재

- [Probability for Computer Scientists](https://chrispiech.github.io/probabilityForComputerScientists/en/index.html) 확률과 추정<br>
  [조건부확률](https://chrispiech.github.io/probabilityForComputerScientists/en/part1/cond_prob/), [부트스트랩](https://chrispiech.github.io/probabilityForComputerScientists/en/part4/bootstrapping/)
- [Speech and Language Processing (3rd ed., draft)](https://web.stanford.edu/~jurafsky/slp3/11.pdf) 언어 모델, 문서 검색과 RAG<br>
  [문서 점수](https://web.stanford.edu/~jurafsky/slp3/11.pdf#page=3), [검색 평가](https://web.stanford.edu/~jurafsky/slp3/11.pdf#page=10), [검색을 이용한 답변 생성](https://web.stanford.edu/~jurafsky/slp3/11.pdf#page=16)
- [An Introduction to Statistical Learning](https://www.statlearning.com/) 회귀, 트리와 교차 검증<br>
  [Python 자료](https://www.statlearning.com/resources-python), [재표집 노트북](https://github.com/intro-stat-learning/ISLP_labs/blob/stable/Ch05-resample-lab.ipynb)
- [Dive into Deep Learning](https://d2l.ai/) 선형대수와 신경망<br>
  [선형대수](https://d2l.ai/chapter_preliminaries/linear-algebra.html), [미분](https://d2l.ai/chapter_preliminaries/calculus.html), [softmax 회귀](https://d2l.ai/chapter_linear-classification/softmax-regression.html), [역전파](https://d2l.ai/chapter_multilayer-perceptrons/backprop.html)<br>
  **관련 주제** [행렬과 NumPy](#linear-algebra--numpy)
- [How to Scale Your Model](https://jax-ml.github.io/scaling-book/) GPU 성능과 추론 비용<br>
  [GPU 병목 분석](https://jax-ml.github.io/scaling-book/roofline/), [추론 비용 계산](https://jax-ml.github.io/scaling-book/inference/)
- [Pro Git](https://git-scm.com/book/ko/v2) Git으로 변경 이력 관리<br>
  [변경 내역과 파일 상태](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository)<br>
  **관련 주제** [실행 환경과 Git](#reproducible-programs)
- [Site Reliability Engineering](https://sre.google/sre-book/table-of-contents/) 서비스 신뢰성과 운영<br>
  [장애 대응](https://sre.google/sre-book/managing-incidents/)
- [The Site Reliability Workbook](https://sre.google/workbook/table-of-contents/) 목표 설정과 장애 대응 사례<br>
  [서비스 목표](https://sre.google/workbook/implementing-slos/), [경보](https://sre.google/workbook/alerting-on-slos/), [SLO 문서 예시](https://sre.google/workbook/slo-document/)
- [People + AI Guidebook](https://pair.withgoogle.com/guidebook/) 사용자 경험과 실패 복구<br>
  [AI를 적용할 문제](https://pair.withgoogle.com/chapter/People%20%2B%20AI%20Guidebook%20-%20User%20Needs%20%2B%20Defining%20Success.pdf#page=4), [실패 후 복구 방법](https://pair.withgoogle.com/chapter/People%20%2B%20AI%20Guidebook%20-%20Errors%20%2B%20Graceful%20Failure.pdf#page=15)

#### O’Reilly 도서

책 본문은 구독이나 구매가 필요할 수 있습니다.

**[Hands-On Large Language Models](https://www.oreilly.com/library/view/hands-on-large-language/9781098150952/)** 언어 모델의 구조와 의미 검색<br>
**공개** [저자 홈페이지](https://www.llm-book.com/), [전체 코드](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models)<br>
**구독** [모델 내부 구조](https://www.oreilly.com/library/view/hands-on-large-language/9781098150952/ch03.html), [의미 검색](https://www.oreilly.com/library/view/hands-on-large-language/9781098150952/ch08.html)

**[Natural Language Processing with Transformers](https://www.oreilly.com/library/view/natural-language-processing/9781098136789/)** Transformer 기반 자연어 처리<br>
**공개** [Transformer 구조 노트북](https://github.com/nlp-with-transformers/notebooks/blob/main/03_transformer-anatomy.ipynb)

**[Transformers: The Definitive Guide](https://www.oreilly.com/library/view/transformers-the-definitive/9781098167004/)** 비전 Transformer와 이미지 표현<br>
**공개** [ViT 패치와 임베딩 노트북](https://github.com/Nicolepcx/transformers-the-definitive-guide/blob/master/CH03/ch03_ViT_embeddings_tokens.ipynb)

**[AI Systems Performance Engineering](https://www.oreilly.com/library/view/ai-systems-performance/9798341627772/)** 추론 시스템과 하드웨어 최적화<br>
**공개** [여러 서버의 추론과 라우팅](https://github.com/cfregly/ai-performance-engineering#chapter-15-multi-node-inference-parallelism-and-routing)<br>
**구독** [여러 서버에 걸친 추론과 라우팅](https://www.oreilly.com/library/view/ai-systems-performance/9798341627772/ch15.html)

**[AI Engineering](https://www.oreilly.com/library/view/ai-engineering/9781098166298/)** 모델을 사용하는 서비스의 설계<br>
**공개** [프롬프트 예제](https://github.com/chiphuyen/aie-book/blob/main/prompt-examples.md)<br>
**구독** [프롬프트 설계](https://www.oreilly.com/library/view/ai-engineering/9781098166298/ch05.html)

**[Agentic Engineering](https://www.oreilly.com/library/view/agentic-engineering/0642572392291/)** 코딩 에이전트와 협업, 코드 리뷰 (출간 전 구독판)<br>
**공개** [Addy Osmani의 코드 리뷰 글](https://addyosmani.com/blog/agentic-code-review/)<br>
**구독** [개발 방식](https://www.oreilly.com/library/view/agentic-engineering/0642572392291/ch01.html), [작업 문맥](https://www.oreilly.com/library/view/agentic-engineering/0642572392291/ch04.html), [명세](https://www.oreilly.com/library/view/agentic-engineering/0642572392291/ch05.html), [코드 리뷰](https://www.oreilly.com/library/view/agentic-engineering/0642572392291/ch13.html)

**[Building Applications with AI Agents](https://www.oreilly.com/library/view/building-applications-with/9781098176495/)** 도구, 실행 제어와 메모리<br>
**공개** [고객 지원 에이전트 예제](https://github.com/michaelalbada/BuildingApplicationsWithAIAgents#examples)<br>
**구독** [도구 사용](https://www.oreilly.com/library/view/building-applications-with/9781098176495/ch04.html), [실행 조율](https://www.oreilly.com/library/view/building-applications-with/9781098176495/ch05.html), [지식과 메모리](https://www.oreilly.com/library/view/building-applications-with/9781098176495/ch06.html)

**[Evals for AI Engineers](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/)** 평가 설계와 실패 분석<br>
**공개** [저자 홈페이지](https://ai-evals.com/), [실행 기록으로 오류를 찾는 법](https://hamel.dev/blog/posts/evals-faq/#error-analysis-data-collection)<br>
**구독** [오류 분석](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/ch03.html), [자동 채점](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/ch05.html), [RAG 평가](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/ch07.html), [에이전트 평가](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/ch08.html)

<a id="논문과-실습-자료"></a>

### 논문과 기술 문서

#### 프로그래밍과 통계

- **Python** [Pyodide 콘솔](https://pyodide.org/en/stable/console.html), [기본 연산](https://docs.python.org/ko/3/tutorial/introduction.html#using-python-as-a-calculator), [제어 흐름과 함수](https://docs.python.org/ko/3/tutorial/controlflow.html), [자료구조](https://docs.python.org/ko/3/tutorial/datastructures.html), [가상 환경과 패키지](https://docs.python.org/ko/3/tutorial/venv.html)
- **Arrays & DataFrames** [NumPy 배열의 차원](https://numpy.org/doc/stable/user/absolute_beginners.html#array-attributes), [pandas 중복 처리](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.drop_duplicates.html), [그룹별 집계](https://pandas.pydata.org/docs/getting_started/intro_tutorials/06_calculate_statistics.html#aggregating-statistics-grouped-by-category)
- **Basic Statistics** [베이즈 추론](https://seeing-theory.brown.edu/bayesian-inference/index.html), [신뢰구간](https://seeing-theory.brown.edu/frequentist-inference/index.html), [NIST 비율의 신뢰구간](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm)
- **scikit-learn** [훈련과 예측](https://scikit-learn.org/stable/getting_started.html#fitting-and-predicting-estimator-basics), [정밀도와 재현율](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.precision_recall_fscore_support.html), [임곗값 조정](https://scikit-learn.org/stable/auto_examples/model_selection/plot_tuned_decision_threshold.html#tuning-the-decision-threshold), [혼동 행렬](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.confusion_matrix.html#sklearn.metrics.confusion_matrix), [Iris 데이터](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_iris.html)
- **Model Validation** [확률 보정](https://scikit-learn.org/stable/auto_examples/calibration/plot_compare_calibration.html), [과적합](https://scikit-learn.org/stable/auto_examples/model_selection/plot_underfitting_overfitting.html)
- **PyTorch** [텐서 연산](https://docs.pytorch.org/tutorials/beginner/basics/tensorqs_tutorial.html#operations-on-tensors), [신경망의 층](https://docs.pytorch.org/tutorials/beginner/basics/buildmodel_tutorial.html#model-layers), [훈련 루프](https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html#optimization-loop), [자동 미분](https://docs.pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html), [CS231n 기울기 검산](https://cs231n.github.io/neural-networks-3/#gradcheck)
- **Search & Decision Making** [너비 우선 탐색과 균일 비용 탐색](https://inst.eecs.berkeley.edu/~cs188/textbook/search/uninformed.html), [A*](https://inst.eecs.berkeley.edu/~cs188/textbook/search/informed.html), [마르코프 결정 과정](https://inst.eecs.berkeley.edu/~cs188/textbook/mdp/markov-decision-processes.html), [강화학습](https://inst.eecs.berkeley.edu/~cs188/textbook/rl/rl.html)

#### 언어 모델과 생성 모델

- **Training Data** [Datasheets for Datasets](https://arxiv.org/abs/1803.09010), [훈련 데이터 중복 제거](https://arxiv.org/abs/2107.06499), [대규모 데이터셋 처리](https://huggingface.co/learn/llm-course/en/chapter5/4)
- **Architecture & Scaling** [Attention Is All You Need](https://arxiv.org/abs/1706.03762), [RoFormer와 RoPE](https://arxiv.org/abs/2104.09864), [Chinchilla](https://arxiv.org/abs/2203.15556), [Transformer Explainer](https://poloclub.github.io/transformer-explainer/)
- **Tokens & Representations** [토큰 인코딩](https://huggingface.co/learn/llm-course/en/chapter2/4#encoding), [디코딩 전략](https://huggingface.co/docs/transformers/en/generation_strategies#basic-decoding-methods), [토큰 생성](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models/blob/main/chapter01/Chapter%201%20-%20Introduction%20to%20Language%20Models.ipynb), [층별 표현](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models/blob/main/chapter03/Chapter%203%20-%20Looking%20Inside%20LLMs.ipynb)
- **Post-Training** [LoRA](https://arxiv.org/abs/2106.09685), [DPO](https://arxiv.org/abs/2305.18290), [QLoRA](https://arxiv.org/abs/2305.14314), [SFT 데이터](https://huggingface.co/docs/trl/en/sft_trainer#expected-dataset-type-and-format), [LoRA 설정](https://huggingface.co/docs/peft/en/quicktour#peft-configuration-and-model), [DPO 선호 쌍](https://huggingface.co/docs/trl/en/dpo_trainer#expected-dataset-type-and-format), [GRPO의 상대적 보상](https://huggingface.co/docs/trl/en/grpo_trainer#computing-the-advantage)
- **Images** [DDPM](https://arxiv.org/abs/2006.11239), [Flow Matching](https://arxiv.org/abs/2210.02747), [Classifier-Free Guidance](https://arxiv.org/abs/2207.12598), [CLIP](https://arxiv.org/abs/2103.00020), [CLIPScore](https://arxiv.org/abs/2104.08718), [Diffusers 훈련](https://huggingface.co/docs/diffusers/en/tutorials/basic_training), [PyTorch 전이 학습](https://docs.pytorch.org/tutorials/beginner/transfer_learning_tutorial.html)
- **Speech & Graphs** [CTC 정렬](https://distill.pub/2017/ctc/), [음성 인식 오류율](https://huggingface.co/learn/audio-course/en/chapter5/evaluation#word-error-rate), [PyTorch Geometric](https://pytorch-geometric.readthedocs.io/en/latest/get_started/introduction.html)

#### 시스템과 소프트웨어 개발

- **GPU** [FlashAttention](https://arxiv.org/abs/2205.14135), [PyTorch DDP](https://docs.pytorch.org/tutorials/intermediate/ddp_tutorial.html#basic-use-case), [Kubernetes GPU 배정](https://kubernetes.io/docs/tasks/manage-gpus/scheduling-gpus/#manage-clusters-with-different-types-of-gpus)
- **Model Compression** [양자화 원리](https://huggingface.co/docs/transformers/quantization/concept_guide), [bitsandbytes](https://huggingface.co/docs/transformers/en/quantization/bitsandbytes), [지식 증류](https://docs.pytorch.org/tutorials/beginner/knowledge_distillation_tutorial.html#knowledge-distillation-run)
- **Inference Serving** [GQA](https://arxiv.org/abs/2305.13245), [Speculative Decoding](https://arxiv.org/abs/2211.17192), [PagedAttention](https://arxiv.org/abs/2309.06180), [vLLM 추론 서버](https://docs.vllm.ai/en/latest/getting_started/quickstart/#online-serving), [vLLM 부하 측정](https://docs.vllm.ai/en/latest/cli/bench/serve/)
- **MLflow** [실험 추적](https://mlflow.org/docs/latest/ml/tracking/quickstart/), [모델 저장](https://mlflow.org/docs/latest/ml/tracking/quickstart/#step-5---log-a-model-and-metadata-manually), [추론 서버](https://mlflow.org/docs/latest/ml/deployment/deploy-model-locally/#deploying-inference-server), [모델 버전과 별칭](https://mlflow.org/docs/latest/ml/model-registry/workflow/#deploy-and-organize-models-with-aliases-and-tags)
- **Code Quality** [재현 가능한 연구 코드](https://arxiv.org/abs/1609.00037), [Git 변경 기록](https://swcarpentry.github.io/git-novice/04-changes.html), [테스트 피라미드](https://martinfowler.com/articles/practical-test-pyramid.html)
- **Testing & CI** [pytest 첫 테스트](https://docs.pytest.org/en/stable/getting-started.html#create-your-first-test), [매개변수화](https://docs.pytest.org/en/stable/how-to/parametrize.html), [GitHub Actions](https://docs.github.com/en/actions/tutorials/build-and-test-code/python)
- **API** [Ollama 설치](https://docs.ollama.com/quickstart), [대화 요청](https://docs.ollama.com/api/chat), [JSON Schema](https://json-schema.org/understanding-json-schema/reference/object), [Pydantic](https://docs.pydantic.dev/latest/concepts/models/), [HTTP 멱등성](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2)
- **Related Topics** [모델 API](#model-apis), [구조화된 출력](#structured-outputs)

#### 데이터와 문서 검색

- **Data Lineage** [OpenLineage 객체 모델](https://openlineage.io/docs/spec/object-model/), [OpenLineage와 Docker](https://openlineage.io/getting-started/), [Airflow TaskFlow](https://airflow.apache.org/docs/apache-airflow/stable/tutorial/taskflow.html), [dbt 데이터 테스트](https://docs.getdbt.com/docs/build/data-tests#generic-data-tests)
- **SQL & Knowledge Graphs** [PostgreSQL 조인](https://www.postgresql.org/docs/current/tutorial-join.html), [트랜잭션](https://www.postgresql.org/docs/current/tutorial-transactions.html), [Wikidata SPARQL](https://www.wikidata.org/wiki/Wikidata:SPARQL_tutorial), [SUQL](https://arxiv.org/abs/2311.09818)
- **Vector Search** [HNSW](https://arxiv.org/abs/1603.09320), [multilingual-e5](https://huggingface.co/intfloat/multilingual-e5-small/blob/614241f622f53c4eeff9890bdc4f31cfecc418b3/README.md#usage), [Faiss 최근접 이웃 검색](https://github.com/facebookresearch/faiss/wiki/Getting-started), [Sentence Transformers 의미 검색](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html#manual-implementation)
- **Retrieval & Generation** [RAG](https://arxiv.org/abs/2005.11401), [RAGAS](https://arxiv.org/abs/2309.15217), [문서 분할과 재순위화 실험](https://huggingface.co/learn/cookbook/en/advanced_rag), [의미 검색과 재순위화](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models/blob/main/chapter08/Chapter%208%20-%20Semantic%20Search.ipynb)
- **Hugging Face** [GitHub 이슈 수집](https://huggingface.co/learn/cookbook/en/rag_zephyr_langchain#prepare-the-data), [RAG 구현](https://huggingface.co/learn/cookbook/en/rag_zephyr_langchain#create-the-embeddings--retriever)

#### 에이전트와 도구

- **Agent Architecture** [Building Effective Agents](https://www.anthropic.com/research/building-effective-agents), [ReAct](https://arxiv.org/abs/2210.03629), [Language Agent Tree Search](https://arxiv.org/html/2310.04406v3#alg1)
- **Tool Calling** [MCP 도구 목록](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#listing-tools), [MCP 호출](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#calling-tools), [Ollama 구조화된 출력](https://docs.ollama.com/capabilities/structured-outputs#generating-structured-json-with-a-schema), [단일 도구 호출](https://docs.ollama.com/capabilities/tool-calling#calling-a-single-tool), [도구 호출](https://docs.ollama.com/capabilities/tool-calling#multi-turn-tool-calling-agent-loop)
- **State & Recovery** [MemGPT](https://arxiv.org/abs/2310.08560), [LangGraph 작업 상태](https://docs.langchain.com/oss/python/langgraph/thinking-in-langgraph), [장기 기억](https://docs.langchain.com/oss/python/langgraph/add-memory), [Stripe 재시도 조건](https://docs.stripe.com/error-low-level#network-errors)
- **Anthropic** [Claude 프롬프트 예시](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#use-examples-effectively), [실행 흐름 설계](https://www.anthropic.com/research/building-effective-agents#building-blocks-workflows-and-agents), [장기 작업의 진행 기록](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents#incremental-progress)
- **Handoffs & Tracing** [LangChain 제어권 전달](https://docs.langchain.com/oss/python/langchain/multi-agent/handoffs#basic-implementation), [OpenTelemetry 실행 추적](https://opentelemetry.io/docs/concepts/signals/traces/#spans)
- **Evaluation Environments** [τ-bench 예약 규칙](https://arxiv.org/pdf/2406.12045v1#page=17), [SWE-bench 평가 실행](https://www.swebench.com/SWE-bench/guides/evaluation/)

#### 평가와 안전성

- **Fact Verification** [FEVER 데이터셋](https://fever.ai/dataset/fever.html), [FActScore](https://aclanthology.org/2023.emnlp-main.741.pdf#page=1), [ALCE](https://aclanthology.org/2023.emnlp-main.398.pdf#page=4)
- **Evaluation & Optimization** [HELM](https://arxiv.org/abs/2211.09110), [MT-Bench](https://arxiv.org/abs/2306.05685), [GEPA](https://arxiv.org/abs/2507.19457), [MIPROv2](https://dspy.ai/current/api/optimizers/MIPROv2/), [DSPy 최적화](https://dspy.ai/current/tutorials/gepa_ai_program/), [Anthropic 채점기 선택](https://www.anthropic.com/research/demystifying-evals-for-ai-agents#types-of-graders-for-agents)
- **Safety & Fairness** [W3C 데이터 최소화](https://www.w3.org/TR/privacy-principles/#data-minimization), [CheckList 논문](https://aclanthology.org/2020.acl-main.442.pdf#page=3), [CheckList 코드](https://github.com/marcotcr/checklist), [기회 균등](https://arxiv.org/pdf/1610.02413#page=4), [Fairlearn 집단별 지표](https://fairlearn.org/main/auto_examples/plot_credit_loan_decisions.html)
- **A/B Testing** [Microsoft 실험 설계](https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-pre-experiment-stage/), [실험 중 점검](https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-during-experiment-stage/), [두 비율 검정](https://www.statsmodels.org/stable/generated/statsmodels.stats.proportion.proportions_ztest.html), [비율 차이의 신뢰구간](https://www.statsmodels.org/stable/generated/statsmodels.stats.proportion.confint_proportions_2indep.html)

#### 제품 효과와 산업별 사례

- **User Experience** [GOV.UK 완료율 계산](https://www.gov.uk/service-manual/measuring-success/measuring-completion-rate#calculate-completion-rate), [Guidelines for Human-AI Interaction](https://www.microsoft.com/en-us/research/publication/guidelines-for-human-ai-interaction/), [HAX Workbook](https://www.microsoft.com/en-us/haxtoolkit/workbook/), [추천 순서와 사용자 행동](https://arxiv.org/pdf/1710.11214v2#page=1)
- **Productivity & Cost** [GitHub Copilot 생산성 실험](https://arxiv.org/abs/2302.06590), [Generative AI at Work](https://arxiv.org/abs/2304.11771), [FrugalGPT](https://arxiv.org/abs/2305.05176)
- **Healthcare & Research** [전자의무기록](https://web.stanford.edu/class/archive/biods/biods220/biods220.1222/lectures/lecture6.pdf#page=46), [The AI Scientist](https://arxiv.org/pdf/2408.06292v1#page=3)
- **Education & Law** [Stanford 수업 과제 설계](https://teachingcommons.stanford.edu/teaching-guides/artificial-intelligence-teaching-guide/integrating-ai-assignments), [Stanford Law School 법률 조사](https://ailearninghub.law.stanford.edu/harvey-ai-at-sls/legal-research/)

### 다른 로드맵과 읽을거리

- [LLM Course](https://github.com/mlabonne/llm-course) Maxime Labonne의 언어 모델 학습 과정<br>
  [Llama 3.1 미세조정 예제](https://mlabonne.github.io/blog/posts/2024-07-29_Finetune_Llama31.html)
- [AI Engineer Roadmap](https://github.com/amitshekhariitbhu/ai-engineer-roadmap) Amit Shekhar의 AI 엔지니어 학습 지도<br>
  [단계별 학습 안내](https://github.com/amitshekhariitbhu/ai-engineer-roadmap#how-to-use-this-roadmap), [Machine Learning](https://outcomeschool.com/blog/machine-learning), [LoRA](https://outcomeschool.com/blog/lora-low-rank-adaptation-of-llms), [RAG 평가](https://outcomeschool.com/blog/rag-evaluation), [에이전트 실행 루프](https://outcomeschool.com/blog/ai-agent-loop)
- [roadmap.sh AI Engineer](https://roadmap.sh/ai-engineer) 모델 API부터 검색과 에이전트까지
- [AI Learning Roadmaps](https://github.com/bishwaghimire/ai-learning-roadmaps/tree/main) 머신러닝과 딥러닝의 분야별 학습 경로
- [Awesome Engineering AI](https://github.com/Lancetnik/awesome-engineering-ai) 소프트웨어 개발에 사용하는 AI 도구와 사례
- [Your Ambition is your Agent’s Bottleneck](https://x.com/addyosmani/status/2128026328871952420) Addy Osmani의 글 (X 로그인과 접속 환경에 따라 열람 제한)
