# Roblox SAO MMO: stats, three-class combat and what kills retention

**Topic:** Roblox
**Researched:** 2026-12-28
**Why:** Concrete platform benchmarks, comparable Sword Art Online RPG numbers, three-class combat rules and MMO netcode limits before building our Roblox SAO MMO.
**Related:** [[Roblox-Design-Prompting]] · [[Roblox-Weapon-and-Armor-3D-Modeling]] · [[Roblox-MMO-Map-Creation-and-Streaming]]
**Asked as:** Roblox MMO · Sword Art Online · MMO classes · Roblox retention stats · MMO combat and netcode

---

## Answer first

Roughly 80% of Roblox sessions run on mobile, and discovery favors RPGs holding 30%+ Day 1 retention, 14%+ Day 7 retention, and 15 to 25 minute sessions. Split floors across separate Places (`20–30` players per overworld floor, `1–6` per `ReserveServer` boss room) instead of one crowded server. Replace "kill 15 boars" bandit-beater quests with parry, dodge, stagger and SAO `Switch` threat swaps across your three classes, and validate hits on the server with `Blockcast` plus bounded ping rewind.

No Roblox MMO has been built from this note yet. Platform limits and tracker numbers were checked on 2026-12-28.

## Platform and comparable MMO numbers

- **Platform scale (2025–2026):** 127M to 144M average daily active users (DAU). Device split holds near **~80% mobile**, **~17% PC**, and **~3% console**. Any MMO hotbar, UI or triangle budget that ignores phones cuts off four-fifths of Roblox traffic.
- **Creator share and DevEx (from Sept 5, 2025):** Developers keep **70%** of in-experience game pass and developer product Robux. Standard DevEx pays **`$0.0038` per Earned Robux** (`30,000 R$ = $114` minimum cash-out), rising to **`$0.0054` per Earned Robux** (`+42%`) on eligible spend from verified U.S. 18+ players.

| Metric | All-Roblox Median | Healthy MMO / RPG Target | Top RPG Tier |
|---|---:|---:|---:|
| Day 1 retention (`ForwardD1Retention`) | ~10.3% | **30%–35%** | 35%+ |
| Day 7 retention | ~3%–5% | **14%–18%** | 18%+ |
| Day 30 retention | ~1%–2% | **6%–8%** | 8%+ |
| Average session length | 7.5–9.8 min | **15–25 min** | 25+ min |
| Unique payer conversion | ~1%–2% | **2%–5%** | 6%–8% |

| Comparable Roblox Action-MMO | Lifetime Visits | All-Time Peak CCU | What worked or failed |
|---|---:|---:|---|
| *Deepwoken* | ~1.67B | 62,422 | Skill-based parry, posture and dodge loop keeps melee tense without mindless stat bloat |
| *World // Zero* | ~456.3M | 64,763 | Hub + instanced dungeon flow, clear class roles, 3–4 skill buttons that play cleanly on phones |
| *Swordburst 2* | ~156.7M | 5,245 | Classic SAO floor climb and visible boss-drop sword prestige |
| *Swordburst 3* | ~33.2M | 21,476 | Big Feb 2024 launch peak, then steep drop from repetitive "bandit-beater" kill quests, flat click-spam combat, and long floor build droughts |

## Good things to have vs bad things to have

| System | Good to have (build this) | Bad to have (avoid this) | Why it matters in live play |
|---|---|---|---|
| Early game (FTUE) | Playable sword fight within **45 seconds**, contextual prompts, first mini-boss inside **5 minutes** | Forced dialogue cutscenes or walking errands before combat | If D1 sits below 20%, players are quitting before reaching the core loop |
| Quest loop | Floor clearing milestones: scout ruin, break boss seal, craft key, bounty hunt with telegraphed elites | **"Bandit-beater" loop** ("kill 15 boars, turn in, kill 20 wolves") | No. 1 retention killer across *Swordburst 3* and Roblox anime RPGs |
| Combat depth | `450–700 ms` enemy telegraphs, `180–220 ms` parry window, directional dodge, stagger bar, SAO **`Switch`** | Unreactable instant hits, infinite M1 stun-lock, pure DPS stat checks | Lets skilled under-geared players survive and makes co-op boss fights interactive |
| Controls & HUD | M1 + Block/Parry + Dodge + **`Switch` + 4 Sword Skill slots**; small closable menus | 10-key PC MMO hotbars, permanent screen banners, unclosable popups | 10 buttons cover a phone screen; cluttered HUDs fail mobile playtests |
| Loot & progression | Horizontal weapon perks + mastery + deterministic boss tokens alongside `2%–5%` rare drops | Pure `0.1%` RNG walls or exponential stat scaling per floor | Exponential scaling makes Floor 1 friends hit for `1` damage and splits parties |
| Monetization | Cosmetic blade skins/auras, extra bank & build slots, guild emblems, cosmetic mounts | Selling top-DPS weapons, armor stats, or PvP power for Robux | Buying power destroys SAO floor-boss prestige and collapses D30 retention |
| Trading & economy | Two-player locked confirmation + server data pre-check + smithing/repair Col sinks | Dropping tradable items in the 3D world or saving trades with `SetAsync` | Dropped items get stolen by teleporters; unguarded saves cause item duplication |

## Three-class SAO setup (solo-viable + party synergy)

A traditional MMO "pure healer" fails on Roblox because solo players quit when no party is queued. Every class needs **at least 75% of top solo clear speed**, differentiated by posture damage, range, threat and how it feeds the **SAO `Switch`** mechanic:

