# Research Index

> One line for every note in this folder: what it answers, in the words someone would ask it with.
> For people, and for adding a note. To look something up, use the `jerry-brain` skill: this page is long.
> A test checks that every note has a line.

---

| Topic | Notes | What is in it |
|---|---:|---|
| [[#Agent skills & Claude Code]] | 5 | Skills to install, what streamers use, how this lookup works, testing rules files |
| [[#Movement shooter: engine, moves & maps]] | 6 | Which engine, moves with numbers, how to code and test them, map design, props and lights |
| [[#Roblox]] | 5 | Limits, heist games and the casino rule, SAO MMO stats and classes, weapon and armor 3D models, multi-floor maps |
| [[#Blender: models, animation & light]] | 7 | Animation, checks, lighting, memory |
| [[#Vehicles: general]] | 5 | Car workflow, tires, styles, paint, engine sounds |
| [[#Vehicles: one car each]] | 13 | Sizes, lamps, sound and details per car |
| [[#ASCII & drawing in code]] | 8 | Letter art, edges, glow, motion, people |
| [[#Retrieval, memory & tokens]] | 1 | Search, false answers, tokens |
| [[#Professional AI prompts]] | 1 | Exact words and ways of working |
| [[#Windows & desktop apps]] | 4 | How Mason wants app screens, changing how Windows looks, web pages as apps, game tweaks |
| [[#YouTube Shorts]] | 1 | What does well, upload rules, pay |
| [[#Ideas researched]] | 1 | What to build next |

## Agent skills & Claude Code
- [[Game-and-3D-Agent-Skills]] — game design and 3D modeling skills to install for Claude Code or Codex: game-loop, game-visuals, game-feel, glossary; how xQc builds games and models with Tripo and Blender; plan for our own yoink
- [[xQc-Vibe-Coding-Skills]] — the skills xQc made on vibe coding streams (yoink, observe, enhance, hypercook, sweatshop, zerg, swarm), hill climb loop with a fresh auditor, which to copy
- [[Agent-Skills-Shortlist]] — which public agent skills are installed, their safety audits, what was skipped, and whether skills help
- [[Claude-Code-Local-Research-Lookup]] — how the jerry-brain skill and its UserPromptSubmit hook work, install and token budget
- [[Testing-Agent-Rules-Files]] — does a CLAUDE.md or AGENTS.md file help: studies, six tools that test it, a clean Claude or Codex run, how many runs, cost

## Movement shooter: engine, moves & maps
- [[Game-Engine-for-a-1v1-Movement-Shooter]] — which game engine for a competitive 1v1 movement shooter (FPS): Unity with Photon Fusion vs Unreal, Godot and s&box; netcode, lag, anti-cheat, cost, token use, grungy anime look
- [[Movement-Moves-Library]] — movement mechanics for a movement shooter or platformer: dash, air dash, dash down, slide, wall run, wall jump, momentum and speed building, GunZ K-style animation cancels, starting numbers, what Mason likes
- [[Movement-Code-and-Testing]] — how to code and test a character controller: fixed ticks, input buffering, tuning sliders, frame rate independence, movement tests, gray room, example code in Unity, online netcode with Photon Fusion, fake lag, hit rewind
- [[Deadlock-New-York-Map-Art-and-Layout]] — Deadlock (Valve) New York map, the Cursed Apple: art style, lighting, color palette, architecture, buildings, map layout, vertical routes, and what to use in our grungy 1v1 arena
- [[Map-Small-Details-and-Prop-Placement]] — make a game map feel real: very small details, set dressing, naturally placed props and clutter, environment storytelling, grime and trash logic, real Tokyo street sizes, scatter and physics drop in Blender, keeping fights readable
- [[Map-Light-Fixtures-and-Night-Lighting]] — different light fixtures for game maps: street lamps, lanterns, bulbs, vending machines, signs, neon, windows; colors, heights, spacing, night scene lighting, Unity URP lights, cookies and shadows

## Roblox
- [[Roblox-Design-Prompting]] — make a Roblox game: player saves (data stores), game passes and developer products, cheaters and remote events, streaming, phone controls and UI, funnels, limits, and prompts for Studio Assistant
- [[Roblox-SAO-MMO-Stats-Classes-and-Systems]] — make a Sword Art Online style MMO in Roblox: retention and conversion stats, comparable MMO numbers, good vs bad features, three-class Switch combat, server memory and netcode limits
- [[Roblox-Weapon-and-Armor-3D-Modeling]] — model and rig Roblox MMO weapons and armor in Blender: 0.28 m stud scale, triangle and texture budgets, sword Motor6D, Massless traps, modular R15 plates vs skinned coats
- [[Roblox-MMO-Map-Creation-and-Streaming]] — build multi-floor Roblox MMO maps and boss rooms: multi-Place Universe split, Smooth Terrain vs modular MeshParts, CollisionFidelity, CanQuery camera traps, and StreamingMode rules
- [[Roblox-Heist-and-Luxury-Life-Games]] — Roblox heist and rich life games compared: Project Larp, Sneaky Thief, Jailbreak, Notoriety, player counts, casino and gambling rules, ratings, reaching players under 16

## Blender: models, animation & light
- [[Blender-Animation-Fundamentals-and-Prompting]] — rig and armature basics, keyframes, walk cycle and idle loops, squash and stretch, NLA and glTF export
- [[Blender-Model-QA-and-Polish-Prompting]] — words for model defects (z-fighting, shading seams, flipped normals) and prompts for a polish pass
- [[Blender-Version-Traps-and-Unity-Export]] — Python errors after the change to Blender 4 and 5 (sockets, fcurves, compositor, glare), glow code that works, painted look, baking, and FBX export from Blender to Unity
- [[Blender-Dramatic-Character-and-Drop-Lighting]] — dramatic rim, key and spot lighting for characters and product reveals
- [[Blender-Neon-and-Selective-Emission-Terms]] — neon signs, and glow or bloom on some objects only: emission, light linking
- [[Blender-Memory-Running-Several-at-Once]] — how much RAM and graphics memory one, two or more Blender renders in parallel take on Mason's PC
- [[Occluded-Screen-Spill-and-Volumetric-Monitor-Lighting]] — light from a computer monitor or phone screen seen from behind: screen spill, volumetric light cone, bezel glow, in Blender and Three.js

## Vehicles: general
- [[Car-Model-Creation-Skill-and-QA-Checklist]] — the car modeling workflow and its script that checks size, outline, wheels and materials before any render
- [[Car-Tire-and-Rim-Fit]] — make a tire fill its rim: no gap or black ring at the lip, rim width in mm, stretched tires, and the check that measures every wheel
- [[Retro-JDM-Style-Car-Modeling-Design]] — our cartoon car style (navy sheet, cyan outlines), the list of finished cars with sizes, and known mods, widebody kits and wheels for each
- [[Automotive-CGI-and-Ferrari-F40-Lighting]] — realistic car renders: paint that looks like plastic, glitter or stucco, clear coat values, studio light panels, wet floor
- [[Companion-Traffic-Car-Engine-Sounds]] — free engine sound recordings and licenses for the cars driving past JERRY's window

## Vehicles: one car each
- [[Aston-Martin-DB12-Specs-Lighting-Details]] — DB12 sizes, engine sound, carbon ceramic brakes, paint and details
- [[BMW-G82-G80-M4-Specs-Lighting-Details]] — BMW M4 and M3 sizes, engine sound and rasp, CSL tail lights and details
- [[Ferrari-F40-Engine-and-Exhaust-Acoustics]] — F40 twin-turbo V8 and triple exhaust sound
- [[Ferrari-F40-Modelling-Reference]] — F40 sizes, shape checklist, brakes, materials, carbon weave and small details for the build
- [[Ford-Mustang-Shelby-GT500-S550-Specs-Lighting-Details]] — Mustang GT500 sizes, engine sound (firing order, main note, supercharger whine) and details
- [[Kia-Soul-SK3-GT-Line-Specs-Lighting-Details]] — Kia Soul sizes, engine sound, and how to light a boxy car
- [[Nissan-350Z-Z33-Specs-Lighting-Details]] — Nissan 350Z sizes, DE against HR engine, sound, hood and details
- [[Nissan-GTR-R35-Specs-Lighting-Details]] — Nissan GT-R R35 sizes, engine sound, round tail lights and details
- [[Porsche-911-GT3-RS-992-Specs-Shape-and-Story]] — Porsche 911 GT3 RS 992: dimensions, measured body points, aero parts, wing and DRS, headlights, engine, lap time
- [[Toyota-GR-Supra-A90-Specs-Lighting-Details]] — Toyota Supra A90 sizes, engine sound, fake vents and details
- [[Toyota-GR86-FA24-Engine-Parts-and-Motion]] — Toyota GR86 and Subaru BRZ engine (FA24, FA20 boxer): every moving part, crank, pistons, rods, valves, cams, timing chain, sizes, firing order, how to animate it
- [[Toyota-GR86-Interior-and-Recaro-Seat-Sizes]] — Toyota GR86 cabin, screen and steering wheel sizes, Recaro Pole Position seat dimensions, what was not found
- [[Toyota-MR2-SW20-Turbo-Specs-Lighting-Details]] — Toyota MR2 sizes, differences between revisions, engine sound and details

## ASCII & drawing in code
- [[ASCII-Art-Mastery-Hub]] — letter art start page: how glowing 3D letters are made, what worked and what did not in Asciimuse, which note to read
- [[Drawing-People-in-Code-Hands-and-Faces]] — how to draw people, hands and faces in code
- [[ASCII-Edge-Extraction-DoG-Sobel-and-ETF]] — outlines and folds in letter art: why petals merge and walls vanish, and which slash to draw, with tuned values
- [[ASCII-Shape-Vectors-and-Directional-Crunch]] — choose letters by shape for sharp pictures: six circles, contrast inside and against neighbours
- [[ASCII-ANSI-Composition-Negative-Space-and-Palettes]] — calm a noisy letter picture: dark gap behind shapes, five steps of light, letter sets per material
- [[ASCII-MSDF-Glyphs-and-Black-Floor-Bloom]] — sharp turned or small letters and glow that keeps black black, with tuned values
- [[ASCII-Temporal-Coherence-Surface-Flow-and-Anime-VFX]] — letter art in motion: stop flicker, letters along a body, plan for video and fight clips
- [[ASCII-UI-Filters-and-Professional-Looks]] — looks for letter art: neon, code, terminal, words, ink on paper, with the values Asciimuse uses

## Retrieval, memory & tokens
- [[Hybrid-Search-BM25-vs-RRF]] — keyword search against embeddings and hybrid search, measured on this vault; reranking, false answers and saying "I don't know", saving tokens

## Professional AI prompts
- [[High-Specificity-Prompting-Keywords]] — write a better professional prompt: exact words for code, tests, debugging and honesty, how known developers work with AI, and the form of a master prompt

## Windows & desktop apps
- [[Desktop-Window-for-a-Web-App]] — show a web page as a Windows desktop app: pywebview and WebView2 vs PyQt WebEngine vs Edge, measured
- [[Mason-UI-Gold-Standard]] — how Mason wants app screens: strict grid, black and white, a live landscape of points; colors, sizes, fonts and what Mason said
- [[Windows-11-Bubble-and-Mac-Style-UI]] — make the Windows 11 taskbar a floating bubble or Mac-style dock: Windhawk, MyDockFinder, Seelen UI, anti-cheat risk, update breakage, 23H2 end of support
- [[PC-Game-Tweaks-What-Works-and-How-to-Test]] — which Windows tweaks for more FPS do nothing, how many runs a fair test needs, PresentMon, rival optimizers

## YouTube Shorts
- [[YouTube-Shorts-What-Works-and-Upload-Rules]] — which YouTube Shorts do best at the end of 2026, by subject and length; whether automatic uploads are allowed, what gets a channel closed, what Shorts pay, API traps

## Ideas researched
- [[Next-Project-Options]] — what to build next: five GitHub portfolio ideas (cheat detector first), a racing game with learning drivers, and more
