# 3부 모델 설계와 훈련

웹 문서가 토큰이 되고 다음 토큰의 확률로 바뀌는 과정을 따라갑니다. 언어 모델의 훈련 목표를 이미지 생성, 음성 인식과 그래프 예측에 쓰이는 목표와 비교합니다.

언어 모델 구현에는 행렬 곱과 역전파가 필요합니다. [7장](02-learning.md#ch07)에서 손실과 기울기를 먼저 계산해 볼 수 있습니다.

<a id="ch09"></a>

## 9장 훈련 말뭉치와 평가셋 오염

같은 기사가 주소와 제목만 바뀌어 여러 사이트에 실립니다. 수집, 중복 제거, 분할 순서에 따라 모델이 시험에서 이미 본 문장을 만날 수 있습니다.

수집한 문서 수가 늘어도 서로 다른 내용이 같은 만큼 늘지는 않습니다. 복사본은 특정 문장에 더 큰 훈련 비중을 주고, 평가셋에 섞이면 새로운 내용에 대한 성능과 이미 본 문장을 기억한 효과를 구분하기 어렵게 만듭니다.

- <a id="s9-1"></a>**[9.1 웹에서 훈련 말뭉치 만들기](../tracks/T1-data-knowledge/T1.1-data-lifecycle-quality.md#content-training-data)**<br>
  Common Crawl HTML에서 본문을 추출한 뒤 언어와 문서 품질을 판별하고 개인정보를 가립니다. CS336 A4에서는 정제한 데이터로 모델을 훈련해 검증 손실을 비교합니다. [CS336 A4](https://raw.githubusercontent.com/stanford-cs336/assignment4-data/0555bea66369872d912652debf10b115ca0688c8/cs336_assignment4_data.pdf)

- <a id="s9-2"></a>**[9.2 필터링, 중복 제거와 데이터 혼합](../tracks/T1-data-knowledge/T1.1-data-lifecycle-quality.md#corpus-composition)**<br>
  품질 필터와 중복 제거를 거치면 어떤 출처가 줄어드는지 확인합니다. 남은 자료의 비율을 그대로 쓸 때와 출처별로 다르게 뽑을 때의 훈련 데이터 구성을 비교합니다.

- <a id="s9-3"></a>**[9.3 근사 중복과 평가셋 오염](../tracks/T1-data-knowledge/T1.1-data-lifecycle-quality.md#split-contamination)**<br>
  표현만 조금 바뀐 문서가 훈련셋과 평가셋에 함께 남는 경우를 찾아 분할 단위를 고릅니다.

**Stanford 과제**　[CS336 2026년 봄 A4](../resources/courses/CS336-2026-spring.md#a4)에서 웹 문서의 본문 추출, 필터링과 중복 제거를 구현합니다.

<a id="q09"></a>

**확인 문제**　원문은 훈련셋에, 첫 문단만 바뀐 전재본은 평가셋에 있습니다. URL 비교가 실패한 이유와 두 문서를 다시 분할하는 방법을 적으세요.

<details>
<summary>풀이</summary>

URL은 본문의 유사성을 알려 주지 않습니다. 공통 구절로 근사 중복 후보를 찾고 원문을 대조한 뒤 같은 문서 묶음을 한쪽에만 둡니다. 평가셋을 고정했다면 훈련 쪽 복사본을 제거합니다.

</details>

<a id="ch10"></a>

## 10장 토큰에서 Transformer까지

문자열을 토큰 ID로 바꾼 뒤 임베딩, Attention, 출력 분포를 차례로 추적합니다. 텐서 축과 softmax는 [7장](02-learning.md#ch07)에서 확인할 수 있습니다.

토큰 ID는 어휘표의 주소입니다. 임베딩은 이 주소에서 꺼낸 벡터이고, Attention은 각 위치에서 어떤 앞선 토큰의 정보를 얼마나 반영할지 결정합니다. 다음 토큰 예측에서는 정답을 한 칸 뒤에 두고 미래의 토큰을 가립니다.

- <a id="s10-1"></a>**[10.1 토큰화와 BPE](../tracks/T2-models-training/T2.1-model-architectures.md#content-representations)**<br>
  Unicode 문자열을 UTF-8 바이트로 바꾸고 자주 이웃하는 쌍을 병합해 어휘를 만듭니다. 같은 뜻의 문장을 여러 언어로 인코딩하면 토큰 수와 처리 비용이 달라집니다.

- <a id="s10-2"></a>**[10.2 단어 임베딩](../tracks/T2-models-training/T2.1-model-architectures.md#tech-embeddings)**<br>
  동시 출현 행렬에서 얻은 단어 벡터와 GloVe 벡터의 최근접 이웃을 비교하고, 어떤 의미 관계가 거리와 방향에 나타나는지 살펴봅니다. [CS224N A1 노트북 ZIP](https://web.stanford.edu/class/cs224n/assignments_w26/a1.zip)<br>
  **연습**　토큰 ID가 차례로 3, 0, 2입니다. ID 0부터 3까지의 벡터가 (1, 0), (0, 1), (−1, 0), (1, −1)일 때 첫 행과 전체 행렬의 크기를 쓰세요.

- <a id="s10-3"></a>**[10.3 다음 토큰 예측과 문장 생성](../foundations/F1-ai-computational/F1.3-machine-learning-neural-foundations.md#content-llm-foundations)**<br>
  다음 토큰의 확률로 문장을 생성하는 과정을 따라가며, 파라미터를 바꾸는 훈련과 문맥을 바꿔 답을 얻는 추론을 구분합니다.

- <a id="s10-4"></a>**[10.4 Transformer의 순전파](../tracks/T2-models-training/T2.1-model-architectures.md#content-transformer)**<br>
  임베딩에서 시작해 causal self-attention, RoPE, 피드포워드 층을 거쳐 다음 토큰의 점수를 계산합니다. CS336 A1은 토크나이저와 모델을 직접 구현하고 작은 말뭉치에서 훈련하는 과제입니다. [CS336 A1](https://raw.githubusercontent.com/stanford-cs336/assignment1-basics/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf)

- <a id="s10-5"></a>**[10.5 Attention 구조와 MoE의 연산 비용](../tracks/T2-models-training/T2.1-model-architectures.md#tech-model-architectures)**<br>
  MHA, GQA, MQA에서 KV 캐시 크기를 계산합니다. MoE에서는 전체 expert 수와 토큰마다 실행할 expert 수를 따로 바꿔 파라미터 수와 연산량을 비교합니다.

- <a id="s10-6"></a>**[10.6 언어 모델의 생성 방식](../tracks/T2-models-training.md#study-t2-generation)**<br>
  RNN과 Transformer가 앞선 문맥을 사용하는 방식을 비교합니다. 자기회귀 생성과 마스크 예측을 구분하고 temperature와 샘플링 전략을 바꿔 출력 분포를 관찰합니다.

- <a id="s10-7"></a>**[10.7 문맥 속 근거와 생성한 답 검산](../foundations/F1-ai-computational/F1.3-machine-learning-neural-foundations.md#lab-llm-foundations)**<br>
  같은 질문에 회의 일정을 넣었을 때와 뺐을 때를 비교합니다. 모델이 문장을 끝까지 생성했어도 회의 날짜를 확인할 근거가 있는지는 따로 판단합니다.<br>
  **연습**　가중치를 고정하고 입력의 한도만 5만 원에서 7만 원으로 바꾸자 답도 바뀌었습니다. 이 결과로 미세조정이 일어났다고 할 수 있을까요?

**Stanford 과제**　[CS336 2026년 봄 A1](../resources/courses/CS336-2026-spring.md#a1)에서는 토크나이저와 Transformer를 구현합니다. 코드를 작성하기 전에 [실행 환경과 선수지식](../resources/courses/CS336-2026-spring.md#prerequisites)을 확인하세요.

<details>
<summary>세부 연습 풀이</summary>

- **10.2**　첫 토큰 ID가 3이므로 첫 행은 (1, −1)입니다. 토큰 세 개에 특성이 두 개씩 있어 3×2 행렬입니다.
- **10.7**　입력 문맥이 달라졌습니다. 파라미터를 갱신하지 않았으므로 미세조정으로 볼 수 없습니다.

</details>

<a id="q10"></a>

**확인 문제**　네 토큰 A B C D로 다음 토큰 예측을 훈련합니다. 입력과 목표를 한 칸 어긋나게 놓고, B 위치가 볼 수 있는 토큰을 적으세요.

<details>
<summary>풀이</summary>

입력은 A B C, 목표는 B C D입니다. 인과 마스크를 쓰면 B 위치에서 A와 B까지 볼 수 있습니다. C가 보이면 예측해야 할 답이 입력에 노출됩니다.

</details>

<a id="ch11"></a>

## 11장 사전훈련, 미세조정과 선호 학습

[10장](#ch10)의 다음 토큰 예측에서 출발해 훈련 예산과 데이터 구성을 정합니다. 정답 예시가 있을 때와 응답 간 선호만 있을 때 모델에 전달되는 신호를 비교합니다.

사전훈련은 말뭉치에서 다음 토큰의 확률을 맞춥니다. 지도 미세조정(SFT)은 주어진 지시에 어떤 응답을 쓸지 예시로 가르칩니다. 선호 쌍은 한 질문에 대한 두 답 중 어떤 쪽이 더 나은지 알려 주지만, 그 답의 모든 사실이 정확하다는 보증은 없습니다.

- <a id="s11-1"></a>**[11.1 사전훈련과 최적화](../tracks/T2-models-training/T2.2-pretraining-optimization.md#content-pretraining)**<br>
  다음 토큰을 정답으로 삼아 교차엔트로피를 계산하고 AdamW, 학습률 스케줄, 기울기 클리핑을 훈련 루프에 연결합니다. 모델과 옵티마이저 상태를 저장해 같은 지점에서 재개합니다.

- <a id="s11-2"></a>**[11.2 훈련 스텝과 토큰 예산](../tracks/T2-models-training/T2.2-pretraining-optimization.md#training-budget)**<br>
  배치 크기, 문맥 길이, 누적 스텝 수로 한 번의 파라미터 갱신과 전체 실험이 처리할 토큰 수를 맞춥니다.<br>
  **연습**　패딩 없이 길이 128인 문장 8개씩 네 번을 누적해 한 번 갱신합니다. 40,960토큰을 쓰면 몇 번 갱신할까요?

- <a id="s11-3"></a>**[11.3 Scaling Laws와 연산 예산](../tracks/T2-models-training/T2.2-pretraining-optimization.md#content-scaling)**<br>
  모델 크기와 훈련 토큰 수를 바꾼 IsoFLOPs 실험에서 손실 곡선을 적합합니다. CS336 A3에서는 더 큰 예산의 설정과 예상 손실을 제출합니다. 독학할 때는 공개된 실험 기록으로 곡선을 적합할 수 있습니다. [CS336 A3](https://raw.githubusercontent.com/stanford-cs336/assignment3-scaling/236f42ede1beb586a22ef5574affb6dc7086ba37/cs336_assignment3_scaling.pdf)

- <a id="s11-4"></a>**[11.4 SFT와 파라미터 효율적 미세조정](../tracks/T2-models-training/T2.3-adaptation-alignment.md#content-finetuning)**<br>
  지시와 답변 쌍으로 훈련하는 SFT에서 어느 토큰에 손실을 계산할지 정합니다. 전체 미세조정과 LoRA의 저랭크 갱신을 비교해 실제로 바뀌는 파라미터를 계산합니다. [CME295 3강 53~55쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf#page=53)

- <a id="s11-5"></a>**[11.5 지식 증류](../tracks/T2-models-training/T2.3-adaptation-alignment.md#content-distillation)**<br>
  교사의 응답이나 토큰 분포를 학생 모델의 학습 신호로 씁니다. 교사가 만든 예제와 학생이 생성한 답에 교사 피드백을 주는 경우를 비교합니다. [CME295 3강 126~129쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf#page=126)

- <a id="s11-6"></a>**[11.6 선호 데이터와 모델 정렬](../tracks/T2-models-training/T2.5-alignment-reasoning.md#content-preference-alignment)**<br>
  같은 지시에 대한 두 답의 선호를 보상 모델과 PPO로 학습하는 RLHF, 선호 쌍을 직접 쓰는 DPO를 비교합니다. CS336 A5에서 SFT와 DPO 구현은 선택 보충 과제입니다. [CS336 A5 선택 보충](https://raw.githubusercontent.com/stanford-cs336/assignment5-alignment/9aacb4882de65e4788fe0842709bc19386f89ada/cs336_spring2026_assignment5_supplement_safety_rlhf.pdf)

- <a id="s11-7"></a>**[11.7 피드백과 보상 해킹](../tracks/T2-models-training/T2.5-alignment-reasoning.md#principles-and-reward)**<br>
  Constitutional AI에서 원칙에 따라 응답을 비평하고 수정하는 과정을 봅니다. 보상 점수가 오르면서 실제 답의 품질은 떨어지는 사례로 보상 함수의 한계를 확인합니다.<br>
  **연습**　인용 하나당 1점을 줍니다. 같은 문헌을 다섯 번 인용한 답이 근거 두 개로 정확히 답한 경우보다 높은 점수를 받습니다. 어떤 검사를 더할까요?

- <a id="s11-8"></a>**[11.8 검증 가능한 보상과 GRPO](../tracks/T2-models-training/T2.5-alignment-reasoning.md#content-verifiable-rewards)**<br>
  수학 문제에 여러 풀이를 생성하고 정답 검사로 보상을 매깁니다. CS336 A5 필수 과제에서는 그룹 내 상대 보상을 이용해 정책을 갱신하고 정답률을 비교합니다. [CS336 A5](https://raw.githubusercontent.com/stanford-cs336/assignment5-alignment/9aacb4882de65e4788fe0842709bc19386f89ada/cs336_spring2026_assignment5_alignment.pdf)

**Stanford 과제**　[CS336 2026년 봄 A3](../resources/courses/CS336-2026-spring.md#a3)에서 연산 예산과 모델 크기를, [A5](../resources/courses/CS336-2026-spring.md#a5)에서 추론 모델의 훈련을 다룹니다.

<details>
<summary>세부 연습 풀이</summary>

- **11.2**　한 번에 128 × 8 × 4 = 4,096토큰을 사용하므로 열 번 갱신합니다.
- **11.7**　중복을 제외하고 각 출처가 실제 주장을 뒷받침하는지 확인합니다. 출처 수만으로는 정확성을 판정할 수 없습니다.

</details>

<a id="q11"></a>

**확인 문제**　질문 500개에 모범 답안이 하나씩 있고 별도로 응답 두 개 중 어느 쪽이 좋은지 표시한 자료가 있습니다. 두 자료의 쓰임과 보상 지표 하나가 악용될 예를 적으세요.

<details>
<summary>풀이</summary>

모범 답안은 SFT에, 비교 자료는 선호 학습에 쓸 수 있습니다. 답이 길수록 보상을 주면 같은 문장을 반복해도 점수가 오릅니다. 정확성과 반복 여부를 별도로 확인합니다.

</details>

<a id="ch12"></a>

## 12장 생성 모델과 샘플링

이미지에 잡음을 섞는 과정과 새 이미지를 만드는 과정을 구분합니다. [5장](02-learning.md#ch05)의 확률분포와 [7장](02-learning.md#ch07)의 기울기를 바탕으로 모델마다 무엇을 예측하고 어떻게 표본을 얻는지 비교합니다.

확산 모델에서 훈련용 잡음을 섞는 단계와 그 잡음을 줄여 표본을 만드는 단계는 진행 방향이 다릅니다. Flow Matching에서는 경로상의 각 위치와 시각에 맞는 속도를 예측합니다. 샘플링할 때는 예측한 속도에 따라 현재 위치를 조금씩 옮깁니다.

- <a id="s12-1"></a>**[12.1 VAE의 잠재변수와 복원](../tracks/T2-models-training/T2.6-generative-modeling.md#latent-variable)**<br>
  인코더가 만든 잠재분포에서 표본을 뽑아 입력을 복원하고, 복원 오차와 잠재분포 제약을 함께 봅니다.<br>
  **연습**　복원 손실과 KL 항이 A는 1과 4, B는 2와 1입니다. 두 항의 합을 최소화할 때 어느 모델을 고를까요?

- <a id="s12-2"></a>**[12.2 Normalizing Flow의 가역 변환과 밀도](../tracks/T2-models-training/T2.6-generative-modeling.md#normalizing-flow)**<br>
  간단한 분포를 가역적으로 변형하고, 공간이 늘어난 만큼 확률밀도가 어떻게 달라지는지 계산합니다.<br>
  **연습**　0부터 1까지 균일하게 뽑은 z를 x=3z+2로 바꿉니다. x의 범위와 그 안의 밀도는 얼마인가요?

- <a id="s12-3"></a>**[12.3 GAN의 생성자, 판별자와 모드 붕괴](../tracks/T2-models-training/T2.6-generative-modeling.md#adversarial-generation)**<br>
  생성자가 그럴듯한 표본을 만들면서도 데이터의 일부 유형만 반복하는 경우를 찾습니다.<br>
  **연습**　실제 자료에는 열 종류의 숫자가 고르게 있습니다. 생성한 1,000장이 모두 선명한 8이라면 무엇을 의심할까요?

- <a id="s12-4"></a>**[12.4 에너지 기반 모델과 정규화 상수](../tracks/T2-models-training/T2.6-generative-modeling.md#energy-model)**<br>
  에너지 차이로 두 후보의 상대 확률을 계산하고, 가능한 후보가 늘어날 때 정확한 정규화가 어려워지는 이유를 봅니다.<br>
  **연습**　가능한 후보가 두 개이고 에너지가 0과 ln(3)입니다. exp(−E)에 비례하는 확률을 구하세요.

- <a id="s12-5"></a>**[12.5 DDPM의 전방 과정과 잡음 예측](../tracks/T2-models-training/T2.6-generative-modeling.md#noise-objective)**<br>
  깨끗한 표본을 훼손하는 훈련 예시를 만들고, 생성할 때 잡음에서 표본을 복원하는 순서를 따라갑니다.

- <a id="s12-6"></a>**[12.6 미분방정식의 수치 적분](../foundations/F1-ai-computational/F1.4-numerical-methods.md#tech-numerical-methods)**<br>
  오일러 방법의 보폭을 줄이며 근삿값과 오차를 비교합니다. T2의 Flow Matching에서는 같은 적분법으로 생성 경로를 따라갑니다.

- <a id="s12-7"></a>**[12.7 Flow Matching의 목표 속도와 샘플링](../tracks/T2-models-training/T2.6-generative-modeling.md#flow-objective)**<br>
  두 점을 연결하는 경로에서 훈련할 속도를 구하고, 학습한 속도장을 적분해 새 표본을 만듭니다.<br>
  **연습**　잡음 −1에서 데이터 1까지 1초 동안 일정한 속도로 이동합니다. 중간 시점의 위치와 속도, 0.25초 더 지난 뒤의 위치를 구하세요.

- <a id="s12-8"></a>**[12.8 잠재 공간과 classifier-free guidance](../tracks/T2-models-training/T2.6-generative-modeling.md#latent-guidance)**<br>
  잠재 공간에서 생성하면 무엇을 압축하는지, classifier-free guidance가 조건을 얼마나 강하게 반영하는지 살펴봅니다. 조건이 없는 예측과 조건을 준 예측을 조합해 두 결과가 얼마나 벌어지는지 계산합니다.<br>
  **연습**　무조건 예측값이 2, 조건부 예측값이 5일 때 2+s(5−2)를 s=1과 s=2에서 계산하세요.

<details>
<summary>세부 연습 풀이</summary>

- **12.1**　합은 A가 5, B가 3입니다. 복원 손실만 보면 A이지만 두 항을 더하면 B를 고릅니다.
- **12.2**　범위는 2부터 5까지입니다. 전체 확률이 1이므로 폭이 3인 이 구간에서 밀도는 1/3입니다.
- **12.3**　한 유형만 반복하는 모드 붕괴를 의심합니다. 선명도와 별도로 유형별 출현 빈도를 비교합니다.
- **12.4**　가중치는 1과 1/3입니다. 합인 4/3으로 나누면 3/4과 1/4이 됩니다.
- **12.7**　위치는 0, 속도는 초당 2입니다. 0.25초 더 이동하면 위치는 0.5가 됩니다.
- **12.8**　예측값은 각각 5와 8입니다. 두 번째 값은 조건부 예측을 넘어 같은 방향으로 더 이동합니다.

</details>

<a id="q12"></a>

**확인 문제**　Flow Matching에서 현재 위치가 1이고 그 지점의 예측 속도가 4입니다. 오일러 방법으로 시간 간격 0.25만큼 진행한 위치를 구하세요. 다음 스텝에서도 속도 4를 써도 될까요?

<details>
<summary>풀이</summary>

새 위치는 1 + 0.25 × 4 = 2입니다. 속도장이 위치와 시간에 따라 달라질 수 있으므로 다음 스텝은 갱신한 위치와 시각에서 다시 예측합니다.

</details>

<a id="ch13"></a>

## 13장 이미지, 음성과 그래프의 표현

이미지를 패치로, 음성을 시간 구간으로, 그래프를 노드와 간선으로 나타냅니다. [10장](#ch10)에서 본 위치 정보가 다른 입력에서는 어떤 역할을 하는지 살펴봅니다.

패치를 평균하면 순서가 사라지고, 음성 구간의 순서를 섞으면 같은 소리도 다른 단어가 될 수 있습니다. 반면 그래프에서는 노드 번호를 바꿔도 같은 연결 관계를 보존할 수 있습니다. 입력을 표현할 때는 어떤 변화를 구별해야 하는지부터 정합니다.

- <a id="s13-1"></a>**[13.1 이미지, 언어와 영상 모델](../tracks/T2-models-training/T2.4-modality-specific-models.md#content-vision-multimodal)**<br>
  CLIP과 SigLIP에서 이미지와 문장을 같은 표현 공간에 놓는 방법을 봅니다. 생성 모델에서는 U-Net과 DiT의 구조, 이미지에 시간축을 더할 때 필요한 연산과 프레임 일관성을 비교합니다. [CME296 4강 104~108쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf#page=104)

- <a id="s13-2"></a>**[13.2 이미지 모델의 미세조정](../tracks/T2-models-training/T2.3-adaptation-alignment.md#dreambooth)**<br>
  DreamBooth에서 참조 사진 몇 장과 드문 식별 토큰으로 특정 대상을 학습합니다. 프롬프트의 배경을 바꿔도 같은 대상이 나오는지 살펴봅니다. [CME296 6강 69~71쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture6.pdf#page=69)<br>
  **연습**　참조 사진 속 개가 항상 잔디밭에 있습니다. 대상과 배경을 구별해 학습했는지 확인할 두 프롬프트를 정하세요.

- <a id="s13-3"></a>**[13.3 음향 모델과 음성 인식](../tracks/T2-models-training/T2.4-modality-specific-models.md#speech-decoding)**<br>
  음향 증거와 언어 모델의 사전확률이 같은 소리를 다른 단어열로 해석하는 과정에 어떻게 쓰이는지 봅니다.<br>
  **연습**　후보 A의 음향 가능도와 사전확률은 0.8과 0.2, B는 0.5와 0.6입니다. 두 값을 곱해 순위를 정하세요.

- <a id="s13-4"></a>**[13.4 그래프 신경망의 메시지 전달](../tracks/T2-models-training/T2.4-modality-specific-models.md#graph-message-passing)**<br>
  이웃의 특성을 모아 노드 표현을 갱신하고 한 층이 볼 수 있는 범위를 확인합니다.<br>
  **연습**　A와 B, B와 C만 연결돼 있습니다. 각 층에서 바로 이웃의 값만 받는다면 C의 초기 정보는 몇 층 뒤 A에 도달할 수 있을까요?

<details>
<summary>세부 연습 풀이</summary>

- **13.2**　같은 식별 토큰과 개의 자세를 유지하고 잔디밭과 실내처럼 배경만 바꿉니다. 개의 특징과 배경 반영 여부를 따로 채점합니다.
- **13.3**　A는 0.16, B는 0.30입니다. 음향 가능도는 A가 높지만 곱을 기준으로 하면 B가 앞섭니다.
- **13.4**　두 층이 필요합니다. 첫 층에서 B가 C의 정보를 받고 다음 층에서 A가 B로부터 받습니다.

</details>

<a id="q13"></a>

**확인 문제**　흰색 패치와 검은색 패치의 수는 같고 위치만 다른 두 이미지를 패치 벡터의 평균으로 표현했습니다. 두 이미지가 구분될 조건을 설명하세요.

<details>
<summary>풀이</summary>

각 패치가 색만 나타내면 순서를 바꿔도 평균은 같습니다. 위치별로 벡터를 따로 유지하거나 색과 위치의 결합을 반영해야 합니다. 위치 벡터를 단순히 더한 뒤 평균을 내도 두 합은 같습니다.

</details>
