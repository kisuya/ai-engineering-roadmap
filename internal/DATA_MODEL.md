# 데이터 모델 v1.7.0

## 설계 원칙

JSON을 기준 데이터로 사용한다. 지금 단계에는 DB, ORM을 추가하지 않는다. 모든 주요 레코드는 고유 `id`, 정수 `version`, `updated_at`을 가지며 ID는 표시 이름, 분류가 바뀌어도 유지한다. 학기별 offering과 직접 근거를 독립시켜 향후 여러 대학, 여러 시점의 강의를 비교할 수 있게 한다.

`null`은 미확인/아직 추정하지 않음을 나타낸다. `[]`는 현재 등록된 항목이 없다는 뜻이며 실제로 존재하지 않음을 입증하지 않는다. 값이 미확인인데 0, 임의 교수자, 추정 학점을 채우지 않는다.

## 파일 배치

README와 `docs/`는 전체 지도, 분야별 상세와 커리큘럼, 품질 요건과 학습 안내를 제공한다. `internal/`에는 기준 데이터와 출처, 관리 문서와 강사 안내, 조사 보고서, 생성 도구와 검사, 필요한 이력을 모은다. 폴더 정리 단계에서는 데이터 0.6.2와 스키마 1.5.0, 모든 레코드와 ID를 유지했다. 0.7.0에서는 기존 데이터를 보존하며 교육 단위 개체를 추가했다.

출처와 근거는 `internal/data/evidence/stanford/`에 합쳤다. 기준 JSON 24개와 이전 데이터 및 최초 요청 14개의 SHA256을 이전 위치의 파일과 대조했다. 위치 변경 기록과 중간 문서 및 조사 원문의 보관 방식은 [이력 보관 기준](history/README.md)에 있다.

0.8.0에서는 기존 분류와 검증 판정을 유지하며 학습 목차용 Study Step 개체를 추가했다. 기준 JSON은 26개이고 스키마는 1.7.0이다.

## 개체와 저장 위치

| 개체 | 기준 파일 | 주요 의미 |
| --- | --- | --- |
| Areas | `internal/data/framework/areas.json` | F0, F1/F2, T1~T6, 세부 영역과 선택 도메인 준비 영역 |
| Requirements | `internal/data/framework/requirements.json` | Q1~Q6의 정의 |
| Requirement Profiles | `internal/data/framework/requirement_profiles.json` | 기반/트랙 × Q의 목표 깊이, 산출물 |
| Technologies | `internal/data/technologies/technologies.json` | 기술 이름, 정의, 주 영역, 별칭, 독립 태그 |
| Competencies | `internal/data/competencies/competencies.json` | 기술별 수행, 평가 산출물, L1~L4, 선수역량 |
| Dependencies | `internal/data/dependencies/dependencies.json` | 타입, 방향, 범위를 가진 기술/영역 간 관계 |
| Facets | `internal/data/domains/facets.json` | Domain/Modality와 선택 시 추가되는 선수 기술 |
| Courses | `internal/data/courses/courses.json` | 기관 내부의 안정적인 강의 identity와 교차 코드 |
| Course Offerings | `internal/data/courses/offerings.json` | 특정 학기의 강의명, 교수자, 학점, 선수조건, 자료, 운영 상태 |
| Course Coverage | `internal/data/coverage/coverage.json` | offering × technology × 필수 여부의 깊이 판정 |
| Sources | `internal/data/evidence/stanford/sources.json` | URL, 권위, 접근, 조회일, 응답 해시, revision |
| Evidence | `internal/data/evidence/stanford/claims.json` | 특정 주장, 자료 위치, 학기 연결, 지원 깊이 |
| Learning Pathways | `internal/data/roadmaps/pathways.json` | 역할, 입학 수준, 모듈, Q, 도메인, 수료 기준 |
| Curriculum Modules | `internal/data/modules/modules.json` | competency 목표, 참고 offering, 선수 진단, 자료 근거, 실습, 평가, 시간 추정 |
| Content Units | `internal/data/education/content_units.json` | 재사용할 주제별 목표와 해설, 실습안, 자료의 확인 범위와 교육 배치 |
| Study Steps | `internal/data/education/study_steps.json` | 분야별 학습 목차, 세부 주제와 기술 및 본문 연결, 학기별 Syllabus 근거 |
| Gaps | `internal/data/gaps/gaps.json` | 범위가 명시된 부족, 미확인, 자체 보강 제안 |
| Research Issues | `internal/data/research_issues.json` | 불일치, 미해결 쟁점, 다음 검증 행동 |
| Research Reviews | `internal/data/research_reviews.json` | 쟁점별 재확인, 강의별 자료 검토, 시도 결과, 남은 질문 |
| Metadata | `internal/data/metadata.json` | 데이터/스키마 버전, 기준일, 조사 범위 |
| Universal Competencies | `internal/data/education/universal_competencies.json` | F0의 관찰 가능한 행동, 산출물과 기술 역량 연결 |
| Proficiency Levels | `internal/data/education/proficiency_levels.json` | 과업별 P1~P5 성취 목표, 연령 및 L 깊이와 별개 |
| Learner Profiles | `internal/data/education/learner_profiles.json` | 학습 맥락별 목표와 진단, 조합 예시와 지원 |
| Instructional Methods | `internal/data/education/instructional_methods.json` | 교수법 선택, 수업과 피드백, 평가와 근거의 범위 |
| Education References | `internal/data/education/references.json` | 교육 프레임워크와 연구 원문, 읽은 범위와 적용 한계 |
| Learner Evidence | `internal/data/education/learner_evidence.json` | 실제 개인의 평가와 관찰, 산출물과 도움 기록. 현재 빈 배열 |

## 연결

