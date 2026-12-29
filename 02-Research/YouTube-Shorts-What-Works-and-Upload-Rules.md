# YouTube Shorts: what works, and the rules for automatic uploads

**Topic:** YouTube Shorts
**Researched:** 2026-12-29
**Why:** Mason wants Shorts that post themselves
**Related:** [[YouTube-Shorts-Automation-Plan]] · [[Retro-JDM-Style-Car-Modeling-Design]]
**Asked as:** what YouTube Shorts are doing best · YouTube automation · upload to YouTube automatically · faceless YouTube channel · how much do Shorts pay

## Answer first
Automatic public uploads are allowed: since 2026-11-02 apps Google has not checked may post publicly, 100 a day. The danger is sameness: mass-made, template-like videos can end a channel. The best-proven voiced style for newcomers is 3D animation: two channels from 2025, both leaning on comedy, passed 1 billion views. No style is chosen yet. Shorts pay little, about $0.07 to $0.20 per 1,000 views, and from 2027-02-01 only above 10M views in 90 days.

## Which subjects break out
Returbe, 3,588 breakouts, English channels of 1,000 to 200,000 subscribers, 90 days to 2026-12-04. A breakout is a Short with 5 times the channel's usual views.

| Subject | Breakout channels | Passed 1M views | Can we make it without others' footage? (our judgement) |
|---|---:|---:|---|
| Gaming | 531 | 23% | Only from our own game |
| DIY and home | 371 | 17% | No, needs filming |
| Sports | 358 | 35% | No |
| Film, TV, anime | 269 | 41% | No |
| **Cars** | 234 | 31% | **Yes, in Blender** |
| Animals | 224 | 36% | Hard |
| Comedy | 198 | 38% | Hard to automate |
| Science, education | 113 | 23% | Yes |
| History | 110 | 14% | Yes |
| Satisfying | 45 | 28% | Yes |
| Finance | 39 | 1% | Poor odds |

- 11 of the 16 subjects are shown; the others need filming or did worse than cars. These are winners only. They do not say how often a normal video in that subject does well.
- EchoEtch, 3,474 faceless Shorts, January to April 2026, share reaching 10,000 views in 14 days: facts 50%, motivation 34%, texting stories 24%, psychology 21%, history 21%, finance 16%, AI tips 12%, Reddit stories 3%.
- Same data by length: 0 to 20 s 32%, 21 to 40 s 21%, 41 to 60 s 22%.
- Winning titles in Returbe's 13 hand-picked examples: "why" questions, a problem the viewer has, rankings, seasonal timing.
- Zack D. Films, 3D "what would happen" Shorts, has about 30M subscribers (2026-12-27). Several tools sell copies of the style, so a plain copy is crowded.
- ZerryCars does "what if this engine went in that car"; a search summary showed one at 3.7M views. Not checked on the channel.

## Newcomers by style
Proof that a new channel can still win. These are picked winners, not averages, and the sites that list them sell video tools.

| Style | Channel | Started | Result |
|---|---|---|---|
| 3D comedy tricks and life hacks | NYKentertain | Apr 2025 | 888K subscribers, 462 videos, 1.59B views, mostly Shorts |
| 3D comedy, "no AI" | Zeck Felms | Feb 2025 | 1.34M subscribers, 345 videos, 1.18B views, mostly Shorts |
| Roblox-style 3D stories, made with AI | Zaylento | Oct 2026 | 43K subscribers, 71 videos, 20.5M views |
| Illustrated battles | Verdane | under 6 months | 18K subscribers, 14 videos, 402K views a day |
| Countries as characters | Signal & Nonsense | under 6 months | 31K subscribers, 121 videos, 290K views a day |
| Insects as a thriller | Colony Rule | under 6 months | 4.2K subscribers, 20 videos, 133K views a day |

- NYKentertain's average is 3.4M views a video, but its 15 newest had a middle value of 81K (2K to 676K, 2026-12-29). Averages hide that old hits carry a channel.
- Zack D. Films' 15 newest, up to three days old: 0.3M to 6.5M. Nearly Norman, a 3D "can you survive" channel whose first Short is from 2026-12-24: 1.4K to 7.7K on its first six.
- No key needed for this: `youtube.com/feeds/videos.xml?channel_id=UC...` gives a channel's 15 newest videos with dates and views.
- Whether the last three are mostly Shorts is not stated. Stick figure channels found (EverythingProfessor and others) are mostly long videos.
- Length: a second study, 16,537 videos, found a median of 21,913 views at 1 to 15 s and 36,970 at 16 to 30 s, against EchoEtch's "shorter is better". So 15 to 30 s is a fair start, not a law. Read as a search summary.

