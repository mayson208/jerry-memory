# PC game tweaks: what works and how to test them

**Topic:** Windows & desktop apps
**Researched:** 2026-12-29
**Why:** Mason brought back Game Ready Toolkit and wants it pushed as far as it can go
**Related:** [[Windows-11-Bubble-and-Mac-Style-UI]] · [[Desktop-Window-for-a-Web-App]]
**Asked as:** which Windows tweaks give more FPS · do FPS tweaks work · test an FPS tweak · PresentMon frame times · PC optimization toolkit

## Answer first
Many popular Windows game tweaks do nothing: Microsoft's own docs rule out SystemResponsiveness 0, GPU Priority and timer tools. Never compare "all runs before" with "all runs after": in our simulation a PC slowing by 2% made a useless tweak look real 82% of the time, against 5% with shuffled pairs. Three runs a side only catch changes of about 3.5% at 1% noise. Record frames with Intel PresentMon. Plan: `docs/MASTER-PLAN.md` in Game-Ready-Toolkit.

## Findings
- SystemResponsiveness: values below 10 are treated as 20. "GPU Priority" is "not yet used", "SFIO Priority" is "not used" (Microsoft).
- `timeBeginPeriod` stopped changing the timer for other programs in Windows 10 2004 (Microsoft).
- Smallest change caught 8 times in 10, at 1% noise: 3 runs a side 3.5%, 5 runs 2.1%, 8 runs 1.5%, 12 runs 1.2%, 20 runs 0.9% (simulated).
- Shuffled pairs alone still fail when the PC slows 10% during a short test: 4 pairs called a useless tweak real 9.8% of the time. Starting exactly half the pairs with "on" and taking the slow-down out brought it to 5% (simulated).
- `Win32PrioritySeparation` 26 in decimal is 0x1A: long and equal turns, so the game loses its extra share. Guides mix it up with hex 26 (Microsoft, written for Windows XP).
- Testing 20 useless tweaks gives a 64% chance of at least one false winner at the usual 5% limit.
- PresentMon 2.6.1 (2026-12-04, MIT) has a 1 MB console version. It needs admin rights or the "Performance Log Users" group.
- Framecalm, FrameProof and OpenTweaks already do undo plus before/after tests with PresentMon. I did not see shuffled runs in any of them.

## Traps
- A PowerShell script that ends with a printed message exits with 0 even when an earlier command failed, so check the value, not the exit code.
- No anti-cheat maker was found that clears PresentMon. Test offline games first.
- Memory Integrity off gained about 2% on Zen 4 in published tests (search summary), and some anti-cheats may ask for it. Leave it on.

- PresentMon records nothing on a virtual machine unless `--no_track_gpu --no_track_input --no_track_display` are given.
- Windows deletes `EnablePrefetcher` by itself 0.1 to 40 seconds after the SysMain service starts, so that tweak does not last (measured on GitHub's Windows machines, 2026-12-29, not on Mason's PC).
- Several `reg export` commands at the same time gave files with each other's keys. Run them one by one (seen on GitHub, cause not confirmed).

## Sources
- [Microsoft: Master your quantum](https://learn.microsoft.com/en-us/archive/blogs/embedded/master-your-quantum), read 2026-12-29
- [Microsoft: Multimedia Class Scheduler](https://learn.microsoft.com/en-us/windows/win32/procthread/multimedia-class-scheduler-service), [timeBeginPeriod](https://learn.microsoft.com/en-us/windows/win32/api/timeapi/nf-timeapi-timebeginperiod)
- [PresentMon](https://github.com/GameTechDev/PresentMon), [Framecalm](https://github.com/krezio/framecalm), [FrameProof](https://github.com/siiplasplas/FrameProof), [OpenTweaks](https://github.com/roshansrikanth21/OpenTweaks), read 2026-12-29
- [Memory Integrity on Zen 4](https://windowsforum.com/news/windows-11-memory-integrity-costs-about-2-fps-in-xda-zen-4-tests.445614/), search summary only
- Simulation: `docs/research/run_count_simulation.py` in Game-Ready-Toolkit, run on Mason's PC 2026-12-29
