# Agent skills: what is installed and how to pick more

**Topic:** Agent skills & Claude Code
**Researched:** 2026-12-23
**Related:** [[Game-and-3D-Agent-Skills]] · [[xQc-Vibe-Coding-Skills]] · [[Claude-Code-Local-Research-Lookup]]
**Asked as:** find skills to install · most popular skills · most downloaded skills · research different skills · skills to help our workflow

---

## Answer first
Nine public skills were worth installing, and they went in on 2026-12-23: `grill-me` and `grilling`, `blender-asset-qa`, `blender-hardsurface-modeling`, `blender-core`, `threejs-animation`, `threejs-react-three-fiber`, `writing-for-agents` and `diagnosing-bugs`. Skip the most installed ones (browser, video, Azure): they do nothing for this work. Check a skill's audit before installing, because install counts measure downloads, not quality.

## Installed on 2026-12-23
From skills.sh, read the same day. Audits are Gen / Socket / Snyk.

| Skill | Audits | Why |
|---|---|---|
| mattpocock `grill-me` + `grilling` | Pass, but Snyk warns on `grilling` | Asks about a plan before work starts |
| EL4CTEO `blender-asset-qa` | Pass / Pass / Pass | Finds z-fighting, floating parts, flipped normals and holes |
| EL4CTEO `blender-hardsurface-modeling` | Pass / Pass / Pass | Bevel, boolean and shading rules for cars |
| EL4CTEO `blender-core` | Pass / Pass / Warn | Runner the two above depend on |
| cloudai-x `threejs-animation` | Pass / Pass / Pass | Cat movement and expressions |
| cloudai-x `threejs-react-three-fiber` | Pass / Pass / Pass | Targets three 0.188 and fiber 9.8, the versions JERRY uses |
| mattpocock `writing-for-agents` | Pass / Pass / Pass | Better CLAUDE.md files, skills and briefs |
| mattpocock `diagnosing-bugs` | Pass / Pass / **Fail** | Reproduce a bug before fixing it. Snyk's worry: logs can show passwords |

- Pinned commits: EL4CTEO `04fbfe6`, cloudai-x `2c55717`, mattpocock `688f28b`.
- Changed by us: the full path to the Blender runner, and a line that `car-model-creation` leads on cars. The one-Blender lock covers the runner because it loads through `BLENDER_SYSTEM_SCRIPTS`.
- Tested in Blender 5.3 on simple cubes: a clean one passed; one with a floating part, a hole and a flipped face was refused for all three.
- Not tested: whether they make a real car or the cat better.

## Skipped, and why
- **obra/superpowers, whole pack:** adds a hook at every start and wants a skill check before every reply.
- **PyQt skills:** made for PyQt6; JERRY uses PyQt5.
- **elevenlabs `text-to-speech`:** official, but Snyk fails it. Look again when JERRY gets a voice.
- **The top of the charts** (agent-browser, find-skills, hyperframes, Remotion, Azure): already have it or do not need it.
- Later, maybe: mattpocock `teach`, for the AI engineering plan.

## Do skills help?
Figures from search summaries, not a full read of the papers.
- [SkillsBench](https://arxiv.org/abs/2602.12670): skills picked by people raised pass rates by 16.2 points on average. Skills that an AI wrote for itself did not help.
- [SWE-Skills-Bench](https://arxiv.org/abs/2603.15401): 39 of 49 coding skills gave no improvement.
- [Audit of 98,380 skills](https://arxiv.org/abs/2602.06547): 157 confirmed harmful.

## Rules for adding one
- Copy only the few skills you chose, not the whole pack, and write down the commit, so they do not change on you later.
- Read the text and any script in it for network and shell calls first.
- Try one real task with and without it. Remove it if there is no clear difference.

## Sources
[skills.sh](https://www.skills.sh/), top 600 skills and audits, read 2026-12-23. Papers are linked above. Tests were run on Mason's PC.
