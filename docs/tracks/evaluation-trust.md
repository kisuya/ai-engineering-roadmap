# T5 Evaluation & Trust

모델과 에이전트의 성능, 안전성, 보안과 영향을 평가하는 방법을 설계하고 검증한다.

[전체 학습 과정](../CURRICULUM.md#tracks) / [세부 영역과 기술](../topics/TECHNOLOGY_CATALOG.md#area-t5) / [Stanford 강의와 Syllabus](#courses)

주제 제목을 누르면 설명과 실습을 읽을 수 있습니다. 원문 자료의 수준과 필수 여부는 해당 강의를 기준으로 표시합니다.

<a id="study-area-t5-1"></a>

## Measurement Science

평가 대상과 기준, 벤치마크와 측정 모델을 설계하고 타당성과 통계적 신뢰도를 검토한다.

<a id="study-content-validity"></a>

### [평가 목적, Benchmark와 측정 타당성](../topics/README.md#content-validity)

무엇을 평가하는지와 어떤 결론을 내릴지 정하고 지표의 타당성을 검토한다.

- 원문 자료 예: [CS 321M 2026 봄: Validity Analysis, sections 2–4, PDF 1, 2, 3, 4, 5쪽](https://drive.google.com/file/d/1AhbuZ8I8jB8a3B1j_jB69sCkTvRLBitK/view) (Evaluation Methodology, 원 강의 L3 구현 요구, 필수)

<a id="study-content-predictive-measurement"></a>

### [평가 결과의 예측 모델](../topics/README.md#content-predictive-measurement)

모델과 문항의 관측 결과로 다른 평가 결과를 예측하고 일반화 범위를 검토한다.

- 원문 자료 예: [CS 321M 2026 봄: Competition sections 1–3, Grading 3.1, PDF 1, 2, 3, 4, 5쪽](https://drive.google.com/file/d/1u-DZASH-PyuGUOolwFVjR8IFGBI1cWRR/view) (Predictive Measurement Models, 원 강의 L3 구현 요구, 필수)

[이 영역의 기술과 선수지식](../topics/TECHNOLOGY_CATALOG.md#area-t5-1)

<a id="study-area-t5-2"></a>

## Evaluation Engineering

모델과 에이전트의 평가를 구현하고 사람 및 모델 기반 판정, 오류 분석과 지속 평가를 다룬다.

<a id="study-content-judging"></a>

### [모델 평가, LLM Judge와 사람의 판정](../topics/README.md#content-judging)

평가 기준과 표본을 정하고 모델 기반 판정을 사람의 기준과 대조한다.

- 원문 자료 예: [CS 224N 2026 겨울: heading Winter 2026; Schedule A4 links](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/); [CS 224N 2026 겨울: A4 parts 2–4; fixed-archive association; cover/body mismatch remains, PDF 1, 3, 4, 5, 6쪽](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/assignments_w26/a4.pdf); [CS 224N 2026 겨울: ZIP cs224n-A4-student/README.md and task modules](https://web.stanford.edu/class/cs224n/assignments_w26/a4.zip) (Model Evaluation, 원 강의 L3 구현 요구, 필수)

<a id="study-content-agent-evaluation"></a>

### [에이전트 평가와 실패 분석](../topics/README.md#content-agent-evaluation)

최종 답뿐 아니라 행동과 환경 상태를 포함해 과업 성공과 실패를 평가한다.

- 원문 자료 예: [CS 329Z 2026 가을: Coursework: HW1 / HW2](https://cs329z.stanford.edu/logistics.html) (Agent Evaluation, 원 강의 L3 구현 요구, 필수)

[이 영역의 기술과 선수지식](../topics/TECHNOLOGY_CATALOG.md#area-t5-2)

<a id="study-area-t5-3"></a>

## Safety, Security & Trust

분포 변화와 설명 가능성, 안전과 보안, 개인정보와 공정성을 검토한다.

<a id="study-content-reliability"></a>

### [신뢰도, 분포 변화와 지속 평가](../topics/README.md#content-reliability)

평가의 변동과 사용 환경의 변화를 구분하고 변경 이후의 품질을 관찰한다.

- 원문 자료 예: [STATS 357 2026 봄: Syllabus / Logistics](https://tijana-zrnic.github.io/stats357/); [STATS 357 2026 봄: Sections 2–4; course reading [2], PDF 2, 3, 11, 12, 13쪽](https://arxiv.org/pdf/2104.00673) (Statistical Reliability, 원 강의 L2 원리 설명, 필수)

<a id="study-content-security"></a>

### [보안 평가, Prompt Injection과 개인정보](../topics/README.md#content-security)

비신뢰 입력과 도구 권한, 개인정보의 흐름을 실패 사례로 검토한다.

- 원문 자료 예: [CS 224N 2026 겨울: heading Winter 2026; Schedule A4 links](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/); [CS 224N 2026 겨울: A4 parts 2–4; fixed-archive association; cover/body mismatch remains, PDF 1, 3, 4, 5, 6쪽](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/assignments_w26/a4.pdf); [CS 224N 2026 겨울: ZIP cs224n-A4-student/README.md and task modules](https://web.stanford.edu/class/cs224n/assignments_w26/a4.zip) (Security Evaluation & Red Teaming, 원 강의 L3 구현 요구, 필수)

[이 영역의 기술과 선수지식](../topics/TECHNOLOGY_CATALOG.md#area-t5-3)

<a id="courses"></a>

## Stanford 강의와 Syllabus

이 분야에 연결된 강의와 읽을 부분입니다. 강의 이름에서 선수지식과 과제, 평가 및 자료 목록을 볼 수 있습니다. 아래 연결은 강의 전체를 필수로 수강해야 한다는 뜻은 아닙니다.

### [CS 224N: Natural Language Processing with Deep Learning](../courses/README.md#offering-stanford-cs224n-2026-winter)

2026 겨울 / [Syllabus와 강의계획](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/)

**함께 읽을 주제**: [모델 평가, LLM Judge와 사람의 판정](../topics/README.md#content-judging), [에이전트 평가와 실패 분석](../topics/README.md#content-agent-evaluation), [보안 평가, Prompt Injection과 개인정보](../topics/README.md#content-security)

**이 분야에서 볼 내용**: [Model Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-model-evaluation), [LLM-as-a-Judge](../topics/TECHNOLOGY_CATALOG.md#tech-llm-judge), [Error Analysis](../topics/TECHNOLOGY_CATALOG.md#tech-error-analysis), [Security Evaluation & Red Teaming](../topics/TECHNOLOGY_CATALOG.md#tech-security-evaluation)

### [CS 336: Language Modeling from Scratch](../courses/README.md#offering-stanford-cs336-2026-spring)

2026 봄 / [Syllabus와 강의계획](https://cs336.stanford.edu/)

**함께 읽을 주제**: [모델 평가, LLM Judge와 사람의 판정](../topics/README.md#content-judging)

**이 분야에서 볼 내용**: [Model Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-model-evaluation)

### [CME 295: Transformers and Large Language Models](../courses/README.md#offering-stanford-cme295-2026-autumn)

2026 가을 / [Syllabus와 강의계획](https://cme295.stanford.edu/syllabus/)

**함께 읽을 주제**: [모델 평가, LLM Judge와 사람의 판정](../topics/README.md#content-judging), [에이전트 평가와 실패 분석](../topics/README.md#content-agent-evaluation)

**이 분야에서 볼 내용**: [Model Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-model-evaluation), [Agent Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-agent-evaluation), [LLM-as-a-Judge](../topics/TECHNOLOGY_CATALOG.md#tech-llm-judge), [Error Analysis](../topics/TECHNOLOGY_CATALOG.md#tech-error-analysis)

### [CME 296: Diffusion and Large Vision Models](../courses/README.md#offering-stanford-cme296-2026-spring)

2026 봄 / [Syllabus와 강의계획](https://cme296.stanford.edu/syllabus/)

**함께 읽을 주제**: [모델 평가, LLM Judge와 사람의 판정](../topics/README.md#content-judging)

**이 분야에서 볼 내용**: [Model Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-model-evaluation), [LLM-as-a-Judge](../topics/TECHNOLOGY_CATALOG.md#tech-llm-judge), [Human Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-human-evaluation)

### [CS 329Z: Engineering AI Agents](../courses/README.md#offering-stanford-cs329z-2026-autumn)

2026 가을 / [Syllabus와 강의계획](https://cs329z.stanford.edu/)

**함께 읽을 주제**: [모델 평가, LLM Judge와 사람의 판정](../topics/README.md#content-judging), [에이전트 평가와 실패 분석](../topics/README.md#content-agent-evaluation), [보안 평가, Prompt Injection과 개인정보](../topics/README.md#content-security)

**이 분야에서 볼 내용**: [Agent Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-agent-evaluation), [LLM-as-a-Judge](../topics/TECHNOLOGY_CATALOG.md#tech-llm-judge), [Error Analysis](../topics/TECHNOLOGY_CATALOG.md#tech-error-analysis), [Prompt Injection Defense](../topics/TECHNOLOGY_CATALOG.md#tech-prompt-injection)

### [CS 329A: Self Improving AI Agents](../courses/README.md#offering-stanford-cs329a-2025-autumn)

2025 가을 / [Syllabus와 강의계획](https://cs329a.stanford.edu/)

**함께 읽을 주제**: [에이전트 평가와 실패 분석](../topics/README.md#content-agent-evaluation)

**이 분야에서 볼 내용**: [Agent Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-agent-evaluation)

### [CS 321M: AI Measurement Science](../courses/README.md#offering-stanford-cs321m-2026-spring)

2026 봄 / [Syllabus와 강의계획](https://aims.stanford.edu/cs321m)

**함께 읽을 주제**: [평가 목적, Benchmark와 측정 타당성](../topics/README.md#content-validity), [평가 결과의 예측 모델](../topics/README.md#content-predictive-measurement), [모델 평가, LLM Judge와 사람의 판정](../topics/README.md#content-judging), [신뢰도, 분포 변화와 지속 평가](../topics/README.md#content-reliability)

**이 분야에서 볼 내용**: [Evaluation Methodology](../topics/TECHNOLOGY_CATALOG.md#tech-evaluation-methodology), [Benchmark Design](../topics/TECHNOLOGY_CATALOG.md#tech-benchmark-design), [Measurement Validity](../topics/TECHNOLOGY_CATALOG.md#tech-measurement-validity), [Statistical Reliability](../topics/TECHNOLOGY_CATALOG.md#tech-statistical-reliability), [Predictive Measurement Models](../topics/TECHNOLOGY_CATALOG.md#tech-predictive-evaluation), [Human Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-human-evaluation)

### [STATS 357: Reliability and Validity in Artificial Intelligence](../courses/README.md#offering-stanford-stats357-2026-spring)

2026 봄 / [Syllabus와 강의계획](https://tijana-zrnic.github.io/stats357/)

**함께 읽을 주제**: [평가 목적, Benchmark와 측정 타당성](../topics/README.md#content-validity), [모델 평가, LLM Judge와 사람의 판정](../topics/README.md#content-judging), [신뢰도, 분포 변화와 지속 평가](../topics/README.md#content-reliability)

**이 분야에서 볼 내용**: [Measurement Validity](../topics/TECHNOLOGY_CATALOG.md#tech-measurement-validity), [Statistical Reliability](../topics/TECHNOLOGY_CATALOG.md#tech-statistical-reliability), [Model Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-model-evaluation), [Distribution Shift & Robustness](../topics/TECHNOLOGY_CATALOG.md#tech-distribution-shift)

### [MS&E 203: Building and Evaluating AI Products](../courses/README.md#offering-stanford-mse203-2026-autumn)

2026 가을 / [Syllabus와 강의계획](https://www.msande203.com/syllabus/)

**함께 읽을 주제**: [평가 목적, Benchmark와 측정 타당성](../topics/README.md#content-validity), [모델 평가, LLM Judge와 사람의 판정](../topics/README.md#content-judging), [신뢰도, 분포 변화와 지속 평가](../topics/README.md#content-reliability)

**이 분야에서 볼 내용**: [Evaluation Methodology](../topics/TECHNOLOGY_CATALOG.md#tech-evaluation-methodology), [Benchmark Design](../topics/TECHNOLOGY_CATALOG.md#tech-benchmark-design), [LLM-as-a-Judge](../topics/TECHNOLOGY_CATALOG.md#tech-llm-judge), [Human Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-human-evaluation), [Continuous Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-continuous-evaluation)

### [CS 193V: Effective Vibecoding](../courses/README.md#offering-stanford-cs193v-2026-autumn)

2026 가을 / [Syllabus와 강의계획](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/syllabus)

**함께 읽을 주제**: [보안 평가, Prompt Injection과 개인정보](../topics/README.md#content-security)

**이 분야에서 볼 내용**: [Privacy Engineering](../topics/TECHNOLOGY_CATALOG.md#tech-privacy)

<details>
<summary>전체 기술 지도, 구현 선수지식과 권장 학습 흐름</summary>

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

</details>

[이 분야의 학습 주제](../topics/README.md#content-area-t5) / [도메인](../domains/README.md) / [모달리티](../modalities/README.md) / [다른 트랙 보기](README.md) / [전체 지도](../../README.md)
