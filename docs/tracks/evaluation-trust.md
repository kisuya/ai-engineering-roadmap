# T5 Evaluation & Trust

모델과 에이전트의 성능, 안전성, 보안과 영향을 평가하는 방법을 설계하고 검증한다.

[전체 학습 과정](../CURRICULUM.md#tracks) / [세부 영역과 기술](../topics/TECHNOLOGY_CATALOG.md#area-t5)

## 학습 목표

성능과 신뢰에 관한 주장을 검증할 평가 방법과 실험을 설계한다.

<a id="technology-map"></a>

## 세부 기술 지도

![T5의 세부 영역과 소속 기술](../assets/technology-map-t5.svg)

[기술 지도 크게 보기](../assets/technology-map-t5.svg)

큰 상자는 세부 영역, 작은 상자는 소속 기술이다. 위치와 묶음은 분류를 보여주며 학습 순서를 뜻하지 않는다. 크게 보기에서 기술 이름을 누르면 정의와 참고 자료를 읽을 수 있다.

<details>
<summary>세부 영역의 범위</summary>

| 세부 영역 | 배우는 내용 |
| --- | --- |
| [Measurement Science](../topics/TECHNOLOGY_CATALOG.md#area-t5-1) | 평가 대상과 기준, 벤치마크와 측정 모델을 설계하고 타당성과 통계적 신뢰도를 검토한다. |
| [Evaluation Engineering](../topics/TECHNOLOGY_CATALOG.md#area-t5-2) | 모델과 에이전트의 평가를 구현하고 사람 및 모델 기반 판정, 오류 분석과 지속 평가를 다룬다. |
| [Safety, Security & Trust](../topics/TECHNOLOGY_CATALOG.md#area-t5-3) | 분포 변화와 설명 가능성, 안전과 보안, 개인정보와 공정성을 검토한다. |

</details>

<a id="prerequisites"></a>

<details>
<summary>직접 구현에 필요한 선수관계</summary>

선택한 기술을 직접 구현하기 전에 확인할 지식과 최소 수준이다. 기술의 분류나 아래의 권장 학습 흐름과 구분한다. API를 활용하는 모듈의 준비 사항은 해당 모듈에서 확인한다.

| 직접 구현할 기술 | 먼저 확인할 선수지식 |
| --- | --- |
| [Evaluation Methodology](../topics/TECHNOLOGY_CATALOG.md#tech-evaluation-methodology) | [Statistics & Inference](../topics/TECHNOLOGY_CATALOG.md#tech-statistics) (L2 원리 설명) |
| [Benchmark Design](../topics/TECHNOLOGY_CATALOG.md#tech-benchmark-design) | [Evaluation Methodology](../topics/TECHNOLOGY_CATALOG.md#tech-evaluation-methodology) (L2 원리 설명) |
| [Measurement Validity](../topics/TECHNOLOGY_CATALOG.md#tech-measurement-validity) | [Evaluation Methodology](../topics/TECHNOLOGY_CATALOG.md#tech-evaluation-methodology) (L2 원리 설명) |
| [Statistical Reliability](../topics/TECHNOLOGY_CATALOG.md#tech-statistical-reliability) | [Statistics & Inference](../topics/TECHNOLOGY_CATALOG.md#tech-statistics) (L2 원리 설명) |
| [Predictive Measurement Models](../topics/TECHNOLOGY_CATALOG.md#tech-predictive-evaluation) | [Statistics & Inference](../topics/TECHNOLOGY_CATALOG.md#tech-statistics) (L2 원리 설명)<br>[Machine Learning Fundamentals](../topics/TECHNOLOGY_CATALOG.md#tech-machine-learning) (L2 원리 설명) |
| [Model Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-model-evaluation) | [Evaluation Methodology](../topics/TECHNOLOGY_CATALOG.md#tech-evaluation-methodology) (L2 원리 설명) |
| [Agent Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-agent-evaluation) | [Evaluation Methodology](../topics/TECHNOLOGY_CATALOG.md#tech-evaluation-methodology) (L2 원리 설명)<br>[Agent State](../topics/TECHNOLOGY_CATALOG.md#tech-agent-state) (L2 원리 설명) |
| [LLM-as-a-Judge](../topics/TECHNOLOGY_CATALOG.md#tech-llm-judge) | [Model Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-model-evaluation) (L2 원리 설명)<br>[LLM API Integration](../topics/TECHNOLOGY_CATALOG.md#tech-llm-api) (L2 원리 설명) |
| [Human Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-human-evaluation) | [Statistical Reliability](../topics/TECHNOLOGY_CATALOG.md#tech-statistical-reliability) (L2 원리 설명) |
| [Continuous Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-continuous-evaluation) | [Model Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-model-evaluation) (L2 원리 설명)<br>[DevOps & CI/CD](../topics/TECHNOLOGY_CATALOG.md#tech-cicd) (L2 원리 설명) |
| [Distribution Shift & Robustness](../topics/TECHNOLOGY_CATALOG.md#tech-distribution-shift) | [Model Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-model-evaluation) (L2 원리 설명)<br>[Statistics & Inference](../topics/TECHNOLOGY_CATALOG.md#tech-statistics) (L2 원리 설명) |
| [Prompt Injection Defense](../topics/TECHNOLOGY_CATALOG.md#tech-prompt-injection) | [Tool Use & Function Calling](../topics/TECHNOLOGY_CATALOG.md#tech-tool-use) (L2 원리 설명)<br>[Security Evaluation & Red Teaming](../topics/TECHNOLOGY_CATALOG.md#tech-security-evaluation) (L2 원리 설명) |
| [Security Evaluation & Red Teaming](../topics/TECHNOLOGY_CATALOG.md#tech-security-evaluation) | [Testing & Verification](../topics/TECHNOLOGY_CATALOG.md#tech-software-testing) (L2 원리 설명) |

</details>

## 필요한 기초

[F1의 수학과 모델 원리](../foundations/ai-computational.md), [F2의 소프트웨어 개발과 검증](../foundations/software-engineering.md) 중 실습에 필요한 부분을 보충한다. 직접 구현에 필요한 선수지식은 각 기술의 설명에서, 모듈의 준비 사항은 역할별 과정에서 확인한다.

<a id="study-flow"></a>

## 학습 흐름

권장 학습 순서다. 모든 단계를 각 기술의 필수 선수조건으로 해석하지 않는다.

<a id="step-1"></a>

### 1. 측정과 통계

측정 대상과 점수의 의미, 변동과 가정을 구분한다.

**주요 기술**: [Evaluation Methodology](../topics/TECHNOLOGY_CATALOG.md#tech-evaluation-methodology), [Measurement Validity](../topics/TECHNOLOGY_CATALOG.md#tech-measurement-validity), [Statistical Reliability](../topics/TECHNOLOGY_CATALOG.md#tech-statistical-reliability)

**개념과 실습**

- [평가 목적, Benchmark와 측정 타당성](../topics/README.md#content-validity)
- [신뢰도, 분포 변화와 지속 평가](../topics/README.md#content-reliability)

<a id="step-2"></a>

### 2. 과업과 benchmark

대표 과업과 환경, 채점 기준을 구현한다.

**주요 기술**: [Benchmark Design](../topics/TECHNOLOGY_CATALOG.md#tech-benchmark-design), [Model Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-model-evaluation), [Agent Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-agent-evaluation)

**개념과 실습**

- [평가 목적, Benchmark와 측정 타당성](../topics/README.md#content-validity)
- [모델 평가, LLM Judge와 사람의 판정](../topics/README.md#content-judging)
- [에이전트 평가와 실패 분석](../topics/README.md#content-agent-evaluation)

<a id="step-3"></a>

### 3. judge와 사람 평가

평가자의 이견과 편향을 확인하고 오류를 분류한다.

**주요 기술**: [LLM-as-a-Judge](../topics/TECHNOLOGY_CATALOG.md#tech-llm-judge), [Human Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-human-evaluation), [Error Analysis](../topics/TECHNOLOGY_CATALOG.md#tech-error-analysis)

**개념과 실습**

- [모델 평가, LLM Judge와 사람의 판정](../topics/README.md#content-judging)
- [에이전트 평가와 실패 분석](../topics/README.md#content-agent-evaluation)

<a id="step-4"></a>

### 4. 안전과 회귀

공격과 분포 변화, 변경에 대한 실패를 찾아 재검증한다.

**주요 기술**: [Security Evaluation & Red Teaming](../topics/TECHNOLOGY_CATALOG.md#tech-security-evaluation), [Prompt Injection Defense](../topics/TECHNOLOGY_CATALOG.md#tech-prompt-injection), [Distribution Shift & Robustness](../topics/TECHNOLOGY_CATALOG.md#tech-distribution-shift), [Continuous Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-continuous-evaluation)

**개념과 실습**

- [신뢰도, 분포 변화와 지속 평가](../topics/README.md#content-reliability)
- [보안 평가, Prompt Injection과 개인정보](../topics/README.md#content-security)

## 이어서 공부할 주제

**Measurement Science**

- [평가 결과의 예측 모델](../topics/README.md#content-predictive-measurement)

## 통합 프로젝트

평가 도구, 타당성 근거와 실패 분석 보고서

### 프로젝트에서 확인할 것

| 품질 요건 | 확인할 결과물 |
| --- | --- |
| [Q1 Evaluation & Reliability](../quality/requirements.md#requirement-q1) | 측정 타당성, rater 신뢰도 |
| [Q2 Security & Identity](../quality/requirements.md#requirement-q2) | 공격 실험 격리, 권한 |
| [Q3 Observability & Operations](../quality/requirements.md#requirement-q3) | 평가 버전, 재현 기록 |
| [Q4 Data Governance](../quality/requirements.md#requirement-q4) | 평가 집합 권리, 노출, 보존 |
| [Q5 AI Economics](../quality/requirements.md#requirement-q5) | 측정당 비용, 표본 예산 |
| [Q6 Human-AI Operations](../quality/requirements.md#requirement-q6) | rater 교육, 이견, 판정 책임 |

## 관련 학습 과정

| 과정 | 이 트랙과의 연결 |
| --- | --- |
| [Agent Engineer](../pathways/agent-engineer.md)<br>[여섯 모듈의 상세 안내](../pathways/agent-engineer.md) | 다른 트랙과 함께 사용하는 분야 |
| [Model Engineer](../pathways/model-engineer.md) | 다른 트랙과 함께 사용하는 분야 |
| [AI Platform Engineer](../pathways/platform-engineer.md) | 다른 트랙과 함께 사용하는 분야 |
| [Applied AI / AX](../pathways/applied-ai-ax.md) | 다른 트랙과 함께 사용하는 분야 |

[이 분야의 학습 주제](../topics/README.md#content-area-t5) / [도메인](../domains/README.md) / [모달리티](../modalities/README.md) / [다른 트랙 보기](README.md) / [전체 지도](../../README.md)
