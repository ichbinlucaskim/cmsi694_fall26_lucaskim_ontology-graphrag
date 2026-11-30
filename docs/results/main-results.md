# Main results: baseline vs ontology v2, study50 (SCRUM-22, SCRUM-23)

Written by `scripts/main_results.py` from committed files; every number below is read from the file named with it. Lines starting with PENDING mark parts whose input does not exist yet.

## Main results

Percentages on the 50 study50 questions, with the bootstrap 95% intervals from `scripts/score.py` (1,000 resamples, seed 694). EM and F1 compare with the gold answer only; the alias columns are the official 2WikiMultiHopQA v1.1 scores. The paired rows give ontology v2 minus baseline, in percentage points, with a bootstrap 95% interval over questions (`scripts/compare_paired.py`).

Sources: `docs/results/baseline-study50-scores.json`, `docs/results/ontology-v2-study50-scores.json`, `docs/results/paired-ontology-v2-vs-baseline-study50.json`.

| Group | n | Condition | EM | EM (aliases) | F1 | F1 (aliases) | Retrieval recall |
|---|---|---|---|---|---|---|---|
| overall | 50 | baseline | 36.0 [24.0, 48.0] | 42.0 [30.0, 56.0] | 47.8 [35.6, 59.9] | 51.2 [38.3, 63.9] | 94.5 [90.5, 98.0] |
| overall | 50 | ontology v2 | PENDING | PENDING | PENDING | PENDING | PENDING |
| overall | 50 | paired difference | PENDING | PENDING | PENDING | PENDING | PENDING |
| inference | 13 | baseline | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 23.3 [6.8, 39.5] | 23.7 [6.8, 40.5] | 100.0 [100.0, 100.0] |
| inference | 13 | ontology v2 | PENDING | PENDING | PENDING | PENDING | PENDING |
| inference | 13 | paired difference | PENDING | PENDING | PENDING | PENDING | PENDING |
| compositional | 13 | baseline | 15.4 [0.0, 38.5] | 38.5 [15.4, 69.2] | 32.3 [11.8, 55.6] | 45.1 [21.0, 71.0] | 100.0 [100.0, 100.0] |
| compositional | 13 | ontology v2 | PENDING | PENDING | PENDING | PENDING | PENDING |
| compositional | 13 | paired difference | PENDING | PENDING | PENDING | PENDING | PENDING |
| comparison | 12 | baseline | 66.7 [41.7, 91.7] | 66.7 [41.7, 91.7] | 66.7 [41.7, 91.7] | 66.7 [41.7, 91.7] | 100.0 [100.0, 100.0] |
| comparison | 12 | ontology v2 | PENDING | PENDING | PENDING | PENDING | PENDING |
| comparison | 12 | paired difference | PENDING | PENDING | PENDING | PENDING | PENDING |
| bridge_comparison | 12 | baseline | 66.7 [41.7, 91.7] | 66.7 [41.7, 91.7] | 72.2 [47.2, 91.7] | 72.2 [47.2, 91.7] | 77.1 [66.7, 87.5] |
| bridge_comparison | 12 | ontology v2 | PENDING | PENDING | PENDING | PENDING | PENDING |
| bridge_comparison | 12 | paired difference | PENDING | PENDING | PENDING | PENDING | PENDING |

### Paired outcomes

Per question, right means a score of 1. The McNemar test is exact and two-sided, on the questions where exactly one condition is right.

PENDING: run scripts/compare_paired.py to write `docs/results/paired-ontology-v2-vs-baseline-study50.json`.

## Inference questions

All 13 inference questions. Right is EM with aliases.

| # | Question ID | Gold | baseline | ontology v2 | Right (baseline / ontology v2) | Gold retrieved (baseline / ontology v2) |
|---|---|---|---|---|---|---|
| 1 | `c8c5f3ee0baf11ebab90acde48001122` | Uliana of Tver | unknown | PENDING | 0 / PENDING | all / PENDING |
| 2 | `36a3fe2a0baf11ebab90acde48001122` | Richard Burke, 2nd Earl of Clanricarde | Ulick Burke, 3rd Earl of Clanricarde | PENDING | 0 / PENDING | all / PENDING |
| 3 | `48137be00baf11ebab90acde48001122` | Abdul Qadir Najmuddin | unknown | PENDING | 0 / PENDING | all / PENDING |
| 4 | `21ec1e0e0baf11ebab90acde48001122` | Henrietta Maria of France | unknown | PENDING | 0 / PENDING | all / PENDING |
| 5 | `fcd1f6ba0baf11ebab90acde48001122` | Patrick Lyon, 3rd Earl of Strathmore and Kinghorne | John Lyon, 4th Earl of Strathmore and Kinghorne | PENDING | 0 / PENDING | all / PENDING |
| 6 | `9d570e6e0baf11ebab90acde48001122` | Hatshepsut | Thutmose II | PENDING | 0 / PENDING | all / PENDING |
| 7 | `be0a16240baf11ebab90acde48001122` | Princess Mary of Great Britain | Princess Caroline of Nassau-Usingen | PENDING | 0 / PENDING | all / PENDING |
| 8 | `8eb5dfe20bb011ebab90acde48001122` | Alessandro Ruspoli, 7th Prince of Cerveteri | Francesco Ruspoli, 8th Prince of Cerveteri | PENDING | 0 / PENDING | all / PENDING |
| 9 | `9fdd38980baf11ebab90acde48001122` | Troilo I de' Rossi | Alessandro Vitelli | PENDING | 0 / PENDING | all / PENDING |
| 10 | `67d898240bb011ebab90acde48001122` | Isabelle of Luxembourg | unknown | PENDING | 0 / PENDING | all / PENDING |
| 11 | `6c80bc4e0bb011ebab90acde48001122` | Margaret Montgomerie | unknown | PENDING | 0 / PENDING | all / PENDING |
| 12 | `52599bce0bb011ebab90acde48001122` | Charles, Duke of Lower Lorraine | unknown | PENDING | 0 / PENDING | all / PENDING |
| 13 | `e9dc3da00bae11ebab90acde48001122` | Hürrem Sultan | Nurbu Sultan | PENDING | 0 / PENDING | all / PENDING |

