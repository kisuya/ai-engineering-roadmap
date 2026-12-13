<a id="ch09"></a>

# 9장 훈련 말뭉치와 평가셋 오염

웹 문서가 토큰이 되고 다음 토큰의 확률로 바뀌는 과정을 따라갑니다. 언어 모델의 훈련 목표를 이미지 생성, 음성 인식과 그래프 예측에 쓰이는 목표와 비교합니다.

언어 모델 구현에는 행렬 곱과 역전파가 필요합니다. [7장](07-neural-networks-optimization.md)에서 손실과 기울기를 먼저 계산해 볼 수 있습니다.

같은 기사가 주소와 제목만 바뀌어 여러 사이트에 실립니다. 수집, 중복 제거, 분할 순서에 따라 모델이 시험에서 이미 본 문장을 만날 수 있습니다.

수집한 문서 수가 늘어도 서로 다른 내용이 같은 만큼 늘지는 않습니다. 복사본은 특정 문장에 더 큰 훈련 비중을 주고, 평가셋에 섞이면 새로운 내용에 대한 성능과 이미 본 문장을 기억한 효과를 구분하기 어렵게 만듭니다.

<a id="s9-1"></a>

## 9.1 웹에서 훈련 말뭉치 만들기

Common Crawl HTML에서 본문을 추출한 뒤 언어와 문서 품질을 판별하고 개인정보를 가립니다. CS336 A4에서는 정제한 데이터로 모델을 훈련해 검증 손실을 비교합니다.

- [훈련 데이터의 수집과 파이프라인](../tracks/T1-data-knowledge/T1.1-data-lifecycle-quality.md#content-training-data)
- [CS336 A4](https://raw.githubusercontent.com/stanford-cs336/assignment4-data/0555bea66369872d912652debf10b115ca0688c8/cs336_assignment4_data.pdf)

<a id="ex9-1"></a>

### 9.1 연습 문제

세 문서에서 `main` 태그 안의 텍스트만 추출하세요. 각 행에 원본 ID, 출처, 본문을 적고, 같은 내용이 어느 경로로 들어왔는지 비교하세요.

- A 장비 안내서　`<main>반납은 금요일</main>`
- B 공지 게시판　`<nav>홈</nav><main>반납은 금요일</main>`
- C 대여 약관　`<main>반납은 월요일</main>`

**관련 실습**　[본문 추출과 출처 기록](../tracks/T1-data-knowledge/T1.1-data-lifecycle-quality.md#lab-training-data)

<a id="s9-2"></a>

## 9.2 필터링, 중복 제거와 데이터 혼합

품질 필터와 중복 제거를 거치면 어떤 출처가 줄어드는지 확인합니다. 남은 자료의 비율을 그대로 쓸 때와 출처별로 다르게 뽑을 때의 훈련 데이터 구성을 비교합니다.

**더 읽기**　[필터링, 중복 제거와 데이터 혼합](../tracks/T1-data-knowledge/T1.1-data-lifecycle-quality.md#corpus-composition)

<a id="ex9-2"></a>

### 9.2 연습 문제

[9.1의 문서 A, B, C](#ex9-1)에 공지 게시판의 D(`<nav>홈</nav>`)를 더합니다. 본문이 비어 있으면 버리고, 본문이 같으면 첫 문서만 남기세요. 공지 게시판의 두 글은 각각 왜 빠졌나요? A와 비슷하다는 이유로 C까지 지우면 어떤 정보를 잃나요?

**관련 실습**　[품질 필터와 중복 제거](../tracks/T1-data-knowledge/T1.1-data-lifecycle-quality.md#lab-t1-quality)

<a id="s9-3"></a>

## 9.3 근사 중복과 평가셋 오염

표현만 조금 바뀐 문서가 훈련셋과 평가셋에 함께 남는 경우를 찾아 분할 단위를 고릅니다.

**더 읽기**　[근사 중복과 평가셋 오염](../tracks/T1-data-knowledge/T1.1-data-lifecycle-quality.md#split-contamination)

<a id="ex9-3"></a>

### 9.3 연습 문제

요청 R1은 첫 호출에 실패한 뒤 사람이 교정해 두 번째에 성공했습니다. R2는 첫 시도에 성공했습니다. R1을 개선 자료로 쓰고 R2로 평가할 때 세 번의 시도를 어떻게 나눌까요? 사람의 교정과 도구 실행 결과를 구분해 기록하세요.

**관련 실습**　[에이전트 실행 기록 분할](../tracks/T1-data-knowledge/T1.1-data-lifecycle-quality.md#lab-t1-traces)

## Stanford 과제

[CS336 2026년 봄 A4](../resources/courses/CS336-2026-spring.md#a4)에서 웹 문서의 본문 추출, 필터링과 중복 제거를 구현합니다.

<a id="q09"></a>

## 9장 확인 문제

원문은 훈련셋에, 첫 문단만 바뀐 전재본은 평가셋에 있습니다. URL 비교가 실패한 이유와 두 문서를 다시 분할하는 방법을 적으세요.

<details>
<summary>풀이</summary>

URL은 본문의 유사성을 알려 주지 않습니다. 공통 구절로 근사 중복 후보를 찾고 원문을 대조한 뒤 같은 문서 묶음을 한쪽에만 둡니다. 평가셋을 고정했다면 훈련 쪽 복사본을 제거합니다.

</details>
