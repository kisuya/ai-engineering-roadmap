# 분야별로 확인할 품질 요건

[Q 공통 품질 요건](README.md) / [전체 학습 과정](../CURRICULUM.md)

각 분야의 실습에서 확인할 품질과 보안, 운영 조건이다. 아래 수준과 결과물은 학습 목표이며 실제 서비스의 운영 기준은 환경과 책임 범위에 맞게 별도로 확인한다.

<a id="requirement-q1"></a>

## Q1 Evaluation & Reliability

성능, 품질, 회귀를 측정하고 수용 기준을 검사한다.

| 분야 | 학습 수준 | 확인할 결과물 |
| --- | --- | --- |
| [F1 AI & Computational Foundations](../foundations/ai-computational.md) | L2 | 추정 오차와 재현 계산 |
| [F2 Modern Software Engineering](../foundations/software-engineering.md) | L3 | 수용, 회귀 검사 |
| [T1 Data & Knowledge](../tracks/data-knowledge.md) | L3 | 품질, 검색 relevance 검사 |
| [T2 Models & Training](../tracks/models-training.md) | L3 | 분할, 훈련, 회귀 검증 |
| [T3 AI Systems & Inference](../tracks/systems-inference.md) | L3 | 정확성, 부하, tail latency 검사 |
| [T4 Applications & Agents](../tracks/applications-agents.md) | L3 | 작업 성공, 실패, 회귀 eval |
| [T5 Evaluation & Trust](../tracks/evaluation-trust.md) | L3 | 측정 타당성, rater 신뢰도 |
| [T6 AI Product & Transformation](../tracks/product-transformation.md) | L3 | 제품 성공, 실패, 출시 기준 |

<a id="requirement-q2"></a>

## Q2 Security & Identity

신원, 권한, 비신뢰 입력과 도구 실행 경계를 통제한다.

| 분야 | 학습 수준 | 확인할 결과물 |
| --- | --- | --- |
| [F1 AI & Computational Foundations](../foundations/ai-computational.md) | L2 | 실험 입력, 코드의 접근 경계 |
| [F2 Modern Software Engineering](../foundations/software-engineering.md) | L3 | 인증, 권한, secret 관리 |
| [T1 Data & Knowledge](../tracks/data-knowledge.md) | L3 | 저장, 검색 접근 정책 |
| [T2 Models & Training](../tracks/models-training.md) | L3 | 훈련 데이터, 가중치 보호 |
| [T3 AI Systems & Inference](../tracks/systems-inference.md) | L3 | tenant, 장치, serving 격리 |
| [T4 Applications & Agents](../tracks/applications-agents.md) | L3 | agent identity, 도구 scope, OBO 경계 |
| [T5 Evaluation & Trust](../tracks/evaluation-trust.md) | L3 | 공격 실험 격리, 권한 |
| [T6 AI Product & Transformation](../tracks/product-transformation.md) | L3 | 제품 동의, 역할별 접근 |

<a id="requirement-q3"></a>

## Q3 Observability & Operations

실행을 추적하고 장애, 재시도, 복구를 관리한다.

| 분야 | 학습 수준 | 확인할 결과물 |
| --- | --- | --- |
| [F1 AI & Computational Foundations](../foundations/ai-computational.md) | L2 | 실험 seed, 설정, 실행 기록 |
| [F2 Modern Software Engineering](../foundations/software-engineering.md) | L3 | 배포 관측과 rollback |
| [T1 Data & Knowledge](../tracks/data-knowledge.md) | L3 | pipeline freshness, 재처리 |
| [T2 Models & Training](../tracks/models-training.md) | L3 | 훈련 로그, checkpoint 복구 |
| [T3 AI Systems & Inference](../tracks/systems-inference.md) | L3 | SLO, profile, 장애 복구 |
| [T4 Applications & Agents](../tracks/applications-agents.md) | L3 | trace, 재시도, 중단, replay |
| [T5 Evaluation & Trust](../tracks/evaluation-trust.md) | L3 | 평가 버전, 재현 기록 |
| [T6 AI Product & Transformation](../tracks/product-transformation.md) | L3 | 제품 지표, 장애 대응 |

