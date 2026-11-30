# Main results: baseline vs ontology v2, study50 (SCRUM-22, SCRUM-23)

Written by `scripts/main_results.py` from committed files; every number below is read from the file named with it.

## Main results

Percentages on the 50 study50 questions, with the bootstrap 95% intervals from `scripts/score.py` (1,000 resamples, seed 694). EM and F1 compare with the gold answer only; the alias columns are the official 2WikiMultiHopQA v1.1 scores. The paired rows give ontology v2 minus baseline, in percentage points, with a bootstrap 95% interval over questions (`scripts/compare_paired.py`).

Sources: `docs/results/baseline-study50-scores.json`, `docs/results/ontology-v2-study50-scores.json`, `docs/results/paired-ontology-v2-vs-baseline-study50.json`.

| Group | n | Condition | EM | EM (aliases) | F1 | F1 (aliases) | Retrieval recall |
|---|---|---|---|---|---|---|---|
| overall | 50 | baseline | 36.0 [24.0, 48.0] | 42.0 [30.0, 56.0] | 47.8 [35.6, 59.9] | 51.2 [38.3, 63.9] | 94.5 [90.5, 98.0] |
| overall | 50 | ontology v2 | 38.0 [24.0, 52.0] | 42.0 [28.0, 56.0] | 48.1 [34.5, 61.4] | 52.1 [39.1, 65.1] | 91.0 [85.0, 96.0] |
| overall | 50 | paired difference | +2.0 [-8.0, +14.0] | 0.0 [-12.0, +12.0] | +0.3 [-11.4, +11.9] | +0.9 [-11.3, +12.6] | -3.5 [-9.0, +1.0] |
| inference | 13 | baseline | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 23.3 [6.8, 39.5] | 23.7 [6.8, 40.5] | 100.0 [100.0, 100.0] |
| inference | 13 | ontology v2 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 28.4 [13.7, 43.8] | 28.8 [13.7, 44.5] | 100.0 [100.0, 100.0] |
| inference | 13 | paired difference | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | +5.1 [-7.7, +20.5] | +5.1 [-7.7, +20.5] | 0.0 [0.0, 0.0] |
| compositional | 13 | baseline | 15.4 [0.0, 38.5] | 38.5 [15.4, 69.2] | 32.3 [11.8, 55.6] | 45.1 [21.0, 71.0] | 100.0 [100.0, 100.0] |
| compositional | 13 | ontology v2 | 15.4 [0.0, 38.5] | 30.8 [7.7, 53.8] | 25.6 [5.1, 48.7] | 40.8 [15.4, 63.8] | 84.6 [65.4, 100.0] |
| compositional | 13 | paired difference | 0.0 [-30.8, +30.8] | -7.7 [-38.5, +23.1] | -6.6 [-34.6, +15.4] | -4.3 [-34.6, +22.1] | -15.4 [-34.6, 0.0] |
| comparison | 12 | baseline | 66.7 [41.7, 91.7] | 66.7 [41.7, 91.7] | 66.7 [41.7, 91.7] | 66.7 [41.7, 91.7] | 100.0 [100.0, 100.0] |
| comparison | 12 | ontology v2 | 75.0 [50.0, 91.7] | 75.0 [50.0, 91.7] | 75.0 [50.0, 91.7] | 75.0 [50.0, 91.7] | 100.0 [100.0, 100.0] |
| comparison | 12 | paired difference | +8.3 [-16.7, +33.3] | +8.3 [-16.7, +33.3] | +8.3 [-16.7, +33.3] | +8.3 [-16.7, +33.3] | 0.0 [0.0, 0.0] |
| bridge_comparison | 12 | baseline | 66.7 [41.7, 91.7] | 66.7 [41.7, 91.7] | 72.2 [47.2, 91.7] | 72.2 [47.2, 91.7] | 77.1 [66.7, 87.5] |
| bridge_comparison | 12 | ontology v2 | 66.7 [41.7, 91.7] | 66.7 [41.7, 91.7] | 66.7 [41.7, 91.7] | 66.7 [41.7, 91.7] | 79.2 [66.7, 89.6] |
| bridge_comparison | 12 | paired difference | 0.0 [-25.0, +25.0] | 0.0 [-25.0, +25.0] | -5.6 [-33.3, +19.4] | -5.6 [-33.3, +19.4] | +2.1 [-4.2, +8.3] |

