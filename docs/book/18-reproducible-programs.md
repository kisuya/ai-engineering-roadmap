<a id="ch18"></a>

# 18장 재현 가능한 프로그램

프로그램의 입력과 권한을 검사하고 변경 전후의 동작을 비교합니다. 앱이 읽는 문서에도 같은 원칙을 적용해 원본부터 가공 결과까지 추적합니다.

파일과 목록을 다루는 작은 함수에서 시작합니다. 개발을 돕는 AI를 다루는 21장과 [도구를 쓰는 에이전트를 직접 설계하는 27장](27-tool-use-execution.md)은 같은 테스트 원칙을 공유합니다.

같은 파일을 썼는데 동료의 집계 결과와 다릅니다. 입력을 읽는 함수와 계산하는 함수를 분리하고, 같은 결과를 얻는 데 필요한 파일과 버전을 찾습니다.

파일의 각 행을 읽는 일과 항목별 합계를 구하는 일을 분리하면 파일 없이도 작은 목록으로 계산을 시험할 수 있습니다. 오류가 생겼을 때 입력을 잘못 해석했는지 값을 잘못 누적했는지 좁혀 갈 수 있습니다.

<a id="s18-1"></a>

## 18.1 리스트와 딕셔너리

입력 순서를 보존할 때와 키별로 건수를 셀 때 알맞은 자료구조를 고릅니다.

**더 읽기**　[리스트와 딕셔너리](../foundations/F2-software-engineering/F2.1-programming-software-fundamentals.md#collections)

<a id="ex18-1"></a>

### 18.1 연습 문제

문의가 배송, 결제, 배송 순으로 왔습니다. 유형별 건수만 저장하면 원래 순서를 복구할 수 있을까요?

<details>
<summary>풀이</summary>

배송 2건, 결제 1건으로는 순서를 알 수 없습니다. 원본 순서가 필요하면 목록이나 순번을 남깁니다.

</details>

<a id="s18-2"></a>

## 18.2 함수 분해와 입력 검사

파일 읽기, 집계, 출력 형식을 나누고 빈 입력에서 각 함수가 반환할 값을 정합니다.

**더 읽기**　[함수 분해와 입력 검사](../foundations/F2-software-engineering/F2.1-programming-software-fundamentals.md#function-contract)

<a id="ex18-2"></a>

### 18.2 연습 문제

집계 함수가 유형별 건수를 딕셔너리로 반환합니다. 파일이 비었을 때와 파일을 열 수 없을 때 똑같이 빈 딕셔너리를 반환해도 될까요?

<details>
<summary>풀이</summary>

빈 파일은 정상 결과로 빈 딕셔너리를 반환할 수 있습니다. 파일 열기 실패는 별도 오류로 알려야 구분됩니다.

</details>

<a id="s18-3"></a>

## 18.3 입력 파일, 라이브러리와 실행 재현

입력 파일, 라이브러리, 실행 명령을 기록해 다른 환경에서도 같은 결과를 재현합니다. Python 숙련도는 CS336의 선수지식입니다.

- [Programming & Python](../foundations/F2-software-engineering/F2.1-programming-software-fundamentals.md#tech-programming)
- [CS336 선수지식](https://cs336.stanford.edu/#content)

<a id="ex18-3"></a>

### 18.3 연습 문제

같은 커밋과 같은 명령을 사용했지만 총건수가 다릅니다. 코드를 고치기 전에 무엇을 비교할까요?

<details>
<summary>풀이</summary>

실제로 읽은 입력의 경로와 내용, Python과 의존성 버전, 실행 설정을 비교합니다.

</details>

<a id="s18-4"></a>

## 18.4 Git 커밋, diff와 변경 이력

변경을 커밋 단위로 나누고 diff에서 의도한 수정과 함께 바뀐 부분을 구분합니다. 이슈에서 리뷰와 병합까지 기록을 따라갑니다.

**더 읽기**　[Version Control & Collaboration](../foundations/F2-software-engineering/F2.1-programming-software-fundamentals.md#tech-version-control)

<a id="ex18-4"></a>

### 18.4 연습 문제

집계 오류를 고치면서 전체 파일을 재정렬했습니다. 오류 수정만 검토할 수 있게 변경을 어떻게 나눌까요?

<details>
<summary>풀이</summary>

결함을 재현하는 테스트와 동작 수정은 함께 두고, 동작을 바꾸지 않는 재정렬은 별도 커밋으로 분리합니다.

</details>

<a id="q18"></a>

## 18장 확인 문제

지출 기록이 A 300원, B 200원, A 100원 순서로 들어왔습니다. 항목 이름을 키로 써서 매번 금액을 덮어쓰면 얼마가 사라질까요? 검산할 값을 적으세요.

<details>
<summary>풀이</summary>

A의 첫 금액 300원이 사라집니다. 항목별로 누적하면 A 400원, B 200원입니다. 합계가 입력의 합인 600원과 같은지 확인합니다.

</details>
