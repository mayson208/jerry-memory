# How many Blenders can run at once on Mason's PC

**Topic:** Blender: models, animation & light
**Researched:** 2026-12-23
**Related:** [[Blender-Version-Traps-and-Unity-Export]] · [[Car-Model-Creation-Skill-and-QA-Checklist]]
**Asked as:** how many Blenders at once · two Blenders running · Blender RAM · render in parallel · subagents using Blender

## Answer first
**Up to three is the rule** (Mason, 2026-12-28, so three models can be worked on side by side; it was one). More needs Mason's OK (global rule 6).
A second Blender takes about 3 GB more RAM and 1.6 GB more graphics memory, and is hardly faster: two pictures took 70 s together, against 39 s each. A startup script makes the fourth one wait.

## Measured
JERRY's room picture at 100% on the RTX 4070 (12 GB) with 32 GB RAM. One run each, so read them as rough.

| Blenders | Extra RAM | Extra graphics memory | Time |
|---|---|---|---|
| 1 | +3.5 GB | +2.0 GB | 39 s |
| 2 | +6.2 GB | +3.6 GB | 70 s for both |

- Two at once saved about 8 seconds out of 78: they share one graphics card, so it is hardly faster.
- Three at once (2026-12-28, one 131,000-triangle model, Cycles): graphics memory went from 4.7 to at most 8.3 GB of 12, sampled three times. A heavier scene needs more.
- The first use of motion blur in Cycles took about 105 s for one frame while Blender prepared it, then about 2 s a frame.
- Three at a time is enforced by a startup script (JERRY repo `tools/blender/blender_turns.py`): a fourth background Blender waits its turn. Blenders with a window are not counted.
- It is loaded through `BLENDER_SYSTEM_SCRIPTS`. The user startup folder does not work, because `--factory-startup` skips it.

## Sources
Measured on Mason's PC, 2026-12-23.
