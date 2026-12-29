# Next project options

**Topic:** Ideas researched
**Researched:** 2026-12-29
**Related:** [[Game-Engine-for-a-1v1-Movement-Shooter]] · [[Retro-JDM-Style-Car-Modeling-Design]]
**Asked as:** what should I build next · next project ideas · project we should do next · new project idea · ideas for my GitHub portfolio

## Answer first
For the GitHub portfolio (2026-12-29), the pick is a cheat detector for shooters: train on the public CS2CD replay data, judge it by how rarely it accuses honest players, later test it on Mason's own shooter. Second: a live SSH trap that feeds the existing security tools. Gaps these fill: no public repo trains a neural network or runs live online. For a big game project, the older pick is a Godot racing game with drivers that learn. Mason chose the AGENTS.md tester to plan first. Statuses: `01-Projects/_INDEX.md`.

Sources were read as search summaries and GitHub pages, not in full. Effort levels are judgement, not measured.

## Portfolio ideas, 2026-12-29

Public repos then: jerry, asciimuse, soc-assistant, soc-log-classifier, jerry-memory. None trains a neural network, and none is a live service.

| Idea | Fills | Main catch |
|---|---|---|
| Cheat detector for shooters | Deep learning, sequence data, honest evaluation | Not first: [AntiCheatPT](https://arxiv.org/html/2508.06348v1) exists. Its data (CS2CD) has 795 matches, 317 with a banned player, CC BY 4.0. [XGuardian](https://www.arxiv.org/pdf/2601.18068) reports 4.1% false alarms |
| Live SSH trap plus public dashboard | Running a service, cloud, real data | Must run on a rented server kept apart from home; monthly cost; hide visitor addresses |
| Does your AGENTS.md help? A fair tester. **Mason picked this one on 2026-12-29** | Agent evaluation, statistics | At least six tools exist, so the plan is now to check those tools: [[Testing-Agent-Rules-Files]] |
| Small language model from scratch, shown in the browser | Transformers, coursework | Common project; needs its own angle, such as log lines |
| Netcode lab: feel lag and its fixes in the browser | Networking, systems language | Smaller audience |

Left out: a security test for agent tools ([MCPSecBench](https://arxiv.org/html/2508.13220v3) and others cover it).

## What Mason already has

- Ten finished cars as GLB files in JERRY's repo, `companion/public/` (`cars/*.glb` and `rarri.glb`): 7,800 to 15,000 triangles each, with four separate wheels. Checked 2026-12-23.
- RTX 4070 (12 GB), Ryzen 7 7800X3D, 32 GB RAM, about 600 GB free.
- Two earlier garage projects: `apex-garage` (Three.js and Spring Boot) and the Garage Simulator repo.

## Big game project: a racing game whose drivers learn

Godot game with Mason's own cars and a hand-modelled neon city. Rivals are trained by reinforcement learning in Python.

- **Engine:** Godot 4.8 (released 2026-12-10), free, MIT. GDScript reads much like Python.
- **Training:** [Godot RL Agents](https://github.com/edbeeching/godot_rl_agents), MIT, works on Windows with Stable-Baselines3, and has a [hovercraft racing example](https://huggingface.co/datasets/edbeeching/godot_rl_HovercraftRacing/blob/main/readme.md). Last release Feb 2025, code pushed July 2026. Running trained models in the game (ONNX) is experimental and needs the .NET editor. **Not tested with Godot 4.8.**
- **Car physics:** Godot's docs say [VehicleBody3D](https://docs.godotengine.org/en/4.2/classes/class_vehiclebody3d.html) has known issues and is not realistic. Expect to write simple raycast wheels.
- **Inspiration:** [GT Sophy](https://www.nature.com/articles/s41586-021-04357-7.pdf) beat top Gran Turismo drivers. It had custom large-scale training; aim for one car on one track.

Stages, each a usable result: (1) one car on a grey track; (2) one AI that finishes a lap; (3) one modelled city block and track; (4) rivals, difficulty, garage; (5) full city and release. **Go/no-go after stage 2:** if training fails, use scripted rivals and keep the game.

## Alternatives

| Idea | Teaches | Main catch |
|---|---|---|
| AI wind tunnel: predict drag from car shape | ML, geometry, PyTorch, evaluation | [DrivAerNet++](https://github.com/Mohamedelrefaie/DrivAerNet) is 39 TB in full (drag values are a separate CSV), non-commercial. Cartoon cars are unlike its data, so predictions would be shaky |
| Synthetic data factory: render cars, train a detector, test on real photos | Computer vision, Blender scripting, evaluation | Cartoon paint may not transfer; needs realistic materials. Studies found [materials and rendering method matter](https://arxiv.org/abs/2506.07539). BlenderProc's last release is Oct 2024 |
| Animated short film, 60 to 90 s | Rigging, animation, lighting, editing | Little coding or ML; long renders under the one-Blender rule |
| Scan the real world (Gaussian splatting) into a browser scene | Capture, 3D vision, web | More processing than modelling |
| Robot that learns to walk | RL, physics, robotics | Isaac Lab asks for 16 GB of video memory; the 4070 has 12. [MuJoCo Playground](https://github.com/google-deepmind/mujoco_playground) is the likelier fit, untested here |

A plain car configurator was left out: many exist, and `apex-garage` already covers it.

## Notes

- One [2026 study of 3,449 job posts](https://dev.to/gnana_6392e836fd500a957dc/ai-engineer-skills-companies-want-in-2026-3449-posting-analysis-5f9l) found Python in 71% and LLMs in 66%; 6% were entry-level. Other guides stress evaluation and deployment. RL and games are not the direct match; `soc-log-classifier` covers more of that.
- Real car names and badges are a licensing question if a game is ever sold. Use invented names and badges for a public release.

## Sources
Linked in the text above, read 2026-12-23 and 2026-12-29 as search summaries and GitHub pages.
