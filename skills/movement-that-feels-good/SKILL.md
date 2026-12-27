---
name: movement-that-feels-good
description: Build and tune player movement (run, jump, dash, slide, wall run, wall bounce, momentum, chains) from numbers Mason already played and liked. Use when Mason wants a move added, changed, faster, harder or smoother, or starts a new movement game.
---

# Movement that feels good

Start from numbers that were already played, change one thing, prove the rule with a test, and let Mason judge by playing. Feel is decided by Mason; tests only prove that the rule does what it says.

## Steps
1. **Open the moves note** and take the row for this move: rule, numbers, and whether Mason *liked* it or it is only *built*. *Done when* you can say which numbers are settled. Do not change a liked number without asking.
2. **Say the rule in one strict sentence,** with one clear condition: "jump within 3 ticks of touching the wall and keep all your speed". If it needs an "unless", make it simpler. Mason likes hard timing with a big reward, and no soft or automatic help.
3. **Say what it does to momentum:** keep, add up to the limit, or wipe. *Done when* the sentence is in the code comment and the test name.
4. **Write it as state + input = next state,** at 60 fixed ticks a second. Times are ticks. Each number is a slider with a unit and a range.
5. **Test both edges** of each time window (last tick that works, first that does not), then the speed limit after many repeats, the chains, and that nobody gets stuck. *Done when* the tests fail with the rule taken out and pass with it in.
6. **Run the check script** on the game's numbers, because saved sliders can override new defaults.
7. **Play it with simulated keys** and look at one picture. Tests cannot see a room drawn inside out.
8. **Give Mason a build and one or two things to try.** Ask what feels worst, not for numbers.
9. **Write the verdict in the moves note,** in Mason's words, with the new numbers. Failed ideas too.

## Mistakes already made
- **The dash kept rising.** It must hold the height it started at.
- **The dash down kept sideways speed.** It wipes all of it, and the momentum bonus.
- **The wall bounce killed speed.** Save the speed from the tick before contact, because sliding along the wall removes part of it before the jump runs. A well-timed bounce gives it all back and adds none.
- **Timing was too generous.** Mason hit 15 in a row within four tries. Fix a window by making it shorter, not by paying less.
- **Blocking lasted forever.** Anything that can be held needs a limit.
- **A dash rule broke the chains** by leaving too little time in the air. Rerun every chain test after any dash or jump change.
- **The fastest cancel removed the hit.** Never allow a cancel before the first tick that hits.
- **Test copies made noise on the PC.** Mute them.

## Check before showing it
```powershell
python "C:/Users/Rachel/Desktop/JERRY-MEMORY/skills/movement-that-feels-good/scripts/check_tuning.py" MoveConfig.cs movement.json
```

It reads the numbers from C# or JSON files, later files winning like saved sliders do, and compares them with the played ones. A changed *liked* number fails; a changed *built* one is only mentioned. After Mason approves a new number, change it in the note and in the script together. Then:
- All tests pass, including every chain.
- The speed readout is on screen, and the build starts.
- You can tell Mason in one line what changed and what to try.

## Notes
- `02-Research/Movement-Moves-Library.md`: every move with its rule, numbers and Mason's verdict.
- `02-Research/Movement-Code-and-Testing.md`: how the code is split up, which tests to copy, and online play.

All in `C:/Users/Rachel/Desktop/JERRY-MEMORY/`.
