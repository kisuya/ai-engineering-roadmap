<a id="ch07"></a>

# 7장 신경망의 계산과 최적화

입력과 가중치를 곱해 예측한 뒤 손실을 거꾸로 따라가며 기울기를 구합니다. [6장](06-statistical-learning.md)의 벡터와 행렬 곱, 일변수 미분을 알면 작은 신경망도 손으로 검산할 수 있습니다.

순전파는 입력에서 예측과 손실까지 값을 계산합니다. 역전파는 그 계산을 거꾸로 따라가며 각 가중치가 손실에 미치는 영향을 구합니다. 기울기가 음수인 지점에서 가중치를 조금 늘리면 손실이 줄어듭니다. 한 번에 너무 크게 움직이면 최솟값을 지나칠 수 있습니다.

<a id="s7-1"></a>

## 7.1 배치, 토큰, 특성 축을 읽는 법

문장 여러 개를 한 텐서에 담고 각 축이 무엇을 세는지 표시합니다. 두 토큰의 유사도를 구할 때 어떤 축이 사라지는지 계산합니다.

**더 읽기**　[배치, 토큰, 특성 축을 읽는 법](../foundations/F1-ai-computational/F1.3-machine-learning-neural-foundations.md#tensor-axes)

<a id="ex7-1"></a>

### 7.1 연습 문제

배치가 2이고 각 문장의 질의가 3개, 키가 5개입니다. 한 헤드에서 모든 질의와 키를 내적한 결과의 모양과 원소 수를 구하세요.

<details>
<summary>풀이</summary>

배치별로 3행 5열의 점수표가 생깁니다. 모양은 (2, 3, 5), 원소는 30개입니다.

</details>

<a id="s7-2"></a>

## 7.2 연쇄법칙과 손실의 기울기

계산 그래프를 따라 연쇄법칙을 적용하고, 손실이 각 가중치에 얼마나 민감한지 구합니다.

- [Multivariable Calculus](../foundations/F1-ai-computational/F1.1-mathematics-statistics.md#tech-calculus)
- [CS224N 3강 56~59쪽](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture03-neuralnets.pdf#page=56)

<a id="ex7-2"></a>

### 7.2 연습 문제

계산 경로에서 각 단계의 미분값이 0.5입니다. 두 단계를 거슬러 갈 때와 열 단계를 거슬러 갈 때 기울기에 곱해지는 값을 계산하세요. 두 값은 몇 배 차이인가요?

**관련 실습**　[신경망의 역전파](../foundations/F1-ai-computational.md#신경망과-역전파)

<a id="s7-3"></a>

## 7.3 신경망의 순전파와 역전파 검산

순전파에서 점수와 손실을 구한 뒤 PyTorch의 기울기를 손계산과 대조합니다. RNN에서는 시간축을 따라 기울기가 작아지는 조건을 살펴봅니다.

- [역전파와 신경망 실험](../foundations/F1-ai-computational/F1.3-machine-learning-neural-foundations.md#content-neural-foundations)
- [CS224N 4강 41~46쪽](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture04-rnnlm.pdf#page=41)

<a id="ex7-3"></a>

### 7.3 연습 문제

입력은 2, 목표값은 1입니다. 가중치 w가 1.5일 때 예측값 `max(0, 2w)`와 손실 `L = (예측값 − 1)² / 2`를 구하세요. w에 대한 손실의 미분값을 손으로 계산하고 `(L(1.501) − L(1.499)) / 0.002`와 비교하세요.

**관련 실습**　[ReLU 기울기 검산](../foundations/F1-ai-computational/F1.3-machine-learning-neural-foundations.md#lab-neural-foundations)

<a id="s7-4"></a>

## 7.4 유한차분을 이용한 기울기 검산

전진차분은 x와 x+h에서의 함수값으로 기울기를 근사합니다. 중앙차분은 x를 사이에 둔 두 점 x−h와 x+h에서의 함수값을 씁니다.

**더 읽기**　[유한차분을 이용한 기울기 검산](../foundations/F1-ai-computational/F1.4-numerical-methods.md#gradient-check)

<a id="ex7-4"></a>

### 7.4 연습 문제

f(x)=x²일 때 x=3에서 전진차분을 구하세요. 보폭 h를 0.2에서 0.1로 줄이면 정확한 기울기와의 차이는 어떻게 바뀔까요?

<details>
<summary>풀이</summary>

전진차분은 `(f(3+h) − f(3)) / h = ((3+h)² − 9) / h = 6+h`입니다. 보폭을 줄이면 근삿값은 6.2에서 6.1로, 정확한 기울기 6과의 차이는 0.2에서 0.1로 줄어듭니다.

</details>

<a id="s7-5"></a>

## 7.5 경사하강법

기울기와 학습률로 가중치를 한 번 갱신한 뒤, 학습률에 따라 손실이 수렴하거나 발산하는 이유를 찾습니다.

**더 읽기**　[Optimization](../foundations/F1-ai-computational/F1.1-mathematics-statistics.md#tech-optimization)

<a id="ex7-5"></a>

### 7.5 연습 문제

손실이 w²이고 시작값은 1입니다. 학습률 0.25와 1.5로 각각 한 번 갱신하면 손실은 어떻게 변할까요?

<details>
<summary>풀이</summary>

기울기는 2입니다. 새 가중치는 0.5와 −2이고 손실은 각각 0.25와 4입니다.

</details>

<a id="s7-6"></a>

## 7.6 신경망의 훈련과 일반화

학습 데이터로 파라미터를 갱신하고 검증셋으로 설정을 고릅니다. CS224N A2에서는 의존 구문 분석기가 단어의 지배소를 맞힌 비율(UAS)을 보고합니다.

- [Deep Learning Practice](../foundations/F1-ai-computational/F1.3-machine-learning-neural-foundations.md#tech-deep-learning)
- [CS224N A2 7쪽](https://web.stanford.edu/class/cs224n/assignments_w26/a2.pdf#page=7)

<a id="ex7-6"></a>

### 7.6 연습 문제

두 체크포인트의 훈련 정확도는 각각 90%, 99%이고 검증 정확도는 84%, 78%입니다. 어느 시점을 남기고 어떤 현상을 의심할까요?

<details>
<summary>풀이</summary>

검증 정확도가 84%인 첫 시점을 남깁니다. 두 번째에는 훈련 성능만 좋아져 과적합을 의심할 수 있습니다.

</details>

<a id="s7-7"></a>

## 7.7 부동소수점 범위와 안정적인 softmax

수학적으로 같은 확률 계산이 큰 입력에서 왜 실패하는지 확인합니다.

**더 읽기**　[부동소수점 범위와 안정적인 softmax](../foundations/F1-ai-computational/F1.4-numerical-methods.md#stable-softmax)

<a id="ex7-7"></a>

### 7.7 연습 문제

로짓이 1000과 1001입니다. 두 값에서 최댓값을 뺀 뒤 두 번째 항목의 확률을 계산하세요.

<details>
<summary>풀이</summary>

로짓은 −1과 0이 됩니다. 확률은 1/(1+exp(−1))로 약 0.731입니다.

</details>

<a id="q07"></a>

## 7장 확인 문제

입력이 2이고 예측값은 2w, 목표값은 6입니다. 손실이 (2w − 6)²이면 w가 1일 때 기울기와 학습률 0.1로 한 번 갱신한 w를 구하세요.

<details>
<summary>풀이</summary>

기울기는 4(2w − 6)이므로 −16입니다. 새 가중치는 1 − 0.1 × (−16) = 2.6입니다. 손실은 16에서 0.64로 줄어듭니다.

</details>
