"""Independent learner entrances and stable-ID document relocation."""
import posixpath
import re
from collections import defaultdict
from urllib.parse import unquote, urlsplit, urlunsplit

from model import indexed
from roadmap_views import FOUNDATION_PAGES, LEGACY_QUALITY_PAGES, FACET_PAGES, FACET_SCOPES, LEGACY_Q_SECTION, requirement_document, facet_materials
from learner_reports import (TRACK_DOCUMENTS, area_anchor, tech_anchor, study_topic_sections,
                             engineering_sections, pathway_assessments)
from course_views import course_guide, offering_anchor, syllabus_url, QUARTERS, material_link


PATHWAY_PAGES = {'pathway.agent-engineer': 'agent-engineer.md',
                'pathway.model-engineer': 'model-engineer.md',
                'pathway.ai-platform-engineer': 'platform-engineer.md',
                'pathway.applied-ai-ax': 'applied-ai-ax.md'}
NUMBERED_DOCUMENTS = {**{aid: 'docs/foundations/' + path for aid, path in FOUNDATION_PAGES.items()},
                      **{aid: 'docs/' + path for aid, path in TRACK_DOCUMENTS.items()}}
LEGACY_REQUIREMENT_FILES = {path: qid for qid, relative in LEGACY_QUALITY_PAGES.items()
                            for path in ['docs/' + relative, 'docs/' + relative.replace('/' + qid + '-', '/', 1)]}


def requirement_target(qid):
    path, fragment = requirement_document(qid)
    return 'docs/' + path, fragment


FILE_MOVES = {
    'docs/TECHNOLOGY_CATALOG.md': 'docs/topics/TECHNOLOGY_CATALOG.md',
    'docs/learning/CONTENTS.md': 'docs/topics/README.md',
    'docs/learning/AGENT_ENGINEER.md': 'docs/pathways/agent-engineer.md',
    'docs/learning/F0_PROBLEM_SOLVING.md': NUMBERED_DOCUMENTS['F0'],
    **{path.replace('/' + aid + '-', '/', 1): path for aid, path in NUMBERED_DOCUMENTS.items()},
    **{'docs/curriculum/' + path.split('/')[-1].removeprefix(aid + '-'): 'docs/' + path
       for aid, path in TRACK_DOCUMENTS.items()},
}


