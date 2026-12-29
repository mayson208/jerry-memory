# STATE (operational, ~100 lines max — history goes in ADRs)

## Current task
None open. The memory upgrade and three skills are finished (2026-12-27): `docs/ROADMAP.md`. Phases 1 and 2 and the brain suggestions are merged (PR #1, #2, #3).
Notes: `05-Preferences/Vault-Rules.md`, checked by `scripts/check_vault.py` (pre-commit hook, tests, CI) since 2026-12-26.

## Where things are
- Behaviour: docstrings in `src/jerry_memory/` (they are the contract) · reasons: `docs/decisions/`
- Usage, results, limits: `docs/ENGINE.md` · MCP contract + registration snippet: `docs/MCP.md`
- Examples: `tests/fixtures/`, `tests/contract/` · eval format: `evals/SCHEMA.md`
- Use the project `.venv` (gitignored; has `[dev,semantic,mcp]`): `.venv\Scripts\python -m ...`

## Done so far (all verified on Windows)
- P0 contracts, schema, fixtures, ADR-0001..0010, CI file.
- P1 engine: tokens, chunker, links, embed (hashing + fastembed), store, indexer, search, cli ·
  111 contract tests pass with no xfail left.
- P2 evals: 40-row golden set, metrics, runner `--embedder hashing|fastembed` · results committed in
  `evals/results/` (hashing, fastembed), clean tree. Test split R@5: fts 0.94, hybrid-hashing 0.91,
  hybrid-fastembed 0.82. Unanswerable false-hit rate 1.0 in every mode.
- Hybrid fix (ADR-0011): weighted RRF, hashing vector weight 0.25. Test hybrid-hashing R@1 0.47->0.44,
  R@3 0.68->0.76, R@5 0.68->0.91, MRR 0.60->0.65 (still below fts R@1/MRR; 17 questions, noise-level).
- Relevance floor (ADR-0012): opt-in `--min-score` (8.0 for this vault). Test: answerable recall
  unchanged, unanswerable false-hit 1.0 -> 0.67; catches off-vault questions only, not "topic present,
  fact missing". Results in `evals/results/*-floor8.json`.
- Golden set v2: 64 rows (32 dev / 32 test, 6 unanswerable each, incl. topic-present traps);
  reviewed by Mason 2026-12-21.
- Rerank (ADR-0013): opt-in `--rerank`, local cross-encoder over the top 20. Test hybrid R@1
  0.48 -> 0.67 before demotion (0.56 -> 0.67 after), ~250 ms per search. Does not judge answerability.
- Answerability: the calling model judges it (tool description, commit 2d6cb13). Live check
  2026-12-21: 5/5 trick questions "not recorded", 3/3 answerable correct (one model, one run).
- Session demotion (ADR-0014): `06-Sessions` hits move down 3 places by default. Session note at #1
  on answerable golden questions 4/52 -> 0/52; golden recall unchanged.
- MCP registration (local scope): `--min-score 8 --rerank` (Mason OK'd both 2026-12-21).
- Research: six Gemini side-chat notes committed in `02-Research/` (retrieval, prompting, tokens).
- P3 MCP server `src/jerry_memory/mcp_server.py` (tools: search_memory, get_linked_notes,
  log_session off by default) · live stdio smoke test lists the tools and returns wrapped results.
- P4 docs: `docs/ENGINE.md`, README "Memory Engine" section.
- `python scripts/verify.py` (ruff, mypy, pytest) -> all checks passed; 261 passed, 4 skipped (2
  symlink tests need Windows symlink privilege, two "extra missing" tests skip when fastembed is installed).

- Brain skill (2026-12-23): suggestions match a note's topic, not its text; all notes are in `02-Research/_INDEX.md`
  (tested); car-sheet Blender scripts left out of ruff. `skills/jerry-brain/scripts/remind.py` is on (Mason, 2026-12-23).

- Memory upgrade (2026-12-27): hooks hand over note summaries (messages and web searches), 36/40 right, 20/20 silent, 0% dead ends. 36/40 is too kind: the phrases were written after those messages.
- Proof test (2026-12-27, `evals/proof/`, script `scripts/prove_brain.py`): facts right 54% without memory, 84% old, 90% new. New against old: no difference shown in answers, cost or time, and it finds fewer notes on fresh questions (64 against 80 of 178).
- Search fixed and tested on new questions (round 2, `evals/proof/round-2/`): facts right 78% old, 92% new (proven); right note 51 old, 111 new of 178; cost and time the same. Released as v0.2.0, notes in `docs/PATCH-NOTES.md`. Weak spot: casual questions, B-14.
  Score: `scripts/score_brain.py --test` (needs the private messages on this PC). On/off/back: `scripts/install_brain.py`.
  Compare: `scripts/compare_brain.py` (uses allowance). Results and what failed: `docs/ROADMAP.md`.
- Skills (2026-12-27): `realistic-mechanical-models`, `lived-in-game-maps` (on trial), `movement-that-feels-good`, in `skills/`, installed in
  `~/.claude/skills`. Made with `scripts/skill_maker.py`; the rule is section 9 of Vault-Rules, the material `05-Preferences/Corrections.md`.

- Cleanup (2026-12-27, tag `before-cleanup`): 89 research notes became 50 (72,000 words to 35,000). Same questions as the proof test, without the 104 on deleted
  notes: right note 196 before, 207 after, of 252 (precise questions of round 2 fell from 61 to 57 of 63); unrelated silent 120/120. Real messages 37/40 both times.
  The questions were seen while fixing, so a gain on new questions is not proven. Quality bar: Vault-Rules section 1, enforced by `check_vault.py`.

- Learning (2026-12-29): approved rows of `05-Preferences/Corrections.md` are handed to a message by their "Comes up with" phrases, at most
  four, once a chat. A message that sounds like a correction asks Claude to save a lesson (`skills/jerry-brain/scripts/lesson.py`); it waits in
  `~/.claude/jerry-brain/lessons.jsonl` for Mason's yes. On 517 past messages: 104 would get a lesson, 31 sound like a correction. Note scores unchanged (37/40, 20/20).
- Usefulness log (2026-12-29): `scripts/brain_report.py` reads the saved chats, no hook. First count, real work since 2026-12-27: 5 of 74 messages
  got a note, 3 of 9 notes handed over show a sign of use.
- Short messages (2026-12-29): when a message matches nothing, `by_subject` in `suggest.py` uses words found in 3 of the last 6 messages and replies.
  Replayed on 515 past messages: 77 got a note before, 11 more now. About 20 ms on the largest chats. Matching on one reply, or lessons this way, was about half wrong.
- Mason's seven doubtful notes deleted (2026-12-29); nine golden questions replaced, so older golden results do not compare one to one.
- Repeat corrections (2026-12-29): `lesson.py approve` keeps the day Mason said each correction, and the chat, in the private
  `~/.claude/jerry-brain/corrections.jsonl`. The report counts new ones, repeats, and repeats although that chat already had the lesson.

## Stage 1: JERRY reliably helps in daily use (built 2026-12-29, not proven)
Two weeks of normal use decide. Check around **2027-01-12**: `.venv/Scripts/python scripts/brain_report.py --days 14`.

| Starting point, 2026-12-27 to 2026-12-29 | |
|---|---:|
| Messages that got a note | 5 of 78 (6%) |
| Notes handed over that show a sign of use | 4 of 10 |
| Corrections approved: new, repeats | 5, 2 |
| Repeats although that chat already had the lesson | 0 |

- Read it with care: nearly all of this is from before lessons and short-message matching went live (both 2026-12-29), so no chat of real work
  had been handed a lesson yet. The seven dates were filled in afterwards from Mason's messages. It is three days against fourteen: compare shares, not counts.
- A correction that no chat saved, or that Mason did not approve, is not counted. A low number of repeats can also mean they were not saved.

## Unverified / gaps
- Whether lessons stop repeat corrections: not tested; the stage 1 check decides.
- Short messages: 9 of the 10 hits on held-out chats were on the right subject, judged by JERRY, not by Mason. Not measured: whether they help.
- Whether the brain saves money: one run per side on five tasks showed equal cost. More runs would be needed.
- The skills have not been used on real work yet; the car trailer and Tokyo map chats were asked to report.
- Two real-symlink tests need an elevated or Developer Mode shell — Mason
- Hybrid-hashing without rerank is below fts at R@1; eval is small (26 per split) — BACKLOG
- Floor misses "topic present, fact missing" questions; the caller judges those — by design
- Demotion cost on log-only questions is not measured (golden excludes `06-Sessions`) — BACKLOG

## Open errors (exact messages)
- none

## Next task (exact)
0. Around 2027-01-12: the stage 1 check above. Until then no new brain features.
1. After the red bar in the movement shooter: keep or remove `lived-in-game-maps`
   (`python scripts/skill_maker.py remove lived-in-game-maps`).
2. Engine backlog, smallest first: "N more results left out" note when the budget drops whole
   hits; paraphrase misses ("wake word engine", "really finished"). Offline LLM-judge eval only if
   Mason OKs API cost (they deferred it 2026-12-21).
3. Which project comes first: `01-Projects/_INDEX.md`.
