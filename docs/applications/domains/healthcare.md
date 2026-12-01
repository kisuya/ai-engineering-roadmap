# Healthcare

전자의무기록에는 한 사람의 여러 방문과 여러 시점의 메모가 함께 들어 있다. 업무 시점에 실제로 볼 수 있었던 필드만 골라 평가용 입력을 구성한다.

## 연결 트랙

| 트랙 | 이 분야에서 쓰는 기술 |
| --- | --- |
| [T1 Data & Knowledge](../../tracks/T1-data-knowledge.md#study-t1-quality) | 환자, 방문, 기록 시각을 구분하고 분할 간 중복을 찾는다. |
| [T5 Evaluation & Trust](../../tracks/T5-evaluation-trust.md#study-t5-benchmarks) | 같은 사람의 기록이나 미래 정보가 평가에 섞이는지 점검한다. |

## 원문에서 읽을 부분

Stanford BIODS 220 / CS271 2021 가을 6강에서 한 환자의 기록에 메모와 검사 결과가 어떻게 시간순으로 쌓이는지 본다. 아래 접수 기록은 연습용으로 만든 데이터다. [Lecture 6, PDF 46~51쪽](https://web.stanford.edu/class/archive/biods/biods220/biods220.1222/lectures/lecture6.pdf#page=46), [2021 가을 강의계획의 Lecture 6](https://web.stanford.edu/class/archive/biods/biods220/biods220.1222/syllabus.html)

## 로드맵 실습 | 접수 시점에 쓸 수 있는 기록만 남기기

1. 가상 환자 P1의 방문 V1은 09:00 접수, 09:10 메모, 11:00 종료다. 09:05에 접수 누락을 확인한다면 세 기록 중 그때 알 수 있는 것에 표시한다.
2. 표본은 P1의 V1과 V2, P2의 V3이다. P1의 V1은 개발용, V2는 평가용으로 나눈 초안에서 누가 겹치는지 찾는다. 새로운 환자에 대한 평가가 되도록 다시 나눈다.

**확인할 결과** 필드별 사용 가능 시각과 환자별 분할표. 09:05 입력에는 접수만 남고, P1의 두 방문은 같은 쪽에 있어야 한다.

진료 메모를 텍스트 입력으로 다룰 때는 [Language / NLP](../modalities/language.md)에서 입력의 단위와 길이를 살펴본다.

<a id="area-d-healthcare"></a>

## 추가 선수지식

<a id="tech-clinical-context"></a>

### Clinical Domain Reasoning

의료 적용의 임상 맥락과 작업상의 제약을 이해한다.

**학습 자료** [환자와 시점별 임상 기록을 읽는 방법](#원문에서-읽을-부분)

<details>
<summary>연결되는 구현과 권장 학습 순서</summary>

**다른 활용 분야**: [T6 AI Product & Transformation](../../tracks/T6-product-transformation.md#area-t6)

**적용 태그**: [Healthcare](healthcare.md)

</details>

**로드맵 연습** 전문가와 함께 임상 워크플로와 오류 비용을 명세한다.

**결과물** 도메인 전문가 검토를 받은 작업 명세
