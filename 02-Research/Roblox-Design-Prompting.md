# Roblox game design — professional AI prompting

**Topic:** Roblox
**Researched:** 2026-12-25
**Why:** Retrieve professional roblox game design vocabulary and testable AI prompts by task.
**Related:** [[Roblox-Prompts-Studio]] · [[Roblox-Prompts-Genres]] · [[Roblox-Prompts-Progression]] · [[Roblox-Prompts-Onboarding]]
**Asked as:** Roblox prompts · Roblox game design

---

## Summary

32 original prompts across eight topics. Select one task and its check. Source fragments are marked and linked. A specialist design term may come from a talk or manual rather than a published AI prompt.

## Key Findings

- [[Roblox-Prompts-Studio|Studio Assistant and Luau]] — Explorer inspection, Luau feature brief, Procedural building, Assistant revision.
- [[Roblox-Prompts-Genres|Obby racing and multiplayer genres]] — Obby, Racing, Round survival, Roleplay.
- [[Roblox-Prompts-Progression|Tycoon simulator and economy]] — Tycoon, Simulator, Currency balance, Economy instrumentation.
- [[Roblox-Prompts-Onboarding|First session analytics and discovery]] — FTUE, Funnel events, Retention, Discovery.
- [[Roblox-Prompts-Controls|Mobile UI and interaction]] — Cross-platform input, Responsive HUD, Contextual interaction, Controller navigation.
- [[Roblox-Prompts-Multiplayer|Social systems and server rules]] — Cooperative play, Matchmaking, Remote events, Studio playtest.
- [[Roblox-Prompts-World|Streaming NPCs and performance]] — Open world streaming, NPC pathfinding, Performance profiling, Device coverage.
- [[Roblox-Prompts-Live|Persistence monetization and LiveOps]] — Player saves, Pass design, Developer products, Live events.

### Studio workflow

- [Roblox’s Assistant examples](https://create.roblox.com/docs/assistant/prompt-engineering) use concrete spatial constraints such as “within 30 studs” and selection scope such as “each of the selected parts”. Couple both with an observable outcome.
- [Roblox staff demonstrated](https://devforum.roblox.com/t/check-out-the-generative-ai-stream-and-let-us-know-your-best-prompts/3215844) separate passes for textures, materials and scene effects with Slim_Fandango and beastoftheeast0. Keep those passes independently reversible.
- [Creator Hub’s funnel guide](https://create.roblox.com/docs/production/analytics/funnel-events) distinguishes LogOnboardingFunnelStepEvent from LogFunnelStepEvent. Choose the player journey before naming the event.

### Worked example — garage tycoon

> Inspect the selected garage plot without editing. Identify who owns each vehicle lift. Plan one free repair that pays for a tool upgrade. Show exactly when the server awards currency, what the owner sees on touch and what a visiting player sees. Test simultaneous claims, a departing owner and a rejoin. List assumptions separately.

Combine [[Roblox-Prompts-Progression#Tycoon]], [[Roblox-Prompts-Multiplayer#Remote events]] and [[Roblox-Prompts-Live#Player saves]].

## Important Details / Gotchas

No example has been validated in a playable project here. Treat suggested parameters as experiments. Never report simulated outcomes as observed player behavior.

## Sources

- [[Game-Design-Prompting]]
- [[Professional-AI-Prompting]]

## How This Applies to Mason's Projects

For a small first pass, provide the current mechanic, one player problem and one constraint. Ask for one reversible change and one test before investing in production art.
