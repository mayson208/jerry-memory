# Turning JERRY's research into skills

**Status:** idea, 2026-12-27. Mason wants the most valuable research turned into skills that strengthen prompts in real projects,
and asked for directions. Nothing is chosen or built.
**Related:** [[Game-and-3D-Agent-Skills]] · [[Claude-Code-Local-Research-Lookup]] · measurements in `docs/TOKEN-REPORT.md`

## The idea in one line
A note stores what we **know**. A skill says what to **do** with it. Only knowledge that changes how work is done becomes a skill.

## Options

| | How it works | Good | Bad |
|---|---|---|---|
| **A. Graduation (recommended)** | Notes stay notes. A topic becomes a skill once it has proved useful | Few, strong skills | Slower start |
| B. A skill-maker | One command reads the notes on a topic and drafts a skill for Mason to approve | Fast, same quality every time | Needs A's rule, or it makes junk |
| C. Project playbooks | Each project gets one short file of its own lessons | Simplest, no lookup | Does not carry to other projects |
| D. Automatic | Every research session makes a skill | No effort | Every skill's description loads in every chat, so dozens of weak ones cost tokens and compete |

Recommended: A as the rule and B as the tool. Skip D.

## When a topic graduates
Two or more of these are true:
- It was used in two different tasks or projects.
- Mason corrected the same thing twice. Corrections are the most valuable material: nobody else has them.
- Getting it wrong costs a lot, such as a long render or a rebuild.
- It can be checked by a script or a short list.

## What a skill holds
1. One line on when to use it, in Mason's everyday words.
2. The steps in order, and what must be true before going on.
3. The mistakes already made, and how to avoid them.
4. A check that proves the work is right.
5. Links to the notes for details, opened only when needed.

Under about 100 lines. Facts stay in the notes, so nothing is written twice. `car-model-creation` already works this way.

## First candidates
1. **Realistic mechanical model:** real sizes first, layout check, then motion. Built from the GR86 engine and car notes.
2. **Lived-in game map:** prop placement and light fixtures, from the two map notes.
3. **Movement feel:** the numbers Mason approved, from the moves library.

## Proving one is worth keeping
Run the same real task with and without the skill. Keep it if the result is better, or as good for fewer tokens. Retire it if not.

## Decisions for Mason
- Is the graduation rule right?
- Which candidate goes first? Recommended: the mechanical model, because the engine needs fixing now.
