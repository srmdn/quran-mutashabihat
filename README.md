# quran-mutashabihat

A curated dataset of mutashabihat (similar or repeated) Quran verse pairs. It
helps huffaz distinguish verses that are easy to confuse during recitation.

For reuse, select entries with `status: "curated"`; those entries are available
under CC BY 4.0. See [LICENSE](LICENSE) for scope, attribution, and third-party
sources. The file also contains pending and dropped entries; the entire file
is not a list of accepted pairs.

## Format

All pairs are stored in `pairs.json` as a flat array:

```json
[
  {
    "ayah1": "2:255",
    "ayah2": "20:111",
    "category": "lafzi",
    "note": "Both contain 'al-Hayy al-Qayyum' as divine attributes; the phrase appears identically in both verses.",
    "status": "curated"
  }
]
```

### Fields

| Field | Type | Description |
|-------|------|-------------|
| `ayah1` | `"surah:ayah"` | First verse reference (lower absolute number) |
| `ayah2` | `"surah:ayah"` | Second verse reference (higher absolute number) |
| `category` | string | Similarity type (see below); empty when the live relation has no category |
| `note` | string | Human-readable explanation of how the verses differ; may be empty when live has no note |
| `status` | `"curated"`, `"pending"`, or `"dropped"` | `curated` = accepted relation; for pairs in HifzLink production, category and note mirror live exactly, including blanks; `pending` = baseline or live candidate awaiting review; `dropped` = reviewed and rejected (note explains why) |

### Categories

| Value | Meaning |
|-------|---------|
| `lafzi` | Word-for-word identical phrases in both verses |
| `word_swap` | Same structure but one or more words differ |
| `addition_omission` | One verse has a word or phrase the other lacks |
| `ending_variation` | Verses differ primarily in their ending word or phrase |
| `order_change` | The same words or phrases appear in a different order |
| `pronoun_shift` | The verses differ primarily in their pronouns |
| `adjacent_form_shift` | Related verb forms change across consecutive verses; manually verified |
| `structural` | Similar grammatical or rhetorical structure |

These are dataset labels, including historical classifications. The app's
current `lafzi` guidance refers to complete verses with identical or nearly
identical wording; a shared phrase alone does not meet that definition. Existing
dataset labels have not all been reclassified against that guidance.

Pairs are canonical: `ayah1` always has a lower absolute Quran position than `ayah2`.

## Dataset stats

- **Curated**: 290 pairs (accepted relations, matching live values)
- **Pending**: 1,359 pairs (baseline or live candidates awaiting review)
- **Dropped**: 15 pairs (reviewed and rejected)
- **Total**: 1,664 pairs

## Data sources

