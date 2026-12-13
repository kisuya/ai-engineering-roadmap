<a id="ch11"></a>

# 11장 사전훈련, 미세조정과 선호 학습

[10장](10-language-models-transformers.md)의 다음 토큰 예측에서 출발해 훈련 예산과 데이터 구성을 정합니다. 정답 예시가 있을 때와 응답 간 선호만 있을 때 모델에 전달되는 신호를 비교합니다.

사전훈련은 말뭉치에서 다음 토큰의 확률을 맞춥니다. 지도 미세조정(SFT)은 주어진 지시에 어떤 응답을 쓸지 예시로 가르칩니다. 선호 쌍은 한 질문에 대한 두 답 중 어떤 쪽이 더 나은지 알려 주지만, 그 답의 모든 사실이 정확하다는 보증은 없습니다.

<a id="s11-1"></a>

## 11.1 사전훈련과 최적화

다음 토큰을 정답으로 삼아 교차엔트로피를 계산하고 AdamW, 학습률 스케줄, 기울기 클리핑을 훈련 루프에 연결합니다. 모델과 옵티마이저 상태를 저장해 같은 지점에서 재개합니다.

**더 읽기**　[사전훈련과 최적화 실험](../tracks/T2-models-training/T2.2-pretraining-optimization.md#content-pretraining)

<a id="ex11-1"></a>

### 11.1 연습 문제

정답 A의 확률은 `1 / (1 + exp(−w))`입니다. w가 0일 때 손실의 기울기는 −0.5입니다. 학습률 0.1과 1로 각각 SGD를 한 번 적용하고 새 가중치와 손실 `−ln P(A)`를 구하세요.

**관련 실습**　[가중치 갱신과 검증 손실](../tracks/T2-models-training/T2.2-pretraining-optimization.md#lab-training-step)

<a id="s11-2"></a>

## 11.2 훈련 스텝과 토큰 예산

배치 크기, 문맥 길이, 누적 스텝 수로 한 번의 파라미터 갱신과 전체 실험이 처리할 토큰 수를 맞춥니다.

**더 읽기**　[훈련 스텝과 토큰 예산](../tracks/T2-models-training/T2.2-pretraining-optimization.md#training-budget)

<a id="ex11-2"></a>

### 11.2 연습 문제

패딩 없이 길이 128인 문장 8개씩 네 번을 누적해 한 번 갱신합니다. 40,960토큰을 쓰면 몇 번 갱신할까요?

<details>
<summary>풀이</summary>

한 번에 128 × 8 × 4 = 4,096토큰을 사용하므로 열 번 갱신합니다.

</details>

<a id="s11-3"></a>

## 11.3 Scaling Laws와 연산 예산

모델 크기와 훈련 토큰 수를 바꾼 IsoFLOPs 실험에서 손실 곡선을 적합합니다. CS336 A3에서는 더 큰 예산의 설정과 예상 손실을 제출합니다. 독학할 때는 공개된 실험 기록으로 곡선을 적합할 수 있습니다.

- [Scaling Laws와 자원 배분 실험](../tracks/T2-models-training/T2.2-pretraining-optimization.md#content-scaling)
- [CS336 A3](https://raw.githubusercontent.com/stanford-cs336/assignment3-scaling/236f42ede1beb586a22ef5574affb6dc7086ba37/cs336_assignment3_scaling.pdf)

<a id="ex11-3"></a>

### 11.3 연습 문제

훈련 기록을 (파라미터 수, 토큰 수, 최종 손실)로 적었습니다. 앞의 두 수는 백만 단위입니다. `(10, 60, 2.30)`, `(20, 30, 2.45)`, `(20, 60, 2.12)`, `(40, 30, 2.20)`을 근사 연산량 `6 × 파라미터 수 × 토큰 수`가 같은 쌍으로 묶고 각 예산에서 손실이 낮은 쪽을 고르세요.

**관련 실습**　[같은 연산 예산에서 모델 크기 고르기](../tracks/T2-models-training/T2.2-pretraining-optimization.md#lab-isoflops)

<a id="s11-4"></a>

## 11.4 SFT와 파라미터 효율적 미세조정

지시와 답변 쌍으로 훈련하는 SFT에서 어느 토큰에 손실을 계산할지 정합니다. 전체 미세조정과 LoRA의 저랭크 갱신을 비교해 실제로 바뀌는 파라미터를 계산합니다.

- [미세조정, SFT와 PEFT](../tracks/T2-models-training/T2.3-adaptation-alignment.md#content-finetuning)
- [CME295 3강 53~55쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf#page=53)

<a id="ex11-4"></a>

### 11.4 연습 문제

8×6 가중치에 랭크 2인 LoRA를 적용합니다. 변화량 `ΔW = B × A`가 원래 가중치와 같은 모양이 되도록 B와 A의 차원을 정하세요. 편향을 빼고 전체 미세조정과 LoRA에서 훈련할 파라미터 수를 비교하세요.

**관련 실습**　[SFT 예제와 LoRA 행렬 설계](../tracks/T2-models-training/T2.3-adaptation-alignment.md#lab-lora)

<a id="s11-5"></a>

## 11.5 지식 증류

교사의 응답이나 토큰 분포를 학생 모델의 학습 신호로 씁니다. 교사가 만든 예제와 학생이 생성한 답에 교사 피드백을 주는 경우를 비교합니다.

- [지식 증류와 학생 모델 평가](../tracks/T2-models-training/T2.3-adaptation-alignment.md#content-distillation)
- [CME295 3강 126~129쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf#page=126)

<a id="ex11-5"></a>

### 11.5 연습 문제

교사의 다음 토큰 분포는 `[0.8, 0.2]`입니다. 학생이 `[0.5, 0.5]`를 예측할 때와 `[0.7, 0.3]`을 예측할 때 교사 분포에 대한 교차엔트로피를 계산하세요. 두 경우 모두 자연로그를 씁니다.

**관련 실습**　[학생의 예측과 교사 분포 비교](../tracks/T2-models-training/T2.3-adaptation-alignment.md#lab-teacher-signal)

<a id="s11-6"></a>

## 11.6 선호 데이터와 모델 정렬

같은 지시에 대한 두 답의 선호를 보상 모델과 PPO로 학습하는 RLHF, 선호 쌍을 직접 쓰는 DPO를 비교합니다. CS336 A5에서 SFT와 DPO 구현은 선택 보충 과제입니다.

- [선호 데이터와 모델 정렬](../tracks/T2-models-training/T2.5-alignment-reasoning.md#content-preference-alignment)
- [CS336 A5 선택 보충](https://raw.githubusercontent.com/stanford-cs336/assignment5-alignment/9aacb4882de65e4788fe0842709bc19386f89ada/cs336_spring2026_assignment5_supplement_safety_rlhf.pdf)

<a id="ex11-6"></a>

### 11.6 연습 문제

신청 마감이 목요일일 때 ‘목요일입니다’와 ‘금요일까지 접수해도 됩니다’ 중 근거에 맞는 답을 고르세요. 선택한 답과 제외한 답의 확률비 r이 기준 모델에서 1, 새 모델에서 2입니다. β가 1일 때 `−ln(sigmoid(ln(r새 / r기준)))`을 계산하세요.

**관련 실습**　[선호 쌍과 DPO 손실](../tracks/T2-models-training/T2.5-alignment-reasoning.md#lab-preference)

<a id="s11-7"></a>

## 11.7 피드백과 보상 해킹

Constitutional AI에서 원칙에 따라 응답을 비평하고 수정하는 과정을 봅니다. 보상 점수가 오르면서 실제 답의 품질은 떨어지는 사례로 보상 함수의 한계를 확인합니다.

**더 읽기**　[원칙에 따른 피드백과 보상 해킹](../tracks/T2-models-training/T2.5-alignment-reasoning.md#principles-and-reward)

<a id="ex11-7"></a>

### 11.7 연습 문제

인용 하나당 1점을 줍니다. 같은 문헌을 다섯 번 인용한 답이 근거 두 개로 정확히 답한 경우보다 높은 점수를 받습니다. 어떤 검사를 더할까요?

<details>
<summary>풀이</summary>

중복을 제외하고 각 출처가 실제 주장을 뒷받침하는지 확인합니다. 출처 수만으로는 정확성을 판정할 수 없습니다.

</details>

<a id="s11-8"></a>

## 11.8 검증 가능한 보상과 GRPO

수학 문제에 여러 풀이를 생성하고 정답 검사로 보상을 매깁니다. CS336 A5 필수 과제에서는 그룹 내 상대 보상을 이용해 정책을 갱신하고 정답률을 비교합니다.

- [검증 가능한 보상과 GRPO](../tracks/T2-models-training/T2.5-alignment-reasoning.md#content-verifiable-rewards)
- [CS336 A5](https://raw.githubusercontent.com/stanford-cs336/assignment5-alignment/9aacb4882de65e4788fe0842709bc19386f89ada/cs336_spring2026_assignment5_alignment.pdf)

<a id="ex11-8"></a>

### 11.8 연습 문제

‘3+4의 값을 정수 하나로 답하라’는 요청에 `7`, `8`, `7`, `답은 7`이 나왔습니다. 형식과 값이 모두 맞으면 1, 아니면 0을 줍니다. 각 보상에서 네 보상의 평균을 빼세요. 모두 정답이었다면 무엇이 달라질까요?

**관련 실습**　[같은 요청 안에서 보상 비교하기](../tracks/T2-models-training/T2.5-alignment-reasoning.md#lab-group-reward)

## Stanford 과제

[CS336 2026년 봄 A3](../resources/courses/CS336-2026-spring.md#a3)에서 연산 예산과 모델 크기를, [A5](../resources/courses/CS336-2026-spring.md#a5)에서 추론 모델의 훈련을 다룹니다.

<a id="q11"></a>

## 11장 확인 문제

질문 500개에 모범 답안이 하나씩 있고 별도로 응답 두 개 중 어느 쪽이 좋은지 표시한 자료가 있습니다. 두 자료의 쓰임과 보상 지표 하나가 악용될 예를 적으세요.

<details>
<summary>풀이</summary>

모범 답안은 SFT에, 비교 자료는 선호 학습에 쓸 수 있습니다. 답이 길수록 보상을 주면 같은 문장을 반복해도 점수가 오릅니다. 정확성과 반복 여부를 별도로 확인합니다.

</details>
