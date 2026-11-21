"""Learner views of the existing framework and evidence-linked module proposals."""
from collections import defaultdict
from html import escape
import unicodedata

from model import indexed, material_depth
from roadmap_views import (overview_asset_path, overview_svg, roadmap_readme,
                           track_connections_svg, track_technology_svg, track_prerequisites, TRACK_DOCUMENTS,
                           ASSESSMENT_LABELS, area_document, requirement_document)
from course_views import readable_source_url, course_material_url, track_course_section, offering_anchor, study_evidence_summary, material_link


def area_anchor(area_id):
    return 'area-' + area_id.replace('.', '-').lower()


def tech_anchor(technology_id):
    return technology_id.replace('.', '-').lower()


def facet_anchor(facet_id):
    return 'facet-' + facet_id.replace('.', '-').lower()



def curriculum_link(area_id, prefix=''):
    if area_id in TRACK_DOCUMENTS:
        return prefix + TRACK_DOCUMENTS[area_id]
    if area_id == 'F0':
        return prefix + 'learning/F0_PROBLEM_SOLVING.md'
    return prefix + 'CURRICULUM.md#composition-' + area_id.lower()


def content_link(unit, prefix='learning/CONTENTS.md'):
    return f'[{unit["name"]}]({prefix}#{unit["id"].replace(".", "-")})'


def pathway_assessments(pathway):
    text = '<a id="completion"></a>\n\n## 수준별 필수 실습과 수료 기준\n\n'
    text += ' '.join(pathway['completion_criteria']) + '\n\n'
    for task in pathway['completion_by_level']:
        level = task['proficiency_id']
        text += f'<a id="finish-{level.lower()}"></a>\n\n### {level} {task["title"]}\n\n'
        text += '**필수 실습**\n\n'
        text += '\n'.join(f'{i}. {step}' for i, step in enumerate(task['practice_steps'], 1))
        text += '\n\n**혼자 수행할 과제**  ' + task['independent_task'] + '\n\n'
        text += '**제출물**  ' + task['artifact'] + '\n\n**수료 기준**\n\n'
        text += '\n'.join('- ' + criterion for criterion in task['criteria']) + '\n\n'
    return text


def units_for_technologies(data, technology_ids):
    targets = set(technology_ids)
    return [unit for unit in data.get('content_unit', []) if targets.intersection(unit['technology_ids'])]


def course_fact_examples(data, unit):
    """Select teaching facts already verified for this unit and offering."""
    coverage = indexed(data, 'coverage')
    evidence = indexed(data, 'evidence')
    sources = indexed(data, 'source')
    groups = defaultdict(list)
    for cid in unit['coverage_ids']:
        row = coverage[cid]
        if row['technology_id'] not in unit['technology_ids'] or row['verification_status'] != 'evidence_supported' or row['temporal_status'] != 'published':
            continue
        for eid in row['evidence_ids']:
            ev = evidence[eid]
            if ev['status'] != 'verified' or ev['kind'] not in {'assignment', 'lecture', 'reading', 'project', 'syllabus'}:
                continue
            if sources[ev['source_id']]['status'] != 'retrieved' or row['offering_id'] not in ev['offering_ids']:
                continue
            if study_evidence_summary(ev) is None:
                continue
            groups[row['offering_id']].append((ev, row))
    priority = {'assignment': 0, 'lecture': 1, 'project': 2, 'reading': 3, 'syllabus': 4}
    order = sorted(groups, key=lambda oid: (min(priority[e['kind']] for e, _ in groups[oid]),
                                           -max(r['depth'] for _, r in groups[oid]), oid))
    result = []
    for oid in order[:2]:
        chosen = []
        seen = set()
        for ev, row in sorted(groups[oid], key=lambda pair: (priority[pair[0]['kind']], -pair[1]['depth'], pair[0]['id'])):
            if ev['summary'] in seen:
                continue
            seen.add(ev['summary'])
            chosen.append({'evidence_id': ev['id'], 'coverage_id': row['id']})
            if len(chosen) == 3:
                break
        result.append({'offering_id': oid, 'facts': chosen})
    return result


def preview_coverage(data, unit):
    """Show one scoped, published example; pending material stays in the lesson."""
    coverage = indexed(data, 'coverage')
    candidates = [coverage[cid] for cid in unit['coverage_ids']
                  if coverage[cid]['technology_id'] in unit['technology_ids']
                  and coverage[cid]['verification_status'] == 'evidence_supported'
                  and coverage[cid]['temporal_status'] == 'published']
    targets = {tid: i for i, tid in enumerate(unit['technology_ids'])}
    return min(candidates, key=lambda c: (targets[c['technology_id']],
                                         c['participation'] != 'required', -c['depth'])) if candidates else None


def preview_source_text(data, row):
    """Keep every evidence link for the selected claim and its original scope."""
    evidence, sources = indexed(data, 'evidence'), indexed(data, 'source')
    offering = indexed(data, 'offering')[row['offering_id']]
    course = indexed(data, 'course')[offering['course_id']]
    tech = indexed(data, 'technology')[row['technology_id']]
    quarter = {'autumn': '가을', 'winter': '겨울', 'spring': '봄', 'summer': '여름'}[offering['quarter']]
    course_label = f'{course["canonical_code"]} {offering["year"]} {quarter}'
    links = []
    for eid in row['evidence_ids']:
        ev = evidence[eid]
        locator = ev['locator']['section']
        if ev['locator']['pages']:
            locator += ', PDF ' + ', '.join(map(str, ev['locator']['pages'])) + '쪽'
        link = f'[{course_label}: {locator}]({readable_source_url(sources[ev["source_id"]]["url"])})'
        if link not in links:
            links.append(link)
    level = {1: '소개', 2: '원리 설명', 3: '구현 요구', 4: '독립 연구'}[row['depth']]
    participation = {'required': '필수', 'optional': '선택', 'conditional': '조건부 또는 면제 가능'}[row['participation']]
    return '; '.join(links) + f' ({tech["name"]}, 원 강의 L{row["depth"]} {level}, {participation})'


def study_topic_sections(data, aid, content_path, catalog_path):
    """Topic titles lead to shared lessons; examples lead directly to original material."""
    if any(step['area_id'] == aid for step in data.get('study_step', [])):
        return study_steps_detail(data, aid, content_path, catalog_path)
    techs = indexed(data, 'technology')
    text = ''
    for child in [a for a in data['area'] if a['parent_id'] == aid]:
        text += f'<a id="study-{area_anchor(child["id"])}"></a>\n\n## {child["name"]}\n\n{child["definition"]}\n\n'
        units = [u for u in data['content_unit'] if u['primary_area_id'] == child['id']]
        for unit in units:
            text += f'<a id="study-{unit["id"].replace(".", "-")}"></a>\n\n'
            text += f'### {content_link(unit, content_path)}\n\n{unit["summary"]}\n\n'
            if unit['development_level'] == 'source_outline':
                text += '주제 개요와 참고 자료를 제공합니다.\n\n'
            row = preview_coverage(data, unit)
            if row:
                text += '- 원문 자료 예: ' + preview_source_text(data, row) + '\n\n'
            if unit['pending_coverage_ids']:
                text += '공개 예정인 추가 자료는 학습 본문에 따로 표시합니다.\n\n'
        if units:
            text += f'[이 영역의 기술과 선수지식]({catalog_path}#{area_anchor(child["id"])})\n\n'
        else:
            owned = [t for t in techs.values() if t['area_id'] == child['id']]
            related = units_for_technologies(data, [t['id'] for t in owned])
            if related:
                text += '\n'.join('- ' + content_link(u, content_path) for u in related) + '\n\n'
            text += '\n'.join(f'- [{t["name"]}]({catalog_path}#{tech_anchor(t["id"])})' for t in owned) + '\n\n'
            if not related:
                text += '기술별 설명에서 정의와 연결된 자료를 확인할 수 있습니다.\n\n'
    return text


