# AI Prompting Cheat Sheet — Terms, Phrases & When to Use Them

> Living dictionary of high-leverage prompting phrases and engineering terms for sharper outputs and lower token burn.
> Desktop quick-access copy: `Prompting-Cheat-Sheet.txt`

---

## 1. Controlling Scope & Edits (Stops Over-Engineering)

| Phrase / Term | When to Use It | What It Makes the AI Do |
| :--- | :--- | :--- |
| **"Surgical edit"** | Fixing a small bug or tweaking one feature in an existing file. | Touches only the exact lines needed — stops unsolicited refactoring, variable renames, or formatting churn. |
| **"No behavior change"** / **"Pure refactor"** | Cleaning up messy code or splitting a large file. | Preserves identical inputs/outputs so existing tests keep passing and no "helpful" features sneak in. |
| **"Minimal diff"** | Quick fixes right before a commit. | Biases toward a 3-line fix instead of a 60-line rewrite. |
| **"Stay in scope — log anything else instead of fixing it"** | Working in a repo where the AI tends to chase unrelated issues. | Keeps token burn low and commits focused while still noting tech debt for later. |

---

## 2. Planning & Architecture (Before Writing Code)

| Phrase / Term | When to Use It | What It Makes the AI Do |
| :--- | :--- | :--- |
| **"Read-only pass first"** / **"Don't edit anything yet"** | Starting a complex feature or exploring unfamiliar code. | Explores and proposes a plan without touching files prematurely. |
| **"Tradeoffs table"** | Choosing between libraries, models, schemas, or architectures. | Compares pros, cons, cost, and edge cases side-by-side instead of giving a vague opinion. |
| **"Steelman the alternative"** | Validating your own idea (*"I want to use X — steelman why I shouldn't"*). | Breaks the AI's habit of agreeing with you and forces the strongest case for the opposing approach. |
| **"Define acceptance criteria first"** | Kicking off a multi-step feature. | Locks down exact, testable conditions for "done" before writing code. |

---

## 3. Debugging & Fixing Bugs

| Phrase / Term | When to Use It | What It Makes the AI Do |
| :--- | :--- | :--- |
| **"Root cause before fix"** | A test or build is failing and you don't want Band-Aid patches. | Traces *why* it broke instead of guessing or wrapping errors in `try/except`. |
| **"Write a failing regression test first"** | Fixing any bug you never want returning. | Proves the test actually catches the bug (prevents vacuous tests that pass no matter what). |
| **"Trace the data flow from `<A>` to `<B>`"** | Silent bugs where nothing crashes, just wrong output. | Follows exact inputs, transformations, and types step-by-step instead of skimming randomly. |

---

## 4. Testing, Audits & Brutal Honesty

| Phrase / Term | When to Use It | What It Makes the AI Do |
| :--- | :--- | :--- |
| **"Adversarial review"** / **"Red-team this"** | Reviewing your own code, portfolio, security logic, or architecture. | Switches out of polite assistant mode to hunt for real flaws, leaks, failure modes, and weak spots. |
| **"Idempotent"** | Scripts, hooks, migrations, or setup tools. | Ensures running the script multiple times produces the exact same safe state without duplicates or crashes. |
| **"Deterministic tests only"** | Unit testing APIs, LLM/voice calls, timers, or file I/O. | Forces mocked network, clocks, and randomness so tests run in milliseconds and never flake in CI. |

---

## 5. Saving Tokens & Controlling Replies

| Phrase / Term | When to Use It | What It Makes the AI Do |
| :--- | :--- | :--- |
| **"Targeted check only"** | Verifying a single modified file or function. | Runs `pytest tests/test_x.py` instead of dumping a full test suite log into context. |
| **"TL;DR + bullet points, max 10 lines"** | Quick Q&A where you don't want an essay. | Cuts output tokens by 70–80% while keeping the actionable answer. |
| **"Cite exact `file:line`"** | Asking *"where does X happen in this repo?"* | Grounds every claim in real code locations instead of vague summaries. |

---

## 6. Custom Additions (Add New Terms Below)

| Phrase / Term | When to Use It | What It Makes the AI Do |
| :--- | :--- | :--- |
| *(Add next term here)* | | |
