"""Syllabus study items keep curriculum order separate from evidence depth."""
import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from build_reports import outputs
from education_model import validate_education
from learner_reports import TRACK_DOCUMENTS
from model import indexed, load_dataset


class StudyStepTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = load_dataset()
        cls.rendered = outputs(cls.data)

    def errors(self, data):
        return validate_education(data, {k: indexed(data, k) for k in data if isinstance(data[k], list)})

    def test_entrance_lists_tracks_and_detail_keeps_all_study_topics(self):
        entrance = self.rendered['README.md']
        self.assertNotIn('Step ', entrance)
        self.assertNotIn('#topic-', entrance)
        self.assertNotIn('#study-', entrance)
        for path in TRACK_DOCUMENTS.values():
            self.assertIn('(docs/' + path + ')', entrance)
        for step in self.data['study_step']:
            if step['area_id'] not in TRACK_DOCUMENTS:
                continue
            visible = self.rendered['docs/' + TRACK_DOCUMENTS[step['area_id']]].split('<details>', 1)[0]
            for topic in step['topics']:
                anchor = topic['id'].replace('.', '-')
                self.assertIn(topic['name'], visible)
                self.assertIn(f'id="{anchor}"', visible)
            if step['area_id'] == 'T4':
                self.assertNotIn('### Step ', visible)
            else:
                self.assertIn('Step ' + str(step['order']) + '. ' + step['name'], visible)

    def test_future_syllabus_topics_cannot_be_relabelled_as_available(self):
        data = copy.deepcopy(self.data)
        ref = next(r for step in data['study_step'] for topic in step['topics'] for r in topic['source_refs']
                   if r['scheduled_for'] and r['scheduled_for'] > data['metadata']['as_of'])
        ref['availability'] = 'listed'
        self.assertTrue(any('future syllabus topic must remain scheduled' in e for e in self.errors(data)))

    def test_syllabus_reference_cannot_leak_into_another_offering_or_use_catalog_identity(self):
        data = copy.deepcopy(self.data)
        data['study_step'][0]['topics'][0]['source_refs'][0]['offering_id'] = 'offering.stanford.cs224n.2027-winter'
        self.assertTrue(any('syllabus reference must match' in e for e in self.errors(data)))
        data = copy.deepcopy(self.data)
        data['study_step'][0]['topics'][0]['source_refs'][0]['evidence_id'] = 'ev.catalog.cs224n'
        self.assertTrue(any('course identity or reading lists alone' in e for e in self.errors(data)))

    def test_order_is_local_to_a_field_and_topic_ids_are_unique(self):
        data = copy.deepcopy(self.data)
        data['study_step'][1]['order'] = data['study_step'][0]['order']
        self.assertTrue(any('order must be unique and contiguous' in e for e in self.errors(data)))
        data = copy.deepcopy(self.data)
        data['study_step'][1]['topics'][0]['id'] = data['study_step'][0]['topics'][0]['id']
        self.assertTrue(any('duplicate study topic ID' in e for e in self.errors(data)))


if __name__ == '__main__':
    unittest.main()