def study_steps_for(data, aid):
    return sorted((step for step in data.get('study_step', []) if step['area_id'] == aid),
                  key=lambda step: step['order'])


def scheduled_topic(topic):
    return all(source['availability'] == 'scheduled' for source in topic['source_refs'])


def study_topic_materials(data, topics, unit_ids, content_path, catalog_path):
    technologies = indexed(data, 'technology')
    units, evidence = indexed(data, 'content_unit'), indexed(data, 'evidence')
    sources, offerings = indexed(data, 'source'), indexed(data, 'offering')
    courses = indexed(data, 'course')
    text = ''
    refs = []
    for topic in topics:
        first, *others = topic['technology_ids']
        pending = ' (예정 강의 주제)' if scheduled_topic(topic) else ''
        text += f'- <a id="{topic["id"].replace(".", "-")}"></a>[{topic["name"]}]({catalog_path}#{tech_anchor(first)}){pending}'
        if others:
            text += ' / ' + ', '.join(f'[{technologies[tid]["name"]}]({catalog_path}#{tech_anchor(tid)})' for tid in others)
        text += '\n'
        for ref in topic['source_refs']:
            if ref not in refs:
                refs.append(ref)
    text += '\n'
    if unit_ids:
        text += '**설명과 실습**: ' + ', '.join(content_link(units[uid], content_path) for uid in unit_ids) + '\n\n'
    text += '**강의에서 볼 부분**\n\n'
    for ref in refs:
        ev = evidence[ref['evidence_id']]
        offering = offerings[ref['offering_id']]
        course = courses[offering['course_id']]
        term = {'autumn': '가을', 'winter': '겨울', 'spring': '봄', 'summer': '여름'}[offering['quarter']]
        locator = ev['locator']['section']
        if ev['locator']['pages']:
            locator += ', PDF ' + ', '.join(map(str, ev['locator']['pages'])) + '쪽'
        pending = ' (예정)' if ref['availability'] == 'scheduled' else ''
        label = f'{course["canonical_code"]} {offering["year"]} {term}: {locator}'
        text += f'- [{label}]({readable_source_url(sources[ev["source_id"]]["url"])}){pending}\n'
    text += '\n'
    return text


def study_anchors(step, unit_ids, seen):
    anchors = [step['id'].replace('.', '-')]
    anchors.extend('study-' + uid.replace('.', '-') for uid in unit_ids)
    text = ''
    for anchor in anchors:
        if anchor not in seen:
            text += f'<a id="{anchor}"></a>\n\n'
            seen.add(anchor)
    return text


def subarea_study_sections(data, aid, content_path, catalog_path):
    children = [a for a in data['area'] if a['parent_id'] == aid]
    technologies = indexed(data, 'technology')
    units = indexed(data, 'content_unit')
    groups = defaultdict(list)
    for step in study_steps_for(data, aid):
        by_child = defaultdict(list)
        for topic in step['topics']:
            child = next(technologies[tid]['area_id'] for tid in topic['technology_ids']
                         if technologies[tid]['area_id'].split('.')[0] == aid)
            by_child[child].append(topic)
        lesson_areas = [units[uid]['primary_area_id'] for uid in step['content_unit_ids']]
        main_area = next((area for area in lesson_areas if area in by_child), next(iter(by_child)))
        for child, topics in by_child.items():
            groups[child].append((step, topics, child == main_area))

    text = '<a id="학습할-내용"></a>\n\n## 세부 영역\n\n'
    for child in children:
        text += f'- [{child["name"]}](#study-{area_anchor(child["id"])})\n'
    seen = set()
    for child in children:
        cid = child['id']
        text += f'\n<a id="study-{area_anchor(cid)}"></a>\n\n### {child["name"]}\n\n{child["definition"]}\n\n'
        covered = set()
        for step, topics, main_section in groups[cid]:
            covered.update(tid for topic in topics for tid in topic['technology_ids'])
            if main_section:
                text += study_anchors(step, step['content_unit_ids'], seen)
                text += f'#### {step["name"]}\n\n'
            elif len(topics) > 1:
                text += f'#### {technologies[topics[0]["technology_ids"][0]]["name"]}\n\n'
            if len(topics) == len(step['topics']):
                text += step['summary'] + '\n\n'
            text += study_topic_materials(data, topics, step['content_unit_ids'], content_path, catalog_path)
        others = [t for t in technologies.values() if t['area_id'] == cid and t['id'] not in covered]
        if others:
            text += '**기술 개요**\n\n'
            for t in others:
                text += f'- [{t["name"]}]({catalog_path}#{tech_anchor(t["id"])}): {t["definition"]}\n'
            text += '\n'
        if not groups[cid]:
            text += '이 영역에 연결된 강의 주제는 아직 없습니다.\n\n'
    return text


def study_steps_detail(data, aid, content_path, catalog_path):
    if aid in {'F1', 'T4'}:
        return subarea_study_sections(data, aid, content_path, catalog_path)
    areas = indexed(data, 'area')
    text = '## 세부 영역\n\n'
    for child in [a for a in areas.values() if a['parent_id'] == aid]:
        text += f'- <a id="study-{area_anchor(child["id"])}"></a>[{child["name"]}]({catalog_path}#{area_anchor(child["id"])}): {child["definition"]}\n'
    text += '\n## 학습할 내용\n\n'
    text += 'Syllabus의 주제를 학습 항목으로 묶었습니다. 각 Step에서 공부할 개념을 보고 설명과 실습, 강의자료로 이어갈 수 있습니다.\n\n'
    for step in study_steps_for(data, aid):
        text += f'{step["order"]}. [{step["name"]}](#{step["id"].replace(".", "-")})\n'
    text += '\n'
    seen = set()
    for step in study_steps_for(data, aid):
        text += study_anchors(step, step['content_unit_ids'], seen)
        text += f'### Step {step["order"]}. {step["name"]}\n\n{step["summary"]}\n\n'
        text += study_topic_materials(data, step['topics'], step['content_unit_ids'], content_path, catalog_path)
    text += 'Step 번호는 권장 정리 순서입니다. 직접 구현에 필요한 선수지식은 각 기술의 설명에서 따로 확인할 수 있습니다.\n\n'
    return text


def curriculum_readme(data, table):
    return roadmap_readme(data, table)


