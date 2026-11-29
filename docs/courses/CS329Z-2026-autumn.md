# CS329Z Engineering AI Agents (2026년 가을)

이메일을 검색하고 도구를 호출하는 에이전트를 직접 만든 뒤, 다른 에이전트의 능력을 시험할 과제를 설계한다. 두 과제와 병행하는 학기 프로젝트에서는 주제를 직접 정하고 어떤 조건에서 시스템이 성공하거나 실패하는지 검증한다.

[주차별 강의](#schedule) / [HW1 에이전트 구현](#hw1) / [HW2 평가 과제 설계](#hw2) / [학기 프로젝트](#project)

<a id="module-agent-entry"></a>
<a id="prerequisites"></a>

**선수지식**은 CS224N, CS224U, CS224V, CS336 중 한 과목을 이수했거나 그에 준하는 자연어 처리(NLP) 배경이다. 과제 환경은 HW1에서 Python 3.11 이상과 uv를 쓰고, HW2에서 Docker와 Harbor를 사용한다. [공식 수강 안내](https://cs329z.stanford.edu/logistics.html#logistics)

<a id="이-안내를-사용하는-방법"></a>
<a id="schedule"></a>

## 주차별 강의와 제출 일정

연결된 강의 제목은 슬라이드나 영상으로 열린다. 자료 공개 여부는 11월 29일 기준이며, 마감일은 Stanford 현지 날짜다. [강의 일정과 읽을 자료](https://cs329z.stanford.edu/#schedule), [공식 마감표](https://cs329z.stanford.edu/#deadlines)

| 주차 | 강의 | 과제와 동료 검토 | [학기 프로젝트](#project) |
| --- | --- | --- | --- |
| 1주 | 9/23 [에이전트의 구성과 워크플로](https://web.stanford.edu/class/cs329z/slides/lecture01.pdf) | | |
| 2주 | <a id="module-agent-app"></a><a id="week-2"></a>9/28 [LLM의 추론과 문맥 구성](https://web.stanford.edu/class/cs329z/slides/lecture02.pdf)<br>9/30 [검색, 재순위화와 RAG](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf) | | 9/30 수업에서 프로젝트 소개 |
| 3주 | <a id="week-3"></a>10/5 [도구와 함수 호출](https://web.stanford.edu/class/cs329z/slides/lecture04.pdf)<br>10/7 [DSPy와 LangGraph로 실행 흐름 구성하기](https://web.stanford.edu/class/cs329z/slides/lecture05.pdf) | 10/5 [HW1 시작](#hw1) | 10/9 제안서 제출 |
| 4주 | <a id="module-agent-knowledge"></a><a id="week-4"></a>10/12 [에이전트 설계 패턴](https://web.stanford.edu/class/cs329z/slides/lecture06.pdf)<br>10/14 [메모리의 종류와 구조](https://web.stanford.edu/class/cs329z/slides/lecture07.pdf) | | |
| 5주 | <a id="week-5"></a>10/19 [여러 에이전트의 협업](https://web.stanford.edu/class/cs329z/slides/lecture08.pdf)<br>10/21 [프롬프트와 가중치 최적화](https://web.stanford.edu/class/cs329z/slides/lecture09.pdf) | | |
| 6주 | 10/26 [터미널 과업 평가와 Terminal-Bench](https://web.stanford.edu/class/cs329z/slides/lecture10.pdf)<br>10/28 [실행 기록, 시연과 피드백 데이터](https://web.stanford.edu/class/cs329z/slides/lecture11.pdf) | 10/30 HW1 제출<br>11/1 [HW2 시작](#hw2) | |
| 7주 | <a id="week-7"></a>11/2 [평가 데이터 선별과 품질](https://web.stanford.edu/class/cs329z/slides/lecture12.pdf)<br>11/4 [평가 과업, 환경, 종료 조건과 채점 설계](https://web.stanford.edu/class/cs329z/slides/lecture13.pdf) | | 11/6 중간 데모 영상과 보고서 제출 |
| 8주 | <a id="week-8"></a>11/9 [Andrew Ng와의 대담 영상](https://youtu.be/aDHf1r6ZZRA)<br>11/11 [LLM을 이용한 채점과 평가 인프라](https://web.stanford.edu/class/cs329z/slides/lecture15.pdf) | 11/13 [논문 발표 영상 제출](https://web.stanford.edu/class/cs329z/assignments/paper_video.pdf) | |
| 9주 | <a id="week-9"></a>11/16 SWE-bench 초청 강연 (일정에 슬라이드나 영상 링크 없음)<br>11/18 [에이전트의 권한과 안전장치](https://web.stanford.edu/class/cs329z/slides/lecture17.pdf) | | |
| 10주 | 11/23, 11/25 추수감사절 휴강 | 11/23 HW2 평가 과제 제출 | |
| 11주 | <a id="week-11"></a>11/30 코딩 에이전트, 12/2 개인 에이전트 [강의 예정](https://cs329z.stanford.edu/#schedule) | 11/30 논문 영상 2편 검토<br>12/2 HW2 동료 과제 3개 검토 | |
| 기말 | 정규 강의 종료 | | 12/9 최종 시연<br>12/11 최종 보고서 제출 |

<a id="module-agent-harness"></a>
<a id="hw1"></a>

## HW1. 이메일을 검색하고 도구를 쓰는 에이전트 구현

1. 이메일의 우선순위를 분류하고 하루치 요약을 만든다. BM25 검색기를 직접 작성하고, 여러 이메일에서 단서를 찾아야 하는 질문에 답한다.
2. 검색 기능을 도구로 등록하고 모델이 다음 행동을 고르는 루프를 구현한다. 가상 기업 Cardinal Energy의 문서 검색, 터미널, 장기 메모리를 연결하고 사람의 승인이 필요한 동작을 처리한다.
3. 모의 사용자의 대화 기록에서 에이전트가 내린 결정을 확인한다. 코드와 실행 기록, 직접 사용하며 관찰한 내용(`field_notes.pdf`), 설계 선택을 설명한 메모(`design_memo.pdf`)를 제출한다.

기본 테스트는 모델 호출 없이 실행한다. 실제 모델로 평가할 때는 API 키와 호출 비용이 필요하다. [HW1 과제 원문 4~7절](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf), [시작 코드, 이메일 데이터와 테스트](https://github.com/cs329z/assignment1-harness/tree/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3)

<a id="module-agent-assurance"></a>
<a id="hw2"></a>

## HW2. 에이전트의 능력을 판별할 평가 과제 만들기

1. Harbor에서 기존 평가 과제를 실행해 문제 설명, Docker 환경, 채점기가 어떻게 맞물리는지 살펴본다.
2. 측정할 능력 하나를 고르고 에이전트가 여러 차례 행동해야 풀 수 있는 과제를 만든다. 기준 풀이가 만점을 받는지 확인한 뒤, 지정된 mini-SWE-agent로 같은 과제를 독립적으로 다섯 번 실행한다.
3. 11월 23일에 과제 저장소를 제출한다. 여기에는 기초 문항 답안, 기준 풀이와 다섯 번의 실행 기록, 성공과 실패를 분석한 한 쪽 보고서가 들어간다. 12월 2일에는 동료 과제 세 개의 문제와 채점 방식, 실행 기록을 검토해 별도 PDF를 제출한다.

[HW2 과제 원문 2~5절](https://github.com/cs329z/assignment2-evals/blob/3a649d8da0dc6cb0422e6ce7ce7068c3b98be1db/cs329z_assignment2_evaluation.pdf), [시작 코드, 예제 과제와 보고서 양식](https://github.com/cs329z/assignment2-evals/tree/3a649d8da0dc6cb0422e6ce7ce7068c3b98be1db)

<a id="module-agent-capstone"></a>
<a id="completion"></a>
<a id="project"></a>

## 학기 프로젝트. 자유 주제로 에이전트 설계와 평가

혼자 또는 최대 세 명이 한 팀을 이룬다. 새 에이전트를 설계하거나 기존 에이전트가 실패하는 조건을 연구할 수 있다. 초반에 평가할 과업, 데이터 출처, 성공 기준을 정하고 비교 기준(baseline)과 실제 결과를 대조한다. [프로젝트 지침과 평가 기준](https://cs329z.stanford.edu/project.html)

| 제출일 | 제출물과 확인할 내용 | 전체 성적 비중 |
| --- | --- | --- |
| 10/9 | **제안서 1~2쪽.** 누구의 어떤 문제를 다룰지, 기존 접근과 무엇이 다르며 어떻게 평가할지 제안한다. | 5% |
| 11/6 | **중간 보고서 3~4쪽과 데모 영상.** 작동하는 프로토타입을 녹화한다. 환경, 데이터, 방법과 진행 상황을 적고 실행 안내가 있는 코드 저장소를 함께 낸다. | 보고서 5%, 데모 5% |
| 12/9 | **최종 시연.** Demo Day에서 시스템을 실시간으로 시연한다. | 10% |
| 12/11 | **최종 보고서 8쪽과 코드.** 비교 실험, 실패 사례와 한계를 설명한다. 다른 사람이 예제 한 건을 실행하고 평가를 재현할 수 있도록 README를 작성한다. | 15% |

프로젝트는 전체 성적의 40%다. 나머지는 HW1과 HW2(15%), 각 과제 후 설계 선택을 설명하는 10분 개인 퀴즈(15%), 논문 발표 영상(10%), 동료 검토(20%)다. [공식 성적 구성](https://cs329z.stanford.edu/logistics.html#coursework)

<a id="finish-p4"></a>

## 선택 실습. 문서 도우미

로드맵에서 제공하는 짧은 실습이다. Python 표준 라이브러리와 모의 API로 유효한 문서를 고르고, 답변에 붙은 인용이 맞는지 검사한다. 외부 API 키 없이 실행할 수 있다. [문서 도우미 실습과 시작 코드](../labs/document_qa/README.md)

[T4 Applications & Agents](../tracks/T4-applications-agents.md) / [CS329Z 강의 원문과 주제별 자료](README.md#offering-stanford-cs329z-2026-autumn)
