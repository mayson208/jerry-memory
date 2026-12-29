# YouTube Shorts automation plan

**Status:** plan written 2026-12-29. Nothing is built. Mason decided: the style is open and gets picked from evidence, there is a voice, and the budget is
40 dollars a month at most, as long as scripts and videos are high quality.
**Related:** [[YouTube-Shorts-What-Works-and-Upload-Rules]] (every number and rule behind this) · [[Retro-JDM-Style-Car-Modeling-Design]]

## Goal
A channel that makes and posts Shorts by itself. Mason is new to YouTube, so each phase also teaches one thing.

## Styles in the contest
All four can be made without filming and with a voice. The evidence is in the research note.

| Style | Why it is in | Main risk |
|---|---|---|
| **3D "what would happen"** | Zack D. Films, the leader, gets 0.3M to 6.5M on new Shorts. Two 3D channels from 2025 passed 1 billion views, both leaning on comedy | Crowded; animation takes the most work |
| Illustrated history stories | Endless true stories, strong scripts matter most | Slideshow look, which YouTube does not pay for |
| Nature told like a thriller | Real facts with a built-in villain and ending | Realistic AI animals must be marked as AI |
| Countries or objects as characters | Own characters are hard to copy | The same joke over and over |

Left out: film, sports and gaming clips (others' footage), Reddit stories (3% reached 10,000 views), finance tips (1% of breakouts passed 1M).
Stick figures wait: the channels found are mostly long videos. 3D car questions are one possible subject inside the first style, not the plan.

## Phases
| # | What gets done | Mason learns | Done when |
|---|---|---|---|
| 0. Real numbers | With a free YouTube key: 5 small, young channels per style, their last 30 Shorts, views side by side. Typical video, not only the hit | What a hook is; why one hit proves little | A table for all four styles |
| 1. Samples | One finished Short per style, same voice and same care. Mason picks two | Script, pacing, captions, loops | Mason would watch the two picked |
| 2. Channel | Name, look, Google login, upload tool. Test uploads stay private | How uploading and Studio work | A private video goes live by itself at a set time |
| 2b. Contest | 5 Shorts of each of the two styles, posted in turn. Compare "Stayed to watch", average percentage viewed and engaged views | Reading Studio | One style wins, or a clear tie that Mason breaks |
| 3. Machine | Idea list → script → fact check → Blender → voice → captions → checks → queue | How each step feeds the next | One command makes a finished video from one idea |
| 4. Run with approval | 3 to 4 a week. Mason approves the week in one sitting | Reading "Stayed to watch" | 20 uploads in a row need no fix |
| 5. Run alone | Posts unless Mason stops it. A message when something fails | When to step in | 4 weeks without a rescue |
| 6. Learn | Monthly: more of the best kind, drop the worst | Testing one change at a time | Never finished |

## Automatic checks before a video may post
- The script passes a written checklist: a question or surprise in the first second, one idea, no filler, an ending worth waiting for. Read aloud before it is voiced.
- The facts have two sources, or the video does not go out.
- Not too close to an earlier one: same question, scene and ending are compared with the whole channel.
- Right size (1080x1920), sound present, captions on screen and readable, no black or frozen frames, right length.
- Privacy, time and AI marking are always set on purpose.
- A stop switch, and at most one post a day whatever goes wrong.

## Parts
- Reuse from `AiAutomationTool`, after a test: Whisper captions, script steps, the upload login. It has not been run again yet.
- Replace: stock footage and generated thumbnails (that is the template look YouTube punishes), and the uploader, which cannot schedule or mark AI.
- Pictures: Blender for the 3D style; drawn or generated art, with our own look, for the others. Decided after the contest.
- Voice: ElevenLabs Starter, about 6 dollars a month for 30,000 credits. Estimate: a 20 second script is about 300 characters, so 16 a month with four takes each is about 20,000. Mason picks the voice by ear.
- The rest of the 40 dollars, about 34, is for scripts and pictures. Real cost per video gets measured in the samples.
- New private repo. Blender jobs count toward the limit of three at a time.

## When to change course
- After 30 posts: if none passed 10,000 views, change the kind of video, not the amount. The number is our choice, not a YouTube rule.
- Any warning from YouTube: posting stops until Mason has read it.
- Money is not the measure for the first year.

## Waiting for Mason
A free YouTube Data API key, for phase 0. The old project has only a login file, no key.
Public channel feeds already give the 15 newest videos, so phase 0 can start without it.
