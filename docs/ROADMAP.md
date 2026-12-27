# Roadmap: JERRY's memory upgrade and first skills

Started 2026-12-27, at Mason's request. Why: `docs/TOKEN-REPORT.md` and `04-Ideas/Skills-From-Research.md`.
Progress is ticked here. Real numbers go in the "Result" lines, including the bad ones.

**Goal:** when a message needs something JERRY already knows, the answer arrives with it, in a few lines. When it
does not, JERRY stays quiet. What Mason has corrected twice becomes a skill, so it is not corrected a third time.

## Part 1: the memory

### 1. Scorekeeper, before any change
- **What:** a script that scores the suggester: dead ends, right note in the top two, silence when unrelated, size.
  The test set is 40 real past messages with a known right note, and 20 unrelated ones.
- **Why first:** it was last in the report's list, but without it no other step can be proved.
- **Private:** this repo is public, so the messages stay on the PC. Only totals are committed.
- **Proof:** it gives a score for today's version. **Needs:** nothing.

### 2. No more dead ends
- **What:** pick the note first, then its best section. Never the sources, related links or a bare heading.
- **Why:** about a third of suggestions lead nowhere useful.
- **Proof:** under 5% on the replayed messages, and tests. **Needs:** 1.

### 3. Hand over the answer
- **What:** the note's summary itself, at most two notes and 350 tokens, with the path and the heading to open for
  more. Summaries for the 10 notes without one.
- **Why:** following a pointer costs a whole extra request, about 16,000 tokens in a typical chat. A summary costs
  about 100.
- **Proof:** a test on the size limit, and every note gives a real summary. **Needs:** 2.

### 4. Match by meaning
- **What:** an "Asked as" line in each note with everyday ways to ask for it. The vault check requires it from now on.
- **Why:** "make the car look realistic" finds nothing today, and "ready to move on" finds the movement note.
- **Proof:** the 40 and 20 messages. Half are kept aside until the end, so the score is not tuned to them.
  **Needs:** 1 to 3.

### 5. Switch it on
- **What:** install the new version for every chat. Settings are backed up first, and one command goes back.
- **Proof:** bad input, a missing vault and a locked index all let the message through. Other tools' hooks are
  unchanged. **Needs:** 2 to 4.

### 6. Check the brain before the web
- **What:** just before a web search, JERRY offers a matching summary. The search still runs.
- **Why:** it helps halfway through a task, where the savings are largest.
- **Proof:** replayed on past web searches: how often it speaks, and how often it is right. **Needs:** 5.

### 7. Smaller reading, and projects that name their notes
- **What:** lookups stop reading the big index (about 3,750 tokens). Each active project lists up to five notes and
  when to read them.
- **Proof:** the instructions no longer point there, and each listed note exists. **Needs:** 5. The movement shooter
  and car trailer belong to other chats, so those chats get the list and add it themselves.

### 8. The on/off test
- **What:** five small real tasks, each done with the brain on and off. Compare tokens and quality.
- **Proof:** a table of both. If the brain is not cheaper at equal quality, it is cut back.
- **Needs:** 5 to 7. Mason gets the expected use before it starts.

## Part 2: skills

### 9. The skill-maker and the graduation rule
- **What:** a list of Mason's work corrections, a rule for when a topic becomes a skill (two of: used twice, corrected
  twice, costly to get wrong, can be checked), and one command that gathers the notes and drafts a page.
- **Why:** corrections are the most valuable material, because nobody else has them.
- **Proof:** a checker refuses a skill that is too long, has no check, or points at a missing note. **Needs:** nothing.

### 10. Skill: realistic mechanical models
- Real sizes looked up before modeling, stop if they cannot be found. Total length compared before detail. Crank
  turned two full turns, and the right valves open.
- **Proof:** a script checks the numbers without Blender. Tried on the GR86 engine through the car trailer chat.

### 11. Skill: game maps that feel lived in
- Where props go and why, light with a source, small details, and room to fight. **Proof:** a checklist on the Tokyo map.

### 12. Skill: movement that feels good
- The numbers Mason approved, and how to test them. **Proof:** the numbers match the moves note.

Each skill is about 100 lines at most and is tried with and without it. **Needs:** 9, and Mason's yes.

### 13. Finish
- Full checks, updated docs and rules, a before and after table, and what did not work.

## What is needed from Mason
| When | What |
|---|---|
| Now to step 9 | Nothing. The changes are approved |
| Step 8 | Nothing, but it uses some Claude allowance. The amount comes first |
| Steps 10 to 12 | Read each one-page draft: yes, or what to change. No skill is installed before that |
| Any time | "Stop" or "go back". One command restores the old version |

