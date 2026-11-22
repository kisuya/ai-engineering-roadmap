# Education

성인 직무 교육에서 AI가 돌려준 피드백이 다음 시도에 도움이 되는지 살펴본다. 답안에 실제로 보이는 오류, 피드백이 짚은 근거, 학습자가 혼자 수정한 결과를 각각 본다.

[전체 지도](../../README.md) / [도메인 목록](../../README.md#domains) / [모달리티 목록](../../README.md#modalities)

## 연결 트랙

| 트랙 | 이 분야에서 쓰는 기술 |
| --- | --- |
| [T5 Evaluation & Trust](../tracks/T5-evaluation-trust.md#study-t5-judging) | 루브릭을 고정하고 피드백의 근거와 교정 가능성을 채점한다. |
| [T6 AI Product & Transformation](../tracks/T6-product-transformation.md#study-t6-product-eval) | 학습자가 피드백을 읽은 뒤 새로운 과업을 수행하는지 평가한다. |

## 원문에서 읽을 부분

Stanford Teaching Commons의 대학 교육 가이드는 과제 기준과 예시를 제공하고 생성된 피드백을 검토하는 방법을 설명한다. 채점표 작성은 MS&E 203 2026 가을 평가 카드의 첫 두 항목을 참고한다. [Integrating AI into assignments, Leverage formative feedback](https://teachingcommons.stanford.edu/teaching-guides/artificial-intelligence-teaching-guide/integrating-ai-assignments), [Eval Workflow Card, PDF 1쪽](https://www.msande203.com/assets/lecture-03/eval-workflow-card.pdf#page=1)

## 로드맵 실습 | 피드백을 읽고 혼자 다시 집계하기

1. 직원 교육 과제는 중복 주문을 빼고 매출을 합산하는 일이다. 주문 ID와 금액이 (A, 10), (A, 10), (B, 20)일 때 학습자는 40이라고 답했다. 피드백 ① “다시 확인하세요”와 ② “같은 주문 ID가 두 줄에 있습니다. 주문별로 한 번만 합산해 보세요”를 비교한다.
2. 각 피드백이 오류 근거를 짚었는지, 다음 행동을 알려줬는지 한 항목당 1점으로 채점한다. 이어서 새 주문 (C, 12), (D, 15), (D, 15)를 힌트 없이 집계한다.

**확인할 결과** 피드백별 2점 척도와 독립 과제 답안. 새 주문 합계는 27이다. 피드백 점수와 학습자의 답안은 서로 다른 결과로 기록한다.

텍스트 과제와 피드백을 모델 입력으로 표현하는 기초는 [Language / NLP](../modalities/language.md)에서 다룬다.