Curated pairs are original work, written and reviewed for [hifzlink](https://github.com/srmdn/hifzlink).

Pending pairs are derived from:

> Waqar Akram, *Quran Mutashabihat Data*
> https://github.com/Waqar144/Quran_Mutashabihat_Data

Multi-verse block entries from that dataset are excluded. This dataset contains
single-verse pairs only. Waqar publishes the source data under [CC0 1.0](https://github.com/Waqar144/Quran_Mutashabihat_Data/blob/master/LICENSE)
and appreciates attribution. We credit Waqar Akram and his source project here.
See [LICENSE](LICENSE) for the scope of each notice; the source license does not
by itself establish a license for every note or other contribution in this repo.

## Usage

Select the curated entries when using the accepted HifzLink dataset. `pending`
entries are review leads; `dropped` entries were reviewed and rejected. Neither
status should be presented as an accepted pair.

```js
const pairs = require('./pairs.json');
const curated = pairs.filter(p => p.status === 'curated');
```

For curated data, give appropriate credit to HifzLink contributors, link to the
[dataset](https://github.com/srmdn/quran-mutashabihat) and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/),
and indicate changes. For example: “Quran Mutashabihat dataset by HifzLink
contributors, CC BY 4.0” with links to the dataset and license. Preserve any
other applicable notices; see [LICENSE](LICENSE) for component-specific terms.

The HifzLink application catalog is broader than this curated subset and can
include automatically identified relations accepted in batches. `pairs.json`
and the app seed are not an exact download of the entire active app catalog.
See the [HifzLink repository](https://github.com/srmdn/hifzlink) for its source.

## Drift check

`check_drift.py` compares the curated keys in this dataset with the HifzLink
application seed, and optionally with a HifzLink SQLite snapshot:

```sh
python3 check_drift.py --seed /path/to/hifzlink/data/relations.seed.json
python3 check_drift.py --seed /path/to/hifzlink/data/relations.seed.json \
  --sqlite /path/to/relations.db
```

The snapshot rule requires every live row with `source='manual'` to exist here as
`curated`. Notes, categories, and review flags are ignored on purpose. Run it
after any admin curation session; accepted pairs belong in `pairs.json` the same
day.

## Maintenance Scripts

`build.py` rebuilds `pairs.json` from a Quran JSON file, `waqar_raw.json`, and a
HifzLink `relations.seed.json` file.

```bash
QURAN_JSON=/path/to/quran.json \
SEED_JSON=/path/to/relations.seed.json \
python3 build.py
```

`find_candidates.py` generates `candidates.json` from the Quran JSON file and
excludes pairs already present in `pairs.json`. Each result is labeled
`Auto-suggested` and `needs-human-review`. Its `type` identifies the matching
signal (`verbatim`, `jaccard`, or both). `suggested_category` is provisional
and uses simple token-sequence heuristics to distinguish exact wording,
additions or omissions, word swaps, changed endings, word order, and broader
structural matches. Only normalized verse-for-verse identity is marked strong;
all other categories are tentative. `category_suggestion_confidence` and
`category_suggestion_basis` explain each guess. These suggestions
do not change any pair's status or category in `pairs.json`. Optionally set
`PRODUCTION_RELATIONS_JSON` to a private HifzLink relations export; the tool
uses its verse-pair keys only to exclude live pairs and never copies export
metadata into `candidates.json`. `review_priority` ranks shared phrases of at
least eight words or Jaccard matches of at least 0.8 as high, phrases of at
least six words or Jaccard matches of at least 0.7 as medium, and the rest as
exploratory. These are search priorities only, not acceptance decisions.
Generated `candidates.json` is a local review artifact. HifzLink's versioned
`data/curation_candidates.json` is a compact copy used to initialize the
private admin review queue. Candidates still pending in that queue are outside
the public catalog. An administrator may also accept candidates in batches;
batch acceptance does not mean each pair has been individually reviewed.

To prepare the app's compact review file after generating candidates:

```bash
python3 export_hifzlink_candidates.py candidates.json /path/to/hifzlink/data/curation_candidates.json
```

```bash
QURAN_JSON=/path/to/quran.json python3 find_candidates.py
```

## License

See [LICENSE](LICENSE) for the CC BY 4.0 terms applying to curated data and
for source-specific licensing and attribution. The statement does not assign
a blanket license to every file or to every entry in `pairs.json`.

## Refining automatic runtime labels

`refine_hifzlink_curation.py` plans changes against a local curation snapshot,
preserves all human decisions, and applies the reviewed plan to an explicit local
copy with a backup and stale-state guard. Plans include private review notes and
must stay outside Git. Use `plan --help`, `apply --help`, and `export --help`.

Build the analyzer from the matching HifzLink feature revision with
`go build -o /tmp/hifzlink-analyze ./scripts/analyze_curation`. The analyzer owns
the `wording-v2` rules, shared with the application; inspect the analyzer source
and tests for thresholds, priority, highlights, and limitations. Use `export` to refine
compact candidate suggestions before importing them. The earlier candidate
detector output alone is not the final label assignment.

This workflow does not change `pairs.json` or overwrite curated production values.
A production update requires a fresh snapshot and separate explicit approval.

## Adjacent verb-form review leads

`find_adjacent_form_shifts.py` produces a **separate local review file** for
consecutive verses in the same surah. It looks for annotated verbs with the
same root and different person/gender/number or aspect features. The output
records verse references, word positions, Buckwalter roots, and only the
contrasting features. Same-root differences do not establish a memorization
risk: a reviewer must check the Arabic, context, and usefulness of each pair.
Coverage is limited to annotated verbs and available features; it does not
infer roots, pronoun changes in other parts of speech, or visual similarity.

The input is the original, unmodified [Quranic Arabic Corpus morphology v0.4](https://corpus.quran.com/download/),
Copyright © 2011 Kais Dukes, GNU General Public License, subject to its
included terms of use. The corpus builds on Tanzil Quran Text (Uthmani v1.0.2),
Copyright © 2008–2009 Tanzil.info, CC BY-ND 3.0. Obtain the corpus separately,
retain its copyright block and do not commit or modify it. See
[the corpus documentation](https://corpus.quran.com/documentation/) for its
annotation and limitations. Output attributes the corpus. Review any license
requirements before distributing generated material.

```bash
python3 find_adjacent_form_shifts.py \
  --quran /path/to/hifzlink/data/quran.json \
  --corpus /path/to/quranic-corpus-morphology-0.4.txt \
  --output /tmp/adjacent-review.json
```

Results are ordered by a transparent exploratory priority score, not confidence:
+2 when at least three distinct normalized whole-verse words match, +1 when any
matched corpus verb falls in the last five corpus words of the first verse and
first five of the second, and −1 when all matching roots are `qwl` or `kwn`.
Signals are shown alongside the score, ties use canonical reference order, and
no lead is removed by ranking. Normalized overlap can reward common words or
long verses; word positions are corpus positions, not validated app highlight
indices. This is not a measured probability of error.

The command excludes all statuses in `pairs.json`. Optionally pass
`--production-relations /path/to/private-export.json` to exclude current live
pair keys without copying their metadata. A snapshot may be stale: check a
fresh authorized snapshot before later import or live work. It refuses to
replace an existing output and validates the corpus and Quran verse coverage.
Its object-shaped output is intentionally incompatible with the ordinary
candidate exporter and startup importer. It must not be bulk accepted or
copied into `data/curation_candidates.json`; acceptance remains an individual
human curation decision. Neither the existing candidate list nor `pairs.json`
is regenerated by this command.

## Adjacent opening and ending review leads

`find_adjacent_wording.py` is a separate exploratory generator for consecutive
verses in one surah. It compares the first four and last four normalized words
using character similarity; either window meeting 0.70 yields a lead. Both
ratios are shown to help a reviewer inspect the result. These values measure
surface similarity only, not the probability of a memorization mistake.
Verse text and vocalization are never changed.

```bash
python3 find_adjacent_wording.py \
  --quran /path/to/hifzlink/data/quran.json \
  --output /tmp/adjacent-wording-review.json
```

This initial signal skips verses shorter than four normalized words, can miss
reordered or more distant similarities, and can flag coincidental common
wording. It excludes all statuses in `pairs.json`; optionally pass
`--production-relations /path/to/private-export.json` to exclude the keys in a
fresh authorized HifzLink relations export. The output may overlap the separate
verb-form detector. Review actual Arabic and memorization relevance individually;
never auto-accept or copy the output into the application's candidate import.
The object-shaped review file is incompatible with the ordinary exporter and
will not overwrite an existing file. It does not modify `pairs.json`, the app
seed, live relations or the existing review queue.
