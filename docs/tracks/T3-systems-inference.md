# T3 AI Systems & Inference

훈련에서는 계산을 여러 GPU에 나눌 때 생기는 통신 비용을, 추론에서는 요청을 처리하는 시간과 메모리 사용량을 측정한다. 커널 최적화, KV Cache, 양자화가 각각 어떤 병목을 줄이는지 비교한다.

<a id="학습-목표"></a>

<a id="area-t3"></a>

## 세부 영역

- <a id="study-area-t3-1"></a>[T3.1 Compute & Training Systems](T3-systems-inference/T3.1-compute-training-systems.md): GPU 병렬 계산과 분산 시스템, 분산 훈련과 훈련 상태 복구를 다룬다.
- <a id="study-area-t3-2"></a>[T3.2 Serving & Decoding](T3-systems-inference/T3.2-serving-decoding.md): 모델 요청 처리와 분산 추론, 토큰 생성과 캐시, 디코딩 실행을 다룬다.
- <a id="study-area-t3-3"></a>[T3.3 GPU Kernels & Compilers](T3-systems-inference/T3.3-kernels-compression.md) 메모리 접근과 커널 실행을 측정하고 연산 배치와 융합을 바꾼다.
- <a id="study-area-t3-4"></a>[T3.4 Infrastructure & Operations](T3-systems-inference/T3.4-infrastructure-operations.md): GPU 클러스터와 처리 용량을 관리하고 서비스 목표와 추론 비용을 다룬다.
- <a id="study-area-t3-5"></a>[T3.5 Quantization & Model Compression](T3-systems-inference/T3.5-quantization-model-compression.md) 모델의 수치 정밀도와 희소성을 바꾸고 메모리 절감, 속도와 출력 오차를 비교한다.

<a id="technology-map"></a>
<a id="세부-기술-지도"></a>

<details>
<summary>세부 기술 지도</summary>

![T3의 세부 영역과 소속 기술](../resources/maps/technology-map-t3.svg)

<a id="prerequisites"></a>

상자는 같은 세부 영역에 속한 기술을 묶는다. 각 영역에서 기술별 선수지식을 확인할 수 있다.

</details>

## 학습할 내용

예제의 시간과 메모리 사용량은 GPU 없이 계산할 수 있다. 실제 장치에서 값을 측정하려면 각 주제에 연결된 벤치마크 과제를 참고한다.

<a id="study-t3-hardware"></a>

<a id="study-content-gpu-kernels"></a>

<a id="step-1-gpu-계산과-성능-모델"></a>

### GPU 계산과 성능 모델

GPU가 연산을 끝내는 데 필요한 시간과 메모리에서 데이터를 옮기는 데 필요한 시간을 각각 추정한다. 두 시간 중 큰 값이 실행 시간의 이론적 하한이 된다. [비디오 입력 실습](../applications/modalities/video.md)에서는 해상도를 고정하고 프레임 수를 줄여 처리할 픽셀 수를 비교한다.

