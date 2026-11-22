# Other Industries

여기에 따로 나열되지 않은 산업에서도 고객의 요청, 조회해야 할 데이터, 사람이 결정할 예외를 찾을 수 있다. 숙박업의 예약 변경 문의를 예로 한 업무를 작게 나눠 본다.

[전체 지도](../../README.md) / [도메인 목록](../../README.md#domains) / [모달리티 목록](../../README.md#modalities)

## 연결 트랙

| 트랙 | 이 분야에서 쓰는 기술 |
| --- | --- |
| [T6 AI Product & Transformation](../tracks/T6-product-transformation.md#study-t6-discovery) | 사용자가 끝내려는 일과 담당자가 판단해야 할 예외를 찾는다. |
| [T1 Data & Knowledge](../tracks/T1-data-knowledge.md#study-t1-structured) | 예약일, 객실, 변경 가능 여부를 조회할 필드로 정한다. |
| [T4 Applications & Agents](../tracks/T4-applications-agents.md#study-t4-tools) | 정보 조회와 실제 예약 변경의 권한을 분리한다. |

## 원문에서 읽을 부분

Stanford CS193V 2026 가을 A4는 사용자 인터뷰에서 구체적 문제를 정하는 과제다. 숙박 예약은 그 절차를 다른 산업에 적용한 예다. [A4, Steps 4~5](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/#step-four-conduct-interviews)

## 로드맵 실습 | 예약 변경 요청을 조회와 확정으로 나누기

1. 가상 요청 세 건을 읽는다. A는 “변경 가능한 날짜를 알려 주세요”, B는 “내일로 옮겨 주세요”인데 새 객실의 추가 요금이 있고, C는 “가족 예약을 합쳐 주세요”인데 해당 정책이 없다.
2. 각 요청에 필요한 데이터와 다음 행동을 적는다. A는 조회, B는 요금 제시 후 고객 확인, C는 담당자 검토로 나눈다. 본인이 아는 산업의 요청 하나로 바꿔 같은 구분이 가능한지 시험한다.

**확인할 결과** 요청 세 건의 처리표와 다른 산업에 옮겨 쓴 사례 한 건. 금액이나 정책을 확인하기 전에 변경을 확정한 건이 없어야 한다.

예약 요청을 텍스트 입력으로 다루는 방법은 [Language / NLP](../modalities/language.md)에서 살펴본다.
