# Roblox game design prompts — Tycoon simulator and economy

**Topic:** Roblox
**Researched:** 2026-12-25
**Why:** Retrieve professional roblox game design vocabulary and testable AI prompts by task.
**Related:** [[Roblox-Design-Prompting]]
**Asked as:** Roblox tycoon · Roblox simulator · Roblox currency

---

## Summary

Creator Hub connects progression to future actions. Economy events distinguish currency sources from sinks and require server logging in a published experience.

**Source vocabulary** · [“progression engine”](https://create.roblox.com/docs/production/game-design/core-loops)

## Key Findings

JERRY’s original prompts follow. Replace bracketed inputs with project details.

### Tycoon

**Keywords** · generator, collector, purchase pad, payback period, plot ownership

> Design two production branches for [plot]. Calculate the time to afford each upgrade and recover its price from incremental income. Include a storage limit.

**Playtest or review** · Try buying while nearly full and switching plot owners.

### Simulator

**Keywords** · capacity, collection rate, sell zone, travel overhead, rebirth

> Model [gather and sell loop] with walking time included. Compare capacity versus speed upgrades over five trips. Explain what resets on rebirth.

**Playtest or review** · A faster gathering rate should not erase travel time.

### Currency balance

**Keywords** · currency faucet, recurring sink, balance distribution, inflation, spending velocity

> Use [ledger] to compare currency earned and removed by progression band. Isolate event bonuses and one-time starter grants before changing prices.

**Playtest or review** · Reconcile totals with balances and report sample size.

### Economy instrumentation

**Keywords** · AnalyticsService, economy event, Source, Sink, transaction type

> Map [actions] to server-confirmed economy events. Give currency, amount, ending balance and category. Emit only after a successful change.

**Playtest or review** · Cancelled purchases and retries never double-count. Verify on a published test experience.

## Important Details / Gotchas

Keep simulated balances separate from observed analytics. Mark all invented rates as assumptions.

## Sources

- [Core loops — Roblox](https://create.roblox.com/docs/production/game-design/core-loops)
- [Balance virtual economies — Roblox](https://create.roblox.com/docs/production/game-design/balance-virtual-economies)
- [Economy events — Roblox](https://create.roblox.com/docs/production/analytics/economy-events)

## How This Applies to Mason's Projects

Compare two garage layouts at identical earnings per repair. See [[Roblox-Design-Prompting]] for related tasks.