## How Shorts are chosen
- YouTube publishes no ranking weights, no "good" percentage and no daily posting target. Limits such as "70% must stay" are guesses by blogs.
- A Short is shown to a small first audience, then to more or fewer people. Studio shows "Stayed to watch" against swiped away.
- Since 2026-08-24 a view counts from the first frame, so plain views look bigger. Compare **engaged views**; pay uses those too.
- Since 2026-10-01 original Shorts get more reach and re-uploads less (read in news coverage; the official post did not load).

## Money
| | Needs |
|---|---|
| Fan funding and shopping | 500 subscribers, 3 uploads and 3M Shorts views in 90 days |
| Ad program, applying from 2027-02-01 | 20M Shorts views in 90 days, or 8,000 long-video hours in a year. Before: 10M or 4,000 |
| Shorts ad pay from 2027-02-01 | 10M Shorts views in the last 90 days, checked every month |

- Creators keep 45% of their Shorts share. AdSense needs age 18, or a parent's account.
- Pay per 1,000 views is Gyre's range from 274 channels. At that rate 10M views is about $700 to $2,000.

## Traps
| Trap | Rule |
|---|---|
| Too much of the same | The spam policy names "automated tools or AI to churn out high volumes of similar content with minimal changes". It can cost monetization or the channel |
| Template feel | No pay for slideshows, template stories, or characters in the same situation over and over with the same outcome |
| Others' clips | No pay, even with permission, unless much is added |
| AI expert | No pay for AI personas giving health, legal, money or politics advice |
| Not marking AI | Realistic made-up scenes must be marked; clearly unreal animation need not be. Marking does not reduce reach. In the API: `status.containsSyntheticMedia` |
| Login dies after 7 days | Happens while the Google app is in "Testing" status |
| Scheduled post | Upload as `private` with `status.publishAt`; YouTube then publishes it, so the PC can be off |
| Forgotten privacy setting | `videos.insert` without `privacyStatus` posts **public** |
| Trend scanner | API policy: other people's statistics kept 30 days at most, no new metrics made from them, no scraping |

- January 2026: 16 large AI channels, 35M subscribers together, were closed or emptied (reported by Kapwing and others).
- Voice: Kokoro is free, runs locally and allows commercial use, but sounds flat. ElevenLabs needs a paid plan for commercial use.

## Sources
- Google: [videos.insert](https://developers.google.com/youtube/v3/docs/videos/insert), [revision history](https://developers.google.com/youtube/v3/revision_history), [developer policies](https://developers.google.com/youtube/terms/developer-policies), [login expiry](https://developers.google.com/identity/protocols/oauth2#expiration)
- YouTube: [monetization policy](https://support.google.com/youtube/answer/1311392), [spam policy](https://support.google.com/youtube/answer/2801973), [AI marking](https://support.google.com/youtube/answer/14328491), [Shorts pay](https://support.google.com/youtube/answer/12504220), [2027 changes](https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/), [engaged views](https://blog.youtube/inside-youtube/engaged-views-youtube-explained/)
- Data from companies that sell YouTube tools, so treat as a direction: [Returbe](https://returbe.com/blog/best-youtube-shorts-niches), [EchoEtch](https://echoetch.com/blog/faceless-youtube-shorts-niches), [Gyre](https://gyre.pro/blog/the-most-profitable-youtube-shorts-niches-for-beginners), [TaleTok](https://taletok.io/blog/best-faceless-youtube-channels/), [VidPickr](https://vidpickr.com/blog/faceless-youtube-channels-growing-now), [OverseerOS](https://www.overseeros.com/blog/best-youtube-shorts-length)
- [Originality change](https://ppc.land/re-uploaded-shorts-lose-reach-as-youtube-favours-original-clips/), [January closures](https://outlierkit.com/resources/youtube-ai-slop-crackdown-2026/), [ranking statements](https://outlierkit.com/resources/youtube-shorts-algorithm/), [Kokoro and ElevenLabs](https://offlinetts.com/blog/kokoro-vs-elevenlabs-2026/) (last one read as a search summary)
