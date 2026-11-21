# AI Platform Engineer

실행 중인 추론 서비스의 성능과 비용을 측정하고 장애 후 복구를 확인한다.

| 구성 | 연결되는 분야 |
| --- | --- |
| 필요한 기반 | [F0 AI Problem Solving & Judgment](../foundations/F0-ai-problem-solving.md), [F1 AI & Computational Foundations](../foundations/F1-ai-computational.md), [F2 Modern Software Engineering](../foundations/F2-software-engineering.md) |
| 핵심 트랙 | [T3 AI Systems & Inference](../tracks/T3-systems-inference.md) |
| 함께 쓰는 분야 | [T1 Data & Knowledge](../tracks/T1-data-knowledge.md), [F2 Modern Software Engineering](../foundations/F2-software-engineering.md), [T5 Evaluation & Trust](../tracks/T5-evaluation-trust.md) |

<a id="completion"></a>

## 수준별 필수 실습과 수료 기준

요청 집합과 실행 환경을 보관하고 도움을 받은 부분을 표시한다. 최종 운영 판단은 본인이 설명한다.

<a id="finish-p4"></a>

### P4 부하를 측정하고 장애 후 서비스를 복구하기

**필수 실습**

1. 작은 추론 서비스를 실행하고 고정 요청 집합을 보낸다. 응답 정확성, 오류율, p95 지연, 통과 조건을 먼저 정한다.
2. 두 부하 수준에서 처리량과 요청당 비용을 기록한다. 단가를 가정했다면 자원 사용량과 계산식을 남긴다.
3. 프로세스를 중단하고 복구한다. 같은 요청을 다시 보내 품질, 실패율과 지연을 복구 전후로 비교한다.

**혼자 수행할 과제**  새 부하 패턴이나 장애 조건 하나를 받아 병목을 찾아낸다. 변경 하나를 적용하거나 되돌린 뒤 같은 조건으로 재측정하고 운영 여부를 결정한다.

**제출물**  서비스와 부하 실행 명령, 측정 원본, SLO와 단가 가정, 장애 재현 및 복구 기록, 변경 판단

**수료 기준**

- 제출한 명령으로 정상, 장애, 복구 상태를 재현하고 복구에 걸린 시간을 확인할 수 있다.
- 같은 품질 기준에서 처리량, 지연과 비용을 비교하고 기준 미달 시 되돌릴 조건을 제시한다.

## 실습에 쓰는 학습 주제

### 1. 기반 보충

**기초 보충**: [역전파와 신경망 실험](../topics/README.md#content-neural-foundations), [LLM의 동작과 활용의 경계](../topics/README.md#content-llm-foundations), [요구사항과 AI 개발의 수용 조건](../topics/README.md#content-specification), [Coding Agent의 문맥과 재사용 절차](../topics/README.md#content-coding-context), [상태, 보안과 배포 결과 검증](../topics/README.md#content-verification-delivery)

**함께 살펴보기**: [토큰화와 임베딩](../topics/README.md#content-representations), [Attention, Transformer와 모델 구조](../topics/README.md#content-transformer)

### 2. 기본 서비스와 부하 측정

**핵심 학습**: [모델 서빙, Prefill/Decode와 KV Cache](../topics/README.md#content-serving-cache)

### 3. 장애 복구와 운영 판단

**핵심 학습**: [평가 목적, Benchmark와 측정 타당성](../topics/README.md#content-validity), [신뢰도, 분포 변화와 지속 평가](../topics/README.md#content-reliability), [보안 평가, Prompt Injection과 개인정보](../topics/README.md#content-security)

### 4. 병목에 따른 선택 심화

**선택 심화**: [GPU 계산, 커널과 성능 측정](../topics/README.md#content-gpu-kernels), [분산 훈련과 체크포인트](../topics/README.md#content-distributed-training), [Speculative Decoding의 후보와 검증](../topics/README.md#content-speculative-decoding), [양자화와 컴파일러](../topics/README.md#content-quantization-compilers)

## 통합 프로젝트

품질과 성능, 비용 및 장애 복구를 검증한 AI 실행 기반

**품질과 운영의 책임**: 서비스의 성능과 비용, 접근 통제, 관찰 및 복구를 검증한다.

[평가와 품질보증](../tracks/T5-evaluation-trust.md#quality-assurance)

[이 파트의 전체 구성](README.md) / [전체 지도](../../README.md)
