"""Learner course guides derived from offering-scoped coverage and source records."""
from collections import defaultdict
from urllib.parse import urlsplit, urlunsplit

from model import indexed, material_depth
from roadmap_views import FOUNDATION_PAGES


# Exact recorded summaries map to learner wording; audit details stay in the evidence ledger.
STUDY_SUMMARY_TRANSLATIONS = {'wireflow, style, prototype을 만들고 실제 사용자 관찰로 수정한다. 확률적 AI 제품 UX 전체를 가르친다는 근거는 아니다.': '일반 소프트웨어의 wireflow와 '
                                                                                     'style, prototype을 만들고 '
                                                                                     '실제 사용자 관찰을 바탕으로 수정한다.',
 '좁은 research question, 공개 자료 분석, 실제 인터뷰, 문제 정의와 brainstorming을 제출한다. AI 모델 제품 자체의 구현 요구와는 구별한다.': '범위가 좁은 '
                                                                                                   'research '
                                                                                                   'question을 '
                                                                                                   '정하고 공개 '
                                                                                                   '자료 분석과 '
                                                                                                   '실제 인터뷰를 '
                                                                                                   '통해 문제 '
                                                                                                   '정의와 '
                                                                                                   '아이디어를 '
                                                                                                   '제출한다.',
 '최소 세 결함에 대해 재현, issue 작성, agent 수정, 전체 검사, 수동 재검증을 요구한다. 직접 테스트 코드 작성 능력까지 증명하지는 않는다.': '최소 세 결함을 재현하고 '
                                                                                          'issue를 작성한 뒤 '
                                                                                          'agent로 수정한다. 기존 '
                                                                                          '검사 실행과 수동 재검증으로 '
                                                                                          '수정 결과를 확인한다.',
 '선택 supplement는 SFT, DPO 직접 구현과 평가를 요구한다. 제목에 RLHF가 있어도 PPO/reward-model RLHF 구현을 요구한다고 해석하지 않는다.': '선택 '
                                                                                                     'supplement에서 '
                                                                                                     'SFT와 '
                                                                                                     'DPO를 '
                                                                                                     '직접 '
                                                                                                     '구현하고 '
                                                                                                     '평가한다. '
                                                                                                     '구현 '
                                                                                                     '범위에는 '
                                                                                                     'PPO나 '
                                                                                                     '보상 모델을 '
                                                                                                     '사용하는 '
                                                                                                     'RLHF가 '
                                                                                                     '포함되지 '
                                                                                                     '않는다.',
 'prompting baseline, GRPO와 정책 gradient 변형을 구현하고 GSM8K에서 비교한다. SFT/DPO는 필수 구현으로 확인하지 않았다.': 'Prompting '
                                                                                            'baseline과 GRPO, '
                                                                                            '정책 gradient 변형을 '
                                                                                            '구현하고 GSM8K에서 '
                                                                                            '비교한다.',
 'training, SFT, preference tuning, LoRA와 progressive/consistency distillation를 강의 원문에서 확인했다. 필수 구현으로 올리지 않는다.': '모델 '
                                                                                                                 '훈련과 '
                                                                                                                 'SFT, '
                                                                                                                 'preference '
                                                                                                                 'tuning, '
                                                                                                                 'LoRA '
                                                                                                                 '및 '
                                                                                                                 'progressive/consistency '
                                                                                                                 'distillation의 '
                                                                                                                 '방법을 '
                                                                                                                 '설명한다.',
 'latent representation, VAE, ViT, CLIP와 조건부 generation를 강의 원문에서 확인했다. 필수 구현으로 올리지 않는다.': 'Latent '
                                                                                          'representation과 '
                                                                                          'VAE, ViT, CLIP을 '
                                                                                          '바탕으로 조건부 생성의 구조를 '
                                                                                          '설명한다.',
 'U-Net, DiT, joint attention, condition 주입의 image generation 구조를 강의 원문에서 확인했다. 필수 구현으로 올리지 않는다.': 'U-Net과 '
                                                                                                   'DiT, '
                                                                                                   'joint '
                                                                                                   'attention '
                                                                                                   '및 '
                                                                                                   'condition '
                                                                                                   '주입을 사용하는 '
                                                                                                   '이미지 생성 '
                                                                                                   '구조를 '
                                                                                                   '설명한다.',
 'FlashAttention IO/tiling, ZeRO/모델 병렬, KV cache, speculative decoding를 원리, 구조로 설명한다. 실행 구현 과제의 증거는 아니다.': 'FlashAttention의 '
                                                                                                           'IO와 '
                                                                                                           'tiling, '
                                                                                                           'ZeRO와 '
                                                                                                           '모델 '
                                                                                                           '병렬화, '
                                                                                                           'KV '
                                                                                                           'cache '
                                                                                                           '및 '
                                                                                                           'speculative '
                                                                                                           'decoding의 '
                                                                                                           '원리와 '
                                                                                                           '구조를 '
                                                                                                           '설명한다.',
 'prefill/decode, 분산 추론, KV sharding, batch/prefix cache, speculative sampling의 원리와 계산을 읽었다.': '지정 읽기에서 '
                                                                                               'prefill/decode, '
                                                                                               '분산 추론과 KV '
                                                                                               'sharding, '
                                                                                               'batch/prefix '
                                                                                               'cache 및 '
                                                                                               'speculative '
                                                                                               'sampling의 '
                                                                                               '원리와 계산을 '
                                                                                               '살펴본다.',
 'sharded matrix와 collective 통신, tensor parallelism의 비용을 읽었다.': '지정 읽기에서 sharded matrix와 collective 통신, '
                                                                'tensor parallelism의 비용을 살펴본다.',
 '분산 serving, 양자화, prefill/decode, KV cache, kernel, compiler를 주차별로 배정한다. 실제 강의 원문은 추가 확인 대상이다.': '분산 '
                                                                                                  'serving과 '
                                                                                                  '양자화, '
                                                                                                  'prefill/decode, '
                                                                                                  'KV cache, '
                                                                                                  'kernel 및 '
                                                                                                  'compiler가 '
                                                                                                  '주차별 주제로 '
                                                                                                  '배정돼 있다. '
                                                                                                  '공개된 주제 '
                                                                                                  '목록과 실제 구현 '
                                                                                                  '과제는 구분해서 '
                                                                                                  '읽는다.',
 '문맥 budget, compaction과 디스크 기반 remember/recall을 구현하고 세션 간 지속과 분리를 검사한다. 기업 보존과 삭제, 감사 전체는 요구되지 않는다.': '문맥 '
                                                                                                       'budget과 '
                                                                                                       'compaction, '
                                                                                                       '디스크 '
                                                                                                       '기반 '
                                                                                                       'remember/recall을 '
                                                                                                       '구현하고 '
                                                                                                       '세션 간 '
                                                                                                       '지속과 '
                                                                                                       '분리를 '
                                                                                                       '검사한다. '
                                                                                                       '구현 '
                                                                                                       '실습의 '
                                                                                                       '범위는 '
                                                                                                       '기업의 '
                                                                                                       '보존과 '
                                                                                                       '삭제, '
                                                                                                       '감사 '
                                                                                                       '체계 '
                                                                                                       '전체와 '
                                                                                                       '구분한다.',
 'RAG, tool calling, MCP, harness, 문맥 budget, memory와 coding agent를 원리, 구조로 설명한다. 실행 구현 과제의 증거는 아니다.': 'RAG와 '
                                                                                                       'tool '
                                                                                                       'calling, '
                                                                                                       'MCP, '
                                                                                                       'harness와 '
                                                                                                       '문맥 '
                                                                                                       'budget, '
                                                                                                       'memory '
                                                                                                       '및 '
                                                                                                       'coding '
                                                                                                       'agent의 '
                                                                                                       '원리와 '
                                                                                                       '구조를 '
                                                                                                       '설명한다.',
 'memory와 multi-agent를 별도 강의로 다루며 framework, MCP, 최적화 방법을 배정한다. 일반 프로젝트 선택지를 필수 고급 구현으로 확대하지 않는다.': 'Memory와 '
                                                                                                    'multi-agent, '
                                                                                                    'framework와 '
                                                                                                    'MCP 및 '
                                                                                                    '최적화 방법이 '
                                                                                                    '강의 주제로 '
                                                                                                    '배정돼 있다. '
                                                                                                    '이 목록 '
                                                                                                    '자체가 모든 '
                                                                                                    '고급 기술의 '
                                                                                                    '필수 구현 '
                                                                                                    '과제를 '
                                                                                                    '뜻하지는 '
                                                                                                    '않는다.',
 '배정된 AI Scientist의 아이디어, 실험, 검토, 다음 iteration을 잇는 개선 loop를 원 논문에서 읽었다. exact assigned revision은 미확인이다.': '지정 '
                                                                                                          '논문 '
                                                                                                          'AI '
                                                                                                          'Scientist에서 '
                                                                                                          '아이디어와 '
                                                                                                          '실험, '
                                                                                                          '검토 '
                                                                                                          '및 '
                                                                                                          '다음 '
                                                                                                          'iteration을 '
                                                                                                          '연결하는 '
                                                                                                          '개선 '
                                                                                                          'loop를 '
                                                                                                          '살펴본다. '
                                                                                                          '수업에서 '
                                                                                                          '배정한 '
                                                                                                          '정확한 '
                                                                                                          '논문 '
                                                                                                          '판본은 '
                                                                                                          '확인되지 '
                                                                                                          '않았다.',
 '2025 가을의 test-time scaling, verifier, planning, memory, 자기개선 읽기 목록과 연구 프로젝트를 확인했다. 특정 기술의 필수 구현 원문은 미확인이다.': '2025 '
                                                                                                               '가을 '
                                                                                                               '강의계획에 '
                                                                                                               'test-time '
                                                                                                               'scaling, '
                                                                                                               'verifier, '
                                                                                                               'planning과 '
                                                                                                               'memory, '
                                                                                                               '자기개선 '
                                                                                                               '읽기 '
                                                                                                               '및 '
                                                                                                               '연구 '
                                                                                                               '프로젝트가 '
                                                                                                               '포함된다. '
                                                                                                               '개별 '
                                                                                                               '기술의 '
                                                                                                               '필수 '
                                                                                                               '구현 '
                                                                                                               '과제는 '
                                                                                                               '공개 '
                                                                                                               '자료에서 '
                                                                                                               '확인되지 '
                                                                                                               '않았다.',
 '소비자, 실패 비용, baseline, 차원, 대표/도전 사례, gold/dev/test, judge 보정, expert review, 개선 검사를 workflow card에 설계한다. 전체 자동 평가 구현을 요구한다고 확대하지 않는다.': '소비자와 '
                                                                                                                                         '실패 '
                                                                                                                                         '비용, '
                                                                                                                                         'baseline과 '
                                                                                                                                         '평가 '
                                                                                                                                         '차원, '
                                                                                                                                         '대표 '
                                                                                                                                         '및 '
                                                                                                                                         '도전 '
                                                                                                                                         '사례, '
                                                                                                                                         'gold/dev/test, '
                                                                                                                                         'judge '
                                                                                                                                         '보정과 '
                                                                                                                                         'expert '
                                                                                                                                         'review '
                                                                                                                                         '및 '
                                                                                                                                         '개선 '
                                                                                                                                         '검사를 '
                                                                                                                                         'workflow '
                                                                                                                                         'card로 '
                                                                                                                                         '설계한다.',
 'cold-start predictor 구현, hidden test, log-loss, 선택 adaptive labeling과 방법, validation ablation, failure analysis 보고서를 요구한다. L4 독립 연구를 모든 학생의 필수 조건으로 확정하지 않는다.': 'Cold-start '
                                                                                                                                                                  'predictor를 '
                                                                                                                                                                  '구현하고 '
                                                                                                                                                                  'hidden '
                                                                                                                                                                  'test의 '
                                                                                                                                                                  'log-loss로 '
                                                                                                                                                                  '비교한다. '
                                                                                                                                                                  '선택 '
                                                                                                                                                                  '활동인 '
                                                                                                                                                                  'adaptive '
                                                                                                                                                                  'labeling과 '
                                                                                                                                                                  '방법 '
                                                                                                                                                                  '설명, '
                                                                                                                                                                  'validation '
                                                                                                                                                                  'ablation '
                                                                                                                                                                  '및 '
                                                                                                                                                                  'failure '
                                                                                                                                                                  'analysis '
                                                                                                                                                                  '보고서를 '
                                                                                                                                                                  '포함한다.',
 '고정 2026 archive의 A4는 원본과 같은 해시이고 본문은 2026이다. benchmark, judge, red-team 구현 요구를 확인했다. 표지 2025는 정정됐다고 주장하지 않는다.': 'A4에서 '
                                                                                                                  'benchmark와 '
                                                                                                                  'LLM '
                                                                                                                  'Judge, '
                                                                                                                  'Red '
                                                                                                                  'Teaming '
                                                                                                                  '절차를 '
                                                                                                                  '구현한다. '
                                                                                                                  'PDF '
                                                                                                                  '표지와 '
                                                                                                                  '본문의 '
                                                                                                                  '연도 '
                                                                                                                  '차이는 '
                                                                                                                  '강의 '
                                                                                                                  '안내에서 '
                                                                                                                  '확인할 '
                                                                                                                  '수 '
                                                                                                                  '있다.',
 'ZIP의 README, gsm8k.py, llm_judge.py, redteam.py가 PDF의 세 실습과 일치한다. 파일 내용만 조사했으며 실행하지 않았다.': 'A4는 GSM8K 평가와 '
                                                                                             'LLM Judge, Red '
                                                                                             'Teaming을 위한 '
                                                                                             'starter code를 '
                                                                                             '제공한다. README와 '
                                                                                             'gsm8k.py, '
                                                                                             'llm_judge.py, '
                                                                                             'redteam.py에서 '
                                                                                             '작업 범위를 확인한다.',
 'Winter 2026으로 명시된 고정 archive가 같은 A4 PDF와 starter ZIP을 연결한다.': None,
 'reading [2]의 CV 추정 대상, 분산과 nested-CV 신뢰구간 방법을 읽었다.': '지정 읽기에서 cross-validation의 추정 대상과 분산, nested-CV 신뢰구간을 '
                                                       '구하는 방법을 살펴본다.',
 'reading [12]의 분포 이동 아래 adaptive conformal calibration과 오차 통제를 읽었다.': '지정 읽기에서 분포 이동에 대응하는 adaptive '
                                                                       'conformal calibration과 오차 통제를 살펴본다.',
 '2026 봄의 benchmark, bootstrap, 타당성, shift, conformal prediction을 배정한다. 과제는 Canvas에 배포되어 공개 원문 미확인이다.': '2026 '
                                                                                                        '봄 '
                                                                                                        '강의계획에는 '
                                                                                                        'benchmark와 '
                                                                                                        'bootstrap, '
                                                                                                        '타당성 '
                                                                                                        '및 '
                                                                                                        '분포 '
                                                                                                        '변화, '
                                                                                                        'conformal '
                                                                                                        'prediction이 '
                                                                                                        '포함된다. '
                                                                                                        '과제 '
                                                                                                        '명세는 '
                                                                                                        'Canvas에서 '
                                                                                                        '배포되어 '
                                                                                                        '공개 '
                                                                                                        '원문이 '
                                                                                                        '제공되지 '
                                                                                                        '않는다.'}


