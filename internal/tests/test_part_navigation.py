"""Keep document moves from losing study routes or changing evidence links."""
import re
import copy
import shutil
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from build_reports import outputs
from course_views import readable_source_url
from model import load_dataset, validate_links
from part_views import FILE_MOVES, PATHWAY_PAGES, NUMBERED_DOCUMENTS, requirement_target, relocate_document, relocated_target
from learner_reports import TRACK_DOCUMENTS, preview_coverage, preview_source_text, course_fact_examples
from roadmap_views import FOUNDATION_PAGES, LEGACY_QUALITY_PAGES, FACET_PAGES, LEGACY_Q_SECTION, area_document


class PartNavigationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = load_dataset()
        cls.rendered = outputs(cls.data)

    def test_every_part_is_reachable_and_all_generated_links_resolve(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            lab = Path('docs/pathways/labs/document_qa')
            shutil.copytree(Path(__file__).resolve().parents[2] / lab, root / lab,
                            ignore=shutil.ignore_patterns('__pycache__'))
            for name, text in self.rendered.items():
                if name == 'README.md' or name.startswith('docs/'):
                    path = root / name
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_text(text)
            failures, count = validate_links(root)
            self.assertEqual(failures, [])
            self.assertGreater(count, 3000)
        readme = self.rendered['README.md']
        self.assertNotIn('docs/CURRICULUM.md', self.rendered)
        for name, body in self.rendered.items():
            if name.startswith('docs/') or name == 'README.md':
                self.assertNotIn('CURRICULUM.md', body, name)
        self.assertIn('![전문 트랙 사이의 자료와 기능 전달](docs/assets/track-connections.svg)', readme)
        for fragment in ['foundations', 'tracks', 'domains', 'modalities', 'connections']:
            self.assertIn(f'id="{fragment}"', readme)
        for folder in ['foundations', 'tracks', 'quality', 'domains', 'modalities']:
            self.assertNotIn(f'docs/{folder}/README.md', self.rendered)
        paths = [*TRACK_DOCUMENTS.values(), *FACET_PAGES.values(),
                 *('foundations/' + name for name in FOUNDATION_PAGES.values())]
        for path in paths:
            self.assertIn(f'(docs/{path})', readme)
            self.assertIn('docs/' + path, self.rendered)
        self.assertTrue(set(FILE_MOVES).isdisjoint(self.rendered))

    def test_relocation_preserves_fragments_and_external_source_locators(self):
        url = 'https://example.edu/original.pdf?revision=2025#page=12'
        old = f'[Local](CONTENTS.md#content-rag)\n[Original]({url})\n[Self](#module-agent-app)'
        moved = relocate_document(old, 'docs/learning/AGENT_ENGINEER.md')
        self.assertIn('(../topics/README.md#content-rag)', moved)
        self.assertIn(f'({url})', moved)
        self.assertIn('(#module-agent-app)', moved)
        self.assertEqual(relocated_target('docs/CURRICULUM.md', 'role-content-model-engineer'),
                         ('docs/pathways/model-engineer.md', ''))
        self.assertEqual(relocated_target('docs/TECHNOLOGY_CATALOG.md', 'facet-mod-vision'),
                         ('docs/modalities/vision.md', ''))
        self.assertEqual(relocated_target('docs/TECHNOLOGY_CATALOG.md', 'facet-dom-robotics'),
                         ('docs/domains/robotics.md', ''))
        for folder in ['foundations', 'quality', 'domains', 'modalities']:
            target = requirement_target('Q1') if folder == 'quality' else ('README.md', folder)
            self.assertEqual(relocated_target(f'docs/{folder}/README.md'), target)
        for qid, path in LEGACY_QUALITY_PAGES.items():
            for legacy in ['docs/quality/README.md', 'docs/quality/requirements.md', 'docs/REQUIREMENT_PROFILES.md']:
                self.assertEqual(relocated_target(legacy, 'requirement-' + qid.lower()), requirement_target(qid))
        for fid, path in FACET_PAGES.items():
            folder = path.split('/')[0]
            self.assertEqual(relocated_target(f'docs/{folder}/README.md', 'facet-' + fid.replace('.', '-')),
                             ('docs/' + path, ''))
        self.assertEqual(relocated_target('docs/tracks/README.md'), ('README.md', 'tracks'))
        self.assertEqual(relocated_target('docs/CURRICULUM.md', 'tracks'), ('README.md', 'tracks'))
        self.assertEqual(relocated_target('docs/CURRICULUM.md', 'framework'), ('README.md', 'connections'))
        self.assertEqual(relocated_target('docs/CURRICULUM.md', 'parts'), ('README.md', 'parts'))
        self.assertEqual(relocated_target('docs/CURRICULUM.md'), ('README.md', ''))
        for aid, path in TRACK_DOCUMENTS.items():
            self.assertEqual(relocated_target('docs/tracks/README.md', 'track-' + aid.lower()),
                             ('docs/' + path, ''))
        self.assertIn('(../../README.md#tracks)',
                      relocate_document('[트랙 목록](README.md)', 'docs/tracks/applications-agents.md'))

    def test_shared_topics_and_technology_cards_are_not_duplicated(self):
        for kind, path in [('content_unit', 'docs/topics/README.md'),
                           ('technology', 'docs/topics/TECHNOLOGY_CATALOG.md')]:
            for record in self.data[kind]:
                anchor = record['id'].replace('.', '-')
                text = f'<a id="{anchor}"></a>'
                matches = [name for name, body in self.rendered.items()
                           if name.startswith('docs/') and text in body]
                self.assertEqual(matches, [path], record['id'])
        agent = self.rendered['docs/pathways/agent-engineer.md']
        for i in ['entry', 'app', 'knowledge', 'harness', 'assurance', 'capstone']:
            self.assertIn(f'id="module-agent-{i}"', agent)

    def test_subarea_topics_keep_their_technology_and_offering_links(self):
        techs = {t['id']: t for t in self.data['technology']}
        evs = {e['id']: e for e in self.data['evidence']}
        for aid in ['F1', 'T4']:
            page = self.rendered['docs/' + area_document(aid)].split('## 프로젝트 평가 기준')[0]
            for step in (s for s in self.data['study_step'] if s['area_id'] == aid):
                for topic in step['topics']:
                    primary = topic['technology_ids'][0]
                    area = techs[primary]['area_id'].lower().replace('.', '-')
                    section = page.split(f'id="study-area-{area}"', 1)[1].split('id="study-area-', 1)[0]
                    anchor = f'id="{topic["id"].replace(".", "-")}"'
                    self.assertEqual(page.count(anchor), 1)
                    self.assertIn(anchor, section)
                    self.assertIn(f'[{topic["name"]}](../topics/TECHNOLOGY_CATALOG.md#{primary.replace(".", "-")})', section)
                    for ref in topic['source_refs']:
                        self.assertIn(evs[ref['evidence_id']]['locator']['section'], section)
        f1 = self.rendered['docs/' + area_document('F1')]
        self.assertIn('[벡터와 행렬 연산, 벡터화](../topics/TECHNOLOGY_CATALOG.md#tech-linear-algebra)', f1)
        for cid in ['2', '4']:
            section = f1.split(f'id="study-area-f1-{cid}"')[1].split('id="study-area-', 1)[0]
            self.assertIn('이 영역에 연결된 강의 주제는 아직 없습니다.', section)

    def test_facet_badges_match_available_destinations(self):
        entrance = self.rendered['README.md']
        for path in FACET_PAGES.values():
            body = self.rendered['docs/' + path]
            line = next(line for line in entrance.splitlines() if f'(docs/{path})' in line)
            label = line.rsplit('(', 1)[1].rstrip(')')
            self.assertEqual('원문 자료' in label, bool(re.search(r'\]\(https?://', body)), path)
            self.assertEqual('설명과 실습' in label, '../topics/README.md#content-' in body, path)
            self.assertEqual(label == '기술 개요만 제공', '현재는 기술 개요만 제공합니다.' in body, path)
            self.assertEqual(label == '학습 자료 미제공', '아직 제공하지 않는다' in body, path)

    def test_public_prose_uses_project_criteria_instead_of_internal_codes(self):
        for name, page in self.rendered.items():
            if name == 'README.md' or (name.startswith('docs/') and name.endswith('.md')):
                self.assertNotRegex(page, r'Q[1-6](?![a-zA-Z0-9])', name)

    def test_numbered_pages_and_retired_quality_routes_keep_their_destinations(self):
        self.assertEqual(len(NUMBERED_DOCUMENTS), 9)
        for aid, path in NUMBERED_DOCUMENTS.items():
            self.assertTrue(Path(path).name.startswith(aid + '-'), path)
            self.assertIn(path, self.rendered)
            old = path.replace('/' + aid + '-', '/', 1)
            self.assertNotIn(old, self.rendered)
            self.assertEqual(relocated_target(old, 'saved-section'), (path, 'saved-section'))
        self.assertEqual(relocated_target('README.md', 'quality'), requirement_target('Q1'))
        self.assertEqual(relocated_target('README.md', LEGACY_Q_SECTION), requirement_target('Q1'))
        self.assertNotIn('### Q ', self.rendered['README.md'])
        for qid, path in LEGACY_QUALITY_PAGES.items():
            self.assertNotIn('docs/' + path, self.rendered)
            self.assertEqual(relocated_target('docs/' + path), requirement_target(qid))
        for name, text in self.rendered.items():
            if name.startswith('docs/'):
                self.assertNotIn('README.md#quality)', text, name)

    def test_each_role_keeps_its_core_and_optional_topic_routes(self):
        for pathway in self.data['pathway']:
            page = self.rendered['docs/pathways/' + PATHWAY_PAGES[pathway['id']]]
            for unit in self.data['content_unit']:
                if any(p['pathway_id'] == pathway['id'] for p in unit['placements']):
                    self.assertIn('#' + unit['id'].replace('.', '-'), page, (pathway['id'], unit['id']))
        self.assertIn('## 선택 심화', self.rendered['docs/pathways/agent-engineer.md'])

    def test_facet_lists_keep_only_existing_tags_and_extra_prerequisites(self):
        for kind, folder, field in [('domain', 'domains', 'domain_ids'),
                                    ('modality', 'modalities', 'modality_ids')]:
            for facet in [f for f in self.data['facet'] if f['kind'] == kind]:
                section = self.rendered['docs/' + FACET_PAGES[facet['id']]]
                linked = set(re.findall(r'TECHNOLOGY_CATALOG.md#(tech-[\w-]+)', section))
                allowed = {t['id'] for t in self.data['technology'] if facet['id'] in t[field]}
                allowed.update(facet['prerequisite_technology_ids'])
                self.assertEqual(linked, {tid.replace('.', '-') for tid in allowed})
                if not allowed and not any(facet['id'] in c[field] and c['latest_reviewed_offering_id'] for c in self.data['course']):
                    self.assertIn('아직 제공하지 않는다', section)

    def test_course_facts_keep_their_unit_offering_evidence_and_participation(self):
        coverage = {r['id']: r for r in self.data['coverage']}
        evidence = {r['id']: r for r in self.data['evidence']}
        sources = {r['id']: r for r in self.data['source']}
        for unit in self.data['content_unit']:
            examples = course_fact_examples(self.data, unit)
            self.assertTrue(examples, unit['id'])
            lesson = self.rendered['docs/topics/README.md'].split(f'id="{unit["id"].replace(".", "-")}"', 1)[1]
            facts = lesson.split('#### Stanford 강의에서 배우는 내용', 1)[1].split('#### 실습', 1)[0]
            for group in examples:
                for fact in group['facts']:
                    row, ev = coverage[fact['coverage_id']], evidence[fact['evidence_id']]
                    level = min(ev['maximum_supported_depth'], row['depth'])
                    tid = row['technology_id'].replace('.', '-')
                    original = sources[ev['source_id']]['url']
                    original = readable_source_url(original)
                    self.assertTrue(any(f'자료 수준 L{level} ' in line and f'#{tid})' in line
                                        and f'({original})' in line for line in facts.splitlines()), (unit['id'], ev['id']))
                    self.assertIn(row['id'], unit['coverage_ids'])
                    self.assertIn(row['technology_id'], unit['technology_ids'])
                    self.assertEqual(row['offering_id'], group['offering_id'])
                    self.assertIn(group['offering_id'], ev['offering_ids'])
                    self.assertEqual((row['verification_status'], row['temporal_status']), ('evidence_supported', 'published'))
                    self.assertEqual(ev['status'], 'verified')
                    self.assertEqual(sources[ev['source_id']]['status'], 'retrieved')

    def test_all_profiles_and_materials_move_to_their_own_fields_without_a_quality_part(self):
        technologies = {t['id']: t for t in self.data['technology']}
        self.assertFalse(any(path.startswith('docs/quality/') for path in self.rendered))
        self.assertIn('## 평가와 품질보증', self.rendered['docs/' + TRACK_DOCUMENTS['T5']])
        for q in self.data['requirement']:
            for tid in q['exemplar_technology_ids']:
                aid = technologies[tid]['area_id'].split('.')[0]
                page = self.rendered['docs/' + area_document(aid)]
                self.assertIn('#' + tid.replace('.', '-'), page)
        for profile in self.data['requirement_profile']:
            page = self.rendered['docs/' + area_document(profile['area_id'])]
            row = f'| L{profile["target_depth"]} | {profile["expected_artifact"]} |'
            self.assertEqual(page.count(row), 1, profile['id'])
            self.assertIn('id="assessment-' + profile['requirement_id'].lower() + '"', page)

    def test_field_lessons_are_visible_before_optional_maps_and_study_plans(self):
        paths = {**{aid: 'foundations/' + FOUNDATION_PAGES[aid] for aid in ['F1', 'F2']}, **TRACK_DOCUMENTS}
        for aid, path in paths.items():
            page = self.rendered['docs/' + path]
            visible = page.split('<details>', 1)[0]
            for child in [a for a in self.data['area'] if a['parent_id'] == aid]:
                self.assertIn('id="study-area-' + child['id'].replace('.', '-').lower() + '"', visible)
            for unit in self.data['content_unit']:
                if unit['primary_area_id'].split('.')[0] == aid:
                    self.assertIn(unit['name'], visible)
                    self.assertIn('#' + unit['id'].replace('.', '-'), visible)
            for step in [s for s in self.data.get('study_step', []) if s['area_id'] == aid]:
                self.assertIn(step['name'], visible)
                for topic in step['topics']:
                    self.assertIn(topic['name'], visible)
                    self.assertIn('id="' + topic['id'].replace('.', '-') + '"', visible)

    def test_material_preview_never_promotes_pending_or_unrelated_coverage(self):
        data = copy.deepcopy(self.data)
        unit = next(u for u in data['content_unit'] if u['id'] == 'content.memory')
        coverage = {r['id']: r for r in data['coverage']}
        for cid in unit['coverage_ids']:
            coverage[cid]['verification_status'] = 'planned'
            coverage[cid]['temporal_status'] = 'announced'
        unit['coverage_ids'].extend(unit['pending_coverage_ids'])
        self.assertIsNone(preview_coverage(data, unit))
        self.assertEqual(course_fact_examples(data, unit), [])
        for cid in unit['coverage_ids']:
            coverage[cid]['verification_status'] = 'evidence_supported'
            coverage[cid]['temporal_status'] = 'published'
            coverage[cid]['technology_id'] = 'tech.pretraining'
        self.assertIsNone(preview_coverage(data, unit))
        self.assertEqual(course_fact_examples(data, unit), [])

    def test_api_lesson_preview_keeps_its_target_and_original_participation(self):
        unit = next(u for u in self.data['content_unit'] if u['id'] == 'content.api-context')
        row = preview_coverage(self.data, unit)
        self.assertEqual(row['technology_id'], 'tech.llm-api')
        self.assertEqual(row['participation'], 'conditional')
        self.assertIn('조건부 또는 면제 가능', preview_source_text(self.data, row))
        for unit in self.data['content_unit']:
            row = preview_coverage(self.data, unit)
            if row:
                self.assertIn(row['id'], unit['coverage_ids'])
                self.assertIn(row['technology_id'], unit['technology_ids'])
                self.assertEqual(row['verification_status'], 'evidence_supported')
                self.assertEqual(row['temporal_status'], 'published')


if __name__ == '__main__':
    unittest.main()
