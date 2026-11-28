#!/usr/bin/env python3
"""Find adjacent-verse verb inflection leads from Quranic Arabic Corpus v0.4.

This produces a separate human-review file, never the app's bulk review queue.
"""
import argparse
import json
import re
from collections import defaultdict
from pathlib import Path

from find_candidates import tokenize

LOCATION = re.compile(r'^\((\d+):(\d+):(\d+):(\d+)\)$')
PERSON = re.compile(r'^[123](?:M|F)?[SDP]$')
ASPECTS = {'PERF', 'IMPF', 'IMPV'}


def load_morphology(path):
    verses = defaultdict(list)
    seen = set()
    word_counts = defaultdict(int)
    with path.open(encoding='utf-8') as source:
        for line_number, line in enumerate(source, 1):
            if not line.strip() or line.startswith('#') or line.startswith('LOCATION\t'):
                continue
            columns = line.rstrip('\r\n').split('\t')
            if len(columns) != 4 or not (match := LOCATION.fullmatch(columns[0])):
                raise ValueError(f'invalid corpus row {line_number}')
            surah, ayah, word, segment = map(int, match.groups())
            location = (surah, ayah, word, segment)
            if min(location) < 1 or location in seen:
                raise ValueError(f'invalid or duplicate corpus location at row {line_number}')
            seen.add(location)
            ref = (surah, ayah)
            word_counts[ref] = max(word_counts[ref], word)
            verses[ref]  # Include verses even when they have no annotated verb.
            features = columns[3].split('|')
            if columns[2] != 'V' or 'STEM' not in features:
                continue
            roots = [f[5:] for f in features if f.startswith('ROOT:') and f[5:]]
            person = [f for f in features if PERSON.fullmatch(f)]
            aspect = [f for f in features if f in ASPECTS]
            if len(roots) != 1 or len(person) > 1 or len(aspect) > 1:
                raise ValueError(f'invalid verb annotation at row {line_number}')
            verses[ref].append({'word': word, 'root': roots[0],
                                'person': person[0] if person else None,
                                'aspect': aspect[0] if aspect else None})
    if not seen:
        raise ValueError('empty corpus')
    return verses, word_counts


def candidates(quran, morphology, excluded, word_counts):
    refs = [(int(v['surah']), int(v['ayah'])) for v in quran]
    if len(refs) != len(set(refs)) or refs != sorted(refs) or set(refs) != set(morphology) or set(refs) != set(word_counts):
        raise ValueError('Quran and corpus verse references do not match')
    texts = {(int(v['surah']), int(v['ayah'])): v['text_ar'] for v in quran}
    output = []
    for left, right in zip(refs, refs[1:]):
        if left[0] != right[0] or right[1] != left[1] + 1 or (left, right) in excluded:
            continue
        matches = []
        for a in morphology[left]:
            for b in morphology[right]:
                if a['root'] != b['root']:
                    continue
                changes = [key for key in ('person', 'aspect')
                           if a[key] and b[key] and a[key] != b[key]]
                if changes:
                    matches.append({'root_buckwalter': a['root'],
                                    'ayah1_word': a['word'], 'ayah2_word': b['word'],
                                    'ayah1_features': {k: a[k] for k in changes},
                                    'ayah2_features': {k: b[k] for k in changes}})
        if matches:
            # Signals are search priorities, not a likelihood or acceptance decision.
            shared = set(tokenize(texts[left])) & set(tokenize(texts[right]))
            boundary = any(m['ayah1_word'] > word_counts[left] - 5 and m['ayah2_word'] <= 5 for m in matches)
            common_only = all(m['root_buckwalter'] in ('qwl', 'kwn') for m in matches)
            signals = {'shared_normalized_words': len(shared), 'boundary_within_five': boundary,
                       'only_common_roots': common_only}
            score = (2 if len(shared) >= 3 else 0) + int(boundary) - int(common_only)
            output.append({'ayah1': f'{left[0]}:{left[1]}', 'ayah2': f'{right[0]}:{right[1]}',
                           'type': 'adjacent_form_shift', 'review_state': 'needs-human-review',
                           'suggested_category': 'adjacent_form_shift', 'matches': matches,
                           'priority_score': score, 'priority_signals': signals})
    output.sort(key=lambda c: (-c['priority_score'], tuple(map(int, c['ayah1'].split(':'))),
                               tuple(map(int, c['ayah2'].split(':')))))
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--quran', type=Path, required=True, help='HifzLink quran.json')
    parser.add_argument('--corpus', type=Path, required=True, help='Quranic Arabic Corpus morphology v0.4 TSV')
    parser.add_argument('--pairs', type=Path, default=Path('pairs.json'))
    parser.add_argument('--production-relations', type=Path, help='optional private HifzLink relations export; keys only')
    parser.add_argument('--output', type=Path, required=True, help='new local review file; never overwrites')
    args = parser.parse_args()
    quran = json.loads(args.quran.read_text(encoding='utf-8'))
    morphology, word_counts = load_morphology(args.corpus)
    excluded = set()
    known_refs = {(int(v['surah']), int(v['ayah'])) for v in quran}
    def add_pair(a, b):
        a, b = tuple(map(int, a.split(':'))), tuple(map(int, b.split(':')))
        if a not in known_refs or b not in known_refs or a == b:
            raise ValueError('excluded pair contains an invalid reference')
        excluded.add(tuple(sorted((a, b))))
    for pair in json.loads(args.pairs.read_text(encoding='utf-8')):
        add_pair(pair['ayah1'], pair['ayah2'])
    if args.production_relations:
        snapshot = json.loads(args.production_relations.read_text(encoding='utf-8'))
        if snapshot.get('workload') != 'hifzlink' or not isinstance(snapshot.get('records'), list):
            raise ValueError('not a HifzLink relations export')
        for row in snapshot['records']:
            add_pair(f"{row['ayah1_surah']}:{row['ayah1_ayah']}",
                     f"{row['ayah2_surah']}:{row['ayah2_ayah']}")
    result = candidates(quran, morphology, excluded, word_counts)
    with args.output.open('x', encoding='utf-8') as out:
        json.dump({'source': 'Quranic Arabic Corpus morphology v0.4, Kais Dukes (2011), https://corpus.quran.com/',
                   'notice': 'Research leads only; human review required. Do not bulk accept.',
                   'priority_version': 'adjacent-priority-v1',
                   'candidates': result}, out, ensure_ascii=False, indent=2)
        out.write('\n')
    print(f'Wrote {len(result)} review leads to {args.output}')


if __name__ == '__main__':
    main()
