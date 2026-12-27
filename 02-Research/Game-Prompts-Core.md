# Game design prompts — Concepts and core loops

**Topic:** Game design
**Researched:** 2026-12-25
**Why:** Retrieve professional game design vocabulary and testable AI prompts by task.
**Related:** [[Game-Design-Prompting]]
**Asked as:** core loop · game pitch · game concept prompt · rapid game prototype

---

## Summary

Hunicke, LeBlanc and Zubek distinguish rules, the behavior they produce and the experience players feel. MY.GAMES designer Maria Aksyutina asks AI to “Write a brief concept document” before expanding the design.

**Source vocabulary** · [“Mechanics, Dynamics, and Aesthetics”](https://www.cs.northwestern.edu/~hunicke/pubs/MDA.pdf#page=1)

## Key Findings

JERRY’s original prompts follow. Replace bracketed inputs with project details.

### Game pitch

**Keywords** · player fantasy, core verb, hook, constraint, differentiator

> Pitch [idea] in 60 words. Name what I repeatedly do, the constraint that forces a choice and one moment I would describe to a friend.

**Playtest or review** · Remove the setting. Can a tester still distinguish the interaction?

### Core loop

**Keywords** · action, feedback, payoff, reinvestment, replay incentive

> Trace two turns of [loop] as action → visible reaction → changed options. Make turn two a decision rather than the same click for a bigger number.

**Playtest or review** · The second choice changes how the next turn plays.

### Systems design with MDA

**Keywords** · MDA, emergent behavior, dominant strategy, incentive, counterplay

> Apply MDA to [target feeling]. Propose one rule, predict a player tactic and describe how that tactic could undermine the feeling. Change only one variable.

**Playtest or review** · Watch for the predicted tactic without teaching it.

### Rapid prototyping

**Keywords** · graybox, hypothesis, scope cut, placeholder, exit criterion

> Reduce [concept] to a one-room test with one input and one fail state. Name the risk being tested and the observation that would make us drop the mechanic.

**Playtest or review** · Someone can reach the decision without art or narrative.

## Important Details / Gotchas

Start with one rule a player can exploit creatively. A written concept cannot establish fun.

## Sources

- [MDA: A Formal Approach to Game Design and Game Research](https://www.cs.northwestern.edu/~hunicke/pubs/MDA.pdf#page=1)
- [A game designer’s new friend: how to use ChatGPT as a gamedev tool](https://www.gamedeveloper.com/design/a-game-designer-s-new-friend-how-to-use-chatgpt-as-a-gamedev-tool)
- [The In-Editor AI Assistant: Ask, Plan, and Agent Modes Explained · Unity](https://unity.com/blog/unity-ai-assistant-ask-plan-agent-mode-explained)

## How This Applies to Mason's Projects

Test a delivery game where spending fuel on a shortcut leaves less for the return trip. See [[Game-Design-Prompting]] for related tasks.
