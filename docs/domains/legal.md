# Legal

문서에 붙은 인용이 실제로 답의 문장을 뒷받침하는지 확인한다. 비슷한 문구를 찾은 뒤에도 문서 버전, 적용 대상과 예외를 읽어야 한다.

[전체 지도](../../README.md) / [도메인 목록](../../README.md#domains) / [모달리티 목록](../../README.md#modalities)

## 연결 트랙

| 트랙 | 이 분야에서 쓰는 기술 |
| --- | --- |
| [T1 Data & Knowledge](../tracks/T1-data-knowledge.md#study-t1-search) | 기준일과 대상에 맞는 문서 버전과 원문 단락을 찾는다. |
| [T4 Applications & Agents](../tracks/T4-applications-agents.md#study-t4-rag) | 답변의 각 주장을 인용 문장에 연결한다. |
| [T5 Evaluation & Trust](../tracks/T5-evaluation-trust.md#study-t5-validity) | 출처가 존재하는지와 해당 주장을 뒷받침하는지를 따로 확인한다. |

## 원문에서 읽을 부분

Stanford Law School의 공개 자율학습 과정은 출처의 존재, 주장과의 일치, 인용 위치, 현재 효력, 적용 범위, 누락을 나누어 점검한다. 아래는 가상 계약 문구로 원문 대조만 연습하는 과제다. [Harvey AI at SLS, Module 5의 The verification ladder](https://ailearninghub.law.stanford.edu/harvey-ai-at-sls/legal-research/)

## 로드맵 실습 | 인용한 계약 문구로 답 검토하기

1. 연습용 계약 A 1판 4항은 “변경 요청은 7일 이내”, 2판 4항은 “변경 요청은 5일 이내. 긴급 요청은 별도 합의”라고 적혀 있다. 검토 대상은 2판의 일반 요청이다.
2. 답 ① “7일”은 1판을 인용했고, 답 ② “긴급 요청도 모두 5일”은 2판을 인용했다. 각 답에서 잘못된 버전이나 빠뜨린 예외에 밑줄을 긋고 일반 요청에 대한 답을 다시 쓴다.

**확인할 결과** 주장, 문서 버전, 인용 문장, 판정이 있는 대조표. 일반 요청은 2판 4항에서 5일을 확인할 수 있고 긴급 요청의 기한은 별도 합의가 필요하다.

조항을 검색하고 답과 연결하는 기술은 [Language / NLP](../modalities/language.md)의 관련 자료에서 더 볼 수 있다.
