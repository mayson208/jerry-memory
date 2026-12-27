# Is the new memory better than the old one? The plan, written before any run

**Compared**
- **before:** the memory as it was at commit `9fbe975`, just before the upgrade: its script, skill and notes.
- **after:** the memory at commit `c751408`, the upgraded one.
- **none:** Claude without the memory (test 2 only).

Each version runs in its own folder with its own copy of the notes. Personal settings, other skills and other
hooks are not loaded. The "save what you learned" reminder is left out of both versions, because it changes the last reply.

**The questions** are new. A separate Claude writes them from the *old* text of each note, without seeing the
"Asked as" phrases, the scripts or this plan. So they can not be tuned to the new version, and every fact
asked for was in the old notes too.

## Test 1: does the right note come up?
- Every research note: one precise question and one everyday question. Hit = the note is in the top two.
- 60 questions about other subjects: right = silence.
- Two-sided exact McNemar test on the pairs.

## Test 2: are Claude's answers better, cheaper or faster?
- 20 notes drawn at random (seed 1), their precise question, 3 versions, 2 runs each = 120 runs of Claude
  Opus 5.5. The three versions of a question run at the same time, so a slow moment hits all of them.
- Another Claude marks the answers against four facts from the note. It gets them shuffled, without version names.
- Measured: facts right (main result), cost, time, tokens, steps, web searches.
- The unit is the question (n = 20), not the run. 95% bootstrap interval and a sign-flip test.

## Rules
- "Better" is only claimed when the 95% interval of the difference leaves out zero. Otherwise: "no difference shown".
- Every result is reported, also the bad ones. No question is dropped after its answers are seen. A run that
  fails for a technical reason is repeated.
- Nothing in the memory is changed between the first run and the report.

## Known limits
- Facts are marked against the notes, so "none" is at a disadvantage by design. Before against after is fair.
- Every precise question has an answer in the notes. In real work many messages have none.
- One model, one PC, short questions. It does not measure whole projects.