### Paired outcomes

Per question, right means a score of 1. The McNemar test is exact and two-sided, on the questions where exactly one condition is right.

| Group | n | Right by | Both right | baseline only | ontology v2 only | Both wrong | McNemar exact p |
|---|---|---|---|---|---|---|---|
| overall | 50 | EM | 14 | 4 | 5 | 27 | 1 |
| overall | 50 | EM (aliases) | 16 | 5 | 5 | 24 | 1 |
| inference | 13 | EM | 0 | 0 | 0 | 13 | 1 |
| inference | 13 | EM (aliases) | 0 | 0 | 0 | 13 | 1 |
| compositional | 13 | EM | 0 | 2 | 2 | 9 | 1 |
| compositional | 13 | EM (aliases) | 2 | 3 | 2 | 6 | 1 |
| comparison | 12 | EM | 7 | 1 | 2 | 2 | 1 |
| comparison | 12 | EM (aliases) | 7 | 1 | 2 | 2 | 1 |
| bridge_comparison | 12 | EM | 7 | 1 | 1 | 3 | 1 |
| bridge_comparison | 12 | EM (aliases) | 7 | 1 | 1 | 3 | 1 |

Without `8ecf15540bdb11eba7f7acde48001122` (n = 49): EM with aliases, both right 16, baseline only 4, ontology v2 only 5, both wrong 24, McNemar p 1; difference +2.0 [-10.2, +12.2].

Overall, the conditions disagree on 10 of 50 questions (5 baseline only, 5 ontology v2 only). The EM-with-aliases difference is 0.0 [-12.0, +12.0] percentage points and the exact McNemar p is 1. These numbers do not show that either condition answers better on this subset; a difference of the observed size is within what one run on 50 questions can produce.

## What the numbers support and do not support

- **Answer accuracy.** EM with aliases 42.0 (baseline) and 42.0 (ontology v2): a paired difference of 0.0 [-12.0, +12.0] points, McNemar p 1, 5 vs 5 questions right in only one condition. Without question(s) `8ecf15540bdb11eba7f7acde48001122` (n = 49): +2.0 [-10.2, +12.2] points, McNemar p 1. The numbers do not show that the ontology changed answer accuracy in either direction; they also do not show that it had no effect, since an interval this wide is consistent with a sizable gain or loss.
- **Per question type.** Every per-type interval for EM and F1 with aliases includes zero, so no type shows a difference; with 12 to 13 questions per type the intervals are wide.
- **Retrieval.** Recall of gold paragraphs: 94.5 (baseline) and 91.0 (ontology v2), difference -3.5 [-9.0, +1.0]. The interval includes zero, so a retrieval loss is not shown. Types with lower recall under ontology v2: compositional -15.4 [-34.6, 0.0].
- **Inference questions.** baseline answered 0 and ontology v2 0 of 13 right, with every gold paragraph retrieved in both conditions (F1 with aliases difference +5.1 [-7.7, +20.5]). The ontology did not make any of them answerable. See the next section.
- **Graph structure.** The two graphs differ: entity-type conformance 586 / 2145 (27.3%) vs 2240 / 2344 (95.6%); relation conformance 105 / 1689 (6.2%) vs 1507 / 1893 (79.6%) (baseline vs ontology v2). This describes one graph per condition and is not a sampling estimate. Together with the answer results above, the numbers do not show that the more ontology-conformant graph led to better answers.

## Inference questions

All 13 inference questions. Right is EM with aliases.

