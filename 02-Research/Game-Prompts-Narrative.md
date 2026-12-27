# Game design prompts — Puzzles and interactive narrative

**Topic:** Game design
**Researched:** 2026-12-25
**Why:** Retrieve professional game design vocabulary and testable AI prompts by task.
**Related:** [[Game-Design-Prompting]]
**Asked as:** puzzle design · branching dialogue · quest logic · hint system

---

## Summary

Clara Fernández-Vara treats puzzle design as a contract with the player. ink’s writing guide shows how choices branch and reconnect while keeping state.

**Source vocabulary** · [“all the necessary information”](https://www.gdcvault.com/play/1013851/puzzle-writing-best)

## Key Findings

JERRY’s original prompts follow. Replace bracketed inputs with project details.

### Puzzle clues

**Keywords** · deduction chain, prerequisite, affordance, clue placement, solution space

> Work backward from [solution]. Pair every inference with an observable clue and identify any assumption requiring outside knowledge.

**Playtest or review** · Ask a new player to explain the solution without seeing the design notes.

### Hint systems

**Keywords** · hint ladder, nudge, reveal, stuck state, opt-in

> Write three optional hints for [puzzle]. Direct attention first, explain the relationship second and disclose the action only on request.

**Playtest or review** · The first hint leaves the key deduction intact.

### Branching dialogue

**Keywords** · knot, divert, gather, flag, reactivity

> Outline [conversation] with two choices rejoining at one scene. Record one state change per choice and a later line that acknowledges it.

**Playtest or review** · Read both routes for references to events the player never saw.

### Quest logic

**Keywords** · quest state, prerequisite, fail forward, softlock, fallback

> Make a transition table for [quest]. Include arriving early, losing the item and leaving midway. Give a recovery path for each.

**Playtest or review** · Reach a valid ending after every interruption.

## Important Details / Gotchas

Trace the least informed route. The writer already knows the answer.

## Sources

- [GDC Vault - Puzzle Writing: Best Practices](https://www.gdcvault.com/play/1013851/puzzle-writing-best)
- [ink/Documentation/WritingWithInk.md at master · inkle/ink · GitHub](https://github.com/inkle/ink/blob/master/Documentation/WritingWithInk.md)
- [Writing web-based interactive fiction with ink](https://www.inklestudios.com/ink/web-tutorial/)

## How This Applies to Mason's Projects

Make a garage mystery solvable even if the player visits the office last. See [[Game-Design-Prompting]] for related tasks.
