# 공통 품질 요건

모든 분야의 구현과 운영에서 확인할 여섯 가지 기준입니다. 관련 주제에서 설명과 실습을 읽고, 각 요건에서 분야별 확인할 결과물을 볼 수 있습니다.

<a id="requirement-q1"></a>

## [Q1 Evaluation & Reliability](requirements.md#requirement-q1)

성능, 품질, 회귀를 측정하고 수용 기준을 검사한다.

- [상태, 보안과 배포 결과 검증](../topics/README.md#content-verification-delivery)
- [모델 평가, LLM Judge와 사람의 판정](../topics/README.md#content-judging)
- [신뢰도, 분포 변화와 지속 평가](../topics/README.md#content-reliability)

기술별 참고: [Model Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-model-evaluation), [Testing & Verification](../topics/TECHNOLOGY_CATALOG.md#tech-software-testing), [Continuous Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-continuous-evaluation)

<a id="requirement-q2"></a>

## [Q2 Security & Identity](requirements.md#requirement-q2)

신원, 권한, 비신뢰 입력과 도구 실행 경계를 통제한다.

- [상태, 보안과 배포 결과 검증](../topics/README.md#content-verification-delivery)
- [보안 평가, Prompt Injection과 개인정보](../topics/README.md#content-security)

기술별 참고: [Authentication & OAuth Integration](../topics/TECHNOLOGY_CATALOG.md#tech-oauth-identity), [Prompt Injection Defense](../topics/TECHNOLOGY_CATALOG.md#tech-prompt-injection), [Security Evaluation & Red Teaming](../topics/TECHNOLOGY_CATALOG.md#tech-security-evaluation)

<a id="requirement-q3"></a>

## [Q3 Observability & Operations](requirements.md#requirement-q3)

실행을 추적하고 장애, 재시도, 복구를 관리한다.

- [상태, 보안과 배포 결과 검증](../topics/README.md#content-verification-delivery)
- [GPU 계산, 커널과 성능 측정](../topics/README.md#content-gpu-kernels)

기술별 참고: [Performance Profiling & Benchmarking](../topics/TECHNOLOGY_CATALOG.md#tech-profiling), [Agent Runtime](../topics/TECHNOLOGY_CATALOG.md#tech-agent-runtime), [Release & Delivery Operations](../topics/TECHNOLOGY_CATALOG.md#tech-delivery-operations)

<a id="requirement-q4"></a>

## [Q4 Data Governance](requirements.md#requirement-q4)

원천, 접근, 보존과 삭제, 감사를 관리한다.

- [에이전트 상태와 장기 메모리](../topics/README.md#content-memory)
- [보안 평가, Prompt Injection과 개인정보](../topics/README.md#content-security)

기술별 참고: [Data Lineage & Provenance](../topics/TECHNOLOGY_CATALOG.md#tech-data-lineage), [Privacy Engineering](../topics/TECHNOLOGY_CATALOG.md#tech-privacy), [Agent Memory](../topics/TECHNOLOGY_CATALOG.md#tech-agent-memory)

<a id="requirement-q5"></a>

## [Q5 AI Economics](requirements.md#requirement-q5)

토큰, GPU, 요청, 사업 단위의 비용과 가치를 측정한다.

- [Multi-agent와 Agent Optimization](../topics/README.md#content-agent-frontiers)

기술별 참고: [Inference Cost Optimization](../topics/TECHNOLOGY_CATALOG.md#tech-inference-economics), [AI Economics & ROI](../topics/TECHNOLOGY_CATALOG.md#tech-ai-economics), [Agent Optimization](../topics/TECHNOLOGY_CATALOG.md#tech-agent-optimization)

<a id="requirement-q6"></a>

## [Q6 Human-AI Operations](requirements.md#requirement-q6)

사람의 승인, 이관, 책임과 작업 변경을 설계한다.

- [Agent Harness와 사람의 승인](../topics/README.md#content-harness)

기술별 참고: [Human-in-the-Loop Systems](../topics/TECHNOLOGY_CATALOG.md#tech-human-in-loop), [Workflow & Business Process Redesign](../topics/TECHNOLOGY_CATALOG.md#tech-workflow-redesign), [AI-Native Organizations](../topics/TECHNOLOGY_CATALOG.md#tech-ai-native-org)

T5는 평가 방법을 설계하는 전문 분야이고, Q1은 각 구현에 그 평가를 적용하는 공통 기준입니다.

[분야별 학습 수준과 확인할 결과물](requirements.md)에서 F1/F2와 T1~T6의 적용 범위를 비교한다. 이 학습 목표가 실제 서비스의 운영 조건을 모두 충족했다는 뜻은 아니다.

[Agent Engineer에서 실습과 평가에 적용하기](../pathways/agent-engineer.md)

[전체 학습 과정](../CURRICULUM.md) / [전체 지도](../../README.md)
