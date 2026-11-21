# Agent Engineer 학습자 안내

[역할별 과정](README.md) / [T4의 기술 지도](../tracks/T4-applications-agents.md) / [주제별 학습](../topics/README.md)

범위가 정해진 기업 지식 agent를 설계하고 구현한 뒤 평가한다. 한계와 운영 책임을 설명한다.

**대상**: 직접 프로그래밍과 기본 개발 경험을 갖춘 학습자. **통합 과제**: 근거와 승인 절차를 갖춘 기업 지식 도우미.

합성 조직의 문서를 검색해 근거를 제시하는 도우미를 만든다. 도구 호출과 memory, 초안 저장을 단계적으로 추가하고 사람 승인과 실패 복구를 구현한다.

[첫 파일럿 실습과 시작 코드](f2-t4-pilot.md) / [P4 필수 실습과 수료 기준](#finish-p4)

## 이 안내를 사용하는 방법

- 선수역량을 먼저 진단한다. 이미 충족한 항목은 산출물로 입증하고 필요한 부분만 보충한다.
- 평가와 보안, 비용, 사람의 책임은 첫 모듈부터 적용한다. 모듈 5에서는 이를 묶어 운영 판단에 사용한다.
- 자료는 안내한 부분을 선택해 활용한다. API agent 경로에 원 과제 전체의 GRPO나 사전훈련 구현을 요구하지 않는다.
- 학습시간은 수행 관측 근거를 모은 뒤 추정한다. 원 수업의 onboarding 시간이나 학점을 이 경로 전체 시간으로 환산하지 않는다.

모듈의 필수 실습은 이 과정에서 제출할 과제다. 각 과제에 참고 강의를 각색했는지, 이 과정을 위해 설계했는지 표시했다. 시작 코드와 모의 API는 첫 파일럿 실습에 제공한다. 이후 모듈은 실행 환경을 직접 준비한다.

## 여섯 단계의 흐름

```mermaid
flowchart LR
  M1["1단계: 개발과 계산 기반 점검"]
  M2["2단계: 모델 API와 문맥 계약"]
  M3["3단계: 검색과 상태, memory"]
  M4["4단계: 도구와 harness, 사람의 개입"]
  M5["5단계: 평가와 운영 품질"]
  M6["6단계: Enterprise knowledge agent capstone"]
  M1 --> M2 --> M3 --> M4 --> M5 --> M6
```

| 모듈 | 목표 |
| --- | --- |
| [1. 개발과 계산 기반 점검](#module-agent-entry) | 작은 코드베이스를 실행해 수정하고 검사한다. 모델이 만든 변경도 코드와 검사 결과로 검증한다. |
| [2. 모델 API와 문맥 계약](#module-agent-app) | 모델 호출 기능을 만들고 입출력 계약과 실패 처리를 검사한다. 평가 질문은 처음부터 고정한다. |
| [3. 검색과 상태, memory](#module-agent-knowledge) | 문서 검색 결과를 근거로 답하는 앱을 만든다. 대화의 실행 상태와 장기 memory를 구분해 관리한다. |
| [4. 도구와 harness, 사람의 개입](#module-agent-harness) | 도구 호출과 실행 루프를 직접 구현한다. 사람이 행동을 승인하거나 거절하고 실행을 중단할 수 있게 한다. |
| [5. 평가와 운영 품질](#module-agent-assurance) | 평가 결과의 신뢰성을 점검한다. 인증과 회귀 검사, 비용 측정을 연결해 운영 여부를 판단할 근거를 만든다. |
| [6. Enterprise knowledge agent capstone](#module-agent-capstone) | 기업 지식 도우미를 통합하고 실패를 재현한다. 평가 결과를 바탕으로 출시 여부와 남은 한계를 설명한다. |

<a id="module-agent-entry"></a>

## 1. 개발과 계산 기반 점검

작은 코드베이스를 실행해 수정하고 검사한다. 모델이 만든 변경도 코드와 검사 결과로 검증한다.

**목표 깊이**: Programming & Python L2; Version Control & Collaboration L2; Software Architecture & Design L2; LLM Fundamentals L2; Testing & Verification L2.

### 선수역량과 준비

| 선수역량과 진입 깊이 | 확인 방법 | 부족하면 먼저 할 일 |
| --- | --- | --- |
| Programming & Python L2 | 함수, 조건, 반복, 자료구조를 읽고 작은 변경을 직접 설명한다. | 직접 코드를 읽거나 수정하기가 어려우면 Python 기초 실습을 먼저 보충한다. AI 도구 실행만으로 이 진단을 대신하지 않는다. |
| Version Control & Collaboration L2 | 저장소를 복제하고 변경 차이를 읽어 커밋과 되돌리기의 목적을 설명한다. | 개인 연습 저장소에서 변경, 커밋, 복구를 연습한다. |

### 개념과 예제

[역전파와 신경망 실험](../topics/README.md#content-neural-foundations), [LLM의 동작과 활용의 경계](../topics/README.md#content-llm-foundations), [요구사항과 AI 개발의 수용 조건](../topics/README.md#content-specification), [Coding Agent의 문맥과 재사용 절차](../topics/README.md#content-coding-context), [상태, 보안과 배포 결과 검증](../topics/README.md#content-verification-delivery)


### 참고 자료와 읽을 부분

**[CS146S Week 4: 코드베이스 문맥 문서화](https://github.com/mihail911/modern-software-dev-assignments/blob/df18839a8174ca57edad89c03948bd295459c9c0/week4/assignment.md)**: CS 146S, 2026 가을 (2026-2027)

Parts I–III: 저장소 구조, 실행 명령, 규약을 문서화하고 실제 작업 두 건으로 확인하는 요구를 읽는다.

원 강의에서 다루는 수준: Software Architecture & Design L2, 필수.

**읽을 때 참고할 점**: 코드 구조를 이해하고 문서로 정리하는 데 참고한다. 전체 시스템의 독립 설계는 별도 연습이 필요하다.

자료 위치: [Week 4 Parts I–III](https://github.com/mihail911/modern-software-dev-assignments/blob/df18839a8174ca57edad89c03948bd295459c9c0/week4/assignment.md).

**[CS193V A3: 결함 재현과 수정 확인](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a3/)**: CS 193V, 2026 가을 (2026-2027)

Steps 3–7: 세 결함의 재현, 보고, 수정 후 검사와 수동 재확인 절차를 본다.

원 강의에서 다루는 수준: Testing & Verification L3, 필수.

**읽을 때 참고할 점**: AI 도구를 활용해 결함을 재현하고 검사 결과를 확인하는 입문 실습이다. 테스트 코드의 독립 작성은 별도로 연습한다. 원 수업의 개인 starter 저장소 없이 사용할 작은 코드베이스를 준비한다.

자료 위치: [Steps 3–7](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a3/).

### 실습

**필수 실습 | 작은 저장소의 실행, 수정 절차 설명** (참고 강의 과제 각색)

1. 본인에게 접근 가능한 작은 연습 저장소의 주요 구성요소와 실행 및 검사 명령을 정리한다.
2. 결함 세 건을 재현하고 기대/실제 동작을 기록한 뒤 수정 전후를 비교한다.
3. AI 도구가 제안한 수정도 코드 차이와 검사 결과를 직접 설명한다.

**필수 실습 | 모델 한계와 직접 검사** (이 과정의 자체 실습)

1. 토큰, 문맥 한도, 생성의 비결정성, 근거 없는 응답을 작은 호출 예시로 설명한다.
2. 기존 검사에 없는 경계 조건 한 건을 직접 테스트 코드로 추가한다.

### 제출물과 완료 기준

| 실습 | 제출할 산출물 | 확인할 기준 |
| --- | --- | --- |
| 작은 저장소의 실행, 수정 절차 설명 | 실행 안내, 결함 보고 세 건, 변경 차이, 수정 전후 검사 기록 | 다른 학습자가 안내만으로 동일 결함과 수정 결과를 재현할 수 있다.<br>학습자가 변경한 코드와 기존 검사로 확인하지 못한 부분을 설명한다. |
| 모델 한계와 직접 검사 | 모델 동작 설명 메모와 직접 작성한 경계 조건 테스트 | 모델 출력과 검증된 사실을 구분한다.<br>추가 테스트가 수정 전 결함을 드러내고 수정 후 통과한다. |

### 구현할 때 함께 확인할 것

| 확인할 항목 | 학습자가 할 일 |
| --- | --- |
| 품질과 회귀 검사 | 수정 전후 검사와 실패 기록을 남긴다. |
| 보안과 권한 | 예시 설정과 실제 비밀값을 분리한다. |
| 사람의 승인과 책임 | AI가 만든 변경도 설명하고 검토할 책임을 직접 진다. |

**다음 단계로 넘어가기 전에**: 코드를 읽고 작은 수정을 한 뒤 검사 결과를 재현한다. 변경 내용과 LLM의 기본 동작을 설명할 수 있으면 모듈 2로 이동한다.

<a id="module-agent-app"></a>

## 2. 모델 API와 문맥 계약

모델 호출 기능을 만들고 입출력 계약과 실패 처리를 검사한다. 평가 질문은 처음부터 고정한다.

**목표 깊이**: LLM API Integration L3; Prompt & Context Engineering L3; Structured Output L3.

### 선수역량과 준비

앞선 단계: [개발과 계산 기반 점검](#module-agent-entry).

| 선수역량과 진입 깊이 | 확인 방법 | 부족하면 먼저 할 일 |
| --- | --- | --- |
| Programming & Python L2 | 모듈 1의 함수와 예외 처리 코드를 읽고 수정한다. | HTTP 요청과 응답, 예외 처리의 작은 예제를 먼저 실행한다. |
| Software Architecture & Design L2 | 입력, 모델 호출, 출력 처리의 책임을 나눠 설명한다. | 모듈 1의 구조 문서에서 외부 의존성과 오류 경계를 표시한다. |
| LLM Fundamentals L2 | 토큰, 문맥 한도, 생성 결과의 변동을 설명한다. | 모듈 1의 LLM 보충 실습을 수행한다. 이 API 실습에는 사전훈련 구현이 필요하지 않다. 모델 내부를 더 깊게 공부하려면 F1의 신경망, 선형대수와 미적분으로 이어간다. |

### 개념과 예제

[모델 API, 문맥과 구조화 출력](../topics/README.md#content-api-context)


### 참고 자료와 읽을 부분

**[MS&E203 Onboarding Module 2: API, DB, 배포 입문](https://www.msande203.com/syllabus/)**: MS&E 203, 2026 가을 (2026-2027)

모델 API를 호출하고 결과를 저장하고 배포하는 작은 기능의 요구를 읽는다.

원 강의에서 다루는 수준: LLM API Integration L3, 조건부 또는 면제 가능.

**읽을 때 참고할 점**: 같은 배경지식이 있다면 원 강의에서 면제할 수 있는 활동이다. API와 DB, 배포의 입문 부분을 읽고 구조화 출력과 장애 처리, 운영은 별도로 연습한다.

자료 위치: [Onboarding Module 2](https://www.msande203.com/syllabus/).

**[CS336 A5: prompting baseline 부분](https://github.com/stanford-cs336/assignment5-alignment/blob/c2734a26308710949fe13226960a1e8cece94b7e/cs336_spring2026_assignment5_alignment.pdf)**: CS 336, 2026 봄 (2025-2026)

v26.0.0의 prompting baseline과 비교 실험의 출발점을 참고한다.

원 강의에서 다루는 수준: Prompt & Context Engineering L3, 필수.

**읽을 때 참고할 점**: 이 모듈에서는 prompting baseline 부분만 읽는다. 원 과제의 고급 내용인 GRPO와 정책 gradient 구현은 선택하지 않아도 된다.

자료 위치: [Assignment 5 v26.0.0, overview / introduction, PDF 1, 2쪽](https://github.com/stanford-cs336/assignment5-alignment/blob/c2734a26308710949fe13226960a1e8cece94b7e/cs336_spring2026_assignment5_alignment.pdf).

### 실습

**필수 실습 | 모델 API를 사용하는 작은 질문 기능** (참고 강의 과제 각색)

1. 모듈 1의 연습 앱에 모델 호출과 결과 저장 기능을 추가한다.
2. 모델, 입력, 응답, 설정 버전을 기록하고, 공개 배포 대신 재현 가능한 로컬 실행으로도 확인한다.

**필수 실습 | 출력 계약, 실패 처리와 문맥 전략 비교** (이 과정의 자체 실습)

1. 응답을 answer, evidence_ids, status 필드를 가진 구조로 정하고 스키마로 검사한다.
2. 정상 응답, 형식 위반, 시간 초과, 요청 제한 응답을 준비해 재시도 상한과 사용자에게 보일 실패 상태를 검사한다.
3. 후속 모듈에서도 사용할 고정 질문 열 건과 기대 동작을 만든다.
4. 고정 질문 열 건에 문맥 두 가지를 적용한다. 첫 번째는 모든 질문에 같은 문서를 주고, 두 번째는 질문별로 미리 골라 둔 문서를 준다. 모델, 프롬프트와 생성 설정을 고정하고 답, 근거 ID, 기대 동작을 나란히 기록한다. 검색기의 직접 구현은 모듈 3에서 다룬다.

### 제출물과 완료 기준

| 실습 | 제출할 산출물 | 확인할 기준 |
| --- | --- | --- |
| 모델 API를 사용하는 작은 질문 기능 | 호출 기능 코드, 비밀값 없는 설정 예시, 실행 기록 | 새 환경에서 설정 예시를 따라 모델 호출과 저장 결과를 재현한다.<br>비밀값을 코드, 저장 데이터, 로그에서 분리한다. |
| 출력 계약, 실패 처리와 문맥 전략 비교 | 입출력 스키마, 실패 주입 테스트, 고정 질문 집합과 baseline 결과, 질문별 두 문맥 전략 비교표 | 형식 오류가 성공 응답으로 저장되지 않는다.<br>재시도가 정해진 횟수에서 멈추고 비밀값 없이 실패 원인을 남긴다.<br>질문, 기대 동작, 프롬프트, 모델 버전을 함께 보존한다.<br>두 전략에서 결과가 달라진 질문이나 둘 다 실패한 질문 하나를 골라 제공한 문서와 답의 차이를 설명한다. 차이가 없으면 문맥 선택의 영향을 구분할 새 질문을 만들어 재검사한다. |

### 구현할 때 함께 확인할 것

| 확인할 항목 | 학습자가 할 일 |
| --- | --- |
| 품질과 회귀 검사 | baseline 질문과 실패 조건을 고정한다. |
| 보안과 권한 | API 키를 설정에서 읽고 로그에 남기지 않는다. |
| 관측과 복구 | 시간 초과, 재시도, 오류 상태를 기록한다. |
| 비용과 자원 | 호출당 토큰과 비용 산정 근거를 기록한다. |

**다음 단계로 넘어가기 전에**: 입출력 검사와 오류 처리를 재실행하고 고정 질문에서 두 문맥 전략의 차이 또는 차이가 없었던 이유를 설명하면 검색 과제로 넘어간다.

<a id="module-agent-knowledge"></a>

## 3. 검색과 상태, memory

문서 검색 결과를 근거로 답하는 앱을 만든다. 대화의 실행 상태와 장기 memory를 구분해 관리한다.

**목표 깊이**: Information Retrieval L3; Retrieval-Augmented Generation L3; Agent State L3; Agent Memory L3.

### 선수역량과 준비

앞선 단계: [모델 API와 문맥 계약](#module-agent-app).

| 선수역량과 진입 깊이 | 확인 방법 | 부족하면 먼저 할 일 |
| --- | --- | --- |
| LLM API Integration L3 | 모듈 2의 호출, 실패 처리와 실행 기록을 재현한다. | 모듈 2의 출력 계약과 실패 테스트를 먼저 통과한다. |
| Algorithms & Data Structures L2 | 작은 문서 세 건으로 역색인을 만들고 새 질의의 관련 문서를 찾는다. 결과가 다르면 검색 규칙을 고쳐 다른 질의로 다시 확인한다. | 작은 문서 집합의 역색인과 순위 계산을 종이 또는 짧은 코드로 연습한다. |
| Data Storage & Modeling L2 | 문서, 사용자, 세션 식별자를 가진 저장 구조를 설계한다. | 로컬 저장소에서 생성부터 조회, 갱신, 삭제까지의 동작과 식별자 충돌을 확인한다. |
| State, Storage & Transactions L2 | 현재 실행 상태와 영속 저장의 차이 및 저장 시점을 설명한다. | 세션에 기억 한 건을 저장하고 요청을 다시 보낸 뒤 저장 결과가 달라지는지 확인한다. |

### 개념과 예제

[검색 인덱스와 순위화](../topics/README.md#content-retrieval-ranking), [검색 근거와 RAG 응답](../topics/README.md#content-rag), [에이전트 상태와 장기 메모리](../topics/README.md#content-memory)


### 참고 자료와 읽을 부분

**[CS329Z HW1: 검색과 multi-hop QA](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf)**: CS 329Z, 2026 가을 (2026-2027)

Problems 3–4, PDF 8–10쪽: BM25 역색인, ranking과 email QA 구현 요구를 읽는다.

원 강의에서 다루는 수준: Retrieval-Augmented Generation L3, 필수; Information Retrieval L3, 필수.

**읽을 때 참고할 점**: BM25 역색인과 순위 계산을 다룬다. 벡터 DB와 hybrid search 구현은 별도의 자료로 공부해야 한다.

자료 위치: [HW1 problems 3–4, PDF 8, 9, 10쪽](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf).

**[CS329Z HW1: 실행 상태, 기억, 문맥 압축](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf)**: CS 329Z, 2026 가을 (2026-2027)

Problems 5–7 및 11–12: 실행 transcript와 remember/recall, 세션 분리, compaction을 살핀다.

원 강의에서 다루는 수준: Agent Memory L3, 필수; Agent State L3, 필수.

**읽을 때 참고할 점**: 세션 간 기억의 지속과 분리, 문맥 압축을 읽는다. 기업의 보존 기한과 삭제 감사, 장애 복구는 별도로 공부한다.

자료 위치: [HW1 problems 5–7, PDF 11, 12, 13, 14쪽](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf); [HW1 problems 11–12, PDF 19, 20쪽](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf).

### 실습

**필수 실습 | 검색 근거와 기억을 가진 질문 응답** (참고 강의 과제 각색)

1. 합성 문서 또는 사용 권한이 있는 작은 문서 집합에 BM25 검색을 구현한다.
2. 검색 결과의 문서 식별자를 답변과 연결하고 실행 transcript를 저장한다.
3. remember/recall과 문맥 압축을 구현하고 세션 간 지속과 분리를 검사한다.

**필수 실습 | 근거 부족, 기억 삭제, 상태 복구** (이 과정의 자체 실습)

1. 근거가 없는 질문에서는 부족함을 표시하도록 하고 문서 접근권한 밖의 답변을 검사한다.
2. 기억의 만료, 삭제, 오염 사례를 준비해 이후 검색이나 응답에 남는지 확인한다.
3. 저장 중 중단된 세션을 재개하고 같은 요청을 다시 보냈을 때 기억이 중복 저장되는지 검사한다.

### 제출물과 완료 기준

| 실습 | 제출할 산출물 | 확인할 기준 |
| --- | --- | --- |
| 검색 근거와 기억을 가진 질문 응답 | 검색 코드, 답변, 문서 연결 기록, 상태, 기억 저장 예시와 세션 분리 테스트 | 선정한 질문에서 검색 결과와 답변에 사용한 근거를 추적한다.<br>세션이 바뀌어도 필요한 기억은 유지되고 다른 세션의 내용이 섞이지 않는다. |
| 근거 부족, 기억 삭제, 상태 복구 | 근거 부족 사례, 삭제, 오염, 중단 복구 테스트와 결과 | 삭제되거나 만료된 기억과 접근 불가 문서가 답변 근거로 사용되지 않는다.<br>복구 전후 상태를 재현하고 같은 요청이 중복 저장되지 않았음을 검사한다. |

### 구현할 때 함께 확인할 것

| 확인할 항목 | 학습자가 할 일 |
| --- | --- |
| 품질과 회귀 검사 | 검색 실패와 답변 실패를 구분해 baseline에 추가한다. |
| 관측과 복구 | 상태 저장, 재개 지점을 기록한다. |
| 데이터의 출처와 관리 | 문서 출처, 접근 범위, 기억 보존과 삭제 조건을 적는다. |

**다음 단계로 넘어가기 전에**: 답변의 근거와 세션 경계를 확인한다. memory 저장, 삭제와 실행 재개를 재현할 수 있으면 모듈 4로 이동한다.

<a id="module-agent-harness"></a>

## 4. 도구와 harness, 사람의 개입

도구 호출과 실행 루프를 직접 구현한다. 사람이 행동을 승인하거나 거절하고 실행을 중단할 수 있게 한다.

**목표 깊이**: Tool Use & Function Calling L3; Model Context Protocol Integration L3; Agent Harness L3; Human-in-the-Loop Systems L3.

### 선수역량과 준비

앞선 단계: [검색과 상태, memory](#module-agent-knowledge).

| 선수역량과 진입 깊이 | 확인 방법 | 부족하면 먼저 할 일 |
| --- | --- | --- |
| LLM API Integration L3 | 호출 계약과 실패 처리를 재사용한다. | 모듈 2의 비정상 응답 테스트를 다시 실행한다. |
| Software Architecture & Design L2 | 모델, 도구, 실행 루프, 저장소의 책임 경계를 설명한다. | 모듈 1의 구조 문서에 이 네 구성요소와 오류 흐름을 추가한다. |
| Agent State L3 | 모듈 3의 실행 상태를 저장하고 복구한다. | 도구 실행 전후 상태와 부작용의 처리 규칙을 먼저 정리한다. |
| Workflow Orchestration L2 | 분기, 재시도, 중단, 사람 승인 상태를 그릴 수 있다. | 호출→결과→다음 행동의 작은 상태 전이도를 직접 작성한다. |

### 개념과 예제

[Tool Use와 MCP 연동](../topics/README.md#content-tools-mcp), [Agent Harness와 사람의 승인](../topics/README.md#content-harness)


### 참고 자료와 읽을 부분

**[CS329Z HW1: 도구 protocol과 agent loop](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf)**: CS 329Z, 2026 가을 (2026-2027)

Problems 5–7, PDF 11–14쪽: registry, 텍스트 호출 검증, 예외 처리, 실행 루프를 본다.

원 강의에서 다루는 수준: Tool Use & Function Calling L3, 필수; Agent Harness L3, 필수.

**읽을 때 참고할 점**: 텍스트 protocol을 통한 도구 호출을 구현한다. API의 function-calling 스키마와 어떤 점이 다른지 구분한다.

자료 위치: [HW1 problems 5–7, PDF 11, 12, 13, 14쪽](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf).

**[CS329Z HW1: 승인과 guardrail](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf)**: CS 329Z, 2026 가을 (2026-2027)

Problems 13–14, PDF 20–22쪽: 승인, 거절, steering과 삽입 공격 검사 요구를 본다.

원 강의에서 다루는 수준: Human-in-the-Loop Systems L3, 필수.

**읽을 때 참고할 점**: 과제에 제시된 승인과 guardrail을 연습한다. 실제 기업의 권한 체계는 별도로 확인해야 한다.

자료 위치: [HW1 problems 13–14, PDF 20, 21, 22쪽](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf).

**[CS146S Week 2: MCP 서버와 protocol test](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week2/assignment.md)**: CS 146S, 2026 가을 (2026-2027)

Parts I–II, IV: 조합 가능한 도구, 구조화된 오류, 쓰기 제동 장치와 protocol 경유 검사를 선택해 읽는다.

원 강의에서 다루는 수준: Model Context Protocol Integration L3, 필수.

**읽을 때 참고할 점**: MCP 서버와 protocol test를 다룬다. OAuth Part III는 모듈 5에서 이어서 공부하고 Runtime의 실행 관리는 별도로 살펴본다.

자료 위치: [Parts I–IV](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week2/assignment.md).

### 실습

**필수 실습 | 도구를 가진 실행 루프와 MCP 연결** (참고 강의 과제 각색)

1. 검색, 문서 읽기, 테스트용 초안 저장의 조합 도구 세 개를 연습용 환경에 구성한다.
2. 도구 인자 오류, 실행 오류, 승인, 거절을 처리하는 loop를 만든다.
3. 도구 일부를 MCP로 노출하고 protocol을 통과하는 테스트와 두 도구가 이어지는 실행 기록을 남긴다.

**필수 실습 | 취소, 중복 실행, 권한 경계** (이 과정의 자체 실습)

1. 쓰기 전 미리보기와 승인 만료를 추가하고 승인 후 입력 변경을 검사한다.
2. 취소 뒤 재시도나 중복 호출에서 같은 부작용이 반복되지 않도록 검사한다.
3. 가짜 문서 안의 지시가 도구 권한을 넓히지 못하는지 공격 사례로 확인한다.

### 제출물과 완료 기준

| 실습 | 제출할 산출물 | 확인할 기준 |
| --- | --- | --- |
| 도구를 가진 실행 루프와 MCP 연결 | 실행 루프 코드, MCP 서버와 protocol test, 승인, 거절 transcript | 잘못된 인자와 도구 오류가 구분된다.<br>사람이 거절한 쓰기는 발생하지 않으며 도구 연결 과정을 추적할 수 있다. |
| 취소, 중복 실행, 권한 경계 | 취소, 승인 만료, 중복 실행, 삽입 공격 테스트와 권한 경계 문서 | 승인 범위와 실제 쓰기 대상이 일치한다.<br>거절, 취소, 만료 경로가 테스트에서 구별되며 예기치 않은 쓰기가 없다. |

### 구현할 때 함께 확인할 것

| 확인할 항목 | 학습자가 할 일 |
| --- | --- |
| 품질과 회귀 검사 | 도구 실패와 정책 거절을 별도 사례로 평가한다. |
| 보안과 권한 | 도구별 허용 행동과 입력 경계를 정의한다. |
| 관측과 복구 | 도구 실행, 중단, 재시도의 trace를 남긴다. |
| 사람의 승인과 책임 | 승인, 거절, 취소의 책임과 결과를 사용자에게 보여준다. |

**다음 단계로 넘어가기 전에**: 정상 호출과 함께 승인 거절, 취소, 잘못된 인자, 도구 실패 경로를 재현하고 설명할 수 있으면 모듈 5로 이동한다.

<a id="module-agent-assurance"></a>

## 5. 평가와 운영 품질

평가 결과의 신뢰성을 점검한다. 인증과 회귀 검사, 비용 측정을 연결해 운영 여부를 판단할 근거를 만든다.

**목표 깊이**: Agent Evaluation L3; LLM-as-a-Judge L3; Error Analysis L3; Authentication & OAuth Integration L3; Continuous Evaluation L3.

### 선수역량과 준비

앞선 단계: [도구와 harness, 사람의 개입](#module-agent-harness).

| 선수역량과 진입 깊이 | 확인 방법 | 부족하면 먼저 할 일 |
| --- | --- | --- |
| Agent State L3 | 도구 호출과 상태 변화의 trace를 재생한다. | 모듈 3–4의 실패, 복구, 승인 기록을 정리한다. |
| Probability L2 | 성공률과 조건부 실패의 의미를 설명한다. | 작은 평가 표본에서 기대값과 분산의 의미를 계산해 본다. |
| Statistics & Inference L2 | 표본, 변동, 불확실성과 독립된 평가 집합의 필요를 설명한다. | 반복 실행 결과와 신뢰구간의 해석을 작은 예제로 보충한다. |
| Evaluation Methodology L2 | 측정하려는 능력, 과업, 점수, 해석을 구분한다. | 아래 CS321M 자료를 먼저 읽고 평가 주장 한 건의 타당성을 검토한다. |
| Model Evaluation L2 | 채점 기준과 기대 결과를 정하고 비교 가능한 baseline을 만든다. | 모듈 2부터 쌓은 질문, 기대 동작, 실패 유형을 고정한다. |
| DevOps & CI/CD L2 | 고정 질문의 기대 동작을 바꿔 회귀 검사 실패를 재현하고, 수정 뒤 자동 실행이 통과하는 기록을 남긴다. | 작은 회귀 집합을 자동 실행하고 실패 시 변경 반영을 막는 연습을 한다. |

### 개념과 예제

[평가 목적, Benchmark와 측정 타당성](../topics/README.md#content-validity), [모델 평가, LLM Judge와 사람의 판정](../topics/README.md#content-judging), [에이전트 평가와 실패 분석](../topics/README.md#content-agent-evaluation), [보안 평가, Prompt Injection과 개인정보](../topics/README.md#content-security)


### 참고 자료와 읽을 부분

**[CS329Z HW2: 에이전트 평가 과제 개요](https://cs329z.stanford.edu/logistics.html)**: CS 329Z, 2026 가을 (2026-2027)

운영 문서 Coursework의 HW2: code grader, LLM judge, 과업 4-tuple, 오류 분석 요구를 확인한다.

원 강의에서 다루는 수준: Agent Evaluation L3, 필수; LLM-as-a-Judge L3, 필수; Error Analysis L3, 필수.

**읽을 때 참고할 점**: 수업 운영 안내에 나온 평가 과제의 개요다. 상세 지시문과 starter, 채점 rubric은 현재 제공하지 않는다.

자료 위치: [Coursework: HW1 / HW2](https://cs329z.stanford.edu/logistics.html).

**[CS146S Week 2: OAuth와 오류 처리](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week2/assignment.md)**: CS 146S, 2026 가을 (2026-2027)

Part III: authorization-code 교환, 토큰 캐시, 갱신, 최소 scope와 세션 중 만료 처리를 본다.

원 강의에서 다루는 수준: Authentication & OAuth Integration L3, 필수.

**읽을 때 참고할 점**: OAuth 통합과 오류 처리를 연습한다. OBO, tenant 격리와 기업 identity 전체는 별도로 공부한다.

자료 위치: [Parts I–IV](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week2/assignment.md).

**[CS321M Validity Analysis: 평가 주장의 타당성](https://drive.google.com/file/d/1AhbuZ8I8jB8a3B1j_jB69sCkTvRLBitK/view)**: CS 321M, 2026 봄 (2025-2026)

Sections 2–4: 주장, 근거, confidence와 여러 평가 차원을 구분하는 과제를 읽는다.

**읽을 때 참고할 점**: 평가 주장이 측정 결과로 뒷받침되는지 분석한다. 에이전트 Runtime과 운영 중 회귀 검사의 구현은 다른 실습에서 다룬다.

자료 위치: [Validity Analysis, sections 2–4, PDF 1, 2, 3, 4, 5쪽](https://drive.google.com/file/d/1AhbuZ8I8jB8a3B1j_jB69sCkTvRLBitK/view).

### 실습

**필수 실습 | 에이전트 평가와 인증 실패 재현** (참고 강의 과제 각색)

1. 과업을 요청, 환경, 중단 조건, 채점기의 네 요소로 정의하고 code grader와 LLM judge를 각각 구성한다.
2. judge의 근거와 사람 판단이 어긋나는 사례를 수동 검토하고 오류 원인을 분류한다.
3. 모듈 4 MCP 연결에 OAuth 교환과 갱신, 만료되거나 취소된 토큰의 실패 처리를 구현한다.

**필수 실습 | 운영 회귀, 사용자 격리, 비용** (이 과정의 자체 실습)

1. 코드, 프롬프트, 모델 버전 변경 시 고정 평가를 자동 실행하고 실패 시 반영을 막는다.
2. 다른 사용자 권한의 문서, 도구, 기억 접근 시도를 검사한다.
3. 반복 실행의 변동, 지연, 성공 작업당 비용을 기록하고 이 실습에 사용할 허용 기준을 먼저 정한다.

### 제출물과 완료 기준

| 실습 | 제출할 산출물 | 확인할 기준 |
| --- | --- | --- |
| 에이전트 평가와 인증 실패 재현 | 과업 명세, grader 코드, judge 대조, 오류 분석 보고서, OAuth 테스트 | 채점 결과에서 원래 과업, 실행 trace, 채점 기준으로 거슬러 갈 수 있다.<br>judge 점수만으로 통과를 선언하지 않고 이견 사례와 한계를 설명한다.<br>토큰 갱신 실패 시 재인증 필요를 표시하고 비밀값을 남기지 않는다. |
| 운영 회귀, 사용자 격리, 비용 | 자동 회귀 실행 결과, 접근 경계 테스트, 비용, 지연, 변동 보고서와 변경 판단 | 실패한 회귀를 숨기지 않고 변경 보류 결과와 연결한다.<br>권한 밖 접근이 거절되고 그 이유를 비밀값 없이 감사할 수 있다.<br>표본, 측정 조건, 가격 또는 비용 가정과 허용 기준을 함께 명시한다. |

### 구현할 때 함께 확인할 것

| 확인할 항목 | 학습자가 할 일 |
| --- | --- |
| 품질과 회귀 검사 | 채점 타당성, judge 대조, 회귀를 검토한다. |
| 보안과 권한 | OAuth scope, 만료, 사용자 경계를 검사한다. |
| 관측과 복구 | trace, 오류, 지연, 회복 조건을 기록한다. |
| 데이터의 출처와 관리 | 평가 데이터와 로그의 접근 조건과 보존 조건을 정한다. |
| 비용과 자원 | 성공 작업당 비용과 지연을 함께 비교한다. |
| 사람의 승인과 책임 | 자동 점수와 사람 검토의 역할을 정한다. |

**다음 단계로 넘어가기 전에**: 평가를 재실행하고 judge 이견, 인증 실패, 권한 경계와 비용을 검토한다. 이 결과로 변경의 수용 여부를 판단할 수 있으면 capstone으로 이동한다.

<a id="module-agent-capstone"></a>

## 6. Enterprise knowledge agent capstone

기업 지식 도우미를 통합하고 실패를 재현한다. 평가 결과를 바탕으로 출시 여부와 남은 한계를 설명한다.

**목표 깊이**: Agent Harness L3; Agent Evaluation L3; Product Evaluation L3.

### 선수역량과 준비

앞선 단계: [개발과 계산 기반 점검](#module-agent-entry), [모델 API와 문맥 계약](#module-agent-app), [검색과 상태, memory](#module-agent-knowledge), [도구와 harness, 사람의 개입](#module-agent-harness), [평가와 운영 품질](#module-agent-assurance).

| 선수역량과 진입 깊이 | 확인 방법 | 부족하면 먼저 할 일 |
| --- | --- | --- |
| Agent Harness L3 | 모듈 4의 도구, 승인, 실행 loop를 재현한다. | 앞선 구현의 오류, 거절, 취소 경로를 다시 검사한다. |
| Agent Evaluation L3 | 모듈 5의 과업, grader, 오류 분석을 재실행한다. | 고정 회귀 집합과 별도의 최종 점검 질문을 나눈다. |
| Problem Definition L2 | 대상 사용자, 해결할 업무, 제외할 업무, 실패 영향을 한 장으로 설명한다. | 아래 통합 실습에서 범위를 먼저 합의하고, 기대 성과와 사람 검토 책임을 정한다. |

### 개념과 예제

[모델 API, 문맥과 구조화 출력](../topics/README.md#content-api-context), [검색 근거와 RAG 응답](../topics/README.md#content-rag), [Tool Use와 MCP 연동](../topics/README.md#content-tools-mcp), [Agent Harness와 사람의 승인](../topics/README.md#content-harness), [에이전트 상태와 장기 메모리](../topics/README.md#content-memory), [모델 평가, LLM Judge와 사람의 판정](../topics/README.md#content-judging), [에이전트 평가와 실패 분석](../topics/README.md#content-agent-evaluation), [보안 평가, Prompt Injection과 개인정보](../topics/README.md#content-security)


### 참고 자료와 읽을 부분

모듈 1~5에서 만든 결과물을 하나의 에이전트로 통합한다. 이 통합 과제는 우리 과정의 실습이며 Stanford의 공식 과제는 아니다.

### 실습

**필수 실습 | 기업 지식 도우미 통합 프로젝트** (이 과정의 자체 실습)

1. 모듈 1–5의 산출물을 연결해 문서 검색, 근거 응답, 기억, 초안 저장, 사람 승인이 있는 작은 도우미를 완성한다.
2. 합성 조직, 사용자, 문서를 사용하고, 업무 범위와 성공, 실패, 사용 중단 기준을 구현 전에 정한다.
3. 기본 질문 응답과 agent 접근을 같은 과업으로 비교해 추가한 도구와 기억의 효과와 비용을 설명한다.

**필수 실습 | 실패 시나리오와 출시 판단** (이 과정의 자체 실습)

1. 근거 부족, 접근 거절, 기억 삭제, 도구 실패, 취소, judge 오판 사례를 고정해 처음부터 끝까지 재생한다.
2. 공개한 허용 기준에 따라 결과를 검토하고 승인 책임자, 중단, 복구, 후속 개선을 정리한다.
3. 기술 변경과 사람의 업무 변경을 함께 설명하고 출시, 제한 사용, 보류 중 하나를 근거로 선택한다.

### 제출물과 완료 기준

| 실습 | 제출할 산출물 | 확인할 기준 |
| --- | --- | --- |
| 기업 지식 도우미 통합 프로젝트 | 문제 정의서, 실행 가능한 코드, 설정 예시, 구성도, baseline 비교 보고서 | 동일한 과업, 환경, 버전에서 비교를 재현할 수 있다.<br>도구와 기억을 추가한 이유, 실패와 비용 증가를 함께 설명한다. |
| 실패 시나리오와 출시 판단 | 아래 여섯 항목의 프로젝트 평가 결과, 실패 재생 기록, 운영 인계서와 출시 판단서 | 실패 결과를 보고서, 실행 trace, 검사 코드에서 서로 확인할 수 있다.<br>미충족 조건은 보완 담당, 조건, 재검증 계획과 연결한다.<br>교육 실습의 통과와 실제 기업 운영 승인을 구분한다. |

### 구현할 때 함께 확인할 것

| 확인할 항목 | 학습자가 할 일 |
| --- | --- |
| 품질과 회귀 검사 | 고정 과업, 별도 최종 점검, 회귀, judge 대조 결과를 제출한다. |
| 보안과 권한 | 사용자, agent, 도구 권한과 삽입 공격 결과를 제출한다. |
| 관측과 복구 | 중단, 재시도, 복구, 운영 인계 기록을 제출한다. |
| 데이터의 출처와 관리 | 출처, 접근, 기억 보존과 삭제, 감사 기준을 제출한다. |
| 비용과 자원 | 성공 작업당 비용, 지연, 모델 선택 근거를 제출한다. |
| 사람의 승인과 책임 | 승인, 취소, 책임 분담, 업무 변경과 출시 판단을 제출한다. |

**다음 단계로 넘어가기 전에**: 구현과 평가 결과, 실패 기록, 운영 판단서를 제출한다. 학습자가 이를 재현하고 직접 설명하거나 수정할 수 있는지 확인한다. 실제 기업 배포 승인은 별도다.

## 선택 심화

기본 Agent 구현 이후 비교하거나 확장할 주제다. 여섯 모듈의 공통 필수 구현과는 구분한다.

| 주제 | 공부할 범위 |
| --- | --- |
| [구조 지식과 지식 그래프](../topics/README.md#content-knowledge-graphs) | 구조 지식을 사용하는 지식 앱 |
| [미세조정, SFT와 PEFT](../topics/README.md#content-finetuning) | RAG 및 문맥 구성과 미세조정의 선택 |
| [Planning과 장기 과업](../topics/README.md#content-planning) | 기본 Agent 구현 이후 비교하거나 확장할 주제 |
| [Coding Agent 구현과 자기 개선](../topics/README.md#content-self-improving) | 기본 Agent 구현 이후 비교하거나 확장할 주제 |
| [Multi-agent와 Agent Optimization](../topics/README.md#content-agent-frontiers) | 기본 Agent 구현 이후 비교하거나 확장할 주제 |


<a id="completion"></a>

## 수준별 필수 실습과 수료 기준

각 모듈의 필수 산출물을 재실행한다. 진입 진단에서 같은 수행을 이미 입증했다면 그 기록을 제출해도 된다.

<a id="finish-p4"></a>

### P4 기업 지식 도우미를 검증하고 인계하기

**필수 실습**

1. 여섯 모듈의 필수 실습을 수행한다. 검색부터 도구의 쓰기 승인까지 같은 고정 과업으로 다시 실행한다.

**혼자 수행할 과제**  새 문서와 다른 사용자의 요청을 받아 근거, 권한, 중단 후 재개의 동작을 혼자 점검한다. 실패 한 건을 고치고 기존 사례의 회귀 여부를 확인한다.

**제출물**  재실행 명령, 변경 전후 기록, 승인과 복구 trace, baseline 비교표, 출시 또는 보류 판단서

**수료 기준**

- 다른 사람이 같은 설정으로 효과, 비용과 실패를 재현할 수 있다.
- 거절된 쓰기는 실행되지 않고 중단된 작업은 중복 저장되지 않는다. 새 요청에서도 이 두 조건을 직접 검사한다.
- 도구와 memory를 추가할 때의 이득과 손실, 운영을 중단할 조건을 자신의 실행 기록으로 설명한다.

[전체 지도](../../README.md) / [역할별 과정](README.md) / [주제별 학습](../topics/README.md)
