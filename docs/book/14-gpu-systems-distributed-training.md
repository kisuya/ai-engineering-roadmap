<a id="ch14"></a>

# 14장 GPU 병목과 분산 훈련

훈련 한 스텝과 요청 한 건이 GPU에서 소비하는 시간과 메모리를 따집니다. 같은 모델을 더 많은 사용자에게 제공할 때 품질과 비용이 어떻게 달라지는지 확인합니다.

[10장](10-language-models-transformers.md)의 Attention과 토큰 생성 구조를 사용합니다. GPU 없이도 각 장의 계산 문제를 풀 수 있습니다.

[7장](07-neural-networks-optimization.md)의 역전파를 여러 GPU로 나누면 기울기를 교환하는 시간이 추가됩니다. 계산, 메모리 이동과 통신 중 어떤 구간이 전체 시간을 결정하는지 찾습니다.

한 단계의 실행 시간은 모든 연산의 소요 시간을 단순히 더한 값과 다를 수 있습니다. 마지막 층의 기울기가 준비되면 이를 다른 GPU에 보내는 동안 앞쪽 층의 기울기를 계산할 수 있습니다. 다음 단계가 실제로 기다린 시간을 측정해야 합니다.

<a id="s14-1"></a>

## 14.1 GPU 성능 모델

텐서 연산의 FLOPs와 이동하는 바이트 수를 세어 연산 집약도를 구합니다. Roofline 모델에서 연산 처리량과 메모리 대역폭 중 어떤 제약이 실행 시간을 결정하는지 판단합니다.