| Class Archetype | Weapon Feel | Solo & Party Job | Starting Numbers (tune in playtests) |
|---|---|---|---|
| **1. Vanguard** (Frontline / Heavy or Sword-Shield) | Heavy Sword, Mace or Bastard Sword | Holds boss aggro (`2.5×` threat multiplier), breaks boss posture (`1.6×` stagger), opens `Switch` windows off parries | HP `1.30×`, base DPS `0.88×`, parry window `220 ms`, guard counter staggers elites |
| **2. Duelist** (Burst / Agile Melee) | 1H Straight Sword, Rapier or Dual Blades | High single-target burst and `Switch` execution chains; fragile posture if caught mid-combo | HP `1.00×`, base DPS `1.15×`, parry window `180 ms`, dash i-frames `200 ms`, `+30%` damage on staggered bosses |
| **3. Striker / Arcanist** (Mid-Range / Control & Sustain) | Spear, Scythe or Chakram/Spellblade | `14–28 stud` reach, pulls/groups mobs, interrupts ranged totems, triggers party barrier or lifesteal **by landing hits** | HP `0.95×`, base DPS `0.95×`, AoE pull radius `18 studs`, party sustain pulse `8%–12%` max HP on combo finisher |

- **SAO `Switch` rule:** When Fighter A parries or lands a Sword Skill final hit and presses `Switch`, nearby party member B gets a `2.0 s` tag prompt. Triggering it swaps boss threat to B, gives A a `0.6 s` i-frame backstep to recover stamina, and boosts B's opening Sword Skill stagger and damage by `+25%`.

## MMO netcode, matchmaking and server budgets

- **Memory budgets:** Roblox allocates server memory around **`6.25 GiB + 100 MiB × max_players`**. Keep client total memory under **`1.1–1.3 GB`** so 3 GB RAM phones survive crowded hubs.
- **Remote limits:** Clients share an approximate **`500 requests/s` cap per remote type**. `UnreliableRemoteEvent` silently drops payloads over **`1,000 bytes`**—pack transient movement/VFX sync into a Luau `buffer` (`12–32 bytes`) and keep hits, loot, trades and saves on standard `RemoteEvent` (`<= 20 Hz` per client).
- **Server-authoritative melee hits:** Never use `.Touched` on fast blades (skips thin targets between ticks and spams physics contacts), and never trust a client claiming `"I hit Boss"`. Play swing + slash trail locally at `0 ms`, send `{skillId, clientTime, aimYaw}` to the server, check cooldown/stamina/state, rewind enemy bounding boxes by `min(playerPing + 60 ms, 220 ms)`, and test `workspace:Blockcast` within `weapon_reach + 5 studs`.
- **Cross-server parties & dungeons:** `MemoryStoreService` game quota is **`64 KB + 1.2 KB × CCU`** (with an 8-day downward traceback), **`1,000 + 120 × CCU` request units/min**, **`32 KB` max per entry**, and `45-day` (`3,888,000 s`) max TTL. Matchmake via one elected coordinator or jittered polling (never a `1 s` loop on every server), spin up boss rooms with `TeleportService:ReserveServer(placeId)`, cache `ReservedServerAccessCode` so crashed party members can rejoin, and use `MessagingService` (`1 KB` max message, `600 + 240 × players` sends/min) only for world-boss or guild broadcasts. Saves, receipts and `NaN` input checks follow [[Roblox-Design-Prompting]].

## When something goes wrong

| What you see | Fix |
|---|---|
| Launch CCU spikes, then 80% vanish by Day 3 | Check onboarding funnel (`LogOnboardingFunnelStepEvent`): cut pre-combat dialogue and replace kill-count quests with milestone objectives |
| Sword swings pass straight through enemies at high attack speed | Replace `.Touched` with server `workspace:Blockcast` / `GetPartBoundsInBox` swept across the swing arc |
| Exploiters wipe whole rooms from spawn | Server accepted target IDs from the client; compute hitboxes on the server and enforce `distance <= reach + 5 studs` |
| VFX or movement updates vanish during 20-player boss phases | `UnreliableRemoteEvent` crossed `1,000 bytes` or `500 req/s`; batch entities into one `buffer` packet at `15–20 Hz` |
| Dungeon queue breaks at 500+ CCU with `RequestThrottled` | Every server polled `MemoryStoreService` every second; use jittered intervals (`3–6 s`) or one coordinator lock |

## Sources

- Analytics & benchmarks: [retention](https://create.roblox.com/docs/production/analytics/retention) · [engagement](https://create.roblox.com/docs/production/analytics/engagement) · [monetization](https://create.roblox.com/docs/production/analytics/monetization) · [dashboard](https://create.roblox.com/docs/production/analytics/analytics-dashboard)
- Earnings & DevEx: [earn on Roblox](https://create.roblox.com/docs/production/earn-on-roblox)
- Networking & cross-server: [UnreliableRemoteEvent](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent) · [MemoryStoreService](https://create.roblox.com/docs/cloud-services/memory-stores) · [MessagingService](https://create.roblox.com/docs/cloud-services/cross-server-messaging) · [TeleportService](https://create.roblox.com/docs/projects/teleport)
- Performance & spatial queries: [identify performance issues](https://create.roblox.com/docs/performance-optimization/identify) · [raycasting and shapecasting](https://create.roblox.com/docs/workspace/raycasting)
- Comparable game visit & peak CCU trackers (checked 2026-12-28): [Rolimon's game stats](https://www.rolimons.com/games)
