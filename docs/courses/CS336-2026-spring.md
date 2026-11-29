# CS336 Language Modeling from Scratch (2026년 봄)

텍스트를 토큰으로 나누고 작은 Transformer를 직접 훈련하는 데서 시작한다. 이어서 GPU 병목을 줄이고, 같은 연산 예산을 모델 크기와 데이터에 어떻게 나눌지 실험한다. 마지막 두 과제에서는 사전훈련 데이터를 정제하고, 이미 훈련된 모델이 수학 문제를 더 잘 풀도록 보상을 주며 훈련한다.

[선수지식](#prerequisites) / [주차별 강의](#schedule) / [다섯 과제의 원문과 시작 코드](#assignments)

<a id="prerequisites"></a>

## 선수지식

- **Python과 소프트웨어 개발**. 시작 코드가 적어 모듈을 직접 작성하고 테스트할 수 있어야 한다.
- **머신러닝과 시스템**. 신경망의 훈련 원리, PyTorch의 텐서 연산, 메모리 계층을 알고 있어야 한다.
- **수학**. 대학 수준의 미적분과 선형대수, 기초 확률과 통계가 필요하다. 행렬 연산, 가우스 분포와 표준편차가 대표적인 예다.

5학점 수업으로 구현과 실험 비중이 크다. 작은 입력으로 정확성을 검사하는 단계는 CPU로 시작할 수 있고, 본격적인 훈련과 성능 측정에는 GPU가 필요하다. [공식 선수지식](https://cs336.stanford.edu/#content), [독학용 연산 환경 안내](https://cs336.stanford.edu/#coursework)

<a id="schedule"></a>

## 주차별 강의와 과제

강의 제목을 누르면 수업 코드의 실행 과정을 따라가거나 슬라이드를 읽을 수 있다. 오른쪽 열은 강의 일정표에 공지된 배포일과 마감일이다. [공식 일정](https://cs336.stanford.edu/#schedule), [Stanford Online 강의 영상](https://www.youtube.com/playlist?list=PLoROMvodv4rMqXOcazWaTUHhq-yembLCV)

| 주차 | 강의 | 과제 |
| --- | --- | --- |
| 1주 | 3/30 [언어 모델과 토큰화](https://cs336.stanford.edu/lectures/?trace=lecture_01)<br>4/1 [PyTorch 텐서 연산, FLOPs와 메모리 계산](https://cs336.stanford.edu/lectures/?trace=lecture_02) | 3/30 [A1 모델 구현](#a1) 배포 |
| 2주 | 4/6 [Transformer 구조와 하이퍼파라미터](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_03.pdf)<br>4/8 [Attention의 대안과 Mixture of Experts](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_04.pdf) | |
| 3주 | 4/13 [GPU와 TPU](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_05.pdf)<br>4/15 [GPU 커널과 Triton](https://cs336.stanford.edu/lectures/?trace=lecture_06) | 4/15 A1 마감, [A2 시스템 최적화](#a2) 배포 |
| 4주 | 4/20 [병렬 훈련의 구현](https://cs336.stanford.edu/lectures/?trace=lecture_07)<br>4/22 [데이터, 텐서, 파이프라인 병렬화](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_08.pdf) | |
| 5주 | 4/27 [Scaling Laws의 원리](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_09.pdf)<br>4/29 [언어 모델 추론](https://cs336.stanford.edu/lectures/?trace=lecture_10) | 4/29 A2 마감, [A3 규모 실험](#a3) 배포 |
| 6주 | <a id="week-6"></a>5/4 [Scaling Laws를 실제 훈련에 적용하기](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_11.pdf)<br>5/6 [언어 모델 평가](https://cs336.stanford.edu/lectures/?trace=lecture_12) | 5/6 A3 마감, [A4 데이터 정제](#a4) 배포 |
| 7주 | 5/11 [사전훈련 데이터의 출처와 데이터셋](https://cs336.stanford.edu/lectures/?trace=lecture_13)<br>5/13 [필터링, 중복 제거, 데이터 혼합과 합성](https://cs336.stanford.edu/lectures/?trace=lecture_14) | |
| 8주 | <a id="week-8"></a>5/18 [Mid-training과 Post-training, SFT와 RLHF](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_15.pdf)<br>5/20 [검증 가능한 보상을 이용한 강화학습(RLVR)](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_16.pdf) | 5/20 A4 마감, [A5 추론 모델 훈련](#a5) 배포 |
| 9주 | <a id="week-9"></a>5/25 Memorial Day 휴강<br>5/27 [멀티모달 모델의 정렬](https://cs336.stanford.edu/lectures/?trace=lecture_17) | |
| 10주 | 6/1 Daniel Selsam 초청 강연 (일정표에 개별 자료 링크 없음)<br>6/3 [Dan Fu 초청 강연 영상](https://www.youtube.com/watch?v=9EEm4iMAF5s) | 6/3 A5 마감 |

<a id="assignments"></a>

## 다섯 과제에서 만드는 것

다섯 과제 모두 구현 코드(`code.zip`)와 서면 답안(`writeup.pdf`)을 제출한다. 실험마다 비교할 대상과 기록할 결과는 다르다.

<a id="a1"></a>

### A1. 토크나이저부터 Transformer 훈련까지

바이트 단위 BPE 토크나이저, Transformer, 교차 엔트로피 손실, AdamW, 체크포인트를 저장하고 복원하는 훈련 루프를 직접 구현한다. TinyStories로 작은 모델을 훈련해 생성한 문장과 perplexity를 확인하고, OpenWebText에서도 훈련 조건에 따른 성능을 비교한다. [과제 원문 2~7절][a1-pdf], [시작 코드와 테스트][a1-code]

<a id="a2"></a>

### A2. GPU 병목 측정과 분산 훈련

A1에서 다룬 모델의 실행 시간과 메모리 사용량을 측정한다. 제공된 모델 코드로 시작하거나 자신의 A1 구현을 사용할 수 있다. Triton으로 FlashAttention-2를 구현하고, activation checkpointing과 데이터 병렬화, 상태 분할을 적용한다. 최적화 전후의 훈련 스텝 시간과 메모리 측정값으로 효과를 설명한다. [과제 원문 2~9절][a2-pdf], [시작 코드와 테스트][a2-code]

<a id="a3"></a>

### A3. 작은 실험으로 큰 모델의 훈련 결과 예측하기

공개된 IsoFLOPs 기록에서 연산량별 최적 모델 크기와 토큰 수를 추정한다. 수강생은 훈련 API에서 B200 GPU 12시간에 해당하는 예산으로 실험한 뒤, 48시간 예산에서 쓸 설정과 예상 검증 손실을 제출한다. 보고서에는 예측 곡선과 추정 방법을 남긴다. [과제 원문 2~3절][a3-pdf], [시작 코드와 실험 데이터][a3-code]

수업 API는 Stanford 네트워크와 수강생 인증이 필요하다. 독학할 때는 공개된 데이터로 곡선 적합을 연습할 수 있다. 새 훈련 실험을 하려면 별도 연산 환경이 필요하다. [IsoFLOPs 데이터][a3-data], [외부 학습자용 실행 안내][a3-self]

<a id="a4"></a>

### A4. 웹 문서를 사전훈련 데이터로 정제하기

Common Crawl의 HTML에서 텍스트를 추출하고 언어와 품질을 판별한다. 개인정보를 가리고 문서 간 중복을 제거한 뒤, 정제한 데이터로 모델을 훈련한다. 훈련 방식을 고정하고 데이터 처리 조건을 바꿔 C4 100 domains의 검증 손실과 학습 곡선을 비교한다. [과제 원문 2~4절][a4-pdf], [시작 코드와 테스트][a4-code]

<a id="a5"></a>

### A5. 수학 문제의 정답을 보상으로 모델 훈련하기

OLMo-2-0425-1B가 GSM8K 문제를 풀게 하고, 프롬프트에 예시나 풀이 과정을 넣었을 때의 정답률을 측정한다. 이어서 GRPO를 구현해 모델이 생성한 답을 채점하고 정책을 갱신한다. On-policy와 off-policy 훈련, 정책 경사 추정 방식에 따라 성능이 어떻게 달라지는지 실험한다. [필수 과제 원문 3~7절][a5-pdf], [시작 코드와 테스트][a5-code]

<a id="a5-supplement"></a>

**선택 보충 과제**에서는 시연 데이터로 Llama 3.1 8B를 지도 미세조정(SFT)한 뒤, 선호 응답 쌍으로 DPO를 수행한다. [2026년 봄 Safety/RLHF 보충 과제][a5-extra]

<a id="completion"></a>

## 선택 실습. 모델 실험 재현과 연구 가설 검증

CS336 과제를 마친 뒤 결과를 더 살펴보고 싶을 때 쓰는 로드맵 자체 실습이다.

- <a id="finish-p4"></a>**P4 실험 재현**. 데이터 분할과 예산을 고정하고 훈련 설정 하나를 바꾼다. 코드, 설정, 실행 명령, 비교표와 오류 사례를 남긴다. 다른 사람이 두 실험을 다시 실행해 미리 정한 오차 범위에서 결과를 확인할 수 있으면 목표에 도달한다.
- <a id="finish-p5"></a>**P5 독립 가설 검증**. 재현한 실험에서 실패 유형을 하나 골라 가설과 기각 조건을 먼저 적는다. 같은 예산의 비교군과 새로운 표본 또는 seed에서 실험한다. 반복 결과와 반례를 근거로 가설이 성립하는 범위와 한계를 설명한다.

[T2 Models & Training](../tracks/T2-models-training.md) / [CS336 강의 원문과 주제별 자료](README.md#offering-stanford-cs336-2026-spring)

[a1-pdf]: https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf
[a1-code]: https://github.com/stanford-cs336/assignment1-basics/tree/a158843b20107949f1a8d7df1b05cd33b9166712
[a2-pdf]: https://github.com/stanford-cs336/assignment2-systems/blob/14e12255ce2f3ef010da1acd844be8aeceaf542d/cs336_assignment2_systems.pdf
[a2-code]: https://github.com/stanford-cs336/assignment2-systems/tree/14e12255ce2f3ef010da1acd844be8aeceaf542d
[a3-pdf]: https://github.com/stanford-cs336/assignment3-scaling/blob/236f42ede1beb586a22ef5574affb6dc7086ba37/cs336_assignment3_scaling.pdf
[a3-code]: https://github.com/stanford-cs336/assignment3-scaling/tree/236f42ede1beb586a22ef5574affb6dc7086ba37
[a3-data]: https://github.com/stanford-cs336/assignment3-scaling/blob/236f42ede1beb586a22ef5574affb6dc7086ba37/data/isoflops_curves.json
[a3-self]: https://github.com/stanford-cs336/assignment3-scaling/blob/236f42ede1beb586a22ef5574affb6dc7086ba37/README.md#for-non-students
[a4-pdf]: https://github.com/stanford-cs336/assignment4-data/blob/0555bea66369872d912652debf10b115ca0688c8/cs336_assignment4_data.pdf
[a4-code]: https://github.com/stanford-cs336/assignment4-data/tree/0555bea66369872d912652debf10b115ca0688c8
[a5-pdf]: https://github.com/stanford-cs336/assignment5-alignment/blob/9aacb4882de65e4788fe0842709bc19386f89ada/cs336_spring2026_assignment5_alignment.pdf
[a5-code]: https://github.com/stanford-cs336/assignment5-alignment/tree/9aacb4882de65e4788fe0842709bc19386f89ada
[a5-extra]: https://github.com/stanford-cs336/assignment5-alignment/blob/9aacb4882de65e4788fe0842709bc19386f89ada/cs336_spring2026_assignment5_supplement_safety_rlhf.pdf
