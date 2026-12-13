<a id="ch16"></a>

# 16장 토큰 생성과 추론 서빙

[10장](10-language-models-transformers.md)의 Transformer가 긴 입력을 처음 읽는 구간과 다음 토큰을 하나씩 생성하는 구간을 나눕니다. 배치가 커질 때 처리량과 개별 요청의 대기 시간이 어떻게 달라지는지 비교합니다.

Prefill은 입력 토큰을 한꺼번에 처리하고, Decode는 앞서 생성한 토큰에 이어 다음 토큰을 만듭니다. KV Cache를 쓰면 이전 토큰의 키와 값을 다시 구하지 않아도 됩니다. 대신 대화가 길어질수록 저장할 값이 늘어납니다.

<a id="s16-1"></a>

## 16.1 Prefill, Decode와 KV Cache

긴 입력을 한꺼번에 처리하는 시간과 토큰을 하나씩 생성하는 시간을 따로 잽니다. KV 캐시의 크기, PagedAttention, 배치 스케줄링이 동시 요청 수와 지연에 미치는 영향을 봅니다.

- [모델 서빙, Prefill/Decode와 KV Cache](../tracks/T3-systems-inference/T3.2-serving-decoding.md#content-serving-cache)
- [CS349E 지정 읽기 7장](https://jax-ml.github.io/scaling-book/inference/)

<a id="ex16-1"></a>

### 16.1 연습 문제

요청은 0 ms에 도착했고 토큰은 40, 60, 80 ms에 왔습니다. 첫 토큰 지연과 이후 평균 간격을 구하세요. 두 층에서 층마다 KV head가 2개이고 head 차원이 4라면 K와 V를 원소당 2바이트로 저장할 때 토큰당 몇 바이트가 필요한가요?

**관련 실습**　[응답 기록에서 지연과 KV 캐시 용량 계산하기](../tracks/T3-systems-inference/T3.2-serving-decoding.md#lab-ttft-kv)

<a id="s16-2"></a>

## 16.2 배치 크기, 대기 시간과 처리량

같은 토큰 수라도 배치를 채우는 동안 기다린 시간과 GPU에서 실행한 시간을 나눠 봅니다.

**더 읽기**　[배치 크기, 대기 시간과 처리량](../tracks/T3-systems-inference/T3.2-serving-decoding.md#batch-latency)

<a id="ex16-2"></a>

### 16.2 연습 문제

대기 없이 한 건을 20ms에 처리하거나 네 건을 40ms에 처리합니다. 배치를 쉬지 않고 반복하면 각각 초당 몇 건을 처리할까요?

<details>
<summary>풀이</summary>

초당 50건과 100건입니다. 두 번째 방식의 배치당 처리 시간은 두 배입니다.

</details>

<a id="s16-3"></a>

## 16.3 분산 추론

모델을 장치에 나누거나 prefill과 decode를 서로 다른 서버에 배치할 때 통신량, 처리량, 첫 토큰 지연이 어떻게 달라지는지 비교합니다.

**더 읽기**　[Distributed Inference](../tracks/T3-systems-inference/T3.2-serving-decoding.md#tech-distributed-inference)

<a id="ex16-3"></a>

### 16.3 연습 문제

한 장치에서 60ms가 걸립니다. 두 장치에 나눠 병렬 연산이 35ms, 이어서 통신이 30ms라면 지연 시간은 줄까요?

<details>
<summary>풀이</summary>

겹치지 않으므로 65ms가 걸립니다. 통신이 25ms보다 짧아야 단일 장치보다 빠릅니다.

</details>

<a id="s16-4"></a>

## 16.4 Speculative Decoding

작은 모델이 제안한 여러 토큰을 목표 모델로 검증합니다. 후보 채택률과 검증 비용을 함께 보고 어떤 조건에서 생성이 빨라지는지 판단합니다.

**더 읽기**　[Speculative Decoding의 후보와 검증](../tracks/T3-systems-inference/T3.2-serving-decoding.md#content-speculative-decoding)

<a id="ex16-4"></a>

### 16.4 연습 문제

초안 모델이 ‘가, 나, 다’를 제안했습니다. 목표 모델은 첫 토큰으로 ‘가’, 그다음으로 ‘라’를 고릅니다. 초안 생성에 총 3 ms, 일괄 검증에 5 ms가 들었습니다. 확정된 토큰을 적고, 목표 모델이 토큰당 5 ms씩 들여 혼자 생성할 때와 시간을 비교하세요.

**관련 실습**　[후보 토큰과 검증 비용 비교](../tracks/T3-systems-inference/T3.2-serving-decoding.md#lab-draft-verify)

<a id="q16"></a>

## 16장 확인 문제

요청 후 첫 토큰까지 400ms, 이후 토큰 간격이 20ms로 일정합니다. 총 51개 토큰이 도착할 때까지 걸린 시간과 첫 토큰을 기다린 시간을 구분하세요.

<details>
<summary>풀이</summary>

첫 토큰은 400ms에 도착합니다. 뒤에 남은 간격은 50개이므로 마지막 토큰은 400 + 50 × 20 = 1,400ms에 도착합니다.

</details>
