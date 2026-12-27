# Software engineering — professional AI prompts

**Topic:** Professional AI prompts
**Researched:** 2026-12-25
**Why:** Find precise language for requirements, architecture, regression testing, code review.
**Related:** [[Professional-AI-Prompting]]
**Asked as:** code review prompt · architecture prompt · regression test prompt · requirements prompt

---

## Summary

Harper Reed starts with “Ask me one question at a time”. Addy Osmani separates specification from implementation. Simon Willison uses “red/green TDD” to require a demonstrable failure before a fix.

**Published wording** · [“Ask me one question at a time”](https://harper.blog/2025/02/16/my-llm-codegen-workflow-atm/) — Use when the next decision depends on the last answer.

## Key Findings

Original prompt adaptations by task. Replace bracketed inputs and use the check before accepting the result.

### Requirements

**Keywords** · discovery, acceptance criteria, non-goals, constraints, open questions

> Interview me about [feature]. Ask only the next question that changes scope. Finish with three observable acceptance tests.

**Check** · No inferred requirement becomes a decision.

### Architecture

**Keywords** · design options, dependency boundary, trade-off, rollback, decision record

> Compare two ways to add [feature] within [constraints]. Recommend one and identify the condition that would reverse your choice.

**Check** · Each option names a concrete cost.

### Regression testing

**Keywords** · red/green TDD, failing fixture, assertion, minimal patch, regression suite

> Reproduce [bug] in a focused test. Show the expected failure, patch the cause, rerun the test and affected suite.

**Check** · A broken import does not prove the bug.

### Code review

**Keywords** · diff, invariant, call site, counterexample, severity

> Review [diff] for broken invariants. For each finding give a triggering input, affected caller and file location. Omit style nits.

**Check** · Trace one input through the changed path.

## Important Details / Gotchas

The quoted fragment comes from the linked source. Keywords include related professional vocabulary. The examples and checks are JERRY’s adaptations, with no benchmark or endorsement implied.

## Sources

- [My LLM codegen workflow atm · Harper Reed's Blog](https://harper.blog/2025/02/16/my-llm-codegen-workflow-atm/)
- [My LLM coding workflow going into 2026 · AddyOsmani.com](https://addyosmani.com/blog/ai-coding-workflow/)
- [Red/green TDD - Agentic Engineering Patterns - Simon Willison's Weblog](https://simonwillison.net/guides/agentic-engineering-patterns/red-green-tdd/)

## How This Applies to Mason's Projects

Search JERRY for “Requirements discovery” to retrieve a single example. Browse [[Professional-AI-Prompting|all niches]].
