# High-Specificity Prompting Keywords & Engineering Signifiers

**Topic:** Professional AI prompts
**Researched:** 2026-12-21
**Why:** Expanding `07-Reference/Prompting-Cheat-Sheet.md` with precise CS/engineering vocabulary that produces sharper code, deeper reviews, and lower output-token waste.
**Related:** [[Prompting-Cheat-Sheet]] · [[RAG-Abstention-and-False-Hits]] · [[MCP-Tool-Design-and-Query-Formulation]]
**Asked as:** precise terms for prompts · sharper prompt wording · prompt keywords

---

## Summary
Precise software-engineering keywords outperform multi-sentence conversational instructions because they act as **task signifiers** that steer an LLM into the training distribution of senior PR reviews, RFCs, and formal specifications. Replacing vague requests (*"make sure it's solid"*, *"handle errors"*) with exact contract terms (*"state the invariants"*, *"fail-fast, no silent fallbacks"*) simultaneously cuts input prompt tokens and eliminates bloated, over-engineered output.

## Key Findings

### 1. Why Single Keywords Shift Output Quality
- **Task signifiers / distribution steering:** Reynolds & McDonell (2021, *"Prompt Programming for Large Language Models: Beyond the Few-Shot Paradigm"*) describe how compact "memetic proxies" or domain signifiers activate specific reasoning registers more reliably than verbose natural-language explanations.
- **Directness over hedging:** Anthropic's prompt engineering documentation similarly notes that frontier instruction-tuned models follow explicit constraints, output contracts, and domain terms more faithfully than polite conversational prose.

### 2. High-Leverage Keywords by Engineering Goal
*(Curated to complement — without duplicating — `07-Reference/Prompting-Cheat-Sheet.md`)*

#### A. Code Contracts & Correctness
- **"State the invariants"**: Forces explicit conditions that must hold true before and after execution (e.g., `packed_tokens <= budget`, `0 <= rank`, non-overlapping line spans).
- **"Degenerate and boundary cases"**: Far sharper than *"edge cases"*; specifically triggers empty collections, `None`, `0` budgets, single-element inputs, CRLF vs. LF, and Unicode multi-byte offsets.
- **"Fail-fast, no silent fallbacks"**: Prevents defensive `except Exception: return []` blocks that swallow real bugs and return misleading empty data.
- **"Characterization test"** *(Feathers, 2004)*: Locks down the exact *current* behavior of existing/legacy code before a refactor so unintended behavior changes are caught immediately.

#### B. Epistemic Honesty & Architecture Audits
- **"Separate verified fact from inference"**: Forces the model to distinguish what it directly read in files/docs from what it deduced or guessed.
- **"Falsify this hypothesis"**: Counteracts LLM sycophancy/confirmation bias during debugging by making the model hunt for code or log evidence that *disproves* your theory.
- **"Pre-mortem"** *(Klein, 2007)*: *"Assume this design failed in production 3 months from now — list the top 3 root causes."* Surfaces concurrency bugs, SQLite write locks, and quota blowups early.
- **"Abstain if unverified"**: Tells the model to explicitly say `"unknown / not in context"` rather than interpolating plausible defaults.

#### C. Stack-Specific (Python, SQLite, PyQt5, RAG)
- **"Non-blocking UI thread"**: Crucial for PyQt5; prevents synchronous HTTP requests, ONNX embedding calls, or heavy SQLite queries inside Qt main-thread slots (steers toward `QThread` / worker signals).
- **"Parameterized / injection-safe"**: Enforces `?` placeholders in `sqlite3` and safe FTS5 token quoting instead of f-string SQL assembly.
- **"Offline-deterministic"**: Blocks hidden first-run model/vocab downloads, live network calls, wall-clock dependence, or unseeded randomness in tests.

#### D. Output Shape & Token Compression
- **"Delta only"**: Returns strictly what changed relative to the prior version or baseline — zero restatement of unchanged sections.
- **"ADR format"**: Structures architectural answers into *Status → Decision → Why → Consequences* in under 30 lines (matching `docs/decisions/`).
- **"Minimal Reproducible Example (MRE)"**: Strips class/UI boilerplate down to the smallest standalone script that reproduces a bug.

## Important Details / Gotchas
- **Don't stack conflicting signifiers:** Asking for *"exhaustive pre-mortem + degenerate cases + max 5 lines"* forces a tradeoff where either depth or brevity breaks. Pair **1 scope constraint** + **1 quality keyword** + **1 output-shape constraint** (e.g., *"Read-only pass: falsify this hypothesis, cite exact `file:line`, max 8 bullets"*).
- **Vacuous test trap:** As noted in `TOKEN_EFFICIENCY.md` §6, asking for *"unit tests"* alone can yield tests that pass even when the feature is broken. Pairing **"write a failing regression test first"** or **"assert the invariant, not the mock"** prevents false-green suites.

## Sources
- Primary references: Reynolds & McDonell (2021), *"Prompt Programming for Large Language Models"* (CHI Extended Abstracts, `arXiv:2102.07350`); Michael Feathers (2004), *Working Effectively with Legacy Code*; Gary Klein (2007), *"Performing a Project Premortem"* (Harvard Business Review); Anthropic Docs, *"Be clear and direct"*.
- Related vault references: [[07-Reference/Prompting-Cheat-Sheet|Prompting-Cheat-Sheet]], [[02-Research/RAG-Abstention-and-False-Hits|RAG-Abstention-and-False-Hits]], [[02-Research/MCP-Tool-Design-and-Query-Formulation|MCP-Tool-Design-and-Query-Formulation]].

## How This Applies to Mason's Projects
- **Ready for `07-Reference/Prompting-Cheat-Sheet.md`:** Once your main `feat/memory-engine` branch work wraps up, copy your favorite 6–8 rows from Section 2 above into Section 6 (*Custom Additions*) of your cheat sheet and sync `Prompting-Cheat-Sheet.txt`.
- **Searchable via JERRY MCP:** Because these notes live in `02-Research/` with clean `H2`/`H3` headings, JERRY's heading chunker (`ADR-0003`) will index each category as its own retrievable chunk when you ask Claude *"what prompting keywords should I use for PyQt or debugging?"*.
