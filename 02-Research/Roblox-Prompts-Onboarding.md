# Roblox game design prompts — First session analytics and discovery

**Topic:** Roblox
**Researched:** 2026-12-25
**Why:** Retrieve professional roblox game design vocabulary and testable AI prompts by task.
**Related:** [[Roblox-Design-Prompting]]
**Asked as:** Roblox retention · Roblox analytics · Roblox first session · Roblox discovery

---

## Summary

Roblox describes onboarding as the opening minutes. Its funnel tools track ordered steps. Discovery guidance asks creators to represent real gameplay accurately.

**Source vocabulary** · [“First-Time User Experience”](https://create.roblox.com/docs/production/game-design/onboarding)

## Key Findings

JERRY’s original prompts follow. Replace bracketed inputs with project details.

### FTUE

**Keywords** · spawn orientation, first action, first reward, tutorial skip, time to value

> Plan [opening minute] with a visible goal, playable action and useful reward. Remove each instruction the environment already communicates.

**Playtest or review** · Observe a first-time mobile player without coaching.

### Funnel events

**Keywords** · step index, event trigger, completion condition, session, drop-off

> Map spawn → first pickup → first delivery → upgrade to confirmed events. Define how retry, skip and reconnect affect each step.

**Playtest or review** · Walk both normal and skipped routes and compare the event sequence.

### Retention

**Keywords** · D1 retention, cohort, return motive, baseline, confound

> Compare [new player cohorts] over matching observation windows. Separate traffic source and device. Suggest one reason to return based on unfinished creative work.

**Playtest or review** · Avoid artificial penalties for missing a day. Label untested explanations.

### Discovery

**Keywords** · thumbnail, promise, qualified play, audience fit, metadata

> Draft three thumbnails and titles around [actual mechanic]. For each identify the playable moment that delivers the promise and how soon it occurs.

**Playtest or review** · Remove any depicted feature absent from the live build.

## Important Details / Gotchas

A drop in the funnel identifies where to investigate. It cannot establish why somebody quit.

## Sources

- [Onboarding — Roblox](https://create.roblox.com/docs/production/game-design/onboarding)
- [Funnel events — Roblox](https://create.roblox.com/docs/production/analytics/funnel-events)
- [Discovery — Roblox](https://create.roblox.com/docs/discovery)
- [Boost Your Discovery by Building Games People Want to Play - Announcements - Developer Forum · Roblox](https://devforum.roblox.com/t/boost-your-discovery-by-building-games-people-want-to-play/4779042/1)

## How This Applies to Mason's Projects

Check if players can reach their first repair without opening a menu. See [[Roblox-Design-Prompting]] for related tasks.
