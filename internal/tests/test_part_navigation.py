"""Keep document moves from losing study routes or changing evidence links."""
import re
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from build_reports import outputs
from model import load_dataset, validate_links
from part_views import FILE_MOVES, PARTS, PATHWAY_PAGES, relocate_document, relocated_target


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
        curriculum = self.rendered['docs/CURRICULUM.md']
        for _, _, folder, _ in PARTS:
            path = f'docs/{folder}/README.md'
            self.assertIn(path, self.rendered)
            self.assertIn(f'({folder}/README.md)', curriculum)
            self.assertIn(f'({path})', readme)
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
                         ('docs/modalities/README.md', 'facet-mod-vision'))
        self.assertEqual(relocated_target('docs/TECHNOLOGY_CATALOG.md', 'facet-dom-robotics'),
                         ('docs/domains/README.md', 'facet-dom-robotics'))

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
            page = self.rendered[f'docs/{folder}/README.md']
            for facet in [f for f in self.data['facet'] if f['kind'] == kind]:
                anchor = 'facet-' + facet['id'].replace('.', '-')
                section = page.split(f'<a id="{anchor}"></a>', 1)[1].split('<a id=', 1)[0]
                linked = set(re.findall(r'TECHNOLOGY_CATALOG.md#(tech-[\w-]+)', section))
                allowed = {t['id'] for t in self.data['technology'] if facet['id'] in t[field]}
                allowed.update(facet['prerequisite_technology_ids'])
                self.assertEqual(linked, {tid.replace('.', '-') for tid in allowed})
                if not allowed:
                    self.assertIn('아직 제공하지 않는다', section)


if __name__ == '__main__':
    unittest.main()
