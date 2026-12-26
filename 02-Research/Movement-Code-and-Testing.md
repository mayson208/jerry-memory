# Movement code and testing

**Topic:** Game movement
**Researched:** 2026-12-26 · **Checked with:** Unity 6000.7.1f1
**Why:** How to build a movement system that is easy to tune, test and later put online.
**Related:** [[Movement-Moves-Library]] · [[Game-Engine-for-a-1v1-Movement-Shooter]] · [[Game-Prompts-Testing]]

## Answer first
Write movement as one plain function: **state + input = next state**, at a fixed 60 ticks a second. Keep looks, camera and keys outside it. That makes it testable without playing, the same at any frame rate, and suited to online play that re-runs ticks. The online part is planned, not tested yet.

## Working example
Private repo `mayson208/movement-shooter`, at `C:\Users\Rachel\Desktop\Coding\movement-shooter`.

| Need | File |
|---|---|
| All the movement rules | `Game/Assets/Duel/Sim/Motor.cs` |
| Every number, with slider range and unit | `Game/Assets/Duel/Sim/MoveConfig.cs` |
| Collision for a capsule against the level | `Game/Assets/Duel/Sim/CapsuleWorld.cs` |
| Even ticks from uneven frames | `Game/Assets/Duel/Sim/TickRunner.cs` |
| Spotting chains by name | `Game/Assets/Duel/Sim/ChainSpotter.cs` |
| Sliders made automatically from the numbers | `Game/Assets/Duel/Play/TuningPanel.cs` |
| Tests | `Game/Assets/Duel/Tests/MotorTests.cs` |
| Test room built from code | `Game/Assets/Duel/Editor/GrayRoomBuilder.cs` |

`Motor.cs` uses Unity's vector types and `CapsuleWorld.cs` uses its physics. The rules carry over to other engines; those two parts need rewriting.

## Rules that worked
- **State is one plain struct.** It can be copied, saved and replayed.
- **Buffer presses.** Remember a press for a few ticks and use it when it becomes possible.
- **Catch short taps** between ticks, but never delay letting go of a button.
- **Count time in ticks,** not seconds.
- **One tuning file** shared by the editor and the built game, saved with a button.
- **Gray room first:** run walls, a tall narrow gap, steps, a ramp, a low roof and pillars. A grid with 1 m squares makes speed readable.

## Tests worth copying
- Each timing window: just inside works, one tick outside does not.
- The same inputs give the same path at 60 and 240 fps.
- Replaying from a saved state ends in the same place.
- Holding a button fires once. Mashing earns nothing.
- Each chain fits inside one jump.
- Speed limits hold after many repeats.
- A very fast dash does not pass through a thin wall.
- No move can leave the player stuck.

Then press simulated keys in the running game, and look at one picture. Tests missed that the room was drawn inside out; the picture showed it.

## Tuning with Mason
1. Give them a build and one or two things to try.
2. Ask what feels worst, not for numbers.
3. Change one rule at a time and rerun the chain tests.
4. Write the verdict in [[Movement-Moves-Library]].

## Sources
Built and tested in Mason's movement shooter (Unity), 2026-12-26.
