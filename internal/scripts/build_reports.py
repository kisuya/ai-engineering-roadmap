#!/usr/bin/env python3
"""Deterministically derive inspectable Markdown, CSV and Mermaid from JSON."""
from __future__ import annotations

import argparse
import csv
import io
import json
from collections import Counter, defaultdict

from model import ROOT, indexed, load_dataset, required_closure, supported_required_coverage, validate
from learner_reports import learner_outputs, navigation_outputs, curriculum_link
from education_reports import education_outputs
from part_views import part_outputs, relocate_outputs


def csv_text(rows):
    output = io.StringIO(newline='')
    writer = csv.writer(output, lineterminator='\n')
    writer.writerows(rows)
    return output.getvalue()


def table(headers, rows):
    clean = lambda v: str(v).replace('|', '\\|').replace('\n', ' ')
    return '\n'.join(['| ' + ' | '.join(map(clean, headers)) + ' |',
                      '| ' + ' | '.join(['---'] * len(headers)) + ' |'] +
                     ['| ' + ' | '.join(map(clean, row)) + ' |' for row in rows]) + '\n'


def outputs(data):
    result = {}
    courses = indexed(data, 'course')
    offerings = indexed(data, 'offering')
    techs = indexed(data, 'technology')
    areas = indexed(data, 'area')
    sources = indexed(data, 'source')
    evidence = indexed(data, 'evidence')
    date = data['metadata']['as_of']
    generated = f'> JSON에서 생성. 데이터 {data["metadata"]["dataset_version"]}; 기준일 {date} (Asia/Seoul). 직접 편집하지 않는다.\n\n'

    def offering_label(oid):
        o = offerings[oid]
        return f"{courses[o['course_id']]['canonical_code']} {o['year']} {o['quarter']}"

    def evidence_link(eid):
        e = evidence[eid]
        s = sources[e['source_id']]
        pages = '; PDF p.' + ','.join(map(str, e['locator']['pages'])) if e['locator']['pages'] else ''
        return f"[{eid}]({s['url']}) ({e['locator']['section']}{pages})"

    reviews = data.get('research_review', [])
    course_reviews = defaultdict(list)
    for review in reviews:
        if review['review_type'] == 'course':
            course_reviews[review['subject_id']].append(review)
    baseline = json.loads((ROOT / 'internal/history/0.1.0/snapshot.json').read_text())
    old_coverage = indexed(baseline, 'coverage')
    added = [c for c in data['coverage'] if c['id'] not in old_coverage]
    reviewed_coverage_ids = {cid for review in reviews for cid in review['related_coverage_ids']}
    changed = [c for c in data['coverage'] if c['id'] in old_coverage
               and c['id'] in reviewed_coverage_ids and c != old_coverage[c['id']]]
    raised = [c for c in changed if c['depth'] > old_coverage[c['id']]['depth']]

    reviewed = [c['latest_reviewed_offering_id'] for c in data['course'] if c['latest_reviewed_offering_id']]
    counts = Counter(o['offering_status'] for o in data['offering'])
    rows = []
    for c in data['course']:
        o = offerings.get(c['latest_reviewed_offering_id'])
        future = [f"{x['year']} {x['quarter']}" for x in data['offering'] if x['course_id'] == c['id'] and x['offering_status'] == 'scheduled']
        src = sources[evidence[c['evidence_ids'][0]]['source_id']]
        rows.append([f'[{c["canonical_code"]}](#{c["id"].replace(".", "-")})', c['catalog_title'], ', '.join(c['all_codes'][1:]) or '없음 확인', offering_label(o['id']) if o else '미검토', ', '.join(future) or '미확인', f"[공식 카탈로그]({src['url']})"])
    inventory = '# Stanford 앵커 강의와 검토 결과\n\n' + generated
    inventory += f"{len(data['course'])}개 앵커의 식별을 확인했다. {len(data['offering'])}개 offering 중 현재 {counts['current']}, 예정 {counts['scheduled']}, 과거 자료 {counts['past']}개다. 전수조사, 전체 이력 완료를 뜻하지 않는다.\n\n"
    inventory += '현재/예정은 카탈로그 학기와 공식 학사일정을 비교한 분류다. 실시간 등록 가능 여부나 수업 이행의 관측은 아니다. 과거 자료와 미래 운영은 독립적으로 보존한다.\n\n'
    inventory += table(['코드', '공식 카탈로그 명칭', '교차개설 별칭', '검토한 자료 학기', '확인된 향후 offering', '식별 근거'], rows)
    inventory += '\n## 학기별 운영\n\n'
    inventory += table(['offering ID', '학기', '상태', '학점', '교수자 (출처 표기)', '자료', '선수조건 확인'], [
        [o['id'], offering_label(o['id']), o['offering_status'], f"{o['units']['min']}–{o['units']['max']}" if o['units'] else '미확인', ', '.join(o['instructors']) or '미확인', o['materials_status'], o['prerequisites']['status']]
        for o in data['offering']])
    inventory += '\n## 검토 범위와 다음 확인\n\n'
    for c in data['course']:
        o = offerings.get(c['latest_reviewed_offering_id'])
        if not o:
            continue
        inventory += f'<a id="{c["id"].replace(".", "-")}"></a>\n\n'
        inventory += f"### {c['canonical_code']}: {o['year']} {o['quarter']}\n\n{o['assessment_summary'] or '평가 방식 미확인'}\n\n"
        if o['prerequisites']['expression']:
            expr = o['prerequisites']['expression']
            inventory += f"선수조건 논리: `{expr['operator']}`. " + '; '.join(f"{x['type']}: {x['value']}" for x in expr['clauses']) + '.\n\n'
        else:
            inventory += '공식 선수조건은 이 offering에서 미확인이다.\n\n'
        details = '자료: ' + ', '.join(f"[{sources[s]['title']}]({sources[s]['url']})" for s in o['material_source_ids']) + '\n\n'
        for review in course_reviews[c['id']]:
            owned = [row for row in added if row['offering_id'] in review['offering_ids']]
            revised = [row for row in changed if row['offering_id'] in review['offering_ids']]
            inventory += '**자료 검토 결과** (' + ', '.join(offering_label(oid) for oid in review['offering_ids']) + ')\n\n'
            inventory += f"새 판정 {len(owned)}개, 기존 판정 갱신 {len(revised)}개.\n\n"
            inventory += '\n'.join('- ' + finding for finding in review['findings']) + '\n\n'
            details += '직접 근거 (' + ', '.join(offering_label(oid) for oid in review['offering_ids']) + '): ' + '; '.join(evidence_link(eid) for eid in review['evidence_ids']) + '\n\n'
            if review['attempts']:
                details += table(['확인한 URL', '접근 결과', '확인 범위'], [
                    [f"[원문]({a['url']})", a['outcome'], a['notes']] for a in review['attempts']]) + '\n'
            inventory += '남은 확인: ' + '; '.join(review['remaining_questions']) + '\n\n'
        inventory += '<details>\n<summary>원문 자료와 검토 근거</summary>\n\n' + details + '</details>\n\n'
    result['internal/reports/course-inventory/ANCHOR_INVENTORY.md'] = inventory.rstrip() + '\n'

    # The full CSV includes unreviewed future offerings as empty columns.
    cells = defaultdict(list)
    for row in data['coverage']:
        cells[(row['technology_id'], row['offering_id'])].append(row)

    def cell(tid, oid, markdown=False):
        candidates = cells[(tid, oid)]
        if not candidates:
            return ''
        row = max(candidates, key=lambda r: (supported_required_coverage(r), r['depth']))
        prefix = '?' if row['verification_status'] == 'provisional' else 'P' if row['verification_status'] == 'planned' else 'C' if row['participation'] == 'conditional' else 'O' if row['participation'] == 'optional' else 'L'
        value = prefix + str(row['depth'])
        return f"[{value}](EVIDENCE_LEDGER.md#{row['id'].replace('.', '-')})" if markdown else value

    result['internal/reports/coverage-analysis/coverage-matrix.csv'] = csv_text(
        [['technology_id', 'technology', 'area'] + [offering_label(o['id']) for o in data['offering']]] +
        [[t['id'], t['name'], t['area_id']] + [cell(t['id'], o['id']) for o in data['offering']] for t in data['technology']])
    matrix = '# 앵커 강의 초기 커버리지 매트릭스\n\n' + generated
    status_counts = Counter(r['verification_status'] for r in data['coverage'])
    matrix += f"{len(data['technology'])}개 기술 × {len(reviewed)}개 검토 offering의 초기 표본이다. {len(data['coverage'])}개 판정 중 근거 연결 {status_counts['evidence_supported']}, 잠정 {status_counts['provisional']}, 예정 {status_counts['planned']}개다.\n\n"
    matrix += ('`L1~L4`는 확인한 교육 요구의 깊이다. `?`는 근거 충돌로 인한 잠정 판정, `P`는 예정 주제, '
               '`C`는 조건부 활동, `O`는 선택 과제다. 공란은 미조사 또는 미매핑이다. '
               '각 셀의 링크에서 확인 범위를 읽는다. L3 판정도 기술 전체의 숙련이나 기업 운영 역량을 보장하지 않는다.\n\n')
    matrix += '숫자는 서열 척도이므로 평균, 백분율로 대학의 전체 교육 품질을 계산하지 않는다. CSV에는 미검토 2027 offering도 별도 공란 열로 포함한다.\n\n'
    for root in ['F1', 'F2'] + [f'T{i}' for i in range(1, 7)] + ['D.robotics', 'D.healthcare']:
        subset = [t for t in data['technology'] if t['area_id'] == root or t['area_id'].startswith(root + '.')]
        if not subset:
            continue
        matrix += f"## {root} {areas[root]['name']}\n\n"
        matrix += table(['기술'] + [courses[offerings[o]['course_id']]['canonical_code'] for o in reviewed],
                        [[t['name']] + [cell(t['id'], o, True) for o in reviewed] for t in subset]) + '\n'
    matrix += '열별 학기는 [인벤토리](../course-inventory/ANCHOR_INVENTORY.md)를 참조한다. 강의마다 검토 학기가 다르며 CS224N의 주 구현 근거는 2026 winter, CS329A는 2025 autumn이다.\n'
    result['internal/reports/coverage-analysis/MATRIX.md'] = matrix
    ledger = '# 커버리지 판정과 직접 근거\n\n' + generated
    for c in data['coverage']:
        ledger += f'<a id="{c["id"].replace(".", "-")}"></a>\n\n'
        ledger += f"### {c['id'].replace('.', '-')}\n\n"
        ledger += f"**{offering_label(c['offering_id'])} → {techs[c['technology_id']]['name']}, L{c['depth']}**\n\n"
        ledger += f"상태: {c['verification_status']}; 참여: {c['participation']}; 신뢰도: {c['confidence']}; 시점: {c['temporal_status']}; 역할: {c['role']}.\n\n{c['rationale']}\n\n"
        ledger += f"판정 범위: {c['outcome_scope']}.\n\n"
        ledger += '근거: ' + '; '.join(evidence_link(e) for e in c['evidence_ids']) + '\n\n'
    result['internal/reports/coverage-analysis/EVIDENCE_LEDGER.md'] = ledger.rstrip() + '\n'

    profiles = '# 분야별로 확인할 품질 요건\n\n'
    profiles += '[Q 공통 품질 요건](quality/README.md) / [전체 학습 과정](CURRICULUM.md)\n\n'
    profiles += ('각 분야의 실습에서 확인할 품질과 보안, 운영 조건이다. 아래 수준과 결과물은 학습 목표이며 '
                 '실제 서비스의 운영 기준은 환경과 책임 범위에 맞게 별도로 확인한다.\n\n')
    for q in data['requirement']:
        profiles += f'<a id="requirement-{q["id"].lower()}"></a>\n\n'
        profiles += f"## {q['id']} {q['name']}\n\n{q['definition']}\n\n" + table(['분야', '학습 수준', '확인할 결과물'], [[f'[{p["area_id"]} {areas[p["area_id"]]["name"]}]({curriculum_link(p["area_id"])})', f"L{p['target_depth']}", p['expected_artifact']] for p in data['requirement_profile'] if p['requirement_id'] == q['id']]) + '\n'
    result['docs/REQUIREMENT_PROFILES.md'] = profiles.rstrip() + '\n'

    dependencies = data['dependency']
    result['internal/reports/dependency-map/dependencies.csv'] = csv_text([['id', 'source_id', 'relation', 'target_id', 'scope', 'minimum_depth', 'status', 'rationale']] + [[r[k] for k in ['id', 'source_id', 'relation', 'target_id', 'scope', 'minimum_depth', 'status', 'rationale']] for r in dependencies])
    graph = '# 기술 의존관계 지도 초안\n\n' + generated
    graph += f"총 {len(dependencies)}개 관계를 JSON/CSV에 보존한다. 아래는 읽기 쉬운 부분 그래프다. 모두 설계 제안이며 Stanford 공식 선수과목 관계가 아니다.\n\n"
    graph += 'JSON의 `requires`는 의존 기술 → 필요한 기술이다. 그림은 학습 흐름을 위해 **필요한 기술 → 의존 기술**로 뒤집고 `required knowledge`로 표기한다. 동일한 relation 이름을 반대 방향으로 사용하지 않는다.\n\n'

    def mermaid(targets):
        closure = required_closure(data, {'tech.' + t for t in targets})
        rows = ['```mermaid', 'flowchart LR']
        safe = lambda x: x.replace('.', '_').replace('-', '_')
        for tid in sorted(closure):
            rows.append(f'  {safe(tid)}["{techs[tid]["name"]}"]')
        for d in dependencies:
            if d['relation'] == 'requires' and d['source_id'] in closure and d['target_id'] in closure:
                rows.append(f'  {safe(d["target_id"])} -->|required knowledge| {safe(d["source_id"])}')
        return '\n'.join(rows + ['```', ''])

    graph += '## API 기반 agent 구현 경로\n\n' + mermaid(['rag', 'agent-harness', 'agent-memory', 'agent-evaluation'])
    graph += '\n이 부분 그래프에 모델 사전훈련 구현은 필수로 포함되지 않는다. F2와 평가를 작업 초기부터 함께 적용한다.\n\n'
    graph += '## 모델 개발과 시스템 최적화 경로\n\n' + mermaid(['pretraining', 'distributed-training', 'triton'])
    graph += '\n## 학습 권장과 피드백은 별도 관계\n\n' + table(['관계', '출발', '도착', '의미'], [[d['relation'], techs[d['source_id']]['name'], techs[d['target_id']]['name'], d['rationale']] for d in dependencies if d['relation'] in ['recommended_before', 'improves']])
    result['internal/reports/dependency-map/DEPENDENCIES.md'] = graph

    source_report = '# Stanford 출처 등록부\n\n' + generated
    source_report += '원문 전체는 배포하지 않는다. 검토한 내용의 locator, 판정과 조회 응답의 SHA256을 보존한다. 원문이 바뀌면 해시가 달라질 수 있다. 외부 도메인은 담당자 자료로 분류하고 기관 카탈로그와 구분한다.\n\n'
    source_report += table(['ID', '유형', '직접 자료', '권위, 학기 확인 근거', 'SHA256'], [[s['id'], s['kind'], f"[{s['title']}]({s['url']})", s['authority_basis'], s['content_sha256']] for s in data['source']])
    result['internal/reports/SOURCES.md'] = source_report

    covered = {r['technology_id'] for r in data['coverage'] if supported_required_coverage(r)}
    unassessed = [t for t in data['technology'] if t['id'] not in covered]
    issue_reviews = {r['subject_id']: r for r in reviews if r['review_type'] == 'issue'}
    result_names = {'unchanged': '쟁점 유지', 'partially_resolved': '일부 확인, 나머지 유지',
                    'resolved': '해결', 'expanded': '추가 검토', 'restricted': '접근 제한'}
    research = '# 참고 강의 조사 결과와 검증 대기\n\n' + generated
    research += ('Stanford 앵커 13개의 공식 식별과 Phase 2 자료 검토 결과를 정리했다. '
                 '이 자료는 학습 내용을 보강하는 참고 사례이며 전체 교육 지도와 커리큘럼의 범위를 정하지 않는다. '
                 '해당 대학의 모든 강의나 과제를 검토한 결과도 아니다. '
                 '[강의별 자료와 검토 결과](course-inventory/ANCHOR_INVENTORY.md), '
                 '[판정별 직접 근거](coverage-analysis/EVIDENCE_LEDGER.md)를 함께 확인한다.\n\n')
    research += table(['항목', '현재 범위'], [
        ['기술과 역량', f"{len(data['technology'])}쌍"],
        ['관계와 공통 요구', f"관계 {len(data['dependency'])}개, Q 적용 프로필 {len(data['requirement_profile'])}개"],
        ['강의와 학기', f"앵커 {len(data['course'])}개, offering {len(data['offering'])}개: 현재 {counts['current']}, 예정 {counts['scheduled']}, 과거 {counts['past']}"],
        ['출처와 근거', f"출처 {len(data['source'])}개, 근거 {len(data['evidence'])}개"],
        ['커버리지', f"판정 {len(data['coverage'])}개: 근거 연결 {status_counts['evidence_supported']}, 잠정 {status_counts['provisional']}, 예정 {status_counts['planned']}"],
        ['참여 조건', ', '.join(f"{label} {sum(c['participation'] == key for c in data['coverage'])}" for key, label in [('required', '필수'), ('optional', '선택'), ('conditional', '조건부')])],
        ['검토 기록', f"쟁점별 {len(issue_reviews)}개, 강의별 {sum(r['review_type'] == 'course' for r in reviews)}개"],
        ['열린 쟁점', str(sum(i['status'] == 'open' for i in data['research_issue'])) + '개'],
    ])
    research += '\n<a id="next"></a>\n\n## 자료 검증 대기\n\n'
    research += ('학습 지도와 커리큘럼에서 보강할 내용을 정한 뒤 필요한 자료를 조사한다. 기존 참고 강의의 검증 대기는 다음과 같다.\n\n'
                 '1. 아래 열린 쟁점을 다시 확인할 때 재확인과 원문 정정은 구분한다.\n'
                 '2. CS349E Ed, STATS357 Canvas, CS329A 과제, CS329Z HW2와 CS224V HW의 공개 원문이 확보되면 검토한다. 접근권을 가정하지 않는다.\n'
                 '3. 남은 앵커 lecture, 시험과 project rubric을 확인한다. 2027 자료는 별도 offering으로 판정한다.\n'
                 '4. F1/F2와 T1의 자료가 필요하면 CS106A/B, CS161, CS221, CS229, CS230, CS145, CS246, CS276, CS525를 후보로 검토한다. '
                 '다른 대학과 자료 형식도 같은 학습 목표에 맞춰 고른다. 기존 후보는 [조사 지침](../RESEARCH_GUIDE.md)에 있다.\n'
                 '5. Agent Engineer 안내는 진입 진단, 산출물과 실제 작업량을 관측해 보완한다. 자료의 커버리지와 교육과정의 적정성은 각각 검토한다.\n\n')
    research += '<a id="phase2"></a>\n\n## Phase 2 변경 요약\n\n'
    research += f"0.1.0 대비 새 판정 {len(added)}개, 기존 판정 갱신 {len(changed)}개, 이 중 깊이 상향 {len(raised)}개다. 문체 편집은 조사 갱신에 포함하지 않는다.\n\n"
    research += table(['지표', '0.1.0', data['metadata']['dataset_version']], [
        ['출처', len(baseline['source']), len(data['source'])],
        ['근거', len(baseline['evidence']), len(data['evidence'])],
        ['커버리지', len(baseline['coverage']), len(data['coverage'])],
        ['조사 쟁점', len(baseline['research_issue']), len(data['research_issue'])],
    ])
    research += '\n강의별 추가 검토는 [앵커 인벤토리](course-inventory/ANCHOR_INVENTORY.md)의 각 강의에 모았다. 현재 L4는 부여하지 않았다.\n\n'
    research += '<a id="issues"></a>\n\n## 쟁점과 재확인\n\n'
    research += '기존 8개 쟁점은 모두 재확인했다. 일부 확인은 해당 쟁점 전체의 해결과 다르다. 새 쟁점 2개와 함께 아래에 기록한다.\n\n'
    for issue in data['research_issue']:
        research += f'<a id="{issue["id"].replace(".", "-")}"></a>\n\n### {issue["title"]}\n\n'
        review = issue_reviews.get(issue['id'])
        description = issue['description']
        original, marker, repeated_review = description.partition(' 재확인: ')
        if review and marker and repeated_review and ' '.join(review['findings']).startswith(repeated_review):
            description = original
        research += f"상태: {issue['status']}; 중요도: {issue['severity']}.\n\n"
        research += ('최초 쟁점: ' if review else '') + description + '\n\n'
        eids = list(issue['evidence_ids'])
        if review:
            research += '**재확인 결과: ' + result_names[review['result']] + '**\n\n'
            research += '\n'.join('- ' + finding for finding in review['findings']) + '\n\n'
            remaining = [question for question in review['remaining_questions'] if question != issue['next_action']]
            if remaining:
                research += '남은 질문: ' + '; '.join(remaining) + '\n\n'
            eids.extend(review['evidence_ids'])
            if review['attempts']:
                research += table(['확인한 URL', '접근 결과', '확인 범위'], [
                    [f"[원문]({a['url']})", a['outcome'], a['notes']] for a in review['attempts']]) + '\n'
        research += '**다음 확인**: ' + issue['next_action'] + '\n\n'
        research += '<details>\n<summary>근거와 자료 위치</summary>\n\n'
        research += '; '.join(evidence_link(eid) for eid in dict.fromkeys(eids)) + '\n\n</details>\n\n'
    research += '<a id="gaps"></a>\n\n## 공백과 보강 제안\n\n'
    research += f"필수이며 공개된 요구로 근거가 연결된 판정이 없는 기술은 {len(unassessed)}개다. 이는 현재 조사 표본의 검증 대기이며 Stanford의 미교육 기술 수가 아니다.\n\n"
    research += table(['종류', '검토한 범위', '확인 내용', '보강 제안'], [
        [g['kind'], ', '.join(offering_label(oid) for oid in g['scope_offering_ids']), g['finding'], g['proposed_remedy']] for g in data['gap']])
    research += '\n<details>\n<summary>검증 대기 기술 목록</summary>\n\n'
    research += table(['ID', '영역', '기술'], [[t['id'], t['area_id'], t['name']] for t in unassessed])
    research += '\n</details>\n\n'
    research += '주제가 겹쳐도 대체 가능한 수업으로 단정하지 않는다. 학기와 수행 산출물, 깊이, 필수 여부를 함께 비교한다.\n\n'
    research += '<details>\n<summary>0.1.0 대비 기존 판정 변경</summary>\n\n'
    research += table(['판정', '강의와 학기', '기술', '이전', '현재', '직접 근거'], [
        [c['id'], offering_label(c['offering_id']), techs[c['technology_id']]['name'],
         f"L{old_coverage[c['id']]['depth']} / {old_coverage[c['id']]['verification_status']}",
         f"L{c['depth']} / {c['verification_status']}", '; '.join(evidence_link(eid) for eid in c['evidence_ids'])] for c in changed])
    research += '\n</details>\n\n'
    research += ('원문과 학기별 근거, 이전 데이터는 JSON과 history에 보존한다. '
                 '[조사 및 판정 기준](../RESEARCH_GUIDE.md), [데이터 계약](../DATA_MODEL.md), '
                 '[학습자 안내](../../docs/learning/AGENT_ENGINEER.md)에서 목적에 맞는 상세 자료로 이동한다.\n')
    result['internal/reports/RESEARCH_REPORT.md'] = research
    result.update(navigation_outputs(data, table))
    result.update(learner_outputs(data, table))
    result.update(education_outputs(data, table))
    result.update(part_outputs(data, table))
    return relocate_outputs(result)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true', help='Fail if any generated file is stale')
    args = parser.parse_args()
    data = load_dataset()
    failures = validate(data)
    if failures:
        raise SystemExit('\n'.join(failures))
    stale = []
    rendered = outputs(data)
    for relative, content in rendered.items():
        path = ROOT / relative
        if args.check:
            if not path.exists() or path.read_text() != content:
                stale.append(relative)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)
    if stale:
        raise SystemExit('Stale generated reports:\n' + '\n'.join(stale))
    print('PASS: generated reports match canonical JSON' if args.check else f'Generated {len(rendered)} reports/catalogs from canonical JSON')


if __name__ == '__main__':
    main()
