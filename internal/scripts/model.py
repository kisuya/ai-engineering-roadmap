"""Canonical dataset loading, evidence gates and dependency traversal."""
from __future__ import annotations

import json
import calendar
import re
from datetime import date
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree
from education_model import validate_education

ROOT = Path(__file__).resolve().parents[2]


def load_dataset(root: Path = ROOT) -> dict:
    manifest = json.loads((root / 'internal/schemas/catalog.json').read_text())
    return {kind: json.loads((root / filename).read_text()) for filename, kind in manifest.items()}


def material_depth(evidence: dict, coverage_depth: int) -> int:
    return min(evidence['maximum_supported_depth'], coverage_depth)


def indexed(data: dict, kind: str) -> dict:
    return {row['id']: row for row in data[kind]}


def validate_links(root: Path = ROOT) -> tuple[list[str], int]:
    """Check active documents and SVG links; archived source text stays immutable."""
    root = root.resolve()
    documents = [p for p in [root / 'README.md', root / 'AGENTS.md'] if p.is_file()]
    for folder in [root / 'docs', root / 'internal']:
        for path in folder.rglob('*.md'):
            if path.is_relative_to(root / 'internal/history') and path.name != 'README.md':
                continue
            documents.append(path)
    references, errors, count = [], [], 0
    for path in documents:
        references.extend((path, value) for value in re.findall(r'\]\(([^)\n]+)\)', path.read_text()))
    for path in (root / 'docs').rglob('*.svg'):
        try:
            for element in ElementTree.parse(path).getroot().iter():
                if element.tag.rsplit('}', 1)[-1] == 'a':
                    value = element.get('href') or element.get('{http://www.w3.org/1999/xlink}href')
                    if value:
                        references.append((path, value))
        except ElementTree.ParseError as error:
            errors.append(f'{path.relative_to(root)}: invalid SVG: {error}')
    anchors = {}
    for owner, value in references:
        parsed = urlsplit(value.strip('<>'))
        if parsed.scheme or value.startswith('//'):
            continue
        target = (owner.parent / unquote(parsed.path)).resolve() if parsed.path else owner
        count += 1
        if not target.is_file():
            errors.append(f'{owner.relative_to(root)}: missing link target {value}')
            continue
        if not parsed.fragment or target.suffix not in {'.md', '.svg'}:
            continue
        if target not in anchors:
            content = target.read_text()
            ids = set(re.findall(r'\b(?:id|name)=["\x27]([^"\x27]+)', content))
            headings = defaultdict(int)
            for heading in re.findall(r'^#{1,6}\s+(.+?)\s*$', content, re.M):
                heading = re.sub(r'<[^>]+>', '', heading).lower().strip()
                slug = re.sub(r'\s', '-', re.sub(r'[^\w\-\s]', '', heading))
                occurrence = headings[slug]
                ids.add(slug if not occurrence else f'{slug}-{occurrence}')
                headings[slug] += 1
            anchors[target] = ids
        if unquote(parsed.fragment) not in anchors[target]:
            errors.append(f'{owner.relative_to(root)}: missing link anchor {value}')
    return errors, count


def required_closure(data: dict, technologies: set[str], domains: set[str] | None = None) -> set[str]:
    """Return targets and their technical requirements; feedback is never traversed."""
    parents = defaultdict(set)
    for row in data['dependency']:
        if row['relation'] == 'requires' and row['status'] != 'deprecated':
            parents[row['source_id']].add(row['target_id'])
    result = set(technologies)
    for facet in data['facet']:
        if facet['id'] in (domains or set()):
            result.update(facet['prerequisite_technology_ids'])
    stack = list(result)
    while stack:
        for parent in parents[stack.pop()]:
            if parent not in result:
                result.add(parent)
                stack.append(parent)
    return result


def cycle_in(edges: list[tuple[str, str]]) -> list[str]:
    graph = defaultdict(list)
    for left, right in edges:
        graph[left].append(right)
    active, finished, path = set(), set(), []

    def visit(node):
        if node in active:
            return path[path.index(node):] + [node]
        if node in finished:
            return []
        active.add(node)
        path.append(node)
        for child in graph[node]:
            found = visit(child)
            if found:
                return found
        active.remove(node)
        finished.add(node)
        path.pop()
        return []

    for node in list(graph):
        found = visit(node)
        if found:
            return found
    return []


def supported_required_coverage(row: dict) -> bool:
    return (row['verification_status'] == 'evidence_supported'
            and row['participation'] == 'required'
            and row['temporal_status'] == 'published')


