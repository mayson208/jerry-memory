# Movement moves library

**Topic:** Game movement
**Researched:** 2026-12-26 · **Last tested:** 2026-12-26
**Why:** Reusable moves, rules and starting numbers for any movement-heavy game, so nothing is worked out twice.
**Related:** [[Movement-Code-and-Testing]] · [[Game-Prompts-Movement]] · [[Game-Prompts-Combat]] · [[Game-Engine-for-a-1v1-Movement-Shooter]]
**Asked as:** dash down · air dash · wall bounce · wall run · wall jump · carry momentum · changes to the movement · movement feels · movement shooter · GunZ · guard and slash

## Answer first
Start from the table below, put every number on a slider, and let Mason tune by playing. The numbers suit a fast third-person game with a 1.8 m character. They are JERRY's starting guesses that played well, not values measured from GunZ or any other game.

**Status words:** *liked* = Mason said so after playing. *Built* = works and passes tests, no verdict yet.

## What Mason likes
- **A big speed readout on screen.** Their favorite part of the first build.
- **Earned speed.** A hard-to-do mechanic that builds a little speed and carries it over, "not too much".
- **Flat dashes.** A dash holds the height it started at, so timing the jump's peak matters.
- **Dash down that kills all sideways speed.** It "adds a layer of skill" and room for creativity.
- **Hard timing with a big payout,** over easy timing with a small one.
- **Pattern:** moves with one clear, strict rule that players can combine, over soft or automatic help.

## Moves and starting numbers
Times are ticks, 60 a second.

| Move | Rule | Numbers | Status |
|---|---|---|---|
| Run | Quick start and stop | 7 m/s, speeds up 90 m/s², brakes 80 m/s² | Built |
| Jump | Allowed shortly after a ledge, or pressed just before landing | 9 m/s up, gravity 25 m/s², 6 ticks of forgiveness each way | Built |
| Air steering | Turns speed, never adds any above top speed | 38 m/s², drag 3 m/s² only above top speed | Built |
| Dash | Flat, four directions, no rise or fall during it | 14 m/s for 10 ticks, wait 18 ticks, 2 in the air | Liked |
| Dash down | Double-tap crouch in the air, straight down, sideways speed and momentum become 0 | 22 m/s, uses an air dash | Liked |
| Slide | Boost at the start, then slow friction; faster downhill | +3 m/s up to 15, friction 5 m/s², boost every 60 ticks | Built |
| Wall run and climb | Hold forward at a wall; facing it climbs, beside it runs | 9 m/s, 50 ticks at most | Built |
| Wall jump | Pushes out and up, then a flip locks steering | 6 m/s out, 8.5 m/s up, 26-tick flip | Built |
| Wall cancel | Slash during the flip to stop flying away and return to the wall | possible from tick 3 | Built |
| Momentum | See below | +2 m/s each, at most +9 | Liked: "it feels perfect" |

## Momentum: earned speed that carries over
- Jump within 1 tick (17 ms) of the first possible tick, early or late. Wall jumps get 3.
- First try was 2 ticks (walls 4), +1 each, at most +6. Mason hit a 15 streak within four tries and called it too generous: "it should really be a skill-intensive thing". Harder timing, bigger reward.
- **Perfect wall bounce** (liked; part of the online test where "everything felt great", 2026-12-26): on time and at least 30 degrees off head-on, it returns all the speed you came in with and adds none. Save the velocity from before contact, because sliding along the wall has already removed part of it by the time the jump runs.
- A dash down wipes the whole bonus: "it should kill everything".
- Each perfect jump adds less than the last: `gain x (1 - current / max)`. It can never pass the limit.
- The bonus raises the top speed of running, dashing, air movement, wall runs and slides, so it carries through everything.
- Too early or mashing costs 35%. Plain running drains it in about half a second; a slide drains it four times slower.
- It needs near run speed, so nobody can farm it standing still.

## Chains (animation cancels, GunZ style)
| Chain | Moves |
|---|---|
| Butterfly | jump, dash, slash, block |
| Slash shot | jump, dash, slash, swap, shoot |
| Half step | jump, dash, slash, swap, dash, shoot |
| Wall cancel | wall jump, slash, back on the wall |

Give every action a windup, active and recovery time, the tick it may be cut short from, and a list of what may cut it. Then chains are rules, not glitches. Moves are from the [GunZ guide](https://gunz.gitbook.io/gunz-guide/how-to-play-gunz/combat-guide/k-style), read 2026-12-26.

**Guard limit:** a block that lasts forever invites turtling, and Mason does not want it. Ours breaks after 1.5 s held, blocked hits wear it faster, and it refills in 2 s, so quick blocks inside chains stay free. Built, not judged.

## Traps found while building
- **Swap skips the reload.** Swapping away and back skipped the shotgun's delay until the delay got its own timer.
- **Rules collide.** Flat dashes left too little air time for chains started right after a jump. Recheck the chains after changing any dash or jump rule.
- **A dash down can stick on landing.** End the dash the moment the feet touch ground.
- **A buffered dash can fire late.** Throw away a dash down pressed on or just before landing.
- **Downhill landings add speed.** Falling speed turns into forward speed on a ramp. Decide whether you want that.
- **The fastest cancel can erase the hit.** If a slash may be cancelled on the tick its hit starts, a perfect butterfly does no damage. Never allow a cancel before the first hit tick.

## Ideas not tried
Grapple hook, air stall, bouncing off a dash down, slide hops, wall-to-wall speed bonus.

## Adding to this note
Add a move when it has been played: the rule, the numbers with units, and Mason's verdict in their words. Move an idea to the table once it is built. Keep failed ideas too, with the reason.

## Sources
Played and judged by Mason in the movement shooter, 2026-12-26. Other links are in the text above.
