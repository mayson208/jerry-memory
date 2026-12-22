# Eval file formats

Python types: `GoldenRow` and `GoldenLabel` in `src/jerry_memory/types.py`. Why: ADR-0009.

## golden.jsonl

UTF-8, one JSON object per line, no blank lines or comments. Unknown keys are an error.

| Key | Type | Rule |
| :--- | :--- | :--- |
| `id` | string | Unique, `^[a-z0-9-]+$`; never reused for a different question |
| `question` | string | Not empty |
| `relevant` | array | Objects `{"note": string, "heading"?: array of strings}` |
| `category` | string | `lookup`, `paraphrase`, `multihop`, `rule` or `unanswerable` |
| `split` | string | `dev` (tune on it) or `test` (report only) |

- `note` is a note id: vault-relative POSIX path **without** `.md`, exact case.
- `heading` is a heading path as an array, outermost first, **without** the note's title H1:
  `["Setup", "Windows"]`. `[]` means text directly under the title. Leaving it out means any
  chunk of the note.
- `relevant` lists everything needed for a full answer, not alternatives. It is empty exactly when
  `category` is `unanswerable`. `multihop` needs labels in at least two different notes.
- Do not label notes that `.memoryignore` hides, and do not quote secrets in questions.

```json
{"id": "lamp-fuses", "question": "Which fuse protects the lamp?", "relevant": [{"note": "01-Projects/Lighthouse", "heading": ["Wiring"]}], "category": "lookup", "split": "dev"}
```

**Matching.** A label matches a chunk or hit iff `note` equals its `note_id` and `heading` is
absent or equals one of its `covered_headings`. (Not `heading_path`: tiny sections are merged into
the chunk before them.) A heading that has only subsections and no text of its own cannot be
labelled; label a subsection.

**A label resolves** iff it matches at least one chunk of a fresh index of the vault. A test in
`tests/` must fail and name the row id and label when one does not.

## Metrics

Computed per split, and per category within it, for each mode (`fts`, `vector`, `hybrid`).
Unanswerable rows are left out of all of these except latency.

- Ranked list: `search(question, mode=mode, k=10, token_budget=None)`, default `max_per_note`.
- `recall_at_1`, `_3`, `_5`: per question, labels matched by the first n hits / labels; then the
  mean over questions. One hit may match several labels.
- `mrr_at_10`: mean of 1 / rank of the first hit matching any label, 0 if none in ten.
- `recall_in_budget`: same as recall, over all hits of `search(question, mode=mode, k=20,
  token_budget=1500)`. `tokens_returned_mean` is the mean `token_count` of those results.
- `latency_ms_p50`, `latency_ms_p95`: nearest-rank percentiles (the value at position
  `ceil(p * n)`, sorted, from 1) of `time.perf_counter` around the budgeted search, after one
  discarded warm-up query. The stat check of the vault is included. **Reported, never gated or
  asserted.**
- Unanswerable rows: `false_hit_rate` is the share that returned at least one hit in the budgeted
  search. Informational: the engine has no abstention threshold yet.

Rates are rounded to 4 decimals, latency to 2. An empty group has `n: 0` and `null` metrics.

## Baselines (approx tokens, same `TokenCounter`)

- `full_vault_tokens`: sum of the counts of `Note.text` over all indexed notes.
- `memory_loader_tokens`: count of everything `memory_loader.main()` prints, captured with
  `contextlib.redirect_stdout`. Its timestamp has a fixed width, so the count is stable.

## results.json

Ad hoc runs go to `.memory/evals/` (ignored by git). Only a run meant as a reference is committed, as
`evals/results/<YYYY-MM-DD>-<embedder_id>.json`. One object, keys in this order:

```json
{
  "schema": 1,
  "commit": "40 hex digits",
  "dirty": false,
  "created": "2026-01-31T12:00:00Z",
  "embedder_id": "hashing-v1-512",
  "token_counter": "approx-chars/4",
  "golden_sha256": "64 hex digits of the LF-normalised golden.jsonl",
  "params": {"token_budget": 1500, "max_per_note": 2, "rrf_k": 60},
  "index": {"notes": 29, "chunks": 138},
  "baselines": {"full_vault_tokens": 0, "memory_loader_tokens": 0},
  "runs": [
    {
      "mode": "hybrid",
      "split": "dev",
      "category": "all",
      "n": 0,
      "recall_at_1": null,
      "recall_at_3": null,
      "recall_at_5": null,
      "mrr_at_10": null,
      "recall_in_budget": null,
      "tokens_returned_mean": null,
      "latency_ms_p50": null,
      "latency_ms_p95": null
    }
  ],
  "unanswerable": [{"mode": "hybrid", "split": "dev", "n": 0, "false_hit_rate": null}]
}
```

`dirty` is true if `git status --porcelain` prints anything. `runs` has one entry per mode x split x
(`all` + the four answerable categories), in the order modes, splits, categories are listed above.
In `all`, latency covers every row of the split, unanswerable ones too. `unanswerable` has one
entry per mode x split. The numbers above are placeholders, not results.
