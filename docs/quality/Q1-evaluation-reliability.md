# Q1 Evaluation & Reliability

성능, 품질, 회귀를 측정하고 수용 기준을 검사한다.

[Q 공통 엔지니어링 요건](../../README.md#q-공통-엔지니어링-요건)

## 설명과 실습

- [상태, 보안과 배포 결과 검증](../topics/README.md#content-verification-delivery): AI로 만든 소프트웨어의 결함과 저장 상태, 접근 경계와 배포 결과를 확인한다.
- [모델 평가, LLM Judge와 사람의 판정](../topics/README.md#content-judging): 평가 기준과 표본을 정하고 모델 기반 판정을 사람의 기준과 대조한다.
- [신뢰도, 분포 변화와 지속 평가](../topics/README.md#content-reliability): 평가의 변동과 사용 환경의 변화를 구분하고 변경 이후의 품질을 관찰한다.

## 관련 기술과 원문 자료

- [Model Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-model-evaluation): 고정한 입력과 작업에서 모델 성능을 평가한다.
- [Testing & Verification](../topics/TECHNOLOGY_CATALOG.md#tech-software-testing): 결함을 재현하고 요구 충족 여부와 회귀를 검증한다.
- [Continuous Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-continuous-evaluation): 변경하거나 운영하는 동안 평가를 지속하고 회귀를 탐지한다.

## 분야별로 확인할 결과물

아래 수준과 결과물은 각 분야의 학습 목표입니다. 실제 서비스의 운영 기준은 환경과 책임 범위에 맞게 별도로 확인합니다.

| 분야 | 학습 수준 | 확인할 결과물 |
| --- | --- | --- |
| [F1 AI & Computational Foundations](../foundations/F1-ai-computational.md) | L2 | 추정 오차와 재현 계산 |
| [F2 Modern Software Engineering](../foundations/F2-software-engineering.md) | L3 | 수용, 회귀 검사 |
| [T1 Data & Knowledge](../tracks/T1-data-knowledge.md) | L3 | 품질, 검색 relevance 검사 |
| [T2 Models & Training](../tracks/T2-models-training.md) | L3 | 분할, 훈련, 회귀 검증 |
| [T3 AI Systems & Inference](../tracks/T3-systems-inference.md) | L3 | 정확성, 부하, tail latency 검사 |
| [T4 Applications & Agents](../tracks/T4-applications-agents.md) | L3 | 작업 성공, 실패, 회귀 eval |
| [T5 Evaluation & Trust](../tracks/T5-evaluation-trust.md) | L3 | 측정 타당성, rater 신뢰도 |
| [T6 AI Product & Transformation](../tracks/T6-product-transformation.md) | L3 | 제품 성공, 실패, 출시 기준 |

T5는 평가 방법을 설계하는 전문 분야이고, Q1은 각 구현에 그 평가를 적용하는 공통 기준입니다.

[Agent Engineer에서 실습과 평가에 적용하기](../pathways/agent-engineer.md)

[이 파트의 전체 구성](../../README.md#q-공통-엔지니어링-요건) / [전체 지도](../../README.md)
