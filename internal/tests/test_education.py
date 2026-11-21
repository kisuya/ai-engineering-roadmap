"""Prevent course-depth leakage and unsupported learner attainment claims."""
import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from model import load_dataset, validate
from education_reports import education_outputs
from build_reports import table


class EducationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.seed = load_dataset()

    def setUp(self):
        self.data = copy.deepcopy(self.seed)
        self.module = next(m for m in self.data['module'] if m['id'] == 'module.f0-framing-verification')
        self.design = self.module['education_design']

    def assertRejected(self, phrase):
        errors = validate(self.data)
        self.assertTrue(any(phrase in error for error in errors), errors)

    def evidence_fixture(self):
        result = dict(id='test.learner-evidence', version=1, updated_at='2026-11-14',
                      learner_id='test.anonymous', module_id=self.module['id'],
                      lesson_variant_id='lesson.f0.adult', assessment_id='assess.independent',
                      competency_id='uc.verify-claims', proficiency_id='P2',
                      assessed_at='2026-11-14T10:00:00+09:00', assessor_id='test.assessor',
                      artifacts=[dict(uri='urn:test:artifact', sha256='1' * 64, description='Synthetic test fixture')],
                      rubric_scores=[dict(rubric_id='rubric.f0.verification', score=2,
                                          observation='Synthetic test observation', artifact_sha256s=['1' * 64])],
                      ai_use=dict(mode='synthetic_responses', disclosure='Test cards',
                                  independent_explanation=True, substantive_help=False),
                      decision='demonstrated', rationale='Test of a scoped behavior claim',
                      next_action='Test transfer later', status='recorded')
        self.data['learner_evidence'].append(result)
        return result

    def test_no_real_attainment_is_invented(self):
        self.assertEqual(self.data['learner_evidence'], [])

    def test_one_completion_task_for_each_target_level(self):
        role = next(p for p in self.data['pathway'] if p['id'] == 'pathway.applied-ai-ax')
        role['completion_by_level'][1]['proficiency_id'] = 'P2'
        self.assertRejected('completion criteria must cover each target level once')

    def test_planned_topic_cannot_become_confirmed_content(self):
        unit = next(u for u in self.data['content_unit'] if u['pending_coverage_ids'])
        unit['coverage_ids'].append(unit['pending_coverage_ids'].pop())
        self.assertRejected('planned or unconfirmed coverage cannot become confirmed content material')

    def test_content_material_must_match_its_technical_scope(self):
        unit = self.data['content_unit'][0]
        unrelated = next(c for c in self.data['coverage']
                         if c['technology_id'] not in unit['technology_ids'])
        unit['coverage_ids'].append(unrelated['id'])
        self.assertRejected('content coverage is outside its target technologies')

    def test_reused_content_cannot_link_another_pathways_module(self):
        unit = next(u for u in self.data['content_unit'] if u['id'] == 'content.pretraining')
        unit['placements'][0]['module_ids'].append('module.agent-entry')
        self.assertRejected('content module is outside the selected pathway')

    def test_existing_materials_are_preserved_when_grouped_as_content(self):
        published = {c['id'] for c in self.data['coverage']
                     if c['verification_status'] == 'evidence_supported'
                     and c['temporal_status'] == 'published'}
        pending = {c['id'] for c in self.data['coverage']} - published
        self.assertEqual({cid for u in self.data['content_unit'] for cid in u['coverage_ids']}, published)
        self.assertEqual({cid for u in self.data['content_unit'] for cid in u['pending_coverage_ids']}, pending)
        self.assertTrue(all(u['validation_status'] == 'not_piloted' for u in self.data['content_unit']))
        self.assertTrue(all(u['worked_example']['provenance'] == 'synthetic_design_example'
                            for u in self.data['content_unit'] if u['worked_example']))

    def test_f0_does_not_replace_two_equal_technical_foundations(self):
        self.assertEqual({a['id'] for a in self.data['area'] if a['kind'] == 'foundation'}, {'F1', 'F2'})
        self.assertEqual({a['id'] for a in self.data['area'] if a['kind'] == 'universal_foundation'}, {'F0'})

    def test_retired_learner_profile_cannot_enter_a_current_module(self):
        self.design['target_learner_profile_ids'].append('learner.middle-school')
        self.assertRejected('retired learner profile is outside the current scope')

    def test_technical_depth_is_not_a_learner_level(self):
        self.design['learner_targets'][0]['proficiency_id'] = 'L3'
        self.assertRejected('missing proficiency_level reference')

    def test_objective_must_connect_to_a_real_activity(self):
        self.design['objectives'][0]['activity_ids'].append('act.missing')
        self.assertRejected('objective needs an existing activity')

    def test_rubric_must_cover_the_assessed_objective(self):
        self.design['assessments'][3]['rubric_ids'] = ['rubric.f0.problem']
        self.assertRejected('assessment rubric does not cover its objective')

    def test_independent_case_must_be_new(self):
        lesson = self.design['lesson_variants'][0]
        lesson['independent_case'] = copy.deepcopy(lesson['practice_case'])
        self.assertRejected('independent and transfer cases must differ')

    def test_lesson_time_budget_is_consistent(self):
        self.design['lesson_variants'][0]['steps'][0]['minutes'] += 1
        self.assertRejected('planned lesson minutes')

    def test_scoped_behavior_evidence_can_be_recorded(self):
        self.evidence_fixture()
        self.assertEqual(validate(self.data), [])

    def test_one_p2_task_cannot_certify_p4(self):
        self.evidence_fixture()['proficiency_id'] = 'P4'
        self.assertRejected('outside the assessed target')

    def test_assisted_classwork_cannot_certify_attainment(self):
        self.evidence_fixture()['assessment_id'] = 'assess.formative'
        self.assertRejected('assisted classwork cannot certify')

    def test_independent_explanation_is_required(self):
        self.evidence_fixture()['ai_use']['independent_explanation'] = False
        self.assertRejected('independent explanation and passing observations')

    def test_observation_needs_its_actual_artifact(self):
        self.evidence_fixture()['rubric_scores'][0]['artifact_sha256s'] = ['2' * 64]
        self.assertRejected('supplied artifact hash')

    def test_workbook_keeps_instructor_answer_keys_separate(self):
        outputs = education_outputs(self.data, table)
        workbook = outputs['docs/learning/F0_PROBLEM_SOLVING.md']
        instructor = outputs['internal/INSTRUCTOR_GUIDE.md']
        for answer in self.design['instructor_answer_keys']:
            self.assertNotIn(answer['worked_example'], workbook)
            self.assertIn(answer['worked_example'], instructor)


if __name__ == '__main__':
    unittest.main()