def relocated_target(path, fragment=''):
    """Resolve legacy section destinations without changing entity IDs."""
    if path == 'README.md' and fragment in {'quality', LEGACY_Q_SECTION}:
        return 'docs/' + TRACK_DOCUMENTS['T5'], 'quality-assurance'
    if path in LEGACY_REQUIREMENT_FILES:
        return requirement_target(LEGACY_REQUIREMENT_FILES[path])
    if path in {'docs/REQUIREMENT_PROFILES.md', 'docs/quality/requirements.md', 'docs/quality/README.md'}:
        qid = fragment.removeprefix('requirement-').upper()
        return requirement_target(qid) if qid in LEGACY_QUALITY_PAGES else ('docs/' + TRACK_DOCUMENTS['T5'], 'quality-assurance')
    if path in {'docs/TECHNOLOGY_CATALOG.md', 'docs/topics/TECHNOLOGY_CATALOG.md',
                'docs/domains/README.md', 'docs/modalities/README.md'}:
        fid = fragment.removeprefix('facet-').replace('-', '.', 1)
        if fid in FACET_PAGES:
            return 'docs/' + FACET_PAGES[fid], ''
    for folder, anchor in [('foundations', 'foundations'), ('domains', 'domains'), ('modalities', 'modalities')]:
        if path == 'docs/' + folder + '/README.md':
            return 'README.md', anchor
    if path == 'docs/tracks/README.md':
        aid = fragment.removeprefix('track-').upper()
        if aid in TRACK_DOCUMENTS:
            return 'docs/' + TRACK_DOCUMENTS[aid], ''
        return 'README.md', 'tracks'
    if path == 'docs/CURRICULUM.md':
        if fragment == 'framework':
            return 'README.md', 'connections'
        if fragment in {'parts', 'tracks', 'quality'}:
            return ('docs/' + TRACK_DOCUMENTS['T5'], 'quality-assurance') if fragment == 'quality' else ('README.md', fragment)
        if fragment in {'composition-f1', 'composition-f2'}:
            aid = fragment[-2:].upper()
            return 'docs/foundations/' + FOUNDATION_PAGES[aid], ''
        if fragment.startswith('composition-t') and fragment[-1:] in '123456':
            return 'docs/' + TRACK_DOCUMENTS['T' + fragment[-1]], ''
        if fragment in {'roles', 'composition', 'depth'}:
            return 'docs/pathways/README.md', 'depth' if fragment == 'depth' else ''
        if fragment == 'agent-engineer':
            return 'docs/pathways/agent-engineer.md', ''
        if fragment.startswith('role-content-'):
            pid = 'pathway.' + fragment[len('role-content-'):]
            if pid in PATHWAY_PAGES:
                return 'docs/pathways/' + PATHWAY_PAGES[pid], ''
        return 'README.md', ''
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
        destinations = [(entrance, '이 파트의 전체 구성'), ('README.md', '전체 지도')]
        seen = {owner}
        links = []
        for target, label in destinations:
            if target not in seen:
                links.append(link(owner, target, label))
                seen.add(target)
        return '\n' + ' / '.join(links) + '\n'

    for aid in ['F1', 'F2']:
        owner = area_page(aid)
        outline = areas[aid]['learning_outline']
        text = f'# {aid} {areas[aid]["name"]}\n\n{areas[aid]["definition"]}\n\n'
        text += '각 영역에서 기술 개요와 연결된 학습 자료를 확인할 수 있습니다.\n\n'
        if aid == 'F2':
            text += '[오류를 재현하고 같은 코드로 T4 문서 도우미 만들기](../pathways/f2-t4-pilot.md)\n\n'
        text += study_topic_sections(data, aid, '../learning/CONTENTS.md', '../TECHNOLOGY_CATALOG.md')
        text += engineering_sections(data, aid, table)
        text += '<details>\n<summary>전체 기술 분류와 권장 학습 흐름, 통합 프로젝트</summary>\n\n## 세부 영역\n\n'
        text += table(['영역', '다루는 내용', '기술'], [[link(owner, 'docs/TECHNOLOGY_CATALOG.md#' + area_anchor(child['id']), child['id'] + ' ' + child['name']), child['definition'], ', '.join(technology(owner, t['id']) for t in data['technology'] if t['area_id'] == child['id'])] for child in data['area'] if child['parent_id'] == aid])
        text += '\n위 묶음은 분류다. 실제 구현 선수지식은 각 기술의 설명에서 따로 확인한다.\n\n## 학습 흐름\n\n' + outline['goal'] + '\n\n'
        text += '다음은 권장 구성이다. 모든 단계를 모든 기술의 필수 선수조건으로 사용하지 않는다.\n\n'
        text += table(['단계', '주요 기술', '학습 후 수행'], [[s['name'], ', '.join(technology(owner, tid) for tid in s['technology_ids']), s['outcome']] for s in outline['stages']])
        units = [u for u in data['content_unit'] if u['primary_area_id'].split('.')[0] == aid]
        text += '\n## 개념과 실습\n\n' + (', '.join(topic(owner, u) for u in units) if units else '이 기반의 공통 학습 본문은 아직 제공하지 않는다. 각 기술의 참고 자료를 확인할 수 있다.') + '\n\n'
        text += '## 통합 프로젝트\n\n' + outline['capstone'] + '\n\n'
        text += '</details>\n\n' + footer(owner, 'docs/foundations/README.md')
        result[owner] = text

    result.update(course_guide(data, table, TRACK_DOCUMENTS))

    evidence = indexed(data, 'evidence')
    sources = indexed(data, 'source')
    offerings = indexed(data, 'offering')
    course_by_id = indexed(data, 'course')
    for facet in data['facet']:
        fid = facet['id']
        domain = facet['kind'] == 'domain'
        folder, title = ('domains', '도메인') if domain else ('modalities', '모달리티')
        owner = 'docs/' + FACET_PAGES[fid]
        text = f'# {facet["name"]}\n\n{FACET_SCOPES[fid]}\n\n'
        text += link(owner, 'README.md#' + folder, title) + '\n\n'
        material = facet_materials(data, facet)
        if material.prerequisites:
            text += '## 추가 선수지식\n\n'
            text += '\n'.join('- ' + technology(owner, tid) + ': ' + techs[tid]['definition'] for tid in material.prerequisites) + '\n\n'
        other_technologies = [t for t in material.technologies if t['id'] not in material.prerequisites]
        if other_technologies:
            text += '## 기술 개요\n\n'
            text += '\n'.join('- ' + technology(owner, t['id']) + ': ' + t['definition'] for t in other_technologies) + '\n\n'
        if material.units:
            text += '## 설명과 실습\n\n'
            text += '\n'.join('- ' + topic(owner, u) + ': ' + u['summary'] for u in material.units) + '\n\n'
        if material.label == '기술 개요만 제공':
            text += '현재는 기술 개요만 제공합니다. 실습과 원문 자료는 아직 없습니다.\n\n'
        elif material.label == '학습 자료 미제공':
            text += '이 항목의 기술 연결과 학습 자료는 아직 제공하지 않는다.\n\n'
        if material.originals:
            text += '## 기술별 원문 자료\n\n'
            for tid, (_, row, ev) in material.originals.items():
                offering = offerings[row['offering_id']]
                course = course_by_id[offering['course_id']]
                term = f'{course["canonical_code"]} {offering["year"]} {QUARTERS[offering["quarter"]]}'
                original = material_link(ev, sources[ev['source_id']], row['depth'])
                text += f'- {techs[tid]["name"]} / {term} / {original}\n'
            text += '\n'
        if material.courses:
            text += '## Stanford 참고 강의\n\n'
            for course in material.courses:
                oid = course['latest_reviewed_offering_id']
                offering = offerings[oid]
                text += '- ' + link(owner, 'docs/courses/README.md#' + offering_anchor(oid), course['canonical_code'] + ' ' + course['catalog_title'])
                text += f' / {offering["year"]} {QUARTERS[offering["quarter"]]}'
                url = syllabus_url(data, offering)
                text += (f' / [강의계획]({url})' if url else '') + '\n\n'
                for eid in course['evidence_ids']:
                    ev = evidence[eid]
                    if domain and ev['kind'] == 'syllabus' and ev['status'] == 'verified' and oid in ev['offering_ids']:
                        source = sources[ev['source_id']]
                        text += '  ' + ev['summary'] + ' [' + ev['locator']['section'] + '](' + source['url'] + ')\n\n'
        other = 'modalities' if domain else 'domains'
        text += link(owner, 'README.md#' + other, '모달리티' if domain else '도메인') + '에서 다른 적용 축을 살펴볼 수 있습니다.\n'
        text += footer(owner, 'README.md#' + folder)
        result[owner] = text

    owner = 'docs/pathways/README.md'
    text = '# 역할별 학습 과정\n\n역할별 과정은 여러 트랙의 지식을 조합한다. 공통 설명과 연습은 주제별 학습 본문에서 읽고, 과정별 프로젝트와 평가 산출물은 각 안내에서 확인한다.\n\n'
    rows = []
    for pathway in data['pathway']:
        path = 'docs/pathways/' + PATHWAY_PAGES[pathway['id']]
        outline = pathway['curriculum_outline']
        criteria = [link(owner, path + '#finish-' + t['proficiency_id'].lower(), t['proficiency_id'])
                    for t in pathway.get('completion_by_level', [])]
        rows.append([link(owner, path, pathway['name']), ', '.join(area(owner, aid) for aid in outline['primary_track_ids']),
                     ', '.join(area(owner, aid) for aid in outline['connected_area_ids']),
                     outline['capstone_goal'] + ('<br>' + ', '.join(criteria) if criteria else '')])
    text += table(['과정', '핵심 트랙', '함께 쓰는 분야', '프로젝트와 수료 기준'], rows)
    text += '\n[첫 파일럿 수업](f2-t4-pilot.md)에서는 F2에서 수정한 코드를 T4의 문서 검색에 사용한다. 합성 문서, 모의 API와 실행 검사를 함께 제공한다.\n\n'
    text += '<a id="depth"></a>\n\n## 자료의 수준과 학습 목표\n\nL1~L4는 자료에서 확인한 교육 요구의 깊이다. P1~P5는 과업별 성취 목표다. 자료의 깊이와 학습자의 실제 수행은 별도로 확인한다.\n\n'
    text += table(['교육 깊이', '내용과 요구'], [['L1 소개', '목적과 적용 상황, 한계 소개'], ['L2 원리 설명', '구조와 알고리즘, 가정과 tradeoff 설명'], ['L3 구현 요구', '구체적인 구현이나 실습 요구'], ['L4 독립 연구와 개선', '개선 가설과 baseline 비교, 효과와 한계 검증']]) + '\n'
    text += table(['성취 목표', '입증할 수행'], [[p['id'] + ' ' + p['name'], p['definition']] for p in data['proficiency_level']])
    text += '\n제출한 결과물과 직접 설명할 수 있는 내용을 함께 확인한다. 한 과업의 수행 결과를 다른 과업의 숙련 수준으로 자동 환산하지 않는다.\n'
    text += footer(owner, owner)
    result[owner] = text

    for pathway in data['pathway']:
        pilot = pathway.get('learner_guidance', {}).get('pilot_lesson')
        if pilot:
            lesson = '# ' + pilot['title'] + '\n\n' + pilot['summary'] + '\n\n'
            for section in pilot['sections']:
                lesson += '## ' + section['title'] + '\n\n' + section['body'] + '\n\n'
            result['docs/pathways/f2-t4-pilot.md'] = lesson.rstrip() + '\n'
        if pathway['id'] == 'pathway.agent-engineer':
            continue  # Existing six-module guide is moved, never duplicated.
        owner = 'docs/pathways/' + PATHWAY_PAGES[pathway['id']]
        outline = pathway['curriculum_outline']
        text = '# ' + pathway['name'] + '\n\n' + pathway['expected_outcome'] + '\n\n'
        text += table(['구성', '연결되는 분야'], [['필요한 기반', ', '.join(area(owner, aid) for aid in outline['foundation_area_ids'])], ['핵심 트랙', ', '.join(area(owner, aid) for aid in outline['primary_track_ids'])], ['함께 쓰는 분야', ', '.join(area(owner, aid) for aid in outline['connected_area_ids'])]])
        if pathway.get('completion_by_level'):
            text += '\n' + pathway_assessments(pathway)
        else:
            text += '\n이 과정은 학습 주제와 프로젝트 개요를 제공한다.\n\n'
        text += '## 실습에 쓰는 학습 주제\n\n'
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
        text += link(owner, 'docs/' + TRACK_DOCUMENTS['T5'] + '#quality-assurance', '평가와 품질보증') + '\n' + footer(owner, 'docs/pathways/README.md')
        result[owner] = text
    return result
