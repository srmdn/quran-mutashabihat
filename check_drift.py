#!/usr/bin/python3
"""Check that curated dataset pairs and a HifzLink seed stay in sync.

Two rules, both keyed on canonical pair keys only. Notes, categories and review
state are intentionally ignored: live production values are authoritative and
review flags are runtime properties.

1. Repo to repo: the curated keys in this dataset must equal the application seed.
2. Optional snapshot: every row with source='manual' in a HifzLink SQLite
   snapshot must be present as curated here.

Usage:
    check_drift.py --seed /path/to/hifzlink/data/relations.seed.json
    check_drift.py --seed /path/to/seed.json --sqlite /path/to/relations.db

Writes nothing and exits non-zero when a rule fails.
"""
import argparse
import json
import sqlite3
import sys
from pathlib import Path


def canonical(first, second):
    def position(ref):
        surah, ayah = ref.split(':')
        return int(surah), int(ayah)
    return tuple(sorted((first, second), key=position))


def dataset_curated(path):
    data = json.loads(Path(path).read_text())
    items = data if isinstance(data, list) else data.get('pairs', [])
    return {canonical(item['ayah1'], item['ayah2'])
            for item in items if item.get('status') == 'curated'}


def seed_keys(path):
    data = json.loads(Path(path).read_text())
    return {canonical(item['ayah1'], item['ayah2']) for item in data}


def manual_rows(path):
    connection = sqlite3.connect(f'file:{path}?mode=ro', uri=True)
    try:
        rows = connection.execute(
            'select ayah1_surah, ayah1_ayah, ayah2_surah, ayah2_ayah '
            "from relations where source='manual'").fetchall()
    finally:
        connection.close()
    return {canonical(f'{a}:{b}', f'{c}:{d}') for a, b, c, d in rows}


def report(label, missing, extra):
    if not missing and not extra:
        print(f'ok: {label}')
        return True
    if missing:
        print(f'{label}: missing from dataset ({len(missing)}):')
        for first, second in sorted(missing)[:20]:
            print(f'  {first} - {second}')
    if extra:
        print(f'{label}: only in dataset ({len(extra)}):')
        for first, second in sorted(extra)[:20]:
            print(f'  {first} - {second}')
    return False


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--pairs', default='pairs.json')
    parser.add_argument('--seed', required=True)
    parser.add_argument('--sqlite', default='')
    args = parser.parse_args()

    curated = dataset_curated(args.pairs)
    seed = seed_keys(args.seed)
    ok = report('curated vs seed', seed - curated, curated - seed)

    if args.sqlite:
        manual = manual_rows(args.sqlite)
        ok = report('manual live rows vs curated', manual - curated, set()) and ok

    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
