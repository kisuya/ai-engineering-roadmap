# Vision / Image

이미지를 작은 패치로 나누면 밝기나 색과 함께 패치의 위치를 보존해야 한다. 같은 값이 어디에 나타났는지가 중요한 검사 작업을 예로 본다.

## 연결 트랙

| 트랙 | 이 분야에서 쓰는 기술 |
| --- | --- |
| [T2 Models & Training](../../tracks/T2-models-training.md#study-t2-vision) | Vision Transformer가 패치를 벡터로 바꾸고 위치 정보를 넣는 방식을 배운다. |
| [T5 Evaluation & Trust](../../tracks/T5-evaluation-trust.md#study-t5-benchmarks) | 밝기는 같고 위치만 다른 시험 이미지를 만들어 모델이 두 조건을 구별하는지 본다. |

## 원문에서 읽을 부분

Stanford CME296 2026 봄 4강에서 이미지를 패치로 나누고 각 패치를 임베딩한 뒤 위치 정보를 더하는 그림을 따라간다. [Lecture 4, PDF 82~89쪽 ViT 예제](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf#page=82)

## 로드맵 실습 | 패치 평균이 같은 두 이미지 구별하기

1. 4×4 흑백 이미지를 2×2 패치 네 개로 나눈다. A는 왼쪽 위 패치의 네 픽셀만 1이고 나머지는 0이다. B는 오른쪽 아래 패치의 네 픽셀만 1이다.
2. 이미지 전체 평균과 패치별 평균을 각각 구한다. 패치를 왼쪽 위, 오른쪽 위, 왼쪽 아래, 오른쪽 아래 순서로 읽고, 결함 위치까지 알려면 무엇을 함께 저장해야 하는지 적는다.

**확인할 결과** 전체 평균은 둘 다 0.25, 패치 벡터는 A가 [1, 0, 0, 0], B가 [0, 0, 0, 1]이다. 이 평균은 위치의 역할을 보기 위한 단순 표현이다.

이미지에서 얻은 결함 점수로 어떤 제품을 재검할지는 [Manufacturing](../domains/manufacturing.md)에서 판단한다.

<details>
<summary>관련 기술과 더 읽을 자료</summary>

## 기술 개요

- [Diffusion & Score-Based Models](../../tracks/T2-models-training/T2.4-modality-specific-models.md#tech-diffusion): 노이즈 과정과 역과정으로 데이터를 생성한다.
- [Flow Matching](../../tracks/T2-models-training/T2.4-modality-specific-models.md#tech-flow-matching): 분포를 잇는 velocity field를 학습한다.
- [Vision Models](../../tracks/T2-models-training/T2.4-modality-specific-models.md#tech-vision-models): 이미지 특징, 인식, 생성 구조를 다룬다.

## 설명과 실습

- [Diffusion과 Flow Matching](../../tracks/T2-models-training/T2.4-modality-specific-models.md#content-diffusion-flow): 생성 과정을 분포와 연속 변화의 관점에서 비교한다.
- [Vision과 멀티모달 모델](../../tracks/T2-models-training/T2.4-modality-specific-models.md#content-vision-multimodal): 이미지와 언어 등 서로 다른 입력의 표현과 결합을 다룬다.

## 기술별 원문 자료

- Diffusion & Score-Based Models / CME 296 2026 봄 / [Lecture 1: DDPM derivation, PDF 78, 82, 111쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture1.pdf)
- Flow Matching / CME 296 2026 봄 / [Lecture 3: Flow matching, PDF 19, 20, 32, 44쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture3.pdf)
- Vision Models / CME 296 2026 봄 / [Spring 2026 Lecture 4, PDF 55, 66, 72, 79, 104, 116쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf)

## Stanford 참고 강의

- [CME 296 Diffusion and Large Vision Models](../../resources/courses/README.md#offering-stanford-cme296-2026-spring) / 2026 봄 / [강의계획](https://cme296.stanford.edu/syllabus/)

</details>
