# Adjacent-form priority pilot

This is a provisional, non-blinded review of 25 candidates, not curated Quran data. The sample uses positions floor(i × 978 / 24), i=0…24, in the original 979-candidate canonical-order output from corpus v0.4 and the dataset at commit 1b85066. Labels describe a reviewer’s impression of memorization relevance, not established mistakes or human scholarly approval. No production export was used.

Input SHA-256: corpus `a1d12923815341face765083805d2148ed2d9f5cc3f7d6665219d887675d8c46`, HifzLink Quran JSON `ff6bc034f6eae88766c91f80f477c53412ae5034935b6b7214022b83b7bd650e`, and pairs JSON `3fda1e3d40737e530ba0d091d819b77f3e64f125e5bdcad558fed30d2dfd6100`.

The score was designed after these labels were first seen. Re-review recorded the reasons below; it was not blind. Therefore the comparison is illustrative and is not independent evidence of precision or recall. Sample scores were sorted descending with canonical-order ties, matching the full list. The original and ranked generators produce the same 979 pair keys.

Within this sample, the first 10 in canonical order contain **3** previously labeled promising; the first 10 ordered by the proposed score contain **5**. Large score ties and sampling by Quran position limit the comparison; neither figure estimates precision in the full dataset.

| Pair | Initial sample position | Score | Full ranked position | Review | Reason |
|---|---:|---:|---:|---|---|
| 2:8–2:9 | 1 | 0 | 358 | promising | Change in believers/faith form occurs in consecutive verses; check possible continuation confusion. |
| 2:143–2:144 | 2 | 2 | 23 | low | Several common forms occur across long verses in different contexts. |
| 2:281–2:282 | 3 | 2 | 47 | low | The related form occurs far inside a very long following verse; the boundary wording differs. |
| 4:29–4:30 | 4 | -1 | 720 | uncertain | Common forms and similar closing construction need closer comparison. |
| 4:170–4:171 | 5 | 1 | 206 | low | The common verb forms occur in distinct constructions. |
| 6:4–6:5 | 6 | 0 | 422 | promising | Related forms of coming have visibly similar wording; examine possible interchange. |
| 6:157–6:158 | 7 | 1 | 217 | low | Common verbs occur in different constructions of long verses. |
| 7:145–7:146 | 8 | 0 | 453 | low | Different verb forms occur in distinct clauses and contexts. |
| 9:34–9:35 | 9 | 0 | 464 | promising | Forms of storing wealth recur across the passage; check recitation risk. |
| 10:70–10:71 | 10 | -1 | 777 | low | Common forms appear in unrelated portions of successive passages. |
| 11:78–11:79 | 11 | -1 | 792 | uncertain | Speaker changes between consecutive statements; similarity alone does not establish a slip. |
| 12:78–12:79 | 12 | 2 | 128 | promising | The dialogue repeats related forms of taking; compare the two clauses. |
| 16:27–16:28 | 13 | 1 | 259 | promising | Related forms occur within a change in speaker; examine whether wording can be confused. |
| 18:21–18:22 | 14 | 0 | 540 | uncertain | Repeated speech and knowing forms appear, but the long contexts differ. |
| 20:46–20:47 | 15 | -1 | 853 | low | The speech-verb match is part of an ordinary instruction sequence. |
| 23:84–23:85 | 16 | -1 | 873 | low | The speech-verb match primarily marks question and response. |
| 26:74–26:75 | 17 | -1 | 892 | low | The speech-verb shift primarily marks a change of speaker. |
| 28:38–28:39 | 18 | 0 | 590 | promising | Related forms of thinking occur across the passage; check for meaningful wording collision. |
| 29:50–29:51 | 19 | 0 | 605 | promising | Related passive and active forms of sending down occur in a question and response. |
| 34:29–34:30 | 20 | -1 | 925 | low | The speech-verb shift primarily marks question and response. |
| 39:38–39:39 | 21 | -1 | 946 | low | Common speech forms occur in separate clauses. |
| 42:13–42:14 | 22 | 2 | 172 | promising | Related forms of division occur in successive verses; compare their wording. |
| 50:41–50:42 | 23 | 0 | 663 | uncertain | Related hearing forms accompany a repeated time word, but use different verb patterns. |
| 65:2–65:3 | 24 | 2 | 184 | low | The related common verb forms occur in different clauses. |
| 109:4–109:5 | 25 | 1 | 357 | promising | Short parallel verses change person and verb form; compare the repeated structure. |

Next, evaluate on a new seeded, stratified sample with the score hidden from the reviewer. Record the exact wording and hypothesized slip for promising pairs, and inspect non-detected adjacent pairs separately to investigate missed cases.
