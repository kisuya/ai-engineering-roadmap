# Model Engineer

P4에서는 모델 훈련 실험을 재현하고, P5에서는 독립적으로 세운 개선 가설을 검증한다.

| 구성 | 연결되는 분야 |
| --- | --- |
| 필요한 기반 | [F0 AI Problem Solving & Judgment](../foundations/F0-ai-problem-solving.md), [F1 AI & Computational Foundations](../foundations/F1-ai-computational.md), [F2 Modern Software Engineering](../foundations/F2-software-engineering.md) |
| 핵심 트랙 | [T2 Models & Training](../tracks/T2-models-training.md) |
| 함께 쓰는 분야 | [T1 Data & Knowledge](../tracks/T1-data-knowledge.md), [T3 AI Systems & Inference](../tracks/T3-systems-inference.md), [T5 Evaluation & Trust](../tracks/T5-evaluation-trust.md) |

<a id="completion"></a>

## 수준별 필수 실습과 수료 기준

데이터와 설정, 모델 또는 사람에게 받은 도움을 기록한다. P5는 P4의 재현 조건도 충족해야 한다. 같은 기록을 다시 제출할 필요는 없다.

<a id="finish-p4"></a>

### P4 비교 가능한 모델 훈련 실험 재현하기

**필수 실습**

1. 소형 모델 하나와 작은 데이터셋을 고른다. 훈련 및 평가 분할을 저장하고 중복을 점검한다.
2. 지표를 먼저 정해 baseline을 훈련한다. 같은 분할과 예산에서 설정 하나를 바꿔 다시 훈련하고 실패 표본을 분류한다.

**혼자 수행할 과제**  빈 작업 폴더에서 저장한 설정으로 실험을 재실행한다. 새 평가 표본에서 오차가 커진 조건을 찾아 어떤 결론까지 유지되는지 설명한다.

**제출물**  훈련 코드와 실행 명령, 데이터 분할 및 버전, seed와 예산, 비교표, 오류 분석

**수료 기준**

- 다른 사람이 두 실험을 재실행하고 사전에 정한 허용 범위 안에서 결과를 확인할 수 있다.
- 평가 데이터가 훈련에 섞이지 않았음을 보이고, 비교 조건과 결과 변동을 설명한다.

<a id="finish-p5"></a>

### P5 독립적인 개선 가설 검증하기

**필수 실습**

1. P4에서 재현한 실험의 실패 유형 하나를 고른다. 개선 가설과 비교군, 기각 조건을 결과를 보기 전에 기록한다.
2. 비교 예산을 맞추고 가설에 해당하는 요소를 바꾼다. 다른 seed 또는 표본에서도 효과가 남는지 검사한다.

**혼자 수행할 과제**  새 평가 집합에서 결과를 확인하고 개선이 관찰되지 않은 경우까지 포함해 가설의 지지 여부와 다음 검증을 혼자 판단한다.

**제출물**  사전 가설과 기각 조건, baseline 및 변경 실험, 반복 결과, 반례와 한계

**수료 기준**

- 가설이 어떤 비교로 반증될 수 있는지 설명한다. 성능 향상 자체는 통과 조건이 아니다.
- 반복 결과의 변동과 실패 사례를 근거로 주장 범위를 정하고 다른 설명 하나를 검토한다.

## 실습에 쓰는 학습 주제

### 1. 계산과 모델의 기반

**기초 보충**: [역전파와 신경망 실험](../topics/README.md#content-neural-foundations), [LLM의 동작과 활용의 경계](../topics/README.md#content-llm-foundations), [요구사항과 AI 개발의 수용 조건](../topics/README.md#content-specification), [Coding Agent의 문맥과 재사용 절차](../topics/README.md#content-coding-context), [상태, 보안과 배포 결과 검증](../topics/README.md#content-verification-delivery)

### 2. 훈련 데이터

**핵심 학습**: [훈련 데이터의 수집과 파이프라인](../topics/README.md#content-training-data)

**함께 살펴보기**: [검색 인덱스와 순위화](../topics/README.md#content-retrieval-ranking)

### 3. 입력 표현과 모델 구조

**핵심 학습**: [토큰화와 임베딩](../topics/README.md#content-representations), [Attention, Transformer와 모델 구조](../topics/README.md#content-transformer)

### 4. 사전훈련과 규모 실험

**핵심 학습**: [사전훈련과 최적화 실험](../topics/README.md#content-pretraining)

**선택 심화**: [Scaling Laws와 자원 배분 실험](../topics/README.md#content-scaling)

### 5. 적응과 정렬

**핵심 학습**: [미세조정, SFT와 PEFT](../topics/README.md#content-finetuning)

**선택 심화**: [선호 데이터와 모델 정렬](../topics/README.md#content-preference-alignment), [검증 가능한 보상과 GRPO](../topics/README.md#content-verifiable-rewards), [지식 증류와 학생 모델 평가](../topics/README.md#content-distillation)

### 6. 실행과 확장

**함께 살펴보기**: [GPU 계산, 커널과 성능 측정](../topics/README.md#content-gpu-kernels), [분산 훈련과 체크포인트](../topics/README.md#content-distributed-training)

### 7. 평가와 개선

**핵심 학습**: [평가 목적, Benchmark와 측정 타당성](../topics/README.md#content-validity), [신뢰도, 분포 변화와 지속 평가](../topics/README.md#content-reliability)

**선택 심화**: [모델 평가, LLM Judge와 사람의 판정](../topics/README.md#content-judging)

### 8. 선택 심화

**선택 심화**: [Diffusion과 Flow Matching](../topics/README.md#content-diffusion-flow), [Vision과 멀티모달 모델](../topics/README.md#content-vision-multimodal), [평가 결과의 예측 모델](../topics/README.md#content-predictive-measurement)

## 통합 프로젝트

재현 가능한 훈련 실험과 독립 연구 가설 검증

**품질과 운영의 책임**: 훈련 데이터와 실험, 평가의 재현성과 한계를 검증한다.

[평가와 품질보증](../tracks/T5-evaluation-trust.md#quality-assurance)

[이 파트의 전체 구성](README.md) / [전체 지도](../../README.md)