| # | Question ID | Gold | baseline | ontology v2 | Right (baseline / ontology v2) | Gold retrieved (baseline / ontology v2) |
|---|---|---|---|---|---|---|
| 1 | `c8c5f3ee0baf11ebab90acde48001122` | Uliana of Tver | unknown | Alexandra of Lithuania | 0 / 0 | all / all |
| 2 | `36a3fe2a0baf11ebab90acde48001122` | Richard Burke, 2nd Earl of Clanricarde | Ulick Burke, 3rd Earl of Clanricarde | Ulick Burke, 3rd Earl of Clanricarde | 0 / 0 | all / all |
| 3 | `48137be00baf11ebab90acde48001122` | Abdul Qadir Najmuddin | unknown | unknown | 0 / 0 | all / all |
| 4 | `21ec1e0e0baf11ebab90acde48001122` | Henrietta Maria of France | unknown | unknown | 0 / 0 | all / all |
| 5 | `fcd1f6ba0baf11ebab90acde48001122` | Patrick Lyon, 3rd Earl of Strathmore and Kinghorne | John Lyon, 4th Earl of Strathmore and Kinghorne | John Lyon, 4th Earl of Strathmore and Kinghorne | 0 / 0 | all / all |
| 6 | `9d570e6e0baf11ebab90acde48001122` | Hatshepsut | Thutmose II | Thutmose II | 0 / 0 | all / all |
| 7 | `be0a16240baf11ebab90acde48001122` | Princess Mary of Great Britain | Princess Caroline of Nassau-Usingen | Princess Caroline of Nassau-Usingen | 0 / 0 | all / all |
| 8 | `8eb5dfe20bb011ebab90acde48001122` | Alessandro Ruspoli, 7th Prince of Cerveteri | Francesco Ruspoli, 8th Prince of Cerveteri | unknown | 0 / 0 | all / all |
| 9 | `9fdd38980baf11ebab90acde48001122` | Troilo I de' Rossi | Alessandro Vitelli | unknown | 0 / 0 | all / all |
| 10 | `67d898240bb011ebab90acde48001122` | Isabelle of Luxembourg | unknown | Mary of Artois | 0 / 0 | all / all |
| 11 | `6c80bc4e0bb011ebab90acde48001122` | Margaret Montgomerie | unknown | Anne Livingstone | 0 / 0 | all / all |
| 12 | `52599bce0bb011ebab90acde48001122` | Charles, Duke of Lower Lorraine | unknown | Gerberga of Lower Lorraine | 0 / 0 | all / all |
| 13 | `e9dc3da00bae11ebab90acde48001122` | Hürrem Sultan | Nurbu Sultan | Nurbaniu Sultan | 0 / 0 | all / all |

baseline: 0 of 13 right. ontology v2: 0 of 13 right.

## Graph structure

From `docs/results/graph-metrics-study50.md` (`scripts/graph_metrics.py`, rules in its docstring). The baseline prompt never showed the ontology, so its conformance only measures how close LightRAG's default names are to the ontology's.

| Measure | baseline | ontology v2 |
|---|---|---|
| Entities | 2145 | 2344 |
| Relations | 1689 | 1893 |
| Entity-type conformance | 586 / 2145 (27.3%) | 2240 / 2344 (95.6%) |
| Relation conformance | 105 / 1689 (6.2%) | 1507 / 1893 (79.6%) |
| Relations with comma-joined keywords | 751 | 54 |
| Date relations, by label | 0 | 135 |
| Date relations, edges with a date-named entity at either end | 25 | 121 |
| Entities named as a relation label | 4 | 4 |
| Duplicate rate | (121 - 60) / 2145 (2.8%) | (148 - 73) / 2344 (3.2%) |

## Cost

From the run manifests `docs/results/baseline-study50-manifest.json` and `docs/results/ontology-v2-study50-manifest.json`. Wall-clock for a completed index session is its recorded `indexing_wall_s`; for an interrupted session it is its end time minus its start time. Token counts are Ollama-reported.

