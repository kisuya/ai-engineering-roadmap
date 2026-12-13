# 5부 소프트웨어와 데이터

작은 프로그램에서 시작해 입력과 권한을 검사하고 변경을 검증합니다. 앱이 읽는 문서에도 같은 원칙을 적용해 원본부터 가공 결과까지 추적합니다.

파일과 목록을 다루는 작은 함수에서 시작합니다. 개발을 돕는 AI를 다루는 21장과 [도구를 쓰는 에이전트를 직접 설계하는 27장](07-agents.md#ch27)은 같은 테스트 원칙을 공유합니다.

<a id="ch18"></a>

## 18장 재현 가능한 프로그램

같은 파일을 썼는데 동료의 집계 결과와 다릅니다. 입력을 읽는 함수와 계산하는 함수를 분리하고, 같은 결과를 얻는 데 필요한 파일과 버전을 찾습니다.

파일의 각 행을 읽는 일과 항목별 합계를 구하는 일을 분리하면 파일 없이도 작은 목록으로 계산을 시험할 수 있습니다. 오류가 생겼을 때 입력을 잘못 해석했는지 값을 잘못 누적했는지 좁혀 갈 수 있습니다.

- <a id="s18-1"></a>**[18.1 리스트와 딕셔너리](../foundations/F2-software-engineering/F2.1-programming-software-fundamentals.md#collections)**<br>
  입력 순서를 보존할 때와 키별로 건수를 셀 때 알맞은 자료구조를 고릅니다.

- <a id="s18-2"></a>**[18.2 함수 분해와 입력 검사](../foundations/F2-software-engineering/F2.1-programming-software-fundamentals.md#function-contract)**<br>
  파일 읽기, 집계, 출력 형식을 나누고 빈 입력에서 각 함수가 반환할 값을 정합니다.

- <a id="s18-3"></a>**[18.3 입력 파일, 라이브러리와 실행 재현](../foundations/F2-software-engineering/F2.1-programming-software-fundamentals.md#tech-programming)**<br>
  입력 파일, 라이브러리, 실행 명령을 기록해 다른 환경에서도 같은 결과를 재현합니다. Python 숙련도는 CS336의 선수지식입니다. [CS336 선수지식](https://cs336.stanford.edu/#content)

- <a id="s18-4"></a>**[18.4 Git 커밋, diff와 변경 이력](../foundations/F2-software-engineering/F2.1-programming-software-fundamentals.md#tech-version-control)**<br>
  변경을 커밋 단위로 나누고 diff에서 의도한 수정과 함께 바뀐 부분을 구분합니다. 이슈에서 리뷰와 병합까지 기록을 따라갑니다.

<a id="q18"></a>

**확인 문제**　지출 기록이 A 300원, B 200원, A 100원 순서로 들어왔습니다. 항목 이름을 키로 써서 매번 금액을 덮어쓰면 얼마가 사라질까요? 검산할 값을 적으세요.

<details>
<summary>풀이</summary>

A의 첫 금액 300원이 사라집니다. 항목별로 누적하면 A 400원, B 200원입니다. 합계가 입력의 합인 600원과 같은지 확인합니다.

</details>

<a id="ch19"></a>

## 19장 요구사항, 인터페이스와 권한

“본인 신청만 수정할 수 있다”를 입력, 저장 상태와 허용되는 변경으로 나눕니다. [18장](#ch18)의 함수 입력 검사에 사용자와 자원 사이의 관계를 추가합니다.

인증은 요청한 사람이 누구인지 알려 줍니다. 권한 검사는 그 사람이 특정 자원에 어떤 동작을 할 수 있는지 판단합니다. 서버는 요청에 적힌 소유자 이름을 그대로 믿지 않고 저장된 소유 정보와 인증된 사용자를 대조합니다.

- <a id="s19-1"></a>**[19.1 요구사항과 수용 조건](../foundations/F2-software-engineering/F2.3-requirements-engineering-specification.md#content-specification)**<br>
  사용자 인터뷰로 문제와 제약을 확인한 뒤, 요구 하나를 정상 입력과 예외 입력에서 관찰할 동작으로 바꿉니다. [CS193V A4](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/)

- <a id="s19-2"></a>**[19.2 충돌하는 요구와 경계값](../foundations/F2-software-engineering/F2.3-requirements-engineering-specification.md#conflicting-rules)**<br>
  두 규칙이 만나는 입력을 골라 어떤 동작을 허용할지 합의하고 예시로 남깁니다.

- <a id="s19-3"></a>**[19.3 실행 가능한 명세](../foundations/F2-software-engineering/F2.3-requirements-engineering-specification.md#tech-executable-spec)**<br>
  예제 입력, 기대 출력, 실패 조건을 테스트로 옮깁니다. AI가 만든 구현도 같은 테스트를 통과하는지 확인합니다.

- <a id="s19-4"></a>**[19.4 프로그램의 경계와 인터페이스](../foundations/F2-software-engineering/F2.2-software-architecture-design.md#tech-architecture)**<br>
  클라이언트, 서버, 외부 API가 각각 어떤 처리를 맡고 어떤 형식으로 결과를 돌려주는지 그립니다.

- <a id="s19-5"></a>**[19.5 저장 상태와 트랜잭션](../foundations/F2-software-engineering/F2.2-software-architecture-design.md#tech-state-storage)**<br>
  재시작 뒤에도 값이 남는 이유와 대여 기록과 재고를 함께 변경해야 하는 이유를 살펴봅니다. 강의 과제에서는 웹사이트에 데이터베이스를 연결합니다. [CS193V A9, 데이터베이스 연결과 기능 구현](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a9/#step-four-sign-up-for-neon)

- <a id="s19-6"></a>**[19.6 인증과 권한](../foundations/F2-software-engineering/F2.2-software-architecture-design.md#tech-oauth-identity)**<br>
  사용자가 누구인지 확인하는 단계와 해당 데이터에 접근할 수 있는지 검사하는 단계를 나눕니다. CS146S에서는 외부 API에 접속하는 MCP 서버에 OAuth를 연결합니다.

<a id="q19"></a>

**확인 문제**　로그인한 사용자가 동료의 신청 번호로 금액 변경을 요청했습니다. 인증이 성공했을 때 서버가 더 확인할 사실과 거절 뒤의 상태를 쓰세요.

<details>
<summary>풀이</summary>

신청 소유자와 현재 사용자를 대조하고 수정 권한을 확인합니다. 본인만 수정할 수 있으므로 변경을 거절하고 저장된 금액이 그대로인지 확인합니다.

</details>

<a id="ch20"></a>

## 20장 테스트, 코드 리뷰와 배포

[19장](#ch19)의 요구사항을 검증하는 테스트를 만들고, 변경 전후에 같은 입력을 넣습니다. 코드 리뷰에서 놓친 결함을 배포 전에 발견하거나 배포 후 되돌리는 절차를 살펴봅니다.

회귀 테스트는 결함이 있던 버전에서 실제로 실패해야 그 결함을 다시 잡을 수 있습니다. 경계 바로 아래, 경계 위, 경계와 같은 값을 모두 넣어 보면 비교 연산자 하나가 바꾼 동작을 구분할 수 있습니다.

- <a id="s20-1"></a>**[20.1 단위 테스트와 통합 테스트의 경계](../foundations/F2-software-engineering/F2.6-testing-verification.md#test-boundaries)**<br>
  외부 서비스 응답을 고정해 내 코드의 판단을 검사하고, 실제 연결에서 확인해야 할 동작을 따로 고릅니다.

- <a id="s20-2"></a>**[20.2 결함 재현과 회귀 테스트](../foundations/F2-software-engineering/F2.6-testing-verification.md#content-verification-delivery)**<br>
  실패한 입력과 실행 환경을 버그 보고서에 적고, 수정 전후에 같은 테스트를 돌립니다. 서버를 다시 시작한 뒤에도 기대한 결과가 나오는지 확인합니다. [CS193V A6](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a6/)

- <a id="s20-3"></a>**[20.3 정형 검증](../foundations/F2-software-engineering/F2.6-testing-verification.md#tech-formal-verification)**<br>
  가능한 상태와 상태 전이를 명시하고 불변조건을 어기는 경로가 있는지 찾습니다. 여기서는 테스트를 보완하는 심화 주제로 다룹니다.

- <a id="s20-4"></a>**[20.4 diff에서 동작 변경과 회귀 위험 찾기](../foundations/F2-software-engineering/F2.7-code-review-quality-engineering.md#tech-code-review)**<br>
  명세와 diff, 테스트를 함께 읽고 AI 리뷰가 놓친 결함과 잘못 제기한 지적을 구분합니다. 팀이 병합 전에 확인할 증거를 정합니다.

- <a id="s20-5"></a>**[20.5 정적 분석과 의존성 검사](../foundations/F2-software-engineering/F2.7-code-review-quality-engineering.md#tech-static-analysis)**<br>
  소스 코드, 라이브러리 버전, 자격 증명에서 나온 경고를 구분하고 각각 무엇을 확인해야 할지 정합니다.

- <a id="s20-6"></a>**[20.6 지속적 통합](../foundations/F2-software-engineering/F2.8-devops-ci-cd-delivery.md#tech-cicd)**<br>
  이슈에서 만든 변경을 PR에 연결하고 lint, 빌드, 테스트를 자동 실행해 실패한 단계를 식별합니다.

- <a id="s20-7"></a>**[20.7 실행 환경 격리](../foundations/F2-software-engineering/F2.8-devops-ci-cd-delivery.md#runtime-isolation)**<br>
  컨테이너와 가상 머신에서 코드가 접근할 수 있는 파일과 프로세스의 범위를 비교합니다.

- <a id="s20-8"></a>**[20.8 배포 전후 검사와 롤백](../foundations/F2-software-engineering/F2.8-devops-ci-cd-delivery.md#tech-delivery-operations)**<br>
  클라이언트와 서버의 설정을 나누고 배포 뒤 사용자 동작과 저장 상태를 검증합니다. 실패하면 이전 버전으로 되돌릴 조건을 정합니다. [CS193V A8](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a8/)

<a id="q20"></a>

**확인 문제**　“5만 원 이하 자동 승인”을 구현한 코드가 정확히 5만 원일 때 거절합니다. 수정 전 결함을 재현하고 수정 후 경계를 확인할 세 입력과 기대 결과를 쓰세요.

<details>
<summary>풀이</summary>

49,999원과 50,000원은 승인하고 50,001원은 거절합니다. 수정 전에는 가운데 사례가 실패하고 수정 후에는 세 사례가 모두 기대와 같아야 합니다.

</details>

<a id="ch21"></a>

## 21장 AI와 함께 개발하기

코딩 에이전트에게 [20장](#ch20)의 결함 수정을 맡깁니다. 어떤 코드와 테스트를 보여 줄지, 실행을 어디까지 허용할지, 개발자가 어떤 변경을 검토할지 정합니다.

코드와 테스트를 같은 도구에 맡겨 함께 바꾸면 성공 조건까지 바뀔 수 있습니다. 원래 요구사항에서 뽑은 입력과 기대 결과를 따로 보관하고, 수정된 코드에 같은 검사를 다시 적용합니다.

- <a id="s21-1"></a>**[21.1 AI와 개발자의 역할](../foundations/F2-software-engineering/F2.4-ai-native-development.md#tech-ai-native-workflow)**<br>
  조사, 설계 제안, 구현, 검사의 각 단계에서 에이전트가 바꿔도 되는 범위와 사람이 승인할 변경을 정합니다.

- <a id="s21-2"></a>**[21.2 문맥과 절차의 재사용](../foundations/F2-software-engineering/F2.4-ai-native-development.md#tech-agent-skills)**<br>
  저장소 지침에는 프로젝트 규칙을, 스킬에는 반복 작업과 스크립트를 담습니다. 같은 작업을 다시 실행해 절차가 재현되는지 확인합니다. [CS146S 3주차 과제](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week3/assignment.md)

- <a id="s21-3"></a>**[21.3 에이전트가 사용할 저장소](../foundations/F2-software-engineering/F2.5-agent-assisted-coding.md#tech-agent-context-dev)**<br>
  빌드 명령, 테스트, 작업 규칙을 찾아볼 수 있게 두고 hooks로 검사 시점을 정합니다. 준비 전후에 같은 변경을 맡겨 실패 원인을 비교합니다. [CS146S 4주차 과제](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week4/assignment.md)

- <a id="s21-4"></a>**[21.4 개발 도구의 입출력과 호출 권한](../foundations/F2-software-engineering.md#study-f2-context)**<br>
  외부 API를 MCP 도구로 감싸고 코딩 에이전트에서 호출합니다. 인증이 필요한 요청에는 OAuth를 적용합니다. [CS146S 2주차 과제](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week2/assignment.md)

- <a id="s21-5"></a>**[21.5 코딩 에이전트의 작업 루프](../foundations/F2-software-engineering/F2.5-agent-assisted-coding.md#content-coding-context)**<br>
  시스템 지시, 파일 읽기와 편집, 명령 실행, 도구 결과가 다음 모델 호출에 어떻게 들어가는지 추적합니다. [CS146S 1주차 과제](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week1/assignment.md)

- <a id="s21-6"></a>**[21.6 코딩 에이전트에 맡기기 전 저장소 점검](../foundations/F2-software-engineering/F2.9-software-factory-engineering-loops.md#tech-engineering-loops)**<br>
  저장소의 문서, 빌드, 검사 체계를 점검하고 에이전트에 작업을 맡기기 전에 보완할 곳을 정합니다. CS146S 5주차에는 점검 결과를 보고서로 씁니다. [CS146S 5주차 과제](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week5/assignment.md)

- <a id="s21-7"></a>**[21.7 비동기 개발과 Software Factory](../foundations/F2-software-engineering.md#study-f2-background)**<br>
  이슈에서 시작한 백그라운드 작업이 PR을 만들기까지 작업별 격리와 승인 시점을 정합니다. Software Factory 사례에서 사람이 작성하는 명세와 결과 평가 기준을 살펴봅니다. [CS146S 9주차 슬라이드 10~14쪽](https://docs.google.com/presentation/d/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/export/pdf#page=10)

<a id="q21"></a>

**확인 문제**　에이전트가 5만 원일 때 거절하도록 테스트를 고쳐 모든 검사를 통과했습니다. 이 변경을 병합할지 결정하고 다시 맡길 작업을 한 문장으로 적으세요.

<details>
<summary>풀이</summary>

요구사항과 충돌하므로 병합을 보류합니다. “경계값 테스트의 기대 결과는 유지하고 비교 조건을 수정해 세 입력의 실행 결과와 코드 차이를 보여 주세요.”처럼 요청할 수 있습니다.

</details>

<a id="ch22"></a>

## 22장 데이터 파이프라인과 버전 추적

교통비 규정이 바뀌었지만 검색 결과에 구판이 남아 있습니다. 원문을 수집하고 문단을 나누고 색인하는 과정에서 어떤 키가 사라졌는지 확인합니다.

문서 ID는 어느 규정인지, 버전은 언제의 내용인지, 문단 ID는 어느 구절인지 알려 줍니다. 원본 하나를 여러 문단으로 쪼개도 세 정보를 함께 남기면 답에 인용된 문장을 원문까지 거슬러 확인할 수 있습니다.

- <a id="s22-1"></a>**[22.1 수집에서 저장까지의 파이프라인](../tracks/T1-data-knowledge/T1.2-storage-pipelines.md#tech-data-pipelines)**<br>
  원문, 추출한 텍스트, 정제 결과를 어느 단계에 저장할지 정하고, 처리 실패나 재실행으로 문서가 빠지거나 두 번 들어가지 않는지 검사합니다.

- <a id="s22-2"></a>**[22.2 원문과 검색 조각을 연결하는 키](../tracks/T1-data-knowledge/T1.2-storage-pipelines.md#tech-data-storage)**<br>
  원본 문서, 검색 조각, 메타데이터의 키를 연결해 한 검색 결과에서 원문과 버전을 다시 찾을 수 있게 합니다.

- <a id="s22-3"></a>**[22.3 원문 버전에서 가공 결과까지의 계보](../tracks/T1-data-knowledge/T1.2-storage-pipelines.md#tech-data-lineage)**<br>
  수집 시점, 출처, 필터 버전을 기록하고 같은 입력과 규칙으로 데이터셋을 복원할 수 있는지 확인합니다.

- <a id="s22-4"></a>**[22.4 재수집과 중복 기록](../tracks/T1-data-knowledge/T1.2-storage-pipelines.md#idempotent-ingestion)**<br>
  같은 배치가 두 번 도착하거나 최신 행이 수정될 때 원천 ID와 버전으로 결과를 재현합니다.

**이어서 읽기**　같은 원문의 신구 버전이 검색 후보에 함께 남으면 [24장](06-retrieval.md#ch24)에서 순위와 적용 날짜를 대조합니다.

<a id="q22"></a>

**확인 문제**　문서 A의 1판과 2판에 모두 세 번째 문단이 있습니다. 두 문단을 구분하고 같은 판을 다시 수집해도 중복되지 않는 키를 정하세요.

<details>
<summary>풀이</summary>

판과 분할 규칙이 고정돼 있다면 문서 ID, 판 번호, 문단 순번을 묶습니다. 같은 키는 갱신하고 분할 규칙까지 바뀐다면 그 버전도 남깁니다. 검색 대상에서 구판을 제외하는 조건은 따로 둡니다.

</details>
