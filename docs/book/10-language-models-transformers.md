<a id="ch10"></a>

# 10장 토큰에서 Transformer까지

문자열을 토큰 ID로 바꾼 뒤 임베딩, Attention, 출력 분포를 차례로 추적합니다. 텐서 축과 softmax는 [7장](07-neural-networks-optimization.md)에서 확인할 수 있습니다.

토큰 ID는 어휘표의 주소입니다. 임베딩은 이 주소에서 꺼낸 벡터이고, Attention은 각 위치에서 어떤 앞선 토큰의 정보를 얼마나 반영할지 결정합니다. 다음 토큰 예측에서는 정답을 한 칸 뒤에 두고 미래의 토큰을 가립니다.

<a id="s10-1"></a>

## 10.1 토큰화와 BPE

Unicode 문자열을 UTF-8 바이트로 바꾸고 자주 이웃하는 쌍을 병합해 어휘를 만듭니다. 같은 뜻의 문장을 여러 언어로 인코딩하면 토큰 수와 처리 비용이 달라집니다.

**더 읽기**　[토큰화와 임베딩](../tracks/T2-models-training/T2.1-model-architectures.md#content-representations)

<a id="ex10-1"></a>

### 10.1 연습 문제

말뭉치 `ab`, `ab`, `ac`에서 단어 경계를 넘지 않고 가장 자주 나오는 문자 쌍 하나를 병합하세요. 어휘 ID가 `a=0, b=1, c=2, ab=3`일 때 `abac`를 인코딩하고 다시 문자열로 복원하세요.

**관련 실습**　[병합표에서 임베딩까지](../tracks/T2-models-training/T2.1-model-architectures.md#lab-bpe)

<a id="s10-2"></a>

## 10.2 단어 임베딩

동시 출현 행렬에서 얻은 단어 벡터와 GloVe 벡터의 최근접 이웃을 비교하고, 어떤 의미 관계가 거리와 방향에 나타나는지 살펴봅니다.

- [Embeddings](../tracks/T2-models-training/T2.1-model-architectures.md#tech-embeddings)
- [CS224N A1 노트북 ZIP](https://web.stanford.edu/class/cs224n/assignments_w26/a1.zip)

<a id="ex10-2"></a>

### 10.2 연습 문제

토큰 ID가 차례로 3, 0, 2입니다. ID 0부터 3까지의 벡터가 (1, 0), (0, 1), (−1, 0), (1, −1)일 때 첫 행과 전체 행렬의 크기를 쓰세요.

<details>
<summary>풀이</summary>

첫 토큰 ID가 3이므로 첫 행은 (1, −1)입니다. 토큰 세 개에 특성이 두 개씩 있어 3×2 행렬입니다.

</details>

<a id="s10-3"></a>

## 10.3 다음 토큰 예측과 문장 생성

다음 토큰의 확률로 문장을 생성하는 과정을 따라가며, 파라미터를 바꾸는 훈련과 문맥을 바꿔 답을 얻는 추론을 구분합니다.

**더 읽기**　[LLM의 동작과 활용의 경계](../foundations/F1-ai-computational/F1.3-machine-learning-neural-foundations.md#content-llm-foundations)

<a id="ex10-3"></a>

### 10.3 연습 문제

세 문장 ‘회의 시작’, ‘회의 연기’, ‘회의 시작’을 공백 단위로 나눕니다. 관측한 빈도로 ‘회의’ 다음에 ‘시작’과 ‘연기’가 올 확률을 각각 구하세요.

**관련 실습**　[다음 토큰 예측 실습](../foundations/F1-ai-computational/F1.3-machine-learning-neural-foundations.md#lab-llm-foundations)

<a id="s10-4"></a>

## 10.4 Transformer의 순전파

임베딩에서 시작해 causal self-attention, RoPE, 피드포워드 층을 거쳐 다음 토큰의 점수를 계산합니다. CS336 A1은 토크나이저와 모델을 직접 구현하고 작은 말뭉치에서 훈련하는 과제입니다.

[Hands-On Large Language Models 3장 공개 노트북](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models/blob/main/chapter03/Chapter%203%20-%20Looking%20Inside%20LLMs.ipynb)에서 이미 훈련된 모델의 내부를 살펴본 뒤 [CS336 A1 26쪽](https://raw.githubusercontent.com/stanford-cs336/assignment1-basics/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf#page=26)으로 넘어가세요. 이번에는 한 위치가 어느 토큰까지 볼 수 있는지 직접 구현합니다.

- [Attention, Transformer와 모델 구조](../tracks/T2-models-training/T2.1-model-architectures.md#content-transformer)
- [CS336 A1 전체 과제](https://raw.githubusercontent.com/stanford-cs336/assignment1-basics/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf)

<a id="ex10-4"></a>

### 10.4 연습 문제

세 위치의 Attention 점수는 모두 0이고 value는 `[2, 6, 10]`입니다. 각 위치에서 미래 토큰을 가리고 나머지 값의 평균을 구하세요. 마지막 값을 100으로 바꾸면 어느 출력이 달라지나요? 마스크를 제거한 경우도 비교하세요.

**관련 실습**　[미래 토큰을 가리는 마스크](../tracks/T2-models-training/T2.1-model-architectures.md#lab-causal)

<a id="s10-5"></a>

## 10.5 Attention 구조와 MoE의 연산 비용

MHA, GQA, MQA에서 KV 캐시 크기를 계산합니다. MoE에서는 전체 expert 수와 토큰마다 실행할 expert 수를 따로 바꿔 파라미터 수와 연산량을 비교합니다.

**더 읽기**　[Neural Architectures & Mixture of Experts](../tracks/T2-models-training/T2.1-model-architectures.md#tech-model-architectures)

<a id="ex10-5"></a>

### 10.5 연습 문제

Query head가 8개일 때 MHA는 KV head 8개, GQA는 2개, MQA는 1개를 씁니다. 두 층에서 각 head의 K와 V에 각각 원소 4개를 2바이트씩 저장합니다. 패딩을 제외한 캐시가 512바이트라면 어떤 구조에 8토큰이 들어갈까요?

**관련 실습**　[KV head 수로 검산하기](../tracks/T2-models-training/T2.1-model-architectures.md#mha-gqa-mqa에서-공유하는-것)

<a id="s10-6"></a>

## 10.6 언어 모델의 생성 방식

RNN과 Transformer가 앞선 문맥을 사용하는 방식을 비교합니다. 자기회귀 생성과 마스크 예측을 구분하고 temperature와 샘플링 전략을 바꿔 출력 분포를 관찰합니다.

**더 읽기**　[Language Model의 생성 과정](../tracks/T2-models-training.md#study-t2-generation)

<a id="ex10-6"></a>

### 10.6 연습 문제

토큰 A와 B의 로짓은 `ln(4)`와 0입니다. 온도가 1일 때와 2일 때의 확률을 계산하세요. Top-p가 0.75라면 각 경우에 어떤 토큰을 뽑을 수 있나요?

**관련 실습**　[온도와 top-p로 다음 토큰 고르기](../tracks/T2-models-training/T2.1-model-architectures.md#lab-decoding)

<a id="s10-7"></a>

## 10.7 문맥 속 근거와 생성한 답 검산

같은 질문에 회의 일정을 넣었을 때와 뺐을 때를 비교합니다. 모델이 문장을 끝까지 생성했어도 회의 날짜를 확인할 근거가 있는지는 따로 판단합니다.

**더 읽기**　[예측 확률과 문맥 속 근거](../foundations/F1-ai-computational/F1.3-machine-learning-neural-foundations.md#lab-llm-foundations)

<a id="ex10-7"></a>

### 10.7 연습 문제

가중치를 고정하고 입력의 한도만 5만 원에서 7만 원으로 바꾸자 답도 바뀌었습니다. 이 결과로 미세조정이 일어났다고 할 수 있을까요?

<details>
<summary>풀이</summary>

입력 문맥이 달라졌습니다. 파라미터를 갱신하지 않았으므로 미세조정으로 볼 수 없습니다.

</details>

## Stanford 과제

[CS336 2026년 봄 A1](../resources/courses/CS336-2026-spring.md#a1)에서는 토크나이저와 Transformer를 구현합니다. 코드를 작성하기 전에 [실행 환경과 선수지식](../resources/courses/CS336-2026-spring.md#prerequisites)을 확인하세요.

<a id="q10"></a>

## 10장 확인 문제

네 토큰 A B C D로 다음 토큰 예측을 훈련합니다. 입력과 목표를 한 칸 어긋나게 놓고, B 위치가 볼 수 있는 토큰을 적으세요.

<details>
<summary>풀이</summary>

입력은 A B C, 목표는 B C D입니다. 인과 마스크를 쓰면 B 위치에서 A와 B까지 볼 수 있습니다. C가 보이면 예측해야 할 답이 입력에 노출됩니다.

</details>
