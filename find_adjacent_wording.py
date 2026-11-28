#!/usr/bin/env python3
"""Find adjacent-verse opening or ending wording leads for individual review."""
import argparse
import json
from difflib import SequenceMatcher
from pathlib import Path

from find_candidates import tokenize

WINDOW_WORDS = 4
THRESHOLD = 0.70


def find_candidates(quran, excluded):
    refs = [(int(v['surah']), int(v['ayah'])) for v in quran]
    if len(refs) != len(set(refs)) or refs != sorted(refs):
        raise ValueError('Quran references must be unique and in canonical order')
    output = []
    for left, right, a, b in zip(quran, quran[1:], refs, refs[1:]):
        if a[0] != b[0] or b[1] != a[1] + 1 or (a, b) in excluded:
            continue
        words1, words2 = tokenize(left['text_ar']), tokenize(right['text_ar'])
        if min(len(words1), len(words2)) < WINDOW_WORDS:
            continue
        prefix = SequenceMatcher(None, ' '.join(words1[:WINDOW_WORDS]),
                                 ' '.join(words2[:WINDOW_WORDS])).ratio()
        suffix = SequenceMatcher(None, ' '.join(words1[-WINDOW_WORDS:]),
                                 ' '.join(words2[-WINDOW_WORDS:])).ratio()
        if max(prefix, suffix) < THRESHOLD:
            continue
        output.append({'ayah1': f'{a[0]}:{a[1]}', 'ayah2': f'{b[0]}:{b[1]}',
                       'type': 'adjacent_wording', 'review_state': 'needs-human-review',
                       'signals': {'opening_similarity': round(prefix, 4),
                                   'ending_similarity': round(suffix, 4)}})
    output.sort(key=lambda c: (-max(c['signals'].values()),
                               tuple(map(int, c['ayah1'].split(':')))))
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--quran', type=Path, required=True, help='HifzLink quran.json')
    parser.add_argument('--pairs', type=Path, default=Path('pairs.json'))
    parser.add_argument('--production-relations', type=Path,
                        help='optional private HifzLink relations export; pair keys only')
    parser.add_argument('--output', type=Path, required=True, help='new local review file; never overwrites')
    args = parser.parse_args()
    quran = json.loads(args.quran.read_text(encoding='utf-8'))
    known_refs = {(int(v['surah']), int(v['ayah'])) for v in quran}
    excluded = set()

    def exclude(a, b):
        a, b = tuple(map(int, a.split(':'))), tuple(map(int, b.split(':')))
        if a not in known_refs or b not in known_refs or a == b:
            raise ValueError('excluded pair contains an invalid reference')
        excluded.add(tuple(sorted((a, b))))

    for pair in json.loads(args.pairs.read_text(encoding='utf-8')):
        exclude(pair['ayah1'], pair['ayah2'])
    if args.production_relations:
        snapshot = json.loads(args.production_relations.read_text(encoding='utf-8'))
        if snapshot.get('workload') != 'hifzlink' or not isinstance(snapshot.get('records'), list):
            raise ValueError('not a HifzLink relations export')
        for row in snapshot['records']:
            exclude(f"{row['ayah1_surah']}:{row['ayah1_ayah']}",
                    f"{row['ayah2_surah']}:{row['ayah2_ayah']}")
    result = find_candidates(quran, excluded)
    with args.output.open('x', encoding='utf-8') as out:
        json.dump({'notice': 'Research leads only; human review required. Do not bulk accept.',
                   'signal_version': 'adjacent-wording-v1', 'candidates': result},
                  out, ensure_ascii=False, indent=2)
        out.write('\n')
    print(f'Wrote {len(result)} review leads to {args.output}')


if __name__ == '__main__':
    main()