def study_evidence_summary(evidence):
    return STUDY_SUMMARY_TRANSLATIONS.get(evidence["summary"], evidence["summary"])


QUARTERS = {'autumn': '가을', 'winter': '겨울', 'spring': '봄', 'summer': '여름'}
DEPTHS = {1: '소개', 2: '원리 설명', 3: '구현 요구', 4: '독립 연구'}
PARTICIPATION = {'required': '필수', 'optional': '선택', 'conditional': '조건부 또는 면제 가능'}
COURSE_PAGE_KINDS = {'institutional_course', 'course_staff_site', 'faculty_site'}

# Presentation translations are keyed by the exact recorded summary, not course ID.
# Changed or future offering descriptions therefore keep their own original text.
ASSESSMENT_TRANSLATIONS = {
    '4 assignments + default/custom final project; A4 temporal metadata conflict retained.':
        '과제 4개와 기본형 또는 자율 주제의 기말 프로젝트가 있습니다. A4 PDF의 표지 연도가 자료 학기와 다르므로, 연결된 Winter 2026 아카이브와 함께 확인하세요.',
    '5 implementation assignments; A5 optional safety/DPO supplement is not required coverage.':
        '구현 과제 5개가 있습니다. A5의 Safety/DPO 보충 과제는 선택입니다.',
    'No homework; midterm and final.': '과제 없이 중간고사와 기말고사로 평가합니다.',
    '4 named assignments and project; detailed assignments on Ed not publicly inspected.':
        '과제 4개와 프로젝트가 있습니다. 상세 과제는 Ed에서 배포됩니다. 아래에서는 공개된 강의계획과 지정 읽기 자료를 볼 수 있습니다.',
    '2 applied homework assignments, quizzes, paper video and project; catalog says 3 homework assignments.':
        '응용 과제 2개와 과제 기반 퀴즈, 논문 영상 발표, 프로젝트가 있습니다. 카탈로그에는 과제 3개로 기재되어 있으므로 실제 과제 구성은 해당 학기의 수업 안내를 확인하세요.',
    'Homeworks and substantial quarter-long project; individual homework contents not inspected.':
        '과제와 학기 전체에 걸친 프로젝트가 있습니다. 이 안내는 과제별 상세 제출 요구까지 포함하지 않습니다.',
    '3 homeworks and original research project; public task-level rubrics not inspected.':
        '과제 3개와 독창적 연구 프로젝트가 있습니다. 과제별 상세 채점 기준은 이 안내에서 제공하지 않습니다.',
    'Validity analysis, predictive evaluation competition and separate final project.':
        '타당성 분석 과제와 예측 평가 경진대회, 별도의 기말 프로젝트가 있습니다.',
    '4 math/coding homework sets on Canvas and final project; public handouts not inspected.':
        '수학과 코딩을 포함한 과제 4개와 기말 프로젝트가 있습니다. 과제는 Canvas에서 배포됩니다.',
    'Discovery brief, working prototype and project gates with evaluation and ship decision.':
        'Discovery Brief와 작동하는 프로토타입을 만들고 프로젝트 단계별 검토를 거칩니다. 평가 근거와 출시 여부 판단을 연결합니다.',
    'Reviewed 2026 weeks 1–3 assignments; no blanket claim for later weeks or whole F2.':
        '주차별 실습과 프로젝트로 AI 도구를 활용한 개발을 다룹니다. 아래에서는 이 로드맵의 주제와 연결한 개별 과제를 볼 수 있습니다.',
    'AI-assisted making, bug reports and verification; no requirement to write/read code independently.':
        'AI 도구로 소프트웨어를 만들고 버그 보고서와 검증 결과를 제출합니다. 독립적인 코드 읽기와 작성을 수료 조건으로 요구하지 않습니다.',
}


