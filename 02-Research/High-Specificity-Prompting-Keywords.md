# Professional prompting: exact words that change the result

**Topic:** Professional AI prompts
**Researched:** 2026-12-27
**Why:** Better answers from fewer words, without keeping a library of ready-made prompts.
**Related:** [[Prompting-Cheat-Sheet]] · [[Agent-Skills-Shortlist]]
**Asked as:** write a better prompt · professional prompt · expert prompt wording · prompt keywords · sharper prompt wording · master prompt for another chat

---

## Answer first

Use one limit on scope, one exact quality word and one shape for the answer: "Read only: try to prove this theory wrong, cite `file:line`, max 8 bullets." An exact term such as "state the invariants" does more than "make sure it's solid". Add a check that shows when it is done. More than three such demands start to fight each other. The everyday phrases are in [[Prompting-Cheat-Sheet]]; this note has the ones that are not on it.

These words are chosen from published workflows. No before/after test has been run on this PC, so treat the effect as unconfirmed.

## Words that are not on the cheat sheet

| Say | Instead of | What you get |
|---|---|---|
| "State the invariants" | "make sure it's solid" | What must always be true, such as `packed_tokens <= budget` |
| "Degenerate and boundary cases" | "edge cases" | Empty lists, 0, one item, line endings, odd characters |
| "Fail fast, no silent fallbacks" | "handle errors" | No `except: return []` that hides the bug |
| "Characterization test" | "add tests first" | Locks what old code does now, before you change it |
| "Assert the behavior, not the mock" | "write unit tests" | Tests that really fail when the feature breaks |
| "Falsify this hypothesis" | "is this the bug?" | It looks for evidence against your theory |
| "Pre-mortem: it failed in 3 months, top 3 causes" | "any risks?" | Concrete ways it breaks |
| "Separate what you read from what you infer" | "are you sure?" | Guesses are marked as guesses |
| "Delta only" | "show me the new version" | Only what changed |
| "Offline-deterministic" | "reliable tests" | No network, clock or random numbers |

## Ways of working from people who publish theirs

- **Let it interview you.** Harper Reed: "Ask me one question at a time", until the spec is clear. Good when each answer changes the next question.
- **Spec first, then code in small steps.** Addy Osmani keeps the two apart.
- **"Use red/green TDD."** Simon Willison: the test must be seen failing before the fix. A broken import is not that failure.
- **Load evidence just in time.** Anthropic: give an agent file names and searches, not whole files.
- **Test an AI judge against a person.** Hamel Husain: an expert marks answers pass or fail with a reason, and the judge must agree with them before you trust it.

## A master prompt for another chat

The form Mason approved on 2026-12-27:

1. The goal, and what "done" means in things you can check.
2. What is already decided, so it is not asked again.
3. Phases, each with its own check, and a measurement before anything changes.
4. Which decisions stay with Mason, asked as one numbered list.
5. Limits: what not to touch, cost, privacy.

## Sources

- Reynolds & McDonell, [Prompt Programming for Large Language Models](https://arxiv.org/abs/2102.07350) (2021): a short task name can beat worked examples
- Anthropic: [prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) · [context engineering for agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
- [Harper Reed's workflow](https://harper.blog/2025/02/16/my-llm-codegen-workflow-atm/) · [Addy Osmani's workflow](https://addyosmani.com/blog/ai-coding-workflow/) · [Simon Willison on red/green TDD](https://simonwillison.net/guides/agentic-engineering-patterns/red-green-tdd/) · [Hamel Husain on AI judges](https://hamel.dev/blog/posts/llm-judge/)
- Books and papers: Michael Feathers, *Working Effectively with Legacy Code* (2004), for characterization tests · Gary Klein, "Performing a Project Premortem", Harvard Business Review (2007)
