# 모달리티

모달리티는 데이터의 유형과 표현 방식이다. 하나의 도메인에서 여러 모달리티를 함께 사용할 수 있다.

[Language / NLP](#facet-mod-language) / [Vision / Image](#facet-mod-vision) / [Video](#facet-mod-video) / [Speech / Audio](#facet-mod-audio) / [Multimodal](#facet-mod-multimodal) / [Graph / Knowledge](#facet-mod-graph) / [Spatial / Embodied](#facet-mod-spatial)

현재 연결된 학습 주제와 기술별 자료를 모았습니다. 기술의 소속 분야와 구현 선수지식은 기술별 설명에서 확인할 수 있습니다.

<a id="facet-mod-language"></a>

## Language / NLP

- [LLM의 동작과 활용의 경계](../topics/README.md#content-llm-foundations)
- [토큰화와 임베딩](../topics/README.md#content-representations)
- [Attention, Transformer와 모델 구조](../topics/README.md#content-transformer)
- [사전훈련과 최적화 실험](../topics/README.md#content-pretraining)
- [미세조정, SFT와 PEFT](../topics/README.md#content-finetuning)
- [선호 데이터와 모델 정렬](../topics/README.md#content-preference-alignment)
- [검증 가능한 보상과 GRPO](../topics/README.md#content-verifiable-rewards)
- [검색 근거와 RAG 응답](../topics/README.md#content-rag)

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

<a id="facet-mod-vision"></a>

## Vision / Image

- [Diffusion과 Flow Matching](../topics/README.md#content-diffusion-flow)
- [Vision과 멀티모달 모델](../topics/README.md#content-vision-multimodal)

- [Diffusion & Score-Based Models](../topics/TECHNOLOGY_CATALOG.md#tech-diffusion): 노이즈 과정과 역과정으로 데이터를 생성한다.
- [Flow Matching](../topics/TECHNOLOGY_CATALOG.md#tech-flow-matching): 분포를 잇는 velocity field를 학습한다.
- [Vision Models](../topics/TECHNOLOGY_CATALOG.md#tech-vision-models): 이미지 특징, 인식, 생성 구조를 다룬다.

<a id="facet-mod-video"></a>

## Video

- [Diffusion과 Flow Matching](../topics/README.md#content-diffusion-flow)

- [Diffusion & Score-Based Models](../topics/TECHNOLOGY_CATALOG.md#tech-diffusion): 노이즈 과정과 역과정으로 데이터를 생성한다.
- [Flow Matching](../topics/TECHNOLOGY_CATALOG.md#tech-flow-matching): 분포를 잇는 velocity field를 학습한다.

<a id="facet-mod-audio"></a>

## Speech / Audio

- [Speech & Audio Models](../topics/TECHNOLOGY_CATALOG.md#tech-speech-models): 음성과 오디오의 시간적 구조를 모델링한다.

<a id="facet-mod-multimodal"></a>

## Multimodal

- [Vision과 멀티모달 모델](../topics/README.md#content-vision-multimodal)

- [Multimodal Models](../topics/TECHNOLOGY_CATALOG.md#tech-multimodal-models): 서로 다른 입력 유형을 표현하고 정렬해 결합한다.
- [Computer-Use Agents](../topics/TECHNOLOGY_CATALOG.md#tech-computer-use): 시각 정보와 UI 관측을 행동으로 연결한다.

<a id="facet-mod-graph"></a>

## Graph / Knowledge

- [구조 지식과 지식 그래프](../topics/README.md#content-knowledge-graphs)

- [Knowledge Representation](../topics/TECHNOLOGY_CATALOG.md#tech-knowledge-representation): 개체, 관계, 규칙으로 지식을 표현한다.
- [Knowledge Graphs](../topics/TECHNOLOGY_CATALOG.md#tech-knowledge-graphs): 관계형 지식 그래프를 구축하고 질의한다.
- [Graph Neural Networks](../topics/TECHNOLOGY_CATALOG.md#tech-graph-neural-networks): 그래프 구조 위에서 메시지 전달을 학습한다.

<a id="facet-mod-spatial"></a>

## Spatial / Embodied

- [Control & Dynamics](../topics/TECHNOLOGY_CATALOG.md#tech-control-dynamics): 로봇 등 물리 시스템의 동역학과 제어를 모델링한다.

[도메인](../domains/README.md)는 별도의 적용 축이다.

[전체 학습 과정](../CURRICULUM.md) / [전체 지도](../../README.md)
