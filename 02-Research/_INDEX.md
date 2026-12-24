# Research Index

> One line for every note in this folder: what it answers, in the words someone would ask it with.
> The automatic suggestions (`skills/jerry-brain`) match a message against the note's name, its title and this line,
> so a note without a line is hard to find. A test checks that every note has one.

---

## Retrieval, prompting & tokens
- [[Hybrid-Search-BM25-vs-RRF]] — why keyword search beat equal-weight fusion with vector search and embeddings; weighted RRF and rerank
- [[RAG-Abstention-and-False-Hits]] — a chatbot that makes things up when the notes hold no answer: hallucination, off-topic and unanswerable questions, saying "I don't know"
- [[Token-Budgeted-Context-Packing]] — fit more context into fewer tokens; lost in the middle, score-cliff cutoffs, chars/4 drift on code
- [[MCP-Tool-Design-and-Query-Formulation]] — MCP server tool descriptions, tool schema cost, how LLMs write search queries
- [[Claude-Prompt-Caching-and-Context-Layering]] — prompt caching with the Claude API: prefix order, cost math, cache-busting bugs
- [[High-Specificity-Prompting-Keywords]] — precise engineering terms that sharpen prompts
- [[Agent-Skills-Shortlist]] — popular and past-week agent skills, audits, and which ones fit JERRYBOT and Blender
- [[Claude-Code-Local-Research-Lookup]] — how the jerry-brain skill and its UserPromptSubmit hook work, install and token budget

## Blender: models, animation & light
- [[Blender-Model-Design-Fundamentals]] — quad topology, modifier stack order, Object vs UV coordinates, EEVEE Next vs Cycles
- [[Blender-Animation-Fundamentals-and-Prompting]] — rig and armature basics, keyframes, walk cycle and idle loops, squash and stretch, NLA and glTF export
- [[Blender-Model-QA-and-Polish-Prompting]] — words for model defects (z-fighting, shading seams, flipped normals) and prompts for a polish pass
- [[Blender-Effects-and-Prompting-Workflows]] — effects map (Geometry Nodes, shaders, volumetrics, compositor), `bpy` and MCP prompting, Blender 4.0–5.0 API traps
- [[Blender-Dramatic-Character-and-Drop-Lighting]] — dramatic rim, key and spot lighting for characters and product reveals
- [[Blender-Neon-and-Selective-Emission-Terms]] — neon signs, and glow or bloom on some objects only: emission, light linking
- [[Blender-Memory-Running-Several-at-Once]] — how much RAM and graphics memory one, two or more Blender renders in parallel take on Rachel's PC

## Desktop & web apps
- [[Desktop-Window-for-a-Web-App]] — show a web page as a Windows desktop app: pywebview and WebView2 vs PyQt WebEngine vs Edge, measured

## Vehicles: general
- [[Car-Model-Creation-Skill-and-QA-Checklist]] — the two-part car modeling workflow and its headless checks before any render
- [[Car-Specs-Best-Selling-vs-Social-Media-Builds]] — factory specs against viral builds for nine cars: stance, wheels, widebody
- [[Retro-JDM-Style-Car-Modeling-Design]] — retro JDM look: cel-shaded cyan outline, widebody proportions, period wheels
- [[Automotive-CGI-and-Ferrari-F40-Lighting]] — studio car renders: softbox, drop lighting, paint reflections
- [[Companion-Traffic-Car-Engine-Sounds]] — free engine sound recordings and licenses for the cars driving past JERRY's window

## Vehicles: one car each
- [[Ferrari-F40-Modelling-Reference]] — published sizes, shape checklist, brakes and sources for the F40 build
- [[Ferrari-F40-Engine-and-Exhaust-Acoustics]] — F40 twin-turbo V8 and triple exhaust sound
- [[Ferrari-F40-Micro-Details-and-Realistic-Texturing]] — F40 materials, carbon weave, vents and PBR textures
- [[Aston-Martin-DB12-Specs-Lighting-Details]] — DB12 sizes, sound, lamps and small details
- [[BMW-G82-G80-M4-Specs-Lighting-Details]] — BMW M4 and M3 sizes, sound, lamps and small details
- [[Ford-Mustang-Shelby-GT500-S550-Specs-Lighting-Details]] — Mustang GT500 sizes, sound, lamps and small details
- [[Kia-Soul-SK3-GT-Line-Specs-Lighting-Details]] — Kia Soul sizes, sound, lamps and small details
- [[Nissan-350Z-Z33-Specs-Lighting-Details]] — Nissan 350Z sizes, sound, lamps and small details
- [[Nissan-GTR-R35-Specs-Lighting-Details]] — Nissan GTR R35 sizes, sound, lamps and small details
- [[Toyota-GR-Supra-A90-Specs-Lighting-Details]] — Toyota Supra A90 sizes, sound, lamps and small details
- [[Toyota-MR2-SW20-Turbo-Specs-Lighting-Details]] — Toyota MR2 sizes, sound, lamps and small details

## Ideas researched
- [[Next-Project-Options]] — what to build after JERRY's room: racing game with learning drivers, plus five alternatives
- [[ASCII-Animation-in-Python]] — how glowing 3D ASCII art is made, reference breakdown, learning order, starter lessons
