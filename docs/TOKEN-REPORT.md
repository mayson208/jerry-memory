# Token report: does the brain save tokens? (2026-12-27)

Measured on Mason's PC from 131 saved Claude Code chats (98 main, 33 subagent) and the 88 research notes.
Token counts are characters / 4, except context sizes, which come from the API usage records.

## Answer
The brain is cheap to carry and cheap to search. It loses its savings at the last step: it hands Claude a
**pointer**, and following a pointer costs a whole extra request. It should hand over the **answer**.

## What costs what

| Thing | Tokens |
|---|---|
| Global rules loaded in every chat (`CLAUDE.md` + `RTK.md`) | about 1,500, of roughly 50,000 a chat starts with |
| One automatic suggestion | about 60 |
| A note's summary section (78 of 88 notes have one) | median 103, 90% under 175 |
| A whole note | median 1,011, largest 3,957 |
| `02-Research/_INDEX.md` | about 3,750, and it grows with every note |
| All research notes | 122,000 |
| **Context re-sent with every request, any project** | **median 160,000**, 10% above 300,000 |

Cached context is billed at 0.10x (`02-Research/Claude-Prompt-Caching-and-Context-Layering.md`). So one extra
request at the median costs about 16,000 full-price tokens, more than ten typical notes. Request count
matters more than note length.

## Is it used?

| | Before the 2026-12-24 fix | After |
|---|---|---|
| Messages | 756 | 289 |
| Messages that got a suggestion | 184 (24%) | 27 (9%) |
| Notes suggested | 321 | 39 |
| Suggested notes opened later in that chat | 6 (2%) | 7 (18%) |

The fix worked, but four of five suggestions are still ignored.

## Why suggestions are ignored
Today's suggester, replayed on 463 past messages, fired on 76 and gave 99 places to read:
- 64 were real content, 17 were source or link lists, 15 were the top of the note, 3 were almost empty.
  **About a third lead nowhere useful.** The best keyword match is often the source list.
- Some matches are on the wrong subject: "ready to move on to the animation state" gave the movement moves note.
- Some real matches are missed. Of 20 test questions, 8 got no automatic suggestion, including "make the car
  look realistic", "reduce claude token usage" and "fix z fighting on decals". Notes exist for those three.
- It only runs when a message is sent. It cannot help when Claude reaches a problem halfway through a task.

## Estimated cost of one answer
Full-price equivalents. Assumes 1-hour cache writes at 2x and 50 later requests at 0.1x, so each token kept
in the chat costs 7. Estimates from the numbers above, not an A/B test.

| Way | Fresh chat (50,000) | Typical chat (160,000) |
|---|---|---|
| Look it up on the web (median 4 calls one by one, 3,400 tokens) | about 44,000 | about 88,000 |
| Brain today, pointer followed (1 read, 1,000 tokens) | about 12,000 | about 23,000 |
| Brain handing over summaries (0 extra requests, 350 tokens) | about 2,500 | about 2,500 |

Summaries break even if they save one request about 1 time in 6 in a typical chat, or 1 in 2 in a fresh one.
So they must stay short and stay silent when unsure. For facts Claude already knows, no lookup is cheapest.

## Changes, in order
**All seven were built on 2026-12-27.** Results, including what did not work: `docs/ROADMAP.md`.

1. **Hand over the summary, not the line numbers.** At most two notes, 350 tokens together, each with its path and
   the heading to open for more. Add summaries to the 10 notes without one.
2. **Never point at sources, related links or bare headings.** Rank the note first, then pick its best section.
3. **Match by meaning when keywords miss.** Add an "Asked as" line of everyday phrasings to each note, and test on
   real past messages. Stay silent on weak matches.
4. **Let projects name their notes.** A short "Brain notes for this project" list in each project's `CLAUDE.md`,
   five lines at most: the note, and when to read it. Today movement-shooter names one and asciimuse none.
5. **Check the brain before the web.** A hook on web search that offers a matching summary first. This catches the
   halfway-through-a-task case, and it fires where the savings are largest.
6. **Stop reading the big index.** Lookups go through search. The index stays for people and for adding notes.
7. **Keep score.** A script that repeats these measurements, so a change stays only if it helps.

## How to know it worked
- Dead-end places: from about 35% to under 5%.
- Right note in the top two on 40 real past messages, and silent on 20 unrelated ones.
- A/B test: the same 5 real tasks with the brain on and off. Compare total billed tokens and result quality.
  If the brain is not cheaper at equal quality, cut it back.

## Limits of this report
- "Opened" means a command or read naming the note after the suggestion. It misses other ways of reading it, and
  opening a note does not prove it helped.
- The "after" group is small (39 suggested notes). The replay uses today's notes on older messages, and some
  were sent by other agents.
- The web figure covers 21 chats outside the vault. Calls made at the same time cost less than shown.
