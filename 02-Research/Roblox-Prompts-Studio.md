# Roblox game design prompts — Studio Assistant and Luau

**Topic:** Roblox
**Researched:** 2026-12-25
**Why:** Retrieve professional roblox game design vocabulary and testable AI prompts by task.
**Related:** [[Roblox-Design-Prompting]]
**Asked as:** Roblox Studio assistant · Luau script · Roblox building

---

## Summary

Creator Hub gives an actual Assistant instruction, “Add a prompt that lets the player interact with it.” Supply the target class, path and expected outcome to remove ambiguity.

**Source vocabulary** · [“Use instance names exactly”](https://create.roblox.com/docs/assistant/prompt-engineering)

## Key Findings

JERRY’s original prompts follow. Replace bracketed inputs with project details.

### Explorer inspection

**Keywords** · instance path, class name, hierarchy, selection, dependency

> Inspect [selected Model] and report its full path, descendants that handle interactions and missing dependencies. Stop before modifying anything.

**Playtest or review** · Check names and capitalization against Explorer.

### Luau feature brief

**Keywords** · ModuleScript, LocalScript, Script, ownership, interface

> Plan [feature] in Luau. Map existing script paths to responsibilities. Separate input and presentation from authoritative decisions. State exactly which files change.

**Playtest or review** · Each responsibility has one owner and a test.

### Procedural building

**Keywords** · pivot, local space, stud spacing, bounding box, idempotence

> Generate a plan to place lamps along [Model] at [spacing] studs using its local axis. Keep endpoints clear and refresh only generated children.

**Playtest or review** · Rotate the model, resize it and run twice. Count duplicates.

### Assistant revision

**Keywords** · selection scope, preservation constraint, rollback, diff, acceptance test

> Revise only [selected gate] so it opens once per interaction. Preserve appearance and unrelated scripts. Summarize the change and one way to undo it.

**Playtest or review** · Trigger twice and confirm one handler per activation.

## Important Details / Gotchas

The example paths below are placeholders. Have Assistant inspect Explorer before suggesting changes. Avoid duplicate scripts on repeated runs.

## Sources

- [Assistant prompt guide and examples — Roblox](https://create.roblox.com/docs/assistant/prompt-engineering)
- [Assistant for Studio — Roblox](https://create.roblox.com/docs/assistant/guide)
- [Check out the generative AI stream and let us know your best prompts! - Roblox Staff - Developer Forum · Roblox](https://devforum.roblox.com/t/check-out-the-generative-ai-stream-and-let-us-know-your-best-prompts/3215844)

## How This Applies to Mason's Projects

Keep generated garage signage in a dedicated container so reruns preserve hand edits. See [[Roblox-Design-Prompting]] for related tasks.
