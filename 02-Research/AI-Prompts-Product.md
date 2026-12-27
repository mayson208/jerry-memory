# Product management and UX — professional AI prompts

**Topic:** Professional AI prompts
**Researched:** 2026-12-25
**Why:** Find precise language for product brief, ux interviews, usability studies, game prototyping.
**Related:** [[Professional-AI-Prompting]]
**Asked as:** product brief · user interview questions · usability study

---

## Summary

Google’s product examples link feature requests to deals and adoption data. Nielsen Norman Group describes interview planning and design critique. Unity grounds assistance in scene context. Synthetic responses cannot establish customer demand.

**Published wording** · [“first 30 days”](https://cloud.google.com/gemini/resources/prompt-guide) — Bound the observation window so launches can be compared.

## Key Findings

Original prompt adaptations by task. Replace bracketed inputs and use the check before accepting the result.

### Product brief

**Keywords** · problem statement, user story, success metric, scope, non-goal

> Turn [requests] into a one-page product brief. Link each need to an excerpt, specify a measurable outcome and defer one tempting extra.

**Check** · Count distinct customers rather than mentions.

### UX interviews

**Keywords** · critical incident, neutral probe, leading question, recall, follow-up

> Ask about the last time [task] failed. Produce five neutral questions and one follow-up about workarounds. Remove implied solutions.

**Check** · A participant can disagree with the premise.

### Usability studies

**Keywords** · task scenario, completion criterion, moderator bias, recovery, observation

> Write a usability task for [prototype] without naming controls. Define observable completion and when a moderator may intervene.

**Check** · Try it without revealing the navigation path.

### Game prototyping

**Keywords** · scene hierarchy, component, game state, play mode, frame budget

> Inspect [scene] and propose the smallest playable interaction. Identify responsible objects and test enter, cancel and repeat in play mode.

**Check** · No duplicate listeners after restarting.

## Important Details / Gotchas

The quoted fragment comes from the linked source. Keywords include related professional vocabulary. The examples and checks are JERRY’s adaptations, with no benchmark or endorsement implied.

## Sources

- [Prompt guide for Gemini Agent · Google Cloud](https://cloud.google.com/gemini/resources/prompt-guide)
- [AI for UX: Getting Started - NN/G](https://www.nngroup.com/articles/ai-ux-getting-started/)
- [The In-Editor AI Assistant: Ask, Plan, and Agent Modes Explained · Unity](https://unity.com/blog/unity-ai-assistant-ask-plan-agent-mode-explained)

## How This Applies to Mason's Projects

Search JERRY for “Product brief problem statement” to retrieve a single example. Browse [[Professional-AI-Prompting|all niches]].
