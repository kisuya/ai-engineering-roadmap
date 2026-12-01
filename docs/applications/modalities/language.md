# Language / NLP

같은 문자열도 어휘와 분할 규칙에 따라 서로 다른 토큰열이 된다. 글자 수, UTF-8 바이트 수, 모델이 처리하는 토큰 수가 언제 달라지는지 확인한다.

## 연결 트랙

| 트랙 | 이 분야에서 쓰는 기술 |
| --- | --- |
| [T2 Models & Training](../../tracks/T2-models-training.md#study-t2-representations) | 바이트와 병합 규칙으로 토큰이 만들어지는 과정을 살펴본다. |
| [T4 Applications & Agents](../../tracks/T4-applications-agents.md#study-t4-context) | 입력 토큰 예산에 맞춰 모델에 넣을 문맥의 길이를 정한다. |

## 원문에서 읽을 부분

Stanford CS336 2026 봄 A1에서 Unicode와 UTF-8을 다룬 뒤, 자주 이웃하는 바이트 쌍을 병합해 BPE 어휘를 만드는 예를 본다. [Assignment 1 v26.0.3, PDF 4~7쪽 2.2~2.4절](https://raw.githubusercontent.com/stanford-cs336/assignment1-basics/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf#page=4)

## 로드맵 실습 | 같은 문자열을 두 어휘로 나누기

1. UTF-8에서 `A`는 1바이트, `가`는 3바이트다. 어휘가 개별 바이트뿐일 때 `A가A`를 쓰는 데 필요한 토큰 수를 구한다. 특수 토큰은 붙이지 않는다.
2. 이제 `가`의 세 바이트를 합친 토큰 하나가 있고 이 토큰을 우선 쓴다고 가정한다. 두 어휘에서 입력 예산 4토큰 안에 문자열 전체가 들어가는지 비교한다.

**확인할 결과** 어휘별 토큰열과 길이. 바이트 어휘에서는 5토큰, 병합 뒤에는 3토큰이다. 실제 모델의 값을 구하려면 그 모델의 토크나이저가 필요하다.

검색한 텍스트와 답변의 인용이 일치하는지 확인하는 방법은 [T4.2 Knowledge Applications](../../tracks/T4-applications-agents/T4.2-knowledge-applications.md#content-rag)에서 다룬다.

<details>
<summary>관련 기술과 더 읽을 자료</summary>

## 기술 개요

- [LLM Fundamentals](../../foundations/F1-ai-computational/F1.3-machine-learning-neural-foundations.md#tech-llm-fundamentals): 토큰 예측, 문맥, 샘플링, 훈련과 활용의 차이를 이해한다.
- [Tokenization](../../tracks/T2-models-training/T2.1-model-architectures.md#tech-tokenization): 원시 입력을 모델의 기호 시퀀스로 변환한다.
- [Embeddings](../../tracks/T2-models-training/T2.1-model-architectures.md#tech-embeddings): 기호와 자료를 연속 벡터로 표현한다.
- [Transformers & Attention](../../tracks/T2-models-training/T2.1-model-architectures.md#tech-transformers): attention 기반 시퀀스 모델을 구성한다.
- [Pretraining](../../tracks/T2-models-training/T2.2-pretraining-optimization.md#tech-pretraining): 대규모 일반 데이터로 모델의 기본 능력을 형성하는 사전훈련을 수행한다.
- [Supervised Fine-Tuning](../../tracks/T2-models-training/T2.3-adaptation-alignment.md#tech-sft): 정답 시연 데이터로 모델 출력을 학습한다.
- [LoRA](../../tracks/T2-models-training/T2.3-adaptation-alignment.md#tech-lora): 저랭크 갱신 행렬을 이용해 모델을 적응시킨다.
- [RLHF](../../tracks/T2-models-training/T2.3-adaptation-alignment.md#tech-rlhf): 선호와 보상 모델을 통해 모델 행동을 조정한다.
- [Direct Preference Optimization](../../tracks/T2-models-training/T2.3-adaptation-alignment.md#tech-dpo): 선호 쌍으로 정책을 직접 최적화한다.
- [Reasoning RL & GRPO](../../tracks/T2-models-training/T2.3-adaptation-alignment.md#tech-rlvr): 검증 가능한 보상을 사용해 추론 정책을 학습한다.
- [Retrieval-Augmented Generation](../../tracks/T4-applications-agents/T4.2-knowledge-applications.md#tech-rag): 검색 근거와 생성을 결합한다.
- [Agentic RAG](../../tracks/T4-applications-agents/T4.2-knowledge-applications.md#tech-agentic-rag): 질의, 검색, 검증을 반복하는 검색 작업을 설계한다.

## 설명과 실습

- [LLM의 동작과 활용의 경계](../../foundations/F1-ai-computational/F1.3-machine-learning-neural-foundations.md#content-llm-foundations): 토큰 예측과 문맥, 샘플링을 이해하고 모델 훈련과 API 활용을 구분한다.
- [토큰화와 임베딩](../../tracks/T2-models-training/T2.1-model-architectures.md#content-representations): 입력을 모델의 기호와 벡터 표현으로 바꾸고 표현 선택의 영향을 확인한다.
- [Attention, Transformer와 모델 구조](../../tracks/T2-models-training/T2.1-model-architectures.md#content-transformer): Attention과 Transformer의 계산 구조를 구현과 모델 구조 설명으로 연결한다.
- [사전훈련과 최적화 실험](../../tracks/T2-models-training/T2.2-pretraining-optimization.md#content-pretraining): 작은 언어 모델의 훈련을 재현하고 손실과 자원 사용, 안정성을 비교한다.
- [미세조정, SFT와 PEFT](../../tracks/T2-models-training/T2.3-adaptation-alignment.md#content-finetuning): 이미 훈련된 모델을 과업에 맞게 조정하고 전체 갱신과 파라미터 효율화 방법을 비교한다.
- [선호 데이터와 모델 정렬](../../tracks/T2-models-training/T2.3-adaptation-alignment.md#content-preference-alignment): 선호와 보상, 정책 최적화가 모델 행동을 바꾸는 방식을 비교한다.
- [검증 가능한 보상과 GRPO](../../tracks/T2-models-training/T2.3-adaptation-alignment.md#content-verifiable-rewards): 정답을 검사할 수 있는 과업에서 보상과 정책 갱신을 구현하고 실패를 분석한다.
- [검색 근거와 RAG 응답](../../tracks/T4-applications-agents/T4.2-knowledge-applications.md#content-rag): 질의와 검색 근거, 생성과 검증을 연결하고 실패를 단계별로 구분한다.

## 기술별 원문 자료

- Transformers & Attention / CS 224N 2026 겨울 / [Assignment 3, part 3; PDF heading Winter 2026, PDF 1, 4, 5, 6쪽](https://web.stanford.edu/class/cs224n/assignments_w26/a3.pdf)
- Tokenization / CS 336 2026 봄 / [Assignment 1 v26.0.3, overview, PDF 1쪽](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf)
- Pretraining / CS 336 2026 봄 / [Assignment 1 v26.0.3, overview, PDF 1쪽](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf)
- Reasoning RL & GRPO / CS 336 2026 봄 / [Assignment 5 v26.0.0, overview / introduction, PDF 1, 2쪽](https://github.com/stanford-cs336/assignment5-alignment/blob/c2734a26308710949fe13226960a1e8cece94b7e/cs336_spring2026_assignment5_alignment.pdf)
- Supervised Fine-Tuning / CS 336 2026 봄 / [A5 supplement v26.0.0 overview; entirely optional; SFT and DPO sections, PDF 1, 2, 4, 5, 6쪽](https://github.com/stanford-cs336/assignment5-alignment/blob/c2734a26308710949fe13226960a1e8cece94b7e/cs336_spring2026_assignment5_supplement_safety_rlhf.pdf)
- LoRA / CME 295 2026 가을 / [Lecture 3: training and adaptation, PDF 11, 12, 42, 43, 53, 54, 55, 70, 71, 87, 88, 128, 129쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf)
- RLHF / CME 295 2026 가을 / [Lecture 3: training and adaptation, PDF 11, 12, 42, 43, 53, 54, 55, 70, 71, 87, 88, 128, 129쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf)
- Direct Preference Optimization / CS 336 2026 봄 / [A5 supplement v26.0.0 overview; entirely optional; SFT and DPO sections, PDF 1, 2, 4, 5, 6쪽](https://github.com/stanford-cs336/assignment5-alignment/blob/c2734a26308710949fe13226960a1e8cece94b7e/cs336_spring2026_assignment5_supplement_safety_rlhf.pdf)
- Retrieval-Augmented Generation / CS 329Z 2026 가을 / [HW1 problems 3–4, PDF 8, 9, 10쪽](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf)
- LLM Fundamentals / CME 295 2026 가을 / [Lecture 3: training and adaptation, PDF 11, 12, 42, 43, 53, 54, 55, 70, 71, 87, 88, 128, 129쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf)
- Embeddings / CS 224N 2026 겨울 / [ZIP student/exploring_word_vectors.ipynb, Parts 1–2](https://web.stanford.edu/class/cs224n/assignments_w26/a1.zip)
- Agentic RAG / CS 329Z 2026 가을 / [HW1 problems 5–7, PDF 11, 12, 13, 14쪽](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf)

## Stanford 참고 강의

- [CS 224N Natural Language Processing with Deep Learning](../../resources/courses/README.md#offering-stanford-cs224n-2026-winter) / 2026 겨울 / [강의계획](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/)

- [CS 336 Language Modeling from Scratch](../../resources/courses/README.md#offering-stanford-cs336-2026-spring) / 2026 봄 / [강의계획](https://cs336.stanford.edu/)

- [CME 295 Transformers and Large Language Models](../../resources/courses/README.md#offering-stanford-cme295-2026-autumn) / 2026 가을 / [강의계획](https://cme295.stanford.edu/syllabus/)

- [CS 349E Efficient ML Inference at Scale](../../resources/courses/README.md#offering-stanford-cs349e-2026-autumn) / 2026 가을 / [강의계획](https://cs349e.github.io/)

- [CS 329Z Engineering AI Agents](../../resources/courses/README.md#offering-stanford-cs329z-2026-autumn) / 2026 가을 / [강의계획](https://cs329z.stanford.edu/)

- [CS 224V Agentic AI](../../resources/courses/README.md#offering-stanford-cs224v-2026-autumn) / 2026 가을 / [강의계획](https://web.stanford.edu/class/cs224v/schedule.html)

- [CS 329A Self Improving AI Agents](../../resources/courses/README.md#offering-stanford-cs329a-2025-autumn) / 2025 가을 / [강의계획](https://cs329a.stanford.edu/)

</details>
