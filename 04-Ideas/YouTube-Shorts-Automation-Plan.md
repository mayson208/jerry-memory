# YouTube Shorts automation plan

**Status:** plan written 2026-12-29, waiting for Mason's yes. Nothing is built.
**Related:** [[YouTube-Shorts-What-Works-and-Upload-Rules]] (every number and rule behind this) · [[Retro-JDM-Style-Car-Modeling-Design]]

## Goal
A channel that makes and posts Shorts by itself. Mason is new to YouTube, so each phase also teaches one thing.

## Recommended channel
**3D car questions answered in 15 to 25 seconds.** "What happens if you shift into reverse at 70 mph?" "Why do rotary engines spit flames?"
- One question on screen in the first second, a cutaway or test that shows the answer, an ending that leads back into the start.
- Two kinds of video, so the channel does not feel like one template: **explain it** (see inside the part) and **test it** (a simulated contest with a result nobody knows beforehand).
- Clearly drawn 3D look, not fake real footage. No brand logos, no clips from others.

## Phases
| # | What gets done | Mason learns | Done when |
|---|---|---|---|
| 0. Watch | Mason and the agent write down 30 Shorts from 10 car and 3D channels: first second, length, question, views | What a hook is | 30 rows and 20 ranked video ideas |
| 1. Make 6 by hand | 3 "explain it" and 3 "test it" Shorts, rough but complete | Script, pacing, captions, loops | Mason would watch them; one kind picked as the main one |
| 2. Channel | Name, look, Google login, upload tool. Test uploads stay private | How uploading and Studio work | A private video goes live by itself at a set time |
| 3. Machine | Idea list → script → fact check → Blender → voice → captions → checks → queue | How each step feeds the next | One command makes a finished video from one idea |
| 4. Run with approval | 3 to 4 a week. Mason approves the week in one sitting | Reading "Stayed to watch" | 20 uploads in a row need no fix |
| 5. Run alone | Posts unless Mason stops it. A message when something fails | When to step in | 4 weeks without a rescue |
| 6. Learn | Monthly: more of the best kind, drop the worst | Testing one change at a time | Never finished |

## Automatic checks before a video may post
- The facts have two sources, or the video does not go out.
- Not too close to an earlier one: same question, scene and ending are compared with the whole channel.
- Right size (1080x1920), sound present, captions on screen and readable, no black or frozen frames, right length.
- Privacy, time and AI marking are always set on purpose.
- A stop switch, and at most one post a day whatever goes wrong.

## Parts
- Reuse from `AiAutomationTool`, after a test: Whisper captions, script steps, the upload login. It has not been run again yet.
- Replace: stock footage and generated thumbnails (that is the template look YouTube punishes), and the uploader, which cannot schedule or mark AI.
- Blender: a library of simple parts (engine, gearbox, turbo, brakes, road) that each video combines anew. The detailed GR86 is 15.6 million triangles, too heavy to be the default.
- Voice: compare Kokoro (free, local) with ElevenLabs on the same script; Mason picks by ear.
- New private repo. Blender jobs count toward the limit of three at a time.

## When to change course
- After 30 posts: if none passed 10,000 views, change the kind of video, not the amount. The number is our choice, not a YouTube rule.
- Any warning from YouTube: posting stops until Mason has read it.
- Money is not the measure for the first year.

## Waiting for Mason
1. The channel subject: cars in 3D, or another?
2. Voice, or only text and sound?
3. Monthly budget: $0, or a paid voice?