def offering_anchor(oid):
    return oid.replace('.', '-')


def offering_term(offering):
    return f'{offering["year"]} {QUARTERS[offering["quarter"]]}'


def readable_source_url(url):
    """Show the same pinned GitHub PDF through its repository reader."""
    parsed = urlsplit(url)
    parts = parsed.path.split('/', 4)
    if parsed.hostname == 'raw.githubusercontent.com' and parsed.path.endswith('.pdf') and len(parts) == 5:
        _, owner, repository, revision, filename = parts
        return urlunsplit(('https', 'github.com', f'/{owner}/{repository}/blob/{revision}/{filename}',
                           parsed.query, parsed.fragment))
    return url


def course_material_url(offering, sources, evidence):
    source_ids = list(dict.fromkeys(offering['material_source_ids'] +
                                   [evidence[eid]['source_id'] for eid in offering['evidence_ids']]))
    materials = [sources[sid] for sid in source_ids]
    pages = [s for s in materials if s['kind'] in COURSE_PAGE_KINDS]
    archives = [s for s in pages if '/archive/' in s['url'] and not s['url'].endswith('.pdf')]
    if pages or materials:
        return readable_source_url((archives or pages or materials)[0]['url'])
    return None


def course_page_links(data, offering):
    """Keep syllabus, schedule and logistics links inside the same offering's sources."""
    sources, evidence = indexed(data, 'source'), indexed(data, 'evidence')
    pages = [sources[sid] for sid in offering['material_source_ids']
             if sources[sid]['kind'] in COURSE_PAGE_KINDS and not sources[sid]['url'].endswith('.pdf')]
    homes = [s for s in pages if s['id'].endswith('-home')]
    archived = [s for s in homes if '/archive/' in s['url']]
    home = (archived or homes)[0]['url'] if archived or homes else course_material_url(offering, sources, evidence)
    syllabus = next((s['url'] for s in pages if 'syllabus' in urlsplit(s['url']).path), None)
    schedule = next((s['url'] for s in pages if 'schedule' in urlsplit(s['url']).path), None)
    plan = syllabus or schedule or home
    links = [('강의 소개와 Syllabus', home)] if home == plan else [('강의 소개', home), ('Syllabus와 강의계획', plan)]
    for token, label in [('course_info', '수강 안내와 평가'), ('logistics', '수강 안내와 평가'),
                         ('project', '프로젝트 안내')]:
        match = next((s['url'] for s in pages if token in urlsplit(s['url']).path), None)
        if match:
            links.append((label, match))
    return [(label, url) for label, url in links if url]


