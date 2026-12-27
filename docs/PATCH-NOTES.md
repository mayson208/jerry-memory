# Patch notes

## v0.2.0: The Memory Update (2026-12-27)

JERRY's memory gives Claude the research that was already done, so it does not have to guess or look it up again. This update changes how that research arrives, and it is the first one that was measured properly.

![Key facts right: 54% without memory, 84% with the old memory, 90% with v0.2.0. Right note brought up by itself: 80 of 178 with the old memory, 64 of 178 with v0.2.0.](https://raw.githubusercontent.com/mayson208/jerry-memory/master/assets/release-0.2.0.png)

### New
- **Answers instead of pointers.** When a message matches a saved note, Claude now gets a short summary of it. Before, it only got a file name and line numbers.
- **Web searches are covered too.** Saved research shows up before Claude searches the web for the same thing.
- **Three skills:** realistic mechanical models, movement that feels good, and lived-in game maps (still on trial).
- **A list of corrections,** so the same thing does not have to be asked for twice.

### Improved
- **No more dead ends.** About a third of the old suggestions led to a bare heading or a list of links. Now none do.
- **Quieter.** It stayed silent on 60 of 60 unrelated messages (before: 57, a small enough gap to be chance).

### The numbers

| | No memory | Old memory | v0.2.0 |
| :--- | ---: | ---: | ---: |
| Key facts right | 54% | 84% | **90%** |
| Cost per answer | $0.108 | $0.124 | $0.121 |
| Time per answer | 10.7 s | 11.9 s | 11.3 s |
| Right note brought up (178 new questions) | – | **80** | 64 |
| Silent on unrelated messages (60) | – | 57 | **60** |

**What this shows:** Claude answers much better with the memory than without it. Whether v0.2.0 answers better than the old memory is not shown yet: that gap, and the ones in cost and time, could be chance.

### Known issues
- **It misses more notes on new questions.** The right note came up for 64 of 178, against 80 before. Claude can still look in the notes itself.

### How it was tested
120 Claude runs on 20 randomly drawn questions, with the rules fixed before the first run. Another Claude marked the answers without being told which version wrote them. The facts come from the saved notes, so "no memory" starts at a disadvantage.

[The plan](https://github.com/mayson208/jerry-memory/blob/master/evals/proof/PLAN.md) · [all results](https://github.com/mayson208/jerry-memory/blob/master/evals/proof/results.json) · [every answer](https://github.com/mayson208/jerry-memory/blob/master/evals/proof/answers.jsonl) · [the test script](https://github.com/mayson208/jerry-memory/blob/master/scripts/prove_brain.py)
