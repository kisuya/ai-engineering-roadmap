# 1부 AI로 풀 문제와 판단

행사 추천부터 예산 승인까지 한 가지 결정을 따라갑니다. 모델에 맡길 일, 답을 확인할 자료, 최종 결정을 내릴 사람을 정합니다.

한 번의 결정에 들어가는 예측, 계산과 판단을 구분합니다. 이 부분은 수식이나 코드 없이 읽을 수 있습니다.

<a id="ch01"></a>

## 1장 예측과 생성, AI에 맡길 일

“팀 행사 장소를 골라 줘”라는 요청에는 여러 일이 섞여 있습니다. 후보 소개문을 쓰고, 참석 인원을 예상하고, 예산을 계산하는 일은 각각 어떻게 확인할까요?

예측은 과거의 신청 인원과 실제 참석 인원의 관계를 새 행사에 적용하는 일입니다. 생성은 행사 조건을 바탕으로 안내문에 들어갈 표현을 만들어 내는 일입니다. 반면 참가비 총액은 단가와 인원이 정해지면 곱셈으로 확인할 수 있습니다. 같은 답변 안에서도 숫자마다 확인 방법이 다릅니다.

- <a id="s1-1"></a>**[1.1 학습 데이터에서 예측과 생성까지](../foundations/F0-ai-problem-solving.md#uc-literacy-mechanism)**<br>
  데이터에서 배운 패턴이 예측이나 문장 생성으로 이어지는 과정을 그립니다.

- <a id="s1-2"></a>**[1.2 유창한 답에서 오류와 불확실성 찾기](../foundations/F0-ai-problem-solving.md#uc-literacy-limits)**<br>
  답을 사실, 추정, 미확인 주장으로 나누고 원문에서 확인할 부분을 표시합니다.

- <a id="s1-3"></a>**[1.3 직접 수행과 AI 위임의 선택 기준](../foundations/F0-ai-problem-solving.md#uc-literacy-choice)**<br>
  같은 일을 직접 할 때와 AI에 맡길 때의 정확도, 검토 시간, 오류 비용을 비교합니다.

- <a id="s1-4"></a>**[1.4 지시문에 담을 목표, 자료와 역할](../foundations/F0-ai-problem-solving.md#uc-collab-context)**<br>
  목표, 참고 자료, 제약, 기대하는 출력 형식을 한 요청에 담습니다.

- <a id="s1-5"></a>**[1.5 두 제안을 같은 기준으로 비교하기](../foundations/F0-ai-problem-solving.md#uc-collab-compare)**<br>
  두 제안을 같은 기준으로 검토하고 어떤 근거 때문에 제안을 고쳤는지 남깁니다.

[팀 행사 비교 실습](../foundations/F0-ai-problem-solving.md#팀-학습-행사-비교)에서는 정원과 예산에 제한 시간까지 더해 세 조건을 동시에 검사합니다.

<a id="q01"></a>

**확인 문제**　12명이 1인당 3만 원짜리 행사에 참가합니다. 모델은 “총 33만 원이어서 예산 35만 원 안에 든다”고 답했습니다. 잘못된 주장 두 개를 찾아 바로잡고, 모델에 다시 맡겨도 될 일을 하나 고르세요.

<details>
<summary>풀이</summary>

참가비는 36만 원이고 예산보다 1만 원 많습니다. 금액은 산식으로 검산합니다. 다른 후보를 요청하는 메일 초안은 모델에 맡길 수 있습니다.

</details>

<a id="ch02"></a>

## 2장 사용자의 문제와 성공 기준

“챗봇이 필요하다”는 말만으로는 무엇을 개선할지 알기 어렵습니다. 사용자가 최근 시도한 일과 포기한 지점을 찾아 성공을 관찰할 방법을 정합니다.

최근 예약을 취소한 사람에게 “추천 기능을 쓰시겠어요?”라고 물으면 의향을 듣게 됩니다. “마지막으로 어느 화면에서 예약을 포기했나요?”라고 물으면 관찰할 행동과 장애물을 찾을 수 있습니다. 그 행동을 성공 기준의 출발점으로 삼습니다.

- <a id="s2-1"></a>**[2.1 사용자의 문제와 겉으로 드러난 증상](../foundations/F0-ai-problem-solving.md#uc-problem-need)**<br>
  사용자 인터뷰에서 불편을 겪은 사람과 그때 하려던 일을 찾아 문제를 한 문장으로 씁니다.

- <a id="s2-2"></a>**[2.2 인터뷰에서 실제 필요 찾기](../tracks/T6-product-transformation/T6.1-opportunity-discovery.md#interview-evidence)**<br>
  기능 요청을 그대로 채택하기 전에 사용자가 최근 겪은 일과 지금 쓰는 해결책을 확인합니다.

- <a id="s2-3"></a>**[2.3 알려진 제약과 검증이 필요한 가정](../foundations/F0-ai-problem-solving.md#uc-problem-constraints)**<br>
  예산, 시간, 사용할 수 있는 자료를 확인하고 아직 검증할 가정을 분리합니다.

- <a id="s2-4"></a>**[2.4 문제 발견과 AI 적합성](../tracks/T6-product-transformation/T6.1-opportunity-discovery.md#content-discovery)**<br>
  인터뷰에서 사용자가 달성하려는 일, 현재 대안, 실패 비용을 찾습니다. MS&E 203 2주차의 Discovery Brief에는 확률적 출력과 지연, 비용을 감수할 이유와 성공 기준을 적습니다. [MS&E 203 2주차](https://www.msande203.com/syllabus/#week-2)

- <a id="s2-5"></a>**[2.5 성공과 실패를 가르는 예시](../foundations/F0-ai-problem-solving.md#uc-problem-success)**<br>
  성공과 실패를 가를 예시를 하나씩 만들어 같은 기준으로 결과를 판정합니다.

- <a id="s2-6"></a>**[2.6 사용자 경험의 변화를 측정할 지표](../tracks/T6-product-transformation/T6.1-opportunity-discovery.md#lab-discovery-brief)**<br>
  사용자 발언에서 관찰한 문제와 아직 확인해야 할 가정을 나누고, 현재 절차와 프로토타입을 같은 조건에서 비교할 지표를 정합니다.

[CS193V 2026년 가을 A4](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/#step-four-conduct-interviews)에서 인터뷰를 시작하는 질문과 최근 경험을 파고드는 방식을 읽어 보세요.

<a id="q02"></a>

**확인 문제**　사용자는 장소를 금방 찾았지만 정원 초과로 세 차례 다시 검색했습니다. 검색 속도만 측정하면 놓칠 문제를 짚고 성공 지표 하나를 정의하세요.

<details>
<summary>풀이</summary>

후보를 빨리 보여 줘도 예약하지 못할 수 있습니다. 예를 들어 참가 인원이 정해진 요청 중 첫 추천에서 정원과 예산을 모두 충족한 요청의 비율을 잴 수 있습니다.

</details>

<a id="ch03"></a>

## 3장 주장과 근거의 대조

같은 장소의 안내문과 견적서에 다른 숫자가 적혀 있습니다. 문장을 검증할 수 있는 주장으로 쪼개고 각 자료가 적용되는 날짜와 범위를 확인합니다.

“정원이 충분하고 비용도 예산 안에 든다”는 두 개의 주장입니다. 하나는 좌석 수로, 다른 하나는 수수료를 포함한 견적서로 확인합니다. 한 출처가 둘 중 하나만 뒷받침하면 나머지 주장은 미확인으로 남습니다.

- <a id="s3-1"></a>**[3.1 주장 분해와 오류 발견](../foundations/F0-ai-problem-solving.md#uc-verify-claims)**<br>
  한 답에 섞인 사실과 계산, 제안을 분리한 뒤 수치를 직접 다시 계산합니다.

- <a id="s3-2"></a>**[3.2 주장의 근거가 되는 원문 대조](../foundations/F0-ai-problem-solving.md#uc-verify-evidence)**<br>
  주장마다 원문의 문장이나 표를 찾아 연결하고 출처만으로 알 수 없는 점을 표시합니다.

- <a id="s3-3"></a>**[3.3 근거가 충돌할 때의 판단](../foundations/F0-ai-problem-solving.md#weigh-evidence)**<br>
  문서의 날짜와 적용 대상을 대조하고, 지금 결정할 수 있는 부분과 확인이 필요한 부분을 나눕니다.

- <a id="s3-4"></a>**[3.4 채택, 수정, 보류와 재검사 조건](../foundations/F0-ai-problem-solving.md#uc-verify-decision)**<br>
  확인한 근거로 채택, 수정, 보류를 결정하고 조건 하나가 바뀌면 다시 검사합니다.

<a id="q03"></a>

**확인 문제**　안내문에는 최대 20명, 행사 당일 견적서에는 좌석 10개라고 적혀 있습니다. “12명이 모두 앉을 수 있다”를 채택할지 정하고 확인할 질문을 쓰세요.

<details>
<summary>풀이</summary>

최대 수용 인원과 당일 좌석 수는 다른 조건입니다. 결론을 보류하고 해당 날짜에 좌석 2개를 추가할 수 있는지 확인합니다.

</details>

<a id="ch04"></a>

## 4장 자동화의 경계와 결정권

추천 결과가 예약과 결제로 이어지면 실수의 비용이 달라집니다. 정보를 읽는 지점, 외부 상태가 바뀌는 지점과 사람이 개입할 지점을 표시합니다.

승인은 특정 조건에 대한 결정입니다. 예약 대상, 날짜와 총액을 승인 기록에 남겨야 나중에 실행하려는 내용과 대조할 수 있습니다. 조건이 바뀌면 기존 승인을 어디까지 적용할 수 있는지 다시 판단합니다.

- <a id="s4-1"></a>**[4.1 구성요소와 정보 흐름](../foundations/F0-ai-problem-solving.md#uc-system-flow)**<br>
  입력에서 출력까지 어떤 정보가 어느 사람이나 시스템을 거치는지 그립니다.

- <a id="s4-2"></a>**[4.2 예외와 실패 조건](../foundations/F0-ai-problem-solving.md#uc-system-failure)**<br>
  입력 누락, 잘못된 응답, 외부 서비스 중단 때 각각 어떤 결과가 생길지 예상합니다.

- <a id="s4-3"></a>**[4.3 위임 범위와 사람이 승인할 시점](../foundations/F0-ai-problem-solving.md#uc-collab-delegate)**<br>
  AI가 진행할 작업, 사람이 검사할 결과, 승인이 필요해 멈출 지점을 정합니다.

- <a id="s4-4"></a>**[4.4 자동 처리와 사람에게 넘길 예외](../foundations/F0-ai-problem-solving.md#uc-system-boundary)**<br>
  자동화할 부분과 담당자에게 넘길 부분을 정하고 실패 사례에 맞춰 경계를 조정합니다.

- <a id="s4-5"></a>**[4.5 정보와 권한 경계](../foundations/F0-ai-problem-solving.md#uc-responsibility-data)**<br>
  입력 자료에서 개인정보와 비공개 내용을 찾아 삭제하거나 대체할 항목을 정합니다.

- <a id="s4-6"></a>**[4.6 사용 공개와 판단 책임](../foundations/F0-ai-problem-solving.md#uc-responsibility-decide)**<br>
  AI가 작성한 부분과 직접 검증한 부분, 원 자료의 사용 조건과 최종 책임자를 기록합니다.

- <a id="s4-7"></a>**[4.7 오류의 영향을 받는 사람과 최종 결정권](../foundations/F0-ai-problem-solving.md#uc-responsibility-impact)**<br>
  오류로 불이익을 받을 사람을 찾아 직접 판단하거나 전문가에게 넘길 조건을 정합니다.

- <a id="s4-8"></a>**[4.8 결정이 다음 데이터에 미치는 영향](../foundations/F0-ai-problem-solving.md#feedback-effects)**<br>
  자동 처리한 건만 집계하면 어떤 사용자 경험이 성과 지표에서 빠지는지 추적합니다.

<a id="q04"></a>

**확인 문제**　총액 35만 원까지 승인받은 예약에 수수료 2만 원이 뒤늦게 붙었습니다. 결제 직전 금액이 36만 원이라면 무엇을 멈추고 무엇을 남겨야 할까요?

<details>
<summary>풀이</summary>

결제를 중지합니다. 앞선 승인 한도와 새 총액, 변경 사유를 기록하고 권한이 있는 담당자에게 새 조건으로 승인을 요청합니다.

</details>
