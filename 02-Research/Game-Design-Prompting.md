# Game design — professional AI prompting

**Topic:** Game design
**Researched:** 2026-12-25
**Why:** Retrieve professional game design vocabulary and testable AI prompts by task.
**Related:** [[Game-Prompts-Core]] · [[Game-Prompts-Movement]] · [[Game-Prompts-Levels]] · [[Game-Prompts-Combat]]
**Asked as:** game design prompts · prompts for making a game · write a game design prompt

---

## Summary

32 original prompts across eight topics. Select one task and its check. Source fragments are marked and linked. A specialist design term may come from a talk or manual rather than a published AI prompt.

## Key Findings

- [[Game-Prompts-Core|Concepts and core loops]] — Game pitch, Core loop, Systems design, Rapid prototyping.
- [[Game-Prompts-Movement|Platforming and game feel]] — Jump forgiveness, Movement tuning, Moving platforms, Camera feel.
- [[Game-Prompts-Levels|Level design and navigation]] — Blockout, Wayfinding, Multiplayer maps, Exploration.
- [[Game-Prompts-Combat|Combat and enemy encounters]] — Attack readability, Enemy composition, Boss design, Weapon balance.
- [[Game-Prompts-Narrative|Puzzles and interactive narrative]] — Puzzle clues, Hint systems, Branching dialogue, Quest logic.
- [[Game-Prompts-Economy|Progression and strategy systems]] — Resource flow, Upgrade pacing, Strategy balance, Roguelike builds.
- [[Game-Prompts-Feedback|Audio accessibility and feedback]] — Audio cues, Adaptive music, Accessible UI, Input accessibility.
- [[Game-Prompts-Testing|Playtesting and iteration]] — Playtest plan, Debrief, Difficulty diagnosis, Iteration.

### Practitioner workflows

- [Maria Aksyutina](https://www.gamedeveloper.com/design/a-game-designer-s-new-friend-how-to-use-chatgpt-as-a-gamedev-tool) asked for “character control mechanics” and “configurations of currency generators”. Her critique flags missing control states and shallow loop descriptions. Ask what happens during interruptions.
- [VB Srivastav’s racing walkthrough](https://developers.openai.com/showcase/velocity-loop) separates the menu, on-track view, playable courses and “deterministic replays” before further art polish.
- [Unity’s game jam interviews](https://unity.com/blog/unity-spark-internal-game-jam-2026) describe Andreas using one art reference and Joe testing movement in a graybox first. These are accounts of individual workflows.
- [Maddy Thorson](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html) explains jump forgiveness. [Clara Fernández-Vara](https://www.gdcvault.com/play/1013851/puzzle-writing-best) explains puzzle information. [Steve Bromley](https://gamesuserresearch.com/how-to-run-a-games-user-research-playtest/) covers playtest observation. These are design methods adapted here for prompting.

### Worked example — arcade driving

> Graybox one hairpin with a fast inside line and a forgiving outside line. Keep grip and engine power fixed. Record entry speed, exit speed, collisions and elapsed time across both routes. Predict which line a novice will prefer, then mark the prediction unverified until observed.

Combine [[Game-Prompts-Levels#Blockout]], [[Game-Prompts-Movement#Camera feel]] and [[Game-Prompts-Testing#Iteration]].

## Important Details / Gotchas

No example has been validated in a playable project here. Treat suggested parameters as experiments. Never report simulated outcomes as observed player behavior.

## Sources

- [[Roblox-Design-Prompting]]
- [[Professional-AI-Prompting]]

## How This Applies to Mason's Projects

For a small first pass, provide the current mechanic, one player problem and one constraint. Ask for one reversible change and one test before investing in production art.
