# 강의 원문과 판정 근거

이 폴더에는 로드맵에서 소개한 강의 내용과 과제를 어떤 원문에서 확인했는지 기록한다. 공부할 때 사용할 실러버스와 과제는 [강의별 안내](../docs/resources/courses/README.md)에서 바로 열 수 있다.

2026년 11월 22일 기준으로 Stanford 강의 13개의 개설 기록 20건을 조사해 [학기별 기술 판정 158건](stanford/decisions.md)을 남겼다. 예를 들어 CS224N의 2026년 겨울 학기에 Transformer 직접 구현을 배운다는 설명은 Assignment 3에 근거한다. 기록에서 과제 번호와 쪽수, 구현 수준으로 본 이유를 확인할 수 있다. [판정 기록](stanford/decisions.md#coverage-0001), [Assignment 3 원문](https://web.stanford.edu/class/cs224n/assignments_w26/a3.pdf)

## 판정을 읽는 기준

L1은 주제 소개, L2는 원리 설명, L3는 구체적인 구현이나 실습 요구, L4는 독립 연구와 개선 결과의 검증이다. 수준은 같은 학기의 자료에서 확인한 활동에 붙였다. 학습자가 실제로 달성한 수준은 별도의 수행 기록이 있어야 판단할 수 있다.

자료가 공개됐는지, 원 강의에서 필수인지 선택인지, 판단 근거가 얼마나 확실한지는 각각 기록했다. 예정 주제는 공개 과제로 간주하지 않는다. 강의계획에 적힌 읽기 목록은 주제 소개의 근거가 된다. 원리 설명이나 구현 요구를 판정하려면 해당 학기에 배정된 본문이나 과제를 확인해야 한다.

| 확인할 내용 | 기록 |
| --- | --- |
| 강의번호와 개설 학기, 교수자, 평가 방식 | [강의](stanford/courses.json), [학기별 개설 기록](stanford/offerings.json) |
| 원문 주소, 조회일, 버전과 해시 | [출처 155건](stanford/sources.json) |
| 원문의 어떤 대목이 판단을 뒷받침하는지 | [근거 264건](stanford/claims.json). 각 근거의 `source_id`와 `locator`로 원문과 해당 절 또는 쪽을 찾는다. |
| 특정 학기에 어떤 기술을 어느 깊이로 다뤘는지 | [판정 데이터](stanford/coverage.json). `offering_id`는 개설 학기, `evidence_ids`는 판정에 사용한 근거다. |
| 분야의 학습 주제를 어느 강의계획에서 확인했는지 | [학습 주제와 Syllabus 연결](stanford/study-steps.json). Step 번호는 로드맵의 편집 순서다. |
| 자료가 서로 다르거나 아직 확인되지 않은 내용 | [조사 쟁점](stanford/issues.json), [재확인 기록](stanford/reviews.json), [조사 범위와 공백](stanford/gaps.json) |

## 원문 보관 범위

두 차례의 재확인 기록에는 조회한 URL과 응답 해시가 있다. CS146S의 주차별 강의계획은 Syllabus 탭을 열었을 때 보이는 본문도 따로 보존했다. [Syllabus 확인 기록](stanford/rechecks/syllabus-review.json), [후속 확인 기록](stanford/rechecks/docs-review.json), [CS146S 탭 본문](stanford/rechecks/cs146s-syllabus-dom.txt)

<a id="cs224v-agent-memory-recheck"></a>

2026년 11월 22일(Asia/Seoul)에 CS224V 2026 가을 11월 16일 강의 슬라이드를 확인했다. PDF 50~54쪽은 외부 저장 대상, 62~66쪽은 검색 방법과 기억 오류를 설명한다. 이 자료의 깊이는 L2 원리 설명이다. [11월 14일 판정](stanford/decisions.md#coverage-0056)은 당시 강의계획에 근거한 기록이다. [강의 일정](https://web.stanford.edu/class/cs224v/schedule.html), [Agent Context Management 원문](https://web.stanford.edu/class/cs224v/lectures_2026/I-context.pdf#page=50). 로컬 보관본 `cs224v-context-20261116.pdf`의 SHA256은 `a90fb0aba862087ff0e554d833e551ee89fb61050eb8ade6999bea5de0b8f94a`이다.

조사 때 수집한 PDF, 웹 응답과 추출 텍스트는 로컬의 `evidence/originals/`에 보관한다. Git으로 받은 사본에서는 출처 기록의 원문 URL과 해시를 사용할 수 있다.

| 로컬 보관본 | 내용 | 압축 파일 SHA256 |
| --- | --- | --- |
| `research-materials.zip` | 최초 조사 자료 361개 | `6473aaddd4982d6e5f6e9e38ffeb1704df210f700a22f97285b448c8fdf68d9b` |
| `syllabus-rechecks.zip` | 후속 조사에서 확인한 응답, 추출 본문과 조회 기록 44개 | `f18d8b5f1c851bed2c1aa7feb17b8d81961590bfbd01896fe439b8ccfd92082c` |
| `f1-t1-readings-20261122.zip` | F1과 T1에서 추가로 읽은 강의자료와 보충 노트 7개 | `df1d75c2c0fed33ad717488d1e0eabba843825d35074547b36004198e17eedf7` |
| `t2-t3-readings-20261122.zip` | T2와 T3에서 공개 상태를 다시 확인한 슬라이드 1개와 강의계획 2개 | `6763a1cb4fc1ed75d6585e9ce26ca148bb004854ef87ffae76a2fbc44861c044` |
| `t5-t6-readings-20261122.zip` | T5와 T6에서 확인한 슬라이드 4개, 웹 원문과 강의계획 6개 및 출처 목록 | `389a64f66f155b3d344c517afcd15640bcb95f5995e29d06df8140931a87e040` |
| `domain-modality-readings-20261122.zip` | 도메인과 모달리티의 추가 원문, 학기별 개설 기록, 원문 주소와 파일 해시 | `f3f9deb3417c339cc9088ab50903d1e1ad6feac0ec942909bdb7ca25ff684688` |

[LLM Stack 그림](stanford/llm-stack-reference.png)은 분류를 논의할 때 참고한 자료다. 원본 URL과 학기를 확인할 수 없어 강의 판정에는 쓰지 않았다. 교육 프레임워크와 교수학습 연구는 대상과 적용 한계를 함께 기록했다. [교육 연구 출처](education-references.json)

2026년 11월 22일(Asia/Seoul)에 기술별 참고 자료 두 곳을 대조했다. CS357 2019 가을 10월 31일 강의의 6~9쪽은 상태 전이와 실행 경로를 설명한다. 로컬 사본 `cs357-model-checking-20191031.pdf`의 SHA256은 `4ad1d4e197b840d11be71a2969cd0a85bebf72c3b04c57343c58d9b921f68ad6`이다. [CS357 개설 기록](https://explorecourses.stanford.edu/search?view=xml&academicYear=20192020&q=CS+357&filter-coursestatus-Active=on), [같은 학기 일정](https://web.stanford.edu/class/cs357/), [Model Checking 원문](https://web.stanford.edu/class/cs357/lecture12.pdf#page=6)

CME295 2026 가을 6강 146쪽은 컴퓨터 조작의 응용 예를 소개한다. 화면 상태를 비교하는 실습은 로드맵에서 작성했다. 강의 PDF의 SHA256은 `7c6918b22bbb9efc627da8f02c75fe0a78664c1a4ad1e9514f33d81740b8acb0`이다. [CME295 강의계획](https://cme295.stanford.edu/syllabus/), [6강 146쪽](https://cme295.stanford.edu/slides/fall26-cme295-lecture6.pdf#page=146)

## F1과 T1의 추가 읽기 자료

2026년 11월 22일(Asia/Seoul)에 아래 PDF를 열어 학습 본문에서 안내하는 쪽을 확인했다. CS224N, CS329Z, CS224V는 해당 학기의 자료다. CS229 복습 노트와 MIT 두 강의는 F1의 보충 읽기다. 자체 실습과 확인값은 기존 강의의 필수 과제나 교육 깊이 판정에 포함하지 않는다.

| 자료 | 원문에서 확인한 위치 | PDF SHA256 |
| --- | --- | --- |
| [Stanford CS224N, 2026 겨울](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture03-neuralnets.pdf) | Lecture 3, 12~14쪽과 18~20쪽에서 입력, 손실과 최적화를 보고 56~59쪽에서 계산 그래프를 따라간다. | `8aae94ed012561752b0e064e7d1d6d6f81ebb973da4d19e44693e3f0763cf773` |
| [Stanford CS224N, 2026 겨울](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture04-rnnlm.pdf) | Lecture 4, 41~46쪽. RNN에서 시간축을 따라 기울기가 전달되는 예시. | `590f0f50aaee7f4e8cc655b113d8225ad50bf87885aa83651984e0c682196ac1` |
| [Stanford CS329Z, 2026 가을](https://web.stanford.edu/class/cs329z/slides/lecture11.pdf) | 10월 28일 Lecture 11, 13~16쪽의 과업, 환경과 행동 이력 및 23쪽의 사람 시범. | `d6886d3a58c86e65414ee9060d930f28cc050f735026791f6eef168b838223e6` |
| [Stanford CS224V, 2026 가을](https://web.stanford.edu/class/cs224v/lectures_2026/l-new-suql.pdf) | 11월 2일 강의, 2~4쪽. 식당의 구조화된 속성과 후기 본문을 함께 조회하는 예시. | `633de95e88076bac552bf8eb1def8292421ff743d5437e7d043dd71b20794032` |
| [Stanford CS229, 학기 미표기](https://cs229.stanford.edu/section/cs229-prob.pdf) | 확률 복습 노트 2쪽 1.1절, 8쪽 3.4~3.5절. 조건부확률, 조건부 분포와 Bayes의 규칙. | `0fa89650dcff1b1b535dd2cac42fd65342c4558fb35e0d721b7d4d8302d69bcc` |
| [MIT 6.006, 2020 봄](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/196a95604877d326c6586e60477b59d4_MIT6_006S20_lec9.pdf) | Lecture 9, 3~4쪽. 경로, 부모 포인터, 너비 우선 탐색. | `db45282ccf191109d6725ebaead32ca8c8477abda594f45c1ac83bb78fee17bd` |
| [MIT 18.03SC, 2011 가을](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/28e86f0df95d073b990667eb2aae49bc_MIT18_03SCF11_s3_1text.pdf) | Euler’s Method, 1~3쪽. 접선 근사와 오일러 갱신식. | `82d697ab72e61c6777c20890ebe255bf10c60e70f51759a242ce9f78a0c59d0c` |

## T2와 T3의 과제와 읽을 부분

2026년 11월 22일(Asia/Seoul)에 아래 13개 자료의 원문을 보관본과 대조했다. 원문 SHA256은 기존 [출처 기록](stanford/sources.json)과 모두 일치했다. 과제의 문제 번호와 PDF 쪽수는 [T2 Models & Training](../docs/tracks/T2-models-training.md)과 [T3 AI Systems & Inference](../docs/tracks/T3-systems-inference.md)에 표시했다.

| 자료 학기 | 대조한 원문 | 확인한 범위 |
| --- | --- | --- |
| CS336 2026 봄 | A1, A2, A3, A5 본과제와 선택 보충 과제 | A1의 BPE, attention, 훈련 루프, 체크포인트와 디코딩. A2의 벤치마크, 컴파일, FlashAttention, DDP와 상태 분할. A3 2~3쪽의 IsoFLOPs. A5 본과제 16~18쪽의 그룹 보상과 보충 과제 16~17쪽의 DPO. |
| CME295 2026 가을 | Lectures 3, 5 | 3강의 SFT, LoRA, 선호 조정과 on-policy 증류. 5강의 타일링, KV Cache 재사용과 speculative decoding. |
| CME296 2026 봄 | Lectures 1, 3, 4, 5 | 전방 확산과 역과정, 속도장, 이미지와 텍스트의 투영 및 CLIP, DiT 조건 주입. |
| CS349E 2026 가을 | 지정 읽기 How to Scale Your Model, Parts 1, 7 | Roofline 시간 하한과 혼합 정밀도 예제, 추론 지연과 처리량의 이론적 추정. |

같은 날 CME295의 11월 20일 강의 슬라이드 공개를 확인했다. CS349E의 11월 17일 강의는 강의계획에 주제와 지정 읽기가 올라와 있다. 이 자료로 개별 학생의 커널 구현이나 과제 제출을 확인할 수는 없다. 기존 학기별 판정은 조사 당시의 기록으로 보존한다.

| 확인한 자료 | 원문 위치 | SHA256 |
| --- | --- | --- |
| [CME295 2026 가을 Lecture 8](https://cme295.stanford.edu/slides/fall26-cme295-lecture8.pdf) | 43~52쪽, 이산 토큰과 마스킹 확산 | `1bee661f45200f94ba4d958ede220396b64cd588fa61bacdca9648cb8d20807c` |
| [CME295 2026 가을 강의계획](https://cme295.stanford.edu/syllabus/) | 11월 20일 Lecture 8, 강의자료 링크 | `b1453579b5a0b1a973c07edcb0e87fc7aa83e2556f4be21038dcd964ae1d0480` |
| [CS349E 2026 가을 강의계획](https://cs349e.github.io/) | Lectures 1, 3~6, 14~16. 주차별 주제와 지정 읽기 | `6ea5e41d0a2efd1b0291a6e921aa3d3a60a85b84691ad7e209c246c51c0f7988` |

## T5와 T6의 과제와 읽을 부분

2026년 11월 22일(Asia/Seoul)에 공개 자료와 보관한 과제 원문을 확인했다. 트랙의 실습 수치와 대여 문의 사례는 로드맵에서 작성했다. 아래 위치는 강의에서 실제로 다룬 내용과 공식 과제를 찾는 데 쓴다. [T5 Evaluation & Trust](../docs/tracks/T5-evaluation-trust.md), [T6 AI Product & Transformation](../docs/tracks/T6-product-transformation.md)

| 자료 학기 | 원문과 확인 범위 |
| --- | --- |
| CS321M 2026 봄 | 보관한 공식 과제 PDF 두 개의 해시가 기존 출처 기록과 일치한다. Validity Analysis 1~2쪽 2.1~2.2절은 주장 여섯 개의 타당성 검토, 예측 대회 안내 2~3쪽 2.1절은 숨긴 응답의 예측과 채점을 다룬다. [Validity Analysis](https://drive.google.com/file/d/1AhbuZ8I8jB8a3B1j_jB69sCkTvRLBitK/view), [Predictive Evaluation Competition](https://drive.google.com/file/d/1u-DZASH-PyuGUOolwFVjR8IFGBI1cWRR/view) |
| STATS 357 2026 봄 | 7~9강이 분포 변화와 conformal prediction을 다룬다. 지정 논문 1.1~2절에서 분포 변화 아래 예측집합의 포함률을 정의한다. [강의계획과 읽기 목록](https://tijana-zrnic.github.io/stats357/), [논문 PDF 2~3쪽](https://arxiv.org/pdf/2106.00170#page=2) |
| CME295 2026 가을 | 7강 19~25쪽은 반복 시도에서 성공을 세는 방법, 46~50쪽은 판정 순서와 답변 길이에 따른 편향을 설명한다. [Lecture 7](https://cme295.stanford.edu/slides/fall26-cme295-lecture7.pdf) |
| MS&E 203 2026 가을 | 평가 카드 1~2쪽과 수업 실습 3번에서 대표 및 예외 사례를 구성한다. 강의계획의 2주차 제출물은 Discovery Brief, 4주차 제출물은 작동하는 프로토타입이다. 프로젝트의 Gate 2, 3에서 평가 근거와 출시 판단 요건을 확인했다. 팀 헌장은 Gate 1 제출물이다. [평가 카드](https://www.msande203.com/assets/lecture-03/eval-workflow-card.pdf), [실습 3](https://www.msande203.com/evals/plan/#draft), [강의계획](https://www.msande203.com/syllabus/), [프로젝트](https://www.msande203.com/project/#gates) |
| CS193V 2026 가을 | A4 Steps 4~5는 인터뷰와 문제 정의, A5 Steps 3, 5, 6은 화면 흐름, 프로토타입 제작과 사용자 테스트를 요구한다. [A4](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a4/#step-four-conduct-interviews), [A5](https://web.stanford.edu/class/archive/cs/cs193v/cs193v.1272/assignments/a5/#step-three-create-a-wireflow) |

CS329Z 11월 18일 강의와 CS146S 11월 17일 강의는 슬라이드 본문을 확인했다. CS146S 10주차의 조직 도입과 비용 최적화는 확인일 기준 예정 주제다. CS224N 2월 24일의 해석가능성 논문은 강의계획의 권장 읽기다. 2월 26일 강의자료는 별도로 공개돼 있다. [CS329Z 일정](https://cs329z.stanford.edu/), [CS146S Syllabus 탭](https://themodernsoftware.dev/), [CS224N 2026 겨울 일정](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/)

| 공개 자료 | 확인한 원문 위치 | SHA256 |
| --- | --- | --- |
| [CS329Z Lecture 13, 2026 가을](https://web.stanford.edu/class/cs329z/slides/lecture13.pdf) | PDF 32~37쪽. 과업, 환경, 검증과 반복 횟수. | `d5c3b6da37e0651c2467d886fae68435d9f59b285e07ac6ae868c43f969fe114` |
| [CS329Z Lecture 17, 2026 가을](https://web.stanford.edu/class/cs329z/slides/lecture17.pdf) | PDF 24~25쪽의 개인정보 처리, 55쪽의 권한 분리. | `ac04e7032abd2ba9b0393eb179e83154545dffaa3106bdd21667f74c1be974ad` |
| [CS224N Lecture 16, 2026 겨울](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1264/slides_w26/cs224n-2026-lecture16-impact-on-humanity.pdf) | PDF 22~26쪽. 개별 작품의 품질과 집단의 다양성. | `1b2803f69d2c7a700b36c3f8898b673cebeed8a901ffcbbbfbf6300ea3243e02` |
| [CS224N 2월 24일 권장 논문, v1](https://arxiv.org/abs/2506.12152v1) | 초록. 대화를 통한 모델 이해와 사람을 포함한 평가의 한계. | `da5b518406ac446be7154f9cdc239fce58c1bc6cbe78ba33e553036fe6cbb4f9` |
| [CS146S Week 9, 2026 가을](https://docs.google.com/presentation/d/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/export/pdf) | PDF 10~14쪽. 작업 명세, 사람의 역할, 평가와 운영 지표. | `d73595d55a8973f4b6ab43f41ea06d22519377f3c29956f4a96f5be2a1e5494d` |

## 도메인과 모달리티의 읽기 자료

2026년 11월 22일(Asia/Seoul)에 기존 강의자료와 아래 보충 자료를 확인했다. 분야 페이지의 트랙 연결은 해당 업무나 데이터에 기술을 적용하는 예다. 실습의 합성 데이터와 확인값은 로드맵에서 작성했다. 최초 조사한 13개 강의의 기술별 교육 깊이와 이번 보충 자료는 별도로 기록한다.

| 추가 자료 | 종류와 원문 위치 | 확인한 파일 SHA256 |
| --- | --- | --- |
| [BIODS 220 / CS271 2021 가을, Lecture 6](https://web.stanford.edu/class/archive/biods/biods220/biods220.1222/lectures/lecture6.pdf#page=46) | 46~51쪽. 같은 환자에 대해 시점별로 쌓이는 기록과 자료 유형. | `c9564693a2824474c1731b843ac6868ba201c71938bc50a9400ecd46ea42ee2f` |
| [CS224S 2024 봄, Lecture 7](https://web.stanford.edu/class/cs224s/semesters/2024-spring/lecture-slides/224s.24.lec7.pdf#page=19) | 19~20쪽. 기준 전사와 인식 전사를 정렬해 WER를 구하는 예. | `37e2202deb59360f23c61d5dfb13b4744b2ca91c97d7c1e5bef8c1e29add24c8` |
| [CS231A 2025 봄, Lecture 2](https://web.stanford.edu/class/cs231a/lectures_2025/lecture2_camera_models.pdf#page=11) | 11~12쪽. 핀홀 투영식. 2025년 4월 2일 강의계획이 2023년 1월 9일자로 표기된 슬라이드를 연결한다. | `fc15dda5b8ed4351057bada11d2060ff879fc226f211551eb7181fcd4e24b3bd` |
| [CS224N 2024 봄, 수강생 프로젝트](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1246/final-reports/256942674.pdf#page=2) | 2쪽 그림 1. FinQA 재무 표와 질문. 해당 학기 결과 목록의 보고서이며 개별 학생의 프로젝트다. | `0bcf5decee5bbc4c8777f5c560823b7d109c42cb416f674c11d04cd5c635eea6` |
| [CS230 2019 가을, 수강생 프로젝트](https://cs230.stanford.edu/projects_fall_2019/reports/26251851.pdf#page=1) | 1~2쪽. 강철과 플라스틱 사이의 결함 탐지 성능 비교. 해당 학기 표지와 학생 저자를 확인했다. | `651603b05443a16a79b789bd380988184b1bf79c8e3d74619be60420a038e2f5` |
| [CS223A 2026 겨울, 강의 소개](https://cs.stanford.edu/group/manips/teaching/cs223a/) | Expected Learning Outcomes. 모델링과 제어의 학습 목표. 이 페이지는 수업 자료를 Canvas에서 제공한다고 안내한다. | `27eb55cd9089bc879bf65ecf44f5de0453e8d070890035731a4302a5d77b8b71` |
| [Stanford Teaching Commons, 공개 교육 가이드](https://teachingcommons.stanford.edu/teaching-guides/artificial-intelligence-teaching-guide/integrating-ai-assignments) | Integrating AI into assignments의 Leverage formative feedback. 학기 표기가 없는 보충 자료다. | `55db306f75833ccb7ee2cc41251d8aeca08e3f43802de13c01af4223190060bb` |
| [Stanford Law School AI Learning Hub, 공개 자율학습](https://ailearninghub.law.stanford.edu/harvey-ai-at-sls/legal-research/) | Harvey AI at SLS 모듈 5의 The verification ladder. 정규 학기와 별도로 공개된 학습 단원이다. | `dbdf2787a306e748ff0fd4bd08907200c1ce69f3dea470b5a33d9fb2c5b41750` |

학기는 Stanford 개설 기록에서 확인했다. CS224N 재무 질의응답 보고서는 2024년 봄 프로젝트 목록에도 제목, 저자, PDF가 함께 있다. [BIODS 220](https://explorecourses.stanford.edu/search?view=xml&academicYear=20212022&q=BIODS+220&filter-coursestatus-Active=on), [CS 231A](https://explorecourses.stanford.edu/search?view=xml&academicYear=20242025&q=CS+231A&filter-coursestatus-Active=on), [CS 224S](https://explorecourses.stanford.edu/search?view=xml&academicYear=20232024&q=CS+224S&filter-coursestatus-Active=on), [CS 230](https://explorecourses.stanford.edu/search?view=xml&academicYear=20192020&q=CS+230&filter-coursestatus-Active=on), [CS 224N](https://explorecourses.stanford.edu/search?view=xml&academicYear=20232024&q=CS+224N&filter-coursestatus-Active=on), [CS 223A](https://explorecourses.stanford.edu/search?view=xml&academicYear=20252026&q=CS+223A&filter-coursestatus-Active=on) / [CS224N 2024 봄 프로젝트 목록](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1246/project.html) / [CS231A 자료 연결과 날짜](https://web.stanford.edu/class/cs231a/syllabus.html)

기존 강의에서 연결한 원문은 CS193V 2026 가을 A4 Steps 4~5와 A6 Steps 2~5, MS&E 203 2026 가을 프로젝트 Gates 2~3과 3강 평가 카드, CS329Z 2026 가을 13강 34~37쪽이다. CS329A 2025 가을 7강의 지정 읽기에서는 논문 v1의 3쪽 그림 1을 사용했다. 데이터 표현에는 CS336 2026 봄 A1 v26.0.3의 2.2~2.4절, CME296 2026 봄 4강 82~89쪽, 104~106쪽, 115~118쪽과 8강 53~58쪽, CS224V 2026 가을 6강 4~5쪽과 13~19쪽을 사용했다. 위 보관본의 출처 목록에서 재확인한 원문의 URL과 해시, 이전 파일과의 일치 여부를 볼 수 있다.

## CS329Z 2026 가을의 주차별 일정과 공개 과제

2026년 11월 29일(Asia/Seoul)에 확인했다. [CS329Z 강의 안내](../docs/resources/courses/CS329Z-2026-autumn.md)의 강의일과 제출일은 해당 학기의 Class Schedule과 Deadlines를, 실제 제출 요구는 과제 PDF와 프로젝트 지침을 따른다.

| 확인한 원문 | 원문 위치와 확인 내용 | SHA256 |
| --- | --- | --- |
| [개설 기록](https://explorecourses.stanford.edu/search?view=xml&academicYear=20262027&q=CS+329Z&filter-coursestatus-Active=on) | 2026-2027 Autumn, Class 27855. 카탈로그 설명은 과제 3개, 해당 학기 수강 안내와 마감표는 2개다. | `494ae5ca9f0936c5cf1e24cdf6940b37986df3e001bca29360b26286b4ad7c4e` |
| [강의 일정과 마감표](https://cs329z.stanford.edu/) | Class Schedule과 Deadlines. 휴강 주간인 11월 23일에 HW2 과제를 제출하고 12월 2일에 동료 평가를 제출한다. | `34102d62ba9e72a398016d5cd978d0cabd902b4a685dcbb8843a74c84f294372` |
| [수강 안내](https://cs329z.stanford.edu/logistics.html) | Prerequisites, Coursework, Grading. 선수지식, 과제별 퀴즈와 전체 성적 비중을 확인했다. | `fa1caad19dee2a9641be2040342451d20367df9b3083fe9e50d6852b089da502` |
| [학기 프로젝트](https://cs329z.stanford.edu/project.html) | Teams & Mentors, Code Submission, Milestones. 1~3인 팀, 제출물과 분량, 시연 방식, 재현 요건을 명시한다. | `e4430455e0738eb57f6689124912f200f762e7754aaccb40fd8b6a21e50a7944` |
| [HW1 v26.1.0](https://raw.githubusercontent.com/cs329z/assignment1-harness/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/cs329z_assignment1_harness.pdf) | 4~5절의 검색과 harness 구현, 5.11절의 제공된 judge, 6~7절의 사용 기록과 설계 메모 제출. | `304eb36ef7bedbb88e288ffd2acf68e96e665872da0a61f4a3c20c1b9eb23888` |
| [HW2 v26.1.0](https://raw.githubusercontent.com/cs329z/assignment2-evals/3a649d8da0dc6cb0422e6ce7ce7068c3b98be1db/cs329z_assignment2_evaluation.pdf) | 1.3~1.4절과 4~5절. 과제 한 개의 환경과 채점기를 구현하고 지정 에이전트를 다섯 번 실행한다. 동료 과제 세 개를 검토한다. | `294491b79a0f8b76f3db7293dcc2ae147a0573a6368693799b7f162552b743b5` |
| [11월 11일 15강](https://web.stanford.edu/class/cs329z/slides/lecture15.pdf) | PDF 12~22쪽. 코드, 사람, 모델을 이용한 채점 방식을 비교한다. | `545ac41688dbea919ca471c93ba3dbf89ee71f85fcfd19d0a4ad65fc073f950e` |

수강 안내의 HW2 개요에는 LLM 채점을 한 건 이상 구현한다고 적혀 있다. 배포된 HW2의 4.1절은 실행 결과를 판별하는 채점기를 요구하며 LLM 사용을 지정하지 않는다. 동료 검토 수도 수강 안내의 일반 설명은 두 건, HW2 과제 5절과 마감표는 세 건이다. 현재 안내에는 HW2의 제출 지침을 적용했다.

[이전 LLM-as-a-Judge 판정](stanford/decisions.md#coverage-0049)은 수강 안내를 근거로 한 L3 기록이다. 15강 슬라이드에서 확인한 교육 깊이는 L2 원리 설명이고, HW1의 5.11절은 제공된 judge를 사용한다. [에이전트 평가](stanford/decisions.md#coverage-0048)와 [오류 분석](stanford/decisions.md#coverage-0050)은 HW2의 구현 및 결과 분석 과제로 확인했다.

로컬 보관본 `cs329z-fall2026-20261129.zip`에는 위 원문, 두 과제의 실행 안내와 파일별 해시가 있다. 압축 파일 SHA256은 `e513d09d2a5f045ac441d57a26a60b3a26d0d756391ccfe05f867efe22ad93f3`이다.

## CS336 2026년 봄 강의와 과제

2026년 11월 29일(Asia/Seoul)에 [공식 강의계획](https://cs336.stanford.edu/#schedule)과 과제 PDF 여섯 개를 대조했다. 개설 학기는 [Stanford 카탈로그](https://explorecourses.stanford.edu/search?view=xml&academicYear=20252026&q=CS+336&filter-coursestatus-Active=on)의 기존 보관본에서 확인했다. 2025-2026 Spring, Class 2299다. 강의계획의 Prerequisites, Coursework와 3월 30일~6월 3일 Schedule을 사용했다. 날짜는 강의계획에 공지된 일정이다.

| 과제 원문 | 확인한 범위 | SHA256 |
| --- | --- | --- |
| [A1 v26.0.3](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf) | 1절 제출물, 2~7절. BPE와 모델 구현, 훈련과 평가. | `cf402d1c6d3c66da035bdf33b3e2c1bbc4bb92a78b006ee36577e925a265e328` |
| [A2 v26.1.3](https://github.com/stanford-cs336/assignment2-systems/blob/14e12255ce2f3ef010da1acd844be8aeceaf542d/cs336_assignment2_systems.pdf) | 1절 시작 코드 선택과 제출물, 2~9절. 프로파일링, Triton 커널, 분산 훈련. | `f5667e3b6fac23c3a6d4ad4a999445b96aab3fb2246904d13ec86b79320b1a84` |
| [A3 v26.0.4](https://github.com/stanford-cs336/assignment3-scaling/blob/236f42ede1beb586a22ef5574affb6dc7086ba37/cs336_assignment3_scaling.pdf) | 1절 제출물, 2절 IsoFLOPs, 3절 수강생 API와 12시간 실험 예산, 48시간 목표의 훈련 설정 예측. | `6d8013835b9c4bca226425bd2799fc7d18b2dfba48558df11b5be715ee936bc1` |
| [A4 v26.0.1](https://github.com/stanford-cs336/assignment4-data/blob/0555bea66369872d912652debf10b115ca0688c8/cs336_assignment4_data.pdf) | 1절 제출물, 2~4절. Common Crawl 정제와 중복 제거, 동일한 훈련 조건에서 검증 손실 비교. | `2b0660d0d1e96366c4688f9606c707c668a1fa76396c563b21a6fc75863fb59e` |
| [A5 v26.0.0](https://github.com/stanford-cs336/assignment5-alignment/blob/9aacb4882de65e4788fe0842709bc19386f89ada/cs336_spring2026_assignment5_alignment.pdf) | 1절 제출물, 3~7절. GSM8K 프롬프팅, GRPO, 정책 경사 추정 변형과 off-policy 실험. | `c93d503a69aef4aa7519b7fc664abebbf2ebf5e5e88379a7ed92f4c209a2d26a` |
| [A5 선택 보충 v26.0.0](https://github.com/stanford-cs336/assignment5-alignment/blob/9aacb4882de65e4788fe0842709bc19386f89ada/cs336_spring2026_assignment5_supplement_safety_rlhf.pdf) | 1절과 SFT, DPO 문제. 보충 과제 전체가 선택임을 명시한다. | `30a2de73c2b95b9302bf31640f5f6016ef884d611cba94c9a0fdb1e505ad07e3` |

과제별 코드는 공지된 마감일의 Stanford 현지 날짜까지 배포된 판본에 고정했다. A3의 기존 조사 기록은 v26.0.5이고, 이번 주차 안내는 5월 6일 수업 시점의 v26.0.4를 사용한다. API 접근 조건은 과제 3.2절, 독학용 환경은 [같은 판본의 README](https://github.com/stanford-cs336/assignment3-scaling/blob/236f42ede1beb586a22ef5574affb6dc7086ba37/README.md#for-non-students)에 있다. 일정표의 A5 선택 링크에는 2025년 파일명이 남아 있어 과제 저장소에서 표지에 Spring 2026으로 적힌 [보충 원문](https://github.com/stanford-cs336/assignment5-alignment/blob/9aacb4882de65e4788fe0842709bc19386f89ada/cs336_spring2026_assignment5_supplement_safety_rlhf.pdf)을 확인했다.

공식 일정의 실행형 강의 9개는 강의별 trace 데이터를, 슬라이드 8개는 [학기 말 저장소 판본](https://github.com/stanford-cs336/lectures/tree/8b59b50730766695c2ffedd1a79c50cd09b9eb91)을 확인했다. 6월 1일 Daniel Selsam 강연은 일정표에 개별 자료가 없다. 6월 3일 Dan Fu 강연은 [Stanford Online의 해당 학기 영상](https://www.youtube.com/watch?v=9EEm4iMAF5s)으로 연결했다.

로컬 보관본 `cs336-spring2026-20261129.zip`에 강의계획과 카탈로그 보관본, 과제 원문, A3의 독학용 안내와 데이터, 강의별 원문 주소와 해시가 있다. 압축 파일 SHA256은 `0f87e61020df45015566ac17839f9b1adf71a0e8f6b2dd565015e3ffbe904406`이다.
