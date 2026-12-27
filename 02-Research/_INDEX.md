# Research Index

> One line for every note in this folder: what it answers, in the words someone would ask it with.
> For people, and for adding a note. To look something up, use the `jerry-brain` skill: this page is long.
> A test checks that every note has a line.

---

| Topic | Notes | What is in it |
|---|---:|---|
| [[#Agent skills & Claude Code]] | 4 | Skills to install, what streamers use, how this lookup works |
| [[#Movement shooter: engine, moves & maps]] | 6 | Which engine, moves with numbers, how to code and test them, map design, props and lights |
| [[#Roblox]] | 1 | Limits, saves, sales, cheaters, and asking Studio Assistant |
| [[#Blender: models, animation & light]] | 8 | Modeling, animation, checks, lighting, memory |
| [[#Vehicles: general]] | 5 | Car workflow, styles, paint, engine sounds |
| [[#Vehicles: one car each]] | 14 | Sizes, lamps, sound and details per car |
| [[#ASCII & drawing in code]] | 9 | Letter art, edges, glow, motion, people |
| [[#Retrieval, memory & tokens]] | 5 | Search, false answers, caching, MCP tools |
| [[#Professional AI prompts]] | 1 | Exact words and ways of working |
| [[#Windows & desktop apps]] | 2 | Changing how Windows looks, web pages as apps |
| [[#Ideas researched]] | 1 | What to build next |

## Agent skills & Claude Code
- [[Game-and-3D-Agent-Skills]] — game design and 3D modeling skills to install for Claude Code or Codex: game-loop, game-visuals, game-feel, glossary; how xQc builds games and models with Tripo and Blender; plan for our own yoink
- [[xQc-Vibe-Coding-Skills]] — the skills xQc made on vibe coding streams (yoink, observe, enhance, hypercook, sweatshop, zerg, swarm), hill climb loop with a fresh auditor, which to copy
- [[Agent-Skills-Shortlist]] — popular and past-week agent skills, audits, and which ones fit JERRYBOT and Blender
- [[Claude-Code-Local-Research-Lookup]] — how the jerry-brain skill and its UserPromptSubmit hook work, install and token budget

## Movement shooter: engine, moves & maps
- [[Game-Engine-for-a-1v1-Movement-Shooter]] — which game engine for a competitive 1v1 movement shooter (FPS): Unity with Photon Fusion vs Unreal, Godot and s&box; netcode, lag, anti-cheat, cost, token use, grungy anime look
- [[Movement-Moves-Library]] — movement mechanics for a movement shooter or platformer: dash, air dash, dash down, slide, wall run, wall jump, momentum and speed building, GunZ K-style animation cancels, starting numbers, what Mason likes
- [[Movement-Code-and-Testing]] — how to code and test a character controller: fixed ticks, input buffering, tuning sliders, frame rate independence, movement tests, gray room, example code in Unity, online netcode with Photon Fusion, fake lag, hit rewind
- [[Deadlock-New-York-Map-Art-and-Layout]] — Deadlock (Valve) New York map, the Cursed Apple: art style, lighting, color palette, architecture, buildings, map layout, vertical routes, and what to use in our grungy 1v1 arena
- [[Map-Small-Details-and-Prop-Placement]] — make a game map feel real: very small details, set dressing, naturally placed props and clutter, environment storytelling, grime and trash logic, real Tokyo street sizes, scatter and physics drop in Blender, keeping fights readable
- [[Map-Light-Fixtures-and-Night-Lighting]] — different light fixtures for game maps: street lamps, lanterns, bulbs, vending machines, signs, neon, windows; colors, heights, spacing, night scene lighting, Unity URP lights, cookies and shadows

## Roblox
- [[Roblox-Design-Prompting]] — make a Roblox game: player saves (data stores), game passes and developer products, cheaters and remote events, streaming, phone controls and UI, funnels, limits, and prompts for Studio Assistant

## Blender: models, animation & light
- [[Blender-Model-Design-Fundamentals]] — quad topology, modifier stack order, Object vs UV coordinates, EEVEE Next vs Cycles
- [[Blender-Animation-Fundamentals-and-Prompting]] — rig and armature basics, keyframes, walk cycle and idle loops, squash and stretch, NLA and glTF export
- [[Blender-Model-QA-and-Polish-Prompting]] — words for model defects (z-fighting, shading seams, flipped normals) and prompts for a polish pass
- [[Blender-Effects-and-Prompting-Workflows]] — effects map (Geometry Nodes, shaders, volumetrics, compositor), `bpy` and MCP prompting, Blender 4.0–5.0 API traps
- [[Blender-Dramatic-Character-and-Drop-Lighting]] — dramatic rim, key and spot lighting for characters and product reveals
- [[Blender-Neon-and-Selective-Emission-Terms]] — neon signs, and glow or bloom on some objects only: emission, light linking
- [[Blender-Memory-Running-Several-at-Once]] — how much RAM and graphics memory one, two or more Blender renders in parallel take on Mason's PC
- [[Occluded-Screen-Spill-and-Volumetric-Monitor-Lighting]] — light from a computer monitor or phone screen seen from behind: screen spill, volumetric light cone, bezel glow, in Blender and Three.js

## Vehicles: general
- [[Car-Model-Creation-Skill-and-QA-Checklist]] — the two-part car modeling workflow and its headless checks before any render
- [[Car-Specs-Best-Selling-vs-Social-Media-Builds]] — factory specs against viral builds for nine cars: stance, wheels, widebody
- [[Retro-JDM-Style-Car-Modeling-Design]] — retro JDM look: cel-shaded cyan outline, widebody proportions, period wheels
- [[Automotive-CGI-and-Ferrari-F40-Lighting]] — studio car renders: softbox, drop lighting, paint reflections
- [[Companion-Traffic-Car-Engine-Sounds]] — free engine sound recordings and licenses for the cars driving past JERRY's window

## Vehicles: one car each
- [[Aston-Martin-DB12-Specs-Lighting-Details]] — DB12 sizes, sound, lamps and small details
- [[BMW-G82-G80-M4-Specs-Lighting-Details]] — BMW M4 and M3 sizes, sound, lamps and small details
- [[Ferrari-F40-Engine-and-Exhaust-Acoustics]] — F40 twin-turbo V8 and triple exhaust sound
- [[Ferrari-F40-Micro-Details-and-Realistic-Texturing]] — F40 materials, carbon weave, vents and PBR textures
- [[Ferrari-F40-Modelling-Reference]] — published sizes, shape checklist, brakes and sources for the F40 build
- [[Ford-Mustang-Shelby-GT500-S550-Specs-Lighting-Details]] — Mustang GT500 sizes, sound, lamps and small details
- [[Kia-Soul-SK3-GT-Line-Specs-Lighting-Details]] — Kia Soul sizes, sound, lamps and small details
- [[Nissan-350Z-Z33-Specs-Lighting-Details]] — Nissan 350Z sizes, sound, lamps and small details
- [[Nissan-GTR-R35-Specs-Lighting-Details]] — Nissan GTR R35 sizes, sound, lamps and small details
- [[Porsche-911-GT3-RS-992-Specs-Shape-and-Story]] — Porsche 911 GT3 RS 992: dimensions, measured body points, aero parts, wing and DRS, headlights, engine, lap time
- [[Toyota-GR-Supra-A90-Specs-Lighting-Details]] — Toyota Supra A90 sizes, sound, lamps and small details
- [[Toyota-GR86-FA24-Engine-Parts-and-Motion]] — Toyota GR86 and Subaru BRZ engine (FA24, FA20 boxer): every moving part, crank, pistons, rods, valves, cams, timing chain, sizes, firing order, how to animate it
- [[Toyota-GR86-Interior-and-Recaro-Seat-Sizes]] — Toyota GR86 cabin, screen and steering wheel sizes, Recaro Pole Position seat dimensions, what was not found
- [[Toyota-MR2-SW20-Turbo-Specs-Lighting-Details]] — Toyota MR2 sizes, sound, lamps and small details

## ASCII & drawing in code
- [[ASCII-Art-Mastery-Hub]] — how veteran ASCII, ANSI, demoscene and shader masters build crisp 3D textmode art; 5-pillar architecture and GPU upgrade playbook
- [[Drawing-People-in-Code-Hands-and-Faces]] — how to draw people, hands and faces in code
- [[ASCII-Animation-in-Python]] — how glowing 3D ASCII art is made, reference breakdown, learning order, starter lessons
- [[ASCII-Edge-Extraction-DoG-Sobel-and-ETF]] — why petals merge and dark walls vanish in ASCII shaders: multi-buffer depth Laplacian, normal creases, XDoG, Acerola Sobel voting and Edge Tangent Flow
- [[ASCII-Shape-Vectors-and-Directional-Crunch]] — sharp sub-cell ASCII character matching: Alex Harri 6D shape vectors, max-normalized internal and external neighbor contrast crunch, O(1) 512x512 GPU LUT
- [[ASCII-ANSI-Composition-Negative-Space-and-Palettes]] — classic ANSI and textmode art rules: 1-cell subtractive black moats between overlapping shapes, 3-stop value grouping, semantic per-material character ramps
- [[ASCII-MSDF-Glyphs-and-Black-Floor-Bloom]] — crisp rotated or tiny ASCII letters and neon glow on pure black: NumPy Euclidean SDF/MSDF font atlases, fwidth AA, white-hot core desaturation and black-floor bloom
- [[ASCII-Temporal-Coherence-Surface-Flow-and-Anime-VFX]] — stop ASCII flicker and the shower-door effect: 3D prev_vp motion reprojection, Ghibli wind streamlines, optical-flow anime fight video and Yutapon impact frames
- [[ASCII-UI-Filters-and-Professional-Looks]] — studio-grade ASCII UI filters, look presets and micro-controls: dual-ink neon, P31 CRT phosphor, Rutt-Etra oscilloscope trace, structural code-weave typography, and two-tone Risograph ink print with zero backdrop pixels

## Retrieval, memory & tokens
- [[Hybrid-Search-BM25-vs-RRF]] — why keyword search beat equal-weight fusion with vector search and embeddings; weighted RRF and rerank
- [[RAG-Abstention-and-False-Hits]] — a chatbot that makes things up when the notes hold no answer: hallucination, off-topic and unanswerable questions, saying "I don't know"
- [[Token-Budgeted-Context-Packing]] — fit more context into fewer tokens; lost in the middle, score-cliff cutoffs, chars/4 drift on code
- [[MCP-Tool-Design-and-Query-Formulation]] — MCP server tool descriptions, tool schema cost, how LLMs write search queries
- [[Claude-Prompt-Caching-and-Context-Layering]] — prompt caching with the Claude API: prefix order, cost math, cache-busting bugs

## Professional AI prompts
- [[High-Specificity-Prompting-Keywords]] — write a better professional prompt: exact words for code, tests, debugging and honesty, how known developers work with AI, and the form of a master prompt

## Windows & desktop apps
- [[Desktop-Window-for-a-Web-App]] — show a web page as a Windows desktop app: pywebview and WebView2 vs PyQt WebEngine vs Edge, measured
- [[Windows-11-Bubble-and-Mac-Style-UI]] — make the Windows 11 taskbar a floating bubble or Mac-style dock: Windhawk, MyDockFinder, Seelen UI, anti-cheat risk, update breakage, 23H2 end of support

## Ideas researched
- [[Next-Project-Options]] — what to build after JERRY's room: racing game with learning drivers, plus five alternatives
