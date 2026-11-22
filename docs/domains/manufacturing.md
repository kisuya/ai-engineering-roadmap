# Manufacturing

외관 검사에서 불량품을 놓치는 오류와 정상 제품을 다시 검사하는 비용은 다르다. 판정 임계값을 바꿔 두 종류의 오류가 어떻게 달라지는지 확인한다.

[전체 지도](../../README.md) / [도메인 목록](../../README.md#domains) / [모달리티 목록](../../README.md#modalities)

## 연결 트랙

| 트랙 | 이 분야에서 쓰는 기술 |
| --- | --- |
| [T2 Models & Training](../tracks/T2-models-training.md#study-t2-vision) | 검사 이미지로부터 결함 점수를 내는 영상 모델의 역할을 살펴본다. |
| [T5 Evaluation & Trust](../tracks/T5-evaluation-trust.md#study-t5-reliability) | 임계값과 검사 대상이 달라질 때 누락과 재검이 어떻게 변하는지 측정한다. |

## 원문에서 읽을 부분

- Stanford CS230 2019 가을 학생 프로젝트는 강철 이미지로 학습한 분류기를 플라스틱 이미지에도 적용했다. 1~2쪽에서 원래 검사 대상과 전이 실험의 가정을 비교한다. [CNNs for Bulk Material Defect Detection, PDF 1~2쪽](https://cs230.stanford.edu/projects_fall_2019/reports/26251851.pdf#page=1)
- 대표 표본과 까다로운 표본을 나누어 평가하는 방법은 Stanford MS&E 203 2026 가을 3강의 평가 카드에서 읽을 수 있다. [PDF 2쪽 3번](https://www.msande203.com/assets/lecture-03/eval-workflow-card.pdf#page=2)

## 로드맵 실습 | 불량 누락과 정상 재검 사이의 임계값 고르기

1. 가상 표본 A, B는 실제 불량으로 점수가 0.9, 0.6이다. C, D는 정상으로 0.7, 0.2다. 점수가 임계값 이상이면 재검한다.
2. 임계값 0.8과 0.5를 적용해 재검할 제품을 적는다. 실제 불량이 재검에 들어가지 않은 횟수와 정상이 재검에 들어간 횟수를 각각 센다.

**확인할 결과** 임계값별 검사표. 0.8에서는 불량 누락 1건과 정상 재검 0건, 0.5에서는 각각 0건과 1건이다. 두 비용 중 무엇이 더 큰지에 따라 선택 이유를 적는다.

검사 이미지에서 결함 위치를 표현하는 방법은 [Vision / Image](../modalities/vision.md)에서 연습한다.
