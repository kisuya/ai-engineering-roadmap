# T5 Evaluation & Trust

모델과 에이전트의 성능, 안전성, 보안과 영향을 평가하는 방법을 설계하고 검증한다.

[전체 지도](../../README.md) / [세부 영역과 기술](../topics/TECHNOLOGY_CATALOG.md#area-t5) / [Stanford 강의와 Syllabus](#courses)

주제 제목을 누르면 설명과 실습을 읽을 수 있습니다. 원문 자료의 수준과 필수 여부는 해당 강의를 기준으로 표시합니다.

## 세부 영역

- <a id="study-area-t5-1"></a>[Measurement Science](../topics/TECHNOLOGY_CATALOG.md#area-t5-1): 평가 대상과 기준, 벤치마크와 측정 모델을 설계하고 타당성과 통계적 신뢰도를 검토한다.
- <a id="study-area-t5-2"></a>[Evaluation Engineering](../topics/TECHNOLOGY_CATALOG.md#area-t5-2): 모델과 에이전트의 평가를 구현하고 사람 및 모델 기반 판정, 오류 분석과 지속 평가를 다룬다.
- <a id="study-area-t5-3"></a>[Safety, Security & Trust](../topics/TECHNOLOGY_CATALOG.md#area-t5-3): 분포 변화와 설명 가능성, 안전과 보안, 개인정보와 공정성을 검토한다.

## 학습할 내용

Syllabus의 주제를 학습 항목으로 묶었습니다. 각 Step에서 공부할 개념을 보고 설명과 실습, 강의자료로 이어갈 수 있습니다.

1. [평가 목적과 측정 타당성](#study-t5-validity)
2. [Benchmark와 평가 설계](#study-t5-benchmarks)
3. [예측 기반 평가 모델](#study-t5-predictive)
4. [모델 평가와 LLM-as-a-Judge](#study-t5-judging)
5. [Agent 평가와 실패 분석](#study-t5-agent-eval)
6. [통계적 신뢰도와 분포 변화](#study-t5-reliability)
7. [보안 평가와 개인정보](#study-t5-safety)
8. [해석가능성과 책임 있는 평가](#study-t5-interpretability)

<a id="study-t5-validity"></a>

<a id="study-content-validity"></a>

### Step 1. 평가 목적과 측정 타당성

측정할 능력과 주장을 정하고 평가 결과의 의미를 확인한다.

- <a id="topic-t5-validity-constructs"></a>[측정 대상의 정의와 Operationalization](../topics/TECHNOLOGY_CATALOG.md#tech-measurement-validity)
- <a id="topic-t5-validity-dimensions"></a>[Internal, External과 Construct Validity](../topics/TECHNOLOGY_CATALOG.md#tech-measurement-validity)
- <a id="topic-t5-validity-claims"></a>[평가 결과를 근거로 한 주장의 검토](../topics/TECHNOLOGY_CATALOG.md#tech-evaluation-methodology)
- <a id="topic-t5-validity-incentives"></a>[Leaderboard와 평가의 Incentive](../topics/TECHNOLOGY_CATALOG.md#tech-benchmark-design)

**설명과 실습**: [평가 목적, Benchmark와 측정 타당성](../topics/README.md#content-validity)

**강의에서 볼 부분**

- [CS 321M 2026 봄: Lecture 10: Measurement Validity; Lecture 16: Predictive Validity](https://aims.stanford.edu/cs321m)
- [STATS 357 2026 봄: Lecture 5: Internal, external, and construct validity](https://tijana-zrnic.github.io/stats357/)
- [CS 321M 2026 봄: Lectures 12–13: AI Evaluation Ecosystem and AI Measurement for AI Governance](https://aims.stanford.edu/cs321m)
- [CS 321M 2026 봄: Lecture 15: Mechanism Design for Robust AI Measurement](https://aims.stanford.edu/cs321m)

<a id="study-t5-benchmarks"></a>

### Step 2. Benchmark와 평가 설계

평가 데이터와 과업을 구성하고 오염 및 과적합을 점검한다.

- <a id="topic-t5-benchmarks-splits"></a>[Holdout과 데이터 분할](../topics/TECHNOLOGY_CATALOG.md#tech-benchmark-design)
- <a id="topic-t5-benchmarks-contamination"></a>[Benchmark Contamination과 Selection Bias](../topics/TECHNOLOGY_CATALOG.md#tech-benchmark-design)
- <a id="topic-t5-benchmarks-overoptimization"></a>[Reward Hacking과 지표 과최적화](../topics/TECHNOLOGY_CATALOG.md#tech-evaluation-methodology)
- <a id="topic-t5-benchmarks-tasks"></a>[Task Construction과 Sampling Strategy](../topics/TECHNOLOGY_CATALOG.md#tech-benchmark-design)

**설명과 실습**: [평가 목적, Benchmark와 측정 타당성](../topics/README.md#content-validity)

**강의에서 볼 부분**

- [STATS 357 2026 봄: Lectures 1–2: Benchmarks, Holdout, Cross-validation, Bootstrap](https://tijana-zrnic.github.io/stats357/)
- [STATS 357 2026 봄: Lectures 3–4: Selection bias, reward hacking, benchmark contamination](https://tijana-zrnic.github.io/stats357/)
- [MS&E 203 2026 가을: Week 3: Evals Fundamentals](https://www.msande203.com/syllabus/)
- [CS 321M 2026 봄: Lecture 5: Sample-Efficient Measurement & Active Learning](https://aims.stanford.edu/cs321m)
- [CS 329Z 2026 가을: Nov 4: Evaluation Fundamentals & Benchmark Design](https://cs329z.stanford.edu/)

<a id="study-t5-predictive"></a>

<a id="study-content-predictive-measurement"></a>

### Step 3. 예측 기반 평가 모델

모델과 문항의 응답 자료로 측정 결과를 예측한다.

- <a id="topic-t5-predictive-irt"></a>[Rasch, 2PL/3PL과 Item Response Model](../topics/TECHNOLOGY_CATALOG.md#tech-predictive-evaluation)
- <a id="topic-t5-predictive-pairwise"></a>[Bradley-Terry와 Factor Model](../topics/TECHNOLOGY_CATALOG.md#tech-predictive-evaluation)
- <a id="topic-t5-predictive-inference"></a>[MLE, EM과 Bayesian Inference](../topics/TECHNOLOGY_CATALOG.md#tech-predictive-evaluation)
- <a id="topic-t5-predictive-sparse"></a>[Sparse, Low-rank와 Cold-start 예측](../topics/TECHNOLOGY_CATALOG.md#tech-predictive-evaluation)
- <a id="topic-t5-predictive-efficiency"></a>[Active Learning과 Sample-efficient Measurement](../topics/TECHNOLOGY_CATALOG.md#tech-predictive-evaluation)

**설명과 실습**: [평가 결과의 예측 모델](../topics/README.md#content-predictive-measurement)

**강의에서 볼 부분**

- [CS 321M 2026 봄: Lectures 2–4: Probabilistic Models I–III](https://aims.stanford.edu/cs321m)
- [CS 321M 2026 봄: Lecture 5: Sample-Efficient Measurement & Active Learning](https://aims.stanford.edu/cs321m)

<a id="study-t5-judging"></a>

<a id="study-content-judging"></a>

### Step 4. 모델 평가와 LLM-as-a-Judge

자동 채점과 사람의 판정을 비교하고 오차를 확인한다.

- <a id="topic-t5-judging-graders"></a>[규칙 기반 평가, LLM Judge와 사람의 판정](../topics/TECHNOLOGY_CATALOG.md#tech-llm-judge) / [Human Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-human-evaluation)
- <a id="topic-t5-judging-comparisons"></a>[Pointwise와 Pairwise 평가](../topics/TECHNOLOGY_CATALOG.md#tech-llm-judge)
- <a id="topic-t5-judging-bias"></a>[Judge Prompt의 편향과 한계](../topics/TECHNOLOGY_CATALOG.md#tech-llm-judge)
- <a id="topic-t5-judging-vision"></a>[FID, CLIPScore, PSNR와 멀티모달 Judge](../topics/TECHNOLOGY_CATALOG.md#tech-model-evaluation)
- <a id="topic-t5-judging-ratings"></a>[Human Rating과 Elo](../topics/TECHNOLOGY_CATALOG.md#tech-human-evaluation)

**설명과 실습**: [모델 평가, LLM Judge와 사람의 판정](../topics/README.md#content-judging)

**강의에서 볼 부분**

- [CS 329Z 2026 가을: Nov 11: LLM-as-Judge & Evaluation Infrastructure](https://cs329z.stanford.edu/)
- [MS&E 203 2026 가을: Week 3: Evals Fundamentals](https://www.msande203.com/syllabus/)
- [CME 296 2026 봄: Lecture 7: Evaluation](https://cme296.stanford.edu/syllabus/)
- [CME 295 2026 가을: Lecture 7: LLM evaluation](https://cme295.stanford.edu/syllabus/)

<a id="study-t5-agent-eval"></a>

<a id="study-content-agent-evaluation"></a>

### Step 5. Agent 평가와 실패 분석

응답뿐 아니라 환경 속 실행과 전체 상호작용을 평가한다.

- <a id="topic-t5-agent-eval-tuple"></a>[Request, Environment, Stopping Criteria와 Scorer](../topics/TECHNOLOGY_CATALOG.md#tech-agent-evaluation)
- <a id="topic-t5-agent-eval-variance"></a>[pass@k, pass^k와 비결정적 실행](../topics/TECHNOLOGY_CATALOG.md#tech-agent-evaluation)
- <a id="topic-t5-agent-eval-simulation"></a>[Multi-turn Evaluation과 User Simulation](../topics/TECHNOLOGY_CATALOG.md#tech-agent-evaluation)
- <a id="topic-t5-agent-eval-gap"></a>[Sim-to-real Gap과 실제 사용자 결과 비교](../topics/TECHNOLOGY_CATALOG.md#tech-agent-evaluation)
- <a id="topic-t5-agent-eval-failure"></a>[Agent 실패 유형과 시스템 원인 분석](../topics/TECHNOLOGY_CATALOG.md#tech-error-analysis)

**설명과 실습**: [에이전트 평가와 실패 분석](../topics/README.md#content-agent-evaluation)

**강의에서 볼 부분**

- [CS 329Z 2026 가을: Nov 4: Evaluation Fundamentals & Benchmark Design](https://cs329z.stanford.edu/)
- [CS 329Z 2026 가을: Nov 11: LLM-as-Judge & Evaluation Infrastructure](https://cs329z.stanford.edu/)
- [MS&E 203 2026 가을: Week 5: Multi-Turn Evaluation and Simulation](https://www.msande203.com/syllabus/)
- [MS&E 203 2026 가을: Week 7: When AI Products Fail](https://www.msande203.com/syllabus/)

<a id="study-t5-reliability"></a>

<a id="study-content-reliability"></a>

### Step 6. 통계적 신뢰도와 분포 변화

측정 오차와 일반화, 확률 예측의 신뢰성을 확인한다.

- <a id="topic-t5-reliability-resampling"></a>[Cross-validation과 Bootstrap](../topics/TECHNOLOGY_CATALOG.md#tech-statistical-reliability)
- <a id="topic-t5-reliability-noise"></a>[Measurement Noise와 Generalizability Theory](../topics/TECHNOLOGY_CATALOG.md#tech-statistical-reliability)
- <a id="topic-t5-reliability-shift"></a>[Distribution Shift와 Conformal Prediction](../topics/TECHNOLOGY_CATALOG.md#tech-distribution-shift)
- <a id="topic-t5-reliability-calibration"></a>[Calibration, Multicalibration과 Multiaccuracy](../topics/TECHNOLOGY_CATALOG.md#tech-statistical-reliability)
- <a id="topic-t5-reliability-ppi"></a>[Prediction-powered Inference](../topics/TECHNOLOGY_CATALOG.md#tech-statistical-reliability)

**설명과 실습**: [신뢰도, 분포 변화와 지속 평가](../topics/README.md#content-reliability)

**강의에서 볼 부분**

- [STATS 357 2026 봄: Lectures 1–2: Benchmarks, Holdout, Cross-validation, Bootstrap](https://tijana-zrnic.github.io/stats357/)
- [CS 321M 2026 봄: Lectures 7–9 and 11: Measurement Noise and Generalizability Theory](https://aims.stanford.edu/cs321m)
- [STATS 357 2026 봄: Lectures 7–9: Distribution shift and conformal prediction](https://tijana-zrnic.github.io/stats357/)
- [STATS 357 2026 봄: Lectures 10–11: Calibration, Multicalibration, Multiaccuracy](https://tijana-zrnic.github.io/stats357/)
- [STATS 357 2026 봄: Lectures 13–14: Prediction-powered inference and AI-assisted annotation](https://tijana-zrnic.github.io/stats357/)

<a id="study-t5-safety"></a>

<a id="study-content-security"></a>

### Step 7. 보안 평가와 개인정보

위험한 입력과 도구 사용을 시험하고 방어의 한계를 평가한다.

- <a id="topic-t5-safety-injection"></a>[Prompt Injection과 Agent의 공격 표면](../topics/TECHNOLOGY_CATALOG.md#tech-prompt-injection)
- <a id="topic-t5-safety-privacy"></a>[도구 접근과 개인정보 유출 위험](../topics/TECHNOLOGY_CATALOG.md#tech-privacy) (예정 강의 주제)
- <a id="topic-t5-safety-redteam"></a>[Red Teaming과 Agentic Safety](../topics/TECHNOLOGY_CATALOG.md#tech-security-evaluation)
- <a id="topic-t5-safety-guardrails"></a>[Sandbox, Permission Model과 Output Guardrail](../topics/TECHNOLOGY_CATALOG.md#tech-security-evaluation) (예정 강의 주제)

**설명과 실습**: [보안 평가, Prompt Injection과 개인정보](../topics/README.md#content-security)

**강의에서 볼 부분**

- [CS 146S 2026 가을: Syllabus tab / Week 7: Security](https://themodernsoftware.dev/)
- [CS 329Z 2026 가을: Nov 18: Agent Safety & Guardrails](https://cs329z.stanford.edu/) (예정)
- [CS 321M 2026 봄: Lecture 14: AI Red-teaming](https://aims.stanford.edu/cs321m)
- [MS&E 203 2026 가을: Week 8: Responsible AI](https://www.msande203.com/syllabus/)

<a id="study-t5-interpretability"></a>

### Step 8. 해석가능성과 책임 있는 평가

모델 행동의 해석과 사회적 영향을 평가의 맥락에 연결한다.

- <a id="topic-t5-interpretability-interpret"></a>[Interpretability와 Human-centered AI](../topics/TECHNOLOGY_CATALOG.md#tech-interpretability)
- <a id="topic-t5-interpretability-impacts"></a>[NLP의 사회적 영향과 위험](../topics/TECHNOLOGY_CATALOG.md#tech-fairness)
- <a id="topic-t5-interpretability-governance"></a>[AI Measurement와 Governance](../topics/TECHNOLOGY_CATALOG.md#tech-fairness)
- <a id="topic-t5-interpretability-boundaries"></a>[Responsible AI와 사용 경계](../topics/TECHNOLOGY_CATALOG.md#tech-safety)

**강의에서 볼 부분**

- [CS 224N 2026 겨울: Feb 24: Interpretability](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/)
- [CS 224N 2026 겨울: Feb 26: Social and Broader Impacts of NLP (Risks)](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/)
- [CS 321M 2026 봄: Lectures 12–13: AI Evaluation Ecosystem and AI Measurement for AI Governance](https://aims.stanford.edu/cs321m)
- [MS&E 203 2026 가을: Week 8: Responsible AI](https://www.msande203.com/syllabus/)

Step 번호는 권장 정리 순서입니다. 직접 구현에 필요한 선수지식은 각 기술의 설명에서 따로 확인할 수 있습니다.

<a id="quality-assurance"></a>

## 평가와 품질보증

평가 체계를 설계하고 테스트와 회귀 검사, 안전성과 보안 검증으로 구현 결과를 확인합니다. 각 분야의 프로젝트에는 해당 분야의 평가 기준을 적용합니다.

<a id="engineering-q1"></a>

### 품질과 회귀 검사

- [Model Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-model-evaluation): 고정한 입력과 작업에서 모델 성능을 평가한다.
- [Continuous Evaluation](../topics/TECHNOLOGY_CATALOG.md#tech-continuous-evaluation): 변경하거나 운영하는 동안 평가를 지속하고 회귀를 탐지한다.

**설명과 실습**: [모델 평가, LLM Judge와 사람의 판정](../topics/README.md#content-judging), [신뢰도, 분포 변화와 지속 평가](../topics/README.md#content-reliability)

**함께 볼 내용**: [F2 Modern Software Engineering](../foundations/F2-software-engineering.md#engineering-q1)

<a id="engineering-q2"></a>

### 보안과 권한

- [Prompt Injection Defense](../topics/TECHNOLOGY_CATALOG.md#tech-prompt-injection): 비신뢰 입력이 지시와 권한 경계를 넘는 것을 방어한다.
- [Security Evaluation & Red Teaming](../topics/TECHNOLOGY_CATALOG.md#tech-security-evaluation): 공격 관점에서 시스템의 보안 실패를 찾는다.

**설명과 실습**: [보안 평가, Prompt Injection과 개인정보](../topics/README.md#content-security)

**함께 볼 내용**: [F2 Modern Software Engineering](../foundations/F2-software-engineering.md#engineering-q2)

<a id="engineering-q4"></a>

### 데이터의 출처와 관리

- [Privacy Engineering](../topics/TECHNOLOGY_CATALOG.md#tech-privacy): 개인정보의 수집, 사용, 보존, 누출을 통제한다.

**설명과 실습**: [보안 평가, Prompt Injection과 개인정보](../topics/README.md#content-security)

**함께 볼 내용**: [T1 Data & Knowledge](T1-data-knowledge.md#engineering-q4), [T4 Applications & Agents](T4-applications-agents.md#engineering-q4)

<a id="project-assessment"></a>

## 프로젝트 평가 기준

각 분야에서 확인할 학습 목표와 결과물입니다. 실제 서비스의 운영 조건은 적용 환경과 책임 범위에 맞춰 별도로 확인합니다.

| 확인할 항목 | 학습 수준 | 확인할 결과물 |
| --- | --- | --- |
| <a id="assessment-q1"></a>[품질과 회귀 검사](#engineering-q1) | L3 | 측정 타당성, rater 신뢰도 |
| <a id="assessment-q2"></a>[보안과 권한](#engineering-q2) | L3 | 공격 실험 격리, 권한 |
| <a id="assessment-q3"></a>[관측과 복구](T3-systems-inference.md#engineering-q3) | L3 | 평가 버전, 재현 기록 |
| <a id="assessment-q4"></a>[데이터의 출처와 관리](#engineering-q4) | L3 | 평가 집합 권리, 노출, 보존 |
| <a id="assessment-q5"></a>[비용과 자원](T3-systems-inference.md#engineering-q5) | L3 | 측정당 비용, 표본 예산 |
| <a id="assessment-q6"></a>[사람의 승인과 책임](T4-applications-agents.md#engineering-q6) | L3 | rater 교육, 이견, 판정 책임 |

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

큰 상자는 세부 영역, 작은 상자는 소속 기술이다. 위치와 묶음은 분류를 보여주며 학습 순서를 뜻하지 않는다. 지도를 열어 기술 이름을 누르면 정의와 참고 자료를 읽을 수 있다.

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

[F1의 수학과 모델 원리](../foundations/F1-ai-computational.md), [F2의 소프트웨어 개발과 검증](../foundations/F2-software-engineering.md) 중 실습에 필요한 부분을 보충한다. 직접 구현에 필요한 선수지식은 각 기술의 설명에서, 모듈의 준비 사항은 역할별 과정에서 확인한다.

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

## 관련 학습 과정

| 과정 | 이 트랙과의 연결 |
| --- | --- |
| [Agent Engineer](../pathways/agent-engineer.md)<br>[여섯 모듈의 상세 안내](../pathways/agent-engineer.md) | 다른 트랙과 함께 사용하는 분야 |
| [Model Engineer](../pathways/model-engineer.md) | 다른 트랙과 함께 사용하는 분야 |
| [AI Platform Engineer](../pathways/platform-engineer.md) | 다른 트랙과 함께 사용하는 분야 |
| [Applied AI / AX](../pathways/applied-ai-ax.md) | 다른 트랙과 함께 사용하는 분야 |

</details>

[이 분야의 학습 주제](../topics/README.md#content-area-t5) / [도메인](../../README.md#domains) / [모달리티](../../README.md#modalities) / [다른 트랙 보기](../../README.md#tracks) / [전체 지도](../../README.md)
