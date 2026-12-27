# Game design prompts — Combat and enemy encounters

**Topic:** Game design
**Researched:** 2026-12-25
**Why:** Retrieve professional game design vocabulary and testable AI prompts by task.
**Related:** [[Game-Design-Prompting]]
**Asked as:** combat design prompt · enemy encounters · boss design · weapon balance

---

## Summary

Kurt Loudy and Jake Campbell describe a combat design that rewards advancing. Adapt the incentive to the desired play style, then check whether enemies and arena geometry support it.

**Source vocabulary** · [“Push Forward Combat”](https://gdcvault.com/play/1024940/Embracing-Push-Forward-Combat-in)

## Key Findings

JERRY’s original prompts follow. Replace bracketed inputs with project details.

### Attack readability

**Keywords** · telegraph, windup, active frames, recovery, punish window

> Describe [attack] in milliseconds from first cue to recovery. Give one visual tell and a defensible response at close and long range.

**Playtest or review** · Mute audio and identify the response before impact.

### Enemy composition

**Keywords** · pressure unit, area denial, ranged threat, priority target, role overlap

> Build a three-enemy encounter for [arena]. Explain how each changes where the player moves. Remove one and predict the difference.

**Playtest or review** · No pair forces simultaneous mutually exclusive dodges.

### Boss design

**Keywords** · phase transition, pattern recognition, vulnerability, escalation, reset

> Teach [boss rule] safely, test it alone, then combine it with a prior move. Keep the original tell readable after the phase change.

**Playtest or review** · A player can explain a loss and name a different response.

### Weapon balance

**Keywords** · time to defeat, effective range, reload downtime, burst damage, opportunity cost

> Compare [weapons] against the same health pool at two ranges. Include missed shots and reloads. Give each weapon a situation where it wins.

**Playtest or review** · Verify shot counts manually at a damage breakpoint.

## Important Details / Gotchas

Record why damage occurred. High difficulty and unreadable attacks can look identical in a death count.

## Sources

- [GDC Vault - Embracing Push Forward Combat in 'DOOM'](https://gdcvault.com/play/1024940/Embracing-Push-Forward-Combat-in)
- [Encounter · The Level Design Book](https://book.leveldesignbook.com/process/combat/encounter)
- [Blockout · The Level Design Book](https://book.leveldesignbook.com/process/blockout)

## How This Applies to Mason's Projects

Prototype one escape route before adding a second threat. See [[Game-Design-Prompting]] for related tasks.
