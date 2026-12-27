# AI agents and retrieval — professional AI prompts

**Topic:** Professional AI prompts
**Researched:** 2026-12-25
**Why:** Find precise language for rag search, context budget, model evaluation, agent testing.
**Related:** [[Professional-AI-Prompting]]
**Asked as:** agent testing prompt · RAG prompt · model evaluation prompt

---

## Summary

Anthropic’s Applied AI team describes retrieving context “just in time”. Hamel Husain grounds evaluation in expert judgments. Use those approaches separately for retrieval and grading.

**Published wording** · [“just in time”](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — Fetch the relevant passage when the task calls for it.

## Key Findings

Original prompt adaptations by task. Replace bracketed inputs and use the check before accepting the result.

### RAG search

**Keywords** · query expansion, exact identifier, evidence span, citation, abstention

> Search [question] using its exact identifier first. Try one synonym if needed. Return the shortest supporting passage and location or report insufficient evidence.

**Check** · The passage answers the actual question.

### Context budget

**Keywords** · working set, context window, compaction, unresolved question, pointer

> Compress [thread] into 120 words. Keep decisions, rejected options with reasons, open work and paths to evidence.

**Check** · A new agent can resume without guessing the next step.

### Model evaluation

**Keywords** · binary rubric, gold label, false positive, false negative, disagreement

> Evaluate [answers] against [expert labels] for unsupported claims. Give pass or fail, one offending span and a disagreement table.

**Check** · Keep calibration examples separate from held-out cases.

### Agent testing

**Keywords** · persona, scenario matrix, tool choice, stop condition, side effect

> Design six synthetic requests for [agent] varying user intent and available evidence. Specify expected tool, forbidden action and when to stop.

**Check** · Include one request needing no tools and one needing clarification.

## Important Details / Gotchas

The quoted fragment comes from the linked source. Keywords include related professional vocabulary. The examples and checks are JERRY’s adaptations, with no benchmark or endorsement implied.

## Sources

- [Effective context engineering for AI agents \ Anthropic](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
- [Using LLM-as-a-Judge For Evaluation: A Complete Guide – Hamel’s Blog](https://hamel.dev/llm-judge/)
- [Red/green TDD - Agentic Engineering Patterns - Simon Willison's Weblog](https://simonwillison.net/guides/agentic-engineering-patterns/red-green-tdd/)

## How This Applies to Mason's Projects

Search JERRY for “RAG search query expansion” to retrieve a single example. Browse [[Professional-AI-Prompting|all niches]].
