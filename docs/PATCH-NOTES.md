# Patch notes

## v0.2.0: The Memory Update (2026-12-27)

JERRY's memory gives Claude the research that was already done, so it does not have to guess or look it up again. In this update the right research comes up twice as often, and the answers got better.

![Key facts right: 78% with the old memory, 92% with v0.2.0. Right note brought up by itself: 51 of 178 with the old memory, 111 of 178 with v0.2.0.](https://raw.githubusercontent.com/mayson208/jerry-memory/v0.2.0/assets/release-0.2.0.png)

### New
- **Answers instead of pointers.** When a message matches a saved note, Claude now gets a short summary of it. Before, it only got a file name and line numbers.
- **A new search.** It weighs everyday phrases and the whole text of every note, and says nothing unless one note stands out.
- **Web searches are covered too.** Saved research shows up before Claude searches the web for the same thing.
- **Three skills:** realistic mechanical models, movement that feels good, and lived-in game maps (still on trial).
- **A list of corrections,** so the same thing does not have to be asked for twice.

### The numbers

| | Old memory | v0.2.0 | |
| :--- | ---: | ---: | :--- |
| Key facts right | 78% | **92%** | better |
| Right note brought up, 178 new questions | 51 | **111** | better |
| Silent on 60 unrelated messages | 59 | 60 | no real difference |
| Cost per answer | $0.095 | $0.096 | no real difference |
| Time per answer | 10.7 s | 10.0 s | no real difference |

"Better" means the gap is too big to be chance. In an earlier test with 20 other questions, Claude without any memory got 54% of the key facts right, against 90% with it.

### Fixed before release
- The first version of this update missed more notes than the old memory did: 64 of 178 against 80. Testing caught it, the search was fixed, and the numbers above come from new questions written after the fix.
- About a third of the old suggestions led to a bare heading or a list of links. Now none do.

### Known issues
- **Casual questions are hard.** When a question shares few words with a note, the right note comes up 26 out of 89 times (before: 12). Claude can still look in the notes itself.

### How it was tested
120 Claude runs on 30 randomly drawn questions, with the rules saved before any question was written. Another Claude marked the answers without being told which version wrote them. Questions and facts were written from the saved notes, so the right note is easier to find here than in real chats.

[The plan](https://github.com/mayson208/jerry-memory/blob/master/evals/proof/round-2/PLAN.md) · [all results](https://github.com/mayson208/jerry-memory/blob/master/evals/proof/round-2/results.json) · [every answer](https://github.com/mayson208/jerry-memory/blob/master/evals/proof/round-2/answers.jsonl) · [round 1](https://github.com/mayson208/jerry-memory/tree/master/evals/proof) · [the test script](https://github.com/mayson208/jerry-memory/blob/master/scripts/prove_brain.py)