def syllabus_url(data, offering):
    return next((url for label, url in course_page_links(data, offering)
                 if 'Syllabus' in label), None)


def published_track_courses(data, aid):
    """Course membership comes from published coverage of this track's own technologies."""
    technologies = indexed(data, 'technology')
    offerings = indexed(data, 'offering')
    grouped = defaultdict(list)
    for row in data['coverage']:
        if (row['verification_status'] == 'evidence_supported' and row['temporal_status'] == 'published'
                and technologies[row['technology_id']]['area_id'].split('.')[0] == aid):
            grouped[row['offering_id']].append(row)
    order = {c['id']: i for i, c in enumerate(data['course'])}
    return [(offerings[oid], grouped[oid]) for oid in sorted(
        grouped, key=lambda oid: (order[offerings[oid]['course_id']], offerings[oid]['year'], oid))]


def track_course_section(data, aid, guide_path='../courses/README.md', topic_path='../learning/CONTENTS.md',
                         catalog_path='../TECHNOLOGY_CATALOG.md'):
    courses, technologies = indexed(data, 'course'), indexed(data, 'technology')
    text = '<a id="courses"></a>\n\n## Stanford 강의와 Syllabus\n\n'
    text += ('이 분야에 연결된 강의와 읽을 부분입니다. 강의 이름에서 선수지식과 과제, 평가 및 자료 목록을 볼 수 있습니다. '
             '아래 연결은 강의 전체를 필수로 수강해야 한다는 뜻은 아닙니다.\n\n')
    for offering, rows in published_track_courses(data, aid):
        course = courses[offering['course_id']]
        label = course['canonical_code'] + ': ' + course['catalog_title']
        text += f'### [{label}]({guide_path}#{offering_anchor(offering["id"])})\n\n'
        text += offering_term(offering)
        url = syllabus_url(data, offering)
        if url:
            text += f' / [Syllabus와 강의계획]({url})'
        text += '\n\n'
        tids = set(r['technology_id'] for r in rows)
        units = [u for u in data['content_unit'] if u['primary_area_id'].split('.')[0] == aid
                 and any(r['id'] in u['coverage_ids'] for r in rows)]
        if units:
            text += '**함께 읽을 주제**: ' + ', '.join(
                f'[{u["name"]}]({topic_path}#{u["id"].replace(".", "-")})' for u in units) + '\n\n'
        text += '**이 분야에서 볼 내용**: ' + ', '.join(
            f'[{t["name"]}]({catalog_path}#{t["id"].replace(".", "-")})'
            for t in technologies.values() if t['id'] in tids) + '\n\n'
    return text


