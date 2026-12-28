# Game and 3D skills for AI agents

**Topic:** Agent skills & Claude Code
**Researched:** 2026-12-26
**Why:** Which ready-made skills and habits help when building games and 3D models with Claude Code or Codex.
**Related:** [[Game-Engine-for-a-1v1-Movement-Shooter]] · [[xQc-Vibe-Coding-Skills]] · [[Agent-Skills-Shortlist]] · [[Blender-Model-QA-and-Polish-Prompting]] · [[Car-Model-Creation-Skill-and-QA-Checklist]]
**Asked as:** skills for game design · skills for 3D modeling · game creation skill · skill files for making games · which game skills should I install

## Answer first
Take four: `game-loop`, `game-visuals` and `game-feel` from the gamedev-skills pack, and `game-glossary` from xqcstack. Build our own `yoink` for matching a 3D reference. xQc made no game design or modeling skill that could be found; the methods below are what can be copied.

**Status:** nothing installed or built yet. Waiting for Mason's yes. Since then a pack of Unity skills went in on 2026-12-26. Its `craft-game-floors` covers the game loop, look and feel too, so compare it with these four before adding them.

## Ready-made game skills worth taking
Read, not run or installed. Stars read 2026-12-26.

| Repo | Commit | Stars | Take |
|---|---|---:|---|
| gamedev-skills/awesome-gamedev-agent-skills (Apache-2.0) | 2edd54a | 18,289 | `game-loop`, `game-visuals`, `game-feel`; later `level-design`, `game-docs`. Skip the rest of the 83 |
| achimala/dream-loop (MIT) | 9bddb90 | 2,900 | Borrow the idea: make a target image first, then match it, three rounds and stop. Written around ChatGPT plans |
| lucifertrj/xqcstack (MIT) | a1f7f03 | 58 | `game-glossary` only: rendering, materials and game-feel terms |
| teovg/xqc-ai-game-studio (MIT) | 60bdab6 | 6 | Skip: large dashboard, installs itself through a pasted prompt |

## How xQc builds games and models
Checked 2026-12-26 by searching the ten Dec 9 to 24 VOD transcripts for files, repos, templates and 3D terms, then reading the main hits.

- **No xQc-made game design or modeling skill found.** The closest is enhance (visuals). A viewer suggested separate PBR, Blender and character skills on Dec 19 (05:27); xQc answered by saving the visual prompt as one skill.
- **A game-dev prompt translator from GitHub** (Dec 13, VOD 2957890644, 05:01 and 05:08). A guest gave xQc a link: paste it, talk for five minutes, and it rewrites the idea in a game developer's words. xQc used it on a 3D hill-climb racer. The transcript never names the repo, and a search did not find it.
- **Tripo** (Dec 17, VOD 2961588394). Bought a Pro plan at 04:59, asked for it through MCP, then at 08:58 made Tripo 3.5 the modeling standard for that game. Models looked too low-poly before.
- **Modeling loop:** reference, Blender through MCP, PBR, then hill climb with a fresh auditor (Dec 17, 03:43).
- **Art style:** 20 styles, each only the character on a small square of ground (Dec 19, 04:51). Cheap to compare.
- **Balancing:** simulate an expert, a good newcomer and a weak newcomer, then tune between them (Dec 19, 09:14).
- **Tips read out from viewers, not shown to work:** high-poly in Blender then bake; retopologize generated meshes; five-angle turnaround before image-to-3D, because one front photo has no depth; conform faces to the MetaHuman template mesh.
- MetaHuman results were called terrible more than once.

## Plan for our own yoink (3D)
1. Reference first: a five-angle sheet, not one front photo.
2. Write down the traits to match, and what is different on purpose.
3. Build, then render from the same camera every round.
4. A fresh agent sees only the reference and the render, and lists differences.
5. Fix them. Keep the new version only if it beats the last best one. Stop after 4 rounds.
6. At most three Blender jobs at a time. Test it on one car, with and without the skill.

## Sources
- https://github.com/gamedev-skills/awesome-gamedev-agent-skills
- https://github.com/achimala/dream-loop
- https://github.com/lucifertrj/xqcstack
- https://github.com/teovg/xqc-ai-game-studio
- https://github.com/ctlst/xqc-vibe-coding (stream transcripts, automatic, may mishear)
