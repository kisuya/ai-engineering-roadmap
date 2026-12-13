<a id="ch12"></a>

# 12장 생성 모델과 샘플링

이미지에 잡음을 섞는 과정과 새 이미지를 만드는 과정을 구분합니다. [5장](05-probability-uncertainty.md)의 확률분포와 [7장](07-neural-networks-optimization.md)의 기울기를 바탕으로 모델마다 무엇을 예측하고 어떻게 표본을 얻는지 비교합니다.

확산 모델에서 훈련용 잡음을 섞는 단계와 그 잡음을 줄여 표본을 만드는 단계는 진행 방향이 다릅니다. Flow Matching에서는 경로상의 각 위치와 시각에 맞는 속도를 예측합니다. 샘플링할 때는 예측한 속도에 따라 현재 위치를 조금씩 옮깁니다.

<a id="s12-1"></a>

## 12.1 VAE의 잠재변수와 복원

인코더가 만든 잠재분포에서 표본을 뽑아 입력을 복원하고, 복원 오차와 잠재분포 제약을 함께 봅니다.

**더 읽기**　[VAE의 잠재변수와 복원](../tracks/T2-models-training/T2.6-generative-modeling.md#latent-variable)

<a id="ex12-1"></a>

### 12.1 연습 문제

복원 손실과 KL 항이 A는 1과 4, B는 2와 1입니다. 두 항의 합을 최소화할 때 어느 모델을 고를까요?

<details>
<summary>풀이</summary>

합은 A가 5, B가 3입니다. 복원 손실만 보면 A이지만 두 항을 더하면 B를 고릅니다.

</details>

<a id="s12-2"></a>

## 12.2 Normalizing Flow의 가역 변환과 밀도

간단한 분포를 가역적으로 변형하고, 공간이 늘어난 만큼 확률밀도가 어떻게 달라지는지 계산합니다.

**더 읽기**　[Normalizing Flow의 가역 변환과 밀도](../tracks/T2-models-training/T2.6-generative-modeling.md#normalizing-flow)

<a id="ex12-2"></a>

### 12.2 연습 문제

0부터 1까지 균일하게 뽑은 z를 x=3z+2로 바꿉니다. x의 범위와 그 안의 밀도는 얼마인가요?

<details>
<summary>풀이</summary>

범위는 2부터 5까지입니다. 전체 확률이 1이므로 폭이 3인 이 구간에서 밀도는 1/3입니다.

</details>

<a id="s12-3"></a>

## 12.3 GAN의 생성자, 판별자와 모드 붕괴

생성자가 그럴듯한 표본을 만들면서도 데이터의 일부 유형만 반복하는 경우를 찾습니다.

**더 읽기**　[GAN의 생성자, 판별자와 모드 붕괴](../tracks/T2-models-training/T2.6-generative-modeling.md#adversarial-generation)

<a id="ex12-3"></a>

### 12.3 연습 문제

실제 자료에는 열 종류의 숫자가 고르게 있습니다. 생성한 1,000장이 모두 선명한 8이라면 무엇을 의심할까요?

<details>
<summary>풀이</summary>

한 유형만 반복하는 모드 붕괴를 의심합니다. 선명도와 별도로 유형별 출현 빈도를 비교합니다.

</details>

<a id="s12-4"></a>

## 12.4 에너지 기반 모델과 정규화 상수

에너지 차이로 두 후보의 상대 확률을 계산하고, 가능한 후보가 늘어날 때 정확한 정규화가 어려워지는 이유를 봅니다.

**더 읽기**　[에너지 기반 모델과 정규화 상수](../tracks/T2-models-training/T2.6-generative-modeling.md#energy-model)

<a id="ex12-4"></a>

### 12.4 연습 문제

가능한 후보가 두 개이고 에너지가 0과 ln(3)입니다. exp(−E)에 비례하는 확률을 구하세요.

<details>
<summary>풀이</summary>

가중치는 1과 1/3입니다. 합인 4/3으로 나누면 3/4과 1/4이 됩니다.

</details>

<a id="s12-5"></a>

## 12.5 DDPM의 전방 과정과 잡음 예측

깨끗한 표본을 훼손하는 훈련 예시를 만들고, 생성할 때 잡음에서 표본을 복원하는 순서를 따라갑니다.

**더 읽기**　[DDPM의 전방 과정과 잡음 예측](../tracks/T2-models-training/T2.6-generative-modeling.md#noise-objective)

<a id="ex12-5"></a>

### 12.5 연습 문제

원본 x는 1이고 ᾱ는 0.64입니다. `xₜ = √ᾱ × x + √(1−ᾱ) × ε`에 잡음 ε를 −1과 1로 각각 대입하세요. 원본은 같은데 두 결과가 얼마나 달라지나요?

**관련 실습**　[잡음과 속도장을 한 차원에서 비교하기](../tracks/T2-models-training/T2.6-generative-modeling.md#lab-noise-flow)

<a id="s12-6"></a>

## 12.6 미분방정식의 수치 적분

오일러 방법의 보폭을 줄이며 근삿값과 오차를 비교합니다. T2의 Flow Matching에서는 같은 적분법으로 생성 경로를 따라갑니다.

**더 읽기**　[Numerical Methods & Differential Equations](../foundations/F1-ai-computational/F1.4-numerical-methods.md#tech-numerical-methods)

<a id="ex12-6"></a>

### 12.6 연습 문제

초기값 y(0)=1인 방정식 y′=−y를 전진 오일러 방법으로 풉니다. 매 단계에서 현재 값에 `−y × h`를 더하세요. 간격 0.5로 두 번, 0.25로 네 번 진행해 y(1)을 구하고 정확한 값 `exp(−1)`과의 절대 오차를 비교하세요.

**관련 실습**　[미분방정식의 수치 근사](../foundations/F1-ai-computational.md#미분방정식의-수치-근사)

<a id="s12-7"></a>

## 12.7 Flow Matching의 목표 속도와 샘플링

두 점을 연결하는 경로에서 훈련할 속도를 구하고, 학습한 속도장을 적분해 새 표본을 만듭니다.

[Stanford CME296 2026년 봄 강의자료](https://cme296.stanford.edu/syllabus/)에서 1강의 DDPM과 3강의 Flow Matching을 나란히 보세요. 잡음을 섞은 입력과 시각을 주었을 때 12.5절의 모델은 더한 잡음을, 이 절의 모델은 경로 위에서 이동할 속도를 예측합니다.

**더 읽기**　[Flow Matching의 목표 속도와 샘플링](../tracks/T2-models-training/T2.6-generative-modeling.md#flow-objective)

<a id="ex12-7"></a>

### 12.7 연습 문제

잡음 −1에서 데이터 1까지 1초 동안 일정한 속도로 이동합니다. 중간 시점의 위치와 속도, 0.25초 더 지난 뒤의 위치를 구하세요.

<details>
<summary>풀이</summary>

위치는 0, 속도는 초당 2입니다. 0.25초 더 이동하면 위치는 0.5가 됩니다.

</details>

<a id="s12-8"></a>

## 12.8 잠재 공간과 classifier-free guidance

잠재 공간에서 생성하면 무엇을 압축하는지, classifier-free guidance가 조건을 얼마나 강하게 반영하는지 살펴봅니다. 조건이 없는 예측과 조건을 준 예측을 조합해 두 결과가 얼마나 벌어지는지 계산합니다.

**더 읽기**　[잠재 공간과 classifier-free guidance](../tracks/T2-models-training/T2.6-generative-modeling.md#latent-guidance)

<a id="ex12-8"></a>

### 12.8 연습 문제

무조건 예측값이 2, 조건부 예측값이 5일 때 2+s(5−2)를 s=1과 s=2에서 계산하세요.

<details>
<summary>풀이</summary>

예측값은 각각 5와 8입니다. 두 번째 값은 조건부 예측을 넘어 같은 방향으로 더 이동합니다.

</details>

<a id="q12"></a>

## 12장 확인 문제

Flow Matching에서 현재 위치가 1이고 그 지점의 예측 속도가 4입니다. 오일러 방법으로 시간 간격 0.25만큼 진행한 위치를 구하세요. 다음 스텝에서도 속도 4를 써도 될까요?

<details>
<summary>풀이</summary>

새 위치는 1 + 0.25 × 4 = 2입니다. 속도장이 위치와 시간에 따라 달라질 수 있으므로 다음 스텝은 갱신한 위치와 시각에서 다시 예측합니다.

</details>
