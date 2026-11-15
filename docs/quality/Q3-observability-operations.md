# Q3 Observability & Operations

실행을 추적하고 장애, 재시도, 복구를 관리한다.

[Q 공통 엔지니어링 요건](../../README.md#q-공통-엔지니어링-요건)

## 설명과 실습

- [상태, 보안과 배포 결과 검증](../topics/README.md#content-verification-delivery): AI로 만든 소프트웨어의 결함과 저장 상태, 접근 경계와 배포 결과를 확인한다.
- [GPU 계산, 커널과 성능 측정](../topics/README.md#content-gpu-kernels): 실행 병목을 측정하고 GPU 커널의 정확성과 성능을 함께 확인한다.

## 관련 기술과 원문 자료

- [Performance Profiling & Benchmarking](../topics/TECHNOLOGY_CATALOG.md#tech-profiling): 시간, 메모리, 연산, 통신의 병목을 측정한다.
- [Agent Runtime](../topics/TECHNOLOGY_CATALOG.md#tech-agent-runtime): 에이전트의 실행, 복구, 격리, 수명주기를 관리한다.
- [Release & Delivery Operations](../topics/TECHNOLOGY_CATALOG.md#tech-delivery-operations): 환경, 설정, 버전, 서비스 상태를 관리한다.

## 분야별로 확인할 결과물

아래 수준과 결과물은 각 분야의 학습 목표입니다. 실제 서비스의 운영 기준은 환경과 책임 범위에 맞게 별도로 확인합니다.

| 분야 | 학습 수준 | 확인할 결과물 |
| --- | --- | --- |
| [F1 AI & Computational Foundations](../foundations/F1-ai-computational.md) | L2 | 실험 seed, 설정, 실행 기록 |
| [F2 Modern Software Engineering](../foundations/F2-software-engineering.md) | L3 | 배포 관측과 rollback |
| [T1 Data & Knowledge](../tracks/T1-data-knowledge.md) | L3 | pipeline freshness, 재처리 |
| [T2 Models & Training](../tracks/T2-models-training.md) | L3 | 훈련 로그, checkpoint 복구 |
| [T3 AI Systems & Inference](../tracks/T3-systems-inference.md) | L3 | SLO, profile, 장애 복구 |
| [T4 Applications & Agents](../tracks/T4-applications-agents.md) | L3 | trace, 재시도, 중단, replay |
| [T5 Evaluation & Trust](../tracks/T5-evaluation-trust.md) | L3 | 평가 버전, 재현 기록 |
| [T6 AI Product & Transformation](../tracks/T6-product-transformation.md) | L3 | 제품 지표, 장애 대응 |

[Agent Engineer에서 실습과 평가에 적용하기](../pathways/agent-engineer.md)

[이 파트의 전체 구성](../../README.md#q-공통-엔지니어링-요건) / [전체 지도](../../README.md)
