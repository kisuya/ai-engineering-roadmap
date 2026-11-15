"""Regression checks for high-impact research and curriculum interpretation errors."""
import copy
import sys
import unittest
from xml.etree import ElementTree
from tempfile import TemporaryDirectory
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from model import load_dataset, required_closure, validate, validate_links
from build_reports import table
from learner_reports import curriculum_map_svg, curriculum_readme, learning_roadmap_svg
from learner_reports import TRACK_DOCUMENTS
from roadmap_views import track_connections_svg, track_technology_svg, track_prerequisites


class IntegrityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.seed = load_dataset()

    def setUp(self):
        self.data = copy.deepcopy(self.seed)

    def assertRejected(self, phrase):
        errors = validate(self.data)
        self.assertTrue(any(phrase in e for e in errors), errors)

    def test_current_dataset(self):
        self.assertEqual(validate(self.data), [])

    def test_nested_document_can_link_to_headings_images_and_svg(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'docs/learning').mkdir(parents=True)
            (root / 'README.md').write_text('[Guide](docs/learning/guide.md#배경-지식)')
            (root / 'docs/learning/guide.md').write_text('## 배경 지식\n\n![Map](../map.svg)')
            (root / 'docs/map.svg').write_text('<svg><a href="learning/guide.md#배경-지식"/></svg>')
            failures, count = validate_links(root)
            self.assertEqual(failures, [])
            self.assertEqual(count, 3)

    def test_moved_document_and_changed_heading_are_reported(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'docs').mkdir()
            (root / 'README.md').write_text('[Old](old.md)\n[Section](docs/new.md#old-section)')
            (root / 'docs/new.md').write_text('## New section')
            failures, _ = validate_links(root)
            self.assertTrue(any('missing link target old.md' in failure for failure in failures))
            self.assertTrue(any('missing link anchor docs/new.md#old-section' in failure for failure in failures))

    def test_curriculum_outline_rejects_unknown_technology(self):
        foundation = next(a for a in self.data['area'] if a['id'] == 'F1')
        foundation['learning_outline']['stages'][0]['technology_ids'].append('tech.missing')
        self.assertRejected('missing technology reference')

    def test_learning_map_does_not_depend_on_reference_course_inventory(self):
        readme = curriculum_readme(self.data, table)
        diagram = curriculum_map_svg(self.data)
        roadmap = learning_roadmap_svg(self.data)
        for kind in ['course', 'offering', 'source', 'evidence', 'coverage', 'research_review', 'research_issue']:
            self.data[kind] = []
        self.assertEqual(curriculum_readme(self.data, table), readme)
        self.assertEqual(curriculum_map_svg(self.data), diagram)
        self.assertEqual(learning_roadmap_svg(self.data), roadmap)

    def test_track_maps_keep_all_technologies_without_prerequisite_arrows(self):
        for aid in TRACK_DOCUMENTS:
            svg = ElementTree.fromstring(track_technology_svg(self.data, aid))
            nodes = [el.attrib['data-technology-id'] for el in svg.iter() if 'data-technology-id' in el.attrib]
            expected = {t['id'] for t in self.data['technology'] if t['area_id'].split('.')[0] == aid}
            self.assertEqual(set(nodes), expected)
            self.assertEqual(len(nodes), len(expected))
            self.assertFalse(any('data-relation' in el.attrib for el in svg.iter()))

    def test_shared_engineering_requirements_stay_in_one_container_after_tracks(self):
        root = ElementTree.fromstring(learning_roadmap_svg(self.data))
        layers = [el for el in root if el.attrib.get('id', '').startswith('layer-')]
        self.assertEqual([el.attrib['id'] for el in layers],
                         ['layer-foundations', 'layer-tracks', 'layer-quality', 'layer-application-axes'])
        common = [el for el in layers if el.attrib.get('data-area-kind') == 'shared-engineering-requirements']
        self.assertEqual(len(common), 1)
        children = [el.attrib['data-requirement-id'] for el in common[0]
                    if 'data-requirement-id' in el.attrib]
        self.assertEqual(children, [q['id'] for q in self.data['requirement']])
        self.assertEqual(sum(el.tag.endswith('}rect') for el in common[0]), 1)

    def test_prerequisite_view_does_not_infer_from_taxonomy_or_recommendations(self):
        rows = track_prerequisites(self.data, 'T4')
        pairs = {(d['source_id'], d['target_id'], d['minimum_depth']) for d in rows}
        self.assertIn(('tech.agentic-rag', 'tech.agent-harness', 2), pairs)
        self.assertNotIn(('tech.agent-harness', 'tech.agentic-rag', 2), pairs)
        self.assertFalse(any(d['target_id'] == 'tech.pretraining' for d in rows))
        edge = copy.deepcopy(rows[0])
        edge.update(id='dep.test-presentation', source_id='tech.agentic-rag', target_id='tech.pretraining')
        for relation in ['part_of', 'is_a', 'recommended_before', 'enables', 'improves']:
            edge['relation'] = relation
            self.data['dependency'].append(copy.deepcopy(edge))
        self.assertEqual(track_prerequisites(self.data, 'T4'), rows)

    def test_track_connections_are_independent_of_course_coverage(self):
        diagram = track_connections_svg(self.data, TRACK_DOCUMENTS)
        root = ElementTree.fromstring(diagram)
        self.assertEqual({el.attrib['data-track-id'] for el in root.iter() if 'data-track-id' in el.attrib},
                         set(TRACK_DOCUMENTS))
        for kind in ['course', 'offering', 'source', 'evidence', 'coverage']:
            self.data[kind] = []
        self.assertEqual(track_connections_svg(self.data, TRACK_DOCUMENTS), diagram)

    def test_broken_reference_is_rejected(self):
        self.data['coverage'][0]['technology_id'] = 'tech.missing'
        self.assertRejected('missing technology reference')

    def test_cross_listing_does_not_become_second_course(self):
        duplicate = copy.deepcopy(next(c for c in self.data['course'] if c['canonical_code'] == 'CS 349E'))
        duplicate['id'] = 'course.stanford.ee339'
        duplicate['canonical_code'] = 'EE 339'
        self.data['course'].append(duplicate)
        self.assertRejected('Cross-listing counted twice')

    def test_syllabus_keyword_cannot_be_promoted_to_implementation(self):
        row = next(c for c in self.data['coverage'] if c['technology_id'] == 'tech.multi-agent')
        row['depth'] = 3
        self.assertRejected('depth exceeds inspected evidence')

    def test_generic_project_is_not_automatically_research_depth(self):
        row = next(c for c in self.data['coverage'] if c['technology_id'] == 'tech.agent-harness')
        row['depth'] = 4
        self.assertRejected('depth exceeds inspected evidence')

    def test_conflicted_dates_cannot_become_verified_coverage(self):
        row = self.data['coverage'][0]
        evidence = next(e for e in self.data['evidence'] if e['id'] == row['evidence_ids'][0])
        evidence['status'] = 'conflicted'
        row['verification_status'] = 'evidence_supported'
        self.assertRejected('conflicting/unconfirmed evidence')

    def test_historical_material_cannot_leak_to_future_offering(self):
        row = self.data['coverage'][0]
        row['offering_id'] = 'offering.stanford.cs224n.2027-winter'
        self.assertRejected('different offering')

    def test_prerequisite_cycle_is_rejected(self):
        edge = copy.deepcopy(next(d for d in self.data['dependency'] if d['relation'] == 'requires' and d['source_id'] == 'tech.agent-harness'))
        edge['id'] = 'dep.test-cycle'
        edge['source_id'], edge['target_id'] = edge['target_id'], edge['source_id']
        self.data['dependency'].append(edge)
        self.assertRejected('cycle:')

    def test_feedback_loop_is_not_a_prerequisite_cycle(self):
        edge = copy.deepcopy(next(d for d in self.data['dependency'] if d['relation'] == 'improves'))
        edge['id'] = 'dep.test-feedback'
        edge['source_id'], edge['target_id'] = edge['target_id'], edge['source_id']
        self.data['dependency'].append(edge)
        self.assertEqual(validate(self.data), [])

    def test_api_agent_does_not_require_pretraining(self):
        closure = required_closure(self.data, {'tech.agent-harness', 'tech.rag', 'tech.agent-memory', 'tech.agent-evaluation'})
        self.assertNotIn('tech.pretraining', closure)
        self.assertIn('tech.programming', closure)
        self.assertIn('tech.statistics', closure)

    def test_domain_prerequisites_are_only_added_when_selected(self):
        normal = required_closure(self.data, {'tech.agent-harness'})
        robotics = required_closure(self.data, {'tech.agent-harness'}, {'dom.robotics'})
        self.assertNotIn('tech.control-dynamics', normal)
        self.assertIn('tech.control-dynamics', robotics)

    def test_unknown_depth_fails_schema(self):
        self.data['coverage'][0]['depth'] = 5
        self.assertRejected('greater than the maximum')

    def test_assigned_reading_does_not_prove_implementation(self):
        evidence = next(e for e in self.data['evidence'] if e['kind'] == 'reading' and e['status'] == 'verified')
        evidence['maximum_supported_depth'] = 3
        self.assertRejected('L3 requires an applied assignment/project')

    def test_new_paper_revision_cannot_prove_historical_teaching(self):
        source = next(s for s in self.data['source'] if s['id'] == 'src.r2.cs329a-reading-memgpt')
        source['content_version_date'] = '2026-03-12'
        self.assertRejected('reading revision postdates')

    def test_research_review_subject_must_exist(self):
        self.data['research_review'][0]['subject_id'] = 'issue.missing'
        self.assertRejected('missing research_issue reference')

    def test_all_original_issues_have_recorded_rechecks(self):
        import json
        snapshot = Path(__file__).resolve().parents[1] / 'history/0.1.0/snapshot.json'
        original = json.loads(snapshot.read_text())
        expected = {i['id'] for i in original['research_issue']}
        actual = {r['subject_id'] for r in self.data['research_review'] if r['review_type'] == 'issue'}
        self.assertEqual(expected, actual)

    def test_all_anchor_courses_have_material_reviews(self):
        expected = {c['id'] for c in self.data['course']}
        actual = {r['subject_id'] for r in self.data['research_review'] if r['review_type'] == 'course'}
        self.assertEqual(expected, actual)

    def test_future_offerings_are_not_backfilled(self):
        future = {o['id'] for o in self.data['offering'] if o['offering_status'] == 'scheduled'}
        self.assertFalse(any(c['offering_id'] in future for c in self.data['coverage']))

    def test_learner_material_cannot_relabel_historical_evidence(self):
        module = self.data['module'][0]
        module['learner_guidance']['materials'][0]['offering_id'] = 'offering.stanford.cs224n.2027-winter'
        self.assertRejected('learner material needs verified evidence for the same offering')

    def test_unconfirmed_material_cannot_be_presented_as_verified(self):
        eid = self.data['module'][0]['learner_guidance']['materials'][0]['evidence_ids'][0]
        next(e for e in self.data['evidence'] if e['id'] == eid)['status'] = 'conflicted'
        self.assertRejected('learner material needs verified evidence')

    def test_material_cannot_borrow_an_unrelated_coverage_row(self):
        material = self.data['module'][0]['learner_guidance']['materials'][0]
        material['coverage_ids'] = ['coverage.0046']
        self.assertRejected('learner material coverage must match')

    def test_evidence_based_practice_needs_inspected_material_support(self):
        practice = self.data['module'][0]['learner_guidance']['practices'][0]
        practice['evidence_ids'] = []
        self.assertRejected('adapted practice needs evidence')

    def test_supplement_does_not_masquerade_as_an_original_assignment(self):
        practice = self.data['module'][0]['learner_guidance']['practices'][1]
        practice['evidence_ids'] = ['ev.cs193v.testing']
        self.assertRejected('proposed practice must keep evidence references')

    def test_module_order_cannot_put_harness_before_its_preparation(self):
        p = self.data['pathway'][0]
        p['module_ids'][2], p['module_ids'][3] = p['module_ids'][3], p['module_ids'][2]
        self.assertRejected('module prerequisites must appear earlier')

    def test_module_prerequisites_do_not_accept_a_feedback_cycle(self):
        self.data['module'][0]['learner_guidance']['prerequisite_module_ids'] = ['module.agent-capstone']
        self.assertRejected('Learner module prerequisite cycle')


if __name__ == '__main__':
    unittest.main()
