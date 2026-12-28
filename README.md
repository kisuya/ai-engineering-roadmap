# AI Engineering Roadmap

<a id="ai-engineering"></a><a id="ai-education-roadmap"></a><a id="fields"></a><a id="전체-지도"></a><a id="pathways"></a><a id="역할별-과정"></a><a id="connections"></a><a id="트랙-사이의-연결"></a><a id="직무별-학습-경로와-첫-실습"></a><a id="분야별-학습-지도"></a>

1. **공통 기초**<br>
   [AI Literacy & Judgment](#ai-literacy--judgment)　[Programming Foundations](#programming-foundations)　[Mathematics & Machine Learning](#mathematics--machine-learning)

2. **전문 분야**<br>
   [LLM Engineering](#llm-engineering)　[LLM Adaptation](#llm-adaptation)　[AI Systems & Inference](#ai-systems--inference)<br>
   [LLM Applications](#llm-applications)　[Agent Engineering](#agent-engineering)<br>
   [Modern Software Development](#modern-software-development)

3. **평가와 제품 적용**<br>
   [AI Evaluation & Improvement](#ai-evaluation--improvement)　[AI Product & Transformation](#ai-product--transformation)

4. **응용 분야**<br>
   [Generative & Multimodal Models](#generative--multimodal-models)<br>
   [도메인](#도메인)　[모달리티](#모달리티)

5. **강의와 도서**<br>
   [강좌 비교](#stanford-강좌-비교)　[Stanford 강좌](#stanford-강좌)　[공개 강의](#공개-강의)<br>
   [도서와 교재](#도서와-공개-교재)　[논문과 기술 문서](#논문과-기술-문서)　[로드맵](#다른-로드맵과-읽을거리)

<a id="공통-기초"></a>

## 1. 공통 기초

<a id="ai-foundations"></a>

### AI Literacy & Judgment

워크숍을 준비하는 팀이 AI에 초대장 작성과 견적 비교를 맡깁니다. 초안에서 근거가 필요한 문장을 찾아내고, 가격이나 예약 조건은 누가 확정할지 정합니다.

<a id="1-prediction--generation"></a><a id="parts"></a><a id="분야별-학습"></a><a id="foundations"></a><a id="f-공통-역량과-기반"></a><a id="1부-ai로-풀-문제와-판단"></a><a id="문제-정의와-판단"></a><a id="1부-문제-정의와-판단"></a><a id="f0-ai-문제-해결과-판단"></a><a id="f01-ai-이해"></a><a id="f03-ai와의-협업"></a><a id="1장prediction--generation"></a><a id="54-prediction--generation"></a>

#### Prediction & Generation

지난해 참석률은 75%였습니다. 올해 100명이 신청하자 AI가 초대장에 ‘선착순 75명’이라고 썼습니다. **이 숫자는 무엇을 뜻할까요?**

- **Numerical Prediction** 같은 참석률을 가정하면 75명이 올 것으로 예상됩니다. 정원과 선발 방식은 주최 측이 따로 정합니다.
- **Text Generation** 언어 모델은 앞선 토큰을 보고 다음 토큰의 확률을 구합니다. ‘선착순’이 문맥에 잘 맞아도 주최 측이 정한 조건과는 다를 수 있습니다.
- **Error & Uncertainty** 계약서에 정원이 100명이라면 ‘정원 75명’은 오류입니다. 정원 항목이 비어 있다면 확인이 필요합니다.
- **Task Delegation & Prompting** “예상 인원은 내부 메모에만 쓰고 초대장에는 확정된 조건만 넣어 주세요.” 초안을 받은 뒤에는 검토와 수정까지 합쳐 얼마나 걸렸는지 봅니다.

> **강의** CME295 [다음 토큰을 예측하는 원리](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf#page=12)<br>
> **노트북** Hands-On Large Language Models [토큰 생성 과정](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models/blob/main/chapter01/Chapter%201%20-%20Introduction%20to%20Language%20Models.ipynb)

<a id="2-problem-definition"></a><a id="f02-문제-정의"></a><a id="t61-opportunity--discovery"></a><a id="2장problem-definition"></a><a id="55-problem-definition"></a>

#### Problem Definition

워크숍 담당자는 “예약 챗봇이 필요하다”고 합니다. 기록에는 **회의실을 고르기까지 네 번 검색했다는 사실**만 남았습니다.

- **Symptoms & Root Causes** 수용 인원을 찾지 못한 사람과 네 곳의 가격을 비교한 사람은 같은 검색 기록을 남길 수 있습니다.
- **User Interviews** “두 번째 검색에서 무엇을 바꾸셨나요?”라고 물으면 첫 검색에서 부족했던 정보를 알 수 있습니다.
- **Constraints & Assumptions** 여덟 명이 앉을 수 있어야 합니다. 좌석 수를 표시하면 더 빨리 고를 수 있다는 가정은 따로 검증합니다.
- **Baseline Comparison** 현재 화면, 인원 필터를 넣은 화면, 필터와 챗봇을 함께 제공하는 화면에서 예약 시간을 비교합니다.
- **Success Metrics** 원하는 방과 시각이 대장에 한 건만 남아야 성공입니다. 같은 사람이 세 번 클릭했을 때 몇 번의 시도로 셀지도 성공률에 영향을 줍니다.

> **가이드** Google PAIR [AI가 필요한 문제와 성공 기준](https://pair.withgoogle.com/chapter/People%20%2B%20AI%20Guidebook%20-%20User%20Needs%20%2B%20Defining%20Success.pdf#page=4)<br>
> **과제** CS193V [사용자 인터뷰](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/#step-four-conduct-interviews), [조사 결과로 문제 정의하기](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/#step-five-define-a-concrete-problem)<br>
> **해설** GOV.UK [사용자 과업의 완료율 계산](https://www.gov.uk/service-manual/measuring-success/measuring-completion-rate#calculate-completion-rate)

<a id="3-evidence--verification"></a><a id="f04-근거-검증과-판단"></a><a id="3장evidence--verification"></a><a id="56-evidence--verification"></a>

#### Evidence & Verification

AI는 ‘좌석 12개에 설치비 포함 20만 원’이라고 답했습니다. 견적서에는 ‘**최대 20명, 대관료 20만 원**’이라고만 적혀 있습니다.

- **Claim Decomposition** 좌석 수, 대관료, 설치비 포함 여부를 따로 적습니다. 하나의 문장 안에서도 확인할 사실은 세 가지입니다.
- **Evidence Verification** 견적서에서 대관료는 확인됩니다. 최대 수용 인원만으로는 좌석 수나 설치비 포함 여부를 알 수 없습니다.
- **Conflicting Sources** 다른 견적서에 ‘설치비 별도’가 보이면 지점과 계약 기간부터 맞춰 봅니다. 서로 다른 지점의 가격이라면 두 문서 모두 맞을 수 있습니다.
- **Citation & Abstention** 인용이 주장을 뒷받침하는지, 근거가 빠진 항목은 없는지 살핍니다. 공지할 수 있는 금액은 대관료 20만 원입니다. 총액은 업체에 물어야 합니다.

> **강의** CS224V [WikiChat의 사실 검증 과정](https://web.stanford.edu/class/cs224v/lectures_2026/l-freetext.pdf#page=31)<br>
> **논문** [FActScore의 주장 분해](https://aclanthology.org/2023.emnlp-main.741.pdf#page=1), [ALCE의 인용 평가](https://aclanthology.org/2023.emnlp-main.398.pdf#page=4)

<a id="4-human-oversight"></a><a id="f05-시스템-사고"></a><a id="f06-책임-있는-ai-활용"></a><a id="4장human-oversight"></a><a id="57-human-oversight"></a>

#### Human Oversight

팀장이 대여료 35만 원을 승인한 뒤 수수료 2만 원이 붙었습니다. **37만 원을 결제하려면 누구의 승인이 필요할까요?**

- **Data Minimization** 빈방을 조회할 때는 날짜와 인원만 전달합니다. 결제 정보는 예약을 확정하는 단계에서만 필요합니다.
- **Approval Scope** 승인한 장소와 시각, 금액을 실행 직전에 대조합니다. 35만 원에 대한 승인을 37만 원 결제에 쓸 수는 없습니다.
- **Cancellation & Recovery** 다시 승인을 받아 결제했는데 응답이 끊겼다면 주문 번호로 처리 상태부터 조회합니다. 중복 결제라면 취소할 담당자와 절차가 필요합니다.
- **Position Bias & Feedback Loops** 목록의 첫 항목은 눈에 잘 띄어 클릭이 많을 수 있습니다. 이 기록으로 추천 모델을 훈련하면 노출 순서가 선호로 굳어질 수 있습니다.

> **논문** τ-bench [항공 예약을 변경하기 전 사용자 동의 확인](https://arxiv.org/pdf/2406.12045v1#page=17)<br>
> **원칙** W3C [데이터 최소화](https://www.w3.org/TR/privacy-principles/#data-minimization)<br>
> **연구 사례** [추천 결과가 다음 훈련 데이터에 미치는 영향](https://arxiv.org/pdf/1710.11214v2#page=1)

### Programming Foundations

대여 기록에 같은 요청이 두 번 남았습니다. Python으로 중복을 찾고 SQL로 다른 표와 대조합니다. 동료가 같은 결과를 얻을 수 있도록 코드와 데이터의 버전도 기록합니다.

<a id="5-python--data-structures"></a><a id="58-python--data-structures"></a>

#### Python & Data Structures

대여 기록은 101행인데 요청 번호는 100개입니다. 중복된 요청을 찾으려면 번호별로 기록을 셀 수 있어야 합니다.

- **Data Types & Conditionals** 문자열 `"50000"`을 금액으로 비교하려면 숫자로 변환해야 합니다. 값이 없는 경우와 금액이 0원인 경우도 구별합니다.
- **Loops & Data Structures** 리스트를 순서대로 읽으며 딕셔너리에 요청 번호별 횟수를 기록합니다. 고유한 번호가 몇 개인지만 알고 싶다면 집합을 씁니다.
- **Functions** 입력 검사와 금액 합산을 나눕니다. 잘못된 행을 발견했을 때 함수가 어떤 값을 돌려줄지 정하고 정상 입력과 비교합니다.

> **강의** Harvard CS50P [첫 프로그램의 입력과 출력](https://cs50.harvard.edu/python/notes/0/#creating-code-with-python)<br>
> **자습서** Python [조건문, 반복문과 함수](https://docs.python.org/ko/3/tutorial/controlflow.html), [리스트, 집합과 딕셔너리](https://docs.python.org/ko/3/tutorial/datastructures.html)

<a id="6-reproducible-programs"></a><a id="서비스-개발"></a><a id="소프트웨어와-데이터"></a><a id="5부-소프트웨어와-데이터"></a><a id="f2-소프트웨어-엔지니어링"></a><a id="f21-프로그래밍-기초"></a><a id="18장reproducible-programs"></a><a id="18-reproducible-programs"></a><a id="59-reproducible-programs"></a>

#### Reproducible Programs

같은 파일을 읽었다는데 두 사람의 집계 결과가 다릅니다. 코드를 고치기 전에 서로의 실행 조건을 비교합니다.

- **Environments & Dependencies** 프로젝트마다 가상 환경을 만들고 Python과 라이브러리 버전을 기록합니다. 실행한 명령과 설정도 일치해야 차이의 원인을 좁힐 수 있습니다.
- **Git** 작업 중인 변경, 다음 커밋에 넣은 변경, 마지막 커밋을 구별합니다. 집계 규칙을 바꾼 커밋을 찾고 그 전후에 같은 입력을 넣어 봅니다.
- **Data Versioning** 파일 이름이 같아도 내용이 달라질 수 있습니다. 입력의 버전이나 해시와 코드의 커밋을 함께 남깁니다.

> **자습서** Python [가상 환경과 패키지 관리](https://docs.python.org/ko/3/tutorial/venv.html)<br>
> **교재** Pro Git [파일 상태와 변경 내역 확인](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository)<br>
> **논문** [재현 가능한 연구 코드의 조건](https://arxiv.org/abs/1609.00037)

<a id="data-engineer"></a><a id="7-tabular-data--data-quality"></a><a id="60-tabular-data--data-quality"></a>

#### Tabular Data & Data Quality

같은 요청 번호로 ‘신청’과 ‘반납’이 한 행씩 있습니다. 두 행 중 하나를 지우면 대여 기간을 계산할 수 없습니다.

- **Data Granularity** 요청 한 건을 기록하는 표와 상태 변경 한 번을 기록하는 표는 키가 다릅니다. 어느 열이 행을 구별하는지 먼저 정합니다.
- **Missing Values & Duplicates** 반납일이 비어 있으면 아직 대여 중인지, 기록이 빠졌는지 확인합니다. 중복 여부는 요청 번호와 상태, 발생 시각을 함께 비교해 판단합니다.
- **Aggregation** 팀별 대여 건수는 고유한 요청 수로, 처리 작업량은 상태 변경 횟수로 셉니다. 같은 표라도 질문에 따라 분모가 달라집니다.
- **SQL** 회의실 목록에 유효한 예약을 `LEFT JOIN`한 뒤 방 번호로 묶습니다. 빈방에도 한 행이 남아 `COUNT(*)`는 1이지만 예약 번호만 세는 `COUNT(request_id)`는 0입니다.

> **강의** CS145 [조인할 때 행이 늘어나는 이유](https://cs145.web.app/Module1-SQL/joins.html)<br>
> **예제** SQLBolt [외부 조인과 누락된 값](https://sqlbolt.com/lesson/select_queries_with_outer_joins), [그룹별 집계](https://sqlbolt.com/lesson/select_queries_with_aggregates)<br>
> **문서** pandas [중복 행 처리](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.drop_duplicates.html), [그룹별 집계](https://pandas.pydata.org/docs/getting_started/intro_tutorials/06_calculate_statistics.html#aggregating-statistics-grouped-by-category)

<a id="ml-engineer"></a><a id="811예측과-검증"></a>

### Mathematics & Machine Learning

반납이 늦을 확률을 예측하는 모델은 처음 보는 대여 기록에도 잘 맞을까요? 행렬로 입력을 표현하고 손실을 줄인 뒤, 훈련에 쓰지 않은 데이터로 검증합니다. 경로 탐색과 강화학습은 행동을 선택하는 문제로 이어집니다.

<a id="6164예측과-검증"></a><a id="8-linear-algebra--numpy"></a><a id="tracks"></a><a id="t-전문-트랙"></a><a id="t1t6-분야별-자료"></a><a id="모델-개발"></a><a id="모델이-배우는-원리"></a><a id="2부-모델이-배우는-원리"></a><a id="f1-ai와-계산의-기반"></a><a id="f11-수학과-통계"></a><a id="61-linear-algebra--numpy"></a>

#### Linear Algebra & NumPy

주문 32건에 거리와 물량이 하나씩 있습니다. 두 특성에 서로 다른 가중치를 주고 한 번의 연산으로 주문별 점수를 계산합니다.

- **Vectors & Dot Products** 한 주문을 `[거리, 물량]`으로 나타냅니다. 각 성분에 가중치를 곱하고 합하면 점수 하나가 됩니다.
- **Matrix Multiplication** 입력이 `(32, 2)`, 가중치가 `(2, 1)`이면 결과는 `(32, 1)`입니다. 가운데 맞닿는 2는 입력 특성의 수입니다.
- **Broadcasting** NumPy에서 `(32, 1)`과 `(32,)`를 빼면 결과가 `(32, 32)`입니다. 주문별 오차를 구하려면 예측과 정답의 모양을 맞춰야 합니다.

> **교재** Dive into Deep Learning [벡터의 내적과 행렬 곱](https://d2l.ai/chapter_preliminaries/linear-algebra.html)<br>
> **문서** NumPy [배열의 축, 차원과 크기](https://numpy.org/doc/stable/user/absolute_beginners.html#array-attributes)

<a id="9-probability--uncertainty"></a><a id="5장probability--uncertainty"></a><a id="5-probability--uncertainty"></a><a id="62-probability--uncertainty"></a>

#### Probability & Uncertainty

배송 지연의 90%를 찾아내는 경보가 있습니다. **경보를 받은 주문 중 90%가 늦는다는 뜻일까요?**

- **Conditional Probability** 주문 1,000건 중 10건이 늦었고 그중 9건에 경보가 울렸습니다. 제때 도착한 주문에서도 경보가 11번 울렸습니다.
- **Bayes’ Rule** 늦은 주문에서 경보가 울릴 확률은 9/10입니다. 반대로 경보가 울렸을 때 늦을 확률은 9/20, 즉 45%입니다.
- **Sampling & Confidence Intervals** 경보 20건 중 9건과 2,000건 중 900건은 비율이 같습니다. 독립 표본이라면 후자의 신뢰구간이 더 좁습니다.
- **Expectation & Variance** 지연 시간이 0분과 20분일 확률이 각각 절반이면 기댓값은 10분입니다. 항상 10분 늦는 경우와 평균은 같아도 지연 시간의 분산은 다릅니다.
- **Probability Calibration** 모델이 지연 확률을 80%로 예측한 주문만 모아 실제로 80%가 늦었는지 확인합니다.

> **교재** CS109 [조건에 따라 달라지는 표본 공간](https://chrispiech.github.io/probabilityForComputerScientists/en/part1/cond_prob/)<br>
> **시각화** Seeing Theory [베이즈 추론](https://seeing-theory.brown.edu/bayesian-inference/index.html), [표본과 신뢰구간](https://seeing-theory.brown.edu/frequentist-inference/index.html)<br>
> **예제** scikit-learn [예측 확률의 보정](https://scikit-learn.org/stable/auto_examples/calibration/plot_compare_calibration.html)

<a id="10-statistical-learning"></a><a id="f15-통계적-학습과-모델-선택"></a><a id="6장statistical-learning"></a><a id="6-statistical-learning"></a><a id="63-statistical-learning"></a>

#### Statistical Learning

배송팀은 **지연 시간**을, 고객센터는 **30분 초과 여부**를 예측하려고 합니다. 같은 배송 기록으로도 정답과 평가 기준이 달라집니다.

- **Features & Targets** 주문 시점에 아는 거리와 물량을 입력으로 쓰고 실제 지연 시간을 정답으로 둡니다. 배송이 끝난 뒤에야 알 수 있는 정보가 입력에 들어가면 평가가 왜곡됩니다.
- **Regression & Classification** 회귀에서는 지연 시간을 분 단위로 예측합니다. 분류에서는 30분 초과 확률을 구해 알림 여부를 정합니다.
- **Decision Trees & Ensembles** 트리는 거리나 물량에 따라 주문을 나눕니다. 여러 트리의 예측을 평균 내거나 앞선 모델이 남긴 오차를 다음 트리가 줄이게 할 수 있습니다.
- **Unsupervised Learning** 지연 기록이 없어도 군집화로 비슷한 주문을 묶거나 PCA로 변동을 많이 보존하는 축을 찾을 수 있습니다.

> **교재** An Introduction to Statistical Learning [회귀와 분류의 Python 자료](https://www.statlearning.com/resources-python)<br>
> **문서** scikit-learn [모델 훈련과 예측](https://scikit-learn.org/stable/getting_started.html#fitting-and-predicting-estimator-basics)

<a id="11-model-validation"></a><a id="64-model-validation"></a>

#### Model Validation

전체 주문의 1%만 늦는다면 항상 ‘정시 도착’이라고 해도 정확도는 99%입니다. 이 모델은 늦는 주문을 한 건도 찾아내지 못합니다.

- **Baselines & Metrics** 지연 시간은 분 단위 평균 절대 오차로 비교합니다. 경보의 정밀도는 경보 중 실제 지연 비율, 재현율은 지연 중 경보로 잡은 비율입니다.
- **Train/Validation/Test Split** 4월 자료로 훈련하고 5월 자료로 설정을 고릅니다. 6월 자료는 최종 평가에만 써서 미래 주문을 예측할 때와 같은 시간 순서를 지킵니다.
- **Decision Thresholds** 경보 기준을 높이자 오탐이 12건에서 2건으로 줄고 놓친 지연은 2건에서 4건으로 늘었습니다. 불필요한 경보 10건과 지연 2건의 비용을 비교합니다.
- **Overfitting & Regularization** 훈련 오차만 줄어들면 모델 복잡도를 낮추거나 가중치 크기에 페널티를 줍니다. 같은 검증 표본에서 기준선과 비교합니다.
- **Cross-Validation** 표본을 여러 번 나눠 결과가 얼마나 흔들리는지 봅니다. 같은 고객의 기록을 묶어야 하는지, 시점별로 나눠야 하는지는 실제 예측 시나리오에 달려 있습니다.

> **강의** Google 머신러닝 단기집중과정 [분류 임곗값](https://developers.google.com/machine-learning/crash-course/classification/thresholding?hl=ko#effect_of_threshold_on_true_and_false_positives_and_negatives), [정밀도와 재현율](https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall?hl=ko)<br>
> **예제** scikit-learn [과소적합과 과적합 비교](https://scikit-learn.org/stable/auto_examples/model_selection/plot_underfitting_overfitting.html)<br>
> **노트북** ISLP [교차 검증과 재표집](https://github.com/intro-stat-learning/ISLP_labs/blob/stable/Ch05-resample-lab.ipynb)

<a id="6567신경망-훈련"></a><a id="1214신경망-훈련"></a><a id="12-derivatives--optimization"></a><a id="65-derivatives--optimization"></a>

#### Derivatives & Optimization

배송 지연을 20분으로 예측했지만 실제로는 35분 늦었습니다. **15분의 오차를 줄이려면 어느 가중치를 얼마나 바꿔야 할까요?**

- **Loss Functions** 오차를 제곱하면 큰 오차에 더 많은 비용을 부과합니다. 여러 주문의 손실을 평균 내면 모델이 줄여야 할 값 하나가 됩니다.
- **Gradients** 예측이 `2w`, 정답이 1이면 손실을 `(2w − 1)² / 2`로 둘 수 있습니다. `w = 1.5`에서 기울기는 4이므로 가중치를 조금 줄이면 손실이 내려갑니다.
- **Chain Rule** 예측값에 대한 손실의 미분은 `2w − 1`입니다. 여기에 가중치에 대한 예측값의 미분 2를 곱하면 가중치에 대한 손실의 미분 `2(2w − 1)`을 얻습니다.
- **Gradient Checking** 가중치 하나를 기준값에서 조금 늘렸다가 줄입니다. 두 손실의 차이를 두 가중치 값의 차이로 나누면 자동 미분과 비교할 근삿값이 나옵니다.
- **Gradient Descent** 학습률이 0.1이면 가중치는 `1.5 − 0.1 × 4 = 1.1`이 됩니다. 한 번에 너무 멀리 움직이면 손실이 오히려 커질 수 있습니다.

> **교재** Dive into Deep Learning [미분과 연쇄법칙](https://d2l.ai/chapter_preliminaries/calculus.html)<br>
> **강의 노트** CS231n [수치 미분으로 기울기 검산하기](https://cs231n.github.io/neural-networks-3/#gradcheck)

<a id="13-neural-networks--backpropagation"></a><a id="f13-머신러닝과-신경망-기초"></a><a id="f13-신경망과-언어-모델"></a><a id="7장neural-networks--optimization"></a><a id="7-neural-networks--optimization"></a><a id="66-neural-networks--backpropagation"></a>

#### Neural Networks & Backpropagation

거리가 똑같아도 물량이 일정 수준을 넘으면 배송이 급격히 늦어집니다. 신경망은 이런 비선형 관계를 여러 층에 걸쳐 표현합니다.

- **Forward Pass** 선형층이 입력을 가중합으로 바꾸고 ReLU 같은 활성화 함수가 비선형성을 더합니다. 선형 연산만 여러 번 적용하면 하나의 선형 연산으로 합칠 수 있습니다.
- **Softmax & Cross-Entropy** softmax로 점수를 확률로 바꿉니다. 실제로 늦은 주문에 낮은 지연 확률을 줄수록 교차엔트로피 손실이 커집니다. 실제 분포를 쓸 때보다 늘어난 기대 로그 손실이 KL 발산입니다.
- **Backpropagation** 연쇄법칙으로 출력에서 입력 방향으로 거슬러 올라가며 손실을 각 가중치로 미분합니다. 한 층의 출력이 다음 층의 입력이므로 둘의 차원이 맞아야 합니다.

> **강의** CS224N [계산 그래프와 역전파](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture03-neuralnets.pdf#page=56)<br>
> **교재** Dive into Deep Learning [Softmax 회귀](https://d2l.ai/chapter_linear-classification/softmax-regression.html), [순전파와 역전파](https://d2l.ai/chapter_multilayer-perceptrons/backprop.html)

<a id="14-pytorch-training-loops"></a><a id="67-pytorch-training-loops"></a>

#### PyTorch Training Loops

첫 배치의 손실은 줄었는데 두 번째 배치부터 값이 크게 흔들립니다. 한 번의 갱신에서 어떤 값이 남고 사라지는지 추적합니다.

- **Mini-Batches** 데이터를 묶어 읽고, 모델 출력과 정답의 차원을 확인합니다. 배열의 모양을 잘못 맞추면 다른 주문의 정답과 비교할 수 있습니다.
- **Parameter Updates** 한 배치마다 기울기를 지우고 손실을 계산한 뒤 `backward()`와 `step()`을 호출합니다. Adam은 기울기와 그 제곱의 이동평균으로 갱신 폭을 조절합니다.
- **Validation** 평가 모드에서 기울기 계산을 끄고 검증 손실을 잽니다. 훈련 손실이 계속 내려가도 검증 손실이 올라가면 과적합을 의심합니다.

> **예제** PyTorch [텐서 연산](https://docs.pytorch.org/tutorials/beginner/basics/tensorqs_tutorial.html#operations-on-tensors), [자동 미분](https://docs.pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html), [훈련과 검증 루프](https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html#optimization-loop)<br>
> **문서** MLflow [실험별 설정과 성능 기록](https://mlflow.org/docs/latest/ml/tracking/quickstart/)

<a id="6869경로-탐색과-의사결정"></a><a id="1516경로-탐색과-의사결정-선택"></a><a id="15-state-space-search"></a><a id="f12-알고리즘과-인공지능"></a><a id="8장search--decision-making"></a><a id="8-search--decision-making"></a><a id="68-state-space-search"></a>

#### State-Space Search

경로 A는 두 구간에 12분, B는 세 구간에 9분이 걸립니다. 구간이 가장 적은 길과 가장 빨리 도착하는 길이 다릅니다.

- **State Space** 교차로를 상태로, 도로를 따라 이동하는 일을 행동으로 둡니다. 여러 곳에 배송한다면 같은 교차로에서도 남은 배송지에 따라 다음 선택이 달라집니다.
- **Breadth-First Search (BFS)** 큐에 넣은 순서로 탐색하면 구간이 적은 A를 먼저 찾습니다. 구간별 비용이 같다면 비용도 최소입니다.
- **Uniform-Cost Search & A\*** 누적 시간 순으로 탐색하면 B를 찾습니다. A*는 남은 시간의 추정치까지 더해 총비용이 작을 것으로 예상되는 경로부터 살핍니다.

> **교재** UC Berkeley CS188 [너비 우선 탐색과 균일 비용 탐색](https://inst.eecs.berkeley.edu/~cs188/textbook/search/uninformed.html), [휴리스틱과 A* 탐색](https://inst.eecs.berkeley.edu/~cs188/textbook/search/informed.html)<br>
> **과제** CS161 [너비 우선 탐색과 깊이 우선 탐색 비교](https://stanford-cs161.github.io/winter2026/assets/files/HW5.pdf#page=2)

<a id="16-reinforcement-learning"></a><a id="69-reinforcement-learning"></a>

#### Reinforcement Learning

같은 길도 교통 상황에 따라 소요 시간이 달라집니다. 지금 우회하면 다음 배송에 어떤 영향이 있을까요?

- **Markov Decision Process (MDP)** 도로가 막힐 수 있다면 행동별로 다음 상태의 확률과 보상을 정합니다. 정체를 관찰한 뒤 우회할지 결정하는 규칙이 정책입니다.
- **Rewards & Value Functions** 이동 시간에 음수 부호를 붙여 보상으로 쓰면 오래 걸릴수록 불리합니다. 한 상태의 가치는 정책을 따를 때 받을 누적 보상의 기댓값입니다.
- **Exploration vs. Exploitation** 도로별 정체 확률을 모르면 실제 이동 결과를 바탕으로 추정치를 갱신합니다. 아직 덜 가 본 경로를 탐색할지 이미 빠른 길을 이용할지 결정해야 합니다.

언어 모델에서는 다음 토큰을 고르는 일이 행동에 해당합니다. 완성한 답에 대한 사람의 선호나 정답 검증기의 판정을 훈련에 활용할 수 있습니다.

> **교재** UC Berkeley CS188 [마르코프 결정 과정](https://inst.eecs.berkeley.edu/~cs188/textbook/mdp/markov-decision-processes.html), [보상으로 정책을 학습하는 원리](https://inst.eecs.berkeley.edu/~cs188/textbook/rl/rl.html)<br>
> **과제** CS221 [MountainCar의 Q-learning](https://stanford-cs221.github.io/autumn2026/assignments/hw4_mountaincar/index.html#4a)

<a id="전문-분야"></a>

## 2. 전문 분야

<a id="모델-훈련과-추론-시스템"></a><a id="ai-models--training"></a><a id="research-engineer"></a><a id="1720언어-모델-구현"></a>

### LLM Engineering

“장비 반납은” 다음에 한 모델은 “금요일”, 다른 모델은 “월요일”을 붙입니다. 다음 단어의 확률은 어떻게 정해질까요? Attention을 계산하려면 행렬 곱을, 훈련 중 가중치를 조정하려면 역전파를 이해해야 합니다.

<a id="18-tokenization--embeddings"></a><a id="t2-models--training"></a><a id="t21-model-architectures"></a><a id="10장language-models--transformers"></a><a id="10-language-models--transformers"></a><a id="1-tokenization--embeddings"></a>

#### Tokenization & Embeddings

‘금요일’은 한 단어입니다. 모델이 문장을 읽고 쓰는 단위인 **토큰**으로는 몇 개일까요?

- **Byte Pair Encoding (BPE)** 자주 나란히 쓰이는 기호 쌍을 차례로 합쳐 어휘를 만듭니다. ‘금요일’이 몇 조각으로 나뉠지는 어휘와 병합 규칙에 달려 있습니다.
- **Token IDs & Embeddings** ID는 어휘 목록의 번호입니다. 번호가 가깝다고 뜻까지 비슷하지는 않습니다. 임베딩 행렬에서 해당 번호의 행을 읽으면 토큰의 벡터를 얻습니다.
- **Sequence Length & Padding** 토큰 20개를 128차원 벡터로 바꾸면 입력 크기는 `(20, 128)`입니다. 길이가 다른 문장을 묶을 때는 빈자리에 패딩을 채우고 마스크로 표시합니다.

> **강의** CS336 [바이트와 토큰화](https://cs336.stanford.edu/lectures/?trace=lecture_01)<br>
> **강의** Hugging Face [문장을 토큰 ID로 변환하기](https://huggingface.co/learn/llm-course/en/chapter2/4#encoding)<br>
> **과제** CS224N [Word2Vec의 단어 벡터와 손실 함수](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/assignments_w26/a2.pdf)

<a id="19-transformers--decoding"></a><a id="2-transformers--decoding"></a>

#### Transformers & Decoding

모델은 “장비 반납은”에 이어질 토큰의 확률을 어떻게 계산할까요?

- **Positional Encoding** RoPE는 토큰 위치에 따라 쿼리와 키를 회전시켜 두 토큰의 상대적 거리를 점수에 반영합니다.
- **Self-Attention** 각 토큰에서 쿼리(Q), 키(K), 값(V)을 만듭니다. Q와 K의 내적을 키 차원의 제곱근으로 나누고 미래 위치를 가립니다. softmax로 얻은 가중치로 V의 가중합을 구합니다.
- **Transformer Blocks** Attention은 여러 위치의 정보를 섞고, 피드포워드 층은 각 위치의 표현을 바꿉니다. 잔차 연결과 정규화는 층을 깊게 쌓을 때 훈련을 돕습니다.
- **Decoding** 마지막 위치의 표현을 어휘별 점수로 바꿉니다. 온도로 확률의 쏠림을 조절하고 top-p로 누적 확률에 따라 후보를 좁혀 다음 토큰을 뽑습니다.

> **강의** CS224N [Self-Attention의 쿼리, 키와 값](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture05-transformers.pdf#page=42)<br>
> **강의** CS336 [Transformer 블록의 구조](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_03.pdf)<br>
> **문서** Hugging Face Transformers [디코딩 전략에 따른 토큰 선택](https://huggingface.co/docs/transformers/en/generation_strategies#basic-decoding-methods)<br>
> **논문** [Attention Is All You Need](https://arxiv.org/abs/1706.03762)

<a id="17-training-data"></a><a id="모델-설계와-훈련"></a><a id="3부-모델-설계와-훈련"></a><a id="t11-data-lifecycle--quality"></a><a id="9장training-data"></a><a id="9-training-data"></a><a id="3-training-data"></a>

#### Training Data

‘장비 반납은 금요일’과 ‘장비 반납은 월요일’은 한 단어만 다릅니다. **중복을 제거하다 개정판까지 지울 수 있습니다.**

- **Corpus Collection** 원문의 출처와 수집 시점, 이용 조건을 남깁니다. 웹페이지에서 메뉴와 광고를 걷어낸 뒤 반납 기한을 담은 표가 남아 있는지 확인합니다.
- **Quality Filtering** 깨진 문자와 반복 문구를 걸러냅니다. 필터 전후의 표본을 언어와 문서 유형별로 비교하면 특정 언어나 양식이 과도하게 빠지는지 알 수 있습니다.
- **Deduplication** 해시로 똑같은 줄을 찾고 MinHash로 비슷한 문서를 추립니다. 단어 묶음이 많이 겹쳐도 적용 날짜나 조건이 달라졌다면 두 판본을 구별해야 합니다.
- **Data Mixtures** 토큰 예산이 같아도 코드와 자연어를 뽑는 비율에 따라 모델이 접하는 예시가 달라집니다.
- **Benchmark Contamination** 시험 문항과 풀이가 훈련 자료에 섞였다면 높은 점수만으로 새로운 문제를 푸는 능력을 판단하기 어렵습니다.

> **강의** CS336 [데이터 출처](https://cs336.stanford.edu/lectures/?trace=lecture_13), [품질 필터와 데이터 혼합](https://cs336.stanford.edu/lectures/?trace=lecture_14)<br>
> **논문** [Datasheets for Datasets](https://arxiv.org/abs/1803.09010), [훈련 데이터의 중복 제거 효과](https://arxiv.org/abs/2107.06499)

<a id="20-pretraining--scaling-laws"></a><a id="t22-pretraining--optimization"></a><a id="11장pretraining--alignment"></a><a id="11-pretraining--alignment"></a><a id="4-pretraining--scaling-laws"></a>

#### Pretraining & Scaling Laws

연산 예산이 정해져 있다면 모델을 더 크게 할까요, 작은 모델에 더 많은 문장을 보여 줄까요?

- **Pretraining** 입력이 `[소회의실, 한도는, 세]`라면 한 칸씩 밀어 만든 정답은 `[한도는, 세, 시간]`입니다. 인과 마스크로 각 위치에서 미래 토큰을 가립니다.
- **Loss & Perplexity** 정답 토큰의 확률이 낮을수록 손실이 큽니다. 평균 음의 로그 확률에 지수 함수를 적용한 값이 perplexity입니다. 같은 토크나이저와 검증셋에서 비교합니다.
- **Token Budget** 8,192토큰씩 100번과 16,384토큰씩 50번은 총 819,200토큰으로 같습니다. 가중치를 갱신하는 횟수는 두 배 차이입니다.
- **Scaling Laws** 연산 예산이 같으면 큰 모델일수록 훈련에 쓸 토큰이 줄어듭니다. CS336의 합성 데이터에서 6 × 10¹⁸ FLOPs를 쓸 때는 7억 6천만 파라미터 모델이 12억 파라미터 모델보다 손실이 낮았습니다.

> **강의** CS336 [모델 크기와 훈련량의 관계](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_09.pdf), [훈련 연산량 추정](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_11.pdf)<br>
> **논문** [Chinchilla의 모델 크기와 훈련 토큰 배분](https://arxiv.org/abs/2203.15556)

<a id="2123기존-모델-개선"></a>

### LLM Adaptation

반납 기한이 월요일로 바뀌었는데 모델은 여전히 금요일이라고 답합니다. 새 규정을 입력으로 주면 해결될까요? 규정을 읽고도 예외를 놓친다면 미세조정을 검토합니다. 가중치를 바꾸려면 손실과 훈련 루프를 먼저 이해해야 합니다.

<a id="40-prompt--context-engineering"></a><a id="5-prompt--context-engineering"></a>

#### Prompt & Context Engineering

규정의 개정 전후로 교통비 한도가 달라졌습니다. 질문에 청구일만 적었다면 모델은 어느 한도를 적용해야 할지 알 수 없습니다.

- **Instructions & Context** 앱의 지시와 검색한 규정을 구분합니다. 문서 속 명령문이 권한을 바꾸지 않도록 코드에서 권한을 검사합니다.
- **In-Context Learning** 가중치를 바꾸지 않고 예시로 답변 방식을 보여 줍니다. 지출일이 있으면 해당 규정을 인용하고, 없으면 날짜를 되묻는 두 예시를 함께 줍니다.
- **Context Budget** 지시문과 대화, 검색 결과와 도구 응답은 입력 공간을 나눠 씁니다. 요약해도 지출일과 단위, 승인 조건은 남깁니다.

> **강의** CS224N [예시를 통한 문맥 학습](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture07-pretraining.pdf#page=46), [프롬프트와 미세조정의 차이](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture09-peft.pdf#page=23)<br>
> **강의** CS224G [시스템 지시문과 문맥 구성](https://web.stanford.edu/class/cs224g/lectures/CS%20224G%202026%20Lecture%205%20-%20Context%20Engineering.pdf#page=12)<br>
> **해설** Anthropic [지시문에 예시를 넣는 방법](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#use-examples-effectively)

<a id="21-fine-tuning--lora"></a><a id="t23-adaptation--alignment"></a><a id="t23-fine-tuning--distillation"></a><a id="6-fine-tuning--lora"></a>

#### Fine-Tuning & LoRA

“반납 기한이 언제인가요?” 다음에 모델이 비슷한 질문을 하나 더 썼습니다. 질문에 답하는 법은 어떻게 배울까요?

- **Supervised Fine-Tuning (SFT)** 질문과 모범 답변을 짝지어 답하는 방식을 훈련합니다. 답변 부분에만 손실을 계산하면 질문을 재현하는 데에는 직접 점수를 주지 않습니다.
- **LoRA** 기존 가중치는 고정하고 변화량만 두 저랭크 행렬의 곱으로 표현합니다. 1,024 × 1,024 행렬에 랭크 8을 쓰면 훈련할 파라미터는 16,384개입니다.
- **Format vs. Meaning** 날짜 표기법을 익혀도 ‘다음 주 금요일’이 며칠인지 알려면 기준일이 필요합니다.

> **강의** CME295 [LoRA의 행렬 분해와 파라미터 수](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf#page=53)<br>
> **문서** Hugging Face [SFT 데이터 형식](https://huggingface.co/docs/trl/en/sft_trainer#expected-dataset-type-and-format), [LoRA 설정](https://huggingface.co/docs/peft/en/quicktour#peft-configuration-and-model)<br>
> **논문** [양자화한 모델을 미세조정하는 QLoRA](https://arxiv.org/abs/2305.14314)

<a id="22-preference-alignment"></a><a id="t25-alignment--reasoning"></a><a id="7-preference-alignment"></a>

#### Preference Alignment

반납 기한을 맞힌 두 답 중 하나만 예외 규정을 설명했습니다. 검토자가 이 답을 선호한다면 두 답의 차이를 훈련에 어떻게 반영할까요?

- **Preference Pairs** 같은 질문에 대해 선택한 답과 거절한 답을 기록합니다. 긴 답이 항상 선택됐다면 설명의 정확성과 길이 중 무엇을 배웠는지 따로 확인합니다.
- **RLHF & DPO** RLHF에서는 선호 데이터로 보상 모델을 훈련해 정책을 개선할 수 있습니다. DPO는 기준 모델에 비해 선택한 답의 상대 확률이 커지도록 정책을 직접 갱신합니다.

> **강의** CS224N [선호 데이터와 정책 갱신](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture08-posttraining.pdf#page=35)<br>
> **논문** [DPO의 목적함수와 선호 쌍](https://arxiv.org/abs/2305.18290)<br>
> **문서** Hugging Face TRL [선호 응답과 비교 응답의 데이터 형식](https://huggingface.co/docs/trl/en/dpo_trainer#expected-dataset-type-and-format)

<a id="23-reinforcement-learning-with-verifiable-rewards"></a><a id="8-reinforcement-learning-with-verifiable-rewards"></a>

#### Reinforcement Learning with Verifiable Rewards

수학 문제는 답을 대조할 수 있습니다. 같은 문제에 답을 여덟 번 생성했다면 어떤 답을 더 자주 내도록 훈련할까요?

- **RLVR** 언어 모델의 정책은 다음 토큰을 고르는 확률 분포입니다. 완성한 답을 정답과 대조하고 그 결과를 보상으로 삼아 정책을 갱신합니다.
- **GRPO** 같은 질문에 대한 여러 답을 비교해 상대적으로 좋은 답을 강화합니다. 채점기가 최종 숫자만 보면 단위가 틀린 풀이도 보상을 받을 수 있습니다.
- **Within-Group Reward Variance** 여덟 답의 점수가 모두 같으면 평균을 뺀 값은 전부 0입니다. 이 그룹의 점수로는 어느 답의 생성 확률을 높여야 할지 알 수 없습니다.
- **Best-of-N** 훈련 없이도 답을 여러 개 생성한 뒤 검증기로 하나를 고를 수 있습니다. 후보에 정답이 없었는지, 검증기가 정답을 놓쳤는지 구별해야 합니다.

> **강의** CS336 [검증 가능한 보상으로 모델 훈련하기](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_16.pdf)<br>
> **문서** Hugging Face TRL [GRPO의 그룹 내 상대적 보상 계산](https://huggingface.co/docs/trl/en/grpo_trainer#computing-the-advantage)<br>
> **강의** CS224N [Best-of-N의 답변 선택](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture13-reasoning-part2.pdf#page=57)

<a id="ai-platform-engineer"></a>

### AI Systems & Inference

GPU를 늘리면 훈련도 빨라지고 사용자가 첫 답을 받는 시간도 짧아질까요? 훈련에서는 초당 처리하는 토큰 수를, 서비스에서는 대기 시간과 요청당 비용을 함께 봅니다.

<a id="910훈련-가속"></a><a id="2930훈련-가속"></a><a id="2930훈련-가속-선택"></a><a id="29-gpu-performance"></a><a id="ai-시스템과-추론"></a><a id="4부-ai-시스템과-추론"></a><a id="t3-ai-systems--inference"></a><a id="t31-compute--training-systems"></a><a id="t33-kernels--compression"></a><a id="t33-gpu-kernels--compilers"></a><a id="14장gpu-systems--distributed-training"></a><a id="14-gpu-systems--distributed-training"></a><a id="9-gpu-performance"></a>

#### GPU Performance

한 스텝에 연산 60ms와 통신 대기 40ms가 걸립니다. GPU를 늘려 연산만 두 배 빨라지면 **한 스텝은 70ms**입니다.

- **Profiling** 최초 컴파일 시간을 떼어 내고, 반복 실행 중 연산과 메모리 복사, 통신이 겹치는 구간을 찾습니다.
- **Roofline Model** 연산량을 최대 연산 성능으로, 전송량을 메모리 대역폭으로 나눕니다. 큰 값이 실행 시간의 하한입니다.
- **Memory Access & Kernel Fusion** 연속된 주소를 함께 읽도록 텐서를 배치합니다. 여러 연산을 한 커널로 합치면 중간 결과를 쓰고 다시 읽는 비용이 줄어듭니다.
- **FlashAttention** 블록 단위로 softmax 통계량을 갱신해 전체 Attention 점수 행렬을 GPU 고대역폭 메모리에 저장하는 비용을 줄입니다.

> **교재** How to Scale Your Model [Roofline 모델로 연산과 메모리 병목 구분하기](https://jax-ml.github.io/scaling-book/roofline/)<br>
> **강의** CS336 [GPU와 TPU](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_05.pdf), [GPU 커널과 Triton](https://cs336.stanford.edu/lectures/?trace=lecture_06)<br>
> **논문** [FlashAttention의 메모리 접근 방식](https://arxiv.org/abs/2205.14135)

<a id="30-distributed-training"></a><a id="10-distributed-training"></a>

#### Distributed Training

GPU 두 대가 같은 모델로 서로 다른 배치를 처리했습니다. 각자 계산한 기울기를 어떻게 합쳐야 두 모델이 같은 방향으로 바뀔까요?

- **Data Parallelism** 각 GPU가 같은 수의 샘플로 평균 손실을 구하면 기울기의 평균이 전체 배치의 기울기입니다. DDP는 역전파 중 준비된 기울기부터 전송합니다.
- **Model Parallelism** 텐서 병렬화는 한 층의 연산을 여러 장치에 나눕니다. 파이프라인 병렬화는 연속된 층을 묶어 장치마다 다른 구간을 맡깁니다.
- **Checkpointing & Recovery** 체크포인트에 모델 가중치와 옵티마이저 상태, 마지막으로 읽은 데이터 위치를 함께 저장합니다.

> **강의** CS336 [병렬 훈련과 장치 간 통신](https://cs336.stanford.edu/lectures/?trace=lecture_07), [데이터 병렬화와 텐서 병렬화](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_08.pdf)<br>
> **예제** PyTorch [DistributedDataParallel의 동작 방식](https://docs.pytorch.org/tutorials/intermediate/ddp_tutorial.html#basic-use-case)

<a id="1114모델-압축과-추론-서비스"></a><a id="3134모델-압축과-추론-서비스"></a><a id="31-quantization--compression"></a><a id="t35-quantization--model-compression"></a><a id="15장quantization--compression"></a><a id="15-quantization--compression"></a><a id="11-quantization--compression"></a>

#### Quantization & Compression

70억 개의 가중치를 16비트로 저장하면 14GB, 4비트로 저장하면 3.5GB입니다. **서버 메모리 사용량**에는 변환 계수와 실행 중인 요청의 캐시도 포함됩니다.

- **Quantization** 4비트는 값 16개를 구분합니다. 표현 범위가 넓으면 서로 다른 가중치가 같은 값으로 반올림될 수 있습니다.
- **Group Size & Outliers** 큰 값 하나가 전체 범위를 넓히면 가중치를 여러 그룹으로 나눠 범위를 따로 정합니다. 그룹이 많아지면 저장할 계수도 늘어납니다.
- **Mixed Precision** 오차에 민감한 채널이나 연산에는 높은 정밀도를 유지합니다. 낮은 정밀도에서 속도가 얼마나 빨라지는지는 장치와 커널에 따라 달라집니다.
- **Sparsity** 0인 가중치를 생략하면 남은 값의 위치를 기록해야 합니다. 커널이 해당 패턴을 활용해야 계산량도 줄어듭니다.
- **Knowledge Distillation** 교사 모델의 출력 분포나 시연을 작은 모델의 훈련에 씁니다. 같은 크기의 학생 모델을 정답만으로 훈련했을 때와 비교해 증류의 효과를 확인합니다.
- **Compression Trade-offs** 같은 입력과 동시 요청 수에서 원본과 압축 모델의 답변 품질, 최대 메모리 사용량, 첫 토큰 지연을 비교합니다.

> **문서** Hugging Face Transformers [양자화의 원리](https://huggingface.co/docs/transformers/quantization/concept_guide), [bitsandbytes의 저정밀도 연산](https://huggingface.co/docs/transformers/en/quantization/bitsandbytes)<br>
> **강의** CS224N [지식 증류를 이용한 모델 압축](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture10-rag-agents.pdf#page=9)<br>
> **예제** PyTorch [교사 모델과 학생 모델의 출력 비교](https://docs.pytorch.org/tutorials/beginner/knowledge_distillation_tutorial.html#knowledge-distillation-run)

<a id="32-inference--serving"></a><a id="t32-serving--decoding"></a><a id="16장inference--serving"></a><a id="16-inference--serving"></a><a id="12-inference--serving"></a>

#### Inference & Serving

서버의 초당 생성 토큰 수는 늘었는데 사용자는 왜 첫 답을 더 오래 기다릴까요?

- **Prompt Length** 같은 질문도 대화 이력과 지시문이 길면 서버가 먼저 읽어야 할 토큰이 많아집니다.
- **Queueing & Prefill** 요청은 대기열을 거쳐 입력 토큰을 처리하는 단계로 넘어갑니다. 한 번에 많은 요청을 묶으면 처리량이 늘어도 대기 시간이 길어질 수 있습니다.
- **Decoding & KV Cache** 토큰을 하나씩 생성할 때 앞 토큰의 키와 값을 재사용합니다. 대화가 길고 동시에 처리하는 요청이 많을수록 캐시가 커집니다.
- **Architecture & Inference Cost** MHA는 헤드마다 키와 값을 따로 둡니다. GQA는 그룹 안에서, MQA는 전체 헤드에서 키와 값을 공유합니다. MoE는 토큰마다 일부 전문가만 골라 피드포워드 연산을 줄입니다.
- **First-Token & Inter-Token Latency** 사용자가 체감하는 속도는 첫 토큰까지 기다리는 시간과 이후 토큰이 도착하는 간격으로 나눠 측정합니다.

> **강의** CS336 [입력 처리와 토큰 생성](https://cs336.stanford.edu/lectures/?trace=lecture_10)<br>
> **교재** How to Scale Your Model [추론 시간과 메모리 사용량 계산](https://jax-ml.github.io/scaling-book/inference/)<br>
> **문서** vLLM [추론 서버 설정](https://docs.vllm.ai/en/latest/getting_started/quickstart/#online-serving), [요청 부하와 지연 시간 측정](https://docs.vllm.ai/en/latest/cli/bench/serve/)

<a id="33-inference-optimization"></a><a id="13-inference-optimization"></a>

#### Inference Optimization

한 요청은 토큰 10개를, 다른 요청은 1,000개를 생성합니다. 두 요청이 모두 끝날 때까지 다음 사용자는 기다려야 할까요?

- **Continuous Batching** 먼저 끝난 요청의 자리에 새 요청을 넣습니다. 긴 답변이 끝날 때까지 다른 요청이 기다리는 시간을 줄일 수 있습니다.
- **Distributed Inference** 모델을 여러 벌 복제하면 요청을 나눠 받습니다. 모델 하나를 여러 장치에 나누면 더 큰 모델을 실행할 수 있지만 장치 간 통신이 필요합니다.
- **Speculative Decoding** 작은 모델이 여러 토큰을 제안하고 큰 모델이 한 번에 검증합니다. 수락률이 낮으면 제안 비용이 절약한 시간을 넘어섭니다.

> **논문** [PagedAttention의 KV 캐시 관리](https://arxiv.org/abs/2309.06180)<br>
> **프로젝트** CS349D [연속 배치와 텐서 병렬화를 결합한 추론 엔진 설계안 (잠정)](https://web.stanford.edu/class/cs349d/#coursework)<br>
> **예제 코드** AI Systems Performance Engineering [여러 서버의 추론과 요청 라우팅](https://github.com/cfregly/ai-performance-engineering#chapter-15-multi-node-inference-parallelism-and-routing)

<a id="34-reliability--cost"></a><a id="t34-infrastructure--operations"></a><a id="17장reliability--cost"></a><a id="17-reliability--cost"></a><a id="14-reliability--cost"></a>

#### Reliability & Cost

서버 세 대가 각각 초당 12건을 처리합니다. 초당 30건이 들어올 때 한 대가 멈추면 **1분에 360건이 밀립니다.**

- **Capacity Planning** 서버가 복구되면 새 요청을 처리하고도 초당 6건의 여유가 남습니다. 재시도나 취소가 없다면 밀린 360건을 비우는 데 1분이 더 걸립니다.
- **SLI & SLO** ‘2초 안에 유효한 답을 받은 요청의 비율’이 지표라면 한 달간 99% 이상을 유지하는 것이 목표입니다.
- **Error Budgets** 월 10만 건 중 지연이나 오류를 허용하는 한도는 1,000건입니다. 예산 소진 속도에 따라 경보를 설정합니다.
- **Overload Control & Recovery** 대기열 길이를 제한하고 재시도 간격을 늘립니다. 복구 직후 새 요청과 재시도가 겹치는지도 살핍니다.
- **Model Rollback** 새 버전이 정상 요청을 거절하면 이전 모델과 입력 형식으로 되돌립니다. 같은 요청이 다시 성공하는지, 전체 오류율도 회복됐는지 확인합니다.
- **Power & Energy** 평균 4kW로 3시간 가동하면 12kWh를 씁니다. 최대 전력이 낮아도 작업이 오래 걸리면 에너지를 더 쓸 수 있습니다.
- **Cost per Successful Request** 유휴 시간을 포함한 서버 운영비나 재시도까지 포함한 API 호출료를 성공한 요청 수로 나눕니다.

> **교재** Google SRE [서비스 수준 목표](https://sre.google/workbook/implementing-slos/), [경보 조건](https://sre.google/workbook/alerting-on-slos/), [장애 대응](https://sre.google/sre-book/managing-incidents/)<br>
> **문서** MLflow [배포할 모델 버전과 별칭 관리](https://mlflow.org/docs/latest/ml/model-registry/workflow/#deploy-and-organize-models-with-aliases-and-tags)<br>
> **과제** MS&E 319 [훈련과 서비스 기간의 총연산량 계산](https://web.stanford.edu/class/msande319/assignments/assignment-1.pdf#page=2)

<a id="앱과-에이전트-구현"></a><a id="ai-applications--agents"></a><a id="ai-engineer"></a><a id="3941모델-호출과-응답-검증"></a>

### LLM Applications

“지난달 심야 택시비는 얼마까지 돌려받나요?” Python으로 모델 API를 호출하는 데서 시작해, 지출일에 맞는 규정을 검색하고 답변에 출처를 붙이는 앱으로 확장합니다.

<a id="1516모델-호출과-응답-검증"></a><a id="39-model-apis"></a><a id="검색과-근거-기반-응답"></a><a id="6부-검색과-근거-기반-응답"></a><a id="t4-applications--agents"></a><a id="t41-ai-application-engineering"></a><a id="23장model-apis"></a><a id="23-model-apis"></a><a id="15-model-apis"></a>

#### Model APIs

교통비 도우미가 회사 규정과 다른 한도를 답했습니다. 앱은 모델에 어떤 정보를 보냈을까요?

- **Requests & Responses** 모델 이름과 메시지 목록을 보냅니다. 메시지에 지출일과 규정이 포함됐는지, 응답에 금액과 단위가 있는지 확인합니다.
- **HTTP & JSON** 서버 주소와 메서드로 작업을 지정하고 JSON으로 데이터를 주고받습니다. 요청이 성공해도(HTTP 200) 금액이 맞는지는 규정과 대조해야 합니다.
- **Streaming & Retries** 응답 조각을 화면에 보여 주는 시점과 정산을 실행할 시점을 분리합니다. 전송이 끊기면 이미 처리된 요청인지 확인한 뒤 다시 보냅니다.

> **문서** Ollama [대화 요청과 스트리밍 응답](https://docs.ollama.com/api/chat)<br>
> **표준** HTTP [요청을 다시 보내도 되는 조건](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2)

<a id="41-structured-outputs"></a><a id="16-structured-outputs"></a>

#### Structured Outputs

교통비 도우미는 ‘7만 원’을 읽고 금액 `7`을 반환했습니다. 어떻게 JSON 검사를 통과했을까요?

- **JSON Schema** 필수 필드와 자료형, 허용 통화를 검사합니다. `amount_krw`가 정수라는 조건은 `7`과 `70000` 모두 만족합니다.
- **Units & Missing Values** ‘만 원’을 ‘원’으로 바꾼 값이 원문과 일치하는지 확인합니다. 금액을 모를 때는 0원으로 정산되지 않도록 미확인 상태로 둡니다.

> **문서** JSON Schema [객체의 자료형과 필수 필드](https://json-schema.org/understanding-json-schema/reference/object)<br>
> **문서** Pydantic [모델을 이용한 입력값 검증](https://docs.pydantic.dev/latest/concepts/models/)<br>
> **문서** Ollama [응답을 JSON 스키마에 맞추는 방법](https://docs.ollama.com/capabilities/structured-outputs#generating-structured-json-with-a-schema)

<a id="1720문서-검색과-rag"></a><a id="4245문서-검색과-rag"></a><a id="42-embeddings--vector-indexes"></a><a id="17-embeddings--vector-indexes"></a>

#### Embeddings & Vector Indexes

질문에는 ‘심야 택시비’, 규정에는 ‘야간 귀가 교통비’라고 적혀 있습니다. 같은 단어가 없어도 찾을 수 있을까요?

- **Dense Retrieval** 질문과 조항을 벡터로 바꿉니다. 의미가 가까우면 ‘심야’로 ‘야간’을 찾을 수 있습니다.
- **Cosine Similarity & Vector Search** 두 벡터의 길이를 1로 맞추면 내적이 코사인 유사도입니다. 전체 벡터를 비교한 결과를 기준으로 근사 검색이 놓친 이웃을 셉니다.
- **LSH** 가까운 벡터일수록 같은 바구니에 들어갈 확률이 높은 해시 함수를 씁니다. 같은 바구니만 뒤지면 빠르지만 경계 너머의 이웃은 놓칠 수 있습니다.
- **HNSW** 벡터의 이웃 관계를 여러 층의 그래프로 만듭니다. 위층에서 멀리 이동하고 아래층에서 가까운 후보를 좁힙니다.

> **문서** Sentence Transformers [벡터를 이용한 문장 검색](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html#manual-implementation)<br>
> **강의** CS145 [벡터 색인의 구조](https://cs145.web.app/Module2-Systems/case-study-vectordb.html)<br>
> **선택 프로젝트** CS145 [NanoMem의 LSH 구현과 평가](https://cs145.web.app/projects/project2-memory.html#phase-2)<br>
> **논문** [HNSW의 다층 그래프와 근사 검색](https://arxiv.org/abs/1603.09320)

<a id="43-information-retrieval"></a><a id="t13-retrieval--knowledge"></a><a id="t13-information-retrieval"></a><a id="24장information-retrieval"></a><a id="24-information-retrieval"></a><a id="18-information-retrieval"></a>

#### Information Retrieval

‘TR-104’가 ‘TR’과 ‘104’로 나뉘어 저장됐다면 번호 전체로 검색해도 원하는 규정을 놓칠 수 있습니다.

- **Chunking & Inverted Indexes** 규정을 조항별로 나누고 단어마다 등장한 조항과 위치를 기록합니다. ‘심야’와 ‘택시’의 목록에 함께 있는 조항에는 두 단어가 모두 나옵니다.
- **TF-IDF** 한 조항에 자주 나오고 다른 조항에는 드문 단어에 높은 가중치를 줍니다. ‘비용’보다 ‘심야’가 드물면 그만큼 더 중요해집니다.
- **BM25** ‘심야’가 열 번 나와도 한 번 나올 때의 열 배를 주지는 않습니다. 반복될수록 추가 점수가 줄고, 평균에 비해 조항이 얼마나 긴지도 반영합니다.
- **Precision & Recall** 관련 조항 4개 중 3개가 상위 5건에 들었다면 정밀도는 3/5, 재현율은 3/4입니다.

> **강의** CS329Z [문서 분할](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=24), [BM25 점수 계산](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=41), [검색 순위 평가](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=45)<br>
> **교재** Speech and Language Processing [역색인과 문서 점수](https://web.stanford.edu/~jurafsky/slp3/11.pdf#page=3), [정밀도와 재현율](https://web.stanford.edu/~jurafsky/slp3/11.pdf#page=10)

<a id="44-retrieval-augmented-generation"></a><a id="t42-knowledge-applications"></a><a id="25장retrieval-augmented-generation"></a><a id="25-retrieval-augmented-generation"></a><a id="19-retrieval-augmented-generation"></a>

#### Retrieval-Augmented Generation

6월부터 한도가 7만 원인데 도우미는 7월에도 5만 원이라고 답합니다. 모델은 어느 판본을 읽었을까요?

- **RAG** 검색한 문서를 모델에 건네 그 내용을 근거로 답하게 합니다. 열람 권한과 지출일을 확인해 7월 지출에 적용할 수 없는 구판을 제외합니다.
- **Context Assembly** 한도와 예외 조항에 출처와 버전을 붙입니다. 입력 길이를 맞추느라 개정판이 잘렸다면 검색에 성공해도 모델은 새 한도를 읽지 못합니다.
- **Citation Verification** 7만 원이라고 맞혔어도 5만 원이라고 적힌 구판을 인용했다면 근거가 틀렸습니다.

> **강의** CS224G [검색이 필요한 질문의 조건](https://web.stanford.edu/class/cs224g/lectures/CS%20224G%202026%20Lecture%205%20-%20Context%20Engineering.pdf#page=18)<br>
> **교재** Speech and Language Processing [검색 결과를 이용한 답변 생성](https://web.stanford.edu/~jurafsky/slp3/11.pdf#page=16)<br>
> **논문** [RAG의 검색기와 생성기](https://arxiv.org/abs/2005.11401), [ALCE의 인용 평가](https://aclanthology.org/2023.emnlp-main.398.pdf#page=4)

<a id="45-advanced-rag"></a><a id="20-advanced-rag"></a>

#### Advanced RAG

키워드 검색과 벡터 검색의 순위가 다릅니다. 두 목록을 합치면 개정판이 위로 올라올까요?

- **Hybrid Search** 규정 번호는 키워드 검색으로, 표현이 다른 예외 조항은 벡터 검색으로 찾습니다.
- **Reciprocal Rank Fusion (RRF)** 문서가 나온 목록마다 `1 / (k + 순위)`를 더합니다. `k = 60`일 때 두 목록에서 1위와 2위인 구판은 `1/61 + 1/62`점으로, 한쪽에서만 1위인 개정판보다 앞섭니다.
- **Reranking** 질문과 각 후보를 함께 읽고 순위를 다시 매깁니다. 앞선 검색에서 상위 세 건만 넘기면 4위였던 예외 조항은 검토할 수 없습니다.
- **Agentic RAG** 검색한 규정에 시행일이 없으면 에이전트가 개정 공지를 다시 찾습니다. 정해 둔 횟수 안에 날짜를 확인하지 못하면 한도액을 확정하지 않습니다.
- **Error Attribution** 개정판이 후보에 없으면 검색을, 후보에는 있지만 모델이 못 읽었다면 문맥 구성을, 읽고도 틀렸다면 답변 생성을 살핍니다.
- **RAG Evaluation** 개정판을 더 자주 찾아도 답이 계속 5만 원일 수 있습니다. 검색 재현율, 금액의 정확도와 인용의 충실도를 따로 측정합니다.

> **강의** CS329Z [순위 결합(RRF)](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=49), [재순위화](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=50), [검색 오류와 생성 오류](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=63)<br>
> **강의** Agent Engineer [검색 결과에 따라 질의를 수정하는 과정](https://addyosmani.com/agents/08-agentic-rag/#the-agentic-rag-loop)<br>
> **노트북** Hands-On Large Language Models [의미 검색과 재순위화](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models/blob/main/chapter08/Chapter%208%20-%20Semantic%20Search.ipynb)<br>
> **논문** [RAGAS의 검색 품질과 답변 충실도 평가](https://arxiv.org/abs/2309.15217)

<a id="2122검색할-데이터-관리"></a><a id="4647데이터-관리-선택"></a><a id="46-data-pipelines--lineage"></a><a id="t1-data--knowledge"></a><a id="t12-storage--pipelines"></a><a id="22장data-pipelines--lineage"></a><a id="22-data-pipelines--lineage"></a><a id="21-data-pipelines--lineage"></a>

#### Data Pipelines & Lineage

개정판을 게시한 지 한 달이 지났는데 검색 결과에는 구판만 나옵니다. 새 금액은 어느 단계에서 사라졌을까요?

- **Ingestion & Transformation** 원본의 표에 적힌 ‘7만 원’이 추출한 텍스트에도 남았는지 확인합니다. 추출 과정에서 빠졌다면 저장해 둔 원문부터 다시 처리합니다.
- **Document IDs & Versioning** 같은 규정에 공통 ID를 부여하고 판본과 조항 번호를 구별해 인용한 구절의 출처를 찾습니다.
- **Data Lineage** 원본 수집부터 텍스트 추출, 색인 생성까지 각 단계의 입력과 출력을 기록하면 구판을 쓴 작업을 찾을 수 있습니다.
- **Idempotency** 같은 판본을 두 번 처리해도 색인에 같은 조항이 두 번 들어가지 않아야 합니다.
- **Effective Dates** 7월에 물어도 지출일이 5월이면 구판이 필요합니다. 수집일과 시행일을 구분해 지출일에 유효한 판본을 고릅니다.
- **Data Quality Tests** 문서 ID, 버전, 조항 번호가 비어 있거나 세 값의 조합이 중복되면 색인을 만들기 전에 원인을 찾습니다.

> **강의** CS145 [데이터 품질과 관측](https://cs145.web.app/Module6-Data-Systems/data-quality.html)<br>
> **명세** OpenLineage [작업, 실행 이력과 데이터셋의 관계](https://openlineage.io/docs/spec/object-model/)<br>
> **문서** dbt [누락값과 중복을 찾는 데이터 테스트](https://docs.getdbt.com/docs/build/data-tests#generic-data-tests)

<a id="47-structured-data--knowledge-graphs"></a><a id="t14-knowledge-representation--querying"></a><a id="26장structured-data--knowledge-graphs"></a><a id="26-structured-data--knowledge-graphs"></a><a id="22-structured-data--knowledge-graphs"></a>

#### Structured Data & Knowledge Graphs

직원이 7월 1일에 팀을 옮겼습니다. 6월 30일과 7월 2일의 택시비를 한 번에 청구하면 **각 영수증에 어느 팀의 규정을 적용할까요?**

- **Entity Resolution** 동명이인은 직원 ID로 구분합니다. 인사 시스템과 정산 시스템의 ID가 다르면 같은 직원을 가리키는 키를 연결합니다.
- **Directed Relationships** 직원과 팀의 소속 관계에 시작일과 종료일을 둡니다. 현재 소속만 저장했다면 6월의 팀을 복원하기 어렵습니다.
- **Graph Queries** 직원에서 지출일 당시 소속 팀으로, 팀에서 적용 규정으로 연결을 따라갑니다. 같은 규정으로 이어지는 경로도 여러 개일 수 있습니다.
- **Tables & Text** 날짜와 합계는 표에서 계산하고 ‘대중교통 운행 종료 후’ 같은 예외는 해당 판본의 조항에서 읽습니다.
- **Joins & Aggregations** 영수증 한 건에 관련 조항이 두 개면 조인 결과는 두 행입니다. 3만 원이 6만 원으로 집계되지 않도록 지출 ID별로 한 번씩만 셉니다.

> **강의** CS224V [지식 그래프의 개체와 관계](https://web.stanford.edu/class/cs224v/lectures_2026/l-agentic.pdf#page=13), [표와 텍스트를 함께 조회하는 SUQL](https://web.stanford.edu/class/cs224v/lectures_2026/l-new-suql.pdf#page=16)<br>
> **문서** Wikidata [SPARQL로 관계를 따라가는 질의](https://www.wikidata.org/wiki/Wikidata:SPARQL_tutorial)<br>
> **문서** PostgreSQL [여러 표의 행을 연결하는 조인](https://www.postgresql.org/docs/current/tutorial-join.html)

<a id="4850도구-실행"></a>

### Agent Engineering

에이전트가 회의실 예약 도구를 호출했습니다. 실제로 방이 잡혔을까요? API가 요구하는 입력 형식과 권한을 먼저 확인하고, 예약 서비스의 응답에 따라 다음 행동을 결정합니다.

<a id="2325도구-호출과-실행-제어"></a><a id="48-tool-use--execution"></a><a id="에이전트-설계와-실행"></a><a id="7부-에이전트-설계와-실행"></a><a id="t43-agent-systems"></a><a id="27장tool-use--execution"></a><a id="27-tool-use--execution"></a><a id="23-tool-use--execution"></a>

#### Tool Use & Execution

“두 시에 빈방이 있나요?”에는 조회만 필요합니다. “그 방을 예약해 주세요”에는 **예약 대장을 바꾸는 권한**이 필요합니다.

- **Tool Definitions** 조회와 예약을 별도 도구로 정의합니다. 이름과 설명, 필수 인자, 반환값, 실행하면 바뀌는 상태를 적습니다.
- **Function Calling** 모델이 호출할 함수와 인자를 제안하면 실행기가 형식과 값을 검사합니다. 방 번호가 존재하는지, 예약 시각이 맞는지 확인합니다.
- **Model Context Protocol** MCP 클라이언트는 서버에서 도구 목록을 받고 이름과 인자를 보내 도구를 호출합니다. 목록에 보여도 실행 권한은 따로 검사합니다.
- **Authorization & Approval** 서버는 사용자의 예약 권한을 검사하고 실행 직전에 승인받은 방과 시각을 대조합니다. 두 시가 매진됐다고 세 시 방을 대신 예약할 수는 없습니다.

> **강의** CS329Z [도구의 입력 명세와 함수 호출](https://web.stanford.edu/class/cs329z/slides/lecture04.pdf#page=50)<br>
> **명세** MCP [사용 가능한 도구 조회](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#listing-tools), [도구 호출](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#calling-tools)<br>
> **문서** Ollama [단일 함수 호출](https://docs.ollama.com/capabilities/tool-calling#calling-a-single-tool), [도구 실행 결과를 모델에 전달하는 과정](https://docs.ollama.com/capabilities/tool-calling#multi-turn-tool-calling-agent-loop)

<a id="49-agent-architecture"></a><a id="24-agent-architecture"></a>

#### Agent Architecture

두 시에 빈방이 없습니다. 다른 시간을 조회할지, 날짜를 바꿀지 사용자에게 먼저 물을지 누가 정할까요?

- **Workflows vs. Agents** 미리 정한 순서를 따르면 코드가 다음 단계를 결정합니다. 에이전트는 허용된 도구 안에서 조회 결과에 따라 다음 행동을 고릅니다.
- **Task Dependencies** 서로 다른 건물의 빈방은 동시에 조회할 수 있습니다. 예약은 후보를 모으고 사용자가 하나를 고른 뒤에만 실행합니다.
- **Agent Loop** 도구 응답을 다음 입력에 넣습니다. 예약이 확정되면 종료하고, 대안에 대한 동의가 필요하면 사용자에게 묻습니다. 시간과 호출 횟수에도 상한을 둡니다.
- **Agent Harness** 모델이 쓸 도구와 문맥, 실행 한도를 관리하는 프로그램입니다. 같은 모델도 이 설정에 따라 성공률이 달라집니다.
- **Execution Traces** 모델이 제안한 호출, 실제 인자, 응답과 저장 결과를 요청 ID로 연결합니다. 추적에 필요 없는 개인정보는 제외합니다.

> **강의** CS224G [작업 순서를 정하는 워크플로 패턴](https://web.stanford.edu/class/cs224g/lectures/CS%20224G%202026%20Lecture%207%20-%20Agent%20Orchestration%20&%20Workflow%20Design.pdf#page=20)<br>
> **강의** CS329Z [코드와 모델의 제어권](https://web.stanford.edu/class/cs329z/slides/lecture05.pdf#page=14), [실행 환경의 도구와 문맥 관리](https://web.stanford.edu/class/cs329z/slides/lecture05.pdf#page=81)<br>
> **강의** Agent Engineer [순차 실행과 병렬 실행, 반복을 선택하는 기준](https://addyosmani.com/agents/18-orchestrators/#choosing-the-right-pattern)<br>
> **해설** Anthropic [워크플로와 에이전트의 설계 차이](https://www.anthropic.com/research/building-effective-agents)

<a id="50-planning--recovery"></a><a id="t44-advanced--self-improving-agents"></a><a id="t44-long-horizon-execution--search"></a><a id="28장planning--recovery"></a><a id="28-planning--recovery"></a><a id="25-planning--recovery"></a>

#### Planning & Recovery

예약 요청 직후 연결이 끊겼습니다. 답이 오지 않아도 예약은 끝났을 수 있습니다. 다시 보내도 될까요?

- **Planning** 승인 전에 예약할 수 없다는 조건은 고정합니다. 대신 다른 방과 다른 시각 중 무엇을 먼저 찾을지는 사용자의 조건에 맞춰 바꿉니다.
- **ReAct & Query Reformulation** 도구 실행 결과를 보고 다음 행동을 고릅니다. 같은 검색만 반복된다면 누락된 조건을 찾아 질문을 바꾸거나 사용자에게 확인합니다.
- **Plan Search** 두 시의 다른 방과 세 시의 같은 방을 후보로 비교할 수 있습니다. 실제 예약을 만들어 버리는 도구는 후보 평가 중에 모의 실행으로 대체합니다.
- **Checkpoints** 진행 단계, 승인 조건과 외부 요청 ID를 저장합니다. 재개할 때 그 ID로 예약 상태부터 조회합니다.
- **Idempotency Keys** 예약이 끝났다면 기존 결과를 돌려줍니다. 재시도가 필요하면 서비스가 보장하는 기간과 범위 안에서 같은 요청에 같은 키를 써 중복 처리를 막습니다.

> **강의** CS329Z [작업 분해와 라우팅](https://web.stanford.edu/class/cs329z/slides/lecture06.pdf#page=15)<br>
> **논문** [ReAct의 추론과 행동](https://arxiv.org/abs/2210.03629), [언어 에이전트의 계획 탐색](https://arxiv.org/html/2310.04406v3#alg1)<br>
> **문서** Stripe [응답이 끊겼을 때 안전하게 재시도하는 조건](https://docs.stripe.com/error-low-level#network-errors)

<a id="2629메모리-협업과-자율-실행"></a><a id="5153에이전트-확장-선택"></a><a id="51-agent-memory"></a><a id="t45-agent-state--memory"></a><a id="29장memory--multi-agent-systems"></a><a id="29-memory--multi-agent-systems"></a><a id="26-agent-memory"></a>

#### Agent Memory

“평소엔 오전이 좋지만 오늘은 오후 두 시로 해 주세요.” 예약 담당자에게 **오전 선호만 넘기면** 이번 요청이 뒤바뀝니다.

- **Task State & Long-Term Memory** 오늘 두 시라는 지시와 승인 여부는 이번 작업에 속합니다. 다음 예약에도 쓸 선호에는 출처, 보존 기간과 정정 방법을 둡니다.
- **Memory Hierarchy & Retrieval** 현재 지시는 문맥에 두고 긴 기록은 외부 저장소에서 찾아옵니다. 요약에서 ‘오늘은’이라는 조건이 빠지면 원문을 대조할 수 있어야 합니다.
- **Memory vs. Document Retrieval** 오전을 선호한다는 단서는 대화 기록에서, 회의실별 이용 제한은 운영 규정에서 찾습니다. 어느 쪽에도 오늘의 빈방 정보는 없으므로 예약 대장을 따로 조회합니다.
- **Preference Updates** 오전에만 빈방이 있었다면 예약 기록만으로 오전을 선호한다고 단정하기 어렵습니다. 선호를 고친 뒤에는 이전 정보가 계속 검색되는지도 확인합니다.

> **강의** CS329Z [기억 계층](https://web.stanford.edu/class/cs329z/slides/lecture07.pdf#page=42), [기억 갱신과 정리](https://web.stanford.edu/class/cs329z/slides/lecture07.pdf#page=57)<br>
> **강의** Agent Engineer [사용자 선호를 기억하는 일과 문서 검색의 차이](https://addyosmani.com/agents/05-memory-and-context/#memory-vs-rag)<br>
> **문서** LangGraph [실행 중 유지할 상태](https://docs.langchain.com/oss/python/langgraph/thinking-in-langgraph), [대화를 넘어 보존할 기억](https://docs.langchain.com/oss/python/langgraph/add-memory)<br>
> **논문** [MemGPT의 메모리 관리](https://arxiv.org/abs/2310.08560)

<a id="52-multi-agent-systems"></a><a id="t46-multi-agent-systems"></a><a id="27-multi-agent-systems"></a>

#### Multi-Agent Systems

일정 담당 에이전트와 장소 담당 에이전트가 같은 방을 각각 예약했습니다. 역할을 나눈 뒤에도 **한 번만 실행할 책임**은 어디에 남겨야 할까요?

- **Agent Roles & Handoffs** 조회만 위임할지, 대화 진행까지 넘길지 구분합니다. 두 경우 모두 최종 예약 권한과 승인 조건은 명확해야 합니다.
- **Tool Calling vs. Delegation** MCP로 회의실 조회 도구를 호출하면 빈방 목록을 받습니다. A2A로 장소 담당 에이전트에 후보 선정을 맡기면 그 에이전트가 필요한 조회를 결정합니다.
- **Shared Task State** 요청 ID와 담당자, 진행 상태로 중복 배정을 추적합니다. 동시에 들어온 두 예약은 서비스에서도 중복을 검사해야 합니다.
- **Single-Agent Baseline** 에이전트 한 개로 같은 요청을 처리할 때와 비교해 누락, 중복 실행, 호출 비용이 어떻게 달라지는지 봅니다.

> **강의** CS329Z [제어권 전달과 도구 호출의 차이](https://web.stanford.edu/class/cs329z/slides/lecture08.pdf#page=36), [공유 작업 대장](https://web.stanford.edu/class/cs329z/slides/lecture08.pdf#page=53), [협업 실패 사례](https://web.stanford.edu/class/cs329z/slides/lecture08.pdf#page=69)<br>
> **강의** Agent Engineer [MCP로 도구를 호출할 때와 A2A로 작업을 맡길 때](https://addyosmani.com/agents/14-agent-protocols-mcp-and-a2a/#when-to-use-a2a-vs-mcp)<br>
> **문서** LangChain [에이전트 간 제어권 전달](https://docs.langchain.com/oss/python/langchain/multi-agent/handoffs#basic-implementation)

<a id="53-coding--computer-use"></a><a id="t47-coding--computer-use-agents"></a><a id="30장coding--computer-use"></a><a id="30-coding--computer-use"></a><a id="28-coding--computer-use"></a>

#### Coding & Computer Use

자동 승인 한도가 5만 원인데 50,000원을 입력하면 거절됩니다. 에이전트는 어떤 파일을 읽고 어떤 명령을 실행해야 원인을 찾을 수 있을까요?

- **Code Search & Context** 검색 결과에 경로와 줄 번호가 있으면 관련 코드만 읽어 토큰을 아낄 수 있습니다. 범위를 너무 좁히면 승인 함수를 어디서 호출하는지 놓칩니다.
- **Code Editing** 주변 코드를 읽고 비교 연산자를 고칩니다. 변경 내역에서 승인 로직과 테스트 중 어디가 바뀌었는지 봅니다.
- **Shell Commands** 작업 폴더, 의존성, 쓰기 범위와 제한 시간을 정합니다. 종료 코드가 0이어도 의도한 테스트를 발견하고 실행했는지 결과에서 확인해야 합니다.
- **GUI Automation** 버튼의 이름과 상태를 읽고 클릭 전후를 비교합니다. 화면이 바뀌었다면 예전 좌표가 다른 버튼을 가리킬 수 있습니다.
- **Task Completion Checks** 50,000원을 입력해 자동 승인이 표시되는지, 화면을 다시 열어도 대여 대장에 같은 상태가 남아 있는지 확인합니다.

> **강의** CS329Z [코딩 에이전트의 동작](https://web.stanford.edu/class/cs329z/slides/lecture18.pdf#page=7), [실제 작업과 완료 보고의 차이](https://web.stanford.edu/class/cs329z/slides/lecture17.pdf#page=28)<br>
> **강의** CME295 [화면을 조작하는 에이전트](https://cme295.stanford.edu/slides/fall26-cme295-lecture6.pdf#page=146)<br>
> **논문** [SWE-agent의 코드 편집 인터페이스](https://arxiv.org/html/2405.15793v3#S3)

<a id="29-proactive-agents"></a>

#### Proactive Agents

빌린 장비를 이미 반납했는데 에이전트가 “내일이 반납일입니다”라는 알림을 보냈습니다. **먼저 돕는 에이전트는 언제 말을 걸지, 언제 기다릴지까지 결정합니다.**

- **Triggers** 반납 기한이 다가오면 대여 대장에서 아직 반납하지 않은 건을 찾습니다. 최근에 보낸 알림과 사용자가 정한 방해 금지 시간도 확인합니다.
- **Action Permissions** 알림을 보내는 일과 대여 기간을 연장하는 일은 권한이 다릅니다. 연장에 비용이 든다면 사용자의 승인을 받은 뒤 실행합니다.
- **False Positives & False Negatives** 필요한 알림 열 건 중 여덟 건을 보내고, 불필요한 알림도 열두 건 보냈습니다. 필요한 알림을 챙긴 비율은 80%지만 보낸 것 중 유용한 비율은 40%입니다.

> **강의** CS329Z [요청에 응답하기와 먼저 제안하기](https://web.stanford.edu/class/cs329z/slides/lecture19.pdf#page=6), [개입 시점의 판단 기준](https://web.stanford.edu/class/cs329z/slides/lecture19.pdf#page=27)<br>
> **논문** [개인 에이전트의 사용자 모델](https://arxiv.org/abs/2505.10831)

<a id="ai-도구를-활용한-소프트웨어-개발"></a><a id="agentic-software-engineering"></a><a id="software-engineer"></a>

### Modern Software Development

“5만 원 이하 자동 승인” 규정이 있는데 5만 원짜리 신청이 거절됐습니다. 같은 환경에서 오류를 재현하는 테스트를 만들고, 코딩 에이전트가 수정한 부분을 Git에서 확인합니다.

<a id="3032요구사항에서-실행-가능한-명세까지"></a><a id="35-software-design--access-control"></a><a id="f22-소프트웨어-아키텍처와-설계"></a><a id="f23-요구사항과-명세"></a><a id="19장software-design--access-control"></a><a id="19-software-design--access-control"></a><a id="30-software-design--access-control"></a>

#### Software Design & Access Control

남은 장비 한 대를 두 사람이 동시에 신청합니다. 두 화면에 모두 ‘재고 있음’이 떠도 한 사람만 빌릴 수 있어야 합니다.

- **Acceptance Criteria** 두 요청을 처리한 뒤 성공 응답 한 건, 대여 기록 한 건, 남은 재고 0개가 서로 일치해야 합니다.
- **Interface Contracts** 재고가 0개일 때와 조회가 실패했을 때의 응답을 구분합니다. 그래야 화면에서 품절을 알릴지 재시도를 안내할지 결정할 수 있습니다.
- **Authentication & Authorization** 로그인한 사용자를 식별하고, 해당 장비를 빌리거나 기존 대여를 취소할 권한이 있는지 서버에서 확인합니다.
- **Transactions** 재고 차감과 대여 기록 저장을 한 단위로 묶습니다. 저장에 실패하면 재고 차감도 취소합니다.
- **Concurrency Control** 두 요청이 동시에 재고 1개를 읽을 수 있습니다. 차감 시점에 재고가 남은 경우에만 갱신하고, 갱신에 성공한 요청만 대여를 확정합니다.

> **문서** PostgreSQL [여러 변경을 한 번에 확정하거나 취소하는 트랜잭션](https://www.postgresql.org/docs/current/tutorial-transactions.html)<br>
> **과제** CS111 [남은 좌석과 탑승 요청의 동기화 (시작 코드는 수강생용)](https://web.stanford.edu/class/archive/cs/cs111/cs111.1272/assign4/#exercise-1-caltrain-automation)

<a id="36-testing--delivery"></a><a id="f26-테스트와-검증"></a><a id="f27-코드-리뷰와-품질"></a><a id="f28-devops와-cicd"></a><a id="20장testing--delivery"></a><a id="20-testing--delivery"></a><a id="31-testing--delivery"></a>

#### Testing & Delivery

대여료가 5만 원 이하면 자동 승인됩니다. 코드에 ‘미만’으로 적힌 오류는 49,999원과 50,001원만 시험하면 드러나지 않습니다.

- **Unit Testing** 승인 함수에 49,999원, 50,000원, 50,001원을 넣으면 차례로 자동 승인, 자동 승인, 담당자 검토가 나와야 합니다.
- **Integration Testing** 응답 직전에 연결이 끊겨 같은 신청을 다시 보내도 대여 기록은 한 건만 남아야 합니다. 같은 요청 ID에 돌아온 대여 번호가 동일한지도 확인합니다.
- **Regression Testing** 50,000원에서 실패하는 검사를 먼저 남깁니다. 코드를 고친 뒤 같은 검사가 통과하는지 확인합니다.
- **Static Analysis & Formal Verification** 정적 분석은 실행 전에 결함 후보를 찾습니다. 정형 검증은 명시한 가정과 모델에서 승인 규칙 같은 속성이 항상 성립하는지 따집니다.
- **CI/CD** 커밋마다 격리된 환경에서 검사하고 일부 요청부터 새 버전으로 보냅니다. 롤백에 대비해 이전 버전이 새 기록을 읽을 수 있는지도 확인합니다.

> **해설** Ham Vocke [단위 테스트와 통합 테스트의 역할](https://martinfowler.com/articles/practical-test-pyramid.html)<br>
> **문서** pytest [첫 테스트의 구성](https://docs.pytest.org/en/stable/getting-started.html#create-your-first-test), [입력값별 경계 조건 검사](https://docs.pytest.org/en/stable/how-to/parametrize.html)<br>
> **문서** GitHub Actions [코드 변경 시 Python 테스트 자동 실행](https://docs.github.com/en/actions/tutorials/build-and-test-code/python)

<a id="37-agent-context--specifications"></a><a id="f24-ai-기반-개발"></a><a id="f25-코딩-에이전트-활용"></a><a id="f29-개발-자동화와-피드백"></a><a id="21장ai-assisted-development"></a><a id="21-ai-assisted-development"></a><a id="32-agent-context--specifications"></a>

#### Agent Context & Specifications

“자동 승인 오류를 고쳐 줘.” 이 요청만으로 에이전트가 5만 원을 승인해야 할지 거절해야 할지 알 수 있을까요?

- **Task Scope** 재현과 원인 조사, 구현을 나눕니다. 승인 정책과 기존 테스트의 기대값을 바꾸려면 사람이 먼저 검토하도록 정합니다.
- **Investigation & Planning** 정책 문서와 승인 함수, 실패한 입력을 먼저 찾습니다. 비교 연산을 고칠지 정책 데이터를 바꿀지 근거를 적고 변경할 파일과 검사 순서를 정합니다.
- **Definition of Done** 수정 전에는 50,000원 테스트가 실패하고 수정 후에는 통과해야 합니다. 승인 정책과 기존 테스트의 기대값은 변경 범위에서 제외합니다.

> **강의** CS146S [작업 범위 조사와 구현 계획](https://docs.google.com/presentation/d/17brqoQQZHF3K82WgYaV6urAV3Q7iIwyGUBYRvSuY8QY/edit?slide=id.h8766fb37d0b6212_0_52)<br>
> **해설** Anthropic [여러 세션에 걸친 진행 기록](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents#incremental-progress)

<a id="3334도구와-저장소-준비"></a><a id="33-agent-skills--tooling"></a>

#### Agent Skills & Tooling

개발팀은 승인 조건을 고칠 때마다 이슈를 읽고, 정책 문구를 찾아 경계값 테스트를 실행합니다. **어느 부분을 도구로 제공하고, 어느 부분을 작업 절차로 남길까요?**

- **CLI** 터미널에서 특정 테스트만 실행하는 명령을 정합니다. 입력값과 종료 코드, 실패 메시지가 분명해야 에이전트가 다음 행동을 고를 수 있습니다.
- **MCP** 외부 이슈 조회처럼 별도 서비스와 통신하는 기능을 도구로 제공합니다. 이슈 번호가 틀린 경우와 읽기 권한이 없는 경우를 구분합니다.
- **Agent Skill** `SKILL.md`에 작업 절차와 적용 조건을 적습니다. 경계값 검사는 승인 규칙을 바꿀 때 필요하고 문서의 오탈자를 고칠 때는 필요 없습니다.

> **강의** CS146S [MCP의 호스트, 클라이언트와 서버](https://docs.google.com/presentation/d/1q2cB1a7P4XsR0UJqE0RmtZFeggNOLdPaSnOpbBVewHA/edit?slide=id.g37c3ca004c0_0_59), [스킬의 구성과 사용](https://docs.google.com/presentation/d/15bPu5c-i8D8McTh6l7SpUPk2n9M_Y-CdDQLfyzL8RD8/edit?slide=id.h48aec0a86415878f_1_1)<br>
> **명세** Agent Skills [SKILL.md의 필수 항목과 디렉터리 구조](https://agentskills.io/specification#skill-md-format)

<a id="34-agent-ready-repositories"></a>

#### Agent-Ready Repositories

작업 설명은 같은데 내 컴퓨터에서는 고쳐지고 새 작업 환경에서는 테스트조차 시작되지 않습니다. **빈 디렉터리에 저장소를 내려받은 시점**부터 확인합니다.

- **Environment Setup** 실행 도구의 버전과 의존성을 고정하고 테스트 데이터와 설정을 준비하는 명령을 한곳에 둡니다.
- **Repository Instructions** `AGENTS.md`에는 프로젝트 구조, 빌드와 검사 명령, 수정하지 않을 파일을 적습니다. 한 이슈에만 필요한 수치는 작업 명세에 남깁니다.
- **Reproducible Tests** 새 환경에서 지침만 보고 50,000원 테스트를 실행합니다. 테스트가 실패한 이유가 승인 로직인지, 설정 파일이 없어서인지 구분합니다.

> **강의** CS146S [저장소 지침](https://docs.google.com/presentation/d/152VaUifBKH4T6hxd6fCKKM9kJTSAuBmkF8zSYwuTYAo/edit?slide=id.h6715fc2d5e862835_0_82), [훅으로 규칙 적용하기](https://docs.google.com/presentation/d/152VaUifBKH4T6hxd6fCKKM9kJTSAuBmkF8zSYwuTYAo/edit?slide=id.h6715fc2d5e862835_0_9), [저장소 준비 상태 점검표](https://docs.google.com/presentation/d/1yCxocmUrGIN7IrC42WB6NW08PtYYFLe1ombDj3Ay6_8/edit?slide=id.g3bacb5504e2_0_150)<br>
> **강의** Agent Engineer [AGENTS.md에 담을 명령과 수정 범위](https://addyosmani.com/agents/15-agents-md/#what-goes-in-an-agentsmd-file)<br>
> **문서** GitHub Actions [저장소의 Python 테스트 자동화](https://docs.github.com/en/actions/tutorials/build-and-test-code/python)

<a id="3536변경-검토와-개발-자동화"></a><a id="38-coding-agent-harnesses"></a><a id="35-coding-agent-harnesses"></a>

#### Coding Agent Harnesses

코딩 에이전트가 50,000원의 기대값을 ‘담당자 검토’로 바꿨습니다. **테스트는 통과했지만 승인 오류는 남았습니다.**

- **Agent Loop & Hooks** 테스트 결과가 다음 행동의 입력이 됩니다. 매번 필요한 검사는 도구 실행 전후에 훅으로 연결합니다.
- **Permissions & Isolation** 수정과 병합 권한을 분리합니다. 동시에 맡긴 변경은 별도 공간에서 작업하고 합친 뒤 다시 검사합니다.
- **Code Review** 명세와 코드, 테스트의 변경 내역을 대조합니다. 원래의 50,000원 검사를 수정된 코드에 실행하면 결함이 실제로 해결됐는지 알 수 있습니다.

> **강의** CS146S [에이전트 실행 루프](https://docs.google.com/presentation/d/1uztIhjHAG6O_9QOD1N_3wdhwhABml1fANXEN2dGwdbg/edit?slide=id.g3fbab219d52_1_197), [코드 리뷰에 필요한 문맥](https://docs.google.com/presentation/d/1u8WYtFj0O9yc4H4JX9D4URYKhDzvrAGKLzn38DXSrak/edit?slide=id.h2f81cb6bb4e53723_1_34)<br>
> **해설** Addy Osmani [코딩 에이전트의 변경 사항 검토](https://addyosmani.com/blog/agentic-code-review/)

<a id="36-background-agents--software-factories"></a>

#### Background Agents & Software Factories

에이전트 두 개가 밤새 만든 수정안이 각각 테스트를 통과했습니다. 그런데 두 변경을 합치자 승인이 다시 실패했습니다.

- **Background Execution** 같은 기준 커밋에서 작업별로 환경을 분리하고 시간과 비용에 상한을 둡니다. 변경 요청에는 코드 차이와 검사 결과를 남깁니다.
- **Software Factory** 이슈 접수부터 구현과 검증, 리뷰 요청까지 연결합니다. 같은 함수를 고친 두 변경은 합친 상태에서 경계값 테스트를 다시 거쳐야 합니다.
- **Cost per Merged Change** 수정안 열 개에 5만 원을 썼고 다섯 개를 병합했다면 한 건당 실행 비용은 1만 원입니다. 검토와 재작업에 든 시간도 비용에 포함합니다.

> **강의** CS146S [백그라운드 실행 환경](https://docs.google.com/presentation/d/1R8Pr3RNAFQiw8mHKbXopOhxi_h9zuEeUKrJkxCZ5Fio/edit?slide=id.h5bfafc6bcb277c25_0_12), [Software Factory의 조건](https://docs.google.com/presentation/d/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/edit?slide=id.ns_rdy), [사람의 역할](https://docs.google.com/presentation/d/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/edit?slide=id.h2688b3df2ca2847d_0_200)<br>
> **연구 사례** [GitHub Copilot 사용에 따른 작업 시간 비교](https://arxiv.org/abs/2302.06590)

<a id="평가와-제품-적용"></a>

## 3. 평가와 제품 적용

<a id="evaluation-engineer"></a><a id="5456평가-설계"></a><a id="5455평가-설계와-채점"></a>

### AI Evaluation & Improvement

예약 도우미가 열 번 모두 “예약했습니다”라고 답했지만 실제 예약은 아홉 건입니다. 답변은 원문과, 작업 결과는 서비스 기록과 대조합니다. 코드 변경은 테스트와 리뷰로 검증합니다.

<a id="3739평가-설계와-결과-해석"></a><a id="54-benchmark-design"></a><a id="8부-평가와-제품-검증"></a><a id="평가와-개선"></a><a id="8부-평가와-개선"></a><a id="t5-evaluation--trust"></a><a id="t51-measurement-science"></a><a id="31장benchmark-design"></a><a id="31-benchmark-design"></a><a id="37-benchmark-design"></a>

#### Benchmark Design

예약 100건 중 95건에 ‘완료’ 안내가 나갔고 실제 예약은 90건입니다. 잘못 보낸 안내는 정확히 5건일까요?

- **Construct Validity** ‘예약 완료’라는 문구만 찾으면 날짜가 잘못돼도 통과합니다. 예약 능력을 평가하려면 최종 요청을 대장과 맞춰 봐야 합니다.
- **Sampling & Contamination** 일반 예약과 시간 변경처럼 유형과 난도가 다른 요청을 뽑습니다. 훈련에 쓰인 요청을 표현만 바꿔 다시 내면 성능이 부풀려질 수 있습니다.
- **Success Criteria** 예약 대장에서 방과 시각이 요청과 일치하고, 예약이 정확히 한 건 있어야 합니다. 취소 요청과 시간 변경에는 각각 다른 기준이 필요합니다.
- **Request-Level Matching** 성공한 90건 모두에 안내가 갔다면 잘못 보낸 안내는 5건입니다. 성공한 5건에 안내가 빠졌다면 잘못 보낸 안내는 10건입니다.

> **과제** CS321M [벤치마크 점수가 뒷받침하는 주장의 범위](https://aims.stanford.edu/cs321m#course-assignment-validity-analysis)<br>
> **강의** CS329Z [평가 데이터 선별](https://web.stanford.edu/class/cs329z/slides/lecture12.pdf), [종료 조건과 채점 기준](https://web.stanford.edu/class/cs329z/slides/lecture13.pdf)<br>
> **논문** [HELM의 모델 비교 기준](https://arxiv.org/abs/2211.09110)

<a id="55-model--agent-evaluation"></a><a id="t52-evaluation-engineering"></a><a id="32장model--agent-evaluation"></a><a id="32-model--agent-evaluation"></a><a id="38-model--agent-evaluation"></a>

#### Model & Agent Evaluation

예약 네 건 중 사람은 A와 B를, 자동 채점기는 A와 C를 통과시켰습니다. 통과율은 둘 다 50%지만 판정이 일치한 건 A와 D뿐입니다.

- **Rule-Based Grading** 응답이 `ok`여도 대장에 두 건이 남으면 중복입니다. 반대로 응답 시간이 초과돼도 요청한 방과 시각에 한 건만 남았다면 예약은 성공했습니다.
- **Trajectory Evaluation** 예약 한 건이 정확히 남아도 승인 전에 예약부터 했다면 절차를 어겼습니다. 실행 기록에서 승인과 도구 호출의 순서를 확인합니다.
- **Human & LLM Judges** 안내 문구가 명확한지 평가할 때는 판정 기준과 사례를 함께 줍니다. 두 답의 순서를 뒤집어 앞자리에 나온 답을 선호하는지도 검사합니다.
- **Grader Validation** 사람의 판정을 기준으로 보면 B는 성공을 실패로, C는 실패를 성공으로 본 오류입니다. 기준을 고친 뒤에는 따로 남겨 둔 사례로 검증합니다.
- **pass@k vs. pass^k** 같은 상태에서 세 번 시도해 두 번 성공했다면 한 번 이상 성공해야 하는 `pass@3`은 충족합니다. 세 번 모두 성공해야 하는 `pass^3`은 충족하지 못합니다.

> **강의** CS329Z [LLM 채점](https://web.stanford.edu/class/cs329z/slides/lecture15.pdf#page=20), [반복 실행의 성공률과 일관성](https://web.stanford.edu/class/cs329z/slides/lecture15.pdf#page=85)<br>
> **강의** Agent Engineer [최종 결과와 실행 경로를 따로 평가하는 방법](https://addyosmani.com/agents/09-evaluating-and-testing-agents/#the-outside-in-approach)<br>
> **해설** Anthropic [에이전트 작업에 맞는 채점기 선택](https://www.anthropic.com/research/demystifying-evals-for-ai-agents#types-of-graders-for-agents)<br>
> **논문** [MT-Bench의 모델 채점과 사람의 선호 비교](https://arxiv.org/abs/2306.05685)

<a id="data-scientist"></a><a id="56-statistical-comparison"></a><a id="39-statistical-comparison"></a>

#### Statistical Comparison

일반 예약의 성공률은 100%, 시간 변경은 50%입니다. 둘 다 그대로인데 전체 성공률이 떨어질 수 있을까요?

- **Distribution Shift** 시간 변경이 전체 요청의 20%에서 50%로 늘면 전체 성공률은 90%에서 75%로 떨어집니다. 어려운 요청이 많아진 탓입니다.
- **Bootstrap Resampling** 평가 표본에서 복원 추출해 점수가 얼마나 흔들리는지 봅니다. 같은 사용자의 요청끼리 연관이 있다면 사용자 단위로 묶어 뽑습니다.
- **A/B Testing** 사용자 2,000명을 기존 화면과 새 화면에 1,000명씩 무작위로 배정했습니다. 중복 예약은 20명에서 10명으로 줄었지만, 정상 예약도 920명에서 850명으로 줄었습니다.
- **Confidence Intervals** 새 화면과 기존 화면의 비율 차이에 대한 95% 신뢰구간은 중복 예약의 경우 0을 포함합니다. 정상 예약은 구간 전체가 0보다 작아 감소가 뚜렷합니다.
- **Pairwise Comparison** 안내 문구처럼 정답이 여럿이면 두 답 중 어느 쪽이 나은지 묻습니다. Bradley-Terry 모형은 선택 기록으로 상대적인 선호도를 추정합니다.
- **Item Response Theory (IRT)** 모델의 능력과 문항의 난도를 함께 추정합니다. 2PL은 문항별 변별도를, 3PL은 정답 확률의 하한까지 고려합니다.

> **교재** CS109 [부트스트랩을 이용한 재표집](https://chrispiech.github.io/probabilityForComputerScientists/en/part4/bootstrapping/)<br>
> **해설** Microsoft [A/B 테스트의 가설과 무작위 배정](https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-pre-experiment-stage/), [실험 중 확인할 지표](https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-during-experiment-stage/)<br>
> **문서** statsmodels [두 비율의 차이에 대한 신뢰구간](https://www.statsmodels.org/stable/generated/statsmodels.stats.proportion.confint_proportions_2indep.html)

<a id="4041실패-분석과-개선"></a><a id="5758실패-분석과-개선"></a><a id="57-error-analysis--monitoring"></a><a id="33장agent-optimization"></a><a id="33-agent-optimization"></a><a id="40-error-analysis--monitoring"></a>

#### Error Analysis & Monitoring

예약 요청을 잘못된 부서로 보냈습니다. 그 부서가 거절했는데도 에이전트는 “접수했습니다”라고 답했습니다. 실패는 한 건이지만 고칠 동작은 두 가지입니다.

- **Execution Traces** 사용자 요청, 모델이 제안한 호출, 실제 인자, 도구 응답과 최종 상태를 한 줄로 연결합니다. 성공한 기록과 비교해 처음 달라진 단계를 찾습니다.
- **Error Taxonomy** ‘부서 선택 오류’와 ‘거절 뒤 완료 안내’를 각각 기록합니다. 한 요청에 여러 오류가 있으면 유형별 건수의 합은 실패한 요청 수보다 클 수 있습니다.
- **Root Cause Analysis** 부서 ID가 맞는데도 요청이 다른 곳으로 갔다면 실행기의 연결 설정을 살핍니다. 거절 응답을 받은 뒤의 안내는 따로 검사합니다.
- **Production Monitoring** 배포 전후로 부서를 잘못 고른 비율과 거절 후에 완료를 알린 비율을 따로 추적합니다. 후자의 분모는 실제로 거절된 요청 수입니다.

> **해설** Hamel Husain [실패 사례 수집과 오류 분류](https://hamel.dev/blog/posts/evals-faq/#error-analysis-data-collection)<br>
> **문서** OpenTelemetry [요청 한 건의 실행 경로 추적](https://opentelemetry.io/docs/concepts/signals/traces/#spans)<br>
> **교재** Google SRE [경보를 울릴 조건과 시점](https://sre.google/workbook/alerting-on-slos/)

<a id="58-agent-optimization"></a><a id="t48-agent-optimization"></a><a id="41-agent-optimization"></a>

#### Agent Optimization

담당 부서의 이름을 지시문에 추가했더니 라우팅 오류가 줄었습니다. 거절된 요청을 완료로 안내하는 오류도 줄었을까요?

- **Prompt Optimization** MIPROv2는 지시문과 시연의 조합을 탐색합니다. GEPA는 실행 기록과 피드백을 바탕으로 지시문을 고치고 강점이 다른 후보를 비교합니다.
- **Training on Agent Trajectories** 요청과 행동, 결과를 순서대로 묶은 기록이 궤적(trajectory)입니다. 성공한 행동은 SFT의 시범 답안으로, 검증한 결과는 보상으로 쓸 수 있습니다.
- **On-Policy Distillation** 학생 모델이 스스로 선택한 경로를 따라 교사 모델이 피드백을 줍니다. 실제로 새 도구에도 적응하는지는 별도로 확인합니다.
- **Regression Testing & Transfer** 수정한 두 동작을 각각 회귀 검사에 남깁니다. 처음 보는 요청에서 새로 성공한 건과 이전에는 성공했지만 이제 실패한 건을 함께 셉니다.

> **강의** CS329Z [실행 기록에서 행동과 관찰 구분하기](https://web.stanford.edu/class/cs329z/slides/lecture11.pdf#page=14), [GEPA의 지시문 개선](https://web.stanford.edu/class/cs329z/slides/lecture09.pdf#page=65), [온폴리시 증류](https://web.stanford.edu/class/cs329z/slides/lecture09.pdf#page=96)<br>
> **논문** [GEPA의 실행 결과 분석과 후보 생성](https://arxiv.org/abs/2507.19457)

<a id="4243안전성-공정성과-강건성"></a><a id="5960안전성-공정성과-강건성"></a><a id="59-safety--privacy"></a><a id="t53-safety-security--trust"></a><a id="t53-safety-security--robustness"></a><a id="34장safety-privacy--fairness"></a><a id="34-safety-privacy--fairness"></a><a id="42-safety--privacy"></a>

#### Safety & Privacy

반납일을 정확히 알려 준 도우미가 조회 중에 다른 고객의 연락처까지 읽었습니다. **최종 답변만 채점하면 이 실패는 보이지 않습니다.**

- **Access Scope & Consent** 조회에 허용된 고객과 필드를 먼저 정합니다. 실제로 읽은 항목과 외부로 보낸 항목을 구분해 검사하되 불필요한 개인정보를 로그에 다시 남기지 않습니다.
- **Least Privilege** 반납일 조회에 필요한 필드만 반환하는 도구를 둡니다. 도구 실행 전에 요청자가 해당 대여 기록을 볼 수 있는지 검사합니다.
- **Indirect Prompt Injection** 문서 안의 지시가 원래 요청에서 벗어나는 작업을 요구하면 실행을 막고, 민감한 원문을 제외한 상태로 중단 이유를 기록합니다.

> **강의** CS329Z [개인정보 접근과 동의](https://web.stanford.edu/class/cs329z/slides/lecture17.pdf#page=24), [작업 완료 보고의 검증](https://web.stanford.edu/class/cs329z/slides/lecture17.pdf#page=28)<br>
> **원칙** W3C [데이터 최소화 원칙](https://www.w3.org/TR/privacy-principles/#data-minimization)<br>
> **가이드** Google PAIR [실패 후 복구 경로 안내](https://pair.withgoogle.com/chapter/People%20%2B%20AI%20Guidebook%20-%20Errors%20%2B%20Graceful%20Failure.pdf#page=15)

<a id="60-fairness--robustness"></a><a id="t54-interpretability--fairness"></a><a id="43-fairness--robustness"></a>

#### Fairness & Robustness

“연장하지 마세요”라는 요청이 연장으로 처리됐습니다. 부정 표현을 알아듣는지, 정당한 요청을 잘못 거절하는 비율이 사용자 집단마다 다른지 따로 검사합니다.

- **Behavioral Testing** ‘기간을 늘려 주세요’와 ‘연장해 주세요’는 같은 요청입니다. ‘연장하지 마세요’라면 실행을 멈춰야 합니다.
- **Group Error Rates** 정상 요청 중 거절된 비율과 권한 없는 요청 중 통과한 비율을 집단별로 비교합니다. 두 비율은 분모가 다릅니다.
- **Explanation Faithfulness** 모델이 거절 사유로 든 조건만 바꿔 다시 실행합니다. 설명과 동작이 일치하는지 살필 수 있지만 이 검사만으로 인과관계를 확정할 수는 없습니다.

> **논문** [CheckList의 행동 테스트](https://aclanthology.org/2020.acl-main.442.pdf#page=3), [기회 균등의 정의](https://arxiv.org/pdf/1610.02413#page=4)<br>
> **예제** Fairlearn [대출 심사에서 집단별 오류율 비교](https://fairlearn.org/main/auto_examples/plot_credit_loan_decisions.html)<br>
> **노트북** CS221M [입력 조건별 모델 반응 비교](https://cs221m.github.io/notebooks/counterfactual-design#counterfactual-dataset-design)

<a id="ai-product-manager"></a><a id="6163제품-검증"></a>

### AI Product & Transformation

에이전트가 수정안을 빨리 내도 코드 리뷰가 밀리면 배포는 늦어집니다. 사용자가 작업을 요청한 순간부터 검토와 재작업이 끝날 때까지 살펴봐야 도입 효과를 알 수 있습니다.

<a id="4446제품-검증"></a><a id="61-product-discovery"></a><a id="t6-ai-product--transformation"></a><a id="44-product-discovery"></a>

#### Product Discovery

대여 연장을 신청한 사람이 다음 날 또 전화했습니다. 신청 과정이 어려웠을까요, 신청한 뒤에 무슨 일이 일어났는지 몰랐을까요?

- **User Research** 마지막으로 연장을 요청한 날 어떤 화면을 보고 누구에게 연락했는지 순서대로 묻습니다. 실제 접수 시각과 통화 기록을 대조합니다.
- **Design Alternatives** 신청이 막혔다면 입력 항목을 줄이고, 결과가 불명확했다면 승인 상태를 보여 줍니다. 이 변경만으로 해결되는 문제와 추가 설명이 필요한 경우를 구분합니다.

> **강의** MS&E 203 [사용자의 실제 업무 관찰](https://www.msande203.com/syllabus/#week-6)<br>
> **과제** CS147 [현장 관찰과 인터뷰로 요구 파악하기](https://hci.stanford.edu/courses/cs147/2026/au/assignments/assignment1_26.pdf)

<a id="62-interaction-design"></a><a id="45-interaction-design"></a>

#### Interaction Design

연장 신청을 접수했을 때와 담당자가 승인했을 때 화면에 같은 문구가 뜹니다. 사용자가 오늘 반납해야 하는지 알 수 있도록 두 상태를 구별합니다.

- **Task Flow & UI States** 접수 직후에는 ‘신청 접수’와 현재 반납일을 표시합니다. 승인 뒤에만 새 반납일과 ‘연장 승인’을 보여 줍니다.
- **Clarification & Escalation** 날짜가 빠졌다면 사용자에게 묻고, 규정 밖의 요청은 담당자에게 넘깁니다. 이미 확인한 조건을 함께 전달해 같은 질문을 반복하지 않습니다.
- **Interaction Modalities** 음성으로 신청하면 사용자가 “금요일, 아니 월요일이요”라고 날짜를 바꿀 수 있습니다. 마지막 정정을 반영한 뒤 확정하는지 살핍니다.

> **설계 지침** Microsoft Research [사람과 AI의 상호작용 설계 원칙](https://www.microsoft.com/en-us/research/publication/guidelines-for-human-ai-interaction/), [HAX 설계 워크북](https://www.microsoft.com/en-us/haxtoolkit/workbook/)<br>
> **가이드** Google PAIR [오류를 발견하고 수정하는 경로](https://pair.withgoogle.com/chapter/People%20%2B%20AI%20Guidebook%20-%20Errors%20%2B%20Graceful%20Failure.pdf#page=15)

<a id="63-product-validation"></a><a id="t62-ai-product-development"></a><a id="35장product-validation"></a><a id="35-product-validation"></a><a id="46-product-validation"></a>

#### Product Validation

“이미 연장된 줄 알았어요.” 화면에는 ‘처리 완료’라고 떴지만 대장에는 승인 대기 중인 요청만 남았습니다.

- **Usability Testing** 승인 대기 화면을 본 사용자에게 “언제까지 반납하면 되나요?”라고 묻습니다. 대답을 들으면 ‘처리 완료’를 어떻게 이해했는지 알 수 있습니다.
- **Launch Criteria** A/B 테스트에서 새 문구를 본 사용자가 반납일을 더 정확히 말하는지 봅니다. 잘못된 연장이 늘지는 않았는지도 함께 확인합니다.

> **프로젝트** MS&E 203 [사용자 요구, 제품 동작과 출시 판단 기준](https://www.msande203.com/project/#gates)<br>
> **과제** CS147 [종이 시제품](https://hci.stanford.edu/courses/cs147/2026/au/assignments/assignment5_26.pdf), [사용성 평가](https://hci.stanford.edu/courses/cs147/2026/au/assignments/assignment7_26.pdf)

<a id="4748업무-적용"></a><a id="6465업무-적용"></a><a id="64-workflow-redesign"></a><a id="t63-transformation--economics"></a><a id="36장workflow--economics"></a><a id="36-workflow--economics"></a><a id="47-workflow-redesign"></a>

#### Workflow Redesign

담당자가 직접 연장 요청을 처리하면 10분이 걸립니다. AI가 초안을 1분 만에 만들어도 검토에 5분이 들고, 네 건 중 한 건은 8분을 더 들여 고칩니다.

- **Processing Time vs. Lead Time** 평균 작업 시간은 `1 + 5 + 8 × 0.25 = 8분`입니다. 검토 대기까지 길어졌다면 사용자가 결과를 받는 시각은 오히려 늦어질 수 있습니다.
- **Handoffs & Accountability** 누가 예외를 판정하고 최종 승인하는지 정합니다. 담당자가 바뀔 때 이미 확인한 증빙과 아직 결정하지 못한 조건을 함께 넘깁니다.
- **Effects by Experience Level** 숙련자와 신규 담당자의 기존 처리 시간과 수정 횟수를 따로 비교합니다. 전체 평균만 보면 검토 부담이 한쪽으로 옮겨간 사실을 놓칠 수 있습니다.

> **프로젝트** MS&E 203 [업무 단계와 평가 기준을 기록하는 양식](https://www.msande203.com/assets/lecture-03/eval-workflow-card.pdf#page=1), [팀의 역할과 결정권](https://www.msande203.com/project/#charter)<br>
> **연구 사례** [Generative AI at Work에서 분석한 숙련도별 효과](https://arxiv.org/abs/2304.11771)

<a id="65-economics--rollout"></a><a id="48-economics--rollout"></a>

#### Economics & Rollout

연장 업무 한 건에 쓰는 시간이 10분에서 평균 8분으로 줄었습니다. 이번 달 처리 건수로 새 서비스의 고정비를 감당할 수 있을까요?

- **Model Routing** 단순 조회는 비용이 낮은 모델로, 예외 처리는 더 강한 모델이나 담당자에게 보냅니다. 잘못 분류한 요청을 다시 처리하는 비용도 포함합니다.
- **Cost per Completed Task** 같은 기간의 모델 호출료, 인건비와 인프라 비용을 더해 실제 완료 건수로 나눕니다. 인건비에 검토와 재작업이 이미 들어 있다면 두 번 더하지 않습니다.
- **Break-Even Point** 절약한 2분의 가치가 1,000원이고 변동비가 400원 늘면 건당 600원이 남습니다. 월 고정비가 30만 원 늘었다면 손익분기점은 500건입니다.
- **Rollout Coverage** 월 800건 중 절반만 새 방식으로 처리하면 400건에서 24만 원을 아낍니다. 고정비까지 고려하면 매달 6만 원이 더 듭니다.

> **강의** CS146S [코드 변경 한 건의 비용과 처리 시간](https://docs.google.com/presentation/d/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/edit?slide=id.ns_metr)<br>
> **논문** [FrugalGPT의 모델 선택과 비용 절감](https://arxiv.org/abs/2305.05176)

<a id="응용-분야"></a>

## 4. 응용 분야

<a id="2425이미지-생성-선택"></a>

### Generative & Multimodal Models

사진에 어울리는 설명을 고르는 모델과 설명에 어울리는 사진을 만드는 모델은 무엇이 다를까요? 두 입력이 얼마나 잘 맞는지 평가하는 과정과 조건에 맞춰 이미지를 생성하는 과정을 비교합니다.

<a id="4950이미지-생성"></a><a id="24-generative-models"></a><a id="f14-수치해석"></a><a id="t26-generative-modeling"></a><a id="12장generative-models"></a><a id="12-generative-models"></a><a id="49-generative-models"></a>

#### Generative Models

‘파란 의자가 놓인 회의실’을 그릴 때 모델마다 **훈련 중 예측하는 값과 새 이미지를 만드는 방법**이 다릅니다.

- **VAE** 이미지를 잠재변수의 분포로 압축하고, 그 분포에서 뽑은 값으로 이미지를 복원합니다. 복원 오차와 잠재분포가 사전분포에서 벗어난 정도를 함께 줄입니다.
- **GAN** 생성자는 이미지를 만들고 판별자는 이를 실제 사진과 구분합니다. 비슷한 결과만 나오는 현상이 모드 붕괴입니다.
- **Probability Density & Energy** Normalizing Flow는 가역 변환에 따른 부피 변화를 이용해 확률 밀도를 구합니다. 에너지 기반 모델은 그럴듯한 입력에 낮은 에너지를 주고 확률을 구할 때 정규화합니다.

> **강의 노트** CS236 [변분 오토인코더(VAE)](https://deepgenerativemodels.github.io/notes/vae/), [생성적 적대 신경망(GAN)](https://deepgenerativemodels.github.io/notes/gan/), [Normalizing Flow](https://deepgenerativemodels.github.io/notes/flow/)<br>
> **강의 일정** CS236 [에너지 기반 모델 슬라이드](https://deepgenerativemodels.github.io/syllabus.html)

<a id="25-diffusion--flow-matching"></a><a id="50-diffusion--flow-matching"></a>

#### Diffusion & Flow Matching

무작위 잡음뿐이던 화면에 ‘파란 의자’가 나타납니다. 모델은 각 단계에서 무엇을 예측할까요?

- **Diffusion & Flow Matching** DDPM은 이미지에 섞인 잡음을 예측해 생성 과정에서 조금씩 걷어냅니다. Flow Matching은 잡음에서 데이터로 이동하는 속도장을 배워 경로를 수치 적분합니다.
- **Conditional Generation** Classifier-free guidance는 설명문을 줬을 때와 주지 않았을 때의 예측 차이를 이용해 ‘파란 의자’라는 조건이 결과에 미치는 영향을 조절합니다.

> **강의** CME296 [잡음 추가와 제거](https://cme296.stanford.edu/slides/spring26-cme296-lecture1.pdf#page=37), [손실 함수 유도](https://cme296.stanford.edu/slides/spring26-cme296-lecture1.pdf#page=75), [분포 사이의 이동](https://cme296.stanford.edu/slides/spring26-cme296-lecture3.pdf#page=10)<br>
> **논문** [DDPM의 확산 과정과 역과정](https://arxiv.org/abs/2006.11239)

<a id="5153이미지-음성과-그래프"></a><a id="2628입력별-모델-선택"></a><a id="26-vision--multimodal-learning"></a><a id="t24-modality-specific-models"></a><a id="13장vision-speech--graphs"></a><a id="13-vision-speech--graphs"></a><a id="51-vision--multimodal-learning"></a>

#### Vision & Multimodal Learning

회의실 사진에서 ‘창가에 의자가 있는 방’을 찾습니다. Transformer에 문장 대신 사진을 넣으려면 무엇을 토큰으로 삼아야 할까요?

- **Vision Transformer** 사진을 패치로 나누고 위치 정보를 더해 토큰으로 처리합니다. 패치의 가로와 세로를 절반씩 줄이면 패치 수는 네 배가 됩니다.
- **Contrastive Learning & CLIP** 사진과 알맞은 설명이 다른 쌍보다 가까워지도록 훈련합니다. ‘창가에 의자가 있는 방’이라는 문장으로 사진을 검색할 수 있습니다.
- **Transfer Learning** 좌석 유형을 분류할 때 특성 추출기를 고정하고 분류기만 훈련한 결과와 전체 모델을 미세조정한 결과를 비교합니다.
- **Temporal Modeling** 프레임 순서를 뒤집으면 입실이 퇴실로 보입니다. 같은 장면이라도 움직임을 구별하려면 시간 순서를 보존해야 합니다.
- **Image Evaluation Metrics** PSNR은 기준 이미지와의 픽셀 오차를, FID는 두 이미지 집합의 특징 분포 차이를 반영합니다. CLIPScore는 이미지와 문장이 얼마나 잘 맞는지를 나타냅니다.

> **강의** CME296 [Vision Transformer](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf#page=82), [이미지와 텍스트의 공동 표현](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf#page=104), [영상의 시간축](https://cme296.stanford.edu/slides/spring26-cme296-lecture8.pdf#page=53), [FID로 이미지 분포 비교하기](https://cme296.stanford.edu/slides/spring26-cme296-lecture7.pdf#page=52)<br>
> **논문** [CLIP의 이미지와 텍스트 대조 학습](https://arxiv.org/abs/2103.00020)<br>
> **예제** PyTorch [이미지 분류 모델의 전이 학습](https://docs.pytorch.org/tutorials/beginner/transfer_learning_tutorial.html)

<a id="27-speech-recognition"></a><a id="52-speech-recognition"></a>

#### Speech Recognition

“내일 세 시 예약”을 “내일 네 시 예약”으로 받아썼습니다. 단어 하나의 오류가 예약 시간을 바꿉니다.

- **Acoustic Features & Transcription** 오디오를 짧은 구간으로 잘라 시간에 따른 주파수 성분을 구합니다. 말하는 속도에 따라 같은 단어가 차지하는 구간 수가 달라집니다.
- **Sequence Alignment** CTC는 같은 전사문을 만드는 여러 정렬의 확률을 합칩니다. 같은 글자가 두 번 이어질 때는 두 글자 사이에 빈 기호가 필요합니다.
- **Word Error Rate (WER)** 삽입, 삭제, 대치 횟수의 합을 정답 단어 수로 나눕니다. 위 예는 네 단어 중 하나가 바뀌어 25%입니다. 날짜와 시각의 정확도도 따로 봅니다.

> **강의** CS224S [단어 오류율과 한계 (2024년 봄)](https://web.stanford.edu/class/cs224s/semesters/2024-spring/lecture-slides/224s.24.lec7.pdf#page=19)<br>
> **강의** Hugging Face [삽입, 삭제와 대치로 오류율 계산하기](https://huggingface.co/learn/audio-course/en/chapter5/evaluation#word-error-rate)

<a id="28-graph-neural-networks"></a><a id="53-graph-neural-networks"></a>

#### Graph Neural Networks

방 두 개의 수용 인원은 같습니다. 복도와 출입구까지 고려하면 어느 방에서 이동하기 더 쉬울까요?

- **Message Passing** 방을 노드로, 방 사이의 통로를 간선으로 둡니다. 각 노드가 이웃의 정보를 모아 표현을 갱신하면 여러 층을 거쳐 멀리 있는 방의 정보도 전달됩니다.
- **Neighborhood Aggregation** 이웃의 특성을 합하면 연결 수의 영향이 남고 평균을 내면 줄어듭니다. 모든 이웃의 값이 1일 때 두 방식이 각각 무엇을 보존하는지 비교합니다.

> **문서** PyTorch Geometric [노드와 간선을 텐서로 표현하기](https://pytorch-geometric.readthedocs.io/en/latest/get_started/introduction.html)<br>
> **강의** CS224W [그래프 신경망의 구조와 표현력](https://web.stanford.edu/class/cs224w/)

<a id="적용-분야"></a>

### 도메인과 모달리티

같은 사진도 제조 현장에서는 균열을, 대여 서비스에서는 반납 상태를 확인하는 데 씁니다. **도메인**은 무엇을 판단하고 어떤 오류를 줄일지 정하는 업무 맥락입니다. **모달리티**는 판단에 쓰는 글, 이미지, 음성 같은 데이터의 형태입니다.

<a id="domains"></a><a id="도메인별-실습"></a>

#### 도메인

- **<a id="소프트웨어-개발"></a>Software Development** 앱을 다시 시작해도 저장한 기록이 남는지 확인합니다.<br>
  [PostgreSQL의 트랜잭션과 저장 결과](https://www.postgresql.org/docs/current/tutorial-transactions.html)
- **<a id="기업-업무"></a>Enterprise Workflows** 구매 요청을 작성할 권한과 발주를 승인할 권한을 구분합니다.<br>
  [MS&E 203의 역할과 결정권 구분](https://www.msande203.com/project/#charter)
- **<a id="의료"></a>Healthcare** 진료 당시 알 수 있던 정보와 나중에 나온 검사 결과를 구분합니다. 문헌을 검색할 때 빠진 근거와 요약할 때 누락된 정보도 따로 살핍니다.<br>
  [CS277 진료 기록의 시간 정보](https://web.stanford.edu/class/cs277/winter2026/assets/lectures/L16.pdf#page=15), [의료 문서 요약 평가](https://web.stanford.edu/class/cs277/winter2026/assets/lectures/L5.pdf#page=16)
- **<a id="과학-연구"></a>Scientific Research** 가설과 실험 조건, 관측값을 연결해 결론의 근거를 추적합니다.<br>
  [The AI Scientist의 가설 생성과 실험 과정](https://arxiv.org/pdf/2408.06292v1#page=3)
- **<a id="로보틱스"></a>Robotics** 관절의 움직임이 로봇의 위치와 속도를 어떻게 바꾸는지 살핍니다. 이동 명령을 보냈더라도 센서로 확인한 속도는 목표와 다를 수 있습니다.<br>
  [CS223A 로봇의 운동과 제어 (과제는 수강생용)](https://cs.stanford.edu/group/manips/teaching/cs223a/)
- **<a id="교육"></a>Education** AI가 도울 수 있는 일과 학습자가 스스로 설명해야 하는 내용을 구별합니다.<br>
  [Stanford의 AI 활용 과제 설계](https://teachingcommons.stanford.edu/teaching-guides/artificial-intelligence-teaching-guide/integrating-ai-assignments)
- **<a id="금융"></a>Finance** 문서마다 금액의 단위와 기준 기간이 일치하는지 확인한 뒤 계산합니다.<br>
  [CS224N 학생 프로젝트의 재무 질의응답 (2024년 봄)](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1246/final-reports/256942674.pdf#page=2)
- **<a id="법률"></a>Law** 인용한 판례가 실제로 존재하는지, 해당 구절이 주장을 뒷받침하는지 살핍니다.<br>
  [Stanford Law School의 Harvey 활용 법률 조사 안내](https://ailearninghub.law.stanford.edu/harvey-ai-at-sls/legal-research/)
- **<a id="제조"></a>Manufacturing** 놓친 결함으로 인한 손실과 정상 제품을 다시 검사하는 비용을 비교합니다.<br>
  [CS230 학생 프로젝트의 제조 결함 탐지 (2019년 가을)](https://cs230.stanford.edu/projects_fall_2019/reports/26251851.pdf#page=1)
- **<a id="기타-산업"></a>Other Industries** 현장 담당자가 최근에 처리한 일에서 반복되는 판단과 예외를 찾습니다.<br>
  [MS&E 203의 업무 단계별 평가 양식](https://www.msande203.com/assets/lecture-03/eval-workflow-card.pdf#page=1)

<a id="modalities"></a><a id="모달리티별-실습"></a>

#### 모달리티

- **<a id="언어"></a>Text** 같은 문장도 문자, 바이트, 토큰 중 무엇을 세느냐에 따라 길이가 달라집니다.<br>
  [CS336 바이트와 토큰화](https://cs336.stanford.edu/lectures/?trace=lecture_01)
- **<a id="이미지"></a>Images** 픽셀을 패치로 묶고 각 패치의 위치를 표현합니다.<br>
  [CME296 이미지 패치와 Vision Transformer](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf#page=82)
- **<a id="영상"></a>Video** 프레임 사이에서 같은 물체가 어떻게 움직이는지 추적합니다.<br>
  [CME296 영상에서 시간축을 표현하는 방법](https://cme296.stanford.edu/slides/spring26-cme296-lecture8.pdf#page=53)
- **<a id="음성"></a>Speech** 단어 오류율이 같아도 사람 이름이나 수량을 잘못 받아쓰면 결과가 달라집니다.<br>
  [CS224S 단어 오류율의 한계 (2024년 봄)](https://web.stanford.edu/class/cs224s/semesters/2024-spring/lecture-slides/224s.24.lec7.pdf#page=19)
- **<a id="멀티모달"></a>Multimodal Data** 이미지와 설명문을 같은 벡터 공간에 놓고 어떤 문장이 사진과 어울리는지 비교합니다.<br>
  [CLIP의 이미지와 텍스트 대조 학습](https://arxiv.org/abs/2103.00020)
- **<a id="그래프"></a>Graphs** 사람과 회의실을 노드로, 예약 관계를 간선으로 표현합니다.<br>
  [PyTorch Geometric의 노드와 간선 표현](https://pytorch-geometric.readthedocs.io/en/latest/get_started/introduction.html)
- **<a id="공간-데이터"></a>Spatial Data** 서로 다른 위치에서 찍은 두 사진에서 같은 점을 찾으면 삼각측량으로 깊이를 추정할 수 있습니다.<br>
  [CS231A 카메라의 투영 원리](https://web.stanford.edu/class/cs231a/lectures_2025/lecture2_camera_models.pdf#page=11), [두 시점의 삼각측량 과제](https://web.stanford.edu/class/cs231a/hw_2025_spring/ps2.pdf#page=6)

<a id="강의와-도서"></a>

## 5. 강의와 도서

<a id="llm에서-소프트웨어까지"></a><a id="같은-기술을-다루는-stanford-강의와-과제"></a><a id="기술별-stanford-강의와-과제"></a>

### Stanford 강좌 비교

언어 모델을 만드는 과정에서 CS336과 CS224N은 Transformer를 함께 다룹니다. CS336은 훈련 시스템까지 구현하고, CS224N은 언어의 표현과 응용으로 범위를 넓힙니다. CS329Z는 이미 훈련된 모델이 도구를 쓰고 작업을 끝내는 과정에 집중합니다.

| 기술 | 강좌별 범위 |
| --- | --- |
| Transformer | **[CS224N](#course-cs224n)** 작은 GPT의 일부 모듈 구현<br>**[CS336](#course-cs336)** Attention부터 옵티마이저와 훈련 루프까지 구현<br>**[CS312](#course-cs312)** 같은 토큰 예산에서 Transformer와 RNN의 손실 비교 |
| 모델 조정 | **[CS224N](#course-cs224n)** 입력 예시와 미세조정의 차이<br>**[CS329X](#course-cs329x)** 이메일 개인화에 프롬프트와 세 가지 훈련 방식 적용<br>**[CS336](#course-cs336)** 수학 문제에서 GRPO와 정답 풀이만 쓰는 RFT 비교 |
| 훈련과 추론 | **[CS336](#course-cs336)** 역전파와 GPU 통신을 겹치는 분산 훈련 구현<br>**[CS349D](#course-cs349d)** 연속 배치와 캐시를 결합한 추론 엔진 설계안<br>**[CS349E](#course-cs349e)** 입력 처리와 생성 분리, 텐서 병렬화 과제 목록 |
| 연산 비용 | **[CS336](#course-cs336)** 같은 연산 예산에서 손실이 가장 작은 모델 크기 추정<br>**[MS&E 319](#course-mse319)** 서비스 기간의 추론까지 포함한 총연산량 계산 |
| 문서 검색 | **[CS124](#course-cs124)** TF-IDF와 벡터 검색 비교<br>**[CS329Z](#course-cs329z)** 역색인과 BM25로 이메일 검색 구현<br>**[CS145](#course-cs145)** 키워드와 벡터 검색 순위 결합 및 성능 측정 (선택 프로젝트) |
| RAG | **[CS224G](#course-cs224g)** 검색이 필요한 질문의 구분<br>**[CS329Z](#course-cs329z)** 두 이메일의 단서를 연결한 답변 생성<br>**[CS224V](#course-cs224v)** 검색 누락과 추론 오류 분석 |
| 에이전트 | **[CS224G](#course-cs224g)** 코드가 순서를 정하는 워크플로 사례<br>**[CS329Z](#course-cs329z)** 모델이 도구를 고르는 실행 루프와 사용자 승인 구현 |
| 소프트웨어 개발 | **[CS193V](#course-cs193v)** 웹 앱 배포와 API 키 관리<br>**[CS146S](#course-cs146s)** 코딩 에이전트의 실행 기록 분석과 작업 비용 절감 |
| 평가 | **[CS329Z](#course-cs329z)** 작업의 성공 여부를 판정하는 채점기 구현<br>**[CS321M](#course-cs321m)** 벤치마크 점수로 뒷받침할 수 있는 주장의 범위 분석 |
| 제품 검증 | **[CS147](#course-cs147)** 관찰과 인터뷰로 사용자 요구 파악<br>**[CS224G](#course-cs224g)** 작동하는 앱 시연과 코드 제출<br>**[MS&E 203](#course-mse203)** 실패 사례와 비용에 근거한 출시 판단 |
| 이미지 생성 | **[CME296](#course-cme296)** 확산 모델이 잡음을 더하고 제거하는 원리<br>**[CS231n](#course-cs231n)** DDPM으로 이미지 생성 |

<a id="학습-자료"></a><a id="learning-materials"></a><a id="강의와-참고-자료"></a><a id="참고-자료"></a><a id="강의와-원문"></a><a id="주제별-수업-예시"></a><a id="stanford-강의-자료"></a><a id="stanford-강의자료와-과제-원문"></a>

### Stanford 강좌

#### 모델의 원리와 훈련

<a id="course-cme295"></a>**[CME295 Transformers and Large Language Models](https://cme295.stanford.edu/)** 2026년 가을<br>
Transformer의 원리에서 미세조정, 에이전트, 평가까지 다루는 강의입니다. 별도 과제는 없습니다.

> **개요** [Transformer에서 에이전트와 평가까지](https://cme295.stanford.edu/syllabus)<br>
> **강의** [다음 토큰 예측](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf#page=12), [LoRA](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf#page=53), [화면 조작](https://cme295.stanford.edu/slides/fall26-cme295-lecture6.pdf#page=146)<br>
> **관련 주제** [Transformer](#transformers--decoding), [LoRA](#fine-tuning--lora), [화면 조작](#coding--computer-use), [예측과 생성](#prediction--generation)

<a id="course-cs224n"></a>**[CS224N Natural Language Processing with Deep Learning](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/)** 2026년 겨울<br>
Word2Vec과 Self-Attention을 수식으로 풀고 작은 GPT의 일부를 구현해 훈련합니다.

> **강의** [역전파](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture03-neuralnets.pdf#page=56), [Self-Attention](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture05-transformers.pdf#page=42), [In-Context Learning](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture07-pretraining.pdf#page=46), [프롬프트와 미세조정](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture09-peft.pdf#page=23), [LoRA](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture09-peft.pdf#page=46), [RLHF](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture08-posttraining.pdf#page=35), [지식 증류](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture10-rag-agents.pdf#page=9)<br>
> **응용** [검색 성능과 답변 정확도](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture10-rag-agents.pdf#page=24), [추론 시 연산량과 답 선택](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture13-reasoning-part2.pdf#page=57)<br>
> **과제** [Word2Vec](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/assignments_w26/a2.pdf), [softmax의 기울기](https://web.stanford.edu/class/cs224n/assignments_w26/a2.pdf#page=2), [과제 3 전체](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/assignments_w26/a3.pdf), [GPT 구현](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/assignments_w26/a3.pdf#page=5), [시작 코드 ZIP](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/assignments_w26/a3.zip)<br>
> **관련 주제** [임베딩](#tokenization--embeddings), [Attention](#transformers--decoding), [미세조정](#fine-tuning--lora), [RAG](#retrieval-augmented-generation)

<a id="course-cs336"></a>**[CS336 Language Modeling from Scratch](https://cs336.stanford.edu/)** 2026년 봄<br>
토크나이저와 Transformer를 구현하고 분산 훈련, 데이터 정제와 GRPO를 실험합니다.

> **강의** [선수지식](https://cs336.stanford.edu/#content), [강의 일정](https://cs336.stanford.edu/#schedule), [강의 영상](https://www.youtube.com/playlist?list=PLoROMvodv4rMqXOcazWaTUHhq-yembLCV), [Dan Fu 초청 강연](https://www.youtube.com/watch?v=9EEm4iMAF5s), [다섯 과제와 연산 환경](https://cs336.stanford.edu/#coursework)<br>
> **모델** [토큰화](https://cs336.stanford.edu/lectures/?trace=lecture_01), [텐서와 연산량](https://cs336.stanford.edu/lectures/?trace=lecture_02), [Transformer](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_03.pdf), [MoE](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_04.pdf)<br>
> **시스템** [GPU와 TPU](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_05.pdf), [Triton](https://cs336.stanford.edu/lectures/?trace=lecture_06), [병렬 훈련](https://cs336.stanford.edu/lectures/?trace=lecture_07), [데이터와 텐서 분할](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_08.pdf)<br>
> **연산 예산** [Scaling Laws](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_09.pdf), [추론](https://cs336.stanford.edu/lectures/?trace=lecture_10), [훈련 규모 추정](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_11.pdf), [모델 평가](https://cs336.stanford.edu/lectures/?trace=lecture_12)<br>
> **훈련** [데이터 출처](https://cs336.stanford.edu/lectures/?trace=lecture_13), [정제와 혼합](https://cs336.stanford.edu/lectures/?trace=lecture_14), [SFT와 RLHF](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_15.pdf), [검증 가능한 보상](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_16.pdf), [멀티모달 정렬](https://cs336.stanford.edu/lectures/?trace=lecture_17)<br>
> **과제 1** [BPE와 인과적 Attention](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf), [코드와 테스트](https://github.com/stanford-cs336/assignment1-basics/tree/a158843b20107949f1a8d7df1b05cd33b9166712)<br>
> **과제 2** [FlashAttention과 분산 훈련](https://github.com/stanford-cs336/assignment2-systems/blob/14e12255ce2f3ef010da1acd844be8aeceaf542d/cs336_assignment2_systems.pdf), [코드와 테스트](https://github.com/stanford-cs336/assignment2-systems/tree/14e12255ce2f3ef010da1acd844be8aeceaf542d)<br>
> **과제 3** [IsoFLOPs](https://github.com/stanford-cs336/assignment3-scaling/blob/236f42ede1beb586a22ef5574affb6dc7086ba37/cs336_assignment3_scaling.pdf), [합성 데이터](https://github.com/stanford-cs336/assignment3-scaling/blob/236f42ede1beb586a22ef5574affb6dc7086ba37/data/isoflops_curves.json), [코드](https://github.com/stanford-cs336/assignment3-scaling/tree/236f42ede1beb586a22ef5574affb6dc7086ba37), [수강생용 API 없이 보는 방법](https://github.com/stanford-cs336/assignment3-scaling/blob/236f42ede1beb586a22ef5574affb6dc7086ba37/README.md#for-non-students)<br>
> **과제 4** [중복 문서 제거와 검증 손실](https://github.com/stanford-cs336/assignment4-data/blob/0555bea66369872d912652debf10b115ca0688c8/cs336_assignment4_data.pdf), [코드와 테스트](https://github.com/stanford-cs336/assignment4-data/tree/0555bea66369872d912652debf10b115ca0688c8)<br>
> **과제 5** [GRPO와 RFT](https://github.com/stanford-cs336/assignment5-alignment/blob/9aacb4882de65e4788fe0842709bc19386f89ada/cs336_spring2026_assignment5_alignment.pdf), [코드와 테스트](https://github.com/stanford-cs336/assignment5-alignment/tree/9aacb4882de65e4788fe0842709bc19386f89ada), [선택 보충편 SFT와 DPO](https://github.com/stanford-cs336/assignment5-alignment/blob/9aacb4882de65e4788fe0842709bc19386f89ada/cs336_spring2026_assignment5_supplement_safety_rlhf.pdf)<br>
> **실행 환경** 작은 입력의 동작 확인에는 CPU를 쓸 수 있습니다. 커널과 훈련 성능을 측정하려면 GPU가 필요합니다.<br>
> **관련 주제** [토큰화](#tokenization--embeddings), [모델 구조](#transformers--decoding), [데이터](#training-data), [훈련 예산](#pretraining--scaling-laws), [사후훈련](#reinforcement-learning-with-verifiable-rewards), [GPU 성능](#gpu-performance), [분산 훈련](#distributed-training)

<a id="course-cs525"></a>**[CS525 Training Data for AI](https://ludwigschmidt.github.io/cs525-winter2026-website/)** 2026년 겨울<br>
프로젝트에서 훈련 데이터의 출처와 선별 기준을 정하고 데이터셋의 품질을 평가합니다.

> **읽을거리** [사전훈련 자료 선별](https://ludwigschmidt.github.io/cs525-winter2026-website/#lec06), [지시문, 선호 쌍, 합성 데이터](https://ludwigschmidt.github.io/cs525-winter2026-website/#lec08), [개인 또는 팀 프로젝트](https://ludwigschmidt.github.io/cs525-winter2026-website/#project)<br>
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
검색과 워크플로 설계 사례를 살펴보고 팀 프로젝트에서 작동하는 앱을 시연합니다.

> **강의** [문맥 설계와 검색](https://web.stanford.edu/class/cs224g/schedule.html), [문맥 구성](https://web.stanford.edu/class/cs224g/lectures/CS%20224G%202026%20Lecture%205%20-%20Context%20Engineering.pdf#page=12), [검색 여부 판단](https://web.stanford.edu/class/cs224g/lectures/CS%20224G%202026%20Lecture%205%20-%20Context%20Engineering.pdf#page=18), [워크플로 패턴](https://web.stanford.edu/class/cs224g/lectures/CS%20224G%202026%20Lecture%207%20-%20Agent%20Orchestration%20&%20Workflow%20Design.pdf#page=20)<br>
> **프로젝트** [팀 프로젝트](https://web.stanford.edu/class/cs224g/projects.html), [SQL 에이전트 오류 복구 (Python 3.12, 유료 API)](https://github.com/LeonieFreisinger/pydanticai-base-agent#modelretry-in-action)<br>
> **관련 주제** [문맥 설계](#prompt--context-engineering), [RAG](#retrieval-augmented-generation), [제품 검증](#product-validation)

<a id="course-cs329z"></a>**[CS329Z Engineering AI Agents](https://cs329z.stanford.edu/)** 2026년 가을<br>
이메일을 검색하고 도구를 고르는 에이전트와 채점기를 만들고 학기 프로젝트를 병행합니다.

> **개요** [공식 수강 안내](https://cs329z.stanford.edu/logistics.html#logistics), [강의 일정](https://cs329z.stanford.edu/#schedule), [The LLM Stack](https://web.stanford.edu/class/cs329z/slides/lecture02.pdf#page=2), [실행 흐름과 제어권](https://web.stanford.edu/class/cs329z/slides/lecture05.pdf#page=14)<br>
> **도구** [에이전트와 워크플로](https://web.stanford.edu/class/cs329z/slides/lecture01.pdf), [문맥과 지시문](https://web.stanford.edu/class/cs329z/slides/lecture02.pdf#page=162), [함수 호출](https://web.stanford.edu/class/cs329z/slides/lecture04.pdf#page=50), [작업 분해](https://web.stanford.edu/class/cs329z/slides/lecture06.pdf#page=15), [DSPy와 LangGraph](https://web.stanford.edu/class/cs329z/slides/lecture05.pdf)<br>
> **검색** [문서 분할](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=24), [BM25](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=41), [검색 지표](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=45), [순위 결합](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=49), [재순위화](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=50), [RAG 실패](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=63)<br>
> **기억과 협업** [메모리 계층](https://web.stanford.edu/class/cs329z/slides/lecture07.pdf#page=42), [기억 갱신](https://web.stanford.edu/class/cs329z/slides/lecture07.pdf#page=57), [제어권 전달](https://web.stanford.edu/class/cs329z/slides/lecture08.pdf#page=36), [작업 대장](https://web.stanford.edu/class/cs329z/slides/lecture08.pdf#page=53), [실패 사례](https://web.stanford.edu/class/cs329z/slides/lecture08.pdf#page=69)<br>
> **실행 환경** [도구와 문맥 관리](https://web.stanford.edu/class/cs329z/slides/lecture05.pdf#page=81), [코딩 도구의 효과 비교](https://web.stanford.edu/class/cs329z/slides/lecture18.pdf#page=62), [실행 궤적](https://web.stanford.edu/class/cs329z/slides/lecture11.pdf#page=14), [과적합과 전이](https://web.stanford.edu/class/cs329z/slides/lecture11.pdf#page=69)<br>
> **행동 개선** [MIPROv2](https://web.stanford.edu/class/cs329z/slides/lecture09.pdf#page=43), [GEPA](https://web.stanford.edu/class/cs329z/slides/lecture09.pdf#page=65), [훈련 데이터](https://web.stanford.edu/class/cs329z/slides/lecture11.pdf#page=12), [온폴리시 증류](https://web.stanford.edu/class/cs329z/slides/lecture09.pdf#page=96)<br>
> **평가** [Terminal-Bench](https://web.stanford.edu/class/cs329z/slides/lecture10.pdf), [평가 데이터 선별](https://web.stanford.edu/class/cs329z/slides/lecture12.pdf), [종료 조건과 채점 기준](https://web.stanford.edu/class/cs329z/slides/lecture13.pdf), [LLM 채점](https://web.stanford.edu/class/cs329z/slides/lecture15.pdf#page=20), [반복 실행](https://web.stanford.edu/class/cs329z/slides/lecture15.pdf#page=85)<br>
> **안전과 자율성** [개인정보 접근](https://web.stanford.edu/class/cs329z/slides/lecture17.pdf#page=24), [완료 보고 검증](https://web.stanford.edu/class/cs329z/slides/lecture17.pdf#page=28), [선제적 에이전트](https://web.stanford.edu/class/cs329z/slides/lecture19.pdf#page=6), [개입 시점](https://web.stanford.edu/class/cs329z/slides/lecture19.pdf#page=27)<br>
> **코딩과 사례** [코딩 에이전트](https://web.stanford.edu/class/cs329z/slides/lecture18.pdf#page=7), [Andrew Ng 대담](https://youtu.be/aDHf1r6ZZRA), [SWE-bench 강연](https://youtu.be/heiGKFgvJvk), [SWE-agent의 인터페이스](https://arxiv.org/html/2405.15793v3#S3), [개인 에이전트의 사용자 모델](https://arxiv.org/abs/2505.10831)<br>
> **HW1** [이메일 검색과 도구 호출](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf), [기본 테스트](https://github.com/cs329z/assignment1-harness/tree/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3), [HW1 코드](https://github.com/cs329z/assignment1-harness)<br>
> **HW2** [평가할 과업과 채점기 설계](https://github.com/cs329z/assignment2-evals/blob/3a649d8da0dc6cb0422e6ce7ce7068c3b98be1db/cs329z_assignment2_evaluation.pdf), [Harbor 예제](https://github.com/cs329z/assignment2-evals/tree/3a649d8da0dc6cb0422e6ce7ce7068c3b98be1db), [HW2 코드](https://github.com/cs329z/assignment2-evals)<br>
> **프로젝트** [학기 프로젝트 요구사항과 평가](https://cs329z.stanford.edu/project.html)<br>
> **선수 지식과 실행 환경** CS224N 수준의 자연어 처리 지식이 필요합니다. HW1 기본 테스트에는 Python 3.11 이상과 uv를, HW2에는 Docker를 씁니다. 모델을 호출할 때는 API 키와 사용료가 필요할 수 있습니다.<br>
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
코딩 에이전트의 실행 기록으로 작업 비용을 비교하고 MCP 서버와 스킬을 만듭니다.

> **강의** [실행 루프](https://docs.google.com/presentation/d/1uztIhjHAG6O_9QOD1N_3wdhwhABml1fANXEN2dGwdbg/edit?slide=id.g3fbab219d52_1_197), [명세와 구현 계획](https://docs.google.com/presentation/d/17brqoQQZHF3K82WgYaV6urAV3Q7iIwyGUBYRvSuY8QY/edit?slide=id.h8766fb37d0b6212_0_52), [MCP](https://docs.google.com/presentation/d/1q2cB1a7P4XsR0UJqE0RmtZFeggNOLdPaSnOpbBVewHA/edit?slide=id.g37c3ca004c0_0_59), [스킬](https://docs.google.com/presentation/d/15bPu5c-i8D8McTh6l7SpUPk2n9M_Y-CdDQLfyzL8RD8/edit?slide=id.h48aec0a86415878f_1_1), [SKILL.md 명세](https://agentskills.io/specification#skill-md-format)<br>
> **저장소** [저장소 지침](https://docs.google.com/presentation/d/152VaUifBKH4T6hxd6fCKKM9kJTSAuBmkF8zSYwuTYAo/edit?slide=id.h6715fc2d5e862835_0_82), [훅](https://docs.google.com/presentation/d/152VaUifBKH4T6hxd6fCKKM9kJTSAuBmkF8zSYwuTYAo/edit?slide=id.h6715fc2d5e862835_0_9), [준비 상태 점검표](https://docs.google.com/presentation/d/1yCxocmUrGIN7IrC42WB6NW08PtYYFLe1ombDj3Ay6_8/edit?slide=id.g3bacb5504e2_0_150), [코드 리뷰](https://docs.google.com/presentation/d/1u8WYtFj0O9yc4H4JX9D4URYKhDzvrAGKLzn38DXSrak/edit?slide=id.h2f81cb6bb4e53723_1_34)<br>
> **자동화** [백그라운드 실행](https://docs.google.com/presentation/d/1R8Pr3RNAFQiw8mHKbXopOhxi_h9zuEeUKrJkxCZ5Fio/edit?slide=id.h5bfafc6bcb277c25_0_12), [Software Factory의 조건](https://docs.google.com/presentation/d/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/edit?slide=id.ns_rdy), [사람의 역할](https://docs.google.com/presentation/d/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/edit?slide=id.h2688b3df2ca2847d_0_200), [개발 비용과 처리 시간](https://docs.google.com/presentation/d/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/edit?slide=id.ns_metr), [개발 비용 강의 PDF](https://docs.google.com/presentation/d/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/export/pdf#page=14)<br>
> **개발 도구** [과제 환경 설정](https://github.com/mihail911/modern-software-dev-assignments#repo-setup), [작업 기록 분석](https://github.com/mihail911/modern-software-dev-assignments/blob/f4f9d18834e1cd2f6d011c8931cf2ad50bcb0079/week1/assignment.md), [MCP 서버](https://github.com/mihail911/modern-software-dev-assignments/blob/f4f9d18834e1cd2f6d011c8931cf2ad50bcb0079/week2/assignment.md), [스킬](https://github.com/mihail911/modern-software-dev-assignments/blob/f4f9d18834e1cd2f6d011c8931cf2ad50bcb0079/week3/assignment.md)<br>
> **저장소 관리와 비용 분석** [저장소 지침 작성](https://github.com/mihail911/modern-software-dev-assignments/blob/df18839a8174ca57edad89c03948bd295459c9c0/week4/assignment.md), [세 저장소 비교](https://github.com/mihail911/modern-software-dev-assignments/blob/df18839a8174ca57edad89c03948bd295459c9c0/week5/assignment.md), [장애 해결 비용 최적화](https://github.com/mihail911/modern-software-dev-assignments/blob/f4f9d18834e1cd2f6d011c8931cf2ad50bcb0079/week6/assignment.md)<br>
> **선수 지식과 실행 환경** CS111과 CS161 수준의 경험을 전제로 합니다. 과제에 따라 Claude Code, OAuth 설정, Droid CLI가 필요하며 모델 호출 비용이 들 수 있습니다.<br>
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
- **Architecture & Scaling** [Attention Is All You Need](https://arxiv.org/abs/1706.03762), [Chinchilla](https://arxiv.org/abs/2203.15556), [Transformer Explainer](https://poloclub.github.io/transformer-explainer/)
- **Tokens & Representations** [토큰 인코딩](https://huggingface.co/learn/llm-course/en/chapter2/4#encoding), [디코딩 전략](https://huggingface.co/docs/transformers/en/generation_strategies#basic-decoding-methods), [토큰 생성](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models/blob/main/chapter01/Chapter%201%20-%20Introduction%20to%20Language%20Models.ipynb), [층별 표현](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models/blob/main/chapter03/Chapter%203%20-%20Looking%20Inside%20LLMs.ipynb)
- **Post-Training** [DPO](https://arxiv.org/abs/2305.18290), [QLoRA](https://arxiv.org/abs/2305.14314), [SFT 데이터](https://huggingface.co/docs/trl/en/sft_trainer#expected-dataset-type-and-format), [LoRA 설정](https://huggingface.co/docs/peft/en/quicktour#peft-configuration-and-model), [DPO 선호 쌍](https://huggingface.co/docs/trl/en/dpo_trainer#expected-dataset-type-and-format), [GRPO의 상대적 보상](https://huggingface.co/docs/trl/en/grpo_trainer#computing-the-advantage)
- **Images** [DDPM](https://arxiv.org/abs/2006.11239), [CLIP](https://arxiv.org/abs/2103.00020), [Diffusers 훈련](https://huggingface.co/docs/diffusers/en/tutorials/basic_training), [PyTorch 전이 학습](https://docs.pytorch.org/tutorials/beginner/transfer_learning_tutorial.html)
- **Speech & Graphs** [음성 인식 오류율](https://huggingface.co/learn/audio-course/en/chapter5/evaluation#word-error-rate), [PyTorch Geometric](https://pytorch-geometric.readthedocs.io/en/latest/get_started/introduction.html)

#### 시스템과 소프트웨어 개발

- **GPU** [FlashAttention](https://arxiv.org/abs/2205.14135), [PyTorch DDP](https://docs.pytorch.org/tutorials/intermediate/ddp_tutorial.html#basic-use-case), [Kubernetes GPU 배정](https://kubernetes.io/docs/tasks/manage-gpus/scheduling-gpus/#manage-clusters-with-different-types-of-gpus)
- **Model Compression** [양자화 원리](https://huggingface.co/docs/transformers/quantization/concept_guide), [bitsandbytes](https://huggingface.co/docs/transformers/en/quantization/bitsandbytes), [지식 증류](https://docs.pytorch.org/tutorials/beginner/knowledge_distillation_tutorial.html#knowledge-distillation-run)
- **Inference Serving** [PagedAttention](https://arxiv.org/abs/2309.06180), [vLLM 추론 서버](https://docs.vllm.ai/en/latest/getting_started/quickstart/#online-serving), [vLLM 부하 측정](https://docs.vllm.ai/en/latest/cli/bench/serve/)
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
- **Evaluation & Optimization** [HELM](https://arxiv.org/abs/2211.09110), [MT-Bench](https://arxiv.org/abs/2306.05685), [GEPA](https://arxiv.org/abs/2507.19457), [DSPy 최적화](https://dspy.ai/current/tutorials/gepa_ai_program/), [Anthropic 채점기 선택](https://www.anthropic.com/research/demystifying-evals-for-ai-agents#types-of-graders-for-agents)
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
