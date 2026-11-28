import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from find_adjacent_wording import find_candidates


class AdjacentWordingTest(unittest.TestCase):
    def test_opening_ending_and_exclusions(self):
        q = [
            {'surah': 1, 'ayah': 1, 'text_ar': 'الف باء جيم دال نهاية'},
            {'surah': 1, 'ayah': 2, 'text_ar': 'الف باء جيم دال مختلف'},
            {'surah': 1, 'ayah': 3, 'text_ar': 'واحد اثنان جيم دال مختلف'},
            {'surah': 2, 'ayah': 1, 'text_ar': 'واحد اثنان جيم دال مختلف'},
        ]
        leads = find_candidates(q, set())
        self.assertEqual({(x['ayah1'], x['ayah2']) for x in leads}, {('1:1', '1:2'), ('1:2', '1:3')})
        self.assertTrue(all(x['review_state'] == 'needs-human-review' for x in leads))
        self.assertEqual(len(find_candidates(q, {((1, 1), (1, 2))})), 1)

    def test_cli_will_not_overwrite_review_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            quran = root / 'quran.json'
            pairs = root / 'pairs.json'
            output = root / 'review.json'
            quran.write_text(json.dumps([
                {'surah': 1, 'ayah': 1, 'text_ar': 'الف باء جيم دال'},
                {'surah': 1, 'ayah': 2, 'text_ar': 'الف باء جيم دال'},
            ], ensure_ascii=False))
            pairs.write_text('[]')
            output.write_text('do not overwrite')
            script = Path(__file__).with_name('find_adjacent_wording.py')
            run = subprocess.run([sys.executable, str(script), '--quran', str(quran),
                                  '--pairs', str(pairs), '--output', str(output)],
                                 capture_output=True)
            self.assertNotEqual(run.returncode, 0)
            self.assertEqual(output.read_text(), 'do not overwrite')

    def test_short_verses_and_invalid_order(self):
        q = [{'surah': 1, 'ayah': 1, 'text_ar': 'الف باء'},
             {'surah': 1, 'ayah': 2, 'text_ar': 'الف باء'},
             {'surah': 1, 'ayah': 3, 'text_ar': 'الف باء جيم دال'}]
        self.assertEqual(find_candidates(q, set()), [])
        with self.assertRaises(ValueError):
            find_candidates(q[::-1], set())


if __name__ == '__main__':
    unittest.main()