| Measure | baseline | ontology v2 |
|---|---|---|
| Index sessions | 2 | 4 |
| Index wall-clock, all sessions | 24,872.1 s (6.9 h) | 26,997.4 s (7.5 h) |
| Seconds per paragraph, all sessions | 58.2 | 63.2 |
| Seconds per paragraph, completed session | 60.0 (278 paragraphs) | 59.5 (232 paragraphs) |
| Index LLM tokens, prompt + completion | 525,646 + 157,887 (1 session(s) not recorded) | 1,981,341 + 242,213 |
| Index LLM calls | 278 | 426 |
| Index embedding tokens | 126,785 | 181,669 |
| Paragraphs processed | 427 of 427 | 426 of 427 |
| Query wall-clock | 11,486.2 s (3.2 h) | 10,364.8 s (2.9 h) |
| Query seconds per question | 229.7 | 207.3 |
| Query LLM tokens, prompt + completion | 744,610 + 1,954 | 675,055 + 1,949 |
| Query LLM calls | 100 | 100 |

## Provenance

| | baseline | ontology v2 |
|---|---|---|
| Index commit | `2b358d2` | `2bc6cf1` |
| Query commit | `fca12d5` (dirty) | `2bc6cf1` |
| Shared config sha256 (query) | `0462fab880d2…` | `0462fab880d2…` |
| Query seed, LLM cache | 694, off | 694, off |
| Results sha256 | `2b01ce8b86f7…` | `5497bc5eed90…` |
| Query on an incomplete index | no | yes |
| Answer-normalization fallback rows | 0 | 1 |

## Answer normalization fallback

The query stores the model's raw answer and a normalized one (`normalize_answer` in `scripts/run_condition.py`), and scores the normalized one. The rows the rule changed, beyond stripping whitespace, are listed in each query manifest. Both answers are shown exactly, as JSON strings, and both are scored against the gold answer and its aliases.

- **baseline:** 0 row(s) changed.
- **ontology v2:** 1 row(s) changed.

| Condition | # | Question | Gold | Raw answer | Normalized answer | EM (aliases), raw / normalized | F1 (aliases), raw / normalized |
|---|---|---|---|---|---|---|---|
| ontology v2 | 44 | Which film has the director who died later, Jára Cimrman Lying, Sleeping or Mr. Ace? (`8474fb5e08a811ebbd7fac1f6bf848b6`) | Jára Cimrman Lying, Sleeping | `"Mr. Ace"` | `"Mr"` | 0 / 0 | 0.00 / 0.00 |

The normalization changed the score of 0 of these 1 row(s).

**Known bug in the fallback rule.** The rule keeps the first sentence and ends a sentence at a period, whitespace and a capital letter, so an abbreviation such as Mr., St. or Dr. is read as a sentence end: the ontology v2 answer "Mr. Ace" (question 44) was cut to "Mr". `normalize_answer` was not changed for this study, so the scores above use the rule as it ran.

## Failure cases

Selected by the rule in `scripts/main_results.py` (two per question type where not both conditions are right, disagreements first, plus every question with a gold paragraph that failed in an index). "Gold retrieved" is the share of the question's gold paragraphs among the retrieved paragraphs. Reasons follow the rules in the script docstring; hand-written ones are from `docs/results/failure-notes-study50.json`.

