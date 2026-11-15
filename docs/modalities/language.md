# Language / NLP

텍스트와 언어의 표현 및 처리

[모달리티](../../README.md#modalities)

이 데이터 유형과 연결된 기술을 살펴봅니다. 도메인은 별도의 적용 축입니다.

## 설명과 실습

- [LLM의 동작과 활용의 경계](../topics/README.md#content-llm-foundations): 토큰 예측과 문맥, 샘플링을 이해하고 모델 훈련과 API 활용을 구분한다.
- [토큰화와 임베딩](../topics/README.md#content-representations): 입력을 모델의 기호와 벡터 표현으로 바꾸고 표현 선택의 영향을 확인한다.
- [Attention, Transformer와 모델 구조](../topics/README.md#content-transformer): Attention과 Transformer의 계산 구조를 구현과 모델 구조 설명으로 연결한다.
- [사전훈련과 최적화 실험](../topics/README.md#content-pretraining): 작은 언어 모델의 훈련을 재현하고 손실과 자원 사용, 안정성을 비교한다.
- [미세조정, SFT와 PEFT](../topics/README.md#content-finetuning): 이미 훈련된 모델을 과업에 맞게 조정하고 전체 갱신과 파라미터 효율화 방법을 비교한다.
- [선호 데이터와 모델 정렬](../topics/README.md#content-preference-alignment): 선호와 보상, 정책 최적화가 모델 행동을 바꾸는 방식을 비교한다.
- [검증 가능한 보상과 GRPO](../topics/README.md#content-verifiable-rewards): 정답을 검사할 수 있는 과업에서 보상과 정책 갱신을 구현하고 실패를 분석한다.
- [검색 근거와 RAG 응답](../topics/README.md#content-rag): 질의와 검색 근거, 생성과 검증을 연결하고 실패를 단계별로 구분한다.

## 관련 기술과 원문 자료

각 기술에서 정의와 구현 선수지식, 참고 강의와 원문 자료를 볼 수 있습니다. 이 목록은 적용 분류이며 학습 순서를 뜻하지 않습니다.

- [LLM Fundamentals](../topics/TECHNOLOGY_CATALOG.md#tech-llm-fundamentals): 토큰 예측, 문맥, 샘플링, 훈련과 활용의 차이를 이해한다.
- [Tokenization](../topics/TECHNOLOGY_CATALOG.md#tech-tokenization): 원시 입력을 모델의 기호 시퀀스로 변환한다.
- [Embeddings](../topics/TECHNOLOGY_CATALOG.md#tech-embeddings): 기호와 자료를 연속 벡터로 표현한다.
- [Transformers & Attention](../topics/TECHNOLOGY_CATALOG.md#tech-transformers): attention 기반 시퀀스 모델을 구성한다.
- [Pretraining](../topics/TECHNOLOGY_CATALOG.md#tech-pretraining): 대규모 일반 데이터로 모델의 기본 능력을 형성하는 사전훈련을 수행한다.
- [Supervised Fine-Tuning](../topics/TECHNOLOGY_CATALOG.md#tech-sft): 정답 시연 데이터로 모델 출력을 학습한다.
- [LoRA](../topics/TECHNOLOGY_CATALOG.md#tech-lora): 저랭크 갱신 행렬을 이용해 모델을 적응시킨다.
- [RLHF](../topics/TECHNOLOGY_CATALOG.md#tech-rlhf): 선호와 보상 모델을 통해 모델 행동을 조정한다.
- [Direct Preference Optimization](../topics/TECHNOLOGY_CATALOG.md#tech-dpo): 선호 쌍으로 정책을 직접 최적화한다.
- [Reasoning RL & GRPO](../topics/TECHNOLOGY_CATALOG.md#tech-rlvr): 검증 가능한 보상을 사용해 추론 정책을 학습한다.
- [Retrieval-Augmented Generation](../topics/TECHNOLOGY_CATALOG.md#tech-rag): 검색 근거와 생성을 결합한다.
- [Agentic RAG](../topics/TECHNOLOGY_CATALOG.md#tech-agentic-rag): 질의, 검색, 검증을 반복하는 검색 작업을 설계한다.

## Stanford 참고 강의

- [CS 224N Natural Language Processing with Deep Learning](../courses/README.md#offering-stanford-cs224n-2026-winter) / 2026 겨울

- [CS 336 Language Modeling from Scratch](../courses/README.md#offering-stanford-cs336-2026-spring) / 2026 봄

- [CME 295 Transformers and Large Language Models](../courses/README.md#offering-stanford-cme295-2026-autumn) / 2026 가을

- [CS 349E Efficient ML Inference at Scale](../courses/README.md#offering-stanford-cs349e-2026-autumn) / 2026 가을

- [CS 329Z Engineering AI Agents](../courses/README.md#offering-stanford-cs329z-2026-autumn) / 2026 가을

- [CS 224V Agentic AI](../courses/README.md#offering-stanford-cs224v-2026-autumn) / 2026 가을

- [CS 329A Self Improving AI Agents](../courses/README.md#offering-stanford-cs329a-2025-autumn) / 2025 가을

  Autumn 2025 강의 소개는 Coding Agent, STEM 연구 보조 에이전트와 로보틱스의 자율 시스템을 응용 사례로 명시한다. 도구와 코드, 메모리 및 다단계 추론을 다루고 독립 연구 프로젝트를 수행하지만 특정 도메인의 프로젝트를 모든 수강생에게 요구한다고 명시하지는 않는다. [Course Overview, paragraphs 2–3](https://cs329a.stanford.edu/)

관련 주제와 응용 사례를 읽는 자료입니다. 이 연결이 도메인 전체의 교육이나 모든 수강생의 필수 구현 과제를 뜻하지는 않습니다.

[도메인](../../README.md#domains)에서 다른 적용 축을 살펴볼 수 있습니다.

[이 파트의 전체 구성](../../README.md#modalities) / [전체 지도](../../README.md)
