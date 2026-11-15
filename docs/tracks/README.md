# 전문 분야

여섯 분야에서 공부할 내용을 Step별로 정리했습니다. 각 항목을 열면 관련 기술과 설명, 실습 및 강의자료를 볼 수 있습니다.

[T1 Data & Knowledge](#track-t1) / [T2 Models & Training](#track-t2) / [T3 AI Systems & Inference](#track-t3) / [T4 Applications & Agents](#track-t4) / [T5 Evaluation & Trust](#track-t5) / [T6 AI Product & Transformation](#track-t6)

<a id="track-t1"></a>

## [T1 Data & Knowledge](data-knowledge.md)

AI에 쓸 데이터를 수집하고 품질을 관리하며, 저장과 검색, 지식 표현을 설계한다.

### [Step 1. 데이터 수집과 파이프라인](data-knowledge.md#study-t1-sources)

- [훈련 데이터의 출처와 데이터셋 선택](data-knowledge.md#topic-t1-sources-sources)
- [Common Crawl에서 훈련용 데이터 만들기](data-knowledge.md#topic-t1-sources-crawl)
- [여러 관점에서 지식 수집과 정리하기](data-knowledge.md#topic-t1-sources-curation)
- [데이터 출처와 선택 기준 기록하기](data-knowledge.md#topic-t1-sources-provenance)

### [Step 2. 데이터 품질과 구성](data-knowledge.md#study-t1-quality)

- [데이터 필터링과 품질 기준](data-knowledge.md#topic-t1-quality-filter)
- [문서 중복 제거](data-knowledge.md#topic-t1-quality-dedup)
- [데이터 혼합과 Synthetic Data](data-knowledge.md#topic-t1-quality-mix)
- [정보량에 따른 데이터 선택과 Annotation](data-knowledge.md#topic-t1-quality-selection)

### [Step 3. Agent를 위한 데이터](data-knowledge.md#study-t1-agent-data)

- [Agent Trace, Demonstration과 Feedback](data-knowledge.md#topic-t1-agent-data-traces)
- [최적화 데이터와 평가 데이터 구분](data-knowledge.md#topic-t1-agent-data-purposes)
- [Human-Agent Interaction과 Data Flywheel](data-knowledge.md#topic-t1-agent-data-flywheel)
- [AI-assisted Annotation과 Data Attribution](data-knowledge.md#topic-t1-agent-data-annotation)

### [Step 4. 검색 인덱스와 순위화](data-knowledge.md#study-t1-search)

- [Chunking, Contextual Retrieval과 RAPTOR](data-knowledge.md#topic-t1-search-chunking)
- [BM25와 Dense Passage Retrieval](data-knowledge.md#topic-t1-search-sparse)
- [Vector Search와 HNSW 인덱스](data-knowledge.md#topic-t1-search-vector)
- [Hybrid Search, Reranking과 ColBERT](data-knowledge.md#topic-t1-search-ranking)
- [검색 Recall과 Precision, 제약조건 검색](data-knowledge.md#topic-t1-search-quality)

### [Step 5. 구조 지식과 혼합 데이터](data-knowledge.md#study-t1-structured)

- [Knowledge Base와 Graph Query](data-knowledge.md#topic-t1-structured-graphs)
- [Semantic Parsing과 ReAct 기반 검색](data-knowledge.md#topic-t1-structured-semantics)
- [SMT와 제약조건을 만족하는 검색](data-knowledge.md#topic-t1-structured-constraints)
- [자연어 검색과 SQL을 결합하는 SUQL](data-knowledge.md#topic-t1-structured-hybrid)
- [자동 Schema 구성과 데이터 정합](data-knowledge.md#topic-t1-structured-schema)

[이 분야의 참고 강의와 Syllabus](data-knowledge.md#courses)

<details>
<summary>Stanford 강의 목록</summary>

- [CS 336: Language Modeling from Scratch](../courses/README.md#offering-stanford-cs336-2026-spring), 2026 봄. [Syllabus와 강의계획](https://cs336.stanford.edu/)
- [CS 329Z: Engineering AI Agents](../courses/README.md#offering-stanford-cs329z-2026-autumn), 2026 가을. [Syllabus와 강의계획](https://cs329z.stanford.edu/)
- [CS 224V: Agentic AI](../courses/README.md#offering-stanford-cs224v-2026-autumn), 2026 가을. [Syllabus와 강의계획](https://web.stanford.edu/class/cs224v/schedule.html)

</details>

<a id="track-t2"></a>

## [T2 Models & Training](models-training.md)

모델 구조와 훈련 방법을 설계하고, 사전훈련과 미세조정, 정렬로 성능과 행동을 개선한다.

### [Step 1. 토큰화와 임베딩](models-training.md#study-t2-representations)

- [Unicode, UTF-8과 Byte-level Tokenization](models-training.md#topic-t2-representations-unicode)
- [Subword Tokenization과 BPE](models-training.md#topic-t2-representations-bpe)
- [Vocabulary, Token ID와 인코딩 및 디코딩](models-training.md#topic-t2-representations-vocabulary)
- [Word2vec, GloVe와 Word Embedding](models-training.md#topic-t2-representations-word-vectors)
- [다국어 토큰화와 언어별 토큰 비용](models-training.md#topic-t2-representations-multilingual)

### [Step 2. Attention과 Transformer](models-training.md#study-t2-transformer)

- [Attention Mechanism과 Transformer Architecture](models-training.md#topic-t2-transformer-attention)
- [Transformer Model Family와 구조 선택](models-training.md#topic-t2-transformer-families)
- [MHA, MQA와 GQA](models-training.md#topic-t2-transformer-heads)
- [Position Embedding과 RoPE](models-training.md#topic-t2-transformer-positions)
- [Mixture of Experts와 Attention 대안](models-training.md#topic-t2-transformer-moe)

### [Step 3. Language Model의 생성 과정](models-training.md#study-t2-generation)

- [RNN Language Model과 Transformer 비교](models-training.md#topic-t2-generation-rnn)
- [Temperature와 Sampling Strategy](models-training.md#topic-t2-generation-sampling)
- [Context Length와 생성 제어](models-training.md#topic-t2-generation-context)
- [Autoregressive Model과 Masked Language Model](models-training.md#topic-t2-generation-masked)

### [Step 4. 사전훈련과 최적화](models-training.md#study-t2-pretraining)

- [Language Modeling 목적과 Cross-entropy Loss](models-training.md#topic-t2-pretraining-objective)
- [Optimizer와 훈련 Hyperparameter](models-training.md#topic-t2-pretraining-optimizer)
- [훈련 Loop와 모델 상태 저장](models-training.md#topic-t2-pretraining-loop)
- [Pretraining, Continued Training과 Curriculum](models-training.md#topic-t2-pretraining-lifecycle)

### [Step 5. Scaling Laws와 자원 배분](models-training.md#study-t2-scaling)

- [FLOPs와 Memory 계산](models-training.md#topic-t2-scaling-resources)
- [Scaling Law의 적합과 성능 예측](models-training.md#topic-t2-scaling-laws)
- [모델 크기, 데이터와 계산 예산의 선택](models-training.md#topic-t2-scaling-allocation)

### [Step 6. 미세조정과 PEFT](models-training.md#study-t2-finetuning)

- [Supervised Fine-Tuning과 Instruction Data](models-training.md#topic-t2-finetuning-sft)
- [Parameter-efficient Fine-Tuning](models-training.md#topic-t2-finetuning-peft)
- [LoRA와 효율적인 모델 적응](models-training.md#topic-t2-finetuning-lora)
- [DreamBooth와 이미지 모델의 미세조정](models-training.md#topic-t2-finetuning-vision)

### [Step 7. 선호 데이터와 모델 정렬](models-training.md#study-t2-alignment)

- [RLHF, Reward와 PPO](models-training.md#topic-t2-alignment-rlhf)
- [선호 비교와 Direct Preference Optimization](models-training.md#topic-t2-alignment-dpo)
- [Constitutional AI와 피드백 기반 정렬](models-training.md#topic-t2-alignment-constitution)
- [Reward Hacking과 보상 최적화의 한계](models-training.md#topic-t2-alignment-hacking)

### [Step 8. Reasoning RL과 지식 증류](models-training.md#study-t2-reasoning-distillation)

- [검증 가능한 Reward와 Policy Gradient](models-training.md#topic-t2-reasoning-distillation-reward)
- [GRPO와 RLVR 기반 Reasoning](models-training.md#topic-t2-reasoning-distillation-grpo)
- [Train-time Scaling과 Reasoning RL](models-training.md#topic-t2-reasoning-distillation-scaling-rl)
- [Teacher와 Student Model의 지식 증류](models-training.md#topic-t2-reasoning-distillation-distill)
- [On-policy Distillation](models-training.md#topic-t2-reasoning-distillation-opd)

### [Step 9. Diffusion과 Flow Matching](models-training.md#study-t2-diffusion)

- [DDPM, ELBO와 DDIM Sampling](models-training.md#topic-t2-diffusion-ddpm)
- [Score Matching, Denoising과 SDE](models-training.md#topic-t2-diffusion-score)
- [Conditional Flow Matching과 Rectified Flow](models-training.md#topic-t2-diffusion-flow)
- [Latent Diffusion과 Classifier-free Guidance](models-training.md#topic-t2-diffusion-guidance)
- [Continuous, Discrete와 Masked Diffusion LLM](models-training.md#topic-t2-diffusion-language) (예정 강의 주제)

### [Step 10. Vision과 멀티모달 모델](models-training.md#study-t2-vision)

- [Contrastive Learning, CLIP과 SigLIP](models-training.md#topic-t2-vision-contrastive)
- [U-Net, DiT와 Multimodal DiT](models-training.md#topic-t2-vision-architectures)
- [언어와 이미지의 통합 모델 구조](models-training.md#topic-t2-vision-unified)
- [Image Generation에서 Video Generation으로 확장](models-training.md#topic-t2-vision-video)
- [Vision-Language Model을 이용한 Transcription](models-training.md#topic-t2-vision-transcription)

[이 분야의 참고 강의와 Syllabus](models-training.md#courses)

<details>
<summary>Stanford 강의 목록</summary>

- [CS 224N: Natural Language Processing with Deep Learning](../courses/README.md#offering-stanford-cs224n-2026-winter), 2026 겨울. [Syllabus와 강의계획](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/)
- [CS 336: Language Modeling from Scratch](../courses/README.md#offering-stanford-cs336-2026-spring), 2026 봄. [Syllabus와 강의계획](https://cs336.stanford.edu/)
- [CME 295: Transformers and Large Language Models](../courses/README.md#offering-stanford-cme295-2026-autumn), 2026 가을. [Syllabus와 강의계획](https://cme295.stanford.edu/syllabus/)
- [CME 296: Diffusion and Large Vision Models](../courses/README.md#offering-stanford-cme296-2026-spring), 2026 봄. [Syllabus와 강의계획](https://cme296.stanford.edu/syllabus/)

</details>

<a id="track-t3"></a>

## [T3 AI Systems & Inference](systems-inference.md)

모델의 훈련과 추론을 실행하는 시스템을 구축하고, 성능과 자원 사용, 운영 안정성을 개선한다.

### [Step 1. GPU 계산과 성능 모델](systems-inference.md#study-t3-hardware)

- [GPU와 TPU, Hardware Engine](systems-inference.md#topic-t3-hardware-devices)
- [Arithmetic Intensity와 Roofline 관점](systems-inference.md#topic-t3-hardware-roofline)
- [FLOPs, Memory와 자원 사용량 계산](systems-inference.md#topic-t3-hardware-accounting)
- [Profiling과 Benchmarking](systems-inference.md#topic-t3-hardware-benchmark)

### [Step 2. GPU Kernel과 Attention 최적화](systems-inference.md#study-t3-kernels)

- [Triton과 Kernel Programming](systems-inference.md#topic-t3-kernels-triton)
- [CuTe Layout과 Tensor 배치](systems-inference.md#topic-t3-kernels-layouts)
- [FlashAttention과 IO-aware 계산](systems-inference.md#topic-t3-kernels-flash)
- [Kernel Fusion과 Megakernel](systems-inference.md#topic-t3-kernels-fusion)
- [Agentic Kernel Generation](systems-inference.md#topic-t3-kernels-agents) (예정 강의 주제)

### [Step 3. 분산 훈련과 모델 상태](systems-inference.md#study-t3-distributed)

- [분산 훈련의 Parallelism](systems-inference.md#topic-t3-distributed-parallelism)
- [Sharding과 계산 그래프의 분할](systems-inference.md#topic-t3-distributed-sharding)
- [훈련 Loop와 모델 및 Optimizer 상태 저장](systems-inference.md#topic-t3-distributed-state)

### [Step 4. 모델 서빙과 KV Cache](systems-inference.md#study-t3-serving)

- [Prefill과 Autoregressive Decode](systems-inference.md#topic-t3-serving-prefill)
- [KV Cache와 PagedAttention](systems-inference.md#topic-t3-serving-cache)
- [Distributed Serving과 Disaggregation](systems-inference.md#topic-t3-serving-distributed)
- [동시 요청과 생성 스케줄링](systems-inference.md#topic-t3-serving-scheduling)
- [Latency, Throughput과 Hardware Trade-off](systems-inference.md#topic-t3-serving-tradeoffs)

### [Step 5. Speculative Decoding](systems-inference.md#study-t3-speculative)

- [Draft Model의 후보 생성과 Target 검증](systems-inference.md#topic-t3-speculative-draft)
- [생성 품질과 속도 향상의 조건](systems-inference.md#topic-t3-speculative-tradeoff)

### [Step 6. 양자화와 AI Compiler](systems-inference.md#study-t3-compilers)

- [Quantization의 정밀도와 정확도](systems-inference.md#topic-t3-compilers-quantization)
- [Sparsity와 연산 절감](systems-inference.md#topic-t3-compilers-sparsity)
- [PyTorch 2와 Graph Compilation](systems-inference.md#topic-t3-compilers-frontends)
- [MLIR과 Kernel Generation](systems-inference.md#topic-t3-compilers-lowering)

[이 분야의 참고 강의와 Syllabus](systems-inference.md#courses)

<details>
<summary>Stanford 강의 목록</summary>

- [CS 336: Language Modeling from Scratch](../courses/README.md#offering-stanford-cs336-2026-spring), 2026 봄. [Syllabus와 강의계획](https://cs336.stanford.edu/)
- [CME 295: Transformers and Large Language Models](../courses/README.md#offering-stanford-cme295-2026-autumn), 2026 가을. [Syllabus와 강의계획](https://cme295.stanford.edu/syllabus/)
- [CS 349E: Efficient ML Inference at Scale](../courses/README.md#offering-stanford-cs349e-2026-autumn), 2026 가을. [Syllabus와 강의계획](https://cs349e.github.io/)

</details>

<a id="track-t4"></a>

## [T4 Applications & Agents](applications-agents.md)

모델과 데이터, 도구를 결합해 AI 애플리케이션과 에이전트를 구현한다.

### [Step 1. 모델 API와 입출력](applications-agents.md#study-t4-api)

- [LLM API 호출과 모델 응답](applications-agents.md#topic-t4-api-api)
- [Decoding Strategy와 생성 파라미터](applications-agents.md#topic-t4-api-sampling)
- [Structured Output과 Constrained Decoding](applications-agents.md#topic-t4-api-structured)
- [앱의 입력, 모델 출력과 처리 경계](applications-agents.md#topic-t4-api-contract)

### [Step 2. Prompt와 Context Engineering](applications-agents.md#study-t4-context)

- [Prompt와 Few-shot Demonstration](applications-agents.md#topic-t4-context-prompt)
- [Context Length와 Context Engineering](applications-agents.md#topic-t4-context-context)
- [Context Compaction, Masking과 Isolation](applications-agents.md#topic-t4-context-compaction)
- [Skills와 Plugin으로 문맥과 절차 확장](applications-agents.md#topic-t4-context-skills)

### [Step 3. RAG와 지식 응용](applications-agents.md#study-t4-rag)

- [검색, 생성과 검증을 연결하는 RAG Pipeline](applications-agents.md#topic-t4-rag-pipeline)
- [출처에 근거한 응답과 Hallucination 점검](applications-agents.md#topic-t4-rag-grounding)
- [Self-RAG와 검색을 수행하는 Agent](applications-agents.md#topic-t4-rag-agentic)
- [구조 및 비구조 지식을 사용하는 앱](applications-agents.md#topic-t4-rag-hybrid)

### [Step 4. Tool Use와 MCP](applications-agents.md#study-t4-tools)

- [Tool Definition, REST와 Function Calling](applications-agents.md#topic-t4-tools-function-calling)
- [MCP의 Server, Client, Tool과 Transport](applications-agents.md#topic-t4-tools-mcp)
- [여러 API 중 도구를 선택하는 방법](applications-agents.md#topic-t4-tools-selection)
- [Tool Use의 실패 유형과 평가](applications-agents.md#topic-t4-tools-failures)

### [Step 5. Agent Harness와 실행 제어](applications-agents.md#study-t4-harness)

- [Workflow와 Agent, Agent Loop](applications-agents.md#topic-t4-harness-workflow)
- [ReAct, Reflexion, CodeAct와 ReWOO](applications-agents.md#topic-t4-harness-patterns)
- [DSPy, LangGraph와 Durable Orchestration](applications-agents.md#topic-t4-harness-frameworks)
- [Human-in-the-Loop와 승인 경계](applications-agents.md#topic-t4-harness-approval)

### [Step 6. 상태와 Agent Memory](applications-agents.md#study-t4-memory)

- [대화 상태, Event Log와 Task State](applications-agents.md#topic-t4-memory-state)
- [Working, Episodic, Semantic과 Procedural Memory](applications-agents.md#topic-t4-memory-types)
- [MemGPT와 계층형 Memory](applications-agents.md#topic-t4-memory-hierarchy)
- [Skill Library, 기억 통합과 Memory Maintenance](applications-agents.md#topic-t4-memory-maintenance)
- [장기 Context Management와 외부 저장](applications-agents.md#topic-t4-memory-long-context) (예정 강의 주제)

### [Step 7. Planning과 장기 과업](applications-agents.md#study-t4-planning)

- [Multi-step Reasoning과 작업 분해](applications-agents.md#topic-t4-planning-planning)
- [Tree Search와 계획 및 실행의 결합](applications-agents.md#topic-t4-planning-search)
- [Agentic Data-driven Research](applications-agents.md#topic-t4-planning-research)
- [긴 문서의 Schema 구성과 정보 정합](applications-agents.md#topic-t4-planning-long-horizon)
- [장기 과업의 완료 조건과 평가](applications-agents.md#topic-t4-planning-completion)

### [Step 8. Coding Agent와 자기 개선](applications-agents.md#study-t4-coding)

- [Coding Agent의 도구와 실행 구조](applications-agents.md#topic-t4-coding-architecture)
- [실행 결과와 Verifier를 이용한 피드백](applications-agents.md#topic-t4-coding-feedback)
- [Search와 Test-time Compute를 통한 코드 개선](applications-agents.md#topic-t4-coding-search)
- [Agent의 자동 설계와 Open-ended Evolution](applications-agents.md#topic-t4-coding-evolution)
- [멀티모달 Agent와 자율 시스템의 응용](applications-agents.md#topic-t4-coding-autonomy)

### [Step 9. Multi-agent와 협업](applications-agents.md#study-t4-multi-agent)

- [Single-agent와 Multi-agent의 선택](applications-agents.md#topic-t4-multi-agent-selection)
- [Orchestrator, Swarm과 Hybrid 구조](applications-agents.md#topic-t4-multi-agent-patterns)
- [Handoff, Message Board와 A2A](applications-agents.md#topic-t4-multi-agent-communication)
- [Task Ledger, Shared Memory와 Worktree 격리](applications-agents.md#topic-t4-multi-agent-coordination)
- [Multi-agent 시스템의 실패 유형](applications-agents.md#topic-t4-multi-agent-failures)

### [Step 10. Agent Optimization과 Personal Agent](applications-agents.md#study-t4-optimization)

- [MIPROv2, OPRO, TextGrad와 GEPA](applications-agents.md#topic-t4-optimization-prompts)
- [Agent Rollout을 이용한 SFT, RL과 Distillation](applications-agents.md#topic-t4-optimization-weights)
- [Prompt 최적화와 Weight 최적화의 선택](applications-agents.md#topic-t4-optimization-choice)
- [Proactive Agent, User Model과 Next Action Prediction](applications-agents.md#topic-t4-optimization-personal) (예정 강의 주제)

[이 분야의 참고 강의와 Syllabus](applications-agents.md#courses)

<details>
<summary>Stanford 강의 목록</summary>

- [CS 224N: Natural Language Processing with Deep Learning](../courses/README.md#offering-stanford-cs224n-2026-winter), 2026 겨울. [Syllabus와 강의계획](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/)
- [CS 336: Language Modeling from Scratch](../courses/README.md#offering-stanford-cs336-2026-spring), 2026 봄. [Syllabus와 강의계획](https://cs336.stanford.edu/)
- [CME 295: Transformers and Large Language Models](../courses/README.md#offering-stanford-cme295-2026-autumn), 2026 가을. [Syllabus와 강의계획](https://cme295.stanford.edu/syllabus/)
- [CS 329Z: Engineering AI Agents](../courses/README.md#offering-stanford-cs329z-2026-autumn), 2026 가을. [Syllabus와 강의계획](https://cs329z.stanford.edu/)
- [CS 224V: Agentic AI](../courses/README.md#offering-stanford-cs224v-2026-autumn), 2026 가을. [Syllabus와 강의계획](https://web.stanford.edu/class/cs224v/schedule.html)
- [CS 329A: Self Improving AI Agents](../courses/README.md#offering-stanford-cs329a-2025-autumn), 2025 가을. [Syllabus와 강의계획](https://cs329a.stanford.edu/)
- [MS&E 203: Building and Evaluating AI Products](../courses/README.md#offering-stanford-mse203-2026-autumn), 2026 가을. [Syllabus와 강의계획](https://www.msande203.com/syllabus/)
- [CS 146S: The Modern Software Developer](../courses/README.md#offering-stanford-cs146s-2026-autumn), 2026 가을. [Syllabus와 강의계획](https://themodernsoftware.dev/)

</details>

<a id="track-t5"></a>

## [T5 Evaluation & Trust](evaluation-trust.md)

모델과 에이전트의 성능, 안전성, 보안과 영향을 평가하는 방법을 설계하고 검증한다.

### [Step 1. 평가 목적과 측정 타당성](evaluation-trust.md#study-t5-validity)

- [측정 대상의 정의와 Operationalization](evaluation-trust.md#topic-t5-validity-constructs)
- [Internal, External과 Construct Validity](evaluation-trust.md#topic-t5-validity-dimensions)
- [평가 결과를 근거로 한 주장의 검토](evaluation-trust.md#topic-t5-validity-claims)
- [Leaderboard와 평가의 Incentive](evaluation-trust.md#topic-t5-validity-incentives)

### [Step 2. Benchmark와 평가 설계](evaluation-trust.md#study-t5-benchmarks)

- [Holdout과 데이터 분할](evaluation-trust.md#topic-t5-benchmarks-splits)
- [Benchmark Contamination과 Selection Bias](evaluation-trust.md#topic-t5-benchmarks-contamination)
- [Reward Hacking과 지표 과최적화](evaluation-trust.md#topic-t5-benchmarks-overoptimization)
- [Task Construction과 Sampling Strategy](evaluation-trust.md#topic-t5-benchmarks-tasks)

### [Step 3. 예측 기반 평가 모델](evaluation-trust.md#study-t5-predictive)

- [Rasch, 2PL/3PL과 Item Response Model](evaluation-trust.md#topic-t5-predictive-irt)
- [Bradley-Terry와 Factor Model](evaluation-trust.md#topic-t5-predictive-pairwise)
- [MLE, EM과 Bayesian Inference](evaluation-trust.md#topic-t5-predictive-inference)
- [Sparse, Low-rank와 Cold-start 예측](evaluation-trust.md#topic-t5-predictive-sparse)
- [Active Learning과 Sample-efficient Measurement](evaluation-trust.md#topic-t5-predictive-efficiency)

### [Step 4. 모델 평가와 LLM-as-a-Judge](evaluation-trust.md#study-t5-judging)

- [규칙 기반 평가, LLM Judge와 사람의 판정](evaluation-trust.md#topic-t5-judging-graders)
- [Pointwise와 Pairwise 평가](evaluation-trust.md#topic-t5-judging-comparisons)
- [Judge Prompt의 편향과 한계](evaluation-trust.md#topic-t5-judging-bias)
- [FID, CLIPScore, PSNR와 멀티모달 Judge](evaluation-trust.md#topic-t5-judging-vision)
- [Human Rating과 Elo](evaluation-trust.md#topic-t5-judging-ratings)

### [Step 5. Agent 평가와 실패 분석](evaluation-trust.md#study-t5-agent-eval)

- [Request, Environment, Stopping Criteria와 Scorer](evaluation-trust.md#topic-t5-agent-eval-tuple)
- [pass@k, pass^k와 비결정적 실행](evaluation-trust.md#topic-t5-agent-eval-variance)
- [Multi-turn Evaluation과 User Simulation](evaluation-trust.md#topic-t5-agent-eval-simulation)
- [Sim-to-real Gap과 실제 사용자 결과 비교](evaluation-trust.md#topic-t5-agent-eval-gap)
- [Agent 실패 유형과 시스템 원인 분석](evaluation-trust.md#topic-t5-agent-eval-failure)

### [Step 6. 통계적 신뢰도와 분포 변화](evaluation-trust.md#study-t5-reliability)

- [Cross-validation과 Bootstrap](evaluation-trust.md#topic-t5-reliability-resampling)
- [Measurement Noise와 Generalizability Theory](evaluation-trust.md#topic-t5-reliability-noise)
- [Distribution Shift와 Conformal Prediction](evaluation-trust.md#topic-t5-reliability-shift)
- [Calibration, Multicalibration과 Multiaccuracy](evaluation-trust.md#topic-t5-reliability-calibration)
- [Prediction-powered Inference](evaluation-trust.md#topic-t5-reliability-ppi)

### [Step 7. 보안 평가와 개인정보](evaluation-trust.md#study-t5-safety)

- [Prompt Injection과 Agent의 공격 표면](evaluation-trust.md#topic-t5-safety-injection)
- [도구 접근과 개인정보 유출 위험](evaluation-trust.md#topic-t5-safety-privacy) (예정 강의 주제)
- [Red Teaming과 Agentic Safety](evaluation-trust.md#topic-t5-safety-redteam)
- [Sandbox, Permission Model과 Output Guardrail](evaluation-trust.md#topic-t5-safety-guardrails) (예정 강의 주제)

### [Step 8. 해석가능성과 책임 있는 평가](evaluation-trust.md#study-t5-interpretability)

- [Interpretability와 Human-centered AI](evaluation-trust.md#topic-t5-interpretability-interpret)
- [NLP의 사회적 영향과 위험](evaluation-trust.md#topic-t5-interpretability-impacts)
- [AI Measurement와 Governance](evaluation-trust.md#topic-t5-interpretability-governance)
- [Responsible AI와 사용 경계](evaluation-trust.md#topic-t5-interpretability-boundaries)

[이 분야의 참고 강의와 Syllabus](evaluation-trust.md#courses)

<details>
<summary>Stanford 강의 목록</summary>

- [CS 224N: Natural Language Processing with Deep Learning](../courses/README.md#offering-stanford-cs224n-2026-winter), 2026 겨울. [Syllabus와 강의계획](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/)
- [CS 336: Language Modeling from Scratch](../courses/README.md#offering-stanford-cs336-2026-spring), 2026 봄. [Syllabus와 강의계획](https://cs336.stanford.edu/)
- [CME 295: Transformers and Large Language Models](../courses/README.md#offering-stanford-cme295-2026-autumn), 2026 가을. [Syllabus와 강의계획](https://cme295.stanford.edu/syllabus/)
- [CME 296: Diffusion and Large Vision Models](../courses/README.md#offering-stanford-cme296-2026-spring), 2026 봄. [Syllabus와 강의계획](https://cme296.stanford.edu/syllabus/)
- [CS 329Z: Engineering AI Agents](../courses/README.md#offering-stanford-cs329z-2026-autumn), 2026 가을. [Syllabus와 강의계획](https://cs329z.stanford.edu/)
- [CS 329A: Self Improving AI Agents](../courses/README.md#offering-stanford-cs329a-2025-autumn), 2025 가을. [Syllabus와 강의계획](https://cs329a.stanford.edu/)
- [CS 321M: AI Measurement Science](../courses/README.md#offering-stanford-cs321m-2026-spring), 2026 봄. [Syllabus와 강의계획](https://aims.stanford.edu/cs321m)
- [STATS 357: Reliability and Validity in Artificial Intelligence](../courses/README.md#offering-stanford-stats357-2026-spring), 2026 봄. [Syllabus와 강의계획](https://tijana-zrnic.github.io/stats357/)
- [MS&E 203: Building and Evaluating AI Products](../courses/README.md#offering-stanford-mse203-2026-autumn), 2026 가을. [Syllabus와 강의계획](https://www.msande203.com/syllabus/)
- [CS 193V: Effective Vibecoding](../courses/README.md#offering-stanford-cs193v-2026-autumn), 2026 가을. [Syllabus와 강의계획](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/syllabus)

</details>

<a id="track-t6"></a>

## [T6 AI Product & Transformation](product-transformation.md)

사용자 문제를 AI 제품으로 구체화하고, 업무 재설계와 조직 도입, 비용과 효과를 다룬다.

### [Step 1. AI 문제 발견과 적용 판단](product-transformation.md#study-t6-discovery)

- [AI-fit과 확률적 시스템의 Trade-off](product-transformation.md#topic-t6-discovery-fit)
- [사용자 인터뷰와 Jobs-to-be-done](product-transformation.md#topic-t6-discovery-needs)
- [Discovery Brief와 문제 정의](product-transformation.md#topic-t6-discovery-brief)

### [Step 2. 제품 설계와 프로토타입](product-transformation.md#study-t6-prototype)

- [Working Prototype과 기술 선택](product-transformation.md#topic-t6-prototype-prototype)
- [Prompt, Retrieval, Scaffolding과 Fine-tuning의 선택](product-transformation.md#topic-t6-prototype-levers)
- [Human-AI Interaction과 정성적 사용자 경험](product-transformation.md#topic-t6-prototype-interaction)
- [Diary Study와 Synthetic User의 한계](product-transformation.md#topic-t6-prototype-research)

### [Step 3. 제품 효과와 실패 사례](product-transformation.md#study-t6-product-eval)

- [제품의 성공 기준과 Evaluation Dimension](product-transformation.md#topic-t6-product-eval-dimensions)
- [전체 상호작용과 Simulated User 평가](product-transformation.md#topic-t6-product-eval-turns)
- [AI 제품의 실패와 대응 사례](product-transformation.md#topic-t6-product-eval-failure)
- [Voice, Turn-taking과 Cross-modal Grounding](product-transformation.md#topic-t6-product-eval-multimodal) (예정 강의 주제)

### [Step 4. 책임 있는 제품과 출시 판단](product-transformation.md#study-t6-release)

- [위험한 동작, Secret 유출과 Agentic Safety](product-transformation.md#topic-t6-release-safety)
- [Project Gate와 개선 근거 검토](product-transformation.md#topic-t6-release-review)
- [출시 또는 보류 판단과 다음 개선 계획](product-transformation.md#topic-t6-release-ship) (예정 강의 주제)

### [Step 5. AI-native 업무와 조직](product-transformation.md#study-t6-adoption)

- [Background Agent와 업무 흐름의 변화](product-transformation.md#topic-t6-adoption-workflows)
- [Software Factory라는 운영 모델](product-transformation.md#topic-t6-adoption-factory) (예정 강의 주제)
- [AI-native Team과 조직 차원의 도입](product-transformation.md#topic-t6-adoption-adoption) (예정 강의 주제)
- [LLM Gateway, Model Routing과 비용 최적화](product-transformation.md#topic-t6-adoption-cost) (예정 강의 주제)

[이 분야의 참고 강의와 Syllabus](product-transformation.md#courses)

<details>
<summary>Stanford 강의 목록</summary>

- [MS&E 203: Building and Evaluating AI Products](../courses/README.md#offering-stanford-mse203-2026-autumn), 2026 가을. [Syllabus와 강의계획](https://www.msande203.com/syllabus/)
- [CS 193V: Effective Vibecoding](../courses/README.md#offering-stanford-cs193v-2026-autumn), 2026 가을. [Syllabus와 강의계획](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/syllabus)

</details>

[트랙 사이의 기능 연결](../CURRICULUM.md#framework) / [여러 트랙을 조합한 역할별 과정](../pathways/README.md)

[전체 학습 과정](../CURRICULUM.md) / [전체 지도](../../README.md)
