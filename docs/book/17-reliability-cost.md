<a id="ch17"></a>

# 17장 용량 계획, 장애 복구와 비용

[16장](16-inference-serving.md)의 응답 시간만으로는 서비스의 신뢰성을 판단하기 어렵습니다. 가용성 목표를 정하고 요청 폭주와 장애가 발생했을 때 남은 여유를 계산합니다.

요청 수로 가용성을 정의했다면 허용할 수 있는 실패 건수는 전체 요청 수에 목표 실패율을 곱한 값입니다. 같은 길이의 장애라도 요청이 몰린 시간대에 발생하면 이 예산을 더 많이 소모합니다.

<a id="s17-1"></a>

## 17.1 GPU 클러스터와 용량 계획

모델 하나가 어느 GPU에 들어가는지 판단하고, 지연 목표를 만족할 때 측정한 장치당 처리량으로 평상시와 장애 시 필요한 장치 수를 계산합니다.

**더 읽기**　[GPU Cluster Infrastructure](../tracks/T3-systems-inference/T3.4-infrastructure-operations.md#tech-gpu-clusters)

<a id="ex17-1"></a>

### 17.1 연습 문제

한 장치가 초당 12건을 처리합니다. 한 대가 멈춰도 초당 30건을 감당하려면 최소 몇 대가 필요할까요?

<details>
<summary>풀이</summary>

정상 장치가 최소 세 대여야 하므로 여유분 한 대를 더해 총 네 대입니다.

</details>

<a id="s17-2"></a>

## 17.2 가용성 목표와 오류 예산

성공률 목표가 99.9%라면 요청 1만 건 중 10건까지 실패할 수 있습니다. 이 한도가 **오류 예산**입니다. 성공 조건에 ‘2초 안에 응답’을 넣으면 답은 맞았지만 늦은 요청도 예산을 씁니다. 한 요청이 여러 조건을 어겨도 실패한 요청은 한 건입니다.

[Google SRE Workbook의 Implementing SLOs](https://sre.google/workbook/implementing-slos/)에서 Reliability Targets and Error Budgets를 읽고, 성공의 정의가 달라지면 어떤 기록을 다시 세야 할지 확인하세요.

**더 읽기**　[가용성 목표와 오류 예산](../tracks/T3-systems-inference/T3.4-infrastructure-operations.md#error-budget)

<a id="ex17-2"></a>

### 17.2 연습 문제

요청 1만 건 중 99%가 2초 안에 성공해야 합니다. 오류 30건과 2초를 넘긴 성공 60건이 있다면 몇 건의 여유가 남나요?

<details>
<summary>풀이</summary>

허용 한도 100건에서 서로 겹치지 않는 90건을 빼면 10건이 남습니다.

</details>

<a id="s17-3"></a>

## 17.3 SLO와 장애 복구

같은 요청을 두 부하 수준에서 실행해 p95 지연과 오류율을 비교합니다. 서비스를 중단했다가 복구한 뒤 정상 응답까지 걸린 시간을 잽니다.

**더 읽기**　[추론 서비스 부하 측정과 장애 복구](../tracks/T3-systems-inference.md#serving-lab)

<a id="ex17-3"></a>

### 17.3 연습 문제

두 부하 모두 p95가 1초 이하여야 합니다. 복구 후 각각 0.7초와 1.3초입니다. 전체 부하를 바로 받아도 될까요?

<details>
<summary>풀이</summary>

높은 부하에서 기준을 넘겼습니다. 전체 유입을 재개하기 전에 해당 부하에서 다시 통과해야 합니다.

</details>

<a id="s17-4"></a>

## 17.4 추론 비용

배치를 키우면 건당 비용과 대기 시간이 어떻게 바뀌는지 계산합니다. 목표 지연을 만족한 요청 수를 분모로 삼아 운영 설정을 비교합니다.

**더 읽기**　[Inference Cost Optimization](../tracks/T3-systems-inference/T3.4-infrastructure-operations.md#tech-inference-economics)

<a id="ex17-4"></a>

### 17.4 연습 문제

직접 준비한 추론 서비스에 같은 요청 집합을 두 가지 부하로 보냅니다. 허용 오류율과 p95 지연 목표를 먼저 정하고, 각각의 총비용을 처리 건수로 나눠 단가를 구하세요. 단가가 낮은 설정에서도 두 목표를 지켰나요?

**관련 실습**　[실습 환경과 측정 항목](../tracks/T3-systems-inference.md#serving-lab)

<a id="q17"></a>

## 17장 확인 문제

유효 요청 10만 건에 성공률 99.9%를 약속했습니다. 이미 85건이 실패했습니다. 같은 집계 기간에 20건이 더 실패하면 목표를 지킬 수 있을까요?

<details>
<summary>풀이</summary>

실패 예산은 100건이고 남은 예산은 15건입니다. 20건이 더 실패하면 105건으로 예산을 5건 넘깁니다. 이 계산은 전체 요청 수가 10만 건일 때의 결과입니다.

</details>
