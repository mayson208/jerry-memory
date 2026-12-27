# Making a game map feel real: small details and natural prop placement

**Topic:** Movement shooter: engine, moves & maps
**Researched:** 2026-12-26
**Why:** Mason wants very small details in the maps, with items that look naturally placed, so the whole place flows and makes sense
**Related:** [[Map-Light-Fixtures-and-Night-Lighting]] · [[Deadlock-New-York-Map-Art-and-Layout]] · [[Blender-Model-Design-Fundamentals]]
**Asked as:** small details in the map · naturally placed items · make the map feel real · prop placement · set dressing · clutter in the alley · map looks empty · dystopian Tokyo

## Answer first
A map feels real when **every object has a cause**: someone put it there, or water, wind or gravity did. So place props as small scenes with an owner, not as an even sprinkle. Build each scene from one big thing, a few medium things and many small ones, then leave calm space around it. Our game is a fast 1v1, so put the detail **below 0.3 m and above 2.7 m** and keep the walls and the middle of the street clean.

Labels: **[read]** from a source below. **[tested]** run in Blender 5.3.1 on Mason's PC. **[idea]** JERRY's suggestion, not tried in the game yet.

## The five questions for every prop
If a prop has no answer to the first one, delete it. [idea, built from the sources]
1. **Who or what put it here?** Bethesda's set dressers start from who uses the place, their job and daily life, and invent a person when the place is empty [read].
2. **What does it need?** A machine needs power, an AC unit needs a hose and a bracket, a sign needs a bolt and a cable.
3. **What does it do to things around it?** Drips, rust lines, warm light, a clean patch where something used to stand.
4. **How do people get past it?** Doors open, shutters roll, someone can still walk through.
5. **How long has it been here?** Old things are dirty at the base and have something leaning on them. New things are clean and straight.

## How to build one scene
- **Big, medium, small.** One hero piece (a large AC unit), a few medium pieces (pipes), then many small ones (bottles, trash). Three heroes side by side fail, and so do twenty equal small things [read].
- **Starting count [idea]:** 1 big, 2 to 4 medium, 5 to 10 small. Then an empty stretch at least as wide as the scene.
- **Things touch.** Crates stack, umbrellas lean, bags slump into a corner. Even gaps look like a store shelf.
- **Lines agree, objects don't.** Pipes, conduits and gutters run straight and turn at corners. Only loose things sit at odd angles.
- **Rest areas are part of it.** The Saigon alley artist controlled empty areas so the dense ones feel earned [read]. Another city artist likes "clean, empty surfaces" and adds detail only where needed [read].
- **Read it three times:** the big shape on entering, the medium story when closer, the tiny things when standing there [read].

## Let water, dirt and people decide
| Cause | What it leaves | Where |
|---|---|---|
| Rain | dark streaks, moss, puddles | under ledges and pipe ends; puddles in low spots and along the curb, near drains |
| Dirt | dark band at the wall's foot, grime in corners | where nobody walks or cleans |
| Wind | leaves, petals, receipts | gutters, corners, against fences, under machines |
| Hands | shiny or dirty patches | handles, shutter pulls, machine buttons, rails |
| Feet and wheels | worn, smoother paths | doorways, the main walking line |
| Rust | orange lines running down | below bolts, brackets, railings |
| Owners | pots, umbrella stand, broom, mat | beside doors, never blocking them |

Water flowing to the curb and trash following it, with drains close to manholes, comes from an urban environment artist [read]. The rest is common sense, to check against photos.

**Leaks and drips go under a source.** A stain with nothing above it is the fastest way to look fake.

## Small details for our Tokyo back street
Mason's theme is a grungy, slightly dystopian Tokyo back street. All [idea] unless marked.

| Owner | Big | Medium | Small |
|---|---|---|---|
| **Bar, back door** | stacked beer crates | keg, gas bottle, exhaust duct with a grease streak | bottle caps, wet cardboard, a stool with an ashtray, rag on a pipe |
| **Vending spot** | vending machine | recycling bin with round holes, meter box | two cans on top of the bin, a dropped receipt, sticker residue, a cable into the wall |
| **Shuttered shop** | rusty shutter | plant pots and crates blocking it [read: seen in the real alley] | peeling notice, mail stuck in the slot, faded tag, padlock |
| **Apartment door** | AC unit on a bracket | hose into a drain, umbrella rack, washing pole | potted plants, slippers, name plate, a cat bowl |
| **Utility pole** | the pole and its transformer | junction boxes, wrapped cable coils | flyer scraps, tape, cable ties, a lost glove hung up by a stranger |
| **Watched street** (dystopian) | loudspeaker on a pole | camera with a cable, curfew notice | the same notice torn off and pasted again, a covered lens |

Real alley details the izakaya artist took from photos of Omoide Yokocho in Shinjuku: crates turned over as tables, empty kegs, cigarette butts, umbrellas, tags painted over "No Smoking" signs, kitchen steam [read].

