<a id="ch06"></a>

# 6장 회귀, 분류와 모델 선택

같은 배송 기록으로 지연 시간도, 지각 여부도 예측할 수 있습니다. 목표값의 형태를 정한 뒤 검증 데이터로 모델을 비교합니다. 비율의 해석은 [5장](05-probability-uncertainty.md)에서 다룹니다.

지연 시간을 분 단위로 예측하면 회귀 문제이고, 약속한 시각을 넘길지 구분하면 분류 문제입니다. 훈련 데이터로 모델의 파라미터를 맞추고 검증 데이터로 후보를 고릅니다. 이때 사용한 검증 점수에는 이미 선택의 영향이 들어 있습니다.

<a id="s6-1"></a>

## 6.1 벡터와 행렬

단어를 벡터로 나타내고 입력 행렬과 가중치의 곱으로 배치 전체의 예측 점수를 계산합니다.

**더 읽기**　[Linear Algebra](../foundations/F1-ai-computational/F1.1-mathematics-statistics.md#tech-linear-algebra)

<a id="ex6-1"></a>

### 6.1 연습 문제

두 입력이 (1, 2)와 (0, 3)이고 가중치는 (2, −1)입니다. 절편 없이 두 점수를 계산하고 행렬 곱의 출력 크기를 쓰세요.

<details>
<summary>풀이</summary>

점수는 0과 −3입니다. 2×2 입력에 2×1 가중치를 곱하면 2×1 출력이 됩니다.

</details>

<a id="s6-2"></a>

## 6.2 회귀와 분류

예측할 값이 소요 시간인지, 지연 여부인지에 맞춰 선형회귀와 로지스틱 회귀의 출력을 해석합니다.

**더 읽기**　[회귀와 분류](../foundations/F1-ai-computational/F1.5-statistical-learning.md#regression-classification)

<a id="ex6-2"></a>

### 6.2 연습 문제

예정 시간이 30분, 실제 소요 시간이 38분입니다. 지연 시간과 지연 여부를 정답 열에 각각 어떻게 쓸까요?

<details>
<summary>풀이</summary>

지연 시간은 8분, 지연 여부는 1입니다. 전자는 회귀, 후자는 이진 분류의 정답입니다.

</details>

<a id="s6-3"></a>

## 6.3 정규화와 모델 선택

특성을 더 넣거나 정규화 강도를 낮추면 훈련 오차는 줄어도 새 주문의 도착 시간을 더 크게 틀릴 수 있습니다. 훈련 데이터로 후보 모델을 만들고, 검증 오차로 후보를 고른 뒤, 선택에 쓰지 않은 테스트셋에서 마지막으로 성능을 잽니다.

[scikit-learn 교차 검증 3.1절](https://scikit-learn.org/stable/modules/cross_validation.html)에서 처음 두 분할 그림을 비교해 보세요. 검증용 묶음이 바뀌어도 끝까지 따로 두는 데이터는 어느 쪽인가요?

**더 읽기**　[정규화와 모델 선택](../foundations/F1-ai-computational/F1.5-statistical-learning.md#model-selection)

<a id="ex6-3"></a>

### 6.3 연습 문제

같은 검증 문항 10개에서 A는 8개, B는 7개를 맞혔습니다. 훈련 손실은 B가 더 낮습니다. 검증 정확도를 기준으로 어느 모델을 고르겠습니까? 최종 테스트셋은 언제 사용할지도 적어 보세요.

**관련 실습**　[모델 선택과 테스트셋 사용 시점](../foundations/F1-ai-computational.md#훈련-결과와-일반화)

<a id="s6-4"></a>

## 6.4 결정 트리와 앙상블

특성 하나로 표본을 분할하고 여러 트리의 예측을 합칠 때 결과가 어떻게 달라지는지 봅니다.

**더 읽기**　[결정 트리와 앙상블](../foundations/F1-ai-computational/F1.5-statistical-learning.md#tree-ensembles)

<a id="ex6-4"></a>

### 6.4 연습 문제

세 트리가 지연 확률을 0.51, 0.51, 0.03으로 예측했습니다. 기준이 0.5일 때 다수결과 평균 확률의 판단은 같을까요?

<details>
<summary>풀이</summary>

다수결은 2대 1로 지연입니다. 평균은 0.35여서 정상으로 분류합니다.

</details>

<a id="s6-5"></a>

## 6.5 군집화와 차원 축소

K-means로 표본을 묶는 일과 PCA로 변동을 보존하는 축을 찾는 일을 구분합니다.

**더 읽기**　[군집화와 차원 축소](../foundations/F1-ai-computational/F1.5-statistical-learning.md#clustering-pca)

<a id="ex6-5"></a>

### 6.5 연습 문제

점 0, 2, 8, 10을 앞뒤 두 개씩 묶었습니다. 두 군집의 중심을 구하세요. PCA의 첫 주성분도 두 중심을 반환할까요?

<details>
<summary>풀이</summary>

중심은 1과 9입니다. 첫 주성분은 변동이 가장 큰 방향 하나를 나타냅니다.

</details>

<a id="q06"></a>

## 6장 확인 문제

같은 데이터에서 A의 훈련 오차는 2분, 검증 오차는 9분입니다. B는 각각 4분과 6분입니다. 새 주문의 지연 시간을 예측할 모델을 고르고, 최종 평가에 남겨 둘 자료를 정하세요.

<details>
<summary>풀이</summary>

검증 오차가 작은 B를 고릅니다. 모델 선택에 사용하지 않은 이후 기간의 주문으로 최종 오차를 측정합니다. 예측 시점에 없던 실제 도착 시각은 입력에서 뺍니다.

</details>
