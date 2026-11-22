# Speech / Audio

음성 인식 결과를 평가하려면 기준 전사와 인식 전사를 단어 단위로 맞춰야 한다. 같은 오류율이라도 빠진 단어가 무엇인지에 따라 업무 결과가 달라진다.

[전체 지도](../../README.md) / [모달리티 목록](../../README.md#modalities) / [도메인 목록](../../README.md#domains)

## 연결 트랙

| 트랙 | 이 분야에서 쓰는 기술 |
| --- | --- |
| [T2 Models & Training](../tracks/T2-models-training.md#step-4) | [Speech & Audio Models](../topics/TECHNOLOGY_CATALOG.md#tech-speech-models)에서 시간 순서가 있는 음성 입력을 어떻게 표현하는지 살펴본다. |
| [T5 Evaluation & Trust](../tracks/T5-evaluation-trust.md#study-t5-validity) | 단어 오류율과 사용자 요청의 의미가 보존됐는지를 각각 평가한다. |

## 원문에서 읽을 부분

Stanford CS224S 2024 봄 7강에서 기준 전사와 인식 결과를 정렬하고 대치, 삭제, 삽입을 세는 법을 본다. [Lecture 7, PDF 19~20쪽 Word error rate](https://web.stanford.edu/class/cs224s/semesters/2024-spring/lecture-slides/224s.24.lec7.pdf#page=19)

## 로드맵 실습 | 단어 오류율이 같은 전사 두 개 비교하기

1. 기준 전사는 `please send the blue file`이다. 결과 A는 `please send the red file`, B는 `please send blue file`이다. 기준 단어 아래에 각 결과를 맞춰 쓰고 대치, 삭제, 삽입을 표시한다.
2. 단어 오류율 WER은 세 오류 수의 합을 기준 단어 수로 나눈 값이다. 두 값을 계산한 뒤 색이 다른 파일을 구분해야 하는 업무에서 어느 결과를 다시 확인할지 고른다.

**확인할 결과** 단어 정렬표와 재확인 사유. A는 대치 한 번, B는 삭제 한 번으로 각각 1/5 = 20%다. 파일 선택에 필요한 색을 바꾼 전사는 A다. 실습 입력은 문자로 제공한다.

전사 오류가 예외 처리와 사람의 검토 시간에 미치는 영향은 [Enterprise AI / AX](../domains/enterprise-ai.md)의 업무 흐름과 연결된다.

<details>
<summary>관련 기술과 더 읽을 자료</summary>

## 기술 개요

- [Speech & Audio Models](../topics/TECHNOLOGY_CATALOG.md#tech-speech-models): 음성과 오디오의 시간적 구조를 모델링한다.

</details>