def engineering_sections(data, aid, table):
    """Place shared material with its owning field; keep criteria per project."""
    technologies = indexed(data, 'technology')
    areas = indexed(data, 'area')
    text = ''
    if aid == 'T5':
        text += '<a id="quality-assurance"></a>\n\n## 평가와 품질보증\n\n'
        text += '평가 체계를 설계하고 테스트와 회귀 검사, 안전성과 보안 검증으로 구현 결과를 확인합니다. 각 분야의 프로젝트에는 해당 분야의 평가 기준을 적용합니다.\n\n'
    if aid != 'T5' and any(technologies[tid]['area_id'].split('.')[0] == aid for q in data['requirement'] for tid in q['exemplar_technology_ids']):
        text += '## 구현과 운영에서 함께 볼 내용\n\n'
    for requirement in data['requirement']:
        qid = requirement['id']
        owned = [tid for tid in requirement['exemplar_technology_ids'] if technologies[tid]['area_id'].split('.')[0] == aid]
        if not owned:
            continue
        text += f'<a id="engineering-{qid.lower()}"></a>\n\n### {ASSESSMENT_LABELS[qid]}\n\n'
        text += '\n'.join('- [' + technologies[tid]['name'] + '](../TECHNOLOGY_CATALOG.md#' + tech_anchor(tid) + '): ' + technologies[tid]['definition'] for tid in owned) + '\n\n'
        units = units_for_technologies(data, owned)
        if units:
            text += '**설명과 실습**: ' + ', '.join(content_link(u, '../learning/CONTENTS.md') for u in units) + '\n\n'
        others = list(dict.fromkeys(technologies[tid]['area_id'].split('.')[0] for tid in requirement['exemplar_technology_ids'] if tid not in owned))
        if others:
            text += '**함께 볼 내용**: ' + ', '.join(f'[{other} {areas[other]["name"]}](../{area_document(other)}#engineering-{qid.lower()})' for other in others) + '\n\n'
    text += '<a id="project-assessment"></a>\n\n## 프로젝트 평가 기준\n\n'
    text += '각 분야에서 확인할 학습 목표와 결과물입니다. 실제 서비스의 운영 조건은 적용 환경과 책임 범위에 맞춰 별도로 확인합니다.\n\n'
    rows = []
    for profile in data['requirement_profile']:
        if profile['area_id'] != aid:
            continue
        qid = profile['requirement_id']
        owns = any(technologies[tid]['area_id'].split('.')[0] == aid for tid in indexed(data, 'requirement')[qid]['exemplar_technology_ids'])
        path, anchor = (area_document(aid), 'engineering-' + qid.lower()) if owns else requirement_document(qid)
        label = f'<a id="assessment-{qid.lower()}"></a>[{ASSESSMENT_LABELS[qid]}](../{path}#{anchor})'
        rows.append([label, f'L{profile["target_depth"]}', profile['expected_artifact']])
    return text + table(['확인할 항목', '학습 수준', '확인할 결과물'], rows) + '\n'


def track_curricula(data, table):
    """Separate study plans for the six tracks; shared lesson bodies stay linked."""
    areas = indexed(data, 'area')
    techs = indexed(data, 'technology')
    requirements = indexed(data, 'requirement')
    outputs = {}

    def technology(tid):
        return f'[{techs[tid]["name"]}](../TECHNOLOGY_CATALOG.md#{tech_anchor(tid)})'

    for aid, path in TRACK_DOCUMENTS.items():
        area = areas[aid]
        outline = area['learning_outline']
        children = [a for a in data['area'] if a['parent_id'] == aid]
        text = f'# {aid} {area["name"]}\n\n{area["definition"]}\n\n'
        text += ('[전체 지도](../../README.md) / '
                 f'[세부 영역과 기술](../TECHNOLOGY_CATALOG.md#{area_anchor(aid)}) / '
                 '[Stanford 강의와 Syllabus](#courses)\n\n')
        if aid == 'T4':
            text += '각 영역에서 기술 개요와 실습, 해당 주제를 다루는 강의자료를 볼 수 있습니다.\n\n'
            text += '[F2에서 만든 테스트로 문서 검색과 응답 검증 실습하기](../pathways/f2-t4-pilot.md)\n\n'
        else:
            text += '주제 제목을 누르면 설명과 실습을 읽을 수 있습니다. 원문 자료의 수준과 필수 여부는 해당 강의를 기준으로 표시합니다.\n\n'
        text += study_topic_sections(data, aid, '../learning/CONTENTS.md', '../TECHNOLOGY_CATALOG.md')
        text += engineering_sections(data, aid, table)
        text += track_course_section(data, aid)
        text += '<details>\n<summary>전체 기술 지도, 구현 선수지식과 권장 학습 흐름</summary>\n\n'
        text += '## 학습 목표\n\n' + outline['goal'] + '\n\n'
        text += '<a id="technology-map"></a>\n\n## 세부 기술 지도\n\n'
        text += f'![{aid}의 세부 영역과 소속 기술](../assets/technology-map-{aid.lower()}.svg)\n\n'
        text += ('큰 상자는 세부 영역, 작은 상자는 소속 기술이다. 위치와 묶음은 분류를 보여주며 학습 순서를 뜻하지 않는다. '
                 '지도를 열어 기술 이름을 누르면 정의와 참고 자료를 읽을 수 있다.\n\n')
        text += '<details>\n<summary>세부 영역의 범위</summary>\n\n'
        text += table(['세부 영역', '배우는 내용'], [
            [f'[{child["name"]}](../TECHNOLOGY_CATALOG.md#{area_anchor(child["id"])})', child['definition']]
            for child in children]) + '\n</details>\n\n'
        text += '<a id="prerequisites"></a>\n\n<details>\n<summary>직접 구현에 필요한 선수관계</summary>\n\n'
        text += ('선택한 기술을 직접 구현하기 전에 확인할 지식과 최소 수준이다. 기술의 분류나 아래의 권장 학습 흐름과 구분한다. '
                 'API를 활용하는 모듈의 준비 사항은 해당 모듈에서 확인한다.\n\n')
        needs = defaultdict(list)
        for dependency in track_prerequisites(data, aid):
            needs[dependency['source_id']].append(dependency)
        levels = {1: '소개', 2: '원리 설명', 3: '구현', 4: '연구'}
        text += table(['직접 구현할 기술', '먼저 확인할 선수지식'], [
            [technology(tid), '<br>'.join(technology(d['target_id']) +
             f' (L{d["minimum_depth"]} {levels[d["minimum_depth"]]})' for d in rows)]
            for tid, rows in needs.items()]) + '\n</details>\n\n'
        text += '## 필요한 기초\n\n'
        text += ('[F1의 수학과 모델 원리](../CURRICULUM.md#composition-f1), '
                 '[F2의 소프트웨어 개발과 검증](../CURRICULUM.md#composition-f2) 중 실습에 필요한 부분을 보충한다. '
                 '직접 구현에 필요한 선수지식은 각 기술의 설명에서, 모듈의 준비 사항은 역할별 과정에서 확인한다.\n\n')
        text += '<a id="study-flow"></a>\n\n## 학습 흐름\n\n'
        text += '권장 학습 순서다. 모든 단계를 각 기술의 필수 선수조건으로 해석하지 않는다.\n\n'
        shown_units = set()
        first_stage = {}
        for number, stage in enumerate(outline['stages'], 1):
            for tid in stage['technology_ids']:
                first_stage.setdefault(tid, number)
        for i, stage in enumerate(outline['stages'], 1):
            text += f'<a id="step-{i}"></a>\n\n### {i}. {stage["name"]}\n\n{stage["outcome"]}\n\n'
            text += '**주요 기술**: ' + ', '.join(technology(tid) for tid in stage['technology_ids']) + '\n\n'
            for dependency in data['dependency']:
                later = first_stage.get(dependency['target_id'], 0)
                if (dependency['relation'] == 'requires' and dependency['status'] != 'deprecated'
                        and dependency['source_id'] in stage['technology_ids'] and later > i):
                    text += ('**구현 전에**: ' + technology(dependency['source_id']) + ' 구현에는 '
                             f'[{later}단계](#step-{later})에서 다루는 ' + technology(dependency['target_id']) +
                             f'의 L{dependency["minimum_depth"]} 지식이 필요하다. 해당 설명을 먼저 확인한다.\n\n')
            units = units_for_technologies(data, stage['technology_ids'])
            if units:
                text += '**개념과 실습**\n\n'
                text += '\n'.join('- ' + content_link(unit, '../learning/CONTENTS.md') for unit in units) + '\n\n'
                shown_units.update(unit['id'] for unit in units)
        additional = [u for u in data.get('content_unit', [])
                      if u['primary_area_id'].split('.')[0] == aid and u['id'] not in shown_units]
        if additional:
            text += '## 이어서 공부할 주제\n\n'
            for child in children:
                units = [u for u in additional if u['primary_area_id'] == child['id']]
                if units:
                    text += '**' + child['name'] + '**\n\n'
                    text += '\n'.join('- ' + content_link(unit, '../learning/CONTENTS.md') for unit in units) + '\n\n'
        text += '## 통합 프로젝트\n\n' + outline['capstone'] + '\n\n'
        text += '## 관련 학습 과정\n\n'
        rows = []
        for pathway in data['pathway']:
            route = pathway.get('curriculum_outline', {})
            if aid in route.get('primary_track_ids', []):
                use = '이 과정의 핵심 분야'
            elif aid in route.get('connected_area_ids', []):
                use = '다른 트랙과 함께 사용하는 분야'
            else:
                continue
            link = f'[{pathway["name"]}](../CURRICULUM.md#role-content-{pathway["id"].split(".", 1)[1]})'
            if pathway['id'] == 'pathway.agent-engineer':
                link += '<br>[여섯 모듈의 상세 안내](../learning/AGENT_ENGINEER.md)'
            rows.append([link, use])
        text += table(['과정', '이 트랙과의 연결'], rows) + '\n'
        text += '</details>\n\n'
        text += (f'[이 분야의 학습 주제](../learning/CONTENTS.md#content-area-{aid.lower()}) / '
                 '[도메인](../domains/README.md) / [모달리티](../modalities/README.md) / '
                 '[다른 트랙 보기](../../README.md#tracks) / [전체 지도](../../README.md)\n')
        outputs['docs/' + path] = text
    return outputs


