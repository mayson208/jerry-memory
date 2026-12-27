# Claude Code and JERRY research reuse

**Topic:** Agent skills & Claude Code
**Researched:** 2026-12-22
**Related:** [[Agent-Skills-Shortlist]] · [[Hybrid-Search-BM25-vs-RRF]]
**Asked as:** how does Jerry's memory work · Claude reading its brain · jerry-brain hook · brain suggestions · token cost of the memory

## Answer first
Two hooks and one skill reuse the notes in every project. When a message matches a note, its summary is handed to Claude with the message, so nothing has to be opened. The same happens just before a web search. `/jerry-brain` looks something up on purpose. Everything runs on this PC, stays silent on weak matches, and mentions a note once per chat.

## How it works now (2026-12-27)
| Part | When it runs | What it does |
|---|---|---|
| `suggest.py` on `UserPromptSubmit` | every message | hands over at most two summaries, under 350 tokens |
| `suggest.py` on `PreToolUse` for `WebSearch` | every web search | the same, next to the search result. The search still runs |
| `remind.py` on `Stop` | after three or more web lookups with no note saved | asks for one, once a chat |
| `/jerry-brain` | on purpose | the same search with words you choose; weaker matches count too |

- A note matches when the words of one of its "Asked as" phrases stand close together in the message. Or when at least three words, and 40%
  of a sentence, are in the note's name, title and index line. The long text of a note never counts: nearly every message shares words with it.
- What is handed over is the note's "Answer first" or "Summary" section, cut at about 500 characters, plus the line numbers of the best
  section for more. Never the sources, link lists or a bare heading.
- Messages written by a program are ignored. A chat hears of each note once. Nothing is logged or sent anywhere.
- Install, undo, switch off: `python scripts/install_brain.py`, `--back`, `--off`. It leaves the hooks of other tools alone.
- Score it: `python scripts/score_brain.py`. Results are in `docs/ROADMAP.md`.

## Traps
- Context added before a web search arrives with its result, not before it, so it saves the next searches and not that one
  ([hooks](https://code.claude.com/docs/en/hooks)).
- A [skill](https://code.claude.com/docs/en/skills) only offers Claude a choice. A hook runs every time.
- A hook that fails must end quietly with exit code 0, or it can get in the way of a message.

## History
- 2026-12-22: first version, matching on the text of notes. 2026-12-23: on names, titles and index lines only; suggestions on 452 messages fell
  from 321 to 28. 2026-12-27: summaries instead of line numbers, "Asked as" phrases, and the web search hook.
- Before `remind.py`, 4 of 12 chats with three or more web lookups had saved a note.

## Sources
Tested on Mason's PC, 2026-12-22 to 2026-12-27. Other links are in the text above.
