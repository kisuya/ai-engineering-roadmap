<a id="stanford-courses"></a>

# Stanford 강의와 학습 자료

[CS336 2026년 봄](CS336-2026-spring.md#schedule)에서는 언어 모델을 구현하고 훈련합니다. [CS329Z 2026년 가을](CS329Z-2026-autumn.md#schedule)에서는 에이전트를 만들고 실행 결과를 평가합니다.

아래에는 각 학기의 공개 자료에서 확인한 선수지식과 필수 과제, 선택 읽기를 정리했습니다. [L1~L4](../../foundations/F0-ai-problem-solving.md#depth)는 원 자료에서 확인할 수 있는 교육의 깊이입니다. 교과서에서 몇 개의 절을 골라 묶은 [주제별 수업 예시](reading-plans.md)는 별도로 볼 수 있습니다.

| 강의 | 자료 학기 | Syllabus와 강의계획 |
| --- | --- | --- |
| [CS 224N: Natural Language Processing with Deep Learning](#offering-stanford-cs224n-2026-winter) | 2026 겨울 | [원문](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/) |
| [CS 336: Language Modeling from Scratch](#offering-stanford-cs336-2026-spring) | 2026 봄 | [원문](https://cs336.stanford.edu/) |
| [CME 295: Transformers and Large Language Models](#offering-stanford-cme295-2026-autumn) | 2026 가을 | [원문](https://cme295.stanford.edu/syllabus/) |
| [CME 296: Diffusion and Large Vision Models](#offering-stanford-cme296-2026-spring) | 2026 봄 | [원문](https://cme296.stanford.edu/syllabus/) |
| [CS 349E: Efficient ML Inference at Scale](#offering-stanford-cs349e-2026-autumn) | 2026 가을 | [원문](https://cs349e.github.io/) |
| [CS 329Z: Engineering AI Agents](#offering-stanford-cs329z-2026-autumn) | 2026 가을 | [원문](https://cs329z.stanford.edu/) |
| [CS 224V: Agentic AI](#offering-stanford-cs224v-2026-autumn) | 2026 가을 | [원문](https://web.stanford.edu/class/cs224v/schedule.html) |
| [CS 329A: Self Improving AI Agents](#offering-stanford-cs329a-2025-autumn) | 2025 가을 | [원문](https://cs329a.stanford.edu/) |
| [CS 321M: AI Measurement Science](#offering-stanford-cs321m-2026-spring) | 2026 봄 | [원문](https://aims.stanford.edu/cs321m) |
| [STATS 357: Reliability and Validity in Artificial Intelligence](#offering-stanford-stats357-2026-spring) | 2026 봄 | [원문](https://tijana-zrnic.github.io/stats357/) |
| [MS&E 203: Building and Evaluating AI Products](#offering-stanford-mse203-2026-autumn) | 2026 가을 | [원문](https://www.msande203.com/syllabus/) |
| [CS 146S: The Modern Software Developer](#offering-stanford-cs146s-2026-autumn) | 2026 가을 | [원문](https://themodernsoftware.dev/) |
| [CS 193V: Effective Vibecoding](#offering-stanford-cs193v-2026-autumn) | 2026 가을 | [원문](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/syllabus) |

<a id="offering-stanford-cs224n-2026-winter"></a>

## CS 224N: Natural Language Processing with Deep Learning

**자료 학기**: 2026 겨울 (2025-2026)

**교수자**: Diyi Yang, Yejin Choi

[강의 소개와 Syllabus](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/)

**함께 공부할 분야**: [T2 Models & Training](../../tracks/T2-models-training.md), [T5 Evaluation & Trust](../../tracks/T5-evaluation-trust.md), [F1 AI & Computational Foundations](../../foundations/F1-ai-computational.md), [T4 Applications & Agents](../../tracks/T4-applications-agents.md)

### 선수지식

필요한 배경: Python; calculus; linear algebra; probability/statistics

권장: ML background (CS221/CS229/CS230/CS124 examples)

### 과제와 평가

과제 4개와 기본형 또는 자율 주제의 기말 프로젝트가 있습니다. A4 PDF의 표지 연도가 자료 학기와 다르므로, 연결된 Winter 2026 아카이브와 함께 확인하세요.

### Syllabus에서 함께 볼 내용과 자료

**[T2 Models & Training](../../tracks/T2-models-training.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [Transformers & Attention](../../tracks/T2-models-training/T2.1-model-architectures.md#tech-transformers) | [Assignment 3, part 3; PDF heading Winter 2026, PDF 1, 4, 5, 6쪽](https://web.stanford.edu/class/cs224n/assignments_w26/a3.pdf) | L3 구현 요구, 필수 |
| [Embeddings](../../tracks/T2-models-training/T2.1-model-architectures.md#tech-embeddings) | [ZIP student/exploring_word_vectors.ipynb, Parts 1–2](https://web.stanford.edu/class/cs224n/assignments_w26/a1.zip) | L3 구현 요구, 필수 |
| [Training Optimization](../../tracks/T2-models-training/T2.2-pretraining-optimization.md#tech-training-optimization) | [A2 parts 1–3, PDF 1, 2, 4, 5, 7, 8쪽](https://web.stanford.edu/class/cs224n/assignments_w26/a2.pdf) | L2 원리 설명, 필수 |
| [Parameter-Efficient Fine-Tuning](../../tracks/T2-models-training/T2.3-adaptation-alignment.md#tech-peft), [LoRA](../../tracks/T2-models-training/T2.3-adaptation-alignment.md#tech-lora) | [Lecture 9: PEFT, low-rank composition, PDF 23, 44, 46, 47, 49, 50쪽](https://web.stanford.edu/class/cs224n/slides_w26/cs224n-2026-lecture09-peft.pdf) | L2 원리 설명, 필수 |

**[T5 Evaluation & Trust](../../tracks/T5-evaluation-trust.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [Model Evaluation](../../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-model-evaluation), [LLM-as-a-Judge](../../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-llm-judge), [Security Evaluation & Red Teaming](../../tracks/T5-evaluation-trust/T5.3-safety-security-trust.md#tech-security-evaluation) | [heading Winter 2026; Schedule A4 links](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/) (이 자료는 L1 소개)<br>[A4 parts 2–4; fixed-archive association; cover/body mismatch remains, PDF 1, 3, 4, 5, 6쪽](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/assignments_w26/a4.pdf)<br>[ZIP cs224n-A4-student/README.md and task modules](https://web.stanford.edu/class/cs224n/assignments_w26/a4.zip) | L3 구현 요구, 필수 |
| [Error Analysis](../../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-error-analysis) | [A2 parts 1–3, PDF 1, 2, 4, 5, 7, 8쪽](https://web.stanford.edu/class/cs224n/assignments_w26/a2.pdf) | L3 구현 요구, 필수 |

**[F1 AI & Computational Foundations](../../foundations/F1-ai-computational.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [Neural Networks & Backpropagation](../../foundations/F1-ai-computational/F1.3-machine-learning-neural-foundations.md#tech-neural-networks), [Deep Learning Practice](../../foundations/F1-ai-computational/F1.3-machine-learning-neural-foundations.md#tech-deep-learning) | [A2 parts 1–3, PDF 1, 2, 4, 5, 7, 8쪽](https://web.stanford.edu/class/cs224n/assignments_w26/a2.pdf) | L3 구현 요구, 필수 |
| [Multivariable Calculus](../../foundations/F1-ai-computational/F1.1-mathematics-statistics.md#tech-calculus), [Information Theory](../../foundations/F1-ai-computational/F1.1-mathematics-statistics.md#tech-information-theory) | [A2 parts 1–3, PDF 1, 2, 4, 5, 7, 8쪽](https://web.stanford.edu/class/cs224n/assignments_w26/a2.pdf) | L2 원리 설명, 필수 |

**[T4 Applications & Agents](../../tracks/T4-applications-agents.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [Retrieval-Augmented Generation](../../tracks/T4-applications-agents/T4.2-knowledge-applications.md#tech-rag), [Tool Use & Function Calling](../../tracks/T4-applications-agents/T4.3-agent-systems.md#tech-tool-use), [Planning & Reasoning](../../tracks/T4-applications-agents/T4.3-agent-systems.md#tech-planning), [Agent Memory](../../tracks/T4-applications-agents/T4.5-agent-state-memory.md#tech-agent-memory) | [Lecture 10 outline and agent architecture, PDF 1, 2, 30, 32, 44, 53쪽](https://web.stanford.edu/class/cs224n/slides_w26/cs224n-2026-lecture10-rag-agents.pdf) | L2 원리 설명, 필수 |

### 설명과 실습으로 이어가기

- [역전파와 신경망 실험](../../foundations/F1-ai-computational/F1.3-machine-learning-neural-foundations.md#content-neural-foundations)
- [토큰화와 임베딩](../../tracks/T2-models-training/T2.1-model-architectures.md#content-representations)
- [Attention, Transformer와 모델 구조](../../tracks/T2-models-training/T2.1-model-architectures.md#content-transformer)
- [사전훈련과 최적화 실험](../../tracks/T2-models-training/T2.2-pretraining-optimization.md#content-pretraining)
- [미세조정, SFT와 PEFT](../../tracks/T2-models-training/T2.3-adaptation-alignment.md#content-finetuning)
- [검색 근거와 RAG 응답](../../tracks/T4-applications-agents/T4.2-knowledge-applications.md#content-rag)
- [Tool Use와 MCP 연동](../../tracks/T4-applications-agents/T4.3-agent-systems.md#content-tools-mcp)
- [에이전트 상태와 장기 메모리](../../tracks/T4-applications-agents/T4.5-agent-state-memory.md#content-memory)
- [Planning과 장기 과업](../../tracks/T4-applications-agents/T4.4-advanced-self-improving-agents.md#content-planning)
- [모델 평가, LLM Judge와 사람의 판정](../../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#content-judging)
- [에이전트 평가와 실패 분석](../../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#content-agent-evaluation)
- [보안 평가, Prompt Injection과 개인정보](../../tracks/T5-evaluation-trust/T5.3-safety-security-trust.md#content-security)
- [모델 행동의 해석과 사회적 영향](../../tracks/T5-evaluation-trust/T5.4-interpretability-fairness.md#content-impact-review)

<a id="offering-stanford-cs336-2026-spring"></a>

## CS 336: Language Modeling from Scratch

**자료 학기**: 2026 봄 (2025-2026)

**교수자**: Tatsunori Hashimoto, Percy Liang

[강의 소개와 Syllabus](https://cs336.stanford.edu/)

**함께 공부할 분야**: [T2 Models & Training](../../tracks/T2-models-training.md), [T3 AI Systems & Inference](../../tracks/T3-systems-inference.md), [T1 Data & Knowledge](../../tracks/T1-data-knowledge.md), [T4 Applications & Agents](../../tracks/T4-applications-agents.md), [T5 Evaluation & Trust](../../tracks/T5-evaluation-trust.md)

### 선수지식

필요한 배경: Python and software engineering; deep learning/PyTorch; systems memory hierarchy; calculus; linear algebra; probability/statistics; ML

### 과제와 평가

토크나이저와 모델 구현, GPU 최적화, 규모 실험, 데이터 정제, 수학 추론 모델 훈련으로 이어진다. A5의 Safety/RLHF 보충 과제는 선택이다. [CS336 주차별 강의](CS336-2026-spring.md#schedule), [다섯 과제 원문](CS336-2026-spring.md#assignments)

### Syllabus에서 함께 볼 내용과 자료

**[T2 Models & Training](../../tracks/T2-models-training.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [Tokenization](../../tracks/T2-models-training/T2.1-model-architectures.md#tech-tokenization), [Transformers & Attention](../../tracks/T2-models-training/T2.1-model-architectures.md#tech-transformers), [Training Optimization](../../tracks/T2-models-training/T2.2-pretraining-optimization.md#tech-training-optimization), [Pretraining](../../tracks/T2-models-training/T2.2-pretraining-optimization.md#tech-pretraining) | [Assignment 1 v26.0.3, overview, PDF 1쪽](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf) | L3 구현 요구, 필수 |
| [Reasoning RL & GRPO](../../tracks/T2-models-training/T2.5-alignment-reasoning.md#tech-rlvr) | [Assignment 5 v26.0.0, overview / introduction, PDF 1, 2쪽](https://github.com/stanford-cs336/assignment5-alignment/blob/c2734a26308710949fe13226960a1e8cece94b7e/cs336_spring2026_assignment5_alignment.pdf) | L3 구현 요구, 필수 |
| [Scaling Laws](../../tracks/T2-models-training/T2.2-pretraining-optimization.md#tech-scaling-laws) | [A3 v26.0.5, overview / Scaling Laws Review, PDF 1, 2, 3쪽](https://github.com/stanford-cs336/assignment3-scaling/blob/03e9372992e913061b9e78b5cfcb62ad8a87de35/cs336_assignment3_scaling.pdf) | L3 구현 요구, 필수 |
| [Supervised Fine-Tuning](../../tracks/T2-models-training/T2.3-adaptation-alignment.md#tech-sft), [Direct Preference Optimization](../../tracks/T2-models-training/T2.5-alignment-reasoning.md#tech-dpo), [Fine-Tuning & Model Adaptation](../../tracks/T2-models-training/T2.3-adaptation-alignment.md#tech-finetuning), [Model Alignment](../../tracks/T2-models-training/T2.5-alignment-reasoning.md#tech-model-alignment) | [A5 supplement v26.0.0 overview; entirely optional; SFT and DPO sections, PDF 1, 2, 4, 5, 6쪽](https://github.com/stanford-cs336/assignment5-alignment/blob/c2734a26308710949fe13226960a1e8cece94b7e/cs336_spring2026_assignment5_supplement_safety_rlhf.pdf) | L3 구현 요구, 선택 |

**[T3 AI Systems & Inference](../../tracks/T3-systems-inference.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [Performance Profiling & Benchmarking](../../tracks/T3-systems-inference/T3.3-kernels-compression.md#tech-profiling), [Training Checkpointing & Recovery](../../tracks/T3-systems-inference/T3.1-compute-training-systems.md#tech-training-checkpointing), [Triton Programming](../../tracks/T3-systems-inference/T3.3-kernels-compression.md#tech-triton), [GPU Kernels](../../tracks/T3-systems-inference/T3.3-kernels-compression.md#tech-gpu-kernels), [Distributed Training Systems](../../tracks/T3-systems-inference/T3.1-compute-training-systems.md#tech-distributed-training) | [Assignment 2 v26.1.3, overview / profiling, PDF 1, 2쪽](https://github.com/stanford-cs336/assignment2-systems/blob/ca8bc81a59b70516f7ebb2da4808daade877c736/cs336_assignment2_systems.pdf) | L3 구현 요구, 필수 |

**[T1 Data & Knowledge](../../tracks/T1-data-knowledge.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [Data Collection & Processing](../../tracks/T1-data-knowledge/T1.1-data-lifecycle-quality.md#tech-data-collection), [Data Curation & Filtering](../../tracks/T1-data-knowledge/T1.1-data-lifecycle-quality.md#tech-data-curation), [Deduplication](../../tracks/T1-data-knowledge/T1.1-data-lifecycle-quality.md#tech-deduplication), [Data Engineering & Pipelines](../../tracks/T1-data-knowledge/T1.2-storage-pipelines.md#tech-data-pipelines) | [Assignment 4 v26.0.1, overview, PDF 1, 2쪽](https://github.com/stanford-cs336/assignment4-data/blob/0555bea66369872d912652debf10b115ca0688c8/cs336_assignment4_data.pdf) | L3 구현 요구, 필수 |

**[T4 Applications & Agents](../../tracks/T4-applications-agents.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [Prompt & Context Engineering](../../tracks/T4-applications-agents/T4.1-ai-application-engineering.md#tech-prompt-context) | [Assignment 5 v26.0.0, overview / introduction, PDF 1, 2쪽](https://github.com/stanford-cs336/assignment5-alignment/blob/c2734a26308710949fe13226960a1e8cece94b7e/cs336_spring2026_assignment5_alignment.pdf) | L3 구현 요구, 필수 |

**[T5 Evaluation & Trust](../../tracks/T5-evaluation-trust.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [Model Evaluation](../../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-model-evaluation) | [A5 supplement v26.0.0 overview; entirely optional; SFT and DPO sections, PDF 1, 2, 4, 5, 6쪽](https://github.com/stanford-cs336/assignment5-alignment/blob/c2734a26308710949fe13226960a1e8cece94b7e/cs336_spring2026_assignment5_supplement_safety_rlhf.pdf) | L3 구현 요구, 선택 |

### 설명과 실습으로 이어가기

- [훈련 데이터의 수집과 파이프라인](../../tracks/T1-data-knowledge/T1.1-data-lifecycle-quality.md#content-training-data)
- [토큰화와 임베딩](../../tracks/T2-models-training/T2.1-model-architectures.md#content-representations)
- [Attention, Transformer와 모델 구조](../../tracks/T2-models-training/T2.1-model-architectures.md#content-transformer)
- [사전훈련과 최적화 실험](../../tracks/T2-models-training/T2.2-pretraining-optimization.md#content-pretraining)
- [Scaling Laws와 자원 배분 실험](../../tracks/T2-models-training/T2.2-pretraining-optimization.md#content-scaling)
- [미세조정, SFT와 PEFT](../../tracks/T2-models-training/T2.3-adaptation-alignment.md#content-finetuning)
- [선호 데이터와 모델 정렬](../../tracks/T2-models-training/T2.5-alignment-reasoning.md#content-preference-alignment)
- [검증 가능한 보상과 GRPO](../../tracks/T2-models-training/T2.5-alignment-reasoning.md#content-verifiable-rewards)
- [GPU 계산, 커널과 성능 측정](../../tracks/T3-systems-inference/T3.3-kernels-compression.md#content-gpu-kernels)
- [분산 훈련과 체크포인트](../../tracks/T3-systems-inference/T3.1-compute-training-systems.md#content-distributed-training)
- [모델 API, 문맥과 구조화 출력](../../tracks/T4-applications-agents/T4.1-ai-application-engineering.md#content-api-context)
- [모델 평가, LLM Judge와 사람의 판정](../../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#content-judging)

<a id="offering-stanford-cme295-2026-autumn"></a>

## CME 295: Transformers and Large Language Models

**자료 학기**: 2026 가을 (2026-2027)

**교수자**: Amidi, A., Amidi, S.

[강의 소개](https://cme295.stanford.edu/) / [Syllabus와 강의계획](https://cme295.stanford.edu/syllabus/)

**함께 공부할 분야**: [T2 Models & Training](../../tracks/T2-models-training.md), [T4 Applications & Agents](../../tracks/T4-applications-agents.md), [T5 Evaluation & Trust](../../tracks/T5-evaluation-trust.md), [F1 AI & Computational Foundations](../../foundations/F1-ai-computational.md), [T3 AI Systems & Inference](../../tracks/T3-systems-inference.md)

### 선수지식

필요한 배경: calculus; linear algebra; basic ML

### 과제와 평가

과제 없이 중간고사와 기말고사로 평가합니다.

### Syllabus에서 함께 볼 내용과 자료

**[T2 Models & Training](../../tracks/T2-models-training.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [Pretraining](../../tracks/T2-models-training/T2.2-pretraining-optimization.md#tech-pretraining), [Supervised Fine-Tuning](../../tracks/T2-models-training/T2.3-adaptation-alignment.md#tech-sft), [LoRA](../../tracks/T2-models-training/T2.3-adaptation-alignment.md#tech-lora), [RLHF](../../tracks/T2-models-training/T2.5-alignment-reasoning.md#tech-rlhf), [Direct Preference Optimization](../../tracks/T2-models-training/T2.5-alignment-reasoning.md#tech-dpo), [Knowledge Distillation](../../tracks/T2-models-training/T2.3-adaptation-alignment.md#tech-distillation) | [Lecture 3: training and adaptation, PDF 11, 12, 42, 43, 53, 54, 55, 70, 71, 87, 88, 128, 129쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf) | L2 원리 설명, 필수 |
| [Tokenization](../../tracks/T2-models-training/T2.1-model-architectures.md#tech-tokenization), [Embeddings](../../tracks/T2-models-training/T2.1-model-architectures.md#tech-embeddings), [Transformers & Attention](../../tracks/T2-models-training/T2.1-model-architectures.md#tech-transformers) | [Fall 2026 Lecture 1, PDF 24, 33, 56, 61, 66, 75쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture1.pdf) | L2 원리 설명, 필수 |
| [Neural Architectures & Mixture of Experts](../../tracks/T2-models-training/T2.1-model-architectures.md#tech-model-architectures) | [Fall 2026 Lecture 2, PDF 32, 42, 57, 74, 107, 121쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture2.pdf) | L2 원리 설명, 필수 |

**[T4 Applications & Agents](../../tracks/T4-applications-agents.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [Tool Use & Function Calling](../../tracks/T4-applications-agents/T4.3-agent-systems.md#tech-tool-use), [Model Context Protocol Integration](../../tracks/T4-applications-agents/T4.3-agent-systems.md#tech-mcp), [Agent Memory](../../tracks/T4-applications-agents/T4.5-agent-state-memory.md#tech-agent-memory), [Retrieval-Augmented Generation](../../tracks/T4-applications-agents/T4.2-knowledge-applications.md#tech-rag), [Agent Harness](../../tracks/T4-applications-agents/T4.3-agent-systems.md#tech-agent-harness), [Prompt & Context Engineering](../../tracks/T4-applications-agents/T4.1-ai-application-engineering.md#tech-prompt-context), [Planning & Reasoning](../../tracks/T4-applications-agents/T4.3-agent-systems.md#tech-planning), [Coding Agent Engineering](../../tracks/T4-applications-agents/T4.7-coding-computer-use-agents.md#tech-coding-agents) | [Fall 2026 Lecture 6, PDF 16, 55, 69, 88, 89, 100, 115, 133쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture6.pdf) | L2 원리 설명, 필수 |
| [Structured Output](../../tracks/T4-applications-agents/T4.1-ai-application-engineering.md#tech-structured-output) | [Fall 2026 Lecture 2, PDF 32, 42, 57, 74, 107, 121쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture2.pdf) | L2 원리 설명, 필수 |

**[T5 Evaluation & Trust](../../tracks/T5-evaluation-trust.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [LLM-as-a-Judge](../../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-llm-judge), [Agent Evaluation](../../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-agent-evaluation), [Model Evaluation](../../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-model-evaluation), [Error Analysis](../../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-error-analysis) | [Fall 2026 Lecture 7, PDF 31, 34, 39, 45, 63, 68, 74, 84쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture7.pdf) | L2 원리 설명, 필수 |

**[F1 AI & Computational Foundations](../../foundations/F1-ai-computational.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [LLM Fundamentals](../../foundations/F1-ai-computational/F1.3-machine-learning-neural-foundations.md#tech-llm-fundamentals) | [Lecture 3: training and adaptation, PDF 11, 12, 42, 43, 53, 54, 55, 70, 71, 87, 88, 128, 129쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf) | L2 원리 설명, 필수 |

**[T3 AI Systems & Inference](../../tracks/T3-systems-inference.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [Distributed Training Systems](../../tracks/T3-systems-inference/T3.1-compute-training-systems.md#tech-distributed-training), [KV Cache Management](../../tracks/T3-systems-inference/T3.2-serving-decoding.md#tech-kv-cache), [Speculative Decoding](../../tracks/T3-systems-inference/T3.2-serving-decoding.md#tech-speculative-decoding), [GPU Kernels](../../tracks/T3-systems-inference/T3.3-kernels-compression.md#tech-gpu-kernels), [Training Checkpointing & Recovery](../../tracks/T3-systems-inference/T3.1-compute-training-systems.md#tech-training-checkpointing) | [Fall 2026 Lecture 5, PDF 17, 48, 58, 72, 77, 104, 105, 139, 140쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture5.pdf) | L2 원리 설명, 필수 |

### 설명과 실습으로 이어가기

- [LLM의 동작과 활용의 경계](../../foundations/F1-ai-computational/F1.3-machine-learning-neural-foundations.md#content-llm-foundations)
- [토큰화와 임베딩](../../tracks/T2-models-training/T2.1-model-architectures.md#content-representations)
- [Attention, Transformer와 모델 구조](../../tracks/T2-models-training/T2.1-model-architectures.md#content-transformer)
- [사전훈련과 최적화 실험](../../tracks/T2-models-training/T2.2-pretraining-optimization.md#content-pretraining)
- [미세조정, SFT와 PEFT](../../tracks/T2-models-training/T2.3-adaptation-alignment.md#content-finetuning)
- [선호 데이터와 모델 정렬](../../tracks/T2-models-training/T2.5-alignment-reasoning.md#content-preference-alignment)
- [지식 증류와 학생 모델 평가](../../tracks/T2-models-training/T2.3-adaptation-alignment.md#content-distillation)
- [GPU 계산, 커널과 성능 측정](../../tracks/T3-systems-inference/T3.3-kernels-compression.md#content-gpu-kernels)
- [분산 훈련과 체크포인트](../../tracks/T3-systems-inference/T3.1-compute-training-systems.md#content-distributed-training)
- [모델 서빙, Prefill/Decode와 KV Cache](../../tracks/T3-systems-inference/T3.2-serving-decoding.md#content-serving-cache)
- [Speculative Decoding의 후보와 검증](../../tracks/T3-systems-inference/T3.2-serving-decoding.md#content-speculative-decoding)
- [모델 API, 문맥과 구조화 출력](../../tracks/T4-applications-agents/T4.1-ai-application-engineering.md#content-api-context)
- [검색 근거와 RAG 응답](../../tracks/T4-applications-agents/T4.2-knowledge-applications.md#content-rag)
- [Tool Use와 MCP 연동](../../tracks/T4-applications-agents/T4.3-agent-systems.md#content-tools-mcp)
- [Agent Harness와 사람의 승인](../../tracks/T4-applications-agents/T4.3-agent-systems.md#content-harness)
- [에이전트 상태와 장기 메모리](../../tracks/T4-applications-agents/T4.5-agent-state-memory.md#content-memory)
- [Planning과 장기 과업](../../tracks/T4-applications-agents/T4.4-advanced-self-improving-agents.md#content-planning)
- [Coding Agent 구현과 자기 개선](../../tracks/T4-applications-agents/T4.8-agent-optimization.md#content-self-improving)
- [모델 평가, LLM Judge와 사람의 판정](../../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#content-judging)
- [에이전트 평가와 실패 분석](../../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#content-agent-evaluation)

<a id="offering-stanford-cme296-2026-spring"></a>

## CME 296: Diffusion and Large Vision Models

**자료 학기**: 2026 봄 (2025-2026)

**교수자**: Afshine Amidi, Shervine Amidi

[강의 소개](https://cme296.stanford.edu/) / [Syllabus와 강의계획](https://cme296.stanford.edu/syllabus/)

**함께 공부할 분야**: [T2 Models & Training](../../tracks/T2-models-training.md), [T5 Evaluation & Trust](../../tracks/T5-evaluation-trust.md)

### 선수지식

필요한 배경: linear algebra; probability; calculus; ML; differential equations (FAQ)

### 과제와 평가

과제 없이 중간고사와 기말고사로 평가합니다.

### Syllabus에서 함께 볼 내용과 자료

**[T2 Models & Training](../../tracks/T2-models-training.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [Diffusion & Score-Based Models](../../tracks/T2-models-training/T2.6-generative-modeling.md#tech-diffusion) | [Lecture 1: DDPM derivation, PDF 78, 82, 111쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture1.pdf) | L2 원리 설명, 필수 |
| [Flow Matching](../../tracks/T2-models-training/T2.6-generative-modeling.md#tech-flow-matching) | [Lecture 3: Flow matching, PDF 19, 20, 32, 44쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture3.pdf) | L2 원리 설명, 필수 |
| [Vision Models](../../tracks/T2-models-training/T2.4-modality-specific-models.md#tech-vision-models), [Multimodal Models](../../tracks/T2-models-training/T2.4-modality-specific-models.md#tech-multimodal-models) | [Spring 2026 Lecture 4, PDF 55, 66, 72, 79, 104, 116쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf)<br>[Spring 2026 Lecture 5, PDF 25, 43, 51, 80, 85, 115쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture5.pdf) | L2 원리 설명, 필수 |
| [Fine-Tuning & Model Adaptation](../../tracks/T2-models-training/T2.3-adaptation-alignment.md#tech-finetuning), [Supervised Fine-Tuning](../../tracks/T2-models-training/T2.3-adaptation-alignment.md#tech-sft), [LoRA](../../tracks/T2-models-training/T2.3-adaptation-alignment.md#tech-lora), [Knowledge Distillation](../../tracks/T2-models-training/T2.3-adaptation-alignment.md#tech-distillation), [Training Optimization](../../tracks/T2-models-training/T2.2-pretraining-optimization.md#tech-training-optimization) | [Spring 2026 Lecture 6, PDF 14, 40, 49, 58, 63, 72, 80, 89, 113쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture6.pdf) | L2 원리 설명, 필수 |

**[T5 Evaluation & Trust](../../tracks/T5-evaluation-trust.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [Model Evaluation](../../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-model-evaluation), [Human Evaluation](../../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-human-evaluation), [LLM-as-a-Judge](../../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-llm-judge) | [Spring 2026 Lecture 7, PDF 23, 35, 38, 52, 53, 58, 97, 103, 109, 118쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture7.pdf) | L2 원리 설명, 필수 |

### 설명과 실습으로 이어가기

- [사전훈련과 최적화 실험](../../tracks/T2-models-training/T2.2-pretraining-optimization.md#content-pretraining)
- [미세조정, SFT와 PEFT](../../tracks/T2-models-training/T2.3-adaptation-alignment.md#content-finetuning)
- [지식 증류와 학생 모델 평가](../../tracks/T2-models-training/T2.3-adaptation-alignment.md#content-distillation)
- [Diffusion과 Flow Matching](../../tracks/T2-models-training/T2.6-generative-modeling.md#content-diffusion-flow)
- [Vision과 멀티모달 모델](../../tracks/T2-models-training/T2.4-modality-specific-models.md#content-vision-multimodal)
- [모델 평가, LLM Judge와 사람의 판정](../../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#content-judging)

<a id="offering-stanford-cs349e-2026-autumn"></a>

## CS 349E: Efficient ML Inference at Scale

**자료 학기**: 2026 가을 (2026-2027)

**교수자**: Asgar, Z., Horowitz, M., Kjoelstad, F., Raina, P.

[강의 소개와 Syllabus](https://cs349e.github.io/) / [수강 안내와 평가](https://cs349e.github.io/course_info.html)

**함께 공부할 분야**: [T3 AI Systems & Inference](../../tracks/T3-systems-inference.md)

### 선수지식

공식 선수조건은 이 자료에서 확인되지 않았습니다.

### 과제와 평가

과제 4개와 프로젝트가 있습니다. 상세 과제는 Ed에서 배포됩니다. 아래에서는 공개된 강의계획과 지정 읽기 자료를 볼 수 있습니다.

### Syllabus에서 함께 볼 내용과 자료

**[T3 AI Systems & Inference](../../tracks/T3-systems-inference.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [Quantization](../../tracks/T3-systems-inference/T3.5-quantization-model-compression.md#tech-quantization), [GPU Kernels](../../tracks/T3-systems-inference/T3.3-kernels-compression.md#tech-gpu-kernels), [AI Compilers](../../tracks/T3-systems-inference/T3.3-kernels-compression.md#tech-ai-compilers) | [Lectures 3–15](https://cs349e.github.io/) | L1 소개, 필수 |
| [Distributed Inference](../../tracks/T3-systems-inference/T3.2-serving-decoding.md#tech-distributed-inference), [Prefill, Decode & Disaggregation](../../tracks/T3-systems-inference/T3.2-serving-decoding.md#tech-prefill-decode), [Speculative Decoding](../../tracks/T3-systems-inference/T3.2-serving-decoding.md#tech-speculative-decoding), [KV Cache Management](../../tracks/T3-systems-inference/T3.2-serving-decoding.md#tech-kv-cache), [Model Serving](../../tracks/T3-systems-inference/T3.2-serving-decoding.md#tech-model-serving) | [Lectures 3–15](https://cs349e.github.io/) (이 자료는 L1 소개)<br>[Prefill / Generation / Sharding KV cache / Inference engine / Appendix D](https://jax-ml.github.io/scaling-book/inference/)<br>[Sharded matmul cases / tensor-parallel worked problems](https://jax-ml.github.io/scaling-book/sharding/) | L2 원리 설명, 필수 |
| [GPU & Parallel Computing](../../tracks/T3-systems-inference/T3.1-compute-training-systems.md#tech-gpu-computing) | [Lectures 3–15](https://cs349e.github.io/) (이 자료는 L1 소개)<br>[Arithmetic intensity / matmul worked problems](https://jax-ml.github.io/scaling-book/roofline/) | L2 원리 설명, 필수 |

### 설명과 실습으로 이어가기

- [GPU 계산, 커널과 성능 측정](../../tracks/T3-systems-inference/T3.3-kernels-compression.md#content-gpu-kernels)
- [모델 서빙, Prefill/Decode와 KV Cache](../../tracks/T3-systems-inference/T3.2-serving-decoding.md#content-serving-cache)
- [Speculative Decoding의 후보와 검증](../../tracks/T3-systems-inference/T3.2-serving-decoding.md#content-speculative-decoding)
- [양자화와 컴파일러](../../tracks/T3-systems-inference/T3.5-quantization-model-compression.md#content-quantization-compilers)

<a id="offering-stanford-cs329z-2026-autumn"></a>

## CS 329Z: Engineering AI Agents

**자료 학기**: 2026 가을 (2026-2027)

**교수자**: Ryan, M., Yang, D., Yang, J.

[강의 소개와 Syllabus](https://cs329z.stanford.edu/) / [수강 안내와 평가](https://cs329z.stanford.edu/logistics.html) / [프로젝트 안내](https://cs329z.stanford.edu/project.html)

**함께 공부할 분야**: [T4 Applications & Agents](../../tracks/T4-applications-agents.md), [T5 Evaluation & Trust](../../tracks/T5-evaluation-trust.md), [T1 Data & Knowledge](../../tracks/T1-data-knowledge.md)

### 선수지식

다음 중 하나: CS224N; CS224U; CS224V; CS336; NLP background (동등한 배경 가능)

### 과제와 평가

두 과제에서 에이전트를 구현하고 평가 과제를 만든다. 같은 기간에 자유 주제 프로젝트를 진행하며 과제별 퀴즈, 논문 영상 발표와 동료 검토도 성적에 반영된다. [CS329Z 주차별 강의](CS329Z-2026-autumn.md#schedule), [HW1](CS329Z-2026-autumn.md#hw1), [HW2](CS329Z-2026-autumn.md#hw2), [프로젝트 일정](CS329Z-2026-autumn.md#project)

### Syllabus에서 함께 볼 내용과 자료

**[T4 Applications & Agents](../../tracks/T4-applications-agents.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [Retrieval-Augmented Generation](../../tracks/T4-applications-agents/T4.2-knowledge-applications.md#tech-rag) | [HW1 problems 3–4, PDF 8, 9, 10쪽](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) | L3 구현 요구, 필수 |
| [Tool Use & Function Calling](../../tracks/T4-applications-agents/T4.3-agent-systems.md#tech-tool-use), [Agent Harness](../../tracks/T4-applications-agents/T4.3-agent-systems.md#tech-agent-harness), [Structured Output](../../tracks/T4-applications-agents/T4.1-ai-application-engineering.md#tech-structured-output), [Agent State](../../tracks/T4-applications-agents/T4.5-agent-state-memory.md#tech-agent-state) | [HW1 problems 5–7, PDF 11, 12, 13, 14쪽](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) | L3 구현 요구, 필수 |
| [Agent Memory](../../tracks/T4-applications-agents/T4.5-agent-state-memory.md#tech-agent-memory), [Prompt & Context Engineering](../../tracks/T4-applications-agents/T4.1-ai-application-engineering.md#tech-prompt-context) | [HW1 problems 11–12, PDF 19, 20쪽](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) | L3 구현 요구, 필수 |
| [Human-in-the-Loop Systems](../../tracks/T4-applications-agents/T4.3-agent-systems.md#tech-human-in-loop) | [HW1 problems 13–14, PDF 20, 21, 22쪽](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) | L3 구현 요구, 필수 |
| [Model Context Protocol Integration](../../tracks/T4-applications-agents/T4.3-agent-systems.md#tech-mcp) | [Schedule, 2026-10-05 through 2026-10-21](https://cs329z.stanford.edu/) | L1 소개, 필수 |
| [Multi-Agent Systems](../../tracks/T4-applications-agents/T4.6-multi-agent-systems.md#tech-multi-agent) | [CS329Z 8강 16~24쪽, 조정 구조와 비용 비교](https://web.stanford.edu/class/cs329z/slides/lecture08.pdf#page=16) | L2 원리 설명, 강의 슬라이드 |
| [Agent Optimization](../../tracks/T4-applications-agents/T4.8-agent-optimization.md#tech-agent-optimization) | [CS329Z 9강 65~104쪽, 지시문 최적화와 가중치 훈련](https://web.stanford.edu/class/cs329z/slides/lecture09.pdf#page=65) | L2 원리 설명, 강의 슬라이드 |
| [Agentic RAG](../../tracks/T4-applications-agents/T4.2-knowledge-applications.md#tech-agentic-rag) | [HW1 problems 5–7, PDF 11, 12, 13, 14쪽](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf)<br>[HW1 problems 3–4, PDF 8, 9, 10쪽](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) | L3 구현 요구, 필수 |

**[T5 Evaluation & Trust](../../tracks/T5-evaluation-trust.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [Agent Evaluation](../../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-agent-evaluation), [Error Analysis](../../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-error-analysis) | [HW2 과제 4~5절](https://github.com/cs329z/assignment2-evals/blob/3a649d8da0dc6cb0422e6ce7ce7068c3b98be1db/cs329z_assignment2_evaluation.pdf) | L3 구현 요구, 필수 |
| [LLM-as-a-Judge](../../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-llm-judge) | [11/11 강의 슬라이드 20쪽부터](https://web.stanford.edu/class/cs329z/slides/lecture15.pdf#page=20) | L2 원리 설명, 강의 주제 |
| [Prompt Injection Defense](../../tracks/T5-evaluation-trust/T5.3-safety-security-trust.md#tech-prompt-injection) | [HW1 problems 13–14, PDF 20, 21, 22쪽](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) | L3 구현 요구, 필수 |

**[T1 Data & Knowledge](../../tracks/T1-data-knowledge.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [Information Retrieval](../../tracks/T1-data-knowledge/T1.3-retrieval-knowledge.md#tech-information-retrieval), [Search Ranking & Reranking](../../tracks/T1-data-knowledge/T1.3-retrieval-knowledge.md#tech-ranking) | [HW1 problems 3–4, PDF 8, 9, 10쪽](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) | L3 구현 요구, 필수 |

### 설명과 실습으로 이어가기

- [검색 인덱스와 순위화](../../tracks/T1-data-knowledge/T1.3-retrieval-knowledge.md#content-retrieval-ranking)
- [모델 API, 문맥과 구조화 출력](../../tracks/T4-applications-agents/T4.1-ai-application-engineering.md#content-api-context)
- [검색 근거와 RAG 응답](../../tracks/T4-applications-agents/T4.2-knowledge-applications.md#content-rag)
- [Tool Use와 MCP 연동](../../tracks/T4-applications-agents/T4.3-agent-systems.md#content-tools-mcp)
- [Agent Harness와 사람의 승인](../../tracks/T4-applications-agents/T4.3-agent-systems.md#content-harness)
- [에이전트 상태와 장기 메모리](../../tracks/T4-applications-agents/T4.5-agent-state-memory.md#content-memory)
- [단일 실행과 협업 실행 비교](../../tracks/T4-applications-agents/T4.6-multi-agent-systems.md#content-agent-frontiers)
- [모델 평가, LLM Judge와 사람의 판정](../../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#content-judging)
- [에이전트 평가와 실패 분석](../../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#content-agent-evaluation)
- [보안 평가, Prompt Injection과 개인정보](../../tracks/T5-evaluation-trust/T5.3-safety-security-trust.md#content-security)

<a id="offering-stanford-cs224v-2026-autumn"></a>

## CS 224V: Agentic AI

**자료 학기**: 2026 가을 (2026-2027)

**교수자**: Lam, M.

[강의 소개](https://web.stanford.edu/class/cs224v/) / [Syllabus와 강의계획](https://web.stanford.edu/class/cs224v/schedule.html)

**함께 공부할 분야**: [T4 Applications & Agents](../../tracks/T4-applications-agents.md), [T1 Data & Knowledge](../../tracks/T1-data-knowledge.md)

### 선수지식

다음 중 하나: LINGUIST180; LINGUIST280; CS124; CS224N; CS224S; CS224U

### 과제와 평가

과제와 학기 전체에 걸친 프로젝트가 있습니다. 이 안내는 과제별 상세 제출 요구까지 포함하지 않습니다.

### Syllabus에서 함께 볼 내용과 자료

**[T4 Applications & Agents](../../tracks/T4-applications-agents.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [Knowledge Applications](../../tracks/T4-applications-agents/T4.2-knowledge-applications.md#tech-knowledge-apps), [Tool Use & Function Calling](../../tracks/T4-applications-agents/T4.3-agent-systems.md#tech-tool-use) | [Lecture 6: Graphs and Tables, PDF 2, 3, 4, 5쪽](https://web.stanford.edu/class/cs224v/lectures_2026/l-agentic.pdf) | L2 원리 설명, 필수 |
| [Long-Horizon Agents](../../tracks/T4-applications-agents/T4.4-advanced-self-improving-agents.md#tech-long-horizon) | [Lecture 10: SLIDERS, PDF 1, 2, 4, 40, 45, 47, 48쪽](https://web.stanford.edu/class/cs224v/lectures_2026/I-sliders.pdf) | L2 원리 설명, 필수 |
| [Retrieval-Augmented Generation](../../tracks/T4-applications-agents/T4.2-knowledge-applications.md#tech-rag) | [Lecture 5: WikiChat, PDF 4, 20, 21, 33쪽](https://web.stanford.edu/class/cs224v/lectures_2026/l-freetext.pdf) | L2 원리 설명, 필수 |
| [Agent State](../../tracks/T4-applications-agents/T4.5-agent-state-memory.md#tech-agent-state), [Structured Output](../../tracks/T4-applications-agents/T4.1-ai-application-engineering.md#tech-structured-output) | [Lecture 9: Task-Oriented Agents, PDF 4, 23, 40쪽](https://web.stanford.edu/class/cs224v/lectures_2026/l-newWorksheet.pdf) | L2 원리 설명, 필수 |
| [Agent Memory](../../tracks/T4-applications-agents/T4.5-agent-state-memory.md#tech-agent-memory) | [11월 16일 Agent Context Management, PDF 50~54쪽과 62~66쪽](https://web.stanford.edu/class/cs224v/lectures_2026/I-context.pdf#page=50) | L2 원리 설명 (강의 슬라이드) |

**[T1 Data & Knowledge](../../tracks/T1-data-knowledge.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [Knowledge Graphs](../../tracks/T1-data-knowledge/T1.4-knowledge-representation-querying.md#tech-knowledge-graphs) | [Lecture 6: Graphs and Tables, PDF 2, 3, 4, 5쪽](https://web.stanford.edu/class/cs224v/lectures_2026/l-agentic.pdf) | L2 원리 설명, 필수 |

### 설명과 실습으로 이어가기

- [구조 지식과 지식 그래프](../../tracks/T1-data-knowledge/T1.4-knowledge-representation-querying.md#content-knowledge-graphs)
- [모델 API, 문맥과 구조화 출력](../../tracks/T4-applications-agents/T4.1-ai-application-engineering.md#content-api-context)
- [검색 근거와 RAG 응답](../../tracks/T4-applications-agents/T4.2-knowledge-applications.md#content-rag)
- [Tool Use와 MCP 연동](../../tracks/T4-applications-agents/T4.3-agent-systems.md#content-tools-mcp)
- [에이전트 상태와 장기 메모리](../../tracks/T4-applications-agents/T4.5-agent-state-memory.md#content-memory)
- [Planning과 장기 과업](../../tracks/T4-applications-agents/T4.4-advanced-self-improving-agents.md#content-planning)

<a id="offering-stanford-cs329a-2025-autumn"></a>

## CS 329A: Self Improving AI Agents

**자료 학기**: 2025 가을 (2025-2026)

**교수자**: Aakanksha Chowdhery, Azalia Mirhoseini

[강의 소개와 Syllabus](https://cs329a.stanford.edu/)

**함께 공부할 분야**: [T4 Applications & Agents](../../tracks/T4-applications-agents.md), [T5 Evaluation & Trust](../../tracks/T5-evaluation-trust.md)

### 선수지식

필요한 배경: CS224N or CS229S; Python; LLM APIs

### 과제와 평가

과제 3개와 독창적 연구 프로젝트가 있습니다. 과제별 상세 채점 기준은 이 안내에서 제공하지 않습니다.

### Syllabus에서 함께 볼 내용과 자료

**[T4 Applications & Agents](../../tracks/T4-applications-agents.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [Self-Improving Agents](../../tracks/T4-applications-agents/T4.8-agent-optimization.md#tech-self-improving-agents) | [Schedule / Homework Assignments / Research Projects](https://cs329a.stanford.edu/) (이 자료는 L1 소개)<br>[AI Scientist workflow; 2025-10-13 reading, PDF 1, 2, 3, 4쪽](https://arxiv.org/pdf/2408.06292v1) | L2 원리 설명, 필수 |
| [Planning & Reasoning](../../tracks/T4-applications-agents/T4.3-agent-systems.md#tech-planning) | [Schedule / Homework Assignments / Research Projects](https://cs329a.stanford.edu/) (이 자료는 L1 소개)<br>[LATS method and Algorithm 1; 2025-10-06 reading, PDF 2, 4, 15쪽](https://arxiv.org/pdf/2310.04406) | L2 원리 설명, 필수 |
| [Coding Agent Engineering](../../tracks/T4-applications-agents/T4.7-coding-computer-use-agents.md#tech-coding-agents) | [Schedule / Homework Assignments / Research Projects](https://cs329a.stanford.edu/) | L1 소개, 필수 |
| [Agent Memory](../../tracks/T4-applications-agents/T4.5-agent-state-memory.md#tech-agent-memory) | [Schedule / Homework Assignments / Research Projects](https://cs329a.stanford.edu/) (이 자료는 L1 소개)<br>[MemGPT architecture; 2025-11-07 reading, PDF 1, 2, 3, 4쪽](https://arxiv.org/pdf/2310.08560) | L2 원리 설명, 필수 |

**[T5 Evaluation & Trust](../../tracks/T5-evaluation-trust.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [Agent Evaluation](../../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-agent-evaluation) | [Schedule / Homework Assignments / Research Projects](https://cs329a.stanford.edu/) | L1 소개, 필수 |

### 설명과 실습으로 이어가기

- [에이전트 상태와 장기 메모리](../../tracks/T4-applications-agents/T4.5-agent-state-memory.md#content-memory)
- [Planning과 장기 과업](../../tracks/T4-applications-agents/T4.4-advanced-self-improving-agents.md#content-planning)
- [Coding Agent 구현과 자기 개선](../../tracks/T4-applications-agents/T4.8-agent-optimization.md#content-self-improving)
- [에이전트 평가와 실패 분석](../../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#content-agent-evaluation)

<a id="offering-stanford-cs321m-2026-spring"></a>

## CS 321M: AI Measurement Science

**자료 학기**: 2026 봄 (2025-2026)

**교수자**: Sanmi Koyejo

[강의 소개와 Syllabus](https://aims.stanford.edu/cs321m)

**함께 공부할 분야**: [T5 Evaluation & Trust](../../tracks/T5-evaluation-trust.md)

### 선수지식

필요한 배경: ML; probability/statistics; linear algebra/calculus; Python

### 과제와 평가

타당성 분석 과제와 예측 평가 경진대회, 별도의 기말 프로젝트가 있습니다.

### Syllabus에서 함께 볼 내용과 자료

**[T5 Evaluation & Trust](../../tracks/T5-evaluation-trust.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [Measurement Validity](../../tracks/T5-evaluation-trust/T5.1-measurement-science.md#tech-measurement-validity), [Evaluation Methodology](../../tracks/T5-evaluation-trust/T5.1-measurement-science.md#tech-evaluation-methodology) | [Validity Analysis, sections 2–4, PDF 1, 2, 3, 4, 5쪽](https://drive.google.com/file/d/1AhbuZ8I8jB8a3B1j_jB69sCkTvRLBitK/view) | L3 구현 요구, 필수 |
| [Predictive Measurement Models](../../tracks/T5-evaluation-trust/T5.1-measurement-science.md#tech-predictive-evaluation) | [Competition sections 1–3, Grading 3.1, PDF 1, 2, 3, 4, 5쪽](https://drive.google.com/file/d/1u-DZASH-PyuGUOolwFVjR8IFGBI1cWRR/view) | L3 구현 요구, 필수 |
| [Statistical Reliability](../../tracks/T5-evaluation-trust/T5.1-measurement-science.md#tech-statistical-reliability), [Benchmark Design](../../tracks/T5-evaluation-trust/T5.1-measurement-science.md#tech-benchmark-design) | [Course structure / Lecture materials](https://aims.stanford.edu/cs321m) | L1 소개, 필수 |
| [Human Evaluation](../../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-human-evaluation) | [Validity Analysis, sections 2–4, PDF 1, 2, 3, 4, 5쪽](https://drive.google.com/file/d/1AhbuZ8I8jB8a3B1j_jB69sCkTvRLBitK/view) | L2 원리 설명, 필수 |

### 설명과 실습으로 이어가기

- [평가 목적, Benchmark와 측정 타당성](../../tracks/T5-evaluation-trust/T5.1-measurement-science.md#content-validity)
- [평가 결과의 예측 모델](../../tracks/T5-evaluation-trust/T5.1-measurement-science.md#content-predictive-measurement)
- [모델 평가, LLM Judge와 사람의 판정](../../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#content-judging)
- [신뢰도, 분포 변화와 지속 평가](../../tracks/T5-evaluation-trust/T5.1-measurement-science.md#content-reliability)

<a id="offering-stanford-stats357-2026-spring"></a>

## STATS 357: Reliability and Validity in Artificial Intelligence

**자료 학기**: 2026 봄 (2025-2026)

**교수자**: Tijana Zrnic

[강의 소개와 Syllabus](https://tijana-zrnic.github.io/stats357/)

**함께 공부할 분야**: [T5 Evaluation & Trust](../../tracks/T5-evaluation-trust.md)

### 선수지식

권장: probability; statistics; optimization; Python

### 과제와 평가

수학과 코딩을 포함한 과제 4개와 기말 프로젝트가 있습니다. 과제는 Canvas에서 배포됩니다.

### Syllabus에서 함께 볼 내용과 자료

**[T5 Evaluation & Trust](../../tracks/T5-evaluation-trust.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [Model Evaluation](../../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-model-evaluation), [Statistical Reliability](../../tracks/T5-evaluation-trust/T5.1-measurement-science.md#tech-statistical-reliability) | [Syllabus / Logistics](https://tijana-zrnic.github.io/stats357/) (이 자료는 L1 소개)<br>[Sections 2–4; course reading [2], PDF 2, 3, 11, 12, 13쪽](https://arxiv.org/pdf/2104.00673) | L2 원리 설명, 필수 |
| [Measurement Validity](../../tracks/T5-evaluation-trust/T5.1-measurement-science.md#tech-measurement-validity) | [Syllabus / Logistics](https://tijana-zrnic.github.io/stats357/) (이 자료는 L1 소개)<br>[Validity-centered framework; course reading [6], PDF 4, 6, 9, 10, 12쪽](https://arxiv.org/pdf/2505.10573) | L2 원리 설명, 필수 |
| [Distribution Shift & Robustness](../../tracks/T5-evaluation-trust/T5.3-safety-security-trust.md#tech-distribution-shift) | [Syllabus / Logistics](https://tijana-zrnic.github.io/stats357/) (이 자료는 L1 소개)<br>[Adaptive Conformal Inference; course reading [12], PDF 1, 2, 3, 4쪽](https://arxiv.org/pdf/2106.00170) | L2 원리 설명, 필수 |

### 설명과 실습으로 이어가기

- [평가 목적, Benchmark와 측정 타당성](../../tracks/T5-evaluation-trust/T5.1-measurement-science.md#content-validity)
- [모델 평가, LLM Judge와 사람의 판정](../../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#content-judging)
- [신뢰도, 분포 변화와 지속 평가](../../tracks/T5-evaluation-trust/T5.1-measurement-science.md#content-reliability)

<a id="offering-stanford-mse203-2026-autumn"></a>

## MS&E 203: Building and Evaluating AI Products

**자료 학기**: 2026 가을 (2026-2027)

**교수자**: Emrani, D., Nahass, P., Udell, M.

[강의 소개](https://www.msande203.com/) / [Syllabus와 강의계획](https://www.msande203.com/syllabus/) / [프로젝트 안내](https://www.msande203.com/project/)

**함께 공부할 분야**: [T6 AI Product & Transformation](../../tracks/T6-product-transformation.md), [T5 Evaluation & Trust](../../tracks/T5-evaluation-trust.md), [T4 Applications & Agents](../../tracks/T4-applications-agents.md)

### 선수지식

필요한 배경: CS106A (동등한 배경 가능)

권장: probability/statistics

### 과제와 평가

Discovery Brief와 작동하는 프로토타입을 만들고 프로젝트 단계별 검토를 거칩니다. 평가 근거와 출시 여부 판단을 연결합니다.

### Syllabus에서 함께 볼 내용과 자료

**[T6 AI Product & Transformation](../../tracks/T6-product-transformation.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [AI Opportunity Discovery](../../tracks/T6-product-transformation/T6.1-opportunity-discovery.md#tech-opportunity-discovery), [Problem Definition](../../tracks/T6-product-transformation/T6.1-opportunity-discovery.md#tech-problem-definition), [User Research](../../tracks/T6-product-transformation/T6.1-opportunity-discovery.md#tech-user-research), [AI Product Engineering & Prototyping](../../tracks/T6-product-transformation/T6.2-ai-product-development.md#tech-product-engineering) | [Weeks 2, 4 deliverables](https://www.msande203.com/syllabus/) | L3 구현 요구, 필수 |
| [Product Evaluation](../../tracks/T6-product-transformation/T6.2-ai-product-development.md#tech-product-evaluation) | [Project gates](https://www.msande203.com/project/) | L3 구현 요구, 필수 |

**[T5 Evaluation & Trust](../../tracks/T5-evaluation-trust.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [LLM-as-a-Judge](../../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-llm-judge) | [Exercises 1–3](https://www.msande203.com/evals/) | L3 구현 요구, 필수 |
| [Benchmark Design](../../tracks/T5-evaluation-trust/T5.1-measurement-science.md#tech-benchmark-design) | [Eval workflow card, steps 1–6, PDF 1, 2쪽](https://www.msande203.com/assets/lecture-03/eval-workflow-card.pdf) | L3 구현 요구, 필수 |
| [Evaluation Methodology](../../tracks/T5-evaluation-trust/T5.1-measurement-science.md#tech-evaluation-methodology) | [Eval workflow card, steps 1–6, PDF 1, 2쪽](https://www.msande203.com/assets/lecture-03/eval-workflow-card.pdf)<br>[Exercise 1: evidence comparison](https://www.msande203.com/evals/coding-productivity/) | L3 구현 요구, 필수 |
| [Human Evaluation](../../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-human-evaluation), [Continuous Evaluation](../../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#tech-continuous-evaluation) | [Eval workflow card, steps 1–6, PDF 1, 2쪽](https://www.msande203.com/assets/lecture-03/eval-workflow-card.pdf) | L2 원리 설명, 필수 |

**[T4 Applications & Agents](../../tracks/T4-applications-agents.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [LLM API Integration](../../tracks/T4-applications-agents/T4.1-ai-application-engineering.md#tech-llm-api) | [Onboarding Module 2](https://www.msande203.com/syllabus/) | L3 구현 요구, 조건부 또는 면제 가능 |

### 설명과 실습으로 이어가기

- [모델 API, 문맥과 구조화 출력](../../tracks/T4-applications-agents/T4.1-ai-application-engineering.md#content-api-context)
- [평가 목적, Benchmark와 측정 타당성](../../tracks/T5-evaluation-trust/T5.1-measurement-science.md#content-validity)
- [모델 평가, LLM Judge와 사람의 판정](../../tracks/T5-evaluation-trust/T5.2-evaluation-engineering.md#content-judging)
- [신뢰도, 분포 변화와 지속 평가](../../tracks/T5-evaluation-trust/T5.1-measurement-science.md#content-reliability)
- [문제 발견과 사용자 조사](../../tracks/T6-product-transformation/T6.1-opportunity-discovery.md#content-discovery)
- [프로토타입, 제품 효과와 출시 판단](../../tracks/T6-product-transformation/T6.2-ai-product-development.md#content-product)
- [업무 도입, 승인과 비용](../../tracks/T6-product-transformation/T6.3-transformation-economics.md#content-workflow-adoption)

<a id="offering-stanford-cs146s-2026-autumn"></a>

## CS 146S: The Modern Software Developer

**자료 학기**: 2026 가을 (2026-2027)

**교수자**: Daita, V., Eric, M., Hua, T.

[강의 소개와 Syllabus](https://themodernsoftware.dev/)

**함께 공부할 분야**: [F2 Modern Software Engineering](../../foundations/F2-software-engineering.md), [T4 Applications & Agents](../../tracks/T4-applications-agents.md)

### 선수지식

필요한 배경: CS111; CS161

권장: CS221; CS229

### 과제와 평가

주차별 실습과 프로젝트로 AI 도구를 활용한 개발을 다룹니다. 아래에서는 이 로드맵의 주제와 연결한 개별 과제를 볼 수 있습니다.

### Syllabus에서 함께 볼 내용과 자료

**[F2 Modern Software Engineering](../../foundations/F2-software-engineering.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [Development Context & Repository Readiness](../../foundations/F2-software-engineering/F2.5-agent-assisted-coding.md#tech-agent-context-dev) | [Week 4 Parts I–III](https://github.com/mihail911/modern-software-dev-assignments/blob/df18839a8174ca57edad89c03948bd295459c9c0/week4/assignment.md)<br>[Parts I–V](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week1/assignment.md) | L3 구현 요구, 필수 |
| [Agent-Assisted Coding](../../foundations/F2-software-engineering/F2.5-agent-assisted-coding.md#tech-coding-agent-use) | [Parts I–V](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week1/assignment.md) | L3 구현 요구, 필수 |
| [Authentication & OAuth Integration](../../foundations/F2-software-engineering/F2.2-software-architecture-design.md#tech-oauth-identity) | [Parts I–IV](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week2/assignment.md) | L3 구현 요구, 필수 |
| [Reusable Agent Skills](../../foundations/F2-software-engineering/F2.4-ai-native-development.md#tech-agent-skills) | [Parts I–III](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week3/assignment.md) | L3 구현 요구, 필수 |
| [AI-Native Development](../../foundations/F2-software-engineering/F2.4-ai-native-development.md#tech-ai-native-workflow) | [Week 4 Parts I–III](https://github.com/mihail911/modern-software-dev-assignments/blob/df18839a8174ca57edad89c03948bd295459c9c0/week4/assignment.md)<br>[Parts I–III](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week3/assignment.md) | L3 구현 요구, 필수 |
| [Software Architecture & Design](../../foundations/F2-software-engineering/F2.2-software-architecture-design.md#tech-architecture) | [Week 4 Parts I–III](https://github.com/mihail911/modern-software-dev-assignments/blob/df18839a8174ca57edad89c03948bd295459c9c0/week4/assignment.md) | L2 원리 설명, 필수 |
| [Software Factory & Engineering Loops](../../foundations/F2-software-engineering/F2.9-software-factory-engineering-loops.md#tech-engineering-loops) | [Week 5 Parts I–II](https://github.com/mihail911/modern-software-dev-assignments/blob/df18839a8174ca57edad89c03948bd295459c9c0/week5/assignment.md) | L2 원리 설명, 필수 |

**[T4 Applications & Agents](../../tracks/T4-applications-agents.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [Model Context Protocol Integration](../../tracks/T4-applications-agents/T4.3-agent-systems.md#tech-mcp) | [Parts I–IV](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week2/assignment.md) | L3 구현 요구, 필수 |

### 설명과 실습으로 이어가기

- [Coding Agent의 문맥과 재사용 절차](../../foundations/F2-software-engineering/F2.5-agent-assisted-coding.md#content-coding-context)
- [상태, 보안과 배포 결과 검증](../../foundations/F2-software-engineering/F2.6-testing-verification.md#content-verification-delivery)
- [Tool Use와 MCP 연동](../../tracks/T4-applications-agents/T4.3-agent-systems.md#content-tools-mcp)
- [업무 도입, 승인과 비용](../../tracks/T6-product-transformation/T6.3-transformation-economics.md#content-workflow-adoption)

<a id="offering-stanford-cs193v-2026-autumn"></a>

## CS 193V: Effective Vibecoding

**자료 학기**: 2026 가을 (2026-2027)

**교수자**: Schwarz, K.

[강의 소개](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/) / [Syllabus와 강의계획](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/syllabus)

**함께 공부할 분야**: [F2 Modern Software Engineering](../../foundations/F2-software-engineering.md), [T6 AI Product & Transformation](../../tracks/T6-product-transformation.md), [T5 Evaluation & Trust](../../tracks/T5-evaluation-trust.md)

### 선수지식

필요한 배경: CS106A (동등한 배경 가능)

### 과제와 평가

AI 도구로 소프트웨어를 만들고 버그 보고서와 검증 결과를 제출합니다. 독립적인 코드 읽기와 작성을 수료 조건으로 요구하지 않습니다.

### Syllabus에서 함께 볼 내용과 자료

**[F2 Modern Software Engineering](../../foundations/F2-software-engineering.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [Agent-Assisted Coding](../../foundations/F2-software-engineering/F2.5-agent-assisted-coding.md#tech-coding-agent-use) | [Steps 2–3](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a2/) | L3 구현 요구, 필수 |
| [Requirements Engineering](../../foundations/F2-software-engineering/F2.3-requirements-engineering-specification.md#tech-requirements) | [Steps 2–3](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a2/)<br>[A4 Steps 2–6](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/)<br>[A5 Steps 2–6](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a5/) | L3 구현 요구, 필수 |
| [Testing & Verification](../../foundations/F2-software-engineering/F2.6-testing-verification.md#tech-software-testing) | [Steps 3–7](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a3/) | L3 구현 요구, 필수 |
| [웹 배포와 환경별 설정](../../foundations/F2-software-engineering/F2.8-devops-ci-cd-delivery.md#tech-delivery-operations) | [A8 Steps 2~6](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a8/) | L3 구현 요구, 필수 |
| [비밀값 검사](../../foundations/F2-software-engineering/F2.7-code-review-quality-engineering.md#tech-static-analysis) | [A9 Step 3, Gitleaks 훅 설치와 가상 자격 증명으로 검사](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a9/#step-three-set-up-gitleaks) | L3 구현 요구, 필수 |
| [영속 저장소를 쓰는 웹 기능](../../foundations/F2-software-engineering/F2.2-software-architecture-design.md#tech-state-storage) | [A9 Steps 4~6, Neon 연결과 데이터베이스를 쓰는 기능](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a9/#step-four-sign-up-for-neon) | L3 구현 요구, 필수 |
| [Authentication & OAuth Integration](../../foundations/F2-software-engineering/F2.2-software-architecture-design.md#tech-oauth-identity) | [A10 Steps 3–6](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a10/) | L2 원리 설명, 필수 |

**[T6 AI Product & Transformation](../../tracks/T6-product-transformation.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [User Research](../../tracks/T6-product-transformation/T6.1-opportunity-discovery.md#tech-user-research), [Problem Definition](../../tracks/T6-product-transformation/T6.1-opportunity-discovery.md#tech-problem-definition) | [A4 Steps 2–6](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/) | L3 구현 요구, 필수 |

**[T5 Evaluation & Trust](../../tracks/T5-evaluation-trust.md)**

| 공부할 내용 | 강의자료와 읽을 부분 | 원 강의의 수준과 참여 |
| --- | --- | --- |
| [Privacy Engineering](../../tracks/T5-evaluation-trust/T5.3-safety-security-trust.md#tech-privacy) | [A10 Steps 3–6](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a10/) | L2 원리 설명, 필수 |

### 설명과 실습으로 이어가기

- [요구사항과 AI 개발의 수용 조건](../../foundations/F2-software-engineering/F2.3-requirements-engineering-specification.md#content-specification)
- [Coding Agent의 문맥과 재사용 절차](../../foundations/F2-software-engineering/F2.5-agent-assisted-coding.md#content-coding-context)
- [상태, 보안과 배포 결과 검증](../../foundations/F2-software-engineering/F2.6-testing-verification.md#content-verification-delivery)
- [보안 평가, Prompt Injection과 개인정보](../../tracks/T5-evaluation-trust/T5.3-safety-security-trust.md#content-security)
- [문제 발견과 사용자 조사](../../tracks/T6-product-transformation/T6.1-opportunity-discovery.md#content-discovery)
- [프로토타입, 제품 효과와 출시 판단](../../tracks/T6-product-transformation/T6.2-ai-product-development.md#content-product)