**로드맵 실습** 가상 장치의 연산 성능과 대역폭으로 병목을 찾는다. 메모리 전송량만 줄이면 병목이 어디로 옮겨 가는지 계산한다. [계산 시간과 메모리 전송 시간 비교](T3-systems-inference/T3.3-kernels-compression.md#lab-roofline)

**원문에서 읽을 부분** CS349E 2026 가을 Lecture 1 지정 읽기에서 산술 집약도와 시간 하한 계산을 본다. 실제 벤치마크의 워밍업과 장치 동기화는 CS336 과제에서 확인한다. [How to Scale Your Model, Part 1의 Where Does the Time Go?와 Question 1](https://jax-ml.github.io/scaling-book/roofline/), [CS336 2026 봄 A2, PDF 3~4쪽 benchmarking_script](https://github.com/stanford-cs336/assignment2-systems/blob/ca8bc81a59b70516f7ebb2da4808daade877c736/cs336_assignment2_systems.pdf)

- <a id="topic-t3-hardware-devices"></a>[GPU와 TPU, Hardware Engine](T3-systems-inference/T3.1-compute-training-systems.md#tech-gpu-computing)
- <a id="topic-t3-hardware-roofline"></a>[Arithmetic Intensity와 Roofline 관점](T3-systems-inference/T3.3-kernels-compression.md#tech-profiling)
- <a id="topic-t3-hardware-accounting"></a>[FLOPs, Memory와 자원 사용량 계산](T3-systems-inference/T3.3-kernels-compression.md#tech-profiling)
- <a id="topic-t3-hardware-benchmark"></a>[Profiling과 Benchmarking](T3-systems-inference/T3.3-kernels-compression.md#tech-profiling)

<details>
<summary>개념 설명과 관련 강의 일정</summary>

[GPU 계산, 커널과 성능 측정](T3-systems-inference/T3.3-kernels-compression.md#content-gpu-kernels)

- [CS 336 2026 봄: Lectures 5–6: GPUs, TPUs, kernels and Triton](https://cs336.stanford.edu/)
- [CS 349E 2026 가을: Lectures 7–8: Modelling Hardware Performance and Hardware Engines](https://cs349e.github.io/)
- [CS 336 2026 봄: Lecture 2: PyTorch, FLOPs, memory, arithmetic intensity](https://cs336.stanford.edu/)

</details>

<a id="study-t3-kernels"></a>

<a id="step-2-gpu-kernel과-attention-최적화"></a>

### GPU Kernel과 Attention 최적화

FlashAttention은 작은 타일 단위로 attention을 계산해 GPU의 고대역폭 메모리(HBM)에 큰 중간 행렬을 쓰고 다시 읽는 양을 줄인다. 타일을 합칠 때 전체 softmax의 정규화가 유지돼야 한다.

**로드맵 실습** 같은 attention을 한 번에 계산한 결과와 두 타일로 나눠 합친 결과를 대조한다. 저장을 피할 수 있는 중간 행렬의 크기도 구한다. [Attention을 나눠 계산하고 기준값과 대조하기](T3-systems-inference/T3.3-kernels-compression.md#lab-attention-tiles)

**원문에서 읽을 부분** CME295 2026 가을 Lecture 5에서 메모리 계층과 타일링 그림을 본다. GPU에서 직접 구현하려면 CS336의 forward pass와 벤치마크 문제를 읽는다. [Lecture 5, PDF 17쪽과 48쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture5.pdf#page=17), [CS336 2026 봄 A2, PDF 26쪽 flash_forward와 28쪽 flash_benchmarking](https://github.com/stanford-cs336/assignment2-systems/blob/ca8bc81a59b70516f7ebb2da4808daade877c736/cs336_assignment2_systems.pdf)

- <a id="topic-t3-kernels-triton"></a>[Triton과 Kernel Programming](T3-systems-inference/T3.3-kernels-compression.md#tech-triton)
- <a id="topic-t3-kernels-layouts"></a>[CuTe Layout과 Tensor 배치](T3-systems-inference/T3.3-kernels-compression.md#tech-gpu-kernels)
- <a id="topic-t3-kernels-flash"></a>[FlashAttention과 IO-aware 계산](T3-systems-inference/T3.3-kernels-compression.md#tech-gpu-kernels)
- <a id="topic-t3-kernels-fusion"></a>[Kernel Fusion과 Megakernel](T3-systems-inference/T3.3-kernels-compression.md#tech-gpu-kernels)
- <a id="topic-t3-kernels-agents"></a>[Agentic Kernel Generation](T3-systems-inference/T3.3-kernels-compression.md#tech-gpu-kernels) (강의계획과 지정 읽기)

<details>
<summary>개념 설명과 관련 강의 일정</summary>

[GPU 계산, 커널과 성능 측정](T3-systems-inference/T3.3-kernels-compression.md#content-gpu-kernels)

- [CS 336 2026 봄: Lectures 5–6: GPUs, TPUs, kernels and Triton](https://cs336.stanford.edu/)
- [CS 349E 2026 가을: Lectures 11–12: Kernel Languages and Kernel Optimization Techniques](https://cs349e.github.io/)
- [CME 295 2026 가을: Lecture 5: LLM systems](https://cme295.stanford.edu/syllabus/)
- [CS 349E 2026 가을: Lecture 16: Agentic Kernel Generation](https://cs349e.github.io/) (11월 17일 강의계획과 지정 읽기)

</details>

<a id="study-t3-distributed"></a>

<a id="study-content-distributed-training"></a>

<a id="step-3-분산-훈련과-모델-상태"></a>

### 분산 훈련과 모델 상태

데이터 병렬 훈련에서는 여러 장치가 계산한 기울기를 합쳐 같은 모델을 갱신한다. 중단 뒤 같은 갱신을 재현하려면 가중치와 optimizer 상태, 다음에 읽을 데이터 위치를 복구해야 한다.

**로드맵 실습** 가상 작업자 두 명의 기울기를 평균 내고, 체크포인트에서 모멘텀을 복원한 경우와 빠뜨린 경우의 다음 가중치를 비교한다. [두 작업자의 기울기를 합치고 훈련 재개하기](T3-systems-inference/T3.1-compute-training-systems.md#lab-resume)

**원문에서 읽을 부분** CS336 2026 봄 A2에서 데이터 병렬 갱신과 optimizer 상태 분할을 읽는다. 저장과 복구의 입출력은 같은 학기 A1에 있다. [A2 PDF 33쪽 naive_ddp, 37쪽 optimizer_state_sharding](https://github.com/stanford-cs336/assignment2-systems/blob/ca8bc81a59b70516f7ebb2da4808daade877c736/cs336_assignment2_systems.pdf), [A1 PDF 36쪽 checkpointing](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf)

- <a id="topic-t3-distributed-parallelism"></a>[분산 훈련의 Parallelism](T3-systems-inference/T3.1-compute-training-systems.md#tech-distributed-training)
- <a id="topic-t3-distributed-sharding"></a>[Sharding과 계산 그래프의 분할](T3-systems-inference/T3.1-compute-training-systems.md#tech-distributed-training)
- <a id="topic-t3-distributed-state"></a>[훈련 Loop와 모델 및 Optimizer 상태 저장](T3-systems-inference/T3.1-compute-training-systems.md#tech-training-checkpointing)

<details>
<summary>개념 설명과 관련 강의 일정</summary>

[분산 훈련과 체크포인트](T3-systems-inference/T3.1-compute-training-systems.md#content-distributed-training)

- [CS 336 2026 봄: Lectures 7–8: Parallelism](https://cs336.stanford.edu/)
- [CME 295 2026 가을: Lecture 5: LLM systems](https://cme295.stanford.edu/syllabus/)
- [CS 349E 2026 가을: Lectures 14–15: ML Compilers - Frontends and Kernel Generation](https://cs349e.github.io/)
- [CS 336 2026 봄: Assignment 1, checkpointing과 training_together, PDF 36~37쪽](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf)

</details>

<a id="study-t3-serving"></a>

<a id="study-content-serving-cache"></a>

<a id="step-4-모델-서빙과-kv-cache"></a>

### 모델 서빙과 KV Cache

Prefill은 입력 토큰을 함께 처리하고, 이어지는 decode는 앞선 위치의 key와 value를 재사용해 다음 토큰을 생성한다. 첫 토큰까지의 지연과 이후 토큰 사이의 시간은 따로 측정한다.

**로드맵 실습** 한 요청의 토큰 도착 시각으로 지연과 처리량을 구하고, 처리한 문맥이 길어질 때 필요한 캐시 용량을 추정한다. [응답 기록에서 지연과 KV Cache 크기 구하기](T3-systems-inference/T3.2-serving-decoding.md#lab-ttft-kv)

**원문에서 읽을 부분** CME295 2026 가을 Lecture 5에서 어떤 계산을 KV Cache가 재사용하는지 본다. CS349E 지정 읽기에서는 요청 지연과 서버 처리량을 비교한다. [Lecture 5, PDF 104~105쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture5.pdf#page=104), [CS349E 2026 가을 Lecture 4 지정 읽기, Part 7의 Theoretical estimates for LLM latency and throughput](https://jax-ml.github.io/scaling-book/inference/)

- <a id="topic-t3-serving-prefill"></a>[Prefill과 Autoregressive Decode](T3-systems-inference/T3.2-serving-decoding.md#tech-prefill-decode)
- <a id="topic-t3-serving-cache"></a>[KV Cache와 PagedAttention](T3-systems-inference/T3.2-serving-decoding.md#tech-kv-cache)
- <a id="topic-t3-serving-distributed"></a>[Distributed Serving과 Disaggregation](T3-systems-inference/T3.2-serving-decoding.md#tech-distributed-inference)
- <a id="topic-t3-serving-scheduling"></a>[동시 요청과 생성 스케줄링](T3-systems-inference/T3.2-serving-decoding.md#tech-model-serving)
- <a id="topic-t3-serving-tradeoffs"></a>[Latency, Throughput과 Hardware Trade-off](T3-systems-inference/T3.2-serving-decoding.md#tech-model-serving)

<details>
<summary>개념 설명과 관련 강의 일정</summary>

[모델 서빙, Prefill/Decode와 KV Cache](T3-systems-inference/T3.2-serving-decoding.md#content-serving-cache)

- [CS 349E 2026 가을: Lectures 4–6: Distributed/disaggregated serving and autoregressive decode](https://cs349e.github.io/)
- [CS 349E 2026 가을: Lecture 10: KV Cache Management](https://cs349e.github.io/)
- [CME 295 2026 가을: Lecture 5: LLM systems](https://cme295.stanford.edu/syllabus/)
- [CS 349E 2026 가을: Lectures 7–8: Modelling Hardware Performance and Hardware Engines](https://cs349e.github.io/)

</details>

<a id="study-t3-speculative"></a>

<a id="study-content-speculative-decoding"></a>

<a id="step-5-speculative-decoding"></a>

### Speculative Decoding

Draft 모델이 여러 토큰을 제안하면 target 모델은 이를 한 번에 검증한다. Greedy decoding에서는 처음 어긋난 자리까지 확인해 그 자리에 target의 토큰을 쓰고, 뒤에 남은 후보는 버린다.

**로드맵 실습** 후보 세 개에서 연속으로 수락한 부분을 찾는다. 같은 토큰 수를 생성할 때 후보 생성 비용까지 포함해 어느 경우가 빠른지 비교한다. [후보 접두사와 검증 비용 비교](T3-systems-inference/T3.2-serving-decoding.md#lab-draft-verify)

**원문에서 읽을 부분** CME295 2026 가을 Lecture 5에서 제안, 수락, 거절과 보정 순서를 따라간다. 본문 실습은 greedy 예제이며, 강의의 sampling 알고리즘은 수락 확률과 보정 분포도 다룬다. [Lecture 5, PDF 139~147쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture5.pdf#page=139)

- <a id="topic-t3-speculative-draft"></a>[Draft Model의 후보 생성과 Target 검증](T3-systems-inference/T3.2-serving-decoding.md#tech-speculative-decoding)
- <a id="topic-t3-speculative-tradeoff"></a>[생성 품질과 속도 향상의 조건](T3-systems-inference/T3.2-serving-decoding.md#tech-speculative-decoding)

<details>
<summary>개념 설명과 관련 강의 일정</summary>

[Speculative Decoding의 후보와 검증](T3-systems-inference/T3.2-serving-decoding.md#content-speculative-decoding)

- [CS 349E 2026 가을: Lectures 4–6: Distributed/disaggregated serving and autoregressive decode](https://cs349e.github.io/)
- [CME 295 2026 가을: Lecture 5: LLM systems](https://cme295.stanford.edu/syllabus/)

</details>

<a id="study-t3-compilers"></a>

<a id="study-content-quantization-compilers"></a>

<a id="step-6-양자화와-ai-compiler"></a>

### 양자화와 AI Compiler

양자화는 수를 표현하는 정밀도를 바꾼다. 컴파일러는 연산을 합치거나 실행 순서를 조정할 수 있다. 수치 오차, 중간 메모리와 실행 시간은 각각 확인해야 한다.

**로드맵 실습** 가중치를 정수로 양자화했다가 복원해 최대 오차를 구한다. 이어 두 연산을 합쳐도 같은 입력에서 출력이 유지되는지 비교한다. [양자화 오차와 그래프 최적화 따로 확인하기](T3-systems-inference/T3.5-quantization-model-compression.md#lab-quantize-compile)

**원문에서 읽을 부분** CS349E 2026 가을에는 양자화와 컴파일러가 각각 3강과 14~15강에 배정돼 있다. 지정 읽기의 혼합 정밀도 계산과 CS336의 실제 컴파일 비교 과제를 함께 본다. [CS349E 강의계획, Lectures 3, 14, 15](https://cs349e.github.io/), [Part 1, Question 2의 int8 가중치와 bf16 연산](https://jax-ml.github.io/scaling-book/roofline/), [CS336 2026 봄 A2, PDF 16~17쪽 torch_compile](https://github.com/stanford-cs336/assignment2-systems/blob/ca8bc81a59b70516f7ebb2da4808daade877c736/cs336_assignment2_systems.pdf)

- <a id="topic-t3-compilers-quantization"></a>[Quantization의 정밀도와 정확도](T3-systems-inference/T3.5-quantization-model-compression.md#tech-quantization)
- <a id="topic-t3-compilers-sparsity"></a>[Sparsity와 연산 절감](T3-systems-inference/T3.5-quantization-model-compression.md#tech-quantization)
- <a id="topic-t3-compilers-frontends"></a>[PyTorch 2와 Graph Compilation](T3-systems-inference/T3.3-kernels-compression.md#tech-ai-compilers)
- <a id="topic-t3-compilers-lowering"></a>[MLIR과 Kernel Generation](T3-systems-inference/T3.3-kernels-compression.md#tech-ai-compilers)

<details>
<summary>개념 설명과 관련 강의 일정</summary>

[양자화와 컴파일러](T3-systems-inference/T3.5-quantization-model-compression.md#content-quantization-compilers)

- [CS 349E 2026 가을: Lecture 3: Accuracy, Quantization, and Sparsity](https://cs349e.github.io/)
- [CS 349E 2026 가을: Lectures 14–15: ML Compilers - Frontends and Kernel Generation](https://cs349e.github.io/)

</details>


## 구현과 운영에서 함께 볼 내용

<a id="engineering-q3"></a>

### 관측과 복구

체크포인트로 되돌린 실행과 중단 없이 이어 간 실행에서 같은 배치의 가중치와 모멘텀을 대조한다. [중단 전후 상태 비교](T3-systems-inference/T3.1-compute-training-systems.md#lab-resume)

- [Performance Profiling & Benchmarking](T3-systems-inference/T3.3-kernels-compression.md#tech-profiling): 시간, 메모리, 연산, 통신의 병목을 측정한다.

**설명과 실습**: [GPU 계산, 커널과 성능 측정](T3-systems-inference/T3.3-kernels-compression.md#content-gpu-kernels)

**함께 볼 내용**: [T4 Applications & Agents](T4-applications-agents.md#engineering-q3), [F2 Modern Software Engineering](../foundations/F2-software-engineering.md#engineering-q3)

<a id="engineering-q5"></a>

### 비용과 자원

**로드맵 실습** 1시간 동안 서버 한 대에서 같은 품질 조건으로 가상 부하 두 개를 처리한다. 시간당 비용은 3,600원이다. A는 6만 요청을 처리했고 첫 토큰 지연의 95백분위수는 90 ms다. B는 9만 요청을 처리했고 같은 지표는 150 ms다. 1천 요청당 비용은 60원과 40원이다. 지연 목표가 100 ms 이하라면 어느 설정을 쓸 수 있는지 설명한다. [CS349E 2026 가을 지정 읽기, Part 7에서 지연과 처리량을 비교하는 절](https://jax-ml.github.io/scaling-book/inference/)

- [Inference Cost Optimization](T3-systems-inference/T3.4-infrastructure-operations.md#tech-inference-economics): 품질, 지연, 처리량과 실행 비용을 함께 최적화한다.

**함께 볼 내용**: [T6 AI Product & Transformation](T6-product-transformation.md#engineering-q5), [T4 Applications & Agents](T4-applications-agents.md#engineering-q5)

<a id="serving-lab"></a>
<a id="finish-p4"></a>

## 추론 서비스 부하 측정과 장애 복구

직접 실행하고 재시작할 수 있는 작은 추론 서비스와 고정된 요청 집합을 준비한다. 이 실습에서는 품질과 비용을 함께 측정하고, 장애가 난 서비스를 복구한 뒤 운영을 재개할지 판단한다. [실습 목표 P4](../foundations/F0-ai-problem-solving.md#depth)

1. **정상 상태를 측정한다.** 요청별 정답과 허용 오류율, p95 지연 목표를 먼저 정한다. 같은 요청 집합을 두 부하 수준에서 실행해 정확성, 오류율, 지연, 처리량과 요청당 비용을 기록한다. 자원 단가를 가정했다면 계산식을 남긴다.
2. **장애를 재현하고 복구한다.** 프로세스를 중단했다가 복구하고 같은 요청을 다시 보낸다. 정상 응답이 돌아오기까지 걸린 시간과 복구 전후의 품질, 오류율, 지연을 비교한다.
3. **새 조건에서 혼자 판단한다.** 새로운 부하 패턴이나 장애 조건 하나를 받아 병목을 찾는다. 설정 하나를 바꾸거나 되돌린 뒤 같은 조건으로 측정하고, 변경을 유지할지 결정한다.

**제출물** 서비스와 부하 테스트 실행 명령, 고정 요청과 환경 설정, 측정 원본, SLO와 단가 가정, 복구 기록, 변경 판단을 제출한다. 도움을 받은 부분과 직접 확인한 결과를 표시한다.

**완료 기준** 다른 사람이 명령을 따라 정상, 장애, 복구 상태를 재현할 수 있다. 같은 품질 기준에서 처리량, 지연과 비용을 비교하고, 어느 조건에서 변경을 되돌릴지 측정값으로 설명한다.

측정을 준비할 때는 [모델 서빙과 KV Cache](T3-systems-inference/T3.2-serving-decoding.md#content-serving-cache)를, 결과를 해석할 때는 [평가 기준](T5-evaluation-trust/T5.1-measurement-science.md#content-validity)과 [신뢰도와 지속 평가](T5-evaluation-trust/T5.1-measurement-science.md#content-reliability)를 참고한다. 병목에 따라 [GPU 커널 측정](T3-systems-inference/T3.3-kernels-compression.md#content-gpu-kernels), [Speculative Decoding](T3-systems-inference/T3.2-serving-decoding.md#content-speculative-decoding), [양자화](T3-systems-inference/T3.5-quantization-model-compression.md#content-quantization-compilers)로 이어진다.

<a id="project-assessment"></a>

## 프로젝트 평가 기준

| 확인할 항목 | 프로젝트에서 확인할 결과물 |
| --- | --- |
| <a id="assessment-q1"></a>[품질과 회귀 검사](T5-evaluation-trust.md#quality-assurance) | 정확성, 부하, tail latency 검사 |
| <a id="assessment-q2"></a>[보안과 권한](T5-evaluation-trust.md#engineering-q2) | tenant, 장치, serving 격리 |
| <a id="assessment-q3"></a>[관측과 복구](#engineering-q3) | SLO, profile, 장애 복구 |
| <a id="assessment-q4"></a>[데이터의 출처와 관리](T1-data-knowledge.md#engineering-q4) | 요청, cache 보존과 삭제 |
| <a id="assessment-q5"></a>[비용과 자원](#engineering-q5) | GPU, 요청당 원가 |
| <a id="assessment-q6"></a>[사람의 승인과 책임](T4-applications-agents.md#engineering-q6) | incident 책임, 운영 이관 |

<a id="courses"></a>

## Stanford 강의와 Syllabus

| 강의 안내 | 학기 | 원문 |
| --- | --- | --- |
| <a id="cs-336-language-modeling-from-scratch"></a>[CS 336: Language Modeling from Scratch](../resources/courses/README.md#offering-stanford-cs336-2026-spring) | 2026 봄 | [강의계획](https://cs336.stanford.edu/) |
| <a id="cme-295-transformers-and-large-language-models"></a>[CME 295: Transformers and Large Language Models](../resources/courses/README.md#offering-stanford-cme295-2026-autumn) | 2026 가을 | [강의계획](https://cme295.stanford.edu/syllabus/) |
| <a id="cs-349e-efficient-ml-inference-at-scale"></a>[CS 349E: Efficient ML Inference at Scale](../resources/courses/README.md#offering-stanford-cs349e-2026-autumn) | 2026 가을 | [강의계획](https://cs349e.github.io/) |

<a id="study-flow"></a>

## 학습 흐름

| 권장 순서 | 연습할 내용 | 설명과 실습 |
| --- | --- | --- |
| <a id="step-1"></a><a id="1-계산과-실행-구조"></a>1. 계산과 실행 구조 | 연산과 메모리, 통신이 실행에 미치는 영향을 측정한다. | [GPU 계산, 커널과 성능 측정](T3-systems-inference/T3.3-kernels-compression.md#content-gpu-kernels), [분산 훈련과 체크포인트](T3-systems-inference/T3.1-compute-training-systems.md#content-distributed-training) |
| <a id="step-2"></a><a id="2-serving과-측정"></a>2. serving과 측정 | 요청을 처리하는 경로를 구성하고 병목을 찾는다. | [GPU 계산, 커널과 성능 측정](T3-systems-inference/T3.3-kernels-compression.md#content-gpu-kernels), [모델 서빙, Prefill/Decode와 KV Cache](T3-systems-inference/T3.2-serving-decoding.md#content-serving-cache) |
| <a id="step-3"></a><a id="3-추론-최적화"></a>3. 추론 최적화 | 품질을 확인하며 실행 전략을 바꾸고 성능을 비교한다. | [GPU 계산, 커널과 성능 측정](T3-systems-inference/T3.3-kernels-compression.md#content-gpu-kernels), [Speculative Decoding의 후보와 검증](T3-systems-inference/T3.2-serving-decoding.md#content-speculative-decoding), [양자화와 컴파일러](T3-systems-inference/T3.5-quantization-model-compression.md#content-quantization-compilers) |
| <a id="step-4"></a><a id="4-확장과-운영"></a>4. 확장과 운영 | 부하와 자원 조건에 맞춰 용량과 비용을 계획한다. | [모델 서빙, Prefill/Decode와 KV Cache](T3-systems-inference/T3.2-serving-decoding.md#content-serving-cache) |

<a id="필요한-기초"></a>

기초를 보충하려면 [F1의 수학과 모델 원리](../foundations/F1-ai-computational.md)와 [F2의 소프트웨어 개발과 검증](../foundations/F2-software-engineering.md)에서 필요한 주제를 골라 보세요.

<a id="통합-프로젝트"></a>
<a id="관련-학습-과정"></a>

추론 서비스를 직접 운영하려면 [부하 측정과 장애 복구 실습](#serving-lab)으로, 훈련 시스템을 최적화하려면 [CS336 A2의 프로파일링과 분산 훈련](../resources/courses/CS336-2026-spring.md#a2)으로 이어진다.

<details>
<summary>다른 분야에서 함께 쓰는 기술</summary>

| 기술 | 소속 분야 |
| --- | --- |
| [Knowledge Distillation](T2-models-training/T2.3-adaptation-alignment.md#tech-distillation) | [T2.3 Fine-Tuning & Distillation](T2-models-training/T2.3-adaptation-alignment.md#area-t2-3) |

</details>
