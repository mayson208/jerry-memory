# xQc's vibe-coding skills: what they are and which are worth copying

**Topic:** Agent skills & Claude Code
**Researched:** 2026-12-26
**Why:** Find the skills xQc uses on the December 2026 coding streams and decide which to rebuild for our own work.
**Related:** [[Game-and-3D-Agent-Skills]] · [[Agent-Skills-Shortlist]] · [[Game-Design-Prompting]]
**Asked as:** xQc skills · what xQc uses · vibe coding stream · skills streamers use · hill climb loop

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
