<a id="ch20"></a>

# 20장 테스트, 코드 리뷰와 배포

[19장](19-software-design-access-control.md)의 요구사항을 검증하는 테스트를 만들고, 변경 전후에 같은 입력을 넣습니다. 코드 리뷰에서 놓친 결함을 배포 전에 발견하거나 배포 후 되돌리는 절차를 살펴봅니다.

회귀 테스트는 결함이 있던 버전에서 실제로 실패해야 그 결함을 다시 잡을 수 있습니다. 경계 바로 아래, 경계 위, 경계와 같은 값을 모두 넣어 보면 비교 연산자 하나가 바꾼 동작을 구분할 수 있습니다.

<a id="s20-1"></a>

## 20.1 단위 테스트와 통합 테스트의 경계

외부 서비스 응답을 고정해 내 코드의 판단을 검사하고, 실제 연결에서 확인해야 할 동작을 따로 고릅니다.

**더 읽기**　[단위 테스트와 통합 테스트의 경계](../foundations/F2-software-engineering/F2.6-testing-verification.md#test-boundaries)

<a id="ex20-1"></a>

### 20.1 연습 문제

모의 API에서 품절일 때 주문을 차단했습니다. 이 결과만으로 실제 API의 응답 형식이 바뀌어도 동작한다고 할 수 있을까요?

<details>
<summary>풀이</summary>

모의 응답에 대한 분기만 확인했습니다. 실제 응답이 약속한 필드와 자료형을 지키는지는 연결 시험으로 확인합니다.

</details>

<a id="s20-2"></a>

## 20.2 결함 재현과 회귀 테스트

실패한 입력과 실행 환경을 버그 보고서에 적고, 수정 전후에 같은 테스트를 돌립니다. 서버를 다시 시작한 뒤에도 기대한 결과가 나오는지 확인합니다.

- [상태, 보안과 배포 결과 검증](../foundations/F2-software-engineering/F2.6-testing-verification.md#content-verification-delivery)
- [CS193V A6](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a6/)

<a id="ex20-2"></a>

### 20.2 연습 문제

상태를 저장하는 앱에서 재시작 뒤 데이터가 사라지는 문제를 조사합니다. 사용자, 입력, 초기 상태를 고정한 뒤 로컬과 배포 환경에서 재시작 전후의 값을 비교하세요. 수정 뒤 같은 결함을 잡을 테스트를 적으세요.

**관련 실습**　[결함 재현과 회귀 테스트](../foundations/F2-software-engineering/F2.6-testing-verification.md#실습과-확인-기준)

<a id="s20-3"></a>

## 20.3 정형 검증

가능한 상태와 상태 전이를 명시하고 불변조건을 어기는 경로가 있는지 찾습니다. 여기서는 테스트를 보완하는 심화 주제로 다룹니다.

**더 읽기**　[Formal Methods & Verification](../foundations/F2-software-engineering/F2.6-testing-verification.md#tech-formal-verification)

<a id="ex20-3"></a>

### 20.3 연습 문제

재고가 한 대이고 대여할 때마다 무조건 한 대를 뺍니다. 재고가 음수가 되지 않는다는 조건을 깨는 가장 짧은 경로는 무엇인가요?

<details>
<summary>풀이</summary>

반납 없이 두 번 대여하면 1, 0, −1 순서로 바뀝니다. 재고가 양수일 때만 차감을 허용해야 합니다.

</details>

<a id="s20-4"></a>

## 20.4 diff에서 동작 변경과 회귀 위험 찾기

명세와 diff, 테스트를 함께 읽고 AI 리뷰가 놓친 결함과 잘못 제기한 지적을 구분합니다. 팀이 병합 전에 확인할 증거를 정합니다.

**더 읽기**　[Code Review & Quality Engineering](../foundations/F2-software-engineering/F2.7-code-review-quality-engineering.md#tech-code-review)

<a id="ex20-4"></a>

### 20.4 연습 문제

명세는 ‘정원까지 허용’입니다. 구현이 인원과 정원이 같을 때 거절하도록 바뀌고 테스트도 거절을 기대하도록 바뀌었습니다. 리뷰에서 어느 근거를 제시할까요?

<details>
<summary>풀이</summary>

원래 명세와 정원 경계의 예를 근거로 두 변경을 모두 지적합니다. 바뀐 테스트를 통과해도 명세를 만족하지 않습니다.

</details>

<a id="s20-5"></a>

## 20.5 정적 분석과 의존성 검사

소스 코드, 라이브러리 버전, 자격 증명에서 나온 경고를 구분하고 각각 무엇을 확인해야 할지 정합니다.

**더 읽기**　[Static Analysis & Secure Coding](../foundations/F2-software-engineering/F2.7-code-review-quality-engineering.md#tech-static-analysis)

<a id="ex20-5"></a>

### 20.5 연습 문제

값이 비어 있을 수 있다는 경고와 패키지 버전 경고가 동시에 나왔습니다. 각각 어디를 먼저 확인할까요?

<details>
<summary>풀이</summary>

앞의 경고는 값이 전달되는 경로와 빈 값 처리 분기, 뒤의 경고는 잠금 파일과 실제 설치 버전을 확인합니다.

</details>

<a id="s20-6"></a>

## 20.6 지속적 통합

이슈에서 만든 변경을 PR에 연결하고 lint, 빌드, 테스트를 자동 실행해 실패한 단계를 식별합니다.

**더 읽기**　[DevOps & CI/CD](../foundations/F2-software-engineering/F2.8-devops-ci-cd-delivery.md#tech-cicd)

<a id="ex20-6"></a>

### 20.6 연습 문제

빌드는 성공했고 린트에서 중단됐습니다. 테스트 실패가 0건이면 전체 검사를 통과했나요?

<details>
<summary>풀이</summary>

테스트가 실행되지 않았습니다. 린트 문제를 고친 뒤 테스트의 실행 건수와 결과를 확인합니다.

</details>

<a id="s20-7"></a>

## 20.7 실행 환경 격리

컨테이너와 가상 머신에서 코드가 접근할 수 있는 파일과 프로세스의 범위를 비교합니다.

**더 읽기**　[컨테이너와 가상 머신](../foundations/F2-software-engineering/F2.8-devops-ci-cd-delivery.md#runtime-isolation)

<a id="ex20-7"></a>

### 20.7 연습 문제

두 작업을 별도 컨테이너에서 실행하지만 같은 폴더의 result.csv에 씁니다. 나중에 끝난 작업이 앞의 결과를 덮으면 무엇을 바꿀까요?

<details>
<summary>풀이</summary>

작업별 출력 경로나 볼륨을 분리합니다. 실행 환경을 나눠도 같은 쓰기 경로를 공유하면 충돌할 수 있습니다.

</details>

<a id="s20-8"></a>

## 20.8 배포 전후 검사와 롤백

클라이언트와 서버의 설정을 나누고 배포 뒤 사용자 동작과 저장 상태를 검증합니다. 실패하면 이전 버전으로 되돌릴 조건을 정합니다.

- [Release & Delivery Operations](../foundations/F2-software-engineering/F2.8-devops-ci-cd-delivery.md#tech-delivery-operations)
- [CS193V A8](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a8/)

<a id="ex20-8"></a>

### 20.8 연습 문제

이전 버전은 재시작해도 대여 기록을 유지합니다. 새 버전은 화면에 저장 성공을 표시하지만 재시작하면 기록이 사라집니다. 배포를 계속할 수 있을까요?

<details>
<summary>풀이</summary>

저장 조건을 위반했으므로 배포를 중단합니다. 데이터 호환성을 확인한 뒤 이전 버전으로 복구하고 누락된 기록을 대조합니다.

</details>

<a id="q20"></a>

## 20장 확인 문제

“5만 원 이하 자동 승인”을 구현한 코드가 정확히 5만 원일 때 거절합니다. 수정 전 결함을 재현하고 수정 후 경계를 확인할 세 입력과 기대 결과를 쓰세요.

<details>
<summary>풀이</summary>

49,999원과 50,000원은 승인하고 50,001원은 거절합니다. 수정 전에는 가운데 사례가 실패하고 수정 후에는 세 사례가 모두 기대와 같아야 합니다.

</details>
