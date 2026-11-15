"""Independent learner entrances and stable-ID document relocation."""
import posixpath
import re
from collections import defaultdict
from urllib.parse import unquote, urlsplit, urlunsplit

from model import indexed
from learner_reports import (TRACK_DOCUMENTS, area_anchor, tech_anchor, facet_anchor,
                             units_for_technologies, study_topic_sections, study_steps_index)
from course_views import track_course_list, course_guide


FOUNDATION_PAGES = {'F0': 'ai-problem-solving.md', 'F1': 'ai-computational.md',
                    'F2': 'software-engineering.md'}
PATHWAY_PAGES = {'pathway.agent-engineer': 'agent-engineer.md',
                'pathway.model-engineer': 'model-engineer.md',
                'pathway.ai-platform-engineer': 'platform-engineer.md',
                'pathway.applied-ai-ax': 'applied-ai-ax.md'}
FILE_MOVES = {
    'docs/TECHNOLOGY_CATALOG.md': 'docs/topics/TECHNOLOGY_CATALOG.md',
    'docs/REQUIREMENT_PROFILES.md': 'docs/quality/requirements.md',
    'docs/learning/CONTENTS.md': 'docs/topics/README.md',
    'docs/learning/AGENT_ENGINEER.md': 'docs/pathways/agent-engineer.md',
    'docs/learning/F0_PROBLEM_SOLVING.md': 'docs/foundations/ai-problem-solving.md',
    **{'docs/curriculum/' + path.split('/')[-1]: 'docs/' + path
       for path in TRACK_DOCUMENTS.values()},
}
PARTS = [('F', '공통 역량과 기반', 'foundations', 'F0 공통 역량과 동등한 두 기반 F1/F2'),
         ('T', '전문 트랙', 'tracks', 'T1~T6의 세부 영역과 기술, 학습 흐름'),
         ('Q', '공통 품질 요건', 'quality', 'Q1~Q6의 의미와 분야별 확인할 결과물'),
         ('도메인', '적용 환경', 'domains', '업무와 산업, 연구 환경 및 추가 선수지식'),
         ('모달리티', '데이터의 유형과 표현', 'modalities', '언어와 영상, 음성 등 입력과 표현 방식')]


def relocated_target(path, fragment=''):
    """Resolve legacy section destinations without changing entity IDs."""
    if path == 'docs/CURRICULUM.md':
        if fragment in {'composition-f1', 'composition-f2'}:
            aid = fragment[-2:].upper()
            return 'docs/foundations/' + FOUNDATION_PAGES[aid], ''
        if fragment.startswith('composition-t') and fragment[-1:] in '123456':
            return 'docs/' + TRACK_DOCUMENTS['T' + fragment[-1]], ''
        if fragment in {'roles', 'composition', 'depth'}:
            return 'docs/pathways/README.md', 'depth' if fragment == 'depth' else ''
        if fragment == 'quality':
            return 'docs/quality/README.md', ''
        if fragment == 'agent-engineer':
            return 'docs/pathways/agent-engineer.md', ''
        if fragment.startswith('role-content-'):
            pid = 'pathway.' + fragment[len('role-content-'):]
            if pid in PATHWAY_PAGES:
                return 'docs/pathways/' + PATHWAY_PAGES[pid], ''
    if path == 'docs/TECHNOLOGY_CATALOG.md':
        if fragment.startswith('facet-dom-'):
            return 'docs/domains/README.md', fragment
        if fragment.startswith('facet-mod-'):
            return 'docs/modalities/README.md', fragment
    return FILE_MOVES.get(path, path), fragment


def rebase_url(url, old_owner, new_owner):
    parsed = urlsplit(url)
    if parsed.scheme or parsed.netloc or url.startswith('/'):
        return url
    path = posixpath.normpath(posixpath.join(posixpath.dirname(old_owner), unquote(parsed.path))) if parsed.path else old_owner
    target, fragment = relocated_target(path, unquote(parsed.fragment))
    relative = posixpath.relpath(target, posixpath.dirname(new_owner) or '.')
    if target == new_owner:
        relative = '' if fragment else posixpath.basename(target)
    return urlunsplit(('', '', relative, parsed.query, fragment))