**Plants have a reason too.** A study of Tokyo's Nezu district linked pots in alleys to houses with no garden, a step between house and alley, and sliding doors with windows [read, search summary]. So put pots at doors like that, not along blank walls.

## Real sizes
| Thing | Size | Source |
|---|---|---|
| Vending machine | 1,830 mm high; 1,027 to 1,335 wide; 660 to 868 deep | Suntory [read] |
| Small AC outdoor unit | 550 × 800 × 285 mm or 539 × 655 × 275 mm (H × W × D) | Mitsubishi, Panasonic [read] |
| Gap around an AC unit | about 200 mm behind, 500 mm in front | general guide, not a maker's figure [read] |
| Projecting sign or awning | bottom at least 2.5 m up, sticks out at most 1.0 m | Tokyo National Road Office [read] |
| Same sign where there is no sidewalk | bottom at least 4.5 m up; at most 0.5 m out on streets under 8 m | Nakano ward [read, search summary] |
| Cables on a pole | phone near 5 m, cable TV near 6 m, power from 7 m up | NTT East [read, search summary] |
| Paper lantern (one product) | 220 mm wide, 520 mm high | Monotaro [read, search summary] |
| Beer crate for 20 large bottles | **not found.** About 450 × 370 × 310 mm is a guess | none |

Freestanding signs, vending machines, AC units and flower pots are not allowed on the road by that same office [read]. In a grungy back street they stand there anyway, tight to the wall, which is part of the look [idea].

## Rules for a fast 1v1
- **The Clean Zone.** For Valorant's Ascent, Riot kept most detail below about 1 foot (0.3 m) or above 9 feet (2.7 m), so heads and bodies read clearly [read].
- **Ours needs more [idea]:** fighters also run along walls and roofs. Keep wall-run strips flat, and treat each roof and bridge as its own floor with its own clean zone.
- **Similar brightness between materials.** Too much contrast or darkness is noise [read]. Put the strongest contrast on fighters.
- **Rich detail goes where nobody fights:** behind windows, behind fences, on far roofs [read].
- **Small props never collide.** Bigger ones use one simple block that matches what the eye expects.
- **Anything that looks like cover must be cover,** and a door that opens must look different from one that doesn't [read for doors].
- **Both halves get equal clutter.** The map is the same turned 180 degrees, so change the props' story, not how much they hide.
- **Look again in motion.** Riot playtests weekly while modeling, looking for spots that are too noisy [read].

## Order of work
Matches three of the breakdowns [read]: big shapes, then medium, then small.
1. Gray layout is fun. Do not dress a layout that will move.
2. Write who owns each stretch of wall: one line each.
3. **Systems first:** drains, pipes, power, AC, signs. They explain everything that follows.
4. Big props, then medium. Most repeated ones first, since they fill the most space.
5. Decals: streaks, dirt at the wall's foot, puddles, posters.
6. Small props, one scene at a time.
7. Light it ([[Map-Light-Fixtures-and-Night-Lighting]]), play it, **remove about a fifth** [idea].

**A few good props beat many.** The izakaya alley used just two crate textures, red and yellow, mixed at random, and two shutter versions, daily wear and rusted [read].

## How to do it in Blender 5.3
- **Loose piles: let them fall.** 12 crates with Rigid Body physics settled in 0.1 s of computing, with no part below the floor and less than 0.1 mm of movement over the last 10 frames [tested]. Then freeze the pose and remove the physics.
  - Settings that worked: Box shape, collision margin 0.001 m, friction 0.7, 250 frames, objects started slightly tilted.
- **Trash, leaves, petals: Scatter on Surface.** Built in since 5.0. In 5.3.1 the default is random placement at 1 per m² with **Randomize off**, so it looks fake until changed [tested: settings read from the file]. Use:
  - Distribution Method: Poisson disk, with a Minimum Distance about the size of the item
  - Randomize on: full turn around Z, small tilt, small scale change
  - Pick Instance on, with a Collection of 4 to 8 versions
  - **Distribution Mask or Image Mask:** paint where trash collects. This matters most: trash sprinkled evenly over a street looks fake, junk really piles up in corners and against walls.
- **Hero scenes: by hand.** Bethesda places all non-gameplay clutter by hand from reusable "clutter sets" [read]. Save each finished scene as a collection asset, then change 2 or 3 things every time it is reused.
- **Origins:** bottom for floor props, back for wall props, so they snap flush [read].
- **Wear at contact:** darken the base, and add a thin dirt decal where a prop meets the ground.

