# Ontology v2 index, study50 (SCRUM-34)

The revised ontology condition (v2) indexed on the 427 paragraphs of the
study50 subset, run label `v2`, in `runs/ontology-v2/study50/`. Every number
below is from `docs/results/ontology-v2-study50-index-manifest.json` (the
index part of the run manifest, copied verbatim; the query records are left
out because the SCRUM-22 query was still running when it was copied) or from
`docs/results/graph-metrics-study50.md`.

## Settings

| | baseline study50 | ontology v2 study50 |
|---|---|---|
| Shared config sha256 | `0462fab880d2…` | `0462fab880d2…` |
| Condition config sha256 | `22f151c2a076…` | `b049bbac528c…` |
| Model, embedding | qwen2.5:7b-instruct, bge-m3:latest | qwen2.5:7b-instruct, bge-m3:latest |
| Ollama, LightRAG | 0.34.3, 1.5.7 | 0.34.3, 1.5.7 |
| Seed | 694 | 694 |
| Index commit | `2b358d2`, clean | `2bc6cf1`, clean |
| Subset manifest sha256 | `094198d427cd…` | `094198d427cd…` |

The model digests are the same in both manifests. `scripts/freeze_subset.py
--check` passes: the regenerated study50 question and corpus files match the
committed manifest (`questions_50.jsonl` `dda89d59…`, `corpus_50.jsonl`
`8fd8f182…`), the same hashes the index manifest records.

## Sessions and cost

| Session | Status | Started (UTC) | Ended (UTC) | Wall-clock | Already processed | LLM tokens (prompt + completion) | LLM calls | Embedding tokens |
|---|---|---|---|---|---|---|---|---|
| 1 | interrupted | 2026-11-06 23:11 | 2026-11-07 00:44 | 5,596 s | 0 | 432,681 + 51,200 | 93 | 38,591 |
| 2 | interrupted | 2026-11-07 20:45 | 2026-11-07 21:48 | 3,782 s | 93 | 205,244 + 23,914 | 44 | 17,696 |
| 3 | interrupted | 2026-11-19 21:46 | 2026-11-19 22:49 | 3,807 s | 137 | 265,584 + 36,514 | 57 | 28,390 |
| 4 | completed | 2026-11-20 20:08 | 2026-11-20 23:59 | 13,812.4 s (indexing) | 194 | 1,077,832 + 130,585 | 232 | 96,992 |
| All | | | | 26,997.4 s (7.5 h) | | 1,981,341 + 242,213 | 426 | 181,669 |

Wall-clock for sessions 1 to 3 is ended minus started; the manifest records
`indexing_wall_s` only for the completed session, which processed 232
paragraphs at 59.5 s per paragraph. The total adds the completed session's
`indexing_wall_s` to the interrupted sessions' elapsed times, the convention
of `docs/results/baseline-study50.md`: 26,997.4 s for 427 paragraphs is
63.2 s per paragraph, including start-up and warm-up. The baseline, by the
same rule, took 24,872 s in 2 sessions (58.2 s per paragraph); its
interrupted session recorded no token counts, so the token totals of the two
conditions are not comparable.

## Failed paragraph

| | |
|---|---|
| Paragraph | `p_9e1f6f5827ff743f`, title "Roman Polanski", 2,925 characters |
| Status | `failed` in `kv_store_doc_status.json`; 426 of 427 processed |
| Error | `C[1/1]: p_9e1f6f5827ff743f-chunk-000: prediction aborted, token repeat limit reached (status code: -1)` |
| Cause | The model fell into a repetition loop while extracting entities from the paragraph's single chunk, and Ollama stopped it. The automatic retry of failed documents failed the same way. |
| In the graph | No entities or relations; the paragraph's chunk id appears nowhere in the GraphML, entity-chunk, or relation-chunk stores. |
| In the stores | The chunk embedding is in `vdb_chunks.json`; the chunk is not in `kv_store_text_chunks.json`. |

It was not retried. With seed 694 fixed, the same prompt is expected to give
the same repetition loop, and running one paragraph with a different seed
would break the rule that both conditions are built with identical settings.

### Questions affected

Of the 50 study50 questions, the paragraph appears in exactly one, as a gold
paragraph. It is not a context-only (distractor) paragraph for any question.

| # | Question ID | Type | Question | Gold | Role |
|---|---|---|---|---|---|
| 46 | `8ecf15540bdb11eba7f7acde48001122` | compositional | Where was the husband of Emmanuelle Seigner born? | Paris | gold (1 of its 2 gold paragraphs) |

Queries use LightRAG `hybrid` mode (`configs/run_config.json`). In LightRAG
1.5.7, chunks are read from the vector store only in `mix` and `naive` modes
(`lightrag/operate.py`, `_get_vector_context`); `hybrid` reaches chunks only
through graph entities and relations. So the ontology condition cannot
retrieve this paragraph, and question 46's retrieval recall is at most 0.5 in
that condition. The answer ("Paris", Polanski's birthplace) is only in this
paragraph; the other gold paragraph, "Emmanuelle Seigner", does not mention
Paris. So the ontology condition can answer correctly only from the model's
own knowledge or from a non-gold paragraph. The baseline answered question 46
correctly (predicted "Paris", EM with aliases 1, retrieval recall 1.00;
`docs/results/baseline-study50-scores.md`).

The SCRUM-22 comparison should report question 46 as affected by this
failure, and give the paired result with and without it.
