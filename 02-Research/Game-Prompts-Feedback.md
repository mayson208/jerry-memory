# Game design prompts — Audio accessibility and feedback

**Topic:** Game design
**Researched:** 2026-12-25
**Why:** Retrieve professional game design vocabulary and testable AI prompts by task.
**Related:** [[Game-Design-Prompting]]
**Asked as:** game audio cues · adaptive music · accessible game UI · colorblind mode

---

## Summary

Game Accessibility Guidelines recommends alternatives to sound-only information. FMOD describes parameter conditions that drive music transitions.

**Source vocabulary** · [“no essential information”](https://gameaccessibilityguidelines.com/ensure-no-essential-information-is-conveyed-by-sounds-alone/?trk=article-ssr-frontend-pulse_little-text-block)

## Key Findings

JERRY’s original prompts follow. Replace bracketed inputs with project details.

### Audio cues

**Keywords** · earcon, priority, masking, directionality, visual equivalent

> Map [events] to distinct cues. When three overlap, prioritize the urgent one and design a matching visual signal.

**Playtest or review** · Play muted and still identify the urgent event.

### Adaptive music

**Keywords** · transition region, intensity parameter, crossfade, loop point, hysteresis

> Score [scene] with exploration and danger states. Define separate enter and exit thresholds plus a minimum hold to prevent rapid switching.

**Playtest or review** · Hover around the threshold and listen for repeated restarts.

### Accessible UI

**Keywords** · contrast, redundant encoding, scalable text, color independence, focus indicator

> Audit [HUD] for information carried only by color. Add shape or text equivalents and specify behavior at the largest supported font.

**Playtest or review** · Read status in grayscale without clipping.

### Input accessibility

**Keywords** · remapping, toggle alternative, hold duration, simultaneous input, action prompt

> List actions in [controls] requiring repeated taps or simultaneous holds. Propose equivalent single-action alternatives and update displayed prompts.

**Playtest or review** · Finish the tutorial using only remapped controls.

## Important Details / Gotchas

Keep essential information available even when an effect is disabled.

## Sources

- [Ensure no essential information is conveyed by sounds alone – Game Accessibility Guidelines](https://gameaccessibilityguidelines.com/ensure-no-essential-information-is-conveyed-by-sounds-alone/)
- [Basic – Game Accessibility Guidelines](https://gameaccessibilityguidelines.com/basic/)
- [FMOD - Glossary](https://www.fmod.com/docs/studio/glossary.html)

## How This Applies to Mason's Projects

Give the low-fuel sound an equivalent dashboard indicator. See [[Game-Design-Prompting]] for related tasks.
