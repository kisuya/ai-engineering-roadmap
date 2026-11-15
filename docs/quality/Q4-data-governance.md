# Q4 Data Governance

원천, 접근, 보존과 삭제, 감사를 관리한다.

[Q 공통 엔지니어링 요건](../../README.md#q-공통-엔지니어링-요건)

## 설명과 실습

- [에이전트 상태와 장기 메모리](../topics/README.md#content-memory): 현재 과업의 상태와 과업 간 기억을 나누고 저장, 검색과 갱신을 검사한다.
- [보안 평가, Prompt Injection과 개인정보](../topics/README.md#content-security): 비신뢰 입력과 도구 권한, 개인정보의 흐름을 실패 사례로 검토한다.

## 관련 기술과 원문 자료

- [Data Lineage & Provenance](../topics/TECHNOLOGY_CATALOG.md#tech-data-lineage): 원천부터 변환을 거쳐 사용까지 데이터 이력을 추적한다.
- [Privacy Engineering](../topics/TECHNOLOGY_CATALOG.md#tech-privacy): 개인정보의 수집, 사용, 보존, 누출을 통제한다.
- [Agent Memory](../topics/TECHNOLOGY_CATALOG.md#tech-agent-memory): 과업 간 유용한 정보를 저장하고 필요할 때 회수하거나 갱신한다.

## 분야별로 확인할 결과물

아래 수준과 결과물은 각 분야의 학습 목표입니다. 실제 서비스의 운영 기준은 환경과 책임 범위에 맞게 별도로 확인합니다.

| 분야 | 학습 수준 | 확인할 결과물 |
| --- | --- | --- |
| [F1 AI & Computational Foundations](../foundations/F1-ai-computational.md) | L2 | 연습 데이터 출처와 이용 조건 |
| [F2 Modern Software Engineering](../foundations/F2-software-engineering.md) | L3 | 개발 입력의 보존과 삭제 정책 |
| [T1 Data & Knowledge](../tracks/T1-data-knowledge.md) | L3 | lineage, 보존과 삭제, 동의 |
| [T2 Models & Training](../tracks/T2-models-training.md) | L3 | 데이터 권리, 혼합 이력 |
| [T3 AI Systems & Inference](../tracks/T3-systems-inference.md) | L3 | 요청, cache 보존과 삭제 |
| [T4 Applications & Agents](../tracks/T4-applications-agents.md) | L3 | memory 수명, 사용자별 접근, 삭제 |
| [T5 Evaluation & Trust](../tracks/T5-evaluation-trust.md) | L3 | 평가 집합 권리, 노출, 보존 |
| [T6 AI Product & Transformation](../tracks/T6-product-transformation.md) | L3 | 고객 연구, 제품 데이터 정책 |

[Agent Engineer에서 실습과 평가에 적용하기](../pathways/agent-engineer.md)

[이 파트의 전체 구성](../../README.md#q-공통-엔지니어링-요건) / [전체 지도](../../README.md)
