# Q2 Security & Identity

신원, 권한, 비신뢰 입력과 도구 실행 경계를 통제한다.

[Q 공통 엔지니어링 요건](../../README.md#q-공통-엔지니어링-요건)

## 설명과 실습

- [상태, 보안과 배포 결과 검증](../topics/README.md#content-verification-delivery): AI로 만든 소프트웨어의 결함과 저장 상태, 접근 경계와 배포 결과를 확인한다.
- [보안 평가, Prompt Injection과 개인정보](../topics/README.md#content-security): 비신뢰 입력과 도구 권한, 개인정보의 흐름을 실패 사례로 검토한다.

## 관련 기술과 원문 자료

- [Authentication & OAuth Integration](../topics/TECHNOLOGY_CATALOG.md#tech-oauth-identity): 인증, 토큰, 권한 범위를 소프트웨어에 통합한다.
- [Prompt Injection Defense](../topics/TECHNOLOGY_CATALOG.md#tech-prompt-injection): 비신뢰 입력이 지시와 권한 경계를 넘는 것을 방어한다.
- [Security Evaluation & Red Teaming](../topics/TECHNOLOGY_CATALOG.md#tech-security-evaluation): 공격 관점에서 시스템의 보안 실패를 찾는다.

## 분야별로 확인할 결과물

아래 수준과 결과물은 각 분야의 학습 목표입니다. 실제 서비스의 운영 기준은 환경과 책임 범위에 맞게 별도로 확인합니다.

| 분야 | 학습 수준 | 확인할 결과물 |
| --- | --- | --- |
| [F1 AI & Computational Foundations](../foundations/F1-ai-computational.md) | L2 | 실험 입력, 코드의 접근 경계 |
| [F2 Modern Software Engineering](../foundations/F2-software-engineering.md) | L3 | 인증, 권한, secret 관리 |
| [T1 Data & Knowledge](../tracks/T1-data-knowledge.md) | L3 | 저장, 검색 접근 정책 |
| [T2 Models & Training](../tracks/T2-models-training.md) | L3 | 훈련 데이터, 가중치 보호 |
| [T3 AI Systems & Inference](../tracks/T3-systems-inference.md) | L3 | tenant, 장치, serving 격리 |
| [T4 Applications & Agents](../tracks/T4-applications-agents.md) | L3 | agent identity, 도구 scope, OBO 경계 |
| [T5 Evaluation & Trust](../tracks/T5-evaluation-trust.md) | L3 | 공격 실험 격리, 권한 |
| [T6 AI Product & Transformation](../tracks/T6-product-transformation.md) | L3 | 제품 동의, 역할별 접근 |

[Agent Engineer에서 실습과 평가에 적용하기](../pathways/agent-engineer.md)

[이 파트의 전체 구성](../../README.md#q-공통-엔지니어링-요건) / [전체 지도](../../README.md)