- [GPU & Parallel Computing](../tracks/T3-systems-inference/T3.1-compute-training-systems.md#tech-gpu-computing)
- [CS349E 지정 읽기 1장](https://jax-ml.github.io/scaling-book/roofline/)

<a id="ex14-1"></a>

### 14.1 연습 문제

최대 처리량이 100 GFLOP/s이고 대역폭이 20 GB/s인 GPU가 2 GFLOP를 계산합니다. 계산과 전송이 완전히 겹친다고 가정하세요. 전송량을 0.8 GB에서 0.2 GB로 줄이면 실행 시간의 하한과 병목은 어떻게 바뀌나요?

**관련 실습**　[계산 시간과 메모리 전송 시간 비교](../tracks/T3-systems-inference/T3.3-kernels-compression.md#lab-roofline)

<a id="s14-2"></a>

## 14.2 텐서 배치와 커널 융합

CuTe의 layout이 텐서 인덱스를 메모리 주소에 대응시키는 방식을 봅니다. 여러 연산을 한 커널에 합칠 때 줄어드는 메모리 전송과 늘어나는 레지스터 사용을 비교합니다.

**더 읽기**　[GPU Kernel과 Attention 최적화](../tracks/T3-systems-inference.md#study-t3-kernels)

<a id="ex14-2"></a>

### 14.2 연습 문제

두 커널 사이에서 4바이트 원소 1,024개를 한 번씩 쓰고 읽습니다. 커널을 합쳐 이 왕복을 없애면 전송량이 얼마나 줄까요?

<details>
<summary>풀이</summary>

4 × 1,024 × 2 = 8,192바이트를 아낍니다. 최종 출력을 쓰는 비용은 남습니다.

</details>

<a id="s14-3"></a>

## 14.3 GPU 커널과 FlashAttention

프로파일러로 느린 연산을 찾고, attention을 타일로 나눠 중간 행렬의 메모리 왕복을 줄입니다. CS336 A2에서는 Triton 구현의 정확성과 속도, 분산 훈련의 메모리 사용량을 측정합니다.

- [GPU 계산, 커널과 성능 측정](../tracks/T3-systems-inference/T3.3-kernels-compression.md#content-gpu-kernels)
- [CS336 A2](https://raw.githubusercontent.com/stanford-cs336/assignment2-systems/14e12255ce2f3ef010da1acd844be8aeceaf542d/cs336_assignment2_systems.pdf)

<a id="ex14-3"></a>

### 14.3 연습 문제

Attention 점수는 모두 0이고 value는 `[2, 4, 10]`입니다. `[2, 4]`와 `[10]`으로 나눠 구한 두 평균을 다시 평균 내세요. 전체 평균과 다른 이유를 설명하고, 타일마다 무엇을 저장하면 원래 결과를 얻는지 적으세요.

**관련 실습**　[Attention을 나눠 계산하고 기준값과 대조하기](../tracks/T3-systems-inference/T3.3-kernels-compression.md#lab-attention-tiles)

<a id="s14-4"></a>

## 14.4 그래프 컴파일과 성능 측정

같은 연산을 eager 모드와 컴파일 모드로 실행해 첫 호출 비용과 반복 실행 시간을 분리합니다.

**더 읽기**　[그래프 컴파일과 성능 측정](../tracks/T3-systems-inference/T3.3-kernels-compression.md#compile-benchmark)

<a id="ex14-4"></a>

### 14.4 연습 문제

일반 실행은 회당 10ms입니다. 컴파일에 60ms가 한 번 들고 그 뒤 회당 4ms라면 몇 회부터 컴파일 쪽이 더 빠를까요?

<details>
<summary>풀이</summary>

회당 6ms를 아껴 10회에서 두 방식이 100ms로 같습니다. 11회부터 컴파일 쪽이 빠릅니다.

</details>

<a id="s14-5"></a>

## 14.5 역전파 계산과 통신 겹치기

그래디언트가 준비되는 순서에 맞춰 통신을 시작하고, 계산이 끝난 뒤 기다리는 시간이 얼마나 줄어드는지 봅니다.

**더 읽기**　[역전파 계산과 통신 겹치기](../tracks/T3-systems-inference/T3.1-compute-training-systems.md#overlap-allreduce)

<a id="ex14-5"></a>

### 14.5 연습 문제

역전파가 80ms에 끝납니다. 30ms가 걸리는 통신을 60ms에 시작할 때 다른 지연이 없다면 전체 작업은 언제 끝날까요?

<details>
<summary>풀이</summary>

통신은 90ms에 끝납니다. 20ms가 겹치고 역전파 뒤에 통신 10ms가 남습니다.

</details>

<a id="s14-6"></a>

## 14.6 분산 훈련과 복구

데이터, 텐서, 파이프라인 병렬화에서 나뉘는 것과 통신하는 것을 그립니다. 가중치, 옵티마이저 상태, 학습 스텝을 함께 저장해 중단된 훈련을 이어갑니다.

**더 읽기**　[분산 훈련과 체크포인트](../tracks/T3-systems-inference/T3.1-compute-training-systems.md#content-distributed-training)

<a id="ex14-6"></a>

### 14.6 연습 문제

같은 수의 샘플을 처리한 두 작업자의 평균 기울기는 각각 1과 3입니다. 가중치 w=10, 모멘텀 v=2에서 `v새 = 0.5v + 전체 평균 기울기`, `w새 = w − 0.1 × v새`를 적용합니다. 복구할 때 v를 0으로 초기화하면 다음 가중치가 얼마나 달라지나요?

**관련 실습**　[두 작업자의 기울기를 합치고 훈련 재개하기](../tracks/T3-systems-inference/T3.1-compute-training-systems.md#lab-resume)

## Stanford 과제

[CS336 2026년 봄 A2](../resources/courses/CS336-2026-spring.md#a2)에서 성능을 측정하고 분산 훈련을 실험합니다.

<a id="q14"></a>

## 14장 확인 문제

역전파 80ms와 통신 40ms가 순차적으로 진행됩니다. 이 중 30ms를 겹치면 전체 시간은 얼마일까요? 통신 비용 자체도 줄었나요?

<details>
<summary>풀이</summary>

전체는 80 + 40 − 30 = 90ms입니다. 통신은 여전히 40ms 걸리며, 계산이 끝난 뒤 따로 기다리는 시간이 10ms로 줄었습니다.

</details>