**Into Unity:**
- Share one mesh between copies (Alt+D in Blender). 12 crates exported to FBX came out as one mesh with 12 objects, not 12 meshes [tested by reading the FBX back into Blender, not in Unity].
- Better still for many copies: export each prop once, then place prefabs in Unity. Scatter instances need their positions carried over, or they become one big mesh.
- **GPU Resident Drawer** draws many copies of one mesh cheaply. It needs Forward+, the SRP Batcher and "Keep All" BatchRendererGroup variants [read]. The shooter already has the first two; the drawer itself was off on 2026-12-26 [tested: read from its settings].
- **Decals:** put them all in one atlas on one material with GPU instancing on. They do not work on see-through surfaces [read]. If a decal stretches on a wall, use a flat plane with the picture instead [read].

## Prompt to copy
> Dress this one spot: [place]. Owner: [who]. First list the cause of every prop: who put it there, what it is connected to, what mark it leaves. Then place 1 big, 2 to 4 medium and 5 to 10 small props that touch or lean on each other, at real size. Pipes and cables must start and end somewhere. Stains only under a source. Keep 0.3 to 2.7 m and the wall-run strip clear. Leave an empty stretch beside it. Show it from the player's camera, then remove whatever is not missed.

## Check before calling it done
- Nothing floats or sinks. Look from ground level, along the floor.
- Every cable and pipe has two ends.
- No two copies side by side at the same angle.
- Squint, or blur the picture: big shapes and fighters still read.
- Cover the prop with a thumb. If nothing is lost, delete it.
- Run a full lap: nothing snags, and nothing that looks solid lets you through.

## First step for our map
Dress only the vending machine on the corner already being built, as the "Vending spot" row above. Judge that with a fighter standing in it before dressing anything else. [idea]

## Traps
- **Detail on an unfinished layout** is thrown away when a wall moves.
- **Even density.** It reads as noise and hides fighters.
- **Copying real brands or signs.** Invent all of them, and have the Japanese checked.
- **Tiny polygons nobody sees.** A bottle cap is a decal, not a model.

## Sources
Articles were opened by a reading tool on 2026-12-26 and summarized; "search summary" means the page itself was not opened.
- [The Birth of Ascent · Riot](https://playvalorant.com/en-gb/news/dev/the-birth-of-ascent/) and [The Art of Valorant Map Environments · Riot](https://playvalorant.com/en-us/news/dev/the-art-of-valorant-map-environments/)
- [Tokyo izakaya alley breakdown · 80.lv](https://80.lv/articles/breakdown-turning-real-life-tokyo-izakaya-alley-into-3d-environment), 2026-12-15
- [Back alleys of Vietnam · 80.lv](https://80.lv/articles/creating-an-environment-to-capture-the-atmosphere-of-the-back-alleys-of-vietnam), 2026-02-23
- [Starfield, clutter and Bethesda's love of junk · Xbox Wire](https://news.xbox.com/en-us/2023/12/13/starfield-clutter-and-the-story-behind-bethesdas-love-of-junk/)
- [Breathing life into environments · 80.lv](https://80.lv/articles/breathing-life-into-environments-tips-tricks/) (big, medium, small)
- [The design of urban environments · 80.lv](https://80.lv/articles/johannes-bohm-urban-environments/) (water and trash logic)
- [SanXia Street 1940 · 80.lv](https://80.lv/articles/005cg-001agt-sanxia-street-1940-modular-approach-trim-sheets-decals) (decals on walls)
- [Develop polished assets · Roblox](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/develop-polished-assets) (origins)
- [Potted plants in Nezu · J-STAGE](https://www.jstage.jst.go.jp/article/aija/83/745/83_447/_article/-char/en), search summary
- Sizes: [Suntory vending machines](https://www.suntory.co.jp/softdrink/jihanki/vending-machine/standard/index.html), [Mitsubishi AC](https://www.mitsubishielectric.co.jp/home/kirigamine/product/2025_x/), [Panasonic AC](https://panasonic.jp/aircon/products/CS-EX225D/spec.html), [AC gaps](https://lifestyle.assist-all.co.jp/?p=40909), [Monotaro lanterns](https://www.monotaro.com/s/c-134667/?si=1), all search summaries
- Signs: [Tokyo National Road Office](https://www.ktr.mlit.go.jp/toukoku/toukoku00078.html); [Nakano ward](https://www.city.tokyo-nakano.lg.jp/kurashi/denshishinsei/kotsu/doro/kanban.files/kannbann_tetuduki.pdf), search summary
- Cables: [NTT East](https://www.ntt-east.co.jp/chiba/pdf/miwakekata.pdf), search summary; the file could not be read
- Unity 6.7: [Decal projector](https://docs.unity.com/en-us/engine/current/manual/visual-effects/decals/renderer-feature-decal/decal). Unity 6.3: [GPU Resident Drawer](https://docs.unity3d.com/6000.3/Documentation/Manual/urp/gpu-resident-drawer.html)
- Physics, scatter settings and FBX sharing: tested on Mason's PC in Blender 5.3.1, 2026-12-26
