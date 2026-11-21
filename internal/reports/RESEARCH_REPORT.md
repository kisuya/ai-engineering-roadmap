# 참고 강의 조사 결과와 검증 대기

> JSON에서 생성. 데이터 0.9.0; 기준일 2026-11-22 (Asia/Seoul). 직접 편집하지 않는다.

Stanford 앵커 13개의 공식 식별과 Phase 2 자료 검토 결과를 정리했다. 이 자료는 학습 내용을 보강하는 참고 사례이며 전체 교육 지도와 커리큘럼의 범위를 정하지 않는다. 해당 대학의 모든 강의나 과제를 검토한 결과도 아니다. [강의별 자료와 검토 결과](course-inventory/ANCHOR_INVENTORY.md), [판정별 직접 근거](coverage-analysis/EVIDENCE_LEDGER.md)를 함께 확인한다.

| 항목 | 현재 범위 |
| --- | --- |
| 기술과 역량 | 139쌍 |
| 관계와 공통 요구 | 관계 352개, Q 적용 프로필 48개 |
| 강의와 학기 | 앵커 13개, offering 20개: 현재 7, 예정 7, 과거 6 |
| 출처와 근거 | 출처 155개, 근거 264개 |
| 커버리지 | 판정 158개: 근거 연결 157, 잠정 0, 예정 1 |
| 참여 조건 | 필수 152, 선택 5, 조건부 1 |
| 검토 기록 | 쟁점별 8개, 강의별 39개 |
| 열린 쟁점 | 10개 |

<a id="next"></a>

## 자료 검증 대기

학습 지도와 커리큘럼에서 보강할 내용을 정한 뒤 필요한 자료를 조사한다. 기존 참고 강의의 검증 대기는 다음과 같다.

1. 아래 열린 쟁점을 다시 확인할 때 재확인과 원문 정정은 구분한다.
2. CS349E Ed, STATS357 Canvas, CS329A 과제, CS329Z HW2와 CS224V HW의 공개 원문이 확보되면 검토한다. 접근권을 가정하지 않는다.
3. 남은 앵커 lecture, 시험과 project rubric을 확인한다. 2027 자료는 별도 offering으로 판정한다.
4. F1/F2와 T1의 자료가 필요하면 CS106A/B, CS161, CS221, CS229, CS230, CS145, CS246, CS276, CS525를 후보로 검토한다. 다른 대학과 자료 형식도 같은 학습 목표에 맞춰 고른다. 기존 후보는 [조사 지침](../RESEARCH_GUIDE.md)에 있다.
5. Agent Engineer 안내는 진입 진단, 산출물과 실제 작업량을 관측해 보완한다. 자료의 커버리지와 교육과정의 적정성은 각각 검토한다.

<a id="phase2"></a>

## Phase 2 변경 요약

0.1.0 대비 새 판정 73개, 기존 판정 갱신 62개, 이 중 깊이 상향 21개다. 문체 편집은 조사 갱신에 포함하지 않는다.

| 지표 | 0.1.0 | 0.9.0 |
| --- | --- | --- |
| 출처 | 55 | 155 |
| 근거 | 64 | 264 |
| 커버리지 | 85 | 158 |
| 조사 쟁점 | 8 | 10 |

강의별 추가 검토는 [앵커 인벤토리](course-inventory/ANCHOR_INVENTORY.md)의 각 강의에 모았다. 현재 L4는 부여하지 않았다.

<a id="issues"></a>

## 쟁점과 재확인

기존 8개 쟁점은 모두 재확인했다. 일부 확인은 해당 쟁점 전체의 해결과 다르다. 새 쟁점 2개와 함께 아래에 기록한다.

<a id="issue-cs329z-homework"></a>

### CS329Z 과제 수 불일치

상태: open; 중요도: medium.

최초 쟁점: 카탈로그는 과제 3개, 실제 2026 수업 사이트는 2개로 표기한다.

**재확인 결과: 쟁점 유지**

- 카탈로그의 3개와 운영 페이지의 2개 과제 차이는 재확인 후에도 남아 있다.
- Fall 2026 HW1 PDF v26.1.0과 코드 저장소로 실제 구현 범위를 확인했다.

**다음 확인**: 과제 수에 대한 운영 자료의 정정 여부 추적

<details>
<summary>근거와 자료 위치</summary>