baseline: 0 of 13 right. PENDING: ontology v2 not scored yet.

## Graph structure

PENDING: `docs/results/graph-metrics-study50.md` (SCRUM-34) is not on this branch yet.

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
| Results sha256 | `2b01ce8b86f7…` | PENDING |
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

## Failure cases

Selected by the rule in `scripts/main_results.py` (two per question type where not both conditions are right, disagreements first, plus every question with a gold paragraph that failed in an index). "Gold retrieved" is the share of the question's gold paragraphs among the retrieved paragraphs. Reasons follow the rules in the script docstring.

PENDING: provisional selection from the baseline alone; ontology v2 answers not scored yet.

| # | Type | Question | Gold | baseline answer | ontology v2 answer | Gold retrieved (baseline / ontology v2) | Likely reason, baseline | Likely reason, ontology v2 |
|---|---|---|---|---|---|---|---|---|
| 1 | inference | Who is the maternal grandmother of Siemowit V Of Masovia? (`c8c5f3ee0baf11ebab90acde48001122`) | Uliana of Tver | unknown | PENDING | all / PENDING | answer generation (gold retrieved, answer entity in the graph) | PENDING |
| 2 | inference | Who is Richard Burke, 4Th Earl Of Clanricarde's paternal grandfather? (`36a3fe2a0baf11ebab90acde48001122`) | Richard Burke, 2nd Earl of Clanricarde | Ulick Burke, 3rd Earl of Clanricarde | PENDING | all / PENDING | answer generation (gold retrieved, answer entity in the graph) | PENDING |
| 3 | compositional | Where did Thep Kasattri's father die? (`d4ae7b5e0bdc11eba7f7acde48001122`) | Ayutthaya | unknown | PENDING | all / PENDING | extraction (answer entity not in the graph) | PENDING |
| 4 | compositional | What is the place of birth of the performer of song Pluto (Song)? (`e61479860bda11eba7f7acde48001122`) | Reykjavík | Kingston | PENDING | all / PENDING | answer generation (gold retrieved, answer entity in the graph) | PENDING |
| 5 | comparison | Are both movies, Naked Tango and Algiers (Film), from the same country? (`f998c58c091b11ebbdaeac1f6bf848b6`) | yes | no | PENDING | all / PENDING | PENDING: extraction or answer generation; decide by hand | PENDING |
| 6 | comparison | Which film was released earlier, The Apocalypse Code or Just Imagine? (`77119398087411ebbd67ac1f6bf848b6`) | Just Imagine | The Apocalypse Code | PENDING | all / PENDING | answer generation (gold retrieved, answer entity in the graph) | PENDING |
| 7 | bridge_comparison | Which film has the director who was born first, Los Hijos De Fierro or A Pistol For Ringo? (`e82674bd089311ebbd75ac1f6bf848b6`) | A Pistol For Ringo | Los Hijos de Fierro | PENDING | all / PENDING | answer generation (gold retrieved, answer entity in the graph) | PENDING |
| 8 | bridge_comparison | Which film has the director who is older than the other, A Man Of Mayfair or First Love Unlimited?  (`711cc23a088011ebbd6cac1f6bf848b6`) | A Man Of Mayfair | unknown | PENDING | 0.50 / PENDING | retrieval (gold paragraph not retrieved) | PENDING |
| 9 | compositional | Where was the husband of Emmanuelle Seigner born? (`8ecf15540bdb11eba7f7acde48001122`) | Paris | Paris | PENDING | all / PENDING | right | PENDING |

`8ecf15540bdb11eba7f7acde48001122`: a gold paragraph failed in the ontology v2 index; see `docs/results/ontology-v2-study50-index.md`.

## Limitations

- **50 questions.** Each type has 13 (inference), 13 (compositional), 12 (comparison), 12 (bridge_comparison) questions, so the per-type intervals are wide.
- **One query run per condition.** Each condition was queried once, with seed 694; repeats (SCRUM-35) were not done, so run-to-run variation is not measured.
- **A local 7B model.** Extraction and answers both use `qwen2.5:7b-instruct` through Ollama; a larger model could change both conditions.
- **The ontology was revised once after the smoke run.** v2 adds the Date type after the smoke10 comparison (`docs/results/ontology-v2-vs-v1-smoke10.md`), so the ontology was tuned on 10 of these 50 questions.
- **1 paragraph(s) failed in the ontology index:** `p_9e1f6f5827ff743f` (426 of 427 processed). See `docs/results/ontology-v2-study50-index.md` and the failure cases above.
- **The duplicate-entity metric has low precision.** Hand-checked precision was 8/20 (40.0%) on the smoke10 graphs (`docs/results/duplicate-sample-smoke10.md`), so the duplicate rates in the structure table count flagged entities, not confirmed duplicates.
- **The baseline query ran from a dirty working tree** (commit `fca12d5`), as its manifest records.
