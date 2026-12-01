# Video

영상에서는 같은 프레임이 들어 있어도 순서와 간격이 달라지면 다른 움직임이 된다. 프레임 단위의 화질과 시간에 걸쳐 이어지는 움직임을 따로 본다.

## 연결 트랙

| 트랙 | 이 분야에서 쓰는 기술 |
| --- | --- |
| [T2 Models & Training](../../tracks/T2-models-training.md#study-t2-vision) | 프레임의 공간 표현에 시간 축이 추가될 때 모델의 입력이 어떻게 바뀌는지 본다. |
| [T3 AI Systems & Inference](../../tracks/T3-systems-inference.md#study-t3-hardware) | 프레임 수와 해상도가 바뀔 때 처리할 입력량을 계산한다. |
| [T5 Evaluation & Trust](../../tracks/T5-evaluation-trust.md#study-t5-validity) | 정지 프레임만으로는 놓치는 움직임을 평가 사례로 만든다. |

## 원문에서 읽을 부분

Stanford CME296 2026 봄 8강은 이미지 생성에서 영상 생성으로 넘어갈 때 추가되는 시간 축, 프레임 간 일관성, 계산량과 평가 지표를 차례로 보여준다. [Lecture 8, PDF 53~58쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture8.pdf#page=53)

## 로드맵 실습 | 프레임 순서를 뒤집으면 무엇이 달라질까

1. 1초 간격으로 네 프레임에서 물체의 가로 좌표를 읽었다. A는 [0, 2, 4, 6], B는 [6, 4, 2, 0]이다. 좌표 평균과 이웃 프레임 사이의 변화를 구한다.
2. A의 세 번째 프레임 좌표를 9로 바꾼다. 속도가 일정해야 한다는 조건에서 어느 구간을 다시 볼지 적는다. 해상도와 형식을 고정하고 네 프레임 중 두 장만 읽을 때 입력 픽셀 수와 놓치는 움직임도 표시한다.

**확인할 결과** 방향과 변화량을 담은 표. A와 B의 평균은 모두 3이지만 처음부터 끝까지의 변위는 +6과 −6이다. 수정한 A에서는 변화량 +2, +7, −3 중 마지막 두 구간이 가정을 벗어난다.

움직임의 순서로 목표 도달을 평가하는 예는 [Robotics](../domains/robotics.md)의 격자 이동 실습에서 볼 수 있다.

<details>
<summary>관련 기술과 더 읽을 자료</summary>

## 기술 개요

- [Diffusion & Score-Based Models](../../tracks/T2-models-training/T2.4-modality-specific-models.md#tech-diffusion): 노이즈 과정과 역과정으로 데이터를 생성한다.
- [Flow Matching](../../tracks/T2-models-training/T2.4-modality-specific-models.md#tech-flow-matching): 분포를 잇는 velocity field를 학습한다.

## 설명과 실습

- [Diffusion과 Flow Matching](../../tracks/T2-models-training/T2.4-modality-specific-models.md#content-diffusion-flow): 생성 과정을 분포와 연속 변화의 관점에서 비교한다.

## 기술별 원문 자료

- Diffusion & Score-Based Models / CME 296 2026 봄 / [Lecture 1: DDPM derivation, PDF 78, 82, 111쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture1.pdf)
- Flow Matching / CME 296 2026 봄 / [Lecture 3: Flow matching, PDF 19, 20, 32, 44쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture3.pdf)

## Stanford 참고 강의

- [CME 296 Diffusion and Large Vision Models](../../resources/courses/README.md#offering-stanford-cme296-2026-spring) / 2026 봄 / [강의계획](https://cme296.stanford.edu/syllabus/)

</details>