<a id="requirement-q4"></a>

## Q4 Data Governance

원천, 접근, 보존과 삭제, 감사를 관리한다.

| 분야 | 학습 수준 | 확인할 결과물 |
| --- | --- | --- |
| [F1 AI & Computational Foundations](../foundations/ai-computational.md) | L2 | 연습 데이터 출처와 이용 조건 |
| [F2 Modern Software Engineering](../foundations/software-engineering.md) | L3 | 개발 입력의 보존과 삭제 정책 |
| [T1 Data & Knowledge](../tracks/data-knowledge.md) | L3 | lineage, 보존과 삭제, 동의 |
| [T2 Models & Training](../tracks/models-training.md) | L3 | 데이터 권리, 혼합 이력 |
| [T3 AI Systems & Inference](../tracks/systems-inference.md) | L3 | 요청, cache 보존과 삭제 |
| [T4 Applications & Agents](../tracks/applications-agents.md) | L3 | memory 수명, 사용자별 접근, 삭제 |
| [T5 Evaluation & Trust](../tracks/evaluation-trust.md) | L3 | 평가 집합 권리, 노출, 보존 |
| [T6 AI Product & Transformation](../tracks/product-transformation.md) | L3 | 고객 연구, 제품 데이터 정책 |

<a id="requirement-q5"></a>

## Q5 AI Economics

토큰, GPU, 요청, 사업 단위의 비용과 가치를 측정한다.

| 분야 | 학습 수준 | 확인할 결과물 |
| --- | --- | --- |
| [F1 AI & Computational Foundations](../foundations/ai-computational.md) | L2 | 실험 자원 예산 |
| [F2 Modern Software Engineering](../foundations/software-engineering.md) | L3 | 개발, 운영 비용 추적 |
| [T1 Data & Knowledge](../tracks/data-knowledge.md) | L3 | 저장, 처리, 검색 단가 |
| [T2 Models & Training](../tracks/models-training.md) | L3 | 훈련 FLOPs, GPU 예산 |
| [T3 AI Systems & Inference](../tracks/systems-inference.md) | L3 | GPU, 요청당 원가 |
| [T4 Applications & Agents](../tracks/applications-agents.md) | L3 | 작업당 토큰, 도구, 시간 budget |
| [T5 Evaluation & Trust](../tracks/evaluation-trust.md) | L3 | 측정당 비용, 표본 예산 |
| [T6 AI Product & Transformation](../tracks/product-transformation.md) | L3 | unit economics, ROI 가정 |

<a id="requirement-q6"></a>

## Q6 Human-AI Operations

사람의 승인, 이관, 책임과 작업 변경을 설계한다.

| 분야 | 학습 수준 | 확인할 결과물 |
| --- | --- | --- |
| [F1 AI & Computational Foundations](../foundations/ai-computational.md) | L2 | 가정, 결론의 사람 검토 |
| [F2 Modern Software Engineering](../foundations/software-engineering.md) | L3 | PR 승인과 개발 책임 |
| [T1 Data & Knowledge](../tracks/data-knowledge.md) | L3 | curation 검토, 에스컬레이션 |
| [T2 Models & Training](../tracks/models-training.md) | L3 | 훈련, 모델 공개 승인 |
| [T3 AI Systems & Inference](../tracks/systems-inference.md) | L3 | incident 책임, 운영 이관 |
| [T4 Applications & Agents](../tracks/applications-agents.md) | L3 | 사람 승인, escalation, 취소 |
| [T5 Evaluation & Trust](../tracks/evaluation-trust.md) | L3 | rater 교육, 이견, 판정 책임 |
| [T6 AI Product & Transformation](../tracks/product-transformation.md) | L3 | 프로세스 변경, 책임, adoption |
