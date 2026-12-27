# Game design prompts — Platforming and game feel

**Topic:** Game design
**Researched:** 2026-12-25
**Why:** Retrieve professional game design vocabulary and testable AI prompts by task.
**Related:** [[Game-Design-Prompting]]
**Asked as:** platformer prompt · coyote time · jump forgiveness · moving platforms · camera feel

---

## Summary

Maddy Thorson documents forgiveness around jumps. Mark Brown’s Game Maker’s Toolkit lets players adjust controller variables. Squirrel Eiserloh discusses camera shake as a response to accumulated impact.

**Source vocabulary** · [“Coyote Time”](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html)

## Key Findings

JERRY’s original prompts follow. Replace bracketed inputs with project details.

### Jump forgiveness

**Keywords** · coyote time, jump buffering, grounded state, grace window, input consumption

> For [controller], diagram an input just after leaving a ledge and one just before landing. Specify when a queued jump expires or is consumed.

**Playtest or review** · Test both sides of each time boundary and holding jump through landing.

### Movement tuning

**Keywords** · acceleration, braking distance, air control, turnaround, terminal speed

> Compare two [movement] presets at the same top speed. Predict the stop distance and reversal feel. Give a short obstacle course for testing both.

**Playtest or review** · Repeat the same input trace at two frame rates.

### Moving platforms

**Keywords** · relative velocity, momentum transfer, lift boost, detachment, landing tolerance

> Sketch [platform] takeoff while rising, falling and reversing. State which velocity the player inherits and when it is sampled.

**Playtest or review** · Standing still travels with the platform and takeoff never adds velocity twice.

### Camera feel

**Keywords** · dead zone, look-ahead, damping, trauma decay, reduced motion

> For [camera], keep the landing area visible during a fall. Smooth direction reversals and provide an impact cue with shake disabled.

**Playtest or review** · Repeat jump, impact and reversal without losing the avatar.

## Important Details / Gotchas

Tune one parameter per run and record the units. A wider input window can accidentally enable shortcuts.

## Sources

- [Celeste & Forgiveness](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html)
- [Platformer Toolkit by Game Maker's Toolkit](https://gmtk.itch.io/platformer-toolkit)
- [Squirrel Eiserloh — camera effects](https://media.gdcvault.com/gdc2016/Presentations/Eiserloh_Squirrel_JuicingYourCameras.pdf#page=62)

## How This Applies to Mason's Projects

For JERRY Companion, compare the feel of two braking profiles on the same wet street. See [[Game-Design-Prompting]] for related tasks.
