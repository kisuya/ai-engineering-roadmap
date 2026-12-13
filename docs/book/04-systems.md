# 4부 AI 시스템과 추론

훈련 한 스텝과 요청 한 건이 GPU에서 소비하는 시간과 메모리를 따집니다. 같은 모델을 더 많은 사용자에게 제공할 때 품질과 비용이 어떻게 달라지는지 확인합니다.

[10장](03-models.md#ch10)의 Attention과 토큰 생성 구조를 사용합니다. GPU 없이도 각 장의 계산 문제를 풀 수 있습니다.

<a id="ch14"></a>

## 14장 GPU 병목과 분산 훈련

[7장](02-learning.md#ch07)의 역전파를 여러 GPU로 나누면 기울기를 교환하는 시간이 추가됩니다. 계산, 메모리 이동과 통신 중 어떤 구간이 전체 시간을 결정하는지 찾습니다.

한 단계의 실행 시간은 모든 연산의 소요 시간을 단순히 더한 값과 다를 수 있습니다. 마지막 층의 기울기가 준비되면 이를 다른 GPU에 보내는 동안 앞쪽 층의 기울기를 계산할 수 있습니다. 다음 단계가 실제로 기다린 시간을 측정해야 합니다.

- <a id="s14-1"></a>**[14.1 GPU 성능 모델](../tracks/T3-systems-inference/T3.1-compute-training-systems.md#tech-gpu-computing)**<br>
  텐서 연산의 FLOPs와 이동하는 바이트 수를 세어 연산 집약도를 구합니다. Roofline 모델에서 연산 처리량과 메모리 대역폭 중 어떤 제약이 실행 시간을 결정하는지 판단합니다. [CS349E 지정 읽기 1장](https://jax-ml.github.io/scaling-book/roofline/)

- <a id="s14-2"></a>**[14.2 텐서 배치와 커널 융합](../tracks/T3-systems-inference.md#study-t3-kernels)**<br>
  CuTe의 layout이 텐서 인덱스를 메모리 주소에 대응시키는 방식을 봅니다. 여러 연산을 한 커널에 합칠 때 줄어드는 메모리 전송과 늘어나는 레지스터 사용을 비교합니다.<br>
  **연습**　두 커널 사이에서 4바이트 원소 1,024개를 한 번씩 쓰고 읽습니다. 커널을 합쳐 이 왕복을 없애면 전송량이 얼마나 줄까요?

- <a id="s14-3"></a>**[14.3 GPU 커널과 FlashAttention](../tracks/T3-systems-inference/T3.3-kernels-compression.md#content-gpu-kernels)**<br>
  프로파일러로 느린 연산을 찾고, attention을 타일로 나눠 중간 행렬의 메모리 왕복을 줄입니다. CS336 A2에서는 Triton 구현의 정확성과 속도, 분산 훈련의 메모리 사용량을 측정합니다. [CS336 A2](https://raw.githubusercontent.com/stanford-cs336/assignment2-systems/14e12255ce2f3ef010da1acd844be8aeceaf542d/cs336_assignment2_systems.pdf)

- <a id="s14-4"></a>**[14.4 그래프 컴파일과 성능 측정](../tracks/T3-systems-inference/T3.3-kernels-compression.md#compile-benchmark)**<br>
  같은 연산을 eager 모드와 컴파일 모드로 실행해 첫 호출 비용과 반복 실행 시간을 분리합니다.<br>
  **연습**　일반 실행은 회당 10ms입니다. 컴파일에 60ms가 한 번 들고 그 뒤 회당 4ms라면 몇 회부터 컴파일 쪽이 더 빠를까요?

- <a id="s14-5"></a>**[14.5 역전파 계산과 통신 겹치기](../tracks/T3-systems-inference/T3.1-compute-training-systems.md#overlap-allreduce)**<br>
  그래디언트가 준비되는 순서에 맞춰 통신을 시작하고, 계산이 끝난 뒤 기다리는 시간이 얼마나 줄어드는지 봅니다.<br>
  **연습**　역전파가 80ms에 끝납니다. 30ms가 걸리는 통신을 60ms에 시작할 때 다른 지연이 없다면 전체 작업은 언제 끝날까요?

- <a id="s14-6"></a>**[14.6 분산 훈련과 복구](../tracks/T3-systems-inference/T3.1-compute-training-systems.md#content-distributed-training)**<br>
  데이터, 텐서, 파이프라인 병렬화에서 나뉘는 것과 통신하는 것을 그립니다. 가중치, 옵티마이저 상태, 학습 스텝을 함께 저장해 중단된 훈련을 이어갑니다.

**Stanford 과제**　[CS336 2026년 봄 A2](../resources/courses/CS336-2026-spring.md#a2)에서 성능을 측정하고 분산 훈련을 실험합니다.

<details>
<summary>세부 연습 풀이</summary>

- **14.2**　4 × 1,024 × 2 = 8,192바이트를 아낍니다. 최종 출력을 쓰는 비용은 남습니다.
- **14.4**　회당 6ms를 아껴 10회에서 두 방식이 100ms로 같습니다. 11회부터 컴파일 쪽이 빠릅니다.
- **14.5**　통신은 90ms에 끝납니다. 20ms가 겹치고 역전파 뒤에 통신 10ms가 남습니다.

</details>

<a id="q14"></a>

**확인 문제**　역전파 80ms와 통신 40ms가 순차적으로 진행됩니다. 이 중 30ms를 겹치면 전체 시간은 얼마일까요? 통신 비용 자체도 줄었나요?

<details>
<summary>풀이</summary>

전체는 80 + 40 − 30 = 90ms입니다. 통신은 여전히 40ms 걸리며, 계산이 끝난 뒤 따로 기다리는 시간이 10ms로 줄었습니다.

</details>

<a id="ch15"></a>

## 15장 양자화와 모델 압축

가중치를 더 적은 비트로 저장하면 메모리가 얼마나 줄어들까요? 표현 범위를 벗어나는 값, 추가로 저장할 정보와 실제 커널의 동작을 따로 확인합니다.

양자화는 실수를 제한된 수의 값으로 근사합니다. 같은 비트 수에서 하나의 큰 이상치까지 담도록 범위를 넓히면 작은 값 사이의 차이가 사라질 수 있습니다. 압축 전후에 같은 입력을 넣어 출력 오차를 함께 측정하는 이유입니다.

- <a id="s15-1"></a>**[15.1 정밀도 변경 전후의 저장량과 출력 오차](../tracks/T3-systems-inference/T3.5-quantization-model-compression.md#content-quantization-compilers)**<br>
  가중치 정밀도를 낮출 때 저장 공간과 수치 오차를 비교합니다. 같은 입력에서 정밀도를 바꾼 경우와 실행 코드만 바꾼 경우를 따로 측정합니다. [CS349E 강의 일정](https://cs349e.github.io/)

- <a id="s15-2"></a>**[15.2 이상치와 혼합 정밀도](../tracks/T3-systems-inference/T3.5-quantization-model-compression.md#mixed-precision)**<br>
  큰 값 몇 개가 양자화 간격에 미치는 영향을 살펴보고 어떤 연산을 높은 정밀도로 남길지 비교합니다.<br>
  **연습**　최대 절댓값을 127로 나눠 간격을 정합니다. 이상치를 분리해 최댓값이 127에서 1.27로 줄면 간격은 어떻게 바뀔까요?

- <a id="s15-3"></a>**[15.3 가중치 희소성과 실제 비용](../tracks/T3-systems-inference/T3.5-quantization-model-compression.md#sparsity)**<br>
  값이 0인 가중치가 늘어도 저장 형식과 커널이 이를 활용해야 자원이 줄어드는 이유를 봅니다.<br>
  **연습**　2바이트 값 100개 중 60개만 남기고 각 값에 위치 2바이트를 붙였습니다. 저장량이 줄었나요?

<details>
<summary>세부 연습 풀이</summary>

- **15.2**　간격은 1에서 0.01로 줄어듭니다. 이상치를 별도로 저장하는 비용도 포함해야 합니다.
- **15.3**　원본은 200바이트, 새 표현은 60 × 4 = 240바이트입니다. 이 방식에서는 50개 미만이 남아야 더 작습니다.

</details>

<a id="q15"></a>

**확인 문제**　가중치 10억 개를 16비트에서 4비트로 바꿉니다. 가중치 자체의 저장량을 비교하고 서비스 메모리도 같은 비율로 줄어드는지 판단하세요.

<details>
<summary>풀이</summary>

10진 단위로 2GB에서 0.5GB로 줄어듭니다. 양자화 스케일, 활성값과 KV Cache는 별도로 계산해야 하므로 전체 메모리가 4분의 1이라고 단정할 수 없습니다.

</details>

<a id="ch16"></a>

## 16장 토큰 생성과 추론 서빙

[10장](03-models.md#ch10)의 Transformer가 긴 입력을 처음 읽는 구간과 다음 토큰을 하나씩 생성하는 구간을 나눕니다. 배치가 커질 때 처리량과 개별 요청의 대기 시간이 어떻게 달라지는지 비교합니다.

Prefill은 입력 토큰을 한꺼번에 처리하고, Decode는 앞서 생성한 토큰에 이어 다음 토큰을 만듭니다. KV Cache를 쓰면 이전 토큰의 키와 값을 다시 구하지 않아도 됩니다. 대신 대화가 길어질수록 저장할 값이 늘어납니다.

- <a id="s16-1"></a>**[16.1 Prefill, Decode와 KV Cache](../tracks/T3-systems-inference/T3.2-serving-decoding.md#content-serving-cache)**<br>
  긴 입력을 한꺼번에 처리하는 시간과 토큰을 하나씩 생성하는 시간을 따로 잽니다. KV 캐시의 크기, PagedAttention, 배치 스케줄링이 동시 요청 수와 지연에 미치는 영향을 봅니다. [CS349E 지정 읽기 7장](https://jax-ml.github.io/scaling-book/inference/)

- <a id="s16-2"></a>**[16.2 배치 크기, 대기 시간과 처리량](../tracks/T3-systems-inference/T3.2-serving-decoding.md#batch-latency)**<br>
  같은 토큰 수라도 배치를 채우는 동안 기다린 시간과 GPU에서 실행한 시간을 나눠 봅니다.<br>
  **연습**　대기 없이 한 건을 20ms에 처리하거나 네 건을 40ms에 처리합니다. 배치를 쉬지 않고 반복하면 각각 초당 몇 건을 처리할까요?

- <a id="s16-3"></a>**[16.3 분산 추론](../tracks/T3-systems-inference/T3.2-serving-decoding.md#tech-distributed-inference)**<br>
  모델을 장치에 나누거나 prefill과 decode를 서로 다른 서버에 배치할 때 통신량, 처리량, 첫 토큰 지연이 어떻게 달라지는지 비교합니다.<br>
  **연습**　한 장치에서 60ms가 걸립니다. 두 장치에 나눠 병렬 연산이 35ms, 이어서 통신이 30ms라면 지연 시간은 줄까요?

- <a id="s16-4"></a>**[16.4 Speculative Decoding](../tracks/T3-systems-inference/T3.2-serving-decoding.md#content-speculative-decoding)**<br>
  작은 모델이 제안한 여러 토큰을 목표 모델로 검증합니다. 후보 채택률과 검증 비용을 함께 보고 어떤 조건에서 생성이 빨라지는지 판단합니다.

<details>
<summary>세부 연습 풀이</summary>

- **16.2**　초당 50건과 100건입니다. 두 번째 방식의 배치당 처리 시간은 두 배입니다.
- **16.3**　겹치지 않으므로 65ms가 걸립니다. 통신이 25ms보다 짧아야 단일 장치보다 빠릅니다.

</details>

<a id="q16"></a>

**확인 문제**　요청 후 첫 토큰까지 400ms, 이후 토큰 간격이 20ms로 일정합니다. 총 51개 토큰이 도착할 때까지 걸린 시간과 첫 토큰을 기다린 시간을 구분하세요.

<details>
<summary>풀이</summary>

첫 토큰은 400ms에 도착합니다. 뒤에 남은 간격은 50개이므로 마지막 토큰은 400 + 50 × 20 = 1,400ms에 도착합니다.

</details>

<a id="ch17"></a>

## 17장 용량 계획, 장애 복구와 비용

[16장](#ch16)의 응답 시간만으로는 서비스의 신뢰성을 판단하기 어렵습니다. 가용성 목표를 정하고 요청 폭주와 장애가 발생했을 때 남은 여유를 계산합니다.

요청 수로 가용성을 정의했다면 허용할 수 있는 실패 건수는 전체 요청 수에 목표 실패율을 곱한 값입니다. 같은 길이의 장애라도 요청이 몰린 시간대에 발생하면 이 예산을 더 많이 소모합니다.

- <a id="s17-1"></a>**[17.1 GPU 클러스터와 용량 계획](../tracks/T3-systems-inference/T3.4-infrastructure-operations.md#tech-gpu-clusters)**<br>
  모델 하나가 어느 GPU에 들어가는지 판단하고, 지연 목표를 만족할 때 측정한 장치당 처리량으로 평상시와 장애 시 필요한 장치 수를 계산합니다.<br>
  **연습**　한 장치가 초당 12건을 처리합니다. 한 대가 멈춰도 초당 30건을 감당하려면 최소 몇 대가 필요할까요?

- <a id="s17-2"></a>**[17.2 가용성 목표와 오류 예산](../tracks/T3-systems-inference/T3.4-infrastructure-operations.md#error-budget)**<br>
  전체 요청에서 허용할 실패 건수를 구하고, 지연 기준까지 포함하면 운영 판단이 어떻게 바뀌는지 봅니다.<br>
  **연습**　요청 1만 건 중 99%가 2초 안에 성공해야 합니다. 오류 30건과 2초를 넘긴 성공 60건이 있다면 몇 건의 여유가 남나요?

- <a id="s17-3"></a>**[17.3 SLO와 장애 복구](../tracks/T3-systems-inference.md#serving-lab)**<br>
  같은 요청을 두 부하 수준에서 실행해 p95 지연과 오류율을 비교합니다. 서비스를 중단했다가 복구한 뒤 정상 응답까지 걸린 시간을 잽니다.<br>
  **연습**　두 부하 모두 p95가 1초 이하여야 합니다. 복구 후 각각 0.7초와 1.3초입니다. 전체 부하를 바로 받아도 될까요?

- <a id="s17-4"></a>**[17.4 추론 비용](../tracks/T3-systems-inference/T3.4-infrastructure-operations.md#tech-inference-economics)**<br>
  배치를 키우면 건당 비용과 대기 시간이 어떻게 바뀌는지 계산합니다. 목표 지연을 만족한 요청 수를 분모로 삼아 운영 설정을 비교합니다.

<details>
<summary>세부 연습 풀이</summary>

- **17.1**　정상 장치가 최소 세 대여야 하므로 여유분 한 대를 더해 총 네 대입니다.
- **17.2**　허용 한도 100건에서 서로 겹치지 않는 90건을 빼면 10건이 남습니다.
- **17.3**　높은 부하에서 기준을 넘겼습니다. 전체 유입을 재개하기 전에 해당 부하에서 다시 통과해야 합니다.

</details>

<a id="q17"></a>

**확인 문제**　유효 요청 10만 건에 성공률 99.9%를 약속했습니다. 이미 85건이 실패했습니다. 같은 집계 기간에 20건이 더 실패하면 목표를 지킬 수 있을까요?

<details>
<summary>풀이</summary>

실패 예산은 100건이고 남은 예산은 15건입니다. 20건이 더 실패하면 105건으로 예산을 5건 넘깁니다. 이 계산은 전체 요청 수가 10만 건일 때의 결과입니다.

</details>
