# Game design prompts — Level design and navigation

**Topic:** Game design
**Researched:** 2026-12-25
**Why:** Retrieve professional game design vocabulary and testable AI prompts by task.
**Related:** [[Game-Design-Prompting]]
**Asked as:** level design prompt · blockout prompt · wayfinding · multiplayer map prompt

---

## Summary

The Level Design Book uses a playable blockout to test movement and circulation before expensive art. A path that looks obvious from above may disappear at eye level.

**Source vocabulary** · [“massing, metrics, wayfinding”](https://book.leveldesignbook.com/process/blockout)

## Key Findings

JERRY’s original prompts follow. Replace bracketed inputs with project details.

### Blockout

**Keywords** · grayboxing, player metrics, clearance, traversal time, collision proxy

> Turn [map sketch] into a dimensioned blockout using [avatar height, speed, jump]. Label assumed dimensions and the narrowest passage.

**Playtest or review** · Try the tallest supported avatar and the fastest route.

### Wayfinding

**Keywords** · landmark, sightline, framing, visual hierarchy, breadcrumb

> Trace [route] from spawn. For each fork identify what the player sees, what it implies and how to recover from a wrong turn without a waypoint.

**Playtest or review** · Ask a first-time player to point to the destination at each fork.

### Multiplayer maps

**Keywords** · circulation, choke point, flank route, spawn sightline, rotation time

> Compare [map] from both starts. Time each route to first contact, mark exposed spawns and propose one alternate approach with a cost.

**Playtest or review** · Swap sides and check whether one team still controls every entrance.

### Exploration

**Keywords** · critical path, optional branch, loopback, shortcut, gating

> Add a detour to [area] that previews its reward, teaches a skill and returns near a familiar landmark. Preserve the main route.

**Playtest or review** · Skip the detour and still complete the level.

## Important Details / Gotchas

Test from the playable camera with representative movement speed.

## Sources

- [Blockout · The Level Design Book](https://book.leveldesignbook.com/process/blockout)
- [Circulation · The Level Design Book](https://book.leveldesignbook.com/process/layout/flow/circulation)
- [Encounter · The Level Design Book](https://book.leveldesignbook.com/process/combat/encounter)

## How This Applies to Mason's Projects

Check whether a driver can see the turn before committing to a lane. See [[Game-Design-Prompting]] for related tasks.