def prerequisite_text(offering):
    expression = offering['prerequisites']['expression']
    if not expression:
        return '공식 선수조건은 이 자료에서 확인되지 않았습니다.'
    required, recommended = [], []
    for clause in expression['clauses']:
        value = clause['value']
        if clause['type'] == 'recommended':
            recommended.append(value)
        else:
            if clause['type'] in {'equivalent', 'course_code_or_equivalent'}:
                value += ' (동등한 배경 가능)'
            required.append(value)
    parts = []
    if required:
        prefix = '다음 중 하나: ' if expression['operator'] == 'any' else '필요한 배경: '
        parts.append(prefix + '; '.join(required))
    if recommended:
        parts.append('권장: ' + '; '.join(recommended))
    return '\n\n'.join(parts)


def material_link(ev, source, coverage_depth):
    locator = ev['locator']['section']
    if ev['locator']['pages']:
        locator += ', PDF ' + ', '.join(map(str, ev['locator']['pages'])) + '쪽'
    link = f'[{locator}]({readable_source_url(source["url"])})'
    level = material_depth(ev, coverage_depth)
    if level < coverage_depth:
        link += f' (이 자료는 L{level} {DEPTHS[level]})'
    return link


def evidence_links(data, evidence_ids, coverage_depth):
    evidence, sources = indexed(data, 'evidence'), indexed(data, 'source')
    links = [material_link(evidence[eid], sources[evidence[eid]['source_id']], coverage_depth)
             for eid in evidence_ids]
    return '<br>'.join(dict.fromkeys(links))


