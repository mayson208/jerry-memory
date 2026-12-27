# Patch notes

## v0.2.0: The Memory Update (2026-12-27)

**Claude now misses 63% fewer facts, at the same cost per answer.** JERRY's memory hands over the research that was already done, right when it is needed. This update makes it find the right research more than twice as often.

![In tests: 92% of key facts right, was 78%. The right note comes up 2.2 times as often. 3 in 4 answers had every key fact, was about 1 in 2.](https://raw.githubusercontent.com/mayson208/jerry-memory/master/assets/memory-update.png)

### What got better

| | Before | v0.2.0 |
| :--- | ---: | ---: |
| Key facts right | 78% | **92%** |
| Answers with every key fact | 53% | **75%** |
| Key facts missed (of 240) | 54 | **20** |
| Right note comes up by itself (178 questions) | 51 | **111** |
| ...on precise questions (89) | 39 | **85** |
| ...on casual questions (89) | 12 | **26** |

Next to no memory at all the step is even bigger: 54% of key facts right without it, 90% with it (an earlier round, with other questions).

### See the difference

> *"I'm modeling a 2022 Shelby GT500 with the Carbon Fiber Track Pack. [...] what carbon weave pattern should they have? Also, how big are the front brake rotors [...]?"*

| Before | v0.2.0 |
| :--- | :--- |
| "I couldn't confirm the exact pattern from sources. A 2×2 twill is the usual look for visible carbon and a reasonable choice, but check it against close-up photos of the real wheel." | "Use **2×2 twill**, the diagonal pattern you see on carbon wheels and aero parts." |
| "Brakes (from memory, not looked up): 16.5-inch two-piece front rotors" | "**Rotors:** 420 mm (16.5-inch) two-piece rotors with aluminum hats" |
| | "These figures come from your saved research notes, and they match the published GT500 specs." |

### New
- **Answers instead of pointers.** Claude gets a short summary of the right note. Before, it only got a file name and line numbers.
- **A new search.** It weighs everyday phrases and the whole text of every note, and stays quiet unless one stands out: 60 of 60 unrelated messages were left alone.
- **Web searches are covered too.** Saved research shows up before Claude searches the web for the same thing.
- **Three skills:** realistic mechanical models, movement that feels good, and lived-in game maps (on trial).
- **A list of corrections,** so the same thing does not have to be asked for twice.

### Fixed
- **No more dead ends.** About a third of the old suggestions led to a bare heading or a list of links. Now none do.

### How it was tested
120 real Claude runs on 30 randomly drawn questions, with the rules saved before any question was written. Another Claude marked the answers without being told which version wrote them. Questions and facts come from the saved notes, so this measures how well Claude uses research that exists. [Every question, answer and result, including what did not change](https://github.com/mayson208/jerry-memory/tree/master/evals/proof)
