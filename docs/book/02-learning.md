# 2부 모델이 배우는 원리

표본에서 패턴을 추정하고 오차를 줄이는 과정을 다룹니다. 정답이 한 번의 선택으로 정해지지 않는 문제에서는 상태와 행동을 함께 봅니다.

비율과 일차식을 다룰 수 있으면 5장에서 시작할 수 있습니다. 7장에서 기울기를 직접 구할 때는 미분을 사용합니다.

<a id="ch05"></a>

## 5장 확률, 관측과 불확실성

불량 경보가 울렸습니다. 실제 불량을 잘 잡는 검사기라도 불량품이 드물면 경보 대부분이 오탐일 수 있습니다. 조건부확률에서 분모가 바뀌는 순간을 짚습니다.

P(경보 | 불량)은 불량품 중 경보가 울린 비율입니다. P(불량 | 경보)는 경보가 울린 제품 중 실제로 불량인 비율입니다. 두 비율의 분자에는 똑같은 제품이 들어가지만 분모는 달라집니다.

- <a id="s5-1"></a>**[5.1 조건부확률과 베이즈 규칙](../foundations/F1-ai-computational/F1.1-mathematics-statistics.md#tech-probability)**<br>
  관측 조건이 바뀔 때 분모가 어떻게 달라지는지 확인하고 사전확률을 갱신합니다. [CS229 확률 보충 노트 3.5절](https://cs229.stanford.edu/section/cs229-prob.pdf#page=8)

- <a id="s5-2"></a>**[5.2 불확실한 관측에서 추론하기](../foundations/F1-ai-computational/F1.2-algorithms-artificial-intelligence.md#tech-knowledge-logic)**<br>
  가능한 가설과 그 제약을 적고 관측 후 각 가설의 확률이 어떻게 바뀌는지 계산합니다.

- <a id="s5-3"></a>**[5.3 표본 정확도와 신뢰구간](../foundations/F1-ai-computational/F1.1-mathematics-statistics.md#tech-statistics)**<br>
  표본 정확도와 신뢰구간을 구하고, 평가 문항 수가 달라질 때 추정의 불확실성을 비교합니다.<br>
  **연습**　두 평가에서 각각 10개 중 8개, 100개 중 80개를 맞혔습니다. 독립 표본이라면 어느 쪽의 Wilson 95% 신뢰구간이 더 좁을까요?

- <a id="s5-4"></a>**[5.4 교차엔트로피와 KL 발산](../foundations/F1-ai-computational/F1.1-mathematics-statistics.md#tech-information-theory)**<br>
  정답 토큰에 준 확률을 교차엔트로피로 바꾸고, 두 예측 분포의 차이를 KL 발산으로 계산합니다.

<details>
<summary>세부 연습 풀이</summary>

- **5.3**　정확도는 모두 80%입니다. 95% 신뢰구간은 10문항에서 약 49%부터 94%까지, 100문항에서 약 71%부터 87%까지입니다. 100문항일 때 더 좁습니다.

</details>

<a id="q05"></a>

**확인 문제**　제품 1,000개 중 불량 10개에서 9건, 정상 990개에서 11건의 경보가 울렸습니다. 불량 검출률과 경보가 실제 불량일 확률을 각각 구하세요.

<details>
<summary>풀이</summary>

검출률은 9/10으로 90%입니다. 경보 20건 중 실제 불량은 9건이므로 두 번째 값은 45%입니다.

</details>

<a id="ch06"></a>

## 6장 회귀, 분류와 모델 선택

같은 배송 기록으로 지연 시간도, 지각 여부도 예측할 수 있습니다. 목표값의 형태를 정한 뒤 검증 데이터로 모델을 비교합니다. 비율의 해석은 [5장](#ch05)에서 다룹니다.

지연 시간을 분 단위로 예측하면 회귀 문제이고, 약속한 시각을 넘길지 구분하면 분류 문제입니다. 훈련 데이터로 모델의 파라미터를 맞추고 검증 데이터로 후보를 고릅니다. 이때 사용한 검증 점수에는 이미 선택의 영향이 들어 있습니다.

- <a id="s6-1"></a>**[6.1 벡터와 행렬](../foundations/F1-ai-computational/F1.1-mathematics-statistics.md#tech-linear-algebra)**<br>
  단어를 벡터로 나타내고 입력 행렬과 가중치의 곱으로 배치 전체의 예측 점수를 계산합니다.<br>
  **연습**　두 입력이 (1, 2)와 (0, 3)이고 가중치는 (2, −1)입니다. 절편 없이 두 점수를 계산하고 행렬 곱의 출력 크기를 쓰세요.

- <a id="s6-2"></a>**[6.2 회귀와 분류](../foundations/F1-ai-computational/F1.5-statistical-learning.md#regression-classification)**<br>
  예측할 값이 소요 시간인지, 지연 여부인지에 맞춰 선형회귀와 로지스틱 회귀의 출력을 해석합니다.<br>
  **연습**　예정 시간이 30분, 실제 소요 시간이 38분입니다. 지연 시간과 지연 여부를 정답 열에 각각 어떻게 쓸까요?

- <a id="s6-3"></a>**[6.3 정규화와 모델 선택](../foundations/F1-ai-computational/F1.5-statistical-learning.md#model-selection)**<br>
  훈련 오차와 검증 오차를 비교해 특성 수와 정규화 강도를 고릅니다.

- <a id="s6-4"></a>**[6.4 결정 트리와 앙상블](../foundations/F1-ai-computational/F1.5-statistical-learning.md#tree-ensembles)**<br>
  특성 하나로 표본을 분할하고 여러 트리의 예측을 합칠 때 결과가 어떻게 달라지는지 봅니다.<br>
  **연습**　세 트리가 지연 확률을 0.51, 0.51, 0.03으로 예측했습니다. 기준이 0.5일 때 다수결과 평균 확률의 판단은 같을까요?

- <a id="s6-5"></a>**[6.5 군집화와 차원 축소](../foundations/F1-ai-computational/F1.5-statistical-learning.md#clustering-pca)**<br>
  K-means로 표본을 묶는 일과 PCA로 변동을 보존하는 축을 찾는 일을 구분합니다.<br>
  **연습**　점 0, 2, 8, 10을 앞뒤 두 개씩 묶었습니다. 두 군집의 중심을 구하세요. PCA의 첫 주성분도 두 중심을 반환할까요?

<details>
<summary>세부 연습 풀이</summary>

- **6.1**　점수는 0과 −3입니다. 2×2 입력에 2×1 가중치를 곱하면 2×1 출력이 됩니다.
- **6.2**　지연 시간은 8분, 지연 여부는 1입니다. 전자는 회귀, 후자는 이진 분류의 정답입니다.
- **6.4**　다수결은 2대 1로 지연입니다. 평균은 0.35여서 정상으로 분류합니다.
- **6.5**　중심은 1과 9입니다. 첫 주성분은 변동이 가장 큰 방향 하나를 나타냅니다.

</details>

<a id="q06"></a>

**확인 문제**　같은 데이터에서 A의 훈련 오차는 2분, 검증 오차는 9분입니다. B는 각각 4분과 6분입니다. 새 주문의 지연 시간을 예측할 모델을 고르고, 최종 평가에 남겨 둘 자료를 정하세요.

<details>
<summary>풀이</summary>

검증 오차가 작은 B를 고릅니다. 모델 선택에 사용하지 않은 이후 기간의 주문으로 최종 오차를 측정합니다. 예측 시점에 없던 실제 도착 시각은 입력에서 뺍니다.

</details>

<a id="ch07"></a>

## 7장 신경망의 계산과 최적화

입력과 가중치를 곱해 예측한 뒤 손실을 거꾸로 따라가며 기울기를 구합니다. [6장](#ch06)의 벡터와 행렬 곱, 일변수 미분을 알면 작은 신경망도 손으로 검산할 수 있습니다.

순전파는 입력에서 예측과 손실까지 값을 계산합니다. 역전파는 그 계산을 거꾸로 따라가며 각 가중치가 손실에 미치는 영향을 구합니다. 기울기가 음수인 지점에서 가중치를 조금 늘리면 손실이 줄어듭니다. 한 번에 너무 크게 움직이면 최솟값을 지나칠 수 있습니다.

- <a id="s7-1"></a>**[7.1 배치, 토큰, 특성 축을 읽는 법](../foundations/F1-ai-computational/F1.3-machine-learning-neural-foundations.md#tensor-axes)**<br>
  문장 여러 개를 한 텐서에 담고 각 축이 무엇을 세는지 표시합니다. 두 토큰의 유사도를 구할 때 어떤 축이 사라지는지 계산합니다.<br>
  **연습**　배치가 2이고 각 문장의 질의가 3개, 키가 5개입니다. 한 헤드에서 모든 질의와 키를 내적한 결과의 모양과 원소 수를 구하세요.

- <a id="s7-2"></a>**[7.2 연쇄법칙과 손실의 기울기](../foundations/F1-ai-computational/F1.1-mathematics-statistics.md#tech-calculus)**<br>
  계산 그래프를 따라 연쇄법칙을 적용하고, 손실이 각 가중치에 얼마나 민감한지 구합니다. [CS224N 3강 56~59쪽](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture03-neuralnets.pdf#page=56)

- <a id="s7-3"></a>**[7.3 신경망의 순전파와 역전파 검산](../foundations/F1-ai-computational/F1.3-machine-learning-neural-foundations.md#content-neural-foundations)**<br>
  순전파에서 점수와 손실을 구한 뒤 PyTorch의 기울기를 손계산과 대조합니다. RNN에서는 시간축을 따라 기울기가 작아지는 조건을 살펴봅니다. [CS224N 4강 41~46쪽](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture04-rnnlm.pdf#page=41)

- <a id="s7-4"></a>**[7.4 유한차분을 이용한 기울기 검산](../foundations/F1-ai-computational/F1.4-numerical-methods.md#gradient-check)**<br>
  전진차분은 x와 x+h에서의 함수값으로 기울기를 근사합니다. 중앙차분은 x를 사이에 둔 두 점 x−h와 x+h에서의 함수값을 씁니다.<br>
  **연습**　f(x)=x²일 때 x=3에서 전진차분을 구하세요. 보폭 h를 0.2에서 0.1로 줄이면 정확한 기울기와의 차이는 어떻게 바뀔까요?

- <a id="s7-5"></a>**[7.5 경사하강법](../foundations/F1-ai-computational/F1.1-mathematics-statistics.md#tech-optimization)**<br>
  기울기와 학습률로 가중치를 한 번 갱신한 뒤, 학습률에 따라 손실이 수렴하거나 발산하는 이유를 찾습니다.<br>
  **연습**　손실이 w²이고 시작값은 1입니다. 학습률 0.25와 1.5로 각각 한 번 갱신하면 손실은 어떻게 변할까요?

- <a id="s7-6"></a>**[7.6 신경망의 훈련과 일반화](../foundations/F1-ai-computational/F1.3-machine-learning-neural-foundations.md#tech-deep-learning)**<br>
  학습 데이터로 파라미터를 갱신하고 검증셋으로 설정을 고릅니다. CS224N A2에서는 의존 구문 분석기가 단어의 지배소를 맞힌 비율(UAS)을 보고합니다. [CS224N A2 7쪽](https://web.stanford.edu/class/cs224n/assignments_w26/a2.pdf#page=7)<br>
  **연습**　두 체크포인트의 훈련 정확도는 각각 90%, 99%이고 검증 정확도는 84%, 78%입니다. 어느 시점을 남기고 어떤 현상을 의심할까요?

- <a id="s7-7"></a>**[7.7 부동소수점 범위와 안정적인 softmax](../foundations/F1-ai-computational/F1.4-numerical-methods.md#stable-softmax)**<br>
  수학적으로 같은 확률 계산이 큰 입력에서 왜 실패하는지 확인합니다.<br>
  **연습**　로짓이 1000과 1001입니다. 두 값에서 최댓값을 뺀 뒤 두 번째 항목의 확률을 계산하세요.

<details>
<summary>세부 연습 풀이</summary>

- **7.1**　배치별로 3행 5열의 점수표가 생깁니다. 모양은 (2, 3, 5), 원소는 30개입니다.
- **7.4**　전진차분은 `(f(3+h) − f(3)) / h = ((3+h)² − 9) / h = 6+h`입니다. 보폭을 줄이면 근삿값은 6.2에서 6.1로, 정확한 기울기 6과의 차이는 0.2에서 0.1로 줄어듭니다.
- **7.5**　기울기는 2입니다. 새 가중치는 0.5와 −2이고 손실은 각각 0.25와 4입니다.
- **7.6**　검증 정확도가 84%인 첫 시점을 남깁니다. 두 번째에는 훈련 성능만 좋아져 과적합을 의심할 수 있습니다.
- **7.7**　로짓은 −1과 0이 됩니다. 확률은 1/(1+exp(−1))로 약 0.731입니다.

</details>

<a id="q07"></a>

**확인 문제**　입력이 2이고 예측값은 2w, 목표값은 6입니다. 손실이 (2w − 6)²이면 w가 1일 때 기울기와 학습률 0.1로 한 번 갱신한 w를 구하세요.

<details>
<summary>풀이</summary>

기울기는 4(2w − 6)이므로 −16입니다. 새 가중치는 1 − 0.1 × (−16) = 2.6입니다. 손실은 16에서 0.64로 줄어듭니다.

</details>

<a id="ch08"></a>

## 8장 탐색과 순차적 의사결정

나중의 선택을 바꾸는 행동은 당장의 보상만으로 비교하기 어렵습니다. 경로 탐색에서는 누적 비용을, 불확실한 환경에서는 행동 뒤에 가능한 상태와 보상을 따집니다.

선택의 가치는 당장 받는 보상에 이후의 기대 보상을 더해 계산합니다. 미래에 받을 보상에 할인 계수 γ를 매 단계 곱하면, 두 단계 뒤의 1점은 지금 기준으로 γ²점입니다. 같은 경로라도 시간에 부여하는 가치에 따라 순위가 바뀝니다.

- <a id="s8-1"></a>**[8.1 자료구조와 탐색 비용](../foundations/F1-ai-computational/F1.2-algorithms-artificial-intelligence.md#tech-algorithms)**<br>
  그래프를 인접 목록으로 표현하고 큐와 방문 기록을 사용해 같은 상태의 반복 탐색을 막습니다.<br>
  **연습**　A에서 B와 C로, B와 C에서 각각 D로 가는 간선이 있습니다. 큐에 넣을 때 방문을 기록한다면 D는 몇 번 들어갈까요?

- <a id="s8-2"></a>**[8.2 상태 공간과 최단 경로](../foundations/F1-ai-computational/F1.2-algorithms-artificial-intelligence.md#tech-ai-search)**<br>
  시작 상태, 행동, 목표를 정의합니다. 간선 비용이 같을 때 BFS가 처음 찾은 경로의 길이를 검산합니다.

- <a id="s8-3"></a>**[8.3 상태, 보상과 순차 의사결정](../foundations/F1-ai-computational/F1.2-algorithms-artificial-intelligence.md#sequential-decisions)**<br>
  한 번의 이익과 여러 단계 뒤의 결과가 다를 때 어떤 행동을 고를지 계산합니다.<br>
  **연습**　지금 4점을 받는 선택과 한 단계 뒤에 8점을 받는 선택이 있습니다. 두 선택이 동점이 되는 할인 계수는 얼마인가요?

<details>
<summary>세부 연습 풀이</summary>

- **8.1**　한 번입니다. 먼저 D를 발견한 시점에 표시하므로 다른 경로에서 다시 발견해도 큐에 넣지 않습니다.
- **8.3**　4와 8의 할인 가치를 같게 두면 할인 계수는 0.5입니다.

</details>

<a id="q08"></a>

**확인 문제**　한 경로는 지금 5점을 받고 끝납니다. 다른 경로는 지금 1점, 다음 단계에서 확실히 6점을 받습니다. 할인 계수가 1일 때와 0.5일 때 선택을 비교하세요.

<details>
<summary>풀이</summary>

미래 보상에 곱하는 계수 γ가 1이면 두 번째 경로가 7점으로 이깁니다. γ가 0.5면 두 번째 경로는 4점이므로 첫 번째 경로가 유리합니다.

</details>
