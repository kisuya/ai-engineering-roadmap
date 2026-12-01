# Multimodal

이미지와 설명을 같은 공간의 벡터로 나타내면 서로 어울리는 쌍을 검색할 수 있다. 개체가 비슷하지만 색이나 속성이 틀린 후보를 넣어 정렬 품질을 확인한다.

## 연결 트랙

| 트랙 | 이 분야에서 쓰는 기술 |
| --- | --- |
| [T2 Models & Training](../../tracks/T2-models-training.md#study-t2-vision) | 이미지 인코더와 텍스트 인코더의 출력을 공통 공간에 투영하는 방법을 배운다. |
| [T1 Data & Knowledge](../../tracks/T1-data-knowledge.md#study-t1-search) | 문장을 질의로 삼아 이미지 후보에 순위를 매긴다. |
| [T5 Evaluation & Trust](../../tracks/T5-evaluation-trust.md#study-t5-benchmarks) | 쉬운 오답과 의미가 비슷한 오답에서 각각 검색이 성공하는지 비교한다. |

## 원문에서 읽을 부분

Stanford CME296 2026 봄 4강의 두 투영과 유사도 식을 먼저 본다. 이어 CLIP이 어떤 이미지와 텍스트를 정답 쌍으로 묶어 훈련하는지 읽는다. [Lecture 4, PDF 104~106쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf#page=104), [같은 강의 115~118쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf#page=115)

## 로드맵 실습 | 비슷한 오답 이미지를 더해 검색 시험하기

1. 가상 이미지 A는 빨간 컵, B는 파란 컵, C는 빨간 접시다. “빨간 컵”과의 유사도는 각각 0.82, 0.86, 0.30이고, “빨간 접시”와는 0.36, 0.19, 0.81이다. 점수가 가장 높은 이미지를 고른다.
2. 후보를 A와 C로 제한했다가 B를 추가해 두 질의의 1위 정답 수를 비교한다. 실패한 질의에서 개체 종류와 색 중 어느 조건이 맞지 않는지 적는다.

**확인할 결과** 두 후보 집합의 검색 결과와 실패 설명. 정답 수는 2/2에서 1/2로 바뀐다. 점수는 계산 연습용이며 실제 CLIP의 출력은 아니다.

이미지와 검사 설명을 대조한 뒤 재검할 제품을 고르는 기준은 [Manufacturing](../domains/manufacturing.md)에서 연습한다.

<details>
<summary>관련 기술과 더 읽을 자료</summary>

## 기술 개요

- [Multimodal Models](../../tracks/T2-models-training/T2.4-modality-specific-models.md#tech-multimodal-models): 서로 다른 입력 유형을 표현하고 정렬해 결합한다.
- [Computer-Use Agents](../../tracks/T4-applications-agents/T4.4-advanced-self-improving-agents.md#tech-computer-use): 시각 정보와 UI 관측을 행동으로 연결한다.

## 설명과 실습

- [Vision과 멀티모달 모델](../../tracks/T2-models-training/T2.4-modality-specific-models.md#content-vision-multimodal): 이미지와 언어 등 서로 다른 입력의 표현과 결합을 다룬다.

## 기술별 원문 자료

- Multimodal Models / CME 296 2026 봄 / [Spring 2026 Lecture 4, PDF 55, 66, 72, 79, 104, 116쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf)

</details>
