# Game design prompts — Progression and strategy systems

**Topic:** Game design
**Researched:** 2026-12-25
**Why:** Retrieve professional game design vocabulary and testable AI prompts by task.
**Related:** [[Game-Design-Prompting]]
**Asked as:** game economy · upgrade pacing · progression system · roguelike builds

---

## Summary

Machinations models resources moving between producers, stores and consumers. Roblox’s economy guidance also considers the effect of temporary events.

**Source vocabulary** · [“Sources and Sinks”](https://machinations.io/docs/framework-basics)

## Key Findings

JERRY’s original prompts follow. Replace bracketed inputs with project details.

### Resource flow

**Keywords** · source, sink, pool, conversion, net flow

> Map [resources] to producers, storage and spending. Simulate three turns from [opening balance]. Mark every assumption and show the accounting.

**Playtest or review** · Opening plus inflows minus outflows matches closing.

### Upgrade pacing

**Keywords** · power curve, milestone, cost ramp, time to upgrade, diminishing returns

> Using [earn rates], calculate time to the first three upgrades for novice and experienced players. Recompute income after each purchase.

**Playtest or review** · Include a player who spends on an optional item first.

### Strategy balance

**Keywords** · trade-off, snowball, comeback, positive feedback, counter strategy

> Play out [opening] against two responses using [rules]. Identify when the leader becomes unreachable and test one recovery mechanic.

**Playtest or review** · A deliberate early loss should not become the best opening.

### Roguelike builds

**Keywords** · synergy, stacking rule, build diversity, run seed, dead pick

> Draft four modifiers around [verb]. State additive versus multiplicative stacking and show the strongest pair on a fixed seed.

**Playtest or review** · Test duplicate items, reversed pickup order and an unlucky start.

## Important Details / Gotchas

Simulations expose assumptions. They cannot substitute for player behavior.

## Sources

- [Framework basics - Machinations Docs](https://machinations.io/docs/framework-basics)
- [MDA: A Formal Approach to Game Design and Game Research](https://www.cs.northwestern.edu/~hunicke/pubs/MDA.pdf#page=1)
- [Balance virtual economies — Roblox](https://create.roblox.com/docs/production/game-design/balance-virtual-economies)

## How This Applies to Mason's Projects

Compare buying tires early with saving for a faster engine. See [[Game-Design-Prompting]] for related tasks.