def relocate_document(text, old_owner, new_owner=None):
    new_owner = new_owner or FILE_MOVES.get(old_owner, old_owner)
    if old_owner.endswith('.md'):
        text = re.sub(r'(\]\()([^\)\n]+)(\))',
                      lambda m: m[1] + rebase_url(m[2], old_owner, new_owner) + m[3], text)
    elif old_owner.endswith('.svg'):
        text = re.sub(r'((?:xlink:)?href=")([^"]+)(")',
                      lambda m: m[1] + rebase_url(m[2], old_owner, new_owner) + m[3], text)
    return text


def relocate_outputs(outputs):
    result = {}
    for old, text in outputs.items():
        new = FILE_MOVES.get(old, old)
        if new in result:
            raise ValueError('Duplicate learner document: ' + new)
        result[new] = relocate_document(text, old, new)
    return result


def part_outputs(data, table):
    areas, techs = indexed(data, 'area'), indexed(data, 'technology')
    result = {}

    def link(owner, target, label):
        path, _, fragment = target.partition('#')
        relative = posixpath.relpath(path, posixpath.dirname(owner))
        return f'[{label}]({relative}' + ('#' + fragment if fragment else '') + ')'

    def technology(owner, tid):
        return link(owner, 'docs/TECHNOLOGY_CATALOG.md#' + tech_anchor(tid), techs[tid]['name'])

    def topic(owner, unit):
        return link(owner, 'docs/learning/CONTENTS.md#' + unit['id'].replace('.', '-'), unit['name'])

    def area_page(aid):
        if aid in FOUNDATION_PAGES:
            return 'docs/foundations/' + FOUNDATION_PAGES[aid]
        return 'docs/' + TRACK_DOCUMENTS[aid]

    def area(owner, aid):
        return link(owner, area_page(aid), aid + ' ' + areas[aid]['name'])

    def footer(owner, entrance):
        destinations = [(entrance, '이 파트의 전체 구성'), ('docs/CURRICULUM.md', '전체 학습 과정'), ('README.md', '전체 지도')]
        seen = {owner}
        links = []
        for target, label in destinations:
            if target not in seen:
                links.append(link(owner, target, label))
                seen.add(target)
        return '\n' + ' / '.join(links) + '\n'

    owner = 'docs/CURRICULUM.md'
    text = '# 전체 학습 과정\n\n'
    text += '두 기반 위에서 전문 트랙을 공부하고, 공통 품질 요건을 적용하며 도메인과 모달리티로 범위를 넓힌다. F0의 문제 해결과 판단은 이 과정 전반에서 함께 사용한다.\n\n'
    text += '<a id="parts"></a>\n\n## 다섯 파트\n\n'
    text += table(['파트', '다루는 내용'], [[link(owner, 'docs/' + folder + '/README.md', code + ' ' + name), description] for code, name, folder, description in PARTS])
    text += '\nF1/F2는 동등한 기반이고 여섯 전문 트랙은 서로 연결된다. 이 구조가 모든 학습자의 일괄 수강 순서나 개별 기술의 필수 선수관계를 뜻하지는 않는다.\n\n'
    text += '<a id="framework"></a>\n\n## 트랙 사이의 연결\n\n![전문 트랙 사이의 자료와 기능 전달](assets/track-connections.svg)\n\n[연결 지도 크게 보기](assets/track-connections.svg)\n\n'
    text += '화살표는 자료와 기능이 전달되는 방향이다. 수강 순서를 뜻하지 않는다. 검색 자료와 모델 API를 활용하는 앱은 모델 사전훈련을 직접 구현하지 않고도 만들 수 있다.\n\n'
    text += '<a id="tracks"></a>\n\n' + link(owner, 'docs/tracks/README.md', '여섯 트랙의 세부 영역과 학습 흐름') + '\n\n'
    text += '## 역할별 과정과 공통 학습 본문\n\n'
    text += table(['학습 자료', '내용'], [[link(owner, 'docs/pathways/README.md', '역할별 과정'), '여러 트랙을 조합한 네 역할의 학습 과정과 프로젝트'], [link(owner, 'docs/learning/CONTENTS.md', '주제별 학습'), '공통 개념 설명과 실습, 평가 기준 및 원문 자료'], [link(owner, 'docs/TECHNOLOGY_CATALOG.md', '기술별 참고'), '기술의 정의와 분류, 구현 선수지식 및 참고 강의']])
    text += footer(owner, 'docs/CURRICULUM.md')
    result[owner] = text

    owner = 'docs/foundations/README.md'
    text = '# 공통 역량과 기반\n\nAI의 원리를 이해하고 소프트웨어로 구현하는 데 필요한 기초를 다룹니다. F0는 공통 역량이며, F1과 F2는 동등한 두 기반입니다.\n\n'
    for aid in FOUNDATION_PAGES:
        text += '## ' + area(owner, aid) + '\n\n' + areas[aid]['definition'] + '\n\n'
        units = [u for u in data['content_unit'] if u['primary_area_id'].split('.')[0] == aid]
        if aid == 'F0':
            text += '- ' + link(owner, area_page(aid), 'AI와 함께 문제를 정의하고 검증하는 실습') + '\n\n'
        else:
            text += '\n'.join('- ' + topic(owner, u) for u in units) + '\n\n'
    text += link(owner, 'docs/tracks/README.md', 'T 전문 트랙') + ' / ' + link(owner, 'docs/quality/README.md', 'Q 공통 품질 요건') + '\n'
    text += footer(owner, owner)
    result[owner] = text

    for aid in ['F1', 'F2']:
        owner = area_page(aid)
        outline = areas[aid]['learning_outline']
        text = f'# {aid} {areas[aid]["name"]}\n\n{areas[aid]["definition"]}\n\n'
        text += '주제 제목에서 설명과 실습으로, 원문 링크에서 참고 강의의 자료로 바로 이동할 수 있습니다.\n\n'
        text += study_topic_sections(data, aid, '../learning/CONTENTS.md', '../TECHNOLOGY_CATALOG.md')
        text += '<details>\n<summary>전체 기술 분류와 권장 학습 흐름, 통합 프로젝트</summary>\n\n## 세부 영역\n\n'
        text += table(['영역', '다루는 내용', '기술'], [[link(owner, 'docs/TECHNOLOGY_CATALOG.md#' + area_anchor(child['id']), child['id'] + ' ' + child['name']), child['definition'], ', '.join(technology(owner, t['id']) for t in data['technology'] if t['area_id'] == child['id'])] for child in data['area'] if child['parent_id'] == aid])
        text += '\n위 묶음은 분류다. 실제 구현 선수지식은 각 기술의 설명에서 따로 확인한다.\n\n## 학습 흐름\n\n' + outline['goal'] + '\n\n'
        text += '다음은 권장 구성이다. 모든 단계를 모든 기술의 필수 선수조건으로 사용하지 않는다.\n\n'
        text += table(['단계', '주요 기술', '학습 후 수행'], [[s['name'], ', '.join(technology(owner, tid) for tid in s['technology_ids']), s['outcome']] for s in outline['stages']])
        units = [u for u in data['content_unit'] if u['primary_area_id'].split('.')[0] == aid]
        text += '\n## 개념과 실습\n\n' + (', '.join(topic(owner, u) for u in units) if units else '이 기반의 공통 학습 본문은 아직 제공하지 않는다. 각 기술의 참고 자료를 확인할 수 있다.') + '\n\n'
        text += '## 통합 프로젝트\n\n' + outline['capstone'] + '\n\n'
        text += '</details>\n\n' + link(owner, 'docs/REQUIREMENT_PROFILES.md', '분야별 품질 요건과 결과물') + '\n' + footer(owner, 'docs/foundations/README.md')
        result[owner] = text

    owner = 'docs/tracks/README.md'
    text = '# 전문 분야\n\n여섯 분야에서 공부할 내용을 Step별로 정리했습니다. 각 항목을 열면 관련 기술과 설명, 실습 및 강의자료를 볼 수 있습니다.\n\n'
    text += ' / '.join(f'[{aid} {areas[aid]["name"]}](#track-{aid.lower()})' for aid in TRACK_DOCUMENTS) + '\n\n'
    for aid in TRACK_DOCUMENTS:
        text += f'<a id="track-{aid.lower()}"></a>\n\n'
        text += '## ' + area(owner, aid) + '\n\n' + areas[aid]['definition'] + '\n\n'
        text += study_steps_index(data, aid, TRACK_DOCUMENTS[aid].split('/')[-1])
        text += link(owner, area_page(aid) + '#courses', '이 분야의 참고 강의와 Syllabus') + '\n\n'
        text += '<details>\n<summary>Stanford 강의 목록</summary>\n\n' + track_course_list(data, aid) + '</details>\n\n'
    text += link(owner, 'docs/CURRICULUM.md#framework', '트랙 사이의 기능 연결') + ' / ' + link(owner, 'docs/pathways/README.md', '여러 트랙을 조합한 역할별 과정') + '\n' + footer(owner, owner)
    result[owner] = text

    result.update(course_guide(data, table, TRACK_DOCUMENTS))

    owner = 'docs/quality/README.md'
    text = '# 공통 품질 요건\n\n모든 분야의 구현과 운영에서 확인할 여섯 가지 기준입니다. 관련 주제에서 설명과 실습을 읽고, 각 요건에서 분야별 확인할 결과물을 볼 수 있습니다.\n\n'
    for q in data['requirement']:
        text += '## ' + link(owner, 'docs/REQUIREMENT_PROFILES.md#requirement-' + q['id'].lower(), q['id'] + ' ' + q['name']) + '\n\n' + q['definition'] + '\n\n'
        units = units_for_technologies(data, q['exemplar_technology_ids'])
        text += '\n'.join('- ' + topic(owner, u) for u in units) + '\n\n'
        text += '기술별 참고: ' + ', '.join(technology(owner, tid) for tid in q['exemplar_technology_ids']) + '\n\n'
    text += 'T5는 평가 방법을 설계하는 전문 분야이고, Q1은 각 구현에 그 평가를 적용하는 공통 기준입니다.\n\n'
    text += link(owner, 'docs/REQUIREMENT_PROFILES.md', '분야별 학습 수준과 확인할 결과물') + '에서 F1/F2와 T1~T6의 적용 범위를 비교한다. 이 학습 목표가 실제 서비스의 운영 조건을 모두 충족했다는 뜻은 아니다.\n\n'
    text += link(owner, 'docs/pathways/agent-engineer.md', 'Agent Engineer에서 실습과 평가에 적용하기') + '\n' + footer(owner, owner)
    result[owner] = text

    for kind, folder, title, field in [('domain', 'domains', '도메인', 'domain_ids'), ('modality', 'modalities', '모달리티', 'modality_ids')]:
        owner = 'docs/' + folder + '/README.md'
        facets = [f for f in data['facet'] if f['kind'] == kind]
        text = '# ' + title + '\n\n'
        text += ('도메인은 AI를 적용하는 업무와 산업, 연구 환경이다. 같은 기술도 적용 환경에 따라 추가 지식과 제약조건이 달라진다.\n\n' if kind == 'domain' else '모달리티는 데이터의 유형과 표현 방식이다. 하나의 도메인에서 여러 모달리티를 함께 사용할 수 있다.\n\n')
        text += ' / '.join(f'[{f["name"]}](#{facet_anchor(f["id"])})' for f in facets) + '\n\n'
        text += '현재 연결된 학습 주제와 기술별 자료를 모았습니다. 기술의 소속 분야와 구현 선수지식은 기술별 설명에서 확인할 수 있습니다.\n\n'
        for facet in facets:
            text += f'<a id="{facet_anchor(facet["id"])}"></a>\n\n## {facet["name"]}\n\n'
            tids = [t['id'] for t in data['technology'] if facet['id'] in t[field]]
            if facet['prerequisite_technology_ids']:
                text += '**추가 선수지식**: ' + ', '.join(technology(owner, tid) for tid in facet['prerequisite_technology_ids']) + '\n\n'
            if tids:
                units = units_for_technologies(data, tids)
                if units:
                    text += '\n'.join('- ' + topic(owner, u) for u in units) + '\n\n'
                text += '\n'.join('- ' + technology(owner, tid) + ': ' + techs[tid]['definition'] for tid in tids) + '\n\n'
            else:
                text += '이 항목의 기술 연결과 학습 자료는 아직 제공하지 않는다.\n\n'
        other = 'modalities' if kind == 'domain' else 'domains'
        text += link(owner, 'docs/' + other + '/README.md', '모달리티' if kind == 'domain' else '도메인') + '는 별도의 적용 축이다.\n'
        text += footer(owner, owner)
        result[owner] = text

    owner = 'docs/pathways/README.md'
    text = '# 역할별 학습 과정\n\n역할별 과정은 여러 트랙의 지식을 조합한다. 공통 설명과 연습은 주제별 학습 본문에서 읽고, 과정별 프로젝트와 평가 산출물은 각 안내에서 확인한다.\n\n'
    text += table(['과정', '핵심 트랙', '함께 쓰는 분야', '프로젝트 목표'], [[link(owner, 'docs/pathways/' + PATHWAY_PAGES[p['id']], p['name']), ', '.join(area(owner, aid) for aid in p['curriculum_outline']['primary_track_ids']), ', '.join(area(owner, aid) for aid in p['curriculum_outline']['connected_area_ids']), p['curriculum_outline']['capstone_goal']] for p in data['pathway']])
    text += '\nAgent Engineer는 여섯 모듈의 실습과 평가 안내를 제공한다. 나머지 세 과정은 학습 주제와 프로젝트 개요까지 제공한다.\n\n'
    text += '<a id="depth"></a>\n\n## 자료의 수준과 학습 목표\n\nL1~L4는 자료에서 확인한 교육 요구의 깊이다. P1~P5는 과업별 성취 목표다. 자료의 깊이와 학습자의 실제 수행은 별도로 확인한다.\n\n'
    text += table(['교육 깊이', '내용과 요구'], [['L1 소개', '목적과 적용 상황, 한계 소개'], ['L2 원리 설명', '구조와 알고리즘, 가정과 tradeoff 설명'], ['L3 구현 요구', '구체적인 구현이나 실습 요구'], ['L4 독립 연구와 개선', '개선 가설과 baseline 비교, 효과와 한계 검증']]) + '\n'
    text += table(['성취 목표', '입증할 수행'], [[p['id'] + ' ' + p['name'], p['definition']] for p in data['proficiency_level']])
    text += '\n제출한 결과물과 직접 설명할 수 있는 내용을 함께 확인한다. 한 과업의 수행 결과를 다른 과업의 숙련 수준으로 자동 환산하지 않는다.\n'
    text += footer(owner, owner)
    result[owner] = text

    for pathway in data['pathway']:
        if pathway['id'] == 'pathway.agent-engineer':
            continue  # Existing six-module guide is moved, never duplicated.
        owner = 'docs/pathways/' + PATHWAY_PAGES[pathway['id']]
        outline = pathway['curriculum_outline']
        text = '# ' + pathway['name'] + '\n\n' + pathway['expected_outcome'] + '\n\n'
        text += '이 페이지는 학습 주제와 프로젝트 개요를 제공한다. 단계별 세부 실습과 평가 안내는 아직 포함하지 않는다.\n\n'
        text += table(['구성', '연결되는 분야'], [['필요한 기반', ', '.join(area(owner, aid) for aid in outline['foundation_area_ids'])], ['핵심 트랙', ', '.join(area(owner, aid) for aid in outline['primary_track_ids'])], ['함께 쓰는 분야', ', '.join(area(owner, aid) for aid in outline['connected_area_ids'])]])
        text += '\n## 학습 흐름과 주제\n\n'
        groups = defaultdict(lambda: defaultdict(list))
        for unit in data['content_unit']:
            for placement in unit['placements']:
                if placement['pathway_id'] == pathway['id']:
                    groups[(placement['stage_order'], placement['stage'])][placement['use']].append(unit)
        names = {'core': '핵심 학습', 'preparation': '기초 보충', 'supplement': '함께 살펴보기', 'elective': '선택 심화'}
        for (number, stage), blocks in sorted(groups.items()):
            text += f'### {number}. {stage}\n\n'
            for kind, label in names.items():
                if blocks[kind]:
                    text += '**' + label + '**: ' + ', '.join(topic(owner, u) for u in blocks[kind]) + '\n\n'
        text += '## 통합 프로젝트\n\n' + outline['capstone_goal'] + '\n\n**품질과 운영의 책임**: ' + outline['q_responsibility'] + '\n\n'
        text += link(owner, 'docs/quality/README.md', 'Q 공통 품질 요건') + '\n' + footer(owner, 'docs/pathways/README.md')
        result[owner] = text
    return result