def learning_roadmap_svg(data):
    return overview_svg(data)


def navigation_outputs(data, table):
    areas = indexed(data, 'area')
    techs = indexed(data, 'technology')
    courses = indexed(data, 'course')
    offerings = indexed(data, 'offering')
    evidence = indexed(data, 'evidence')
    sources = indexed(data, 'source')
    competencies = indexed(data, 'competency')
    roots = [areas[k] for k in ['F0', 'F1', 'F2'] + [f'T{i}' for i in range(1, 7)]]
    children = defaultdict(list)
    direct_techs = defaultdict(list)
    competencies_by_tech = defaultdict(list)
    coverage_by_tech = defaultdict(list)
    for area in data['area']:
        children[area['parent_id']].append(area)
    for tech in data['technology']:
        direct_techs[tech['area_id']].append(tech)
    for competency in data['competency']:
        competencies_by_tech[competency['technology_id']].append(competency)
    for row in data['coverage']:
        coverage_by_tech[row['technology_id']].append(row)

    def belongs_to(area_id, ancestor_id):
        seen = set()
        while area_id and area_id not in seen:
            if area_id == ancestor_id:
                return True
            seen.add(area_id)
            area_id = areas[area_id]['parent_id']
        return False

    def tech_link(tid):
        return f'[{techs[tid]["name"]}](#{tech_anchor(tid)})'

    def area_link(aid):
        return f'[{aid} {areas[aid]["name"]}](#{area_anchor(aid)})'

    def facet_techs(facet):
        field = 'modality_ids' if facet['kind'] == 'modality' else 'domain_ids'
        return [t for t in data['technology'] if facet['id'] in t[field]]

    readme = curriculum_readme(data, table)

    catalog = '# 분야별 기술과 학습 자료\n\n'
    catalog += ('[전체 지도](../README.md#fields)의 분야를 세부 영역과 기술로 나누어 살펴본다. '
                '분야에서 세부 영역을 고르고 기술 이름을 누르면 정의와 학습 자료가 나온다. '
                '과정별 순서와 모듈, 프로젝트는 [역할별 과정](pathways/README.md)에서 볼 수 있다.\n\n')
    catalog += '<a id="categories"></a>\n\n## 분야 바로가기\n\n'
    catalog += table(['분야', '세부 영역'], [
        [area_link(a['id']), ', '.join(area_link(child['id']) for child in children[a['id']])]
        for a in roots])
    catalog += ('\n[모달리티와 도메인으로 찾기](#facets)는 별도의 적용 축이다. '
                '분야와 세부 영역, 기술의 소속 및 상위 개념은 **분류 관계**다. '
                '**구현 선수 기술**은 해당 기술을 직접 구현할 때 필요한 지식이며, '
                '**권장 학습 순서**는 필수 조건과 별도로 표시한다. 참고 강의의 공식 수강 조건과는 구분한다.\n\n')
    catalog += ('기술별 연습 목표는 직접 구현하는 L3 수준을 기준으로 한다. '
                '참고 자료에는 원 강의의 설명 및 과제 수준과 필수, 선택 여부를 표시했다. '
                '아직 공개되지 않은 내용은 예정 자료로 구분한다.\n\n')

    modules_by_tech = defaultdict(list)
    guided_module_ids = {mid for pathway in data['pathway'] if pathway['id'] == 'pathway.agent-engineer'
                         for mid in pathway['module_ids']}
    for module in data['module']:
        if module['id'] not in guided_module_ids or not module.get('learner_guidance'):
            continue
        for target in module['targets']:
            comp = competencies[target['competency_id']]
            modules_by_tech[comp['technology_id']].append(module)
    depth_names = {1: '소개', 2: '원리 설명', 3: '구현 요구', 4: '독립 연구'}
    participation = {'required': '필수', 'optional': '선택', 'conditional': '조건부 또는 면제 가능'}
    quarters = {'autumn': '가을', 'winter': '겨울', 'spring': '봄', 'summer': '여름'}
    following = defaultdict(list)
    prerequisites = defaultdict(list)
    broader = defaultdict(list)
    narrower = defaultdict(list)
    advice_before = defaultdict(list)
    advice_after = defaultdict(list)
    for relation in data['dependency']:
        if relation['status'] == 'deprecated':
            continue
        source, target = relation['source_id'], relation['target_id']
        if source not in techs or target not in techs:
            continue
        if relation['relation'] == 'requires':
            following[target].append(source)
            prerequisites[source].append(relation)
        elif relation['relation'] == 'is_a':
            broader[source].append(target)
            narrower[target].append(source)
        elif relation['relation'] == 'recommended_before':
            advice_after[source].append(target)
            advice_before[target].append(source)

    def material_table(rows):
        items = []
        for row in rows:
            offering = offerings[row['offering_id']]
            course = courses[offering['course_id']]
            label = f'{course["canonical_code"]} {offering["year"]} {quarters[offering["quarter"]]}'
            links = []
            for eid in row['evidence_ids']:
                ev = evidence[eid]
                source = sources[ev['source_id']]
                link = material_link(ev, source, row['depth'])
                if link not in links:
                    links.append(link)
            items.append([
                (f'[{label}]({course_material_url(offering, sources, evidence)})' if course_material_url(offering, sources, evidence) else label) + '<br>' +
                f'원 강의: L{row["depth"]} {depth_names[row["depth"]]}, {participation[row["participation"]]}' +
                ({'planned': ' (공개 예정)', 'provisional': ' (내용 확인 필요)'}.get(row['verification_status'], '')),
                '<br>'.join(links),
            ])
        return table(['참고 강의와 수준', '읽을 부분'], items)

    def technology_card(tech, level=4):
        tid = tech['id']
        text = f'<a id="{tech_anchor(tid)}"></a>\n\n' + '#' * level + f' {tech["name"]}\n\n'
        text += tech['definition'] + '\n\n'
        if tech['aliases']:
            text += '다른 이름: ' + ', '.join(tech['aliases']) + '\n\n'

        lineage, owner = [], tech['area_id']
        while owner:
            lineage.append(owner)
            owner = areas[owner]['parent_id']
        text += '**소속 분류**: ' + ' / '.join(area_link(aid) for aid in reversed(lineage)) + '\n\n'
        if broader[tid]:
            text += '**상위 기술 분류**: ' + ', '.join(tech_link(t) for t in broader[tid]) + '\n\n'
        if narrower[tid]:
            text += '**하위 기술 분류**: ' + ', '.join(tech_link(t) for t in narrower[tid]) + '\n\n'

        required = [tech_link(row['target_id']) + f' (L{row["minimum_depth"]} {depth_names[row["minimum_depth"]]})'
                    for row in prerequisites[tid]]
        if required:
            text += '**직접 구현에 필요한 선수지식**: ' + ', '.join(required) + '\n\n'

        units = units_for_technologies(data, [tid])
        if units:
            text += '**개념과 실습**: ' + ', '.join(content_link(u) for u in units) + '\n\n'

        published = [row for row in coverage_by_tech[tid] if row['verification_status'] == 'evidence_supported' and row['temporal_status'] == 'published']
        other = [row for row in coverage_by_tech[tid] if row not in published]
        text += '**학습 자료**\n\n'
        text += material_table(published) if published else '현재 이 기술의 참고 자료는 제공하지 않는다.\n'
        text += '\n'
        if other:
            text += '**공개 예정이거나 내용을 더 확인해야 하는 자료**\n\n' + material_table(other) + '\n'

        if following[tid] or advice_before[tid] or advice_after[tid] or tech['related_area_ids'] or tech['modality_ids'] + tech['domain_ids']:
            text += '<details>\n<summary>연결되는 구현과 권장 학습 순서</summary>\n\n'
            if following[tid]:
                text += '**이 지식을 바탕으로 구현할 기술**: ' + ', '.join(tech_link(t) for t in following[tid]) + '\n\n'
            if advice_before[tid] or advice_after[tid]:
                text += '**권장 학습 순서 (선수조건과 별도)**\n\n'
                if advice_before[tid]:
                    text += '- 먼저 살펴볼 기술: ' + ', '.join(tech_link(t) for t in advice_before[tid]) + '\n'
                if advice_after[tid]:
                    text += '- 다음에 살펴볼 기술: ' + ', '.join(tech_link(t) for t in advice_after[tid]) + '\n'
                text += '\n'
            if tech['related_area_ids']:
                text += '**다른 활용 분야**: ' + ', '.join(area_link(aid) for aid in tech['related_area_ids']) + '\n\n'
            if tech['modality_ids'] + tech['domain_ids']:
                facets = indexed(data, 'facet')
                text += '**적용 태그**: ' + ', '.join(f'[{facets[fid]["name"]}](#{facet_anchor(fid)})' for fid in tech['modality_ids'] + tech['domain_ids']) + '\n\n'
            text += '</details>\n\n'

        if competencies_by_tech[tid]:
            text += '<details>\n<summary>구현 연습과 확인할 결과</summary>\n\n'
            for comp in competencies_by_tech[tid]:
                text += '**연습 목표 (L3 구현)**: ' + comp['observable_outcome'] + '\n\n'
                text += '**완성할 결과물**: ' + comp['assessment_artifact'] + '\n\n'
                if comp['requirement_ids']:
                    text += '**관련 평가 기준**: ' + ', '.join(
                        f'[{ASSESSMENT_LABELS[qid]}](REQUIREMENT_PROFILES.md#requirement-{qid.lower()})'
                        for qid in comp['requirement_ids']) + '\n\n'
            if modules_by_tech[tid]:
                text += '**이 기술을 연습하는 모듈**: ' + ', '.join(
                    f'[{module["name"]}](learning/AGENT_ENGINEER.md#{module["id"].replace(".", "-")})'
                    for module in modules_by_tech[tid]) + '\n\n'
            text += '</details>\n\n'
        root = lineage[-1]
        text += f'[세부 영역](#{area_anchor(tech["area_id"])}) / [분야의 전체 구성](#{area_anchor(root)})'
        text += ' / [전체 지도](../README.md#fields)\n\n'
        return text

    def render_area(area, level=2):
        aid = area['id']
        text = f'<a id="{area_anchor(aid)}"></a>\n\n' + '#' * level + f' {aid} {area["name"]}\n\n'
        if aid == 'F0':
            text += area['definition'] + '\n\n'
            text += ('[F0 학습 안내와 실습](learning/F0_PROBLEM_SOLVING.md)에서 '
                     'AI 문제 해결과 판단을 연습한다.\n\n')
            for child in children[aid]:
                text += f'<a id="{area_anchor(child["id"])}"></a>\n\n### {child["id"]} {child["name"]}\n\n'
                text += child['definition'] + '\n\n'
                text += table(['관찰할 행동', '남길 결과물'], [
                    [f'[{row["name"]}](learning/F0_PROBLEM_SOLVING.md#{row["id"].replace(".", "-")})', row['assessment_artifact']]
                    for row in data['universal_competency'] if row['area_id'] == child['id']]) + '\n'
            return text
        text += area['definition'] + '\n\n'
        if area['parent_id']:
            text += '상위 분야: ' + area_link(area['parent_id']) + '\n\n'
        else:
            text += '[전체 분야 목록](#categories) / [전체 지도](../README.md#fields)'
            if area['kind'] in {'foundation', 'track'}:
                text += f' / [이 분야의 학습 흐름]({curriculum_link(aid)})'
            text += '\n\n'
        if children[aid]:
            text += '**세부 영역**\n\n'
            text += table(['세부 영역', '다루는 범위'], [
                [area_link(child['id']), child['definition']]
                for child in children[aid]]) + '\n'
        if direct_techs[aid]:
            text += '**기술 목록**\n\n'
            text += table(['기술', '다루는 내용'], [
                [tech_link(t['id']), t['definition']] for t in direct_techs[aid]]) + '\n'
        for tech in direct_techs[aid]:
            text += technology_card(tech, level + 1)
        for child in children[aid]:
            text += render_area(child, level + 1)
        if area['kind'] in {'foundation', 'track'}:
            cross = [t for t in data['technology'] if not belongs_to(t['area_id'], aid) and any(belongs_to(a, aid) for a in t['related_area_ids'])]
            if cross:
                text += '**다른 분야에서 함께 쓰는 기술**\n\n'
                text += table(['기술', '소속 분야'], [
                    [tech_link(t['id']), area_link(t['area_id'])] for t in cross]) + '\n'
        return text

    for area in roots:
        catalog += render_area(area)
    catalog += '<a id="facets"></a>\n\n## 모달리티와 도메인으로 찾기\n\n'
    catalog += ('아래 목록은 등록된 태그만 사용한 별도 탐색 경로다. 주 소유 분야를 바꾸거나 기술을 복제하지 않는다. '
                '태그 매핑이 일부 기술에만 있으므로 실제 적용 가능 범위 전체를 나타내지 않는다.\n\n')
    catalog += '[도메인별 기술과 추가 선수지식](domains/README.md) / [모달리티별 기술과 자료](modalities/README.md)\n\n'
    catalog += '## 도메인별 추가 준비\n\n'
    for area in data['area']:
        if area['kind'] == 'domain_preparation':
            catalog += render_area(area, 3)
    catalog += '[학습 로드맵으로 돌아가기](../README.md)\n'
    return {'README.md': readme, 'docs/TECHNOLOGY_CATALOG.md': catalog,
            **track_curricula(data, table),
            'docs/assets/track-connections.svg': track_connections_svg(data, TRACK_DOCUMENTS),
            **{f'docs/assets/technology-map-{aid.lower()}.svg': track_technology_svg(data, aid)
               for aid in TRACK_DOCUMENTS},
            'docs/learning/CONTENTS.md': content_library(data, table),
            overview_asset_path(data): learning_roadmap_svg(data)}


