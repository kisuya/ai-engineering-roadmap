"""Course navigation must preserve offering, participation and publication boundaries."""
import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from build_reports import outputs
from course_views import offering_anchor, published_track_courses, syllabus_url, prerequisite_text
from model import indexed, load_dataset
from learner_reports import TRACK_DOCUMENTS


class CourseNavigationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = load_dataset()
        cls.rendered = outputs(cls.data)

    def test_every_reviewed_offering_has_one_shared_guide_and_keeps_its_term(self):
        guide = self.rendered['docs/courses/README.md']
        track_details = '\n'.join(self.rendered['docs/' + path] for path in TRACK_DOCUMENTS.values())
        for course in self.data['course']:
            oid = course['latest_reviewed_offering_id']
            self.assertEqual(guide.count(f'id="{offering_anchor(oid)}"'), 1)
            self.assertIn('../courses/README.md#' + offering_anchor(oid), track_details)
        for offering in self.data['offering']:
            if offering['materials_status'] == 'not_reviewed':
                self.assertNotIn(offering_anchor(offering['id']), guide)
        offerings = indexed(self.data, 'offering')
        self.assertIn('/archive/cs/cs224n/cs224n.1264/', syllabus_url(
            self.data, offerings['offering.stanford.cs224n.2026-winter']))
        self.assertTrue(syllabus_url(self.data, offerings['offering.stanford.cs224v.2026-autumn']).endswith('/schedule.html'))

    def test_pending_or_other_track_claims_do_not_add_a_course_to_the_track(self):
        data = copy.deepcopy(self.data)
        oid = 'offering.stanford.mse203.2026-autumn'
        self.assertIn(oid, {o['id'] for o, _ in published_track_courses(data, 'T4')})
        for row in data['coverage']:
            if row['offering_id'] == oid and row['technology_id'] == 'tech.llm-api':
                row['verification_status'] = 'planned'
                row['temporal_status'] = 'planned'
        self.assertNotIn(oid, {o['id'] for o, _ in published_track_courses(data, 'T4')})
        self.assertIn(oid, {o['id'] for o, _ in published_track_courses(data, 'T6')})

    def test_guide_keeps_optional_conditional_and_pending_material_separate(self):
        guide = self.rendered['docs/courses/README.md']
        def section(oid):
            return guide.split(f'<a id="{offering_anchor(oid)}"></a>', 1)[1].split('<a id=', 1)[0]
        cs336 = section('offering.stanford.cs336.2026-spring')
        self.assertIn('L3 구현 요구, 선택', cs336)
        self.assertIn('entirely optional', cs336)
        mse203 = section('offering.stanford.mse203.2026-autumn')
        self.assertIn('L3 구현 요구, 조건부 또는 면제 가능', mse203)
        cs224v = section('offering.stanford.cs224v.2026-autumn')
        published, pending = cs224v.split('### 공개 예정이거나 내용을 더 확인해야 하는 자료', 1)
        self.assertNotIn('#tech-agent-memory)', published)
        self.assertIn('#tech-agent-memory)', pending)
        self.assertIn('과제 2개', section('offering.stanford.cs329z.2026-autumn'))
        self.assertIn('과제 3개로 기재', section('offering.stanford.cs329z.2026-autumn'))

    def test_recommended_background_is_not_presented_as_a_required_alternative(self):
        offerings = indexed(self.data, 'offering')
        cs224n = prerequisite_text(offerings['offering.stanford.cs224n.2026-winter'])
        self.assertIn('권장: ML background', cs224n)
        self.assertIn('다음 중 하나:', prerequisite_text(offerings['offering.stanford.cs329z.2026-autumn']))


if __name__ == '__main__':
    unittest.main()
