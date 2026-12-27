# Game engine for a 1v1 movement shooter

**Topic:** Movement shooter: engine, moves & maps
**Researched:** 2026-12-26
**Why:** Pick an engine for a hyper-competitive 1v1 shooter with very fast movement and a grungy anime look, built by one developer with an AI agent on a limited token budget.
**Related:** [[Movement-Moves-Library]] · [[Movement-Code-and-Testing]] · [[Game-and-3D-Agent-Skills]] · [[Next-Project-Options]]
**Asked as:** which game engine · Unity or Unreal · best engine for a shooter · make a 1v1 shooter · create a movement shooter · Photon Fusion · netcode

## Answer first
**Unity 6.7 LTS with Photon Fusion 2.** The hard part is fast movement and hits that feel fair online. Fusion has client prediction and lag compensation built in, and the code is plain C#. It should also use the fewest tokens over the whole game.

**Status:** recommended 2026-12-26; Mason started the project from it. No engine was installed or tested during this research.

## Engines compared
| Engine | For | Against | Token cost (judgment) |
|---|---|---|---|
| Unity + Fusion | Prediction and lag-compensated hits built in; C#, easy to write and test as text | Movement and art style are ours to build | Lowest overall |
| Unreal 5 | Best graphics; its standard character movement has networking and prediction | Custom networked movement means C++. Mover and Network Prediction are experimental, and so is Substrate toon shading (5.8). Visual scripts are hard for an agent to edit | Highest |
| Godot 4 | Free (MIT), small readable files, closest to Python | Rollback comes from the community add-on netfox. No released competitive shooter on it was found | Lowest per edit, higher overall |
| s&box (Source 2) | Shooter-friendly; standalone Steam release without royalties | Released April 2026, so new and less documented | High |

## Networking
- Fusion lag compensation works in **Server Mode and Host Mode** only, not Shared Mode.
- Prototype in Host Mode. Ranked matches should run on a neutral server, because a player who hosts has an advantage.
- Write movement for Fusion's tick from day one. Adding online play later could mean a rewrite.
- STRAFTAT is a fast Unity duel shooter hosted by players. Its Steam forum has complaints about cheaters and host advantage.

## Cost
- Unity Personal: free under $200K a year in revenue and funding.
- Fusion: free up to 100 players online at once, one app per account, by Photon's pricing page as shown in search. Check before launch.
- Easy Anti-Cheat: free through Epic Online Services, with a Unity plugin.
- Ranked servers cost extra. Not priced yet.

## Look
Hard two-tone shadows, rough ink outlines, dirty hand-painted textures, halftone grit. Keep enemies bright and clean against grimy maps so the style never hides a player.

## Build order
1. One gray room: run, slide, wall-jump, air control. Fun by itself before anything else.
2. Two players and one gun, tested with fake lag. **Go/no-go:** if it does not feel fair at about 80 ms, rethink the networking before making maps or characters.
3. One small piece of map in the final art style.

## Keeping token use low
- Put speed, jump, slide and gravity on sliders, so Mason tunes the feel by playing.
- Automatic checks before screenshots.
- One feature per chat; a short status file in the repo carries the context.
- Ready-made animations, sounds and placeholder models first.
- One agent, one task. After two failed fixes, stop and find the cause.
- First version: one map, one gun, one character, 1v1 only.

Online play and the anime look will cost the most.

## Limits
Most sources were read as search summaries. Read directly: Fusion lag compensation (partly through a summary) and Unity pricing. No measured token comparison between engines was found, so that column is judgment.

## Sources
- https://doc.photonengine.com/fusion/current/manual/advanced/lag-compensation
- https://ai.photonengine.com/pricing
- https://unity.com/pricing
- https://discussions.unity.com/t/unity-6-7-lts-is-now-available/1743329
- https://www.strayspark.studio/blog/mover-2-0-vs-character-movement-component-ue5-7-2026
- https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-engine-5-8-release-notes
- https://github.com/foxssake/netfox
- https://www.gamingonlinux.com/2026/03/facepunch-signed-a-license-with-valve-to-allow-standalone-releases-from-sandbox
- https://easy.ac/
- https://steamcommunity.com/app/2386720/discussions/0/603020634641978243/
- https://steamcommunity.com/app/2386720/discussions/0/715612604938096689/