[ev.catalog.cs329z](https://explorecourses.stanford.edu/search?view=xml&academicYear=20262027&q=CS+329Z&filter-coursestatus-Active=on) (course[subject=CS, code=329Z]; sections); [ev.cs329z.homework](https://cs329z.stanford.edu/logistics.html) (Coursework: HW1 / HW2); [ev.r2.cs329z.operating](https://cs329z.stanford.edu/logistics.html) (Coursework / Grading)

</details>

<a id="issue-cs224n-a4-date"></a>

### CS224N A4 표지, 본문 연도 불일치

상태: open; 중요도: medium.

최초 쟁점: Winter 2026 페이지의 A4는 표지에 2025, 본문에 2026이라고 적혀 있다.

**재확인 결과: 일부 확인, 나머지 유지**

- 고정 Winter 2026 archive가 같은 PDF와 starter를 연결하고 본문도 2026이다. offering 연결은 새 근거로 확인했다.
- 표지 2025는 그대로이며 이를 정정된 사실로 바꾸지 않았다. 세 구현 판정은 archive association 근거로 갱신했다.

**다음 확인**: 표지와 본문 연도 불일치의 공식 정정은 계속 미확인

<details>
<summary>근거와 자료 위치</summary>

[ev.cs224n.eval](https://web.stanford.edu/class/cs224n/assignments_w26/a4.pdf) (Assignment 4, parts 2–4; cover/body year conflict; PDF p.1,3,4,5,6); [ev.site.cs224n](https://web.stanford.edu/class/cs224n/) (course heading / overview / logistics); [ev.r2.cs224n.archive](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/) (heading Winter 2026; Schedule A4 links); [ev.r2.cs224n.a4](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/assignments_w26/a4.pdf) (A4 parts 2–4; fixed-archive association; cover/body mismatch remains; PDF p.1,3,4,5,6); [ev.r2.cs224n.a4-code](https://web.stanford.edu/class/cs224n/assignments_w26/a4.zip) (ZIP cs224n-A4-student/README.md and task modules)

</details>

<a id="issue-cs146s-units"></a>

### CS146S 학점, 교수 역할 표현 차이

상태: open; 중요도: medium.

최초 쟁점: 카탈로그는 3–4학점 및 복수 PI를, 수업 사이트는 3학점과 주강사, TA를 표시한다.

**재확인 결과: 쟁점 유지**

- 공식 등록 3–4학점과 운영 사이트 3학점, 교수 역할 표현 차이가 그대로다.
- Week 4/5의 실제 과제는 추가 확인했다.

**다음 확인**: 학적 정보는 catalog, 역할, 과제는 운영 자료로 각각 보존

<details>
<summary>근거와 자료 위치</summary>

[ev.catalog.cs146s](https://explorecourses.stanford.edu/search?view=xml&academicYear=20262027&q=CS+146S&filter-coursestatus-Active=on) (course[subject=CS, code=146S]; sections); [ev.site.cs146s](https://themodernsoftware.dev/) (course heading / overview / logistics); [ev.r2.cs146s.operating](https://bulletin.stanford.edu/courses/2274401) (Units / Enrollment Requirement / Schedule); [ev.r2.cs146s.context](https://github.com/mihail911/modern-software-dev-assignments/blob/df18839a8174ca57edad89c03948bd295459c9c0/week4/assignment.md) (Week 4 Parts I–III); [ev.r2.cs146s.readiness](https://github.com/mihail911/modern-software-dev-assignments/blob/df18839a8174ca57edad89c03948bd295459c9c0/week5/assignment.md) (Week 5 Parts I–II)

</details>

<a id="issue-mse203-title"></a>

### MS&E203 명칭, 강의실 표현 차이

상태: open; 중요도: low.

최초 쟁점: 카탈로그 강의명은 Building and Evaluating AI Products, 수업 사이트에는 and Agents가 추가된다. 강의실도 서로 다르다.

**재확인 결과: 쟁점 유지**

- 제목 and Agents, 강의실 차이가 그대로다.
- 교수 홈페이지의 mse203.com 링크가 실제 msande203.com으로 redirect되는 것을 확인했다. workflow card의 Week 4 표현과 syllabus gate 일정은 Canvas 확인 전 확정하지 않는다.

**다음 확인**: 실제 강의실, 정확한 gate 마감은 Canvas/공식 정정 자료가 필요

<details>
<summary>근거와 자료 위치</summary>

[ev.catalog.mse203](https://explorecourses.stanford.edu/search?view=xml&academicYear=20262027&q=MS%26E+203&filter-coursestatus-Active=on) (course[subject=MS&E, code=203]; sections); [ev.site.mse203](https://www.msande203.com/) (course heading / overview / logistics); [ev.r2.mse203.operating](https://www.msande203.com/) (Course heading / Autumn 2026 logistics); [ev.r2.authority.mse203](https://web.stanford.edu/~udell/) (Teaching: MS&E203; observed redirect); [ev.r2.mse203.workflow](https://www.msande203.com/assets/lecture-03/eval-workflow-card.pdf) (Eval workflow card, steps 1–6; PDF p.1,2)

</details>

<a id="issue-restricted-handouts"></a>

### CS349E, STATS357 과제 상세 접근 제한

상태: open; 중요도: high.

최초 쟁점: 실제 공개 페이지는 과제 제목, 운영을 확인해 주지만 상세 원문은 Ed/Canvas에서 배포한다.

**재확인 결과: 일부 확인, 나머지 유지**

- CS349E 상세 과제는 Ed, STATS357 숙제, annotated slides는 Canvas 배포로 여전히 미확인이다.
- 공개 지정 primary reading을 직접 읽어 개념 수준 L2는 보강했다. 이를 구현 과제 L3로 취급하지 않는다.

**다음 확인**: 권한 있는 상세 원문 또는 새 공개 공식 handout 확보

<details>
<summary>근거와 자료 위치</summary>

[ev.cs349e.assignments](https://cs349e.github.io/course_info.html) (Assignments); [ev.stats357.schedule](https://tijana-zrnic.github.io/stats357/) (Syllabus / Logistics); [ev.r2.restricted](https://cs349e.github.io/course_info.html) (Basic Logistics / Assignments); [ev.r2.stats357.access](https://tijana-zrnic.github.io/stats357/) (Announcements / Grading / Logistics); [ev.r2.cs349e-inference](https://jax-ml.github.io/scaling-book/inference/) (Prefill / Generation / Sharding KV cache / Inference engine / Appendix D); [ev.r2.stats357-reading-cv](https://arxiv.org/pdf/2104.00673) (Sections 2–4; course reading [2]; PDF p.2,3,11,12,13)

</details>

<a id="issue-future-offerings"></a>

### 2027 예정 강의에 과거 자료 전이 금지

상태: open; 중요도: high.

최초 쟁점: 카탈로그에는 2027 offering이 있으나 검토한 강의자료는 주로 2025–2026이다.

**재확인 결과: 쟁점 유지**

- 현재 13개 catalog를 재조회해 2027 예정 offering 7개를 다시 확인했다.
- 추가로 읽은 자료는 2025/2026 offering에만 연결했고 예정 offering의 커버리지는 비워 두었다.

**다음 확인**: 2027 실제 syllabus, 과제 공개 후 새 학기 판정

<details>
<summary>근거와 자료 위치</summary>

[ev.calendar](https://studentservices.stanford.edu/calendar-events/academic-calendars/future-academic-calendars) (2026-27 First Day of Classes and End of Term); [ev.r2.catalog.cs224n](https://explorecourses.stanford.edu/search?view=xml&academicYear=20262027&q=CS+224N&filter-coursestatus-Active=on) (exact subject/code; sections); [ev.r2.catalog.cs336](https://explorecourses.stanford.edu/search?view=xml&academicYear=20262027&q=CS+336&filter-coursestatus-Active=on) (exact subject/code; sections); [ev.r2.catalog.cme296](https://explorecourses.stanford.edu/search?view=xml&academicYear=20262027&q=CME+296&filter-coursestatus-Active=on) (exact subject/code; sections); [ev.r2.catalog.cs329a](https://explorecourses.stanford.edu/search?view=xml&academicYear=20262027&q=CS+329A&filter-coursestatus-Active=on) (exact subject/code; sections); [ev.r2.catalog.cs321m](https://explorecourses.stanford.edu/search?view=xml&academicYear=20262027&q=CS+321M&filter-coursestatus-Active=on) (exact subject/code; sections); [ev.r2.catalog.stats357](https://explorecourses.stanford.edu/search?view=xml&academicYear=20262027&q=STATS+357&filter-coursestatus-Active=on) (exact subject/code; sections); [ev.r2.catalog.cs193v](https://explorecourses.stanford.edu/search?view=xml&academicYear=20262027&q=CS+193V&filter-coursestatus-Active=on) (exact subject/code; sections)

</details>

<a id="issue-external-hosts"></a>

### 외부 호스팅 수업 자료의 권위 범위

상태: open; 중요도: medium.

최초 쟁점: 외부 사이트는 강의 담당자 자료로 분류하고 강의 식별은 Stanford 공식 카탈로그로 확인했다. CS349E는 카탈로그가 직접 링크한다.

**재확인 결과: 일부 확인, 나머지 유지**

- CS349E는 기관 카탈로그의 직접 링크를 재확인했다.
- STATS357은 Stanford profile → 교수 homepage → 수업, MS&E203은 Stanford 교수 homepage → redirect → 수업의 사슬을 확보했다.
- CS146S는 catalog, 교수, 학기, 담당자 repo의 대조 근거를 유지하며 Stanford 내부 직접 링크 사슬은 아직 미확인이다.

**다음 확인**: CS146S 기관 내부에서 수업 사이트로 향하는 직접 링크 확인

<details>
<summary>근거와 자료 위치</summary>

[ev.site.cs146s](https://themodernsoftware.dev/) (course heading / overview / logistics); [ev.site.mse203](https://www.msande203.com/) (course heading / overview / logistics); [ev.site.stats357](https://tijana-zrnic.github.io/stats357/) (course heading / overview / logistics); [ev.site.cs349e](https://cs349e.github.io/) (course heading / overview / logistics); [ev.r2.authority.stats357](https://tijana-zrnic.github.io/) (Teaching: STATS357 link); [ev.r2.authority.mse203](https://web.stanford.edu/~udell/) (Teaching: MS&E203; observed redirect); [ev.r2.catalog.cs349e](https://explorecourses.stanford.edu/search?view=xml&academicYear=20262027&q=CS+349E&filter-coursestatus-Active=on) (exact subject/code; sections)

</details>

<a id="issue-partial-history"></a>

### 앵커 이력, 선수지식 검증의 남은 범위

상태: open; 중요도: medium.

최초 쟁점: 모든 과거 학기의 이력은 전수조사하지 않았고 CS349E의 공식 수강 선수조건, 일부 과거 학점은 미확인이다.

**재확인 결과: 일부 확인, 나머지 유지**

- 2025–26 공식 catalog로 과거 자료 offering 6개의 학점, 교수, 개설을 보강했다.
- CS349E 공식 Bulletin에서 명시적 선수 규칙은 관측되지 않았다. 이것을 선수조건 없음으로 확정하지 않는다.
- 2019의 CS349E가 다른 제목의 과목임을 발견했으므로 과거 번호를 현재 identity에 자동 병합하지 않는다.
- STATS357 현재 Bulletin의 대학원생 등록 조건은 2027 Winter에 연결했다. 과거 학기에는 복사하지 않았다.

**다음 확인**: 전체 역사 전수조사, 번호 재사용의 identity 정책 정교화

<details>
<summary>근거와 자료 위치</summary>

[ev.catalog.cs224n](https://explorecourses.stanford.edu/search?view=xml&academicYear=20262027&q=CS+224N&filter-coursestatus-Active=on) (course[subject=CS, code=224N]; sections); [ev.catalog.cs336](https://explorecourses.stanford.edu/search?view=xml&academicYear=20262027&q=CS+336&filter-coursestatus-Active=on) (course[subject=CS, code=336]; sections); [ev.catalog.cme295](https://explorecourses.stanford.edu/search?view=xml&academicYear=20262027&q=CME+295&filter-coursestatus-Active=on) (course[subject=CME, code=295]; sections); [ev.catalog.cme296](https://explorecourses.stanford.edu/search?view=xml&academicYear=20262027&q=CME+296&filter-coursestatus-Active=on) (course[subject=CME, code=296]; sections); [ev.catalog.cs349e](https://explorecourses.stanford.edu/search?view=xml&academicYear=20262027&q=CS+349E&filter-coursestatus-Active=on) (course[subject=CS, code=349E]; sections); [ev.catalog.cs329z](https://explorecourses.stanford.edu/search?view=xml&academicYear=20262027&q=CS+329Z&filter-coursestatus-Active=on) (course[subject=CS, code=329Z]; sections); [ev.catalog.cs224v](https://explorecourses.stanford.edu/search?view=xml&academicYear=20262027&q=CS+224V&filter-coursestatus-Active=on) (course[subject=CS, code=224V]; sections); [ev.catalog.cs329a](https://explorecourses.stanford.edu/search?view=xml&academicYear=20262027&q=CS+329A&filter-coursestatus-Active=on) (course[subject=CS, code=329A]; sections); [ev.catalog.cs321m](https://explorecourses.stanford.edu/search?view=xml&academicYear=20262027&q=CS+321M&filter-coursestatus-Active=on) (course[subject=CS, code=321M]; sections); [ev.catalog.stats357](https://explorecourses.stanford.edu/search?view=xml&academicYear=20262027&q=STATS+357&filter-coursestatus-Active=on) (course[subject=STATS, code=357]; sections); [ev.catalog.mse203](https://explorecourses.stanford.edu/search?view=xml&academicYear=20262027&q=MS%26E+203&filter-coursestatus-Active=on) (course[subject=MS&E, code=203]; sections); [ev.catalog.cs146s](https://explorecourses.stanford.edu/search?view=xml&academicYear=20262027&q=CS+146S&filter-coursestatus-Active=on) (course[subject=CS, code=146S]; sections); [ev.catalog.cs193v](https://explorecourses.stanford.edu/search?view=xml&academicYear=20262027&q=CS+193V&filter-coursestatus-Active=on) (course[subject=CS, code=193V]; sections); [ev.r2.history.cs224n](https://explorecourses.stanford.edu/search?view=xml&academicYear=20252026&q=CS+224N&filter-coursestatus-Active=on) (exact course; matching term and lecture/workshop section); [ev.r2.history.cs336](https://explorecourses.stanford.edu/search?view=xml&academicYear=20252026&q=CS+336&filter-coursestatus-Active=on) (exact course; matching term and lecture/workshop section); [ev.r2.history.cme296](https://explorecourses.stanford.edu/search?view=xml&academicYear=20252026&q=CME+296&filter-coursestatus-Active=on) (exact course; matching term and lecture/workshop section); [ev.r2.history.cs329a](https://explorecourses.stanford.edu/search?view=xml&academicYear=20252026&q=CS+329A&filter-coursestatus-Active=on) (exact course; matching term and lecture/workshop section); [ev.r2.history.cs321m](https://explorecourses.stanford.edu/search?view=xml&academicYear=20252026&q=CS+321M&filter-coursestatus-Active=on) (exact course; matching term and lecture/workshop section); [ev.r2.history.stats357](https://explorecourses.stanford.edu/search?view=xml&academicYear=20252026&q=STATS+357&filter-coursestatus-Active=on) (exact course; matching term and lecture/workshop section); [ev.r2.code-reuse](https://legacy.cs.stanford.edu/courses/schedules/2018-2019.spring.php) (CS349E row; 2018–2019 Spring); [ev.r2.stats357.enrollment](https://bulletin.stanford.edu/courses/2280221) (Enrollment Prerequisite / Recommended Prerequisite)

</details>

<a id="issue-course-code-reuse"></a>

### 강의번호 재사용과 identity 경계

상태: open; 중요도: high.

CS349E는 2019에 다른 주제, 제목의 강의였다. 현재 모델의 번호 별칭 전역 유일성만으로 전체 역사 identity를 결정할 수 없다.

**다음 확인**: 현재 baseline은 2025–27의 확인된 identity 범위로 유지한다. 기간별 code validity와 내용 변화에 따른 identity 분리 규칙을 설계한 뒤 과거 이력을 확장한다.

<details>
<summary>근거와 자료 위치</summary>

[ev.r2.code-reuse](https://legacy.cs.stanford.edu/courses/schedules/2018-2019.spring.php) (CS349E row; 2018–2019 Spring)

</details>

<a id="issue-cs329a-reading-link"></a>

### CS329A 읽기 표제, 대상, 버전 불일치

상태: open; 중요도: high.

Automated design of agentic systems라는 표제가 DGM 논문을 가리킨다. 최신 target v3는 2025 offering 이후 수정본이다.

**다음 확인**: 담당자의 제목, 링크 정정 또는 당시 syllabus를 확인한다. 이 target으로 2025 커버리지를 올리지 않고, 명확한 다른 지정 논문과 학기 이전 version만 사용한다.

<details>
<summary>근거와 자료 위치</summary>

[ev.r2.cs329a.reading-label](https://cs329a.stanford.edu/) (2025-10-13 Open-Ended Evolution); [ev.r2.cs329a.reading-mismatch](https://arxiv.org/pdf/2505.22954) (PDF title and version line; PDF p.1)

</details>

<a id="gaps"></a>

## 공백과 보강 제안

필수이며 공개된 요구로 근거가 연결된 판정이 없는 기술은 46개다. 이는 현재 조사 표본의 검증 대기이며 Stanford의 미교육 기술 수가 아니다.

| 종류 | 검토한 범위 | 확인 내용 | 보강 제안 |
| --- | --- | --- | --- |
| enterprise_supplement_proposal | CS 146S 2026 autumn, CS 329Z 2026 autumn | OAuth, 도구 실습은 있지만 이 검토만으로 SSO/OIDC, OBO, RBAC/ABAC, agent identity, tenant 격리를 충족한다고 말할 수 없다. | 기업 identity 및 위임 권한, tool permission capstone을 별도로 설계한다. |
| enterprise_supplement_proposal | CS 329Z 2026 autumn | memory 구현 실습만으로 기업 보존과 삭제, 감사, 사용자 분리 정책의 수용 조건은 검증되지 않았다. | memory lifecycle과 삭제, 오염, 권한 회귀 실험을 추가한다. |
| enterprise_supplement_proposal | CS 329Z 2026 autumn, CS 349E 2026 autumn | 본 조사에서 장애 복구, SLO, 부하, 운영 인계의 기업 수준 교육을 검증하지 못했다. | crash/replay, retry, idempotency, SLO를 포함하는 운영 실습을 추가한다. |
| enterprise_supplement_proposal | MS&E 203 2026 autumn | 제품의 비용 tradeoff를 다룬다는 사실로 전체 unit economics, ROI, 조직 변환 성과까지 증명할 수 없다. | workload 기반 비용, 업무 성과, ROI의 민감도 분석을 추가한다. |
| scoped_competency_limit | CS 193V 2026 autumn | 도구 활용, bug 재현 실습은 독립적인 코드 작성, 독해, test authoring, 설계 review와 동일한 수료 역량이 아니다. | F2 입학 진단과 직접 코드 검토, 작성 평가를 추가한다. |
| reviewed_depth_below_target | CME 295 2026 autumn | 검토한 CME295 자료는 원리 설명 L2이며 필수 구현 과제는 확인되지 않았다. Stanford 전체의 미교육 결론은 아니다. | 다른 강의 과제 또는 자체 LoRA 비교 실습을 조사한다. |
| reviewed_depth_below_target | CME 296 2026 spring | 검토한 CME296의 원리 설명 L2와 프로젝트 구현 L3 사이에 본 교육과정의 실습 보강이 필요하다. | CS236 등 후보의 공식 과제를 조사하거나 소형 모델 실습을 설계한다. |

<details>
<summary>검증 대기 기술 목록</summary>

| ID | 영역 | 기술 |
| --- | --- | --- |
| tech.linear-algebra | F1.1 | Linear Algebra |
| tech.probability | F1.1 | Probability |
| tech.statistics | F1.1 | Statistics & Inference |
| tech.optimization | F1.1 | Optimization |
| tech.algorithms | F1.2 | Algorithms & Data Structures |
| tech.ai-search | F1.2 | Artificial Intelligence & Search |
| tech.knowledge-logic | F1.2 | Logic & Probabilistic Reasoning |
| tech.machine-learning | F1.3 | Machine Learning Fundamentals |
| tech.numerical-methods | F1.4 | Numerical Methods & Differential Equations |
| tech.control-dynamics | D.robotics | Control & Dynamics |
| tech.clinical-context | D.healthcare | Clinical Domain Reasoning |
| tech.programming | F2.1 | Programming & Python |
| tech.version-control | F2.1 | Version Control & Collaboration |
| tech.executable-spec | F2.3 | Executable Specifications |
| tech.formal-verification | F2.6 | Formal Methods & Verification |
| tech.code-review | F2.7 | Code Review & Quality Engineering |
| tech.cicd | F2.8 | DevOps & CI/CD |
| tech.data-quality | T1.1 | Data Quality |
| tech.synthetic-data | T1.1 | Synthetic Data |
| tech.data-storage | T1.2 | Data Storage & Modeling |
| tech.data-lineage | T1.2 | Data Lineage & Provenance |
| tech.vector-search | T1.3 | Vector Search |
| tech.knowledge-representation | T1.3 | Knowledge Representation |
| tech.reinforcement-learning | T2.3 | Reinforcement Learning |
| tech.model-alignment | T2.3 | Model Alignment |
| tech.generative-models | T2.4 | Generative Models |
| tech.speech-models | T2.4 | Speech & Audio Models |
| tech.graph-neural-networks | T2.4 | Graph Neural Networks |
| tech.distributed-systems | T3.1 | Distributed Systems |
| tech.model-compression | T3.3 | Model Compression |
| tech.gpu-clusters | T3.4 | GPU Cluster Infrastructure |
| tech.capacity-management | T3.4 | Capacity & SLO Management |
| tech.inference-economics | T3.4 | Inference Cost Optimization |
| tech.llm-api | T4.1 | LLM API Integration |
| tech.agent-runtime | T4.3 | Agent Runtime |
| tech.workflow-orchestration | T4.3 | Workflow Orchestration |
| tech.computer-use | T4.4 | Computer-Use Agents |
| tech.interpretability | T5.3 | Interpretability |
| tech.safety | T5.3 | AI Safety & Alignment Assurance |
| tech.fairness | T5.3 | Fairness & Responsible AI |
| tech.product-design | T6.2 | AI Product Design |
| tech.human-ai-interaction | T6.2 | Human-AI Interaction |
| tech.workflow-redesign | T6.3 | Workflow & Business Process Redesign |
| tech.adoption-change | T6.3 | AI Adoption & Change Management |
| tech.ai-economics | T6.3 | AI Economics & ROI |
| tech.ai-native-org | T6.3 | AI-Native Organizations |

</details>

주제가 겹쳐도 대체 가능한 수업으로 단정하지 않는다. 학기와 수행 산출물, 깊이, 필수 여부를 함께 비교한다.

<details>
<summary>0.1.0 대비 기존 판정 변경</summary>

| 판정 | 강의와 학기 | 기술 | 이전 | 현재 | 직접 근거 |
| --- | --- | --- | --- | --- | --- |
| coverage.0001 | CS 224N 2026 winter | Transformers & Attention | L3 / evidence_supported | L3 / evidence_supported | [ev.cs224n.transformer](https://web.stanford.edu/class/cs224n/assignments_w26/a3.pdf) (Assignment 3, part 3; PDF heading Winter 2026; PDF p.1,4,5,6) |
| coverage.0002 | CS 224N 2026 winter | Model Evaluation | L3 / provisional | L3 / evidence_supported | [ev.r2.cs224n.archive](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/) (heading Winter 2026; Schedule A4 links); [ev.r2.cs224n.a4](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/assignments_w26/a4.pdf) (A4 parts 2–4; fixed-archive association; cover/body mismatch remains; PDF p.1,3,4,5,6); [ev.r2.cs224n.a4-code](https://web.stanford.edu/class/cs224n/assignments_w26/a4.zip) (ZIP cs224n-A4-student/README.md and task modules) |
| coverage.0003 | CS 224N 2026 winter | LLM-as-a-Judge | L3 / provisional | L3 / evidence_supported | [ev.r2.cs224n.archive](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/) (heading Winter 2026; Schedule A4 links); [ev.r2.cs224n.a4](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/assignments_w26/a4.pdf) (A4 parts 2–4; fixed-archive association; cover/body mismatch remains; PDF p.1,3,4,5,6); [ev.r2.cs224n.a4-code](https://web.stanford.edu/class/cs224n/assignments_w26/a4.zip) (ZIP cs224n-A4-student/README.md and task modules) |
| coverage.0004 | CS 224N 2026 winter | Security Evaluation & Red Teaming | L3 / provisional | L3 / evidence_supported | [ev.r2.cs224n.archive](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/) (heading Winter 2026; Schedule A4 links); [ev.r2.cs224n.a4](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/assignments_w26/a4.pdf) (A4 parts 2–4; fixed-archive association; cover/body mismatch remains; PDF p.1,3,4,5,6); [ev.r2.cs224n.a4-code](https://web.stanford.edu/class/cs224n/assignments_w26/a4.zip) (ZIP cs224n-A4-student/README.md and task modules) |
| coverage.0005 | CS 336 2026 spring | Tokenization | L3 / evidence_supported | L3 / evidence_supported | [ev.cs336.basics](https://raw.githubusercontent.com/stanford-cs336/assignment1-basics/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf) (Assignment 1 v26.0.3, overview; PDF p.1) |
| coverage.0006 | CS 336 2026 spring | Transformers & Attention | L3 / evidence_supported | L3 / evidence_supported | [ev.cs336.basics](https://raw.githubusercontent.com/stanford-cs336/assignment1-basics/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf) (Assignment 1 v26.0.3, overview; PDF p.1) |
| coverage.0007 | CS 336 2026 spring | Training Optimization | L3 / evidence_supported | L3 / evidence_supported | [ev.cs336.basics](https://raw.githubusercontent.com/stanford-cs336/assignment1-basics/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf) (Assignment 1 v26.0.3, overview; PDF p.1) |
| coverage.0008 | CS 336 2026 spring | Pretraining | L3 / evidence_supported | L3 / evidence_supported | [ev.cs336.basics](https://raw.githubusercontent.com/stanford-cs336/assignment1-basics/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf) (Assignment 1 v26.0.3, overview; PDF p.1) |
| coverage.0014 | CS 336 2026 spring | Data Collection & Processing | L3 / evidence_supported | L3 / evidence_supported | [ev.cs336.data](https://raw.githubusercontent.com/stanford-cs336/assignment4-data/0555bea66369872d912652debf10b115ca0688c8/cs336_assignment4_data.pdf) (Assignment 4 v26.0.1, overview; PDF p.1,2) |
| coverage.0015 | CS 336 2026 spring | Data Curation & Filtering | L3 / evidence_supported | L3 / evidence_supported | [ev.cs336.data](https://raw.githubusercontent.com/stanford-cs336/assignment4-data/0555bea66369872d912652debf10b115ca0688c8/cs336_assignment4_data.pdf) (Assignment 4 v26.0.1, overview; PDF p.1,2) |
| coverage.0016 | CS 336 2026 spring | Deduplication | L3 / evidence_supported | L3 / evidence_supported | [ev.cs336.data](https://raw.githubusercontent.com/stanford-cs336/assignment4-data/0555bea66369872d912652debf10b115ca0688c8/cs336_assignment4_data.pdf) (Assignment 4 v26.0.1, overview; PDF p.1,2) |
| coverage.0017 | CS 336 2026 spring | Data Engineering & Pipelines | L3 / evidence_supported | L3 / evidence_supported | [ev.cs336.data](https://raw.githubusercontent.com/stanford-cs336/assignment4-data/0555bea66369872d912652debf10b115ca0688c8/cs336_assignment4_data.pdf) (Assignment 4 v26.0.1, overview; PDF p.1,2) |
| coverage.0018 | CS 336 2026 spring | Reasoning RL & GRPO | L3 / evidence_supported | L3 / evidence_supported | [ev.cs336.rl](https://raw.githubusercontent.com/stanford-cs336/assignment5-alignment/c2734a26308710949fe13226960a1e8cece94b7e/cs336_spring2026_assignment5_alignment.pdf) (Assignment 5 v26.0.0, overview / introduction; PDF p.1,2) |
| coverage.0019 | CS 336 2026 spring | Prompt & Context Engineering | L3 / evidence_supported | L3 / evidence_supported | [ev.cs336.rl](https://raw.githubusercontent.com/stanford-cs336/assignment5-alignment/c2734a26308710949fe13226960a1e8cece94b7e/cs336_spring2026_assignment5_alignment.pdf) (Assignment 5 v26.0.0, overview / introduction; PDF p.1,2) |
| coverage.0020 | CS 336 2026 spring | Scaling Laws | L1 / evidence_supported | L3 / evidence_supported | [ev.r2.cs336.scaling](https://raw.githubusercontent.com/stanford-cs336/assignment3-scaling/03e9372992e913061b9e78b5cfcb62ad8a87de35/cs336_assignment3_scaling.pdf) (A3 v26.0.5, overview / Scaling Laws Review; PDF p.1,2,3) |
| coverage.0021 | CME 295 2026 autumn | Pretraining | L2 / evidence_supported | L2 / evidence_supported | [ev.cme295.adaptation](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf) (Lecture 3: training and adaptation; PDF p.11,12,42,43,53,54,55,70,71,87,88,128,129) |
| coverage.0022 | CME 295 2026 autumn | Supervised Fine-Tuning | L2 / evidence_supported | L2 / evidence_supported | [ev.cme295.adaptation](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf) (Lecture 3: training and adaptation; PDF p.11,12,42,43,53,54,55,70,71,87,88,128,129) |
| coverage.0023 | CME 295 2026 autumn | LoRA | L2 / evidence_supported | L2 / evidence_supported | [ev.cme295.adaptation](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf) (Lecture 3: training and adaptation; PDF p.11,12,42,43,53,54,55,70,71,87,88,128,129) |
| coverage.0024 | CME 295 2026 autumn | RLHF | L2 / evidence_supported | L2 / evidence_supported | [ev.cme295.adaptation](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf) (Lecture 3: training and adaptation; PDF p.11,12,42,43,53,54,55,70,71,87,88,128,129) |
| coverage.0025 | CME 295 2026 autumn | Direct Preference Optimization | L2 / evidence_supported | L2 / evidence_supported | [ev.cme295.adaptation](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf) (Lecture 3: training and adaptation; PDF p.11,12,42,43,53,54,55,70,71,87,88,128,129) |
| coverage.0026 | CME 295 2026 autumn | Knowledge Distillation | L2 / evidence_supported | L2 / evidence_supported | [ev.cme295.adaptation](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf) (Lecture 3: training and adaptation; PDF p.11,12,42,43,53,54,55,70,71,87,88,128,129) |
| coverage.0027 | CME 295 2026 autumn | Tool Use & Function Calling | L1 / evidence_supported | L2 / evidence_supported | [ev.r2.cme295.l6](https://cme295.stanford.edu/slides/fall26-cme295-lecture6.pdf) (Fall 2026 Lecture 6; PDF p.16,55,69,88,89,100,115,133) |
| coverage.0028 | CME 295 2026 autumn | Model Context Protocol Integration | L1 / evidence_supported | L2 / evidence_supported | [ev.r2.cme295.l6](https://cme295.stanford.edu/slides/fall26-cme295-lecture6.pdf) (Fall 2026 Lecture 6; PDF p.16,55,69,88,89,100,115,133) |
| coverage.0029 | CME 295 2026 autumn | Agent Memory | L1 / evidence_supported | L2 / evidence_supported | [ev.r2.cme295.l6](https://cme295.stanford.edu/slides/fall26-cme295-lecture6.pdf) (Fall 2026 Lecture 6; PDF p.16,55,69,88,89,100,115,133) |
| coverage.0030 | CME 295 2026 autumn | LLM-as-a-Judge | L1 / evidence_supported | L2 / evidence_supported | [ev.r2.cme295.l7](https://cme295.stanford.edu/slides/fall26-cme295-lecture7.pdf) (Fall 2026 Lecture 7; PDF p.31,34,39,45,63,68,74,84) |
| coverage.0031 | CME 295 2026 autumn | Agent Evaluation | L1 / evidence_supported | L2 / evidence_supported | [ev.r2.cme295.l7](https://cme295.stanford.edu/slides/fall26-cme295-lecture7.pdf) (Fall 2026 Lecture 7; PDF p.31,34,39,45,63,68,74,84) |
| coverage.0034 | CME 296 2026 spring | Vision Models | L1 / evidence_supported | L2 / evidence_supported | [ev.r2.cme296.l4](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf) (Spring 2026 Lecture 4; PDF p.55,66,72,79,104,116); [ev.r2.cme296.l5](https://cme296.stanford.edu/slides/spring26-cme296-lecture5.pdf) (Spring 2026 Lecture 5; PDF p.25,43,51,80,85,115) |
| coverage.0035 | CME 296 2026 spring | Model Evaluation | L1 / evidence_supported | L2 / evidence_supported | [ev.r2.cme296.l7](https://cme296.stanford.edu/slides/spring26-cme296-lecture7.pdf) (Spring 2026 Lecture 7; PDF p.23,35,38,52,53,58,97,103,109,118) |
| coverage.0037 | CS 349E 2026 autumn | Distributed Inference | L1 / evidence_supported | L2 / evidence_supported | [ev.cs349e.schedule](https://cs349e.github.io/) (Lectures 3–15); [ev.r2.cs349e-inference](https://jax-ml.github.io/scaling-book/inference/) (Prefill / Generation / Sharding KV cache / Inference engine / Appendix D); [ev.r2.cs349e-sharding](https://jax-ml.github.io/scaling-book/sharding/) (Sharded matmul cases / tensor-parallel worked problems) |
| coverage.0038 | CS 349E 2026 autumn | Prefill, Decode & Disaggregation | L1 / evidence_supported | L2 / evidence_supported | [ev.cs349e.schedule](https://cs349e.github.io/) (Lectures 3–15); [ev.r2.cs349e-inference](https://jax-ml.github.io/scaling-book/inference/) (Prefill / Generation / Sharding KV cache / Inference engine / Appendix D); [ev.r2.cs349e-sharding](https://jax-ml.github.io/scaling-book/sharding/) (Sharded matmul cases / tensor-parallel worked problems) |
| coverage.0039 | CS 349E 2026 autumn | Speculative Decoding | L1 / evidence_supported | L2 / evidence_supported | [ev.cs349e.schedule](https://cs349e.github.io/) (Lectures 3–15); [ev.r2.cs349e-inference](https://jax-ml.github.io/scaling-book/inference/) (Prefill / Generation / Sharding KV cache / Inference engine / Appendix D); [ev.r2.cs349e-sharding](https://jax-ml.github.io/scaling-book/sharding/) (Sharded matmul cases / tensor-parallel worked problems) |
| coverage.0040 | CS 349E 2026 autumn | KV Cache Management | L1 / evidence_supported | L2 / evidence_supported | [ev.cs349e.schedule](https://cs349e.github.io/) (Lectures 3–15); [ev.r2.cs349e-inference](https://jax-ml.github.io/scaling-book/inference/) (Prefill / Generation / Sharding KV cache / Inference engine / Appendix D); [ev.r2.cs349e-sharding](https://jax-ml.github.io/scaling-book/sharding/) (Sharded matmul cases / tensor-parallel worked problems) |
| coverage.0043 | CS 329Z 2026 autumn | Retrieval-Augmented Generation | L3 / evidence_supported | L3 / evidence_supported | [ev.r2.cs329z.retrieval](https://raw.githubusercontent.com/cs329z/assignment1-harness/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) (HW1 problems 3–4; PDF p.8,9,10) |
| coverage.0044 | CS 329Z 2026 autumn | Tool Use & Function Calling | L3 / evidence_supported | L3 / evidence_supported | [ev.r2.cs329z.protocol](https://raw.githubusercontent.com/cs329z/assignment1-harness/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) (HW1 problems 5–7; PDF p.11,12,13,14) |
| coverage.0045 | CS 329Z 2026 autumn | Agent Harness | L3 / evidence_supported | L3 / evidence_supported | [ev.r2.cs329z.protocol](https://raw.githubusercontent.com/cs329z/assignment1-harness/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) (HW1 problems 5–7; PDF p.11,12,13,14) |
| coverage.0046 | CS 329Z 2026 autumn | Agent Memory | L3 / evidence_supported | L3 / evidence_supported | [ev.r2.cs329z.memory](https://raw.githubusercontent.com/cs329z/assignment1-harness/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) (HW1 problems 11–12; PDF p.19,20) |
| coverage.0047 | CS 329Z 2026 autumn | Human-in-the-Loop Systems | L3 / evidence_supported | L3 / evidence_supported | [ev.r2.cs329z.guardrails](https://raw.githubusercontent.com/cs329z/assignment1-harness/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) (HW1 problems 13–14; PDF p.20,21,22) |
| coverage.0048 | CS 329Z 2026 autumn | Agent Evaluation | L3 / evidence_supported | L3 / evidence_supported | [ev.cs329z.homework](https://cs329z.stanford.edu/logistics.html) (Coursework: HW1 / HW2) |
| coverage.0049 | CS 329Z 2026 autumn | LLM-as-a-Judge | L3 / evidence_supported | L3 / evidence_supported | [ev.cs329z.homework](https://cs329z.stanford.edu/logistics.html) (Coursework: HW1 / HW2) |
| coverage.0050 | CS 329Z 2026 autumn | Error Analysis | L3 / evidence_supported | L3 / evidence_supported | [ev.cs329z.homework](https://cs329z.stanford.edu/logistics.html) (Coursework: HW1 / HW2) |
| coverage.0054 | CS 224V 2026 autumn | Knowledge Applications | L1 / evidence_supported | L2 / evidence_supported | [ev.r2.cs224v.graphs](https://web.stanford.edu/class/cs224v/lectures_2026/l-agentic.pdf) (Lecture 6: Graphs and Tables; PDF p.2,3,4,5) |
| coverage.0055 | CS 224V 2026 autumn | Long-Horizon Agents | L1 / evidence_supported | L2 / evidence_supported | [ev.r2.cs224v.long](https://web.stanford.edu/class/cs224v/lectures_2026/I-sliders.pdf) (Lecture 10: SLIDERS; PDF p.1,2,4,40,45,47,48) |
| coverage.0057 | CS 329A 2025 autumn | Self-Improving Agents | L1 / evidence_supported | L2 / evidence_supported | [ev.cs329a.schedule](https://cs329a.stanford.edu/) (Schedule / Homework Assignments / Research Projects); [ev.r2.cs329a-reading-ai-scientist](https://arxiv.org/pdf/2408.06292v1) (AI Scientist workflow; 2025-10-13 reading; PDF p.1,2,3,4) |
| coverage.0058 | CS 329A 2025 autumn | Planning & Reasoning | L1 / evidence_supported | L2 / evidence_supported | [ev.cs329a.schedule](https://cs329a.stanford.edu/) (Schedule / Homework Assignments / Research Projects); [ev.r2.cs329a-reading-planning](https://arxiv.org/pdf/2310.04406) (LATS method and Algorithm 1; 2025-10-06 reading; PDF p.2,4,15) |
| coverage.0059 | CS 329A 2025 autumn | Coding Agent Engineering | L1 / evidence_supported | L1 / evidence_supported | [ev.cs329a.schedule](https://cs329a.stanford.edu/) (Schedule / Homework Assignments / Research Projects) |
| coverage.0060 | CS 329A 2025 autumn | Agent Memory | L1 / evidence_supported | L2 / evidence_supported | [ev.cs329a.schedule](https://cs329a.stanford.edu/) (Schedule / Homework Assignments / Research Projects); [ev.r2.cs329a-reading-memgpt](https://arxiv.org/pdf/2310.08560) (MemGPT architecture; 2025-11-07 reading; PDF p.1,2,3,4) |
| coverage.0061 | CS 329A 2025 autumn | Agent Evaluation | L1 / evidence_supported | L1 / evidence_supported | [ev.cs329a.schedule](https://cs329a.stanford.edu/) (Schedule / Homework Assignments / Research Projects) |
| coverage.0062 | CS 321M 2026 spring | Measurement Validity | L3 / evidence_supported | L3 / evidence_supported | [ev.r2.cs321m.validity](https://drive.google.com/file/d/1AhbuZ8I8jB8a3B1j_jB69sCkTvRLBitK/view) (Validity Analysis, sections 2–4; PDF p.1,2,3,4,5) |
| coverage.0063 | CS 321M 2026 spring | Predictive Measurement Models | L3 / evidence_supported | L3 / evidence_supported | [ev.r2.cs321m.competition](https://drive.google.com/file/d/1u-DZASH-PyuGUOolwFVjR8IFGBI1cWRR/view) (Competition sections 1–3, Grading 3.1; PDF p.1,2,3,4,5) |
| coverage.0066 | STATS 357 2026 spring | Model Evaluation | L1 / evidence_supported | L2 / evidence_supported | [ev.stats357.schedule](https://tijana-zrnic.github.io/stats357/) (Syllabus / Logistics); [ev.r2.stats357-reading-cv](https://arxiv.org/pdf/2104.00673) (Sections 2–4; course reading [2]; PDF p.2,3,11,12,13) |
| coverage.0067 | STATS 357 2026 spring | Measurement Validity | L1 / evidence_supported | L2 / evidence_supported | [ev.stats357.schedule](https://tijana-zrnic.github.io/stats357/) (Syllabus / Logistics); [ev.r2.stats357-reading-validity](https://arxiv.org/pdf/2505.10573) (Validity-centered framework; course reading [6]; PDF p.4,6,9,10,12) |
| coverage.0068 | STATS 357 2026 spring | Distribution Shift & Robustness | L1 / evidence_supported | L2 / evidence_supported | [ev.stats357.schedule](https://tijana-zrnic.github.io/stats357/) (Syllabus / Logistics); [ev.r2.stats357-reading-shift](https://arxiv.org/pdf/2106.00170) (Adaptive Conformal Inference; course reading [12]; PDF p.1,2,3,4) |
| coverage.0069 | STATS 357 2026 spring | Statistical Reliability | L1 / evidence_supported | L2 / evidence_supported | [ev.stats357.schedule](https://tijana-zrnic.github.io/stats357/) (Syllabus / Logistics); [ev.r2.stats357-reading-cv](https://arxiv.org/pdf/2104.00673) (Sections 2–4; course reading [2]; PDF p.2,3,11,12,13) |
| coverage.0076 | MS&E 203 2026 autumn | LLM API Integration | L3 / evidence_supported | L3 / evidence_supported | [ev.mse203.onboarding](https://www.msande203.com/syllabus/) (Onboarding Module 2) |
| coverage.0077 | CS 146S 2026 autumn | Development Context & Repository Readiness | L3 / evidence_supported | L3 / evidence_supported | [ev.r2.cs146s.context](https://github.com/mihail911/modern-software-dev-assignments/blob/df18839a8174ca57edad89c03948bd295459c9c0/week4/assignment.md) (Week 4 Parts I–III); [ev.cs146s.context](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week1/assignment.md) (Parts I–V) |
| coverage.0078 | CS 146S 2026 autumn | Agent-Assisted Coding | L3 / evidence_supported | L3 / evidence_supported | [ev.cs146s.context](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week1/assignment.md) (Parts I–V) |
| coverage.0080 | CS 146S 2026 autumn | Authentication & OAuth Integration | L3 / evidence_supported | L3 / evidence_supported | [ev.cs146s.mcp](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week2/assignment.md) (Parts I–IV) |
| coverage.0081 | CS 146S 2026 autumn | Reusable Agent Skills | L3 / evidence_supported | L3 / evidence_supported | [ev.cs146s.skills](https://raw.githubusercontent.com/mihail911/modern-software-dev-assignments/df18839a8174ca57edad89c03948bd295459c9c0/week3/assignment.md) (Parts I–III) |
| coverage.0082 | CS 193V 2026 autumn | Agent-Assisted Coding | L3 / evidence_supported | L3 / evidence_supported | [ev.cs193v.iteration](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a2/) (Steps 2–3) |
| coverage.0083 | CS 193V 2026 autumn | Requirements Engineering | L3 / evidence_supported | L3 / evidence_supported | [ev.cs193v.iteration](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a2/) (Steps 2–3); [ev.r2.cs193v.research](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/) (A4 Steps 2–6); [ev.r2.cs193v.design](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a5/) (A5 Steps 2–6) |
| coverage.0084 | CS 193V 2026 autumn | Testing & Verification | L3 / evidence_supported | L3 / evidence_supported | [ev.cs193v.testing](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a3/) (Steps 3–7) |
| coverage.0085 | CME 295 2026 autumn | LLM Fundamentals | L2 / evidence_supported | L2 / evidence_supported | [ev.cme295.adaptation](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf) (Lecture 3: training and adaptation; PDF p.11,12,42,43,53,54,55,70,71,87,88,128,129) |

</details>

원문과 학기별 근거, 이전 데이터는 JSON과 history에 보존한다. [조사 및 판정 기준](../RESEARCH_GUIDE.md), [데이터 계약](../DATA_MODEL.md), [학습자 안내](../../docs/pathways/agent-engineer.md)에서 목적에 맞는 상세 자료로 이동한다.
