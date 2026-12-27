# Round 2: did the fix work? The plan, written before any new question exists

Round 1 (`../results.json`) showed that the upgraded memory found fewer notes on new questions than the old one.
The search was then changed, with the questions of round 1 as practice. So they can not judge it any more.

**Compared:** *before* (`9fbe975`, the memory before the upgrade), *first* (`c751408`, the upgrade as tested in
round 1; test 1 only) and *after* (`334d97c`, with the changed search). Setup, marking and statistics are as in
`../PLAN.md`, except for what is said here.

## Test 1: does the right note come up?
New questions: a separate Claude writes one precise and one everyday question for every research note, about other
parts of the note than in round 1, and 60 new unrelated messages. It does not know the search.
Mason's 20 real messages of the "test" half are scored once more. They were not used for the change.

## Test 2: are the answers better, cheaper or faster?
30 notes drawn at random (seed 2), *before* and *after*, 2 runs each = 120 runs. "No memory" was settled in round 1.

## Rules
- As in round 1: "better" is only claimed when the 95% interval leaves out zero; for test 1 when p < 0.05.
- One round. The search is not changed after these questions are seen, and the result is published either way.

## Known limit
The questions are written from the notes, so they share words with them. That helps every search by text, the old one
too. Real messages may share fewer words.
