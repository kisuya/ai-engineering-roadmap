# 내부 관리

학습자가 읽는 입구는 [전체 지도](../README.md)다. 분야별 상세와 커리큘럼, 학습 안내는 `docs/`에 모으고 이 폴더에는 기준 데이터와 검증 근거, 생성 도구와 운영 문서를 둔다.

README와 docs의 독자는 실제로 공부할 학습자다. 전체 지도, 분야별 기술, 학습 과정, 주제별 설명과 실습의 순서로 탐색한다. 과정 편성 방법과 교안 작성 양식, 작성 상태와 조사 및 제작의 남은 작업은 이 폴더에서 관리한다. 학습자 안내에 제작 상태를 반복하지 않고, 아직 제공하지 않는 자료와 코드, 원 강의와 다른 실습 조건처럼 공부에 필요한 한계는 해당 위치에 알린다. [주제별 제작 상태와 보완 목록](INSTRUCTOR_GUIDE.md#content-review)은 강사용 안내에서 확인한다.

| 용도 | 위치 |
| --- | --- |
| 기준 데이터와 출처 및 근거 | `internal/data/`, [데이터 모델](DATA_MODEL.md) |
| 조사 결과와 판정 위치 | [조사 보고서](reports/RESEARCH_REPORT.md), [강의별 자료](reports/course-inventory/ANCHOR_INVENTORY.md), [판정 장부](reports/coverage-analysis/EVIDENCE_LEDGER.md), [출처 등록부](reports/SOURCES.md) |
| 강사 진행과 평가 | [강사용 안내](INSTRUCTOR_GUIDE.md) |
| 교육 내용과 배치 | [주제별 교육 콘텐츠](../docs/topics/README.md), [교육별 편성](../docs/pathways/README.md), [콘텐츠 작성 틀](INSTRUCTOR_GUIDE.md#content-template) |
| 다섯 파트의 입구 | [F](../README.md#foundations), [T](../README.md#tracks), [Q](../README.md#quality), [도메인](../README.md#domains), [모달리티](../README.md#modalities). 개별 항목에서 상세 페이지로 바로 연결 |
| 트랙별 상세와 과정 | `docs/tracks/`의 여섯 페이지, `docs/pathways/`의 네 역할별 과정 |
| 학습자용 강의 안내와 Syllabus | [강의별 공통 안내](../docs/courses/README.md). 자료 학기, 교수자와 선수지식, 과제 및 평가, 연결된 학습 주제와 원문 위치 |
| 변경 이유와 보관 이력 | [결정 기록](DECISIONS.md), [변경 이력](CHANGELOG.md), [보관 기준](history/README.md) |

## 문서 생성과 검사

저장소를 처음 내려받은 환경에서는 최상위에서 가상환경과 검사에 필요한 패키지를 준비한다. 원문 보관 압축 파일과 기존 캐시 없이도 아래 검사를 실행할 수 있다.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r internal/requirements.txt
```

문서 생성과 검사는 같은 위치에서 실행한다.

```sh
.venv/bin/python internal/scripts/build_reports.py
.venv/bin/python internal/scripts/validate.py
.venv/bin/python -m unittest discover -s internal/tests
.venv/bin/python internal/scripts/build_reports.py --check
```

생성 문서는 직접 고치지 않고 기준 데이터와 생성기에서 수정한다. 데이터 형식은 `internal/schemas/entities.schema.json`, 파일별 데이터 목록은 `internal/schemas/catalog.json`에서 관리한다.

## 프로젝트 설계

AI Education Roadmap은 전문가의 지식과 실제 강의 경험을 검증 가능한 교육 자산으로 전환하고, 다른 강사와 교육기관이 반복해서 제공할 수 있도록 하는 내부 교육 생산 및 품질관리 시스템이다. 대표가 본업을 유지하며 부업으로 운영한다는 조건을 따른다. 대표의 설명과 현장 대응이 필요한 부분을 자료와 검증 절차로 축적해 다른 강사가 독립적으로 수행할 수 있게 한다.

기술 지도와 교육 방법론은 이 생산 체계의 기반이다. 현재 대상은 성인의 업무와 개발, 전공 및 연구 교육이며 중고등학생 교육은 제외한다. 우선 F2 Modern Software Engineering과 T4 Applications & Agents의 과정을 구체화한다. [README](../README.md)는 전체 영역과 내용, 서로 이어지는 관계를 설명하는 구조도이고 [커리큘럼 구성](../docs/CURRICULUM.md)은 과정의 편성과 모듈 조합을 다룬다. 내부 목적과 제작 절차는 이 문서에서 관리한다.

대학 강의와 과제, 논문, 공식 문서와 실습 예제는 교육 내용을 이해하고 보강하는 자료다. Stanford 강의는 그중 첫 조사 사례이며 전체 분류나 학습 순서를 결정하는 기준이 아니다. 자료를 다른 기관이나 형식으로 바꾸더라도 기술 지도와 교육 목표는 유지할 수 있어야 한다. 참고 자료의 검토 이력은 [조사 보고서](reports/RESEARCH_REPORT.md)에 둔다.

## 교육 내용의 구성과 재사용

검토한 Stanford 13개 강의의 학기별 자료를 39개 교육 단위로 묶었다. 현재 자료가 연결된 기술 95개와 공개 근거를 갖춘 판정 157건을 배치하고, 예정 주제 1건은 별도로 남겼다. 같은 강의의 일부가 여러 분야와 교육에 사용될 수 있다. 예를 들어 CS336의 데이터 과제, 모델 훈련과 시스템 과제는 T1, T2, T3의 해당 단위에서 선택한다.

각 단위에는 목표와 핵심 설명, 선수지식 참조, 실습과 평가 산출물, 원문에서 확인한 범위와 보강할 내용을 둔다. RAG, Harness, 메모리와 Judge 평가의 네 단위에는 합성 입력과 확인 과정을 추가했다. 33개는 구성 초안, 4개는 사례 초안이며 양자화 및 컴파일러와 다중 agent 및 agent 최적화의 두 단위는 소개 자료를 연결한 목차다. 이는 실행 코드와 전체 강의안, 실제 수업 검증을 끝낸 과정 목록이 아니다.

기준 내용은 `internal/data/education/content_units.json`에 한 번 저장하고 [교육 콘텐츠](../docs/topics/README.md)로 생성한다. 분야별 기술 카드, 네 역할의 편성과 Agent Engineer의 기존 여섯 모듈에서 같은 본문으로 연결한다. 교육의 배치와 부분 선택은 설계 제안이며 분류, 실제 기술 선수관계나 대학의 공식 선수과목을 바꾸지 않는다. API 활용에는 필요한 원리를 선택하고 모델 사전훈련 구현을 공통 진입 조건으로 추가하지 않는다.

본문의 설명과 자체 실습은 강의 원문에서 확인한 요구와 구분한다. 자료 표에는 학기와 원문 위치, 깊이와 필수 및 선택 상태를 보존하고 예정 내용은 분리한다. 새 실습의 난도를 참고 강의의 교육 깊이로 환산하지 않는다. 미배치 기술은 추가 자료와 콘텐츠가 필요한 범위로 남긴다. F2와 T4 과정의 제작을 우선하며 이 분류를 모두 채울 때까지 과정 제작을 미루지 않는다.

표현 참고로 [AI Engineer Roadmap](https://github.com/amitshekhariitbhu/ai-engineer-roadmap)과 연결된 [RAG 해설](https://outcomeschool.com/blog/retrieval-augmented-generation-rag), [메모리 해설](https://outcomeschool.com/blog/ai-agent-memory)을 2026-11-15에 읽었다. 주제에서 독립적인 설명 본문으로 이어지는 탐색 방식만 참고했다. 해당 사이트의 순서나 기술 주장을 검증된 강의 커버리지의 근거로 등록하지 않았다.

Syllabus에서 도출한 학습 목차는 `internal/data/education/study_steps.json`에서 관리한다. 여섯 트랙과 두 기반에 53개 Step과 224개 세부 주제를 두고 개별 분야 문서에서 공부할 내용을 먼저 보여준다. 각 주제는 기존 기술과 설명 및 실습, 같은 학기의 Syllabus 근거로 이어진다. 이 목차는 자료의 내용을 학습 항목으로 재구성한 설계이며 기존 구현 과제의 검증 범위나 학습자 성취를 늘리지 않는다.

## 시스템의 여섯 역할

| 역할 | 산출물과 책임 |
| --- | --- |
| Knowledge Architecture | 기술과 역량, 의존관계와 선수지식, 교육 깊이와 참고 자료를 구조화 |
| Curriculum Architect | 대상과 현재 역량, 목표와 교육시간, 직무 및 도메인에 맞춘 과정 명세와 편성 |
| Content Factory | 강의자료와 교안, 실습 코드 및 환경, 과제와 평가자료의 제작과 갱신 |
| Learning Feedback | 실제 질문과 이해 부족, 실습 실패와 평가 결과를 수정 및 재검증에 연결 |
| Instructor Enablement | 온보딩, 진행 시나리오, 핵심 설명과 실습 대응, 평가와 현장 운영을 다른 강사에게 이전 |
| Education Packaging | 기관용 과정 소개와 syllabus, 강사 요건, 실습 및 평가 패키지와 운영안, 기본 사용 조건 |

지식 구조와 과정 설계가 제작의 기반이 되고, 콘텐츠와 피드백, 강사 수행 체계가 실제 제공 품질을 만든다. 기관 공급용 패키지는 이 자산을 외부에서 재사용할 수 있는 형태로 묶는다. 각 역할은 목표이며 현재 구현 완료된 기능 목록이 아니다. 기존 기술과 검증 ID는 유지하고 대학의 강의 편성에 맞춰 기술을 복제하거나 트랙을 늘리지 않는다.

## 운영 조건과 우선순위

본업과 병행할 수 있도록 Codex와 기존 도구를 사용하는 작은 내부 제작 체계부터 갖춘다. 대표 과정 하나의 제작, 수업과 수정, 강사 이전을 실제로 수행하며 필요한 기능을 늘린다. Stanford 전수조사나 모든 역할의 코스 설계를 먼저 끝내는 순서로 만들지 않는다.

| 구분 | 현재 범위 |
| --- | --- |
| 우선 과정 | F2의 AI 도구를 활용한 소프트웨어 개발, T4의 AI 앱 및 agent 구현 |
| 핵심 기능 | 기술과 역량 지도, 대상과 시간에 맞춘 편성, 콘텐츠 제작, 근거 및 실습 검증, Instructor Kit, 피드백과 버전 관리 |
| 후속 기능 | 제안서 자동화, 학습 분석, 기관 공급에 필요한 사용권과 강사 품질관리의 고도화 |
| 당장 구축하지 않을 기능 | LMS, 수강생 계정과 진도 포털, 강사 매칭, 영업 관리, 모집과 회계 및 정산 |

F0와 P1~P5는 선수 진단과 목표 및 평가를 정하는 공통 자산으로 둔다. 별도의 보편 교육 사업을 확장하거나 새로운 전체 성취 체계를 정교화하는 일이 대표 과정의 완성을 막지 않게 한다. 교육기관용 패키지와 기본 사용 조건은 다루되 일반 회사 운영 시스템으로 범위를 넓히지 않는다.

## 과정 하나의 제작 결과와 검증

12~24시간 과정이나 16시간 과정은 시간 조건을 넣어 편성하는 예시다. 이 문서는 특정 시간과 과목의 제작을 새로 확정하지 않는다. 실제 제작을 요청받으면 다음 산출물을 한 과정의 동일한 버전으로 묶는다.

| 산출물 | 필요한 내용과 확인 |
| --- | --- |
| Course Specification | 대상과 진입 수준, 목표 수행, 교육시간과 시간표, 선수지식 |
| Instructor Guide | 진행 시나리오, 핵심 설명과 질문, 시간 조정, 실습 오류 대응과 평가 지침 |
| Lecture Materials | 목표와 연결된 슬라이드와 사례, 교안과 출처 |
| Hands-on Labs | 실행 가능한 코드와 환경, 시작 및 완료 상태, 검증 방법과 예상 오류 |
| Assessment | 과제와 행동 루브릭, 통과 및 보충 기준, 독립 수행과 필요한 증거 |
| Delivery Package | 기관용 과정 소개, syllabus와 강사 요건, 준비 및 운영안, 자료의 사용 조건 |

생성한 자료는 목표와의 정합성, 출처와 권리, 기술적 정확성을 검토한다. 실습은 지정 환경에서 실제 실행하고 정상 및 실패 조건을 확인한다. 전문가가 검토한 뒤 대표의 수업에서 과제와 시간, 질문과 실패를 관측한다. 이후 다른 강사가 별도로 준비하고 수행한 결과를 확인한다. 문서 생성과 자동 검사, 실습 실행, 전문가 검토와 현장 검증을 각각 기록한다.

현재 자산은 기술과 역량 지도, 강의 근거, 모듈 안내와 교수학습 예시 및 문서 생성 규칙이다. F0의 성인 보충 수업안과 Agent Engineer의 여섯 모듈 안내가 있으며, F2 또는 T4의 12~24시간 전체 패키지와 실습 실행, 전문가 및 현장 검증을 완료한 상태는 아니다.

## 강사 이전과 개선의 순환

다음 흐름은 설계 목표다. 대표의 실제 경험을 기록하고 버전이 정해진 자료로 재사용하는 것이 핵심이다.

```mermaid
flowchart LR
    Input[기술 변화와 현업 요구, 강의 경험] --> Map[기술과 역량 지도]
    Map --> Design[대상과 시간에 맞춘 과정 설계]
    Design --> Content[강의와 실습, 평가 및 강사 자료]
    Content --> Review[실습 실행과 전문가 검토]
    Review --> Founder[대표 직접 강의]
    Founder --> Partner[파트너 강사의 독립 수행]
    Partner --> Supply[기관 반복 공급]
    Founder --> Feedback[질문, 실패와 평가, 개입 기록]
    Partner --> Feedback
    Supply --> Feedback
    Feedback --> Revision[원인 분석과 수정, 재검증 및 버전 갱신]
    Revision --> Map
    Revision --> Design
    Revision --> Content
```

Instructor Kit에는 강사의 선수역량과 준비 절차, 진행 순서와 핵심 설명, 실습 환경과 정상 결과, 자주 생기는 오류와 복구, 평가 예시와 기준을 둔다. 강사가 자체 판단할 범위와 대표에게 확인할 조건도 정한다. 대표의 설명을 받아야만 진행할 수 있는 지점을 다음 개정에서 보완한다.

피드백에는 과정과 콘텐츠 버전, 환경과 진행자, 발생 지점, 질문 또는 실패, 학습 및 운영에 미친 영향, 대응과 대표의 개입, 개선안을 남긴다. 수정한 자료와 재검증 결과를 연결한다. 학습자의 성취, 콘텐츠의 결함, 환경 문제와 강사의 준비 부족을 구분해 같은 처방을 반복하지 않는다. 고객 사례와 녹취, 평가자료를 다시 사용할 때는 계약상 사용 범위와 개인정보를 확인한다.

## 성공 가설과 역할

| 가설 | 확인할 관측과 범위 |
| --- | --- |
| H1 제작과 수정의 생산성 | 유사 과정의 제작과 검토, 오류 수정에 든 총시간을 비교. 50% 감소는 첨부의 목표 예시이며 입증된 효과나 확정 기준이 아님 |
| H2 다른 강사의 독립 수행 | 동일 버전의 과정으로 별도 준비와 수업을 진행하고 주요 평가 기준, 실습 실패와 대표의 개입 시간 및 내용을 확인 |
| H3 기관의 반복 이용 | 같은 과정의 다른 기관 제공과 유료 운영의 사실 및 재사용 범위를 확인. 두 기관 이상은 목표 예시이며 현재 실적이 아님 |

H2를 우선 검증한다. 제작 속도가 빨라져도 대표가 계속 준비와 현장 대응을 맡아야 한다면 강사 이전의 목표를 달성한 것으로 보지 않는다. 시스템 개발의 양이나 강의 수만으로 성공을 판단하지 않는다.

대표는 교육 철학과 기술적 판단, 핵심 과정과 전문가 검토, 직접 강의 검증 및 중요한 고객 관계를 맡는다. 시스템은 구조화와 제작, 검증 지원과 버전 관리를 맡는다. 파트너 강사와 운영 인력은 수업과 코칭, 현장 운영과 피드백 수집을 맡는다. AI가 대표의 전문적 판단을 자동 대체한다고 가정하지 않는다.

## 자료 탐색 구조

README는 전체 지도와 분야별 입구를 간결하게 보여준다. 전문 트랙은 여섯 블록에 분야명과 범위 설명을 넣고 같은 내용을 긴 본문과 표에서 반복하지 않는다. 세부 기술의 선택이나 부분 선수관계로 전체 흐름을 대표하지 않는다. 분야별 상세에서 세부 영역과 기술, 참고 자료로 확대한다. 같은 기술은 같은 ID와 상세 카드로 연결한다. 파트별 상세는 [전체 학습 과정](../docs/CURRICULUM.md)에서, 역할별 조합과 모듈 및 평가는 [역할별 과정](../docs/pathways/README.md)에서 확인한다.

전체 지도는 F1/F2 → T1~T6 → Q1~Q6 → 도메인과 모달리티의 의존 및 확장 구조를 유지한다. 두 기반이 전문 트랙으로 확장되고 각 트랙의 구현과 운영에 품질 요건을 결합한 뒤 적용 범위를 넓히는 관계다. 세로 연결로 이 구조를 표시하고 도메인과 모달리티는 마지막에 나란한 독립 축으로 둔다. Q를 T 위에 옮겨 기반과 전문 기술 사이의 단계로 보이게 하지 않는다.

| 탐색 단계 | 제공할 내용 |
| --- | --- |
| 전체 지도 | 나란한 두 기반, 여섯 전문 트랙의 이름과 범위, 공통 품질 및 독립 적용 축 |
| 커리큘럼 구성 | 기반과 전문 트랙의 조합, 역할별 과정과 모듈, 교육 깊이와 평가 구성 |
| 분야 상세 | 소속 세부 영역의 전체 목록과 각 영역의 범위 |
| 세부 영역 | 영역의 설명과 소속 기술의 전체 목록 |
| 기술 | 정의와 소속 및 상위 개념, 구현 선수 기술과 학습 자료. 후속 연결과 권장 순서, 목표 수행과 평가 산출물은 펼쳐서 확인 |
| 자료 | 같은 학기의 원문 위치, 깊이, 참여 조건과 판정 범위 |

학습 분야는 교육 내용을 분류한 것이고 학습 경로는 모듈의 순서와 실습, 평가를 설계한 것이다. 현재 상세 경로는 Agent Engineer이고 Model Engineer, AI Platform Engineer, Applied AI / AX는 구성 예시다. F0에는 성인 대상 보충 모듈을 제공한다. 모든 분야와 역할의 독립 코스가 완성된 것으로 표시하지 않는다.

탐색 관점에서 분류의 기본 경계는 유지했다. F1/F2를 일렬 수강 단계로 만들거나 모든 트랙을 Agent Engineer의 선행 과정으로 연결하지 않는다. Q는 각 분야의 수행 조건이며 별도의 전문 트랙으로 추가하지 않는다.

분야 상세에서는 Area.parent_id를 따라 모든 세부 영역을 유지하며, 각 영역의 짧은 소개와 학습 주제 및 자료 링크를 먼저 보여준다. 본문은 Content Unit의 안정 anchor로 연결하고 원문 예시는 확인된 published 커버리지만 사용한다. 해당 본문이 없는 영역은 연결된 주제와 Technology.area_id에 해당하는 기술별 상세로 연결한다. 전체 지도와 기술 분류, 선수관계 표 및 권장 학습 흐름은 하단에서 펼쳐볼 수 있다. 기술 상세의 소속과 상위 및 하위 개념은 분류다. 구현 선수 기술은 Dependency의 requires에서 필요한 지식과 최소 깊이를 가져오고, 권장 학습 순서는 recommended_before에서 따로 가져온다. 상위 개념을 선수조건으로 바꾸거나 일부 선수관계로 분야 전체의 구성을 대신하지 않는다. 기술 링크를 누르면 정의와 자료가 바로 보이며 후속 구현과 교육 설계는 접어서 제공한다. Area.learning_outline의 학습 목표와 수행, 통합 프로젝트는 foundations와 tracks의 해당 페이지에서 제공한다. README에는 목표 선택, 공부 방법과 실습 진행 지침, 조사와 유지관리 정보를 넣지 않는다.

도메인과 모달리티의 태그는 아직 일부 기술에만 등록되어 있다. 해당 태그로 찾는 목록은 실제 적용 가능 범위의 일부다. 매핑이 없는 도메인은 대기로 표시하고 빈 탐색 링크를 제공하지 않는다. 태그 확장은 별도 검토가 필요하며, 탐색 기능을 만든다는 이유로 자동 배정하지 않는다.

<a id="framework"></a>

## 역량 구조

F0는 모든 학습자의 AI 문제 해결과 판단을 다루는 공통 역량이다. AI Literacy, Problem Framing, AI Collaboration, Critical Verification & Judgment, Systems Thinking, Ownership & Responsible AI의 여섯 영역을 18개 행동으로 구체화했다. 기술의 직접 구현 역량과 분리하고 기존 기술 역량으로 연결한다. 별도 입문 강의를 일괄 이수하게 하기보다 진단과 프로젝트에서 필요한 행동을 확인한다.

F1과 F2는 동등한 기반이다. T1~T6은 역할에 맞게 선택하고 조합하는 전문 트랙이다. F0, F1/F2와 전문 트랙의 배치는 분류와 경로 선택을 위한 구조다. 모든 학습자가 차례로 전체 과정을 이수하는 순서가 아니다. 각 영역의 정의는 [커리큘럼의 전체 구조](../docs/CURRICULUM.md#framework), 기술별 수행과 산출물은 [카탈로그](../docs/topics/TECHNOLOGY_CATALOG.md)에 있다.

F1 AI & Computational Foundations는 수학과 통계, 알고리즘과 AI, ML과 신경망, 수치 방법으로 나눈다. Numerical Methods는 확산 모델과 물리 모델 등에 필요한 준비를 제공한다. 역할에 필요한 항목과 깊이를 선택하며 모든 API 개발자에게 미분방정식이나 모델 훈련 구현을 요구하지 않는다.

F2 Modern Software Engineering은 다음 아홉 영역이다. AI 도구를 활용하더라도 코드 이해와 검증의 책임은 학습자에게 있다.

1. Programming & Software Fundamentals
2. Software Architecture & Design
3. Requirements Engineering & Specification
4. AI-Native Development
5. Agent-Assisted Coding
6. Testing & Verification
7. Code Review & Quality Engineering
8. DevOps, CI/CD & Delivery
9. Software Factory & Engineering Loops

| 전문 트랙 | 세부 영역 |
| --- | --- |
| T1 Data & Knowledge | 데이터 lifecycle과 품질 / 저장과 pipeline / 검색과 지식 |
| T2 Models & Training | 모델 구조 / 사전훈련과 최적화 / 미세조정과 정렬 / 모달리티 모델 |
| T3 AI Systems & Inference | 계산 및 훈련 시스템 / 서빙과 디코딩 / 커널과 압축 / 인프라와 운영 |
| T4 Applications & Agents | AI Application Engineering / Knowledge Applications / Agent Systems / Advanced & Self-Improving Agents |
| T5 Evaluation & Trust | 측정 과학 / 평가 엔지니어링 / 안전, 보안과 신뢰 |
| T6 AI Product & Transformation | 기회 발견 / AI 제품 개발 / 전환과 경제성 |

F2는 Coding Agent를 활용한 개발을 다루고 T4는 agent 시스템 자체를 구현한다. 같은 과목에 양쪽 과제가 있다면 과목 전체를 한 트랙에 가두지 않고 기술별로 매핑한다. CS146S의 MCP와 OAuth 과제는 T4에도 연결할 수 있다. CS193V의 입문 도구 활용을 독립적인 코드 작성이나 전문 review 능력으로 확대하지 않는다.

Retrieval은 T1, retrieval과 generation의 앱 통합은 T4가 담당한다. 모델 정렬 방법과 증류는 T2, 정렬 결과와 위해에 관한 주장의 검증은 T5가 담당한다. 증류는 T3의 실행 효율에도 기여한다. T3 안에서는 Training Infrastructure와 Inference Infrastructure를 구분한다.

## 공통 요구와 독립 분류 축

Q1~Q6는 목표 과업과 책임에 맞춘 공통 수행 조건이다. T5는 평가 방법을 개발하고 검증하는 전문 트랙이며, Q1은 각 구현에서 품질을 확인해야 한다는 의무다. F1/F2와 전문 트랙의 목표 깊이와 산출물은 [여섯 Q 상세 페이지](../README.md#quality)에 48개 적용 프로필로 나누어 제공한다. F0에서는 같은 L 깊이를 일괄 요구하지 않고 근거 확인과 정보 입력, 사용 공개와 판단 책임을 대표 과업에 맞춰 정한다. 대학 자료의 일부 실습만으로 기업 운영 조건 전체를 충족했다고 판단하지 않는다.

도메인과 모달리티는 트랙과 독립된 축이다. 한 기술이나 강의에 여러 태그를 붙일 수 있다. 태그가 없다는 이유로 적용 불가능하다고 판단하지 않는다. Robotics의 Control/Dynamics와 Numerical Methods, Healthcare의 Clinical Context는 해당 도메인을 선택할 때 추가하는 선수역량이다. 실제 도메인 교육과정에는 전문가 검토가 필요하다.

## 용어 기준

T2의 이름은 Models & Training으로 정한다. 모델 구조와 훈련, 미세조정과 정렬을 다루는 범위를 나타낸다. 기존 Model & Learning 표기는 이력에 보존하고 T2 ID는 유지한다. 다른 기반과 트랙의 영문 이름은 범위와 대조해 유지했다. 한글 제목은 같은 뜻의 표시명으로 사용한다.

| 용어 | 사용하는 의미 |
| --- | --- |
| Learning | Machine Learning, Deep Learning, Reinforcement Learning처럼 정착된 분야명과 학습 원리를 나타낸다. 사람의 공부와 성취도 학습으로 쓴다. |
| Training | 모델의 파라미터를 조정하는 훈련 과정이다. 자체 설명의 훈련 데이터, 훈련 코드와 로그, 분산 훈련에 같은 표기를 적용한다. 학습률처럼 정착된 기술어는 유지한다. |
| Pretraining | 모델의 기본 능력을 형성하는 사전훈련이다. 훈련된 모델의 활용과 사전훈련의 직접 구현을 구분한다. |
| Fine-Tuning | 이미 훈련된 모델을 추가 훈련하는 미세조정이다. LoRA는 PEFT 계열 방법이며, 프롬프트와 문맥 구성은 파라미터 훈련과 구분한다. |
| In-Context Learning | 문맥의 지시와 예제를 활용하는 현상이다. 이름에 Learning이 있어도 파라미터를 갱신하는 훈련으로 분류하지 않는다. |
| Inference | 훈련된 모델을 실행해 예측이나 생성 결과를 계산하는 추론 실행이다. T3에서 이 의미로 사용한다. |
| Reasoning | 문제 해결을 위한 논리적 추론과 계획을 뜻한다. Inference와 같은 뜻으로 사용하지 않는다. |
| Model Serving | 요청 처리와 배치, 자원 관리를 포함해 모델 추론을 서비스하는 시스템이다. Inference 연산 자체보다 넓은 실행 맥락이다. |
| Agent Harness / Runtime | Harness는 모델과 도구, 문맥, 검사와 종료 조건을 구성한다. Runtime은 실행, 복구, 격리와 수명주기를 관리한다. 프로젝트 내 역할 정의이며 두 이름을 보편적인 발전 순서로 쓰지 않는다. |
| Evaluation / Quality Requirements | T5는 평가와 신뢰를 확보하는 전문 방법이다. Q1~Q6은 각 분야의 구현과 운영에서 충족할 공통 요건이다. |
| Domain / Modality | 도메인은 적용하는 업무와 산업, 연구 환경이고 모달리티는 데이터 유형과 표현 방식이다. 독립된 분류 축으로 사용한다. |

Training과 Inference, In-Context Learning의 구분은 [Google ML Glossary](https://developers.google.com/machine-learning/glossary), LoRA의 미세조정 맥락은 [Hugging Face PEFT 문서](https://huggingface.co/docs/peft/main/en/conceptual_guides/lora)를 대조했다. 용어 확인일은 2026-11-15이며 대학 강의의 커버리지 근거를 새로 판정한 것은 아니다. 공식 자료명, 원문 인용과 locator, 과거 이력은 원래 표기를 보존한다.

<a id="relations"></a>

## 기술 식별과 관계

기술은 이름과 독립된 `tech.*` ID를 가진다. 표시 이름이나 분류가 바뀌어도 ID는 유지하고, 동의어는 `aliases`, 병합 이력은 `supersedes`에 남긴다. `area_id`는 주 소유 영역이며 이를 향한 `part_of` 관계를 함께 저장한다. 다른 영역의 활용은 `related_area_ids`나 관계로 표현한다.

기술에는 구현 방법과 계산 기반, 개발 방법, 제품 설계 능력을 포함한다. 분류 단위가 너무 넓으면 competency의 관측 가능한 수행을 기준으로 세분화한다. 데이터 계약은 [DATA_MODEL.md](DATA_MODEL.md)에 있다.

| relation | 저장 방향 | 의미와 제약 |
| --- | --- | --- |
| is_a | 특수 방법 → 일반 방법 | 예: LoRA → PEFT. 선수관계가 아님 |
| part_of | 구성 요소 또는 하위 영역 → 전체 | 기술과 주 소유 영역의 분류 관계 |
| requires | 의존 기술 → 필요한 기술 | 직접 구현 competency의 필수 지식. minimum_depth 필요 |
| recommended_before | 권장 선행 → 후행 | 교육 순서 제안. 필수 등록 조건과 다름 |
| related_to | 기술 → 관련 기술 | 의미상 대칭. 한쪽만 저장해도 양방향으로 조회 |
| enables | 기여 기술 → 가능해지는 기술 | 구현이나 성능 개선에 기여. 필수 선수조건으로 확장하지 않음 |
| applies_to | 적용 방법 → 적용 대상 | 예: 테스트 → agent harness |
| improves | 평가 또는 피드백 → 개선 대상 | 개발과 학습의 개선 관계. 순환 허용 |

`scope`는 taxonomy, technical, learning, association, application, feedback을 구분한다. 분류, 기술 requires, requires와 recommended_before를 합친 학습 방향 그래프는 각각 순환이 없어야 한다. feedback이나 applies_to를 이 DAG에 합치지 않는다.

requires는 기술 지식의 관계이며 대학의 공식 선수과목과 다르다. 구현 방식이나 학습자 배경에 따라 조정할 때는 rationale을 남긴다. 도식에서 학습 흐름을 보여주려고 화살표를 뒤집었다면 방향을 설명한다. 실제 부분 그래프는 [의존관계 지도](reports/dependency-map/DEPENDENCIES.md)에 있다.

- 모델 사전훈련은 Transformer, Optimization, Data Pipeline과 Tokenization 지식에 의존한다.
- API agent는 tool-use와 agent-state를 기반으로 한다. 사전훈련 구현은 공통 필수가 아니다.
- Agent Memory는 상태와 저장, 검색을 연결한다. 평가와 governance는 관련 Q와 capstone에서 확인한다.
- 증류가 serving 효율에 기여해도 모든 serving 구현의 선수조건은 아니다.
- 오류 분석에서 prompt나 데이터 개선으로 돌아가는 관계는 feedback이다.

<a id="curriculum"></a>

## 교육 경로 설계

학습 맥락과 기술의 분류를 분리한다. 현재 대상은 대학생, 일반 성인, 비개발 직장인, 엔지니어, 연구자와 리더의 여섯 맥락이다. 대상별로 새 기술 지도를 만들지 않으며 난도와 도구, 지원, 독립 수행 범위를 바꾼다. 배경과 목표 수행을 기준으로 진입과 평가를 설계한다.

P1 Understand, P2 Use & Collaborate, P3 Build, P4 Engineer, P5 Research & Innovate는 자체 성취 모델이다. 기술 자료의 교육 깊이 L1~L4와 별도로 목표와 실제 수행을 판단한다. 한 사람이 모든 역량에서 같은 P 수준에 있다고 가정하지 않으며 수업 이수를 독립 성취로 바꾸지 않는다.

1. 목표 역할과 수준, 적용 도메인을 정한다.
2. 필수 competency와 권장 competency, 목표 depth를 선택한다.
3. requires closure를 구하고 이미 입증한 역량은 학습 대상에서 제외한다.
4. 도메인 고유의 선수지식을 추가하고 권장 순서를 조정한다.
5. 같은 학기의 직접 근거로 활용할 자료를 비교한다.
6. 실습마다 Q와 수용 조건을 정한다.
7. 목표 깊이에 못 미치는 부분, 검증 대기, 기업 실무 보강을 구분한다.
8. capstone과 평가 기준을 설계하고 workload 근거를 수집한다.

L1~L4는 시간이나 학점의 비율로 환산하지 않는다. 강의 전체를 수강할지 일부 lecture나 assignment를 활용할지는 접근 조건, 라이선스, 선수지식과 수행 범위를 검토해 정한다. 교육시간은 실제 수행과 대상 수준에 관한 근거를 모은 뒤 추정한다.

현재 구체화한 경로는 [Agent Engineer](../docs/pathways/agent-engineer.md)다. 모듈별 선수 진단과 자료, 실습, 평가 산출물, Q와 capstone 기준을 이 안내에서 함께 읽는다. `candidate_offering_ids`는 활용 후보이며 모듈 전체를 충족한다는 판정이 아니다. 조건부 onboarding, 고급 과제의 부분 선택, 자료에서 확인한 요구와 자체 보강의 구분도 유지한다.

Model Engineer, AI Platform Engineer와 Applied AI / AX의 구성 예시에는 핵심 및 연결 분야, 학습 맥락과 P 목표, F0 연결과 Q 책임, capstone 목표를 기록했다. 구체적인 모듈을 아직 만들지 않은 경로는 outline_only다. 이후 Data & Knowledge Engineer와 Evaluation/Safety Engineer 등도 같은 방식으로 구체화할 수 있다.

## 수업과 실제 성취의 설계

모듈은 역량에서 학습 목표, 활동과 평가, 수행 증거까지 연결한다. 목표와 이를 입증할 수행을 먼저 정하고 핵심 설명, 안내 실습, 문제 해결과 제작, 코칭과 수정, 독립 과제와 성찰을 선택한다. 교수법은 대상과 목표, 연구의 범위에 따라 고르며 명칭을 나열한 것을 효과 검증으로 취급하지 않는다.

[F0 보충 모듈](../docs/foundations/ai-problem-solving.md)은 성인의 문제 정의와 AI 결과 검증을 다룬다. 팀 학습 행사 비교로 연습하고 다른 개인 과제와 지연 평가로 이어진다. [강사용 안내](INSTRUCTOR_GUIDE.md)에 준비와 수업 순서, 코칭 질문, 계산과 가상 답안, 평가와 보충 방법을 함께 둔다. 대표 전문 과정의 완성을 대신하는 우선 과제로 두지 않는다.

진입 진단, 형성평가, 수행 평가, 독립 과제와 유지 및 전이 평가를 구분한다. AI가 허용된 수행과 AI 없이 설명할 부분, 사람에게 받은 도움을 기록한다. 결과물의 외형보다 문제와 제약, 검증 근거, 수정 이유와 책임을 관찰한다. 미관찰은 낮은 점수로 채우지 않으며 한 과업의 성취를 전체 P 수준으로 확대하지 않는다.

대표 수업의 시간 배분과 통과점은 운영 제안이다. 자료와 계산, 연결 구조를 검토했지만 실제 수업은 아직 시행하지 않았다. 첫 시행에서 실제 시간과 도움의 범위, 오류와 지연 수행을 수집하고 강사 간 채점의 차이를 검토한다. 실제 학습자 기록은 비워 두고 강사 작성 예시와 구분한다.

## 교육과정 설계 순서와 완료 기준

| 단계 | 작업과 산출물 |
| --- | --- |
| 제작 기반 | F2와 T4 과정을 설계하는 데 필요한 지도와 근거, 교수학습 기준 및 모듈 표준을 확보 |
| 대표 직접 강의 | 대상과 시간을 정한 과정의 전체 패키지, 실행한 실습과 전문가 검토, 실제 수업 피드백을 연결 |
| 다른 강사에게 이전 | 같은 과정의 독립 준비와 운영, 평가 기준과 대표 개입을 확인하고 가이드를 수정 |
| 기관 반복 공급 | 검증 상태와 사용 조건을 명시한 패키지를 재사용하고 기관별 변경 및 피드백을 관리 |

학습자는 전체 구조를 이해하고 자신의 목표에 맞는 경로를 고를 수 있어야 한다. 각 모듈의 목표와 선수역량, 실습과 평가가 연결되고, 마지막에는 통합 결과물과 실패 및 개선 근거를 제출해야 한다. 특정 대학의 전수조사를 교육과정 설계의 선행 조건으로 삼지 않는다.

JSON이 기준 데이터이고 보고서는 생성한다. 조사와 데이터 변경 절차는 [조사 지침](RESEARCH_GUIDE.md), 판단의 변경 이력은 [DECISIONS.md](DECISIONS.md), 작업 규칙과 문체는 [AGENTS.md](../AGENTS.md)에 둔다.

## 요청과 참고 자료

[최초 요청 원문](history/0.3.0/project-brief-original.md)과 [통합 전 문서](history/0.3.1/document-map.json)를 이력에 보존했다. 현재 문서는 목적과 분류, 관계, 경로 설계를 함께 읽도록 정리한 기준이다.

교육 목적의 확장은 [범용 역량 논의](history/0.4.0/education-vision-original.txt)와 [교육 설계 확장 논의](history/0.4.0/education-extension-original.txt)를 참고했다. 첨부 논의는 설계 입력으로 보존하고 외부 프레임워크와 강의의 사실은 원문을 따로 확인한다. 과거 이미지의 A/B/C/D 및 C4.2 코드는 현재 기술 ID의 별칭이나 대체 ID로 등록하지 않는다.

현재 목적과 우선순위는 [교육 생산 시스템의 의도](history/0.5.0/education-production-intent-original.txt)와 중고등학생 교육을 제외하라는 사용자 정정을 따른다. 앞선 보편 교육의 설명을 대상 확대의 지시로 해석한 부분을 바로잡았다.

첨부 [LLM Stack 이미지](references/llm-stack-reference.png)는 참고 관점이다. 모델 훈련과 적응은 T2, 분산 계산과 kernel은 T3, 앱과 agent는 T4, 평가 방법은 T5와 Q1, agent를 활용한 개발은 F2로 연결한다. 이미지의 피라미드를 모든 아래층의 구현이 필요한 선수관계로 해석하지 않는다. 원본 URL과 시점, 학기 정보가 없어 이미지의 강의 코드는 공식 사실의 근거로 사용하지 않았다.
