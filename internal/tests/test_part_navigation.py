"""Keep document moves from losing study routes or changing evidence links."""
import re
import copy
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from build_reports import outputs
from model import load_dataset, validate_links
from part_views import FILE_MOVES, PATHWAY_PAGES, NUMBERED_DOCUMENTS, relocate_document, relocated_target
from learner_reports import TRACK_DOCUMENTS, preview_coverage, preview_source_text
from roadmap_views import FOUNDATION_PAGES, QUALITY_PAGES, FACET_PAGES, Q_SECTION_FRAGMENT


class PartNavigationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = load_dataset()
        cls.rendered = outputs(cls.data)

    def test_every_part_is_reachable_and_all_generated_links_resolve(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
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
        for fragment in ['foundations', 'tracks', 'quality', 'domains', 'modalities', 'connections']:
            self.assertIn(f'id="{fragment}"', readme)
        for folder in ['foundations', 'tracks', 'quality', 'domains', 'modalities']:
            self.assertNotIn(f'docs/{folder}/README.md', self.rendered)
        paths = [*TRACK_DOCUMENTS.values(), *QUALITY_PAGES.values(), *FACET_PAGES.values(),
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
            fragment = Q_SECTION_FRAGMENT if folder == 'quality' else folder
            self.assertEqual(relocated_target(f'docs/{folder}/README.md'), ('README.md', fragment))
        for qid, path in QUALITY_PAGES.items():
            for legacy in ['docs/quality/README.md', 'docs/quality/requirements.md', 'docs/REQUIREMENT_PROFILES.md']:
                self.assertEqual(relocated_target(legacy, 'requirement-' + qid.lower()), ('docs/' + path, ''))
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

    def test_numbered_pages_keep_legacy_routes_and_the_github_quality_heading(self):
        self.assertEqual(len(NUMBERED_DOCUMENTS), 15)
        for aid, path in NUMBERED_DOCUMENTS.items():
            self.assertTrue(Path(path).name.startswith(aid + '-'), path)
            self.assertIn(path, self.rendered)
            old = path.replace('/' + aid + '-', '/', 1)
            self.assertNotIn(old, self.rendered)
            self.assertEqual(relocated_target(old, 'saved-section'), (path, 'saved-section'))
        self.assertEqual(relocated_target('README.md', 'quality'), ('README.md', Q_SECTION_FRAGMENT))
        self.assertIn('### Q 공통 엔지니어링 요건', self.rendered['README.md'])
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
                if not allowed:
                    self.assertIn('아직 제공하지 않는다', section)

    def test_quality_pages_preserve_every_profile_once_with_its_own_requirement(self):
        self.assertNotIn('docs/quality/requirements.md', self.rendered)
        for q in self.data['requirement']:
            page = self.rendered['docs/' + QUALITY_PAGES[q['id']]]
            self.assertIn(q['definition'], page)
            for tid in q['exemplar_technology_ids']:
                self.assertIn('#' + tid.replace('.', '-'), page)
            for profile in self.data['requirement_profile']:
                row = f'| L{profile["target_depth"]} | {profile["expected_artifact"]} |'
                self.assertEqual(page.count(row), int(profile['requirement_id'] == q['id']))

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
        for cid in unit['coverage_ids']:
            coverage[cid]['verification_status'] = 'evidence_supported'
            coverage[cid]['temporal_status'] = 'published'
            coverage[cid]['technology_id'] = 'tech.pretraining'
        self.assertIsNone(preview_coverage(data, unit))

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