def learner_outputs(data, table):
    areas = indexed(data, 'area')
    techs = indexed(data, 'technology')
    competencies = indexed(data, 'competency')
    modules = indexed(data, 'module')
    pathway = next((p for p in data['pathway'] if p['id'] == 'pathway.agent-engineer'), None)
    if not pathway or not pathway.get('learner_guidance') or any(
            not modules.get(mid, {}).get('learner_guidance') for mid in pathway['module_ids']):
        return {}
    courses = indexed(data, 'course')
    offerings = indexed(data, 'offering')
    evidence = indexed(data, 'evidence')
    sources = indexed(data, 'source')
    requirements = indexed(data, 'requirement')
    quarters = {'autumn': '가을', 'winter': '겨울', 'spring': '봄', 'summer': '여름'}
    participation = {'required': '필수', 'optional': '선택', 'conditional': '조건부 또는 면제 가능'}
    header = (f'> JSON에서 생성. 데이터 {data["metadata"]["dataset_version"]}; '
              f'기준일 {data["metadata"]["as_of"]} (Asia/Seoul). 직접 편집하지 않는다.\n\n')

    def competency_name(cid):
        return techs[competencies[cid]['technology_id']]['name']

    def module_anchor(mid):
        return mid.replace('.', '-')

    def offering_name(oid):
        o = offerings[oid]
        return f'{courses[o["course_id"]]["canonical_code"]}, {o["year"]} {quarters[o["quarter"]]} ({o["academic_year"]})'

    guide = '# Agent Engineer 학습자 안내\n\n'
    guide += '[역할별 과정](../pathways/README.md) / [T4의 기술 지도](../tracks/applications-agents.md) / [주제별 학습](CONTENTS.md)\n\n'
    g = pathway['learner_guidance']
    guide += f'{pathway["expected_outcome"]}\n\n'
    guide += f'**대상**: {pathway["audience"]}. **통합 과제**: {g["project_title"]}.\n\n{g["project_brief"]}\n\n'
    guide += '[첫 파일럿 실습과 시작 코드](../pathways/f2-t4-pilot.md) / [P4 필수 실습과 수료 기준](#finish-p4)\n\n'
    guide += '## 이 안내를 사용하는 방법\n\n'
    guide += '\n'.join('- ' + rule for rule in g['study_rules']) + '\n\n'
    guide += '모듈의 필수 실습은 이 과정에서 제출할 과제다. 각 과제에 참고 강의를 각색했는지, 이 과정을 위해 설계했는지 표시했다. 시작 코드와 모의 API는 첫 파일럿 실습에 제공한다. 이후 모듈은 실행 환경을 직접 준비한다.\n\n'
    guide += '## 여섯 단계의 흐름\n\n```mermaid\nflowchart LR\n'
    for i, mid in enumerate(pathway['module_ids'], 1):
        guide += f'  M{i}["{i}단계: {modules[mid]["name"]}"]\n'
    guide += '  M1 --> M2 --> M3 --> M4 --> M5 --> M6\n```\n\n'
    guide += table(['모듈', '목표'], [
        [f'[{i}. {modules[mid]["name"]}](#{module_anchor(mid)})',
         modules[mid]['learner_guidance']['summary']]
        for i, mid in enumerate(pathway['module_ids'], 1)])
    for i, mid in enumerate(pathway['module_ids'], 1):
        module = modules[mid]
        mg = module['learner_guidance']
        guide += f'\n<a id="{module_anchor(mid)}"></a>\n\n## {i}. {module["name"]}\n\n{mg["summary"]}\n\n'
        guide += '**목표 깊이**: ' + '; '.join(
            f'{competency_name(t["competency_id"])} L{t["depth"]}' for t in module['targets']) + '.\n\n'
        guide += '### 선수역량과 준비\n\n'
        if mg['prerequisite_module_ids']:
            guide += '앞선 단계: ' + ', '.join(
                f'[{modules[p]["name"]}](#{module_anchor(p)})' for p in mg['prerequisite_module_ids']) + '.\n\n'
        guide += table(['선수역량과 진입 깊이', '확인 방법', '부족하면 먼저 할 일'], [
            [f'{competency_name(e["competency_id"])} L{e["depth"]}', e['check'], e['preparation']]
            for e in mg['entry_requirements']])
        units = [u for u in data.get('content_unit', []) if any(
            mid in placement['module_ids'] for placement in u['placements'])]
        if units:
            guide += '\n### 개념과 예제\n\n' + ', '.join(content_link(u, 'CONTENTS.md') for u in units) + '\n\n'
        guide += '\n### 참고 자료와 읽을 부분\n\n'
        if not mg['materials']:
            guide += ('모듈 1~5에서 만든 결과물을 하나의 에이전트로 통합한다. '
                      '이 통합 과제는 우리 과정의 실습이며 Stanford의 공식 과제는 아니다.\n\n')
        for material in mg['materials']:
            evs = [evidence[eid] for eid in material['evidence_ids']]
            source = sources[evs[0]['source_id']]
            guide += f'**[{material["label"]}]({readable_source_url(source["url"])})**: {offering_name(material["offering_id"])}\n\n'
            guide += f'{material["focus"]}\n\n'
            if material['coverage_ids']:
                covs = [c for c in data['coverage'] if c['id'] in material['coverage_ids']]
                guide += '원 강의에서 다루는 수준: ' + '; '.join(
                    f'{techs[c["technology_id"]]["name"]} L{c["depth"]}, {participation[c["participation"]]}'
                    for c in covs) + '.\n\n'
            guide += f'**읽을 때 참고할 점**: {material["limitation"]}\n\n'
            locators = []
            for e in evs:
                s = sources[e['source_id']]
                loc = e['locator']['section']
                if e['locator']['pages']:
                    loc += ', PDF ' + ', '.join(map(str, e['locator']['pages'])) + '쪽'
                locators.append(f'[{loc}]({readable_source_url(s["url"])})')
            guide += '자료 위치: ' + '; '.join(locators) + '.\n\n'
        guide += '### 실습\n\n'
        for practice in mg['practices']:
            label = {'required': '필수 실습', 'optional': '선택 실습'}[practice['participation']]
            basis = '참고 강의 과제 각색' if practice['basis'] == 'evidence_adaptation' else '이 과정의 자체 실습'
            guide += f'**{label} | {practice["title"]}** ({basis})\n\n'
            guide += '\n'.join(f'{j}. {step}' for j, step in enumerate(practice['steps'], 1)) + '\n\n'
        guide += '### 제출물과 완료 기준\n\n'
        guide += table(['실습', '제출할 산출물', '확인할 기준'], [
            [p['title'], p['artifact'], '<br>'.join(p['acceptance_criteria'])] for p in mg['practices']])
        guide += '\n### 구현할 때 함께 확인할 것\n\n'
        guide += table(['확인할 항목', '학습자가 할 일'], [
            [ASSESSMENT_LABELS[a['requirement_id']], a['action']]
            for a in mg['q_applications']])
        guide += f'\n**다음 단계로 넘어가기 전에**: {mg["readiness_check"]}\n'
    electives = [(unit, placement) for unit in data.get('content_unit', [])
                 for placement in unit['placements']
                 if placement['pathway_id'] == pathway['id'] and placement['use'] == 'elective']
    if electives:
        guide += '\n## 선택 심화\n\n'
        guide += '기본 Agent 구현 이후 비교하거나 확장할 주제다. 여섯 모듈의 공통 필수 구현과는 구분한다.\n\n'
        guide += table(['주제', '공부할 범위'], [
            [content_link(unit, 'CONTENTS.md'), placement['selection']]
            for unit, placement in electives]) + '\n'
    guide += '\n' + pathway_assessments(pathway)
    guide += '[전체 지도](../../README.md) / [역할별 과정](../pathways/README.md) / [주제별 학습](CONTENTS.md)\n'
    return {'docs/learning/AGENT_ENGINEER.md': guide}