def validate(data: dict, root: Path = ROOT) -> list[str]:
    from jsonschema import Draft202012Validator, FormatChecker

    errors = []
    schema = json.loads((root / 'internal/schemas/entities.schema.json').read_text())
    Draft202012Validator.check_schema(schema)
    for kind, rows in data.items():
        definition = {'$defs': schema['$defs'], '$ref': '#/$defs/' + kind}
        validator = Draft202012Validator(definition, format_checker=FormatChecker())
        for i, row in enumerate(rows if isinstance(rows, list) else [rows]):
            for error in validator.iter_errors(row):
                errors.append(f'{kind}[{i}] {list(error.path)}: {error.message}')
    if errors:
        return errors

    by_kind = {k: indexed(data, k) for k in data if isinstance(data[k], list)}
    all_ids = [r['id'] for rows in data.values() if isinstance(rows, list) for r in rows]
    if len(all_ids) != len(set(all_ids)):
        errors.append('Duplicate global record ID')
    all_id_set = set(all_ids)

    def ref(value, kind, owner):
        if value not in by_kind[kind]:
            errors.append(f'{owner}: missing {kind} reference {value}')

    def refs(row, field, kind):
        for value in row[field]:
            ref(value, kind, row['id'])

    for a in data['area']:
        if a['parent_id']:
            ref(a['parent_id'], 'area', a['id'])
        if a.get('learning_outline'):
            if a['kind'] not in {'foundation', 'track'}:
                errors.append(f"{a['id']}: learning outlines belong to foundations or tracks")
            for stage in a['learning_outline']['stages']:
                for tid in stage['technology_ids']:
                    ref(tid, 'technology', a['id'])
    for kind, expected in [('foundation', {'F1', 'F2'}), ('track', {f'T{i}' for i in range(1, 7)})]:
        if {a['id'] for a in data['area'] if a['kind'] == kind} != expected:
            errors.append(f'Framework must retain the agreed {kind} set')
    if set(by_kind['requirement']) != {f'Q{i}' for i in range(1, 7)}:
        errors.append('Framework must contain Q1–Q6')

    for t in data['technology']:
        ref(t['area_id'], 'area', t['id'])
        for field, kind in [('related_area_ids', 'area'), ('modality_ids', 'facet'), ('domain_ids', 'facet'), ('supersedes', 'technology')]:
            refs(t, field, kind)
        for field, expected_kind in [('modality_ids', 'modality'), ('domain_ids', 'domain')]:
            for fid in t[field]:
                facet = by_kind['facet'].get(fid)
                if facet and facet['kind'] != expected_kind:
                    errors.append(f"{t['id']}: {field} contains the wrong facet kind")
    for f in data['facet']:
        refs(f, 'prerequisite_technology_ids', 'technology')
    for row in data['requirement']:
        refs(row, 'exemplar_technology_ids', 'technology')
    for row in data['requirement_profile']:
        ref(row['area_id'], 'area', row['id'])
        ref(row['requirement_id'], 'requirement', row['id'])
    expected_profiles = {(a, f'Q{i}') for a in ['F1', 'F2'] + [f'T{i}' for i in range(1, 7)] for i in range(1, 7)}
    profiles = [(r['area_id'], r['requirement_id']) for r in data['requirement_profile']]
    if set(profiles) != expected_profiles or len(profiles) != len(expected_profiles):
        errors.append('All eight foundation/track groups need exactly six contextual requirement profiles')

    technical = defaultdict(set)
    for d in data['dependency']:
        allowed = set(by_kind['technology']) | set(by_kind['area'])
        if d['source_id'] not in allowed or d['target_id'] not in allowed:
            errors.append(f"{d['id']}: dependency endpoint does not exist")
        if d['source_id'] == d['target_id']:
            errors.append(f"{d['id']}: self dependency")
        refs(d, 'evidence_ids', 'evidence')
        if d['relation'] == 'requires':
            technical[d['source_id']].add(d['target_id'])
            if d['minimum_depth'] is None or d['scope'] != 'technical':
                errors.append(f"{d['id']}: requires needs technical scope and minimum_depth")
    for t in data['technology']:
        if not any(d['source_id'] == t['id'] and d['target_id'] == t['area_id'] and d['relation'] == 'part_of' for d in data['dependency']):
            errors.append(f"{t['id']}: area_id needs a matching classification edge")
    graphs = {
        'technical requirements': [(r['source_id'], r['target_id']) for r in data['dependency'] if r['relation'] == 'requires'],
        'taxonomy': [(r['source_id'], r['target_id']) for r in data['dependency'] if r['relation'] in ['part_of', 'is_a']],
        'learning order': [(r['target_id'], r['source_id']) if r['relation'] == 'requires' else (r['source_id'], r['target_id']) for r in data['dependency'] if r['relation'] in ['requires', 'recommended_before']],
    }
    for name, edges in graphs.items():
        cycle = cycle_in(edges)
        if cycle:
            errors.append(f'{name} cycle: {" -> ".join(cycle)}')
    for c in data['competency']:
        ref(c['technology_id'], 'technology', c['id'])
        refs(c, 'prerequisite_technology_ids', 'technology')
        refs(c, 'requirement_ids', 'requirement')
        if set(c['prerequisite_technology_ids']) != technical[c['technology_id']]:
            errors.append(f"{c['id']}: competency prerequisites disagree with requires edges")

    course_codes = {}
    for c in data['course']:
        refs(c, 'evidence_ids', 'evidence')
        if c['latest_reviewed_offering_id']:
            ref(c['latest_reviewed_offering_id'], 'offering', c['id'])
        for field in ['modality_ids', 'domain_ids']:
            refs(c, field, 'facet')
        for code in c['all_codes']:
            key = (c['institution_id'], ''.join(code.upper().split()))
            if key in course_codes:
                errors.append(f"Cross-listing counted twice: {code} in {c['id']} and {course_codes[key]}")
            course_codes[key] = c['id']
        if c['canonical_code'] not in c['all_codes']:
            errors.append(f"{c['id']}: canonical code absent from all_codes")
        latest = by_kind['offering'].get(c['latest_reviewed_offering_id'])
        if latest and (latest['course_id'] != c['id'] or latest['materials_status'] != 'reviewed'):
            errors.append(f"{c['id']}: latest reviewed offering belongs to another course or is unreviewed")
    for o in data['offering']:
        ref(o['course_id'], 'course', o['id'])
        refs(o, 'evidence_ids', 'evidence')
        refs(o, 'material_source_ids', 'source')
        for ev in o['prerequisites']['evidence_ids']:
            ref(ev, 'evidence', o['id'])
        academic_start = o['year'] if o['quarter'] == 'autumn' else o['year'] - 1
        if o['academic_year'] != f'{academic_start}-{academic_start + 1}':
            errors.append(f"{o['id']}: quarter/year disagree with academic year")
        if o['units'] and o['units']['min'] > o['units']['max']:
            errors.append(f"{o['id']}: invalid unit range")
        if o['prerequisites']['status'] == 'source_stated' and not o['prerequisites']['evidence_ids']:
            errors.append(f"{o['id']}: source-stated prerequisites require evidence")
    for s in data['source']:
        if s['linked_from_source_id']:
            ref(s['linked_from_source_id'], 'source', s['id'])
    for e in data['evidence']:
        ref(e['source_id'], 'source', e['id'])
        refs(e, 'offering_ids', 'offering')
        if e['maximum_supported_depth'] >= 3 and e['kind'] not in ['assignment', 'project']:
            errors.append(f"{e['id']}: L3 requires an applied assignment/project")
        if e['maximum_supported_depth'] == 4 and not e['independent_research_verified']:
            errors.append(f"{e['id']}: L4 needs independently verified research and comparison evidence")

    coverage_keys = set()
    for c in data['coverage']:
        ref(c['offering_id'], 'offering', c['id'])
        ref(c['technology_id'], 'technology', c['id'])
        refs(c, 'evidence_ids', 'evidence')
        refs(c, 'requirement_ids', 'requirement')
        key = (c['offering_id'], c['technology_id'], c['participation'])
        if key in coverage_keys:
            errors.append(f"{c['id']}: duplicate coverage grain")
        coverage_keys.add(key)
        supporting = [by_kind['evidence'][e] for e in c['evidence_ids'] if e in by_kind['evidence']]
        if not supporting or max(e['maximum_supported_depth'] for e in supporting) < c['depth']:
            errors.append(f"{c['id']}: depth exceeds inspected evidence support")
        if c['verification_status'] == 'evidence_supported':
            if any(e['status'] != 'verified' for e in supporting):
                errors.append(f"{c['id']}: conflicting/unconfirmed evidence cannot support verified coverage")
            if any(c['offering_id'] not in e['offering_ids'] for e in supporting):
                errors.append(f"{c['id']}: evidence belongs to a different offering (future leakage)")
        offering = by_kind['offering'].get(c['offering_id'])
        if offering:
            # A newly revised paper is evidence about that revision, not historical teaching.
            end_month = {'autumn': 12, 'winter': 3, 'spring': 6, 'summer': 8}[offering['quarter']]
            # This is an outer quarter bound, not a substitute for exact lecture dates.
            cutoff = date(offering['year'], end_month, calendar.monthrange(offering['year'], end_month)[1])
            for ev in supporting:
                source = by_kind['source'].get(ev['source_id'])
                version_date = source.get('content_version_date') if source else None
                if source and source['kind'] == 'primary_reading' and version_date and date.fromisoformat(version_date) > cutoff:
                    errors.append(f"{c['id']}: reading revision postdates the offering")
    for m in data['module']:
        refs(m, 'candidate_offering_ids', 'offering')
        for t in m['targets']:
            ref(t['competency_id'], 'competency', m['id'])
        guide = m.get('learner_guidance')
        if not guide:
            continue
        for mid in guide['prerequisite_module_ids']:
            ref(mid, 'module', m['id'])
        for entry in guide['entry_requirements']:
            ref(entry['competency_id'], 'competency', m['id'])
        material_evidence = set()
        for material in guide['materials']:
            oid = material['offering_id']
            ref(oid, 'offering', m['id'])
            if oid not in m['candidate_offering_ids']:
                errors.append(f"{m['id']}: learner material offering is outside module candidates")
            offering = by_kind['offering'].get(oid)
            if offering and offering['offering_status'] == 'scheduled':
                errors.append(f"{m['id']}: learner material cannot verify a future offering")
            material_evidence.update(material['evidence_ids'])
            for eid in material['evidence_ids']:
                ref(eid, 'evidence', m['id'])
                ev = by_kind['evidence'].get(eid)
                if ev and (ev['status'] != 'verified' or oid not in ev['offering_ids']):
                    errors.append(f"{m['id']}: learner material needs verified evidence for the same offering")
            for cid in material['coverage_ids']:
                ref(cid, 'coverage', m['id'])
                cov = by_kind['coverage'].get(cid)
                if cov and (cov['offering_id'] != oid or cov['verification_status'] != 'evidence_supported'
                            or cov['temporal_status'] != 'published'
                            or not set(cov['evidence_ids']).issubset(material['evidence_ids'])):
                    errors.append(f"{m['id']}: learner material coverage must match its offering and evidence")
        for practice in guide['practices']:
            if practice['basis'] == 'evidence_adaptation':
                if not practice['evidence_ids'] or not set(practice['evidence_ids']).issubset(material_evidence):
                    errors.append(f"{m['id']}: adapted practice needs evidence from its inspected materials")
            elif practice['evidence_ids']:
                errors.append(f"{m['id']}: proposed practice must keep evidence references in the material context")
        for application in guide['q_applications']:
            ref(application['requirement_id'], 'requirement', m['id'])
    module_edges = [(mid, m['id']) for m in data['module']
                    for mid in m.get('learner_guidance', {}).get('prerequisite_module_ids', [])]
    if cycle_in(module_edges):
        errors.append('Learner module prerequisite cycle')
    for p in data['pathway']:
        for field, kind in [('entry_competency_ids', 'competency'), ('module_ids', 'module'), ('requirement_ids', 'requirement'), ('domain_ids', 'facet'), ('modality_ids', 'facet')]:
            refs(p, field, kind)
        positions = {mid: i for i, mid in enumerate(p['module_ids'])}
        for mid in p['module_ids']:
            module = by_kind['module'].get(mid)
            if not module:
                continue
            for prior in module.get('learner_guidance', {}).get('prerequisite_module_ids', []):
                if prior not in positions or positions[prior] >= positions[mid]:
                    errors.append(f"{p['id']}: module prerequisites must appear earlier in the pathway")
    for g in data['gap']:
        for field, kind in [('technology_ids', 'technology'), ('requirement_ids', 'requirement'), ('scope_offering_ids', 'offering'), ('evidence_ids', 'evidence')]:
            refs(g, field, kind)
        if not g['scope_offering_ids']:
            errors.append(f"{g['id']}: a gap needs an explicit inspected scope")
    for issue in data['research_issue']:
        refs(issue, 'evidence_ids', 'evidence')
        for value in issue['entity_ids']:
            if value not in all_id_set:
                errors.append(f"{issue['id']}: unknown affected entity {value}")
    for review in data.get('research_review', []):
        subject_kind = 'research_issue' if review['review_type'] == 'issue' else 'course'
        ref(review['subject_id'], subject_kind, review['id'])
        refs(review, 'offering_ids', 'offering')
        refs(review, 'evidence_ids', 'evidence')
        refs(review, 'related_coverage_ids', 'coverage')
        if not review['evidence_ids']:
            errors.append(f"{review['id']}: a completed review needs inspected evidence")
        if review['review_type'] == 'course':
            for oid in review['offering_ids']:
                offering = by_kind['offering'].get(oid)
                if offering and offering['course_id'] != review['subject_id']:
                    errors.append(f"{review['id']}: course review has a different course offering")
    errors.extend(validate_education(data, by_kind))
    return errors