```mermaid
erDiagram
    Course ||--o{ Offering : has
    Course ||--|{ CourseCode : preserves
    Offering ||--o{ Coverage : supports
    Technology ||--o{ Coverage : receives
    Technology ||--o{ Competency : defines
    Coverage }o--|{ Evidence : justified_by
    Source ||--o{ Evidence : locates
    Evidence }o--o{ Offering : applies_to
    Technology ||--o{ Dependency : source_or_target
    CurriculumModule }o--|{ Competency : targets
    LearningPathway }o--|{ CurriculumModule : includes
    ContentUnit }o--|{ Technology : explains
    ContentUnit }o--|{ Coverage : selects_material
    ContentUnit }o--o{ LearningPathway : placed_in
    ContentUnit }o--o{ CurriculumModule : reused_by
    UniversalCompetency }o--o{ Competency : connects
    CurriculumModule }o--o{ UniversalCompetency : learner_targets
    CurriculumModule }o--o{ LearnerProfile : adapts_for
    LearnerEvidence }o--|| CurriculumModule : records
    LearnerEvidence }o--|| ProficiencyLevel : assesses
```

CourseCode는 `course.all_codes`로 내장 저장한다. 다대다 관계는 ID 배열 또는 Coverage/Dependency 같은 독립 개체로 표현하며, 이후 관계형 DB의 조인 테이블로 옮길 수 있다. 도메인/모달리티 태그는 강의와 기술에 독립 적용한다. 모듈은 competency ID와 목표 depth를 가리켜 기술명 변경과 분리한다.

## 핵심 필드 계약

**Area.learning_outline**: 1.3에 추가한 선택 필드다. 기반과 전문 트랙의 학습 목표 `goal`, 역할 예시 `role`, 권장 단계 `stages`, 통합 프로젝트 `capstone`을 담는다. 각 단계는 `name`, `technology_ids`, 학습 결과 `outcome`을 가진다. 현재 F1/F2와 T1~T6에 작성한 여덟 개 개요는 교육 설계 제안이며 정식 강의나 완성된 역할별 과정으로 등록하지 않는다.

단계에 연결한 기술은 다른 트랙에서 가져올 수 있다. 이 순서는 학습 내용을 조합하기 위한 권장이며 기술의 `requires`, 공식 선수과목, 실제 강의 커버리지를 만들거나 바꾸지 않는다. 도메인과 모달리티도 기존 독립 축을 유지한다. 기술 참조와 적용 가능한 Area 종류를 검사한다.

**Metadata.institution_scope**: 현재 등록한 대학 강의 자료의 조사 범위다. 전체 기술 지도나 커리큘럼의 범위를 제한하지 않는다. 자료를 선택할 때는 기술별 학습 목표와 실습 요구를 먼저 정한다.

**Content Unit**: 1.6에 추가한 교육 본문 개체다. `primary_area_id`와 `technology_ids`는 설명의 분류와 범위이며 `placements`는 교육 편성 제안이다. 같은 단위가 여러 경로와 모듈에서 다른 부분과 깊이로 사용될 수 있다. 분류나 편성을 새로운 기술 선수관계로 바꾸지 않는다.

- `goals`, `explanations`, `review_questions`는 자체 작성한 목표와 해설, 이해 질문이다. 문장 전체를 강의의 공식 설명이나 직접 인용으로 표시하지 않는다.
- `prerequisite_technology_ids`는 대상 기술의 직접 구현 설계에서 참고하는 기술이다. 기술 내부 구현과 API 활용에서 필요한 깊이는 다를 수 있으므로 `placements.selection`과 기존 모듈의 진입 진단으로 선택 범위를 좁힌다. 원 강의의 공식 선수조건과 별개이며 새 requires를 생성하지 않는다.
- `coverage_ids`는 대상 기술과 일치하는 공개된 evidence_supported 판정만 연결한다. `pending_coverage_ids`는 예정 또는 미확정 판정을 따로 보존하며 확인된 학습 자료로 출력하지 않는다. 깊이와 필수, 선택 및 조건부 상태는 원 판정에서 가져온다.
- `practice.basis=design_proposal`은 자체 실습안이다. 과제와 평가 산출물, 확인 기준은 원 강의가 요구한 과제와 구별한다. 우리의 구현 실습안을 붙여도 강의의 L1/L2 판정을 L3로 올리지 않는다.
- `worked_example.provenance=synthetic_design_example`은 입력, 처리 단계와 기대 검사를 만든 합성 사례다. 실행 결과나 실제 학습자 증거로 저장하지 않는다.
- `placements`는 경로, 교육 블록과 순서, 핵심 및 보충과 선택 심화, 선택 범위와 모듈을 담는다. 모듈 참조는 해당 경로의 기존 모듈에 한정한다. Agent Engineer의 API 활용에 모델 사전훈련 구현을 일괄 추가하지 않는다.
- `development_level`은 구성 초안, 사례 초안, 소개 자료를 연결한 목차의 차이다. `status=curriculum_design_proposal`, `validation_status=not_piloted`를 유지하고 `remaining_work`에 보강 범위를 기록한다. 수업 운영 시간이나 실제 교육 효과는 아직 확인하지 않았다.

