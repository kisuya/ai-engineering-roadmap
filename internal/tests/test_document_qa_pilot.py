"""Rehearse the learner's start and the instructor's completion with the published commands."""
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory


class DocumentPilotTests(unittest.TestCase):
    def test_guided_failure_and_completed_cases(self):
        root = Path(__file__).resolve().parents[2]
        with TemporaryDirectory() as directory:
            lab = Path(directory) / 'document_qa'
            shutil.copytree(root / 'docs/pathways/labs/document_qa', lab,
                            ignore=shutil.ignore_patterns('__pycache__'))

            def check(*args, expected=0):
                result = subprocess.run([sys.executable, '-B', 'check.py', *args], cwd=lab,
                                        capture_output=True, text=True)
                self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
                return result.stdout

            self.assertIn('ranked G01 PASS', check('practice', '--case', 'G01'))
            self.assertIn('ranked G02 FAIL', check('practice', '--case', 'G02', expected=1))
            self.assertIn('ranked N01 FAIL', check('independent', expected=1))
            shutil.copyfile(root / 'internal/references/f2_t4_pilot_solution.py', lab / 'document_qa.py')
            comparison = check('practice', '--compare')
            self.assertIn('first G03 FAIL', comparison)
            self.assertIn('ranked G03 PASS', comparison)
            self.assertEqual(comparison.count('ranked '), 5)
            self.assertEqual(check('independent', '--compare').count('ranked '), 5)
            self.assertEqual(check('transfer').count(' PASS'), 4)

            # The instructor changes the documents after the learner's first submission.
            unseen = {
                'documents': [
                    {'id': 'NEW-2', 'tags': ['보관'], 'text': '이전 기한', 'active': False},
                    {'id': 'NEW-8', 'tags': ['보관'], 'text': '새 기한', 'active': True},
                ],
                'cases': [{
                    'id': 'fresh', 'question': '보관', 'expect': {
                        'status': 'ok', 'answer': '새 기한', 'evidence_ids': ['NEW-8'],
                        'calls': [['NEW-8']],
                    },
                }],
            }
            (lab / 'transfer.json').write_text(json.dumps(unseen), encoding='utf-8')
            self.assertEqual(check('transfer', '--compare').count(' PASS'), 2)
