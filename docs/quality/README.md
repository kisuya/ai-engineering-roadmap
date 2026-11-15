# Q 공통 품질 요건

Q1~Q6은 모든 트랙의 구현과 운영에서 확인할 조건이다. 각 분야가 책임지는 범위에 맞게 학습 깊이와 결과물을 정한다.

| 요건 | 확인할 내용 | 관련 기술 |
| --- | --- | --- |
| [Q1 Evaluation & Reliability](requirements.md#requirement-q1) | 성능, 품질, 회귀를 측정하고 수용 기준을 검사한다. | [Model Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-model-evaluation), [Testing & Verification](../topics/TECHNOLOGY_CATALOG.md#tech-software-testing), [Continuous Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-continuous-evaluation) |
| [Q2 Security & Identity](requirements.md#requirement-q2) | 신원, 권한, 비신뢰 입력과 도구 실행 경계를 통제한다. | [Authentication & OAuth Integration](../topics/TECHNOLOGY_CATALOG.md#tech-oauth-identity), [Prompt Injection Defense](../topics/TECHNOLOGY_CATALOG.md#tech-prompt-injection), [Security Evaluation & Red Teaming](../topics/TECHNOLOGY_CATALOG.md#tech-security-evaluation) |
| [Q3 Observability & Operations](requirements.md#requirement-q3) | 실행을 추적하고 장애, 재시도, 복구를 관리한다. | [Performance Profiling & Benchmarking](../topics/TECHNOLOGY_CATALOG.md#tech-profiling), [Agent Runtime](../topics/TECHNOLOGY_CATALOG.md#tech-agent-runtime), [Release & Delivery Operations](../topics/TECHNOLOGY_CATALOG.md#tech-delivery-operations) |
| [Q4 Data Governance](requirements.md#requirement-q4) | 원천, 접근, 보존과 삭제, 감사를 관리한다. | [Data Lineage & Provenance](../topics/TECHNOLOGY_CATALOG.md#tech-data-lineage), [Privacy Engineering](../topics/TECHNOLOGY_CATALOG.md#tech-privacy), [Agent Memory](../topics/TECHNOLOGY_CATALOG.md#tech-agent-memory) |
| [Q5 AI Economics](requirements.md#requirement-q5) | 토큰, GPU, 요청, 사업 단위의 비용과 가치를 측정한다. | [Inference Cost Optimization](../topics/TECHNOLOGY_CATALOG.md#tech-inference-economics), [AI Economics & ROI](../topics/TECHNOLOGY_CATALOG.md#tech-ai-economics), [Agent Optimization](../topics/TECHNOLOGY_CATALOG.md#tech-agent-optimization) |
| [Q6 Human-AI Operations](requirements.md#requirement-q6) | 사람의 승인, 이관, 책임과 작업 변경을 설계한다. | [Human-in-the-Loop Systems](../topics/TECHNOLOGY_CATALOG.md#tech-human-in-loop), [Workflow & Business Process Redesign](../topics/TECHNOLOGY_CATALOG.md#tech-workflow-redesign), [AI-Native Organizations](../topics/TECHNOLOGY_CATALOG.md#tech-ai-native-org) |

T5는 평가 방법과 검증 도구를 개발하는 전문 트랙이다. Q1은 각 구현에서 성능과 회귀, 수용 기준을 확인하는 공통 의무다.

[분야별 학습 수준과 확인할 결과물](requirements.md)에서 F1/F2와 T1~T6의 적용 범위를 비교한다. 이 학습 목표가 실제 서비스의 운영 조건을 모두 충족했다는 뜻은 아니다.

[Agent Engineer에서 실습과 평가에 적용하기](../pathways/agent-engineer.md)

[전체 학습 과정](../CURRICULUM.md) / [전체 지도](../../README.md)