def course_guide(data, table, track_documents):
    """One shared course description per reviewed offering, without new coverage judgments."""
    offerings = indexed(data, 'offering')
    areas, technologies = indexed(data, 'area'), indexed(data, 'technology')
    selected = [(course, offerings[course['latest_reviewed_offering_id']]) for course in data['course']
                if course['latest_reviewed_offering_id']]

    def area_link(aid):
        foundations = {aid: 'foundations/' + path for aid, path in FOUNDATION_PAGES.items()}
        path = track_documents.get(aid) or foundations.get(aid) or 'TECHNOLOGY_CATALOG.md#area-' + aid.replace('.', '-').lower()
        return f'[{aid} {areas[aid]["name"]}](../{path})'

    def materials(rows):
        groups = defaultdict(list)
        for row in rows:
            key = (row['depth'], row['participation'], row['verification_status'], row['temporal_status'], tuple(row['evidence_ids']))
            groups[key].append(row)
        entries = []
        for (depth, participation, status, temporal_status, eids), group in groups.items():
            names = ', '.join(f'[{technologies[r["technology_id"]]["name"]}]'
                             f'(../TECHNOLOGY_CATALOG.md#{r["technology_id"].replace(".", "-")})' for r in group)
            state = ' (공개 예정)' if status == 'planned' or temporal_status != 'published' else ' (내용 확인 필요)' if status != 'evidence_supported' else ''
            entries.append([names, evidence_links(data, eids, depth),
                            f'L{depth} {DEPTHS[depth]}, {PARTICIPATION[participation]}' + state])
        return table(['공부할 내용', '강의자료와 읽을 부분', '원 강의의 수준과 참여'], entries)

    text = '<a id="stanford-courses"></a>\n\n# Stanford 강의와 학습 자료\n\n'
    text += ('각 강의의 자료 학기, 선수지식과 과제, Syllabus 및 주제별 읽을 부분을 모았습니다. '
             '강의는 여러 분야에 걸쳐 연결되며, 각 트랙에서는 그 분야에 해당하는 부분을 찾아볼 수 있습니다.\n\n')
    text += ('아래 표는 공개 자료에서 확인한 부분입니다. 전체 Syllabus는 원문에서 읽을 수 있으며, '
             '같은 강의라도 학기가 달라지면 내용과 과제도 달라질 수 있습니다. '
             'L1~L4와 필수 및 선택은 원 강의의 요구를 나타냅니다.\n\n')
    text += table(['강의', '자료 학기', 'Syllabus와 강의계획'], [
        [f'[{c["canonical_code"]}: {c["catalog_title"]}](#{offering_anchor(o["id"])})', offering_term(o),
         f'[원문]({syllabus_url(data, o)})' if syllabus_url(data, o) else '별도 공개 자료 없음']
        for c, o in selected]) + '\n'
    for course, offering in selected:
        oid = offering['id']
        rows = [r for r in data['coverage'] if r['offering_id'] == oid]
        published = [r for r in rows if r['verification_status'] == 'evidence_supported' and r['temporal_status'] == 'published']
        pending = [r for r in rows if r not in published]
        roots = list(dict.fromkeys(technologies[r['technology_id']]['area_id'].split('.')[0] for r in published))
        text += f'<a id="{offering_anchor(oid)}"></a>\n\n'
        text += f'## {course["canonical_code"]}: {course["catalog_title"]}\n\n'
        text += f'**자료 학기**: {offering_term(offering)} ({offering["academic_year"]})\n\n'
        if offering['instructors']:
            text += '**교수자**: ' + ', '.join(offering['instructors']) + '\n\n'
        text += ' / '.join(f'[{label}]({url})' for label, url in course_page_links(data, offering)) + '\n\n'
        if roots:
            text += '**함께 공부할 분야**: ' + ', '.join(area_link(aid) for aid in roots) + '\n\n'
        text += '### 선수지식\n\n' + prerequisite_text(offering) + '\n\n'
        text += '원 강의의 수강 조건입니다. 특정 주제만 읽거나 API를 활용하는 실습의 선수조건과는 구분합니다.\n\n'
        text += '### 과제와 평가\n\n'
        summary = offering['assessment_summary']
        text += (ASSESSMENT_TRANSLATIONS.get(summary, summary) or '별도 평가 안내가 없습니다.') + '\n\n'
        text += '### Syllabus에서 함께 볼 내용과 자료\n\n'
        if published:
            for aid in roots:
                text += '**' + area_link(aid) + '**\n\n'
                text += materials([r for r in published if technologies[r['technology_id']]['area_id'].split('.')[0] == aid]) + '\n'
        else:
            text += '현재 제공하는 주제별 자료가 없습니다. 원문 강의계획을 확인하세요.\n\n'
        if pending:
            text += '### 공개 예정이거나 내용을 더 확인해야 하는 자료\n\n'
            text += materials(pending) + '\n'
        units = [u for u in data['content_unit'] if any(r['id'] in u['coverage_ids'] for r in published)]
        if units:
            text += '### 설명과 실습으로 이어가기\n\n'
            text += '\n'.join(f'- [{u["name"]}](../learning/CONTENTS.md#{u["id"].replace(".", "-")})' for u in units) + '\n\n'
        text += '[강의 목록](#stanford-courses) / [분야별 학습](../../README.md#parts)\n\n'
    return {'docs/courses/README.md': text.rstrip() + '\n'}
