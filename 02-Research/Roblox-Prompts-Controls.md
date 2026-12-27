# Roblox game design prompts — Mobile UI and interaction

**Topic:** Roblox
**Researched:** 2026-12-25
**Why:** Retrieve professional roblox game design vocabulary and testable AI prompts by task.
**Related:** [[Roblox-Design-Prompting]]
**Asked as:** Roblox mobile controls · Roblox HUD · Roblox controller

---

## Summary

Creator Hub separates actions from device bindings, documents UI constraints and provides contextual proximity prompts. Studio simulation is a first pass.

**Source vocabulary** · [“Input Action System”](https://create.roblox.com/docs/input)

## Key Findings

JERRY’s original prompts follow. Replace bracketed inputs with project details.

### Cross-platform input

**Keywords** · action binding, PreferredInput, gamepad, keyboard, touch

> Map [actions] to phone, keyboard and controller. Update displayed hints when the active device changes without cancelling the current action.

**Playtest or review** · Switch from touch to a connected controller mid-round.

### Responsive HUD

**Keywords** · UIScale, UISizeConstraint, UIAspectRatioConstraint, anchor point, safe area

> Lay out [HUD] for narrow phones and wide displays. Keep rewards visible above thumb controls and preserve icon aspect ratios.

**Playtest or review** · Test long translated labels and the smallest supported viewport.

### Contextual interaction

**Keywords** · ProximityPrompt, ActionText, ObjectText, hold duration, activation distance

> Design [repair station] prompts for two adjacent objects. Identify the target and action clearly and specify cancellation on walking away.

**Playtest or review** · Approach from both sides and confirm which station activates.

### Controller navigation

**Keywords** · focus order, selection, back action, modal, focus restoration

> Trace opening [shop], selecting an item, cancelling and returning to gameplay using only a gamepad. Restore focus to the invoking button.

**Playtest or review** · No focus trap, accidental purchase or hidden selection.

## Important Details / Gotchas

Test final legibility and touch reach on a real device when available.

## Sources

- [Input — Roblox](https://create.roblox.com/docs/input)
- [Size modifiers and constraints — Roblox](https://create.roblox.com/docs/ui/size-modifiers)
- [Proximity prompts — Roblox](https://create.roblox.com/docs/ui/proximity-prompts)
- [Studio testing modes — Roblox](https://create.roblox.com/docs/studio/testing-modes)

## How This Applies to Mason's Projects

Test whether the repair button overlaps steering on a small phone. See [[Roblox-Design-Prompting]] for related tasks.
