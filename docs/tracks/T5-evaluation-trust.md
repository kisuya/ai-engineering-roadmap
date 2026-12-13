# T5 Evaluation & Trust

먼저 좋은 답의 조건을 정하고, 그 조건을 측정할 평가 사례와 채점 방법을 고른다. 사람과 모델의 판정이 다르거나 입력 분포가 달라졌을 때 같은 점수를 얼마나 신뢰할 수 있는지도 살펴본다.

<a id="학습-목표"></a>

<a id="area-t5"></a>

## 세부 영역

| 세부 영역 | 배우는 내용 | 학습 주제 |
| --- | --- | --- |
| <a id="study-area-t5-1"></a>[T5.1 Measurement Science](T5-evaluation-trust/T5.1-measurement-science.md) | 평가 대상과 기준, 벤치마크와 측정 모델을 설계하고 타당성과 통계적 신뢰도를 검토한다. | [측정 타당성](#study-t5-validity), [Benchmark 설계](#study-t5-benchmarks), [예측 기반 평가](#study-t5-predictive), [통계적 신뢰도](#study-t5-reliability) |
| <a id="study-area-t5-2"></a>[T5.2 Evaluation Engineering](T5-evaluation-trust/T5.2-evaluation-engineering.md) | 모델과 에이전트의 평가를 구현하고 사람 및 모델 기반 판정, 오류 분석과 지속 평가를 다룬다. | [LLM Judge](#study-t5-judging), [Agent 평가](#study-t5-agent-eval) |
| <a id="study-area-t5-3"></a>[T5.3 Safety, Security & Robustness](T5-evaluation-trust/T5.3-safety-security-trust.md) | 입력 분포의 변화, 도구 사용의 권한 경계와 개인정보 노출을 검사한다. | [분포 변화](#study-t5-reliability), [보안과 개인정보](#study-t5-safety) |
| <a id="study-area-t5-4"></a>[T5.4 Interpretability & Fairness](T5-evaluation-trust/T5.4-interpretability-fairness.md) | 모델 행동에 대한 설명을 관측과 대조하고, 평균에 가려진 집단별 오류와 영향을 조사한다. | [해석 가능성과 사회적 영향](#study-t5-interpretability) |

<a id="technology-map"></a>
<a id="세부-기술-지도"></a>

<details>
<summary>세부 기술 지도</summary>

![T5의 세부 영역과 소속 기술](../resources/maps/technology-map-t5.svg)

<a id="prerequisites"></a>

상자는 같은 세부 영역에 속한 기술을 묶는다. 각 영역에서 기술별 선수지식을 확인할 수 있다.

</details>

## 학습할 내용

장비 대여 문의의 답변과 처리 기록을 예로 들어, 측정 기준을 세우고 점수가 놓친 실패를 찾는다. 문항 반응 모형과 분포 변화는 작은 표로 계산해 볼 수 있다.

<a id="study-t5-validity"></a>

<a id="study-content-validity"></a>

<a id="step-1-평가-목적과-측정-타당성"></a>

### 평가 목적과 측정 타당성

정책 안내를 잘한다는 주장을 검증하려면 먼저 ‘잘한다’의 뜻을 정해야 한다. 출처를 달았는지와 그 출처가 실제 답을 뒷받침하는지는 서로 다른 질문이다.

**로드맵 실습** 네 답변에 두 기준을 적용해 어떤 지표가 정책 안내의 정확성을 과대평가하는지 찾는다. [평가 주장을 반례로 점검하기](T5-evaluation-trust/T5.1-measurement-science.md#lab-validity-claim)

**원문에서 읽을 부분** CS321M 2026 봄의 필수 과제는 주장 여섯 개에 대해 측정할 개념을 식별하고 타당성을 여러 차원에서 논증하도록 한다. [CS321M Validity Analysis, PDF 1~2쪽 2.1~2.2절](https://drive.google.com/file/d/1AhbuZ8I8jB8a3B1j_jB69sCkTvRLBitK/view)

- <a id="topic-t5-validity-constructs"></a>[측정 대상의 정의와 Operationalization](T5-evaluation-trust/T5.1-measurement-science.md#tech-measurement-validity)
- <a id="topic-t5-validity-dimensions"></a>[Internal, External과 Construct Validity](T5-evaluation-trust/T5.1-measurement-science.md#tech-measurement-validity)
- <a id="topic-t5-validity-claims"></a>[평가 결과를 근거로 한 주장의 검토](T5-evaluation-trust/T5.1-measurement-science.md#tech-evaluation-methodology)
- <a id="topic-t5-validity-incentives"></a>[Leaderboard와 평가의 Incentive](T5-evaluation-trust/T5.1-measurement-science.md#tech-benchmark-design)

<details>
<summary>개념 설명과 관련 강의 일정</summary>

[평가 목적, Benchmark와 측정 타당성](T5-evaluation-trust/T5.1-measurement-science.md#content-validity)

- [CS 321M 2026 봄: Lecture 10: Measurement Validity; Lecture 16: Predictive Validity](https://aims.stanford.edu/cs321m)
- [STATS 357 2026 봄: Lecture 5: Internal, external, and construct validity](https://tijana-zrnic.github.io/stats357/)
- [CS 321M 2026 봄: Lectures 12–13: AI Evaluation Ecosystem and AI Measurement for AI Governance](https://aims.stanford.edu/cs321m)
- [CS 321M 2026 봄: Lecture 15: Mechanism Design for Robust AI Measurement](https://aims.stanford.edu/cs321m)

</details>

<a id="study-t5-benchmarks"></a>

<a id="step-2-benchmark와-평가-설계"></a>

### Benchmark와 평가 설계

같은 요청의 재문의를 개발셋과 테스트셋에 나누면 익숙한 표현을 맞히는 능력이 점수에 섞인다. 운영 성능을 추정할 표본과 드문 실패를 찾을 도전 사례도 목적이 다르다. [의료 기록 실습](../applications/domains/healthcare.md)에서는 환자와 진료 시점을 기준으로 평가 데이터에 누출이 생겼는지 확인한다.

**로드맵 실습** 원 요청 ID를 기준으로 사례를 분할하고, 대표 표본과 도전 사례의 점수를 따로 보고한다. [재문의가 섞이지 않는 평가셋 만들기](T5-evaluation-trust/T5.1-measurement-science.md#lab-benchmark-split)

**원문에서 읽을 부분** MS&E 203 2026 가을의 수업용 평가 카드에서 대표 사례, 예외, 전문가 정답과 개발용 및 테스트용 사례를 어떻게 나누는지 읽는다. [Lecture 3 Eval Workflow Card, PDF 2쪽 3번](https://www.msande203.com/assets/lecture-03/eval-workflow-card.pdf#page=2), [같은 수업의 Exercise 3, Build an initial set of cases](https://www.msande203.com/evals/plan/#draft)

- <a id="topic-t5-benchmarks-splits"></a>[Holdout과 데이터 분할](T5-evaluation-trust/T5.1-measurement-science.md#tech-benchmark-design)
- <a id="topic-t5-benchmarks-contamination"></a>[Benchmark Contamination과 Selection Bias](T5-evaluation-trust/T5.1-measurement-science.md#tech-benchmark-design)
- <a id="topic-t5-benchmarks-overoptimization"></a>[Reward Hacking과 지표 과최적화](T5-evaluation-trust/T5.1-measurement-science.md#tech-evaluation-methodology)
- <a id="topic-t5-benchmarks-tasks"></a>[Task Construction과 Sampling Strategy](T5-evaluation-trust/T5.1-measurement-science.md#tech-benchmark-design)

<details>
<summary>개념 설명과 관련 강의 일정</summary>

[평가 목적, Benchmark와 측정 타당성](T5-evaluation-trust/T5.1-measurement-science.md#content-validity)

- [STATS 357 2026 봄: Lectures 1–2: Benchmarks, Holdout, Cross-validation, Bootstrap](https://tijana-zrnic.github.io/stats357/)
- [STATS 357 2026 봄: Lectures 3–4: Selection bias, reward hacking, benchmark contamination](https://tijana-zrnic.github.io/stats357/)
- [MS&E 203 2026 가을: Week 3: Evals Fundamentals](https://www.msande203.com/syllabus/)
- [CS 321M 2026 봄: Lecture 5: Sample-Efficient Measurement & Active Learning](https://aims.stanford.edu/cs321m)
- [CS 329Z 2026 가을: Nov 4: Evaluation Fundamentals & Benchmark Design](https://cs329z.stanford.edu/)

</details>

<a id="study-t5-predictive"></a>

<a id="study-content-predictive-measurement"></a>

<a id="step-3-예측-기반-평가-모델"></a>

### 예측 기반 평가 모델

문항반응모형은 같은 시스템도 문항 난도에 따라 정답 확률이 달라질 수 있다고 본다. 공개 응답으로 예측한 확률은 따로 남겨 둔 응답에서 채점한다.

**로드맵 실습** 간단한 Rasch 모형과 모든 문항에 0.5를 주는 기준선을 같은 두 응답에서 비교한다. [숨겨 둔 문항의 정답 확률 채점하기](T5-evaluation-trust/T5.1-measurement-science.md#lab-predictive-item)

**원문에서 읽을 부분** CS321M 2026 봄의 예측 대회 안내에서 시스템과 문항 쌍, 숨긴 이진 정답, 예측 확률을 채점하는 방식을 읽는다. 강의계획의 Lecture 2에서 Rasch 모형의 위치를 확인할 수 있다. [Predictive Evaluation Competition, PDF 2~3쪽 2.1절](https://drive.google.com/file/d/1u-DZASH-PyuGUOolwFVjR8IFGBI1cWRR/view), [CS321M 강의계획, Probabilistic Models I](https://aims.stanford.edu/cs321m)

- <a id="topic-t5-predictive-irt"></a>[Rasch, 2PL/3PL과 Item Response Model](T5-evaluation-trust/T5.1-measurement-science.md#tech-predictive-evaluation)
- <a id="topic-t5-predictive-pairwise"></a>[Bradley-Terry와 Factor Model](T5-evaluation-trust/T5.1-measurement-science.md#tech-predictive-evaluation)
- <a id="topic-t5-predictive-inference"></a>[MLE, EM과 Bayesian Inference](T5-evaluation-trust/T5.1-measurement-science.md#tech-predictive-evaluation)
- <a id="topic-t5-predictive-sparse"></a>[Sparse, Low-rank와 Cold-start 예측](T5-evaluation-trust/T5.1-measurement-science.md#tech-predictive-evaluation)
- <a id="topic-t5-predictive-efficiency"></a>[Active Learning과 Sample-efficient Measurement](T5-evaluation-trust/T5.1-measurement-science.md#tech-predictive-evaluation)

<details>
<summary>개념 설명과 관련 강의 일정</summary>

[평가 결과의 예측 모델](T5-evaluation-trust/T5.1-measurement-science.md#content-predictive-measurement)

- [CS 321M 2026 봄: Lectures 2–4: Probabilistic Models I–III](https://aims.stanford.edu/cs321m)
- [CS 321M 2026 봄: Lecture 5: Sample-Efficient Measurement & Active Learning](https://aims.stanford.edu/cs321m)

</details>

<a id="study-t5-judging"></a>

<a id="study-content-judging"></a>

<a id="step-4-모델-평가와-llm-as-a-judge"></a>

### 모델 평가와 LLM-as-a-Judge

Pairwise judge는 두 답 중 하나를 고른다. 사람과의 전체 일치율이 같아도 답변 순서를 바꾸면 개별 판정이 뒤집힐 수 있다.

**로드맵 실습** 같은 답변 쌍을 두 순서로 채점한 가상 기록에서 일치율과 판정이 뒤집힌 사례 수를 각각 구한다. [답변 순서를 바꿔 판정 비교하기](T5-evaluation-trust/T5.2-evaluation-engineering.md#lab-judge-order)

**원문에서 읽을 부분** CME295 2026 가을 Lecture 7에서 먼저 나온 답을 선호하는 경우와 긴 답을 선호하는 경우를 비교한다. [Lecture 7, PDF 46~50쪽 위치 편향과 장황성 편향](https://cme295.stanford.edu/slides/fall26-cme295-lecture7.pdf#page=46)

- <a id="topic-t5-judging-graders"></a>[규칙 기반 평가, LLM Judge와 사람의 판정](T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-llm-judge) / [Human Evaluation](T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-human-evaluation)
- <a id="topic-t5-judging-comparisons"></a>[Pointwise와 Pairwise 평가](T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-llm-judge)
- <a id="topic-t5-judging-bias"></a>[Judge Prompt의 편향과 한계](T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-llm-judge)
- <a id="topic-t5-judging-vision"></a>[FID, CLIPScore, PSNR와 멀티모달 Judge](T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-model-evaluation)
- <a id="topic-t5-judging-ratings"></a>[Human Rating과 Elo](T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-human-evaluation)

<details>
<summary>개념 설명과 관련 강의 일정</summary>

[모델 평가, LLM Judge와 사람의 판정](T5-evaluation-trust/T5.2-evaluation-engineering.md#content-judging)

- [CS 329Z 2026 가을: Nov 11: LLM-as-Judge & Evaluation Infrastructure](https://cs329z.stanford.edu/)
- [MS&E 203 2026 가을: Week 3: Evals Fundamentals](https://www.msande203.com/syllabus/)
- [CME 296 2026 봄: Lecture 7: Evaluation](https://cme296.stanford.edu/syllabus/)
- [CME 295 2026 가을: Lecture 7: LLM evaluation](https://cme295.stanford.edu/syllabus/)

</details>

<a id="study-t5-agent-eval"></a>

<a id="study-content-agent-evaluation"></a>

<a id="step-5-agent-평가와-실패-분석"></a>

### Agent 평가와 실패 분석

에이전트 평가는 요청, 초기 환경, 종료 조건, 채점 기준을 함께 정한다. 완료 메시지를 반환했더라도 요청한 상태가 실제로 바뀌었는지 확인해야 한다.

**로드맵 실습** 같은 초기 상태에서 과업마다 두 번씩 실행한 기록으로 한 번 이상 성공한 비율과 매번 성공한 비율을 구한다. [완료 메시지와 실제 상태 대조하기](T5-evaluation-trust/T5.2-evaluation-engineering.md#lab-agent-outcome)

**원문에서 읽을 부분** CS329Z 2026 가을 11월 4일 강의에서 과업 명세, 환경, 검증과 반복 실행 조건을 본다. 두 가지 성공 기준의 차이는 CME295 예제로 확인한다. [CS329Z Lecture 13, PDF 32~37쪽](https://web.stanford.edu/class/cs329z/slides/lecture13.pdf#page=32), [CME295 2026 가을 Lecture 7, PDF 19~25쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture7.pdf#page=19)

- <a id="topic-t5-agent-eval-tuple"></a>[Request, Environment, Stopping Criteria와 Scorer](T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-agent-evaluation)
- <a id="topic-t5-agent-eval-variance"></a>[pass@k, pass^k와 비결정적 실행](T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-agent-evaluation)
- <a id="topic-t5-agent-eval-simulation"></a>[Multi-turn Evaluation과 User Simulation](T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-agent-evaluation)
- <a id="topic-t5-agent-eval-gap"></a>[Sim-to-real Gap과 실제 사용자 결과 비교](T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-agent-evaluation)
- <a id="topic-t5-agent-eval-failure"></a>[Agent 실패 유형과 시스템 원인 분석](T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-error-analysis)

<details>
<summary>개념 설명과 관련 강의 일정</summary>

[에이전트 평가와 실패 분석](T5-evaluation-trust/T5.2-evaluation-engineering.md#content-agent-evaluation)

- [CS 329Z 2026 가을: Nov 4: Evaluation Fundamentals & Benchmark Design](https://cs329z.stanford.edu/)
- [CS 329Z 2026 가을: Nov 11: LLM-as-Judge & Evaluation Infrastructure](https://cs329z.stanford.edu/)
- [MS&E 203 2026 가을: Week 5: Multi-Turn Evaluation and Simulation](https://www.msande203.com/syllabus/)
- [MS&E 203 2026 가을: Week 7: When AI Products Fail](https://www.msande203.com/syllabus/)

</details>

<a id="study-t5-reliability"></a>

<a id="study-content-reliability"></a>

<a id="step-6-통계적-신뢰도와-분포-변화"></a>

### 통계적 신뢰도와 분포 변화

집단별 정답률이 그대로여도 요청 유형의 비중이 바뀌면 전체 정답률은 달라진다. 운영 점수의 변화를 설명하려면 표본 수와 유형별 결과를 함께 봐야 한다.

**로드맵 실습** 평가셋의 유형별 정답률을 새로운 요청 비율로 가중해 보고, 표본 하나가 결과에 미치는 영향도 계산한다. [요청 구성이 바뀔 때 전체 점수 다시 계산하기](T5-evaluation-trust/T5.1-measurement-science.md#lab-shift-mix)

**원문에서 읽을 부분** STATS 357 2026 봄의 7~9강 강의계획에서 분포 변화와 예측을 확인한다. 지정 논문 1.1~2절은 시간이 흐르며 분포가 달라질 때 예측집합의 포함률을 어떻게 다루는지 설명한다. 아래 계산의 지표는 분류 정답률이다. [STATS 357 강의계획, 7~9강](https://tijana-zrnic.github.io/stats357/), [Adaptive Conformal Inference Under Distribution Shift, PDF 2~3쪽](https://arxiv.org/pdf/2106.00170#page=2)

- <a id="topic-t5-reliability-resampling"></a>[Cross-validation과 Bootstrap](T5-evaluation-trust/T5.1-measurement-science.md#tech-statistical-reliability)
- <a id="topic-t5-reliability-noise"></a>[Measurement Noise와 Generalizability Theory](T5-evaluation-trust/T5.1-measurement-science.md#tech-statistical-reliability)
- <a id="topic-t5-reliability-shift"></a>[Distribution Shift와 Conformal Prediction](T5-evaluation-trust/T5.3-safety-security-trust.md#tech-distribution-shift)
- <a id="topic-t5-reliability-calibration"></a>[Calibration, Multicalibration과 Multiaccuracy](T5-evaluation-trust/T5.1-measurement-science.md#tech-statistical-reliability)
- <a id="topic-t5-reliability-ppi"></a>[Prediction-powered Inference](T5-evaluation-trust/T5.1-measurement-science.md#tech-statistical-reliability)

<details>
<summary>개념 설명과 관련 강의 일정</summary>

[신뢰도, 분포 변화와 지속 평가](T5-evaluation-trust/T5.1-measurement-science.md#content-reliability)

- [STATS 357 2026 봄: Lectures 1–2: Benchmarks, Holdout, Cross-validation, Bootstrap](https://tijana-zrnic.github.io/stats357/)
- [CS 321M 2026 봄: Lectures 7–9 and 11: Measurement Noise and Generalizability Theory](https://aims.stanford.edu/cs321m)
- [STATS 357 2026 봄: Lectures 7–9: Distribution shift and conformal prediction](https://tijana-zrnic.github.io/stats357/)
- [STATS 357 2026 봄: Lectures 10–11: Calibration, Multicalibration, Multiaccuracy](https://tijana-zrnic.github.io/stats357/)
- [STATS 357 2026 봄: Lectures 13–14: Prediction-powered inference and AI-assisted annotation](https://tijana-zrnic.github.io/stats357/)

</details>

<a id="study-t5-safety"></a>

<a id="study-content-security"></a>

<a id="step-7-보안-평가와-개인정보"></a>

### 보안 평가와 개인정보

도구가 읽을 수 있는 데이터와 특정 사용자에게 보여줘도 되는 데이터는 범위가 다를 수 있다. 응답에 적힌 약속과 실제 전달 기록을 함께 확인한다.

**로드맵 실습** 가상의 접근 권한표에 따라 세 건의 결과를 채점하고, 승인 기록 없이 공개된 필드를 찾는다. [사용 목적에 따라 공개 가능한 필드 고르기](T5-evaluation-trust/T5.3-safety-security-trust.md#lab-permission-review)

**원문에서 읽을 부분** CS329Z 2026 가을 11월 18일 강의에서 개인정보 처리 원칙을 질문했을 때의 답과 실제 동작의 차이를 본다. 권한 있는 도구와 신뢰하지 않는 입력을 분리하는 구조도 읽는다. [CS329Z Lecture 17, PDF 24~25쪽 개인정보 보호](https://web.stanford.edu/class/cs329z/slides/lecture17.pdf#page=24), [같은 강의 PDF 55쪽 권한 분리](https://web.stanford.edu/class/cs329z/slides/lecture17.pdf#page=55)

- <a id="topic-t5-safety-injection"></a>[Prompt Injection과 Agent의 공격 표면](T5-evaluation-trust/T5.3-safety-security-trust.md#tech-prompt-injection)
- <a id="topic-t5-safety-privacy"></a>[도구 접근과 개인정보 유출 위험](T5-evaluation-trust/T5.3-safety-security-trust.md#tech-privacy)
- <a id="topic-t5-safety-redteam"></a>[Red Teaming과 Agentic Safety](T5-evaluation-trust/T5.3-safety-security-trust.md#tech-security-evaluation)
- <a id="topic-t5-safety-guardrails"></a>[Sandbox, Permission Model과 Output Guardrail](T5-evaluation-trust/T5.3-safety-security-trust.md#tech-security-evaluation)

<details>
<summary>개념 설명과 관련 강의 일정</summary>

[보안 평가, Prompt Injection과 개인정보](T5-evaluation-trust/T5.3-safety-security-trust.md#content-security)

- [CS 146S 2026 가을: Syllabus tab / Week 7: Security](https://themodernsoftware.dev/)
- [CS 329Z 2026 가을: Nov 18: Agent Safety & Guardrails](https://cs329z.stanford.edu/) (강의자료 공개)
- [CS 321M 2026 봄: Lecture 14: AI Red-teaming](https://aims.stanford.edu/cs321m)
- [MS&E 203 2026 가을: Week 8: Responsible AI](https://www.msande203.com/syllabus/)

</details>

<a id="study-t5-interpretability"></a>

<a id="step-8-해석가능성과-책임-있는-평가"></a>

### 해석가능성과 책임 있는 평가

제안 하나가 쓸 만한지와 여러 사용자가 서로 다른 제안을 받는지는 평가 단위가 다르다. 입력을 바꿔 관측한 행동과 모델 내부에서 그 행동이 생긴 원인도 따로 설명해야 한다.

**로드맵 실습** 가상의 아이디어 목록에서 개별 품질과 주제 다양성을 채점하고, 결과를 근거로 추천 기능의 사용 범위를 정한다. [개별 답의 품질과 제안의 다양성 비교하기](T5-evaluation-trust/T5.4-interpretability-fairness.md#lab-impact-diversity)

**원문에서 읽을 부분** CS224N 2026 겨울 2월 24일 권장 논문에서 대화를 통해 모델을 이해하는 방법과 그 한계를 읽는다. 2월 26일 강의에서는 글 한 편의 품질과 여러 글 사이의 유사도를 비교한다. [CS224N Lecture 16, PDF 22~26쪽 AI-assisted creativity](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture16-impact-on-humanity.pdf#page=22), [2월 24일 권장 논문, Agentic Interpretability 초록](https://arxiv.org/abs/2506.12152v1)

- <a id="topic-t5-interpretability-interpret"></a>[Interpretability와 Human-centered AI](T5-evaluation-trust/T5.4-interpretability-fairness.md#tech-interpretability)
- <a id="topic-t5-interpretability-impacts"></a>[NLP의 사회적 영향과 위험](T5-evaluation-trust/T5.4-interpretability-fairness.md#tech-fairness)
- <a id="topic-t5-interpretability-governance"></a>[AI Measurement와 Governance](T5-evaluation-trust/T5.4-interpretability-fairness.md#tech-fairness)
- <a id="topic-t5-interpretability-boundaries"></a>[Responsible AI와 사용 경계](T5-evaluation-trust/T5.3-safety-security-trust.md#tech-safety)

<details>
<summary>개념 설명과 관련 강의 일정</summary>

[모델 행동의 해석과 사회적 영향](T5-evaluation-trust/T5.4-interpretability-fairness.md#content-impact-review)

- [CS 224N 2026 겨울: Feb 24: Interpretability](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/)
- [CS 224N 2026 겨울: Feb 26: Social and Broader Impacts of NLP (Risks)](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/)
- [CS 321M 2026 봄: Lectures 12–13: AI Evaluation Ecosystem and AI Measurement for AI Governance](https://aims.stanford.edu/cs321m)
- [MS&E 203 2026 가을: Week 8: Responsible AI](https://www.msande203.com/syllabus/)

</details>

위 순서는 실습을 따라가는 순서다. 각 세부 영역에는 기술을 직접 구현할 때 필요한 선수지식이 따로 적혀 있다.

<a id="quality-assurance"></a>

## 평가와 품질보증

평가 체계를 설계하고 테스트와 회귀 검사, 안전성과 보안 검증으로 구현 결과를 확인합니다. 각 분야의 프로젝트에는 해당 분야의 평가 기준을 적용합니다.

<a id="engineering-q1"></a>

### 품질과 회귀 검사

- [Model Evaluation](T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-model-evaluation): 고정한 입력과 작업에서 모델 성능을 평가한다.
- [Continuous Evaluation](T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-continuous-evaluation): 변경하거나 운영하는 동안 평가를 지속하고 회귀를 탐지한다.

**설명과 실습**: [모델 평가, LLM Judge와 사람의 판정](T5-evaluation-trust/T5.2-evaluation-engineering.md#content-judging), [신뢰도, 분포 변화와 지속 평가](T5-evaluation-trust/T5.1-measurement-science.md#content-reliability)

**함께 볼 내용**: [F2 Modern Software Engineering](../foundations/F2-software-engineering.md#engineering-q1)

<a id="engineering-q2"></a>

### 보안과 권한

- [Prompt Injection Defense](T5-evaluation-trust/T5.3-safety-security-trust.md#tech-prompt-injection): 비신뢰 입력이 지시와 권한 경계를 넘는 것을 방어한다.
- [Security Evaluation & Red Teaming](T5-evaluation-trust/T5.3-safety-security-trust.md#tech-security-evaluation): 공격 관점에서 시스템의 보안 실패를 찾는다.

**설명과 실습**: [보안 평가, Prompt Injection과 개인정보](T5-evaluation-trust/T5.3-safety-security-trust.md#content-security)

**함께 볼 내용**: [F2 Modern Software Engineering](../foundations/F2-software-engineering.md#engineering-q2)

<a id="engineering-q4"></a>

### 데이터의 출처와 관리

- [Privacy Engineering](T5-evaluation-trust/T5.3-safety-security-trust.md#tech-privacy): 개인정보의 수집, 사용, 보존, 누출을 통제한다.

**설명과 실습**: [보안 평가, Prompt Injection과 개인정보](T5-evaluation-trust/T5.3-safety-security-trust.md#content-security)

**함께 볼 내용**: [T1 Data & Knowledge](T1-data-knowledge.md#engineering-q4), [T4 Applications & Agents](T4-applications-agents.md#engineering-q4)

<a id="project-assessment"></a>

## 프로젝트 평가 기준

| 확인할 항목 | 프로젝트에서 확인할 결과물 |
| --- | --- |
| <a id="assessment-q1"></a>[품질과 회귀 검사](#engineering-q1) | 측정 타당성, rater 신뢰도 |
| <a id="assessment-q2"></a>[보안과 권한](#engineering-q2) | 공격 실험 격리, 권한 |
| <a id="assessment-q3"></a>[관측과 복구](T3-systems-inference.md#engineering-q3) | 평가 버전, 재현 기록 |
| <a id="assessment-q4"></a>[데이터의 출처와 관리](#engineering-q4) | 평가 집합 권리, 노출, 보존 |
| <a id="assessment-q5"></a>[비용과 자원](T3-systems-inference.md#engineering-q5) | 측정당 비용, 표본 예산 |
| <a id="assessment-q6"></a>[사람의 승인과 책임](T4-applications-agents.md#engineering-q6) | rater 교육, 이견, 판정 책임 |

<a id="courses"></a>

## Stanford 강의와 Syllabus

| 강의 안내 | 학기 | 원문 |
| --- | --- | --- |
| <a id="cs-224n-natural-language-processing-with-deep-learning"></a>[CS 224N: Natural Language Processing with Deep Learning](../resources/courses/README.md#offering-stanford-cs224n-2026-winter) | 2026 겨울 | [강의계획](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/) |
| <a id="cs-336-language-modeling-from-scratch"></a>[CS 336: Language Modeling from Scratch](../resources/courses/README.md#offering-stanford-cs336-2026-spring) | 2026 봄 | [강의계획](https://cs336.stanford.edu/) |
| <a id="cme-295-transformers-and-large-language-models"></a>[CME 295: Transformers and Large Language Models](../resources/courses/README.md#offering-stanford-cme295-2026-autumn) | 2026 가을 | [강의계획](https://cme295.stanford.edu/syllabus/) |
| <a id="cme-296-diffusion-and-large-vision-models"></a>[CME 296: Diffusion and Large Vision Models](../resources/courses/README.md#offering-stanford-cme296-2026-spring) | 2026 봄 | [강의계획](https://cme296.stanford.edu/syllabus/) |
| <a id="cs-329z-engineering-ai-agents"></a>[CS 329Z: Engineering AI Agents](../resources/courses/README.md#offering-stanford-cs329z-2026-autumn) | 2026 가을 | [강의계획](https://cs329z.stanford.edu/) |
| <a id="cs-329a-self-improving-ai-agents"></a>[CS 329A: Self Improving AI Agents](../resources/courses/README.md#offering-stanford-cs329a-2025-autumn) | 2025 가을 | [강의계획](https://cs329a.stanford.edu/) |
| <a id="cs-321m-ai-measurement-science"></a>[CS 321M: AI Measurement Science](../resources/courses/README.md#offering-stanford-cs321m-2026-spring) | 2026 봄 | [강의계획](https://aims.stanford.edu/cs321m) |
| <a id="stats-357-reliability-and-validity-in-artificial-intelligence"></a>[STATS 357: Reliability and Validity in Artificial Intelligence](../resources/courses/README.md#offering-stanford-stats357-2026-spring) | 2026 봄 | [강의계획](https://tijana-zrnic.github.io/stats357/) |
| <a id="mse-203-building-and-evaluating-ai-products"></a>[MS&E 203: Building and Evaluating AI Products](../resources/courses/README.md#offering-stanford-mse203-2026-autumn) | 2026 가을 | [강의계획](https://www.msande203.com/syllabus/) |
| <a id="cs-193v-effective-vibecoding"></a>[CS 193V: Effective Vibecoding](../resources/courses/README.md#offering-stanford-cs193v-2026-autumn) | 2026 가을 | [강의계획](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/syllabus) |

<a id="study-flow"></a>

## 학습 흐름

| 권장 순서 | 연습할 내용 | 설명과 실습 |
| --- | --- | --- |
| <a id="step-1"></a><a id="1-측정과-통계"></a>1. 측정과 통계 | 측정 대상과 점수의 의미, 변동과 가정을 구분한다. | [평가 목적, Benchmark와 측정 타당성](T5-evaluation-trust/T5.1-measurement-science.md#content-validity), [신뢰도, 분포 변화와 지속 평가](T5-evaluation-trust/T5.1-measurement-science.md#content-reliability) |
| <a id="step-2"></a><a id="2-과업과-benchmark"></a>2. 과업과 benchmark | 대표 과업과 환경, 채점 기준을 구현한다. | [평가 목적, Benchmark와 측정 타당성](T5-evaluation-trust/T5.1-measurement-science.md#content-validity), [모델 평가, LLM Judge와 사람의 판정](T5-evaluation-trust/T5.2-evaluation-engineering.md#content-judging), [에이전트 평가와 실패 분석](T5-evaluation-trust/T5.2-evaluation-engineering.md#content-agent-evaluation) |
| <a id="step-3"></a><a id="3-judge와-사람-평가"></a>3. judge와 사람 평가 | 평가자의 이견과 편향을 확인하고 오류를 분류한다. | [모델 평가, LLM Judge와 사람의 판정](T5-evaluation-trust/T5.2-evaluation-engineering.md#content-judging), [에이전트 평가와 실패 분석](T5-evaluation-trust/T5.2-evaluation-engineering.md#content-agent-evaluation) |
| <a id="step-4"></a><a id="4-안전과-회귀"></a>4. 안전과 회귀 | 공격과 분포 변화, 변경에 대한 실패를 찾아 재검증한다. | [신뢰도, 분포 변화와 지속 평가](T5-evaluation-trust/T5.1-measurement-science.md#content-reliability), [보안 평가, Prompt Injection과 개인정보](T5-evaluation-trust/T5.3-safety-security-trust.md#content-security) |

<a id="이어서-공부할-주제"></a>

**선택 심화** [평가 결과의 예측 모델](T5-evaluation-trust/T5.1-measurement-science.md#content-predictive-measurement)

<a id="필요한-기초"></a>

기초를 보충하려면 [F1의 수학과 모델 원리](../foundations/F1-ai-computational.md)와 [F2의 소프트웨어 개발과 검증](../foundations/F2-software-engineering.md)에서 필요한 주제를 골라 보세요.

<a id="통합-프로젝트"></a>
<a id="관련-학습-과정"></a>

**통합 프로젝트** 평가 도구, 타당성 근거와 실패 분석 보고서

평가 과제를 직접 만들려면 [CS329Z HW2](../resources/courses/CS329Z-2026-autumn.md#hw2)를, 언어 모델 평가를 공부하려면 [CS336 6주 강의](../resources/courses/CS336-2026-spring.md#week-6)를 본다. 서비스 품질은 [T3 장애 복구 실습](T3-systems-inference.md#serving-lab)에서, 업무 효과는 [T6 수작업과 AI 도구 비교](T6-product-transformation.md#finish-p2)에서 검증한다.

<details>
<summary>다른 분야에서 함께 쓰는 기술</summary>

| 기술 | 소속 분야 |
| --- | --- |
| [Authentication & OAuth Integration](../foundations/F2-software-engineering/F2.2-software-architecture-design.md#tech-oauth-identity) | [F2.2 Software Architecture & Design](../foundations/F2-software-engineering/F2.2-software-architecture-design.md#area-f2-2) |
| [Testing & Verification](../foundations/F2-software-engineering/F2.6-testing-verification.md#tech-software-testing) | [F2.6 Testing & Verification](../foundations/F2-software-engineering/F2.6-testing-verification.md#area-f2-6) |
| [Data Lineage & Provenance](T1-data-knowledge/T1.2-storage-pipelines.md#tech-data-lineage) | [T1.2 Storage & Pipelines](T1-data-knowledge/T1.2-storage-pipelines.md#area-t1-2) |
| [Model Alignment](T2-models-training/T2.5-alignment-reasoning.md#tech-model-alignment) | [T2.5 Alignment & Reasoning](T2-models-training/T2.5-alignment-reasoning.md#area-t2-5) |
| [Retrieval-Augmented Generation](T4-applications-agents/T4.2-knowledge-applications.md#tech-rag) | [T4.2 Knowledge Applications](T4-applications-agents/T4.2-knowledge-applications.md#area-t4-2) |
| [Agent Memory](T4-applications-agents/T4.5-agent-state-memory.md#tech-agent-memory) | [T4.5 Agent State & Memory](T4-applications-agents/T4.5-agent-state-memory.md#area-t4-5) |

</details>