def content_library(data, table):
    """Reusable lesson drafts with source scope kept separate from our teaching design."""
    units = data.get('content_unit', [])
    areas = indexed(data, 'area')
    techs = indexed(data, 'technology')
    courses = indexed(data, 'course')
    offerings = indexed(data, 'offering')
    coverage = indexed(data, 'coverage')
    evidence = indexed(data, 'evidence')
    sources = indexed(data, 'source')
    pathways = indexed(data, 'pathway')
    modules = indexed(data, 'module')
    quarters = {'autumn': '가을', 'winter': '겨울', 'spring': '봄', 'summer': '여름'}
    depth = {1: '소개', 2: '원리 설명', 3: '구현 요구', 4: '독립 연구'}
    participation = {'required': '필수', 'optional': '선택', 'conditional': '조건부 또는 면제 가능'}
    use_names = {'core': '핵심 학습', 'preparation': '기초 보충', 'supplement': '함께 살펴보기', 'elective': '선택 심화'}
    roots = ['F1', 'F2'] + [f'T{i}' for i in range(1, 7)]

    def tech_link(tid):
        return f'[{techs[tid]["name"]}](../TECHNOLOGY_CATALOG.md#{tech_anchor(tid)})'

    def source_label(oid):
        offering = offerings[oid]
        return f'{courses[offering["course_id"]]["canonical_code"]} {offering["year"]} {quarters[offering["quarter"]]}'

    def course_link(oid):
        if courses[offerings[oid]['course_id']]['latest_reviewed_offering_id'] == oid:
            return f'[{source_label(oid)}](../courses/README.md#{offering_anchor(oid)})'
        url = course_material_url(offerings[oid], sources, evidence)
        return f'[{source_label(oid)}]({url})' if url else source_label(oid)

    def material_table(ids):
        rows = []
        for cid in ids:
            item = coverage[cid]
            first = (course_link(item['offering_id']) + '<br>' + tech_link(item['technology_id']) +
                     f'<br>원 강의: L{item["depth"]} {depth[item["depth"]]}, {participation[item["participation"]]}' +
                     {'planned': ' (공개 예정)', 'provisional': ' (내용 확인 필요)'}.get(item['verification_status'], ''))
            links = []
            for eid in item['evidence_ids']:
                ev = evidence[eid]
                link = material_link(ev, sources[ev['source_id']], item['depth'])
                if link not in links:
                    links.append(link)
            rows.append([first, '<br>'.join(links)])
        return table(['참고 강의와 수준', '읽을 부분'], rows)

    text = '# 주제별 학습\n\n'
    text += ('각 주제의 원리와 예제를 읽고, 실습과 확인 질문으로 이해한 내용을 점검한다. '
             '기술의 분류와 선수관계는 [분야별 상세](../TECHNOLOGY_CATALOG.md), '
             '과정별 학습 흐름은 [학습 과정](../CURRICULUM.md#roles)에서 볼 수 있다.\n\n')
    text += ('실습은 참고 자료를 바탕으로 만든 연습문제다. 원 강의의 공식 과제와는 구분하며 '
             '각 주제의 예제에는 직접 확인할 기준을 적었다. 코드로 연습할 때는 [문서 도우미 파일럿](../pathways/f2-t4-pilot.md)의 합성 문서와 모의 API를 사용할 수 있다.\n\n')
    text += '<a id="contents"></a>\n\n## 분야별 주제\n\n'
    text += table(['분야', '학습 주제'], [
        [f'[{root} {areas[root]["name"]}](#content-area-{root.lower()})',
         ', '.join(content_link(unit, '') for unit in units if unit['primary_area_id'].split('.')[0] == root)]
        for root in roots]) + '\n'
    text += ('[강의별 참고 자료](#stanford-placement)에서도 주제를 찾을 수 있다. '
             '참고 자료의 L1~L4는 원 강의가 다루는 수준이며 필수와 선택도 그 강의를 기준으로 표시했다. '
             '우리 과정의 준비 사항과 실습 범위는 각 모듈에서 확인한다.\n\n')

    for root in roots:
        selected = [u for u in units if u['primary_area_id'].split('.')[0] == root]
        text += f'<a id="content-area-{root.lower()}"></a>\n\n## {root} {areas[root]["name"]}\n\n'
        for unit in selected:
            text += f'<a id="{unit["id"].replace(".", "-")}"></a>\n\n### {unit["name"]}\n\n'
            text += unit['summary'] + '\n\n'
            if unit['development_level'] == 'source_outline':
                text += '현재는 주제 개요와 참고 자료를 제공한다. 아래 연습에서는 구현에 앞서 비교할 조건을 정리한다.\n\n'
            text += '**학습 목표**\n\n' + '\n'.join('- ' + goal for goal in unit['goals']) + '\n\n'
            course_rows = []
            for placement in unit['placements']:
                path = pathways[placement['pathway_id']]
                target = '../CURRICULUM.md#role-content-' + path['id'].split('.', 1)[1]
                label = use_names[placement['use']]
                stage_label = placement['stage'] if placement['stage'] == label else placement['stage'] + ' / ' + label
                first = f'[{path["name"]}]({target})<br>{stage_label}'
                if placement['module_ids']:
                    first += '<br>' + ', '.join(
                        f'[{modules[mid]["name"]}](AGENT_ENGINEER.md#{mid.replace(".", "-")})'
                        for mid in placement['module_ids'])
                course_rows.append([first, placement['selection']])
            text += '**다루는 기술**: ' + ', '.join(tech_link(tid) for tid in unit['technology_ids']) + '\n\n'
            if unit['prerequisite_technology_ids']:
                text += '**직접 구현에 필요한 선수지식**\n\n'
                rows = []
                for tid in unit['technology_ids']:
                    needs = [d for d in data['dependency'] if d['relation'] == 'requires'
                             and d['source_id'] == tid and d['target_id'] in unit['prerequisite_technology_ids']]
                    if needs:
                        rows.append([tech_link(tid), ', '.join(
                            tech_link(d['target_id']) + f' (L{d["minimum_depth"]} {depth[d["minimum_depth"]]})'
                            for d in needs)])
                text += table(['직접 구현할 기술', '해당 구현의 선수지식'], rows) + '\n'
            text += '#### 핵심 설명\n\n'
            for section in unit['explanations']:
                text += '**' + section['title'] + '**\n\n' + section['text'] + '\n\n'
            if unit['worked_example']:
                example = unit['worked_example']
                text += '#### 사례로 확인하기\n\n'
                text += '**' + example['scenario'] + '**\n\n'
                text += '연습용으로 만든 사례다. 아래 기준과 자신의 결과를 비교한다.\n\n'
                text += '**입력**: ' + example['input'] + '\n\n'
                text += '\n'.join(f'{i}. {step}' for i, step in enumerate(example['walkthrough'], 1)) + '\n\n'
                text += '**확인할 결과**\n\n' + '\n'.join('- ' + item for item in example['expected_observations']) + '\n\n'
            examples = course_fact_examples(data, unit)
            if examples:
                text += '#### Stanford 강의에서 배우는 내용\n\n'
                text += '이 주제와 연결된 공개 자료에서 먼저 읽을 부분입니다. 원 강의에서 확인한 내용이며, 아래의 자체 실습과 구분합니다. 전체 자료는 참고 목록에서 볼 수 있습니다.\n\n'
                kinds = {'assignment': '공식 과제', 'lecture': '강의자료', 'reading': '지정 읽기', 'project': '프로젝트 요구', 'syllabus': '강의계획'}
                for example in examples:
                    text += '**' + course_link(example['offering_id']) + '**\n\n'
                    for fact in example['facts']:
                        ev = evidence[fact['evidence_id']]
                        row = coverage[fact['coverage_id']]
                        source = sources[ev['source_id']]
                        text += '- **' + kinds[ev['kind']] + '**: ' + study_evidence_summary(ev) + '\n\n'
                        level = material_depth(ev, row['depth'])
                        text += f'  자료 수준 L{level} {depth[level]} / 원 강의 주제 ' + tech_link(row['technology_id'])
                        if level < row['depth']:
                            text += f' (종합 L{row["depth"]} {depth[row["depth"]]})'
                        text += f' / 원 강의 참여 조건: {participation[row["participation"]]} / '
                        text += '[원문 자료](' + readable_source_url(source['url']) + ')'
                        if ev['locator']['pages']:
                            text += ' / PDF ' + ', '.join(map(str, ev['locator']['pages'])) + '쪽'
                        text += '\n\n'
            practice = unit['practice']
            text += '#### 실습과 확인 기준\n\n' + practice['task'] + '\n\n'
            text += '**제출물**: ' + practice['assessment_artifact'] + '\n\n'
            text += '**확인 기준**\n\n' + '\n'.join('- ' + item for item in practice['acceptance_criteria']) + '\n\n'
            text += '**이해 확인**\n\n' + '\n'.join('- ' + item for item in unit['review_questions']) + '\n\n'
            text += '#### 관련 학습 과정\n\n' + table(['과정과 모듈', '이 과정에서 공부할 범위'], course_rows) + '\n'
            text += '<details>\n<summary>참고 자료와 읽을 부분</summary>\n\n'
            text += material_table(unit['coverage_ids']) + '\n</details>\n\n'
            if unit['pending_coverage_ids']:
                text += '**공개 예정 자료**: 아직 학습 자료로 사용할 수 없다.\n\n'
                text += material_table(unit['pending_coverage_ids']) + '\n'
            text += (f'[소속 세부 영역](../TECHNOLOGY_CATALOG.md#{area_anchor(unit["primary_area_id"])}) / '
                     f'[이 분야의 학습 흐름]({curriculum_link(root, "../")}) / '
                     '[학습 과정](../CURRICULUM.md#roles) / [주제 목록](#contents)\n\n')

    text += '<a id="stanford-placement"></a>\n\n## 강의별 참고 자료\n\n'
    text += ('강의와 함께 읽을 수 있는 주제다. 자료의 학기를 함께 표시했으며 '
             '같은 강의라도 다른 학기에는 내용과 과제가 달라질 수 있다.\n\n')
    rows = []
    for course in data['course']:
        oid = course['latest_reviewed_offering_id']
        selected = [u for u in units if any(coverage[cid]['offering_id'] == oid for cid in u['coverage_ids'])]
        if not selected:
            continue
        first = f'[{source_label(oid)}](../courses/README.md#{offering_anchor(oid)})' + '<br>' + course['catalog_title']
        second = ', '.join(content_link(u, '') for u in selected)
        rows.append([first, second])
    text += table(['참고 강의와 자료 학기', '함께 공부할 주제'], rows) + '\n'
    text += '[전체 지도](../../README.md) / [분야별 상세](../TECHNOLOGY_CATALOG.md) / [역할별 과정](../pathways/README.md)\n'
    return text
