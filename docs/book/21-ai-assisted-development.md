<a id="ch21"></a>

# 21장 AI와 함께 개발하기

코딩 에이전트에게 [20장](20-testing-delivery.md)의 결함 수정을 맡깁니다. 어떤 코드와 테스트를 보여 줄지, 실행을 어디까지 허용할지, 개발자가 어떤 변경을 검토할지 정합니다.

코드와 테스트를 같은 도구에 맡겨 함께 바꾸면 성공 조건까지 바뀔 수 있습니다. 원래 요구사항에서 뽑은 입력과 기대 결과를 따로 보관하고, 수정된 코드에 같은 검사를 다시 적용합니다.

<a id="s21-1"></a>

## 21.1 AI와 개발자의 역할

조사, 설계 제안, 구현, 검사의 각 단계에서 에이전트가 바꿔도 되는 범위와 사람이 승인할 변경을 정합니다.

**더 읽기**　[AI-Native Development](../foundations/F2-software-engineering/F2.4-ai-native-development.md#tech-ai-native-workflow)

<a id="ex21-1"></a>

### 21.1 연습 문제

결함 위치를 조사하는 단계에서 에이전트가 테스트 기대값도 바꾸려 합니다. 이 단계의 산출물과 허용할 작업을 한 문장으로 쓰세요.

<details>
<summary>풀이</summary>

“관련 파일을 읽고 기존 검사를 실행해 실패 입력과 원인 후보를 보고하되 파일 수정은 승인 뒤에 시작하세요.”처럼 구분합니다.

</details>

<a id="s21-2"></a>

## 21.2 문맥과 절차의 재사용

저장소 지침에는 프로젝트 규칙을, 스킬에는 반복 작업과 스크립트를 담습니다. 같은 작업을 다시 실행해 절차가 재현되는지 확인합니다.

- [Reusable Agent Skills](../foundations/F2-software-engineering/F2.4-ai-native-development.md#tech-agent-skills)
- [CS146S 3주차 과제](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week3/assignment.md)

<a id="ex21-2"></a>

### 21.2 연습 문제

‘외부 의존성을 추가하기 전에 승인받기’와 ‘릴리스 요청이 있을 때만 변경 이력 만들기’를 저장소 지침과 스킬로 나누세요.

<details>
<summary>풀이</summary>

승인 규칙은 저장소 지침에 둡니다. 변경 이력 생성은 릴리스 요청에서만 실행할 스킬로 두고 일반 수정에서는 실행되지 않는지 검사합니다.

</details>

<a id="s21-3"></a>

## 21.3 에이전트가 사용할 저장소

빌드 명령, 테스트, 작업 규칙을 찾아볼 수 있게 두고 hooks로 검사 시점을 정합니다. 준비 전후에 같은 변경을 맡겨 실패 원인을 비교합니다.

- [Development Context & Repository Readiness](../foundations/F2-software-engineering/F2.5-agent-assisted-coding.md#tech-agent-context-dev)
- [CS146S 4주차 과제](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week4/assignment.md)

<a id="ex21-3"></a>

### 21.3 연습 문제

에이전트가 수정한 파일과 무관한 검사만 실행하고 종료했습니다. 실행 문맥과 종료 전 검사에 각각 무엇을 넣을까요?

<details>
<summary>풀이</summary>

모듈별 작업 경로와 검사 명령을 문서에 적습니다. 종료 전에는 변경한 모듈의 검사 결과가 있는지 확인합니다.

</details>

<a id="s21-4"></a>

## 21.4 개발 도구의 입출력과 호출 권한

외부 API를 MCP 도구로 감싸고 코딩 에이전트에서 호출합니다. 인증이 필요한 요청에는 OAuth를 적용합니다.

- [개발 문맥과 재사용 절차](../foundations/F2-software-engineering.md#study-f2-context)
- [CS146S 2주차 과제](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week2/assignment.md)

<a id="ex21-4"></a>

### 21.4 연습 문제

이슈 제목을 조회하는 도구가 댓글 작성도 요청합니다. 목적에 필요한 입력과 권한은 무엇인가요?

<details>
<summary>풀이</summary>

저장소와 이슈 번호를 받아 해당 이슈를 읽을 권한만 있으면 됩니다. 댓글 쓰기는 별도 기능입니다.

</details>

<a id="s21-5"></a>

## 21.5 코딩 에이전트의 작업 루프

에이전트는 파일을 읽고 수정한 뒤 테스트 결과를 받아 다음 행동을 고릅니다. 개발자는 이 과정에서 **무엇을 바꿔도 되는지**와 **무엇으로 성공을 판정할지**를 정합니다.

가령 앱이 ‘재고 없음’과 ‘조회 실패’를 모두 ‘0개’로 표시합니다. 에이전트가 화면에서 ‘0개’를 ‘재고 확인 불가’로 일괄 교체했습니다. 조회에 실패한 화면만 검사했다면 수정이 끝난 것처럼 보입니다. 정상적으로 조회한 재고가 0개일 때는 오히려 안내가 틀립니다.

| 변경 전에 정한 입력 | 사용자에게 보여야 할 결과 |
| --- | --- |
| 조회 성공, 재고 0개 | 재고 없음 |
| 조회 성공, 재고 3개 | 3개 |
| 조회 실패 | 재고 확인 불가 |

세 조건을 [19.4의 인터페이스](19-software-design-access-control.md#s19-4)와 대조하세요. 서버 응답에서 이미 두 상태를 구별할 수 없다면 화면의 문구만 고쳐서는 세 검사를 모두 통과할 수 없습니다.

이 사례에서 개발자가 정할 일은 검사 기준입니다. 에이전트가 편집할 파일을 찾고 명령 결과를 해석하는 과정은 [30.1 코딩 에이전트](30-coding-computer-use.md#s30-1)에서 이어집니다.

- [Coding Agent의 문맥과 재사용 절차](../foundations/F2-software-engineering/F2.5-agent-assisted-coding.md#content-coding-context)
- [CS146S 1주차 과제](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week1/assignment.md)
- [Agentic Engineering 5장](https://www.oreilly.com/library/view/agentic-engineering/0642572392291/ch05.html)과 [13장](https://www.oreilly.com/library/view/agentic-engineering/0642572392291/ch13.html)에서 명세를 쓰는 시점과 변경 결과를 검토하는 시점을 비교하세요. 출간 전 공개본으로, 전체 본문은 구독이 필요할 수 있습니다.

<a id="ex21-5"></a>

### 21.5 연습 문제

직접 준비한 작은 저장소에서 고칠 기능 하나를 선택하세요. 실행 명령과 수정해도 되는 파일, 통과해야 할 검사를 적고 에이전트에게 변경을 요청하세요. 변경 내역을 읽고 직접 실행한 검사와 아직 확인하지 못한 부분을 나눠 기록하세요.

실습용 저장소가 없으면 위 재고 사례에서 ‘0개’를 ‘재고 확인 불가’로 바꾼 변경을 검토하세요. 어느 입력에서 문제가 남는지 적고, 변경 전후의 동작을 구분할 검사를 하나 제안하세요.

<details>
<summary>재고 사례 풀이</summary>

재고가 실제로 0개인 상품을 조회합니다. 서버가 성공과 수량 0을 반환했다면 ‘재고 없음’이 보여야 합니다. 같은 상품에서 조회 실패를 재현해 ‘재고 확인 불가’가 보이는지도 검사합니다. 두 경우에 같은 문구가 나오면 상태를 구분하지 못한 것입니다.

</details>

**관련 실습**　[작업 지시와 변경 검토](../foundations/F2-software-engineering/F2.5-agent-assisted-coding.md#실습과-확인-기준)

<a id="s21-6"></a>

## 21.6 코딩 에이전트에 맡기기 전 저장소 점검

저장소의 문서, 빌드, 검사 체계를 점검하고 에이전트에 작업을 맡기기 전에 보완할 곳을 정합니다. CS146S 5주차에는 점검 결과를 보고서로 씁니다.

- [Software Factory & Engineering Loops](../foundations/F2-software-engineering/F2.9-software-factory-engineering-loops.md#tech-engineering-loops)
- [CS146S 5주차 과제](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week5/assignment.md)

<a id="ex21-6"></a>

### 21.6 연습 문제

설치와 테스트 명령은 있지만 기존 개발자의 환경에서만 통과합니다. 무엇을 추가로 기록하고 어떻게 확인할까요?

<details>
<summary>풀이</summary>

필요한 런타임 버전과 설정, 초기 데이터 준비 방법을 적고 새 복사본에서 같은 검사를 반복합니다.

</details>

<a id="s21-7"></a>

## 21.7 비동기 개발과 Software Factory

이슈에서 시작한 백그라운드 작업이 PR을 만들기까지 작업별 격리와 승인 시점을 정합니다. Software Factory 사례에서 사람이 작성하는 명세와 결과 평가 기준을 살펴봅니다.

- [비동기 개발과 Software Factory](../foundations/F2-software-engineering.md#study-f2-background)
- [CS146S 9주차 슬라이드 10~14쪽](https://docs.google.com/presentation/d/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/export/pdf#page=10)

<a id="ex21-7"></a>

### 21.7 연습 문제

독립된 두 작업이 같은 함수의 반환 형식을 다르게 고쳤습니다. 각 브랜치의 검사만으로 둘 다 병합할 수 있을까요?

<details>
<summary>풀이</summary>

먼저 반환 계약을 합의합니다. 첫 변경에 맞춰 두 번째를 조정하고 결합한 상태에서 호출부까지 다시 검사합니다.

</details>

<a id="q21"></a>

## 21장 확인 문제

5만 원 이하의 신청은 자동 승인해야 합니다. 코드는 정확히 5만 원인 신청을 거절합니다. 에이전트가 코드 대신 테스트의 기대 결과를 ‘승인’에서 ‘거절’로 바꾸자 모든 검사가 통과했습니다. 이 변경을 병합할지 결정하고 다시 맡길 작업을 한 문장으로 적으세요.

<details>
<summary>풀이</summary>

병합을 보류합니다. 테스트가 결함을 정답으로 인정하게 됐기 때문입니다. “5만 원의 기대 결과를 ‘승인’으로 되돌리고 코드의 비교 조건을 고친 뒤, 49,999원과 50,000원은 승인되고 50,001원은 거절되는지 확인해 주세요.”

</details>
