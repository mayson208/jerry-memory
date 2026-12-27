# GitHub portfolio: where it stands

> What is public, what is still missing for AI engineering, and what to do next.
> Repos checked on GitHub 2026-12-27. Project statuses are in `01-Projects/_INDEX.md`.

## Timeline and phase

Not applying for jobs yet. Community college for AI engineering starts in **fall 2027**, then a bachelor's.
Depth and learning value come first, and polish for recruiters can wait until about six months before applying.

## Flagship Public Portfolio

| Repo | Why it is there |
|---|---|
| [`soc-assistant`](https://github.com/mayson208/soc-assistant) | **#1 flagship.** Rules find attacks in SSH logs, AI explains them, and every sentence cites its log lines. 416 tests on 2026-12-21 |
| [`soc-log-classifier`](https://github.com/mayson208/soc-log-classifier) | **#2.** A full machine learning project: splits that do not leak, a model card and measured results |
| [`jerry`](https://github.com/mayson208/jerry) | **#3.** The 3D cat on the desktop: React, Three.js, Python, and models built in Blender from code |
| [`jerry-memory`](https://github.com/mayson208/jerry-memory) | **#4.** This vault and its search, tested on hand-labelled questions |
| [`asciimuse`](https://github.com/mayson208/asciimuse) | Glowing 3D letter animation |
| [`property-evaluator`](https://github.com/mayson208/property-evaluator) | TypeScript and React product work |
| `Game-Ready-Toolkit` | Windows app that gets a PC ready for gaming |

## Weaknesses & Growth Areas (Track & Close)

| Area | Status |
|---|---|
| **AI evaluation and benchmarking** | **The biggest gap for AI engineering.** Started: this vault measures how often search finds the right note. Missing: tests for prompts and model answers, cost per call, and checks for made-up facts |
| **Measured retrieval** | Done here: results by search type in `docs/ENGINE.md`, plus two proof rounds in `evals/proof/` |
| **Independent test data** | `soc-log-classifier` still needs attack logs labelled by someone else |
| **Demos** | `property-evaluator` has no live page |

## Next, by learning value

1. Finish `soc-log-classifier` with independently labelled attacks. Finishing it beats a fresh start.
2. An evaluation tool for AI answers: pass or fail by a person first, then a judge that must agree with them ([[High-Specificity-Prompting-Keywords]]).
3. Open up `command-center` (private): 118 tests on 2026-12-21, the best full-stack piece.

## Done
- 2026-12-21: made 17 empty or early repos private, wrote the profile page, and gave the main repos descriptions and topics.
- 2026-12-21: made `ct-civic-dashboard` private. It did not build, and most of its data links were dead.
