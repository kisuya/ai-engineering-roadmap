# Spatial / Embodied

공간을 다루는 모델에서는 관측값이 어느 좌표계에서 측정됐는지가 중요하다. 카메라에서 같은 지점으로 보이는 물체가 실제로는 서로 다른 거리에 있을 수 있다.

[전체 지도](../../README.md) / [모달리티 목록](../../README.md#modalities) / [도메인 목록](../../README.md#domains)

## 연결 트랙

| 트랙 | 이 분야에서 쓰는 기술 |
| --- | --- |
| [T2 Models & Training](../tracks/T2-models-training.md#study-t2-vision) | 3차원 점이 이미지의 어느 위치에 나타나는지 계산해 시각 모델의 입력을 해석한다. |
| [T4 Applications & Agents](../tracks/T4-applications-agents.md#study-t4-planning) | 위치 관측에 깊이 정보가 빠졌을 때 행동을 정하기 전에 필요한 정보를 찾는다. |

## 원문에서 읽을 부분

Stanford CS231A 2025 봄 2강에서 닮은 삼각형으로 핀홀 카메라의 투영식을 유도한다. 해당 학기 강의계획에서 연결한 슬라이드의 표지 날짜는 2023년 1월이다. [Lecture 2, PDF 11~12쪽의 식 1~2](https://web.stanford.edu/class/cs231a/lectures_2025/lecture2_camera_models.pdf#page=11), [2025 봄 강의계획의 Camera Models](https://web.stanford.edu/class/cs231a/syllabus.html)

## 로드맵 실습 | 같은 픽셀에 투영되는 두 점 찾기

1. 카메라 좌표를 사용하고 주점은 (0,0), 초점거리는 100픽셀로 둔다. 투영식은 u = 100X/Z, v = 100Y/Z다. 점 A는 (1,0,2), B는 (2,0,4)이고 좌표의 단위는 미터다.
2. 두 점의 픽셀 좌표를 구한다. 픽셀 하나만 관측했을 때 두 물체 중 어느 쪽이 가까운지 결정할 수 있는지 설명하고, 추가로 기록할 관측값을 고른다.

**확인할 결과** 좌표계와 단위를 붙인 투영표. 두 점은 모두 (50,0)픽셀에 나타난다. 깊이 Z를 더 기록하면 2m와 4m를 구별할 수 있다.

관측에 따라 행동을 고르고 경로를 평가하는 예는 [Robotics](../domains/robotics.md)에서 이어진다.

<details>
<summary>관련 기술과 더 읽을 자료</summary>

## 기술 개요

- [Control & Dynamics](../topics/TECHNOLOGY_CATALOG.md#tech-control-dynamics): 로봇 등 물리 시스템의 동역학과 제어를 모델링한다.

</details>
