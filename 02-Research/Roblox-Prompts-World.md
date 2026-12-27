# Roblox game design prompts — Streaming NPCs and performance

**Topic:** Roblox
**Researched:** 2026-12-25
**Why:** Retrieve professional roblox game design vocabulary and testable AI prompts by task.
**Related:** [[Roblox-Design-Prompting]]
**Asked as:** Roblox streaming · Roblox NPC · Roblox pathfinding · Roblox lag

---

## Summary

Creator Hub explains changing client visibility under streaming, blocked paths and MicroProfiler timings. Design for temporarily unavailable scenery and navigation changes.

**Source vocabulary** · [“dynamically load and unload”](https://create.roblox.com/docs/workspace/streaming)

## Key Findings

JERRY’s original prompts follow. Replace bracketed inputs with project details.

### Open world streaming

**Keywords** · StreamingEnabled, stream in, stream out, persistent state, fallback

> Trace a quest marker when [destination] is distant, appears, then leaves the streamed region. Keep quest progress independent of local model visibility.

**Playtest or review** · Travel out and back without duplicate markers or lost progress.

### NPC pathfinding

**Keywords** · PathfindingService, waypoint, blocked path, agent radius, recompute

> Plan a shopkeeper route through [doors]. Replan only for relevant obstructions ahead, limit retries and provide a safe idle fallback.

**Playtest or review** · Block one doorway ahead and another behind the NPC.

### Performance profiling

**Keywords** · MicroProfiler, frame time, spike, CPU budget, baseline capture

> Compare identical [busy plaza] camera paths before and after one optimization. Identify the slowest repeated task and distinguish occasional spikes from sustained load.

**Playtest or review** · Report device and timings. Mark missing measurements untested.

### Device coverage

**Keywords** · Device Emulator, aspect ratio, memory pressure, thermal load, physical device

> Create a test matrix for [map] entering, crossing and leaving a crowded area. Separate emulated layout checks from hardware performance checks.

**Playtest or review** · Repeat on a warmed-up target device before claiming stable performance.

## Important Details / Gotchas

Use frame times and actual hardware evidence. Device emulation alone cannot certify performance.

## Sources

- [Instance streaming — Roblox](https://create.roblox.com/docs/workspace/streaming)
- [Pathfinding — Roblox](https://create.roblox.com/docs/characters/pathfinding)
- [MicroProfiler — Roblox](https://create.roblox.com/docs/performance-optimization/microprofiler)
- [Studio testing modes — Roblox](https://create.roblox.com/docs/studio/testing-modes)

## How This Applies to Mason's Projects

Drive away from the garage and back while tracking its objective marker. See [[Roblox-Design-Prompting]] for related tasks.