| # | Type | Question | Gold | baseline answer | ontology v2 answer | Gold retrieved (baseline / ontology v2) | Likely reason, baseline | Likely reason, ontology v2 |
|---|---|---|---|---|---|---|---|---|
| 1 | inference | Who is the maternal grandmother of Siemowit V Of Masovia? (`c8c5f3ee0baf11ebab90acde48001122`) | Uliana of Tver | unknown | Alexandra of Lithuania | all / all | answer generation (gold retrieved, answer entity in the graph) | answer generation (gold retrieved, answer entity in the graph) |
| 2 | inference | Who is Richard Burke, 4Th Earl Of Clanricarde's paternal grandfather? (`36a3fe2a0baf11ebab90acde48001122`) | Richard Burke, 2nd Earl of Clanricarde | Ulick Burke, 3rd Earl of Clanricarde | Ulick Burke, 3rd Earl of Clanricarde | all / all | answer generation (gold retrieved, answer entity in the graph) | answer generation (gold retrieved, answer entity in the graph) |
| 3 | compositional | What is the date of death of Francis I Rákóczi's wife? (`8abaaafe0bdc11eba7f7acde48001122`) | 18 February 1703 | 18 February 1703 | unknown | all / all | right | answer generation (analyst's judgement: both gold paragraphs were retrieved and state the date; neither graph has an entity for 18 February 1703, yet the baseline answered correctly from the same paragraphs, so the missing entity does not explain the answer "unknown") |
| 4 | compositional | Where did Lucy Torres Gomez's husband graduate from? (`05155b180bde11eba7f7acde48001122`) | University of Perpetual Help System DALTA | University of the Philippines Open University | University of Perpetual Help System DALTA | all / all | answer generation (gold retrieved, answer entity in the graph) | right |
| 5 | comparison | Which film came out first, The Path Of Torment or Find A Place To Die? (`787f51ac097311ebbdb0ac1f6bf848b6`) | Find A Place To Die | Find a Place to Die | The Path of Torment | all / all | right | answer generation (gold retrieved, answer entity in the graph) |
| 6 | comparison | Which film was released earlier, The Apocalypse Code or Just Imagine? (`77119398087411ebbd67ac1f6bf848b6`) | Just Imagine | The Apocalypse Code | Just Imagine | all / all | answer generation (gold retrieved, answer entity in the graph) | right |
| 7 | bridge_comparison | Which film has the director who is older than the other, Airheads or Return To Cabin By The Lake?  (`90c8793c087411ebbd67ac1f6bf848b6`) | Return To Cabin By The Lake | Return to Cabin by the Lake | unknown | 0.75 / 0.50 | right | retrieval (gold paragraph not retrieved) |
| 8 | bridge_comparison | Which film has the director who was born first, Los Hijos De Fierro or A Pistol For Ringo? (`e82674bd089311ebbd75ac1f6bf848b6`) | A Pistol For Ringo | Los Hijos de Fierro | A Pistol for Ringo | all / all | answer generation (gold retrieved, answer entity in the graph) | right |
| 9 | compositional | Where was the husband of Emmanuelle Seigner born? (`8ecf15540bdb11eba7f7acde48001122`) | Paris | Paris | Poland | all / 0.50 | right | retrieval (gold paragraph failed in the index) |

`8ecf15540bdb11eba7f7acde48001122`: a gold paragraph failed in the ontology v2 index; see `docs/results/ontology-v2-study50-index.md`.

## Limitations

- **50 questions.** Each type has 13 (inference), 13 (compositional), 12 (comparison), 12 (bridge_comparison) questions, so the per-type intervals are wide.
- **One query run per condition.** Each condition was queried once, with seed 694; repeats (SCRUM-35) were not done, so run-to-run variation is not measured.
- **A local 7B model.** Extraction and answers both use `qwen2.5:7b-instruct` through Ollama; a larger model could change both conditions.
- **The ontology was revised once after the smoke run.** v2 adds the Date type after the smoke10 comparison (`docs/results/ontology-v2-vs-v1-smoke10.md`), so the ontology was tuned on 10 of these 50 questions.
- **1 paragraph(s) failed in the ontology index:** `p_9e1f6f5827ff743f` (426 of 427 processed). See `docs/results/ontology-v2-study50-index.md` and the failure cases above.
- **The duplicate-entity metric has low precision.** Hand-checked precision was 8/20 (40.0%) on the smoke10 graphs (`docs/results/duplicate-sample-smoke10.md`), so the duplicate rates in the structure table count flagged entities, not confirmed duplicates.
- **The baseline query ran from a dirty working tree** (commit `fca12d5`), as its manifest records.

## Follow-up work

- Fix the abbreviation bug in `normalize_answer` (`scripts/run_condition.py`), then re-normalize both study50 runs with `python scripts/run_condition.py renormalize` (no model calls) and re-score them.
