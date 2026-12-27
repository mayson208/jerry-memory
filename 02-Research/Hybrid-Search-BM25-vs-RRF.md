# Searching a notes vault: what works, measured on this one

**Topic:** Retrieval, memory & tokens
**Researched:** 2026-12-27
**Why:** The choices behind JERRY's memory search, with the numbers that decided them, so they are not tried again from zero.
**Related:** [[Claude-Code-Local-Research-Lookup]] · [[Next-Project-Options]]
**Asked as:** keyword search or embeddings · vector search · hybrid search · rerank results · search quality · chatbot makes things up · hallucination · say I don't know · RAG wrong answers · use fewer tokens · save tokens

---

## Answer first

For a small vault full of exact names, start with plain keyword search (BM25). On this vault it found the right note first in 67% of test questions. Meaning-based search alone managed 37%, and both mixed 1:1 managed 54%. Adding a second model that re-sorts the results brought the mix back to 67%, at 250 ms instead of 4 ms. No score can tell "about this subject" from "contains the answer", so let the AI that reads the passages say "not in my notes".

## Measured here

26 test questions, 2026-12 (`docs/ENGINE.md`). One question is about 4 points, so small gaps are noise.

| Search | Right note first | In the top 5 | Time |
|---|---:|---:|---:|
| Keywords only | 0.67 | 0.87 | 4 ms |
| Meaning only (fastembed) | 0.37 | 0.63 | |
| Both, mixed (fastembed) | 0.54 | 0.79 | 8 ms |
| Both, mixed (hashing), then re-sorted | 0.67 | 0.79 | 250 ms |

- One search returns about 1,480 tokens. The whole vault was about 17,800 when this was measured.
- On questions that the vault cannot answer, every kind of search still returned something.

## Why

- **Exact names win.** An embedding squeezes a whole passage into 384 numbers, so a rare name such as `JERRY_MEMORY_MIN_FTS_SCORE` gets lost. Keyword search gives rare words the most weight. The BEIR benchmark found the same: keyword search is a hard baseline to beat on new subjects.
- **Mixing by rank (RRF, `1 / (60 + rank)`) can bury a sure hit.** First place in one list gives 0.0164. A vague note in second place in both lists gives 0.0323 and wins. Give the weaker list a lower weight: 0.25 here for hashing (ADR-0011).
- **SQLite FTS5 needs every word by default.** One extra word in a question gives no hits at all. Join the words with `OR` (ADR-0007).

## Saying "I don't know"

- **Subject not in the notes at all:** a lowest score works. The right number moves when the vault grows, so check it again.
- **Subject is there, the fact is not:** no score works. One such question scored +5.68 in the re-sorting model, inside the range of the good ones (−8.3 to +6.8, ADR-0013).
- What helps: tell the AI in the tool's description that these are the closest matches, not confirmed answers.
- A separate checking model (NLI entailment) is not the way: it judges whether one statement follows from another, and a question is not a statement. The AI that reads the chunks can decide it, and costs nothing extra.
- Score the two apart: did the search stay silent, and did the AI admit it?

## Fewer tokens

- Stop early. If the first passage answers it, four more are noise that stays in the chat for every later message.
- At most two passages per note, or one long note fills the whole budget (ADR-0007).
- Put the headings in front of a passage (`Note > Part > Point`). It costs 10 to 20 tokens and stops a "rejected" list from being read as a plan.
- Counting tokens as `ceil(len(text) / 4)` is fine for plain text and too low for tables, paths and code. Leave 20 to 30% spare. That share is an estimate, not measured here.
- Models read the start and the end of a long text better than the middle ("Lost in the Middle"). With 10 to 20 chunks, put the best ones first and last.

## Sources

- Measured on Mason's PC: `docs/ENGINE.md` and `docs/decisions/` ADR-0005, 0007, 0011, 0012, 0013
- [Reciprocal Rank Fusion](https://cormack.uwaterloo.ca/cormacksigir09-rrf.pdf) (Cormack and others, 2009) · [BEIR](https://arxiv.org/abs/2104.08663) (2021) · [Lost in the Middle](https://arxiv.org/abs/2307.03172) (2023)
- Anthropic: [contextual retrieval](https://www.anthropic.com/engineering/contextual-retrieval) · [writing tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents)
- [SQLite FTS5](https://sqlite.org/fts5.html)