## Risks
- **Too talkative.** A wrong summary costs more than a wrong pointer, so silence wins when unsure.
- **A broken hook.** It must fail quietly and never hold up a message.
- **Too many skills.** Each one's description loads in every chat, so only three are planned.

## Progress
- [x] 1 Scorekeeper
- [x] 2 Dead ends
- [x] 3 Summaries
- [x] 4 Match by meaning
- [x] 5 Switched on
- [x] 6 Before the web
- [x] 7 Index and project lists
- [x] 8 On/off test
- [x] 9 Skill-maker
- [x] 10 Mechanical models
- [x] 11 Lived-in maps
- [x] 12 Movement feel
- [x] 13 Finish

## Results

| | Before (2026-12-27) | After steps 2 to 4 | Goal |
|---|---|---|---|
| Right note in the top two, 40 messages | 15 (10 of 20 tuning, 5 of 20 kept aside) | **36** (19 and 17) | 40 |
| Silent on 20 unrelated messages | 19 | **20** | 20 |
| Dead ends, all 469 messages | 33% | **0%** | under 5% |
| Time added to a message | 28 ms, slowest 531 ms | 18 ms, slowest 48 ms | no slower |

The 40 messages were chosen by hand, and only if the message itself says what it is about. The labels are Claude's.

**The 40 of 40 target was missed: 36.** The honest number for new messages is lower still. The kept-aside half scored 16 of 20 the first
time it was used, and 17 after one more rule (a single word such as "F40" counts for more). Claude had also seen those messages while
labelling them, before writing the "Asked as" lines. The four left are messages about JERRY's cat and one long mixed message.

### Before a web search (step 6)
Replayed on 221 past searches: 136 match a note, and for 64 of those the note already existed that day. About 5 of the 64 were the
wrong subject, and about 13 were price shopping, which a note cannot answer. Checked by reading them, so roughly.

### On and off (step 8)
Five small tasks, once each per side, same model and setup, 2026-12-27.

| Task | Tokens on | Tokens off | Cost on | Cost off | Quality |
|---|---:|---:|---:|---:|---|
| Engine numbers | 290,056 | 122,083 | $0.334 | $0.278 | On slightly better |
| Alley props | 80,810 | 78,739 | $0.218 | $0.231 | Equal |
| App window | 154,711 | 38,417 | $0.164 | $0.177 | On better: measured on this PC |
| Wall bounce | 77,359 | 162,504 | $0.189 | $0.258 | Equal |
| Paint | 38,252 | 37,917 | $0.170 | $0.167 | Equal |
| **Total** | **641,188** | **439,660** | **$1.075** | **$1.111** | **On better in 2, equal in 3** |

**Reading it honestly:** the brain used 46% more tokens and cost 3% less, because most of the extra ones were cheap re-reads. With one
run per side, 3% is luck, not a saving. What it does show is better answers in two of five for the same money.

- The brain run on the engine was inflated by a bug found here: the end-of-task reminder counted every web search twice. Fixed. The same
  task then took 253,139 tokens.
- **Tried and removed:** handing over the lines that match the question, on top of the summary. Claude opened the note anyway (wall
  bounce: 77,013 tokens against 77,359). Costs of that rerun cannot be compared, because its runs shared a saved cache.
- The test used about $3.20 of allowance at list prices, more than twice what was announced.

### The three skills (steps 10 to 12)
One question each, asked once with the skill and once without, same notes for both. Drafts approved in advance by Mason, 2026-12-27.

| Skill | Cost with | Cost without | Difference in the answer |
|---|---:|---:|---|
| Realistic mechanical models | $0.485 | $0.409 | **Better.** It stopped because the cylinder spacing was missing, the mistake that sank the first GR86 engine. Without, the plan went straight to modeling and left the overall size out |
| Movement that feels good | $0.394 | $0.785 | **Better and cheaper.** It checked which numbers are liked, and listed eight tests against two. Without, it wrote working-looking code but forgot to rerun the chains |
| Lived-in game maps | $0.530 | $0.342 | **About equal.** Both used the notes well. **On trial:** decide after its first real job, the red bar |

- The checks could not run in these trials (no shell). On their own they work: the engine check refuses the first GR86 numbers (170 mm, cams in
  cylinder order) and accepts the motion in the new `fa24.py`. The engine's real total length is still not confirmed.
- The prop check passes the vending corner as built. It flags the AC unit (2.4 m) and the awning (2.3 m) as inside the fight zone; the map's own
  document already lists both as exceptions.
- The tuning check found all liked numbers unchanged in the shooter. An old saved slider sets the slash cancel to tick 4 instead of 5; the
  code refuses it, so it does no harm.
- The trials used about $3.04 at list prices. About $2 was announced.