교육 본문은 `docs/topics/README.md` 한 문서로 생성한다. 기술 카드와 역할별 편성, 기존 Agent Engineer 모듈에서 같은 본문의 anchor로 연결한다. 강사용 작성 틀은 [강사용 안내](INSTRUCTOR_GUIDE.md#content-template)에 있다.

본문의 외부 선수지식은 기존 requires를 대상 기술별로 나누고 최소 깊이와 함께 표시한다. 한 단위에 함께 들어간 심화 기술의 선수지식을 기본 기술의 공통 조건으로 확장하지 않는다. 역할별 편성 anchor는 해당 details 본문에 두어 직접 연결 시 내용을 펼칠 수 있게 한다. 학습자 문서의 GitHub PDF 링크는 같은 저장소와 고정 revision의 파일 보기 주소로 표시한다. Source의 원래 URL과 해시 및 locator는 유지한다.

**Area.kind=universal_foundation**: F0를 추가하는 별도 종류다. 기존 foundation은 F1/F2 두 개이며 트랙은 T1~T6을 유지한다. F0의 하위 영역은 F0.1~F0.6이고 범용 행동은 기술 Technology와 분리한다.

**Universal Competency**: area_id, 관찰 행동, 평가 산출물과 Q 연결을 가진다. technical_competency_ids는 후속 전문 기술의 활용 연결이며 기술의 requires가 아니다. 이 18개 레코드에 L1~L4를 부여하거나 기술 커버리지를 자동 생성하지 않는다.

**Proficiency Level / Learner Profile**: P1~P5는 자체 성취 모델이다. 학습 맥락의 example_proficiency_ids는 조합 예시이며 연령별 하한이나 상한이 아니다. 실제 평가는 특정 역량과 과업에 한정한다. L 깊이에서 P 수준을 계산하는 환산표는 제공하지 않는다.

1.5에서는 Learner Profile의 deprecated 상태와 scope_note를 추가했다. 현재 성인 교육의 여섯 맥락을 사용하고 제외한 두 프로필의 ID와 내용은 이력 조회를 위해 유지한다. deprecated에는 scope_note를 요구하며 현재 Module과 Pathway에서 참조할 수 없다. 안내에는 현재 사용하는 프로필만 출력한다.

**Education Reference / Instructional Method**: 실제 읽은 교육 자료의 발행연도, URL, 조회일, SHA256, review_scope와 locator, authority_basis와 적용 한계를 보존한다. hash_representation은 HTTP bytes와 웹 도구가 반환한 UTF-8 텍스트를 구분한다. 이 조회일도 Asia/Seoul 기준이다. 학교 자료와 성인 수업, 교수법의 설명과 효과 검증을 구분한다. Method는 대상 조정과 활동, 피드백과 평가를 제안하고 Reference를 가리킨다. 선택 필드 design_connections는 원문의 구성 개념을 현재 Area에 연결하는 자체 분석이며 각 연결의 상태는 design_proposal이다. 공식 분류나 수준의 동등성으로 해석하지 않는다.

**Course**: `institution_id`가 대학의 namespace다. `canonical_code`와 `all_codes`의 교차 별칭은 같은 기관 내에서 다른 course와 중복되지 않는다. `catalog_title`은 확인 시점의 카탈로그 명칭이며 실제 학기 제목은 offering에 남긴다. `history_completeness`와 `latest_reviewed_offering_id`를 별도 관리한다.

**Offering**: `course_id`, `academic_year`, `year`, `quarter`로 학기를 식별하고 `class_number`를 보존한다. units는 min/max이며 이전 학기의 값을 후속 운영에 복사하지 않는다. prerequisites는 status, all/any 논리, course_code/skill/recommended/equivalent 등 원문 표현을 보존한다. 코드만 등장한 선수과목은 아직 검증된 course entity로 자동 생성하지 않는다.

**Technology**: `area_id`는 주 소유 분류이고 related_area_ids는 다른 영역의 사용 맥락이다. aliases와 supersedes를 유지한다. modality_ids/domain_ids는 트랙과 독립된 facet을 가리킨다.

**Coverage**: 필수 필드는 offering_id, technology_id, depth, evidence_ids, rationale, outcome_scope다. primary/supporting, required/optional/conditional, evidence_supported/provisional/planned, high/medium/low, published/planned는 서로 다른 축이다. requirement_ids는 해당 실습과 관련 있는 Q를 표시할 뿐 Q 전체 충족을 주장하지 않는다.

**Source/Evidence**: source가 문서와 취득 시점을 기록하고 evidence가 그 문서 안의 주장과 위치를 기록한다. `locator.pages`는 **1부터 시작하는 PDF 페이지**이며 슬라이드 내부 인쇄 번호와 구분한다. `maximum_supported_depth`와 `independent_research_verified`는 분석자의 검토 결과다. evidence.offering_ids는 그 근거를 적용할 수 있는 학기 범위를 명시한다.

1.1에는 source의 선택 필드 `hash_representation`, `content_version_date`, `content_version`을 추가했다. HTTP/PDF bytes 해시와 connector가 반환한 UTF-8 텍스트 해시를 구별한다. `primary_reading`은 수업이 지정한 원 저자 자료이며 source의 소유 기관과 이를 활용하는 Stanford offering은 다를 수 있다. evidence.kind=`reading`은 직접 읽은 원리 설명의 근거이며 구현 과제로 승격하지 않는다.

**Research Review**: review_type이 issue면 subject_id는 Research Issue, course면 Course를 가리킨다. reviewed_at, offering_ids, evidence_ids, findings, remaining_questions를 보존한다. result의 partially_resolved는 issue 자체의 resolved와 다르다. attempts에는 원문 URL, 접근 결과와 조사 한계를 기록하고, related_coverage_ids로 이번 판정 변경을 추적한다.

**Dependency**: source_id/target_id는 기술 또는 영역 ID다. requires의 minimum_depth는 필수이고, 분류, 권장 순서, 피드백은 별도 relation/scope로 다룬다. 부정확한 전역 필수관계를 만들지 않도록 직접 구현 competency의 범위에서 해석한다.

**Module/Pathway/Gap**: 모두 현재 design_proposal이다. estimated_hours는 근거가 없어 null이다. gap.scope_offering_ids를 비워 두어 대학 전체의 공백처럼 해석되게 만들지 않는다.

1.2에는 Module과 Pathway의 선택 필드 `learner_guidance`를 추가했다. 기존 18개 최상위 개체와 기술과 역량 분류는 유지한다. 학습자 안내를 제공하는 현재 6개 모듈과 경로 1개에 이 필드를 채웠다.

**Module.learner_guidance**:

- `summary`와 `readiness_check`: 학습 후 수행과 다음 단계 진입 판단이다.
- `prerequisite_module_ids`: 이 교육 설계에서 먼저 점검할 모듈이다. 기술 `requires`와 별도의 교육 관계이며 순환과 경로 순서를 검사한다.
- `entry_requirements`: competency ID, 진입 depth, 확인 방법, 미달 시 보충 행동이다. 이 실습 범위의 진단 제안이며, 대학의 공식 입학 조건이나 기술 전체의 선수관계 충족 판정으로 대체하지 않는다. 원리 심화의 F1 기술 의존관계는 그대로 보존한다.
- `materials`: 학습자용 표제, offering ID, evidence IDs, coverage IDs, 선택할 부분, 확인 한계다. 검증 근거는 같은 학기에 연결되어야 하며 예정 offering은 사용할 수 없다. coverage 연결은 해당 evidence로 뒷받침되는 공개 판정만 허용한다. `coverage_ids=[]`는 확인 자료를 참고하되 모듈 목표의 충족 판정을 새로 주장하지 않는 경우다.
- `practices`: 실습 표제, 근거 구분, 수행 단계, 평가 산출물, 통과 조건이다. `evidence_adaptation`은 위 자료의 요구를 활용해 재구성한 **교육 제안**으로, 연결된 자료의 evidence IDs가 필요하다. `design_proposal`은 자체 보강안으로 evidence IDs를 비우고 원 자료의 한계, 맥락은 materials에 둔다. 어느 값도 실제 학생의 수행을 뜻하지 않는다.
- `q_applications`: 해당 실습에서 학습자가 제출할 Q별 행동이다. 나열 여부가 기업 Q 전체의 충족을 뜻하지 않는다.

**Pathway.learner_guidance**: 통합 프로젝트의 제목, 범위와 학습 규칙을 둔다. 목표, 선수 진단, 실습, 평가, 순서는 설계 제안이고, 자료에서 확인한 교육 요구, 설명과 그 깊이 판정은 별도다. 자료의 검증 상태를 모듈 전체나 capstone 전체로 전파하지 않는다.

**Pathway.curriculum_outline**은 학습 맥락, 연결 분야, P 목표와 통합 프로젝트를 담는다. `outline_only`는 개요, `practice_criteria_available`은 필수 실습과 수준별 수료 기준, `module_guide_available`은 구체적인 모듈 안내까지 제공한다.

0.9.0의 스키마 1.8.0에서 `Pathway.completion_by_level`은 과정의 목표 P 수준마다 필수 연습, 혼자 수행할 과제, 제출물과 판정 기준을 한 번씩 기록한다. 공통 수료 조건은 `completion_criteria`에 둔다. 자체 설계한 수료 기준은 학습자의 실제 성취와 구분한다. `learner_guidance.pilot_lesson`은 학습자 실습지의 원문이다. 실행용 시작 코드와 합성 입력, 검사는 실습지에서 연결하며 강사용 완료 예제는 내부에 둔다.

모듈 실습의 `participation`은 해당 과정에서의 필수 또는 선택 여부다. `basis`는 참고 강의 과제를 각색했는지, 자체 설계했는지 나타낸다. 원 강의에서의 필수 여부와 교육 깊이는 기존 Coverage에 둔다.

**Module.education_design**: 1.4에 추가한 공통 교수학습 구조다. 기존 기술 targets의 depth는 L 목표로 유지한다. 별도의 learner_targets는 기술 competency 또는 F0 행동 ID와 P 목표를 연결한다. objectives는 해당 목표에서 activities와 assessments로 이어지고, 평가는 rubric과 산출물을 요구한다. 각 목표가 활동과 평가로 연결되고 루브릭이 같은 역량을 관찰하는지 검사한다.

- lesson_variants는 같은 목표에 대한 맥락별 진행안이다. 활동 ID, 강사와 학습자의 행동, 피드백과 시간 배분을 기록한다. planned_minutes는 수업 운영안이며 실증된 estimated_hours가 아니다.
- learner_materials와 practice_case, independent_case, transfer_case는 실습지와 합성 자료다. 수업 사례와 독립 및 전이 사례를 구분한다. instructor_answer_keys는 강사용 예시로 따로 출력하며 실제 학습자나 모델의 결과가 아니다.
- assessments는 진단, 형성, 수행, 독립과 유지 및 전이를 구분하고 AI 사용 조건과 필요한 결과물을 정한다. completion_criteria는 보충과 독립 수행, 항목별 조건을 연결한다.
- q_applications는 같은 Q1~Q6를 목표 과업의 책임에 맞춰 적용한다. F0의 L 프로필을 만들어 기존 48개 기술 프로필에 합치지 않는다.
- validation_status=design_reviewed_not_piloted는 문서 검토와 실제 수업을 구분한다. 교육 효과, 시간과 평가자 신뢰도는 별도 확인이 필요하다.

**Learner Evidence**: 현재 등록 결과는 없다. 향후 실제 기록에는 가명 learner_id, module_id와 lesson_variant_id, assessment_id, competency_id와 proficiency_id, 평가 시점 및 평가자, 산출물 URI와 SHA256, 루브릭별 관찰, AI 및 사람의 도움, 판정과 다음 행동을 요구한다. 해당 모듈과 평가에 없는 목표를 인증하지 않는다. demonstrated는 독립 또는 전이 평가의 실제 산출물과 관찰, 독립 설명과 해당 기준의 충족을 요구한다. 형성평가와 도움을 받은 실습은 독립 성취로 바꾸지 않는다. 하나의 행동 기록만으로 모듈 전체나 학습자 전체의 P 수준을 확정하지 않는다.

전체 구조와 트랙 간 연결은 메인 README에서 함께 보여준다. F, T, 도메인과 모달리티가 학습자의 네 파트다. 평가와 품질보증은 T5에서 학습하며 Q는 독립된 학습 파트가 아니다. F0/F1/F2와 여섯 트랙, 도메인 10개와 모달리티 7개는 개별 상세 페이지로 연결한다. 기존 Q1~Q6와 48개 Requirement Profile 레코드는 내부 기준으로 유지하며 각 F1/F2 및 T1~T6 페이지의 프로젝트 평가 표에 한 번씩 생성한다. 구현과 운영 자료는 Exemplar Technology의 기존 area_id 소속에 따라 연결하고 다른 분야의 자료로도 이어진다. 기술의 소속과 requires, 강의 커버리지는 바꾸지 않는다. 이전 Q 페이지와 README의 Q anchor는 T5의 품질보증 또는 해당 분야의 관련 절로 변환한다. 역할별 과정은 docs/pathways, 공통 본문과 기술 카드는 docs/topics에 유지하고 내부 조사 및 강사 운영 자료는 internal에 둔다.

트랙 페이지의 목표와 권장 단계 및 프로젝트는 기존 Area.learning_outline, 세부 영역은 Area.parent_id, 주제는 Content Unit에서 가져온다. 역할별 연결은 Pathway.curriculum_outline, 품질 요건은 기존 Requirement Profile을 사용한다. 단계에 포함된 기술이 뒤 단계의 기술을 requires로 참조할 때에는 필요한 최소 깊이와 해당 단계 링크를 표시한다. 분류나 권장 단계를 새로운 필수 선수관계로 저장하지 않는다. 기술 카탈로그와 주제별 본문에서 트랙 페이지로 연결한다. 기존 composition-t1부터 composition-t6까지의 링크와 삭제한 트랙 목록의 track-t1부터 track-t6까지의 링크는 해당 트랙 상세로 변환한다. 목록 링크는 최상위 README의 tracks 절로 변환한다. 이 분리에서는 기준 데이터와 스키마를 변경하지 않는다.

`docs/courses/README.md`는 학습자가 읽는 강의별 공통 안내다. Course.latest_reviewed_offering_id에 해당하는 Offering의 학기와 교수자, 공식 선수조건 및 평가 요약을 제공한다. 과제와 평가의 한국어 표시는 기록된 assessment_summary 문장 전체와 대응하는 번역으로만 처리하고, 새 문장은 원래 값을 유지한다. Syllabus와 주차표, 수강 및 프로젝트 안내는 같은 Offering.material_source_ids의 출처에서 연결한다. 고정 아카이브가 있는 CS224N은 해당 학기의 아카이브를 우선한다. 강의별 읽을 부분은 같은 offering_id의 Coverage에서 기술과 Evidence 및 Source로 이어지며, 깊이와 필수 및 선택 또는 조건부 범위, 공개 상태를 보존한다.

트랙의 참고 강의 목록은 주 소속 기술이 해당 트랙에 속하고 evidence_supported이며 published인 Coverage에서 생성한다. 강의의 다른 트랙 커버리지나 단순 관련 태그, 예정 주제로 연결을 추가하지 않는다. 트랙별로는 연결된 교육 단위와 해당 분야의 기술만 안내하고 강의의 공통 선수조건 및 과제 설명은 복제하지 않는다. 다른 학기의 미검토 Offering은 안내에 복사하지 않으며, 강의 전체의 수강을 개별 기술의 requires로 만들지 않는다. 주제별 본문 끝의 강의 목록도 같은 공통 안내로 연결한다. 내부 조사 인벤토리와 근거 장부는 기존 위치에 유지한다.

README와 `docs/topics/TECHNOLOGY_CATALOG.md`의 탐색 계층은 기존 Area의 parent_id와 Technology의 area_id를 따른다. 관련 분야는 related_area_ids, 별도 태그 탐색은 modality_ids와 domain_ids를 사용한다. 기술의 자료 연결은 같은 technology_id의 Coverage에서 Offering과 Evidence, Source로 이어진다. HTML anchor는 안정 ID에서 생성하고 같은 기술 카드는 한 번만 만든다.

README는 전체 지도와 공통 역량 및 두 기반, 여섯 전문 분야와 두 적용 축의 입구로 구성한다. 지도에서 보이는 범위를 설명 표와 긴 문장으로 반복하지 않는다. 출발점 진단과 목표 선택, 공부 방법과 실습 진행 지침을 사용하지 않는다. 역할별 편성과 모듈, 교육 깊이와 성취 수준의 상세 안내는 pathways에 둔다. 관리 정보와 조사 현황은 README에 넣지 않는다. F0~F2와 T1~T6는 ID를 맨 앞에 둔다. 네 파트의 입구는 이름 링크와 짧은 범위 설명으로 통일하고 도메인과 모달리티도 개별 항목의 본문으로 바로 연결하고 프로젝트 평가 기준은 각 분야에 둔다. 해당 도메인에 연결된 기술과 추가 선수지식, 검토한 강의가 모두 없으면 학습 자료 미제공으로 표시한다.

README와 지도, 분야별 페이지의 T1~T6 트랙 이름은 항상 `T1 Data & Knowledge`처럼 기존 ID를 맨 앞에 두고 Area.name의 영어 원문을 이어 쓴다. 한국어로 번역한 트랙 이름은 붙이지 않고 범위 설명과 학습 내용은 한국어로 제공한다. Area.name과 Requirement.name 및 기준 ID는 바꾸지 않는다. 분야별 페이지는 세부 영역의 소개, 연결된 교육 단위의 제목과 요약 및 원문 자료 예시를 먼저 제공한다. 교육 단위의 본문은 복제하지 않고 같은 안정 ID의 anchor로 연결한다. 트랙 사이의 기능 전달은 주요 연결의 설명이며 새로운 requires나 권장 수강 순서가 아니다. 기술별 참고, 공통 학습 본문, 역할별 과정과 강의별 참고 자료의 목적지를 구분한다.

`docs/assets/learning-roadmap-<hash>.svg`는 README의 전체 지도다. 현재 그림의 내용에서 해시를 계산해 변경된 파일을 바로 참조한다. 중복되는 고정 이름 SVG는 생성하지 않는다. F0와 동등한 F1/F2, 여섯 전문 트랙의 블록과 두 적용 축을 표시한다. T5에 평가와 품질보증을 포함하며 Q의 별도 블록은 생성하지 않는다. F와 T의 문서 파일명은 기존 ID를 앞에 붙인다. 트랙의 이름과 설명은 Area.name과 Area.definition에서 가져온다. `internal/scripts/roadmap_views.py`의 한글 표시명은 F1/F2에만 사용한다. 전체 지도에는 세부 기술이나 선수관계선을 넣지 않는다. 기술을 선택해 좁은 고정 격자에 맞추던 이전 표현은 폐기했다.

README의 이미지와 확대 링크는 같은 SVG 내용의 SHA256 앞 12자리를 파일 이름에 넣은 `docs/assets/learning-roadmap-<hash>.svg`를 참조한다. 지도 내용이 바뀌면 이미지 참조도 바뀌게 하여 문서 미리보기에서 같은 경로의 이전 그림을 재사용하는 영향을 줄인다. 고정 경로의 SVG도 호환용으로 같은 내용으로 생성한다. 이는 출력 파일의 식별 방식이며 기준 데이터의 버전과 별개다.

전체 지도의 큰 층위는 F1/F2 → T1~T6 → Q1~Q6 → 도메인과 모달리티 순서다. 세로 연결은 기반에서 전문 기술로 확장하고 품질 요건을 결합한 뒤 적용 범위를 넓히는 전체 의존 구조를 표시한다. 트랙 내부의 기술 연결과 시각적으로 구별하며 별도의 개별 기술 requires로 저장하지 않는다. 도메인과 모달리티는 같은 층위에서 나란히 확장한다.

카탈로그의 F1/F2 및 여섯 전문 트랙은 모든 세부 영역의 이름과 범위를 먼저 보여준다. 각 세부 영역에서 주 소속 기술을 빠짐없이 나열하고 정의와 자료가 보이는 기술 본문으로 연결한다. 일부 기술만 고른 Mermaid 선수관계 도식과 별도의 기술 선택 목록은 제거했다. 같은 기술 본문은 안정 ID로 한 번만 생성하며 링크를 누른 뒤 내용을 다시 펼칠 필요가 없다.

기술 상세의 소속 분류는 Area.parent_id와 Technology.area_id에서, 상위 및 하위 개념은 Dependency의 is_a에서 가져온다. 구현 선수 기술은 requires의 target_id와 minimum_depth를 사용하며 분류를 선수조건으로 전파하지 않는다. requires를 역조회한 후속 구현과 recommended_before의 권장 순서, 관련 분야와 적용 태그는 별도의 펼침 영역에 둔다. L3 목표와 평가 산출물은 교육 설계 영역으로 접어 자료 탐색과 구분한다. 기술 정의와 구현 선수 기술, 확인한 원문 자료는 기본 본문에 표시한다. 자료 표는 두 열에 강의 및 교육 요구와 직접 자료 및 위치를 묶으며 기존 Offering과 Evidence 및 Source 연결을 유지한다. 필수 및 선택, 공개 요구와 예정 주제, 판정 범위를 보존한다. 판정 장부에는 coverage ID의 명시적 anchor를 생성해 제목 anchor의 자동 생성 여부와 무관하게 같은 판정 위치로 연결한다.

`docs/assets/track-connections.svg`는 메인 README에서 트랙 간 자료 및 기능 전달을 보여준다. 선택한 기능 연결을 설명하는 요약도이며 완전한 관계 목록이나 canonical requires가 아니다. 데이터와 모델, 추론 API의 연결, 검색 자료의 직접 활용, 평가 방법과 제품 요구의 전달을 구분한다. 이전 역량 분류 SVG는 별도 구조를 중복 표시하므로 제거했다. 이전 내용은 Git 이력에 보존한다. 전체 지도와 분야의 분류는 참고 강의의 조사 목록에 의존하지 않는다.

`docs/assets/technology-map-t1.svg`부터 `technology-map-t6.svg`까지는 Area.parent_id와 Technology.area_id를 따라 세부 영역과 소속 기술을 모두 표시한다. 상자 안의 소속이 분류를 나타내며 위치나 선으로 requires를 암시하지 않는다. 직접 구현의 선수관계는 별도 표에 source_id를 구현할 기술, target_id를 필요한 기술로 표시하고 minimum_depth를 보존한다. is_a와 part_of, recommended_before, enables나 improves에서 선수조건을 만들지 않는다. 기술 이름은 전체를 표시하고 필요한 높이에 맞춰 상자를 늘린다. SVG를 크게 열면 소속 기술의 카탈로그 본문으로 이동할 수 있다.

Area.learning_outline의 목표와 단계별 기술, 수행 및 통합 프로젝트는 트랙별 상세에서 Module과 Pathway의 안내로 연결한다. 0.6.1은 T2를 Models & Training으로 정정하고 자체 설명의 훈련 용어를 통일했다. 0.6.2에서는 세부 영역 34개의 범위 설명과 상세 탐색을 정리했다. 기술 ID와 관계, 강의 근거와 커버리지 및 스키마는 유지한다.

## 스키마와 검사

[entities.schema.json](schemas/entities.schema.json)은 JSON Schema 2020-12의 25개 개체 정의를 담는다. [catalog.json](schemas/catalog.json)은 파일별 검증 대상을 지정한다. 현재 검사에서 쓰지 않는 개별 개체의 참조용 스키마 12개는 제거하고 실제 사용하는 두 파일로 통합했다.

정의하지 않은 필드는 오류로 처리한다. 새 필드가 필요하면 스키마와 문서를 함께 수정한다. JSON Schema 밖의 의미 검사는 `internal/scripts/model.py`가 수행한다.

- 모든 ID, 참조, 교차개설 별칭의 일관성
- 학습 개요의 기술 참조와 기반 및 트랙에 한정한 적용 범위
- 2개 기반, 6개 트랙, 6개 Q와 48개 프로필
- F0의 별도 종류와 범용 행동, P1~P5 및 학습 맥락의 참조
- 목표, 활동과 평가, 루브릭의 역량 일치와 독립 과제의 분리
- 개인 성취 기록의 목표 범위, 산출물과 관찰, 독립 설명 및 AI 사용 조건
- 기술, competency의 requires 일치와 분류/선수/권장 순서의 순환
- 증거 깊이 gate와 충돌 근거의 확정 판정 금지
- 과거 offering의 근거를 미래 offering에 연결하는 오류
- 학기 종료 월 이후에 개정된 primary reading을 과거 커버리지에 연결하는 명백한 오류
- 재확인 기록의 subject, 근거, 판정 참조와 강의 소속
- 학습 자료의 같은 학기, 검증 근거, 커버리지 일치와 재구성 실습의 근거 연결
- 자체 보강안의 근거 오인 방지, 모듈 선수 순환과 경로 순서
- 교육 단위의 대상 기술과 자료 일치, 확인 및 예정 자료의 분리, 선택 경로와 모듈의 일치
- 학기, academic year와 학점 범위

원문에 쓰인 의미, 교수자 역할, 과제의 실제 깊이는 자동 검사만으로 판별할 수 없다. 출처 재검토와 수동 연구 검토를 함께 수행한다.

validate는 기준 데이터 검사 뒤 현재 Markdown 문서와 SVG의 로컬 파일 및 anchor를 검사한다. 보관된 최초 요청과 과거 문서는 현재 경로로 덮어쓰지 않으며 검사 대상에서 제외한다. 외부 사이트의 현재 응답이나 교육 효과를 검사하는 기능은 아니다.

논문 version 검사는 분기 종료 월의 말일을 바깥 경계로 쓴다. 정확한 lecture 배정일, 시험일, 원문 당시 revision을 모두 자동 검증하는 장치는 아니다. 실제 자료의 배정과 시점은 source의 version 정보와 수동 원문 검토로 좁힌다.

## 변경 관리

행 변경은 version 증가, updated_at 갱신과 CHANGELOG 기록을 함께 한다. 학기 변화는 새 offering으로, 원문 변화는 새 source/evidence로 기록한다. 기술 병합은 대표 ID 유지, aliases/supersedes 연결, 기존 coverage migration 기록으로 처리한다. 호환되지 않는 필드 변경은 schema_version을 올리고 migration을 명시한다.

현재 데이터는 0.7.1이고 스키마는 1.6.0이다. 의미나 형식 변경 전 데이터 전체를 `internal/history/<version>/snapshot.json`에 보존하며 현재 manifest 검증 대상과 분리한다. 교육 단위 추가 전 데이터는 `internal/history/0.6.2/snapshot.json`, 학습자 문체 정리 전 데이터는 `internal/history/0.7.0/snapshot.json`에 있다.

0.7.1에서는 학습자용 해설과 모듈 안내의 문체를 고쳤다. 배치와 편성, 작성 상태와 조사 작업을 학습자에게 설명하던 표현을 없애고 목표, 선수지식, 개념과 예제, 실습과 확인 기준 순으로 본문을 구성한다. 학습자 문서의 이름은 학습 과정, 주제별 학습, 참고 자료와 읽을 부분으로 표시하며 파일 경로와 ID 및 명시적 anchor는 유지한다. 참고 강의 링크는 읽을 수 있는 강의 사이트와 원문으로 연결한다. 판정 이유와 outcome_scope, 조사 이력은 내부 판정 장부에 보존하고 제작 상태 및 remaining_work와 미작성 기술 목록은 강사용 안내에서 출력한다. 원 강의의 깊이와 필수 및 선택, 예정 상태는 학습자 자료 표에서도 구분한다.

0.3.0에서는 모듈 6개와 경로 1개의 학습자 안내를 추가했다. 0.3.1은 문체 편집이다. 설명문을 수정한 레코드의 version을 올렸으며 분류, 관계, depth, 검증 상태와 참조는 유지했다. source의 URL과 원문 해시, 공식 자료명, locator도 바꾸지 않았다. 보고서는 편집한 JSON과 생성기로 재생성한다. Phase 2 조사 갱신 건수는 Research Review에 연결된 판정으로 집계해 문체 수정과 구분한다.

기간별 강의번호 alias와 identity 정책은 열린 구조 쟁점이다. 과거의 다른 과목을 현재 course에 합치지 않았다.

0.3.1 이후 문서 통합과 탐색 개선에서는 기준 JSON과 스키마를 변경하지 않았다. 통합 전 문서와 새 위치는 [문서 이력](history/0.3.1/document-map.json)에 기록했다.

0.4.0에서는 여덟 Area에 학습 개요를 추가하고 해당 레코드의 version을 올렸다. 강의와 출처, 근거, 커버리지, 기술과 선수관계, 기존 Module과 Pathway는 변경하지 않았다. 변경 전 전체 데이터는 `internal/history/0.3.1/snapshot.json`에 보존했다.

0.5.0에서는 F0와 교육용 여섯 개체, 대표 모듈 하나와 경로 구성 예시를 추가했다. 기존 Agent Engineer 경로는 curriculum_outline 연결을 추가해 version을 올렸다. 기존 기술 139개와 기술 역량 139개, 관계 352개, 기존 모듈 6개와 대학 강의의 모든 조사 레코드는 유지했다. 직전 데이터와 확장 논의 원문은 `internal/history/0.4.0/`에 보존했다.

0.6.0에서는 중고등학생 교육을 범위에서 제외했다. 두 프로필을 deprecated로 전환하고 F0 모듈은 성인 수업안과 관련 사례만 사용하도록 version을 올렸다. 이전 수업안과 사례, 원래 데이터와 사용자 의도는 `internal/history/0.5.0/`에 보존했다. 교육 생산 및 강사 이전의 목적과 우선순위는 PROJECT_GUIDE와 AGENTS에 기록했으며, 이번 변경을 과정 제작 도구나 전체 수업 패키지의 구현으로 간주하지 않는다.

## 파트별 문서와 경로 변환

이번 정리는 출력 경로와 탐색 구조의 변경이다. 데이터 0.7.1과 스키마 1.6.0 및 기준 JSON 25개의 내용은 변경하지 않는다. facets는 domain_ids와 modality_ids의 기존 연결만 사용하며, 로보틱스와 의료의 추가 선수 기술을 유지한다. 연결이 없는 적용 축에 새 커버리지나 강의를 추정해 넣지 않는다.

`internal/scripts/part_views.py`는 네 파트와 역할별 입구를 생성하고 기존 생성기의 논리 경로를 현재 공개 경로로 변환한다. 문서 소유 위치를 기준으로 상대 링크와 SVG href를 다시 계산하며, 이전 CURRICULUM의 기반과 역할별 anchor 및 카탈로그의 facet anchor는 해당 파트로 연결한다. 외부 원문 URL과 locator, 레코드 ID는 바꾸지 않는다. 새 출력 경로가 겹치면 생성에 실패한다. 이전 공개 문서의 중복 사본은 두지 않으며 경로 및 해시 대조 기록은 [파트 탐색 구조 변경 기록](history/part-navigation-2026-11-15.json)에 보존한다. 이 기록은 저장소 내부 링크의 이동 기준이며 외부에 공유된 이전 파일 경로의 자동 리디렉션을 제공하지 않는다.

## 학습 주제와 원문 자료의 미리보기

세부 영역은 Area.parent_id의 분류를 유지하고 교육 단위는 primary_area_id로 묶는다. 분야별 첫 화면에서 Content Unit.name과 summary를 보여주고 제목은 공통 본문으로 연결한다. 해당 영역에 주 본문이 없으면 기존 technology_ids의 교집합으로 연결된 주제를 안내하고 기술별 상세로 연결한다. 빈 영역에 새 커버리지나 교육 내용을 추정해 넣지 않는다.

원문 예시는 Content Unit.coverage_ids 중 대상 기술이 해당 단위에 포함되고 evidence_supported 및 published인 행만 사용한다. 기술 참조 순서를 우선하고 같은 기술에서는 필수 여부와 깊이 순으로 한 행을 고른다. 이는 탐색용 예시의 선택이며 필수 교재 지정이나 새 커버리지 판정이 아니다. 선택한 행의 모든 evidence URL과 locator를 연결하고 대상 기술, 원 강의의 수준과 참여 조건을 표시한다. 원문의 필수 여부를 우리 과정의 의무로 바꾸지 않는다. 예정 자료는 별도 본문에서 유지하며 미리보기로 승격하지 않는다. 기존 기술 지도와 requires 표, 권장 단계와 프로젝트는 하단 details에 보존한다.

## Syllabus에서 도출한 학습 목차

Study Step은 area_id, order, name, summary, content_unit_ids와 topics를 갖는다. area_id는 F1/F2 또는 T1~T6이고 order는 해당 분야 안의 권장 정리 순서다. basis=curriculum_design_proposal로 실제 분류 및 기술 선수관계와 구분한다. 기존 39개 Content Unit의 본문과 실습은 복제하거나 수정하지 않는다.

각 topic에는 안정 ID와 이름, technology_ids 및 source_refs를 둔다. source_ref는 같은 Offering의 verified Evidence를 참조하며 명시된 강의 날짜 scheduled_for와 목차 등재 또는 예정 상태 availability를 보존한다. 강의 식별용 카탈로그나 논문 목록만으로 세부 항목을 만들지 않는다. 목차의 명시 여부를 확인한 새 Evidence의 지원 깊이는 L1이며 기존 Coverage에 L2/L3 판정을 추가하거나 필수 과제를 추론하지 않는다.

최상위 README의 전문 트랙 절은 여섯 트랙의 이름과 짧은 소개, 상세 문서 링크만 보여준다. 개별 트랙 문서에서 Step과 세부 항목, 전체 분류와 기존 설명 및 실습, 해당 학기의 원문 위치를 제공한다. Step의 순서는 requires나 recommended_before에 복사하지 않는다. 같은 학기의 교수자와 선수조건 및 과제 설명은 기존 강의 안내에 유지한다.

Stanford 학습 내용 예시는 Content Unit에 연결된 Coverage와 Evidence의 기존 요약을 사용한다. 같은 offering이며 대상 technology_id가 단위에 포함되고 evidence_supported 및 published인 행만 선택한다. Evidence는 verified, Source는 retrieved여야 한다. 공식 과제와 강의자료, 지정 읽기 및 강의계획을 구분하고 원문 locator와 학기, L 깊이 및 참여 조건을 표시한다. 이 표시는 새 구현 과제나 수강생 성취를 추가하는 판정이 아니다. 최대 두 강의의 서로 다른 요약을 우선 제공하고 전체 기존 자료 표와 예정 자료는 보존한다.

도메인과 모달리티의 참고 강의는 Course의 기존 domain_ids 및 modality_ids와 latest_reviewed_offering_id를 사용한다. CS329A의 응용 사례는 같은 2025 autumn 소개의 L1 근거를 추가해 연구자가 태그로 분류했다. 분야 전체의 커버리지나 도메인 필수 과제, L3 구현으로 해석하지 않는다.

근거 요약에 해시 대조나 archive 연결 확인 등 관리용 설명이 포함된 경우 course_views의 정확한 기존 문장 대응표에서 학습자 문장으로 표시한다. 순수 자료 연결용 근거는 학습 내용 예시에서 제외하고 원 기록과 전체 참고 자료에는 보존한다. 이 표시는 기존 사실과 범위를 줄이거나 과제 요구를 확대하지 않는다.


F1과 T4에서는 StudyStep의 각 주제를 해당 분야에 속하는 첫 번째 기술의 세부 영역에 표시한다. 여러 영역에 걸친 Step에서는 표시하는 주제의 source_refs만 해당 영역에 둔다. 자료 수준은 Coverage.depth와 개별 Evidence.maximum_supported_depth 중 낮은 값이다. 원 강의 종합 수준과 참여 조건은 Coverage의 값이다.

도메인과 모달리티에서 기술 태그와 추가 선수지식은 기술 개요를 제공한다. 연결된 Content Unit이 있으면 설명과 실습을, 확인된 원문이나 검토한 학기의 참고 강의가 있으면 원문 자료를 표시한다. 빈 분야와 기술 개요만 있는 분야는 입구와 상세에 다르게 표시한다.
