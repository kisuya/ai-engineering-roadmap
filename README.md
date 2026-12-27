# AI Engineering Roadmap

<a id="ai-engineering"></a><a id="ai-education-roadmap"></a>
<a id="fields"></a><a id="전체-지도"></a><a id="pathways"></a><a id="역할별-과정"></a><a id="connections"></a><a id="트랙-사이의-연결"></a><a id="직무별-학습-경로와-첫-실습"></a>
<a id="분야별-학습-지도"></a>

**언어 모델**이 코드를 제안하면 **에이전트**가 파일을 고치고 테스트를 실행합니다. **개발팀**은 결과를 검토해 배포를 결정합니다.<br>
[Stanford 강좌 56개](#stanford-강좌)에서 무엇을 배우고 어디까지 직접 구현하는지 [강의와 과제](#기술별-stanford-강의와-과제)로 비교합니다.

**공통 기초** 모델 훈련에는 [행렬 연산](#61-linear-algebra--numpy)과 [역전파](#66-neural-networks--backpropagation)가 필요합니다. 기존 모델로 앱을 만들 때는 [Python](#58-python--data-structures)과 [모델 API](#15-model-apis)로 시작합니다.

- [54~57 AI Literacy & Judgment](#ai-literacy--judgment) 문제 정의, 근거 확인, 사람이 결정할 일
- [58~60 Programming Foundations](#programming-foundations) Python, Git, SQL과 실행 환경
- [61~69 Mathematics & Machine Learning](#mathematics--machine-learning) 선형대수, 확률, 신경망과 PyTorch

### 모델 훈련과 추론 시스템

[CS336](#course-cs336)에서 언어 모델을 직접 구현하고, 같은 연산 예산에서 어떤 모델이 다음 토큰을 더 잘 예측하는지 비교합니다.

- [01~04 LLM Engineering](#llm-engineering) 훈련 데이터 → 토큰화와 임베딩 → Transformer 사전훈련
- [05~08 LLM Adaptation](#llm-adaptation) 입력을 바꾸는 프롬프트, 가중치를 바꾸는 미세조정과 강화학습
- [09~14 AI Systems & Inference](#ai-systems--inference) GPU와 분산 훈련, 추론 서버의 응답 시간과 비용

### 앱과 에이전트 구현

[CS329Z](#course-cs329z)에서 이메일을 검색해 답하는 프로그램을 만든 뒤, 모델이 직접 도구를 선택하는 에이전트로 확장합니다.

- [15~22 LLM Applications](#llm-applications) 사용자 질문 → 문서 검색 → 근거를 인용한 답변(RAG)
- [23~29 Agent Engineering](#agent-engineering) 도구 선택 → 권한 확인과 실행 → 결과에 따른 다음 행동 결정

### AI 도구를 활용한 소프트웨어 개발

[CS146S](#course-cs146s)에서는 [코딩 에이전트](#28-coding--computer-use)가 쓸 개발 도구를 만들고, 같은 오류를 더 적은 비용으로 고칠 수 있는지 실험합니다.

- [30~36 Modern Software Development](#modern-software-development) 작업 명세 → 개발 환경 구성 → 테스트와 코드 리뷰

**세 분야를 잇는 평가와 제품 적용**

- [37~43 AI Evaluation & Improvement](#ai-evaluation--improvement) 모델의 답변, 에이전트의 실행 결과, 코드 변경 검증
- [44~48 AI Product & Transformation](#ai-product--transformation) 사용자 경험, 업무 시간과 운영 비용을 비교해 출시 판단

**응용 분야**

- [49~53 Generative & Multimodal Models](#generative--multimodal-models) 이미지 생성, 음성 인식, 그래프 학습
- [도메인](#도메인) 의료 기록 요약과 제조 결함 탐지에서 달라지는 검증 기준
- [모달리티](#모달리티) 텍스트, 이미지, 음성, 그래프를 모델에 입력하는 방법

<a id="llm에서-소프트웨어까지"></a>

<a id="같은-기술을-다루는-stanford-강의와-과제"></a>

## 기술별 Stanford 강의와 과제

[The LLM Stack](https://web.stanford.edu/class/cs329z/slides/lecture02.pdf#page=2)은 언어 모델의 구현, 조정, 응용을 세 층으로 보여 줍니다. CS336은 모델 구현과 사후훈련에 집중하고, CS224N은 모델 구조부터 검색 기반 응용까지 다룹니다. CS329Z에서는 검색기를 도구로 연결하고 에이전트의 실행 결과를 평가합니다.

| 기술 | 강의에서 배우는 내용과 과제에서 직접 하는 일 |
| --- | --- |
| [Transformer](#2-transformers--decoding) | [CS224N 과제 3](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/assignments_w26/a3.pdf#page=5) 작은 GPT의 빈 모듈을 채우고 100배치 훈련<br>[CS336 과제 1](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf) Attention, AdamW와 훈련 루프 구현<br>[CS312 과제 4](https://deep-learning-alchemy.github.io/assets/assignments/a4_architecture1.pdf) 같은 토큰 예산에서 Transformer와 RNN의 검증 손실 비교 (재실험은 GPU 권장) |
| [모델 조정](#llm-adaptation) | [CS224N 강의](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture09-peft.pdf#page=23) 입력 예시를 주는 방법과 미세조정 비교<br>[CS329X 과제 2](https://github.com/SALT-NLP/cs329x_hw2) 이메일 개인화에 프롬프트와 세 가지 훈련 방식 적용 (Tinker API)<br>[CS336 과제 5](https://github.com/stanford-cs336/assignment5-alignment/blob/9aacb4882de65e4788fe0842709bc19386f89ada/cs336_spring2026_assignment5_alignment.pdf) 수학 문제에서 GRPO와 정답 풀이만 쓰는 RFT 비교 (GPU) |
| [훈련과 추론](#ai-systems--inference) | [CS336 과제 2](https://github.com/stanford-cs336/assignment2-systems/blob/14e12255ce2f3ef010da1acd844be8aeceaf542d/cs336_assignment2_systems.pdf) 역전파와 GPU 간 통신을 겹쳐 실행 (여러 GPU)<br>[CS349D 설계안](https://web.stanford.edu/class/cs349d/#coursework) 연속 배치와 캐시를 결합하는 소형 추론 엔진 (잠정 계획)<br>[CS349E 과제 목록](https://cs349e.github.io/course_info.html) 입력 처리와 생성 분리, 텐서 병렬화 (문제 본문은 수강생용) |
| [연산 비용](#14-reliability--cost) | [CS336 과제 3](https://github.com/stanford-cs336/assignment3-scaling/blob/236f42ede1beb586a22ef5574affb6dc7086ba37/cs336_assignment3_scaling.pdf) 같은 훈련 예산에서 검증 손실이 가장 작은 모델 찾기 (IsoFLOPs)<br>[MS&E 319 과제](https://web.stanford.edu/class/msande319/assignments/assignment-1.pdf#page=2) 목표 손실과 서비스 중 생성할 토큰 수로 총연산량 계산 |
| [문서 검색](#18-information-retrieval) | [CS124 실습](https://github.com/cs124/labs/blob/main/Lab3_InformationRetrieval.md) TF-IDF로 문서 순위를 계산하고 벡터 검색과 비교<br>[CS329Z HW1](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) 역색인과 BM25로 이메일 검색 구현 (문제 3)<br>[CS145 프로젝트](https://cs145.web.app/projects/project2-memory.html#phase-3) 키워드와 벡터 검색 순위 결합, [성능 측정](https://cs145.web.app/projects/project2-memory.html#phase-4) (NanoMem 선택 시) |
| [RAG](#19-retrieval-augmented-generation) | [CS224G 강의](https://web.stanford.edu/class/cs224g/lectures/CS%20224G%202026%20Lecture%205%20-%20Context%20Engineering.pdf#page=18) 어떤 질문에 검색이 필요한지 판단<br>[CS329Z HW1](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) 두 이메일의 단서를 연결해 답변 생성 (문제 4, 실제 호출은 API 키 필요)<br>[CS224V 과제 1](https://web.stanford.edu/class/cs224v/cs224v_2026_hw1.pdf) 저장된 응답에서 검색 누락과 추론 오류 구별 |
| [에이전트](#24-agent-architecture) | [CS224G 강의](https://web.stanford.edu/class/cs224g/lectures/CS%20224G%202026%20Lecture%207%20-%20Agent%20Orchestration%20&%20Workflow%20Design.pdf#page=20) 코드가 실행 순서를 정하는 워크플로 예제<br>[CS329Z HW1](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) 모델이 도구를 고르는 실행 루프와 승인 절차 구현 (문제 7, 13) |
| [AI 활용 개발](#modern-software-development) | [CS193V 과제 8](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a8/) 웹 앱 배포와 API 키 관리 (시작 저장소는 수강생용)<br>[CS146S 과제 1](https://github.com/mihail911/modern-software-dev-assignments/blob/f4f9d18834e1cd2f6d011c8931cf2ad50bcb0079/week1/assignment.md) 코딩 에이전트가 읽은 파일과 사용한 도구 분석 (Claude Code)<br>[CS146S 과제 6](https://github.com/mihail911/modern-software-dev-assignments/blob/f4f9d18834e1cd2f6d011c8931cf2ad50bcb0079/week6/assignment.md) 같은 장애를 더 적은 토큰으로 해결 (모델 비용 발생 가능) |
| [평가](#38-model--agent-evaluation) | [CS329Z HW2](https://github.com/cs329z/assignment2-evals/blob/3a649d8da0dc6cb0422e6ce7ce7068c3b98be1db/cs329z_assignment2_evaluation.pdf) 작업 성공 여부를 확인하는 채점기 구현 (Docker와 모델 API)<br>[CS321M 과제](https://aims.stanford.edu/cs321m#course-assignment-validity-analysis) 벤치마크 점수로 어떤 주장까지 뒷받침할 수 있는지 검토 |
| [제품 검증](#46-product-validation) | [CS147 과제](https://hci.stanford.edu/courses/cs147/2026/au/assignments/assignment1_26.pdf) 관찰과 인터뷰로 사용자 요구 파악<br>[CS224G 프로젝트](https://web.stanford.edu/class/cs224g/projects.html) 작동하는 앱 시연과 코드 제출<br>[MS&E 203 프로젝트](https://www.msande203.com/project/#gates) 실패 사례와 비용을 근거로 출시 여부 결정 |
| [이미지 생성](#50-diffusion--flow-matching) | [CME296 강의](https://cme296.stanford.edu/slides/spring26-cme296-lecture1.pdf#page=37) 확산 모델의 잡음 추가와 제거 원리<br>[CS231n 과제 3](https://cs231n.github.io/assignments2026/assignment3/#q3-denoising-diffusion-probabilistic-models) DDPM으로 이미지 생성 (Colab, GPU 권장) |

[Stanford 강좌 전체 보기](#stanford-강좌)에서 각 학기의 강의 자료와 실습 조건을 확인할 수 있습니다.

<a id="ai-models--training"></a><a id="research-engineer"></a><a id="1720언어-모델-구현"></a>

## LLM Engineering

**“장비 반납은” 다음에 왜 “금요일”이 나왔을까요?** 토크나이저가 문장을 토큰으로 나누고 Transformer가 다음 토큰 후보에 점수를 매깁니다. 다음 토큰을 맞히는 훈련을 거치며 이 점수가 어떻게 달라지는지 살펴봅니다.

- **입력과 출력**　[1. 토큰화와 임베딩](#1-tokenization--embeddings) → [2. Transformer와 디코딩](#2-transformers--decoding)
- **가중치가 정해지는 과정**　[3. 훈련 데이터](#3-training-data) → [4. 사전훈련과 스케일링](#4-pretraining--scaling-laws)

[CME295](https://cme295.stanford.edu/syllabus)는 모델 구조를 강의로 소개합니다. [CS224N](#course-cs224n)에서는 [Self-Attention 계산](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture05-transformers.pdf#page=42)을 작은 GPT에 옮깁니다. [CS336](#course-cs336)은 [토크나이저와 훈련 코드](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf)를 직접 구현하고 [훈련 데이터를 정제](https://github.com/stanford-cs336/assignment4-data/blob/0555bea66369872d912652debf10b115ca0688c8/cs336_assignment4_data.pdf)한 뒤, 같은 연산 예산에서 어떤 모델이 더 잘 예측하는지 실험합니다.

Attention의 입력과 출력 크기를 계산하려면 [61. 행렬 연산](#61-linear-algebra--numpy)이 필요합니다. 모델을 직접 훈련할 때는 [67. PyTorch 훈련 루프](#67-pytorch-training-loops)와 [CS336이 요구하는 메모리 구조, 수학과 머신러닝 기초](https://cs336.stanford.edu/#content)를 함께 봅니다.

<a id="18-tokenization--embeddings"></a><a id="t2-models--training"></a><a id="t21-model-architectures"></a><a id="10장language-models--transformers"></a><a id="10-language-models--transformers"></a>

### 1. Tokenization & Embeddings

‘금요일’은 한 단어입니다. 대규모 언어 모델(LLM)도 이 단어를 한 번에 읽을까요? **모델이 읽고 쓰는 단위를 토큰이라고 합니다.**

- **토큰화와 BPE**　자주 이웃하는 기호 쌍을 차례로 합쳐 어휘를 만듭니다. ‘금요일’이 토큰 하나인지 여러 개인지는 어휘와 병합 규칙에 달려 있습니다.
- **토큰 ID와 벡터**　토큰 ID는 어휘 목록의 번호입니다. ID가 비슷하다고 뜻이 가깝지는 않습니다. 번호에 해당하는 임베딩 행렬의 행을 읽어 각 토큰을 벡터로 바꿉니다.
- **입력 길이**　토큰 20개를 각각 128차원 벡터로 나타내면 문장 하나의 입력 크기는 `(20, 128)`입니다. 길이가 다른 문장을 묶을 때는 패딩을 채우고 계산에서 무시할 위치를 표시합니다.

> **강의** CS336 [바이트와 토큰화](https://cs336.stanford.edu/lectures/?trace=lecture_01)
>
> **실습** Hugging Face [텍스트를 토큰과 ID로 변환하기](https://huggingface.co/learn/llm-course/en/chapter2/4#encoding)<br>
> **구현** [CS336 과제 1](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf)에서 문자가 바이트로 바뀌는 과정을 확인한 뒤 BPE 토크나이저를 훈련합니다. (`unicode2`, `train_bpe`)<br>
> **계산** CS224N [Word2Vec 과제](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/assignments_w26/a2.pdf)에서 중심 단어로 이웃 단어를 예측할 때 손실과 기울기를 구합니다.

<a id="19-transformers--decoding"></a>

### 2. Transformers & Decoding

“장비 반납은” 뒤에 “금요일”이 이어지기까지, **문자열이 토큰으로 바뀌고 토큰마다 점수가 매겨지는 과정**을 따라갑니다.

- **위치 정보**　RoPE는 토큰 위치에 따라 쿼리와 키를 회전시켜 두 토큰의 상대적 거리를 점수에 반영합니다.
- **Self-Attention**　각 토큰의 벡터에서 쿼리(Q), 키(K), 값(V)을 만듭니다. 현재 쿼리와 각 키의 내적을 키 차원의 제곱근으로 나누고 미래 위치를 가립니다. softmax로 구한 가중치에 따라 값 벡터를 더합니다.
- **Transformer 블록**　Attention이 위치 사이의 정보를 섞고 피드포워드 층이 각 위치의 표현을 바꿉니다. 잔차 연결과 정규화를 거치며 이 계산을 반복합니다.
- **디코딩**　마지막 위치의 표현을 어휘별 점수로 바꿉니다. 온도로 확률이 한곳에 몰리는 정도를 조절하고 top-p로 누적 확률에 따라 후보를 좁혀 다음 토큰을 뽑습니다.

> **강의** CS336 [Transformer 블록의 구성](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_03.pdf)<br>
> **논문** [Attention Is All You Need](https://arxiv.org/abs/1706.03762)에서 멀티헤드 Attention과 인코더, 디코더 비교하기
>
> **관찰** [Transformer Explainer](https://poloclub.github.io/transformer-explainer/)에서 예문을 그대로 두고 Temperature를 바꿉니다. 다음 토큰 후보의 확률이 어떻게 달라지는지 비교합니다. (브라우저에서 GPT-2 약 600MB 다운로드)<br>
> **실습** Hands-On Large Language Models [문장 생성](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models/blob/main/chapter01/Chapter%201%20-%20Introduction%20to%20Language%20Models.ipynb)과 [층별 토큰 표현 관찰](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models/blob/main/chapter03/Chapter%203%20-%20Looking%20Inside%20LLMs.ipynb) (GPU 권장), Transformers [디코딩 전략 비교](https://huggingface.co/docs/transformers/en/generation_strategies#basic-decoding-methods)<br>
> **구현** [CS224N 과제 3](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/assignments_w26/a3.pdf#page=5)의 [시작 코드 ZIP](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/assignments_w26/a3.zip)에서 작은 GPT의 빈 모듈을 채우고 100배치 훈련합니다. (노트북 가능)<br>
> **심화 구현** [CS336 과제 1](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf)의 `multihead_self_attention`에서 미래 토큰을 가리는 멀티헤드 Attention을 구현합니다.
>
> **도서 예제** [3장 Transformer 구조 노트북](https://github.com/nlp-with-transformers/notebooks/blob/main/03_transformer-anatomy.ipynb)에서 Attention의 입력과 출력을 추적합니다. [Natural Language Processing with Transformers](https://www.oreilly.com/library/view/natural-language-processing/9781098136789/) (본문 구독)

이미 훈련된 모델이 있다면 [5. 입력 예시](#5-prompt--context-engineering)부터 바꿔 봅니다. 모델의 가중치나 실행 환경을 다루려면 [6. 미세조정](#6-fine-tuning--lora)이나 [12. 추론과 서빙](#12-inference--serving)으로 이어집니다.

<a id="17-training-data"></a><a id="모델-설계와-훈련"></a><a id="3부-모델-설계와-훈련"></a><a id="t11-data-lifecycle--quality"></a><a id="9장training-data"></a><a id="9-training-data"></a>

### 3. Training Data

‘장비 반납은 금요일’과 ‘장비 반납은 월요일’은 한 단어만 다릅니다. **중복을 제거하다 개정판까지 지울 수 있습니다.**

- **말뭉치 수집**　원문의 출처와 수집 시점, 이용 조건을 남깁니다. 웹페이지에서 메뉴와 광고를 걷어낸 뒤 반납 기한을 담은 표가 남아 있는지 확인합니다.
- **품질 필터**　깨진 문자와 반복 문구를 걸러냅니다. 필터 전후의 표본을 언어와 문서 유형별로 비교하면 특정 언어나 양식이 과도하게 빠지는지 알 수 있습니다.
- **중복 제거**　해시로 똑같은 줄을 찾고 MinHash로 비슷한 문서를 추립니다. 단어 묶음이 많이 겹쳐도 적용 날짜나 조건이 달라졌다면 두 판본을 구별해야 합니다.
- **데이터 혼합**　토큰 예산이 같아도 코드와 자연어를 뽑는 비율에 따라 모델이 접하는 예시가 달라집니다.
- **평가셋 오염**　시험 문항과 풀이가 훈련 자료에 섞였다면 높은 점수만으로 새로운 문제를 푸는 능력을 판단하기 어렵습니다.

> **강의** CS336 [사전훈련 데이터의 출처](https://cs336.stanford.edu/lectures/?trace=lecture_13), [필터링과 중복 제거](https://cs336.stanford.edu/lectures/?trace=lecture_14)<br>
> **논문** [Datasheets for Datasets](https://arxiv.org/abs/1803.09010), [중복 제거가 암기와 평가에 미치는 영향](https://arxiv.org/abs/2107.06499)
>
> **실습** Hugging Face [대규모 데이터셋 읽기](https://huggingface.co/learn/llm-course/en/chapter5/4)<br>
> **구현** [CS336 과제 4](https://github.com/stanford-cs336/assignment4-data/blob/0555bea66369872d912652debf10b115ca0688c8/cs336_assignment4_data.pdf)에서 같은 줄과 유사한 문서를 제거합니다. (`exact_deduplication`, `minhash_deduplication`) 남은 데이터로 모델을 훈련해 C4의 100개 도메인에서 검증 손실을 측정합니다. (전체 훈련은 여러 GPU 필요)<br>
> **프로젝트** CS525 [훈련 데이터셋 설계와 검증](https://ludwigschmidt.github.io/cs525-winter2026-website/#project). 예측할 대상을 정하고 데이터 출처, 선별 방법, 품질을 판단할 기준과 연산 예산을 제안합니다. [언어 모델의 데이터 필터를 비교한 실험](https://ludwigschmidt.github.io/cs525-winter2026-website/#lec06)에서 비교 조건을 살펴봅니다.

<a id="20-pretraining--scaling-laws"></a><a id="t22-pretraining--optimization"></a><a id="11장pretraining--alignment"></a><a id="11-pretraining--alignment"></a>

### 4. Pretraining & Scaling Laws

연산 예산이 정해져 있다면 모델을 더 크게 할까요, 작은 모델에 더 많은 문장을 보여 줄까요?

- **사전훈련**　토큰 열을 한 칸 밀어 입력과 정답을 만듭니다. 입력이 `[소회의실, 한도는, 세]`라면 정답은 `[한도는, 세, 시간]`입니다. [인과 마스크](#2-transformers--decoding)는 각 위치에서 정답을 미리 보지 못하게 합니다.
- **손실과 perplexity**　해당 위치에서 정답에 부여한 확률이 낮을수록 손실이 큽니다. 같은 토크나이저와 검증셋에서 토큰당 평균 음의 로그 확률에 지수 함수를 적용한 perplexity를 비교합니다.
- **훈련 예산**　한 스텝에 8,192토큰씩 100번 훈련해도, 16,384토큰씩 50번 훈련해도 총 819,200토큰을 봅니다. 두 번째 설정에서는 가중치를 갱신할 기회가 절반으로 줄어듭니다.
- **Scaling Laws**　연산량이 같으면 큰 모델이 볼 수 있는 토큰 수가 줄어듭니다. CS336 과제의 합성 데이터에서 연산량을 6 × 10¹⁸ FLOPs로 고정하면 파라미터 7억 6천만 개일 때 훈련 손실은 5.900, 12억 개일 때는 5.978입니다.

> **논문** [연산 예산에 따른 모델 크기와 훈련량](https://arxiv.org/abs/2203.15556)
>
> **예산 추정** [CS336 과제 3](https://github.com/stanford-cs336/assignment3-scaling/blob/236f42ede1beb586a22ef5574affb6dc7086ba37/cs336_assignment3_scaling.pdf)의 `chinchilla_isoflops`에서 같은 연산량으로 손실을 최소화하는 모델 크기를 구합니다. [공개 데이터](https://github.com/stanford-cs336/assignment3-scaling/blob/236f42ede1beb586a22ef5574affb6dc7086ba37/data/isoflops_curves.json)와 [실행 안내](https://github.com/stanford-cs336/assignment3-scaling/blob/236f42ede1beb586a22ef5574affb6dc7086ba37/README.md#for-non-students)를 이용하면 수강생용 API 없이 시작할 수 있습니다.<br>
> **훈련** CS336 과제 1의 [모듈 테스트](https://github.com/stanford-cs336/assignment1-basics/tree/a158843b20107949f1a8d7df1b05cd33b9166712) 후 TinyStories로 훈련해 생성 문장과 perplexity를 비교합니다. 전체 훈련에는 GPU를 권장합니다.<br>
> **비교** CS312 [토큰 수에 따른 학습률과 가중치 감쇠 비교](https://deep-learning-alchemy.github.io/assets/assignments/a2_hyperparameter_scaling.pdf). 수록된 결과를 먼저 읽고, 새 훈련 실험에는 GPU를 사용합니다.

<a id="2123기존-모델-개선"></a>

## LLM Adaptation

반납일이 금요일에서 월요일로 바뀌었습니다. 모델은 여전히 금요일이라고 답합니다. **어떤 정보가 빠졌는지, 답하는 방식에 문제가 있는지**에 따라 해결책이 달라집니다.

- **근거가 낡았다면**　[검색](#19-retrieval-augmented-generation)으로 바뀐 규정을 가져옵니다. 적용 방식을 보여 주려면 [5. 프롬프트](#5-prompt--context-engineering)에 변경 전후의 반납일을 예시로 넣습니다. 모델의 가중치는 그대로입니다.
- **규정을 줘도 예외 조건을 놓친다면**　예외까지 설명한 모범 답안으로 [6. 지도 미세조정(SFT)](#6-fine-tuning--lora)을 시험합니다. 이때 LoRA를 쓰면 기존 가중치를 고정하고 작은 행렬만 훈련할 수 있습니다.
- **어느 답이 나은지 판단할 수 있다면**　두 답을 비교해 더 나은 쪽을 표시합니다. [7. RLHF와 DPO](#7-preference-alignment)는 이 선호 정보를 훈련에 반영하는 방법입니다.
- **정답을 자동으로 확인할 수 있다면**　반납일을 계산하는 함수로 답을 채점하고, 그 점수를 [8. 강화학습의 보상](#8-reinforcement-learning-with-verifiable-rewards)으로 씁니다.

[CS224N 강의](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture09-peft.pdf#page=23)에서는 입력만 바꿀 때와 가중치까지 바꿀 때를 비교합니다. [CS224R 기본 프로젝트](https://cs224r.stanford.edu/material/CS224R_Default_Project_Guidelines.pdf#page=7)를 선택하면 Countdown 산술 문제를 세 방법으로 풉니다. SFT는 모범 풀이를 모방하고, IPO는 두 풀이 중 선호하는 쪽에 더 높은 상대 확률을 부여합니다. RLOO는 모델이 직접 낸 답을 채점해 정책을 갱신합니다. (GPU 필요)

[토큰 생성 과정](#2-transformers--decoding)을 알면 프롬프트를 실험할 수 있습니다. 미세조정에는 [훈련 루프](#67-pytorch-training-loops)가, 보상으로 정책을 갱신할 때는 [강화학습](#69-reinforcement-learning)이 필요합니다. 작은 모델이 큰 모델의 출력을 모방하는 [지식 증류](#11-quantization--compression)는 압축과 연결됩니다.

<a id="40-prompt--context-engineering"></a>

### 5. Prompt & Context Engineering

규정의 개정 전후로 교통비 한도가 달라졌습니다. 질문에 청구일만 적었다면 모델은 어느 한도를 적용해야 할지 알 수 없습니다.

- **지시와 자료**　앱의 지시와 검색한 규정을 구분합니다. 문서 속 명령문이 권한을 바꾸지 않도록 코드에서 권한을 검사합니다.
- **In-Context Learning**　가중치를 고정한 채 요청 안에 예시를 넣어 답하는 방식을 보여 줍니다. 지출일이 있는 영수증에는 해당 날짜에 유효한 조항을 인용하고, 지출일이 빠진 영수증에는 날짜를 되묻는 예시를 나란히 놓습니다.
- **문맥 예산**　지시문과 대화, 검색 결과와 도구 응답은 입력 공간을 나눠 씁니다. 요약해도 지출일과 단위, 승인 조건은 남깁니다.

> **강의** CS224N [입력 예시로 과제를 알려 주는 방법](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture07-pretraining.pdf#page=46), CS224G [시스템 지시문과 입력 자료 구성](https://web.stanford.edu/class/cs224g/lectures/CS%20224G%202026%20Lecture%205%20-%20Context%20Engineering.pdf#page=12)<br>
> **에이전트** CS329Z [실행 중 모델에 전달할 문맥과 지시문](https://web.stanford.edu/class/cs329z/slides/lecture02.pdf#page=162)
>
> **예제** Claude [서로 다른 조건을 보여 주는 예시 고르기](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#use-examples-effectively)<br>
> **비교** CS193T [자료를 바꿔 가며 답의 근거 확인하기](https://web.stanford.edu/class/archive/cs/cs193t/cs193t.1272/assignments/3-managing-sources/#part-2-ai-tool-work). 같은 질문에 어떤 자료를 제공했을 때 답이 달라지는지 비교합니다. (Google 계정 필요)<br>
> **더 읽기** [프롬프트 예제 모음](https://github.com/chiphuyen/aie-book/blob/main/prompt-examples.md), [AI Engineering 5장](https://www.oreilly.com/library/view/ai-engineering/9781098166298/ch05.html) (구독)

<a id="21-fine-tuning--lora"></a><a id="t23-adaptation--alignment"></a><a id="t23-fine-tuning--distillation"></a>

### 6. Fine-Tuning & LoRA

“반납 기한이 언제인가요?” 뒤에 비슷한 질문을 하나 더 쓰는 모델도 다음 토큰을 잘 예측할 수 있습니다. **문장을 이어 쓰는 능력과 지시에 답하는 능력**은 훈련에서 어떻게 연결될까요?

- **지도 미세조정(SFT)**　질문과 모범 답변을 짝지어 답하는 방식을 훈련합니다. 답변 부분에만 손실을 계산하면 질문을 재현하는 데에는 직접 점수를 주지 않습니다.
- **LoRA**　기존 가중치를 고정하고 두 저랭크 행렬의 곱으로 변화량을 표현합니다. 크기가 1,024 × 1,024인 행렬에 랭크 8을 쓰면 훈련할 파라미터는 두 행렬을 합해 16,384개입니다.
- **비교 실험**　‘다음 주 금요일’을 날짜로 바꿀 때 기준일을 프롬프트에 추가한 효과부터 잽니다. 그 프롬프트를 고정하고 원본과 LoRA 모델에 훈련에 쓰지 않은 문장을 넣습니다. 날짜 형식을 지켰는지, 실제 날짜를 맞혔는지 [따로 채점](#38-model--agent-evaluation)합니다.

> **강의** CS224N [LoRA에서 바뀌는 두 행렬](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture09-peft.pdf#page=46), CME295 [LoRA의 행렬 분해와 파라미터 수](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf#page=53)
>
> **실습** Hugging Face [SFT용 대화 데이터 형식](https://huggingface.co/docs/trl/en/sft_trainer#expected-dataset-type-and-format), [LoRA 적용 전후 훈련 파라미터 수 확인하기](https://huggingface.co/docs/peft/en/quicktour#peft-configuration-and-model) (대형 모델 훈련은 GPU 권장)<br>
> **선택 과제** [CS336 과제 5 보충편](https://github.com/stanford-cs336/assignment5-alignment/blob/9aacb4882de65e4788fe0842709bc19386f89ada/cs336_spring2026_assignment5_supplement_safety_rlhf.pdf)의 `data_loading`에서 지시문과 응답을 훈련 데이터로 변환합니다. (모델 훈련에는 GPU 필요)

<a id="22-preference-alignment"></a><a id="t25-alignment--reasoning"></a>

### 7. Preference Alignment

반납 기한을 맞힌 두 답 중 하나만 예외 규정을 설명했습니다. 검토자가 이 답을 선호한다면 두 답의 차이를 훈련에 어떻게 반영할까요?

- **선호 데이터**　같은 질문에 대해 선택한 답과 거절한 답을 기록합니다. 긴 답이 항상 선택됐다면 설명의 정확성과 길이 중 무엇을 배웠는지 따로 확인합니다.
- **RLHF와 DPO**　RLHF에서는 선호 쌍으로 보상 모델을 훈련해 정책을 개선할 수 있습니다. DPO는 기준 모델과 비교해 선택한 답이 거절한 답보다 상대적으로 더 유리해지도록 정책을 직접 갱신합니다.

> **강의** CS224N [선호 판단에서 정책 갱신까지](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture08-posttraining.pdf#page=35), CS336 [SFT와 RLHF](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_15.pdf)<br>
> **원리** [Direct Preference Optimization](https://arxiv.org/abs/2305.18290)과 TRL [선호 쌍 구성하기](https://huggingface.co/docs/trl/en/dpo_trainer#expected-dataset-type-and-format)
>
> **구현** [CS234 과제 3](https://web.stanford.edu/class/cs234/assignments/a3/hw3_questions.pdf#page=3)에서 두 행동 경로의 선호 정보로 보상 모델을 훈련하고 DPO 손실을 구현합니다. 언어 모델의 지시문 SFT와 DPO는 [CS336 과제 5 선택 보충편](https://github.com/stanford-cs336/assignment5-alignment/blob/9aacb4882de65e4788fe0842709bc19386f89ada/cs336_spring2026_assignment5_supplement_safety_rlhf.pdf)에 있습니다. (모델 훈련에는 GPU 필요)<br>
> **연구** CS329H [선호를 측정할 실험 설계](https://web.stanford.edu/class/cs329h/#project)에서는 분석 방법을 먼저 정하고 관측한 결과를 논문으로 보고합니다.

<a id="23-reinforcement-learning-with-verifiable-rewards"></a>

### 8. Reinforcement Learning with Verifiable Rewards

수학 문제는 답을 대조할 수 있습니다. 같은 문제에 답을 여덟 번 생성했다면 어떤 답을 더 자주 내도록 훈련할까요?

- **검증 가능한 보상을 쓰는 강화학습(RLVR)**　[강화학습](#69-reinforcement-learning)에서 배운 정책이 여기서는 다음 토큰을 고르는 확률 분포입니다. 완성한 답을 정답과 대조하고 그 결과를 보상으로 삼아 정책을 갱신합니다.
- **보상과 GRPO**　같은 질문에 대한 여러 답을 채점해 그룹 안에서 상대적으로 좋은 답을 강화합니다. 채점기가 요일만 보고 적용 날짜를 무시하면 모델도 그 허점을 이용할 수 있습니다.
- **그룹 내 차이**　여덟 답의 점수가 모두 같으면 평균을 뺀 값은 전부 0입니다. 이 그룹의 점수로는 어느 답의 생성 확률을 높여야 할지 알 수 없습니다.

**같은 여덟 답을 추론에 쓴다면**　훈련이 끝난 모델을 그대로 두고 풀이 여덟 개를 생성할 수도 있습니다. 검증기가 고른 답을 하나만 내보내는 방식이 Best-of-N입니다. 정답이 후보 안에 있었는지와 검증기가 그 답을 골랐는지를 따로 재고, [응답 시간과 비용](#14-reliability--cost)을 한 번 생성했을 때와 비교합니다.

> **강의** CS336 [검증 가능한 보상](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_16.pdf), TRL [GRPO의 상대적 이점 계산](https://huggingface.co/docs/trl/en/grpo_trainer#computing-the-advantage)<br>
> **추론** CS224N [추론 시 연산량을 늘리는 방법과 Best-of-N](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture13-reasoning-part2.pdf#page=57)
>
> **비교 실험** [CS336 과제 5 본편](https://github.com/stanford-cs336/assignment5-alignment/blob/9aacb4882de65e4788fe0842709bc19386f89ada/cs336_spring2026_assignment5_alignment.pdf)에서 GSM8K 수학 문제로 GRPO 훈련 전후의 정답률을 비교합니다. `GRPO train step`과 5.2절의 RFT를 대조하면 틀린 풀이를 어떻게 다루는지 알 수 있습니다. (GPU 필요)<br>
> **다른 사례** CS312 [로봇이 얻는 보상과 실제로 전진한 거리](https://deep-learning-alchemy.github.io/assets/assignments/a7_exotic_rl.pdf). 훈련에 쓴 점수가 올라도 원하는 행동이 개선되지 않은 사례를 찾습니다. (시뮬레이션은 CPU, 제공된 클라우드 환경은 사용료 발생 가능)

<a id="ai-platform-engineer"></a>

## AI Systems & Inference

**같은 GPU인데 훈련할 때와 서비스할 때 병목이 다른 이유는 무엇일까요?** 훈련에서는 일정 시간에 처리하는 토큰 수가 중요합니다. 사용자는 요청한 뒤 첫 글자가 나올 때까지, 그다음 글자가 이어질 때까지 기다립니다.

- **훈련**　[CS336](https://cs336.stanford.edu/#schedule)에서 [훈련 루프](#67-pytorch-training-loops)의 연산과 메모리 사용량을 측정하고 [9. GPU 커널](#9-gpu-performance)과 [10. 분산 훈련](#10-distributed-training)으로 확장합니다.
- **모델 크기**　한 장의 GPU에 모델이 들어가지 않으면 [11. 양자화와 압축](#11-quantization--compression)으로 메모리를 얼마나 줄일 수 있는지, 답변 품질은 어떻게 달라지는지 확인합니다.
- **추론** [CS349E](https://cs349e.github.io/)는 [토큰 생성](#2-transformers--decoding)을 입력 처리와 반복 생성으로 나눕니다. 과제 본문은 수강생용입니다. 공개된 [vLLM 실습](#12-inference--serving)에서는 서버 부하를 측정합니다. [13. 캐시와 배치 처리](#13-inference-optimization)를 바꾸면 [14. 지연 시간과 비용](#14-reliability--cost)이 어떻게 달라질까요?

[CS107의 힙 할당기](https://web.stanford.edu/class/archive/cs/cs107/cs107.1272/assign6/#implementing-your-own-allocators)에서 배우는 블록 분할과 재사용은 길이가 다른 요청들이 [KV 캐시](#13-inference-optimization)를 나눠 쓸 때 왜 메모리가 낭비되는지 이해하는 데 도움이 됩니다. (CS107 시작 코드는 수강생용)

<a id="2930훈련-가속"></a><a id="2930훈련-가속-선택"></a>

### 9~10　훈련 가속

<a id="29-gpu-performance"></a><a id="ai-시스템과-추론"></a><a id="4부-ai-시스템과-추론"></a><a id="t3-ai-systems--inference"></a><a id="t31-compute--training-systems"></a><a id="t33-kernels--compression"></a><a id="t33-gpu-kernels--compilers"></a><a id="14장gpu-systems--distributed-training"></a><a id="14-gpu-systems--distributed-training"></a>

#### 9. GPU Performance

한 스텝에 연산 60ms와 통신 대기 40ms가 걸립니다. GPU를 늘려 연산만 두 배 빨라지면 **한 스텝은 70ms**입니다.

- **프로파일링**　최초 컴파일 시간을 떼어 내고, 반복 실행 중 연산과 메모리 복사, 통신이 겹치는 구간을 찾습니다.
- **Roofline 모델**　연산량을 최대 연산 성능으로, 전송량을 메모리 대역폭으로 나눕니다. 큰 값이 실행 시간의 하한입니다.
- **메모리 접근과 커널 융합**　연속된 주소를 함께 읽도록 텐서를 배치합니다. 여러 연산을 한 커널로 합치면 중간 결과를 쓰고 다시 읽는 비용이 줄어듭니다.
- **FlashAttention**　Attention을 블록별로 계산하며 softmax에 필요한 통계량을 갱신합니다. 전체 점수 행렬을 GPU 고대역폭 메모리에 저장할 필요가 없습니다.

> **강의** CS336 [GPU 커널과 Triton](https://cs336.stanford.edu/lectures/?trace=lecture_06)<br>
> **교재** How to Scale Your Model [연산 집약도와 대역폭으로 병목 찾기](https://jax-ml.github.io/scaling-book/roofline/)<br>
> **논문** [FlashAttention의 블록 단위 계산](https://arxiv.org/abs/2205.14135)
>
> **구현** [CS336 과제 2](https://github.com/stanford-cs336/assignment2-systems/blob/14e12255ce2f3ef010da1acd844be8aeceaf542d/cs336_assignment2_systems.pdf)에서 FlashAttention 커널을 작성하고 실행 시간을 잽니다. (`flash_forward`, `flash_benchmarking`, GPU 필요)<br>
> **비교** CS149 [CPU의 코어 수와 벡터화에 따른 성능 차이](https://github.com/stanford-cs149/asst1), [처리 순서를 지키는 CUDA 렌더러](https://github.com/stanford-cs149/asst3). 각각 ISPC와 NVIDIA GPU가 필요합니다.<br>
> **심화** CS149 [합성곱과 최댓값 풀링을 한 커널로 결합하기](https://github.com/stanford-cs149/asst4-trainium2). 중간값을 외부 메모리에 쓸 필요가 있는지 살펴봅니다. (AWS Trainium2 필요, 사용료 발생 가능)

<a id="30-distributed-training"></a>

#### 10. Distributed Training

GPU 두 대가 같은 모델로 서로 다른 배치를 처리했습니다. 각자 계산한 기울기를 어떻게 합쳐야 두 모델이 같은 방향으로 바뀔까요?

- **데이터 병렬 처리**　각 GPU가 같은 수의 샘플을 처리하고 평균 손실을 쓴다면 두 기울기의 평균이 전체 배치의 기울기입니다. DDP는 역전파 도중 준비된 기울기부터 통신해 대기 시간을 줄입니다.
- **모델 병렬 처리**　모델을 한 장치에 올릴 수 없다면 한 층 안의 연산을 여러 장치로 나누거나(텐서 병렬), 연속된 층을 묶어 장치마다 다른 구간을 맡깁니다(파이프라인 병렬).
- **중단 후 복구**　체크포인트에 모델 가중치와 옵티마이저 상태, 마지막으로 읽은 데이터 위치를 함께 저장합니다.

> **강의** CS336 [병렬 훈련 구현](https://cs336.stanford.edu/lectures/?trace=lecture_07)<br>
> **실습** PyTorch [DDP 프로세스와 모델 초기화](https://docs.pytorch.org/tutorials/intermediate/ddp_tutorial.html#basic-use-case)를 익힌 뒤 [CS336 과제 2](https://github.com/stanford-cs336/assignment2-systems/blob/14e12255ce2f3ef010da1acd844be8aeceaf542d/cs336_assignment2_systems.pdf)의 `ddp_overlap_individual_parameters` 문제에서 통신과 역전파를 겹쳐 실행하고 시간을 비교합니다. (여러 GPU 필요)

<a id="3134모델-압축과-추론-서비스"></a>

### 11~14　모델 압축과 추론 서비스

가중치가 메모리에 다 들어가지 않으면 압축에 따른 품질 손실부터 측정합니다. 모델이 이미 실행된다면 [12. 추론과 서빙](#12-inference--serving)에서 요청 한 건의 시간을 잽니다.

<a id="31-quantization--compression"></a><a id="t35-quantization--model-compression"></a><a id="15장quantization--compression"></a><a id="15-quantization--compression"></a>

#### 11. Quantization & Compression

70억 개의 가중치를 16비트로 저장하면 14GB, 4비트로 저장하면 3.5GB입니다. **서버 메모리 사용량**에는 변환 계수와 실행 중인 요청의 캐시도 포함됩니다.

- **양자화**　4비트는 값 16개를 구분합니다. 표현 범위가 넓으면 서로 다른 가중치가 같은 값으로 반올림될 수 있습니다.
- **그룹 크기와 이상치**　큰 값 하나가 전체 범위를 넓히면 가중치를 여러 그룹으로 나눠 범위를 따로 정합니다. 그룹이 많아지면 저장할 계수도 늘어납니다.
- **혼합 정밀도**　오차에 민감한 채널이나 연산에는 높은 정밀도를 유지합니다. 낮은 정밀도에서 속도가 얼마나 빨라지는지는 장치와 커널에 따라 달라집니다.
- **희소성**　0인 가중치를 생략하면 남은 값의 위치를 기록해야 합니다. 커널이 해당 패턴을 활용해야 계산량도 줄어듭니다.
- **지식 증류**　교사 모델의 출력 분포나 시연을 작은 모델의 훈련에 씁니다. 같은 크기의 학생 모델을 정답만으로 훈련했을 때와 비교해 증류의 효과를 확인합니다.
- **압축 효과**　같은 입력과 동시 요청 수에서 원본과 압축 모델의 답변 품질, 최대 메모리 사용량, 첫 토큰 지연을 비교합니다.

> **강의** CS224N [지식 증류와 모델 압축](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture10-rag-agents.pdf#page=9), CS349E [저정밀 연산과 희소 모델 읽을거리](https://cs349e.github.io/)<br>
> **논문** [QLoRA](https://arxiv.org/abs/2305.14314)에서 양자화한 모델과 훈련할 어댑터를 결합하는 방법
>
> **계산** MS&E 319 [가중치에 비트 수 배분하기](https://web.stanford.edu/class/msande319/assignments/assignment-2.pdf#page=4). 정해진 메모리 안에서 양자화 오차를 줄이는 배분을 수식으로 구합니다.<br>
> **실습** Hugging Face [양자화 가이드](https://huggingface.co/docs/transformers/quantization/concept_guide), [8비트와 4비트 모델 불러오기](https://huggingface.co/docs/transformers/en/quantization/bitsandbytes) (bitsandbytes 지원 환경 필요), PyTorch [지식 증류 전후 정확도 비교](https://docs.pytorch.org/tutorials/beginner/knowledge_distillation_tutorial.html#knowledge-distillation-run)

<a id="32-inference--serving"></a><a id="t32-serving--decoding"></a><a id="16장inference--serving"></a><a id="16-inference--serving"></a>

#### 12. Inference & Serving

모델을 서비스로 제공하려면 **프로그램 안에서 계산한 결과와 서버에 요청한 결과**가 일치해야 합니다. 그다음에는 동시에 몇 명이 요청해도 제시간에 응답할 수 있는지 측정합니다.

**첫 배포**　[MLflow로 Iris 분류 모델을 훈련](https://mlflow.org/docs/latest/ml/tracking/quickstart/)한 뒤 [모델 저장 단계](https://mlflow.org/docs/latest/ml/tracking/quickstart/#step-5---log-a-model-and-metadata-manually)의 모델 주소(`model_info.model_uri`)를 [추론 서버](https://mlflow.org/docs/latest/ml/deployment/deploy-model-locally/#deploying-inference-server)에 넘깁니다.

- **포트**　실험 기록 서버가 5000번을 쓰고 있다면 추론 서버에는 다른 포트를 지정합니다. 예측 요청도 그 포트로 보냅니다.

- **입력 확인**　서버 문서의 예시는 한 행에 값이 두 개입니다. [Iris 모델](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_iris.html)은 꽃받침과 꽃잎의 길이와 너비를 입력받으므로 네 값이 필요합니다. 훈련 예제의 `X_test`에서 몇 행을 그대로 보내 로컬 예측과 비교합니다. 배포한 뒤에는 [어떤 입력에서 오답이 늘었는지](#40-error-analysis--monitoring) 추적합니다.

**언어 모델 서빙**　초당 생성한 토큰은 늘었는데 사용자가 첫 단어를 더 오래 기다린다면 요청이 머무는 구간을 나눠 봅니다.

- **대기와 Prefill**　서버는 대기열에서 요청을 꺼내 입력 토큰을 한꺼번에 처리합니다. 첫 토큰 지연에는 대기 시간도 포함됩니다.
- **Decode와 KV 캐시**　다음 토큰을 생성할 때 앞 토큰의 키와 값을 재사용합니다. 대화가 길고 동시에 처리하는 요청이 많을수록 캐시에 필요한 메모리가 늘어납니다.
- **모델 구조와 비용**　MHA에서는 쿼리 헤드마다 키와 값 헤드를 따로 둡니다. GQA는 그룹 안에서, MQA는 모든 헤드가 키와 값을 공유해 캐시를 줄입니다. MoE는 토큰마다 일부 전문가만 골라 피드포워드 계산을 맡깁니다.
- **성능 측정**　입력 길이와 동시 요청 수를 따로 바꿔 첫 토큰 지연, 이후 토큰 사이의 간격, 서버 전체의 초당 토큰 수를 기록합니다.

> **강의** CS336 [언어 모델 추론](https://cs336.stanford.edu/lectures/?trace=lecture_10)<br>
> **교재** How to Scale Your Model [입력 처리와 생성 비용 계산](https://jax-ml.github.io/scaling-book/inference/)<br>
> **강의계획** CS349E [일반 추론과 입력 처리, 생성 단계의 분리](https://cs349e.github.io/course_info.html). 과제 목록은 공개되어 있고 문제는 수강생용 Ed에서 배포합니다.
>
> **측정** vLLM으로 [추론 서버를 시작](https://docs.vllm.ai/en/latest/getting_started/quickstart/#online-serving)한 뒤 [지연 시간과 처리량](https://docs.vllm.ai/en/latest/cli/bench/serve/)을 측정합니다. 같은 모델에서 동시 요청 수를 바꿔 봅니다. (모델을 실행할 하드웨어 필요)

여러 요청을 묶을 때 생기는 지연은 [13. 추론 최적화](#13-inference-optimization)에서, 장애가 났을 때 되돌릴 기준은 [14. 서비스 신뢰성과 비용](#14-reliability--cost)에서 살핍니다.

<a id="33-inference-optimization"></a>

#### 13. Inference Optimization

첫 번째 요청은 토큰 10개를, 두 번째 요청은 1,000개를 생성합니다. 먼저 끝난 요청의 자리에 대기 중인 요청을 넣으면 어떤 시간이 줄어들까요?

- **연속 배치**　먼저 끝난 요청의 자리에 새 요청을 넣습니다. 긴 답변이 끝날 때까지 다른 요청이 기다리는 시간을 줄일 수 있습니다.
- **분산 추론**　모델을 여러 벌 복제하면 요청을 나눠 받습니다. 모델 하나를 여러 장치에 나누면 더 큰 모델을 실행할 수 있지만 장치 간 통신이 필요합니다.
- **Speculative Decoding**　작은 모델이 여러 토큰을 제안하고 큰 모델이 한 번에 검증합니다. 수락률이 낮으면 제안 비용이 절약한 시간을 넘어섭니다.

> **논문** [PagedAttention의 KV 캐시 할당 방식](https://arxiv.org/abs/2309.06180)<br>
> **설계안** CS349D [소형 추론 엔진 프로젝트](https://web.stanford.edu/class/cs349d/#coursework)는 텐서 병렬화, 연속 배치와 PagedAttention을 하나의 엔진에 결합하는 잠정 계획입니다.
>
> **더 읽기** [여러 서버에 걸친 추론과 라우팅 주제](https://github.com/cfregly/ai-performance-engineering#chapter-15-multi-node-inference-parallelism-and-routing), [AI Systems Performance Engineering 15장](https://www.oreilly.com/library/view/ai-systems-performance/9798341627772/ch15.html) (구독)

<a id="34-reliability--cost"></a><a id="t34-infrastructure--operations"></a><a id="17장reliability--cost"></a><a id="17-reliability--cost"></a>

#### 14. Reliability & Cost

서버 세 대가 각각 초당 12건을 처리합니다. 초당 30건이 들어올 때 한 대가 멈추면 **1분에 360건이 밀립니다.**

- **용량 계획**　서버가 복구돼도 매초 새로 들어오는 30건을 빼면 6건을 더 처리할 수 있습니다. 요청을 버리거나 재시도하지 않는다면 밀린 작업을 비우는 데 1분이 더 걸립니다.
- **SLI와 SLO**　‘2초 안에 유효한 답을 받은 요청의 비율’이 지표라면 한 달간 99% 이상을 유지하는 것이 목표입니다.
- **오류 예산**　월 10만 건 중 지연이나 오류를 허용하는 한도는 1,000건입니다. 예산 소진 속도에 따라 경보를 설정합니다.
- **부하 제어와 복구**　대기열 길이를 제한하고 재시도 간격을 늘립니다. 복구 직후 새 요청과 재시도가 겹치는지도 살핍니다.
- **모델 롤백**　새 버전이 정상 요청까지 거절한다면 배포 기록에서 이전 모델과 입력 형식을 찾습니다. 이전 버전을 다시 불러온 뒤 같은 요청이 처리되는지와 전체 오류율이 회복됐는지를 확인합니다.
- **전력과 에너지**　서버가 평균 4kW로 3시간 동작하면 12kWh를 씁니다. 같은 요청을 두 서버에서 처리할 때는 최대 전력과 작업을 마칠 때까지 쓴 에너지를 구분합니다.
- **추론 단가**　유휴 시간을 포함한 서버 운영비나 재시도까지 포함한 API 호출료를 성공한 요청 수로 나눕니다.

> **강의 자료** [CS153 Frontier Systems](https://cs153.stanford.edu/) 읽기 목록의 [Compute, Silicon, Scaling, and Energy](https://docs.google.com/document/d/1FzHEHXFNx_aG7ooLFLJcAatoxLsvrKYoBP3H1C-Q6-w/edit)에서 훈련용 클러스터와 추론용 인프라 비교하기<br>
> **계산** MS&E 319 [서비스 기간의 추론 비용까지 더한 훈련 예산](https://web.stanford.edu/class/msande319/assignments/assignment-1.pdf#page=2). [사전훈련 손실](#4-pretraining--scaling-laws)의 목표를 고정하고, 서비스에서 생성할 토큰 수에 따라 총연산량이 가장 작은 모델 크기를 구합니다.
>
> **운영 기준** Google SRE [서비스 목표 정하기](https://sre.google/workbook/implementing-slos/), [오류 예산으로 경보 설정하기](https://sre.google/workbook/alerting-on-slos/), [장애 대응과 인계](https://sre.google/sre-book/managing-incidents/)<br>
> **사례** [게임 서비스의 SLO 문서](https://sre.google/workbook/slo-document/)에서 성공률과 응답 속도의 분모 비교하기<br>
> **실습** MLflow [모델 버전 등록과 운영 버전을 가리키는 별칭 변경](https://mlflow.org/docs/latest/ml/model-registry/workflow/#deploy-and-organize-models-with-aliases-and-tags)

<a id="ai-applications--agents"></a><a id="ai-engineer"></a><a id="3941모델-호출과-응답-검증"></a>

## LLM Applications

**“지난달 심야 택시비는 얼마까지 돌려받나요?”** 모델에 질문만 보내면 어느 시점의 교통비 규정을 적용해야 하는지 알 수 없습니다. 앱은 필요한 정보를 묻고, 맞는 규정을 찾아 모델에 전달하고, 답변의 근거를 확인합니다.

- **한 번의 호출**　[15. 모델 API](#15-model-apis)에 [지시와 예시](#5-prompt--context-engineering)를 보내고 [16. 구조화된 출력](#16-structured-outputs)을 검사합니다. [함수와 자료구조](#58-python--data-structures)를 알면 응답을 코드로 다룰 수 있습니다.
- **문서를 근거로 답하기**　[17. 벡터 검색](#17-embeddings--vector-indexes)이나 [18. 키워드 검색](#18-information-retrieval)으로 근거를 찾습니다. [19. RAG](#19-retrieval-augmented-generation)에서 인용을 확인한 뒤 [20. 검색 개선](#20-advanced-rag)으로 누락을 줄입니다.
- **적용할 규정 고르기**　지출 날짜를 기준으로 [21. 규정의 판본](#21-data-pipelines--lineage)과 [22. 직원의 소속 이력](#22-structured-data--knowledge-graphs)을 대조합니다.
- **비용을 청구하기**　신청에 필요한 정보를 갖추면 [23. 도구 호출](#23-tool-use--execution)로 넘어갑니다. 신청 API에 바로 연결하는 경우에는 검색기가 필요하지 않습니다.

[CS124 실습](https://github.com/cs124/labs/blob/main/Lab3_InformationRetrieval.md)에서는 같은 질의에 키워드 검색과 벡터 검색이 어떤 문서를 돌려주는지 비교합니다. [CS224G 강의](https://web.stanford.edu/class/cs224g/schedule.html)는 [검색이 필요한 질문](https://web.stanford.edu/class/cs224g/lectures/CS%20224G%202026%20Lecture%205%20-%20Context%20Engineering.pdf#page=18)을 구분하고, [CS224V 과제](https://web.stanford.edu/class/cs224v/cs224v_2026_hw1.pdf)는 저장된 응답을 읽어 오류가 검색에서 생겼는지 추론에서 생겼는지 가립니다.

[CS145 프로젝트 2](#course-cs145)는 두 가지 중 하나를 고릅니다. [NanoMem](https://cs145.web.app/projects/project2-memory.html#setup)은 코드 조각 1,000개와 웹 문단 1,000개를 SQLite로 검색하는 실험부터 시작합니다. (CPU 가능) [NanoQuery](https://cs145.web.app/projects/project2-science.html)는 문서에 나오는 대상과 표의 행을 연결합니다. (Spark, Google 계정과 BigQuery 필요)

### 15~16　모델 호출과 응답 검증

<a id="39-model-apis"></a><a id="검색과-근거-기반-응답"></a><a id="6부-검색과-근거-기반-응답"></a><a id="t4-applications--agents"></a><a id="t41-ai-application-engineering"></a><a id="23장model-apis"></a><a id="23-model-apis"></a>

#### 15. Model APIs

“심야 택시비 한도는 얼마인가요?”라고 물었더니 회사 규정과 다른 답이 왔습니다. 먼저 앱에서 모델로 실제 전송한 내용을 살펴봅니다.

- **요청과 응답**　앱은 모델 API에 모델 이름과 메시지 목록을 보냅니다. ‘7월에 쓴 심야 택시비의 한도를 원 단위로 알려 줘’라는 질문과 규정을 함께 보내고, 응답에서 금액을 읽습니다. 결과가 달라지면 모델 버전과 생성 설정도 대조합니다.
- **HTTP와 JSON**　서버 주소와 메서드, 요청 본문을 구분합니다. 응답 상태가 200이어도 질문에 대한 답이 맞는지는 본문과 규정을 대조해야 합니다.
- **스트리밍과 재시도**　응답 조각을 화면에 보여 주는 시점과 정산을 실행할 시점을 분리합니다. 전송이 끊기면 이미 처리된 요청인지 확인한 뒤 다시 보냅니다.

> **실습** Ollama [대화 API 요청과 응답](https://docs.ollama.com/api/chat)에서 `messages`와 `message.content` 비교하기. [로컬 실행](https://docs.ollama.com/quickstart)에는 Ollama 설치와 모델 다운로드가 필요합니다.<br>
> **명세** [RFC 9110의 멱등성과 재시도](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2)

<a id="41-structured-outputs"></a>

#### 16. Structured Outputs

교통비 도우미가 ‘7만 원’을 읽고 금액을 `7`로 반환했습니다. JSON 검사도 통과했습니다. **숫자 형식은 맞지만 단위가 빠졌습니다.**

- **구조화된 출력**　JSON Schema로 필수 필드와 자료형, 허용 통화를 검사합니다. `amount_krw`가 정수여도 원문의 ‘7만 원’을 `70000`으로 환산했는지는 따로 대조해야 합니다.
- **검증 실패**　필드가 빠졌다면 재요청할 수 있습니다. 지출일을 모르거나 서로 다른 판본이 섞였다면 원본부터 다시 확인합니다. 모르는 금액을 0원으로 정산하지 않도록 미확인 상태를 따로 둡니다.

> **명세** [JSON Schema의 객체와 필수 필드](https://json-schema.org/understanding-json-schema/reference/object)<br>
> **실습** Ollama [스키마에 맞춰 JSON 생성하기](https://docs.ollama.com/capabilities/structured-outputs#generating-structured-json-with-a-schema) (로컬 모델 필요), [Pydantic으로 입력 검증하기](https://docs.pydantic.dev/latest/concepts/models/)

**규정을 찾으려면** [17. 벡터 검색](#17-embeddings--vector-indexes)이나 [18. 키워드 검색](#18-information-retrieval)으로, **예약을 실행하려면** [23. 도구 호출](#23-tool-use--execution)로 넘어갑니다.

<a id="4245문서-검색과-rag"></a>

### 17~20　문서 검색과 RAG

검색 방식 하나로도 [19. RAG](#19-retrieval-augmented-generation)를 구현할 수 있습니다. 단어가 비슷한 문서와 뜻이 비슷한 문서가 서로 다를 때 [20. 하이브리드 검색](#20-advanced-rag)에서 두 결과를 합칩니다.

<a id="42-embeddings--vector-indexes"></a>

#### 17. Embeddings & Vector Indexes

질문에는 ‘심야 택시비’, 규정에는 ‘야간 귀가 교통비’라고 쓰여 있습니다. 같은 단어가 하나도 없어도 관련 문서를 찾을 수 있을까요?

- **밀집 검색(Dense Retrieval)**　질문과 조항을 벡터로 바꿉니다. 의미가 가까우면 ‘심야’로 ‘야간’을 찾을 수 있습니다.
- **유사도와 색인**　질문과 문서 벡터의 길이를 1로 맞추면 [내적](#61-linear-algebra--numpy)으로 코사인 유사도를 구할 수 있습니다. 모든 벡터를 비교한 결과를 기준으로 근사 검색이 놓친 문서를 셉니다.
- **LSH**　가까운 벡터일수록 같은 바구니에 들어갈 확률이 높은 해시 함수를 씁니다. 질문과 같은 바구니에 들어온 후보만 비교하면 탐색량이 줄지만 경계 양쪽의 이웃은 놓칠 수 있습니다.
- **HNSW**　벡터의 이웃 관계를 여러 층의 그래프로 만듭니다. 상위 층에서 넓게 이동하고 하위 층에서 가까운 후보를 좁힙니다. 덜 탐색하면 실제 최근접 이웃을 놓칠 수 있습니다.

> **결과 읽기** [문장 검색 예제](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html#manual-implementation)에서 신경망의 작동 원리를 물었더니 유래를 설명한 문장이 1위입니다. 나머지 네 문장에 더 나은 근거가 있는지 비교합니다. (결과 공개, 재현은 Python과 임베딩 모델 필요)<br>
> **논문** [HNSW의 그래프 탐색 방식](https://arxiv.org/abs/1603.09320)
>
> **실습** [multilingual-e5로 검색 벡터 만들기](https://huggingface.co/intfloat/multilingual-e5-small/blob/614241f622f53c4eeff9890bdc4f31cfecc418b3/README.md#usage), Faiss [벡터를 색인하고 최근접 이웃 찾기](https://github.com/facebookresearch/faiss/wiki/Getting-started)<br>
> **비교** CS145 [전수 검색과 근사 색인](https://cs145.web.app/Module2-Systems/case-study-vectordb.html)을 읽고, 선택 프로젝트 NanoMem의 [LSH 실험](https://cs145.web.app/projects/project2-memory.html#phase-2)에서 후보 수를 줄였을 때 상위 5건의 재현율을 비교합니다.<br>
> **심화** CS246 [과제 1의 LSH 근사 검색](https://web.stanford.edu/class/cs246/homework/hw1-bundle.zip)과 전수 검색을 비교합니다. (ZIP, 약 39MB)

규정 번호처럼 정확한 표기가 중요하면 [키워드 검색](#18-information-retrieval)을 함께 씁니다. 필요한 조항을 찾았다면 [해당 조항을 근거로 답하는 단계](#19-retrieval-augmented-generation)로 넘어갑니다.

<a id="43-information-retrieval"></a><a id="t13-retrieval--knowledge"></a><a id="t13-information-retrieval"></a><a id="24장information-retrieval"></a><a id="24-information-retrieval"></a>

#### 18. Information Retrieval

규정 번호 ‘TR-104’로 검색했는데 비슷한 교통비 규정만 나옵니다. **정확한 식별자**를 찾을 때는 글자와 숫자가 어떻게 색인됐는지부터 확인합니다.

- **문서 분할과 역색인**　문서를 조항별로 나누고 단어마다 등장한 조항과 위치를 기록합니다. 두 단어가 모두 들어간 조항은 두 [문서 집합의 교집합](#58-python--data-structures)으로 찾습니다. 예외 조항이 어느 규정에 속하는지 알 수 있도록 제목을 함께 남깁니다.
- **TF-IDF**　한 조항에서 자주 나오고 다른 조항에서는 드문 단어에 높은 가중치를 줍니다. 거의 모든 조항에 나오는 ‘비용’보다 일부에만 나오는 ‘심야’가 순위를 가르는 데 유용합니다.
- **BM25**　‘심야’가 10번 등장해도 1번 나왔을 때의 10배를 주지는 않습니다. 단어가 반복될수록 추가 점수를 줄이고 평균 문서 길이에 비해 조항이 얼마나 긴지도 반영합니다.
- **검색 평가**　관련 문서가 총 4건이고 상위 5건에 그중 3건이 들었다면 Precision@5는 3/5, Recall@5는 3/4입니다.

> **강의** CS329Z [문서 분할](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=24), [BM25 수식](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=41), [검색 지표](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=45)<br>
> **교재** Jurafsky와 Martin [역색인과 문서 점수](https://web.stanford.edu/~jurafsky/slp3/11.pdf#page=3), [검색 성능을 재는 방법](https://web.stanford.edu/~jurafsky/slp3/11.pdf#page=10)
>
> **기초 구현** CS106B [역색인 과제](https://web.stanford.edu/class/archive/cs/cs106b/cs106b.1272/assignments/2-adt-searchengine#3-create-inverted-index-in-buildindex)에서 두 단어가 모두 들어간 문서를 찾습니다. ([시작 코드](https://web.stanford.edu/class/archive/cs/cs106b/cs106b.1272/assignments/2-adt/#getting-started), C++과 Qt Creator)<br>
> **순위 계산** CS124 [TF-IDF와 벡터 검색 실습](https://github.com/cs124/labs/blob/main/Lab3_InformationRetrieval.md)에서 ‘apple’로 ‘pineapple’을 찾는지 비교합니다. [과제 3](https://github.com/cs124/pa3-information-retrieval)에서는 역색인과 TF-IDF 순위 함수를 구현합니다.<br>
> **BM25 구현** [CS329Z HW1 문제 3](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf)에서 역색인을 만들고 단어의 출현 빈도와 문서 길이로 이메일의 검색 점수를 계산합니다. 모델 호출은 필요 없습니다.
>
> **성능 비교** CS145의 선택 프로젝트 NanoMem에서 [직접 만든 BM25와 SQLite FTS5](https://cs145.web.app/projects/project2-memory.html#phase-1)에 같은 질의를 보내고 상위 5건의 재현율을 비교합니다. (작은 데이터는 CPU 가능)

<a id="44-retrieval-augmented-generation"></a><a id="t42-knowledge-applications"></a><a id="25장retrieval-augmented-generation"></a><a id="25-retrieval-augmented-generation"></a>

#### 19. Retrieval-Augmented Generation

검색 증강 생성(RAG)은 검색한 문서를 모델에 건네 그 내용을 근거로 답하게 하는 방식입니다. 검색 결과에 ‘6월부터 한도 7만 원’인 개정판이 있는데 도우미는 7월 한도가 5만 원이라고 답했습니다. **모델이 실제로 읽은 조항은 어느 판본일까요?**

- **근거 선택**　열람 권한과 지출일, 적용 대상을 확인합니다. 점수가 높은 구판도 7월 지출에 적용할 수 없다면 제외합니다.
- **문맥 구성**　한도와 예외 조항에 출처와 버전을 붙여 함께 전달합니다. 입력 길이를 맞추느라 잘린 조항은 무엇인지 기록합니다.
- **근거에 충실한 생성**　답변의 금액과 조건이 인용한 구절에서 나오는지 대조합니다. 7만 원을 맞혔어도 5만 원이라고 적힌 구판을 인용했다면 근거가 틀렸습니다.

> **교재** Speech and Language Processing [문서를 검색해 답을 생성하는 구조](https://web.stanford.edu/~jurafsky/slp3/11.pdf#page=16)<br>
> **논문** [RAG의 검색과 생성 구조](https://arxiv.org/abs/2005.11401)
>
> **실습** Hugging Face [GitHub 이슈 수집하기](https://huggingface.co/learn/cookbook/en/rag_zephyr_langchain#prepare-the-data) (개인 액세스 토큰 필요), [문서를 임베딩하고 검색 결과를 모델에 전달하기](https://huggingface.co/learn/cookbook/en/rag_zephyr_langchain#create-the-embeddings--retriever) (전체 실행은 GPU 권장)<br>
> **구현** [CS329Z HW1 문제 4](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf)에서는 첫 이메일에서 찾은 이름으로 다시 검색합니다. 두 이메일에 흩어진 단서를 모아 답을 만듭니다. (실제 모델 호출에는 API 키 필요)

<a id="45-advanced-rag"></a>

#### 20. Advanced RAG

키워드로 찾은 규정과 벡터로 찾은 규정이 다릅니다. 두 결과를 합치면 개정판이 항상 위로 올라올까요?

- **하이브리드 검색**　규정 번호는 키워드 검색으로, 표현이 다른 예외 조항은 벡터 검색으로 찾습니다.
- **순위 결합**　Reciprocal Rank Fusion(RRF)은 문서가 등장한 목록마다 `1 / (k + 순위)`를 더합니다. 예를 들어 `k = 60`이면 두 목록에서 각각 1위와 2위인 구판은 `1/61 + 1/62`점입니다. 한 목록에서만 1위인 개정판은 `1/61`점이라 구판에 밀립니다.
- **재순위화**　후보마다 질문과 본문을 함께 읽어 순위를 다시 매깁니다. 예외 규정이 4위라면 5건을 넘길 때는 살릴 수 있지만 3건만 넘기면 기회가 없습니다.
- **실패 분석**　개정판이 후보에도 없으면 검색을, 후보에는 있지만 입력에서 빠졌다면 문맥 구성을 살핍니다. 입력에 정확한 조항이 있는데도 틀렸을 때는 모델이 그 조항을 어떻게 해석했는지 확인합니다.
- **검색과 답변의 평가**　후보를 두 건에서 세 건으로 늘려 개정판을 찾았어도 답변은 여전히 5만 원일 수 있습니다. [검색 재현율](#18-information-retrieval), 금액의 정확도, 인용한 조항이 답을 뒷받침하는 비율을 [따로 채점](#38-model--agent-evaluation)합니다.

> **강의** CS329Z [검색 순위 결합](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=49), [RAG 실패 유형](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=63), CS224N [검색 문서 수에 따른 재현율과 답변 정확도](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture10-rag-agents.pdf#page=24)<br>
> **논문** [RAGAS의 검색 품질과 답변 충실도 평가](https://arxiv.org/abs/2309.15217)
>
> **예제** CS329Z [재순위화](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=50), Hands-On Large Language Models [재순위화 전후 비교하기](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models/blob/main/chapter08/Chapter%208%20-%20Semantic%20Search.ipynb)<br>
> **실습** Hugging Face Cookbook [분할과 재순위화 조건 바꾸기](https://huggingface.co/learn/cookbook/en/advanced_rag). 일부 평가에는 API가 필요합니다.<br>
> **성능 비교** CS145 선택 프로젝트 NanoMem의 [키워드 검색과 벡터 검색 순위 결합](https://cs145.web.app/projects/project2-memory.html#phase-3), [품질과 지연 시간 비교](https://cs145.web.app/projects/project2-memory.html#phase-4). 검색이 좋아진 뒤에도 답이 틀리면 [40. 오류 분석](#40-error-analysis--monitoring)에서 실패 원인을 좁힙니다.

<a id="4647데이터-관리-선택"></a>

### 21~22　검색할 데이터 관리

검색 순위를 바꿔도 구판이 계속 나오면 문서의 갱신 이력을, 부서에 따라 답이 달라지면 직원과 부서의 관계를 확인합니다.

<a id="46-data-pipelines--lineage"></a><a id="t1-data--knowledge"></a><a id="t12-storage--pipelines"></a><a id="22장data-pipelines--lineage"></a><a id="22-data-pipelines--lineage"></a>

#### 21. Data Pipelines & Lineage

심야 교통비 한도가 6월에 5만 원에서 7만 원으로 올랐습니다. 7월에도 구판이 보이면 **개정판이 거친 경로**를 추적합니다.

- **수집과 변환**　개정판 원본에 7만 원이 있는지, 추출된 텍스트에도 금액이 남았는지 대조합니다. 표를 읽는 코드가 문제라면 저장해 둔 원문에서 변환만 다시 실행합니다.
- **문서 ID와 버전**　같은 규정의 두 판본에 공통 문서 ID를 부여하고 버전과 조항 번호를 따로 둡니다. 검색 결과만으로도 인용한 원문을 찾을 수 있습니다.
- **데이터 계보**　수집한 파일에서 추출 작업을 거쳐 검색 색인이 만들어지기까지 각 실행의 입력과 출력을 기록합니다. 색인이 구판을 사용한 시점을 찾는 단서입니다.
- **멱등성과 재처리**　같은 판본을 두 번 처리해도 검색 결과에 같은 조항이 중복되지 않게 합니다. 삭제된 문단이 최신 색인에 남지 않는지도 확인합니다.
- **유효 기간**　7월에 물어도 지출일이 5월이면 구판이 필요합니다. 수집일과 시행일을 구분해 지출일에 유효한 판본을 고릅니다.
- **데이터 테스트**　예약 변경 이력은 이벤트 ID가 유일하고 비어 있지 않아야 합니다. 방 번호는 회의실 목록에 있어야 합니다. 같은 취소 기록을 두 번 읽어도 빈방 수가 달라지지 않는지는 재처리 전후에 따로 비교합니다.

> **강의** CS145 [데이터 품질과 관측](https://cs145.web.app/Module6-Data-Systems/data-quality.html). 한 도시에서만 요금 필드가 사라졌을 때 전체 합계와 도시별 결측률 중 무엇이 이상을 드러낼까요?<br>
> **논문** [Datasheets for Datasets](https://arxiv.org/abs/1803.09010)에서 변경 이력과 관리 책임을 기록하는 항목 읽기
>
> **검사** dbt [중복, 결측, 다른 표에 없는 키 검사하기](https://docs.getdbt.com/docs/build/data-tests#generic-data-tests)<br>
> **실행 순서** Apache Airflow [수집, 변환, 적재의 의존성과 재시도 설정하기](https://airflow.apache.org/docs/apache-airflow/stable/tutorial/taskflow.html)<br>
> **이력 추적** OpenLineage [객체 모델](https://openlineage.io/docs/spec/object-model/)을 보고 [Docker로 작업과 데이터셋 연결하기](https://openlineage.io/getting-started/)

이 데이터를 [모델 훈련](#3-training-data)에 쓴다면 같은 문서의 다른 판본이 평가셋에도 있는지 확인합니다. 검색에 쓴다면 [현재 유효한 판본의 순위](#20-advanced-rag)가 바뀌었는지 봅니다.

<a id="47-structured-data--knowledge-graphs"></a><a id="t14-knowledge-representation--querying"></a><a id="26장structured-data--knowledge-graphs"></a><a id="26-structured-data--knowledge-graphs"></a>

#### 22. Structured Data & Knowledge Graphs

직원이 7월 1일에 팀을 옮겼습니다. 6월 30일과 7월 2일의 택시비를 한 번에 청구하면 **각 영수증에 어느 팀의 규정을 적용할까요?**

- **개체 식별**　동명이인은 직원 ID로 구분합니다. 인사 시스템과 정산 시스템의 ID가 다르면 같은 직원을 가리키는 키를 연결합니다.
- **관계와 방향**　직원과 팀의 소속 관계에 시작일과 종료일을 둡니다. 현재 소속만 저장했다면 6월의 팀을 복원하기 어렵습니다.
- **그래프 질의**　직원에서 지출일 당시 소속 팀으로, 팀에서 적용 규정으로 연결을 따라갑니다. 같은 규정으로 이어지는 경로도 여러 개일 수 있습니다.
- **표와 텍스트**　날짜와 합계는 표에서 계산하고 ‘대중교통 운행 종료 후’ 같은 예외는 해당 판본의 조항에서 읽습니다.
- **조인과 집계**　영수증 한 건에 관련 조항이 두 개면 조인 결과는 두 행입니다. 이대로 합산하면 3만 원이 6만 원이 되므로 지출 ID별로 금액을 한 번씩만 셉니다.

> **강의** CS224V [개체와 관계를 그래프 질의로 표현하기](https://web.stanford.edu/class/cs224v/lectures_2026/l-agentic.pdf#page=13), [표와 텍스트를 함께 조회하기](https://web.stanford.edu/class/cs224v/lectures_2026/l-new-suql.pdf#page=16)<br>
> **논문** [SUQL의 정형 데이터와 자유 형식 텍스트 결합](https://arxiv.org/abs/2311.09818)
>
> **실습** [PostgreSQL 조인](https://www.postgresql.org/docs/current/tutorial-join.html), [Wikidata SPARQL 튜토리얼](https://www.wikidata.org/wiki/Wikidata:SPARQL_tutorial)<br>
> **선택 프로젝트** CS145 [NanoQuery의 문서와 행 연결](https://cs145.web.app/projects/project2-science.html#document-mapping). 문서에서 찾은 대상과 표의 행이 같은 개체인지 표본을 뽑아 확인합니다. (Spark, BigQuery, Google 계정 필요)

조인 전후로 고유한 ID 수와 금액 합계를 대조합니다. 반복하는 집계는 [파이프라인에서 검사](#21-data-pipelines--lineage)합니다. 실험 데이터를 분석한다면 [어떤 단위로 표본을 뽑았는지](#62-probability--uncertainty) 확인한 뒤 [두 집단의 비율](#39-statistical-comparison)을 비교합니다.

<a id="4850도구-실행"></a>

## Agent Engineering

**“내일 두 시에 회의실을 잡아 줘”라는 요청에 모델이 예약 함수를 골랐습니다. 실제로 방이 잡혔을까요?** 모델의 제안, 프로그램이 허용한 호출, 서비스에 남은 결과를 구별해야 합니다.

- **실행**　[출력 형식](#16-structured-outputs)으로 인자를 검사하고 [사용자 권한](#30-software-design--access-control)을 확인한 뒤 [23. 도구 호출](#23-tool-use--execution)을 실행합니다.
- **제어**　[24. 실행 루프](#24-agent-architecture)가 도구 응답을 읽고, [25. 계획과 복구](#25-planning--recovery)에서 재시도할지 사용자에게 물을지 결정합니다.
- **확장**　지난 작업을 이어 가는 [26. 메모리](#26-agent-memory), 일을 나누는 [27. 멀티 에이전트](#27-multi-agent-systems), 개발 도구를 쓰는 [28. 코딩 에이전트](#28-coding--computer-use), 개입 시점을 정하는 [29. 선제적 에이전트](#29-proactive-agents)로 갈라집니다.

[CS329Z 강의](https://cs329z.stanford.edu/#schedule)에서는 누가 다음 행동을 결정하는지에 따라 워크플로와 에이전트를 구분합니다. [공식 선수지식](https://cs329z.stanford.edu/logistics.html#logistics)은 CS224N, CS224U, CS224V, CS336 중 한 과목 또는 이에 준하는 자연어 처리 지식입니다.

- **[HW1 검색과 도구 호출](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf)** 먼저 코드가 정한 순서로 이메일을 분류하고 [BM25](#18-information-retrieval)로 단서를 찾습니다. 이어서 [모델이 다음 도구를 고르는 루프](#24-agent-architecture)를 구현하고, 사용자 승인과 세션 간 기억을 추가합니다. 기본 테스트는 모델 없이 실행할 수 있습니다. 실제 모델 호출에는 API 키가 필요합니다.
- **[HW2 과업과 채점기](https://github.com/cs329z/assignment2-evals/blob/3a649d8da0dc6cb0422e6ce7ce7068c3b98be1db/cs329z_assignment2_evaluation.pdf)** 별도의 터미널 환경에서 에이전트를 실행합니다. [38. 결과 검증](#38-model--agent-evaluation)에서는 직접 설계한 과업의 성공을 파일과 실행 결과로 판별하고 실패한 기록을 분석합니다. (Docker와 모델 API 필요)
- **[학기 프로젝트](https://cs329z.stanford.edu/project.html)** 두 과제와 병행합니다. 비교할 기준을 먼저 정하고, 실패한 실행과 평가 절차를 다른 사람이 재현할 수 있도록 남깁니다.

### 23~25　도구 호출과 실행 제어

<a id="48-tool-use--execution"></a><a id="에이전트-설계와-실행"></a><a id="7부-에이전트-설계와-실행"></a><a id="t43-agent-systems"></a><a id="27장tool-use--execution"></a><a id="27-tool-use--execution"></a>

#### 23. Tool Use & Execution

“두 시에 빈방이 있나요?”에는 조회 결과로 답할 수 있습니다. “그 방을 예약해 주세요”에는 **예약 대장의 변경**이 필요합니다. 에이전트는 조회 결과를 보고 예약을 요청할지, 다른 시각을 제안할지 결정합니다.

- **도구 명세**　조회와 예약을 별도 도구로 정의합니다. 이름과 설명, 필수 인자, 반환값, 실행하면 바뀌는 상태를 적습니다.
- **Function Calling**　실행기는 모델이 제안한 도구와 인자를 점검합니다. 슬롯 ID 형식과 실제 방, 예약 시각을 각각 확인합니다.
- **Model Context Protocol**　MCP 클라이언트는 서버에 도구 목록을 요청하고 이름과 인자를 보내 도구를 호출합니다. 목록에 보이는 도구도 실행 권한이 따로 필요합니다.
- **권한과 승인**　서버는 사용자의 예약 권한을 검사하고 실행 직전에 승인받은 방과 시각을 대조합니다. 두 시가 매진됐다고 세 시 방을 대신 예약할 수는 없습니다.

> **강의** CS329Z [도구 명세와 함수 호출](https://web.stanford.edu/class/cs329z/slides/lecture04.pdf#page=50)<br>
> **명세** MCP [도구 목록 조회](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#listing-tools), [호출 메시지](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#calling-tools)
>
> **실습** Ollama [모델이 요청한 도시와 예제 함수가 돌려준 기온 비교하기](https://docs.ollama.com/capabilities/tool-calling#calling-a-single-tool) (도구 호출을 지원하는 로컬 모델 필요)<br>
> **구현** [CS329Z HW1 문제 5~8](#18-information-retrieval)에서 [BM25 검색기](#18-information-retrieval)를 도구로 등록하고 호출 규약을 정합니다. 문제 13에서는 사용자가 실행을 거절했을 때의 동작을 구현합니다.<br>
> **실행 환경** [HW1 기본 테스트](https://github.com/cs329z/assignment1-harness/tree/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3)는 Python 3.11 이상과 uv로 모델 없이 실행합니다. 구현 전에는 `NotImplementedError`가 납니다. 실제 모델 평가에는 API 키가 필요하고 호출 비용이 들 수 있습니다.
>
> **다른 사례** CS124 [영화 추천과 웹 검색 도구](https://github.com/cs124/pa7-agent). 이미 제공된 에이전트에 협업 필터링과 외부 검색을 연결합니다. (Together와 SerpAPI 키 필요, 호출 비용 발생 가능)<br>
> **더 읽기** [고객 지원 에이전트 예제](https://github.com/michaelalbada/BuildingApplicationsWithAIAgents#examples)와 [Building Applications with AI Agents 4장](https://www.oreilly.com/library/view/building-applications-with/9781098176495/ch04.html) (본문 구독)

[CS123의 로봇 실습](https://cs123-stanford.readthedocs.io/en/latest/schedule/labs/fall-26/lab-6.html#how-gemini-pupper-works)에서 “앞으로 가”라는 말을 들으면 Gemini가 이동 도구를 호출합니다. 다리를 움직이는 일은 [별도로 훈련한 보행 정책](#로보틱스)이 맡습니다. 로봇이 제자리에 멈춰 있어도 도구가 성공을 반환하면 모델은 걸었다고 답할 수 있습니다. (실행에는 Pupper와 Gemini API 키 필요)

<a id="49-agent-architecture"></a>

#### 24. Agent Architecture

빈방 조회 결과가 비어 있습니다. 다른 시간을 다시 조회할지, 날짜를 바꿀지 사용자에게 물어볼지 누가 정할까요?

- **워크플로와 에이전트**　조회와 승인 순서를 고정하면 프로그램이 다음 단계를 정합니다. 가능한 도구와 제약을 주고 모델이 관찰 결과에 따라 다음 행동을 선택하게 할 수도 있습니다. 어느 쪽이든 실행 여부는 프로그램이 권한을 확인한 뒤 결정합니다.
- **실행 루프**　도구 응답을 다음 입력에 넣습니다. 예약이 확정되면 종료하고, 대안에 대한 동의가 필요하면 사용자에게 묻습니다. 시간과 호출 횟수에도 상한을 둡니다.
- **Agent Harness**　모델을 감싸는 실행 프로그램입니다. 어떤 도구를 보여 줄지, 대화가 길어지면 무엇을 남길지, 언제 실행을 멈출지 정합니다. 모델을 그대로 두고도 이 설정에 따라 성공률이 달라집니다.
- **실행 기록**　제안한 호출과 실제 인자, 응답과 저장 결과를 요청 ID로 묶습니다. [채점기](#38-model--agent-evaluation)는 이 ID로 예약 건수를 확인합니다. 기록할 때는 [개인정보 노출](#42-safety--privacy)을 줄이기 위해 불필요한 필드를 제외합니다.

> **강의** CS224G [여러 단계를 연결하는 워크플로 패턴](https://web.stanford.edu/class/cs224g/lectures/CS%20224G%202026%20Lecture%207%20-%20Agent%20Orchestration%20&%20Workflow%20Design.pdf#page=20), CS329Z [코드와 모델이 제어권을 나누는 방식](https://web.stanford.edu/class/cs329z/slides/lecture05.pdf#page=14), [실행 환경의 설계 선택](https://web.stanford.edu/class/cs329z/slides/lecture05.pdf#page=81)<br>
> **해설과 실습** Anthropic [워크플로와 에이전트의 차이](https://www.anthropic.com/research/building-effective-agents#building-blocks-workflows-and-agents), Ollama [도구 결과를 모델에 돌려주고 다음 호출 받기](https://docs.ollama.com/capabilities/tool-calling#multi-turn-tool-calling-agent-loop) (로컬 모델 필요)
>
> **구현** [CS329Z HW1 문제 7과 11](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf)에서 도구 호출 루프를 만들고, 실행 기록이 길어지면 다음 판단에 필요한 정보를 남겨 문맥을 압축합니다.<br>
> **비교 과제** CS224V [ReAct 에이전트를 만들고 여러 에이전트를 연결하기](https://web.stanford.edu/class/cs224v/cs224v_2026_hw2.pdf). 전반부는 모델 API 키가 필요하고, 후반부의 조건 판정 분석은 저장된 응답을 사용합니다.<br>
> **더 읽기** [Evals for AI Engineers](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/ch08.html) 8장 (구독)

<a id="50-planning--recovery"></a><a id="t44-advanced--self-improving-agents"></a><a id="t44-long-horizon-execution--search"></a><a id="28장planning--recovery"></a><a id="28-planning--recovery"></a>

#### 25. Planning & Recovery

예약 요청을 보낸 직후 연결이 끊겼습니다. 메시지가 없어도 예약은 끝났을 수 있습니다. **다시 실행해도 될까요?**

- **워크플로와 계획**　조회, 승인, 예약 순서는 코드로 고정합니다. 조회 결과가 비어 있을 때 날짜를 바꿀지 다른 방을 찾을지는 사용자의 조건에 따라 결정합니다.
- **ReAct와 재검색**　도구 실행 결과를 보고 다음 행동을 고릅니다. 같은 검색만 반복된다면 누락된 조건을 찾아 질문을 바꾸거나 사용자에게 확인합니다.
- **계획 탐색**　두 시의 다른 방과 세 시의 같은 방을 후보로 비교할 수 있습니다. 실제 예약을 만들어 버리는 도구는 후보 평가 중에 모의 실행으로 대체합니다.
- **체크포인트**　어디까지 진행했는지, 어떤 조건을 승인받았는지, 외부 서비스에 보낸 요청 ID가 무엇인지 저장합니다. 재개할 때 그 ID로 예약 상태를 조회합니다.
- **멱등 키와 재시도**　이미 예약됐다면 기존 결과를 반환합니다. 재시도가 필요하면 서비스가 보장하는 범위 안에서 같은 요청에 같은 멱등 키를 사용해 중복 처리를 막습니다.

> **강의** CS329Z [작업 분해와 라우팅](https://web.stanford.edu/class/cs329z/slides/lecture06.pdf#page=15), CS329A [도구 피드백과 계획 탐색 읽을거리](https://cs329a.stanford.edu/#schedule)<br>
> **논문** [ReAct의 관찰과 행동](https://arxiv.org/abs/2210.03629), [Language Agent Tree Search의 경로 비교](https://arxiv.org/html/2310.04406v3#alg1)
>
> **예제** LangGraph [작업 상태 저장하기](https://docs.langchain.com/oss/python/langgraph/thinking-in-langgraph), Stripe [응답을 잃은 요청의 재시도 조건](https://docs.stripe.com/error-low-level#network-errors)<br>
> **실습** CS224G의 [SQL 에이전트 예제](https://github.com/LeonieFreisinger/pydanticai-base-agent#modelretry-in-action)에서 문법 오류와 허용 목록에 없는 테이블을 구분합니다. Python 3.12와 OpenAI API 키가 필요하며 호출 비용이 들 수 있습니다.<br>
> **더 읽기** [Building Applications with AI Agents](https://www.oreilly.com/library/view/building-applications-with/9781098176495/ch05.html) 5장, 오케스트레이션 (구독)

재시도한 요청이 예약 대장에 정확히 한 번 남았는지는 [38. 모델과 에이전트 채점](#38-model--agent-evaluation)에서 확인합니다.

<a id="5153에이전트-확장-선택"></a>

### 26~29　메모리, 협업과 자율 실행

[실행 루프](#24-agent-architecture)를 바탕으로 어떤 정보를 남길지, 누구에게 일을 넘길지, 언제 먼저 행동할지 따로 정합니다.

<a id="51-agent-memory"></a><a id="t45-agent-state--memory"></a><a id="29장memory--multi-agent-systems"></a><a id="29-memory--multi-agent-systems"></a>

#### 26. Agent Memory

“평소엔 오전이 좋지만 오늘은 오후 두 시로 해 주세요.” 예약 담당자에게 **오전 선호만 넘기면** 이번 요청이 뒤바뀝니다.

- **작업 상태와 장기 기억**　오늘 두 시라는 지시와 승인 여부는 이번 작업에 속합니다. 다음 예약에도 쓸 선호에는 출처, 보존 기간과 정정 방법을 둡니다.
- **기억의 계층과 회수**　현재 지시는 문맥에 두고 긴 기록은 외부 저장소에서 찾아옵니다. 요약에서 ‘오늘은’이라는 조건이 빠지면 원문을 대조할 수 있어야 합니다.
- **사용자 모델과 갱신**　오전에만 빈방이 있었다면 과거의 예약 기록만으로 오전을 선호한다고 단정하기 어렵습니다. 사용자가 선호를 고친 뒤에는 이전 정보가 계속 검색되는지도 봅니다.

> **강의** CS329Z [메모리 계층](https://web.stanford.edu/class/cs329z/slides/lecture07.pdf#page=42), [기억 갱신](https://web.stanford.edu/class/cs329z/slides/lecture07.pdf#page=57)<br>
> **논문** [MemGPT의 계층형 메모리](https://arxiv.org/abs/2310.08560)
>
> **실습** LangGraph [대화별 상태와 여러 대화에 걸쳐 사용할 기억 저장하기](https://docs.langchain.com/oss/python/langgraph/add-memory)<br>
> **구현** [CS329Z HW1 문제 12](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf)에서 다음 세션에도 쓸 정보를 저장합니다. [문서 검색](#20-advanced-rag)에 더해 어떤 시점에 무엇을 기억할지 결정합니다.<br>
> **더 읽기** [Building Applications with AI Agents](https://www.oreilly.com/library/view/building-applications-with/9781098176495/ch06.html) 6장, 메모리 (구독)

<a id="52-multi-agent-systems"></a><a id="t46-multi-agent-systems"></a>

#### 27. Multi-Agent Systems

일정 담당 에이전트와 장소 담당 에이전트가 같은 방을 각각 예약했습니다. 역할을 나눈 뒤에도 **한 번만 실행할 책임**은 어디에 남겨야 할까요?

- **역할과 제어권**　일정 담당자가 빈방 조회만 위임할 수도 있고, 예약 담당자에게 대화 진행까지 넘길 수도 있습니다. 어느 경우든 최종 실행 권한과 승인 조건을 명시합니다.
- **공유 작업 대장**　요청 ID와 담당자, 진행 상태를 남기면 누가 같은 일을 다시 맡았는지 추적할 수 있습니다. 두 담당자의 동시 예약을 막으려면 서비스에서도 중복을 검사해야 합니다.
- **비교 기준**　[에이전트 한 개](#24-agent-architecture)로 같은 요청을 처리할 때와 비교해 누락, 중복 실행, 호출 비용이 어떻게 달라지는지 봅니다.

> **강의** CS329Z [제어권 전달](https://web.stanford.edu/class/cs329z/slides/lecture08.pdf#page=36), [작업 대장](https://web.stanford.edu/class/cs329z/slides/lecture08.pdf#page=53), [협업 실패 사례](https://web.stanford.edu/class/cs329z/slides/lecture08.pdf#page=69)<br>
> **예제** LangChain [상태에 따라 담당 에이전트 바꾸기](https://docs.langchain.com/oss/python/langchain/multi-agent/handoffs#basic-implementation) (모델 연결 시 제공자에 따라 API 비용 발생)
>
> **평가** CS329T [여러 에이전트의 목표, 계획, 행동이 일치하는지 평가하기](https://web.stanford.edu/class/cs329t/homeworks/CS329T_HW1_Fall2025.pdf). LangGraph와 TruLens를 사용합니다. (2025년 가을, Tavily와 OpenAI API 키 필요, 호출 비용 발생 가능)

<a id="53-coding--computer-use"></a><a id="t47-coding--computer-use-agents"></a><a id="30장coding--computer-use"></a><a id="30-coding--computer-use"></a>

#### 28. Coding & Computer Use

자동 승인 한도가 5만 원인데 50,000원을 입력하면 거절됩니다. 에이전트는 어떤 파일을 읽고 어떤 명령을 실행해야 원인을 찾을 수 있을까요?

- **관찰과 도구**　저장소 검색, 파일 일부 읽기, 편집, 테스트를 별도 도구로 제공합니다. 검색 결과에 파일 경로와 줄 번호가 있으면 다음에 읽을 위치를 지정할 수 있습니다.
- **코드 편집**　주변 코드를 읽고 비교 연산자를 고칩니다. 변경 내역에서 승인 로직과 테스트 중 어디가 바뀌었는지 봅니다.
- **터미널 실행**　작업 폴더, 의존성, 쓰기 범위와 제한 시간을 정합니다. 종료 코드가 0이어도 의도한 테스트를 발견하고 실행했는지 결과에서 확인해야 합니다.
- **화면 조작**　버튼의 이름과 상태를 읽고 클릭 전후를 비교합니다. 화면이 바뀌었다면 예전 좌표가 다른 버튼을 가리킬 수 있습니다.
- **완료 판정**　50,000원을 입력해 자동 승인이 표시되는지 봅니다. 다시 열어 대여 대장에도 같은 상태가 남았는지 확인합니다.

**같은 모델로 도구만 바꿔 보기**　한 번은 파일 전체를 읽게 하고, 한 번은 검색한 줄 주변만 읽게 합니다. 같은 오류와 테스트에서 수정 성공률, 읽은 토큰 수, 잘못 건드린 파일 수를 비교하면 [실행 프로그램](#24-agent-architecture)이 결과에 미친 영향을 볼 수 있습니다.

> **강의** CS329Z [코딩 에이전트의 동작과 평가](https://web.stanford.edu/class/cs329z/slides/lecture18.pdf#page=7), [도구 설계를 바꿔 가며 효과 비교하기](https://web.stanford.edu/class/cs329z/slides/lecture18.pdf#page=62), CME295 [화면을 관찰하고 조작하는 에이전트](https://cme295.stanford.edu/slides/fall26-cme295-lecture6.pdf#page=146)<br>
> **논문** [SWE-agent의 코드 탐색과 편집 인터페이스](https://arxiv.org/html/2405.15793v3#S3)
>
> **기록 분석** [CS146S 과제 1](https://github.com/mihail911/modern-software-dev-assignments/blob/f4f9d18834e1cd2f6d011c8931cf2ad50bcb0079/week1/assignment.md)에서 자신이 실행한 Claude Code의 기록을 읽습니다. 도구 정의, 모델의 요청, 도구의 반환값을 차례로 찾습니다. (Claude Code 이용 권한 필요)<br>
> **실행과 평가** [CS329Z HW2 문제 5~7](https://github.com/cs329z/assignment2-evals/blob/3a649d8da0dc6cb0422e6ce7ce7068c3b98be1db/cs329z_assignment2_evaluation.pdf)에서 Harbor로 SWE-bench Verified와 Terminal-Bench 과업을 실행하고 기록을 분석합니다. (Docker, 모델 API 필요) [SWE-bench 실행 안내](https://www.swebench.com/SWE-bench/guides/evaluation/)

여기까지는 에이전트가 **파일을 읽고 코드를 바꾸는 과정**입니다. [Modern Software Development](#modern-software-development)에서는 같은 오류를 두고 개발팀이 **수정 범위와 병합 조건을 정하는 과정**을 따라갑니다.

#### 29. Proactive Agents

빌린 장비를 이미 반납했는데 에이전트가 “내일이 반납일입니다”라는 알림을 보냈습니다. **먼저 돕는 에이전트는 언제 말을 걸지, 언제 기다릴지까지 결정합니다.**

- **개입 신호**　반납 기한이 다가오면 대여 대장에서 아직 반납하지 않은 건을 찾습니다. 최근에 보낸 알림과 사용자가 정한 방해 금지 시간도 확인합니다.
- **행동의 범위**　알림을 보내는 일과 대여 기간을 연장하는 일은 권한이 다릅니다. 연장에 비용이 든다면 [사용자의 승인](#57-human-oversight)을 받은 뒤 실행합니다.
- **평가**　필요한 알림 열 건 중 여덟 건을 보냈지만 불필요한 알림도 열두 건 보냈다면, 필요한 알림을 챙긴 비율은 80%이고 보낸 알림 중 유용한 비율은 40%입니다. [누락과 오탐](#64-model-validation)을 함께 봅니다.

> **강의** CS329Z [요청에 반응하는 에이전트와 먼저 제안하는 에이전트](https://web.stanford.edu/class/cs329z/slides/lecture19.pdf#page=6), [언제 제안할지 결정하는 사례](https://web.stanford.edu/class/cs329z/slides/lecture19.pdf#page=27)

<a id="agentic-software-engineering"></a><a id="software-engineer"></a>

## Modern Software Development

**“5만 원 이하 자동 승인”이라는 규정이 있는데 50,000원짜리 신청이 거절됐습니다.** [코딩 에이전트](#28-coding--computer-use)가 코드를 수정할 수 있어도, 승인 조건과 회귀 테스트를 누가 정할지는 개발팀의 몫입니다.

[CS193V](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/)에서는 사용자를 인터뷰하고 웹 앱을 만들어 배포합니다. [CS146S](https://themodernsoftware.dev/)는 [코딩 에이전트의 구조](https://docs.google.com/presentation/d/1uztIhjHAG6O_9QOD1N_3wdhwhABml1fANXEN2dGwdbg/edit?slide=id.g3fbab219d52_1_197)와 [실제 작업 기록](https://github.com/mihail911/modern-software-dev-assignments/blob/f4f9d18834e1cd2f6d011c8931cf2ad50bcb0079/week1/assignment.md)을 살핀 뒤,, [작업 계획](https://docs.google.com/presentation/d/17brqoQQZHF3K82WgYaV6urAV3Q7iIwyGUBYRvSuY8QY/edit?slide=id.h8766fb37d0b6212_0_52)과 저장소 환경을 바꿔 같은 문제를 더 적은 비용으로 해결할 수 있는지 실험합니다.

- **무엇을 고칠까**　[30. 인터페이스와 권한](#30-software-design--access-control) → [31. 실패를 재현하는 테스트](#31-testing--delivery) → [32. 작업 명세](#32-agent-context--specifications)
- **어떤 환경을 줄까**　[33. 도구와 스킬](#33-agent-skills--tooling) → [34. 저장소와 검증 환경](#34-agent-ready-repositories)
- **어떻게 받아들일까**　[35. 실행 통제와 코드 리뷰](#35-coding-agent-harnesses) → [36. 백그라운드 작업과 병합 조건](#36-background-agents--software-factories)

[CS193V](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/syllabus#prerequisites)는 CS106A 수준의 프로그래밍을, [CS146S](https://themodernsoftware.dev/)는 CS111과 CS161에 준하는 경험을 요구합니다. [Git과 실행 환경](#59-reproducible-programs)은 수정 전후에 같은 테스트를 돌릴 때, [동시성 제어](#30-software-design--access-control)와 [탐색 알고리즘](#68-state-space-search)은 수정안이 놓친 경계 조건을 검토할 때 쓰입니다.

### 30~32　요구사항에서 실행 가능한 명세까지

<a id="35-software-design--access-control"></a><a id="f22-소프트웨어-아키텍처와-설계"></a><a id="f23-요구사항과-명세"></a><a id="19장software-design--access-control"></a><a id="19-software-design--access-control"></a>

#### 30. Software Design & Access Control

대여료가 5만 원이라 자동 승인 대상이더라도 재고가 있어야 장비를 빌릴 수 있습니다. 남은 한 대를 두 사람이 동시에 신청합니다. 두 화면에 모두 ‘재고 있음’이 표시돼도 **대여에 성공하는 사람은 한 명**이어야 합니다.

- **수용 조건**　두 요청을 처리한 뒤 성공 응답 한 건, 대여 기록 한 건, 남은 재고 0개가 서로 일치해야 합니다.
- **인터페이스 계약**　재고가 0개일 때와 조회가 실패했을 때의 응답을 구분합니다. 그래야 화면에서 품절을 알릴지 재시도를 안내할지 결정할 수 있습니다.
- **인증과 인가**　로그인한 사용자를 식별하고, 해당 장비를 빌리거나 기존 대여를 취소할 권한이 있는지 서버에서 확인합니다.
- **트랜잭션**　재고 차감과 대여 기록 저장을 한 단위로 묶습니다. 저장에 실패하면 재고 차감도 취소합니다.
- **동시성 제어**　두 요청이 동시에 재고 1개를 읽을 수 있습니다. 차감 시점에 재고가 남은 경우에만 갱신하고, 갱신에 성공한 요청만 대여를 확정합니다.

한 사람이 같은 요청을 두 번 보낸 경우도 있습니다. 두 사용자가 마지막 한 대를 두고 경쟁할 때는 재고를, 한 사용자가 응답을 못 받아 재시도할 때는 [이미 처리한 요청 ID](#25-planning--recovery)를 확인합니다.

> **예제** PostgreSQL [여러 변경을 함께 확정하거나 취소하기](https://www.postgresql.org/docs/current/tutorial-transactions.html)<br>
> **비교** CS111 [마지막 한 자리에 두 승객이 타지 않도록 동기화하기](https://web.stanford.edu/class/archive/cs/cs111/cs111.1272/assign4/#exercise-1-caltrain-automation). 한 프로세스의 여러 스레드가 공유하는 좌석 수는 잠금과 조건 변수로 관리합니다. (시작 코드는 수강생용)
>
> **과제 안내** CS193V 과제 9 [웹 앱에 데이터베이스 연결하기](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a9/#step-four-sign-up-for-neon). 수강생용 저장소에서 시작하며 Vercel과 Neon 계정이 필요합니다.<br>
> **더 읽기** [Agentic Engineering](https://www.oreilly.com/library/view/agentic-engineering/0642572392291/ch05.html) 5장, 명세와 검증 조건 (출간 전 구독판)

<a id="36-testing--delivery"></a><a id="f26-테스트와-검증"></a><a id="f27-코드-리뷰와-품질"></a><a id="f28-devops와-cicd"></a><a id="20장testing--delivery"></a><a id="20-testing--delivery"></a>

#### 31. Testing & Delivery

대여료가 **5만 원 이하**면 자동 승인하는데 50,000원짜리 요청이 거절됐습니다. 코드에 ‘미만’으로 적힌 결함은 49,999원과 50,001원만 시험하면 드러나지 않습니다.

- **단위 테스트**　세 금액을 승인 함수에 넣습니다. 명세대로라면 결과는 차례로 자동 승인, 자동 승인, 담당자 검토입니다.
- **통합 테스트**　예약 서버가 응답하기 직전에 연결이 끊긴 상황을 재현합니다. 같은 요청 ID로 재시도한 뒤 처음 저장한 예약 번호가 돌아오는지, 대장에는 한 건만 남았는지 확인합니다. 서로 다른 새 요청까지 막히지 않는지도 검사합니다.
- **회귀 테스트**　50,000원에서 실패하는 검사를 먼저 남깁니다. 코드를 고친 뒤 같은 검사가 통과하는지 확인합니다.
- **정적 분석과 정형 검증**　정적 분석은 실행 전에 결함 후보를 찾습니다. 정형 검증은 명시한 가정과 모델에서 승인 규칙 같은 속성이 항상 성립하는지 따집니다.
- **지속적 통합과 배포**　커밋마다 격리된 환경에서 검사하고 일부 요청부터 새 버전으로 보냅니다. 롤백에 대비해 이전 버전이 새 기록을 읽을 수 있는지도 확인합니다.

> **해설** [The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html)에서 단위 테스트와 통합 테스트의 경계 읽기
>
> **첫 실행** [pytest의 첫 테스트](https://docs.pytest.org/en/stable/getting-started.html#create-your-first-test)는 실행하면 실패합니다. `4 == 5`에서 4는 함수가 돌려준 값이고 5는 테스트가 기대한 값입니다. 어느 쪽을 고칠지는 명세에 달려 있습니다. (Python과 pytest 필요)<br>
> **자동화** [pytest로 경계값 검사하기](https://docs.pytest.org/en/stable/how-to/parametrize.html), [GitHub Actions에서 자동 실행하기](https://docs.github.com/en/actions/tutorials/build-and-test-code/python)<br>
> **과제** CS193V 과제 8 [서버에 API 키를 보관하고 배포한 앱 검증하기](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a8/). 안내는 공개돼 있습니다. 그대로 실행하려면 수강생용 저장소와 수업용 API 키, Vercel 계정이 필요합니다.

<a id="37-agent-context--specifications"></a><a id="f24-ai-기반-개발"></a><a id="f25-코딩-에이전트-활용"></a><a id="f29-개발-자동화와-피드백"></a><a id="21장ai-assisted-development"></a><a id="21-ai-assisted-development"></a>

#### 32. Agent Context & Specifications

“자동 승인 오류를 고쳐 줘.” 이 요청만으로 에이전트가 5만 원을 승인해야 할지 거절해야 할지 알 수 있을까요?

- **위임 범위**　재현과 원인 조사, 구현을 나눕니다. 승인 정책과 기존 테스트의 기대값을 바꾸려면 사람이 먼저 검토하도록 정합니다.
- **조사와 계획**　정책 문서와 승인 함수, 실패한 입력을 먼저 찾습니다. 비교 연산을 고칠지 정책 데이터를 바꿀지 근거를 적고 변경할 파일과 검사 순서를 정합니다.
- **완료 조건**　수정 전에는 50,000원 테스트가 실패하고 수정 후에는 통과해야 합니다. 승인 정책과 기존 테스트의 기대값은 변경 범위에서 제외합니다.

> **강의** CS146S [조사와 제안에서 계획, 구현, 테스트로 이어지는 절차](https://docs.google.com/presentation/d/17brqoQQZHF3K82WgYaV6urAV3Q7iIwyGUBYRvSuY8QY/edit?slide=id.h8766fb37d0b6212_0_52)
>
> **조건 검토** CS103 [논리식을 C++ 조건으로 바꾸기](https://web.stanford.edu/class/archive/cs/cs103/cs103.1272/psets/ps2/part1-logical-expression#problem-three-executable-logic). 과제에서 배운 전칭과 존재 조건을 승인 정책에 적용하면 “모두 승인”과 “하나 이상 승인”을 구별할 수 있습니다.<br>
> **더 읽기** Agentic Engineering [작업 문맥 설정](https://www.oreilly.com/library/view/agentic-engineering/0642572392291/ch04.html) (출간 전 구독판)

### 33~34　도구와 저장소 준비

#### 33. Agent Skills & Tooling

개발팀은 승인 조건을 고칠 때마다 이슈를 읽고, 정책 문구를 찾아 경계값 테스트를 실행합니다. **어느 부분을 도구로 제공하고, 어느 부분을 작업 절차로 남길까요?**

- **CLI**　터미널에서 특정 테스트만 실행하는 명령을 정합니다. 입력값과 종료 코드, 실패 메시지가 분명해야 에이전트가 다음 행동을 고를 수 있습니다.
- **MCP**　외부 이슈 조회처럼 별도 서비스와 통신하는 기능을 [도구](#23-tool-use--execution)로 제공합니다. 이슈 번호가 틀린 경우와 읽기 권한이 없는 경우를 구분합니다.
- **Agent Skill**　`SKILL.md`에는 이 절차가 필요한 상황과 순서를 적습니다. 승인 조건 변경에는 경계값 검사가 필요하지만 문서의 오탈자 수정에는 필요 없습니다. 두 요청으로 스킬이 적절히 선택되는지 확인합니다.

> **강의** CS146S [MCP의 호스트, 클라이언트와 서버](https://docs.google.com/presentation/d/1q2cB1a7P4XsR0UJqE0RmtZFeggNOLdPaSnOpbBVewHA/edit?slide=id.g37c3ca004c0_0_59), [필요한 시점에 불러오는 스킬](https://docs.google.com/presentation/d/15bPu5c-i8D8McTh6l7SpUPk2n9M_Y-CdDQLfyzL8RD8/edit?slide=id.h48aec0a86415878f_1_1)<br>
> **명세** Agent Skills [SKILL.md의 이름과 설명, 본문](https://agentskills.io/specification#skill-md-format)
>
> **구현** CS146S [과제 2에서 외부 API를 MCP 서버로 연결](https://github.com/mihail911/modern-software-dev-assignments/blob/f4f9d18834e1cd2f6d011c8931cf2ad50bcb0079/week2/assignment.md)하고 [과제 3에서 공개 저장소에 쓸 스킬을 작성하고 시험](https://github.com/mihail911/modern-software-dev-assignments/blob/f4f9d18834e1cd2f6d011c8931cf2ad50bcb0079/week3/assignment.md)합니다. (코딩 에이전트 필요, 과제 2는 외부 서비스의 OAuth 설정 필요)

#### 34. Agent-Ready Repositories

작업 설명은 같은데 내 컴퓨터에서는 고쳐지고 새 작업 환경에서는 테스트조차 시작되지 않습니다. **빈 디렉터리에 저장소를 내려받은 시점**부터 확인합니다.

- **실행 환경**　런타임 버전과 의존성을 고정합니다. 테스트용 데이터와 설정을 준비하는 명령을 한곳에 둡니다. [실행 환경을 재현](#59-reproducible-programs)할 수 있어야 모델을 바꿔도 결과를 비교할 수 있습니다.
- **저장소 지침**　`AGENTS.md`에는 프로젝트 구조, 빌드와 검사 명령, 수정하지 않을 파일을 적습니다. 한 이슈에만 필요한 수치는 [작업 명세](#32-agent-context--specifications)에 남깁니다.
- **검증**　새 환경에서 지침만 보고 50,000원 테스트를 실행합니다. 테스트가 실패한 이유가 승인 로직인지, 설정 파일이 없어서인지 구분합니다.

> **강의** CS146S [저장소 지침과 훅](https://docs.google.com/presentation/d/152VaUifBKH4T6hxd6fCKKM9kJTSAuBmkF8zSYwuTYAo/edit?slide=id.h6715fc2d5e862835_0_82), [테스트와 빌드 환경 점검표](https://docs.google.com/presentation/d/1yCxocmUrGIN7IrC42WB6NW08PtYYFLe1ombDj3Ay6_8/edit?slide=id.g3bacb5504e2_0_150)<br>
> **실습** CS146S [과제 4에서 낯선 저장소에 지침을 작성](https://github.com/mihail911/modern-software-dev-assignments/blob/df18839a8174ca57edad89c03948bd295459c9c0/week4/assignment.md)하고 [과제 5에서 세 저장소의 준비 상태를 비교](https://github.com/mihail911/modern-software-dev-assignments/blob/df18839a8174ca57edad89c03948bd295459c9c0/week5/assignment.md)합니다. (과제 5는 Factory의 Droid CLI 필요)

### 35~36　변경 검토와 개발 자동화

<a id="38-coding-agent-harnesses"></a>

#### 35. Coding Agent Harnesses

코딩 에이전트가 50,000원의 기대값을 ‘담당자 검토’로 바꿨습니다. **테스트는 통과했지만 승인 오류는 남았습니다.**

- **실행 루프와 훅**　테스트 결과가 다음 행동의 입력이 됩니다. 매번 필요한 검사는 도구 실행 전후에 훅으로 연결합니다.
- **권한과 병렬 작업**　수정과 병합 권한을 분리합니다. 동시에 맡긴 변경은 별도 공간에서 작업하고 합친 뒤 다시 검사합니다.
- **코드 리뷰**　명세와 코드, 테스트의 변경 내역을 대조합니다. 원래의 50,000원 검사를 수정된 코드에 실행하면 결함이 실제로 해결됐는지 알 수 있습니다.

> **강의** CS146S [도구 실행 전후에 자동 검사 연결하기](https://docs.google.com/presentation/d/152VaUifBKH4T6hxd6fCKKM9kJTSAuBmkF8zSYwuTYAo/edit?slide=id.h6715fc2d5e862835_0_9), [리뷰 에이전트에 제공할 문맥](https://docs.google.com/presentation/d/1u8WYtFj0O9yc4H4JX9D4URYKhDzvrAGKLzn38DXSrak/edit?slide=id.h2f81cb6bb4e53723_1_34)<br>
> **사례** Anthropic [다음 세션에서 이어서 작업할 수 있도록 변경과 검증 내역 남기기](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents#incremental-progress)
>
> **효과 검증** [AI 도구가 개발 시간에 미친 영향을 측정한 통제 실험](https://arxiv.org/abs/2302.06590)<br>
> **더 읽기** Addy Osmani [에이전트의 코드 변경을 검토할 때 필요한 근거](https://addyosmani.com/blog/agentic-code-review/), [Agentic Engineering의 코드 리뷰와 품질 검사](https://www.oreilly.com/library/view/agentic-engineering/0642572392291/ch13.html) (출간 전 구독판)

에이전트에게 작업을 맡기는 범위를 넓힐 때는 [실제로 바꾼 파일과 실행한 명령](#28-coding--computer-use)을 [작업별 기록](#24-agent-architecture)에 남깁니다.

#### 36. Background Agents & Software Factories

어제 등록한 오류 두 건을 밤새 에이전트에 맡겼습니다. 수정안은 각각 테스트를 통과했지만 두 변경을 합치자 승인이 다시 실패했습니다. **작업별 검증과 병합 전 검증이 모두 필요한 이유**입니다.

- **백그라운드 실행**　각 작업에 기준 커밋과 독립된 실행 환경을 줍니다. 시간과 사용량에 상한을 두고, 끝나면 코드 차이와 실행한 검사 결과를 변경 요청에 첨부합니다.
- **Software Factory**　이슈 접수, 환경 준비, 구현, 검사, 리뷰 요청을 연결합니다. 변경안 두 개가 같은 승인 함수를 건드렸다면 최신 코드에 합친 상태로 경계값 테스트를 다시 실행합니다.
- **비용과 성과**　변경안 열 개를 만들기 위해 5만 원을 쓰고 다섯 개만 병합했다면 병합 한 건당 실행 비용은 1만 원입니다. [검토 시간과 재작업 비용](#48-economics--rollout)을 더해 기존 절차와 비교합니다.

> **강의** CS146S [백그라운드 에이전트의 실행 환경](https://docs.google.com/presentation/d/1R8Pr3RNAFQiw8mHKbXopOhxi_h9zuEeUKrJkxCZ5Fio/edit?slide=id.h5bfafc6bcb277c25_0_12), [개발 자동화에 필요한 조건](https://docs.google.com/presentation/d/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/edit?slide=id.ns_rdy), [사람이 맡는 판단과 검증](https://docs.google.com/presentation/d/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/edit?slide=id.h2688b3df2ca2847d_0_200)
>
> **비용 비교** [CS146S 과제 6](https://github.com/mihail911/modern-software-dev-assignments/blob/f4f9d18834e1cd2f6d011c8931cf2ad50bcb0079/week6/assignment.md)에서 같은 장애를 더 적은 토큰으로 해결합니다. 로컬 실행에는 Python 3, Node.js 24 이상, Go, Claude Code 또는 Codex가 필요합니다. 모델 사용료가 들 수 있고 공식 채점은 수강생용입니다.<br>
> **연구** CS329M [Machine Programming의 연구 제안서와 학생 논문](https://sites.google.com/view/gottschlich/mp-stanford-cs-329m). 개발 자동화에서 어떤 병목을 골랐고 개선 효과를 어떻게 측정하려는지 살펴봅니다.

<a id="evaluation-engineer"></a><a id="5456평가-설계"></a><a id="5455평가-설계와-채점"></a>

## AI Evaluation & Improvement

**예약 성공률을 재려면 무엇을 세야 할까요?** [CS329Z HW2](https://github.com/cs329z/assignment2-evals/blob/3a649d8da0dc6cb0422e6ce7ce7068c3b98be1db/cs329z_assignment2_evaluation.pdf)에서는 실행 결과를 보고 성공 여부를 판정할 채점기를 만듭니다. [CS321M](https://aims.stanford.edu/cs321m#course-assignment-validity-analysis)에서는 그 점수로 어디까지 주장할 수 있는지 따집니다. 예약 열 건을 모두 처리한 에이전트도 중복 예약이 섞인 요청에서는 실패할 수 있습니다.

- **언어 모델**　[사전훈련](#4-pretraining--scaling-laws)에서 다음 토큰을 더 잘 맞혀도 질문에 정확히 답한다는 보장은 없습니다. [37. 평가셋 설계](#37-benchmark-design)에서 훈련에 없던 질문과 답을 준비합니다.
- **앱과 에이전트**　[검색한 문서](#19-retrieval-augmented-generation)가 답을 뒷받침하는지, [도구 호출](#23-tool-use--execution) 뒤에 의도한 상태가 남았는지 [38. 채점기](#38-model--agent-evaluation)로 각각 확인합니다.
- **소프트웨어**　[에이전트의 수정안](#35-coding-agent-harnesses)은 원래 실패하던 테스트와 정상 입력의 회귀 테스트를 함께 통과해야 합니다. [39. 통계적 비교](#39-statistical-comparison)로 여러 변경에서 개선이 반복되는지도 봅니다.

실패가 반복되면 [40. 오류 분석](#40-error-analysis--monitoring)으로 원인을 좁히고 [41. 에이전트 개선](#41-agent-optimization) 전후를 같은 사례로 비교합니다. 평균 점수에 드러나지 않는 [42. 개인정보 노출](#42-safety--privacy)과 [43. 집단별 성능 차이](#43-fairness--robustness)도 따로 확인합니다.

### 37~39　평가 설계와 결과 해석

<a id="54-benchmark-design"></a><a id="8부-평가와-제품-검증"></a><a id="평가와-개선"></a><a id="8부-평가와-개선"></a><a id="t5-evaluation--trust"></a><a id="t51-measurement-science"></a><a id="31장benchmark-design"></a><a id="31-benchmark-design"></a>

#### 37. Benchmark Design

일반 예약은 80건 모두, 시간 변경은 20건 중 10건이 성공했습니다. ‘완료’라는 안내는 95건에 나갔습니다. **완료 응답률 95%, 실제 성공률 90%. 잘못된 완료 안내는 정확히 5건일까요?**

- **측정 대상과 타당성**　‘예약 완료’라는 문구만 찾는 검사는 날짜가 잘못돼도 통과합니다. 실제 예약 능력을 재려면 최종 요청과 대장을 맞춰 봐야 합니다.
- **표집과 오염**　요청 유형과 난도에 따라 평가 사례를 뽑습니다. 표현만 바꾼 같은 문제가 훈련과 평가에 걸쳐 있으면 새로운 상황에서의 성능을 과대평가할 수 있습니다.
- **성공 조건**　예약 대장에서 방과 시각이 요청과 일치하고, 예약이 정확히 한 건 있어야 합니다. 취소 요청과 시간 변경에는 각각 다른 기준이 필요합니다.

성공 90건 모두에 완료 안내가 갔다면 잘못 보낸 안내는 5건입니다. 성공한 5건에 안내가 빠졌다면 잘못 보낸 안내는 10건입니다. 어느 쪽인지 알려면 [요청별로 응답과 대장을 대조](#38-model--agent-evaluation)해야 합니다.

> **강의** CS329Z [평가 데이터 선별](https://web.stanford.edu/class/cs329z/slides/lecture12.pdf), [과업의 종료 조건과 채점 기준](https://web.stanford.edu/class/cs329z/slides/lecture13.pdf)<br>
> **논문** [HELM의 시나리오별 모델 평가](https://arxiv.org/abs/2211.09110)
>
> **주장 검토** CS321M [벤치마크에 관한 실제 주장 여섯 가지 분석](https://aims.stanford.edu/cs321m#course-assignment-validity-analysis). 다섯 가지 관점에서 각 주장의 타당성과 근거를 검토합니다.

<a id="55-model--agent-evaluation"></a><a id="t52-evaluation-engineering"></a><a id="32장model--agent-evaluation"></a><a id="32-model--agent-evaluation"></a>

#### 38. Model & Agent Evaluation

채점기를 검증할 예약 네 건을 따로 뽑았습니다. 사람은 A와 B를, 자동 채점기는 A와 C를 통과시켰습니다. **통과율은 모두 50%지만 개별 판정이 일치한 건 A와 D뿐입니다.**

- **규칙 기반 채점**　[예약 요청 ID](#23-tool-use--execution)로 대장을 조회해 승인한 방과 시각에 예약이 정확히 한 건 남았는지 확인합니다. 응답이 `ok`여도 두 건이 남았다면 중복입니다. 반대로 [시간 초과 뒤에 다시 조회](#25-planning--recovery)해 한 건을 확인했다면 예약은 성공했습니다.
- **사람과 LLM의 채점**　안내 문구가 명확한지 평가할 때는 판정 기준과 사례를 함께 줍니다. 두 답의 순서를 뒤집어 앞자리에 나온 답을 선호하는지도 검사합니다.
- **채점기 검증**　사람의 판정을 기준으로 삼으면 B는 올바른 예약을 탈락시킨 오류, C는 실패한 예약을 통과시킨 오류입니다. 판정 기준을 조정한 뒤에는 따로 남겨 둔 사례로 검증합니다.
- **반복 실행**　초기 상태를 매번 복원하고 같은 예약을 세 번 요청해 두 번 성공했습니다. 세 번 중 한 번이라도 성공하면 되는 `pass@3` 기준은 충족하지만, 세 번 모두 성공해야 하는 `pass^3` 기준은 충족하지 못합니다.
- **이미지 평가**　생성한 안내도까지 평가한다면 측정 대상이 달라집니다. PSNR은 기준 이미지와의 픽셀 오차, FID는 두 이미지 집합의 특징 분포 차이, CLIPScore는 이미지와 문장의 일치도를 반영합니다.

> **강의** CS329Z [LLM 채점](https://web.stanford.edu/class/cs329z/slides/lecture15.pdf#page=20), [pass@k와 pass^k 비교](https://web.stanford.edu/class/cs329z/slides/lecture15.pdf#page=85), CME296 [이미지 생성과 FID](https://cme296.stanford.edu/slides/spring26-cme296-lecture7.pdf#page=52)<br>
> **논문** [MT-Bench의 채점 순서 편향 분석](https://arxiv.org/abs/2306.05685)
>
> **판정 연습** [scikit-learn의 혼동 행렬](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.confusion_matrix.html#sklearn.metrics.confusion_matrix)은 정답이 행, 예측이 열입니다. [Google 실습](https://developers.google.com/machine-learning/crash-course/classification/thresholding?hl=ko#effect_of_threshold_on_true_and_false_positives_and_negatives)과 축이 반대입니다. 마지막 예제에서 1을 성공으로 보면 `(0, 2, 1, 1)`의 두 번째 값 2는 실패를 성공으로 잘못 본 횟수입니다. (결과 공개, 재현은 Python 필요)<br>
> **구현** [CS329Z HW2의 4.2~4.3절](https://github.com/cs329z/assignment2-evals/blob/3a649d8da0dc6cb0422e6ce7ce7068c3b98be1db/cs329z_assignment2_evaluation.pdf)에서 과업과 채점기를 설계하고 기준 풀이가 만점을 받는지 확인합니다. 이어서 mini-SWE-agent를 독립적으로 다섯 번 실행해 성공과 실패를 가른 행동을 찾습니다.<br>
> **실습 환경** [HW2 예제와 테스트](https://github.com/cs329z/assignment2-evals/tree/3a649d8da0dc6cb0422e6ce7ce7068c3b98be1db)를 따라 에이전트를 실행하려면 Docker와 모델 API가 필요합니다.
>
> **비교** CS321M [새 평가 문항의 결과 예측](https://aims.stanford.edu/cs321m#course-assignment-predictive-evaluation-competition)에서는 미리 떼어 둔 문항으로 예측 성능을 측정합니다.<br>
> **더 읽기** [Evals for AI Engineers](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/ch05.html) 5장, 채점기 검증 (구독)

점수가 올랐다면 [평가 표본의 크기](#62-probability--uncertainty)와 [점수 차이의 불확실성](#39-statistical-comparison)을 함께 봅니다. 실패한 요청은 [실행 기록에서 처음 잘못된 단계](#40-error-analysis--monitoring)를 찾습니다.

<a id="data-scientist"></a><a id="56-statistical-comparison"></a>

#### 39. Statistical Comparison

[일반 예약은 100%, 시간 변경은 50%](#37-benchmark-design) 성공했습니다. 모델을 그대로 두어도 다음 달의 전체 성공률은 90%에서 75%로 떨어질 수 있습니다.

- **분포 변화**　시간 변경이 20%에서 50%로 늘면 전체 성공률은 `0.5 × 100% + 0.5 × 50% = 75%`입니다. [운영 중 오류가 늘었다면](#40-error-analysis--monitoring) 같은 유형끼리 성능을 비교한 뒤 요청 구성이 바뀐 효과를 계산합니다.
- **점수의 불확실성**　평가 표본에서 복원 추출해 점수를 반복 계산하는 부트스트랩으로 변동 폭을 추정합니다. 같은 사용자의 여러 요청이 서로 연관됐다면 사용자 단위로 묶어 뽑습니다.

**A/B 테스트**　새 버튼으로 바꾸면 중복 예약이 줄어들까요? 사용자 2,000명을 무작위로 나눠 같은 기간에 1,000명은 기존 화면을, 1,000명은 새 화면을 쓰게 했습니다. 다시 방문해도 같은 화면을 보여 줍니다.

- **비교 단위**　중복 예약을 한 사람이 기존 화면에서 20명, 새 화면에서 10명입니다. 중복 예약률이 2%에서 1%로 1%p 낮아졌습니다. 클릭 수로 나누면 여러 번 누른 사람이 분모에 여러 번 들어갑니다.
- **함께 볼 지표**　원하는 방을 한 건만 예약한 사람도 920명에서 850명으로 줄었습니다. 정상 예약률은 92%에서 85%로 7%p 하락했습니다.
- **해석**　사용자별 결과가 독립이라고 가정합니다. 두 화면의 비율 차이(새 화면 − 기존 화면)에 대한 95% 신뢰구간은 중복 예약률이 `−2.16~+0.09%p`, 정상 예약률이 `−9.80~−4.22%p`입니다. 중복 예약률은 구간이 0을 포함해 감소했다고 단정하기 어렵습니다. 정상 예약률은 구간 전체가 0보다 낮습니다.

이 결과라면 출시를 보류하고 [어느 화면에서 정상 예약이 막혔는지](#46-product-validation) 살펴봅니다. 자동 예약으로 범위를 넓힐 때는 [사람이 승인할 조건](#57-human-oversight)부터 다시 정합니다.

> **사례** Microsoft [가설과 무작위 배정 단위 정하기](https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-pre-experiment-stage/), [실험 중 지표와 표본 비율 점검하기](https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-during-experiment-stage/)<br>
> **별도 예제** [두 비율을 비교하는 statsmodels 예제](https://www.statsmodels.org/stable/generated/statsmodels.stats.proportion.proportions_ztest.html)에서 5/83과 12/99는 약 6%와 12%입니다. 비율만 보면 두 배 차이입니다. 표본 수를 고려한 검정에서도 차이가 뚜렷할까요? (결과 공개, 재현은 Python 필요)<br>
> **계산** statsmodels [두 비율 차이의 신뢰구간](https://www.statsmodels.org/stable/generated/statsmodels.stats.proportion.confint_proportions_2indep.html). 새 화면을 첫 집단으로 두고 Newcombe 방법을 씁니다.

**모델 비교 심화**
- **쌍대 비교**　예약 안내 문구처럼 정답이 여러 개인 과제에서는 두 답 중 어느 쪽이 나은지 묻습니다. Bradley-Terry 모형은 선택 기록에서 상대적인 선호도를 추정합니다.
- **문항반응이론**　모델의 능력과 문항의 난도를 함께 추정합니다. 2PL은 문항의 변별도를, 3PL은 능력이 낮아도 맞힐 수 있는 확률의 하한까지 고려합니다.

> **교재** CS109 [관측한 표본을 다시 뽑아 평균의 변동 폭 추정하기](https://chrispiech.github.io/probabilityForComputerScientists/en/part4/bootstrapping/)<br>
> **강의** STATS 357 [재표집과 평가셋 오염](https://tijana-zrnic.github.io/stats357/spring2026/#syllabus) (슬라이드는 수강생용)
>
> **실습** ISLP [부트스트랩으로 표준오차 추정하기](https://github.com/intro-stat-learning/ISLP_labs/blob/stable/Ch05-resample-lab.ipynb)<br>
> **심화** CS328 [인과 효과와 교란 요인](https://stanford-msande328.github.io/winter26/calendar/). 사용자가 직접 새 화면을 선택했다면 어떤 조건에서 두 집단의 차이를 화면의 효과로 해석할 수 있을까요? 확률과 통계 이론이 필요한 연구 강의입니다.

<a id="5758실패-분석과-개선"></a>

### 40~41　실패 분석과 개선

<a id="57-error-analysis--monitoring"></a><a id="33장agent-optimization"></a><a id="33-agent-optimization"></a>

#### 40. Error Analysis & Monitoring

예약 요청을 다른 부서에 보냈고, 그 부서가 거절했는데도 에이전트는 “접수했습니다”라고 답했습니다. **실패한 요청은 한 건이지만 고칠 동작은 두 가지**입니다.

- **실행 기록**　사용자 요청, 모델이 제안한 호출, 실제 인자, 도구 응답과 최종 상태를 한 줄로 연결합니다. 성공한 기록과 비교해 처음 달라진 단계를 찾습니다.
- **오류 분류**　‘부서 선택 오류’와 ‘거절 뒤 완료 안내’를 각각 기록합니다. 한 요청에 여러 오류가 있으면 유형별 건수의 합은 실패한 요청 수보다 클 수 있습니다.
- **원인 분리**　같은 인자로 도구를 모의 실행합니다. 올바른 부서 ID가 전달됐는데 다른 부서로 간다면 실행기의 매핑을 점검합니다. 거절 응답을 받은 뒤의 안내는 따로 검사합니다.
- **운영 모니터링**　배포 전후로 부서를 잘못 고른 비율과 거절 후에 완료를 알린 비율을 따로 추적합니다. 후자의 분모는 실제로 거절된 요청 수입니다.
- **예측 모델의 성능 저하**　수요 경보가 빗나간 날을 평일과 휴일로 나눕니다. 휴일 비중이 늘었는지, 평일에도 더 자주 틀리는지 구분한 뒤 [같은 기간의 기준선](#64-model-validation)과 비교합니다.

> **해설** OpenTelemetry [한 요청을 작업 단위로 추적하기](https://opentelemetry.io/docs/concepts/signals/traces/#spans), Anthropic [에이전트 동작을 검사할 채점기 선택하기](https://www.anthropic.com/research/demystifying-evals-for-ai-agents#types-of-graders-for-agents)
>
> **오류 분석** CS224V [RAG와 조사 에이전트 GRILL의 오류 분석](https://web.stanford.edu/class/cs224v/cs224v_2026_hw1.pdf#page=2). 저장된 모델 응답에서 가설에 찬성하거나 반대하는 근거가 어느 단계에 반영됐는지 추적합니다. (Colab, 새 API 호출 없음)<br>
> **더 읽기** Hamel Husain [오류 분석과 사례 수집](https://hamel.dev/blog/posts/evals-faq/#error-analysis-data-collection), [Evals for AI Engineers 3장](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/ch03.html) (구독)

<a id="58-agent-optimization"></a><a id="t48-agent-optimization"></a>

#### 41. Agent Optimization

담당 부서의 이름을 지시문에 추가했더니 라우팅 오류가 줄었습니다. 거절된 요청을 완료로 안내하는 오류도 줄었을까요?

- **프롬프트 최적화**　MIPROv2는 지시문과 시연의 조합을 탐색합니다. GEPA는 실행 기록과 피드백을 바탕으로 지시문을 고치고 강점이 다른 후보를 비교합니다.
- **실행 기록과 훈련**　요청, 모델이 고른 도구, 실행 결과를 순서대로 묶은 기록을 궤적(trajectory)이라고 합니다. 성공한 궤적의 행동은 [SFT의 시범 답안](#6-fine-tuning--lora)으로, 검증한 실행 결과는 [보상](#8-reinforcement-learning-with-verifiable-rewards)으로 쓸 수 있습니다.
- **온폴리시 증류**　학생 모델이 직접 선택한 경로를 따라 교사 모델이 피드백을 줍니다. 익숙한 도구 이름만 외웠는지 확인하려면 같은 기능을 가진 다른 도구로 바꿔 시험합니다.
- **회귀와 전이**　수정한 두 동작을 각각 회귀 검사에 남깁니다. 처음 보는 요청에서 새로 성공한 건과 이전에는 성공했지만 이제 실패한 건을 함께 셉니다.

> **실행 분석** CS329Z [에이전트의 행동과 관찰을 나누는 법](https://web.stanford.edu/class/cs329z/slides/lecture11.pdf#page=14), [특정 실행 환경에 과적합하는 현상](https://web.stanford.edu/class/cs329z/slides/lecture11.pdf#page=69)<br>
> **개선 방법** CS329Z [MIPROv2](https://web.stanford.edu/class/cs329z/slides/lecture09.pdf#page=43), [GEPA](https://web.stanford.edu/class/cs329z/slides/lecture09.pdf#page=65), [에이전트 훈련 데이터](https://web.stanford.edu/class/cs329z/slides/lecture11.pdf#page=12), [온폴리시 증류](https://web.stanford.edu/class/cs329z/slides/lecture09.pdf#page=96)<br>
> **논문** [GEPA의 실행 피드백과 후보 선택](https://arxiv.org/abs/2507.19457)
>
> **실습** [DSPy로 지시문 개선하기](https://dspy.ai/current/tutorials/gepa_ai_program/). 모델 호출 환경이 필요합니다.<br>
> **비교 실험** CS329X [사용자 문체에 맞춰 이메일 쓰기](https://github.com/SALT-NLP/cs329x_hw2). 지시문, 합성 데이터 미세조정, AI 피드백, 선호 쌍 생성 방식을 비교합니다. (Tinker API 필요, 수업용 크레딧은 수강생 대상)

<a id="5960안전성-공정성과-강건성"></a>

### 42~43　안전성, 공정성과 강건성

개인정보에 접근한 기록과 집단별 오류율은 전체 성공률에 드러나지 않습니다. 두 항목은 [37. 평가셋 설계](#37-benchmark-design) 단계부터 따로 점검합니다.

<a id="59-safety--privacy"></a><a id="t53-safety-security--trust"></a><a id="t53-safety-security--robustness"></a><a id="34장safety-privacy--fairness"></a><a id="34-safety-privacy--fairness"></a>

#### 42. Safety & Privacy

반납일을 정확히 알려 준 도우미가 조회 중에 다른 고객의 연락처까지 읽었습니다. **최종 답변만 채점하면 이 실패는 보이지 않습니다.**

- **접근 범위와 동의**　조회에 허용된 고객과 필드를 먼저 정합니다. 실제로 읽은 항목과 외부로 보낸 항목을 구분해 검사하되 불필요한 개인정보를 로그에 다시 남기지 않습니다.
- **최소 권한**　반납일 조회에 필요한 필드만 반환하는 도구를 둡니다. [도구 실행](#23-tool-use--execution) 전에 요청자가 해당 대여 기록을 볼 수 있는지 검사합니다.
- **중단과 복구**　문서 안의 지시가 원래 요청에서 벗어나는 작업을 요구하면 실행을 막고, 민감한 원문을 제외한 상태로 중단 이유를 기록합니다.

> **강의** CS329Z [개인정보 접근](https://web.stanford.edu/class/cs329z/slides/lecture17.pdf#page=24)<br>
> **사례** CS329Z [완료 보고와 실제 상태가 달라지는 경우](https://web.stanford.edu/class/cs329z/slides/lecture17.pdf#page=28)<br>
> **원칙** W3C [데이터 최소화 원칙](https://www.w3.org/TR/privacy-principles/#data-minimization)
>
> **연구 제안** CS120 [안전하다고 주장할 수 있는 범위 정하기](https://stanford-cs120.github.io/fall2026/assignments/CS120_Project_Proposal_Rubric_Fall_2026.pdf). 주장을 검증할 방법과 검증이 놓칠 수 있는 위험을 구분합니다.

<a id="60-fairness--robustness"></a><a id="t54-interpretability--fairness"></a>

#### 43. Fairness & Robustness

“연장하지 마세요”라는 요청이 연장으로 처리됐습니다. 부정 표현을 알아듣는지, 정당한 요청을 잘못 거절하는 비율이 사용자 집단마다 다른지 따로 검사합니다.

- **행동 테스트**　‘기간을 늘려 주세요’와 ‘연장해 주세요’는 같은 요청입니다. ‘연장하지 마세요’라면 실행을 멈춰야 합니다.
- **집단별 오류**　정상 요청을 잘못 막은 비율은 정상 요청 중에서, 권한 없는 요청을 통과시킨 비율은 권한 없는 요청 중에서 계산합니다. 두 비율을 사용자 집단별로 비교합니다.
- **설명의 검증**　모델이 거절 사유로 든 조건만 바꿔 다시 실행합니다. 설명과 동작이 일치하는지 살필 수 있지만 이 검사만으로 인과관계를 확정할 수는 없습니다.

> **논문** [CheckList의 행동 테스트](https://aclanthology.org/2020.acl-main.442.pdf#page=3), [Equality of Opportunity의 집단별 오류 분석](https://arxiv.org/pdf/1610.02413#page=4)
>
> **실습** [CheckList로 문장의 표현 바꾸기](https://github.com/marcotcr/checklist), [Fairlearn으로 집단별 지표 비교하기](https://fairlearn.org/main/auto_examples/plot_credit_loan_decisions.html)<br>
> **심화** CS221M [내부 표현에서 속성 읽기](https://cs221m.github.io/notebooks/probes)와 [한 조건만 바꾸는 입력 쌍 설계](https://cs221m.github.io/notebooks/counterfactual-design#counterfactual-dataset-design). 속성을 읽어 낼 수 있다는 사실만으로 그 속성이 출력에 영향을 줬다고 볼 수 있을까요? (노트북 결과 공개)

<a id="ai-product-manager"></a><a id="6163제품-검증"></a>

## AI Product & Transformation

**에이전트가 수정안을 빨리 만들어도 코드 리뷰가 밀린다면 배포는 빨라질까요?** [MS&E 203](https://www.msande203.com/)의 사용자 관찰과 [CS146S의 개발 비용 분석](https://docs.google.com/presentation/d/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/edit?slide=id.ns_metr)을 연결해 작업을 요청한 시점부터 검토가 끝날 때까지 측정합니다.

[CS147](https://hci.stanford.edu/courses/cs147/2026/au/calendar.html)은 사용자 행동을 관찰해 화면을 고칩니다. [CS224G](https://web.stanford.edu/class/cs224g/projects.html)는 작동하는 앱을 시연하고 코드를 제출합니다. [MS&E 203](https://www.msande203.com/project/#gates)에서는 시연 결과와 실패 비용을 근거로 출시할지 보류할지 결정합니다.

- **제품**　[44. 사용자 조사](#44-product-discovery) → [45. 상태와 승인 화면](#45-interaction-design) → [46. 시제품 검증](#46-product-validation) → [39. 사용자 실험](#39-statistical-comparison)
- **업무**　[사람이 결정할 일](#57-human-oversight)을 정하고 [47. 업무 재설계](#47-workflow-redesign) 전후의 대기 시간과 재작업을 [48. 도입 비용](#48-economics--rollout)에 반영합니다.

### 44~46　제품 검증

<a id="61-product-discovery"></a><a id="t6-ai-product--transformation"></a>

#### 44. Product Discovery

대여 연장을 신청한 사람이 다음 날 또 전화했습니다. 신청 과정이 어려웠을까요, 신청한 뒤에 무슨 일이 일어났는지 몰랐을까요?

- **사용자 조사**　마지막으로 연장을 요청한 날 어떤 화면을 보고 누구에게 연락했는지 순서대로 묻습니다. 실제 접수 시각과 통화 기록을 대조합니다.
- **대안 비교**　신청이 막혔다면 입력 항목을 줄이고, 결과가 불명확했다면 승인 상태를 보여 줍니다. 이 변경만으로 해결되는 문제와 추가 설명이 필요한 경우를 구분합니다.

> **강의와 가이드** MS&E 203 [사용자 관찰](https://www.msande203.com/syllabus/#week-6), Google PAIR [사용자 요구와 성공 조건](https://pair.withgoogle.com/chapter/People%20%2B%20AI%20Guidebook%20-%20User%20Needs%20%2B%20Defining%20Success.pdf#page=4)
>
> **관찰** CS147 [관찰과 인터뷰로 사용자가 말하지 않은 요구 찾기](https://hci.stanford.edu/courses/cs147/2026/au/assignments/assignment1_26.pdf)<br>
> **인터뷰** CS193V 과제 4 [인터뷰로 기존 경험 조사하기](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/#step-four-conduct-interviews) (시작 파일은 수강생용)

<a id="62-interaction-design"></a>

#### 45. Interaction Design

연장 신청을 접수했을 때와 담당자가 승인했을 때 화면에 같은 문구가 뜹니다. 사용자가 오늘 반납해야 하는지 알 수 있도록 두 상태를 구별합니다.

- **과업과 화면 상태**　접수 직후에는 ‘신청 접수’와 현재 반납일을 표시합니다. 승인 뒤에만 새 반납일과 ‘연장 승인’을 보여 줍니다.
- **확인과 이관**　날짜가 빠졌다면 사용자에게 묻고, 규정 밖의 요청은 담당자에게 넘깁니다. 이미 확인한 조건을 함께 전달해 같은 질문을 반복하지 않습니다.
- **상호작용 방식**　음성으로 신청하면 사용자가 “금요일, 아니 월요일이요”라고 날짜를 바꿀 수 있습니다. 마지막 정정을 반영한 뒤 확정하는지 살핍니다.

> **가이드** [Guidelines for Human-AI Interaction](https://www.microsoft.com/en-us/research/publication/guidelines-for-human-ai-interaction/), [HAX Workbook](https://www.microsoft.com/en-us/haxtoolkit/workbook/)
>
> **화면 설계** CS193V 과제 5 [화면 흐름 그리기](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a5/#step-three-create-a-wireflow) (시작 파일은 수강생용)<br>
> **평가** CS147 [다른 팀의 화면을 사용성 원칙으로 점검하기](https://hci.stanford.edu/courses/cs147/2026/au/assignments/assignment7_26.pdf)

<a id="63-product-validation"></a><a id="t62-ai-product-development"></a><a id="35장product-validation"></a><a id="35-product-validation"></a>

#### 46. Product Validation

“이미 연장된 줄 알았어요.” 화면에는 ‘처리 완료’라고 떴지만 대장에는 승인 대기 중인 요청만 남았습니다. **시스템이 끝낸 일과 사용자가 끝냈다고 믿은 일**이 다릅니다.

- **사용자 관찰**　모의 사용자로 승인 대기 상황을 재현해 봅니다. 실제 사용자가 결과를 어떻게 해석하는지는 화면을 본 뒤 “언제까지 반납하면 되나요?”라고 물어 확인합니다.
- **출시 판단**　관찰로 혼동의 원인을 찾았다면 [A/B 테스트](#39-statistical-comparison)로 새 문구가 얼마나 도움이 됐는지 확인합니다. 올바른 반납일을 말한 비율과 잘못된 연장 건수를 함께 봅니다. 조회와 자동 승인은 실패했을 때의 영향이 달라 [승인이 필요한 시점](#57-human-oversight)과 [사람에게 넘기는 조건](#47-workflow-redesign)을 따로 정합니다.

> **강의** MS&E 203 [프로젝트 평가](https://www.msande203.com/project/#gates)
>
> **관찰** CS147 [간단한 시제품으로 과업을 수행하는 과정 관찰하기](https://hci.stanford.edu/courses/cs147/2026/au/assignments/assignment5_26.pdf). 화면을 고쳐야 할 근거를 참가자의 행동에서 찾습니다.<br>
> **사용자 테스트** CS193V 과제 5 [시제품으로 사용자 테스트하기](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a5/#step-six-conduct-a-user-test) (시작 파일은 수강생용)

<a id="6465업무-적용"></a>

### 47~48　업무 적용

[37. 평가셋 설계](#37-benchmark-design)에서 정한 성공 기준으로 실패한 건을 셉니다. 재작업에 걸린 시간도 도입 비용에 포함합니다.

<a id="64-workflow-redesign"></a><a id="t63-transformation--economics"></a><a id="36장workflow--economics"></a><a id="36-workflow--economics"></a>

#### 47. Workflow Redesign

담당자가 직접 연장 요청을 처리하면 10분이 걸립니다. AI가 초안을 1분 만에 만들어도 검토에 5분이 들고, 네 건 중 한 건은 8분을 더 들여 고칩니다.

- **업무 흐름**　평균 작업 시간은 `1 + 5 + 8 × 0.25 = 8분`입니다. 검토 대기까지 길어졌다면 사용자가 결과를 받는 시각은 오히려 늦어질 수 있습니다.
- **인계와 책임**　[누가 예외를 판정하고 최종 승인하는지](#57-human-oversight) 정합니다. 담당자가 바뀔 때 이미 확인한 증빙과 아직 결정하지 못한 조건을 함께 넘깁니다.
- **개인차**　숙련자와 신규 담당자의 기존 처리 시간과 수정 횟수를 따로 비교합니다. 전체 평균만 보면 검토 부담이 한쪽으로 옮겨간 사실을 놓칠 수 있습니다.

> **논문** [Generative AI at Work의 숙련도별 효과](https://arxiv.org/abs/2304.11771)<br>
> **실습** MS&E 203 [팀의 결정권과 역할 정하기](https://www.msande203.com/project/#charter)

<a id="65-economics--rollout"></a>

#### 48. Economics & Rollout

[연장 업무](#47-workflow-redesign) 한 건에 쓰는 시간이 10분에서 평균 8분으로 줄었습니다. 이번 달 처리 건수로 새 서비스의 고정비를 감당할 수 있을까요?

- **모델 라우팅**　단순 조회는 비용이 낮은 모델로, 예외 처리는 더 강한 모델이나 담당자에게 보냅니다. 잘못 분류한 요청을 다시 처리하는 비용도 포함합니다.
- **건당 비용**　같은 기간의 모델 호출료, 인건비와 인프라 비용을 더해 실제 완료 건수로 나눕니다. 인건비에 검토와 재작업이 이미 들어 있다면 두 번 더하지 않습니다.
- **손익분기점**　절약한 2분의 가치를 1,000원, 추가 변동비를 400원으로 잡으면 한 건당 600원이 남습니다. 월 고정비가 30만 원 늘었다면 매달 500건을 처리해야 본전입니다.
- **적용 범위**　월 800건 중 절반만 새 방식으로 처리할 수 있다면 400건에서 24만 원을 절약합니다. 고정비를 빼면 매달 6만 원이 더 듭니다. 처리 시간을 줄여도 도입 비용을 회수하기 어려운 경우입니다.

> **강의** CS146S [코드 변경 한 건의 비용과 처리 시간](https://docs.google.com/presentation/d/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/edit?slide=id.ns_metr)<br>
> **논문** [FrugalGPT의 모델 선택과 비용](https://arxiv.org/abs/2305.05176)
>
> **비용 비교** MS&E 203 [기존 업무와 실패 비용 비교하기](https://www.msande203.com/assets/lecture-03/eval-workflow-card.pdf#page=1)<br>
> **출시 판단** MS&E 203 [출시 여부를 결정할 근거](https://www.msande203.com/project/#gates). 시연에서 확인한 성공 사례와 미해결 위험을 함께 검토합니다.

<a id="2425이미지-생성-선택"></a>

## Generative & Multimodal Models

**“창가에 의자가 있는 방”을 사진에서 찾으려면 언어 모델에 무엇을 더해야 할까요?** 사진을 패치로 나눈 뒤 단어처럼 벡터로 표현할 수 있습니다. 이미지와 문장을 함께 비교하려면 두 표현을 연결하는 훈련도 필요합니다.

- **생성**　[신경망](#66-neural-networks--backpropagation)에서 출발해 [49. 생성 모델](#49-generative-models)과 [50. 확산 모델](#50-diffusion--flow-matching)이 무엇을 예측하는지 비교합니다.
- **입력과 구조**　[Attention](#2-transformers--decoding)을 이미지에 적용하는 [51. 비전과 멀티모달](#51-vision--multimodal-learning), 시간축을 다루는 [52. 음성 인식](#52-speech-recognition), 관계를 다루는 [53. 그래프 신경망](#53-graph-neural-networks)은 각각 필요한 곳에서 시작할 수 있습니다.

[CME296](#course-cme296)은 강의로 확산 모델의 원리를 설명합니다. [CS231n](#course-cs231n)에서는 잡음을 제거해 이미지를 만드는 DDPM을 구현합니다. [CS236](#course-cs236)은 연구 프로젝트에서 기존 방법과 개선안을 비교합니다.

### 49~50　이미지 생성

<a id="24-generative-models"></a><a id="f14-수치해석"></a><a id="t26-generative-modeling"></a><a id="12장generative-models"></a><a id="12-generative-models"></a>

#### 49. Generative Models

‘파란 의자가 놓인 회의실’을 그릴 때 모델마다 **훈련 중 예측하는 값과 새 이미지를 만드는 방법**이 다릅니다.

- **VAE**　이미지를 잠재변수의 분포로 압축하고, 그 분포에서 뽑은 값으로 이미지를 복원합니다. 복원 오차와 잠재분포가 사전분포에서 벗어난 정도를 함께 줄입니다.
- **GAN**　생성자는 이미지를 만들고 판별자는 이를 실제 사진과 구분합니다. 비슷한 결과만 나오는 현상이 모드 붕괴입니다.
- **밀도와 에너지**　Normalizing Flow는 가역 변환이 공간의 부피를 바꾸는 정도로 확률 밀도를 계산합니다. 에너지 기반 모델은 그럴듯한 입력에 낮은 에너지를 주고, 확률을 구할 때 전체 입력 공간에 걸쳐 정규화합니다.

> **강의 노트** CS236 [VAE의 잠재변수](https://deepgenerativemodels.github.io/notes/vae/), [GAN의 목적함수](https://deepgenerativemodels.github.io/notes/gan/), [Normalizing Flow와 변수 변환](https://deepgenerativemodels.github.io/notes/flow/)<br>
> **연구 프로젝트** CS236 [생성 모델을 새 데이터에 적용하거나 추론 방법을 바꾸는 연구](https://deepgenerativemodels.github.io/project.html). 기존 방법과 비교할 기준을 어떻게 정하는지 살펴봅니다. (2023년 가을)

<a id="25-diffusion--flow-matching"></a>

#### 50. Diffusion & Flow Matching

무작위 잡음뿐이던 화면에 ‘파란 의자’가 나타납니다. 모델은 각 단계에서 무엇을 예측할까요?

- **확산 모델과 Flow Matching**　DDPM은 이미지에 섞은 잡음을 예측하고 생성할 때 이를 단계별로 줄입니다. Flow Matching은 잡음에서 데이터로 이동하는 속도장을 배워 그 경로를 수치 적분합니다.
- **조건부 생성**　잠재 공간에서 계산하면 처리할 차원을 줄일 수 있습니다. Classifier-free guidance는 문장을 주었을 때와 주지 않았을 때의 예측 차이로 ‘파란 의자’ 같은 조건의 영향력을 조절합니다.

> **강의** CME296 [잡음 추가와 제거](https://cme296.stanford.edu/slides/spring26-cme296-lecture1.pdf#page=37), [훈련](https://cme296.stanford.edu/slides/spring26-cme296-lecture1.pdf#page=86), [생성 절차](https://cme296.stanford.edu/slides/spring26-cme296-lecture1.pdf#page=92), [확률 분포의 이동](https://cme296.stanford.edu/slides/spring26-cme296-lecture3.pdf#page=10)<br>
> **논문** [DDPM의 훈련과 샘플링 알고리즘](https://arxiv.org/abs/2006.11239)
>
> **구현** CS231n [DDPM으로 이미지 생성하기](https://cs231n.github.io/assignments2026/assignment3/#q3-denoising-diffusion-probabilistic-models). 잡음을 제거하는 모델을 노트북에서 구현합니다. (Colab, GPU 권장)<br>
> **훈련** Hugging Face Diffusers [작은 이미지 데이터셋으로 U-Net 훈련하기](https://huggingface.co/docs/diffusers/en/tutorials/basic_training). GPU 사용을 권장합니다.

<a id="2628입력별-모델-선택"></a>

### 51~53　이미지, 음성과 그래프

<a id="26-vision--multimodal-learning"></a><a id="t24-modality-specific-models"></a><a id="13장vision-speech--graphs"></a><a id="13-vision-speech--graphs"></a>

#### 51. Vision & Multimodal Learning

회의실 사진에서 ‘창가에 의자가 있는 방’을 찾습니다. [Transformer](#2-transformers--decoding)에 문장 대신 사진을 넣으려면 무엇을 토큰으로 삼아야 할까요?

- **Vision Transformer**　이미지를 패치로 나누고 위치 정보를 더해 토큰으로 처리합니다. 패치의 가로와 세로 길이를 각각 절반으로 줄이면 같은 사진에서 패치 수는 네 배가 됩니다.
- **대조 학습과 CLIP**　사진과 알맞은 설명이 다른 쌍보다 가까워지도록 훈련합니다. ‘창가에 의자가 있는 방’이라는 문장으로 사진을 검색할 수 있습니다.
- **전이 학습**　좌석 유형을 분류할 때 특성 추출기를 고정하고 분류기만 훈련한 결과와 전체 모델을 미세조정한 결과를 비교합니다.
- **비디오**　프레임 순서를 뒤집으면 입실이 퇴실로 보입니다. 같은 장면이라도 움직임을 구별하려면 시간 순서를 보존해야 합니다.

> **강의** CME296 [이미지와 텍스트의 공동 표현](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf#page=104)<br>
> **논문** [CLIP의 이미지와 텍스트 대조 학습](https://arxiv.org/abs/2103.00020)
>
> **실습** PyTorch [전이 학습 방식 비교하기](https://docs.pytorch.org/tutorials/beginner/transfer_learning_tutorial.html)<br>
> **구현** CS231n [이미지에 설명문 붙이기](https://cs231n.github.io/assignments2026/assignment3/#q1-image-captioning-with-transformers)와 [CLIP과 DINO 구현](https://cs231n.github.io/assignments2026/assignment3/#q4-clip-and-dino). 문장을 생성할 때와 그림의 특징을 비교할 때 어떤 출력이 필요한지 살펴봅니다. (Colab, GPU 권장)
>
> **더 읽기** [ViT의 패치와 임베딩을 살펴보는 노트북](https://github.com/Nicolepcx/transformers-the-definitive-guide/blob/master/CH03/ch03_ViT_embeddings_tokens.ipynb), [Transformers: The Definitive Guide](https://www.oreilly.com/library/view/transformers-the-definitive/9781098167004/) (본문 구독)

<a id="27-speech-recognition"></a>

#### 52. Speech Recognition

“내일 세 시 예약”을 “내일 네 시 예약”으로 받아썼습니다. 단어 하나의 오류가 예약 시간을 바꿉니다.

- **음향 특징과 전사**　오디오를 짧은 구간으로 잘라 시간에 따른 주파수 성분을 구합니다. 말하는 속도에 따라 같은 단어가 차지하는 구간 수가 달라집니다.
- **시간축 정렬**　문자마다 시작과 끝을 표시하지 않아도 CTC는 전사문으로 이어지는 여러 정렬의 확률을 합칩니다. 같은 문자 예측이 연달아 나올 때 두 글자를 구별하기 위해 빈 기호를 씁니다.
- **단어 오류율(WER)**　삽입, 삭제, 대치 횟수의 합을 정답 단어 수로 나눕니다. 띄어쓰기 기준으로 위 전사는 네 단어 중 한 단어가 바뀌어 25%입니다. 날짜와 시각이 정확히 맞는 비율도 따로 봅니다.

> **강의와 실습** CS224S 2024년 봄 [단어 오류율](https://web.stanford.edu/class/cs224s/semesters/2024-spring/lecture-slides/224s.24.lec7.pdf#page=19), Hugging Face [전사 결과를 정렬하고 WER 계산하기](https://huggingface.co/learn/audio-course/en/chapter5/evaluation#word-error-rate)<br>
> **구현** CS224S [CTC 손실 구현과 문자 단위 음성 인식기 훈련](https://web.stanford.edu/class/cs224s/semesters/2025-spring/assignments/a3) (2025년 봄, Colab과 음성 데이터 필요)

<a id="28-graph-neural-networks"></a>

#### 53. Graph Neural Networks

방 두 개의 수용 인원은 같습니다. 복도와 출입구까지 고려하면 어느 방에서 이동하기 더 쉬울까요?

- **그래프 신경망**　방을 노드로, 방 사이의 통로를 간선으로 둡니다. 각 노드가 이웃의 정보를 모아 표현을 갱신하면 여러 층을 거쳐 멀리 있는 방의 정보도 전달됩니다.
- **이웃 집계**　이웃의 특성을 합하면 연결 수의 영향이 남고 평균을 내면 줄어듭니다. 모든 이웃의 값이 1일 때 두 방식이 각각 무엇을 보존하는지 비교합니다.

> **실습** PyTorch Geometric [노드와 간선으로 그래프 구성하기](https://pytorch-geometric.readthedocs.io/en/latest/get_started/introduction.html)<br>
> **설계** CS224W [그래프 Transformer의 토큰과 위치 표현 설계](https://web.stanford.edu/class/cs224w/homework/CS224W_Aut2627_HW3.pdf). 문장의 어순에 해당하는 정보가 그래프에서는 무엇인지 따져 봅니다.<br>
> **비교** CS246 [과제 3의 PageRank와 HITS](https://web.stanford.edu/class/cs246/homework/hw3-bundle.zip)는 그래프의 연결 관계로 중요도를 계산합니다. 신경망이 사용하는 노드 특성과 어떤 차이가 있을까요? (ZIP)

<a id="ai-foundations"></a>

## AI Literacy & Judgment

**예약 도우미가 “완료”라고 답했는데 같은 시간에 두 방을 잡았습니다.** 모델이 문장을 만든 것과 서비스가 요청을 제대로 처리한 것을 어떻게 구분할까요?

- [54. 예측과 문장 생성](#54-prediction--generation)에서 출력의 의미를 살펴보고 [55. 문제와 성공 기준](#55-problem-definition)에서 ‘해당 시각에 여덟 명이 쓸 수 있는 방 한 건’처럼 확인 가능한 조건을 정합니다.
- [56. 근거 확인](#56-evidence--verification)에서는 예약 대장과 답변을 대조합니다. [57. 사람의 결정권](#57-human-oversight)에서는 잘못된 예약을 취소하기 전에 누구의 승인이 필요한지 정합니다.

[CS193T](#course-cs193t)에서는 자료를 바꿔 가며 같은 질문에 답하고, [CS224V](#course-cs224v)에서는 답변에 인용한 문서가 실제 주장을 뒷받침하는지 조사합니다.

<a id="1-prediction--generation"></a><a id="parts"></a><a id="분야별-학습"></a><a id="foundations"></a><a id="f-공통-역량과-기반"></a><a id="1부-ai로-풀-문제와-판단"></a><a id="문제-정의와-판단"></a><a id="1부-문제-정의와-판단"></a><a id="f0-ai-문제-해결과-판단"></a><a id="f01-ai-이해"></a><a id="f03-ai와의-협업"></a><a id="1장prediction--generation"></a>

### 54. Prediction & Generation

지난해 참석률은 75%였습니다. 올해 100명이 신청하자 AI가 초대장에 ‘선착순 75명’이라고 썼습니다. **이 숫자는 무엇을 뜻할까요?**

- **수치 예측**　같은 참석률을 가정하면 75명이 올 것으로 예상됩니다. 정원과 선발 방식은 주최 측이 따로 정합니다.
- **문장 생성**　언어 모델은 문장을 토큰이라는 단위로 나누고, 다음에 올 토큰마다 확률을 매깁니다. ‘선착순’이 자연스럽게 이어져도 주최 측이 정한 조건과 다를 수 있습니다.
- **오류와 불확실성**　계약서에 정원이 100명이라면 ‘정원 75명’은 오류입니다. 정원 항목이 비어 있다면 확인이 필요합니다.
- **작업 위임과 지시문**　“예상 인원은 내부 메모에만 쓰고, 초대장에는 확정된 조건만 넣어 주세요.” 이렇게 요청한 뒤 초안 검토와 수정까지 걸린 시간을 직접 쓸 때와 비교합니다.

> **강의** [CS229 집값 예측과 회귀](https://cs229.stanford.edu/summer2019/cs229-notes1.pdf#page=1), [CME295 다음 토큰 예측](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf#page=12)<br>
> **예제** Hugging Face [문장을 토큰으로 나누고 ID로 바꾸는 과정](https://huggingface.co/learn/llm-course/en/chapter2/4#encoding). 예시 문장과 변환 결과를 나란히 볼 수 있습니다.

<a id="2-problem-definition"></a><a id="f02-문제-정의"></a><a id="t61-opportunity--discovery"></a><a id="2장problem-definition"></a>

### 55. Problem Definition

워크숍 담당자는 “예약 챗봇이 필요하다”고 합니다. 기록에는 **회의실을 고르기까지 네 번 검색했다는 사실**만 남았습니다.

- **증상과 원인**　수용 인원을 찾지 못한 사람과 네 곳의 가격을 비교한 사람은 같은 검색 기록을 남길 수 있습니다.
- **사용자 인터뷰**　[“두 번째 검색에서 무엇을 바꾸셨나요?”](#44-product-discovery)라고 물으면 첫 검색에서 부족했던 정보를 알 수 있습니다.
- **제약과 가정**　여덟 명이 앉을 수 있어야 합니다. 좌석 수를 표시하면 더 빨리 고를 수 있다는 가정은 따로 검증합니다.
- **비교 기준**　현재 화면, 인원 필터를 넣은 화면, 필터와 챗봇을 함께 제공하는 화면에서 예약 시간을 비교합니다.
- **성공 지표**　원하는 방과 시각이 예약 대장에 한 건만 남아야 성공입니다. 같은 사람이 세 번 클릭해도 [한 번의 예약 시도로 묶을지](#60-tabular-data--data-quality) 정한 뒤 성공률과 소요 시간을 비교합니다.

> **가이드** Google PAIR [AI가 필요한 문제 구별하기](https://pair.withgoogle.com/chapter/People%20%2B%20AI%20Guidebook%20-%20User%20Needs%20%2B%20Defining%20Success.pdf#page=4), GOV.UK [완료율 계산하기](https://www.gov.uk/service-manual/measuring-success/measuring-completion-rate#calculate-completion-rate)<br>
> **인터뷰** CS193V 과제 4에서 [최근 경험을 인터뷰하고](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/#step-four-conduct-interviews) [해결할 문제를 한 문장으로 쓰기](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/#step-five-define-a-concrete-problem) (시작 파일은 수강생용)

<a id="3-evidence--verification"></a><a id="f04-근거-검증과-판단"></a><a id="3장evidence--verification"></a>

### 56. Evidence & Verification

AI는 ‘좌석 12개에 설치비 포함 20만 원’이라고 답했습니다. 견적서에는 ‘**최대 20명, 대관료 20만 원**’이라고만 적혀 있습니다.

- **주장 분해**　좌석 수, 대관료, 설치비 포함 여부를 따로 적습니다. 하나의 문장 안에서도 확인할 사실은 세 가지입니다.
- **근거 대조**　견적서에서 대관료는 확인됩니다. 최대 수용 인원만으로는 좌석 수나 설치비 포함 여부를 알 수 없습니다.
- **출처 충돌**　다른 견적서에 ‘설치비 별도’가 보이면 지점과 계약 기간부터 맞춰 봅니다. 서로 다른 지점의 가격이라면 두 문서 모두 맞을 수 있습니다.
- **인용과 판단 보류**　각 인용이 해당 주장을 지지하는지, 근거가 빠진 주장은 없는지 [별도 항목으로 평가](#37-benchmark-design)합니다. 지금 공지할 수 있는 금액은 **대관료 20만 원**입니다. 총액은 업체에 문의해야 합니다.

> **강의** CS224V [WikiChat의 사실 검증](https://web.stanford.edu/class/cs224v/lectures_2026/l-freetext.pdf#page=31)<br>
> **논문** [FActScore로 문장을 개별 사실로 나누기](https://aclanthology.org/2023.emnlp-main.741.pdf#page=1), [ALCE로 인용의 정확성과 누락 평가하기](https://aclanthology.org/2023.emnlp-main.398.pdf#page=4)
>
> **사례 비교** [FEVER](https://fever.ai/dataset/fever.html)에서 근거가 주장을 지지하거나 반박하는 사례와 정보가 부족한 사례 비교하기<br>
> **채점 실습** CS193T [예시 답을 직접 판정하고 새 사례에서 채점 기준 시험하기](https://web.stanford.edu/class/archive/cs/cs193t/cs193t.1272/assignments/7-evals/#group-activity-1--eval-arena). 활동 설명은 공개돼 있고 Eval Arena에는 수업 참여 코드가 필요합니다.

<a id="4-human-oversight"></a><a id="f05-시스템-사고"></a><a id="f06-책임-있는-ai-활용"></a><a id="4장human-oversight"></a>

### 57. Human Oversight

팀장이 대여료 35만 원을 승인한 뒤 수수료 2만 원이 붙었습니다. **37만 원을 결제하려면 누구의 승인이 필요할까요?**

- **최소 권한**　빈방을 조회할 때는 날짜와 인원만 전달합니다. 결제 정보는 예약을 확정하는 단계에서만 필요합니다.
- **승인 범위**　승인한 장소와 시각, 금액을 실행 직전에 대조합니다. 35만 원에 대한 승인을 37만 원 결제에 쓸 수는 없습니다.
- **취소와 복구**　다시 승인을 받아 결제했는데 응답이 끊겼다면 주문 번호로 처리 상태부터 조회합니다. 중복 결제라면 취소할 담당자와 절차가 필요합니다.
- **추천과 결정권**　목록의 첫 번째 후보는 눈에 잘 띄어 클릭이 많을 수 있습니다. 클릭 수로 다음 추천을 훈련하면 노출 순서가 선호로 굳어집니다. 사용자가 다른 후보도 비교하고 [선택을 바꿀 수 있게](#45-interaction-design) 합니다.

> **사례** [τ-bench 항공 예약의 확인 절차](https://arxiv.org/pdf/2406.12045v1#page=17), Google PAIR [잘못된 결정을 되돌리는 방법](https://pair.withgoogle.com/chapter/People%20%2B%20AI%20Guidebook%20-%20Errors%20%2B%20Graceful%20Failure.pdf#page=15)<br>
> **논문** [추천 순서가 다음 추천에 미치는 영향](https://arxiv.org/pdf/1710.11214v2#page=1)
>
> **작업 검토** CS193T [코딩 에이전트로 작은 변경을 만들고 결과 확인하기](https://web.stanford.edu/class/archive/cs/cs193t/cs193t.1272/assignments/6-coding-agents/#part-2-individual-ai-tool-work). Claude Code 또는 Codex가 필요합니다.<br>
> **심화 구현** [23. 도구 호출](#23-tool-use--execution)을 익힌 뒤 [CS329Z HW1 문제 13과 14](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf)에서 사용자 승인과 자동 실행 제한을 구현합니다.

이 기준을 [실제 업무에 적용](#47-workflow-redesign)할 때는 사람이 확인하는 시간과 오류를 되돌리는 시간도 계산합니다.

## Programming Foundations

**동료의 프로그램을 같은 입력으로 실행했는데 대여 건수가 달라졌습니다.** 코드와 실행 환경, 입력 자료를 하나씩 맞춰 봅니다.

- [58. Python과 자료구조](#58-python--data-structures), [59. Git과 실행 환경](#59-reproducible-programs)은 [모델 API를 호출](#15-model-apis)하거나 [실패한 테스트를 재현](#31-testing--delivery)할 때 씁니다.
- [60. 표 데이터와 SQL](#60-tabular-data--data-quality)에서 한 행이 무엇을 뜻하는지 정한 뒤 [같은 자료를 다시 처리](#21-data-pipelines--lineage)하거나 [여러 표를 연결](#22-structured-data--knowledge-graphs)해도 건수가 맞는지 검사합니다.

[CS106A](#course-cs106a)에서는 파일을 읽어 Python 딕셔너리에 담고, [CS145](#course-cs145)에서는 여러 표를 연결해 SQL로 집계합니다.

<a id="5-python--data-structures"></a>

### 58. Python & Data Structures

대여 기록이 101행인데 요청 번호는 100개입니다. 어떤 요청이 두 번 나타났는지 찾으려면 숫자와 문자열을 구분하고, 번호별로 기록을 세는 방법을 알아야 합니다.

> **첫 실습** [브라우저에서 Python](https://pyodide.org/en/stable/console.html)을 열고 `17 / 3`과 `17 // 3`을 차례로 입력합니다. [Python 자습서의 계산 예제](https://docs.python.org/ko/3/tutorial/introduction.html#using-python-as-a-calculator)에서 나눗셈과 몫을 구하는 연산의 차이를 확인합니다.

- **자료형과 조건문**　문자열 `"50000"`을 금액으로 비교하려면 숫자로 변환해야 합니다. 값이 없는 경우와 금액이 0원인 경우도 구별합니다.
- **반복문과 자료구조**　리스트에는 순서대로 기록을 쌓고, 딕셔너리에는 요청 번호별 등장 횟수를 셉니다. 집합을 쓰면 고유한 번호의 개수를 바로 셀 수 있습니다. 각 단어를 키로, 그 단어가 나온 문서 집합을 값으로 두면 [역색인](#18-information-retrieval)이 됩니다.
- **함수**　입력 검사와 금액 합산을 나눕니다. 잘못된 행을 발견했을 때 함수가 어떤 값을 돌려줄지 정하고 정상 입력과 비교합니다.

> **강의** Harvard CS50P [입력받은 이름으로 인사하는 프로그램 만들기](https://cs50.harvard.edu/python/notes/0/#creating-code-with-python)<br>
> **문법** Python 자습서 [조건문, 반복문과 함수](https://docs.python.org/ko/3/tutorial/controlflow.html), [리스트, 집합과 딕셔너리](https://docs.python.org/ko/3/tutorial/datastructures.html)
>
> **구현** CS106A [여러 해의 이름 순위 파일 읽기](https://web.stanford.edu/class/archive/cs/cs106a/cs106a.1272/handouts_w2021/homework-6a-babynames.html). 파일을 한 줄씩 읽어 이름과 연도로 순위를 조회할 수 있는 중첩 딕셔너리를 만듭니다.<br>
> **실행 시간 분석** CS161 [입력이 커질 때 실행 시간의 상한 구하기](https://stanford-cs161.github.io/winter2026/assets/files/HW1.pdf#page=2). 두 프로그램을 작은 입력에서 한 번씩 실행한 시간과 알고리즘의 증가율을 구분합니다.

<a id="6-reproducible-programs"></a><a id="서비스-개발"></a><a id="소프트웨어와-데이터"></a><a id="5부-소프트웨어와-데이터"></a><a id="f2-소프트웨어-엔지니어링"></a><a id="f21-프로그래밍-기초"></a><a id="18장reproducible-programs"></a><a id="18-reproducible-programs"></a>

### 59. Reproducible Programs

같은 파일을 읽었다는데 두 사람의 집계 결과가 다릅니다. 코드를 고치기 전에 서로의 실행 조건을 비교합니다.

- **환경과 패키지**　프로젝트마다 가상 환경을 만들고 Python과 라이브러리 버전을 기록합니다. 실행한 명령과 설정도 일치해야 차이의 원인을 좁힐 수 있습니다.
- **Git**　작업 중인 변경, 다음 커밋에 넣은 변경, 마지막 커밋을 구별합니다. 집계 규칙을 바꾼 커밋을 찾고 그 전후에 같은 입력을 넣어 봅니다.
- **데이터 버전**　파일 이름이 같아도 내용이 달라질 수 있습니다. 입력의 버전이나 해시와 코드의 커밋을 함께 남깁니다.

> **기초** Python [가상 환경과 패키지](https://docs.python.org/ko/3/tutorial/venv.html), Pro Git [변경 내역 확인하기](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository)<br>
> **실습** Software Carpentry [작업 파일, 스테이징 영역, 커밋 비교하기](https://swcarpentry.github.io/git-novice/04-changes.html)
>
> **논문** [Good Enough Practices in Scientific Computing](https://arxiv.org/abs/1609.00037)에서 데이터와 분석 코드 관리하기

같은 환경을 다시 만들 수 있다면 기존 코드의 [동작을 명세](#30-software-design--access-control)하거나 앱에서 [모델 API를 호출](#15-model-apis)해 봅니다. 저장한 모델을 [서버로 배포](#12-inference--serving)할 때도 훈련에 쓴 환경과 입력 형식이 필요합니다.

<a id="data-engineer"></a><a id="7-tabular-data--data-quality"></a>

### 60. Tabular Data & Data Quality

같은 요청 번호로 ‘신청’과 ‘반납’이 한 행씩 있습니다. 두 행 중 하나를 지우면 대여 기간을 계산할 수 없습니다.

- **행의 단위**　요청 한 건을 기록하는 표와 상태 변경 한 번을 기록하는 표는 키가 다릅니다. 어느 열이 행을 구별하는지 먼저 정합니다.
- **결측과 중복**　반납일이 비어 있으면 아직 대여 중인지, 기록이 빠졌는지 확인합니다. 중복 여부는 요청 번호와 상태, 발생 시각을 함께 비교해 판단합니다.
- **집계**　팀별 대여 건수는 고유한 요청 수로, 처리 작업량은 상태 변경 횟수로 셉니다. 같은 표라도 질문에 따라 분모가 달라집니다.
- **SQL**　회의실별 예약 건수를 구할 때는 방 목록에 해당 시간의 유효한 예약을 `LEFT JOIN`한 뒤 방 번호로 묶습니다. 빈방에도 한 행이 남기 때문에 `COUNT(*)`는 1, 예약 번호가 있는 행만 세는 `COUNT(request_id)`는 0입니다.

> **Python** pandas [특정 열을 기준으로 중복 판별하기](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.drop_duplicates.html), [그룹별 건수와 평균 비교하기](https://pandas.pydata.org/docs/getting_started/intro_tutorials/06_calculate_statistics.html#aggregating-statistics-grouped-by-category)
>
> **SQL 기초** SQLBolt [SELECT로 열 선택하기](https://sqlbolt.com/lesson/select_queries_introduction), [집계 함수와 GROUP BY로 그룹별 건수 구하기](https://sqlbolt.com/lesson/select_queries_with_aggregates) (브라우저)<br>
> **SQL 조인** SQLBolt [두 표 연결하기](https://sqlbolt.com/lesson/select_queries_with_joins), [직원이 없는 건물까지 조회하기](https://sqlbolt.com/lesson/select_queries_with_outer_joins) (브라우저)<br>
> **강의와 과제** CS145 [조인에서 행이 늘어나는 이유](https://cs145.web.app/Module1-SQL/joins.html)와 [공개 데이터에 관한 세 질문을 SQL로 풀기](https://cs145.web.app/projects/project1.html). 프로젝트는 Google 계정과 BigQuery가 필요합니다.

표를 합친 뒤 금액이 달라지면 [조인 결과](#22-structured-data--knowledge-graphs)에서 중복을 찾습니다. 집계한 값으로 [예측 모델의 입력](#61-linear-algebra--numpy)을 만들거나, [두 집단의 차이를 해석](#62-probability--uncertainty)할 때도 같은 단위로 셌는지 먼저 확인합니다.

<a id="ml-engineer"></a><a id="811예측과-검증"></a>

## Mathematics & Machine Learning

**어디까지 계산해 봐야 모델의 동작을 설명할 수 있을까요?** 필요한 수학은 확인하려는 결과에 따라 다릅니다.

- **예측을 검증할 때**　[61. 벡터와 행렬](#61-linear-algebra--numpy) → [62. 확률과 표본](#62-probability--uncertainty) → [63. 회귀와 분류](#63-statistical-learning) → [64. 모델 검증](#64-model-validation)
- **모델을 훈련할 때**　[65. 미분과 최적화](#65-derivatives--optimization) → [66. 신경망과 역전파](#66-neural-networks--backpropagation) → [67. PyTorch 훈련 루프](#67-pytorch-training-loops) → [4. 사전훈련](#4-pretraining--scaling-laws)
- **행동을 선택할 때**　[68. 상태 공간 탐색](#68-state-space-search)은 [자료구조](#58-python--data-structures)에서, [69. 강화학습](#69-reinforcement-learning)은 [기댓값](#62-probability--uncertainty)에서 출발합니다. 각각 [에이전트의 계획](#25-planning--recovery)과 [보상을 이용한 모델 훈련](#8-reinforcement-learning-with-verifiable-rewards)으로 이어집니다.

[CS109 공개 교재](https://chrispiech.github.io/probabilityForComputerScientists/en/index.html)에는 조건부확률과 표본 분포의 계산 예제가 있습니다. [CS129](#course-cs129)는 회귀와 역전파를 손으로 풀어 보고, [CS231n](#course-cs231n)은 PyTorch로 이미지 분류기를 훈련합니다.

### 61~64　예측과 검증

<a id="8-linear-algebra--numpy"></a><a id="tracks"></a><a id="t-전문-트랙"></a><a id="t1t6-분야별-자료"></a><a id="모델-개발"></a><a id="모델이-배우는-원리"></a><a id="2부-모델이-배우는-원리"></a><a id="f1-ai와-계산의-기반"></a><a id="f11-수학과-통계"></a>

#### 61. Linear Algebra & NumPy

주문 32건에 거리와 물량이 하나씩 있습니다. 두 특성에 서로 다른 가중치를 주고 한 번의 연산으로 주문별 점수를 계산합니다.

- **벡터와 내적**　한 주문을 `[거리, 물량]`으로 나타냅니다. 각 성분에 가중치를 곱하고 합하면 점수 하나가 됩니다.
- **행렬 곱**　입력 행렬의 크기가 `(32, 2)`, 가중치의 크기가 `(2, 1)`이면 결과는 `(32, 1)`입니다. 두 행렬의 어느 축이 특성 수에 해당하는지 확인합니다.
- **배열과 브로드캐스팅**　NumPy에서 `(32, 1)`인 예측값과 `(32,)`인 정답을 빼면 결과가 `(32, 32)`로 커집니다. 주문별 오차를 구하려면 두 배열의 모양을 맞춥니다.

> **교재** Dive into Deep Learning [벡터의 내적과 행렬 곱](https://d2l.ai/chapter_preliminaries/linear-algebra.html)<br>
> **실습** NumPy [배열의 차원과 모양 확인하기](https://numpy.org/doc/stable/user/absolute_beginners.html#array-attributes), PyTorch [텐서의 원소별 곱과 행렬 곱 비교하기](https://docs.pytorch.org/tutorials/beginner/basics/tensorqs_tutorial.html#operations-on-tensors)

<a id="9-probability--uncertainty"></a><a id="5장probability--uncertainty"></a><a id="5-probability--uncertainty"></a>

#### 62. Probability & Uncertainty

배송 지연의 90%를 찾아내는 경보가 있습니다. **경보를 받은 주문 중 90%가 늦는다는 뜻일까요?**

- **조건부확률**　주문 1,000건 중 10건이 늦었고 그중 9건에 경보가 울렸습니다. 제때 도착한 주문에서도 경보가 11번 울렸습니다.
- **베이즈 규칙**　늦은 주문을 기준으로 보면 9/10을 잡았습니다. 경보가 울린 주문을 기준으로 보면 9/20, 즉 45%가 늦었습니다. 지연이 드문 서비스에서는 오경보가 이 비율을 크게 바꿉니다.
- **표본과 신뢰구간**　경보 20건 중 9건과 2,000건 중 900건은 비율이 같습니다. 독립 표본이라면 후자의 신뢰구간이 더 좁습니다.
- **기댓값과 분산**　지연 시간이 0분과 20분일 확률이 각각 절반이면 기댓값은 10분입니다. 항상 10분 늦는 경우와 평균은 같아도 지연 시간의 분산은 다릅니다.
- **확률 보정**　모델이 지연 확률을 80%로 예측한 주문만 모아 실제로 80%가 늦었는지 확인합니다.

> **교재** CS109 [조건에 따라 표본 공간이 달라지는 이유](https://chrispiech.github.io/probabilityForComputerScientists/en/part1/cond_prob/)<br>
> **강의** CS229 [조건부 분포와 베이즈 규칙](https://cs229.stanford.edu/section/cs229-prob.pdf#page=8)
>
> **모의실험** Seeing Theory에서 [사전분포 바꾸기](https://seeing-theory.brown.edu/bayesian-inference/index.html), [표본 크기와 신뢰구간 비교하기](https://seeing-theory.brown.edu/frequentist-inference/index.html)<br>
> **검증** scikit-learn [예측 확률과 실제 비율을 보정 곡선으로 비교하기](https://scikit-learn.org/stable/auto_examples/calibration/plot_compare_calibration.html)

경보를 낼 기준은 [검증 데이터](#64-model-validation)로 정합니다. 표본에서 관측한 비율 차이를 실제 서비스에서도 기대할 수 있는지는 [두 집단의 비교](#39-statistical-comparison)에서 다룹니다.

<a id="10-statistical-learning"></a><a id="f15-통계적-학습과-모델-선택"></a><a id="6장statistical-learning"></a><a id="6-statistical-learning"></a>

#### 63. Statistical Learning

배송팀은 **지연 시간**을, 고객센터는 **30분 초과 여부**를 예측하려고 합니다. 같은 배송 기록으로도 정답과 평가 기준이 달라집니다.

- **입력과 목표값**　주문 시점에 아는 거리와 물량을 입력으로 쓰고 실제 지연 시간을 정답으로 둡니다. 배송이 끝난 뒤에야 알 수 있는 정보가 입력에 들어가면 평가가 왜곡됩니다.
- **회귀와 분류**　회귀에서는 지연 시간을 분 단위로 예측합니다. 분류에서는 30분 초과 확률을 구해 알림 여부를 정합니다.
- **결정 트리와 앙상블**　트리는 거리나 물량에 따라 주문을 나눕니다. 여러 트리의 예측을 평균 내거나 앞선 모델이 남긴 오차를 다음 트리가 줄이게 할 수 있습니다.
- **비지도학습**　지연 기록이 없어도 군집화로 비슷한 주문을 묶거나 PCA로 변동을 많이 보존하는 축을 찾을 수 있습니다.

> **교재** [An Introduction to Statistical Learning](https://www.statlearning.com/resources-python) 3~4장 회귀와 분류, 8장 트리, 12장 비지도학습
>
> **계산** CS129 [집값을 예측하는 선형 회귀](https://web.stanford.edu/class/cs129/pset_2026/HW1_2026.pdf)와 [로지스틱 회귀](https://web.stanford.edu/class/cs129/pset_2026/HW1_2026.pdf#page=7)가 각각 어떤 값을 예측하는지 구분합니다. 정답이 없을 때는 [K-means로 만든 군집을 평가](https://web.stanford.edu/class/cs129/pset_2026/PSET3_2026.pdf#page=5)해 봅니다.<br>
> **실습** scikit-learn [특성 행렬과 정답으로 모델을 훈련하고 새 입력 예측하기](https://scikit-learn.org/stable/getting_started.html#fitting-and-predicting-estimator-basics)<br>
> **구현** CS124 [로지스틱 회귀로 텍스트 분류하기](https://github.com/cs124/pa2-logistic-regression). 문장을 수치 특성으로 바꾼 뒤 분류기의 예측과 오차를 구합니다.

<a id="11-model-validation"></a>

#### 64. Model Validation

전체 주문의 1%만 늦는다면 항상 ‘정시 도착’이라고 해도 정확도는 99%입니다. 이 모델은 늦는 주문을 한 건도 찾아내지 못합니다.

- **기준선과 지표**　지연 시간은 분 단위 평균 절대 오차로 비교합니다. 경보의 정밀도는 경보 중 실제 지연 비율, 재현율은 지연 중 경보로 잡은 비율입니다.
- **데이터 분할**　4월 자료로 훈련하고 5월 자료로 설정을 고릅니다. 6월 자료는 최종 평가에만 씁니다. 미래 주문을 예측하는 상황이라면 검증할 때도 시간 순서를 지킵니다.
- **분류 임곗값**　검증용 주문 1,000건 중 10건이 늦었습니다. 경보 기준을 높이자 오탐은 12건에서 2건으로, 놓친 지연은 2건에서 4건으로 바뀌었습니다. 불필요한 경보 10건을 줄이는 이익과 지연 2건을 더 놓치는 손실을 비교합니다.
- **과적합과 정규화**　훈련 오차만 줄어들면 모델 복잡도를 낮추거나 가중치 크기에 페널티를 줍니다. 같은 검증 표본에서 기준선과 비교합니다.
- **교차 검증**　표본을 여러 번 나눠 결과가 얼마나 흔들리는지 봅니다. 같은 고객의 기록을 묶어야 하는지, 시점별로 나눠야 하는지는 실제 예측 시나리오에 달려 있습니다.

> **관찰** Google [임곗값에 따른 오탐과 누락](https://developers.google.com/machine-learning/crash-course/classification/thresholding?hl=ko#effect_of_threshold_on_true_and_false_positives_and_negatives), [정밀도와 재현율](https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall?hl=ko), scikit-learn [임곗값을 바꿔 예측 결과 비교하기](https://scikit-learn.org/stable/auto_examples/model_selection/plot_tuned_decision_threshold.html#tuning-the-decision-threshold)<br>
> **실습** scikit-learn [정밀도와 재현율 계산하기](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.precision_recall_fscore_support.html), [모델 복잡도와 과적합 관찰하기](https://scikit-learn.org/stable/auto_examples/model_selection/plot_underfitting_overfitting.html)<br>
> **교차 검증** ISLP [교차 검증 노트북](https://github.com/intro-stat-learning/ISLP_labs/blob/stable/Ch05-resample-lab.ipynb)
>
> **계산** CS129 [혼동 행렬과 ROC 곡선](https://web.stanford.edu/class/cs129/pset_2026/HW1_2026.pdf#page=9)으로 분류 기준을 점검하고, [편향과 분산](https://web.stanford.edu/class/cs129/pset_2026/HW2_2026.pdf#page=4)이 예측 오차에 얼마나 기여하는지 유도합니다.<br>
> **프로젝트** CS230 [비교할 기준 모델, 중간 실험, 최종 결과 정리하기](https://cs230.stanford.edu/project/#project-deliverables). 결과를 해석하는 데 필요한 실험 조건을 확인합니다.

검증을 마친 모델은 [서버로 배포](#12-inference--serving)해 [실제 오류율](#40-error-analysis--monitoring)을 추적합니다. 신경망이 훈련 중에 파라미터를 어떻게 바꾸는지는 [65. 미분과 최적화](#65-derivatives--optimization)에서 다룹니다.

<a id="1214신경망-훈련"></a>

### 65~67　신경망 훈련

[행렬 곱](#61-linear-algebra--numpy)으로 신경망의 출력을 계산하고, 오차를 줄이도록 가중치를 바꿉니다.

<a id="12-derivatives--optimization"></a>

#### 65. Derivatives & Optimization

배송 지연을 20분으로 예측했지만 실제로는 35분 늦었습니다. **15분의 오차를 줄이려면 어느 가중치를 얼마나 바꿔야 할까요?**

- **손실 함수**　오차를 제곱하면 큰 오차에 더 많은 비용을 부과합니다. 여러 주문의 손실을 평균 내면 모델이 줄여야 할 값 하나가 됩니다.
- **미분과 기울기**　예측이 `2w`, 정답이 1이면 손실을 `(2w − 1)² / 2`로 둘 수 있습니다. 미분하면 `2(2w − 1)`입니다. `w = 1.5`에서 기울기는 4이므로 가중치를 조금 줄이면 손실이 내려갑니다.
- **연쇄법칙**　가중치가 예측을 바꾸고 예측이 손실을 바꿉니다. 위 식에서 예측에 대한 손실의 미분은 `2w − 1`, 가중치에 대한 예측의 미분은 2입니다. 두 값을 곱하면 가중치에 대한 손실의 미분이 됩니다.
- **기울기 검산**　가중치 하나를 기준값에서 조금 늘렸다가 줄입니다. 두 손실의 차이를 두 가중치 값의 차이로 나누면 자동 미분과 비교할 근삿값이 나옵니다.
- **경사하강법**　학습률이 0.1이면 가중치는 `1.5 − 0.1 × 4 = 1.1`이 됩니다. 한 번에 너무 멀리 움직이면 손실이 오히려 커질 수 있습니다.

> **교재** Dive into Deep Learning [기울기와 연쇄법칙](https://d2l.ai/chapter_preliminaries/calculus.html)<br>
> **실습** PyTorch [자동 미분으로 기울기 확인하기](https://docs.pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html)

<a id="13-neural-networks--backpropagation"></a><a id="f13-머신러닝과-신경망-기초"></a><a id="f13-신경망과-언어-모델"></a><a id="7장neural-networks--optimization"></a><a id="7-neural-networks--optimization"></a>

#### 66. Neural Networks & Backpropagation

거리가 똑같아도 물량이 일정 수준을 넘으면 배송이 급격히 늦어집니다. 신경망은 이런 비선형 관계를 여러 층에 걸쳐 표현합니다.

- **순전파**　선형층이 입력을 가중합으로 바꾸고 ReLU 같은 활성화 함수가 비선형성을 더합니다. 선형 연산만 여러 번 적용하면 하나의 선형 연산으로 합칠 수 있습니다.
- **분류와 손실**　softmax로 지연 여부에 대한 점수를 확률로 바꿉니다. 교차엔트로피 손실은 실제로 늦은 주문에 낮은 지연 확률을 줄수록 커집니다. 실제 분포를 알 때와 비교해 늘어난 평균 로그 손실이 KL 발산입니다.
- **역전파**　[연쇄법칙](#65-derivatives--optimization)으로 출력에서 입력 방향으로 거슬러 올라가며 손실을 각 가중치로 미분합니다. 한 층의 출력이 다음 층의 입력이므로 둘의 차원이 맞아야 합니다.

> **강의** CS224N [계산 그래프와 역전파](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture03-neuralnets.pdf#page=56)<br>
> **교재** Dive into Deep Learning [확률과 교차엔트로피](https://d2l.ai/chapter_linear-classification/softmax-regression.html), [다층 퍼셉트론의 행렬 미분](https://d2l.ai/chapter_multilayer-perceptrons/backprop.html)
>
> **계산** CS129 [순전파와 역전파](https://web.stanford.edu/class/cs129/pset_2026/HW2_2026.pdf#page=6)에서 층별 행렬의 모양을 정하고 기울기를 계산합니다.<br>
> **검산** PyTorch [선형층과 활성화 함수 연결하기](https://docs.pytorch.org/tutorials/beginner/basics/buildmodel_tutorial.html#model-layers), CS224N 과제 2 [softmax 손실 기울기 검산하기](https://web.stanford.edu/class/cs224n/assignments_w26/a2.pdf#page=2)

<a id="14-pytorch-training-loops"></a>

#### 67. PyTorch Training Loops

첫 배치의 손실은 줄었는데 두 번째 배치부터 값이 크게 흔들립니다. 한 번의 갱신에서 어떤 값이 남고 사라지는지 추적합니다.

- **배치**　데이터를 묶어 읽고, 모델 출력과 정답의 차원을 확인합니다. [배열의 모양](#61-linear-algebra--numpy)을 잘못 맞추면 다른 주문의 정답과 비교할 수 있습니다.
- **파라미터 갱신**　매 배치마다 한 번 갱신한다면 이전 기울기를 지우고 손실을 계산한 뒤 `backward()`와 `step()`을 차례로 호출합니다. Adam은 기울기와 그 제곱의 이동평균을 사용해 갱신 폭을 조절합니다.
- **검증**　평가 모드에서 기울기 계산을 끄고 검증 손실을 잽니다. 훈련 손실이 계속 내려가도 검증 손실이 올라가면 과적합을 의심합니다.

> **예제** PyTorch [훈련 루프와 검증 루프를 나란히 읽기](https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html#optimization-loop). 이미지 분류 예제에서 옵티마이저를 호출하는 위치를 비교합니다.<br>
> **훈련** CS231n [CIFAR-10으로 PyTorch 이미지 분류기 훈련](https://cs231n.github.io/assignments2026/assignment2/#q4-pytorch-on-cifar-10). 훈련과 검증을 나누고 같은 데이터에서 모델 구조를 바꿔 봅니다. (Colab, GPU 권장)

한 번의 갱신을 이해했다면 [언어 모델을 훈련할 데이터](#3-training-data)를 준비하거나 [GPU에서 가장 오래 걸리는 연산](#9-gpu-performance)을 찾을 수 있습니다.

<a id="1516경로-탐색과-의사결정-선택"></a>

### 68~69　경로 탐색과 의사결정

이동 비용을 미리 알면 목적지까지 가장 빠른 경로를 계산할 수 있습니다. 실제로 길을 달려 봐야 비용을 안다면 경험을 쌓으며 경로를 고르는 방법을 배웁니다.

<a id="15-state-space-search"></a><a id="f12-알고리즘과-인공지능"></a><a id="8장search--decision-making"></a><a id="8-search--decision-making"></a>

#### 68. State-Space Search

배송 시간을 예측했다면 이제 경로를 고를 차례입니다. 경로 A는 두 구간에 12분, B는 세 구간에 9분이 걸립니다. **구간이 가장 적은 길과 가장 빨리 도착하는 길**이 다릅니다.

- **상태 공간**　교차로를 상태로, 도로를 따라 이동하는 일을 행동으로 둡니다. 여러 곳에 배송한다면 같은 교차로에서도 남은 배송지에 따라 다음 선택이 달라집니다.
- **너비 우선 탐색**　큐에 넣은 순서로 탐색하면 구간이 적은 A를 먼저 찾습니다. 구간별 비용이 같다면 비용도 최소입니다.
- **균일 비용 탐색과 A\***　누적 시간 순으로 탐색하면 B를 찾습니다. A*는 남은 시간의 추정치까지 더해 총비용이 작을 것으로 예상되는 경로부터 살핍니다.

> **교재** UC Berkeley CS188 [기본 탐색](https://inst.eecs.berkeley.edu/~cs188/textbook/search/uninformed.html), [A*와 휴리스틱](https://inst.eecs.berkeley.edu/~cs188/textbook/search/informed.html)<br>
> **탐색 순서** CS161 [한 그래프에서 너비 우선과 깊이 우선 탐색 순서 비교](https://stanford-cs161.github.io/winter2026/assets/files/HW5.pdf#page=2)
>
> **실습** [CS188 Pacman 프로젝트](https://inst.eecs.berkeley.edu/~cs188/sp25/projects/proj1/)에서 같은 미로에 너비 우선 탐색, 균일 비용 탐색, A* 적용하기<br>
> **구현** CS221 [순서가 정해지지 않은 경유지를 거치는 최단 경로](https://stanford-cs221.github.io/autumn2026/assignments/hw3_route/index.html#3a)와 [A* 탐색](https://stanford-cs221.github.io/autumn2026/assignments/hw3_route/index.html#4a). 현재 위치 외에 이미 거친 장소를 어떻게 상태로 표현할까요?

<a id="16-reinforcement-learning"></a>

#### 69. Reinforcement Learning

같은 길도 교통 상황에 따라 소요 시간이 달라집니다. 지금 우회하면 다음 배송에 어떤 영향이 있을까요?

- **마르코프 결정 과정**　도로가 막힐 수 있다면 행동별로 다음 상태의 확률과 보상을 정합니다. 정체를 관찰한 뒤 우회할지 결정하는 규칙이 정책입니다.
- **보상과 가치**　이동 시간에 음수 부호를 붙여 보상으로 쓰면 오래 걸릴수록 불리합니다. 한 상태의 가치는 정책을 따를 때 받을 누적 보상의 기댓값입니다.
- **경험에서 학습하기**　도로별 정체 확률을 모르면 실제 이동 결과로 추정치를 갱신합니다. 아직 덜 가 본 경로를 탐색할지 이미 빠른 길을 이용할지 결정해야 합니다.

> **교재** UC Berkeley CS188 [마르코프 결정 과정](https://inst.eecs.berkeley.edu/~cs188/textbook/mdp/markov-decision-processes.html), [강화학습](https://inst.eecs.berkeley.edu/~cs188/textbook/rl/rl.html)
>
> **모형을 알 때** CS234 [RiverSwim에서 가치 반복과 정책 반복 비교](https://web.stanford.edu/class/cs234/assignments/a1/CS234_A1_Questions.pdf#page=7). 행동에 따른 전이 확률을 사용해 정책을 계산합니다.<br>
> **직접 탐색할 때** CS221 [MountainCar의 Q-learning](https://stanford-cs221.github.io/autumn2026/assignments/hw4_mountaincar/index.html#4a). 차를 움직여 관찰한 보상과 다음 상태로 행동 가치를 갱신합니다.<br>
> **기록만 있을 때** CS238 [세 가지 환경의 관측 데이터로 정책 구하기](https://aa228.stanford.edu/project-2/). 새 행동을 시험할 수 없다면 어떤 상태의 추정이 불확실할지 따져 봅니다.

행동이 토큰 생성이라면 [7. 선호 쌍](#7-preference-alignment)과 [8. 정답 검증기](#8-reinforcement-learning-with-verifiable-rewards)가 각각 어떤 훈련 신호를 주는지 비교할 수 있습니다. 시범 동작이 주어진다면 CS224R [모방학습과 DAgger](https://cs224r.stanford.edu/material/hw1/CS224R_2026_Homework_1.pdf#page=6)에서 정책이 잘못 들어선 상태를 어떻게 보완하는지 살펴봅니다.

## 적용 분야

제조 현장의 불량 검사에서는 놓치면 손실이 큰 결함부터 정합니다. 이 판단에는 **도메인** 지식이 필요합니다. 미세한 균열을 사진으로 찾을지 영상으로 추적할지에 따라 **모달리티**와 분석 방법이 달라집니다.

<a id="domains"></a><a id="도메인별-실습"></a>

### 도메인

- **<a id="소프트웨어-개발"></a>소프트웨어**　앱을 다시 시작해도 저장한 기록이 남는지 확인합니다. [CS193V 앱 구현 과제](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a6/#step-two-decide-what-you-want) (시작 파일은 수강생용)
- **<a id="기업-업무"></a>기업 업무**　구매 요청 작성과 발주 승인의 책임을 분리합니다. [MS&E 203 팀 운영 합의서](https://www.msande203.com/project/#charter)
- **<a id="의료"></a>의료**　[CS277의 진료 기록](https://web.stanford.edu/class/cs277/winter2026/assets/lectures/L16.pdf#page=15)을 시간순으로 놓으면 예측 시점에 어떤 정보를 쓸 수 있었는지 보입니다. 나중에 나온 검사 결과는 입력에서 뺍니다.
  - [BIODS 220 전자의무기록](https://web.stanford.edu/class/archive/biods/biods220/biods220.1222/lectures/lecture6.pdf#page=46)과 [측정값과 진료 기록을 이용하는 과제](https://web.stanford.edu/class/archive/biods/biods220/biods220.1222/assignment2.html) (2021년 가을, 실행에는 MIMIC-III 접근 권한과 GCP 환경 필요)
  - [CS224V 문헌 검색 결과 검토](https://web.stanford.edu/class/cs224v/cs224v_2026_hw1.pdf)와 [CS277 의료 문서 요약 평가](https://web.stanford.edu/class/cs277/winter2026/assets/lectures/L5.pdf#page=16). 검색에서 빠진 근거와 요약할 때 누락된 정보를 구별합니다.
- **<a id="과학-연구"></a>과학 연구**　가설 생성, 실험, 결과 해석에 쓴 기록을 추적합니다. [The AI Scientist의 연구 과정](https://arxiv.org/pdf/2408.06292v1#page=3)
- **<a id="로보틱스"></a>로보틱스**　관절의 움직임과 로봇 끝단의 위치를 연결하고, 목표 궤적을 따라가는 제어 문제를 다룹니다. [CS223A 학습 목표](https://cs.stanford.edu/group/manips/teaching/cs223a/) [CS123 보행 훈련](https://cs123-stanford.readthedocs.io/en/latest/schedule/labs/fall-26/lab-4.html#step-3-from-scratch-part-i-velocity-tracking)에서는 [보상](#69-reinforcement-learning)을 바꿔 가며 목표 속도와 실제 속도를 비교합니다. (Colab GPU와 W&B 계정, 실물 검증에는 Pupper 로봇 필요)
- **<a id="교육"></a>교육**　AI가 맡는 활동과 학습자가 스스로 보여 줘야 할 역량을 구분합니다. [Stanford Teaching Commons 과제 설계 가이드](https://teachingcommons.stanford.edu/teaching-guides/artificial-intelligence-teaching-guide/integrating-ai-assignments)
- **<a id="금융"></a>금융**　재무 문서 속 숫자의 단위와 기간을 맞춘 뒤 계산 근거를 확인합니다. [CS224N 재무 질의응답 학생 프로젝트](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1246/final-reports/256942674.pdf#page=2) (2024년 봄)
- **<a id="법률"></a>법률**　인용이 가리키는 원문을 열고 해당 구절이 결론을 뒷받침하는지 확인합니다. [Stanford Law School의 인용 검증 사례](https://ailearninghub.law.stanford.edu/harvey-ai-at-sls/legal-research/)
- **<a id="제조"></a>제조**　재료 표면의 결함을 사진에서 탐지하고 놓친 불량과 불필요한 재검을 구분합니다. [CS230 학생 프로젝트 보고서](https://cs230.stanford.edu/projects_fall_2019/reports/26251851.pdf#page=1) (2019년 가을)
- **<a id="기타-산업"></a>다른 산업에 적용하기**　현장 담당자의 최근 작업에서 반복되는 판단과 예외를 찾습니다. [CS193V 인터뷰 과제](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/#step-four-conduct-interviews) (시작 파일은 수강생용)

<a id="modalities"></a><a id="모달리티별-실습"></a>

### 모달리티

- **<a id="언어"></a>언어** 같은 문자열도 문자, 바이트, 토큰 중 무엇을 세느냐에 따라 길이가 달라집니다. [CS336 과제 1의 Unicode Encodings](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf)
- **<a id="이미지"></a>이미지**　픽셀을 패치로 묶고 각 패치의 위치를 표현합니다. [CME296 Vision Transformer](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf#page=82)
- **<a id="영상"></a>영상**　공간에 시간 축이 더해지면 프레임 사이의 움직임과 일관성도 중요해집니다. [CME296 영상 생성](https://cme296.stanford.edu/slides/spring26-cme296-lecture8.pdf#page=53)
- **<a id="음성"></a>음성**　단어 오류율이 같아도 사람 이름이나 수량을 잘못 받아쓴 영향은 다릅니다. [CS224S 단어 오류율](https://web.stanford.edu/class/cs224s/semesters/2024-spring/lecture-slides/224s.24.lec7.pdf#page=19)
- **<a id="멀티모달"></a>멀티모달**　이미지와 설명을 한 공간에 놓고 짝이 맞는지 비교합니다. [CME296 이미지와 텍스트의 공동 표현](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf#page=104)
- **<a id="그래프"></a>그래프**　같은 관계를 표의 키와 그래프의 간선으로 표현합니다. [CS224V 표와 그래프](https://web.stanford.edu/class/cs224v/lectures_2026/l-agentic.pdf#page=4)
- **<a id="공간-데이터"></a>공간 데이터**　[CS231A 핀홀 카메라 모델](https://web.stanford.edu/class/cs231a/lectures_2025/lecture2_camera_models.pdf#page=11)에서 한 픽셀만으로 깊이를 알 수 없는 이유를 살펴봅니다. [두 시점에서 같은 점의 위치를 찾으면](https://web.stanford.edu/class/cs231a/hw_2025_spring/ps2.pdf#page=6) 삼각측량으로 3차원 위치를 추정할 수 있습니다. (2025년 봄)

<a id="학습-자료"></a><a id="learning-materials"></a><a id="강의와-참고-자료"></a>

## 참고 자료

<a id="주제별-수업-예시"></a><a id="stanford-강의-자료"></a><a id="stanford-강의자료와-과제-원문"></a>

### Stanford 강좌

강좌명은 공식 강의 페이지로, 관련 절은 이 로드맵의 개념과 예제로 이어집니다.

#### 모델의 원리와 훈련

- <a id="course-cme295"></a>**[CME295 Transformers and Large Language Models](https://cme295.stanford.edu/)** 2026년 가을<br>
  **강의** [Transformer에서 에이전트와 평가까지](https://cme295.stanford.edu/syllabus) 전체 구조를 살펴봅니다. 별도 과제는 없습니다.<br>
  자료 [다음 토큰 예측](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf#page=12), [LoRA](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf#page=53), [화면 조작](https://cme295.stanford.edu/slides/fall26-cme295-lecture6.pdf#page=146)<br>
  관련 절 [02 Transformer](#2-transformers--decoding), [06 LoRA](#6-fine-tuning--lora), [28 화면 조작](#28-coding--computer-use)
- <a id="course-cs224n"></a>**[CS224N Natural Language Processing with Deep Learning](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/)** 2026년 겨울<br>
  **유도와 구현** [Word2Vec](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/assignments_w26/a2.pdf)과 [Self-Attention](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/assignments_w26/a3.pdf)을 수식으로 풀고 [작은 GPT의 빈 모듈](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/assignments_w26/a3.pdf#page=5)을 채워 훈련합니다. [과제 3 전체](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/assignments_w26/a3.pdf), [시작 코드 ZIP](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/assignments_w26/a3.zip)<br>
  관련 절 [01 임베딩](#1-tokenization--embeddings), [02 Attention](#2-transformers--decoding), [06 미세조정](#6-fine-tuning--lora), [19 RAG](#19-retrieval-augmented-generation)

  <details>
  <summary>CS224N 강의 슬라이드와 기울기 계산 문제</summary>

  - [역전파](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture03-neuralnets.pdf#page=56), [과제 2의 softmax 기울기](https://web.stanford.edu/class/cs224n/assignments_w26/a2.pdf#page=2), [검색 성능과 답변 정확도](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture10-rag-agents.pdf#page=24)
  - [Self-Attention](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture05-transformers.pdf#page=42), [In-Context Learning](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture07-pretraining.pdf#page=46), [프롬프트와 미세조정](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture09-peft.pdf#page=23)
  - [LoRA](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture09-peft.pdf#page=46), [RLHF](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture08-posttraining.pdf#page=35), [지식 증류](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture10-rag-agents.pdf#page=9)
  - [추론 시 연산량과 답 선택](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture13-reasoning-part2.pdf#page=57)

  </details>
- <a id="course-cs336"></a>**[CS336 Language Modeling from Scratch](https://cs336.stanford.edu/)** 2026년 봄<br>
  **구현과 실험** 토크나이저와 Transformer를 구현한 뒤 훈련을 가속하고 연산 예산을 추정합니다. 웹 문서 정제와 GRPO도 실험합니다. [다섯 과제와 연산 환경](https://cs336.stanford.edu/#coursework)에서 GPU가 필요한 실험을 확인할 수 있습니다.<br>
  관련 절 [01 토큰화](#1-tokenization--embeddings), [02 모델 구조](#2-transformers--decoding), [03 데이터](#3-training-data), [04 훈련 예산](#4-pretraining--scaling-laws), [08 사후훈련](#8-reinforcement-learning-with-verifiable-rewards), [09 GPU](#9-gpu-performance), [10 분산 훈련](#10-distributed-training)

  <details>
  <summary>CS336 강의 영상, 과제 1~5와 시작 코드</summary>

  [강의 일정](https://cs336.stanford.edu/#schedule)과 [강의 영상](https://www.youtube.com/playlist?list=PLoROMvodv4rMqXOcazWaTUHhq-yembLCV), [Dan Fu 초청 강연](https://www.youtube.com/watch?v=9EEm4iMAF5s)

  [선수지식](https://cs336.stanford.edu/#content)은 Python과 PyTorch, 신경망, 메모리 계층, 선형대수와 미적분, 기초 확률과 통계입니다. 작은 입력으로 코드를 점검할 때는 CPU로 시작할 수 있습니다. 본격적인 훈련에는 GPU가 필요합니다.

  - **모델 구현**　[토큰화](https://cs336.stanford.edu/lectures/?trace=lecture_01), [텐서와 연산량](https://cs336.stanford.edu/lectures/?trace=lecture_02), [Transformer](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_03.pdf), [MoE](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_04.pdf)<br>
    [과제 1](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf) 문자와 바이트, BPE 훈련, 인과적 멀티헤드 Attention [코드와 테스트](https://github.com/stanford-cs336/assignment1-basics/tree/a158843b20107949f1a8d7df1b05cd33b9166712)
  - **훈련 속도와 메모리**　[GPU와 TPU](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_05.pdf), [Triton](https://cs336.stanford.edu/lectures/?trace=lecture_06), [병렬 훈련](https://cs336.stanford.edu/lectures/?trace=lecture_07), [데이터와 텐서 분할](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_08.pdf)<br>
    [과제 2](https://github.com/stanford-cs336/assignment2-systems/blob/14e12255ce2f3ef010da1acd844be8aeceaf542d/cs336_assignment2_systems.pdf) FlashAttention 커널, 통신과 역전파의 중첩 [코드와 테스트](https://github.com/stanford-cs336/assignment2-systems/tree/14e12255ce2f3ef010da1acd844be8aeceaf542d)
  - **연산 예산**　[Scaling Laws](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_09.pdf), [추론](https://cs336.stanford.edu/lectures/?trace=lecture_10), [훈련 규모 추정](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_11.pdf), [모델 평가](https://cs336.stanford.edu/lectures/?trace=lecture_12)<br>
    [과제 3](https://github.com/stanford-cs336/assignment3-scaling/blob/236f42ede1beb586a22ef5574affb6dc7086ba37/cs336_assignment3_scaling.pdf) IsoFLOPs 곡선과 [합성 데이터](https://github.com/stanford-cs336/assignment3-scaling/blob/236f42ede1beb586a22ef5574affb6dc7086ba37/data/isoflops_curves.json), [코드](https://github.com/stanford-cs336/assignment3-scaling/tree/236f42ede1beb586a22ef5574affb6dc7086ba37), [수강생용 API 없이 실습하기](https://github.com/stanford-cs336/assignment3-scaling/blob/236f42ede1beb586a22ef5574affb6dc7086ba37/README.md#for-non-students)
  - **사전훈련 데이터**　[데이터 출처](https://cs336.stanford.edu/lectures/?trace=lecture_13), [정제와 혼합](https://cs336.stanford.edu/lectures/?trace=lecture_14)<br>
    [과제 4](https://github.com/stanford-cs336/assignment4-data/blob/0555bea66369872d912652debf10b115ca0688c8/cs336_assignment4_data.pdf) 중복 행과 유사 문서 제거, 검증 손실 비교 [코드와 테스트](https://github.com/stanford-cs336/assignment4-data/tree/0555bea66369872d912652debf10b115ca0688c8)
  - **사후훈련**　[SFT와 RLHF](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_15.pdf), [검증 가능한 보상](https://github.com/stanford-cs336/lectures/blob/8b59b50730766695c2ffedd1a79c50cd09b9eb91/lecture_16.pdf), [멀티모달 정렬](https://cs336.stanford.edu/lectures/?trace=lecture_17)<br>
    [과제 5](https://github.com/stanford-cs336/assignment5-alignment/blob/9aacb4882de65e4788fe0842709bc19386f89ada/cs336_spring2026_assignment5_alignment.pdf) GRPO 훈련과 RFT 비교 [코드와 테스트](https://github.com/stanford-cs336/assignment5-alignment/tree/9aacb4882de65e4788fe0842709bc19386f89ada)
  - **선택 보충편** [지시문 미세조정과 DPO](https://github.com/stanford-cs336/assignment5-alignment/blob/9aacb4882de65e4788fe0842709bc19386f89ada/cs336_spring2026_assignment5_supplement_safety_rlhf.pdf)에서 지시문과 응답을 훈련 데이터로 구성합니다.

  </details>
- <a id="course-cs525"></a>**[CS525 Training Data for AI](https://ludwigschmidt.github.io/cs525-winter2026-website/)** 2026년 겨울<br>
  **프로젝트** [사전훈련 자료 선별](https://ludwigschmidt.github.io/cs525-winter2026-website/#lec06)과 [지시문, 선호 쌍, 합성 데이터](https://ludwigschmidt.github.io/cs525-winter2026-website/#lec08)를 배웁니다. [개인 또는 팀 프로젝트](https://ludwigschmidt.github.io/cs525-winter2026-website/#project)에서 문제에 맞는 데이터셋을 만들고 품질 평가 방법을 정합니다.<br>
  관련 절 [03 훈련 데이터](#3-training-data), [07 선호 학습](#7-preference-alignment)
- <a id="course-cs312"></a>**[CS312 Deep Learning Alchemy](https://deep-learning-alchemy.github.io/)** 2026년 가을<br>
  **비교 실험** [훈련량에 맞는 학습률](https://deep-learning-alchemy.github.io/assets/assignments/a2_hyperparameter_scaling.pdf), [Transformer와 RNN의 손실](https://deep-learning-alchemy.github.io/assets/assignments/a4_architecture1.pdf), [보상과 실제 전진 거리](https://deep-learning-alchemy.github.io/assets/assignments/a7_exotic_rl.pdf)를 비교합니다. 과제 자체는 채점하지 않습니다. (언어 모델 실험은 GPU 권장)<br>
  관련 절 [02 모델 구조](#2-transformers--decoding), [65 최적화](#65-derivatives--optimization)
- <a id="course-cs25"></a>**[CS25 Transformers United V6](https://web.stanford.edu/class/cs25/)** 2026년 봄<br>
  **세미나** 대규모 모델 훈련과 에이전트 연구를 연구자들이 직접 소개합니다. [공개 강연 목록](https://web.stanford.edu/class/cs25/recordings/)에는 이전 학기 영상도 있습니다.<br>
  관련 절 [04 스케일링](#4-pretraining--scaling-laws), [23 도구 호출](#23-tool-use--execution)

#### 선호와 보상으로 모델 조정하기

- <a id="course-cs329h"></a>**[CS329H Machine Learning from Human Preferences](https://web.stanford.edu/class/cs329h/)** 2026년 가을<br>
  **연구 프로젝트** 선호를 어떻게 측정할지 정하고 [분석 계획과 연구 결과](https://web.stanford.edu/class/cs329h/#project)를 논문으로 정리합니다.<br>
  관련 절 [07 선호 학습](#7-preference-alignment), [39 통계적 비교](#39-statistical-comparison)
- <a id="course-cs234"></a>**[CS234 Reinforcement Learning](https://web.stanford.edu/class/cs234/)** 2026년 겨울<br>
  **구현** [가치 반복과 정책 반복](https://web.stanford.edu/class/cs234/assignments/a1/CS234_A1_Questions.pdf#page=7)으로 행동을 정합니다. 과제 3에서는 두 경로의 선호로 [보상 모델을 훈련](https://web.stanford.edu/class/cs234/assignments/a3/hw3_questions.pdf#page=3)하고 [DPO 손실을 구현](https://web.stanford.edu/class/cs234/assignments/a3/hw3_questions.pdf#page=5)합니다.<br>
  관련 절 [69 강화학습](#69-reinforcement-learning), [07 선호 학습](#7-preference-alignment)
- <a id="course-cs224r"></a>**[CS224R Deep Reinforcement Learning](https://cs224r.stanford.edu/)** 2026년 봄<br>
  **구현과 선택 프로젝트** [시범 동작 모방과 DAgger](https://cs224r.stanford.edu/material/hw1/CS224R_2026_Homework_1.pdf#page=6)를 구현합니다. [기본 프로젝트](https://cs224r.stanford.edu/material/CS224R_Default_Project_Guidelines.pdf#page=7)를 택하면 Countdown 산술 문제에서 SFT, IPO, RLOO를 비교합니다. (GPU 필요)<br>
  관련 절 [69 강화학습](#69-reinforcement-learning), [08 보상 설계](#8-reinforcement-learning-with-verifiable-rewards)
- <a id="course-cs329x"></a>**[CS329X Human-Centered LLMs](https://web.stanford.edu/class/cs329x/index.html)** 2026년 가을<br>
  **비교 실험** [과제 2](https://github.com/SALT-NLP/cs329x_hw2)에서 같은 사용자의 이메일을 프롬프트, 합성 데이터 SFT, RLAIF, DITTO로 개인화합니다. (Tinker API 필요, 수업용 크레딧은 수강생 대상)<br>
  관련 절 [05 프롬프트](#5-prompt--context-engineering), [06 미세조정](#6-fine-tuning--lora), [07 선호 학습](#7-preference-alignment)
- <a id="course-cs238"></a>**[CS238 Decision Making under Uncertainty](https://aa228.stanford.edu/)** 2026년 가을<br>
  **구현** [오프라인 강화학습 과제](https://aa228.stanford.edu/project-2/)에서 새 행동을 시험할 수 없을 때 상태, 행동, 보상 기록만으로 정책을 구합니다.<br>
  관련 절 [69 강화학습](#69-reinforcement-learning)

<a id="시스템과-소프트웨어"></a>

#### 추론 시스템과 하드웨어

- <a id="course-mse319"></a>**[MS&E 319 Efficient Generative Language Models](https://web.stanford.edu/class/msande319/)** 2026년 가을<br>
  **계산** [훈련과 추론의 총연산량](https://web.stanford.edu/class/msande319/assignments/assignment-1.pdf#page=2)을 최소화하는 훈련 규모와 메모리 한도에 맞는 [양자화 비트 배분](https://web.stanford.edu/class/msande319/assignments/assignment-2.pdf#page=4)을 구합니다.<br>
  관련 절 [11 양자화](#11-quantization--compression), [14 비용](#14-reliability--cost)
- <a id="course-cs349d"></a>**[CS349D AI Inference Infrastructure](https://web.stanford.edu/class/cs349d/)** 2026년 봄<br>
  **프로젝트 계획** [소형 추론 엔진 설계안](https://web.stanford.edu/class/cs349d/#coursework)에 텐서 병렬화, 연속 배치와 PagedAttention이 나옵니다. 공개된 세부 단계는 잠정안입니다.<br>
  관련 절 [12 추론 서버](#12-inference--serving), [13 캐시와 배치](#13-inference-optimization)
- <a id="course-cs349e"></a>**[CS349E Efficient ML Inference at Scale](https://cs349e.github.io/)** 2026년 가을<br>
  **강의와 과제 목록** [네 과제의 주제](https://cs349e.github.io/course_info.html)는 추론, 입력 처리와 생성의 분리, 텐서 병렬화, 커널 작성입니다. 상세 구현 요구사항은 수강생용 Ed에서 배포합니다.<br>
  관련 절 [09 GPU](#9-gpu-performance), [12 추론 서버](#12-inference--serving)
- <a id="course-cs153"></a>**[CS153 Frontier Systems](https://cs153.stanford.edu/)** 2026년 봄<br>
  **읽기** [인프라 읽기 자료](https://docs.google.com/document/d/1FzHEHXFNx_aG7ooLFLJcAatoxLsvrKYoBP3H1C-Q6-w/edit)로 훈련 클러스터와 추론 서비스에 필요한 칩, 전력, 클라우드 비용을 비교합니다.<br>
  관련 절 [14 운영 비용](#14-reliability--cost), [48 도입 비용](#48-economics--rollout)

#### 검색과 데이터 시스템

- <a id="course-cs124"></a>**[CS124 From Languages to Information](https://web.stanford.edu/class/cs124/)** 2026년 겨울<br>
  **실습과 구현** [문장 분류](https://github.com/cs124/pa2-logistic-regression)와 [TF-IDF, 벡터 검색 비교](https://github.com/cs124/labs/blob/main/Lab3_InformationRetrieval.md)를 연습합니다. [과제 3](https://github.com/cs124/pa3-information-retrieval)에서 역색인과 순위 함수를 구현하고 [과제 7](https://github.com/cs124/pa7-agent)에서 영화 추천과 검색 도구를 연결합니다. (과제 7은 외부 API 키 필요)<br>
  관련 절 [18 키워드 검색](#18-information-retrieval), [23 도구 호출](#23-tool-use--execution)
- <a id="course-cs145"></a>**[CS145 Modern Data Systems](https://cs145.stanford.edu/)** 2026년 가을<br>
  **선택 프로젝트** [강의와 과제](https://cs145.web.app/schedule-fa26.html)에서 [표 연결](https://cs145.web.app/Module1-SQL/joins.html), [SQL 분석](https://cs145.web.app/projects/project1.html), [벡터 색인](https://cs145.web.app/Module2-Systems/case-study-vectordb.html), [데이터 품질](https://cs145.web.app/Module6-Data-Systems/data-quality.html)을 다룹니다. 프로젝트 2는 NanoMem과 NanoQuery 중 하나를 고릅니다.<br>
  관련 절 [17 벡터 검색](#17-embeddings--vector-indexes), [18 키워드 검색](#18-information-retrieval), [20 순위 결합](#20-advanced-rag), [22 표와 문서](#22-structured-data--knowledge-graphs)
  - [NanoMem](https://cs145.web.app/projects/project2-memory.html#setup)　[BM25](https://cs145.web.app/projects/project2-memory.html#phase-1), [LSH](https://cs145.web.app/projects/project2-memory.html#phase-2), [순위 결합](https://cs145.web.app/projects/project2-memory.html#phase-3)을 구현해 [정확도와 속도](https://cs145.web.app/projects/project2-memory.html#phase-4)를 비교합니다. 작은 데이터는 CPU에서 실행할 수 있습니다.
  - [NanoQuery](https://cs145.web.app/projects/project2-science.html)　[문서와 표의 행을 연결](https://cs145.web.app/projects/project2-science.html#document-mapping)하고 SQL 결과가 질문에 맞는지 검증합니다. (Spark, BigQuery, Google 계정 필요)
- <a id="course-cs246"></a>**[CS246 Mining Massive Data Sets](https://web.stanford.edu/class/cs246/)** 2026년 겨울<br>
  **구현과 실험** [과제 1](https://web.stanford.edu/class/cs246/homework/hw1-bundle.zip)에서 근사 검색과 전수 검색의 속도와 오차를 비교하고 [과제 3](https://web.stanford.edu/class/cs246/homework/hw3-bundle.zip)에서 PageRank와 HITS를 구현합니다. (ZIP, 일부 문제는 Spark 사용)<br>
  관련 절 [17 벡터 검색](#17-embeddings--vector-indexes), [53 그래프](#53-graph-neural-networks)

#### AI 앱, 에이전트와 평가

<a id="에이전트와-평가"></a>

- <a id="course-cs224g"></a>**[CS224G Building & Scaling LLM Applications](https://web.stanford.edu/class/cs224g/)** 2026년 겨울<br>
  **팀 프로젝트** [문맥 설계, 검색, 워크플로](https://web.stanford.edu/class/cs224g/schedule.html)는 강의 예제입니다. [프로젝트](https://web.stanford.edu/class/cs224g/projects.html)에서는 팀이 정한 앱을 시연하고 구현 코드를 제출합니다.<br>
  자료 [문맥 구성](https://web.stanford.edu/class/cs224g/lectures/CS%20224G%202026%20Lecture%205%20-%20Context%20Engineering.pdf#page=12), [검색 여부 판단](https://web.stanford.edu/class/cs224g/lectures/CS%20224G%202026%20Lecture%205%20-%20Context%20Engineering.pdf#page=18), [워크플로 패턴](https://web.stanford.edu/class/cs224g/lectures/CS%20224G%202026%20Lecture%207%20-%20Agent%20Orchestration%20&%20Workflow%20Design.pdf#page=20), [SQL 에이전트의 오류 복구 실습](https://github.com/LeonieFreisinger/pydanticai-base-agent#modelretry-in-action) (Python 3.12, 유료 API)<br>
  관련 절 [05 문맥 설계](#5-prompt--context-engineering), [19 RAG](#19-retrieval-augmented-generation), [46 제품 검증](#46-product-validation)
- <a id="course-cs329z"></a>**[CS329Z Engineering AI Agents](https://cs329z.stanford.edu/)** 2026년 가을<br>
  **구현과 평가** [HW1](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf)에서 이메일 처리 절차를 코드로 작성한 뒤 다음 행동을 모델이 고르는 에이전트를 만듭니다. [HW2](https://github.com/cs329z/assignment2-evals/blob/3a649d8da0dc6cb0422e6ce7ce7068c3b98be1db/cs329z_assignment2_evaluation.pdf)에서는 과업과 채점기를 설계합니다. [학기 프로젝트](https://cs329z.stanford.edu/project.html)는 두 과제와 병행합니다. (기본 테스트는 모델 없이 가능, 실제 호출은 API 키, HW2는 Docker 필요)<br>
  관련 절 [18 검색](#18-information-retrieval), [23 도구 호출](#23-tool-use--execution), [24 실행 루프](#24-agent-architecture), [26 메모리](#26-agent-memory), [38 채점](#38-model--agent-evaluation)

  <details>
  <summary>CS329Z 주제별 슬라이드, 과제 코드와 프로젝트 요구사항</summary>

  [공식 수강 안내](https://cs329z.stanford.edu/logistics.html#logistics)에서는 CS224N에 준하는 자연어 처리 지식을 요구합니다. [강의 일정](https://cs329z.stanford.edu/#schedule)

  - **개요** [The LLM Stack](https://web.stanford.edu/class/cs329z/slides/lecture02.pdf#page=2), [실행 흐름과 제어권](https://web.stanford.edu/class/cs329z/slides/lecture05.pdf#page=14), [코딩 에이전트](https://web.stanford.edu/class/cs329z/slides/lecture18.pdf#page=7), [완료 보고 검증](https://web.stanford.edu/class/cs329z/slides/lecture17.pdf#page=28), [선제적 에이전트](https://web.stanford.edu/class/cs329z/slides/lecture19.pdf#page=6)와 [개입 시점](https://web.stanford.edu/class/cs329z/slides/lecture19.pdf#page=27)
  - **설계와 실행**　[에이전트와 워크플로](https://web.stanford.edu/class/cs329z/slides/lecture01.pdf), [문맥과 지시문](https://web.stanford.edu/class/cs329z/slides/lecture02.pdf#page=162), [함수 호출](https://web.stanford.edu/class/cs329z/slides/lecture04.pdf#page=50), [작업 분해](https://web.stanford.edu/class/cs329z/slides/lecture06.pdf#page=15), [DSPy와 LangGraph](https://web.stanford.edu/class/cs329z/slides/lecture05.pdf)
  - **에이전트 실행 환경**　[도구와 문맥 관리](https://web.stanford.edu/class/cs329z/slides/lecture05.pdf#page=81), [코딩 도구의 효과 비교](https://web.stanford.edu/class/cs329z/slides/lecture18.pdf#page=62), [실행 궤적](https://web.stanford.edu/class/cs329z/slides/lecture11.pdf#page=14), [과적합과 전이](https://web.stanford.edu/class/cs329z/slides/lecture11.pdf#page=69)
  - **검색과 생성**　[문서 분할](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=24), [BM25](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=41), [검색 지표](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=45), [순위 결합](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=49), [재순위화](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=50), [RAG 실패](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf#page=63)
  - **기억과 협업**　[메모리 계층](https://web.stanford.edu/class/cs329z/slides/lecture07.pdf#page=42), [기억 갱신](https://web.stanford.edu/class/cs329z/slides/lecture07.pdf#page=57), [제어권 전달](https://web.stanford.edu/class/cs329z/slides/lecture08.pdf#page=36), [작업 대장](https://web.stanford.edu/class/cs329z/slides/lecture08.pdf#page=53), [실패 사례](https://web.stanford.edu/class/cs329z/slides/lecture08.pdf#page=69)
  - **최적화**　[MIPROv2](https://web.stanford.edu/class/cs329z/slides/lecture09.pdf#page=43), [GEPA](https://web.stanford.edu/class/cs329z/slides/lecture09.pdf#page=65), [훈련 데이터](https://web.stanford.edu/class/cs329z/slides/lecture11.pdf#page=12), [온폴리시 증류](https://web.stanford.edu/class/cs329z/slides/lecture09.pdf#page=96)
  - **평가**　[Terminal-Bench](https://web.stanford.edu/class/cs329z/slides/lecture10.pdf), [평가 데이터 선별](https://web.stanford.edu/class/cs329z/slides/lecture12.pdf), [종료 조건과 채점 기준](https://web.stanford.edu/class/cs329z/slides/lecture13.pdf), [LLM 채점](https://web.stanford.edu/class/cs329z/slides/lecture15.pdf#page=20), [반복 실행](https://web.stanford.edu/class/cs329z/slides/lecture15.pdf#page=85), [개인정보 접근](https://web.stanford.edu/class/cs329z/slides/lecture17.pdf#page=24)
  - **초청 강연과 읽을거리**　[Andrew Ng 대담](https://youtu.be/aDHf1r6ZZRA), [SWE-bench 강연](https://youtu.be/heiGKFgvJvk), [SWE-agent의 인터페이스](https://arxiv.org/html/2405.15793v3#S3), [개인 에이전트의 사용자 모델](https://arxiv.org/abs/2505.10831)

  - **HW1 검색과 도구 호출** [Python 3.11 이상과 uv로 시작](https://github.com/cs329z/assignment1-harness/tree/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3)해 BM25와 이메일 검색을 구현합니다. 모델이 직접 도구를 고르는 단계에서 승인 거절, 실행 제한, 문맥 압축과 세션 간 기억을 테스트합니다. [과제 코드](https://github.com/cs329z/assignment1-harness)
  - **HW2 평가 과제 설계** [Harbor 예제](https://github.com/cs329z/assignment2-evals/tree/3a649d8da0dc6cb0422e6ce7ce7068c3b98be1db)로 저장소 수정과 터미널 작업을 평가하고 직접 만든 과업에 채점기를 붙입니다. 동료 평가는 수강생 대상입니다. [과제 코드](https://github.com/cs329z/assignment2-evals)
  - **학기 프로젝트**　두 과제와 병행합니다. 제안서에는 평가할 과업과 비교 기준을 적습니다. 중간 시연을 거쳐 최종 보고서에 비교 실험과 실패 사례를 담고, 평가를 재현할 수 있도록 코드와 실행 방법을 함께 제출합니다.

  </details>
- <a id="course-cs224v"></a>**[CS224V Agentic AI](https://web.stanford.edu/class/cs224v/)** 2026년 가을<br>
  **오류 분석과 구현** [강의](https://web.stanford.edu/class/cs224v/schedule.html)와 [문헌 조사 과제](https://web.stanford.edu/class/cs224v/cs224v_2026_hw1.pdf)에서 [검색 누락과 추론 오류](https://web.stanford.edu/class/cs224v/cs224v_2026_hw1.pdf#page=2)를 구별합니다. [과제 2](https://web.stanford.edu/class/cs224v/cs224v_2026_hw2.pdf) 전반부는 ReAct를 구현하고 후반부는 저장된 응답이 제약을 지켰는지 확인합니다. (전반부는 API 키 필요)<br>
  자료 [WikiChat](https://web.stanford.edu/class/cs224v/lectures_2026/l-freetext.pdf#page=31), [표와 그래프](https://web.stanford.edu/class/cs224v/lectures_2026/l-agentic.pdf#page=4), [지식 그래프](https://web.stanford.edu/class/cs224v/lectures_2026/l-agentic.pdf#page=13), [표와 텍스트 질의](https://web.stanford.edu/class/cs224v/lectures_2026/l-new-suql.pdf#page=16)<br>
  관련 절 [19 RAG](#19-retrieval-augmented-generation), [24 실행 루프](#24-agent-architecture), [40 오류 분석](#40-error-analysis--monitoring)
- <a id="course-cs329t"></a>**[CS329T Trustworthy Machine Learning](https://web.stanford.edu/class/cs329t/)** 2025년 가을<br>
  **구현과 평가** LangGraph와 TruLens로 에이전트를 연결하고 [목표, 계획, 행동의 일치도](https://web.stanford.edu/class/cs329t/homeworks/CS329T_HW1_Fall2025.pdf)를 측정합니다. (Tavily와 OpenAI API 필요)<br>
  관련 절 [27 멀티 에이전트](#27-multi-agent-systems), [38 채점](#38-model--agent-evaluation)
- <a id="course-cs329a"></a>**[CS329A Self-Improving AI Agents](https://cs329a.stanford.edu/)** 2025년 가을<br>
  **연구 프로젝트** 도구의 피드백과 과거의 실패가 다음 계획을 어떻게 바꾸는지 논문을 읽고 팀 프로젝트에서 연구합니다.<br>
  자료 [계획 탐색과 피드백](https://cs329a.stanford.edu/#schedule)<br>
  관련 절 [26 메모리](#26-agent-memory), [41 개선](#41-agent-optimization)

#### AI를 활용한 소프트웨어 개발

- <a id="course-cs193v"></a>**[CS193V Effective Vibecoding](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/)** 2026년 가을<br>
  **웹 앱 구현** [CS106A 수준의 프로그래밍](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/syllabus#prerequisites)에서 출발해 [사용자 조사](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/), [웹 앱 배포](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a8/), [데이터베이스 연결](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a9/)을 연습합니다. (시작 저장소는 수강생용, Vercel과 Neon 계정 필요)<br>
  자료 [인터뷰](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/#step-four-conduct-interviews), [문제 정의](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/#step-five-define-a-concrete-problem), [화면 흐름](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a5/#step-three-create-a-wireflow), [사용자 테스트](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a5/#step-six-conduct-a-user-test), [앱 구현](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a6/#step-two-decide-what-you-want), [데이터베이스 연결 절차](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a9/#step-four-sign-up-for-neon)<br>
  관련 절 [44 사용자 조사](#44-product-discovery), [31 테스트와 배포](#31-testing--delivery)
- <a id="course-cs146s"></a>**[CS146S The Modern Software Developer](https://themodernsoftware.dev/)** 2026년 가을<br>
  **개발 실습** [공개 과제 1~6](https://github.com/mihail911/modern-software-dev-assignments#repo-setup)에서 코딩 에이전트의 작업 기록을 분석하고 MCP 서버와 스킬을 만듭니다. 저장소를 정비한 뒤 같은 장애를 더 적은 토큰으로 해결합니다. (과제에 따라 Claude Code, OAuth 설정, Droid CLI 필요)<br>
  관련 절 [32 작업 명세](#32-agent-context--specifications), [33 도구](#33-agent-skills--tooling), [34 저장소](#34-agent-ready-repositories), [35 코드 리뷰](#35-coding-agent-harnesses), [36 자동화와 비용](#36-background-agents--software-factories)

  <details>
  <summary>CS146S 강의 슬라이드와 공개 과제 1~6</summary>

  - **과제 1** [Claude Code의 작업 기록 분석](https://github.com/mihail911/modern-software-dev-assignments/blob/f4f9d18834e1cd2f6d011c8931cf2ad50bcb0079/week1/assignment.md) (Claude Code 이용 권한 필요)
  - **에이전트 구성**　[실행 루프](https://docs.google.com/presentation/d/1uztIhjHAG6O_9QOD1N_3wdhwhABml1fANXEN2dGwdbg/edit?slide=id.g3fbab219d52_1_197), [명세와 구현 계획](https://docs.google.com/presentation/d/17brqoQQZHF3K82WgYaV6urAV3Q7iIwyGUBYRvSuY8QY/edit?slide=id.h8766fb37d0b6212_0_52), [MCP](https://docs.google.com/presentation/d/1q2cB1a7P4XsR0UJqE0RmtZFeggNOLdPaSnOpbBVewHA/edit?slide=id.g37c3ca004c0_0_59), [스킬](https://docs.google.com/presentation/d/15bPu5c-i8D8McTh6l7SpUPk2n9M_Y-CdDQLfyzL8RD8/edit?slide=id.h48aec0a86415878f_1_1), [SKILL.md 명세](https://agentskills.io/specification#skill-md-format)
  - **개발 환경**　[저장소 지침](https://docs.google.com/presentation/d/152VaUifBKH4T6hxd6fCKKM9kJTSAuBmkF8zSYwuTYAo/edit?slide=id.h6715fc2d5e862835_0_82), [훅](https://docs.google.com/presentation/d/152VaUifBKH4T6hxd6fCKKM9kJTSAuBmkF8zSYwuTYAo/edit?slide=id.h6715fc2d5e862835_0_9), [준비 상태 점검표](https://docs.google.com/presentation/d/1yCxocmUrGIN7IrC42WB6NW08PtYYFLe1ombDj3Ay6_8/edit?slide=id.g3bacb5504e2_0_150), [코드 리뷰](https://docs.google.com/presentation/d/1u8WYtFj0O9yc4H4JX9D4URYKhDzvrAGKLzn38DXSrak/edit?slide=id.h2f81cb6bb4e53723_1_34)
  - **자동화**　[백그라운드 실행](https://docs.google.com/presentation/d/1R8Pr3RNAFQiw8mHKbXopOhxi_h9zuEeUKrJkxCZ5Fio/edit?slide=id.h5bfafc6bcb277c25_0_12), [Software Factory의 조건](https://docs.google.com/presentation/d/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/edit?slide=id.ns_rdy), [사람의 역할](https://docs.google.com/presentation/d/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/edit?slide=id.h2688b3df2ca2847d_0_200), [개발 비용과 처리 시간](https://docs.google.com/presentation/d/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/edit?slide=id.ns_metr), [개발 비용 강의 PDF 내려받기](https://docs.google.com/presentation/d/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/export/pdf#page=14)
  - **과제 2~6**　[MCP 서버](https://github.com/mihail911/modern-software-dev-assignments/blob/f4f9d18834e1cd2f6d011c8931cf2ad50bcb0079/week2/assignment.md), [스킬 작성](https://github.com/mihail911/modern-software-dev-assignments/blob/f4f9d18834e1cd2f6d011c8931cf2ad50bcb0079/week3/assignment.md), [저장소 지침 작성](https://github.com/mihail911/modern-software-dev-assignments/blob/df18839a8174ca57edad89c03948bd295459c9c0/week4/assignment.md), [세 저장소 비교](https://github.com/mihail911/modern-software-dev-assignments/blob/df18839a8174ca57edad89c03948bd295459c9c0/week5/assignment.md), [장애 해결 비용 최적화](https://github.com/mihail911/modern-software-dev-assignments/blob/f4f9d18834e1cd2f6d011c8931cf2ad50bcb0079/week6/assignment.md)

  </details>
- <a id="course-cs329m"></a>**[CS329M Machine Programming](https://sites.google.com/view/gottschlich/mp-stanford-cs-329m)** 2026년 가을<br>
  **연구 제안** 연구 논문과 학생 프로젝트에서 코드 생성과 개발 자동화의 한계를 찾고, 검증할 질문과 평가 방법을 제안합니다.<br>
  관련 절 [28 코딩 에이전트](#28-coding--computer-use), [36 개발 자동화](#36-background-agents--software-factories)

#### 평가 설계와 신뢰성

- <a id="course-cs321m"></a>**[CS321M AI Measurement Science](https://aims.stanford.edu/cs321m)** 2026년 봄<br>
  **분석과 예측** 벤치마크에 관한 [주장 여섯 가지](https://aims.stanford.edu/cs321m#course-assignment-validity-analysis)를 검토합니다. [예측 과제](https://aims.stanford.edu/cs321m#course-assignment-predictive-evaluation-competition)에서는 모델이 아직 풀지 않은 문항을 맞힐지 추정합니다.<br>
  관련 절 [37 평가셋](#37-benchmark-design), [39 통계적 비교](#39-statistical-comparison)
- <a id="course-stats357"></a>**[STATS 357 Reliability and Validity in Artificial Intelligence](https://tijana-zrnic.github.io/stats357/spring2026/)** 2026년 봄<br>
  **강의와 읽기** 재표집, 평가셋 오염, 분포 변화가 모델 비교에 미치는 영향을 살펴봅니다. 읽기 목록은 공개되며 문제지와 슬라이드는 수강생용입니다.<br>
  자료 [교차 검증과 평가셋 오염](https://tijana-zrnic.github.io/stats357/spring2026/#syllabus)<br>
  관련 절 [39 통계적 비교](#39-statistical-comparison), [43 분포 변화](#43-fairness--robustness)
- <a id="course-cs120"></a>**[CS120 Introduction to AI Safety](https://stanford-cs120.github.io/fall2026/)** 2026년 가을<br>
  **프로젝트 제안** [제안서](https://stanford-cs120.github.io/fall2026/assignments/CS120_Project_Proposal_Rubric_Fall_2026.pdf)에 검증할 안전성 주장과 필요한 증거, 결과를 해석할 때의 한계를 밝힙니다.<br>
  관련 절 [42 안전성](#42-safety--privacy), [43 강건성](#43-fairness--robustness)
- <a id="course-cs221m"></a>**[CS221M Mechanistic Interpretability](https://cs221m.github.io/)** 2026년 봄<br>
  **노트북 실험** [모델 내부에서 정보를 읽는 실험](https://cs221m.github.io/notebooks/probes)과 [입력 조건을 바꾸는 실험](https://cs221m.github.io/notebooks/counterfactual-design#counterfactual-dataset-design)으로 어떤 정보가 실제 판단에 쓰이는지 살펴봅니다.<br>
  관련 절 [40 오류 분석](#40-error-analysis--monitoring), [66 내부 표현](#66-neural-networks--backpropagation)

#### 제품 설계와 효과 검증

- <a id="course-cs147"></a>**[CS147 Introduction to Human-Computer Interaction](https://hci.stanford.edu/courses/cs147/2026/au/index.html)** 2026년 가을<br>
  **조사와 설계** [사용자 관찰](https://hci.stanford.edu/courses/cs147/2026/au/assignments/assignment1_26.pdf)에서 발견한 요구를 [종이 시제품](https://hci.stanford.edu/courses/cs147/2026/au/assignments/assignment5_26.pdf)에 반영하고 [사용성](https://hci.stanford.edu/courses/cs147/2026/au/assignments/assignment7_26.pdf)을 평가합니다. [강의 일정](https://hci.stanford.edu/courses/cs147/2026/au/calendar.html)<br>
  관련 절 [44 사용자 조사](#44-product-discovery), [45 인터페이스](#45-interaction-design)
- <a id="course-mse203"></a>**[MS&E 203 Building and Evaluating AI Products and Agents](https://www.msande203.com/)** 2026년 가을<br>
  **제품 프로젝트** [사용자 요구, 제품 동작, 출시 판단](https://www.msande203.com/project/#gates)의 세 단계에서 시제품, 평가 결과와 실패 사례를 근거로 다음 결정을 내립니다.<br>
  자료 [사용자 관찰](https://www.msande203.com/syllabus/#week-6), [팀 운영과 결정권](https://www.msande203.com/project/#charter), [업무 비교표](https://www.msande203.com/assets/lecture-03/eval-workflow-card.pdf#page=1)<br>
  관련 절 [46 제품 검증](#46-product-validation), [48 출시 판단](#48-economics--rollout)
- <a id="course-cs328"></a>**[CS328 Foundations of Causal Machine Learning](https://stanford-msande328.github.io/winter26/)** 2026년 겨울<br>
  **연구 보고** [처치 효과와 교란 요인](https://stanford-msande328.github.io/winter26/calendar/)에 관한 논문을 읽고 관찰 자료로 인과 효과를 추정하는 방법을 연구합니다.<br>
  관련 절 [39 통계적 비교](#39-statistical-comparison), [46 효과 검증](#46-product-validation)

#### 생성 모델과 응용 분야

- <a id="course-cme296"></a>**[CME296 Diffusion and Large Vision Models](https://cme296.stanford.edu/)** 2026년 봄<br>
  **강의** [확산 모델과 영상 생성](https://cme296.stanford.edu/syllabus)의 원리를 배웁니다. 별도 과제는 없습니다. DDPM 구현은 [CS231n](#course-cs231n) 과제에서 다룹니다.<br>
  자료 [잡음 추가와 제거](https://cme296.stanford.edu/slides/spring26-cme296-lecture1.pdf#page=37), [손실 함수 유도](https://cme296.stanford.edu/slides/spring26-cme296-lecture1.pdf#page=75), [훈련](https://cme296.stanford.edu/slides/spring26-cme296-lecture1.pdf#page=86), [생성](https://cme296.stanford.edu/slides/spring26-cme296-lecture1.pdf#page=92), [분포의 이동](https://cme296.stanford.edu/slides/spring26-cme296-lecture3.pdf#page=10), [ViT](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf#page=82), [이미지와 텍스트](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf#page=104), [영상 생성](https://cme296.stanford.edu/slides/spring26-cme296-lecture8.pdf#page=53), [FID](https://cme296.stanford.edu/slides/spring26-cme296-lecture7.pdf#page=52)<br>
  관련 절 [50 확산 모델](#50-diffusion--flow-matching), [51 비전](#51-vision--multimodal-learning)
- <a id="course-cs231n"></a>**[CS231n Deep Learning for Computer Vision](https://cs231n.stanford.edu/)** 2026년 봄<br>
  **구현** [이미지 분류기](https://cs231n.github.io/assignments2026/assignment2/#q4-pytorch-on-cifar-10)와 [이미지 설명 생성 모델](https://cs231n.github.io/assignments2026/assignment3/#q1-image-captioning-with-transformers)을 만들고 [DDPM](https://cs231n.github.io/assignments2026/assignment3/#q3-denoising-diffusion-probabilistic-models), [CLIP과 DINO](https://cs231n.github.io/assignments2026/assignment3/#q4-clip-and-dino)를 구현합니다. (Colab, GPU 권장)<br>
  관련 절 [50 확산 모델](#50-diffusion--flow-matching), [51 비전](#51-vision--multimodal-learning)
- <a id="course-cs224w"></a>**[CS224W Machine Learning with Graphs](https://web.stanford.edu/class/cs224w/)** 2026년 가을<br>
  **설계 문제** [그래프 Transformer](https://web.stanford.edu/class/cs224w/homework/CS224W_Aut2627_HW3.pdf)에서 어떤 단위를 토큰으로 볼지, 위치와 연결 관계를 어떻게 표현할지 설계합니다.<br>
  관련 절 [53 그래프 신경망](#53-graph-neural-networks)
- <a id="course-cs223a"></a>**[CS223A Introduction to Robotics](https://cs.stanford.edu/group/manips/teaching/cs223a/)** 2026년 겨울<br>
  **강의** 로봇의 운동, 궤적과 제어를 배웁니다. 과제는 수강생용입니다. 로봇을 움직이는 공개 실습은 [CS123](#course-cs123)에서 볼 수 있습니다.<br>
  관련 절 [로보틱스](#로보틱스)
- <a id="course-cs123"></a>**[CS123 A Hands-On Introduction to Building AI-Enabled Robots](https://cs123-stanford.readthedocs.io/en/latest/index.html)** 2026년 가을<br>
  **로봇 실험** [시뮬레이터에서 보행 정책을 훈련](https://cs123-stanford.readthedocs.io/en/latest/schedule/labs/fall-26/lab-4.html#step-3-from-scratch-part-i-velocity-tracking)하고 [음성 명령으로 보행 도구를 선택](https://cs123-stanford.readthedocs.io/en/latest/schedule/labs/fall-26/lab-6.html#how-gemini-pupper-works)합니다. (Colab GPU, W&B 계정, 실물 검증에 Pupper와 Gemini API 키 필요)<br>
  관련 절 [23 도구 호출](#23-tool-use--execution), [69 강화학습](#69-reinforcement-learning), [로보틱스](#로보틱스)
- <a id="course-cs224s"></a>**[CS224S Spoken Language Processing](https://web.stanford.edu/class/cs224s/)** 2025년 봄<br>
  **구현** CTC 손실과 [문자 단위 음성 인식기](https://web.stanford.edu/class/cs224s/semesters/2025-spring/assignments/a3)를 구현합니다. [단어 오류율 슬라이드](https://web.stanford.edu/class/cs224s/semesters/2024-spring/lecture-slides/224s.24.lec7.pdf#page=19)는 [2024년 봄 강의](https://web.stanford.edu/class/cs224s/semesters/2024-spring/) 자료입니다.<br>
  관련 절 [52 음성 인식](#52-speech-recognition)
- <a id="course-cs231a"></a>**[CS231A Computer Vision](https://web.stanford.edu/class/cs231a/)** 2025년 봄<br>
  **계산과 구현** [강의와 과제](https://web.stanford.edu/class/cs231a/syllabus.html)에서 [카메라 보정](https://web.stanford.edu/class/cs231a/hw_2025_spring/ps1.pdf#page=2)과 [삼각측량](https://web.stanford.edu/class/cs231a/hw_2025_spring/ps2.pdf#page=6)을 통해 사진 좌표에서 3차원 위치를 구합니다. (Python)<br>
  자료 [핀홀 카메라 모델](https://web.stanford.edu/class/cs231a/lectures_2025/lecture2_camera_models.pdf#page=11)<br>
  관련 절 [51 비전](#51-vision--multimodal-learning), [공간 데이터](#공간-데이터)
- <a id="course-cs236"></a>**[CS236 Deep Generative Models](https://deepgenerativemodels.github.io/)** 2023년 가을<br>
  **연구 프로젝트** [생성 모델의 원리](https://deepgenerativemodels.github.io/syllabus.html)를 배우고 [프로젝트](https://deepgenerativemodels.github.io/project.html)에서 새 데이터에 적용하거나 훈련과 추론 방법을 개선합니다.<br>
  자료 [VAE](https://deepgenerativemodels.github.io/notes/vae/), [GAN](https://deepgenerativemodels.github.io/notes/gan/), [Normalizing Flow](https://deepgenerativemodels.github.io/notes/flow/)<br>
  관련 절 [49 생성 모델](#49-generative-models)
- <a id="course-cs277"></a>**[CS277 Foundation Models for Healthcare](https://web.stanford.edu/class/cs277/winter2026/)** 2026년 겨울<br>
  **팀 프로젝트** [의료 문서 요약 평가](https://web.stanford.edu/class/cs277/winter2026/assets/lectures/L5.pdf#page=16)와 [진료 기록의 시간 정보](https://web.stanford.edu/class/cs277/winter2026/assets/lectures/L16.pdf#page=15)를 배웁니다. [프로젝트](https://web.stanford.edu/class/cs277/winter2026/project/#project-report-due-mar-18-2026-1159-pm)에서 기준 모델을 정해 정량 지표와 개별 사례로 결과를 설명합니다.<br>
  관련 절 [38 채점](#38-model--agent-evaluation), [의료](#의료)
- <a id="course-biods220"></a>**[BIODS 220 Artificial Intelligence in Healthcare](https://web.stanford.edu/class/archive/biods/biods220/biods220.1222/)** 2021년 가을<br>
  **과제 안내** [전자의무기록 과제](https://web.stanford.edu/class/archive/biods/biods220/biods220.1222/assignment2.html)에서 정형 측정값과 문서 임베딩을 예측에 사용합니다. (실행에는 MIMIC-III 접근 권한과 GCP 환경 필요)<br>
  관련 절 [60 표 데이터](#60-tabular-data--data-quality), [의료](#의료)

**학생 프로젝트 사례**　CS224N [재무 질의응답](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1246/final-reports/256942674.pdf#page=2) ([2024년 봄](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1246/)), CS230 [제조 결함 탐지](https://cs230.stanford.edu/projects_fall_2019/reports/26251851.pdf#page=1) (2019년 가을)

#### 공통 기초와 문제 해결

- <a id="course-cs193t"></a>**[CS193T Thinking with AI](https://web.stanford.edu/class/archive/cs/cs193t/cs193t.1272/)** 2026년 가을<br>
  **실습** [입력 자료를 선별](https://web.stanford.edu/class/archive/cs/cs193t/cs193t.1272/assignments/3-managing-sources/#part-2-ai-tool-work)하고 [코딩 에이전트의 결과](https://web.stanford.edu/class/archive/cs/cs193t/cs193t.1272/assignments/6-coding-agents/#part-2-individual-ai-tool-work)를 검토한 뒤 [LLM 채점기](https://web.stanford.edu/class/archive/cs/cs193t/cs193t.1272/assignments/7-evals/#group-activity-1--eval-arena)와 사람의 판정을 비교합니다. (Eval Arena는 수업 참여 코드 필요)<br>
  관련 절 [56 근거 확인](#56-evidence--verification), [57 사람의 결정권](#57-human-oversight)
- <a id="course-cs106a"></a>**[CS106A Programming Methodology](https://web.stanford.edu/class/archive/cs/cs106a/cs106a.1272/)** 2026년 가을<br>
  **구현** [이름 순위 파일](https://web.stanford.edu/class/archive/cs/cs106a/cs106a.1272/handouts_w2021/homework-6a-babynames.html)을 읽어 이름과 연도별 순위를 중첩 딕셔너리에 저장합니다.<br>
  관련 절 [58 Python](#58-python--data-structures)
- <a id="course-cs109"></a>**[CS109 Introduction to Probability for Computer Scientists](https://web.stanford.edu/class/archive/cs/cs109/cs109.1272/)** 2026년 가을<br>
  **강의와 교재** [조건부확률, 추정, 표본 분포](https://web.stanford.edu/class/archive/cs/cs109/cs109.1272/schedule.html)를 배우고 [공개 교재](https://chrispiech.github.io/probabilityForComputerScientists/en/index.html)의 계산 예제로 연습합니다. 강의 과제에는 Stanford 로그인이 필요합니다.<br>
  관련 절 [62 확률](#62-probability--uncertainty), [39 통계적 비교](#39-statistical-comparison)
- <a id="course-cs129"></a>**[CS129 Applied Machine Learning](https://web.stanford.edu/class/cs129/)** 2026년 겨울<br>
  **문제 풀이** [문제 세트](https://web.stanford.edu/class/cs129/syllabus)에서 [선형 회귀](https://web.stanford.edu/class/cs129/pset_2026/HW1_2026.pdf), [로지스틱 회귀](https://web.stanford.edu/class/cs129/pset_2026/HW1_2026.pdf#page=7), [혼동 행렬](https://web.stanford.edu/class/cs129/pset_2026/HW1_2026.pdf#page=9), [편향과 분산](https://web.stanford.edu/class/cs129/pset_2026/HW2_2026.pdf#page=4), [역전파](https://web.stanford.edu/class/cs129/pset_2026/HW2_2026.pdf#page=6)와 [군집 평가](https://web.stanford.edu/class/cs129/pset_2026/PSET3_2026.pdf#page=5)를 연습합니다. (Coursera 강의는 등록 필요)<br>
  관련 절 [63 회귀와 분류](#63-statistical-learning), [64 검증](#64-model-validation), [66 역전파](#66-neural-networks--backpropagation)
- <a id="course-cs229"></a>**[CS229 Machine Learning](https://cs229.stanford.edu/)** 2026년 여름<br>
  **강의와 노트** 지도학습과 비지도학습의 수학을 다룹니다. [조건부확률](https://cs229.stanford.edu/section/cs229-prob.pdf#page=8)과 [선형 회귀](https://cs229.stanford.edu/summer2019/cs229-notes1.pdf#page=1) 노트는 공개되어 있습니다. 회귀 노트는 2019년 여름 자료이며 수강 자료 일부는 접근이 제한됩니다.<br>
  관련 절 [62 확률](#62-probability--uncertainty), [63 통계학습](#63-statistical-learning)
- <a id="course-cs230"></a>**[CS230 Deep Learning](https://cs230.stanford.edu/)** 2026년 가을<br>
  **프로젝트** [신경망 훈련과 오류 분석](https://cs230.stanford.edu/syllabus/)을 배우고 [프로젝트](https://cs230.stanford.edu/project/#project-deliverables)에서 기준 모델과의 비교 실험을 보고합니다.<br>
  관련 절 [64 검증](#64-model-validation), [67 훈련 루프](#67-pytorch-training-loops)
- <a id="course-cs221"></a>**[CS221 Artificial Intelligence: Principles and Techniques](https://stanford-cs221.github.io/autumn2026/)** 2026년 가을<br>
  **구현** [경유지 제약이 있는 최단 경로](https://stanford-cs221.github.io/autumn2026/assignments/hw3_route/index.html#3a)와 [A* 탐색](https://stanford-cs221.github.io/autumn2026/assignments/hw3_route/index.html#4a), [MountainCar의 Q-learning](https://stanford-cs221.github.io/autumn2026/assignments/hw4_mountaincar/index.html#4a)을 구현합니다.<br>
  관련 절 [68 경로 탐색](#68-state-space-search), [69 강화학습](#69-reinforcement-learning)

#### 알고리즘과 컴퓨터 시스템

- <a id="course-cs103"></a>**[CS103 Mathematical Foundations of Computing](https://web.stanford.edu/class/archive/cs/cs103/cs103.1272/)** 2026년 가을<br>
  **논리와 코드** [논리를 코드로 옮기는 문제](https://web.stanford.edu/class/archive/cs/cs103/cs103.1272/psets/ps2/part1-logical-expression#problem-three-executable-logic)에서 문장의 의미와 C++ 조건식을 대조합니다.<br>
  관련 절 [32 작업 명세](#32-agent-context--specifications)
- <a id="course-cs106b"></a>**[CS106B Programming Abstractions](https://web.stanford.edu/class/archive/cs/cs106b/cs106b.1272/)** 2026년 가을<br>
  **구현** [작은 검색 엔진](https://web.stanford.edu/class/archive/cs/cs106b/cs106b.1272/assignments/2-adt-searchengine#3-create-inverted-index-in-buildindex)에서 단어별 문서 집합을 저장하고 집합 연산으로 검색합니다. ([시작 코드와 환경](https://web.stanford.edu/class/archive/cs/cs106b/cs106b.1272/assignments/2-adt/#getting-started), C++과 Qt Creator)<br>
  관련 절 [58 자료구조](#58-python--data-structures), [18 역색인](#18-information-retrieval)
- <a id="course-cs161"></a>**[CS161 Design and Analysis of Algorithms](https://stanford-cs161.github.io/winter2026/)** 2026년 겨울<br>
  **분석과 계산** [실행 시간의 상한](https://stanford-cs161.github.io/winter2026/assets/files/HW1.pdf#page=2)을 분석하고 [너비 우선, 깊이 우선 탐색](https://stanford-cs161.github.io/winter2026/assets/files/HW5.pdf#page=2)을 추적합니다.<br>
  관련 절 [58 자료구조](#58-python--data-structures), [68 경로 탐색](#68-state-space-search)
- <a id="course-cs107"></a>**[CS107 Computer Organization & Systems](https://web.stanford.edu/class/archive/cs/cs107/cs107.1272/)** 2026년 가을<br>
  **구현** [힙 할당기](https://web.stanford.edu/class/archive/cs/cs107/cs107.1272/assign6/#implementing-your-own-allocators)를 만들어 빈 메모리 블록을 찾고 재사용합니다. (시작 코드는 수강생용)<br>
  관련 절 [09 메모리](#9-gpu-performance), [13 캐시](#13-inference-optimization)
- <a id="course-cs111"></a>**[CS111 Operating Systems Principles](https://web.stanford.edu/class/archive/cs/cs111/cs111.1272/)** 2026년 가을<br>
  **구현** [열차의 남은 좌석과 승차 대기자](https://web.stanford.edu/class/archive/cs/cs111/cs111.1272/assign4/#exercise-1-caltrain-automation)를 동기화할 때 잠금과 조건 변수를 적용합니다. (시작 코드는 수강생용)<br>
  관련 절 [30 동시성 제어](#30-software-design--access-control)
- <a id="course-cs149"></a>**[CS149 Parallel Computing](https://gfxcourses.stanford.edu/cs149/fall25/)** 2025년 가을<br>
  **구현과 측정** [CPU 병렬화](https://github.com/stanford-cs149/asst1), [CUDA 렌더링](https://github.com/stanford-cs149/asst3), [합성곱과 풀링 커널 융합](https://github.com/stanford-cs149/asst4-trainium2)을 실습합니다. (각각 ISPC, NVIDIA GPU, AWS Trainium2 필요)<br>
  관련 절 [09 GPU](#9-gpu-performance), [10 병렬 처리](#10-distributed-training)

### 다른 공개 강의와 실습 과정

- Harvard [CS50’s Introduction to Programming with Python](https://cs50.harvard.edu/python/)　[첫 프로그램과 입출력](https://cs50.harvard.edu/python/notes/0/#creating-code-with-python)
- [SQLBolt](https://sqlbolt.com/) [SELECT](https://sqlbolt.com/lesson/select_queries_introduction), [표 연결](https://sqlbolt.com/lesson/select_queries_with_joins), [외부 조인](https://sqlbolt.com/lesson/select_queries_with_outer_joins), [그룹별 집계](https://sqlbolt.com/lesson/select_queries_with_aggregates)
- Google [Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course?hl=ko)　[분류 임곗값 실험](https://developers.google.com/machine-learning/crash-course/classification/thresholding?hl=ko#effect_of_threshold_on_true_and_false_positives_and_negatives), [정밀도와 재현율](https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall?hl=ko)

- MIT OpenCourseWare [6.006 Introduction to Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/), [18.03SC Differential Equations](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/)　그래프 탐색과 미분방정식
- UC Berkeley [CS188 Introduction to Artificial Intelligence](https://inst.eecs.berkeley.edu/~cs188/sp25/)　탐색과 의사결정, [Pacman 프로젝트](https://inst.eecs.berkeley.edu/~cs188/sp25/projects/proj1/)
- Hugging Face [LLM Course](https://huggingface.co/learn/llm-course/en/chapter1/1)　토큰화부터 데이터 처리와 모델 훈련까지
- Microsoft [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)　예제 코드로 익히는 생성형 AI 앱 개발

### 도서와 공개 교재

**무료로 읽는 교재**

- [Probability for Computer Scientists](https://chrispiech.github.io/probabilityForComputerScientists/en/index.html) Chris Piech의 CS109 교재. [조건부확률](https://chrispiech.github.io/probabilityForComputerScientists/en/part1/cond_prob/), [부트스트랩](https://chrispiech.github.io/probabilityForComputerScientists/en/part4/bootstrapping/)
- [Speech and Language Processing 3판 초안](https://web.stanford.edu/~jurafsky/slp3/11.pdf) Jurafsky와 Martin의 검색과 RAG. [문서 점수](https://web.stanford.edu/~jurafsky/slp3/11.pdf#page=3), [검색 평가](https://web.stanford.edu/~jurafsky/slp3/11.pdf#page=10), [검색을 이용한 답변 생성](https://web.stanford.edu/~jurafsky/slp3/11.pdf#page=16)
- [An Introduction to Statistical Learning](https://www.statlearning.com/) 회귀, 트리와 교차 검증. [Python 자료](https://www.statlearning.com/resources-python)와 [재표집 노트북](https://github.com/intro-stat-learning/ISLP_labs/blob/stable/Ch05-resample-lab.ipynb)
- [Dive into Deep Learning](https://d2l.ai/) [선형대수](https://d2l.ai/chapter_preliminaries/linear-algebra.html), [미분](https://d2l.ai/chapter_preliminaries/calculus.html), [softmax 회귀](https://d2l.ai/chapter_linear-classification/softmax-regression.html), [역전파](https://d2l.ai/chapter_multilayer-perceptrons/backprop.html)
- [How to Scale Your Model](https://jax-ml.github.io/scaling-book/) [GPU 병목 분석](https://jax-ml.github.io/scaling-book/roofline/)과 [추론 비용 계산](https://jax-ml.github.io/scaling-book/inference/)
- [Pro Git](https://git-scm.com/book/ko/v2) 한국어판 전체와 영어판의 [변경 내역 확인하기](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository)
- [Site Reliability Engineering](https://sre.google/sre-book/table-of-contents/)과 [The Site Reliability Workbook](https://sre.google/workbook/table-of-contents/) [서비스 목표](https://sre.google/workbook/implementing-slos/), [경보](https://sre.google/workbook/alerting-on-slos/), [장애 대응](https://sre.google/sre-book/managing-incidents/), [SLO 문서 예시](https://sre.google/workbook/slo-document/)
- [People + AI Guidebook](https://pair.withgoogle.com/guidebook/) [AI를 적용할 문제](https://pair.withgoogle.com/chapter/People%20%2B%20AI%20Guidebook%20-%20User%20Needs%20%2B%20Defining%20Success.pdf#page=4)와 [실패 후 복구 방법](https://pair.withgoogle.com/chapter/People%20%2B%20AI%20Guidebook%20-%20Errors%20%2B%20Graceful%20Failure.pdf#page=15)

**도서와 저자 공개 자료**

실습 코드와 예제는 공개 자료입니다. O’Reilly의 책 본문과 장별 링크는 구독이나 구매가 필요할 수 있습니다.

- [Hands-On Large Language Models](https://www.oreilly.com/library/view/hands-on-large-language/9781098150952/) [저자 홈페이지](https://www.llm-book.com/)와 [전체 실습 코드](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models). [모델 내부 구조](https://www.oreilly.com/library/view/hands-on-large-language/9781098150952/ch03.html), [의미 검색](https://www.oreilly.com/library/view/hands-on-large-language/9781098150952/ch08.html)
- [Natural Language Processing with Transformers](https://www.oreilly.com/library/view/natural-language-processing/9781098136789/) 3장 [Transformer 구조를 코드로 확인하는 노트북](https://github.com/nlp-with-transformers/notebooks/blob/main/03_transformer-anatomy.ipynb)
- [Transformers: The Definitive Guide](https://www.oreilly.com/library/view/transformers-the-definitive/9781098167004/) [ViT가 이미지를 패치로 나누고 임베딩을 만드는 노트북](https://github.com/Nicolepcx/transformers-the-definitive-guide/blob/master/CH03/ch03_ViT_embeddings_tokens.ipynb)
- [AI Systems Performance Engineering](https://www.oreilly.com/library/view/ai-systems-performance/9798341627772/) [여러 서버에 걸친 추론과 라우팅](https://www.oreilly.com/library/view/ai-systems-performance/9798341627772/ch15.html), [저자의 15장 주제별 목록](https://github.com/cfregly/ai-performance-engineering#chapter-15-multi-node-inference-parallelism-and-routing)
- [AI Engineering](https://www.oreilly.com/library/view/ai-engineering/9781098166298/) [프롬프트 설계](https://www.oreilly.com/library/view/ai-engineering/9781098166298/ch05.html), [저자의 프롬프트 예제](https://github.com/chiphuyen/aie-book/blob/main/prompt-examples.md)
- [Agentic Engineering](https://www.oreilly.com/library/view/agentic-engineering/0642572392291/) [개발 방식](https://www.oreilly.com/library/view/agentic-engineering/0642572392291/ch01.html), [작업 문맥](https://www.oreilly.com/library/view/agentic-engineering/0642572392291/ch04.html), [명세](https://www.oreilly.com/library/view/agentic-engineering/0642572392291/ch05.html), [코드 리뷰](https://www.oreilly.com/library/view/agentic-engineering/0642572392291/ch13.html) (출간 전 구독판). [Addy Osmani의 코드 리뷰 글](https://addyosmani.com/blog/agentic-code-review/)
- [Building Applications with AI Agents](https://www.oreilly.com/library/view/building-applications-with/9781098176495/) [도구 사용](https://www.oreilly.com/library/view/building-applications-with/9781098176495/ch04.html), [실행 조율](https://www.oreilly.com/library/view/building-applications-with/9781098176495/ch05.html), [지식과 메모리](https://www.oreilly.com/library/view/building-applications-with/9781098176495/ch06.html). [고객 지원 에이전트 예제](https://github.com/michaelalbada/BuildingApplicationsWithAIAgents#examples)
- [Evals for AI Engineers](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/) [오류 분석](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/ch03.html), [자동 채점](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/ch05.html), [RAG 평가](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/ch07.html), [에이전트 평가](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/ch08.html). [저자 홈페이지](https://ai-evals.com/)와 [실행 기록으로 오류를 찾는 법](https://hamel.dev/blog/posts/evals-faq/#error-analysis-data-collection)

### 논문과 실습 자료

<details>
<summary>기초 실습과 개발 도구 공식 문서</summary>

- **표와 배열**　pandas [중복 행 처리](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.drop_duplicates.html), [그룹별 집계](https://pandas.pydata.org/docs/getting_started/intro_tutorials/06_calculate_statistics.html#aggregating-statistics-grouped-by-category), NumPy [배열의 차원](https://numpy.org/doc/stable/user/absolute_beginners.html#array-attributes)
- **모델과 검증**　scikit-learn [훈련과 예측](https://scikit-learn.org/stable/getting_started.html#fitting-and-predicting-estimator-basics), [정밀도와 재현율](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.precision_recall_fscore_support.html), [임곗값 조정](https://scikit-learn.org/stable/auto_examples/model_selection/plot_tuned_decision_threshold.html#tuning-the-decision-threshold), [혼동 행렬](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.confusion_matrix.html#sklearn.metrics.confusion_matrix), [Iris 데이터](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_iris.html)
- **신경망**　PyTorch [텐서 연산](https://docs.pytorch.org/tutorials/beginner/basics/tensorqs_tutorial.html#operations-on-tensors), [신경망의 층](https://docs.pytorch.org/tutorials/beginner/basics/buildmodel_tutorial.html#model-layers), [훈련 루프](https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html#optimization-loop)
- **입력과 출력**　Hugging Face [토큰 인코딩](https://huggingface.co/learn/llm-course/en/chapter2/4#encoding), [디코딩 전략](https://huggingface.co/docs/transformers/en/generation_strategies#basic-decoding-methods), [음성 인식 오류율](https://huggingface.co/learn/audio-course/en/chapter5/evaluation#word-error-rate), [Transformer Explainer](https://poloclub.github.io/transformer-explainer/)
- **사후훈련**　Hugging Face [SFT 데이터](https://huggingface.co/docs/trl/en/sft_trainer#expected-dataset-type-and-format), [LoRA 설정](https://huggingface.co/docs/peft/en/quicktour#peft-configuration-and-model), [DPO 선호 쌍](https://huggingface.co/docs/trl/en/dpo_trainer#expected-dataset-type-and-format), [GRPO의 상대적 보상](https://huggingface.co/docs/trl/en/grpo_trainer#computing-the-advantage)
- **분산 처리와 서빙**　PyTorch [DDP](https://docs.pytorch.org/tutorials/intermediate/ddp_tutorial.html#basic-use-case), [지식 증류](https://docs.pytorch.org/tutorials/beginner/knowledge_distillation_tutorial.html#knowledge-distillation-run), vLLM [추론 서버 실행](https://docs.vllm.ai/en/latest/getting_started/quickstart/#online-serving)
- **모델 배포**　MLflow [실험 추적](https://mlflow.org/docs/latest/ml/tracking/quickstart/), [모델 저장](https://mlflow.org/docs/latest/ml/tracking/quickstart/#step-5---log-a-model-and-metadata-manually), [추론 서버](https://mlflow.org/docs/latest/ml/deployment/deploy-model-locally/#deploying-inference-server), [모델 버전과 별칭](https://mlflow.org/docs/latest/ml/model-registry/workflow/#deploy-and-organize-models-with-aliases-and-tags)
- **검색과 생성**　Faiss [최근접 이웃 검색](https://github.com/facebookresearch/faiss/wiki/Getting-started), [Sentence Transformers 의미 검색](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html#manual-implementation), Hugging Face [GitHub 이슈 수집](https://huggingface.co/learn/cookbook/en/rag_zephyr_langchain#prepare-the-data), [RAG 구현](https://huggingface.co/learn/cookbook/en/rag_zephyr_langchain#create-the-embeddings--retriever), Claude [프롬프트 예시](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#use-examples-effectively)
- **도구와 실행**　Ollama [구조화된 출력](https://docs.ollama.com/capabilities/structured-outputs#generating-structured-json-with-a-schema), [단일 도구 호출](https://docs.ollama.com/capabilities/tool-calling#calling-a-single-tool), [도구 호출](https://docs.ollama.com/capabilities/tool-calling#multi-turn-tool-calling-agent-loop), LangChain [제어권 전달](https://docs.langchain.com/oss/python/langchain/multi-agent/handoffs#basic-implementation)
- **에이전트 설계와 평가**　Anthropic [실행 흐름 설계](https://www.anthropic.com/research/building-effective-agents#building-blocks-workflows-and-agents), [장기 작업의 진행 기록](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents#incremental-progress), [채점기 선택](https://www.anthropic.com/research/demystifying-evals-for-ai-agents#types-of-graders-for-agents), OpenTelemetry [실행 추적](https://opentelemetry.io/docs/concepts/signals/traces/#spans)

</details>

<details>
<summary>훈련 데이터와 모델 구조, 추론 성능</summary>

- **기초 수학**　Seeing Theory [베이즈 추론](https://seeing-theory.brown.edu/bayesian-inference/index.html), [신뢰구간](https://seeing-theory.brown.edu/frequentist-inference/index.html), NIST [비율의 신뢰구간](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm)
- **통계와 최적화**　scikit-learn [확률 보정](https://scikit-learn.org/stable/auto_examples/calibration/plot_compare_calibration.html), [과적합](https://scikit-learn.org/stable/auto_examples/model_selection/plot_underfitting_overfitting.html), PyTorch [자동 미분](https://docs.pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html), CS231n [기울기 검산](https://cs231n.github.io/neural-networks-3/#gradcheck)
- **탐색과 의사결정**　CS188 [너비 우선 탐색과 균일 비용 탐색](https://inst.eecs.berkeley.edu/~cs188/textbook/search/uninformed.html), [A*](https://inst.eecs.berkeley.edu/~cs188/textbook/search/informed.html), [마르코프 결정 과정](https://inst.eecs.berkeley.edu/~cs188/textbook/mdp/markov-decision-processes.html), [강화학습](https://inst.eecs.berkeley.edu/~cs188/textbook/rl/rl.html)
- **데이터**　[Datasheets for Datasets](https://arxiv.org/abs/1803.09010), [훈련 데이터 중복 제거](https://arxiv.org/abs/2107.06499), Hugging Face [대규모 데이터셋 처리](https://huggingface.co/learn/llm-course/en/chapter5/4)
- **언어 모델**　[Attention Is All You Need](https://arxiv.org/abs/1706.03762), [Chinchilla](https://arxiv.org/abs/2203.15556), [DPO](https://arxiv.org/abs/2305.18290), [QLoRA](https://arxiv.org/abs/2305.14314)
- **노트북**　Hands-On Large Language Models [토큰 생성](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models/blob/main/chapter01/Chapter%201%20-%20Introduction%20to%20Language%20Models.ipynb), [층별 표현](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models/blob/main/chapter03/Chapter%203%20-%20Looking%20Inside%20LLMs.ipynb), [의미 검색과 재순위화](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models/blob/main/chapter08/Chapter%208%20-%20Semantic%20Search.ipynb)
- **이미지와 그래프**　[DDPM](https://arxiv.org/abs/2006.11239), [CLIP](https://arxiv.org/abs/2103.00020), [Diffusers 훈련](https://huggingface.co/docs/diffusers/en/tutorials/basic_training), [PyTorch 전이 학습](https://docs.pytorch.org/tutorials/beginner/transfer_learning_tutorial.html), [PyTorch Geometric](https://pytorch-geometric.readthedocs.io/en/latest/get_started/introduction.html)
- **메모리와 처리량**　[FlashAttention](https://arxiv.org/abs/2205.14135), [PagedAttention](https://arxiv.org/abs/2309.06180), [양자화 원리](https://huggingface.co/docs/transformers/quantization/concept_guide), [bitsandbytes](https://huggingface.co/docs/transformers/en/quantization/bitsandbytes), [vLLM 부하 측정](https://docs.vllm.ai/en/latest/cli/bench/serve/), [Kubernetes GPU 배정](https://kubernetes.io/docs/tasks/manage-gpus/scheduling-gpus/#manage-clusters-with-different-types-of-gpus)

</details>

<details>
<summary>소프트웨어 개발, 데이터 파이프라인과 검색</summary>

- **Python**　[Pyodide 콘솔](https://pyodide.org/en/stable/console.html), [기본 연산](https://docs.python.org/ko/3/tutorial/introduction.html#using-python-as-a-calculator), [제어 흐름과 함수](https://docs.python.org/ko/3/tutorial/controlflow.html), [자료구조](https://docs.python.org/ko/3/tutorial/datastructures.html), [가상 환경과 패키지](https://docs.python.org/ko/3/tutorial/venv.html)
- **개발과 검증**　[재현 가능한 연구 코드](https://arxiv.org/abs/1609.00037), [Git 변경 기록](https://swcarpentry.github.io/git-novice/04-changes.html), [테스트 피라미드](https://martinfowler.com/articles/practical-test-pyramid.html), pytest [첫 테스트](https://docs.pytest.org/en/stable/getting-started.html#create-your-first-test), [매개변수화](https://docs.pytest.org/en/stable/how-to/parametrize.html), [GitHub Actions](https://docs.github.com/en/actions/tutorials/build-and-test-code/python)
- **데이터 흐름**　OpenLineage [객체 모델](https://openlineage.io/docs/spec/object-model/)과 [Docker 실습](https://openlineage.io/getting-started/), Airflow [TaskFlow](https://airflow.apache.org/docs/apache-airflow/stable/tutorial/taskflow.html), dbt [데이터 테스트](https://docs.getdbt.com/docs/build/data-tests#generic-data-tests)
- **API**　Ollama [설치와 실행](https://docs.ollama.com/quickstart), [대화 요청](https://docs.ollama.com/api/chat), [JSON Schema](https://json-schema.org/understanding-json-schema/reference/object), [Pydantic](https://docs.pydantic.dev/latest/concepts/models/), [HTTP 멱등성](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2)
- **검색**　[HNSW](https://arxiv.org/abs/1603.09320), [multilingual-e5](https://huggingface.co/intfloat/multilingual-e5-small/blob/614241f622f53c4eeff9890bdc4f31cfecc418b3/README.md#usage), [RAG](https://arxiv.org/abs/2005.11401), [RAGAS](https://arxiv.org/abs/2309.15217), [문서 분할과 재순위화 실험](https://huggingface.co/learn/cookbook/en/advanced_rag)
- **정형 데이터**　PostgreSQL [조인](https://www.postgresql.org/docs/current/tutorial-join.html)과 [트랜잭션](https://www.postgresql.org/docs/current/tutorial-transactions.html), [Wikidata SPARQL](https://www.wikidata.org/wiki/Wikidata:SPARQL_tutorial), [SUQL](https://arxiv.org/abs/2311.09818)

</details>

<details>
<summary>에이전트 실행, 평가와 안전성</summary>

- **도구와 계획**　[Building Effective Agents](https://www.anthropic.com/research/building-effective-agents), [ReAct](https://arxiv.org/abs/2210.03629), [Language Agent Tree Search](https://arxiv.org/html/2310.04406v3#alg1), MCP [도구 목록](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#listing-tools)과 [호출](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#calling-tools)
- **상태와 복구**　[MemGPT](https://arxiv.org/abs/2310.08560), LangGraph [작업 상태](https://docs.langchain.com/oss/python/langgraph/thinking-in-langgraph)와 [장기 기억](https://docs.langchain.com/oss/python/langgraph/add-memory), Stripe [실패한 요청의 재시도](https://docs.stripe.com/error-low-level#network-errors)
- **실행 환경**　[τ-bench 예약 규칙](https://arxiv.org/pdf/2406.12045v1#page=17), [SWE-agent 인터페이스](https://arxiv.org/html/2405.15793v3#S3), [SWE-bench 평가 실행](https://www.swebench.com/SWE-bench/guides/evaluation/)
- **사실 검증**　[FEVER 데이터셋](https://fever.ai/dataset/fever.html), [FActScore](https://aclanthology.org/2023.emnlp-main.741.pdf#page=1), [ALCE](https://aclanthology.org/2023.emnlp-main.398.pdf#page=4)
- **측정과 개선**　[HELM](https://arxiv.org/abs/2211.09110), [MT-Bench](https://arxiv.org/abs/2306.05685), [GEPA](https://arxiv.org/abs/2507.19457), [DSPy 최적화 실습](https://dspy.ai/current/tutorials/gepa_ai_program/)
- **개인정보와 공정성**　[W3C 데이터 최소화](https://www.w3.org/TR/privacy-principles/#data-minimization), [CheckList 논문](https://aclanthology.org/2020.acl-main.442.pdf#page=3)과 [코드](https://github.com/marcotcr/checklist), [기회 균등](https://arxiv.org/pdf/1610.02413#page=4), [Fairlearn 실습](https://fairlearn.org/main/auto_examples/plot_credit_loan_decisions.html)

</details>

<details>
<summary>제품 검증, 업무 효과와 도메인 사례</summary>

- **A/B 테스트**　Microsoft [실험 설계](https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-pre-experiment-stage/), [실험 중 점검](https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-during-experiment-stage/), statsmodels [비율 검정](https://www.statsmodels.org/stable/generated/statsmodels.stats.proportion.proportions_ztest.html), [비율 차이의 신뢰구간](https://www.statsmodels.org/stable/generated/statsmodels.stats.proportion.confint_proportions_2indep.html)

- **사용자 경험**　[GOV.UK 완료율 계산](https://www.gov.uk/service-manual/measuring-success/measuring-completion-rate#calculate-completion-rate), [Guidelines for Human-AI Interaction](https://www.microsoft.com/en-us/research/publication/guidelines-for-human-ai-interaction/), [HAX Workbook](https://www.microsoft.com/en-us/haxtoolkit/workbook/), [추천 순서와 사용자 행동](https://arxiv.org/pdf/1710.11214v2#page=1)
- **시간과 비용**　[GitHub Copilot 생산성 실험](https://arxiv.org/abs/2302.06590), [Generative AI at Work](https://arxiv.org/abs/2304.11771), [FrugalGPT](https://arxiv.org/abs/2305.05176)
- **응용 사례**　[전자의무기록](https://web.stanford.edu/class/archive/biods/biods220/biods220.1222/lectures/lecture6.pdf#page=46), [The AI Scientist](https://arxiv.org/pdf/2408.06292v1#page=3), [Stanford 수업 과제 설계](https://teachingcommons.stanford.edu/teaching-guides/artificial-intelligence-teaching-guide/integrating-ai-assignments), [Stanford Law School 법률 조사](https://ailearninghub.law.stanford.edu/harvey-ai-at-sls/legal-research/)

</details>

### 다른 로드맵과 읽을거리

- [LLM Course](https://github.com/mlabonne/llm-course)　언어 모델 기초와 응용. [Llama 3.1 미세조정 예제](https://mlabonne.github.io/blog/posts/2024-07-29_Finetune_Llama31.html)
- [AI Engineer Roadmap](https://github.com/amitshekhariitbhu/ai-engineer-roadmap)　Amit Shekhar의 [단계별 학습 안내](https://github.com/amitshekhariitbhu/ai-engineer-roadmap#how-to-use-this-roadmap)와 Outcome School의 [Machine Learning](https://outcomeschool.com/blog/machine-learning), [LoRA](https://outcomeschool.com/blog/lora-low-rank-adaptation-of-llms), [RAG 평가](https://outcomeschool.com/blog/rag-evaluation), [에이전트 실행 루프](https://outcomeschool.com/blog/ai-agent-loop)
- [roadmap.sh AI Engineer](https://roadmap.sh/ai-engineer)　모델 API, 검색, 에이전트 개발을 잇는 기술 지도
- [AI Learning Roadmaps](https://github.com/bishwaghimire/ai-learning-roadmaps/tree/main)　머신러닝과 딥러닝을 비롯한 분야별 학습 경로
- [Awesome Engineering AI](https://github.com/Lancetnik/awesome-engineering-ai)　소프트웨어 개발에 사용하는 AI 도구와 사례
- Addy Osmani, [Your Ambition is your Agent’s Bottleneck](https://x.com/addyosmani/status/2128026328871952420)　X 로그인 여부와 접속 환경에 따라 본문이 열리지 않을 수 있습니다.
