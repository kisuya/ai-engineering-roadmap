<a id="ch19"></a>

# 19장 요구사항, 인터페이스와 권한

“본인 신청만 수정할 수 있다”를 입력, 저장 상태와 허용되는 변경으로 나눕니다. [18장](18-reproducible-programs.md)의 함수 입력 검사에 사용자와 자원 사이의 관계를 추가합니다.

인증은 요청한 사람이 누구인지 알려 줍니다. 권한 검사는 그 사람이 특정 자원에 어떤 동작을 할 수 있는지 판단합니다. 서버는 요청에 적힌 소유자 이름을 그대로 믿지 않고 저장된 소유 정보와 인증된 사용자를 대조합니다.

<a id="s19-1"></a>

## 19.1 요구사항과 수용 조건

사용자 인터뷰로 문제와 제약을 확인한 뒤, 요구 하나를 정상 입력과 예외 입력에서 관찰할 동작으로 바꿉니다.

- [요구사항과 AI 개발의 수용 조건](../foundations/F2-software-engineering/F2.3-requirements-engineering-specification.md#content-specification)
- [CS193V A4](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/)

<a id="ex19-1"></a>

### 19.1 연습 문제

장비 반납일이 적힌 문서를 찾은 경우와 관련 문서를 찾지 못한 경우를 나누세요. 두 경우에 같은 질문을 던지고 기대하는 응답과 그 응답이 맞는지 확인할 방법을 한 줄씩 쓰세요.

**관련 실습**　[요구사항과 인수 조건](../foundations/F2-software-engineering/F2.3-requirements-engineering-specification.md#실습과-확인-기준)

<a id="s19-2"></a>

## 19.2 충돌하는 요구와 경계값

두 규칙이 만나는 입력을 골라 어떤 동작을 허용할지 합의하고 예시로 남깁니다.

**더 읽기**　[충돌하는 요구와 경계값](../foundations/F2-software-engineering/F2.3-requirements-engineering-specification.md#conflicting-rules)

<a id="ex19-2"></a>

### 19.2 연습 문제

‘18시까지 신청 가능’과 ‘18시부터 신청 차단’이 함께 있습니다. 언제 결과가 갈리며 무엇을 합의해야 할까요?

<details>
<summary>풀이</summary>

정확히 18시인 입력에서 갈립니다. 마감 시각의 포함 여부와 기준 시계를 정해 두 규칙에 반영합니다.

</details>

<a id="s19-3"></a>

## 19.3 실행 가능한 명세

예제 입력, 기대 출력, 실패 조건을 테스트로 옮깁니다. AI가 만든 구현도 같은 테스트를 통과하는지 확인합니다.

**더 읽기**　[Executable Specifications](../foundations/F2-software-engineering/F2.3-requirements-engineering-specification.md#tech-executable-spec)

<a id="ex19-3"></a>

### 19.3 연습 문제

반납일이 금요일이라고 명시된 입력과 반납일이 없는 입력에 대해 각각 통과할 응답을 정하세요.

<details>
<summary>풀이</summary>

첫 입력에서는 금요일이라고 답해야 합니다. 두 번째는 날짜를 만들어 내지 않고 반납일 확인에 필요한 자료를 요청해야 합니다.

</details>

<a id="s19-4"></a>

## 19.4 프로그램의 경계와 인터페이스

클라이언트, 서버, 외부 API가 각각 어떤 처리를 맡고 어떤 형식으로 결과를 돌려주는지 그립니다.

**더 읽기**　[Software Architecture & Design](../foundations/F2-software-engineering/F2.2-software-architecture-design.md#tech-architecture)

<a id="ex19-4"></a>

### 19.4 연습 문제

재고 0개와 재고 조회 실패를 모두 숫자 0으로 전달하면 화면에서 어떤 문제가 생길까요?

<details>
<summary>풀이</summary>

품절과 일시적인 장애를 구분할 수 없습니다. 정상 수량과 오류 상태를 분리해 후자에만 재조회 방법을 안내합니다.

</details>

<a id="s19-5"></a>

## 19.5 저장 상태와 트랜잭션

재시작 뒤에도 값이 남는 이유와 대여 기록과 재고를 함께 변경해야 하는 이유를 살펴봅니다. 강의 과제에서는 웹사이트에 데이터베이스를 연결합니다.

- [State, Storage & Transactions](../foundations/F2-software-engineering/F2.2-software-architecture-design.md#tech-state-storage)
- [CS193V A9, 데이터베이스 연결과 기능 구현](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a9/#step-four-sign-up-for-neon)

<a id="ex19-5"></a>

### 19.5 연습 문제

재고가 한 대입니다. 차감 직후 대여 기록 저장이 실패했습니다. 두 변경을 한 트랜잭션으로 묶었다면 실패 뒤 값은 어떻게 돼야 할까요?

<details>
<summary>풀이</summary>

두 변경 모두 취소돼 재고 한 대와 대여 기록 0건이 남습니다.

</details>

<a id="s19-6"></a>

## 19.6 인증과 권한

사용자가 누구인지 확인하는 단계와 해당 데이터에 접근할 수 있는지 검사하는 단계를 나눕니다. CS146S에서는 외부 API에 접속하는 MCP 서버에 OAuth를 연결합니다.

**더 읽기**　[Authentication & OAuth Integration](../foundations/F2-software-engineering/F2.2-software-architecture-design.md#tech-oauth-identity)

<a id="ex19-6"></a>

### 19.6 연습 문제

A가 만든 신청이 있고 B는 자기 신청만 수정할 수 있습니다. 같은 변경을 두 계정에서 요청할 때 응답과 저장 상태를 각각 어떻게 검사할까요?

<details>
<summary>풀이</summary>

같은 초기 상태에서 A의 변경은 저장돼야 합니다. B의 요청은 거절되고 A의 원래 값이 남아야 합니다.

</details>

<a id="q19"></a>

## 19장 확인 문제

로그인한 사용자가 동료의 신청 번호로 금액 변경을 요청했습니다. 인증이 성공했을 때 서버가 더 확인할 사실과 거절 뒤의 상태를 쓰세요.

<details>
<summary>풀이</summary>

신청 소유자와 현재 사용자를 대조하고 수정 권한을 확인합니다. 본인만 수정할 수 있으므로 변경을 거절하고 저장된 금액이 그대로인지 확인합니다.

</details>
