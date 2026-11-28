import tempfile
import unittest
from pathlib import Path

from find_adjacent_form_shifts import candidates, load_morphology


class AdjacentFormShiftTest(unittest.TestCase):
    def test_detection_and_boundaries(self):
        verses = [{'surah': 2, 'ayah': n, 'text_ar': 'لفظ مثال كتاب'} for n in (77, 78, 79)] + [{'surah': 3, 'ayah': 1, 'text_ar': 'لفظ مثال كتاب'}]
        verb = lambda word, root, person, aspect: {'word': word, 'root': root, 'person': person, 'aspect': aspect}
        morphology = {
            (2, 77): [verb(2, 'Elm', '3MP', 'IMPF'), verb(5, 'Elm', '3MS', 'IMPF')],
            (2, 78): [verb(4, 'Elm', '3MP', 'IMPF')],
            (2, 79): [verb(1, 'Elm', '3MP', 'IMPF')],
            (3, 1): [verb(1, 'Elm', '3MS', 'IMPF')],
        }
        counts = {key: 10 for key in morphology}
        found = candidates(verses, morphology, set(), counts)
        self.assertEqual([(x['ayah1'], x['ayah2']) for x in found], [('2:77', '2:78')])
        self.assertEqual(found[0]['matches'][0]['ayah1_word'], 5)
        self.assertEqual(found[0]['review_state'], 'needs-human-review')
        self.assertEqual(found[0]['priority_score'], 2)
        self.assertFalse(found[0]['priority_signals']['boundary_within_five'])
        self.assertEqual(candidates(verses, morphology, {((2, 77), (2, 78))}, counts), [])
        with self.assertRaises(ValueError):
            candidates(verses[:-1], morphology, set(), counts)

    def test_scoring_orders_without_dropping_common_roots(self):
        verses = [{'surah': 1, 'ayah': n, 'text_ar': text} for n, text in
                  [(1, 'لفظ مثال كتاب'), (2, 'لفظ مثال كتاب'), (3, 'مختلف فقط')]]
        verb = lambda root, person: {'word': 1, 'root': root, 'person': person, 'aspect': 'PERF'}
        morphology = {(1, 1): [verb('ktb', '1P')],
                      (1, 2): [verb('ktb', '3MP'), verb('qwl', '3MP')],
                      (1, 3): [verb('qwl', '3MS')]}
        results = candidates(verses, morphology, set(), {key: 1 for key in morphology})
        self.assertEqual([x['ayah1'] for x in results], ['1:1', '1:2'])
        self.assertEqual([x['priority_score'] for x in results], [3, 0])
        self.assertTrue(results[1]['priority_signals']['only_common_roots'])
        self.assertEqual(results[1]['review_state'], 'needs-human-review')

    def test_parser_and_aspect_change(self):
        rows = ('LOCATION\tFORM\tTAG\tFEATURES\n'
                '(1:1:1:1)\tx\tV\tSTEM|POS:V|PERF|ROOT:ktb|3MS\n'
                '(1:2:1:1)\ty\tV\tSTEM|POS:V|IMPF|ROOT:ktb|3MS\n')
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'morphology.txt'
            path.write_text(rows)
            data, counts = load_morphology(path)
            result = candidates([{'surah': 1, 'ayah': 1, 'text_ar': 'لفظ'}, {'surah': 1, 'ayah': 2, 'text_ar': 'لفظ'}], data, set(), counts)
            self.assertEqual(result[0]['matches'][0]['ayah1_features'], {'aspect': 'PERF'})
            path.write_text(rows + '(1:1:1:1)\tx\tV\tSTEM|ROOT:ktb|3MS\n')
            with self.assertRaises(ValueError):
                load_morphology(path)


if __name__ == '__main__':
    unittest.main()
