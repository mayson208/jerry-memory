# xQc's vibe-coding skills: what they are and which are worth copying

**Category:** AI agents
**Researched:** 2026-12-26
**Why:** Find the skills xQc uses on the December 2026 coding streams and decide which to rebuild for our own work.

## Answer first
xQc dictated a personal set of skills on stream on 2026-12-21 (Twitch VOD 2965387318, 02:06 to 02:18) and reused them on Dec 22 and 24. The one worth copying is **yoink**: match a reference, have a fresh agent look for differences, fix, repeat. **observe** (watch a video) feeds it. No official download was found; the public repos are fan rebuilds.

## The skills
| Skill | What was dictated | Worth it? |
|---|---|---|
| observe | Given a link, use yt-dlp to watch and analyze the video | Yes |
| yoink | Take a reference, "hill climb loop" it, hire a new agent to audit until new agents find no difference. Uses observe for YouTube links | Yes, best one |
| enhance | Run a saved list of visual techniques over the scene (first called juice, then magnify) | Yes, rewritten per tool |
| hypercook | enhance + yoink in one go, in any program | Later; only a combo |
| sweatshop | Office-style dashboard: each agent at a desk with snapshots and progress | Skip; on Dec 22 it repeatedly would not open |
| zerg | Dictated Dec 19 (VOD 2963322763, 05:43): up to 128 sub-agents, max thinking, loop until done | Skip; cost and RAM |
| swarm | Split the job across sub-agents. Began as a spoken shorthand, called a skill on Dec 21 | Only for parts that are truly separate |

The enhance file itself was never read out in the passages checked. A Dec 15 prompt (VOD 2959784436, 08:20 to 08:23) lists the likely kind of content: Lumen, Nanite, ray tracing, PBR, normal and height maps, parallax occlusion, layered materials.

## Game design and 3D: what xQc used
Checked 2026-12-26 by searching the ten Dec 9 to 24 VOD transcripts for files, repos, templates and 3D terms, then reading the main hits.

- **No xQc-made game design or modeling skill found.** The closest is enhance (visuals). A viewer suggested separate PBR, Blender and character skills on Dec 19 (05:27); xQc answered by saving the visual prompt as one skill.
- **A game-dev prompt translator from GitHub** (Dec 13, VOD 2957890644, 05:01 and 05:08). A guest gave xQc a link: paste it, talk for five minutes, and it rewrites the idea in a game developer's words. xQc used it on a 3D hill-climb racer. The transcript never names the repo, and a search did not find it.
- **Tripo** (Dec 17, VOD 2961588394). Bought a Pro plan at 04:59, asked for it through MCP, then at 08:58 made Tripo 3.5 the modeling standard for that game. Models looked too low-poly before.
- **Modeling loop:** reference, Blender through MCP, PBR, then hill climb with a fresh auditor (Dec 17, 03:43).
- **Art style:** 20 styles, each only the character on a small square of ground (Dec 19, 04:51). Cheap to compare.
- **Balancing:** simulate an expert, a good newcomer and a weak newcomer, then tune between them (Dec 19, 09:14).
- **Tips read out from viewers, not shown to work:** high-poly in Blender then bake; retopologize generated meshes; five-angle turnaround before image-to-3D, because one front photo has no depth; conform faces to the MetaHuman template mesh.
- MetaHuman results were called terrible more than once.

## Ready-made game skills worth taking (not xQc's)
Read, not run or installed. Stars read 2026-12-26.

| Repo | Commit | Stars | Take |
|---|---|---:|---|
| gamedev-skills/awesome-gamedev-agent-skills (Apache-2.0) | 2edd54a | 18,289 | `game-loop`, `game-visuals`, `game-feel`; later `level-design`, `game-docs`. Skip the rest of the 83 |
| achimala/dream-loop (MIT) | 9bddb90 | 2,900 | Borrow the idea: make a target image first, then match it, three rounds and stop. Written around ChatGPT plans |
| lucifertrj/xqcstack (MIT) | a1f7f03 | 58 | `game-glossary` only: rendering, materials and game-feel terms |
| teovg/xqc-ai-game-studio (MIT) | 60bdab6 | 6 | Skip: large dashboard, installs itself through a pasted prompt |

## Habits that mattered as much
- Fresh auditor every round, scored against the reference (Dec 17, 00:57). xQc credits this for the main character model.
- Three prototypes, then pick one.
- Play the build and speak the corrections.
- "Every time I correct you, save it as a skill": advice given to xQc on Dec 13 (05:41).

## What went wrong
- Skills were saved on one PC or in one app, so other chats did not have them (Dec 21, 22, 24).
- Agents edited the same file; too many game instances overloaded the PC.
- "Until perfect" has no stopping point, so it burns credits.

## Improvements for our version
- Cap at 4 rounds. Keep a new version only if it beats the last best one; otherwise go back.
- Same camera and frame every round. The auditor sees only the reference and the result, not the history.
- Write the traits to match first. List what is different on purpose.
- One Blender job at a time; only the auditor is an extra agent.
- Learn technique from other people's work; do not copy their characters or assets.

## Tools seen
Claude Code and Codex, Roblox Studio then Unreal Engine through MCP, Blender MCP, yt-dlp. Tripo, Meshy and ElevenLabs came up; how much each was used was not checked. pstack (Lauren Tan, `cursor/plugins`) was recommended on Dec 13; no evidence found that it was installed.

## Fan repos read (not run or installed)
- `ctlst/xqc-vibe-coding` 707209b: machine transcripts of the streams. Main source here.
- `agtaguero/xqc-skills` 8eff18c: observe, yoink, hypercook, sweatshop. Its author says enhance was never explained, that hypercook is untested in Blender and Unreal, and that yoink made no difference on two simple still images.
- `lucifertrj/xqcstack` a1f7f03 (MIT): nine style prompts, not xQc's own skills.
- `trapfella/vibe-like-xqc` 0e564ba (MIT): safety rules and a list of the mistakes.

## Limits
Transcripts are automatic and can mishear or mix speakers. The video was not watched. No measured proof that these skills improve results.

## Sources
- https://github.com/ctlst/xqc-vibe-coding
- https://www.twitch.tv/videos/2965387318?t=2h6m12s
- https://github.com/agtaguero/xqc-skills
- https://github.com/lucifertrj/xqcstack
- https://github.com/trapfella/vibe-like-xqc
- https://www.superbash.ai/articles/xqc-vibe-coding-workflow-claude-codex-swarms/
