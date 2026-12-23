# Agent skills worth adding (2026-12-23)

Which public agent skills would help with 3D, prompting and coding. Nothing here is installed yet.

## How this was ranked

- **Most popular:** all-time installs on [skills.sh](https://www.skills.sh/), top 600 skills, read 2026-12-23.
- **Past week:** the newest of the eight weekly install counts on the same page. It may be a partial week.
- **Fit:** read the skill text and compared it with JERRYBOT and the car workflow.
- **Safety:** skills.sh audit results. The Blender pack's Python was also searched for network and shell calls.

Installs count downloads, not quality. Packs install together, so one download can lift every skill in the pack (about a dozen Remotion skills all show roughly 49,000 this week).

## Rankings (top entry per repo)

| Past week | All time | Skill | Use here |
|---:|---:|---|---|
| 140,150 | 2.23M | vercel-labs/agent-browser | Skip: browser tools already available |
| 87,889 | 4.91M | vercel-labs/find-skills | Skip: finds more skills to install |
| 72,602 | 2.00M | heygen-com/hyperframes | Skip: video making |
| 54,679 | 1.15M | remotion-dev/remotion-best-practices | Skip: video making |
| 43,016 | 951K | microsoft/azure-skills | Skip: Azure |
| 37,176 | 1.33M | mattpocock/grilling | **Yes** |
| 29,966 | 1.29M | anthropics/frontend-design | Maybe, for JERRY's interface |

## Shortlist

| Skill | Installs | Audits (Gen / Socket / Snyk) | Why |
|---|---:|---|---|
| mattpocock `grill-me` + `grilling` | 1.76M / 1.33M | Pass / Pass / Pass (`grill-me`) | Asks about a plan before work starts |
| EL4CTEO `blender-asset-qa` | 3.7K | Pass / Pass / Pass | Finds z-fighting, floating parts, flipped normals and holes |
| EL4CTEO `blender-hardsurface-modeling` | 3.3K | Pass / Pass / Pass | Bevel, boolean and shading rules for cars |
| EL4CTEO `blender-core` | 4.4K | Pass / Pass / Warn | Runner the two above depend on |
| cloudai-x `threejs-animation` | 52.2K | Pass / Pass / Pass | Cat movement and expressions |
| cloudai-x `threejs-react-three-fiber` | not checked | not checked | Targets three 0.188 and fiber 9.8, the versions in JERRYBOT |
| mattpocock `writing-for-agents` | 696K | Pass / Pass / Pass | Better CLAUDE.md, skills and agent briefs |
| mattpocock `diagnosing-bugs` | 1.07M | Pass / Pass / **Fail** | Reproduce a bug before fixing it. Snyk's concern: logs can show credentials |

Later: `teach` (fits the AI engineering plan, writes many lesson files), majidmanzarpour `blender-image-to-3d` (gated reference-to-model workflow, overlaps `car-model-creation`, Snyk Warn).

## Skipped

- **obra/superpowers, whole pack:** adds a session-start hook and requires a skill check before every reply. Overlaps the Definition of Done rules.
- **wshobson `prompt-engineering-patterns`:** for production LLM apps. `prompt-master` is already installed.
- **PyQt skills:** the most-installed one has about 1,200 installs and is for PyQt6; JERRY uses PyQt5.
- **elevenlabs `text-to-speech`:** official, but Snyk Fail. Look again when picking JERRY's voice.

## Evidence on whether skills help

- [SkillsBench](https://arxiv.org/abs/2602.12670): curated skills raised pass rates 16.2 points on average; self-generated ones did not help.
- [SWE-Skills-Bench](https://arxiv.org/abs/2603.15401): 39 of 49 coding skills gave no improvement; average gain 1.2%.
- [Follow-up study](https://arxiv.org/html/2604.04323v1): gains shrink in realistic settings.
- [Audit of 98,380 skills](https://arxiv.org/abs/2602.06547): 157 confirmed malicious.

These paper figures came from search summaries, not a full read.

## Install rules

- Copy only the chosen skills, not whole packs, and pin the reviewed commit: EL4CTEO `04fbfe6`, cloudai-x `2c55717`, mattpocock `688f28b`.
- The Blender runner must go through JERRYBOT's one-Blender lock.
- Test on one real task with and without the skill. Remove it if there is no clear difference.
