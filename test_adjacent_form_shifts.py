import tempfile
import unittest
from pathlib import Path

from find_adjacent_form_shifts import candidates, load_morphology


class AdjacentFormShiftTest(unittest.TestCase):
    def test_detection_and_boundaries(self):
        verses = [{'surah': 2, 'ayah': n} for n in (77, 78, 79)] + [{'surah': 3, 'ayah': 1}]
        verb = lambda word, root, person, aspect: {'word': word, 'root': root, 'person': person, 'aspect': aspect}
        morphology = {
            (2, 77): [verb(2, 'Elm', '3MP', 'IMPF'), verb(5, 'Elm', '3MS', 'IMPF')],
            (2, 78): [verb(4, 'Elm', '3MP', 'IMPF')],
            (2, 79): [verb(1, 'Elm', '3MP', 'IMPF')],
            (3, 1): [verb(1, 'Elm', '3MS', 'IMPF')],
        }
        found = candidates(verses, morphology, set())
        self.assertEqual([(x['ayah1'], x['ayah2']) for x in found], [('2:77', '2:78')])
        self.assertEqual(found[0]['matches'][0]['ayah1_word'], 5)
        self.assertEqual(found[0]['review_state'], 'needs-human-review')
        self.assertEqual(candidates(verses, morphology, {((2, 77), (2, 78))}), [])
        with self.assertRaises(ValueError):
            candidates(verses[:-1], morphology, set())

    def test_parser_and_aspect_change(self):
        rows = ('LOCATION\tFORM\tTAG\tFEATURES\n'
                '(1:1:1:1)\tx\tV\tSTEM|POS:V|PERF|ROOT:ktb|3MS\n'
                '(1:2:1:1)\ty\tV\tSTEM|POS:V|IMPF|ROOT:ktb|3MS\n')
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'morphology.txt'
            path.write_text(rows)
            data = load_morphology(path)
            result = candidates([{'surah': 1, 'ayah': 1}, {'surah': 1, 'ayah': 2}], data, set())
            self.assertEqual(result[0]['matches'][0]['ayah1_features'], {'aspect': 'PERF'})
            path.write_text(rows + '(1:1:1:1)\tx\tV\tSTEM|ROOT:ktb|3MS\n')
            with self.assertRaises(ValueError):
                load_morphology(path)


if __name__ == '__main__':
    unittest.main()
