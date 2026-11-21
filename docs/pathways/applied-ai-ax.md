# Applied AI / AX

P2에서는 기존 AI 도구의 업무 효과를 검증한다. P3에서는 그 결과를 바탕으로 프로토타입을 만들고 요구 변경에 대응한다.

| 구성 | 연결되는 분야 |
| --- | --- |
| 필요한 기반 | [F0 AI Problem Solving & Judgment](../foundations/F0-ai-problem-solving.md) |
| 핵심 트랙 | [T6 AI Product & Transformation](../tracks/T6-product-transformation.md) |
| 함께 쓰는 분야 | [F2 Modern Software Engineering](../foundations/F2-software-engineering.md), [T1 Data & Knowledge](../tracks/T1-data-knowledge.md), [T4 Applications & Agents](../tracks/T4-applications-agents.md), [T5 Evaluation & Trust](../tracks/T5-evaluation-trust.md) |

<a id="completion"></a>

## 수준별 필수 실습과 수료 기준

사용한 도구와 사람의 도움을 기록한다. P3는 P2의 업무 비교를 이어 사용한다.

<a id="finish-p2"></a>

### P2 기존 도구로 업무를 수행하고 결과 검증하기

**필수 실습**

1. 반복 업무 하나를 고르고 개인정보가 없는 사례와 정답 확인 방법을 준비한다. 입력 조건, 허용 오류와 검토 책임자를 정한다.
2. 같은 사례를 수작업과 기존 AI 도구로 각각 처리한다. 걸린 시간, 오류와 사람이 수정한 양을 기록한다.

**혼자 수행할 과제**  새 사례를 혼자 처리하고 원자료로 AI 결과를 확인한다. 유지, 제한 사용, 보류 중 하나를 골라 이유를 설명한다.

**제출물**  수작업과 AI 결과 비교표, 원자료와 수정 기록, 사용 범위 판단서

**수료 기준**

- 틀린 답이나 근거가 빠진 부분을 찾아 바로잡고, 검토 시간을 포함해 업무 효과를 비교한다.
- 도구의 도움과 본인의 판단을 구분하고 사람이 최종 확인할 조건을 제시한다. 여기서 P2로 마칠 수 있다.

<a id="finish-p3"></a>

### P3 업무 프로토타입을 만들고 요구 변경에 대응하기

**필수 실습**

1. P2에서 확인한 병목 하나를 선택해 입력, 출력, 사람의 확인 절차를 정한다.
2. 코드나 업무 자동화 도구로 작은 프로토타입을 만든다. 정상, 예외, 검토가 필요한 사례를 실행한다.

**혼자 수행할 과제**  새 업무 규칙을 받아 흐름을 직접 수정하고 기존 사례와 새 사례를 재실행한다. 변경 효과를 수작업 기준과 비교한다.

**제출물**  실행 가능한 프로토타입, 사용 예제, 변경 전후 결과, 인계 또는 보류 판단서

**수료 기준**

- 다른 사람이 예제로 같은 동작을 재현하고 오류를 검토자에게 돌려보낼 수 있다.
- 바뀐 요구를 어느 부분에 반영했는지 설명하고 기존 업무 품질에 미친 영향을 보여준다.

## 실습에 쓰는 학습 주제

### 1. P2 업무와 수작업 기준

**핵심 학습**: [문제 발견과 사용자 조사](../topics/README.md#content-discovery)

### 2. P2 업무 결과 비교

**핵심 학습**: [평가 목적, Benchmark와 측정 타당성](../topics/README.md#content-validity)

**선택 심화**: [모델 평가, LLM Judge와 사람의 판정](../topics/README.md#content-judging)

### 3. P2 사용 범위와 책임 판단

**함께 살펴보기**: [신뢰도, 분포 변화와 지속 평가](../topics/README.md#content-reliability), [보안 평가, Prompt Injection과 개인정보](../topics/README.md#content-security)

### 4. P3 프로토타입과 요구 변경

**핵심 학습**: [프로토타입, 제품 효과와 출시 판단](../topics/README.md#content-product)

**함께 살펴보기**: [요구사항과 AI 개발의 수용 조건](../topics/README.md#content-specification), [상태, 보안과 배포 결과 검증](../topics/README.md#content-verification-delivery), [구조 지식과 지식 그래프](../topics/README.md#content-knowledge-graphs), [모델 API, 문맥과 구조화 출력](../topics/README.md#content-api-context), [검색 근거와 RAG 응답](../topics/README.md#content-rag)

## 통합 프로젝트

기존 도구의 업무 효과 판단서 또는 변경을 검증한 프로토타입

**품질과 운영의 책임**: 문제와 성과를 검증하고 정보 입력, 사람의 승인과 도입 책임을 정한다.

[평가와 품질보증](../tracks/T5-evaluation-trust.md#quality-assurance)

[이 파트의 전체 구성](README.md) / [전체 지도](../../README.md)
