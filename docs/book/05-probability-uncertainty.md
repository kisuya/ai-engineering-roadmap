<a id="ch05"></a>

# 5장 확률, 관측과 불확실성

표본에서 패턴을 추정하고 오차를 줄이는 과정을 다룹니다. 정답이 한 번의 선택으로 정해지지 않는 문제에서는 상태와 행동을 함께 봅니다.

비율과 일차식을 다룰 수 있으면 5장에서 시작할 수 있습니다. 7장에서 기울기를 직접 구할 때는 미분을 사용합니다.

불량 경보가 울렸습니다. 실제 불량을 잘 잡는 검사기라도 불량품이 드물면 경보 대부분이 오탐일 수 있습니다. 조건부확률에서 분모가 바뀌는 순간을 짚습니다.

P(경보 | 불량)은 불량품 중 경보가 울린 비율입니다. P(불량 | 경보)는 경보가 울린 제품 중 실제로 불량인 비율입니다. 두 비율의 분자에는 똑같은 제품이 들어가지만 분모는 달라집니다.

<a id="s5-1"></a>

## 5.1 조건부확률과 베이즈 규칙

관측 조건이 바뀔 때 분모가 어떻게 달라지는지 확인하고 사전확률을 갱신합니다.

- [Probability](../foundations/F1-ai-computational/F1.1-mathematics-statistics.md#tech-probability)
- [CS229 확률 보충 노트 3.5절](https://cs229.stanford.edu/section/cs229-prob.pdf#page=8)

<a id="ex5-1"></a>

### 5.1 연습 문제

10문제 중 7개를 맞혔습니다. 그중 짧은 질문은 4개였고 2개를 맞혔습니다. 틀렸던 짧은 질문 하나를 더 맞히면 전체 정확도와 짧은 질문의 정확도는 각각 몇 퍼센트포인트 오를까요?

**관련 실습**　[확률과 표본별 정확도](../foundations/F1-ai-computational.md#확률과-표본-통계)

<a id="s5-2"></a>

## 5.2 불확실한 관측에서 추론하기

가능한 가설과 그 제약을 적고 관측 후 각 가설의 확률이 어떻게 바뀌는지 계산합니다.

**더 읽기**　[Logic & Probabilistic Reasoning](../foundations/F1-ai-computational/F1.2-algorithms-artificial-intelligence.md#tech-knowledge-logic)

<a id="ex5-2"></a>

### 5.2 연습 문제

A에는 빨간 공만, B에는 빨간 공과 파란 공이 반씩 들어 있습니다. 같은 확률로 주머니 하나를 골라 공을 꺼냈더니 빨간색이었습니다. A와 B에서 빨간 공을 뽑을 확률을 각각 적고, 그 공이 A에서 왔을 확률을 구하세요.

**관련 실습**　[관측에 따라 달라지는 확률](../foundations/F1-ai-computational.md#관측에-따른-추론)

<a id="s5-3"></a>

## 5.3 표본 정확도와 신뢰구간

표본 정확도와 신뢰구간을 구하고, 평가 문항 수가 달라질 때 추정의 불확실성을 비교합니다.

**더 읽기**　[Statistics & Inference](../foundations/F1-ai-computational/F1.1-mathematics-statistics.md#tech-statistics)

<a id="ex5-3"></a>

### 5.3 연습 문제

두 평가에서 각각 10개 중 8개, 100개 중 80개를 맞혔습니다. 독립 표본이라면 어느 쪽의 Wilson 95% 신뢰구간이 더 좁을까요?

<details>
<summary>풀이</summary>

정확도는 모두 80%입니다. 95% 신뢰구간은 10문항에서 약 49%부터 94%까지, 100문항에서 약 71%부터 87%까지입니다. 100문항일 때 더 좁습니다.

</details>

<a id="s5-4"></a>

## 5.4 교차엔트로피와 KL 발산

정답 토큰에 준 확률을 교차엔트로피로 바꾸고, 두 예측 분포의 차이를 KL 발산으로 계산합니다.

**더 읽기**　[Information Theory](../foundations/F1-ai-computational/F1.1-mathematics-statistics.md#tech-information-theory)

<a id="ex5-4"></a>

### 5.4 연습 문제

정답 토큰에 준 확률이 0.8에서 0.4로 줄었습니다. 두 경우에 각각 손실 `−ln(p)`를 구하세요. 정답 확률이 0.4에서 0.2로 줄어도 손실은 같은 양만큼 증가할까요?

**관련 실습**　[손실 계산과 최적화](../foundations/F1-ai-computational.md#벡터-손실과-최적화)

<a id="q05"></a>

## 5장 확인 문제

제품 1,000개 중 불량 10개에서 9건, 정상 990개에서 11건의 경보가 울렸습니다. 불량 검출률과 경보가 실제 불량일 확률을 각각 구하세요.

<details>
<summary>풀이</summary>

검출률은 9/10으로 90%입니다. 경보 20건 중 실제 불량은 9건이므로 두 번째 값은 45%입니다.

</details>
