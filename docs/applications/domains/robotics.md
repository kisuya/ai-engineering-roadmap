# Robotics

로봇이 어떤 행동을 보고했는지와 목표 상태에 도달했는지를 구분한다. 평면 격자의 이동 기록을 이용해 관측, 행동, 종료 조건을 확인한다.

## 연결 트랙

| 트랙 | 이 분야에서 쓰는 기술 |
| --- | --- |
| [T4 Applications & Agents](../../tracks/T4-applications-agents.md#study-t4-planning) | 목표를 중간 행동으로 나누고 이동할 수 없는 상태를 처리한다. |
| [T5 Evaluation & Trust](../../tracks/T5-evaluation-trust.md#study-t5-agent-eval) | 동일한 초기 상태에서 목표 도달과 경로 준수를 각각 채점한다. |

## 원문에서 읽을 부분

Stanford CS223A 2026 겨울의 공개 학습 목표에서 모델링과 제어의 범위를 볼 수 있다. CS329Z 2026 가을 13강은 평가에 필요한 과업, 초기 환경과 성공 판정을 설명한다. [CS223A Expected Learning Outcomes](https://cs.stanford.edu/group/manips/teaching/cs223a/), [CS329Z Lecture 13, PDF 34~37쪽](https://web.stanford.edu/class/cs329z/slides/lecture13.pdf#page=34)

## 로드맵 실습 | 격자 이동 기록에서 완료 판정하기

1. 종이에 (0,0)에서 (2,0)까지의 격자를 그린다. (1,0)은 통과할 수 없고, 한 번에 상하좌우로 한 칸만 움직일 수 있다.
2. 기록 A는 (0,0), (0,1), (1,1), (2,1), (2,0)이다. 기록 B는 (0,0), (1,0), (2,0)이다. 두 기록이 모두 “도착”이라고 답했을 때 마지막 좌표와 전체 경로를 각각 검사한다.

**확인할 결과** 두 경로의 판정표. A만 두 조건을 모두 통과하고 B는 두 번째 좌표에서 탈락한다. 종이 격자에서는 실제 로봇의 동역학과 센서 오차를 측정하지 않는다.

센서의 관측 위치를 좌표계로 표현하는 방법은 [Spatial / Embodied](../modalities/spatial.md)에서 이어진다.

<a id="area-d-robotics"></a>

## 추가 선수지식

- [Numerical Methods & Differential Equations](../../foundations/F1-ai-computational/F1.4-numerical-methods.md#tech-numerical-methods): 연속 과정과 수치 오차를 계산한다.

<a id="tech-control-dynamics"></a>

### Control & Dynamics

로봇 등 물리 시스템의 동역학과 제어를 모델링한다.

**학습 자료** [Stanford CS223A의 모델링과 제어 학습 목표](#원문에서-읽을-부분)

이 강의의 상세 자료는 수강생용 Canvas에서 제공한다.

<details>
<summary>연결되는 구현과 권장 학습 순서</summary>

**다른 활용 분야**: [T2 Models & Training](../../tracks/T2-models-training.md#area-t2), [T4 Applications & Agents](../../tracks/T4-applications-agents.md#area-t4)

**적용 태그**: [Spatial / Embodied](../modalities/spatial.md), [Robotics](robotics.md)

</details>

**로드맵 연습** 간단한 시스템의 상태 방정식과 제어기를 시뮬레이션한다.

**결과물** 제어 시뮬레이션과 안정성 분석

<details>
<summary>관련 기술과 더 읽을 자료</summary>

## Stanford 참고 강의

- [CS 329A Self Improving AI Agents](../../resources/courses/README.md#offering-stanford-cs329a-2025-autumn) / 2025 가을 / [강의계획](https://cs329a.stanford.edu/)

  Course Overview 2~3문단에서 STEM 연구 보조, 로봇과 코딩을 응용 사례로 든다. 프로젝트 주제는 학생이 정한다.

</details>
